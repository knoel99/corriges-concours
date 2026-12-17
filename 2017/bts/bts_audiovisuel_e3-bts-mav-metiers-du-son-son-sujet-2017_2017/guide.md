# BTS Audiovisuel — e3 bts mav metiers du son — son sujet 2017 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

Le journal télévisé est produit en 1080/50i et diffusé en deux langues. Le même reportage doit fournir une archive multicanale du décollage et une version stéréo pour le direct. Sur le plateau, la présentatrice doit rester intelligible et le décor d’écrans doit s’accorder avec l’éclairage. La dernière étude porte sur ce que l’équipe entend en régie.

L’épreuve E3 du BTS Métiers de l’audiovisuel, option métiers du son, dure **6 h**, coefficient 4. La calculatrice autonome est autorisée. Prévoir deux copies distinctes et les trois documents réponses à joindre. Les repères sous les titres Q1 à Q80 sont ceux de l’énoncé, qui reprend sa numérotation au début de la physique.

| Copie et durée conseillée | Étude | Annexes et tracés |
|---|---|---|
| Technologie, 3 h | Q1 à Q20, prise de son et mixage | 1 à 4 |
| Technologie | Q21 à Q27, micro-cravate et HF | 5 et 6 |
| Technologie | Q28 à Q42, départ antenne et rappels | 7 à 12 |
| Physique, 3 h | Q43 à Q48, colorimétrie et réflexion | 13 et 14, DR1 et DR2 |
| Physique | Q49 à Q62, commande DMX | 15 et chronogrammes de la page 12 |
| Physique | Q63 à Q80, niveaux et acoustique | 16 et 17, DR3 |

**Gestion du temps.** En technologie, réserver environ 1 h 15 au reportage, 30 min à la captation du plateau et 1 h aux départs et à la sonorisation. En physique, prévoir 45 min pour les écrans, 50 min pour le DMX et 1 h 10 pour l’acoustique. Il reste 15 min par copie pour contrôler les unités et les documents à rendre.

Les lectures directes des fiches techniques (Q1, Q6, Q7, Q65) et les conversions binaires (Q49 à Q52) sont accessibles indépendamment des calculs plus longs. Les difficultés se concentrent sur le passage des signaux aux pistes, les débits après codage et la référence des pourcentages. Pour travailler une question, essayer d’abord la première indication, puis vérifier la solution avec l’annexe ouverte.

## Première partie — Technologie des équipements et supports

## 1. Reportage — Prise de son multicanale d’un décollage de fusée

Le premier contrôle porte sur le niveau acoustique admissible. Le second concerne la tension que la capsule délivre à la mixette. Une capsule peut respecter sa limite acoustique tout en saturant l’entrée suivante.

**Rappel de cours.** Un niveau de pression se mesure par rapport à $p_0=20\,\mu\mathrm{Pa}$.

$$L_p=20\log_{10}(p_{\mathrm{eff}}/p_0)$$

En champ libre, doubler la distance à une source ponctuelle divise sa pression par deux, ce qui fait perdre environ 6 dB. Le niveau électrique en dBu obéit à la même loi logarithmique pour les tensions, avec sa propre référence.

### Q1

**1.1 — Limite acoustique**

> [!INDICATION]
> Dans le tableau du WMS-5, chercher la ligne qui associe une pression acoustique à un taux de distorsion.

#### Solution

L’annexe 1 donne **120 dB SPL à 1 % de distorsion harmonique totale** pour le Sanken WMS-5.

> [!PIEGE]
> Les trois valeurs de bruit équivalent sont les limites basses liées au bruit propre du microphone. Le niveau maximal décrit l’autre extrémité de la dynamique.

### Q2

**1.2 — Distance minimale**

> [!INDICATION]
> Comparer le niveau à 1 m à la limite du microphone. Combien de décibels la propagation doit-elle faire perdre ?

> [!INDICATION]
> Transformer l’écart de niveau en rapport de distances en inversant le logarithme décimal.

#### Solution

En champ libre, pour une source ponctuelle, la pression décroît comme l’inverse de la distance. Avec $r_0=1\,\mathrm{m}$, il faut perdre au moins $192-120=72\,\mathrm{dB}$.

$$L_p(r)=L_p(r_0)-20\log_{10}(r/r_0)$$

$$r_{\min}=r_0\,10^{[L_p(r_0)-L_{\max}]/20}$$

$$\boxed{r_{\min}\simeq 3\,981\,\mathrm{m}}$$

Il faut donc **environ 4 km** dans ce modèle. À 5 km, le niveau prévisible est de 118 dB SPL environ, soit 2 dB de marge.

> [!METHODE]
> Vérifier l’ordre de grandeur sans calculatrice. Une perte de 72 dB représente près de douze doublements de distance. Partant d’un mètre, on arrive autour de quatre kilomètres.

### Q3

**1.3 — Temps de trajet**

> [!INDICATION]
> Mettre la distance de prise de son et la célérité dans un même système d’unités.

#### Solution

En prenant pour célérité du son dans l’air $c=340\,\mathrm{m\,s^{-1}}$, le retard sur la lumière, dont le temps de trajet est négligeable ici, vaut

$$t=\frac{d}{c}$$

$$\boxed{t\simeq 14{,}7\,\mathrm{s}}$$

Le calcul repose sur $5\,000/340$. La température et le vent influencent la propagation sur plusieurs kilomètres. La valeur obtenue fournit une première estimation pour le montage.

### Q4

**1.4 — Synchronisation au montage**

> [!INDICATION]
> Distinguer la mise à l’heure des appareils et le temps que met chaque signal à les atteindre.

> [!INDICATION]
> Se demander quel événement arrive en premier quand l’image et le son sont enregistrés sur deux machines calées sur la même horloge.

#### Solution

On cale d’abord les enregistrements avec un code temporel commun, s’il existe. On repère ensuite l’allumage à l’image et l’attaque du son sur les pistes de la 633. On **avance ensemble les pistes son** d’environ 14,7 s à partir du calage temporel, puis on ajuste la coïncidence des deux repères. Le son témoin aide à identifier l’événement, mais il a lui aussi subi un retard de propagation.

> [!METHODE]
> Sur une base de 25 images par seconde, le décalage estimé représente environ 368 images. Conserver les pistes groupées pour déplacer le son sans modifier les rapports temporels entre canaux. Affiner le point d’entrée à l’écoute et à l’image.

### Q5

**1.5 — Adaptation en tension**

> [!INDICATION]
> Lire séparément l’impédance maximale de la source acceptée et l’impédance réelle de l’entrée.

> [!INDICATION]
> Représenter la sortie par un générateur de tension en série avec son impédance. Quelle part de la tension tombe aux bornes de l’entrée ?

#### Solution

À 1 kHz, l’impédance de sortie du WMS-5 vaut $120\,\Omega$. L’entrée XLR micro de la 633 accepte les sources jusqu’à $600\,\Omega$ et présente $4\,000\,\Omega$ (annexes 1 et 4).

$$\frac{Z_{\text{entrée}}}{Z_{\mathrm{sortie}}}=\frac{4\,000}{120}$$

Le rapport est d’environ 33. Le diviseur de tension transmet $4\,000/4\,120$, soit 97 % de la tension à vide. **Les impédances conviennent.**

La perte de niveau est d’environ $20\log_{10}(4\,000/4\,120)$ en décibels, soit seulement −0,26 dB.

> [!PIEGE]
> Dans une liaison audio en tension, l’égalité des impédances entraînerait une division de la tension par deux. On recherche une faible charge de la source.

### Q6

**1.6 — Fréquence d’échantillonnage**

> [!INDICATION]
> Distinguer la cadence de travail en vidéo des fréquences proposées pour le disque audio ou la prise à haute résolution.

#### Solution

On choisit **48 kHz**, fréquence de travail usuelle en vidéo. L’annexe 3 confirme l’enregistrement WAV sur dix pistes à cette fréquence en 24 bits.

### Q7

**1.7 — Canaux du microphone**

> [!INDICATION]
> Suivre les fils jusqu’au bord droit du schéma de l’annexe 2. Distinguer les capsules, les signaux internes et les prises du faisceau.

#### Solution

L’annexe 2 montre **cinq sorties à enregistrer séparément**. Ce sont le centre C, les voies avant L et R et les voies d’ambiance gauche Ls et droite Rs. Le microphone ne fournit pas de sortie de grave séparée.

### Q8

**1.8 — Durée sur carte SD**

> [!INDICATION]
> Commencer par le volume d’un échantillon d’une seule voie, en octets.

> [!INDICATION]
> Calculer ensuite le nombre d’octets écrits pendant une seconde sur l’ensemble des pistes. Diviser la capacité par ce débit.

#### Solution

Pour $N$ pistes PCM, $b$ bits par échantillon et une fréquence $f_e$, le débit en octets par seconde est

$$D=\frac{Nf_e b}{8}$$

Pour dix pistes à 48 kHz et 24 bits, chaque échantillon occupe trois octets par piste.

$$D=1\,440\,000\,\mathrm{o/s}$$

Avec la capacité commerciale $C=10^9$ octets, sans en-têtes ni réserve du système de fichiers,

$$T=\frac{C}{D}$$

$$\boxed{T\simeq 694{,}4\,\mathrm{s}}$$

La carte contient donc **environ 11 min 34 s**. Les dix pistes possibles sur la 633 comprennent six entrées et quatre bus enregistrables (L, R, Aux 1 et Aux 2). Dix sources indépendantes exigeraient davantage d’entrées.

> [!METHODE]
> Pour une minute, la 633 écrit environ 86,4 Mo de données sonores dans cette configuration. Onze minutes occupent environ 950 Mo, douze minutes dépassent 1 Go. Si l’on prenait 1 Gio, soit $2^{30}$ octets, on trouverait environ 12 min 26 s.

### Q9

**1.9 — Niveau électrique et raccordement**

> [!INDICATION]
> Les unités de la sensibilité indiquent la grandeur à calculer avant la tension.

> [!INDICATION]
> Ramener le résultat à la référence du dBu et consulter la rubrique « Maximum Input Level ». Examiner aussi les besoins d’alimentation des cinq sorties.

