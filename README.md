# THE WORLD — Monday, 7 December 2026

[![Competition](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/alaminishak280-svg/news-image-7dec-sumup/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/alaminishak280-svg/news-image-7dec-sumup/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

A [make.fun](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202) entry: a program that writes one newspaper-style front page summing up Monday 7 December 2026's world news in a single 1024x1024 image.

## The six stories

All six were live-researched and cross-verified against at least two sources each; all were reported 6–7 December 2026.

1. **LEAD — Five tankers ablaze in the Strait of Hormuz.** Iran's Revolutionary Guard said five tankers were hit by explosions and caught fire in the eastern Strait of Hormuz on Saturday, accusing the vessels of illicit crude transfers on unauthorised routes. Sources: Al Jazeera, Arab News, AP.
2. **Fort Hood shooter executed by firing squad.** Nidal Hasan, 56, was executed at Fort Hood, Texas, on Saturday for the 2009 shooting that killed 13 people — the first US military execution since 1961. Sources: CNN, Al Jazeera.
3. **Hamas military chief killed in Gaza strike.** An Israeli pre-dawn strike on a Gaza City apartment killed Nafez Sabih, head of Hamas's military wing, Hamas confirmed on Sunday. Six people died, including two children. Sources: Times of Israel, Arab News.
4. **Mine siege ends: nine dead, 1,000 rescued.** Gunmen stormed Barrick's Reko Diq copper-gold mine in Balochistan on Friday night, taking hostages. Forces ended the siege on Saturday: nine dead, seven attackers killed, over 1,000 rescued. Sources: Al Jazeera, Dawn.
5. **Gambians vote with marbles.** Gambians voted on Saturday in a presidential election, dropping marbles into colour-coded drums instead of paper ballots. President Adama Barrow seeks a third term; results were expected on Sunday. Sources: Al Jazeera, Anadolu.
6. **Congress sweeps Ladakh polls.** Congress won 50 of 96 seats declared so far in Ladakh's first eight-district hill council polls, taking 19 of 22 in Leh and ending the BJP's two terms there. The BJP held Zanskar; independents surged in Kargil. Sources: The Hindu, NDTV.

## How to run

```sh
python3 tools/render_news.py   # re-render entry.png (deterministic)
python3 main.py                # validate entry.png and copy it to $MAKEFUN_OUTPUT_DIR (default /output/entry.png)
```

`main.py` uses only the Python standard library and makes no network calls. It checks the PNG magic, the IHDR (1024x1024), the 1 MiB size limit and the IEND chunk, copies the file, then re-verifies the copy byte-for-byte. Running it twice produces byte-identical output (sha256 `13652e001d5d8d719520c27ad9aa22433119e0c641de81f49d0d2216d3982f6b`).

`tools/render_news.py` draws the page with Pillow (DejaVu fonts): masthead, lead story with a hand-drawn tanker scene, and five smaller stories, each with its own hand-drawn scene panel.

## Licence

MIT — see [LICENSE](LICENSE).
