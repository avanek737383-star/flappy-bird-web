# Flappy Bird (web service)

Persistent tailnet web version of Flappy Bird for Andrew's Service Launcher,
so it never needs weekly sideload re-signing again. Original canvas art and
code written for this project (no ripped game assets); inspired by Dong
Nguyen's Flappy Bird and by Brandon Plank's open-source iOS recreation,
which Andrew previously sideloaded.

- Run: `python3 server.py` (127.0.0.1:8113), exposed tailnet-only via
  Tailscale Serve on port 8472, listed in the Service Launcher.
- Tap / click / Space to flap. Best score persists in localStorage.
- OpenRC service `flappy-bird-web` on the NUC, auto-restarts.
