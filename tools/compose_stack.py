"""Compose the 'Tech Universe' logo wall SVG.

usage: python -I compose_stack.py <simple-icons/icons dir> <simple-icons.json> <lobe icons dir> <out.svg>
Icons: Simple Icons (CC0) and LobeHub Icons (MIT). Logos are trademarks of their owners.
"""
import json
import re
import sys
from xml.sax.saxutils import escape

SI_DIR, SI_JSON, LOBE_DIR, OUT = sys.argv[1:5]

si_data = json.load(open(SI_JSON, encoding="utf-8"))
si_data = si_data if isinstance(si_data, list) else si_data["icons"]
SI_HEX = {d["slug"]: "#" + d["hex"] for d in si_data}

FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Helvetica, Arial, sans-serif"
WHITE = "#E6EDF3"

# (label, source, name, fill override, glow override)
#   source: si = Simple Icons slug, lobe = LobeHub file stem, mono = text monogram
CATEGORIES = [
    ("Frontier AI labs & models", "#FF8A4C", [
        ("Anthropic", "lobe", "anthropic", "#F4F1EA", "#D97757"),
        ("Claude", "lobe", "claude-color", None, "#D97757"),
        ("OpenAI", "lobe", "openai", WHITE, "#10A37F"),
        ("Gemini", "lobe", "gemini-color", None, "#3186FF"),
        ("xAI Grok", "lobe", "grok", WHITE, "#9CA3AF"),
        ("Meta Llama", "lobe", "meta-color", None, "#0082FB"),
        ("Mistral AI", "lobe", "mistral-color", None, "#FA520F"),
        ("Qwen", "lobe", "qwen-color", None, "#615CED"),
        ("Kimi", "lobe", "kimi-color", None, "#3B82F6"),
        ("GLM · Z.ai", "lobe", "zhipu-color", None, "#3859FF"),
        ("NVIDIA NIM", "lobe", "nvidia-color", None, "#76B900"),
        ("Hugging Face", "lobe", "huggingface-color", None, "#FFD21E"),
        ("Stability AI", "lobe", "stability-color", None, "#A855F7"),
    ]),
    ("AI coding agents & dev tools", "#A78BFA", [
        ("Claude Code", "lobe", "claudecode-color", None, "#D97757"),
        ("Codex", "lobe", "codex-color", None, "#7C83FF"),
        ("Gemini CLI", "lobe", "geminicli-color", None, "#3186FF"),
        ("Copilot", "lobe", "githubcopilot", WHITE, "#8957E5"),
        ("Cursor", "lobe", "cursor", WHITE, "#A1A1AA"),
        ("Windsurf", "lobe", "windsurf", WHITE, "#2DD4BF"),
        ("Cline", "lobe", "cline", WHITE, "#60A5FA"),
        ("Roo Code", "lobe", "roocode", WHITE, "#F59E0B"),
        ("Kilo Code", "lobe", "kilocode", "#F5E663", "#F5E663"),
        ("OpenCode", "lobe", "opencode", WHITE, "#A1A1AA"),
        ("OpenHands", "lobe", "openhands-color", None, "#FFE165"),
        ("Goose", "lobe", "goose", WHITE, "#A1A1AA"),
        ("Kiro", "lobe", "kiro-color", None, "#9046FF"),
        ("Trae", "lobe", "trae-color", None, "#32F08C"),
        ("Junie", "lobe", "junie-color", None, "#47E054"),
        ("Qoder", "lobe", "qoder-color", None, "#2ADB5C"),
        ("CodeBuddy", "lobe", "codebuddy-color", None, "#6C5CE7"),
        ("Antigravity", "lobe", "antigravity-color", None, "#4285F4"),
        ("Zencoder", "lobe", "zencoder-color", None, "#FF4F79"),
        ("Hermes Agent", "lobe", "hermesagent", WHITE, "#C084FC"),
        ("OpenClaw", "lobe", "openclaw-color", None, "#FF5A36"),
        ("MCP", "lobe", "mcp", WHITE, "#A1A1AA"),
    ]),
    ("AI infrastructure, compute & creative AI", "#22D3EE", [
        ("Ollama", "lobe", "ollama", WHITE, "#E5E7EB"),
        ("LM Studio", "lobe", "lmstudio", WHITE, "#8B5CF6"),
        ("Kaggle TPU", "si", "kaggle", None, None),
        ("Colab", "lobe", "colab-color", None, "#F9AB00"),
        ("Modal", "si", "modal", None, None),
        ("RunPod", "mono", "RP", "#B794F6", "#7C3AED"),
        ("E2B", "mono", "E2B", "#FF9F45", "#FF8800"),
        ("Daytona", "mono", "D", "#5EEAD4", "#14B8A6"),
        ("OpenRouter", "lobe", "openrouter-color", None, "#6366F1"),
        ("PyTorch", "si", "pytorch", None, None),
        ("Apple MLX", "mono", "MLX", WHITE, "#9CA3AF"),
        ("Tripo 3D", "lobe", "tripo-color", None, "#F5C542"),
        ("Firecrawl", "lobe", "firecrawl-color", None, "#FA5D19"),
    ]),
    ("Languages", "#FACC15", [
        ("TypeScript", "si", "typescript", None, None),
        ("JavaScript", "si", "javascript", None, None),
        ("Python", "si", "python", "#5A9FD4", None),
        ("Rust", "si", "rust", WHITE, "#DEA584"),
        ("Swift", "si", "swift", None, None),
        ("C#", "mono", "C#", "#C77DDB", "#9B4F96"),
        ("Go", "si", "go", None, None),
        ("C", "si", "c", None, None),
        ("Kotlin", "si", "kotlin", None, None),
        ("Luau", "si", "luau", None, None),
        ("Lean 4", "mono", "Lean", WHITE, "#5B8DEF"),
        ("Bash", "si", "gnubash", None, None),
        ("PowerShell", "mono", "PS>", "#6FA8FF", "#5391FE"),
    ]),
    ("Engines, frameworks & 3D", "#34D399", [
        ("Unity", "si", "unity", WHITE, "#A1A1AA"),
        ("Roblox Studio", "si", "robloxstudio", None, None),
        ("Three.js", "si", "threedotjs", WHITE, "#049EF4"),
        ("Blender", "si", "blender", None, None),
        ("React", "si", "react", None, None),
        ("Next.js", "si", "nextdotjs", WHITE, "#FFFFFF"),
        ("Node.js", "si", "nodedotjs", None, None),
        ("Electron", "si", "electron", "#9FEAF9", "#47848F"),
        ("Vite", "si", "vite", None, None),
        ("Tailwind", "si", "tailwindcss", None, None),
        ("Bun", "si", "bun", "#FBF0DF", "#F472B6"),
        ("WebRTC", "si", "webrtc", WHITE, "#4FC3F7"),
        ("FFmpeg", "si", "ffmpeg", "#3FBF3F", None),
    ]),
    ("Cloud, data & platforms", "#60A5FA", [
        ("Vercel", "si", "vercel", WHITE, "#FFFFFF"),
        ("Cloudflare", "si", "cloudflare", None, None),
        ("Supabase", "si", "supabase", None, None),
        ("Neon", "si", "neon", None, None),
        ("Upstash", "si", "upstash", None, None),
        ("PostgreSQL", "si", "postgresql", "#6B8FE8", None),
        ("Redis", "si", "redis", None, None),
        ("Clerk", "si", "clerk", "#8F75FF", None),
        ("Railway", "si", "railway", WHITE, "#A855F7"),
        ("Fly.io", "si", "flydotio", "#A78BFA", "#7B3BE2"),
        ("Docker", "si", "docker", None, None),
        ("GitHub", "si", "github", WHITE, "#8B949E"),
        ("Actions", "si", "githubactions", None, None),
        ("Google Cloud", "si", "googlecloud", None, None),
        ("Apple", "si", "apple", WHITE, "#A1A1AA"),
        ("Xcode", "si", "xcode", None, None),
        ("App Store", "si", "appstore", None, None),
        ("Steam", "si", "steam", WHITE, "#66C0F4"),
        ("Shopify", "si", "shopify", None, None),
        ("Telegram", "si", "telegram", None, None),
        ("YouTube", "si", "youtube", None, None),
        ("Notion", "si", "notion", WHITE, "#A1A1AA"),
        ("Obsidian", "si", "obsidian", "#A47CF3", None),
        ("Tailscale", "si", "tailscale", WHITE, "#A1A1AA"),
        ("Binance", "si", "binance", None, None),
        ("KuCoin", "si", "kucoin", None, None),
    ]),
    ("Security, OS & systems", "#F87171", [
        ("Kali Linux", "si", "kalilinux", "#7FB2D1", "#557C94"),
        ("Metasploit", "si", "metasploit", None, None),
        ("Arch Linux", "si", "archlinux", None, None),
        ("Ubuntu", "si", "ubuntu", None, None),
        ("Alpine", "si", "alpinelinux", "#2B9FD9", "#0D597F"),
        ("Linux", "si", "linux", "#FCC624", None),
        ("Android", "si", "android", None, None),
        ("VirtualBox", "si", "virtualbox", "#5B8DEF", None),
        ("Git", "si", "git", None, None),
    ]),
]


