"""Self-contained SVG tiles. The board stays readable with animation disabled."""
from engine import Rift

pal=dict(zip('kwsbprygohltvaf','17132f fff6cc b7b3df 7362a9 ff91ab f44156 ffd34e 5cdb74 f68a37 9b334a bcf970 1d9371 49c4ff 4561ca fffeff'.split()))
mouse='....kkkk..kk.../...kwwwskkwsk../...kwppkwsssk../...ksppwwwwwk../....kswwwwwwwk./....kwwwwkwwwkk/...kkwwpwwwwkpk/k.krksswwwwwsk./p.kkrrrrkkkkk../p.krkswwwsk..../.ppksswwwsk..../...kbbsssbk..../...kppkkppk..../...kkkkkkkk....'
cheese='.......kk.../.....kkyyk../...kkyyyoyk./.kkyyoyyyyyk/kyyyyyyykkkk/kkkkkkkkoo yk/koyyyo yyoyyk/kyyooyyyyyok/kyyyyyookkkk/kyykkkkk..../kkk.........'.replace(' ','')


def rect(x, y, w, h, color):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#{color}"/>'


def sprite(pattern, x, y):
    colors = {}
    for j, row in enumerate(pattern.split("/")):
        for i, ch in enumerate(row):
            if ch != ".":
                colors.setdefault(pal[ch], []).append(f"M{x+i} {y+j}h1v1h-1z")
    return "".join(f'<path fill="#{color}" d="{"".join(points)}"/>'
                   for color, points in colors.items())


def use(name, x, y):
    return f'<use x="{x}" y="{y}" xlink:href="#{name}"/>'


def tiles():
    parts = {
        "mouse": sprite(mouse, 1, 2),
        "goal": sprite(cheese, 3, 4),
        "floor": rect(0, 0, 17, 17, "51607b") + rect(2, 2, 4, 1, "65758b"),
        "wall": rect(0, 0, 18, 16, "223553") + rect(1, 1, 16, 12, "317474")
                + rect(2, 1, 14, 3, "60c993") + rect(4, 1, 5, 1, "c6ef8b"),
        "crate": rect(1, 1, 15, 15, "ffc368") + rect(3, 3, 11, 11, "87402e")
                 + '<path stroke="#ff9647" stroke-width="2" d="M3 3L14 14M3 14L14 3"/>',
        "water": rect(0, 0, 18, 18, "123565")
                 + "".join(rect(2 + i % 2 * 4, 2 + i*4, 10, 2, "4edaff") for i in range(4)),
        "bridge": "".join(rect(0, y, 17, 3, "ca6d38") + rect(0, y, 17, 1, "ffc368")
                          for y in range(1, 17, 4)),
        "laser": rect(0, 0, 17, 18, "942447") + rect(6, 0, 5, 18, "ff2947")
                 + rect(8, 0, 1, 18, "fffaa5"),
        "source": sprite('k.........k/krkkkkkkkrk/khrrrrrrrhk/krkkrrrkkrk/kryyrrryyrk/.krrkkrrrk./..kkkkkkk../...ooyoo.../....oyo..../.....y.....', 3, 8),
    }
    return "".join(f'<g id="{name}">{body}</g>' for name, body in parts.items())


def field(game, state):
    beams = game.beams(state.boxes)
    for y in range(game.height):
        for x in range(game.width):
            p = x, y
            yield use("wall" if p in game.walls else "floor", x*18, y*18)
            for layer, points in (("source", game.sources), ("water", game.water),
                                  ("bridge", state.filled), ("laser", beams),
                                  ("crate", state.boxes)):
                if p in points:
                    yield use(layer, x*18, y*18)


def islands(game, state):
    land, road = ("57c594", "ffce75") if state.day else ("659bea", "93edff")
    for y, row in enumerate(game.maps[state.day]):
        for x, ch in enumerate(row):
            if ch == "-":
                yield rect(x*18-5, y*18+7, 28, 4, road)
            if ch == "|":
                yield rect(x*18+7, y*18-5, 4, 28, road)
    for y in range(game.height):
        for x in range(game.width):
            yield rect(x*36, y*36, 18, 19, "342b56")
            yield rect(x*36-1, y*36, 20, 15, land)


def render(game, state):
    rift = isinstance(game, Rift)
    w, h = ((n-1)*(36 if rift else 18)+18 for n in (game.width, game.height))
    layers = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="-6 -6 {w+12} {h+12}" shape-rendering="crispEdges">',
              '<style>@media(prefers-reduced-motion:no-preference){.bob{animation:float 1.8s steps(2) infinite alternate}@keyframes float{to{transform:translateY(-2px)}}}</style>',
              '<defs>'+tiles()+'</defs>',
              rect(-6, -6, w+12, h+12, "a55064" if state.day else "181735")]
    layers.extend(islands(game, state) if rift else field(game, state))
    for name, (x, y) in (("goal", game.goal), ("mouse", state.mouse)):
        layers.append('<g class="bob">'+use(name, 18*x, 18*y)+'</g>')
    return "\n".join(layers + ["</svg>", ""])
