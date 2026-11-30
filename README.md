# 知序 · 多書學習 LLM Wiki v2

直接雙擊本資料夾的 **index.html**。一般閱讀不需要終端機或安裝套件。外層舊網站保留；使用者已把 raw 移到本資料夾內，原始六個檔案內容未改動。

## 本次內容

| 書籍 | 範圍 | 教學 | 原書題／提問 | 原創綜合練習 | 原創小檢查 |
|---|---|---:|---:|---:|---:|
| Online Statistics Education | 第 1–3 章，PDF p10–163 | 32 節 | 78 | 0 | 32 |
| thinkCSpy | 第 1–2 章，PDF p29–50／書內 p1–22 | 17 節 | 5 個內文提問 | 8 | 17 |

全部教材待審。Python 主線採 Python 3，原書 Python 2 差異另行標示。其他三本書未整理，不由書名推測內容。

## 書籍導覽與互動

主要功能固定，章節依所選書籍產生。統計第 1 章與 Python 第 1 章各自獨立；搜尋可跨書，地圖／筆記可按書篩選。保留統計頁面與題目的原 ID，不重置原有筆記與進度。

統計有改數據、盒鬚／直方圖與轉換實驗。Python 有六種離線逐步追蹤：重新綁定、除法、字串、次方順序、三種錯誤、求值與輸出。可調畫面指定的參數，按上一／下一步看狀態，下載 .py 到 Spyder／VS Code 真正執行；它不是任意 Python 執行器。

## 筆記與保存

在小節底部寫理解與疑問。瀏覽器本機儲存仍使用原鍵 zhixu.learning-wiki.v2、筆記格式 version=1；舊 JSON 可繼續匯入。不同瀏覽器、移動 HTML 或 file:// 儲存政策可能影響可見紀錄，請先從原位置匯出 JSON，再到新位置匯入。

Markdown 筆記可交給 Codex 整理待審探索。點已閱讀／我已理解不會核准教材。筆記與作答不會自動傳送。

## 更新與審閱

讀來源／確認授權 → 編寫草稿 → 更新草稿索引／連結 → 建置預覽 → 使用者逐小節審閱 → 核准版建置。公開 GitHub 或網站是獨立動作，本次未建立或上傳任何儲存庫。

### 在一份 Markdown 記錄審閱

開啟 `reviews/USER_REVIEW.md`，按書籍找到小節 ID，在「本文」「小檢查」或題目「結果」填 **待審／需修改／核准**，並寫意見。不需要一次審完整本。本文涵蓋解說、範例與示範；小檢查和章節練習各自決定。不要修改 ID 與版本欄。

存檔後對 Codex 說：「請讀 reviews/USER_REVIEW.md，檢查內容版本，套用我的審閱結果並重新建置。」網頁與此 Markdown 不會自動同步。重新開啟建置後的 HTML，頁首依小節本文的實際核准數顯示「教材預覽｜已審閱 X／總節數」；核准專用版顯示「核准內容版｜X 節」。個人已讀與自評不算教材核准。

`python scripts/review.py --sync` 同步表格，不核准；不帶參數只檢查套用計畫。只有在使用者明確要求套用已填決定時，Codex 才執行 `python scripts/review.py --apply`，檢查版本、逐項移到核准區並寫必要紀錄，再驗證及建置。版本變了必須重新確認；需修改項目由 Codex 回查來源並整理修訂草稿，不能直接覆寫原核准版。

個人審閱表與版本紀錄不進 Git／ZIP，請另備份。從 GitHub／ZIP 新取專案若沒有此檔，可請 Codex 執行 `python scripts/review.py --sync` 重新產生；它依教材真實狀態重建，不帶回私人意見。

### 加入新書

將有合法保存依據的 PDF／EPUB 放入 `raw/`，在 Codex 開啟本資料夾，指定檔名、章節與學習目的。請 Codex 先確認版本與授權，再閱讀並產生待審教材、練習及必要互動，更新來源／COVERAGE／索引／跨書連結與審閱表，再建置預覽。新增檔案本身不會自動產生教材。可使用：

> 請整理 raw／【檔名.pdf】的【指定章節】，先確認實際版本、授權與專案規範；編寫自學解說、例子、逐步提示與練習，全部保持待審。更新索引、來源、跨書連結與 reviews/USER_REVIEW.md，重新建置單一 HTML，保留既有筆記與核准版本。

### 本機書架與空間

書籍導覽可本機隱藏／恢復，不影響別人的副本。設定保存於原筆記格式的新欄 `hiddenBooks`，完整 JSON 匯出包含它，匯入合併隱藏清單；舊 JSON 仍可用。隱藏後，筆記與進度保留，直接連結也能閱讀。

隱藏不釋放硬碟空間。「檔案與空間」列出該書建置時的個別 raw 檔名及教材路徑。先備份，再於檔案總管手動移除不需要的原書，已內嵌教材仍可讀；之後回查或新增章節前需還原來源。若要移除教材，請 Codex 先列影響，再處理共用題目、索引、連結與重建。不要直接刪除共用 JSON 或授權。網頁不掃描或刪除電腦檔案。

### GitHub 上傳前

建議先用私人儲存庫試用。`python scripts/audit_files.py` 產生 `.work/upload-audit.md` 與 JSON，分開列出實際檔案、ZIP 包含／排除、Git 已追蹤與暫存清單；工具不提交、不上傳。忽略規則不會自動取消既有追蹤；上傳前仍需檢查暫存內容與提交歷史。其他人可改自己的副本；修改您的儲存庫需有您授予的權限。

教材主檔為 Markdown，HTML 不自動偵測變動。Codex 更新後在本資料夾執行：

```powershell
python scripts/build.py --check
python -m unittest discover -s tests -v
node tests/stats.test.cjs
node tests/multibook.test.cjs
python scripts/build.py
```

Python 3 逐步結果另以 `python tests/verify_python_traces.py --node <node執行檔>` 對照實際 Python 執行。

預設更新根目錄及 dist/index.html，含清楚標示的草稿。`--approved-only --output .work/approved-preview.html` 可另建核准測試版；目前核准數為零。逐小節核准時只顯示已核准內容，其他連結變成未公開文字，不帶入其他草稿。

## 單一 HTML 與授權

教材、題圖、數據、統計與程式示範、必要的授權及保留章節都內嵌。只有 Three.js 0.160.1 立體圖需 CDN；失敗時顯示平面圖，閱讀和示範繼續可用。

程式 MIT；統計原創解說 CC BY 4.0，原書素材公有領域；Python 改編教材 GNU FDL 1.1 或更新版本，完整聲明、History、英文不變章節與原頁在 sources/licenses/thinkcspy，網站也可離線查看。不能把整個專案所有內容套成 MIT。

## ZIP 是可選副本

`python scripts/package.py` 產生當時版本的專案壓縮副本，不自動更新，不含 raw、private、.work、PDF／EPUB、個人審閱表與版本紀錄、瀏覽器筆記。您的程式已在本資料夾，無須另外下載 ZIP 才能使用。瀏覽器驗證範圍見 VALIDATION.md。
