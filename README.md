# Anthology of Chinese Folk Songs

This repository is part of the paper “The Renaissance of Expert Systems: Optical Recognition of Printed Chinese Jianpu Musical Scores with Lyrics” ([arXiv: 2512.14758](https://arxiv.org/abs/2512.14758)). The OMR pipeline used to build this dataset is at [Renaissance of Expert Systems Jianpu OMR Pipeline](https://github.com/m-july/Renaissance-of-Expert-Systems-Jianpu-OMR-Pipeline).

## Content

This dataset contains 10,479 songs from 14 volumes of the _Anthology of Chinese Folk Songs_(《中国民间歌曲集成》). The dataset includes:

- **Lyrics-included subset**: all pieces from Volume _Jiangsu I_ (788), _Jiangsu II_ (636), _Guangdong_ (1,073), _Hebei I_ (513), _Shanghai_ (831), _Sichuan I_ (707), _Tianjin_ (608), _Hainan_ (959), _Hebei II_ (687), _Henan_ (987), _Jilin_ (865), _Beijing_ (516), _Shaanxi I_ (594) and _Shaanxi II_ (715).


## Formats

- MIDI (`*.mid`)

- MusicXML (`*.musicxml`)

- Debug Visualization Images (`*.png`)

See Important Note below for more details.

## Repository Structure

```
.
├── lyrics-included/
│   ├── guangdong/
│   ├── jiangsu1/
│   └── jiangsu2/
└── melody-only/
    ├── hainan/
    ├── hebei1/
    ├── hebei2/
    ├── ...
    └── tianjin/

```

## Important Note

Original scanned images will not be made available to the public since they are copyrighted works.

The dataset has not yet been fully cleaned. Users may therefore need to perform additional preprocessing, such as correcting and normalizing measure boundaries (e.g. based on the surrounding measures), since the automatically recognized measures may not always have the expected duration.

After recognition, some lyric characters are missing in Volume _Shaanxi II_. We recommend you use this volume cautiously.

## Versions

Current Version: v260715, 10,479 songs from 14 volumes.

(v251218) 8,654 songs from 11 volumes, including 4 melody-only volumes.

(25/11/03) For CSMT2025 conference: [Anthology-of-Chinese-Folk-Songs-v251103](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs-v251103)

(25/09/01) For CSMT2025 reviewers: [Anonymized-Subset-of-Anthology-of-Chinese-Folk-Songs](https://github.com/m-july/Anonymized-Subset-of-Anthology-of-Chinese-Folk-Songs)

