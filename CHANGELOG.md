# Historique des versions — HFImage F4GOP

## Version 3.05 — choisir les reports affichés dans Rx Ok (G4OAX)

Demande de Bill G4OAX : les reports sur ses émissions étaient remplacés par ceux d'une autre image avant qu'il ait le temps de les lire.
- Un clic sur le titre **Rx Ok ▾** ouvre un menu pour choisir ce que montre la liste (aussi au clic droit : **Afficher dans Rx Ok**).
- **Mes émissions seulement** : les reports sur votre dernière émission restent affichés, même si vous recevez d'autres images. Ce choix est gardé au prochain lancement.
- **Mon émission de 10:42 (3)** : revoir les reports d'une de vos 10 dernières émissions, avec le nombre de stations. La liste y reste jusqu'à ce que vous choisissiez autre chose.
- **Dernière image, émise ou reçue** : comme avant. C'est le réglage de départ.
- Le titre dit ce qu'on regarde : « Rx Ok », « Mes Rx Ok », ou l'heure de l'émission choisie.
- Une émission hybride n'efface plus les reports de l'image précédente.

## Version 3.04 — bouton pour afficher le mot de passe FTP (F4EEH)

Demande de Gérard F4EEH : revoir le mot de passe de son serveur qsl.net, oublié.
- Un bouton **Afficher** est placé à côté du mot de passe FTP, dans Réglages → Mode hybride et dans Site web / Digi-Sites. Un second clic (**Masquer**) le cache.
- Le mot de passe se cache tout seul quand on ferme la fenêtre.

## Version 3.03 — mise à jour bloquée par l'antivirus : l'ancienne version reste en place (F6DHA)

Signalé par Denis F6DHA (Windows 11, Bitdefender) : pendant la mise à jour, « WinError 225 », puis plus de programme dans le dossier.
- HFImage **essaie la nouvelle version avant de remplacer l'ancienne**. Si l'antivirus la bloque, ou si elle ne démarre pas, rien n'est remplacé et un message clair le dit.
- Si le blocage n'arrive qu'au dernier moment, l'ancienne version est **remise en place** toute seule.
- L'ancien programme (« .exe.old ») est gardé 10 minutes après la mise à jour, au lieu d'être effacé aussitôt.
- La mise à jour prend quelques secondes de plus, à cause de cet essai.
- Le bandeau annonce le bon numéro : « 3.03 », et non plus « 3.3 ».
- Fichier Windows : le nom du programme, l'auteur et la version sont écrits dans Propriétés → Détails.
- Cette protection sert pour les mises à jour **faites à partir de la 3.03**. Le passage d'une version plus ancienne à la 3.03 se fait encore à l'ancienne manière.

## Version 3.02 — EasyPal : image plus nette pour la même durée (F4GOP)

Demande de F4GOP : une image plus nette en mode normal, sans allonger l'émission.
- En EasyPal, le JPEG 2000 (formats « avif » et « webp ») codait le rouge, le vert et le bleu séparément. HFImage les regroupe maintenant, comme EasyPal : l'image est **nettement meilleure à durée égale**. Il fallait environ deux fois plus d'octets avant pour la même netteté (mesuré sur 3 images).
- Rien à régler, et rien à changer chez le correspondant : les images d'EasyPal reçues sur l'air utilisent déjà ce codage.
- Pour gagner encore en netteté quand la liaison est bonne : **Erreur : Normale (LO)**, puis **Mode EasyPal : A**. Le signal résiste alors moins au bruit et au fading.

## Version 3.01 — onglet TX : l'image se met à jour dès qu'on change un réglage (F4GOP)

Signalé par F4GOP : en EasyPal normal, après un changement de réglage pour avoir une image plus nette, il fallait cliquer sur l'écran pour voir le résultat.
- **Durée max (s)** : un clic sur les flèches (ou la molette) recalcule l'image tout de suite. Avant, HFImage attendait un clic ailleurs dans la fenêtre.
- **Durée max** ou **Largeur** tapée au clavier : l'image se recalcule dès qu'on arrête de taper, sans Entrée ni clic.
- C'est vrai dans tous les modes, EasyPal et DATAC.

## Version 3.00 — site web : la bande de chaque image dans list.txt (PD2F)

Demande de Sjoerd PD2F (SlowscanTV.com) : la bande manquait dans list.txt, et elle doit rester celle de la réception si on change de fréquence ensuite.
- HFImage **enregistre la fréquence avec chaque image** reçue ou émise, dans la galerie. La bande est écrite à la fin de la ligne : « DG2BRT  2026-12-26 16:50 UTC  EasyPal-HYB  40 m », dans list.txt et sous l'image.
- **Envoyer la page maintenant** enlevait la bande de toutes les images : elle est maintenant gardée.
- **Envoyer sur le site web (FTP)**, au clic droit sur une image, met l'heure et la bande de la réception, et non celles du moment de l'envoi.
- Images hybrides : la bande est celle de l'annonce radio, même si on change de fréquence pendant le téléchargement. Image décodée depuis un fichier WAV : pas de bande, car HFImage ne la connaît pas.
- Bandes reconnues en plus : **2 m**, **70 cm**, et en entier le 80 m (jusqu'à 4,000 MHz), le 40 m (jusqu'à 7,300 MHz) et le 6 m (jusqu'à 54 MHz). Avant, rien ne s'écrivait sur ces fréquences.
- **Sans CAT** : choisissez la fréquence écoutée dans le menu **Fréquence ▾** à chaque démarrage de HFImage et à chaque changement de bande. Sans cela, HFImage ne connaît pas la bande et ne l'écrit pas.
- Images reçues avant la 3.00 : leur fréquence n'avait pas été notée. La bande déjà affichée sur le site est gardée ; sinon elle reste vide.

## Version 2.99 — copier le nom du fichier et le coller sur l'image TX (VK6ATI)

Demande de Tony VK6ATI : ses images ont un nom qui décrit leur contenu (« Australian Forest Dragon.jpg ») ; il voulait le copier et le coller sur l'image TX.
- Sous l'image TX, la ligne « nom du fichier — format — dimensions — taille » **se sélectionne à la souris**, en entier ou en partie. **Ctrl+C** la copie, puis **Ctrl+V** pose le texte sur l'image.
- Plus rapide : **clic droit** sur cette ligne, ou sur l'image TX → **Mettre le nom du fichier sur l'image**. Le nom est posé sans « .jpg ».
- Le texte posé est une bulle comme les autres : glisser pour le déplacer, molette pour la taille, double-clic pour le modifier, clic droit pour le style et les couleurs, Suppr pour l'enlever. Il reprend le dernier style choisi.
- **Ctrl+V** dans l'onglet TX colle aussi un texte copié dans un autre programme (navigateur, Bloc-notes…). Une image copiée s'ouvre comme avant.

## Version 2.98 — Icom IC-7110 dans la liste des postes (M0KLL)

Demande de Keith M0KLL : il vient de recevoir un **Icom IC-7110** (adresse CI-V **BAh**).
- L'IC-7110 apparaît maintenant dans la liste des postes (Icom → IC-7110), avec l'adresse CI-V **BA** proposée par défaut.
- Hamlib ne connaît pas encore ce poste (même dans sa version de développement). HFImage le pilote donc comme son prédécesseur, l'**IC-7100**, à l'adresse CI-V BAh. Le journal le dit à la connexion.
- Si le poste ne répond pas, vérifiez dans le poste : Set → Connectors → CI-V → adresse **BAh**, et « CI-V USB Port » sur « Unlink from [REMOTE] ».

## Version 2.97 — DATA auto en FM : la commande Icom part toujours (F4GOP)

Signalé par Denis F4GOP : en 2.96, le journal disait encore « IC-9700 passé en FM-D par Hamlib » et le poste restait en FM.
- Cause : Hamlib garde le mode en mémoire pendant 1 seconde, pas 0,5. La relecture de la 2.96, faite après 0,7 s, lisait donc encore cette mémoire (« FM-D ») au lieu du poste, et la commande Icom directe ne partait pas.
- Maintenant, pour un Icom piloté par Hamlib et réglé en FM, la commande Icom « mode DATA » part **à chaque fois**. HFImage relit ensuite le mode en coupant la mémoire de Hamlib pendant la lecture, pour lire le vrai mode du poste.
- Le journal dit « passé en FM-D par commande Icom directe (CI-V A2h, FIL1) », ou « FM-D demandé…, mais le poste se relit en FM » si le poste refuse.

## Version 2.96 — DATA auto en FM : l'IC-9700 passe vraiment en FM-D (F4GOP)

Signalé par Denis F4GOP : en FM sur 144,500 MHz avec **DATA auto**, le journal disait « IC-9700 passé en FM-D par Hamlib », mais le poste restait en FM.
- Cause : avec un IC-9700, Hamlib 4.7.2 envoie au poste le mode FM **sans** le drapeau DATA, puis relit « FM-D » dans sa mémoire au lieu de le demander au poste.
- Maintenant, pour un Icom piloté par Hamlib et réglé en FM, HFImage relit le vrai mode du poste ; s'il n'est pas en FM-D, il envoie lui-même la commande Icom « mode DATA » (en gardant le filtre FM du poste) et vérifie de nouveau. Le journal dit « passé en FM-D par commande Icom directe (CI-V A2h) », ou que le poste a refusé.
- À la fin de l'émission, le mode DATA est coupé de la même façon et le poste revient en FM.
- L'émission démarre environ 2 secondes plus tard en FM, le temps de cette vérification. Rien ne change en LSB / USB.

## Version 2.95 — DATA auto aussi en FM, pour la SSTV numérique sur 144 MHz (M0GRY)

Demande de Gary M0GRY : il trafique en FM sur 144 MHz et devait passer le poste en FM-DATA à la main.
- Le bouton **DATA auto** ne savait faire que LSB → LSB-DATA et USB → USB-DATA ; un poste en FM restait en FM (« mode laissé tel quel »).
- Maintenant, si le poste est en **FM**, HFImage le passe en **FM-DATA** juste avant d'émettre, puis le remet en **FM** à la fin. Ça marche avec Kenwood en direct, Hamlib (la plupart des Icom et Yaesu : IC-9700, IC-705, FT-991A…) et FLRig.
- OmniRig et TCI n'ont pas de mode FM-DATA : HFImage le dit dans le journal et laisse le poste en FM.

## Version 2.94 — retoucher une image sans quitter la fenêtre de sélection (G4OAX)

Demande de Bill G4OAX : choisir une partie de l'image RX ou TX, la copier, la coller, l'effacer… sans quitter la fenêtre, puis renvoyer l'image finie vers l'onglet TX ou RX.
- Nouveaux boutons dans la fenêtre « Sélectionner une partie de l'image » : **Couper** (Ctrl+X), **Coller** (Ctrl+V), **Recadrer** (l'image devient la partie choisie), en plus de Copier, Supprimer et Défaire.
- **Coller** pose l'image copiée par-dessus, au coin de la sélection (sinon au centre). Elle se déplace à la souris et se redimensionne par ses poignées (proportions gardées). **Entrée**, le bouton **Poser l'image collée** ou un clic à côté la fixe ; Échap l'annule. On peut coller un morceau copié dans la même fenêtre, dans une autre fenêtre de sélection (ex. de l'image RX vers l'image TX), ou depuis un autre programme.
- **Défaire** (Ctrl+Z) revient en arrière pas à pas : collage, coupe, suppression, recadrage.
- Nouveau bouton **Afficher dans l'onglet RX** : l'image retouchée s'affiche dans l'onglet RX (enregistrée en PNG dans le dossier « sélections »), à côté de **Émettre (onglet TX)** qui existait déjà.

## Version 2.93 — site web : « 'utf-8' codec can't decode byte 0xe9 » (F5PEY)

Signalé par Dominique F5PEY : les images ne montaient plus sur le site, « Site web : envoi impossible ('utf-8' codec can't decode byte 0xe9 in position 651: invalid continuation byte) ». Depuis la 2.85, HFImage lit la liste du dossier du site avant de décaler les images (image1 → image2 …). Un fichier au nom accentué (ex. « été ») déposé par un autre programme, comme EasyPal, est écrit en Latin-1 par le serveur, et la lecture en UTF-8 échouait sur le « é » : l'envoi s'arrêtait là.
- La liste du dossier est maintenant lue en Latin-1, qui accepte tous les caractères : les fichiers accentués ne bloquent plus rien et ne sont pas touchés.
- Même correction pour le ménage des anciennes images du mode hybride.

## Version 2.92 — supprimer la partie choisie d'une image (G4OAX)

Demande de Bill G4OAX : dans la fenêtre « Sélectionner une partie de l'image », un 4e bouton **Supprimer la sélection** (ou la touche Suppr) à côté de Copier, Enregistrer et Émettre.
- La partie choisie est effacée : en blanc, ou en transparent si l'image a une transparence. L'image d'origine (fichier, galerie, onglet TX) n'est pas touchée.
- **Défaire** (ou Ctrl+Z) remet la partie effacée ; on peut supprimer plusieurs parties à la suite.
- Après une suppression, sans nouvelle sélection, **Copier**, **Enregistrer** et **Émettre** portent sur toute l'image modifiée (la ligne sous l'image le rappelle). Avec une nouvelle sélection, ils portent sur elle comme avant.

## Version 2.91 — site web : « 503 RNFR required first » sur qsl.net (F4GOP)

Les images ne montaient plus sur le site (qsl.net) : « Site web : envoi impossible (503 RNFR required first.) ». Pendant le décalage des images (image1 → image2 …), une commande sans réponse à temps (serveur lent) était ignorée, mais sa réponse arrivait ensuite et décalait toutes les suivantes : le serveur recevait un renommage incomplet et l'envoi de l'image échouait.
- Un refus normal du serveur (image absente à un rang) est toujours ignoré ; toute autre erreur pendant le décalage ferme la connexion et en ouvre une neuve avant d'envoyer l'image (noté dans le journal).
- Délai de réponse du site web porté à 60 s (20 s avant), comme pour le mode hybride.

## Version 2.90 — connexion FTP ouverte plus tôt, durées détaillées (F4GOP)

Journal 2.89 de F4GOP : « connexion au serveur 12.0 s » : la connexion ouverte d'avance n'était lancée qu'à la préparation de l'image, et sur qsl.net l'ouverture seule prend 9 à 12 s (le serveur n'a pas d'IPv6 : ce n'est pas un problème d'adresse). Si on clique sur Émission juste après avoir choisi l'image, le dépôt attendait la fin de cette ouverture.
- La connexion s'ouvre maintenant **dès le démarrage** du programme quand le mode hybride est coché, quand on le coche, et à chaque image préparée. Elle reste ouverte **30 minutes** (10 avant) sans dépôt.
- Le journal dit si la connexion d'avance a servi (« connexion ouverte d'avance (attente 0.0 s) ») et, sinon, détaille le temps d'ouverture : accueil du serveur, identification, dossier. Il note aussi l'ouverture d'avance elle-même et, une seule fois, son échec.
- Rappel 2.89 : la vérification par le lien public se fait encore avant l'émission la première fois (après mise à jour ou changement de réglages) ; les fois suivantes, elle se fait pendant l'annonce.

## Version 2.89 — dépôt hybride presque immédiat (F4GOP)

Journal de F4GOP sur qsl.net : image de 137 ko déposée en 1 s, mais 9,3 s pour ouvrir la session FTP et 15 s pour la vérification par le lien public, soit 25 s d'attente avant l'annonce.
- **Connexion FTP ouverte d'avance** : dès que l'image hybride est prête, la connexion au serveur (identification et dossier) s'ouvre en tâche de fond. Elle reste ouverte 10 minutes après un dépôt (NOOP toutes les 30 s) : les images suivantes partent tout de suite. Si elle a été coupée entre-temps, une nouvelle connexion est ouverte comme avant.
- **Vérification par le lien public pendant l'annonce** : la première fois (ou après un changement de serveur, de dossier ou de lien), l'image est toujours vérifiée avant d'émettre. Ensuite, la vérification se fait pendant l'annonce radio ; en cas d'échec, le journal l'indique et la vérification redevient préalable pour l'émission suivante.

## Version 2.88 — LiveCam retiré, retour à la webcam seule (F4GOP)

Le mode LiveCam de la 2.87 ne fonctionnait pas : il est retiré. Le petit bouton caméra (à gauche de « Fréquence ▾ ») ouvre de nouveau directement la photo avec la webcam, comme en 2.86 ; les entrées « Ouvrir LiveCam » et « Emplacement de LiveCam… » disparaissent du menu Images et du clic droit de l'image TX.

## Version 2.87 — ouvrir LiveCam et prendre une photo (F4GOP)

Pour ceux qui ont le programme **LiveCam**, deux nouvelles entrées dans le menu **Images** :
- **Ouvrir LiveCam** : lance LiveCam, puis ouvre la fenêtre photo de HFImage (la même que « Photo avec la webcam… ») sur la caméra de LiveCam : aperçu en direct, compte à rebours, **Prendre la photo**, puis **Utiliser cette photo** pour l'envoyer dans l'onglet TX. La photo est aussi enregistrée dans le dossier « LiveCam » des images. La caméra choisie dans la liste est gardée à part de celle de la webcam. Si LiveCam est déjà ouvert, la fenêtre photo s'ouvre directement.
- **Emplacement de LiveCam…** : choisir (ou changer) le programme LiveCam à la main.

Le **petit bouton caméra** (à gauche de « Fréquence ▾ ») laisse maintenant le choix : **Webcam normale** ou **LiveCam**. Sans LiveCam installé, il ouvre la webcam directement, comme avant ; « Photo avec la webcam… » reste aussi dans le menu Images.

Au premier usage, HFImage cherche LiveCam tout seul dans les dossiers d'installation habituels (Program Files, Program Files (x86), AppData\Local\Programs, Bureau) ; s'il ne le trouve pas, il propose d'indiquer où il est installé, et garde ce chemin. « Ouvrir LiveCam » est aussi dans le clic droit de l'image TX, sous « Photo avec la webcam… ».

## Version 2.86 — outil de sélection sur une image (demande de Bill G4OAX)

Nouvelle entrée **« Sélectionner une partie (copier / émettre)… »** dans le clic droit de l'image RX, de l'image TX, du mode réduit et de la galerie. Elle ouvre l'image dans une fenêtre où l'on trace un rectangle à la souris :
- glisser hors du cadre : nouvelle sélection ; glisser dedans : la déplacer ; poignées (coins, bords) : la redimensionner ; flèches : déplacer d'un pixel (Maj : 10) ; Ctrl+A : toute l'image ;
- **Proportions** au choix : libre, 1:1, 4:3, 3:2, 16:9, 3:4 ou 9:16 (portrait) ; la taille de la sélection en pixels est affichée ;
- **Copier la sélection** (Ctrl+C) dans le presse-papiers, pour la coller dans Teams, un e-mail… ;
- **Enregistrer la sélection…** en PNG ou JPEG ;
- **Émettre la sélection (onglet TX)** : la partie choisie devient l'image à émettre (fichier PNG dans le dossier « sélections » des images). Sur l'image TX, la sélection porte sur l'image ouverte, sans les bulles ni les logos, qui restent modifiables à part.

## Version 2.85 — dépôt FTP plus rapide (F4GOP)

Les images mettaient longtemps à monter sur le serveur FTP. Trois lenteurs côté programme corrigées :
- **Fin de transfert FTPS** (case « FTPS » cochée) : après le dernier octet, le programme attendait que le serveur confirme la fermeture TLS du canal de données ; certains serveurs ne le font jamais, et l'envoi restait bloqué à 100 % jusqu'au délai de 60 s. L'attente est maintenant limitée à 5 s.
- **Site web / Digi-Sites** : à chaque image, les 20 (jusqu'à 60) rangs image1 → image2 … étaient renommés à l'aveugle, avec autant de commandes refusées tant que le site n'était pas plein. Le dossier est d'abord listé (une commande) et seules les images présentes sont renommées.
- Envoi par blocs de 64 ko (8 ko avant) et barre de progression mise à jour 100 fois au plus (avant : à chaque bloc, des centaines de fois pour une grosse image).

Le journal donne maintenant la durée et le débit de chaque dépôt hybride (« Serveur : 1.2 Mo déposés en 14.0 s (88 ko/s), connexion au serveur 0.8 s. ») et la durée de la vérification par le lien public quand elle dépasse 5 s : un débit faible vient de la liaison Internet montante ou du serveur, une connexion lente vient du serveur.

## Version 2.84 — décodeur EasyPal : accrochage et tenue de la synchro (F4GOP)

Les annonces hybrides EasyPal (entrelacement long, ~10 s) étaient souvent ratées au premier passage et reçues ~10 s après EasyPal. Quatre faiblesses du décodeur hérité de QSSTV corrigées :
- **Vitesse d'horloge aberrante** à l'accroche (ex. 1869 ppm sur F8AVP) : le calage dérivait jusqu'à perdre la synchro. Au-delà de 400 ppm, on part de 0 ppm et le suivi trouve le vrai petit écart.
- **Fausse accroche qui ne se lâchait pas** (S/B mesuré 3 à 5 dB, FAC toujours faux) : nouvelle synchro après 1,6 s sans aucun FAC valide (10 trames une fois verrouillé).
- **Trame FAC ratée** : la trame entière était jetée (et le MSC des trames suivantes cassé). On garde les paramètres de la dernière trame FAC valide (6 trames au plus).
- **Trame dans un creux de QSB** (S/B < 3 dB) alors qu'on est verrouillé : le décodage repartait de zéro (2,4 s perdues). Gardée comme « effacée » (aucune confiance), au plus 3 de suite ; le code la compense.

Enregistrements réels envoyés par F4GOP : annonce F8AVP complète au 1er passage 21 fois sur 30 départs (6/30 avant ; accrochage le plus lent 3,5 s au lieu de 9,9 s) ; annonce DG2BRT en QSB 9/30 (3/30) ; annonce G6LSB (bout de 16 s) complète ; F6CEE 214,2 s (216,7) ; F4DDK 25/11 136,2 s (142,2) ; F4DDK 7/12 126,2 s (134,7) ; F4DDK 4/12 171 segments (161). Signaux simulés (bruit blanc, deux trajets) : identiques ; bruit seul : aucune fausse détection. Chaque segment garde son contrôle CRC : pas de fausse image possible.

## Version 2.83 — bouton ÉMISSION comme TxPix (F4GOP)

- Au repos, **ÉMISSION** a la couleur des autres boutons (avant : allumé en couleur d'accent, comme s'il était actif).
- Pendant l'envoi, il montre l'étape, comme TxPix 0.49.5 : **orange** pendant la préparation et le dépôt hybride (« ■ ARRÊTER », « ■ Dépôt 45 % », « ■ Vérification »), **violet** si la fréquence est occupée (« ■ Occupée », avant « ATTENTE… » jaune), **rouge** quand le poste émet (« ■ EN ÉMISSION »). Un clic arrête, comme avant ; texte réduit si besoin pour tenir dans la tuile.

## Version 2.82 — Rx Ok vidé à chaque émission (F4GOP)

- Mode hybride (annonce DATAC ou EasyPal) : quand la **même image** était émise à nouveau (même fichier, donc même numéro), Rx Ok réaffichait les confirmations de la fois précédente au lieu de repartir de zéro (surtout après avoir reçu l'image d'un autre entre-temps). Rx Ok se vide maintenant à chaque appui sur Émettre, en mode normal comme en hybride ; la carte des stations suit. « Répéter l'annonce » et les compléments FIX ne la vident pas (même émission : les nouvelles confirmations s'ajoutent).

## Version 2.81 — niveau RX en couleurs, comme TxPix (F4GOP)

- Barre **RX** du panneau : **bleu** sous -45 dBFS (trop faible), **vert** de -45 à -20 dBFS (bon), **orange** de -20 à -10 dBFS (un peu fort), **rouge** à partir de -10 dBFS (saturation) — mêmes couleurs et mêmes seuils que TxPix, en style classique et moderne. La valeur en dBFS prend la même couleur hors de la zone verte ; un petit bout de barre bleue reste visible quand le niveau est très faible.
- **Clic sur la barre RX** : le journal explique le réglage (valeur du moment, bonne zone, couper NR / notch / noise blanker du poste). Bulle d'aide sur la barre.
- Voyant **Signal** rouge dès -10 dBFS (avant : -3), d'accord avec la barre.

## Version 2.80 — bouton webcam en vraie tuile (F4GOP)

- Boutons arrondis : le petit bouton appareil photo est maintenant une **vraie petite tuile arrondie**, de la couleur et de la hauteur de « Fréquence ▾ », éclairée au survol (avant : icône seule, sans fond). Écart de 5 px avec « Fréquence ▾ », comme entre les tuiles ; icône un peu plus grande (20 px). Il ne change plus la largeur des colonnes de la grille.

## Version 2.79 — petit bouton webcam (F4GOP)

- La webcam s'ouvre par un **petit bouton appareil photo** juste à gauche de « Fréquence ▾ » (ligne « Attendre fréquence libre »), aux couleurs du thème, comme dans TxPix ; le bouton « Webcam… » de la barre de l'onglet TX est retiré (la barre retrouve sa place). Menu Images et clic droit sur l'image TX → « Photo avec la webcam… » : inchangés.

## Version 2.78 — photo avec la webcam (comme TxPix)

- Onglet TX : bouton **Webcam…** (aussi menu Images et clic droit sur l'image TX → « Photo avec la webcam… ») : aperçu en direct, effet miroir, compte à rebours de 3 s, « Prendre la photo », « Reprendre », « Utiliser cette photo » (enregistrée dans le dossier Webcam et mise dans l'onglet TX). Choix de la caméra et de la résolution, retenus. Aperçu en pause pendant une émission, caméra libérée à la fermeture.
- La bibliothèque de la caméra (OpenCV, ~70 Mo) **n'est pas dans le .exe** : sinon elle serait décompressée à chaque lancement, même sans webcam. La première fois qu'on ouvre la webcam, HFImage propose de la télécharger une seule fois (environ 40 Mo, fichier officiel PyPI, empreinte SHA-256 vérifiée) dans son dossier de données. Taille du .exe et démarrage inchangés.

## Version 2.77 — ID écrit dans la cascade (VK6NJP)

- Onglet TX, à côté de la case **« ID en fin d'émission »** (ex « ID morse en fin d'émission ») : choix **Morse / Cascade / Cascade + morse**, comme le « Waterfall ID » d'EasyPal et l'ID de TxPix. En *Cascade*, l'indicatif est écrit en lettres dans la cascade du correspondant (400-2600 Hz, ~3,5 s, même moteur que « Texte waterfall », retourné si le poste est en LSB). Le choix vaut pour le bouton **ID** (et Émission → ID) et pour l'ID ajouté à la fin de chaque émission. Par défaut : morse, comme avant.

## Version 2.76 — retour au pilotage du poste de la 2.74 (F4GOP)

- Les changements de la 2.75 sur le poste (partage automatique avec TxPix, bouton « Utiliser le poste de TxPix », module poste repris de TxPix) sont retirés : le poste se pilote exactement comme en 2.74, qui fonctionnait mieux chez F4GOP. Le reste (image TX mise en ligne sans émettre, Sites des stations à la taille de la fenêtre) est conservé.

## Version 2.74 — image TX mise en ligne sans émettre (VK6NJP, pour les SWL)

