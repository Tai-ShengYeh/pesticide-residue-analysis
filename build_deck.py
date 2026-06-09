# -*- coding: utf-8 -*-
"""食品多重殘留農藥檢驗 MOHWP0055.05 — 亮色繁中教學投影片。
重用 soil_deck_common 引擎。原創教學內容，摘要自 TFDA 公告方法（非照搬原文）。
Run: python build_deck.py -> slides.html"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soil_deck_common as dc

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "slides.html")
MOT, ATT, ACT = "引起動機", "維持注意", "喚起行動"
S = []
def add(sec, inner, attr=""):
    S.append((sec, attr, inner))

# ---- workflow SVG (QuEChERS) ----
FLOW_SVG = """
<svg viewBox="0 0 920 150">
 <defs><marker id="aq" markerWidth="9" markerHeight="9" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="#8493ad"/></marker></defs>
 <g font-size="13" font-family="'Noto Sans TC',sans-serif">
""" + "".join(
    '<rect x="%d" y="46" width="120" height="58" rx="10" fill="%s" stroke="%s" stroke-width="2"/>'
    '<text x="%d" y="70" text-anchor="middle" class="lblb">%s</text>'
    '<text x="%d" y="89" text-anchor="middle" class="lbl" font-size="11">%s</text>' % (
        x, fill, stroke, x+60, t1, x+60, t2)
    for x, fill, stroke, t1, t2 in [
        (10, "#e7f0fe", "#1f6feb", "均質試樣", "magnetic/blender"),
        (170, "#e7f0fe", "#1f6feb", "乙腈萃取", "acetonitrile"),
        (330, "#fbeede", "#d9822b", "加鹽析劑", "MgSO₄·NaCl·citrate"),
        (490, "#fbeede", "#d9822b", "渦旋·離心", "分層 partition"),
        (650, "#e3f6ee", "#1f9d6b", "取上層", "乙腈相"),
        (790, "#e3f6ee", "#1f9d6b", "dSPE 淨化", "PSA/C18/GCB"),
    ]) + "".join(
    '<path d="M%d 75 h26" stroke="#8493ad" stroke-width="2.2" marker-end="url(#aq)"/>' % x
    for x in (132, 292, 452, 612, 772)) + """
 </g>
</svg>"""

LCGC_SVG = """
<svg viewBox="0 0 900 340">
 <defs><marker id="axr" markerWidth="9" markerHeight="9" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="#8493ad"/></marker></defs>
 <rect x="20" y="36" width="425" height="250" rx="14" fill="#fbeede" stroke="#d9822b" stroke-width="2"/>
 <rect x="455" y="36" width="425" height="250" rx="14" fill="#e7f0fe" stroke="#1f6feb" stroke-width="2"/>
 <text x="232" y="64" text-anchor="middle" class="lblb" font-size="16" fill="#d9822b">GC-MS/MS</text>
 <text x="232" y="84" text-anchor="middle" class="lbl">揮發性 · 非極性 · 熱穩定</text>
 <text x="668" y="64" text-anchor="middle" class="lblb" font-size="16" fill="#1f6feb">LC-MS/MS</text>
 <text x="668" y="84" text-anchor="middle" class="lbl">難揮發 · 極性 · 熱不穩定</text>
 <g font-size="13">
  <rect x="60" y="120" width="120" height="32" rx="9" fill="#fff" stroke="#d9822b"/><text x="120" y="141" text-anchor="middle" class="lblb">有機氯</text>
  <rect x="250" y="120" width="130" height="32" rx="9" fill="#fff" stroke="#d9822b"/><text x="315" y="141" text-anchor="middle" class="lblb">除蟲菊精</text>
  <rect x="95" y="186" width="160" height="32" rx="9" fill="#fff" stroke="#d9822b"/><text x="175" y="207" text-anchor="middle" class="lblb">多數有機磷</text>
  <rect x="505" y="120" width="140" height="32" rx="9" fill="#fff" stroke="#1f6feb"/><text x="575" y="141" text-anchor="middle" class="lblb">胺基甲酸鹽</text>
  <rect x="690" y="120" width="120" height="32" rx="9" fill="#fff" stroke="#1f6feb"/><text x="750" y="141" text-anchor="middle" class="lblb">三唑類</text>
  <rect x="505" y="186" width="130" height="32" rx="9" fill="#fff" stroke="#1f6feb"/><text x="570" y="207" text-anchor="middle" class="lblb">新菸鹼類</text>
  <rect x="665" y="186" width="160" height="32" rx="9" fill="#fff" stroke="#1f6feb"/><text x="745" y="207" text-anchor="middle" class="lblb">嘉磷塞(高極性)</text>
  <rect x="372" y="240" width="156" height="32" rx="9" fill="#f1f4f9" stroke="#8493ad" stroke-dasharray="4 3"/><text x="450" y="261" text-anchor="middle" class="lbl">部分農藥兩者皆可</text>
 </g>
 <line x1="450" y1="44" x2="450" y2="232" stroke="#8493ad" stroke-width="1.6" stroke-dasharray="5 4"/>
 <line x1="40" y1="312" x2="862" y2="312" stroke="#8493ad" stroke-width="2" marker-end="url(#axr)"/>
 <text x="48" y="332" class="lbl">低極性 · 易揮發</text>
 <text x="812" y="332" text-anchor="end" class="lbl">高極性 · 難揮發</text>
