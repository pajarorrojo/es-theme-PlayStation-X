#!/usr/bin/env python3
# If you use this script in your theme, please mention or credit PlayStation-X:
# https://github.com/pajarorrojo/es-theme-PlayStation-X
"""Optional PlayStation-X points counter. Python 3 standard library only."""
import argparse
from collections import defaultdict
import fcntl
import hashlib
import json
import os
from pathlib import Path
import random
import re
import shlex
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from xml.dom import minidom
from datetime import datetime, timezone


HOOK_EVENTS = ('start', 'game-start', 'game-end', 'config-changed')
GAME_AWARDS = {'beaten-softcore': 1, 'beaten-hardcore': 2, 'completed': 3, 'mastered': 4}
PROGRESS_IMPORT_VERSION = '1'

# SST Bold glyph outlines used by the generated per-game counters. Keeping the
# numbers as paths preserves the theme typography without SVG <text>, which
# NanoSVG does not render, and keeps this addon dependency-free on Batocera.
COUNTER_GLYPHS = {
    '0': ('M315 726Q382 726 433 700Q484 674 518 625.5Q552 577 569 508Q586 439 586 353Q586 267 569 199Q552 131 517.5 84Q483 37 432.5 12.5Q382-12 315-12Q182-12 113.5 83Q45 178 45 353Q45 439 62 508Q79 577 112.5 625.5Q146 674 197 700Q248 726 315 726ZM315 609Q282 609 257.5 590Q233 571 218.5 537Q204 503 197 456Q190 409 190 353Q190 297 197 251Q204 205 219 172.5Q234 140 257.5 122.5Q281 105 315 105Q349 105 372.5 122.5Q396 140 411.5 172.5Q427 205 434 251Q441 297 441 353Q441 409 434 456Q427 503 412 537Q397 571 372.5 590Q348 609 315 609Z', 631),
    '1': ('M338 0H192V576L59 497L7 606L190 714H338Z', 446),
    '2': ('M513 0H34V119Q129 202 191.5 261.5Q254 321 291 364.5Q328 408 343 442.5Q358 477 358 509Q358 556 326.5 582.5Q295 609 247 609Q211 609 171.5 596Q132 583 84 554L38 658Q84 690 142.5 708Q201 726 258 726Q313 726 358.5 712Q404 698 436 671.5Q468 645 486 604.5Q504 564 504 512Q504 464 488 421.5Q472 379 437.5 334Q403 289 348.5 236.5Q294 184 216 117H513Z', 557),
    '3': ('M118 423H196Q227 423 255 427.5Q283 432 304 443.5Q325 455 337 473.5Q349 492 349 520Q349 564 318 586.5Q287 609 236 609Q198 609 159.5 600Q121 591 78 570L42 683Q88 705 142.5 715.5Q197 726 252 726Q301 726 345.5 715Q390 704 423 681.5Q456 659 475.5 623Q495 587 495 538Q495 481 466 437.5Q437 394 373 373V371Q442 355 477 309Q512 263 512 204Q512 148 490.5 106.5Q469 65 431.5 39Q394 13 345.5 .5Q297-12 241-12Q184-12 126.5 0Q69 12 23 35L58 146Q148 105 234 105Q292 105 329 130Q366 155 367 208Q367 237 353 256Q339 275 315 286Q291 297 259.5 301.5Q228 306 194 306H118Z', 558),
    '4': ('M493 266H571V149H493V0H347V149H17V290L290 714H493ZM347 583H345L150 266H347Z', 598),
    '5': ('M376 220Q376 254 361 276.5Q346 299 320 312.5Q294 326 263.5 331Q233 336 202 336Q169 336 136 333.5Q103 331 68 326L89 714H489V597H218L207 446Q227 448 241 448.5Q255 449 268 449Q319 449 365 434.5Q411 420 446 392Q481 364 501 322.5Q521 281 521 228Q521 168 500 123Q479 78 441.5 48Q404 18 354.5 3Q305-12 250-12Q194-12 138-1.5Q82 9 31 32L66 143Q103 126 148 115.5Q193 105 235 105Q263 105 289 111Q315 117 334.5 130.5Q354 144 365 166Q376 188 376 220Z', 561),
    '6': ('M370 609Q326 609 293.5 594Q261 579 239.5 553Q218 527 205 491.5Q192 456 188 415H190Q218 444 258 460Q298 476 338 476Q395 476 438.5 458Q482 440 511.5 408.5Q541 377 556 333.5Q571 290 571 238Q571 184 552 138Q533 92 499 59Q465 26 416.5 7Q368-12 309-12Q230-12 177.5 19Q125 50 95.5 98.5Q66 147 54 207Q42 267 42 325Q42 410 61 483Q80 556 118.5 610Q157 664 218 695Q279 726 360 726Q395 726 433.5 720Q472 714 501 705L478 589Q455 597 428 603Q401 609 370 609ZM189 253Q189 227 196 201Q203 175 218 153Q233 131 256.5 117.5Q280 104 312 104Q364 104 396.5 141Q429 178 429 238Q429 263 422 286Q415 309 400.5 326.5Q386 344 364.5 354.5Q343 365 314 365Q284 365 261 355Q238 345 222 329Q206 313 197.5 293.5Q189 274 189 253Z', 603),
    '7': ('M30 714H503V597Q454 524 415.5 447.5Q377 371 350 294.5Q323 218 307.5 143.5Q292 69 286 0H137Q143 70 161 148Q179 226 206.5 305Q234 384 270 459Q306 534 347 597H30Z', 523),
    '8': ('M304 311Q284 311 262 304.5Q240 298 222.5 285Q205 272 193 251.5Q181 231 181 204Q181 155 216 128.5Q251 102 304 102Q357 102 392.5 128.5Q428 155 428 204Q428 231 416.5 251.5Q405 272 386.5 285Q368 298 346.5 304.5Q325 311 304 311ZM304 726Q353 726 397 714Q441 702 475.5 677.5Q510 653 530.5 617.5Q551 582 551 534Q551 470 522 431Q493 392 444 375V373Q469 363 493 347.5Q517 332 534.5 310.5Q552 289 563 259Q574 229 574 191Q574 141 553 103Q532 65 495.5 39.5Q459 14 409.5 1Q360-12 304-12Q248-12 199 1Q150 14 114 39.5Q78 65 57 103Q36 141 36 191Q36 229 46.5 258Q57 287 74.5 308.5Q92 330 115 344.5Q138 359 163 368V370Q115 391 86 431.5Q57 472 57 534Q57 581 77.5 617Q98 653 132 677Q166 701 210.5 713.5Q255 726 304 726ZM304 422Q325 422 345 428Q365 434 380 446Q395 458 404 476.5Q413 495 413 521Q413 565 383 589.5Q353 614 304 614Q258 614 227.5 590Q197 566 196 521Q196 495 205 476.5Q214 458 229 446Q244 434 263.5 428Q283 422 304 422Z', 609),
    '9': ('M232 104Q277 104 310 119Q343 134 364.5 160Q386 186 398 221.5Q410 257 414 298H412Q387 267 345.5 251.5Q304 236 264 237Q207 237 163 255Q119 273 90 304.5Q61 336 46 379.5Q31 423 31 475Q31 529 50 575.5Q69 622 103.5 655Q138 688 186 707Q234 726 293 726Q369 726 423 695.5Q477 665 506.5 615.5Q536 566 548 506Q560 446 560 388Q560 303 541 230Q522 157 483 103Q444 49 383.5 18.5Q323-12 240-12Q203-12 162-6.5Q121-1 89 8L111 124Q135 116 168 110Q201 104 232 104ZM413 460Q413 486 406 512.5Q399 539 384 560.5Q369 582 345.5 595.5Q322 609 290 609Q238 609 205.5 572Q173 535 173 475Q173 450 180 428Q187 406 201.5 387.5Q216 369 238 358.5Q260 348 289 348Q318 348 341 357.5Q364 367 380 383Q396 399 404.5 419Q413 439 413 460Z', 603),
    '/': ('M346 714H466L143 0H23Z', 489),
}
COUNTER_SCALE = 0.1355
CROWN_PATH = 'M4 10l6 4 6-8 6 8 6-4-3 11H7Z M8 25h16'


