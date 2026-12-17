# BTS Audiovisuel — e3 bts mav metiers du son — son sujet 2017 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve E3 du BTS Métiers de l’audiovisuel, option métiers du son, porte sur la fabrication d’un journal télévisé franco-allemand en 1080/50i. Elle dure **6 heures** (coefficient 4), avec calculatrice autonome autorisée. Les deux copies sont séparées.

- **Technologie des équipements et supports** (3 h, Q1 à Q42). Du décollage filmé en Guyane au départ antenne, il faut enregistrer cinq voies, préparer les versions stéréo et 5.1, équiper le plateau et transporter les différentes versions linguistiques.
- **Physique** (3 h, Q43 à Q80). Il faut accorder les blancs des écrans et du plateau, éviter un reflet, commander les projecteurs en DMX puis régler et traiter la salle d’écoute.

Les 17 annexes complètent l’énoncé. Les repères en gras reprennent sa numérotation dans chaque partie. Les points et constructions à porter sur les documents réponses DR1 à DR3 sont donnés avec les solutions.

## Première partie — Technologie des équipements et supports

## 1. Reportage — Prise de son multicanale d’un décollage de fusée

### Q1

#### Solution

**1.1 — Limite acoustique.** L’annexe 1 donne **120 dB SPL à 1 % de distorsion harmonique totale** pour le Sanken WMS-5.

### Q2

#### Solution

**1.2 — Distance minimale.** En champ libre, pour une source ponctuelle, la pression décroît comme l’inverse de la distance. Avec $r_0=1\,\mathrm{m}$, il faut perdre au moins $192-120=72\,\mathrm{dB}$.

$$L_p(r)=L_p(r_0)-20\log_{10}(r/r_0)$$

$$r_{\min}=r_0\,10^{[L_p(r_0)-L_{\max}]/20}$$

$$\boxed{r_{\min}\simeq 3\,981\,\mathrm{m}}$$

Il faut donc **environ 4 km** dans ce modèle. À 5 km, le niveau prévisible est de 118 dB SPL environ, soit 2 dB de marge.

### Q3

#### Solution

**1.3 — Temps de trajet.** En prenant pour célérité du son dans l’air $c=340\,\mathrm{m\,s^{-1}}$, le retard sur la lumière, dont le temps de trajet est négligeable ici, vaut

$$t=\frac{d}{c}$$

$$\boxed{t\simeq 14{,}7\,\mathrm{s}}$$

### Q4

#### Solution

**1.4 — Synchronisation au montage.** On cale d’abord les enregistrements avec un code temporel commun, s’il existe. On repère ensuite l’allumage à l’image et l’attaque du son sur les pistes de la 633. On **avance ensemble les pistes son** d’environ 14,7 s à partir du calage temporel, puis on ajuste la coïncidence des deux repères. Le son témoin aide à identifier l’événement, mais il a lui aussi subi un retard de propagation.

### Q5

#### Solution

**1.5 — Adaptation en tension.** À 1 kHz, l’impédance de sortie du WMS-5 vaut $120\,\Omega$. L’entrée XLR micro de la 633 accepte les sources jusqu’à $600\,\Omega$ et présente $4\,000\,\Omega$ (annexes 1 et 4).

$$\frac{Z_{\text{entrée}}}{Z_{\mathrm{sortie}}}=\frac{4\,000}{120}$$

Le rapport est d’environ 33. Le diviseur de tension transmet $4\,000/4\,120$, soit 97 % de la tension à vide. **Les impédances conviennent.**

### Q6

#### Solution

**1.6 — Fréquence d’échantillonnage.** On choisit **48 kHz**, fréquence de travail usuelle en vidéo. L’annexe 3 confirme l’enregistrement WAV sur dix pistes à cette fréquence en 24 bits.

### Q7

#### Solution

**1.7 — Canaux du microphone.** L’annexe 2 montre **cinq sorties à enregistrer séparément**. Ce sont le centre C, les voies avant L et R et les voies d’ambiance gauche Ls et droite Rs. Le microphone ne fournit pas de sortie de grave séparée.

### Q8

#### Solution

**1.8 — Durée sur carte SD.** Pour $N$ pistes PCM, $b$ bits par échantillon et une fréquence $f_e$, le débit en octets par seconde est

$$D=\frac{Nf_e b}{8}$$

Pour dix pistes à 48 kHz et 24 bits, chaque échantillon occupe trois octets par piste.

$$D=1\,440\,000\,\mathrm{o/s}$$

Avec la capacité commerciale $C=10^9$ octets, sans en-têtes ni réserve du système de fichiers,

$$T=\frac{C}{D}$$

$$\boxed{T\simeq 694{,}4\,\mathrm{s}}$$

La carte contient donc **environ 11 min 34 s**. Les dix pistes possibles sur la 633 comprennent six entrées et quatre bus enregistrables (L, R, Aux 1 et Aux 2). Dix sources indépendantes exigeraient davantage d’entrées.

### Q9

#### Solution

**1.9 — Niveau électrique et raccordement.** La sensibilité nominale à 1 kHz est $S=44{,}7\,\mathrm{mV/Pa}$. À 120 dB SPL, avec $p_0=20\,\mu\mathrm{Pa}$,

