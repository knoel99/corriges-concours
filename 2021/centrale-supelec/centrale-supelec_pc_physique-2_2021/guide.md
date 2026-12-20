# Centrale-Supélec PC — Physique 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9244b9badac608ca2a739391964a86263167df35#diff-1d9c43eb21d9c8727d32798c2a1b047d5154c8fafecbc9d74484c3fea8e92412) |

## Présentation du sujet

Comment reconnaître la lumière émise par une seule molécule au milieu de celle d'un substrat entier ? L'épreuve, de 4 h avec calculatrice, part du trajet d'un rayon dans un microscope et aboutit à des observables : nombre de photons par pixel, trajectoire d'une molécule, résonance d'une particule métallique.

- **Partie I, Q1 à Q29.** L'optique géométrique explique ce que sélectionne un détecteur confocal. Un bilan de probabilités fixe ensuite le taux d'émission maximal. Le profil spatial du laser et la statistique de comptage relient ce taux à une image.
- **Partie II, Q30 à Q37.** Une marche au hasard permet deux calculs complémentaires : l'équation d'évolution de la probabilité et la loi de croissance du déplacement quadratique moyen.
- **Partie III, Q38 à Q44.** Après une estimation de polarisabilité par analyse dimensionnelle, le modèle de Drude permet de trouver la fréquence à laquelle le métal répond le plus fortement.

**Gestion du temps.** Un découpage possible est 2 h 30 pour I, 35 min pour II, 40 min pour III et 15 min de vérification. La difficulté de I vient surtout des changements de grandeur : distance algébrique ou distance physique, taux ou nombre de coups, intensité ou puissance. Les bilans Q12–Q13, les développements Q30–Q34 et la dynamique Q40–Q41 sont abordables indépendamment d'une lecture de figure.

Les questions Q22 à Q25 et Q27 s'appuient sur la figure 3 : profil de comptage de l'image c (maximum voisin de 250 coups, largeur à mi-hauteur voisine de 0,3 µm) et dénombrement des taches de l'image b (une dizaine). Ces valeurs sont des lectures graphiques, approchées à 15 % près environ. On établit donc chaque résultat sous forme littérale, avec les conversions **par pixel**, **par tache** et **par coup mesuré**, puis on le chiffre avec ces lectures.

## Partie I — Détection du signal de fluorescence de molécules individuelles à température ambiante

On construit d'abord l'image d'un point, puis on suit ses photons jusqu'au compteur. Il faut distinguer ce qui dépend de la position du point, de la longueur d'onde du photon et du temps d'acquisition.

### I.A – Objectif de microscope et microscopie classique

### Q1
> [!INDICATION]
> Partir de l'œil au repos et remonter le trajet de la lumière à travers l'oculaire. Quel faisceau l'œil doit-il recevoir de chaque point objet ?

#### Solution

Un œil emmétrope au repos voit nettement à l'infini. Les rayons associés à un même point doivent donc sortir parallèles de l'oculaire. Or une lentille convergente transforme le faisceau issu d'un point de son plan focal objet en un faisceau parallèle. **L'image donnée par l'objectif se trouve donc dans le plan focal objet de l'oculaire** ; sur l'axe, $A_1=F_2$.

### Q2
> [!INDICATION]
> Construire l'image donnée par la première lentille sans utiliser la seconde. Prendre ensuite cette image comme objet pour l'oculaire.

> [!INDICATION]
> Pour chacune des lentilles, choisir deux rayons dont la direction après réfraction est connue : l'un par le centre optique, l'autre incident parallèlement à l'axe.

#### Solution

1. **Objectif.** Depuis le sommet $B$ de l'objet, tracer la droite $BO_1$ sans déviation. Un deuxième rayon, incident parallèlement à l'axe, est réfracté vers $F'_1$. Il rencontre le premier en $B_1$. Le pied $A_1$ de cette image se trouve en $F_2$. Pour $B$ au-dessus de l'axe, $B_1$ est en dessous : l'image intermédiaire est réelle et renversée.
2. **Oculaire.** Après leur croisement en $B_1$, les rayons divergent à nouveau. Tracer depuis $B_1$ le rayon dirigé vers $O_2$ : il n'est pas dévié. Tracer aussi le rayon incident parallèlement à l'axe : il passe ensuite par $F'_2$.
3. **Lecture de la construction.** Les deux rayons sortants sont parallèles à la droite $B_1O_2$. Pour $A_1$, la direction de sortie est celle de l'axe. **L'image finale est une image à l'infini, renversée par rapport à $AB$.** Il n'y a pas de point d'intersection final à placer à distance finie sur la feuille.

### Q3
> [!INDICATION]
> La longueur de tube est mesurée depuis un foyer et non depuis un centre optique. Choisir la formule de grandissement qui utilise cette origine.

#### Solution

Orientons l'axe de l'objet vers l'œil. Dans la formule de Newton, le grandissement de l'objectif est le rapport $\overline{F'_1A_1}/\overline{F'_1O_1}$. D'après Q1, la première distance vaut $+\Delta$ ; la seconde vaut $-f'_1$. On a donc $\gamma=-\Delta/f'_1$. On en déduit

$$\boxed{f'_1=\frac{\Delta}{|\gamma|}=4{,}00\ \mathrm{mm}}$$

> [!PIEGE]
> Les $160\ \mathrm{mm}$ ne sont ni la distance entre les lentilles, ni la distance de $O_1$ à l'image intermédiaire. Les extrémités de l'intervalle optique sont $F'_1$ et $F_2$.

### Q4
> [!INDICATION]
> Déterminer d'abord de combien l'objet est en avant du foyer objet de l'objectif. Sur le dessin, placer ensuite le plan de front pour savoir quelles longueurs additionner ou retrancher.

#### Solution

La conjugaison de Newton pour l'objectif s'écrit $\overline{F_1A}\,\overline{F'_1A_1}=-(f'_1)^2$. Comme l'image intermédiaire est à la distance $\Delta$ après $F'_1$, il vient $\overline{F_1A}=-0{,}100\ \mathrm{mm}$. L'objet est bien légèrement **avant** le foyer : c'est ce qui permet d'obtenir une grande image réelle.

La distance physique de l'objet à $O_1$ vaut $4{,}00+0{,}10=4{,}10\ \mathrm{mm}$. La monture s'avance déjà de $3{,}5\ \mathrm{mm}$ vers l'objet. Il ne reste pour la distance de travail que

$$\boxed{w=f'_1+\frac{(f'_1)^2}{\Delta}-O_1P\simeq0{,}6\ \mathrm{mm}}$$

Une fausse manœuvre de mise au point peut donc amener l'objectif au contact de la préparation. Une monture frontale à ressort peut s'effacer plutôt que de transmettre tout l'effort à la lentille et à la lamelle.

### Q5
> [!INDICATION]
> Il y a deux réglages limites. Celui de la vision à l'infini est connu ; pour l'autre, placer d'abord l'image finale à la distance minimale de l'œil.

> [!INDICATION]
> Appliquer la conjugaison de Newton à rebours deux fois : retrouver l'image intermédiaire par l'oculaire, puis la position de l'objet par l'objectif.