def atomic_write(path, data, private=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(dir=path.parent, prefix='.' + path.name)
    try:
        with os.fdopen(fd, 'wb') as stream:
            if isinstance(data, str):
                data = data.encode('utf-8')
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


def fetch_game_progress(config, game_id, *, session=None):
    query = urllib.parse.urlencode({'y': config['api_key'], 'u': config['username'], 'g': game_id, 'a': 1})
    request = urllib.request.Request(
        'https://retroachievements.org/API/API_GetGameInfoAndUserProgress.php?' + query,
        headers={'User-Agent': 'PlayStation-X-Optional-Counter/1.0'})
    with urllib.request.urlopen(request, timeout=12) as response:
        data = json.load(response)
    if not isinstance(data, dict) or str(data.get('ID')) != str(game_id):
        raise ValueError('Invalid game response')
    fields = {
        'total': data.get('NumAchievements'),
        'normal': data.get('NumAwardedToUser', 0),
        'hardcore': data.get('NumAwardedToUserHardcore', 0),
    }
    award = data.get('HighestAwardKind')
    if (any(type(value) is not int or value < 0 for value in fields.values())
            or max(fields['normal'], fields['hardcore']) > fields['total']):
        raise ValueError('Invalid achievement counts')
    progress = {name: str(value) for name, value in fields.items()}
    if isinstance(award, str) and award in GAME_AWARDS:
        progress['award'] = award
    elif 'HighestAwardKind' in data and award is None:
        progress['award'] = ''
    progress.update(game_metadata(data))
    achievements = data.get('Achievements')
    if isinstance(achievements, dict):
        unlock_dates = {}
        for mode, key in [('normal', 'DateEarned'), ('hardcore', 'DateEarnedHardcore')]:
            dates = [utc_date(a.get(key)) for a in achievements.values() if isinstance(a, dict)]
            unlock_dates[mode] = [date for date in dates if date]
        dates = unlock_dates['normal'] + unlock_dates['hardcore']
        if dates:
            latest = max(dates)
            progress['last_unlock'] = latest
            progress['last_unlock_mode'] = 'hardcore' if latest in unlock_dates['hardcore'] else 'softcore'
            progress['unlock_dates'] = unlock_dates
        if achievements and len(achievements) == fields['total']:
            progress.update(achievement_cards(data, session))
    return progress


def achievement_cards(data, session=None):
    """Keep only the badges and text needed for this game's ticker."""
    players = data.get('NumDistinctPlayers') or data.get('NumDistinctPlayersCasual')
    start, end = session or ('', '')
    latest = None
    earned = score = 0
    for key, item in data['Achievements'].items():
        if not isinstance(item, dict):
            return {}
        soft, hard = (utc_date(item.get(k)) for k in ('DateEarned', 'DateEarnedHardcore'))
        date = max(soft, hard)
        points = item.get('Points')
        if date and start and start <= date <= end:
            # A Hardcore unlock can populate both dates for the same achievement.
            earned += 1
            if type(points) is int and points >= 0:
                score += points
        title = item.get('Title')
        if not date or not isinstance(title, str) or not title.strip():
            continue
        card = {'title': title.strip()}
        if type(points) is int and points >= 0:
            card['points'] = points
        badge = str(item.get('BadgeName', ''))
        if re.fullmatch(r'[0-9]{1,14}', badge):
            card['badge'] = badge
        count = item.get('NumAwarded')
        if type(players) is int and players > 0 and type(count) is int and 0 <= count <= players:
            card['rate'] = 100 * count / players
        rank = (date, bool(hard and date == hard), str(key))
        if latest is None or rank > latest[0]:
            latest = rank, dict(card, mode='Hardcore' if rank[1] else 'Softcore')
    cards = {'latest': latest[1]} if latest else {}
    if not cards:
        return {}
    result = {'cards': json.dumps(cards, ensure_ascii=False, sort_keys=True)}
    if start and end:
        result['session_count'] = str(earned)
        result['session_points'] = str(score)
        result['session_mode'] = latest[1]['mode'] if earned else ''
        result['session_crown'] = ''
        award = data.get('HighestAwardKind')
        if isinstance(award, str) and award in GAME_AWARDS and start <= utc_date(data.get('HighestAwardDate')) <= end:
            result['session_crown'] = award
    return result


def utc_date(value):
    if not isinstance(value, str):
        return ''
    try:
        date = datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError:
        return ''
    if date.tzinfo is None:
        date = date.replace(tzinfo=timezone.utc)
    return date.astimezone(timezone.utc).isoformat(timespec='seconds')


def game_metadata(data):
    fields = {}
    if isinstance(data.get('Title'), str) and data['Title'].strip():
        fields['title'] = data['Title'].strip()
    for source, key in [('HighestAwardDate', 'award_date'), ('MostRecentAwardedDate', 'last_unlock')]:
        date = utc_date(data.get(source))
        if date:
            fields[key] = date
    return fields


def game_id_for_rom(system_dir, rom):
    # The game-start hook can receive a shell-escaped path inside quotes.
    paths = (Path(rom), Path(re.sub(r"""\\([\\ '"!$^&*(){}\[\]?;<>])""", r'\1', rom)))
    roms = system_dir.parent / 'roms'
    try:
        parts = paths[0].relative_to(roms).parts
        if len(parts) < 2:
            return None
    except ValueError:
        return None
    system = parts[0]
    folder = roms / system
    primary = folder / 'gamelist.xml'
    fallback = system_dir / 'configs/emulationstation/gamelists' / system / 'gamelist.xml'
    try:
        games = ET.parse(primary if primary.is_file() else fallback).getroot()
    except (OSError, ET.ParseError):
        return None
    for rom_path in dict.fromkeys(path.resolve() for path in paths):
        for game in games.findall('game'):
            path = game.findtext('path')
            if path and (folder / path).resolve() == rom_path:
                game_id = (game.findtext('cheevosId') or '').strip()
                return int(game_id) if game_id.isascii() and game_id.isdecimal() and int(game_id) > 0 else None
    return None


def library_lists(system_dir):
    rom_lists = (system_dir.parent / 'roms').glob('*/gamelist.xml')
    config_lists = (system_dir / 'configs/emulationstation/gamelists').glob('*/gamelist.xml')
    files = {path.parent.name: path for path in config_lists}
    files.update((path.parent.name, path) for path in rom_lists)
    return files


def library_games(system_dir):
    files = library_lists(system_dir)
    ids = set()
    systems = {}
    unreadable = set()
    for path in files.values():
        try:
            games = ET.parse(path).findall('game')
        except (OSError, ET.ParseError):
            unreadable.add(path.parent.name)
            print(f'Could not read the game list for {path.parent.name}.', file=sys.stderr)
            continue
        for game in games:
            game_id = game.findtext('cheevosId', '').strip()
            count = game.findtext('playcount', '').strip()
            last_played = game.findtext('lastplayed', '').strip()
            played = (count.isdecimal() and int(count) > 0) or last_played not in ('', '0', '19700101T000000')
            if game_id.isascii() and game_id.isdecimal() and int(game_id) > 0:
                systems.setdefault(int(game_id), set()).add(path.parent.name)
                if played:
                    ids.add(int(game_id))
    return sorted(ids), systems, unreadable


def request_progress_batch(request):
    for attempt in range(3):
        delay = 2 ** attempt
        try:
            with urllib.request.urlopen(request, timeout=12) as response:
                payload = json.load(response)
            if not isinstance(payload, dict):
                raise ValueError('Invalid game progress response')
            return payload
        except urllib.error.HTTPError as error:
            retry_after = (error.headers.get('Retry-After') or '') if error.headers else ''
            status = error.code
            error.close()
            if status not in (429, 500, 502, 503, 504) or attempt == 2:
                raise
            if retry_after.isascii() and retry_after.isdecimal():
                delay = max(delay, int(retry_after))
        except OSError:
            if attempt == 2:
                raise
        time.sleep(delay)


def fetch_bulk_game_progress(config, ids):
    updates = {}
    batch_size = 50
    for offset in range(0, len(ids), batch_size):
        batch = ids[offset:offset + batch_size]
        query = urllib.parse.urlencode({
            'y': config['api_key'], 'u': config['username'], 'i': ','.join(map(str, batch)),
        })
        request = urllib.request.Request(
            'https://retroachievements.org/API/API_GetUserProgress.php?' + query,
            headers={'User-Agent': 'PlayStation-X-Optional-Counter/1.0'})
        try:
            payload = request_progress_batch(request)
        except urllib.error.HTTPError as error:
            print(f'Game progress batch {offset // batch_size + 1} failed (HTTP {error.code}). '
                  'Keeping previous data.', file=sys.stderr)
            continue
        except (OSError, ValueError):
            print(f'Game progress batch {offset // batch_size + 1} failed. Keeping previous data.',
                  file=sys.stderr)
            continue
        for game_id in batch:
            game = payload.get(str(game_id))
            if not isinstance(game, dict):
                continue
            fields = {
                'total': game.get('NumPossibleAchievements'),
                'normal': game.get('NumAchieved'),
                'hardcore': game.get('NumAchievedHardcore'),
            }
            if (all(type(value) is int and value >= 0 for value in fields.values())
                    and fields['total'] > 0 and max(fields['normal'], fields['hardcore']) <= fields['total']):
                updates[game_id] = {name: str(value) for name, value in fields.items()}
    return updates


def fetch_game_awards(config):
    awards = {}
    offset = 0
    while True:
        query = urllib.parse.urlencode({
            'y': config['api_key'], 'u': config['username'], 'c': 500, 'o': offset,
        })
        request = urllib.request.Request(
            'https://retroachievements.org/API/API_GetUserCompletionProgress.php?' + query,
            headers={'User-Agent': 'PlayStation-X-Optional-Counter/1.0'})
        payload = request_progress_batch(request)
        total, results = payload.get('Total'), payload.get('Results')
        if type(total) is not int or total < 0 or not isinstance(results, list) or len(results) > 500:
            raise ValueError('Invalid completion progress page')
        for game in results:
            if not isinstance(game, dict):
                raise ValueError('Invalid completion progress entry')
            game_id, award = game.get('GameID'), game.get('HighestAwardKind')
            if type(game_id) is int and game_id > 0:
                progress = game_metadata(game)
                if isinstance(award, str) and award in GAME_AWARDS:
                    progress['award'] = award
                elif 'HighestAwardKind' in game and award is None:
                    progress['award'] = ''
                counts = {
                    'total': game.get('MaxPossible'),
                    'normal': game.get('NumAwarded'),
                    'hardcore': game.get('NumAwardedHardcore'),
                }
                if (all(type(value) is int for value in counts.values())
                        and 0 <= counts['hardcore'] <= counts['normal'] <= counts['total']
                        and counts['total'] > 0):
                    progress.update({name: str(value) for name, value in counts.items()})
                if progress:
                    awards[game_id] = progress
        offset += len(results)
        if offset >= total:
            return awards
        if not results:
            raise ValueError('Incomplete completion progress')


def save_history(config_path, theme, username, data, updates=None, library=None, library_totals=None,
                 *, expected_games=None):
    account = username.casefold()
    filename = hashlib.sha256(account.encode('utf-8')).hexdigest() + '.xml'
    path = config_path.parent / 'accounts' / filename
    backup = path.with_suffix('.xml.bak')
    mirror = theme / 'retroachievements-addons' / 'accounts' / filename

    def load(source):
        try:
            xml = source.read_text(encoding='utf-8')
            root = ET.fromstring(xml)
            if root.tag == 'retroachievements' and root.get('account') == account:
                return root, xml
        except (OSError, ET.ParseError):
            pass
        return None, None

    root, _ = load(path)
    if root is None:
        root, _ = load(backup)
    if root is None:
        root, _ = load(mirror)
    if root is None:
        root = ET.Element('retroachievements', account=account, version='1')
    root.set('username', username)
    if not root.get('tracking_since'):
        root.set('tracking_since', datetime.now(timezone.utc).isoformat(timespec='seconds'))
    profile = root.find('profile')
    if profile is None:
        profile = ET.SubElement(root, 'profile')
    for key, value in data.items():
        item = profile.find(key)
        if value is None:
            if item is not None:
                profile.remove(item)
        else:
            if item is None:
                item = ET.SubElement(profile, key)
            item.text = str(value)
    games = root.find('games')
    if games is None:
        games = ET.SubElement(root, 'games')
    by_id = {game.get('id'): game for game in games.findall('game')}
    for game_id, progress in (updates or {}).items():
        game = by_id.get(str(game_id))
        # Si una partida o importación ha cambiado el juego, prevalece el estado nuevo.
        if expected_games is not None and (game is None or game.attrib != expected_games.get(game_id)):
            continue
        if game is None:
            if progress == {'award': ''}:
                continue
            game = ET.SubElement(games, 'game', id=str(game_id))
            by_id[str(game_id)] = game
        progress = progress.copy()
        # A summary import can advance the counts without listing individual unlocks.
        changed_progress = any(k in progress and game.get(k) != progress[k]
                               for k in ('normal', 'hardcore', 'total', 'last_unlock'))
        if changed_progress and 'cards' not in progress:
            game.attrib.pop('cards', None)
        if (changed_progress or 'current_system' in progress) and 'session_count' not in progress:
            for key in ('session_count', 'session_points', 'session_crown', 'session_mode'):
                game.attrib.pop(key, None)
        if progress.get('last_unlock', game.get('last_unlock')) != game.get('last_unlock'):
            game.attrib.pop('last_unlock_mode', None)
        # Only dated unlocks since tracking began count towards monthly activity.
        # Replaying a game recomputes these counts rather than adding them twice.
        for mode, dates in progress.pop('unlock_dates', {}).items():
            months = {}
            for date in dates:
                if date > root.get('tracking_since'):
                    month = date[:7]
                    months[month] = months.get(month, 0) + 1
            for month, count in sorted(months.items()):
                activity = game.find(f"activity[@month='{month}']")
                if activity is None:
                    activity = ET.SubElement(game, 'activity', month=month)
                activity.set(mode, str(count))
        if 'current_system' in progress:
            names = set(game.get('systems', '').split())
            names.add(progress.pop('current_system'))
            progress['systems'] = ' '.join(sorted(names))
        if 'award' in progress and progress['award'] != game.get('award') and 'award_date' not in progress:
            game.attrib.pop('award_date', None)
        if any(game.get(key) != value for key, value in progress.items()):
            game.attrib.update(progress, updated=datetime.now(timezone.utc).isoformat(timespec='seconds'))
    if library is not None:
        systems, unreadable = library
        for game in games.findall('game'):
            if not game.get('id', '').isdecimal():
                continue
            previous = set(game.get('systems', '').split())
            names = systems.get(int(game.get('id')), set()) | (previous & unreadable)
            if names:
                game.set('systems', ' '.join(sorted(names)))
            else:
                game.attrib.pop('systems', None)
    catalog = root.find('library')
    if library_totals is not None and catalog is None and library is None:
        _, systems, unreadable = library_games(config_path.parent.parent)
        library = systems, unreadable
    if library is not None:
        systems, unreadable = library
        if catalog is None:
            catalog = ET.SubElement(root, 'library')
        for item in list(catalog):
            if item.get('system') not in unreadable:
                catalog.remove(item)
        totals = {}
        for names in systems.values():
            for name in names:
                totals[name] = totals.get(name, 0) + 1
        for name, count in sorted(totals.items()):
            ET.SubElement(catalog, 'games', system=name, total=str(count))
    if library_totals is not None and catalog is not None:
        library_totals.update((item.get('system'), int(item.get('total')))
                              for item in catalog.findall('games') if item.get('total', '').isdecimal())
    xml = ET.tostring(root, encoding='unicode', xml_declaration=True) + '\n'
    ET.fromstring(xml)
    for target in (path, mirror):
        _, current = load(target)
        if current != xml:
            atomic_write(target, xml, private=True)
    return games.findall('game')


def counter_svg(value):
    """Render an achievement fraction as a compact path-only SVG."""
    glyphs = []
    x = 8
    for character in value:
        path, advance = COUNTER_GLYPHS[character]
        glyphs.append(
            f'<path d="{path}" transform="translate({x:.3f} 99) '
            f'scale({COUNTER_SCALE} -{COUNTER_SCALE})"/>'
        )
        x += advance * COUNTER_SCALE
    paths = ''.join(glyphs)
    width = x + 6
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.3f}" height="110" '
        f'viewBox="0 0 {width:.3f} 110">'
        f'<g fill="#000" opacity=".55" transform="translate(2 3)">{paths}</g>'
        f'<g fill="#fff">{paths}</g></svg>\n'
    )


