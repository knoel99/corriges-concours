# Mines-Ponts MP — Chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c387543db1c182624b27f16e3400be058e747eee#diff-21e60f60d735f1afb9ee627af190018b1cc10f7f86351938342f85e59a9b9cd8) |

## Présentation du sujet

Le fil conducteur est l’énergie, mais les trois parties sont indépendantes. Chacune demande de choisir **ce que l’on compte** : des atomes ou des molécules pour l’hydrogène, des électrons pour la pile, des quantités d’oxydant introduit et restant pour le dosage.

| Partie | Questions | Notions mobilisées |
|---|---|---|
| La filière hydrogène | Q1 à Q9 | Configuration électronique, Lewis, stœchiométrie, géométrie et population d’une maille |
| Piles zinc–air | Q10 à Q15 | Demi-équations, potentiels, thermodynamique de réaction, charge et énergie |
| Énergie du sportif | Q16 à Q20 | Nombres d’oxydation, diagramme potentiel–pH, loi de Nernst, dosage en retour |

**Gestion des 90 minutes.** On peut consacrer 35 minutes à la première partie, 25 à la pile, 25 au dosage et garder 5 minutes pour les vérifications. Q1 à Q4, Q10 à Q11 et Q16 sont des points d’entrée courts. Les questions à travailler au brouillon sont surtout Q7, où il faut prolonger la maille au-delà d’une face, et Q20, où le volume équivalent ne mesure pas directement le glucose. Sans calculatrice, les expressions littérales permettent de différer les arrondis jusqu’au dernier calcul.

## Partie 1. La filière hydrogène

On étudie d’abord l’ion qui libère le gaz. Pour le stockage, on change d’échelle : la géométrie d’une seule maille doit permettre de calculer le volume d’alliage nécessaire pour un échantillon macroscopique.

**Production de dihydrogène par hydrolyse catalytique du tétrahydruroborate de sodium**

### Q1
> [!INDICATION]
> Remplir les sous-couches dans l’ordre d’énergie croissante jusqu’à épuiser les électrons de l’atome neutre.

> [!INDICATION]
> Isoler la couche externe. Pour deux électrons d’une même orbitale, lequel des quatre nombres quantiques doit différer ?

#### Solution

Avec $Z=5$, le bore possède cinq électrons. Les sous-couches $1s$ puis $2s$ accueillent chacune deux électrons ; le dernier entre dans une orbitale $2p$. D’où :

$$\boxed{1s^2\,2s^2\,2p^1}$$

Les deux électrons $1s$ sont des électrons de cœur. **Les trois électrons de valence** ont pour nombre quantique principal $n=2$. Voici un choix de quadruplets :

| Électron | $n$ | $\ell$ | $m_\ell$ | $m_s$ |
|---|---:|---:|---:|---:|
| Premier $2s$ | 2 | 0 | 0 | $+1/2$ |
| Second $2s$ | 2 | 0 | 0 | $-1/2$ |
| $2p$ | 2 | 1 | 0 | $+1/2$ |

Pour une sous-couche $s$, la seule valeur de $m_\ell$ est zéro. Le principe de Pauli impose alors les projections de spin opposées des deux premières lignes. Pour la dernière ligne, les choix $m_\ell=-1$ ou $m_\ell=1$ conviendraient aussi, et le signe de $m_s$ peut être inversé.

### Q2
> [!INDICATION]
> Faire le compte des électrons de valence de l’ion entier, en tenant compte du signe de sa charge.

> [!INDICATION]
> Une fois le duet de chaque hydrogène assuré, reste-t-il des électrons à placer sur l’atome central ?

#### Solution

Le bore fournit trois électrons de valence et les quatre H en fournissent quatre. La charge négative ajoute un électron : on dispose de huit électrons, donc de quatre doublets. Il suffit de les placer entre B et chacun des H :

$$\left[\begin{array}{c}
\mathrm{H}\\
\vert\\
\mathrm{H}{-}\mathrm{B}{-}\mathrm{H}\\
\vert\\
\mathrm{H}
\end{array}\right]^-$$

Chaque H est entouré de deux électrons et B de huit. En attribuant à B un électron de chacune des quatre liaisons, on lui en attribue quatre au lieu des trois de l’atome neutre : sa charge **formelle** est $-1$.

