# 📑 OtakuSoul Content Index & Architektur-Wegweiser

> **Zweck für AI-Agenten:** Dieses Dokument dient als tokensparende Schnellreferenz für den gesamten Inhaltsbestand (`otakusoul-data`) sowie für die Aufrufe und Validierungs-Checks in der OtakuSoul-App (`OtakuSoul`). Anstatt ~180 KB JSON-Dateien zu parsen, enthält dieser Index alle Verknüpfungen auf einen Blick.
>
> **Stand:** 93 Charaktere · 80 Soul Stages (Szenen) · 46 Lorebooks · 31 Presets (23 Sammlungen).

---

## 🏛️ Inhaltskatalog nach Universen & Kampagnen

### 1. Kampagnen-Pakete mit vollständigem Cast, Stages & Lorebooks

**Final Fantasy VII – Das Echo unter Midgar** (`presets/final-fantasy-vii`, Sammlung `final_fantasy_vii`): Tifa Lockhart, Aerith Gainsborough, Cloud Strife und Sephiroth; vier DE/EN/RU/JA-Karten mit je 15 eigenständigen SFW-Expressions und englischer Stimmbeschreibung. Stage `ff7_das_echo_unter_midgar` (ca. 90 Minuten, vier Akte, drei Enden); Lorebooks `ff7_world.json` (*Planet, Mako & Midgar*), `ff7_characters.json` (*Stimmen & Beziehungen*) und `ff7_echo.json` (*ECHO: Orte & Geheimnisse*), zusammen 16 Einträge. Zwei Hintergründe, Keyvisual-Titelbild, Promptnachweise und Herkunft im Paket. Alternative Midgar-Kontinuität mit lebender Aerith; Sephiroth bleibt ein feindlicher Projektionsgegner statt physisch mitreisender Begleiter. Narrative Regeln ohne 5e.

