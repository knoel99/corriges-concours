# BTS Audiovisuel — e3 bts mav metiers du son — son corrige 2017 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0fbdae6a0757166061ec868372ea45d5ae7f8b9a#diff-e719df61677c51f3f1b6dd28e932ed712b2aac290e117208f1dca73af547cb88) |

## Présentation du sujet

L’épreuve U3 de physique et technologie des équipements et supports (MVPTESS) porte sur la fabrication et la diffusion d’un journal télévisé bilingue. Elle dure six heures, à raison de trois heures par partie sur deux copies séparées, et comporte 80 questions. Les repères imprimés figurent sous les titres de question.

La **technologie (Q1 à Q42)** suit le signal du microphone à l’antenne. On dimensionne la prise de son du reportage de lancement, on vérifie le choix du micro-cravate et de son canal HF, on compte les voies d’une liaison HD-SDI, puis on dimensionne l’amplification du plateau.

La **physique (Q43 à Q80)** traite d’abord du blanc des écrans et des reflets, puis des niveaux et des délais de la télécommande DMX. Elle se termine par l’étalonnage des enceintes et la correction de la réverbération.

Respecter les trois heures prévues pour chaque partie. Les conversions de niveaux et de débits, les calculs de durée DMX et les réglages d’enceintes font progresser rapidement. Garder du temps pour les trois documents réponses. Les coordonnées, les constructions et les valeurs de tracé ci-dessous permettent de les compléter.

## Première partie — Technologie des équipements et supports

Le trajet du son va de la prise de reportage et du plateau jusqu’à la diffusion. Selon le maillon, la grandeur à suivre est une pression acoustique, une tension, un débit ou un nombre de voies.

## 1. Reportage : prise de son multicanale d’un décollage de fusée

**Rappel de cours.** En champ libre, une source modélisée par un point donne une pression proportionnelle à l’inverse de la distance. Un niveau SPL décrit une pression acoustique, un niveau en dBu décrit une tension. La sensibilité du microphone assure la conversion entre les deux.

### Q1

*Repère du sujet 1.1*

> [!INDICATION]
> Chercher dans la fiche du WMS-5 la limite d’entrée acoustique et la condition de distorsion associée.

#### Solution

L’annexe 1 donne **120 dB SPL** comme niveau maximal de pression acoustique, spécifié pour **1 % de distorsion harmonique totale**.

Cette limite concerne la pression incidente sur le microphone. Le seuil électrique de la mixette se lit dans une autre fiche et se vérifie séparément.

### Q2

*Repère du sujet 1.2*

> [!INDICATION]
> En champ libre, relier la pression à la distance puis exprimer le rapport des pressions en décibels.

> [!INDICATION]
> Écrire l’écart de niveau comme le logarithme d’un rapport sans dimension en prenant comme référence la distance donnée.

#### Solution

Dans le modèle en champ libre avec propagation sphérique, la pression efficace décroît en $1/r$. Le niveau à la distance $r$ est donc

$$
L_p(r)=192\,\mathrm{dB\ SPL}-20\log_{10}\!\left(\frac{r}{1\,\mathrm m}\right)\,\mathrm{dB}
$$

À la limite admissible, la baisse est de 72 dB. La distance minimale selon le modèle vaut

$$
r_{\min}=(1\,\mathrm m)\,10^{72/20}
$$

$$
\boxed{r_{\min}\simeq3{,}98\,\mathrm{km}}
$$

Doubler la distance divise la pression par deux et donne une baisse de $20\log_{10}2$, soit environ 6 dB. Douze doublements donnent ainsi environ 4,10 km, ce qui contrôle l’ordre de grandeur. La distance d’installation sera celle imposée par l’énoncé.

### Q3

*Repère du sujet 1.3*

> [!INDICATION]
> Distinguer le recul acoustique calculé précédemment de la distance d’installation imposée ici.

#### Solution

Pour la distance d’installation de 5 000 m et une célérité de 340 m/s, le temps de propagation est

$$
t=\frac{d}{c}
$$

$$
\boxed{t\simeq14{,}7\,\mathrm s}
$$

Le quotient de mètres par mètres par seconde donne des secondes. À cette distance, le temps de trajet de la lumière est négligeable à l’échelle d’une image vidéo.

### Q4

*Repère du sujet 1.4*

> [!INDICATION]
> Sur une ligne de montage, placer d’abord l’allumage visible puis le transitoire capté au microphone. Dans quel sens déplacer la piste son ?

#### Solution

Il faut **avancer la piste son d’environ 14,7 s**, puis ajuster le décalage au montage pour faire coïncider le transitoire d’allumage et la première image de la mise à feu.

La piste témoin peut aider à rapprocher les enregistrements. Si elle a été captée près du microphone principal, elle porte elle aussi le retard de propagation. L’image de l’allumage reste alors le repère du recalage recherché.

### Q5

*Repère du sujet 1.5*

> [!INDICATION]
> Comparer l’impédance d’entrée à l’impédance de source. Dans un diviseur de tension, quelle valeur permet de conserver la majeure partie de la tension en entrée ?

#### Solution

La sortie du WMS-5 a une impédance de **120 Ω** (annexe 1) et l’entrée micro XLR de la 633 présente **4 kΩ** (annexe 4).

$$
\frac{Z_{\mathrm{in}}}{Z_{\mathrm{s}}}\simeq33{,}3
$$

L’entrée charge peu le microphone. **L’adaptation en tension est satisfaisante** et l’impédance de sortie (120 Ω) reste très inférieure aux 600 Ω pour lesquels l’entrée micro est conçue (annexe 4).

En assimilant ces impédances à des résistances, la fraction de tension transmise est donnée par $Z_{\mathrm{in}}/(Z_{\mathrm{in}}+Z_{\mathrm{s}})$. Ici elle vaut environ 97 %. L’adaptation en impédance ne dit pas si l’entrée supporte la tension maximale du signal.

### Q6

*Repère du sujet 1.6*

> [!INDICATION]
> Relever les fréquences proposées, puis vérifier le nombre de pistes que la mixette conserve selon le mode.

#### Solution

Pour le vidéogramme, on choisit **48 kHz**. Cette fréquence usuelle en vidéo permet les dix pistes demandées ensuite. Aux fréquences de 96 ou 192 kHz, l’annexe 3 indique une limite de six pistes.

À fréquence d’échantillonnage plus élevée, le débit augmente à résolution égale. Ici la contrainte de pistes favorise la fréquence courante de production audiovisuelle.

### Q7

*Repère du sujet 1.7*

> [!INDICATION]
> Compter les sorties du microphone dans le synoptique après la matrice.

#### Solution

On enregistre **cinq canaux** pour le WMS-5, avant gauche, avant droite, centre, arrière gauche et arrière droite. Le schéma de l’annexe 2 les repère L, R, C, LS et RS.

### Q8

*Repère du sujet 1.8*

> [!INDICATION]
> Calculer le volume de données produit par seconde sur l’ensemble des pistes, puis mettre la capacité et le débit dans des unités compatibles.

#### Solution

Pour dix pistes PCM de 24 bits à 48 kHz, le débit utile est

$$
D=Nbf_e
$$

$$
D=11\,520\,000\,\mathrm{bit/s}
$$

La capacité décimale de 1 Go correspond à $8\times10^9$ bits. En négligeant les en-têtes et le formatage,

$$
t_{\max}=\frac{C}{D}
$$

$$
\boxed{t_{\max}\simeq694{,}4\,\mathrm s}
$$

Cela représente environ **11 min 34 s**.

Les dix pistes de la 633 comprennent six entrées et quatre pistes de bus (L, R, Aux 1 et Aux 2). La mixette n’offre que trois entrées micro XLR avec alimentation fantôme. Pour exploiter les cinq sorties du WMS-5, on peut ajouter des préamplis avec alimentation fantôme sur les voies qui rejoignent des entrées ligne.

### Q9

*Repère du sujet 1.9*

> [!INDICATION]
> Convertir le niveau SPL en pression efficace, puis appliquer la sensibilité du WMS-5. Relever la limite correspondant au mode micro de l’entrée XLR.

> [!INDICATION]
> Utiliser la pression de référence du dB SPL puis comparer des tensions efficaces dans la même unité.

#### Solution

