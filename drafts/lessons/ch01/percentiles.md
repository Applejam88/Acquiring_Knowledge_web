---
{
  "id": "percentiles",
  "title": "百分位數：位置，不是答對率",
  "chapter": 1,
  "pages": [
    29,
    33
  ],
  "source_section": "Percentiles",
  "status": "draft",
  "subject": "statistics",
  "summary": "「第 80 百分位」描述您在一個分布中的位置，不表示答對了 80%。百分位數先把資料排序，再找對應位置的數值。P25、P50、P75 分別是第一四分位數、中位數、第三四分位數。",
  "tags": [
    "Percentiles"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 6,
  "related": [
    {
      "id": "boxplots",
      "type": "related",
      "reason": "連到 [[boxplots|盒鬚圖]]與 [[additional-centers|三均數]]：兩者都要先選定百分位數算法。"
    },
    {
      "id": "additional-centers",
      "type": "related",
      "reason": "連到 [[boxplots|盒鬚圖]]與 [[additional-centers|三均數]]：兩者都要先選定百分位數算法。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 百分位數：位置，不是答對率

## 核心概念

「第 80 百分位」描述您在一個分布中的位置，不表示答對了 80%。百分位數先把資料排序，再找對應位置的數值。P25、P50、P75 分別是第一四分位數、中位數、第三四分位數。

原書比較三種定義：以小於該值的比例、以小於等於該值的比例，以及在排序位置間插值。資料有重複值時，這些定義尤其可能不同。因此題目只說「第 80 百分位」，未指定方法，不能保證唯一算法。

本專案計算器採原書第三種：位置 r＝p(n＋1)，其中 p 是 0 到 1 的比例，n 是筆數。r 若為 2.25，就從第 2 筆往第 3 筆走四分之一。位置在資料範圍外時，本計算器固定在最小值或最大值，不向外推估；這個端點規則另行明示。

## 一起算／一起想

【原書數據重述】3、5、7、8、9、11、13、15 共 8 筆。P25 的位置＝0.25×9＝2.25，所以值＝5＋0.25×(7−5)＝5.5。中位數位置 4.5，值為 (8＋9)÷2＝8.5。先找「第幾個」，再找「數值多少」，兩件事不要混在一起。

## 常見誤解

百分位數是值；百分位排名是位置比例。不同軟體的四分位數可能因插值法不同而不一致，不一定算錯。

## 知識連結

連到 [[boxplots|盒鬚圖]]與 [[additional-centers|三均數]]：兩者都要先選定百分位數算法。

## 來源與查核

原書《Online Statistics Education》，Percentiles，本機 PDF 第 29–33 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
