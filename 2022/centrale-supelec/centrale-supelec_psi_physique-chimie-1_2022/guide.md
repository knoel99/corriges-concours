# Centrale-Supélec PSI — Physique-chimie 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

**Quatre heures, calculatrice autorisée, 43 questions et deux parties indépendantes.** La partie I suit une chaîne de raisonnements qui change trois fois d’échelle : des électrons aux liaisons, de l’énergie d’une mole à celle d’un photon, puis de l’absorption des photons au profil vertical d’ozone. Dans la partie II, il faut d’abord expliquer **pourquoi on voit un nuage**, puis **pourquoi ce nuage peut prendre une forme ondulée**. Une détente adiabatique répond à la première question ; une instabilité d’écoulement, à la seconde.

**Organisation possible :** 1 h 15 pour la chimie, 1 h 25 pour II.A à II.C, 1 h 05 pour II.D et 15 min de relecture. Les questions de structure, le calcul hydrostatique et la résolution de l’équation en $z$ sont de bons points d’entrée. Réserver du temps aux Q13–Q14 et Q18–Q19 : il faut y choisir les informations pertinentes des annexes et contrôler le résultat obtenu.

Pour travailler la partie ondulatoire, garder sur le brouillon trois rubriques : **phase**, **amplitude**, **domaine de validité**. Elles permettent de ne pas donner le même sens physique aux parties réelle et imaginaire d’une pulsation. La photographie et l’émagramme ne sont pas reproduits avec leurs détails dans l’extraction ; les constructions ci-dessous sont données de manière à pouvoir être refaites sur les figures originales.

## Partie I — Étude de deux composants de l’atmosphère : le dioxygène et l’ozone

Le numéro atomique détermine le cortège électronique, tandis que le nombre de masse distingue les isotopes. Pour passer aux propriétés moléculaires, on commencera toujours par compter les électrons de valence.

## I.A — Étude structurale de l’oxygène et de l’ozone

### Q1
> [!INDICATION]
> Partir du nombre d’électrons de l’atome neutre. Remplir les sous-couches disponibles en respectant leur capacité.

#### Solution

Il y a autant d’électrons que de protons, donc huit électrons. Une sous-couche $s$ en accueille au plus deux ; la sous-couche $2p$ accueille ceux qui restent après remplissage de $1s$ et de $2s$ :

$$\boxed{1s^2\,2s^2\,2p^4}.$$

Pour cet élément, la valence correspond à **toute la couche externe** : il faut compter les deux électrons $2s$ **et** les quatre électrons $2p$. Bilan : **six électrons de valence, deux électrons de cœur**.

### Q2
> [!INDICATION]
> Repérer dans la configuration quel nombre quantique détermine la ligne du tableau périodique.

#### Solution

Dans $1s^2\,2s^2\,2p^4$, le plus grand nombre quantique principal occupé vaut 2. L’oxygène se trouve donc en **période 2**. Il ne faut pas déduire la période du nombre d’électrons externes, qui renseigne plutôt sur la famille chimique.

### Q3
> [!INDICATION]
> Dans la notation $^{A}_{Z}X$, identifier ce qui caractérise l’élément et ce qui compte l’ensemble des nucléons.

#### Solution

Deux isotopes appartiennent au **même élément**, donc ont le même $Z$. C’est le nombre de neutrons, $A-Z$, qui les distingue. Pour les trois noyaux :

- $^{16}\mathrm O$ : 8 protons et 8 neutrons ;
- $^{17}\mathrm O$ : 8 protons et 9 neutrons ;
- $^{18}\mathrm O$ : 8 protons et 10 neutrons.

Pour les atomes neutres, ni le nombre d’électrons ni la charge du noyau ne changent. Les configurations électroniques et les possibilités de liaison sont donc les mêmes. C’est le sens de **l’identité chimique des isotopes** ; la différence de masse peut néanmoins affecter, par exemple, certaines vitesses de réaction.

### Q4
> [!INDICATION]
> Il faut deux relations : la normalisation des fractions et la moyenne des masses molaires.

> [!INDICATION]
> Éliminer la fraction de l’isotope le plus abondant. Travailler avec les écarts de masse à cet isotope évite de manipuler trois grands termes voisins.

#### Solution

L’abondance d’un isotope est une fraction **en nombre**, ou, de façon équivalente, en quantité de matière. Notons-la $x_A$. On écrit

$$\begin{aligned}
x_{16}+x_{17}+x_{18}&=1,\\
\overline M&=M_{16}x_{16}+M_{17}x_{17}+M_{18}x_{18}.
\end{aligned}$$

En retranchant $M_{16}$ de la seconde équation et en utilisant la première, il vient

$$\overline M-M_{16}=(M_{17}-M_{16})x_{17}+(M_{18}-M_{16})x_{18}.$$

On connaît $x_{17}=3{,}7\times10^{-4}$. La résolution donne

$$x_{18}=\frac{15{,}9994-15{,}99491-(16{,}99914-15{,}99491)x_{17}}{17{,}99916-15{,}99491}\simeq2{,}055\times10^{-3}.$$

Par différence, $x_{16}\simeq0{,}997575$. En pourcentages, cela donne **environ 99,76 % d’oxygène 16 et 0,21 % d’oxygène 18**. La masse moyenne très proche de $M_{16}$ confirme que cet isotope domine.

> [!PIEGE]
> Employer les masses molaires données, pas les entiers 16, 17 et 18. Avec ces entiers, une moyenne inférieure à 16 serait même impossible.

### Q5
> [!INDICATION]
> Compter les doublets disponibles, puis chercher comment faire respecter deux octets avec ce nombre de doublets.

#### Solution

Deux oxygènes apportent $2\times6=12$ électrons, soit six doublets. Deux doublets sont mis en commun. Les quatre autres se répartissent à raison de deux doublets libres par O :

$$\boxed{\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm O}}=\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm O}}}.$$

Le comptage autour de chaque atome donne quatre électrons liants et quatre non liants : l’octet est satisfait. C’est le **schéma de Lewis** demandé, pas une description complète de l’état électronique du dioxygène.

### Q6
> [!INDICATION]
> Fermer d’abord un triangle de liaisons simples, puis placer les électrons restants. Chercher si la symétrie permet une direction privilégiée pour un dipôle.

#### Solution

Les 18 électrons de valence correspondent à neuf doublets. Dans le cycle, trois sont utilisés par les côtés du triangle ; il reste **deux doublets libres par sommet** :

```text
           O
          / \
         O───O
    deux doublets libres sur chaque O
```

Les octets sont complets et toutes les charges formelles sont nulles. Dans ce modèle, les trois liaisons et les trois sommets sont équivalents. La rotation d’un tiers de tour interdit un moment dipolaire dans le plan ; la symétrie par rapport au plan moléculaire interdit une composante normale. Le cycle serait **apolaire**, contrairement à l’ozone étudié.

### Q7
> [!INDICATION]
> Essayer cette fois un squelette ouvert O–O–O. Après avoir complété les octets, vérifier les charges formelles.

> [!INDICATION]
> Les deux extrémités jouent le même rôle. La géométrie dépend du nombre de directions de liaison autour de l’atome central, pas du nombre de traits dessinés.

#### Solution

Une liaison simple et une liaison double permettent de distribuer les neuf doublets en respectant tous les octets :

$$\mathrm{O}^{-}-\mathrm{O}^{+}=\mathrm O
\quad\longleftrightarrow\quad
\mathrm O=\mathrm{O}^{+}-\mathrm{O}^{-}.$$

