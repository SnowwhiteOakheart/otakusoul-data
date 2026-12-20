"""Turns dances of the CMU Graphics Lab Motion Capture Database (BVH conversion by Bruce Hahne,
https://github.com/meshula/cmu-mocap) into looping VRMA files for the desktop pet.

Frame 0 of each BVH is a T-pose; all rotations are taken relative to it. From each trial one
stretch is cut whose end fits its start, slow drift and turning are taken out, the end is blended
into the start, and the dance is centred and turned to the viewer. Fingers are left out.
Usage: uv run --no-project --with numpy python tools/cmu_to_vrma.py <bvh dir> <out dir> [name ...]
"""
import json
import struct
import sys
from pathlib import Path

import numpy as np

# File name -> (trial, range to cut from (s), shortest and longest round (s), how much to avoid travelling).
DANCES = {
    'Macarena': ('143_35', (0, 99), (7.5, 10.2), 0.15),
    'Twist': ('15_04', (109.6, 115), (2.5, 5.4), 0.15),
    'Cabbage_Patch': ('15_04', (116.5, 123), (2, 6), 0.15),
    'Egyptian_Walk': ('15_04', (99, 103.6), (2.5, 4.6), 0.15),
    'Charleston': ('93_08', (0, 99), (2, 4.6), 0.3),
    'Chicken_Dance': ('20_01', (0, 99), (4, 10), 0.15),
    'Indian_Dance': ('94_09', (0, 99), (4, 12), 0.3),
    'Salsa': ('60_14', (0, 99), (2.5, 9), 0.4),
}
BONES = {
    'Hips': 'hips', 'LowerBack': 'spine', 'Spine': 'chest', 'Spine1': 'upperChest', 'Neck1': 'neck', 'Head': 'head',
}
for side in ('Left', 'Right'):
    s = side.lower()
    BONES.update({
        f'{side}Shoulder': f'{s}Shoulder', f'{side}Arm': f'{s}UpperArm', f'{side}ForeArm': f'{s}LowerArm', f'{side}Hand': f'{s}Hand',
        f'{side}UpLeg': f'{s}UpperLeg', f'{side}Leg': f'{s}LowerLeg', f'{side}Foot': f'{s}Foot', f'{side}ToeBase': f'{s}Toes',
    })
FPS = 30
BLEND = 12  # frames
HIPS_HEIGHT = 0.95  # m, of the T-pose; players scale to their figure


def parse(path):
    lines = Path(path).read_text(errors='replace').split('\n')
    names, parents, offsets, channels, stack, i, end = [], [], [], [], [], 0, False
    while not lines[i].strip().startswith('MOTION'):
        w = lines[i].split()
        i += 1
        if not w:
            continue
        if w[0] in ('ROOT', 'JOINT'):
            names.append(w[1])
            parents.append(stack[-1] if stack else -1)
        elif w[0] == 'End':
            end = True
        elif w[0] == '{':
            stack.append(-2 if end else len(names) - 1)
        elif w[0] == '}':
            end = end and stack[-1] != -2
            stack.pop()
        elif w[0] == 'OFFSET' and not end:
            offsets.append([float(x) for x in w[1:4]])
        elif w[0] == 'CHANNELS':
            channels.append(w[2:])
    n, dt = int(lines[i + 1].split()[1]), float(lines[i + 2].split()[-1])
    data = np.array([line.split() for line in lines[i + 3:i + 3 + n] if line.strip()], dtype=float)
    return names, parents, np.array(offsets), channels, data, dt


def turn(axis, a):
    c, s, o, e = np.cos(a), np.sin(a), np.zeros_like(a), np.ones_like(a)
    m = {'X': [[e, o, o], [o, c, -s], [o, s, c]], 'Y': [[c, o, s], [o, e, o], [-s, o, c]], 'Z': [[c, -s, o], [s, c, o], [o, o, e]]}[axis]
    return np.moveaxis(np.array(m), 2, 0)


