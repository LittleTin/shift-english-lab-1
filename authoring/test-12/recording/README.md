# SHIFT 第 12 回：出題鎖前候選包

這是固定來源 `9bf48584a0039b163dc3b650f62da34621e8c282` 的 **出題鎖前候選包**。結構預檢已通過，**尚未建立出題鎖，不可據此開始錄音**。沒有音檔、未做媒體驗收、未整回鎖定、未發布。

## 檔案
- `test-12-authoring-candidate-291.zip`：291 個 authoring 檔案，內含 200 題（聽力 100、閱讀 100）、73 個題組、圖像、分段錄音規格。ZIP 只有候選資料，不含音檔。
- `candidate-291.manifest.json`：每個檔案的相對位置、位元組數、SHA-256 與 Git blob ID；位置以 `authoring/test-12/` 為起點。
- `structural-preflight.receipt.json`：本地預檢結果、精確來源、證據位置檢查與各交付物雜湊。
- `canonical-intake-routes.json`：54 組各兩個交付位置，共 108 條；`ownerDropPath` 是交件壓縮包內的相對路徑，`canonicalGitPath` 是應映射的正式庫內路徑。
- `exact-source-provenance.json`：來源 commit、兩個查重修正包及其獨立複審證據的 SHA-256 與 Git blob ID。

## 僅在相同版本的出題鎖驗證通過後適用
1. 對照出題鎖與下列三份稿件的 SHA-256：`recording/manuscript-001-031.json`、`recording/manuscript-032-070.json`、`recording/manuscript-071-100.json`。每份的 `speech` 是正式／練習共用的原台詞、講者與口音；各模式的 `formal`／`practice` 定義片段順序。現行正式 Q092 念題以稿件為準，勿誤用其保留的歷史念題。Q061、Q096 有指定圖表。第 001 組正式檔含不計分示範；不另多交示範音檔。
2. 每組以 Ogg 容器封裝 Opus，共交 54 個正式及 54 個練習檔，解碼採樣率 48 kHz。檔案命名為 `<groupId>/formal.ogg`、`<groupId>/practice.ogg`；題組及交件路徑以路由清單為準。Part 1／2 歸題號的素材目錄，Part 3／4 歸題組的素材目錄。
3. 名目規格：每檔首尾各 2 秒（96,000 樣本）；逐段及標記轉場的指定間隔 350 ms（16,800 樣本）；正式 Q001–099 作答留白 8 秒（384,000 樣本），Q100 為 10 秒（480,000 樣本），後接結尾提示。練習檔不含正式引導、題號和作答留白。實際播放時間軸以成品解碼樣本和交件實測切點為準，不把這些名目值當成媒體驗收結果。
4. 交付時應同時提供逐組檔案 SHA-256、來源稿版本／雜湊、各段實測樣本起訖、角色及口音對應。媒體驗收另行進行；此包不代替驗收或批准發布。

## 重現本地預檢
從此工作目錄使用已固定的 `input`、`reading` 及指定圖像快取，先在空目錄執行 `python3 build.py <新聽力目錄> --overlay input`，再以 `join_reading.py` 綁定 `reading/manifest.json` 的 SHA-256，最後執行 `verify.py`、`audit_join.py` 與 `verify_combined.py`。全程不需寫入 Git 或呼叫 TTS。
