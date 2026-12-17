# Mines-Ponts PSI — Chimie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/96a8aa0cdb1547679fc5f301d1a374352894e222#diff-d37a496caeeddd35e5e9448295a133e353b113b75995b265194a696414e66242) |

## Présentation du sujet

Cette épreuve de 1 h 30, sans calculatrice, suit l’uranium à travers plusieurs transformations. Les **cinq parties indépendantes** ne demandent pas de connaître l’industrie nucléaire : il faut choisir, pour chaque question, le modèle de chimie approprié.

| Questions | Objet de l’étude | Outils utiles |
|---|---|---|
| Q1 à Q5 | Le dioxyde d’uranium cristallisé | Moyenne isotopique, coordonnées dans une maille, tangence, comptage |
| Q6 à Q13 | Le dosage de l’uranium avant l’obtention du trioxyde | Diagrammes potentiel-pH, précipitation, demi-équations, constante de titrage |
| Q14 à Q17 | La réduction du trioxyde par l’ammoniac | Loi de Hess, entropie de réaction, relation de van ’t Hoff |
| Q18 | La réduction du trioxyde par le carbone | Lecture d’une courbe de masse et de sa dérivée |
| Q19 | L’équilibre de formation du tétrafluorure | Activités, pressions partielles, loi de Dalton |

**Organisation possible.** Réserver environ 20 minutes à la maille, 35 minutes au dosage et à la calcination, 20 minutes à la thermodynamique de la réduction, puis 10 minutes aux deux dernières questions. Il reste 5 minutes pour vérifier charges, signes et unités. La lecture des diagrammes est le passage le plus délicat : un blocage en Q6 ne doit pas empêcher de traiter Q13 à Q19.

## Partie I — Étude du dioxyde d’uranium

Le dessin de Q2 sert trois fois : pour trouver une distance en Q3, pour compter des voisins en Q4 et pour calculer la masse d’une maille en Q5. On travaille sur le cube conventionnel du réseau cubique à faces centrées.

### Q1
> [!INDICATION]
> Imaginer un échantillon d’une mole d’atomes d’uranium naturel. Comment cette mole se répartit-elle entre les isotopes ?

#### Solution

Si $x_A$ est la fraction des atomes qui ont le nombre de masse $A$, une mole du mélange contient $x_A$ mole de cet isotope. Sa contribution à la masse est donc $x_A M_A$. Les abondances données sont des pourcentages en nombre ; leur somme, à cause de l’arrondi, vaut 99,995 %. En les notant $p_A$, on écrit :

$$M(\mathrm U)=\frac{\sum_A p_A M_A}{\sum_A p_A}.$$

Les nombres de masse donnent ici les estimations $M_A\simeq A\ \mathrm{g\,mol^{-1}}$. L’application numérique est :

$$M(\mathrm U)\simeq\frac{238\times99{,}27+235\times0{,}72+234\times0{,}005}{99{,}995}\ \mathrm{g\,mol^{-1}}.$$

$$\boxed{M(\mathrm U)\simeq238\ \mathrm{g\,mol^{-1}}}$$

**Contrôle mental.** Avant arrondi, la moyenne doit être légèrement inférieure à 238 : les deux isotopes minoritaires sont plus légers, mais représentent ensemble moins de 1 % des atomes.

### Q2
> [!INDICATION]
> Dessiner d’abord le réseau d’une seule espèce. Distinguer les centres des faces du centre du cube.

> [!INDICATION]
> Dans un petit cube d’arête $a/2$ adjacent à un sommet, chercher le point équidistant de ce sommet et des centres des trois faces voisines.

#### Solution

On place les ions $\mathrm{U^{4+}}$ aux huit sommets et aux six centres de faces. Le site tétraédrique le plus proche de l’origine est en $(1/4,1/4,1/4)$, en prenant $a$ pour unité. Les sites équivalents s’obtiennent en choisissant indépendamment $1/4$ ou $3/4$ pour chacune des trois coordonnées. Ils sont tous occupés par $\mathrm{O^{2-}}$.