#### Solution

La sensibilité nominale à 1 kHz est $S=44{,}7\,\mathrm{mV/Pa}$. À 120 dB SPL, avec $p_0=20\,\mu\mathrm{Pa}$,

$$p=p_0\,10^{L_p/20}$$

$$p=20\,\mathrm{Pa}$$

$$U_0=S\,p$$

$$\boxed{U_0=0{,}894\,\mathrm{V_{eff}}}$$

Le niveau $20\log_{10}(U_0/0{,}775\,\mathrm{V})$ vaut **+1,24 dBu** (environ −1 dBV). Même en tenant compte de la charge de $4\,\mathrm{k}\Omega$, il reste environ 0,868 V, au-dessus du maximum micro de **0 dBu**.

On peut intercaler sur les trois entrées XLR micro des **atténuateurs symétriques de 10 dB laissant passer l’alimentation fantôme**. Pour les deux autres voies, on utilise des préamplificateurs externes avec alimentation fantôme et marge d’entrée suffisante, reliés aux entrées ligne TA3. On égalise les gains des cinq chaînes. Chaque sortie du WMS-5 demande 48 V fantôme et moins de 4 mA. Une autre solution est d’alimenter les cinq voies extérieurement et d’utiliser les entrées ligne, dont les XLR acceptent jusqu’à +40 dBu.

On peut vérifier le niveau par une seconde voie. Une pression de 1 Pa correspond à environ 94 dB SPL. À cette pression, la sensibilité est de −27 dBV. À 120 dB SPL, l’augmentation est d’environ 26 dB, ce qui conduit bien à −1 dBV.

> [!PIEGE]
> Un gain réduit au fader ne répare pas un écrêtage survenu à l’entrée. L’atténuateur doit agir avant l’étage qui sature. Il ne protège pas le microphone contre une pression acoustique excessive.

### Q10

**1.10 — Transduction**

> [!INDICATION]
> Dans la ligne « Transducer », traduire le composant et le mode de polarisation indiqués.

#### Solution

La mention *DC biased condenser* désigne une **transduction électrostatique à condensateur polarisé en continu**. Les déplacements de la membrane font varier la capacité formée avec la contre-électrode.

### Q11

**1.11 — Climat tropical**

> [!INDICATION]
> Relier l’humidité aux propriétés électriques d’une capsule polarisée. Imaginer le passage d’une régie climatisée à l’air extérieur.

#### Solution

Pour éviter les courants de fuite et les craquements d’une capsule humide, on **laisse le microphone s’acclimater dans son étui fermé** en sortant d’un local climatisé. On protège la prise de son des projections et du vent par une protection acoustiquement transparente. On vérifie l’absence de condensation avant la mise sous tension et on range le matériel sec avec un dessiccant.

Un dépôt d’eau sur les isolants diminue leur résistance. La très haute impédance du circuit de capsule le rend sensible à ces fuites. Une bonnette antivent seule ne suffit pas contre la condensation.

### Q12

**1.12 — Dispositif d’écoute**

> [!INDICATION]
> Classer les sorties de l’annexe 2 selon la zone d’écoute qu’elles alimentent. Rechercher la présence éventuelle d’une voie d’effets.

#### Solution

Les trois voies frontales et les deux voies d’ambiance correspondent à une **écoute multicanale 5.0**. Elles constituent les cinq voies principales d’une installation 5.1.

### Q13

**1.13 — Couple MS**

> [!INDICATION]
> Dessiner le lobe du micro axial et les deux lobes de polarités opposées du micro latéral.

> [!INDICATION]
> Former deux combinaisons symétriques des signaux. Examiner ensuite ce qu’il en reste quand on additionne les canaux stéréo.

#### Solution

Un microphone médian M vise la scène. Un bidirectionnel S en huit, aussi proche que possible du premier, présente son lobe positif à gauche et son lobe négatif à droite. On décode avec un coefficient de largeur $k$.

$$L=M+kS$$

$$R=M-kS$$

La largeur se règle au mixage et la demi-somme mono restitue M. La quasi-coïncidence limite les écarts temporels. En contrepartie, il faut une matrice de décodage, une polarité correcte et des gains appariés. Un excès de S rend les deux voies très opposées et déstabilise le centre.

En effet, la demi-somme donne $(L+R)/2=M$ et la demi-différence donne $(L-R)/2=kS$. Avec $k=0$, les deux enceintes reçoivent le même son. Augmenter le gain latéral élargit l’image sans modifier le signal médian.

### Q14

**1.14 — Décodage du double MS**

> [!INDICATION]
> Sur le schéma, marquer le trajet de la voie latérale avant et après le triangle REV.

> [!INDICATION]
> Repérer le médian destiné aux deux sorties avant, celui destiné aux deux ambiances et la dérivation vers la voie centrale.

#### Solution

On note $F$ le signal *Front Mid*, $B$ le signal *Rear Mid* et $S$ le signal latéral positif à gauche. L’inverseur REV de l’annexe 2 donne $-S$ pour les deux sorties droites. À des gains de normalisation près, le matriçage est

$$\boxed{L=F+S}$$

$$\boxed{R=F-S}$$

$$\boxed{C=F}$$

$$\boxed{L_s=B+S}$$

$$\boxed{R_s=B-S}$$

> [!METHODE]
> Pour contrôler les signes, isoler mentalement une composante latérale positive. Les deux enceintes du même côté doivent la reproduire avec la même polarité, même si le microphone médian arrière pointe dans le sens opposé à celui de l’avant.

### Q15

**1.15 — Propriétés du matriçage**

> [!INDICATION]
> Comparer la somme et la différence obtenues sur chaque paire. Combien d’informations indépendantes a-t-on au départ ?

#### Solution

**Trois signaux suffisent pour former cinq sorties** avec un ensemble compact et une bonne cohérence temporelle. Si les composantes sont accessibles, le dosage de S règle l’ouverture. En revanche, la demi-somme avant redonne C et les deux différences gauche-droite valent $2S$. Les cinq signaux sont donc liés par construction. L’information latérale est commune à l’avant et à l’arrière.

Le canal central peut être retrouvé à partir des voies avant, ce qui explique notamment qu’il faille garder une marge de niveau si on le réinjecte dans le mixage stéréo.

### Q16

**1.16 — Canal LFE**

> [!INDICATION]
> Distinguer le contenu codé dans un programme du haut-parleur choisi à la restitution.

#### Solution

Le **canal LFE** (*Low Frequency Effects*) est la voie d’effets de basse fréquence du 5.1, repérée par le « .1 ». Elle transporte un contenu spécifique de bande réduite. Le caisson peut aussi reproduire des graves redirigés depuis les voies principales.

### Q17

**1.17 — Grave disponible**

> [!INDICATION]
> Superposer sur un axe les fréquences couvertes par le microphone et la plage destinée au canal d’effets.

#### Solution

Le WMS-5 est spécifié de **50 Hz à 20 kHz**. Pour un canal limité ici à 85 Hz, la partie exploitable garantie par la bande annoncée s’étend donc **de 50 à 85 Hz**. On peut former un LFE partiel. La réponse dans l’extrême grave, sous 50 Hz, reste inconnue.

### Q18

**1.18 — Fabrication du LFE**

> [!INDICATION]
> Rechercher une composante commune aux sorties avant. Choisir ensuite le type de filtre selon le côté de la coupure que l’on veut conserver.

#### Solution

On prélève une copie de C, qui contient déjà le signal médian avant. On peut y ajouter, après vérification des phases et des niveaux, le médian arrière obtenu par demi-somme de Ls et Rs. On applique à cet envoi mono un **passe-bas à 85 Hz**. On règle séparément le niveau des effets et on conserve les cinq originaux en pleine bande. À la prise, le coupe-bas de la 633 doit rester désactivé sur ces sources.

> [!PIEGE]
> Le passe-haut de la mixette commence à 80 Hz. S’il a supprimé les graves lors de la captation, le passe-bas du mixage ne peut pas les rétablir.

### Q19

**1.19 — Réduction stéréophonique**

> [!INDICATION]
> Partir du signal avant de chaque côté. Décider comment placer une source centrale et comment conserver la latéralisation des ambiances.

> [!INDICATION]
> Tenir compte du fait que les signaux à sommer partagent certaines composantes.

#### Solution

Un repli stéréo de type Lo/Ro répartit le centre à parts égales et renvoie chaque ambiance de son côté. On adopte par exemple un coefficient $a=1/\sqrt{2}$ (−3 dB environ) et un gain commun $g$ préservant la marge.

$$\boxed{L_o=g(L+aC+aL_s)}$$

$$\boxed{R_o=g(R+aC+aR_s)}$$

On contrôle les crêtes et l’écoute mono. Le canal d’effets éventuel est exclu de ce repli.

Dans le cas limite où les trois signaux ajoutés atteignent leur crête simultanément avec le même signe, la somme avant atténuation peut atteindre $1+2a$ fois le maximum d’une voie. Pour des voies normalisées, $g=1/(1+2a)$ est un choix prudent, soit environ −7,7 dB de gain commun.

### Q20

**1.20 — Timbre après réduction**

> [!INDICATION]
> Chercher si la matrice introduit un retard ou un filtre. Distinguer la réponse à une source unique de la couleur d’un mélange de sources différentes.

#### Solution

**Le repli idéal n’introduit pas de coloration systématique par décalage temporel.** Pour des composantes coïncidentes, les coefficients sont constants et aucun retard n’est ajouté. La répartition spatiale et les niveaux changent. Si la prise arrière contient une ambiance de spectre différent ou si les capsules ont des réponses en phase différentes, le timbre perçu du mélange peut toutefois changer.

En remplaçant les voies par les composantes de la Q14, on obtient pour la sortie gauche, à gain global près, $(1+a)F+aB+(1+a)S$. La voie droite se déduit par inversion de S. Pour une source unique et des réponses idéales de même phase, la pondération ne dépend pas de la fréquence. Une copie retardée du même son aurait au contraire produit des renforcements et des annulations périodiques, caractéristiques du filtrage en peigne.