Avec $p_0=20\,\mu\mathrm{Pa}$, la pression efficace pour 120 dB SPL est

$$
p=p_0\,10^{L_p/20}
$$

$$
p=20\,\mathrm{Pa}
$$

La sensibilité vaut 44,7 mV/Pa. La tension efficace en sortie du microphone est

$$
U_{\mathrm s}=Sp
$$

$$
\boxed{U_{\mathrm s}=0{,}894\,\mathrm V}
$$

Cela donne environ **+1,24 dBu**. L’entrée micro accepte au plus 0 dBu, soit 0,775 V efficaces. **Elle risque donc de saturer**. Un atténuateur compatible avec l’alimentation fantôme, dimensionné avec une marge, ramène le signal dans la plage admise. On peut aussi utiliser une alimentation fantôme externe et une entrée au niveau ligne approprié.

La sensibilité s’exprime en tension par pascal. Il faut donc convertir les dB SPL avant de multiplier. Même si l’on tient compte du diviseur d’impédances de Q5, la tension en charge reste d’environ 0,868 V, donc supérieure à la limite.

### Q10

*Repère du sujet 1.10*

> [!INDICATION]
> Repérer dans la fiche le type de capsule et son mode de polarisation.

#### Solution

Le WMS-5 utilise des **capsules à condensateur polarisées en continu**. La membrane mobile fait varier la capacité, d’où une **transduction électrostatique**. L’annexe 1 indique une alimentation fantôme de 48 V (tolérance ±4 V).

La pression fait déplacer la membrane par rapport à l’électrode fixe. La variation de capacité est alors convertie en un signal électrique. Le type précis de polarisation interne serait nécessaire pour affirmer que la capsule est à électret.

### Q11

*Repère du sujet 1.11*

> [!INDICATION]
> Distinguer les projections d’eau de la condensation liée à un changement de température.

#### Solution

Il faut **protéger le microphone de la pluie et de la condensation**, l’acclimater avant de le mettre en service et le ranger au sec, par exemple dans une boîte avec dessiccateur. Pour la prise, on emploie une protection extérieure compatible avec le microphone et on garde les connecteurs secs.

Un passage rapide d’un local climatisé à de l’air chaud et humide favorise la condensation sur un matériel froid. Le laisser se mettre à température dans son emballage fermé réduit ce risque.

### Q12

*Repère du sujet 1.12*

> [!INDICATION]
> Identifier le rôle des sorties frontales et arrière et regarder si le schéma comporte une voie autonome pour les graves.

#### Solution

Les trois canaux frontaux et les deux canaux d’ambiance sont destinés à **l’écoute multicanale 5.0**. Ils peuvent former les cinq canaux principaux d’un mixage 5.1 une fois le LFE ajouté séparément.

### Q13

*Repère du sujet 1.13*

> [!INDICATION]
> Dessiner les deux diagrammes polaires du couple MS et repérer le signe du signal latéral de chaque côté. Additionner ensuite les deux sorties.

#### Solution

Un couple MS (*Mid-Side*) associe deux capsules coïncidentes. La capsule médiane M, ici cardioïde, vise l’avant. La capsule latérale S est bidirectionnelle, axe à 90° de M. Pour une polarité positive à gauche, on obtient les deux relations suivantes.

$$
L=M+kS
$$

$$
R=M-kS
$$

La sommation mono redonne $2M$ et le coefficient $k$ permet d’ajuster la largeur stéréo au mixage. La coïncidence donne une image précise construite surtout par différences de niveau. **Avantages** : compatibilité mono, localisation précise et largeur réglable au mixage. **Inconvénients** : peu d’indices temporels de largeur et d’ambiance, donc peu d’effet de salle, et rendu des graves limité.

Une source dans l’axe médian alimente principalement M. Une source déportée contribue à S avec un signe qui dépend de son côté. Le décodage renforce alors un canal et réduit l’autre. Pour contrôler la compatibilité mono, les deux contributions latérales doivent être sommées avec des gains égaux.

### Q14

*Repère du sujet 1.14*

> [!INDICATION]
> Appliquer le décodage MS une fois au cardioïde avant et une fois au cardioïde arrière. Relever sur le synoptique où le signal latéral est inversé.

> [!INDICATION]
> Comparer la place occupée par S dans chacune des deux paires et isoler la voie centrale.

#### Solution

On note $M'$ le cardioïde orienté vers l’arrière. Avec $S$ positif à gauche du dispositif et à normalisation près, le schéma de l’annexe 2 donne

$$
L=M+S
$$

$$
R=M-S
$$

$$
C=M
$$

$$
L_{\mathrm S}=M'+S
$$

$$
R_{\mathrm S}=M'-S
$$

Les notions de gauche et de droite sont celles du dispositif. Le canal central reprend le signal avant seul. Le signe de S suit le lobe gauche ou droit indiqué par la matrice.

### Q15

*Repère du sujet 1.15*

> [!INDICATION]
> Comparer le nombre de signaux avant et après le matriçage. Faire la somme et la différence d’une paire décodée.

#### Solution

**Avantage** : le matriçage livre **cinq canaux directement prêts à enregistrer et à diffuser**. **Inconvénients** : il occupe cinq pistes au lieu des trois signaux de capsules, et la part latérale ne s’ajuste plus directement au mixage. Pour retrouver la liberté d’ajuster séparément la part latérale au mixage, on dématrice les sorties, en tenant compte des gains. Avec les gains de Q14, on peut récupérer $M$ par le centre, puis

$$
S=\frac{L-R}{2}
$$

$$
M'=\frac{L_{\mathrm S}+R_{\mathrm S}}{2}
$$

Conserver les trois signaux de capsules donne directement accès à la contribution latérale. Avec les sorties déjà décodées, la différence gauche-droite isole cette contribution tant que les gains de la matrice sont connus.

### Q16

*Repère du sujet 1.16*

> [!INDICATION]
> Donner le sens du sigle et identifier ce qu’il représente dans le programme 5.1.

#### Solution

**LFE** signifie *Low-Frequency Effects*. C’est le canal d’effets de basses fréquences du mixage, le « .1 » du 5.1. Dans le sujet, le contenu destiné à cette voie est limité à 85 Hz.

Le caisson peut reproduire le LFE et, selon la gestion des graves de l’installation, une partie des basses provenant des canaux principaux. Le sigle désigne le canal du programme.

### Q17

*Repère du sujet 1.17*

> [!INDICATION]
> Comparer la limite basse de la bande du microphone à la limite haute du LFE imposée.

#### Solution

L’annexe 1 annonce une réponse du WMS-5 à partir de **50 Hz**. **Oui, la bande commune de 50 à 85 Hz peut alimenter le LFE**. La fiche ne garantit pas de captation exploitable en dessous de 50 Hz.

### Q18

*Repère du sujet 1.18*

> [!INDICATION]
> Choisir d’abord les composantes à mélanger. Quel filtre conserve la partie située sous la fréquence de coupure ?

#### Solution

On somme, avec des gains adaptés et une marge de niveau, les canaux retenus pour les effets de grave. On fait ensuite passer ce mélange dans un **filtre passe-bas à 85 Hz** et on l’affecte à la voie LFE.

Le filtrage limite la bande supérieure. Vérifier le résultat à l’écoute permet d’ajuster la contribution des voies qui partagent un même contenu dans le grave et le niveau envoyé au canal d’effets.

### Q19

*Repère du sujet 1.19*

> [!INDICATION]
> Chercher où placer le centre et à quel côté associer chaque voie d’ambiance. Choisir des gains qui préservent une marge avant saturation.

#### Solution

Un repli stéréo possible conserve la gauche et la droite frontales, répartit la voie centrale à parts égales et réinjecte chaque ambiance dans le côté correspondant. Par exemple, avec $a=b=1/\sqrt2$ et en laissant de côté le LFE, on obtient les deux sorties suivantes.

$$
L_{\mathrm{st}}=L+aC+bL_{\mathrm S}
$$

$$
R_{\mathrm{st}}=R+aC+bR_{\mathrm S}
$$

On ajuste le gain général selon la marge disponible.

Le coefficient $1/\sqrt2$ correspond à environ −3 dB. Les deux contributions identiques du centre donnent un centre fantôme à l’écoute stéréophonique. Les valeurs proposées sont des choix de mixage et doivent rester les mêmes à gauche et à droite pour le centre.

