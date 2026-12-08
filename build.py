"""Generates the static pages of worldflag.tecknologiks.com (EN at the root, FR in fr/)."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])
APP_ID = "1579376140"
STORE = f"https://apps.apple.com/app/id{APP_ID}"
MAIL = "support@tecknologiks.com"
DOMAIN = "https://worldflag.tecknologiks.com/"
UPDATED = {"en": "December 8, 2026", "fr": "8 décembre 2026"}

PAGES = {
    "en": {"home": "index.html", "privacy": "privacy.html", "support": "support.html", "legal": "legal.html"},
    "fr": {"home": "index.html", "privacy": "confidentialite.html", "support": "support.html", "legal": "mentions-legales.html"},
}
LABELS = {
    "en": {"home": "Home", "privacy": "Privacy", "support": "Support", "legal": "Legal notice", "privacy_long": "Privacy policy"},
    "fr": {"home": "Accueil", "privacy": "Confidentialité", "support": "Support", "legal": "Mentions légales", "privacy_long": "Politique de confidentialité"},
}


def href(lang, page, from_lang):
    """Link from a page in from_lang to page in lang."""
    if lang == from_lang:
        return PAGES[lang][page] if page != "home" else "./"
    if lang == "fr":
        return "fr/" + (PAGES["fr"][page] if page != "home" else "")
    return "../" + (PAGES["en"][page] if page != "home" else "")


def render(lang, page, title, description, body):
    pre = "" if lang == "en" else "../"
    other = "fr" if lang == "en" else "en"
    L = LABELS[lang]
    current = ' aria-current="page"'
    nav = "\n".join(
        f'        <a href="{href(lang, p, lang)}"{current if p == page else ""}>{L[p]}</a>'
        for p in ("support", "privacy"))
    foot = "\n".join(f'        <a href="{href(lang, p, lang)}">{L["privacy_long"] if p == "privacy" else L[p]}</a>'
                     for p in ("home", "support", "privacy", "legal"))
    alt_en = DOMAIN + (PAGES["en"][page] if page != "home" else "")
    alt_fr = DOMAIN + "fr/" + (PAGES["fr"][page] if page != "home" else "")
    trademarks = ("App Store is a trademark of Apple Inc. Google, Google Play, Android and AdMob are trademarks of Google LLC. World Flag is not affiliated with these companies."
                  if lang == "en" else
                  "App Store est une marque d’Apple Inc. Google, Google Play, Android et AdMob sont des marques de Google LLC. World Flag n’est pas affilié à ces sociétés.")
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#3a55c8">
  <meta name="apple-itunes-app" content="app-id={APP_ID}">
  <link rel="icon" href="{pre}assets/icon-64.png" type="image/png">
  <link rel="apple-touch-icon" href="{pre}assets/icon-180.png">
  <link rel="alternate" hreflang="en" href="{alt_en}">
  <link rel="alternate" hreflang="fr" href="{alt_fr}">
  <link rel="alternate" hreflang="x-default" href="{alt_en}">
  <link rel="stylesheet" href="{pre}assets/style.css">
</head>
<body>
  <div class="wrap">
    <header class="site">
      <a class="brand" href="./">World Flag</a>
      <nav class="site" aria-label="{'Navigation' if lang == 'en' else 'Navigation'}">
{nav}
        <a href="{href(other, page, lang)}" hreflang="{other}" lang="{other}">{other.upper()}</a>
      </nav>
    </header>

{body}

    <footer class="site">
      <nav aria-label="{'Legal links' if lang == 'en' else 'Liens légaux'}">
{foot}
      </nav>
      <p>{trademarks}</p>
      <p>© 2026 <a href="https://tecknologiks.com/">TecKnologikS</a></p>
    </footer>
  </div>
</body>
</html>
"""


def app_icon(pre):
    """Icône de l'app (générée dans le dépôt de l'app : tools/icon)."""
    return f'        <img class="app-icon" src="{pre}assets/icon-512.png" width="160" height="160" alt="">'


def store_button(lang):
    en = lang == "en"
    return (f'<div class="buttons"><a class="button" href="{STORE}">{"Download on the App Store" if en else "Télécharger sur l’App Store"}</a></div>')


