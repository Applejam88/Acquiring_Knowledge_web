---
{
  "id": "linear",
  "title": "線性轉換：換單位與移動零點",
  "chapter": 1,
  "pages": [
    55,
    57
  ],
  "source_section": "Linear Transformations",
  "status": "draft",
  "subject": "statistics",
  "summary": "本書用線性轉換指 Y＝a＋bX：每一筆都先乘相同的 b，再加相同的 a。a 像把整條數線平移，b 像改變尺的單位。轉換規則對所有觀察值一致，才是在同一把尺上比較。",
  "tags": [
    "Linear Transformations"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 10,
  "related": [
    {
      "id": "transform-effects",
      "type": "related",
      "reason": "連到 [[transform-effects|轉換對平均與變異的影響]]：這節先認規則，第 3 章再推導摘要數字怎麼變。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 線性轉換：換單位與移動零點

## 核心概念

本書用線性轉換指 Y＝a＋bX：每一筆都先乘相同的 b，再加相同的 a。a 像把整條數線平移，b 像改變尺的單位。轉換規則對所有觀察值一致，才是在同一把尺上比較。

例如公里轉公尺是乘 1,000；攝氏轉華氏是乘 1.8 再加 32。平方、開根號與對數不能寫成固定的 a＋bX，因此不屬於本書所說的線性轉換。

b 大於零時排序保留；小於零時排序反轉；等於零時所有數值都變成 a。線性代數對「線性」的定義更嚴格，帶有非零常數 a 的映射通常稱仿射轉換；在此保留原書用語並說清楚差別。

## 一起算／一起想

【本專案原創】氣溫 10、20、30℃，轉成 50、68、86℉。原本每差 10℃，現在每差 18℉；改變的是表示方式，沒有改變哪一天比較熱。若把成績 X 轉為 100−X，排序會反轉。

## 常見誤解

同一公式的平方與開根號雖然有規則，仍是非線性。負倍數下標準差要乘絕對值，不能算出負的離散程度。

## 知識連結

連到 [[transform-effects|轉換對平均與變異的影響]]：這節先認規則，第 3 章再推導摘要數字怎麼變。

## 來源與查核

原書《Online Statistics Education》，Linear Transformations，本機 PDF 第 55–57 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
