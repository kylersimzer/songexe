<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="brand/final/songexe-lockup-white.svg">
    <img src="brand/final/songexe-lockup-black.svg" alt="songexe" width="360">
  </picture>
</p>

<p align="center"><b>A compiler for songs.</b><br>By <a href="https://kylersimzer.com">Kyler Simzer</a> · <a href="https://songexe.com">songexe.com</a></p>

Drop a song into songexe and it writes the song's score as a JavaScript program: the sections, which ones repeat,
the chords, and every kick, snare and hat, bar by bar. Run the score and it draws the song in ASCII, a new frame
every 16th note, in a VS Code-style editor. Change a line while it plays and the picture follows.

It runs in your browser. Your songs stay on your computer.

**Open it at [songexe.com/app](https://songexe.com/app/).** Nothing to install and no account.

![songexe's terminal drawing Dallas House in the keys() field: the C# minor and F# minor chords lit on a keyboard, the loudest note marked](.github/readme/keys.gif)

<sub><i>Dallas House</i>, bar 33, in the <code>keys()</code> field: the chord being played is lit, the loudest note is marked.</sub>

## The score

This is part of the score songexe wrote for *Dallas House* (C# minor, 126.1 BPM, 9 sections from 4 distinct parts).
It is a real program: each section names the field that draws it, and the transcript fills in as the song plays.

```js
const chorus = section({
  field:  logic(),               // kick 4, snare 1, hats 4 hits a bar, one channel each
  chords: ["C#m", "F#m", "C#m", "F#m"],
  kick:   "x...x...x...x...",
  snare:  "............x...",
  hats:   "..x...x...x...x.",
  folds:  4,                     // 4 hat hits a bar
});

play(song, [
  intro(1, 10),          // drop +9.3 dB
  bridge(11, 14),
  verse(25, 8),          // first time
  chorus(33, 16),        // first time · drop +3.8 dB
  chorus(49, 16),        // 2nd time · 0.97 match to bars 33–48
  // …
]);
```

## What it does

- **Reads the song:** tempo, key, sections and repeats, chords, and the drums hit by hit. The drums come from ADTOF,
  a trained drum transcriber (see [NOTICE.md](NOTICE.md)), with songexe's own measures as the fallback.
- **Writes the score:** `dallas_house.js`, plus `drums.js`, `harmony.js`, `melody.js`, `mix.js` and the other parts it
  reads, each one a file you can open and edit.
- **Draws it in 50 fields:** 33 pictures (shapes and waves, things that grow, landscapes, tiles and type, and your own
  images) and 17 that read the song as data (studio instruments, notation, boards and games). Each section of the score picks one, or you lock one.
- **Runs it four ways:** Code (the score's own characters become the picture), Terminal (the score runs as program
  output), Debug (step through the song beat by beat) and Tracker (the song as pattern rows, one per 16th note).
- **Records it:** a 9:16 reel or a 16:9 video of the window.
- **Ends it:** on the last bar the song leaves an artifact behind, a picture of the whole song in one of 10 styles
  (a receipt, a git log, a skyline, a punch card and more). Pick one in the Artifacts tab.

| | | |
|---|---|---|
| ![seismo() field](.github/readme/seismo.png) | ![gears() field](.github/readme/gears.png) | ![crowd() field](.github/readme/crowd.png) |
| `seismo()` A pen recorder. One column is one 16th note. | `gears()` A tooth per hit. The chord gear playing is lit. | `crowd()` Front rows duck on the kick, the back sways with the hats. |

## Run it

**In your browser:** open [songexe.com/app](https://songexe.com/app/) and drop an audio file onto the window. Chrome
or Edge can install it from there as an app that also works offline. Recording video needs Chrome or Edge.

**On your own computer:** songexe is one HTML file with no build step and nothing to install from npm. It needs a
local web server so the browser lets it load its own files.

With Python 3:

```bash
git clone https://github.com/kylersimzer/songexe.git
cd songexe
python -m http.server 5288 --bind 127.0.0.1
```

Then open http://127.0.0.1:5288 and drop an audio file onto the window.

**Windows:** double-click `songexe.vbs`. It starts a small server for this folder (reachable from this computer only)
and opens songexe in its own app window in Chrome or Edge. You can install it from there as an app.

### Keys

| Key | What it does |
|---|---|
| Ctrl+O | Open a song (or drop an audio file anywhere) |
| F5 or Space | Run or pause the score |
| ← → | Back or forward 5 seconds |
| Shift+← → | Previous or next section |
| ↑ ↓ | Volume up or down (only what you hear: recordings stay at full level) |
| M | Mute or unmute |
| Alt+1 to Alt+4 | Code, Terminal, Debug, Tracker |
| E | Next field |
| T | Next theme |
| P | Show the artifact (the song's last-bar picture) or hide it |
| 1 to 6 | Field, chord picture, drum rings, edge, flashes, spin: each on or off (0 turns them all back on) |
| U | Zen: hide the window around the picture |
| Ctrl+S | Save the score |
| Alt+R | Recompile with new fields |
| F1 or Ctrl+Shift+P | Command palette |
| R | Record a 9:16 reel (R again or Esc to stop) |
| Shift+R | Record a 16:9 video of the window |
| F | Full screen |

## What's here

| Path | What |
|---|---|
| `index.html` | The whole app: analysis, the score, the editor, the fields and recording |
| `sw.js`, `manifest.webmanifest` | Let songexe install as an app and open offline |
| `models/` | The ADTOF drum model weights, under their own license (CC BY-NC-SA 4.0) |
| `icons/`, `brand/` | The `<o>` mark, the app icons and the scripts that build them |
| `site/` | songexe.com: one static page, its share image (`og.png`), `robots.txt` and `sitemap.xml` |
| `.github/workflows/pages.yml` | Publishes songexe.com with GitHub Pages: `site/` at the top, the app at `/app` |
| `songexe.vbs`, `songexe-server.pyw` | The Windows launcher and its local server |

## Privacy

songexe sends nothing anywhere. The song is decoded and analysed in your browser. So that reopening songexe brings
your songs back, it keeps a copy of each song you open, and your settings, in this browser's own storage on your
computer. It never changes the files on your disk. Audio files are kept out of this repository by `.gitignore`.

## License

The code is MIT (see [LICENSE](LICENSE)). The ADTOF model in `models/` is CC BY-NC-SA 4.0 and may not be used
commercially. If you use songexe in a public project, please credit it as **"songexe by Kyler Simzer"**. This is
a request, not a license requirement. [NOTICE.md](NOTICE.md) has the details, including the music.

**Music:** none is included. The songs shown here and on songexe.com, including *Dallas House*, are © Kyler Simzer,
all rights reserved, and are **not** covered by the MIT License. No reuse, redistribution, sampling or sync without
permission.

## Kyler Simzer

Music and code by Kyler Simzer: [kylersimzer.com](https://kylersimzer.com) · [godmix.app](https://godmix.app) ·
[stems.fm](https://stems.fm) · [Spotify](https://open.spotify.com/artist/7aVm8fnxM8eVrusQveFs98) ·
[Apple Music](https://music.apple.com/us/artist/kyler-simzer/1826036316) · [SoundCloud](https://soundcloud.com/kylersimzer) ·
[YouTube](https://www.youtube.com/@kyler_) · [Instagram](https://www.instagram.com/kyler/) · [X](https://x.com/kyler1s)

Contact: kyler@stems.fm