Le centre a un doublet non liant. L’extrémité liée simplement en a trois et porte $-1$ ; l’extrémité liée doublement en a deux et est neutre. Pour vérifier la charge $+1$ du centre, on lui attribue ses deux électrons non liants et la moitié de ses six électrons liants : cela lui fait cinq électrons au lieu de six pour l’atome neutre.

La molécule réelle n’alterne pas entre deux structures : les deux formules décrivent une **délocalisation** et des liaisons équivalentes, d’ordre moyen $1{,}5$. Deux directions de liaison et un doublet libre donnent le type $AX_2E$. La molécule est **coudée**, avec un angle voisin de $120^\circ$, plutôt inférieur à cette valeur. La symétrie autorise alors un dipôle le long de la bissectrice.

> [!PIEGE]
> Une charge formelle positive n’implique pas nécessairement une lacune d’octet ; une charge négative ne signifie pas qu’il y a un électron célibataire. Vérifier le schéma par le comptage des électrons.

## I.B — Dissociation de la molécule de dioxygène

Une énergie de liaison tabulée ici est une enthalpie de **dissociation**, pour une mole de liaisons. Ces deux précisions fixent le signe du cycle de Hess et la conversion nécessaire pour le calcul photonique.

### Q8
> [!INDICATION]
> Comparer les deux chemins de la figure 1 en écrivant explicitement le sens dans lequel chaque liaison est parcourue.

#### Solution

Pour obtenir une mole d’atomes A et une mole d’atomes B à partir des deux corps simples, il suffit de dissocier une **demi-mole** de chaque molécule diatomique. En notant $D$ une enthalpie de dissociation,

$$\Delta_rH_1^\circ=\tfrac12D_{AA}+\tfrac12D_{BB}.$$

En partant de ces atomes pour arriver à $AB$, on **forme** une liaison. Cette étape vaut donc $-D_{AB}$. Comme l’enthalpie est une fonction d’état, la somme des deux étapes donne $\Delta_rH_2^\circ$. Il en résulte

$$\boxed{D_{AB}=\tfrac12D_{AA}+\tfrac12D_{BB}-\Delta_rH_2^\circ}.$$

> [!METHODE]
> Pour un cycle d’atomisation, écrire « liaisons rompues moins liaisons formées » en comptant les quantités de liaisons pour la réaction telle qu’elle est écrite.

### Q9
> [!INDICATION]
> Prendre une mole d’eau gazeuse comme quantité produite. Combien de liaisons O–H faut-il former ?

#### Solution

L’état intermédiaire atomique est constitué de deux moles d’atomes H et d’une mole d’atomes O. Les obtenir coûte $D_{\mathrm{HH}}+\tfrac12D_{\mathrm{O_2}}$. En les recombinant, on récupère deux fois l’enthalpie de liaison O–H donnée par le sujet. Ainsi,

$$\Delta_fH^\circ(\mathrm{H_2O}_{(g)})=D_{\mathrm{HH}}+\tfrac12D_{\mathrm{O_2}}-2D_{\mathrm{OH}}.$$

On isole l’inconnue avant de remplacer :

$$\begin{aligned}
D_{\mathrm{O_2}}&=2\big[\Delta_fH^\circ(\mathrm{H_2O}_{(g)})-D_{\mathrm{HH}}+2D_{\mathrm{OH}}\big],\\
D_{\mathrm{O_2}}&=2[-243-435+926]\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

On trouve **$496\ \mathrm{kJ\,mol^{-1}}$**. Le signe positif est indispensable : il faut fournir de l’énergie pour dissocier le dioxygène.

### Q10
> [!INDICATION]
> Identifier la constante qui convertit une fréquence en énergie. Contrôler avec ses unités.

#### Solution

La constante de Planck s’exprime en $\mathrm{J\,s}$ et la fréquence en $\mathrm{s^{-1}}$. Pour **un photon**,

$$\boxed{E_\gamma=h\nu}.$$

Dans le vide, $\nu=c/\lambda$. L’énergie augmente donc quand la longueur d’onde diminue.

### Q11
> [!INDICATION]
> Ramener les deux énergies à la même échelle : soit un photon et une molécule, soit une mole de photons et une mole de molécules.

#### Solution

La valeur de Q9 est par mole. Par molécule de dioxygène, l’énergie nécessaire est

$$E_{\rm dis}=\frac{D_{\mathrm{O_2}}}{N_A}\simeq8{,}24\times10^{-19}\ \mathrm J.$$

Le seuil énergétique de dissociation par un photon s’obtient en égalant cette énergie à $hc/\lambda$. D’où

$$\boxed{\lambda_{\max}=\frac{hcN_A}{D_{\mathrm{O_2}}}\simeq241\ \mathrm{nm}}.$$

Il s’agit bien de la longueur d’onde **maximale**, non de la minimale. Elle appartient à la bande **UV-C**, de 100 à 280 nm d’après les données. L’inégalité d’énergie est une condition nécessaire ; elle ne dit pas que tout photon incident est absorbé.

### Q12
> [!INDICATION]
> Séparer trois idées : l’énergie du photon, le processus dont on a calculé le seuil et la quantité de rayonnement qui atteint le sol.

#### Solution

Un photon de plus courte longueur d’onde peut transférer davantage d’énergie lors d’une absorption. Il peut donc provoquer des transformations inaccessibles à un photon moins énergétique. À énergie suffisante pour arracher un électron à l’espèce rencontrée, le rayonnement est **ionisant**. Le danger n’est toutefois pas une fonction de la seule longueur d’onde : dose reçue et nature de l’absorbant interviennent aussi.

À 241 nm, le calcul porte sur une **photodissociation** de $\mathrm O_2$ en atomes neutres, pas sur son ionisation. Cela n’empêche pas les UV-C d’être dangereux. Les photons absorbés pour dissocier le dioxygène en altitude ne parviennent pas au sol ; l’ozone contribue lui aussi à la filtration des UV. La haute atmosphère absorbe également une part importante des rayonnements plus énergétiques capables d’ioniser ses constituants.

## I.C — La couche d’ozone

### Q13
> [!INDICATION]
> Se placer à l’altitude $z$ et regarder vers le Soleil : quelle quantité de gaz le rayonnement a-t-il déjà traversée ?

> [!INDICATION]
> Dans la formule stationnaire de A2, examiner séparément ce qui se passe pour chacun des deux facteurs aux deux extrémités de l’atmosphère étudiée.

#### Solution

L’intensité dont dépend $k_1$ n’est pas l’intensité absorbée localement : c’est l’intensité UV **encore disponible** à l’altitude $z$. Au sol elle est presque nulle. En montant, la colonne de dioxygène située au-dessus diminue ; l’intensité disponible augmente. Lorsqu’il n’y a pratiquement plus d’absorbant au-dessus, elle tend vers l’intensité incidente, donc $k_1$ tend vers une limite finie.

```text
k₁ ↑                          ─────── k₁,∞
   │                      ╭───
   │                   ╭──╯
   │                ╭──╯
   │────────────────╯
   └──────────────────────────────────→ altitude z
```

Le modèle stationnaire donne $n_{\mathrm{O_3}}\propto n_{\mathrm{O_2}}\sqrt{k_1}$. En basse altitude, le dioxygène est abondant, mais sa photolyse fournit peu d’atomes O. En haute altitude, les UV sont présents, mais $n_{\mathrm{O_2}}$ est très faible : la concentration d’ozone retombe. Entre les deux existe une zone où les deux facteurs sont appréciables : **le produit y passe par un maximum**. Il n’est pas nécessaire que $k_1$ passe lui-même par un maximum.

### Q14
> [!INDICATION]
> La loi d’intensité fait intervenir deux fois la même exponentielle d’altitude. En faire la variable de calcul.

> [!INDICATION]
> Distinguer la recherche de la position du maximum, indépendante d’un facteur multiplicatif, et le calcul de sa valeur, qui exige de normaliser la photolyse à 50 km.

