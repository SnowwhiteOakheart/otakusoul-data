"""Builds the simple accessories of the hub category "Zubehör" as GLB files (own work, CC0).

Every accessory is modelled in head units: the origin is the figure's head bone, y points up,
+z to the front (where the face looks), and 1 is the height from the head bone to the top of
the head. The app scales and turns it to each figure. Colours are unlit (KHR_materials_unlit),
so they look the same under the toon shader and without a studio environment.

    python tools/make_accessories.py            # writes avatars/accessories/*.glb
    python tools/make_accessories.py --app DIR  # writes the pieces shipped with the app to DIR
"""

from __future__ import annotations

import json
import math
import struct
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "avatars" / "accessories"

Vec = tuple[float, float, float]
Tri = tuple[Vec, Vec, Vec]


def rot_x(p: Vec, a: float) -> Vec:
    c, s = math.cos(a), math.sin(a)
    return (p[0], p[1] * c - p[2] * s, p[1] * s + p[2] * c)


def rot_y(p: Vec, a: float) -> Vec:
    c, s = math.cos(a), math.sin(a)
    return (p[0] * c + p[2] * s, p[1], -p[0] * s + p[2] * c)


def rot_z(p: Vec, a: float) -> Vec:
    c, s = math.cos(a), math.sin(a)
    return (p[0] * c - p[1] * s, p[0] * s + p[1] * c, p[2])


def move(tris: list[Tri], f) -> list[Tri]:
    return [tuple(f(p) for p in t) for t in tris]  # type: ignore[misc]


def offset(tris: list[Tri], d: Vec) -> list[Tri]:
    return move(tris, lambda p: (p[0] + d[0], p[1] + d[1], p[2] + d[2]))


def torus(radius: float, tube: float, seg: int = 48, side: int = 12) -> list[Tri]:
    """A ring lying in the xz plane."""

    def at(i: int, j: int) -> Vec:
        u, v = 2 * math.pi * i / seg, 2 * math.pi * j / side
        r = radius + tube * math.cos(v)
        return (r * math.cos(u), tube * math.sin(v), r * math.sin(u))

    tris: list[Tri] = []
    for i in range(seg):
        for j in range(side):
            a, b, c, d = at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)
            tris += [(a, c, b), (a, d, c)]
    return tris


def cone(radius: float, height: float, seg: int = 32, top_radius: float = 0.0) -> list[Tri]:
    """Base on y = 0, closed."""
    tris: list[Tri] = []
    for i in range(seg):
        u0, u1 = 2 * math.pi * i / seg, 2 * math.pi * (i + 1) / seg
        b0 = (radius * math.cos(u0), 0.0, radius * math.sin(u0))
        b1 = (radius * math.cos(u1), 0.0, radius * math.sin(u1))
        t0 = (top_radius * math.cos(u0), height, top_radius * math.sin(u0))
        t1 = (top_radius * math.cos(u1), height, top_radius * math.sin(u1))
        tris += [(b0, t1, b1), (b0, t0, t1), (b0, b1, (0.0, 0.0, 0.0))]
        if top_radius > 0:
            tris.append((t0, (0.0, height, 0.0), t1))
    return tris


def ear(width: float, height: float, depth: float) -> list[Tri]:
    """A flat triangular ear standing on y = 0, facing +z."""
    l, r, t = (-width / 2, 0.0, 0.0), (width / 2, 0.0, 0.0), (0.0, height, 0.0)
    lb, rb, tb = (l[0], 0.0, -depth), (r[0], 0.0, -depth), (0.0, height, -depth)
    return [(l, r, t), (lb, tb, rb), (l, t, tb), (l, tb, lb), (r, rb, tb), (r, tb, t), (l, lb, rb), (l, rb, r)]