## 2. Plateau — Captation microphonique

**Rappel de cours.** La réponse en fréquence indique comment la sensibilité varie avec la fréquence sous une incidence donnée. Le diagramme polaire montre comment elle varie avec l’angle, pour une fréquence fixée. Les deux documents servent à prévoir le résultat d’une prise de voix sur le buste.

### Q21

**2.1 — Directivité du COS-11**

> [!INDICATION]
> Suivre les tracés à rayon constant pour plusieurs fréquences. Comparer notamment les directions avant, latérale et arrière.

#### Solution

Les courbes polaires de l’annexe 5 restent presque circulaires de 1 à 20 kHz. La variation avec l’angle est faible, même à l’arrière. Le COS-11 est **omnidirectionnel**, avec de petits écarts dans l’extrême aigu.

> [!PIEGE]
> Les deux moitiés du diagramme ne décrivent pas deux microphones différents. La légende répartit les fréquences de mesure entre les deux côtés.

### Q22

**2.2 — Dimensions de la capsule**

> [!INDICATION]
> Estimer la longueur d’onde la plus courte figurant sur le diagramme. Quelle serait l’influence d’une capsule de dimensions comparables à cette longueur ?

#### Solution

La faible directivité à 20 kHz indique que la capsule est petite devant la longueur d’onde correspondante.

$$\lambda=\frac{c}{f}$$

$$\lambda\simeq 17\,\mathrm{mm}$$

Il s’agit d’un **microphone miniature de type cravate** (*lavalier*). Le diagramme ne suffit pas à en donner le diamètre exact.

Une capsule volumineuse ferait davantage obstacle au son venant de l’arrière, surtout à haute fréquence. Le maintien de la sensibilité confirme ici l’intérêt du petit diamètre pour une prise très peu directive.

### Q23

**2.3 — Bande de sensibilité maximale**

> [!INDICATION]
> Lire le sommet de la courbe en tenant compte de l’échelle de fréquence. Distinguer la hauteur musicale de la voix et les bruits d’articulation.

#### Solution

L’annexe 5 montre une bosse entre **environ 3 et 9 kHz**, culminant vers **6 kHz**, environ 8 dB au-dessus du médium. Cette zone met en relief les consonnes fricatives, en particulier les sifflantes comme /s/ et /z/, ainsi que les chuintantes.

> [!METHODE]
> Sur le graphe de l’annexe 5, la réponse passe d’environ −36 dB dans le médium à −28 dB au sommet. La différence entre les deux lectures donne la remontée relative.

### Q24

**2.4 — Effet du vêtement**

> [!INDICATION]
> Prévoir comment le tissu agit sur les fréquences des consonnes. Combiner son effet et celui de la courbe du microphone.

#### Solution

Un tissu léger devant la capsule atténue surtout les aigus et réduit la bosse de présence. **L’intelligibilité peut rester bonne** si la perte est modérée, grâce à la sursensibilité dans la bande des consonnes. Des plis, une occultation plus forte ou des frottements risquent en revanche de masquer ces consonnes.

Une perte de 5 dB due à un tissu, par exemple, laisserait encore 3 dB de remontée près du maximum initial de 8 dB. C’est une illustration du mécanisme de compensation, la perte réelle dépendant du vêtement.

### Q25

**2.5 — Choix pour le plateau**

> [!INDICATION]
> Examiner successivement l’orientation de la capsule, la position de la bouche puis la présence de haut-parleurs de rappel.

#### Solution

**Le choix convient** pour une fixation discrète au revers, à proximité de la bouche. L’omnidirectivité tolère les mouvements de la tête. La remontée des aigus compense en partie la perte de hautes fréquences liée à la position sur le buste. La proximité favorise le son direct, mais la capsule rejette peu les bruits du plateau et les retours. On maîtrise donc le niveau des rappels et les frottements.

> [!METHODE]
> Évaluer séparément l’effet d’un changement d’angle et celui d’un changement de distance. Même un micro parfaitement omnidirectionnel reçoit moins de son direct lorsque la bouche s’en éloigne.

### Q26

**2.6 — Canal de télévision**

> [!INDICATION]
> Compter les numéros d’un intervalle entier en incluant ses deux bornes, puis répartir la bande disponible.

#### Solution

De 21 à 69 inclus, il y a $69-21+1=49$ canaux. Leur largeur est

$$\Delta f=\frac{f_{\max}-f_{\min}}{N}$$

Pour les bornes de 470 et 862 MHz, on obtient

$$\boxed{\Delta f=8\,\mathrm{MHz}}$$

### Q27

**2.7 — Banque 6, canal 1**

> [!INDICATION]
> Relever une fréquence dans le tableau supérieur, puis rechercher dans quel canal de télévision elle tombe.

> [!INDICATION]
> Consulter ensuite la colonne correspondante du relevé local, au bas de l’annexe 6.

#### Solution

Le préréglage de l’émetteur est **608,000 MHz** (annexe 6). La borne basse du canal TV de numéro $n$ vaut, en MHz,

$$f_{\mathrm{bas}}(n)=470+8(n-21)$$

608 MHz appartient au canal TV **38**, de 606 à 614 MHz. À Strasbourg, l’histogramme n’indique aucune occupation pour le 38, entre les barres des canaux 37 et 39. **Oui, ce réglage est utilisable d’après le relevé fourni.**

> [!PIEGE]
> « Canal 1 » est le rang dans la banque de l’émetteur. L’axe du graphique est gradué en canaux de télévision. L’absence de barre indique une possibilité dans les conditions du relevé, sans garantir qu’un lieu restera libre à une autre date.

## 3. Plateau — Traitement et départs audios

Suivre le son de gauche à droite dans l’annexe 7, depuis SDI IN jusqu’au MUX. Le découpage d’un programme peut changer à chaque opération de décodage ou de recodage.

**Rappel de cours.** Pour du PCM, le débit utile est le produit du nombre de canaux, du nombre d’échantillons par seconde et du nombre de bits audio par échantillon. En transmission, le débit brut inclut aussi les informations de service. Un flux codé peut représenter davantage de canaux une fois décodé.

### Q28

**3.1 — Multiplexeur**

> [!INDICATION]
> Identifier le type des entrées et le nombre de sorties du dernier bloc de l’annexe 7. Suivre aussi le chemin de la vidéo.

#### Solution

Le MUX reçoit la vidéo programme SDI et les huit flux AES3 traités. Il **insère ces flux audio dans les espaces de données auxiliaires du signal HD-SDI** et fournit une sortie commune, synchronisée avec l’image. Les codeurs Dolby E interviennent en amont.

L’audio de programme et la vidéo suivent des circuits distincts pendant le traitement. Le MUX les réunit en fin de chaîne pour l’acheminement vers l’antenne.

### Q29

**3.2 — Débits AES3**

> [!INDICATION]
> Partir d’une période d’échantillonnage. Compter les bits audio puis la totalité des bits de la trame.

> [!INDICATION]
> Multiplier chaque quantité par la cadence des trames AES3.

#### Solution

Chaque période d’échantillonnage transporte deux sous-trames de 32 bits, dont 24 bits audio chacune. À $f_e=48\,000\,\mathrm{Hz}$,

$$D_{\mathrm{net}}=2\times24\,f_e$$

$$\boxed{D_{\mathrm{net}}=2{,}304\,\mathrm{Mbit/s}}$$

$$D_{\mathrm{brut}}=2\times32\,f_e$$

$$\boxed{D_{\mathrm{brut}}=3{,}072\,\mathrm{Mbit/s}}$$

> [!METHODE]
> La fraction utile est $24/32$, soit 75 %. Le débit net doit représenter les trois quarts du débit brut. Le nombre de transitions électriques du codage de ligne n’intervient pas dans ce calcul de bits de trame.

### Q30

**3.3 — Canaux dans un flux Dolby E**

> [!INDICATION]
> Partir d’une seule flèche Dolby E en entrée de MIXER MAIN et repérer toutes ses dérivations. Décomposer chaque paire en canaux.

#### Solution

Dans MIXER MAIN (annexe 7), le Dolby E FR est restitué en quatre paires, L/R, C/Sw, Ls/Rs et AD. Le 5.1 occupe six voies et l’audiodescription deux. **Un flux peut donc véhiculer huit canaux**. Pour la VO, seules les trois paires du 5.1 sont représentées en sortie.

> [!PIEGE]
> Dans un programme 5.1, la voie de grave occupe un canal dans la paire C/Sw. Le « .1 » ne représente pas un dixième de voie numérique.

### Q31

**3.4 — Compression**

> [!INDICATION]
> Comparer le nombre de liaisons nécessaires avant codage à celui nécessaire après codage, à contenu identique.

#### Solution

En équivalent de capacité AES3, les huit canaux PCM nécessiteraient quatre liaisons à deux voies. Le Dolby E les transporte sur une seule. Le rapport des débits de transport vaut

$$R=\frac{8\times24\,f_e}{2\times24\,f_e}$$

On obtient **4 pour 1**, soit 25 % du débit initial et **75 % de réduction** dans cette configuration. Pour six voies seules, le même calcul donne 3 pour 1. Il s’agit du rapport d’occupation des liaisons.

Ici, huit voies PCM de 24 bits à 48 kHz représentent 9,216 Mbit/s. L’emplacement audio d’une liaison en représente 2,304. Le rapport 4 pour 1 décrit le transport équivalent. Pour déterminer la part exacte du seul son dans le flux codé, il faudrait connaître aussi la place des métadonnées et des intervalles de garde.

### Q32

**3.5 — Débit brut HD-SDI**

> [!INDICATION]
> Le « i » du format indique l’entrelacement. Retrouver le nombre d’images entières par seconde et différencier les dimensions totales des dimensions actives.

> [!INDICATION]
> Dans le rapport 22:11:11, compter les mots de luminance et de chrominance sur deux positions horizontales successives.

#### Solution

Le 1080/50i comporte 50 trames entrelacées, soit 25 images complètes par seconde. Le format 22:11:11 échantillonne chaque différence de couleur à la moitié de la fréquence de luminance. Pour deux positions de luminance, on transmet donc quatre mots de 10 bits.