### Q20

*Repère du sujet 1.20*

> [!INDICATION]
> Rechercher la cause temporelle du filtrage en peigne, puis distinguer cet effet d’un changement des contributions au mélange.

#### Solution

**Non, par phasage** : sous l’hypothèse de capsules coïncidentes, la sommation n’introduit **aucun filtrage en peigne dû à un délai inter-capsules**. Les contributions directes captées au même point arrivent simultanément. Selon le mixage, la modification des poids des voies et de leur équilibre spectral peut toutefois changer le timbre perçu.

Avec deux capsules espacées, la différence de trajet pour une même source fournit un retard et peut créer des annulations à certaines fréquences. Dans le double MS idéal, ce mécanisme disparaît. Des voies d’ambiance différentes, des filtres ou des écarts réels de phase restent susceptibles de modifier le résultat.

## 2. Plateau : captation microphonique

On examine d’abord le comportement de la capsule, puis la liaison radio. La courbe de réponse compare les fréquences à angle fixé. Le diagramme polaire compare les angles à fréquence fixée.

### Q21

*Repère du sujet 2.1*

> [!INDICATION]
> Suivre, à fréquence fixée, le niveau tout autour du diagramme au lieu de lire seulement l’axe frontal.

#### Solution

Les diagrammes polaires de l’annexe 5 sont proches du cercle, avec quelques écarts dans l’aigu. La sensibilité dépend peu de l’angle d’arrivée. Le COS11 est **omnidirectionnel**.

Une réponse fréquence par fréquence sur un même axe décrit la coloration sur cet axe. La directivité se lit en comparant les angles à une même fréquence.

### Q22

*Repère du sujet 2.2*

> [!INDICATION]
> Comparer les polaires aux différentes fréquences. À quoi peut-on s’attendre lorsque les dimensions du capteur restent faibles devant la longueur d’onde ?

#### Solution

L’absence de resserrement marqué du diagramme dans l’aigu traduit des **dimensions de capsule faibles devant les longueurs d’onde** sur l’essentiel de la plage. Ce microphone miniature se fixe près du col. C’est un **micro-cravate**.

### Q23

*Repère du sujet 2.3*

> [!INDICATION]
> Repérer le maximum de la réponse et l’associer à des sons de parole riches en hautes fréquences.

#### Solution

La courbe d’amplitude présente son maximum **aux environs de 6 kHz**, dans une bosse assez large de l’aigu. Cette zone porte notamment les **consonnes sifflantes**, par exemple [s] et [z].

Le sommet est lu sur une courbe. Une valeur approximative ou une bande voisine rend mieux compte du document qu’un maximum donné au hertz près.

### Q24

*Repère du sujet 2.4*

> [!INDICATION]
> Estimer la longueur d’onde d’une sifflante, puis examiner ce qui peut modifier la parole quand le tissu est très proche du microphone.

#### Solution

Pour 6 kHz et une célérité de 340 m/s,

$$
\lambda=\frac{c}{f}
$$

$$
\boxed{\lambda\simeq5{,}7\,\mathrm{cm}}
$$

Un vêtement léger et peu absorbant est mince devant cette longueur d’onde. **On attend une faible altération de l’intelligibilité**, à condition que le tissu laisse suffisamment passer les aigus et ne frotte pas contre le microphone.

La comparaison des échelles motive le modèle simple. La matière et le tissage comptent aussi. Les frottements peuvent masquer les consonnes même si l’atténuation acoustique du tissu est légère.

### Q25

*Repère du sujet 2.5*

> [!INDICATION]
> Relier la proximité à la parole directe et la directivité aux mouvements de la présentatrice.

#### Solution

**Le COS11 convient à la prise de parole** sur un plateau d’acoustique maîtrisée. Placé près de la bouche, il favorise le son direct. Son caractère omnidirectionnel limite les variations de niveau et de timbre avec l’orientation, et sa réponse dans l’aigu préserve les consonnes. La proximité aide aussi à limiter la part des bruits de plateau captés.

Un omnidirectionnel reste sensible aux sons venant de toutes les directions. Le placement près de la source et la maîtrise de l’acoustique améliorent le rapport entre la voix et l’ambiance.

### Q26

*Repère du sujet 2.6*

> [!INDICATION]
> Compter les canaux de 21 à 69 en incluant les deux extrémités.

#### Solution

La bande s’étend sur $862-470$, soit 392 MHz, répartis entre $69-21+1$, soit 49 canaux. La largeur d’un canal est

$$
B=\frac{392\,\mathrm{MHz}}{49}
$$

$$
\boxed{B=8\,\mathrm{MHz}}
$$

### Q27

*Repère du sujet 2.7*

> [!INDICATION]
> Relever la fréquence du préréglage dans la grille de l’émetteur, puis la situer sur le relevé d’occupation du site.

#### Solution

Le canal 1 de la banque 6 est à **608,000 MHz**. Cette fréquence se trouve dans le canal TV 38, qui s’étend de 606 à 614 MHz. Le relevé d’occupation de Strasbourg de l’annexe 6 montre ce canal libre. **Le choix est possible dans la situation de l’épreuve.**

La banque de l’émetteur rassemble des préréglages et sa numérotation est propre à l’appareil. Le numéro du canal TV se déduit ici de la fréquence et des bornes de la grille UHF.

## 3. Plateau : traitement et départs audios

**Rappel de cours.** Un débit PCM se calcule en multipliant le nombre de canaux, le nombre de bits utiles par échantillon et la fréquence d’échantillonnage. Dans le synoptique, un emplacement de transport est une paire AES3. Le contenu peut coder plusieurs voies de programme.

### Q28

*Repère du sujet 3.1*

> [!INDICATION]
> Repérer le point où le signal vidéo rejoint les huit liaisons audio sur le synoptique.

#### Solution

Le multiplexeur insère les données audio des huit flux AES3 dans les espaces de données auxiliaires de la liaison HD-SDI. **La sortie transporte la vidéo et le son dans le même flux SDI**. Le son ainsi transporté est dit embarqué (*embedded*).

Un démultiplexeur en réception peut extraire l’audio des espaces qui lui sont réservés. Ce placement dans la trame conserve les échantillons vidéo utiles.

### Q29

*Repère du sujet 3.2*

> [!INDICATION]
> Pour chaque période d’échantillonnage, compter d’abord les bits des deux sous-trames complètes, puis seulement leurs bits audio.

#### Solution

Une trame AES3 comporte deux sous-trames de 32 bits et 24 bits audio utiles par sous-trame. Pour une fréquence d’échantillonnage de 48 kHz, les débits de trame et de données audio sont respectivement

$$
D_{\mathrm{brut}}=2\times32f_e
$$

$$
\boxed{D_{\mathrm{brut}}=3{,}072\,\mathrm{Mbit/s}}
$$

$$
D_{\mathrm{net}}=2\times24f_e
$$

$$
\boxed{D_{\mathrm{net}}=2{,}304\,\mathrm{Mbit/s}}
$$

Chaque sous-trame transporte un échantillon pour une voie. Les bits restants servent notamment à la synchronisation et à la signalisation. Le débit brut calculé ici est celui des bits de trame AES3.

### Q30

*Repère du sujet 3.3*

> [!INDICATION]
> Sur la sortie Dolby E FR du mélangeur, lire chaque paire séparément et compter ses deux composantes.

#### Solution

Le bloc MIXER MAIN décode le flux Dolby E français en quatre paires AES : gauche/droite, centre/LFE, ambiances gauche/droite et une paire AD. On lit donc **huit canaux pour ce flux**, dont six pour le 5.1 et deux pour l’audiodescription.

Une paire peut transporter soit deux voies PCM, soit des données Dolby E à décoder. Le nombre de voies de programme se lit après décodage.

### Q31

*Repère du sujet 3.4*

> [!INDICATION]
> Comparer le nombre de voies du programme décodé à la capacité LPCM du support qui transporte le flux codé.

#### Solution

À durée et paramètres PCM comparables, le flux Dolby E de huit voies occupe le support équivalent à deux voies PCM. Le rapport de réduction du débit est

$$
r=\frac{8}{2}
$$

On obtient **un rapport de 4 pour 1**.

Ce calcul porte sur la capacité de transport. Le synoptique ne donne pas le détail des bits affectés à chaque voie codée et aux métadonnées.

