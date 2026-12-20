import re
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import stage
from engine import State, parse, solve


def example(game):
    return (stage.KIT / "examples" / (game+".txt")).read_text()


class Maps(unittest.TestCase):
    def test_both_templates_and_svg(self):
        for name, length in [("crate", 7), ("rift", 6)]:
            text = example(name)
            files, _, route = stage.generate(text)
            self.assertEqual(len(route), length)
            self.assertEqual(files, stage.generate(text)[0])
            for filename, data in files.items():
                if filename.endswith(".svg"):
                    svg = ElementTree.fromstring(data)
                    ids = {node.get("id") for node in svg.iter()}
                    for use in svg.findall(".//{*}use"):
                        self.assertIn(use.get("{http://www.w3.org/1999/xlink}href")[1:], ids)
            page, anchor = "README.md", "step-0"
            for action in route:
                block = files[page].split(f'name="{anchor}"')[1].split("<hr>")[0]
                dest = re.search(f'href="([^"]+)" title="{action}"', block)[1]
                target, _, anchor = dest.partition("#")
                page = target or page
            self.assertEqual(page, "win.md")

    def test_bridge_and_laser(self):
        text = (stage.KIT/"README.md").read_text().split("```text\n")[1].split("```")[0]
        game = parse(text)
        graph, route = solve(game)
        self.assertEqual(len(route), 17)
        self.assertEqual(len(graph), 79)
        self.assertEqual(game.beams(game.start.boxes), {(4, 3), (4, 4)})
        self.assertFalse(game.beams({(4, 3)}))
        results = set()
        for state, moves in graph.items():
            self.assertNotIn(state.mouse, game.beams(state.boxes))
            for dest in moves.values():
                if not isinstance(dest, State):
                    results.add(dest)
                if dest == "win":
                    self.assertEqual(state.filled, game.water)
                    self.assertIn((4, 3), state.boxes)
        self.assertEqual(results, {"stuck", "laser", "win", "water"})

    def test_shift_is_reversible(self):
        graph, route = solve(parse(example("rift")))
        self.assertIn("Shift", route)
        for state, moves in graph.items():
            other = moves["Shift"]
            self.assertEqual(state.mouse, other.mouse)
            self.assertEqual(graph[other]["Shift"], state)

    def test_rejects_invalid_maps(self):
        for text in ["", "crate", "crate\n###\n#M#\n###",
                     example("crate").replace("G", "M"),
                     example("crate").replace("B", "!"),
                     example("rift").replace("o-o", "|-o"),
                     example("rift").replace("---", "..."),
                     "crate\n#####\n#M#G#\n#####",
                     "rift\nM.G\n---\nM.G"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                solve(parse(text))

    def test_slug(self):
        for slug in ["../escape", "Bad", "a--b", "bad!", "a"*41]:
            with self.assertRaises(ValueError):
                stage.validate(slug)

    def test_generated_file_protection(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            files = {"README.md": stage.HEADER + "v1"}
            stage.sync(folder, files, False)
            stage.sync(folder, files, True)
            (folder/"README.md").write_text("my notes")
            for check in (True, False):
                with self.assertRaises(ValueError):
                    stage.sync(folder, files, check)
