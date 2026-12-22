"""Build zero-CDN single-file interactive Poetry Math Studio HTML with embedded Books I-XVI telemetry."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def build_studio_html(data: dict[str, Any]) -> str:
    """Render analysis/web/poetry-math-studio.html with grounded Books I-XVI JSON embedded."""
    embedded = {
        "corpus_summary": data["corpus_summary"],
        "books": data["books"],
        "cross_book_dk_matrix": data["cross_book_dk_matrix"],
        "top_15_uniqueness_confident": data["top_15_uniqueness_confident"][:10],
        "top_15_resonance_confident": data["top_15_resonance_confident"][:10],
        "summary_sha256": data["summary_sha256"],
    }
    embedded_json = json.dumps(embedded, ensure_ascii=True, separators=(",", ":")).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'self'; form-action 'self';">
  <title>Poetry Math Studio: Poetic Resonance R(w) &amp; Word Uniqueness U_K(W)</title>
  <style>
    :root {{
      --bg: #0b1018;
      --bg-soft: #121a28;
      --card: #152033;
      --card-hi: #1b2942;
      --border: #2b3f63;
      --ink: #eef4fc;
      --muted: #a4b8d6;
      --gold: #f5c768;
      --aqua: #5edaf0;
      --mint: #72e5a7;
      --coral: #f57d91;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
      background: radial-gradient(circle at 18% 0%, #1b2b46 0%, var(--bg) 58%);
      color: var(--ink);
      line-height: 1.58;
    }}
    .shell {{ max-width: 1200px; margin: 0 auto; padding: 24px 18px 64px; }}
    .topbar {{
      display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
      gap: 16px; padding-bottom: 18px; border-bottom: 1px solid var(--border);
    }}
    h1 {{ margin: 0; font-size: 1.6rem; letter-spacing: -0.02em; }}
    h2 {{ margin: 0 0 12px; font-size: 1.15rem; color: var(--gold); }}
    h3 {{ margin: 0 0 8px; font-size: 0.98rem; color: var(--aqua); }}
    .tagline {{ margin: 4px 0 0; color: var(--muted); font-size: 0.92rem; max-width: 66ch; }}
    .tabs {{ display: flex; flex-wrap: wrap; gap: 8px; }}
    button {{
      font-family: inherit; font-size: 0.88rem; font-weight: 600;
      min-height: 44px; padding: 9px 16px; border-radius: 10px;
      border: 1px solid var(--border); background: var(--card); color: var(--ink);
      cursor: pointer; transition: border-color 0.15s ease, background 0.15s ease;
    }}
    button:hover {{ border-color: var(--aqua); }}
    button:focus-visible, textarea:focus-visible {{
      outline: 2px solid var(--gold); outline-offset: 2px;
    }}
    .tab-btn[aria-selected="true"] {{
      background: linear-gradient(135deg, #21385b, #172842);
      border-color: var(--aqua); color: var(--aqua);
    }}
    .btn-gold {{ background: var(--gold); color: #161208; border-color: var(--gold); }}
    .chip {{
      min-height: 36px; padding: 6px 12px; font-size: 0.8rem; border-radius: 999px;
      background: var(--bg-soft); color: var(--muted);
    }}
    .view {{ display: none; margin-top: 22px; }}
    .view.active {{ display: block; }}
    .layout {{ display: grid; grid-template-columns: 1.05fr 0.95fr; gap: 22px; }}
    @media (max-width: 920px) {{ .layout {{ grid-template-columns: 1fr; }} }}
    .panel {{
      background: var(--card); border: 1px solid var(--border);
      border-radius: 16px; padding: 20px;
    }}
    .preset-strip {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 12px; }}
    textarea {{
      width: 100%; min-height: 240px; padding: 14px; border-radius: 12px;
      background: #0c1320; color: var(--ink); border: 1px solid var(--border);
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 0.96rem; line-height: 1.62; resize: vertical;
    }}
    .eq-bar {{
      margin-top: 14px; padding: 12px 14px; border-radius: 12px;
      background: var(--bg-soft); border: 1px solid var(--border);
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 0.8rem; color: var(--muted); overflow-x: auto;
    }}
    .hero-grid {{
      display: grid; grid-template-columns: 1fr 1fr; gap: 12px;
    }}
    @media (max-width: 560px) {{ .hero-grid {{ grid-template-columns: 1fr; }} }}
    .metric-card {{
      background: var(--card-hi); border: 1px solid var(--border);
      border-radius: 14px; padding: 14px 16px;
    }}
    .metric-label {{ font-size: 0.78rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.05em; }}
    .metric-val {{ font-size: 2.1rem; font-weight: 800; color: var(--gold); line-height: 1.1; margin-top: 4px; }}
    .metric-val.aqua {{ color: var(--aqua); }}
    .metric-sub {{ font-size: 0.82rem; color: var(--muted); margin-top: 4px; }}
    .meters {{ margin-top: 16px; display: grid; gap: 11px; }}
    .meter-head {{ display: flex; justify-content: space-between; font-size: 0.85rem; color: var(--muted); margin-bottom: 4px; }}
    .meter-track {{ height: 10px; border-radius: 999px; background: #0b121e; overflow: hidden; border: 1px solid #223552; }}
    .meter-fill {{ height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--aqua), var(--mint)); transition: width 0.2s ease; }}
    .token-cloud {{
      display: flex; flex-wrap: wrap; gap: 6px; margin-top: 14px;
      padding: 12px; border-radius: 12px; background: var(--bg-soft); border: 1px solid var(--border);
      max-height: 185px; overflow-y: auto;
    }}
    .tok {{ padding: 3px 9px; border-radius: 999px; font-size: 0.81rem; border: 1px solid transparent; }}
    .tok-spark {{ background: #2b2612; color: var(--gold); border-color: #6b5620; font-weight: 700; }}
    .tok-echo {{ background: #2f1a23; color: var(--coral); border-color: #6b2f43; }}
    .tok-bridge {{ background: #132236; color: var(--muted); }}
    .braille-plate {{
      margin-top: 14px; padding: 12px 14px; border-radius: 12px;
      background: #0a101a; border: 1px solid var(--border);
      font-family: ui-monospace, monospace; font-size: 1.05rem; letter-spacing: 0.08em;
      color: var(--aqua); white-space: pre; overflow-x: auto;
    }}
    .kpi-strip {{
      display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
      gap: 12px; margin-bottom: 20px;
    }}
    .table-wrap {{ overflow-x: auto; margin-top: 10px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.85rem; }}
    th, td {{ padding: 9px 10px; border-bottom: 1px solid var(--border); text-align: left; }}
    th {{ color: var(--aqua); font-weight: 700; cursor: pointer; user-select: none; white-space: nowrap; }}
    th.num, td.num {{ text-align: right; font-variant-numeric: tabular-nums; }}
    tr:hover td {{ background: rgba(94, 218, 240, 0.05); }}
    .heatmap-wrap {{ overflow-x: auto; margin-top: 12px; }}
    .hm-grid {{ display: grid; grid-template-columns: 64px repeat(16, minmax(34px, 1fr)); gap: 2px; min-width: 640px; }}
    .hm-head {{ font-size: 0.72rem; color: var(--muted); text-align: center; padding: 4px 2px; font-weight: 700; }}
    .hm-rowlbl {{ font-size: 0.74rem; color: var(--muted); display: flex; align-items: center; font-weight: 700; }}
    .hm-cell {{
      height: 30px; border-radius: 4px; display: flex; align-items: center; justify-content: center;
      font-size: 0.68rem; font-variant-numeric: tabular-nums; color: var(--ink);
      border: 1px solid rgba(255,255,255,0.06);
    }}
    .hm-readout {{ margin-top: 10px; font-size: 0.86rem; color: var(--gold); min-height: 1.4em; }}
    .dual-col {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 20px; }}
    @media (max-width: 920px) {{ .dual-col {{ grid-template-columns: 1fr; }} }}
    .footer {{
      margin-top: 32px; padding-top: 16px; border-top: 1px solid var(--border);
      font-size: 0.82rem; color: var(--muted); display: flex; flex-wrap: wrap; justify-content: space-between; gap: 10px;
    }}
  </style>
</head>
<body>
  <div class="shell">
    <header class="topbar">
      <div>
        <h1>Poetry Math Studio</h1>
        <p class="tagline">Unified Clean-Room Poetic Resonance <code>R(w)</code> / <code>R_tau(w)</code> and Kloster Word Uniqueness <code>U_K(W)</code> paired with the complete Books I-XVI archival corpus (1,136 poems).</p>
      </div>
      <nav class="tabs" role="tablist" aria-label="Studio Views">
        <button id="tabCalc" class="tab-btn" role="tab" aria-selected="true" aria-controls="viewCalc">Live Math Calculator</button>
        <button id="tabCorpus" class="tab-btn" role="tab" aria-selected="false" aria-controls="viewCorpus">Books I-XVI Observatory</button>
      </nav>
    </header>

    <section id="viewCalc" class="view active" role="tabpanel" aria-labelledby="tabCalc">
      <div class="layout">
        <div class="panel">
          <h2>Poem Input &amp; Presets</h2>
          <div class="preset-strip">
            <button type="button" class="chip" data-preset="staggered">2D Staggered Verse</button>
            <button type="button" class="chip" data-preset="nocturne">Diner Nocturne</button>
            <button type="button" class="chip" data-preset="repetitive">Repetitive Contrast</button>
            <button type="button" class="chip" id="btnClear">Clear</button>
          </div>
          <label for="poemInput" class="metric-label">Paste or draft lines below (100% local, zero network calls)</label>
          <textarea id="poemInput" spellcheck="false"></textarea>
          <div class="eq-bar">
            A_tau(p) = sum_x 1[p(x) &gt; tau] &nbsp;|&nbsp; K_band(p) = int_(tau_min)^(tau_max) A_tau(p) d(tau)<br>
            R(w) = exp(-lam*H_meter) * [S * exp(1 - S/S*)] * DeltaH_sem * (1 + gamma*Phi_voice) &nbsp;(S* = 6.8 bits)<br>
            U_K(W) = 100 * C_meta(W) * (0.30*K_band + 0.30*G_N400 + 0.20*X_arc + 0.20*Phi_voice)
          </div>
        </div>

        <div class="panel">
          <h2>Live Resonance &amp; Uniqueness Telemetry</h2>
          <div class="hero-grid">
            <div class="metric-card">
              <div class="metric-label">Word Uniqueness U_K(W)</div>
              <div class="metric-val" id="outUk">0.0</div>
              <div class="metric-sub" id="outVerdict">Enter text to evaluate</div>
            </div>
            <div class="metric-card">
              <div class="metric-label">Poetic Resonance R_100</div>
              <div class="metric-val aqua" id="outR100">0.0</div>
              <div class="metric-sub" id="outRSub">R_tau: 0.00 | Chill Peaks: 0</div>
            </div>
          </div>

          <div class="meters">
            <div>
              <div class="meter-head"><span>Bandpass Vocabulary Breadth (K_band)</span><strong id="mBand">0%</strong></div>
              <div class="meter-track"><div class="meter-fill" id="bBand" style="width:0%"></div></div>
            </div>
            <div>
              <div class="meter-head"><span>Surprise Balance (Goldilocks S* = 6.8 &amp; N400)</span><strong id="mN400">0%</strong></div>
              <div class="meter-track"><div class="meter-fill" id="bN400" style="width:0%"></div></div>
            </div>
            <div>
              <div class="meter-head"><span>Causal Chiasm Arc &amp; Crossovers (X_tau)</span><strong id="mArc">0%</strong></div>
              <div class="meter-track"><div class="meter-fill" id="bArc" style="width:0%"></div></div>
            </div>
            <div>
              <div class="meter-head"><span>Prosodic Cadence &amp; 2D Breath (Phi_voice)</span><strong id="mVoice">0%</strong></div>
              <div class="meter-track"><div class="meter-fill" id="bVoice" style="width:0%"></div></div>
            </div>
          </div>

          <div class="metric-sub" id="outMeta" style="margin-top:12px;"></div>
          <div class="token-cloud" id="tokenCloud" aria-label="Token resonance highlights"></div>
          <div class="braille-plate" id="brailleCrest" aria-label="Accessible Volume Braille Voice Crest"></div>
        </div>
      </div>
    </section>

    <section id="viewCorpus" class="view" role="tabpanel" aria-labelledby="tabCorpus">
      <div class="kpi-strip" id="corpusKpis"></div>

      <div class="panel">
        <h2>Books I-XVI Empirical Profile (Click Column Headers to Sort)</h2>
        <div class="table-wrap">
          <table id="booksTable">
            <thead>
              <tr>
                <th data-col="book">Book</th>
                <th data-col="title">Collection</th>
                <th class="num" data-col="poem_count">Poems</th>
                <th class="num" data-col="analyzed_words">Words</th>
                <th class="num" data-col="unique_word_types">Unique</th>
                <th class="num" data-col="mean_u_kloster_100">Mean U_K</th>
                <th class="num" data-col="mean_resonance_r_100">Mean R_100</th>
                <th class="num" data-col="chill_peaks_total">Chill Peaks</th>
                <th class="num" data-col="fast_map_crossovers_total">Crossovers</th>
                <th class="num" data-col="book_k_band_0_001_0_05">K_band</th>
              </tr>
            </thead>
            <tbody id="booksBody"></tbody>
          </table>
        </div>
      </div>

      <div class="panel" style="margin-top:20px;">
        <h2>16x16 Cross-Book Kloster Spectral Distance D_K(Book_i, Book_j)</h2>
        <p class="tagline">Exact Optimal-Transport distance <code>D_K(p, q) = int_0^1 |A_tau(p) - A_tau(q)| d(tau)</code> across all sixteen manuscripts. Darker teal indicates closer structural distributions; warmer coral indicates stronger divergence.</p>
        <div class="heatmap-wrap"><div class="hm-grid" id="dkHeatmap"></div></div>
        <div class="hm-readout" id="hmReadout">Hover or tap any cell to inspect exact D_K distance between two books.</div>
      </div>

      <div class="dual-col">
        <div class="panel">
          <h3>Top 10 Confident-Sample Poems by U_K(W)</h3>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Book</th><th>Poem</th><th class="num">Words</th><th class="num">U_K</th><th class="num">R_100</th></tr></thead>
              <tbody id="topUkBody"></tbody>
            </table>
          </div>
        </div>
        <div class="panel">
          <h3>Top 10 Confident-Sample Poems by Poetic Resonance R_100</h3>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Book</th><th>Poem</th><th class="num">Words</th><th class="num">R_100</th><th class="num">U_K</th></tr></thead>
              <tbody id="topRBody"></tbody>
            </table>
          </div>
        </div>
      </div>
    </section>

    <footer class="footer">
      <span>Collected Poems (Books I-XVI, 2010-2016) | Nicholas Michael Kloster</span>
      <span id="footerDigest"></span>
    </footer>
  </div>

  <script>
    const CORPUS = {embedded_json};

    const PRESETS = {{
      staggered: [
        "Quiet,",
        "  Autumn leaves,",
        "    rustle,",
        "  Fighting,",
        "    To grow little wings,",
        "      To be released,",
        "    Disengage from their,",
        "      Seasonal umbilical cord,",
        "      The one eye crow laughs,",
        "      'Silly leaves, you can't fly.'"
      ].join("\\n"),
      nocturne: [
        "Rain on the diner window at three in the morning,",
        "copper kettles humming beside an unfolded roadmap,",
        "cold sparrows perched along rusted telegraph wire,",
        "lanterns trembling across the wet concrete yard."
      ].join("\\n"),
      repetitive: "good thing very good thing nice stuff very good thing nice stuff really good thing nice stuff"
    }};

    const STOP = new Set(["a","an","and","are","as","at","be","been","but","by","can","could","did","do","does","for","from","had","has","have","he","her","here","him","his","how","i","if","in","into","is","it","its","me","my","no","not","of","on","one","or","our","out","she","so","some","than","that","the","their","them","then","there","these","they","this","to","up","us","was","we","were","what","when","where","which","who","will","with","would","you","your"]);
    const FILLERS = new Set(["very","really","things","stuff","nice","good","bad","amazing","awesome","literally","just"]);
    const SONORANTS = new Set("lmnrwy".split(""));
    const FRICATIVES = new Set("fvszh".split(""));
    const VOWELS = new Set("aeiouy".split(""));
    const BRAILLE_DOTS = [[0x01,0x08],[0x02,0x10],[0x04,0x20],[0x40,0x80]];

    function estSyllables(word) {{
      const clean = word.toLowerCase().replace(/[^a-z]/g, "");
      if (clean.length <= 3) return 1;
      const g = clean.match(/[aeiouy]+/g);
      let c = g ? g.length : 1;
      if (clean.endsWith("e") && !clean.endsWith("le") && c > 1) c -= 1;
      return Math.max(1, c);
    }}

    function accessibleVolume(probs, tau) {{
      let cnt = 0;
      for (let i = 0; i < probs.length; i++) if (probs[i] > tau) cnt++;
      return cnt;
    }}

    function exactKBand(probs, tMin, tMax) {{
      let s = 0;
      for (let i = 0; i < probs.length; i++) {{
        if (probs[i] > tMin) s += Math.max(0, Math.min(probs[i], tMax) - tMin);
      }}
      return s;
    }}

    function hashByte(str) {{
      let h = 2166136261 >>> 0;
      for (let i = 0; i < str.length; i++) {{
        h ^= str.charCodeAt(i);
        h = Math.imul(h, 16777619) >>> 0;
      }}
      return [h & 255, (h >>> 8) & 255];
    }}

    function renderBraille(vals) {{
      const cols = 24, rows = 3, wPx = cols * 2, hPx = rows * 4;
      const maxV = Math.max(1e-6, ...vals);
      const out = [];
      for (let cy = 0; cy < hPx; cy += 4) {{
        let row = "";
        for (let cx = 0; cx < wPx; cx += 2) {{
          let mask = 0;
          for (let dy = 0; dy < 4; dy++) {{
            for (let dx = 0; dx < 2; dx++) {{
              const idx = Math.min(vals.length - 1, Math.floor(((cx + dx) / Math.max(1, wPx - 1)) * (vals.length - 1)));
              const normH = vals[idx] / maxV;
              const dist = Math.abs(((hPx - 1) / 2) - (cy + dy)) / ((hPx - 1) / 2);
              if (dist <= normH) mask |= BRAILLE_DOTS[dy][dx];
            }}
          }}
          row += String.fromCharCode(0x2800 + mask);
        }}
        out.push(row);
      }}
      return out.join("\\n");
    }}

    function analyzeLive(text) {{
      const lines = text.split(/\\r?\\n/);
      const tokens = [];
      const nonEmptyLines = [];
      for (let li = 0; li < lines.length; li++) {{
        const ln = lines[li];
        if (ln.trim()) nonEmptyLines.push(ln);
        const found = ln.match(/[A-Za-z0-9]+(?:'[A-Za-z0-9]+)?/g) || [];
        for (let pi = 0; pi < found.length; pi++) {{
          tokens.push({{ raw: found[pi], norm: found[pi].toLowerCase(), isEnd: pi === found.length - 1 }});
        }}
      }}
      const T = tokens.length;
      if (T === 0) return null;

      const counts = new Map();
      for (const t of tokens) counts.set(t.norm, (counts.get(t.norm) || 0) + 1);
      const V = counts.size;
      const pHat = Array.from(counts.values()).map(c => c / T).sort((a, b) => b - a);
      const tauMin = Math.max(0.004, Math.min(0.025, 0.85 / Math.max(8, T)));
      const tauMax = 0.16;

      // Theorem 13 confidence gate
      let m2u = T < 2 ? 1.0 : 0.0;
      if (T >= 2) {{
        let num = 0;
        for (const c of counts.values()) num += c * (c - 1);
        m2u = num / (T * (T - 1));
      }}
      const nEff = Math.max(V, 32);
      const deltaK = Math.max(0.08, Math.abs(nEff * m2u - 1));
      const tMin = Math.max(14, Math.min(40, Math.ceil(0.5 * (1 + Math.sqrt(1 + 8 * (nEff - 1) * (1.96 * 1.96) / (deltaK * deltaK))))));
      const aFloor = accessibleVolume(pHat, tauMin);
      let decision = "ANSWER_CONFIDENT_SAMPLE", conf = Math.min(1, T / (T + 0.45 * tMin));
      if (aFloor === 0 || T < 2) {{ decision = "ABSTAIN_AND_WIDEN"; conf = 0; }}
      else if (T < tMin) {{ decision = "ASK_GATHER_MORE_WORDS"; conf = T / (T + tMin); }}

      // Pillar 1: K_band
      const kBandVal = exactKBand(pHat, tauMin, tauMax);
      const nBench = Math.max(4, Math.min(T, 32));
      const kBandRef = Math.max(1e-6, exactKBand(Array(nBench).fill(1 / nBench), tauMin, tauMax));
      let topContent = 0;
      for (const [w, c] of counts.entries()) if (!STOP.has(w) && w.length > 2) topContent = Math.max(topContent, c);
      let repPen = 0;
      if (topContent > 0 && T >= 10 && (topContent / T) > 0.12) repPen = Math.min(0.45, ((topContent / T) - 0.12) * 2.2);
      const kBandNorm = Math.max(0, Math.min(1, (kBandVal / kBandRef) * (1 - repPen)));

      // Pillar 2 & 4: Poetic Resonance R(w) + N400 + Prosodic Cadence
      const sStar = 6.8, lamM = 1.0, gamV = 0.45;
      const sylls = tokens.map(t => estSyllables(t.raw));
      const meanSyll = sylls.reduce((a, b) => a + b, 0) / T;
      const seen = new Map();
      let gSum = 0, rSum = 0, rTauSum = 0, voiceSum = 0, chillCount = 0, crossCount = 0;
      const tokenTags = [];

      for (let i = 0; i < T; i++) {{
        const tok = tokens[i];
        const low = tok.norm;
        const prior = seen.get(low) || 0;
        seen.set(low, prior + 1);
        const [b0, b1] = hashByte(low + ":" + i);
        const hMeter = T === 1 ? 0.25 : Math.max(0.08, Math.min(0.95, 0.12 + 0.14 * Math.abs(sylls[i] - meanSyll) - (tok.isEnd ? 0.05 : 0)));
        const clean = low.replace(/[^a-z]/g, "");
        let son = 0, fri = 0, vow = 0;
        for (const ch of clean) {{
          if (SONORANTS.has(ch)) son++;
          if (FRICATIVES.has(ch)) fri++;
          if (VOWELS.has(ch)) vow++;
        }}
        const nCh = Math.max(1, clean.length);
        const allit = (i > 0 && tokens[i - 1].norm[0] === low[0] && clean.length > 2) ? 0.22 : 0;
        const phiVoice = Math.max(0, Math.min(1, 0.65 * (son / nCh) + 0.35 * (fri / nCh) + 0.30 * (vow / nCh) + allit));

        let surprisal = 1.4, deltaH = 0.18, leap = 0, cross = false;
        if (STOP.has(low)) {{
          surprisal = 1.35; deltaH = 0.18; leap = 0;
        }} else if (FILLERS.has(low)) {{
          surprisal = 0.95; deltaH = 0.22; leap = 0;
        }} else {{
          const rich = Math.min(1, (clean.length + sylls[i]) / 11 + 0.25 * (b0 / 255));
          if (tok.isEnd || i === T - 1) {{
            surprisal = 1.25; deltaH = 0.72 + 0.22 * rich; leap = 0; cross = (T > 1);
          }} else {{
            surprisal = 5.8 + 1.4 * rich; deltaH = 0.58 + 0.30 * rich; leap = 6 + (b1 % 7);
          }}
        }}
        const rVal = Math.exp(-lamM * hMeter) * (surprisal * Math.exp(1 - surprisal / sStar)) * deltaH * (1 + gamV * phiVoice);
        rSum += rVal;
        if (0.45 * sStar <= surprisal && surprisal <= 1.65 * sStar && hMeter <= 0.45 && deltaH >= 0.55 && rVal >= 5.0) chillCount++;
        if (cross) {{
          crossCount++;
          rTauSum += Math.exp(-lamM * hMeter) * (surprisal * Math.exp(-surprisal / sStar)) * 12 * (1 + gamV * phiVoice);
        }}

        const effS = STOP.has(low) ? surprisal : surprisal / (1 + 0.55 * prior);
        const gK = effS > 0 ? (effS / sStar) * Math.exp(1 - effS / sStar) : 0;
        const adjLeap = (prior >= 2 && !STOP.has(low)) ? Math.floor(leap / (prior + 1)) : leap;
        const isCliche = FILLERS.has(low) || (!STOP.has(low) && prior >= 2);
        const turnW = (!isCliche && adjLeap >= 5 && adjLeap <= 50) ? 1.0 : (isCliche ? 0.20 : 0.55);
        gSum += gK * turnW;
        voiceSum += Math.exp(-0.65 * hMeter) * phiVoice;

        let cls = "tok-bridge";
        if (!isCliche && prior === 0 && clean.length >= 4 && (gK >= 0.86 || rVal >= 5.0)) cls = "tok-spark";
        else if (FILLERS.has(low) || (!STOP.has(low) && counts.get(low) >= 4 && clean.length >= 3)) cls = "tok-echo";
        tokenTags.push({{ word: tok.raw, cls }});
      }}

      const gN400Norm = Math.max(0, Math.min(1, (gSum / T) / 0.64));
      const rMean = rSum / T;
      const rMean100 = Math.max(0, Math.min(100, 100 * rMean / (sStar * (1 + gamV))));

      // Pillar 3: Causal Chiasm Arc
      let xArcNorm = 0.55;
      if (T >= 9) {{
        const mid = Math.floor(T / 2);
        const pastSet = new Set(tokens.slice(0, mid).map(t => t.norm));
        const futSet = new Set(tokens.slice(mid).map(t => t.norm));
        let nov = 0;
        for (const w of futSet) if (!pastSet.has(w)) nov++;
        const novelRatio = nov / Math.max(1, futSet.size);
        xArcNorm = Math.max(0, Math.min(1, 0.45 + 0.45 * novelRatio + Math.min(0.25, 0.08 * crossCount)));
      }}

      // Pillar 4: Cadence & 2D Breath
      const indents = new Set(nonEmptyLines.map(ln => ln.length - ln.replace(/^[ \\t\\u2003\\u2002\\u00a0]+/, "").length));
      const phiVoiceNorm = Math.max(0, Math.min(1, (voiceSum / T) / 0.36 + (nonEmptyLines.length >= 3 ? 0.10 : 0) + (indents.size >= 2 ? 0.08 : 0)));

      const rawQ = 0.30 * kBandNorm + 0.30 * gN400Norm + 0.20 * xArcNorm + 0.20 * phiVoiceNorm;
      const uK = 100 * conf * rawQ;
      let verdict = "Moderate Uniqueness";
      if (decision !== "ANSWER_CONFIDENT_SAMPLE") verdict = "Short Sample (Add More Words)";
      else if (uK >= 78) verdict = "High Uniqueness";
      else if (uK >= 60) verdict = "Above-Average Uniqueness";
      else if (uK < 42) verdict = "High Repetition / Low Variety";

      const sweep = [0.005, 0.01, 0.02, 0.03, 0.05, 0.08, 0.12, 0.16, 0.25].map(t => accessibleVolume(pHat, t));
      return {{
        T, V, lines: nonEmptyLines.length, indentTiers: indents.size,
        uK, rMean100, rTauSum, chillCount, crossCount, verdict, decision, conf, tMin,
        pillars: [kBandNorm * 100, gN400Norm * 100, xArcNorm * 100, phiVoiceNorm * 100],
        tokenTags, braille: renderBraille(sweep)
      }};
    }}

    function updateCalc() {{
      const text = document.getElementById("poemInput").value;
      const res = analyzeLive(text);
      if (!res) {{
        document.getElementById("outUk").textContent = "0.0";
        document.getElementById("outR100").textContent = "0.0";
        document.getElementById("outVerdict").textContent = "Enter text to evaluate";
        document.getElementById("outRSub").textContent = "R_tau: 0.00 | Chill Peaks: 0";
        document.getElementById("outMeta").textContent = "";
        document.getElementById("tokenCloud").innerHTML = "";
        document.getElementById("brailleCrest").textContent = "";
        ["Band","N400","Arc","Voice"].forEach(k => {{
          document.getElementById("m" + k).textContent = "0%";
          document.getElementById("b" + k).style.width = "0%";
        }});
        return;
      }}
      document.getElementById("outUk").textContent = res.uK.toFixed(1);
      document.getElementById("outVerdict").textContent = res.verdict;
      document.getElementById("outR100").textContent = res.rMean100.toFixed(1);
      document.getElementById("outRSub").textContent = "R_tau: " + res.rTauSum.toFixed(1) + " | Chill Peaks: " + res.chillCount + " | Crossovers: " + res.crossCount;
      document.getElementById("outMeta").textContent =
        res.T + " words (" + res.V + " unique, " + res.lines + " lines, " + res.indentTiers + " indent tiers) | Theorem 13 Gate: " +
        res.decision + " (" + Math.round(res.conf * 100) + "% confidence)";

      const keys = ["Band","N400","Arc","Voice"];
      keys.forEach((k, idx) => {{
        const val = res.pillars[idx];
        document.getElementById("m" + k).textContent = val.toFixed(1) + "%";
        document.getElementById("b" + k).style.width = Math.min(100, val).toFixed(1) + "%";
      }});

      const cloud = document.getElementById("tokenCloud");
      cloud.innerHTML = "";
      res.tokenTags.slice(0, 140).forEach(item => {{
        const sp = document.createElement("span");
        sp.className = "tok " + item.cls;
        sp.textContent = item.word;
        cloud.appendChild(sp);
      }});
      document.getElementById("brailleCrest").textContent = "A_tau Voice Crest\\n" + res.braille;
    }}

    // Corpus Observatory rendering
    let sortCol = "book", sortAsc = true;
    function renderBooksTable() {{
      const rows = [...CORPUS.books].sort((a, b) => {{
        const va = a[sortCol], vb = b[sortCol];
        if (typeof va === "string") return sortAsc ? va.localeCompare(vb) : vb.localeCompare(va);
        return sortAsc ? va - vb : vb - va;
      }});
      const tbody = document.getElementById("booksBody");
      tbody.innerHTML = rows.map(b =>
        "<tr><td>" + b.roman + "</td><td>" + b.title + "</td>" +
        "<td class='num'>" + b.poem_count + "</td>" +
        "<td class='num'>" + b.analyzed_words.toLocaleString() + "</td>" +
        "<td class='num'>" + b.unique_word_types.toLocaleString() + "</td>" +
        "<td class='num'>" + b.mean_u_kloster_100.toFixed(2) + "</td>" +
        "<td class='num'>" + b.mean_resonance_r_100.toFixed(2) + "</td>" +
        "<td class='num'>" + b.chill_peaks_total.toLocaleString() + "</td>" +
        "<td class='num'>" + b.fast_map_crossovers_total.toLocaleString() + "</td>" +
        "<td class='num'>" + b.book_k_band_0_001_0_05.toFixed(4) + "</td></tr>"
      ).join("");
    }}

    function renderCorpus() {{
      const s = CORPUS.corpus_summary;
      const kpis = [
        ["Books / Poems", s.books_count + " / " + s.poems_count.toLocaleString()],
        ["Analyzed Words", s.analyzed_body_words.toLocaleString()],
        ["Unique Word Types", s.corpus_unique_word_types.toLocaleString()],
        ["Mean U_K(W)", s.mean_u_kloster_100_all.toFixed(2) + " / 100"],
        ["Mean R_100(w)", s.mean_resonance_r_100_all.toFixed(2) + " / 100"],
        ["Goldilocks Chill Peaks", s.total_chill_peaks.toLocaleString()],
        ["Fast-Map Crossovers", s.total_fast_map_crossovers.toLocaleString()],
        ["Sweet-Spot N400 Turns", s.corpus_n400_distribution_pct.sweet_spot_turn.toFixed(2) + "%"]
      ];
      document.getElementById("corpusKpis").innerHTML = kpis.map(([lbl, val]) =>
        "<div class='metric-card'><div class='metric-label'>" + lbl + "</div><div class='metric-val' style='font-size:1.55rem'>" + val + "</div></div>"
      ).join("");

      renderBooksTable();

      const dk = CORPUS.cross_book_dk_matrix;
      const maxD = Math.max(0.01, ...dk.matrix.flat());
      const hm = document.getElementById("dkHeatmap");
      let html = "<div class='hm-head'>D_K</div>";
      dk.book_labels.forEach(lbl => {{ html += "<div class='hm-head'>" + lbl.replace("Book ", "") + "</div>"; }});
      dk.matrix.forEach((row, i) => {{
        html += "<div class='hm-rowlbl'>" + dk.book_labels[i] + "</div>";
        row.forEach((val, j) => {{
          const ratio = val / maxD;
          const r = Math.round(18 + ratio * 195);
          const g = Math.round(78 + (1 - ratio) * 95);
          const b = Math.round(112 + (1 - ratio) * 60);
          const bg = i === j ? "#121a28" : "rgb(" + r + "," + g + "," + b + ")";
          html += "<div class='hm-cell' tabindex='0' data-i='" + i + "' data-j='" + j + "' style='background:" + bg + "'>" + (i === j ? "0" : val.toFixed(2)) + "</div>";
        }});
      }});
      hm.innerHTML = html;
      hm.addEventListener("mouseover", e => {{
        const c = e.target.closest(".hm-cell");
        if (!c) return;
        const i = +c.dataset.i, j = +c.dataset.j;
        document.getElementById("hmReadout").textContent =
          dk.book_labels[i] + " (" + dk.book_titles[i] + ") vs " + dk.book_labels[j] + " (" + dk.book_titles[j] + "): exact D_K = " + dk.matrix[i][j].toFixed(5);
      }});

      const esc = str => String(str || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
      document.getElementById("topUkBody").innerHTML = CORPUS.top_15_uniqueness_confident.map(p =>
        "<tr><td>" + p.roman + "</td><td>#" + p.poem_number + " " + esc(p.title_or_first_line).slice(0, 34) + "</td>" +
        "<td class='num'>" + p.word_count + "</td><td class='num'>" + p.u_kloster_100.toFixed(2) + "</td><td class='num'>" + p.resonance_r_mean_100.toFixed(2) + "</td></tr>"
      ).join("");
      document.getElementById("topRBody").innerHTML = CORPUS.top_15_resonance_confident.map(p =>
        "<tr><td>" + p.roman + "</td><td>#" + p.poem_number + " " + esc(p.title_or_first_line).slice(0, 34) + "</td>" +
        "<td class='num'>" + p.word_count + "</td><td class='num'>" + p.resonance_r_mean_100.toFixed(2) + "</td><td class='num'>" + p.u_kloster_100.toFixed(2) + "</td></tr>"
      ).join("");

      document.getElementById("footerDigest").textContent = "Summary SHA-256: " + CORPUS.summary_sha256.slice(0, 20) + "...";
    }}

    document.getElementById("booksTable").querySelectorAll("th[data-col]").forEach(th => {{
      th.addEventListener("click", () => {{
        const col = th.dataset.col;
        if (sortCol === col) sortAsc = !sortAsc;
        else {{ sortCol = col; sortAsc = (col === "book" || col === "title"); }}
        renderBooksTable();
      }});
    }});

    document.querySelectorAll(".tab-btn").forEach(btn => {{
      btn.addEventListener("click", () => {{
        document.querySelectorAll(".tab-btn").forEach(b => b.setAttribute("aria-selected", String(b === btn)));
        document.querySelectorAll(".view").forEach(v => v.classList.toggle("active", v.id === btn.getAttribute("aria-controls")));
      }});
    }});

    document.querySelectorAll("[data-preset]").forEach(btn => {{
      btn.addEventListener("click", () => {{
        document.getElementById("poemInput").value = PRESETS[btn.dataset.preset] || "";
        updateCalc();
      }});
    }});
    document.getElementById("btnClear").addEventListener("click", () => {{
      document.getElementById("poemInput").value = "";
      updateCalc();
    }});
    document.getElementById("poemInput").addEventListener("input", updateCalc);

    // Initialize
    document.getElementById("poemInput").value = PRESETS.staggered;
    updateCalc();
    renderCorpus();
  </script>
</body>
</html>
"""


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "metadata" / "mathematical_analysis.json").read_text(encoding="utf-8"))
    out_path = root / "analysis" / "web" / "poetry-math-studio.html"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(build_studio_html(data), encoding="utf-8")
    print(f"Wrote {out_path} ({out_path.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
