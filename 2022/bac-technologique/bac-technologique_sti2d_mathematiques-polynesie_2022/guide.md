# Bac technologique STI2D — Mathématiques — Polynésie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3312d0d1e4ed32c4e0f5c41e7318f2d8703e41ff#diff-448e1cee534005844e2f2d858d766ea2b4181890f15733862febb63ef5854c4d) |

## Présentation du sujet

Cette épreuve de spécialité de **physique-chimie et mathématiques** dure trois heures. La calculatrice est autorisée dans les conditions précisées sur le sujet. Les deux pages du document réponse sont à rendre avec la copie.

- **Exercice 1 (4 points).** Modéliser le refroidissement d’une boisson par une suite, interpréter le signe d’un flux thermique et programmer la recherche d’un seuil.
- **Exercice 2 (6 points).** Mesurer une période sur un chronogramme et comparer le fondamental et les harmoniques de deux sons.
- **Exercice 3 (4 points).** Répondre à quatre questions indépendantes parmi six. Les choix couvrent l’équation différentielle, les nombres complexes, l’exponentielle, le logarithme et les variations.
- **Exercice 4 (6 points).** Choisir la pile à combustible au méthanol (A) ou la combustion du kérosène (B), puis indiquer ce choix sur la copie. Les deux options mobilisent la quantité de matière et la stœchiométrie.

Le corrigé traite l’ensemble des choix. Les questions directes de l’exercice 3 permettent d’avancer rapidement. Dans l’exercice 2, bien repérer les graduations et vérifier les unités. Sur le document réponse, compléter le tableau et le script de l’exercice 1 puis, si l’option A est choisie, le schéma de l’exercice 4. En cas de blocage, lire une indication, reprendre le calcul, puis vérifier avec la solution.

## Exercice 1 — Évolution de la température d’une boisson (4 points)

Une étape de la suite correspond à une seconde. Le modèle fait perdre à la boisson une fraction de son écart de température à l’air ambiant à chaque étape.

### Q1

> [!INDICATION]
> Examiner les deux interfaces. Dans quel milieu la chaleur se propage-t-elle au contact de la paroi ? L’air réchauffé près de la tasse peut-il se déplacer ?

#### Solution

Au contact de la boisson avec la paroi, l’énergie thermique se transmet **par conduction**. La chaleur se propage également par conduction dans la céramique. À l’extérieur, l’air qui se réchauffe au voisinage de la paroi se met en mouvement. On a donc un transfert **par convection** entre la tasse et l’air ambiant.

> [!METHODE]
> La conduction correspond à un transfert d’énergie au sein de la matière, sans déplacement d’ensemble. La convection accompagne le déplacement d’un fluide comme l’air.

### Q2

> [!INDICATION]
> Recalculer la température après une seconde à partir de la température initiale. Réutiliser chaque valeur obtenue à l’étape suivante et arrondir au moment de remplir le tableau.

#### Solution

En appliquant la récurrence à la température initiale, on calcule

$$
\theta_1=90-0{,}002(90-20)
$$

La valeur obtenue est $89{,}86$. On repart de cette valeur pour effectuer le deuxième calcul.

$$
\theta_2=89{,}86-0{,}002(89{,}86-20)
$$

La température vaut alors $89{,}72028\,^\circ\mathrm{C}$. On applique une dernière fois la récurrence.

$$
\theta_3=89{,}72028-0{,}002(89{,}72028-20)
$$

On obtient $89{,}58083944\,^\circ\mathrm{C}$. Le tableau du document réponse présente les températures à trois chiffres significatifs.

| Temps (s) | Température (°C) |
| --- | --- |
| 0 | 90,0 |
| 1 | 89,9 |
| 2 | **89,7** |
| 3 | **89,6** |

> [!PIEGE]
> Si l’on repart de $89{,}9$ à la première seconde, l’arrondi se propage dans les calculs. Garder en mémoire la valeur calculée pour obtenir les termes suivants.

### Q3

> [!INDICATION]
> Pour établir la variation, prendre la température finale moins la température initiale. Ici, l’énoncé demande de partir des deux valeurs affichées dans le tableau.

#### Solution