Voici la **maille représentée par plans successifs**. Une lettre U désigne un ion uranium(IV), une lettre O un ion oxyde et un point une position vide. Le pas de la grille dans chaque plan est $a/4$.

```text
z/a = 0 ou 1       z/a = 1/4 ou 3/4       z/a = 1/2
U . . . U          . . . . .              . . U . .
. . . . .          . O . O .              . . . . .
. . U . .          . . . . .              U . . . U
. . . . .          . O . O .              . . . . .
U . . . U          . . . . .              . . U . .
```

> [!PIEGE]
> Le centre de la grande maille est vide. Ce sont les centres des **huit petits cubes** qui représentent les sites tétraédriques du réseau cubique à faces centrées.

### Q3
> [!INDICATION]
> Repérer deux ions de charges opposées qui sont plus proches voisins. Sur quelle diagonale se trouve le segment qui joint leurs centres ?

#### Solution

Prenons l’ion uranium à l’origine et l’ion oxyde en $(a/4,a/4,a/4)$, cette fois en coordonnées de longueur. La distance entre leurs centres est :

$$d=\sqrt{(a/4)^2+(a/4)^2+(a/4)^2}=\frac{\sqrt 3}{4}a.$$

Dans le modèle ionique de sphères tangentes, cette distance vaut $r_++r_-$. Il vient :

$$a=\frac{4}{\sqrt 3}(r_++r_-).$$

On peut faire le calcul de tête : le facteur géométrique est voisin de $2{,}3$ et la somme des rayons vaut $230\ \mathrm{pm}$. D’où :

$$\boxed{a\simeq530\ \mathrm{pm}}$$

Vérifions l’absence de recouvrement entre ions de même charge. La distance minimale entre deux ions oxyde est $a/2\simeq265\ \mathrm{pm}$, supérieure à $2r_-=240\ \mathrm{pm}$. Entre deux ions uranium, c’est $a/\sqrt 2\simeq375\ \mathrm{pm}$, supérieure à $2r_+=220\ \mathrm{pm}$. Le contact uranium–oxygène est donc compatible avec le modèle.

> [!PIEGE]
> La présence d’un réseau cubique à faces centrées d’ions uranium n’implique pas que deux ions uranium soient tangents le long d’une diagonale de face. C’est le contact uranium–oxygène qui fixe ici la distance.

### Q4
> [!INDICATION]
> Séparer trois comptages : les ions qui appartiennent en propre à la maille, les voisins d’un ion donné et les volumes des sphères.

> [!INDICATION]
> Pour la coordinence d’un ion placé à un sommet, prolonger mentalement le dessin dans les mailles adjacentes.

#### Solution

**Population de la maille.** Un sommet est commun à huit cubes, une face à deux. Pour l’uranium, le nombre d’ions en propre est donc :

$$N_+=8\times\frac18+6\times\frac12=4.$$

Les huit ions oxyde sont entièrement à l’intérieur, donc **$N_-=8$**. On retrouve le rapport de composition de $\mathrm{UO_2}$ et la neutralité de la maille.

**Coordinences.** Autour de l’ion oxyde en $(1/4,1/4,1/4)$, le sommet à l’origine et les centres des trois faces voisines forment un tétraèdre : il a **quatre voisins uranium**. Réciproquement, autour de cet ion uranium, les positions $(\pm1/4,\pm1/4,\pm1/4)$ forment un cube : il a **huit voisins oxyde**. Le nombre de contacts est bien le même, qu’on les compte depuis les quatre cations ou depuis les huit anions.

**Compacité.** On additionne les volumes des sphères, en utilisant les populations en propre :

$$C=\frac{4(4\pi r_+^3/3)+8(4\pi r_-^3/3)}{a^3}.$$

Les rayons et l’arête peuvent rester en picomètres, puisque seules interviennent des quotients de volumes. En employant les approximations numériques imposées pour le calcul à la main :

$$\boxed{C\simeq\frac{4(4\times1{,}3+8\times1{,}7)}{150}\simeq0{,}50}$$

Un calcul conservant $\pi$ et les cubes non arrondis donne environ $0{,}535$. L’écart vient des arrondis de l’annexe, non du dénombrement des ions.

