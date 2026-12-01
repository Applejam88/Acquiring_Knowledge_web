---
{
  "id": "variability",
  "title": "離散程度：同樣平均，可能完全不同",
  "chapter": 3,
  "pages": [
    144,
    151
  ],
  "source_section": "Measures of Variability",
  "status": "draft",
  "subject": "statistics",
  "summary": "中心說明位置，離散程度說明資料散得多開。全距＝最大−最小，簡單卻只用兩端；IQR＝Q3−Q1，著重中央一半，對兩端極端值較不敏感。半四分位距就是 IQR÷2。",
  "tags": [
    "Measures of Variability"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 28,
  "related": [
    {
      "id": "summation",
      "type": "related",
      "reason": "連到 [[summation|Σ]]、[[boxplots|IQR]]及 [[transform-effects|換單位]]。"
    },
    {
      "id": "boxplots",
      "type": "related",
      "reason": "連到 [[summation|Σ]]、[[boxplots|IQR]]及 [[transform-effects|換單位]]。"
    },
    {
      "id": "transform-effects",
      "type": "related",
      "reason": "連到 [[summation|Σ]]、[[boxplots|IQR]]及 [[transform-effects|換單位]]。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 離散程度：同樣平均，可能完全不同

## 核心概念

中心說明位置，離散程度說明資料散得多開。全距＝最大−最小，簡單卻只用兩端；IQR＝Q3−Q1，著重中央一半，對兩端極端值較不敏感。半四分位距就是 IQR÷2。

變異數從每筆到平均的差開始。直接加偏差會正負抵銷，所以改平方再平均。若這份資料就是要描述的完整母體，σ²＝Σ(X−μ)²÷n；若在獨立同分布且變異有限的抽樣假設下，用樣本估母體變異數，常用 s²＝Σ(X−M)²÷(n−1)。n＝1 時後者無法定義。

標準差是變異數的平方根，恢復成原本單位。時間變異數的單位是秒²，標準差是秒。標準差不是「每筆平均距離」的字面算術平均，也不是測量誤差或平均數的標準誤。

常見 68%／95% 落在平均加減一／兩個標準差的說法，適用於常態或近似常態分布，不是任何資料的保證。原書 p150 紅色曲線文字誤寫：平均 40、SD 5 的一個 SD 區間應為 35–45，而非 45–55。

## 一起算／一起想

【原書數據重述】1、2、4、5，平均＝3，偏差平方為 4、1、1、4，總和＝10。描述這四筆的母體變異數是 10÷4＝2.5；把它們當樣本估母體時，s²＝10÷3≈3.333。標準差分別約 1.581、1.826，分母不同代表目的不同。

## 常見誤解

n−1 不是每一種資料結構都通用的魔法修正。標準差受極端值影響，且不能把不同單位的 SD 直接比較成「哪個風險更大」。

## 知識連結

連到 [[summation|Σ]]、[[boxplots|IQR]]及 [[transform-effects|換單位]]。

## 來源與查核

原書《Online Statistics Education》，Measures of Variability，本機 PDF 第 144–151 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
