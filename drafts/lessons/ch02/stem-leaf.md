---
{
  "id": "stem-leaf",
  "title": "莖葉圖：保留數字，也看見形狀",
  "chapter": 2,
  "pages": [
    76,
    81
  ],
  "source_section": "Stem and Leaf Displays",
  "status": "draft",
  "subject": "statistics",
  "summary": "莖葉圖把數字拆成兩部分，像 23 可寫成 2｜3。莖表示十位數、葉表示個位數時，2｜3＝23。先排序，再把同一個莖的葉排在同列，就能同時看頻率與原始值。",
  "tags": [
    "Stem and Leaf Displays"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 15,
  "related": [
    {
      "id": "distributions",
      "type": "related",
      "reason": "連到 [[distributions|分布]]：每列葉的長度像橫放的次數圖。到 [[dot-plots|點圖]]比較保留個別觀察的另一種方式。"
    },
    {
      "id": "dot-plots",
      "type": "related",
      "reason": "連到 [[distributions|分布]]：每列葉的長度像橫放的次數圖。到 [[dot-plots|點圖]]比較保留個別觀察的另一種方式。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 莖葉圖：保留數字，也看見形狀

## 核心概念

莖葉圖把數字拆成兩部分，像 23 可寫成 2｜3。莖表示十位數、葉表示個位數時，2｜3＝23。先排序，再把同一個莖的葉排在同列，就能同時看頻率與原始值。

資料太擠時，同一個莖可拆成兩列，例如一列放葉 0–4，另一列放 5–9；兩組資料則可放在同一莖的左右兩側，形成背對背莖葉圖。無論怎麼拆，必須寫明鍵值和單位，讓人能把圖還原成數字。

小樣本使用莖葉圖特別方便；大樣本容易成為很長的數字牆。遇到小數、負數或四捨五入，還要額外說明規則。取整後的葉保留的是處理後資料，不能假裝原始精度仍存在。

## 一起算／一起想

【本專案原創】通勤 12、15、18、21、21、29 分鐘，寫成 1｜2 5 8 與 2｜1 1 9。第二列有兩個 1，表示兩人都是 21 分鐘；不是把重複值刪掉。

## 常見誤解

葉的順序和重複次數都有意義。負的小數不能省略符號；−0｜5 若鍵值如此定義，代表 −0.5，不是 +0.5。

## 知識連結

連到 [[distributions|分布]]：每列葉的長度像橫放的次數圖。到 [[dot-plots|點圖]]比較保留個別觀察的另一種方式。

## 來源與查核

原書《Online Statistics Education》，Stem and Leaf Displays，本機 PDF 第 76–81 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
