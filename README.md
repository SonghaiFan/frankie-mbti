<h1 align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/brand/icon-dark.svg"><img src=".github/brand/icon-light.svg" width="56" height="56" alt=""></picture><br>Frankie MBTI</h1>

<p align="center"><b>Explore 16 personality types through preferences, cognitive functions and relationships between types.</b></p>

<p align="center"><a href="https://songhaifan.github.io/frankie-mbti/">Introduction</a> · <a href="https://frank-mbti.vercel.app">Open app</a> · <a href="docs/guide.md">Guide</a> · <a href="README.zh-CN.md">中文</a></p>

<p align="center"><img src="docs/readme/assets/current-mobile.png" width="320" alt="Frankie MBTI — actual application interface"></p>

## What it does

- Switch the four preferences and explore type profiles, function stacks and key traits.
- Browse groups, dominant functions, pairings and the type overview.
- Read perspectives by source and context, or try optional AI consultation.

## Run locally

```sh
npm ci
npm run dev
```

Open the URL printed by Next.js. Core type pages read local data; optional Neo4j and Gemini configuration is documented in `.env.example` and the project guide.

## Before you start

Core type data and perspective data are maintained separately. Core pages do not require a database. The perspectives page uses Neo4j and falls back to local seeds when it is unavailable. Graph maintenance commands and data structures are in the project guide.

## For developers

```sh
npm run graph:check
npm run build
```

[Project guide (中文)](docs/guide.md) · [Artwork](docs/readme/README.md)

---

<!-- series-footer:start -->

<p align="center">
<a href="https://github.com/SonghaiFan/frankie-dictionary"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-dictionary.svg" width="32" height="32" alt="Blue Dictionary" title="Blue Dictionary" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-mbti"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-mbti.svg" width="32" height="32" alt="Frankie MBTI" title="Frankie MBTI" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-cards"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-cards.svg" width="32" height="32" alt="Frankie Cards" title="Frankie Cards" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-onitama"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-onitama.svg" width="32" height="32" alt="Frankie Onitama" title="Frankie Onitama" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-tarot"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot.svg" width="32" height="32" alt="Frankie Tarot" title="Frankie Tarot" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-owspace-api"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-owspace-api-badge.svg" width="32" height="32" alt="OWSPACE Archive" title="OWSPACE Archive · API" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-poker"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-poker.svg" width="32" height="32" alt="Frankie Poker" title="Frankie Poker" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-werewolf"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-werewolf.svg" width="32" height="32" alt="Werewolf Local" title="Werewolf Local" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-guitar"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-guitar.svg" width="32" height="32" alt="Frankie Guitar" title="Frankie Guitar" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-generative-art"><picture data-monochrome="frankie-generative-art"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-generative-art-dark.svg"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-generative-art.svg" width="32" height="32" alt="Frankie Generative Art Gallery" title="Frankie Generative Art Gallery" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-brain"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-brain.svg" width="32" height="32" alt="Frankie Brain" title="Frankie Brain" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-list"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-list.svg" width="32" height="32" alt="Frank’s Life List" title="Frank’s Life List" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-stocks"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-stocks.svg" width="32" height="32" alt="Frankie Stocks" title="Frankie Stocks" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-tarot-api"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot-api.svg" width="32" height="32" alt="Frankie Tarot API" title="Frankie Tarot · API" /></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-goal"><picture data-monochrome="frankie-goal"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-goal-dark.svg"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-goal.svg" width="32" height="32" alt="Frankie Goal" title="Frankie Goal" /></picture></a>
</p>

<p align="center"><sub>Frankie series · Made by <a href="https://github.com/SonghaiFan">Songhai Fan</a></sub></p>

<!-- series-footer:end -->

<p align="right"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/brand/signature-dark.svg"><img src=".github/brand/signature-light.svg" width="90" alt="Frankie"></picture></p>