### Q32

*Repère du sujet 3.5*

> [!INDICATION]
> Trouver combien de mots de 10 bits correspondent à un groupe d’échantillonnage complet de la notation 22:11:11.

> [!INDICATION]
> Isoler la cadence d’échantillonnage de la luminance. Tenir compte des dimensions totales, intervalles de suppression inclus.

#### Solution

Un groupe contient 22 échantillons de luminance et 11 échantillons pour chacune des deux composantes de différence de couleur. En 1080/50i, les dimensions temporelles complètes sont de 2 640 périodes par ligne et 1 125 lignes par image, avec 25 images complètes par seconde. La luminance est donc échantillonnée à 74,25 MHz. Dans la notation 22:11:11, l’unité vaut le vingt-deuxième de cette cadence, soit 3,375 MHz. Avec des mots de 10 bits,

$$
D_{\mathrm{HD\text{-}SDI}}=(22+11+11)\times10\times3{,}375\times10^6\,\mathrm{bit/s}
$$

$$
\boxed{D_{\mathrm{HD\text{-}SDI}}=1{,}485\,\mathrm{Gbit/s}}
$$

On peut vérifier le résultat par la charge moyenne de deux mots de 10 bits par période de luminance. Cette charge comprend un mot de luminance et, en moyenne, un demi-mot pour chacune des deux composantes de chrominance.

### Q33

*Repère du sujet 3.6*

> [!INDICATION]
> Compter les pixels actifs d’une image complète, puis convertir la cadence de trames entrelacées en cadence d’images complètes.

#### Solution

Le format 1080/50i délivre 50 trames entrelacées par seconde, soit 25 images complètes par seconde. Sur la zone active, il y a un échantillon de luminance par pixel et un demi-échantillon par pixel pour chacune des deux chrominances.

$$
D_{\text{vidéo}}=1920\times1080\times25\times\left(1+\tfrac12+\tfrac12\right)\times10\,\mathrm{bit/s}
$$

$$
\boxed{D_{\text{vidéo}}=1{,}0368\,\mathrm{Gbit/s}}
$$

L’écart avec le débit de liaison est de **448,2 Mbit/s**. Il correspond aux intervalles hors image active, qui accueillent notamment la synchronisation et des données auxiliaires telles que l’audio.

Le rapport des débits peut être estimé par le rapport des dimensions actives aux dimensions totales. Cela permet de contrôler le calcul sans reprendre le comptage des mots de 10 bits.

### Q34

*Repère du sujet 3.7*

> [!INDICATION]
> Compter les emplacements AES sur l’entrée HD-SDI et reprendre le débit net d’une paire.

#### Solution

Le synoptique comporte **huit emplacements AES3**, dont l’un est marqué « Spare ». Le débit net total correspondant à ces huit emplacements est

$$
D_{\mathrm{audio,net}}=8D_{\mathrm{net,AES3}}
$$

$$
\boxed{D_{\mathrm{audio,net}}=18{,}432\,\mathrm{Mbit/s}}
$$

La valeur inclut l’emplacement de réserve dans la capacité. Chaque emplacement représente deux sous-trames transportées, quel que soit le nombre de voies que leur contenu codé restitue.

### Q35

*Repère du sujet 3.8*

> [!INDICATION]
> Faire l’inventaire des lignes PCM, Dolby E et de la réserve à gauche du mélangeur. Pour chaque ligne, distinguer les voies visibles des voies possibles.

> [!INDICATION]
> Vérifier séparément ce que l’annexe atteste pour les trois programmes codés et ce qu’indique seulement l’étiquette de réserve.

#### Solution

L’entrée du MIXER MAIN montre quatre paires PCM, trois flux Dolby E (FR, VO et GE) et un emplacement de réserve. En comptant deux voies par paire PCM, huit par flux Dolby E au maximum et deux pour la réserve utilisée en PCM, le calcul donne 34 voies.

$$
N_{\text{capacité}}=4\times2+3\times8+2
$$

**Les 34 canaux constituent une capacité selon cette convention.** Les voies de programme documentées sont huit en PCM, huit dans le Dolby E FR et six dans le Dolby E VO. Le synoptique donne donc **22 voies identifiables, auxquelles s’ajoutent les voies du Dolby E GE dont le détail manque**. La réserve seule n’atteste aucun canal de programme.

Un comptage de 32 correspond aux sept flux actifs supposés tous remplis selon leur capacité maximale. Le passage de 32 à 34 revient à allouer la paire de réserve. Il faut indiquer ces hypothèses pour répondre au mot « réel » de l’énoncé.

### Q36

*Repère du sujet 3.9*

> [!INDICATION]
> Calculer ce que les mêmes emplacements peuvent transporter si chacun reste en LPCM.

#### Solution

En PCM linéaire, les huit flux AES3 offrent au plus **16 voies**, à raison de deux par flux. Ce nombre est inférieur aux 22 voies déjà identifiables dans le synoptique. **L’entrée ne suffit donc pas à elle seule pour transmettre toutes les voies en LPCM.** Le Dolby E permet de les transporter sous forme codée dans le nombre de paires disponible.

La borne de 16 utilise même la réserve. L’impossibilité découle donc des seules voies documentées, indépendamment du contenu du flux allemand.

### Q37

*Repère du sujet 3.10*

> [!INDICATION]
> Dans les annexes 8 et 9, suivre successivement le niveau, la dynamique et l’aiguillage des voies.

#### Solution

L’AERO AIR réalise notamment la **réduction de bruit multibande**, l’égalisation paramétrique, le contrôle automatique de gain global et par bande et la **limitation de crête par anticipation**. Il peut aussi produire un 5.1 à partir d’une stéréo, fournir une réduction stéréo de contrôle en Lt/Rt ou Lo/Ro et traiter une source locale pour l’ajouter en voix hors champ ou la substituer au programme.

L’égalisation corrige l’équilibre spectral, le contrôle de gain stabilise le niveau et le limiteur traite les pointes. Le synoptique de diffusion place ensuite l’encodage Dolby E et le marquage Médiamétrie dans leurs propres blocs.

### Q38

*Repère du sujet 3.11*

> [!INDICATION]
> Lire séparément la figure des crêtes et celle de la sonie sur 3 s. Appliquer l’excursion indiquée à la valeur de référence.

#### Solution

La figure 2C de l’annexe 12 fixe un maximum de **−3 dBTP** pour les crêtes vraies. La figure 2B définit la sonie à court terme (*short term*) sur 3 s. Pour le dialogue d’un programme long, comme le JT, l’excursion est de ±7 LU autour de −23 LUFS, soit **de −30 à −16 LUFS**. Pour un programme court, l’excursion est limitée à +3 LU, soit **−20 LUFS au maximum**.

Les dBTP caractérisent les maxima instantanés du signal reconstruit. Les LUFS caractérisent la sonie sur une durée de mesure. La tolérance de sonie intégrée figure sur un autre graphique de l’annexe.

## 4. Sonorisation et sécurité électrique

**Rappel de cours.** Pour une charge résistive, la puissance est le carré de la tension efficace divisé par la résistance. Le calcul porte sur une voie et la charge qui lui est connectée.

### Q39

*Repère du sujet 4.1*

> [!INDICATION]
> Comparer les amplificateurs à l’impédance nominale d’une PS8, avec une enceinte sur chaque canal.

#### Solution

Les quatre enceintes PS8 ont une impédance nominale de 8 Ω chacune, avec une puissance d’amplification conseillée de 200 à 500 W. Sous 8 Ω en mode non ponté, le NXAMP 4×1 offre quatre voies de 600 W et le 4×4 quatre voies de 1 900 W. **Le 4×1 suffit**. On utilise le réglage de protection des PS8 et une limitation adaptée à leur puissance.

Les quatre enceintes occupent quatre sorties distinctes. La charge par sortie reste de 8 Ω. Le réglage de protection compte aussi avec le 4×1 puisque sa puissance maximale excède la plage recommandée de la PS8.

### Q40

*Repère du sujet 4.2*

> [!INDICATION]
> Mettre en relation la puissance d’une seule voie et la tension efficace à ses bornes sous la charge donnée.

#### Solution

Dans cette configuration du 4×4, une voie débite 4 000 W sur 2 Ω. Pour une charge résistive,