Il n’y a pas de doublet non liant à prendre en compte dans la géométrie. Les quatre directions de liaison s’écartent dans l’espace : **type $\mathrm{AX_4}$, tétraèdre, angles H–B–H voisins de $109{,}5^\circ$.**

> [!PIEGE]
> La croix du dessin de Lewis indique quels atomes sont liés. Elle ne signifie pas que les cinq atomes sont dans un même plan.

### Q3
> [!INDICATION]
> Passer du volume de solution à une quantité de réactif. Ne faire intervenir le volume molaire du gaz qu’après avoir exploité l’équation chimique.

#### Solution

L’ion sodium est spectateur et l’eau est le solvant en excès. Le maximum de dihydrogène est fixé par la quantité de $\mathrm{BH_4^-}$ mise en jeu :

$$\begin{aligned}
n_0(\mathrm{BH_4^-})&=CV\\
&=1{,}0\,\mathrm{mol}.
\end{aligned}$$

Le coefficient de $\mathrm{H_2}$ est quatre pour un ion tétrahydruroborate $\mathrm{BH_4^-}$ consommé. L’hydrolyse complète donne donc $4{,}0\,\mathrm{mol}$ de gaz. Aux température et pression demandées :

$$\begin{aligned}
V(\mathrm{H_2})&=4CVV_m\\
&=4{,}0\times24\,\mathrm L.
\end{aligned}$$

$$\boxed{V(\mathrm{H_2})=96\,\mathrm L}$$

> [!METHODE]
> Le volume d’un gaz dépend de la température et de la pression. Ici, l’annexe fournit directement le volume molaire aux conditions de la question ; aucune conversion vers des conditions à 0 °C n’est nécessaire.

### Q4
> [!INDICATION]
> Distinguer deux expériences : comparer les volumes après la même courte durée, ou les comparer une fois la transformation achevée.

#### Solution

Un catalyseur offre une voie réactionnelle plus rapide. Il ne modifie pas la constante d’équilibre à température fixée et ne permet pas d’obtenir davantage de moles de gaz à partir de la même quantité d’hydrure complètement consommée.

**Le volume final reste celui de Q3.** En revanche, si l’on arrête la mesure avant la fin de l’hydrolyse, le volume déjà recueilli peut être plus grand avec le platine. C’est une différence de vitesse, non de production maximale.

**Stockage du dihydrogène**

### Q5
> [!INDICATION]
> Dessiner les deux faces opposées d’un cube, puis localiser le centre en profondeur. On peut aussi représenter des coupes successives.

#### Solution

Voici trois coupes parallèles aux faces. Les traits délimitent la section de la maille ; seuls les symboles Fe et Ti représentent des atomes.

```text
   z = 0           z = a/2           z = a
Fe------Fe        +------+        Fe------Fe
|        |        |  Ti  |        |        |
Fe------Fe        +------+        Fe------Fe
```

Les quatre Fe de la première coupe et les quatre de la dernière occupent **les huit sommets du cube**. En coordonnées réduites, chacune des trois coordonnées d’un tel sommet vaut 0 ou 1. La coupe médiane contient **un Ti au centre**, en $(1/2,1/2,1/2)$. À ce stade, la maille est celle de l’alliage non hydrogéné : les sites interstitiels ne sont pas des atomes supplémentaires.

### Q6
> [!INDICATION]
> Chercher une droite qui relie le centre d’un Fe au centre du Ti. Quelle fraction d’une diagonale du cube parcourt-on ?

#### Solution

D’un sommet au centre de la maille, le déplacement est de $a/2$ selon chacun des trois axes orthogonaux. La distance Fe–Ti est donc $\sqrt3\,a/2$. Comme il y a contact, cette distance est la **somme des rayons**, et non la somme des diamètres :

$$\begin{aligned}
\frac{\sqrt3\,a}{2}&=R_{\mathrm{Fe}}+R_{\mathrm{Ti}},\\
a&=\frac{2(R_{\mathrm{Fe}}+R_{\mathrm{Ti}})}{\sqrt3}.
\end{aligned}$$

Le numérateur vaut $540\,\mathrm{pm}$. En le divisant par $1{,}8$ suivant l’approximation proposée, on trouve :

