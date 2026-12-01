---
{
  "id": "py-variables",
  "book": "python",
  "title": "變數是名稱與值的關聯，不是永遠不變的公式",
  "chapter": 2,
  "pages": [
    40,
    41
  ],
  "source_section": "2.2",
  "status": "draft",
  "subject": "programming",
  "summary": "指定（assignment）讓名稱綁定到一個值。`count = 2` 可以讀成「讓 count 參照整數 2」，不是宣告一條永遠成立的數學等式。再次指定同一名稱，名稱就改為參照新的值。",
  "tags": [
    "Python 3",
    "2.2"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 107,
  "related": [
    {
      "id": "variables",
      "type": "contrast",
      "reason": "統計變項是測量特徵，程式變數是名稱綁定；兩者角色不同。"
    },
    {
      "id": "py-expressions",
      "type": "related",
      "reason": "指定前先求右側運算式的值。"
    }
  ],
  "demo": "binding"
}
---

# 變數是名稱與值的關聯，不是永遠不變的公式

## 核心概念

指定（assignment）讓名稱綁定到一個值。`count = 2` 可以讀成「讓 count 參照整數 2」，不是宣告一條永遠成立的數學等式。再次指定同一名稱，名稱就改為參照新的值。

程式依執行當下的狀態計算右側，再把結果指定給左側。`total = price * count` 算出一個結果後，不會因 price 後來改變而自動更新 total。若要重新計算，必須再次執行指定式。

對初學者，畫名稱與值的狀態圖很有幫助；但「變數是一個固定型別的盒子」不是 Python 的完整模型。物件具有型別，名稱可以重新綁定到另一種物件；為可讀性，仍應讓名稱用途清楚，避免隨意切換意義。

## 一起算／一起想

【本專案原創】

```python
price = 30
count = 2
total = price * count
price = 40
print(total)
```

輸出仍為 60。最後只改 price，未重跑 total 的計算。逐步追蹤會顯示每次指定前後的狀態；再執行 `total = price * count` 才會得到 80。

## 常見誤解

指定不是動態試算表公式，也不是建立永久約束。統計變項描述對象特徵；Python 名稱參照值，兩者可以連結但不能當同一定義。

## 知識連結

[[variables|變項：您到底量了什麼？]]：統計變項是測量特徵，程式變數是名稱綁定；兩者角色不同。

[[py-expressions|求值與顯示：互動視窗和腳本為什麼不同？]]：指定前先求右側運算式的值。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》2.2，本機 PDF 第 40–41 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
