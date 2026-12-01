---
{
  "id": "py-statements",
  "book": "python",
  "title": "陳述式：狀態改變，不一定有輸出",
  "chapter": 2,
  "pages": [
    43,
    44
  ],
  "source_section": "2.4",
  "status": "draft",
  "subject": "programming",
  "summary": "陳述式是程式執行的指令單位。指定式讓名稱綁定值；呼叫 print() 會顯示內容。兩者都是程式中的動作，但「做了事」和「螢幕有字」不能畫等號。",
  "tags": [
    "Python 3",
    "2.4"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 109,
  "related": [
    {
      "id": "py-expressions",
      "type": "contrast",
      "reason": "運算式的求值與陳述式的執行，需要分開理解。"
    }
  ],
  "demo": "display"
}
---

# 陳述式：狀態改變，不一定有輸出

## 核心概念

陳述式是程式執行的指令單位。指定式讓名稱綁定值；呼叫 print() 會顯示內容。兩者都是程式中的動作，但「做了事」和「螢幕有字」不能畫等號。

一般腳本依序執行。當您看到 price＝30 沒有輸出，不表示它沒有執行；可以在下一行用 print(price) 觀察。除錯時要選合適位置查看狀態，不能只因畫面沒變就重複執行一堆不確定的指令。

原書稱 print statement，這裡改用 Python 3 的 print() 函式呼叫。進一步說，print() 會產生輸出，但它的回傳值是 None；「畫面顯示什麼」與「運算得到什麼值」是不同層次，下一節會繼續比較。

## 一起算／一起想

【本專案原創】

```python
print(1)
x = 2
print(x)
```

輸出依序為 1 和 2；中間指定式改變狀態，不多顯示一行 2。把這三行一個個追蹤，比只記最後答案更能看懂流程。

## 常見誤解

每行不必都有輸出。以為指定式會顯示結果，常使初學者誤以為程式沒反應；一般指定式本身也不能當作一般算式塞進 print()。

## 知識連結

[[py-expressions|求值與顯示：互動視窗和腳本為什麼不同？]]：運算式的求值與陳述式的執行，需要分開理解。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》2.4，本機 PDF 第 43–44 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