HOME = {
    "en": f"""    <main>
      <section class="hero">
{app_icon("")}
        <h1>Flags, capitals,<br>197 countries.</h1>
        <p class="lead">Travel the world and test your general knowledge: an atlas of all 197 countries, solo quizzes and a two-player duel on a single phone. On iPhone, iPad, Mac and, soon, Android.</p>
        {store_button('en')}
        <p class="price-note">Free, with ads. iOS: on the App Store. Android: coming soon to Google Play.</p>
      </section>

      <section class="features" aria-label="Features">
        <div class="feature"><h3>The atlas</h3><p>Every country with its flag and capital. Search by name or code, filter by continent, and open a page for each country.</p></div>
        <div class="feature"><h3>Practice</h3><p>Questions on flags, capitals, currencies, numbers and history. Pick your themes and your continent; the countries you miss come back at the right time.</p></div>
        <div class="feature"><h3>Round of 10</h3><p>A round of 10 questions, with a recap of your mistakes.</p></div>
        <div class="feature"><h3>Time trial</h3><p>60 seconds to rack up right answers and beat your record.</p></div>
        <div class="feature"><h3>Daily challenge</h3><p>10 questions, the same for everyone, one try a day. Keep your streak alive.</p></div>
        <div class="feature"><h3>Two-player duel</h3><p>Face to face on a single phone, laid flat between you. Choose the goal, the themes and the continent.</p></div>
      </section>

      <section class="pricing" aria-labelledby="pricing-title">
        <h2 id="pricing-title">Private by design</h2>
        <ul>
          <li>No account, no sign-up, no analytics, and no server of our own.</li>
          <li>Your answers, scores and streak stay on your device and disappear with the app.</li>
          <li>The only third-party SDK is Google Mobile Ads, with Google’s consent form where the law requires it. See the <a href="privacy.html">privacy policy</a>.</li>
        </ul>
      </section>
    </main>""",
    "fr": f"""    <main>
      <section class="hero">
{app_icon("../")}
        <h1>Drapeaux, capitales,<br>197 pays.</h1>
        <p class="lead">Fais le tour du monde et teste ta culture générale : un atlas des 197 pays, des quiz en solo et un duel à deux sur un même téléphone. Sur iPhone, iPad, Mac et, bientôt, Android.</p>
        {store_button('fr')}
        <p class="price-note">Gratuite, avec des pubs. iOS : sur l’App Store. Android : bientôt sur Google Play.</p>
      </section>

      <section class="features" aria-label="Fonctionnalités">
        <div class="feature"><h3>L’atlas</h3><p>Tous les pays avec leur drapeau et leur capitale. Recherche par nom ou par code, filtre par continent, et une fiche pour chaque pays.</p></div>
        <div class="feature"><h3>Entraînement</h3><p>Des questions sur les drapeaux, les capitales, les monnaies, les chiffres et l’histoire. Choisis tes thèmes et ton continent ; les pays que tu rates reviennent au bon moment.</p></div>
        <div class="feature"><h3>Partie de 10</h3><p>Dix questions, avec le récap de tes erreurs.</p></div>
        <div class="feature"><h3>Contre-la-montre</h3><p>60 secondes pour enchaîner les bonnes réponses et battre ton record.</p></div>
        <div class="feature"><h3>Défi du jour</h3><p>10 questions, les mêmes pour tout le monde, un seul essai par jour. Garde ta série en vie.</p></div>
        <div class="feature"><h3>Duel à deux</h3><p>Face à face sur un seul téléphone, posé à plat entre vous deux. Choisis l’objectif, les thèmes et le continent.</p></div>
      </section>

      <section class="pricing" aria-labelledby="pricing-title">
        <h2 id="pricing-title">Respectueuse de ta vie privée</h2>
        <ul>
          <li>Pas de compte, pas d’inscription, pas d’outil de statistiques, aucun serveur à nous.</li>
          <li>Tes réponses, tes scores et ta série restent sur ton appareil et disparaissent avec l’app.</li>
          <li>Le seul SDK tiers est Google Mobile Ads, avec le formulaire de consentement de Google là où la loi l’exige. Voir la <a href="confidentialite.html">politique de confidentialité</a>.</li>
        </ul>
      </section>
    </main>""",
}