Pendant la première seconde, la température tabulée passe de $90{,}0\,^\circ\mathrm{C}$ à $89{,}9\,^\circ\mathrm{C}$. La variation utilisée est

$$
\Delta\theta=(89{,}9-90{,}0)\,^\circ\mathrm{C}
$$

La relation fournie est

$$
\phi=\frac{mC_{\mathrm{th}}\Delta\theta}{\Delta t}
$$

Avec $\Delta t=1\,\mathrm{s}$, on calcule

$$
\phi=\frac{0{,}400\times 4\,180\times(-0{,}1)}{1}\,\mathrm{W}
$$

Le résultat du calcul sur les valeurs du tableau est **$-167{,}2\,\mathrm{W}$**. Le produit $mC_{\mathrm{th}}\Delta\theta$ s’exprime en joules, puis la division par la durée donne des joules par seconde, donc des watts.

> [!PIEGE]
> La variation de température est petite devant les températures. L’arrondi à $89{,}9\,^\circ\mathrm{C}$ change sensiblement le calcul. Avec la valeur avant arrondi de Q2, la variation serait de $-0{,}14\,^\circ\mathrm{C}$ et le flux d’environ $-234\,\mathrm{W}$. L’écart vient de la précision du tableau.

### Q4

> [!INDICATION]
> Repérer quelle grandeur du numérateur peut être négative. Relier son signe au sens du transfert spontané de chaleur.

#### Solution

La masse, la capacité thermique massique et la durée sont positives. Dans la formule de Q3, le signe du flux est donc celui de $\Delta\theta$. Le signe négatif traduit une diminution de l’énergie de la boisson. **La chaleur passe de la boisson vers l’air ambiant par l’intermédiaire de la tasse.** Ce sens est cohérent avec le passage spontané de chaleur du milieu le plus chaud vers le milieu le plus froid.

### Q5

> [!INDICATION]
> La boucle doit continuer tant que la boisson est trop chaude d’après le critère du sujet. Examiner ce que doit faire le programme si la température vaut exactement le seuil.

> [!INDICATION]
> La variable de température contient la valeur au rang précédent au moment où le membre droit de l’affectation est évalué. Traduire la récurrence de Q2 en Python.

#### Solution

```python
def temps():
    n = 0
    theta = 90
    while theta > 50:
        n = n + 1
        theta = -0.002 * (theta - 20) + theta
    return n
```

Avant la première itération, `n` vaut zéro et `theta` représente la température initiale. À chaque passage, le compteur augmente d’une seconde et `theta` prend la température suivante. Le test s’arrête dès que $\theta_n\leq 50$. Le compteur renvoyé donne ainsi **la première seconde où le seuil est atteint ou franchi**.

On peut vérifier que le modèle finit par franchir le seuil en suivant l’écart à la température ambiante.

$$
\theta_{n+1}-20=0{,}998(\theta_n-20)
$$

Cet écart est initialement positif. Il est multiplié à chaque seconde par un coefficient entre 0 et 1, donc il décroît vers zéro.

### Q6

> [!INDICATION]
> Mettre le temps d’attente et la valeur renvoyée par le programme dans la même unité avant de les comparer.

#### Solution

$$
10\,\mathrm{min}=600\,\mathrm{s}
$$

La boucle donne $424\,\mathrm{s}$, soit 7 min 4 s, pour atteindre le seuil. La température continue ensuite de décroître. Comme $600>424$, **l’attente de dix minutes est suffisante selon le critère de l’énoncé**.

## Exercice 2 — Étude du son d’un violon (6 points)

Le chronogramme présente le signal en fonction du temps. Le spectre présente ses composantes en fonction de la fréquence. Les abscisses et les ordonnées ont donc des rôles différents dans les deux documents.

### Q1

> [!INDICATION]
> Sélectionner deux grands creux éloignés qui occupent la même place dans le motif. Compter les intervalles entre ces creux, puis diviser le temps écoulé par ce nombre.

#### Solution

Le document 1 permet de repérer le premier grand creux vers $0{,}55\,\mathrm{ms}$ et le dernier grand creux semblable vers $18{,}8\,\mathrm{ms}$. Il y a huit creux de ce type en comptant les deux extrêmes, donc sept périodes. Pour la mesure sur cet intervalle, on écrit

