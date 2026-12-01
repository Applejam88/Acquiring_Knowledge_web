---
{
  "id": "py-glossary-one",
  "book": "python",
  "title": "第 1 章名詞整理：把概念放回工作流程",
  "chapter": 1,
  "pages": [
    36,
    37
  ],
  "source_section": "1.6",
  "status": "draft",
  "subject": "programming",
  "summary": "本節把原書名詞重新按用途排列。問題解決（problem solving）是釐清問題、設計解法並表達步驟；演算法（algorithm）是通用步驟；程式（program）是用特定語言寫出的指令；腳本（script）是存成檔案的程式。",
  "tags": [
    "Python 3",
    "1.6"
  ],
  "sources": [
    "thinkcspy",
    "python3-reference"
  ],
  "updated": "2026-11-30",
  "origin": "gfdl-source-based-chinese-adaptation",
  "license": "GFDL-1.1-or-later",
  "order": 105,
  "related": [
    {
      "id": "py-program",
      "type": "related",
      "reason": "用程式與演算法的例子串起名詞。"
    },
    {
      "id": "py-debugging",
      "type": "related",
      "reason": "以錯誤現象辨認除錯類別。"
    }
  ],
  "demo": null
}
---

# 第 1 章名詞整理：把概念放回工作流程

## 核心概念

本節把原書名詞重新按用途排列。問題解決（problem solving）是釐清問題、設計解法並表達步驟；演算法（algorithm）是通用步驟；程式（program）是用特定語言寫出的指令；腳本（script）是存成檔案的程式。

高階／低階語言是抽象程度的比較；可攜性（portability）描述跨環境使用的能力。原始碼（source code）是可閱讀的程式文字；編譯（compile）、目的碼（object code）、可執行檔（executable）與直譯（interpret）描述處理與執行的角色，實際系統可混合多種步驟。

錯誤（bug）需要除錯（debugging）。語法（syntax）是結構規則，語意（semantics）是意思；語法錯誤、執行時錯誤（runtime error／exception）與語意錯誤，要依現象分辨。自然語言和形式語言對歧義與規則的容忍不同，token 是基本元素，parse 是分析結構。

原書最後的 print statement 是舊版術語；在這份 Python 3 陪讀，請對應到 print() 函式呼叫。不要只背中英對照，試著把每個詞放進您剛剛做過的例子。

## 一起算／一起想

【本專案原創】想求通勤平均是問題；「加總再除以天數」是演算法；寫成 .py 是腳本；少打一個括號是語法問題；拿錯天數是語意問題。用這樣的一個情境，可以把整章名詞串起來，而不是各背一句定義。

## 常見誤解

「可執行檔就是所有目的碼」只是入門簡化；目的碼可能還要連結。Python 虛擬機位元碼也不要直接當成 CPU 原生機器碼。

## 知識連結

[[py-program|程式與演算法：把大問題拆成小步驟]]：用程式與演算法的例子串起名詞。

[[py-debugging|除錯：分清語法、執行與語意問題]]：以錯誤現象辨認除錯類別。

## 來源與查核

依 Allen Downey、Jeffrey Elkner、Chris Meyers《How to Think Like a Computer Scientist: Learning with Python》1.6，本機 PDF 第 36–37 頁編寫。Python 3 補充依官方文件及本機 Python 3.13 驗證，與原書 Python 2 分開標示。此篇為待審改編，不是官方翻譯；GNU FDL 1.1 或更新版本，必要聲明、History 與不變章節見 sources/licenses/thinkcspy 及網站授權頁。
