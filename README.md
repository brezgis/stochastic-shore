<div align="center">

# Stochastic Shore

This is a small, drifting beach you can visit. It runs on your local clock, and the tide leaves things behind.

**Visit it at [shore.brezgis.com](https://shore.brezgis.com).**

<img src="docs/demo.webp" alt="A sandpiper on the waterline, and a clicked shell offering to tune in to a radio station" width="100%">

</div>

<table>
<tr>
<td width="50%" align="center" valign="top">

<img src="docs/draw.webp" alt="Drawing a heart in the sand while a dolphin leaps offshore" width="100%">

You can draw in the sand, and sometimes a dolphin comes by.

</td>
<td width="50%" align="center" valign="top">

<img src="docs/fish.webp" alt="A big clownfish coming up out of the water after a click" width="100%">

Click a ripple ring on the water to reel up a fish.

</td>
</tr>
</table>

The sun rises around 6am and sets around 6pm, wherever you are. Shells, sea glass, coral, and the odd message
in a bottle wash up along the wrack line and drift out again. Photoreal creatures wander the sand over a
pixel-animated sea. Sandpipers dart, hermit crabs trundle, a sea turtle is rare, and a dolphin is rarer still.

Almost everything is clickable.

- **Shells** are radios. Pick one up and hold it to your ear to hear a live FM stream from somewhere in the
  world, such as freeform WFMU, college radio, classical, old-time sci-fi, or a station in Mexico City. A
  different shell gives you a different signal.
- **Crabs** quote ancient philosophy and poetry from Plato, Confucius, Laozi, and Du Fu.
- **Other wash-ups** offer small facts and stranger messages.
- **Seagulls** do not appreciate being clicked.

You can also **drag** shells, kelp, crabs, and the rest around the sand, though anything you drop in the sea is
gone. You can **draw in the sand** with a click-drag, and you can **go fishing** by clicking a ripple-ring on
the water to reel up a fish or, rarely, an octopus. The button in the corner turns on ambient gulls and surf,
which play separately from the radio.

## Run it

It is a static site of plain HTML, Canvas 2D, and ES modules, with no build step.

```sh
git clone https://github.com/brezgis/stochastic-shore.git
cd stochastic-shore
python3 -m http.server 8000
# open http://localhost:8000
```

The PNGs in `assets/` are the master sprites. The page loads WebP versions of them from `assets/sm/` (canvas)
and `assets/hd/` (zoom overlays). After you add or change a sprite, run `python3 tools/build_sprites.py`, which
needs Pillow.

## Credits and licence

- The **code** is free to read and reuse under the [MIT License](LICENSE).
- The **texts** are public-domain translations of Plato (Jowett), Confucius (Legge), Laozi (Legge), Marcus Aurelius (Long), and Du Fu (Witter Bynner, *The Jade Mountain*, 1929), via Project Gutenberg and Wikisource.
- The **radio** is streamed live from public internet stations, and all broadcasts belong to their stations.
- The **sound effects** are from the [Freesound](https://freesound.org) community.
- The **imagery** consists of third-party cut-out photographs used as placeholders.

If you are a rights-holder and would like a credit corrected or an asset removed, please open an issue.
