---
{
  "id": "additional-centers",
  "title": "進階：三均數、幾何平均與截尾平均",
  "chapter": 3,
  "pages": [
    136,
    139
  ],
  "source_section": "Additional Measures of Central Tendency",
  "status": "draft",
  "subject": "statistics",
  "summary": "三均數把 Q1、中位數、Q3 依 1：2：1 加權，公式為 (Q1＋2Q2＋Q3)÷4。它使用中間區域的資訊，比單純平均通常更能抵抗兩端的極端值，但結果仍受百分位數算法影響。",
  "tags": [
    "Additional Measures of Central Tendency"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 26,
  "related": [
    {
      "id": "logarithms",
      "type": "related",
      "reason": "連到 [[logarithms|對數]]與 [[percentiles|百分位]]。可由此延伸到金融資料的複利，但本節僅教計算概念，不作投資建議。"
    },
    {
      "id": "percentiles",
      "type": "related",
      "reason": "連到 [[logarithms|對數]]與 [[percentiles|百分位]]。可由此延伸到金融資料的複利，但本節僅教計算概念，不作投資建議。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 進階：三均數、幾何平均與截尾平均

## 核心概念

三均數把 Q1、中位數、Q3 依 1：2：1 加權，公式為 (Q1＋2Q2＋Q3)÷4。它使用中間區域的資訊，比單純平均通常更能抵抗兩端的極端值，但結果仍受百分位數算法影響。

幾何平均先把正數相乘，再取 n 次方根。開平方是在問「哪個數乘自己得到它」；開三次方則問連乘三次。也可以先取對數、求算術平均，再取反對數。它適合摘要等長期間、連續相乘的成長因子，不是所有寫著「率」的東西都適用。

原書的「截尾 20%」是總共刪兩端 20%，每端 10%；部分軟體把 20% 定義為每端各刪 20%。一定要講明。本專案使用每端刪 floor(n×總截尾比例÷2) 筆，避免小樣本出現半筆資料。

## 一起算／一起想

【本專案原創】先增加 20%，再減少 20%，成長因子為 1.2 和 0.8，總效果 0.96。每期等效成長率＝√0.96−1≈−2.02%，不是把 20% 和 −20% 平均成 0%。不能直接對 −20 取幾何平均，應轉為正的成長因子。

## 常見誤解

幾何平均一般要求正值；報酬率須先加 1。截尾是事先訂規則的穩健摘要，不是挑掉不喜歡的結果。

## 知識連結

連到 [[logarithms|對數]]與 [[percentiles|百分位]]。可由此延伸到金融資料的複利，但本節僅教計算概念，不作投資建議。

## 進一步理解

原書五期成長因子的幾何平均約 1.05 是四捨五入，並非恰好 1.05。期間長短不同或有現金流時，需要另外定義平均報酬，不能直接沿用。

## 來源與查核

原書《Online Statistics Education》，Additional Measures of Central Tendency，本機 PDF 第 136–139 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