ADMOB_ROWS_EN = [
    ("Approximate location (from your IP address)", "Third-party advertising, analytics"),
    ("Device identifiers (advertising identifier, if you allow it, or an app-scoped identifier)", "Third-party advertising, analytics"),
    ("Product interactions (app launches, taps, ad views)", "Third-party advertising, analytics"),
    ("Advertising data (ads you have seen)", "Third-party advertising, analytics"),
    ("Crash logs and performance data", "Diagnostics, analytics"),
]
ADMOB_ROWS_FR = [
    ("Localisation approximative (à partir de l’adresse IP)", "Publicité tierce, mesure d’audience"),
    ("Identifiants de l’appareil (identifiant publicitaire si tu l’autorises, ou un identifiant propre à l’app)", "Publicité tierce, mesure d’audience"),
    ("Interactions (lancements de l’app, touches, annonces vues)", "Publicité tierce, mesure d’audience"),
    ("Données publicitaires (annonces vues)", "Publicité tierce, mesure d’audience"),
    ("Rapports de plantage et données de performance", "Diagnostic, mesure d’audience"),
]


def table(head, rows):
    r = "\n".join(f"          <tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
    return f"""<div class="table-wrap"><table>
        <thead><tr><th>{head[0]}</th><th>{head[1]}</th></tr></thead>
        <tbody>
{r}
        </tbody>
      </table></div>"""


PRIVACY = {
    "en": f"""    <main class="doc">
      <h1>Privacy policy</h1>
      <p class="updated">Last updated: {UPDATED['en']}</p>
      <p class="summary"><strong>In short:</strong> World Flag has no account and no server of its own. Your answers, scores and streak stay on your device, and the country data is built into the app. The app shows ads through Google AdMob, which collects data to serve and measure ads, and personalises them only if you agree. The app does not use your location, camera or microphone. This page has a part common to all platforms, then a part for iOS (iPhone, iPad, Mac) and a part for Android.</p>
      <p class="toc">On this page: <a href="#common">All platforms</a> · <a href="#ios">iOS (iPhone, iPad, Mac)</a> · <a href="#android">Android</a></p>

      <h2 id="common">All platforms</h2>

      <h3>1. Who is responsible</h3>
      <p>World Flag and this website are published by TecKnologikS, data controller under the General Data Protection Regulation (GDPR). Contact for any question about your data: <a href="mailto:{MAIL}">{MAIL}</a>.</p>

      <h3>2. Data stored on your device</h3>
      <p>Your progress (your answers, your scores, your best time-trial score and your daily-challenge streak) is stored only on your device, in the app. There is no account, no sign-up, no analytics tool, and TecKnologikS has no server that receives this data. Deleting the app erases it.</p>

      <h3>3. Country data</h3>
      <p>The data on the 197 countries (flags, capitals, currencies, figures, country pages) is embedded in the app: the atlas and the quizzes work without sending anything.</p>

      <h3>4. Advertising (Google AdMob) and consent</h3>
      <p>The app shows banners and an interstitial ad, provided by Google AdMob through the Google Mobile Ads SDK, the only third-party SDK in the app. The SDK collects the following data:</p>
      {table(('Data', 'Purpose'), ADMOB_ROWS_EN)}
      <p>This data may be used to track you across apps and websites of other companies, only with your permission. Learn more in <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites or apps that use its services</a> and in <a href="https://policies.google.com/privacy">Google’s privacy policy</a>.</p>
      <p><strong>Where Google’s consent platform requires it (the European Economic Area, the United Kingdom and Switzerland)</strong>, a consent form (Google User Messaging Platform, UMP) is shown on the first screen that displays an ad. You can accept, refuse or choose by purpose. If you refuse, ads may still be shown, without personalisation.</p>

      <h3>5. Service providers</h3>
      {table(('Provider', 'Role'), [
          ("Google LLC / Google Ireland Ltd", "Ads (AdMob) and the consent form (User Messaging Platform)"),
          ("Apple Inc.", "App Store distribution, App Tracking Transparency (iOS)"),
          ("Google LLC / Google Ireland Ltd", "Google Play distribution (Android version, coming soon)"),
          ("GitHub, Inc. (United States)", "Hosting of this website (technical connection data such as your IP address)"),
      ])}
      <p>Some providers are located outside the European Union. These transfers are covered by the safeguards provided by the GDPR (in particular the EU–US Data Privacy Framework or standard contractual clauses).</p>

      <h3>6. Legal bases</h3>
      <ul>
        <li>Your consent: personalised ads, the advertising identifier, and storing or reading information on your device for advertising.</li>
        <li>Our legitimate interest: showing non-personalised ads that keep the app free, and measuring and protecting them against fraud.</li>
      </ul>

      <h3>7. How long</h3>
      <ul>
        <li>Progress: on your device, until you delete the app.</li>
        <li>Advertising data: kept by Google under its own retention rules.</li>
        <li>Data received by Apple or Google Play: kept under their own rules.</li>
      </ul>

      <h3 id="changing">8. Withdrawing your consent, deleting your data, your rights</h3>
      <ul>
        <li><strong>Changing or withdrawing your consent for ads:</strong> delete the app, then install it again: the consent form will be shown again on the first screen that displays an ad. On Android, Google backup can restore your previous choice: turn off the app’s backup in your device settings, or delete it from your Google backup, before reinstalling (see the Android part below). You can also write to <a href="mailto:{MAIL}">{MAIL}</a>.</li>
        <li><strong>Your data:</strong> delete the app. TecKnologikS has no account and no user database, so there is nothing else to delete on our side.</li>
        <li><strong>Your rights:</strong> you have the right to access, rectify, erase, object to, restrict and port your data, and to withdraw your consent. To exercise them, write to <a href="mailto:{MAIL}">{MAIL}</a>. For data held by Google or Apple, you can also contact them directly. You can lodge a complaint with your data protection authority (in France, the CNIL: <a href="https://www.cnil.fr">www.cnil.fr</a>).</li>
      </ul>

      <h3>9. Children</h3>
      <p>TecKnologikS does not knowingly collect personal data from children. Parents can turn off tracking in the device settings (see the iOS and Android parts below) and refuse personalised ads in the consent form.</p>

      <h3>10. This website</h3>
      <p>This website sets no cookies and loads no third-party resources.</p>

      <h2 id="ios">iOS (iPhone, iPad, Mac)</h2>
      <p>The app runs on iPhone and iPad, and on Mac with Apple Silicon as an iPad app. On these devices the Google Mobile Ads SDK for iOS is used.</p>
      <ul>
        <li><strong>App Tracking Transparency:</strong> after the consent form, the system asks whether the app may track you across apps and websites of other companies, that is, use your advertising identifier (IDFA). The app explains that your advertising identifier is used to show you more relevant ads, which keep the app free.</li>
        <li><strong>The IDFA is used only if you allow it.</strong> If you refuse, the advertising identifier is not shared.</li>
        <li><strong>Changing your choice:</strong> iOS Settings → Privacy &amp; Security → Tracking, then turn World Flag on or off. To change or withdraw your consent for ads, see section 8.</li>
        <li><strong>App Store privacy label:</strong> the “App Privacy” section of the App Store page of World Flag lists the data described in this policy (the data collected by Google’s advertising SDK, listed in section 4).</li>
      </ul>

      <h2 id="android">Android</h2>
      <p>The Android version is coming soon to Google Play. It uses the Google Mobile Ads SDK for Android.</p>
      <ul>
        <li><strong>Advertising identifier:</strong> there is no separate tracking prompt on Android: the consent form (UMP, see section 4) is the step that applies. The advertising identifier is the one managed by Android and used by the Google Mobile Ads SDK.</li>
        <li><strong>Resetting or deleting it:</strong> Android Settings → Privacy → Ads, or Settings → Google → Ads depending on the device, where you can reset or delete your advertising ID.</li>
        <li><strong>Permissions:</strong> the app declares the following permissions, all of them for Google’s advertising library: internet access and network state, to load ads; the advertising ID and the Android ad services (advertising ID, attribution, topics); keeping the device awake and running a foreground service for a short time. The app requests no access to your location, storage, photos, camera, contacts or microphone. It has no in-app purchase and no tracking of its own.</li>
        <li><strong>Backup:</strong> the system backup (Google backup) is enabled in the app. If backup is on in your device settings, Google may store the app’s data in your Google account and restore it when you set up a new device, under Google’s own privacy policy. You can turn it off in your device settings, or delete the app’s data from your Google backup: otherwise a reinstall may restore your previous consent choice (see section 8).</li>
        <li><strong>Google Play “Data safety”:</strong> the “Data safety” section of the Google Play page of World Flag lists the data described in this policy (the data collected by Google’s advertising SDK, listed in section 4).</li>
      </ul>

      <h2>Changes</h2>
      <p>If this policy changes, the date at the top of the page will be updated.</p>
    </main>""",
    "fr": f"""    <main class="doc">
      <h1>Politique de confidentialité</h1>
      <p class="updated">Dernière mise à jour : {UPDATED['fr']}</p>
      <p class="summary"><strong>En bref :</strong> World Flag n’a ni compte ni serveur à lui. Tes réponses, tes scores et ta série restent sur ton appareil, et les données des pays sont embarquées dans l’app. L’app affiche des pubs via Google AdMob, qui collecte des données pour diffuser et mesurer les annonces, et ne les personnalise que si tu es d’accord. L’app n’utilise ni ta position, ni ton appareil photo, ni ton micro. Cette page a une partie commune à toutes les plateformes, puis une partie pour iOS (iPhone, iPad, Mac) et une partie pour Android.</p>
      <p class="toc">Sur cette page : <a href="#commun">Toutes les plateformes</a> · <a href="#ios">iOS (iPhone, iPad, Mac)</a> · <a href="#android">Android</a></p>

      <h2 id="commun">Toutes les plateformes</h2>

      <h3>1. Responsable du traitement</h3>
      <p>World Flag et ce site sont édités par TecKnologikS, responsable du traitement au sens du Règlement général sur la protection des données (RGPD). Contact pour toute question sur tes données : <a href="mailto:{MAIL}">{MAIL}</a>.</p>

      <h3>2. Données stockées sur ton appareil</h3>
      <p>Ta progression (tes réponses, tes scores, ton meilleur score du contre-la-montre et ta série du défi du jour) est stockée uniquement sur ton appareil, dans l’app. Il n’y a ni compte, ni inscription, ni outil de statistiques, et TecKnologikS n’a aucun serveur qui reçoive ces données. Supprimer l’app les efface.</p>

      <h3>3. Données des pays</h3>
      <p>Les données sur les 197 pays (drapeaux, capitales, monnaies, chiffres, fiches des pays) sont embarquées dans l’app : l’atlas et les quiz fonctionnent sans rien envoyer.</p>

      <h3>4. Publicité (Google AdMob) et consentement</h3>
      <p>L’app affiche des bannières et une publicité interstitielle, fournies par Google AdMob via le SDK Google Mobile Ads, le seul SDK tiers de l’app. Le SDK collecte les données suivantes :</p>
      {table(('Donnée', 'Finalité'), ADMOB_ROWS_FR)}
      <p>Ces données peuvent servir à te suivre sur les apps et sites d’autres sociétés, uniquement avec ton accord. Pour en savoir plus : <a href="https://policies.google.com/technologies/partner-sites?hl=fr">Comment Google utilise les informations des sites ou applications qui utilisent ses services</a> et <a href="https://policies.google.com/privacy?hl=fr">les règles de confidentialité de Google</a>.</p>
      <p><strong>Là où la plateforme de consentement de Google l’exige (l’Espace économique européen, le Royaume-Uni et la Suisse)</strong>, un formulaire de consentement (Google User Messaging Platform, UMP) s’affiche au premier écran qui affiche une pub. Tu peux accepter, refuser ou choisir finalité par finalité. Si tu refuses, des pubs peuvent quand même s’afficher, sans personnalisation.</p>

      <h3>5. Prestataires</h3>
      {table(('Prestataire', 'Rôle'), [
          ("Google LLC / Google Ireland Ltd", "Publicité (AdMob) et formulaire de consentement (User Messaging Platform)"),
          ("Apple Inc.", "Distribution sur l’App Store, App Tracking Transparency (iOS)"),
          ("Google LLC / Google Ireland Ltd", "Distribution sur Google Play (version Android, bientôt)"),
          ("GitHub, Inc. (États-Unis)", "Hébergement de ce site (données techniques de connexion, comme l’adresse IP)"),
      ])}
      <p>Certains prestataires sont situés hors de l’Union européenne. Ces transferts sont encadrés par les garanties prévues par le RGPD (notamment le Data Privacy Framework UE–États-Unis ou des clauses contractuelles types).</p>

      <h3>6. Bases légales</h3>
      <ul>
        <li>Ton consentement : publicité personnalisée, identifiant publicitaire, et stockage ou lecture d’informations sur ton appareil à des fins publicitaires.</li>
        <li>Notre intérêt légitime : afficher des pubs non personnalisées qui gardent l’app gratuite, les mesurer et les protéger contre la fraude.</li>
      </ul>

      <h3>7. Durées de conservation</h3>
      <ul>
        <li>Progression : sur ton appareil, jusqu’à ce que tu supprimes l’app.</li>
        <li>Données publicitaires : conservées par Google selon ses propres règles.</li>
        <li>Données reçues par Apple ou Google Play : conservées selon leurs propres règles.</li>
      </ul>

      <h3 id="changer">8. Retirer ton consentement, supprimer tes données, tes droits</h3>
      <ul>
        <li><strong>Modifier ou retirer ton consentement pour la publicité :</strong> supprime l’app puis réinstalle-la : le formulaire s’affichera de nouveau au premier écran qui affiche une pub. Sur Android, la sauvegarde Google peut restaurer ton choix précédent : désactive la sauvegarde de l’app dans les réglages de ton appareil, ou supprime-la de ta sauvegarde Google, avant de réinstaller (voir la partie Android ci-dessous). Tu peux aussi écrire à <a href="mailto:{MAIL}">{MAIL}</a>.</li>
        <li><strong>Tes données :</strong> supprime l’app. TecKnologikS n’a ni compte ni base d’utilisateurs : il n’y a rien d’autre à supprimer de notre côté.</li>
        <li><strong>Tes droits :</strong> tu disposes d’un droit d’accès, de rectification, d’effacement, d’opposition, de limitation et de portabilité, ainsi que du droit de retirer ton consentement. Pour les exercer, écris à <a href="mailto:{MAIL}">{MAIL}</a>. Pour les données détenues par Google ou Apple, tu peux aussi les contacter directement. Tu peux introduire une réclamation auprès de la CNIL : <a href="https://www.cnil.fr">www.cnil.fr</a>.</li>
      </ul>

      <h3>9. Enfants</h3>
      <p>TecKnologikS ne collecte sciemment aucune donnée personnelle d’enfants. Les parents peuvent désactiver le suivi dans les réglages de l’appareil (voir les parties iOS et Android ci-dessous) et refuser la publicité personnalisée dans le formulaire de consentement.</p>

      <h3>10. Ce site</h3>
      <p>Ce site ne dépose aucun cookie et ne charge aucune ressource tierce.</p>

      <h2 id="ios">iOS (iPhone, iPad, Mac)</h2>
      <p>L’app fonctionne sur iPhone et iPad, et sur Mac avec puce Apple en tant qu’app iPad. Sur ces appareils, c’est le SDK Google Mobile Ads pour iOS qui est utilisé.</p>
      <ul>
        <li><strong>App Tracking Transparency :</strong> après le formulaire de consentement, le système demande si l’app peut te suivre sur les apps et sites d’autres sociétés, c’est-à-dire utiliser ton identifiant publicitaire (IDFA). L’app explique que ton identifiant publicitaire sert à te montrer des pubs plus pertinentes, qui gardent l’app gratuite.</li>
        <li><strong>L’IDFA n’est utilisé que si tu l’autorises.</strong> Si tu refuses, l’identifiant publicitaire n’est pas partagé.</li>
        <li><strong>Changer ton choix :</strong> Réglages iOS → Confidentialité et sécurité → Suivi, puis active ou désactive World Flag. Pour modifier ou retirer ton consentement pour les pubs, voir la section 8.</li>
        <li><strong>Fiche « Confidentialité » de l’App Store :</strong> la section « Confidentialité de l’app » de la page App Store de World Flag reprend les données décrites dans cette politique (les données collectées par le SDK publicitaire de Google, listées à la section 4).</li>
      </ul>

      <h2 id="android">Android</h2>
      <p>La version Android arrive bientôt sur Google Play. Elle utilise le SDK Google Mobile Ads pour Android.</p>
      <ul>
        <li><strong>Identifiant publicitaire :</strong> il n’y a pas de demande de suivi séparée sur Android : le formulaire de consentement (UMP, voir section 4) est l’étape qui s’applique. L’identifiant publicitaire est celui géré par Android et utilisé par le SDK Google Mobile Ads.</li>
        <li><strong>Le réinitialiser ou le supprimer :</strong> Paramètres Android → Confidentialité → Annonces, ou Paramètres → Google → Annonces selon l’appareil, où tu peux réinitialiser ou supprimer ton identifiant publicitaire.</li>
        <li><strong>Autorisations :</strong> l’app déclare les autorisations suivantes, toutes pour la bibliothèque publicitaire de Google : accès à Internet et état du réseau, pour charger les pubs ; identifiant publicitaire et services publicitaires d’Android (identifiant publicitaire, attribution, sujets) ; maintien de l’appareil éveillé et service au premier plan pour une courte durée. L’app ne demande aucun accès à ta position, ton stockage, tes photos, ton appareil photo, tes contacts ni ton micro. Elle n’a aucun achat intégré et aucun suivi qui lui soit propre.</li>
        <li><strong>Sauvegarde :</strong> la sauvegarde du système (sauvegarde Google) est activée dans l’app. Si elle est activée dans les réglages de ton appareil, Google peut conserver les données de l’app dans ton compte Google et les restaurer quand tu configures un nouvel appareil, selon sa propre politique de confidentialité. Tu peux la désactiver dans les réglages de ton appareil, ou supprimer les données de l’app de ta sauvegarde Google : sinon, une réinstallation peut restaurer ton choix de consentement précédent (voir section 8).</li>
        <li><strong>Section « Sécurité des données » de Google Play :</strong> la section « Sécurité des données » de la page Google Play de World Flag reprend les données décrites dans cette politique (les données collectées par le SDK publicitaire de Google, listées à la section 4).</li>
      </ul>

      <h2>Modifications</h2>
      <p>Si cette politique change, la date en haut de la page sera mise à jour.</p>
    </main>""",
}

SUPPORT = {
    "en": f"""    <main class="doc">
      <h1>Support</h1>
      <p>A question, a bug, a wrong answer? Write to <a href="mailto:{MAIL}">{MAIL}</a>. If something goes wrong, tell us your device model and your iOS version (or Android version).</p>

      <h2>Frequently asked questions</h2>
      <h3>How do I change or withdraw my ad consent?</h3>
      <p>Delete the app, then install it again: the consent form (shown where Google’s consent platform requires it, in particular in the European Economic Area, the United Kingdom and Switzerland) will appear again on the first screen that displays an ad. On Android, Google backup can restore your previous choice: turn off the app’s backup or delete it from your Google backup first. You can also write to <a href="mailto:{MAIL}">{MAIL}</a>. To turn off ad tracking, go to iOS Settings → Privacy &amp; Security → Tracking; on Android, reset or delete your advertising identifier in Android Settings → Privacy → Ads (or Settings → Google → Ads; wording varies by device). See also <a href="privacy.html#changing">“Changing your choices” in the privacy policy</a>.</p>
      <h3>Where are my scores and my streak?</h3>
      <p>Your progress is stored only on your device. It is not synchronised between your devices, and it is erased when you delete the app. See the <a href="privacy.html">privacy policy</a>.</p>
      <h3>A flag, a capital or a figure looks wrong</h3>
      <p>The country data is built into the app and updated with new versions. To report an error, write to <a href="mailto:{MAIL}">{MAIL}</a> with the country name and what you expected.</p>
      <h3>Which platforms is World Flag on?</h3>
      <p>iOS: iPhone, iPad and Mac (with Apple Silicon, as an iPad app), on the <a href="{STORE}">App Store</a>. Android: coming soon to Google Play.</p>
    </main>""",
    "fr": f"""    <main class="doc">
      <h1>Support</h1>
      <p>Une question, un bug, une réponse erronée ? Écris à <a href="mailto:{MAIL}">{MAIL}</a>. Si quelque chose ne marche pas, indique ton modèle d’appareil et ta version d’iOS (ou d’Android).</p>

      <h2>Questions fréquentes</h2>
      <h3>Comment modifier ou retirer mon consentement pour les pubs ?</h3>
      <p>Supprime l’app puis réinstalle-la : le formulaire de consentement (affiché là où la plateforme de consentement de Google l’exige, notamment dans l’Espace économique européen, au Royaume-Uni et en Suisse) s’affichera de nouveau au premier écran qui affiche une pub. Sur Android, la sauvegarde Google peut restaurer ton choix précédent : désactive d’abord la sauvegarde de l’app ou supprime-la de ta sauvegarde Google. Tu peux aussi écrire à <a href="mailto:{MAIL}">{MAIL}</a>. Pour désactiver le suivi publicitaire, va dans Réglages iOS → Confidentialité et sécurité → Suivi ; sur Android, réinitialise ou supprime ton identifiant publicitaire dans Paramètres Android → Confidentialité → Annonces (ou Paramètres → Google → Annonces ; libellés variables selon l’appareil). Voir aussi <a href="confidentialite.html#changer">« Changer tes choix » dans la politique de confidentialité</a>.</p>
      <h3>Où sont mes scores et ma série ?</h3>
      <p>Ta progression est stockée uniquement sur ton appareil. Elle n’est pas synchronisée entre tes appareils et elle est effacée quand tu supprimes l’app. Voir la <a href="confidentialite.html">politique de confidentialité</a>.</p>
      <h3>Un drapeau, une capitale ou un chiffre semble faux</h3>
      <p>Les données des pays sont embarquées dans l’app et mises à jour avec les nouvelles versions. Pour signaler une erreur, écris à <a href="mailto:{MAIL}">{MAIL}</a> avec le nom du pays et ce que tu attendais.</p>
      <h3>Sur quelles plateformes est World Flag ?</h3>
      <p>iOS : iPhone, iPad et Mac (avec puce Apple, en tant qu’app iPad), sur l’<a href="{STORE}">App Store</a>. Android : bientôt sur Google Play.</p>
    </main>""",
}

LEGAL = {
    "en": f"""    <main class="doc">
      <h1>Legal notice</h1>
      <h2>Publisher</h2>
      <p>TecKnologikS<br>Contact: <a href="mailto:{MAIL}">{MAIL}</a></p>
      <p>Publication director: TecKnologikS</p>
      <h2>Website hosting</h2>
      <p>GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States — <a href="https://github.com">github.com</a>.</p>
      <h2>Intellectual property</h2>
      <p>The texts, visuals and code of World Flag are the property of the publisher. The Barlow Condensed font is used under the SIL Open Font License 1.1.</p>
      <p>App Store is a trademark of Apple Inc.; Google, Google Play, Android and AdMob are trademarks of Google LLC. World Flag is neither affiliated with nor endorsed by these companies.</p>
      <h2>Personal data</h2>
      <p>See the <a href="privacy.html">privacy policy</a>. This website sets no cookies.</p>
    </main>""",
    "fr": f"""    <main class="doc">
      <h1>Mentions légales</h1>
      <h2>Éditeur</h2>
      <p>TecKnologikS<br>Contact : <a href="mailto:{MAIL}">{MAIL}</a></p>
      <p>Directeur de la publication : TecKnologikS</p>
      <h2>Hébergement du site</h2>
      <p>GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis — <a href="https://github.com">github.com</a>.</p>
      <h2>Propriété intellectuelle</h2>
      <p>Les textes, visuels et le code de World Flag sont la propriété de l’éditeur. La police Barlow Condensed est utilisée sous licence SIL Open Font License 1.1.</p>
      <p>App Store est une marque d’Apple Inc. ; Google, Google Play, Android et AdMob sont des marques de Google LLC. World Flag n’est ni affilié à ces sociétés ni approuvé par elles.</p>
      <h2>Données personnelles</h2>
      <p>Voir la <a href="confidentialite.html">politique de confidentialité</a>. Ce site ne dépose aucun cookie.</p>
    </main>""",
}

META = {
    "home": {"en": ("World Flag — flags, capitals and 197 countries", "An atlas of all 197 countries and quizzes on flags, capitals, currencies and more: practice, time trial, daily challenge and a two-player duel. Free on iPhone, iPad and Mac."),
             "fr": ("World Flag — drapeaux, capitales et 197 pays", "Un atlas des 197 pays et des quiz sur les drapeaux, les capitales, les monnaies et plus : entraînement, contre-la-montre, défi du jour et duel à deux. Gratuit sur iPhone, iPad et Mac.")},
    "privacy": {"en": ("Privacy policy — World Flag", "How World Flag handles your data: progress on your device, Google AdMob ads and consent, Android permissions."),
                "fr": ("Politique de confidentialité — World Flag", "Comment World Flag traite tes données : progression sur ton appareil, pubs et consentement Google AdMob, autorisations Android.")},
    "support": {"en": ("Support — World Flag", "Contact and frequently asked questions."),
                "fr": ("Support — World Flag", "Contact et questions fréquentes.")},
    "legal": {"en": ("Legal notice — World Flag", "Publisher and hosting of the World Flag website."),
              "fr": ("Mentions légales — World Flag", "Éditeur et hébergeur du site de World Flag.")},
}

BODIES = {"home": HOME, "privacy": PRIVACY, "support": SUPPORT, "legal": LEGAL}

(OUT / "fr").mkdir(parents=True, exist_ok=True)
for lang in ("en", "fr"):
    for page, bodies in BODIES.items():
        title, desc = META[page][lang]
        path = OUT / PAGES[lang][page] if lang == "en" else OUT / "fr" / PAGES[lang][page]
        path.write_text(render(lang, page, title, desc, bodies[lang]), encoding="utf-8")
        print("wrote", path.relative_to(OUT))
