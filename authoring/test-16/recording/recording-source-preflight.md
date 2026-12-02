# 第 16 回 v2 錄音前檢查

本次只依 **t16-q-lock-v2** 的逐組稿補錄；保留 `locks/t16-q-lock-v1.json` 與原始鎖定提交 `f2b6bbce21f510dbf5ea9cc6d2ae66c5cc8066bc`。先從 `work-reading-qa` 的 v2 鎖定提交讀回出題鎖、三份 `recordingManuscripts`、`audioConfiguration` 與 `ownerAudioDelivery.repositoryPathIndex`，比對位元組與 SHA-256。不符即停止。

1. 先執行 `python3 qa-checkpoints/tools/audio-accent-preflight-v1.py authoring/test-16/recording`。必須通過：Part 1／2 與正式引導、報號、念題均為 en-US；Part 3／4 合計正好 14 種指定口音；每列聲線與宣告地區一致，兩個模式共用同組台詞。再對照 `audio-configuration-v2.json` 的每列變更與原稿，核對同一角色的男女聲不變。
2. 只補錄 `media-intake.json` 中標示 `replace-both` 的 17 組（34 個 Ogg Opus 和 17 份收據）；只改列出的聲線，台詞、角色、順序和題號不變。G019 只改問句的聲線。採共享語音組檔的工作流可重合成該組的共用語音，但不得改未列聲線。沿用正式專用引導、報號、念題等原語音段，不另做 TTS。Part 1 念 `Option A.` 等標示；Part 2 字母可加 say-as characters，不改字。非末列間隔 16800（350 ms），末列不加 break。
3. 正式／練習各輸出獨立的 48 kHz Ogg Opus，頭尾靜音各至少 96000 解碼取樣。正式依 `formal` 順序，99 題各 8 秒，第 100 題 10 秒後才播結尾。G001 仍是原檔；不計分示範僅正式播放，保留 show/hide 事件。不保留母帶。
4. 其餘 37 組（74 檔、37 收據）只讀回，不重送、不重寫 v1 收據。用每組 `groupBinding.previousDelivery` 與逐路徑舊雜湊比對 ace08af1。新收據綁 v2 出題鎖 commit、該檔稿本 SHA-256、實際解碼取樣邊界、來源 SSML／PCM，並列 `replaces` 的兩個原檔 SHA-256（要從原始提交的實際位元組驗證，不可用重封裝檔代替）。只提交 34 個新音檔和 17 份新收據，提交後讀回全套 108 檔及 54 收據。
5. F0 額度用盡即停，不付費、不升級。dot 不合成。補錄 **不等於媒體驗收或發布**；交付後另做新檔盲測 ASR、混合收據驗證、原生瀏覽器播放和整回時間軸（含總長實測），以及未結案的 G038／Q039。全部通過才能正式整回鎖定。