$$p=p_0\,10^{L_p/20}$$

$$p=20\,\mathrm{Pa}$$

$$U_0=S\,p$$

$$\boxed{U_0=0{,}894\,\mathrm{V_{eff}}}$$

Le niveau $20\log_{10}(U_0/0{,}775\,\mathrm{V})$ vaut **+1,24 dBu** (environ −1 dBV). Même en tenant compte de la charge de $4\,\mathrm{k}\Omega$, il reste environ 0,868 V, au-dessus du maximum micro de **0 dBu**.

On peut intercaler sur les trois entrées XLR micro des **atténuateurs symétriques de 10 dB laissant passer l’alimentation fantôme**. Pour les deux autres voies, on utilise des préamplificateurs externes avec alimentation fantôme et marge d’entrée suffisante, reliés aux entrées ligne TA3. On égalise les gains des cinq chaînes. Chaque sortie du WMS-5 demande 48 V fantôme et moins de 4 mA. Une autre solution est d’alimenter les cinq voies extérieurement et d’utiliser les entrées ligne, dont les XLR acceptent jusqu’à +40 dBu.

### Q10

#### Solution

**1.10 — Transduction.** La mention *DC biased condenser* désigne une **transduction électrostatique à condensateur polarisé en continu**. Les déplacements de la membrane font varier la capacité formée avec la contre-électrode.

### Q11

#### Solution

**1.11 — Climat tropical.** Pour éviter les courants de fuite et les craquements d’une capsule humide, on **laisse le microphone s’acclimater dans son étui fermé** en sortant d’un local climatisé. On protège la prise de son des projections et du vent par une protection acoustiquement transparente. On vérifie l’absence de condensation avant la mise sous tension et on range le matériel sec avec un dessiccant.

### Q12

#### Solution

**1.12 — Dispositif d’écoute.** Les trois voies frontales et les deux voies d’ambiance correspondent à une **écoute multicanale 5.0**. Elles constituent les cinq voies principales d’une installation 5.1.

### Q13

#### Solution

**1.13 — Couple MS.** Un microphone médian M vise la scène. Un bidirectionnel S en huit, aussi proche que possible du premier, présente son lobe positif à gauche et son lobe négatif à droite. On décode avec un coefficient de largeur $k$.

$$L=M+kS$$

$$R=M-kS$$

La largeur se règle au mixage et la demi-somme mono restitue M. La quasi-coïncidence limite les écarts temporels. En contrepartie, il faut une matrice de décodage, une polarité correcte et des gains appariés. Un excès de S rend les deux voies très opposées et déstabilise le centre.

### Q14

#### Solution

**1.14 — Décodage du double MS.** On note $F$ le signal *Front Mid*, $B$ le signal *Rear Mid* et $S$ le signal latéral positif à gauche. L’inverseur REV de l’annexe 2 donne $-S$ pour les deux sorties droites. À des gains de normalisation près, le matriçage est

$$\boxed{L=F+S}$$

$$\boxed{R=F-S}$$

$$\boxed{C=F}$$

$$\boxed{L_s=B+S}$$

$$\boxed{R_s=B-S}$$

### Q15

#### Solution

**1.15 — Propriétés du matriçage.** **Trois signaux suffisent pour former cinq sorties** avec un ensemble compact et une bonne cohérence temporelle. Si les composantes sont accessibles, le dosage de S règle l’ouverture. En revanche, la demi-somme avant redonne C et les deux différences gauche-droite valent $2S$. Les cinq signaux sont donc liés par construction. L’information latérale est commune à l’avant et à l’arrière.

### Q16

#### Solution

**1.16 — Canal LFE.** Le **canal LFE** (*Low Frequency Effects*) est la voie d’effets de basse fréquence du 5.1, repérée par le « .1 ». Elle transporte un contenu spécifique de bande réduite. Le caisson peut aussi reproduire des graves redirigés depuis les voies principales.

### Q17

#### Solution

**1.17 — Grave disponible.** Le WMS-5 est spécifié de **50 Hz à 20 kHz**. Pour un canal limité ici à 85 Hz, la partie exploitable garantie par la bande annoncée s’étend donc **de 50 à 85 Hz**. On peut former un LFE partiel. La réponse dans l’extrême grave, sous 50 Hz, reste inconnue.

### Q18

#### Solution

**1.18 — Fabrication du LFE.** On prélève une copie de C, qui contient déjà le signal médian avant. On peut y ajouter, après vérification des phases et des niveaux, le médian arrière obtenu par demi-somme de Ls et Rs. On applique à cet envoi mono un **passe-bas à 85 Hz**. On règle séparément le niveau des effets et on conserve les cinq originaux en pleine bande. À la prise, le coupe-bas de la 633 doit rester désactivé sur ces sources.

### Q19

#### Solution

**1.19 — Réduction stéréophonique.** Un repli stéréo de type Lo/Ro répartit le centre à parts égales et renvoie chaque ambiance de son côté. On adopte par exemple un coefficient $a=1/\sqrt{2}$ (−3 dB environ) et un gain commun $g$ préservant la marge.

