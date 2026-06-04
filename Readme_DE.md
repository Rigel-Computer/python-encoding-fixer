# Python Encoding Fixer

**Erkennt und repariert automatisch Zeichenkodierungsfehler in Textdateien. Unterstützt UTF-8, Windows-1252, ISO-8859-1 und CP1252 mit intelligenter Mustererkennung für mehrere Sprachen.**

---

## Kurzanleitung

### Schritt 1 — Immer zuerst Vorschau (keine Datei wird verändert)

```bash
# Einzelne Datei
python international_encoding_fixer.py --file "meinedatei.md" --dry-run

# Ganzes Verzeichnis (rekursiv)
python international_encoding_fixer.py --path "C:\mein\projekt" --dry-run
```

### Schritt 2 — Korrekturen anwenden (erstellt automatisch .backup-Dateien)

```bash
# Einzelne Datei
python international_encoding_fixer.py --file "meinedatei.md"

# Ganzes Verzeichnis
python international_encoding_fixer.py --path "C:\mein\projekt"
```

### Schritt 3 — Ergebnis prüfen, dann Backups löschen

```bash
# Einzelne Datei wiederherstellen
copy meinedatei.md.backup meinedatei.md

# Alle Backups auf einmal wiederherstellen (Windows)
for %f in (*.backup) do copy "%f" "%~nf"

# Alle Backups auf einmal wiederherstellen (Linux/Mac)
for backup in *.backup; do cp "$backup" "${backup%.backup}"; done
```

---

## Alle Optionen

| Option | Beispiel | Bedeutung |
|--------|----------|-----------|
| `--file` | `--file "readme.md"` | Nur eine einzelne Datei verarbeiten |
| `--path` | `--path "C:\projekt"` | Verzeichnis durchsuchen (Standard: aktueller Ordner) |
| `--dry-run` | `--dry-run` | Nur Vorschau — keine Datei wird verändert |
| `--languages` | `--languages german,french` | Nur bestimmte Sprachen prüfen (Standard: alle) |
| `--extensions` | `--extensions .html,.php` | Nur bestimmte Dateitypen verarbeiten |

**Verfügbare Sprachen:** `german`, `french`, `spanish`, `portuguese`, `typography`

**Standard-Dateitypen:** `.php`, `.html`, `.htm`, `.css`, `.js`, `.ts`, `.tsx`, `.jsx`, `.xml`, `.json`, `.jsonc`, `.yaml`, `.yml`, `.csv`, `.sql`, `.txt`, `.md`

**Hinweis:** Im `--file`-Modus erscheint eine Warnung bei nicht unterstützten Dateiendungen, die Datei wird aber trotzdem verarbeitet.

---

## Was wird repariert?

Das Tool wandelt korrumpierte Zeichen zurück in korrektes UTF-8:

```
❌ cafÃ©        → ✅ café        (Französisch)
❌ espaÃ±ol     → ✅ español     (Spanisch)
❌ rÃ©sumÃ©     → ✅ résumé      (Französisch)
❌ fÃ¼r         → ✅ für         (Deutsch)
❌ JosÃ©        → ✅ José        (Spanisch)
❌ naÃ¯ve       → ✅ naïve       (Englisch/Französisch)
❌ donâ€™t      → ✅ don't       (Typografie)
❌ â‚¬50        → ✅ €50         (Euro-Zeichen)
```

## Das grundlegende Problem

Zeichenkodierungsfehler entstehen, wenn Systeme UTF-8 und Legacy-Kodierungen (Windows-1252, ISO-8859-1) mischen. Typische Szenarien:

- Migration von Alt-Systemen
- Datenbankexporte mit falscher Zeichenkodierung
- Datei-Uploads mit falscher Encoding-Erkennung
- Wechsel zwischen Hosting-Umgebungen

---

## Funktionen

- **Sicher**: Erstellt automatisch `.backup`-Dateien vor jeder Änderung
- **Vorschau-Modus**: `--dry-run` zeigt Änderungen, ohne etwas zu speichern
- **Einzeldatei-Modus**: `--file` verarbeitet genau eine Datei
- **Multi-Encoding-Erkennung**: Liest UTF-8, Windows-1252, ISO-8859-1 und CP1252
- **Mehrsprachig**: Eingebaute Muster für Deutsch, Französisch, Spanisch, Portugiesisch
- **Intelligente Filterung**: Verarbeitet gängige Text-, Code- und Datendateien
- **Farbige Ausgabe**: Zeigt genau, was korrigiert wird
- **Keine Abhängigkeiten**: Nur Python-Standardbibliothek
- **Plattformunabhängig**: Windows, macOS und Linux

---

## Voraussetzungen

- **Python 3.6 oder höher**
- Keine externen Pakete — nur die Python-Standardbibliothek

---

## Beispielausgabe

```
============================================================
     International Multi-Language Encoding Fixer v2.0
============================================================

Systemanforderungen werden geprüft...
✓ Alle erforderlichen Module gefunden.
✓ Python 3.9.7 ist kompatibel.

Mehrsprachige Encoding-Reparatur gestartet...
Datei: .\kontakt.php
Dry-Run-Modus: True
Sprachen: german, french, spanish, portuguese, typography
Geladene Muster: 58

Prüfe: kontakt.php
  📝 Erkannte Kodierung: utf-8
    → cafÃ© → café (3 mal, french)
    → JosÃ© → José (1 mal, spanish)
    → fÃ¼r → für (2 mal, german)
  ! Würde repariert werden (6 Korrekturen)

============================================================
                    ZUSAMMENFASSUNG
============================================================
Dateien geprüft: 1
Dateien geändert: 1
Korrekturen gesamt: 6
Verarbeitete Sprachen: german, french, spanish, portuguese, typography

DRY-RUN: Keine Dateien wurden tatsächlich verändert.
Ohne --dry-run ausführen, um Änderungen zu übernehmen.
```

---

## Sicherheit & Wiederherstellung

**Immer zuerst `--dry-run` verwenden.** Das Script erstellt automatisch `.backup`-Dateien, aber eine eigene Datensicherung des gesamten Projekts ist zusätzlich empfohlen.

---

## Technische Details

### Unterstützte Eingabe-Kodierungen
- UTF-8 (mit/ohne BOM)
- Windows-1252 (Westeuropäisch)
- ISO-8859-1 (Latin-1)
- CP1252 (Windows Westeuropäisch)

### Ausgabe
- Immer UTF-8 ohne BOM
- Dateistruktur und Berechtigungen bleiben erhalten
- `.backup`-Dateien werden zur Sicherheit erstellt

---

## Haftungsausschluss

**VERWENDUNG AUF EIGENES RISIKO — KEINE GEWÄHRLEISTUNG**

**IMMER ZUERST MIT `--dry-run` TESTEN**

Dieses Tool führt automatische Textmanipulationen durch. Obwohl ausführlich getestet, können Encoding-Korruptionsmuster komplex und kontextabhängig sein. Immer eine eigene Backup-Strategie beibehalten.

---

## Lizenz

MIT-Lizenz