$$\boxed{a\simeq3{,}0\times10^2\,\mathrm{pm}}$$

Un contrôle est possible sur une arête : les centres de deux Fe y sont distants de $a$, alors que leur distance de contact serait $250\,\mathrm{pm}$. L’hypothèse de non-contact entre Fe est respectée.

### Q7
> [!INDICATION]
> Accoler mentalement deux cubes selon la face étudiée. Repérer les voisins du site dans le plan de cette face, puis ceux qui se trouvent de part et d’autre.

> [!INDICATION]
> Pour savoir si H tient au centre, distinguer la distance au centre de chaque voisin et la distance à sa surface.

#### Solution

Prenons la face horizontale commune aux deux cubes. Autour de son centre, les quatre Fe de la face forment un carré ; les deux Ti sont sur la normale à la face, l’un au-dessus, l’autre au-dessous. On obtient les longueurs suivantes avec le $a$ arrondi de Q6 :

| Voisins | Distance de centre à centre | Rayon disponible pour l’insertion |
|---|---|---|
| Quatre Fe | $a/\sqrt2$ : demi-diagonale d’une face | $a/\sqrt2-R_{\mathrm{Fe}}$, environ $90\,\mathrm{pm}$ |
| Deux Ti | $a/2$ : moitié d’une arête | $a/2-R_{\mathrm{Ti}}$, environ $5\,\mathrm{pm}$ |

La première colonne de distances suffit pour la question de **régularité**. Dans un octaèdre régulier, tous les sommets seraient à la même distance de son centre ; ici, $a/\sqrt2$ diffère de $a/2$. **Le site a six voisins mais n’est pas régulier.**

La dernière colonne répond à la question de **déformation**. Un H centré doit tenir dans toutes les directions à la fois : c’est le plus petit des deux rayons disponibles qui compte. Vers Ti, il faudrait une distance entre centres d’au moins $145+35=180\,\mathrm{pm}$ ; on ne dispose que d’environ $150\,\mathrm{pm}$. **L’insertion nécessite donc un déplacement des voisins du site.**

> [!METHODE]
> Pour un interstice entouré de plusieurs espèces, calculer « distance au voisin moins rayon du voisin » pour chaque famille. Le voisin limitant n’est pas choisi d’après son seul rayon atomique.

### Q8
> [!INDICATION]
> Compter ce que chaque atome dessiné apporte effectivement à une maille du cristal périodique. Une face est commune à combien de cubes ?

#### Solution

| Espèce | Position | Nombre représenté | Fraction par position | Nombre par maille |
|---|---|---:|---:|---:|
| Fe | Sommet | 8 | $1/8$ | 1 |
| Ti | Centre du cube | 1 | 1 | 1 |
| H | Centre d’une face | 6 | $1/2$ | 3 |

Au voisinage d’un sommet se rejoignent huit cubes. Un point intérieur comme le Ti central, lui, n’est pas partagé. Pour H, seules les faces sont occupées : on ne compte aucun des sites de type A situés sur les arêtes. Le rapport des populations donne :

$$\boxed{\mathrm{FeTiH_3}}$$

### Q9
> [!INDICATION]
> La grandeur demandée est rapportée à une mole de dihydrogène, pas à une mole d’atomes H ni à une mole d’alliage.

> [!INDICATION]
> Partir du nombre d’atomes H apportés par une mole de gaz et chercher combien de mailles il faut pour les accueillir.

#### Solution

Une mole de $\mathrm{H_2}$ correspond à $2N_A$ atomes H. Puisque chaque maille en contient trois, il faut $2N_A/3$ mailles pour stocker cette quantité. Il s’agit d’une équivalence de quantité de matière : il n’y a pas de molécules $\mathrm{H_2}$ dans les sites.

En conservant $a\simeq3{,}0\times10^{-10}\,\mathrm m$ malgré la déformation discutée en Q7, le volume d’une maille vaut environ $2{,}7\times10^{-29}\,\mathrm{m^3}$. Le volume total rapporté à une mole de gaz est donc :

$$\begin{aligned}
V_m'&=\frac{2N_A}{3}a^3\\
&\simeq1{,}08\times10^{-5}\,\mathrm{m^3\,mol^{-1}}.
\end{aligned}$$

