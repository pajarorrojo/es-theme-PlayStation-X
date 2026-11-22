#!/usr/bin/env python3
# If you use this script in your theme, please mention or credit PlayStation-X:
# https://github.com/pajarorrojo/es-theme-PlayStation-X
"""Optional PlayStation-X points counter. Python 3 standard library only."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import shlex
import sys
import tempfile
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from xml.dom import minidom


def atomic_write(path, data, private=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(dir=path.parent, prefix='.' + path.name)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            stream.write(data)
        os.chmod(temporary, 0o600 if private else 0o644)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def points(data):
    if not isinstance(data, dict):
        raise ValueError('Invalid points response')
    result = {}
    for key in ('TotalPoints', 'TotalSoftcorePoints'):
        value = data.get(key)
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError('Invalid points response')
        result[key] = value
    rank = data.get('Rank')
    if isinstance(rank, int) and not isinstance(rank, bool) and rank > 0:
        result['Rank'] = rank
    for key in ('Friends', 'Followers', 'Following'):
        value = data.get(key)
        if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
            result[key] = value
    return result


def fetch_friends(config):
    offset = 0
    friends = 0
    while True:
        query = urllib.parse.urlencode({'y': config['api_key'].strip(),
                                        'u': config['username'].strip(), 'c': 500, 'o': offset})
        request = urllib.request.Request(
            'https://retroachievements.org/API/API_GetUsersFollowingMe.php?' + query,
            headers={'User-Agent': 'PlayStation-X-Optional-Counter/1.0'})
        with urllib.request.urlopen(request, timeout=12) as response:
            page = json.load(response)
        total = page.get('Total')
        results = page.get('Results')
        if (isinstance(total, bool) or not isinstance(total, int) or total < 0
                or not isinstance(results, list) or len(results) > 500
                or any(not isinstance(item, dict) or not isinstance(item.get('AmIFollowing'), bool)
                       for item in results)):
            raise ValueError('Invalid followers response')
        friends += sum(item['AmIFollowing'] for item in results)
        offset += len(results)
        if offset >= total:
            return {'Friends': friends, 'Followers': total}
        if not results:
            raise ValueError('Incomplete followers response')


def fetch(config):
    query = urllib.parse.urlencode({'y': config['api_key'].strip(), 'u': config['username'].strip()})
    request = urllib.request.Request(
        'https://retroachievements.org/API/API_GetUserPoints.php?' + query,
        headers={'User-Agent': 'PlayStation-X-Optional-Counter/1.0'})
    with urllib.request.urlopen(request, timeout=12) as response:
        data = json.load(response)
        if not isinstance(data, dict):
            raise ValueError('Invalid points response')
        result = points({
            'TotalPoints': data.get('Points'),
            'TotalSoftcorePoints': data.get('SoftcorePoints'),
        })
    query = urllib.parse.urlencode({'y': config['api_key'].strip(), 'u': config['username'].strip(),
                                    'g': 0, 'a': 0})
    request = urllib.request.Request(
        'https://retroachievements.org/API/API_GetUserSummary.php?' + query,
        headers={'User-Agent': 'PlayStation-X-Optional-Counter/1.0'})
    try:
        with urllib.request.urlopen(request, timeout=12) as response:
            summary = json.load(response)
        rank = summary.get('Rank')
        if isinstance(rank, int) and not isinstance(rank, bool) and rank > 0:
            result['Rank'] = rank
        else:
            result['Rank'] = None
    except (OSError, ValueError, AttributeError):
        pass
    try:
        result.update(fetch_friends(config))
    except (OSError, ValueError, AttributeError):
        pass
    try:
        query = urllib.parse.urlencode({'y': config['api_key'].strip(), 'u': config['username'].strip(), 'c': 1})
        request = urllib.request.Request(
            'https://retroachievements.org/API/API_GetUsersIFollow.php?' + query,
            headers={'User-Agent': 'PlayStation-X-Optional-Counter/1.0'})
        with urllib.request.urlopen(request, timeout=12) as response:
            following = json.load(response).get('Total')
        if isinstance(following, int) and not isinstance(following, bool) and following >= 0:
            result['Following'] = following
    except (OSError, ValueError, AttributeError):
        pass
    return result


def render(path, data=None, username=None):
    root = ET.Element('theme')
    ET.SubElement(root, 'formatVersion').text = '7'
    variables = ET.SubElement(root, 'variables')
    if data is not None and username:
        ET.SubElement(variables, 'ra.generated.username').text = username
    ET.SubElement(variables, 'ra.points.ready').text = 'true' if data is not None else 'false'
    ET.SubElement(variables, 'ra.rank.ready').text = 'true' if data is not None and data.get('Rank') is not None else 'false'
    ET.SubElement(variables, 'ra.friends.ready').text = 'true' if data is not None and data.get('Friends') is not None else 'false'
    for key in ('Followers', 'Following'):
        ET.SubElement(variables, 'ra.' + key.lower() + '.ready').text = 'true' if data is not None and data.get(key) is not None else 'false'
    if data is not None:
        ET.SubElement(variables, 'ra.points.softcore').text = str(data['TotalSoftcorePoints'])
        ET.SubElement(variables, 'ra.points.hardcore').text = str(data['TotalPoints'])
        if data.get('Rank') is not None:
            ET.SubElement(variables, 'ra.rank').text = '#' + str(data['Rank'])
        if data.get('Friends') is not None:
            ET.SubElement(variables, 'ra.friends').text = str(data['Friends'])
        for key in ('Followers', 'Following'):
            if data.get(key) is not None:
                ET.SubElement(variables, 'ra.' + key.lower()).text = str(data[key])
    with minidom.parseString(ET.tostring(root, encoding='utf-8')) as document:
        xml = document.toprettyxml(indent='  ')
    if path.is_file() and path.read_bytes() == xml.encode('utf-8'):
        return False
    atomic_write(path, xml)
    return True


def validate_theme(theme):
    try:
        contents = (theme / 'theme.xml').read_text(encoding='utf-8')
    except OSError as exc:
        raise ValueError('PlayStation-X theme.xml not found') from exc
    if 'PlayStation-X RetroAchievements addon identity: playstation-x-ra-v1' not in contents:
        raise ValueError('This addon requires the PlayStation-X theme')


def batocera_username(system_dir, require_active=True):
    settings = {}
    try:
        for line in (system_dir / 'batocera.conf').read_text(encoding='utf-8').splitlines():
            key, separator, value = line.partition('=')
            if separator and not key.lstrip().startswith('#'):
                settings[key.strip()] = value.strip()
    except OSError:
        return None
    username = settings.get('global.retroachievements.username', '')
    if not username or (require_active and (settings.get('global.retroachievements') != '1' or
            not (settings.get('global.retroachievements.password') or
                 settings.get('global.retroachievements.token')))):
        return None
    return username


def clear_previous_account_xml(config, username, theme):
    previous = config.get('linked_username_info') or config.get('username')
    if isinstance(previous, str) and previous.strip() and username and previous.strip().casefold() != username.casefold():
        (theme / 'retroachievements-addons' / 'ra-counter.generated.xml').unlink(missing_ok=True)
        return True
    return False


def run(config_path, theme, action, initial_data=None):
    validate_theme(theme)
    output = theme / 'retroachievements-addons' / 'ra-counter.generated.xml'
    config = json.loads(config_path.read_text(encoding='utf-8'))
    if action == 'disable':
        config['enabled'] = False
        atomic_write(config_path, json.dumps(config, indent=2) + '\n', True)
        render(output)
        return 0
    if action == 'enable':
        config['enabled'] = True
        atomic_write(config_path, json.dumps(config, indent=2) + '\n', True)
    if config.get('enabled') is not True:
        render(output)
        return 0
    username = batocera_username(config_path.parent.parent)
    account_changed = clear_previous_account_xml(config, username, theme)
    api_key = config.get('api_key', '').strip()
    if not username or not api_key or api_key == 'PASTE_YOUR_API_KEY_HERE':
        if not account_changed:
            render(output)
        print('Enable RetroAchievements and configure your account in Batocera and the API key in the addon.', file=sys.stderr)
        return 1
    if config.get('linked_username_info') != username or 'username' in config:
        config.pop('username', None)
        config['linked_username_info'] = username
        atomic_write(config_path, json.dumps(config, indent=2, ensure_ascii=False) + '\n', True)
    config['username'] = username
    cache_path = config_path.parent / 'points-cache.json'
    try:
        data = initial_data if initial_data is not None else fetch(config)
    except (OSError, ValueError):
        # Never print network exceptions: their URL can contain the API key.
        try:
            cached = json.loads(cache_path.read_text(encoding='utf-8'))
            if cached['username'].casefold() != username.casefold():
                raise ValueError('Account changed')
            data = points(cached['points'])
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            if not account_changed:
                render(output)
            print('Could not retrieve RetroAchievements data. Check the API key for the Batocera account, your connection, and RetroAchievements service availability.', file=sys.stderr)
            return 1
        render(output, data, username)
        print('Could not retrieve RetroAchievements data. Check the API key for the Batocera account, your connection, and RetroAchievements service availability. Retaining cached data.', file=sys.stderr)
        return 1
    if any(key not in data for key in ('Rank', 'Friends', 'Followers', 'Following')):
        try:
            cached = json.loads(cache_path.read_text(encoding='utf-8'))
            if cached['username'].casefold() == username.casefold():
                previous = points(cached['points'])
                for key in ('Rank', 'Friends', 'Followers', 'Following'):
                    if key in previous:
                        data.setdefault(key, previous[key])
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            pass
    cache = json.dumps({'username': username, 'points': data}) + '\n'
    if not cache_path.is_file() or cache_path.read_bytes() != cache.encode('utf-8'):
        atomic_write(cache_path, cache, True)
    print('RA points updated.' if render(output, data, username) else 'RA points unchanged.')
    return 0


def selected_theme_name(system_dir):
    settings = system_dir / 'configs/emulationstation/es_settings.cfg'
    try:
        contents = settings.read_text(encoding='utf-8-sig')
        # EmulationStation can save multiple top-level XML elements.
        settings = ET.fromstring('<settings>' + contents.split('?>', 1)[-1] + '</settings>')
    except (OSError, ET.ParseError):
        return None
    selected = settings.find(".//string[@name='ThemeSet']")
    return selected.get('value') if selected is not None else None


def active_theme(system_dir, theme):
    return selected_theme_name(system_dir) == theme.name


def manual_refresh_selected(system_dir):
    try:
        contents = (system_dir / 'configs/emulationstation/es_settings.cfg').read_text(encoding='utf-8-sig')
        settings = ET.fromstring('<settings>' + contents.split('?>', 1)[-1] + '</settings>')
        selected = settings.find(".//string[@name='subset.ra-refresh']")
        return selected is not None and selected.get('value') == 'manual'
    except (OSError, ET.ParseError):
        return False


def notify_points_update(system_dir, manual=False):
    try:
        settings = (system_dir / 'batocera.conf').read_text(encoding='utf-8')
        if not any(line.strip() == 'global.retroachievements=1' for line in settings.splitlines()):
            return
        language = 'en'
        for line in settings.splitlines():
            key, separator, value = line.partition('=')
            if separator and key.strip() == 'system.language':
                language = value.strip().split('.', 1)[0].replace('-', '_').split('_', 1)[0].lower()
        language_files = Path(__file__).resolve().parent.parent / '_theme_lang'
        translated = language_files / (language + '.xml')
        if language == 'en' or not translated.is_file():
            translated = language_files / 'default_en.xml'
        try:
            message = ET.parse(translated).findtext('variables/' + ('theme.ra.refresh.notice' if manual else 'theme.rapointsupdating'))
        except (OSError, ET.ParseError):
            message = None
        if not message:
            message = ('RetroAchievements changes detected. Refresh the game list.' if manual
                       else 'Changes detected in RetroAchievements… updating data')
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open('http://127.0.0.1:1234/notify',
                         data=message.encode('utf-8'), timeout=1):
            pass
    except OSError:
        # A missing notification must not prevent updating the counter.
        pass


def reload_gamelists(before_reload=None):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    server = 'http://127.0.0.1:1234'
    try:
        with opener.open(server + '/isIdle', timeout=2) as response:
            if response.status != 200:
                return False
        if before_reload is not None:
            before_reload()
        with opener.open(server + '/reloadgames', timeout=2) as response:
            return response.status == 200
    except OSError:
        return False


def hook_contents(event, dispatcher, config_path):
    log = shlex.quote(str(config_path.parent / 'last-refresh.log'))
    command = shlex.join(['python3', str(dispatcher), event, str(config_path)])
    if event == 'game-end':
        command = f'{command} </dev/null >{log} 2>&1 &'
    elif event == 'config-changed':
        command = f'{command} >/dev/null 2>&1'
    else:
        command = f'{command} >{log} 2>&1'
    return '#!/bin/sh\n' + command + '\n'


def install_hooks(system_dir, theme, config_path):
    dispatcher = config_path.parent / 'ra-dispatch.py'
    source = Path(__file__).with_name('ra-dispatch.py')
    atomic_write(dispatcher, source.read_text(encoding='utf-8'))
    for event in ('start', 'game-end', 'config-changed'):
        hook = system_dir / 'configs/emulationstation/scripts' / event / 'playstation-x-ra.sh'
        atomic_write(hook, hook_contents(event, dispatcher, config_path))
        hook.chmod(0o755)


def update_hooks_if_needed(system_dir, theme, config_path):
    dispatcher = config_path.parent / 'ra-dispatch.py'
    source = Path(__file__).with_name('ra-dispatch.py')
    try:
        if dispatcher.read_bytes() != source.read_bytes():
            raise ValueError('Dispatcher changed')
        for event in ('start', 'game-end', 'config-changed'):
            hook = system_dir / 'configs/emulationstation/scripts' / event / 'playstation-x-ra.sh'
            if hook.read_text(encoding='utf-8') != hook_contents(event, dispatcher, config_path) or not os.access(hook, os.X_OK):
                raise ValueError('Hook changed')
    except (OSError, ValueError):
        install_hooks(system_dir, theme, config_path)
        print('RetroAchievements addon events updated.')



def invalidate_previous_account(config_path, theme, username, clear_template=True):
    """Disable automatic updates when Batocera switches to another account."""
    if not username:
        return False
    config = json.loads(config_path.read_text(encoding='utf-8'))
    previous = config.get('linked_username_info') or config.get('username')
    output = theme / 'retroachievements-addons' / 'ra-counter.generated.xml'
    try:
        generated_username = ET.parse(output).findtext('variables/ra.generated.username')
    except (OSError, ET.ParseError):
        generated_username = None
    names = (previous, generated_username)
    if not any(isinstance(name, str) and name.strip() and name.strip().casefold() != username.casefold()
               for name in names):
        return False

    # Stop future automatic updates before removing any other files.
    config['enabled'] = False
    config['api_key'] = ''
    atomic_write(config_path, json.dumps(config, indent=2, ensure_ascii=False) + '\n', True)
    output.unlink(missing_ok=True)
    for filename in ('points-cache.json', 'reload-pending'):
        (config_path.parent / filename).unlink(missing_ok=True)
    template = theme / 'retroachievements-addons/api-ra.json'
    if clear_template and template.exists():
        template_config = json.loads(template.read_text(encoding='utf-8'))
        template_config['api_key'] = 'PASTE_YOUR_API_KEY_HERE'
        atomic_write(template, json.dumps(template_config, indent=2, ensure_ascii=False) + '\n')
    print('RetroAchievements account changed. Add the new account API key and install the addon again.')
    return True


def refresh(config_path, theme, action, system_dir, initial_data=None):
    automatic = action in ('start', 'game-end')
    if automatic and not active_theme(system_dir, theme):
        return 0

    if automatic:
        config = json.loads(config_path.read_text(encoding='utf-8'))
        if config.get('enabled') is not True:
            return 0
        if invalidate_previous_account(config_path, theme,
                                       batocera_username(system_dir, require_active=False)):
            return 0
        if action == 'game-end':
            time.sleep(1)

    output = theme / 'retroachievements-addons' / 'ra-counter.generated.xml'
    pending = config_path.parent / 'reload-pending'
    before = output.read_bytes() if output.is_file() else None
    result = run(config_path, theme, 'update' if automatic else action, initial_data)
    if result != 0:
        return result
    if action == 'enable' or output.read_bytes() != before:
        pending.touch()
    if pending.exists():
        if not active_theme(system_dir, theme):
            if action == 'enable':
                selected = selected_theme_name(system_dir)
                if selected:
                    print(f'Points saved for {theme.name}. The active theme is {selected}. '
                          'Run install from the active PlayStation-X copy to display them.', file=sys.stderr)
                else:
                    print(f'Points saved for {theme.name}. Select this theme in EmulationStation '
                          'and run install again to request a reload.', file=sys.stderr)
            return result
        if automatic and manual_refresh_selected(system_dir):
            if action == 'game-end':
                notify_points_update(system_dir, manual=True)
            pending.unlink()
            return result

        def announce_reload():
            notify_points_update(system_dir)
            # Keep the notification visible before requesting a reload.
            time.sleep(1)

        # At startup the web server may not be listening when the event runs.
        attempts = 6 if action == 'start' else 1
        for attempt in range(attempts):
            if action == 'game-end':
                before_reload = announce_reload
            elif action == 'enable':
                # Allow EmulationStation time to pick up the newly written XML.
                before_reload = lambda: time.sleep(3)
            else:
                before_reload = None
            if reload_gamelists(before_reload):
                if action == 'game-end':
                    # The HTTP request is asynchronous; give the first reload time
                    # to finish before testing a second request.
                    time.sleep(0.5)
                    if not reload_gamelists():
                        print('Second reload could not be requested; refresh the game list manually.', file=sys.stderr)
                        break
                    print('Second EmulationStation reload requested.')
                pending.unlink()
                print('EmulationStation reload requested.')
                break
            if attempt + 1 < attempts:
                time.sleep(2)
        else:
            print('Points saved. Refresh the game list to display them.', file=sys.stderr)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('install', 'update', 'enable', 'disable', 'start', 'game-end', 'config-changed'))
    parser.add_argument('--config', type=Path, default=Path('/userdata/system/playstation-x-ra-addon/config.json'))
    parser.add_argument('--theme', type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    try:
        system_dir = args.config.parent.parent
        if args.action in ('install', 'enable', 'update'):
            selected = selected_theme_name(system_dir)
            if not selected or selected in ('.', '..') or '/' in selected or '\\' in selected:
                print('Could not confirm the active theme. Select PlayStation-X in EmulationStation and try again.',
                      file=sys.stderr)
                return 1
            active_folder = system_dir.parent / 'themes' / selected
            if args.theme.resolve() != active_folder.resolve():
                print('This copy of the addon is inactive. Run the command from the active PlayStation-X theme.',
                      file=sys.stderr)
                return 1
        try:
            validate_theme(args.theme)
        except ValueError:
            print('This addon requires the PlayStation-X theme.', file=sys.stderr)
            return 1
        created_config = False
        initial_data = None
        replacement_key = None
        if args.action == 'install':
            template = args.theme / 'retroachievements-addons/api-ra.json'
            template_text = template.read_text(encoding='utf-8')
            template_key = json.loads(template_text).get('api_key', '').strip()
            username = batocera_username(system_dir)
            if not username:
                print('Enable RetroAchievements and sign in to your account in Batocera before installing.', file=sys.stderr)
                return 1
            if args.config.exists():
                current_config = json.loads(args.config.read_text(encoding='utf-8'))
                previous_key = current_config.get('api_key', '').strip()
                previous_user = current_config.get('linked_username_info') or current_config.get('username')
                changed = invalidate_previous_account(args.config, args.theme, username, clear_template=False)
                if changed:
                    if not template_key or template_key == 'PASTE_YOUR_API_KEY_HERE' or template_key == previous_key:
                        print('RetroAchievements account changed. Enter the new account API key in retroachievements-addons/api-ra.json and install again.', file=sys.stderr)
                        return 1
                elif not template_key or template_key == 'PASTE_YOUR_API_KEY_HERE':
                    # Reuse a saved key only when it is linked to this account.
                    if isinstance(previous_user, str) and previous_user.strip().casefold() == username.casefold():
                        template_key = previous_key
            if not template_key or template_key == 'PASTE_YOUR_API_KEY_HERE':
                print('Enter your Web API key in retroachievements-addons/api-ra.json before installing.', file=sys.stderr)
                return 1
            try:
                initial_data = fetch({'username': username, 'api_key': template_key})
            except (OSError, ValueError, AttributeError):
                print('Installation stopped: could not retrieve RetroAchievements data. Check the API key for the active Batocera account, your connection, and service availability.', file=sys.stderr)
                return 1
            if not args.config.exists():
                atomic_write(args.config, json.dumps({'api_key': template_key}, indent=2) + '\n', private=True)
                created_config = True
            else:
                replacement_key = template_key
        # Serialize the read, fetch, and write so an update cannot undo a disable.
        with (args.config.parent / '.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if replacement_key is not None:
                current = json.loads(args.config.read_text(encoding='utf-8'))
                if current.get('api_key') != replacement_key:
                    current['api_key'] = replacement_key
                    atomic_write(args.config, json.dumps(current, indent=2, ensure_ascii=False) + '\n', private=True)
            if args.action in ('start', 'game-end', 'config-changed'):
                update_hooks_if_needed(system_dir, args.theme, args.config)
            if args.action == 'config-changed':
                username = batocera_username(system_dir, require_active=False)
                invalidate_previous_account(args.config, args.theme, username)
                return 0
            action = 'enable' if args.action == 'install' else args.action
            result = refresh(args.config, args.theme, action, system_dir, initial_data)
            if args.action == 'install':
                if result == 0:
                    install_hooks(system_dir, args.theme, args.config)
                    # Keep the installed key private and clear the theme template.
                    template_config = json.loads(template.read_text(encoding='utf-8'))
                    if template_config.get('api_key', '').strip() == template_key:
                        template_config['api_key'] = 'PASTE_YOUR_API_KEY_HERE'
                        atomic_write(template, json.dumps(template_config, indent=2, ensure_ascii=False) + '\n')
                else:
                    if created_config:
                        args.config.unlink(missing_ok=True)
                    print('Installation incomplete. Check the API key and retry.', file=sys.stderr)
            return result
    except (OSError, ValueError, AttributeError):
        print('Counter failed. Check configuration, paths and write permissions.', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