$$\boxed{L_o=g(L+aC+aL_s)}$$

$$\boxed{R_o=g(R+aC+aR_s)}$$

On contrôle les crêtes et l’écoute mono. Le canal d’effets éventuel est exclu de ce repli.

### Q20

#### Solution

**1.20 — Timbre après réduction.** **Le repli idéal n’introduit pas de coloration systématique par décalage temporel.** Pour des composantes coïncidentes, les coefficients sont constants et aucun retard n’est ajouté. La répartition spatiale et les niveaux changent. Si la prise arrière contient une ambiance de spectre différent ou si les capsules ont des réponses en phase différentes, le timbre perçu du mélange peut toutefois changer.

## 2. Plateau — Captation microphonique

### Q21

#### Solution

**2.1 — Directivité du COS-11.** Les courbes polaires de l’annexe 5 restent presque circulaires de 1 à 20 kHz. La variation avec l’angle est faible, même à l’arrière. Le COS-11 est **omnidirectionnel**, avec de petits écarts dans l’extrême aigu.

### Q22

#### Solution

**2.2 — Dimensions de la capsule.** La faible directivité à 20 kHz indique que la capsule est petite devant la longueur d’onde correspondante.

$$\lambda=\frac{c}{f}$$

$$\lambda\simeq 17\,\mathrm{mm}$$

Il s’agit d’un **microphone miniature de type cravate** (*lavalier*). Le diagramme ne suffit pas à en donner le diamètre exact.

### Q23

#### Solution

**2.3 — Bande de sensibilité maximale.** L’annexe 5 montre une bosse entre **environ 3 et 9 kHz**, culminant vers **6 kHz**, environ 8 dB au-dessus du médium. Cette zone met en relief les consonnes fricatives, en particulier les sifflantes comme /s/ et /z/, ainsi que les chuintantes.

### Q24

#### Solution

**2.4 — Effet du vêtement.** Un tissu léger devant la capsule atténue surtout les aigus et réduit la bosse de présence. **L’intelligibilité peut rester bonne** si la perte est modérée, grâce à la sursensibilité dans la bande des consonnes. Des plis, une occultation plus forte ou des frottements risquent en revanche de masquer ces consonnes.

### Q25

#### Solution

**2.5 — Choix pour le plateau.** **Le choix convient** pour une fixation discrète au revers, à proximité de la bouche. L’omnidirectivité tolère les mouvements de la tête. La remontée des aigus compense en partie la perte de hautes fréquences liée à la position sur le buste. La proximité favorise le son direct, mais la capsule rejette peu les bruits du plateau et les retours. On maîtrise donc le niveau des rappels et les frottements.

### Q26

#### Solution

**2.6 — Canal de télévision.** De 21 à 69 inclus, il y a $69-21+1=49$ canaux. Leur largeur est

$$\Delta f=\frac{f_{\max}-f_{\min}}{N}$$

Pour les bornes de 470 et 862 MHz, on obtient

$$\boxed{\Delta f=8\,\mathrm{MHz}}$$

### Q27

#### Solution

**2.7 — Banque 6, canal 1.** Le préréglage de l’émetteur est **608,000 MHz** (annexe 6). La borne basse du canal TV de numéro $n$ vaut, en MHz,

$$f_{\mathrm{bas}}(n)=470+8(n-21)$$

608 MHz appartient au canal TV **38**, de 606 à 614 MHz. À Strasbourg, l’histogramme n’indique aucune occupation pour le 38, entre les barres des canaux 37 et 39. **Oui, ce réglage est utilisable d’après le relevé fourni.**

## 3. Plateau — Traitement et départs audios

### Q28

#### Solution

**3.1 — Multiplexeur.** Le MUX reçoit la vidéo programme SDI et les huit flux AES3 traités. Il **insère ces flux audio dans les espaces de données auxiliaires du signal HD-SDI** et fournit une sortie commune, synchronisée avec l’image. Les codeurs Dolby E interviennent en amont.

### Q29

#### Solution

**3.2 — Débits AES3.** Chaque période d’échantillonnage transporte deux sous-trames de 32 bits, dont 24 bits audio chacune. À $f_e=48\,000\,\mathrm{Hz}$,

$$D_{\mathrm{net}}=2\times24\,f_e$$

$$\boxed{D_{\mathrm{net}}=2{,}304\,\mathrm{Mbit/s}}$$

$$D_{\mathrm{brut}}=2\times32\,f_e$$

$$\boxed{D_{\mathrm{brut}}=3{,}072\,\mathrm{Mbit/s}}$$

### Q30

#### Solution

**3.3 — Canaux dans un flux Dolby E.** Dans MIXER MAIN (annexe 7), le Dolby E FR est restitué en quatre paires, L/R, C/Sw, Ls/Rs et AD. Le 5.1 occupe six voies et l’audiodescription deux. **Un flux peut donc véhiculer huit canaux**. Pour la VO, seules les trois paires du 5.1 sont représentées en sortie.

### Q31

#### Solution

**3.4 — Compression.** En équivalent de capacité AES3, les huit canaux PCM nécessiteraient quatre liaisons à deux voies. Le Dolby E les transporte sur une seule. Le rapport des débits de transport vaut