#### Solution

Posons $u=\exp(-z/H)$. La concentration de dioxygène est $n_0u$ et l’argument d’atténuation de la lumière est $au$, avec $a=Hn_0\sigma_{\mathrm{O_2}}$. Ce dernier coefficient doit être **sans dimension** : il faut utiliser $H=7000\ \mathrm m$ avec le système d’unités fourni. On trouve $a=39{,}06$.

Par proportionnalité à l’intensité,

$$k_1(z)=k_{1,\infty}\exp(-au).$$

À 50 km, le facteur $au$ vaut encore environ $0{,}031$ ; le plateau et la valeur à 50 km sont proches mais non identiques. On obtient

$$k_{1,\infty}=3\times10^{-12}\exp\!\big[39{,}06\exp(-50/7)\big]\ \mathrm{s^{-1}}\simeq3{,}09\times10^{-12}\ \mathrm{s^{-1}}.$$

La relation stationnaire de A2 devient

$$n_{\mathrm{O_3}}(u)=n_0\sqrt{\frac{k_{1,\infty}k_2}{k_3k_4}}\,u\exp(-au/2).$$

Le facteur $1/2$ dans l’exposant provient de la **racine carrée de $k_1$**. La dérivée de la partie variable vaut

$$\frac{\mathrm d}{\mathrm du}\big[u\exp(-au/2)\big]=\exp(-au/2)(1-au/2).$$

La fonction croît puis décroît en $u$ ; $u=2/a$ est bien dans l’intervalle $(0,1)$. Puisque $z\mapsto u$ est bijective sur cet intervalle pour $z>0$, il s’agit aussi du maximum en altitude :

$$\boxed{z_m=H\ln(a/2)\simeq20{,}8\ \mathrm{km}}.$$

À ce point, $n_{\mathrm{O_2}}=2n_0/a\simeq0{,}476\ \mathrm{mol\,m^{-3}}$ et $k_1=k_{1,\infty}\exp(-2)$. En remplaçant dans A2 :

$$\boxed{n_{\mathrm{O_3},m}=\frac{2n_0}{a}\exp(-1)\sqrt{\frac{k_{1,\infty}k_2}{k_3k_4}}\simeq2{,}3\times10^{-5}\ \mathrm{mol\,m^{-3}}}.$$

**Deux contrôles distincts.** L’altitude appartient bien à la stratosphère décrite en A1. Pour vérifier la proportion annoncée en A2, il faut diviser la concentration par celle de l’air. Avec 21 % de dioxygène, cela donne une fraction d’ozone voisine de $0{,}21\,n_{\mathrm{O_3}}/n_{\mathrm{O_2}}\simeq10^{-5}$. Une telle fraction est compatible avec l’hypothèse que la formation d’ozone modifie peu le profil de dioxygène.

> [!METHODE]
> Une calculatrice sans dérivation symbolique suffit : tabuler $u\exp(-au/2)$ en fonction de $z$, réduire le pas autour du maximum, puis seulement multiplier par la constante dimensionnée. La normalisation d’une courbe et la localisation de son maximum sont deux opérations différentes.

## Partie II — Modélisation linéaire de l’instabilité de Kelvin-Helmholtz

La partie II utilise successivement plusieurs modèles de l’air. L’atmosphère extérieure peut servir de référence hydrostatique ; la parcelle qui monte n’est pas pour autant isotherme. Plus loin, les deux courants horizontaux sont traités comme des fluides de densités uniformes par morceaux.

## II.A — Pression atmosphérique dans la zone concernée

### Q15
> [!INDICATION]
> Isoler une lame horizontale d’air immobile. Sur laquelle des deux faces la pression exerce-t-elle une force ascendante ?

#### Solution

Prenons une section $S$ et une épaisseur $\mathrm dz>0$. Sur la face inférieure, l’air voisin exerce la force verticale ascendante $P(z)S$ ; sur la face supérieure la force est descendante, de norme $P(z+\mathrm dz)S$. Le poids vaut $\rho gS\,\mathrm dz$ vers le bas. Les efforts latéraux n’ont pas de résultante verticale. À l’équilibre,

$$0=P(z)S-P(z+\mathrm dz)S-\rho gS\,\mathrm dz.$$

On développe au premier ordre et on simplifie :

$$\boxed{\mathrm dP=-\rho g\,\mathrm dz}.$$

Le signe traduit la baisse de pression avec l’altitude.

### Q16
> [!INDICATION]
> Ne pas intégrer en supposant la masse volumique constante. L’éliminer à l’aide de l’équation d’état.

#### Solution

La loi des gaz parfaits, appliquée à un volume contenant une masse $m$, donne $\rho=MP/(RT_0)$. Q15 devient une équation à variables séparables :

$$\frac{\mathrm dP}{P}=-\frac{Mg}{RT_0}\,\mathrm dz.$$

La température et $g$ étant constants, l’intégration de $0$ à $z$, avec $P(0)=P_0$, donne

$$\boxed{P(z)=P_0\exp(-z/H_P)},\qquad H_P=\frac{RT_0}{Mg}.$$

$H_P$ est l’altitude sur laquelle la pression est divisée par $\mathrm e$. Il ne faut pas la remplacer d’office par la hauteur $H$ donnée en chimie : les deux modèles ont leurs propres paramètres.

### Q17
> [!INDICATION]
> Comparer la pression au sommet à celle de la base du nuage, et non la pression du nuage à celle du niveau de la mer.

> [!INDICATION]
> Calculer d’abord la hauteur maximale admissible. La décision peut alors se prendre directement en fraction de la barre d’échelle de la photo.

#### Solution

Si $h$ est la hauteur du nuage, le quotient des deux pressions vaut $\exp(-h/H_P)$ : le facteur lié à l’altitude de base disparaît. La pression au bas étant prise comme référence, le seuil impose

$$1-\exp(-h/H_P)\leq0{,}10.$$

Pour $M=29{,}0\times10^{-3}\ \mathrm{kg\,mol^{-1}}$ et $T_0=273\ \mathrm K$, on trouve $H_P=7{,}97\ \mathrm{km}$. L’épaisseur limite est donc

$$\boxed{h_{\rm lim}=-H_P\ln(0{,}90)\simeq0{,}84\ \mathrm{km}}.$$

Sur **2 km de dénivelé**, la baisse de pression est d’environ **22 %** : elle n’est pas négligeable au sens demandé. Pour juger le **nuage seul** sur la figure complète, mesurer sa hauteur et la diviser par la longueur du repère de 2 km. Un rapport inférieur ou égal à **0,42** valide l’hypothèse, un rapport supérieur l’invalide. Si les 2 km désignent la hauteur testée elle-même, l’hypothèse est rejetée. L’annotation textuelle, sans le contour du nuage, ne permet pas de mesurer ce rapport.

> [!PIEGE]
> Le repère « environ 4500 m » peut servir à situer le nuage, mais ne donne pas sa hauteur. L’utiliser comme $h$ testerait l’uniformité de pression sur toute une colonne partant du sol.

## II.B — Formation d’un nuage par soulèvement orographique

### Q18
> [!INDICATION]
> Suivre une parcelle d’air, et distinguer le temps d’équilibrage des pressions du temps d’échange thermique avec l’environnement.

> [!INDICATION]
> Comparer la quantité de vapeur effectivement présente à la quantité maximale que peut contenir la parcelle à sa nouvelle température et à sa nouvelle pression.

#### Solution

