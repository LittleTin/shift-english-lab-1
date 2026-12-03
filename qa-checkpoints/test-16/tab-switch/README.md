# 第 16 回：真實 Chrome 分頁切換驗收

本機測試站釘選 `c215e062` 與 `31651b65` 的第 16 回音檔（出題鎖 `t16-q-lock-v2`）。不登入、不觸碰正式資料、不發布、不呼叫 TTS。候選站只加原有第 16 回圖表鉤子與快取索引更新；另有獨立的 G098 測試啟動器，不改題目、音檔、時序或正式 app。第 16 回在 `49664a73` 的三份通過紀錄保留為舊版證據。

需 Python 3.12+、Git、Chrome、PATH 上的 ffprobe。請用新目錄、新本機埠與隔離的瀏覽器測試資料：

```sh
git fetch origin main work-reading-qa
python qa-checkpoints/test-16/tab-switch/build.py --repo . --out ../shift-t16-tab-qa-c215e062
python -m http.server 8779 --bind 127.0.0.1 --directory ../shift-t16-tab-qa-c215e062
```

Windows 可用 `py -3` 代替 `python`。成功應有 200 題、54 組、454 frames、4746.493 秒、108 個獨立 Opus；核對 `smoke-build-c215e062.json` 與 `last-group-build-c215e062.json`，舊檔勿混用。既有 T16-49664a73 G001 真實切頁證據保留，新版兩回均各重測 G001 播放與手動暫停切頁。

## 同一時段的三組真人案例

以下前兩案使用同一版候選站的 `/last-listening-qa.html`，用新無痕環境、不同埠，或在下載原始紀錄後才開始另一個測試。先另開 `/_runtime-qa/witness.html` 為見證分頁。按 **Prepare final listening group (QA only)**，再按 **Start Formal Listening**。應從 G098 零秒自然起播，固定 1×，不要尋位或用擴充套件切頁。全長約 2:40.712；在約 2:24–2:30 點原生分頁列切到見證頁，等約 25 秒再手動返回。

1. **連續返回**：等待可信 G098 ended 發生在 hidden。返回後一直留在原頁，讓提示在前景累計至少 5,000 ms 才關閉並進 Q101、75:00；返回前不得有提示或閱讀轉場。
2. **提示中再切走**：重開一個測試會話，先照上步讓 G098 在背景自然播完再返回。提示開啟後約 1–2 秒再次手動切走，留在見證頁至少 6 秒，然後回到考卷。背景時間不能被計入；不得在背景關閉提示或進入閱讀。回到前景看完剩餘提示後才到 Q101、75:00。

3. **G001 播放和手動暫停各切一次**：另開新版 `/visibility-qa.html` 走 Full Test。播放與手動暫停期間各切到見證分頁約 10 秒再回；兩次倒數均停，播放中的游標繼續，手動暫停時游標不動，回來只手動續播。不得有額外 play、pause、seek 或 restart。

每案都在見證頁按 **Download raw witness JSON** 原樣存檔，各附 Chrome 版本、`/_runtime-qa/build-evidence.json` 與 `/_runtime-qa/last-group-evidence.json`。核對時須有可信 hidden／visible 和 ended。不要把控制器強制 visible 或合成事件當真人切頁。只以單調時鐘逐段加總前景，不可以首末影格的跨背景跨度替代。新版見證會另列 `visibleFrameSegments`；有中斷時舊式連續跨度留空。

```sh
python qa-checkpoints/test-16/tab-switch/verify_foreground_witness.py continuous.raw.json
python qa-checkpoints/test-16/tab-switch/verify_foreground_witness.py rehide.raw.json --require-rehide
node qa-checkpoints/test-16/tab-switch/expiry-regression-c215e062.cjs ../shift-t16-tab-qa-c215e062/assets/app.js
```

最後一行只驗確切候選程式的虛擬時鐘、視窗／儲存重建與事件條件，不代表真正 Chrome 重整、網路、手機或手動背景測試。另外分開記錄新版的考卷外閱讀到期行為。同一版原始真人見證才可驗本回背景行為。


## Practice Home 閱讀到期（獨立案例）

在同一版、全新隔離的測試資料中，使用正常 Full Test／Resume 入口。進入閱讀後先留下一筆已答正確、一筆已答錯誤及一筆未作答。從測驗頁離開至 Practice Home（保留進度，不手動交卷），讓原訂閱讀截止時間自然到期。頁面仍為 Home 時應打開 Reading · Time is up，而不是直接跳結果；原截止時間後不能再修改答案。用單調時鐘量測提示 DOM 開啟到關閉，不把未顯示時段算入。應只出現一筆結果，核對正確／錯誤／未答及原始答案。若透過測試 fixture 縮短初始剩餘時間，需另外標示為 QA 啟動配置，不是完整 75 分鐘自然流程，也不應操控正在執行的前端時鐘。此案例與聽力的真實分頁見證不是同一份證據。
