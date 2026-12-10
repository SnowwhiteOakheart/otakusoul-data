"""Builds the simple accessories of the hub category "Zubehör" as GLB files (own work, CC0).

Every accessory is modelled in head units: the origin is the figure's head bone, y points up,
+z to the front (where the face looks), and 1 is the height from the head bone to the top of
the head. The app scales and turns it to each figure. Colours are unlit (KHR_materials_unlit),
so they look the same under the toon shader and without a studio environment.

    python tools/make_accessories.py            # writes avatars/accessories/*.glb
"""

from __future__ import annotations

import json
import math
import struct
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


ITEMS = {"halo.glb": halo, "cat_ears.glb": cat_ears, "witch_hat.glb": witch_hat, "round_glasses.glb": round_glasses}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for file, build in ITEMS.items():
        (OUT / file).write_bytes(build())
        print(file, (OUT / file).stat().st_size)