Le vent pousse l’air vers le relief. Sur le versant au vent, la parcelle est déviée vers le haut et rencontre une pression extérieure plus basse. On néglige le mélange avec l’air environnant. L’équilibrage mécanique étant rapide, la pression de la parcelle suit la pression ambiante ; sa dilatation entraîne un travail de détente. La montée est en revanche rapide **devant les échanges thermiques**, d’après B2. En négligeant les dissipations et en assimilant l’air à un gaz parfait, on retient une détente adiabatique réversible, donc un refroidissement.

Tant qu’il n’y a pas d’eau condensée, les masses d’air sec et de vapeur sont conservées. Le rapport de mélange réel $r$ reste donc constant. La pression partielle de vapeur baisse avec la pression totale, mais la **pression de vapeur saturante baisse encore plus vite** avec le refroidissement le long de cette adiabatique. Le quotient $P_{\rm vap}/P_s(T)$ finit par atteindre 1.

À partir de ce niveau, une nouvelle détente entraîne la condensation d’une partie de la vapeur : **ce sont les gouttelettes ou les cristaux qui sont visibles, non la vapeur d’eau**. La condensation libère de la chaleur ; la parcelle suit désormais une adiabatique humide si elle reste saturée.

> [!PIEGE]
> « Adiabatique sèche » dans B3 ne signifie pas « $r=0$ ». Une parcelle contenant de la vapeur non saturée peut suivre une adiabatique sèche. Ce qui manque avant la formation du nuage est la phase condensée.

### Q19
> [!INDICATION]
> Quel point du diagramme représente l’air au départ ? Quelle courbe décrit son évolution tant que le nuage n’est pas encore apparu ?

> [!INDICATION]
> Une ligne de rapport de mélange de saturation n’est pas la trajectoire de la parcelle : elle donne un lieu de points où celle-ci pourrait commencer à condenser.

#### Solution

**Construction demandée sur l’émagramme.**

1. Repérer le niveau du sol et l’isotherme $10\,^\circ\mathrm C$ ; leur intersection est le point de départ.
2. Suivre l’adiabatique **sèche** issue de ce point vers les pressions décroissantes. Tout au long de cette portion, le $r$ réel est de $0{,}8\ \mathrm{g\,kg^{-1}}$.
3. S’arrêter à la courbe $r_{\rm sat}=0{,}8\ \mathrm{g\,kg^{-1}}$. Au premier croisement, $r=r_{\rm sat}$. Reporter le point sur l’axe des altitudes : c’est la **base de condensation**.

**Contrôle de l’ordre de grandeur.** Les courbes de la figure 7 ne sont pas lisibles dans l’extraction. On peut remplacer leur lecture par les deux lois qu’elles représentent. Pour une parcelle diluée en vapeur, la loi adiabatique de l’air diatomique idéal donne

$$P(T)=P_{\rm sol}\left(\frac{T}{T_{\rm sol}}\right)^{7/2}.$$

D’autre part, le rapport des masses est le rapport des quantités de matière multiplié par le rapport des masses molaires. Pour deux gaz parfaits dans le même volume, le rapport des quantités de matière est aussi celui des pressions partielles. Ainsi,

$$r=\epsilon\frac{P_{\rm vap}}{P-P_{\rm vap}},\qquad \epsilon=\frac{M_{\mathrm{H_2O}}}{M_a}\simeq0{,}62.$$

On cherche donc $T$ tel que $P_s(T)=rP(T)/(\epsilon+r)$. Il manque dans le texte extrait une loi numérique ou une courbe de $P_s$. Pour ce **contrôle indépendant**, un seul repère usuel de pression saturante suffit : vers $-25\,^\circ\mathrm C$, la pression saturante **sur eau liquide** est voisine de $0{,}81\ \mathrm{hPa}$ (valeur également donnée par la formule empirique de Magnus). Testons ce point, sans l’attribuer à la figure 7 :

- avec $T_{\rm sol}=283\ \mathrm K$ et $P_{\rm sol}$ pris voisin de $1\ \mathrm{bar}$, la pression sur l’adiabatique à $248\ \mathrm K$ est voisine de $0{,}63\ \mathrm{bar}$ ;
- avec $r=8\times10^{-4}\ \mathrm{kg\,kg^{-1}}$, la pression partielle calculée est bien de $0{,}81\ \mathrm{hPa}$ ;
- l’échelle de pression de Q17 donne alors $z\simeq H_P\ln(1/0{,}63)\simeq3{,}7\ \mathrm{km}$ au-dessus du niveau de départ.

On retient **une formation vers 4 km** dans ce modèle. C’est cohérent en ordre de grandeur avec **environ 4,5 km** sur la photographie. Le calcul isole le **début** de la condensation ; il ne prédit ni l’épaisseur du nuage, ni l’altitude exacte de son centre. Une lecture graphique précise exigerait l’original.

## II.C — Modélisation de l’écoulement

La première conservation à utiliser est celle de la masse. La relation entre vitesse et pression ne vient qu’ensuite, avec des hypothèses supplémentaires.

**II.C.1) — Écoulements hors de la zone de mélange**

### Q20
> [!INDICATION]
> Faire un bilan de masse sur un tronçon d’un seul tube. Examiner ensuite à quelle condition la conservation de la masse transportée se traduit par celle du volume transporté.

#### Solution

Un tube de courant est bordé latéralement par des lignes de courant : aucune matière ne le traverse par le côté dans l’écoulement stationnaire considéré. La masse contenue dans un tronçon ne varie pas ; son débit d’entrée égale donc son débit de sortie.

Dans la couche $i$, les grandeurs sont uniformes sur la section normale, si bien que

$$D_{mi}=\rho_i v_i S.$$

Ce débit est constant **le long du tube**. Comme $\rho_i$ est constante, il en va de même de $D_{vi}=D_{mi}/\rho_i=v_iS$. On obtient deux conservations par couche, mais **aucune égalité imposée entre couches**. L’égalité des débits massiques est une hypothèse supplémentaire de la question suivante.

### Q21
> [!INDICATION]
> À masse identique transportée par seconde, quel fluide doit transporter le plus grand volume par seconde ?

#### Solution

La couche 1 est chaude. Comme $B$ est positif, la loi $\rho=A+B/T$ est décroissante en $T$ : **$\rho_1<\rho_2$**. Pour des tubes de même section et de même débit massique,

$$\rho_1v_1S=\rho_2v_2S.$$

Le fluide chaud, moins dense, doit donc traverser la section avec une vitesse plus grande pour transporter la même masse :

$$\boxed{\frac{v_2}{v_1}=\frac{\rho_1}{\rho_2}<1}.$$

### Q22
> [!INDICATION]
> Fixer d’abord le signe par une expérience de pensée : si la couche du haut glisse plus vite vers la droite, dans quel sens celle du bas tire-t-elle dessus ?

#### Solution

Pour un cisaillement newtonien, la composante tangentielle de la contrainte sur une facette de normale $+\vec e_z$ est $\eta\,\mathrm dv_x/\mathrm dz$ suivant $\vec e_x$. Or on cherche l’action du **bas sur le haut** : la face inférieure du système « haut » a pour normale sortante $-\vec e_z$. Il vient donc

$$\boxed{\frac{\mathrm d\vec F_{\text{bas sur haut}}^{\rm visq}}{\mathrm dS}=-\eta\frac{\mathrm dv_x}{\mathrm dz}\,\vec e_x}.$$

Le produit d’une viscosité en $\mathrm{Pa\,s}$ par un gradient de vitesse en $\mathrm{s^{-1}}$ s’exprime bien en pascals, unité d’une force surfacique. Cette force est tangentielle ; la pression exerce une force normale distincte.

### Q23
> [!INDICATION]
> Construire le rapport des effets inertiels aux effets visqueux à partir de la longueur transversale indiquée. Distinguer ensuite un profil moyen d’un profil instantané.

