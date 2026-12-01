---
{
  "id": "py-comments",
  "book": "python",
  "title": "註解：說明意圖，也要跟程式一起更新",
  "chapter": 2,
  "pages": [
    47,
    48
  ],
  "source_section": "2.10",
  "status": "draft",
  "subject": "programming",
  "summary": "註解是寫給人看的說明。# 在字串外開始時，後面的內容直到該行結尾通常作為註解，不作程式運算。它可以獨立一行，也可以放在程式後面，說明為什麼這樣做。",
  "tags": [
    "Python 3",
    "2.10"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 115,
  "related": [
    {
      "id": "py-debugging",
      "type": "application",
      "reason": "註解可保留意圖，除錯仍需用測試觀察行為。"
    }
  ],
  "demo": null
}
---

# 註解：說明意圖，也要跟程式一起更新

## 核心概念

註解是寫給人看的說明。# 在字串外開始時，後面的內容直到該行結尾通常作為註解，不作程式運算。它可以獨立一行，也可以放在程式後面，說明為什麼這樣做。

好的註解保留單位、理由或限制，而不只是把符號念一次。若程式計算的是一天中的百分比，應說明分母與時間單位；如果故意用整除，說明為什麼只取完整單位。

註解不會替程式驗證邏輯，也不會因版本改變而自動修正。原書的「注意整數除法」搭配 Python 2 的 /；在 Python 3 改成 / 後，那段註解就不再準確，必須跟著改。# 如果在引號內，只是字串內容。

## 一起算／一起想

【本專案原創，Python 3】

```python
minutes = 59
whole_hours = minutes // 60  # 只保留完整的小時
print("# 這一段是文字，不是註解")
```

前一行確實整除，註解與程式一致；最後一行的 # 會被顯示，因為它位於字串內。

## 常見誤解

把註解寫成「一定得到正確結果」不會增加正確性；程式改了，過時的註解反而可能誤導。

## 知識連結

[[py-debugging|除錯：分清語法、執行與語意問題]]：註解可保留意圖，除錯仍需用測試觀察行為。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》2.10，本機 PDF 第 47–48 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
