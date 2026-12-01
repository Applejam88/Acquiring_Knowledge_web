---
{
  "id": "py-formal-language",
  "book": "python",
  "title": "形式語言：符號合法與排列合法是兩回事",
  "chapter": 1,
  "pages": [
    34,
    36
  ],
  "source_section": "1.4",
  "status": "draft",
  "subject": "programming",
  "summary": "自然語言可以依語境、慣用語和省略補意思；程式語言則要求更明確的結構。先辨認基本符號（token），再看它們怎麼組合（語法），最後才討論意思。閱讀程式往往需要依括號和結構拆開，而不是像散文一樣一路往下讀。",
  "tags": [
    "Python 3",
    "1.4"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 103,
  "related": [
    {
      "id": "py-debugging",
      "type": "related",
      "reason": "語法錯誤與語意問題分開檢查。"
    },
    {
      "id": "py-precedence",
      "type": "application",
      "reason": "括號與優先順序決定運算式的結構。"
    }
  ],
  "demo": null
}
---

# 形式語言：符號合法與排列合法是兩回事

## 核心概念

自然語言可以依語境、慣用語和省略補意思；程式語言則要求更明確的結構。先辨認基本符號（token），再看它們怎麼組合（語法），最後才討論意思。閱讀程式往往需要依括號和結構拆開，而不是像散文一樣一路往下讀。

例如 `2 + * 3` 的符號各自常見，排在一起卻不是合法運算式。相反地，某個不被語言接受的字元，即使放在看似合理的位置，也可能失敗。合法的組成元素，不保證整句合法。

對原書「程式意思不依語境」的說法需補充：語法可嚴格規定，但實際結果仍取決於變數狀態、輸入和環境。`x + 1` 的結構相同，x 是 2 或 20 時結果不同；x 未綁定時則會遇到 NameError。精確規則不等於完全不需要上下文。

## 一起算／一起想

【本專案原創】中文「小明把門打開」能靠語序知道誰做什麼；「把小明門開打」雖然字都認得，結構卻混亂。這只是幫助理解語法的類比，不能用自然語言規則來判斷 Python 是否合法。對 Python 請用明確的括號、名稱和運算規則檢查。

## 常見誤解

人類看得懂意圖，不代表程式語法合法；語法合法，也不保證計算目標正確。

## 知識連結

[[py-debugging|除錯：分清語法、執行與語意問題]]：語法錯誤與語意問題分開檢查。

[[py-precedence|優先順序：次方是重要例外]]：括號與優先順序決定運算式的結構。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》1.4，本機 PDF 第 34–36 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
