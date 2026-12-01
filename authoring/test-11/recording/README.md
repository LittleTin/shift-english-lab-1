# SHIFT 第 11 回獨立新版錄音交付

版本：`t11-ed2-q-lock-v1`。本回已完成**出題鎖**，不是整回正式鎖定，尚未有音檔，未部署。僅使用與 [出題鎖](../question-lock.json) 雜湊相符的逐組稿。

- [Q001–031（Part 1／2）](manuscript-001-031.json) · [Q032–070（Part 3）](manuscript-032-070.json) · [Q071–100（Part 4）](manuscript-071-100.json)
- 54 組，各交 `formal.ogg`、`practice.ogg` 一檔，共 **108 份 48 kHz Ogg Opus**。Git 交付以 [108 檔路徑對照表](media-intake.json) 為準；原稿內 `files` 是本地匯出檔名，不是 Git 路徑。同組正式與練習共用同一份台詞和聲線，只錄一次共用段，不重新配不同口音。
- 只念 `text` 欄位的英文，逐行依其講者、口音、播放等指定。每檔邊界各 2 秒靜音，一般段落間隔 350 ms。練習版沒有正式引導、報號、念題或正式作答留白。正式版依段落計畫播放，Q001–099 留白各 8 秒，Q100 留白 10 秒後才念結尾。
- G001 示範不計分。`show-unscored-example`／`hide-unscored-example` 只是畫面切點，不朗讀。[正式示範圖](../common/unscored-example/photo.jpg) 在示範時顯示，不混入計分 Q001。G059／G089 有圖表口述指示；Q086 念鎖定的新版地點問句，不念 Speech Studio 舊稿。
- Git 交付目錄沿用第 10 回資源布局：**Part 1／2** 進 `authoring/test-11/questions/QNNN/media/audio/`；**Part 3／4** 進 `authoring/test-11/groups/<group-id>/media/audio/`。兩者再依模式分入 `formal-groups/test-11/` 或 `practice-groups/test-11/`，檔名一律為 `<group-id>.ogg`。
- 各組切點與樣本清單放 `authoring/test-11/recording/intake-receipts/<group-id>.json`。音檔及切點交回 `work-reading-qa`，標 `t11-ed2-q-lock-v1`；各模式附實際 48 kHz 解碼樣本長度、段落切點、製作輸入雜湊及 Opus SHA-256。收檔後另做媒體、播放器、作答邏輯、完整正式時間軸與整回鎖定。沒有發布授權時不合併 `main`。