### Q5
> [!INDICATION]
> Calculer d’abord la masse molaire du motif chimique. Combien de ces motifs faut-il pour obtenir la masse d’une maille ?

#### Solution

La masse molaire de $\mathrm{UO_2}$ vaut approximativement $238+2\times16=270$ en $\mathrm{g\,mol^{-1}}$. Il faut diviser cette masse molaire par la constante d’Avogadro pour passer à la masse d’un motif, puis multiplier par quatre. La formule littérale est donc :

$$\rho=\frac{4M(\mathrm{UO_2})}{\mathcal N_A a^3}.$$

En unités SI, les deux termes du quotient sont :

$$m_{\text{maille}}\simeq\frac{4\times0{,}270}{6\times10^{23}}\ \mathrm{kg}\simeq1{,}8\times10^{-24}\ \mathrm{kg}.$$

$$V_{\text{maille}}\simeq(5{,}3\times10^{-10}\ \mathrm m)^3\simeq1{,}5\times10^{-28}\ \mathrm{m^3}.$$

$$\boxed{\rho\simeq1{,}2\times10^4\ \mathrm{kg\,m^{-3}}}$$

> [!METHODE]
> Une autre vérification consiste à exprimer le résultat en $\mathrm{g\,cm^{-3}}$ : on trouve environ 12. La compacité de Q4 n’est pas un facteur supplémentaire à appliquer : le dénominateur est déjà le volume du cube entier, vides compris.

## Partie II — Obtention du trioxyde d’uranium

Le titrage est indirect : le réactif introduit à la burette ne dose pas l’uranyle initial, mais la forme obtenue après réduction. Le diagramme de l’uranium identifie cette forme ; celui du chrome explique pourquoi il faut éliminer l’excès de réducteur.

### Q6
> [!INDICATION]
> À pH fixé et très acide, classer les espèces par nombre d’oxydation. Pour l’ion uranyle, ne pas confondre charge de l’ion et nombre d’oxydation de l’uranium.

> [!INDICATION]
> Chercher ensuite, de part et d’autre de chaque frontière verticale, deux formes d’un même degré d’oxydation.

#### Solution

Dans $\mathrm{UO_2^{2+}}$, les deux oxygènes au degré $-\mathrm{II}$ contribuent pour $-4$ à la charge. L’uranium y est donc au degré $+\mathrm{VI}$. C’est la forme dissoute la plus oxydée de la liste. En parcourant le diagramme de haut en bas en milieu acide, on trouve ensuite les degrés IV, III et enfin le métal au degré zéro. Cela fixe A, C, E et F.

L’augmentation du pH favorise la précipitation des hydroxydes. Une frontière de précipitation est verticale parce que l’équilibre correspondant ne met pas d’électrons en jeu. B est ainsi la forme précipitée associée à A, et D celle associée à C.

| Domaine | Attribution | Nature du domaine |
|---|---|---|
| A | $\mathrm{UO_2^{2+}}$, uranium(VI) | Prédominance en solution |
| B | $\mathrm{UO_2(OH)_2}$, uranium(VI) | Existence du solide |
| C | $\mathrm{U^{4+}}$, uranium(IV) | Prédominance en solution |
| D | $\mathrm{U(OH)_4}$, uranium(IV) | Existence du solide |
| E | $\mathrm{U^{3+}}$, uranium(III) | Prédominance en solution |
| F | $\mathrm U$, uranium(0) | Existence du métal |

Il y a bien **six domaines pour sept espèces envisagées** : $\mathrm{U(OH)_3}$ n’acquiert pas de domaine d’existence. On peut le vérifier à l’aide des constantes de solubilité, comme indiqué en Q8.

### Q7
> [!INDICATION]
> Équilibrer la demi-équation de réduction en milieu acide : oxygène avec l’eau, hydrogène avec les protons, puis charge avec les électrons.

> [!INDICATION]
> Dans la formule de Nernst, repérer l’exposant de l’activité des protons et le nombre d’électrons au dénominateur.

#### Solution

Le passage de U(VI) à U(IV) consomme deux électrons. En équilibrant également l’oxygène et l’hydrogène, on obtient :

