# news-image-20261204 — The World in One Page

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbarrrputraa/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbarrrputraa/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image summing up the world's news of **Friday 4 December 2026**,
built for the [make.fun bounty](https://make.fun/bounty/news-image-20261204).

## The image

A 1024×1024 broadsheet front page — *THE WORLD in one page* — with the
day's verified news:

- **Lead:** Kim Jong Un returns home at dawn on Friday aboard his
  private train, ending his first state visit to China in 44 years and
  saying it took ties to a "new higher stage".
- **Hormuz:** Iran vows to break the US naval blockade on its oil
  exports in the Strait of Hormuz.
- **Washington:** Trump issues 63 pardons and commutations in a single
  batch.
- **Sudan:** the UAE withdraws from the international Quad on Sudan,
  citing differences over the path to peace.
- **Aid:** the UN seeks $2.8bn to tackle famine risk in the Horn of
  Africa.
- **Climate:** the strongest El Niño ever recorded is set to peak in
  December–January, the UN says.
- **Disaster:** a magnitude 5.5 earthquake strikes Çorum province in
  central Turkey.
- **Also today:** Maria Ressa testifies at Duterte's ICC trial, Estonia
  closes its border with Russia, Trump and Xi are to meet at the G20
  on 14–15 December, Israel's coalition wobbles, and Nepal's August
  flood toll jumps to 5,366 — plus a markets strip (rupee ~92.74 per
  $, RBI policy decision due).

Every figure was verified on 4 December 2026 against Reuters, AP, NBC
and Jagran Josh. No story was invented.

## How it runs

Pure Python standard library — no network, nothing installed.
`main.py` draws the page with `render.py` (a small raster canvas, an
embedded 5×7 bitmap font and a zlib PNG encoder) and writes
`entry.png` to `$MAKEFUN_OUTPUT_DIR` (or `/output`):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The output is deterministic: two runs write byte-identical PNGs
(1024×1024, well under the 1 MiB gate).

## Files

- `main.py` — entrypoint: the broadsheet layout and the day's news.
- `render.py` — canvas, bitmap font, PNG encoder (stdlib only).
- `entry.png` — the rendered image, for reference.
- `.makefun/owner.json` — the payout wallet for this entry.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=zm2jvf0q&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
