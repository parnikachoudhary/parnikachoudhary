import datetime
import hashlib
import os

USERNAME = os.getenv("GH_USERNAME", "CYBER_ARCHITECT_0x")
CODENAME = os.getenv("GH_CODENAME", "NEURAL_DEV")
ROLE = os.getenv("GH_ROLE", "QUANTUM FULLSTACK OPERATIVE")
INTEGRITY = os.getenv("GH_INTEGRITY", "99.4%")

STACK = [
    ("Rust", 94, "#22d3ee"),
    ("TypeScript", 88, "#38bdf8"),
    ("Go", 82, "#34d399"),
    ("WebAssembly", 75, "#818cf8"),
]

MODULES = [
    ("MODULE_01", "NEURAL_ROUTING_ENGINE", "[STABLE // v3.4]", "#22d3ee"),
    ("MODULE_02", "QUANTUM_LEDGER_API", "[ENCRYPTED // 1.2K STARS]", "#a78bfa"),
    ("MODULE_03", "CYBERNETIC_UI_KIT", "[v1.0.8 // RUNNING]", "#34d399"),
]

BADGES = [
    ("KERNEL_CONTRIBUTOR", "#22d3ee"),
    ("ZERO_DAY_PATCHER", "#c084fc"),
    ("OPEN_SOURCE_PIONEER", "#34d399"),
]


def build_isometric_towers() -> str:
    """Generates a deterministic isometric neon matrix grid."""
    parts = []
    origin_x, origin_y = 600, 235
    rows, cols = 10, 10
    dx, dy = 24, 12

    # Base grid diamond
    top_pt = f"{origin_x},{origin_y - cols * dy}"
    right_pt = f"{origin_x + rows * dx},{origin_y + (rows - cols) * dy}"
    bottom_pt = f"{origin_x},{origin_y + rows * dy}"
    left_pt = f"{origin_x - cols * dx},{origin_y}"
    parts.append(
        f'<polygon points="{top_pt} {right_pt} {bottom_pt} {left_pt}" '
        f'fill="#07131f" stroke="#1e4963" stroke-width="1.5"/>'
    )

    # Grid lines
    for i in range(rows + 1):
        x1 = origin_x + i * dx
        y1 = origin_y + i * dy
        x2 = x1 - cols * dx
        y2 = y1 - cols * dy
        parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="#133247" stroke-width="1"/>'
        )
    for j in range(cols + 1):
        x1 = origin_x - j * dx
        y1 = origin_y - j * dy
        x2 = x1 + rows * dx
        y2 = y1 + rows * dy
        parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="#133247" stroke-width="1"/>'
        )

    # Isometric towers
    for r in range(rows):
        for c in range(cols):
            seed_str = f"{USERNAME}-{r}-{c}"
            digest = hashlib.md5(seed_str.encode()).hexdigest()
            val = int(digest[:2], 16)
            if val < 95:
                continue

            height = 10 + (val % 68)
            cx = origin_x + (r - c) * dx
            cy = origin_y + (r + c) * dy

            color = "#34d399" if val > 210 else ("#22d3ee" if val > 155 else "#38bdf8")

            # Top face of tower
            p1 = f"{cx},{cy - height - 10}"
            p2 = f"{cx + 10},{cy - height - 5}"
            p3 = f"{cx},{cy - height}"
            p4 = f"{cx - 10},{cy - height - 5}"

            # Left and right vertical faces
            left_face = f"{cx - 10},{cy - height - 5} {cx},{cy - height} {cx},{cy} {cx - 10},{cy - 5}"
            right_face = f"{cx},{cy - height} {cx + 10},{cy - height - 5} {cx + 10},{cy - 5} {cx},{cy}"

            parts.append(
                f'<polygon points="{left_face}" fill="{color}" fill-opacity="0.28" stroke="{color}" stroke-width="0.9"/>'
                f'<polygon points="{right_face}" fill="{color}" fill-opacity="0.16" stroke="{color}" stroke-width="0.9"/>'
                f'<polygon points="{p1} {p2} {p3} {p4}" fill="{color}" fill-opacity="0.55" stroke="{color}" stroke-width="1"/>'
            )

    return "\n".join(parts)


