# Novels anlegen: Anleitung ohne Programmierung

Du brauchst nur einen Browser und Schreibrechte am GitHub-Repository.
Kein Python, keine Entwicklungsumgebung, keine Installation.

## Das Prinzip

Jede Novel ist ein Ordner mit genau zwei Textdateien unter
`app/assets/novels_twee/`. Sobald du dort etwas anlegst oder änderst und
speicherst, übernimmt GitHub den Rest automatisch: die Novel wird geprüft,
importiert und erscheint anschließend in der App.

## Eine neue Novel anlegen

1. Öffne das Repository im Browser und klicke dich in den Ordner
   `app` → `assets` → `novels_twee`.
2. Klicke auf **Add file** → **Create new file**.
3. Tippe in das Feld für den Dateinamen: `MeineNovel/visual_novel_meta_data.txt`
   (ersetze `MeineNovel` durch den Namen deiner Novel; der Schrägstrich
   erstellt automatisch den Ordner).
4. Kopiere den Inhalt der Beispieldatei "Metadaten" von unten hinein und
   passe die Texte an.
5. Klicke unten auf **Commit changes**.
6. Wiederhole Schritt 2 bis 5 für die zweite Datei:
   `MeineNovel/visual_novel_event_list.txt` mit dem Inhalt der Beispieldatei
   "Handlung" von unten.

Alternative: Wenn du die zwei Dateien schon auf deinem Rechner hast, nutze
**Add file** → **Upload files** und ziehe sie in ein vorher angelegtes
Ordner-Fenster (erst eine Datei mit Ordnernamen anlegen, dann in den Ordner
wechseln und hochladen).

## Was danach automatisch passiert

- Unter dem Tab **Actions** läuft der Vorgang "Novel Import".
- Bei einem grünen Häkchen war alles erfolgreich: die Novel ist importiert
  und wird beim nächsten Seitenaufruf der App angeboten.
- Bei einem roten X ist etwas schiefgelaufen. Klicke den fehlgeschlagenen
  Lauf an, mache einen Screenshot und schicke ihn an Rebecca. Es wird
  dadurch nichts kaputt gemacht, du kannst die Dateien einfach korrigieren.

## Eine bestehende Novel ändern

Öffne die Datei im Novel-Ordner, klicke auf das Stift-Symbol, ändere den
Text und speichere mit **Commit changes**. Die alte Version wird dadurch
automatisch ersetzt, es entsteht keine zweite Novel.

## Wichtige Regeln

- Der Ordnername ist zugleich der Name der Novel in der App. Er muss zu den
  vorhandenen Bildern passen (z.B. gehört zum Ordner `Hilfeplanung_Mutter`
  das Hintergrundbild `Hilfeplanung_Mutter_BG.png`). Kläre neue Namen
  vorher mit Rebecca ab, sonst erscheint kein Hintergrund.
- Die zwei Dateinamen müssen exakt so heißen:
  `visual_novel_meta_data.txt` und `visual_novel_event_list.txt`.
- Als Vorlage kannst du jeden bestehenden Ordner in `novels_twee`
  verwenden, z.B. `Hilfeplanung_Mutter`: Datei anklicken, Inhalt kopieren,
  in deinen neuen Ordner einfügen und anpassen.

## Beispieldatei 1: Metadaten (visual_novel_meta_data.txt)

```json
{
  "idNumberOfNovel": 99,
  "titleOfNovel": "Meine Test-Novels",
  "descriptionOfNovel": "Kurze Beschreibung, die in der Novel-Auswahl erscheint.",
  "contextForPrompt": "Hintergrundinformationen, die die KI fuer das Feedback am Ende erhaelt.",
  "startTalkingPartnerExpression": "NeutralRelaxed",
  "talkingPartner01": "Mutter",
  "talkingPartner02": "",
  "talkingPartner03": "",
  "isKiteNovel": true,
  "novelColor": "#3B1A5C",
  "novelFrameColor": "#7B3FA0"
}
```

## Beispieldatei 2: Handlung (visual_novel_event_list.txt)

Die Handlung besteht aus Passagen (beginnen mit `::`), Verzweigungen
(`[[Text->Ziel]]`) und Regieanweisungen (in `>>...<<`), z.B. wer spricht.

```twee
:: StoryTitle
Meine Test-Novels


:: StoryData
{
  "ifid": "D6499F53-9C4B-4F9A-8B03-4C14E45A5B21",
  "format": "Harlowe",
  "format-version": "3.3.9",
  "start": "Anfang",
  "zoom": 0.6
}


:: Anfang
>>Info<<
Hier steht der erzählende Einstiegstext.

[[Weiter->Erste Frage]]


:: Erste Frage
>>Character1|Neutral<<
Das sagt die Spielfigur.

[[Ende]]


:: Ende
>>Info<<
Damit endet die Test-Novels.
```

Weitere Möglichkeiten (weitere Gesprächspartner, Mimik, Sound, dann
Verzweigungen) findest du in den bestehenden Novels unter `novels_twee`.

## Häufige Fehler

| Fehler | Folge |
| --- | --- |
| Dateiname falsch geschrieben | Der Import läuft rot, mit Hinweis auf die fehlende Datei |
| Ungültiges JSON in den Metadaten (z.B. fehlendes Komma) | Der Import läuft rot, mit Zeilennummer |
| Ordnername passt zu keinem Hintergrundbild | Novel erscheint, aber ohne Hintergrundbild |

Bei Unsicherheit: einfach ausprobieren. Ein fehlgeschlagener Import
beschädigt nichts, und jede Korrektur startet einen neuen Versuch.
