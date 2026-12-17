# AI.md – Wegweiser für dieses Inhaltsrepository

Dieses Dokument ist der verbindliche Leitfaden für `SnowwhiteOakheart/otakusoul-data`, das separate Inhaltsrepository von OtakuSoul. Es enthält Daten und Bilder, keinen App-Code. Eine tokensparende Schnellreferenz aller Charaktere, Stages, Lorebooks und Validierungs-Checks bietet [`CONTENT_INDEX.md`](CONTENT_INDEX.md) – schlage hier in `AI.md` gezielt die jeweiligen Themenabschnitte nach. Keine Inhalte in eine lokale App-Installation importieren, sofern nicht ausdrücklich beauftragt.

## Zusammenarbeit und Veröffentlichung

- Mit dem Nutzer auf Deutsch kommunizieren; thematische Commit-Beschreibungen auf Deutsch.
- Bestehende Nutzeränderungen vorab mit `git status` prüfen. Nur beauftragte Änderungen committen; parallel entstandene Änderungen nicht beiläufig aufnehmen.
- Beauftragte, erfolgreich geprüfte Arbeit immer selbstständig auf `main` committen und sofort nach GitHub pushen; keine erneute Rückfrage. Der Nutzer hat diese dauerhafte Freigabe am 18.10.2026 ausdrücklich bestätigt. Nach jedem fertiggestellten Charakter: prüfen, `ROADMAP.md` aktualisieren, committen und sofort pushen. Fremde Änderungen bleiben ausgeschlossen.
- Nur `ROADMAP.md` pflegen; keine zweite Roadmap erzeugen. Die öffentliche `README.md` ausschließlich auf Englisch als Übersicht des aktuellen Bestands pflegen; keine Sprachduplikate oder datierten Neuigkeiten-Abschnitte ergänzen. Die vier Inhaltssprachen der Karten, Szenen und Lorebooks bleiben bestehen.
- Keine Maschinenpfade, Geheimnisse, virtuellen Umgebungen, Caches, temporären Kontaktbögen oder einmaligen Migrationsskripte einchecken.
- Bestehende öffentliche Pfade nicht ohne Prüfung aller Registry- und Kartenverweise umbenennen. Groß-/Kleinschreibung beachten.

## Verzeichnisstruktur

```text
README.md                       englische Bestandsübersicht, Katalog und Lizenzhinweise
AI.md                           dieser verbindliche Wegweiser
AGENTS.md / CLAUDE.md            Verweise auf CONTENT_INDEX.md und AI.md
CONTENT_INDEX.md                tokensparende Inhalts- und Architekturreferenz für Agenten
LICENSE                         Rechte- und Nutzungshinweise
ROADMAP.md                      Arbeitsstand, einzige Roadmap
soul_registry.json              Charakterindex
cards_gateway/*.png             eigenständige Hub-Karten
lorebooks_registry.json          Lorebook-Index
lorebooks_gateway/*.json         veröffentlichte Lorebooks
stages_registry.json             Szenenindex
collections_registry.json        Sammlungen: Lorebooks, Szenen und Figuren einer Geschichte
stages_gateway/*.json            veröffentlichte Szenen
recommended_models.json         Startmodelle für den Einrichtungsassistenten, keine Modellgewichte
recommended_models_mobile.json  Modell-Katalog der Android-App (OtakuSoul-Android), keine Modellgewichte
inochi2d_registry.json          Inochi2D-Puppen zum Laden (nur Quelle + SHA-256, keine Modelldateien)
motion_packs_registry.json      Bewegungspakete (VRMA) zum Laden, Dateien in avatars/motions/ (SHA-256)
accessories_registry.json       Zubehör (GLB, Halo, Hut …) fürs Desktop-Pet, Dateien in avatars/accessories/ (SHA-256)
games_registry.json             Minispiele (JavaScript für die Sandbox der App), Dateien in games/ (SHA-256, LF-Zeilenenden)
avatars_registry.json           Hub-Kategorie „Avatare“: VRM- und Live2D-Modelle (Dateien + SHA-256 oder Link zur Quellseite)
locales/de.json / ru.json        Spieltexte der App (Schlüssel = englischer Text)
locales/ui_registry.json         Index der Oberflächensprachen (id, Name, version)
locales/ui/<kürzel>.json         Oberflächensprachen der App (Schlüssel wie im App-Code)
avatars/                        zusätzliche Avatar-Dateien
avatars/vrm/lizenzen.txt         Herkunft und Bedingungen der VRM-Modelle
avatars/live2d/                  Live2D-Modelle (Mao Pro, Shizuku) mit lizenzen.txt
avatars/motions/                 Bewegungen (VRMA) der Bewegungspakete mit lizenzen.txt
avatars/accessories/             Zubehör (GLB), erzeugt von tools/make_accessories.py, mit lizenzen.txt
presets/<paket>/                 zusammengehörige Inhalte
  <figur>.json / <figur>.png     Profil und eingebettete PNG-Karte
  expressions/<figur>/          Emotionsbilder und Promptnachweise
  backgrounds/                  optionale Szenenhintergründe
  scenes/ / lorebooks/          optional, entsprechend vorhandenem Paket
  README.md                     Paketbeschreibung
  image_prompts.json            oder bestehende Promptdokumentation
tools/                          wiederverwendbare lokale Wartungswerkzeuge
```

