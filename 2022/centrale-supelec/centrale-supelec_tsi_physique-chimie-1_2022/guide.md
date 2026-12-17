# Centrale-Supélec TSI — Physique-chimie 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/699cacfc6c8ffa7fbd908b169eaa02759aa96051#diff-3c94877228f79154034f9d063e277a030b981580e0b148918c84116b85fc3137) |

## Présentation du sujet

Comment passe-t-on de la chaleur libérée dans un petit réacteur au travail d'un piston, puis à une puissance électrique ? Le sujet traite cette chaîne en quatre parties. Chacune peut être commencée sans avoir achevé la précédente.

| Partie | Questions | Outils principaux |
|---|---|---|
| I. Cœur du réacteur | Q1–Q14 | Bilan local d'énergie, loi de Fourier, condition à la limite, estimation d'une autonomie |
| II. Chimie du sodium | Q15–Q29 | Configuration électronique, stœchiométrie, loi de Hess, potentiels standard, solubilité, électrolyse |
| III. Moteur Stirling | Q30–Q40 | Aire d'un cycle, premier principe, gaz parfait, régénération, rendement de Carnot |
| IV. Génératrice linéaire | Q41–Q53 | Loi de Lenz, induction, dynamique, équation du premier ordre, bilan de puissance |

**Organisation possible des 4 heures, calculatrice autorisée :** 55 minutes pour I, 45 pour II, 65 pour III et 55 pour IV, ce qui laisse 20 minutes pour la lecture et les vérifications. Q15–Q20 et Q26–Q29 sont des questions de cours accessibles. Les calculs de Q33–Q36 sont courts si l'on note d'abord le sens de chaque transformation. Garder du temps pour Q14, Q37 et Q53 : la difficulté y est de choisir ce que l'on compte comme réserve, comme apport ou comme perte.

Chercher chaque réponse avant d'ouvrir les indications. En Q31, le travail se mesure sur la figure B. En Q32, le tracé se déduit des transformations du cycle idéal.

## Partie I — Le cœur du réacteur

Le cœur produit de la chaleur dans son volume mais l'évacue par une surface. Le bilan sur une couronne relie ces deux grandeurs ; la loi de Fourier permet ensuite de remonter du flux à la température.

### I.A — Présentation du dispositif

### Q1
> [!INDICATION]
> Suivre la vapeur dans une centrale terrestre jusqu'à sa sortie de la turbine. Quelle opération faut-il effectuer avant de renvoyer l'eau dans le circuit ?

#### Solution
Après la détente, la vapeur doit être condensée : il faut donc une source froide capable d'absorber durablement un débit de chaleur important. Les centrales terrestres utilisent souvent pour cela de grandes quantités d'eau, par exemple via un fleuve ou un circuit avec tour de refroidissement.

Même si Mars est froide, elle ne fournit pas de grande réserve superficielle d'eau liquide directement disponible ; son atmosphère est de plus trop ténue pour assurer aisément le même refroidissement convectif. **On ne peut donc pas reprendre tel quel le dispositif terrestre.** Cela n'interdit ni la fission ni l'emploi d'un fluide dans un circuit fermé adapté aux conditions martiennes.

> [!PIEGE]
> Une source froide n'est pas seulement un milieu de basse température : il faut aussi pouvoir lui transférer la puissance à évacuer. L'absence de dioxygène respirable n'est pas un obstacle à la fission.

### Q2
> [!INDICATION]
> À quelle portion du matériau se rapporte la masse de 28 kg ? En déduire le volume sur lequel répartir la puissance.

#### Solution
L'énoncé donne la masse **d'uranium**, et non la masse totale de l'alliage. Dans le modèle, on utilise donc directement

$$V_{\mathrm U}=\frac{m}{\rho}$$

soit environ $1{,}47\times10^{-3}\ \mathrm{m^3}$. La production par unité de volume est alors

$$\boxed{P_v=\frac{P}{V_{\mathrm U}}=\frac{\rho P}{m}}$$

Le calcul, avec $4{,}0\times10^3\ \mathrm W$ pour la puissance et $19{,}1\times10^3\ \mathrm{kg\,m^{-3}}$ pour la masse volumique, donne **$2{,}7\times10^6\ \mathrm{W\,m^{-3}}$**. Il n'y a pas à multiplier les 28 kg par la fraction massique d'uranium dans l'alliage.

### I.B — La température du cœur

### Q3
> [!INDICATION]
> Dessiner deux surfaces cylindriques de rayons voisins. Une flèche vers les rayons croissants entre-t-elle ou sort-elle du système sur chacune de ces surfaces ?

#### Solution
Le système est la matière comprise entre $r$ et $r+\mathrm dr$. Le flux $\Phi$ est orienté suivant les rayons croissants **sur les deux surfaces**. La même orientation correspond donc à deux rôles différents :

| Terme du bilan | Interprétation pendant $\mathrm dt$ |
|---|---|
| $\mathrm dH$ | Variation de l'enthalpie stockée dans le système |
| $+\Phi(r)\,\mathrm dt$ | Énergie entrant dans la couronne à travers le cylindre intérieur |
| $-\Phi(r+\mathrm dr)\,\mathrm dt$ | Opposé de l'énergie quittant la couronne à travers le cylindre extérieur |
| $+P_v\,2\pi rh\,\mathrm dr\,\mathrm dt$ | Énergie libérée par les réactions dans le volume de la couronne |

Le volume élémentaire est la surface latérale $2\pi rh$ multipliée par l'épaisseur $\mathrm dr$, au premier ordre. Chaque terme du bilan est une énergie en joules ; $\Phi$ seul est une puissance.

### Q4
> [!INDICATION]
> Que devient le stockage en régime stationnaire ? Comparer ensuite les deux flux sur une épaisseur de plus en plus petite.

#### Solution
L'enthalpie de la couronne ne change plus avec le temps. Après division du bilan par $\mathrm dt$, la puissance sortante excède la puissance entrante de la puissance produite :

$$\Phi(r+\mathrm dr)-\Phi(r)=P_v\,2\pi rh\,\mathrm dr$$

Cette égalité est écrite au premier ordre en $\mathrm dr$. Son membre de gauche est alors $\Phi'(r)\,\mathrm dr$, d'où