</svg>"""

# ---------------- 引起動機 ----------------
add(MOT, dc.cover("TFDA 公告檢驗方法 · MOHWP0055.05",
    "多重殘留<span style='color:var(--accent-2)'>農藥</span>檢驗",
    "Multi-residue Pesticide Analysis in Foods",
    "一套方法、一次檢出 <b>410 項農藥</b><br>QuEChERS 前處理 + LC-MS/MS 與 GC-MS/MS",
    ["QuEChERS","LC-MS/MS","GC-MS/MS","410 項農藥","2023 生效"]), ' data-cover="1"')

add(MOT, """<div style="text-align:center">
  <div class="kicker" style="justify-content:center">先想一想</div>
  <div class="hook">一次要驗 <span class="hi">410 種農藥</span>，怎麼辦到？</div>
  <p class="subtitle" style="max-width:780px;margin:22px auto 0">
  逐一檢驗 410 種農藥不切實際。多重殘留分析法用<strong>一套前處理 + 兩種質譜</strong>，
  在同一份樣品裡同時篩出數百種農藥——這就是 MOHWP0055.05 的核心。</p>
  <div style="margin-top:24px"><span class="pill">食安把關</span><span class="pill">法規 MRL</span>
  <span class="pill">進出口</span><span class="pill">蔬果穀豆茶</span></div></div>""")

add(MOT, dc.kt("為什麼重要", "為什麼需要多重殘留檢驗") +
    '<div class="grid3" style="margin-top:24px">' +
    dc.card("🛡️","食安把關","農藥殘留是蔬果最常見的不合格項目，需大量、快速篩檢") +
    dc.card("📏","符合法規","與<strong>最大殘留容許量(MRL)</strong>比對，判定是否合格","a") +
    dc.card("🌐","進出口貿易","各國 MRL 不同，出口前須以公定法確認","g") + '</div>' +
    '<div class="note" style="margin-top:22px">MOHWP0055.05 為衛福部公告方法，<strong>一套流程涵蓋 410 項農藥</strong>，'
    "適用蔬菜、水果、穀類、乾豆、茶類與香辛料及草本植物。</div>")

# ---------------- 維持注意 ----------------
add(ATT, dc.kt("方法全覽", "兩大步驟：前處理 + 雙質譜") +
    '<div class="grid2" style="margin-top:22px">' +
    dc.card("🧪","① QuEChERS 前處理","乙腈萃取 + 鹽析分層 + 分散固相萃取淨化，把農藥從複雜食品基質中萃出並去干擾","b") +
    dc.card("🔬","② 質譜分析","LC-MS/MS 與 GC-MS/MS 雙軌，以多反應監測(MRM)同時定性與定量數百種農藥","a") + '</div>' +
    '<div class="note" style="margin-top:20px">關鍵理念：<strong>前處理決定能不能測、質譜決定測得準不準</strong>。</div>')

add(ATT, dc.kt("QuEChERS", "QuEChERS 是什麼？") +
    '<p class="subtitle">名字就是它的六個優點（Anastassiades 等, 2003 提出）：</p>'
    '<div class="grid3" style="margin-top:14px">' +
    dc.card("⚡","Quick 快","步驟少、數十分鐘完成","b") +
    dc.card("👌","Easy 簡","操作簡單、易上手","b") +
    dc.card("💲","Cheap 省","試劑耗材便宜","b") +
    dc.card("🎯","Effective 有效","回收率佳、涵蓋廣","a") +
    dc.card("🛠️","Rugged 耐用","耐受不同基質","a") +
    dc.card("🦺","Safe 安全","少用有毒溶劑","a") + '</div>')

add(ATT, dc.kt("前處理流程", "QuEChERS 六步驟") +
    '<div class="svgwrap" style="margin-top:18px">' + FLOW_SVG + '</div>' +
    '<div class="note" style="margin-top:16px">均質後以<strong>乙腈</strong>萃取，加入<strong>鹽析劑</strong>使水相與乙腈相分層，'
    "離心後取乙腈上層，再用 <strong>dSPE</strong> 去除基質干擾。</div>")

add(ATT, dc.kt("鹽析原理", "為什麼加鹽就能分層") +
    '<div class="grid2" style="margin-top:16px">' +
    dc.card("🧂","MgSO₄ + NaCl","硫酸鎂大量吸水、放熱，降低乙腈與水互溶 → <strong>乙腈相浮出分層</strong>，農藥進入乙腈相","b") +
    dc.card("⚗️","檸檬酸鹽緩衝","緩衝 pH（EN 15662 式），<strong>保護鹼/酸敏感農藥</strong>，提高難測農藥的回收率","a") + '</div>' +
    '<div class="note" style="margin-top:18px">分層後，農藥被「鹽析」濃縮到上層乙腈，水溶性糖、酸等大半留在水相。</div>')

add(ATT, dc.kt("dSPE 淨化", "三種淨化劑各司其職") +
    '<div class="grid3" style="margin-top:24px">' +
    dc.card("🟦","PSA","一級/二級胺；吸附<strong>有機酸、糖、極性色素</strong>等干擾","b") +
    dc.card("🟨","C18","十八烷基；去除<strong>脂質、蠟質</strong>等非極性干擾","a") +
    dc.card("🟩","GCB","石墨碳黑；強力去<strong>色素(葉綠素等)</strong>，但會吸附<strong>平面結構農藥</strong>需取捨","g") + '</div>' +
    '<div class="note" style="margin-top:18px">依基質選配：高色素（茶、葉菜）才加 GCB，並注意平面農藥回收率下降。</div>')

add(ATT, dc.game_bucket_inner("g1","小遊戲 ①","dSPE 淨化劑配對", 6,
    "把「要去除的干擾物」分到對的淨化劑。點干擾物，再點淨化劑。"), ' data-game="g1"')

add(ATT, dc.kt("為何雙儀器", "LC-MS/MS vs GC-MS/MS") +
    '<table class="cmp" style="margin-top:16px">'
    '<thead><tr><th>面向</th><th>LC-MS/MS</th><th>GC-MS/MS</th></tr></thead><tbody>'
    '<tr><td>適合農藥</td><td class="c">極性、難揮發、熱不穩定</td><td class="c">揮發性、非極性、熱穩定</td></tr>'
    '<tr><td>導入方式</td><td>液相、電灑游離 ESI</td><td>氣相、電子游離 EI</td></tr>'
    '<tr><td>定性定量</td><td>MRM 多反應監測</td><td>MRM 多反應監測</td></tr>'
    '<tr><td>典型例子</td><td>嘉磷塞類、胺基甲酸鹽</td><td>有機氯、部分有機磷、除蟲菊精</td></tr>'
    '</tbody></table>'
    '<div class="note" style="margin-top:16px">農藥性質差異大，<strong>單一儀器涵蓋不了 410 種</strong>，故 LC 與 GC 雙軌互補。</div>')

add(ATT, dc.kt("分流示意", "哪些農藥上 LC？哪些上 GC？") +
    '<div class="svgwrap" style="margin-top:10px">' + LCGC_SVG + '</div>' +
    '<p class="cap" style="text-align:center;color:var(--ink-3);font-size:.85rem;margin-top:8px">'
    "示意圖：依農藥的極性與揮發性大致分流；嘉磷塞等極性農藥常需專屬 LC 條件，部分有機磷兩者皆可。</p>")

add(ATT, dc.kt("適用基質", "從好做到難做") +
    '<div class="grid3" style="margin-top:24px">' +
    dc.card("🥬","蔬菜·水果","高含水，QuEChERS 最典型的對象","b") +
    dc.card("🌾","穀類·乾豆","低含水，需先加水回潤再萃取","a") +
    dc.card("🍵","茶·香辛料·草本","高色素、高乾物，干擾多 → <strong>難度最高</strong>，需強化淨化","g") + '</div>' +
    '<div class="note" style="margin-top:18px">基質越複雜，<strong>淨化與基質效應校正</strong>越關鍵。</div>')

add(ATT, dc.kt("品質管制 QC", "確保「測得準」的四道關卡") +
    '<div class="grid2" style="margin-top:16px">' +
    dc.card("📈","回收率","加標回收須落在規範範圍（典型 <strong>70–120%</strong>），確認沒漏失","b") +
    dc.card("🧬","基質匹配標準品","用同基質配製標準品，<strong>補償基質效應</strong>(訊號增強/抑制)","a") +
    dc.card("🔍","定性離子比","定量/定性離子比例落在容許區間，避免誤判","g") +
    dc.card("📉","定量極限 LOQ","須低於對應 MRL，才能判斷是否超標","b") + '</div>')

add(ATT, dc.game_mcq_inner("g2","小遊戲 ②","觀念測驗", 4), ' data-game="g2"')

add(ATT, dc.kt("數據判讀", "怎麼判定「合格 / 超標」") +
    '<ul class="clean" style="margin-top:14px">'
    "<li>每種農藥取 <strong>一對定量離子 + 一對定性離子</strong>(MRM)</li>"
    "<li><strong>滯留時間</strong>與標準品一致、<strong>離子比</strong>落在容許區間 → 確認檢出</li>"
    "<li>以基質匹配檢量線換算<strong>殘留濃度</strong></li>"
    "<li>與該農藥於該作物的 <span class='em'>最大殘留容許量(MRL)</span> 比對 → 判定合格或超標</li></ul>"
    '<div class="note" style="margin-top:14px">「檢出」不等於「超標」——關鍵是濃度是否超過 MRL。</div>')

# ---------------- 喚起行動 ----------------
add(ACT, dc.cmp_inner("一張表回顧整個方法",
    [{"k":"stage","label":"階段"},{"k":"do","label":"做什麼"},{"k":"why","label":"目的"}],
    "MOHWP0055.05 多重殘留分析法流程總覽。", kicker="流程總覽"), ' data-game="cmp"')

add(ACT, dc.checklist_inner("今天你應該會…",
    ["說明為什麼需要多重殘留檢驗(食安/MRL/貿易)",
     "講出 QuEChERS 六個字母代表的優點",
     "依序說出 QuEChERS 六步驟前處理",
     "解釋鹽析(MgSO₄/檸檬酸鹽)如何分層",
     "區分 PSA / C18 / GCB 各去除什麼干擾",
     "說明為何要 LC-MS/MS 與 GC-MS/MS 雙軌",
     "由 MRM/離子比/MRL 判定合格與否"]))

add(ACT, dc.cover("下一步 · NEXT",
    "把方法<span style='color:var(--accent-2)'>用起來</span>", "",
    "📌 查 MRL：衛福部食品藥物管理署「食品中農藥殘留容許量標準」<br>"
    "🔗 搭配課程：GC 氣相層析、LC/HPLC、質譜原理<br>"
    "🧪 思考：你的樣品是高色素基質嗎？該不該加 GCB？",
    ["QuEChERS","dSPE","MRM","基質效應","MRL"]), ' data-cover="1"')

# ---------------- CFG ----------------
CFG = {
  "bucket": {
    "g1": {"cats":["PSA","C18","GCB"],
      "items":[{"t":"有機酸","c":"PSA"},{"t":"糖類","c":"PSA"},
        {"t":"脂質","c":"C18"},{"t":"蠟質","c":"C18"},
        {"t":"葉綠素","c":"GCB"},{"t":"類胡蘿蔔素(色素)","c":"GCB"}],
      "ok":"🎉 全對！PSA 去酸糖、C18 去脂蠟、GCB 去色素（但會吸平面農藥）。",
      "tip":"提示：PSA=胺基(去酸/糖)、C18=去脂、GCB=石墨碳黑(去色素)。"}
  },
  "mcq": {
    "g2":[
      {"q":"QuEChERS 這個名字代表什麼？","o":["一種農藥","Quick·Easy·Cheap·Effective·Rugged·Safe","一台質譜儀","一種溶劑"],"a":1,
       "e":"QuEChERS = 快速、簡單、便宜、有效、耐用、安全 的前處理法。"},
      {"q":"為什麼要同時用 LC-MS/MS 和 GC-MS/MS？","o":["比較貴","涵蓋極性/難揮發(LC)與揮發/非極性(GC)農藥","GC 比較準","隨便挑一台"],"a":1,
       "e":"410 種農藥性質差異大，單一儀器涵蓋不了，雙軌互補。"},
      {"q":"為什麼用「基質匹配標準品」定量？","o":["比較便宜","補償基質效應(訊號增強/抑制)使定量準確","讓顏色變深","加快速度"],"a":1,
       "e":"複雜基質會增強或抑制訊號，用同基質配標準品才能準確定量。"},
      {"q":"GCB 淨化劑的主要取捨是？","o":["完全沒缺點","去色素強，但會吸附平面結構農藥使其回收率偏低","只能用於水","會增加農藥"],"a":1,
       "e":"GCB 去色素效果好，但平面結構農藥也被吸附，需權衡。"}
    ]
  },
  "cmp": {
    "cols":[{"k":"stage"},{"k":"do"},{"k":"why"}],
    "rows":[
      {"stage":"萃取","do":"乙腈 + 鹽析分層","why":"把農藥萃進乙腈相"},
      {"stage":"淨化","do":"dSPE：PSA/C18/GCB","why":"去酸糖/脂/色素干擾"},
      {"stage":"分析","do":"LC-MS/MS + GC-MS/MS（MRM）","why":"同時定性定量數百農藥"},
      {"stage":"校正","do":"基質匹配標準品","why":"補償基質效應"},
      {"stage":"品管","do":"回收率 / 離子比 / LOQ","why":"確保結果可信"},
      {"stage":"判定","do":"與 MRL 比對","why":"合格或超標"}
    ]
  }
}

dc.build_html(
  {"title":"多重殘留農藥檢驗 MOHWP0055.05 · 食品農藥殘留教學",
   "brand":"PESTICIDE · MOHWP0055.05"},
  S, CFG, OUT)
