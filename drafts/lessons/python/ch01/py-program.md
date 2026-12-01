---
{
  "id": "py-program",
  "book": "python",
  "title": "程式與演算法：把大問題拆成小步驟",
  "chapter": 1,
  "pages": [
    31,
    32
  ],
  "source_section": "1.2",
  "status": "draft",
  "subject": "programming",
  "summary": "程式是一組具體的指令，演算法則是一套解決某類問題的步驟。先把步驟用自然語言說清楚，再寫成 Python，能避免語法遮住真正的問題。演算法可以還沒有選定程式語言；程式必須服從選定語言的規則。",
  "tags": [
    "Python 3",
    "1.2"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 101,
  "related": [
    {
      "id": "descriptive",
      "type": "application",
      "reason": "程式可計算樣本摘要，仍須遵守描述統計的對象範圍。"
    },
    {
      "id": "py-composition",
      "type": "related",
      "reason": "複雜計算可以由簡單運算式組合。"
    }
  ],
  "demo": null
}
---

# 程式與演算法：把大問題拆成小步驟

## 核心概念

程式是一組具體的指令，演算法則是一套解決某類問題的步驟。先把步驟用自然語言說清楚，再寫成 Python，能避免語法遮住真正的問題。演算法可以還沒有選定程式語言；程式必須服從選定語言的規則。

原書用輸入、輸出、數學運算、條件與重複，說明複雜程式可以由較小動作組合。這不是要求您現在就學完迴圈或條件語法；前兩章先用順序執行的程式理解「每一步用到什麼、產生什麼」。

拆解後還要問假設。例如「算一週平均通勤時間」，是否只算上課日？缺值是否排除？單位是否一致？電腦很擅長照步驟做，但不會自動知道您把研究問題定義錯了。

## 一起算／一起想

【本專案原創】已知兩天通勤各為 20、30 分鐘。步驟是加總兩天時間、除以觀察天數、輸出平均。

```python
day_one = 20
day_two = 30
mean_minutes = (day_one + day_two) / 2
print(mean_minutes)
```

輸出 25.0。這只描述已記錄的兩天，不會自動成為未來所有日子的平均。

## 常見誤解

把程式順利跑完，不能當成演算法適合問題或推論正確的證明。這一節提到條件與重複，不代表這批已教完整語法。

## 知識連結

[[descriptive|描述統計：先把眼前資料說清楚]]：程式可計算樣本摘要，仍須遵守描述統計的對象範圍。

[[py-composition|組合：先求右側的值，再指定或輸出]]：複雜計算可以由簡單運算式組合。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》1.2，本機 PDF 第 31–32 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
