# Python 3 程式思考陪讀：第 1–2 章

本改編作品的原書：How to Think Like a Computer Scientist: Learning with Python。
原作者：Allen Downey、Jeffrey Elkner、Chris Meyers。
原出版者：Green Tea Press，Wellesley, Massachusetts。
改編／發行：學習 LLM Wiki contributors，Codex 協助編寫。
改編日期：2026-11-30。狀態：待審，不是官方翻譯，無原作者背書。

Copyright © 2002 Allen Downey, Jeffrey Elkner, and Chris Meyers.
Edited by Shannon Turlington and Lisa Cutler.
Cover design by Rebecca Gimenez.
Copyright © 2026 Learning LLM Wiki contributors, for modifications to the extent copyright exists.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with the Invariant Sections being “Foreword,” “Preface,” and “Contributor List,” with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in GFDL-1.1.txt and in the website section entitled “GNU Free Documentation License.”

本次 Python 改編教材（含段落、原書提問改編與此陪讀文件中的原創練習）依 GNU FDL 1.1 或更新版本提供，不改標 CC BY 或 MIT。網站應用程式與獨立原創示範程式碼另外採 MIT。其他獨立教材依各自聲明；不對整體彙編主張會限制各獨立作品自由的編輯著作權。

## History

2002：Allen Downey、Jeffrey Elkner、Chris Meyers，How to Think Like a Computer Scientist: Learning with Python，First edition，Green Tea Press，April 2002。

2008：同書 Second printing，August 2008。本機 thinkCSpy.pdf 共 280 頁，PDF 第 4 頁保留上述授權通知。原書提到 GNU FDL 附錄，本機目錄及末頁未包含該附錄，本改編另從 GNU 官方取得完整 1.1 授權文本。

2026：學習 LLM Wiki contributors（Codex 協助），Python 3 程式思考陪讀：第 1–2 章，發行者同改編者。閱讀原書 PDF p29–50（書內 p1–22），保留全部 1.1–1.6、2.1–2.11 小節及 1.3 的四個除錯子節；以繁體中文重新解說，將 Python 3 變更及原創情境分開標示。補充位元碼、名稱規則、print()、除法、次方結合與一般腳本求值等條件。未編寫其他章節的課程。

## Original network locations

原書 PDF：https://www.greenteapress.com/thinkpython/thinkCSpy.pdf
原書版權頁所列可編輯來源：http://www.thinkpython.com
原書前言所列 Open Book Project：http://www.ibiblio.org/obp
GNU 官方完整授權：https://ftp.gnu.org/gnu/Licenses/fdl-1.1.txt
本改編可編輯主檔：drafts/lessons/python/、drafts/exercises/python.json、drafts/checks.json 中 book=python 的項目、sources/licenses/thinkcspy/。

## Preserved Invariant Sections

Foreword：原書 PDF p5–6。
Preface：原書 PDF p7–12。
Contributor List：原書 PDF p13–18。

這些章節保留原英文標題與全文，不以翻譯取代。對應 .txt 是未改寫的 PDF 文字轉錄（保留原頁文字及行分隔）；invariant-pages 內 PNG 為完整原頁影像，供核對排版、連字及字形。單一 HTML 亦內嵌原文、完整原頁影像、聲明及授權，均可離線開啟。
