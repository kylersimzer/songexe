# Notice

songexe is made by Kyler Simzer · [kylersimzer.com](https://kylersimzer.com) · kyler@stems.fm

## What the MIT License covers

The songexe code, the page at `site/`, the brand files in `brand/` and the icons in `icons/` are © 2026 Kyler Simzer
and released under the MIT License (see [LICENSE](LICENSE)). You can use, change and share them, including
commercially, as long as the copyright notice and the license come with them.

**Credit request (not a license requirement):** if you use songexe in a public project, a video or anything paid,
please credit it visibly as **"songexe by Kyler Simzer"**.

The MIT License covers copyright only. It does not give anyone the use of the songexe name or the `<o>` mark to
present another project as songexe or as made by Kyler Simzer.

## What it does not cover

### The ADTOF drum model (`models/`)

`models/adtof-frame-rnn.bin` holds the trained weights of **ADTOF**, a drum transcription network by Mickaël Zehren,
Marco Alunno and Paolo Bientinesi ([github.com/MZehren/ADTOF](https://github.com/MZehren/ADTOF)):

- M. Zehren, M. Alunno and P. Bientinesi, "ADTOF: A large dataset of non-synthetic music for automatic drum
  transcription", ISMIR 2021.
- M. Zehren, M. Alunno and P. Bientinesi, "High-quality and reproducible automatic drum transcription from
  crowdsourced data", Signals, 2023.

The weights are under their own license, **Creative Commons Attribution-NonCommercial-ShareAlike 4.0**
(`models/LICENSE-ADTOF.txt`), and **not** under the MIT License. songexe stores them as one flat file of 450,125
32-bit numbers, in the order its JavaScript reads them. They may not be used commercially. If you build
something commercial from songexe, leave `models/` out; songexe still reads the drums without it, from its own
measures.

songexe's own JavaScript that runs the network (in `index.html`) is MIT.

### Music

No music is included in this repository. Audio files are kept out of it on purpose (see `.gitignore`). The songs
shown on songexe.com and in this README, including *Dallas House*, are © Kyler Simzer, all rights reserved. The
pictures and clips of songexe drawing them are there to show the app, and they grant no rights in the songs.
No reuse, redistribution, sampling or sync without permission.
