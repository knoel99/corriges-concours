# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e6894b275152f8eb09d7cf19035f7d10aa8bd4dc#diff-e1d800342e7abd7a7f737e2da646f362a8d756017ddf906d68f8465143bf4946) |

## Présentation du sujet

L’épreuve du 18 juin 2025 dure 3 h 30. La calculatrice est autorisée selon les conditions indiquées en première page. Les trois exercices sont indépendants et totalisent 20 points.

- **Exercice 1 (11 points)**. Trois expériences déterminent l’épaisseur d’un film alimentaire. La capacimétrie mobilise la charge d’un condensateur et la comparaison à une référence. La pesée exploite la masse volumique. L’interférométrie conduit à identifier la pente d’une droite à partir d’un spectre.
- **Exercice 2 (4 points)**. Une dilution prépare l’eau de Quinton isotonique. Un titrage par précipitation relie ensuite la teneur en chlorure aux variations des concentrations ioniques et de la conductivité.
- **Exercice 3 (5 points)**. L’identification par spectroscopie IR précède l’étude d’un mécanisme d’estérification. Le titrage pH-métrique sert à évaluer le rendement et la dernière question combine fraction massique, densité et seuil donné.

Le premier exercice compte pour plus de la moitié des points. Une répartition possible est 1 h 50, 40 min et 50 min pour les exercices, suivies de 10 min pour vérifier les unités, les réponses et l’annexe à rendre. La pesée, la préparation par dilution et l’identification des fonctions organiques s’abordent directement. Les lectures graphiques demandent de tracer ou de décrire la construction qui justifie la valeur retenue.

Cherchez d’abord chaque question sur le sujet. En cas de blocage, utilisez la première indication, puis reprenez le calcul ou le raisonnement avant de déplier la solution.

## Exercice 1 — Mesure de l’épaisseur d’un film alimentaire (11 points)

### 1. Mesure de l’épaisseur d’un film alimentaire par capacimétrie

Dans le circuit série, les deux dipôles sont traversés par le même courant. La charge de l’armature positive d’un condensateur vérifie $q=Cu_C$. En convention récepteur, le courant qui entre par cette armature vérifie $i=\mathrm dq/\mathrm dt$. Ces deux relations relient une mesure électrique à une épaisseur par l’intermédiaire de la capacité.

### Q1

> [!INDICATION]
> Écrire la loi des mailles en suivant les flèches de tension de la figure 2. Introduire la tension du conducteur ohmique.

> [!INDICATION]
> Éliminer le courant en combinant la loi d’Ohm et la relation courant-tension du condensateur. Ramener ensuite à l’unité le coefficient devant la dérivée.

#### Solution

On oriente le courant dans le sens de la charge du condensateur et on adopte la convention récepteur pour le conducteur ohmique et le condensateur. La loi des mailles donne

$$
u_R+u_C=E
$$

Les lois des deux dipôles s’écrivent

$$
u_R=Ri
$$

$$
i=C\frac{\mathrm du_C}{\mathrm dt}
$$

En remplaçant $u_R$ et $i$ puis en divisant par $RC$, on obtient

$$
\boxed{\frac{\mathrm du_C}{\mathrm dt}+\frac{u_C}{\tau}=\frac{E}{\tau}}
$$

avec

$$
\boxed{\tau=RC}
$$

> [!METHODE]
> Pour vérifier l’expression d’une constante de temps, établir son unité à partir de celles de la résistance et de la capacité. Le produit de l’ohm et du farad est la seconde.

### Q2

> [!INDICATION]
> Observer ce que devient le terme exponentiel longtemps après la fermeture de l’interrupteur. Comparer ce résultat à la tension du condensateur en régime permanent.

#### Solution

En régime permanent, le courant s’annule. La tension aux bornes de $R$ devient nulle et $u_C$ tend vers $E$. Dans l’expression proposée, l’exponentielle tend vers zéro et $u_C$ tend vers $A$. On en déduit

$$
\boxed{A=E}
$$

Une vérification directe consiste à reporter l’expression proposée dans l’équation différentielle. En dérivant, on obtient

$$
\frac{\mathrm du_C}{\mathrm dt}=\frac{A}{\tau}\exp(-t/\tau)
$$

Le terme exponentiel s’annule dans la somme, qui se réduit à $A/\tau$. Le second membre de l’équation vaut $E/\tau$, ce qui confirme la valeur de $A$.

### Q3

> [!INDICATION]
> Remplacer le temps par le temps caractéristique dans l’expression de $u_C(t)$. Garder $E$ comme facteur.

#### Solution

À la date $t=\tau$, l’argument de l’exponentielle vaut $-1$. Il vient

$$
\boxed{u_C(\tau)=E\bigl(1-\exp(-1)\bigr)}
$$

Cette tension vaut environ 63,2 % de $E$. Pour un condensateur initialement déchargé, cette proportion est indépendante des valeurs de $R$ et de $C$.

### Q4

