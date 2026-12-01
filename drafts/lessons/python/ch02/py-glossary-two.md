---
{
  "id": "py-glossary-two",
  "book": "python",
  "title": "第 2 章名詞整理：從值走到可讀的程式",
  "chapter": 2,
  "pages": [
    48,
    49
  ],
  "source_section": "2.11",
  "status": "draft",
  "subject": "programming",
  "summary": "值（value）是處理的內容，型別（type）規定操作；浮點數（floating-point）是有限精度的數值表示。變數（variable）是參照值的名稱，指定（assignment）更新綁定，狀態圖（state diagram）記錄當下名稱和物件的關係。",
  "tags": [
    "Python 3",
    "2.11"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 116,
  "related": [
    {
      "id": "py-operators",
      "type": "related",
      "reason": "以運算子的型別規則檢查結果。"
    },
    {
      "id": "center-measures",
      "type": "application",
      "reason": "要保留平均的小數，不能把一般除法擅自換成整除。"
    }
  ],
  "demo": null
}
---

# 第 2 章名詞整理：從值走到可讀的程式

## 核心概念

值（value）是處理的內容，型別（type）規定操作；浮點數（floating-point）是有限精度的數值表示。變數（variable）是參照值的名稱，指定（assignment）更新綁定，狀態圖（state diagram）記錄當下名稱和物件的關係。

陳述式（statement）是指令單位；運算式（expression）求出值；求值（evaluate）依規則取得結果。運算子（operator）與運算元（operand）共同形成操作；優先順序（rules of precedence）與結合方向決定結構，不能只用視覺上由左往右猜。

關鍵字（keyword）保留給語法；向下取整除法（floor division）在 Python 3 用 //，遇負值仍是向負無限大取整。串接（concatenate）把字串首尾相接；組合（composition）把簡單部分形成較複雜操作；註解（comment）記錄人的說明。

原書詞彙中把 str 寫作 string、把整數除法描述為丟掉餘數，請以本節的型別名稱與向下取整規則釐清。這些差異影響程式結果，不只是翻譯用詞。

## 一起算／一起想

【本專案原創】看 `whole_hours = minutes // 60`：minutes 與 60 是運算元，// 是運算子，右側是運算式，整行是指定陳述式，whole_hours 是名稱。您可以用同一種拆法，解釋自己的平均數程式，並說清楚為什麼平均不用整除。

## 常見誤解

知道詞彙的中譯不等於會追蹤執行。請試著指出某個範例每一行的狀態與輸出，而不只背定義。

## 知識連結

[[py-operators|運算子與除法：先問結果的型別]]：以運算子的型別規則檢查結果。

[[center-measures|平均數、中位數、眾數各怎麼算？]]：要保留平均的小數，不能把一般除法擅自換成整除。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》2.11，本機 PDF 第 48–49 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