Cela fait **environ $11\,\mathrm{mL\,mol^{-1}}$**. Pour comparer, il faut d’abord exprimer les deux volumes dans la même unité :

$$\frac{V_m}{V_m'}\simeq\frac{24}{0{,}0108}.$$

**L’avantage volumique est d’un facteur voisin de $2{,}2\times10^3$** par rapport au gaz à 1 bar et 25 °C. Cette comparaison ne dit rien de l’avantage en masse : le volume pris en compte est celui de tout le solide porteur.

> [!PIEGE]
> Il ne faut ni affecter une molécule de dihydrogène à chaque face, ni additionner les volumes de petites sphères représentant H. Le problème demande le volume d’alliage mobilisé pour stocker l’hydrogène.

## Partie 2. Piles zinc–air

La même équation globale sert à deux calculs différents. Pour la tension standard, on considère une réaction dans les proportions où elle est écrite. Pour l’autonomie, on revient à la quantité de zinc réellement présente dans la pile.

### Q10
> [!INDICATION]
> Repérer dans le bilan l’élément qui cède des électrons et celui qui les reçoit. En déduire le sens de circulation des électrons dans le fil extérieur.

> [!INDICATION]
> Pour écrire les demi-équations dans la potasse, équilibrer l’oxygène et l’hydrogène avec de l’eau et des ions hydroxyde.

#### Solution

Le zinc métallique passe du nombre d’oxydation $0$ à $+2$ dans $\mathrm{ZnO}$. Il est donc oxydé :

$$\mathrm{Zn}+2\,\mathrm{OH^-}\longrightarrow\mathrm{ZnO}+\mathrm{H_2O}+2\,\mathrm{e^-}.$$

L’oxydation définit **l’anode**. Pendant la décharge, cette électrode envoie des électrons dans le circuit extérieur. Le revêtement $A_1$, au contact de la poudre de zinc dans la zone H, constitue la **borne négative**.

Le dioxygène capte les électrons à l’électrode à air :

$$\mathrm{O_2}+2\,\mathrm{H_2O}+4\,\mathrm{e^-}\longrightarrow4\,\mathrm{OH^-}.$$

La réduction définit **la cathode**. Le revêtement $A_2$, du côté alimenté en dioxygène par l’orifice C, constitue la **borne positive**.

> [!METHODE]
> « Anode » et « cathode » se déduisent des réactions. Pour en déduire les signes, préciser ensuite qu’il s’agit d’une pile qui débite, et non d’une électrolyse imposée par un générateur.

### Q11
> [!INDICATION]
> Les deux valeurs de l’annexe sont des potentiels de réduction. Les ranger selon les électrodes trouvées en Q10 avant de les soustraire.

#### Solution

La différence de potentiel de la pile est prise dans le sens borne positive moins borne négative. Le potentiel du couple du dioxygène intervient donc en premier :

$$\begin{aligned}
e^\circ&=E^\circ(\mathrm{O_2/H_2O})-E^\circ(\mathrm{ZnO/Zn})\\
&=1{,}23\,\mathrm V-(-0{,}43\,\mathrm V).
\end{aligned}$$

$$\boxed{e^\circ=1{,}66\,\mathrm V}$$

Pourquoi peut-on utiliser les valeurs à pH nul alors que la pile contient de la potasse ? En convention acide, la réduction de $\mathrm{O_2}$ consomme quatre protons pour quatre électrons ; celle de $\mathrm{ZnO}$ en consomme deux pour deux électrons. Le terme de pH est donc le même dans les deux potentiels et disparaît dans leur différence. Il n’y a pas de proton dans l’équation globale.

> [!PIEGE]
> On multiplie une demi-équation pour ajuster les électrons, jamais un potentiel d’électrode par le coefficient ainsi introduit.

### Q12
> [!INDICATION]
> Fixer d’abord l’équation de réaction : diviser tous ses coefficients par deux changerait aussi les grandeurs thermodynamiques demandées.

> [!INDICATION]
> Faire séparément la somme « produits moins réactifs » pour les enthalpies de formation et pour les entropies. Homogénéiser leurs unités avant de les combiner.

#### Solution

L’équation de référence est celle qui consomme **deux moles de zinc** pour une mole de dioxygène :

$$2\,\mathrm{Zn(s)}+\mathrm{O_2(g)}\longrightarrow2\,\mathrm{ZnO(s)}.$$

Par la loi de Hess :

$$\begin{aligned}
\Delta_\mathrm r H^\circ
&=2\Delta_\mathrm f H^\circ(\mathrm{ZnO})-2\Delta_\mathrm f H^\circ(\mathrm{Zn})-\Delta_\mathrm f H^\circ(\mathrm{O_2})\\
&=-700\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

Pour l’entropie, les contributions des solides se compensent avec les valeurs du tableau, mais celle du dioxygène est à retrancher :

$$\begin{aligned}
\Delta_\mathrm r S^\circ
&=2S^\circ(\mathrm{ZnO})-2S^\circ(\mathrm{Zn})-S^\circ(\mathrm{O_2})\\
&=-200\,\mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}$$