$$R=\frac{8\times24\,f_e}{2\times24\,f_e}$$

On obtient **4 pour 1**, soit 25 % du débit initial et **75 % de réduction** dans cette configuration. Pour six voies seules, le même calcul donne 3 pour 1. Il s’agit du rapport d’occupation des liaisons.

### Q32

#### Solution

**3.5 — Débit brut HD-SDI.** Le 1080/50i comporte 50 trames entrelacées, soit 25 images complètes par seconde. Le format 22:11:11 échantillonne chaque différence de couleur à la moitié de la fréquence de luminance. Pour deux positions de luminance, on transmet donc quatre mots de 10 bits.

En comptant les intervalles de suppression, le format 1080/50i utilise 2 640 périodes de luminance par ligne et 1 125 lignes par image. Avec $N_H$ périodes, $N_V$ lignes et $f_i$ images par seconde,

$$D_{\mathrm{brut}}=N_H N_V f_i\times 2\times10$$

$$\boxed{D_{\mathrm{brut}}=1{,}485\,\mathrm{Gbit/s}}$$

### Q33

#### Solution

**3.6 — Débit de l’image active.** Seuls les $1\,920\times1\,080$ pixels actifs participent à l’image visible, à raison de 20 bits par pixel en moyenne.

$$D_{\text{vidéo}}=1\,920\times1\,080\times25\times20$$

$$\boxed{D_{\text{vidéo}}=1{,}0368\,\mathrm{Gbit/s}}$$

L’image occupe **69,8 %** du débit brut. La différence de 448,2 Mbit/s comprend notamment les intervalles de suppression, les repères de synchronisation et les données auxiliaires.

### Q34

#### Solution

**3.7 — Audio embarqué.** L’entrée SDI IN de MIXER MAIN comporte **huit emplacements AES3**. Quatre sont marqués PCM, trois Dolby E et un *Spare*. La capacité audio nette totale se calcule sur les huit paires.

$$D_{\mathrm{audio}}=8D_{\mathrm{net,AES3}}$$

$$\boxed{D_{\mathrm{audio}}=18{,}432\,\mathrm{Mbit/s}}$$

Sans la réserve, les sept emplacements affectés représentent 16,128 Mbit/s de capacité utile.

### Q35

#### Solution

**3.8 — Canaux après décodage.** Les quatre paires PCM donnent huit canaux. Le schéma montre huit canaux issus du Dolby E FR et six issus du Dolby E VO. Il ne détaille pas le contenu du Dolby E GE. La réserve ne compte pour aucun programme.

$$N=4\times2+8+6+N_{\mathrm{GE}}$$

On identifie **22 voies plus celles du flux allemand**. En comptant les six voies VO représentées, on aurait **28 voies** si le programme allemand est en 5.1 seul, ou **30 voies** si ce 5.1 est accompagné d’une paire supplémentaire. Si l’on compte la capacité maximale des trois flux Dolby E à huit voies chacun, on obtient **32 canaux** hors réserve. Le synoptique ne fixe pas un nombre unique de voies effectivement encodées à l’entrée.

### Q36

#### Solution

**3.9 — Transport sans Dolby E.** **Une seule entrée ne suffit pas en PCM linéaire.** Les huit flux AES3 offrent seize voies PCM, réserve comprise. Les 22 voies déjà identifiées dépassent cette capacité. Il faudrait réduire le nombre de voies, employer un autre codage compact compatible ou ajouter une liaison.

### Q37

#### Solution

**3.10 — Traitements AERO AIR.** Les annexes 8 et 9 montrent un **contrôle de la dynamique et du niveau** par réduction de bruit multibande, égalisation paramétrique, réglage automatique du gain global puis par bande et limitation de crête par anticipation. L’appareil peut aussi convertir la stéréo en 5.1, produire une réduction stéréo de contrôle et superposer une voix locale au programme ou remplacer celui-ci par un autre.

### Q38

#### Solution

**3.11 — Crêtes et sonie à court terme.** La figure 2C de l’annexe 12 fixe les **crêtes vraies à −3 dBTP au maximum**. La figure 2B rapporte la sonie à court terme, mesurée sur 3 s, à la référence de −23 LUFS.

| Durée du programme | Excursion à court terme | Niveau correspondant |
|---|---|---|
| Plus de 2 min, dialogue du JT | ±7 LU | **−30 à −16 LUFS** |
| Moins de 2 min | +3 LU au maximum | **−20 LUFS au maximum** |

La tolérance de ±1 LU indiquée pour la moyenne des programmes longs concerne la mesure intégrée.

## 4. Sonorisation et sécurité électrique

### Q39

#### Solution

**4.1 — Amplificateur des quatre rappels.** Chaque PS8 a une impédance nominale de $8\,\Omega$ et l’annexe 10 préconise 200 à 500 W sous cette charge. Avec une enceinte par canal sans pontage, le 4×1 fournit au maximum 600 W par canal, contre 1 900 W pour le 4×4. On retient le **NXAMP 4×1**, mieux dimensionné, avec le réglage de protection PS8 et une limitation adaptée. Même ses 600 W dépassent la plage conseillée.