Neue Paketnamen in `kebab-case`, neue Figuren-IDs in `snake_case`, ASCII ohne Leerzeichen. Vorhandene Dateinamen und Formate bleiben kompatibel. Gateway-Dateien sind bewusst eigene Varianten: relative Preset-Pfade werden dort durch öffentliche URLs ersetzt. Nicht als vermeintliche Duplikate entfernen. Auch Bildprompts, Herkunftshinweise und vorhandene Lizenztexte behalten.

Die vier neueren Kampagnenpakete haben Hintergründe und Charakterkarten im Paket, ihre Szenen und Lorebooks liegen in den Gateway-Verzeichnissen. Keine leeren Unterverzeichnisse zur optischen Vereinheitlichung anlegen.

## Charakterkarten und Übersetzungen

- Character Card V2: JSON mit `spec: "chara_card_v2"`, `spec_version: "2.0"` und `data`.
- Profiltexte: `name`, `description`, `personality`, `scenario`, `first_mes`, `mes_example`, `system_prompt`, `post_history_instructions`, `creator_notes`.
- Zusätzlich `alternate_greetings`, `tags` und bestehende Metadaten erhalten. Bei neuen vollständigen Profilen mindestens zwei alternative Begrüßungen und drei aussagekräftige Dialogbeispiele liefern; Rollen, Beziehungen und Gesprächsstil konsistent halten.
- Alle nutzerseitigen Profiltexte, Begrüßungen, Beispiele, Titel und Tags in DE, EN, RU und JA pflegen (Japanisch ist seit 21.10.2026 mitgelieferte Sprache; `validate_content.py` prüft alle vier). Ausgangstexte stehen direkt in `data`; `data.extensions.otakusoul_i18n.source_language` benennt ihre Sprache, `translations` enthält die anderen Sprachobjekte. Übersetzungen nachtragen mit `tools/set_card_translations.py` (schreibt JSON, Preset- und Gateway-PNG gleichzeitig). Bestehende Karten können eine englische Ausgangssprache haben; nicht pauschal Deutsch erzwingen.
- Platzhalter wie `{{char}}`, `{{user}}` und `{{original}}` unverändert erhalten. IDs, URLs, Dateipfade und technische Emotionsschlüssel nicht übersetzen.
- Erweiterungen über vorhandene `custom_*`-Schlüssel pflegen; keine neuen `sow_*`-Schlüssel erzeugen.
- Stimme: `data.extensions.otakusoul_voice.description` – eine englische Stimmbeschreibung (Geschlecht, Alter, Klangfarbe, Tempo, Sprechweise) für Qwen3-TTS VoiceDesign und OpenAI-Sprachausgabe; nicht übersetzen. Jede Karte trägt eine; neue Figuren bekommen sie gleich mit. Gesetzt mit `tools/set_card_voices.py` (hält JSON, Preset- und Gateway-PNG synchron).
- Desktop-Pet: `extensions.otakusoul_pet` – wer die Figur am Desktop ist: `nature` in ganzen Prozenten (`curious` neugierig, `lazy` gemütlich, `playful` verspielt, `cuddly` anhänglich, `shy` schüchtern; zusammen 100, meist zwei davon), `favorite` und `disliked` aus `apple`, `cake`, `onigiri`, `tea`. Nach der Persönlichkeit vergeben, nicht übersetzen; neue Figuren bekommen es gleich mit (ohne Eintrag liest die App das Wesen aus dem Text). Setzen mit `tools/set_card_pets.py` (`--check` prüft nur, `--bump` erhöht die Registry-Revisionen, `--root` für den 18+-Hub).
- Musik: `extensions.otakusoul_music` (Englisch, nicht übersetzen; Schema in `docs/stage_music.md` der App). Szenen tragen `set` (eine Sammlung = ein Set, die Sammlungs-ID), `style` und `moods.<stimmung>` mit ACE-Step-`caption` (optional `lyrics` + `vocal_language` für leisen Gesang, `bpm`, `duration`, `count`); Lorebooks die Klangwelt `style`, Karten ein Leitmotiv `theme` (optional `moods`). Alle Szenen einer Sammlung haben denselben Abschnitt. Gepflegt in `tools/music_settings.json`, geschrieben mit `tools/set_music.py` (Szenen nach Titel, Lorebooks nach Name, Karten nach `data.name`: JSON, Preset- und Gateway-PNG; erhöht `revision`/`updated` der geänderten Registry-Einträge selbst). Neue Szenen, Lorebooks und Figuren dort eintragen; Captions beschreiben nur Musik, auch bei 18+-Inhalten nicht explizit. Fertige Titel liegen unter `music/<set>/<stimmung>/` und werden in `tracks` der Szenen eingetragen (Pfad + SHA-256).
- PNG-Karten tragen dasselbe vollständige JSON als Base64-kodiertes UTF-8-JSON im PNG-`tEXt`-Eintrag `chara`. Nach Textänderungen immer JSON und eingebettete PNG-Definition synchronisieren.
- Preset-PNG muss mit der zugehörigen JSON-Karte übereinstimmen. Gateway-PNG muss alle Profiltexte und Übersetzungen erhalten; nur benötigte Bildpfade auf öffentliche Repository-URLs umstellen.