def completion_svg(normal, hardcore, total):
    """Combined completion bar: hardcore is a subset of total earned progress."""
    percent = max(1, int(normal * 100 / total + 0.5))
    digits = str(percent)
    scale = 0.132
    width = sum(COUNTER_GLYPHS[c][1] for c in digits) * scale + 60.5
    x = (583.2 - width) / 2
    glyphs = []
    for character in digits:
        path, advance = COUNTER_GLYPHS[character]
        glyphs.append(f'<path d="{path}" transform="translate({x:.3f} 101) scale({scale} -{scale})"/>')
        x += advance * scale
    glyphs.extend([
        f'<path d="M{x + 4.4:.3f} 93.5l47.3-82.5h5.5l-47.3 82.5z"/>',
        f'<circle cx="{x + 12.1:.3f}" cy="23.1" r="11"/><circle cx="{x + 48.4:.3f}" cy="82.5" r="11"/>',
    ])
    label = ''.join(glyphs)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="583.2" height="110" viewBox="0 0 583.2 110">'
        '<rect x="0" y="37.66" width="583.2" height="34.68" fill="#454343"/>'
        f'<rect x="0" y="37.66" width="{583.2 * normal / total:.3f}" height="34.68" fill="#29AAE3"/>'
        f'<rect x="0" y="37.66" width="{583.2 * hardcore / total:.3f}" height="34.68" fill="#F2BC00"/>'
        '<g fill="#000000" stroke="#000000" stroke-width="6" opacity=".8" transform="translate(5 6)">'
        + label + '</g><g fill="#FFFFFF">' + label + '</g></svg>\n'
    )


def counter_completion_svg(value, normal, hardcore, total):
    """Keep the gap independent of the fraction's intrinsic glyph width."""
    ET.register_namespace('', 'http://www.w3.org/2000/svg')
    counter = ET.fromstring(counter_svg(value))
    if normal == 0:
        return ET.tostring(counter, encoding='unicode') + '\n'
    count_width = float(counter.get('width'))
    bar = ET.fromstring(completion_svg(normal, hardcore, total))
    # A constant gap in the same coordinate system as the counter glyphs.
    group = ET.SubElement(counter, '{http://www.w3.org/2000/svg}g',
                          transform=f'translate({count_width + 70:.3f} 0)')
    group.extend(list(bar))
    width = count_width + 70 + 583.2
    counter.set('width', f'{width:.3f}')
    counter.set('viewBox', f'0 0 {width:.3f} 110')
    return ET.tostring(counter, encoding='unicode') + '\n'


def crown_svg(award):
    """Render one of the four RA completion states with the existing shadow."""
    filled = award in ('completed', 'mastered')
    color = '#F2BC00' if award in ('beaten-hardcore', 'mastered') else '#B0B0B0'
    fill = color if filled else 'none'
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32">'
        f'<path d="{CROWN_PATH}" fill="{"#000" if filled else "none"}" stroke="#000" '
        'stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" opacity=".18" '
        'transform="translate(.8 1.6)"/>'
        f'<path d="{CROWN_PATH}" fill="{"#000" if filled else "none"}" stroke="#000" '
        'stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" opacity=".30" '
        'transform="translate(.4 .9)"/>'
        f'<path d="{CROWN_PATH}" fill="{fill}" stroke="{color}" stroke-width="1.85" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>\n'
    )


def state_revision(path):
    try:
        return (path.parent / 'generated/state/revision').stat().st_size
    except FileNotFoundError:
        return 0


def published_ra_progress(output, xml):
    """Compare the displayed account data and per-game counters/crowns, excluding collection tickers."""
    if xml is None:
        return None
    try:
        variables = ET.fromstring(xml).find('variables')
    except ET.ParseError:
        return xml  # Replacing an unreadable publication also requires a reload.
    if variables is None:
        return None
    profile = {item.tag: item.text for item in variables}
    username = profile.get('ra.generated.username')
    manifest = None
    if username:
        account = hashlib.sha256(username.casefold().encode('utf-8')).hexdigest()
        try:
            files = json.loads((output.parent / 'generated' / account / '.manifest.json').read_bytes())
            # Collection membership can change on every exit. Compare cards by game instead.
            manifest = {k: v for k, v in files.items() if not k.startswith('cards/')}
        except (FileNotFoundError, ValueError, AttributeError):
            pass
    return profile, manifest