$$
U_{\mathrm{eff}}=\sqrt{PR}
$$

$$
U_{\mathrm{eff}}=\sqrt{4\,000\times2}\,\mathrm V
$$

$$
\boxed{U_{\mathrm{eff}}\simeq89{,}4\,\mathrm V}
$$

La notation 4 × 4 000 W donne le nombre de voies et la puissance de chacune. La tension demandée s’applique aux deux bornes d’une seule sortie.

### Q41

*Repère du sujet 4.3*

> [!INDICATION]
> Comparer la tension efficace calculée au seuil de contact adopté par l’énoncé.

#### Solution

**Le contact direct présente un danger** dans le cas étudié. La sortie peut atteindre 89,4 V efficaces, au-dessus du seuil de 50 V alternatifs en milieu sec retenu dans l’énoncé.

### Q42

*Repère du sujet 4.4*

> [!INDICATION]
> Choisir une fiche de haut-parleur dont les contacts restent en retrait et dont l’accouplement se verrouille.

#### Solution

On utilise des **connecteurs haut-parleur speakON à contacts protégés et verrouillage**. L’enceinte PS8 présente des embases NL4MP à quatre pôles dans l’annexe 10.

Les parties conductrices se trouvent en retrait dans le corps isolant du connecteur. Le verrouillage stabilise l’accouplement en service.

## Deuxième partie — Physique

Les calculs de colorimétrie et les constructions de réflexion servent à vérifier le rendu du plateau. La commande DMX fixe les paliers d’éclairage. Le dernier dossier déplace l’étude vers la salle d’écoute et sa réverbération.

## 1. Étude des écrans de diffusion et de l’éclairage du plateau

## 1.1. Étude du réglage colorimétrique

**Rappel de cours.** La synthèse additive combine les contributions des trois primaires. La luminance totale et la chromaticité du mélange se calculent à partir des mêmes commandes, avec des expressions différentes.

### Q43

*Repère du sujet 1.1.1*

> [!INDICATION]
> Identifier le type d’illuminant indiqué par la lettre D, puis interpréter le nombre.

#### Solution

**D65** est un illuminant normalisé représentatif de la lumière du jour. Sa **température de couleur proximale est d’environ 6 504 K**, usuellement arrondie à 6 500 K. Cette température se rapporte au corps noir de chromaticité voisine.

La température de couleur caractérise l’aspect chromatique d’un blanc. Ici elle permet de comparer l’écran réglé sur D65 et l’éclairage à 3 200 K.

### Q44

*Repère du sujet 1.1.2*

> [!INDICATION]
> Examiner à quelles conditions la somme pondérée peut atteindre son maximum quand chacune des trois commandes est bornée.

#### Solution

Le signal de luminance est

$$
E_Y=0{,}2126E_R+0{,}7152E_G+0{,}0722E_B
$$

Les coefficients sont positifs et leur somme vaut 1. Comme chaque commande est au plus égale à 1, la luminance normalisée ne peut atteindre 1 que si les trois commandes valent 1. Ainsi,

$$
\boxed{(E_{R1},E_{G1},E_{B1})=(1,1,1)}
$$

Toute baisse sur un canal fait perdre une part de luminance que les deux autres ne peuvent compenser puisqu’ils sont déjà à leur maximum. Sur une échelle de pleine commande à 0,7 V, cela revient à appliquer 0,7 V à chaque canal.

### Q45

*Repère du sujet 1.1.3*

> [!INDICATION]
> Introduire les trois commandes obtenues dans les expressions de x et y. Calculer d’abord le dénominateur commun.

#### Solution

Pour les trois commandes égales à 1,

$$
D=0{,}6442+1{,}192+1{,}2033
$$

Le dénominateur vaut 3,0395, tandis que les numérateurs de $x$ et $y$ valent respectivement 0,9504 et 1.

$$
x=\frac{0{,}9504}{3{,}0395}
$$

$$
y=\frac{1}{3{,}0395}
$$

On retrouve **$x\simeq0{,}3127$ et $y\simeq0{,}3290$**, à la précision des coefficients.

Les coordonnées $x$ et $y$ décrivent la chromaticité. Multiplier simultanément les trois commandes par le même facteur positif multiplie les numérateurs et le dénominateur dans la même proportion. La luminance change, la chromaticité reste identique.

### Q46

*Repère du sujet 1.1.4*

> [!INDICATION]
> Reporter les couples dans le repère du DR1, puis comparer les directions qui partent du point E vers les deux blancs.

#### Solution

Sur le DR1, placer $x$ en abscisse et $y$ en ordonnée.

| Point | $x$ | $y$ |
|---|---:|---:|
| R | 0,640 | 0,330 |
| G | 0,300 | 0,600 |
| B | 0,150 | 0,060 |
| D65 | 0,3127 | 0,3290 |
| M | 0,425 | 0,400 |
| E | 1/3 | 1/3 |

Depuis E, D65 est légèrement à gauche et en dessous, vers le **bleu-cyan**. M est nettement à droite et au-dessus, vers le **jaune-orangé**. Le blanc M à 3 200 K paraît plus chaud.

Relier R, G et B permet de visualiser le triangle des couleurs accessibles avec ces primaires. Les directions de E vers les blancs suffisent à comparer leurs dominantes. Une distance dans le diagramme xy ne mesure pas directement l’intensité perceptive de la dominante.

## 1.2. Emplacement des projecteurs d’éclairage

**Rappel de cours.** Un miroir plan donne une image virtuelle symétrique de l’objet. Dans une coupe verticale, cette construction permet de déterminer le point de réflexion sur l’écran.

### Q47

*Repère du sujet 1.2.1*

> [!INDICATION]
> Remplacer la caméra par son symétrique derrière le miroir. Tracer depuis ce point les droites qui passent par les bords de l’écran.

> [!INDICATION]
> Le rayon limite supérieur passe par le bord haut. Évaluer sa hauteur à l’aplomb du projecteur par triangles semblables.

#### Solution

Sur le DR2, les bords du miroir sont à 0,40 m et 2,50 m de haut. On place $C'$ à 1,60 m de haut, 7 m derrière l’écran, symétrique de C. On trace les droites de $C'$ vers les deux bords et on les prolonge du côté du plateau. Ces prolongements sont les deux rayons incidents extrêmes. Depuis les bords, les rayons réfléchis rejoignent C. On hachure entre les prolongements du côté du plateau, au-dessus du sol.

À l’aplomb de P, situé à $3{,}50+1{,}80$, soit 5,30 m de l’écran, la limite haute du secteur a pour hauteur

$$
z_{\mathrm{haut}}=2{,}50+\frac{2{,}50-1{,}60}{7}\times5{,}30
$$

$$
z_{\mathrm{haut}}\simeq3{,}18\,\mathrm m
$$

Le projecteur, à 4 m, est **au-dessus du champ réfléchi**.

La symétrie de C construit automatiquement le bon angle de réflexion. Si le rayon incident relie un point du plateau à un bord de l’écran, son prolongement vers $C'$ forme avec la normale le même angle que le rayon réfléchi vers C.

### Q48

*Repère du sujet 1.2.2*

> [!INDICATION]
> Construire cette fois l’image virtuelle du projecteur. Vérifier si la droite qui relie cette image à C rencontre la surface réfléchissante.

#### Solution

L’image virtuelle $P'$ du projecteur est à 4 m de haut, 5,30 m derrière l’écran. Sur le DR2, on trace $CP'$ et le prolongement vertical du miroir. Leur intersection, située à une distance horizontale de 7 m de C, a pour hauteur

$$
z=1{,}60+(4-1{,}60)\frac{7}{7+5{,}30}
$$

$$
\boxed{z\simeq2{,}97\,\mathrm m}
$$

Le point de réflexion requis se situe environ 47 cm au-dessus du bord supérieur. **Le reflet de P ne peut donc pas atteindre C par l’écran.**

Le prolongement vertical indique où le reflet se formerait pour un miroir plus haut. Sur le DR2, il faut contrôler que l’intersection appartient au segment qui représente le miroir réel.

## 2. Étude de la télécommande des projecteurs du plateau TV

## 2.1. Étude du protocole DMX-512A

**Rappel de cours.** La résolution du code donne les niveaux disponibles. La durée du bit fixe le débit et la durée du paquet fixe la cadence de rafraîchissement.

