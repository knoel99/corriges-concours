# Centrale-Supélec MP — Maths 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques 1 du concours Centrale-Supélec, filière MP, session 2018 (durée 4 h, calculatrices autorisées). Intitulé « Aplatissement aléatoire d'un ensemble de points en grande dimension », le sujet propose la démonstration probabiliste complète du **théorème de Johnson-Lindenstrauss** (1984) : étant donnés $N$ points distincts $v_1,\dots,v_N$ dans $\mathbb{R}^d$, une application linéaire aléatoire de $\mathbb{R}^d$ dans $\mathbb{R}^k$, avec $k$ de l'ordre de $\ln(N)/\epsilon^2$, conserve toutes les distances mutuelles à un facteur $(1\pm\epsilon)$ près. C'est un sujet de probabilités dans un espace euclidien, très structuré : chaque partie fournit un outil réutilisé dans la suivante.

**Découpage et notions mobilisées** — trois parties, 47 questions :

- **Partie I — Préliminaires (Q1–Q13)** : géométrie euclidienne (loi du parallélogramme, projection sur un convexe fermé, Q1–Q4) ; inégalité de Hölder pour l'espérance (Q5–Q6) ; formule des espérances totales (Q7) ; variables à queue sous-gaussienne et formule $\mathbb{E}(X^2)=2\int_0^{+\infty}t\,\mathbb{P}(|X|\ge t)dt$ (Q8–Q13) ;
- **Partie II — Inégalité de concentration de Talagrand (Q14–Q33)** : pour $X=\sum_{i=1}^n\varepsilon_i e_i$ à coefficients de Rademacher indépendants, preuve par récurrence sur la dimension $n$ de $\mathbb{P}(X\in C)\,\mathbb{E}(\exp(d(X,C)^2/8))\le 1$ pour tout convexe fermé non vide $C$ (Q14–Q32), conclue par l'inégalité de Talagrand $\mathbb{P}(X\in C)\,\mathbb{P}(d(X,C)\ge t)\le e^{-t^2/8}$ (Q33) ;
- **Partie III — Démonstration du théorème de Johnson-Lindenstrauss (Q34–Q47)** : application de Talagrand à $g(M)=\|Mu\|$ sur $\mathcal{M}_{k,d}(\mathbb{R})$ muni du produit scalaire de Frobenius (Q34–Q37), concentration de $g(X)$ autour de sa médiane puis de $\sqrt k$ (Q38–Q43), lemme clé sur $A_k=X/\sqrt k$ (Q44), conclusion par union bound sur les $\binom N2$ paires de points (Q45–Q47).

**Difficulté et gestion du temps** : 4 h pour 47 questions, soit environ 5 minutes par question en moyenne. La partie I est très abordable (Q1–Q13 sont des outils classiques) et ne doit pas être négligée : elle fournit Hölder (Q6) et la formule des espérances totales (Q7), réutilisées constamment en partie II. La partie II est le cœur du sujet : la récurrence Q19–Q32 demande de suivre calmement les notations ($C_t$, $Y_t$, $p_\pm$, $\lambda$). La partie III est plus linéaire : une fois Q33 acquise, les questions Q34–Q44 s'enchaînent par des applications directes. **Questions abordables à ne pas manquer** : Q1–Q9, Q14–Q18, Q30–Q31, Q34–Q37, Q41, Q45–Q47.

**Conseil de travail** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis lire la solution. Les indications ci-dessous orientent (théorème, invariance, changement de variable) sans donner le résultat.

## Partie I — Préliminaires

Cette partie rassemble quatre outils : la projection sur un convexe fermé (géométrie), Hölder pour l'espérance, les espérances totales, et le contrôle du moment d'ordre 2 d'une variable à queue sous-gaussienne. **Rappel de cours** : dans un espace euclidien de dimension finie, toute partie fermée bornée est compacte ; une fonction convexe a des sous-niveaux convexes ; la concavité de $\ln$ entraîne $\ln(\lambda x+(1-\lambda)y)\ge\lambda\ln x+(1-\lambda)\ln y$.

**I.A — Projection sur un convexe fermé.** Soit $E$ un espace euclidien.

### Q1
> [!INDICATION]
> Développer les deux normes au carré en faisant apparaître les produits scalaires.

> [!INDICATION]
> Les termes croisés $2\langle a\mid b\rangle$ et $-2\langle a\mid b\rangle$ se compensent : que reste-t-il ?

#### Solution
En développant les produits scalaires :

$$\|a+b\|^2 = \|a\|^2 + 2\langle a\mid b\rangle + \|b\|^2$$

$$\|a-b\|^2 = \|a\|^2 - 2\langle a\mid b\rangle + \|b\|^2$$

d'où, en sommant :

$$\boxed{\|a+b\|^2 + \|a-b\|^2 = 2\left(\|a\|^2+\|b\|^2\right)}$$

**Interprétation géométrique** : dans le parallélogramme construit sur $a$ et $b$, la somme des carrés des longueurs des deux diagonales ($a+b$ et $a-b$) égale la somme des carrés des longueurs des quatre côtés (loi du parallélogramme).

> [!METHODE]
> Loi du parallélogramme : la retenir, elle sert à « remplacer deux vecteurs par leur demi-somme » (Q2) et fonde la stricte convexité de la norme euclidienne.