def publish_state(path, xml, assets_changed):
    # ThemeFileCache keeps XML by filename. Commit a new filename before ES is
    # asked to reload. Theme expressions can stat a file, but cannot read it.
    directory = path.parent / 'generated/state'
    revision = state_revision(path)
    current = directory / f'{revision}.xml'
    payload = xml.encode('utf-8')
    changed = assets_changed or not current.is_file() or current.read_bytes() != payload
    if changed:
        atomic_write(directory / f'{revision + 1}.xml', xml)
        atomic_write(directory / 'revision', '\n' * (revision + 1))
        # Keep the preceding publication for any reader that already selected it.
        if revision > 1:
            (directory / f'{revision - 1}.xml').unlink(missing_ok=True)
    if not path.is_file() or path.read_bytes() != payload:
        atomic_write(path, xml)
        changed = True
    return changed


def remove_account_state(path):
    path.unlink(missing_ok=True)
    directory = path.parent / 'generated/state'
    for snapshot in directory.glob('*.xml'):
        snapshot.unlink()
    # Keep the sequence across accounts so a cached filename is never reused.


def cache_badges(theme, updates, limit=6):
    """Fetch only public badge art. A missing image must never block progress."""
    directory = theme / 'retroachievements-addons/generated/badges'
    seen = set()
    for progress in updates.values():
        badge = latest_card(progress).get('badge', '')
        if not isinstance(badge, str) or not re.fullmatch(r'[0-9]{1,14}', badge) or badge in seen:
            continue
        seen.add(badge)
        target = directory / (badge + '.png')
        if target.is_file():
            continue
        if not limit:
            return
        limit -= 1
        request = urllib.request.Request(
            f'https://media.retroachievements.org/Badge/{badge}.png',
            headers={'User-Agent': 'PlayStation-X-Optional-Counter/1.0', 'Accept': 'image/png'})
        try:
            with urllib.request.urlopen(request, timeout=6) as response:
                png = response.read(256 * 1024 + 1)
            if len(png) <= 256 * 1024 and png.startswith(b'\x89PNG\r\n\x1a\n') and png.endswith(b'IEND\xaeB\x60\x82'):
                atomic_write(target, png)
        except urllib.error.HTTPError as error:
            if error.code != 404:
                return
        except OSError:
            return


def latest_card(game):
    if not game.get('cards'):
        return {}
    try:
        card = json.loads(game.get('cards')).get('latest')
    except (ValueError, AttributeError):
        return {}
    return card if isinstance(card, dict) and isinstance(card.get('title'), str) else {}


def card_text(value):
    # These strings become literals in ES's expression parser, not just XML text.
    value = ' '.join(value.split()).translate(str.maketrans('"{}$?', '”()＄？'))
    return ''.join(c for c in value if c.isprintable() and c not in '\ufffe\uffff')


def rarity_label(rate):
    # Older histories store a formatted percentage, including "<0.1%".
    try:
        value = float(str(rate).lstrip('<').rstrip('%'))
    except ValueError:
        return ''
    if not 0 <= value <= 100:
        return ''
    if value < 5:
        return 'ultraRare'
    if value < 10:
        return 'veryRare'
    if value < 20:
        return 'rare'
    return 'uncommon' if value <= 50 else 'common'


def achievement_line(card):
    title = card_text(card['title'])
    if 'points' in card:
        title += ' (' + str(card['points']) + ' ${ra.label.pts})'
    parts = [title]
    rarity = rarity_label(card.get('rate'))
    if rarity:
        parts.append('${ra.label.' + rarity + '}')
    if card.get('mode') in ('Softcore', 'Hardcore'):
        parts.append(card['mode'])
    return ' · '.join(parts)


def card_timeline(panel, start, end, cycle):
    # Restart on selection, including when moving backwards through a collection.
    for event in ('open', 'activateNext', 'activatePrev'):
        board = ET.SubElement(panel, 'storyboard', event=event, repeat='forever')
        def fade(begin, duration, initial, final):
            if duration > 0:
                ET.SubElement(board, 'animation', property='opacity', begin=str(begin),
                              duration=str(duration), mode='easeOut',
                              **{'from': str(initial), 'to': str(final)})
        fade(0, start, 0, 0)
        instant = start == 0 and event in ('activateNext', 'activatePrev')
        fade(start, 1 if instant else 350, 1 if instant else 0, 1)
        if panel.tag != 'container':
            ET.SubElement(board, 'animation', property='offsetY', begin=str(start),
                          duration='350', mode='easeOut', **{'from': '0.02', 'to': '0'})
        fade(end - 350, 350, 1, 0)
        if panel.tag != 'container':
            ET.SubElement(board, 'animation', property='offsetY', begin=str(end - 350),
                          duration='350', mode='easeOut', **{'from': '0', 'to': '-0.02'})
        fade(end, cycle - end, 0, 0)
    # Match the native ticker: retire the outgoing game's whole panel promptly.
    for event in ('deactivateNext', 'deactivatePrev'):
        board = ET.SubElement(panel, 'storyboard', event=event)
        ET.SubElement(board, 'animation', property='opacity', to='0',
                      duration='100', mode='linear')


def card_line_motion(line, start, end, cycle):
    """Move the inner row in its parent's coordinates, together with its badge."""
    for event in ('open', 'activateNext', 'activatePrev'):
        board = ET.SubElement(line, 'storyboard', event=event, repeat='forever')
        instant = start == 0 and event in ('activateNext', 'activatePrev')
        for begin, duration, initial, final in [
                (0, start, '0 0.4', '0 0.4'),
                (start, 1 if instant else 350, '0 0' if instant else '0 0.4', '0 0'),
                (end - 350, 350, '0 0', '0 -0.4'),
                (end, cycle - end, '0 -0.4', '0 -0.4')]:
            if duration > 0:
                ET.SubElement(board, 'animation', property='pos', begin=str(begin),
                              duration=str(duration), mode='easeOut',
                              **{'from': initial, 'to': final})


def ticker_rows(entries, badge_dir):
    rows = {}
    for game in sorted(entries, key=lambda g: g.get('id', '')):
        gid = game.get('id', '')
        card = latest_card(game)
        if not card or not re.fullmatch(r'[1-9][0-9]*', gid):
            continue
        badge = card.get('badge', '')
        if not isinstance(badge, str) or not re.fullmatch(r'[0-9]{1,14}', badge) or not (badge_dir / (badge + '.png')).is_file():
            badge = ''
        summary = ''
        count = game.get('session_count', '0')
        if count.isdecimal() and int(count) > 1:
            summary = count + ' (' + game.get('session_points', '0') + ' ${ra.label.pts})'
        mode = card.get('mode', '')
        rows[gid] = (achievement_line(card), badge, summary,
                     'F2BC00' if mode == 'Hardcore' else 'B0B0B0')
    return rows


def game_card_xml(entries, badge_dir):
    rows = ticker_rows(entries, badge_dir)
    if not rows:
        return None
    root = ET.Element('theme')
    ET.SubElement(root, 'formatVersion').text = '7'
    view = ET.SubElement(root, 'view', name='detailed, grid, gamecarousel')

    def selected(ids):
        return '{game:cheevos} && inlist("' + ','.join(ids) + '", tostring({game:cheevosId}))'

    for name, check in [('gameInfoEx, gameInfoEx2', '{game:gametime} > 0'),
                        ('gameInfoExNull', '{game:gametime} == 0')]:
        element = ET.SubElement(view, 'text', name=name, extra='static')
        ET.SubElement(element, 'visible').text = check + ' && ((' + selected(rows) + ') == 0)'

    # Keep the native info icon and match the system ticker's inline image layout.
    groups = {}
    for gid, (_, badge, summary, color) in rows.items():
        groups.setdefault((bool(badge), bool(summary), color if summary else ''), []).append(gid)
    for (has_badge, has_summary, trophy_color), ids in groups.items():
        duration = 4000
        start = duration if has_summary else 0
        stats_start = duration + start
        stats_end = stats_start + 2500
        cycle = stats_end + 2500
        # Bound the parser's ternary depth even for the All Games collection.
        for offset in range(0, len(ids), 24):
            group = ids[offset:offset + 24]
            suffix = str(group[0])

            def binding(column):
                cases = []
                for gid in group:
                    value = rows[gid][column]
                    if column == 1:
                        value = '${themePath}/retroachievements-addons/generated/badges/' + value + '.png'
                    cases.append(f'{{game:cheevosId}} == {gid} ? "{value}" : ')
                return ''.join(cases) + '""'

            def slide(tag, name, begin, end):
                element = ET.SubElement(view, tag, name='ra-' + name + '-' + suffix, extra='static',
                                        importProperties='ra-system-header', opacity='0',
                                        visible=selected(group))
                card_timeline(element, begin, end, cycle)
                return element

            if has_summary:
                summary = slide('container', 'session', duration, 2 * duration)
                summary.set('clipChildren', 'true')
                summary_line = ET.SubElement(summary, 'stackpanel', name='line', pos='0 0', size='1 1',
                                             orientation='horizontal', separator='0.19')
                heading = ET.SubElement(summary_line, 'text', name='label', importProperties='ra-system-header',
                                        zIndex='1', pos='0 0', size='0 1')
                ET.SubElement(heading, 'text').text = '${ra.label.session} · ${ra.label.unlocks}:'
                trophy_slot = ET.SubElement(summary_line, 'container', name='trophy-slot', zIndex='2', size='0.046 1')
                trophy = ET.SubElement(trophy_slot, 'image', name='trophy', pos='0.5 0.49', origin='0.5 0.5',
                                       maxSize='1 0.58', linearSmooth='true', color=trophy_color)
                ET.SubElement(trophy, 'path').text = '${themePath}/_theme_inc/images/trophy-picto.svg'
                count_text = ET.SubElement(summary_line, 'text', name='count', importProperties='ra-system-header',
                                           zIndex='3', pos='0 0', size='0 1')
                ET.SubElement(count_text, 'text').text = binding(2)
                card_line_motion(summary_line, duration, 2 * duration, cycle)
            panel = slide('container', 'latest', 0, duration)
            panel.set('clipChildren', 'true')
            line = ET.SubElement(panel, 'stackpanel', name='line', pos='0 0', size='1 1',
                                 orientation='horizontal', separator='0.10')
            label = ET.SubElement(line, 'text', name='label', importProperties='ra-system-header',
                                  zIndex='1', pos='0 0', size='0 1')
            ET.SubElement(label, 'text').text = '${ra.label.progress}:'
            if has_badge:
                slot = ET.SubElement(line, 'container', name='badge-slot', zIndex='2', size='0.07 1')
                image = ET.SubElement(slot, 'image', name='badge', pos='0.5 0.5', origin='0.5 0.5',
                                      maxSize='0.9 0.846', linearSmooth='true', roundCorners='0.08')
                ET.SubElement(image, 'path').text = binding(1)
            title = ET.SubElement(line, 'text', name='achievement', importProperties='ra-system-header',
                                  zIndex='3', pos='0 0', size='0 1')
            ET.SubElement(title, 'text').text = binding(0)
            card_line_motion(line, 0, duration, cycle)
            stats = slide('text', 'stats', stats_start, stats_end)
            ET.SubElement(stats, 'text').text = ('{game:gametime} > 0 ? "${theme-timesPlayedLabel} " + {game:playcount}'
                                                ' + "  •  ${theme-gameTimeLabel} " + {game:gametime}.expandseconds()'
                                                ' : "${theme-timesPlayedLabel} 0"')
            played = slide('text', 'played', stats_end, cycle)
            ET.SubElement(played, 'text').text = ('{game:gametime} > 0 ? "${theme-lastplayedLabel}: "'
                                                  ' + {game:lastplayed}.elapsed().proper() : "${theme-timesPlayedLabel} " + {game:playcount}')
    return ET.tostring(root, encoding='unicode') + '\n'


