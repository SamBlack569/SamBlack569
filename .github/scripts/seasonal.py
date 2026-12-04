import datetime, pathlib, random, re

THEMES = {
    "default": {
        "gif": "gifs/spongvibing.jpg",
        "eq_color": "rainbow",
        "title": "👽🪐 Online Presence 🌐🤖",
    },
    "halloween": {
        "gif": "gifs/halloween.gif",
        "eq_color": ["F75F1C", "881EE4"],  # one is picked at random each run
        "title": "🎃👻 Online Presence 🦇🕸️",
    },
    "christmas": {
        "gif": "gifs/christmas.gif",
        "eq_color": ["D42426", "165B33"],  # red / green, one is picked at random each run
        "title": "🎄🎅 Online Presence ❄️🎁",
    },
}

today = datetime.date.today()
md = (today.month, today.day)
if (10, 1) <= md <= (10, 31):
    theme = "halloween"
elif (12, 1) <= md <= (12, 26):
    theme = "christmas"
else:
    theme = "default"
t = THEMES[theme]

readme = pathlib.Path("README.md")
text = readme.read_text(encoding="utf-8")

# 1. Vibing image (finds the <img> with alt="Vibing")
text = re.sub(r'(<img src=")[^"]*(" alt="Vibing")', rf'\g<1>{t["gif"]}\g<2>', text)

# 2. eq_color in both Spotify URLs (light + dark)
eq = t["eq_color"]
if isinstance(eq, list):
    eq = random.choice(eq)
text = re.sub(r'eq_color=[^&"]*', f'eq_color={eq}', text)

# 3. Online Presence heading
text = re.sub(r'(<h3 align="center">).*?(</h3>)', rf'\g<1> {t["title"]}\g<2>', text)

readme.write_text(text, encoding="utf-8")
print(f"Theme: {theme}")