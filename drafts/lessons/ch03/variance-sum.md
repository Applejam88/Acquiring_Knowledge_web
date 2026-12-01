---
{
  "id": "variance-sum",
  "title": "進階：相加的變異數，何時也能相加？",
  "chapter": 3,
  "pages": [
    156,
    157
  ],
  "source_section": "Variance Sum Law I",
  "status": "draft",
  "subject": "statistics",
  "summary": "兩段等待時間相加，總等待的變異程度是多少？若兩個變項不相關，且變異數有限，Var(X＋Y)＝Var(X)＋Var(Y)。相減也同樣相加：Var(X−Y)＝Var(X)＋Var(Y)。減號不會讓不確定性變成負的。",
  "tags": [
    "Variance Sum Law I"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 31,
  "related": [
    {
      "id": "transform-effects",
      "type": "related",
      "reason": "連到 [[transform-effects|倍數轉換]]，可用 Y＝X 檢查簡化式是否被誤用。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 進階：相加的變異數，何時也能相加？

## 核心概念

兩段等待時間相加，總等待的變異程度是多少？若兩個變項不相關，且變異數有限，Var(X＋Y)＝Var(X)＋Var(Y)。相減也同樣相加：Var(X−Y)＝Var(X)＋Var(Y)。減號不會讓不確定性變成負的。

原書以獨立抽取兩群資料作例子。獨立足以導出零共變異數（在相關動差存在時）；實際上這個加法公式只需要共變異數為零，不必要求完整獨立。對同一人測兩種成績，通常有關聯，不能自動沿用簡化式。

補充一般式：Var(X＋Y)＝Var(X)＋Var(Y)＋2Cov(X,Y)；相減時最後一項改為 −2Cov(X,Y)。Cov 可以理解為兩個偏差是否常同方向；詳細相關與共變異數在後續章節，這裡先建立不能隨便忽略它的觀念。

## 一起算／一起想

【本專案原創】兩段獨立等待的變異數分別 4、9 分鐘²，總等待變異數 13，SD＝√13≈3.606 分鐘，不能直接把 SD 2＋3 算成 5。若 Y＝X，則 Var(X＋Y)＝Var(2X)＝4Var(X)，證明有關聯時不能只加兩份變異數。

## 常見誤解

同一群人有兩次測量，不代表兩次獨立；不相關也不代表一般情況下獨立。變異數相加與原始值相加是不同層次。

## 知識連結

連到 [[transform-effects|倍數轉換]]，可用 Y＝X 檢查簡化式是否被誤用。

## 進一步理解

若 X、Y 完全相同，Var(X−Y)＝0。一般式中的共變異數會抵銷兩個變異數，說明條件不能省略。

## 來源與查核

原書《Online Statistics Education》，Variance Sum Law I，本機 PDF 第 156–157 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
