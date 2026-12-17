# Agro-Véto Licence — Mathématiques-Physique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve écrite de mathématiques du concours Agro-Véto, voie B (Licence), session 2017 : trois exercices d'importances à peu près égales, notés sur 12 points. Le rapport du jury indique une moyenne de 6 sur 12 avec un écart type de 3 : beaucoup de questions de cours (continuité, dérivées, cosinus et sinus usuels, manipulation de matrice, déterminant, polynôme caractéristique) assuraient déjà la moitié des points à un candidat préparé, et le barème permettait d'obtenir le maximum sans tout traiter.

**Découpage et notions mobilisées** :

- **Exercice 1 — analyse fonctionnelle** : fonction définie par une intégrale, encadrement par intégration d'inégalités, limites, continuité, dérivée en zéro, développement limité en zéro, formule de dérivation d'une intégrale à bornes variables (Leibniz), primitive trigonométrique directe ;
- **Exercice 2 — probabilités** : lois de Poisson et exponentielle (incontournables), loi d'une variable aléatoire contenant un cosinus, encadrement $-1\le\cos u\le 1$, équation $\cos u=1$ ;
- **Exercice 3 — algèbre linéaire** : diagonalisation d'une matrice à coefficients trigonométriques — déterminant, polynôme caractéristique, valeurs propres, sous-espaces propres, matrice de passage.

**Gestion du temps et questions à ne pas manquer** : les questions de cours (dérivée en un point, primitive évidente, calcul de déterminant, critère de diagonalisabilité) rapportent vite ; ne pas s'embourber dans une intégration par parties inutile (Q7) ni oublier l'infinité des solutions de $\cos u=1$ (Q10).

**Limite de la source** : la couche texte disponible (`sujet.txt`) ne contient que le rapport du jury ; les pages de l'énoncé (intitulés exacts, figures, données numériques) sont des images non lisibles en texte. La numérotation Q1–Q14 reprend l'ordre des questions décrites dans le rapport ; les indications et solutions donnent la méthode et le résultat déductible, sans inventer de données chiffrées. Mode d'emploi : chercher seul, lire l'indication en cas de blocage, réessayer, puis seulement lire la solution.

## Exercice 1 — Analyse fonctionnelle : fonction définie par une intégrale

Cette partie enchaîne l'encadrement de la fonction (Q1–Q2), sa régularité (Q3–Q5), puis deux outils généraux : la dérivation sous le signe somme à bornes variables (Q6) et le calcul direct d'une primitive trigonométrique (Q7). **Rappel de cours** : si $g$ est continue, alors $f(x)=\int_a^x g(t)\,dt$ est dérivable et $f'=g$ (théorème fondamental de l'analyse) ; l'intégration conserve les inégalités ; on intègre un développement limité terme à terme sur un segment.

### Q1
> [!INDICATION]
> Repérer l'encadrement classique de l'intégrande (par exemple $-1\le\cos t\le 1$ ou $0\le e^{-t}\le 1$).

> [!INDICATION]
> Intégrer l'inégalité entre les bornes : l'ordre est conservé par intégration.

#### Solution
Soit $g$ l'intégrande et $f(x)=\int_a^x g(t)\,dt$. Si $m\le g(t)\le M$ sur $[a,x]$ pour $x\ge a$, alors :

$$\boxed{m\,(x-a) \le f(x) \le M\,(x-a)}$$

> [!METHODE]
> Pour encadrer une intégrale, on encadre d'abord l'intégrande par des constantes, puis on intègre : c'est plus sûr qu'une majoration du type $\lvert\int g\rvert\le\int\lvert g\rvert$ quand on veut un encadrement fin des deux côtés.

### Q2
> [!INDICATION]
> Au point de départ de l'intégrale, reprendre l'encadrement de Q1 avec $\lvert f(x)\rvert\le M\lvert x-a\rvert$.

> [!INDICATION]
> En $+\infty$, même réflexe : encadrement de $g$ puis théorème des gendarmes, ou équivalent.

#### Solution
Au point de départ $a$ :

$$\boxed{\lim_{x\to a} f(x) = 0}$$

En $+\infty$, la limite se lit sur l'encadrement de l'intégrande (donnée non lisible dans la source textuelle) : si $g\ge 0$ et $\int_a^{+\infty}g$ diverge, $f(x)\to+\infty$ ; sinon, gendarmes ou équivalent.

> [!PIEGE]
> Ne pas écrire « la limite en $+\infty$ de $f$ est $+\infty$ parce que l'intégrale va vers $+\infty$ » sans regarder le signe de l'intégrande.

### Q3
> [!INDICATION]
> Reconnaître une primitive : quel théorème donne la dérivabilité d'une intégrale de borne variable constante ?

