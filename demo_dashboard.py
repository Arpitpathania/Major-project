#!/usr/bin/env python3
"""Local dashboard for viewing unified disease model outputs without a wearable.

Run:
    python demo_dashboard.py

Then open http://127.0.0.1:8000 in your browser.
"""

from __future__ import annotations

import html
import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import numpy as np

from complete_inference import CompleteHealthAssessment, EnhancedModelLoader


HOST = "127.0.0.1"
PORT = 8000
WINDOW_LENGTH = 128
FEATURE_COUNT = 10


def build_demo_window(profile: str, age: int, sex: str, seed: int = 7):
    """Generate a synthetic wearable window so the dashboard works without hardware."""

    profile_settings = {
        "baseline": {"mean": 0.00, "scale": 0.45, "trend": 0.02},
        "resting": {"mean": -0.20, "scale": 0.25, "trend": -0.01},
        "stressed": {"mean": 0.35, "scale": 0.60, "trend": 0.06},
        "active": {"mean": 0.22, "scale": 0.50, "trend": 0.04},
        "metabolic_risk": {"mean": 0.15, "scale": 0.55, "trend": 0.03},
    }

    settings = profile_settings.get(profile, profile_settings["baseline"])
    rng = np.random.default_rng(seed)

    timeline = np.linspace(0.0, 1.0, WINDOW_LENGTH, dtype=np.float32)
    base = rng.normal(loc=settings["mean"], scale=settings["scale"], size=(WINDOW_LENGTH, FEATURE_COUNT)).astype(
        np.float32
    )

    # Add simple structure so different profiles are visibly distinct in the output.
    wave = np.sin(2 * np.pi * (timeline * 3.0 + settings["trend"]))[:, None]
    drift = timeline[:, None] * settings["trend"]
    age_shift = (age - 40) / 80.0
    sex_shift = 0.03 if sex.upper().startswith("M") else -0.03

    signal = base + 0.12 * wave + drift + age_shift + sex_shift
    return signal.astype(np.float32)


def build_assessor():
    loader = EnhancedModelLoader()
    models = loader.load_all_models()
    for key in ["encoder", "stress_model", "stress_scaler", "activity_model", "activity_scaler", "htn", "htn_calibrator", "cvd", "cvd_calibrator", "t2d"]:
        models.setdefault(key, None)
    return CompleteHealthAssessment(models), loader.loading_log


ASSESSOR, LOADING_LOG = build_assessor()


def render_page(payload=None, error_message=None):
    payload_json = json.dumps(payload or {}, indent=2)
    loading_log_html = "".join(f"<li>{html.escape(line)}</li>" for line in LOADING_LOG[-10:]) or "<li>No loading messages.</li>"
    payload_block = html.escape(payload_json)
    error_block = f'<div class="error">{html.escape(error_message)}</div>' if error_message else ""

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Unified Health Model Dashboard</title>
  <style>
    :root {{
      --bg: #0b1020;
      --panel: rgba(15, 23, 42, 0.9);
      --panel-2: rgba(30, 41, 59, 0.92);
      --line: rgba(148, 163, 184, 0.22);
      --text: #e2e8f0;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --accent-2: #22c55e;
      --warn: #f59e0b;
      --danger: #ef4444;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Segoe UI", Arial, sans-serif;
      background:
        radial-gradient(circle at top left, rgba(56, 189, 248, 0.24), transparent 30%),
        radial-gradient(circle at top right, rgba(34, 197, 94, 0.18), transparent 24%),
        linear-gradient(180deg, #020617 0%, #0f172a 100%);
      color: var(--text);
      min-height: 100vh;
    }}
    .wrap {{ max-width: 1280px; margin: 0 auto; padding: 24px; }}
    .hero {{
      display: grid;
      grid-template-columns: 1.35fr 0.9fr;
      gap: 18px;
      margin-bottom: 18px;
    }}
    .card {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 20px;
      box-shadow: 0 18px 60px rgba(2, 6, 23, 0.45);
      backdrop-filter: blur(12px);
    }}
    .card-pad {{ padding: 20px; }}
    h1 {{ margin: 0 0 8px; font-size: 2rem; }}
    h2 {{ margin: 0 0 12px; font-size: 1.1rem; }}
    p {{ color: var(--muted); line-height: 1.5; }}
    .grid {{ display: grid; gap: 18px; grid-template-columns: repeat(12, 1fr); }}
    .span-7 {{ grid-column: span 7; }}
    .span-5 {{ grid-column: span 5; }}
    .span-12 {{ grid-column: span 12; }}
    @media (max-width: 980px) {{
      .hero, .grid {{ grid-template-columns: 1fr; }}
      .span-7, .span-5, .span-12 {{ grid-column: span 1; }}
    }}
    .controls {{ display: grid; gap: 12px; grid-template-columns: repeat(4, minmax(0, 1fr)); }}
    label {{ display: block; font-size: 0.85rem; color: var(--muted); margin-bottom: 6px; }}
    input, select, button, textarea {{
      width: 100%;
      border-radius: 12px;
      border: 1px solid var(--line);
      background: rgba(15, 23, 42, 0.95);
      color: var(--text);
      padding: 12px 14px;
      font: inherit;
    }}
    button {{
      cursor: pointer;
      border: 1px solid rgba(56, 189, 248, 0.45);
      background: linear-gradient(135deg, rgba(56, 189, 248, 0.95), rgba(34, 197, 94, 0.95));
      color: #07111f;
      font-weight: 700;
    }}
    button.secondary {{ background: rgba(15, 23, 42, 0.95); color: var(--text); border-color: var(--line); }}
    .stats {{ display: grid; gap: 12px; grid-template-columns: repeat(4, minmax(0, 1fr)); margin-top: 14px; }}
    .stat {{
      padding: 14px;
      border-radius: 16px;
      background: var(--panel-2);
      border: 1px solid var(--line);
    }}
    .stat .value {{ font-size: 1.6rem; font-weight: 800; margin-top: 4px; }}
    .muted {{ color: var(--muted); }}
    .pill {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      border-radius: 999px;
      padding: 8px 12px;
      background: rgba(15, 23, 42, 0.95);
      border: 1px solid var(--line);
      color: var(--muted);
      margin-right: 8px;
      margin-bottom: 8px;
    }}
    .results {{ display: grid; gap: 12px; grid-template-columns: repeat(3, minmax(0, 1fr)); }}
    .result {{ padding: 14px; border-radius: 16px; background: rgba(15, 23, 42, 0.95); border: 1px solid var(--line); }}
    .result .score {{ font-size: 1.9rem; font-weight: 800; margin: 6px 0; }}
    pre {{
      margin: 0;
      max-height: 420px;
      overflow: auto;
      white-space: pre-wrap;
      word-break: break-word;
      background: rgba(2, 6, 23, 0.7);
      border: 1px solid var(--line);
      border-radius: 16px;
      padding: 16px;
    }}
    ul {{ margin: 0; padding-left: 20px; color: var(--muted); }}
    .error {{
      margin: 14px 0 0;
      padding: 12px 14px;
      border-radius: 12px;
      border: 1px solid rgba(239, 68, 68, 0.35);
      background: rgba(127, 29, 29, 0.35);
      color: #fecaca;
    }}
    .section {{ margin-top: 18px; }}
  </style>
