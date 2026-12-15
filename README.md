<h1 align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/brand/icon-dark.svg"><img src=".github/brand/icon-light.svg" width="56" height="56" alt=""></picture><br>Frankie MBTI</h1>

<p align="center"><b>Explore 16 personality types through preferences, cognitive functions and relationships between types.</b></p>

<p align="center">把四维偏好、认知功能和类型关系放在一起，探索 16 种人格的不同读法。</p>

<p align="center"><a href="https://mbti.songhai.site">Open app / 打开应用</a> · <a href="docs/guide.md">Guide / 指南</a> · <a href="https://github.com/SonghaiFan/frankie-mbti/issues">Issues</a></p>

<p align="center"><img src="docs/readme/assets/demo.gif" width="760" alt="Frankie MBTI — interactive preference switches, function stacks, and pairing demo"></p>

## Reading a claim / 怎样读一条观察

Switch any of the four preference pairs (**E/I**, **S/N**, **T/F**, **J/P**) to open a type and explore sixteen personalities from four angles:

拨动四组偏好（**E/I**、**S/N**、**T/F**、**J/P**）进入对应档案，从四个视角探索十六种性格类型：

- **Groups / 四大组别**：Browse the four color families (**NT**, **NF**, **SJ**, **SP**) with original character artwork and jump directly into full profiles. / 按 **NT、NF、SJ、SP** 四个颜色家族与原创角色插画浏览完整档案。
- **Cognitive functions / 认知功能**：Inspect dominant-to-inferior stacks (such as `Fi → Ne → Si → Te`) or filter types by dominant function. / 查看从主导到劣势的功能栈（如 `Fi → Ne → Si → Te`），或按主导功能筛选类型。
- **Pairing / 类型配对**：Spin two type reels side by side to see how two function stacks complement or challenge each other. / 并排转动两个类型转轮，查看两组认知功能如何互补或碰撞。
- **Perspectives & claims / 情境观点**：Filter observations by type, function, or context (work, friendship, growth). Each record preserves target, context, and source—for example, `c004-01` links an observation about the FJ group to friendship, source `004`, and `Fe`. Queries read from Neo4j when configured and fall back to bundled local records otherwise. / 每条观察都保留对象、语境与来源（如阅读某个 FJ 类型时也能看到面向 FJ 群体的记录），支持按类型与情境筛选；已配置 Neo4j 时从图谱读取，否则回退内置记录。

### Screenshots / 界面截图

<table>
  <tr>
    <td width="50%"><img src="docs/readme/assets/profile-current.png" alt="ENFP profile with four-dimension breakdown and dominant function"><br>Type profile / 完整档案与四维解析</td>
    <td width="50%"><img src="docs/readme/assets/pairing-current.png" alt="Side-by-side type reels and pairing analysis"><br>Type pairing / 双类型转轮与配对解读</td>
  </tr>
</table>

[Example record / 示例记录](src/data/claims/batch-001.json) · [Claim schema / 数据结构](src/data/claims/index.ts)

## Quick Start / 本地运行

Requires Node.js 20+ and npm. Core type browsing reads local data with no environment variables. Optional `.env.local` variables enable Neo4j claims storage (`NEO4J_URI`, `NEO4J_USERNAME`, `NEO4J_PASSWORD`, `NEO4J_DATABASE`; falls back to local seeds if unset) and server-side Gemini consultation (`GEMINI_API_KEY`, `GEMINI_MODEL`).

需要 Node.js 20+ 与 npm。基础类型浏览直接读取本地数据，无需环境变量。如需连接 Neo4j 观点图谱（未配置时自动回退到本地种子）或服务端 Gemini 咨询，可在 `.env.local` 中配置可选变量：`NEO4J_URI`、`NEO4J_USERNAME`、`NEO4J_PASSWORD`、`NEO4J_DATABASE`、`GEMINI_API_KEY`、`GEMINI_MODEL`。

```sh
git clone https://github.com/SonghaiFan/frankie-mbti.git
cd frankie-mbti
npm ci
npm run dev
```

## Architecture & Structure / 技术栈与目录结构

Built with **Next.js 15** (App Router + Turbopack), **React 19**, **TypeScript**, **Tailwind CSS 4**, **Zustand**, **Motion**, **OGL**, **Neo4j** (`neo4j-driver`), and **Google GenAI SDK** (`@google/genai`).

基于 **Next.js 15**（App Router + Turbopack）、**React 19**、**TypeScript**、**Tailwind CSS 4**、**Zustand**、**Motion**、**OGL**、**Neo4j**（`neo4j-driver`）与 **Google GenAI SDK**（`@google/genai`）构建。

