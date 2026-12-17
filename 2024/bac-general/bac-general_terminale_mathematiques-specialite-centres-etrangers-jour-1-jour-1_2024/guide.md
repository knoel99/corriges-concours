# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 1 — 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0bd076f7d0892ba44fe4fd84a83f9078f91132a4#diff-57c10ad7ccf4ae68135b6682701f100c0afc3f312ec0cf43a3755252d481ae02) |

## Présentation du sujet

Épreuve écrite de l'enseignement de spécialité mathématiques du baccalauréat général, session 2024, centres étrangers, jour 1 (sujet 24-MATJ1G11, six pages). L'épreuve dure 4 heures. Les calculatrices avec mode examen actif et les calculatrices sans mémoire de type « collège » sont autorisées. Le sujet comporte quatre exercices notés chacun sur 5 points. Ils portent sur des thèmes distincts et ne font pas référence les uns aux autres : on peut les traiter dans l'ordre de son choix.

**Thèmes et découpage.**

- **Exercice 1 — Fonction et probabilités conditionnelles.** La partie A étudie une fonction quotient : dérivée, puis sens de variation. La partie B modélise un test antidopage par un arbre pondéré : probabilités composées, probabilités totales, puis probabilité conditionnelle « inversée ». Elle montre que la valeur prédictive positive du test est l'image par la fonction de la partie A de la proportion de sportifs dopés, et exploite la croissance de cette fonction.
- **Exercice 2 — Suite récurrente.** Étude de la fonction $x\mapsto 2x\,\mathrm{e}^{-x}$ sur $[0\,;1]$ (points fixes, dérivée, variations), puis de la suite définie par $u_{n+1}=f(u_n)$ : raisonnement par récurrence, théorème de convergence monotone, limite par continuité, algorithme de seuil en Python.
- **Exercice 3 — Équations différentielles.** Équation $y'=y$, puis équation avec second membre $y'=y-\cos x-3\sin x$ : vérification d'une solution particulière, structure « solution particulière + solutions de l'équation homogène », condition initiale, puis calcul d'une intégrale par une primitive.
- **Exercice 4 — Géométrie dans l'espace.** Points non alignés, vecteur normal et équation cartésienne d'un plan, points non coplanaires, hauteurs d'un tétraèdre, intersection de deux droites données par des représentations paramétriques, projeté orthogonal et distance d'un point à un plan.

**Notions du programme mobilisées.** Dérivation (quotient, produit, exponentielle) et sens de variation ; probabilités conditionnelles et formule des probabilités totales ; raisonnement par récurrence, suites monotones, limite et continuité ; fonction logarithme népérien ; équations différentielles du premier ordre ; primitives et intégrales ; produit scalaire, plans et droites de l'espace.

**Difficulté et longueur.** Sujet classique, de longueur raisonnable : environ une heure par exercice. Les difficultés sont ponctuelles : justifier proprement la limite de la suite (exercice 2, question 3), obtenir le rang demandé à la calculatrice (exercice 2, question 4.c), raisonner par équivalences (exercice 3, question 4), résoudre un système de trois équations à deux inconnues (exercice 4, question 3.b).

**Questions à ne pas laisser passer.** Exercice 1 : A.1, A.2 et B.1 à B.3. Exercice 2 : 1.a à 1.c et 2.b. Exercice 3 : 1, 2, 3, 6 et 7. Exercice 4 : 1, 2.a à 2.c et 4.a. Ce sont des applications directes du cours.