## Bilder und Herkunft

Neue Standardporträts: PNG, 700×937 Pixel. Expressions: WebP, 640×800 Pixel. Basissatz: `neutral`, `happy`, `relaxed`, `surprised`, `angry`, `sad`. Die App unterstützt zusätzlich `blush`, `teasing`, `fear`, `disgust`, `crying`, `seductive`, `aroused`, `ecstasy`, `afterglow` (15 Bildslots insgesamt; `PORTRAIT_MOODS` und `EXTRA_PORTRAITS` im App-Code). Bei ausdrücklich vollständigen neuen Serien alle aktuellen Slots berücksichtigen; bestehende Sechser-Sätze bleiben kompatibel. Darstellungen bleiben altersgerecht und im SFW-Rahmen des Repositorys; technische Romance-Schlüssel benötigen eine dokumentierte nichtsexuelle Interpretation. Bestehende abweichende Altformate nicht ungefragt neu skalieren.

Expressions unter `presets/<paket>/expressions/<figur>/<emotion>.webp` ablegen. `data.extensions.expressions` ordnet die jeweils vorhandenen Emotionsschlüssel den Bildern zu. Preset-Pfade sind relativ zum Paket; Gateway-Pfade verwenden `https://raw.githubusercontent.com/SnowwhiteOakheart/otakusoul-data/main/…`.

Bilder mit dem verfügbaren Bildgenerierungswerkzeug erstellen. Für Emotionsvarianten das zugehörige Porträt als Referenz verwenden: gleiche Identität, Frisur, Kleidung und Stil; erkennbare unterschiedliche Gesichtsausdrücke. Keine Kopien eines Bildes als verschiedene Emotionen ausgeben. Minderjährige Figuren altersgerecht darstellen.

Generierungswerkzeug, Prompts, Referenzpfade und Nachbearbeitung dokumentieren; keine absoluten Entwicklerpfade speichern. Metadatenänderungen sollen vorhandene Porträtpixel erhalten. Fanart und KI-Herkunft transparent benennen. Fremde Werke, Modelle und deren Lizenz-/Quellenhinweise nicht durch eine allgemeine Eigenlizenz ersetzen; `LICENSE` beachten.

## Registries, Szenen und Lorebooks

Registries sind JSON-Objekte mit `version` und der entsprechenden Liste:

- `soul_registry.json`: `characters`; Einträge mit `name`, `author`, `download_url`.
- `lorebooks_registry.json`: `lorebooks`; Einträge mit `name`, `author`, `description`, `entry_count`, `download_url`.
- `stages_registry.json`: `scenes`; Einträge mit `id`, `title`, `author`, `description`, `starting_location`, `download_url`.
- `collections_registry.json`: `collections`; Einträge mit `id`, `title`, `author`, `description`, `cover_url` (Titelbild, 960×540 WebP unter `presets/<paket>/cover.webp`, als zusammenhängendes Keyvisual mit Paketfiguren und einem passenden Story-Schauplatz; Generierungsnachweis in `cover_prompt.json`), `lorebooks` (Registry-Namen), `scenes` (Registry-IDs), `characters` (Registry-Namen), `revision`, `updated`, optional `translations` (`title`, `description`, von Hand gepflegt). Der Hub zeigt die Lorebooks und Szenen einer Sammlung als eine Karte; „Alles installieren“ lädt auch die Figuren. Neue Szenen oder Lorebooks einer Geschichte hier mit eintragen; `validate_content.py` meldet fehlende Verweise als Fehler und Mitspieler einer Szene, die in `characters` fehlen, als Warnung. Ein Eintrag darf in mehreren Sammlungen stehen.
- Szenen- und Lorebook-Einträge tragen optional `translations` (`{"en": {"title": …, "description": …}}`); die App zeigt die Hub-Liste damit in der Oberflächensprache. Gepflegt wird das mit `tools/validate_content.py --sync-registry`, nicht von Hand.
- Jeder Registry-Eintrag trägt `revision` (Ganzzahl ab 1) und `updated` (Datum `JJJJ-MM-TT`). Die App vergleicht die Revision
  mit der installierten Kopie und bietet „Aktualisieren“ an. **Bei jeder inhaltlichen Änderung einer Karte, eines Lorebooks
  oder einer Szene die `revision` des Eintrags um 1 erhöhen und `updated` setzen** (reine Formatierung zählt nicht).
  Szenen behalten beim Update ihren Spielstand, Karten werden ersetzt (alte Fassung in den Papierkorb), lokal veränderte
  Lorebooks bleiben als Kopie erhalten. Die Registry-`id` einer Szene bzw. der Name einer Karte/eines Lorebooks ist der
  Schlüssel für Updates und darf nicht geändert werden.

