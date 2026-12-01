---
{
  "id": "transform-effects",
  "title": "轉換之後，平均與標準差怎麼變？",
  "chapter": 3,
  "pages": [
    154,
    155
  ],
  "source_section": "Effects of Linear Transformations",
  "status": "draft",
  "subject": "statistics",
  "summary": "把每筆資料都加 10，整群向右移，但彼此距離不變，所以平均加 10、變異數與標準差不變。把每筆都乘 3，所有距離放大 3 倍，標準差也放大 3 倍，平方距離則放大 9 倍。",
  "tags": [
    "Effects of Linear Transformations"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 30,
  "related": [
    {
      "id": "linear",
      "type": "related",
      "reason": "回到 [[linear|轉換規則]]，並延伸到 [[variance-sum|合計的變異數]]。"
    },
    {
      "id": "variance-sum",
      "type": "related",
      "reason": "回到 [[linear|轉換規則]]，並延伸到 [[variance-sum|合計的變異數]]。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 轉換之後，平均與標準差怎麼變？

## 核心概念

把每筆資料都加 10，整群向右移，但彼此距離不變，所以平均加 10、變異數與標準差不變。把每筆都乘 3，所有距離放大 3 倍，標準差也放大 3 倍，平方距離則放大 9 倍。

一般 Y＝a＋bX，有 mean(Y)＝a＋b·mean(X)，Var(Y)＝b²Var(X)，SD(Y)＝|b|SD(X)。絕對值很重要：b 為負會反轉排序，但距離仍為非負；原書總結未加絕對值，是此處特別釐清的條件。

中位數在這類轉換下也依相同規則改變。b 小於零時，Q1 和 Q3 的角色交換；不能用正斜率的排序直覺直接套用。轉換只是改尺，並沒有增加新觀察。

## 一起算／一起想

【本專案原創】X 的平均 10、SD 3、變異數 9。Y＝3X−4，平均 26、SD 9、變異數 81。若 Y＝−3X−4，平均 −34，SD 仍為 9，變異數仍為 81。

## 常見誤解

標準差不能乘 b²，變異數也不能只乘 b。先想距離放大幾倍，再想是否已平方。

## 知識連結

回到 [[linear|轉換規則]]，並延伸到 [[variance-sum|合計的變異數]]。

## 來源與查核

原書《Online Statistics Education》，Effects of Linear Transformations，本機 PDF 第 154–155 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