def world(parents, offsets, channels, data):
    """World rotations and positions of every joint in every frame."""
    n, count = len(data), len(parents)
    rot, pos, k = np.zeros((n, count, 3, 3)), np.zeros((n, count, 3)), 0
    for j in range(count):
        r, t = np.tile(np.eye(3), (n, 1, 1)), np.tile(offsets[j], (n, 1))
        for name in channels[j]:
            if name.endswith('position'):
                t[:, 'XYZ'.index(name[0])] = data[:, k]
            else:
                r = r @ turn(name[0], np.radians(data[:, k]))
            k += 1
        p = parents[j]
        rot[:, j] = r if p < 0 else rot[:, p] @ r
        pos[:, j] = t if p < 0 else pos[:, p] + np.einsum('nij,j->ni', rot[:, p], offsets[j])
    return rot, pos


def between(a, b):
    """The shortest rotation from direction a to b."""
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b)
    v, c = np.cross(a, b), a @ b
    k = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + k + k @ k / (1 + c)


def quats(m):
    """Rotation matrices (..., 3, 3) to quaternions x y z w."""
    t = np.stack([1 + m[..., 0, 0] - m[..., 1, 1] - m[..., 2, 2], 1 - m[..., 0, 0] + m[..., 1, 1] - m[..., 2, 2],
                  1 - m[..., 0, 0] - m[..., 1, 1] + m[..., 2, 2], 1 + m[..., 0, 0] + m[..., 1, 1] + m[..., 2, 2]], -1)
    xy, xz, yz = m[..., 0, 1] + m[..., 1, 0], m[..., 0, 2] + m[..., 2, 0], m[..., 1, 2] + m[..., 2, 1]
    wx, wy, wz = m[..., 2, 1] - m[..., 1, 2], m[..., 0, 2] - m[..., 2, 0], m[..., 1, 0] - m[..., 0, 1]
    rows = np.stack([np.stack([t[..., 0], xy, xz, wx], -1), np.stack([xy, t[..., 1], yz, wy], -1),
                     np.stack([xz, yz, t[..., 2], wz], -1), np.stack([wx, wy, wz, t[..., 3]], -1)], -2)
    best = np.take_along_axis(rows, t.argmax(-1)[..., None, None], -2)[..., 0, :]
    return best / np.linalg.norm(best, axis=-1, keepdims=True)


def mats(q):
    x, y, z, w = np.moveaxis(q, -1, 0)
    return np.stack([np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], -1),
                     np.stack([2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], -1),
                     np.stack([2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)], -1)], -2)


def mix(a, b, t):
    """From rotations a to b (matrices), t in 0..1."""
    qa, qb = quats(a), quats(b)
    qb = np.where((qa * qb).sum(-1, keepdims=True) < 0, -qb, qb)
    q = qa + (qb - qa) * t
    return mats(q / np.linalg.norm(q, axis=-1, keepdims=True))


def heading(rot):
    """Which way the hips face (rad, unwrapped)."""
    return np.unwrap(np.arctan2(rot[..., 0, 2], rot[..., 2, 2]))


