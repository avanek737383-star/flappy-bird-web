import pathlib
html = pathlib.Path(__file__).parent.joinpath("public/index.html").read_text()
for needle in ["Flappy Bird", "pointerdown", "localStorage", "maximum-scale=1", "Game Over"]:
    assert needle in html, needle
assert "wakeLock" not in html and "requestFullscreen" not in html
# Header must stay clear of the launcher's floating Awake/X controls.
assert "align-self:flex-start" in html and "max-width:44vw" in html
print("flappy tests pass")