- `src/app/` — Next.js pages and API routes (`/api/mbti/agent`, `/api/mbti/claims`, `/api/mbti/status`)<br>Next.js 页面路由与后端 API 接口
- `src/data/` — Bundled 16-type profiles (`src/data/core/`) and local seed claims (`src/data/claims/`)<br>内置 16 型基础档案与本地观点种子数据
- `src/services/` & `src/lib/` — Claims query service, Gemini consultation service, and Neo4j driver wrapper<br>观点检索服务、Gemini 咨询服务与 Neo4j 连接封装
- `src/components/` & `src/store/` — UI components and Zustand client state<br>界面组件与 Zustand 状态管理
- `scripts/graph/` — Neo4j migration, dry-run check, and verification scripts<br>Neo4j 图谱迁移、预检查与数据校验脚本
- `docs/` — [Project guide](docs/guide.md) and branding assets<br>[项目指南](docs/guide.md)与视觉素材说明

## Development & Testing / 开发与测试

| Command / 命令 | Description / 说明 |
| --- | --- |
| `npm run dev` | Start Next.js dev server with Turbopack / 启动 Next.js Turbopack 开发服务器 |
| `npm run lint` | Run ESLint (`next lint`) / 运行代码规范检查 |
| `npm run build` | Build production bundle (`next build`) / 构建生产版本 |
| `npm start` | Start built production server / 启动生产服务 |
| `npm run graph:check` | Dry-run Neo4j graph migration (`scripts/graph/migrate.mts --dry-run`) / 预检查图谱迁移 |
| `npm run graph:migrate` | Apply graph migration to Neo4j / 执行 Neo4j 图谱迁移 |
| `npm run graph:verify` | Verify Neo4j graph data integrity / 校验 Neo4j 图谱数据 |
| `npm run graph:reset` | Reset Neo4j graph data / 重置 Neo4j 图谱数据 |

## Contributing / 参与贡献

1. Fork the repo and create a branch from `main`.<br>Fork 本仓库并从 `main` 创建功能或修复分支。
2. Run `npm run lint` and `npm run build` (plus `npm run graph:check` when editing claims data).<br>运行 `npm run lint` 与 `npm run build` 验证（涉及观点数据时一并运行 `npm run graph:check`）。
3. Open a Pull Request summarizing your changes and test results.<br>提交 Pull Request，说明改动内容与验证结果。

## License / 许可证

No open-source license file is currently included in this repository. Please open an issue or contact the author before redistributing code or data.

本仓库暂未包含独立的开源许可证文件；如需在外部项目中使用或再分发代码与数据，请先通过 Issue 或联系作者确认授权。

---

<!-- series-footer:start -->

<p align="center">
<a href="https://github.com/SonghaiFan/frankie-dictionary"><picture data-monochrome="frankie-dictionary"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-dictionary-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-dictionary.png" width="32" height="32" alt="Blue Dictionary" title="Blue Dictionary" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-mbti"><picture data-monochrome="frankie-mbti"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-mbti-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-mbti.png" width="32" height="32" alt="Frankie MBTI" title="Frankie MBTI" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-cards"><picture data-monochrome="frankie-cards"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-cards-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-cards.png" width="32" height="32" alt="Frankie Cards" title="Frankie Cards" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-onitama"><picture data-monochrome="frankie-onitama"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-onitama-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-onitama.png" width="32" height="32" alt="Frankie Onitama" title="Frankie Onitama" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-owspace-api"><picture data-monochrome="frankie-owspace-api"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-owspace-api-badge-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-owspace-api-badge.png" width="32" height="32" alt="OWSPACE Archive" title="OWSPACE Archive · API" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-poker"><picture data-monochrome="frankie-poker"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-poker-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-poker.png" width="32" height="32" alt="Frankie Poker" title="Frankie Poker" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-werewolf"><picture data-monochrome="frankie-werewolf"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-werewolf-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-werewolf.png" width="32" height="32" alt="Werewolf Local" title="Werewolf Local" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-guitar"><picture data-monochrome="frankie-guitar"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-guitar-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-guitar.png" width="32" height="32" alt="Frankie Guitar" title="Frankie Guitar" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-generative-art"><picture data-monochrome="frankie-generative-art"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-generative-art-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-generative-art.png" width="32" height="32" alt="Frankie Generative Art Gallery" title="Frankie Generative Art Gallery" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-brain"><picture data-monochrome="frankie-brain"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-brain-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-brain.png" width="32" height="32" alt="Frankie Brain" title="Frankie Brain" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-stocks"><picture data-monochrome="frankie-stocks"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-stocks-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-stocks.png" width="32" height="32" alt="Frankie Stocks" title="Frankie Stocks" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-tarot-api"><picture data-monochrome="frankie-tarot-api"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot-api-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot-api.png" width="32" height="32" alt="Frankie Tarot API" title="Frankie Tarot · API" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-goal"><picture data-monochrome="frankie-goal"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-goal-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-goal.png" width="32" height="32" alt="Frankie Goal" title="Frankie Goal" /></picture></a>
</p>

<p align="center"><sub>Frankie series · Made by <a href="https://github.com/SonghaiFan">Songhai Fan</a></sub></p>

<!-- series-footer:end -->

<p align="right"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/brand/signature-dark.svg"><img src=".github/brand/signature-light.svg" width="90" alt="Frankie"></picture></p>
