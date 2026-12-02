# models

## adtof-frame-rnn.bin

songexe reads a song's drums with the trained weights of **ADTOF**'s Frame_RNN drum transcription model, by Mickaël Zehren, Marco Alunno and Paolo Bientinesi:

- *ADTOF: A large dataset of non-synthetic music for automatic drum transcription*, ISMIR 2021
- *High-Quality and Reproducible Automatic Drum Transcription from Crowdsourced Data*, Signals 4(4), 2023
- https://github.com/MZehren/ADTOF

**Licence.** The weights are licensed under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/). The full text is in [LICENSE-ADTOF.txt](LICENSE-ADTOF.txt).

- This file is an adaptation of ADTOF's weights, so it is shared under the same licence and may not be used commercially.
- The licence covers only this folder's weights. songexe's own code is licensed separately.

**Where it came from.**

- Source: `src/adtof_pytorch/data/adtof_frame_rnn_pytorch_weights.pth` in https://github.com/xavriley/ADTOF-pytorch, a PyTorch conversion of ADTOF's TensorFlow model.
- Git blob `773d228e4a4250ed278aecb9fe61e5d0ed611324`, 3,617,805 bytes, checked against the repository.
- Opened without running it: the pickle was read by a reader that accepts only tensor records, with no PyTorch installed.
- The numbers were written out unchanged, as float32.

**Format.**

- 450,125 little-endian float32 values, 1,800,500 bytes, with no header.
- They are in the order of the model's state dict:
  - The two convolution blocks, each holding conv, batch norm, conv, batch norm.
  - The three bidirectional GRU layers, forward direction first.
  - The output layer.
- The network that reads them is written out in plain JavaScript in `index.html`; search for `adtofWorker`.