def build_svg() -> str:
    now_str = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    towers_svg = build_isometric_towers()

    stack_rows = []
    y_cursor = 345
    for name, pct, color in STACK:
        bar_w = int(190 * (pct / 100))
        stack_rows.append(
            f'<text x="48" y="{y_cursor}" fill="#cbd5e1" font-size="12" font-family="monospace">{name}</text>'
            f'<text x="255" y="{y_cursor}" fill="#94a3b8" font-size="12" font-family="monospace" text-anchor="end">{pct}%</text>'
            f'<rect x="48" y="{y_cursor + 6}" width="207" height="7" rx="3" fill="#0f2336"/>'
            f'<rect x="48" y="{y_cursor + 6}" width="{bar_w}" height="7" rx="3" fill="{color}"/>'
        )
        y_cursor += 34

    module_cards = []
    m_y = 145
    for mod_id, mod_name, mod_meta, color in MODULES:
        module_cards.append(
            f'<rect x="895" y="{m_y}" width="265" height="66" rx="8" fill="#091624" stroke="#1e4963" stroke-width="1.2"/>'
            f'<rect x="895" y="{m_y}" width="4" height="66" rx="2" fill="{color}"/>'
            f'<text x="912" y="{m_y + 22}" fill="{color}" font-size="11" font-weight="bold" font-family="monospace">{mod_id}</text>'
            f'<text x="912" y="{m_y + 40}" fill="#f8fafc" font-size="12" font-weight="bold" font-family="monospace">{mod_name}</text>'
            f'<text x="912" y="{m_y + 57}" fill="#94a3b8" font-size="10" font-family="monospace">{mod_meta}</text>'
        )
        m_y += 78

    badge_cards = []
    b_x = 315
    for label, color in BADGES:
        badge_cards.append(
            f'<rect x="{b_x}" y="535" width="182" height="62" rx="8" fill="#091624" stroke="{color}" stroke-opacity="0.65" stroke-width="1.2"/>'
            f'<polygon points="{b_x + 24},552 {b_x + 34},557 {b_x + 34},569 {b_x + 24},574 {b_x + 14},569 {b_x + 14},557" fill="none" stroke="{color}" stroke-width="1.5"/>'
            f'<text x="{b_x + 45}" y="569" fill="#e2e8f0" font-size="10.5" font-weight="bold" font-family="monospace">{label}</text>'
        )
        b_x += 194

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="640" viewBox="0 0 1200 640">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050b14"/>
      <stop offset="50%" stop-color="#071220"/>
      <stop offset="100%" stop-color="#040911"/>
    </linearGradient>
    <linearGradient id="bannerGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0c2438"/>
      <stop offset="50%" stop-color="#091a2c"/>
      <stop offset="100%" stop-color="#0c2438"/>
    </linearGradient>
  </defs>

  <!-- Main Background -->
  <rect width="1200" height="640" rx="14" fill="url(#bgGrad)" stroke="#183a52" stroke-width="2"/>

  <!-- Top Status Banner -->
  <rect x="24" y="20" width="1152" height="44" rx="8" fill="url(#bannerGrad)" stroke="#22d3ee" stroke-width="1.2"/>
  <text x="600" y="47" fill="#67e8f9" font-size="14" font-weight="bold" font-family="monospace" text-anchor="middle">
    SYS_STATUS: <tspan fill="#4ade80">ACTIVE</tspan> // {ROLE} // CODE_NAME: <tspan fill="#e2e8f0">{CODENAME}</tspan>
  </text>

  <!-- Left Panel: Bio-Cybernetic Status HUD -->
  <rect x="24" y="80" width="255" height="536" rx="10" fill="#07121e" stroke="#1b435e" stroke-width="1.5"/>
  <text x="42" y="106" fill="#38bdf8" font-size="12" font-weight="bold" font-family="monospace">BIO-CYBERNETIC STATUS HUD</text>

  <!-- Avatar / Scanner Box -->
  <rect x="42" y="120" width="96" height="96" rx="8" fill="#0b1d2e" stroke="#22d3ee" stroke-width="1.2"/>
  <circle cx="90" cy="158" r="18" fill="none" stroke="#38bdf8" stroke-width="1.5"/>
  <path d="M64 198 C68 180, 112 180, 116 198" fill="none" stroke="#22d3ee" stroke-width="1.5"/>
  <text x="90" y="209" fill="#67e8f9" font-size="9" font-family="monospace" text-anchor="middle">{USERNAME[:12]}</text>

  <!-- Wireframe Globe / Radar Box -->
  <rect x="148" y="120" width="113" height="96" rx="8" fill="#0b1d2e" stroke="#1e4963" stroke-width="1.2"/>
  <circle cx="204" cy="168" r="28" fill="none" stroke="#38bdf8" stroke-width="1"/>
  <ellipse cx="204" cy="168" rx="14" ry="28" fill="none" stroke="#22d3ee" stroke-width="0.9"/>
  <line x1="176" y1="168" x2="232" y2="168" stroke="#22d3ee" stroke-width="0.9"/>

  <!-- System Integrity -->
  <text x="42" y="246" fill="#94a3b8" font-size="11" font-family="monospace">SYSTEM INTEGRITY:</text>
  <text x="261" y="246" fill="#4ade80" font-size="11" font-weight="bold" font-family="monospace" text-anchor="end">{INTEGRITY}</text>
  <rect x="42" y="255" width="219" height="10" rx="4" fill="#0f2336"/>
  <rect x="42" y="255" width="215" height="10" rx="4" fill="#34d399"/>

  <!-- Cognitive Stack -->
  <text x="42" y="294" fill="#38bdf8" font-size="12" font-weight="bold" font-family="monospace">COGNITIVE STACK:</text>
  {"".join(stack_rows)}

  <!-- Telemetry Footer -->
  <text x="42" y="512" fill="#94a3b8" font-size="10.5" font-family="monospace">LAST_SYNC: {now_str}</text>
  <text x="42" y="532" fill="#22d3ee" font-size="10.5" font-family="monospace">NODE: IND-HYP-01 // ONLINE</text>

  <!-- Center Panel: Neural Matrix Contribution Grid -->
  <rect x="295" y="80" width="570" height="395" rx="10" fill="#07121e" stroke="#1b435e" stroke-width="1.5"/>
  <text x="315" y="106" fill="#38bdf8" font-size="12" font-weight="bold" font-family="monospace">NEURAL MATRIX CONTRIBUTION GRID</text>
  <text x="845" y="106" fill="#64748b" font-size="11" font-family="monospace" text-anchor="end">[COMMITS / THROUGHPUT]</text>
  {towers_svg}
  <text x="315" y="456" fill="#94a3b8" font-size="10.5" font-family="monospace">LESS COMMITS -&gt; HIGHER THROUGHPUT [0 - 128]</text>

  <!-- Bottom Center Panel: Terminal Output -->
  <rect x="295" y="487" width="570" height="129" rx="10" fill="#060f19" stroke="#1b435e" stroke-width="1.5"/>
  <text x="315" y="509" fill="#22d3ee" font-size="11.5" font-weight="bold" font-family="monospace">TERMINAL OUTPUT</text>
  <text x="315" y="527" fill="#cbd5e1" font-size="10.5" font-family="monospace">&gt; git status --neural: operational matrix synchronized</text>
  <text x="315" y="544" fill="#94a3b8" font-size="10.5" font-family="monospace">&gt; telemetry --stack: rust, typescript, go, wasm loaded</text>
  <text x="315" y="561" fill="#4ade80" font-size="10.5" font-family="monospace">&gt; daemon@cyber-os: zero critical anomalies detected</text>

  <!-- Glowing Badges Row inside Bottom Panel -->
  {"".join(badge_cards)}

  <!-- Right Panel: Active Cyber-Repos -->
  <rect x="881" y="80" width="295" height="320" rx="10" fill="#07121e" stroke="#1b435e" stroke-width="1.5"/>
  <text x="898" y="106" fill="#38bdf8" font-size="12" font-weight="bold" font-family="monospace">ACTIVE CYBER-REPOS</text>
  {"".join(module_cards)}

  <!-- Right Bottom Panel: Ram Streams / Signal -->
  <rect x="881" y="412" width="295" height="204" rx="10" fill="#07121e" stroke="#1b435e" stroke-width="1.5"/>
  <text x="898" y="438" fill="#38bdf8" font-size="12" font-weight="bold" font-family="monospace">RAM STREAMS</text>
  <polyline points="898,530 935,495 975,555 1015,485 1055,540 1095,500 1135,545 1158,510"
            fill="none" stroke="#22d3ee" stroke-width="2"/>
  <polyline points="898,550 940,565 980,515 1020,560 1060,505 1100,555 1140,520 1158,545"
            fill="none" stroke="#c084fc" stroke-width="1.8"/>
  <text x="898" y="596" fill="#64748b" font-size="10" font-family="monospace">STREAM_BUS: NOMINAL // PACKET_LOSS: 0.00%</text>
</svg>
"""


def main() -> None:
    os.makedirs("assets", exist_ok=True)
    output_path = os.path.join("assets", "cyber-hud.svg")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(build_svg())
    print(f"Generated {output_path}")


if __name__ == "__main__":
    main()
