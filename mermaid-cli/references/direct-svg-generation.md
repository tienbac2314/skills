# Direct SVG Generation Guide (High-Fidelity Enterprise Engine)

When enterprise architecture diagrams exceed Mermaid Dagre's algorithmic capabilities (e.g., multi-tier swimlanes with return corridors, strict 2D coordinate layouts), use a direct Python SVG generator script paired with headless Chrome rendering.

---

## 1. Dual-Engine Decision Matrix

| Diagram Type | Complexity | Recommended Tool | Rationale |
|---|---|---|---|
| Linear pipelines, step-by-step logic | Low – Medium | **Mermaid (`mmdc`)** | Fast, declarative, low maintenance |
| Vertical decision spine / Gatekeeper | Medium | **Mermaid (`mmdc`)** | Managed easily with `~~~` invisible locks |
| UML Sequence Diagrams | Any | **Mermaid (`mmdc`)** | Excellent native sequence support |
| S-Curve / Snake Workflows (2–3 lanes) | Medium | **Mermaid (`mmdc`)** | Handled with alternating `direction LR`/`RL` |
| **Multi-Tier Swimlanes with Return Corridors** (e.g. Archetype 6b / Diagram 6, 10) | **High** | **Python SVG Generator** | **Dagre breaks:** feedback loops trigger outer perimeter routing; nested LR collapses to TD |
| **1-to-N Bus Grid with strict millimeter alignment** | **High** | **Python SVG Generator** | Eliminates curved spline drift; exact coordinate control |

> [!IMPORTANT]
> **10-Minute Escape Rule:** If an agent spends >10 minutes tweaking `.mmd` trying to prevent Dagre from routing return loops around the entire diagram perimeter or collapsing swimlanes, **stop fighting Mermaid**. Switch immediately to a Python SVG generator script.

---

## 2. Architecture of Python SVG Generator

Direct SVG generation uses a single Python script (`generate_svg.py`) that constructs clean XML with CSS styling, followed by high-resolution rasterization via bundled Chrome Headless Shell.

### Python Script Boilerplate (`generate_svg.py`)

