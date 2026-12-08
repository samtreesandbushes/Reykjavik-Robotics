# Elevator muzak generator

`muzak.py` synthesises an 8-bar bossa-nova loop entirely from code – no samples:
an FM electric piano, vibraphone melody, plucked bass, brushes, shaker, a soft kick
and rim clicks, with a synthetic room reverb and a gentle low-pass for that
lift-speaker sound.

```
python3 muzak.py out.wav
```

- One bar lasts `BAR` seconds (2.8 s by default), set to match one full spin of the
  robot animation, so the music and the robot loop together.
- The loop is seamless: the reverb tail is wrapped back onto the start.
- Requires numpy and scipy.

Written with Claude (Anthropic). Code under the PolyForm Noncommercial 1.0.0 licence (see [`LICENSE`](../LICENSE)); generated audio is free to use.