$$\mathrm{UO_2^{2+}}+4\,\mathrm{H^+}+2\,\mathrm{e^-}\rightleftharpoons\mathrm{U^{4+}}+2\,\mathrm{H_2O}.$$

L’eau liquide a une activité prise égale à 1. À 298 K, le potentiel est :

$$E=E^\circ+\frac{0{,}06\ \mathrm V}{2}\log_{10}\!\left(\frac{a(\mathrm{UO_2^{2+}})\,a(\mathrm{H^+})^4}{a(\mathrm{U^{4+}})}\right).$$

Sur la frontière A/C, le rapport des activités des deux espèces d’uranium vaut 1. Le logarithme restant vaut $-4\,\mathrm{pH}$. Avec le potentiel standard de l’annexe 4 :

$$E_{\mathrm{A/C}}\simeq(0{,}30-0{,}12\,\mathrm{pH})\ \mathrm V.$$

**La pente est donc de $-0{,}12\ \mathrm V$ par unité de pH.** Le signe se contrôle : la demi-réaction de réduction consomme des protons ; lorsque le milieu en contient moins, le potentiel du couple diminue.

### Q8
> [!INDICATION]
> Écrire le produit de solubilité de chacun des deux hydroxydes effectivement en jeu. L’exposant de l’activité de l’ion hydroxyde dépend de la formule du solide.

> [!INDICATION]
> Utiliser la convention de concentration de la figure avant de prendre le logarithme. Le premier résultat obtenu est un pOH, pas un pH.

#### Solution

Adoptons pour les solutés l’approximation $a_i=[i]/c^\circ$, avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$. À la limite d’apparition du solide, le produit ionique atteint $K_s$. La concentration conventionnelle imposée par la figure rend l’activité du cation égale à 1.

**Frontière A/B.** La dissolution de $\mathrm{UO_2(OH)_2}$ libère l’ion uranyle et deux ions hydroxyde :

$$K_s=a(\mathrm{UO_2^{2+}})\,a(\mathrm{OH^-})^2.$$

Il faut donc $2\,\mathrm{pOH}=24$. En utilisant $\mathrm{pH}+\mathrm{pOH}=14$ à 298 K :

$$\boxed{\mathrm{pH}_{\mathrm{A/B}}=2{,}0}$$

**Frontière C/D.** Pour $\mathrm{U(OH)_4}$, le produit de solubilité s’écrit :

$$K_s=a(\mathrm{U^{4+}})\,a(\mathrm{OH^-})^4.$$

Cette fois, $4\,\mathrm{pOH}=49$. Il vient :

$$\boxed{\mathrm{pH}_{\mathrm{C/D}}=14-\frac{49}{4}=1{,}75}$$

**Vérification du cas de l’uranium(III).** La précipitation de $\mathrm{U(OH)_3}$ à partir du cation d’activité 1 demanderait un pH de $14-19/3\simeq7{,}7$. Or, en présence de $\mathrm{U(OH)_4(s)}$, la solubilité fixe $a(\mathrm{U^{4+}})=10^{7-4\,\mathrm{pH}}$. Sur la frontière avec $\mathrm{U^{3+}}$ d’activité 1, Nernst donne alors :

$$E_{\mathrm{IV/III}}\simeq\bigl[-0{,}6+0{,}06(7-4\,\mathrm{pH})\bigr]\ \mathrm V.$$

Cette droite rejoint la frontière $\mathrm{U^{3+}/U}$ à $-1{,}8\ \mathrm V$ dès $\mathrm{pH}\simeq6{,}8$. Le domaine de l’uranium(III) se ferme donc **avant** le seuil de précipitation calculé.

### Q9
> [!INDICATION]
> Se placer du côté acide des deux diagrammes. À la hauteur de la frontière entre les deux ions du chrome, dans quel domaine de l’uranium se trouve-t-on ?

#### Solution

Le milieu sulfurique est très acide : c’est la partie des diagrammes où figurent les cations dissous qui importe. La frontière chrome(III)/chrome(II) se situe entre la frontière uranyle/uranium(IV), plus haute, et la frontière uranium(IV)/uranium(III), plus basse.