Vorhandene zusätzliche Felder erhalten (Ausnahme: die unten genannten veralteten Felder). Jeder Download-Link muss auf eine vorhandene, eingecheckte Datei zeigen. Keine doppelten Einträge oder IDs. Keine lokalen Dateisystempfade in Registries.

Neue Szenen/Lorebooks nach einem bestehenden vollständigen Beispiel desselben Pakets erstellen. Figurenbezüge und Bildpfade tatsächlich prüfen.

### Szenen (`stages_gateway/*.json`)

- Felder: `title`, `description`, `world_context`, `starting_location`, `time_of_day`, `opening_narration`, `first_message`,
  `party` (Figurennamen wie in `soul_registry.json`), `gm_tone`, `narrator_style`, `persona`, `lorebook`, optional
  `solo_mode`, `max_actor_depth`, `dice_rolls_enabled`, `starting_bg`, `starting_ambient` (`"None"` = Stille), `lock_bg`,
  `disable_ambient`. Die `id` vergibt die App beim Import (`hub_<registry-id>`).
- `persona`: Name, mit dem die Figuren den Spieler ansprechen (z. B. eine feste Hauptfigur der Geschichte). Leer = die
  aktive Persona des Nutzers. Nie einen Platzhalter wie `"None"` eintragen – die App würde ihn als Namen verwenden.
- `lorebook`: Liste von Lorebook-Namen in der Ausgangssprache des Lorebooks (Feld `name`, nicht die Übersetzung).
- Übersetzt werden in `extensions.otakusoul_i18n.translations.<sprache>` genau diese Felder: `title`, `description`,
  `world_context`, `starting_location`, `time_of_day`, `opening_narration`, `first_message`, `gm_tone`, `narrator_style`.
- Hintergründe: `starting_bg` ist der Dateiname. Damit die App die Bilder beim Hub-Import mitlädt, listet
  `extensions.otakusoul_assets.backgrounds` sie als `[{ "file": "<datei>", "path": "presets/<paket>/backgrounds/<datei>" }]`
  (Startbild zuerst, dann die übrigen Bilder des Pakets, zwischen denen der Spielleiter wechseln kann). Nur PNG/JPG/WebP,
  `path` relativ zum Repository unter `presets/`, ohne `..`; vorhandene Dateien überschreibt die App nicht.
- 5e-Regeln (optional): `rules` mit `ruleset: "5e"`, `hero_classes` (Figur → Klasse), `control_companions`,
  `heroic_death`, `map_id`, `goals`, `next_scene`. Monster, Zauber, Karten und Klassen müssen in der jeweiligen App-Version
  existieren (SRD-Daten im App-Repository unter `presets/srd5/`); ohne Prüfung keine 5e-Szenen veröffentlichen.
- Story-Daten für die Story-Galerie (ab OtakuSoul 0.5): `extensions.otakusoul_story` mit `genre` (`fantasy`, `adventure`,
  `slice_of_life`, `comedy`, `romance`, `mystery`, `scifi`, `horror`), `minutes` (typische Spieldauer), `difficulty`
  (`easy`/`medium`/`hard`), `notes` (Inhaltshinweise: `mild_danger`, `mild_violence`, `action`, `spooky`, `suspense`,
  `flirting`, `romance`, `dark_themes`, `death`), `beginner` (für Einsteiger empfohlen, z. B. erste Episode) und `choices` =
  je Sprache (`de`, `en`, `ru`, `ja`) drei Startvorschläge `{text, badge, action_type}` (`action_type` `say`/`do`, `badge`
  optional eine Fertigkeit wie „Wahrnehmung“).
- Veraltet und zu entfernen: `conversation_method` (die App wählt das Modell selbst).

### Lorebooks (`lorebooks_gateway/*.json`)

Format der App (`LorebookEntry` in `src-tauri/src/modules/lorebook.rs`):

- Buch: `name`, `description`, `scan_depth` (wie viele letzte Nachrichten durchsucht werden, Standard 5), optional
  `is_global`, `entries`, `extensions.otakusoul_i18n` (übersetzt `name`, `description`). Keine `id` – die vergibt der Import.
- Eintrag: `uid` (eindeutige Ganzzahl im Buch), `name`, `key` (Schlüsselwörter), optional `secondary_keys`, `exclude_key`
  (verhindert das Auslösen), `regex_keys`, `content`, `trigger_type`, `probability` (0–100), optional `priority` (höher =
  früher, Standard 10), `enabled`, `injection_behavior` (`passive` = Weltwissen, `active` = Anweisung an das Modell),
  optional `case_sensitive`, `match_whole_words`, `chain_requires` / `chain_activates` (UIDs als Text, z. B. `["4"]`),
  `tension_threshold`, `extensions.otakusoul_i18n` (übersetzt `name`, `content`, `key`).
