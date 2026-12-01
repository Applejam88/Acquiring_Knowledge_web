# 知序 · 多書學習 LLM Wiki v2

**公開待審預覽專案｜AI 協助整理，尚待人工審閱。**

本專案公開程式、來源紀錄及待審教材，供試讀、探索與提出修正。現有 49 節解說、附帶小檢查與練習尚未經維護者逐項審閱；內容可能有錯誤，請對照標示的原書位置。這不是官方翻譯或官方解答。公開預覽不會將教材改為核准，後續仍依逐項審閱流程修訂。

雙擊本資料夾的 **index.html**。閱讀、練習、統計／Python 示範、固定版 Three.js 與來源授權均內嵌；日常使用不需 Codex 或終端機。資料夾筆記需您主動選取並授權，瀏覽器不支援時有選檔匯入與下載備援。

## 現有教材

| 書籍 | 範圍 | 小節 | 原書題／提問 | 原創綜合題 | 原創小檢查 |
|---|---|---:|---:|---:|---:|
| Online Statistics Education | 第 1–3 章，PDF p10–163 | 32 | 78 | 0 | 32 |
| thinkCSpy | 第 1–2 章，PDF p29–50／書內 p1–22 | 17 | 5 | 8 | 17 |

49 節仍待人工審閱。穩定 ID、原書定位與教材授權不變；原始書籍未改動。首頁只留閱讀與選書入口，統計實驗與 Python 逐步示範由側邊「資料實驗室」進入。

## 知識地圖

節點顏色區分書籍，書內與跨書連線共用色系、基礎濃淡與粗細。點選書籍名稱或書籍節點，統一加深與該書相連的線條，再點恢復；不畫書籍背景框。六組跨書關係及理由保持不變。

修正選書後概念文字重疊：Three.js 的 Sprite.visible 現在總是明確布林值，避免 null 被渲染器當成可見。平時只顯示書名與章名，滑鼠移入或點選概念才顯示該概念名稱；其他關係在圖下方閱讀。SVG 備援可用滑鼠移入或鍵盤聚焦顯示概念名稱。位置、距離和大小不代表重要性。

## 筆記：資料夾中的單一 JSON

1. 到「我的筆記」，按「連接筆記資料夾」。在系統視窗選擇 **learning-wiki-v2/private/notes**，允許讀寫；若資料夾不存在可自行建立。不要選專案根目錄或其他私人資料夾。
2. 程式只讀寫 **learning-wiki-notes.json**，不枚舉其他檔案、不掃描子資料夾、不記住權限或在背景寫檔。連接時讀取該檔；沒有檔案時等到按存檔才建立。
3. 在教材底部輸入理解／疑問，先暫存瀏覽器。按「立即存檔（JSON）」或「儲存全部筆記 JSON」才寫入全部書籍共用的一份 JSON。
4. 寫入、關閉檔案、重新讀取內容並核對完全一致後，才清除瀏覽器中已存妥的筆記副本，以及該批筆記先前的衝突復原暫存。畫面仍保留在本次分頁記憶體中，供閱讀及繼續編輯。作答、自評、提示、已讀及繼續閱讀位置保留。
5. 存檔期間若繼續輸入，新變更會保留暫存並繼續提示存檔。寫入／核對失敗時不清暫存；若磁碟成功但瀏覽器清除失敗，明確顯示清除失敗。
6. **重新開啟或重新整理 HTML 後，再連接資料夾載入已存筆記。** 持久暫存已清除的筆記不會自行出現；無須重建 HTML。修改磁碟 JSON 後可按「重新讀取資料夾 JSON」。

讀取同小節不同內容時，先比較並由您選擇，不直接覆蓋。存檔前比對磁碟是否自上次讀取後改變；有外部修改、非本工具格式、未載入的既有小節或本版未知小節時，拒絕覆寫並保留瀏覽器內容。請避免多個視窗同時修改同一檔案：前置檢查不能取代跨應用程式鎖定。請自行另存定期備份；這是筆記檔案，不是原書或教材來源。

JSON 格式 format=learning-wiki-notes、version=2，notes 陣列只有 book、lesson、understanding、questions、updated；不含作答、自評、提示、已讀進度或復原暫存。仍可載入舊 version=1 JSON；只還原筆記。資料最多 32 MiB，每文字欄位最多 50,000 個 JavaScript 字元；檢查型別、版本、重複 ID、書籍對應，純文字跳脫顯示，不執行筆記內容。

### 瀏覽器支援與備援

資料夾讀寫以瀏覽器是否提供 showDirectoryPicker 決定，需主動按鈕操作與系統授權；拒絕或取消時保留原筆記。實際 file:// 開啟方式、權限與功能可用性需在使用者瀏覽器驗證。資料夾控制器不使用網路，也不以 fetch 讀本機檔案。

「選檔載入／下載備援」可讀取您自行選取的 JSON、下載全部筆記。下載只能確認已發起，不能確認實際保存，因此**備援下載不自動清除暫存**。舊 Markdown 的手動匯入仍在進階恢復，空白檔略過，不回寫原檔。這次依使用者授權清除原 private/notes 舊 Markdown 及 .previous；新 JSON 由使用者按存檔建立，不代填個人內容。

## 結束本次學習與瀏覽器紀錄

