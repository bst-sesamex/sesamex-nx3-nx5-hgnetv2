#!/usr/bin/env python3
"""Prepare an HGNetV2 ONNX for BSTNNX: static batch 1, onnxsim, and exact LAB rewrite.

HGNetV2 LAB layers compute y = s * x + b with scalar s / b (ONNX Mul + Add).
Quantizing those scalar Mul/Add pairs breaks accuracy on C1200, so this script
rewrites them with no numerical change:
  1) fold into the downstream 1x1 / pad 0 / group 1 Conv (directly, through a
     channel slice of a Concat, or through GlobalAveragePool), or into the
     classifier Gemm (through Flatten of a 1x1 map):
         W' = W * s,  bias' = bias + b * sum(W)
  2) any LAB that cannot be folded becomes a depthwise 1x1 Conv (weight s, bias b).
B4-B6 have no LAB, so only step "static + onnxsim" applies to them.

Usage: python3 export_static_lab_fold.py hgnetv2_b0.onnx assets/hgnetv2-b0-cls/hgnetv2-b0-cls.onnx
Requires: onnx, onnxsim, onnxruntime, numpy
"""
import sys

import numpy as np
import onnx
import onnxruntime as ort
from onnx import helper as h
from onnx import numpy_helper as nh
from onnx import shape_inference
from onnxsim import simplify


def make_static(model):
    for t in list(model.graph.input) + list(model.graph.output):
        t.type.tensor_type.shape.dim[0].dim_value = 1
    model, ok = simplify(model, overwrite_input_shapes={"input": [1, 3, 224, 224]})
    assert ok, "onnxsim failed"
    return model


def lab_fold(model):
    m = shape_inference.infer_shapes(model)
    g = m.graph
    init = {i.name: i for i in g.initializer}
    shape = {v.name: [d.dim_value for d in v.type.tensor_type.shape.dim]
             for v in list(g.value_info) + list(g.input) + list(g.output)}

    def arr(n):
        return nh.to_array(init[n]).copy()

    def setarr(n, a):
        init[n].CopyFrom(nh.from_array(a.astype(np.float32), n))

    def consumers(t):
        return [n for n in g.node if t in n.input]

    def const(n):
        for i in n.input:
            if i in init:
                return i, arr(i)
        return None, None

    def attr(n, k, d=None):
        for a in n.attribute:
            if a.name == k:
                return h.get_attribute_value(a)
        return d

    def is_1x1(n):
        if n.op_type != "Conv" or n.input[1] not in init:
            return False
        w = arr(n.input[1])
        return w.shape[2:] == (1, 1) and not any(attr(n, "pads", [0, 0, 0, 0])) and attr(n, "group", 1) == 1

    def ensure_bias(n):
        if len(n.input) < 3 or not n.input[2]:
            bn = n.name + "_bias"
            g.initializer.append(nh.from_array(np.zeros(arr(n.input[1]).shape[0], np.float32), bn))
            init[bn] = g.initializer[-1]
            if len(n.input) < 3:
                n.input.append(bn)
            else:
                n.input[2] = bn

    def plan(t):
        cs = consumers(t)
        if t in [o.name for o in g.output] or not cs:
            return None
        acts = []
        for c in cs:
            if is_1x1(c) and c.input[0] == t:
                acts.append((c, 0, shape[t][1]))
            elif c.op_type == "Concat" and attr(c, "axis") == 1:
                nxt = consumers(c.output[0])
                if len(nxt) != 1 or not is_1x1(nxt[0]):
                    return None
                lo = sum(shape[i][1] for i in c.input[:list(c.input).index(t)])
                acts.append((nxt[0], lo, lo + shape[t][1]))
            elif c.op_type == "GlobalAveragePool":
                nxt = consumers(c.output[0])
                if len(nxt) != 1 or not is_1x1(nxt[0]):
                    return None
                acts.append((nxt[0], 0, shape[t][1]))
            elif c.op_type == "Flatten" and shape[t][2:] == [1, 1]:
                nxt = consumers(c.output[0])
                if len(nxt) != 1 or nxt[0].op_type != "Gemm" or attr(nxt[0], "transB", 0) != 1:
                    return None
                acts.append((nxt[0], 0, shape[t][1]))
            else:
                return None
        return acts

    folded = dw = 0
    remove = set()
    for n in list(g.node):
        if n.op_type != "Mul":
            continue
        sn, s = const(n)
        if s is None or s.size != 1:
            continue
        x = [i for i in n.input if i != sn][0]
        nx = consumers(n.output[0])
        if len(nx) != 1 or nx[0].op_type != "Add":
            continue
        a = nx[0]
        _, b = const(a)
        if b is None or b.size != 1:
            continue
        s, b, y = float(s.reshape(-1)[0]), float(b.reshape(-1)[0]), a.output[0]
        acts = plan(y)
        if acts is not None:
            for c, lo, hi in acts:
                if c.op_type == "Conv":
                    ensure_bias(c)
                w, bias = arr(c.input[1]), arr(c.input[2])
                axes = (1, 2, 3) if w.ndim == 4 else 1
                bias = bias + b * w[:, lo:hi].sum(axis=axes)
                w[:, lo:hi] *= s
                setarr(c.input[1], w)
                setarr(c.input[2], bias)
            for c in g.node:
                for k, i in enumerate(c.input):
                    if i == y:
                        c.input[k] = x
            folded += 1
        else:
            ch = shape[x][1]
            wn, bn = n.name + "_dw_w", n.name + "_dw_b"
            g.initializer.extend([nh.from_array(np.full((ch, 1, 1, 1), s, np.float32), wn),
                                  nh.from_array(np.full((ch,), b, np.float32), bn)])
            g.node.insert(list(g.node).index(n),
                          h.make_node("Conv", [x, wn, bn], [y], name=n.name.rsplit("/", 1)[0] + "/dwconv",
                                      group=ch, kernel_shape=[1, 1]))
            dw += 1
        remove |= {n.name, a.name}
    keep = [n for n in g.node if n.name not in remove]
    del g.node[:]
    g.node.extend(keep)
    used = {i for n in g.node for i in n.input}
    ki = [i for i in g.initializer if i.name in used]
    del g.initializer[:]
    g.initializer.extend(ki)
    del g.value_info[:]
    return m, folded, dw


def main():
    src, dst = sys.argv[1:3]
    model, folded, dw = lab_fold(make_static(onnx.load(src)))
    onnx.checker.check_model(model)
    onnx.save(model, dst)
    diffs = []
    s0 = ort.InferenceSession(src, providers=["CPUExecutionProvider"])
    s1 = ort.InferenceSession(dst, providers=["CPUExecutionProvider"])
    for k in range(3):
        x = np.random.RandomState(k).rand(1, 3, 224, 224).astype(np.float32) * 4 - 2
        diffs.append(np.abs(s0.run(None, {"input": x})[0] - s1.run(None, {"input": x})[0]).max())
    print(f"{dst}: LAB folded {folded}, LAB->dwconv {dw}, max |diff| vs source = {max(diffs):.3g}")


if __name__ == "__main__":
    main()