### Q40

#### Solution

**4.2 — Tension de sortie.** Pour le 4×4 dans le cas distinct d’une charge assimilée à une résistance de $2\,\Omega$, on emploie la puissance de **4 000 W par canal**.

$$P=\frac{U_{\mathrm{eff}}^2}{R}$$

$$U_{\mathrm{eff}}=\sqrt{PR}$$

$$\boxed{U_{\mathrm{eff}}\simeq 89{,}4\,\mathrm{V}\ \text{par canal}}$$

### Q41

#### Solution

**4.3 — Risque de contact.** **Oui.** Les 89,4 V efficaces disponibles entre les bornes d’une sortie dépassent le seuil de 50 V alternatifs en milieu sec retenu dans l’énoncé. Un contact direct avec ces conducteurs présente un danger.

### Q42

#### Solution

**4.4 — Connectique.** On utilise des **connecteurs pour haut-parleurs speakON à contacts protégés**, à verrouillage, avec câble isolé. L’annexe 10 indique deux embases NL4MP à quatre pôles sur chaque PS8. Les contacts en retrait évitent l’accès direct aux parties sous tension.

## Deuxième partie — Physique

## 1. Étude des écrans de diffusion et de l’éclairage du plateau

**1.1. Étude du réglage colorimétrique**

### Q43

#### Solution

**1.1.1 — Blanc de référence.** **D65** désigne un illuminant normalisé de la famille des lumières du jour (*daylight*). Le nombre 65 renvoie à une **température de couleur proximale d’environ 6 500 K**.

### Q44

#### Solution

**1.1.2 — Commandes du blanc à 100 %.** Le signal de luminance est une somme à coefficients positifs.

$$E_Y=0{,}2126E_R+0{,}7152E_G+0{,}0722E_B$$

La somme des trois coefficients vaut 1. Comme aucune commande ne peut dépasser 1, toute commande inférieure à 1 ferait descendre la luminance sous 100 %. Il faut donc

$$\boxed{(E_{R1},E_{G1},E_{B1})=(1,1,1)}$$

### Q45

#### Solution

**1.1.3 — Coordonnées de D65.** Pour les trois commandes à l’unité, le dénominateur commun des deux expressions vaut

$$D=0{,}6442+1{,}192+1{,}2033$$

On trouve $D=3{,}0395$. Les numérateurs valent respectivement 0,9504 et 1.

$$x=\frac{0{,}9504}{3{,}0395}$$

$$y=\frac{1}{3{,}0395}$$

On retrouve **$x\simeq0{,}3127$ et $y\simeq0{,}3290$**, aux arrondis des coefficients près.

### Q46

#### Solution

**1.1.4 — Diagramme CIE xy, DR1.** Sur le DR1, on reporte $x$ en abscisse et $y$ en ordonnée, à raison de 0,05 par petit carreau.

| Point | $x$ | $y$ |
|---|---:|---:|
| R | 0,640 | 0,330 |
| G | 0,300 | 0,600 |
| B | 0,150 | 0,060 |
| D65 | 0,3127 | 0,3290 |
| M | 0,425 | 0,400 |
| E | 1/3 | 1/3 |

Les deux blancs sont à l’intérieur du triangle RGB. Depuis E, la demi-droite passant par D65 part vers la gauche et légèrement vers le bas, dans la direction du **bleu-cyan**. Celle passant par M monte vers la droite, vers le **jaune-orangé**. Le blanc à 3 200 K est donc plus chaud que D65.

## 1.2. Emplacement des projecteurs d’éclairage

### Q47

#### Solution

**1.2.1 — Champ du miroir, DR2.** Sur la coupe du DR2, on repère les bords inférieur I et supérieur H du mur d’écrans à 0,40 m et 2,50 m du sol. On trace IC et HC. On place le symétrique $C'$ de C à 7 m derrière le plan des écrans, à 1,60 m du sol. On prolonge $C'I$ et $C'H$ au-delà de I et H vers le plateau. On peut aussi construire directement ces deux demi-droites par symétrie des rayons IC et HC par rapport aux normales horizontales en I et H. On hachure la région comprise entre elles, au-dessus du sol. Les rayons arrivent sur I et H puis repartent vers C.

Les cotes de 3,50 m entre P et A et de 1,80 m entre A et le mur donnent 5,30 m horizontalement entre P et l’écran. À son aplomb, la hauteur de la limite supérieure est donnée par les triangles semblables.

$$h_{\mathrm{lim}}=2{,}50+\frac{2{,}50-1{,}60}{7}\times5{,}30$$

$$h_{\mathrm{lim}}\simeq3{,}18\,\mathrm{m}$$

À 4 m, **P est au-dessus du champ réfléchi**.

### Q48

#### Solution

**1.2.2 — Position du reflet, DR2.** On place l’image virtuelle $P'$ du projecteur à 5,30 m derrière l’écran et à 4 m de haut. Le segment $CP'$ coupe le prolongement du miroir à une hauteur

$$h=1{,}60+(4-1{,}60)\frac{7}{7+5{,}30}$$