def sync_game_assets(path, username, games, card_files=None):
    """Build the disposable O(1) lookup cache used by the game carousel."""
    account = hashlib.sha256(username.casefold().encode('utf-8')).hexdigest()
    relative_root = Path('retroachievements-addons') / 'generated' / account
    root = path.parent.parent / relative_root
    desired = dict(card_files or {})
    data_ids = set()
    crown_ids = set()

    for game in games:
        game_id = game.get('id', '')
        if not game_id.isascii() or not game_id.isdecimal() or int(game_id) <= 0:
            continue
        award = game.get('award')
        if award in GAME_AWARDS:
            desired[Path('crown') / f'{game_id}.svg'] = crown_svg(award)
            crown_ids.add(game_id)

        values = (game.get('normal', ''), game.get('hardcore', ''), game.get('total', ''))
        if not all(value.isascii() and value.isdecimal() for value in values):
            continue
        normal, hardcore, total = map(int, values)
        if total <= 0 or not 0 <= hardcore <= normal <= total:
            continue
        # Batocera's local play history is shared across RA accounts.  Do not
        # populate an account with thousands of zeroes belonging to another.
        if game.get('played_on_account') != 'true' and normal == 0 and hardcore == 0:
            continue
        data_ids.add(game_id)
        desired[Path('data') / f'{game_id}.flag'] = '1\n'
        if normal > 0:
            desired[Path('completion') / f'{game_id}.svg'] = completion_svg(normal, hardcore, total)
        if normal > hardcore > 0:
            desired[Path('soft') / f'{game_id}.svg'] = counter_svg(f'{normal}/{total}')
            desired[Path('hard') / f'{game_id}.svg'] = counter_svg(f'{hardcore}/{total}')
            desired[Path('row-soft') / f'{game_id}.svg'] = counter_completion_svg(f'{normal}/{total}', normal, hardcore, total)
            desired[Path('row-hard') / f'{game_id}.svg'] = counter_completion_svg(f'{hardcore}/{total}', normal, hardcore, total)
        else:
            # Zero progress keeps the theme's yellow trophy; gray means earned
            # Softcore progress with no earned Hardcore counterpart.
            mode = 'fixed-gold' if hardcore > 0 or normal == 0 else 'fixed-gray'
            desired[Path(mode) / f'{game_id}.svg'] = counter_svg(f'{normal}/{total}')
            desired[Path('row-' + mode) / f'{game_id}.svg'] = counter_completion_svg(f'{normal}/{total}', normal, hardcore, total)

    changed = False
    root.mkdir(parents=True, exist_ok=True)
    manifest_path = root / '.manifest.json'
    manifest = {relative.as_posix(): hashlib.sha256(contents.encode('utf-8')).hexdigest()
                for relative, contents in desired.items()}
    try:
        previous_manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        if not isinstance(previous_manifest, dict) or not all(
                isinstance(key, str) and isinstance(value, str)
                and not Path(key).is_absolute() and '..' not in Path(key).parts
                for key, value in previous_manifest.items()):
            raise ValueError('Invalid generated asset manifest')
    except (OSError, ValueError, TypeError):
        previous_manifest = {}
        # A missing manifest means the previous generation may have been
        # interrupted.  Inspect that one legacy state once, then future
        # updates compare only the single manifest instead of every asset.
        for item in root.rglob('*'):
            if item.is_file() and item != manifest_path:
                relative = item.relative_to(root).as_posix()
                try:
                    previous_manifest[relative] = hashlib.sha256(item.read_bytes()).hexdigest()
                except OSError:
                    pass
    for relative in previous_manifest.keys() - manifest.keys():
        (root / relative).unlink(missing_ok=True)
        changed = True
    for relative, contents in desired.items():
        target = root / relative
        if (previous_manifest.get(relative.as_posix()) != manifest[relative.as_posix()]
                or not target.is_file()):
            atomic_write(target, contents)
            changed = True
    serialized_manifest = json.dumps(manifest, sort_keys=True, separators=(',', ':')) + '\n'
    try:
        manifest_matches = manifest_path.read_text(encoding='utf-8') == serialized_manifest
    except OSError:
        manifest_matches = False
    if not manifest_matches:
        atomic_write(manifest_path, serialized_manifest)
        changed = True
    for directory in sorted((item for item in root.rglob('*') if item.is_dir()), reverse=True):
        try:
            directory.rmdir()
        except OSError:
            pass
    return relative_root.as_posix(), bool(data_ids), bool(crown_ids), changed


def genre_catalog():
    # Batocera resources/genres.xml supplies both ScreenScraper IDs and localized names.
    path = Path('/usr/share/emulationstation/resources/genres.xml')
    if not path.is_file():
        path = Path(__file__).with_name('genres.xml')
    genres = {node.findtext('id'): node for node in ET.parse(path).findall('genre')}
    names = {}
    for key, node in genres.items():
        parent = genres.get(node.findtext('parent'), node)
        slug = re.sub("[ ',-]|game", '', parent.findtext('nom_en').lower())
        if parent.findtext('id') in ('32', '33', '34', '35'):
            continue  # Batocera reserves these IDs in its auto-collection builder.
        collection = '_' + slug
        for label in node:
            if label.text and (label.tag.startswith('nom_') or label.tag == 'altname'):
                name = label.text.casefold()
                if parent is node or label.tag == 'altname':
                    names[name] = collection
                else:
                    names.setdefault(name, collection)
                    prefix = parent.findtext(label.tag)
                    if prefix:
                        names[prefix.casefold() + ' / ' + name] = collection
    return names


def automatic_groups(game, genre_names):
    # ES builds GenreIds from the localized genre text. The legacy <genreid>
    # uses a different numbering scheme and may contradict the displayed genre.
    groups = set()
    genre = game.findtext('genre', '').strip().casefold()
    for part in ([genre] if genre in genre_names else genre.split(',')):
        part = part.strip()
        terms = [part] if part in genre_names else reversed(part.split('/'))
        for term in terms:
            if term.strip() in genre_names:
                groups.add(genre_names[term.strip()])
                break
    groups.update(('all', 'retroachievements'))
    if game.findtext('favorite', '').lower() in ('true', '1'):
        groups.add('favorites')
    if not game.findtext('playcount', '').strip(' 0'):
        groups.add('neverplayed')
    players = re.fullmatch(r'(\d+)(?:-(\d+)|(\+))?', game.findtext('players', '').strip())
    if players:
        number, end, plus = players.groups()
        low = int(number) if end or plus else 1
        high = 99999 if plus else int(end or number)
        groups.update(f'{n}players' for n in (2, 4) if low <= n <= high)
    return sorted(groups)


def arcade_system_names(system_dir):
    # Also usable when inspecting a mounted userdata share without the OS resources.
    names = {'arcade', 'mame', 'fbneo', 'naomi', 'atomiswave'}
    for path in (Path('/usr/share/emulationstation/es_systems.cfg'),
                 *sorted((system_dir / 'configs/emulationstation').glob('es_systems*.cfg'))):
        try:
            systems = ET.parse(path).findall('system')
        except (OSError, ET.ParseError):
            continue
        for system in systems:
            name = system.findtext('name')
            platforms = system.findtext('platform')
            if name and platforms:
                if 'arcade' in re.split(r'[,\s]+', platforms):
                    names.add(name)
                else:
                    names.discard(name)
    return names