def box(w: float, h: float, d: float) -> list[Tri]:
    x, y, z = w / 2, h / 2, d / 2
    p = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    faces = [(4, 5, 6, 7), (1, 0, 3, 2), (0, 4, 7, 3), (5, 1, 2, 6), (3, 7, 6, 2), (0, 1, 5, 4)]
    tris: list[Tri] = []
    for a, b, c, d in faces:
        tris += [(p[a], p[b], p[c]), (p[a], p[c], p[d])]
    return tris


def glb(parts: list[tuple[list[Tri], tuple[float, float, float, float]]], name: str) -> bytes:
    """One mesh, one primitive per coloured part, flat normals, unlit materials."""
    buffer = bytearray()
    accessors, views, primitives, materials = [], [], [], []
    for index, (tris, color) in enumerate(parts):
        positions, normals = [], []
        for a, b, c in tris:
            u = [b[i] - a[i] for i in range(3)]
            v = [c[i] - a[i] for i in range(3)]
            n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
            length = math.sqrt(sum(x * x for x in n)) or 1.0
            n = [x / length for x in n]
            for p in (a, b, c):
                positions.append(p)
                normals.append(tuple(n))
        for data, kind in ((positions, "POSITION"), (normals, "NORMAL")):
            start = len(buffer)
            for p in data:
                buffer += struct.pack("<3f", *p)
            views.append({"buffer": 0, "byteOffset": start, "byteLength": len(buffer) - start, "target": 34962})
            accessor = {"bufferView": len(views) - 1, "componentType": 5126, "count": len(data), "type": "VEC3"}
            if kind == "POSITION":
                accessor["min"] = [min(p[i] for p in data) for i in range(3)]
                accessor["max"] = [max(p[i] for p in data) for i in range(3)]
            accessors.append(accessor)
        primitives.append({"attributes": {"POSITION": len(accessors) - 2, "NORMAL": len(accessors) - 1}, "material": index})
        materials.append(
            {
                "pbrMetallicRoughness": {"baseColorFactor": list(color), "metallicFactor": 0.0, "roughnessFactor": 1.0},
                "doubleSided": True,
                "extensions": {"KHR_materials_unlit": {}},
            }
        )
    gltf = {
        "asset": {"version": "2.0", "generator": "otakusoul-data tools/make_accessories.py"},
        "extensionsUsed": ["KHR_materials_unlit"],
        "scene": 0,
        "scenes": [{"nodes": [0]}],
        "nodes": [{"name": name, "mesh": 0}],
        "meshes": [{"name": name, "primitives": primitives}],
        "materials": materials,
        "accessors": accessors,
        "bufferViews": views,
        "buffers": [{"byteLength": len(buffer)}],
    }
    text = json.dumps(gltf, separators=(",", ":")).encode()
    text += b" " * (-len(text) % 4)
    buffer += b"\0" * (-len(buffer) % 4)
    body = struct.pack("<II", len(text), 0x4E4F534A) + text + struct.pack("<II", len(buffer), 0x004E4942) + bytes(buffer)
    return struct.pack("<III", 0x46546C67, 2, 12 + len(body)) + body


