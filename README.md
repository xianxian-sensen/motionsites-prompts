# MotionSites Prompt Gallery

一个用于浏览和复制 MotionSites AI 设计提示词的网页工具。  
A web tool for browsing and copying MotionSites AI design prompts.

[中文](#中文) | [English](#english)

---

## 中文

### 内容

- `motionsites_all_prompts.csv` - 全部 1002 条提示词（单一数据源，UTF-8 带 BOM，可直接用 Excel / 表格软件打开）
- `motionsites_prompts_gallery.html` - 卡片画廊网页（独立单文件，已内嵌全部提示词数据，直接双击即可打开，不依赖本地服务器；通过 HTTP 打开且同目录有 CSV 时优先读取 CSV）
- `build_gallery.py` - 把 CSV 压缩内嵌进画廊 HTML 的构建脚本（只依赖 Python 标准库）
- `crawl_motionsites.py` - 原始抓取脚本
- `prompt-luxury-analysis/` - 提示词分析报告页面

### CSV 字段说明

| 列名 | 说明 |
| --- | --- |
| 序号 | 行号 |
| ID | 提示词唯一 ID（站点页面 https://motionsites.ai/design/ID） |
| 标题 | 提示词标题（站点当前展示名） |
| 权限 | 免费 / 付费 |
| 平台 | Website / App |
| 页面类型 | 按原站 type 归一化：首屏 Hero、落地页 Landing Page、功能 Features、页脚 Footer、行动号召 CTA、仪表盘 Dashboard、社媒素材 Social Media、关于 About、轮播 Carousel、定价 Pricing、登录/注册 Login & Signup、FAQ、用户评价 Testimonials、表单 Form、404 页面、数据展示 Stats、博客 Blog、3D 网站、移动应用 App 等 |
| 主题领域 | 按原站分类归并成的 17 个领域：创意与设计、SaaS 与企业服务、电商与零售、AI 与科技、餐饮与食品、健康与医疗、时尚与美妆、旅游与酒店、娱乐与媒体、金融与金融科技、房产与建筑、生活与社区、汽车与交通、游戏与 Web3、体育与户外、教育与学习、通用 / 跨行业 |
| 标签 | 风格/形式标签，多个用 "; " 分隔（如 3D、暗色主题、玻璃拟态、视频背景、视差、滚动驱动、交互式、动效、仪表盘布局等） |
| 技术栈 | 从提示词正文中识别的技术（React、Tailwind CSS、TypeScript、GSAP、Three.js 等，无正文时为空） |
| 原站分类 | 站点原始 category 字段（未清洗，便于核对） |
| 描述 | 中文简介（旧条目保留原描述，新条目部分为自动生成占位） |
| 提示词内容 | 完整提示词正文（暂无正文的为空） |
| 字符数 | 提示词正文字符数 |
| 发布日期 | 站点记录的创建日期 YYYY-MM-DD |
| 站点链接 | 该提示词在 motionsites.ai 的页面 |
| 预览图 / 视频预览 | 站点提供的预览素材链接 |
| React源码 | 有 / 无 |
| GitHub链接 | 站点标注的 GitHub 链接（无则为空） |

### 数据状态（更新于 2026-12-31）

- 共 1002 条：免费 446 条，付费 556 条；Website 961 条，App 41 条
- 已有正文 659 条：保留旧数据 286 条 + 新抓 373 条
- 免费提示词 446 条正文已全部补齐（含旧数据已有的 73 条）；待补正文 0 条
- 暂无正文 343 条：新增的付费条目（站点接口返回 `paid_only`）

### 接口与采集限制（每日限 100 条）

- 站点用于获取提示词正文的 `get-prompt` 接口对匿名请求限制为 **每日 100 条**（`daily_state` 中限制字段为 `limit: 100`）
- 当日额度用完后继续请求会返回 `daily_limit_reached`，`daily_state` 类似 `{"limit": 100, "used": 100, "remaining": 0}`，需要等额度重置后才能继续获取正文
- 请求过快还会返回 `too_fast`，抓取时需要控制请求间隔
- 付费条目的正文返回 `paid_only`，匿名接口无法获取
- 当前 446 条免费提示词的正文已经全部补齐，暂时不需要再消耗每日额度；如果后续站点新增免费条目，匿名方式每天最多补抓 100 条正文

### 封面图缺失情况

部分卡片在画廊里显示为渐变背景 + 首字母占位，不是页面加载失败，而是原始数据没有可用的静态封面图。1002 条中有预览图字段的 692 条，其中 689 条链接正常、3 条图床链接已失效（返回 401）；另有 310 条「预览图」字段为空，但其中 156 条的「视频预览」实际是 webp/gif/png，页面会拿来当封面图显示。最终没有静态封面、显示占位图的约 157 条：

| 情况 | 数量 | 页面表现 |
| --- | ---: | --- |
| 有「预览图」字段，但 cloudinary 图床返回 401 | 3 | 显示占位图 |
| 「预览图」为空，只有 mp4 视频 | 38 | 显示占位图，鼠标悬停播放视频 |
| 「预览图」为空，只有 m3u8 流 | 4 | 显示占位图 |
| 「预览图」和「视频预览」都为空 | 112 | 只有占位图 |

- 3 条 401 失效条目：`modern-hr-dashboard`、`saas-value`、`ai-image-generator-ui`
- 这 154 条无静态封面的条目中：免费 50 条、付费 104 条、App 24 条
- 38 条只有 mp4 的条目理论上可以抽视频首帧作封面；m3u8 和纯文字条目源站没有提供任何静态图

### 使用方式

- CSV：用 Excel / WPS / 任意表格软件打开，可按「权限 / 平台 / 页面类型 / 主题领域 / 标签」筛选
- 画廊网页：直接双击 `motionsites_prompts_gallery.html` 即可打开（数据已压缩内嵌在 HTML 里，不需要本地 HTTP 服务，也不需要把 CSV 放在旁边）；支持关键词搜索（标题/描述/标签/技术栈/正文）、主题领域/页面类型/标签/技术栈/平台/权限筛选、排序、预览图与视频悬停预览、分批加载和详情弹窗
- 更新数据后：在仓库目录运行 `python3 build_gallery.py`，即可把最新的 `motionsites_all_prompts.csv` 重新压缩内嵌进 HTML（不运行的话，直接双击打开看到的仍是上一次内嵌的数据）

---

## English

### Contents

- `motionsites_all_prompts.csv` - All 1,002 prompts (single source of truth, UTF-8 with BOM, can be opened directly in Excel or any spreadsheet app)
- `motionsites_prompts_gallery.html` - Card gallery webpage (standalone single file with all prompt data embedded; open it directly by double-clicking, no local server required; when served over HTTP with a CSV in the same directory, it prefers the CSV)
- `build_gallery.py` - Build script that compresses and embeds the CSV into the gallery HTML (Python standard library only)
- `crawl_motionsites.py` - Original crawling script
- `prompt-luxury-analysis/` - Prompt analysis report page

### CSV fields

| Column | Description |
| --- | --- |
| 序号 (Seq) | Row number |
| ID | Unique prompt ID (site page: https://motionsites.ai/design/ID) |
| 标题 (Title) | Prompt title (current display name on the site) |
| 权限 (Access) | Free / Paid |
| 平台 (Platform) | Website / App |
| 页面类型 (Page type) | Normalized from the original site `type` field: Hero, Landing Page, Features, Footer, CTA, Dashboard, Social Media, About, Carousel, Pricing, Login & Signup, FAQ, Testimonials, Form, 404, Stats, Blog, 3D Website, Mobile App, etc. |
| 主题领域 (Domain) | 17 categories consolidated from the original site categories: Creative & Design, SaaS & Enterprise, E-commerce & Retail, AI & Tech, Food & Dining, Health & Medical, Fashion & Beauty, Travel & Hospitality, Entertainment & Media, Finance & Fintech, Real Estate & Architecture, Lifestyle & Community, Automotive & Transport, Games & Web3, Sports & Outdoors, Education & Learning, General / Cross-industry |
| 标签 (Tags) | Style/format tags, separated by `"; "` (e.g. 3D, dark theme, glassmorphism, video background, parallax, scroll-driven, interactive, motion, dashboard layout) |
| 技术栈 (Tech stack) | Technologies identified from the prompt text (React, Tailwind CSS, TypeScript, GSAP, Three.js, etc.; empty when there is no prompt text) |
| 原站分类 (Raw category) | Original `category` field from the site (kept unmodified for verification) |
| 描述 (Description) | Chinese description (legacy entries keep the original description; some new entries have auto-generated placeholders) |
| 提示词内容 (Prompt text) | Full prompt text (empty when unavailable) |
| 字符数 (Character count) | Length of the prompt text in characters |
| 发布日期 (Published date) | Creation date recorded by the site, YYYY-MM-DD |
| 站点链接 (Page URL) | The prompt page on motionsites.ai |
| 预览图 / 视频预览 (Preview image / video) | Preview media URLs provided by the site |
| React源码 (React source) | Yes / No |
| GitHub链接 (GitHub URL) | GitHub link listed on the site (empty if none) |

### Data status (updated 2026-12-31)

- 1,002 prompts in total: 446 free, 556 paid; 961 Website, 41 App
- 659 prompts include prompt text: 286 retained from old data + 373 newly fetched
- All 446 free prompts now include full text (including 73 already present in the old data); 0 free prompts still missing text
- 343 prompts have no text yet: newer paid entries (the site API returns `paid_only`)

### API & collection limits (100 prompts per day)

- The site's `get-prompt` endpoint limits anonymous requests to **100 prompts per day** (`daily_state` has `limit: 100`)
- Once the daily quota is used up, further requests return `daily_limit_reached` with `daily_state` such as `{"limit": 100, "used": 100, "remaining": 0}`; fetching can resume only after the quota resets
- Requests that are too fast return `too_fast`, so crawling needs pacing
- Paid entries return `paid_only`; their prompt text is not accessible anonymously
- All 446 free prompts already have full text, so no daily quota is needed for now; if new free entries are added later, anonymous fetching can retrieve at most 100 per day

### Missing cover images

Some cards in the gallery show a gradient background with the first letter as a placeholder. This is not a loading failure: the source data simply has no usable static cover image. Of the 1,002 entries, 692 have a preview image field: 689 URLs work and 3 image-host URLs have expired (returning 401). Another 310 have an empty preview image field, but 156 of them use a webp/gif/png file in the video preview field, which the page displays as the cover. About 157 entries end up with no static cover and show the placeholder:

| Case | Count | Display |
| --- | ---: | --- |
| Has preview image field, but the Cloudinary URL returns 401 | 3 | Placeholder |
| Preview image empty, video preview is mp4 only | 38 | Placeholder; video plays on hover |
| Preview image empty, video preview is an m3u8 stream only | 4 | Placeholder |
| Both preview image and video preview are empty | 112 | Placeholder only |

- The 3 expired 401 entries: `modern-hr-dashboard`, `saas-value`, `ai-image-generator-ui`
- Among the 154 entries with no static cover: 50 free, 104 paid, 24 App
- The 38 mp4-only entries could theoretically use the first video frame as a cover; m3u8 and text-only entries have no static image from the source

### Usage

- CSV: Open in Excel / WPS / any spreadsheet app; filter by Access / Platform / Page type / Domain / Tags
- Gallery: Double-click `motionsites_prompts_gallery.html` to open it (data is compressed and embedded in the HTML; no local HTTP server or nearby CSV required). It supports keyword search (title, description, tags, tech stack, prompt text), filtering by domain / page type / tag / tech stack / platform / access, sorting, preview images and hover-to-play videos, batch loading, and a detail modal
- After updating data: run `python3 build_gallery.py` in the repository directory to compress and embed the latest `motionsites_all_prompts.csv` into the HTML. Without running it, double-clicking the HTML will still show the previously embedded data
