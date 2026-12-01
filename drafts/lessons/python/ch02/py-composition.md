---
{
  "id": "py-composition",
  "book": "python",
  "title": "組合：先求右側的值，再指定或輸出",
  "chapter": 2,
  "pages": [
    47,
    47
  ],
  "source_section": "2.9",
  "status": "draft",
  "subject": "programming",
  "summary": "組合讓簡單操作形成更完整的工作：先算總分鐘，再印出文字；先算比例，再指定給名稱。原書把變數、運算式與陳述式分開介紹之後，在這裡把它們接起來。",
  "tags": [
    "Python 3",
    "2.9"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 114,
  "related": [
    {
      "id": "py-variables",
      "type": "related",
      "reason": "更新名稱前先求右側，因此 x=x+1 不是數學矛盾。"
    },
    {
      "id": "py-program",
      "type": "application",
      "reason": "把輸入、計算和輸出接成可檢查步驟。"
    }
  ],
  "demo": null
}
---

# 組合：先求右側的值，再指定或輸出

## 核心概念

組合讓簡單操作形成更完整的工作：先算總分鐘，再印出文字；先算比例，再指定給名稱。原書把變數、運算式與陳述式分開介紹之後，在這裡把它們接起來。

`print(hours * 60 + minutes)` 不是同時亂序做所有事情。先取得 hours、minutes 的值，依結構算出數字，再傳給 print()。指定式也先計算右側，再更新左側名稱。

本節的一般指定目標是名稱，不能把 `minutes + 1` 放在等號左邊。這是當前入門範圍的規則，不表示完整 Python 只允許名稱作指定目標；後續還有屬性、索引與拆解等形式，此批不提前展開。

## 一起算／一起想

【本專案原創】

```python
hours = 2
minutes = 30
total_minutes = hours * 60 + minutes
print("總分鐘：", total_minutes)
```

輸出「總分鐘： 150」。print 的兩個引數以預設空白分隔；這不是先把字串與整數做 +。用一行完成之前，可以先把中間結果命名，確認單位與意義。

## 常見誤解

`minutes + 1 = hours` 不能表達一般指定；若想把 minutes 增加 1，寫 minutes = minutes + 1。

## 知識連結

[[py-variables|變數是名稱與值的關聯，不是永遠不變的公式]]：更新名稱前先求右側，因此 x=x+1 不是數學矛盾。

[[py-program|程式與演算法：把大問題拆成小步驟]]：把輸入、計算和輸出接成可檢查步驟。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》2.9，本機 PDF 第 47–47 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
