---
{
  "id": "py-expressions",
  "book": "python",
  "title": "求值與顯示：互動視窗和腳本為什麼不同？",
  "chapter": 2,
  "pages": [
    44,
    44
  ],
  "source_section": "2.5",
  "status": "draft",
  "subject": "programming",
  "summary": "運算式是可以求出值的組合，可以是一個常數、一個名稱，或由運算子構成。`17`、`x`、`x + 1` 都可作運算式；名稱必須先有適當綁定，操作的型別也要相容。",
  "tags": [
    "Python 3",
    "2.5"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 110,
  "related": [
    {
      "id": "py-statements",
      "type": "contrast",
      "reason": "指定與輸出是不同動作。"
    },
    {
      "id": "py-types",
      "type": "related",
      "reason": "表示法有助分辨值的型別。"
    }
  ],
  "demo": null
}
---

# 求值與顯示：互動視窗和腳本為什麼不同？

## 核心概念

運算式是可以求出值的組合，可以是一個常數、一個名稱，或由運算子構成。`17`、`x`、`x + 1` 都可作運算式；名稱必須先有適當綁定，操作的型別也要相容。

互動模式常會自動顯示運算式的表示法，例如字串外圍保留引號，讓您辨認它的型別。print() 則把適合閱讀的內容寫到輸出。一般腳本中，單獨的 `1 + 1` 仍會求值，但不會因而自動顯示 2。

對原書「單獨運算式沒有做事」需要補充：它仍可能求值、呼叫函式或引發例外。例如腳本中單獨寫 `1 / 0` 仍會失敗；不能把「沒有輸出」誤解為「沒有任何效果」。本節只用簡單例子建立區分。

## 一起算／一起想

【本專案原創，Python 3】互動視窗輸入 `"早安"`，通常看到帶引號的表示；輸入 `print("早安")`，看到早安兩個字。若腳本寫 `"早安"`，一般沒有可見輸出；要明確顯示請呼叫 print()。

```python
message = "早安"
print(message)
```

不要把互動提示符號或顯示的表示法，一起當作要執行的程式碼。

## 常見誤解

求值不等於輸出。相同程式在 IDE 的選取執行視窗與完整腳本執行，顯示行為也可能不同，先確認執行方式。

## 知識連結

[[py-statements|陳述式：狀態改變，不一定有輸出]]：指定與輸出是不同動作。

[[py-types|值與型別：看起來像數字，不一定能相加]]：表示法有助分辨值的型別。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》2.5，本機 PDF 第 44–44 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