En comptant les intervalles de suppression, le format 1080/50i utilise 2 640 périodes de luminance par ligne et 1 125 lignes par image. Avec $N_H$ périodes, $N_V$ lignes et $f_i$ images par seconde,

$$D_{\mathrm{brut}}=N_H N_V f_i\times 2\times10$$

$$\boxed{D_{\mathrm{brut}}=1{,}485\,\mathrm{Gbit/s}}$$

Une autre vérification consiste à calculer la fréquence d’échantillonnage de luminance. Les $2\,640\times1\,125\times25$ positions par seconde donnent 74,25 MHz. Les deux composantes de couleur à 37,125 MHz chacune portent le total à 148,5 millions de mots de 10 bits par seconde.

> [!PIEGE]
> Utiliser 50 comme nombre d’images complètes en gardant toutes les lignes doublerait indûment le débit. On peut aussi calculer avec 50 trames et une demi-image par trame.

### Q33

**3.6 — Débit de l’image active**

> [!INDICATION]
> Refaire le calcul en conservant la cadence et la quantification, mais en se limitant au rectangle affiché.

#### Solution

Seuls les $1\,920\times1\,080$ pixels actifs participent à l’image visible, à raison de 20 bits par pixel en moyenne.

$$D_{\text{vidéo}}=1\,920\times1\,080\times25\times20$$

$$\boxed{D_{\text{vidéo}}=1{,}0368\,\mathrm{Gbit/s}}$$

L’image occupe **69,8 %** du débit brut. La différence de 448,2 Mbit/s comprend notamment les intervalles de suppression, les repères de synchronisation et les données auxiliaires.

> [!METHODE]
> Former le rapport net sur brut. La profondeur de codage et la fréquence d’image se simplifient. On peut donc contrôler le pourcentage par le seul rapport des nombres de positions actives et totales.

### Q34

**3.7 — Audio embarqué**

> [!INDICATION]
> Regarder la colonne SDI IN de MIXER MAIN. Inclure les emplacements réservés pour la capacité transportable.

> [!INDICATION]
> Réutiliser le débit utile d’une paire AES3, sans multiplier de nouveau par le nombre de voies d’une paire.

#### Solution

L’entrée SDI IN de MIXER MAIN comporte **huit emplacements AES3**. Quatre sont marqués PCM, trois Dolby E et un *Spare*. La capacité audio nette totale se calcule sur les huit paires.

$$D_{\mathrm{audio}}=8D_{\mathrm{net,AES3}}$$

$$\boxed{D_{\mathrm{audio}}=18{,}432\,\mathrm{Mbit/s}}$$

Sans la réserve, les sept emplacements affectés représentent 16,128 Mbit/s de capacité utile.

> [!PIEGE]
> Les entrées de voix hors champ et de silence dessinées en dessous arrivent par d’autres liaisons. Elles ne figurent pas dans l’entrée SDI étudiée.

### Q35

**3.8 — Canaux après décodage**

> [!INDICATION]
> Dresser une ligne par flux reçu. Lesquels sont déjà en PCM et lesquels sont à décoder ?

> [!INDICATION]
> Pour chaque langue, distinguer les paires réellement dessinées et les possibilités du format. Rechercher ce que devient le signal allemand sur le schéma du départ France.

#### Solution

Les quatre paires PCM donnent huit canaux. Le schéma montre huit canaux issus du Dolby E FR et six issus du Dolby E VO. Il ne détaille pas le contenu du Dolby E GE. La réserve ne compte pour aucun programme.

$$N=4\times2+8+6+N_{\mathrm{GE}}$$

On identifie **22 voies plus celles du flux allemand**. En comptant les six voies VO représentées, on aurait **28 voies** si le programme allemand est en 5.1 seul, ou **30 voies** si ce 5.1 est accompagné d’une paire supplémentaire. Si l’on compte la capacité maximale des trois flux Dolby E à huit voies chacun, on obtient **32 canaux** hors réserve. Le synoptique ne fixe pas un nombre unique de voies effectivement encodées à l’entrée.

**Contrôle du décompte sur l’annexe 7**

| Entrée | Indice visible en sortie de MIXER MAIN | Voies dénombrées |
|---|---|---:|
| PCM FR, GE, VO, AD | Quatre paires conservées | 8 |
| Dolby E FR | L/R, C/Sw, Ls/Rs, AD | 8 |
| Dolby E VO | L/R, C/Sw, Ls/Rs | 6 |
| Dolby E GE | Aucune dérivation détaillée sur ce départ | À préciser |
| Spare | Réserve | 0 |

> [!PIEGE]
> La liste à droite du MUX décrit le signal sortant après recodage. Recopier ses quatre flux Dolby E à l’entrée du mélangeur ferait disparaître la réserve et changerait le décompte.

### Q36

**3.9 — Transport sans Dolby E**

> [!INDICATION]
> Comparer la capacité en canaux PCM de la liaison à la partie certaine du décompte précédent.

#### Solution

**Une seule entrée ne suffit pas en PCM linéaire.** Les huit flux AES3 offrent seize voies PCM, réserve comprise. Les 22 voies déjà identifiées dépassent cette capacité. Il faudrait réduire le nombre de voies, employer un autre codage compact compatible ou ajouter une liaison.

Même en laissant le Dolby E allemand de côté, il faudrait onze paires PCM pour restituer les 22 canaux représentés. Le doute sur la composition du flux allemand ne change donc pas la conclusion.

### Q37

**3.10 — Traitements AERO AIR**

> [!INDICATION]
> Parcourir le chemin qui va de « PCM Input » à « PCM Output » dans l’annexe 9. Chercher ensuite les opérations sur les formats et les sources locales dans l’annexe 8.

#### Solution

Les annexes 8 et 9 montrent un **contrôle de la dynamique et du niveau** par réduction de bruit multibande, égalisation paramétrique, réglage automatique du gain global puis par bande et limitation de crête par anticipation. L’appareil peut aussi convertir la stéréo en 5.1, produire une réduction stéréo de contrôle et superposer une voix locale au programme ou remplacer celui-ci par un autre.

Le bloc AGC ajuste automatiquement le gain. Les filtres de séparation distribuent le signal entre cinq bandes traitées individuellement avant la sommation. Le limiteur à anticipation repère une crête avant qu’elle n’atteigne la sortie et réduit le gain à temps.

> [!PIEGE]
> Dans l’annexe 7, le marquage Médiamétrie et l’encodage Dolby E sont confiés à des blocs distincts. On ne doit pas les attribuer au seul processeur AERO AIR.

### Q38

**3.11 — Crêtes et sonie à court terme**

> [!INDICATION]
> Dans l’annexe 12, séparer le graphique de crête et celui de sonie sur trois secondes. Identifier la colonne correspondant à la durée du JT.

> [!INDICATION]
> Pour passer des écarts en LU aux niveaux absolus en LUFS, repérer la ligne de référence rouge.

#### Solution

La figure 2C de l’annexe 12 fixe les **crêtes vraies à −3 dBTP au maximum**. La figure 2B rapporte la sonie à court terme, mesurée sur 3 s, à la référence de −23 LUFS.

| Durée du programme | Excursion à court terme | Niveau correspondant |
|---|---|---|
| Plus de 2 min, dialogue du JT | ±7 LU | **−30 à −16 LUFS** |
| Moins de 2 min | +3 LU au maximum | **−20 LUFS au maximum** |

La tolérance de ±1 LU indiquée pour la moyenne des programmes longs concerne la mesure intégrée.

> [!METHODE]
> Un écart de 1 LU correspond à 1 dB de variation de sonie. Pour le dialogue, soustraire puis ajouter 7 à la référence −23 donne les deux bornes. Le dBTP décrit la crête vraie du signal reconstruit, même si elle se situe entre deux échantillons.

## 4. Sonorisation et sécurité électrique

**Rappel de cours.** La tension efficace sinusoïdale est celle qui, en continu, produirait la même puissance moyenne dans une résistance. Pour comparer deux amplificateurs, lire la puissance par canal à la même impédance et dans le même mode de fonctionnement.

### Q39

**4.1 — Amplificateur des quatre rappels**

> [!INDICATION]
> Chercher d’abord l’impédance nominale d’une PS8 et sa plage de puissance conseillée. Lire la même ligne pour les deux amplis en mode quatre canaux.

#### Solution

Chaque PS8 a une impédance nominale de $8\,\Omega$ et l’annexe 10 préconise 200 à 500 W sous cette charge. Avec une enceinte par canal sans pontage, le 4×1 fournit au maximum 600 W par canal, contre 1 900 W pour le 4×4. On retient le **NXAMP 4×1**, mieux dimensionné, avec le réglage de protection PS8 et une limitation adaptée. Même ses 600 W dépassent la plage conseillée.

> [!PIEGE]
> Une puissance maximale indique une capacité de l’ampli. Elle ne donne pas la puissance que l’enceinte accepte en permanence. Une réserve de puissance exige un réglage correct du contrôleur et des limiteurs.

### Q40

**4.2 — Tension de sortie**

> [!INDICATION]
> La question change à la fois de modèle d’amplificateur et de charge. Isoler une seule voie, puis exprimer la tension en fonction de la puissance.

#### Solution

Pour le 4×4 dans le cas distinct d’une charge assimilée à une résistance de $2\,\Omega$, on emploie la puissance de **4 000 W par canal**.

$$P=\frac{U_{\mathrm{eff}}^2}{R}$$

$$U_{\mathrm{eff}}=\sqrt{PR}$$

$$\boxed{U_{\mathrm{eff}}\simeq 89{,}4\,\mathrm{V}\ \text{par canal}}$$

La puissance totale de quatre canaux ne se retrouve pas aux bornes d’une seule enceinte. Un contrôle du résultat consiste à élever 89,4 au carré puis à diviser par 2, ce qui redonne environ 4 000 W.

### Q41

**4.3 — Risque de contact**

> [!INDICATION]
> Comparer deux valeurs de même nature, pour le cas de charge et le milieu spécifiés.

#### Solution

