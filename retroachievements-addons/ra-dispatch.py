#!/usr/bin/env python3
"""Run the addon from the active compatible theme."""
import os
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


def main():
    if len(sys.argv) not in (3, 4):
        return 1
    action, config, *game = sys.argv[1:]
    if game and action != 'game-start':
        return 1
    config = Path(config)
    system = config.parent.parent
    try:
        contents = (system / 'configs/emulationstation/es_settings.cfg').read_text(encoding='utf-8-sig')
        settings = ET.fromstring('<settings>' + contents.split('?>', 1)[-1] + '</settings>')
        selected = settings.find(".//string[@name='ThemeSet']")
        name = selected.get('value', '') if selected is not None else ''
        if not name or name in ('.', '..') or '/' in name or '\\' in name:
            return 0
        theme = system.parent / 'themes' / name
        marker = 'PlayStation-X RetroAchievements addon identity: playstation-x-ra-v1'
        if marker not in (theme / 'theme.xml').read_text(encoding='utf-8'):
            return 0
        script = theme / 'retroachievements-addons' / 'ra-addon.py'
        if not script.is_file():
            return 0
        args = [sys.executable, str(script), action, '--theme', str(theme), '--config', str(config)]
        if game:
            args.extend(['--rom', game[0]])
        os.execv(sys.executable, args)
    except (OSError, ET.ParseError):
        return 0
    return 0


if __name__ == '__main__':
    sys.exit(main())
