# Add a playable stage

[日本語](CONTRIBUTING.ja.md) · [Map reference](kit/README.md) · [Play examples](community/README.md)

Fork the repository, clone your fork and open the repository root. You need Git and Python 3.10 or newer. Replace `river-bend` with your own name throughout. On systems where Python is called `python3`, use that command.

## 1. Start with a working map

```sh
git switch -c stage/river-bend
python kit/stage.py new crate river-bend
```

For Time Rift use `python kit/stage.py new rift river-bend` instead. The command creates `community/river-bend/stage.txt`. Pick a unique slug of 1–40 lowercase ASCII letters, digits and single hyphens, beginning with a letter.

## 2. Draw the stage

Edit the text file. Here is a complete Crate Crossing map.

```text
crate
#########
#M.######
#.B.~..G#
#..######
#########
```

Move the mouse `M` behind the crate `B`, push it into water `~`, then cross to the cheese `G`. See the [tile and bridge guide](kit/README.md) for both games. Design a new layout before submitting.

## 3. Build and play

```sh
python kit/stage.py build
python kit/stage.py check
python -m unittest discover -s kit/tests -v
```

The builder prints a shortest solution. Check the rendered `community/river-bend/README.md` in your editor or on your fork. Test the solution, an incorrect move, Reset and Play again. Check both timelines for Time Rift. Repeat all three commands after changing the map.

## 4. Send a pull request

```sh
git add community/river-bend community/README.md
git diff --cached --stat
git commit -m "Add River Bend"
git push -u origin stage/river-bend
```

Open a PR from your fork to the upstream repository’s `main` branch. Include the stage folder and catalog. Link the playable preview on your fork. A maintainer may need to start checks for first-time contributors. If the catalog conflicts, keep both source folders, rerun the build and stage the refreshed catalog. If you deliberately remove a level, remove its folder, then rebuild.

For a new mechanic, start with an issue describing the rule and a small map. Update the engine, art, docs and tests together. Keep each PR focused. Share only work you have permission to license under the [MIT License](LICENSE). Contributions are submitted under MIT.