Le signe est cohérent avec la disparition du réactif gazeux. En exprimant l’entropie en $\mathrm{kJ\,K^{-1}\,mol^{-1}}$ :

$$\begin{aligned}
\Delta_\mathrm r G^\circ&=\Delta_\mathrm r H^\circ-T\Delta_\mathrm r S^\circ\\
&=\bigl[-700-298(-0{,}200)\bigr]\,\mathrm{kJ\,mol^{-1}}\\
&=-640{,}4\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

D’où **$\Delta_\mathrm r G^\circ\simeq-6{,}4\times10^2\,\mathrm{kJ\,mol^{-1}}$**. Pour déterminer la constante, on repasse en joules puisque $R$ est donné en unités SI :

$$\begin{aligned}
\ln K^\circ&=-\frac{\Delta_\mathrm r G^\circ}{RT}\\
&\simeq\frac{640\,400}{8\times298}\\
&\simeq269.
\end{aligned}$$

Cela correspond à $\log_{10} K^\circ\simeq116{,}7$, soit **$K^\circ$ de l’ordre de $10^{117}$ avec l’approximation de l’annexe**. Il n’est pas pertinent d’en donner une mantisse précise. La conclusion robuste est que l’équilibre favorise massivement la formation de $\mathrm{ZnO}$.

> [!PIEGE]
> L’enthalpie standard de formation d’un corps simple dans son état de référence est nulle. Son entropie molaire standard à 298 K, elle, n’est pas nulle.

### Q13
> [!INDICATION]
> Pour relier la tension au travail électrique réversible, compter les électrons transférés pour un avancement d’une mole de la réaction de Q12.

#### Solution

Un atome de zinc cède deux électrons, et le coefficient du zinc est deux. Le nombre stœchiométrique d’électrons échangés est donc quatre. La relation entre enthalpie libre standard et force électromotrice standard donne :

$$\begin{aligned}
e^\circ&=-\frac{\Delta_\mathrm r G^\circ}{4F}\\
&\simeq\frac{6{,}4\times10^5}{4\times10^5}\,\mathrm V.
\end{aligned}$$

$$\boxed{e^\circ\simeq1{,}6\,\mathrm V}$$

Le signe positif correspond bien au fonctionnement spontané en pile. L’écart avec $1{,}66\,\mathrm V$ vient de l’emploi de données arrondies, en particulier de la valeur approchée de $F$.

### Q14
> [!INDICATION]
> L’air est renouvelé. Quelle masse de matière active peut, en revanche, s’épuiser dans la pile ?

> [!INDICATION]
> Convertir successivement cette masse en quantité de matière, en charge électrique puis en durée.

#### Solution

Il faut utiliser la masse du **zinc**, non celle de la pile complète. Sa quantité initiale vaut :

$$\begin{aligned}
n_{\mathrm{Zn}}&=\frac{m_{\mathrm{Zn}}}{M_{\mathrm{Zn}}}\\
&=\frac{0{,}65}{65}\,\mathrm{mol}\\
&=1{,}0\times10^{-2}\,\mathrm{mol}.
\end{aligned}$$

Pour la décharge complète, deux moles d’électrons circulent par mole de zinc, d’où la charge disponible :

$$\begin{aligned}
Q_{\max}&=2Fn_{\mathrm{Zn}}\\
&\simeq2{,}0\times10^3\,\mathrm C.
\end{aligned}$$

L’intensité est un débit de charge, en coulombs par seconde. En convertissant les milliampères en ampères :