#### Solution

La vitesse caractéristique est $U\simeq11\ \mathrm{m\,s^{-1}}$ et la dimension transversale $L$ vaut environ $10^3\ \mathrm m$. Avec la viscosité **cinématique** fournie,

$$\mathrm{Re}=\frac{UL}{\nu_a}\simeq\frac{11\times10^3}{1{,}4\times10^{-5}}\simeq8\times10^8.$$

À l’échelle kilométrique, la diffusion visqueuse ne gouverne donc pas tout le courant. En dehors de la région de fort gradient, modéliser chaque courant par une vitesse de base sensiblement uniforme est **plausible**. Un mouvement turbulent peut d’ailleurs présenter une vitesse moyenne relativement uniforme tout en ayant une vitesse instantanée fluctuante.

> [!PIEGE]
> Un tube de courant n’est pas une conduite à paroi solide. Un très grand Reynolds ne prouve ni la présence d’un profil particulier, ni la stationnarité du vent ; il renseigne sur un rapport d’effets à une échelle choisie.

**II.C.2) — Relation de Bernoulli**

### Q24
> [!INDICATION]
> Écrire le bilan sous une forme où les trois termes ont la dimension d’une pression, puis préciser sur quel ensemble la somme est constante.

#### Solution

Pour un écoulement stationnaire de fluide parfait, homogène et incompressible, dans le champ de pesanteur, sans apport mécanique extérieur entre les points considérés,

$$\boxed{P+\tfrac12\rho v^2+\rho gz=\text{constante sur une ligne de courant}}.$$

Les termes représentent respectivement la pression statique, le terme cinétique par unité de volume et l’énergie potentielle de pesanteur par unité de volume. On n’a pas supposé que toutes les lignes de courant possèdent la même constante. En particulier, **on ne peut pas appliquer cette égalité en passant du tube chaud au tube froid**.

### Q25
> [!INDICATION]
> Le théorème de l’énergie s’applique directement à de la matière que l’on suit. Or le contenu d’un tube fixe n’est pas constitué des mêmes particules après un temps $\mathrm dt$.

> [!INDICATION]
> Ajouter au volume de contrôle la petite tranche entrante au début, et la tranche sortante à la fin. Évaluer ensuite les travaux de pression en tenant compte de leur signe.

#### Solution

**Surface fixe.** Prenons un tube très mince autour d’une ligne de courant, limité par des sections E et S normales aux vitesses locales. La surface fermée $\Sigma$ est l’union des deux sections et de la paroi latérale. Le tube mince permet d’attribuer une valeur unique de $P,v,z$ à chaque section dans la limite considérée.

**Système fermé.** À $t$, choisissons comme système $\Sigma^*$ le fluide du volume fixe et le fluide qui va franchir E pendant $\mathrm dt$. À $t+\mathrm dt$, ce **même fluide** remplit le volume fixe et la petite tranche qui vient de franchir S. La stationnarité assure que les intégrales d’énergie dans le volume fixe ont les mêmes valeurs aux deux instants. Il ne reste donc à comparer que les énergies des tranches.

**Quantités transférées.** Chaque tranche a la masse $\mathrm dm=D_m\,\mathrm dt$. Puisque le fluide est homogène et incompressible, les deux volumes sont identiques : $\mathrm dV=\mathrm dm/\rho$.

**Travaux.** En entrée, la force de pression pousse dans le sens du mouvement : $+P_{\rm E}\,\mathrm dV$. En sortie, elle s’y oppose : $-P_{\rm S}\,\mathrm dV$. Sur la paroi latérale, elle est normale au mouvement et ne travaille pas. L’absence de viscosité élimine le travail des efforts tangentiels et la dissipation visqueuse. On inclut le poids dans l’énergie potentielle.

Le théorème de l’énergie mécanique donne alors

$$\mathrm dm\left[\left(\frac{v_{\rm S}^2}{2}+gz_{\rm S}\right)-\left(\frac{v_{\rm E}^2}{2}+gz_{\rm E}\right)\right]=(P_{\rm E}-P_{\rm S})\,\mathrm dV.$$

Après division par $\mathrm dV$, on retrouve exactement la **conservation de Q24 le long du tube**.

> [!METHODE]
> Dans une démonstration en système ouvert, la stationnarité annule une variation de **stock** dans le volume fixe. Elle n’annule pas la variation d’énergie du système matériel : la matière entrante et la matière sortante peuvent transporter des énergies différentes.

**II.C.3) — Profil de vitesse dans la zone de mélange**

### Q26
> [!INDICATION]
> Évaluer le profil affine aux deux bords de la zone, pas au seul milieu. Additionner et soustraire les deux équations obtenues.

#### Solution

Au bord supérieur $z=e/2$, le profil intérieur vaut $\langle v\rangle+\gamma/2$ ; il doit égaler $v_1$. Au bord inférieur, la valeur $\langle v\rangle-\gamma/2$ doit égaler $v_2$. Les deux combinaisons recherchées sont donc

$$\begin{aligned}
\langle v\rangle&=(v_1+v_2)/2,\\
\gamma&=v_1-v_2.
\end{aligned}$$

**$\gamma$ est une différence de vitesses**, en $\mathrm{m\,s^{-1}}$, tandis que le gradient dans la couche est $\gamma/e$, en $\mathrm{s^{-1}}$.

### Q27
> [!INDICATION]
> Ne pas confondre le dessin du champ dans l’espace physique avec le graphe d’une composante de vitesse en fonction de la hauteur.

#### Solution

**Dans le plan $(x,z)$**, le vecteur vitesse n’a aucune composante verticale. À partir de n’importe quel point de vitesse non nulle, suivre sa tangente conduit donc à une droite horizontale. Pour schématiser le champ, tracer plusieurs de ces droites, avec des flèches plus longues en haut qu’en bas et de longueur intermédiaire dans la zone de mélange.

**Pour le profil**, porter $u_x$ horizontalement et $z$ verticalement. En dessous de $-e/2$, tous les points ont pour abscisse $v_2$. Entre les deux bords, les abscisses augmentent linéairement. Au-dessus de $e/2$, elles restent égales à $v_1$ :

```text
 z ↑                         │ v₁
+e/2                         ●
                          ╱
  0                    ●       (v₁+v₂)/2
                    ╱
−e/2             ●
                 │ v₂
                 └──────────────────→ uₓ
```

Le segment incliné est une partie du **graphe de vitesse** ; aucune particule du champ de base ne monte le long de ce segment.

### Q28
> [!INDICATION]
> Pour l’incompressibilité, examiner la divergence, et non n’importe quelle dérivée de vitesse. Pour le caractère parfait, revenir à la contrainte de Q22.

#### Solution

Dans ce problème bidimensionnel,

$$\operatorname{div}\vec u=\partial_xu_x+\partial_zu_z.$$

Les deux termes sont nuls. La grandeur non nulle dans la zone de mélange est $\partial_z u_x$, qui **ne figure pas dans la divergence**. Il n’y a donc pas d’incompatibilité avec l’incompressibilité, y compris aux raccords où la composante normale reste nulle. Une couche peut en outre être homogène en densité sans avoir une vitesse uniforme. L’ensemble de deux couches de densités différentes n’est évidemment pas un seul milieu homogène.

Pour la viscosité, le même gradient $\partial_z u_x$ est au contraire déterminant. Pour un air réel de viscosité $\eta$, la contrainte tangentielle est nulle dans les deux régions uniformes, mais de module **$\eta|v_1-v_2|/e$ dans la couche de mélange**. C’est donc surtout à l’extérieur que l’on peut négliger les effets visqueux sans autre discussion.

