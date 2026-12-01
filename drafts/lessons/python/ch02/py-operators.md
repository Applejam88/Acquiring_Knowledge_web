---
{
  "id": "py-operators",
  "book": "python",
  "title": "運算子與除法：先問結果的型別",
  "chapter": 2,
  "pages": [
    45,
    45
  ],
  "source_section": "2.6",
  "status": "draft",
  "subject": "programming",
  "summary": "運算子指定要做的操作，運算元是被操作的值。數學中的乘號在 Python 用 *，次方用 **；名稱出現在運算式中，會取得它當時所參照的值，再依規則計算。",
  "tags": [
    "Python 3",
    "2.6"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 111,
  "related": [
    {
      "id": "py-precedence",
      "type": "prerequisite",
      "reason": "複合運算要依優先順序理解。"
    },
    {
      "id": "py-types",
      "type": "related",
      "reason": "運算結果的型別與運算元、運算子相關。"
    }
  ],
  "demo": "division"
}
---

# 運算子與除法：先問結果的型別

## 核心概念

運算子指定要做的操作，運算元是被操作的值。數學中的乘號在 Python 用 *，次方用 **；名稱出現在運算式中，會取得它當時所參照的值，再依規則計算。

本機原書用 Python 2 的整數除法，59/60 得 0。Python 3 中，對本節的整數而言 `/` 執行一般除法並得到 float；`//` 是向下取整除法。這是版本差異，不是書中的數學算錯，也不能把舊結果直接放到 Python 3 示例。

向下取整是朝負無限大，不是簡單丟掉負數的小數部分。7//3 是 2，−7//3 是 −3；這個條件常被「去掉餘數」的口語說法掩蓋。除數為零則會引發錯誤。

## 一起算／一起想

【本專案原創，Python 3】

```python
minutes = 59
print(minutes / 60)
print(minutes // 60)
print(-7 // 3)
```

第一項約 0.9833333333333333；第二項 0；第三項 −3。百分比若要小數，使用 minutes * 100 / 60，不應為了複製舊書輸出而悄悄改成 //。

## 常見誤解

`//` 不保證所有型別組合都回傳 int；例如 7.0//3 是 2.0。這裡的 int 結果來自兩個整數運算元。

## 知識連結

[[py-precedence|優先順序：次方是重要例外]]：複合運算要依優先順序理解。

[[py-types|值與型別：看起來像數字，不一定能相加]]：運算結果的型別與運算元、運算子相關。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》2.6，本機 PDF 第 45–45 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
