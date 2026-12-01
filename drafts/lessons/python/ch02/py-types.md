---
{
  "id": "py-types",
  "book": "python",
  "title": "值與型別：看起來像數字，不一定能相加",
  "chapter": 2,
  "pages": [
    39,
    40
  ],
  "source_section": "2.1",
  "status": "draft",
  "subject": "programming",
  "summary": "值是程式處理的內容，型別規定這個值可做哪些操作。前兩章的核心是整數 int、浮點數 float、字串 str。`17` 和 `\"17\"` 看起來相近，前者是數字，後者是兩個字元組成的字串。",
  "tags": [
    "Python 3",
    "2.1"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 106,
  "related": [
    {
      "id": "py-strings",
      "type": "contrast",
      "reason": "同一符號對字串與數字有不同操作。"
    },
    {
      "id": "variables",
      "type": "contrast",
      "reason": "統計的變項分類不是 Python 的 int/float/str 型別分類。"
    }
  ],
  "demo": null
}
---

# 值與型別：看起來像數字，不一定能相加

## 核心概念

值是程式處理的內容，型別規定這個值可做哪些操作。前兩章的核心是整數 int、浮點數 float、字串 str。`17` 和 `"17"` 看起來相近，前者是數字，後者是兩個字元組成的字串。

Python 3 的 `type(17)` 顯示 `<class 'int'>`，與原書的 `<type 'int'>` 顯示形式不同。型別不是看變數名字猜，而是看當下所參照的物件。相同的 + 對數字可以加總，對字串則串接。

浮點數是以有限精度表示數值，不保證每個十進位小數都精確。這批先認得 int／float 的差別，不把 3.0 只因沒有小數部分就當 int。大數字不在程式中用逗號當千分位；Python 3 可用底線如 `1_000_000`。逗號有其他語法意義。

## 一起算／一起想

【本專案原創】

```python
print(17 + 3)
print("17" + "3")
print(type(3.0))
```

依序得到 20、173、<class 'float'>。第一種是數值加法，第二種串接文字；字串顯示出來仍像數字，不能只看輸出外觀判斷型別。

## 常見誤解

float 不等於精確的小數。`"15" + 2` 不會自動變成 17；型別轉換將在後續內容另教。

## 知識連結

[[py-strings|字串運算：串接、重複與保留空白]]：同一符號對字串與數字有不同操作。

[[variables|變項：您到底量了什麼？]]：統計的變項分類不是 Python 的 int/float/str 型別分類。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》2.1，本機 PDF 第 39–40 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