### Q49

*Repère du sujet 2.1.1*

> [!INDICATION]
> Compter les combinaisons en tenant compte des deux états de chaque bit.

#### Solution

Le nombre de codes différents sur $n$ bits est $2^n$. Le mode 1 offre **256 codes sur 8 bits**, de 0 à 255 inclus.

### Q50

*Repère du sujet 2.1.2*

> [!INDICATION]
> Décomposer le mot binaire en poids de bits, puis utiliser les deux bornes de l’échelle d’éclairement.

#### Solution

Dans le mot binaire 1000 0000, seul le bit de poids $2^7$ est à 1. La valeur décimale est **128**. En supposant une commande linéaire entre les codes extrêmes 0 et 255 pour 0 et 1 000 lx,

$$
E(k)=E_{\max}\frac{k}{255}
$$

$$
\boxed{E(128)\simeq502\,\mathrm{lx}}
$$

Le code se situe à un demi-pas au-dessus du milieu de la plage. Traiter 128 comme la moitié de 256 donnerait 500 lx, à 2 lx près.

### Q51

*Repère du sujet 2.1.3*

> [!INDICATION]
> Rapporter le code à la pleine échelle et comparer la valeur obtenue à la consigne.

#### Solution

Le pourcentage de pleine échelle est

$$
p=\frac{128}{255}\times100\,\%
$$

On obtient **environ 50,2 %**, soit **environ 500 lx**, avec un écart de 2 lx dans le modèle linéaire. La valeur exacte de 500 lx se situerait entre les codes 127 et 128.

### Q52

*Repère du sujet 2.1.4*

> [!INDICATION]
> Réunir les deux octets du mode 2 dans un seul mot et reprendre la règle de comptage.

#### Solution

Deux octets donnent 16 bits. Le mode 2 offre **65 536 codes**, de 0 à 65 535 inclus.

L’octet haut porte les bits de poids fort et l’octet bas les bits de poids faible. Le calcul compte toutes leurs combinaisons possibles.

### Q53

*Repère du sujet 2.1.5*

> [!INDICATION]
> Compter les intervalles qui séparent deux codes extrêmes, puis diviser la plage d’éclairement par ce nombre.

> [!INDICATION]
> Distinguer le nombre de valeurs possibles du nombre d’intervalles lorsque les deux extrémités sont incluses.

#### Solution

Pour la commande linéaire, le changement du bit de poids faible fait varier le code d’une unité. Les $2^n$ codes délimitent $2^n-1$ intervalles. Le quantum d’éclairement vaut

$$
q_n=\frac{E_{\max}-E_{\min}}{2^n-1}
$$

$$
\boxed{q_1\simeq3{,}92\,\mathrm{lx}}
$$

$$
\boxed{q_2\simeq0{,}0153\,\mathrm{lx}}
$$

La convention $1000/2^n$ divise la plage en $2^n$ cases de quantification. Ici on calcule l’écart entre codes avec un modèle qui atteint exactement les deux bornes. Les deux conventions donnent 3,9 lx et 0,015 lx à l’arrondi près.

### Q54

*Repère du sujet 2.1.6*

> [!INDICATION]
> Convertir le seuil relatif en lux au voisinage de la consigne et le comparer aux quanta.

#### Solution

Autour de 500 lx, le seuil de perception indiqué vaut

$$
\Delta E_{\mathrm{seuil}}=0{,}05\times500\,\mathrm{lx}
$$

Il vaut **25 lx**. Les pas de 3,92 lx et de 0,0153 lx sont tous deux en dessous. **Le mode 8 bits suffit pour ce réglage autour de 500 lx.**

Une meilleure résolution numérique donne un réglage plus fin. Son intérêt perceptif dépend de la comparaison entre la variation d’un pas et le seuil au niveau où l’on observe la lumière.

### Q55

*Repère du sujet 2.1.7*

> [!INDICATION]
> Convertir la durée d’un bit en secondes et prendre son inverse.

#### Solution

La durée d’un bit en NRZ est $T_b=4\,\mu\mathrm s$. Le débit est

$$
D_b=\frac{1}{T_b}
$$

$$
\boxed{D_b=250\,\mathrm{kbit/s}}
$$

Le calcul donne 250 000 bit/s. Le préfixe kilo représente un facteur 1 000 lors de la conversion en kbit/s.

### Q56

*Repère du sujet 2.1.8*

> [!INDICATION]
> Compter les bits de données et tous les bits qui les encadrent.

#### Solution

Un caractère de canal comprend un bit de départ, huit bits de données et deux bits d’arrêt.

$$
T_{\mathrm{trame}}=(1+8+2)T_b
$$

$$
\boxed{T_{\mathrm{trame}}=44\,\mu\mathrm s}
$$

La durée se calcule sur les 11 bits effectivement transmis. La valeur de dimmer se code sur les huit bits de données.

### Q57

*Repère du sujet 2.1.9*

> [!INDICATION]
> Établir l’inventaire de l’en-tête seul avant d’ajouter les 512 caractères de canal.

> [!INDICATION]
> Repérer le code de départ. Il occupe un caractère complet avant le premier circuit de commande.

#### Solution

Le paquet commence par un *break* de 22 bits, une fin de *break* de 2 bits et la trame 0 de 11 bits. Il contient ensuite les 512 trames de 11 bits des circuits.

$$
T_{\mathrm{paquet}}=(22+2)T_b+(1+512)T_{\mathrm{trame}}
$$

Avec l’en-tête de 140 µs et les 512 trames de données de 22 528 µs au total,

$$
\boxed{T_{\mathrm{paquet}}=22{,}668\,\mathrm{ms}}
$$

Le code de départ constitue le contenu de la trame 0, avec sa propre structure de 11 bits. Les durées calculées supposent qu’aucune pause supplémentaire n’est ajoutée.

### Q58

*Repère du sujet 2.1.10*

> [!INDICATION]
> Repérer à quelle fréquence un même circuit retrouve son emplacement dans un paquet.

#### Solution

Chaque circuit reçoit une valeur par paquet. La fréquence de rafraîchissement vaut

$$
f_r=\frac{1}{T_{\mathrm{paquet}}}
$$

$$
\boxed{f_r\simeq44{,}1\,\mathrm{Hz}}
$$

### Q59

*Repère du sujet 2.1.11*

> [!INDICATION]
> Convertir la fréquence imposée en un nombre de rafraîchissements pendant la durée de la rampe.

#### Solution

Pour la suite, l’énoncé fixe $f_r$ à 44 Hz. Pendant une seconde, avec le code 0 comme état de départ, il y a **44 paliers nouveaux**, chacun de durée voisine de 22,7 ms.

La fréquence détermine les instants de mise à jour. La profondeur de codage détermine la finesse des niveaux que l’on peut transmettre à chacun de ces instants.

### Q60

*Repère du sujet 2.1.12*

> [!INDICATION]
> Répartir l’excursion numérique sur la durée complète. Arrondir les valeurs idéales, une par une, au rang demandé.

#### Solution

En mode 8 bits, le code idéal au rang $j$ est $255j/44$. On l’arrondit à l’entier le plus proche.

| Rang | Code idéal | Code transmis |
|---:|---:|---:|
| 1 | 5,795 | **6** |
| 2 | 11,591 | **12** |
| 3 | 17,386 | **17** |

Le rang 44 donne le code 255. Si la rampe est réalisée en 16 bits, le même calcul avec le maximum 65 535 donne les codes **1 489, 2 979 et 4 468**.

En ajoutant systématiquement le premier incrément entier, on accumulerait un écart et la rampe atteindrait trop tôt la pleine échelle. Arrondir la valeur cible à chaque rang conserve des positions proches de la droite idéale.

### Q61

*Repère du sujet 2.1.13*

> [!INDICATION]
> Exprimer un pas idéal en fraction de l’excursion complète, puis le convertir en pourcentage.

#### Solution

Une rampe linéaire partage le plein éclairement en 44 marches idéales.

$$
p_{\mathrm{pas}}=\frac{100\,\%}{44}
$$

Chaque marche représente **2,27 % de la pleine échelle**, soit environ 2 %. Les marches réelles de 5 ou 6 codes en 8 bits représentent environ 1,96 % ou 2,35 % de cette pleine échelle.

### Q62

*Repère du sujet 2.1.14*