- Onglet TX : bouton **Mettre en ligne** (et clic droit sur l'image TX → « Mettre en ligne (site web, sans émettre) »). L'image TX telle qu'elle est préparée (bulles, logos, image du correspondant compris) part sur le serveur FTP du site en **image1** (les précédentes glissent en image2, image3…), **sans émission ni PTT**, avec l'indicatif et l'heure UTC. Elle apparaît donc dans Digi-Sites et dans « Sites des stations » chez les autres OM, comme avec l'écran TX d'EasyPal. Pratique pour les SWL et les images d'information. Serveur non réglé : message indiquant où le régler.

## Version 2.73 — Sites des stations à la taille de la fenêtre (F4EEH)

- **Sites des stations** : les vignettes s'agrandissent ou rétrécissent avec la fenêtre (proportions gardées), de sorte que **toutes les stations restent visibles** sans défilement ; le défilement ne revient que si elles devenaient trop petites (moins de 100 × 75). Chaque vignette est refaite depuis l'image d'origine : nette même en grand. Redessin unique à la fin du redimensionnement.
- Taille et place des fenêtres **Sites des stations** et **Carte des stations** retenues aussi quand on quitte HFImage en les laissant ouvertes (avant : seulement en les fermant) — pratique pour les laisser sur un autre écran.

## Version 2.72 — décodeur EasyPal encore un peu plus sensible

- Bruit mesuré porteuse par porteuse (2.64) : les porteuses plus propres que la moyenne sont maintenant aussi un peu favorisées (et plus seulement les plus bruitées pénalisées). Enregistrements réels envoyés par F4GOP : F6CEE en QSB, image complète **2,5 s plus tôt** (216,7 s au lieu de 219,2 s ; 227,6 s avec l'ancien décodeur), EasyPal n'a plus qu'environ 1 s d'avance ; F4DDK du 4/12 : trames perdues 5 → 2 ; F4DDK du 25/11 et du 7/12 : identiques. Bruit blanc (4 tirages × 3 modulations) : identique.

## Version 2.71 — mode réduit (signalé par F4GOP)

- Retour au mode complet : la disposition d'avant (cascade, liste des stations…) est retrouvée telle quelle. En mode réduit, la colonne de gauche plus basse écrasait les tailles du mode complet ; le mode réduit a maintenant ses propres tailles, enregistrées à part (liste des stations un peu moins haute par défaut, pour laisser la place à la cascade).

## Version 2.70 — mode réduit (signalé par F4GOP)

- Mode réduit : la **traduction** des messages reçus s'affiche aussi sous « Dernier message » (elle n'allait que dans le cadre Messages du mode complet, caché).
- Mode réduit : **Ctrl+V** colle l'image copiée (et passe sur TX), le **glisser-déposer** d'une image marche, et un **clic droit sur l'image** propose Copier l'image, Enregistrer l'image sous…, Coller une image, Ouvrir une image…, Choisir une image (vignettes)….

## Version 2.69 — mise à jour dans un dossier protégé

- Windows : quand HFImage est dans un dossier protégé (directement dans **C:\**, dans Program Files…), la mise à jour ne pouvait pas remplacer le programme (« Access is denied »). HFImage propose maintenant de le faire **avec les droits administrateur** : Windows demande son accord (« Voulez-vous autoriser… »), puis un petit script attend la fermeture d'HFImage, met la nouvelle version à sa place et la relance (sans droits administrateur). Si l'on refuse, le message habituel dit où se trouve la nouvelle version.

## Version 2.68 — mode réduit (demandé par Gary M0GRY)

- **Mode réduit**, comme dans TxPix : bouton « Mode réduit » dans la barre du haut (style Moderne) ou Fenêtres → Mode réduit. Fenêtre d'environ **683 × 728**, pour tenir à côté de TxPix. La colonne de gauche reste (état, boutons, cascade, stations) ; la partie droite montre l'**image RX ou TX** (bouton RX / TX ; en TX, un clic ouvre une image ; en RX, double-clic : en grand), le **dernier message** et les boutons **Mode complet**, **Carte**, **Réglages**. Barre du haut resserrée. Chaque mode garde sa taille et sa place, et HFImage se rouvre dans le dernier mode utilisé.

## Version 2.67 (signalé par F4GOP)

- Ouverture du programme : la fenêtre restait visible pendant sa mise en place (taille normale, puis agrandie, puis les zones et les fenêtres détachées qui se replaçaient). Elle reste maintenant transparente pendant cette mise en place (environ 1,5 s) et apparaît d'un coup, déjà en place. La licence ou l'assistant du premier démarrage s'affichent tout de suite, comme avant ; et la fenêtre s'affiche dans tous les cas au bout de 1,5 s.

## Version 2.66 (demandes de Keith Woodley, WASSTV)

- Liste des stations, **clic droit** : **afficher toutes les stations** ou **ma fréquence seulement** (± 3 kHz, fréquence du CAT ou de la case Fréquence) ; **trier par indicatif** ou **par fréquence** (stations d'une même fréquence groupées) ; **+ Favori** : stations favorites marquées « + », toujours en tête et toujours affichées. Réglages gardés.
- Menu Images → **« Choisir une image (vignettes)… »** : les images d'un dossier en vignettes (la plus récente d'abord), bouton « Dossier… », double-clic : l'image va dans l'onglet TX.

## Version 2.65 — coupe-porteuse devant le décodeur EasyPal

- Le **coupe-QRM** de réception (Réglages, coché par défaut) protège maintenant aussi le décodeur EasyPal : les porteuses brouilleuses fixes (plus de 12 dB au-dessus du niveau moyen du signal, pendant au moins 0,08 s) sont effacées avant le décodage ; les trois porteuses pilotes d'EasyPal (725, 1475, 1850 Hz, suivies avec l'écart de fréquence mesuré) sont protégées.
  - Deux porteuses aussi fortes que le signal : avant **aucune trame**, maintenant **l'image complète**. Une porteuse 6 dB sous le signal près d'une pilote, ou en mode A : avant 0 à 41 segments sur 52, maintenant l'image complète.
  - Enregistrement réel de F4DDK : l'image est complète **10 s plus tôt** (142 s au lieu de 153 s dans l'enregistrement, 370 segments reçus au lieu de 347).
  - Signal propre (3 modes × 3 QAM × 3 tirages) : rien n'est coupé. Bruit seul : identique.
- « Mesurer la vitesse » : état du coupe-porteuse EasyPal et nombre de raies coupées.

## Version 2.64 — décodeur EasyPal plus robuste

- Décodeur EasyPal : le bruit est maintenant mesuré **porteuse par porteuse** (fonction coupée dans QSSTV, d'où vient ce décodeur). Les porteuses plus bruitées que la moyenne (brouilleur, bruit plus fort sur une partie de la bande) comptent moins dans le décodage ; dans un bruit uniforme, rien ne change.
  - Enregistrement réel (F4DDK, 72 s, signalé par F4GOP) : trames perdues **38 sur 165 → 5**.
  - Porteuse brouilleuse 10 dB sous le signal : avant 20 à 25 segments sur 52 et pas d'image, maintenant **l'image complète** (3 essais sur 3).
  - Bruit blanc seul (4 tirages, QPSK, QAM16, QAM64) et signal propre : identique.
- Une valeur de bruit nulle ou fausse ne ferme plus le programme (le décodeur de QSSTV faisait « exit » dans ce cas).

## Version 2.63 — réception EasyPal plus légère

- Pendant la réception d'un signal EasyPal, les démodulateurs HFImage (DATAC…) se mettent en pause (ils n'ont rien à recevoir sur ce canal à ce moment-là) et reprennent 1,5 s après la fin du signal. Le processeur passe d'environ 40 % d'un cœur à quelques % pendant les images EasyPal, et le décodeur EasyPal ne peut plus être retardé sur un PC lent. Vérifié sur l'enregistrement d'une image EasyPal (image reçue, démodulateurs en pause 97 % du temps), sur une image DATAC1 et sur 3 minutes de bruit (aucune pause).
- « Mesurer la vitesse » : nombre de paquets de son pendant lesquels les démodulateurs étaient en pause.

## Version 2.62 — mesurer la vitesse (comme TxPix)

- Menu **Infos → Mesurer la vitesse…** : HFImage se mesure pendant 20 s pendant qu'on s'en sert normalement, puis affiche un rapport : système (processeur, cœurs, écran, thème), temps d'ouverture du programme, processeur utilisé, **réception** (démodulateurs HFImage DATAC…, décodeur EasyPal, conversion et cascade, retard de la file de son, coupures de la carte son), **retard des clics et de l'affichage** (moyen, 95 %, pire), temps de chaque tâche d'affichage, fenêtres ouvertes (carte, sites des stations). Bouton « **Copier le rapport** » pour l'envoyer à F4GOP.

## Version 2.61 (signalé par Keith Woodley, WASSTV)