L’uranyle et le chrome(II) n’ont donc pas de domaine commun : le chrome(II) réduit l’uranyle. Les produits compatibles sont **$\mathrm{U^{4+}}$ pour l’uranium et $\mathrm{Cr^{3+}}$ pour le chrome ayant réagi**. La réduction de l’uranium ne se poursuit pas de manière appréciable jusqu’au degré III. Du chrome(II) reste présent parce que le document précise qu’on en ajoute un léger excès.

> [!METHODE]
> Une superposition se lit à **pH commun**. Comparer les domaines des réactifs permet de prévoir la transformation ; examiner ceux des produits permet de déterminer à quel degré d’oxydation elle s’arrête.

### Q10
> [!INDICATION]
> Identifier le rôle du dioxygène vis-à-vis du réducteur en excès. Relier ensuite le point d’arrêt au changement de couleur décrit.

#### Solution

Le dioxygène joue le rôle d’oxydant. **Le chrome(II) restant est transformé en chrome(III).** Lorsque la solution ne maintient plus la phénosafranine sous sa forme réduite incolore, la forme oxydée rouge réapparaît.

L’intérêt pour le dosage est d’éliminer un réducteur qui consommerait lui aussi du permanganate. Le protocole prévoit un barbotage bref ; la suite du dosage considère l’uranium(IV) comme disponible. Il n’est pas nécessaire de supposer que toute oxydation de l’uranium(IV) par l’air serait thermodynamiquement impossible.

### Q11
> [!INDICATION]
> Partir de la forme de l’uranium présente **après** les étapes 1 et 2, et non de celle que contenait la solution initiale.

> [!INDICATION]
> Écrire séparément les deux demi-équations. Ne simplifier les protons et l’eau qu’après avoir égalisé les nombres d’électrons.

#### Solution

L’uranium(IV) est oxydé selon :

$$\mathrm{U^{4+}}+2\,\mathrm{H_2O}\longrightarrow\mathrm{UO_2^{2+}}+4\,\mathrm{H^+}+2\,\mathrm{e^-}.$$

En milieu acide, le permanganate est réduit selon :

$$\mathrm{MnO_4^-}+8\,\mathrm{H^+}+5\,\mathrm{e^-}\longrightarrow\mathrm{Mn^{2+}}+4\,\mathrm{H_2O}.$$

On multiplie la première demi-équation par cinq et la seconde par deux. Après élimination des dix électrons, il reste deux molécules d’eau à gauche et quatre protons à droite :

$$\boxed{5\,\mathrm{U^{4+}}+2\,\mathrm{MnO_4^-}+2\,\mathrm{H_2O}\longrightarrow5\,\mathrm{UO_2^{2+}}+2\,\mathrm{Mn^{2+}}+4\,\mathrm{H^+}}$$

La charge totale vaut $+18$ de chaque côté. La stœchiométrie explique l’exploitation du titrage : à l’équivalence, la quantité d’uranium dosée vaut **cinq demis de la quantité de permanganate versée**.

### Q12
> [!INDICATION]
> Exprimer l’enthalpie libre standard de la même réaction de deux façons, d’une part avec les potentiels standard, d’autre part avec la constante d’équilibre.

#### Solution

Pour la réaction telle qu’elle est écrite en Q11, $n=10$ électrons sont transférés. La différence de potentiel standard se prend dans le sens « couple dont l’oxydant est réduit, moins couple dont le réducteur est oxydé » :

$$\Delta E^\circ=E^\circ(\mathrm{MnO_4^-}/\mathrm{Mn^{2+}})-E^\circ(\mathrm{UO_2^{2+}}/\mathrm{U^{4+}})=1{,}2\ \mathrm V.$$

En identifiant $-nF\Delta E^\circ$ et $-RT\ln K^\circ$, puis en passant au logarithme décimal à 298 K, on trouve :

$$\log_{10}K^\circ\simeq\frac{10\times1{,}2}{0{,}06}=200.$$

$$\boxed{K^\circ\simeq10^{200}}$$

Cette constante, sans unité, est suffisamment grande pour considérer la réaction de dosage comme totale.

