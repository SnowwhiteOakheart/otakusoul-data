"""Licence and gender of the figures made by Snowwhite Oakheart, written into the VRM files and the registry.

VRM 1.0 has no field for a figure's gender. It stands in `avatars_registry.json` (`gender`) and, so that copies keep
it as well, in the file under `asset.extras.otakusoul.gender`. Values: female, male, androgynous.

    python tools/avatar_license.py                 # all own figures of the registry + registry entries
    python tools/avatar_license.py --check         # only report what differs
    python tools/avatar_license.py --gender female --franchise "" file.vrm …   # files outside the registry

Only the JSON part of the GLB changes; geometry, textures and rig stay byte for byte the same.
"""
import argparse
import hashlib
import json
import os
import re
import struct
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, 'avatars_registry.json')
NAME = 'OtakuSoul Avatar License 1.0'
URL = 'https://github.com/SnowwhiteOakheart/otakusoul-data/blob/main/avatars/vrm/OTAKUSOUL-AVATAR-LICENSE.md'
AUTHOR = 'Snowwhite Oakheart'
GENDERS = ('female', 'male', 'androgynous')
PIAPRO = ('Hatsune Miku', 'Kagamine Rin', 'Megurine Luka')


def read_glb(path):
    """The JSON part and everything behind it."""
    with open(path, 'rb') as f:
        data = f.read()
    magic, version, _total = struct.unpack('<4sII', data[:12])
    length, kind = struct.unpack('<I4s', data[12:20])
    if magic != b'glTF' or version != 2 or kind != b'JSON':
        raise ValueError(f'{path}: keine GLB-Datei')
    return json.loads(data[20:20 + length]), data[20 + length:]


def write_glb(path, gltf, rest):
    body = json.dumps(gltf, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    body += b' ' * (-len(body) % 4)
    with open(path + '.part', 'wb') as f:
        f.write(struct.pack('<4sII', b'glTF', 2, 20 + len(body) + len(rest)))
        f.write(struct.pack('<I4s', len(body), b'JSON') + body + rest)
    os.replace(path + '.part', path)


def third_party(name, franchise):
    text = 'Created with VRoid Studio (pixiv Inc.) and Blender.'
    if franchise:
        text = (f'Unofficial fan model inspired by {franchise}. Character and trademark rights remain with their '
                f'respective owners. {text}')
    if name in PIAPRO:
        text += (' Character © Crypton Future Media, INC. www.piapro.net; the Piapro Character License '
                 '(https://piapro.net/intl/en_for_creators.html) takes precedence.')
    return text


def terms(name, franchise):
    return {
        'copyrightInformation': '© 2026 Snowwhite Oakheart. Nutzung nur in den veröffentlichten Apps von Snowwhite Oakheart '
                                '(OtakuSoul, OtakuSoul für Android, Nudgeling) / Use only in the apps published by '
                                f'Snowwhite Oakheart. {NAME}',
        'authors': [AUTHOR],
        'thirdPartyLicenses': third_party(name, franchise),
        'licenseUrl': 'https://vrm.dev/licenses/1.0/',
        'otherLicenseUrl': URL,
        'avatarPermission': 'onlySeparatelyLicensedPerson',
        'commercialUsage': 'personalNonProfit',
        'creditNotation': 'required',
        'allowRedistribution': False,
        'modification': 'prohibited',
    }


def stamp(path, franchise, gender, check=False):
    """Writes licence and gender into one file; True if something differed."""
    gltf, rest = read_glb(path)
    meta = gltf['extensions']['VRMC_vrm']['meta']
    if meta.get('authors') != [AUTHOR]:
        raise ValueError(f'{path}: Urheber {meta.get("authors")} – nicht von {AUTHOR}, bleibt unverändert')
    before = json.dumps(gltf, sort_keys=True)
    meta.update(terms(meta['name'], franchise))
    gltf['asset'].setdefault('extras', {}).setdefault('otakusoul', {})['gender'] = gender
    changed = json.dumps(gltf, sort_keys=True) != before
    if changed and not check:
        write_glb(path, gltf, rest)
    return changed


def franchise_of(entry):
    """The work a fan figure belongs to, from its note; empty for original figures."""
    note = entry.get('license_note', '')
    found = re.match(r'Inoffizielles Fan-Modell zu (.+?) \(keine offizielle', note)
    if found:
        return found.group(1)
    if 'World-of-Warcraft' in note:
        return 'World of Warcraft'
    if note:
        raise ValueError(f'{entry["id"]}: Vorbild in license_note nicht erkannt')
    return ''


def committed_sha(name):
    """SHA-256 of the model as last committed, None for a new one."""
    blob = subprocess.run(['git', '-C', ROOT, 'cat-file', '-p', f'HEAD:avatars/vrm/{name}'], capture_output=True)
    return hashlib.sha256(blob.stdout).hexdigest() if blob.returncode == 0 else None


def own(entry):
    return entry.get('author') == AUTHOR and entry.get('kind') == 'vrm'


def update_registry(check):
    with open(REGISTRY, encoding='utf-8') as f:
        registry = json.load(f)
    differs = 0
    for entry in filter(own, registry['avatars']):
        if entry.get('gender') not in GENDERS:
            raise ValueError(f'{entry["id"]}: gender fehlt ({", ".join(GENDERS)})')
        before = json.dumps(entry)
        entry['license'], entry['license_url'] = NAME, URL
        file = entry['files'][0]
        path = os.path.join(ROOT, 'avatars', 'vrm', file['path'])
        if stamp(path, franchise_of(entry), entry['gender'], check):
            differs += 1
            print('Datei  ', file['path'])
        with open(path, 'rb') as f:
            data = f.read()
        digest = hashlib.sha256(data).hexdigest()
        if digest != file['sha256']:
            file['sha256'], file['size_bytes'] = digest, len(data)
            # The committed version may be replaced in the app (avatar_hub.rs).
            old = committed_sha(file['path'])
            if old and old != digest:
                file['replaces_sha256'] = old
        if json.dumps(entry) != before:
            differs += 1
            print('Eintrag', entry['id'])
    if differs and not check:
        with open(REGISTRY, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(registry, f, ensure_ascii=False, indent=2)
            f.write('\n')
    return differs


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('files', nargs='*')
    parser.add_argument('--gender', choices=GENDERS)
    parser.add_argument('--franchise', default='')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.files:
        if not args.gender:
            parser.error('--gender fehlt')
        differs = sum(stamp(path, args.franchise, args.gender, args.check) for path in args.files)
    else:
        differs = update_registry(args.check)
    print(f'{differs} Abweichungen' + ('' if args.check else ' behoben'))
    return 1 if args.check and differs else 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
