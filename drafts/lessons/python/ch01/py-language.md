---
{
  "id": "py-language",
  "book": "python",
  "title": "Python 如何把想法變成可執行的指令？",
  "chapter": 1,
  "pages": [
    29,
    31
  ],
  "source_section": "1.1",
  "status": "draft",
  "subject": "programming",
  "summary": "這本書的目標不只是記住語法，而是練習把問題說清楚、拆成可完成的步驟，再用結果檢查想法。程式寫得出來，不代表問題就定義正確；先說明輸入、期待輸出和限制，往往比立刻打程式更重要。",
  "tags": [
    "Python 3",
    "1.1"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 100,
  "related": [
    {
      "id": "py-statements",
      "type": "related",
      "reason": "互動模式與腳本對輸出的行為，會在陳述式和運算式小節比較。"
    }
  ],
  "demo": null
}
---

# Python 如何把想法變成可執行的指令？

## 核心概念

這本書的目標不只是記住語法，而是練習把問題說清楚、拆成可完成的步驟，再用結果檢查想法。程式寫得出來，不代表問題就定義正確；先說明輸入、期待輸出和限制，往往比立刻打程式更重要。

高階語言使用較接近人類問題的符號，低階語言較接近機器指令。編譯與直譯是處理程式的方式，不應當成每種語言永遠不變的兩個盒子。Python 3 補充：常見的 CPython 會先編譯成位元碼，再交給虛擬機執行；原書逐行直譯的圖是入門模型，不是完整實作細節。

互動模式適合一次嘗試一個運算；腳本模式把步驟存成 .py，方便重跑與修改。Spyder、VS Code 是編寫和執行程式的環境，與程式使用哪個 Python 版本要分開確認。可攜性也有條件：外部套件、檔案路徑和作業系統功能仍可能不同。

## 一起算／一起想

【本專案原創，Python 3】先在互動視窗試 `2 + 3`，看到 5；若存成腳本，要用 `print(2 + 3)` 才明確輸出。提示符號 `>>>` 是互動視窗的提示，不要一起貼進 .py 檔。

```python
print(2 + 3)
```

輸出為 5。這個 Wiki 的逐步工具只追蹤預設例子；完整程式可複製到您自己的 Python 3 環境。

## 常見誤解

高階不表示一定較快或完全不需轉換。原書的 Python 2 啟動畫面是歷史版本，請勿照它安裝舊版。

## 知識連結

[[py-statements|陳述式：狀態改變，不一定有輸出]]：互動模式與腳本對輸出的行為，會在陳述式和運算式小節比較。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》1.1，本機 PDF 第 29–31 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
