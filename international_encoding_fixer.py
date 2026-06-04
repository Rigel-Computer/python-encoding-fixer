#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fix_encoding.py - International Multi-Language Encoding Repair Tool
Automatically detects and fixes character encoding corruption across multiple languages
Supports UTF-8, Windows-1252, ISO-8859-1, CP1252 input encodings

Usage: python fix_encoding.py [--path DIRECTORY] [--dry-run] [--languages CODES] [--extensions EXTS]
"""

import os
import sys
import argparse
import shutil
import json
from pathlib import Path


def check_dependencies():
    """
    Validates that all required libraries are available
    
    Returns:
        tuple: (success: bool, missing_modules: list)
    """
    required_modules = [
        ('os', 'Operating system functions'),
        ('sys', 'System-specific parameters'),
        ('argparse', 'Command-line argument parsing'),
        ('shutil', 'File operations'),
        ('pathlib', 'Path operations'),
        ('json', 'JSON data handling'),
    ]
    
    missing_modules = []
    
    # Check Python version (minimum 3.6 for f-strings and pathlib)
    if sys.version_info < (3, 6):
        print(f"✗ ERROR: Python {sys.version_info.major}.{sys.version_info.minor} found.")
        print("  This script requires Python 3.6 or higher.")
        print("  Please update Python from https://www.python.org/")
        return False, ['python>=3.6']
    
    # Check all required modules
    for module_name, description in required_modules:
        try:
            __import__(module_name)
        except ImportError:
            missing_modules.append((module_name, description))
    
    if missing_modules:
        print("✗ ERROR: Missing Python modules found:")
        for module_name, description in missing_modules:
            print(f"  - {module_name}: {description}")
        print()
        print("These modules are normally part of the Python standard library.")
        print("If they're missing, install a complete Python distribution:")
        print("https://www.python.org/downloads/")
        return False, [m[0] for m in missing_modules]
    
    return True, []


def check_system_compatibility():
    """
    Checks system compatibility and provides optimization tips
    """
    if os.name == 'nt':  # Windows
        try:
            import platform
            win_version = platform.version()
            print(f"Windows system detected (Version: {win_version})")
            
            # Recommendation for better UTF-8 support
            print("Tip: For best results, enable UTF-8 in Windows:")
            print("  Settings > Time & Language > Language > Administrative Language Settings")
            print("  > Change system locale > Use Unicode UTF-8...")
            
        except ImportError:
            print("Windows system detected")
    else:
        print(f"Unix/Linux system detected ({os.name})")
    
    print()


# Default file extensions for web files
DEFAULT_EXTENSIONS = {'.php', '.html', '.htm', '.css', '.js', '.xml', '.json', '.jsonc', '.txt', '.md', '.csv', '.sql', '.yaml', '.yml', '.ts', '.tsx', '.jsx'}

# Multi-language encoding corruption patterns
ENCODING_FIXES = {
    # German umlauts and special characters
    "german": {
        # Single encoded
        "\u00c3\u00bc": "\u00fc",    # Ã¼ → ü (für, über)
        "\u00c3\u00a4": "\u00e4",    # Ã¤ → ä (später, wählen)
        "\u00c3\u00b6": "\u00f6",    # Ã¶ → ö (können, größer)
        "\u00c3\u009f": "\u00df",    # ÃŸ → ß (Grüße, Fuß)
        "\u00c3\u0084": "\u00c4",    # Ã„ → Ä (ÄNDERT)
        "\u00c3\u0096": "\u00d6",    # Ã– → Ö (ÖFFNEN)  
        "\u00c3\u009c": "\u00dc",    # Ãœ → Ü (ÜBER)
        
        # Double encoded
        "\u00c3\u0083\u00c2\u00bc": "\u00fc",    # ÃƒÂ¼ → ü
        "\u00c3\u0083\u00c2\u00a4": "\u00e4",    # ÃƒÂ¤ → ä
        "\u00c3\u0083\u00c2\u00b6": "\u00f6",    # ÃƒÂ¶ → ö
        "\u00c3\u0083\u00c5\u00b8": "\u00df",    # ÃƒÅ¸ → ß
        "\u00c3\u0083\u00c2\u0084": "\u00c4",    # ÃƒÂ„ → Ä
        "\u00c3\u0083\u00c2\u0096": "\u00d6",    # ÃƒÂ– → Ö
        "\u00c3\u0083\u00c5\u0092": "\u00dc",    # ÃƒÅ → Ü
        
        # Common German words
        "spÃ¤ter": "später",
        "fÃ¼r": "für",
        "Ã¼ber": "über",
        "ausfÃ¼llen": "ausfüllen",
        "zurÃ¼ck": "zurück",
        "bestÃ¤tigen": "bestätigen",
        "wÃ¤hlen": "wählen",
        "GrÃ¼ÃŸen": "Grüßen",
    },
    
    # French characters
    "french": {
        "\u00c3\u00a9": "\u00e9",    # Ã© → é (café, résumé)
        "\u00c3\u00e8": "\u00e8",    # Ãè → è (très, après)
        "\u00c3\u00e0": "\u00e0",    # Ãà → à (là, déjà)
        "\u00c3\u00a7": "\u00e7",    # Ã§ → ç (français)
        "\u00c3\u00aa": "\u00ea",    # Ãª → ê (être, fête)
        "\u00c3\u00ab": "\u00eb",    # Ã« → ë (Noël)
        "\u00c3\u00ae": "\u00ee",    # Ã® → î (maître)
        "\u00c3\u00af": "\u00ef",    # Ã¯ → ï (naïve)
        "\u00c3\u00f4": "\u00f4",    # Ã´ → ô (hôtel)
        "\u00c3\u00f9": "\u00f9",    # Ã¹ → ù (où)
        "\u00c3\u00fb": "\u00fb",    # Ã» → û (sûr)
        
        # Double encoded French
        "\u00c3\u0083\u00c2\u00a9": "\u00e9",    # ÃƒÂ© → é
        "\u00c3\u0083\u00c2\u00a7": "\u00e7",    # ÃƒÂ§ → ç
        "\u00c3\u0083\u00c2\u00a0": "\u00e0",    # ÃƒÂ  → à
        
        # Common French words
        "cafÃ©": "café",
        "rÃ©sumÃ©": "résumé",
        "franÃ§ais": "français",
        "dÃ©jÃ ": "déjà",
    },
    
    # Spanish characters
    "spanish": {
        "\u00c3\u00b1": "\u00f1",    # Ã± → ñ (español, niño)
        "\u00c3\u00a1": "\u00e1",    # Ã¡ → á (sí, está)
        "\u00c3\u00a9": "\u00e9",    # Ã© → é (café, José)
        "\u00c3\u00ad": "\u00ed",    # Ã­ → í (así, país)
        "\u00c3\u00b3": "\u00f3",    # Ã³ → ó (información)
        "\u00c3\u00ba": "\u00fa",    # Ãº → ú (menú, Perú)
        "\u00c3\u00bc": "\u00fc",    # Ã¼ → ü (pingüino)
        
        # Double encoded Spanish
        "\u00c3\u0083\u00c2\u00b1": "\u00f1",    # ÃƒÂ± → ñ
        "\u00c3\u0083\u00c2\u00a1": "\u00e1",    # ÃƒÂ¡ → á
        "\u00c3\u0083\u00c2\u00ad": "\u00ed",    # ÃƒÂ­ → í
        
        # Common Spanish words
        "espaÃ±ol": "español",
        "niÃ±o": "niño",
        "JosÃ©": "José",
        "paÃ­s": "país",
    },
    
    # Portuguese characters
    "portuguese": {
        "\u00c3\u00a3": "\u00e3",    # Ã£ → ã (não, São)
        "\u00c3\u00b5": "\u00f5",    # Ãµ → õ (informações)
        "\u00c3\u00a1": "\u00e1",    # Ã¡ → á (está)
        "\u00c3\u00a2": "\u00e2",    # Ã¢ → â (você)
        "\u00c3\u00aa": "\u00ea",    # Ãª → ê (três)
        "\u00c3\u00b4": "\u00f4",    # Ã´ → ô (avô)
        "\u00c3\u00a7": "\u00e7",    # Ã§ → ç (coração)
        
        # Common Portuguese words
        "informaÃ§Ãµes": "informações",
        "SÃ£o": "São",
        "nÃ£o": "não",
        "coraÃ§Ã£o": "coração",
    },
    
    # Typography and symbols (universal)
    "typography": {
        # Unicode escape sequences for problematic characters
        "\u00e2\u20ac\u0153": "\u201c",    # â€œ → " (left double quote)
        "\u00e2\u20ac\ufffd": "\u201d",    # â€ → " (right double quote)
        "\u00e2\u20ac\u2122": "\u2019",    # â€™ → ' (right single quote)
        "\u00e2\u20ac\u201c": "\u2013",    # â€" → – (en dash)
        "\u00e2\u20ac\u201d": "\u2014",    # â€" → — (em dash)
        "\u00e2\u201a\u00ac": "\u20ac",    # â€š → € (euro symbol)
        "\u00e2\u2020\u2019": "\u2190",    # â† → ← (left arrow)
        "\u00e2\u2020\u2019": "\u2192",    # â†' → → (right arrow)
        
        # Common typography corruptions
        "donâ€™t": "don't",
        "canâ€™t": "can't",
        "wonâ€™t": "won't",
        "Iâ€™m": "I'm",
        "Iâ€™ll": "I'll",
        "Iâ€™ve": "I've",
    }
}


class ColoredOutput:
    """Cross-platform colored terminal output"""
    
    def __init__(self):
        self.colors_enabled = self._check_color_support()
    
    def _check_color_support(self):
        """Checks if colored output is supported"""
        if os.name == 'nt':  # Windows
            try:
                # Windows 10 supports ANSI Escape Codes
                os.system('color')
                return True
            except:
                return False
        else:  # Unix/Linux/Mac
            return True
    
    def colored(self, text, color):
        """Returns colored text if supported"""
        if not self.colors_enabled:
            return text
        
        colors = {
            'green': '\033[92m',
            'yellow': '\033[93m',
            'red': '\033[91m',
            'cyan': '\033[96m',
            'magenta': '\033[95m',
            'gray': '\033[90m',
            'blue': '\033[94m',
            'reset': '\033[0m'
        }
        
        return f"{colors.get(color, '')}{text}{colors['reset']}"


def detect_and_read_file(file_path):
    """
    Tries multiple encodings to read a file
    
    Args:
        file_path: Path to the file
        
    Returns:
        tuple: (content: str, detected_encoding: str) or (None, None)
    """
    encodings_to_try = ['utf-8', 'windows-1252', 'iso-8859-1', 'cp1252', 'latin1']
    
    for encoding in encodings_to_try:
        try:
            with open(file_path, 'r', encoding=encoding) as f:
                content = f.read()
                return content, encoding
        except UnicodeDecodeError:
            continue
        except Exception as e:
            print(f"Error reading {file_path} with {encoding}: {e}")
            continue
    
    return None, None


def get_language_patterns(languages):
    """
    Gets encoding patterns for specified languages
    
    Args:
        languages: List of language codes ('german', 'french', etc.)
        
    Returns:
        dict: Combined patterns for all specified languages
    """
    if not languages:
        # Default: use all available languages
        languages = list(ENCODING_FIXES.keys())
    
    combined_patterns = {}
    for lang in languages:
        if lang in ENCODING_FIXES:
            combined_patterns.update(ENCODING_FIXES[lang])
            
    return combined_patterns


def process_file(file_path, dry_run=False, patterns=None, output=None):
    """
    Processes a single file for encoding corrections
    
    Args:
        file_path: Path to the file
        dry_run: If True, no changes are saved
        patterns: Dictionary of encoding correction patterns
        output: ColoredOutput instance for colored output
        
    Returns:
        tuple: (number_of_replacements, file_was_changed)
    """
    try:
        # Try to read with multiple encodings
        content, detected_encoding = detect_and_read_file(file_path)
        
        if content is None:
            print(f"  {output.colored('✗ Could not read file (unknown encoding)', 'red')}")
            return 0, False
        
        print(f"  {output.colored(f'📝 Detected encoding: {detected_encoding}', 'blue')}")
        
        original_content = content
        total_replacements = 0
        language_stats = {}
        
        # Apply all encoding corrections
        for pattern, replacement in patterns.items():
            before_count = content.count(pattern)
            if before_count > 0:
                content = content.replace(pattern, replacement)
                total_replacements += before_count
                
                # Determine language for this pattern
                lang = "unknown"
                for language, lang_patterns in ENCODING_FIXES.items():
                    if pattern in lang_patterns:
                        lang = language
                        break
                
                if lang not in language_stats:
                    language_stats[lang] = 0
                language_stats[lang] += before_count
                
                print(f"    → {output.colored(pattern, 'yellow')} → {output.colored(replacement, 'green')} ({before_count} times, {lang})")
        
        # Save file if changes were made
        if content != original_content:
            if not dry_run:
                # Create backup
                backup_path = str(file_path) + '.backup'
                shutil.copy2(file_path, backup_path)
                
                # Write corrected file (always as UTF-8)
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                print(f"  {output.colored('✓ File repaired', 'green')} ({total_replacements} corrections)")
                
                # Show language breakdown
                if language_stats:
                    lang_summary = ", ".join([f"{lang}: {count}" for lang, count in language_stats.items()])
                    print(f"    Languages: {output.colored(lang_summary, 'cyan')}")
            else:
                print(f"  {output.colored('! Would be repaired', 'magenta')} ({total_replacements} corrections)")
            
            return total_replacements, True
        
        return 0, False
        
    except Exception as e:
        print(f"  {output.colored(f'✗ Error: {e}', 'red')}")
        return 0, False


def should_process_file(file_path, extensions):
    """
    Determines if a file should be processed based on its extension
    
    Args:
        file_path: Path to check
        extensions: Set of valid extensions
        
    Returns:
        bool: True if file should be processed
    """
    return file_path.suffix.lower() in extensions


def parse_extensions(extensions_str):
    """
    Parses comma-separated extensions string
    
    Args:
        extensions_str: String like ".html,.php,.css"
        
    Returns:
        set: Set of extensions
    """
    if not extensions_str:
        return DEFAULT_EXTENSIONS
    
    extensions = set()
    for ext in extensions_str.split(','):
        ext = ext.strip()
        if not ext.startswith('.'):
            ext = '.' + ext
        extensions.add(ext.lower())
    
    return extensions


def main():
    """Main function"""
    print("=" * 60)
    print("     International Multi-Language Encoding Fixer v2.0")
    print("=" * 60)
    print()
    
    # Check dependencies first
    print("Checking system requirements...")
    success, missing = check_dependencies()
    
    if not success:
        print()
        print("=" * 60)
        print("ABORT: Not all requirements satisfied.")
        print("=" * 60)
        sys.exit(1)
    
    print("✓ All required modules found.")
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} is compatible.")
    print()
    
    # System compatibility check
    check_system_compatibility()
    
    # Argument parsing
    parser = argparse.ArgumentParser(
        description='Repairs character encoding corruption in multiple languages',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python fix_encoding.py --dry-run
  python fix_encoding.py --path "/var/www/site"
  python fix_encoding.py --languages german,french --extensions .html,.php
  python fix_encoding.py --path "project/" --languages spanish,portuguese

Supported languages: german, french, spanish, portuguese, typography

⚠️  WARNING: ALWAYS CREATE BACKUPS BEFORE RUNNING WITHOUT --dry-run ⚠️
        """
    )
    parser.add_argument(
        '--file',
        default='',
        help='Single file to process (alternative to --path)'
    )
    parser.add_argument(
        '--path',
        default='.',
        help='Directory to search (default: current directory)'
    )
    parser.add_argument(
        '--dry-run', 
        action='store_true',
        help='Show what would be changed without modifying files'
    )
    parser.add_argument(
        '--languages',
        default='',
        help='Comma-separated language codes (e.g., german,french,spanish). Default: all languages'
    )
    parser.add_argument(
        '--extensions',
        default='',
        help='Comma-separated file extensions (e.g., .html,.php,.css). Default: common web files'
    )
    
    args = parser.parse_args()
    
    output = ColoredOutput()
    
    # Parse languages
    if args.languages:
        selected_languages = [lang.strip() for lang in args.languages.split(',')]
    else:
        selected_languages = list(ENCODING_FIXES.keys())
    
    # Parse extensions
    extensions = parse_extensions(args.extensions)
    
    # Get patterns for selected languages
    patterns = get_language_patterns(selected_languages)
    
    if not patterns:
        print(output.colored("✗ No valid language patterns found!", 'red'))
        print(f"Available languages: {', '.join(ENCODING_FIXES.keys())}")
        sys.exit(1)
    
    print(output.colored("Multi-language encoding repair started...", 'green'))
    if args.file:
        print(f"File: {output.colored(args.file, 'cyan')}")
    else:
        print(f"Directory: {output.colored(args.path, 'cyan')}")
    print(f"Dry-Run Mode: {output.colored(str(args.dry_run), 'yellow')}")
    print(f"Languages: {output.colored(', '.join(selected_languages), 'blue')}")
    if not args.file:
        print(f"File types: {output.colored(', '.join(sorted(extensions)), 'gray')}")
    print(f"Patterns loaded: {output.colored(str(len(patterns)), 'green')}")
    print()

    # Safety warnings
    if not args.dry_run:
        print(output.colored("⚠️  WARNING: This will modify your files!", 'red'))
        print(output.colored("⚠️  Backups will be created as .backup files", 'yellow'))
        print(output.colored("⚠️  Use --dry-run first to preview changes", 'yellow'))
        print()

    total_files = 0
    changed_files = 0
    total_replacements = 0
    language_totals = {}

    if args.file:
        # Single-file mode
        file_path = Path(args.file)
        if not file_path.is_file():
            print(output.colored(f"✗ File '{args.file}' does not exist!", 'red'))
            sys.exit(1)
        if file_path.suffix.lower() not in DEFAULT_EXTENSIONS:
            print(output.colored(f"⚠ Warning: '{file_path.suffix}' is not a supported extension — processing anyway.", 'yellow'))
        total_files = 1
        print(f"Checking: {output.colored(str(file_path), 'gray')}")
        replacements, changed = process_file(file_path, args.dry_run, patterns, output)
        total_replacements += replacements
        if changed:
            changed_files += 1
    else:
        # Directory mode
        search_path = Path(args.path)
        if not search_path.exists():
            print(output.colored(f"✗ Directory '{args.path}' does not exist!", 'red'))
            sys.exit(1)
        for file_path in search_path.rglob('*'):
            if file_path.is_file() and should_process_file(file_path, extensions):
                total_files += 1
                print(f"Checking: {output.colored(str(file_path), 'gray')}")
                replacements, changed = process_file(file_path, args.dry_run, patterns, output)
                total_replacements += replacements
                if changed:
                    changed_files += 1
    
    # Summary
    print()
    print(output.colored("=" * 60, 'green'))
    print(output.colored("                    SUMMARY", 'green'))
    print(output.colored("=" * 60, 'green'))
    print(f"Files checked: {output.colored(str(total_files), 'cyan')}")
    print(f"Files changed: {output.colored(str(changed_files), 'yellow')}")
    print(f"Total corrections: {output.colored(str(total_replacements), 'green')}")
    print(f"Languages processed: {output.colored(', '.join(selected_languages), 'blue')}")
    
    if args.dry_run:
        print()
        print(output.colored("DRY-RUN: No files were actually modified.", 'magenta'))
        print(output.colored("Run without --dry-run to apply changes.", 'magenta'))
    else:
        print()
        print(output.colored("Backups created as .backup files.", 'yellow'))
        print(output.colored("⚠️  Verify results before deleting backups!", 'red'))
    
    print()
    print(output.colored("Multi-language encoding repair completed! ✓", 'green'))


if __name__ == '__main__':
    main()
