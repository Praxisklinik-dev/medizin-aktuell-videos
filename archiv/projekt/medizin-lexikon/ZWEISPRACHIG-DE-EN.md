# Medizin Aktuell – jeder Beitrag zweisprachig (DE + EN)

Stand: 01.11.2026 · Vorgabe von Görkem: Medizin Aktuell wird ab jetzt ein internationaler Publisher. Beiträge auf medizin-aktuell.eu werden immer gleichzeitig auf Deutsch UND Englisch angelegt, egal in welcher Sprache zuerst, und die englische Fassung wird direkt mit veröffentlicht (gleicher Status und gleiches Datum wie das Original). Sprachumschalter mit Flagge oben rechts (Polylang). Alle Videos und Shorts immer mit englischen Untertiteln (.srt, nicht eingebrannt) plus englischem Titel/Beschreibung.

## Technik
- Polylang 3.9.1 (kostenlos) ist aktiv. Sprach-Terms: de = 364 (Standard), en = 367.
- Die Schnittstelle (Royal MCP) kann die Sprache nicht direkt setzen: `wp_add_post_terms` hängt nur an, Polylang setzt beim Anlegen die Standardsprache.
- Lösung: aktives Snippet „Polylang-Brücke“ (Code Snippets, ID 5) reagiert auf zwei benutzerdefinierte Felder:
  - `ma_lang` = `de` | `en` → setzt die Sprache
  - `ma_translation_of` = ID des Gegenstücks → verknüpft beide, mappt Kategorien auf die Übersetzung
  - Gilt auch für Kategorien (Term-Meta über `wp_update_term_meta`). Getestet am 01.11.: KI in der Medizin (362) ↔ AI in Medicine (728).
- Englische Kategorien angelegt und verknüpft (Mapping mit en_id in categories_en.json).

## Ablauf für JEDEN neuen Beitrag
1. Deutschen Beitrag anlegen (`wp_create_post`) → bekommt automatisch `de`.
2. Englischen Beitrag anlegen (`wp_create_post`, gleicher Status und gleiches Datum, keine Kategorien übergeben).
3. `wp_add_post_meta(<en_id>, "ma_lang", "en")`
4. `wp_add_post_meta(<en_id>, "ma_translation_of", <de_id>)` → Kategorien werden automatisch auf Englisch gemappt.
5. Rank Math: `rank_math_title` und `rank_math_description` auf Englisch setzen.
6. Prüfen: `wp_get_post_terms(<en_id>)` → language = en, post_translations gesetzt, Kategorien englisch.
Bei Englisch zuerst: gleiche Schritte, nur `ma_lang` = `de` beim deutschen Gegenstück.
Neue Kategorie: in beiden Sprachen anlegen, bei der englischen Term-Meta `ma_lang` = `en`, dann `ma_translation_of` = deutsche Kategorie-ID.

## Übersetzungsregeln
- Fachlich korrekt, internationales Englisch; HTML, Links, Shortcodes, Bilder unverändert; Quellentitel nicht übersetzen.
- „Anzeige“ → „Advertisement“; keine Zeile „Medically reviewed by …“; keine Heilversprechen.
- Interne Links im englischen Text auf die englischen Slugs setzen.
- Themenwahl künftig auch international relevant (EU/global), nicht nur deutsche Versorgung.

## Bestand
- Übersetzungen der bestehenden Inhalte liegen als JSON (ma_en/, Scratchpad der Sitzung vom 01.11.); angelegte IDs in ma_en/created.json.
- Lexikon-Seiten (Glossar-Plugin, sehr groß) werden separat übersetzt.
