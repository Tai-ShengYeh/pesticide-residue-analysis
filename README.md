# 食品多重殘留農藥檢驗 — 教學投影片（MOHWP0055.05）

亮色繁中互動投影片，講解衛福部公告檢驗方法 **MOHWP0055.05｜食品中殘留農藥檢驗方法－多重殘留分析方法(五)**（涵蓋 410 項農藥）：QuEChERS 前處理 + LC-MS/MS 與 GC-MS/MS。

🔗 線上：開啟本 repo 的 GitHub Pages 首頁（自動轉到 `slides.html`）。

## 內容（17 頁，SOIL 三段式）
動機（為什麼驗 410 種農藥）→ 方法全覽 → QuEChERS 六優點 → 前處理六步驟 → 鹽析原理 → dSPE 三淨化劑 → 🎮淨化劑配對 → LC vs GC 雙質譜 → 適用基質 → 品質管制 → 🎮觀念測驗 → 數據判讀(MRM/離子比/MRL) → 流程總覽表 → 自評 → CTA。

## 操作
← → / 空白鍵切頁　·　F 全螢幕　·　點兩側翻頁。內含 2 個前端即時計分小遊戲。

## 開發
- `build_deck.py` 為**唯一 source of truth**；改內容後 `python build_deck.py` 重新產生 `slides.html`。**勿直接改 slides.html**。
- 引擎：`soil_deck_common.py`（資料驅動，米底+青橘亮色投影片）。

## 來源與聲明
教學內容為**原創**，摘要自衛福部食品藥物管理署公告之 MOHWP0055.05 公定方法與一般 QuEChERS 文獻；本 repo **不含**影片內容或官方文件全文。供教學使用。