**Nuance :** dans le modèle mathématique strictement parfait, $\eta=0$. Un profil cisaillé y est admissible ; « parfait » ne veut pas dire « sans gradient de vitesse ». Ce qui nécessite une justification physique est de négliger la contrainte dans une zone réelle très mince où le gradient est grand.

**II.C.4) — Effet d’une déformation de l’interface**

### Q29
> [!INDICATION]
> Appliquer Q20 à deux petits tubes, l’un juste au-dessus de la bosse, l’autre juste au-dessous. Que devient l’aire de chacun ?

#### Solution

Les fluides ne traversent pas l’interface. Dans la construction localement stationnaire du sujet, celle-ci guide donc les lignes de courant. D’après Q20, une réduction de section à débit volumique constant exige une augmentation de la norme de la vitesse.

Pour une **bosse vers le haut**, le passage supérieur se resserre : les lignes voisines de l’interface se rapprochent, et le fluide chaud accélère. Le passage inférieur s’élargit : les lignes s’espacent, et le fluide froid ralentit. Pour un **creux**, le passage supérieur s’élargit et le passage inférieur se resserre ; c’est donc le fluide du bas qui accélère.

Pour tracer les lignes sans ambiguïté, voici un **croquis par cotes**, où $a$ est l’amplitude choisie pour le dessin et $a\ll b$. Relier chaque rangée par une courbe lisse dirigée vers l’aval :

| Cote d’une ligne | Loin en amont | À la bosse | Au creux | Loin en aval |
|---|---:|---:|---:|---:|
| Ligne haute éloignée | $2b$ | $2b$ | $2b$ | $2b$ |
| Ligne dans l’air chaud | $b$ | $b+a/2$ | $b-a/2$ | $b$ |
| Interface | $0$ | $a$ | $-a$ | $0$ |
| Ligne dans l’air froid | $-b$ | $-b+a/2$ | $-b-a/2$ | $-b$ |
| Ligne basse éloignée | $-2b$ | $-2b$ | $-2b$ | $-2b$ |

Par exemple, l’écart entre l’interface et sa voisine du haut passe de $b$ à $b-a/2$ à la bosse : c’est bien un **resserrement**, même si les deux lignes se sont déplacées vers le haut.

### Q30
> [!INDICATION]
> Relier la variation de vitesse à la variation de pression sur une même ligne. Faire deux bilans distincts avant de comparer le dessus et le dessous de la bosse.

#### Solution

Comparons, dans chaque couche, la pression locale à la pression de l’écoulement de base à la **même altitude**. Le terme de pesanteur de Q24 étant ainsi pris en compte dans la référence hydrostatique, la modification due à la vitesse $u_i$ s’écrit

$$p_i'=\frac{\rho_i}{2}(v_i^2-u_i^2).$$

Le signe est l’essentiel :

| Déformation | Au-dessus | Au-dessous | Tendance |
|---|---|---|---|
| Bosse | accélération, pression abaissée | ralentissement, pression accrue | poussée vers le haut |
| Creux | ralentissement, pression accrue | accélération, pression abaissée | poussée vers le bas |

Le déséquilibre de pression induit renforce donc la déformation qui lui a donné naissance : **le mécanisme est amplificateur**. C’est une explication qualitative de l’instabilité, pas encore sa loi de croissance.

> [!METHODE]
> Interpréter l’argument comme un test : si l’on imposait la forme déformée et les deux écoulements stationnaires, leurs tendances de pression ne s’équilibreraient pas. Une interface libre doit se mettre en mouvement ; on ne lui attribue pas un saut durable de pression sans tension superficielle. Dans une atmosphère stratifiée réelle, la pesanteur peut aussi s’opposer au déplacement. Elle est écartée dans le calcul de II.D.

## II.D — Condition d’instabilité de l’interface et onde de surface

La nouvelle inconnue est un **mode de perturbation**. L’équation dans chaque demi-espace détermine sa localisation verticale. Le raccord à l’interface détermine la pulsation, donc la propagation et la croissance.

**II.D.1) — Modes de la perturbation**

### Q31
> [!INDICATION]
> Imaginer une ligne dont le vecteur vitesse est partout tangent. Quelle grandeur a précisément été choisie pour rester constante sur cette ligne ?

#### Solution

À chaque instant, une isovaleur de la fonction courant **réelle** est une ligne de courant du champ associé. C’est l’analogue d’une courbe d’altitude constante sur une carte topographique. Le tracé d’une famille d’isovaleurs fournit donc le dessin du champ des directions d’écoulement, sans intégrer une à une les équations de chaque ligne.

On peut le vérifier avec la convention $u_x=\partial_z\Psi$ et $u_z=-\partial_x\Psi$ : le produit $\vec u\cdot\operatorname{grad}\Psi$ est nul, donc le champ est tangent aux niveaux de $\Psi$. Si $\Psi$ désigne la **perturbation**, ses niveaux renseignent sur la perturbation ; pour le champ total, on utilise la somme de la fonction courant de base et de celle de perturbation.

> [!PIEGE]
> Une succession de cartes instantanées n’est pas un ensemble de trajectoires. Une trajectoire suit la même particule au cours du temps ; une ligne de courant est tracée à un instant donné.

### Q32
> [!INDICATION]
> Examiner l’équation de Rayleigh dans un demi-espace ouvert, sans tenter de dériver la discontinuité à l’interface.

#### Solution

Au-dessus de l’interface, $v_b=v_1$ ; au-dessous, $v_b=v_2$. Dans chacun des deux domaines, $v_b''=0$. La dépendance en $z$ de la forme complexe proposée est entièrement contenue dans $\Phi_i$. Après substitution, on trouve

$$(v_i-c)\big(\Phi_i''-k^2\Phi_i\big)\exp[\mathrm i(kx-\omega t)]=0.$$

L’exponentielle n’est pas nulle et l’énoncé exclut $c=v_i$. Ainsi,

$$\boxed{\Phi_i''-k^2\Phi_i=0\quad(i=1,2)}.$$

L’information relative à la discontinuité en $z=0$ ne disparaît pas : elle est portée par les **conditions de raccord**, utilisées après avoir résolu ces deux équations.

### Q33
> [!INDICATION]
> Les deux racines de l’équation caractéristique sont opposées. Le terme exclu en haut n’est pas celui qui est exclu en bas.

#### Solution

L’équation caractéristique est $s^2-k^2=0$. Dans chaque domaine, la solution générale est une combinaison de $\exp(kz)$ et de $\exp(-kz)$. Comme $k>0$ :

- lorsque $z\to+\infty$, le terme en $\exp(kz)$ diverge et doit être absent ;
- lorsque $z\to-\infty$, c’est le terme en $\exp(-kz)$ qui diverge.

Les exponentielles restantes tendent vers 1 quand $z$ tend vers 0. Les constantes demandées sont donc exactement les facteurs multiplicatifs :

$$\begin{aligned}
\Phi_1(z)&=A_1\exp(-kz) && (z>0),\\
\Phi_2(z)&=A_2\exp(kz) && (z<0).
\end{aligned}$$

Le facteur de localisation est $\exp(-k|z|)$ **des deux côtés**. Rien, dans la seule condition de bornitude, n’impose $A_1=A_2$.

### Q34
> [!INDICATION]
> Un système homogène admet toujours la solution nulle. Quelle condition faut-il ajouter pour obtenir une perturbation non nulle ?

> [!INDICATION]
> Pour résoudre le polynôme obtenu, centrer $c$ sur la moyenne des deux vitesses : les termes croisés se simplifient.

#### Solution

Avec l’ordre d’inconnues $(A_1,A_2)$, la matrice est

$$\begin{pmatrix}
-(v_2-c)&v_1-c\\
v_1-c&v_2-c
\end{pmatrix}.$$