| Paket (`presets/<id>`) | Franchise | Charaktere (`soul_registry.json`) | Soul Stages / Episoden (`stages_gateway/*.json`) | Aktive Lorebooks (`lorebooks_gateway/*.json`) |
|---|---|---|---|---|
| `sakura-succubus-3` | Sakura Succubus 3 | `Ayu Ikue`, `Marina Wakatsuki`, `Cosmos`, `Hazel Williams`, `Hifumi Yamamoto`, `Yue`<br>*(Persona: Hiroki)* | `redaktionsschluss`<br>`der_wohltaetigkeitsball`<br>`wohnungskrieg`<br>`audienz_im_thronsaal`<br>`ein_tee_zu_zweit`<br>`matchball`<br>`hanami_live_ayu_cosmos`<br>`missing_mic_ayu_cosmos`<br>`ryokan_night_ayu_cosmos` (9; die letzten drei sind die früheren App-Starter-Geschichten) | • *Welt* (`sakura_succubus_3_world.json`)<br>• *Figuren* (`sakura_succubus_3_characters.json`)<br>• *Orte* (`sakura_succubus_3_locations.json`) |
| `no-game-no-life` | No Game No Life | `Sora`, `Shiro`, `Stephanie Dola`, `Jibril`, `Izuna Hatsuse`, `Chlammy Zell`, `Fiel Nirvalen`<br>*(Persona: Haru)* | `episode1_anfaenger` bis `episode12_regel_nummer_zehn` (12 fortlaufende Kapitel) | • *Welt & Gebote* (`no_game_no_life_world.json`)<br>• *Rassen & Orte* (`no_game_no_life_races_locations.json`)<br>• *Figuren* (`no_game_no_life_characters.json`) |
| `dungeon-meshi` | Dungeon Meshi | `Laios Touden`, `Marcille Donato`, `Chilchuck Tims`, `Senshi` | `dungeon_meshi_ep1_skorpionsuppe`<br>`dungeon_meshi_ep2_klingenbasilisk`<br>`dungeon_meshi_ep3_alraunenernte`<br>`dungeon_meshi_ep4_wassergeister`<br>`dungeon_meshi_ep5_roter_drache` (5) | • *Ökologie & Labyrinth-Regeln* (`dungeon_meshi_ecology.json`)<br>• *Monster-Rezepte & Kochkunst* (`dungeon_meshi_recipes.json`)<br>• *Figuren & Goldene Dynastie* (`dungeon_meshi_world.json`) |
| `steins-gate` | Steins;Gate | `Okabe Rintarou`, `Mayuri Shiina`, `Itaru Hashida`, `Suzuha Amane` | `steins_gate_ep1_erste_dmail`<br>`steins_gate_ep2_ibn5100_suche`<br>`steins_gate_ep3_operation_urd`<br>`steins_gate_ep4_schmetterlingseffekt`<br>`steins_gate_ep5_tor_zu_steins_gate` (5) | • *Weltlinien & Divergenz* (`steins_gate_divergence.json`)<br>• *Labor-Gadgets & D-Mails* (`steins_gate_gadgets.json`)<br>• *Akihabara 2010 & SERN* (`steins_gate_akihabara.json`) |
| `lycoris-recoil` | Lycoris Recoil | `Chisato Nishikigi`, `Takina Inoue`, `Kurumi`, `Mizuki Nakahara` | `lycoris_recoil_ep1_willkommen_im_cafe`<br>`lycoris_recoil_ep2_geleitschutz_tokio`<br>`lycoris_recoil_ep3_jagd_nach_walnut`<br>`lycoris_recoil_ep4_duell_im_morgengrauen` (4) | • *Café LycoReco* (`lycoris_recoil_cafe.json`)<br>• *DA & Alan Institute* (`lycoris_recoil_da.json`)<br>• *Ausrüstung & Taktik* (`lycoris_recoil_tactics.json`) |
| `sword-art-online` | Sword Art Online | `Kirito (Kazuto Kirigaya)`, `Asuna Yuuki`, `Klein (Ryoutarou Tsuboi)`, `Lisbeth (Rika Shinozaki)` | `sao_ep1_die_verkuendung`<br>`sao_ep2_boss_ebene1`<br>`sao_ep3_waerme_des_herzens`<br>`sao_ep4_duell_in_den_schatten`<br>`sao_ep5_der_glaenzende_blick` (5) | • *Aincrad-Systemregeln* (`sao_system_rules.json`)<br>• *Gilden & Fraktionen* (`sao_guilds_factions.json`)<br>• *Aincrad-Geografie* (`sao_aincrad_geography.json`) |
| `quintessential-quintuplets` | The Quintessential Quintuplets (5-toubun no Hanayome) | `Ichika Nakano`, `Nino Nakano`, `Miku Nakano`, `Yotsuba Nakano`, `Itsuki Nakano`, `Futaro Uesugi` (6) | `quintuplets_ep1_penthouse_nachhilfe`<br>`quintuplets_ep2_feuerwerk_gestaendnis`<br>`quintuplets_ep3_zwischenpruefung`<br>`quintuplets_ep4_schneefahrt_huette`<br>`quintuplets_ep5_schulfest_gestaendnisse` (5) | • *Die Nakano-Schwestern* (`quintuplets_nakano_sisters.json`)<br>• *Nachhilfe & Uesugi-Haushalt* (`quintuplets_tutoring_study.json`)<br>• *Orte & Schulalltag* (`quintuplets_world_locations.json`) |
| `sternenbruch` | OtakuSoul Original · Science-Fiction | `Mara Venn`, `Juno Serrat`, `Saeli`, `Dr. Idris Vale`, `Kian Rook`, `IVO` (6 erwachsene Figuren; jeweils 15 SFW-Expressions und englische Stimmbeschreibung) | `sternenbruch_ep1_signal`<br>`sternenbruch_ep2_market`<br>`sternenbruch_ep3_nacre`<br>`sternenbruch_ep4_garden`<br>`sternenbruch_ep5_memory`<br>`sternenbruch_ep6_gate` (6; jeweils eigenständig spielbar, gemeinsames Mystery-Finale mit drei Enden) | • *Welt & Technik* (`sternenbruch_world.json`)<br>• *Kulturen & Fraktionen* (`sternenbruch_factions.json`)<br>• *Crew & Orte* (`sternenbruch_crew_locations.json`)<br>16 Einträge; 10 Hintergründe; DE/EN/RU |
| `world-of-warcraft` | Warcraft · eigene Fanfiguren | `Liora Sonnenfaden`, `Vaelis Morgenpfad`, `Bo Wolkenkrug`, `Gromak Aschenfaust`, `Mira Dämmerfrost` (5 Erwachsene; je 15 SFW-Expressions) | `wow_glocke_der_namenlosen_seelen` · *Die Glocke der namenlosen Seelen* (narratives Mysterium, fünf Karten als Party) | *Azeroth – Völker, Magie und die Glocke von Tirisfal* (`wow_azeroth_tirisfal.json`), 35 Einträge; DE/EN/RU/JA; Sammlung `world_of_warcraft_tirisfal` |
| `re-zero` | Re:Zero – Starting Life in Another World | `Subaru Natsuki`, `Emilia`, `Rem`, `Ram`, `Beatrice`, `Echidna` (6) | `re_zero_ep1_schatten_ueber_dem_anwesen` · *Schatten über dem Roswaal-Anwesen* (narratives Ensemble-Abenteuer, 6 Mitspieler)<br>`frozen_bells_emilia` · *Die Glocken von Frostweiler* (2) | • *Welt, Magie & Hexen* (`re_zero_world_magic.json`)<br>• *Roswaal-Anwesen & Heiligtum* (`re_zero_locations_sanctuary.json`)<br>Sammlung `re_zero` mit Keyvisual-Titelbild `cover.webp` und Hintergrund `re_zero_roswaal_mansion.webp` |
| `overlord` | Overlord | `Ainz Ooal Gown`, `Albedo`, `Shalltear Bloodfallen` (3; je 15 SFW-Expressions) | `overlord_ep1_audienz_in_nazarick` · *Audienz im Thronsaal von Nazarick* (narratives Dark-Fantasy-Abenteuer, 3 Mitspieler) (1) | • *Die Große Gruft von Nazarick* (`overlord_nazarick_world.json`)<br>• *Herrscher & Wächter* (`overlord_supreme_guardians.json`)<br>Sammlung `overlord` mit Keyvisual-Titelbild `cover.webp` und Hintergrund `overlord_thronsaal.webp` |
| `neverness-to-everness` | Neverness to Everness | `Mint`, `Iroi`, `Lacrimosa`, `Nanally Colucci`, `Linko`, `Esper Zero (Female)`, `Esper Zero (Male)`, `Shinku` (8; je 15 SFW-Expressions) | `nte_ep1_die_anomalie_im_spiegelbezirk` · *Die Anomalie im Spiegelbezirk* (narratives Urban-Fantasy-Abenteuer, 6 Mitspieler) (1) | • *Die Metropole Hethereau* (`nte_hethereau_world.json`)<br>• *Eibon-Crew & Agenten* (`nte_eibon_crew.json`)<br>Sammlung `neverness_to_everness` mit Keyvisual-Titelbild `cover.webp` und Hintergrund `nte_hethereau_city.webp` |