**Oui.** Les 89,4 V efficaces disponibles entre les bornes d’une sortie dépassent le seuil de 50 V alternatifs en milieu sec retenu dans l’énoncé. Un contact direct avec ces conducteurs présente un danger.

### Q42

**4.4 — Connectique**

> [!INDICATION]
> Repérer la rubrique « Connectors » de l’annexe 10. Expliquer quelle caractéristique physique du connecteur protège du contact.

#### Solution

On utilise des **connecteurs pour haut-parleurs speakON à contacts protégés**, à verrouillage, avec câble isolé. L’annexe 10 indique deux embases NL4MP à quatre pôles sur chaque PS8. Les contacts en retrait évitent l’accès direct aux parties sous tension.

## Deuxième partie — Physique

## 1. Étude des écrans de diffusion et de l’éclairage du plateau

**1.1. Étude du réglage colorimétrique**

**Rappel de cours.** Les trois composantes XYZ se somment en synthèse additive. La grandeur Y représente la luminance dans les relations du sujet. En divisant X et Y par la somme des trois composantes, on obtient $x$ et $y$, qui repèrent la chromaticité. Un changement commun de gain modifie la luminance, mais laisse ces deux rapports inchangés.

### Q43

**1.1.1 — Blanc de référence**

> [!INDICATION]
> Interpréter séparément la lettre et le nombre. Quelle grandeur permet de comparer visuellement deux blancs ?

#### Solution

**D65** désigne un illuminant normalisé de la famille des lumières du jour (*daylight*). Le nombre 65 renvoie à une **température de couleur proximale d’environ 6 500 K**.

> [!PIEGE]
> La température de couleur décrit l’apparence du blanc. Elle ne mesure pas la température physique de la dalle de l’écran.

### Q44

**1.1.2 — Commandes du blanc à 100 %**

> [!INDICATION]
> Observer le signe et la somme des coefficients de luminance. Que devient la somme si l’une des commandes décroît depuis son maximum ?

#### Solution

Le signal de luminance est une somme à coefficients positifs.

$$E_Y=0{,}2126E_R+0{,}7152E_G+0{,}0722E_B$$

La somme des trois coefficients vaut 1. Comme aucune commande ne peut dépasser 1, toute commande inférieure à 1 ferait descendre la luminance sous 100 %. Il faut donc

$$\boxed{(E_{R1},E_{G1},E_{B1})=(1,1,1)}$$

En réglant les trois commandes à une même valeur positive inférieure à 1, on garderait la chromaticité du blanc tout en diminuant sa luminance. La condition « 100 % » fixe donc l’amplitude du triplet.

### Q45

**1.1.3 — Coordonnées de D65**

> [!INDICATION]
> Remplacer les commandes par les valeurs du blanc à pleine luminance. Calculer le dénominateur une seule fois.

#### Solution

Pour les trois commandes à l’unité, le dénominateur commun des deux expressions vaut

$$D=0{,}6442+1{,}192+1{,}2033$$

On trouve $D=3{,}0395$. Les numérateurs valent respectivement 0,9504 et 1.

$$x=\frac{0{,}9504}{3{,}0395}$$

$$y=\frac{1}{3{,}0395}$$

On retrouve **$x\simeq0{,}3127$ et $y\simeq0{,}3290$**, aux arrondis des coefficients près.

> [!METHODE]
> Contrôler le signe et l’ordre de grandeur de la coordonnée restante. Ici, $z=1-x-y$ vaut environ 0,3583. Toutes les coordonnées sont positives et leur somme vaut 1.

### Q46

**1.1.4 — Diagramme CIE xy, DR1**

> [!INDICATION]
> Placer les primaires avant de positionner les blancs. Repérer très précisément le point E déjà marqué.

> [!INDICATION]
> Prolonger à partir de E les directions des deux blancs jusqu’au bord coloré du diagramme.

#### Solution

Sur le DR1, on reporte $x$ en abscisse et $y$ en ordonnée, à raison de 0,05 par petit carreau.

| Point | $x$ | $y$ |
|---|---:|---:|
| R | 0,640 | 0,330 |
| G | 0,300 | 0,600 |
| B | 0,150 | 0,060 |
| D65 | 0,3127 | 0,3290 |
| M | 0,425 | 0,400 |
| E | 1/3 | 1/3 |

Les deux blancs sont à l’intérieur du triangle RGB. Depuis E, la demi-droite passant par D65 part vers la gauche et légèrement vers le bas, dans la direction du **bleu-cyan**. Celle passant par M monte vers la droite, vers le **jaune-orangé**. Le blanc à 3 200 K est donc plus chaud que D65.

Pour les points les plus voisins, la comparaison se fait au moyen des écarts de coordonnées. D65 se trouve environ 0,021 à gauche de E et 0,004 plus bas. M est environ 0,092 à droite et 0,067 plus haut. C’est la direction depuis E qui révèle la dominante.

## 1.2. Emplacement des projecteurs d’éclairage

**Rappel de cours.** Pour un miroir plan, les angles d’incidence et de réflexion sont égaux de part et d’autre de la normale. En remplaçant l’un des deux points par son symétrique par rapport au plan du miroir, on transforme le trajet brisé en une droite. Il faut ensuite vérifier que cette droite rencontre la surface réfléchissante réelle.

### Q47

**1.2.1 — Champ du miroir, DR2**

> [!INDICATION]
> La caméra doit recevoir les deux rayons qui utilisent les extrémités de la surface réfléchissante. Construire les normales à ces extrémités.

> [!INDICATION]
> Utiliser la symétrie des rayons par rapport aux normales, ou le symétrique de C. Comparer la limite du champ et la hauteur de P sur une même verticale.

#### Solution

Sur la coupe du DR2, on repère les bords inférieur I et supérieur H du mur d’écrans à 0,40 m et 2,50 m du sol. On trace IC et HC. On place le symétrique $C'$ de C à 7 m derrière le plan des écrans, à 1,60 m du sol. On prolonge $C'I$ et $C'H$ au-delà de I et H vers le plateau. On peut aussi construire directement ces deux demi-droites par symétrie des rayons IC et HC par rapport aux normales horizontales en I et H. On hachure la région comprise entre elles, au-dessus du sol. Les rayons arrivent sur I et H puis repartent vers C.

Les cotes de 3,50 m entre P et A et de 1,80 m entre A et le mur donnent 5,30 m horizontalement entre P et l’écran. À son aplomb, la hauteur de la limite supérieure est donnée par les triangles semblables.

$$h_{\mathrm{lim}}=2{,}50+\frac{2{,}50-1{,}60}{7}\times5{,}30$$

$$h_{\mathrm{lim}}\simeq3{,}18\,\mathrm{m}$$

À 4 m, **P est au-dessus du champ réfléchi**.

> [!METHODE]
> **Construction dans les limites de la feuille.** Si $C'$ est hors du DR2, tracer les normales horizontales à I et H. À chaque bord, reproduire de l’autre côté de la normale l’angle du rayon allant vers C. La limite haute passe à 3,40 m du sol à la verticale de C. La limite basse atteint le sol à 2,33 m devant le mur. Hachurer entre ces lignes côté plateau, puis s’arrêter au sol.

### Q48

**1.2.2 — Position du reflet, DR2**

> [!INDICATION]
> Cette fois, construire l’image du projecteur. Sur quelle partie du plan des écrans doit tomber le point de réflexion ?

#### Solution

On place l’image virtuelle $P'$ du projecteur à 5,30 m derrière l’écran et à 4 m de haut. Le segment $CP'$ coupe le prolongement du miroir à une hauteur

$$h=1{,}60+(4-1{,}60)\frac{7}{7+5{,}30}$$

$$\boxed{h\simeq2{,}97\,\mathrm{m}}$$

Le point de réflexion requis se situe environ 47 cm au-dessus du bord H. **La caméra ne voit pas le reflet du projecteur.**

Si le point symétrique sort du dessin, reporter directement l’intersection calculée sur le prolongement vertical du mur. Tracer le segment issu de C et celui issu de P jusqu’à cette intersection. Le sommet de l’angle se trouve dans le vide au-dessus du miroir.

> [!PIEGE]
> La cote 2,10 m mesure la hauteur du panneau. Pour obtenir l’altitude du bord haut, il faut ajouter le décalage de 0,40 m par rapport au sol.

## 2. Étude de la télécommande des projecteurs du plateau TV

**2.1. Étude du protocole DMX-512A**

Le réglage de la luminosité met en jeu deux résolutions. Celle en amplitude fixe le plus petit écart entre deux codes. Celle en temps dépend de l’intervalle entre deux messages destinés au même projecteur.

**Rappel de cours.** En binaire naturel, les poids doublent de droite à gauche à partir de l’unité. Si le premier et le dernier code correspondent aux deux extrémités d’une plage linéaire, compter les intervalles entre codes pour en déduire le pas.

### Q49

**2.1.1 — Résolution sur un octet**

> [!INDICATION]
> Compter les combinaisons possibles de huit positions binaires indépendantes.

#### Solution

Chaque bit offre deux états. Le nombre de codes distincts sur $n$ bits est $2^n$. Sur 8 bits, le mode 1 offre **256 valeurs**, de 0 à 255 inclus.

### Q50

**2.1.2 — Conversion du code**

> [!INDICATION]
> Numéroter les positions à partir du bit de poids faible, puis lire les bornes de la commande dans la colonne « Value » du mode 1.

> [!INDICATION]
> Faire correspondre le dernier code à 100 % de l’éclairement annoncé.

#### Solution

Dans $1000\,0000_2$, seul le bit de poids $2^7$ est à 1. Le code décimal est **128**. Le tableau du mode 1 associe 0 et 255 aux deux extrémités de la plage. Pour une commande linéaire,

$$E(k)=E_{\max}\frac{k}{255}$$

$$E(128)=1\,000\times\frac{128}{255}\,\mathrm{lx}$$

$$\boxed{E(128)\simeq502\,\mathrm{lx}}$$

### Q51

**2.1.3 — Écart à la consigne**

> [!INDICATION]
> Comparer le code trouvé au milieu arithmétique des deux codes extrêmes.

#### Solution

La fraction de pleine échelle, en pourcentage, est