Un déterminant non nul ne donnerait **aucune onde**, seulement $A_1=A_2=0$. On doit donc résoudre

$$(v_2-c)^2+(v_1-c)^2=0.$$

Il ne s’agit pas d’une somme de carrés **réels**, car $c$ est complexe. Posons $\langle V\rangle=(v_1+v_2)/2$, $\Gamma=v_1-v_2$ et $q=c-\langle V\rangle$. Les deux carrés sont ceux de $-q-\Gamma/2$ et de $-q+\Gamma/2$. Leur somme vaut $2q^2+\Gamma^2/2$. On en déduit

$$\boxed{c_\pm=\langle V\rangle\pm\mathrm i\,\Gamma/2}.$$

**Point de cohérence pour la suite.** Sans déterminer la normalisation des $A_i$, la première ligne du système fixe leur rapport. Pour $c_+$, $(v_2-c)/(v_1-c)=-\mathrm i$ ; pour $c_-$, il vaut $+\mathrm i$. Il y a donc un **déphasage d’un quart de période** entre les amplitudes complexes des deux couches. On peut rendre l’une réelle par choix de phase, mais pas les deux simultanément. La mention « $\Phi$ réelle » de l’énoncé permet une écriture locale simplifiée ; appliquée globalement en plus du système de raccord, elle ne laisserait que la solution nulle.

### Q35
> [!INDICATION]
> Repartir de la définition de $c$, en gardant le même signe de branche dans tout le calcul.

#### Solution

Puisque $c=\omega/k$ et que $k$ est réel positif, on multiplie chacune des célérités de Q34 par $k$ :

$$\boxed{\omega_\pm=k\langle V\rangle\pm\mathrm i\,k\Gamma/2}.$$

La **partie réelle est commune** aux deux modes, la **partie imaginaire change de signe**. $\Gamma$ est ici une vitesse de cisaillement, prise positive parce que $v_1>v_2$. Le produit $k\Gamma$ a bien la dimension d’une pulsation.

### Q36
> [!INDICATION]
> Développer l’exponentielle en remplaçant $\omega$ par sa partie réelle plus $\mathrm i$ fois sa partie imaginaire. Quel facteur se retrouve dans l’argument du cosinus ?

#### Solution

Avec la convention temporelle du sujet, on a

$$\exp[\mathrm i(kx-\omega t)]=\exp(\omega_{\rm im}t)\exp[\mathrm i(kx-\omega_{\rm re}t)].$$

Dans une couche où $A_i=|A_i|\exp(\mathrm i\varphi_i)$, la partie réelle de la fonction courant devient

$$\Psi_i=|A_i|\exp(-k|z|)\exp(\omega_{\rm im}t)\cos(kx-\omega_{\rm re}t+\varphi_i).$$

Suivons une crête : l’argument du cosinus reste constant, même lorsque l’amplitude de la crête varie. En dérivant cette phase par rapport au temps le long de son déplacement,

$$k\frac{\mathrm dx}{\mathrm dt}-\omega_{\rm re}=0.$$

La **vitesse de phase** est donc

$$\boxed{v_\varphi=\omega_{\rm re}/k=\operatorname{Re}(c)=\langle V\rangle}.$$

> [!PIEGE]
> Le facteur temporel réel est $\exp(+\omega_{\rm im}t)$ et non $\exp(-\omega_{\rm im}t)$. Le signe provient du produit $-\mathrm i\times\mathrm i$ ; il décidera de la branche instable.

### Q37
> [!INDICATION]
> Comparer les vitesses des crêtes des deux branches. Pour le caractère plan, examiner séparément la phase et l’amplitude dans une section $x$ constante.

#### Solution

Les deux modes ont la même partie réelle de pulsation, donc la **même vitesse de phase $\langle V\rangle$**. Si le courant moyen va vers $+x$, les deux modes vont vers $+x$ ; si la moyenne est négative, tous deux se propagent vers $-x$. Si elle est nulle, les figures d’onde ne se déplacent pas. Le signe $\pm$ ne désigne donc pas deux sens opposés de propagation.

Dans chaque couche, à un instant fixé, la phase ne dépend que de $x$. Les **surfaces d’équiphase sont planes**. Cependant deux points de ce plan situés à des distances différentes de l’interface n’ont pas la même amplitude. Ce n’est donc **pas une onde plane uniforme** au sens d’un champ identique sur tout plan transverse : c’est une onde de surface, évanescente en profondeur.

Enfin, la vitesse de phase ne dépend pas de la longueur d’onde : il n’y a **pas de dispersion de phase**. Cela n’empêche pas différents $k$ d’avoir des taux de croissance différents.

**II.D.2) — Croissance et profils**

### Q38
> [!INDICATION]
> Identifier les deux arguments exponentiels sans dimension : celui qui compare la distance à l’interface à une longueur, et celui qui compare le temps à un temps de croissance.

#### Solution

En haut, le facteur de localisation est $\exp(-kz)$ ; en bas, il est $\exp(kz)$. Les comparer à $\exp(-|z|/\delta)$ donne **$\delta=1/k$**. De même, $\omega_{\rm im}=\pm k\Gamma/2$ donne **$\sigma=k\Gamma/2$**.

L’argument de l’oscillation est $\theta=k(x-\langle V\rangle t)$. Dans la convention où l’amplitude de la couche considérée est prise réelle, le facteur demandé est

$$\boxed{F(x,t)=\cos[k(x-\langle V\rangle t)]}.$$

La partie réelle s’y écrit $A_i\exp(-|z|/\delta)F(x,t)\exp(\pm\sigma t)$. Ce produit sépare trois effets mesurables : éloignement par rapport à l’interface, déplacement des crêtes et évolution temporelle de l’enveloppe.

Avec un même choix de l’origine des phases partout, le résultat exact du système fourni est

$$\Psi_i=|A_i|\exp(-|z|/\delta)\cos(\theta+\varphi_i)\exp(\pm\sigma t).$$

Ainsi, l’énoncé donne correctement les **enveloppes** et la **phase de propagation**, mais un même $F$ réel multiplié par deux constantes réelles ne peut pas représenter en même temps le déphasage de raccord de Q34.

### Q39
> [!INDICATION]
> Tester chaque branche en regardant l’amplitude longtemps après l’introduction d’une toute petite perturbation, tant que le modèle linéaire reste applicable.

#### Solution

Une instabilité signifie qu’un écart initial petit est amplifié. Sur la **branche $+$**, le facteur temporel vaut $\exp(+\sigma t)$ : c’est celle à retenir. Sur la **branche $-$**, il vaut $\exp(-\sigma t)$ et la perturbation s’amortit.

Pour $k$ fixé, le taux est

$$\boxed{\sigma=k(v_1-v_2)/2}.$$

Un plus fort écart de vitesse raccourcit donc le temps requis pour obtenir le même facteur d’amplification. Dans le modèle sans pesanteur ni viscosité, tout $\Gamma>0$ donne une branche croissante. Cela ne signifie pas que toute ondulation réelle grandit indéfiniment.

### Q40
> [!INDICATION]
> Ne conserver que le signe sélectionné à Q39. Vérifier les limites à $z\to+\infty$ et $z\to-\infty$ après avoir écrit la réponse.

#### Solution

Avec $\theta=k(x-\langle V\rangle t)$, la fonction courant **réelle**, écrite sans ambiguïté de phase, est

$$\Psi(x,z,t)=
\begin{cases}
\exp(-kz+\sigma t)\operatorname{Re}\!\left(A_1\exp(\mathrm i\theta)\right),&z>0,\\
\exp(kz+\sigma t)\operatorname{Re}\!\left(A_2\exp(\mathrm i\theta)\right),&z<0.
\end{cases}$$

