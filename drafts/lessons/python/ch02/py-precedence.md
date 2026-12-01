---
{
  "id": "py-precedence",
  "book": "python",
  "title": "優先順序：次方是重要例外",
  "chapter": 2,
  "pages": [
    45,
    46
  ],
  "source_section": "2.7",
  "status": "draft",
  "subject": "programming",
  "summary": "同一行有多個運算，必須先依結構決定順序。括號可明確指定一部分先算；乘除通常先於加減，同層乘除依左到右結合。清楚的括號能提高可讀性，不必把每個例子寫成猜謎。",
  "tags": [
    "Python 3",
    "2.7"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 112,
  "related": [
    {
      "id": "summation",
      "type": "analogy",
      "reason": "和加總公式一樣，括號位置會改變計算；兩者是運算閱讀的類比。"
    }
  ],
  "demo": "precedence"
}
---

# 優先順序：次方是重要例外

## 核心概念

同一行有多個運算，必須先依結構決定順序。括號可明確指定一部分先算；乘除通常先於加減，同層乘除依左到右結合。清楚的括號能提高可讀性，不必把每個例子寫成猜謎。

原書說同優先順序由左至右，這需要加上例外：Python 的次方 ** 由右向左結合。`2 ** 3 ** 2` 是 `2 ** (3 ** 2)`，得到 512；加上 `(2 ** 3) ** 2` 才是 64。

一元負號和次方也值得分開看。`-2 ** 2` 是 `-(2 ** 2)`，得到 −4；`(-2) ** 2` 得到 4。把運算式先寫成有括號的結構，再逐步計算，可以比只背「先乘除」更準確。

## 一起算／一起想

【本專案原創，Python 3】

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
print(2 ** 3 ** 2)
print((-2) ** 2)
```

輸出依序為 14、20、512、4。逐步追蹤會把內部求值過程拆成步驟，但這是解說視角，不代表每個中間步驟都是獨立 Python 陳述式。

## 常見誤解

PEMDAS 只是口訣，不能取代 Python 的完整結合規則；「一律由左往右」會把連續次方算錯。

## 知識連結

[[summation|看懂 Σ：把計算攤開來]]：和加總公式一樣，括號位置會改變計算；兩者是運算閱讀的類比。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》2.7，本機 PDF 第 45–46 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