$$\boxed{\Phi'(r)=2\pi hP_v r}$$

**Stationnaire ne signifie pas que le flux est constant en $r$** : plus la surface de sortie est éloignée de l'axe, plus elle recueille de chaleur produite dans l'uranium.

### Q5
> [!INDICATION]
> Identifier la variable d'intégration. La valeur du flux sur le bord intérieur a-t-elle déjà été utilisée ?

#### Solution
$P_v$ est uniforme et $h$ est fixé. Une primitive de $2\pi hP_v r$ par rapport à $r$ donne

$$\boxed{\Phi(r)=\pi hP_v r^2+A}$$

À ce stade, rien dans l'intégration ne fixe $A$. Le domaine où l'équation est valable commence à $R_1$, pas à l'axe : on ne doit pas prolonger la loi de production de l'uranium jusqu'à $r=0$.

### Q6
> [!INDICATION]
> Distinguer la loi locale, en un point du matériau, de la puissance qui traverse toute une surface.

#### Solution
La grandeur locale est la densité de flux thermique $\vec j_{\mathrm{th}}$, en $\mathrm{W\,m^{-2}}$. Pour la conduction dans le milieu isotrope considéré :

$$\boxed{\vec j_{\mathrm{th}}=-\lambda\,\overrightarrow{\mathrm{grad}}\,T}$$

Le gradient pointe vers les températures croissantes. Le signe moins exprime un transfert spontané par conduction du plus chaud vers le plus froid. C'est à la question suivante que la surface du cylindre intervient.

### Q7
> [!INDICATION]
> Utiliser successivement les invariances, la loi de Fourier et la définition du flux d'un champ de vecteurs.

#### Solution
Les dérivées de $T$ suivant l'angle et suivant l'axe sont nulles. Le gradient est donc $T'(r)\vec e_r$. À rayon fixé, la composante radiale de $\vec j_{\mathrm{th}}$ est partout la même sur la paroi latérale $S_r$. On obtient

$$\Phi(r)=\int_{S_r}\vec j_{\mathrm{th}}\cdot\vec e_r\,\mathrm dS$$

soit

$$\boxed{\Phi(r)=-\lambda\,2\pi rh\,T'(r)}$$

> [!PIEGE]
> La surface traversée est la paroi latérale. Employer $\pi r^2$ reviendrait à calculer un flux à travers un disque perpendiculaire à l'axe, alors que la conduction est radiale.

### Q8
> [!INDICATION]
> Q5 et Q7 donnent la même puissance. Éliminer cette puissance pour former une équation sur le gradient.

> [!INDICATION]
> Après division par la surface cylindrique, repérer un terme proportionnel au rayon et un terme inversement proportionnel au rayon.

#### Solution
L'égalité des expressions du flux s'écrit

$$-2\pi rh\lambda\,T'(r)=\pi hP_v r^2+A$$

En isolant la dérivée :

$$T'(r)=-\frac{P_v r}{2\lambda}-\frac{A}{2\pi h\lambda r}$$

Le premier terme s'intègre en une fonction quadratique, le second en un logarithme. Pour une longueur de référence fixe $r_*$, on a donc

$$T(r)=-\frac{P_v}{4\lambda}r^2-\frac{A}{2\pi h\lambda}\ln\!\left(\frac r{r_*}\right)+B_*$$

Le choix de $r_*$ ne change qu'une constante additive. Avec l'écriture abrégée de l'énoncé, cela donne bien

$$\boxed{T(r)=-\frac{A}{2\pi h\lambda}\ln r-\frac{P_v}{4\lambda}r^2+B}$$

### Q9
> [!INDICATION]
> Changer de système : au lieu de la couronne d'uranium, prendre le cylindre central de carbure de bore. Recenser ses sources et ses surfaces d'échange dans le modèle.

#### Solution
La barre centrale est traitée comme un milieu sans production thermique ; en particulier, le modèle ne compte pas de chauffage par absorption de neutrons. Il n'y a pas non plus de transfert axial, par invariance. Pour un tronçon de barre de hauteur $h$, **le seul échange possible est donc celui de la surface latérale de rayon $R_1$**.

En régime permanent, l'énergie du tronçon ne varie pas. Son bilan impose $\Phi(R_1)=0$. Par continuité du flux à l'interface, c'est aussi la valeur à imposer du côté de l'uranium. En l'appliquant à Q5 :

$$\boxed{A=-\pi hP_v R_1^2}$$

> [!METHODE]
> Un flux nul sur une interface ne suppose pas nécessairement un isolant. Ici, il se déduit d'un bilan sur le matériau situé de l'autre côté : sans source, sans stockage et sans autre sortie, ce matériau ne peut accepter un apport permanent de chaleur.

### Q10
> [!INDICATION]
> Il est inutile de calculer la constante additive de température. Intégrer directement le gradient entre les deux parois.

#### Solution
Avec la constante de Q9, on a $\Phi(r)=\pi hP_v(r^2-R_1^2)$. En divisant par le facteur de Fourier avec son signe :

$$T'(r)=\frac{P_v}{2\lambda}\left(\frac{R_1^2}{r}-r\right)$$

On cherche la température **intérieure moins extérieure** : intégrons donc de $R_2$ à $R_1$. Le terme en $1/r$ fait intervenir le logarithme d'un rapport de longueurs :

$$T(R_1)-T(R_2)=\frac{P_v}{2\lambda}\left[R_1^2\ln\!\left(\frac{R_1}{R_2}\right)-\frac{R_1^2-R_2^2}{2}\right]$$

Finalement,

$$\boxed{T(R_1)=T(R_2)+\frac{P_v}{4\lambda}\left[R_2^2-R_1^2-2R_1^2\ln\!\left(\frac{R_2}{R_1}\right)\right]}$$

Contrôle de signe : pour $r>R_1$, le gradient trouvé est négatif. La température doit donc être **plus élevée sur la paroi intérieure**.

### Q11
> [!INDICATION]
> Vérifier l'unité du crochet de Q10 avant de remplacer les rayons. Faut-il une température absolue pour ajouter un écart de température ?

#### Solution
Avec $R_1=0{,}10\ \mathrm m$ et $R_2=0{,}20\ \mathrm m$, le rapport dans le logarithme vaut 2. L'écart de température est

$$\Delta T=\frac{2{,}7\times10^6}{4\times27{,}6}\left[(0{,}20)^2-(0{,}10)^2-2(0{,}10)^2\ln 2\right]\ \mathrm K$$

On trouve $\Delta T\simeq395\ \mathrm K$. Un écart de 395 K est aussi une hausse de 395 degrés Celsius. À partir des $800\ {}^\circ\mathrm C$ de la surface extérieure :

$$\boxed{T(R_1)\simeq1\,195\ {}^\circ\mathrm C}$$

Le résultat à retenir, compte tenu de la précision de $P_v$, est d'environ $1{,}2\times10^3\ {}^\circ\mathrm C$.

### Q12
> [!INDICATION]
> Reprendre le raisonnement de Q9, non plus sur toute la barre, mais sur une partie coaxiale de rayon quelconque.

#### Solution
Un cylindre intérieur à la barre ne contient lui non plus aucune source de chaleur. À l'état permanent et sans transfert par les bases, aucun flux net ne traverse sa surface latérale. Le transfert étant radial et de même densité sur toute cette surface, la densité de flux y est nulle.

L'argument vaut à chaque rayon de la barre. Sa conductivité étant non nulle, la loi de Fourier impose **un gradient nul, donc une température uniforme**. En contact thermique parfait avec l'uranium, la barre est partout à la température de l'interface $T(R_1)$. Il n'est pas nécessaire de connaître la valeur numérique de sa conductivité.

### Q13
> [!INDICATION]
> Comparer des températures concernant le même matériau. Quelle hypothèse cette comparaison teste-t-elle réellement ?

#### Solution
Le calcul conduit, pour tout le carbure de bore, à environ $1\,195\ {}^\circ\mathrm C$. Sa fusion interviendrait vers $2\,350\ {}^\circ\mathrm C$. **Le modèle ne prévoit donc pas de fusion de la barre** ; l'écart est supérieur à mille degrés. Cela contrôle sa compatibilité avec un état solide, mais pas, par exemple, la tenue mécanique de l'assemblage ni l'exactitude des pertes thermiques négligées.

### I.C — Durée de vie du réacteur

### Q14
> [!INDICATION]
> Remonter de l'énergie par fission à l'énergie totale. Quelle fraction de la masse indiquée faut-il compter ?

> [!INDICATION]
> Construire la chaîne « masse fissile → nombre de noyaux → énergie thermique → durée ». Employer la puissance qui correspond à cette forme d'énergie.

#### Solution
La fraction de 20 % porte sur la masse d'uranium. On dispose donc de $0{,}20\times28=5{,}6\ \mathrm{kg}$ d'uranium 235. Le nombre de noyaux susceptibles de libérer l'énergie indiquée est

$$N_{235}=\frac{0{,}20m}{M}\mathcal N_A$$

Avec la masse molaire en kilogrammes par mole, cela représente environ $23{,}8\ \mathrm{mol}$, soit $1{,}43\times10^{25}$ noyaux. Chaque fission fournit, avec les données du sujet,

$$\varepsilon=200\times10^6\times1{,}6\times10^{-19}\ \mathrm J$$

soit $3{,}2\times10^{-11}\ \mathrm J$. Supposons que chaque noyau compté finisse par subir la fission. La réserve d'énergie est alors $N_{235}\varepsilon\simeq4{,}6\times10^{14}\ \mathrm J$. Sa consommation à la puissance thermique constante de $4\ \mathrm{kW}$ durerait

$$t_{\mathrm{id}}=\frac{N_{235}\varepsilon}{P}$$

soit environ $1{,}15\times10^{11}\ \mathrm s$, ou **$3{,}6\times10^3$ ans**. Cette durée est très supérieure aux quelques centaines de jours envisagés pour une mission. Ce n'est pas une prévision de durée de service : rien n'assure l'utilisation intégrale du stock fissile à cette puissance, ni une durée de vie comparable des autres composants.

> [!METHODE]
> Pour estimer une autonomie, diviser une réserve par un débit de même nature. Diviser ici des joules thermiques par la puissance électrique obtenue en sortie surestimerait la durée.

## Partie II — Quelques aspects de la chimie du sodium

On passe du sodium comme atome au sodium comme ion ou métal. Avant chaque bilan, préciser les espèces et les phases : l'eau liquide de Q20, la solution aqueuse de Q27 et le bain de sel fondu de Q28 ne jouent pas le même rôle.

### II.A — L'élément sodium

### Q15
> [!INDICATION]
> Que comptent respectivement l'indice inférieur et l'indice supérieur de la notation d'un noyau ?

#### Solution
L'indice inférieur $Z=11$ compte les protons. L'indice supérieur $A=23$ compte l'ensemble des nucléons, donc le nombre de neutrons est $A-Z=12$. Enfin, l'atome est neutre : sa charge électronique doit compenser celle des 11 protons. **Bilan : 12 neutrons, 11 protons, 11 électrons.**

### Q16
> [!INDICATION]
> Placer les électrons dans les sous-couches accessibles par énergie croissante, en respectant leurs capacités.

#### Solution
Les sous-couches $1s$ et $2s$ accueillent chacune deux électrons ; la sous-couche $2p$ en accueille six. Dix électrons sont alors placés. Le onzième occupe $3s$, d'où la configuration fondamentale

$$\boxed{1s^2\,2s^2\,2p^6\,3s^1}$$

La somme des exposants permet de vérifier qu'il s'agit bien de l'atome neutre.

### Q17
> [!INDICATION]
> Pour la période, examiner le nombre quantique principal maximal. Pour la colonne, examiner la configuration de valence.

#### Solution
Le dernier électron occupe une orbitale de nombre quantique principal 3 : **le sodium est en troisième période**. Sa sous-couche externe est de type $s$ et contient un seul électron. Pour cet élément du bloc $s$, cela correspond à la **première colonne, groupe 1**.

### Q18
> [!INDICATION]
> Relier la colonne du sodium à la stabilité de l'électron de valence dans une transformation chimique.

#### Solution
Le sodium appartient à la famille des **métaux alcalins**. Ils peuvent céder leur unique électron de valence et sont donc de **bons réducteurs**. Leur réaction avec l'eau fournit un exemple de ce comportement.

### Q19
> [!INDICATION]
> Chercher quel transfert électronique simple donne à l'ion une couche externe saturée.

#### Solution
La perte de l'électron $3s$ laisse dix électrons dans la configuration $1s^2\,2s^2\,2p^6$, celle du néon. Le noyau possède toujours onze protons : la charge totale est donc $+e$. L'ion monoatomique formé est **$\mathrm{Na^+}$**.

### II.B — La réaction du sodium avec l'eau

### Q20
> [!INDICATION]
> Équilibrer le sodium et l'oxygène, puis vérifier le nombre d'atomes d'hydrogène en tenant compte de la molécule diatomique produite.

#### Solution
À chaque ion sodium formé correspond un ion hydroxyde, puisque les réactifs sont neutres. Avec deux atomes de sodium et deux molécules d'eau, il reste deux atomes d'hydrogène pour former une molécule de gaz :

$$\boxed{2\,\mathrm{Na}_{(s)}+2\,\mathrm{H_2O}_{(l)}\longrightarrow 2\,\mathrm{Na}^{+}_{(aq)}+2\,\mathrm{HO}^{-}_{(aq)}+\mathrm{H_2}_{(g)}}$$

La charge du membre de droite est bien nulle. Les coefficients choisis ici fixent l'enthalpie molaire de réaction à annoncer en Q21.

### Q21
> [!INDICATION]
> Utiliser les enthalpies de formation avec des coefficients stœchiométriques algébriques. Pourquoi certaines espèces ne figurent-elles pas dans le tableau ?

#### Solution
La loi de Hess s'écrit $\Delta_rH^\circ=\sum_i\nu_i\Delta_fH_i^\circ$, avec $\nu_i>0$ pour les produits. L'enthalpie standard de formation d'un corps simple dans son état de référence est nulle : c'est le cas du sodium solide et du dihydrogène gazeux à 293 K.

Pour deux moles de sodium dans l'équation-bilan, il reste

$$\Delta_rH^\circ=2\Delta_fH^\circ(\mathrm{Na^+}_{(aq)})+2\Delta_fH^\circ(\mathrm{HO^-}_{(aq)})-2\Delta_fH^\circ(\mathrm{H_2O}_{(l)})$$

En insérant les données :

$$\boxed{\Delta_rH^\circ=2[-239{,}7-229{,}9+285{,}8]\ \mathrm{kJ\,mol^{-1}}}$$

Le résultat est **$-367{,}6\ \mathrm{kJ\,mol^{-1}}$ d'avancement** : la réaction est exothermique. Si l'on écrivait l'équation pour une seule mole de sodium avec un demi-dihydrogène, on trouverait $-183{,}8\ \mathrm{kJ\,mol^{-1}}$ pour cette autre écriture.

### Q22
> [!INDICATION]
> Tenir compte de l'état physique du produit et choisir des coefficients qui permettront de compter facilement les électrons à la question suivante.

#### Solution
Une molécule de dioxygène apporte deux atomes d'oxygène ; on peut donc former deux molécules d'eau en apportant quatre atomes d'hydrogène. L'équation choisie est

$$\boxed{2\,\mathrm{H_2}_{(g)}+\mathrm{O_2}_{(g)}\longrightarrow 2\,\mathrm{H_2O}_{(l)}}$$

### Q23
> [!INDICATION]
> Écrire les deux demi-équations avec la même convention pour les ions hydrogène. Combien d'électrons s'éliminent pour l'équation de Q22 ?

> [!INDICATION]
> À l'équilibre, les deux couples ont le même potentiel. Soustraire les lois de Nernst et reconnaître le quotient de la réaction globale.

#### Solution
En écriture acide, l'oxydation de deux molécules de dihydrogène libère quatre électrons :

$$2\,\mathrm{H_2}\longrightarrow 4\,\mathrm{H^+}+4e^-$$

La réduction correspondante est

$$\mathrm{O_2}+4\,\mathrm{H^+}+4e^-\longrightarrow 2\,\mathrm{H_2O}$$

Leur somme redonne Q22. Notons $\Delta E^\circ$ le potentiel standard du couple du dioxygène moins celui du couple du dihydrogène, avec les valeurs du tableau. En soustrayant dans cet ordre les relations de Nernst, les termes en activité de $\mathrm{H^+}$ s'éliminent. Pour le quotient $Q_r=a_{\mathrm{H_2O}}^2/(a_{\mathrm{H_2}}^2 a_{\mathrm{O_2}})$, il reste

$$E_{\mathrm{O_2/H_2O}}-E_{\mathrm{H_2O/H_2}}=\Delta E^\circ-\frac{RT}{4\mathcal F}\ln Q_r$$

À l'équilibre, le membre de gauche est nul et $Q_r=K^\circ$. Il vient

$$\boxed{K^\circ=\exp\!\left[\frac{4\mathcal F}{RT}\left(E^\circ(\mathrm{O_2/H_2O})-E^\circ(\mathrm{H_2O/H_2})\right)\right]}$$

La différence des potentiels standard vaut $1{,}23\ \mathrm V$. L'approximation de l'annexe donne $\log_{10}K^\circ\simeq4\times1{,}23/0{,}06=82$. Avec cette approximation, **$K^\circ\simeq10^{82}$**, sans unité : l'équilibre est extrêmement déplacé vers l'eau.

> [!PIEGE]
> Une constante d'équilibre se rapporte à une équation précise. Pour la formation d'une seule mole d'eau, tous les coefficients seraient divisés par deux, et la constante serait la racine carrée de celle obtenue ici, soit environ $10^{41}$ avec le même arrondi.

### Q24
> [!INDICATION]
> Identifier la réaction à laquelle se rapporte la constante de Q23. Quel signe suffit-il de connaître pour appliquer la relation de Van't Hoff ?

#### Solution
Il s'agit de former deux moles d'eau liquide à partir des corps simples, et non de faire réagir le sodium avec l'eau. L'enthalpie standard de cette réaction est

$$\Delta_rH^\circ=2\Delta_fH^\circ(\mathrm{H_2O}_{(l)})$$

Elle vaut $-571{,}6\ \mathrm{kJ\,mol^{-1}}$ à 293 K. Le dénominateur $RT^2$ dans la relation de Van't Hoff est positif. Ainsi $\ln K^\circ$ décroît avec $T$, et **$K^\circ$ décroît également**, dans le domaine où la réaction est exothermique avec les phases considérées. Ce résultat concerne l'équilibre, pas la vitesse de réaction.

### II.C — Le sodium dans des cristaux ioniques

### Q25
> [!INDICATION]
> Distinguer un site intérieur d'un site partagé entre plusieurs mailles. Quel contrôle indépendant fournit la charge des deux espèces indiquées en légende ?

#### Solution
Sur une figure de maille cubique, on compte séparément chaque espèce. Un ion au sommet appartient à huit mailles, un ion d'arête à quatre, un ion de face à deux et un ion intérieur à une seule. On réduit ensuite le rapport des deux effectifs à ses plus petits entiers.

Sur la figure 6, les ions oxyde occupent les huit sommets et les six centres de faces. Leur nombre par maille est

$$N_{\mathrm{O^{2-}}}=8\times\frac18+6\times\frac12=4$$

Les huit ions sodium sont tous à l'intérieur de la maille, donc $N_{\mathrm{Na^+}}=8$. Le rapport sodium sur oxyde vaut $8/4=2$. **La formule de l'oxyde est donc $\mathrm{Na_2O}$.** On retrouve bien la neutralité électrique avec deux ions de charge $+e$ pour un ion de charge $-2e$.

### Q26
> [!INDICATION]
> Chercher le nom usuel du chlorure de sodium dans l'alimentation.

#### Solution
NaCl est le **sel de table**. Son utilisation courante est l'assaisonnement des aliments ; il sert aussi à leur conservation par salage.

### Q27
> [!INDICATION]
> Tester l'état final hypothétique où tout le solide a disparu. Quelle comparaison permet de savoir si cet état est compatible avec la solubilité ?

#### Solution
Une mole de NaCl libère une mole de chaque ion. Si elle se dissout entièrement, en négligeant la variation de volume, chaque concentration est de l'ordre de $1\ \mathrm{mol\,L^{-1}}$. Pour la réaction de dissolution, le produit ionique vaut, dans l'approximation des solutions idéales,

$$Q_s=\frac{[\mathrm{Na^+}]}{c^\circ}\,\frac{[\mathrm{Cl^-}]}{c^\circ}$$

Il serait donc voisin de 1. Or la saturation correspond à $K_s=33$ : même après dissolution complète, on reste en dessous du seuil. **La mole ajoutée se dissout intégralement.**

> [!PIEGE]
> L'égalité $Q_s=K_s$ caractérise la saturation. Il ne faut pas l'imposer si, faute de solide en quantité suffisante, la solution finale est non saturée.

### II.D — Fabrication industrielle du sodium liquide

### Q28
> [!INDICATION]
> Le bain est un sel fondu, pas une solution aqueuse. Partir de l'espèce contenant le sodium et équilibrer sa charge.

#### Solution
Le cation sodium devient un atome neutre en captant un électron. Le métal est liquide dans les conditions indiquées :

$$\boxed{\mathrm{Na}^{+}_{(\mathrm{bain})}+e^-\longrightarrow\mathrm{Na}_{(l)}}$$

Le gain d'électron est une **réduction**, qui se produit à la **cathode**. On ne fait pas intervenir de réaction de l'eau puisque l'électrolyte n'est pas aqueux.

### Q29
> [!INDICATION]
> À l'autre électrode, quelle espèce du sel peut céder des électrons ? Vérifier la forme moléculaire du corps simple obtenu.

#### Solution
Deux ions chlorure forment une molécule de dichlore en cédant deux électrons :

$$\boxed{2\,\mathrm{Cl}^{-}_{(\mathrm{bain})}\longrightarrow \mathrm{Cl_2}_{(g)}+2e^-}$$

Les électrons sont du côté des produits : c'est une **oxydation à l'anode**. Le gaz verdâtre est **$\mathrm{Cl_2}$**. L'équation d'anode libère autant d'électrons qu'en consomment deux fois l'équation de cathode de Q28.

## Partie III — Le moteur Stirling

On étudie d'abord un travail lu dans le plan $(V,p)$, puis un travail calculé pour un cycle idéal. Pour les bilans du gaz, la convention est $\Delta U=W+Q$ : $W$ et $Q$ sont positifs lorsqu'ils sont reçus. Pour le rendement, on veut au contraire le travail **fourni** à l'extérieur.

### III.A — Description du moteur

### Q30
> [!INDICATION]
Lire le sens des flèches sur la figure B. Quelle branche correspond à une augmentation du volume ?

#### Solution
Pendant la détente, la force exercée par le gaz sur le piston fournit le travail élémentaire $p\,\mathrm dV>0$. Pendant la compression, $\mathrm dV<0$ et cette contribution au travail fourni est négative. La flèche de la branche haute pointe vers les volumes croissants et celle de la branche basse vers les volumes décroissants.

La boucle correspond donc à une détente sur la branche haute vers la droite et à un retour sur la branche basse vers la gauche : c'est le **sens horaire**. L'aire algébrique $\oint p\,\mathrm dV$ est positive. **Le gaz fournit plus de travail en détente qu'il n'en reçoit en compression : le cycle est moteur.**

### Q31
> [!INDICATION]
> Quel est le sens physique de l'aire intérieure de la boucle ? Calculer ce que vaut un petit carreau avec les deux facteurs d'échelle de la figure B.

> [!INDICATION]
> Découper l'intérieur de la boucle en bandes verticales d'un carreau de large. Quelle différence de pression faut-il lire au milieu de chaque bande ?

#### Solution
En prenant à chaque abscisse la pression sur la branche de détente moins celle sur la branche de compression, on calcule le travail net et non le seul travail de détente :

$$W_{\mathrm{fourni}}=\int_{V_{\min}}^{V_{\max}}\!\big[p_{\text{détente}}(V)-p_{\text{compression}}(V)\big]\,\mathrm dV$$

Un petit carreau de la figure B représente $10^{-4}\ \mathrm{m^3}$ en abscisse et $10^5\ \mathrm{Pa}$ en ordonnée. Son aire correspond donc à $10\ \mathrm J$. En comptant les carreaux entiers et en estimant les fractions de carreaux au bord de la boucle, on obtient l'équivalent d'environ 13,5 carreaux.

$$\boxed{W_{\mathrm{fourni}}\simeq13{,}5\times10\ \mathrm J=135\ \mathrm J}$$

On peut aussi sommer les aires de six bandes verticales d'un carreau de large. En lisant la hauteur au milieu de chaque bande, on obtient

$$W_{\mathrm{fourni}}\simeq(1{,}6+2{,}5+2{,}8+2{,}8+2{,}5+1{,}6)\times10\ \mathrm J$$

Cette méthode donne environ $138\ \mathrm J$, en accord avec le comptage direct.

### III.B — Modélisation du cycle

### Q32
> [!INDICATION]
> Placer d'abord les deux volumes extrêmes. À volume fixé, lequel des deux états, froid ou chaud, a la plus grande pression ?

#### Solution
L'équation d'état $p=nRT/V$ donne deux hyperboles décroissantes. À chaque volume, celle de température $T_3$ est au-dessus de celle de température $T_1$. Les isochores sont des verticales. Voici la construction à reporter sur les axes de la figure B :

| Trajet | Départ et arrivée | Tracé et sens |
|---|---|---|
| $1\to2$ | $(V_1,nRT_1/V_1)$ vers $(V_2,nRT_1/V_2)$ | Hyperbole froide, vers la gauche et le haut |
| $2\to3$ | À $V_2$, de $nRT_1/V_2$ à $nRT_3/V_2$ | Verticale vers le haut |
| $3\to4$ | $(V_2,nRT_3/V_2)$ vers $(V_1,nRT_3/V_1)$ | Hyperbole chaude, vers la droite et le bas |
| $4\to1$ | À $V_1$, de $nRT_3/V_1$ à $nRT_1/V_1$ | Verticale vers le bas |

Sur la figure B, les verticales passent par $V_2\simeq2{,}2\times10^{-3}\ \mathrm{m^3}$ et $V_1\simeq2{,}8\times10^{-3}\ \mathrm{m^3}$. L'allure du cycle est donnée ci-dessous, sans échelle.

```text
p
↑
│   3 ●╲
│     ↑ ╲
│     │  ╲____ → ____● 4
│     │              ↓
│   2 ●╲             │
│       ╲_____ ← ____● 1
└─────┴──────────────┴──→ V
      V₂             V₁
```

Le cycle est fermé et horaire. Les coins correspondent au changement de nature de la transformation ; il ne s'agit pas de décalquer la boucle expérimentale arrondie.

### Q33
> [!INDICATION]
> Pour le travail reçu lors d'une évolution réversible, intégrer avec les volumes dans l'ordre du trajet. Quelle grandeur du gaz parfait ne change pas sur une isotherme ?

#### Solution
La compression va du grand volume $V_1$ au petit volume $V_2$. La pression extérieure peut être remplacée par celle du gaz dans l'expression du travail, car la compression est réversible :

$$W_{12}=-nRT_1\int_{V_1}^{V_2}\frac{\mathrm dV}{V}$$

Le logarithme de la borne finale sur la borne initiale vaut $-\ln r$. Le travail **reçu** est donc

$$\boxed{W_{12}=nRT_1\ln r>0}$$

Pour un gaz parfait, l'énergie interne ne dépend que de la température. Ici $\Delta U_{12}=0$ ; toute l'énergie reçue par travail doit être cédée sous forme thermique :

$$\boxed{Q_{12}=-nRT_1\ln r<0}$$

### Q34
> [!INDICATION]
> Sur une isochore, examiner le déplacement du piston avant de calculer la variation d'énergie interne.

#### Solution
Le volume ne varie pas, donc les forces de pression n'effectuent aucun travail. C'est alors la chaleur seule qui augmente l'énergie interne du gaz. La capacité $C_V$ fournie dans le sujet est déjà celle des **$n$ moles**. On en déduit

$$\boxed{Q_{23}=C_V(T_3-T_1)=\frac{nR}{\gamma-1}(T_3-T_1)}$$

Ce transfert est **positif** : le gaz passe de la température froide à la température chaude.

### Q35
> [!INDICATION]
> Reprendre le calcul de compression en changeant à la fois la température et les bornes en volume.

#### Solution
Le gaz se détend cette fois de $V_2$ à $V_1$ à température constante $T_3$. En convention reçue :

$$W_{34}=-nRT_3\int_{V_2}^{V_1}\frac{\mathrm dV}{V}$$

Comme $r>1$, le résultat est négatif :

$$\boxed{W_{34}=-nRT_3\ln r<0}$$

Le gaz fournit du travail mais ne se refroidit pas : la source chaude doit compenser cette dépense. L'énergie interne restant constante,

$$\boxed{Q_{34}=nRT_3\ln r>0}$$

En valeur absolue, le travail de détente dépasse celui de compression parce que le facteur de température est $T_3$ au lieu de $T_1$.

### Q36
> [!INDICATION]
> Comparer les températures initiale et finale avec celles de l'autre isochore. La capacité thermique utilisée a-t-elle changé ?

#### Solution
Ici encore le travail est nul. L'état initial est chaud et l'état final froid, d'où

$$\boxed{Q_{41}=\frac{nR}{\gamma-1}(T_1-T_3)<0}$$

On vérifie **$Q_{41}=-Q_{23}$**. Le gaz doit céder exactement l'énergie qu'il avait emmagasinée lors de son échauffement isochore. Cette égalité expliquera l'intérêt du régénérateur.

### III.C — Rendement du moteur

### Q37
> [!INDICATION]
> Faire deux inventaires distincts : le travail net utile sur un tour, puis les chaleurs positives qu'il faut apporter au gaz en l'absence de récupération.

> [!INDICATION]
> Une chaleur rejetée au refroidisseur est-elle à soustraire de la dépense de la source chaude ?

#### Solution
Le travail utile est l'opposé de la somme des travaux reçus sur les quatre branches. Seules les deux isothermes y contribuent :

$$W_{\mathrm{utile}}=nR(T_3-T_1)\ln r$$

Sans régénérateur, l'extérieur doit apporter la chaleur de l'échauffement isochore **et** celle de la détente isotherme. Sa dépense thermique est donc

$$Q_{\mathrm{apport}}=\frac{nR}{\gamma-1}(T_3-T_1)+nRT_3\ln r$$

Le rendement idéal de ce moteur sans récupération vaut $W_{\mathrm{utile}}/Q_{\mathrm{apport}}$. Après simplification par $nR$ :

$$\boxed{\eta=\frac{(T_3-T_1)\ln r}{T_3\ln r+\dfrac{T_3-T_1}{\gamma-1}}}$$

> [!PIEGE]
> Ne pas diviser le travail utile par la somme **algébrique** des quatre chaleurs : d'après le premier principe, cette somme est précisément le travail utile sur un cycle. Elle ne représente pas la dépense de la source chaude.

### Q38
> [!INDICATION]
> Pour un moteur réversible entre deux thermostats, combiner le bilan d'entropie sur un cycle avec le bilan d'énergie.

#### Solution
Notons $Q_h>0$ la chaleur reçue de la source chaude à $T_3$ et $Q_f<0$ celle reçue de la source froide à $T_1$. Sur un cycle réversible, l'entropie du gaz reprend sa valeur initiale et il n'y a pas d'entropie créée. Ainsi,

$$\frac{Q_h}{T_3}+\frac{Q_f}{T_1}=0$$

Le travail fourni est $Q_h+Q_f$. En divisant par $Q_h$, puis en utilisant la relation précédente, on obtient

$$\boxed{\eta_{\mathrm C}=1-\frac{T_1}{T_3}}$$

C'est le **rendement maximal d'un moteur ditherme** entre ces températures. Un rapport de températures exige des kelvins.

### Q39
> [!INDICATION]
> Considérer ensemble le gaz et le régénérateur. Parmi les transferts comptés en Q37, lesquels traversent encore la frontière avec la source chaude ?

#### Solution
Lors du refroidissement isochore, le régénérateur stocke $-Q_{41}$. Il restitue cette même énergie lors du chauffage isochore suivant, car $-Q_{41}=Q_{23}$. En régime cyclique avec récupération totale, il n'y a donc plus de chaleur **extérieure** à fournir sur l'isochore.

Le diagramme et le travail utile n'ont pas changé. En revanche le dénominateur du rendement se réduit à $Q_{34}=nRT_3\ln r$. Il vient

$$\boxed{\eta_{\text{rég}}=1-\frac{T_1}{T_3}=\eta_{\mathrm C}}$$

La régénération n'a pas créé de travail supplémentaire sur le cycle idéal considéré : elle a supprimé une dépense de chaleur extérieure.

### Q40
> [!INDICATION]
> Les deux pourcentages donnés portent sur un rendement de référence. Calculer d'abord ce dernier avec les températures absolues.

> [!INDICATION]
> Pour une puissance électrique imposée, quelle extrémité de l'intervalle de rendement correspond au besoin de chaleur le plus élevé ?

#### Solution
Les températures des sources sont $T_3=913{,}15\ \mathrm K$ et $T_1=333{,}15\ \mathrm K$. On trouve

$$\eta_{\mathrm C}=1-\frac{333{,}15}{913{,}15}\simeq0{,}635$$

Les rendements effectivement envisagés vont donc d'environ $0{,}191$ à $0{,}318$. La puissance électrique de 180 W est déjà celle **des deux moteurs réunis**. Avec une génératrice supposée parfaite, c'est aussi leur puissance mécanique utile. La puissance chaude se calcule par division :

$$P_{\mathrm{chaud}}=\frac{180\ \mathrm W}{\eta_{\text{réel}}}$$

Le meilleur rendement conduit à environ $567\ \mathrm W$, le moins bon à environ $945\ \mathrm W$. Ainsi **la puissance thermique fournie aux deux moteurs est comprise entre environ $0{,}57$ et $0{,}94\ \mathrm{kW}$**. Une estimation centrale, pour $0{,}40\eta_{\mathrm C}$, est $0{,}71\ \mathrm{kW}$. Il s'agit de la puissance reçue par ces deux moteurs, pas nécessairement de toute la puissance produite par le cœur.

## Partie IV — Un modèle simplifié de génératrice linéaire : le rail de Laplace

Le mouvement induit une f.é.m., la f.é.m. impose un courant, et ce courant exerce à son tour une force sur la tige. Pour que les trois équations soient compatibles, fixer un sens de courant et l'utiliser aussi bien pour la circulation électromotrice que pour la force de Laplace.

### IV.A — Présentation du système

### Q41
> [!INDICATION]
> Comparer l'instant du départ à un instant où la barre est déjà en mouvement. Utiliser la loi de Lenz pour discuter l'effet du courant induit.

#### Solution
La tige est initialement immobile dans un champ stationnaire ; il n'y a pas de f.é.m. de mouvement. L'opérateur commence donc par accélérer la tige sans force magnétique de freinage. Dès qu'elle avance, l'aire du circuit et le flux magnétique changent. Le courant induit a un effet mécanique qui s'oppose à la cause de l'induction, ici le déplacement.

Plus la vitesse est élevée, plus la variation de flux par unité de temps est importante, donc plus le freinage est marqué. On prévoit **une croissance de la vitesse, de moins en moins rapide, vers une valeur limite** où la force de freinage équilibre celle de l'opérateur.

### Q42
> [!INDICATION]
> Partir de la force sur un élément de fil. Que permet l'uniformité du champ lors de l'intégration le long de la barre ?

#### Solution
Sur un élément orienté dans le sens de référence du courant, la force élémentaire est $i\,\mathrm d\vec\ell\times\vec B$. Pour une barre rectiligne et un champ uniforme, si la référence est de $M$ vers $N$, l'intégration donne

$$\boxed{\vec F_{\mathrm L}=i\,\overrightarrow{MN}\times\vec B}$$

Si l'on choisit plutôt de compter le courant de $N$ vers $M$, il faut employer $\overrightarrow{NM}$ dans la même formule. La force physique ne dépend évidemment pas du choix de référence.

### Q43
> [!INDICATION]
Quand la barre avance, comment varie le flux magnétique orienté vers $+\vec e_z$ ? Appliquer la loi de Lenz pour orienter le courant, puis la formule de Q42 pour orienter la force de Laplace.

#### Solution
La barre avance vers la droite. L'aire du circuit et le flux du champ orienté vers $+\vec e_z$ augmentent. D'après la loi de Lenz, le courant induit crée un champ vers $-\vec e_z$ à travers la boucle. Vu depuis $+Oz$, il circule donc dans le sens horaire.

Sur la barre, le courant va de $N$ vers $M$. La f.é.m. motrice est orientée dans le même sens, choisi positif pour $i$ et $e$. La longueur orientée suivant ce courant pointe vers $-\vec e_y$. Son produit vectoriel avec le champ imposé donne une force de Laplace vers $-\vec e_x$, en accord avec le freinage prévu à la Q41.

```text
     ┌──────→───────● N
     ↑              │
    [R]       F_L ← │   ↓ e(t)   ↓ i(t)
     │              │
     └──────←───────● M
```

### IV.B — Étude temporelle

### Q44
> [!INDICATION]
> Associer au contour orienté sa normale par la règle de la main droite. Pour une petite avance de la barre, quelle surface s'ajoute au circuit ?

#### Solution
Le contour positif étant horaire vu depuis $+Oz$, sa normale est $-\vec e_z$. Le flux du champ imposé est donc $\Phi_B=-BS$. Quand la barre avance de $\mathrm dx$, l'aire augmente de $L\,\mathrm dx$, d'où

$$\frac{\mathrm dS}{\mathrm dt}=Lv(t)$$

Par la loi de Faraday $e=-\mathrm d\Phi_B/\mathrm dt$ :

$$\boxed{e(t)=BLv(t)}$$

Avec l'orientation choisie, cette f.é.m. est positive pour un mouvement vers la droite, en accord avec les flèches de Q43.

### Q45
> [!INDICATION]
> Faire le tour de la maille. Quel dipôle rend compte de l'ensemble des chutes ohmiques ?

#### Solution
La f.é.m. motrice compense la chute de tension aux bornes de la résistance totale. Il n'y a pas de tension d'auto-induction. Dans le sens choisi,

$$\boxed{e(t)=R\,i(t)}$$

Le courant suit donc instantanément la vitesse dans ce modèle électrique ; il n'y a pas d'équation différentielle supplémentaire pour $i$.

### Q46
> [!INDICATION]
> Projeter la loi de la quantité de mouvement sur les rails. Employer le vecteur longueur correspondant précisément au sens de courant retenu en Q43.

#### Solution
Le courant positif va de $N$ vers $M$ : le vecteur longueur est $-L\vec e_y$. Son produit vectoriel avec $B\vec e_z$ pointe suivant $-\vec e_x$. La force de Laplace a donc pour composante $-iLB$ sur la direction du mouvement. Les réactions de guidage et le poids n'ont pas de composante motrice suivant les rails du modèle. Sans frottement,

$$\boxed{m\dot v=F-BLi}$$

> [!PIEGE]
> Prendre une f.é.m. positive en Q44 puis utiliser $\overrightarrow{MN}$ au lieu de $\overrightarrow{NM}$ avec le même courant ferait apparaître une accélération magnétique, contraire à la prédiction de Lenz.

### Q47
> [!INDICATION]
> Éliminer les variables électriques dans l'ordre : d'abord la f.é.m., puis le courant.

#### Solution
Q44 et Q45 donnent $i=BLv/R$. En injectant cette relation dans Q46, on obtient une force de freinage proportionnelle à la vitesse :

$$m\dot v=F-\frac{B^2L^2}{R}v$$

Après division par la masse, l'équation recherchée est

$$\boxed{\dot v+\frac{B^2L^2}{Rm}v=\frac Fm}$$

Le coefficient du terme en $v$ dans le membre de gauche est positif : tout écart à la vitesse d'équilibre doit s'atténuer.

### Q48
> [!INDICATION]
> Utiliser l'homogénéité de l'équation différentielle plutôt que de décomposer le tesla et l'ohm en unités de base.

#### Solution
Le terme $(B^2L^2/Rm)v$ s'ajoute à $\dot v$. Son coefficient a donc la dimension du rapport accélération sur vitesse, soit l'inverse d'un temps. En inversant le coefficient :

$$\boxed{\left[\frac{Rm}{B^2L^2}\right]=\mathsf T}$$

Cette grandeur s'exprime en **secondes**. Elle peut donc intervenir au dénominateur du temps dans une exponentielle sans dimension.

### Q49
> [!INDICATION]
> Chercher d'abord la solution constante. Écrire ensuite l'équation satisfaite par l'écart entre la vitesse et cette solution.

> [!INDICATION]
> Pour le tracé, déterminer la pente initiale et la valeur atteinte après un temps caractéristique.

#### Solution
Le temps caractéristique est $\tau=Rm/(B^2L^2)$. En annulant l'accélération dans Q47, on trouve la vitesse limite

$$v_\infty=\frac{FR}{B^2L^2}$$

L'écart $u=v-v_\infty$ vérifie $\dot u+u/\tau=0$. Il vaut initialement $-v_\infty$, puisque la barre part du repos. Ainsi,

$$\boxed{v(t)=v_\infty\big(1-\mathrm e^{-t/\tau}\big)}$$

La vitesse augmente sans dépasser $v_\infty$ et la pente décroît. À $t=\tau$, la fraction atteinte est $1-\mathrm e^{-1}\simeq0{,}632$ :

```text
v/v∞
1     │ - - - - - - - - - - - - - - - - -   asymptote
      │                           · · · ·
      │                   · · · ·
      │             · · ·
0,632 │          ●
      │       ·  :
      │     ·    :
      │   ·      :
      │ ·        :
0     ●──────────┼───────────────────────→ t
                 τ
```

Sur le graphe non normalisé, la tangente à l'origine a pour pente $v_\infty/\tau=F/m$. Elle coupe la droite $v=v_\infty$ au temps $\tau$, mais **la courbe elle-même n'atteint pas sa limite en un temps fini**. On retrouve bien la prédiction de Q41.

### IV.C — Bilan de puissance

### Q50
> [!INDICATION]
> Une puissance mécanique est algébrique. Comparer les directions de la force et de la vitesse avant de prendre leur produit scalaire.

#### Solution
La vitesse vaut $v\vec e_x$ et la composante de la force de Laplace suivant cet axe est $-BLi$. La puissance mécanique exercée sur la tige est donc

$$\boxed{\mathcal P_{\mathrm L}=\vec F_{\mathrm L}\cdot\vec v=-BLiv}$$

Elle est négative pendant le mouvement vers la droite : c'est une puissance **retirée** à la tige.

### Q51
> [!INDICATION]
> Partir de la loi de Joule. Remplacer l'un des facteurs électriques par son expression issue de l'induction.

#### Solution
La puissance transformée en chaleur dans la résistance est $Ri^2$. Un des facteurs $Ri$ est la f.é.m. $BLv$. Par conséquent,

$$\boxed{\mathcal P_{\mathrm J}=BLvi}$$

Cette fois la puissance est comptée positivement comme puissance dissipée. La comparaison avec Q50 donne

$$\boxed{\mathcal P_{\mathrm J}=-\mathcal P_{\mathrm L}}$$

Le couplage électromécanique transmet au circuit autant de puissance qu'il en prélève mécaniquement. En l'absence d'auto-induction, cette puissance électrique n'est pas stockée : elle est entièrement dissipée dans $R$.

### Q52
> [!INDICATION]
> Appliquer la même définition de puissance qu'en Q50, cette fois à la force imposée de l'extérieur.

#### Solution
La force de l'opérateur est $F\vec e_x$, colinéaire et de même sens que la vitesse dès que la barre avance. Sa puissance fournie est

$$\boxed{\mathcal P_{\mathrm{op}}=Fv(t)}$$

À l'instant initial, cette puissance est nulle même si la force ne l'est pas : la vitesse est encore nulle.

### Q53
> [!INDICATION]
> Multiplier le bilan des forces projeté par la vitesse. Quelle dérivée reconnaît-on dans le terme d'inertie ?

#### Solution
L'équation $m\dot v=F-BLi$, multipliée par $v$, donne

$$mv\dot v=Fv-BLiv$$

À gauche, on reconnaît la dérivée de l'énergie cinétique de translation. À droite figurent la puissance de l'opérateur et la puissance, négative, de la force de Laplace. En utilisant Q51 :

$$\boxed{\mathcal P_{\mathrm{op}}=\frac{\mathrm d}{\mathrm dt}\left(\frac12 mv^2\right)+\mathcal P_{\mathrm J}}$$

- **Apport :** l'opérateur fournit de l'énergie mécanique.
- **Stockage :** tant que la barre accélère, son énergie cinétique augmente.
- **Conversion et dissipation :** le reste de la puissance passe au circuit électrique et y est dissipé par effet Joule.

À la vitesse limite, le terme de stockage disparaît. Les forces s'équilibrent mais leurs puissances ne sont pas nulles : **l'opérateur continue de fournir toute la puissance dissipée par la résistance.**

## Bilan

- **Choisir la bonne frontière de bilan.** Une couronne d'uranium contient une source de chaleur ; un cylindre de carbure de bore n'en contient pas dans le modèle. C'est cette différence, et non la seule stationnarité, qui fixe la condition à $R_1$.
- **Attacher les grandeurs chimiques à leur équation.** Doubler tous les coefficients double $\Delta_rH^\circ$ et élève $K^\circ$ au carré. Pour une dissolution, tester l'état final avant d'imposer la saturation.
- **Tenir deux comptes pour un moteur.** Le premier principe porte sur tous les échanges algébriques ; le rendement rapporte le travail net à la seule chaleur qu'il faut acheter à l'extérieur. La régénération change ce second compte.
- **Contrôler les signes d'un couplage de deux manières.** La loi de Lenz prévoit une force de freinage. Le bilan de puissance exige indépendamment que la puissance de ce freinage soit l'opposée de la puissance électrique convertie.
- **Savoir ce qu'un document permet de mesurer.** La graduation d'un graphe convertit une aire en joules ; elle ne remplace pas la courbe. À l'inverse, une équation d'état ou une équation différentielle suffit pour construire une allure idéale correctement orientée et légendée.
