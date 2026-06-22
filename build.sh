#!/usr/bin/env bash
# Assemble la PWA Bord'O dans dist/ — n'inclut QUE les fichiers web statiques.
# Le dossier app/ (React Native) est volontairement exclu du déploiement.
set -e

rm -rf dist
mkdir -p dist
cp index.html manifest.json sw.js robots.txt \
   og-image.png favicon.svg favicon.png apple-touch-icon.png \
   dist/

echo "dist/ prêt :"
ls -1 dist