---

### 2. Generische Welten & Crossover-Stages

Diese 3 Pakete besitzen eigene Hintergründe und Lorebooks, nutzen jedoch universelle Crossover-Besetzungen aus anderen Paketen:

| Paket / Setting | Stage-ID & Titel | Besetzung (`party`) | Aktives Lorebook |
|---|---|---|---|
| `cyberpunk-night-city` | `cyberpunk_ghost_in_subgrid` *(Geist im Subnetz)* | `Kurumi` (Lycoris), `Shinku` (NTE) | `Night City 2077 – Edgerunner, Konzerne & das Netz` (`cyberpunk_night_city.json`) |
| | `cyberpunk_afterlife_deal` *(Kalter Deal im Afterlife)* | `Lacrimosa` (NTE), `Chisato Nishikigi` (Lycoris) | `Night City 2077 – Edgerunner, Konzerne & das Netz` (`cyberpunk_night_city.json`) |
| `isekai-aetheria` | `isekai_null_mana_summoning` *(Beschworen mit Stufe Null)* | `Frieren`, `Megumin` | `Aetheria Chronicles – Isekai-Abenteuer, Gilden & Systemmagie` (`isekai_fantasy_rpg_world.json`) |
| | `isekai_labyrinth_of_aetheria` *(Der verbotene Dungeon-Kern)* | `Rem` (Re:Zero), `Marcille Donato` (Dungeon Meshi) | `Aetheria Chronicles – Isekai-Abenteuer, Gilden & Systemmagie` (`isekai_fantasy_rpg_world.json`) |
| `anime-academy-romance` | `romance_rainy_clubroom_confessions` *(Ein Schirm für vier)* | `Marin Kitagawa`, `Hayase Nagatoro`, `Aoi Mizuno` (Aobane) | `Herzensklopfen & Kirschblüten – Anime-Romance & Harem-Dynamik` (`modern_anime_academy_romance.json`) |
| | `romance_rooftop_festival_fireworks` *(Wem gehört der letzte Tanz?)* | `Kaguya Shinomiya`, `Asuna Yuuki`, `Rem` (Re:Zero) | `Herzensklopfen & Kirschblüten – Anime-Romance & Harem-Dynamik` (`modern_anime_academy_romance.json`) |