$$\boxed{h\simeq2{,}97\,\mathrm{m}}$$

Le point de réflexion requis se situe environ 47 cm au-dessus du bord H. **La caméra ne voit pas le reflet du projecteur.**

## 2. Étude de la télécommande des projecteurs du plateau TV

**2.1. Étude du protocole DMX-512A**

### Q49

#### Solution

**2.1.1 — Résolution sur un octet.** Chaque bit offre deux états. Le nombre de codes distincts sur $n$ bits est $2^n$. Sur 8 bits, le mode 1 offre **256 valeurs**, de 0 à 255 inclus.

### Q50

#### Solution

**2.1.2 — Conversion du code.** Dans $1000\,0000_2$, seul le bit de poids $2^7$ est à 1. Le code décimal est **128**. Le tableau du mode 1 associe 0 et 255 aux deux extrémités de la plage. Pour une commande linéaire,

$$E(k)=E_{\max}\frac{k}{255}$$

$$E(128)=1\,000\times\frac{128}{255}\,\mathrm{lx}$$

$$\boxed{E(128)\simeq502\,\mathrm{lx}}$$

### Q51

#### Solution

**2.1.3 — Écart à la consigne.** La fraction de pleine échelle, en pourcentage, est

$$p=100\times\frac{128}{255}$$

On obtient **50,20 %**. Le code convient **à environ 2 lx près** pour la consigne de 500 lx. L’égalité exacte demanderait le code 127,5, entre 127 et 128.

### Q52

#### Solution

**2.1.4 — Résolution sur deux octets.** Les deux octets HI et LO forment un mot de 16 bits. Il existe **$2^{16}=65\,536$ valeurs**, de 0 à 65 535 inclus.

### Q53

#### Solution

**2.1.5 — Quanta d’éclairement.** Entre les deux extrémités incluses, $2^n$ codes délimitent $2^n-1$ intervalles. Le pas de commande est

$$q(n)=\frac{E_{\max}-E_{\min}}{2^n-1}$$

Pour une excursion de 1 000 lx, on obtient

$$\boxed{q_1\simeq3{,}92\,\mathrm{lx}}$$

$$\boxed{q_2\simeq0{,}0153\,\mathrm{lx}}$$

### Q54

#### Solution

**2.1.6 — Intérêt visuel du mode 2.** Le seuil donné vaut $\Delta E_{\mathrm{seuil}}=0{,}05\times500\,\mathrm{lx}$, soit **25 lx**. Même le pas de 3,92 lx du mode 1 est nettement inférieur à ce seuil. **Huit bits suffisent pour ce réglage visuel autour de 500 lx.** Le mode 2 affine la commande sans avantage perceptible pour ce seul critère.

### Q55

#### Solution

**2.1.7 — Débit de transmission.** La durée d’un bit est $T_b=4\,\mu\mathrm{s}$ (page 12). En codage NRZ, le débit binaire vaut

$$D_b=\frac{1}{T_b}$$

$$\boxed{D_b=250\,\mathrm{kbit/s}}$$

### Q56

#### Solution

**2.1.8 — Durée d’une trame de canal.** Un bit de départ, huit bits de données et deux bits d’arrêt occupent onze temps de bit.

$$T_{\mathrm{trame}}=(1+8+2)T_b$$

$$\boxed{T_{\mathrm{trame}}=44\,\mu\mathrm{s}}$$

### Q57

#### Solution

**2.1.9 — Durée du paquet complet.** Le *break* et sa fin occupent 22 puis 2 temps de bit. La trame 0 s’ajoute aux 512 trames de données. Sans pause supplémentaire,

$$T_{\mathrm{paquet}}=(22+2)T_b+(1+512)T_{\mathrm{trame}}$$

L’en-tête dure 140 µs et les 512 canaux 22 528 µs.

$$\boxed{T_{\mathrm{paquet}}=22{,}668\,\mathrm{ms}}$$

### Q58

#### Solution

**2.1.10 — Rafraîchissement.** Un canal reçoit une nouvelle valeur à chaque paquet.

$$f_r=\frac{1}{T_{\mathrm{paquet}}}$$

$$\boxed{f_r\simeq44{,}1\,\mathrm{Hz}}$$

### Q59

#### Solution

**2.1.11 — Paliers disponibles.** Avec la valeur imposée de 44 Hz, le nombre de périodes pendant la montée est $N=f_r\Delta t$. On transmet donc **44 paliers en 1 s**, de durée voisine de 22,7 ms chacun. Le niveau nul est l’état initial.

### Q60

#### Solution

**2.1.12 — Premiers codes de la rampe.** En mode 1, on répartit l’excursion de 255 unités sur 44 intervalles depuis zéro. Au rang $j$, on arrondit le code idéal à l’entier le plus proche.

$$k_j=\operatorname{arrondi}\left(\frac{255j}{44}\right)$$

| Rang | Code idéal | Code transmis |
|---:|---:|---:|
| 1 | 5,795 | **6** |
| 2 | 11,591 | **12** |
| 3 | 17,386 | **17** |

