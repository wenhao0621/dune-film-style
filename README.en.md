# Dune Film Style

[中文](README.md) · [Offline handbook](docs/handbook.html) · [Shot list](examples/fog-harbor.md) · [MIT](LICENSE)

A Chinese-language Agent Skill for translating the lighting, scale, materials and sound of the *Dune* films into original subjects. Use it for wallpapers, posters, packaging, repeat patterns and storyboards. You can ask your agent to reply in English.

| The Votive Point | Red Ring | Split Temple | Blue Hall |
|:---:|:---:|:---:|:---:|
| ![The Votive Point](examples/wallpapers/01-votive-point.png) | ![Red Ring](examples/wallpapers/02-red-ring.png) | ![Split Temple](examples/wallpapers/03-split-temple.png) | ![Blue Hall](examples/wallpapers/04-blue-hall.png) |

Four AI-generated lock screens, 1440 × 3120 each. [Read the English generation prompts](examples/wallpapers/prompts.txt).

## Try a brief

> $dune-film-style Design a harbor that opens only at low tide. Make a lock screen with space for a white clock, a one-ink carton and a 15-second storyboard without dialogue. Link all three through one mechanical detail. Keep the true size of the gate hidden until it opens. Reply in English.

In [Fog Harbor](skills/dune-film-style/references/production.md), a worker pushes a brass latch. An entire wall rises. A sliver of sea light under the gate becomes the seam of the box. The three grooves on the latch become a tactile mark along its edge.

[Deep Sea Seed Vault](examples/seed-vault.md) follows a quarter-turn latch across a lock screen, a drawer box and a 10-second sequence without dialogue. [Download its 25 fps shot list](examples/seed-vault.csv).

## Get started

Copy the entire [dune-film-style folder](skills/dune-film-style/) into `~/.agents/skills/` for [Codex](https://developers.openai.com/codex/skills/) or `~/.claude/skills/` for [Claude Code](https://code.claude.com/docs/en/skills). Start a new session and invoke `$dune-film-style` or `/dune-film-style` respectively. Media generation depends on the tools available to your agent.

You can also download and open [the handbook](docs/handbook.html) locally in a browser. The Chinese interface works offline. Explore [16 five-color palettes](skills/dune-film-style/assets/palettes.csv) and [three editable SVG repeats](skills/dune-film-style/assets/tiles/). In **分镜制片**, adjust the five shot lengths and export a 24 fps CSV.

## Optional checks

With Python 3.9+ installed, run from the repository root.

```sh
cd skills/dune-film-style
python scripts/production_check.py assets/fog-harbor.csv --fps 24 --seconds 15 --markdown harbor.md
```

The example covers five shots and 360 frames. The checker expects an integer frame rate, hard cuts on a single track and one tracked prop. It checks for gaps, overlaps and inconsistent prop states. It will only write a new Markdown file.

For a local video, install [FFmpeg](https://ffmpeg.org/) and run `python scripts/review_video.py "your-clip.mp4"` from the same skill directory. The read-only report flags possible borders and black intervals, and measures integrated loudness and true peak on the first audio track. Review dark scenes and silence in context.

## Credits and license

The production workflow draws on [Miller's Epoch of Dust](https://miliagent.com/library/) and [SkillDB's Villeneuve storyboarding guide](https://skilldb.dev/skills/storyboard-styles/storyboard-villeneuve-scale). The scripts and example are independently written. See [sources and sampling notes](skills/dune-film-style/references/sources.md).

This unofficial project uses the [MIT license](LICENSE) for material the contributors can license. Film assets, trademarks and third-party works remain with their respective owners. The samples are creative references. The repository excludes film stills, soundtrack recordings and third-party skill packages.
