#!/usr/bin/env bash
# ============================================================================
# migrate_from_kite.sh — Migration HHN/Kite (Unity WebGL) -> kite-rework (Web)
#
# Pro Kite-Branch (main, lab01, standalone_test, ai_traqc) wird der passende
# kite-rework-Branch aufgebaut:
#   1. Twee-Quellen, Bilder und Audio aus dem Unity-Repo übernehmen
#      (ohne .meta-Dateien)
#   2. novels.json frisch aus allen Twee-Ordnern importieren (import_novel.py)
#   3. image-paths.json neu generieren (-g)
#   4. Commit je Branch (Conventional Commits)
#
# Ausführung in Git Bash (Windows) oder WSL, beide Repos lokal vorhanden:
#   bash migrate_from_kite.sh              # migriert alle 4 Branches, committet
#   PUSH=1 bash migrate_from_kite.sh       # zusätzlich: git push je Branch
#
# Voraussetzungen: git, python 3.x im PATH. Führt KEINE force-Operationen aus.
# ============================================================================
set -euo pipefail

KITE_REPO="${KITE_REPO:-$HOME/WorkProjects/Kite_GitHub/Kite}"
REWORK_REPO="${REWORK_REPO:-$HOME/WorkProjects/LabSW/kite-rework}"
PUSH="${PUSH:-0}"

# kite-rework-Branch -> zugehöriger Kite-Branch
BRANCHES=(
  "main|main"
  "lab01|lab01"
  "standalone_test|standalone_test"
  "ai_traqc|ai_traqc"
)

fail() { echo "FEHLER: $*" >&2; exit 1; }

[ -d "$KITE_REPO/Assets/_novels_twee" ] || fail "Kite-Repo nicht gefunden: $KITE_REPO"
[ -f "$REWORK_REPO/import_novel.py" ]   || fail "kite-rework nicht gefunden: $REWORK_REPO"

import_all_novels() {
  # novels.json frisch aufbauen (Schema-Root: {"visualNovels": []})
  printf '{\n  "visualNovels": []\n}\n' > app/assets/json/novels.json
  for d in app/assets/novels_twee/*/; do
    [ -f "$d/visual_novel_meta_data.txt" ] || continue
    echo "  Import: $d"
    python import_novel.py "$d" --append
  done
  echo "  Generiere image-paths.json ..."
  python import_novel.py -g
}

cd "$REWORK_REPO"
echo "== Vorbereitung: kite-rework auf den Stand von origin/main bringen =="
git fetch origin --prune
git checkout main
git pull --ff-only origin main

for entry in "${BRANCHES[@]}"; do
  RB="${entry%%|*}"   # kite-rework-Branch
  KB="${entry##*|}"  # Kite-Branch

  echo ""
  echo "=============================================="
  echo "== Migrriere Kite/$KB -> kite-rework/$RB"
  echo "=============================================="

  # --- 1. Unity-Repo auf den Quell-Branch bringen ---
  ( cd "$KITE_REPO" \
      && git fetch origin --prune \
      && git checkout "$KB" \
      && git pull --ff-only origin "$KB" ) \
    || fail "Kite-Branch '$KB' konnte nicht ausgecheckt werden (uncommittete Änderungen? git stash)" \
    || fail "Kite-Branch '$KB' konnte nicht ausgecheckt werden"

  # --- 2. kite-rework-Branch anlegen/auschecken (Basis: origin/main) ---
  if [ "$RB" = "main" ]; then
    git checkout main
  elif git show-ref --verify --quiet "refs/heads/$RB"; then
    git checkout "$RB"
  else
    git checkout -b "$RB" origin/main
  fi

  # --- 3. Inhalte übernehmen (ohne Unity-.meta) ---
  rm -rf app/assets/novels_twee
  mkdir -p app/assets/novels_twee
  cp -r "$KITE_REPO/Assets/_novels_twee/." app/assets/novels_twee/
  find app/assets/novels_twee -name '*.meta' -delete
  [ -f app/assets/novels_twee/list_of_novels.txt ] || true

  cp -r "$KITE_REPO/Assets/_Images/." app/assets/Images/
  find app/assets/Images -name '*.meta' -delete
  cp -r "$KITE_REPO/Assets/_AudioResources/." app/assets/AudioResources/
  find app/assets/AudioResources -name '*.meta' -delete

  # Hintergrund-Bilder normalisieren: App erwartet <Novel>_BG.png. GitHub Pages ist
  # case-sensitiv, Unity liefert teils *_bg.png; ausserdem fehlen einigen Novels
  # eigene Hintergründe (Unity nutzt dort Szenen-Prefabs) -> Fallback kopieren.
  for bg in app/assets/Images/Background/*_bg.png; do
    [ -e "$bg" ] || continue
    mv "$bg" "$(echo "$bg" | sed 's/_bg\.png$/_BG.png/')"
  done
  for d in app/assets/novels_twee/*/; do
    n="$(basename "$d")"
    [ -f "app/assets/Images/Background/${n}_BG.png" ] && continue
    for fallback in Hilfeplanung_BG Einstieg_BG Bank_BG; do
      if [ -f "app/assets/Images/Background/${fallback}.png" ]; then
        cp "app/assets/Images/Background/${fallback}.png" "app/assets/Images/Background/${n}_BG.png"
        echo "  Hinweis: kein ${n}_BG.png vorhanden - Fallback: ${fallback}.png"
        break
      fi
    done
  done

  # --- 4. Novels importieren ---
  import_all_novels

  # --- 5. Commit ---
  git add -A
  if git diff --cached --quiet; then
    echo "  Keine Änderungen auf $RB – übersprungen."
  else
    git commit -m "feat: content migration from HHN/Kite branch '$KB' (novels, images, audio)"
    echo "  Commit erstellt auf $RB."
  fi

  if [ "$PUSH" = "1" ]; then
    git push -u origin "$RB"
    echo "  $RB gepusht."
  else
    echo "  (Nicht gepusht – PUSH=1 setzen, um zu pushen.)"
  fi
done

echo ""
echo "Fertig. Bitte je Branch prüfen (App lokal starten) und dann pushen:"
echo "  cd ~/WorkProjects/LabSW/kite-rework && git push -u origin <branch>"