$$
T=\frac{t_{\mathrm{dernier}}-t_{\mathrm{premier}}}{7}
$$

Le quotient $(18{,}8-0{,}55)/7$ donne **une période d’environ $2{,}6\,\mathrm{ms}$**.

> [!METHODE]
> Mesurer sur plusieurs périodes répartit l’incertitude des deux lectures sur plusieurs motifs. Sur un signal complexe, choisir à chaque extrémité le même détail du motif, par exemple le creux le plus profond.

### Q2

> [!INDICATION]
> Relier la durée d’un motif au nombre de motifs par seconde. Convertir d’abord les millisecondes en secondes.

#### Solution

La fréquence en hertz est l’inverse de la période exprimée en secondes.

$$
f=\frac{1}{T}
$$

La période lue est d’environ $2{,}6\times10^{-3}\,\mathrm{s}$. Le quotient $1/(2{,}6\times10^{-3})$ donne environ $385\,\mathrm{Hz}$. **Le résultat est voisin de $390\,\mathrm{Hz}$**, compte tenu de la précision du chronogramme.

### Q3

> [!INDICATION]
> Comparer la fréquence lue au pied du pic A à celle obtenue à partir du chronogramme.

#### Solution

Le fondamental a la fréquence du signal périodique. Le pic A est situé vers $390\,\mathrm{Hz}$ sur l’axe horizontal du document 2. Cette valeur concorde avec la fréquence calculée en Q2. **Le pic A est donc le fondamental du signal.**

> [!PIEGE]
> Le pic B est plus haut que le pic A sur le spectre. Son ordonnée indique une amplitude plus forte. Le fondamental est identifié par sa fréquence.

### Q4

> [!INDICATION]
> Projeter chaque sommet sur l’axe horizontal et estimer sa position entre deux graduations.

#### Solution

Le pic B est situé un peu à droite de la graduation à $750\,\mathrm{Hz}$. Le pic C est situé entre celles à $1\,000\,\mathrm{Hz}$ et $1\,250\,\mathrm{Hz}$. Les lectures donnent

$$
\boxed{f_B\simeq 780\,\mathrm{Hz}}
$$

$$
\boxed{f_C\simeq 1\,170\,\mathrm{Hz}}
$$

### Q5

> [!INDICATION]
> Diviser la fréquence de chaque harmonique par la fréquence du fondamental. Examiner si les rapports sont proches d’entiers.

#### Solution

Pour un harmonique de rang $n$, la fréquence doit vérifier

$$
f_n=n f_1
$$

Avec $f_1\simeq 390\,\mathrm{Hz}$, le quotient $780/390$ donne $2$ et le quotient $1\,170/390$ donne $3$. On retrouve donc à la précision du spectre

$$
f_B\simeq 2f_1
$$

$$
f_C\simeq 3f_1
$$

**La relation est vérifiée pour les deux pics.**

### Q6

> [!INDICATION]
> Reprendre les multiplicateurs déterminés en Q5 et les interpréter comme des rangs.

#### Solution

Le rang indique combien de fois la fréquence de l’harmonique contient celle du fondamental, de rang 1. **B est de rang 2 et C de rang 3.**

### Q7

> [!INDICATION]
> Rappeler quelle fréquence fixe la hauteur d’un son. Dans le document 3, repérer le premier pic marqué que l’on peut comparer au fondamental du violon.

#### Solution

Le premier pic principal du son synthétisé est d’abscisse voisine de $390\,\mathrm{Hz}$. Le violon présente son fondamental vers la même fréquence. Comme **la hauteur musicale dépend de la fréquence du fondamental**, les deux notes ont la même hauteur à la précision des documents.

### Q8

> [!INDICATION]
> Au-delà du fondamental, comparer les zones de fréquence où apparaissent les pics marqués. Relier ces composantes à la notion de timbre.

#### Solution