def luminance(hex_color):
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    lin = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def expand(c):
    h = c.lstrip("#")
    return "#" + ("".join(ch * 2 for ch in h) if len(h) == 3 else h)


uid = [0]


def load_icon(source, name):
    path = f"{SI_DIR}/{name}.svg" if source == "si" else f"{LOBE_DIR}/{name}.svg"
    raw = open(path, encoding="utf-8").read()
    root = re.match(r"<svg([^>]*)>", raw)
    attrs = root.group(1)
    viewbox = re.search(r'viewBox="([^"]+)"', attrs).group(1)
    inner = raw[root.end():raw.rindex("</svg>")]
    inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S)
    # keep root-level fill / fill-rule so currentColor icons render
    keep = " ".join(re.findall(r'(?:fill|fill-rule)="[^"]*"', attrs))
    # namespace ids so gradients from different icons never collide
    uid[0] += 1
    p = f"i{uid[0]}-"
    inner = re.sub(r'id="([^"]+)"', lambda m: f'id="{p}{m.group(1)}"', inner)
    inner = re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#{p}{m.group(1)})", inner)
    inner = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{p}{m.group(1)}"', inner)
    return viewbox, keep, inner


W = 1400
COLS = 13
PITCH_X = 100
TILE = 76
ICON = 40
ROW_H = 120
MARGIN_X = (W - COLS * PITCH_X) // 2
HEADER_H = 190
BAND_HEAD = 50
BAND_GAP = 22
FOOTER_H = 70