- `trigger_type`: `keyword` (Schlüsselwort im Verlauf), `regex`, `always_on` (immer, mit `probability` als Zufall),
  `tension` (ab `tension_threshold` Szenenspannung). Ein Folge-Eintrag, der nur zusammen mit einem anderen erscheinen soll,
  ist `always_on` mit `chain_requires`.
- Alte Soul-of-Waifu-Felder wertet die App nicht aus; nicht mehr verwenden: `n_depth` (→ `scan_depth`), `depends_on`
  (→ `chain_requires`), `sticky`, `cooldown`, `delay`, `chain_delay`, `min_msg`/`max_msg`, `semantic_trigger`, Trigger
  `semantic`/`range` (→ `keyword`), `random` (→ `always_on`), `chain` (→ `always_on` + `chain_requires`), `sow_*`-Erweiterungen.
  Die App wandelt solche Dateien beim Import zwar um, im Repository steht nur das App-Format.
- Lorebooks müssen vollständige Einträge enthalten; `entry_count` muss zur veröffentlichten Datei passen.

### Spieltexte (`locales/`)

`locales/de.json` und `ru.json` übersetzen Texte, die die App selbst in Geschichten schreibt (`ContentLang::t`). Schlüssel ist
der englische Text aus dem App-Code, Platzhalter wie `{name}` bleiben erhalten. Die App lädt die Dateien beim Start nach;
neue Texte zuerst im App-Code anlegen und hier in beiden Sprachen ergänzen.

### Oberflächensprachen (`locales/ui/`, `locales/ui_registry.json`)

Menüs, Knöpfe und Meldungen der App, eine Datei je Sprache: flache `"schlüssel": "text"`-Paare plus `__meta`
(`name`, `englishName`, `author`, `version`, optional `fallback`, z. B. `"en"`). Der Dateiname ist das Sprachkürzel
(`pl.json`, `pt-BR.json`). Platzhalter wie `{{name}}` exakt übernehmen; Referenz ist `de.json` der App
(`presets/locales/ui/de.json`), prüfbar mit `npm run i18n:check -- datei.json` im App-Repository. Fehlende Schlüssel
zeigt die App in der Rückfallsprache.

- Die App lädt beim Start `ui_registry.json` und jede gelistete Sprache, deren `version` sich gegenüber dem letzten Download
  geändert hat (nach `<Daten>/locales/ui-hub/`); nicht mehr gelistete Sprachen entfernt sie wieder.
- Eine Sprache, die die App selbst mitbringt (`de`, `en`, `ru`, `ja`), übernimmt die Datei von hier nur bei **höherer** `version`
  als die mitgelieferte – so lassen sich Texte zwischen Releases korrigieren, ohne neue Schlüssel älterer Kopien zu verlieren.
- Neue Sprache oder Korrektur: Datei anlegen/ändern, `__meta.version` erhöhen und denselben Wert in `ui_registry.json` eintragen
  (`id`, `name`, `english_name`, `version`). Eigene Dateien der Nutzer (`<Daten>/locales/ui/`) haben immer Vorrang.

### Inochi2D-Puppen (`inochi2d_registry.json`)

Puppen (`.inp`/`.inx`), die die App in der Avatar-Bibliothek zum Laden anbietet. Wie beim Modellkatalog bringt die App eine
Kopie mit (`presets/inochi2d_registry.json` im App-Repository) und lädt beim Start diese Datei; es gilt die höhere `version`.

- Eintrag: `id` (Dateiname, unter dem die Puppe gespeichert wird; Charakterkarten nennen ihn in `custom_inochi2d`), `name`,
  `author`, `license` (+ optional `license_url`), `url` (https, direkt zur Datei an der Quelle), `sha256` (64 Kleinbuchstaben-Hex),
  `size_bytes`, `nsfw` (nur mit 18+-Freigabe sichtbar), `description` mit `de`, `en`, `ru`, `ja`.
- Keine Puppendateien ins Repository; nur weiterverteilbare Lizenzen eintragen und Namensnennung im Eintrag führen.
- Nennt eine Hub-Karte eine Puppe aus dieser Liste, bietet der Chat an, sie zu laden.
- Die App überspringt Einträge mit Pfad im Namen, ohne https oder mit fehlerhafter SHA-256; `tools/validate_content.py` prüft mit.


### Live2D-Modelle (`avatars/live2d/`)

Live2D Cubism-Modelle (`.moc3`, `.model3.json`), bereitgestellt unter dem **Live2D Free Material License Agreement**.
- `mao_pro/`: Niziiro Mao (PRO-Version) von Live2D Inc. (BlendShapes, Screen/Multiply-Effekte, VTuber-Preset).
- `shizuku/`: Shizuku PRO von Live2D Inc. (Schul- und Alltagsmädchen; Name/Setting laut Lizenz unverändert).
- Details, Urheber und die vorgeschriebene Copyright-Notiz sind in `avatars/live2d/lizenzen.txt` hinterlegt.