$$p=100\times\frac{128}{255}$$

On obtient **50,20 %**. Le code convient **à environ 2 lx près** pour la consigne de 500 lx. L’égalité exacte demanderait le code 127,5, entre 127 et 128.

Le pas entre les deux valeurs voisines est d’environ 3,92 lx. Le milieu tombe à un demi-pas de chacune. Les codes 127 et 128 sont donc équidistants de la consigne, l’un par défaut, l’autre par excès.

### Q52

**2.1.4 — Résolution sur deux octets**

> [!INDICATION]
> Sur le tableau du mode 2 de l’annexe 15, repérer les deux octets HI et LO. Compter l’ensemble des couples possibles.

#### Solution

Les deux octets HI et LO forment un mot de 16 bits. Il existe **$2^{16}=65\,536$ valeurs**, de 0 à 65 535 inclus.

> [!METHODE]
> Si H et L sont les valeurs des deux octets, le code complet est $256H+L$. Le poids fort fournit le réglage grossier et le poids faible le réglage fin.

### Q53

**2.1.5 — Quanta d’éclairement**

> [!INDICATION]
> Dessiner une échelle de quelques codes avec les deux extrémités indiquées. Compter les écarts entre deux graduations successives.

> [!INDICATION]
> Diviser l’excursion en lux par le nombre d’écarts, une fois pour chaque mode.

#### Solution

Entre les deux extrémités incluses, $2^n$ codes délimitent $2^n-1$ intervalles. Le pas de commande est

$$q(n)=\frac{E_{\max}-E_{\min}}{2^n-1}$$

Pour une excursion de 1 000 lx, on obtient

$$\boxed{q_1\simeq3{,}92\,\mathrm{lx}}$$

$$\boxed{q_2\simeq0{,}0153\,\mathrm{lx}}$$

Pour 8 bits, calculer $1\,000/255$. Pour 16 bits, calculer $1\,000/65\,535$. Le rapport des deux quanta est 257 car $65\,535=255\times257$.

### Q54

**2.1.6 — Intérêt visuel du mode 2**

> [!INDICATION]
> Traduire le seuil relatif en lux autour de l’éclairement demandé avant de le comparer aux deux pas.

#### Solution

Le seuil donné vaut $\Delta E_{\mathrm{seuil}}=0{,}05\times500\,\mathrm{lx}$, soit **25 lx**. Même le pas de 3,92 lx du mode 1 est nettement inférieur à ce seuil. **Huit bits suffisent pour ce réglage visuel autour de 500 lx.** Le mode 2 affine la commande sans avantage perceptible pour ce seul critère.

> [!PIEGE]
> La conclusion est locale. Un pas de 3,92 lx représente moins de 1 % de 500 lx, mais près de 20 % de 20 lx. À bas niveau, une commande plus fine peut redevenir utile.

### Q55

**2.1.7 — Débit de transmission**

> [!INDICATION]
> Relire l’unité de temps sur le chronogramme de la page 12. Convertir la durée d’un bit en secondes avant de l’inverser.

#### Solution

La durée d’un bit est $T_b=4\,\mu\mathrm{s}$ (page 12). En codage NRZ, le débit binaire vaut

$$D_b=\frac{1}{T_b}$$

$$\boxed{D_b=250\,\mathrm{kbit/s}}$$

Le chronogramme indique aussi 88 µs pour 22 temps de bit. Leur quotient confirme la durée élémentaire de 4 µs, soit quatre millionièmes de seconde.

### Q56

**2.1.8 — Durée d’une trame de canal**

> [!INDICATION]
> Sur le schéma d’un canal, compter les cases du mot utile et celles qui servent à l’encadrer.

#### Solution

Un bit de départ, huit bits de données et deux bits d’arrêt occupent onze temps de bit.

$$T_{\mathrm{trame}}=(1+8+2)T_b$$

$$\boxed{T_{\mathrm{trame}}=44\,\mu\mathrm{s}}$$

> [!PIEGE]
> Le bit de départ appartient à chaque caractère série. Le code de départ est un caractère entier, appelé trame 0 dans le sujet.

### Q57

**2.1.9 — Durée du paquet complet**

> [!INDICATION]
> Établir une chronologie allant du début du break à la fin de la dernière trame de données.

> [!INDICATION]
> Calculer séparément la durée des deux états précédant la trame 0, puis celle de tous les caractères, trame 0 comprise.

#### Solution

Le *break* et sa fin occupent 22 puis 2 temps de bit. La trame 0 s’ajoute aux 512 trames de données. Sans pause supplémentaire,

$$T_{\mathrm{paquet}}=(22+2)T_b+(1+512)T_{\mathrm{trame}}$$

L’en-tête dure 140 µs et les 512 canaux 22 528 µs.

$$\boxed{T_{\mathrm{paquet}}=22{,}668\,\mathrm{ms}}$$

Le paquet complet représente $22+2+513\times11$ temps de bit, soit 5 667. La multiplication par 4 µs redonne 22 668 µs. Des temps d’attente supplémentaires entre paquets abaisseraient la cadence.

### Q58

**2.1.10 — Rafraîchissement**

> [!INDICATION]
> Repérer deux mises à jour consécutives d’un même canal. Quelle est la durée qui les sépare ?

#### Solution

Un canal reçoit une nouvelle valeur à chaque paquet.

$$f_r=\frac{1}{T_{\mathrm{paquet}}}$$

$$\boxed{f_r\simeq44{,}1\,\mathrm{Hz}}$$

> [!METHODE]
> Conserver la durée en secondes jusqu’au calcul de l’inverse. L’inverse d’un temps de bit donne le débit binaire, celui d’une durée de paquet la fréquence des mises à jour.

### Q59

**2.1.11 — Paliers disponibles**

> [!INDICATION]
> Compter les périodes de rafraîchissement contenues dans la seconde de montée. Préciser l’état de départ.

#### Solution

Avec la valeur imposée de 44 Hz, le nombre de périodes pendant la montée est $N=f_r\Delta t$. On transmet donc **44 paliers en 1 s**, de durée voisine de 22,7 ms chacun. Le niveau nul est l’état initial.

Avec les deux extrémités de la rampe, on peut marquer 45 instants du rang 0 au rang 44. Entre ces repères, il y a 44 intervalles de durée égale.

### Q60

**2.1.12 — Premiers codes de la rampe**

> [!INDICATION]
> Tracer une droite joignant l’état initial au dernier code. Évaluer son ordonnée à chaque instant d’actualisation.

> [!INDICATION]
> Calculer la valeur théorique à chaque rang avant d’arrondir. Pour la suite du calcul, choisir l’échelle 8 bits déjà utilisée pour le code binaire.

#### Solution

En mode 1, on répartit l’excursion de 255 unités sur 44 intervalles depuis zéro. Au rang $j$, on arrondit le code idéal à l’entier le plus proche.

$$k_j=\operatorname{arrondi}\left(\frac{255j}{44}\right)$$

| Rang | Code idéal | Code transmis |
|---:|---:|---:|
| 1 | 5,795 | **6** |
| 2 | 11,591 | **12** |
| 3 | 17,386 | **17** |

La dernière valeur est bien 255. La même règle appliquée au mode 2, avec 65 535 pour maximum, donnerait **1 489, 2 979 et 4 468**.

> [!PIEGE]
> Arrondir une fois le pas à 6, puis additionner ce pas arrondi, donnerait 264 au rang 44. Le variateur arriverait à son maximum trop tôt. L’arrondi porte sur la position idéale, ce qui répartit les écarts.

### Q61

**2.1.13 — Taille d’une marche**

> [!INDICATION]
> Rapporter l’accroissement d’une marche à l’excursion totale. Vérifier le résultat avec les différences de codes consécutifs.

#### Solution

Rapporté à l’excursion totale, le pas idéal représente en pourcentage

$$p_{\mathrm{pas}}=\frac{100}{44}$$

Soit **2,27 % de la pleine échelle**. En 8 bits, les sauts réels de 5 ou 6 codes représentent environ 1,96 % ou 2,35 % de cette échelle.

La variation idéale est de $1\,000/44$ lux à chaque mise à jour, soit environ 22,7 lx. Le rapport à 1 000 lx donne le pourcentage demandé.

### Q62

**2.1.14 — Perception de la montée**

> [!INDICATION]
> Quel éclairement sert de dénominateur au pourcentage de la question précédente ? Refaire la comparaison près de la consigne.

> [!INDICATION]
> Tester ensuite la même marche par rapport à l’éclairement du palier qui la précède au début de la rampe.

#### Solution

Avec la pleine échelle comme référence, **2,27 % reste inférieur à 5 %**. Au voisinage de 500 lx, le plus grand pas arrondi, $6q_1$, vaut environ 23,5 lx, sous les 25 lx du seuil. Dans cette comparaison, la montée paraît continue.

Si « relatif » signifie rapporté à l’éclairement du palier précédent, le saut idéal du palier $j$ au suivant vaut $1/j$ en valeur relative pour $j>0$. Il dépasse 5 % pour les rangs inférieurs à 20. **Le critère relatif seul ne garantit donc pas l’imperceptibilité en début de rampe.**

> [!METHODE]
> Entre les codes 6 et 12, l’écart est de six unités. L’augmentation vaut environ 2,35 % du maximum, mais 100 % de la valeur précédente. Écrire la référence du pourcentage évite d’attribuer au calcul une portée qu’il n’a pas.

## 3. Étude acoustique de la salle d’écoute

**Rappel de cours.** Le niveau en dBu décrit une tension à l’entrée du moniteur. Le niveau en dB SPL décrit la pression acoustique en un point de l’espace. La ligne de sensibilité de l’annexe 16 relie les deux pour une distance et un réglage donnés. Pour des sources décorrélées, les intensités s’ajoutent.

### Q63

**3.1 — Écoute 5.1**

> [!INDICATION]
> Compter les canaux du plan d’écoute, puis identifier le rôle réservé au signal qui se traite séparément.

#### Solution

Le **5** désigne cinq canaux principaux, gauche, centre, droite, ambiance gauche et ambiance droite. Le **.1** désigne le canal LFE, réservé aux effets de basse fréquence. Seules les cinq enceintes principales interviennent dans le calcul demandé.