---

### Studio 39

**Vier Takte vor Mitternacht** (Sammlung und Szene studio_39_vier_takte_vor_mitternacht): Hatsune Miku, Kagamine Rin und Megurine Luka in einem nächtlichen Studio-Mysterium mit vier Lorebook-Einträgen auf DE/EN/RU/JA.

### 3. Standalone-Charaktere & Welten ohne eigene Kampagnen-Episoden

| Preset-Ordner | Franchise / Herkunft | Registrierte Figuren (`name` in `soul_registry.json`) | Bemerkungen / Gastauftritte |
|---|---|---|---|
| `hatsune-miku` | Piapro Characters | `Hatsune Miku` | Eigenständige Karte mit 15 SFW-Expressions und Studioprobe. |
| `snowwhite-oakheart` | OtakuSoul Original | `Snowwhite Oakheart` | Cosplayerin und Gildenheilerin, Aion 2 und World of Warcraft: Forever. 15 fotorealistische SFW-Expressions, DE/EN/RU/JA. |
| `frieren` | Sousou no Frieren | `Frieren` | Gastauftritt in `isekai_null_mana_summoning`. |
| `nagatoro` | Don't Toy With Me, Miss Nagatoro | `Hayase Nagatoro` | Gastauftritt in `romance_rainy_clubroom_confessions`. |
| `marin-kitagawa` | My Dress-Up Darling | `Marin Kitagawa` | Gastauftritt in `romance_rainy_clubroom_confessions`. |
| `yor-forger` | Spy x Family | `Yor Forger` | Standalone-Karte mit 6 Expressions. |
| `megumin` | KonoSuba | `Megumin` | Gastauftritt in `isekai_null_mana_summoning`. |
| `kaguya-shinomiya` | Kaguya-sama: Love Is War | `Kaguya Shinomiya` | Gastauftritt in `romance_rooftop_festival_fireworks`. |
| `elfen-lied` | Elfen Lied | `Lucy` | Gespaltene Persönlichkeit (Lucy / Nyu) mit Vektoren-Mechanik. |
| `aobane-highschool` | OtakuSoul Original | `Ren Takahashi`, `Aoi Mizuno` (2) | Aoi tritt in `romance_rainy_clubroom_confessions` auf. |

---

## ⚙️ OtakuSoul-App Integration (Aufrufe & Ausführung)

Hier wird beschrieben, an welchen Stellen im OtakuSoul-Codebase (`OtakuSoul/src-tauri/src/`) die Daten geladen, interpretiert und verarbeitet werden:

### 1. Charaktere (`Character Card V2` & Avatare)
* **Aufruf & Parser:**
  * `src-tauri/src/modules/characters.rs`:
    * `parse_character_png()`: Liest den Base64-kodierten JSON-Payload aus dem PNG-Text-Chunk `tEXt` (`chara`).
    * `parse_character_json()`: Parst die Standalone-V2-JSON (`spec == "chara_card_v2"`, `spec_version == "2.0"`).
  * `src-tauri/src/commands/characters.rs`: Stellt Tauri-Befehle bereit (`load_characters`, `import_character`, `get_character`).
* **Emotionserkennung & Expressions:**
  * `src-tauri/src/modules/emotions.rs` erkennt Emotionen und zusätzliche Porträtslots; `src/utils/characterPortraits.ts` wählt die in `extensions.expressions` hinterlegten Bilder aus (`PORTRAIT_MOODS`: sechs Grundstimmungen plus neun Zusatzslots, insgesamt 15). Overlord enthält alle 15; ältere Sechser-Sätze bleiben über den Stimmungs-Fallback kompatibel.
