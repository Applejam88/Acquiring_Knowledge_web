# 知識漫遊 · Learning LLM Wiki

以跨科探索為起點的個人學習 Wiki。國文、數學、英文概念以 Markdown 保存，透過 Three.js 知識地圖探索關聯，搭配逐步提示與原創單選練習。不依課綱或年級分類；網站沒有 LLM 聊天功能，不需要 API key。

## 直接開啟
雙擊專案根目錄的 **`index.html`** 即可使用，也可以單獨複製此 HTML 到其他位置開啟。`dist/index.html` 是相同成品，供網站部署使用。平常閱讀、搜尋與練習不需要終端機、Python 或本機伺服器。

HTML 已內嵌概念、題目、樣式與網站程式，不會再向本機讀取 JSON 或其他 JavaScript 檔案。Three.js 固定使用 0.180.0，3D 地圖仍需要網路載入 jsDelivr CDN；如無法載入，會自動使用平面地圖，閱讀與練習仍可使用。因此「單一 HTML」不表示 3D 功能完全離線。網站不使用遠端字型、追蹤服務或 LLM API；CDN 請求仍會向供應商揭露一般連線資訊。

`web/index.html` 是開發模板，**不是可直接使用的成品**；請開根目錄或 dist 內的 index.html。瀏覽器需啟用 JavaScript。

## 更新 Markdown 教材後
需要 Python 3.10 以上，無需安裝 Python 套件或 Node.js。執行一次：

```powershell
python scripts/build.py
```

這會重新產生根目錄與 dist 內的 index.html。重新整理已開啟的網頁，或再次雙擊即可看到新版。已複製到其他位置的舊 HTML 不會自行同步，需以新成品取代。請勿直接修改生成的 HTML；教材修改 Markdown，介面修改 web 內的原始檔，再重新建置。

`scripts/serve.py` 保留為可選的 HTTP 預覽工具，不是日常使用的必要步驟。

## 目前內容
15 篇概念草稿（每科 5 篇）、9 道原創練習草稿、3 條跨科探索路線。全部都尚待人工審查，沒有假裝已核准的教材。包含比例、函數、集合、條件與邏輯、機率、比喻、論點與證據、語意、摘要、因果等概念。

網站提供科目／關聯類型篩選、全文搜尋、點選節點、3D／平面切換、概念閱讀、逐層提示、作答回饋與待審清單。練習紀錄只保存在目前瀏覽器；瀏覽器資料清除、換裝置、搬動 HTML 或改網址後可能不在。file:// 本機檔案的 localStorage 保存行為也受瀏覽器政策影響，請使用「匯出練習紀錄」備份，並以「匯入備份」還原。網站不修改 Markdown、不提供伺服器帳號，也不會因為答對就核准教材。

## 如何讓 LLM 維護
在此資料夾開啟 Codex 等支援檔案工作的代理，先讀 `AGENTS.md`，再提出需求。例如：

> 請讀 AGENTS.md 與 wiki/index.md。以比例、英文比較句和國文類比為主題，檢查既有內容後建立跨科探索草稿。保留來源、標示類比的限制，不核准或發布，最後更新審查清單並驗證。

> 請檢查「math-probability」草稿的計算、前提、提示是否洩漏答案，並找出缺少的來源。只提出或建立草稿修訂，不自行改為 approved。

中文規範參考 Karpathy 的 [LLM Wiki 思想](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)，以原始來源、整理後 Wiki、代理規範分層；本專案另加入題庫、人工審查與網頁展示層。

## 資料夾
| 路徑 | 用途 |
| --- | --- |
| AGENTS.md | 中文代理維護規範 |
| index.html | 可雙擊開啟的單一 HTML 成品（自動生成） |
| sources/ | 來源登錄與權利查核；raw 僅限本機 |
| wiki/ | 核准概念、索引與探索頁 |
| drafts/ | 待審概念、題目與探索文章 |
| questions/ | 核准題庫（目前為空） |
| templates/ | 新內容範本 |
| reviews/ | 人工審查清單與歷史 |
| logs/ | 匯入與內容變更摘要 |
| web/ | Three.js／平面地圖與閱讀練習介面 |
| scripts/ | 建置、驗證、打包與可選的本機伺服器 |

## 審查與公開
1. 依 `reviews/REVIEW_CHECKLIST.md` 審閱；所有範例初始狀態都是 draft。
2. 明確核准後，由代理把概念移到 `wiki/concepts/<subject>/`、題目移到 `questions/`，將 status 改為 approved，填寫 reviewed_by、reviewed_at、review_note。相關先備概念亦須在核准集合中，避免正式版斷鏈。
3. 執行 `python scripts/build.py --check`。
4. 執行 `python scripts/build.py --approved-only`，在根目錄與 dist 產生只含核准教材的單一 HTML。未核准時出現空集合是預期行為。若要恢復含草稿預覽，再執行不帶此選項的建置。

預覽建置會包含待審內容，不能稱為正式教材。根目錄 index.html 與 dist 均為建置產物，預設不進 Git。Markdown front matter 使用可由標準函式庫解析的 JSON；範例見 templates。Markdown 閱讀器刻意只支援標題、清單、段落、粗體、程式碼、HTTP(S) 來源連結與概念雙括號連結，不執行原始 HTML 或 JavaScript。

## 放到 GitHub
將此專案原始碼上傳到您選擇的 repository；本次沒有替您建立或推送遠端 repository。`sources/raw/`、`private/`、API key 及個人練習備份不可提交。**公開 repository 中的 drafts 一樣是公開內容**，所以無授權原文也不能放進草稿。

附 `.github/workflows/validate.yml`，推送後驗證並提供僅含核准教材的 `approved-site` artifact。若要用 GitHub Pages，可下載 artifact，把其中的單一 index.html 部署至您選定的 Pages 分支／服務，或自行加入 Pages 部署工作；本專案未自動啟用部署。成品沒有本機相對資源依賴，也支援 repository 子路徑。公開單一 HTML 也會公開其中的題目答案與內嵌教材；請先確認狀態與權利。

## taiwan-exams 與其他來源
`sources/registry.json` 已登記指定題庫，但權利狀態為 unverified。本版未複製題幹、圖片、答案或解析。能公開下載不等於資料集各部分可任意再散布。後續應按考試類型及素材分別確認使用依據，再小量匯入；詳見 `sources/RIGHTS.md`。

本版教材與練習為本專案原創示例，未冒充出自任何教科書、考試或名家；資料登錄中的外部網址不是已取得全文授權或已逐項核實的保證。教材仍須審查。

## 檢查
```powershell
python scripts/build.py --check
python -m unittest discover -s tests -v
```

程式與本專案原創示範內容採 MIT；第三方程式依其各自授權。若您加入新的外部內容，必須另記其權利依據，不能自動套用 MIT。參閱 LICENSE 與 THIRD_PARTY_NOTICES.md。