### Avatare im Hub (`avatars_registry.json`)

Die Hub-Kategorie „Avatare“ der App zeigt diese Einträge zusammen mit den Inochi2D-Puppen aus `inochi2d_registry.json`. Die App
bringt eine Kopie mit (`presets/avatars_registry.json`) und lädt beim Start diese Datei; es gilt die höhere `version`.

- Eintrag: `id` (Kleinbuchstaben, Ziffern, `-`), `kind` (`vrm` oder `live2d`), `name`, `author`, `license` (+ `license_url`,
  `license_note` für Pflicht-Hinweise wie bei Live2D-Beispieldaten, `source_url`), `nsfw`, `description` mit `de`, `en`, `ru`, `ja`.
- Ladbar: `files` mit `path` (relativ zum Modellordner der Art, z. B. `mao_pro/mao_pro.moc3`), `url` (https), `sha256`,
  `size_bytes`, und `entry` (die Datei, die die App öffnet: `.vrm` oder `.model3.json`). Dateien hier im Repository: die
  Prüfsumme gilt für den eingecheckten Inhalt (Zeilenenden!); VRMs möglichst direkt von der Quelle (z. B. vrm-c auf GitHub).
- Nur verlinkt (keine Weitergabe erlaubt, z. B. VRoid Hub): `files` leer, `page_url` auf die Download-Seite.
- `tools/validate_content.py` prüft Pfade, Prüfsummen und Größen der Dateien in diesem Repository.

### Sprechende Porträts (Release `talking-head-anime-3`, `avatars/talking_portrait/`)

Talking Head Anime 3 (CC BY 4.0, Pramook Khungurn) liegt als ONNX-Datei im GitHub-Release `talking-head-anime-3`
(zu groß fürs Repository); die App lädt sie zusammen mit `isnetis.onnx` (anime-seg, Apache-2.0, direkt von Hugging Face) und
prüft beide per SHA-256 (`talking_portrait.rs`). Umwandlung mit `tools/tha3_to_onnx.py`; Herkunft, Lizenz und Prüfsumme in
`avatars/talking_portrait/lizenzen.txt`. Bei einer neuen Fassung: neues Release-Asset, URL/SHA-256/Größe in der App anpassen.

### Bewegungspakete (`motion_packs_registry.json`, `avatars/motions/`)

Fertige Körperbewegungen (VRMA, `VRMC_vrm_animation` 1.0) für 3D-Avatare und das Desktop-Pet. Die App bringt eine Kopie der
Registry mit (`presets/motion_packs_registry.json`) und lädt beim Start diese Datei; es gilt die höhere `version`.

- Paket: `id`, `name`, `author`, `license` (+ `license_url`, `source_url`), `description` mit `de`, `en`, `ru`, `ja`, `files`.
- Datei: `file` (Dateiname `.vrma` im Animationsordner der App), `url` (https), `sha256`, `size_bytes`, `role` (Verwendung:
  `idle`, `walk`, `sit`, `talk`, `dance`, `fall`, `sleep`, `jump`, `land`, `yawn`, `greeting`, `nod`, Gefühle …).
- Nur Bewegungen mit Weitergabe-Lizenz (z. B. CC0) ins Repository legen; Herkunft und Bearbeitung in `avatars/motions/lizenzen.txt`.
  Mixamo-Bewegungen dürfen nicht als Dateien weitergegeben werden.
- `tools/ual_to_vrma.py` wandelt Clips der Quaternius Universal Animation Library (CC0) in VRMA um; nach einer Änderung
  `sha256`/`size_bytes` neu eintragen und `version` erhöhen. `tools/validate_content.py` prüft Datei, Prüfsumme und Größe.

### Modelle (`recommended_models.json`)

Startmodelle, die der Einrichtungsassistent der App anbietet. Die App bringt eine Kopie mit (`presets/recommended_models.json`
im App-Repository) und lädt beim Start diese Datei; es gilt die höhere `version`. Neue Empfehlungen also hier eintragen und
`version` erhöhen (`last_updated` setzen); bei einem App-Release die mitgelieferte Kopie angleichen.

- Eintrag: `id` (eindeutig), `name`, `hf_id` (`besitzer/repo` auf Hugging Face), `file` (`.gguf` im Repo-Hauptzweig),
  `size_bytes`, `sha256` (der Datei laut Hugging Face), `license` (SPDX-Kennung bzw. Lizenzname wie `llama3.3`, `gemma`,
  `nvidia-open-model-license`; ohne Angabe beim Autor `unknown`), `quantization`, `runtime` (`standard` oder `prism` für
  PrismML-Dateien wie PQ2_0), `vram_mb` (Grafikspeicher samt Start-Kontext, möglichst mit `gpu_e2e llm` gemessen), optional
  `preferred` (wird empfohlen, sobald es passt), `description` mit `de`, `en`, `ru`.
