---
{
  "id": "histograms",
  "title": "直方圖：分箱會改變您看見的形狀",
  "chapter": 2,
  "pages": [
    82,
    85
  ],
  "source_section": "Histograms",
  "status": "draft",
  "subject": "statistics",
  "summary": "直方圖先把數線分成區間，再數每一個區間有幾筆。橫軸是連續數值區間，縱軸可以是次數、相對次數或密度。它和類別長條圖的差別，在於區間本來就位於同一條數線上。",
  "tags": [
    "Histograms"
  ],
  "sources": [
    "online-statistics"
  ],
  "updated": "2026-11-30",
  "origin": "source-based-chinese-explanation",
  "order": 16,
  "related": [
    {
      "id": "frequency-polygons",
      "type": "related",
      "reason": "連到 [[frequency-polygons|次數多邊形]]：同一份分組表還能用組中點連線，但同樣會受分組影響。"
    }
  ],
  "book": "online-statistics",
  "license": "CC-BY-4.0"
}
---

# 直方圖：分箱會改變您看見的形狀

## 核心概念

直方圖先把數線分成區間，再數每一個區間有幾筆。橫軸是連續數值區間，縱軸可以是次數、相對次數或密度。它和類別長條圖的差別，在於區間本來就位於同一條數線上。

先固定邊界規則，才能避免漏算或重算。本計算器使用左閉右開 [下界, 上界)，最後一組包含最大邊界。若一組是 [10,20)，20 會進下一組。寬度大時形狀平滑但細節少，寬度小時細節多但波動也多；起點平移也可能改變視覺印象。

原書介紹 Sturges 約 1＋log₂(n) 組、Rice 約 2n^(1/3) 組作為參考。它們是探索起點，不是唯一正確答案。補充：若各箱寬不同，應用密度＝次數÷(n×箱寬)，讓面積而不是高度對應比例。

## 一起算／一起想

【本專案原創】資料 10、12、18、20、21、29。以 10 為起點、寬 10，第一箱 3 筆、第二箱 3 筆；寬度改 5，會看見組內更多差別。請到「資料實驗室」調整分箱數，再觀察總筆數是否始終一樣。

## 常見誤解

空箱有意義，不應刪去後把兩側貼在一起。最高的箱是眾數組，不保證組中點就是精確的原始眾數。

## 知識連結

連到 [[frequency-polygons|次數多邊形]]：同一份分組表還能用組中點連線，但同樣會受分組影響。

## 來源與查核

原書《Online Statistics Education》，Histograms，本機 PDF 第 82–85 頁。章內作者依原書署名；David M. Lane 為專案主持及主要編者。本文為 Codex 依來源重新撰寫的繁體中文待審解說；標示為原創的情境不是原書案例。原書用語與公式的釐清見 `sources/READING_NOTES.md`。
