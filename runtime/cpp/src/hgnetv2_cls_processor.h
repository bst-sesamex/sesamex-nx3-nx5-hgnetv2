#pragma once
#include <opencv2/opencv.hpp>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <string>
#include <vector>

struct ClsPrediction {
  int class_id;
  float prob;
  float logit;
};

class HgnetV2ClsProcessor {
 public:
  static constexpr int kSize = 224;
  static constexpr int kResize = 256;
  static constexpr int kClasses = 1000;
  static constexpr int kInputPixelStride = 3;
  static constexpr size_t kInputBytes = kSize * kSize * kInputPixelStride;

  bool load_labels(const std::string& path) {
    std::ifstream in(path);
    if (!in.is_open()) return false;
    labels_.clear();
    std::string line;
    while (std::getline(in, line)) {
      if (!line.empty() && line.back() == '\r') line.pop_back();
      labels_.push_back(line);
    }
    return !labels_.empty();
  }

  std::string label_name(int class_id) const {
    if (class_id >= 0 && static_cast<size_t>(class_id) < labels_.size()) {
      return labels_[class_id];
    }
    return "class_" + std::to_string(class_id);
  }

  // Input quant scale comes from the model .meta (in_tensors.tensor_0.dequant_scale).
  void set_input_scale(float scale) {
    static const float kMean[3] = {0.485f, 0.456f, 0.406f};
    static const float kStd[3] = {0.229f, 0.224f, 0.225f};
    for (int c = 0; c < 3; ++c)
      for (int v = 0; v < 256; ++v) {
        const float x = (v / 255.0f - kMean[c]) / kStd[c];
        long q = std::lround(std::floor(x / scale + 0.5f));
        q = std::min<long>(127, std::max<long>(-128, q));
        lut_[c][v] = static_cast<uint8_t>(static_cast<int8_t>(q));
      }
  }

  // Resize shorter side to 256 (bilinear), center crop 224, BGR->RGB,
  // ImageNet mean/std, int8 quantize, planar (WHD) layout.
  bool prepare(const cv::Mat& image, std::vector<uint8_t>& input) const {
    if (image.empty()) return false;
    const float scale = static_cast<float>(kResize) / std::min(image.rows, image.cols);
    const int nw = static_cast<int>(std::lround(image.cols * scale));
    const int nh = static_cast<int>(std::lround(image.rows * scale));
    cv::Mat resized;
    cv::resize(image, resized, cv::Size(nw, nh), 0, 0, cv::INTER_LINEAR);
    const int x0 = (nw - kSize) / 2;
    const int y0 = (nh - kSize) / 2;
    cv::Mat crop = resized(cv::Rect(x0, y0, kSize, kSize));

    input.resize(kInputBytes);
    const size_t plane = static_cast<size_t>(kSize) * kSize;
    uint8_t* r = input.data();
    uint8_t* g = r + plane;
    uint8_t* b = g + plane;
    for (int y = 0; y < kSize; ++y) {
      const uint8_t* row = crop.ptr<uint8_t>(y);
      const size_t o = static_cast<size_t>(y) * kSize;
      for (int x = 0; x < kSize; ++x) {
        b[o + x] = lut_[2][row[3 * x + 0]];
        g[o + x] = lut_[1][row[3 * x + 1]];
        r[o + x] = lut_[0][row[3 * x + 2]];
      }
    }
    return true;
  }

  std::vector<ClsPrediction> decode(const int16_t* logits_q, size_t count,
                                    float scale, int topk = 5) const {
    const int n = std::min<int>(kClasses, static_cast<int>(count));
    std::vector<float> vals(n);
    float max_v = -1e30f;
    for (int i = 0; i < n; ++i) {
      vals[i] = logits_q[i] * scale;
      max_v = std::max(max_v, vals[i]);
    }
    double sum_exp = 0.0;
    for (int i = 0; i < n; ++i) sum_exp += std::exp(vals[i] - max_v);

    std::vector<int> idx(n);
    for (int i = 0; i < n; ++i) idx[i] = i;
    const int k = std::min(topk, n);
    std::partial_sort(idx.begin(), idx.begin() + k, idx.end(),
                      [&](int a, int b) { return vals[a] > vals[b]; });

    std::vector<ClsPrediction> out;
    out.reserve(k);
    for (int i = 0; i < k; ++i) {
      int c = idx[i];
      float p = static_cast<float>(std::exp(vals[c] - max_v) / sum_exp);
      out.push_back({c, p, vals[c]});
    }
    return out;
  }

  void draw(cv::Mat& image, const std::vector<ClsPrediction>& preds) const {
    const int lines = std::min<int>(3, static_cast<int>(preds.size()));
    for (int i = 0; i < lines; ++i) {
      char buf[128];
      std::snprintf(buf, sizeof(buf), "#%d %s (%.1f%%)", i + 1,
                    label_name(preds[i].class_id).c_str(), preds[i].prob * 100.0f);
      cv::putText(image, buf, cv::Point(10, 26 + i * 24),
                  cv::FONT_HERSHEY_SIMPLEX, 0.65, cv::Scalar(0, 255, 0), 2);
    }
  }

 private:
  std::vector<std::string> labels_;
  uint8_t lut_[3][256] = {};
};