* **Stimme:**
  * `extensions.otakusoul_voice.description` (Englisch): `src/services/characterVoice.ts` füllt damit eine leere Stimmbeschreibung der Figur (Qwen3-TTS VoiceDesign, OpenAI-TTS); setzen mit `tools/set_card_voices.py`.
  * `extensions.otakusoul_pet`: Wesen (Prozente) und Essensvorlieben als Desktop-Pet; `src/components/companion/pet/petCard.ts` in der App, setzen mit `tools/set_card_pets.py`.
  * `extensions.otakusoul_music` (Englisch): Musik für ACE-Step – Szenen `set`/`style`/`moods`, Lorebooks `style`, Karten `theme`; Quelle `tools/music_settings.json`, schreiben mit `tools/set_music.py tools/music_settings.json` (`--check` prüft nur).
* **Langzeitgedächtnis:**
  * `src-tauri/src/modules/memory/soul.rs`: Verwaltet Soul Memory, Fakten-Extraktion und Kontextgedächtnis der Figur.

### 2. Soul Stages (Szenen & Stories)
* **Definition & Import:**
  * `src-tauri/src/modules/stage/scenes.rs` & `models.rs`:
    * `SceneDefinition`: Parst `title`, `description`, `party`, `lorebook`, `starting_location`, `starting_bg`, `world_context`, `opening_narration`, `first_message`, `gm_tone`, `narrator_style`.
    * Hub-Import vergibt die ID `hub_<registry-id>`.
  * `src-tauri/src/modules/stage/party.rs`:
    * Gleicht `scene.party` mit installierten Charakterkarten ab (exakter Name oder Kurzname vor der Klammer wie `"Kirito"` für `"Kirito (Kazuto Kirigaya)"`).
* **Ausführung & Spielleiter (GM):**
  * `src-tauri/src/modules/stage/engine.rs` & `director.rs`: Steuert Szenenfortschritt, Actor-Reihenfolge, Würfelwürfe (`dice.rs`) und Kontextzusammenstellung für das LLM.
* **5e-Regelsystem (optional):**
  * `src-tauri/src/modules/stage/rules5e/`: Wird aktiv, wenn in der Szene `rules.ruleset == "5e"` gesetzt ist (verarbeitet `hero_classes`, `goals`, `combat`, `spells`).
* **Story-Galerie:**
  * `src-tauri/src/modules/stage/models.rs`: Wertet `extensions.otakusoul_story` aus (`genre`, `minutes`, `difficulty`, `notes`, `choices` für Einsteiger-Auswahlmöglichkeiten).

### 3. Lorebooks (Weltenwissen & Trigger)
* **Aufruf & Injektion:**
  * `src-tauri/src/modules/lorebook.rs` & `commands/lorebook.rs`:
    * `Lorebook` / `LorebookEntry`: Liest `entries` mit `uid`, `name`, `key`, `secondary_keys`, `regex_keys`, `content`, `trigger_type`, `priority`, `injection_behavior`.
* **Trigger-Logik im Chatverlauf:**
  * Durchsucht die letzten `scan_depth` Nachrichten (Standard: 5).
  * `trigger_type`:
    * `keyword`: Auslösung durch Schlüsselwörter.
    * `regex`: Regex-Muster.
    * `always_on`: Ständige Injektion (ggf. gewichtet mit `probability`).
    * `tension`: Auslösung ab Szenenspannungs-Schwellenwert (`tension_threshold`).
  * `chain_requires` / `chain_activates`: Abhängigkeitsketten zwischen Einträgen.
  * `injection_behavior`: `passive` (Weltwissen / Fakten) vs. `active` (Modellanweisung).