> [!PIEGE]
> On multiplie des **demi-équations**, pas des potentiels. Le nombre d’électrons intervient une seule fois, dans le facteur $nF$ ; il dépend de l’écriture stœchiométrique choisie.

### Q13
> [!INDICATION]
> Fixer les coefficients des produits imposés en conservant d’abord l’uranium et l’azote. Faire ensuite le bilan de l’hydrogène et de l’oxygène.

#### Solution

Une unité de diuranate contient deux atomes d’uranium, d’où deux unités de $\mathrm{UO_3}$. Les deux atomes d’azote se retrouvent dans deux molécules de $\mathrm{NH_3}$. Sur les huit hydrogènes initiaux, il en reste alors deux ; sur les sept oxygènes, il en reste un. Le dernier produit est de l’eau, sous forme de vapeur lors de la calcination :

$$\boxed{\mathrm{(NH_4)_2U_2O_7(s)}\longrightarrow2\,\mathrm{UO_3(s)}+2\,\mathrm{NH_3(g)}+\mathrm{H_2O(g)}}$$

## Partie III — Réduction du trioxyde d’uranium par l’ammoniac

La réaction 1 est écrite pour trois moles de trioxyde et deux moles d’ammoniac. Toutes les grandeurs **de réaction** calculées ci-dessous se rapportent à cette écriture, non à une mole de trioxyde isolément.

### Q14
> [!INDICATION]
> Appliquer la loi de Hess en séparant sur deux colonnes les produits et les réactifs. Tenir compte de l’état physique de l’eau.

> [!INDICATION]
> Pour comparer haute et basse température, chercher le signe de la dérivée de $\ln K_1^\circ$.

#### Solution

La réaction forme trois moles de $\mathrm{UO_2(s)}$, une mole de $\mathrm{N_2(g)}$ et trois moles de vapeur d’eau. La somme des enthalpies standard de formation correspondantes, en $\mathrm{kJ\,mol^{-1}}$ de réaction, vaut :

$$3(-1100)+0+3(-240)=-4020.$$

Pour les trois moles de $\mathrm{UO_3(s)}$ et les deux moles de $\mathrm{NH_3(g)}$ consommées, elle vaut :

$$3(-1200)+2(-47)=-3694.$$

La loi de Hess donne la différence « produits moins réactifs » :

$$\boxed{\Delta_\mathrm r H_1^\circ(298\ \mathrm K)=-4020-(-3694)=-326\ \mathrm{kJ\,mol^{-1}}}$$

La relation de van ’t Hoff permet alors de conclure sans calculer $K_1^\circ$ :

$$\frac{\mathrm d\ln K_1^\circ}{\mathrm dT}=\frac{\Delta_\mathrm r H_1^\circ}{RT^2}.$$

Le dénominateur est positif et l’enthalpie de réaction est négative. **Chauffer diminue donc la constante d’équilibre ; une température basse favorise la formation de $\mathrm{UO_2}$ du point de vue thermodynamique.** Cela ne préjuge pas de la vitesse de réduction.

### Q15
> [!INDICATION]
> Appliquer aux entropies molaires le même bilan stœchiométrique qu’aux enthalpies de formation. Vérifier la donnée à utiliser pour le diazote.

#### Solution

Cette fois, les données sont les entropies molaires standard $S_{m,i}^\circ$. La formule est $\Delta_\mathrm r S_1^\circ=\sum_i\nu_i S_{m,i}^\circ$, avec des coefficients positifs pour les produits et négatifs pour les réactifs. En $\mathrm{J\,mol^{-1}\,K^{-1}}$, les produits apportent $3\times80+190+3\times190=1000$, contre $3\times100+2\times190=680$ pour les réactifs. Ainsi :

$$\boxed{\Delta_\mathrm r S_1^\circ(298\ \mathrm K)=+320\ \mathrm{J\,mol^{-1}\,K^{-1}}}$$

Le signe positif est cohérent avec le bilan gazeux : on passe de deux moles de gaz à quatre.

> [!PIEGE]
> À 298 K, l’enthalpie standard **de formation** du diazote gazeux est nulle par convention. Son **entropie molaire standard** ne l’est pas : il faut conserver le terme du diazote en Q15.

