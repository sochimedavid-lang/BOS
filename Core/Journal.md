# Journal

## 2026-10-12 — Onboarding
- Onboarding complété. Niveau : pré-lancement (0 vente, 0 audience, budget pub dispo).
- Projet : 2 formations (A motion design IA middle ticket, B pubs IA Higgsfield low ticket). Marché Bénin, puis CI. Acquisition Meta + TikTok Ads.
- Objectif : 3 M FCFA/mois. Palier 1 : 10 ventes en 14 jours.
- Décision BOS : lancer A seul, en prévente + cohorte live (démarrage 19/10), via Meta click-to-WhatsApp. B en attente. « Pôle entrepreneurs » sorti de A.
- Bottleneck : offre non validée par le marché.
- Points ouverts : origine/montant des preuves, compétence motion de l'entrepreneur, budget pub/jour.

## 2026-10-12 — Décisions de lancement
- Validé : formation motion d'abord, garantie 7 jours, « pôle entrepreneurs » retiré.
- Changements de l'entrepreneur : site + paiement Chariow (pas de vente par WhatsApp) ; prix 9 900 FCFA (lancement) puis 15 000 ; pas de lives ; communauté WhatsApp après achat ; objectif 10 ventes avant dimanche ; lancement mardi soir / mercredi.
- BOS : page de vente V1 construite. Points ouverts : vidéo existante qu'il veut utiliser comme contenu (droits ?), méthode exacte MTN MoMo pour payer Claude, preuves.

## 2026-10-12 — Refonte de la page
- L'entrepreneur rejette la page V1 (pas assez pro/belle). Concurrent fourni : Ibrahim Oué (analysé → Business.md › Concurrence).
- BOS : 3 directions visuelles maquettées (A Studio, B Cinéma, C Afro-moderne) → `Output/site/directions/`. En attente du choix.
- Question critique posée : la « personne aux contrats de 500 000 F » est-elle Ibrahim Oué ? Si oui, ses preuves ne sont pas utilisables.
- Retour : aucune des 3 directions ne plaît. La personne aux preuves n'est pas Ibrahim Oué. Selon l'entrepreneur, les « 15 000 apprenants » d'Ibrahim sont faux.
- BOS : on change de méthode → références de goût de l'entrepreneur avant toute nouvelle maquette.

## 2026-10-12 — Page de vente finale (V2)
- L'entrepreneur adore le style D2 (tech chaleureux) ; références de goût : ofmstarter.com (captures fournies).
- BOS : page finale `Output/site/index.html` sur la structure d'OFM Starter, adaptée sans faux témoignages : hero + lecteur vidéo + « ce qui est inclus » (valeur estimée 80 000 F → 9 900 F), chiffres produit, bandeau, démo « phrase → vidéo », « pourquoi 9 900 F », exemples, programme, grille de prix, 3 étapes, manifeste, garantie, FAQ, carte finale, avertissement revenus.
- Emplacements prêts (cachés tant que vides) : vidéo de présentation, témoignages, preuves. Tout se règle dans le bloc CONFIG.
- V1 archivée : `Output/site/v1-rejetee.html`.

## 2026-10-12 — Nom du produit
- BOS a proposé Motion Starter (reco), Motion 7, Studio IA, Prompt Motion. L'entrepreneur choisit « Vibe Motion ».
- BOS a déconseillé (nom du challenge d'Ibrahim Oué). Vérif. bibliothèque pub Meta : aucune pub « Vibe Motion » active, mais Ibrahim a déjà fait des pubs (sept. 2025, juin 2026) et des affiliés diffusent des pubs à son nom (dont une créée le 11/10/2026). Décision de l'entrepreneur respectée.
- Page renommée « Vibe Motion ». Description Chariow rédigée : `Output/2026-10-13_Description_Chariow_Vibe_Motion.md`.

## 2026-10-13 — Visuels Chariow
- Vignette 1200×1200 (1:1, sans texte superposé) et bannière 1620×600 (ratio 2,7) aux formats recommandés par Chariow → `Output/visuels/`.

## 2026-10-13 — Guide PDF (produit livré par Chariow)
- `Output/formation/Vibe-Motion-Guide.pdf` (~31 p.) : bienvenue, lexique, modules 0 à 5 complets avec instructions à copier, 50 instructions bonus, plan 7 jours, garantie.
- Vérifié : install Claude Code (docs officielles), Claude Pro requis pour Claude Code, Bénin et CI dans les pays supportés, carte virtuelle MoMo Card MTN Bénin (CG déc. 2025), commande skills Remotion `npx skills add remotion-dev/skills`.
- À compléter : lien communauté WhatsApp + contact support (repères rouges dans le PDF).
- Guide basculé de Remotion vers HyperFrames (demande de l'entrepreneur : c'est l'outil qu'il a testé). Prérequis ajoutés : Node 22+, FFmpeg, `npx skills add heygen-com/hyperframes`, `npx hyperframes browser ensure`, preview/render. Sources : quickstart + GitHub HyperFrames.

## 2026-10-13 — Paiement branché
- Produit Chariow créé : https://peryal.mychariow.shop/prd_zqv7lcu4/checkout (boutique « peryal »). Branché sur tous les boutons de la page de vente (lien direct plutôt que widget, pour garder le design).
- Widget Chariow intégré à la demande de l'entrepreneur : bouton natif masqué, nos 6 boutons ouvrent la fenêtre de paiement Chariow (couleur #F4511E) ; repli automatique sur le lien de paiement si le widget ne charge pas. Testé : widget chargé + fenêtre ouverte au clic.
- Consigne de l'entrepreneur : livrer la page en HTML pour vérification ; c'est lui qui décide quand héberger.
- Lien communauté WhatsApp reçu et intégré au PDF (cliquable). Contact support provisoire : message privé à l'admin du groupe (en attente d'un numéro/e-mail dédié).
- Paiement 100 % dans la page : si le widget Chariow n'est pas chargé/bloqué, une fenêtre de secours affiche le même formulaire Chariow (iframe widget checkout) au lieu d'ouvrir la page Chariow. Testé : widget OK, secours OK, le visiteur reste sur la page.

