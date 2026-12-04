# 第 19 回 b22d67dd：正式閱讀到期、提示中重整（Claude 本機自動化）

2026-12-04（UTC+09:00）18:27–19:56，在業主電腦上、獨立暫存 Chrome 158.0.8127.89，靜音，真實時間，沒有改時鐘、截止時間或儲存內容。建站同 `../README.md`（dot 工具 `80fba430`、main 43c5576a、音檔 b22d67dd）。從 last-listening-qa.html 讓第 98 組在前景自然播完，Q101 選 A（對）、Q102 選 B（錯，正解 A），按 Practice Home，等 75 分鐘自然到期；提示打開約 1.3 秒後重整，觀察器在重整後的文件一開始就裝好。點擊與讀取經 CDP。不是業主手動測試，也不含實體 iPhone。dot 在 76dae42d 說明這份不因 G074 換音重跑，保留原建站來源。

| 項目 | `headful/`（非無頭、螢幕外） | `headless-backup/`（無視窗備援） |
|---|---|---|
| 第 98 組在前景自然播完，聽力提示 | 150840.6 → 155893.3，5,052.7 ms，關閉後 4.8 ms 進 Q101 75:00 | 150805.9 → 155857.8，5,051.9 ms，關閉後 4.8 ms 進 Q101 75:00 |
| 到期時所在頁 | Practice Home | Practice Home |
| 截止到提示打開 | 427 ms | 387 ms |
| 重整後提示 | 1032.7 → 6092.1，**5,059.4 ms**（同頁單調時鐘） | 1034.5 → 6092.1，**5,057.6 ms** |
| 重整前後截止時間與答案 | 不變（1796381126630；A、B） | 不變（1796381692693；A、B） |
| 結果 | 只存 1 筆，1／200，作答 2 題 | 同左 |
| 最後再重整，再等約 15 秒 | 沒有再提示、active 為空、仍只有 1 筆 | 同左 |

- 兩份在不同埠和設定檔執行，時間錯開約 9.5 分鐘；同時還有其他切頁案例在跑。`headless-backup` 的 `-browser.json` 的 `args` 含 `--headless=new`，其中 `method` 沿用同一段文字寫 headful，以 `args` 為準。
- `aborted/` 三份沒有結果，不計入證據，原樣保留：
  - `homeexpiryA-wrong-test-arg`：測驗編號參數寫成 `t19`，題號會變成 `tt19-q101`；在作答前發現並停止。之後 `extra.cjs` 改成 `19`、`t19` 都可（流程不變，與 `../reload/extra.cjs` 相同）。
  - `homeexpiryA/B-savedir-missing`：重跑前誤刪了本機見證存檔資料夾，`/_save` 失敗，runner 在作答前停止。
  - 另有一次備援在錯的工作資料夾啟動、找不到 runner，沒有開瀏覽器，也沒有紀錄。
- 未涵蓋：其他頁面到期、儲存或題庫失敗、切走分頁中的到期、慢載入、實體 iPhone。

## SHA-256
- `aborted/homeexpiryA-savedir-missing.console.log` 31481e36915dfc2ede8b443adfcc3831a39b127062e8cc664619de464d0bb594
- `aborted/homeexpiryA-wrong-test-arg.console.log` a9b453b74e13bf538e11f9ec335dd64b4ec8a3f705d4d75f5f66e978f42b2f47
- `aborted/homeexpiryB-savedir-missing.console.log` 103eb028782195e55968fd52719a61f3926641bfdf20d97b8e9a3aeb958e2849
- `extra.cjs` b52e00ba82b6450067b9b123f7a4023ab4f0bb287ae87c094c7cabe8201f154b
- `headful/t19-homeexpiry-listening.raw.json` b78e9645be7b0ebe6652e7245b42545e1963bbb01c1887042156a2a67c9058ff
- `headful/t19-homeexpiry-reload-browser.json` 1b2b7cd6dc345a9560b22a7a41f6bcd6becb275c3ca179095e326f310ee3aa1f
- `headful/t19-homeexpiry-reload.console.log` 4ced60b1c21089ac67170323676aa33d3e7893249cc9b567141d52d910478048
- `headless-backup/t19-homeexpiry-listening.raw.json` 02d5e8e4b98b5350d00740c9a1dfb3957e3a388fe172fc8d93a1603e9bf134d4
- `headless-backup/t19-homeexpiry-reload-browser.json` 5750a8ad44a54b1f4bb91d5e1ea85c314e986e7d396c54fee36971c745560b3f
- `headless-backup/t19-homeexpiry-reload.console.log` 3fe869a140f6b5cda3be95031d77ed6f58882132869f0b0a73bfb584614f8f00
- `lib.cjs` eac35b9d1c18610a3401f65817e6175f7c2abd309133291c782a0efb14e28e04