$$\begin{aligned}
\Delta t&=\frac{Q_{\max}}{I}\\
&\simeq\frac{2{,}0\times10^3}{8{,}0\times10^{-4}}\,\mathrm s\\
&\simeq2{,}5\times10^6\,\mathrm s.
\end{aligned}$$

Après division par $3600$ pour passer aux heures, puis par $24$ pour passer aux jours, on trouve **environ 690 heures, soit 29 jours**. C’est une autonomie théorique à courant constant, en supposant le zinc entièrement accessible.

### Q15
> [!INDICATION]
> La figure donne deux tensions. Laquelle existe aux bornes de la pile lorsqu’elle débite le courant indiqué ?

#### Solution

La puissance reçue par le circuit extérieur est $P=UI$. En fonctionnement, la tension donnée est $1{,}5\,\mathrm V$ : elle est inférieure à la force électromotrice à circuit ouvert. À tension et courant constants, l’énergie débitée pendant la durée de Q14 vaut :

$$\begin{aligned}
W&=UI\Delta t\\
&=UQ_{\max}\\
&\simeq1{,}5\times2{,}0\times10^3\,\mathrm J.
\end{aligned}$$

$$\boxed{W\simeq3{,}0\,\mathrm{kJ}}$$

On peut vérifier l’unité et l’ordre de grandeur autrement : la puissance vaut $1{,}2\,\mathrm{mW}$ ; multipliée par environ $690\,\mathrm h$, elle donne environ $0{,}83\,\mathrm{Wh}$.

## Partie 3 – Énergie du sportif

Le diiode change de forme quand le pH change. Il faut d’abord identifier ces formes et leurs frontières, puis suivre l’oxydant d’une étape à l’autre. Le titrage final porte sur ce que le glucose **n’a pas** consommé.

### Q16
> [!INDICATION]
> Appliquer la règle de somme des nombres d’oxydation en distinguant le corps simple, l’ion monoatomique et l’oxoanion.

#### Solution

- Dans le corps simple $\mathrm{I_2}$, les deux atomes sont identiques : **nombre d’oxydation $0$**.
- Dans l’ion monoatomique $\mathrm{I^-}$, le nombre d’oxydation est égal à la charge algébrique de l’ion : **$-1$**.
- Dans $\mathrm{IO_3^-}$, chaque oxygène a le nombre d’oxydation $-2$. Pour l’iode, on résout $x+3(-2)=-1$, d’où **$x=+5$**.

### Q17
> [!INDICATION]
> Choisir une verticale dans la partie acide du diagramme. Quel paramètre augmente quand on parcourt cette verticale de bas en haut ?

> [!INDICATION]
> Vérifier l’identification de la zone intermédiaire en utilisant la réaction qui se produit lorsqu’on passe en milieu basique.

#### Solution

À pH fixé, augmenter le potentiel favorise les formes oxydées. En milieu suffisamment acide, on rencontre successivement les domaines A, B et C quand on monte. On leur attribue les espèces dans l’ordre croissant des nombres d’oxydation :

| En bas : A | Intermédiaire : B | En haut : C |
|---|---|---|
| **$\mathrm{I^-}$** | **$\mathrm{I_2}$** | **$\mathrm{IO_3^-}$** |

Deux observations confirment le classement. La frontière entre A et B est horizontale : la réduction de $\mathrm{I_2}$ en $\mathrm{I^-}$ ne fait intervenir aucun proton. Par ailleurs, B ne s’étend pas aux pH élevés : en milieu basique, le diiode se dismute en iodure et en iodate. Cela explique pourquoi A et C peuvent alors avoir une frontière commune.

### Q18
> [!INDICATION]
> Identifier les domaines de part et d’autre de la droite 2. Écrire la demi-équation de réduction correspondante en milieu acide.

> [!INDICATION]
> Dans la relation de Nernst, isoler le seul terme qui varie avec le pH à la frontière. Son coefficient fait intervenir deux coefficients stœchiométriques de la demi-équation.

#### Solution

La droite 2 est la frontière **C/B**, donc celle du couple $\mathrm{IO_3^-/I_2}$. Il faut deux iodates pour fournir les deux atomes de la molécule de diiode. Les six oxygènes donnent six eaux ; on équilibre ensuite l’hydrogène et la charge :