def dance(path, start, length, tight=0.15):
    names, parents, offsets, channels, data, dt = parse(path)
    step = round(1 / FPS / dt)
    rot, pos = world(parents, offsets, channels, np.vstack([data[:1], data[1::step]]))
    keep = [names.index(n) for n in BONES]
    up = [keep.index(next(p for p in iter_parents(parents, j) if p in keep)) if j != keep[0] else -1 for j in keep]
    # The T-pose: frame 0, with arms and legs made exactly level and straight.
    rest_rot, rest_pos, want = rot[0, keep], pos[0, keep].copy(), {}
    for side, x in (('Left', 1.0), ('Right', -1.0)):
        want |= {f'{side}Arm': (x, 0, 0), f'{side}ForeArm': (x, 0, 0), f'{side}Hand': (x, 0, 0), f'{side}UpLeg': (0, -1, 0), f'{side}Leg': (0, -1, 0)}
    order = list(BONES)
    fix = np.tile(np.eye(3), (len(keep), 1, 1))
    for name, d in want.items():
        j = order.index(name)
        # The hand has no bone after it: it goes on as the forearm does.
        base = order.index(name.replace('Hand', 'ForeArm'))
        child = next(c for c in range(len(order)) if up[c] == base)
        fix[j] = between(np.array(d, float), rest_pos[child] - rest_pos[base])
    local = [np.zeros(3) if up[j] < 0 else fix[up[j]].T @ (rest_pos[j] - rest_pos[up[j]]) for j in range(len(keep))]
    r = np.einsum('njab,jcb,jcd->njad', rot[1:, keep], rest_rot, fix)
    rest = [np.zeros(3)]
    for j in range(1, len(keep)):
        rest.append(rest[up[j]] + local[j])
    floor = min(rest[order.index('LeftToeBase')][1], rest[order.index('RightToeBase')][1])
    scale = HIPS_HEIGHT / -floor
    local = np.array(local) * scale
    hips = pos[1:, 0] * scale
    local[0] = (0, HIPS_HEIGHT, 0)

    def joints(rr, hh):
        out = np.zeros((len(rr), len(keep), 3))
        out[:, 0] = hh
        for j in range(1, len(keep)):
            out[:, j] = out[:, up[j]] + rr[:, up[j]] @ local[j]
        return out

    # The stretch whose end fits its start best (pose and speed, seen from the hips), that travels
    # little and does not stand around.
    yaw = heading(r[:, 0])
    flat = turn('Y', -yaw)
    p = np.einsum('nab,njb->nja', flat, joints(r, hips * (0, 1, 0)))
    v = np.gradient(p, 1 / FPS, axis=0)
    pace = np.linalg.norm(v, axis=-1).mean(-1)
    # Capture errors: a knee or elbow that is somewhere else from one frame to the next.
    joint = [order.index(f'{side}{part}') for side in ('Left', 'Right') for part in ('Leg', 'ForeArm')]
    broken = np.append(0, np.cumsum((np.linalg.norm(np.diff(p[:, joint], axis=0), axis=-1) * FPS > 5).any(-1)))
    best = None
    for a in range(int(start[0] * FPS), int(min(start[1] * FPS, len(r) - BLEND) - length[0] * FPS) + 1, 2):
        for b in range(a + int(length[0] * FPS), int(min(a + length[1] * FPS, start[1] * FPS, len(r) - BLEND)) + 1, 2):
            if broken[min(b + BLEND, len(broken) - 1)] > broken[a]:
                continue
            gap = np.linalg.norm(p[a] - p[b], axis=-1).mean() + 0.1 * np.linalg.norm(v[a] - v[b], axis=-1).mean()
            turned = (yaw[b] - yaw[a] + np.pi) % (2 * np.pi) - np.pi
            drift = np.linalg.norm(hips[b, [0, 2]] - hips[a, [0, 2]]) / ((b - a) / FPS)
            spread = np.ptp(hips[a:b, [0, 2]], axis=0).max()
            score = gap + 0.5 * drift + tight * spread + 0.1 * abs(turned) - 0.1 * pace[a:b].mean()
            if best is None or score < best[0]:
                best = (score, a, b, gap, turned, drift)
    _, a, b, gap, turned, drift = best
    n = b - a
    # No net way and no net turn over a round; then the end goes over into the start.
    t = np.arange(n + BLEND) / n
    rr, hh = r[a:b + BLEND].copy(), hips[a:b + BLEND].copy()
    way = hips[b] - hips[a]
    hh -= t[:, None] * way * (1, 0, 1)
    centre = (hh[:n].max(0) + hh[:n].min(0)) / 2 * (1, 0, 1)
    hh -= centre
    spin = turn('Y', -t * turned)
    rr, hh = spin[:, None] @ rr, np.einsum('nab,nb->na', spin, hh)
    for i in range(BLEND):
        w = (i + 1) / (BLEND + 1)
        w = w * w * (3 - 2 * w)
        rr[i] = mix(rr[n + i], rr[i], w)
        hh[i] = hh[n + i] * (1 - w) + hh[i] * w
    rr, hh = rr[:n], hh[:n]
    # To the viewer (+Z), centred, feet on the ground.
    y = heading(rr[:, 0])
    front = turn('Y', np.array([-np.arctan2(np.sin(y).mean(), np.cos(y).mean())]))[0]
    rr, hh = front @ rr, hh @ front.T
    hh -= (hh.max(0) + hh.min(0)) / 2 * (1, 0, 1)
    # The pet's window ends right before its feet: never far in front of its place.
    hh[:, 2] -= max(0, hh[:, 2].max() - 0.05)
    at = joints(rr, hh)
    feet = at[:, [order.index('LeftToeBase'), order.index('RightToeBase')]]
    low = feet[..., 1].min(1)
    ground = low.min()
    hh[:, 1] -= ground
    planted = feet[..., 1] - ground < 0.02
    speed = np.linalg.norm(np.diff(feet, axis=0)[..., [0, 2]], axis=-1) * FPS
    slide = speed[planted[1:]].mean() if planted[1:].any() else 0
    print(f'{Path(path).stem} {a / FPS:.1f}-{b / FPS:.1f}s ({n / FPS:.1f}s) seam {gap:.3f} turned {np.degrees(turned):.0f} drift {drift:.2f} '
          f'span {np.ptp(hh[:, 0]):.2f}x{np.ptp(hh[:, 2]):.2f} facing +-{np.degrees(np.ptp(heading(rr[:, 0]))):.0f} slide {slide:.2f} low {low.min() - ground:.2f}')
    rel = np.stack([rr[:, j] if up[j] < 0 else np.swapaxes(rr[:, up[j]], 1, 2) @ rr[:, j] for j in range(len(keep))], 1)
    return order, up, local, rel, hh


