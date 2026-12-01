---
{
  "id": "py-debugging",
  "book": "python",
  "title": "除錯：分清語法、執行與語意問題",
  "chapter": 1,
  "pages": [
    32,
    34
  ],
  "source_section": "1.3",
  "status": "draft",
  "subject": "programming",
  "summary": "語法錯誤表示程式不符合語言結構，例如括號沒關；執行時錯誤是程式執行到某一步無法完成，例如除以零；語意錯誤則是程式跑完，卻不是您要的結果，例如把兩小時三十分算成 2＋30 分鐘。",
  "tags": [
    "Python 3",
    "1.3"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 102,
  "related": [
    {
      "id": "statistics",
      "type": "analogy",
      "reason": "像閱讀統計一樣，先釐清問題與證據；這是方法類比，不是正式推論。"
    },
    {
      "id": "py-expressions",
      "type": "related",
      "reason": "先弄清每個運算式的值，能幫助定位錯誤。"
    }
  ],
  "demo": "debugging"
}
---

# 除錯：分清語法、執行與語意問題

## 核心概念

語法錯誤表示程式不符合語言結構，例如括號沒關；執行時錯誤是程式執行到某一步無法完成，例如除以零；語意錯誤則是程式跑完，卻不是您要的結果，例如把兩小時三十分算成 2＋30 分鐘。

這三種分類有助於縮小檢查範圍，不是互斥到永遠只能有一個問題。先記下期待結果與實際結果，再縮小到能重現的例子。一次改一件事，預測改完會發生什麼，再執行觀察，比漫無目的地換符號有效。

Python 3 補充：執行一整份普通腳本時，會先解析／編譯該執行單位；後面若有語法錯誤，不能以為前面的 print 一定先執行。執行時例外通常在到達該行後才發生，前面已完成的動作則可能已留下輸出。分段執行的互動視窗又是另一種情況。

## 一起算／一起想

【本專案原創】`print(1 + )` 是語法錯誤；`print(1 / 0)` 會遇到 ZeroDivisionError；`total_minutes = 2 + 30` 可執行，但若目標是兩小時三十分，應先換單位，得到 `2 * 60 + 30`。

先自己分類，再使用逐步追蹤切換三種錯誤。語意問題的判斷需要人提出目標，執行器不會憑空知道您期待 150。

## 常見誤解

沒有紅字不代表正確。也不要把原書對早期簡單程式「執行時錯誤較少」的說明，當成 Python 不會在執行時失敗。

## 知識連結

[[statistics|統計在回答什麼問題？]]：像閱讀統計一樣，先釐清問題與證據；這是方法類比，不是正式推論。

[[py-expressions|求值與顯示：互動視窗和腳本為什麼不同？]]：先弄清每個運算式的值，能幫助定位錯誤。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》1.3，本機 PDF 第 32–34 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
