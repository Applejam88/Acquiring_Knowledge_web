---
{
  "id": "logarithms",
  "title": "對數：把倍數關係改成加法",
  "chapter": 1,
  "pages": [
    58,
    60
  ],
  "source_section": "Logarithms",
  "status": "draft",
  "subject": "statistics",
  "summary": "log₁₀(100)＝2 的意思是「10 的幾次方等於 100？」答案是 2。對數不是多一套神祕計算，而是在問指數。以 10 為底時，1、10、100、1,000 對應 0、1、2、3：原本每次乘 10，轉換後每次加 1。",
  "tags": [
    "Logarithms"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 11,
  "related": [
    {
      "id": "additional-centers",
      "type": "related",
      "reason": "連到 [[additional-centers|幾何平均]]：先取對數、平均、再反轉，可摘要乘法變化。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 對數：把倍數關係改成加法

## 核心概念

log₁₀(100)＝2 的意思是「10 的幾次方等於 100？」答案是 2。對數不是多一套神祕計算，而是在問指數。以 10 為底時，1、10、100、1,000 對應 0、1、2、3：原本每次乘 10，轉換後每次加 1。

因此對數很適合思考乘法變化。log(ab)＝log(a)＋log(b)，log(a/b)＝log(a)−log(b)。自然對數 ln 以 e 為底，和常用對數只是單位不同；ln(x)≈2.302585×log₁₀(x)。

一般實數對數要求輸入大於零，底數也要大於零且不等於 1。零與負值不能直接丟進本節的對數。反對數則把過程倒過來，例如底 10 的反對數是 10 的指定次方。

## 一起算／一起想

【本專案原創】每天資料量為 4、8、16、32 MB，原本差距愈來愈大，但每次都翻倍。取 log₂ 後成為 2、3、4、5，等距步伐表示等倍數成長。1/2 的 log₂ 是 −1：負的對數值可以來自正的小數，和「對負數取對數」不同。

## 常見誤解

log(a＋b) 通常不等於 log(a)＋log(b)。對數圖的等距通常代表等比，讀圖時須先看座標尺度。

## 知識連結

連到 [[additional-centers|幾何平均]]：先取對數、平均、再反轉，可摘要乘法變化。

## 來源與查核

原書《Online Statistics Education》，Logarithms，本機 PDF 第 58–60 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
