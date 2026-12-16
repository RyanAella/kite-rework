#!/usr/bin/env python3
"""
Skript zum Importieren von Novels aus Twee-Format in das KITE-Format.

Verwendung:
    python import_novel.py <source_dir> [--append]
"""

import argparse
import json
import os
import re
import sys
from collections import Counter


def load_character_info(character_info_path=None):
    """Lädt die character-info.json und gibt ein Dict {name: id} zurück"""
    if character_info_path is None:
        character_info_path = os.path.join(os.path.dirname(__file__), 'app', 'assets', 'json', 'character-info.json')
    
    if not os.path.exists(character_info_path):
        character_info_path = os.path.join(os.path.dirname(__file__), '..', 'app', 'assets', 'json', 'character-info.json')
    
    try:
        with open(character_info_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        name_to_id = {}
        for char in data.get('characters', []):
            if char.get('name'):
                name_to_id[char['name']] = char['id']
        return name_to_id
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Warnung: character-info.json nicht geladen: {e}")
        return {}


def load_expression_map(mapping_path=None):
    """Lädt face-expressions.txt (Name:Id) — dieselbe Datei, die auch die JS-App nutzt."""
    if mapping_path is None:
        mapping_path = os.path.join(os.path.dirname(__file__), 'app', 'assets', 'mappings', 'face-expressions.txt')
        if not os.path.exists(mapping_path):
            mapping_path = os.path.join(os.path.dirname(__file__), '..', 'app', 'assets', 'mappings', 'face-expressions.txt')
    expression_map = {}
    try:
        with open(mapping_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                name, _, value = line.rpartition(':')
                expression_map[name] = int(value)
        return expression_map
    except (FileNotFoundError, ValueError) as e:
        print(f"Warnung: face-expressions.txt nicht geladen: {e}")
        return {}


EXPRESSION_MAP = load_expression_map()

def load_sound_map(mapping_path=None):
    """Lädt sounds.txt (SoundName:Audiodatei) — Analog zu Unitys SoundMapping.txt,
    aber mit Dateinamen statt Array-Indizes."""
    if mapping_path is None:
        mapping_path = os.path.join(os.path.dirname(__file__), 'app', 'assets', 'mappings', 'sounds.txt')
        if not os.path.exists(mapping_path):
            mapping_path = os.path.join(os.path.dirname(__file__), '..', 'app', 'assets', 'mappings', 'sounds.txt')
    sound_map = {}
    try:
        with open(mapping_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                name, _, value = line.rpartition(':')
                sound_map[name.strip()] = value.strip()
        return sound_map
    except FileNotFoundError as e:
        print(f"Warnung: sounds.txt nicht geladen: {e}")
        return {}

SOUND_MAP = load_sound_map()

def load_bias_map(mapping_path=None):
    """Lädt biases.txt (BiasKey:Anzeigename) — dieselbe Datei, die auch die
    JS-App nutzt; Analog zu Unitys BiasMapping.txt."""
    if mapping_path is None:
        mapping_path = os.path.join(os.path.dirname(__file__), 'app', 'assets', 'mappings', 'biases.txt')
        if not os.path.exists(mapping_path):
            mapping_path = os.path.join(os.path.dirname(__file__), '..', 'app', 'assets', 'mappings', 'biases.txt')
    bias_map = {}
    try:
        with open(mapping_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                name, _, value = line.rpartition(':')
                bias_map[name.strip()] = value.strip()
        return bias_map
    except FileNotFoundError as e:
        print(f"Warnung: biases.txt nicht geladen: {e}")
        return {}


BIAS_MAP = load_bias_map()

# Characters without images (matches character-info-loader-service.js: None, Player, Info).
# They never get join events: the app would build empty boxes with invalid asset paths.
CHARACTERS_WITHOUT_IMAGES = {0, 1, 4}

UMLAUT_CORRECTIONS = {
    'õ': 'ö', 'Õ': 'Ö', '³': 'ü', '÷': 'ö', '▀': 'ä', 'Æ': 'Ä',
    'f³r': 'für', 'F³r': 'Für', 'Gr³ndung': 'Gründung', 'Gr³nder': 'Gründer',
    'Gr³nderin': 'Gründerin', 'erwõhnt': 'erwähnt', 'Geschõfts': 'Geschäfts',
    'F³hrerin': 'Führerin', 'F³hrung': 'Führung', 'au▀ergew÷hnlich': 'außergewöhnlich',
    'gr³nden': 'gründen', 'Gr³nden': 'Gründen', 'Selbststõndig': 'Selbstständig',
    'selbststõndig': 'selbstständig', 'Ratschlõge': 'Ratschläge', 'ratschlõge': 'ratschläge',
    'Terminõnderung': 'Terminänderung', 'terminõnderung': 'terminänderung',
    'K÷nnten': 'Könnten', 'k÷nnten': 'könnten', 'bestõtigen': 'bestätigen',
    'Bestõtigen': 'Bestätigen', 'wõre': 'wäre', 'Wõre': 'Wäre', 'hõtte': 'hätte',
    'Hõtte': 'Hätte', 'W³rde': 'Würde', 'w³rde': 'würde', 'zur³ckkommen': 'zurückkommen',
    'Zur³ckkommen': 'Zurückkommen', 'Sch÷nen': 'Schönen', 'sch÷nen': 'schönen',
    'Sch÷n': 'Schön', 'sch÷n': 'schön', 'W³rden': 'Würden', 'w³rden': 'würden',
    'M÷glichkeit': 'Möglichkeit', 'm÷glich': 'möglich', 'Untern÷hmen': 'Unternehmen',
    'untern÷hmen': 'unternehmen', 'Probl÷m': 'Problem', 'probl÷m': 'problem',
    'L÷sung': 'Lösung', 'l÷sung': 'lösung',
}


def fix_umlaute(text):
    if not text:
        return text
    for wrong, correct in UMLAUT_CORRECTIONS.items():
        text = text.replace(wrong, correct)
    return text


def parse_metadata(filepath):
    """Parsed die Metadaten aus visual_novel_meta_data.txt"""
    try:
        with open(filepath, 'r', encoding='utf-8-sig') as f:
            content = f.read().strip()
    except UnicodeDecodeError:
        with open(filepath, 'r', encoding='latin-1') as f:
            content = f.read().strip()
    
    content = fix_umlaute(content)
    
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        match = re.search(r'\{.*\}', content, re.DOTALL)
        if match:
            return json.loads(match.group())
        raise ValueError(f"Konnte Metadaten nicht parsen: {filepath}")


def parse_twee_passages(filepath):
    """Parsed die Twee-Datei und extrahiert Passagen."""
    try:
        with open(filepath, 'r', encoding='utf-8-sig') as f:
            content = f.read()
    except UnicodeDecodeError:
        with open(filepath, 'r', encoding='latin-1') as f:
            content = f.read()
        content = fix_umlaute(content)
    
    passages = []
    current_passage = None
    current_tags = ''
    current_lines = []
    
    passage_pattern = re.compile(r'^::\s*([^\n\[\{]+)(?:\[([^\]]+)\])?\s*(?:\{[^\}]+\})?\s*$')
    
    for line in content.split('\n'):
        stripped = line.strip()
        if not stripped:
            continue
        
        stripped_fixed = fix_umlaute(stripped)
        
        match = passage_pattern.match(stripped)
        if match:
            passage_name = match.group(1).strip()
            passage_name_fixed = fix_umlaute(passage_name)
            
            if passage_name_fixed in ['StoryTitle', 'StoryData']:
                current_passage = None
                continue
            
            if current_passage is not None:
                passages.append({
                    'name': fix_umlaute(current_passage),
                    'tags': fix_umlaute(current_tags),
                    'lines': [fix_umlaute(l) for l in current_lines]
                })
            current_passage = passage_name_fixed
            current_tags = match.group(2) if match.group(2) else ''
            current_lines = []
        elif current_passage is not None:
            current_lines.append(stripped_fixed)
    
    if current_passage is not None:
        passages.append({
            'name': fix_umlaute(current_passage),
            'tags': fix_umlaute(current_tags),
            'lines': [fix_umlaute(l) for l in current_lines]
        })
    
    return passages


def extract_links_from_text(text):
    """Extrahiere alle Links aus einem Text."""
    text = fix_umlaute(text)
    link_pattern = re.compile(r'\[\[(.*?)\]\]')
    links = []
    clean_text = text
    
    for match in link_pattern.finditer(text):
        full_text = match.group(1).strip()
        full_text = fix_umlaute(full_text)
        
        if '->' in full_text:
            parts = full_text.split('->', 1)
            link_text = parts[0].strip()
            target = parts[1].strip()
        elif '|' in full_text:
            parts = full_text.split('|', 1)
            link_text = parts[0].strip()
            target = parts[1].strip()
        else:
            link_text = full_text
            target = None
        
        links.append({'text': link_text, 'target': target})
        clean_text = clean_text.replace(match.group(0), '')
    
    return clean_text.strip(), links


def process_passage(passage, start_passage):
    """Verarbeitet eine Passage und gibt Events, Links und End-Flag zurück."""
    passage_name = passage['name']
    lines = passage['lines']
    
    events = []
    current_character = None
    current_expression = None
    current_text_parts = []
    passage_links = []
    passage_has_end = False
    
    macro_pattern = re.compile(r'^\s*>>([^|<>]+)(?:\|([^<>]*))?<<\s*$')
    
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        
        # Prüfe auf Link in eigener Zeile
        if stripped.startswith('[[') and stripped.endswith(']]'):
            full_text = stripped[2:-2].strip()
            if '->' in full_text:
                parts = full_text.split('->', 1)
                text = parts[0].strip()
                target = parts[1].strip()
            elif '|' in full_text:
                parts = full_text.split('|', 1)
                text = parts[0].strip()
                target = parts[1].strip()
            else:
                text = full_text
                target = None
            passage_links.append({'text': text, 'target': target})
            continue
        
        # Prüfe auf Makro
        macro_match = macro_pattern.match(stripped)
        if macro_match:
            macro_name = macro_match.group(1).strip()
            macro_value = macro_match.group(2).strip() if macro_match.group(2) else None
            
            # Speichere aktuellen Text als Event
            if current_character is not None and current_text_parts:
                text = ' '.join(current_text_parts).strip()
                clean_text, inline_links = extract_links_from_text(text)
                passage_links.extend(inline_links)
                events.append({
                    'type': 'dialog',
                    'character': current_character,
                    'expression': current_expression,
                    'text': clean_text
                })
                current_text_parts = []
            
            # Verarbeite Makro
            if macro_name == '--':
                if current_character is not None and current_text_parts:
                    text = ' '.join(current_text_parts).strip()
                    clean_text, inline_links = extract_links_from_text(text)
                    passage_links.extend(inline_links)
                    events.append({
                        'type': 'dialog',
                        'character': current_character,
                        'expression': current_expression,
                        'text': clean_text
                    })
                    current_text_parts = []
            elif macro_name in ['End', 'Ende']:
                passage_has_end = True
            elif macro_name == 'Sound':
                events.append({'type': 'sound', 'name': macro_value})
            elif macro_name == 'Bias':
                events.append({'type': 'bias', 'name': macro_value})
            elif macro_name in ['Character1', 'Character2', 'Character3', 'Player', 'Info', 'Notarin']:
                current_character = macro_name
                current_expression = EXPRESSION_MAP.get(macro_value or 'NeutralRelaxed', 10)
            
            continue
        
        # Normale Textzeile
        clean_text, inline_links = extract_links_from_text(stripped)
        passage_links.extend(inline_links)
        if clean_text:
            current_text_parts.append(clean_text)
    
    # Speichere den letzten Text-Absatz
    if current_character is not None and current_text_parts:
        text = ' '.join(current_text_parts).strip()
        clean_text, inline_links = extract_links_from_text(text)
        passage_links.extend(inline_links)
        events.append({
            'type': 'dialog',
            'character': current_character,
            'expression': current_expression,
            'text': clean_text
        })
    
    return events, passage_links, passage_has_end


def generate_event_id(base, events):
    """Generiere eine einzigartige Event-ID."""
    existing = {e['id'] for e in events}
    if base not in existing:
        return base
    counter = 1
    while f"{base}_{counter}" in existing:
        counter += 1
    return f"{base}_{counter}"


def convert_passage_to_kite_events(passage, passage_map, all_events, start_passage, character_map, option_counter):
    """Konvertiert eine Passage in KITE-Events."""
    passage_name = passage['name']
    
    # Local character map
    local_char_map = {'Character1': 10, 'Character2': 11, 'Character3': 12, 'Notarin': 10, 'Player': 1, 'Info': 4}
    if character_map:
        local_char_map.update(character_map)
    
    # Verarbeite die Passage
    passage_events, passage_links, passage_has_end = process_passage(passage, start_passage)
    
    # Trenne die Events nach Typ
    dialogs = [e for e in passage_events if e['type'] == 'dialog']
    sounds = [e for e in passage_events if e['type'] == 'sound']

    # Sound-Events (eventType 11, >>Sound|Name<<) am Passagen-Anfang abspielen:
    # Das erste Sound-Event bekommt den Passagen-Namen als ID (Einstiegs-Anker),
    # der letzte Sound der Kette zeigt auf den ersten Dialog der Passage.
    sound_chain = []
    for s in sounds:
        sname = s['name'] or ''
        sfile = SOUND_MAP.get(sname) or SOUND_MAP.get(sname[:1].upper() + sname[1:])
        if not sfile:
            print(f"Warnung: unbekannter Sound '{sname}' in Passage '{passage_name}' - uebersprungen")
            continue
        sound_chain.append({
            'id': None, 'nextId': None, 'eventType': 11, 'character': 0,
            'audioClipToPlay': sfile, 'expressionType': 0
        })
    # Charakter-Joins: Das Twee-Format kennt kein Join-Makro. Tritt in einer Passage
    # erstmals ein Charakter auf, der im bisherigen Verlauf (novel-weites all_events)
    # noch nicht per characterJoin (eventType 2) beigetreten ist, wird am Passagen-Anfang
    # ein Join-Event eingefuegt (Mimik = Ausdruck seines ersten Dialogs).
    already_joined = {e['character'] for e in all_events if e.get('eventType') == 2}
    join_chain = []
    for dialog in dialogs:
        char_id = local_char_map.get(dialog['character'], 10)
        if char_id not in already_joined and char_id not in CHARACTERS_WITHOUT_IMAGES:
            already_joined.add(char_id)
            join_chain.append({
                'id': None, 'nextId': None, 'eventType': 2,
                'character': char_id, 'expressionType': dialog['expression']
            })

    # Anker-Kette am Passagen-Anfang: erst Sounds, dann Joins, dann die Dialoge.
    # Ohne Kette behaelt der erste Dialog den Passagen-Namen als ID (Anker);
    # sonst bekommen die Ketten-Events den Passagen-Namen, der erste Dialog _Dialog.
    anchor_chain = sound_chain + join_chain
    if anchor_chain:
        anchor_id = generate_event_id(passage_name, all_events)
        for idx, a in enumerate(anchor_chain):
            if idx == 0:
                a['id'] = anchor_id
            else:
                a['id'] = generate_event_id(anchor_id + '_X' + str(idx), all_events)
                anchor_chain[idx - 1]['nextId'] = a['id']
            all_events.append(a)

    first_dialog_base = passage_name if not anchor_chain else passage_name + '_Dialog'
    if anchor_chain and flow:
        anchor_chain[-1]['nextId'] = first_dialog_base

    # Füge Dialog- und Bias-Events hinzu (in Twee-Reihenfolge).
    # Bias-Marker (>>Bias|X<<) stehen im Twee hinter dem Dialog, den sie
    # markieren; das markBias-Event (eventType 16) wird daher direkt nach
    # seinem Dialog in die Kette gehaengt.
    flow = [e for e in passage_events if e['type'] in ('dialog', 'bias')]
    chain = []
    dialog_index = 0
    bias_index = 0
    for item in flow:
        if item['type'] == 'dialog':
            base_id = first_dialog_base if dialog_index == 0 else f"{first_dialog_base}_{dialog_index}"
            dialog_index += 1
            chain.append({
                'id': generate_event_id(base_id, all_events),
                'nextId': None,
                'eventType': 4,
                'character': local_char_map.get(item['character'], 10),
                'text': item['text'],
                'expressionType': item['expression']
            })
        else:
            bias_index += 1
            bias_key = (item['name'] or '').strip()
            bias_name = BIAS_MAP.get(bias_key)
            if not bias_name:
                print(f"Warnung: unbekannter Bias '{bias_key}' in Passage '{passage_name}' - roher Schluessel wird uebernommen")
                bias_name = bias_key
            chain.append({
                'id': generate_event_id(f"{first_dialog_base}_Bias{bias_index}", all_events),
                'nextId': None,
                'eventType': 16,
                'character': 0,
                'relevantBias': bias_name,
                'expressionType': 0
            })
    for i, chain_event in enumerate(chain):
        if i < len(chain) - 1:
            chain_event['nextId'] = chain[i + 1]['id']
        elif passage_links:
            chain_event['nextId'] = f"OptionsLabel{option_counter['next_label']}"
        elif passage_has_end:
            chain_event['nextId'] = f"{passage_name}_End"
    all_events.extend(chain)
    
    # Continue-Link: Genau ein Link -> direkte Weiterleitung an die Zielpassage
    # ohne Auswahl-UI. Unity (KiteNovelConverter.HandleDialogueOptionEvent) baut
    # nur bei 2+ Links Choice-Events, ein einzelner Link fließt direkt weiter.
    continue_target = None
    if len(passage_links) == 1:
        continue_target = passage_links[0]['target'] or passage_links[0]['text']
        if flow or sound_chain or join_chain:
            for e in reversed(all_events):
                if e['id'] == passage_name or e['id'].startswith(passage_name + '_'):
                    e['nextId'] = continue_target
                    break

    # Füge Option-Events hinzu
    if passage_links and not continue_target:
        # Finde das letzte Event dieser Passage
        last_event = None
        for e in reversed(all_events):
            if e['id'] == passage_name or e['id'].startswith(passage_name + '_'):
                last_event = e
                break
        
        if last_event:
            last_event['nextId'] = f"OptionsLabel{option_counter['next_label']}"
        
        # Erstelle alle Optionen
        current_label = option_counter['next_label']
        option_base = f"OptionsLabel{current_label}"
        
        for i, link in enumerate(passage_links):
            on_choice = link['target'] if link['target'] else link['text']
            
            if i == 0:
                option_id = option_base
            elif i == 1:
                option_id = option_base + option_base
            else:
                option_id = option_base + option_base * i
            
            # Bestimme nextId
            if i < len(passage_links) - 1:
                next_id = option_base + option_base * (i + 1)
            else:
                next_id = option_base + option_base * i + option_base
            
            all_events.append({
                'id': option_id,
                'nextId': next_id,
                'eventType': 5,
                'character': 0,
                'onChoice': on_choice,
                'text': link['text'],
                'expressionType': 0
            })
        
        # Show-Choices-Event (Typ 6)
        show_choices_id = option_base + option_base * (len(passage_links) - 1) + option_base
        all_events.append({
            'id': show_choices_id,
            'nextId': None,
            'eventType': 6,
            'character': 0,
            'expressionType': 0
        })
        
        # Inkrementiere Label-Counter
        option_counter['next_label'] += 1
    
    # End-Event
    if passage_has_end:
        # Passagen ohne Dialog-Events (nur >>End<<): End-Event bekommt den Passagen-Namen
        # als ID, damit Choice-Targets (onChoice -> Passagen-Name) via switchTo() aufloesen.
        if not flow and not sound_chain and not join_chain:
            end_event_id = generate_event_id(passage_name, all_events)
        else:
            end_event_id = generate_event_id(f"{passage_name}_End", all_events)
        all_events.append({
            'id': end_event_id,
            'eventType': 10,
            'character': 0,
            'expressionType': 0
        })
    
    return option_counter


def convert_novel(source_dir, append=False):
    """Konvertiert eine Novel aus Twee-Format in KITE-Format"""
    meta_file = os.path.join(source_dir, 'visual_novel_meta_data.txt')
    event_file = os.path.join(source_dir, 'visual_novel_event_list.txt')
    
    if not os.path.exists(meta_file):
        raise FileNotFoundError(f"Metadaten-Datei nicht gefunden: {meta_file}")
    if not os.path.exists(event_file):
        raise FileNotFoundError(f"Event-Datei nicht gefunden: {event_file}")
    
    # Parse Metadaten
    metadata = parse_metadata(meta_file)
    
    # Lade Character-Info
    char_name_to_id = load_character_info()
    
    # Ermittle Novel-Namen
    folder_name = os.path.basename(os.path.normpath(source_dir))
    # Novel-Name: Twee-Ordnername (Content-Name, z.B. 'Eltern') statt der numerischen
    # Unity-ID (idNumberOfNovel). Die App-Konfigs sind ueber Content-Namen geschluesselt:
    # Background/<Name>_BG.png, interactive-objects-info.json, Charakter-Mapping.
    # Ordner, deren Name vom App-Config-Namen abweicht:
    novel_name_overrides = {'Kreditantrag': 'Bank'}
    novel_name = novel_name_overrides.get(folder_name, folder_name)
    if metadata.get('folderName') != novel_name:
        metadata['folderName'] = novel_name
    if 'folderName' not in metadata:
        metadata['folderName'] = novel_name
    
    # Character-Map
    character_map = {'Player': 1, 'Info': 4, 'Notarin': 10, 'Character1': 10, 'Character2': 8, 'Character3': 9}
    
    # Abbilde talkingPartner
    for i in range(1, 4):
        partner_key = f'talkingPartner{i:02d}'
        if partner_key in metadata and metadata[partner_key]:
            char_name = metadata[partner_key].strip()
            if char_name and char_name in char_name_to_id:
                character_map[f'Character{i}'] = char_name_to_id[char_name]
    
    # Novel-spezifische Mappings
    novel_specific = {
        'Einstieg': 2, 'Eltern': 7, 'Honorar': 12, 'Investor': 9,
        'Bank': 11, 'Kreditantrag': 10, 'Notarin': 10, 'Presse': 5, 'Vermieter': 6
    }
    if novel_name in novel_specific:
        character_map['Character1'] = novel_specific[novel_name]
    
    # Parse Passagen
    passages = parse_twee_passages(event_file)
    
    # Extrahiere Start-Passage
    with open(event_file, 'r', encoding='utf-8-sig') as f:
        content = f.read()
    
    story_data = None
    story_data_match = re.search(r':: StoryData\s*\n(.*?)\n\n', content, re.DOTALL)
    if story_data_match:
        try:
            story_data_str = story_data_match.group(1).strip()
            story_data = json.loads(story_data_str)
        except json.JSONDecodeError:
            pass
    
    start_passage = story_data.get('start', 'Anfang') if story_data else 'Anfang'
    
    # Konvertiere Passagen in Events
    all_events = []
    
    # InitialCharacterJoinsEvents: Unity zeigt alle talkingPartner aus den Metadaten
    # (talkingPartner01-03) von Novel-Start an (NovelImageController setzt die
    # Charakter-Container vorab, characterJoin-Events sind dort visuell ein No-Op).
    # Fuer jeden talkingPartner wird daher ein Join-Event erzeugt, verkettet:
    # InitialCharacterJoinsEvent001 -> 002 -> ... -> Start-Passage.
    initial_expr = EXPRESSION_MAP.get(metadata.get('startTalkingPartnerExpression', 'NeutralRelaxed'), 10)
    initial_joins = []
    for i in range(1, 4):
        partner_name = (metadata.get(f'talkingPartner{i:02d}') or '').strip()
        if not partner_name:
            continue
        char_id = char_name_to_id.get(partner_name, character_map.get(f'Character{i}', 10))
        if char_id in CHARACTERS_WITHOUT_IMAGES:
            continue
        initial_joins.append((char_id, initial_expr if len(initial_joins) == 0 else 10))
    if not initial_joins:
        initial_joins = [(character_map['Character1'], initial_expr)]
    for idx, (char_id, expr_type) in enumerate(initial_joins, start=1):
        next_id = start_passage if idx == len(initial_joins) else f'InitialCharacterJoinsEvent{idx + 1:03d}'
        all_events.append({
            'id': f'InitialCharacterJoinsEvent{idx:03d}',
            'nextId': next_id,
            'eventType': 2,
            'character': char_id,
            'expressionType': expr_type
        })
    
    # Option-Counter
    option_counter = {'next_label': 1}
    
    # Verarbeite start_passage zuerst
    start_passage_obj = None
    other_passages = []
    for passage in passages:
        if passage['name'] == start_passage:
            start_passage_obj = passage
        else:
            other_passages.append(passage)
    
    if start_passage_obj:
        option_counter = convert_passage_to_kite_events(
            start_passage_obj, {}, all_events, start_passage,
            character_map, option_counter
        )
    
    # Verarbeite andere Passagen
    for passage in other_passages:
        option_counter = convert_passage_to_kite_events(
            passage, {}, all_events, start_passage,
            character_map, option_counter
        )
    
    # Erstelle Novel-Objekt
    novel = {
        'name': novel_name,
        'title': metadata.get('titleOfNovel', 'Unbekannte Novel'),
        'description': metadata.get('descriptionOfNovel', ''),
        'context': metadata.get('contextForPrompt', ''),
        'novelColor': metadata.get('novelColor', '#000000').lower(),
        'novelFrameColor': metadata.get('novelFrameColor', '#000000').lower(),
        'novelEvents': all_events
    }
    
    if metadata.get('isKiteNovel'):
        novel['isKiteNovel'] = True
    
    if 'disablePauseMenu' in metadata:
        novel['disablePauseMenu'] = metadata['disablePauseMenu']
    elif novel_name == 'Einstieg':
        novel['disablePauseMenu'] = True
    
    # Speichere in novels.json
    output_file = os.path.join(os.path.dirname(__file__), 'app', 'assets', 'json', 'novels.json')
    
    if append and os.path.exists(output_file):
        with open(output_file, 'r', encoding='utf-8') as f:
            existing_data = json.load(f)
        
        existing_novels = existing_data.get('visualNovels', [])
        novel_index = None
        for i, existing_novel in enumerate(existing_novels):
            if existing_novel.get('name') == novel['name']:
                novel_index = i
                break
        
        if novel_index is not None:
            existing_novels[novel_index] = novel
        else:
            existing_novels.append(novel)
        
        existing_data['visualNovels'] = existing_novels
        
        with open(output_file, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(existing_data, f, indent=2, ensure_ascii=False)
        
        print(f"Novel '{novel['name']}' aktualisiert in {output_file}")
    else:
        data = {'visualNovels': [novel]}
        with open(output_file, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Novel '{novel['name']}' nach {output_file} exportiert")
    
    print(f"  - {len(all_events)} Events generiert")
    
    return novel, all_events


def main():
    parser = argparse.ArgumentParser(description='Importiert eine Novel aus Twee-Format')
    parser.add_argument('source_dir', nargs='?', default=None, help='Verzeichnis mit visual_novel_meta_data.txt und visual_novel_event_list.txt')
    parser.add_argument('--append', '-a', action='store_true', help='Füge zur bestehenden novels.json hinzu')
    
    args = parser.parse_args()
    
    if not args.source_dir:
        parser.error('source_dir ist erforderlich')
    
    if not os.path.exists(args.source_dir):
        print(f"Fehler: Verzeichnis nicht gefunden: {args.source_dir}")
        sys.exit(1)
    
    try:
        convert_novel(args.source_dir, append=args.append)
        try:
            import generate_manifests
            generate_manifests.generate_image_paths()
        except ImportError:
            print("Hinweis: generate_manifests.py nicht gefunden - image-paths.json nicht aktualisiert.")
    except Exception as e:
        print(f"Fehler: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