### Q64

**3.2 — Référence du dBu**

> [!INDICATION]
> Revenir à la définition logarithmique d’un niveau de tension. Quelle est la valeur de référence lorsque ce niveau vaut zéro ?

#### Solution

Le niveau électrique en dBu est référencé à **0,775 V efficaces**.

$$L_{\mathrm{dBu}}=20\log_{10}\left(\frac{U_{\mathrm{eff}}}{0{,}775\,\mathrm{V}}\right)$$

Pour retrouver une tension à partir d’un niveau $L$ exprimé en dBu, on utilise

$$U_{\mathrm{eff}}=0{,}775\times10^{L/20}\,\mathrm{V}$$

Ainsi +4 dBu correspond à environ 1,23 V efficaces et −6 dBu à environ 0,388 V efficaces.

### Q65

**3.3 — Sensibilité de l’enceinte**

> [!INDICATION]
> Dans la colonne de la 8240A, rechercher la ligne qui associe explicitement une tension d’entrée analogique à un niveau et à une distance.

#### Solution

La ligne *Analog input level for 100 dB SPL at 1 m* de l’annexe 16 indique −6 dBu. Pour cette tension d’entrée et sans atténuation, une enceinte fournit donc

$$\boxed{N(1)=100\,\mathrm{dB\ SPL}}$$

> [!PIEGE]
> La valeur de crête annoncée pour une paire d’enceintes concerne une autre mesure. Il faut ici une seule enceinte à un mètre.

### Q66

**3.4 — Passage au niveau nominal**

> [!INDICATION]
> Calculer d’abord l’écart en décibels entre les deux tensions d’entrée. En régime linéaire, comment est-il transmis à la pression ?

#### Solution

En fonctionnement linéaire, la pression est proportionnelle à la tension d’entrée. Le passage de −6 à +4 dBu augmente le niveau de 10 dB.

$$N'_1=N(1)+[4-(-6)]\,\mathrm{dB}$$