Le timbre dépend des harmoniques présents et de leurs amplitudes relatives. Les deux spectres montrent des composantes marquées près du fondamental, puis dans les zones de ses premiers multiples, autour de $0{,}8\,\mathrm{kHz}$ et $1{,}2\,\mathrm{kHz}$. Les deux sons sont complexes et **cette parenté de composition spectrale explique que le son synthétisé rappelle le timbre du violon**.

Le spectre du violon présente un deuxième pic principal plus haut que le premier. Le spectre synthétisé présente deux premiers pics principaux de hauteurs proches. La ressemblance se juge ici qualitativement, à partir de l’ensemble des pics.

## Exercice 3 — Questions indépendantes (4 points)

Les six solutions suivent la numérotation du sujet. Pour choisir quatre questions en épreuve, repérer celles dont on sait justifier chaque étape, notamment le domaine d’une équation et le signe d’une dérivée.

### Q1

> [!INDICATION]
> Calculer séparément la dérivée de la fonction et le résultat de sa substitution dans le membre de droite. Évaluer ensuite la fonction au temps initial.

#### Solution

Pour une constante $a$, la dérivée de $t\mapsto\mathrm{e}^{at}$ est $t\mapsto a\mathrm{e}^{at}$. Le terme constant de $\theta$ a une dérivée nulle. Ainsi

$$
\theta'(t)=-8\mathrm{e}^{-0{,}1t}
$$

Le membre de droite, évalué avec la fonction proposée, vaut

$$
-0{,}1\theta(t)+7=-0{,}1\bigl(80\mathrm{e}^{-0{,}1t}+70\bigr)+7
$$

Le terme constant est nul et le coefficient de l’exponentielle vaut $-8$. On retrouve bien $\theta'(t)$ pour tout $t$ du domaine. Enfin, $\mathrm{e}^0=1$, donc

$$
\theta(0)=80+70
$$

**La fonction satisfait l’équation différentielle et la condition initiale $\theta(0)=150$.**

### Q2

> [!INDICATION]
> Calculer le module puis diviser les parties réelle et imaginaire par ce module. Repérer sur le cercle trigonométrique l’angle associé à ce cosinus et à ce sinus.

> [!INDICATION]
> Dans la forme exponentielle, suivre séparément l’effet de la puissance sur le module et sur l’argument.

#### Solution

**a.** Dans le plan complexe, le point d’affixe $z=-1+\mathrm{i}$ a pour coordonnées $(-1\,;1)$. Son module se calcule par

$$
|z|=\sqrt{(-1)^2+1^2}
$$

Ce module vaut $\sqrt 2$. Le quotient $z/\sqrt 2$ a une partie réelle de $-\sqrt 2/2$ et une partie imaginaire de $\sqrt 2/2$. L’argument cherché est dans le deuxième quadrant et les deux valeurs trigonométriques correspondent à $3\pi/4$. On obtient

$$
\boxed{z=\sqrt 2\,\mathrm{e}^{\mathrm{i}3\pi/4}}
$$

**b.** Le module est élevé à la quatrième puissance et l’argument est multiplié par quatre.

$$
z^4=(\sqrt 2)^4\mathrm{e}^{\mathrm{i}(4\times3\pi/4)}
$$

Le sinus de $3\pi$ est nul et son cosinus vaut $-1$. Donc $z^4=-4$ et **$\operatorname{Im}(z^4)=0$**.

### Q3

> [!INDICATION]
> Calculer la valeur de l’énergie à atteindre, puis isoler l’exponentielle. Quelle fonction permet de faire apparaître son exposant ?

> [!INDICATION]
> Le modèle donne le temps en heures. Convertir la partie décimale d’une heure en minutes avant d’arrondir.

#### Solution

L’accumulateur doit stocker la moitié de $18\,\mathrm{kWh}$, soit $9\,\mathrm{kWh}$. L’équation $E(t_0)=9$ se simplifie en

$$
\mathrm{e}^{-0{,}45t_0}=\frac12
$$

Le logarithme est défini pour les deux membres, qui sont strictement positifs.

$$
-0{,}45t_0=\ln\left(\frac12\right)
$$

Puisque $\ln(1/2)=-\ln 2$, on obtient

$$
t_0=\frac{\ln 2}{0{,}45}\,\mathrm{h}
$$

