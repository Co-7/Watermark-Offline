<div align="center">

# 💧 Watermark Offline

**Ajoutez un filigrane à vos images et PDF, directement dans le navigateur.**
**100 % hors-ligne · un seul fichier HTML · vos documents ne quittent jamais votre appareil.**

![Hors-ligne](https://img.shields.io/badge/hors--ligne-100%25-12805c)
![Fichier unique](https://img.shields.io/badge/fichier%20unique-index.html-2f5bea)
![Sans installation](https://img.shields.io/badge/installation-aucune-667085)
![Sans dépendance réseau](https://img.shields.io/badge/CDN-aucun-c0262d)

<img src="docs/screenshot.png" alt="Capture d'écran de Watermark Offline" width="900">

</div>

---

## Pourquoi ?

Envoyer la copie d'une **pièce d'identité**, d'un **justificatif de domicile** ou d'un **RIB** sans filigrane, c'est prendre le risque qu'elle soit réutilisée ailleurs. La plupart des sites de filigrane demandent d'**envoyer vos documents sur leurs serveurs**, ce qui va à l'encontre du but recherché.

**Watermark Offline** fait tout localement, dans votre navigateur. Ouvrez la page, déposez vos fichiers, exportez. C'est tout.

## ✨ Fonctionnalités

| | |
|---|---|
| 🔒 **Vraiment hors-ligne** | Les bibliothèques sont intégrées au fichier, et une *Content Security Policy* bloque tout accès réseau. Même par erreur, rien ne peut sortir. |
| ⚡ **Bon résultat dès le dépôt** | Le filigrane recommandé (discret mais visible) s'applique tout seul. Vous pouvez exporter immédiatement. |
| 🎨 **Couleur automatique** | Texte foncé sur fond clair, clair sur fond sombre, avec un léger contour pour rester lisible partout. |
| 📐 **Taille relative** | Le filigrane est proportionné à chaque image : rendu homogène, quelle que soit la résolution. |
| 📦 **Limite de taille en Mo** | 1, 2, **5 Mo (recommandé)**, 10, 20 Mo ou personnalisée. La qualité ne baisse que si nécessaire. |
| 📄 **PDF intacts** | Sur un PDF, le filigrane est du texte PDF natif : le contenu reste net et sélectionnable, pour quelques Ko seulement. |
| 🛡️ **Option « aplatir »** | Transforme les pages en image : le filigrane ne peut plus être retiré avec un éditeur PDF. |
| 🗂️ **Sorties au choix** | Un PDF unique, un PDF par fichier ou des images JPG, éventuellement regroupés dans un ZIP. |
| 🖼️ **Texte ou logo** | Texte libre, date du jour automatique, ou logo PNG transparent. |
| 🧹 **Métadonnées supprimées** | Les données EXIF des photos (GPS, modèle d'appareil…) sont retirées à l'export. |
| 🌗 **Agréable à utiliser** | Glisser-déposer partout, <kbd>Ctrl</kbd>+<kbd>V</kbd>, aperçu réel des pages PDF, comparaison avant/après (<kbd>Espace</kbd>), navigation au clavier, thème sombre, réglages mémorisés. |

## 🚀 Utilisation

### En ligne (GitHub Pages)

Si GitHub Pages est activé sur ce dépôt : **https://co-7.github.io/Watermark-Offline/**

> La page se charge depuis GitHub, mais le traitement reste **100 % local** : aucun fichier n'est envoyé.

### Hors-ligne

1. Téléchargez [`index.html`](index.html) (bouton *Download raw file*).
2. Ouvrez-le dans Chrome, Edge, Firefox ou Safari, même sans connexion.
3. Déposez vos images ou PDF, ajustez si besoin, puis cliquez sur **Exporter**.

### Conseils

- **Pièce d'identité** : indiquez le destinataire et l'usage, par exemple *« Copie pour l'INPI — dossier micro-entreprise »*, avec la date.
- **Démarche en ligne** : gardez la limite à **5 Mo**, ou **2 Mo** si le site est plus strict.
- **Sécurité maximale** : choisissez *PDF importés → Toujours aplatir*.

## ⚙️ Comment ça marche

```
Images ─┐                                       ┌─ JPG optimisé ──────────┐
        ├─► Canvas : rendu + filigrane ────────►│                          ├─► PDF / JPG / ZIP
PDF ────┤                                       └─ budget de taille (Mo)  ─┘
        └─► pdf-lib : texte PDF vectoriel ajouté (contenu d'origine intact)
```

- **Images** : ré-encodées en JPEG (qualité 0,86, côté max 3 508 px ≈ A4 à 300 dpi). Si une limite est fixée, le budget est réparti entre les pages : les pages légères gardent leur taille et les pages lourdes baissent d'abord en qualité, puis en résolution.
- **PDF** : le filigrane est un *Form XObject* transparent, réutilisé par toutes les pages de même format, avec la police Helvetica standard (non intégrée, donc quasi sans poids). Les pages pivotées sont gérées.
- **Aperçu PDF** : rendu réel des pages avec PDF.js, dont le *worker* est lui aussi intégré au fichier.

## 🛠️ Développement

Le code source est dans [`src/app.html`](src/app.html). Le fichier [`index.html`](index.html) est généré en y intégrant les bibliothèques :

```bash
python3 scripts/build.py   # nécessite Python 3.12+ et npm (téléchargement unique des bibliothèques dans vendor/)
```

```
.
├── index.html               # page finale, autonome (générée)
├── src/app.html             # interface et logique
├── scripts/build.py         # intègre pdf-lib et PDF.js dans index.html
├── docs/screenshot.png
└── THIRD_PARTY_LICENSES.md
```

## 🙏 Bibliothèques intégrées

- [pdf-lib](https://github.com/Hopding/pdf-lib) 1.17.1 — MIT
- [PDF.js](https://github.com/mozilla/pdf.js) 3.11.174 — Apache 2.0

Textes complets dans [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md).