#### Solution

L'œil est en $F'_2$. À l'accommodation maximale, il voit l'image virtuelle $A''$ en avant de lui, donc $\overline{F'_2A''}=-d_m$. La conjugaison par l'oculaire donne pour la position intermédiaire $A_{1m}$ :

$$\overline{F_2A_{1m}}=-\frac{(f'_2)^2}{\overline{F'_2A''}}.$$

L'image intermédiaire s'est donc déplacée vers l'oculaire de $s=(f'_2)^2/d_m$, soit $1{,}60\ \mathrm{mm}$. Par rapport à $F'_1$, les deux positions intermédiaires sont à $\Delta$ et $\Delta+s$. Les positions objets correspondantes, mesurées depuis $F_1$, sont respectivement $-(f'_1)^2/\Delta$ et $-(f'_1)^2/(\Delta+s)$.

La distance entre ces deux positions est aussi le déplacement relatif autorisé du tube et de l'échantillon :

$$\boxed{\ell=\frac{(f'_1)^2s}{\Delta(\Delta+s)}\simeq0{,}99\ \mu\mathrm m}$$

Le microscope doit donc disposer d'une **commande micrométrique**, en complément de l'approche grossière.

> [!METHODE]
> On peut contrôler l'échelle du résultat : pour $s\ll\Delta$, le déplacement objet vaut approximativement $s/|\gamma|^2$. Un déplacement millimétrique de l'image ne correspond ici qu'à un déplacement micrométrique de l'objet.

### I.B – Microscope de fluorescence utilisé en configuration confocale pour la réjection du bruit de fond

### Q6
> [!INDICATION]
> Comparer les positions de $A$ et $B$ dans deux directions distinctes : la profondeur et la distance à l'axe. Que devient chacune de ces différences après conjugaison ?

#### Solution

$A$ et $B$ appartiennent au même plan objet perpendiculaire à l'axe : leurs images sont dans le même plan, celui du photodétecteur. En revanche, $B$ n'est pas sur l'axe. Construire $B'$ à l'intersection de la droite $BO_1$ et du rayon incident parallèle à l'axe, réfracté vers $F'_1$. Le grandissement étant négatif, $B'$ se trouve de l'autre côté de l'axe par rapport à $B$.

Pour tracer **le faisceau** sur la figure B, joindre $B$ aux deux bords utiles de la lentille ; après la lentille, joindre ces bords à $B'$. Toute la lumière géométrique converge donc bien dans le plan du détecteur, **mais pas au centre du trou**. Si le décalage dépasse la taille du trou, elle est rejetée.

### Q7
> [!INDICATION]
> Cette fois, l'objet reste sur l'axe. Déterminer de quel côté du plan du détecteur se forme son image.

> [!INDICATION]
> Pour construire l'image d'un objet axial, on peut utiliser un rayon oblique et le foyer secondaire associé à sa direction incidente.

#### Solution

Sur la figure C, $C$ est en amont de $A$, donc plus loin de la lentille. Pour une lentille convergente formant une image réelle, éloigner l'objet rapproche son image du foyer image. Ainsi **$C'$ est situé sur l'axe, après $F'_1$ mais avant le photodétecteur**.

Voici un tracé qui détermine $C'$ sans le supposer connu. Choisir le bord supérieur $M$ de la lentille et tracer $CM$. Tracer par $O_1$ la parallèle à $CM$ jusqu'à son intersection $H$ avec le plan focal image. Les rayons incidents de même direction convergeraient en $H$ : le rayon issu de $C$ et arrivant en $M$ suit donc la droite $MH$ après réfraction. Son intersection avec l'axe est $C'$. Tracer le rayon du bord inférieur par symétrie et prolonger les deux rayons au-delà de $C'$ jusqu'au détecteur.

Le faisceau y forme **une tache étalée et centrée**. Une petite fraction de cette lumière peut traverser le trou, à la différence d'un faisceau focalisé entièrement à côté de lui.

### Q8
> [!INDICATION]
> Faire l'inventaire de ce que devient la lumière de $A$, celle de $B$ et celle de $C$ au niveau de la petite ouverture.

#### Solution

Le point $A$ est conjugué du centre du trou ; son faisceau y est concentré. Un décalage latéral de la source décale l'image (Q6). Un décalage en profondeur étale la lumière sur une surface plus grande que le trou (Q7). Ainsi, **le trou sélectionne spatialement un petit voisinage du point visé**, y compris en profondeur. Il réduit la contribution des régions du substrat autres que celle où l'on cherche le fluorophore.

> [!PIEGE]
> Le trou trie des trajets lumineux, pas des couleurs. Une lumière parasite émise exactement au point visé peut le traverser.

### Q9
> [!INDICATION]
> Quelle information spatiale est disponible après un unique comptage avec ce détecteur ?

#### Solution

Le compteur fournit un nombre, et non une carte bidimensionnelle. À position fixée, ce nombre renseigne sur un seul petit volume objet. On translate donc l'échantillon dans son plan suivant une grille et on mesure le nombre de coups pendant le même temps à chaque position. **Le couple « coordonnées de la platine, comptage » détermine la position et la luminosité d'un pixel.** C'est la succession de ces mesures qui construit l'image.

### I.C – Séparation de la lumière de fluorescence de la lumière diffuse

### Q10
> [!INDICATION]
> Sur le diagramme d'énergie, distinguer la chute d'énergie qui fournit un photon des étapes qui ne fournissent pas de photon.

#### Solution

À l'absorption, la molécule reçoit un photon d'énergie $hc/\lambda_{\mathrm L}$. Le diagramme comporte aussi des relaxations non radiatives : la transition de fluorescence ne rend donc pas au photon toute l'énergie absorbée. L'énergie et la longueur d'onde variant en sens inverse,

$$\boxed{\lambda_f>\lambda_{\mathrm L}=532\ \mathrm{nm}}$$

Il s'agit d'un décalage de la fluorescence vers le rouge, c'est-à-dire vers les grandes longueurs d'onde, sans que la couleur finale puisse être déterminée plus précisément ici.

### Q11
> [!INDICATION]
> Suivre séparément trois trajets sur la figure 2 : le faisceau laser incident, la lumière laser diffusée qui remonte par l'objectif et la fluorescence qui remonte par le même objectif.

#### Solution

À l'aller, la lame doit réfléchir le laser vers l'échantillon. Au retour, la diffusion élastique est à la longueur d'onde du laser : elle est réfléchie elle aussi et n'emprunte pratiquement pas la voie de transmission vers le détecteur. La fluorescence est décalée vers les grandes longueurs d'onde : on veut au contraire la transmettre vers le compteur.

**Allure de $T(\lambda)$ :** en abscisse, la longueur d'onde croissante ; en ordonnée, une transmission proche de zéro dans la bande du laser, puis un front montant entre excitation et fluorescence, suivi d'un plateau proche de un sur la bande de fluorescence. Une lame neutre « moitié réfléchie, moitié transmise » perdrait une partie de la fluorescence sans rejeter sélectivement le laser.

### I.D – Émission de la lumière de fluorescence par un fluorophore

### Q12
> [!INDICATION]
> Entourer le niveau 2 sur le diagramme. Chaque flèche entrante apporte un terme et chaque flèche sortante en retire un. Pour tester l'indépendance, regarder ce que devient une même transition dans deux bilans voisins.

#### Solution

Une transition de taux $k$ au départ d'un état $j$ produit un flux de probabilité $kP_j$. L'état 2 reçoit le flux $k_eP_1$. Il perd le flux radiatif vers 1, le flux non radiatif vers 1 et le flux de passage vers 3. Posons $\Gamma=k_r+k_{nr}+k_{isc}$. Alors

$$\boxed{\frac{\mathrm dP_2}{\mathrm dt}=k_eP_1-\Gamma P_2}$$

Chaque flèche représente un transfert interne : le même flux apparaît avec un signe moins au départ et un signe plus à l'arrivée. Les trois seconds membres ont donc pour somme zéro. **L'une des équations de bilan se déduit des deux autres** par conservation de la probabilité totale.

### Q13
> [!INDICATION]
> Un système fermé doit se trouver quelque part dans la liste complète des états. Quelle condition cela impose-t-il à la constante conservée par les bilans ?

#### Solution

Les événements « être dans l'état 1 », « être dans l'état 2 » et « être dans l'état 3 » sont mutuellement exclusifs et leur union est certaine. La constante conservée par le système est donc fixée :

$$\boxed{P_1+P_2+P_3=1}$$

Cette condition sera indispensable en régime stationnaire : annuler les dérivées donne des rapports de populations, pas leur normalisation.

### Q14
> [!INDICATION]
> Relire la légende de la figure 3 en pensant à l'ordre d'acquisition des pixels. Une extinction à une date donnée peut laisser une frontière dans l'espace de l'image.

#### Solution

Une molécule stable donne une tache dont on enregistre successivement les différentes parties au passage du foyer. Si elle cesse d'émettre au milieu de ce passage, les pixels déjà acquis restent lumineux mais les suivants ne contiennent plus que le fond. **On recherche sur b une tache incomplète, brusquement coupée suivant l'avancement du balayage.** Une molécule présente sur une première image peut également disparaître d'un balayage ultérieur de la même région.

À la résolution de la figure, on ne peut pas désigner avec certitude une tache ou une ligne précise. Une coupure sur un seul passage signale une extinction ; l'absence de retour du signal lors de passages ultérieurs distingue le photoblanchiment définitif d'une interruption temporaire.

### Q15
> [!INDICATION]
> Choisir les deux bilans qui expriment le plus directement $P_{1s}$ et $P_{3s}$ en fonction de la probabilité cherchée.

> [!INDICATION]
> Après avoir annulé les dérivées, utiliser la relation que les équations de bilan ne peuvent pas fournir à elles seules.

#### Solution

En régime stationnaire, le flux d'alimentation du niveau 2 compense toutes ses sorties. D'où $P_{1s}=(\Gamma/k_e)P_{2s}$. Pour le triplet, les flux d'entrée et de sortie se compensent également, si bien que $P_{3s}=(k_{isc}/k_T)P_{2s}$. Les trois probabilités sont maintenant exprimées à partir d'une seule inconnue. La normalisation devient

$$1=P_{2s}\left(\frac{\Gamma}{k_e}+1+\frac{k_{isc}}{k_T}\right).$$

Les deux derniers termes dans la parenthèse forment $K$. Ainsi,

$$\boxed{P_{2s}=\frac{k_e}{k_r+k_{nr}+k_{isc}+Kk_e}}$$

> [!METHODE]
> Dans un réseau de niveaux, commencer par l'état qui n'a qu'une entrée et une sortie. Son bilan stationnaire fournit immédiatement un rapport de populations.

### Q16
> [!INDICATION]
> Remplacer la population de l'état émetteur dans le taux de fluorescence. Examiner ensuite les termes qui dominent à forte excitation, puis interpréter la limite en termes de temps de séjour.

#### Solution

Un photon de fluorescence est produit par une transition radiative depuis l'état 2. Le taux observé pour une molécule est donc $k_r$ pondéré par la probabilité d'être dans cet état :

$$R_f=\frac{k_r k_e}{\Gamma+Kk_e}.$$

Dès que $Kk_e\gg\Gamma$, augmenter $k_e$ ne modifie presque plus le rapport. Sa limite est

$$\boxed{R_{f\infty}=\frac{k_r}{K}}$$

Dans ce régime, la molécule est presque aussitôt réexcitée lorsqu'elle revient en 1. Mais elle doit toujours attendre sa désexcitation depuis 2 et passe une partie de son temps dans le triplet 3, qui ne fournit pas la fluorescence comptée. Le laser ne supprime aucun de ces temps d'attente.

### Q17
> [!INDICATION]
> Comparer l'effet d'une augmentation de puissance sur le signal utile déjà proche de son maximum et sur le reste de l'échantillon.

#### Solution

Le signal utile tend vers un plateau : par exemple, doubler un taux d'excitation déjà très supérieur au taux de demi-saturation ne double pas $R_f$. En revanche, un éclairage plus intense augmente la diffusion du substrat. Il soumet aussi l'échantillon à une exposition susceptible d'accélérer le photoblanchiment ou de l'endommager. **Le gain de signal ne justifie donc pas une forte surexcitation.** C'est une raison de travailler en deçà de la saturation pour suivre longtemps la même molécule.

### Q18
> [!INDICATION]
> Convertir d'abord la durée de vie radiative en un taux, puis distinguer ce taux du nombre effectif de photons émis par seconde.

#### Solution

La durée de vie $\tau_r=5\times10^{-9}\ \mathrm s$ donne $k_r=2\times10^8\ \mathrm{s^{-1}}$. Cette valeur s'applique à une molécule qui se trouve dans le niveau 2. La fraction stationnaire maximale dans ce niveau est $1/K$, soit ici un dixième. Il vient

$$\boxed{R_{f\infty}=\frac{1}{K\tau_r}=2\times10^7\ \mathrm{photons\,s^{-1}}}$$

Il s'agit de photons **émis**. L'efficacité du dispositif n'intervient pas encore.

### Q19
> [!INDICATION]
> Diviser la loi de fluorescence par sa limite. Imposer la demi-hauteur sur cette expression sans dimension.

> [!INDICATION]
> Le rendement quantique est une probabilité de branchement : comparer la voie radiative à l'ensemble des voies possibles après l'excitation.

#### Solution

D'après Q16, la fraction de plateau atteinte est $Kk_e/(\Gamma+Kk_e)$. Elle vaut $1/2$ lorsque les deux termes du dénominateur sont égaux. Ainsi $k_{es}=\Gamma/K$.

Une excitation place la molécule en 2. Parmi les sorties de cet état, seule celle de taux $k_r$ produit un photon de fluorescence. La fraction des excitations suivies d'une telle émission est donc

$$\boxed{\phi_f=\frac{k_r}{\Gamma}}$$

En remplaçant $\Gamma$ par $k_r/\phi_f$, on obtient les deux relations demandées :

$$\boxed{k_{es}=\frac{k_r}{K\phi_f}}$$

$$\boxed{R_{f\infty}=\phi_f k_{es}}$$

Pour la suite, il est commode de noter $u=k_e/k_{es}$. La loi entière s'écrit $R_f/R_{f\infty}=u/(1+u)$ : elle est linéaire à petite puissance et plafonne à grande puissance.

### Q20
> [!INDICATION]
> Interpréter $I/(h\nu)$ avant de convertir les unités du coefficient d'extinction.

> [!INDICATION]
> Remplacer le litre par un volume et le centimètre par une longueur dans le même système d'unités.

#### Solution

$I$ est l'énergie reçue par unité d'aire et de temps. Après division par l'énergie d'un photon, on obtient un nombre de photons par unité d'aire et de temps. Le multiplier par $\sigma$ fournit le nombre d'excitations par unité de temps pour une molécule disponible dans l'état fondamental. **$\sigma$ joue le rôle d'une surface collectrice effective pour l'absorption.**

La conversion importante est $1\ \mathrm{L\,cm^{-1}}=10^{-3}\ \mathrm{m^3}/(10^{-2}\ \mathrm m)$, soit $0{,}1\ \mathrm{m^2}$. Avant division par $N_A$, le coefficient vaut ainsi $10^4\ \mathrm{m^2\,mol^{-1}}$. Après division,

$$\boxed{\sigma\simeq1{,}7\times10^{-20}\ \mathrm{m^2}}$$

La racine carrée de cette aire vaut environ $1{,}3\times10^{-10}\ \mathrm m$ ; l'aire est de $0{,}017\ \mathrm{nm^2}$, soit environ un centième de la section géométrique d'une molécule organique ($\sim1\ \mathrm{nm^2}$) : tous les photons traversant cette surface géométrique ne sont pas absorbés. Pour les ions permanganate ($\varepsilon_{\max}\simeq2\times10^3\ \mathrm{mol^{-1}\,L\,cm^{-1}}$), la section serait cinquante fois plus petite.

> [!PIEGE]
> Employer la relation $\sigma=\varepsilon_{\max}/N_A$ imposée dans l'énoncé. Il n'y a pas ici de conversion supplémentaire entre une absorbance décimale et une profondeur optique.

### Q21
> [!INDICATION]
> À saturation, combien de photons doivent traverser la section efficace par seconde ? Convertir ce flux en intensité. Pour comparer à un laser de puissance donnée, il reste à introduire une aire.

#### Solution

Q19 donne $k_{es}\simeq 2\times10^7\ \mathrm{s^{-1}}$ pour $\phi_f\simeq 1$. À $532\ \mathrm{nm}$, l'énergie à fournir par photon est $hc/\lambda\simeq3{,}73\times10^{-19}\ \mathrm J$. La puissance incidente sur l'aire efficace $\sigma$ doit donc être $k_{es}hc/\lambda$. On en déduit

$$I_s=\frac{k_{es}hc}{\sigma\lambda}\simeq4{,}5\times10^8\ \mathrm{W\,m^{-2}}.$$

Comme $1\ \mathrm{kW\,cm^{-2}}=10^7\ \mathrm{W\,m^{-2}}$, le résultat dans l'unité demandée est

$$\boxed{I_s\simeq45\ \mathrm{kW\,cm^{-2}}}$$

Cette valeur élevée n'exige pas nécessairement un laser puissant. Avec $1\ \mathrm{mW}$, l'aire effective sur laquelle on peut obtenir $I_s$ est $P/I_s\simeq2{,}2\ \mu\mathrm m^2$. La focalisation par un objectif rend donc la saturation accessible en termes de puissance. La comparaison avec le He-Ne porte sur sa puissance, non sur l'adéquation de sa longueur d'onde au chromophore.

### I.E – Excitation laser

### Q22
> [!INDICATION]
> Une molécule ponctuelle ne donne pas un pixel ponctuel : au cours du balayage, le signal varie avec la distance de la molécule au centre du foyer. Exploiter une largeur de tache plutôt que la taille entière du champ.

> [!INDICATION]
> Choisir un niveau mesurable sur le profil, après soustraction du fond. Vérifier si l'on mesure un rayon ou une largeur totale, puis convertir les pixels en longueurs dans le plan de l'objet.

#### Solution

Dans l'estimation attendue, on assimile la tache mesurée à la réponse transversale gaussienne, en régime de fluorescence approximativement proportionnelle à l'excitation. À $z=0$, l'intensité relative vaut $\exp(-2r^2/\omega_r^2)$. On peut donc lire $\omega_r$ comme le **rayon à $1/e^2$** du signal maximal au-dessus du fond. Une lecture à mi-hauteur est souvent plus commode : si $L$ est la largeur **totale** à mi-hauteur, le rayon à y substituer est $L/2$. Il vient

$$L=\omega_r\sqrt{2\ln 2}.$$

Comme $\omega_r=\lambda/(2\sin\theta)$ et que le modèle pose $q=\mathrm{ON}=\sin\theta$, l'ouverture déduite est

$$\boxed{q=\frac{\lambda\sqrt{2\ln 2}}{2L}}$$

Pour l'image c, chaque pixel représente environ $7{,}81\ \mathrm{nm}$ dans l'objet. Si les deux intersections du profil avec la demi-hauteur sont séparées de $m$ pixels, on trouve $q\simeq40{,}1/m$.

**Lecture de la figure 3.** Le fond du profil est d'une dizaine de coups et son maximum voisin de $250$ coups. La mi-hauteur, vers $130$ coups, est atteinte aux abscisses $0{,}7\ \mu\mathrm m$ et $1{,}0\ \mu\mathrm m$ environ : $L\simeq0{,}3\ \mu\mathrm m$, soit $m\simeq38$ pixels, et $\omega_r\simeq0{,}25\ \mu\mathrm m$. D'où

$$\boxed{\mathrm{ON}=q\simeq\frac{40{,}1}{38}\simeq1}$$

à 15 % près : la lecture ne distingue pas $0{,}9$ de $1{,}1$. Cette ouverture est bien supérieure à celle de l'objectif ×40 à sec de I.A ($0{,}65$, qui donnerait $L\simeq0{,}5\ \mu\mathrm m$). Une valeur voisine de $1$ est le maximum permis par $\mathrm{ON}=\sin\theta$ dans l'air ; en pratique, elle est atteinte par des objectifs à immersion, pour lesquels $\mathrm{ON}=n\sin\alpha$.

Une ouverture élevée agit à l'aller et au retour. À l'aller, les largeurs transversale et axiale du foyer diminuent : l'éclairement maximal augmente et le volume sondé diminue. Au retour, l'objectif accepte davantage de directions d'émission, donc collecte plus de fluorescence.

> [!PIEGE]
> La largeur en pixels mesure une réponse optique au balayage, pas le diamètre de la molécule. Une détermination plus fine que l'estimation demandée devrait distinguer le profil d'excitation de la sélection supplémentaire par le trou de détection.

### Q23
> [!INDICATION]
> La saturation est atteinte d'abord au centre du foyer. Pour passer de l'intensité maximale à la puissance, sommer les contributions des anneaux du plan focal.

#### Solution

Dans le plan $z=0$, l'aire d'un anneau de rayon $r$ et d'épaisseur $\mathrm dr$ vaut $2\pi r\,\mathrm dr$. Prenons $I_0=I_s$, ce qui fixe le taux au centre, et négligeons la puissance perdue entre l'entrée de l'objectif et le foyer. Alors

$$P_s=2\pi I_s\int_0^\infty \exp(-2r^2/\omega_r^2)\,r\,\mathrm dr.$$

Avec la variable $2r^2/\omega_r^2$, l'intégrale radiale vaut $\omega_r^2/4$. L'aire effective est donc $\pi\omega_r^2/2$, et non l'aire d'un disque uniformément éclairé jusqu'à $\omega_r$. En remplaçant $\omega_r$ par $0{,}266\ \mu\mathrm m/q$, on trouve

$$\boxed{P_s=\frac{\pi I_s\omega_r^2}{2}\simeq\frac{50}{q^2}\ \mu\mathrm W}$$

Avec $q\simeq1$ (Q22), $P_s\simeq50\ \mu\mathrm W$ : cela situe la puissance **vers $10^{-4}\ \mathrm W$**. À titre de comparaison, si l'on reprenait l'ouverture $0{,}65$ de I.A, on trouverait environ $0{,}12\ \mathrm{mW}$ ; dans les deux cas, on reste en dessous du milliwatt évoqué en Q21.

### Q24
> [!INDICATION]
> Le profil gaussien n'a pas de bord abrupt. Se donner une surface de niveau de l'intensité et identifier sa géométrie en trois dimensions.

#### Solution

Choisissons pour frontière l'intensité $I_0e^{-2}$. L'équation de cette surface est

$$\frac{r^2}{\omega_r^2}+\frac{z^2}{\omega_z^2}=1.$$

C'est un ellipsoïde de révolution. Les deux demi-axes transversaux valent $\omega_r$ et le demi-axe longitudinal vaut $\omega_z$. Le volume ainsi défini est

$$\boxed{V_{\mathrm{exc}}=\frac{4\pi}{3}\omega_r^2\omega_z}$$

À $532\ \mathrm{nm}$, on a $\omega_r=0{,}266\ \mu\mathrm m/q$. Pour le demi-axe longitudinal, on utilise $\cos\theta=\sqrt{1-q^2}$ et l'on trouve $\omega_z=0{,}426\ \mu\mathrm m/(1-\sqrt{1-q^2})$. En conséquence,

$$V_{\mathrm{exc}}\simeq\frac{0{,}126\ \mu\mathrm m^3}{q^2(1-\sqrt{1-q^2})}.$$

Avec $q\simeq1$ lu en Q22 ($\theta\simeq90^\circ$, donc $\omega_r\simeq0{,}27\ \mu\mathrm m$ et $\omega_z\simeq0{,}43\ \mu\mathrm m$), ce volume vaut $0{,}13\ \mu\mathrm m^3$ ; à $q=0{,}65$ (objectif de I.A), il vaudrait $1{,}2\ \mu\mathrm m^3$. **Le volume excité est donc de l'ordre de $10^{-19}\ \mathrm m^3$, soit environ $0{,}1$ femtolitre**, et jusqu'à $10^{-18}\ \mathrm m^3$ pour un objectif moins ouvert.

> [!METHODE]
> Pour un ordre de grandeur, le choix du seuil n'est pas essentiel : intégrer $I/I_0$ sur l'espace plutôt que prendre un ellipsoïde de niveau changerait le coefficient numérique, mais conserverait la dépendance en $\omega_r^2\omega_z$.

### Q25
> [!INDICATION]
> Deux questions sont à distinguer : à quelle concentration les taches ne se recouvrent-elles guère, et quelle concentration peut-on estimer en comptant les taches d'un champ donné ?

> [!INDICATION]
> Les molécules sont dans un film. Pour convertir une densité par unité d'aire en concentration, vérifier quelle épaisseur contient réellement des molécules.

#### Solution

**Condition d'isolement.** L'épaisseur $e=0{,}10\ \mu\mathrm m$ est petite devant l'extension axiale du foyer. La portion de film correspondant à une tache a donc un volume de l'ordre de $\pi\omega_r^2 e$. Si $C$ est en $\mathrm{mol\,L^{-1}}$, il faut exprimer ce volume en litres avant de le multiplier par $CN_A$. On trouve environ $2{,}22\times10^{-17}/q^2\ \mathrm L$ par tache. Pour que deux molécules se trouvent rarement dans la même tache, le nombre moyen doit être petit devant un, soit

$$\boxed{C\ll 7{,}5\times10^{-8}q^2\ \mathrm{mol\,L^{-1}}}$$

Une concentration de l'ordre du nanomolaire est compatible avec cette condition aux grandes ouvertures. La borne n'est pas une mesure de la concentration.

**Estimation sur une image.** Compter $N_b$ taches sur b, idéalement sur un champ représentatif où les molécules sont détectables individuellement. Le volume de film correspondant est $10\ \mu\mathrm m\times10\ \mu\mathrm m\times0{,}10\ \mu\mathrm m$, soit $10^{-14}\ \mathrm L$. On en déduit

$$\boxed{C_b\simeq (1{,}66\times10^{-10}\ \mathrm{mol\,L^{-1}})\,N_b}$$

**Lecture de la figure 3.** L'image b montre une dizaine de taches : $N_b\simeq10$, d'où $C\simeq1{,}7\times10^{-9}\ \mathrm{mol\,L^{-1}}$. **La concentration est de l'ordre du nanomolaire**, très inférieure à la borne d'isolement ($7{,}5\times10^{-8}\ \mathrm{mol\,L^{-1}}$ pour $q\simeq1$) : les taches sont bien séparées.

À titre de repère, une densité d'une molécule pour la surface du champ c correspondrait à $4{,}2\times10^{-9}\ \mathrm{mol\,L^{-1}}$. Mais c est un zoom sur une tache sélectionnée : le comptage se fait sur b (ou sur a), non sur c. Ces estimations portent sur le dépôt : les attribuer à la solution initiale suppose qu'il n'y a pas d'enrichissement ni d'appauvrissement lors de la formation du film.

### I.F – Rapport signal sur bruit

### Q26
> [!INDICATION]
> Partir de ce qui est émis par seconde. Faire intervenir séparément le temps pendant lequel on compte et la probabilité qu'un photon émis soit enregistré.

#### Solution

Pendant $\tau_a$, le fluorophore émet en moyenne $R_f\tau_a$ photons. L'efficacité globale $\eta_D$ comprend déjà la collecte et la détection. Chacun de ces photons fournit donc en moyenne $\eta_D$ coup :

$$\boxed{S_f=\eta_D R_f\tau_a}$$

Le nombre effectivement observé fluctue autour de cette espérance. On ne doit pas multiplier une deuxième fois par une efficacité optique déjà incluse dans $\eta_D$.

### Q27
> [!INDICATION]
> Utiliser la loi de saturation complète à la valeur de $k_e/k_{es}$ annoncée. Le maximum du profil donne ensuite accès au temps passé sur un pixel si l'on connaît le taux détecté au foyer.

> [!INDICATION]
> Distinguer ce temps par pixel de la durée d'un balayage de l'image entière. Tenir compte du fond avant de convertir des coups en durée.

#### Solution

Avec $u=0{,}1$ dans la loi $R_f/R_{f\infty}=u/(1+u)$, la molécule au centre émet à $R_{f\infty}/11$, soit environ $1{,}82\times10^6$ photons par seconde. Le compteur n'enregistre que $2\,\%$ de ce flux, ce qui donne $\eta_D R_f\simeq3{,}64\times10^4\ \mathrm{s^{-1}}$.

Si le profil monte de $S_{\mathrm{pic}}$ coups au-dessus du fond au centre de la molécule, alors le temps passé sur un pixel vaut

$$\tau_a=\frac{S_{\mathrm{pic}}}{\eta_D R_f}\simeq(2{,}75\times10^{-5}\ \mathrm s)\,S_{\mathrm{pic}}.$$

Le microscope passe ce même temps sur les pixels sombres comme sur les pixels brillants. Sans temps mort de déplacement, la durée de l'image b est donc

$$\boxed{\tau_i=256^2\tau_a\simeq(1{,}80\ \mathrm s)\,S_{\mathrm{pic}}}$$

**Lecture de la figure 3.** Le profil de c donne $S_{\mathrm{pic}}\simeq250$ coups au-dessus d'un fond d'une dizaine de coups, si la durée par pixel de c est celle de b (zooms successifs d'une même zone). Alors $\tau_a\simeq7\ \mathrm{ms}$ par pixel et

$$\boxed{\tau_i\simeq1{,}8\times250\ \mathrm s\simeq4{,}5\times10^{2}\ \mathrm s\simeq7{,}5\ \mathrm{min}}$$

Le nombre de pixels et la puissance d'excitation ne fixent pas à eux seuls cette durée : elle dépend aussi du signal que l'on veut obtenir par pixel.

### Q28
> [!INDICATION]
> Quel nombre de coups intervient au numérateur ? Quel nombre de coups fluctue effectivement dans le détecteur ?

#### Solution

Le signal utile est la contribution $S_f$ de la seule molécule. Mais les arrivées de photons de fond fluctuent elles aussi. Pour le comptage de Poisson considéré, la variance est égale au nombre moyen **total** de coups. L'écart type est donc $\sqrt{S_f+S_d}$ et non $\sqrt{S_d}$.

Dans la somme sous la racine, $\eta_D\tau_a$ est commun aux deux contributions. Le facteur qui reste est la somme du taux utile $R_f$ et du taux de diffusion $\sigma_d nV I_0/(h\nu)$. On obtient

$$\boxed{\frac{S_f}{B}=\sqrt{\eta_D\tau_a}\,\frac{R_f}{\sqrt{R_f+\sigma_d nV I_0/(h\nu)}}}$$

> [!METHODE]
> Vérifier le cas d'un fond nul : le rapport doit devenir $\sqrt{S_f}$. Même un compteur sans aucun bruit instrumental présente des fluctuations dues au caractère discret des arrivées de photons.

### Q29
> [!INDICATION]
> Se demander si le diaphragme agit de la même façon sur la molécule au foyer et sur toutes les molécules du substrat.

#### Solution

Le trou est placé là où se concentre la lumière du fluorophore visé. Il peut donc en laisser passer une fraction importante tout en coupant les faisceaux décentrés ou défocalisés. Dans l'expression du fond, cela revient à réduire le volume de matrice qui contribue effectivement au comptage. **À fluorescence utile presque conservée, diminuer $S_d$ réduit l'écart type total et améliore le contraste statistique.**

Ce n'est pas l'atténuation à elle seule qui améliore le rapport : si l'on atténuait $S_f$ et $S_d$ par le même facteur inférieur à un, le rapport se dégraderait. L'intérêt du trou vient de sa **sélectivité spatiale** ; le fermer indéfiniment ne serait pas avantageux.

## Partie II — Analyse de la lumière de fluorescence

On passe de l'image d'une molécule à son mouvement. Le modèle suppose des pas indépendants, de longueur et de durée fixées. On cherche d'abord comment se répartissent les positions possibles, puis quelle distance caractéristique sépare la molécule de son point de départ.

### Q30
> [!INDICATION]
> Se placer à l'instant précédant l'arrivée. Quels sont les sites de départ possibles, et par quelle probabilité de transition pondérer chacun d'eux ?

#### Solution

Distinguons l'indice spatial $j$ et le numéro de saut $n$. Notons $p_j^n=p(x_j,t_n)$. Pour être en $j$ au temps $t_n$, il faut avoir été en $j-1$ puis sauter à droite, ou avoir été en $j+1$ puis sauter à gauche. Ces deux possibilités s'excluent. La probabilité de chacune est la probabilité d'occuper le site d'origine multipliée par celle du saut requis. D'où

$$\boxed{p_j^n=\tfrac12 p_{j-1}^{n-1}+\tfrac12 p_{j+1}^{n-1}}$$

On peut maintenant prendre $j=n$ pour retrouver exactement les arguments demandés dans la question. La relation vaut à tout site, pas seulement en $x=n a$.

### Q31
> [!INDICATION]
> Comparer deux valeurs de la fonction au même site. Une seule des deux variables du développement de Taylor doit changer.

#### Solution

À l'échelle continue, on utilise une fonction régulière sur des durées grandes devant $\tau$. En posant $t=t_{n-1}$, la valeur à l'instant suivant est $p(x_n,t+\tau)$. Le développement à position fixée donne

$$\boxed{p(x_n,t_n)=p(x_n,t_{n-1})+\tau\,\partial_t p(x_n,t_{n-1})+O(\tau^2)}$$

Si $p(x,t)$ désigne une densité de probabilité par unité de longueur, la probabilité discrète d'une cellule est proportionnelle à $a\,p(x,t)$ à l'échelle lissée. Le facteur de largeur de cellule est commun à tous les termes du bilan et ne modifie pas l'équation obtenue.

### Q32
> [!INDICATION]
> Garder maintenant la date fixe et développer autour du site central. Suivre le signe des termes d'ordre impair et d'ordre pair pour les deux déplacements.

#### Solution

Cette fois le point de développement est $(x_n,t_{n-1})$, et le déplacement spatial vaut soit $-a$, soit $+a$. En notant $p$, $\partial_xp$ et $\partial_x^2p$ les valeurs en ce point, on trouve

$$p(x_n-a,t_{n-1})=p-a\,\partial_xp+\frac{a^2}{2}\partial_x^2p+O(a^3),$$

$$p(x_n+a,t_{n-1})=p+a\,\partial_xp+\frac{a^2}{2}\partial_x^2p+O(a^3).$$

**Le terme de pente change de signe ; le terme de courbure est le même pour les deux voisins.** C'est pourquoi il faut pousser le développement spatial jusqu'au second ordre.

### Q33
> [!INDICATION]
> Remplacer les trois probabilités de Q30 par les développements appropriés. Comparer ce qui reste de part et d'autre après la moyenne sur les deux voisins.

#### Solution

Dans le membre de droite de Q30, la demi-somme fait disparaître les deux termes $\pm a\,\partial_xp$. À l'ordre retenu, elle laisse $p+(a^2/2)\partial_x^2p$. Dans le membre de gauche, à ce même point de développement, on a $p+\tau\,\partial_t p$. La variation en temps est donc déterminée par la courbure spatiale :

$$\tau\,\partial_t p\simeq\frac{a^2}{2}\partial_x^2p.$$

En passant à la limite des petits pas et des petites durées, à rapport $a^2/\tau$ fixé, on obtient

$$\boxed{\partial_t p=D\,\partial_x^2p}$$

Un maximum de probabilité de courbure négative s'abaisse localement, ce qui vérifie le signe de l'équation de diffusion.

### Q34
> [!INDICATION]
> Identifier le coefficient multiplicatif de la dérivée spatiale dans l'équation écrite avec un coefficient unitaire devant la dérivée temporelle.

#### Solution

Il faut diviser le bilan précédent par la durée d'un saut. Le coefficient de diffusion à une dimension est donc

$$\boxed{D=\frac{a^2}{2\tau}}$$

On retrouve une unité de longueur au carré par unité de temps, soit $\mathrm{m^2\,s^{-1}}$. À durée de saut fixée, doubler la longueur des sauts multiplie le coefficient de diffusion par quatre.

### Q35
> [!INDICATION]
> Écrire le déplacement final comme une somme de déplacements algébriques. Pour une moyenne, il est possible de traiter séparément chaque terme.

#### Solution

Soit $\xi_k$ le déplacement algébrique du $k$-ième saut. Sa moyenne est $(+a)/2+(-a)/2=0$. La molécule part de $O$, donc son vecteur position final est $\vec e_x\sum_{k=1}^N\xi_k$. Par linéarité de la moyenne,

$$\boxed{\left\langle\overrightarrow{OA_N}\right\rangle=\vec 0}$$

Aucune direction n'est privilégiée : il n'y a pas de vitesse de dérive. Cette moyenne vectorielle s'annule par compensation entre configurations ; la longueur du déplacement d'une molécule donnée n'est pas en général nulle.

### Q36
> [!INDICATION]
> Pour distinguer des configurations qui se compensent dans la moyenne vectorielle, développer le carré de la somme des déplacements.

> [!INDICATION]
> Traiter séparément les carrés d'un même saut et les produits de deux sauts distincts. Quelle hypothèse permet de calculer la moyenne d'un produit ?

#### Solution

Avec les variables de Q35, le déplacement quadratique moyen vaut

$$\Delta^2=\sum_{k=1}^N\langle\xi_k^2\rangle+2\sum_{k<l}\langle\xi_k\xi_l\rangle.$$

Le carré d'un saut vaut toujours $a^2$, quel que soit son signe. Pour deux sauts distincts, l'indépendance permet de factoriser la moyenne du produit. Chacun des facteurs étant nul, il n'y a pas de contribution croisée. Il reste donc $Na^2$. Au bout de $N$ sauts, le temps écoulé est $\Delta t=N\tau$. Finalement,

$$\boxed{\Delta^2=\frac{a^2}{\tau}\Delta t=2D\,\Delta t}$$

> [!PIEGE]
> C'est le **carré** du déplacement qui croît en moyenne comme le temps. La distance quadratique moyenne au sens de la racine $\sqrt{\Delta^2}$ ne croît que comme la racine du temps, contrairement à la distance parcourue à vitesse constante.

### Q37
> [!INDICATION]
> La trajectoire expérimentale est suivie dans un plan. Identifier la pente après avoir tenu compte du nombre de composantes du déplacement.

#### Solution

Le carré de la norme en deux dimensions est la somme des carrés des composantes suivant $x$ et $y$. Avec le doublement donné dans l'énoncé, la loi devient $\Delta^2=4D\,\Delta t$. La pente $\beta$ est donc $4D$ et possède déjà l'unité d'un coefficient de diffusion. On trouve

$$\boxed{D=\frac{4\times10^{-13}}{4}\ \mathrm{m^2\,s^{-1}}=1\times10^{-13}\ \mathrm{m^2\,s^{-1}}}$$

Cela représente $0{,}1\ \mu\mathrm m^2\,\mathrm s^{-1}$. La figure 6 n'est pas nécessaire au calcul puisque sa pente est explicitement fournie.

## Partie III — Exaltation du signal par un substrat métallique présentant une rugosité

On quitte la fluorescence : ici, le champ incident induit un dipôle et ce dipôle est source d'une onde diffusée. Il faut distinguer un premier effet, lié à la taille de l'objet polarisable, d'un second, lié à la fréquence de la réponse des électrons métalliques.

### III.A – Dipôle induit dans une nanoparticule métallique sphérique de taille 10 nm

### Q38
> [!INDICATION]
> Partir de la convention exacte utilisée dans la relation entre dipôle et champ. Pour trouver l'unité de $\varepsilon_0E$, penser au flux du champ électrique.

#### Solution

Le coefficient $\alpha$ mesure l'aptitude de l'objet à acquérir un moment dipolaire sous l'effet d'un champ électrique : c'est sa **polarisabilité électrique**. Dans la convention du sujet, on a isolé $\varepsilon_0$ devant le champ.

Un moment dipolaire est une charge multipliée par une distance. D'autre part, le théorème de Gauss indique que le flux de $\varepsilon_0\vec E$ a la dimension d'une charge. Ainsi $\varepsilon_0 E$ est homogène à une charge par unité de surface. Le quotient de $p$ par $\varepsilon_0 E$ est donc homogène à un **volume**. Si $d$ est la seule taille caractéristique de l'entité, l'estimation géométrique est

$$\boxed{|\alpha|\sim d^3}$$

Le facteur sans dimension peut dépendre de la forme, du matériau et de la fréquence ; il ne doit plus être supposé d'ordre un au voisinage d'une résonance.

### Q39
> [!INDICATION]
> Comparer des volumes, et non des longueurs. Distinguer la taille effectivement donnée de celle pour laquelle on ne dispose que d'une échelle moléculaire usuelle.

#### Solution

Le diamètre ou la taille caractéristique de la nanoparticule est de l'ordre de $10\ \mathrm{nm}$. Si celle de la molécule est notée $d_{\rm mol}$ dans la même convention, le rapport géométrique s'écrit

$$\boxed{\left|\frac{\alpha_2}{\alpha_1}\right|\sim 10^{-3}\left(\frac{d_{\rm mol}}{1\ \mathrm{nm}}\right)^3}$$

Ainsi, prendre pour une molécule organique une **échelle nanométrique** conduit à un rapport de l'ordre de $10^{-3}$. Ce nombre est conditionnel : la taille exacte du chromophore n'est pas indiquée. Par exemple, une échelle dix fois plus petite abaisserait le rapport d'un facteur mille. Il ne faut pas utiliser la section efficace d'absorption de Q20 comme une mesure géométrique de la molécule.

Les deux entités étant soumises au même champ, le rapport des amplitudes dipolaires est celui des modules de leurs polarisabilités. **La nanoparticule porte le dipôle le plus grand et peut donc rayonner beaucoup plus efficacement que la molécule seule.** C'est le sens de l'effet d'antenne dans le modèle. Aucune loi quantitative d'intensité Raman n'est nécessaire pour cette conclusion.

### III.B – Modèle de Drude pour les électrons métalliques de la nanoparticule

### Q40
> [!INDICATION]
> Identifier la densité de charge qui se déplace réellement. Le réseau ionique ne partage pas la vitesse de dérive des électrons.

#### Solution

Dans un volume unité, les porteurs mobiles ont une charge totale $n(-e)$. Le courant volumique est le produit de cette densité de charge par la vitesse moyenne de transport :

$$\boxed{\vec j_e=-ne\,\vec v}$$

Le sens du courant conventionnel est donc opposé à celui du déplacement des électrons.

### Q41
> [!INDICATION]
> Écrire la dynamique d'un électron avant de passer aux grandeurs complexes. Suivre le signe de la charge d'abord dans la force, puis dans le courant.

> [!INDICATION]
> La conductivité est le coefficient qui relie deux amplitudes complexes. Utiliser la définition de la pulsation plasma une fois ce coefficient isolé.

#### Solution

En négligeant la force magnétique, l'électron subit la force électrique $-e\vec E$ et le frottement $-(m/\tau)\vec v$. Son équation du mouvement est

$$m\frac{\mathrm d\vec v}{\mathrm dt}+\frac{m}{\tau}\vec v=-e\vec E.$$

Avec la dépendance $e^{i\omega t}$, dériver revient à multiplier l'amplitude complexe par $i\omega$. Il vient

$$\underline{\vec v}_0=-\frac{e}{m(\tau^{-1}+i\omega)}\underline{\vec E}_0.$$

La multiplication par $-ne$ pour obtenir le courant compense le signe moins. Le coefficient de $\underline{\vec E}_0$ dans $\underline{\vec j}_{e0}$ vaut $ne^2/[m(\tau^{-1}+i\omega)]$. Comme $ne^2/m=\varepsilon_0\omega_p^2$, la conductivité est

$$\boxed{\underline{\sigma}=\frac{\varepsilon_0\omega_p^2\tau}{1+i\omega\tau}}$$

Le temps $\tau$ demeure nécessaire tant que les pertes ne sont pas négligées.

> [!METHODE]
> Contrôle à fréquence nulle : la conductivité doit être réelle et positive. On retrouve $ne^2\tau/m$, ce qui vérifie notamment que les deux signes liés à la charge de l'électron ont bien été pris en compte.

### Q42
> [!INDICATION]
> « Grand » ne s'applique pas à un temps pris isolément. Comparer les deux termes du dénominateur de la conductivité.

> [!INDICATION]
> Pour la puissance moyenne, distinguer la composante du courant en phase avec le champ de celle qui est en quadrature.

#### Solution

La dissipation est négligeable dans le mouvement si le terme $1/\tau$ est petit devant $\omega$, soit $\omega\tau\gg1$. Au premier ordre non nul de la conductivité dans cette limite,

$$\boxed{\underline{\sigma}\simeq-i\frac{\varepsilon_0\omega_p^2}{\omega}}$$

Le courant est en quadrature avec le champ. Pour des amplitudes crêtes, la puissance moyenne reçue par unité de volume vaut

$$\left\langle\vec j_e\cdot\vec E\right\rangle=\tfrac12\operatorname{Re}(\underline{\sigma})\,|\underline{\vec E}_0|^2.$$

**Elle est nulle dans le modèle sans pertes.** L'énergie fournie durant une partie de la période est rendue pendant l'autre. Pour $\tau$ grand mais fini, la forme exacte de Q41 conserve une petite partie réelle positive ; la puissance moyenne est alors petite et non strictement nulle.

### Q43
> [!INDICATION]
> Substituer la conductivité obtenue avec la convention temporelle du sujet. Effectuer explicitement le produit des deux facteurs imaginaires avant de simplifier.

#### Solution

Dans la limite sans pertes, $i\underline{\sigma}$ vaut $+\varepsilon_0\omega_p^2/\omega$. La définition du sujet retranche le quotient de cette grandeur par $\omega\varepsilon_0$ à l'unité. La constante diélectrique relative du métal est donc

$$\boxed{\varepsilon(\omega)=1-\frac{\omega_p^2}{\omega^2}}$$

Elle est réelle dans cette approximation et peut être négative. C'est cette possibilité qui permet l'annulation du dénominateur de la polarisabilité d'une sphère.

### Q44
> [!INDICATION]
> Dans la formule de la sphère, chercher un dénominateur petit et vérifier qu'il n'est pas compensé par un numérateur également petit. Traduire ensuite la condition en pulsation.

#### Solution

Le facteur géométrique $4\pi a^3$ fixe l'échelle de volume de Q38. Le gain supplémentaire vient du quotient $(\varepsilon-1)/(\varepsilon+2)$. Lorsque $\varepsilon$ s'approche de $-2$, le dénominateur tend vers zéro alors que le numérateur tend vers $-3$. La polarisabilité devient donc très grande en module.

Avec Q43, la condition de résonance est $1-\omega_p^2/\omega^2=-2$. En retenant la pulsation positive, on obtient

$$\boxed{\omega_{\mathrm{res}}=\frac{\omega_p}{\sqrt{3}}}$$

Il s'agit de la résonance **localisée de la sphère**, et non de la pulsation plasma $\omega_p$ elle-même. La divergence résulte de l'approximation sans pertes. Dans une particule réelle la réponse est finie, et un changement de forme peut déplacer la résonance : une particule allongée peut ainsi répondre fortement à une autre longueur d'onde que la sphère.

## Bilan

- **Conjugaison optique.** Identifier le point origine de chaque distance avant d'utiliser Newton. Le réglage de l'instrument se calcule en remontant depuis l'image que doit voir l'œil.
- **Détection individuelle.** Le trou confocal sélectionne une position ; le dichroïque sélectionne une bande spectrale. Pour le comptage, passer du taux émis au taux détecté, puis seulement au nombre de coups.
- **Saturation et échelles expérimentales.** Un taux maximal n'est pas un rendement : le premier a une unité, le second est une probabilité. Une intensité élevée n'implique pas une grande puissance si le foyer est petit. Une image d'une molécule ponctuelle renseigne sur la largeur optique du foyer, non sur la taille de la molécule.
- **Diffusion et réponse du métal.** Pour des pas indépendants, les moyennes des déplacements s'annulent mais les variances s'ajoutent. Pour le métal, la partie réelle de la conductivité commande la dissipation ; la résonance de la particule se lit dans le dénominateur de sa polarisabilité.
