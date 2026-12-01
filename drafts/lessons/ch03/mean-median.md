---
{
  "id": "mean-median",
  "title": "為什麼平均怕極端值，中位數比較穩？",
  "chapter": 3,
  "pages": [
    134,
    135
  ],
  "source_section": "Median and Mean",
  "status": "draft",
  "subject": "statistics",
  "summary": "平均數是資料的平衡點，也讓平方偏差和最小；中位數則讓絕對偏差和最小。當一筆值被拉得很遠，平方代價大幅上升，平均數會跟著移動；中位數主要依排序位置，通常較不受單一極端值影響。",
  "tags": [
    "Median and Mean"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 25,
  "related": [
    {
      "id": "central-tendency",
      "type": "related",
      "reason": "連到 [[central-tendency|中心的三個定義]]與 [[shape|偏態]]。"
    },
    {
      "id": "shape",
      "type": "related",
      "reason": "連到 [[central-tendency|中心的三個定義]]與 [[shape|偏態]]。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 為什麼平均怕極端值，中位數比較穩？

## 核心概念

平均數是資料的平衡點，也讓平方偏差和最小；中位數則讓絕對偏差和最小。當一筆值被拉得很遠，平方代價大幅上升，平均數會跟著移動；中位數主要依排序位置，通常較不受單一極端值影響。

這不表示中位數永遠較好。想知道總通勤時間分攤到每一天，平均數很自然；想問典型的一天可能等多久，中位數常有幫助。資料與目的不同，適合的摘要也不同。

對稱且平均存在的分布，平均與中位數會在中心；但反過來兩者相同，不保證分布對稱。偶數筆資料時，兩個中間值之間的任何位置都可最小化絕對偏差和；慣例取兩者平均作中位數。

## 一起算／一起想

【本專案原創】等候 2、3、4、5、6，平均與中位數都是 4。把最後一筆改為 51，平均變 13，中位數仍為 4。這不是極端值「不重要」，而是兩種統計量對它的反應不同。

## 常見誤解

穩健不等於完全不變，若中間位置的值改變，中位數照樣會變。不要看到平均大於中位數就當作右偏的嚴格證明。

## 知識連結

連到 [[central-tendency|中心的三個定義]]與 [[shape|偏態]]。

## 來源與查核

原書《Online Statistics Education》，Median and Mean，本機 PDF 第 134–135 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