### 4. Hub-Registries & Versionskontrolle
* **Registry-Abruf & Download:**
  * `src-tauri/src/modules/hub.rs`: Lädt `soul_registry.json`, `stages_registry.json`, `lorebooks_registry.json` und `collections_registry.json` (Sammlungen je Geschichte) über GitHub Raw.
  * Lädt beim Szenenimport verknüpfte Hintergrundbilder aus `extensions.otakusoul_assets.backgrounds` automatisch herunter.
  * `src-tauri/src/modules/avatar_hub.rs`: Lädt `avatars_registry.json` (Hub-Kategorie „Avatare“: VRM/Live2D mit Dateien + SHA-256 oder nur `page_url`); zusammen mit `inochi2d_registry.json` im Hub-Tab `HubAvatarsTab.tsx`.
  * `src-tauri/src/modules/motion_packs.rs`: Lädt `motion_packs_registry.json` (Bewegungspakete, VRMA aus `avatars/motions/` mit SHA-256) beim Start; höhere `version` gewinnt. Beim Laden bekommen die Bewegungen ihre Rolle (Leerlauf, Gehen, Sitzen, Sprechen, Tanzen …).
  * `src-tauri/src/modules/accessories.rs`: Lädt `accessories_registry.json` (Zubehör als GLB aus `avatars/accessories/` mit SHA-256, `anchor: head`) beim Start; höhere `version` gewinnt. Erzeugt werden die Dateien von `tools/make_accessories.py` (Kopfeinheiten: Ursprung Kopfknochen, 1 = bis zum Scheitel). Nach einer Formänderung Skript laufen lassen, `sha256`/`size_bytes` in der Registry nachziehen und die Kopie in der App (`presets/accessories_registry.json`) angleichen.
  * `src-tauri/src/modules/hub_games.rs`: Lädt `games_registry.json` (Minispiele als JavaScript aus `games/` mit SHA-256) beim Start; höhere `version` gewinnt. Die App führt die Skripte nur in ihrer QuickJS-Sandbox aus (`src/games/script/`). Eingereichte Spiele übernimmt `tools/check_submission.py` (Art `game`: Skript plus `games/<id>.json` mit Namen; liest das Skript nur, führt es nie aus) und zählt `version` hoch. Nach einer Änderung an einem Spiel `sha256`/`size_bytes` nachziehen, `version` erhöhen und die Kopie in der App (`presets/games_registry.json`) angleichen. `games/*.js` stehen mit LF in `.gitattributes`, sonst stimmt die Prüfsumme nicht.
  * `src-tauri/src/modules/inochi2d.rs`: Lädt `inochi2d_registry.json` (Inochi2D-Puppen mit Quelle + SHA-256) beim Start; höhere `version` als die mitgelieferte Kopie gewinnt. Karten verweisen per `extensions.custom_inochi2d` auf den Dateinamen. Katalog v6: Aka, Midori und Hayase Nagatoro v14 (fünf Ansichten, artikulierte Dreiviertel-Gelenke) (Release-Download; keine Puppendateien im Git-Baum).
* **Revisionsabgleich & Updates:**
  * `src-tauri/src/modules/hub_installed.rs`: Vergleicht lokale `revision` mit der Registry-`revision`. Höhere Zahl = Update verfügbar.

---

## 🔍 Validierungs-Checks & Werkzeuge (`otakusoul-data`)

Vor jedem Commit und Push müssen die Inhalte automatisiert validiert werden:

### 1. Zentraler Validator: `tools/validate_content.py`

| Check-Funktion | Was wird geprüft? | Typische Fehler / Ursachen |
|---|---|---|
| `check_card()` | • `spec == "chara_card_v2"`, `spec_version == "2.0"`<br>• Pflichtfelder: `name`, `description`, `first_mes`<br>• Mind. 2 `alternate_greetings`<br>• 6 Emotionsbilder (`neutral`, `happy`, `relaxed`, `surprised`, `angry`, `sad`) vorhanden<br>• Viersprachigkeit (`otakusoul_i18n` mit `de`, `en`, `ru`, `ja`)<br>• PNG `chara`-Payload identisch mit Preset-JSON | Fehlt ein Bild, ist der Pfad ungültig oder weicht die PNG-Payload vom JSON ab, bricht der Test ab. |
| `check_scene()` | • Mitspieler in `party` existieren in `soul_registry.json`<br>• Lorebooks in `lorebook` existieren in `lorebooks_registry.json`<br>• Hintergründe in `otakusoul_assets.backgrounds` existieren auf der Festplatte<br>• `persona != "None"` (darf nicht der String `"None"` sein)<br>• Keine veralteten Felder (`conversation_method`)<br>• Genau 3 Startvorschläge (`choices`) je Sprache in `otakusoul_story` | Name in `party` falsch geschrieben oder Lorebook-Titel übersetzt statt Originalname angegeben. |
| `check_lorebook()` | • `uid` je Eintrag eindeutig und ganzzahlig<br>• `trigger_type` ist `keyword`, `regex`, `always_on` oder `tension`<br>• Bei `keyword` muss `key` vorhanden sein<br>• `chain_requires` verweist auf gültige UIDs<br>• Keine veralteten Felder (`n_depth`, `sticky`, `cooldown`, `delay`) | Verwaiste Chain-Verweise oder veraltete Soul-of-Waifu-Schlüssel. |
| `check_registry()` & `check_gateway_files()` | • Alle `download_url`-Ziele existieren tatsächlich im Dateisystem<br>• Pflichtfelder `revision`, `updated`, `download_url`<br>• Keine Dubletten bei IDs / Namen<br>• Keine Windows/macOS Case-Collisions in `cards_gateway/` | Tippfehler in URLs oder geänderte Dateinamen ohne Registry-Anpassung. |

