# Anthology of Chinese Folk Songs

This repository is part of the paper “The Renaissance of Expert Systems: Optical Recognition of Printed Chinese Jianpu Musical Scores with Lyrics” ([arXiv: 2512.14758](https://arxiv.org/abs/2512.14758)). The OMR pipeline used to build this dataset is at [Renaissance of Expert Systems Jianpu OMR Pipeline](https://github.com/m-july/Renaissance-of-Expert-Systems-Jianpu-OMR-Pipeline).

## Content

This dataset contains 8,654 songs from 11 volumes of the _Anthology of Chinese Folk Songs_(《中国民间歌曲集成》). The dataset is divided into two subsets:

- **Lyrics-included subset** all pieces from Volume _Jiangsu I_ (788), _Jiangsu II_ (636), _Guangdong_ (1,073), _Hebei I_ (513), _Shanghai_ (831), _Sichuan I_ (707) and _Tianjin_ (608), with a total of 5,156 songs.

- **Melody-only subset**: all pieces from Volume _Hainan_ (959), _Hebei II_ (687), _Henan_ (987) and _Jilin_ (865), with a total of 3,498 songs.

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

## Versions

Current Version: v251218

(25/11/03) For CSMT2025 conference: [Anthology-of-Chinese-Folk-Songs-v251103](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs-v251103)

(25/09/01) For CSMT2025 reviewers: [Anonymized-Subset-of-Anthology-of-Chinese-Folk-Songs](https://github.com/m-july/Anonymized-Subset-of-Anthology-of-Chinese-Folk-Songs)