def collection_games(system_dir, games_by_id, cache_path=None, *, sources=None, most_played=None):
    """Resolve collection members to account progress using Batocera's local lists."""
    roms = system_dir.parent / 'roms'
    definitions = system_dir / 'configs/emulationstation/collections'
    manual = defaultdict(set)
    filters = {}
    for path in sorted(definitions.glob('custom-*.cfg')):
        try:
            lines = path.read_text(encoding='utf-8-sig').splitlines()
        except (OSError, UnicodeError):
            continue
        for line in lines:
            entry = Path(line.strip())
            if entry.is_relative_to('/userdata/roms'):
                entry = roms / entry.relative_to('/userdata/roms')
            elif not entry.is_absolute():
                entry = system_dir.parent / entry
            manual[os.path.normpath(entry)].add(path.stem[7:])
    for path in sorted(definitions.glob('*.xcc')):
        try:
            rule = ET.parse(path).getroot()
        except (OSError, ET.ParseError):
            continue
        if rule.tag == 'filter' and [node.tag for node in rule] == ['text']:
            terms = (t.strip().casefold() for t in rule.findtext('text', '').split(','))
            filters[path.stem] = tuple(t for t in terms if t)

    # Cache only gamelist metadata. Account progress, collection rules and ROM
    # presence are checked afresh, including after an account or library change.
    previous = {}
    if cache_path is not None:
        try:
            previous = json.loads(cache_path.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            pass
    genre_names = genre_catalog()
    arcade = arcade_system_names(system_dir)
    recent = []
    recent_scores = {}
    index = {}
    members = defaultdict(set)
    for system, path in library_lists(system_dir).items():
        try:
            stat = path.stat()
            stamp = [3, str(path), stat.st_mtime_ns, stat.st_size]
            cached = previous.get(system) if isinstance(previous, dict) else None
            if isinstance(cached, dict) and cached.get('stamp') == stamp and isinstance(cached.get('rows'), list):
                rows = cached['rows']
                played = cached['played']
            else:
                rows, played = [], []
                for game in ET.parse(path).findall('game'):
                    game_id = game.findtext('cheevosId', '').strip()
                    filename = game.findtext('path', '').strip()
                    if not filename:
                        continue
                    count = game.findtext('playcount', game.get('playcount', '0'))
                    seconds = game.findtext('gametime', game.get('gametime', '0'))
                    count = int(count) if count.isdecimal() else 0
                    seconds = int(seconds) if seconds.isdecimal() else 0
                    game_id = str(int(game_id)) if game_id.isascii() and game_id.isdecimal() and int(game_id) else ''
                    if game_id or count or seconds:
                        rows.append([game_id, filename, game.findtext('name') or Path(filename).stem,
                                     automatic_groups(game, genre_names), game.findtext('arcadesystemname', ''),
                                     seconds, count])
                    if count:
                        played.append([game.findtext('lastplayed', game.get('lastplayed', '')), filename, game_id])
        except (OSError, ET.ParseError):
            continue
        index[system] = {'stamp': stamp, 'rows': rows, 'played': played}
        recent.extend((date, system, filename, game_id) for date, filename, game_id in played)
        for game_id, filename, name, groups, arcade_board, seconds, count in rows:
            tracked = game_id in games_by_id
            if not tracked and not (most_played is not None and (seconds or count)):
                continue
            rom = roms / system / filename
            if not rom.exists():
                continue
            groups = set(groups)
            if not game_id:
                groups.discard('retroachievements')
            if system in arcade:
                groups.add('arcade')
                if arcade_board:
                    groups.add('z' + arcade_board)
            groups.update(manual.get(os.path.normpath(rom), ()))
            title = name.casefold()
            groups.update(collection for collection, terms in filters.items() if any(term in title for term in terms))
            score = (seconds, 0 if seconds else count)
            for group in groups:
                if tracked:
                    members[group].add(game_id)
                    if sources is not None:
                        sources[group][game_id].add(system)
                if most_played is not None and score > most_played.get(group, ((0, 0),))[0]:
                    most_played[group] = (score, name, system)
            if most_played is not None and count:
                recent_scores[system, filename] = (score, name, system)
    # The frontend trims the global recent list before filtering for account progress.
    count = 0
    for _, system, filename, game_id in sorted(recent, reverse=True):
        if (roms / system / filename).exists():
            if game_id in games_by_id:
                members['recent'].add(game_id)
                if sources is not None:
                    sources['recent'][game_id].add(system)
            candidate = recent_scores.get((system, filename))
            if candidate and candidate[0] > most_played.get('recent', ((0, 0),))[0]:
                most_played['recent'] = candidate
            count += 1
            if count == 50:
                break
    if cache_path is not None and previous != index:
        atomic_write(cache_path, json.dumps(index, ensure_ascii=False), private=True)
    return members


def nearby_hardcore_goal(progress, system_dir, system, installed_ids=None):
    candidates = []
    for game in progress:
        remaining = int(game.get('total')) - int(game.get('hardcore'))
        unlocked = utc_date(game.get('last_unlock'))
        if game.get('title') and remaining in (1, 2, 3):
            title = game.get('ra.original-title', game.get('title'))
            platforms = game.get('ra.platforms', '').split(', ')
            systems = platforms if platforms and platforms[0] else game.get('systems', '').split()
            display_system = system if system in systems else (systems[0] if systems else system)
            candidates.append((unlocked, game.get('id'), remaining, title,
                              int(game.get('total')), display_system))
    if not candidates:
        return None

    if installed_ids is None:
        # Check only systems with recent candidates, and only during addon updates.
        folder = system_dir.parent / 'roms' / system
        gamelist = folder / 'gamelist.xml'
        if not gamelist.is_file():
            gamelist = system_dir / 'configs/emulationstation/gamelists' / system / 'gamelist.xml'
        try:
            entries = ET.parse(gamelist).findall('game')
        except (OSError, ET.ParseError):
            installed_ids = set()
        else:
            ids = {item[1] for item in candidates}
            installed_ids = set()
            for entry in entries:
                game_id = entry.findtext('cheevosId', '').strip()
                path = entry.findtext('path', '').strip()
                if game_id in ids and path and (folder / path).exists():
                    installed_ids.add(game_id)
    eligible = [candidate for candidate in candidates if candidate[1] in installed_ids]
    if not eligible:
        return None
    _, _, remaining, title, total, display_system = random.choice(eligible)
    hardcore = total - remaining
    return ('${ra.label.near' + str(remaining) + '}',
            f'{hardcore}/{total}', f'{title} [{display_system}]')


def latest_unlock_mode(game):
    mode = game.get('last_unlock_mode')
    if mode in ('softcore', 'hardcore'):
        return mode
    if game.get('hardcore') == '0':
        return 'softcore'
    if game.get('normal') and game.get('hardcore') == game.get('normal'):
        return 'hardcore'
    return 'unknown'


def system_summaries(root, games, library_totals=None, system_dir=None, cache_path=None, missing_modes=None, card_files=None, badge_dir=None):
    by_system = {}
    for game in games:
        for system in game.get('systems', '').split():
            if re.fullmatch(r'[a-zA-Z0-9_.-]+', system):
                by_system.setdefault(system, []).append(game)

    collections = {}
    sources = defaultdict(lambda: defaultdict(set))
    most_played = {}
    if system_dir is not None:
        by_id = {game.get('id'): game for game in games if game.get('id')}
        collections = collection_games(system_dir, by_id, cache_path, sources=sources, most_played=most_played)
        for name, ids in collections.items():
            if name not in by_system:
                by_system[name] = []
                for game_id in sorted(ids):
                    entry = ET.Element('game', dict(by_id[game_id].attrib))
                    platforms = ', '.join(sorted(sources[name][game_id]))
                    if entry.get('title'):
                        entry.set('ra.original-title', entry.get('title'))
                        entry.set('ra.platforms', platforms)
                        entry.set('title', f"{entry.get('title')} [{platforms}]")
                    by_system[name].append(entry)

    for system in sorted(by_system.keys() | (library_totals or {}).keys() | most_played.keys() | {'recent'}):
        if not re.fullmatch(r"[\w .&!():+’'-]+", system):
            continue
        entries = by_system.get(system, [])
        quote = '"' if "'" in system else "'"
        variables = ET.SubElement(root, 'variables', {'if': f'{{system.name}} == {quote}{system}{quote}'})

        def put(key, value):
            ET.SubElement(variables, 'ra.system.' + key).text = str(value)

        put('ready', 'true')
        if card_files is not None and system != 'neverplayed':
            # Recent membership is held in memory by ES until gamelists are saved.
            # Bind by the selected game's ID so cached progress works immediately.
            content = game_card_xml(games if system == 'recent' else entries, badge_dir)
            if content:
                filename = hashlib.sha256(content.encode()).hexdigest() + '.xml'
                card_files[Path('cards') / filename] = content
                put('cards', filename)
                put('cards.v2.ready', 'true')
        if system in most_played:
            _, title, platform = most_played[system]
            put('mostPlayed', f'{title} [{platform}]')
            put('mostPlayed.ready', 'true')
        if system in (library_totals or {}):
            put('library.suffix', '/' + str(library_totals[system]))
        put('mastered', sum(g.get('award') == 'mastered' for g in entries))
        progress = []
        for game in entries:
            values = [game.get(key, '') for key in ('hardcore', 'normal', 'total')]
            if all(value.isascii() and value.isdecimal() for value in values):
                hard, normal, total = map(int, values)
                if 0 <= hard <= normal <= total and normal > 0:
                    progress.append(game)
        for mode in ('normal', 'hardcore'):
            counts = [int(g.get(mode)) for g in progress]
            put(mode + '.unlocks', sum(counts))
            # RA keeps completion awards even when the achievement set grows.
            completed = {g.get('id') for g in entries if g.get('award') in GAME_AWARDS}
            completed.update(g.get('id') for g in progress if int(g.get(mode)) == int(g.get('total')))
            put(mode + '.completed', len(completed))
            put(mode + '.games', sum(c > 0 for c in counts))

        # Cada juego cuenta una sola vez, aunque tenga varias ROM en la colección.
        awards = {g.get('id'): g.get('award') for g in entries
                  if g.get('id') and g.get('award') in GAME_AWARDS}
        highlights = []
        if awards:
            total = len(awards)
            suffix = f' [{total}]:' if total > 2 else ':'
            highlights.append('${ra.label.completedGames}' + suffix)
            for award in GAME_AWARDS:
                put('crowns.' + award, sum(value == award for value in awards.values()))
            put('crowns.ready', 'true')

        if system == 'neverplayed':
            if highlights:
                put('hit1', highlights[0])
            put('slots', len(highlights))
            continue

        dated = [g for g in entries if g.get('title')]
        crown = max((g for g in dated if g.get('award') in GAME_AWARDS and g.get('award_date')),
                    key=lambda g: (g.get('award_date'), g.get('id')), default=None)
        latest = max((g for g in progress if g.get('title') and g.get('last_unlock')),
                     key=lambda g: (g.get('last_unlock'), g.get('id')), default=None)
        put('crown.slot', 0)
        put('near.slot', 0)
        put('near.count', '')
        put('near.title', '')
        if crown is not None:
            labels = {'beaten-softcore': 'Beaten (casual)', 'beaten-hardcore': 'Beaten (hardcore)',
                      'completed': 'Completed', 'mastered': 'Mastered'}
            put('crown.id', crown.get('id'))
            put('crown.slot', len(highlights) + 1)
            highlights.append('${ra.label.crown} · ' + crown.get('title') + ' · ' + labels[crown.get('award')])
        if system_dir is not None:
            goal = nearby_hardcore_goal(progress, system_dir, system, collections.get(system))
            if goal:
                put('near.slot', len(highlights) + 1)
                put('near.count', goal[1])
                put('near.title', '· ' + goal[2])
                highlights.append(goal[0] + ' ·')
        if latest is not None and latest is not crown:
            mode = latest_unlock_mode(latest)
            if mode == 'unknown' and missing_modes is not None:
                missing_modes.add(int(latest.get('id')))
            put('latest.mode', mode)
            put('latest.slot', len(highlights) + 1)
            put('latest.count', latest.get('normal') + '/' + latest.get('total'))
            put('latest.title', '· ' + latest.get('title'))
            highlights.append('${ra.label.progress} ·')
        for index, title in enumerate(highlights, start=1):
            put('hit' + str(index), title)
        put('slots', len(highlights))


def render(path, data=None, username=None, games=(), library_totals=None, system_dir=None, cache_path=None, recover_modes=None):
    root = ET.Element('theme')
    ET.SubElement(root, 'formatVersion').text = '7'
    variables = ET.SubElement(root, 'variables')
    assets_changed = False
    if data is not None and username:
        ET.SubElement(variables, 'ra.generated.username').text = username
        games = tuple(games)
        missing_modes = set()
        card_files = {}
        system_summaries(root, games, library_totals, system_dir, cache_path, missing_modes,
                         card_files, path.parent / 'generated/badges')
        if missing_modes and recover_modes:
            recovered = recover_modes(missing_modes)
            if recovered is not None:
                return render(path, data, username, recovered, library_totals, system_dir, cache_path)
        # A recovered mode can change the trophy even when the fraction stays the same.
        modes = sorted((g.get('id'), latest_unlock_mode(g)) for g in games if g.get('last_unlock'))
        ET.SubElement(variables, 'ra.latest.modes').text = hashlib.sha256(json.dumps(modes).encode()).hexdigest()
        cards = ticker_rows(games, path.parent / 'generated/badges')
        if cards:
            ET.SubElement(variables, 'ra.cards.revision').text = hashlib.sha256(json.dumps(cards).encode()).hexdigest()
        assets, games_ready, crowns_ready, assets_changed = sync_game_assets(path, username, games, card_files)
        ET.SubElement(variables, 'ra.games.assets').text = assets
        ET.SubElement(variables, 'ra.games.ready').text = 'true' if games_ready else 'false'
        ET.SubElement(variables, 'ra.games.crown.ready').text = 'true' if crowns_ready else 'false'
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
    return publish_state(path, xml, assets_changed)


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
        remove_account_state(theme / 'retroachievements-addons' / 'ra-counter.generated.xml')
        return True
    return False


def run(config_path, theme, action, initial_data=None, game_id=None, system_name=None, session=None):
    validate_theme(theme)
    library_totals = {}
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
        games = save_history(config_path, theme, username, data, library_totals=library_totals)
        render(output, data, username, games, library_totals, config_path.parent.parent,
               config_path.parent / 'collection-library.json')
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
    updates = {}
    library = None
    if game_id is not None:
        try:
            progress = fetch_game_progress(config, game_id, session=session)
            updates[game_id] = {**progress, 'played_on_account': 'true'}
            cache_badges(theme, updates)
        except (OSError, ValueError, AttributeError):
            print('Could not retrieve game achievements. Keeping any previous progress.', file=sys.stderr)
    if action == 'import-progress':
        ids, systems, unreadable = library_games(config_path.parent.parent)
        library = systems, unreadable
        print(f'Importing RetroAchievements progress for {username} using {len(ids)} game IDs '
              'from Batocera’s local play history.')
        updates = fetch_bulk_game_progress(config, ids)
        print(f'Imported progress for {len(updates)} of {len(ids)} played RetroAchievements games.')
        try:
            awards = fetch_game_awards(config)
            awards_ready = True
            for awarded_id, award in awards.items():
                updates.setdefault(awarded_id, {}).update(award)
            print(f'Imported {sum(bool(item.get("award")) for item in awards.values())} game completion awards.')
        except (OSError, ValueError):
            awards_ready = False
            print('Could not import game completion awards. Keeping previous awards.', file=sys.stderr)
    elif system_name and game_id in updates:
        updates[game_id]['current_system'] = system_name
    games = save_history(config_path, theme, username, data, updates, library, library_totals)
    if action == 'import-progress':
        settings = json.loads(config_path.read_text(encoding='utf-8'))
        settings['ticker_catalog'] = username.casefold() if awards_ready else ''
        atomic_write(config_path, json.dumps(settings, indent=2, ensure_ascii=False) + '\n', True)
    # Older completion imports lack per-achievement dates. Look up only mixed
    # games selected by a ticker, sharing each lookup across collections.
    def recover_modes(ids):
        details = {}
        for gid in sorted(ids):
            try:
                progress = fetch_game_progress(config, gid)
            except urllib.error.HTTPError as error:
                if error.code == 404:
                    continue
                break
            except OSError:
                break  # Retry after connectivity returns.
            except (ValueError, AttributeError):
                continue
            if progress.get('last_unlock_mode'):
                details[gid] = progress
        if details:
            cache_badges(theme, details)
            return save_history(config_path, theme, username, data, details, library_totals=library_totals)
        return None

    if render(output, data, username, games, library_totals, config_path.parent.parent,
               config_path.parent / 'collection-library.json',
               None if action in ('start', 'import-progress', 'enable') else recover_modes):
        print('RetroAchievements theme files updated.')
    elif action == 'import-progress':
        print('The theme already displays the saved data.')
    else:
        print('RetroAchievements theme files unchanged.')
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


def reload_gamelists(attempts=1):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    server = 'http://127.0.0.1:1234'
    for attempt in range(attempts):
        try:
            with opener.open(server + '/isIdle', timeout=2) as response:
                if response.status == 200:
                    break
        except OSError:
            pass
        if attempt + 1 < attempts:
            time.sleep(1)
    else:
        return False
    try:
        # The endpoint enqueues the reload. Only retry the readiness probe:
        # if the reply is lost, the request may already have been accepted.
        with opener.open(server + '/reloadgames', timeout=2) as response:
            return response.status == 200
    except OSError:
        return False


def hook_contents(event, dispatcher, config_path):
    log = shlex.quote(str(config_path.parent / 'last-refresh.log'))
    command = shlex.join(['python3', str(dispatcher), event, str(config_path)])
    if event == 'game-end':
        command = f'{command} </dev/null >{log} 2>&1 &'
    elif event == 'game-start':
        start_log = shlex.quote(str(config_path.parent / 'last-game-start.log'))
        command = f'{command} "$1" >{start_log} 2>&1'
    elif event == 'config-changed':
        command = f'{command} >/dev/null 2>&1'
    else:
        command = f'{command} >{log} 2>&1'
    return '#!/bin/sh\n' + command + '\n'


def install_hooks(system_dir, theme, config_path):
    dispatcher = config_path.parent / 'ra-dispatch.py'
    source = Path(__file__).with_name('ra-dispatch.py')
    atomic_write(dispatcher, source.read_text(encoding='utf-8'))
    for event in HOOK_EVENTS:
        hook = system_dir / 'configs/emulationstation/scripts' / event / 'playstation-x-ra.sh'
        atomic_write(hook, hook_contents(event, dispatcher, config_path))
        hook.chmod(0o755)


def update_hooks_if_needed(system_dir, theme, config_path):
    dispatcher = config_path.parent / 'ra-dispatch.py'
    source = Path(__file__).with_name('ra-dispatch.py')
    try:
        if dispatcher.read_bytes() != source.read_bytes():
            raise ValueError('Dispatcher changed')
        for event in HOOK_EVENTS:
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
    remove_account_state(output)
    for filename in ('points-cache.json', 'reload-pending', 'current-game.json'):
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

    game_id = None
    if automatic:
        config = json.loads(config_path.read_text(encoding='utf-8'))
        if config.get('enabled') is not True:
            return 0
        if invalidate_previous_account(config_path, theme,
                                       batocera_username(system_dir, require_active=False)):
            return 0
        if action == 'game-end':
            ended = datetime.now(timezone.utc).isoformat(timespec='seconds')
            session_path = config_path.parent / 'current-game.json'
            session = None
            try:
                session = json.loads(session_path.read_text(encoding='utf-8'))
                username = batocera_username(system_dir)
                if username and session['username'] == username.casefold():
                    game_id = game_id_for_rom(system_dir, session['rom'])
            except (OSError, ValueError, KeyError, TypeError):
                pass
            session_path.unlink(missing_ok=True)
            if game_id is not None:
                print(f'RetroAchievements game identified: {game_id}.')
            elif session is not None:
                print('No RetroAchievements ID found for the recorded game and active account.')
            else:
                print('No game-start record found for this session.')
            time.sleep(1)

    output = theme / 'retroachievements-addons' / 'ra-counter.generated.xml'
    pending = config_path.parent / 'reload-pending'
    previous_revision = state_revision(output)
    before = output.read_bytes() if output.is_file() else None
    if action == 'game-end':
        previous_progress = published_ra_progress(output, before)
    run_action = 'update' if action == 'game-end' else action
    migration_marker = None
    if action in ('start', 'import-progress'):
        config = json.loads(config_path.read_text(encoding='utf-8'))
        username = batocera_username(system_dir)
        migration_marker = f'{PROGRESS_IMPORT_VERSION}:{username.casefold()}' if username else None
        if (action == 'start' and migration_marker and
                config.get('progress_import_version') != migration_marker):
            run_action = 'import-progress'
    if game_id is None:
        result = run(config_path, theme, run_action, initial_data)
    else:
        system_name = Path(session['rom']).relative_to(system_dir.parent / 'roms').parts[0]
        started = utc_date(session.get('started'))
        window = (started, ended) if started and started <= ended else None
        result = run(config_path, theme, 'update', initial_data, game_id, system_name, session=window)
    if result != 0:
        return result
    if migration_marker and run_action == 'import-progress':
        config = json.loads(config_path.read_text(encoding='utf-8'))
        config['progress_import_version'] = migration_marker
        atomic_write(config_path, json.dumps(config, indent=2, ensure_ascii=False) + '\n', True)
    after = output.read_bytes()
    if action == 'game-end':
        # A new ticker pick or local play time can change the XML even after a game without achievements.
        changed = published_ra_progress(output, after) != previous_progress
        if not changed:
            print('RetroAchievements profile, trophy counters and crowns unchanged.')
    else:
        changed = state_revision(output) != previous_revision or after != before
    if action == 'enable' or changed:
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

        if reload_gamelists(attempts=6 if automatic else 1):
            pending.unlink()
            print('EmulationStation reload requested.')
        else:
            print('Points saved. Refresh the game list to display them.', file=sys.stderr)
    return result


def launch_ticker_sync(config_path, theme):
    log = config_path.parent / 'ticker-sync.log'
    try:
        with log.open('ab') as stream:
            subprocess.Popen([sys.executable, str(Path(__file__).resolve()), 'sync-tickers',
                              '--config', str(config_path.resolve()), '--theme', str(theme.resolve())],
                             stdin=subprocess.DEVNULL, stdout=stream, stderr=stream, start_new_session=True)
    except OSError:
        print('Could not start ticker sync. It will retry on startup.', file=sys.stderr)


def sync_tickers(config_path, theme):
    folder = config_path.parent
    with (folder / '.ticker.lock').open('a') as worker:
        try:
            fcntl.flock(worker, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        (folder / 'ticker-sync.log').write_text('', encoding='utf-8')
        print('Checking installed games for missing achievement tickers.', flush=True)
        sync_ticker_history(config_path, theme)


def sync_ticker_history(config_path, theme):
    folder = config_path.parent
    system = folder.parent
    output = theme / 'retroachievements-addons/ra-counter.generated.xml'
    username = batocera_username(system)
    if not username:
        return
    account = username.casefold()
    config = json.loads(config_path.read_text(encoding='utf-8'))
    config['username'] = username

    def active():
        current = json.loads(config_path.read_text(encoding='utf-8'))
        return (current.get('enabled') is True and current.get('api_key')
                and current['api_key'] == config.get('api_key')
                and current.get('linked_username_info', '').casefold() == account
                and batocera_username(system) == username and active_theme(system, theme))

    if not active():
        return
    # La red y las esperas quedan fuera del bloqueo de los eventos de juego.
    _, systems, unreadable = library_games(system)
    catalog = None
    if not systems:
        print('No RetroAchievements game IDs found.')
        return
    if config.get('ticker_catalog') != account:
        try:
            catalog = fetch_game_awards(config)
        except (OSError, ValueError):
            print('Ticker catalog unavailable. Retrying on next startup.')
            return
    with (folder / '.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not active():
            return
        if catalog is not None:
            # Conservar los datos de las partidas registradas durante la descarga.
            games = save_history(config_path, theme, username, {})
            known = {g.get('id') for g in games if g.get('normal') not in (None, '0') or latest_card(g)}
            additions = {gid: item for gid, item in catalog.items() if str(gid) not in known}
        else:
            additions = {}
        games = save_history(config_path, theme, username, {}, additions, (systems, unreadable))
        if catalog is not None:
            settings = json.loads(config_path.read_text(encoding='utf-8'))
            settings['ticker_catalog'] = account
            atomic_write(config_path, json.dumps(settings, indent=2, ensure_ascii=False) + '\n', True)

    queued = []
    badges = output.parent / 'generated/badges'
    for game in games:
        gid = game.get('id', '')
        if not gid.isdecimal() or int(gid) not in systems:
            continue
        card = latest_card(game)
        if card:
            badge = card.get('badge', '')
            if not isinstance(badge, str) or not re.fullmatch(r'[0-9]{1,14}', badge) or (badges / (badge + '.png')).is_file():
                continue
        elif not (game.get('last_unlock') or any(game.get(k, '').isdecimal() and int(game.get(k)) > 0
                                               for k in ('normal', 'hardcore'))):
            continue
        queued.append(game)
    queued.sort(key=lambda g: g.get('last_unlock', ''), reverse=True)
    if not queued and not additions:
        print('No pending tickers.')
        return
    print(f'Ticker sync: {len(queued)} pending.', flush=True)
    # El historial de cada cuenta sirve de punto de reanudación tras un apagado.
    details = {}
    snapshots = {}
    failures = 0
    skipped = 0
    for index, game in enumerate(queued, 1):
        if not active():
            return
        gid = int(game.get('id'))
        if latest_card(game):
            time.sleep(1)
            cache_badges(theme, {gid: game})
        else:
            for attempt in range(3):
                time.sleep(2)
                if not active():
                    return
                try:
                    progress = fetch_game_progress(config, gid)
                    failures = 0
                    if latest_card(progress):
                        details[gid] = progress
                        snapshots[gid] = game.attrib.copy()
                        cache_badges(theme, {gid: progress})
                    break
                except urllib.error.HTTPError as error:
                    if error.code == 404:
                        break
                    if error.code in (401, 403):
                        failures = 3
                        break
                    failures += 1
                    delay = (error.headers or {}).get('Retry-After', '')
                    if failures < 3:
                        time.sleep(max(5 * 2 ** attempt, int(delay) if delay.isdecimal() else 0))
                except OSError:
                    failures += 1
                except (ValueError, AttributeError):
                    break
            if gid not in details:
                skipped += 1
        if index % 5 == 0 or index == len(queued) or failures >= 3:
            with (folder / '.lock').open('a') as lock:
                fcntl.flock(lock, fcntl.LOCK_EX)
                if not active():
                    return
                if details:
                    save_history(config_path, theme, username, {}, details, expected_games=snapshots)
                    details.clear()
                    snapshots.clear()
            print(f'Ticker sync: {index}/{len(queued)} checked.', flush=True)
            if failures >= 3:
                break

    # Publicar una sola vez con el perfil más reciente, sin interrumpir una partida.
    with (folder / '.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not active():
            return
        cached = json.loads((folder / 'points-cache.json').read_text(encoding='utf-8'))
        if cached['username'].casefold() != account:
            return
        totals = {}
        games = save_history(config_path, theme, username, {}, library_totals=totals)
        if render(output, points(cached['points']), username, games, totals, system, folder / 'collection-library.json'):
            pending = folder / 'reload-pending'
            pending.touch()
            if not (folder / 'current-game.json').exists():
                if manual_refresh_selected(system):
                    notify_points_update(system, manual=True)
                    pending.unlink(missing_ok=True)
                elif reload_gamelists():
                    pending.unlink(missing_ok=True)
    remaining = len(queued) - index + skipped if queued else 0
    if remaining:
        print(f'{remaining} games pending. Retrying on next startup.')
    else:
        print('Ticker sync complete.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('install', 'update', 'enable', 'disable', 'import-progress', 'sync-tickers', *HOOK_EVENTS))
    parser.add_argument('--config', type=Path, default=Path('/userdata/system/playstation-x-ra-addon/config.json'))
    parser.add_argument('--theme', type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument('--rom')
    args = parser.parse_args()
    try:
        system_dir = args.config.parent.parent
        if args.action in ('install', 'enable', 'update', 'import-progress'):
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
        if args.action == 'sync-tickers':
            sync_tickers(args.config, args.theme)
            return 0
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
            if args.action == 'import-progress':
                config = json.loads(args.config.read_text(encoding='utf-8'))
                username = batocera_username(system_dir)
                if (config.get('enabled') is not True or not username or
                        (config.get('linked_username_info') or '').casefold() != username.casefold()):
                    print('Install the addon for the active RetroAchievements account before importing progress.',
                          file=sys.stderr)
                    return 1
            if args.action == 'game-start':
                session = args.config.parent / 'current-game.json'
                session.unlink(missing_ok=True)
                config = json.loads(args.config.read_text(encoding='utf-8'))
                username = batocera_username(system_dir)
                linked = config.get('linked_username_info', '')
                if (args.rom and username and config.get('enabled') is True and
                        linked.casefold() == username.casefold() and active_theme(system_dir, args.theme)):
                    atomic_write(session, json.dumps({'rom': args.rom, 'username': username.casefold(),
                                                      'started': datetime.now(timezone.utc).isoformat(timespec='seconds')}),
                                 private=True)
                    print('Game recorded for RetroAchievements progress lookup.')
                else:
                    print('Game not recorded: check the launch argument, active theme and linked account.')
                return 0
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
            if result == 0 and args.action in ('install', 'enable', 'start', 'import-progress'):
                launch_ticker_sync(args.config, args.theme)
            return result
    except (OSError, ValueError, AttributeError):
        print('Counter failed. Check configuration, paths and write permissions.', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