### Q2
> [!INDICATION]
> Introduire le milieu $w=\frac{v+v'}{2}$ et exprimer $u-v$ et $u-v'$ à l'aide de $u-w$ et $w-v$. Quelle identité de Q1 s'applique alors ?

> [!INDICATION]
> Utiliser l'hypothèse $\|u-v\|=\|u-v'\|$ et le fait que $v\ne v'$ rend le second vecteur non nul.

#### Solution
Posons $w=\frac{v+v'}{2}$. On a $u-v=(u-w)+(w-v)$ et $u-v'=(u-w)-(w-v)$. La question Q1 donne :

$$\|u-v\|^2+\|u-v'\|^2=2\|u-w\|^2+2\|w-v\|^2$$

Puisque $\|u-v\|=\|u-v'\|$ et $v\ne v'$ (donc $w\ne v$, soit $\|w-v\|>0$) :

$$2\|u-v\|^2=2\|u-w\|^2+2\|w-v\|^2$$

$$\boxed{\left\|u-\frac{v+v'}{2}\right\|^2=\|u-v\|^2-\left\|\frac{v-v'}{2}\right\|^2<\|u-v\|^2}$$

**Interprétation** : si $u$ est équidistant de $v$ et $v'$, le milieu du segment $[v,v']$ est strictement plus proche de $u$ que les extrémités ; géométriquement, $u$ appartient au plan médiateur de $[v,v']$ et le milieu en est le point le plus proche (Pythagore).

> [!PIEGE]
> L'inégalité est stricte parce que $v\ne v'$ : ne pas oublier cette hypothèse, qui fait $\|w-v\|>0$.

### Q3
> [!INDICATION]
> L'ensemble des candidats possibles est infini ; le rendre compact. Fixer un point de $F$ et ne considérer que les points de $F$ plus proches de $u$ que ce point.

> [!INDICATION]
> En dimension finie, fermé + borné = compact, et une fonction continue atteint ses bornes sur un compact.

#### Solution
Fixons $w_0\in F$ (possible car $F\ne\varnothing$) et considérons

$$K=\left\{w\in F \mid \|u-w\|\le\|u-w_0\|\right\}=F\cap\bar B(u,\|u-w_0\|)$$

$K$ est fermé (intersection de fermés) et borné ; $E$ étant de dimension finie, $K$ est compact. La fonction $w\mapsto\|u-w\|$ est continue, donc elle atteint son minimum sur $K$ en un point $v\in K\subseteq F$. Pour tout $w\in F\setminus K$, on a $\|u-w\|>\|u-w_0\|\ge\|u-v\|$. Ainsi :

$$\boxed{\exists\,v\in F,\ \forall w\in F,\ \|u-v\|\le\|u-w\|}$$

> [!METHODE]
> Existence d'un minimum de distance à un fermé en dimension finie : intersecter le fermé avec une boule fermée, passer au compact, conclure. L'hypothèse « dimension finie » est essentielle.

### Q4
> [!INDICATION]
> Existence : Q3. Unicité : supposer deux minimiseurs $v\ne v'$ et utiliser la convexité de $C$ pour exhiber un point de $C$ strictement plus proche, contredisant la minimalité.

> [!INDICATION]
> Le point $\frac{v+v'}{2}$ appartient à $C$ ; appliquer Q2.

#### Solution
L'existence vient de Q3. Pour l'unicité, supposons $v,v'\in C$ tels que $\|u-v\|=\|u-v'\|=d(u,C)$. Par convexité de $C$, $\frac{v+v'}{2}\in C$. Si $v\ne v'$, la question Q2 donnerait $\left\|u-\frac{v+v'}{2}\right\|<\|u-v\|=d(u,C)$, absurde puisque $\frac{v+v'}{2}\in C$. Donc $v=v'$ :

$$\boxed{\text{Il existe un unique } v\in C \text{ tel que } \forall w\in C,\ \|u-v\|\le\|u-w\|}$$

On note $v$ le projeté de $u$ sur $C$ et $d(u,C)=\|u-v\|$.

> [!METHODE]
> Unicité de la projection sur un convexe fermé = stricte convexité de la norme euclidienne, rendue par la loi du parallélogramme (Q1–Q2). C'est ce qui distingue la norme euclidienne d'autres normes.

**I.B — Inégalité de Hölder pour l'espérance.** Soient $p,q>0$ avec $\frac1p+\frac1q=1$. **Rappel de cours** : concavité de $\ln$ ; inégalité de Young $ab\le\frac{a^p}{p}+\frac{b^q}{q}$.

### Q5
> [!INDICATION]
> Appliquer la concavité du logarithme au barycentre $\frac{a^p}{p}+\frac{b^q}{q}$ avec les poids $\frac1p$ et $\frac1q$. Quels sont les deux points dont on prend le barycentre ?

#### Solution
Si $a=0$ ou $b=0$, l'inégalité est immédiate. Sinon, par concavité du logarithme :

$$\ln\left(\frac{a^p}{p}+\frac{b^q}{q}\right)\ge\frac1p\ln(a^p)+\frac1q\ln(b^q)$$

$$\ln\left(\frac{a^p}{p}+\frac{b^q}{q}\right)\ge\ln a+\ln b=\ln(ab)$$

d'où, par croissance de $\exp$ :

$$\boxed{ab\le\frac{a^p}{p}+\frac{b^q}{q}}$$

### Q6
> [!INDICATION]
> Se ramener au cas $\mathbb{E}(|X|^p)=\mathbb{E}(|Y|^q)=1$ par normalisation, comme indiqué dans l'énoncé.

> [!INDICATION]
> Appliquer alors Q5 point par point à $|\tilde X|$ et $|\tilde Y|$, prendre l'espérance, utiliser $\frac1p+\frac1q=1$. Ne pas oublier le cas où l'un des moments est nul.

#### Solution
Si $\mathbb{E}(|X|^p)=0$ ou $\mathbb{E}(|Y|^q)=0$, alors $X=0$ p.s. ou $Y=0$ p.s., donc $XY=0$ p.s. et l'inégalité est vraie. Sinon posons

$$\tilde X=\frac{X}{\mathbb{E}(|X|^p)^{1/p}},\qquad \tilde Y=\frac{Y}{\mathbb{E}(|Y|^q)^{1/q}}$$

de sorte que $\mathbb{E}(|\tilde X|^p)=\mathbb{E}(|\tilde Y|^q)=1$. D'après Q5, point par point :

$$|\tilde X\tilde Y|\le\frac{|\tilde X|^p}{p}+\frac{|\tilde Y|^q}{q}$$

En prenant l'espérance et en utilisant $\frac1p+\frac1q=1$ :

$$\mathbb{E}(|\tilde X\tilde Y|)\le\frac1p+\frac1q=1$$

ce qui, après multiplication par $\mathbb{E}(|X|^p)^{1/p}\,\mathbb{E}(|Y|^q)^{1/q}$, donne :

$$\boxed{\mathbb{E}(|XY|)\le\mathbb{E}(|X|^p)^{1/p}\,\mathbb{E}(|Y|^q)^{1/q}}$$

> [!METHODE]
> Hölder se démontre en deux temps : normaliser pour tuer les constantes, appliquer Young ponctuellement, moyenner. C'est la version « espérance » de l'inégalité produit-somme, et elle sert en Q26 avec des exposants $1-\lambda$ et $\lambda$.

**I.C — Espérance conditionnelle.** Soit $X:\Omega\to\mathbb{R}$. **Rappel de cours** : $\mathbb{E}(X\mid A)$ est l'espérance de $X$ pour la probabilité $\mathbb{P}_A$ ; les propriétés de linéarité et positivité de l'espérance passent à l'espérance conditionnelle.

### Q7
> [!INDICATION]
> Décomposer chaque probabilité $\mathbb{P}(X=x)$ suivant le système complet $(A_i)$.

> [!INDICATION]
> Regrouper les termes en $\mathbb{P}(A_i)$ et reconnaître $\mathbb{E}(X\mid A_i)=\sum_x x\,\mathbb{P}_{A_i}(X=x)$.

#### Solution
Comme $(A_1,\dots,A_m)$ est un système complet d'événements, pour tout $x\in X(\Omega)$ :

$$\mathbb{P}(X=x)=\sum_{i=1}^m\mathbb{P}(A_i\cap\{X=x\})=\sum_{i=1}^m\mathbb{P}(A_i)\,\mathbb{P}(X=x\mid A_i)$$

Alors :

$$\mathbb{E}(X)=\sum_{x\in X(\Omega)}x\,\mathbb{P}(X=x)=\sum_{i=1}^m\mathbb{P}(A_i)\sum_{x\in X(\Omega)}x\,\mathbb{P}_{A_i}(X=x)$$

$$\boxed{\mathbb{E}(X)=\sum_{i=1}^m\mathbb{P}(A_i)\,\mathbb{E}(X\mid A_i)}$$

(formule des espérances totales).

> [!METHODE]
> Formule des espérances totales : elle sert en Q21 et Q28 pour décomposer une espérance suivant les valeurs de $\varepsilon_n$.

**I.D — Variables aléatoires à queue sous-gaussienne.** Soit $X$ telle que $\mathbb{P}(|X|\ge t)\le a\exp(-bt^2)$ pour tout $t\ge 0$. **Rappel de cours** : pour une variable aléatoire positive $Y$, $\mathbb{E}(Y)=\int_0^{+\infty}\mathbb{P}(Y\ge s)ds$ ; le changement de variable $s=t^2$ le ramène à la formule de Q8.

### Q8
> [!INDICATION]
> Utiliser l'indication de l'énoncé : $X^2(\Omega)=\{y_1,\dots,y_n\}$ trié, et écrire $\mathbb{P}(|X|\ge t)$ comme une fonction en escalier sur les intervalles $[\sqrt{y_{j-1}},\sqrt{y_j}[$.

> [!INDICATION]
> Intégrer $2t$ sur $[0,\sqrt{y_j}]$ fait apparaître $y_j$ ; conclure par regroupement (ou reconnaître $\mathbb{E}(X^2)$).

#### Solution
Notons $X^2(\Omega)=\{y_1,\dots,y_n\}$ avec $0\le y_1<\dots<y_n$, et posons $y_0=0$. Pour $t\in[\sqrt{y_{j-1}},\sqrt{y_j}[$, on a $\mathbb{P}(|X|\ge t)=\sum_{k=j}^n\mathbb{P}(X^2=y_k)$. Alors :

$$2\int_0^{+\infty}t\,\mathbb{P}(|X|\ge t)\,dt=\sum_{j=1}^n\left(\sum_{k=j}^n\mathbb{P}(X^2=y_k)\right)\int_{\sqrt{y_{j-1}}}^{\sqrt{y_j}}2t\,dt$$

$$2\int_0^{+\infty}t\,\mathbb{P}(|X|\ge t)\,dt=\sum_{j=1}^n\left(\sum_{k=j}^n\mathbb{P}(X^2=y_k)\right)(y_j-y_{j-1})$$

En regroupant les termes (somme par paquets) :

$$2\int_0^{+\infty}t\,\mathbb{P}(|X|\ge t)\,dt=\sum_{k=1}^n y_k\,\mathbb{P}(X^2=y_k)$$

$$\boxed{\mathbb{E}(X^2)=2\int_0^{+\infty}t\,\mathbb{P}(|X|\ge t)\,dt}$$

> [!METHODE]
> Formule-cadre : pour $Y\ge 0$, $\mathbb{E}(Y)=\int_0^{+\infty}\mathbb{P}(Y\ge s)ds$ ; avec $Y=Z^2$ et $s=t^2$, on obtient $\mathbb{E}(Z^2)=2\int_0^{+\infty}t\,\mathbb{P}(|Z|\ge t)dt$. Elle sert en Q9 et Q40.

### Q9
> [!INDICATION]
> Injecter la minoration de queue dans la formule de Q8, puis calculer l'intégrale $\int_0^{+\infty}t e^{-bt^2}dt$.

#### Solution
D'après Q8 et l'hypothèse de queue :

$$\mathbb{E}(X^2)=2\int_0^{+\infty}t\,\mathbb{P}(|X|\ge t)\,dt\le 2a\int_0^{+\infty}t\,e^{-bt^2}\,dt$$

Or $\int_0^{+\infty}t e^{-bt^2}dt=\frac{1}{2b}$, donc :

$$\boxed{\mathbb{E}(X^2)\le\frac ab}$$

### Q10
> [!INDICATION]
> Inégalité triangulaire : si $|X+\delta|\ge t$, que peut-on dire de $|X|$ ?

#### Solution
Par l'inégalité triangulaire, $|X+\delta|\le|X|+|\delta|$. Si $|X+\delta|\ge t$, alors $|X|\ge t-|\delta|$. L'événement $\{|X+\delta|\ge t\}$ est donc inclus dans $\{|X|\ge t-|\delta|\}$, d'où :

$$\boxed{\mathbb{P}(|X+\delta|\ge t)\le\mathbb{P}(|X|\ge t-|\delta|)}$$

(pour $t<|\delta|$, le membre de droite vaut $\mathbb{P}(|X|\ge\text{réel négatif})=1$ : l'inégalité reste vraie).

### Q11
> [!INDICATION]
> Développer $-b(t-|\delta|)^2$ ; majorer le terme croisé $2bt|\delta|$ par $\frac{bt^2}{2}+2b\delta^2$ (écrire une identité du type $\frac b2(t-2|\delta|)^2\ge 0$).

> [!INDICATION]
> Utiliser l'hypothèse $|\delta|\le\sqrt{a/b}$ pour conclure, puis exponentier.

#### Solution
Pour tout réel $t$ :

$$-b(t-|\delta|)^2=-bt^2+2bt|\delta|-b\delta^2$$

Or $2bt|\delta|\le\frac{bt^2}{2}+2b\delta^2$ (car $\frac b2(t-2|\delta|)^2\ge 0$), donc :

$$-b(t-|\delta|)^2\le-\frac{bt^2}{2}+b\delta^2$$

Comme $|\delta|\le\sqrt{a/b}$, c'est-à-dire $b\delta^2\le a$ :

$$\boxed{-b(t-|\delta|)^2\le a-\frac{bt^2}{2}}$$

soit, après exponentiation, $e^{-b(t-|\delta|)^2}\le e^{a}e^{-bt^2/2}$ pour tout réel $t$.

> [!METHODE]
> « Décalage » d'une borne sous-gaussienne : le terme croisé se contrôle par Young ($2uv\le u^2+v^2$ sous une forme adaptée), et la condition $b\delta^2\le a$ absorbe le coût du décalage. Ce lemme sert en Q12 et Q43.

### Q12
> [!INDICATION]
> Chaîner Q10, l'hypothèse de queue en $t-|\delta|$, puis Q11.

#### Solution
Soit $t\ge|\delta|$. Par Q10, puis l'hypothèse de queue, puis Q11 :

$$\mathbb{P}(|X+\delta|\ge t)\le\mathbb{P}(|X|\ge t-|\delta|)$$

$$\mathbb{P}(|X+\delta|\ge t)\le a\,e^{-b(t-|\delta|)^2}$$

$$\boxed{\mathbb{P}(|X+\delta|\ge t)\le a\,e^{a}\,e^{-bt^2/2}}$$

### Q13
> [!INDICATION]
> Pour $0\le t<|\delta|$, le membre de droite de l'inégalité visée dépasse-t-il 1 ? Utiliser $t<|\delta|\le\sqrt{a/b}$ et $a\ge 1$ (que vaut $\mathbb{P}(|X|\ge 0)$ ?).

#### Solution
Soit $0\le t<|\delta|$. Alors $bt^2<b\delta^2\le a$, donc $e^{-bt^2/2}>e^{-a/2}$, d'où :

$$a\,e^{a}e^{-bt^2/2}>a\,e^{a/2}\ge 1$$

(car $a\ge 1$, puisque $1=\mathbb{P}(|X|\ge 0)\le a$). Toute probabilité étant $\le 1$, l'inégalité de Q12 reste valable :

$$\boxed{\mathbb{P}(|X+\delta|\ge t)\le a\,e^{a}e^{-bt^2/2}\quad\text{pour }0\le t<|\delta|}$$

> [!PIEGE]
> Ne pas oublier de justifier $a\ge 1$ : c'est $1=\mathbb{P}(|X|\ge 0)\le a e^0=a$. C'est ce qui rend le cas $t<|\delta|$ trivial.

## Partie II — L'inégalité de concentration de Talagrand

Cadre : $E$ espace euclidien de dimension $n\ge 1$, base orthonormée $(e_1,\dots,e_n)$, $\varepsilon_1,\dots,\varepsilon_n$ variables de Rademacher indépendantes, $X=\sum_{i=1}^n\varepsilon_i e_i$ (ainsi $X(\Omega)=\{\pm1\}^n$ et les $2^n$ valeurs de $X$ sont équiprobables). Objectif : montrer que pour tout convexe fermé non vide $C$ de $E$ (inégalité (II.1)) :

$$\mathbb{P}(X\in C)\,\mathbb{E}\left(\exp\left(\frac{d(X,C)^2}{8}\right)\right)\le 1$$

**Stratégie de la partie** : récurrence sur $n$. Les cas où $C$ rencontre peu $X(\Omega)$ sont triviaux (II.A, II.B) ; sinon, on coupe $C$ par les deux hyperplans $H_{\pm1}$ de dernière coordonnée fixée (II.C), on établit une inégalité géométrique clé (II.D), on passe aux espérances conditionnelles (II.E), on optimise en $\lambda$ (II.F), et l'on conclut (Q32) avant d'obtenir Talagrand par Markov (II.G). **Rappel de cours** : pour des variables de Rademacher indépendantes, tout sous-ensemble de coordonnées est uniforme ; l'espérance d'une fonction de $X'$ sachant $\varepsilon_n$ ne dépend pas de $\varepsilon_n$ (indépendance).

**II.A — Étude de deux cas particuliers.**

### Q14
> [!INDICATION]
> Si $C$ ne rencontre pas $X(\Omega)$, quelle est la probabilité de l'événement $\{X\in C\}$ ?

#### Solution
Si $C\cap X(\Omega)=\varnothing$, alors $\mathbb{P}(X\in C)=0$, donc :

$$\boxed{\mathbb{P}(X\in C)\,\mathbb{E}\left(\exp\left(\frac{d(X,C)^2}{8}\right)\right)=0\le 1}$$

### Q15
> [!INDICATION]
> Écrire $u=\sum u_i e_i$ avec $u_i\in\{-1,1\}$ et calculer $d(X,u)^2=\sum(\varepsilon_i-u_i)^2$. Quels coefficients contribuent, et combien vaut $(\varepsilon_i-u_i)^2$ quand $\varepsilon_i\ne u_i$ ?

> [!INDICATION]
> Les événements $\{\varepsilon_i\ne u_i\}$ sont indépendants, de probabilité $\frac12$ : reconnaître une loi binomiale.

#### Solution
On suppose que $C\cap X(\Omega)=\{u\}$. Puisque $u\in X(\Omega)$, écrivons $u=\sum_{i=1}^n u_i e_i$ avec $u_i\in\{-1,1\}$. Alors :

$$d(X,u)^2=\sum_{i=1}^n(\varepsilon_i-u_i)^2=4\sum_{i=1}^n\mathbf 1_{\varepsilon_i\ne u_i}$$

Les événements $\{\varepsilon_i\ne u_i\}$ sont indépendants et de probabilité $\frac12$ (car $\varepsilon_i$ est uniforme sur $\{-1,1\}$), donc :

$$\boxed{\frac14\,d(X,u)^2\sim\mathcal B\left(n,\frac12\right)}$$

### Q16
> [!INDICATION]
> Exprimer $\exp(d(X,u)^2/8)$ en fonction de $Z=\frac14 d(X,u)^2$, puis calculer $\mathbb{E}(e^{tZ})$ pour une binomiale (fonction génératrice).

> [!INDICATION]
> Majorer $\frac{1+e^{1/2}}{2}$ par 2 (utiliser $e^{1/2}<2$).

#### Solution
Avec $Z=\frac14 d(X,u)^2\sim\mathcal B(n,\frac12)$ :

$$\mathbb{E}\left(\exp\left(\frac{d(X,u)^2}{8}\right)\right)=\mathbb{E}(e^{Z/2})=\sum_{k=0}^n\binom nk\left(\frac12\right)^n e^{k/2}$$

$$=\left(\frac{1+e^{1/2}}{2}\right)^n$$

Or $\frac{1+e^{1/2}}{2}\le\frac{1+2}{2}=\frac32\le 2$, donc :

$$\boxed{\mathbb{E}\left(\exp\left(\frac{d(X,u)^2}{8}\right)\right)\le 2^n}$$

> [!METHODE]
> Fonction génératrice d'une binomiale : $\mathbb{E}(e^{tZ})=(q+pe^t)^n$. Ici $t=1/2$, $p=q=1/2$.

### Q17
> [!INDICATION]
> $u\in C$ donc $d(X,C)\le d(X,u)$ ; et $\mathbb{P}(X\in C)=\mathbb{P}(X=u)$ : combien vaut cette probabilité ?

#### Solution
Puisque $u\in C$, on a $d(X,C)\le d(X,u)$, donc $\exp(d(X,C)^2/8)\le\exp(d(X,u)^2/8)$. De plus $C\cap X(\Omega)=\{u\}$, donc $\mathbb{P}(X\in C)=\mathbb{P}(X=u)=2^{-n}$ (les $2^n$ valeurs de $X$ sont équiprobables). D'après Q16 :

$$\mathbb{P}(X\in C)\,\mathbb{E}\left(\exp\left(\frac{d(X,C)^2}{8}\right)\right)\le 2^{-n}\cdot 2^n$$

$$\boxed{\mathbb{P}(X\in C)\,\mathbb{E}\left(\exp\left(\frac{d(X,C)^2}{8}\right)\right)\le 1}$$

**II.B — Initialisation.** On suppose désormais que $C\cap X(\Omega)$ contient au moins deux éléments ; quitte à permuter les vecteurs de la base, deux d'entre eux diffèrent par leur dernière coordonnée.

### Q18
> [!INDICATION]
> En dimension 1, $X(\Omega)=\{-e_1,e_1\}$ n'a que deux éléments : distinguer selon que $C$ en contient 0, 1 ou 2, et réutiliser Q14–Q17 ou la convexité.

#### Solution
Pour $n=1$, $X(\Omega)=\{-e_1,e_1\}$. Trois cas :

- si $C\cap X(\Omega)=\varnothing$ : Q14 conclut ;
- si $C\cap X(\Omega)$ est un singleton : Q15–Q17 concluent (elles n'utilisent pas $n\ge 2$) ;
- si $C$ contient $-e_1$ et $e_1$ : par convexité $[-e_1,e_1]\subseteq C$, donc $X\in C$ presque sûrement et $d(X,C)=0$ p.s., d'où $\mathbb{P}(X\in C)\,\mathbb{E}(e^{d(X,C)^2/8})=1\le 1$.

Dans tous les cas, (II.1) est vraie au rang $n=1$.

**II.C — Propriétés de $C_{+1}$ et $C_{-1}$.** Pour $n\ge 2$ : $E'=\mathrm{Vect}(e_1,\dots,e_{n-1})$, $\pi$ projection orthogonale sur $E'$, $X'=\pi\circ X=\sum_{i=1}^{n-1}\varepsilon_i e_i$, $H_t=E'+te_n$, $C_t=\pi(C\cap H_t)$, et $Y_t$ le projeté de $X'$ sur $C_t$.

### Q19
> [!INDICATION]
> Revenir à la définition $C_t=\pi(C\cap H_t)$ : $x'\in C_t$ signifie qu'il existe $y\in C\cap H_t$ projeté sur $x'$. Un élément de $H_t$ s'écrit comment ?

#### Solution
Soit $x'\in E'$ et $t\in\{-1,1\}$. Par définition, $x'\in C_t$ signifie qu'il existe $y\in C\cap H_t$ tel que $\pi(y)=x'$. Un tel $y$ s'écrit $y=x''+te_n$ avec $x''=\pi(y)\in E'$ ; la condition $\pi(y)=x'$ équivaut à $x''=x'$. Ainsi :

$$\boxed{x'\in C_t\iff x'+te_n\in C}$$

> [!METHODE]
> Lecture géométrique : $C_t$ est la « tranche » de $C$ à dernière coordonnée fixée égale à $t$, ramenée dans $E'$. C'est l'élément qui fait le lien entre $C$ et $C_{\pm1}$.

### Q20
> [!INDICATION]
> Convexité : image d'un convexe par une application linéaire. Fermé : remarquer que $\pi$ restreinte à $H_t$ est une bijection isométrique sur $E'$, donc $C_t$ est un translaté de $C\cap H_t$.

> [!INDICATION]
> Non vide : utiliser l'hypothèse « deux éléments de $C\cap X(\Omega)$ diffèrent par la dernière coordonnée » et Q19.

#### Solution
**Convexité** : $C\cap H_t$ est convexe (intersection d'un convexe et d'un sous-espace affine), et $\pi$ est linéaire, donc $C_t=\pi(C\cap H_t)$ est convexe.

**Fermé** : la restriction de $\pi$ à $H_t$ est une isométrie sur $E'$ (c'est la translation $y=x''+te_n\mapsto x''$), donc $C_t=(C\cap H_t)-te_n$ est fermé comme translaté d'un fermé.

**Non vide** : par hypothèse, $C\cap X(\Omega)$ contient au moins deux éléments ; quitte à permuter la base, deux d'entre eux diffèrent par leur dernière coordonnée, donc il existe $x'\in E'$ tel que $x'+e_n\in C$ et $x'-e_n\in C$. D'après Q19, $x'\in C_{+1}$ et $x'\in C_{-1}$.

> [!PIEGE]
> L'image d'un fermé par une application linéaire n'est pas fermée en général ; ici, c'est la restriction à l'hyperplan $H_t$ qui sauve la mise (bijection isométrique).

### Q21
> [!INDICATION]
> Écrire $X=X'+\varepsilon_n e_n$ et conditionner par la valeur de $\varepsilon_n$ ; utiliser Q19 et l'indépendance de $X'$ et $\varepsilon_n$. Quelle formule de la partie I s'applique ?

#### Solution
On a $X=X'+\varepsilon_n e_n$. Conditionnellement à $\varepsilon_n=t$ : $X\in C\iff X'+te_n\in C\iff X'\in C_t$ (Q19). Comme $X'$ est indépendante de $\varepsilon_n$ et que $\mathbb{P}(\varepsilon_n=t)=\frac12$ :

$$\mathbb{P}(X\in C)=\sum_{t\in\{-1,1\}}\frac12\,\mathbb{P}(X'\in C_t)$$

$$\boxed{\mathbb{P}(X\in C)=\frac12\,\mathbb{P}(X'\in C_{+1})+\frac12\,\mathbb{P}(X'\in C_{-1})}$$

**II.D — Une inégalité cruciale.** Soit $\lambda\in[0,1]$.

### Q22
> [!INDICATION]
> Construire un point de $C$ dépendant de $\lambda$ : d'après Q19, quels points de la forme $Y_t\pm e_n$ sont dans $C$ ? Penser combinaison convexe.

> [!INDICATION]
> Par définition de la distance à $C$, $d(X,C)$ est inférieure à la distance de $X$ à n'importe quel point de $C$.

#### Solution
D'après Q19, $Y_{\varepsilon_n}+\varepsilon_n e_n\in C$ et $Y_{-\varepsilon_n}-\varepsilon_n e_n\in C$ (car $Y_t\in C_t$). Par convexité de $C$ :

$$z=(1-\lambda)(Y_{\varepsilon_n}+\varepsilon_n e_n)+\lambda(Y_{-\varepsilon_n}-\varepsilon_n e_n)\in C$$

Donc $d(X,C)\le\|X-z\|$, ce qui s'écrit :

$$\boxed{d(X,C)\le\left\|(1-\lambda)(Y_{\varepsilon_n}+\varepsilon_n e_n)+\lambda(Y_{-\varepsilon_n}-\varepsilon_n e_n)-X\right\|}$$

### Q23
> [!INDICATION]
> Exprimer $z-X$ en faisant apparaître $X'=X-\varepsilon_n e_n$ ; le terme restant est colinéaire à $e_n$, donc orthogonal à $E'$. Utiliser Pythagore.

> [!INDICATION]
> Pour le terme dans $E'$, utiliser la convexité de la norme au carré : $\|(1-\lambda)a+\lambda b\|^2\le(1-\lambda)\|a\|^2+\lambda\|b\|^2$. Conclure avec $\|Y_t-X'\|=d(X',C_t)$.

#### Solution
Puisque $X=X'+\varepsilon_n e_n$ :

$$z-X=(1-\lambda)(Y_{\varepsilon_n}-X')+\lambda(Y_{-\varepsilon_n}-X')-2\lambda\varepsilon_n e_n$$

Le premier vecteur est dans $E'$ et le second est colinéaire à $e_n$, donc ils sont orthogonaux ; d'où :

$$d(X,C)^2\le\|z-X\|^2=4\lambda^2+\left\|(1-\lambda)(Y_{\varepsilon_n}-X')+\lambda(Y_{-\varepsilon_n}-X')\right\|^2$$

Par convexité de la norme au carré ($\|(1-\lambda)a+\lambda b\|^2\le(1-\lambda)\|a\|^2+\lambda\|b\|^2$) :

$$d(X,C)^2\le 4\lambda^2+(1-\lambda)\|Y_{\varepsilon_n}-X'\|^2+\lambda\|Y_{-\varepsilon_n}-X'\|^2$$

Comme $Y_t$ est le projeté de $X'$ sur $C_t$, $\|Y_t-X'\|=d(X',C_t)$, donc :

$$\boxed{d(X,C)^2\le 4\lambda^2+(1-\lambda)\,d(X',C_{\varepsilon_n})^2+\lambda\,d(X',C_{-\varepsilon_n})^2}$$

> [!METHODE]
> Inégalité géométrique clé de la récurrence : la distance à $C$ en dimension $n$ se contrôle par les distances aux tranches $C_{\pm1}$ en dimension $n-1$, au prix d'un terme $4\lambda^2$. C'est le cœur de la preuve de Talagrand.

**II.E — Espérances conditionnelles.** On note $p_+=\mathbb{P}(X'\in C_{+1})$, $p_-=\mathbb{P}(X'\in C_{-1})$, et on suppose $p_+\ge p_-$.

### Q24
> [!INDICATION]
> Montrer que $C_{+1}\cap C_{-1}\ne\varnothing$ (utiliser Q20), puis minorer $p_-$ par la probabilité que $X'$ vaille ce point commun.

#### Solution
D'après Q20, il existe $x'\in C_{+1}\cap C_{-1}$. Les $2^{n-1}$ valeurs de $X'$ étant équiprobables :

$$p_-=\mathbb{P}(X'\in C_{-1})\ge\mathbb{P}(X'=x')=2^{-(n-1)}$$

$$\boxed{p_->0}$$

> [!PIEGE]
> $p_-$ et $p_+$ ne somment pas à 1 (ce ne sont pas des probabilités conditionnelles) ; mais leur positivité vient de la maille commune $C_{+1}\cap C_{-1}\ne\varnothing$.

### Q25
> [!INDICATION]
> Conditionner par $\varepsilon_n=-1$ dans l'inégalité de Q23, diviser par 8, passer à l'exponentielle (les trois termes deviennent un produit de puissances).

> [!INDICATION]
> Prendre l'espérance conditionnelle ; utiliser l'indépendance de $X'$ et $\varepsilon_n$ pour sortir $X'$ de la conditionnelle.

#### Solution
Conditionnellement à $\varepsilon_n=-1$, l'inégalité de Q23 donne :

$$d(X,C)^2\le 4\lambda^2+(1-\lambda)d(X',C_{-1})^2+\lambda d(X',C_{+1})^2$$

En divisant par 8 et en passant à l'exponentielle :

$$\exp\left(\frac{d(X,C)^2}{8}\right)\le e^{\lambda^2/2}\left(\exp\frac{d(X',C_{-1})^2}{8}\right)^{1-\lambda}\left(\exp\frac{d(X',C_{+1})^2}{8}\right)^{\lambda}$$

En prenant l'espérance conditionnelle sachant $\varepsilon_n=-1$ (et en utilisant l'indépendance de $X'$ et $\varepsilon_n$) :

$$\boxed{\mathbb{E}\left[\exp\left(\frac{d(X,C)^2}{8}\right)\mid\varepsilon_n=-1\right]\le e^{\lambda^2/2}\,\mathbb{E}\left[\left(e^{d(X',C_{-1})^2/8}\right)^{1-\lambda}\left(e^{d(X',C_{+1})^2/8}\right)^{\lambda}\right]}$$

### Q26
> [!INDICATION]
> Appliquer Hölder (Q6) à $A^{1-\lambda}B^{\lambda}$ : quels exposants $p,q$ conviennent (penser $\frac1p=1-\lambda$, $\frac1q=\lambda$) ?

#### Solution
Appliquons l'inégalité de Hölder (Q6) avec $p=\frac{1}{1-\lambda}$ et $q=\frac1\lambda$ (pour $\lambda\in\,]0,1[$ ; les cas $\lambda=0,1$ sont immédiats), avec $A=e^{d(X',C_{-1})^2/8}$ et $B=e^{d(X',C_{+1})^2/8}$ :

$$\mathbb{E}(A^{1-\lambda}B^{\lambda})\le\mathbb{E}(A)^{1-\lambda}\mathbb{E}(B)^{\lambda}$$

D'où, avec Q25 :

$$\boxed{\mathbb{E}\left[\exp\left(\frac{d(X,C)^2}{8}\right)\mid\varepsilon_n=-1\right]\le e^{\lambda^2/2}\,\mathbb{E}\left(e^{d(X',C_{-1})^2/8}\right)^{1-\lambda}\mathbb{E}\left(e^{d(X',C_{+1})^2/8}\right)^{\lambda}}$$

### Q27
> [!INDICATION]
> Conditionnellement à $\varepsilon_n=1$, on a $X\in C\iff X'\in C_{+1}$, et $d(X,C)\le d(X',C_{+1})$ : pourquoi (penser à la tranche $C\cap H_1$ et à l'isométrie $\pi$) ?

> [!INDICATION]
> Appliquer l'hypothèse de récurrence (II.1) au rang $n-1$ au convexe $C_{+1}$ de $E'$, et conclure $\mathbb{E}(e^{d(X',C_{+1})^2/8})\le 1/p_+$.

#### Solution
Conditionnellement à $\varepsilon_n=1$ : $X\in C\iff X'\in C_{+1}$, et $d(X,C)\le d(X,C\cap H_1)=d(X',C_{+1})$ (car $\pi$ réalise une isométrie de $H_1$ sur $E'$). Donc :

$$\mathbb{E}\left(e^{d(X,C)^2/8}\mid\varepsilon_n=1\right)\le\mathbb{E}\left(e^{d(X',C_{+1})^2/8}\right)$$

L'hypothèse de récurrence au rang $n-1$, appliquée dans $E'$ au convexe fermé non vide $C_{+1}$, donne $p_+\,\mathbb{E}(e^{d(X',C_{+1})^2/8})\le 1$, soit $\mathbb{E}(e^{d(X',C_{+1})^2/8})\le\frac1{p_+}$ :

$$\boxed{\mathbb{E}\left(e^{d(X,C)^2/8}\mid\varepsilon_n=1\right)\le\frac1{p_+}}$$

### Q28
> [!INDICATION]
> Écrire l'espérance totale comme la moyenne des deux espérances conditionnelles sachant $\varepsilon_n=\pm1$ (Q7), puis injecter Q27, Q26 et l'hypothèse de récurrence pour chaque tranche $C_t$.

#### Solution
Par la formule des espérances totales (Q7) appliquée à la variable $\varepsilon_n$ :

$$\mathbb{E}\left(e^{d(X,C)^2/8}\right)=\frac12\,\mathbb{E}\left(e^{d(X,C)^2/8}\mid\varepsilon_n=1\right)+\frac12\,\mathbb{E}\left(e^{d(X,C)^2/8}\mid\varepsilon_n=-1\right)$$

D'après Q27, Q26 et l'hypothèse de récurrence ($\mathbb{E}(e^{d(X',C_t)^2/8})\le 1/p_t$ pour $t=\pm1$) :

$$\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le\frac{1}{2p_+}+\frac12\,e^{\lambda^2/2}\left(\frac1{p_-}\right)^{1-\lambda}\left(\frac1{p_+}\right)^{\lambda}$$

$$\boxed{\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le\frac12\left(\frac1{p_+}+e^{\lambda^2/2}\,\frac{1}{p_-^{\,1-\lambda}\,p_+^{\,\lambda}}\right)}$$

**II.F — Optimisation.**

### Q29
> [!INDICATION]
> Avec $\lambda=1-\frac{p_-}{p_+}$, exprimer $p_-$ en fonction de $p_+$ et $1-\lambda$, puis simplifier $p_-^{-(1-\lambda)}p_+^{-\lambda}$.

#### Solution
Posons $\lambda=1-\frac{p_-}{p_+}$, de sorte que $1-\lambda=\frac{p_-}{p_+}\in\,]0,1]$. En écrivant $p_-=(1-\lambda)p_+$ :

$$p_-^{-(1-\lambda)}p_+^{-\lambda}=\left((1-\lambda)p_+\right)^{-(1-\lambda)}p_+^{-\lambda}$$

$$=(1-\lambda)^{-(1-\lambda)}p_+^{-1}=\frac{(1-\lambda)^{\lambda-1}}{p_+}$$

En reportant dans Q28 :

$$\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le\frac{1}{2p_+}\left(1+e^{\lambda^2/2}(1-\lambda)^{\lambda-1}\right)$$

$$\boxed{\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le\frac{1}{2p_+}\left(1+\exp\left(\frac{\lambda^2}{2}\right)(1-\lambda)^{\lambda-1}\right)}$$

### Q30
> [!INDICATION]
> Étudier la fonction $\varphi(x)=\ln(2+x)-\ln(2-x)-\frac{x^2}{2}-(x-1)\ln(1-x)$ sur $[0,1[$ : calculer $\varphi(0)$ et $\varphi'(x)$.

> [!INDICATION]
> Montrer $\varphi'\ge 0$ en minorant $\frac{4}{4-x^2}$ par 1 et en utilisant $-\ln(1-x)\ge x$. Conclure.

#### Solution
Soit $\varphi(x)=\ln(2+x)-\ln(2-x)-\frac{x^2}{2}-(x-1)\ln(1-x)$ pour $x\in[0,1[$. On a $\varphi(0)=0$ et :

$$\varphi'(x)=\frac{1}{2+x}+\frac{1}{2-x}-x-\ln(1-x)-1=\frac{4}{4-x^2}-1-x-\ln(1-x)$$

Or $\frac{4}{4-x^2}\ge 1$ et $-\ln(1-x)\ge x$ sur $[0,1[$, donc :

$$\varphi'(x)\ge -x-\ln(1-x)\ge 0$$

Ainsi $\varphi$ est croissante sur $[0,1[$ ; comme $\varphi(0)=0$, on a $\varphi(x)\ge 0$, ce qui s'écrit :

$$\boxed{\frac{x^2}{2}+(x-1)\ln(1-x)\le\ln(2+x)-\ln(2-x)}$$

> [!METHODE]
> Inégalités de ce type : poser la différence des deux membres, dériver, minorer la dérivée par des inégalités simples ($\frac{4}{4-x^2}\ge 1$, $\ln(1-x)\le -x$). Une seule dérivation suffit ici.

### Q31
> [!INDICATION]
> Exponentier l'inégalité de Q30 (elle a été choisie pour cela), puis ajouter 1 et simplifier le membre de droite.

#### Solution
En exponentiant l'inégalité de Q30 :

$$\exp\left(\frac{x^2}{2}\right)(1-x)^{x-1}\le\frac{2+x}{2-x}$$

En ajoutant 1 des deux côtés :

$$1+\exp\left(\frac{x^2}{2}\right)(1-x)^{x-1}\le 1+\frac{2+x}{2-x}$$

$$\boxed{1+\exp\left(\frac{x^2}{2}\right)(1-x)^{x-1}\le\frac{4}{2-x}}$$

### Q32
> [!INDICATION]
> Exprimer $\mathbb{P}(X\in C)=\frac{p_++p_-}{2}$ en fonction de $p_+$ et $\lambda$ ; multiplier par la borne de Q29 et appliquer Q31 en $x=\lambda$. Que vaut le produit ?

#### Solution
On a $\mathbb{P}(X\in C)=\frac{p_++p_-}{2}=\frac{p_+}{2}\left(1+\frac{p_-}{p_+}\right)=\frac{p_+}{2}(2-\lambda)$, avec $\lambda=1-\frac{p_-}{p_+}\in[0,1[$. D'après Q29, puis Q31 appliquée en $x=\lambda$ :

$$\mathbb{P}(X\in C)\,\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le\frac{p_+(2-\lambda)}{2}\cdot\frac{1}{2p_+}\left(1+e^{\lambda^2/2}(1-\lambda)^{\lambda-1}\right)$$

$$\le\frac{2-\lambda}{4}\cdot\frac{4}{2-\lambda}$$

$$\boxed{\mathbb{P}(X\in C)\,\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le 1}$$

L'inégalité (II.1) est donc vraie au rang $n$ (les cas de base Q14–Q18 ayant été traités), ce qui achève la récurrence.

> [!METHODE]
> La récurrence est bouclée : le choix $\lambda=1-p_-/p_+$ fait « télescoper » le produit $\mathbb{P}(X\in C)\times$ borne de l'espérance, grâce à l'inégalité analytique Q30–Q31. C'est le point culminant de la partie II.

**II.G — Inégalité de Talagrand.**

### Q33
> [!INDICATION]
> Appliquer l'inégalité de Markov à la variable positive $e^{d(X,C)^2/8}$ au seuil $e^{t^2/8}$, puis multiplier par $\mathbb{P}(X\in C)$ et utiliser (II.1).

#### Solution
Soit $t>0$. Par l'inégalité de Markov appliquée à la variable aléatoire positive $e^{d(X,C)^2/8}$ :

$$\mathbb{P}(d(X,C)\ge t)=\mathbb{P}\left(e^{d(X,C)^2/8}\ge e^{t^2/8}\right)\le e^{-t^2/8}\,\mathbb{E}\left(e^{d(X,C)^2/8}\right)$$

En multipliant par $\mathbb{P}(X\in C)$ et en appliquant (II.1) :

$$\boxed{\mathbb{P}(X\in C)\,\mathbb{P}(d(X,C)\ge t)\le\exp\left(-\frac{t^2}{8}\right)}$$

> [!METHODE]
> Markov exponentielle : $\mathbb{P}(Z\ge t)\le e^{-\lambda t}\mathbb{E}(e^{\lambda Z})$ pour $Z\ge 0$, $\lambda>0$ ; ici $Z=d(X,C)^2$ et $\lambda=1/8$. C'est le passage de l'inégalité en espérance (II.1) à l'inégalité de queue (Talagrand).

## Partie III — Démonstration du théorème de Johnson-Lindenstrauss

Cadre : $E=\mathcal{M}_{k,d}(\mathbb{R})$ muni de $\langle A\mid B\rangle=\mathrm{tr}(A^\top B)$ et de la norme de Frobenius $\|\cdot\|_F$ ; $u$ vecteur unitaire de $\mathbb{R}^d$ identifié à une matrice colonne ; $g:M\mapsto\|Mu\|$ ; $X=(\varepsilon_{ij})_{1\le i\le k,\,1\le j\le d}$ à coefficients de Rademacher indépendants. **Rappel de cours** : $\|M\|_F^2=\sum_{i,j}M_{ij}^2=\mathrm{tr}(M^\top M)$ ; Cauchy-Schwarz dans $\mathbb{R}^d$ ; inégalité de Markov ; médiane d'une variable aléatoire réelle (fonction de répartition $G$, continuité à droite). **Stratégie** : appliquer Talagrand (Q33) à des sous-niveaux de $g$, en déduire une concentration de $g(X)$ autour d'une médiane puis autour de $\sqrt k$, en conclure que la matrice aléatoire $A_k=X/\sqrt k$ « conserve la norme de $u$ » avec grande probabilité, et conclure par union bound sur les $\binom N2$ différences $v_i-v_j$.

**III.A — Une inégalité de concentration.** Soient $r,t$ réels avec $t>0$, et $C=\{M\in E\mid g(M)\le r\}$.

### Q34
> [!INDICATION]
> $C$ est un sous-niveau de $g$ : montrer que $g$ est convexe (linéarité de $M\mapsto Mu$ + convexité de la norme) et continue, et que $C\ne\varnothing$ (penser à la matrice nulle).

#### Solution
$C=\{M\in E\mid g(M)\le r\}=g^{-1}(]-\infty,r])$. L'application $M\mapsto Mu$ est linéaire et la norme est convexe, donc $g$ est convexe et son sous-niveau $C$ est convexe. De plus $g$ est continue (composée d'une application linéaire et de la norme), donc $C$ est fermé. Enfin $g(0)=0\le r$, donc $C\ne\varnothing$ :

$$\boxed{C\text{ est une partie convexe, fermée, non vide de }E}$$

### Q35
> [!INDICATION]
> Écrire $\|Mu\|^2$ comme une somme sur les lignes de $M$ et appliquer Cauchy-Schwarz à chaque ligne, avec $\|u\|=1$. Le membre de droite est alors $\|M\|_F^2$.

#### Solution
Par Cauchy-Schwarz dans $\mathbb{R}^d$, pour chaque ligne $i$ :

$$\left(\sum_{j=1}^d M_{ij}u_j\right)^2\le\left(\sum_{j=1}^d M_{ij}^2\right)\left(\sum_{j=1}^d u_j^2\right)=\sum_{j=1}^d M_{ij}^2$$

car $\|u\|=1$. En sommant sur $i$ :

$$\|Mu\|^2=\sum_{i=1}^k\left(\sum_{j=1}^d M_{ij}u_j\right)^2\le\sum_{i=1}^k\sum_{j=1}^d M_{ij}^2$$

$$\boxed{\|Mu\|\le\|M\|_F}$$

> [!METHODE]
> Conséquence : $g$ est 1-lipschitzienne pour la norme de Frobenius, puisque $|g(A)-g(B)|\le g(A-B)\le\|A-B\|_F$. C'est ce qui sert en Q36.

### Q36
> [!INDICATION]
> Si $d(M,C)<t$, choisir $M'\in C$ proche de $M$ ; utiliser la 1-lipschitzianité de $g$ (Q35) pour passer de $g(M')$ à $g(M)$.

#### Solution
Soit $M\in E$ tel que $d(M,C)<t$. Il existe $M'\in C$ avec $\|M-M'\|_F<t$. D'après Q35, $g$ est 1-lipschitzienne ($|g(A)-g(B)|\le g(A-B)\le\|A-B\|_F$), donc :

$$g(M)\le g(M')+g(M-M')<r+t$$

$$\boxed{d(M,C)<t\implies g(M)<r+t}$$

### Q37
> [!INDICATION]
> Par contraposée de Q36, $\{g(X)\ge r+t\}\subseteq\{d(X,C)\ge t\}$ ; reconnaître $\{g(X)\le r\}=\{X\in C\}$ et appliquer Talagrand (Q33).

#### Solution
Par contraposée de Q36 : $\{g(X)\ge r+t\}\subseteq\{d(X,C)\ge t\}$. Donc, puisque $\{g(X)\le r\}=\{X\in C\}$ :

$$\mathbb{P}(g(X)\le r)\,\mathbb{P}(g(X)\ge r+t)\le\mathbb{P}(X\in C)\,\mathbb{P}(d(X,C)\ge t)$$

Avec l'inégalité de Talagrand (Q33) :

$$\boxed{\mathbb{P}(g(X)\le r)\,\mathbb{P}(g(X)\ge r+t)\le\exp\left(-\frac{t^2}{8}\right)}$$

**III.B — Médianes.** On dit que $m$ est une médiane de $g(X)$ si $\mathbb{P}(g(X)\ge m)\ge\frac12$ et $\mathbb{P}(g(X)\le m)\ge\frac12$.

### Q38
> [!INDICATION]
> Étudier $G(t)=\mathbb{P}(g(X)\le t)$ (croissante, continue à droite, limites 0 et 1) et l'ensemble $G^{-1}([1/2,1])$, comme suggéré ; poser $m=\inf G^{-1}([1/2,1])$.

> [!INDICATION]
> Justifier $G(m)\ge 1/2$ (continuité à droite) et $\mathbb{P}(g(X)<m)\le 1/2$ (par croissance, $G(t)<1/2$ pour $t<m$).

#### Solution
Soit $G(t)=\mathbb{P}(g(X)\le t)$. $G$ est croissante, continue à droite, avec $\lim_{t\to-\infty}G(t)=0$ et $\lim_{t\to+\infty}G(t)=1$. L'ensemble $G^{-1}([1/2,1])=\{t\mid G(t)\ge 1/2\}$ est non vide et, par croissance de $G$, de la forme $[m,+\infty)$ ; posons $m=\inf\{t\mid G(t)\ge 1/2\}$. Par continuité à droite, $G(m)\ge 1/2$, donc $\mathbb{P}(g(X)\le m)\ge 1/2$. D'autre part, pour $t<m$ on a $G(t)<1/2$, donc $\mathbb{P}(g(X)<m)=\lim_{t\to m^-}G(t)\le 1/2$, d'où $\mathbb{P}(g(X)\ge m)\ge 1/2$ :

$$\boxed{g(X)\text{ admet au moins une médiane }m}$$

> [!METHODE]
> Existence d'une médiane : toujours vraie pour une variable réelle (finie), via la fonction de répartition. La médiane sert de « point central » robuste pour la concentration.

### Q39
> [!INDICATION]
> Appliquer Q37 deux fois : avec $r=m$ pour la queue à droite de $m$, et avec $r=m-t$ pour la queue à gauche (utiliser $\mathbb{P}(g(X)\ge m)\ge 1/2$). Additionner.

#### Solution
Soit $t>0$. Appliquons Q37 avec $r=m$ : $\mathbb{P}(g(X)\le m)\,\mathbb{P}(g(X)\ge m+t)\le e^{-t^2/8}$. Comme $\mathbb{P}(g(X)\le m)\ge 1/2$ :

$$\mathbb{P}(g(X)\ge m+t)\le 2e^{-t^2/8}$$

Appliquons Q37 avec $r=m-t$ : $\mathbb{P}(g(X)\le m-t)\,\mathbb{P}(g(X)\ge m)\le e^{-t^2/8}$. Comme $\mathbb{P}(g(X)\ge m)\ge 1/2$ :

$$\mathbb{P}(g(X)\le m-t)\le 2e^{-t^2/8}$$

Les événements $\{g(X)-m\ge t\}$ et $\{m-g(X)\ge t\}$ étant disjoints et de réunion $\{|g(X)-m|\ge t\}$ :

$$\boxed{\mathbb{P}(|g(X)-m|\ge t)\le 4\exp\left(-\frac{t^2}{8}\right)}$$

### Q40
> [!INDICATION]
> Appliquer la formule de Q8 à $Z=g(X)-m$ et injecter Q39 ; calculer l'intégrale restante.

#### Solution
D'après Q8 appliquée à $Z=g(X)-m$, puis Q39 :

$$\mathbb{E}((g(X)-m)^2)=2\int_0^{+\infty}t\,\mathbb{P}(|g(X)-m|\ge t)\,dt\le 8\int_0^{+\infty}t\,e^{-t^2/8}\,dt$$

Or $\int_0^{+\infty}t e^{-t^2/8}dt=4$, donc :

$$\boxed{\mathbb{E}((g(X)-m)^2)\le 32}$$

> [!METHODE]
> Queue sous-gaussienne $\Rightarrow$ moment d'ordre 2 borné : c'est exactement le mécanisme de la partie I.D (Q8–Q9), appliqué ici à $g(X)-m$.

### Q41
> [!INDICATION]
> Développer $g(X)^2=\|Xu\|^2=\sum_i(\sum_j\varepsilon_{ij}u_j)^2$ ; à l'espérance, quels termes croisés disparaissent (indépendance + centrage des Rademacher) ?

> [!INDICATION]
> Conclure $\mathbb{E}(g(X)^2)=k\|u\|^2=k$, puis $\mathbb{E}(g(X))\le\sqrt{\mathbb{E}(g(X)^2)}$ (Jensen).

#### Solution
On a $g(X)^2=\|Xu\|^2=\sum_{i=1}^k\left(\sum_{j=1}^d\varepsilon_{ij}u_j\right)^2$. En développant et en prenant l'espérance :

$$\mathbb{E}(g(X)^2)=\sum_{i=1}^k\sum_{j,\ell=1}^d u_ju_\ell\,\mathbb{E}(\varepsilon_{ij}\varepsilon_{i\ell})$$

Pour $j\ne\ell$, $\mathbb{E}(\varepsilon_{ij}\varepsilon_{i\ell})=\mathbb{E}(\varepsilon_{ij})\mathbb{E}(\varepsilon_{i\ell})=0$ par indépendance ; pour $j=\ell$, $\mathbb{E}(\varepsilon_{ij}^2)=1$. Donc :

$$\mathbb{E}(g(X)^2)=\sum_{i=1}^k\sum_{j=1}^d u_j^2=k\|u\|^2$$

$$\boxed{\mathbb{E}(g(X)^2)=k}$$

Par concavité de la racine carrée (Jensen), $\mathbb{E}(g(X))\le\sqrt{\mathbb{E}(g(X)^2)}$, donc :

$$\boxed{\mathbb{E}(g(X))\le\sqrt k}$$

### Q42
> [!INDICATION]
> Développer $\mathbb{E}((g(X)-m)^2)=\mathbb{E}(g(X)^2)-2m\,\mathbb{E}(g(X))+m^2$ et comparer avec $(\sqrt k-m)^2=k-2m\sqrt k+m^2$ : que donne Q41, et quel est le signe de $m$ ?

#### Solution
On développe :

$$\mathbb{E}((g(X)-m)^2)=\mathbb{E}(g(X)^2)-2m\,\mathbb{E}(g(X))+m^2=k-2m\,\mathbb{E}(g(X))+m^2$$

La médiane $m$ vérifie $m\ge 0$ (car $g\ge 0$ et $\mathbb{P}(g(X)\le m)\ge 1/2>0$ interdit $m<0$). D'après Q41, $\mathbb{E}(g(X))\le\sqrt k$, et comme $m\ge 0$, $-2m\,\mathbb{E}(g(X))\ge-2m\sqrt k$. Donc :

$$\mathbb{E}((g(X)-m)^2)\ge k-2m\sqrt k+m^2$$

$$\boxed{(\sqrt k-m)^2\le\mathbb{E}((g(X)-m)^2)}$$

> [!PIEGE]
> Le signe de $m$ compte : c'est parce que $m\ge 0$ (médiane d'une variable positive) qu'on peut remplacer $\mathbb{E}(g(X))$ par $\sqrt k$ dans l'inégalité.

**III.C — Un lemme-clé.** On pose $A_k=\frac{X}{\sqrt k}$ ; soient $\epsilon\in\,]0,1[$ et $\delta\in\,]0,1/2[$, et supposons $k\ge 160\,\frac{\ln(1/\delta)}{\epsilon^2}$.

### Q43
> [!INDICATION]
> Relier $|g(X)-\sqrt k|$ à $|g(X)-m|$ par l'inégalité triangulaire ; poser $\delta_0=|\sqrt k-m|$ et borner $\delta_0$ grâce à Q40 et Q42.

> [!INDICATION]
> Appliquer Q39 au seuil $t-\delta_0$, puis utiliser le lemme de décalage de Q11 (avec $a=4$, $b=1/8$) ; traiter à part le cas $t\le\delta_0$ (le membre de droite dépasse 1).

#### Solution
Soit $m$ une médiane de $g(X)$. D'après Q40 et Q42, $(\sqrt k-m)^2\le 32$, donc $\delta_0:=|\sqrt k-m|\le 4\sqrt2$. L'inégalité triangulaire donne $|g(X)-\sqrt k|\le|g(X)-m|+\delta_0$, donc :

$$\{|g(X)-\sqrt k|\ge t\}\subseteq\{|g(X)-m|\ge t-\delta_0\}$$

Si $t>\delta_0$, Q39 puis le lemme de décalage de Q11 (appliqué avec $a=4$, $b=1/8$ ; on a bien $b\delta_0^2\le 32/8=4=a$) donnent :

$$\mathbb{P}(|g(X)-\sqrt k|\ge t)\le 4e^{-(t-\delta_0)^2/8}\le 4e^{4}\,e^{-t^2/16}$$

Si $0<t\le\delta_0\le 4\sqrt2$, alors $4e^{4}e^{-t^2/16}\ge 4e^4 e^{-2}=4e^2>1$, et l'inégalité est triviale. Dans tous les cas :

$$\boxed{\mathbb{P}(|g(X)-\sqrt k|\ge t)\le 4e^{4}\exp\left(-\frac{t^2}{16}\right)}$$

> [!METHODE]
> Passage de la médiane à l'espérance : $|\sqrt k-m|\le\sqrt{\mathbb{E}((g(X)-m)^2)}\le\sqrt{32}$, puis on « décale » la queue sous-gaussienne (Q11). C'est un enchaînement très classique en concentration.

### Q44
> [!INDICATION]
> Remarquer que $\|A_k u\|=g(X)/\sqrt k$, donc l'événement $\{|\|A_k u\|-1|>\epsilon\}$ se réécrit avec $g(X)$ au seuil $\epsilon\sqrt k$. Appliquer Q43.

> [!INDICATION]
> Utiliser $k\ge 160\ln(1/\delta)/\epsilon^2$ pour obtenir une puissance $\delta^{10}$, et conclure $4e^4\delta^{10}<\delta$ car $\delta<1/2$ et $4e^4<1024$.

#### Solution
On a $A_k=\frac{X}{\sqrt k}$, donc $\|A_k u\|=\frac{g(X)}{\sqrt k}$ et :

$$\mathbb{P}(|\|A_k u\|-1|>\epsilon)=\mathbb{P}(|g(X)-\sqrt k|>\epsilon\sqrt k)$$

D'après Q43 :

$$\mathbb{P}(|\|A_k u\|-1|>\epsilon)\le 4e^4\exp\left(-\frac{\epsilon^2 k}{16}\right)$$

Avec $k\ge 160\frac{\ln(1/\delta)}{\epsilon^2}$, on a $\frac{\epsilon^2 k}{16}\ge 10\ln(1/\delta)$, donc :

$$\mathbb{P}(|\|A_k u\|-1|>\epsilon)\le 4e^4\,\delta^{10}$$

Comme $\delta\in\,]0,1/2[$, on a $4e^4\delta^{10}<4e^4\cdot\frac{\delta}{2^{10}}=\frac{4e^4}{1024}\,\delta<\delta$ (car $4e^4<1024$). Ainsi, pour tout vecteur unitaire $u$ de $\mathbb{R}^d$ :

$$\boxed{\mathbb{P}(|\|A_k u\|-1|>\epsilon)<\delta}$$

**III.D — Conclusion.** Soient $v_1,\dots,v_N$ des vecteurs distincts dans $\mathbb{R}^d$, et pour $i<j$ :

$$E_{ij}=\left\{(1-\epsilon)\|v_i-v_j\|\le\|A_k v_i-A_k v_j\|\le(1+\epsilon)\|v_i-v_j\|\right\}$$

### Q45
> [!INDICATION]
> Normaliser la différence $v_i-v_j$ en un vecteur unitaire $w$ (possible car $v_i\ne v_j$) ; alors $\overline{E_{ij}}$ se réécrit comme un événement sur $\|A_k w\|$. Appliquer Q44.

#### Solution
Soit $i<j$. Posons $w=\frac{v_i-v_j}{\|v_i-v_j\|}$ (vecteur unitaire car $v_i\ne v_j$). Alors $\|A_k(v_i-v_j)\|=\|v_i-v_j\|\,\|A_k w\|$, donc :

$$\overline{E_{ij}}=\left\{|\|A_k w\|-1|>\epsilon\right\}$$

D'après Q44 :

$$\boxed{\mathbb{P}(\overline{E_{ij}})<\delta}$$

### Q46
> [!INDICATION]
> Appliquer le lemme de l'union aux $\binom N2=\frac{N(N-1)}{2}$ événements $\overline{E_{ij}}$, puis passer au complémentaire.

#### Solution
Par le lemme de l'union appliqué aux $\binom N2=\frac{N(N-1)}{2}$ événements $\overline{E_{ij}}$ ($1\le i<j\le N$) :

$$\mathbb{P}\left(\bigcup_{1\le i<j\le N}\overline{E_{ij}}\right)\le\sum_{1\le i<j\le N}\mathbb{P}(\overline{E_{ij}})<\frac{N(N-1)}{2}\,\delta$$

$$\boxed{\mathbb{P}\left(\bigcap_{1\le i<j\le N}E_{ij}\right)\ge 1-\frac{N(N-1)}{2}\,\delta}$$

### Q47
> [!INDICATION]
> Choisir $\delta$ en fonction de $N$ pour que la probabilité de l'intersection soit strictement positive (viser $\ge 1/2$) ; vérifier que ce $\delta$ est dans $]0,1/2[$. Quelle condition sur $k$ en résulte ?

> [!INDICATION]
> Conclure : une réalisation de $X$ fournit une application linéaire $f(x)=A_k x$ qui est une $\epsilon$-isométrie pour tous les $v_i$ ; lire la constante $c$ (ici $c=320$).

#### Solution
Prenons $\delta=\frac{1}{N^2}$ (licite car $N\ge 2$ donne $\delta\le 1/4<1/2$). La condition de Q44 devient :

$$k\ge 160\,\frac{\ln(N^2)}{\epsilon^2}=320\,\frac{\ln N}{\epsilon^2}$$

et Q46 donne $\mathbb{P}(\bigcap E_{ij})\ge 1-\frac{N(N-1)}{2N^2}\ge 1-\frac12=\frac12>0$. Il existe donc au moins une réalisation de la matrice aléatoire $X$ telle que tous les $E_{ij}$ soient réalisés : l'application linéaire $f:\mathbb{R}^d\to\mathbb{R}^k$ définie par $f(x)=A_k x=\frac{1}{\sqrt k}Xx$ vérifie, pour tout $(i,j)\in\llbracket1,N\rrbracket^2$ (l'expression est symétrique en $i,j$) :

$$(1-\epsilon)\|v_i-v_j\|\le\|f(v_i)-f(v_j)\|\le(1+\epsilon)\|v_i-v_j\|$$

Ainsi $f$ est une $\epsilon$-isométrie pour $v_1,\dots,v_N$, avec $k\ge c\,\frac{\ln N}{\epsilon^2}$ et $c=320$ (constante absolue) :

$$\boxed{\text{Il suffit que } k\ge c\,\frac{\ln N}{\epsilon^2}\ (\text{ex. } c=320)\text{ pour qu'il existe une }\epsilon\text{-isométrie } f:\mathbb{R}^d\to\mathbb{R}^k}$$

C'est le théorème de Johnson-Lindenstrauss.

> [!METHODE]
> Schéma général de la preuve de Johnson-Lindenstrauss : (1) concentration d'une norme aléatoire $g(X)$ autour de $\sqrt k$ (Talagrand + médiane) ; (2) lemme clé pour un vecteur unitaire fixé ; (3) union bound sur les $\binom N2$ paires de points. La dimension $k$ gagnée est logarithmique en $N$.

## Bilan

**Méthodes à retenir** :

- **Géométrie euclidienne** : loi du parallélogramme (Q1) → stricte convexité de la norme → unicité de la projection sur un convexe fermé (Q2, Q4) ; existence par compacité en dimension finie (Q3).
- **Inégalités d'espérance** : Young par concavité du log (Q5), Hölder par normalisation + Young ponctuelle (Q6), formule des espérances totales (Q7). Hölder sert à « séparer » un produit d'exponentielles (Q26).
- **Queue sous-gaussienne** : formule $\mathbb{E}(X^2)=2\int_0^{+\infty}t\,\mathbb{P}(|X|\ge t)dt$ (Q8), d'où $\mathbb{E}(X^2)\le a/b$ (Q9) ; stabilité par translation via le lemme de décalage (Q10–Q13), réutilisé en Q43.
- **Talagrand (partie II)** : récurrence sur la dimension avec coupe par les hyperplans $H_{\pm1}$ (Q19–Q21), inégalité géométrique $d(X,C)^2\le 4\lambda^2+(1-\lambda)d(X',C_{\varepsilon_n})^2+\lambda d(X',C_{-\varepsilon_n})^2$ (Q22–Q23), espérances conditionnelles + Hölder (Q24–Q28), optimisation $\lambda=1-p_-/p_+$ (Q29), étude de fonction (Q30–Q31), conclusion (Q32) ; Markov exponentielle pour la forme de queue (Q33).
- **Johnson-Lindenstrauss (partie III)** : Talagrand appliquée aux sous-niveaux de $g(M)=\|Mu\|$ (Q34–Q37) ; médiane comme point de concentration : $\mathbb{P}(|g(X)-m|\ge t)\le 4e^{-t^2/8}$ (Q38–Q39), moment $\mathbb{E}((g(X)-m)^2)\le 32$ (Q40) ; avec $\mathbb{E}(g(X)^2)=k$ (Q41) et $(\sqrt k-m)^2\le 32$ (Q42), concentration autour de $\sqrt k$ (Q43) ; lemme clé sur $A_k=X/\sqrt k$ (Q44) ; union bound sur les paires (Q45–Q46) et choix $\delta=1/N^2$ (Q47) : $k\ge 320\ln N/\epsilon^2$ suffit.

**Pré-requis à revoir** : projection sur un convexe fermé en dimension finie, inégalité de Hölder, espérance conditionnelle et formule des espérances totales, variables de Rademacher et indépendance, inégalité de Markov, médiane et fonction de répartition, norme de Frobenius sur les matrices.

**Questions classiques transposables à d'autres sujets** : Q1–Q4 (projection, stricte convexité), Q5–Q6 (Young, Hölder), Q7 (espérances totales), Q8–Q9 (queue → moment), Q11 (décalage sous-gaussien), Q22–Q23 (inégalité géométrique de la récurrence), Q30 (étude de fonction logarithmique), Q33 (Markov exponentielle), Q38–Q40 (médiane et concentration), Q43–Q44 (lemme clé JL), Q46–Q47 (union bound et conclusion).

**Repères numériques du sujet** : $\mathbb{E}(X^2)\le a/b$ (Q9) ; $2^{-n}\cdot 2^n=1$ (Q17) ; $\mathbb{E}(e^{d(X,u)^2/8})=\left(\frac{1+e^{1/2}}{2}\right)^n\le 2^n$ (Q16) ; $\mathbb{E}((g(X)-m)^2)\le 32$ (Q40) ; $\mathbb{E}(g(X)^2)=k$ (Q41) ; constantes de concentration $e^{-t^2/8}$ (Q33, Q39) et $4e^4 e^{-t^2/16}$ (Q43) ; seuil $k\ge 160\ln(1/\delta)/\epsilon^2$ (Q44) ; constante finale $c=320$ (Q47).