La dernière valeur est bien 255. La même règle appliquée au mode 2, avec 65 535 pour maximum, donnerait **1 489, 2 979 et 4 468**.

### Q61

#### Solution

**2.1.13 — Taille d’une marche.** Rapporté à l’excursion totale, le pas idéal représente en pourcentage

$$p_{\mathrm{pas}}=\frac{100}{44}$$

Soit **2,27 % de la pleine échelle**. En 8 bits, les sauts réels de 5 ou 6 codes représentent environ 1,96 % ou 2,35 % de cette échelle.

### Q62

#### Solution

**2.1.14 — Perception de la montée.** Avec la pleine échelle comme référence, **2,27 % reste inférieur à 5 %**. Au voisinage de 500 lx, le plus grand pas arrondi, $6q_1$, vaut environ 23,5 lx, sous les 25 lx du seuil. Dans cette comparaison, la montée paraît continue.

Si « relatif » signifie rapporté à l’éclairement du palier précédent, le saut idéal du palier $j$ au suivant vaut $1/j$ en valeur relative pour $j>0$. Il dépasse 5 % pour les rangs inférieurs à 20. **Le critère relatif seul ne garantit donc pas l’imperceptibilité en début de rampe.**

## 3. Étude acoustique de la salle d’écoute

### Q63

#### Solution

**3.1 — Écoute 5.1.** Le **5** désigne cinq canaux principaux, gauche, centre, droite, ambiance gauche et ambiance droite. Le **.1** désigne le canal LFE, réservé aux effets de basse fréquence. Seules les cinq enceintes principales interviennent dans le calcul demandé.

### Q64

#### Solution

**3.2 — Référence du dBu.** Le niveau électrique en dBu est référencé à **0,775 V efficaces**.

$$L_{\mathrm{dBu}}=20\log_{10}\left(\frac{U_{\mathrm{eff}}}{0{,}775\,\mathrm{V}}\right)$$

### Q65

#### Solution

**3.3 — Sensibilité de l’enceinte.** La ligne *Analog input level for 100 dB SPL at 1 m* de l’annexe 16 indique −6 dBu. Pour cette tension d’entrée et sans atténuation, une enceinte fournit donc

$$\boxed{N(1)=100\,\mathrm{dB\ SPL}}$$

### Q66

#### Solution

**3.4 — Passage au niveau nominal.** En fonctionnement linéaire, la pression est proportionnelle à la tension d’entrée. Le passage de −6 à +4 dBu augmente le niveau de 10 dB.

$$N'_1=N(1)+[4-(-6)]\,\mathrm{dB}$$