def srgb(hex_color: str, alpha: float = 1.0) -> tuple[float, float, float, float]:
    """glTF colours are linear."""
    rgb = [int(hex_color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return (lin[0], lin[1], lin[2], alpha)


def halo() -> bytes:
    ring = move(torus(0.42, 0.045), lambda p: rot_x(p, math.radians(-12)))
    return glb([(offset(ring, (0.0, 1.22, -0.08)), srgb("#ffe27a"))], "halo")


def cat_ears() -> bytes:
    parts = []
    for side in (-1, 1):
        outer = offset(ear(0.36, 0.42, 0.08), (0.0, 0.0, 0.04))
        inner = offset(ear(0.22, 0.28, 0.01), (0.0, 0.03, 0.055))
        for tris, color in ((outer, srgb("#3b3140")), (inner, srgb("#f4a6c0"))):
            placed = move(tris, lambda p, s=side: rot_z(p, math.radians(-18 * s)))
            parts.append((offset(placed, (0.33 * side, 0.82, -0.02)), color))
    return glb(parts, "cat_ears")


def witch_hat() -> bytes:
    tilt = lambda p: rot_z(rot_x(p, math.radians(-8)), math.radians(6))  # noqa: E731
    brim = move(cone(0.88, 0.03, 48, top_radius=0.86), tilt)
    crown = move(offset(cone(0.46, 0.95, 40), (0.0, 0.02, 0.0)), tilt)
    band = move(offset(cone(0.47, 0.14, 40, top_radius=0.41), (0.0, 0.03, 0.0)), tilt)
    lift = (0.0, 0.8, -0.04)
    return glb(
        [(offset(brim, lift), srgb("#2b2141")), (offset(crown, lift), srgb("#3a2b5c")), (offset(band, lift), srgb("#c9a227"))],
        "witch_hat",
    )


def round_glasses() -> bytes:
    frame = srgb("#2a2a2e")
    parts = []
    for side in (-1, 1):
        lens = move(torus(0.13, 0.016, 40, 8), lambda p: rot_x(p, math.pi / 2))
        parts.append((offset(lens, (0.17 * side, 0.39, 0.47)), frame))
        arm = offset(box(0.02, 0.02, 0.5), (0.31 * side, 0.41, 0.22))
        parts.append((arm, frame))
    parts.append((offset(box(0.09, 0.02, 0.02), (0.0, 0.42, 0.47)), frame))
    return glb(parts, "round_glasses")


def ball(radius: float, seg: int = 16, ring: int = 10) -> list[Tri]:
    """A sphere around the origin."""

    def at(i: int, j: int) -> Vec:
        u, v = 2 * math.pi * i / seg, math.pi * j / ring
        return (radius * math.sin(v) * math.cos(u), radius * math.cos(v), radius * math.sin(v) * math.sin(u))

    tris: list[Tri] = []
    for i in range(seg):
        for j in range(ring):
            a, b, c, d = at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)
            if j > 0:
                tris.append((a, b, c))
            if j < ring - 1:
                tris.append((a, c, d))
    return tris


def stretch(tris: list[Tri], x: float, y: float, z: float) -> list[Tri]:
    return move(tris, lambda p: (p[0] * x, p[1] * y, p[2] * z))


def bunny_ears() -> bytes:
    """Two long ears, one with a bent tip."""
    parts = []
    for side in (-1, 1):
        outer = offset(stretch(ball(1.0, 20, 14), 0.13, 0.42, 0.06), (0.0, 0.36, 0.0))
        inner = offset(stretch(ball(1.0, 20, 14), 0.075, 0.31, 0.03), (0.0, 0.36, 0.04))
        for tris, color in ((outer, srgb("#f6f1ee")), (inner, srgb("#f4a6c0"))):
            if side == 1:
                # The tip leans over to the side, more the higher it is.
                tris = move(tris, lambda p: (p[0] + 0.9 * max(0.0, p[1] - 0.42) ** 2, p[1] - 0.5 * max(0.0, p[1] - 0.42) ** 2, p[2]))
            placed = move(tris, lambda p, s=side: rot_z(p, math.radians(-12 * s)))
            parts.append((offset(placed, (0.2 * side, 0.86, -0.04)), color))
    return glb(parts, "bunny_ears")


def crown() -> bytes:
    """A small golden crown, worn a little to the back, with points, pearls and gems."""
    gold, dark, pearl = srgb("#f2c14e"), srgb("#c9932f"), srgb("#fff4d6")
    radius, points, seg = 0.34, 8, 64
    wall: list[Tri] = []

    def edge(i: int) -> float:
        phase = (i / seg * points) % 1.0
        return 0.14 + 0.16 * abs(1 - 2 * phase)

    for i in range(seg):
        u0, u1 = 2 * math.pi * i / seg, 2 * math.pi * (i + 1) / seg
        b0, b1 = (radius * math.cos(u0), 0.0, radius * math.sin(u0)), (radius * math.cos(u1), 0.0, radius * math.sin(u1))
        flare = 1.1
        t0 = (b0[0] * flare, edge(i), b0[2] * flare)
        t1 = (b1[0] * flare, edge(i + 1), b1[2] * flare)
        wall += [(b0, t0, t1), (b0, t1, b1)]
    band = offset(torus(radius, 0.028, 48, 8), (0.0, 0.02, 0.0))
    pearls: list[Tri] = []
    gems: list[Tri] = []
    for k in range(points):
        u = 2 * math.pi * k / points
        pearls += offset(ball(0.032, 10, 6), (radius * 1.1 * math.cos(u), 0.32, radius * 1.1 * math.sin(u)))
        g = 2 * math.pi * (k + 0.5) / points
        gems += offset(ball(0.03, 8, 6), (radius * 1.04 * math.cos(g), 0.09, radius * 1.04 * math.sin(g)))
    place = lambda tris: offset(move(tris, lambda p: rot_x(p, math.radians(-8))), (0.0, 0.94, -0.06))  # noqa: E731
    return glb(
        [(place(wall), gold), (place(band), dark), (place(pearls), pearl), (place(gems), srgb("#d6336c"))],
        "crown",
    )


def horns() -> bytes:
    """Two small curved horns, darker at the root."""
    root: list[Tri] = []
    tip: list[Tri] = []
    steps, seg = 14, 14
    for side in (-1, 1):

        def ring(k: int, s: int = side) -> list[Vec]:
            t = k / steps
            a = math.radians(100 * t)
            # A quarter turn outwards and up again; thinner towards the tip.
            cx, cy = 0.2 * math.sin(a) * s, 0.26 * (1 - math.cos(a)) + 0.12 * t
            r = 0.085 * (1 - t) ** 0.8
            lean = math.radians(90) - a
            out = []
            for i in range(seg):
                u = 2 * math.pi * i / seg
                d = r * math.cos(u)
                out.append((0.3 * s + cx + d * math.sin(lean) * s, 0.8 + cy + d * -math.cos(lean), 0.12 + r * math.sin(u)))
            return out

        for k in range(steps):
            a, b = ring(k), ring(k + 1)
            target = root if k < 5 else tip
            for i in range(seg):
                j = (i + 1) % seg
                target += [(a[i], b[i], b[j]), (a[i], b[j], a[j])]
    return glb([(root, srgb("#4a1622")), (tip, srgb("#a3263b"))], "horns")


def ribbon() -> bytes:
    """A big bow at the side of the head."""
    loops: list[Tri] = []
    tails: list[Tri] = []
    for side in (-1, 1):
        # A loop: a flattened ball, narrow at the knot and wide outside.
        loop = move(ball(1.0, 20, 12), lambda p: (p[0], p[1] * (0.45 + 0.55 * (p[0] + 1) / 2), p[2]))
        loop = offset(stretch(loop, 0.17, 0.16, 0.06), (0.17, 0.02, 0.0))
        loops += move(loop, lambda p, s=side: (p[0] * s, p[1], p[2]))
        tail = offset(box(0.09, 0.26, 0.02), (0.0, -0.15, -0.02))
        tails += move(tail, lambda p, s=side: rot_z(p, math.radians(26 * s)))
    knot = stretch(ball(1.0, 14, 10), 0.065, 0.075, 0.07)
    place = lambda tris: offset(move(tris, lambda p: rot_y(rot_z(p, math.radians(-24)), math.radians(28))), (0.36, 0.84, 0.14))  # noqa: E731
    return glb(
        [(place(loops), srgb("#e0436b")), (place(tails), srgb("#c22f56")), (place(knot), srgb("#a82448"))],
        "ribbon",
    )


def flower_crown() -> bytes:
    """A wreath of leaves with blossoms, lying around the head."""
    green = offset(torus(0.46, 0.028, 48, 8), (0.0, 0.0, 0.0))
    leaves: list[Tri] = []
    petals: dict[str, list[Tri]] = {"#ffffff": [], "#f7a8c4": [], "#b79af0": []}
    hearts: list[Tri] = []
    colors, count = list(petals), 12
    for k in range(count):
        turn = 2 * math.pi * k / count

        def put(tris: list[Tri], a: float) -> list[Tri]:
            # From "on the front of the wreath" to its place around it.
            return move(offset(tris, (0.0, 0.0, 0.48)), lambda p: rot_y(p, a))

        size = 1.15 if k % 2 == 0 else 0.85
        for n in range(5):
            petal = offset(stretch(ball(1.0, 10, 6), 0.036, 0.05, 0.016), (0.0, 0.05, 0.0))
            petal = move(petal, lambda p, n=n: rot_z(p, 2 * math.pi * n / 5))
            petals[colors[k % 3]] += put(stretch(petal, size, size, size), turn)
        hearts += put(offset(ball(0.026 * size, 10, 6), (0.0, 0.0, 0.014)), turn)
        leaf = move(stretch(ball(1.0, 8, 6), 0.075, 0.03, 0.014), lambda p, k=k: rot_z(p, math.radians(30 if k % 2 else -30)))
        leaves += put(leaf, turn + math.pi / count)
    place = lambda tris: offset(move(tris, lambda p: rot_x(p, math.radians(-10))), (0.0, 0.8, -0.02))  # noqa: E731
    parts = [(place(green), srgb("#4f7d46")), (place(leaves), srgb("#6fa35a"))]
    parts += [(place(tris), srgb(color)) for color, tris in petals.items()]
    parts.append((place(hearts), srgb("#f2c14e")))
    return glb(parts, "flower_crown")


def blossom() -> bytes:
    """A single cherry blossom at the side of the head (the desktop pet's, shipped with the app)."""
    petals: list[Tri] = []
    inner: list[Tri] = []
    for n in range(5):
        turn = 2 * math.pi * n / 5

        def put(tris: list[Tri], a: float = turn) -> list[Tri]:
            # Leaning a little out of the plane, like an open blossom.
            return move(move(tris, lambda p: rot_x(p, math.radians(16))), lambda p: rot_z(p, a))

        petals += put(offset(stretch(ball(1.0, 12, 6), 0.082, 0.1, 0.018), (0.0, 0.105, 0.0)))
        inner += put(offset(stretch(ball(1.0, 8, 5), 0.034, 0.055, 0.012), (0.0, 0.065, 0.014)))
    heart = offset(ball(0.032, 10, 6), (0.0, 0.0, 0.028))
    place = lambda tris: offset(move(stretch(tris, 1.15, 1.15, 1.15), lambda p: rot_y(p, math.radians(46))), (0.42, 0.73, 0.29))  # noqa: E731
    return glb(
        [(place(petals), srgb("#f9b8cf")), (place(inner), srgb("#ec6f9c")), (place(heart), srgb("#f6d365"))],
        "blossom",
    )


ITEMS = {
    "halo.glb": halo,
    "cat_ears.glb": cat_ears,
    "witch_hat.glb": witch_hat,
    "round_glasses.glb": round_glasses,
    "bunny_ears.glb": bunny_ears,
    "crown.glb": crown,
    "horns.glb": horns,
    "ribbon.glb": ribbon,
    "flower_crown.glb": flower_crown,
}

# Not in the hub: shipped with the app (`src/assets/pet/`).
APP_ITEMS = {"blossom.glb": blossom}

if __name__ == "__main__":
    if sys.argv[1:2] == ["--app"]:
        OUT, ITEMS = Path(sys.argv[2]), APP_ITEMS
    OUT.mkdir(parents=True, exist_ok=True)
    for file, build in ITEMS.items():
        (OUT / file).write_bytes(build())
        print(file, (OUT / file).stat().st_size)