$$\boxed{N'_1=110\,\mathrm{dB\ SPL}}$$

La tension est multipliée par $\sqrt{10}$ environ. Avec une sensibilité constante, la pression est multipliée par le même facteur. Le passage au logarithme redonne une élévation de 10 dB.

### Q67

**3.5 — Atténuation par enceinte**

> [!INDICATION]
> Comparer les deux niveaux spécifiés pour une enceinte à la même distance. Ensuite seulement, contrôler la valeur obtenue au centre du cercle.

> [!INDICATION]
> Pour ce contrôle, séparer l’effet de l’éloignement de celui de l’addition de sources indépendantes.

#### Solution

La cible est de 86 dB SPL à 1 m par enceinte.

$$N_a=N'_1-N_{\mathrm{cible}}$$

$$\boxed{N_a=24\,\mathrm{dB}}$$

Le réglage de gain correspondant est **−24 dB**. Pour cinq enceintes de même niveau supposées décorrélées, la distance de 2,5 m et l’addition des intensités donnent, en dB SPL,

$$N_{\text{écoute}}=86-20\log_{10}(2{,}5)+10\log_{10}(5)$$

On retrouve **85,0 dB SPL** au point d’écoute.

> [!METHODE]
> Passer de 1 à 2,5 m coûte 7,96 dB. Les cinq enceintes apportent ensemble 6,99 dB de plus qu’une seule à cette distance. Le bilan est proche de −1 dB. Un calcul de somme cohérente donnerait un autre résultat.

### Q68

**3.6 — Plage de réglage**

> [!INDICATION]
> Lire les atténuations fixes et le débattement du bouton rotatif. Les valeurs fixes peuvent-elles s’ajouter ?

#### Solution

Les commutateurs du groupe 2 permettent de cumuler 10 et 20 dB d’atténuation. Le réglage rotatif ajoute de 0 à 12 dB. L’atténuation maximale est donc **42 dB**. Les 24 dB recherchés se trouvent dans la plage de 20 à 32 dB obtenue avec le seul commutateur de 20 dB et le réglage fin.

### Q69

**3.7 — Position des commandes**

> [!INDICATION]
> Chercher une atténuation fixe qui laisse un complément réalisable par le réglage fin. Lire le numéro de chaque commutateur dans la notice.

#### Solution

Sur chacune des cinq enceintes, en commande manuelle, on applique les réglages suivants.

| Commande de l’annexe 16 | Position | Effet |
|---|---|---:|
| SYSTEM LVL, commutateur 6 (−10 dB) | **OFF** | 0 dB |
| SYSTEM LVL, commutateur 7 (−20 dB) | **ON** | −20 dB |
| System Level, bouton rotatif | **−4 dB** | −4 dB |

La somme des gains donne bien **−24 dB**.

> [!PIEGE]
> Si les deux commutateurs sont sur ON, l’atténuation atteint déjà 30 dB. Le bouton ne peut qu’ajouter de l’atténuation. Il ne permettra pas de remonter de 6 dB.

## 3. Étude acoustique de la salle d’écoute (suite) — Correction acoustique

On passe du réglage des sources à l’étude des réflexions sur les parois. Le gabarit du DR3 concerne la décroissance du son par bande d’octave.

**Rappel de cours.** Un mode décrit la répartition spatiale d’une résonance. Le modèle de Sabine donne une durée de décroissance moyenne à partir du volume et de l’absorption. Ces deux descriptions sont complémentaires. Un temps de réverbération satisfaisant dans une bande ne suffit pas à établir que chaque mode de cette bande est bien amorti.

### Q70

**3.8 — Courbe avant correction, DR3**

> [!INDICATION]
> Dans le tableau 1, distinguer la durée optimale de la durée calculée. Reporter cette dernière sur le premier des deux graphiques.

> [!INDICATION]
> Observer les espacements sur l’axe des fréquences lorsque l’on passe d’un centre d’octave au suivant.

#### Solution

Sur le graphique supérieur du DR3, on place les points de la dernière ligne du tableau 1 de l’annexe 17, puis on les relie. Sur l’axe logarithmique, les abscisses sont régulièrement espacées puisque les fréquences doublent d’une bande à la suivante.

| Fréquence (Hz) | 125 | 250 | 500 | 1 000 | 2 000 | 4 000 |
|---|---:|---:|---:|---:|---:|---:|
| $TR_{60}$ avant (s) | **0,60** | **0,38** | **0,35** | **0,32** | **0,30** | **0,30** |

La courbe descend fortement entre 125 et 250 Hz puis rejoint un palier à 0,30 s.

> [!METHODE]
> Pour situer précisément le premier point, utiliser la fraction de décennie $\log_{10}(125/100)$, soit 0,097. Chaque doublement déplace le point de $\log_{10}(2)$, environ 0,301 fois la distance de 100 à 1 000 Hz.

### Q71

**3.9 — Durée de réverbération**

> [!INDICATION]
> Décrire ce que l’on mesurerait en coupant brusquement une source entretenue, dans une bande de fréquences donnée.

#### Solution

Le **$TR_{60}$** est le temps nécessaire, après l’arrêt de la source, pour que le niveau de pression acoustique réverbérée décroisse de **60 dB** dans la bande de fréquences considérée.

Une décroissance de 60 dB correspond à une pression efficace divisée par $10^3$ et à une énergie divisée par $10^6$. La mesure caractérise la persistance du son dans le local.

### Q72

**3.10 — Zone problématique**

> [!INDICATION]
> Comparer chaque ordonnée du tracé avant travaux aux deux limites du gabarit. La valeur optimale change après la première bande.

#### Solution

On utilise le tracé avant correction de la question 3.8. La limite supérieure vaut $1{,}15\,TR_{\mathrm{opt}}$.

| Bande | Maximum admis | Valeur avant correction |
|---|---:|---:|
| 125 Hz | 0,391 s | 0,60 s |
| 250 Hz | 0,368 s | 0,38 s |
| 500 à 4 000 Hz | 0,368 s | 0,30 à 0,35 s |

**Les graves présentent un excès de réverbération**, net à 125 Hz et encore léger à 250 Hz. Le tracé entre dans le gabarit entre 250 et 500 Hz, vers 330 Hz par interpolation sur l’axe logarithmique.

Entre 250 et 500 Hz, la droite du DR3 descend de 0,030 s. Elle doit descendre de 0,012 s pour atteindre 0,368 s. Le croisement est donc aux quatre dixièmes de l’octave sur l’axe logarithmique.

$$f_{\mathrm{croisement}}\simeq 250\times 2^{0{,}4}\,\mathrm{Hz}$$

Cette estimation dépend du choix de relier les points par des segments. Les deux dépassements aux centres d’octave sont directement établis par le tableau.

### Q73

**3.11 — Fréquences propres**

> [!INDICATION]
> Penser aux réflexions successives entre deux parois et aux endroits où les oscillations de pression se renforcent.

#### Solution

Les fréquences propres sont les **fréquences des modes de vibration de l’air dans le local**. Les réflexions sur les parois permettent l’établissement d’ondes stationnaires, avec nœuds et ventres de pression. Une excitation proche d’une fréquence propre peut produire une forte réponse si le mode est peu amorti.

Entre deux parois rigides parallèles, un mode axial place un nombre entier de demi-longueurs d’onde sur la distance qui les sépare. Les ventres de pression se trouvent notamment contre les parois.

### Q74

**3.12 — Axe vertical**

> [!INDICATION]
> Observer la vue de côté page 15. Quelle hypothèse de la formule des modes axiaux cesse d’être vérifiée sur cet axe ?

#### Solution

La hauteur varie de 3,3 à 2,5 m. Le plafond incliné et le sol ne sont pas parallèles. Il n’existe donc **aucune hauteur unique pour calculer une série de modes purement axiaux verticaux** par la formule du parallélépipède. La salle conserve des modes ayant une composante verticale.

> [!PIEGE]
> La mention « Néant » du tableau de la page 16 vaut pour la série axiale calculée selon le modèle retenu. Les ondes sonores peuvent toujours se réfléchir sur le plafond incliné.

### Q75

**3.13 — Calcul des deux modes axiaux**

> [!INDICATION]
> Ne conserver sous la racine que le terme d’indice non nul pour chaque mode.

> [!INDICATION]
> Comparer les multiples obtenus aux premières valeurs des colonnes « Longueur » et « Largeur » du tableau page 16.

#### Solution

La figure de la page 15 donne une longueur $x=6{,}3\,\mathrm{m}$ et une largeur $y=4{,}6\,\mathrm{m}$. Pour un seul indice non nul, avec $c=340\,\mathrm{m/s}$,

$$f_{5,0,0}=\frac{5c}{2x}$$

$$\boxed{f_{5,0,0}\simeq135\,\mathrm{Hz}}$$

$$f_{0,4,0}=\frac{4c}{2y}$$

$$\boxed{f_{0,4,0}\simeq148\,\mathrm{Hz}}$$

> [!METHODE]
> Le tableau permet une vérification directe. Le cinquième mode de longueur est cinq fois le premier, proche de 27 Hz. Le quatrième mode de largeur est quatre fois le premier, proche de 37 Hz.

### Q76

**3.14 — Origine des résonances**

> [!INDICATION]
> Repérer les fréquences modales voisines dans les deux colonnes. Dans quelle bande d’octave tombent-elles ?

> [!INDICATION]
> Examiner aussi la capacité des murs à absorber le grave avant les travaux.

#### Solution

La bande d’octave centrée sur 125 Hz s’étend approximativement de 88 à 177 Hz. Elle réunit les modes de longueur et de largeur proches de **108 et 111 Hz**, ceux de **135 et 148 Hz**, ainsi que celui à 162 Hz. Le crépi des murs n’absorbe que 5 % de l’énergie incidente à 125 Hz. La proximité de plusieurs modes peu amortis peut ainsi renforcer et prolonger certaines notes graves.

Les limites d’une octave de fréquence centrale $f_c$ sont $f_c/\sqrt{2}$ et $f_c\sqrt{2}$. Ainsi les modes à 108 et 111 Hz, distants de 3 Hz seulement, sont dans la même bande. Le niveau effectivement perçu dépend également de la position des enceintes et de l’auditeur.

### Q77

**3.15 — Aire d’absorption à 125 Hz**

> [!INDICATION]
> Dans le tableau 2, lire les unités des deux groupes de lignes. Seuls les coefficients sans dimension multiplient une surface.

> [!INDICATION]
> Refaire le calcul avant correction en remplaçant le coefficient des deux panneaux par celui du crépi. Comparer avec la durée du premier tableau.

#### Solution

Pour les parois, on multiplie chaque surface $S_i$ par son coefficient d’absorption $\alpha_i$. Les autres lignes du tableau 2 donnent directement les aires équivalentes $A_j$ pour les effectifs indiqués.

$$A=\sum_i\alpha_i S_i+\sum_j A_j$$

| Élément | Calcul à 125 Hz | Aire équivalente (m²) |
|---|---|---:|
| Sol | $29\times0{,}15$ | 4,350 |
| Plafond | $29\times0{,}09$ | 2,610 |
| Vitre | $4{,}5\times0{,}03$ | 0,135 |
| Mur de façade hors vitre | $10{,}7\times0{,}05$ | 0,535 |
| Porte | $1{,}8\times0{,}10$ | 0,180 |
| Mur côté porte | $16{,}5\times0{,}05$ | 0,825 |
| Mur en face de la porte | $18{,}3\times0{,}47$ | 8,601 |
| Mur du fond | $11{,}3\times0{,}47$ | 5,311 |
| 2 personnes | Valeur du groupe | 0,500 |
| 2 fauteuils | Valeur du groupe | 0,280 |
| 5 meubles | Valeur du groupe | 3,000 |
| 5 pièges d’angle | Valeur du groupe | 8,650 |

Les parois totalisent 22,547 m² et les autres éléments 12,430 m².

$$\boxed{A=34{,}977\,\mathrm{m^2}}$$

Cette valeur s’arrondit à **35 m²**.

**Contrôle par différence.** Les deux murs traités représentent 29,6 m². À 125 Hz, le coefficient passe de 0,05 à 0,47. Le supplément d’absorption est

$$\Delta A=29{,}6(0{,}47-0{,}05)\,\mathrm{m^2}$$

On gagne 12,432 m² équivalents. L’aire avant traitement était donc de 22,545 m², ce qui donne 0,596 s par Sabine, en accord avec les 0,60 s publiées dans le tableau 1.

> [!PIEGE]
> Multiplier à nouveau 8,65 m² par les cinq pièges d’angle donnerait à ces seuls éléments plus d’absorption que celle de la salle corrigée entière. Les effectifs sont déjà pris en compte.

### Q78

**3.16 — Durée corrigée à 125 Hz**

> [!INDICATION]
> Écrire la relation de Sabine avec les valeurs arrondies demandées. Prévoir le sens de variation de la durée quand l’absorption augmente.

#### Solution

La formule de Sabine, avec le volume en mètres cubes et l’aire équivalente en mètres carrés, donne

$$TR_{60}=0{,}16\,\frac{V}{A}$$

Pour les valeurs imposées de 84 m³ et 35 m²,

$$\boxed{TR_{60}=0{,}384\,\mathrm{s}}$$

Le produit du coefficient de Sabine par le volume vaut numériquement 13,44. Le quotient par l’aire doit être inférieur à la durée avant correction puisque le volume est resté le même et que l’absorption a augmenté.

### Q79

**3.17 — Courbe après correction, DR3**

> [!INDICATION]
> Compléter la case manquante de la ligne de Sabine du tableau 2. Conserver exactement la même échelle que pour le premier tracé.

#### Solution

On reporte sur le graphique inférieur du DR3 la valeur de 125 Hz calculée en 3.16 et les cinq autres valeurs du tableau 2, à raison d’un même espacement horizontal par octave.

| Fréquence (Hz) | 125 | 250 | 500 | 1 000 | 2 000 | 4 000 |
|---|---:|---:|---:|---:|---:|---:|
| $TR_{60}$ après (s) | **0,384** | **0,31** | **0,30** | **0,33** | **0,33** | **0,34** |

En reliant les points, on obtient un minimum à 500 Hz, puis une remontée jusqu’à 0,34 s à 4 kHz.

Les points **A** (avant) et **B** (après) sont superposés ici pour comparer les deux tracés du DR3. Les graduations verticales sont espacées de 0,01 s. Le premier point B est arrondi au centième sur ce schéma.

```text
TR60 (s)
0,60 | A
     | ·
     |  ·
     |  ·
     |   ·
0,55 |   ·
     |    ·
     |    ·
     |     ·
     |     ·
0,50 |      ·
     |      ·
     |      ·
     |       ·
     |       ·
0,45 |        ·
     |        ·
     |         ·
     |         ·
     |          ·
0,40 |          ·
     |           ·
0,38 | B-        A·
     |   -         ····
     |    -            ···
0,35 |     --             ·A·
0,34 |       -               ····                   -----B
0,33 |        -                  ···-B---------B----
0,32 |         --               ----·A··
0,31 |           B-----      ---        ·····
0,30 |                 ----B-                ··A·········A
     |
     |
     +-|---------|---------|---------|---------|---------|-
       125       250       500       1000      2000      4000 Hz
```

> [!METHODE]
> À 125 Hz, placer le point légèrement sous la limite supérieure. Pour les bandes suivantes, vérifier la légère remontée à partir de 500 Hz. Un tracé systématiquement décroissant trahirait une erreur de lecture.

### Q80

**3.18 — Efficacité de la correction**

> [!INDICATION]
> Tester les six centres d’octave avec leur propre valeur optimale. Vérifier particulièrement le point corrigé le plus proche d’une des limites.

#### Solution

À 125 Hz, le temps passe de 0,60 à 0,384 s. Il est compris entre 0,289 et 0,391 s, soit un écart d’environ +12,9 % par rapport à 0,34 s. De 250 Hz à 4 kHz, les durées corrigées de 0,30 à 0,34 s restent dans l’intervalle admis de 0,272 à 0,368 s.

**La correction par contreplaqué de 5 mm décalé de 50 mm est efficace sur les six bandes étudiées.** Elle atténue surtout la réverbération grave sans rendre excessif le temps de réverbération dans l’aigu.

Le traitement réduit la durée à 125 Hz de 0,216 s, soit 36 % de la durée initiale. À 4 kHz, elle augmente de 0,04 s car le nouveau revêtement y absorbe moins que le crépi. Cette hausse reste acceptable. Le contrôle porte sur les six durées de Sabine, sans préjuger de la réponse exacte à chaque place d’écoute.

## Bilan

**Quatre contrôles à réutiliser**

| Étape | Contrôle utile | Application au JT |
|---|---|---|
| Prise de son | Vérifier successivement pression maximale, tension, alimentation et nombre d’entrées | À 120 dB SPL, le WMS-5 peut dépasser le niveau admis par l’entrée micro de la 633 |
| Distribution | Compter séparément les voies, les paires de transport et les pistes | Un flux Dolby E peut contenir les huit voies d’un 5.1 accompagné d’une paire |
| Éclairage | Distinguer l’écart entre codes et le temps entre deux commandes | Le mode 1 offre 256 codes, mais le paquet complet n’est renouvelé qu’environ 44 fois par seconde |
| Écoute | Comparer les niveaux à une même distance et les durées dans une même octave | −24 dB sur chaque moniteur et 0,384 s de réverbération à 125 Hz après traitement |

**Pour vérifier les trois documents réponses**, on doit retrouver deux blancs à l’intérieur du triangle des primaires sur le DR1, un projecteur hors de la zone hachurée sur le DR2 et six points dans la bande de tolérance après travaux sur le DR3.

Pour réviser, refaire le décodage du double MS en ne gardant que les sommes et différences de voies (Q13 à Q15), retrouver le débit d’une ligne vidéo à partir de sa durée (Q32 et Q33) et recalculer l’absorption par différence entre deux revêtements (Q77). Dans chaque cas, un second calcul court permet de déceler une erreur de signe, de facteur deux ou de comptage.