**Gestion du temps.** Commencer par l'exercice le plus familier et garder une dizaine de minutes pour relire. Plusieurs résultats intermédiaires sont donnés par l'énoncé (expression de la dérivée en partie A, probabilité de l'événement $T$, équation du plan, limite de la suite) : une question bloquante ne doit pas empêcher de traiter les suivantes. Le sujet précise que les traces de recherche, même incomplètes ou infructueuses, sont valorisées.

**Mode d'emploi.** Chercher seul ; en cas de blocage, lire la première indication, réessayer, puis la suivante ; ne lire la solution qu'après un nouvel essai.

## Exercice 1 — Partie A

La partie A est une étude de fonction rapide : dériver un quotient, puis lire le sens de variation sur le signe de la dérivée. Le résultat de la question 2 sert à la question 5.b de la partie B.

**Rappels de cours.** Si $u$ et $v$ sont dérivables sur un intervalle et si $v$ ne s'y annule pas, le quotient est dérivable sur cet intervalle et :

$$
\left(\frac{u}{v}\right)'=\frac{u'v-uv'}{v^2}
$$

Si la dérivée d'une fonction est strictement positive sur un intervalle, sauf éventuellement en un nombre fini de points où elle s'annule, la fonction est strictement croissante sur cet intervalle.

### Q1

> [!INDICATION]
> Reconnaître la forme $\dfrac{u}{v}$ et vérifier d'abord que le dénominateur ne s'annule pas sur $[0\,;1]$.

> [!INDICATION]
> Après avoir appliqué la formule, développer le numérateur : deux termes se compensent.

#### Solution

Pour tout $x\in[0\,;1]$, on a $0{,}93x+0{,}03\ge 0{,}03$ : le dénominateur ne s'annule pas sur $[0\,;1]$. La fonction $f$ est donc dérivable sur cet intervalle, comme quotient de deux fonctions affines dont le dénominateur ne s'annule pas.

On pose $u(x)=0{,}96x$ et $v(x)=0{,}93x+0{,}03$. Alors $u'(x)=0{,}96$ et $v'(x)=0{,}93$.

Pour tout $x\in[0\,;1]$ :

$$
\begin{aligned}
f'(x) &= \frac{u'(x)\,v(x)-u(x)\,v'(x)}{v(x)^2} \\
&= \frac{0{,}96\,(0{,}93x+0{,}03)-0{,}96x\times 0{,}93}{(0{,}93x+0{,}03)^2} \\
&= \frac{0{,}96\times 0{,}93x+0{,}96\times 0{,}03-0{,}96\times 0{,}93x}{(0{,}93x+0{,}03)^2} \\
&= \frac{0{,}96\times 0{,}03}{(0{,}93x+0{,}03)^2}
\end{aligned}
$$

Comme $0{,}96\times 0{,}03=0{,}0288$, on obtient, pour tout $x\in[0\,;1]$ :

$$
\boxed{f'(x)=\frac{0{,}0288}{(0{,}93x+0{,}03)^2}}
$$

> [!METHODE]
> Pour une fonction de la forme $x\mapsto\dfrac{ax+b}{cx+d}$, le numérateur de la dérivée est la constante $ad-bc$.
> Ici $a=0{,}96$, $b=0$, $c=0{,}93$ et $d=0{,}03$ : c'est un contrôle rapide du calcul.

> [!PIEGE]
> Inutile de développer $(0{,}93x+0{,}03)^2$ : la forme factorisée du dénominateur donne directement son signe.

### Q2

> [!INDICATION]
> Étudier séparément le signe du numérateur et celui du dénominateur de $f'(x)$.

#### Solution

Sur $[0\,;1]$, le numérateur $0{,}0288$ est strictement positif. Le dénominateur est le carré d'un nombre non nul, donc il est strictement positif.

Ainsi $f'(x)>0$ pour tout $x\in[0\,;1]$.

**La fonction $f$ est strictement croissante sur $[0\,;1]$.** Elle croît de $f(0)=0$ à $f(1)=1$, car $0{,}93+0{,}03=0{,}96$.

> [!PIEGE]
> Un carré est seulement positif ou nul. Pour conclure à $f'(x)>0$, il faut signaler qu'il ne s'annule pas, ce qu'assure l'inégalité $0{,}93x+0{,}03\ge 0{,}03$.

## Exercice 1 — Partie B

La partie B traduit l'énoncé en arbre pondéré, calcule la probabilité d'un test positif, puis « retourne » le conditionnement pour obtenir la valeur prédictive positive. On reconnaît alors la fonction de la partie A, dont la croissance donne la réponse de la question 5.b.

**Rappels de cours.** Pour deux événements $A$ et $B$ avec $P(A)\ne 0$, la probabilité de $B$ sachant $A$ est :

$$
P_A(B)=\frac{P(A\cap B)}{P(A)}
$$

Probabilités composées : la probabilité d'une intersection est le produit des probabilités lues le long du chemin correspondant de l'arbre.

$$
P(A\cap B)=P(A)\times P_A(B)
$$

Formule des probabilités totales, pour la partition de l'univers formée par $A$ et $\overline{A}$ :

$$
P(B)=P(A\cap B)+P(\overline{A}\cap B)
$$

Dans un arbre pondéré, la somme des probabilités des branches issues d'un même nœud vaut $1$.

### Q1

> [!INDICATION]
> Traduire chaque donnée de l'énoncé : une probabilité « sachant qu'il est dopé » se place sur une branche qui part de $D$.

> [!INDICATION]
> Compléter les branches restantes avec la règle des nœuds.

#### Solution

On suppose d'abord $0<x<1$ pour que les événements $D$ et $\overline{D}$ aient tous deux une probabilité non nulle.

L'énoncé donne $P(D)=x$ et les probabilités conditionnelles $P_D(T)=0{,}96$ et $P_{\overline{D}}(T)=0{,}03$.

Les probabilités des branches issues d'un même nœud ont pour somme $1$. On en déduit $P_D(\overline{T})=0{,}04$ et $P_{\overline{D}}(\overline{T})=0{,}97$.

Arbre complété (« non D » et « non T » désignent les événements contraires $\overline{D}$ et $\overline{T}$) :

```text
Sportif
├── D : x
│   ├── T : 0,96
│   └── non T : 0,04
└── non D : 1 − x
    ├── T : 0,03
    └── non T : 0,97
```

> [!PIEGE]
> Les nombres $0{,}96$ et $0{,}03$ sont des probabilités conditionnelles, et non des probabilités d'intersections : ils se placent sur les branches du second niveau.

### Q2

> [!INDICATION]
> L'événement « le sportif est dopé et son test est positif » correspond à un chemin de l'arbre.

#### Solution

D'après la formule des probabilités composées :

$$
P(D\cap T)=P(D)\times P_D(T)
$$

$$
\boxed{P(D\cap T)=0{,}96x}
$$

### Q3

> [!INDICATION]
> Deux chemins de l'arbre mènent à l'événement $T$ : lesquels ?

> [!INDICATION]
> Appliquer la formule des probabilités totales avec la partition formée par $D$ et son contraire, puis réduire l'expression.

#### Solution

Les événements $D$ et $\overline{D}$ forment une partition de l'univers. D'après la formule des probabilités totales :

$$
\begin{aligned}
P(T) &= P(D\cap T)+P(\overline{D}\cap T) \\
&= 0{,}96x+(1-x)\times 0{,}03 \\
&= 0{,}96x+0{,}03-0{,}03x
\end{aligned}
$$

$$
\boxed{P(T)=0{,}93x+0{,}03}
$$

Les formules des questions 2 et 3 restent valables aux bornes.

- Si $x=0$, aucun sportif n'est dopé, donc $P(D\cap T)=0$ et $P(T)=0{,}03$.
- Si $x=1$, tous sont dopés, donc $D\cap T$ et $T$ ont la même probabilité $0{,}96$.

> [!METHODE]
> Pour calculer la probabilité d'un événement du second niveau de l'arbre, on additionne les probabilités de tous les chemins qui y mènent.

### Q4

> [!INDICATION]
> Commencer par traduire « 50 sportifs dopés parmi les 1000 testés » en une valeur de $x$.

> [!INDICATION]
> La probabilité demandée est conditionnée par l'événement $T$ : utiliser la définition d'une probabilité conditionnelle et les résultats des questions 2 et 3.

#### Solution

Le sportif est choisi au hasard parmi les $1000$ sportifs testés, dont $50$ sont dopés. Donc $x=\dfrac{50}{1000}$, soit $x=0{,}05$.

La probabilité cherchée est $P_T(D)$. D'après les questions 2 et 3, avec $P(T)>0$ :

$$
\begin{aligned}
P_T(D) &= \frac{P(D\cap T)}{P(T)} \\
&= \frac{0{,}96x}{0{,}93x+0{,}03} \\
&= f(x)
\end{aligned}
$$

Pour $x=0{,}05$, on a donc $P_T(D)=f(0{,}05)$, avec :

$$
\begin{aligned}
f(0{,}05) &= \frac{0{,}96\times 0{,}05}{0{,}93\times 0{,}05+0{,}03} \\
&= \frac{0{,}048}{0{,}0765} \\
&= \frac{32}{51}
\end{aligned}
$$

$$
\boxed{P_T(D)\approx 0{,}63}
$$

Interprétation : le test détecte 96 % des sportifs dopés, mais environ 37 % des tests positifs concernent des sportifs non dopés. Les sportifs dopés ne représentant que 5 % des sportifs testés, les faux positifs pèsent lourd.

> [!PIEGE]
> Ne pas confondre $P_D(T)=0{,}96$, probabilité qu'un sportif dopé soit détecté, et $P_T(D)$, probabilité qu'un sportif positif soit dopé : tout l'exercice repose sur cette différence.

> [!METHODE]
> « Retourner » un conditionnement : $P_T(D)$ s'obtient en divisant la probabilité du chemin $D\cap T$ par la probabilité totale de $T$.

### Q5.a

> [!INDICATION]
> Exprimer la valeur prédictive positive en fonction de $x$ : le calcul de la question 4 n'utilise la valeur $0{,}05$ qu'à la dernière étape.

> [!INDICATION]
> Résoudre l'inéquation $f(x)\ge 0{,}9$ en multipliant par le dénominateur, dont on connaît le signe.

#### Solution

La valeur prédictive positive du test est $P_T(D)$. Pour tout $x\in[0\,;1]$, on a $P(T)\ge 0{,}03>0$. Le calcul de la question 4 donne donc $P_T(D)=f(x)$.

Comme $0{,}93x+0{,}03>0$, l'inéquation $f(x)\ge 0{,}9$ équivaut successivement à :

$$
\begin{aligned}
0{,}96x &\ge 0{,}9\,(0{,}93x+0{,}03) \\
0{,}96x &\ge 0{,}837x+0{,}027 \\
0{,}123x &\ge 0{,}027 \\
x &\ge \frac{27}{123}
\end{aligned}
$$

Or $\dfrac{27}{123}=\dfrac{9}{41}$ et $\dfrac{9}{41}\approx 0{,}2195$.

**La valeur prédictive positive est supérieure ou égale à $0{,}9$ si et seulement si $x\ge\dfrac{9}{41}$.** Le seuil arrondi au centième est **$0{,}22$**, soit environ 22 %.

Autre rédaction possible. La fonction $f$ est continue et strictement croissante sur $[0\,;1]$, avec $f(0)=0$ et $f(1)=1$.

L'équation $f(x)=0{,}9$ y admet donc une unique solution, qui est $\dfrac{9}{41}$.

Par croissance de $f$, l'inéquation $f(x)\ge 0{,}9$ équivaut alors à $x\ge\dfrac{9}{41}$.

Pour 1000 sportifs testés, cela représente au moins 220 sportifs dopés.

> [!PIEGE]
> L'arrondi au centième de $\dfrac{9}{41}$ est $0{,}22$, et non $0{,}21$. Pour $x=0{,}21$, on trouve $f(0{,}21)\approx 0{,}895$, encore inférieur à $0{,}9$.

### Q5.b

> [!INDICATION]
> Si l'hypothèse du responsable est vérifiée, comment la proportion de sportifs dopés parmi les plus performants se compare-t-elle à celle de l'ensemble des concurrents ?

> [!INDICATION]
> Relier la valeur prédictive positive à $f(x)$, puis utiliser le sens de variation établi en partie A.

#### Solution

En ne testant que les sportifs les plus performants, supposés plus fréquemment dopés, on augmente la proportion $x$ de sportifs dopés parmi les sportifs testés.

La valeur prédictive positive vaut $f(x)$. D'après la partie A (question 2), la fonction $f$ est strictement croissante sur $[0\,;1]$.

**Sous cette hypothèse, le ciblage augmente la valeur prédictive positive du test. Un sportif contrôlé positif a une probabilité plus grande d'être réellement dopé.**

> [!METHODE]
> Quand une question demande d'« argumenter en utilisant un résultat », il faut citer précisément ce résultat (ici la stricte croissance de $f$, partie A, question 2) et l'appliquer à la grandeur qui varie.

## Exercice 2

L'exercice suit le schéma classique d'une suite définie par $u_{n+1}=f(u_n)$ : étudier la fonction (points fixes, variations), encadrer la suite par récurrence, conclure à la convergence, identifier la limite comme un point fixe, puis approcher cette limite par un algorithme de seuil.

**Rappels de cours.**

- *Raisonnement par récurrence* : si une propriété est vraie au rang $n_0$ et si, pour tout $n\ge n_0$, sa validité au rang $n$ entraîne sa validité au rang $n+1$, elle est vraie pour tout $n\ge n_0$.
- *Théorème de convergence monotone* : toute suite croissante et majorée converge ; toute suite décroissante et minorée converge.
- *Limite et continuité* : si une suite $(u_n)$ converge vers $\ell$ et si $f$ est continue en $\ell$, la suite de terme général $f(u_n)$ converge vers $f(\ell)$.
- *Passage à la limite* : si $u_n\le v_n$ à partir d'un certain rang et si les deux suites convergent, leurs limites vérifient la même inégalité large.
- *Dérivée de l'exponentielle composée* : la dérivée de $x\mapsto\mathrm{e}^{u(x)}$ est $x\mapsto u'(x)\,\mathrm{e}^{u(x)}$.

### Q1.a

> [!INDICATION]
> Passer tous les termes dans un même membre, puis factoriser par $x$.

> [!INDICATION]
> Un produit est nul si et seulement si l'un des facteurs est nul ; le logarithme népérien résout l'équation exponentielle restante.

#### Solution

Pour $x\in[0\,;1]$, l'équation $f(x)=x$ équivaut successivement à :

$$
\begin{aligned}
2x\,\mathrm{e}^{-x}-x &= 0 \\
x\left(2\,\mathrm{e}^{-x}-1\right) &= 0
\end{aligned}
$$

Un produit est nul si et seulement si l'un de ses facteurs est nul : $x=0$ ou $2\,\mathrm{e}^{-x}=1$.

La seconde égalité équivaut à $\mathrm{e}^{-x}=\dfrac{1}{2}$, puis à $-x=\ln\dfrac{1}{2}$, c'est-à-dire à $x=\ln 2$.

Les deux valeurs $0$ et $\ln 2\approx 0{,}693$ appartiennent à $[0\,;1]$.

$$
\boxed{\mathcal{S}=\{0\,;\,\ln 2\}}
$$

> [!PIEGE]
> Diviser les deux membres par $x$ fait perdre la solution $x=0$ ; la factorisation évite cet oubli.

### Q1.b

> [!INDICATION]
> Dériver un produit, en se souvenant que la dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$.

#### Solution

On dérive le produit $2x\times\mathrm{e}^{-x}$, sachant que la dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto -\mathrm{e}^{-x}$. Pour tout $x\in[0\,;1]$ :

$$
\begin{aligned}
f'(x) &= 2\,\mathrm{e}^{-x}+2x\times\left(-\mathrm{e}^{-x}\right) \\
&= 2\,\mathrm{e}^{-x}-2x\,\mathrm{e}^{-x}
\end{aligned}
$$

$$
\boxed{f'(x)=2(1-x)\,\mathrm{e}^{-x}}
$$

### Q1.c

> [!INDICATION]
> Étudier le signe de chacun des trois facteurs de $f'(x)$ sur $[0\,;1]$.

#### Solution

Pour tout $x\in[0\,;1]$, on a $\mathrm{e}^{-x}>0$ et $1-x\ge 0$. Le facteur $1-x$ ne s'annule qu'en $x=1$.

Donc $f'(x)>0$ sur $[0\,;1[$ et $f'(1)=0$. La fonction $f$ est strictement croissante sur $[0\,;1]$.

On a $f(0)=0$ et $f(1)=\dfrac{2}{\mathrm{e}}\approx 0{,}74$.

$$
\begin{array}{c|ccc}
x & 0 & & 1 \\
\hline
\text{signe de } f'(x) & & + & 0 \\
\hline
\text{variations de } f & 0 & \nearrow & \dfrac{2}{\mathrm{e}}
\end{array}
$$

> [!PIEGE]
> L'annulation de la dérivée en $x=1$ seulement n'empêche pas la stricte croissance sur $[0\,;1]$.

### Q2.a

> [!INDICATION]
> Pour l'hérédité, partir de l'encadrement au rang $n$ et lui appliquer la fonction $f$.

> [!INDICATION]
> Deux faits sont nécessaires : le sens de variation de $f$ sur $[0\,;1]$ (question 1.c) et la position de $f(1)$ par rapport à $1$.

#### Solution

Pour tout entier naturel $n$, on note $P(n)$ la propriété : « $0\le u_n<u_{n+1}\le 1$ ».

**Initialisation.** On a $u_0=0{,}1$ et $u_1=0{,}2\,\mathrm{e}^{-0{,}1}$, soit $u_1\approx 0{,}181$. Donc $0\le u_0<u_1\le 1$ : la propriété $P(0)$ est vraie.

**Hérédité.** Soit $n$ un entier naturel tel que $P(n)$ est vraie, c'est-à-dire $0\le u_n<u_{n+1}\le 1$.

Les quatre nombres de cet encadrement appartiennent à $[0\,;1]$, intervalle sur lequel $f$ est strictement croissante (question 1.c). En leur appliquant $f$, on conserve les inégalités : $f(0)\le f(u_n)<f(u_{n+1})\le f(1)$.

Or $f(0)=0$ et $f(1)=\dfrac{2}{\mathrm{e}}<1$ puisque $\mathrm{e}>2$. Par définition de la suite, $f(u_n)=u_{n+1}$ et $f(u_{n+1})=u_{n+2}$.

On obtient $0\le u_{n+1}<u_{n+2}\le 1$ : la propriété $P(n+1)$ est vraie.

**Conclusion.** La propriété est vraie au rang $0$ et héréditaire. Par récurrence, **pour tout entier naturel $n$, $0\le u_n<u_{n+1}\le 1$**.

> [!METHODE]
> Pour une suite définie par $u_{n+1}=f(u_n)$, avec $f$ croissante sur un intervalle qui contient les termes, on démontre la monotonie et l'encadrement en une seule récurrence, en appliquant $f$ à l'hypothèse de récurrence.

> [!PIEGE]
> Une fonction croissante conserve l'ordre, mais seulement entre des nombres de l'intervalle où elle est croissante : c'est le rôle des bornes $0$ et $1$ de l'encadrement. La stricte croissance conserve en outre l'inégalité stricte.

### Q2.b

> [!INDICATION]
> Quelles informations la question 2.a donne-t-elle sur le sens de variation de la suite et sur un majorant ?

#### Solution

D'après la question 2.a, la suite $(u_n)$ est strictement croissante et majorée par $1$.

**D'après le théorème de convergence monotone, la suite $(u_n)$ est convergente.**

> [!PIEGE]
> Une suite croissante majorée par $1$ converge, mais sa limite n'est pas forcément $1$ : le théorème donne seulement l'existence de la limite, qui est inférieure ou égale à tout majorant.

### Q3

> [!INDICATION]
> Passer à la limite dans la relation $u_{n+1}=f(u_n)$, en justifiant la continuité de $f$.

> [!INDICATION]
> La question 1.a fournit deux candidats ; la croissance de la suite permet d'en éliminer un.

#### Solution

On note $\ell$ la limite de la suite $(u_n)$.

- Pour tout $n$, $0\le u_n\le 1$ ; par passage à la limite dans ces inégalités larges, $\ell\in[0\,;1]$.
- La fonction $f$ est dérivable, donc continue, sur $[0\,;1]$, et $\ell$ appartient à cet intervalle.
- Par continuité de $f$ en $\ell$, la suite de terme général $f(u_n)$ converge vers $f(\ell)$.
- Or $f(u_n)=u_{n+1}$, qui converge vers $\ell$. Par unicité de la limite, $f(\ell)=\ell$.

D'après la question 1.a, on a donc $\ell=0$ ou $\ell=\ln 2$.

La suite étant croissante, $u_n\ge u_0$ pour tout $n$, avec $u_0=0{,}1$. Par passage à la limite, $\ell\ge 0{,}1$, donc $\ell\ne 0$.

$$
\boxed{\lim_{n\to+\infty}u_n=\ln 2}
$$

> [!METHODE]
> Si une suite définie par $u_{n+1}=f(u_n)$ converge vers $\ell$ et si $f$ est continue en $\ell$, alors $\ell$ est un point fixe de $f$. S'il y a plusieurs points fixes, on choisit grâce à la monotonie ou à un encadrement de la suite.

> [!PIEGE]
> Écrire directement « $f(\ell)=\ell$ » sans invoquer la continuité de $f$ rend la justification incomplète.

### Q4.a

> [!INDICATION]
> Une suite croissante peut-elle dépasser sa limite ?

> [!INDICATION]
> Fixer $n$, comparer $u_p$ et $u_n$ pour $p\ge n$, puis faire tendre $p$ vers $+\infty$.

#### Solution

Soit $n$ un entier naturel. La suite étant croissante, $u_p\ge u_n$ pour tout entier $p\ge n$.

Le passage à la limite quand $p$ tend vers $+\infty$ dans cette inégalité large donne $\ln 2\ge u_n$.

**Pour tout entier naturel $n$, $\ln(2)-u_n\ge 0$** : chaque terme $u_n$ est une valeur approchée par défaut de $\ln 2$.

Autre méthode, par récurrence : on a $u_0\le\ln 2$, puisque $\ln 2\approx 0{,}693$.

Si $u_n\le\ln 2$, la croissance de $f$ sur $[0\,;1]$ et l'égalité $f(\ln 2)=\ln 2$ donnent $u_{n+1}\le\ln 2$.

> [!METHODE]
> Une suite croissante convergente est majorée par sa limite ; une suite décroissante convergente est minorée par sa limite.

### Q4.b

> [!INDICATION]
> La condition d'une boucle `while` est la condition pour continuer : c'est la négation de la condition d'arrêt souhaitée.

> [!INDICATION]
> D'après la question 4.a, l'erreur commise en remplaçant $\ln 2$ par $u$ est $\ln 2-u$. La mise à jour de `u` applique la relation de récurrence.

#### Solution

D'après la question 4.a, l'erreur commise en approchant $\ln 2$ par $u_n$ est $\ln 2-u_n$, positive ou nulle. La boucle doit se répéter tant que cette erreur est strictement supérieure à $10^{-4}$ ; chaque passage remplace $u$ par le terme suivant de la suite.

Script complété :

```python
from math import exp, log as ln

def seuil():
    n=0
    u=0.1
    while ln(2) - u > 0.0001:
        n=n+1
        u=2*u*exp(-u)
    return (u,n)
```

La ligne d'import, ajoutée pour que le script s'exécute, donne accès à l'exponentielle et au logarithme népérien, nommé `log` en Python.

La boucle se termine, car $\ln 2-u_n$ tend vers $0$. À la sortie, $0\le\ln 2-u\le 10^{-4}$ : `u` est une valeur approchée par défaut de $\ln 2$ à $10^{-4}$ près et `n` est le nombre d'étapes effectuées.

La condition `ln(2) - u >= 0.0001` conviendrait aussi : la valeur renvoyée vérifierait alors une inégalité stricte, et le rang obtenu ici serait le même.

> [!PIEGE]
> En Python, `ln` n'existe pas : le logarithme népérien est la fonction `log` du module `math`. L'import `from math import exp, log as ln` permet de garder l'écriture du sujet.

### Q4.c

> [!INDICATION]
> Programmer la suite à la calculatrice (mode suite) ou exécuter le script, puis comparer $\ln 2-u_n$ à $10^{-4}$ pour les derniers rangs.

#### Solution

À la calculatrice (mode suite) ou en exécutant le script, on obtient les valeurs arrondies suivantes :

$$
\begin{array}{c|c|c}
n & u_n & \ln 2-u_n \\
\hline
0 & 0{,}1 & 0{,}59 \\
1 & 0{,}180967 & 0{,}51 \\
2 & 0{,}302021 & 0{,}39 \\
3 & 0{,}446582 & 0{,}25 \\
4 & 0{,}571456 & 0{,}12 \\
5 & 0{,}645406 & 4{,}8\times 10^{-2} \\
6 & 0{,}676966 & 1{,}6\times 10^{-2} \\
7 & 0{,}688009 & 5{,}1\times 10^{-3} \\
8 & 0{,}691553 & 1{,}6\times 10^{-3} \\
9 & 0{,}692656 & 4{,}9\times 10^{-4} \\
10 & 0{,}692996 & 1{,}5\times 10^{-4} \\
11 & 0{,}693101 & 4{,}6\times 10^{-5}
\end{array}
$$

La suite étant croissante, l'erreur $\ln 2-u_n$ diminue quand $n$ augmente. Elle est strictement supérieure à $10^{-4}$ jusqu'au rang $10$ et devient inférieure à $10^{-4}$ au rang $11$.

**La fonction `seuil()` renvoie $n=11$**, avec $u\approx 0{,}693101$.

On remarque qu'à partir du rang $6$ environ, l'erreur est multipliée à chaque étape par un nombre proche de $0{,}3$ : la convergence est rapide.

> [!METHODE]
> Pour un algorithme de seuil, on cherche le premier rang qui vérifie la condition d'arrêt : il suffit de montrer les deux rangs consécutifs qui l'encadrent (ici $10$ et $11$) et de savoir que l'erreur décroît.

> [!PIEGE]
> La variable `n` renvoyée est l'indice du dernier terme calculé, et non le nombre de termes calculés en comptant $u_0$.

## Exercice 3

L'exercice suit la méthode de résolution d'une équation différentielle linéaire du premier ordre avec second membre : résoudre l'équation homogène, vérifier une solution particulière, en déduire toutes les solutions, puis fixer la constante par une condition initiale. La dernière question demande une intégrale dont la fonction intégrée est la solution trouvée en question 6.

**Rappels de cours.**

- Les solutions sur $\mathbb{R}$ de l'équation $y'=ay$, où $a$ est un réel, sont les fonctions $x\mapsto C\,\mathrm{e}^{ax}$, où $C$ décrit $\mathbb{R}$.
- Si $h$ est une solution particulière d'une équation $y'=ay+\varphi$, les solutions de cette équation sont les sommes de $h$ et des solutions de $y'=ay$.
- Si $F$ est une primitive d'une fonction continue $f$ sur $[a\,;b]$, l'intégrale de $f$ sur cet intervalle vaut $F(b)-F(a)$.
- Primitives usuelles : la fonction $\sin$ a pour primitive $-\cos$, la fonction $\cos$ a pour primitive $\sin$, et l'exponentielle est sa propre primitive.

### Q1

> [!INDICATION]
> Que vaut la dérivée d'une fonction constante ? Remplacer dans l'équation.

#### Solution

Soit $c$ un réel et $y$ la fonction constante égale à $c$ sur $\mathbb{R}$. Sa dérivée est la fonction nulle.

La fonction $y$ est donc solution de $(E_0)$ si et seulement si $0=c$.

**L'unique fonction constante solution de $(E_0)$ est la fonction nulle.**

> [!PIEGE]
> L'énoncé contient deux affirmations : la fonction nulle est solution, et c'est la seule fonction constante qui le soit. L'équivalence « $y$ solution si et seulement si $c=0$ » établit les deux à la fois.

### Q2

> [!INDICATION]
> C'est un résultat du cours sur les équations de la forme $y'=ay$.

> [!INDICATION]
> Pour le redémontrer, étudier la fonction $x\mapsto y(x)\,\mathrm{e}^{-x}$.

#### Solution

D'après le cours, les solutions de l'équation différentielle $y'=ay$, où $a$ est un réel, sont les fonctions $x\mapsto C\,\mathrm{e}^{ax}$, où $C$ est un réel. Ici $a=1$.

Justification directe. Pour tout réel $C$, la fonction $x\mapsto C\,\mathrm{e}^{x}$ est égale à sa dérivée : c'est une solution.

Réciproquement, soit $y$ une solution de $(E_0)$ et $z$ la fonction définie sur $\mathbb{R}$ par $z(x)=y(x)\,\mathrm{e}^{-x}$. Pour tout réel $x$ :

$$
\begin{aligned}
z'(x) &= y'(x)\,\mathrm{e}^{-x}-y(x)\,\mathrm{e}^{-x} \\
&= \bigl(y'(x)-y(x)\bigr)\,\mathrm{e}^{-x} \\
&= 0
\end{aligned}
$$

La fonction $z$ est donc constante sur l'intervalle $\mathbb{R}$, égale à un réel $C$. Ainsi $y(x)=C\,\mathrm{e}^{x}$ pour tout réel $x$.

**Les solutions de $(E_0)$ sont les fonctions $x\mapsto C\,\mathrm{e}^{x}$, où $C$ décrit $\mathbb{R}$.**

> [!METHODE]
> Multiplier par $\mathrm{e}^{-x}$ pour faire apparaître une dérivée nulle est l'idée de la démonstration du cours ; elle se transpose à $y'=ay$ avec $\mathrm{e}^{-ax}$.

### Q3

> [!INDICATION]
> Calculer séparément $h'(x)$ et $h(x)-\cos x-3\sin x$, puis comparer.

#### Solution

Pour tout réel $x$, $h'(x)=-2\sin x+\cos x$. D'autre part :

$$
\begin{aligned}
h(x)-\cos x-3\sin x &= 2\cos x+\sin x-\cos x-3\sin x \\
&= \cos x-2\sin x
\end{aligned}
$$

On a donc $h'(x)=h(x)-\cos x-3\sin x$ pour tout réel $x$. **La fonction $h$ est solution de $(E)$.**

> [!METHODE]
> Pour vérifier qu'une fonction est solution d'une équation différentielle, on calcule chaque membre séparément puis on compare : on évite de partir de l'égalité à démontrer.

### Q4

> [!INDICATION]
> Écrire la condition « $f$ est solution de $(E)$ » pour tout réel $x$, et la rapprocher de l'égalité vérifiée par $h$.

> [!INDICATION]
> Retrancher membre à membre ces deux égalités, en vérifiant que chaque étape est une équivalence.

#### Solution

D'après la question 3, pour tout réel $x$ :

$$
h'(x)=h(x)-\cos x-3\sin x
$$

La fonction $f$ est solution de $(E)$ si et seulement si, pour tout réel $x$ :

$$
f'(x)=f(x)-\cos x-3\sin x
$$

On retranche membre à membre l'égalité vérifiée par $h$, ce qui est réversible puisqu'on peut l'ajouter à nouveau. Cette condition équivaut donc à :

$$
f'(x)-h'(x)=f(x)-h(x)
$$

c'est-à-dire, puisque $(f-h)'=f'-h'$ :

$$
(f-h)'(x)=(f-h)(x)
$$

Cette égalité, vraie pour tout réel $x$, signifie que la fonction $f-h$, dérivable sur $\mathbb{R}$, est solution de $(E_0)$.

**Conclusion : $f$ est solution de $(E)$ si et seulement si $f-h$ est solution de $(E_0)$.**

> [!PIEGE]
> Une équivalence se démontre dans les deux sens. Si l'on raisonne par implications, il faut aussi prouver que « $f-h$ solution de $(E_0)$ » entraîne « $f$ solution de $(E)$ ».

### Q5

> [!INDICATION]
> Combiner la question 4 avec la description des solutions de $(E_0)$ obtenue en question 2.

#### Solution

D'après la question 4, une fonction dérivable $f$ est solution de $(E)$ si et seulement si $f-h$ est solution de $(E_0)$.

D'après la question 2, cela équivaut à l'existence d'un réel $C$ tel que $f(x)-h(x)=C\,\mathrm{e}^{x}$ pour tout réel $x$.

Les solutions de $(E)$ sont les fonctions définies sur $\mathbb{R}$ par :

$$
\boxed{f(x)=C\,\mathrm{e}^{x}+2\cos x+\sin x}
$$

où $C$ est une constante réelle quelconque.

> [!METHODE]
> Les solutions d'une équation linéaire avec second membre s'obtiennent en ajoutant à une solution particulière toutes les solutions de l'équation homogène associée.

### Q6

> [!INDICATION]
> Écrire $g$ sous la forme obtenue en question 5, puis traduire la condition $g(0)=0$ sur la constante.

#### Solution

D'après la question 5, il existe un réel $C$ tel que, pour tout réel $x$, $g(x)=C\,\mathrm{e}^{x}+2\cos x+\sin x$.

Comme $\mathrm{e}^{0}=1$, $\cos 0=1$ et $\sin 0=0$, on a $g(0)=C+2$.

La condition $g(0)=0$ équivaut à $C=-2$. Cette valeur de $C$ est unique, d'où l'existence et l'unicité de $g$ :

$$
\boxed{g(x)=-2\,\mathrm{e}^{x}+2\cos x+\sin x}
$$

> [!PIEGE]
> Attention aux valeurs en $0$ : le cosinus vaut $1$ et le sinus vaut $0$, ce qui donne bien $g(0)=C+2$ et non $g(0)=C$.

### Q7

> [!INDICATION]
> Chercher une primitive terme à terme, en faisant attention au signe de la primitive du sinus.

> [!INDICATION]
> On peut remarquer que la fonction intégrée est la fonction $g$ de la question 6.

#### Solution

On note $I$ l'intégrale demandée. La fonction intégrée est continue sur $\left[0\,;\dfrac{\pi}{2}\right]$ ; c'est d'ailleurs la fonction $g$ de la question 6.

Elle admet pour primitive sur $\mathbb{R}$ la fonction $G$ définie par :

$$
G(x)=-2\,\mathrm{e}^{x}-\cos x+2\sin x
$$

En effet, $G'(x)=-2\,\mathrm{e}^{x}+\sin x+2\cos x$. Donc :

$$
\begin{aligned}
I &= G\left(\frac{\pi}{2}\right)-G(0) \\
&= \left(-2\,\mathrm{e}^{\frac{\pi}{2}}-\cos\frac{\pi}{2}+2\sin\frac{\pi}{2}\right)-\left(-2\,\mathrm{e}^{0}-\cos 0+2\sin 0\right) \\
&= \left(-2\,\mathrm{e}^{\frac{\pi}{2}}+2\right)-(-3)
\end{aligned}
$$

$$
\boxed{I=5-2\,\mathrm{e}^{\frac{\pi}{2}}}
$$

soit $I\approx -4{,}62$.

Autre méthode, avec l'équation $(E)$. Puisque $g$ en est solution, $g(x)=g'(x)+\cos x+3\sin x$ pour tout réel $x$.

Une primitive de $g$ est donc la fonction $x\mapsto g(x)+\sin x-3\cos x$. Avec $g(0)=0$ et $g\left(\dfrac{\pi}{2}\right)=1-2\,\mathrm{e}^{\frac{\pi}{2}}$ :

$$
\begin{aligned}
I &= \left(g\left(\frac{\pi}{2}\right)+1-0\right)-\left(g(0)+0-3\right) \\
&= \left(2-2\,\mathrm{e}^{\frac{\pi}{2}}\right)+3 \\
&= 5-2\,\mathrm{e}^{\frac{\pi}{2}}
\end{aligned}
$$

> [!PIEGE]
> Une primitive de $\sin$ est $-\cos$, et non $\cos$ : une erreur de signe change ici le résultat.

> [!METHODE]
> Contrôler le résultat avec la fonction de calcul d'intégrale de la calculatrice : on doit retrouver environ $-4{,}62$.

## Exercice 4

L'exercice enchaîne les outils de la géométrie analytique de l'espace autour du tétraèdre $ABCD$ : plan $(ABC)$ et vecteur normal, hauteurs, intersection de deux droites, projeté orthogonal et distance. Les questions 3.a, 4.a et 4.b reposent sur la même idée : la droite $\mathcal{D}_1$ passe par $D$ et est orthogonale au plan $(ABC)$.

**Rappels de cours.**

- Trois points $A$, $B$, $C$ sont alignés si et seulement si les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont colinéaires.
- Un vecteur non nul orthogonal à deux vecteurs non colinéaires d'un plan est normal à ce plan.
- Un plan de vecteur normal $\vec{n}\,(a\,;b\,;c)$ admet une équation cartésienne de la forme $ax+by+cz+d=0$.
- Le projeté orthogonal d'un point sur un plan est l'intersection du plan et de la droite passant par ce point, dirigée par un vecteur normal au plan. La distance du point au plan est la distance entre le point et ce projeté.
- La hauteur d'un tétraèdre issue d'un sommet est la droite passant par ce sommet et orthogonale au plan de la face opposée.

### Q1

> [!INDICATION]
> Calculer les coordonnées de $\overrightarrow{AB}$ et de $\overrightarrow{AC}$, puis tester leur proportionnalité.

#### Solution

$$
\overrightarrow{AB}\begin{pmatrix}1\\3\\-2\end{pmatrix}
\qquad
\overrightarrow{AC}\begin{pmatrix}3\\-1\\0\end{pmatrix}
$$

S'il existait un réel $k$ tel que $\overrightarrow{AC}=k\,\overrightarrow{AB}$, les abscisses imposeraient $k=3$. Les ordonnées imposeraient $-1=3k$, soit $k=-\dfrac{1}{3}$ : contradiction.

**Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires, donc les points $A$, $B$ et $C$ ne sont pas alignés.**

> [!METHODE]
> Pour prouver que deux vecteurs ne sont pas colinéaires, il suffit de trouver deux coordonnées qui imposent deux coefficients de proportionnalité différents.

### Q2.a

> [!INDICATION]
> Un vecteur est orthogonal à un plan s'il est orthogonal à deux vecteurs non colinéaires de ce plan : lesquels a-t-on déjà calculés ?

#### Solution

$$
\begin{aligned}
\vec{n}\cdot\overrightarrow{AB} &= 1\times 1+3\times 3+5\times(-2) \\
&= 0
\end{aligned}
$$

$$
\begin{aligned}
\vec{n}\cdot\overrightarrow{AC} &= 1\times 3+3\times(-1)+5\times 0 \\
&= 0
\end{aligned}
$$

Le vecteur $\vec{n}$ est orthogonal aux vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$. Ces deux vecteurs ne sont pas colinéaires (question 1) et dirigent le plan $(ABC)$.

**Le vecteur $\vec{n}$ est donc orthogonal au plan $(ABC)$** : c'est un vecteur normal à ce plan.

> [!PIEGE]
> Un seul produit scalaire nul ne suffit pas. Il faut aussi rappeler que les deux vecteurs du plan ne sont pas colinéaires, ce qu'établit la question 1.

### Q2.b

> [!INDICATION]
> Le vecteur normal fournit les coefficients de $x$, $y$ et $z$ ; un point du plan fournit la constante.

#### Solution

Le vecteur $\vec{n}\,(1\,;3\,;5)$ étant normal au plan $(ABC)$, ce plan admet une équation cartésienne de la forme $x+3y+5z+d=0$, où $d$ est un réel. Le point $A(-2\,;0\,;2)$ appartient au plan, donc :

$$
-2+3\times 0+5\times 2+d=0
$$

soit $8+d=0$, c'est-à-dire $d=-8$.

$$
\boxed{(ABC)\ :\ x+3y+5z-8=0}
$$

On vérifie que $B$ et $C$ satisfont cette équation : $-1+9+0-8=0$ et $1-3+10-8=0$.

> [!METHODE]
> Autre justification : l'équation donnée est celle d'un plan, puisque le vecteur $(1\,;3\,;5)$ n'est pas nul. Ce plan contient les trois points non alignés $A$, $B$ et $C$, qui vérifient l'équation : c'est donc le plan $(ABC)$.

### Q2.c

> [!INDICATION]
> Tester si les coordonnées de $D$ vérifient l'équation du plan $(ABC)$.

#### Solution

On remplace les coordonnées de $D(0\,;0\,;3)$ dans l'équation de $(ABC)$ :

$$
0+3\times 0+5\times 3-8=7
$$

Comme $7\ne 0$, le point $D$ n'appartient pas au plan $(ABC)$.

**Les quatre points $A$, $B$, $C$ et $D$ ne sont donc pas coplanaires.**

### Q3.a

> [!INDICATION]
> Revenir à la définition d'une hauteur d'un tétraèdre : par quel point passe-t-elle, et à quel plan est-elle orthogonale ?

> [!INDICATION]
> Lire un point et un vecteur directeur de $\mathcal{D}_1$ sur sa représentation paramétrique, puis comparer ce vecteur à $\vec{n}$.

#### Solution

La hauteur du tétraèdre $ABCD$ issue de $D$ est la droite passant par $D$ et orthogonale au plan $(ABC)$ de la face opposée.

- Pour $t=0$, on obtient le point $(0\,;0\,;3)$ : la droite $\mathcal{D}_1$ passe par $D$.
- Un vecteur directeur de $\mathcal{D}_1$ est $\vec{u}_1\,(1\,;3\,;5)$, c'est-à-dire $\vec{n}$. Il est normal au plan $(ABC)$ d'après la question 2.a, donc $\mathcal{D}_1$ est orthogonale à ce plan.

**La droite $\mathcal{D}_1$ passe par $D$ et est orthogonale au plan $(ABC)$ : c'est la hauteur du tétraèdre $ABCD$ issue de $D$.**

### Q3.b

> [!INDICATION]
> Commencer par comparer les vecteurs directeurs des deux droites.

> [!INDICATION]
> Pour chercher un point commun, utiliser deux paramètres différents, $t$ pour $\mathcal{D}_1$ et $s$ pour $\mathcal{D}_2$, et égaler les trois coordonnées.

> [!INDICATION]
> Résoudre le système avec deux des équations, puis vérifier la troisième.

#### Solution

Les vecteurs directeurs $\vec{u}_1\,(1\,;3\,;5)$ et $\vec{u}_2\,(3\,;-5\,;-6)$ ne sont pas colinéaires. En effet, la première coordonnée de $\vec{u}_2$ est le triple de celle de $\vec{u}_1$, mais pas la deuxième. Les droites ne sont donc pas parallèles.

On cherche un point commun, c'est-à-dire des réels $t$ et $s$ tels que :

$$
\begin{cases}
t=1+3s\\
3t=-1-5s\\
3+5t=2-6s
\end{cases}
$$

En reportant la première équation dans la deuxième :

$$
\begin{aligned}
3(1+3s) &= -1-5s \\
14s &= -4 \\
s &= -\frac{2}{7}
\end{aligned}
$$

La première équation donne alors $t=1-\dfrac{6}{7}$, soit $t=\dfrac{1}{7}$. On vérifie la troisième équation avec ces valeurs :

$$
3+5\times\frac{1}{7}=\frac{26}{7}
$$

$$
2-6\times\left(-\frac{2}{7}\right)=\frac{26}{7}
$$

Les deux membres sont égaux : le système admet l'unique solution $t=\dfrac{1}{7}$ et $s=-\dfrac{2}{7}$.

**Les droites $\mathcal{D}_1$ et $\mathcal{D}_2$ sont donc sécantes.** Leur point d'intersection $K$ s'obtient avec $t=\dfrac{1}{7}$ dans la représentation de $\mathcal{D}_1$ :

$$
\boxed{K\left(\frac{1}{7}\,;\,\frac{3}{7}\,;\,\frac{26}{7}\right)}
$$

On retrouve le même point avec $s=-\dfrac{2}{7}$ dans la représentation de $\mathcal{D}_2$.

Contrôle du résultat admis. On a $\overrightarrow{AD}\,(2\,;0\,;1)$, puis $\vec{u}_2\cdot\overrightarrow{AB}=3-15+12=0$ et $\vec{u}_2\cdot\overrightarrow{AD}=6+0-6=0$.

Le vecteur $\vec{u}_2$ est donc normal au plan $(ABD)$, et $\mathcal{D}_2$ passe par $C$ (pour $s=0$) : c'est bien la hauteur issue de $C$.

Pour aller plus loin : dans un tétraèdre quelconque, deux hauteurs ne se coupent pas en général. Les hauteurs issues de $C$ et de $D$ se coupent exactement lorsque les arêtes $[AB]$ et $[CD]$ sont orthogonales.

En effet, les directions de ces hauteurs sont toutes deux orthogonales à $\overrightarrow{AB}$. Elles ne sont pas parallèles, car les plans $(ABD)$ et $(ABC)$ sont sécants.

Chaque hauteur est donc contenue dans le plan passant par son sommet et de vecteur normal $\overrightarrow{AB}$. Ces deux plans sont strictement parallèles si $\overrightarrow{AB}\cdot\overrightarrow{CD}\ne 0$. Si ce produit scalaire est nul, les plans sont confondus et les deux hauteurs, coplanaires et non parallèles, se coupent.

C'est le cas ici, puisque $\overrightarrow{CD}\,(-1\,;1\,;1)$ vérifie $\overrightarrow{AB}\cdot\overrightarrow{CD}=-1+3-2=0$.

> [!PIEGE]
> Utiliser le même paramètre pour les deux droites revient à chercher un point atteint « au même instant » sur les deux droites : on conclurait à tort qu'elles ne se coupent pas.

> [!METHODE]
> Deux droites de l'espace sont sécantes, parallèles ou non coplanaires. Un système sans solution ne prouve pas le parallélisme : il faut aussi comparer les vecteurs directeurs.

### Q4.a

> [!INDICATION]
> Le projeté orthogonal de $D$ sur $(ABC)$ se trouve sur la droite passant par $D$ et orthogonale au plan : cette droite a déjà été rencontrée.

> [!INDICATION]
> Reporter la représentation paramétrique de cette droite dans l'équation du plan pour trouver le paramètre.

#### Solution

Le projeté orthogonal $H$ de $D$ sur le plan $(ABC)$ est le point d'intersection de ce plan avec la droite passant par $D$ et orthogonale au plan, c'est-à-dire $\mathcal{D}_1$ (question 3.a).

Le point de $\mathcal{D}_1$ de paramètre $t$ a pour coordonnées $(t\,;3t\,;3+5t)$. Il appartient à $(ABC)$ si et seulement si :

$$
t+3\times 3t+5(3+5t)-8=0
$$

c'est-à-dire $35t+7=0$, soit $t=-\dfrac{1}{5}$. On reporte cette valeur dans la représentation de $\mathcal{D}_1$ :

$$
\boxed{H\left(-\frac{1}{5}\,;\,-\frac{3}{5}\,;\,2\right)}
$$

On vérifie que $-\dfrac{1}{5}-\dfrac{9}{5}+10-8=0$.

> [!METHODE]
> Projeté orthogonal d'un point $M$ sur un plan : intersection du plan avec la droite passant par $M$ et dirigée par un vecteur normal au plan. On reporte la représentation paramétrique dans l'équation cartésienne.

### Q4.b

> [!INDICATION]
> La distance d'un point à un plan se mesure jusqu'au projeté orthogonal de ce point sur le plan.

#### Solution

La distance du point $D$ au plan $(ABC)$ est la distance $DH$, où $H$ est le projeté orthogonal de $D$ sur ce plan.

Les coordonnées du vecteur $\overrightarrow{DH}$ sont $\left(-\dfrac{1}{5}\,;-\dfrac{3}{5}\,;-1\right)$, donc :

$$
\begin{aligned}
DH &= \sqrt{\left(-\frac{1}{5}\right)^2+\left(-\frac{3}{5}\right)^2+(-1)^2} \\
&= \sqrt{\frac{1+9+25}{25}} \\
&= \frac{\sqrt{35}}{5}
\end{aligned}
$$

$$
\boxed{DH=\frac{\sqrt{35}}{5}}
$$

**La distance du point $D$ au plan $(ABC)$ vaut environ $1{,}18$ unité de longueur.**

Autre calcul : $\overrightarrow{DH}=-\dfrac{1}{5}\,\vec{n}$, donc $DH$ est le cinquième de la norme de $\vec{n}$, qui vaut $\sqrt{35}$.

> [!METHODE]
> Dans la représentation paramétrique de la question 4.a, le paramètre $t$ du point $H$ vérifie $\overrightarrow{DH}=t\,\vec{n}$. On en déduit directement $DH=\lvert t\rvert\times\lVert\vec{n}\rVert$.

## Bilan

**Méthodes à retenir.**

- Dériver un quotient et lire les variations sur le signe de la dérivée (exercice 1, partie A).
- Traduire un énoncé de probabilités en arbre pondéré, puis enchaîner probabilités composées, probabilités totales et probabilité conditionnelle « inversée » (exercice 1, partie B).
- Suite récurrente $u_{n+1}=f(u_n)$ : récurrence en appliquant $f$ croissante à l'encadrement, convergence monotone, limite par continuité et point fixe, algorithme de seuil (exercice 2).
- Équation différentielle linéaire avec second membre : solution particulière plus solutions de l'équation homogène, puis condition initiale (exercice 3).
- Géométrie de l'espace : vecteur normal par deux produits scalaires, équation cartésienne, intersections droite-plan et droite-droite, projeté orthogonal et distance (exercice 4).

**Prérequis à revoir.** Formules de dérivation ; probabilités conditionnelles ; théorème de convergence monotone et passage à la limite dans les inégalités ; fonctions exponentielle et logarithme népérien ; boucle `while` en Python ; primitives usuelles ; produit scalaire et représentations paramétriques dans l'espace.

**Questions classiques transposables.**

- La valeur prédictive positive d'un test, qui augmente avec la proportion de personnes atteintes, revient dans de nombreux sujets de dépistage.
- L'étude de $u_{n+1}=f(u_n)$ avec $f$ croissante sur un intervalle stable (récurrence, convergence monotone, point fixe) est un grand classique.
- La structure « solution particulière plus solutions homogènes » sert pour toute équation $y'=ay+\varphi$.
- Hauteur d'un tétraèdre, projeté orthogonal et distance d'un point à un plan reviennent très souvent, parfois suivis d'un calcul de volume.

**Résultats à vérifier.**

- **Ex. 1, A.2** — $f$ strictement croissante sur $[0\,;1]$
- **Ex. 1, B.4** — $P_T(D)=f(0{,}05)$, soit environ $0{,}63$
- **Ex. 1, B.5.a** — $x\ge\dfrac{9}{41}$ (seuil arrondi à $0{,}22$)
- **Ex. 2, 1.a** — solutions $0$ et $\ln 2$
- **Ex. 2, 3** — limite $\ln 2$
- **Ex. 2, 4.c** — $n=11$
- **Ex. 3, 6** — $g(x)=-2\,\mathrm{e}^{x}+2\cos x+\sin x$
- **Ex. 3, 7** — $5-2\,\mathrm{e}^{\frac{\pi}{2}}$, environ $-4{,}62$
- **Ex. 4, 3.b** — $K\left(\frac{1}{7}\,;\frac{3}{7}\,;\frac{26}{7}\right)$
- **Ex. 4, 4** — $H\left(-\frac{1}{5}\,;-\frac{3}{5}\,;2\right)$ ; distance $\dfrac{\sqrt{35}}{5}$, environ $1{,}18$