## 2026-10-13 — Exemples motion : vidéo test HyperFrames
- HyperFrames 0.8.150 fonctionne dans l'environnement BOS (rendu local).
- Vidéo test « Menu du jour — Maquis Le Bon Goût » : 12 s, 1080×1920, 30 i/s, sans son → `Output/videos/menu-maquis/menu-maquis.mp4` (projet HyperFrames à côté). Contrôles HyperFrames OK (mise en page, contraste). En attente de validation du style avant les 5 autres.

## 2026-10-13 — Pub portfolio « Une nuit pour livrer le monde » (Noël, 3D isométrique)
- Demande : pub motion design isométrique sur le père Noël, pièce de portfolio, voix off Google TTS.
- Livré (sans voix) : `Output/videos/noel-isometrique/noel-isometrique.mp4` — 37 s, 1920×1080, 30 i/s, 6 scènes (île du pôle Nord, décollage 23:59→00:00, carte du monde isométrique Tokyo→Paris→Cotonou→New York, maison + zoom cheminée, salon, cadeau final + signature Vibe Motion). Script/storyboard : `script.md`.
- Bloqué : aucune clé Google dans l'environnement → voix off Google TTS impossible ici. Variable à ajouter : GEMINI_API_KEY (Gemini TTS) ou GOOGLE_API_KEY (Cloud TTS), visible dans une nouvelle session.
- Clé GEMINI_API_KEY ajoutée par l'entrepreneur dans les réglages de l'environnement (13/10). Invisible dans la session en cours : elle ne sera lue que par une nouvelle session.
- **À faire dès la prochaine session (« voix off Noël »)** : `python3 Output/videos/noel-isometrique/voix_off.py` → vérifier les durées (alerte si une phrase dépasse sa scène) → recaler les temps de l'animation si besoin → ajouter `<audio src="voix/voix-off.wav" data-start="0" data-duration="37">` dans `index.html` → `npx hyperframes@0.8.150 render --output noel-isometrique.mp4 --quality high` → envoyer la vidéo.
- Voix off générée avec Gemini TTS (voix « Sulafat », 6 phrases). Animations recalées sur la voix (mots « Tokyo », « Paris », « Une cheminée »… synchronisés) → durée 53,9 s.
- Livrés : `noel-isometrique-vertical.mp4` (1080×1920, avec voix) et `noel-isometrique-voix.mp4` (1920×1080, avec voix). Générateur : `gen.py`.
- Clé Gemini collée dans le chat par l'entrepreneur → enregistrée seulement dans `.env` (ignoré par git). Conseil donné : régénérer la clé. Quota gratuit : 3 requêtes/minute.
- Retour entrepreneur : version 54 s trop lente, voix trop lente → règle ajoutée dans CLAUDE.md (la voix s'adapte à la vidéo, rythme dynamique, bruitages par défaut).
- Version dynamique livrée : `noel-dynamique.mp4` (16:9) et `noel-dynamique-vertical.mp4` (9:16), 37 s, voix rapide calée segment par segment (villes une par une), ~45 bruitages synthétisés (souffles, clochettes, pops, clics d'horloge, boom, feu, chocs, scintillements), mixage -14 LUFS avec atténuation sous la voix. Scripts : `voix_dyn.py`, `voix3_gen.py`, `mix.py`, `gen2.py`.
- Quota Gemini gratuit : 10 voix/jour/modèle. 2.5-flash épuisé le 13/10 ; voix finale faite avec gemini-3.8-flash-tts (qui lit la consigne de style à voix haute → découpée, vérifiée par transcription).

### 2026-10-13 — Voix off Noël : prise unique
- Version 37 s (voix découpée) rejetée : le débit changeait d'une phrase à l'autre, tantôt trop rapide, tantôt lent.
- Nouvelle approche : tout le texte enregistré en une seule prise, avec deux moteurs à comparer.
  - ElevenLabs v4, voix « Paul K » (pub/bande-annonce) : 27,6 s, transcription propre.
  - Gemini 3.8 Flash TTS, voix Sulafat, sans consigne de style : 27,0 s.
- Fichiers dans Output/videos/noel-isometrique/voix-prise-unique/.
- Crédits ElevenLabs presque épuisés (102 restants, il en faut 376 par prise) : une seule prise générée sur les 4 prévues.
- En attente du choix de l'entrepreneur avant de recaler la vidéo.
- Choix : ElevenLabs (voix Paul K). Vidéo recalée sur cette prise : 33,3 s au lieu de 37, sans accélérer ni ralentir la voix, avec de courtes respirations aux changements de scène, couvertes par les bruitages. Rendu horizontal et vertical lancé (noel-11labs*.mp4).

### 2026-10-13 — Pub portfolio « STOPSCROLL »
- Brief motion design pro (storyboard d'abord, ressorts, son, boucle qualité) appliqué à un sujet choisi par BOS : STOPSCROLL, studio fictif de pubs motion pour e-commerçants.
- Objectif de la pub : « ta pub a 1 seconde pour arrêter le pouce ; une photo fixe se fait scroller, une pub qui bouge fait vendre ».
- Livré : Output/videos/stopscroll/out/final.mp4 (9:16, 60 i/s, 24 s, beat synthétisé + bruitages), plus affiche, planche, charte, storyboard et README. 4 passes de correction.
- Peut servir d'exemple n°1 sur la page de vente (l'exemple qui montre le « avant / après » vendable aux e-commerçants).
- Validé par l'entrepreneur. STOPSCROLL et la pub Noël (version ElevenLabs, verticale) ajoutées en tête de la section Exemples de la page de vente : 2 vraies vidéos, lecture muette quand elles sont visibles, bouton son. Versions web légères dans Output/site/media/ (1,1 Mo et 2,4 Mo). Paquet de mise en ligne mis à jour (pas encore hébergé : on attend le feu vert).
- Correction : l'entrepreneur veut visionner la page directement, pas de zip. Envoyé Output/site/apercu.html (un seul fichier, vidéos intégrées). Règle ajoutée dans CLAUDE.md.

### 2026-10-13 — Références « à reproduire » (11 vidéos Pinterest)
- Analyse : 7 sur 11 sont reproductibles en HTML. Les 3 photoréalistes et l'animation dessinée relèvent de la 3D ou de la vidéo IA. Recommandation acceptée : reprendre structure, rythme et effets, mais avec un contenu à nous (pas de copie à l'identique pour la vitrine).
- Vidéo n° 1 adaptée en « Tes revenus sont le reflet de tes habitudes » (version 2 du texte, choisie par l'entrepreneur). Voix ElevenLabs « Micha » (Nathan Roy demande le forfait Creator). ElevenLabs a été rechargé. Rendu : Output/videos/miroir-revenus/out/final.mp4, 24,6 s, 60 i/s.

### 2026-10-13 — Réf. n° 11 + kit « motion-kit »
- Vidéo n° 11 adaptée : pub du studio STOPSCROLL, avec Eden Food (restaurant) en client vedette. Texte version 2, voix ElevenLabs « Paul K » (prise 3). Output/videos/eden-studio/out/final.mp4, 32,5 s, 30 i/s.
- Demande de l'entrepreneur : aller plus vite sans perdre en qualité. Création du skill `.claude/skills/motion-kit` : briques d'animation, sous-titres automatiques, moteur de son générique, générateur de projet, méthode et garde-fous. Partageable avec les apprenants. Règle de vitesse ajoutée dans CLAUDE.md.
- ⚠ ElevenLabs a refusé 1 prise sur 4 : « activité inhabituelle, accès gratuit désactivé, passer à un abonnement payant ». Le compte est encore sur le palier gratuit, ou signalé. À régler avant les prochaines voix.
- Correction demandée : poubelle passée en blanc (elle était noire, peu visible) ; les étiquettes disparaissent dès qu'elles tombent dedans.

### 2026-10-13 — Vidéo SERVTHEM (restauration collective, à partir de leur affiche)
- Réalisée avec le kit : l'assiette sert de fenêtre, une cloche dorée révèle chacun des 4 engagements, les secteurs tournent en orbite, parallaxe en 3 bandes, slogan écrit à la main, contact. Voix « Micha » (prise 2). Photos Pexels (visages et plats africains). Logo recréé en vectoriel d'après l'affiche (à remplacer par le logo HD du client).
- Output/videos/servthem/out/final.mp4, 27 s, 30 i/s.
- Correction : uniquement des personnes afro dans les visuels (règle ajoutée). Bande parallaxe refaite avec 3 visages afro (chef, cheffe, cheffe qui dresse).
- Version « chic » SERVTHEM dans le style Eden Food (fond fluide vert et or, frappe au clavier, pastille dorée, assiette centrale avec 4 icônes, vague crème des secteurs, coupes sur visages afro, LE PAYS, LE GOÛT DU SERVICE). Output/videos/servthem-chic/out/final.mp4. Kit : MK.rise/exitUp masquent les textes avant et après (plus rien ne dépasse).

### 2026-10-13 · Portfolio : référence n°4 → « Eden Food, le récit » (`Output/videos/eden-recit`)
- Adaptation de la réf. 4 (récit de marque, gobelet produit, cartes photo en rotation 3D) pour Eden Food, Cotonou. 15,5 s, voix Micha (ElevenLabs, une prise), photos Pexels de personnes afro, nappe ambient + bruitages, -14 LUFS.
- Corrections avant rendu : titres qui débordaient (Eden Food, l'expérience, moments.), feuille qui masquait un titre. Rendu unique en 55 s.

### 2026-10-13 · Portfolio : référence n°9 → « Sikaflow » (`Output/videos/sikaflow`)
- Pub d'appli fintech fictive (gestion d'argent pour freelances et commerçants, Mobile Money, F CFA). 25,5 s, voix Paul K en une prise, musique pulse + bruitages, -14 LUFS.
- Corrections avant rendu : tableau de bord absent sur l'écran de fin, icônes et billets passant devant le texte, émojis sur « GRATUIT ».

### 2026-10-13 · Portfolio : référence n°6 → « Rempart Défense » (`Output/videos/rempart`)
- Pub d'un service de cybersécurité fictif pour PME (intro dorée → univers sarcelle néon, bouclier 3D, jauge, CTA démo). 25,8 s, voix Paul K, -14 LUFS.
- ElevenLabs : 3 prises sur 4 refusées (« Free Tier access disabled, unusual activity »). Une prise est passée. Risque de blocage total : passer sur un forfait payant (Starter) avant la prochaine vidéo.

### 2026-10-13 · Portfolio : référence n°5 → « Motion/Lab » (`Output/videos/motion-lab`)
- Pub d'une agence fictive de vidéos produit (ennui des démos → « Maintenant. » → écrans d'appli → client idéal → logo). 20,5 s, voix Paul K (4 prises passées, plus de blocage ElevenLabs), photos Pexels afro, -14,7 LUFS.
- Corrections avant rendu : « S » rogné par le masque, photo sur le titre, « Maintenant. » trop large.

### 2026-10-13 · Site : section Exemples avec les 11 vidéos
- Ajout de toutes les vidéos produites (SERVTHEM chic et v1 marquées « VRAI CLIENT » : SERVTHEM appartient à une amie de l'entrepreneur, accord pour l'utiliser sur le site), Sikaflow, Rempart, Eden récit, Motion/Lab, STOPSCROLL, Noël, Eden Studio, Miroir, Menu maquis. Médias 720p dans `Output/site/media/`, aperçu autonome `Output/site/apercu.html` (8,8 Mo).
- Référence n°8 (pub Kenetik d'un autre studio) envoyée pour le site : non ajoutée, car ce n'est pas notre création. Proposé d'en faire notre propre version.
- Site : les maquettes CSS (Chez Maman Rose, -30 %, menu, inauguration, statut, chiffres) remplacées partout par les vraies vidéos : lecteur du haut qui enchaîne 5 vidéos (son au toucher), démonstration = cas SERVTHEM (vraie vidéo livrée), 3 téléphones « Pourquoi 9 900 F » = Sikaflow, Eden récit, Rempart. Section « Les 6 formats » supprimée à la demande de l'entrepreneur.
- Site, démonstration : le message à Claude devient un prompt détaillé (rôle, format, client, objectif, cible, direction artistique, structure en 5 temps), affiché sur 5 lignes puis flouté avec « Voir plus » non cliquable. But : montrer que le résultat vient d'une méthode, pas d'une phrase banale.
- Site, « Pourquoi 9 900 F » : texte réécrit (nouvelle opportunité 2026, avance des premiers, but = aider le maximum de personnes à changer leur situation, hausse « la semaine prochaine » au lieu de « lundi »). Formulation « crée des millionnaires » non reprise : promesse de gains invérifiable, proposée sans à l'entrepreneur.
- Prix de lancement passé de 9 900 F à 2 900 F à la demande de l'entrepreneur (site mis à jour partout). BOS a signalé le risque (marge, perception de valeur) ; le prix Chariow doit être changé par l'entrepreneur.
- Prix : 2 900 F pour les 50 premiers élèves, ensuite 10 000 F (décision de l'entrepreneur après discussion). Site mis à jour. À faire par l'entrepreneur : prix Chariow, et passer à 10 000 F après la 50e vente.
- Site, programme : descriptions des 6 modules réécrites (bénéfice sans dévoiler la méthode), validées par l'entrepreneur.
- Site : « 6 formats » remplacé par « Les formats qui se vendent » (programme, inclus) ; chiffre clé « 6 formats » remplacé par « 11 vidéos d'exemple créées avec l'IA ».
- Site : section « Est-ce que c'est pour toi ? » ajoutée après le programme (5 critères oui / 5 critères non, dont ordinateur obligatoire et abonnement Claude ~12 000 F/mois). À l'essai : l'entrepreneur décide de la garder ou non.
- Correction de l'entrepreneur : la formation se fait depuis un téléphone (Claude + GitHub). Site corrigé (section pour qui + FAQ), Business.md et règle CLAUDE.md ajoutés.
- Ligne « abonnement Claude » retirée de la section « pour qui » à la demande de l'entrepreneur (mention conservée dans la FAQ « Qu'est-ce qu'il me faut ? », en attente de sa décision).
- Site : retrait de « connexion internet régulière » (pour qui), de « L'argent facile n'existe pas » (manifeste), de la FAQ « Je suis sûr de gagner de l'argent ? » et de la mention de l'abonnement Claude (FAQ : « un téléphone ou un ordinateur, une connexion internet et environ 2 h par jour »). Temps aligné sur 2 h/jour partout. FAQ en accordéon (une seule réponse ouverte). Décisions de l'entrepreneur ; BOS avait signalé le risque de cacher le coût de l'abonnement.
- Site : « PRIX DE LANCEMENT · RÉSERVÉ AUX 50 PREMIERS ÉLÈVES » à la place de la date ; compte à rebours en sessions de 4 jours qui s'enchaînent (même heure pour tous les visiteurs, fin à minuit heure du Bénin, première fin le 18/10 00:00), placé dans le bloc prix, le bloc final et la barre collante mobile. Choix de l'entrepreneur : relance automatique à la fin de chaque session.
- Site, bloc final : prix 2 900 F centré en grand, « Valeur 80 000 F » (montant barré) au-dessus.
- Site : valeur affichée passée de 80 000 F à 25 000 F (bloc prix + bloc final), montants des éléments de la liste réajustés pour totaliser 25 000 F.
- Hébergement : passage sur Vercel (pas encore de projet). Création d'un dépôt dédié refusée depuis la session → Vercel importera le dépôt bos avec Root Directory = Output/site. Ajout de vercel.json (cache des vidéos, redéploiement seulement si le site change) et .vercelignore (apercu.html, v1-rejetee.html, directions/ non publiés).
- Domaine vibemotionafrica.com acheté chez Hostinger par l'entrepreneur. Connecteur Hostinger branché : DNS mis à jour par BOS (A @ → 76.76.21.21, CNAME www → cname.vercel-dns.com), anciens enregistrements de parking remplacés (snapshot Hostinger 188081122 pour revenir en arrière). Reste à faire par l'entrepreneur : créer le projet Vercel (dépôt bos, Root Directory Output/site) et y ajouter le domaine.
- Site : 4 pages légales créées (mentions légales, conditions de vente, remboursement, confidentialité) via Output/site/_src/build_legal.py, reliées au pied de page. En attente des infos de l'entrepreneur (éditeur, statut, IFU/RCCM, adresse, e-mail, WhatsApp) : elles s'affichent surlignées en jaune tant qu'elles manquent.
- Site en ligne : https://www.vibemotionafrica.com (projet Vercel vibemotionafrica, adresse de secours vibemotionafrica.vercel.app). DNS Hostinger : A @ → 216.198.79.1 (nouvelle IP recommandée par Vercel), CNAME www → cname.vercel-dns.com ; vibemotionafrica.com redirige vers www. HTTPS vérifié. Plugin Vercel officiel ajouté au projet (actif à la prochaine session, connexion Vercel requise).
- DNS : CNAME www → 979eb6291df8c4ac.vercel-dns-017.com (valeur recommandée par Vercel pour le projet).
- Pages légales complétées : éditeur « Vibe Motion », Cotonou, contact risenofm@gmail.com (pas de WhatsApp ni d'IFU, choix de l'entrepreneur). Bouton Contact du site → e-mail.
- Site : lecteur du haut commence par Sikaflow puis Eden récit. Galerie et téléphones : versions légères 540p (-40 % de poids) + préchargement ~1 écran avant d'arriver sur la vidéo, lecture dès 20 % visible.
- Prix Chariow confirmé à 2 900 F par l'entrepreneur. Site prêt pour le lancement. Prochaine action : statut WhatsApp + message privé à 10 contacts.
- Incohérence repérée : le guide PDF livré dit « il faut un ordinateur » (Node, FFmpeg, appli Claude bureau) alors que le site promet « tout depuis ton téléphone ». À corriger avant les premières ventes.
- Site, « Ce qui est inclus » : ligne « Installer et payer Claude depuis le Bénin » remplacée par « Les outils et skills Vibe Motion, prêts à l'emploi ».
- Guide PDF mis à jour (36 p.) : parcours A « 100 % téléphone » (appli Claude → Code + dépôt GitHub vibe-motion-atelier, vidéo récupérée sur GitHub) et parcours B ordinateur ; contact risenofm@gmail.com (garantie + fin du guide) ; lexique GitHub/kit. Kit téléchargeable Output/formation/Vibe-Motion-Kit.zip (143 Ko) : skill motion-kit, CLAUDE.md pour l'atelier élève, LISEZMOI.md, 3 exemples (Sikaflow, Rempart, Eden). À faire par l'entrepreneur : remplacer le PDF et ajouter le zip dans Chariow.
- Chariow : description, titre et prix (2 900 F) mis à jour ; guide + kit en ligne. Message WhatsApp de lancement fourni (10 premiers contacts + statut).
- Pubs Meta Vibe Motion : production arrêtée à la demande de l'entrepreneur, validation des textes d'abord (3 angles proposés). Règle ajoutée dans CLAUDE.md. Projet amorcé : Output/videos/pub-flyer.
- 2026-10-13 — Pub Meta n°1 « Du flyer à la pub vidéo » produite (texte validé par l'entrepreneur) : Output/videos/pub-flyer/out/final.mp4, 24 s, 9:16, 30 i/s, -14 LUFS, voix Paul K (ElevenLabs, prise 1 réutilisée, pas de nouvelle génération). Flyer SERVTHEM « ignoré » → vraie pub SERVTHEM en motion → conversation Claude sur téléphone → boutiques/restos/entreprises → Vibe Motion « Crée-les. Vends-les. » → 2 900 F, 50 premiers, vibemotionafrica.com. Sous-titres incrustés dans la zone sûre Reels, aucune promesse de gains. En attente : retour de l'entrepreneur + validation des textes des pubs 2 et 3.
- 2026-10-13 — Pub 1, deux variantes demandées par l'entrepreneur pour comparer : (A) Output/videos/pub-flyer-plein, même pub en pleine image sans contrainte de zone sûre ; (B) Output/videos/pub-flyer-recit, même texte et même voix dans le gabarit « récit » d'Eden Food (fond crème, titres Playfair italique, ruban, cartes 3D) aux couleurs Vibe Motion, sans sous-titres séparés (la typo porte tout le texte). En attente de son choix.
- 2026-10-13 — Choix de l'entrepreneur : on teste les deux variantes de la pub 1 (A pleine image, B récit) ; préférence pour les versions sans contrainte de zones sûres (règle ajoutée dans CLAUDE.md). Passage au texte de la pub 2.
- 2026-10-13 — Pub 2 « Une phrase, une vidéo » produite en deux styles (texte validé, fin choisie par l'entrepreneur : « Clique sur le lien pour profiter de l'opportunité ») : Output/videos/pub-phrase (pleine image, 25 s) et Output/videos/pub-phrase-recit (style récit). Voix Paul K, prise la plus nerveuse sur 4. À tester sur Meta avec les 2 versions de la pub 1. Reste : texte de la pub 3 (retirer le compteur « créateurs disponibles », chiffre inventé).
- 2026-10-13 — Pub 3 « L'opportunité » produite en deux styles (texte validé : « La formation Vibe Motion te montre exactement comment les faire, étape par étape… comment monter ton portfolio, et comment trouver tes premiers clients » ; compteur inventé retiré) : Output/videos/pub-opportunite (pleine image, 27 s) et Output/videos/pub-opportunite-recit. Les 6 créas Meta sont prêtes (3 angles × 2 styles). Prochaine étape : lancer la campagne de test.
- 2026-10-13 — Pub 4 « Fais-la avant qu'il la demande » (angle méthode : faire la vidéo d'un commerce et la lui montrer, module 4 du guide). Texte validé avec mention « premier client payant » sans montant (règles Meta + preuve des contrats à 500 000 F toujours non reçue). Demande de l'entrepreneur : un motion « expert » hors de nos gabarits → plan-séquence à caméra unique (rue de nuit → téléphone → conversation Claude → vidéo → WhatsApp → notification « Paiement reçu » → méthode en 3 étapes → prix à rouleaux + 50 places), sous-titres mot à mot, grain pellicule. Output/videos/pub-methode (26,5 s). Idée en attente : pub témoignage chiffrée si la preuve des contrats arrive.
- 2026-10-13 — Pixel Meta « Motion Vibe » (2092809134709164) installé sur tout le site (code officiel dans <head> + ViewContent, InitiateCheckout, Purchase) ; réception confirmée côté Meta (last_fired). Compte pub « Vibe Motion » (4580562968938498, portefeuille Produit Digitaux, paiement OK) ; Page Fengo renommée « Vibe Motion » avec profil + couverture faits par BOS. 7 vidéos importées dans le compte (IDs dans Output/meta/campagne-test.md). En attente : budget de test + validation des textes de pub.
- 2026-10-13 — Campagne de test montée en brouillon : 8 $/jour en budget quotidien, diffusion continue, optimisation InitiateCheckout, Bénin + CI 18-35, 7 pubs texte A (validé). Erreur de miniature corrigée (pubs recréées). Format multi-textes indisponible sur le compte → textes B et C rédigés, à tester en vague 2 sur les 2 meilleures vidéos. En attente : feu vert pour publier.
- 2026-10-14 — Campagne publiée par l'entrepreneur depuis le Gestionnaire (avec textes A/B/C en multi-textes). Après ~1 h : 2,23 $ dépensés, 84 clics, 52 vues de page, 15 « Accéder » (~0,15 $ chacun), meilleure pub Pub2 Phrase pleine image. Achat test 1 non remonté (paiement Mobile Money qui quitte la page). Pixel ajouté dans Chariow + API Conversions : événements serveur reçus depuis 01 h 45 ; 1 Purchase reçu entre 01 h et 02 h (probablement l'achat test 2, à confirmer). Pixel navigateur toujours absent des pages Chariow.
- 2026-10-14 (midi) — Diagnostic : 98 % du budget du Test 1 parti sur l'Audience Network (4,80 $ sur 4,89 $ ; 38 « Accéder » mais 1 seul formulaire Chariow, 0 vente réelle — les 2 commandes « Completed » sont les tests à 0 F). L'entrepreneur a dupliqué la campagne : Test 1 en pause (52642750335687) ; nouvelle campagne 52642875627487 (8 $/jour, ensemble 52642875629087) en Facebook + Instagram + WhatsApp, sans Audience Network, 7 pubs actives, faute du texte A corrigée, optimisation passée sur Purchase. À surveiller : que les vrais achats remontent bien dans Meta (côté serveur Chariow non encore prouvé sur un achat).
- 2026-10-14 — Chariow connecté (lecture seule). Panier abandonné = vrai prospect : Aboubacar, Côte d'Ivoire, Android (navigateur intégré), paiement Mobile Money annulé à 01 h 41. Anciens workflows KING SEDUCTION inactifs mais appliqués à tout le catalogue (à supprimer). Prix d'origine du produit dans Chariow = 25 000 F alors que pubs/site annoncent 10 000 F (incohérence à trancher). Rédigé 2 workflows (paiement non finalisé ×3 emails, bienvenue ×3 emails) : Output/chariow/automatisations-vibe-motion.md.
- 2026-10-14 (soir) — Simulation du parcours (Android, navigateur Facebook, 4G) : fenêtre de paiement Chariow ≈ 1 Mo / 71 fichiers chargés seulement au clic (2-3 s+). Correction mise en ligne : formulaire préchargé en arrière-plan (défilement ou 4 s), préconnexion aux serveurs Chariow, indicateur de chargement. Test en ligne : formulaire prêt en 0,26 s après lecture (au lieu de 2-3 s), 2,2 s si clic immédiat ; pixel « Accéder » OK. Reste : test d'achat réel de l'entrepreneur (FREE100).
- 2026-10-22 — Vidéo motion « Dimanche entre amis » (post question/engagement, texte fourni par l'entrepreneur, allongé un peu) produite en 2 styles : Output/videos/dimanche-plein (motion sombre pleine image, sous-titres, options 01/02/03 → fusion « une seule expérience » → faux fil de commentaires) et Output/videos/dimanche-recit (gabarit récit crème/terracotta, Playfair, ruban, cartes 3D). 24 s, voix ElevenLabs « Mylène » (féminine, chaleureuse, prise la plus nerveuse sur 2), photos Pexels uniquement de personnes noires. Aucun nom de lieu/marque/date : à compléter si c'est un événement réel.
- 2026-10-22 — Retour de l'entrepreneur sur les 2 vidéos « Dimanche » : « pas mal ». Demandes : photos Pinterest (plus esthétiques), sortir des gabarits existants, mélange de personnes accepté (majorité afro, jamais que des blancs). 3 règles ajoutées dans CLAUDE.md. 3e version produite dans un style neuf « magazine / appareil photo » : Output/videos/dimanche-editorial (photos dans les lettres, rafale photo, stores, accordéon, viseur REC, déclic polaroïd, 9 polaroïds qui se retournent pour former une seule photo, questionnaire à cocher). Photos Pinterest : droits non vérifiés (sources dans img/SOURCES.md).
- 2026-12-14 — Kinoki (Peryal Gambie) : créas épuisées → recherche de nouvelles vidéos. 135 candidates récupérées (85 Pinterest, 50 TikTok), transcrites et comparées aux 100 vidéos déjà utilisées sur le compte Peryal Gambie (aucun doublon). Sélection : 94 (31 A quasi prêtes, 63 B à retoucher : marque concurrente à masquer ou voix PT/ES à refaire), dont 11 avec une créatrice noire et 1 en français. Galerie : Output/kinoki-creas-2026-12-14/index.html, vidéos compressées dans videos/. Non accessibles : visuels de la Ad Library Meta (bloqués sans connexion), compte TikTok Peryal (non connecté), téléchargement YouTube (8 liens de référence gardés). Risques notés : droits d'auteur (remixer + revoicer plutôt que republier tel quel), promesses santé (pubs Kinoki déjà refusées), peu de visages africains. Meilleures créas actuelles : Crea 3 (0,84 $/résultat), Crea 2 (0,92 $), Crea 7 (1,04–1,28 $), campagne « Patch Kinoki CBO - GB ».
- 2026-12-27 — Kinoki : top 8 des nouvelles créas choisi à la demande de l'entrepreneur. Groupe A (à tester d'abord) : A01 (femme noire « mon mari disait que c'était une arnaque »), A19 (424 k vues, rituel du soir + 3D), A14 (18 k vues, retrait sans voix), A04 (boîtes Kinoki, pieds fatigués). Groupe B : B08 (vendeuse afro + boîtes Kinoki, voix créole à refaire), A24 (« je n'arrive pas à croire que ça sort de mon corps »), A11 (pieds qui brûlent la nuit, sommeil), B07 (créatrice noire, marque Sole Serenity à masquer). Zip : Output/kinoki-creas-2026-12-14/zip/Kinoki-TOP8.zip (non versionné).
- 2026-12-27 — Kinoki : les 8 créas du top 8 remontées en pubs anglaises finies (Output/kinoki-montages-2026-12-27/Kinoki-GA1…GB4.mp4, 19 à 33 s). Chaque pub a :
  - une nouvelle voix off et un script calqué sur les pubs gagnantes du compte (fatigue au réveil, pieds lourds après une journée debout, révélation du patch noirci, livraison gratuite, paiement à la livraison) ;
  - une accroche en haut, des sous-titres karaoké et une carte de fin (packshot Kinoki, Free delivery / Pay on delivery, Order now) ;
  - une musique différente par pub (Mixkit, aucune afro) et des bruitages ;
  - les textes à l'écran effacés (FR, ES, marques Verdora / Sole Serenity / NeuroEase), les plans des paquets concurrents coupés et des plans du paquet Kinoki ajoutés.

  Voix : ElevenLabs à court de crédits après 3 voix (GA1, GA2, GA3). Les 5 autres (GA4, GB1, GB2, GB3, GB4) sont faites avec une voix de synthèse gratuite (Kokoro), moins expressive, à refaire sur ElevenLabs quand les crédits reviennent.
- 2026-12-27 — Kinoki : nouvelle campagne Meta « Kinoki CBO - Banjul 50km - 8 montages 27-12 » (id 120250534791200208), publiée et active.
  - Réglages : achats sur le site, 10 $/jour au niveau de la campagne.
  - Ciblage : rayon de 50 km autour de Banjul, Sénégal exclu, Advantage+ audience et placements automatiques.
  - Groupe A : GA1 à GA4. Groupe B : GB1 à GB4.
  - Chaque pub a un texte calé sur son accroche (même structure que la Crea 3 gagnante), le bouton Order now, les mêmes UTM et le même lien boutique.
  - Pubs en examen chez Meta au lancement. À juger après 3-4 jours.
- 2026-12-27 — Ancienne campagne « Patch Kinoki CBO - GB - Relance » mise en pause à la demande de l'entrepreneur (rien de supprimé, réactivable). Seule la campagne Banjul 50 km tourne : 10 $/jour.
- 2026-12-27 — Crea 3 « vitalité homme » (la gagnante, ~0,77 $/achat) ajoutée au groupe A de la campagne Banjul 50 km, avec sa vidéo et ses textes d'origine. Elle sert de base de comparaison pour les 8 nouvelles vidéos.
- 2026-12-27 — Kinoki : les 5 voix de synthèse (GA4, GB1, GB2, GB3, GB4) refaites sur ElevenLabs après recharge des crédits, en une prise continue par pub (voix Mgbeke, Chelsea, Emily E., Tobi, Osayuwamen).
  - Montages recalés sur les nouvelles voix, plus lentes : les pubs passent à 26-33 s.
  - GB3 : un plan de 0,5 s montrait un paquet concurrent (Sole Serenity / NeuroEase). Il est coupé.
  - Campagne Banjul 50 km : les 5 versions v2 sont publiées (en examen Meta) et les 5 anciennes sont en pause, rien de supprimé. Budget inchangé : 10 $/jour.