$$2\,\mathrm{IO_3^-}+12\,\mathrm{H^+}+10\,\mathrm{e^-}
\rightleftharpoons\mathrm{I_2}+6\,\mathrm{H_2O}.$$

L’iode passant de $+5$ à $0$, chacun des deux atomes gagne bien cinq électrons. Pour cette écriture de la réduction :

$$E=E^\circ+\frac{RT}{10F}\ln\left(\frac{a(\mathrm{IO_3^-})^2\,a(\mathrm{H^+})^{12}}{a(\mathrm{I_2})}\right).$$

L’activité de l’eau solvant est prise égale à un. Sur la frontière, la concentration de tracé fixe les termes des espèces iodées ; regroupons-les avec $E^\circ$ dans une constante $E_*$. Par définition du pH :

$$E=E_*-\frac{12RT\ln 10}{10F}\,\mathrm{pH}.$$

Le coefficient directeur est donc :

$$\boxed{m_2=-\frac{12}{10}\frac{RT\ln 10}{F}}$$

À $298\,\mathrm K$, avec le facteur de Nernst usuel voisin de $0{,}059\,\mathrm V$, on trouve $-0{,}071\,\mathrm V$ par unité de pH. L’emploi direct des constantes très arrondies de l’annexe donne $-0{,}066\,\mathrm V$ par unité de pH, soit dans les deux cas **environ $-7\times10^{-2}\,\mathrm V$ par unité de pH**.

> [!METHODE]
> La concentration de tracé peut déplacer la frontière. Pour la pente, il suffit ici de connaître le nombre de protons consommés par électron et d’utiliser le logarithme décimal qui définit le pH.

### Q19
> [!INDICATION]
> Identifier le produit d’oxydation du thiosulfate à partir du couple indiqué en annexe. Ajuster les électrons avec la réduction du diiode.

#### Solution

Les deux demi-équations utiles, dans le sens du titrage, sont :

$$\begin{aligned}
\mathrm{I_2}+2\,\mathrm{e^-}&\longrightarrow2\,\mathrm{I^-},\\
2\,\mathrm{S_2O_3^{2-}}&\longrightarrow\mathrm{S_4O_6^{2-}}+2\,\mathrm{e^-}.
\end{aligned}$$

Les électrons s’éliminent directement :

$$\boxed{\mathrm{I_2}+2\,\mathrm{S_2O_3^{2-}}\longrightarrow2\,\mathrm{I^-}+\mathrm{S_4O_6^{2-}}}$$

La coloration due au diiode s’atténue au cours du titrage. L’amidon rend le repérage plus net. On peut ajouter l’amidon lorsque la couleur de l’iode est devenue pâle, puis poursuivre goutte à goutte. **La disparition durable du bleu après agitation repère l’équivalence.** Le jus peut conserver sa propre coloration.

### Q20
> [!INDICATION]
> Quel serait le diiode récupéré après réacidification s’il n’y avait aucun glucose ? Identifier ensuite ce qui manque par rapport à cette expérience fictive.

> [!INDICATION]
> Introduire trois quantités : diiode initial, iodate restant après oxydation du glucose, diiode régénéré. Relier les deux dernières avant d’exploiter le volume équivalent.

#### Solution

**1. Établir ce que mesure la différence.** Notons $n_0$ la quantité de diiode introduite, $n_G$ la quantité de glucose dans le prélèvement de solution diluée et $n_R$ la quantité de diiode régénérée.

La dismutation produit une mole d’iodate pour trois moles de diiode : on forme donc $n_0/3$ moles d’iodate. L’oxydation de trois moles de glucose coûte une mole d’iodate. Ce rapport est lisible dans le document 1 malgré une anomalie d’équilibrage : avec l’acide $\mathrm{C_6H_{12}O_7}$ comme produit, il faut supprimer les trois eaux du second membre. Si l’on écrit la forme gluconate en milieu basique, le bilan équilibré est :

$$3\,\mathrm{C_6H_{12}O_6}+\mathrm{IO_3^-}+3\,\mathrm{OH^-}
\longrightarrow3\,\mathrm{C_6H_{11}O_7^-}+\mathrm{I^-}+3\,\mathrm{H_2O}.$$