- Messages avec une adresse web (mise à jour, test du serveur hybride…) : le **lien est cliquable** et le **texte se sélectionne et se copie** (clic droit → Copier), aussi sous Linux.
- Carte, case **Chercher** : la carte se centre sur la station **en gardant le zoom choisi** (zoom régional si l'on regardait le monde entier), un **cercle clignote** autour, et la ligne du bas donne sa distance et son cap. Avant, la vue englobait aussi sa propre station (le monde entier pour une station lointaine).
- « Sites des stations » : textes coupés proprement (« … ») à la largeur des vignettes et placés selon la taille réelle des polices (ils se chevauchaient avec de grandes polices, sous Ubuntu).
- « Émission impossible » : message entièrement traduit.

## Version 2.60 (signalé par Keith M0KLL)

- Icom **IC-7300MK2** avec un Hamlib trop ancien (« Unknown rig num 3094 ») : HFImage le pilote tout seul comme un IC-7300 à l'adresse CI-V B6h, **même quand l'adresse CI-V est réglée à la main** (avant, le secours ne marchait que case vide). Le journal le signale et rappelle que Hamlib 4.7.2 (bouton de la fenêtre Poste radio) connaît ce poste.
- Tout autre poste inconnu d'un Hamlib trop ancien : message clair (installer Hamlib 4.7.2, ou choisir un modèle proche avec son adresse CI-V pour un Icom), au lieu de « rigctld s'est arrêté ».

## Version 2.59 (demandes de Keith Woodley, WASSTV)

- Carte des stations : elle se redessine au plus toutes les 2 secondes (elle l'était à chaque message de présence, deux serveurs depuis la 2.44 : fenêtre lente ou figée sous Linux), et un coup de molette ne la dessine qu'une fois. Nouvelle case **Chercher** : un indicatif (ou son début) + Entrée, la carte se centre dessus (station en jaune : les autres stations s'affichent).
- Onglet RX : **◀ ▶** sous l'image et **flèches gauche / droite** du clavier : image reçue précédente / suivante ; **Échap** revient à l'onglet TX. Clic droit sur l'image : **« Enregistrer l'image sous… »**.
- **Fermer HFImage ?** : la croix de la fenêtre demande confirmation (Réglages : case pour ne plus demander).
- Traductions : « aperçu » et les unités (o, ko, Mo) dans l'historique et sous l'image.

## Version 2.58 (signalé par Keith Woodley, WASSTV)

- Mise à jour automatique : la nouvelle version est téléchargée, vérifiée et décompressée dans un dossier de l'ordinateur, puis copiée à la place du programme. Elle marche ainsi quand HFImage est lancé depuis un **disque réseau** (« No such file or directory … .tar.gz.part » sous Linux). Si la copie échoue quand même, l'ancien programme est remis en place et le message dit où se trouve la nouvelle version, pour la mettre en place à la main.
- Fenêtre de mise à jour : dans les autres langues que le français, les notes de version (écrites en français) sont remplacées par le lien de la page de la version. Le journal n'affiche plus « Error (Mise à jour) » en français.

## Version 2.57 (demande de VK6ATI)

- **Clic droit dans toutes les cases de texte** (envoi de texte, indicatif, réglages…) : Couper, Copier, Coller, Tout sélectionner. Dans les zones en lecture seule (cadre Messages…) : Copier, Tout sélectionner. Une ligne copiée du journal (« incomplète (5/174 segments) ») se colle ainsi dans le message à envoyer, comme avec Ctrl+V.

## Version 2.56 (demande de VK6NJP)

- Galerie : les **GIF animés bougent dans leur vignette**, avec une petite marque « GIF ». Seules les vignettes visibles à l'écran sont animées, à la taille vignette, et l'animation s'arrête quand l'onglet Galerie n'est pas affiché (peu de mémoire et de calcul).

## Version 2.55 (demande de Keith Woodley, WASSTV)

- Onglet RX : le cadre « Messages reçus » devient **« Messages (RX / TX) »** : vos messages envoyés y apparaissent aussi, **en entier**, mêlés aux messages reçus dans l'ordre (le plus récent en haut). Chaque ligne commence par **RX** (reçu, sur fond vert) ou **TX** (envoyé, en rose) : toute la conversation se relit d'un coup d'œil.
- Journal : le texte des messages envoyés est noté (« Message envoyé (DATAC3) : … »).

## Version 2.54 (demande de VK6ATI)

- Onglet Stations : le journal des stations se copie. Ctrl+C copie les lignes choisies (Maj / Ctrl pour en prendre plusieurs, Ctrl+A pour toutes) ; **clic droit** : Copier les lignes choisies, Copier toute la liste, **Copier les images reçues seulement** (le « log » des images reçues, comme dans EasyPal). Le texte commence par l'indicatif et la date, colonnes séparées par des tabulations (e-mail ou tableur).
- Correction : dans l'interface anglaise (et les autres langues), « Image reçue (hybride) » et la taille « … octets » restaient en français dans ce journal.

## Version 2.53 — réception EasyPal plus sûre (signalé par F4GOP)

- Réception : tampon d'entrée de la carte son agrandi. Un instant de surcharge de l'ordinateur ne fait plus perdre de son, donc plus de segments EasyPal (EasyPal recevait 597 segments sur 597 et HFImage 487, même poste, même carte son).
- Journal : les **coupures de son** en réception sont signalées (« Entrée audio : 3 coupure(s) de son… : des segments peuvent être perdus »), ainsi qu'un **retard de réception** quand l'ordinateur est trop chargé.

## Version 2.52 (demande de F4EEH)

- « Sites des stations » : chaque station est relue **toutes les minutes** au lieu de 2 (pendant un réseau, plusieurs images passaient en 2 minutes). Toujours une simple question au serveur : l'image n'est téléchargée que si elle a changé. Le bouton « Actualiser » relit tout tout de suite.

## Version 2.51 (demandes de VK6ATI et VK6NJP)

- Journal : le texte peut être copié. Un clic dans le journal lui donne la main : **Ctrl+C** copie la sélection, Ctrl+A sélectionne tout. **Clic droit** : Copier, Tout sélectionner, Copier tout le journal. Pratique pour faire suivre au groupe d'un réseau les lignes de segments manquants / BSR (demande de Tony VK6ATI).
- Bulles : nouvelle case **« Garder les bulles pour les images suivantes »** (fenêtre des bulles et menu Images). Cochée, les bulles restent à la même place quand on ouvre une autre image : une annonce répétée avant un réseau n'est à placer qu'une fois. On la décoche, ou « Tout effacer », quand on n'en veut plus ; elle est décochée à chaque lancement (demande de James VK6NJP).

## Version 2.50 (signalé par Keith Woodley, WASSTV)

- Journal : les lignes qui restaient en français dans l'interface anglaise (hybride éclair, présence, serveur, dépôt…) sont traduites dans toutes les langues. Un test vérifie désormais que chaque phrase du journal est traduite.
- « Mes conditions de trafic » : nouvelle liste **« Heure »** : comme l'horloge (par défaut), **UTC** (« 2026-11-23 08:35 UTC »), **heure locale avec son décalage** (« 23/11/2026 16:35 UTC+8 ») ou **date seule**.
- L'heure du bandeau est **remise à jour juste avant d'émettre** : si l'image a été préparée il y a plus de 2 minutes, elle est refaite au moment de l'émission. Image déposée d'avance (hybride) : c'est l'heure du dépôt qui reste.

## Version 2.49 — cadres néon sur la carte QSL

- IMG/QSL : **« Style des cadres »** : *Doré (contour net)* ou *Néon (tube lumineux)* : cœur presque blanc, couleur vive et lueur autour. **Six couleurs néon en un clic** (rose, bleu, vert, violet, orange, rouge) ; le carré de couleur garde le choix libre.
- Lisibilité, pour les deux styles : l'intérieur des cadres est presque noir et la lueur reste à l'extérieur, jamais derrière les lettres ; un texte de la même couleur que le cadre passe en blanc.
- Correction (2.48) : le halo des cadres dorés était presque invisible (tracé à l'intérieur du cadre) ; il entoure maintenant bien le cadre.

## Version 2.48 — cadres lumineux sur la carte QSL

- IMG/QSL : nouvelle case **« Cadres lumineux (à la place des bandeaux) »** : chaque texte est dans un petit cadre arrondi, sombre, à contour lumineux (indicatif, locator, correspondant, message, et date / fréquence / report dans trois cadres séparés), d'après la carte de M7WUV. Les grands bandeaux disparaissent : la photo reste visible. Couleur des cadres au choix (doré par défaut) et réglette « Halo des cadres ». Les cadres suivent les textes déplacés à la souris ; le réglage est gardé dans les modèles de carte. Case décochée : carte inchangée.

## Version 2.47 (signalé par Keith Woodley, WASSTV)

- Traductions : les phrases qui commencent par des espaces (« ↳ message ci-dessous envoyé par… ») restaient en français ; elles sont maintenant traduites.
- Traduction des messages : quand le service gratuit répond par une erreur (« PLEASE SELECT TWO DISTINCT LANGUAGES », message déjà dans la bonne langue…), plus rien ne s'affiche à la place de la traduction.
- Listes (journal des stations, messages envoyés…) : la hauteur des lignes suit la taille de la police ; sous Linux, les lignes se chevauchaient ou le texte était coupé à moitié.
- « Envoyer le texte seul » : un deuxième clic pendant l'émission est ignoré (il affichait « Écrivez d'abord le texte », la zone étant déjà vidée).
- Les boîtes de message s'ouvrent toujours devant la fenêtre active (sous Linux, certaines restaient cachées derrière).
- Dépôt hybride : délai porté à 60 s et nouvel essai automatique si la liaison coupe (une image de 1 Mo sur une liaison lente échouait).
- Messages envoyés : double-clic dans la liste pour voir le message en entier (et le copier). Dans « Messages reçus », les accusés de réception ne répètent plus le texte coupé pour chaque station.
- Linux : une image glissée depuis Chrome ou Firefox est téléchargée (8 Mo au plus) et ouverte ; un fichier ou un lien d'image copié est accepté par Ctrl+V ; s'il manque l'outil du presse-papiers, le message dit quoi installer (wl-clipboard ou xclip).
- « Ouvrir une image » s'ouvre dans le dernier dossier utilisé (sinon le dossier Images).
- Texte waterfall : « Enregistrer » ouvre une fenêtre « Enregistrer sous » (nom libre) ; « begin.wav » est toujours copié dans le dossier des sons. Bulle d'aide du choix Normal / Inversé (LSB).

## Version 2.46 (demande de VK6ATI)

- Mode hybride : après « ⇪ Déposer », le bouton devient **vert « ✔ Déposée »** tant que l'image déposée d'avance attend d'être émise. Il redevient normal après l'émission, quand on choisit une autre image ou quand on décoche le mode hybride. Pratique pour un animateur de réseau : on voit d'un coup d'œil que l'image du prochain passage est déjà sur le serveur.

## Version 2.45 — correction (signalé par F4GOP)

- Galerie, sous Windows : le clic droit sur une image ouvrait aussi, après coup, le menu du fond de la galerie, qui effaçait le choix fait. « Renvoyer cette image (onglet TX) », « Répondre avec cette image »… ne faisaient plus rien depuis la 2.43. Le menu du fond ne s'ouvre plus que sur un clic à côté des images, et il est séparé du menu des images.

## Version 2.44 — stations en ligne plus fiables

- Stations en ligne : HFImage se connecte maintenant à **deux serveurs publics à la fois**, HiveMQ (broker.hivemq.com) et EMQX (broker.emqx.io). La présence est publiée sur les deux et les listes sont réunies, sans doublon ; un « Rx Ok » reçu par les deux n'est compté qu'une fois. Le serveur HiveMQ est souvent surchargé (connexions refusées, coupures) : un seul serveur qui répond suffit maintenant. Les stations qui n'ont pas encore mis à jour restent visibles (HiveMQ). Un serveur réglé à la main (club…) est utilisé seul, comme avant. Réglages : « Connecté — N station(s) en ligne (2/2 serveurs) ».
- La liste des stations n'est plus vidée à la moindre coupure : les stations restent affichées jusqu'à 5 minutes sans nouvelles, le temps de se reconnecter.
- Journal : la raison d'un refus ou d'une coupure du serveur est écrite en clair (par exemple « serveur surchargé (trop de connexions) »), une seule fois et non à chaque essai.

## Version 2.43 (demande de VK6ATI)

- Galerie, clic droit : **« Vider la galerie »** (Dernières reçues ou Dernières envoyées, selon l'onglet affiché), avec confirmation. Les images sont seulement retirées de la galerie : les fichiers restent dans le dossier.
- Galerie : avec plusieurs images choisies (Ctrl+clic, ou « Choisir toutes les images affichées »), **« Retirer les N images choisies de la galerie »**.
- Le clic droit marche aussi sur le fond de la galerie, à côté des images.

## Version 2.42

- Menu « Fréquence ▾ » : nouveau choix **« Ajouter la fréquence du poste »** : la fréquence lue par le CAT entre dans la liste en un clic, à sa place dans l'ordre (LSB ou USB d'après le mode du poste ; sinon LSB sous 10 MHz, USB au-dessus). Grisé si la fréquence est déjà dans la liste ou si le poste ne donne pas sa fréquence.
- « Autre fréquence… » : case **« Ajouter à la liste »** : la fréquence tapée est gardée dans le menu en plus d'y envoyer le poste. Entrée valide, Échap ferme.

## Version 2.41 (signalé par BH2RMX)

- Texte en mode EasyPal : un message en chinois, en russe… n'arrive plus en « ???? ». Les lettres européennes partent comme avant (codage d'EasyPal) ; les autres écritures partent en UTF-8, relu correctement par les stations HFImage.
- « Inclure ce texte avec l'image » en mode EasyPal ou hybride : le texte se perdait sans rien dire. Il part maintenant en petit message séparé, juste après l'image (la fenêtre d'émission l'indique). STOP pendant l'image : le texte ne part pas ; dans un envoi groupé, l'image suivante attend la fin du texte.
- « Envoyer le texte seul » : la zone de texte se vide une fois le message parti, prête pour le suivant (le message reste dans la liste des messages envoyés).

## Version 2.40 (demande de VK6NJP)

- Bulles de texte : **bulles enregistrées**. « Phrases ▾ » → **« Enregistrer cette bulle (avec son style) »** garde la bulle entière : texte, style, couleurs, taille, émoticônes animées, vitesse du bandeau et place sur l'image. Elle revient d'un clic en haut du menu « Phrases ▾ » (marquée ★) ; une bulle encore vide (ou celle de départ) est remplacée. {MOI}, {PRENOM} et {LOC} sont remplacés comme dans les phrases.
- Clic droit sur l'image TX : **« Ajouter une bulle enregistrée »**, et sur une bulle, « Enregistrer cette bulle (avec son style) ».
- « Modifier la liste… » montre aussi les bulles enregistrées, avec un bouton « Retirer ». Une bulle de même texte et même style remplace l'ancienne ; 30 bulles au plus. Elles sont gardées dans les réglages (et dans la sauvegarde).

## Version 2.39 (signalé par BH2RMX)

- Galerie (Reçues et Envoyées) : le **double-clic** sur une image l'ouvre bien en plein format, comme l'indique l'aide. Avant, le premier clic affichait l'image et passait aussitôt à l'onglet RX : le double-clic n'arrivait jamais. Le clic simple affiche toujours l'image dans l'onglet RX (après un très court instant) ; clic droit → « Afficher dans l'onglet RX » reste immédiat.

## Version 2.38 — corrections

- Bandeau défilant : un texte ajouté directement sur l'image TX (« Ajouter un texte ») après un bandeau arrive maintenant à la place retenue du bandeau, avec la même vitesse. Avant, il se mettait au milieu de l'image.
- Sauvegarde / restauration : les images de fond des **modèles de carte QSL** (2.31) partent maintenant dans la sauvegarde avec les réglages, et reviennent à la restauration. Sur un nouveau PC, les modèles retrouvent leur fond.

## Version 2.37 — bandeau défilant

- Bulles de texte : nouveau style **« Bandeau défilant »** : une bande sur toute la largeur de l'image, où le texte défile de droite à gauche. Vitesse **lente, moyenne ou rapide**. En mode hybride, l'image part en GIF animé et le bandeau défile ; en radio seule, il part fixe (texte en entier, réduit s'il le faut). Plusieurs lignes de texte sont mises bout à bout, séparées par « • ».
- Le bandeau se **glisse à la souris vers le haut ou vers le bas** : on le place où l'on veut, par exemple au-dessus des infos d'une carte QSL pour ne pas les cacher. Sa place est **retenue** pour les bandeaux suivants et au prochain lancement (la première fois, il se met en bas).
- Clic droit sur une bulle de l'image TX → Style : « Bandeau défilant » est proposé, avec le choix de la vitesse.

## Version 2.36 (demande de F6BAZ)

- Onglet RX : clic droit sur l'image -> « Envoyer sur le site web (FTP) », comme dans EasyPal. L'image affichée est mise en ligne sur le même serveur et la même page que les envois automatiques (utile si un envoi a été manqué). Fonctionne aussi avec une image rouverte depuis la Galerie ou l'historique.

## Version 2.35

- Menus : la coche (✓) des cases à cocher (Hybride → Mode hybride, Télécharger automatiquement…) prend la couleur du texte du menu. Elle restait noire, presque invisible sur un menu sombre (Néon, Nuit…).

## Version 2.34 (demandes de VK6ATI et VK6NJP)

- Onglet TX : clic droit sur l'image -> « Copier l'image ». L'image est copiée telle qu'elle partira (carte QSL, bulles, logos compris), prête à coller dans MS Teams, un e-mail… avec Ctrl+V (VK6ATI).
- Waterfall : pendant une émission en mode hybride, le repère affiche « DATAC3 HYB ». En hybride, l'image passe par Internet et la radio n'envoie qu'une courte annonce, toujours en DATAC3, quel que soit le mode choisi (VK6NJP).
- Carte illustrée : au-delà de 12 stations, les trajets sont plus fins (sans liseré blanc), pour ne plus former un gros faisceau autour de notre station.
- Carte illustrée : la mention « Natural Earth » en bas à droite est écrite en clair sur une petite bande sombre, lisible.

## Version 2.33

- La vignette de la dernière image reçue reprend toute la place libre à droite du tableau (la 2.32 la limitait trop sur un grand panneau). Elle reste visible dans toutes les langues.
- La légende sous la vignette (indicatif, prénom, distance) prend la couleur du texte du thème choisi : elle est maintenant lisible sur un fond sombre (Nuit, Néon…).

## Version 2.32 (signalé par BH2RMX)

- La petite vignette de la dernière image reçue (à droite du tableau TX/RX) s'affiche maintenant dans toutes les langues, toujours à peu près à la même taille. Avant, sa place dépendait de la longueur des mots : rien en chinois ni en allemand, trop grande en russe.

## Version 2.31 (demandes de M7WUV)

- Carte QSL : la carte garde la taille et la forme de son image de fond (jusqu'à 2000 pixels), sans rien couper ; les textes et les bandeaux s'agrandissent avec elle. À l'émission, l'image est toujours envoyée à la largeur choisie dans l'onglet TX.
- Carte QSL : modèles de carte. « Enregistrer le modèle… » garde le fond, les couleurs, la police, les tailles et la place de chaque texte ; on choisit ensuite le modèle dans la liste « Modèle » pour faire une nouvelle carte en un clic. « Supprimer » retire le modèle choisi.

## Version 2.30 (demandes de BH2RMX)

- Carte des stations : les noms des pays et des villes sont maintenant dans la langue choisie (chinois, allemand, russe, espagnol, italien, français, anglais), d'après les fichiers Natural Earth préparés par BH2RMX. Noms courts et neutres pour la Chine et Taïwan.
- Carte des stations : elle s'ouvre sur la région de notre station (Europe, Asie, Océanie, Amérique du Nord), cadrée sur les stations de cette région. « Tout voir » montre toujours toutes les stations.
- Carte des stations : la bulle d'information d'une station reste affichée tant que la souris est dessus (elle disparaissait à chaque mise à jour de la liste).
- Carte des stations : le nom d'un petit pays qui tombait sur sa capitale (Liechtenstein, Monaco, Andorre…) n'est plus écrit, la capitale suffit ; les autres noms de pays se décalent un peu pour ne plus chevaucher une ville.

## Version 2.29 (demandes de F4EEH et M7WUV)

- Les fenêtres « Sites des stations » et « Carte des stations » se rouvrent à la taille et à la place où on les a laissées (F4EEH). Si l'écran a été débranché depuis, elles reviennent sur l'écran principal.
- Carte des stations : nouvelle case « Carte illustrée » — couleurs vives, noms en blanc sur étiquettes arrondies, liaisons bien visibles (M7WUV).
- Éditeur de l'image TX : nouveau style de texte « néon » (lettres lumineuses).

## Version 2.28 (signalé par PD1EG)

- CAT par Hamlib avec un serveur « rigctld » qui n'est pas Hamlib lui-même (Cat4om…) : s'il fonctionne en « mode VFO » mais refuse la forme « T currVFO 1 » (émission) ou « F currVFO … » (fréquence), HFImage essaie aussitôt les autres formes (« T VFOA 1 », « T 1 », « \set_ptt currVFO 1 ») et garde celle qui marche. Rien ne change avec le vrai rigctld.

## Version 2.27 (demande de F4IUJ)

- Petits écrans : les réglages au-dessus de l'image de l'onglet TX (Mode, Durée, Largeur, Format, Robustesse, cases à cocher…) passent maintenant à la ligne quand la fenêtre est trop étroite, au lieu de sortir de l'écran. Une étiquette reste collée à sa liste. Sur un grand écran, rien ne change.

## Version 2.26

- Mise à jour automatique : si GitHub a une panne passagère (erreur 504…), HFImage réessaie tout seul (après 5 s puis 15 s) avant d'afficher le bandeau rouge. Un vrai problème (fichier abîmé…) reste signalé tout de suite.

## Version 2.25

- PTT par CAT avec Hamlib (Icom IC-9700…) : certains postes acceptent la commande d'émission « audio arrière » sans passer en émission. HFImage vérifie maintenant auprès du poste qu'il émet vraiment, et sinon essaie aussitôt les autres commandes d'émission ; celle qui marche est retenue pour les émissions suivantes.

## Version 2.24 (demandes de BH2RMX)

- Site web : l'étiquette ajoutée sous les images mises en ligne s'écrit avec une police qui sait afficher le chinois, le russe… (avant : des carrés). Traduction chinoise de « émise par » corrigée (« 发送者： »). La page hfimage.html n'affiche plus le texte en double sous les images (l'étiquette sur l'image dit déjà tout).
- Indicatifs bloqués : ils n'apparaissent plus dans « Sites des stations », et leurs images reçues avant le blocage ne sont plus remises en ligne sur votre site.

## Version 2.23

- Barres de titre aux couleurs de l'ambiance : aussi pour les fenêtres détachées (Galerie, Stations…), qui restaient blanches.

## Version 2.22

- Deux ambiances à trois néons (style Moderne) : « Néon trio » (liserés magenta, boutons actifs cyan, indicatif jaune-vert) et « Néon festival » (liserés cyan, boutons actifs orange, indicatif vert).
- Barres de titre des fenêtres aux couleurs de l'ambiance (fenêtre principale, Galerie, Carte, Réglages…) : sur Windows 11, barre de titre, titre et contour colorés ; sur Windows 10, barre de titre sombre. Rien ne change sur Windows 7 et Linux, ni en style Classique.

## Version 2.21

- Quatre nouvelles ambiances néon (style Moderne) : « Néon vert » (façon écran de terminal), « Néon rouge » (enseigne de nuit), « Néon ambre » (cadrans des postes à lampes) et « Néon cyan » (cyberpunk). Superbes avec les boutons arrondis en relief.

## Version 2.20

- Nouvelle ambiance « Néon violet » (style Moderne, d'après l'image de M7WUV) : fond violet nuit, liserés magenta, boutons actifs cyan, indicatif en pastille rose. Superbe avec les boutons arrondis en relief.

## Version 2.19 (demandes de M7WUV)

- Nouvelle option « Boutons en relief (3D) » (Réglages → Apparence, décochée au départ) : les boutons arrondis prennent un léger relief (dégradé, reflet, liseré, petite ombre). Même place que les boutons plats.
- Le bouton « Fréquence ▾ » est maintenant aligné sous « Dossier », de la même largeur, et arrondi (ou en relief) comme les autres boutons.
- Correction : avec les boutons arrondis, changer d'ambiance pouvait agrandir les boutons de 2 pixels.

## Version 2.18

- Style Moderne : barre du haut façon « écran de poste ». La fréquence s'affiche dans un petit afficheur sombre aux chiffres orange lumineux (7.058.000), avec le mode et la bande dans le coin ; l'indicatif est dans une pastille. Même hauteur qu'avant ; un clic sur l'afficheur ouvre toujours le menu des fréquences. Rien ne change en style Classique.

## Version 2.17 (correction urgente, signalé par VK6NJP)

- Documents dans OneDrive : depuis la 2.14, HFImage voulait créer son dossier dans le dossier Documents de OneDrive ; quand Windows le refusait, l'émission échouait (« The system cannot find the file specified »). HFImage vérifie maintenant au démarrage qu'il peut écrire dans le vrai dossier Documents ; sinon il reprend l'emplacement d'avant (Documents\HFImage dans le dossier de l'utilisateur), comme en 2.13.

## Version 2.16 (signalé par VK6ATI)

- PTT par RTS / DTR : si Windows refuse un instant le port COM (« déjà utilisé par un autre programme », port USB virtuel pas encore libéré après l'émission précédente), HFImage réessaie tout seul pendant 2 secondes avant d'afficher l'erreur.
- Image hybride reçue en étant connecté au serveur : plus d'ACK par radio, le Rx Ok part déjà par Internet. Avec 20 stations, la série d'accusés juste après l'image couvrait la phonie. Rien ne change pour les images envoyées par radio.

## Version 2.15

- Nouvelle icône du programme : le globe (avec la vraie carte de l'Europe), l'anneau doré, les ondes et le « HF » vert, dans l'esprit du logo de F4GOP. Bureau, barre des tâches, fenêtre, et à gauche de la barre du haut (style Moderne) à la place de « HF ».

## Version 2.14 (demandes de BH2RMX)

- Dossier Documents déplacé (sur D:, OneDrive…) : HFImage utilise maintenant le vrai dossier Documents de Windows au lieu de recréer « Documents\HFImage » sur C:. Le journal des stations, les locators, le journal et les WAV d'avant y sont recopiés automatiquement. Les images reçues restent dans le dossier choisi dans Réglages → Dossier.
- Format de la date : un seul réglage, dans Réglages → Station, pour le bandeau « Mes conditions de trafic » et la carte QSL (qui restait toujours en AAAA-MM-JJ). La liste montre la date du jour dans chaque format (avant : un exemple figé au 4 novembre).

## Version 2.13 (demandes de BH2RMX)

- Carte QSL : refaire une carte pour un autre correspondant repart maintenant de l'image de fond d'origine — avant, le nouvel indicatif s'écrivait par-dessus l'ancienne carte.
- Image TX : « Enregistrer l'image… » au clic droit (la carte QSL, les bulles et les logos tels qu'ils partiront) ; Fichiers → Effacer → « Image à émettre » retire l'image de l'onglet TX.
- Images insérées : « Mettre devant » / « Mettre derrière » au clic droit, pour choisir laquelle passe devant l'autre.
- Police : « (par défaut) » est traduit dans la liste des polices, et « Microsoft YaHei UI » (police chinoise de Windows) y est proposée quand elle est installée.

## Version 2.12

- Sans CAT : la fréquence choisie dans le menu « Fréquence ▾ » (ou « Autre fréquence… ») est maintenant indiquée aux autres stations dans la liste « Stations », pour la séance en cours (elle n'est pas enregistrée) — avant, le menu répondait seulement « Pas de liaison CAT » (demande de VK3DNH).
- Liste « Stations » : votre indicatif apparaît en tête dès que HFImage est connecté au serveur, avec votre fréquence — s'il n'y est pas, vous n'êtes pas connecté (demande de VK3DNH).

## Version 2.11

- Fichiers WAV : HFImage lit maintenant aussi les WAV en 8 bits (comme EasyPal), ainsi qu'en 24 et 32 bits, mono ou stéréo — avant, seuls les WAV 16 bits étaient acceptés.
- Deux écrans : une fenêtre agrandie se rouvre maintenant sur l'écran où elle était, et non plus sur l'autre écran (signalé par F4GOP).

## Version 2.10

- Correction : après un passage par le style Moderne, les jauges RX / SNR gardaient en style Classique le fond arrondi sombre du Moderne (pilule noire sur Sable, Vert EasyPal, Gris, Bordeaux, Violet), jusqu'au redémarrage. Il est maintenant effacé tout de suite.

## Version 2.09

- Style Classique : le S-mètre et les jauges RX / SNR prennent maintenant les couleurs du thème choisi (Bleu, Gris, Sable, Bordeaux, Violet, Nuit) — avant, le S-mètre restait vert EasyPal, très voyant en Nuit.

## Version 2.08

- Correction : après avoir coché « Boutons arrondis » en style Moderne, le passage en style Classique (Nuit ou autre) donnait des boutons géants qui cachaient la cascade et les messages, jusqu'au redémarrage. Les boutons reprennent maintenant tout de suite leur taille normale.

## Version 2.07

- Thème **Nuit** (style Classique) : les boutons activés (Écoute ON, Hybride…), en attente ou en émission ont maintenant le texte en noir sur leur fond jaune, orange ou rouge — avant, le texte clair était illisible (signalé par Gérard). Un bouton qu'on désactive reprend bien le fond sombre du thème.

## Version 2.06 — boutons arrondis (option)

- Réglages → Apparence : case **« Boutons arrondis (style Moderne) »**, décochée par défaut. Les boutons de la grille de gauche et ceux des onglets prennent des coins arrondis, à la même place qu'avant et avec les mêmes couleurs d'état (émission en rouge, écoute en vert, attente en orange) ; le survol à la souris les éclaire. Rien de plus à charger : quelques petites images de fond, faites une seule fois. Décochée, tout redevient exactement comme avant.

## Version 2.05 — ambiance « Néon bleu »

- Nouvelle ambiance **« Néon bleu »** du style Moderne (Réglages → Apparence → Style Moderne → Ambiance), d'après l'image de la station de M7WUV : fond bleu nuit, bordures bleu vif, boutons bleus clairs, émission en vert, indicatif en jaune doré. Seules les couleurs changent : rien de plus à charger ni à l'écran.

## Version 2.04 — format de la date du bandeau

- « Mes conditions de trafic » : nouvelle liste **Date** pour choisir le format de la date du bandeau (demande de VK6NJP) : international 2026-11-04 (par défaut, comme avant), jour/mois/année 04/11/2026 (France, Australie, Royaume-Uni…) ou mois/jour/année 11/04/2026 (États-Unis).

## Version 2.03 — mode EasyPal : on peut rester sur l'onglet TX

- Correction (signalée par F4GOP) : pendant la réception d'une image EasyPal, HFImage revenait sans cesse sur l'onglet RX, ce qui empêchait de préparer son image dans l'onglet TX. Il reconnaissait l'image par son nombre total de segments et l'indicatif, qui changent pendant la réception. Il passe maintenant sur RX une seule fois par réception (même réception tant que le signal ne s'interrompt pas plus de 15 s) ; si vous revenez sur TX, il vous y laisse.

## Version 2.02 — logo indépendant

- **Logo indépendant** (demande de Gérard) : votre logo et vos images du PC ne sont plus mélangés aux images des correspondants. Nouvelle case **« Logo »** dans l'onglet TX pour l'afficher ou le masquer d'un clic, sans le perdre (place, taille, opacité, rotation gardées, même après redémarrage), comme dans le « GMSK controller ». « Répondre avec cette image » (Galerie) ne remplace plus que les images reçues : le logo reste en place. Au premier lancement, la case « Logo » reprend l'état de la case « Image du correspondant ».
- Onglet TX : « Image du correspondant », « Logo » et « Bulles… » sur une 3e ligne (la 2e était coupée à droite à la largeur normale de la fenêtre).
- Édition directe : le message « 8 images au maximum » disait encore 4.

## Version 2.01 — jusqu'à 8 images incrustées

- **8 images reçues** peuvent maintenant être incrustées dans l'image TX, au lieu de 4 (demande de F1ABL). Les 4 premières se placent dans les coins, comme avant ; les suivantes au milieu des bords (en haut, en bas, à gauche, à droite). À l'arrivée de la 5e, les images des coins en taille moyenne ou grande (jamais réglées à la main) passent en petite pour que rien ne se chevauche ; chacune peut toujours être déplacée et agrandie à la souris.

## Version 2.00 — copie JPG des images reçues

- **Copie JPG** (demande de VK3DNH) : Réglages → Dossier des images reçues → case « Copie JPG de chaque image reçue dans un seul dossier ». Chaque image reçue (radio, hybride, EasyPal) est copiée en plus en .jpg, avec le même nom que l'original, directement dans le dossier choisi, sans sous-dossier par jour : pratique pour un « mur des dernières images reçues » sur un site web (QSL.net demande des fichiers .jpg). Une image déjà en JPEG est copiée sans perte ; les autres formats sont convertis (GIF animé : première image). Quand l'indicatif arrive en fin d'image, la copie est renommée avec lui. Décochée par défaut ; l'enregistrement habituel ne change pas, et ce dossier n'est jamais effacé par le nettoyage automatique.

## Version 1.99 — Galerie : envoi groupé

- **Envoi groupé** (idée de VK6ATI) : dans la Galerie, **Ctrl + clic** choisit plusieurs images (cadre orange, ✔), ou clic droit → « Choisir toutes les images affichées ». Clic droit → « Envoyer les N images choisies, l'une après l'autre » : elles partent à la suite, de la plus ancienne à la plus récente, dans le mode réglé (hybride compris), avec 3 s de pause entre deux images pour laisser répondre les stations, et en respectant « Attendre fréquence libre ». Le bouton STOP (ou l'annulation d'une attente) arrête la série.

## Version 1.98 — mode EasyPal : image Reed-Solomon reçue sans attendre

- Correction (signalée par F4GOP, image de F5TGB en RS4) : en mode EasyPal, une image protégée par Reed-Solomon (RS1 à RS4) n'était reconstruite qu'après réception du tout dernier segment, et seulement à partir de 63 % des segments. Si ce dernier segment était perdu, il fallait attendre l'émission suivante : EasyPal affichait l'image une minute plus tôt. Le nombre total de segments est maintenant lu dans l'en-tête, comme EasyPal, et l'image est reconstruite dès qu'il y a assez de segments (environ la moitié en RS4).
- Le panneau affiche le vrai nombre total de segments dès le début de la réception (avant : seulement ceux déjà vus), et un BSR demande aussi les segments de la fin qui manquent.

## Version 1.97 — disposition des fenêtres toujours gardée

- Correction (signalée par F1ABL) : la taille des zones (waterfall, liste des stations, historique, journal…) n'était enregistrée qu'en fermant HFImage par la croix. Un PC éteint ou redémarré avec HFImage ouvert la perdait. Elle est maintenant enregistrée dès qu'on lâche un séparateur, avec « Enregistrer les réglages », et quand Windows s'éteint.
- Rappel : pour agrandir le waterfall, tirez vers le bas le séparateur entre le waterfall et la liste « Stations / Rx Ok » ; la taille est gardée au prochain démarrage.

## Version 1.96 — hybride : retour d'EasyPal vers un mode DATAC

- Correction (signalée par VK6NJP) : en mode hybride, après avoir utilisé le mode EasyPal avec une image, repasser à un mode DATAC (DATAC1X…) avec la même image envoyait encore l'annonce EasyPal (HamDRM « EP E/16 ») au lieu de l'annonce HFImage. L'image est maintenant préparée à nouveau quand on change de mode, et l'annonce part dans le bon format. Rappel : en hybride, l'image passe par Internet ; la radio n'envoie qu'une courte annonce en DATAC3 (ou DATAC13 + DATAC0 en mode éclair), quel que soit le mode DATAC choisi.

## Version 1.95 — thèmes de fêtes et de saisons

- **Cinq nouvelles ambiances** du style Moderne (Réglages → Apparence → Style Moderne → Ambiance, idée de F4GOP) : **Halloween** (noir violacé et orange citrouille), **Noël** (vert sapin, rouge et doré), **Hiver** (bleu glacier), **Printemps** (vert tendre et rose), **Été** (sable et bleu mer). Seules les couleurs changent : rien de plus à charger, le waterfall et les couleurs d'état (émission, alertes) restent lisibles.
- Case **« Thème selon la saison (Halloween, Noël) »**, décochée par défaut : cochée, HFImage prend tout seul l'ambiance Halloween du 20 au 31 octobre et Noël du 1er décembre au 6 janvier ; le reste de l'année, il revient à votre choix habituel, sans toucher à vos réglages.

## Version 1.94 — mode DATA : le bouton « DATA auto » seulement

- Le mode DATA du poste se réglait à trois endroits qui se recouvraient (bouton « DATA auto », liste « Poste pas en DATA avant d'émettre », cadre « Mode » de la fenêtre Poste radio). Il ne reste que le **bouton « DATA auto »** (demande de F4GOP) : allumé, le poste passe en LSB-DATA / USB-DATA pour émettre puis revient en LSB / USB ; éteint, HFImage ne touche pas au mode du poste.
- Les anciens réglages sont repris : ceux à qui HFImage passait le poste en DATA (bouton, « Passer en DATA automatiquement », « Demander » ou « Mode : Data / Pkt ») ont le bouton allumé ; « Émettre sans rien dire » donne le bouton éteint. Chaque profil garde son propre bouton.

## Version 1.93 — sauvegarde / restauration ; texte du nettoyage plus clair

- **Sauvegarder / Restaurer** (menu Fichiers, idée de BH2RMX) : réglages (programme, profils, préréglages de poste, site web, sons begin/end), images et fichiers reçus, images envoyées, au choix, dans un seul fichier .zip. Sur le nouveau PC ou après une réinstallation de Windows, « Restaurer une sauvegarde… » remet tout en place, adapte les chemins (autre nom d'utilisateur) et redémarre HFImage. Les mots de passe FTP, chiffrés pour le compte Windows d'origine, sont à retaper sur un autre PC.
- Réglages → Dossier des images reçues : le texte sous « Effacer les images de plus de … jours » disait que les « fichiers reçus » n'étaient jamais touchés, ce qui laissait croire que les images reçues étaient gardées (BH2RMX). Il dit maintenant clairement que les dossiers par jour (images reçues et envoyées) plus anciens sont effacés, et ce qui ne l'est jamais.

## Version 1.92 — texte waterfall en LSB ; menu CAT

- **Texte waterfall en LSB** : le texte se lisait en miroir sur les cascades RF (SDR Console…) quand le poste était en LSB, le poste inversant le spectre audio (signalé par BH2RMX). Il est maintenant retourné automatiquement en LSB (mode lu par le CAT, sinon fréquence sous 10 MHz). Réglage « Sens » dans la fenêtre Texte waterfall : Auto, Normal (USB) ou Inversé (LSB).
- **Menu « CAT »** (comme MMSSTV, demande de BH2RMX) : vos propres commandes « Nom = commande » (texte Kenwood / Yaesu / Elecraft, hexadécimal Icom CI-V, plusieurs à la suite avec « | »), envoyées au poste en un clic par la liaison CAT d'HFImage (Kenwood en direct, Hamlib, CAT personnalisé). CAT → Modifier le menu….

## Version 1.91 — EZ Pix retiré

- Tout ce qui concernait EZ Pix (versions 1.84 à 1.90 : réception de la trame GMSK, liste EZPixOnAir, mode « EZ Pix » en émission) est retiré, à la demande de F4GOP : la recherche des images EZ Pix sur les sites des stations est trop lente et dépend de la liste de W3WVG, que seul EZ Pix peut tenir à jour. HFImage revient exactement à la version 1.83 (préréglages de poste, indicatifs bloqués, etc. restent en place) ; on continue avec les modes HFImage, EasyPal et l'hybride, qui fonctionnent bien.

## Version 1.90 — émission EZ Pix : indicatif bien lu

- Émission EZ Pix : « votre indicatif n'est pas dans la liste EZ Pix » alors qu'il y était (F4GOP). L'indicatif était lu dans la fenêtre depuis le fil d'émission ; il est maintenant pris dans l'image préparée. Si l'indicatif manque vraiment, le message indique l'indicatif cherché et le nombre de stations de la liste.

## Version 1.89 — émission EZ Pix

- **Mode « EZ Pix »** dans la liste des modes (onglet TX), à côté d'Auto, DATAC et EasyPal (demande de F4GOP et VK6NJP) : l'image est déposée dans « EZPix/image1 » sur votre site (serveur FTP du mode hybride, à la racine du compte), vérifiée à l'adresse de votre fiche EZ Pix (liste EZPixOnAir), puis le signal EZ Pix (5,4 s, GMSK 250 bauds) part avec le poste, le CAT, le PTT et le DATA auto d'HFImage. Les stations EZ Pix et HFImage la reçoivent. « Mode hybride » se coche tout seul (EZ Pix passe toujours par le site) ; « Répéter l'annonce » renvoie le signal.
- Votre indicatif doit être dans la liste EZPixOnAir (une fois EZ Pix lancé avec ce site) : sinon HFImage le dit et n'émet pas.

## Version 1.88 — EZ Pix : pas l'image d'une autre station

- Réception EZ Pix : au 2e essai de F4GOP, HFImage a pris l'image que SWL6NO avait déposée 67 s APRÈS le signal. HFImage garde maintenant l'image la plus récente déposée avant le signal ou dans les 25 s qui suivent (le temps que l'envoi FTP de l'expéditeur se termine) ; ce qui arrive plus tard vient d'autres stations. La recherche commence 30 s après le signal.

## Version 1.87 — EZ Pix : image chargée bien avant l'émission

- Réception EZ Pix : EZ Pix dépose l'image dès qu'on la charge, parfois bien avant d'émettre ; HFImage ne la cherchait que dans les 5 minutes avant le signal et ne trouvait rien (essai de F4GOP). L'image peut maintenant avoir été déposée jusqu'à 1 h avant le signal ; la plus proche du signal est retenue.
- Si rien n'est trouvé, le journal indique combien de sites ont été regardés et l'image EZ Pix la plus récente vue, pour comprendre pourquoi.

## Version 1.86 — EZ Pix : l'image de l'expéditeur

- Réception EZ Pix : l'image envoyée par F4GOP était remplacée par celle d'une autre station (JA6EID). L'« image1 » à la racine d'un site est souvent la dernière image REÇUE par cette station (Digi-Sites) : HFImage ne regarde plus que « EZPix/image1 », l'endroit où EZ Pix dépose l'image qu'il envoie.
- EZ Pix dépose son image avant, pendant ou juste après le signal : HFImage attend jusqu'à 1 min 30 et garde l'image déposée le plus près du moment du signal. Le journal indique l'écart (ex. « +3 s » : déposée 3 s après le signal).

## Version 1.85 — EZ Pix : la bonne image

- Réception EZ Pix : HFImage affichait toujours la même (ancienne) image (essai de F4GOP). Deux corrections : une station peut avoir plusieurs sites dans la liste EZPixOnAir (F4GOP : qsl.net/f0gop et qsl.net/f4gop) et tous sont maintenant regardés ; l'image est cherchée dans « EZPix/image1 » et aussi à la racine du site (« image1 »).
- Seules les images déposées avant le signal sont retenues : une station qui a reçu l'image et la redépose ensuite sur son site (Digi-Sites) n'est pas prise pour l'expéditeur.

## Version 1.84 — réception EZ Pix (essai)

- **Réception des images EZ Pix** (programme de W3WVG, SK) : HFImage reconnaît le signal GMSK d'EZ Pix (250 bauds, 1 500 Hz, toujours identique, relevé sur des émissions réelles), lit la liste publique des stations EZ Pix (EZPixOnAir), télécharge l'image « EZPix/image1 » la plus récente et l'affiche avec l'indicatif. Détecteur très léger (moins de 0,2 % du processeur), aucune fausse alerte sur les modes HFImage. Rien n'est écrit sur le serveur de W3WVG. Demande de VK6NJP ; l'émission EZ Pix viendra après les essais de réception.

## Version 1.83 — préréglages de poste

- **Préréglages** dans la fenêtre Poste radio (comme EasyPal, demande de VK6NJP) : « Enregistrer sous… » garde tout le réglage du poste (modèle, port, vitesse, PTT, CI-V, mode DATA, partage…) avec les cartes son et le niveau d'émission ; choisir un préréglage dans la liste puis OK passe d'un poste à l'autre en une fois (FT-857D, IC-7300, IC-9700…). « Supprimer » l'efface.

## Version 1.82 — indicatifs bloqués ; corrections signalées par BH2RMX

- **Indicatifs bloqués** (Réglages → Mode hybride) : les images des indicatifs de la liste ne sont ni affichées, ni enregistrées, ni téléchargées en hybride (HFImage, éclair, EasyPal) ; F4ABC bloque aussi F4ABC/P. Une ligne dans le journal signale l'image ignorée (demande de BH2RMX).
- Bouton **WAV…** en mode EasyPal : il ne faisait rien ; il enregistre maintenant le vrai signal EasyPal (48 kHz).
- Cascade : le nom du mode reçu (« EasyPal B 2,4 ») était coupé au bord droit ; il passe à gauche du trait quand la place manque.
- Bulles d'aide : elles restent dans l'écran (plein écran, boutons près du bord droit ou du bas).

## Version 1.81 — mode EasyPal : fichier original trop long

- Mode EasyPal avec le format « original » : la photo partait telle quelle, sans tenir compte de la durée choisie (48 min en mode E / QAM4 / RS4 ; on croyait que rien ne partait — essais de VK6ATI). Si le fichier original ne tient pas dans la durée, HFImage refuse maintenant comme dans les autres modes et indique la durée minimale, ou de choisir avif / jpeg pour réduire l'image.
- Traduction : un message sur deux lignes (durée trop courte) n'était traduit qu'à moitié ; corrigé.

## Version 1.80 — russe : nouveaux textes de Yuri

- Traduction russe des 7 textes ajoutés depuis la dernière traduction (site web sur un autre serveur FTP, test du serveur, réponse du poste à la lecture de fréquence), par Yuri.

## Version 1.79 — S-mètre du TS-890

- S-mètre : le TS-890 refuse la commande « SM0; » (il attend « SM; ») ; le S-mètre apparaissait puis laissait aussitôt la place à la fréquence (signalé par F4GOP). HFImage essaie maintenant les deux commandes et garde celle à laquelle le poste répond. Si le S-mètre reste illisible, la réponse du poste est notée dans le journal.

## Version 1.78 — S-mètre du poste ; russe : corrections de Yuri

- **S-mètre du poste** dans le cadre de la station, à droite de l'indicatif, à la place de la fréquence qui apparaissait deux fois (elle reste en haut de la fenêtre, avec maintenant la bande : « 7.058 MHz · LSB-DATA1 · 40 m »). Lu par CAT avec la fréquence (une petite question de plus au poste), en réception seulement : figé et grisé pendant l'émission ; redessiné seulement quand il change. Kenwood en direct (SM0), postes Hamlib (Icom, Yaesu…) et Hamlib NET rigctl. Si le poste ne le donne pas, la fréquence reste affichée à sa place. Case **« Afficher le S-mètre du poste »** dans Poste radio (décochée : rien de plus n'est demandé au poste). Un clic sur le S-mètre ouvre le menu des fréquences, comme avant.
- Traduction russe mise à jour par Yuri (bouton d'accord « TUNE ТХ », « Инфо моей станции », « Быстрый (9 с) », etc.).

## Version 1.77 — Hamlib NET rigctl : « RPRT -1 » au démarrage

- « Hamlib NET rigctl » : certains rigctld répondent « RPRT -1 » à la lecture de fréquence tant qu'aucun logiciel ne leur a demandé le VFO (la fréquence se lisait dès qu'un autre logiciel s'était connecté — signalé par F4EEI). HFImage fait maintenant comme ces logiciels : il demande le VFO (puis l'état du poste) une fois, et relit la fréquence.

## Version 1.76 — site web sur un autre serveur FTP

- **Site web / Digi-Sites** : nouvelle case **« Autre serveur FTP pour le site »** (serveur, port, identifiant, mot de passe, FTPS). Les images reçues partent alors sur ce serveur (le mur d'un club, par exemple), comme le « FTP Upload » d'EasyPal, pendant que le mode hybride reste sur son serveur (demande de VK6NJP). Case décochée : rien ne change. Nouveau bouton **« Tester le serveur »**.
- Russe : les textes sur plusieurs lignes s'affichaient avec des « <br> » ; corrigé.

## Version 1.75 — Hamlib NET rigctl : mode VFO et diagnostic

- « Hamlib NET rigctl » : un rigctld lancé avec l'option **--vfo** (-o) attend le VFO dans chaque commande (« f currVFO ») ; HFImage le demande à rigctld (« \chk_vfo ») et s'y adapte. Sans ça, la fréquence n'était pas lue.
- Fréquence non lue : la réponse exacte de rigctld est maintenant affichée (Tester le CAT, journal « Liaison CAT perdue … (réponse : …) »), pour trouver la cause plus vite.

## Version 1.74 — interface en russe (Русский)

- Nouvelle langue : **russe** (Русский), dans Réglages → Langue, choisie automatiquement sur un Windows en russe. Traduction de **Yuri** — merci ! Les textes encore sans traduction s'affichent en anglais.
- Grille des 16 boutons de gauche : libellés courts en russe quand le mot ne tient pas dans le bouton (« Повтор », « Текст », « Журнал », « Изобр. »).

## Version 1.73 — Hamlib NET rigctl sous Linux : fréquence lue

- Poste « Hamlib NET rigctl » (un rigctld déjà lancé, 127.0.0.1:4532) : avec certaines versions de Hamlib (celles de distributions Linux), rigctld répond à la lecture de fréquence par la fréquence **et** le VFO ; toutes les réponses suivantes étaient alors décalées d'une ligne : fréquence non lue (« Hamlib NET rigctl : ? »), mode faux, alors que le PTT marchait (signalé par F4EEI). Les lignes en trop sont maintenant ignorées.

## Version 1.72 — mode choisi à la main gardé

- « Passer en émission sur le mode reçu » : un mode **choisi à la main** dans l'onglet TX (par exemple « Auto ») est maintenant **gardé 10 minutes**, même si d'autres images EasyPal arrivent entre-temps (demande de G0GOO : sur 7,058 MHz, chaque image EasyPal reçue remettait l'émission en EasyPal). Pour choisir toujours soi-même : décocher l'option (onglet Stations).

## Version 1.71 — interface en chinois (中文)

- Nouvelle langue : **chinois simplifié** (中文), dans Réglages → Langue, choisie automatiquement sur un Windows en chinois. Traduction de **Yang BH2RMX**, avec **BD4QXR** — merci à eux ! Les textes encore sans traduction s'affichent en anglais.
- En chinois, les textes dessinés dans les images (carte QSL, carte des stations, bulles, texte dans le waterfall) utilisent une police qui a les caractères chinois (Microsoft YaHei sous Windows ; Noto CJK ou WenQuanYi sous Linux).

## Version 1.70 — soutenir HFImage

- Menu **Infos → « Soutenir HFImage (don)… »** : ouvre la page PayPal de F4GOP (paypal.me/F4GOP) dans le navigateur. HFImage reste gratuit ; rien ne s'affiche tout seul.

## Version 1.69 — logo encore plus petit

- Image TX : un logo (ou une image incrustée) se réduit maintenant jusqu'à **4 %** de la largeur de l'image, au lieu de 10 % (demande de M7WUV) : sur une grande photo, le logo peut rester discret. Molette sur le logo, ou réglage « Libre (molette) ».

## Version 1.68 — carte QSL : textes déplacés à la souris

- **IMG/QSL** : dans l'aperçu de la carte, les **textes se déplacent à la souris** : indicatif, locator (avec « HFImage »), correspondant (« To : »), ligne date / fréquence / report, message. Cadre jaune au survol, la carte se redessine pendant le déplacement ; les places sont **gardées** pour les cartes suivantes (en proportion de la carte, quelle que soit la photo de fond). Bouton **« Textes à leur place d'origine »** ; « Style d'origine » remet aussi les textes en place. Les bandeaux ne bougent pas.

## Version 1.67 — coller une image dans l'onglet TX

- **Coller une image** (demande de G0GOO) : une image copiée dans le navigateur (clic droit → « Copier l'image »), une capture d'écran ou un fichier image copié dans l'Explorateur se colle dans l'onglet TX par **Ctrl+V**, par le clic droit sur l'image TX → **« Coller l'image »**, ou par le menu **Images**. L'image collée est enregistrée en PNG dans le dossier « collées » des images. Dans une case de texte, Ctrl+V colle toujours le texte.

## Version 1.66 — logo incrusté gardé au redémarrage

- Image TX : le **logo** et les autres **images du PC** incrustés (avec leur place, taille, rotation, inclinaison, forme, opacité) **restent en place** à la fermeture du programme : plus besoin de les remettre à chaque démarrage (demande de F4EEH). Les images reçues d'un correspondant, propres à chaque QSO, ne sont pas gardées. Si le fichier du logo a été déplacé ou effacé, il est simplement ignoré.

## Version 1.65 — partage du poste avec WSJT-X / logger ; « en émission » fiable

- **Partager le poste avec d'autres logiciels** (Réglages → Poste radio) : un port COM ne sert qu'à un seul programme à la fois. Case cochée, HFImage garde le port du poste et l'ouvre aux autres logiciels du PC : dans WSJT-X, JTDX ou le logger, choisir le poste **« Hamlib NET rigctl »**, serveur **127.0.0.1:4532**. Tous lisent et changent la fréquence et passent en émission en même temps. Lancer HFImage en premier. Pour les postes de la liste Hamlib et les Kenwood (modèle exact ; ils passent alors par Hamlib) ; le port peut être changé.
- Liste des stations : le « * » (en émission) ne s'affiche que si la station a donné de ses nouvelles depuis moins de 90 s (une station qui émet republie son état chaque minute) ; un état « en émission » oublié disparaît tout seul.
- Présence Internet : l'heure prise en compte est celle de **ce PC** (heure de réception), plus celle du PC de l'autre station : une station dont l'horloge retarde de plus de 5 min apparaît tout de suite, et une station dont l'horloge avance disparaît bien quand elle n'est plus en ligne.

## Version 1.64 — mises à jour : erreur de certificat ; FT-991A dans la liste

- **Recherche des mises à jour** : sur certains PC, Windows n'a pas encore le certificat racine dont GitHub a besoin (il ne le télécharge qu'à la première visite du site dans un navigateur) et HFImage affichait « CERTIFICATE_VERIFY_FAILED ». HFImage embarque maintenant la liste de certificats de Mozilla (certifi), utilisée **en plus** de ceux de Windows, avec une vérification toujours complète. Vaut aussi pour l'installation de Hamlib, la traduction des messages, les images du mode hybride et les sites des stations. Si l'erreur persiste (date du PC fausse, antivirus qui analyse le HTTPS), le message l'explique clairement.
- Liste des postes : les postes pilotés par la même entrée Hamlib que leur version de base sont affichés ensemble : **Yaesu FT-991 / FT-991A**, FT-817 / FT-817ND, FT-857 / FT-857D, FT-897 / FT-897D, FT-891 / FT-891D, FT-2000 / FT-2000D, FTDX-3000 / FTDX-3000D. Taper « 991A » dans Rechercher trouve le poste.

## Version 1.63 — style Moderne : ambiance « Personnalisée »

- Réglages → Apparence → Style **Moderne** : nouvelle ambiance **Personnalisée**, avec un bouton **Couleur…** à côté de l'ambiance. On choisit **une seule couleur** et HFImage en tire toute la palette : barre du haut, bandeaux et barre d'état dans cette couleur, fonds très clairs de la même teinte, bouton « Émettre », onglets et jauges dans une version plus foncée, texte noir ou blanc selon ce qui se lit le mieux. Les couleurs d'état (attente orange, émission rouge, reports) ne changent pas. La couleur est gardée d'un lancement à l'autre.

## Version 1.62 — liste des postes rangée

- Fenêtre « Poste radio » : la liste des postes est rangée **par fabricant** (ordre alphabétique, chaque marque en un seul groupe) puis **par modèle** dans l'ordre naturel (TS-480, TS-590, TS-890S, TS-990S, TS-2000 ; IC-705, IC-7300, IC-7300MK2, IC-7610…). Avant, elle suivait les numéros de Hamlib et plusieurs postes étaient hors de leur groupe (Kenwood, Icom, Yaesu, Elecraft, Xiegu…).

## Version 1.61 — DATA auto : retour en LSB vérifié

- **DATA auto** : à la fin de l'image, HFImage attend que le poste soit repassé en réception, remet LSB / USB, **relit le mode** pour vérifier et recommence jusqu'à 3 fois si le poste n'a pas pris la commande. Le journal dit « retour en LSB » ou, en cas d'échec, le mode lu.
- Kenwood en direct : un poste réglé en « AI » (informations automatiques) envoie des messages qu'on ne lui a pas demandés (RX0;, FA…;) ; HFImage pouvait les prendre pour la réponse à sa question (mode, fréquence). Il garde maintenant la bonne réponse.

## Version 1.60 — Kenwood TS-890 : bouton « DATA auto » et passage en DATA

- **TS-890** : le changement de mode passe maintenant par la commande SF (fréquence et mode d'un coup, comme Hamlib et WSJT-X) au lieu de « LSB puis DATA ». Le passage en LSB-DATA / USB-DATA et le retour en LSB / USB marchent avec le bouton **DATA auto**, le réglage « Poste pas en DATA avant d'émettre » et le changement de fréquence.
- **DATA auto** : si la vérification du passage en DATA échoue, le poste est quand même remis en LSB / USB à la fin de l'émission (il pouvait rester en DATA).

## Version 1.59 — vérification : ports COM, Icom (IC-7300MK2, IC-7610), bouton « DATA auto »

**Nouveau**
- Bouton **DATA auto** (onglet TX, à côté de « Émettre ») : allumé, le poste passe de **LSB à LSB-DATA** (ou USB à USB-DATA) au moment d'envoyer l'image, puis **revient tout seul en LSB** (ou USB) à la fin ou si l'on arrête l'émission — pour commenter l'image au micro aussitôt après. Kenwood, Icom et autres par Hamlib, FLRig, OmniRig, TCI ; réglage gardé d'un lancement à l'autre.

**Icom**
- **IC-7300MK2** ajouté : Hamlib passe en **4.7.2** (mise à jour proposée dans la fenêtre « Poste radio » à ceux qui ont l'ancienne). Avant, un MK2 réglé en « IC-7300 » ne répondait pas (adresse CI-V B6h au lieu de 94h). Avec un Hamlib plus ancien (Linux, WSJT-X), le MK2 est piloté comme un IC-7300 à l'adresse B6h.
- Nouvelle case **Adresse CI-V (Icom)** (vide = celle du modèle), pour les postes dont l'adresse a été changée.
- Poste qui ne répond pas : message avec l'adresse CI-V attendue, le réglage « CI-V USB Port » et le conseil d'essayer l'autre port COM (IC-7610, IC-7300MK2…).

**Corrections**
- Poste pas en DATA : le **premier clic sur « Émettre » ne faisait rien** (erreur interne après le passage en DATA) ; le réglage « Mode : USB / Data » donnait aussi un faux compte rendu. Corrigé.
- PTT par **RTS / DTR sur le port du CAT** (Kenwood en direct, commandes personnalisées) : la ligne montait à l'ouverture du port et le poste **passait en émission au lancement**. Elle reste maintenant basse ; le port d'une interface PTT séparée s'ouvre aussi lignes basses.
- Hamlib : forcer la ligne DTR / RTS qui sert au PTT (ou RTS avec le contrôle de flux matériel) **empêchait rigctld de démarrer**. Corrigé.
- Ports **COM13, COM113…** : un port absent était annoncé « déjà utilisé par un autre programme ».
- **Pendant l'émission**, la fréquence n'est plus relue : une erreur de lecture (HF qui remonte dans le câble USB) coupait la liaison CAT et le poste pouvait **rester en émission**. Le retour en réception est répété 3 fois, avec une alerte s'il échoue.
- Poste qui ne répond pas : la fenêtre ne se **fige** plus 8 à 15 s à chaque clic sur « Émettre », et une émission avec PTT RTS / DTR n’**attend** plus 8 s la liaison CAT.
- Fenêtre « Poste radio » : les ports COM sont listés **avec leur description** (ex. « COM5 — Silicon Labs … Enhanced »), pour choisir le bon quand le poste en crée deux.

## Version 1.58 — style Moderne : boutons de gauche compacts

- Style Moderne : les 16 boutons de gauche redeviennent **compacts**, plats et **sans icône** (aussi peu hauts qu'en style Classique), pour laisser toute sa place au waterfall. ÉMISSION reste dans la couleur d'accent, et les couleurs d'état (actif, attente, émission) sont gardées.

## Version 1.57 — style Moderne : cartes, jauges, listes colorées (étape 3)

- Style Moderne : la colonne de gauche est présentée en **cartes** (bordure fine, marges) ; jauges **RX / SNR arrondies** dans la couleur d'accent ; voyants sans contour.
- Liste des stations : **●** devant les stations en ligne, **○** devant celles entendues seulement par radio.
- **Rx Ok** : chaque report est **coloré** selon sa valeur, avec les mêmes couleurs que la légende de la carte (vert foncé +5 dB et plus, vert clair, orange, rouge).
- Style Classique : inchangé (vérifié au pixel près).

## Version 1.56 — style Moderne : tuiles avec icônes (étape 2)

- Style Moderne : les 16 boutons de gauche deviennent des **tuiles avec une icône** au-dessus du texte (émission, relecture, FIX, BSR, accord, ID, texte, WAVE, écoute, texte inclus, log, QSL, image, hybride, réglages, dossier). La tuile **ÉMISSION** est dans la couleur d'accent ; une tuile active (Écoute, Hybride…) prend la couleur d'accent, l'attente est en orange et l'émission en rouge, icône comprise.
- Style Classique : boutons inchangés.

## Version 1.55 — style Moderne : ambiance « Vert EasyPal »

- Style Moderne : nouvelle ambiance **« Vert EasyPal »**, le vert vif d'EasyPal (barre du haut, bandeaux, barre d'état) et le vert clair, en version plate et moderne. C'est l'ambiance proposée par défaut quand on choisit le style Moderne ; Sombre, Clair et Vert radio restent au choix.

## Version 1.54 — style Moderne (étape 1 de la refonte)

- Réglages → Apparence → **Style** : **Classique (EasyPal)** (le look d'origine, par défaut) ou **Moderne**, avec trois **ambiances** : **Sombre**, **Clair**, **Vert radio**. Passage de l'un à l'autre à tout moment, sans redémarrer ; le style Classique revient exactement comme avant.
- Style Moderne : tout plat (plus de relief 3D sur les boutons, cadres, listes, journal), une couleur d'accent, police moderne (Segoe UI sous Windows), onglets RX / TX / Stations / Galerie en pastilles, listes et cases sobres, bouton **▶ Émettre** mis en valeur, boutons de la grille colorés selon leur état (actif, attente, émission).
- Nouvelle **barre du haut** (style Moderne) : indicatif, prénom et locator, **fréquence en grand** (clic : menu des fréquences), **état** (Réception, Attente, Émission), **stations en ligne** (clic : carte) et heure UTC.

## Version 1.53 — clic sur l'image TX : ouvrir une image comme avant

- Un clic sur l'image TX **à côté des textes et logos** ouvre de nouveau directement le choix d'une image, comme avant la 1.52. Un clic **sur** un texte ou un logo le sélectionne ; si un élément est sélectionné, le premier clic à côté enlève seulement la sélection.

## Version 1.52 — textes et logos directement sur l'image TX (demande de RK1AT)

- Édition directe sur l'image de l'onglet TX, comme dans le « GMSK controller » de JQ1HDR : **clic droit** → « Ajouter un texte… » (avec les phrases toutes prêtes), « Ajouter un logo / une image du PC… » (un PNG transparent devient un logo), « Ajouter l'image d'un correspondant ». **Clic** pour sélectionner (cadre jaune), **glisser** pour déplacer, **molette** pour agrandir / réduire, **Maj + molette** pour tourner un logo, **double-clic** pour modifier un texte, **Suppr** pour enlever. Le clic droit sur l'élément choisi donne aussi style, couleurs, forme, légende, « Remettre droit ». L'aperçu suit la souris ; l'image à émettre est recalculée au relâchement.
- Une fois une image ouverte, un clic sur l'image TX sélectionne au lieu d'ouvrir une autre image (bouton « Ouvrir une image… », glisser-déposer ou clic droit → « Ouvrir une autre image… »). Les fenêtres « Bulles… » et « Image du correspondant… » restent pour les réglages fins.
- La taille d'un texte peut maintenant se régler finement (molette), au-delà de Petite / Moyenne / Grande.

## Version 1.51 — grande photo en AVIF (mode hybride) préparée 5 fois plus vite

- Mode hybride avec le format **avif** (ou webp) et une grande photo : la meilleure qualité est cherchée sur un **échantillon** de la photo, puis la photo entière n'est compressée qu'une fois (au lieu d'une quinzaine de fois, quelques secondes chacune). Photo de téléphone de 12 Mpx en « originale / 3000 ko » : **environ 50 s → 10 s** sur la machine d'essai.
- Sous l'image, un conseil s'affiche dans ce cas : « AVIF sur une grande photo : choisissez jpg ou original pour une image prête tout de suite. »

## Version 1.50 — forme des images incrustées

- Fenêtre « Image du correspondant » : liste **« Forme »** pour chaque image incrustée : **Rectangle** (comme avant, par défaut), **Coins arrondis**, **Rond** (centre carré de l'image, comme un médaillon) ou **Ovale**. Le cadre blanc et l'ombre suivent la forme ; pour le rond et l'ovale, la légende est dans une pastille sous l'image. La forme découpe aussi un logo, et marche avec la rotation et la perspective. Retenue pour chaque emplacement.

## Version 1.49 — logo PNG transparent, hauteur des bandeaux de la carte QSL (demandes de RK1AT)

- Fenêtre « Image du correspondant » : case **« Logo (sans cadre, transparence gardée) »** pour chaque image incrustée : l'image est posée directement sur la photo, sans cadre, ombre ni légende, et le **fond transparent d'un PNG est gardé**. Cochée d'office quand on choisit un PNG à fond transparent avec « Image du PC… ». Réglette **Opacité** (20 à 100 %) pour un logo discret ; position, taille, rotation et perspective comme pour les autres images.
- Carte QSL : réglettes **« Hauteur du bandeau du haut »** et **« Hauteur du bandeau du bas »** (50 à 150 %) ; le texte suit la hauteur choisie (la ligne date / fréquence / report reste dans la carte). Réglage retenu avec le style.

## Version 1.48 — incruster une image du PC, légende libre

- Fenêtre « Image du correspondant » : bouton **« Image du PC… »** pour incruster n'importe quelle image de l'ordinateur (photo, logo, carte QSL… en JPEG, PNG, GIF, BMP, WebP, AVIF) dans l'image à émettre, avec les mêmes réglages que les images reçues (position, taille, souris, rotation, perspective). Une photo de téléphone est remise droite. Les 10 dernières images du PC restent proposées dans la liste (📁).
- Champ **« Légende »** : le texte de votre choix sous l'image incrustée. Vide : « de F4EMK — +12 dB » pour une image reçue, pas de légende pour une image du PC.
- La fenêtre s'ouvre maintenant même sans image reçue (pour incruster une image du PC).

## Version 1.47 — logo d'hommage à VK4AES

- Un clic sur « **En hommage à VK4AES** » (barre du bas, à côté du drapeau australien) ouvre maintenant une fenêtre avec le **logo d'hommage à Erik Sundstrup VK4AES** dessiné par Denis F4GOP, et la dédicace.

## Version 1.46 — images des correspondants tournées / en perspective (demande de M7WUV)

- Fenêtre « Image du correspondant » : pour chaque image incrustée, réglettes **Rotation** (−45° à +45°, ou **Maj + molette** sur l'image) et **Perspective** (l'image « penche » vers la gauche ou la droite, effet 3D). Le cadre et la légende tournent avec l'image ; les coins qui dépassent laissent voir la photo de fond, avec l'ombre. Bouton **« Remettre droit »**. Réglages retenus pour chaque emplacement.

## Version 1.45 — phrases toutes prêtes pour les bulles (demande de M7WUV)

- Fenêtre des bulles : bouton **« Phrases ▾ »** avec des phrases toutes prêtes (« Bonjour de {MOI} », « Merci pour l'image ! 73 de {MOI} », « Image bien reçue 5/5 »…), dans la langue du programme, à mettre dans la bulle d'un clic. **{MOI}**, **{PRENOM}** et **{LOC}** (ou {CALL}, {NAME}, {LOC}) sont remplacés par l'indicatif, le prénom et le locator.
- « **Enregistrer cette phrase** » ajoute le texte de la bulle à la liste ; « **Modifier la liste…** » pour retoucher, supprimer ou réordonner les phrases (une par ligne), avec « Liste d'origine ».
- Une nouvelle bulle reprend le **style, la taille et les couleurs de la dernière utilisée**, même sur une autre image et après avoir relancé le programme.

## Version 1.44 — image hybride préparée plus vite

- Ouvrir une grande photo pour l'émettre en mode hybride (HFImage ou EasyPal) est **2 à 3 fois plus rapide** quand elle doit être recompressée en JPEG (bandeau « Infos de ma station », bulles, rotation, taille maximale…) : la meilleure qualité est d'abord cherchée sur un échantillon de la photo, puis confirmée sur la photo entière (2 compressions au lieu d'une dizaine). L'image obtenue est exactement la même.

## Version 1.43 — listes Stations et Rx Ok : début des indicatifs toujours visible

- Correction (1.40) : la liste des stations pouvait rester décalée d'un caractère vers la droite (« 4VD274 » au lieu de « 14VD274 ») après un geste horizontal de la molette ou du pavé tactile. Le défilement horizontal des listes Stations et Rx Ok est maintenant bloqué : elles s'affichent toujours depuis le début de la ligne.

## Version 1.42 — mises à jour : secours quand GitHub limite les vérifications

- Quand GitHub refuse la vérification des mises à jour (« HTTP Error 403: rate limit exceeded » : 60 questions par heure au plus pour une même connexion Internet), HFImage lit la page « dernière version » du site GitHub, qui n'a pas cette limite, et trouve quand même la nouvelle version et son fichier (toujours sur la page officielle du projet ; taille vérifiée).
- Si tout échoue, un message clair et traduit : « GitHub limite le nombre de vérifications : réessayez dans une heure. »

## Version 1.41 — bulles sur un GIF animé reçu

- Répondre avec un **GIF animé** reçu (par exemple une image avec des émoticônes animées, « Renvoyer cette image ») en y ajoutant une **bulle** : la bulle est maintenant **dessinée sur chaque image du GIF** et l'animation d'origine est gardée. Avant, le GIF repartait tel quel, sans la bulle.
- Si la nouvelle bulle a elle aussi des émoticônes animées, elles bougent en même temps. Le GIF est réduit si besoin pour respecter la taille maximale réglée.

## Version 1.40 — listes Stations et Rx Ok stables (demande de SWLPete)

- Les listes **Stations** et **Rx Ok** ne « sautent » plus à chaque nouvelle information (station qui se connecte, change de fréquence, passe en émission…) : elles restent à l'endroit où on les a fait défiler, la station sélectionnée le reste, et rien n'est réécrit quand rien n'a changé (plus de clignotement). Seules les lignes qui changent sont mises à jour ; une station qui arrive s'insère à sa place alphabétique sans décaler la partie de la liste qu'on regarde.

## Version 1.39 — carte des stations : « Copier la carte », étiquettes plus lisibles

- Carte des stations : nouveau bouton **« Copier la carte »**. La carte affichée (avec la mention du fond de carte) part dans le presse-papiers, à coller avec **Ctrl+V** dans Teams, un forum, Facebook, un e-mail…
- Carte plus lisible quand les stations sont serrées (Angleterre, par exemple) : les **noms de villes et de pays** qui tomberaient sous un indicatif ou un point de station **ne sont plus écrits**, et les étiquettes des stations gardent un peu d'espace entre elles.

## Version 1.38 — copier une image dans le presse-papiers (VK6ATI)

- Galerie, clic droit sur une image : **« Copier l'image »**. Il suffit ensuite de la coller (**Ctrl+V**) dans MS Teams, un e-mail, WhatsApp, Word, Paint… par exemple pour une station qui ne l'a pas décodée. L'image est copiée en pleine qualité (PNG).
- Onglet RX, clic droit sur la grande image : « Copier l'image » et « Revenir à l'image entière » (après un zoom).
- Un GIF animé est copié comme image fixe (le presse-papiers ne garde pas l'animation). Sous Linux, la copie utilise xclip (`sudo apt install xclip`).

## Version 1.37 — commandes CAT personnalisées : changement de fréquence Icom (VK6NJP)

- Commandes CAT personnalisées avec un poste **Icom** (commandes CI-V « FEFE94E0… ») : HFImage trouve l'adresse du poste dans les commandes et **change la fréquence** quand on choisit une fréquence dans le menu (commande Icom standard) ; le mode du poste (LSB / USB, DATA) n'est pas touché. La fréquence choisie s'affiche dans le panneau.
- Avec d'autres postes en commandes personnalisées : plus de fenêtre d'erreur, un message dans le journal invite à changer la fréquence sur le poste.
- Les messages « ce pilote ne change pas la fréquence », etc. sont traduits.

## Version 1.36 — commandes CAT personnalisées : départ / sortie à chaque émission (VK6NJP)

- Commandes CAT personnalisées : comme dans EasyPal, les **chaînes de départ** partent maintenant **avant chaque émission** (avant PTT marche) et les **chaînes de sortie après** (après PTT arrêt), quelle que soit la méthode PTT. Pratique pour passer le poste en DATA ou changer le gain micro le temps de l'émission, puis tout remettre comme avant.
- Nouveau choix dans la fenêtre Radio : « Départ / Sortie : à chaque émission (comme EasyPal) » (par défaut) ou « au lancement et à la fermeture du programme » (l'ancien fonctionnement).

## Version 1.35 — commandes CAT personnalisées : plusieurs à la suite (VK6NJP)

- Commandes CAT personnalisées : une case peut contenir **plusieurs commandes à la suite**, écrites comme dans EasyPal (`\$FEFE94E0…FD\$FEFE94E0…FD\`). Elles sont envoyées l'une après l'autre, avec le délai réglé entre chacune. Avant, une case contenant plusieurs commandes était envoyée comme du texte et le poste ne la comprenait pas.

## Version 1.34 — texte libre sur l'image, dossier « envoyees » allégé (demandes de RK1AT)

- Bulles de texte : nouveau style **« Texte seul (sans bulle) »** : le texte est écrit directement sur l'image, bordé d'un contour (couleur « Fond ») pour rester lisible sur n'importe quelle photo ; blanc bordé de noir par défaut. Il se déplace à la souris, sur une ou plusieurs lignes, avec émoticônes (même animées).
- Dossier **« envoyees »** : une image renvoyée à l'identique n'est plus recopiée (elle remonte simplement en tête de la galerie). Nouveau réglage (Réglages → Dossier des images reçues) **« Images envoyées gardées »** : toutes (comme avant), les 20 dernières, ou **la dernière seulement** ; les plus anciennes sont effacées de ce dossier seulement (les images reçues ne sont jamais touchées).

## Version 1.33 — hommage à VK4AES

- Dans la barre du bas de la fenêtre principale, à gauche de l'horloge : un petit **drapeau australien** et « **En hommage à VK4AES** », pour Erik Sundstrup VK4AES (SK), créateur d'EasyPal, à qui HFImage est dédié. Un clic affiche la dédicace. Traduit dans les 5 langues ; le drapeau est dessiné par le programme.

## Version 1.32 — émoticônes animées dans les bulles

- Bulles de texte : nouvelle case **« Émoticônes animées (mode hybride : GIF animé) »**. Les émoticônes de la bulle bougent : le cœur bat, la main salue, le pouce se balance, l'étoile et le soleil tournent, le sourire fait un clin d'œil, la flamme danse, l'éclair clignote… L'aperçu de la fenêtre des bulles les montre en mouvement.
- En **mode hybride**, l'image part alors en **GIF animé** (12 images, environ 1 s, en boucle), que les stations HFImage voient bouger. Une photo y perd un peu en finesse (256 couleurs) ; la largeur est limitée à 800 px par défaut (réglage hybride « largeur max » sinon) et le GIF respecte la taille max des GIF animés. En **radio seule**, les émoticônes restent fixes.
- Les animations sont calculées par HFImage à partir des émoticônes Twemoji déjà présentes (même licence CC-BY 4.0) : rien de plus à télécharger.

## Version 1.31 — carte des stations plus lisible

- **Couleur selon le report** : le trait et le cadre de chaque station qui a reçu votre image ont la couleur de son report (vert foncé : +5 dB et plus, vert clair : 0 à +4, orange : -10 à -1, rouge : moins de -10 dB), avec une légende ; le report est écrit à côté de l'indicatif (« F6GIA +8 »).
- **Étiquettes rangées** : chacune près de son point, du côté où il y a de la place, avec un petit trait de rappel si elle doit s'écarter ; elles ne se chevauchent plus. Traits plus fins.
- **Souris sur une station** : une bulle donne prénom, locator, distance, direction, report et heure.
- **Bouton « Tout voir »** : cadre la carte sur toutes les stations. La barre du haut n'est plus coupée ; en bas : nombre de stations, la plus lointaine et l'aide souris.

## Version 1.30 — « Répondre » met toujours l'indicatif du correspondant

- Fenêtre des messages reçus, **Répondre…** : le message commence toujours par « F4EEH de F4GOP : », curseur juste après. Avant, rien n'était écrit si la case contenait encore le message envoyé précédemment. Si un message est en cours d'écriture (pas encore envoyé), le programme demande avant de le remplacer.
- Toujours le bon indicatif : le vôtre sans le prénom, celui du correspondant complet (même coupé par la radio ou suivi d'un prénom) ; expéditeur inconnu : « de F4GOP : ».

## Version 1.29 — SunSDR / ExpertSDR par TCI (demande de F4FRC, radio-club F8KLY)

- Nouveau choix **« SunSDR / ExpertSDR (TCI) »** dans Réglages → Poste radio… : HFImage parle directement à ExpertSDR par le **TCI** (réseau, port 40001), sans RadioSync ni port COM virtuel. Fréquence et mode lus en direct (ExpertSDR prévient de chaque changement), PTT par CAT, changement de fréquence (bouton Fréquence ▾), passage automatique en DIGL / DIGU avant d'émettre.
- Le son passe, comme avant, par les câbles audio virtuels (VAC) d'ExpertSDR. Dans ExpertSDR : Options → TCI, activer le serveur (port 40001). Marche aussi avec les autres logiciels SDR qui parlent TCI.

## Version 1.28 — Sites des stations (remplace Digi-Sites)

- Nouvelle fenêtre **Sites des stations** (Images → Sites des stations…, aussi dans Action et par clic droit sur la liste des stations) : comme Digi-Sites, qui n'est plus entretenu depuis le décès de W3WV, une vignette par station avec la **dernière image qu'elle a reçue** (son image1), l'heure de cette image et la distance. Les plus récentes en premier ; un clic l'agrandit ; clic droit : ouvrir la page de la station.
- Les stations HFImage qui mettent leurs images en ligne (Site web / Digi-Sites) annoncent maintenant l'adresse de leur image1 dans leur présence : elles apparaissent toutes seules. **« Ajouter une station… »** pour le site d'une station EasyPal (adresse de son image1, celle donnée à Digi-Sites).
- Les images ne sont relues que si elles ont changé (toutes les 2 minutes, seulement quand la fenêtre est ouverte). Sécurité : adresses http / https vers des serveurs publics seulement, 5 Mo au plus par image.

## Version 1.27 — vignette dans le panneau, adresse Digi-Sites

- **Panneau d'état** : la place libre à droite du tableau TX / RX montre maintenant la **vignette de la dernière image reçue**, avec l'indicatif, le prénom et la distance de la station (« F4EEH Jean — 312 km »). Elle se met à jour à chaque réception (aperçu compris) ; un clic l'affiche dans l'onglet RX. Au démarrage, elle montre la dernière image de la galerie. Elle prend la place disponible sans élargir le panneau.
- **Site web / Digi-Sites** : la fenêtre donne maintenant la bonne adresse pour Digi-Sites, celle du fichier **image1** (`https://www.qsl.net/f4gop/image1`, vérifié par F4GOP), et en dessous l'adresse de la page de vos images.

## Version 1.26 — Digi-Sites : images nommées comme EasyPal

- Site web / Digi-Sites : les images reçues sont mises en ligne sous le nom **« image1 », « image2 »… sans extension**, exactement comme EasyPal : c'est ce fichier que lit Digi-Sites. HFImage les nommait « image1.jpg » : Digi-Sites ne les trouvait pas et continuait d'afficher la dernière image déposée par EasyPal. La page hfimage.html les affiche toujours.
- Pour Digi-Sites, mettez le **dossier vide** (racine du site, comme EasyPal) dans Site web / Digi-Sites, puis « Envoyer la page maintenant » : les dernières images partent tout de suite. C'est maintenant le réglage par défaut.

## Version 1.25 — fichiers hybrides déposés tels quels (demande de RK1AT)

- En mode hybride, un **fichier** (vidéo MP4, son MP3, page HTML, PDF, AVI…) est maintenant déposé **tel quel, sous son nom d'origine** : `RK1AT_20261021_133402_TEST.mp4`. Le lien public s'ouvre directement dans un navigateur (la vidéo se lit, la page s'affiche). Avant, il était emballé par HFImage (compressé, nom en « .file ») et seul HFImage savait l'ouvrir.
- À la réception, le fichier est enregistré sous son nom d'origine dans le dossier « fichiers ». Les fichiers emballés des anciennes versions sont toujours compris. Une station restée sur une ancienne version reçoit le nouveau fichier complet, mais sous le nom « fichier.bin » : il suffit qu'elle se mette à jour.
- Hybride EasyPal : le fichier garde aussi son extension d'origine. Le ménage du serveur reconnaît ces nouveaux noms. Par radio seule, rien ne change (le fichier reste compressé pour gagner du temps d'émission).

## Version 1.24 — commandes CAT personnalisées, dépôt hybride d'avance (demandes de VK6NJP)

- **Commandes CAT personnalisées (comme EasyPal)** : nouveau choix dans Réglages → Poste radio…. On écrit soi-même les commandes envoyées au poste, en hexadécimal (Icom CI-V : `FEFE5EE01C0001FD`) ou en texte (Kenwood : `TX1;`) : Départ 1 et 2 (à l'ouverture du port), PTT marche / PTT arrêt (méthode PTT « CAT »), Sortie 1 et 2 (à la fermeture du programme), délai entre deux commandes. Les réglages d'EasyPal (`\$…\`) se collent tels quels. La fréquence du poste n'est pas lue dans ce mode.
- **Déposer l'image hybride d'avance** : nouveau bouton **⇪ Déposer** (onglet TX, mode hybride), comme l'ancien EasyPal. L'image part sur le serveur tout de suite ; à votre tour, **Émettre** envoie directement l'annonce radio. Pratique pour les groupes qui émettent chacun leur tour. Si l'image ou le serveur changent entre-temps, l'image est redéposée au moment d'émettre. Marche aussi en hybride EasyPal.

## Version 1.23 — HFImage pour Linux

- **Nouvelle version Linux** 64 bits : **HFImage_F4GOP_Linux.tar.gz** sur la page des versions (Ubuntu 22.04 et plus récents, Debian 12, Linux Mint 21…). Un seul fichier à lancer, même programme et mêmes modes que sous Windows (DATAC, EasyPal, hybride, présence, Rx Ok, galerie, site web…), compatible avec les stations Windows. Fabriquée et testée automatiquement par GitHub à chaque version, avec codec2 et HamDRM compilés depuis leurs sources.
- Linux : Hamlib vient du système (`sudo apt install libhamlib-utils`, le programme l'indique s'il manque) ; ports série /dev/ttyUSB… (message clair si le compte n'est pas dans le groupe « dialout ») ; polices libres équivalentes à celles de Windows ; entrée dans le menu des applications ; mises à jour automatiques comme sous Windows. OmniRig n'existe que sous Windows.
- Rappel 1.22 : le fichier journal complet s'ouvre par Réglages → Ouvrir le journal.

## Version 1.22 — journal à l'écran vidé automatiquement

- Le journal affiché dans la fenêtre ne garde plus que les **300 dernières lignes** : il se vide tout seul, le programme restant ouvert des jours. Tout reste enregistré dans le fichier journal (Fichiers → journal).

## Version 1.21 — photos de téléphone dans le bon sens (demande de G4GIM)

- Les téléphones enregistrent souvent la photo « couchée » avec une indication « à afficher tournée » : HFImage l'ignorait, la photo apparaissait et partait couchée. Elle est maintenant **remise droite automatiquement** à l'ouverture, comme dans Windows (message dans le journal).
- En mode « original », une photo remise droite part en **JPEG très haute qualité, déjà droite** (lisible partout, même par EasyPal).
- Nouveaux boutons **⟲ / ⟳** (en bas à droite de l'image, onglet TX) : tourner l'image d'un quart de tour à gauche ou à droite.
- Les images **reçues** qui portent cette indication s'affichent aussi dans le bon sens (fenêtre RX, galerie, site web).

## Version 1.20 — étiquette du site web sous l'image, heure UTC

- Site web / Digi-Sites : l'étiquette (indicatif, date, mode, bande) est maintenant **ajoutée sous l'image**, sur une bande noire. Avant, elle était posée sur le bas de la photo et cachait le bandeau de la station émettrice (les deux textes se mélangeaient).
- L'heure de l'étiquette est en **UTC** (« 19:28 UTC »), comme EasyPal : la même pour toutes les stations, quel que soit leur pays.
- Rappel : la liste des fichiers du serveur qsl.net affiche les heures de New York (6 h de moins que la France) ; ce n'est pas une erreur.

## Version 1.19 — « Envoyer la page maintenant » renvoie aussi les images

- Site web / Digi-Sites : le bouton **« Envoyer la page maintenant »** remet aussi en ligne les dernières images reçues (image1.jpg…) et émises (TX1.jpg…), prises dans la galerie. Après un changement de dossier ou de serveur, Digi-Sites trouve tout de suite les images, sans attendre la prochaine réception.

## Version 1.18 — bouton « Fréquence ▾ »

- Beaucoup d'utilisateurs ne trouvaient pas comment changer de fréquence (il fallait cliquer sur la fréquence affichée). Nouveau bouton **« Fréquence ▾ »** bien visible, à droite de « Attendre fréquence libre » : il ouvre le menu des fréquences image (3,733 – 7,058 – 14,233…).
- La fréquence du panneau porte une petite flèche **▾** pour montrer qu'elle se clique aussi, et une bulle d'aide « Cliquez pour changer de fréquence » apparaît au passage de la souris.

## Version 1.17 — l'émission hybride repart sans attendre

- 1.15 : le ménage des anciennes images sur le serveur se faisait **avant** l'émission. La première fois, des centaines d'anciennes images pouvaient être à effacer, une par une : l'émission mettait longtemps à partir. Le ménage se fait maintenant **en tâche de fond**, par une connexion à part, pendant que l'émission part.

## Version 1.16 — prénom dans Rx Ok seulement

- Le prénom n'est plus affiché dans la liste **Stations** (il prenait trop de place) ; il reste dans la liste **Rx Ok**, après le report. Le prénom complet s'affiche toujours dans le journal en cliquant sur une station.

## Version 1.15 — ménage sur le serveur (demande de RK1AT)

- Nouveau réglage **« Mes images gardées sur le serveur »** (Réglages → Mode hybride) : **les 3 dernières** (par défaut), **la dernière seulement** ou **toutes** (comme avant). Après chaque dépôt réussi, les anciennes images sont effacées du serveur FTP, en hybride HFImage comme en hybride EasyPal.
- Seuls les fichiers déposés par HFImage avec votre indicatif sont effacés (reconnus à leur nom) : les autres fichiers de votre site ne sont jamais touchés. Le journal indique combien d'images ont été effacées.

## Version 1.14 — prénoms longs

- Les prénoms longs (« Pierre-Marie ») élargissaient les listes : le report de Rx Ok et la fréquence de la liste Stations sortaient de la fenêtre. Le prénom est maintenant **en bout de ligne**, après le report ou la fréquence (qui restent toujours visibles et alignés), et coupé à 10 caractères (« Pierre-Ma. »). Le prénom complet reste visible dans le journal en cliquant sur la station.

## Version 1.13 — votre prénom sur votre propre ligne

- Dans la liste Rx Ok (et Stations), votre propre ligne affiche aussi votre prénom (« F4GOP Denis »), comme celles des autres stations.

## Version 1.12 — prénom à part, une seule ligne par station

- **Nouvelle case « Prénom »** (Réglages → Station) : il s'affiche à côté de l'indicatif dans la liste des stations des autres utilisateurs (« F4LTX Chris »), sans toucher à l'indicatif envoyé par radio.
- Beaucoup d'utilisateurs écrivaient leur prénom dans la case indicatif (« F4LTX CHRIS »). Par radio, l'indicatif est limité à 8 caractères : il arrivait coupé (« F4LTX CH ») et la même station apparaissait plusieurs fois dans les listes Stations et Rx Ok. Le prénom écrit derrière l'indicatif est maintenant rangé tout seul dans la case Prénom.
- **Une seule ligne par station** dans les listes, même si son indicatif arrive avec un prénom, coupé par la radio, ou depuis une ancienne version du programme.
- Pendant qu'on tape son indicatif, la présence Internet attend la fin de la frappe (3 s) au lieu de se reconnecter à chaque lettre (on voyait passer « F4LTX CH », « F4LTX CHR », « F4LTX CHRIS »…).

## Version 1.11 — contrôle général, programme ouvert des jours

- **Mémoire** : quand le programme restait ouvert très longtemps (des jours, beaucoup d'images reçues et envoyées), la mémoire utilisée grossissait petit à petit sans jamais redescendre : chaque image reçue gardait son décodeur, chaque image envoyée gardait son modem. Maintenant, une image reçue complète libère son décodeur, et le programme ne garde en mémoire que les 64 dernières images reçues et les 32 dernières envoyées (largement assez pour répondre aux demandes de complément). Les images enregistrées sur le disque ne sont pas touchées.
- Le bilan de la relecture d'un fichier WAV compte toujours toutes les images, même au-delà de 64.
- Nettoyage du code (importations inutilisées, ligne en double) ; aucun changement visible.

## Version 1.10 — le mode choisi à la main est gardé

- Après une image reçue en **EasyPal**, l'émission passe bien en EasyPal pour répondre à la station (case « suivre le mode reçu »). Mais si l'on choisissait ensuite **Auto** à la main (par exemple pour renvoyer l'image en DATAC), le programme remettait EasyPal quelques instants après, et l'image partait en EasyPal : l'état de la dernière réception EasyPal restait affiché et relançait le changement de mode à chaque rafraîchissement du panneau.
- Maintenant, le mode suit la station **une seule fois par émission reçue** ; un choix fait à la main ensuite est gardé jusqu'à la prochaine image reçue. Même règle pour les images DATAC (une fois par image).

## Version 1.09 — glisser-déposer réparé

- **Le programme se fermait** quand on glissait une image sur la fenêtre (1.08). Le glisser-déposer passe maintenant par **tkdnd** (paquet tkinterdnd2), l'extension de glisser-déposer reconnue pour Tk, au lieu d'une interception maison des messages de Windows. Une image glissée n'importe où sur la fenêtre s'ouvre dans l'onglet TX ; un autre fichier est proposé à l'envoi. Les chemins avec des espaces sont bien reconnus.
- Si l'extension ne peut pas se charger, le programme démarre normalement, sans glisser-déposer (message dans le journal).

## Version 1.08 — fichiers hybrides sans limite, glisser-déposer (demandes de RK1AT)

- **Fichiers en mode hybride** : plus de limite de taille ni de type, comme dans EasyPal. Les images hybrides partent telles quelles quelle que soit leur taille (plus de recompression au-delà de 7,5 Mo) ; un fichier de plus de 16 Mo part par l'annonce hybride normale (l'éclair est limité à 16 Mo). Par radio seule, la limite de 16 Mo reste (elle n'aurait pas de sens au-delà).
- **Réception** : nouveau réglage **« Fichiers hybrides reçus : taille max »** (Réglages → Mode hybride) : 8 Mo, 50 Mo, **200 Mo (par défaut)**, 1 Go ou **sans limite**. Avant, la limite était fixée à 8 Mo. Les autres protections restent (adresse publique seulement, contrôle de taille et de CRC).
- **Glisser-déposer** : une image glissée depuis l'Explorateur Windows n'importe où sur la fenêtre s'ouvre dans l'onglet TX ; un autre fichier est proposé à l'envoi.
- **Clic dans la fenêtre TX** : un clic dans la grande image ouvre le choix de l'image (un glisser pour se déplacer dans une image agrandie n'est pas un clic).

## Version 1.07 — émoticônes dans les bulles

- Fenêtre **Bulles de texte** : une palette de **30 émoticônes en couleur** (sourires, 👍 👋 🙏, ❤️ ⭐ 🎉, météo ☀️ 🌧️ ❄️ ⚡, 📻 📡 🎙️ 📷, ☕ 🍺 🎂 🏆…). Un clic l'ajoute dans le texte de la bulle, à l'endroit du curseur ; elle est dessinée en couleur dans l'image émise, à la taille du texte.
- Images Twemoji (licence CC-BY 4.0), fournies avec le programme : rien à installer, même rendu chez tout le monde.

## Version 1.06 — bulles de texte façon BD

- **💬 Bulles…** (onglet TX, ou menu Images → Bulles de texte…) : un texte dans une **bulle de bande dessinée** sur l'image émise.
  - Quatre styles : **parole** (bulle ronde avec une pointe), **pensée** (petits ronds), **cri** (contour en étoile), **cartouche** (rectangle, comme une légende).
  - Trois tailles de texte, relatives à l'image (lisible quelle que soit la taille d'émission) ; couleurs du fond et du texte au choix.
  - On **glisse la bulle** à la souris, et le rond rouge (la **pointe**) vers ce qu'elle montre. Plusieurs bulles possibles ; clic droit sur une bulle pour la supprimer.
- La bulle fait partie de l'image : tout le monde la voit, en radio comme en hybride, y compris les stations EasyPal / QSSTV. Elle s'ajoute aux incrustations (images des correspondants, conditions de trafic).
- Les bulles sont effacées quand on ouvre une autre image (elles étaient placées pour la précédente).

## Version 1.05 — plusieurs fréquences à la fois (profils)

- **Plusieurs HFImage ouverts en même temps**, chacun avec **ses propres réglages** : par exemple un sur 40 m, un sur 20 m et un sur 28,680 MHz, chacun branché sur son récepteur ou sur une bande d'un SDR (câbles audio virtuels type VB-Cable).
- **Réglages → Ouvrir une autre instance (profil)…** : on donne un nom (ex. « 20m ») ; HFImage le lance et propose un **raccourci sur le Bureau** (« HFImage 20m »). En ligne de commande : `HFImage_F4GOP.exe --profil 20m`.
- Chaque profil a son fichier de réglages, son dossier d'images (Documents\HFImage\20m) et son nom dans le titre de la fenêtre. Au premier lancement, il part des réglages habituels (indicatif, licence…) et l'assistant de démarrage permet de choisir son entrée audio.
- Stations en ligne : chaque instance a sa propre présence, avec sa fréquence.

## Version 1.04 — hybride en pleine qualité

- **Mode hybride** : l'image passe par Internet, il n'y a donc aucune raison de la dégrader. Elle part maintenant **en pleine qualité** par défaut : format **original** (le fichier tel quel, sans réduction ni recompression) et largeur **originale**. Avant, les réglages par défaut (640 px, 60 ko) rendaient l'image floue.
- Mise à jour : les réglages hybrides restés petits (60 ko…) passent en pleine qualité ; un réglage choisi plus grand est gardé.
- Une image de plus de **7,5 Mo** (les stations n'acceptent pas plus de 8 Mo) est recompressée à la même taille d'image, et réduite seulement si elle ne tient toujours pas.

## Version 1.03 — aide au réglage du serveur hybride

- **Tester le serveur** sans lien public (ou avec « ftp.… » à la place d'une adresse web) : au lieu d'échouer tout de suite, HFImage teste quand même le **dépôt FTP**, qui suffit pour l'**hybride EasyPal**, puis explique ce qu'est le lien public (l'adresse **web** du dossier, nécessaire pour l'hybride HFImage).
- **qsl.net** : HFImage propose le lien public probable (ex. **https://www.qsl.net/wasstv/easypal/**) et refait le test d'un clic.
- **Port 22** : c'est le port du SFTP (SSH), que ni HFImage ni EasyPal n'utilisent ; le message le dit clairement et indique le port 21 (FTP).
- Échec de connexion avec **FTPS** coché : le message conseille d'essayer sans FTPS, comme dans EasyPal.
- Messages du serveur hybride **traduits** dans les 5 langues (ils restaient en français).

## Version 1.02 — dédicace et transparence

- **Infos → À propos…**, mode d'emploi (français et anglais) et page GitHub : le programme est **dédié à Erik Sundstrup VK4AES (SK)**, créateur d'EasyPal, en hommage à son travail.
- Par honnêteté, ces mêmes endroits indiquent que HFImage a été conçu, choisi et testé sur l'air par Denis F4GOP, et que son code a été écrit en grande partie avec l'aide de l'**intelligence artificielle Claude** (Anthropic).

## Version 1.01 — changer de fréquence d'un clic (idée d'Allan G7VQV)

- **Clic sur la fréquence** affichée (panneau en haut à gauche, ou barre d'état en bas) : menu des fréquences image **3,733 – 7,058 – 14,233 – 21,340 – 28,680 MHz** ; un clic et le poste y va par CAT, comme dans WSJT-X. La fréquence actuelle est marquée d'un ●.
- **Bande latérale** de chaque fréquence (LSB en dessous de 10 MHz, USB au-dessus, modifiable) : le poste passe dessus, et s'il était en DATA il y reste (LSB-DATA / USB-DATA).
- **Action → Aller sur une fréquence** : le même menu, avec **Autre fréquence…** (saisie en MHz) et **Modifier la liste…** (une ligne par fréquence, ex. « 7.058 LSB », bouton « Liste d'origine »).
- **Clic droit dans la liste des stations → Aller sur la fréquence de cette station.**
- Tous les types de liaison CAT : Kenwood en direct (commande FA), Hamlib, FLRig, OmniRig. Jamais pendant une émission ; sans liaison CAT, le programme explique comment la régler. HFImage vérifie que le poste est bien arrivé sur la fréquence demandée.

## Version 1.00 — liste des stations toujours lisible

- **Liste des stations et Rx Ok** : le début des indicatifs pouvait être coupé (« 4FR79 » pour « 14FR79 », « A0041SWL » pour « PA0041SWL ») : un glisser à la souris décalait la liste vers la droite et elle restait décalée. Les deux listes reviennent maintenant toujours au début de la ligne, et le glisser ne les fait plus défiler sur le côté.
- **Indicatifs longs** (PA0041SWL, F4FRC/P…) : la colonne de l'indicatif prend la largeur du plus long, la fréquence et « HYB » restent alignés.
- Version **1.00** : merci à tous les utilisateurs pour leurs essais et leurs retours.

## Version 0.99 — écouteurs (SWL)

- **Identifiants d'écouteurs acceptés** dans l'assistant de démarrage : **PA0041SWL**, **F-12345**, **14VD274**, **ONL1234**… (la 0.98 n'acceptait que les indicatifs radioamateurs).
- **Un écouteur n'émet jamais** : avec un identifiant d'écouteur (se terminant par SWL, avec un tiret, commençant par deux chiffres, ou ONL + chiffres), HFImage reçoit tout normalement et envoie ses **reports par Internet** (Rx Ok, carte), mais ne passe jamais en émission : ni image, ni accusé (ACK), ni BSR automatiques par radio. Un clic sur ÉMISSION l'explique.
- **Indicatifs longs reçus par radio** : les trames radio ne portent que 8 caractères (« PA0041SWL » arrivait en « PA0041SW »). S'il n'y a qu'une station en ligne ou entendue dont l'indicatif complet commence ainsi, HFImage affiche l'indicatif complet.

## Version 0.98 — éclair par défaut, assistant de démarrage, moins de fausses alertes

- **Hybride éclair coché par défaut** : depuis la 0.93 l'annonce éclair (DATAC13) passe jusqu'à −7 dB, bien plus bas que l'annonce normale (DATAC3, vers 0 dB). La case **Éclair (9 s)** est donc cochée d'office (une seule fois à la mise à jour : si vous la décochez ensuite, votre choix est gardé). Elle ne change rien tant que le mode hybride n'est pas activé, et si le serveur des stations en ligne n'est pas joignable au moment d'émettre, l'annonce normale part toujours à la place.
- **Assistant de démarrage** : au premier lancement, une fenêtre en 3 étapes guide le réglage — **indicatif et locator**, **carte son du poste** (sortie / entrée, essai 1 kHz sans émettre), **poste radio** (CAT / PTT, installation de Hamlib proposée si besoin). On le retrouve par **Réglages → Assistant de démarrage…**. Une nouvelle installation n'a plus « F4GOP » comme indicatif par défaut : le champ est vide tant que l'utilisateur n'a pas mis le sien.
- **Attendre fréquence libre** : sur le bruit seul, le démodulateur croit parfois accrocher un signal pendant un instant (un bloc de 0,5 s, jamais plus dans nos mesures). Une accroche n'est maintenant prise en compte qu'au-delà de 0,7 s ; une trame décodée compte toujours tout de suite.

## Version 0.97 — menus et onglets rangés (rien n'est supprimé)

- **Onglet Simulation** : c'est un outil d'essai (canal HF simulé), pas de trafic. Il n'est plus affiché d'office : **Fichiers → Onglet Simulation (canal HF simulé)** l'affiche ou le cache (le choix est gardé). Il reste donc RX, TX, Stations et Galerie.
- **Menu Effacer** : déplacé en sous-menu de **Fichiers → Effacer** (mêmes commandes : historique des images, messages reçus, journal des stations, waterfall, journal à l'écran).
- **Fichiers → Décoder et analyser un fichier WAV…** remplace « Décoder un fichier WAV… » et « Analyser un enregistrement WAV… » : on choisit le fichier une seule fois, ses images sont décodées comme en réception et la fenêtre d'analyse (niveau, QRM, trames, SNR, mode conseillé) s'ouvre en même temps.

## Version 0.96 — le waterfall et l'analyseur connaissent le DATAC13

- **Waterfall** : la bande du **DATAC13** (annonce hybride éclair, 200 Hz autour de 1 500 Hz) a son repère dans l'échelle, et elle est encadrée en rose quand une annonce éclair est reçue, comme les autres modes.
- **Analyseur de fichiers WAV** : les trames DATAC13 sont reconnues et comptées (rond ou croix dans le graphique, couleur propre dans la légende), avec la mention « DATAC13 : annonce hybride éclair ». Le conseil de mode ne tient compte que des modes d'image (DATAC1X à DATAC4).

## Version 0.95 — attendre que la fréquence soit libre

- Nouvelle case **Attendre fréquence libre** sous les boutons, **cochée par défaut**. Si une autre station émet déjà quand vous cliquez sur ÉMISSION (ou ▶ Émettre, ou « Envoyer le texte seul »), HFImage n'émet pas par-dessus : le bouton devient **ATTENTE…** (orange), la barre d'état indique qui occupe la fréquence, et l'émission **part toute seule** dès que la fréquence se libère, après un petit délai tiré au hasard (2 à 6 s) pour que deux stations en attente ne repartent pas ensemble.
- La fréquence est considérée occupée :
  - **par radio** (écoute active) : un signal DATAC ou EasyPal est en cours de décodage, et encore 3 s après sa fin ;
  - **par Internet** : une station en ligne est en émission sur votre fréquence, à 3 kHz près (fréquence du poste lue par CAT).
- Pendant l'attente : **clic sur ÉMISSION** = annuler, **clic droit sur ÉMISSION** = émettre tout de suite.
- Au bout de **5 minutes** d'attente, HFImage demande s'il faut émettre quand même.
- Les **réponses automatiques** (ACK, BSR, FIX) n'attendent pas : elles sont courtes et partent juste après la fin de l'émission du correspondant.

## Version 0.94 — bouton « Répondre… » de retour

- Fenêtre **Message reçu** : depuis l'ajout de la case « Traduire » (0.91), la rangée du bas était trop longue et le bouton **Répondre…** sortait de la fenêtre. Les cases (Ouvrir à chaque message reçu, Bip, Traduire) sont maintenant sur une rangée et les boutons (**Répondre…**, Copier, Fermer) sur la rangée du dessous : tout reste visible, même fenêtre réduite au minimum.

## Version 0.93 — hybride éclair robuste (DATAC13) : passe dans le bruit et le QRM

- **Annonce hybride éclair en DATAC13** : la trame d'annonce (empreinte de l'image, 14 octets ; le lien passe par Internet) part maintenant **3 fois en DATAC13**, un mode codec2 très étroit (**200 Hz** au lieu de 500) fait pour les signaux faibles, puis 2 fois en DATAC0 pour les stations qui ont une version plus ancienne. Annonce de **9 s** au lieu de 4,5 s (case « Éclair (9 s) »).
- Mesuré au simulateur, part des annonces reçues :

  | Canal | S/B | Éclair DATAC0 (avant) | Éclair DATAC13 (0.93) |
  |---|---|---|---|
  | Calme | −5 dB | 15 % | 100 % |
  | Calme | −7 dB | 0 % | 100 % |
  | Fading moyen | −5 dB | 50 % | 100 % |
  | Fading moyen | −7 dB | 20 % | 80 % |
  | Fading fort | −5 dB | 35 % | 100 % |
  | Fading fort | −7 dB | 5 % | 90 % |

- HFImage **écoute le DATAC13 en permanence** (en plus des autres modes) ; une annonce reçue dans les deux modes n'est comptée qu'une fois.
- **Coupe-QRM** : son niveau de référence est maintenant pris sur les porteuses du mode seulement. Pour un mode aussi étroit que le DATAC13, l'ancien calcul prenait les porteuses du signal lui-même pour du QRM à fort S/B. Les autres modes ne changent pas (vérifié au simulateur).

## Version 0.92 — installation de Hamlib proposée au moment d'émettre

- **« PTT par CAT impossible : Hamlib n'est pas installé »** : au lieu d'un simple message d'erreur, HFImage propose maintenant **« L'installer maintenant ? »**. Oui : Hamlib est téléchargé depuis son site officiel (empreinte vérifiée, comme avec le bouton des réglages du poste) ; il suffit ensuite de relancer l'émission.
- Si `rigctld.exe` disparaît juste après l'installation, le programme indique que l'**antivirus** l'a probablement mis en quarantaine (cause fréquente quand Hamlib « disparaît » alors qu'il marchait avant).

## Version 0.91 — traduction des messages reçus

- **Traduction automatique** : un message reçu écrit dans une autre langue que celle choisie dans le programme est traduit à l'arrivée, par Internet (Google Traduction, MyMemory en secours ; service gratuit). Exemple : F4GOP écrit en français, M0JGM lit le message en anglais, et inversement.
  - Le message part par radio **tel qu'il a été écrit** : seule la station qui le reçoit le traduit, pour elle.
  - Fenêtre **Message reçu** : la traduction en premier, l'**original** en dessous, en gris. Cadre **Messages reçus** : une ligne bleue « ↳ traduction (EN → FR) : … ».
  - Sans Internet, ou si le service ne répond pas, le message s'affiche simplement tel quel. Les messages très courts (« 73 », un indicatif) ne sont pas envoyés au traducteur.
  - Nouvelle case **Traduire** dans la fenêtre « Message reçu » pour couper la traduction.

## Version 0.90 — retour du waterfall d'origine

- Le plancher du waterfall ajouté en 0.89 est retiré : le waterfall fonctionne exactement comme en 0.88. Tout le reste est inchangé.

## Version 0.89 — waterfall noir quand le poste est éteint

- **Waterfall** : poste éteint, le codec USB reste alimenté mais ne reçoit plus rien ; le réglage automatique du waterfall amplifiait alors son tout petit bruit et le ronflement secteur (raies verticales, peigne de pics dans le spectre). Un plancher a été ajouté : sous environ −76 dBFS de bruit d'entrée, le waterfall reste noir. En réception normale, rien ne change.

## Version 0.88 — interface plus réactive, changement de poste sans redémarrer

- **Onglet TX plus fluide** : la recherche de la taille et de la qualité de l'image (à l'ouverture d'une image et à chaque changement de Mode, Durée, Largeur, Format, incrustation…) se fait maintenant **en tâche de fond**. La fenêtre ne se fige plus : mesuré avec une photo de 12 Mpx, 0,3 s au pire au lieu de 2,5 à 3,3 s à chaque réglage. Pendant le calcul, l'onglet TX affiche « Calcul de l'image… » ; plusieurs réglages changés à la suite ne s'additionnent plus. Les résultats déjà calculés sont gardés : revenir à un réglage précédent est immédiat. « Émettre » pendant un calcul attend simplement qu'il se termine.
- **Changement de poste sans redémarrer** :
  - choisir une autre **Entrée (depuis le poste)** dans les Réglages relance tout de suite l'écoute sur cette entrée (avant, il fallait redémarrer le programme pour voir la réception) ;
  - **Actualiser** relit vraiment la liste des cartes son de Windows : un poste branché ou allumé après le démarrage de HFImage apparaît maintenant sans redémarrer ;
  - valider la fenêtre **Poste radio** relit aussi les cartes son (le codec USB d'un autre poste vient souvent d'être branché).

## Version 0.87 — indicatif du correspondant dans le panneau

- **L'indicatif de l'ancien correspondant restait affiché** : le panneau était rafraîchi avec l'indicatif de la dernière image DATAC, qui écrasait celui d'une annonce hybride ou d'une image EasyPal plus récente. Maintenant, **la réception la plus récente gagne**.
- **Pendant une image DATAC, l'indicatif n'arrive qu'en fin d'émission** (trame d'identification). En attendant, le panneau n'affiche plus l'indicatif précédent : s'il n'y a **qu'une seule station en ligne en émission sur votre fréquence** (à 3 kHz près), son indicatif est affiché tout de suite, suivi de « ? » (ex. « M0JGM ? ») ; sinon « — ». Le « ? » disparaît dès que l'identification est reçue.
- **Hybride éclair** : l'indicatif, reçu par Internet avec le lien, s'affiche maintenant dans le panneau.

## Version 0.86 — fenêtre Réglages utilisable sur les écrans moyens

- **Réglages** : sur un écran moyen (par exemple 1366×768), la fenêtre dépassait en bas de l'écran et l'on ne pouvait plus atteindre « Enregistrer les réglages » ni « Fermer ». La fenêtre s'ouvre maintenant à la taille de l'écran, son contenu **défile** (barre de défilement et molette de la souris), et les boutons **Enregistrer les réglages / Ouvrir le journal / Fermer** restent toujours visibles en bas.
- Texte d'aide des stations en ligne mis à jour : HFImage essaie tout seul les ports 8883, 8884 et 8000 si le 1883 est bloqué.

## Version 0.85 — licence en français (LICENCE.txt)

- Nouveau fichier **LICENCE.txt**, en français avec un résumé en anglais, à côté du texte officiel de la GPL v3 (LICENSE) : auteur, utilisation gratuite, partage et modification, **conditions complémentaires** permises par l'article 7 de la GPL v3 (garder la mention « Denis, F4GOP » et le lien officiel, marquer clairement une version modifiée, ne pas reprendre le nom « HFImage F4GOP » pour une version modifiée), **aucune garantie**, **limitation de responsabilité** (PTT, passage en DATA, émissions automatiques), **données personnelles** (ce qui part sur Internet, et quand), éléments d'autres auteurs, droit français.
- Menu **Infos → Licence (GNU GPL v3)** : ouvre LICENCE.txt (et copie le texte de la GPL à côté). La fenêtre À propos le mentionne.
- **Au premier démarrage**, la licence s'affiche : « J'accepte » pour continuer, « Je refuse » ferme le programme. Les utilisateurs actuels la voient **une seule fois** après cette mise à jour ; elle ne revient que si la licence change.

## Version 0.84 — dossier des images rangé : une copie par image, un dossier par jour, nettoyage

- **Une seule copie par image** : HFImage enregistrait chaque image reçue deux fois, l'original (AVIF, JPEG, WebP…) et une copie PNG pour l'afficher, souvent 5 à 10 fois plus lourde. Il affiche maintenant directement l'original : **deux fois moins de fichiers**, et beaucoup moins de place. Seuls les dessins SVG gardent un rendu PNG, rangé à part dans un sous-dossier caché « apercus ». Pour le plein format (double-clic), une image AVIF ou JPEG 2000 est convertie à la volée pour la visionneuse de Windows.
- **Un sous-dossier par jour** : les images et messages reçus vont dans `2026-10-18`, `2026-10-19`… (même chose pour les images envoyées, dans « envoyees »). Les fichiers reçus restent dans « fichiers ». La galerie et l'historique fonctionnent comme avant.
- **Nettoyage automatique** (Réglages, sous « Dossier des images reçues ») : les sous-dossiers par jour de plus de **30 jours** (réglable de 1 à 3650) sont effacés au démarrage puis toutes les 6 heures, avec une ligne dans le journal. Rien d'autre n'est jamais effacé : ni les fichiers reçus, ni les enregistrements, ni les images rangées à plat par les versions précédentes. Décochez la case pour tout garder.

## Version 0.83 — licence GNU GPL v3

- HFImage F4GOP est maintenant officiellement un **logiciel libre et gratuit**, sous licence **GNU GPL v3** (© 2026 Denis F4GOP) : chacun peut l'utiliser, le copier, le partager et le modifier ; une version modifiée distribuée doit rester sous la même licence, avec ses sources. C'est aussi la licence du modem EasyPal repris de QSSTV.
- Texte complet : fichier **LICENSE** du dépôt GitHub, et nouveau menu **Infos → Licence (GNU GPL v3)** dans le programme. La fenêtre **À propos** et les modes d'emploi le mentionnent.

## Version 0.82 — retrait de l'envoi de pages web

- La fonction « page web envoyée comme une image » de la version 0.81 est **retirée**, pour garder le programme simple. **Ouvrir une image…** n'accepte plus les fichiers .html ; le menu Images → Pages web disparaît. Tout le reste est identique à la 0.81.
- Pour envoyer une page web, faites-en une capture d'écran (touche Impr. écran ou Outil Capture de Windows) et ouvrez-la comme une image.

## Version 0.81 — envoyer une page web comme une image

- **Ouvrir une image…** accepte maintenant les **pages web** (.html, .htm, .mht). HFImage ouvre la page avec **Microsoft Edge** (présent dans Windows 10 et 11 ; sinon Google Chrome), attend quelques secondes que ses images se chargent (y compris celles qui viennent d'Internet), puis en fait une **capture** : elle s'affiche dans l'onglet TX et part comme une image normale. Tous les correspondants la voient telle quelle, **EasyPal et QSSTV compris**, sans avoir besoin d'Internet.
- Taille de la capture : menu **Images → Pages web : taille de la capture** (800×600, **1024×768** par défaut, 1280×960, 1280×720).
- Les animations (texte qui défile, GIF animés) sont figées à l'instant de la capture.
- Une page écrite en UTF-8 sans le déclarer (accents qui s'affichent « DÃ©partement ») est corrigée automatiquement.
- Le navigateur tourne avec un profil temporaire : il ne touche ni à votre navigateur ouvert, ni à son historique.

## Version 0.80 — contrôle DATA quel que soit le PTT, modes d'emploi à jour

- **Mode DATA vérifié dès que le CAT est relié, quelle que soit la méthode PTT** (CAT, RTS, DTR ou VOX). Avant, le contrôle ne se faisait qu'avec le PTT par CAT : avec un PTT par RTS ou VOX, on pouvait émettre en LSB ou en USB sans DATA sans le savoir. Avec un PTT par RTS / DTR / VOX, un échec du passage en DATA est signalé dans le journal sans bloquer l'émission. Choisissez « Avant / Micro » comme source audio si votre poste émet l'audio sans le mode DATA : HFImage ne touche alors pas à son mode (ce choix est maintenant possible aussi avec un PTT par RTS / DTR / VOX).
- **Modes d'emploi français et anglais mis à jour** (menu Infos) : passage automatique en LSB-DATA / USB-DATA, fenêtres séparées et menu Fenêtres, jusqu'à 4 images de correspondants (nouvelle capture), hybride éclair (avec les mesures), sécurité des téléchargements, ports COM, accès de secours au serveur des stations, problèmes fréquents complétés.

## Version 0.79 — sortie audio du TS-890 et journal du mode DATA

- **Sortie audio** : quand l'entrée et la sortie du codec USB du poste portent exactement le même nom dans Windows (par ex. renommées « TS-890 »), HFImage prenait parfois l'**entrée** à la place de la sortie : erreur « Invalid number of channels », puis message « … ne fonctionne pas ; … utilisée à la place » avec deux fois le même nom. HFImage choisit maintenant toujours un appareil du bon sens (sortie pour l'émission, entrée pour la réception).
- **Mode DATA** : si le réglage « Poste pas en DATA avant d'émettre » est sur « Émettre sans rien dire », le journal le dit maintenant, avec l'endroit où choisir le passage automatique en DATA.

## Version 0.78 — passage automatique en DATA, en LSB comme en USB

- **Poste pas en DATA avant d'émettre** : HFImage passe maintenant le poste en DATA **en gardant sa bande latérale** : **LSB → LSB-DATA**, **USB → USB-DATA**. Avant, il le mettait toujours en USB-DATA, ce qui changeait de bande latérale sur 40 et 80 m (où l'image numérique se trafique souvent en LSB, comme dans EasyPal).
- Réglage par défaut : **« Passer en DATA automatiquement (USB-DATA / LSB-DATA) »** (Réglages → Poste radio). Si vous aviez choisi « Demander » ou « Émettre sans rien dire », votre choix est gardé.
- Kenwood en direct (TS-990 : LSB-D1 / USB-D1 ; TS-890 et TS-590 / TS-480… : LSB ou USB puis DATA), Hamlib (PKTLSB / PKTUSB), FLRig et OmniRig (DIG-L / DIG-U).
- Rappel : les deux stations doivent être sur la même bande latérale.

## Version 0.77 — menu Fenêtres simplifié

- Le menu **Fenêtres** ne propose plus de séparer les onglets **RX**, **TX**, **Simulation** ni le **Journal** : ils restent toujours dans la fenêtre principale. On peut toujours séparer le panneau et les boutons, le waterfall, la liste des stations entendues, l'onglet Stations et la galerie.
- Si l'une de ces zones avait été séparée, elle revient d'elle-même dans la fenêtre principale.

## Version 0.76 — tous les ports COM, et stations en ligne derrière un pare-feu

- **Ports COM manquants** (signalé par RK1AT, merci !) : certains ports présents dans le Gestionnaire de périphériques n'apparaissaient pas dans les listes **Port série** et **PTT** (convertisseurs Prolific, CH340, Silicon Labs, ports virtuels…). HFImage lit maintenant aussi la liste des ports actifs de Windows (celle qu'utilisent la plupart des logiciels radio) : tous les ports apparaissent, classés COM1, COM2, COM3…
- On peut toujours **taper le nom d'un port** (ex. `COM9`) directement dans la case.
- **Stations en ligne** : si le serveur ne répond pas sur le port habituel (1883, souvent bloqué par un pare-feu ou un fournisseur d'accès), HFImage essaie tout seul les autres accès du même serveur (8883 chiffré, puis 8884 et 8000 par le web). Le journal indique le port qui a fonctionné.

## Version 0.75 — Historique et Messages reçus : affichés ou masqués

- Menu **Fenêtres** : **« Afficher l'historique (onglet RX) »** et **« Afficher les messages reçus (onglet RX) »**. Décochez-les pour masquer ces listes à droite de l'image reçue ; sans aucune des deux, l'**image reçue prend toute la largeur**. Le choix est gardé d'une session à l'autre.
- Les messages continuent d'arriver même quand la liste est masquée (fenêtre « Message reçu », menu Images).
- « Disposition d'origine des fenêtres » les réaffiche.

## Version 0.74 — fenêtres séparées toujours visibles

- **Correction** : un clic sur la fenêtre principale faisait passer les fenêtres séparées **derrière** elle, comme si elles avaient disparu. Les fenêtres séparées restent maintenant **toujours devant la fenêtre principale**, à l'endroit et à la taille où vous les avez mises. On peut cliquer et travailler dans n'importe quelle fenêtre sans que les autres bougent ou se cachent.
- Elles se réduisent et reviennent avec la fenêtre principale.

## Version 0.73 — fenêtres séparées : organisez l'écran comme vous voulez

- **Nouveau menu « Fenêtres »** : chaque zone du programme peut devenir une **fenêtre séparée**, à placer et dimensionner où vous voulez, y compris sur un **autre écran** :
  - Panneau et boutons, Waterfall, Stations entendues, Journal ;
  - les onglets **Réception (RX)**, **Émission (TX)**, **Stations**, **Simulation** et **Galerie**.
- Cochez une zone dans le menu pour la séparer, décochez-la (ou **fermez sa fenêtre**) pour la remettre à sa place dans la fenêtre principale. « Tout remettre dans la fenêtre principale » remet tout d'un coup, comme « Réglages → Disposition d'origine des fenêtres ».
- Tout continue de fonctionner dans les fenêtres séparées (waterfall, réception, émission, galerie…). Quand une image arrive et que l'onglet RX est séparé, il reste simplement affiché dans sa fenêtre ; les boutons qui ouvrent un onglet (Galerie, Log Station…) font passer sa fenêtre au premier plan.
- La disposition est **gardée** : au prochain lancement, les fenêtres séparées reviennent à leur place et à leur taille. Si un écran a été débranché entre-temps, la fenêtre revient près de la fenêtre principale.
- Quand le waterfall est séparé, la liste des stations prend toute la colonne de gauche.

## Version 0.72 — hybride éclair plus robuste (4,5 s)

- L'annonce **éclair** part maintenant en **5 copies** au lieu de 3 : **4,5 s** sur l'air au lieu de 3 s (toujours 2,5 fois plus court que l'annonce normale de 11 s). Une seule copie reçue suffit, et elles sont plus étalées dans le temps face au QSB.
- Mesuré au simulateur (20 essais par point) :

| Canal | SNR | Normale (11 s) | Éclair 0.71 (3 s) | Éclair 0.72 (4,5 s) |
|---|---|---|---|---|
| Calme | −4 dB | 100 % | 75 % | **100 %** |
| Fading moyen | −2 dB | 60 % | 70 % | **85 %** |
| Fading moyen | 0 dB | 85 % | 85 % | **100 %** |
| Fading fort | −2 dB | 55 % | 70 % | **90 %** |
| Fading fort | 0 dB | 95 % | 85 % | **100 %** |

- La case s'appelle maintenant « Éclair (5 s) ». Compatible avec la 0.71 (même trame).

## Version 0.71 — hybride éclair : annonce radio en 3 secondes

- **Nouveau : « Éclair (3 s) »**, à côté de « Mode hybride » dans l'onglet TX. L'annonce radio ne porte plus le lien de l'image, seulement son **empreinte** (SHA-256 abrégé), sa taille et son format : elle tient dans **une seule trame DATAC0** (500 Hz de large). Durée sur l'air : **3 s au lieu de 11 s**.
- Le lien part en même temps par le serveur des **stations en ligne**. La station qui entend l'annonce récupère le lien, télécharge l'image et vérifie qu'elle a **exactement l'empreinte reçue par radio** : un faux lien publié sur Internet ne peut pas faire passer une autre image.
- Robustesse mesurée au simulateur (20 essais par point, au moins une des 3 copies décodée) : comparable à l'annonce normale. Canal calme : 100 % dès −2 dB (normale : dès −4 dB). Fading moyen : 70 % à −2 dB et 85 % à 0 dB (normale : 60 % et 85 %).
- **Conditions** : les deux stations doivent avoir **« Stations en ligne »** activé et la version 0.71. Les versions précédentes ignorent simplement la trame. Si le serveur n'est pas joignable au moment d'émettre, HFImage envoie l'annonce normale (DATAC3) et le signale dans le journal.
- L'hybride normal et l'hybride EasyPal ne changent pas.

## Version 0.70 — plusieurs images de correspondants dans l'image émise

- **Image du correspondant : jusqu'à 4 images reçues** incrustées dans votre image, par exemple pour répondre à plusieurs stations d'un coup ou montrer les images d'un QSO à plusieurs.
- Fenêtre **Image du correspondant…** : liste **Images incrustées** avec les boutons **Ajouter une image** et **Retirer**. Chaque image a sa propre **position** et sa propre **taille** (coin, ou libre à la souris et à la molette). **Cliquez** sur une image dans l'aperçu pour la choisir (cadre jaune), faites-la glisser, la molette l'agrandit ou la réduit.
- Une nouvelle image se place d'elle-même dans un **coin libre**. La disposition de chaque image est gardée pour les émissions suivantes.
- **Galerie** (clic droit sur une image reçue) : nouveau choix **« Ajouter cette image à mon image TX »**, qui s'ajoute aux images déjà incrustées. « Répondre avec cette image » remplace toujours les incrustations par cette seule image, comme avant.

## Version 0.69 — réception plus sûre

- **Correction de sécurité : indicatif reçu dans le nom des fichiers.** L'indicatif d'une station (reçu par radio, en HFImage comme en EasyPal) sert à nommer l'image ou le fichier enregistré. Un indicatif piégé, contenant par exemple `\..\..\`, pouvait faire enregistrer un fichier **en dehors** du dossier de réception (dans Documents ou plus haut), avec une extension choisie par l'émetteur pour les fichiers. Seuls les lettres, chiffres et « - » de l'indicatif sont maintenant gardés (« / » devient « - » comme avant), et chaque fichier reçu est vérifié avant d'être écrit : il doit rester dans le dossier de réception. Les noms de fichiers ne changent pas pour les indicatifs normaux.
- **Hybride EasyPal : fichier limité à 8 Mo**, comme l'hybride HFImage. Une annonce pouvait faire télécharger un fichier de taille quelconque, jusqu'à faire planter le programme faute de mémoire.
- **Téléchargements hybrides (HFImage et EasyPal) : serveurs locaux refusés.** Le serveur indiqué dans une annonce radio ne peut plus désigner l'ordinateur lui-même ni une machine du réseau de la maison (box, NAS, imprimante…) : seules les adresses Internet publiques sont contactées, y compris après une redirection. Le test du serveur dans les Réglages n'est pas concerné (votre propre serveur peut être local).
- Tests automatiques de ces protections, lancés à chaque fabrication de l'exe (`tests/test_securite.py`).
- Petits nettoyages du code (variables inutilisées, banc d'essai `loopback.py`).

## Version 0.68 — mode d'emploi en anglais et mode d'emploi complété

- **Nouveau : mode d'emploi en anglais** (PDF, 15 pages, captures de l'interface en anglais), menu **Infos → Mode d'emploi en anglais (PDF)**. Il couvre tout le programme : modes HFImage, mode EasyPal / QSSTV, hybride, stations en ligne, messages, problèmes fréquents.
- **Mode d'emploi en français mis à jour** (il datait de la 0.50) : nouveau chapitre **Mode EasyPal (HamDRM)** (réglages, réglages conseillés, BSR / FIX, textes, hybride EasyPal, suivi du mode reçu), zoom à la souris, bascule automatique sur l'onglet RX, image du correspondant placée à la souris, cartes son sans doublons, problèmes fréquents complétés, crédits.

## Version 0.67 — image du correspondant placée et dimensionnée à la souris

- Fenêtre **Image du correspondant** : dans l'aperçu, **faites glisser** l'image du correspondant pour la placer **où vous voulez** dans votre image, et utilisez la **molette** pour l'**agrandir ou la réduire** (de 10 % à 90 % de la largeur). Position et taille passent alors sur « Libre » ; choisir un coin ou une taille dans les listes revient aux réglages habituels.
- Le réglage est gardé pour les émissions suivantes, et l'image émise est exactement celle de l'aperçu.

## Version 0.66 — zoom à la souris sur les images

- **Molette de la souris** sur l'image reçue (et sur l'image à émettre) : agrandit ou réduit autour du pointeur, jusqu'à ×16.
- **Clic gauche maintenu** : déplace l'image agrandie.
- **Clic droit** : retour à l'image entière. Le zoom revient aussi à l'image entière à chaque nouvelle image.
- Le double-clic ouvre toujours l'image en grand dans la visionneuse de Windows.

## Version 0.65 — le mode d'émission change dès le début de la réception

- Le passage automatique sur le mode reçu (EasyPal ↔ HFImage) se fait maintenant **dès que l'image commence à arriver**, et plus seulement quand elle est complète. Les réglages A / B / E et QAM d'EasyPal sont repris quand l'image est complète.
- Rappel : la réception décode toujours les deux modes, quel que soit le mode d'émission choisi. Si l'image HFImage reste incomplète, le BSR part automatiquement (en DATAC0) à la fin de l'émission du correspondant, même en mode EasyPal ; c'est le FIX du correspondant qui complète l'image.

## Version 0.64 — bascule automatique sur l'onglet Réception

- Quand une image commence à arriver (HFImage ou EasyPal) alors que l'onglet **Émission** est affiché, HFImage passe **tout de suite** sur l'onglet **Réception** pour la montrer, comme EasyPal, sans attendre la fin de l'image. Si vous revenez sur l'onglet Émission pendant la réception, le programme vous y laisse jusqu'à la fin de l'image. Rien ne bascule pendant vos propres émissions.

## Version 0.63 — l'émission suit le mode reçu

- Quel que soit le mode choisi pour l'émission, HFImage **décode toujours les deux** : les images et messages EasyPal **et** ceux de HFImage (DATAC).
- **Nouveau** : quand une image ou un message arrive dans l'autre mode, l'émission **passe automatiquement sur ce mode** pour répondre à la station dans le mode qu'elle écoute :
  - réception EasyPal → mode **EasyPal**, avec le même mode A / B / E, la même largeur (2,2 / 2,4) et la même QAM que la station reçue (sauf hybride, toujours en E / QAM4) ;
  - réception HFImage alors qu'on est en EasyPal → mode **Auto**.
  Le changement est indiqué dans le journal. Option dans l'onglet **Stations** : « Passer en émission sur le mode reçu » (cochée par défaut). Rien ne change pendant une émission ni lors du décodage d'un fichier WAV.
- La ligne des réglages EasyPal apparaît / disparaît correctement même si l'onglet Émission n'est pas affiché au moment du changement.

## Version 0.62 — EasyPal plus robuste dans le bruit

- **Réception EasyPal** : le décodeur calcule maintenant la fiabilité de chaque bit de façon exacte (distances au carré) : environ **0,5 dB de mieux en QAM16**, identique en QAM4. Rien ne change pour les autres stations.
- **Émission EasyPal** : **Reed-Solomon RS2 par défaut** (le réglage « Aucun » existant passe à RS2 une seule fois, vous pouvez le remettre). Avec un peu de QSB, quelques segments se perdent toujours et l'image restait incomplète ; avec RS2, elle est reconstruite sans attendre de BSR/FIX. Mesuré au simulateur en mode B / QAM16 avec QSB léger : image complète **dès 14 dB au lieu de 17 à 20 dB**, pour une émission environ 18 % plus longue. RS est lu par EasyPal et QSSTV : le signal reste 100 % compatible.
- Le signal émis reste celui d'EasyPal (on ne peut pas changer le format sans perdre la compatibilité) ; le niveau moyen avait déjà été relevé de 4 dB en 0.59.

## Version 0.61 — listes de cartes son sans doublons

- **Sortie vers le poste / Entrée depuis le poste** : chaque appareil n'apparaît plus qu'**une fois**, avec son nom complet. Windows présente chaque carte son plusieurs fois (MME, DirectSound, WASAPI…) ; HFImage choisit lui-même l'interface la plus sûre et, si elle échoue, essaie toujours automatiquement les autres pour le même appareil.
- Les entrées virtuelles de Windows (« Mappeur de sons Microsoft », « Pilote de son principal »…) ne sont plus proposées.
- Votre réglage actuel est conservé, même s'il désignait l'un des anciens doublons.

## Version 0.60 — report Rx Ok en hybride EasyPal

- **Rx Ok en hybride EasyPal** : la station qui reçoit une image hybride EasyPal renvoie maintenant son **report** (S/B mesuré sur l'annonce radio) avec sa confirmation ; seul l'indicatif apparaissait. Il faut que la station qui reçoit ait la version 0.60.

## Version 0.59 — mode EasyPal : signal plus fort, largeurs et Rx Ok

- **Signal EasyPal plus fort de 4 dB** : à réglage égal, l'émission EasyPal partait 5,6 dB plus faible que les modes DATAC (signal OFDM aux crêtes très marquées) : trame à peine visible chez le correspondant, et l'image en mode B / QAM16 ne passait pas alors que l'annonce hybride (mode E, robuste) passait. Les crêtes rares sont maintenant écrêtées en douceur : l'image passe avec 4 à 5 dB de bruit en plus au simulateur, et le signal reste lu à l'identique par le récepteur de QSSTV dans les 9 modes. Pensez à revérifier le niveau d'émission (ALC) en mode EasyPal.
- **Largeurs affichées comme dans EasyPal : 2,2 / 2,4 kHz** (QSSTV disait 2,3 / 2,5 ; c'est le même signal). Vos réglages sont convertis automatiquement.
- **Waterfall** : les repères de bande suivent la largeur réelle du mode EasyPal reçu ou émis (A, B ou E ; 2,2 ou 2,4 kHz), mesurée sur le signal.
- **Rx Ok en hybride EasyPal** : l'image déposée est maintenant reconnue comme la vôtre, et les stations HFImage qui la reçoivent apparaissent dans Rx Ok avec leur report.
- **Hybride EasyPal : mode E automatique** : en cochant « Mode hybride » en mode EasyPal, les réglages passent sur E / QAM4 (ceux de l'annonce, comme EasyPal) ; ils reviennent à leurs valeurs précédentes quand on décoche.

## Version 0.58 — panneau d'état en mode EasyPal

- **Panneau de gauche en réception EasyPal** : il affiche maintenant l'indicatif de la station, le S/B, le mode (« EP B/16 » = EasyPal mode B, QAM16), la largeur, le débit, le nombre de segments reçus et la progression, comme pour les modes DATAC. Les voyants Sync, Trame, Image et BSR suivent la réception EasyPal.
- Après la fin du signal, le panneau garde les dernières valeurs valides (mode, S/B) au lieu d'afficher le bruit.
- En émission EasyPal, la colonne TX indique aussi le mode, la largeur et le débit.

## Version 0.57 — indicatif des messages texte plus fiable

- **Messages texte** : la trame d'identification, qui porte l'indicatif de l'expéditeur, part maintenant **deux fois** à la fin du message. Avec un signal faible ou du QSB, le message passait souvent alors que cette unique trame était perdue, et la fenêtre « Message reçu » restait sur « (indicatif à venir) ». Au simulateur (QSB faible, 6 dB), l'indicatif manquait sur 7 messages sur 39 ; il ne manque plus que sur 1. Compatible avec les versions précédentes.
- Si l'indicatif n'arrive vraiment pas, la fenêtre affiche « (indicatif non reçu) » au bout de 30 s au lieu d'attendre indéfiniment.
- L'amélioration porte sur l'émission : elle profite pleinement quand l'expéditeur a aussi la version 0.57.

## Version 0.56 — correction des fermetures du programme en mode EasyPal

- **Correction de fermetures brutales du programme** dues au modem EasyPal (code repris de QSSTV), trouvées en faisant écouter au modem 40 minutes de bruit et de signaux abîmés sous un détecteur d'erreurs mémoire :
  - réception en **mode E** (donc aussi chaque **annonce hybride EasyPal**) : écriture en dehors d'un tableau ;
  - réception d'une image avec **Reed-Solomon** : mémoire libérée deux fois ;
  - envoi d'un **texte court avec Reed-Solomon** : écriture après la fin d'un tampon.
- Le signal émis est inchangé (identique à QSSTV, compatible EasyPal).

## Version 0.55 — mode EasyPal plus fiable

- Correction de plusieurs erreurs mémoire dans le modem EasyPal (hérité de QSSTV), qui pouvaient **fermer le programme sans message** sous Windows, notamment pendant la réception (indicatif de la station écrit un caractère trop loin) et à l'envoi de texte.
- Le décodage des paramètres EasyPal (FAC) utilise maintenant le bon motif de poinçonnage lors de son deuxième passage.
- Le signal émis est inchangé : toujours identique à celui de QSSTV, donc compatible EasyPal.

## Version 0.54 — envoi de texte en mode EasyPal

- **Envoi de texte en mode EasyPal** : le bouton d'envoi de texte fonctionne maintenant aussi en mode EasyPal. Le message part comme dans EasyPal et QSSTV (petit fichier texte en HamDRM, avec vos réglages EasyPal), accents compris.
- **Réception des messages texte d'EasyPal / QSSTV** : ils s'affichent dans la fenêtre des messages, comme les messages HFImage, au lieu d'arriver comme un fichier.

## Version 0.53 — mode hybride EasyPal

- **Mode hybride façon EasyPal / QSSTV** : en mode EasyPal, cochez « Mode hybride » comme d'habitude. L'image est déposée par FTP dans le dossier `HybridFiles1` de votre serveur, puis une courte annonce (~20 s, mode E / QAM4) part par radio. Les stations EasyPal, QSSTV et HFImage téléchargent alors l'image en pleine qualité.
- **Réception automatique des images hybrides EasyPal / QSSTV** : quand une station EasyPal émet en hybride, HFImage décode l'annonce et télécharge l'image tout seul (case « Télécharger automatiquement » de l'onglet Réglages). L'image arrive comme les autres, marquée « EasyPal-HYB ».
- La liste **Mode** reste disponible en mode hybride : « EasyPal » pour l'hybride façon EasyPal, les autres modes pour l'hybride HFImage habituel.
- En hybride EasyPal, l'image part en JPEG (EasyPal n'affiche ni AVIF, ni WebP).
- **Attention** : comme dans EasyPal, l'identifiant et le mot de passe FTP sont transmis dans l'annonce (simplement brouillés). Utilisez un **compte FTP dédié**, limité à un dossier. Ils ne doivent contenir ni accents ni caractères spéciaux.
- Les fichiers émis en mode EasyPal portent maintenant le nom de la photo.

## Version 0.52 — correction : blocage après une émission en mode EasyPal

- Correction : après une émission en mode EasyPal (terminée ou arrêtée), le waterfall et les boutons restaient bloqués. C'est réparé.
- Plus sûr pour tous les modes : une erreur dans une mise à jour de la fenêtre est maintenant notée dans le journal, sans plus jamais figer le programme.

## Version 0.51 — mode EasyPal (expérimental) : échange d'images avec EasyPal et QSSTV

- Nouveau mode **EasyPal** dans la liste des modes d'émission : HFImage parle maintenant le mode image d'**EasyPal** et de **QSSTV** (HamDRM : 2,3 ou 2,5 kHz, modes A / B / E, QAM 4 / 16 / 64). On peut envoyer des images aux stations qui utilisent encore EasyPal, et recevoir les leurs.
- **Réception automatique** : les images EasyPal sont décodées en même temps que les modes DATAC, sans rien régler. Elles arrivent dans la fenêtre RX et la galerie comme les autres, avec l'indicatif et le mode (ex. « EasyPal B/2.5/Hi/16/Long »).
- Réglages du mode EasyPal dans l'onglet TX : mode A / B / E, QAM, largeur, protection (HI / LO) et **Reed-Solomon** RS1 à RS4, comme dans EasyPal. Image en **JPEG 2000** (le format d'EasyPal), taille choisie pour tenir dans la durée demandée.
- **BSR / FIX** compatibles EasyPal : bouton BSR pour demander les segments manquants d'une image EasyPal incomplète ; quand une station EasyPal demande des segments de votre image, le bouton FIX les renvoie (ou automatiquement, comme pour les modes DATAC).
- Images EasyPal aussi décodées par « Décoder un fichier WAV » et « Relire RX ».
- Mode **expérimental** : il reprend le modem de QSSTV, compatible avec EasyPal, mais n'a pas encore été essayé sur l'air avec des stations EasyPal. Merci de signaler vos essais !

## Version 0.50 — taille du texte en points, séparateur Stations / Rx Ok

- Taille du texte en points : 8, 9 (normale), 10, 11, 12, 13, 14 (menu Réglages → Police et taille du texte, et Réglages → Apparence). Les anciens réglages sont convertis (Petite 8, Normale 9, Grande 11, Très grande 13).
- Séparateur réglable à la souris entre la liste Stations et la liste Rx Ok ; la position est gardée d'une session à l'autre (« Disposition d'origine des fenêtres » la remet par défaut).
- La barre de défilement de la liste Stations et la légende restent toujours visibles.

## Version 0.49 — texte en gras, taille dans le menu, « HYB » dans la liste des stations

- Nouveau menu **Réglages → Police et taille du texte** : « Texte en gras » et taille (Petite, Normale, Grande, Très grande), appliqués tout de suite à tout le programme. Case « Gras » aussi dans Réglages → Apparence. Le choix est gardé.
- Liste des stations : « F1ABL 7.058 HYB » (fréquence avec un point, puis HYB pour le mode hybride) ; légende « HYB = mode hybride ».

## Version 0.48 — carte : seulement les stations qui ont reçu l'image

- La carte des stations montre maintenant par défaut **seulement les stations qui ont reçu votre dernière image** (en vert, avec le trait depuis votre station) ; les stations simplement en ligne ou entendues n'y sont plus.
- Nouvelle case « Aussi les autres stations (en jaune) » pour les rajouter ; le choix est gardé.
- La carte se base sur votre dernière image émise, même si une image reçue entre-temps a changé la liste Rx Ok.
- « Coller la carte dans la fenêtre TX » envoie donc une carte avec uniquement les stations qui vous ont reçu.

## Version 0.47 — fréquence devant le H dans le panneau Stations

- La fréquence est maintenant toujours affichée devant le H (« F1BAL 14,230H »), sur la largeur d'origine de la liste.
- Une station en ligne qui ne publie pas sa fréquence (CAT non branché chez elle) montre la fréquence où on l'a entendue par radio, au lieu de « — ».

## Version 0.46 — les stations voient qui est en mode hybride

- La présence Internet indique maintenant si « Mode hybride » est coché ; c'est republié dès qu'on coche ou décoche.
- Panneau Stations : **H** et couleur bleue pour une station en mode hybride (présence Internet, ou annonce / image hybride entendue par radio dans la dernière demi-heure). Légende sous la liste : « * = en émission    H = mode hybride ».
- Le double-clic sur une station et la carte indiquent « en mode hybride (image par Internet) ».
- Les correspondants doivent avoir la version 0.46 pour voir votre mode hybride par Internet.

## Version 0.45 — passage hybride ↔ normal corrigé

- Le format est maintenant mémorisé séparément pour la radio et pour l'hybride : « original » choisi en hybride (photo pleine qualité, GIF animé) ne reste plus en radio, où une grosse photo demandait des heures et laissait l'aperçu vide.
- Le bouton « Répéter l'annonce » de l'hybride redevient « Compléter » en mode normal.
- Cocher ou décocher « Mode hybride » pendant une émission est pris en compte à la fin de l'émission : l'émission suivante part bien dans le mode coché.
- Une photo ouverte en radio après un SVG repasse en avif au lieu de rester en « original ».
- Message plus clair quand l'image n'est pas prête à émettre.

## Version 0.44 — version pour Windows 7 et 8

- Nouveau fichier **HFImage_F4GOP_Win7.exe** dans chaque version, pour **Windows 7 SP1 et Windows 8 (64 bits)**. La version normale (HFImage_F4GOP.exe, Windows 8.1 / 10 / 11) ne change pas.
- Même programme, compilé avec Python 3.8 et des bibliothèques compatibles ; la CRT universelle de Windows est embarquée.
- La version Windows 7 se met à jour toute seule avec HFImage_F4GOP_Win7.exe (jamais avec l'exe normal) ; Infos → À propos indique « (Windows 7 / 8) ».
- Seule différence : les images SVG reçues ne s'affichent pas (elles sont enregistrées).
- Chaque fabrication vérifie qu'aucune DLL n'appelle de fonction propre à Windows 8 ou plus récent, puis lance l'autotest.

## Version 0.43 — accusé de réception des messages

- Un message texte seul bien reçu est maintenant confirmé à l'émetteur, comme une image : ACK radio en DATAC0 (si « ACK auto » est coché) et confirmation par Internet (si le réseau est actif).
- Fenêtre Envoi texte : nouvelle liste **Messages envoyés — reçus par** : « ✓ F1BAL (+8 dB) 11:00 » en vert, « en attente de l'accusé… » en orange, « pas d'accusé de réception » en rouge après 3 minutes.
- Ligne verte « ✓ F1BAL a bien reçu votre message » dans le cadre Messages reçus et dans le journal des stations.
- La fenêtre Envoi texte reste ouverte après « Envoyer le texte seul » pour suivre l'accusé.
- Le texte joint à une image est confirmé avec l'image.

## Version 0.42 — heure de Windows dans tout le programme

- Toutes les heures affichées suivent maintenant l'heure de Windows (heure d'été comprise) : journal des stations, liste des stations entendues, messages, bandeau « Mes conditions de trafic », cartes QSL, Digi-Sites.
- Un clic sur l'horloge permet toujours de passer en UTC ; le choix vaut alors pour tout le programme (heures suivies de « UTC »).
- Le fichier stations.csv reste en UTC.

## Version 0.41 — horloge à l'heure de Windows

- L'horloge du programme affiche maintenant l'heure de Windows (heure locale, heure d'été comprise).
- Un clic sur l'horloge passe à « heure de Windows + UTC », puis « UTC seule » ; le choix est gardé.
- Les messages reçus sont horodatés à l'heure de Windows (avec l'UTC entre parenthèses dans la fenêtre Message reçu).
- Le journal des stations et les cartes QSL restent en UTC.

## Version 0.40 — fenêtre « Message reçu »

- Quand un correspondant envoie un message (texte seul ou joint à une image), une fenêtre s'ouvre au premier plan, avec un bip et le clignotement de la barre des tâches.
- Indicatif (complété dès que l'identification arrive), heure UTC, mode, SNR, texte en grand, vignette de l'image jointe.
- Flèches pour revoir les messages de la session ; boutons Répondre… (envoi de texte prérempli), Copier, Fermer.
- Options « Ouvrir à chaque message reçu » et « Bip » ; menu Action → Messages reçus…, ou double-clic dans le cadre des messages.

## Version 0.39 — police et couleurs du bandeau « Mes conditions de trafic »

- Choix de la police (toutes les polices installées sur Windows), gras, italique.
- Couleur du texte, couleur à part pour l'indicatif, couleur du contour (ou sans contour), couleur et opacité du fond, filet de couleur au bord du bandeau.
- Modèles tout prêts : classique, jaune et rouge, vert radio, noir sur blanc, sans fond.

## Version 0.38 — image du correspondant dans l'image TX

- Comme EasyPal, on peut répondre avec l'image reçue du correspondant incrustée dans la sienne, avec le report :
  - Galerie → clic droit → **Répondre avec cette image** ;
  - ou case **Image du correspondant** dans l'onglet TX, et bouton « … » pour choisir l'image reçue, le coin, la taille.
- Cadre blanc, ombre, légende « de F4EMK — +12 dB » (le SNR mesuré en recevant sa station ; affichage du report au choix).
- Se combine avec « Mes conditions de trafic ». Le report est maintenant aussi gardé dans la galerie.

## Version 0.37 — mes conditions de trafic sur l'image

- Case **Mes conditions de trafic** dans l'onglet TX (et bouton « … », ou menu Images → Mes conditions de trafic…) : un bandeau est incrusté sur l'image émise.
- Contenu au choix : indicatif, locator, QTH, poste (lu par CAT si le champ est vide), puissance, antenne, fréquence (CAT), date et heure UTC, texte libre.
- Position en bas ou en haut, trois tailles de texte, aperçu en direct. Le bandeau fait partie de l'image : visible chez tous les correspondants.

## Version 0.36 — ménage

- Vérification des commandes en double : aucune fonction définie deux fois ; les doublons restants sont voulus (même action dans un menu et sur un bouton, comme dans EasyPal).
- 4 traductions présentes deux fois supprimées (« Annonce hybride » avait même deux traductions allemandes différentes).
- Mode d'emploi : l'enregistrement d'une réception se fait par WAVE → « ● Enregistrer RX » (le bouton WAVE ouvre la fenêtre des fichiers WAV).

## Version 0.35 — image dans le waterfall

- Comme EasyPal, une **image** (photo, logo, carte QSL) peut être dessinée dans le waterfall du correspondant : Action → Texte waterfall… → bouton **Image…** (« Texte » pour revenir au texte).
- Niveaux de gris rendus en dB (comme l'affichent les waterfalls), contraste automatique, option Négatif ; 96 colonnes sur 400–2600 Hz, environ 12 à 16 s pour une image.
- « Émission » l'envoie tout de suite ; « Sauve » en fait un WAV, proposé comme **begin.wav** joué avant chaque émission.

## Version 0.34 — envoi de fichiers

- Bouton **Envoyer un fichier…** (onglet TX, et menu Images) : n'importe quel fichier (texte, PDF, ZIP, journal ADIF…).
  - Compressé automatiquement quand il y gagne (un texte de 29 ko part en 9 ko).
  - Même protection que les images : code fontaine, robustesse Auto, BSR / FIX, ACK et Rx Ok.
  - La taille et la durée d'émission sont annoncées avant d'émettre (conseil du mode hybride au-delà de 10 minutes).
  - Avec le **mode hybride** coché, le fichier passe par Internet et seul le lien passe par radio.
- À la réception : le fichier est rangé sous son nom d'origine dans le sous-dossier **fichiers** du dossier des images reçues, signalé dans « Messages reçus », et s'ouvre par un double-clic dans l'historique.
- Les deux stations doivent avoir la version 0.34 ou plus récente.
- Mode d'emploi complété.

## Version 0.33 — mode d'emploi à jour

- Mode d'emploi (Infos → Mode d'emploi) mis à jour : reports en vrais dB et plafonds (+15 dB DATAC3 / DATAC0, +21 dB DATAC1X / DATAC1), réglage Site web / Digi-Sites (dossier vide = racine, exemple qsl.net).

## Version 0.32 — Site web / Digi-Sites : réglage plus simple

- « Dossier sur le serveur » vide = **racine du site**, comme EasyPal (ex. qsl.net : dossier vide, lien https://www.qsl.net/indicatif).
- Si une adresse web est collée par erreur dans « Dossier sur le serveur », elle est déplacée dans « Lien public » et le dossier remis à la racine, avec un message pour vérifier.
- « Envoyer la page maintenant » demande le lien public s'il manque.

## Version 0.31 — reports plafonnés là où la mesure sature

- Sur un signal fort, l'estimation de SNR des modes étroits (DATAC3, et DATAC0 des BSR / ACK) sature : quelques dixièmes de dB d'écart donnaient des reports exagérés (jusqu'à +25 dB en mode hybride, dont l'annonce passe en DATAC3, alors que le même lien donnait +12 dB en DATAC1).
- Les reports sont maintenant plafonnés au dernier point fiable de chaque mode : **+15 dB** en DATAC3 / DATAC0 (= 15 dB ou plus), +21 dB en DATAC1X / DATAC1 / DATAC4.

## Version 0.30 — reports en vrais dB

L'estimation de SNR du modem codec2 est comprimée : un signal à 12 dB réels était affiché vers 8,5 dB en DATAC1X et vers 6 dB en DATAC3, et elle sature sur les bons signaux. Les reports n'étaient donc pas comparables d'un mode à l'autre et sous-estimaient les bonnes liaisons.

- Chaque mode est maintenant **étalonné** (mesures au simulateur : sans évanouissement, CCIR bon et moyen). Le panneau, les reports (ACK, Rx Ok, Internet), la carte QSL, l'historique des stations et l'analyseur donnent le **SNR réel sur 3 kHz**.
- Exemples : DATAC1X 8,5 dB estimés → 11,6 dB ; DATAC1 4 dB → 5,4 dB ; DATAC3 6 dB → 11,9 dB.
- Le mode Auto reprend des seuils en vrais dB : **DATAC1X dès 9 dB, DATAC1 dès 5 dB**, DATAC3 en dessous ; robustesse 15 % avec 4 dB de marge, 25 % avec 2 dB, sinon 40 %.
- Les stations encore en 0.29 ou avant envoient des reports plus bas (estimation brute) : le mode Auto reste prudent avec elles, le temps qu'elles se mettent à jour.
- Mode d'emploi mis à jour.

## Version 0.29 — mode d'emploi PDF

- Menu **Infos → Mode d'emploi (PDF)** : un guide de 13 pages, en français, avec captures d'écran :
  installation et mises à jour, premier réglage (station, audio, poste radio), réception, envoi d'images, mode Auto et robustesse, tableau des modes, stations en ligne et carte, mode hybride et Digi-Sites, bruit / QSB / QRM et analyseur, problèmes fréquents.
- Le PDF est aussi sur GitHub : `docs/HFImage_mode_emploi.pdf`.

## Version 0.28 — analyseur de réception, mode Auto mieux calé

- **Fichiers → Analyser un enregistrement WAV…** : on relit un enregistrement (bouton WAVE) et HFImage dit ce qui s'est passé :
  - niveau d'entrée (écrêtage, trop faible) ;
  - brouillage étroit (porteuse, CW, RTTY) : fréquence et part du temps ;
  - pour chaque mode : trames justes / perdues, SNR médian, mini / maxi, décalage de fréquence entre les postes ;
  - pertes groupées (QSB) ou isolées ;
  - ce que le coupe-QRM a sauvé (comparaison avec / sans) ;
  - le mode conseillé pour ce lien.
  Graphique du SNR de chaque trame (juste / perdue) avec les seuils des modes. « Copier le rapport » pour l'envoyer par message.
- **Mode Auto recalé** : le SNR affiché par le modem (reports, panneau) est une estimation qui sous-estime nettement les bons signaux (12 dB réels → environ 8,5 dB affichés). Les seuils du mode Auto sont maintenant exprimés dans cette même échelle : DATAC1X dès 6,5 dB affichés (au lieu de 10), DATAC1 dès 3,5 dB (au lieu de 5). Résultat : DATAC1X, donc des images plus nettes, est choisi beaucoup plus souvent quand le lien le permet.

## Version 0.27 — couleur du texte

- Réglages → Apparence → **Couleur du texte** : « Choisir… » pour prendre n'importe quelle couleur, « Couleur du thème » pour revenir à l'origine.
- La couleur s'applique aux textes de toutes les fenêtres (panneau, boutons, listes, journal, onglets, réglages) et se combine avec tous les thèmes, y compris Nuit. Les textes colorés exprès (alertes en rouge, textes blancs sur les bandeaux) gardent leur couleur.
- Après une mise à jour, l'explorateur Windows est prévenu : la nouvelle icône s'affiche sans redémarrer.

## Version 0.26 — nouvelle icône

- Nouvelle icône : une photo avec des ondes radio sur fond vert, et l'indicatif **F4GOP** sur les grandes tailles (bureau, explorateur). Les petites tailles (barre des tâches, barre de titre) gardent seulement le dessin, pour rester lisibles.
- L'icône apparaît sur l'exe, dans la barre de titre, la barre des tâches et toutes les fenêtres du programme.

## Version 0.25 — images en ligne sur votre site (Digi-Sites)

Comme EasyPal, HFImage peut mettre vos images en ligne sur votre site web, pour qu'elles apparaissent dans **Digi-Sites** et sur votre page.

- Menu **Images → Site web / Digi-Sites…** (ou bouton dans Réglages → Mode hybride).
- Chaque image reçue est envoyée par FTP sous le nom **image1.jpg** ; les précédentes glissent d'un cran (image2, image3… jusqu'au nombre choisi : 10, 20, 30 ou 50).
- Vos images émises vont dans **TX1.jpg … TX5.jpg** (option).
- Chaque image porte une étiquette : indicatif, date et heure UTC, mode, bande.
- Une page **hfimage.html** (rafraîchie toutes les 5 minutes) présente les images reçues et émises, et **list.txt** donne les 10 dernières stations.
- Liste d'indicatifs à ne pas mettre en ligne. Vos propres images entendues en retour ne sont pas publiées.
- Utilise le serveur FTP déjà réglé pour le mode hybride, dans un dossier à part (par défaut `dsstv`).
- Dans Digi-Sites : Setup → Edit site, et donnez l'adresse de la page (affichée dans la fenêtre).
- Envoi en tâche de fond : la réception n'est jamais ralentie ; en cas de coupure Internet, l'erreur est notée dans le journal.

## Version 0.24 — images à nouveau nettes en mode Auto

En 0.22/0.23, sans report, le mode Auto prenait DATAC1 avec 40 % de redondance : l'image était deux fois plus petite qu'avant (environ 8 ko au lieu de 16 ko en 2 minutes), donc nettement moins nette.

- Sans report, le mode Auto reprend **DATAC1X**, le mode rapide des images nettes. Il ne descend en DATAC1 ou DATAC3 que si les reports des stations sont faibles.
- Nouvelle robustesse **« Auto (selon les reports) »**, par défaut : la redondance s'adapte à la marge entre le report le plus faible et le seuil du mode :
  - lien confortable (4 dB de marge ou plus) ou pas de report : 15 % ;
  - lien juste (2 à 4 dB de marge) : 25 % ;
  - lien à la limite : 40 %.
- Exemple en 2 minutes (photo 800×600, aperçu rapide compris) : sans report ou à +16 dB, 12,9 ko (q38) au lieu de 8,4 ko en 0.23 ; à +11 dB, 10,1 ko avec 40 % de redondance.
- Les réglages fixes (Faible, Normale, Forte, Très forte) restent disponibles.

## Version 0.23 — coupe-QRM à la réception

Constat au simulateur : une simple porteuse (CW, « birdie ») aussi forte que le signal, du RTTY dans la bande, ou une BLU forte juste à côté faisaient perdre **toutes** les trames, quel que soit le mode.

- Nouveau **coupe-QRM** devant chaque démodulateur (Réglages → Audio, activé par défaut) :
  - tout ce qui est hors de la bande du mode est effacé (BLU voisine, signaux forts à côté) ;
  - dans la bande, les raies qui dépassent le signal OFDM de plus de 10 dB sont effacées (porteuses, CW, RTTY). Les porteuses touchées deviennent des « trous » que le code correcteur répare.
- Mesures (SNR 12 dB, 24 trames) : porteuse +15 dB 0 % → 88-100 % ; BLU voisine +20 dB 0 % → 88-96 % ; CW +10 dB 0 % → 70-90 % ; RTTY +6 dB 0 % → 60-70 %. Sans QRM, quasiment aucune perte.
- Fonctionne avec toutes les versions de l'émetteur (rien ne change à l'émission). Peu gourmand (~2 % d'un processeur).

## Version 0.22 — meilleure tenue au bruit et au QSB

Mesures au simulateur (évanouissement « moyen ») : DATAC1X a besoin d'environ 9-10 dB, DATAC1 de 5 dB, DATAC3 tient vers 0 dB. Avec seulement 10 % de redondance, une image ne passait pas en une fois dès que le QSB faisait perdre plus d'une trame sur dix.

- **Mode « Auto »** (nouveau réglage par défaut) : le mode est choisi d'après le **report le plus faible** des stations qui ont reçu vos images ces 45 dernières minutes (Rx Ok) :
  - 10 dB et plus : DATAC1X (rapide) ;
  - de 5 à 10 dB : DATAC1 ;
  - moins de 5 dB : DATAC3.
  Sans report, HFImage prend le SNR des stations entendues, sinon DATAC1. Le choix et sa raison sont affichés sous l'image (« Mode Auto → DATAC1 (report le plus faible +7 dB) »). Si les reports changent avant l'émission, l'image est refaite pour le bon mode.
- **Robustesse** (remplace « Redondance % ») : Faible 15 %, **Normale 40 %** (défaut), Forte 70 %, Très forte 100 %. Plus de trames de secours : l'image passe en un seul coup malgré le QSB, un peu moins détaillée pour la même durée.
- Les anciens réglages DATAC1X et 10 % passent automatiquement en Auto et Normale (40 %). On peut toujours choisir un mode fixe.

## Version 0.21 — poste radio comme WSJT-X

Nouvelle fenêtre **Réglages → Poste radio…** (aussi dans le menu Réglages), sur le modèle de l'onglet Radio de WSJT-X :

- **Liste de tous les postes connus** : plus de 300 modèles (Icom, Yaesu, Kenwood, Elecraft, Xiegu, FlexRadio, Ten-Tec…), avec une case de recherche.
- Liaisons possibles :
  - **Kenwood en direct** (TS-990S, TS-890S, TS-590, TS-2000, TS-480 : rien à installer) ;
  - **Hamlib** pour tous les autres postes. HFImage lance Hamlib (`rigctld`) en arrière-plan. Hamlib 4.6.5 est téléchargé une seule fois depuis GitHub (3 Mo, empreinte SHA-256 vérifiée) avec le bouton « Installer Hamlib ». Celui de WSJT-X ou de JTDX est utilisé s'il est déjà là ;
  - **OmniRig** (Rig 1 / Rig 2), pour partager le poste avec d'autres logiciels ;
  - **FLRig** ;
  - **Hamlib NET rigctl** (serveur rigctld déjà lancé) ;
  - **Aucun** (pas de CAT).
- **Port série complet** : vitesse, bits de données, bits de stop, contrôle de flux (aucun, XON/XOFF, matériel), DTR / RTS forcés.
- **PTT** : VOX, CAT, DTR ou RTS. DTR / RTS peuvent être sur un **autre port COM** (interface à côté du poste).
- **Source audio en émission** : arrière / data (audio USB, ACC) ou avant / micro. Pour les Kenwood, cela remplace la commande `TX1;` / `TX0;`.
- **Mode** mis par CAT avant chaque émission : Aucun, USB ou Data / Pkt.
- **Intervalle d'interrogation** du poste (fréquence et mode).
- Boutons **Tester le CAT** et **Tester le PTT** : vert si ça marche, rouge sinon, avec le message d'erreur.
- Les réglages des versions précédentes (Kenwood, PTT CAT / RTS / DTR) sont repris automatiquement.

Nouvel onglet **Galerie** (comme « 30 dernières Rx / TX » d'EZPix) :

- mosaïque des **dernières images reçues** (« de F4EMK ») et des **dernières images envoyées** (30, 60 ou 100) ;
- clic : l'image s'affiche dans l'onglet RX ; double-clic : plein format ; clic droit : renvoyer l'image (onglet TX), voir la station sur la carte, ouvrir le dossier, retirer de la galerie ;
- les images reçues avant cette version sont reprises automatiquement ; les images envoyées sont gardées dans le sous-dossier `envoyees`.

Mise à jour automatique : HFImage revérifie GitHub toutes les 3 heures quand il reste ouvert, et note dans le journal si la vérification échoue (pare-feu, antivirus, pas d'Internet).

## Version 0.20 — mise à jour automatique

- Au démarrage, HFImage regarde sur GitHub (page « Releases » du projet) s'il existe une version plus récente.
- Si oui, un **bandeau orange** apparaît en haut de la fenêtre : « Nouvelle version … disponible — cliquez ici pour mettre à jour ».
- Au clic :
  - affichage des nouveautés et confirmation ;
  - téléchargement avec progression dans le bandeau ;
  - **vérification de la taille et de l'empreinte SHA-256** (un fichier abîmé est refusé, l'exe en place n'est pas touché) ;
  - remplacement de l'exe et **redémarrage automatique**. L'ancien exe est effacé au démarrage suivant.
- Le ✕ ferme le bandeau pour la session. Menu Infos → « Rechercher une mise à jour » et « Page du programme sur GitHub ».
- Réglages → Internet : case « Vérifier les mises à jour au démarrage (GitHub) ».
- Seuls les fichiers publiés dans les Releases de `f4gopdenis-cyber/HFImage_F4GOP` sont acceptés.
- Lancé depuis les sources Python, le bandeau ouvre simplement la page de la nouvelle version.

## Version 0.19 — message « poste pas en mode DATA »

Avec la commande PTT **TX1;** (DATA SEND), un Kenwood n'émet l'audio USB qu'en mode DATA : HFImage vérifie le mode avant d'émettre. Le message ne revient plus à chaque émission :

- **Trois choix** :
  - **Passer en USB-DATA et émettre** : le programme met le poste en USB-DATA1 par CAT et relit le mode pour vérifier (TS-990 : `OM0D;` ; TS-890 : `OM02;` + `DA1;` ; autres Kenwood : `MD2;` + `DA1;`) ;
  - **Émettre quand même** ;
  - **Annuler**.
- Case **« Ne plus me demander »** : le choix est retenu.
- Réglages → PTT → « Poste pas en DATA avant d'émettre » (Demander / Passer en USB-DATA automatiquement / Émettre sans rien dire) pour changer ce choix.
- Poste réglé pour émettre l'audio USB **sans** le mode DATA : choisissez la commande **TX0;**. La vérification n'est alors plus faite.

## Version 0.18 — style de la carte QSL

Dans la fenêtre **Carte QSL** (bouton IMG/QSL), nouvelle partie « Style de la carte », avec un **aperçu en direct** à droite :

- **Police** : Arial, Arial Black, Segoe UI, Verdana, Tahoma, Trebuchet MS, Georgia, Times New Roman, Impact, Comic Sans MS, Courier New, Consolas.
- **Couleurs**, chacune à cliquer pour ouvrir le nuancier : indicatif, texte, locator / correspondant, bandeaux.
- **Taille de l'indicatif** et **opacité des bandeaux** (de transparent à opaque), réglées par curseur.
- « Style d'origine » pour revenir au style de départ.
- Le style choisi est gardé pour les cartes suivantes.

## Version 0.17 — couleurs et police au choix

Réglages → **Apparence**. Les changements s'appliquent tout de suite, sans redémarrer, et sont gardés pour la prochaine ouverture.

- **Couleurs** :
  - thèmes Vert EasyPal (d'origine), Bleu, Gris, Sable, Bordeaux, Violet ;
  - **Nuit** : fond sombre et texte clair, moins éblouissant pour le trafic de nuit. L'image et le waterfall restent sur fond noir ;
  - **Couleur personnalisée…** : n'importe quelle couleur, choisie dans le nuancier Windows ; toutes les nuances du programme en sont dérivées.
- **Police** : celle de Windows par défaut, ou Segoe UI, Arial, Tahoma, Verdana, Calibri, Trebuchet MS, Times New Roman, Georgia, Consolas, Courier New. Seules les polices présentes sur le PC sont proposées.
- **Taille** : Petite, Normale, Grande, Très grande. Avec une police plus grande, la colonne de gauche s'élargit d'elle-même pour que les boutons restent lisibles.
- Les listes Stations / Rx Ok gardent une police à chasse fixe, pour que les colonnes restent alignées.

## Version 0.16 — fenêtre et zones réglables

- La fenêtre principale s'agrandit, se réduit (jusqu'à 900×600) ou se met en plein écran.
- **Séparateurs à faire glisser à la souris**, comme dans EasyPal :
  - entre la colonne verte de gauche et l'image ;
  - entre le waterfall et les listes Stations / Rx Ok ;
  - entre l'image reçue et la colonne Historique / Messages ;
  - entre l'Historique et les Messages ;
  - au-dessus du journal.
- Le waterfall, le panneau et les listes suivent la taille choisie.
- La taille de la fenêtre et des zones est **retrouvée à la prochaine ouverture**, y compris le plein écran.
- Réglages → « Disposition d'origine des fenêtres » pour revenir à la présentation de départ.

## Version 0.15 — reports visibles aussi en réception (Rx Ok comme EasyPal)

- La liste **Rx Ok** montre les stations qui ont reçu **l'image en cours**, avec leur report, **chez toutes les stations** :
  - chez l'émetteur : les reports en dB de tous ceux qui ont reçu son image (par Internet et par ACK radio) ;
  - chez une station qui reçoit : **son propre report**, plus ceux des autres stations qui ont reçu la même image.
- Les confirmations sont diffusées à toutes les stations en ligne ; chacune les classe d'après le numéro de l'image. Ça marche même si l'indicatif de l'émetteur n'est pas encore arrivé.
- La liste repart à zéro à chaque nouvelle image émise ou reçue.
- Compatible avec la 0.14 côté émetteur. Pour voir les reports en réception, il faut la 0.15.

## Version 0.14 — stations en ligne par Internet (comme EasyPal)

- **Dès l'ouverture du programme**, chaque HFImage se signale sur Internet avec son indicatif, son locator et sa fréquence (lue par CAT). Toutes les stations qui ont HFImage ouvert apparaissent aussitôt dans la liste « Stations », avec leur fréquence, sans rien émettre par radio.
- Une station en train d'émettre est affichée **en rouge avec une « * »**. À la fermeture du programme, elle disparaît de la liste (même en cas de plantage, au bout de quelques minutes au plus).
- Les stations seulement entendues par radio restent dans la liste, en gris-vert.
- **Rx Ok par Internet** : quand une station a reçu votre image, elle vous le confirme aussi par Internet, avec son report. La liste Rx Ok se remplit même si l'ACK radio est perdu, et même si la trame d'identification n'est pas arrivée chez elle : l'image est reconnue à son numéro.
- La carte des stations montre aussi toutes les stations en ligne, avec leur locator.
- Le serveur est un serveur **MQTT public** (`broker.hivemq.com`, port 1883), sans inscription ni mot de passe :
  - seuls l'indicatif, le locator, la fréquence et l'état réception/émission sont partagés ;
  - réglages : Réglages → « Internet : stations en ligne » (activer/désactiver, serveur, port, état de la connexion) ;
  - si un pare-feu bloque le port 1883 : 8883 (chiffré) ou 8000 (web) ;
  - **toutes les stations doivent utiliser le même serveur** (et la version 0.14).
- L'autotest (`--selftest`) indique si le serveur de présence est joignable depuis votre PC.

## Version 0.13 — carte des stations (façon « Digi-Sites » d'EasyPal)

- **Double-clic sur une station** dans les listes « Stations » ou « Rx Ok » : la carte s'ouvre, centrée sur vous et sur elle. Accès aussi par le menu Action → « Carte des stations… » ou un clic droit sur les listes.
- **Votre station** : étiquette blanche, placée d'après le locator des Réglages.
- **Stations qui ont reçu votre image** : étiquettes vertes, reliées à vous par un trait (arc de grand cercle).
- **Stations seulement entendues** : étiquettes jaunes. Case « Stations entendues aussi » pour les afficher ou non.
- Clic sur une station : locator, distance, azimut, report, heure et fréquence, en bas de la fenêtre.
- Vues : Toutes les stations, Europe, France, Monde, Amérique du Nord, Atlantique Nord, Asie, Océanie.
- Bouton gauche maintenu pour déplacer la carte, molette pour zoomer.
- **« Coller la carte dans la fenêtre TX »** : la carte devient l'image à émettre, comme dans EasyPal.
- **Positions des stations** :
  - l'ACK transporte maintenant le carré de locator (4 caractères), la trame d'identification de fin d'image et la présence QRV le locator complet ;
  - les locators reçus sont gardés d'une session à l'autre (`Documents\HFImage\locators.json`).
- Fond de carte dessiné par le programme à partir de **Natural Earth** (domaine public) : pays, frontières, lacs, villes, méridiens. Fichier `carte.bin` de 144 Ko, généré par `build_map.py`.

## Version 0.12 — listes « Stations » et « Rx Ok » (façon EasyPal)

En bas de la colonne verte de gauche, toujours visibles :

- **Stations (n) - fréquence** : les stations entendues qui utilisent HFImage, avec la fréquence du poste au moment où on les a entendues (lue par CAT, sinon « — »).
  - Elles sont repérées à chaque image, annonce hybride, BSR, ACK ou présence reçus.
  - Classement alphabétique ; en vert vif si entendue depuis moins de 2 min, en gris après 30 min ; retirée au bout de 2 h.
  - Double-clic : détails dans le journal (locator, heure, SNR, dernier événement).
- **Rx Ok (n)** : les stations qui ont bien reçu **votre** image, avec leur **report** (SNR mesuré chez elles). La liste repart à zéro à chaque nouvelle image.
- L'**ACK** automatique contient maintenant le report du correspondant. Il est aussi envoyé après une image **hybride** téléchargée, une fois l'annonce terminée.
- Nouvelle trame de **présence (QRV)**, environ 2 s en DATAC0 : indicatif + locator, pour apparaître dans les listes des autres sans envoyer d'image. Menu Action → « Signaler ma présence (QRV) », ou clic droit sur les listes.
- Toutes les stations doivent avoir la 0.12 pour le report dans l'ACK et la présence QRV. Les versions précédentes reçoivent toujours les images.

## Version 0.11 — GIF animés en hybride, format png retiré

- **Formats** : avif, webp, **jpg**, original. Le png a été retiré de la liste ; une ancienne configuration en png repasse en avif.
- **GIF animés en mode hybride** :
  - ouvrez un .gif animé et cochez « Mode hybride » : le GIF est déposé tel quel sur votre serveur, l'animation est conservée ;
  - seul le lien passe par radio (annonce DATAC3 d'environ 11 s) ;
  - réglage « GIF animé : taille max (ko) » (2000 par défaut, onglet Réglages → Hybride). Un GIF plus lourd est réduit automatiquement en gardant l'animation : moins de couleurs, plus petit, puis une image sur deux si besoin ;
  - l'animation est jouée dans l'aperçu d'émission, et chez le correspondant dans la fenêtre de réception et dans l'historique ;
  - un double-clic ouvre le .gif dans la visionneuse Windows ;
  - sans le mode hybride, seule la première image du GIF part par radio (le journal le signale).

## Version 0.10 — images nettes en un temps raisonnable (façon EasyPal)

- **Nouveau mode DATAC1X (rapide)**, ajouté à libcodec2 (`hfi_modes.c`) :
  - même structure que DATAC1 (QPSK, pilotes, rafales), mais 35 porteuses (2,2 kHz de large, comme EasyPal) et un code LDPC long DVB-S2 de rendement 0,6 ;
  - **1 420 bit/s utiles, 1,6 × DATAC1** ;
  - sur canal simulé : 100 % des trames reçues dès 9 dB (évanouissements « good ») et dès 12 dB (« moderate ») ; environ 3 dB de plus que DATAC1 ;
  - quand les conditions sont mauvaises, revenir à DATAC1. La réception écoute tous les modes à la fois.
- **Nouveaux réglages par défaut : DATAC1X, 2 min.**
  - Une photo arrive en 800×600 nette, environ 13 Ko avec l'aperçu, 16 Ko sans.
  - Avant : DATAC1, 60 s, soit 480×360 en 4 Ko.
  - Une ancienne configuration restée sur DATAC1 / 60 s passe automatiquement aux nouveaux réglages.
- **Formats** : avif, webp, **jpg**, original.
- Recherche plus fine de la qualité : le temps d'émission est mieux rempli.
- **Important** : les deux stations doivent avoir la version 0.10 pour le mode DATAC1X.

## Version 0.9 — JPEG / JPG et SVG

- **Ouvrir** accepte JPG / JPEG, PNG, **SVG / SVGZ**, GIF, WEBP, AVIF, BMP, TIFF.
- **Format d'émission** (onglet TX) :
  - **avif** : le plus compact, idéal en HF ;
  - **webp** ;
  - **jpeg** : lisible partout, mais demande nettement plus d'octets que l'AVIF pour la même image ;
  - **original** : le fichier part **tel quel**, sans recompression. Un JPG reste un .jpg identique octet pour octet chez le correspondant.
- **SVG** :
  - le dessin vectoriel est envoyé en texte, nettoyé et compressé (souvent quelques centaines d'octets : une carte QSL simple ≈ 490 octets, 25 s en DATAC3) ;
  - la station qui reçoit enregistre le .svg et l'affiche redessiné en 1280 px, net ;
  - à l'ouverture d'un SVG, le format « original » est choisi automatiquement. On peut aussi l'envoyer converti en avif / jpeg.
- En **hybride**, le SVG est déposé en clair sur le serveur, lisible directement dans un navigateur.
- Le fond de la carte QSL peut être un SVG.
- Fichiers reçus : la bonne extension (.jpg, .svg, .png…), plus un .png pour l'affichage.

## Version 0.8 — texte dans le waterfall, begin.wav / end.wav

- Le bouton **WAVE** ouvre la fenêtre **Lire fichier Wave**. Elle liste les WAV du dossier `Documents\HFImage\wav` et propose :
  - Mettre comme / Retirer « begin.wav » et « end.wav » ;
  - ÉMISSION, SORTIE, Effacer, Renommer, Importer, Dossier ;
  - Enregistrer RX.
- **begin.wav** part avant chaque émission (image, texte, hybride). **end.wav** part après. Ni l'un ni l'autre n'est envoyé avec les FIX.
- La fenêtre **Texte waterfall** (bouton dans WAVE, ou menu Action) contient :
  - le texte sur plusieurs lignes et un aperçu de ce qui s'affichera chez le correspondant ;
  - Wav Volume, la fonte et Négatif ;
  - **Émission** (envoi direct) et **Sauve**, qui enregistre le WAV et propose de le mettre comme begin.wav.
- Le texte occupe 400–2600 Hz, soit toute la bande SSB utile. Une ligne de pixels dure 0,2 s, ce qui donne des lettres hautes ; « F4GOP / IN98QR » dure environ 8 s.
- Pour qu'il soit bien visible chez le correspondant, chaque pixel a une puissance constante. Le signal est légèrement écrêté (+3 à +4 dB de puissance moyenne), puis filtré : rien ne sort de la bande.
- Un begin.wav fait avec une version précédente doit être refait : Texte waterfall → Sauve.

## Version 0.7 — langues, fréquence du poste, report QSL

- **Langues** : français, English, Deutsch, Español, Italiano (Réglages → Station →
  « Langue / Language »). Changement immédiat, sans redémarrer ; au premier lancement, la
  langue de Windows est prise. Menus, boutons, panneau, messages du journal, fenêtres et
  carte QSL sont traduits.
- **Fréquence du poste** (lecture CAT `FA;` chaque seconde, mode par `SF0;`/`OM0;`) : affichée
  en haut du panneau (ex. 14.233.000, USB-DATA1 · 20 m) et dans la barre d'état ; notée dans
  le journal des stations. Case « Afficher la fréquence du poste (CAT) » dans Réglages → PTT.
  La même liaison sert au PTT : le port COM n'est ouvert qu'une fois.
- **Carte QSL** : le report est rempli automatiquement avec le SNR mesuré sur la dernière
  image reçue de la station (« SNR -4 dB »), la fréquence avec celle du poste ; changer
  l'indicatif du correspondant met le report à jour.

## Version 0.6 — disposition façon EasyPal

- **Barre de menus** : Réglages, Hybride, Action, Images, Fichiers, Effacer, Infos.
- **Colonne verte à gauche** : panneau d'état (indicatif, RX/SNR, TX/RX, voyants), grille de
  boutons (ÉMISSION/STOP, Relire RX, FIX, BSR, Accord, ID, Envoi Texte, WAVE, Écoute,
  Txt inclus, Log Station, IMG/QSL, Image…, Hybride, Réglages, Dossier), puis spectre et
  waterfall sur toute la hauteur.
- **À droite** : onglets **RX** (dernière image en grand, historique, messages) et **TX**
  (réglages d'émission sur deux lignes, image à émettre en grand, infos et boutons en bas),
  **Stations**, **Simulation** ; journal et barre d'état avec l'heure UTC en bas.
- **Réglages** (station, audio, PTT, serveur hybride, dossier) dans une fenêtre séparée ;
  **Envoi Texte** aussi.
- L'écoute démarre toute seule au lancement si l'entrée audio est réglée ; l'onglet RX
  s'affiche à chaque image reçue, l'onglet TX pendant une émission.

## Version 0.5 — fonctions façon EasyPal

### Grand format
- Largeur jusqu'à **1920 px** (ou « originale »), durée max jusqu'à **60 min** ; en « auto »,
  le programme prend la plus grande largeur qui garde une qualité correcte (q ≥ 30).
- Si la qualité est faible, il indique la durée nécessaire pour une bonne qualité à cette taille.
- **Aperçu rapide d'abord** (émissions de plus de 2 min) : une petite image (~1 ko) part en
  premier, les autres la voient au bout de ~20 s en DATAC1, puis l'image complète la remplace.
- Ordres de grandeur DATAC1 : 20 ko ≈ 4 min, 60 ko ≈ 10 min, 200 ko ≈ 33 min. En **hybride**,
  la taille ne compte plus (jusqu'à 2560 px / 5 Mo) : annonce radio de 11 s.
- Émission en flux : le son est fabriqué au fur et à mesure (pas des centaines de Mo en mémoire).
- Double-clic sur une image reçue : ouverture en plein format.

### BSR / FIX / ACK (onglet Stations)
- En réception, si une image est incomplète quand l'émetteur a fini, un **BSR** part
  automatiquement en DATAC0 (~2 s) avec le nombre de symboles manquants.
- L'émetteur (qui se remet à l'écoute après chaque émission) répond par un **FIX** :
  seulement des symboles nouveaux, utiles à toutes les stations (il regroupe les BSR reçus
  pendant 5 s et envoie le maximum demandé).
- Image complète → **ACK** : l'émetteur voit qui a reçu.
- Chaque automatisme se désactive (cases de l'onglet Stations) ; boutons **BSR** (Réception) et
  **FIX** (Stations) pour le faire à la main. Délai aléatoire avant BSR/ACK pour éviter les collisions.
- Journal des stations (heure UTC, indicatif, événement, mode, SNR) à l'écran et dans
  `Documents\HFImage\stations.csv`.

### Panneau d'état (onglet Réception)
Indicatif reçu, barres **RX** (dBFS) et **SNR**, colonnes **TX / RX** (mode, bande, débit, total,
segments OK, position), voyants **Signal / Sync / Trame / Image / BSR**.

### Texte
- **Envoyer le texte seul** : message court (~10 s en DATAC3), affiché dans « Messages reçus ».
- **Texte inclus avec l'image** : le texte voyage dans le même fichier que l'image.
- Les messages sont aussi enregistrés en `.txt` dans le dossier des images.

### Outils station
- **Accord (10 s)** : porteuse 1500 Hz à la crête du signal modem, pour régler l'ALC.
- **ID morse** (bouton, ou case « en fin d'émission ») : « DE indicatif » à 20 mots/min sur 1500 Hz.
- **● WAVE** : enregistre le son reçu (8 kHz) dans `Documents\HFImage\enregistrements`.
- **Relire RX** : redécode les 15 dernières minutes reçues (résultats dans « relecture »).
- **Carte QSL…** : carte 960×600 (photo de fond ou dégradé, indicatif, locator, correspondant,
  date UTC, fréquence, report, message), prête à émettre. Renseignez le **Locator** en haut.

### Essais réalisés
Deux stations réelles sous Windows (cartes son virtuelles) : image DATAC3 avec 2 trames perdues
→ BSR auto → FIX auto de 4 à 7 symboles → image + texte reçus → ACK reçu par l'émetteur.
Image DATAC1 de 4 min avec aperçu : aperçu à 20 s, image complète, ACK.


## Versions 0.1 à 0.4

- Prototype : modem OFDM codec2 (DATAC1 / DATAC3 / DATAC4), code fontaine GF(256), images AVIF / WebP, réception multi-modes.
- Exécutable Windows unique (PyInstaller).
- Sortie son fiable sur les codecs USB des Kenwood (lecture en mode « callback », repli MME → WASAPI → DirectSound).
- Waterfall.
- Mode hybride : image par FTP sur son hébergement web, seul le lien passe par radio.