```python
import os

svg_content = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 4200 2160" width="4200" height="2160" style="background:#f4f6f8; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <!-- Arrow Markers -->
    <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
    </marker>
    <marker id="arrow-dashed" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#64748b"/>
    </marker>
    <!-- Soft Card Elevation Drop Shadow -->
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#000" flood-opacity="0.05"/>
    </filter>
  </defs>

  <style>
    /* Containers & Swimlanes */
    .tier-box { fill:#eaedf0; stroke:#cbd5e1; stroke-width:2; rx:16; ry:16; }
    
    /* Semantic Cards */
    .node-normal { fill:#ffffff; stroke:#334155; stroke-width:3; rx:12; ry:12; }
    .node-focal { fill:#fff1f2; stroke:#e53e3e; stroke-width:4; rx:12; ry:12; }
    .node-return { fill:#fef3c7; stroke:#d97706; stroke-width:3; rx:12; ry:12; }
    .node-terminal { fill:#1e293b; stroke:#1e293b; stroke-width:3; rx:12; ry:12; }
    
    /* Semantic Badges */
    .badge-normal { fill:none; stroke:#64748b; stroke-width:2; rx:8; ry:8; }
    .badge-focal { fill:none; stroke:#e53e3e; stroke-width:2; rx:8; ry:8; }
    .badge-return { fill:none; stroke:#d97706; stroke-width:2; rx:8; ry:8; }
    .badge-terminal { fill:none; stroke:#38bdf8; stroke-width:2; rx:8; ry:8; }

    /* Edge Connectors */
    .line-solid { fill:none; stroke:#334155; stroke-width:3; }
    .line-dashed { fill:none; stroke:#64748b; stroke-width:3; stroke-dasharray:10,8; }

    /* Typography */
    .text-title { font-size:26px; font-weight:700; fill:#1e293b; text-anchor:middle; }
    .text-sub { font-size:21px; fill:#64748b; text-anchor:middle; }
    .text-title-white { font-size:26px; font-weight:700; fill:#ffffff; text-anchor:middle; }
    .text-sub-white { font-size:21px; fill:#cbd5e1; text-anchor:middle; }
    .text-tier-title { font-size:20px; font-family:monospace; font-weight:700; fill:#64748b; letter-spacing:2px; }
    .text-badge { font-size:18px; font-family:monospace; font-weight:700; text-anchor:middle; }
    .text-edge { font-size:18px; font-family:monospace; font-weight:600; fill:#475569; text-anchor:middle; }
  </style>

  <!-- 1. SWIMLANES (TIERS) -->
  <rect x="360" y="240" width="860" height="1360" class="tier-box"/>
  <text x="400" y="300" class="text-tier-title">CẤP CƠ SỞ · NHÂN VIÊN (STAFF)</text>

  <!-- 2. OVERHEAD RETURN CORRIDORS (Avoids cross-cutting nodes) -->
  <path d="M 1800 680 L 1800 160 L 790 160 L 790 440" class="line-dashed" marker-end="url(#arrow-dashed)"/>
  <rect x="990" y="130" width="440" height="60" rx="6" fill="#f4f6f8"/>
  <text x="1210" y="168" class="text-edge">STAFF SỬA &amp; NỘP LẠI (HÀNH LANG TRẢ LẠI 1)</text>

  <!-- 3. CARDS -->
  <g transform="translate(470, 440)" filter="url(#shadow)">
    <rect width="640" height="230" class="node-return"/>
    <rect x="230" y="24" width="180" height="44" class="badge-return"/>
    <text x="320" y="53" class="text-badge" fill="#d97706">TRẢ LẠI</text>
    <text x="320" y="125" class="text-title">Bị từ chối cấp Đơn vị</text>
    <text x="320" y="165" class="text-sub">rejected · bắt buộc có nhận xét</text>
  </g>

  <!-- 4. BOTTOM LEGEND BAR -->
  <line x1="360" y1="1760" x2="3840" y2="1760" stroke="#cbd5e1" stroke-width="2"/>
  <g transform="translate(360, 1820)">
    <text x="0" y="24" font-size="22" font-weight="700" fill="#1e293b">CHÚ GIẢI</text>
    <rect x="200" y="0" width="50" height="26" rx="6" class="node-normal"/>
    <text x="270" y="22" font-size="22" fill="#475569">Trạng thái thường</text>
  </g>
</svg>"""

with open("output.svg", "w", encoding="utf-8") as f:
    f.write(svg_content)
```

---

## 3. High-Resolution Headless Chrome Rasterization

Mermaid's `mmdc` utilizes Puppeteer Chromium under the hood. You can invoke the same bundled Chromium binary directly to render the SVG to a 4K PNG with zero blurriness and zero background mismatch:

### Command (PowerShell)

```powershell
$chrome = (Get-ChildItem "$env:USERPROFILE\.cache\puppeteer\chrome-headless-shell" -Recurse -Filter "chrome-headless-shell.exe" | Select-Object -First 1).FullName

& $chrome `
  --headless `
  --screenshot="output.png" `
  --window-size=4200,2160 `
  --default-background-color=f4f6f8 `
  "file:///C:/absolute/path/to/output.svg"
```

### Key Flags
* `--headless`: Runs without UI window.
* `--window-size=4200,2160`: Matches the SVG viewBox aspect ratio and resolution (4K standard).
* `--default-background-color=f4f6f8`: Matches the slate design canvas background.
* `file:///...`: Absolute file URI to the generated `.svg`.

---

## 4. Verification & Asset Pairing

1. Always output both `output.svg` (vector for Word/print) and `output.png` (high-DPI raster preview).
2. Inspect the resulting PNG using `view_file` to confirm:
   - Line connectors meet card borders cleanly without overlap.
   - Text is sharp and vertically centered.
   - Overhead corridors maintain clear separation from main forward edges.