#### Solution
Par le théorème fondamental de l'analyse :

$$\boxed{f \text{ est dérivable et } f'(x) = g(x)}$$

En particulier $f$ est continue, et même $\mathcal{C}^1$.

> [!METHODE]
> « $f$ définie par une intégrale » = primitive de l'intégrande : continuité et dérivabilité immédiates, la dérivée se lit sans calcul.

### Q4
> [!INDICATION]
> La dérivée en un point se calcule par le taux d'accroissement, ou directement par le théorème fondamental.

> [!INDICATION]
> Avec le taux d'accroissement, faire intervenir le théorème de la moyenne pour conclure.

#### Solution
Par le théorème fondamental, $f'(0)=g(0)$. Par le taux d'accroissement :

$$\frac{f(h)-f(0)}{h} = \frac{1}{h}\int_0^h g(t)\,dt = g(c_h)$$

avec $c_h$ entre $0$ et $h$, donc $c_h\to 0$ et, $g$ étant continue en $0$ :

$$\boxed{f'(0) = g(0)}$$

### Q5
> [!INDICATION]
> Un développement limité en zéro de $f$ s'obtient en intégrant celui de $g$.

> [!INDICATION]
> Écrire le DL de $g$ à l'ordre 2 (ou 3), puis intégrer terme à terme entre $0$ et $x$.

#### Solution
Si $g$ est $\mathcal{C}^2$ au voisinage de $0$ :

$$g(t) = g(0) + g'(0)\,t + \frac{g''(0)}{2}\,t^2 + o(t^2)$$

et, l'intégration des DL étant licite sur un segment :

$$\boxed{f(x) = g(0)\,x + \frac{g'(0)}{2}\,x^2 + \frac{g''(0)}{6}\,x^3 + o(x^3)}$$

> [!PIEGE]
> Le rapport du jury signale que ce DL « n'a que très peu été fait » : ne pas confondre DL de $f$ et valeur de $f'$ en $0$ (qui ne donne que le premier terme).

### Q6
> [!INDICATION]
> C'est la formule de dérivation d'une intégrale à bornes variables (formule de Leibniz) : deux termes de bord + l'intégrale de la dérivée partielle.

#### Solution
Pour $F(x)=\int_{a(x)}^{b(x)} g(x,t)\,dt$, avec $g$ et $\frac{\partial g}{\partial x}$ continues et $a,b$ dérivables :

$$\boxed{F'(x) = b'(x)\,g\bigl(x,b(x)\bigr) - a'(x)\,g\bigl(x,a(x)\bigr) + \int_{a(x)}^{b(x)} \frac{\partial g}{\partial x}(x,t)\,dt}$$

Si les bornes sont constantes, il reste $F'(x)=\int_a^b \frac{\partial g}{\partial x}(x,t)\,dt$.

> [!METHODE]
> Le rapport du jury constate que « la dérivée d'une fonction définie par une intégrale à bornes variables n'est pas maîtrisée » : retenir la formule de Leibniz, et la redériver au besoin en posant $G(u,v,x)=\int_u^v g(x,t)\,dt$ et en appliquant la dérivation d'une composée.

### Q7
> [!INDICATION]
> La primitive d'un cosinus (ou d'un sinus) se lit dans la table des dérivées usuelles : pas besoin d'intégration par parties.

#### Solution
Lecture directe :

$$\int_0^x \cos t\,dt = \sin x$$

$$\int_0^x \sin t\,dt = 1 - \cos x$$

$$\boxed{\int_0^x \cos t\,dt = \sin x}$$

> [!PIEGE]
> Le jury relève que « beaucoup de candidats se sont embourbés dans une intégration par parties » : si la primitive est évidente, on la prend, sans IPP.

## Exercice 2 — Probabilités : lois de Poisson et exponentielle, variable aléatoire avec cosinus

Cette partie mobilise deux lois au programme (Q8), puis la loi d'une variable image par le cosinus (Q9–Q10) et les invariants de toute probabilité (Q11). **Rappel de cours** : $X\sim\mathcal{P}(\lambda)$ signifie $\mathbb{P}(X=k)=e^{-\lambda}\lambda^k/k!$ pour $k\in\mathbb{N}$, avec $\mathbb{E}(X)=\mathbb{V}(X)=\lambda$ ; $T\sim\mathcal{E}(\lambda)$ a pour densité $\lambda e^{-\lambda t}\mathbf{1}_{t\ge0}$, donc $\mathbb{P}(T>t)=e^{-\lambda t}$ et $\mathbb{E}(T)=1/\lambda$. Toute loi image se calcule en regroupant les antécédents.

### Q8
> [!INDICATION]
> Écrire les deux lois au programme : formules de la loi de Poisson, densité et queue de distribution de la loi exponentielle.

#### Solution
Loi de Poisson $X\sim\mathcal{P}(\lambda)$ :

$$\boxed{\mathbb{P}(X=k) = e^{-\lambda}\,\frac{\lambda^k}{k!}\quad (k\in\mathbb{N})}$$

$$\mathbb{E}(X) = \lambda$$

$$\mathbb{V}(X) = \lambda$$

Loi exponentielle $T\sim\mathcal{E}(\lambda)$ :

$$f_T(t) = \lambda e^{-\lambda t}\,\mathbf{1}_{t\ge 0}$$

$$\mathbb{P}(T>t) = e^{-\lambda t}\quad (t\ge 0)$$

$$\mathbb{E}(T) = \frac{1}{\lambda}$$

### Q9
> [!INDICATION]
> Quelle est l'image de la fonction cosinus ? Encadrer les valeurs possibles de $Y=\cos(X)$.

> [!INDICATION]
> La loi de $Y$ s'obtient en sommant les probabilités des antécédents de chaque valeur de $Y$.

#### Solution
Encadrement fondamental :

$$\boxed{-1 \le \cos u \le 1 \quad\text{pour tout } u\in\mathbb{R}}$$

donc $Y$ prend ses valeurs dans $[-1,1]$. Si $X$ est discrète :

$$\boxed{\mathbb{P}(Y=y) = \sum_{u\,:\,\cos u = y} \mathbb{P}(X=u)}$$

Si $X$ est à densité $f_X$ : $\mathbb{P}(Y\in B)=\int_{\{u\,:\,\cos u\in B\}} f_X(u)\,du$.

> [!METHODE]
> Loi d'une variable image : toujours commencer par déterminer l'ensemble des valeurs possibles (ici $[-1,1]$ grâce à l'encadrement du cosinus), puis regrouper les antécédents.

### Q10
> [!INDICATION]
> Résoudre complètement l'équation $\cos u = 1$ : penser à la périodicité du cosinus.

> [!INDICATION]
> Si $X$ est à valeurs entières, quelles solutions de $u\in 2\pi\mathbb{Z}$ sont des entiers ?

#### Solution
L'équation admet une infinité de solutions, définies au tour près :

$$\boxed{\cos u = 1 \iff u \in 2\pi\mathbb{Z}}$$

Ainsi $\mathbb{P}(\cos X=1)=\sum_{k\in\mathbb{Z}}\mathbb{P}(X=2k\pi)$. Pour $X$ à valeurs entières (loi de Poisson), $2k\pi\in\mathbb{N}$ seulement pour $k=0$ car $\pi$ est irrationnel, d'où :

$$\boxed{\mathbb{P}(\cos X = 1) = \mathbb{P}(X=0) = e^{-\lambda}}$$

> [!PIEGE]
> Le jury rappelle : « une équation du type $\cos(x)=1$ a une infinité de solutions définies au tour près » — ne retenir que $u=0$ est une erreur ; ici, c'est l'irrationalité de $\pi$ qui réduit l'ensemble des antécédents entiers à $\{0\}$.

### Q11
> [!INDICATION]
> Quelles sont les deux bornes de toute probabilité ? Quel encadrement du cosinus les garantit dans ce contexte ?

#### Solution
Toute probabilité doit être justifiée et vérifiée :

$$\boxed{0 \le \mathbb{P}(A) \le 1}$$

L'encadrement $-1\le\cos u\le 1$ borne les valeurs de la variable cosinus et empêche les calculs incohérents. Le jury relève des « calculs de probabilité conduisant à des résultats supérieurs à un ou négatifs » : un tel résultat signale un antécédent oublié (tour près de $2\pi$) ou un mauvais regroupement.

> [!PIEGE]
> Un résultat $>1$ ou $<0$ n'est jamais « à peu près bon » : il faut reprendre le calcul des antécédents.

## Exercice 3 — Algèbre linéaire : diagonalisation d'une matrice à coefficients trigonométriques

Exercice entièrement de cours selon le rapport du jury : déterminant et polynôme caractéristique (Q12), valeurs propres et critère de diagonalisabilité (Q13), puis la diagonalisation elle-même (Q14). **Rappel de cours** : $P_A(X)=\det(A-XI_n)$ ; les valeurs propres sont les racines de $P_A$ ; $\dim E_\lambda = n-\operatorname{rg}(A-\lambda I)$ ; $A$ est diagonalisable ssi la somme des dimensions des sous-espaces propres vaut $n$ ; alors $A=PDP^{-1}$ avec $P$ formée des vecteurs propres. Identité utile : $\cos^2\theta+\sin^2\theta=1$.

### Q12
> [!INDICATION]
> Le polynôme caractéristique est $\det(A-XI_n)$ ; en dimension 3, penser à la règle de Sarrus ou à un développement bien choisi.

> [!INDICATION]
> Simplifier les expressions trigonométriques avec $\cos^2\theta+\sin^2\theta=1$ avant de conclure.

#### Solution

$$\boxed{P_A(X) = \det(A - X I_n)}$$

Le calcul se mène par Sarrus (dimension 3) ou développement suivant une ligne/colonne ; avec des coefficients en $\cos\theta,\sin\theta$, l'identité $\cos^2\theta+\sin^2\theta=1$ simplifie le déterminant.

> [!PIEGE]
> Le jury constate « beaucoup d'erreurs de calcul, et les calculs de déterminants sont souvent fantaisistes » : poser le calcul proprement et vérifier les signes.

### Q13
> [!INDICATION]
> Les valeurs propres sont les racines du polynôme caractéristique ; la dimension du sous-espace propre se lit sur le rang de $A-\lambda I$.

> [!INDICATION]
> Le critère de diagonalisabilité porte sur les multiplicités : géométrique contre algébrique.

#### Solution
Pour chaque valeur propre $\lambda$ :

$$\dim E_\lambda = \dim\ker(A-\lambda I) = n - \operatorname{rg}(A-\lambda I)$$

$$\boxed{A \text{ est diagonalisable } \iff \sum_{\lambda\text{ v.p.}} \dim E_\lambda = n}$$

Deux affirmations fausses relevées par le jury : « inversible donc diagonalisable » — faux, contre-exemple $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ ; « si elle n'a que deux valeurs propres, elle est non diagonalisable » — faux, en dimension 2 deux valeurs propres distinctes assurent la diagonalisabilité.

> [!METHODE]
> Diagonalisable ne se déduit ni de l'inversibilité ni du nombre de valeurs propres : toujours revenir au critère $\sum\dim E_\lambda = n$.

### Q14
> [!INDICATION]
> Si $A$ est diagonalisable, choisir une base de vecteurs propres : les colonnes de $P$, les valeurs propres sur la diagonale de $D$.

> [!INDICATION]
> Conclure par la relation fondamentale liant $A$, $P$ et $D$, et vérifier $AP=PD$.

#### Solution
Avec $(v_1,\dots,v_n)$ base de vecteurs propres associés à $(\lambda_1,\dots,\lambda_n)$ :

$$D = \begin{pmatrix} \lambda_1 & 0 & 0 \\ 0 & \ddots & 0 \\ 0 & 0 & \lambda_n \end{pmatrix}$$

$$\boxed{A = P\,D\,P^{-1}}$$

où $P$ est la matrice de passage dont les colonnes sont $v_1,\dots,v_n$. Vérification : $AP=PD$. Les valeurs propres se lisent après simplification des termes trigonométriques ($\cos^2\theta+\sin^2\theta=1$).

## Bilan

- **Méthodes à retenir** : encadrer l'intégrande puis intégrer ; théorème fondamental ($f'=g$) et taux d'accroissement pour la dérivée en un point ; DL intégré terme à terme ; formule de Leibniz pour les bornes variables ; primitive trigonométrique directe ; loi image par regroupement des antécédents ; $\cos u=1\iff u\in2\pi\mathbb{Z}$ ; critère de diagonalisabilité $\sum\dim E_\lambda=n$ puis $A=PDP^{-1}$.
- **Prérequis à revoir** : théorème fondamental de l'analyse et intégration des DL ; lois de Poisson et exponentielle (formules, espérance, variance) ; encadrement et périodicité du cosinus ; déterminant, rang, polynôme caractéristique, sous-espaces propres.
- **Pièges classiques de cette session** (d'après le rapport du jury) : oublier les solutions de $\cos u=1$ au-delà du tour près ; calculs de probabilités $>1$ ou négatifs ; intégration par parties inutile ; dérivée d'intégrale à bornes variables non maîtrisée ; déterminants « fantaisistes » ; « inversible donc diagonalisable » et « deux valeurs propres donc non diagonalisable ».
- **Questions transposables** : encadrement d'intégrale et limite en la borne (Q1–Q2) ; dérivée en un point par la moyenne (Q4) ; Leibniz (Q6) ; loi de $\cos(X)$ (Q9–Q10) ; diagonalisation d'une matrice trigonométrique (Q12–Q14) se retrouvent dans de nombreux sujets d'analyse, probabilités et algèbre linéaire.
- **Limite de la source** : énoncé détaillé en images non lisibles dans la couche texte ; méthodes et résultats déductibles donnés, aucune donnée chiffrée inventée — limite signalée dans la revue.
