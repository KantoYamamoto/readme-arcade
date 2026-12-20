# Stage kit

[Contributor walkthrough](../CONTRIBUTING.md) · [日本語](../CONTRIBUTING.ja.md)

Choose one template in [examples](examples). Maps are UTF-8 plain text. Use a single game name on line 1. All coordinates below count from the top left. A stage has a single mouse and a single cheese.

## Crate Crossing

```text
crate
############
############
####L#######
#.B..#...~G#
#......B####
#M.###..####
############
```

| Tile | Rule |
| --- | --- |
| `#` | Wall. Enclose the whole board. |
| `.` | Walkable floor |
| `M` | Mouse start |
| `G` | Cheese, the only goal |
| `B` | Crate. Push one at a time into the next open tile. |
| `~` | Water. A crate fills one tile to form a permanent bridge. |
| `L` | Fixed downward laser. A wall, another source or a crate stops the beam. |

The upper limits are 14 columns, 10 rows and three crates. Use at least three columns and rows. Crates move before the laser check. Walking into a beam or water ends the run. A push that leaves no possible route gives a retry screen. Use narrow passages to control the number of states. The example above models the official third stage.

## Time Rift

```text
rift
o-o.o-G
....|..
M-o.o-o
---
o.o-o.G
..|....
M.o.o-o
```

The first map is night and the second is day. Keep both grids the same size with an odd number of rows and columns. Use up to 8 × 6 islands. Place an island (`o`, `M` or `G`) at every odd row and odd column counting from 1. Use `-` for horizontal bridges, `|` for vertical bridges and `.` or a space for every gap. Keep `M` and `G` in the same positions on both maps. SHIFT preserves the current island. Try removing any route that can win without shifting.

The community edition uses `README.md` for night and `day.md` for day so a PR works on any fork. Official levels use pinned Git revisions. You do not need to change commits or publish branches to build a community stage.

## Reusable parts

| Location | Purpose |
| --- | --- |
| [engine.py](engine.py) | Parse maps, apply moves, find a shortest route and remove dead ends |
| [art.py](art.py) | Mouse, cheese, islands, tiles, laser and bridge sprites. Generates standalone SVG with optional CSS animation. |
| [stage.py](stage.py) | CLI, D-pad, timeline links, results, catalog and integrity checks |
| [../ui](../ui) | Shared button and result images |
| [../art](../art) | Existing tutorial GIFs |
| [tests](tests) | Gameplay and build regressions |

Use `python kit/stage.py build` from the root. Commit the generated files so the game works directly on GitHub. Files beginning with the generated marker belong to the builder. Each slug gets its own folder. The generator refuses to replace unmarked files.

The solver stops before 4,096 discovered states and limits a level to 100 playable boards to keep Markdown small. Reduce open space or the number of crates if this limit is reached. The printed route counts moves and shifts, excluding blocked inputs. Result pages are terminal. GitHub may show a static SVG when motion is disabled. Every rule is visible in that frame.