def iter_parents(parents, j):
    while parents[j] >= 0:
        j = parents[j]
        yield j


def write(path, name, order, up, local, rel, hips):
    q = quats(rel)
    # Neighbouring frames on the same side, the round closed by its first frame.
    q, hips = np.concatenate([q, q[:1]]), np.concatenate([hips, hips[:1]])
    for i in range(1, len(q)):
        q[i] = np.where((q[i] * q[i - 1]).sum(-1, keepdims=True) < 0, -q[i], q[i])
    binary, views, accessors = bytearray(), [], []

    def add(values, kind, **extra):
        raw = values.astype('<f4').tobytes()
        views.append({'buffer': 0, 'byteOffset': len(binary), 'byteLength': len(raw)})
        binary.extend(raw)
        accessors.append({'bufferView': len(views) - 1, 'componentType': 5126, 'count': len(values), 'type': kind, **extra})
        return len(accessors) - 1

    times = np.arange(len(q)) / FPS
    t = add(times, 'SCALAR', min=[0.0], max=[float(np.float32(times[-1]))])
    samplers = [{'input': t, 'output': add(hips, 'VEC3'), 'interpolation': 'LINEAR'}]
    channels = [{'sampler': 0, 'target': {'node': 0, 'path': 'translation'}}]
    for j in range(len(order)):
        samplers.append({'input': t, 'output': add(q[:, j], 'VEC4'), 'interpolation': 'LINEAR'})
        channels.append({'sampler': j + 1, 'target': {'node': j, 'path': 'rotation'}})
    nodes = []
    for j, bone in enumerate(order):
        node = {'name': BONES[bone], 'translation': [round(float(x), 5) for x in local[j]]}
        children = [c for c in range(len(order)) if up[c] == j]
        nodes.append(node | ({'children': children} if children else {}))
    doc = {
        'asset': {'version': '2.0', 'generator': 'OtakuSoul cmu_to_vrma', 'copyright': 'Data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217'},
        'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': nodes,
        'animations': [{'name': name, 'samplers': samplers, 'channels': channels}],
        'accessors': accessors, 'bufferViews': views, 'buffers': [{'byteLength': len(binary)}],
        'extensionsUsed': ['VRMC_vrm_animation'],
        'extensions': {'VRMC_vrm_animation': {'specVersion': '1.0', 'humanoid': {'humanBones': {BONES[b]: {'node': j} for j, b in enumerate(order)}}}},
    }
    js = json.dumps(doc, separators=(',', ':')).encode()
    js += b' ' * (-len(js) % 4)
    total = 28 + len(js) + len(binary)
    Path(path).write_bytes(struct.pack('<4sII', b'glTF', 2, total) + struct.pack('<I4s', len(js), b'JSON') + js + struct.pack('<I4s', len(binary), b'BIN\0') + bytes(binary))


if __name__ == '__main__':
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    target.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[3:] or DANCES:
        trial, *how = DANCES[name]
        write(target / f'{name}.vrma', name, *dance(source / f'{trial}.bvh', *how))
