# MotionSites Prompt Gallery

一个用于浏览和复制 MotionSites AI 设计提示词的网页工具。

## 内容

- `motionsites_all_prompts.csv` - 全部 1002 条提示词（单一数据源，UTF-8 带 BOM，可直接用 Excel / 表格软件打开）
- `motionsites_prompts_gallery.html` - 卡片画廊网页（独立单文件，已内嵌全部提示词数据，直接双击即可打开，不依赖本地服务器；通过 HTTP 打开且同目录有 CSV 时优先读取 CSV）
- `build_gallery.py` - 把 CSV 压缩内嵌进画廊 HTML 的构建脚本（只依赖 Python 标准库）
- `crawl_motionsites.py` - 原始抓取脚本
- `prompt-luxury-analysis/` - 提示词分析报告页面

## CSV 字段说明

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

## 数据状态（更新于 2026-12-31）

- 共 1002 条：免费 446 条，付费 556 条；Website 961 条，App 41 条
- 已有正文 659 条：保留旧数据 286 条 + 新抓 373 条
- 免费提示词 446 条正文已全部补齐（含旧数据已有的 73 条）；待补正文 0 条
- 暂无正文 343 条：新增的付费条目（站点接口返回 `paid_only`）

## 使用方式

- CSV：用 Excel / WPS / 任意表格软件打开，可按「权限 / 平台 / 页面类型 / 主题领域 / 标签」筛选
- 画廊网页：直接双击 `motionsites_prompts_gallery.html` 即可打开（数据已压缩内嵌在 HTML 里，不需要本地 HTTP 服务，也不需要把 CSV 放在旁边）；支持关键词搜索（标题/描述/标签/技术栈/正文）、主题领域/页面类型/标签/技术栈/平台/权限筛选、排序、预览图与视频悬停预览、分批加载和详情弹窗
- 更新数据后：在仓库目录运行 `python3 build_gallery.py`，即可把最新的 `motionsites_all_prompts.csv` 重新压缩内嵌进 HTML（不运行的话，直接双击打开看到的仍是上一次内嵌的数据）
