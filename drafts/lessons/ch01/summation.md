---
{
  "id": "summation",
  "title": "看懂 Σ：把計算攤開來",
  "chapter": 1,
  "pages": [
    52,
    54
  ],
  "source_section": "Summation Notation",
  "status": "draft",
  "subject": "statistics",
  "summary": "Σ 是加總符號，可以把它讀作「把指定的東西一個個加起來」。Xᵢ 是第 i 筆資料，i 是索引，不是另一個要相乘的數。ΣXᵢ 就是 X₁＋X₂＋⋯＋Xₙ。",
  "tags": [
    "Summation Notation"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 9,
  "related": [
    {
      "id": "variability",
      "type": "related",
      "reason": "連到 [[variability|變異數]]：Σ(X−平均)² 只是「每筆偏差平方後加總」，可以逐列算，不必怕公式。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 看懂 Σ：把計算攤開來

## 核心概念

Σ 是加總符號，可以把它讀作「把指定的東西一個個加起來」。Xᵢ 是第 i 筆資料，i 是索引，不是另一個要相乘的數。ΣXᵢ 就是 X₁＋X₂＋⋯＋Xₙ。

真正容易混淆的是括號與運算順序。ΣXᵢ² 要先把每一筆平方，再全部加起來；(ΣXᵢ)² 則先全部相加，再把總和平方。兩者通常不同。Σ(Xᵢ−a)² 也是先讓每一筆減去 a，再平方，再相加。

有兩欄資料時，ΣXᵢYᵢ 指同一列先相乘，再加總；不能把各欄分別加完才相乘。後面平均數、變異數與共變異數的公式，只是在這些簡單動作外面套上更精確的說明。

## 一起算／一起想

【本專案原創】資料 2、3、5：ΣX＝10；ΣX²＝4＋9＋25＝38；(ΣX)²＝100。若另一欄是 4、1、2，同列相乘加總＝2×4＋3×1＋5×2＝21。

## 常見誤解

Σ 不是乘法符號，ΣX² 也不是把總和平方。加總的上下限要確認，缺值不能隨意當零。

## 知識連結

連到 [[variability|變異數]]：Σ(X−平均)² 只是「每筆偏差平方後加總」，可以逐列算，不必怕公式。

## 來源與查核

原書《Online Statistics Education》，Summation Notation，本機 PDF 第 52–54 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