### Q16
> [!INDICATION]
> Avant de combiner enthalpie et entropie, ramener les deux grandeurs au joule ou au kilojoule. Utiliser la température absolue.

#### Solution

À une même température, la définition de l’enthalpie libre conduit à :

$$\Delta_\mathrm r G_1^\circ(T)=\Delta_\mathrm r H_1^\circ(T)-T\Delta_\mathrm r S_1^\circ(T).$$

L’hypothèse de l’énoncé permet de remplacer les deux grandeurs du membre de droite par leurs valeurs à 298 K. L’entropie de réaction vaut $0{,}320\ \mathrm{kJ\,mol^{-1}\,K^{-1}}$. On obtient donc :

$$\boxed{\Delta_\mathrm r G_1^\circ(T)=\left(-326-0{,}320\,\frac{T}{\mathrm K}\right)\mathrm{kJ\,mol^{-1}}}$$

Les deux termes sont négatifs : dans ce modèle, il n’y a pas de température positive à laquelle $\Delta_\mathrm r G_1^\circ$ change de signe.

### Q17
> [!INDICATION]
> Calculer d’abord $\Delta_\mathrm r G_1^\circ$ à la température demandée. Pour estimer une très grande constante sans calculatrice, passer de son logarithme népérien à son logarithme décimal.

#### Solution

À 900 K, le terme entropique $T\Delta_\mathrm r S_1^\circ$ vaut $288\ \mathrm{kJ\,mol^{-1}}$, d’où :

$$\Delta_\mathrm r G_1^\circ(900\ \mathrm K)=-614\ \mathrm{kJ\,mol^{-1}}.$$

La relation $\Delta_\mathrm r G_1^\circ=-RT\ln K_1^\circ$ demande des unités cohérentes. Avec $R\simeq8\ \mathrm{J\,mol^{-1}\,K^{-1}}$, on calcule :

$$
\begin{aligned}
\ln K_1^\circ&\simeq\frac{614\,000}{8\times900}\simeq85,\\
\log_{10}K_1^\circ&\simeq\frac{85}{2{,}3}\simeq37.
\end{aligned}
$$

$$\boxed{K_1^\circ(900\ \mathrm K)\simeq10^{37}}$$

**La réduction est très favorable à 900 K** : pour des activités gazeuses voisines de l’unité, le quotient de réaction est très inférieur à la constante d’équilibre.

> [!METHODE]
> Distinguer la **valeur** de $K^\circ$ de son **sens de variation**. Il n’y a pas contradiction entre Q14 et Q17 : une constante qui diminue avec la température peut encore être immense à 900 K.

## Partie IV — Réduction du trioxyde d’uranium par le carbone solide

La thermogravimétrie suit la masse de l’échantillon pendant la chauffe. Ici, une perte de masse peut renseigner sur une transformation entre solides parce que celle-ci libère un gaz qui quitte l’échantillon.

### Q18
> [!INDICATION]
> Parmi les deux réactions attribuées aux pics, laquelle produit effectivement le dioxyde ? Sur la figure, distinguer la courbe de masse et la courbe de vitesse.

> [!INDICATION]
> Une hauteur de pic et une marche de perte de masse n’ont pas la même signification. Laquelle comparer pour discuter la vitesse maximale ? Et pour discuter la quantité transformée ?

#### Solution

Il faut d’abord **identifier le bon événement** :

| Température du pic | Transformation suivie | Perte attribuée dans le mélange broyé |
|---|---|---|
| 440 °C | Formation de l’intermédiaire $\mathrm{U_3O_8}$ à partir du trioxyde | 2,3 % |
| 590 °C | Formation de $\mathrm{UO_2}$ à partir de $\mathrm{U_3O_8}$ | 4,7 % |

C’est donc l’événement vers **590 °C** qui répond à la question. Lors de cette étape, une mole de $\mathrm{CO_2}$ quitte l’échantillon pour trois moles de $\mathrm{UO_2}$ formées. Sur la figure 3, le pic de vitesse de perte de masse à cette température atteint environ $-0{,}3\,\%/\mathrm{min}$ pour le mélange broyé, contre environ $-0{,}1\,\%/\mathrm{min}$ pour le mélange non broyé. La courbe de masse du mélange broyé se stabilise peu après la marche de 4,7 %, tandis que le mélange non broyé continue de perdre progressivement de la masse.