$$\boxed{N'_1=110\,\mathrm{dB\ SPL}}$$

### Q67

#### Solution

**3.5 — Atténuation par enceinte.** La cible est de 86 dB SPL à 1 m par enceinte.

$$N_a=N'_1-N_{\mathrm{cible}}$$

$$\boxed{N_a=24\,\mathrm{dB}}$$

Le réglage de gain correspondant est **−24 dB**. Pour cinq enceintes de même niveau supposées décorrélées, la distance de 2,5 m et l’addition des intensités donnent, en dB SPL,

$$N_{\text{écoute}}=86-20\log_{10}(2{,}5)+10\log_{10}(5)$$

On retrouve **85,0 dB SPL** au point d’écoute.

### Q68

#### Solution

**3.6 — Plage de réglage.** Les commutateurs du groupe 2 permettent de cumuler 10 et 20 dB d’atténuation. Le réglage rotatif ajoute de 0 à 12 dB. L’atténuation maximale est donc **42 dB**. Les 24 dB recherchés se trouvent dans la plage de 20 à 32 dB obtenue avec le seul commutateur de 20 dB et le réglage fin.

### Q69

#### Solution

**3.7 — Position des commandes.** Sur chacune des cinq enceintes, en commande manuelle, on applique les réglages suivants.

| Commande de l’annexe 16 | Position | Effet |
|---|---|---:|
| SYSTEM LVL, commutateur 6 (−10 dB) | **OFF** | 0 dB |
| SYSTEM LVL, commutateur 7 (−20 dB) | **ON** | −20 dB |
| System Level, bouton rotatif | **−4 dB** | −4 dB |

La somme des gains donne bien **−24 dB**.

## 3. Étude acoustique de la salle d’écoute (suite) — Correction acoustique

### Q70

#### Solution

**3.8 — Courbe avant correction, DR3.** Sur le graphique supérieur du DR3, on place les points de la dernière ligne du tableau 1 de l’annexe 17, puis on les relie. Sur l’axe logarithmique, les abscisses sont régulièrement espacées puisque les fréquences doublent d’une bande à la suivante.

| Fréquence (Hz) | 125 | 250 | 500 | 1 000 | 2 000 | 4 000 |
|---|---:|---:|---:|---:|---:|---:|
| $TR_{60}$ avant (s) | **0,60** | **0,38** | **0,35** | **0,32** | **0,30** | **0,30** |

La courbe descend fortement entre 125 et 250 Hz puis rejoint un palier à 0,30 s.

### Q71

#### Solution

**3.9 — Durée de réverbération.** Le **$TR_{60}$** est le temps nécessaire, après l’arrêt de la source, pour que le niveau de pression acoustique réverbérée décroisse de **60 dB** dans la bande de fréquences considérée.

### Q72

#### Solution

**3.10 — Zone problématique.** On utilise le tracé avant correction de la question 3.8. La limite supérieure vaut $1{,}15\,TR_{\mathrm{opt}}$.

| Bande | Maximum admis | Valeur avant correction |
|---|---:|---:|
| 125 Hz | 0,391 s | 0,60 s |
| 250 Hz | 0,368 s | 0,38 s |
| 500 à 4 000 Hz | 0,368 s | 0,30 à 0,35 s |

**Les graves présentent un excès de réverbération**, net à 125 Hz et encore léger à 250 Hz. Le tracé entre dans le gabarit entre 250 et 500 Hz, vers 330 Hz par interpolation sur l’axe logarithmique.

### Q73

#### Solution

**3.11 — Fréquences propres.** Les fréquences propres sont les **fréquences des modes de vibration de l’air dans le local**. Les réflexions sur les parois permettent l’établissement d’ondes stationnaires, avec nœuds et ventres de pression. Une excitation proche d’une fréquence propre peut produire une forte réponse si le mode est peu amorti.

### Q74

#### Solution

**3.12 — Axe vertical.** La hauteur varie de 3,3 à 2,5 m. Le plafond incliné et le sol ne sont pas parallèles. Il n’existe donc **aucune hauteur unique pour calculer une série de modes purement axiaux verticaux** par la formule du parallélépipède. La salle conserve des modes ayant une composante verticale.

### Q75

#### Solution

**3.13 — Calcul des deux modes axiaux.** La figure de la page 15 donne une longueur $x=6{,}3\,\mathrm{m}$ et une largeur $y=4{,}6\,\mathrm{m}$. Pour un seul indice non nul, avec $c=340\,\mathrm{m/s}$,

$$f_{5,0,0}=\frac{5c}{2x}$$

$$\boxed{f_{5,0,0}\simeq135\,\mathrm{Hz}}$$

$$f_{0,4,0}=\frac{4c}{2y}$$

$$\boxed{f_{0,4,0}\simeq148\,\mathrm{Hz}}$$

### Q76

#### Solution

**3.14 — Origine des résonances.** La bande d’octave centrée sur 125 Hz s’étend approximativement de 88 à 177 Hz. Elle réunit les modes de longueur et de largeur proches de **108 et 111 Hz**, ceux de **135 et 148 Hz**, ainsi que celui à 162 Hz. Le crépi des murs n’absorbe que 5 % de l’énergie incidente à 125 Hz. La proximité de plusieurs modes peu amortis peut ainsi renforcer et prolonger certaines notes graves.

### Q77

#### Solution

**3.15 — Aire d’absorption à 125 Hz.** Pour les parois, on multiplie chaque surface $S_i$ par son coefficient d’absorption $\alpha_i$. Les autres lignes du tableau 2 donnent directement les aires équivalentes $A_j$ pour les effectifs indiqués.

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

### Q78

#### Solution

**3.16 — Durée corrigée à 125 Hz.** La formule de Sabine, avec le volume en mètres cubes et l’aire équivalente en mètres carrés, donne

$$TR_{60}=0{,}16\,\frac{V}{A}$$

Pour les valeurs imposées de 84 m³ et 35 m²,

$$\boxed{TR_{60}=0{,}384\,\mathrm{s}}$$

### Q79

#### Solution

**3.17 — Courbe après correction, DR3.** On reporte sur le graphique inférieur du DR3 la valeur de 125 Hz calculée en 3.16 et les cinq autres valeurs du tableau 2, à raison d’un même espacement horizontal par octave.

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

### Q80

#### Solution

**3.18 — Efficacité de la correction.** À 125 Hz, le temps passe de 0,60 à 0,384 s. Il est compris entre 0,289 et 0,391 s, soit un écart d’environ +12,9 % par rapport à 0,34 s. De 250 Hz à 4 kHz, les durées corrigées de 0,30 à 0,34 s restent dans l’intervalle admis de 0,272 à 0,368 s.

**La correction par contreplaqué de 5 mm décalé de 50 mm est efficace sur les six bandes étudiées.** Elle atténue surtout la réverbération grave sans rendre excessif le temps de réverbération dans l’aigu.

## Bilan

À 5 km, le WMS-5 respecte la limite acoustique du modèle. La prise de son requiert une avance d’environ **14,7 s** au montage, cinq alimentations fantômes et une marge suffisante à l’entrée des préamplificateurs. Le double MS fournit les voies du 5.0, dont on dérive le canal d’effets et le repli stéréo. Au départ antenne, les huit paires AES3 du HD-SDI imposent un codage compact pour conserver toutes les versions.

Sur le plateau, le blanc des écrans est aligné sur **3 200 K** et le reflet du projecteur passe au-dessus du mur. Le code 128 en mode 1 donne environ **502 lx**. En régie, le réglage de **−24 dB** par enceinte permet d’obtenir environ 85 dB SPL au point d’écoute. Après correction, les six durées de réverbération respectent le gabarit de ±15 %.
