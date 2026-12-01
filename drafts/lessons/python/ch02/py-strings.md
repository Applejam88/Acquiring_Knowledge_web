---
{
  "id": "py-strings",
  "book": "python",
  "title": "字串運算：串接、重複與保留空白",
  "chapter": 2,
  "pages": [
    46,
    47
  ],
  "source_section": "2.8",
  "status": "draft",
  "subject": "programming",
  "summary": "字串的 + 表示串接，把兩段文字接起來；字串和整數相乘表示重複。這些符號與數字運算相似，卻有不同的規則與意義。Python 不會看到字串內容像數字，就自動改用數值加法。",
  "tags": [
    "Python 3",
    "2.8"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 113,
  "related": [
    {
      "id": "py-types",
      "type": "related",
      "reason": "型別決定 + 和 * 的操作。"
    },
    {
      "id": "py-composition",
      "type": "application",
      "reason": "先串接再輸出是組合運算的例子。"
    }
  ],
  "demo": "strings"
}
---

# 字串運算：串接、重複與保留空白

## 核心概念

字串的 + 表示串接，把兩段文字接起來；字串和整數相乘表示重複。這些符號與數字運算相似，卻有不同的規則與意義。Python 不會看到字串內容像數字，就自動改用數值加法。

串接時不會自動插入空白。`"早安" + "小林"` 是早安小林；如果要間隔，必須把空白或標點放進字串。引號中的空白屬資料，不是排版裝飾。

原書以數學類比介紹這些操作，也提醒類比有限。數字加法常可交換順序，字串串接一般不可："ab"＋"cd" 與 "cd"＋"ab" 不同。字串重複與數值乘法也不是相同定義；重複必須使用適當整數次數。

## 一起算／一起想

【本專案原創，Python 3】

```python
name = "小林"
message = "早安，" + name
print(message)
print("加油！" * 3)
```

第二行先產生完整字串，再讓 message 參照它。若想重複零次，結果是空字串；`"加油" * 2.5` 不符合這個整數重複操作。

## 常見誤解

"15"＋2 會遇到型別錯誤；"15"＋"2" 是 152，不是 17。字串在本章的操作不會自動轉成數字。

## 知識連結

[[py-types|值與型別：看起來像數字，不一定能相加]]：型別決定 + 和 * 的操作。

[[py-composition|組合：先求右側的值，再指定或輸出]]：先串接再輸出是組合運算的例子。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》2.8，本機 PDF 第 46–47 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