La perte de masse est proportionnelle à la quantité de dioxyde formée au cours de cette étape. Le pic plus marqué en valeur absolue montre que **le broyage accélère la formation du dioxyde**. En fragmentant et en mélangeant les grains, on multiplie les interfaces oxyde–carbone où la réaction peut se produire et on raccourcit les distances de diffusion.

> [!PIEGE]
> Le rapport $4{,}7/2{,}3$ compare deux étapes du **même échantillon broyé**. Sur la courbe du mélange non broyé, le pic voisin à 550 °C et la baisse progressive de la masse rendent difficile la mesure de la seule perte de masse associée à l’étape de 590 °C.

## Partie V — Obtention du tétrafluorure d’uranium

Cette dernière question ne demande aucune donnée thermochimique. La composition du gaz **à l’équilibre** permet de calculer directement la constante.

### Q19
> [!INDICATION]
> Écrire le quotient de la réaction 2 avec des activités sans dimension. Quelles espèces y contribuent numériquement ?

> [!INDICATION]
> Le rapport des pressions partielles donne une relation entre deux inconnues. Utiliser la pression totale du gaz sortant pour obtenir la seconde.

#### Solution

Pour la réaction qui consomme quatre $\mathrm{HF(g)}$ et forme deux $\mathrm{H_2O(g)}$, les activités des deux solides purs valent 1. L’activité d’un gaz parfait est sa pression partielle divisée par la pression standard. Le quotient à l’équilibre est donc :

$$K_2^\circ=\frac{(p_{\mathrm{H_2O}}/p^\circ)^2}{(p_{\mathrm{HF}}/p^\circ)^4}.$$

Aucun gaz diluant n’étant indiqué, le mélange gazeux sortant est binaire. Sa pression totale est $P=p_{\mathrm{H_2O}}+p_{\mathrm{HF}}$. La mesure donne $p_{\mathrm{HF}}=x\,p_{\mathrm{H_2O}}$. Il s’ensuit :

$$
\begin{aligned}
p_{\mathrm{H_2O}}&=\frac{P}{1+x},\\
p_{\mathrm{HF}}&=\frac{xP}{1+x}.
\end{aligned}
$$

En reportant dans le quotient :

$$K_2^\circ=\left(\frac{p^\circ}{P}\right)^2\frac{(1+x)^2}{x^4}.$$

La pression totale est la pression standard. Pour $x=10^{-2}$, le facteur $(1+x)^2$ est voisin de 1, alors que $x^4$ vaut $10^{-8}$. D’où :

$$\boxed{K_2^\circ(200\ ^\circ\mathrm C)\simeq1{,}0\times10^8}$$

> [!PIEGE]
> Les exposants de la vapeur d’eau et de HF sont différents. Le quotient n’est donc pas simplement une puissance de leur rapport : il faut utiliser la pression totale. La constante finale, elle, n’a pas d’unité.

## Bilan

- **Maille ionique :** les coordonnées des centres fournissent la distance de contact ; le partage des ions entre mailles fournit la population. La coordinence compte des voisins et non des fractions d’ions.
- **Diagrammes potentiel-pH :** distinguer changement de nombre d’oxydation et changement de phase. Pour prévoir une réaction entre deux éléments, comparer leurs domaines au pH effectif de la solution.
- **Titrage rédox :** vérifier à la fois les espèces disponibles avant le titrage, le bilan des charges et le nombre d’électrons. Le même bilan stœchiométrique commande la relation à l’équivalence et le calcul de $K^\circ$.
- **Thermodynamique et cinétique :** le signe de $\Delta_\mathrm r H^\circ$ règle la variation de $K^\circ$ avec la température ; la valeur de $\Delta_\mathrm r G^\circ$ permet de calculer $K^\circ$. Ni l’une ni l’autre ne donne la vitesse d’une transformation entre poudres.