Le calcul donne environ $1{,}5403\,\mathrm{h}$, soit $92{,}4\,\mathrm{min}$. La dérivée $E'(t)=8{,}1\mathrm{e}^{-0{,}45t}$ est positive pour tout $t$. Ainsi, la quantité d’énergie est au moins égale à la moitié de la capacité à partir de $t_0$. **À la minute près, cet instant se situe 1 h 32 min après le branchement.**

### Q4

> [!INDICATION]
> Sur l’intervalle donné, déterminer le signe du dénominateur. Résoudre ensuite l’inéquation obtenue en étudiant le numérateur.

#### Solution

Sur $]0\,;+\infty[$, le dénominateur $x$ est strictement positif. Pour trouver le signe de $f'(x)$, on étudie donc le signe de $2-3x$. Ce numérateur s’annule lorsque $x=2/3$. Il est positif à gauche de cette valeur et négatif à droite.

**La fonction $f$ est strictement croissante sur $]0\,;\frac23]$ et strictement décroissante sur $[\frac23\,;+\infty[$.** Son maximum est atteint pour $x=2/3$.

> [!METHODE]
> Pour une dérivée sous forme de quotient, déterminer le signe de chaque facteur sur le domaine avant de dresser les variations. Ici, $0$ est exclu du domaine.

### Q5

> [!INDICATION]
> Vérifier le domaine des logarithmes. Transformer les coefficients devant les logarithmes en exposants, puis regrouper les deux termes de gauche.

#### Solution

Pour $x>0$, les arguments $x$ et $x+30$ sont strictement positifs. Une différence de logarithmes est le logarithme du quotient. En utilisant aussi la règle $\ln(a^k)=k\ln a$ pour $a>0$, on trouve

$$
\ln\left(\frac{x^3}{x+30}\right)=\ln(25)
$$

Le logarithme est strictement croissant sur $]0\,;+\infty[$. On peut donc égaler les arguments.

$$
\frac{x^3}{x+30}=25
$$

On reconnaît une solution en comparant $10^3$ et $25(10+30)$, qui valent tous deux $1\,000$. Pour établir l’unicité, on peut factoriser l’équation polynomiale obtenue après multiplication par $x+30$.

$$
x^3-25x-750=(x-10)(x^2+10x+75)
$$

Le second facteur est strictement positif sur le domaine. **La solution est donc $x=10$, réponse c.**

### Q6

> [!INDICATION]
> Pour la hauteur initiale, identifier la valeur à donner au temps et calculer l’exponentielle correspondante.

> [!INDICATION]
> Lorsque le temps augmente indéfiniment, regarder le sens dans lequel évolue l’exposant de la fonction. En déduire la limite de l’exponentielle.

#### Solution

**a.** La hauteur initiale correspond à $t=0$. Le terme exponentiel est alors égal à $1$, ce qui donne

$$
h(0)=(-15+18)\,\mathrm{m}
$$

**La hauteur initiale est de 3 m.**

**b.** L’exposant $-0{,}2t$ tend vers $-\infty$ lorsque $t$ tend vers $+\infty$. L’exponentielle tend alors vers zéro et il reste le terme constant.

$$
\boxed{\lim_{t\to+\infty}h(t)=18\,\mathrm{m}}
$$

L’exponentielle est positive à tout instant fini. Le terme $-15\mathrm{e}^{-0{,}2t}$ est donc négatif et se rapproche de zéro. **La nacelle s’approche de 18 m en restant en dessous de cette hauteur dans le modèle.**

## Exercice 4 – A — Pile à combustible au méthanol (6 points)

Les demi-équations indiquent la quantité d’électrons échangée par mole de méthanol. Elle permet de passer de la quantité de carburant à une charge électrique, puis à l’énergie disponible pour la batterie.

### Q1

> [!INDICATION]
> Dans chaque demi-équation, repérer si les électrons figurent dans les réactifs ou dans les produits. Associer chaque situation au nom de l’électrode.

#### Solution

Un réducteur subit une oxydation lorsqu’il cède des électrons. C’est le cas du méthanol à **l’anode, électrode 2**. Un oxydant subit une réduction lorsqu’il capte des électrons. C’est le cas du dioxygène à **la cathode, électrode 1**.

### Q2

> [!INDICATION]
> Repérer l’électrode qui fournit les électrons au circuit extérieur. Sur le dessin, utiliser la flèche des électrons pour retrouver celle du courant dans la charge.

#### Solution

L’anode fournit les électrons au circuit extérieur. Dans une pile en fonctionnement, elle constitue donc le **pôle $-$**, à gauche du dessin. La cathode reçoit les électrons et constitue le **pôle $+$**, à droite.

Le courant conventionnel est orienté en sens inverse du mouvement des électrons dans le circuit extérieur. **Tracer la flèche du courant de la cathode à droite vers l’anode à gauche, à travers la charge.**

### Q3

> [!INDICATION]
> Chercher un multiple commun des nombres d’électrons figurant dans les deux demi-équations. Multiplier chaque demi-équation en entier pour disposer du même nombre d’électrons de part et d’autre.

#### Solution

Les coefficients des électrons sont 4 et 6. Leur plus petit multiple commun vaut 12. On multiplie par 3 la réduction du dioxygène.

$$
3\,\mathrm{O_2(g)}+12\,\mathrm{H^+(aq)}+12\,\mathrm{e^-}\longrightarrow 6\,\mathrm{H_2O(\ell)}
$$

On multiplie par 2 l’oxydation du méthanol.

$$
2\,\mathrm{CH_3OH(aq)}+2\,\mathrm{H_2O(\ell)}\longrightarrow 2\,\mathrm{CO_2(g)}+12\,\mathrm{H^+(aq)}+12\,\mathrm{e^-}
$$

En additionnant, on élimine les électrons et les ions hydrogène présents en quantités égales dans les deux membres. Six molécules d’eau apparaissent parmi les produits et deux parmi les réactifs, ce qui donne quatre molécules d’eau produites au bilan.

$$
\boxed{2\,\mathrm{CH_3OH(aq)}+3\,\mathrm{O_2(g)}\longrightarrow 2\,\mathrm{CO_2(g)}+4\,\mathrm{H_2O(\ell)}}
$$

### Q4

> [!INDICATION]
> Compter les atomes de chaque élément dans toute la formule du méthanol, puis additionner leurs contributions à la masse molaire.

#### Solution

Le groupe $\mathrm{CH_3}$ porte trois atomes d’hydrogène et le groupe $\mathrm{OH}$ en porte un. Avec un atome de carbone et un d’oxygène, on obtient

$$
M(\mathrm{CH_3OH})=M(\mathrm C)+4M(\mathrm H)+M(\mathrm O)
$$

Le calcul $12{,}0+4\times 1{,}00+16{,}0$ donne **$32{,}0\,\mathrm{g\,mol^{-1}}$**.

### Q5

> [!INDICATION]
> Utiliser d’abord la masse volumique pour obtenir une masse de méthanol. Passer ensuite de cette masse à une quantité de matière.

#### Solution

La masse de méthanol est donnée par

$$
m=\rho V
$$

Avec une masse volumique de $792\,\mathrm{g\,L^{-1}}$ et un volume de $1\,\mathrm{L}$, la masse étudiée est de $792\,\mathrm{g}$. La quantité de matière est alors

$$
n(\mathrm{CH_3OH})=\frac{m}{M(\mathrm{CH_3OH})}
$$

Le quotient $792/32{,}0$ donne $24{,}75\,\mathrm{mol}$, soit **$24{,}8\,\mathrm{mol}$**. On conserve $24{,}75$ pour le calcul suivant.

### Q6

> [!INDICATION]
> Dans la demi-équation de l’électrode 2, comparer les coefficients du méthanol et des électrons.

#### Solution

La demi-équation montre qu’une mole de méthanol consommée libère six moles d’électrons. Pour la quantité de méthanol calculée en Q5, on a

$$
n(\mathrm{e^-})=6n(\mathrm{CH_3OH})
$$

Le produit $6\times24{,}75$ donne $148{,}5\,\mathrm{mol}$. À trois chiffres significatifs, **la quantité de matière d’électrons est de $149\,\mathrm{mol}$**.

### Q7

> [!INDICATION]
> La constante de Faraday est fournie en coulombs par mole. Vérifier par les unités comment l’utiliser, puis employer l’équivalence entre ampère-heure et coulomb.

#### Solution

La charge associée à la quantité d’électrons calculée est

$$
Q=n(\mathrm{e^-})F
$$

L’application numérique donne

$$
Q=148{,}5\times96\,500\,\mathrm{C}
$$

Le résultat est $14\,330\,250\,\mathrm{C}$, soit environ **$1{,}43\times10^7\,\mathrm{C}$**.

Une charge de $3\,600\,\mathrm{C}$ correspond à $1\,\mathrm{A\,h}$. Le quotient $14\,330\,250/3\,600$ donne $3\,980{,}625\,\mathrm{A\,h}$, soit environ **$3{,}98\times10^3\,\mathrm{A\,h}$**.

### Q8

> [!INDICATION]
> À tension constante, combiner la tension nominale et la charge. Appliquer ensuite le rendement sous forme décimale.

#### Solution

L’énergie électrique théorique dans le modèle se calcule en multipliant la charge disponible par la tension nominale. Le rendement donne la fraction de cette énergie qui est utile.

$$
E_{\mathrm{utile}}=\eta U_{\mathrm{pile}}Q
$$

Avec la charge en ampères-heures, l’énergie est calculée en wattheures.

$$
E_{\mathrm{utile}}=0{,}25\times12\times3\,980{,}625\,\mathrm{W\,h}
$$

La valeur obtenue est voisine de $11\,942\,\mathrm{W\,h}$, soit **$12\,\mathrm{kW\,h}$** après arrondi.

> [!METHODE]
> Le produit d’une tension en volts par une charge en coulombs s’exprime en joules. Avec une charge en ampères-heures, il s’exprime en wattheures. Un kilowattheure vaut mille wattheures.

### Q9

> [!INDICATION]
> Calculer l’énergie d’une seule recharge avec les données de la batterie. L’exprimer dans la même unité que l’énergie utile de la pile avant de former le rapport.

#### Solution

Dans le modèle, une recharge de la batterie demande l’énergie

$$
E_{\mathrm{batterie}}=U_{\mathrm{batterie}}Q_{\mathrm{batterie}}
$$

Le produit $12\times100$ donne $1\,200\,\mathrm{W\,h}$, soit $1{,}2\,\mathrm{kW\,h}$. Le nombre de recharges estimé s’écrit

$$
N=\frac{E_{\mathrm{utile}}}{E_{\mathrm{batterie}}}
$$

En gardant la valeur de l’énergie utile avant l’arrondi de Q8, on obtient environ $9{,}95$. **La valeur annoncée de dix recharges est cohérente à la précision des données.**

## Exercice 4 – B — Combustion du kérosène (6 points)

L’équation de combustion donne le rapport entre la quantité de carburant consommée et la quantité de dioxyde de carbone produite. Pour utiliser ce rapport, on convertit d’abord la masse de carburant en moles.

### Q1

> [!INDICATION]
> Identifier le symbole encadré dans le document et relier les précautions à la cause du danger indiqué par ce symbole.

#### Solution

Le pictogramme représente une flamme. Il indique que **le kérosène est inflammable**. Les précautions associées consistent à l’éloigner des sources de chaleur et d’inflammation comme les flammes nues et les étincelles. Il faut également s’abstenir de fumer à proximité.

### Q2

> [!INDICATION]
> Avec les deux coefficients déjà donnés, vérifier le carbone. Équilibrer ensuite l’hydrogène, puis l’oxygène en comptant les atomes dans les deux produits.

#### Solution

Deux molécules de carburant contiennent $20$ atomes de carbone, déjà repris par les $20$ molécules de dioxyde de carbone. Elles contiennent aussi $44$ atomes d’hydrogène. Une molécule d’eau contient deux atomes d’hydrogène, donc il en faut $22$.

Le dioxyde de carbone et l’eau contiennent au total $40+22$ atomes d’oxygène. Il faut donc $31$ molécules de dioxygène pour fournir ces $62$ atomes.

$$
\boxed{2\,\mathrm{C_{10}H_{22}(\ell)}+31\,\mathrm{O_2(g)}\longrightarrow 20\,\mathrm{CO_2(g)}+22\,\mathrm{H_2O(g)}}
$$

### Q3

> [!INDICATION]
> Mettre la masse du carburant dans l’unité utilisée au numérateur de la masse molaire.

#### Solution

La masse molaire est donnée en grammes par mole. Pour le calcul, $500\,\mathrm{kg}$ correspondent à $500\,000\,\mathrm{g}$. On utilise la relation

$$
n_k=\frac{m_k}{M_k}
$$

Le quotient $500\,000/142$ donne environ $3\,521\,\mathrm{mol}$, soit **$3{,}52\times10^3\,\mathrm{mol}$** de kérosène pour vingt-quatre heures.

### Q4

> [!INDICATION]
> Lire dans l’équation combien de moles de dioxyde de carbone sont formées pour le nombre de moles de kérosène indiqué. En déduire le facteur à appliquer à la quantité de Q3.

#### Solution

L’équation donne vingt moles de $\mathrm{CO_2}$ produites pour deux moles de carburant consommées. On a donc

$$
n_{\mathrm{CO_2}}=\frac{20}{2}n_k
$$

En multipliant la quantité de Q3 par $10$, on trouve bien **$3{,}52\times10^4\,\mathrm{mol}$**.

### Q5

> [!INDICATION]
> Calculer la masse molaire du dioxyde de carbone à partir de sa formule. La multiplier ensuite par le nombre de moles obtenu en Q4.

#### Solution

Une molécule de dioxyde de carbone contient un atome de carbone et deux d’oxygène. Sa masse molaire vaut

$$
M(\mathrm{CO_2})=M(\mathrm C)+2M(\mathrm O)
$$

La somme $12{,}0+2\times16{,}0$ donne $44{,}0\,\mathrm{g\,mol^{-1}}$. La masse rejetée se calcule par

$$
m_{\mathrm{CO_2}}=n_{\mathrm{CO_2}}M(\mathrm{CO_2})
$$

Le produit donne environ $1{,}55\times10^6\,\mathrm{g}$. Comme une tonne vaut un million de grammes, cela représente **$1{,}55\,\mathrm{t}$** de dioxyde de carbone en 24 h.

### Q6

> [!INDICATION]
> Calculer combien de fois la durée de vingt-quatre heures est contenue dans la durée totale du vol. Arrondir à la tonne à la fin.

#### Solution

Dans l’hypothèse retenue, chaque heure de vol entraîne la même consommation de carburant et donc la même masse de dioxyde de carbone rejetée. On prolonge le calcul de Q5 par proportionnalité.

$$
m_{560}=\frac{560}{24}m_{24}
$$

Le facteur de durée est d’environ $23{,}3$. La masse totale obtenue est voisine de $36{,}2\,\mathrm{t}$. **L’avion modélisé rejetterait 36 t de dioxyde de carbone, arrondies à la tonne.**

## Bilan

- **Refroidissement.** Calculer les termes d’une suite avec les valeurs avant arrondi. Dans une boucle de seuil, faire correspondre la condition du `while` à l’inégalité du sujet et interpréter le compteur en secondes.
- **Acoustique.** Mesurer plusieurs motifs pour estimer la période. Après conversion en secondes, son inverse donne la fréquence. Le fondamental fixe la hauteur, et la répartition des amplitudes entre les harmoniques contribue au timbre.
- **Mathématiques.** Pour vérifier une équation différentielle, contrôler l’équation et la condition initiale. Dans une résolution avec le logarithme, préciser le domaine. Pour interpréter une limite, préciser quelle grandeur tend vers quelle valeur et dans quelle unité.
- **Chimie.** Passer des grammes aux moles avant d’appliquer les coefficients de l’équation. Pour la pile, suivre séparément la capacité en coulombs ou en ampères-heures et l’énergie en joules ou en wattheures. Pour la combustion, appliquer le rapport de durées à la masse produite avec le même débit de carburant.
