---
{
  "id": "py-hello",
  "book": "python",
  "title": "第一個程式：讓結果顯示出來",
  "chapter": 1,
  "pages": [
    36,
    36
  ],
  "source_section": "1.5",
  "status": "draft",
  "subject": "programming",
  "summary": "第一個程式通常只做一件事：顯示一段訊息。重點不是訊息多有用，而是理解「程式碼」和「輸出」不同。引號標示字串的邊界，print 顯示字串的內容；輸出通常不包含那對邊界引號。",
  "tags": [
    "Python 3",
    "1.5"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 104,
  "related": [
    {
      "id": "py-strings",
      "type": "related",
      "reason": "字串的引號、串接與重複，會在第 2 章延伸。"
    }
  ],
  "demo": null
}
---

# 第一個程式：讓結果顯示出來

## 核心概念

第一個程式通常只做一件事：顯示一段訊息。重點不是訊息多有用，而是理解「程式碼」和「輸出」不同。引號標示字串的邊界，print 顯示字串的內容；輸出通常不包含那對邊界引號。

本書寫 `print "Hello, World!"`，那是 Python 2 的 print 陳述式。這份陪讀以 Python 3 的 `print("Hello, World!")` 為主：呼叫 print 函式，用括號包住引數。語法有差異，顯示訊息的目的相同。

字串內想顯示引號，可以選另一種引號作邊界，或用跳脫字元。不要從 PDF 複製排版用彎引號直接當程式碼；範例使用程式能辨認的直引號。英文大小寫與標點也都是輸出的一部分。

## 一起算／一起想

【本專案原創，Python 3】

```python
print("今天開始學 Python")
print('他說："慢慢來"')
```

第一行顯示今天開始學 Python；第二行會保留字串內容中的雙引號。print 的預設結尾是換行，所以這兩次輸出分成兩行。

## 常見誤解

print 是把內容顯示到輸出，不代表一定送到印表機。Python 3 的 print 是函式，不應照原書把它列為硬關鍵字。

## 知識連結

[[py-strings|字串運算：串接、重複與保留空白]]：字串的引號、串接與重複，會在第 2 章延伸。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》1.5，本機 PDF 第 36–36 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
