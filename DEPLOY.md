# Déploiement — Bord'O (PWA)

La PWA est un site **statique** (HTML/CSS/JS, carte Leaflet, données chargées en
direct depuis l'API Open Data de Bordeaux Métropole). Aucun backend à héberger.

> Le dossier `app/` (application React Native) **n'est pas** déployé : `build.sh`
> ne copie que les fichiers web dans `dist/`, et Netlify ne met en ligne que le
> dossier `publish` (`dist/`). `app/` n'est donc jamais servi.

## Ce qui est servi (`dist/`)

| Fichier | Rôle |
|---|---|
| `index.html` | l'app (carte + liste + bandeau canicule) |
| `manifest.json` | manifest PWA (installable) |
| `sw.js` | service worker (coquille hors-ligne) |
| `og-image.png` | aperçu réseaux sociaux 1200×630 |
| `favicon.svg` / `favicon.png` | favicons |
| `apple-touch-icon.png` | icône iOS |
| `robots.txt` | indexation |

Build local pour vérifier : `bash build.sh` → génère `dist/`.

---

## Déploiement Netlify

**Via CLI :**
```bash
npm i -g netlify-cli
netlify deploy            # préversion (build + upload de dist/)
netlify deploy --prod     # production
```
Config lue depuis `netlify.toml` : `command = bash build.sh`, `publish = dist`.

**Via Git :** sur app.netlify.com → "Add new site" → import du repo. Le build
command et le publish directory sont déjà définis dans `netlify.toml`, rien à
configurer à la main.

---

## Après le premier déploiement (optionnel mais recommandé)

Les aperçus de lien (`og:image`) utilisent des chemins **relatifs** : la plupart
des plateformes (Facebook, LinkedIn, Slack, Discord) les résolvent correctement.
Pour une compatibilité maximale (notamment X/Twitter), ajoutez l'URL absolue une
fois le domaine connu, dans le `<head>` de `index.html` :

```html
<meta property="og:url" content="https://VOTRE-DOMAINE">
<meta property="og:image" content="https://VOTRE-DOMAINE/og-image.png">
<meta name="twitter:image" content="https://VOTRE-DOMAINE/og-image.png">
```

Validez l'aperçu :
- Facebook / général : https://www.opengraph.xyz
- X / Twitter : https://cards-dev.twitter.com/validator

## Régénérer les images de marque

`og-image.png`, `favicon.png` et `apple-touch-icon.png` sont produits par
`_make_assets.py` (Pillow) :
```bash
python _make_assets.py
```
