#!/usr/bin/env python3
"""Erzeugt das Preload-Manifest image-paths.json (Ordner-Scan von
app/assets/Images). Die Datei steht in der .gitignore und wird im Deploy/CI
neu erzeugt; nach Novel-Imports ruft import_novel.py die Erzeugung auf.

Aufruf: python generate_manifests.py
Benutzt von .github/workflows/pages.yml.

ui-asset-service.js ist KEIN generiertes Manifest mehr, sondern eine normale
handgepflegte Quelldatei. Ihre Pruefung (jeder im Code benutzte uiAsset-Key
existiert, jede gemappte Datei existiert) macht die Validate-Pipeline
direkt aus dem Code heraus; das Tooling enthaelt keinen app-spezifischen
Inhalt mehr und ist damit auf allen Branches identisch.
"""

import json
import os
import sys


def generate_image_paths(images_dir=None, output_path=None):
    """Erzeugt image-paths.json automatisch, indem app/assets/Images rekursiv
    nach Bilddateien durchsucht wird. Gibt die Anzahl der gefundenen Pfade zurueck."""
    base_dir = os.path.dirname(__file__)
    if images_dir is None:
        images_dir = os.path.join(base_dir, 'app', 'assets', 'Images')
    if output_path is None:
        output_path = os.path.join(base_dir, 'app', 'assets', 'json', 'image-paths.json')

    image_extensions = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg'}

    if not os.path.isdir(images_dir):
        print(f"Fehler: Bildverzeichnis nicht gefunden: {images_dir}")
        return None

    paths = []
    for root, dirs, files in os.walk(images_dir):
        dirs.sort()
        for filename in sorted(files):
            if os.path.splitext(filename)[1].lower() in image_extensions:
                rel_path = os.path.relpath(os.path.join(root, filename), os.path.dirname(os.path.dirname(images_dir)))
                paths.append(rel_path.replace(os.sep, '/'))

    with open(output_path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(paths, f, indent=2, ensure_ascii=False)

    print(f"image-paths.json erzeugt: {len(paths)} Bilder in {output_path}")
    return len(paths)


def main():
    count = generate_image_paths()
    sys.exit(0 if count is not None else 1)


if __name__ == '__main__':
    main()
