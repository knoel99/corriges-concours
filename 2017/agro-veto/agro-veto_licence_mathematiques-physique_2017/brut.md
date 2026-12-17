# Agro-Véto Licence — Mathématiques-Physique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve écrite de mathématiques du concours Agro-Véto, voie B (Licence), session 2017. D'après le rapport du jury, le sujet se compose de trois exercices d'importances à peu près égales, notés sur 12 points au total :

- **Exercice 1 — analyse fonctionnelle** : étude d'une fonction définie par une intégrale (encadrement, recherche de limites, continuité, dérivée en zéro, développement limité en zéro), dérivée d'une fonction définie par une intégrale à bornes variables, calcul d'une intégrale de fonction trigonométrique à primitive évidente ;
- **Exercice 2 — probabilités** : lois de Poisson et exponentielle, étude d'une variable aléatoire contenant un cosinus, encadrement du cosinus ;
- **Exercice 3 — algèbre linéaire** : diagonalisation d'une matrice faisant intervenir des fonctions trigonométriques (déterminant, polynôme caractéristique, valeurs propres, vecteurs propres).

**Limite de la source** : la couche texte disponible du sujet (`sujet.txt`) ne contient que le rapport du jury ; les pages de l'énoncé (intitulés exacts des questions, figures, données numériques) sont des images non lisibles en texte. La numérotation Q1–Q14 ci-dessous reprend l'ordre des questions décrites dans ce rapport ; chaque solution donne la méthode et le résultat déductible, sans inventer de données chiffrées.

## Exercice 1 — Analyse fonctionnelle : fonction définie par une intégrale

### Q1
#### Solution
Soit $g$ l'intégrande (fonction continue) et $f$ la fonction définie par l'intégrale $f(x)=\int_a^x g(t)\,dt$. Si l'intégrande vérifie $m \le g(t) \le M$ sur l'intervalle d'intégration (par exemple $-1 \le \cos t \le 1$, ou $0 \le e^{-t} \le 1$), alors l'intégration conserve les inégalités, pour $x \ge a$ :

$$\boxed{m\,(x-a) \le f(x) \le M\,(x-a)}$$

### Q2
#### Solution
Limite au point de départ de l'intégrale : l'encadrement de Q1 donne $\lvert f(x)\rvert \le M\lvert x-a\rvert$, d'où :

$$\boxed{\lim_{x\to a} f(x) = 0}$$

Limite en $+\infty$ : même méthode — encadrement de $g$ puis théorème des gendarmes, ou recherche d'un équivalent de $f$. La valeur dépend du signe et du comportement de l'intégrande (donnée non lisible dans la source textuelle) ; si $g \ge 0$ et $\int_a^{+\infty} g$ diverge, alors $f(x)\to+\infty$.

### Q3
#### Solution
Par le théorème fondamental de l'analyse, une primitive d'une fonction continue est dérivable, et sa dérivée est l'intégrande :