- Lizenzen: Nur Modelle, die sich **ohne Login** laden lassen (nicht „gated“). Freie Lizenzen (Apache-2.0, MIT, BSD) brauchen
  nichts weiter. Jede andere Lizenz (Llama, Gemma, NVIDIA, nicht-kommerziell, keine Angabe) ist erlaubt, braucht aber
  `license_note` mit `de`, `en`, `ru` (ein Satz, was sie einschränkt) und optional `license_url` (sonst die Modellseite). Die
  App kennzeichnet solche Modelle und empfiehlt automatisch nur frei lizenzierte.
- Die App überspringt Einträge mit fehlerhafter SHA-256, Pfadangaben im Dateinamen, leerer Lizenz oder unbekannter Laufzeit.
  Bleibt nichts übrig, nutzt sie ihre Kopie.
- Empfehlung: das `preferred`-Modell, wenn es in Grafikspeicher − `desktop_reserve_mb` passt, sonst das größte passende –
  jeweils nur unter frei lizenzierten.
- Keine Modellgewichte im Repository. Größe und SHA-256 vor dem Eintragen an der Quelle prüfen; `tools/validate_content.py`
  prüft den Katalog mit.

### Handy-Modelle (`recommended_models_mobile.json`)

Modell-Katalog der Android-App (Repository `OtakuSoul-Android`). Die App bringt eine Kopie mit
(`engine/llamacpp/src/main/assets/models_catalog.json`) und lädt beim Start diese Datei; es gilt die höhere `version`
(eine ganze Zahl). Neue Einträge hier eintragen, `version` erhöhen und `last_updated` setzen; beim App-Release die
mitgelieferte Kopie angleichen.

- Eintrag wie bei `recommended_models.json` (`id`, `name`, `hf_id`, `file`, `size_bytes`, `sha256`, `license`,
  `quantization`, `description` mit `de`, `en`, `ru`, `ja`), dazu `min_ram_gb` (Arbeitsspeicher des Handys), `context_tokens`
  (Kontext beim Laden, Standard 8192), optional `recommended` und `chat_format`: `gemma4`, `chatml`, `chatml_nothink`
  (ChatML mit leerem Denkblock, z. B. Qwen3.5 ohne Denkphase) oder `native` (Vorlage aus dem GGUF). Ohne Jinja kennt
  llama.cpp neuere Vorlagen wie Gemma 4 nicht, deshalb braucht jedes Modell das passende Format.
- Q4_0 bevorzugen: ARM KleidiAI hat dafür schnelle Kernel (deutlich schnellerer Prefill als Q4_K_M).
- Gleiche Lizenzregeln wie beim Desktop-Katalog (ohne Login ladbar, sonst `license_note`). Die App verwirft die Datei,
  wenn ein Eintrag keine vollständige SHA-256, Größe oder Quelle hat, und nutzt dann ihre Kopie.

## Werkzeuge und Prüfungen

Python und Pillow werden nur für optionale Wartung benötigt. Abhängigkeit: `tools/requirements.txt`; virtuelle Umgebung außerhalb versionierter Inhalte bzw. unter ignoriertem `.venv/`.

```sh
python3 tools/validate_content.py
python3 tools/validate_aobane.py
python3 tools/package_campaign_expressions.py dungeon-meshi laios_touden
python3 tools/set_card_voices.py stimmen.json --check
python3 tools/set_card_pets.py wesen.json --check
python3 tools/set_music.py tools/music_settings.json --check
```

`validate_content.py` ist der allgemeine Validator: Karten (Pflichtfelder, Übersetzungen, Begrüßungen, Emotionsbilder, JSON = PNG-Payload), `cards_gateway/` (Namen, die sich nur in Groß-/Kleinschreibung unterscheiden, verwaiste Dateien), Registries (Pflichtfelder, Dubletten, Dateien, `entry_count`), Szenen (Mitspieler mit Karte – exakt oder Name vor der Klammer wie in der App –, Lorebooks, Hintergründe, Übersetzungen, Story-Daten, veraltete Felder) und Lorebooks (uid, Trigger, Ketten). Fehler beenden mit Exit-Code 1. `--sync-registry` übernimmt Titel/Beschreibung/Startort und deren Übersetzungen aus den Dateien in die Registries (`translations.<sprache>`, Lorebook-Name und Szenen-ID bleiben als Update-Schlüssel); nach jeder Text- oder Übersetzungsänderung ausführen. Die anderen beiden Befehle prüfen ausschließlich. `set_card_voices.py <datei.json>` schreibt Stimmbeschreibungen (`{"<Kartenname>": "<Beschreibung>"}`) in alle Karten dieses Namens – JSON, Preset- und Gateway-PNG; im PNG nur der `chara`/`ccv3`-Block, Bilddaten bleiben Byte für Byte; `--check` schreibt nichts. Danach die Registry-Revision der Karten erhöhen. Das zweite Werkzeug unterstützt die 16 Figuren der Pakete `dungeon-meshi`, `steins-gate`, `lycoris-recoil`, `sword-art-online` gemäß seiner `CAST`-Liste. Es ist kein allgemeiner Validator aller Karten.

