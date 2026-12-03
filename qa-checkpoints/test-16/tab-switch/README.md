# 第 16 回：真實 Chrome 分頁切換驗收

本工具只建立本機測試站，不發布、不使用 Library、不呼叫 TTS，不需要登入。前端釘在 **49664a73**，保留正式音檔結尾容差、補等及正式聽力提示最少五秒的修正；音檔釘在 **31651b65**（出題鎖 **t16-q-lock-v2**）。建站時只加第 16 回圖表支援並重算 cache-buster；不改題目、音檔、正式時間軸或其他回次。見證腳本僅讀取播放器與畫面、把紀錄存於測試瀏覽器。

## 建站

需 Python 3.12+、Git、Chrome，另須安裝 FFmpeg 並將 `ffprobe` 放入 `PATH`（可先執行 `ffprobe -version` 確認）。於乾淨、已更新至 work-reading-qa 的專案 checkout 執行（不在既有工作目錄切分支，可另用 `git worktree add --detach ../shift-t16-qa-src origin/work-reading-qa`）：

```sh
git fetch origin main work-reading-qa
python qa-checkpoints/test-16/tab-switch/build.py --repo . --out ../shift-t16-tab-qa-49664a73
python -m http.server 8765 --bind 127.0.0.1 --directory ../shift-t16-tab-qa-49664a73
```

Windows 如使用 `py`，請以 `py -3` 替換 `python`。目的地必須是尚未存在的資料夾。腳本從釘選 Git 物件讀取，不改 checkout；音檔均來自分支上現有檔案。成功時應看到 **200 題、54 組、454 frames、4746.493 秒、108 個獨立音檔**。若檔案雜湊或驗證不符即停。生成的 HTML 與見證雜湊檔在 Windows、macOS、Linux 均使用 LF 換行，不必手動轉換。

## Chrome 實測

用測試專用 Chrome 或無痕視窗，直接以滑鼠點 Chrome 分頁列，不用自動化切頁，也不觸發合成事件。

1. 開 `http://127.0.0.1:8765/visibility-qa.html`，選第 16 回 **Keeping Services on Track → Full Test → Start Test → Start Formal Listening**。正式時長顯示 **79 min 7 sec**，第一組檔從零起播，固定 1×。
2. 播了約 5–10 秒後開啟下方 **Open native witness in a new tab**（也可手動在第二頁開 `http://127.0.0.1:8765/_runtime-qa/witness.html`）。確定以原生分頁列切到第二頁，停約 **10 秒**，再用分頁列切回。請不要同時點播放控制或讓題組在這 10 秒內自然完播。通過：原頁有可信的 hidden→visible；同一個 Opus 的游標持續前進；倒數不扣背景時間；沒有意外 pause/play/seek/restart。
3. 回到測驗頁按 **Pause Listening**，記下位置。仍用 Chrome 分頁列切出 **10 秒**後切回。通過：倒數和同一個音檔的游標不動、維持暫停、不自行播放或尋位；手動 **Resume Listening** 才從原位前進。
4. 請在見證頁按 **Download raw witness JSON**，原樣存檔，不要謄寫或只保留畫面的 recent。另附 Chrome 版本和 `_runtime-qa/build-evidence.json`。沒有可信的 hidden/visible 時請回報未驗，不以切畫面代替。若順手觀察到某組自然完播，附組別和下一組是否從零開始；不要跳音檔位置來替代自然收尾。

本包只有第 16 回媒體；舊回媒體請另於正式站驗證，不在本包測。立即關閉測試伺服器或 Chrome 無痕視窗即可清理。請勿登入正式帳號，也不用部署本包。

## 最後一組在背景自然播完

前兩個短切頁舊版驗收可作歷史證據，不能證明新版位元組已測。建議在新版各重做一次，兩次操作 10 秒即可。兩個短切頁案例不涵蓋「最後一組在背景自然播完」。使用同一個重建目錄和測試專用 Chrome，開新的無痕視窗至 `http://127.0.0.1:8765/last-listening-qa.html`。按 **Prepare final listening group (QA only)**，再按 **Start Formal Listening**。這會用實際考試播放器和完整 200 題啟動測試訪客會話，但從最後的 G098 自然起播（非播放中跳轉，不改播放器、媒體、作答時間、時鐘或通知）。不登入正式帳號。

等 G098 游標至約 2:24–2:30（全長約 2:40.712），手動點 Chrome 分頁列切至見證頁，等 25 秒後回測驗頁。通過須在紀錄中看到：G098 的可信 ended 出現在 hidden；返回前沒有到期提示；返回後有完整至少五秒的可見提示，接著才進閱讀第一題 Q101，顯示約 75:00。若沒有可信 hidden／visible 事件，只回報未驗，不以模擬代替。提示開啟後，保持分頁在前景直到進入 Q101。原始紀錄須有 `monoMs`（同一來源頁的單調時鐘）、`listening-notice-shown`、`listening-notice-closed`、`reading-q101`；開關差至少 5,000 ms，不能四捨五入。關閉紀錄也有 `visibleFrameSpanMs`，用連續前景的動畫影格補強；若影格不足以證明滿五秒，重測而不要把它當成通過。在見證頁按 **Download raw witness JSON**，另附 `build-evidence.json` 及 `last-group-evidence.json`；不必順播前 53 組。每個測試使用新的無痕視窗，下載該次原始檔後再關閉。專用頁使用另存的 app-final-qa.js，唯一增加的程式是讓測試會話從 G098 啟動；正式候選的 app.js 保持原樣。


預期的位元組基準見同目錄 `smoke-build-49664a73.json`；原來的 `smoke-build.json` 是 2140e09f 的歷史依據。自動觸發瀏覽器切頁或合成事件只可排查，不可取代此手動見證。
