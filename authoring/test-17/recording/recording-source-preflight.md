# 第 17 回錄音前檢查

只使用開發分支 t17-q-lock-v1 釘選的三份逐組稿和 media-intake.json。先讀回該鎖定提交，比對位元組與 SHA-256；不可採用 prelock-recording 草稿。

1. 執行 `python3 qa-checkpoints/tools/audio-accent-preflight-v1.py authoring/test-17/recording`。Part 1／2 與正式引導、報號、念題適用 en-US；Part 3／4 共 14 種指定口音。核對每列原文、角色、聲線及次序。Part 1 念 Option A. 等；Part 2 念 A. 等，可用 say-as characters，不更動文字。209 列共享語音的 155 個間隔各 350 ms（16,800 取樣），每組末列無 break。
2. 頭尾各至少 2 秒（96,000 個解碼取樣），正式與練習獨立 Ogg Opus、48 kHz。練習只收共享語音；正式四個 Part 說明、不計分示範及 show/hide 僅 G001、69 個正式念題、99 個 8 秒作答留白及 Q100 10 秒之後才念結尾。示範四句間留 350 ms，別疊入合成附帶的尾端空白。不保留母帶。
3. 依 intake 交付 54 組 × 2 個 Opus 及 54 份收據。收據綁定出題鎖 commit、逐組稿雜湊、實際 48 kHz 邊界、SSML 及 PCM 雜湊、正式及練習檔 SHA-256。推送開發分支後逐檔讀回。
4. 只用 Azure 免費 F0，額度用完停止，不升級、不付費。dot 不合成。出題鎖只准交付錄音，不是媒體驗收、整回鎖或發布。正式時長、原生播放、ASR、全回時間軸留到第二階段。