### 2. Validierungs-Befehle für die Konsole

```sh
# 1. Reine Prüfung (Exit-Code 1 bei Fehlern):
python3 tools/validate_content.py

# 2. Synchronisation der Übersetzungen und Beschreibungen aus den Gateway-Dateien in die Registries:
python3 tools/validate_content.py --sync-registry

# 3. Spezifische Validierung für die 16 Hauptkampagnen-Figuren:
python3 tools/validate_aobane.py

# 4. Stimmbeschreibungen setzen ({"<Kartenname>": "<Beschreibung>"}; --check schreibt nichts):
python3 tools/set_card_voices.py stimmen.json --check
python3 tools/set_card_pets.py wesen.json --check
python3 tools/set_music.py tools/music_settings.json --check
```

---

## 📌 Wichtige Schnellregeln für AI-Agenten
1. **Party-Namen:** In `stages_gateway/*.json` unter `party` exakt den Namen aus `soul_registry.json` verwenden (z. B. `"Kirito (Kazuto Kirigaya)"` oder `"Kirito"`).
2. **Lorebook-Namen:** In `stages_gateway/*.json` unter `lorebook` **immer** den originalen Schlüsselnamen des Buchs verwenden (Feld `name` aus `lorebooks_registry.json`), niemals die Übersetzung.
3. **Revisions-Regel:** Sobald der Text oder ein Feld einer Karte, einer Szene oder eines Lorebooks geändert wird, in der zugehörigen Registry `revision` um `1` erhöhen und `updated` auf das Tagesdatum (`JJJJ-MM-TT`) setzen.
4. **Dokumentation:** Nach Abschluss neuer Charaktere oder Kampagnen ausschließlich `ROADMAP.md` und diesen `CONTENT_INDEX.md` aktualisieren.

### Zusatzemotionen: abgeschlossen 19.10.2026

**DE:** Alle 49 bestehenden Sechser-Sätze wurden um je neun eigenständige SFW-Bilder erweitert (441 Zusatzbilder). Zusammen mit Overlord und den acht nun ebenfalls ergänzten NTE-Figuren haben alle 60 Figuren alle 15 Slots. NTE erhielt 120 zusätzliche Einzelbilder auf Auftrag vom 19.10.2026. Die vier technisch romantisch benannten Slots enthalten ausschließlich nichtsexuelle Varianten. Prompts und Verarbeitung stehen je Figur in `expressions/<figur>/additional_prompts.json`.

**EN:** All 49 existing sets of six expressions received nine individually generated SFW images each (441 additional images). Including Overlord and the eight newly completed NTE characters, all 60 characters now have all 15 slots. The NTE series adds 120 individually generated images, requested on 19 October 2026. The four technically romance-named slots contain nonsexual variants only. Prompts and processing are documented per character in `expressions/<character>/additional_prompts.json`.

**RU:** Все 49 существующих наборов из шести эмоций дополнены девятью отдельно сгенерированными неэротическими изображениями (441 новое изображение). Вместе с Overlord и восемью дополненными персонажами NTE у всех 60 персонажей есть все 15 слотов. По запросу от 19.10.2026 для NTE добавлено 120 отдельно сгенерированных изображений. Четыре технических слота романтики содержат только неэротические варианты. Запросы и обработка описаны в `expressions/<персонаж>/additional_prompts.json`.


### SPY×FAMILY – Operation Picknick (01.11.2026)

| Paket | Figuren | Story | Lorebooks |
|---|---|---|---|
| `spy-x-family` | `Anya Forger`, `Loid Forger`, bestehende `Yor Forger` unter `yor-forger`; je 15 Expressions | `spy_family_operation_picknick` · *Operation Picknick – Das falsche Paket*; ca. 60 Minuten, Cover und Museumsgarten | `spy_family_world.json` (8), `spy_family_operation_picknick.json` (6); DE/EN/RU/JA |


