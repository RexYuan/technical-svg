"""Check the relationships in the reference gallery against their text equivalents."""
import math
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "technical-svg"
REFS = SKILL / "references"


def rows(guide, columns):
    for line in (REFS / guide).read_text(encoding="utf-8").splitlines():
        if re.match(r"^\| \d+ \|", line):
            cells = [cell.strip(" `") for cell in line.strip("|").split("|")]
            if len(cells) == columns:
                yield tuple(cells)


class ReferenceTests(unittest.TestCase):
    def test_local_links(self):
        for path in [*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md"), *SKILL.rglob("*.md")]:
            text = path.read_text(encoding="utf-8")
            links = re.findall(r"\]\(([^)]+)\)", text)
            links.extend(re.findall(r'<(?:img|a)\b[^>]*\b(?:src|href)="([^"]+)"', text))
            for link in links:
                if "://" in link:
                    continue
                name, _, anchor = link.partition("#")
                target = path.parent / name if name else path
                self.assertTrue(target.is_file(), (path, link))
                if anchor:
                    headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                    slugs = [re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
                             for title in headings]
                    self.assertIn(anchor, slugs, (path, link))

    def test_gallery(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("GALLERY.md", re.findall(r"\]\(([^)]+)\)", readme))
        index = (ROOT / "GALLERY.md").read_text(encoding="utf-8")
        pages = re.findall(r"\]\((docs/gallery/[^)]+\.md)\)", index)
        self.assertCountEqual([ROOT / page for page in pages], (ROOT / "docs/gallery").glob("*.md"))
        sources = list((REFS / "examples").glob("*.svg"))
        self.assertIn(f"{len(sources)} illustrations", index)
        self.assertIn(f"{len(sources)} illustrated examples", (ROOT / "plugin.json").read_text())
        linked, shown = [], []
        for page in ["GALLERY.md", *pages]:
            path = ROOT / page
            text = path.read_text(encoding="utf-8")
            for image in re.findall(r'<img\b[^>]*>', text):
                self.assertRegex(image, r'\balt="[^"]+"')
            if page == "GALLERY.md":
                # Section thumbnails repeat one example from each linked page.
                text = text.split("## General-purpose examples")[0]
            else:
                count = text.count("<img ")
                self.assertIn(f"Browse all {count} illustrations →]({page})", index)
            linked.extend((path.parent / s).resolve() for s in re.findall(r"\]\(([^)]+\.svg)\)", text))
            shown.extend((path.parent / s).resolve() for s in re.findall(r'<img\b[^>]*src="([^"]+)"', text))
        self.assertCountEqual(linked, sources)
        self.assertCountEqual(shown, [ROOT / "docs/download-preview.png" if p.name == "download.svg"
                                      else p for p in sources])

    def test_scenario_coverage(self):
        plan = (ROOT / "docs/gallery-plan.md").read_text(encoding="utf-8")
        baseline, accepted = plan.split("## Accepted work")
        starting = {name: (int(count), int(minimum)) for name, count, minimum in
                    re.findall(r"^\| ([^|]+) \| (\d+) \| (\d+) \|", baseline, re.M)}
        disciplines = re.findall(r"^\| ([^|]+) \| (.+?) \| (\d+) \| (\d+) \| (\d+) \|$",
                                 accepted.split("### Reusable")[0], re.M)
        self.assertCountEqual([row[0] for row in disciplines], starting)
        seen = set()
        total = 0
        for name, picks, count, minimum, gap in disciplines:
            initial, target = starting[name]
            groups = picks.split(", ") if picks != "—" else []
            for group in groups:
                # Letters distinguish views. Standalone examples use their file stems.
                keys = {re.sub(r"^(\d+)[A-Z]$", r"\1", view) for view in group.split(" + ")}
                self.assertEqual(len(keys), 1, group)
                self.assertTrue(seen.isdisjoint(keys), group)
                seen.update(keys)
            covered = initial + len(groups)
            self.assertEqual((int(count), int(minimum), int(gap)),
                             (covered, target, max(0, target - covered)), name)
            total += covered
        self.assertIn(f"across {total} scenarios", (ROOT / "GALLERY.md").read_text())

    def test_coupe_mounts(self):
        root = ET.parse(REFS / "examples/coupe-plan.svg")

        def mounts(layer_id):
            layer = root.find(f"{{*}}g[@id='{layer_id}']")
            # Undo only the vertical separation. A horizontal shift breaks the fit.
            x_offset, _ = map(float, re.findall(r"-?[\d.]+", layer.get("transform")))
            points = []
            for sign in (-1, 1):
                side = layer.find(f"{{*}}g[@transform='scale(1 {sign})']")
                # The battery modules also have smaller terminal dots.
                holes = side.findall("{*}circle[@r='3']")
                self.assertEqual(len(holes), 2)
                points.extend((x_offset + float(h.get("cx")), sign * float(h.get("cy")))
                              for h in holes)
            self.assertEqual(len(set(points)), 4)
            return points

        self.assertCountEqual(mounts("frame-plan"), mounts("battery-plan"))

    def test_scissor_travel(self):
        root = ET.parse(REFS / "examples/scissor-travel.svg")
        for name, span, rise in (("low", 150, 80), ("high", 80, 150)):
            pose = root.find(f"{{*}}g[@id='{name}']")
            pins = [(float(c.get("cx")), float(c.get("cy")))
                    for c in pose.findall("{*}circle[@r='3']")]
            pivot = pose.find("{*}circle[@r='7']")
            x, y = float(pivot.get("cx")), float(pivot.get("cy"))
            self.assertCountEqual(pins, [(x + dx, y + dy) for dx in (-span / 2, span / 2)
                                         for dy in (-rise / 2, rise / 2)])
            self.assertTrue(all(math.dist(pin, (x, y)) == 85 for pin in pins))
            self.assertEqual([int(t.text) for t in pose.findall("{*}text")], [span, rise])

    def test_stern_enlargement(self):
        root = ET.parse(REFS / "examples/stern-detail.svg")
        ship = root.find("{*}g[@id='coaster']")
        frame = ship.find("{*}rect[@fill='none']")
        detail = root.find("{*}g[@id='stern-detail']/{*}g")
        self.assertIn("scale(6)", detail.get("transform"))
        crop = detail.find("{*}g")
        self.assertEqual(crop.get("transform"), f"translate(-{frame.get('x')} -{frame.get('y')})")
        # The enlarged hull, rudder, blades and hub retain their original outlines.
        outlines = {p.get("d") for p in ship.findall("{*}path")}
        enlarged = [p.get("d") for p in crop.findall("{*}path[@fill!='none']")]
        self.assertGreaterEqual(len(enlarged), 6)
        self.assertTrue(outlines.issuperset(enlarged))

    def test_radial_engine(self):
        engine = ET.parse(REFS / "examples/radial-engine.svg").find("{*}g[@id='engine']")
        bank = engine.findall("{*}g")
        self.assertEqual(len(bank), 7)
        for i, barrel in enumerate(bank):
            angle = float(barrel.get("transform").removeprefix("rotate(").removesuffix(")"))
            self.assertAlmostEqual(angle, i * 360 / 7, places=4)

    def test_bascule_bridge(self):
        root = ET.parse(REFS / "examples/bascule-bridge.svg")
        pier, closed, motion, raised = [root.find(f".//{{*}}g[@id='{name}']") for name in
                                       ("trunnion-pier", "closed-position", "rotation", "raised-position")]
        for group in (closed, motion, raised):
            self.assertEqual(group.get("transform"), pier.get("transform"))
        self.assertEqual(raised.find("{*}g").get("transform"), "rotate(-60)")
        self.assertEqual(motion.find("{*}text").text, "60°")
        # Both ends of every arrow must lie on a circle centered at the trunnion.
        arcs = motion.findall("{*}path[@marker-end]")
        self.assertEqual(len(arcs), 3)
        for arc in arcs:
            x, y, rx, ry, _, _, sweep, u, v = map(float, re.findall(r"-?[\d.]+", arc.get("d")))
            self.assertEqual(rx, ry)
            self.assertEqual(sweep, 0)
            self.assertAlmostEqual(math.hypot(x, y), rx, delta=.01)
            self.assertAlmostEqual(math.hypot(u, v), rx, delta=.01)

    def test_tree_rotation(self):
        tree = ET.parse(REFS / "examples/tree-rotation.svg").find("{*}g[@id='fixed-key-columns']")
        keys = [t for t in tree.findall("{*}text") if t.text.isdigit()]
        self.assertEqual([int(t.text) for t in keys], [10, 20, 25, 30, 40] * 2)
        columns = [float(t.get("x")) for t in keys]
        self.assertEqual(columns[:5], sorted(set(columns)))
        self.assertEqual(columns[:5], columns[5:])

        # Read parent and child from the circles touched by each straight arrow.
        circles = tree.findall("{*}circle")
        centers = [(float(c.get("cx")), float(c.get("cy"))) for c in circles]
        self.assertEqual([x for x, _ in centers], columns)

        def endpoint(point):
            i = min(range(len(centers)), key=lambda j: math.dist(point, centers[j]))
            self.assertAlmostEqual(math.dist(point, centers[i]), float(circles[i].get("r")), delta=.1)
            return i // 5, int(keys[i].text)

        edges = []
        for path in tree.findall("{*}path[@marker-end]"):
            if "L" in path.get("d"):
                tail, tip = path.get("d")[1:].split("L")
                edges.append(tuple(endpoint(tuple(map(float, p.split()))) for p in (tail, tip)))
        before = [(30, 20), (30, 40), (20, 10), (20, 25)]
        after = [(20, 10), (20, 30), (30, 25), (30, 40)]
        self.assertCountEqual(edges, [((i, a), (i, b)) for i, links in enumerate((before, after))
                                      for a, b in links])

    def test_cam_lift(self):
        root = ET.parse(REFS / "examples/eccentric-cam.svg")
        samples = root.findall(".//{*}g[@id='lift']/{*}circle")
        self.assertEqual(len(samples), 5)
        for degrees, point in zip(range(0, 361, 90), samples):
            pose = root.find(f".//{{*}}g[@id='pose-{degrees}']")
            column = float(pose.get("transform").split("(")[1].split()[0])
            disk = pose.find("{*}circle")
            follower = pose.find("{*}use[@href='#follower']")
            angle = math.radians(degrees)
            # The offset is 5 mm at 1.9 units/mm. The graph uses 10.2 units/mm.
            self.assertAlmostEqual(float(disk.get("cx")), 9.5 * math.sin(angle))
            self.assertAlmostEqual(float(disk.get("cy")), 9.5 * math.cos(angle))
            self.assertAlmostEqual(float(follower.get("y")), float(disk.get("cy")) - float(disk.get("r")))
            self.assertEqual(float(point.get("cx")), column)
            self.assertAlmostEqual((309 - float(point.get("cy"))) / 10.2, 5 * (1 - math.cos(angle)))

    def test_karnaugh_permutation(self):
        for name in ("karnaugh-corners", "karnaugh-row"):
            with self.subTest(name=name):
                root = ET.parse(REFS / "examples" / (name + ".svg"))
                labels = [t.text for t in root.findall("{*}g/{*}text")]
                columns, rows = labels[:2]
                self.assertCountEqual(rows + columns, "ABCD")
                gray = ["00", "01", "11", "10"]
                self.assertEqual(labels[2:10:2], gray)
                self.assertEqual(labels[3:10:2], gray)
                for i, row in enumerate(gray):
                    for j, column in enumerate(gray):
                        bits = dict(zip(rows + columns, row + column))
                        expected = int(bits["B"] == bits["D"] == "0")
                        self.assertEqual(int(labels[10 + 4*i + j]), expected)

    def test_shift_register(self):
        chain = ET.parse(REFS / "examples/shift-register.svg")
        timing = ET.parse(REFS / "examples/shift-timing.svg")
        words = chain.findall("{*}g[@id='shift']/{*}text")
        state = "0000"
        for edge, bit in enumerate("1011", 1):
            state = bit + state[:-1]
            y = next(t.get("y") for t in words if t.text == f"↑{edge}")
            cells = [t for t in words if t.get("y") == y and t.text in ("0", "1")]
            self.assertEqual("".join(t.text for t in sorted(cells, key=lambda t: int(t.get("x")))), state)
        final = [t.text for t in timing.findall("{*}g/{*}text") if t.text in ("0", "1")]
        self.assertEqual("".join(final), state)

    def test_led_matrix_selection(self):
        matrix = ET.parse(REFS / "examples/led-matrix.svg")
        columns = matrix.findall("{*}g[@id='columns']/{*}text")
        self.assertEqual([c.text for c in columns], ["C1", "C2", "C3", "C4"])
        self.assertEqual([c.text for c in columns if "selected" in c.get("class")], ["C3"])
        positions = [c.get("x") for c in columns]
        for i in range(1, 5):
            row = matrix.find(f"{{*}}g[@id='R{i}']")
            self.assertEqual("selected" in row.find("{*}text").get("class"), i == 2)
            off = [lamp.get("x") for lamp in row.findall("{*}use[@href='#unlit']")]
            self.assertCountEqual(off, [x for x in positions if i != 2 or x != positions[2]])
        lit = matrix.find("{*}g[@id='R2']/{*}g[@id='R2-C3']")
        self.assertEqual(lit.get("transform"), f"translate({positions[2]} 0)")
        self.assertEqual(len(matrix.findall(".//{*}circle[@class='lit']")), 1)
        self.assertIsNotNone(lit.find("{*}circle[@class='lit']"))

    def test_audio_loop_selection(self):
        loop = ET.parse(REFS / "examples/loop-selection.svg")
        track = loop.find("{*}g[@id='recording']/{*}rect[@class='track']")
        beat = int(track.get("width")) // 8
        start = int(track.get("x")) + 2 * beat
        excerpt = loop.find("{*}defs/{*}g[@id='beats-3-4']/{*}rect")
        self.assertEqual(int(excerpt.get("width")), 2 * beat)
        labels = loop.findall("{*}defs/{*}g[@id='numbers']/{*}text")
        self.assertEqual([t.text for t in labels], ["3", "4"])
        for name, copies in [("recording", 1), ("playback", 3)]:
            group = loop.find(f"{{*}}g[@id='{name}']")
            for ref in ("beats-3-4", "numbers"):
                uses = group.findall(f".//{{*}}use[@href='#{ref}']")
                self.assertEqual([int(u.get("x")) for u in uses],
                                 [start + 2 * beat * i for i in range(copies)])

    def test_round_robin(self):
        queue = ET.parse(REFS / "examples/ready-queue.svg")
        timeline = ET.parse(REFS / "examples/round-robin.svg")
        slices = queue.findall("{*}g")
        bars = timeline.findall("{*}g[@id='timeline']/{*}rect")
        self.assertEqual(len(bars), len(slices))
        remaining = {"A": 5, "B": 3, "C": 1}
        ready = list(remaining)
        time = 0
        for row, bar in zip(slices, bars):
            task = ready[0]
            run = min(2, remaining[task])
            cells = sorted(row.findall("{*}text"), key=lambda t: float(t.get("x")))
            self.assertEqual([t.text for t in cells], [str(time), *reversed(ready), f"{task} {run} ms"])
            # The time axis begins at 59 with a one-unit inset on each side of a bar.
            self.assertEqual(float(bar.get("x")), 60 + time * 30)
            self.assertEqual(float(bar.get("width")), run * 30 - 2)
            self.assertEqual(float(bar.get("y")), 78.5 + "ABC".index(task) * 65)
            time += run
            remaining[task] -= run
            ready.pop(0)
            if remaining[task]:
                ready.append(task)
        self.assertEqual(ready, [])

    def test_trailing_mean(self):
        plot = ET.parse(REFS / "examples/moving-average.svg").find("{*}g[@id='overlay']")
        windows = ET.parse(REFS / "examples/averaging-windows.svg").findall("{*}g")
        dots = plot.findall("{*}circle[@r='5']")
        # The legend square has no outline.
        means = plot.findall("{*}rect[@fill='var(--teal)'][@stroke='var(--paper)']")
        self.assertEqual((len(dots), len(means), len(windows)), (5, 3, 3))
        for i, (window, mark) in enumerate(zip(windows, means)):
            values = [int(t.text) for t in window.findall("{*}text") if t.text.isdigit()]
            self.assertEqual(values[:5], [1, 4, 7, 7, 1])
            self.assertEqual(sum(values[i:i+3]), 3 * values[5])
            # A trailing window ends on the newest sample. Y increases downwards.
            self.assertEqual(float(mark.get("x")) + 5, float(dots[i+2].get("cx")))
            self.assertEqual(float(mark.get("y")) + 5, 252 - 24 * values[5])

    def test_slider_crank_alignment(self):
        root = ET.parse(REFS / "examples/slider-crank.svg")
        plot = root.find("{*}g[@id='travel']")
        samples = plot.findall("{*}circle")
        self.assertEqual(len(samples), 5)
        # Both scales use 1.7 drawing units per mm. The graph starts at x=264.
        for degrees, point in zip(range(0, 361, 90), samples):
            pose = root.find(f"{{*}}g[@id='angle-{degrees}']")
            row = float(pose.get("transform").split()[1].rstrip(")"))
            pin = pose.find("{*}use[@href='#slider-pin']")
            angle = math.radians(degrees)
            distance = float(pin.get("x")) / 1.7
            length = math.hypot(distance - 20 * math.cos(angle), 20 * math.sin(angle))
            self.assertAlmostEqual(length, 60, places=3)
            self.assertAlmostEqual(float(point.get("cy")), row)
            self.assertAlmostEqual(float(point.get("cx")), 264 + 1.7 * (distance - 40), delta=.01)

    def test_rc_time_constant(self):
        for name, baseline, span in [("rc-charging", 293, 121), ("rc-tangent", 262, 166)]:
            with self.subTest(name=name):
                root = ET.parse(REFS / "examples" / (name + ".svg"))
                plot = root.find("{*}g[@id='step-response']")
                fraction = 1 - math.exp(-1)
                cursor = plot.find("{*}circle[@r='5']")
                self.assertEqual(float(cursor.get("cx")), 54 + 66)  # 1 ms
                self.assertAlmostEqual(float(cursor.get("cy")), baseline - fraction * span)
                self.assertIn(f"{5 * fraction:.2f} V", [t.text for t in plot.findall("{*}text")])

    def test_sampling_alias(self):
        waves = ET.parse(REFS / "examples/sampling-alias.svg")
        phase = ET.parse(REFS / "examples/sampling-phase.svg")
        dots = waves.findall("{*}g[@id='sampling-grid']/{*}circle")
        self.assertEqual(len(dots), 10)
        for i, frequency in enumerate((1, 5)):
            advance = 360 * frequency // 4
            labels = phase.findall(f"{{*}}g[@id='phase-{i}']/{{*}}text")
            self.assertIn(f"{advance}°", [t.text for t in labels])
            for n, dot in enumerate(dots[5*i:5*i+5]):
                value = math.sin(math.radians(n * advance))
                self.assertEqual(float(dot.get("cx")), 48 + 66 * n)
                self.assertAlmostEqual(float(dot.get("cy")), (92, 218)[i] - 39 * value)

    def test_heap_insertion(self):
        arrays = ET.parse(REFS / "examples/heap-swaps.svg")
        tree = ET.parse(REFS / "examples/heap-tree.svg")
        labels = tree.findall("{*}g[@id='bubble-up']/{*}text")
        heap = [int(t.text) for t in labels[:7]]
        self.assertEqual(heap, [3, 7, 5, 10, 9, 8, 2])
        child = len(heap) - 1
        for step in range(3):
            cells = arrays.findall(f"{{*}}g[@id='array-{step}']/{{*}}text")
            self.assertEqual([int(t.text) for t in cells if t.text.isdigit()], heap)
            if child:
                parent = (child - 1) // 2
                self.assertLess(heap[child], heap[parent])
                heap[child], heap[parent] = heap[parent], heap[child]
                child = parent
        self.assertEqual(heap, [int(t.text) for t in labels[-7:]])
        self.assertTrue(all(heap[(i-1)//2] <= heap[i] for i in range(1, len(heap))))

    def test_sequence_messages(self):
        expected = list(rows("diagrams.md", 4))
        self.assertEqual(len(expected), 8)
        for name in ["export.svg", "export-compact.svg"]:
            with self.subTest(name=name):
                root = ET.parse(REFS / "examples" / name).getroot()
                actual = []
                last_y = 0
                for phase in root.findall("{*}g"):
                    lanes = {label.get("x"): label.text for label in phase.findall("{*}text")
                             if label.get("class") in {"participant", "on-focus"}}
                    for message in phase.findall("{*}g"):
                        arrow = message.find("{*}path")
                        start, y, end = re.fullmatch(r"M(\d+) (\d+)H(\d+)", arrow.get("d")).groups()
                        self.assertLess(last_y, int(y))
                        self.assertLess(int(y), int(root.get("height")))
                        last_y = int(y)
                        number = message.get("id").split("-")[-1]
                        job = message.find("{*}use[@href='#job']")
                        self.assertEqual(job is not None, number in {"3", "5", "7"})
                        actual.append((number, lanes[start], message.findtext("{*}text"), lanes[end]))
                        self.assertEqual("reply" in arrow.get("class").split(), int(start) > int(end))
                self.assertEqual(actual, expected)

    def test_walk_continuity_and_commands(self):
        root = ET.parse(REFS / "examples/verify.svg").getroot()
        centers = {(float(node.get("x")), float(node.get("y"))): label.text.strip("[]")
                   for node, label in zip(root.findall("{*}use"), root.findall("{*}text"))}
        self.assertEqual(len(centers), 4)

        def state(x, y):
            distance, name = min((math.hypot(x - cx, y - cy), name)
                                 for (cx, cy), name in centers.items())
            self.assertAlmostEqual(distance, 76, delta=1)
            return name

        steps = {}
        for group in root.findall("{*}g[@id]"):
            # These reference paths use absolute coordinates and a 76-unit state radius.
            coords = [float(v) for v in re.findall(r"-?[\d.]+", group.find("{*}path").get("d"))]
            source, target = state(*coords[:2]), state(*coords[-2:])
            numbers = [int(n.text) for n in group.findall("{*}g/{*}text")]
            commands = [n.text for n in group.findall("{*}text")]
            if len(commands) == 1:
                commands *= len(numbers)
            self.assertEqual(len(numbers), len(commands))
            for number, command in zip(numbers, commands):
                self.assertNotIn(number, steps)
                steps[number] = source, command, target
        self.assertEqual(sorted(steps), list(range(1, 17)))
        cursor = "mac:on"
        actual = []
        for i in sorted(steps):
            source, command, target = steps[i]
            self.assertEqual(source, cursor, i)
            host, power = source.split(":")
            toggled = host + (":off" if power == "on" else ":on")
            self.assertEqual(target, toggled if command == "power" else command + ":on", i)
            actual.append((str(i), command, target))
            cursor = target
        self.assertEqual(actual, list(rows("compact.md", 3)))
        self.assertEqual(len(set(steps.values())), 12)
        self.assertEqual(cursor, "mac:on")
