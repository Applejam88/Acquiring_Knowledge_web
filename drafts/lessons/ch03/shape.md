---
{
  "id": "shape",
  "title": "進階：偏態與峰度怎麼量？",
  "chapter": 3,
  "pages": [
    152,
    153
  ],
  "source_section": "Shapes of Distributions",
  "status": "draft",
  "subject": "statistics",
  "summary": "偏態摘要左右不對稱。原書介紹 Pearson 指標 3(平均−中位數)÷標準差，以及標準化三階中央動差。令 mₖ＝Σ(X−M)ᵏ÷n，則動差偏態 g₁＝m₃÷m₂^(3/2)。立方保留正負號，所以右側極端正偏差可使指標變正。",
  "tags": [
    "Shapes of Distributions"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 29,
  "related": [
    {
      "id": "distributions",
      "type": "related",
      "reason": "連到 [[distributions|分布形狀]]，再用資料實驗室把原始點、直方圖與指標一起看。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 進階：偏態與峰度怎麼量？

## 核心概念

偏態摘要左右不對稱。原書介紹 Pearson 指標 3(平均−中位數)÷標準差，以及標準化三階中央動差。令 mₖ＝Σ(X−M)ᵏ÷n，則動差偏態 g₁＝m₃÷m₂^(3/2)。立方保留正負號，所以右側極端正偏差可使指標變正。

峰度使用四次方，兩邊極端距離都會被大幅放大。本節使用超額峰度 g₂＝m₄÷m₂²−3，使常態分布為 0。沒有減 3 的 Pearson 峰度，常態值則為 3；比較軟體輸出前必須先對齊定義。

樣本偏態與峰度有不同的偏差修正版，不應把本節未修正動差公式與其他軟體的小樣本修正結果混比。若全部值相同，m₂＝0，偏態與峰度的除法沒有定義；計算器顯示「未定義」，不硬填 0。

## 一起算／一起想

【本專案原創】把 1、2、3、4、5 的最後一筆改成 30，右尾增長，三次方與四次方的影響都會放大。把資料乘 −1，偏態的符號反轉；峰度不因此改變，因為四次方不分正負。

## 常見誤解

峰度不是只看中央峰的尖度；相同峰度可能有不同形狀。平均與中位數的相對大小是線索，不是所有分布的嚴格判定。

## 知識連結

連到 [[distributions|分布形狀]]，再用資料實驗室把原始點、直方圖與指標一起看。

## 進一步理解

m₂^(3/2)＝(√m₂)³。因三階動差單位是原單位³，除以標準差³後便無單位。四階也同理。

## 來源與查核

原書《Online Statistics Education》，Shapes of Distributions，本機 PDF 第 152–153 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