Dans les deux écritures, le glucose consomme $n_G/3$ moles d’iodate. La dismutation a déjà fourni les cinq moles d’iodure nécessaires à la médiamutation pour chaque mole d’iodate formée, et l’oxydation du glucose produit encore de l’iodure. À la réacidification, chaque mole d’iodate restante permet donc de régénérer trois moles de diiode. Ainsi :

$$\begin{aligned}
n(\mathrm{IO_3^-})_{\text{restant}}&=\frac{n_0-n_G}{3},\\
n_R&=3\,n(\mathrm{IO_3^-})_{\text{restant}}\\
&=n_0-n_G.
\end{aligned}$$

C’est pourquoi **$n_G=n_0-n_R$**. Le rapport final entre glucose et diiode consommé est un pour un ; ce n’est pas le rapport entre glucose et *iodate*.

**2. Exploiter la burette.** Le prélèvement reçoit $20{,}0\,\mathrm{mL}$ de solution de diiode à $5{,}00\times10^{-2}\,\mathrm{mol\,L^{-1}}$ :

$$\begin{aligned}
n_0&=CV_{\mathrm{I_2}}\\
&=1{,}00\,\mathrm{mmol}.
\end{aligned}$$

À l’équivalence, la quantité de thiosulfate versée est le double de la quantité de diiode régénérée. Avec $C_T=0{,}100\,\mathrm{mol\,L^{-1}}$ et $V_{\text{éq}}=8{,}8\,\mathrm{mL}$ :

$$\begin{aligned}
n_R&=\frac{C_TV_{\text{éq}}}{2}\\
&=0{,}44\,\mathrm{mmol}.
\end{aligned}$$

Il y avait donc **$0{,}56\,\mathrm{mmol}$ de glucose** dans le prélèvement.

**3. Remonter au jus initial.** Le volume qui contenait ce glucose est $V_G=20{,}0\,\mathrm{mL}$ de solution $(S_1)$. La concentration dans $(S_1)$ est :

$$\begin{aligned}
c_1&=\frac{n_G}{V_G}\\
&=2{,}8\times10^{-2}\,\mathrm{mol\,L^{-1}}.
\end{aligned}$$

Avant dilution, la concentration molaire était cinq fois plus grande, soit $0{,}14\,\mathrm{mol\,L^{-1}}$. Il reste à convertir les moles en grammes :

$$\begin{aligned}
c_{m,\text{jus}}&=5c_1M_{\text{glucose}}\\
&=0{,}14\times180\,\mathrm{g\,L^{-1}}.
\end{aligned}$$

$$\boxed{c_{m,\text{jus}}\simeq25\,\mathrm{g\,L^{-1}}}$$

> [!PIEGE]
> Le volume total après ajout des réactifs de dosage n’est pas celui à utiliser pour calculer la concentration du prélèvement. C’est la quantité de glucose dans les 20,0 mL prélevés qui a été mesurée, quelles que soient les additions ultérieures.

## Bilan

| Situation à reconnaître | Méthode à retenir | Vérification |
|---|---|---|
| Insertion d’un atome dans un cristal | Construire le voisinage complet, y compris dans les mailles adjacentes, puis soustraire les rayons des voisins | Toutes les directions doivent laisser la place nécessaire |
| Comparaison entre solide et gaz | Rapporter les deux volumes à la même quantité de $\mathrm{H_2}$ équivalent | Une mole de gaz apporte deux moles d’atomes H |
| Pile en décharge | Fixer l’équation globale pour $\Delta_\mathrm r G^\circ$ et le nombre d’électrons, puis utiliser la masse active pour la capacité | Une tension multipliée par une charge donne une énergie |
| Frontière potentiel–pH | Équilibrer la demi-équation avant d’appliquer Nernst | Une réduction qui consomme des protons donne ici une pente négative |
| Dosage en retour | Calculer séparément la quantité d’oxydant introduite et la quantité récupérée | Sans glucose, les deux quantités de diiode devraient être égales |

Pour reprendre les questions les plus discriminantes, on peut refaire Q7 en dessinant les deux mailles adjacentes, Q13 en divisant par deux l’équation globale et Q20 en suivant une mole d’iodate restante. Ces trois vérifications testent respectivement la géométrie, la cohérence de la normalisation et le sens du dosage.