> [!INDICATION]
> Calculer le niveau de tension correspondant à la Q3 avec la valeur numérique de $E$.

> [!INDICATION]
> Commencer par l’axe des ordonnées et lire le temps seulement après avoir atteint la courbe.

#### Solution

Avec $E=4{,}9\ \mathrm V$, le niveau à repérer est $u_C(\tau)\simeq3{,}1\ \mathrm V$. Sur la figure 3, on trace l’horizontale à cette ordonnée jusqu’à la courbe de charge, puis on projette l’intersection sur l’axe des temps. On lit

$$
\boxed{\tau\simeq70\ \mu\mathrm s}
$$

### Q5

> [!INDICATION]
> Isoler la capacité dans la relation entre la constante de temps et les caractéristiques du circuit. Convertir le temps en secondes et la résistance en ohms.

#### Solution

La capacité se déduit de $\tau=RC$.

$$
C=\frac{\tau}{R}
$$

En utilisant $70\times10^{-6}\ \mathrm s$ et $1{,}00\times10^3\ \Omega$, on trouve

$$
\boxed{C\simeq70\ \mathrm{nF}}
$$

Le calcul fournit d’abord une capacité de l’ordre de $7{,}0\times10^{-8}\ \mathrm F$. Le nanofarad correspond à $10^{-9}\ \mathrm F$.

### Q6

> [!INDICATION]
> Isoler l’épaisseur dans la relation du condensateur plan. Déterminer l’aire d’une seule armature et repérer la capacité moyenne donnée par l’énoncé.

#### Solution

La surface commune aux deux armatures est $S=0{,}0588\ \mathrm{m^2}$, produit de $0{,}21\ \mathrm m$ par $0{,}28\ \mathrm m$. Dans le modèle où seul le film sépare les armatures,

$$
e_{\mathrm{film}}=\frac{\varepsilon_0\varepsilon_{\mathrm{r,film}}S}{C}
$$

L’application numérique avec la capacité moyenne de $69{,}8\ \mathrm{nF}$ donne

$$
\boxed{e_{\mathrm{film}}\simeq17\ \mu\mathrm m}
$$

> [!PIEGE]
> Dans la formule de la capacité, $S$ est l’aire commune en regard. Pour convertir directement une aire en centimètres carrés, le facteur de conversion d’une longueur doit être mis au carré.

### Q7

> [!INDICATION]
> Former l’écart absolu et le rapporter à l’incertitude-type. Employer la même unité pour ces deux longueurs.

#### Solution

On compare la mesure à $e_{\mathrm{film,ref}}=7{,}6\ \mu\mathrm m$ avec $u(e_{\mathrm{film}})=1{,}0\ \mu\mathrm m$.

$$
z=\frac{\lvert e_{\mathrm{film}}-e_{\mathrm{film,ref}}\rvert}{u(e_{\mathrm{film}})}
$$

En conservant les chiffres intermédiaires de Q6, on obtient $z\simeq9{,}5$. Cet écart dépasse deux incertitudes-types. **La mesure est incompatible avec la valeur de référence selon ce critère.**

> [!METHODE]
> Le quotient est sans unité. Un écart très supérieur à deux incertitudes-types conduit à examiner les hypothèses du modèle, par exemple la nature et l’épaisseur de ce qui sépare les armatures.

### Q8

> [!INDICATION]
> Supprimer successivement une des deux couches dans l’expression de $C'$. Comparer la forme obtenue à celle d’un condensateur plan rempli par le seul milieu restant.

#### Solution

Sans couche d’air, on pose $e_{\mathrm{air}}=0$. L’expression donnée devient

