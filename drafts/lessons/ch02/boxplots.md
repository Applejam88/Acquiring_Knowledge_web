---
{
  "id": "boxplots",
  "title": "盒鬚圖：箱子、圍籬與鬚各代表什麼？",
  "chapter": 2,
  "pages": [
    92,
    100
  ],
  "source_section": "Box Plots",
  "status": "draft",
  "subject": "statistics",
  "summary": "盒鬚圖的箱子從 Q1 延伸到 Q3，中間線是中位數。箱長 IQR＝Q3−Q1，摘要中央位置與中間一半的散布；遇重複值和小樣本，實際落在閉區間內的筆數不必恰好一半。",
  "tags": [
    "Box Plots"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 18,
  "related": [
    {
      "id": "percentiles",
      "type": "related",
      "reason": "連到 [[percentiles|百分位數]]與 [[variability|IQR]]。資料實驗室採 n＋1 插值和 1.5IQR 鬚，清楚顯示實際數值。"
    },
    {
      "id": "variability",
      "type": "related",
      "reason": "連到 [[percentiles|百分位數]]與 [[variability|IQR]]。資料實驗室採 n＋1 插值和 1.5IQR 鬚，清楚顯示實際數值。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 盒鬚圖：箱子、圍籬與鬚各代表什麼？

## 核心概念

盒鬚圖的箱子從 Q1 延伸到 Q3，中間線是中位數。箱長 IQR＝Q3−Q1，摘要中央位置與中間一半的散布；遇重複值和小樣本，實際落在閉區間內的筆數不必恰好一半。

內圍籬是 Q1−1.5IQR 與 Q3＋1.5IQR。鬚延伸到圍籬內最遠的實際觀察值，不是直接畫到圍籬。超出內圍籬的值另外標點；原書又以 3IQR 的外圍籬區分更極端值。圍籬只是探索標準，不等於資料有錯。

並排盒鬚圖適合比較多群；卻看不出所有峰或缺口，也可能讓很小的樣本看起來過於完整。可以疊個別點；重複點稍微錯開叫 jitter，這是顯示方式，不是改變原始測量值。不同軟體的四分位與鬚規則不同，必須註明。

## 一起算／一起想

【原書數據重述】女性命名顏色時間 Q1＝17、Q3＝20 秒，IQR＝3，內圍籬為 12.5、24.5。最遠仍在圍籬內的觀察值是 14、24，所以鬚到這兩點；29 秒另標。外圍籬上端剛好 29，原書把它列為 outside，而非超出外圍籬的 far out。

## 常見誤解

鬚不一定是最小最大；離群不等於刪除。平均大於中位數常見於右偏，但不是所有分布都能憑兩個數字確定形狀。

## 知識連結

連到 [[percentiles|百分位數]]與 [[variability|IQR]]。資料實驗室採 n＋1 插值和 1.5IQR 鬚，清楚顯示實際數值。

## 來源與查核

原書《Online Statistics Education》，Box Plots，本機 PDF 第 92–100 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
