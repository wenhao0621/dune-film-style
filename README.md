# dune-film-style
将《沙丘》的电影美学迁移到原创题材，支持壁纸、海报、产品包装、连续纹样、影视分镜与短片制片的跨媒介 Agent Skill。
# 沙丘电影美术 · Dune Film Style

[English](README.en.md) · [离线创作手册](docs/handbook.html) · [分镜示例](examples/fog-harbor.md) · [安装目录](skills/dune-film-style/) · [MIT](LICENSE)

**用同一个视觉线索，串起一张锁屏、一件包装和一段短片。** 这套中文 Agent Skill 从《沙丘》电影的光线、尺度、材质和声音出发，帮助你为自己的题材做美术设计。

| 倒悬金字塔                                             | 赤暮巨环                                         | 裂隙神殿                                             | 暮蓝长殿                                          |
|:-------------------------------------------------:|:--------------------------------------------:|:------------------------------------------------:|:---------------------------------------------:|
| ![倒悬金字塔](examples/wallpapers/01-votive-point.png) | ![赤暮巨环](examples/wallpapers/02-red-ring.png) | ![裂隙神殿](examples/wallpapers/03-split-temple.png) | ![暮蓝长殿](examples/wallpapers/04-blue-hall.png) |

悬空建筑系列 · 4 张 AI 生成锁屏 · 每张 1440 × 3120 px · [查看生成与扩图提示词](examples/wallpapers/prompts.txt)

## 先试一个没有沙漠的题材

> 用 $dune-film-style 设计一座只在退潮时开门的港口。给我一张适合白色时钟的手机锁屏、一款单墨纸盒和 15 秒无对白分镜。三者共享一个机械细节。让观众到开门时才知道那面墙有多大。

在示例《雾港放行》里，工人把三槽铜闩推到右端，一整面墙才开始升起。锁屏定格在门下刚露出一线海光的瞬间。纸盒把这条光放在开合处，侧边压出三道凹槽。短片则靠一辆检修车和一架爬梯交代尺度，卡响先于闸门运动。

[看五镜拍摄表](examples/fog-harbor.md) · [取用 CSV](skills/dune-film-style/assets/fog-harbor.csv) · [查看道具三视图提示词和试剪方法](skills/dune-film-style/references/production.md)

**换一个题材。** [深海种子库](examples/seed-vault.md) 用一枚旋扣连接白字时钟锁屏、抽屉纸盒和 10 秒无对白短片。[25 fps 的分镜 CSV](examples/seed-vault.csv) 记录了锁柄从 12 点转到 3 点的过程。

## 两种用法

**直接打开手册。** 下载仓库后，用浏览器打开 [docs/handbook.html](docs/handbook.html)。在「创作台」选一个场景，输入主题，复制提示词或下载色样与 SVG。在「分镜制片」调整示例的五个镜长，导出 24 fps 的 CSV。手册可以离线运行，输入留在浏览器中。GitHub 文件页展示 HTML 源码，交互功能请在本地使用。

**安装为 Skill。** 将 [skills/dune-film-style](skills/dune-film-style/) 整个目录复制到对应位置，确保下一级就是 `SKILL.md`。若已下载独立技能包，解压后复制同名目录即可。

| 客户端                                                   | 个人安装目录                              | 调用                 |
| ----------------------------------------------------- | ----------------------------------- | ------------------ |
| [Codex](https://developers.openai.com/codex/skills/)  | `~/.agents/skills/dune-film-style/` | `$dune-film-style` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/dune-film-style/` | `/dune-film-style` |

Windows 中 `~` 代表当前用户的主目录。新开会话后可以直接说明主题、用途和尺寸。技能可输出美术方案、提示词与分镜。生成图片、音频或影片需要客户端有相应工具。

## 素材与方法

| 你在做什么      | 可以直接取用                                                                                                                      |
| ---------- | --------------------------------------------------------------------------------------------------------------------------- |
| 定光色和材质     | [16 组场景](skills/dune-film-style/references/atlas.md)，每组 5 个参考色值。[CSV 色样](skills/dune-film-style/assets/palettes.csv) 保留取样位置 |
| 设计建筑、道具或服装 | [美术与镜头](skills/dune-film-style/references/grammar.md) 从气候和用途推导轮廓、开口和磨损                                                      |
| 做锁屏、海报、包装  | [平面指南](skills/dune-film-style/references/surfaces.md) 涵盖安全区、跨尺寸构图、打样与接缝                                                     |
| 编排动作和声音    | [运动与声音](skills/dune-film-style/references/motion.md) 讲解循环、机位、停顿和混音复核                                                        |
| 换一个题材      | [系列案例](skills/dune-film-style/references/examples.md) 包括潮汐档案馆、香器与雪地场景                                                       |

| [风切沙脊](skills/dune-film-style/assets/tiles/wind-crest.svg)  | [岩拱集水](skills/dune-film-style/assets/tiles/stone-vault.svg)  | [折阶光缝](skills/dune-film-style/assets/tiles/folded-slit.svg)  |
|:-----------------------------------------------------------:|:------------------------------------------------------------:|:------------------------------------------------------------:|
| ![风切沙脊](skills/dune-film-style/assets/tiles/wind-crest.svg) | ![岩拱集水](skills/dune-film-style/assets/tiles/stone-vault.svg) | ![折阶光缝](skills/dune-film-style/assets/tiles/folded-slit.svg) |

三个可编辑的 SVG 单元均为 60 × 60 mm。可替换底色和墨色，再按实际材料打样。

## 可选的制片检查

在仓库根目录运行以下命令。脚本需要 Python 3.9 或更高版本。根据本机环境可将 `python` 换为 `python3` 或 `py`。

```sh
cd skills/dune-film-style
python scripts/production_check.py assets/fog-harbor.csv --fps 24 --seconds 15 --markdown harbor.md
```

示例会校验 5 镜共 360 帧，并新建 Markdown 分镜单。它检查单轨硬切的帧号、缺口、重叠和一个主要道具的状态衔接。已有同名文件时不会覆盖。更改镜长后，请同步修改 `--seconds`。

若要检查自己的视频，另需安装 [FFmpeg](https://ffmpeg.org/)。在上面的技能目录运行 `python scripts/review_video.py "你的样片.mp4"`。脚本只读检测持续暗边、黑场、首条音轨综合响度和真峰值。结果需结合构图和实际听感判断。[适用条件与检测方法](skills/dune-film-style/references/production.md)

## 来源与许可

制片流程参考了 [Miller 的《沙海纪元》N°16](https://miliagent.com/library/) 和 [SkillDB 的维伦纽瓦分镜方法](https://skilldb.dev/skills/storyboard-styles/storyboard-villeneuve-scale)。本项目独立编写示例、分镜表和脚本。详见 [设计依据与资料来源](skills/dune-film-style/references/sources.md)。

这是非官方项目。项目有权授权的内容采用 [MIT 许可](LICENSE)。电影、商标、第三方文章及外部技能的权利归各自权利人。仓库未收录电影剧照、原声或第三方技能包。色样是研究参考值。
