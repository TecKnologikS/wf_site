# wf

Site de World Flag (worldflag.tecknologiks.com) : présentation, politique de confidentialité, support et mentions légales, en anglais (racine) et en français (`fr/`).

Site statique publié avec GitHub Pages (workflow `.github/workflows/pages.yml`, à chaque push sur `main`). Réglage à faire une fois sur GitHub : Settings → Pages → Source : « GitHub Actions ». Le domaine est donné par `CNAME`. Le DNS `worldflag` → `tecknologiks.github.io` (CNAME) est à créer chez Squarespace Domains.

Les pages sont générées par `build.py` (textes et gabarit communs) : modifier `build.py`, puis lancer `python3 build.py .` et committer les HTML.

| Page | Rôle | URL à déclarer |
| --- | --- | --- |
| `index.html`, `fr/index.html` | Présentation, lien App Store, Smart App Banner (Android : « bientôt », pas de lien Google Play) | App Store Connect → *Marketing URL* |
| `privacy.html`, `fr/confidentialite.html` | Politique de confidentialité (AdMob, UMP, ATT, autorisations Android) | App Store Connect → *Privacy Policy URL* ; AdMob → message RGPD ; Play Console → politique de confidentialité |
| `support.html`, `fr/support.html` | Contact et FAQ | App Store Connect → *Support URL* |
| `legal.html`, `fr/mentions-legales.html` | Mentions légales | — |

Polices Barlow Condensed auto-hébergées (`assets/fonts`, licence OFL incluse) : aucune ressource externe, aucun cookie.

## À garder à jour

La politique de confidentialité décrit le fonctionnement réel de l'app (consentement UMP au premier écran avec pub, puis ATT sur iOS, ligne « Confidentialité des pubs » des réglages, bannières et interstitiel). Toute évolution qui touche aux données (nouveau SDK, analytics, compte, synchronisation, achat intégré, localisation…) doit être reportée ici avant sa mise en ligne, ainsi que dans la fiche « Confidentialité » d'App Store Connect et le formulaire Sécurité des données de la Play Console. La date `UPDATED` aussi. Quand l'app Android sera publiée : ajouter le lien Google Play (`PLAY`) à l'accueil.

Icône : `assets/icon-*.png`, redimensionnée depuis `iosApp/iosApp/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png` du dépôt de l'app. Couleurs : `Palette.swift` (accent cobalt `#3A55C8`, clair ; `#8FA4FF`, sombre).

Ces textes ne remplacent pas un avis juridique.