「結束本次學習」引導至「我的筆記」手動儲存。JSON 核對成功後可自行關閉分頁；程式不關閉分頁。「這次先不存檔」只略過目前修訂的離開提醒，後續輸入會重新提醒，不刪未存筆記。

直接關閉／重新整理只能顯示瀏覽器制式提醒，不能自訂文字、保證觸發、強制轉頁或在關閉時寫檔。未存變更仍暫存瀏覽器，不能只靠關閉事件備份。

「使用與更新方式」的學習紀錄清除需另外確認，只清 answers／progress／lastLesson，保留筆記與磁碟檔案；失敗則保留原狀，不影響其他儲存鍵。顯示的大小只是序列化文字估算，非磁碟實際用量。「專案檔案說明」只顯示固定用途，不掃描私人內容。

## 教材維護與審閱

流程：確認來源版本／授權 → 閱讀與編寫待審教材 → 更新索引與有理由的連結 → 建置預覽 → 使用者逐項審閱 → 更新明確核准內容並建置核准版。個人筆記不是來源事實，也不直接當核准教材。

把有合法保存依據的 PDF 放入 raw，指定書籍與章節，請 Codex 等工具確認版本／授權，讀書後編寫草稿、更新 registry／COVERAGE／索引／連結／審閱表並重建。使用指南的維護按鈕有操作說明。reviews/USER_REVIEW.md 以待審／需修改／核准記錄逐項決定；建置不等於核准或同意發布。

```powershell
python scripts/build.py --check
python -m unittest discover -s tests -v
node tests/stats.test.cjs
node tests/notes-json.test.cjs
node tests/notes-folder.test.cjs
node tests/graph.test.cjs
node tests/graph-three.test.cjs
node tests/multibook.test.cjs
python scripts/build.py
```

可用 --approved-only --output .work/approved-preview.html 另建核准版，目前核准數零。修改教材／介面需重建 HTML，寫筆記不需重建。

## Public 儲存庫與手動 Upload files

本專案採「公開待審預覽」定位，包含現有待審教材與原始碼；日後另可用 --approved-only 產生僅含明確核准教材的版本。允許公開預覽不等於核准教材，也不會放寬來源授權。原始書籍及個人資料不公開；保留 sources/licenses/ 和 web/vendor/ 的全部授權與必要保留章節。

目前只準備本機上傳材料，尚未建立、上傳或部署 GitHub。維護者可自行建立 Public 儲存庫，再用 Add file → Upload files 上傳。儲存庫簡介可使用：「以繁體中文陪讀統計與 Python 的學習 Wiki，結合概念解說、練習與 Three.js 知識地圖；AI 協助整理，教材尚待人工審閱。」

### 上傳範圍

| 項目 | 處理方式 |
|---|---|
| 根目錄七檔 | 上傳 .gitignore、AGENTS.md、index.html、LICENSE、README.md、THIRD_PARTY_NOTICES.md、VALIDATION.md |
| web/、drafts/、sources/ | 上傳完整公開素材；sources 包含來源紀錄及必要授權，沒有原始 PDF |
| scripts/、tests/、wiki/、questions/、templates/、logs/、dist/ | 上傳；dist 是另一份 HTML 建置成品 |
| reviews/ | 只上傳 REVIEW_CHECKLIST.md、REVIEW_LOG.md、SUBSECTION_REVIEW.md |
| raw/、private/、.work/ | 全部排除 |
| reviews/USER_REVIEW.md、reviews/review_versions.json | 個人審閱紀錄，排除 |
| __pycache__/、*.pyc、.env、原始 PDF／EPUB、筆記 JSON | 排除；個人筆記另行備份 |

python scripts/package.py 會產生只含上述允許範圍的 learning-llm-wiki-v2.zip。用檔案總管解壓縮到另一個資料夾，進入其中的 learning-wiki-v2，將裡面的檔案及資料夾上傳到 GitHub 儲存庫根目錄，保留資料夾層級。不是把 ZIP 檔本身當作展開後的專案上傳，也不要混入外層舊版專案。

本次封裝共 131 檔：第一批上傳 drafts 以外的 76 檔，第二批上傳 drafts 的 55 檔。GitHub 網頁每次最多 100 檔、單檔最多 25 MiB；若未來檔數增加，請依實際清單再分批。參考：[GitHub 官方上傳說明](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)。

每次提交前自己確認 Upload files 的待上傳清單，不把 .gitignore 當作網頁拖曳的自動過濾保證。python scripts/audit_files.py 只產生 .work/upload-audit.md 與 JSON 清單，不提交、不上傳；檔名清單也不代替授權與內容檢查。忽略規則不會取消既有追蹤，仍須檢查既有提交歷史。

下載專案的人第一次使用資料夾筆記時，可自行建立 private/notes，再從網頁連接；公開專案不附任何人的筆記或作答。閱讀及筆記操作不需 Codex；新增書籍和修改教材則需編修來源檔並重建 HTML。程式已在本機資料夾的使用者，可繼續使用原檔，不需另外下載 ZIP。

程式 MIT；統計原創解說 CC BY 4.0，原書素材公有領域；Python 改編教材 GNU FDL 1.1 或更新版本。完整版權、History、GNU FDL、三個英文不變章節原文／原頁及 Three.js MIT 均保留；CSP 只允許雜湊相符的內嵌程式，禁止對外連線。詳見 THIRD_PARTY_NOTICES.md、VALIDATION.md。
