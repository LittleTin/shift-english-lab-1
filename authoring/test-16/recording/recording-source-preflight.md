# 第 16 回錄音前檢查

只依 `t16-q-lock-v1` 的三份逐組稿合成。先從 `work-reading-qa` 的出題鎖提交讀回 `recordingManuscripts` 與 `ownerAudioDelivery.repositoryPathIndex`，比對 SHA-256；不符即停。

- 依 `speech` 的序號、聲音、地區及 `text`。Part 1 念 `Option A.` 等標示；Part 2 字母可加 say-as characters，不改字。非末列間隔 16800（350 ms）；末列無 break。不保留母帶。
- 正式與練習逐組共用語音，各輸出獨立的 48 kHz Ogg Opus，頭尾靜音各至少 96000 解碼取樣。正式照 `formal` 順序。99 題各 8 秒，第 100 題 10 秒後才播結尾。G001 不計分示範僅正式播放，須保留 show/hide 事件；練習不混入任何正式專用段。
- 按 `media-intake.json` 的 108 個目的地及 54 份收據推到開發分支。收據記出題鎖 commit、稿本 SHA-256、實測解碼取樣邊界、來源 SSML／PCM 與正式、練習雜湊；重交也記被取代檔案。逐組讀回。F0 用盡即停止，不付費、不升級。

出題鎖不代表媒體驗收或發布。dot 不合成。交付後另驗實際語音、原生瀏覽器播放及正式時間軸。