> [!INDICATION]
> Comparer les écarts et le seuil sur une même base. Vérifier le cas particulier au voisinage de l’éclairement de travail.

> [!INDICATION]
> Examiner si la référence du pourcentage reste constante ou change à chaque palier.

#### Solution

Avec la comparaison à pleine échelle retenue dans l’exercice, le pas d’environ 2,27 % est inférieur à 5 %. **La montée paraît continue selon ce critère.** Autour de 500 lx, le plus grand pas réel de six codes vaut environ 23,5 lx et reste inférieur au seuil de 25 lx. Si le seuil est défini par rapport au palier précédent, le rapport varie pendant la rampe et ce raisonnement ne garantit pas une montée imperceptible près du noir.

Pour la rampe idéale, la variation de $j$ à $j+1$ rapportée à la valeur du palier $j$ vaut $1/j$ si $j$ est positif. Elle dépasse 5 % aux premiers paliers. Le dénominateur du pourcentage décide donc de la portée de la conclusion.

## 3. Étude acoustique de la salle d’écoute

**Rappel de cours.** Les écarts de niveaux électriques règlent la sensibilité des enceintes. L’analyse de la salle porte ensuite sur deux grandeurs différentes, les fréquences des modes propres et le temps de décroissance de l’énergie dans chaque bande.

### Q63

*Repère du sujet 3.1*

> [!INDICATION]
> Lire séparément les deux éléments de la désignation 5.1.

#### Solution

Le **5** désigne les cinq canaux principaux, gauche, centre, droite, ambiance gauche et ambiance droite. Le **.1** désigne le canal LFE, reproduit par le caisson dans cette installation. Les calculs demandés portent sur les cinq enceintes principales.

### Q64

*Repère du sujet 3.2*

> [!INDICATION]
> Identifier la grandeur électrique à laquelle se rapporte la référence dBu.

#### Solution

La référence de 0 dBu est une **tension efficace de 0,775 V**. Le niveau de tension correspondant à $U_{\mathrm{eff}}$ est

$$
L_U=20\log_{10}\!\left(\frac{U_{\mathrm{eff}}}{0{,}775\,\mathrm V}\right)\,\mathrm{dBu}
$$

Le dBu et le dB SPL ont des références différentes. Le premier exprime un niveau de tension. Le second se rapporte à une pression acoustique.

### Q65

*Repère du sujet 3.3*

> [!INDICATION]
> Dans les données d’entrée analogique de l’annexe 16, chercher la ligne où figurent la distance et le niveau de tension demandés.

#### Solution

L’annexe 16 indique qu’une entrée de −6 dBu donne **100 dB SPL à 1 m** pour le réglage de référence de l’enceinte.

### Q66

*Repère du sujet 3.4*

> [!INDICATION]
> Calculer l’écart entre les deux niveaux électriques. Répercuter cet écart sur le niveau acoustique à distance fixe.

#### Solution

Le niveau d’entrée augmente de

$$
\Delta L_U=4-(-6)
$$

soit 10 dB. À distance et réglage inchangés, le régime linéaire supposé dans l’exercice donne la même hausse en niveau de pression acoustique.

$$
N'(1)=(100+10)\,\mathrm{dB\ SPL}
$$

On vérifie **110 dB SPL à 1 m**.

Cette addition utilise une différence de niveaux en dB. À gain fixe, multiplier la tension efficace par un facteur multiplie la pression acoustique par ce même facteur dans le modèle linéaire.

### Q67

*Repère du sujet 3.5*

> [!INDICATION]
> Comparer le niveau calculé avec la cible d’une seule enceinte à la même distance.

#### Solution

On veut ramener le niveau individuel à 1 m de 110 à 86 dB SPL. L’atténuation à régler est

$$
N_a=(110-86)\,\mathrm{dB}
$$

$$
\boxed{N_a=24\,\mathrm{dB}}
$$

La variation du gain est **−24 dB** pour chaque enceinte.

Les 85 dB SPL sont visés au point d’écoute pour l’ensemble. Avec cinq contributions égales et non corrélées, l’éloignement de 1 m à 2,5 m retire environ 8 dB par enceinte en champ libre, puis la somme énergétique ajoute environ 7 dB. On retrouve environ 85 dB à partir des 86 dB SPL individuels.

### Q68

*Repère du sujet 3.6*

> [!INDICATION]
> Combiner les atténuations commutées et la plage de l’ajustable. Chercher une combinaison qui couvre la cible.

#### Solution

Les deux commutateurs fournissent des atténuations de 10 et 20 dB. Le réglage rotatif ajoute jusqu’à 12 dB d’atténuation. L’atténuation maximale est

$$
A_{\max}=(10+20+12)\,\mathrm{dB}
$$

$$
\boxed{A_{\max}=42\,\mathrm{dB}}
$$

**24 dB sont réalisables** en sélectionnant la base de 20 dB et en ajustant les 4 dB restants au rotatif.

En présence de réglages par crans, un maximum supérieur à la cible ne suffit pas à établir que la valeur est accessible. Il faut vérifier que la partie qui reste après un réglage commuté appartient bien à la plage continue.

### Q69

*Repère du sujet 3.7*

> [!INDICATION]
> Identifier quel commutateur apporte l’atténuation de base choisie et affecter le complément au bouton rotatif.

#### Solution

Sur chaque enceinte, on place le **commutateur 6 (−10 dB) sur OFF**, le **commutateur 7 (−20 dB) sur ON** et l’**ajustable sur −4 dB**. Les deux réglages actifs donnent un gain de −24 dB.

### Q70

*Repère du sujet 3.8*

> [!INDICATION]
> Utiliser la dernière ligne du tableau 1 de l’annexe 17. Respecter l’échelle de fréquence du DR3.

#### Solution

Sur le DR3, tracer les points suivants et les relier dans l’ordre des fréquences. Mettre la fréquence en abscisse logarithmique et le temps de réverbération en ordonnée, en secondes.

| Fréquence (Hz) | 125 | 250 | 500 | 1 000 | 2 000 | 4 000 |
|---|---:|---:|---:|---:|---:|---:|
| $TR_{60}$ avant correction (s) | **0,60** | **0,38** | **0,35** | **0,32** | **0,30** | **0,30** |

La courbe descend rapidement sur les deux premières bandes et se stabilise vers 0,30 s.

Les fréquences successives sont séparées d’une octave. Sur l’axe logarithmique, leurs espacements sont donc identiques. Le relevé fournit des valeurs par bande et la ligne qui les relie donne une interpolation graphique.

### Q71

*Repère du sujet 3.9*

> [!INDICATION]
> Après l’arrêt de la source, suivre la décroissance du niveau dans la salle et préciser le seuil qui définit la durée.

#### Solution

Le **temps de réverbération $TR_{60}$** est la durée nécessaire pour que le niveau acoustique de la salle **baisse de 60 dB** après l’arrêt de la source en régime établi.

Les réflexions successives entretiennent un champ sonore après la coupure. Le temps de décroissance dépend notamment de la fréquence et de l’absorption des parois.

### Q72

*Repère du sujet 3.10*

> [!INDICATION]
> Repérer sur le tracé avant correction les points qui sont au-dessus de la limite supérieure du gabarit.

#### Solution

On utilise le tracé demandé en 3.8. La limite haute vaut 0,391 s à 125 Hz et 0,368 s à partir de 250 Hz. Les points à **125 et 250 Hz** dépassent ces limites, alors que le point à 500 Hz est en dessous. **Le problème se situe dans le grave, jusqu’aux environs de 300 Hz d’après le tracé**, avec une limite dépendante de la liaison des points.

On calcule la limite haute de chaque bande en multipliant la cible par 1,15. Le franchissement se trouve entre 250 et 500 Hz. Une lecture à l’œil du tracé le situe vers 300 Hz. Une interpolation par segments sur l’axe logarithmique donne environ 330 Hz.

### Q73

*Repère du sujet 3.11*

> [!INDICATION]
> Faire le lien entre les réflexions sur les parois et la formation d’une onde stationnaire.

#### Solution

Les **fréquences propres** sont les fréquences auxquelles la salle peut entretenir des modes de vibration acoustique déterminés par sa géométrie et ses conditions aux parois. Un signal qui excite un de ces modes peut produire une résonance, avec des zones de pression forte et faible.