Mit `--manifest <datei.json>` schreibt es neue Expressions, Kartenmetadaten und die Roadmap. Manifest: Liste mit je einem Eintrag pro Emotion; Feldschema vor Verwendung in `package()` prüfen. Vorhandene Bilder werden nicht überschrieben. Die Generierung erfolgt separat; das Werkzeug erzeugt selbst keine KI-Bilder.

Vor Veröffentlichung passend zum Umfang prüfen:

1. `python3 tools/validate_content.py` meldet keine Fehler (nach Textänderungen vorher `--sync-registry`).
2. PNG-Payloads entsprechen den JSON-Profilen; Gateway-Karten erhalten deren Inhalte.
3. Bildformat, Maße, tatsächlich unterschiedliche Emotionsbilder für alle beauftragten Slots und alle Pfade/URLs stimmen.
4. Registry-Verweise führen zu vorhandenen Dateien; entfernte Dateien werden nirgends mehr benötigt.
5. Dokumentationslinks funktionieren; README-Sprachen, Herkunftshinweise und Roadmap sind aktuell.
6. `git diff --check` besteht; Diff enthält ausschließlich beauftragte Änderungen. Anschließend thematisch committen und pushen.

Keine großen App-Testläufe für reine Inhalts-/Dokumentationsbereinigung. Keine Einmalskripte im Root sammeln: wiederverwendbare, dokumentierte Helfer gehören nach `tools/`, temporäre Migrationen außerhalb des Repositorys.

`tools/set_card_translations.py <datei.json>` schreibt Übersetzungen (`{"<Kartenname>": {"<sprache>": {Profilfelder …}}}`) in alle Karten dieses Namens – JSON, Preset- und Gateway-PNG, im PNG nur der `chara`/`ccv3`-Block; prüft Sprachcodes, Feldnamen und Platzhalter, `--check` schreibt nichts. Danach die Registry-Revision der Karten erhöhen.

`tools/add_expression_slots.py <generierungsmanifest.json>` ergänzt fehlende Slots bestehender Emotionssätze aus einem vollständigen Manifest. Es erzeugt selbst keine Bilder und verweigert Überschreiben. Neue vollständige Serien werden nur bei ausdrücklicher Beauftragung mit `allow_new_series: true` im Manifest angelegt; die frühere NTE-Ausnahme wurde durch den Nutzer am 19.10.2026 aufgehoben. Profiltexte, alte Emotionsdateien und Porträtpixel werden verglichen; Promptnachweise, Registry und Roadmap werden mitgeführt.

### Einreichungen aus der App (`tools/check_submission.py`, `.github/workflows/einreichung.yml`)

Die App speichert Beiträge als ZIP im Repo-Layout (`cards_gateway/<name>.png`, `stages_gateway/<name>.json` oder `lorebooks_gateway/<name>.json`, dazu `EINREICHUNG.json` mit Lizenz, Altersmarke, Prüfsummen und `README.txt`) und öffnet ein vorbefülltes Issue „Beitrag: …“. Der Workflow prüft jedes neue oder bearbeitete Issue mit diesem Titel (oder Label `einreichung`) und hält genau einen Ergebniskommentar aktuell. Geprüft werden: Archiv (höchstens 25 MB / 20 Dateien, nur erlaubte Pfade, keine Verknüpfungen), Manifest (Prüfsummen, Lizenz CC0/CC BY/CC BY-SA, Autor:in, richtiges Repository je Altersmarke), Inhalt (Karte im PNG, Szenen-Pflichtfelder bzw. Lorebook mit Name und Einträgen samt Text, `otakusoul_license`, `otakusoul_nsfw` passend zum Repository), keine Spuren des fremden Rechners (Laufwerks- und Benutzerpfade, `file://`) und keine `vroid:`-Verweise, keine Dubletten (Datei, Figurenname, Szenen-ID, Lorebook-Name) sowie die üblichen Regeln aus `validate_content.py`. Gefährten, die weder im Hub noch unter den Starterfiguren der App (`APP_STARTERS`) sind, ergeben nur einen Hinweis.

Das Paket wird nur gelesen, nie ausgeführt; der Issue-Text erreicht die Schritte nur über Umgebungsvariablen. Erst das Label `aufnehmen` (nur Maintainer können Labels setzen) übernimmt die Datei in Kleinbuchstaben, ergänzt den Registry-Eintrag (`revision: 1`), führt `validate_content.py --sync-registry` aus und legt den Branch `beitrag/issue-<n>` samt Pull Request an. Dürfen Actions keine Pull Requests anlegen (Einstellung „Allow GitHub Actions to create and approve pull requests“), steht im Issue ein Ein-Klick-Link. Rechte, Ton und Altersfreigabe prüft weiterhin ein Mensch vor dem Mergen. Lokal: `python3 tools/check_submission.py --zip paket.zip [--apply --issue <n>]`. Skript und Workflow sind in `otakusoul-data` und `otakusoul-data-nsfw` gleich; das Repository erkennt sich am Namen.
