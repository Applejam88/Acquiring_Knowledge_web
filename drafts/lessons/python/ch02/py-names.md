---
{
  "id": "py-names",
  "book": "python",
  "title": "名稱與關鍵字：讓程式可讀，也符合規則",
  "chapter": 2,
  "pages": [
    41,
    43
  ],
  "source_section": "2.3",
  "status": "draft",
  "subject": "programming",
  "summary": "名稱要能表達用途，例如 total_minutes 比 t 更容易理解。名稱區分大小寫，Count 和 count 是不同名稱。空白與連字號不能直接當成一般變數名稱的一部分；多個字常用底線連接。",
  "tags": [
    "Python 3",
    "2.3"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 108,
  "related": [
    {
      "id": "py-debugging",
      "type": "application",
      "reason": "非法名稱與遮蔽內建名稱，可能在不同階段造成問題。"
    }
  ],
  "demo": null
}
---

# 名稱與關鍵字：讓程式可讀，也符合規則

## 核心概念

名稱要能表達用途，例如 total_minutes 比 t 更容易理解。名稱區分大小寫，Count 和 count 是不同名稱。空白與連字號不能直接當成一般變數名稱的一部分；多個字常用底線連接。

Python 3 的一般識別名稱可以用字母或底線開頭，後面可包含數字，亦允許符合規則的 Unicode 字元。原書說一定以字母開始，漏了底線這種合法情況。這份陪讀範例以易攜、易輸入的 ASCII 小寫與底線為主。

關鍵字是語法保留名稱，例如 class、if、for，不能當一般變數。原書的 29 個關鍵字是歷史列表，Python 3 不沿用同一清單；print 現在是內建函式名稱。它不再是硬關鍵字，但拿來綁定值會遮蔽原有 print()，因此仍不建議。

## 一起算／一起想

【本專案原創】`student_count`、`_temporary`、`count2` 是合法名稱；`2count`、`student-count`、`class` 不能當這裡的一般指定目標。`print = 3` 雖可執行，接著 `print("hi")` 卻會因名稱已參照整數而失敗。這裡要分「非法」與「合法但不合適」。

## 常見誤解

不要拿舊書的關鍵字數量判斷目前版本。soft keyword 是特定語境保留，與一般硬關鍵字不同；本批不要求背完整清單。

## 知識連結

[[py-debugging|除錯：分清語法、執行與語意問題]]：非法名稱與遮蔽內建名稱，可能在不同階段造成問題。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》2.3，本機 PDF 第 41–43 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