Dans chaque couche séparément, avec sa propre référence de phase, on reconnaît bien la forme **amplitude réelle $\times\,\exp(-k|z|)\exp(\sigma t)\cos\theta$**. Si au contraire on choisit une seule référence et que $A_1$ est pris réel, le facteur oscillant du haut est en cosinus et celui du bas en sinus, car $\operatorname{Re}(-\mathrm i\exp(\mathrm i\theta))=\sin\theta$. Cela conserve les mêmes $k$, $\sigma$ et vitesse de phase des deux côtés.

Pour tout temps fixé, la perturbation s’annule loin de l’interface. À l’inverse, à distance fixée, son **enveloppe** croît : les deux comportements ne se contredisent pas.

### Q41
> [!INDICATION]
> Figer $x$ et $t$ avant de tracer. Dans chaque demi-espace, tout ce qui ne dépend plus de $z$ n’est qu’un coefficient, éventuellement négatif.

> [!INDICATION]
> Marquer sur chaque branche le point où l’ordonnée est divisée par $\mathrm e$ par rapport à sa limite à l’interface.

#### Solution

Notons $C_i(x,t)$ la valeur de la fonction courant en arrivant sur l’interface par le côté $i$. À l’instant choisi, le profil est

$$\Psi_i(z)=C_i(x,t)\exp(-|z|/\delta).$$

Les points suivants fixent le tracé ; on les relie par une exponentielle **séparément dans chaque demi-espace** :

| Position $z$ | Très loin en bas | $-\delta$ | $0^-$ | $0^+$ | $+\delta$ | Très loin en haut |
|---|---:|---:|---:|---:|---:|---:|
| Fonction courant | $0$ | $C_2/\mathrm e$ | $C_2$ | $C_1$ | $C_1/\mathrm e$ | $0$ |

Il n’y a pas lieu de forcer les deux valeurs limites à être égales. Si un $C_i$ est négatif, la branche correspondante est simplement dessinée du côté négatif des ordonnées. **$\delta=\lambda/(2\pi)$** mesure la pénétration verticale de l’onde : à une distance $\delta$ de l’interface, il reste environ 37 % de la valeur de bord, sur le même côté. Les grandes longueurs d’onde pénètrent plus loin.

Au point horizontal fixé, $C_i$ contient à la fois $\exp(\sigma t)$ et un cosinus. Si $\langle V\rangle\ne0$, des crêtes et des creux passent successivement : chaque branche change d’échelle et de signe ; elle peut s’annuler à certains instants. Sa **largeur $\delta$ reste constante** et ses valeurs extrêmes sont contenues dans une enveloppe de plus en plus grande. Si $\langle V\rangle=0$, il n’y a pas cette alternance de passage et seul subsiste le facteur de croissance.

### Q42
> [!INDICATION]
> Cette fois c’est le facteur vertical qui est constant. Suivre à deux instants un même maximum, puis comparer ses positions et ses hauteurs.

#### Solution

Dans une couche et à une hauteur données, le profil est

$$\Psi(x,t)=B(z,t)\cos[k(x-\langle V\rangle t)+\varphi_i],\qquad B(z,t)=|A_i|\exp(-k|z|+\sigma t).$$

À un instant donné, tracer une sinusoïde entre $-B$ et $+B$. En choisissant une crête comme origine locale du dessin, on obtient :

| Distance depuis la crête | $0$ | $\lambda/4$ | $\lambda/2$ | $3\lambda/4$ | $\lambda$ |
|---|---:|---:|---:|---:|---:|
| Ordonnée | $+B$ | $0$ | $-B$ | $0$ | $+B$ |

La distance entre deux crêtes ne change pas : **$\lambda=2\pi/k$**. Au bout de $\Delta t$, la crête s’est déplacée de $\langle V\rangle\Delta t$. Sa hauteur a été multipliée par $\exp(\sigma\Delta t)$. Pour redessiner la courbe, il faut donc effectuer **à la fois une translation horizontale et une amplification verticale**, sans dilater l’axe des $x$.

> [!METHODE]
> Comparer les coupes de Q41 et Q42 : une coupe perpendiculaire à l’interface mesure la distance de pénétration ; une coupe parallèle mesure la longueur d’onde. Pour ce modèle, ces deux longueurs sont liées, mais ne sont pas égales.

**II.D.3) — Temps de développement**

### Q43
> [!INDICATION]
> La photo donne une distance entre crêtes, alors que la loi de croissance fait intervenir $k$. Ne pas confondre la période de passage d’une crête et le temps d’amplification du mode.

> [!INDICATION]
> Étalonner l’image avec une longueur connue. Mesurer plusieurs intervalles à la fois réduit l’incertitude de pointage.

#### Solution

Le temps caractéristique $\tau$ est défini par $\exp(\sigma\tau)=\mathrm e$. Ce n’est pas le temps mis par le vent pour parcourir la photographie. À partir de la loi de croissance,

$$\tau=\frac{2}{k\Gamma}.$$

La longueur lisible en principe sur l’image est $\lambda$, d’où

$$\boxed{\tau=\frac{\lambda}{\pi\Gamma}}.$$

**Mesure à effectuer.** Mesurer, en millimètres sur le tirage ou en pixels, la taille $b$ du repère de 2 km. Mesurer dans la même unité une distance horizontale $d$ entre la première et la dernière de $N+1$ crêtes successives. Il y a $N$ longueurs d’onde, et non $N+1$. L’hypothèse d’échelle commune permet d’écrire $\lambda\simeq(2\ \mathrm{km})d/(Nb)$.

**Exploitation numérique.** Pour $\Gamma\simeq10\ \mathrm{m\,s^{-1}}$,

$$\tau\simeq\frac{2000}{10\pi}\frac{d}{Nb}\ \mathrm s\simeq64\frac{d}{Nb}\ \mathrm s.$$

Autrement dit, **chaque kilomètre de longueur d’onde correspond à environ 32 s de temps de croissance**. Par exemple, *si* l’espacement est comparable à la barre de 2 km, le temps est de l’ordre de la minute. C’est une illustration de l’échelle temporelle, **pas une mesure de l’espacement** sur la photo absente. L’extrait ne permet pas de fixer $d/(Nb)$.

Un temps de quelques dizaines de secondes pour une ondulation kilométrique rend plausible une évolution visible rapide. La comparaison avec le caractère « souvent fugace » reste qualitative : le modèle linéaire calcule la **naissance** du motif ; il n’en calcule ni le déferlement ni la disparition.

## Bilan

- **Changer d’échelle sans perdre les unités.** Le passage de la liaison au photon exige $N_A$ ; le passage de l’absorption à une profondeur optique exige une hauteur en mètres ; le passage d’une fraction d’ozone à une concentration exige la concentration totale de l’air.
- **Identifier ce qui est conservé.** Avant saturation, c’est le rapport de mélange réel, pas l’humidité relative. Dans un tube, c’est d’abord le débit massique ; la conservation du débit volumique demande la constance de la densité. La constante de Bernoulli est attachée à une ligne de courant.
- **Lire une pulsation complexe.** Avec la convention du sujet, $\operatorname{Re}(\omega)/k$ déplace la phase et $\operatorname{Im}(\omega)$ fait croître ou décroître l’amplitude. Une propagation non dispersive peut s’accompagner d’une amplification qui dépend fortement de $k$.
- **Contrôler ce que mesure une image.** Une altitude n’est pas une épaisseur, une base de condensation n’est pas le centre du nuage, et une barre d’échelle n’est pas une longueur d’onde. Le bon résultat, lorsqu’une cote manque, est une relation chiffrée à appliquer à la mesure, non une lecture inventée.