out_defs = []
out_body = []
total = sum(len(c[2]) for c in CATEGORIES)


def rows_for(n):
    nrows = -(-n // COLS)
    base, extra = divmod(n, nrows)
    return [base + (1 if i < extra else 0) for i in range(nrows)]


y = HEADER_H
for ci, (title, accent, items) in enumerate(CATEGORIES):
    # band heading: pill + count + fading rule
    label = title.upper()
    pill_w = int(sum(5.2 if ch == ' ' else 4.6 if ch in ',.' else 9.4 for ch in label)) + 48
    x0 = MARGIN_X + (PITCH_X - TILE) // 2
    out_defs.append(
        f'<linearGradient id="rule{ci}" x1="0" x2="1" y1="0" y2="0">'
        f'<stop offset="0" stop-color="{accent}" stop-opacity=".55"/>'
        f'<stop offset="1" stop-color="{accent}" stop-opacity="0"/></linearGradient>')
    out_body.append(
        f'<rect x="{x0}" y="{y}" width="{pill_w}" height="30" rx="15" fill="{accent}" fill-opacity=".12" '
        f'stroke="{accent}" stroke-opacity=".45"/>'
        f'<circle cx="{x0 + 16}" cy="{y + 15}" r="4" fill="{accent}"/>'
        f'<text x="{x0 + 28}" y="{y + 20}" font-size="12.5" font-weight="700" letter-spacing="1.6" '
        f'fill="{accent}">{escape(label)}</text>'
        f'<text x="{x0 + pill_w + 14}" y="{y + 20}" font-size="13" font-weight="600" fill="#6E7681">{len(items)}</text>'
        f'<rect x="{x0 + pill_w + 40}" y="{y + 14.5}" width="{W - x0 - (x0 + pill_w + 40)}" height="1" fill="url(#rule{ci})"/>')
    y += BAND_HEAD

    idx = 0
    for count in rows_for(len(items)):
        row_w = count * PITCH_X
        rx0 = (W - row_w) // 2
        for k in range(count):
            label_txt, source, name, fill, glow = items[idx]
            idx += 1
            cx = rx0 + k * PITCH_X + PITCH_X / 2
            tx = cx - TILE / 2
            ty = y
            if source == "si":
                brand = SI_HEX[name]
                color = fill or (brand if luminance(brand) > 0.06 else WHITE)
                glow_c = glow or brand
            else:
                color = fill or WHITE
                glow_c = glow or accent
            gid = f"g{ci}-{idx}"
            out_defs.append(
                f'<radialGradient id="{gid}" cx=".28" cy=".18" r=".95">'
                f'<stop offset="0" stop-color="{glow_c}" stop-opacity=".30"/>'
                f'<stop offset=".65" stop-color="{glow_c}" stop-opacity=".05"/>'
                f'<stop offset="1" stop-color="{glow_c}" stop-opacity="0"/></radialGradient>')
            out_body.append(
                f'<rect x="{tx}" y="{ty}" width="{TILE}" height="{TILE}" rx="18" fill="#121826"/>'
                f'<rect x="{tx}" y="{ty}" width="{TILE}" height="{TILE}" rx="18" fill="url(#{gid})" '
                f'stroke="{glow_c}" stroke-opacity=".38" stroke-width="1.2"/>')
            if source == "mono":
                fs = {1: 34, 2: 28, 3: 22}.get(len(name), 17)
                out_body.append(
                    f'<text x="{cx}" y="{ty + TILE / 2 + fs * 0.36}" text-anchor="middle" font-size="{fs}" '
                    f'font-weight="800" fill="{color}">{escape(name)}</text>')
            else:
                vb, keep, inner = load_icon(source, name)
                if source == "si":
                    keep = f'fill="{color}"'
                else:
                    keep = keep.replace("currentColor", color)
                    inner = inner.replace("currentColor", color)
                    # near-black brand fills vanish on the dark tile: lift them to white
                    inner = re.sub(r'fill="(#[0-9a-fA-F]{3,6})"',
                                   lambda m: f'fill="{WHITE}"' if luminance(expand(m.group(1))) < 0.02 else m.group(0),
                                   inner)
                ix, iy = cx - ICON / 2, ty + (TILE - ICON) / 2
                out_body.append(
                    f'<svg x="{ix}" y="{iy}" width="{ICON}" height="{ICON}" viewBox="{vb}" {keep}>{inner}</svg>')
            out_body.append(
                f'<text x="{cx}" y="{ty + TILE + 22}" text-anchor="middle" font-size="13.5" font-weight="600" '
                f'fill="#C9D1D9">{escape(label_txt)}</text>')
        y += ROW_H
    y += BAND_GAP

H = y + FOOTER_H - BAND_GAP

header = f'''
  <text x="{W / 2}" y="66" text-anchor="middle" font-size="13" font-weight="700" letter-spacing="5" fill="#8B949E">EVERALD TAH  ·  TECH UNIVERSE</text>
  <text x="{W / 2}" y="114" text-anchor="middle" font-size="38" font-weight="800" fill="url(#titleGrad)">Companies, AI platforms &amp; tools I build with</text>
  <text x="{W / 2}" y="150" text-anchor="middle" font-size="17" fill="#9AA4B2">{total} technologies across {len(CATEGORIES)} domains, from frontier AI labs to game engines, cloud and security</text>'''

footer_y = H - 34
footer = f'''
  <rect x="{MARGIN_X}" y="{footer_y - 22}" width="{W - 2 * MARGIN_X}" height="1" fill="#30363D"/>
  <text x="{MARGIN_X}" y="{footer_y}" font-size="12" fill="#6E7681">Logos are trademarks of their respective owners, shown to indicate tools I have worked with.</text>
  <text x="{W - MARGIN_X}" y="{footer_y}" text-anchor="end" font-size="12" font-weight="600" fill="#8B949E">github.com/Everaldtah</text>'''

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">
<title>Everald Tah: companies, AI platforms and tools I build with</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0A0E17"/><stop offset="1" stop-color="#0F1526"/>
  </linearGradient>
  <linearGradient id="titleGrad" x1="0" x2="1">
    <stop offset="0" stop-color="#FF8A4C"/><stop offset=".35" stop-color="#F0ABFC"/>
    <stop offset=".7" stop-color="#A78BFA"/><stop offset="1" stop-color="#22D3EE"/>
  </linearGradient>
  <radialGradient id="orbA" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7C3AED" stop-opacity=".22"/><stop offset="1" stop-color="#7C3AED" stop-opacity="0"/></radialGradient>
  <radialGradient id="orbB" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#06B6D4" stop-opacity=".16"/><stop offset="1" stop-color="#06B6D4" stop-opacity="0"/></radialGradient>
  <radialGradient id="orbC" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#F97316" stop-opacity=".14"/><stop offset="1" stop-color="#F97316" stop-opacity="0"/></radialGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.1" fill="#FFFFFF" fill-opacity=".05"/></pattern>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="28"/></clipPath>
  {"".join(out_defs)}
</defs>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#dots)"/>
  <circle cx="{W * 0.12}" cy="120" r="420" fill="url(#orbC)"/>
  <circle cx="{W * 0.92}" cy="{H * 0.35}" r="520" fill="url(#orbA)"/>
  <circle cx="{W * 0.2}" cy="{H * 0.85}" r="480" fill="url(#orbB)"/>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="27.5" fill="none" stroke="#30363D" stroke-width="1.5"/>
{header}
{"".join(out_body)}
{footer}
</svg>
'''
open(OUT, "w", encoding="utf-8").write(svg)
print(f"wrote {OUT}: {W}x{H}, {total} logos, {len(svg) // 1024} KiB")