Un mode est un motif spatial de pression. Une enceinte placée près d’un ventre de pression peut le solliciter plus fortement qu’une enceinte placée près d’un nœud.

### Q74

*Repère du sujet 3.12*

> [!INDICATION]
> Vérifier si on peut donner une distance verticale constante aux deux parois qui délimitent la salle.

#### Solution

Le plafond incliné est **non parallèle au sol**. La hauteur varie avec la position. Le modèle de deux parois parallèles ne fournit donc pas de série de modes axiaux purement verticaux à partir d’une hauteur unique.

Des résonances impliquant le volume entier restent possibles. Ce qui manque ici, dans le modèle proposé, est la série simple associée à deux parois horizontales régulièrement espacées.

### Q75

*Repère du sujet 3.13*

> [!INDICATION]
> Pour chaque mode axial, annuler les deux indices nuls dans la formule et utiliser la dimension sur l’axe restant.

> [!INDICATION]
> Retrouver au besoin la formule axiale en plaçant un nombre entier de demi-longueurs d’onde entre les deux parois.

#### Solution

Sur une dimension $d$, le mode axial d’ordre $k$ a pour fréquence

$$
f_k=\frac{kc}{2d}
$$

Pour le mode longitudinal d’ordre 5, $d$ vaut 6,3 m.

$$
f_{5,0,0}=\frac{5\times340}{2\times6{,}3}\,\mathrm{Hz}
$$

$$
\boxed{f_{5,0,0}\simeq135\,\mathrm{Hz}}
$$

Pour le mode transversal d’ordre 4, $d$ vaut 4,6 m.

$$
f_{0,4,0}=\frac{4\times340}{2\times4{,}6}\,\mathrm{Hz}
$$

$$
\boxed{f_{0,4,0}\simeq148\,\mathrm{Hz}}
$$

Deux parois parallèles séparées de $d$ peuvent accueillir $k$ demi-longueurs d’onde sur l’axe. La longueur d’onde au mode $k$ vaut donc $2d/k$. Dans le tableau de l’énoncé, les fondamentales arrondies de 27 et 37 Hz donnent une vérification rapide.

### Q76

*Repère du sujet 3.14*

> [!INDICATION]
> Regarder si les fréquences des modes horizontaux se trouvent dans les bandes où la décroissance est trop lente.

#### Solution

Plusieurs modes horizontaux, dont ceux à **135 et 148 Hz**, se trouvent dans la zone où le temps de réverbération est trop élevé. Leur faible amortissement prolonge leur décroissance et peut faire ressortir certaines notes du grave. Le traitement vise à rendre ces bandes plus absorbantes.

Le tableau de modes donne les fréquences que la salle peut renforcer. La courbe de réverbération indique quelles bandes décroissent trop lentement. Le rapprochement des deux explique le défaut observé dans le sujet.

### Q77

*Repère du sujet 3.15*

> [!INDICATION]
> Pour les parois, convertir chaque surface géométrique en aire d’absorption équivalente. Puis ajouter les aires déjà tabulées.

> [!INDICATION]
> Vérifier la colonne 125 Hz du tableau après correction. Distinguer ses coefficients sans unité de ses aires exprimées en mètres carrés.

#### Solution

À 125 Hz, on calcule l’aire équivalente d’une paroi par le produit de sa surface $S_i$ et de son coefficient d’absorption $\alpha_i$. On ajoute les aires $A_j$ des autres éléments, déjà données par groupe dans le tableau 2.

$$
A=\sum_i\alpha_i S_i+\sum_j A_j
$$

| Contribution | Aire équivalente (m²) |
|---|---:|
| Sol | 4,350 |
| Plafond | 2,610 |
| Vitre | 0,135 |
| Mur de façade | 0,535 |
| Porte | 0,180 |
| Mur côté porte | 0,825 |
| Mur face à la porte traité | 8,601 |
| Mur du fond traité | 5,311 |
| Personnes | 0,500 |
| Sièges | 0,280 |
| Mobilier | 3,000 |
| Pièges à basses | 8,650 |

$$
\boxed{A=34{,}977\,\mathrm{m}^2}
$$

L’aire équivalente est d’environ **35 m²**.

Un coefficient d’absorption se multiplie par une surface en mètres carrés. Les valeurs pour personnes, sièges, meubles et pièges à basses sont des aires déjà associées aux effectifs du tableau. On les ajoute une seule fois. Le contreplaqué des deux parois apporte à lui seul 13,912 m² d’aire équivalente.

### Q78

*Repère du sujet 3.16*

> [!INDICATION]
> Dans la relation de Sabine, mettre le volume au numérateur et l’aire équivalente au dénominateur.

#### Solution

Avec $V$ en mètres cubes et $A$ en mètres carrés, la formule de Sabine donne

$$
TR_{60}=0{,}16\frac{V}{A}
$$

$$
TR_{60}=0{,}16\frac{84}{35}\,\mathrm s
$$

$$
\boxed{TR_{60}\simeq0{,}38\,\mathrm s}
$$

À volume fixé, le modèle de Sabine prévoit un temps de décroissance plus court si l’aire équivalente augmente. À 125 Hz, le résultat est bien inférieur aux 0,60 s avant traitement.

### Q79

*Repère du sujet 3.17*

> [!INDICATION]
> Remplacer la case manquante à 125 Hz dans le tableau 2 et utiliser les mêmes axes que pour la courbe précédente.

#### Solution

Sur le DR3, placer les points ci-dessous et les relier dans l’ordre des fréquences, sur les mêmes axes que pour la courbe avant correction.

| Fréquence (Hz) | 125 | 250 | 500 | 1 000 | 2 000 | 4 000 |
|---|---:|---:|---:|---:|---:|---:|
| $TR_{60}$ après correction (s) | **0,38** | **0,31** | **0,30** | **0,33** | **0,33** | **0,34** |

La baisse est la plus nette à 125 Hz, où le temps passe de **0,60 s à 0,38 s**.

Les deux courbes et le gabarit se comparent point par point sur le même repère. Garder les ordonnées en secondes et le même espacement d’une octave permet de mesurer visuellement l’effet du traitement.

Aperçu des points sur un axe fréquentiel logarithmique. A représente l’état avant correction, B l’état après correction.

```text
  s
0,60 │    A
0,58 │
0,56 │
0,54 │
0,52 │
0,50 │
0,48 │
0,46 │
0,44 │
0,42 │
0,40 │
0,38 │    B    A
0,36 │              A
0,34 │                   B    B    B
0,32 │         B         A
0,30 │              B         A    A
     └──────────────────────────────
  Hz    125  250  500 1000 2000 4000
```

Les coordonnées exactes à reporter restent celles des tableaux de Q70 et Q79.

### Q80

*Repère du sujet 3.18*

> [!INDICATION]
> Calculer les deux limites de tolérance à partir du temps optimal et comparer les six points après traitement.

#### Solution

À 125 Hz, le temps optimal est de 0,34 s. L’intervalle à ±15 % est **de 0,289 s à 0,391 s** et le résultat est de 0,38 s. Aux autres fréquences du tableau, la cible de 0,32 s donne **de 0,272 s à 0,368 s**. Les cinq résultats correspondants vont de 0,30 s à 0,34 s. **La correction est efficace au regard du temps de réverbération des six bandes étudiées.**

La comparaison se fait avec la cible propre à chaque bande. La baisse dans le grave ramène les deux points initialement hors tolérance dans le gabarit. Cette vérification porte sur les six centres d’octave fournis.

## Bilan

Pour une chaîne audio, choisir la référence avant tout calcul en décibels. En prise de son, contrôler successivement le SPL admissible, la charge électrique, le niveau d’entrée et le nombre de pistes. En diffusion, compter séparément les emplacements AES3 et les voies de programme effectivement décodées.

En DMX, distinguer le pas de quantification du pas de la rampe. Le premier dépend du nombre de codes. Le second dépend surtout du nombre de rafraîchissements pendant la montée et doit être rapporté au niveau utilisé pour définir le seuil visuel.

En acoustique de salle, comparer par bande les temps avant et après traitement au gabarit, puis rapprocher les bandes gênantes des modes. Dans ce dossier, le contrôle après correction passe pour les six bandes et le temps à 125 Hz est ramené de 0,60 à 0,38 s.
