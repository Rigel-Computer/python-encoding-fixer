# Python Encoding Fixer

**Automatically detect and repair character encoding corruption in text files. Supports UTF-8, Windows-1252, ISO-8859-1, and CP1252 with smart pattern recognition for multiple languages.**

---

## Quick Usage Guide

### Step 1 — Always preview first (nothing gets changed)

```bash
# Single file
python international_encoding_fixer.py --file "myfile.md" --dry-run

# Entire directory (recursive)
python international_encoding_fixer.py --path "C:\my\project" --dry-run
```

### Step 2 — Apply fixes (creates .backup files automatically)

```bash
# Single file
python international_encoding_fixer.py --file "myfile.md"

# Entire directory
python international_encoding_fixer.py --path "C:\my\project"
```

### Step 3 — Check results, then delete backups if everything looks good

```bash
# Restore a single file from backup
copy myfile.md.backup myfile.md

# Restore all backups at once (Windows)
for %f in (*.backup) do copy "%f" "%~nf"

# Restore all backups at once (Linux/Mac)
for backup in *.backup; do cp "$backup" "${backup%.backup}"; done
```

---

## All Options

| Option | Example | Description |
|--------|---------|-------------|
| `--file` | `--file "readme.md"` | Process a single file instead of a directory |
| `--path` | `--path "C:\myproject"` | Directory to search (default: current directory) |
| `--dry-run` | `--dry-run` | Preview only — no files are changed |
| `--languages` | `--languages german,french` | Only check for specific languages (default: all) |
| `--extensions` | `--extensions .html,.php` | Only process specific file types |

**Available languages:** `german`, `french`, `spanish`, `portuguese`, `typography`

**Default file types:** `.php`, `.html`, `.htm`, `.css`, `.js`, `.ts`, `.tsx`, `.jsx`, `.xml`, `.json`, `.jsonc`, `.yaml`, `.yml`, `.csv`, `.sql`, `.txt`, `.md`

**Note:** When using `--file`, unsupported extensions trigger a warning but the file is processed anyway.

---

## What It Fixes

Transforms corrupted characters back to proper UTF-8 across languages:

```
❌ cafÃ©        → ✅ café        (French)
❌ espaÃ±ol     → ✅ español     (Spanish)
❌ rÃ©sumÃ©     → ✅ résumé      (French)
❌ fÃ¼r         → ✅ für         (German)
❌ JosÃ©        → ✅ José        (Spanish)
❌ naÃ¯ve       → ✅ naïve       (English/French)
❌ donâ€™t      → ✅ don't       (Typography)
❌ â‚¬50        → ✅ €50         (Euro symbol)
```

## The Universal Problem

Character encoding corruption affects developers worldwide when systems mix UTF-8 with legacy encodings (Windows-1252, ISO-8859-1). This tool automatically detects and fixes the most common corruption patterns across multiple languages.

**Common scenarios:**
- Legacy system migrations
- Database export/import with wrong charset
- File uploads with encoding misdetection
- Mixed hosting environment transfers

---

## Features

- **Safe**: Creates automatic backups before any changes
- **Preview Mode**: `--dry-run` shows changes without modifying files
- **Single File Mode**: `--file` processes exactly one file
- **Multi-Encoding Detection**: Handles UTF-8, Windows-1252, ISO-8859-1, CP1252 input
- **Multi-Language**: Built-in patterns for German, French, Spanish, Portuguese, and more
- **Smart Filtering**: Processes common text/code/data file types
- **Visual Feedback**: Colored output shows exactly what gets fixed
- **Zero Dependencies**: Uses only Python standard library
- **Cross-Platform**: Works on Windows, macOS, and Linux

---

## Requirements

- **Python 3.6 or higher**
- No external packages needed — uses only the Python standard library

---

## Sample Output

```
============================================================
     International Multi-Language Encoding Fixer v2.0
============================================================

Checking system requirements...
✓ All required modules found.
✓ Python 3.9.7 is compatible.

Multi-language encoding repair started...
File: .\contact.php
Dry-Run Mode: True
Languages: german, french, spanish, portuguese, typography
Patterns loaded: 58

Checking: contact.php
  📝 Detected encoding: utf-8
    → cafÃ© → café (3 times, french)
    → JosÃ© → José (1 time, spanish)
    → fÃ¼r → für (2 times, german)
  ! Would be repaired (6 corrections)

============================================================
                    SUMMARY
============================================================
Files checked: 1
Files changed: 1
Total corrections: 6
Languages processed: german, french, spanish, portuguese, typography

DRY-RUN: No files were actually modified.
Run without --dry-run to apply changes.
```

---

## Safety & Recovery

**Always use `--dry-run` first.** The script creates `.backup` files automatically, but keep your own backups too.

---

## Technical Details

### Supported Input Encodings
- UTF-8 (with/without BOM)
- Windows-1252 (Western European)
- ISO-8859-1 (Latin-1)
- CP1252 (Windows Western European)

### Output
- Always UTF-8 without BOM
- Preserves file structure and permissions
- Creates `.backup` files for safety

---

## Warnings & Disclaimers

**USE AT YOUR OWN RISK — NO WARRANTY PROVIDED**

**ALWAYS TEST WITH `--dry-run` FIRST**

This tool performs automated text manipulation. While extensively tested, encoding corruption patterns can be complex and context-dependent. Always maintain your own backup strategy.

---

## License

MIT License

## Repository Name

`python-encoding-fixer` / `international-encoding-fixer`

**GitHub Description:**
*"Python tool for automatic character encoding repair. Fixes corrupted UTF-8 text (cafÃ© → café, fÃ¼r → für) across multiple languages. Zero dependencies, cross-platform."*