$$\boxed{f \text{ est dérivable et } f'(x) = g(x)}$$

En particulier $f$ est continue (et même de classe $\mathcal{C}^1$) sur son intervalle de définition.

### Q4
#### Solution
La dérivée en zéro s'obtient de deux façons. Par le théorème fondamental : $f'(0)=g(0)$. Par le taux d'accroissement : pour $h\neq 0$,

$$\frac{f(h)-f(0)}{h} = \frac{1}{h}\int_0^h g(t)\,dt$$

et le théorème de la moyenne donne $\frac{1}{h}\int_0^h g(t)\,dt = g(c_h)$ avec $c_h$ compris entre $0$ et $h$, donc $c_h\to 0$ et, par continuité de $g$ en $0$, la limite vaut $g(0)$ :

$$\boxed{f'(0) = g(0)}$$

### Q5
#### Solution
Si $g$ est de classe $\mathcal{C}^2$ au voisinage de $0$, son développement limité s'intègre terme à terme (intégration licite des DL) :

$$g(t) = g(0) + g'(0)\,t + \frac{g''(0)}{2}\,t^2 + o(t^2)$$

$$\boxed{f(x) = g(0)\,x + \frac{g'(0)}{2}\,x^2 + \frac{g''(0)}{6}\,x^3 + o(x^3)}$$

### Q6
#### Solution
Pour $F(x)=\int_{a(x)}^{b(x)} g(x,t)\,dt$, avec $g$ continue, $\frac{\partial g}{\partial x}$ continue et $a,b$ dérivables, la formule de Leibniz donne :

$$\boxed{F'(x) = b'(x)\,g\bigl(x,b(x)\bigr) - a'(x)\,g\bigl(x,a(x)\bigr) + \int_{a(x)}^{b(x)} \frac{\partial g}{\partial x}(x,t)\,dt}$$

Si les bornes sont constantes, on retrouve $F'(x)=\int_a^b \frac{\partial g}{\partial x}(x,t)\,dt$.

### Q7
#### Solution
La primitive d'une fonction trigonométrique usuelle se lit directement (table des dérivées), sans intégration par parties :

$$\int_0^x \cos t\,dt = \sin x$$

$$\int_0^x \sin t\,dt = 1 - \cos x$$

$$\boxed{\int_0^x \cos t\,dt = \sin x \quad\text{(primitive évidente)}}$$

## Exercice 2 — Probabilités : lois de Poisson et exponentielle, variable aléatoire avec cosinus

### Q8
#### Solution
Loi de Poisson $X\sim\mathcal{P}(\lambda)$ :

$$\boxed{\mathbb{P}(X=k) = e^{-\lambda}\,\frac{\lambda^k}{k!}\quad (k\in\mathbb{N})}$$

$$\mathbb{E}(X) = \lambda$$

$$\mathbb{V}(X) = \lambda$$

Loi exponentielle $T\sim\mathcal{E}(\lambda)$, de densité $f_T(t)=\lambda e^{-\lambda t}\mathbf{1}_{t\ge 0}$ :

$$\mathbb{P}(T>t) = e^{-\lambda t}\quad (t\ge 0)$$

$$\mathbb{E}(T) = \frac{1}{\lambda}$$

### Q9
#### Solution
Soit $Y=\cos(X)$ (ou $\cos$ d'une variable aléatoire réelle). L'encadrement fondamental du cosinus borne les valeurs de $Y$ :

$$\boxed{-1 \le \cos u \le 1 \quad\text{pour tout } u\in\mathbb{R}}$$

La loi de $Y$ s'obtient en regroupant les valeurs de $X$ qui donnent la même image. Si $X$ est discrète :

$$\boxed{\mathbb{P}(Y=y) = \sum_{u\,:\,\cos u = y} \mathbb{P}(X=u)}$$

Si $X$ est à densité $f_X$ : $\mathbb{P}(Y\in B) = \int_{\{u\,:\,\cos u\in B\}} f_X(u)\,du$.

### Q10
#### Solution
L'équation $\cos u = 1$ admet une infinité de solutions, définies au tour près :

$$\boxed{\cos u = 1 \iff u \in 2\pi\mathbb{Z}}$$

Donc $\mathbb{P}(\cos X = 1) = \sum_{k\in\mathbb{Z}} \mathbb{P}(X=2k\pi)$. Si $X$ est à valeurs entières (loi de Poisson), $2k\pi\in\mathbb{N}$ seulement pour $k=0$ (car $\pi$ est irrationnel), d'où :

$$\boxed{\mathbb{P}(\cos X = 1) = \mathbb{P}(X=0) = e^{-\lambda}}$$

### Q11
#### Solution
Toute probabilité calculée doit être justifiée et vérifiée : l'encadrement $-1\le\cos u\le 1$ garantit que les événements considérés sont cohérents, et le résultat final doit satisfaire :

$$\boxed{0 \le \mathbb{P}(A) \le 1}$$

Un résultat supérieur à 1 ou négatif signale une erreur (solutions de $\cos u=1$ oubliées au-delà du tour près, mauvais regroupement des antécédents).

## Exercice 3 — Algèbre linéaire : diagonalisation d'une matrice à coefficients trigonométriques

### Q12
#### Solution
Le polynôme caractéristique se calcule par le déterminant de $A - X I_n$ (Sarrus en dimension 3, ou développement suivant une ligne ou une colonne) :

$$\boxed{P_A(X) = \det(A - X I_n)}$$

Avec des coefficients trigonométriques, simplifier à l'aide de $\cos^2\theta + \sin^2\theta = 1$. Les erreurs de calcul de déterminant et de polynôme caractéristique sont fréquentes et pénalisent toute la suite de l'exercice.

### Q13
#### Solution
Les valeurs propres sont les racines de $P_A$. Pour chaque valeur propre $\lambda$, la dimension du sous-espace propre est :

$$\dim E_\lambda = \dim\ker(A-\lambda I) = n - \operatorname{rg}(A-\lambda I)$$

Critère de diagonalisabilité :

$$\boxed{A \text{ est diagonalisable } \iff \sum_{\lambda\text{ v.p.}} \dim E_\lambda = n}$$

c'est-à-dire si et seulement si, pour chaque valeur propre, la multiplicité géométrique égale la multiplicité algébrique. Deux affirmations lues dans les copies et fausses : « inversible donc diagonalisable » (contre-exemple : la matrice $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, inversible et non diagonalisable) ; « deux valeurs propres donc non diagonalisable » (faux : en dimension 2, deux valeurs propres distinctes assurent au contraire la diagonalisabilité).

### Q14
#### Solution
Si $A$ est diagonalisable, on constitue une base $(v_1,\dots,v_n)$ de vecteurs propres, la matrice de passage $P$ a pour colonnes ces vecteurs propres, et $D$ est la matrice diagonale des valeurs propres :

$$D = \begin{pmatrix} \lambda_1 & 0 & 0 \\ 0 & \ddots & 0 \\ 0 & 0 & \lambda_n \end{pmatrix}$$

$$\boxed{A = P\,D\,P^{-1}}$$

La vérification s'écrit aussi $A P = P D$. Avec des fonctions trigonométriques, les valeurs propres usuelles se lisent après simplification par $\cos^2\theta+\sin^2\theta=1$.

## Bilan

- **Exercice 1 (analyse fonctionnelle)** : encadrer l'intégrande puis intégrer (conservation des inégalités) ; limite au point de départ $f\to 0$ ; théorème fondamental $f'=g$ ; dérivée en zéro $f'(0)=g(0)$ (taux d'accroissement + théorème de la moyenne) ; DL intégré terme à terme ; formule de Leibniz pour les bornes variables ; primitive trigonométrique directe, sans intégration par parties.
- **Exercice 2 (probabilités)** : lois de Poisson ($\mathbb{P}(X=k)=e^{-\lambda}\lambda^k/k!$) et exponentielle ($\mathbb{P}(T>t)=e^{-\lambda t}$) ; loi image $Y=\cos X$ par regroupement des antécédents ; $\cos u=1 \iff u\in 2\pi\mathbb{Z}$ (infinité de solutions au tour près) ; pour $X$ entière, $\mathbb{P}(\cos X=1)=e^{-\lambda}$ ; toujours vérifier $-1\le\cos u\le 1$ et $0\le p\le 1$.
- **Exercice 3 (algèbre linéaire)** : $P_A(X)=\det(A-XI_n)$ ; $\dim E_\lambda = n-\operatorname{rg}(A-\lambda I)$ ; diagonalisable ssi $\sum \dim E_\lambda = n$ (multiplicité géométrique = multiplicité algébrique) ; $A=PDP^{-1}$ avec $P$ matrice des vecteurs propres ; pièges : inversible $\neq$ diagonalisable, et deux valeurs propres n'empêchent pas la diagonalisabilité.
- **Limite de la source** : l'énoncé détaillé (intitulés exacts, figures, données numériques) est en images non lisibles dans la couche texte ; les solutions donnent la méthode et les résultats déductibles du rapport du jury, sans aucune donnée inventée.