## Neue Einstiege und eigene Welten · 07.11.2026

- **DE:** Alle sechs vereinbarten Inhaltsrichtungen umgesetzt: vier Kurzbesuche (10–15 Minuten), drei Café-Folgen, drei erwachsene persönliche Begegnungen, ein erster Detektivfall, ein Horror-Pilot und drei kreative Studio-39-Folgen. Zwölf neue Originalfiguren von 26 bis 61 Jahren mit je sechs eigenständigen Basis-Expressions, englischer Stimmbeschreibung, Musik-Leitmotiv, zwei alternativen Begrüßungen und drei Dialogbeispielen. Alle Profile, Stories, sechs neuen Lorebooks und fünf neuen Sammlungen auf DE/EN/RU/JA. Elf neue Szenenhintergründe, fünf Keyvisual-Cover und dokumentierte ImageGen-Prompts. Freundschaft ist gleichwertig; Romantik bei Erwachsenen optional. Vorige Spielergebnisse werden nur aus vorhandenem Kontext übernommen. Daten und Bilder automatisiert geprüft; kein Import oder Spieltest in einer lokalen App-Installation.
- **EN:** All six agreed directions implemented: four short visits (10–15 minutes), three café episodes, three adult personal encounters, a first detective case, a horror pilot and three creative Studio 39 episodes. Twelve original adults aged 26–61 with six distinct base expressions each, English voice descriptions, music themes, two alternate greetings and three dialogue examples. All profiles, stories, six new lorebooks and five new collections in DE/EN/RU/JA. Eleven new backgrounds, five key visual covers and documented ImageGen prompts. Friendship is a complete path; adult romance is optional. Previous player results are reused only from available context. Data and images checked automatically; no local app import or playtest.
- **RU:** Реализованы все шесть направлений: четыре коротких визита (10–15 минут), три эпизода кафе, три личные встречи взрослых, первое детективное дело, пилот хоррора и три творческие серии студии 39. Двенадцать оригинальных взрослых 26–61 лет, по шесть отдельных базовых эмоций, английское описание голоса, музыкальная тема, два приветствия и три примера диалога. Профили, истории, шесть новых лорбуков и пять коллекций на DE/EN/RU/JA. Одиннадцать фонов, пять обложек и запросы ImageGen. Дружба полноценна, романтика взрослых необязательна. Прошлые результаты только из доступного контекста. Автоматические проверки данных и изображений; без импорта и прохождения в локальном приложении.

| Paket | Neue Figuren | Neue Stories | Neues Lorebook |
|---|---|---|---|
| `cafe-zwischen-den-tagen` | Jonas Berg (38), Mira Falk (42), Leo Winter (27) | `cafe_ep1_fenstertisch`, `cafe_ep2_kuchen`, `cafe_ep3_erste_lesung` | `cafe_zwischen_den_tagen.json` |
| `begegnungen-am-fluss` | Elias Hartmann (35), Noah Sommer (30), Sami Rahman (33) | `begegnungen_ep1_reparaturspuren`, `begegnungen_ep2_letzte_sendung`, `begegnungen_ep3_nachtgarten` | `begegnungen_am_fluss.json` |
| `fundbuero-unmoeglicher-dinge` | Vera Lenz (39), Oskar Reed (46), Nia Quill (26) | `fundbuero_fall01_innenregen` | `fundbuero_unmoeglicher_dinge.json` |
| `gleis-null` | Ada Kern (48), Ben Ortiz (29), Ruth Seidel (61) | `gleis_null_ep1_0017` | `gleis_null_nachtschicht.json` |
| `aobane-highschool` | bestehende Ren Takahashi und Aoi Mizuno | `aobane_kurz_letztes_foto` | `aobane_kleine_momente.json` |
| `studio-39` | bestehende Miku, Rin und Luka | `studio_39_kurz_drei_geraeusche`, `studio_39_auftritt_ep1_refrain`, `studio_39_auftritt_ep2_buehnenplan`, `studio_39_auftritt_ep3_generalprobe` | `studio_39_unser_erster_auftritt.json` |
| `final-fantasy-vii` / `sternenbruch` | bestehende Tifa / Kian | `ff7_kurz_nach_ladenschluss`, `sternenbruch_kurz_radio` | bestehende Figuren-Lorebooks |