</head>
<body>
  <div class="wrap">
    <div class="hero">
      <div class="card card-pad">
        <span class="pill">Local demo dashboard</span>
        <span class="pill">No wearable connected</span>
        <h1>Unified disease model output viewer</h1>
        <p>
          This page generates synthetic sensor windows and runs them through the existing inference pipeline so you can
          inspect stress, activity, HTN, CVD, and T2D outputs in a browser.
        </p>
        <form id="demo-form">
          <div class="controls section">
            <div>
              <label for="profile">Demo profile</label>
              <select id="profile" name="profile">
                <option value="baseline">Baseline</option>
                <option value="resting">Resting</option>
                <option value="stressed">Stressed</option>
                <option value="active">Active</option>
                <option value="metabolic_risk">Metabolic risk</option>
              </select>
            </div>
            <div>
              <label for="age">Age</label>
              <input id="age" name="age" type="number" min="18" max="95" value="45">
            </div>
            <div>
              <label for="sex">Sex</label>
              <select id="sex" name="sex">
                <option value="M">Male</option>
                <option value="F">Female</option>
              </select>
            </div>
            <div>
              <label for="seed">Seed</label>
              <input id="seed" name="seed" type="number" min="1" max="9999" value="7">
            </div>
          </div>
          <div class="controls section" style="grid-template-columns: 1fr 1fr;">
            <button type="submit">Generate model output</button>
            <button type="button" class="secondary" id="randomize">Randomize seed</button>
          </div>
        </form>
        {error_block}
        <div class="stats">
          <div class="stat"><div class="muted">Stress</div><div class="value" id="stress-value">-</div></div>
          <div class="stat"><div class="muted">Activity</div><div class="value" id="activity-value">-</div></div>
          <div class="stat"><div class="muted">Top risk</div><div class="value" id="top-risk">-</div></div>
          <div class="stat"><div class="muted">Confidence</div><div class="value" id="top-confidence">-</div></div>
        </div>
      </div>
      <div class="card card-pad">
        <h2>Model loading log</h2>
        <p>These are the most recent model-loading messages from startup.</p>
        <ul>{loading_log_html}</ul>
      </div>
    </div>

    <div class="grid">
      <div class="card card-pad span-7">
        <h2>Assessment summary</h2>
        <div class="results" id="results">
          <div class="result"><div class="muted">HTN</div><div class="score">-</div><div class="muted">Risk band</div></div>
          <div class="result"><div class="muted">CVD</div><div class="score">-</div><div class="muted">Risk band</div></div>
          <div class="result"><div class="muted">T2D</div><div class="score">-</div><div class="muted">Risk band</div></div>
        </div>
        <div class="section">
          <h2>Clinical output</h2>
          <div id="narrative" class="muted">Generate a profile to see interpretations and recommendations.</div>
        </div>
      </div>
      <div class="card card-pad span-5">
        <h2>Raw JSON output</h2>
        <pre id="json-output">{payload_block}</pre>
      </div>
    </div>
  </div>

  <script>
    const form = document.getElementById('demo-form');
    const randomize = document.getElementById('randomize');
    const jsonOutput = document.getElementById('json-output');
    const narrative = document.getElementById('narrative');
    const stressValue = document.getElementById('stress-value');
    const activityValue = document.getElementById('activity-value');
    const topRisk = document.getElementById('top-risk');
    const topConfidence = document.getElementById('top-confidence');
    const results = document.getElementById('results');

    function formatPercent(value) {{
      return `${{Math.round(value * 100)}}%`;
    }}

    function renderResultCard(name, risk) {{
      return `
        <div class="result">
          <div class="muted">${{name.toUpperCase()}}</div>
          <div class="score">${{formatPercent(risk.risk_score ?? risk.risk ?? 0)}}</div>
          <div class="muted">${{risk.risk_band ?? risk.band ?? 'unknown'}}</div>
          <div class="muted" style="margin-top:8px;">Confidence: ${{formatPercent(risk.confidence ?? 0)}}<br>${{risk.recommendation ?? ''}}</div>
        </div>`;
    }}

    async function runDemo() {{
      const params = new URLSearchParams(new FormData(form));
      const response = await fetch(`/api/predict?${{params.toString()}}`);
      const data = await response.json();

      if (!response.ok) {{
        throw new Error(data.error || 'Prediction failed');
      }}

      jsonOutput.textContent = JSON.stringify(data, null, 2);
      stressValue.textContent = `${{formatPercent(data.signal_scores.stress.score)}} · ${{data.signal_scores.stress.level}}`;
      activityValue.textContent = `${{formatPercent(data.signal_scores.activity.score)}} · ${{data.signal_scores.activity.level}}`;

      const risks = data.disease_risks;
      const ranked = Object.entries(risks)
        .filter(([, value]) => value && value.status !== 'error')
        .map(([name, value]) => [name, value, value.risk_score ?? 0])
        .sort((a, b) => b[2] - a[2]);
      const top = ranked[0];
      topRisk.textContent = top ? `${{top[0].toUpperCase()}} · ${{top[1].risk_band}}` : 'n/a';
      topConfidence.textContent = top ? formatPercent(top[1].confidence ?? 0) : 'n/a';
      results.innerHTML = [
        renderResultCard('htn', risks.htn || {{}}),
        renderResultCard('cvd', risks.cvd || {{}}),
        renderResultCard('t2d', risks.t2d || {{}}),
      ].join('');

      const overall = data.overall_health_status || {{}};
      narrative.innerHTML = `<strong>${{overall.status || 'unknown'}}</strong>: ${{overall.summary || 'No summary available.'}}`;
    }}

    form.addEventListener('submit', async (event) => {{
      event.preventDefault();
      try {{
        await runDemo();
      }} catch (error) {{
        narrative.innerHTML = `<span style="color:#fecaca;">${{error.message}}</span>`;
      }}
    }});

    randomize.addEventListener('click', () => {{
      document.getElementById('seed').value = Math.floor(Math.random() * 9000) + 100;
    }});

    // Load one demo immediately so the page shows something on first open.
    runDemo().catch((error) => {{
      narrative.innerHTML = `<span style="color:#fecaca;">${{error.message}}</span>`;
    }});
  </script>
</body>
</html>"""


class DashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/predict":
            try:
                params = parse_qs(parsed.query)
                profile = params.get("profile", ["baseline"])[0]
                age = int(params.get("age", [45])[0])
                sex = params.get("sex", ["M"])[0]
                seed = int(params.get("seed", [7])[0])

                wearable_window = build_demo_window(profile, age, sex, seed)
                assessment = ASSESSOR.predict(wearable_window)

                payload = {
                    **assessment,
                    "demo_input": {
                        "profile": profile,
                        "age": age,
                        "sex": sex,
                        "seed": seed,
                        "shape": list(wearable_window.shape),
                    },
                }

                response = json.dumps(payload).encode("utf-8")
                self.send_response(HTTPStatus.OK)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(response)))
                self.end_headers()
                self.wfile.write(response)
            except Exception as exc:
                response = json.dumps({"error": str(exc)}).encode("utf-8")
                self.send_response(HTTPStatus.INTERNAL_SERVER_ERROR)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(response)))
                self.end_headers()
                self.wfile.write(response)
            return

        page = render_page()
        response = page.encode("utf-8")
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)


def main():
    server = ThreadingHTTPServer((HOST, PORT), DashboardHandler)
    print(f"Unified Health Model dashboard running at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping dashboard...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()