$$
\boxed{C'=\frac{\varepsilon_0\varepsilon_{\mathrm{r,film}}S}{e_{\mathrm{film}}}}
$$

Sans film, on pose $e_{\mathrm{film}}=0$. Elle devient

$$
\boxed{C'=\frac{\varepsilon_0\varepsilon_{\mathrm{r,air}}S}{e_{\mathrm{air}}}}
$$

Dans les deux cas, on retrouve la capacité d’un condensateur plan avec le seul isolant présent.

### Q9

> [!INDICATION]
> Inverser d’abord la relation qui donne $C'$ et isoler la contribution de l’air.

> [!INDICATION]
> Associer la capacité moyenne à l’empilement réel et l’épaisseur de référence au film seul.

#### Solution

On isole $e_{\mathrm{air}}$ dans la relation du modèle à deux couches.

$$
e_{\mathrm{air}}=\varepsilon_{\mathrm{r,air}}\left(\frac{\varepsilon_0S}{C'}-\frac{e_{\mathrm{film,ref}}}{\varepsilon_{\mathrm{r,film}}}\right)
$$

Avec $C'=69{,}8\ \mathrm{nF}$ et $e_{\mathrm{film,ref}}=7{,}6\ \mu\mathrm m$, on obtient

$$
\boxed{e_{\mathrm{air}}\simeq4{,}2\ \mu\mathrm m}
$$

Une couche d’air de quelques micromètres diminue la capacité. Si l’on attribue cette diminution au film seul, on surestime son épaisseur. Le modèle rend ainsi compte du sens de l’écart.

On peut aussi traduire ce biais par une épaisseur apparente $e_{\mathrm{app}}$, celle qui serait obtenue en attribuant toute l’épaisseur électrique au film.

$$
e_{\mathrm{app}}=e_{\mathrm{film,ref}}+\frac{\varepsilon_{\mathrm{r,film}}}{\varepsilon_{\mathrm{r,air}}}e_{\mathrm{air}}
$$

Pour ce film, un micromètre d’air contribue ainsi autant que $2{,}3\ \mu\mathrm m$ de film à l’épaisseur apparente.

### 2. Mesure de l’épaisseur du film alimentaire par pesée

Pour un matériau homogène, la relation $m=\rho V$ permet d’obtenir un volume à partir d’une masse. Il reste à exprimer ce volume avec les dimensions du film déplié.

### Q10

> [!INDICATION]
> Modéliser le film déroulé par un solide rectangulaire très mince. Exprimer son volume par ses dimensions, puis par sa masse.

#### Solution

Pour un film d’épaisseur uniforme, son volume vaut $\ell L e_{\mathrm{film}}$. La relation entre masse et masse volumique donne

$$
e_{\mathrm{film}}=\frac{m_{\mathrm{film}}}{\rho_{\mathrm{film}}\ell L}
$$

Avec $m_{\mathrm{film}}=0{,}07056\ \mathrm{kg}$, $\ell=0{,}29\ \mathrm m$ et $L=30\ \mathrm m$, on trouve

$$
\boxed{e_{\mathrm{film}}\simeq6{,}5\ \mu\mathrm m}
$$

> [!METHODE]
> Avec une masse volumique en kilogrammes par mètre cube, saisir la masse en kilogrammes et toutes les dimensions en mètres. La grandeur obtenue représente une épaisseur moyenne si le film présente des variations locales.

### 3. Mesure de l’épaisseur du film alimentaire par interférométrie

Deux ondes de même fréquence issues de la même source peuvent produire des interférences lorsqu’elles se superposent. L’ordre $p=\delta/\lambda$ exprime leur déphasage en nombre de tours. Dans cette expérience, la relation 1 inclut aussi l’effet des réflexions.

### Q11

> [!INDICATION]
> Partir de la condition « en phase ». Chercher quelle variation du chemin optique correspond à un tour complet de phase.

#### Solution

Les deux ondes, issues du même rayon incident, interfèrent constructivement si elles arrivent en phase. On relie leur déphasage $\Delta\varphi$ à la différence de chemin optique par

$$
\Delta\varphi=2\pi\frac{\delta}{\lambda}
$$

Lorsque le déphasage est un multiple entier de $2\pi$, on a

$$
\boxed{\delta=k\lambda}
$$

L’entier $k$ est alors le nombre de longueurs d’onde d’écart et l’ordre d’interférence $p$.

### Q12

> [!INDICATION]
> Déterminer où se place l’ordre $p$ par rapport aux entiers après l’ajout du terme constant de la relation 1. Traduire ensuite cette position en déphasage.

#### Solution

Si $\beta e_{\mathrm{film}}/\lambda$ est entier, le demi ajouté dans la relation 1 fait de $p$ un demi-entier. Les deux ondes arrivent en opposition de phase. On observe **des interférences destructives**, donc un minimum d’intensité à cette longueur d’onde.

Le demi-tour correspondant au terme $1/2$ vient du déphasage relatif lors des réflexions. Au minimum, l’annulation est complète si les deux ondes ont la même amplitude.

### Q13

> [!INDICATION]
> Comparer les spectres des figures 6a et 6b. Quelle relation de phase entre les deux ondes réfléchies expliquerait les maxima entourés ?

#### Solution

Pour chaque longueur d’onde de la lumière blanche, les deux ondes réfléchies peuvent interférer lors de leur superposition à l’entrée de la fibre. **Les maxima entourés correspondent aux longueurs d’onde pour lesquelles $p$ est entier.** Les deux ondes arrivent alors en phase et l’interférence est constructive.

Le spectre de la source fixe l’enveloppe générale des intensités. Les renforcements et les atténuations issus de la superposition des deux ondes modulent cette enveloppe. La comparaison des figures 6a et 6b fait apparaître cette modulation.

### Q14

> [!INDICATION]
> Mettre en regard la forme affine attendue et la variable de l’axe horizontal. Examiner l’alignement des points puis le terme constant de l’ajustement.

#### Solution

La relation 1 prévoit que $p$ est une fonction affine de $1/\lambda$, de pente positive $\beta e_{\mathrm{film}}$ et d’ordonnée à l’origine $0{,}50$. Sur la figure 7, les points suivent une droite croissante et l’ajustement donne une ordonnée à l’origine de $0{,}51$. **Les résultats sont cohérents avec la relation 1.**

L’ordonnée à l’origine est extraite de l’ajustement fourni. Les points mesurés sont tous à des valeurs de $1/\lambda$ strictement positives, éloignées de l’origine du repère.

### Q15

> [!INDICATION]
> Identifier la pente expérimentale avec le coefficient de $1/\lambda$ dans la relation 1. En déduire l’épaisseur dans l’unité utilisée pour $\lambda$.

#### Solution

La pente $a$ de la droite vaut $22\,443\ \mathrm{nm}$ puisque l’inverse de la longueur d’onde est exprimé en $\mathrm{nm^{-1}}$. Par identification de cette pente à $\beta e_{\mathrm{film}}$,

$$
e_{\mathrm{film}}=\frac{a}{\beta}
$$

Avec $\beta=3{,}02$, on obtient

$$
\boxed{e_{\mathrm{film}}\simeq7{,}43\ \mu\mathrm m}
$$

L’écart avec la référence de $7{,}6\ \mu\mathrm m$ est d’environ $0{,}17\ \mu\mathrm m$. Parmi les trois résultats, celui de l’interférométrie est le plus proche de la référence.

La pente est une longueur, car elle multiplie un inverse de longueur pour donner un ordre sans dimension. On obtient environ $7\,431\ \mathrm{nm}$ avant conversion. Pour appliquer le critère de compatibilité de Q7 à cette valeur, il faudrait connaître l’incertitude sur la mesure optique.

## Exercice 2 — Eau de Quinton (4 points)

### 1. Préparation de l’eau de Quinton isotonique

Une dilution conserve la quantité de soluté prélevée. Le facteur de dilution est le rapport du volume final au volume prélevé et aussi le rapport de la concentration initiale à la concentration finale.

### Q1

> [!INDICATION]
> Utiliser le facteur de dilution pour calculer le volume à prélever. Choisir ensuite la verrerie jaugée adaptée au prélèvement puis au volume final.

#### Solution

Pour un facteur de dilution de 5, le volume d’eau commerciale à prélever est

$$
V_{\mathrm m}=\frac{V_{\mathrm f}}{5}
$$

Avec $V_{\mathrm f}=100{,}0\ \mathrm{mL}$, on prélève **$20{,}0\ \mathrm{mL}$** d’eau de Quinton commerciale à l’aide d’une **pipette jaugée de $20{,}0\ \mathrm{mL}$** munie d’une propipette. On transfère le prélèvement dans une **fiole jaugée de $100{,}0\ \mathrm{mL}$**. On ajoute de l’eau distillée, on agite, puis on complète jusqu’au trait de jauge. On bouche et on homogénéise par retournements.

> [!METHODE]
> Rincer la pipette avec un peu de solution mère avant le prélèvement. Lors de l’ajustement dans la fiole, placer les yeux à hauteur du trait et amener le bas du ménisque sur celui-ci avant de boucher.

### Q2

> [!INDICATION]
> Partir de la concentration massique fournie. La convertir en concentration molaire, appliquer la dilution et exprimer le résultat dans l’unité de l’intervalle donné.

#### Solution

En prenant comme concentration en masse de l’eau commerciale la valeur de référence de l’eau de mer bretonne, la concentration molaire en chlorure après dilution est

$$
c_{\mathrm f}=\frac{c_{\mathrm{masse,ref}}}{5M(\mathrm{Cl})}
$$

Avec $c_{\mathrm{masse,ref}}=19{,}4\ \mathrm{g\,L^{-1}}$ et $M(\mathrm{Cl})=35{,}5\ \mathrm{g\,mol^{-1}}$, on trouve

$$
\boxed{c_{\mathrm f}\simeq109\ \mathrm{mmol\,L^{-1}}}
$$

Cette concentration est comprise entre $100$ et $110\ \mathrm{mmol\,L^{-1}}$. **La solution ainsi préparée est isotonique au sens de l’énoncé.**

### 2. Analyse d’une eau de Quinton hypertonique

L’équivalence est atteinte lorsque réactif titrant et réactif titré ont été introduits dans les proportions de l’équation de réaction. La conductivité dépend des concentrations des ions en solution et des conductivités molaires ioniques. Le changement de réactif en excès peut ainsi se traduire par un changement de pente.

### Q3

> [!INDICATION]
> Identifier les ions présents dans la formule du précipité. Vérifier le bilan des atomes et des charges pour la réaction entre ces ions.

#### Solution

La réaction de précipitation mise en jeu est

$$
\boxed{\mathrm{Ag^+_{(aq)}}+\mathrm{Cl^-_{(aq)}}\longrightarrow\mathrm{AgCl_{(s)}}}
$$

À gauche, les charges $+1$ et $-1$ se compensent. Le solide formé est neutre. Les ions sodium et nitrate restent en solution et sont spectateurs.

### Q4

> [!INDICATION]
> Reconnaître les courbes des espèces spectatrices en distinguant celle présente dès le départ de celle apportée par le titrant.

> [!INDICATION]
> Suivre ensuite les deux ions qui forment le précipité en distinguant les régimes avant et après l’équivalence.

#### Solution

Dans la simulation, le volume total est supposé constant. Les courbes de la figure 2 s’attribuent ainsi.

- **A (étoiles) — $\mathrm{Cl^-}$**. Présents au départ, les ions chlorure sont consommés jusqu’à l’équivalence.
- **B (disques) — $\mathrm{Ag^+}$**. Les ions argent sont consommés par précipitation avant l’équivalence et s’accumulent en solution après.
- **C (carrés) — $\mathrm{NO_3^-}$**. Les ions nitrate sont apportés dès le premier ajout de titrant et restent en solution.
- **D (croix) — $\mathrm{Na^+}$**. Les ions sodium sont présents au départ et leur quantité reste constante.

Dans l’approximation retenue, le volume total $V_{\mathrm{tot}}$ est constant. La quantité d’ions nitrate versée vaut $C_2V_2$ à chaque instant. Cela donne une droite passant par l’origine pour leur concentration.

$$
[\mathrm{NO_3^-}]=\frac{C_2V_2}{V_{\mathrm{tot}}}
$$

La courbe des ions argent libres présente la même pente après l’équivalence, à partir du point où leur concentration quitte zéro.

### Q5

> [!INDICATION]
> Traduire l’équivalence en une égalité de quantités de matière et exprimer chacune avec les variables disponibles dans le programme.

#### Solution

À l’équivalence, une mole d’ions argent versés correspond à une mole d’ions chlorure initialement présents. Avec les notations du programme,

$$
C_2V_E=C_1V_1
$$

La ligne 15 s’écrit

```python
V_E = C_1 * V_1 / C_2
```

> [!PIEGE]
> Associer à `C_1` le volume `V_1` de la même solution. Pour la concentration de l’eau commerciale, prendre $0{,}0100\ \mathrm L$. Pour celle du mélange après ajout d’eau distillée, prendre $0{,}210\ \mathrm L$. Le produit `C_1 * V_1` reste le même. Avec des concentrations en moles par litre, la ligne calcule alors le volume équivalent en litres.

### Q6

> [!INDICATION]
> Faire le bilan des ions qui arrivent et de ceux qui restent effectivement en solution, de part et d’autre de l’équivalence.

> [!INDICATION]
> Pondérer les variations de concentration par les conductivités molaires ioniques. Examiner le signe du bilan dans chaque régime.

#### Solution

La loi de Kohlrausch donne

$$
\sigma=\sum_i\lambda_i[i]
$$

Avant l’équivalence, chaque ion chlorure retiré de la solution par précipitation est remplacé par un ion nitrate. Comme $\lambda_{\mathrm{NO_3^-}}<\lambda_{\mathrm{Cl^-}}$, **la conductivité diminue légèrement** dans l’approximation d’un volume constant. La contribution des ions sodium reste constante.

Après l’équivalence, les ions argent et nitrate apportés restent en solution. Leurs deux contributions augmentent. **La conductivité croît, avec une pente plus forte en valeur absolue.**

Avant l’équivalence, la variation de conductivité par mole remplacée à volume fixé est proportionnelle à la différence

$$
\lambda_{\mathrm{NO_3^-}}-\lambda_{\mathrm{Cl^-}}=-0{,}49\times10^{-3}\ \mathrm{S\,m^2\,mol^{-1}}
$$

Après l’équivalence, le nitrate et l’argent ajoutent leurs contributions.

$$
\lambda_{\mathrm{NO_3^-}}+\lambda_{\mathrm{Ag^+}}=13{,}33\times10^{-3}\ \mathrm{S\,m^2\,mol^{-1}}
$$

La forte différence entre les deux valeurs absolues explique l’allure des deux branches.

### Q7

> [!INDICATION]
> Repérer l’équivalence sur la figure A1 au changement de pente des deux branches. Exploiter l’ensemble des points proches de chaque tendance.

> [!INDICATION]
> Revenir à la quantité de chlorure du prélèvement initial, puis convertir la concentration molaire obtenue en concentration massique.

#### Solution

Sur la figure A1, on prolonge les deux portions approximativement rectilignes de la courbe de conductivité. L’abscisse de leur intersection donne $V_E\simeq18{,}3\ \mathrm{mL}$. Les $200\ \mathrm{mL}$ d’eau distillée ajoutés conservent la quantité de chlorure du prélèvement initial de volume $V_1$.

$$
C_{\mathrm{Quinton}}=\frac{M(\mathrm{Cl})C_2V_E}{V_1}
$$

Avec $V_1=10{,}0\ \mathrm{mL}$, $C_2=3{,}00\times10^{-1}\ \mathrm{mol\,L^{-1}}$ et la lecture de $V_E$, on obtient

$$
\boxed{C_{\mathrm{Quinton}}\simeq19{,}5\ \mathrm{g\,L^{-1}}}
$$

La quantité initiale de chlorure est déduite de la quantité d’argent versée à l’équivalence.

$$
n_0(\mathrm{Cl^-})=C_2V_E
$$

Cette quantité, d’environ $5{,}5\ \mathrm{mmol}$, était contenue dans les $10{,}0\ \mathrm{mL}$ prélevés. Le rapport $V_E/V_1$ est sans unité si les deux volumes sont exprimés en millilitres.

### Q8

> [!INDICATION]
> Utiliser la formule d’incertitude de l’énoncé, puis former le quotient de comparaison avec la valeur de référence.

#### Solution

Les trois incertitudes relatives s’ajoutent en quadrature comme indiqué dans l’énoncé.

$$
u(C_{\mathrm{Quinton}})=C_{\mathrm{Quinton}}\sqrt{\left(\frac{u(V_1)}{V_1}\right)^2+\left(\frac{u(V_E)}{V_E}\right)^2+\left(\frac{u(C_2)}{C_2}\right)^2}
$$

Avec les couples volume-incertitude exprimés chacun en millilitres, le calcul donne

$$
u(C_{\mathrm{Quinton}})\simeq0{,}55\ \mathrm{g\,L^{-1}}
$$

Pour la concentration de référence $C_{\mathrm{ref}}=19{,}4\ \mathrm{g\,L^{-1}}$, on calcule

$$
z=\frac{\lvert C_{\mathrm{Quinton}}-C_{\mathrm{ref}}\rvert}{u(C_{\mathrm{Quinton}})}
$$

On obtient $z\simeq0{,}2$, inférieur à 2. **La concentration mesurée est compatible avec celle de l’eau de mer bretonne selon ce critère.**

Le terme associé au volume équivalent domine. Son incertitude relative est d’environ $2{,}7\ \%$, contre environ $0{,}67\ \%$ pour $C_2$ et $0{,}20\ \%$ pour $V_1$. La lecture du changement de pente est donc le principal facteur de précision parmi les trois termes fournis.

## Exercice 3 — Un parfum de rose (5 points)

### 1. Étude préliminaire

Un groupe caractéristique se reconnaît à l’enchaînement de ses atomes. En infrarouge, certaines liaisons produisent des bandes d’absorption dans des domaines de nombres d’onde caractéristiques. Une bande d’absorption apparaît comme un creux sur un graphe de transmittance.

### Q1

> [!INDICATION]
> Repérer le motif qui contient l’oxygène entouré dans le géraniol. Comparer ensuite les liaisons des oxygènes dans les deux structures.

#### Solution

Le groupe entouré sur le géraniol est le **groupe hydroxyle $\mathrm{{-}OH}$**. Il est porté par un carbone saturé. Le géraniol appartient à la famille des **alcools**. L’éthanoate de géranyle possède le groupe $\mathrm{{-}C(=O){-}O{-}}$ et appartient à la famille des **esters**.

### Q2

> [!INDICATION]
> Repérer les creux caractéristiques du spectre. Dans le tableau, choisir les liaisons qui permettent de départager un alcool et un ester.

#### Solution

La figure 1 présente une bande d’absorption intense et fine vers $1\,750\ \mathrm{cm^{-1}}$, caractéristique de la liaison $\mathrm{C{=}O}$. La large bande $\mathrm{O{-}H}$ d’un alcool, attendue entre $3\,200$ et $3\,700\ \mathrm{cm^{-1}}$, est absente. **Le spectre est donc celui de l’éthanoate de géranyle.**

> [!METHODE]
> Argumenter avec une bande caractéristique présente et, quand le spectre le permet, l’absence d’une bande attendue pour l’autre structure. Les bandes C–H sont communes aux deux espèces de l’exercice.

### 2. Transformation du géraniol en éthanoate de géranyle

Un mécanisme détaille les étapes élémentaires, avec un déplacement de doublets d’électrons à chaque étape. Le bilan réactionnel fixe les proportions entre les quantités consommées et formées. Ici, le titrage mesure la quantité d’un réactif restant, ce qui permet de remonter à la quantité d’ester formée.

### Q3

> [!INDICATION]
> Comparer les espèces engagées dans la première étape et produites dans la dernière. Chercher celle que le mécanisme restitue.

#### Solution

Un catalyseur accélère une transformation chimique et est régénéré au cours du mécanisme. Le proton $\mathrm{H^+}$ est capté à l’étape 1 puis libéré à l’étape 5. **L’espèce catalytique est donc $\mathrm{H^+}$, fourni par l’acide sulfurique ajouté.**

La consommation puis la régénération du proton se compensent dans le bilan. Le catalyseur accélère l’établissement de l’équilibre et laisse sa composition inchangée à température fixée.

### Q4

> [!INDICATION]
> Faire partir chaque flèche d’un doublet, libre sur un atome ou engagé dans une liaison. Repérer l’atome qui reçoit ce doublet.

> [!INDICATION]
> À l’étape 2, suivre à la fois la liaison qui se crée avec le carbone et la double liaison qui devient simple.

#### Solution

Sur la figure A2, on place les flèches courbes suivantes sur les réactifs de chaque étape.

- **Étape 1** — D’un doublet non liant de l’oxygène du carbonyle de l’acide éthanoïque vers le proton $\mathrm{H^+}$.
- **Étape 2** — D’un doublet non liant de l’oxygène du géraniol vers le carbone du carbonyle protoné. Une seconde flèche part de l’un des deux traits de la double liaison $\mathrm{C{=}O}$ et pointe vers l’oxygène chargé positivement.
- **Étape 5** — De la liaison $\mathrm{O{-}H}$ de l’ester protoné vers l’oxygène qui porte ce proton.

À l’étape 2, le déplacement d’un des deux doublets liants de $\mathrm{C{=}O}$ vers l’oxygène permet au carbone de satisfaire sa valence lorsque la nouvelle liaison C–O se forme. À l’étape 5, le proton part sans le doublet de la liaison rompue, que l’oxygène récupère.

### Q5

> [!INDICATION]
> Dans l’étape 4, comparer les groupes autour du carbone avant et après la rupture. Identifier ce qui est parti, puis faire le bilan entre réactifs et produits finaux.

#### Solution

À l’étape 4, le groupe partant porte deux hydrogènes et récupère le doublet de la liaison qui le lie au carbone. **L’espèce A est l’eau, de formule $\mathrm{H_2O}$.** L’équation-bilan est

$$
\boxed{\mathrm{CH_3COOH}+\mathrm{R{-}OH}\rightleftharpoons\mathrm{CH_3COO{-}R}+\mathrm{H_2O}}
$$

C’est l’oxygène du groupe $\mathrm{{-}OH}$ dessiné au-dessus du carbone qui reforme la double liaison $\mathrm{C{=}O}$. Les produits de l’étape 4 sont donc l’eau et l’ester encore protoné.

### Q6

> [!INDICATION]
> Relier l’augmentation de la température à l’efficacité des chocs entre réactifs.

#### Solution

**Le chauffage accélère l’estérification.** À température plus élevée, une plus grande proportion des chocs entre réactifs est suffisamment énergétique pour conduire à la transformation.

### Q7

> [!INDICATION]
> Comparer les densités des liquides des deux phases. Reprendre ensuite le contenu de chacune dans le protocole de séparation.

#### Solution

Le géraniol et l’éthanoate de géranyle ont des densités de $0{,}89$ et $0{,}92$, inférieures à celle de la phase aqueuse, voisine de $1{,}0$. La **phase organique supérieure** contient l’éthanoate de géranyle formé et le géraniol restant. La **phase aqueuse inférieure** contient l’eau, l’acide éthanoïque restant et les ions issus de l’acide sulfurique ajouté.

### Q8

> [!INDICATION]
> Calculer les quantités initiales avec les données adaptées à chaque réactif. Comparer le rapport obtenu au rapport des coefficients stœchiométriques.

#### Solution

Avec $V_A=50\ \mathrm{mL}$, la quantité initiale d’acide éthanoïque est

$$
n_{A,0}=C_AV_A
$$

$$
n_{A,0}=5{,}0\times10^{-2}\ \mathrm{mol}
$$

Pour le géraniol, on obtient

$$
n_{G,0}=\frac{m_G}{M_G}
$$

$$
n_{G,0}\simeq5{,}0\times10^{-2}\ \mathrm{mol}
$$

Les deux coefficients stœchiométriques valent 1. **Les réactifs sont introduits dans les proportions stœchiométriques à la précision des données.**

Le quotient $7{,}7/154{,}25$ donne environ $4{,}992\times10^{-2}\ \mathrm{mol}$ avant arrondi. On le compare à la quantité d’acide calculée avec le volume $50\times10^{-3}\ \mathrm L$. Les chiffres fournis justifient la comparaison à deux chiffres significatifs.

### Q9

> [!INDICATION]
> Écrire le transfert de proton de l’acide éthanoïque vers l’ion hydroxyde. Tirer de l’équation la relation entre les quantités introduites à l’équivalence.

> [!INDICATION]
> Chercher sur la figure 2 l’abscisse du milieu du saut de pH. Utiliser ce volume avec la concentration de la solution d’hydroxyde de sodium.

#### Solution

L’équation de la réaction support du titrage est

$$
\boxed{\mathrm{CH_3COOH_{(aq)}}+\mathrm{HO^-_{(aq)}}\longrightarrow\mathrm{CH_3COO^-_{(aq)}}+\mathrm{H_2O_{(l)}}}
$$

Sur la figure 2, l’équivalence se situe au point d’inflexion du saut de pH, où la pente est maximale. Son abscisse est $V_{B,E}\simeq33\ \mathrm{mL}$. On néglige la contribution des deux gouttes d’acide sulfurique au titrage, comme le permet l’énoncé. Les coefficients stœchiométriques de l’acide éthanoïque et des ions hydroxyde étant égaux, il vient

$$
n_{A,\mathrm{restant}}=C_BV_{B,E}
$$

Avec $C_B=1{,}0\ \mathrm{mol\,L^{-1}}$, on obtient

$$
\boxed{n_{A,\mathrm{restant}}\simeq3{,}3\times10^{-2}\ \mathrm{mol}}
$$

> [!METHODE]
> La recherche de la pente maximale, ou la méthode des tangentes parallèles, donne le volume équivalent. L’ion éthanoate formé étant une base, le pH à l’équivalence de ce titrage peut être supérieur à 7.

### Q10

> [!INDICATION]
> Déduire du dosage la quantité d’acide qui a réagi. Utiliser les coefficients de l’estérification pour obtenir l’ester formé et la quantité maximale théorique.

#### Solution

La quantité d’ester formé est égale à la quantité d’acide éthanoïque consommée.

$$
n_{\mathrm{EG},\text{formé}}=n_{A,0}-n_{A,\mathrm{restant}}
$$

$$
n_{\mathrm{EG},\text{formé}}\simeq1{,}7\times10^{-2}\ \mathrm{mol}
$$

La quantité maximale d’ester est d’environ $5{,}0\times10^{-2}\ \mathrm{mol}$ d’après le mélange stœchiométrique et la réaction écrite à Q5. Le rendement vaut

$$
\eta=\frac{n_{\mathrm{EG},\text{formé}}}{n_{\mathrm{EG,max}}}
$$

$$
\boxed{\eta\simeq34\,\%}
$$

Dans le cas général avec ces coefficients égaux à 1, la quantité maximale d’ester est la plus petite des deux quantités initiales de réactifs.

### 3. Utilisation du géraniol en parfumerie

Une fraction massique rapporte la masse d’un constituant à la masse du mélange. La densité d’un liquide rapporte sa masse volumique à celle de l’eau. Ces deux rapports sont sans unité.

### Q11

> [!INDICATION]
> Partir du volume d’une pulvérisation et de la densité pour calculer la masse de parfum correspondante.

> [!INDICATION]
> Convertir le pourcentage massique en fraction. Calculer ensuite la masse de géraniol d’une pulvérisation, puis la masse seuil pour la personne de l’énoncé.

> [!INDICATION]
> Exprimer les deux masses en milligrammes et traduire « inférieure » par une inégalité stricte. Chercher le dernier entier qui la vérifie.

#### Solution

La masse volumique du parfum est $\rho=d\rho_{\mathrm{eau}}$. Pour une pulvérisation de volume $V_{\mathrm p}$ et une fraction massique de géraniol $w$, la masse de géraniol délivrée est

$$
m_{\mathrm{G,p}}=w\,d\,\rho_{\mathrm{eau}}V_{\mathrm p}
$$

La fraction massique vaut $w=10^{-5}$. Avec $d=0{,}84$, $\rho_{\mathrm{eau}}=1{,}0\ \mathrm{g\,mL^{-1}}$ et $V_{\mathrm p}=0{,}15\ \mathrm{mL}$, on trouve

$$
m_{\mathrm{G,p}}=1{,}26\times10^{-3}\ \mathrm{mg}
$$

Pour une personne de $65\ \mathrm{kg}$, la masse seuil $m_{\mathrm{lim}}$ se calcule en multipliant sa masse par $17{,}75\ \mathrm{mg\,kg^{-1}}$.

$$
m_{\mathrm{lim}}=1\,153{,}75\ \mathrm{mg}
$$

Le nombre entier $N$ de pulvérisations doit satisfaire

$$
N<\frac{m_{\mathrm{lim}}}{m_{\mathrm{G,p}}}
$$

Le quotient vaut environ $915\,674{,}6$. Avec les valeurs de l’énoncé, on retient donc

$$
\boxed{N_{\max}=915\,674}
$$

Ce nombre est proche du million de pulvérisations, soit environ $140\ \mathrm L$ de parfum. Cette quantité dépasse de très loin un usage courant. Le calcul applique le seuil du sujet au seul géraniol.

> [!PIEGE]
> Passer d’un pourcentage à une fraction demande une division par 100. Garder les chiffres intermédiaires pour calculer la borne entière et utiliser l’ordre de grandeur pour commenter le résultat.

## Bilan

- **Mesures physiques.** Dans un circuit RC, relier la valeur finale de la tension à la constante de temps lue sur la courbe, puis revenir à la capacité. Une mesure éloignée de la référence peut révéler une hypothèse de modélisation à revoir. En interférences, vérifier la variable portée en abscisse et donner une unité à la pente avant de l’exploiter.
- **Titrages.** Partir de l’équation et conserver la quantité de soluté lors d’une dilution. En conductimétrie, repérer l’intersection des tendances et expliquer leurs pentes avec les ions présents. En pH-métrie, exploiter l’abscisse du saut de pH.
- **Chimie organique.** Associer structure, groupe caractéristique et bande IR. Pour tracer une flèche courbe, identifier son doublet de départ et l’atome qui reçoit les électrons. Pour calculer un rendement à partir du dosage d’un réactif restant, soustraire la quantité restante de la quantité initiale avant d’utiliser la stœchiométrie.
