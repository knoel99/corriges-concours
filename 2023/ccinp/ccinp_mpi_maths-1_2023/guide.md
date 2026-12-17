# CCINP MPI — Mathématiques 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux exercices et un problème, 24 questions. **Exercice I** : la norme « somme des valeurs absolues par ligne » $N(A)$ et la norme subordonnée $|||A|||=\sup_{\|X\|_\infty=1}\|AX\|_\infty$ ; on montre qu'elles coïncident. **Exercice II** : point critique et extremum local de $f(x,y)=x^2-2xy+2y^2+e^{-x}$ via la hessienne. **Problème** : évaluation de $I(\alpha)=\int_0^1\frac{x^{\alpha-1}}{1+x}dx$ par une série (convergence dominée), lien avec la fonction Gamma via $f_\alpha$, formule des compléments $\Gamma(\alpha)\Gamma(1-\alpha)=\pi/\sin(\pi\alpha)$ et intégrale de Gauss $\sqrt\pi/2$. Questions les plus accessibles : Q1–Q5, Q6–Q10, Q15, Q24. Durée : environ 40 min par exercice, le reste pour le problème.

---

# EXERCICE I — Norme matricielle $N$ et norme subordonnée $|||A|||$

### Q1

> [!INDICATION]
> Vérifier les trois axiomes. Pour l'inégalité triangulaire, appliquer d'abord l'inégalité triangulaire scalaire dans chaque somme de ligne, puis majorer chaque somme par la norme de la ligne, puis passer au max.

> [!METHODE]
> Une norme est la donnée de trois propriétés : séparation ($N(A)=0\Rightarrow A=0$), homogénéité, inégalité triangulaire. Le passage au max se fait en dernier, sur des inégalités vraies pour chaque $i$.

#### Solution

- Séparation : $N(A)=0$ entraîne $\sum_j|a_{ij}|=0$ pour tout $i$, donc $A=0$.
- Homogénéité : $N(\lambda A)=|\lambda|N(A)$.
- Inégalité triangulaire : pour chaque $i$, $\sum_j|a_{ij}+b_{ij}|\le\sum_j|a_{ij}|+\sum_j|b_{ij}|\le N(A)+N(B)$, puis max sur $i$.

$N$ est une norme sur $\mathcal M_n(\mathbb R)$.

### Q2

> [!INDICATION]
> Majorer chaque composante $(AX)_i$ en faisant sortir $|x_j|\le\|X\|_\infty=1$. Ne pas oublier de justifier que l'ensemble dont on prend le sup est non vide et majoré.

> [!PIEGE]
> L'existence de la borne supérieure exige un ensemble **non vide** et **majoré** : beaucoup de copies oublient de le signaler (ici $S\neq\varnothing$ et le max est majoré par $N(A)$).

#### Solution

$|(AX)_i|\le\sum_j|a_{ij}||x_j|\le N(A)\|X\|_\infty=N(A)$ pour $X\in S$. L'ensemble $\{\|AX\|_\infty : X\in S\}$ est non vide ($X=(1,0,\dots,0)\in S$) et majoré par $N(A)$ : le sup existe.

### Q3

> [!INDICATION]
> Se ramener à la sphère unité en renormalisant : $Y=X/\|X\|_\infty$. Le cas $X=0$ est trivial.

> [!METHODE]
> Toute inégalité valable sur la sphère unité $S$ se transporte à tout vecteur non nul par homogénéité : c'est le passage « sup » → « norme subordonnée » de Q2 vers Q3.

#### Solution

$AX=\|X\|_\infty AY$ avec $Y\in S$, donc $\|AX\|_\infty=\|X\|_\infty\|AY\|_\infty\le|||A|||\,\|X\|_\infty$.

### Q4

> [!INDICATION]
> Q2 donne $|||A|||\le N(A)$. Pour la réciproque, choisir $X\in S$ qui « aligne » la ligne $i_0$ réalisant le max : $x_j=\operatorname{sgn}(a_{i_0j})$.

> [!PIEGE]
> Attention aux valeurs absolues : on veut $x_ja_{i_0j}=|a_{i_0j}|$, d'où le choix du signe. Si $a_{i_0j}=0$, la valeur de $x_j$ importe peu (prendre $1$).

#### Solution

Avec ce choix, $(AX)_{i_0}=\sum_j|a_{i_0j}|=N(A)$, donc $|||A|||\ge N(A)$. Conclusion : $|||A|||=N(A)$.

### Q5

> [!INDICATION]
> Calculer les trois sommes de valeurs absolues par ligne et conclure avec Q4.

> [!PIEGE]
> Ne pas inverser lignes et colonnes : $N(A)$ est un max sur les **lignes** de sommes de valeurs absolues.

#### Solution

Ligne 1 : $3$ ; ligne 2 : $8$ ; ligne 3 : $6$. Donc $N(A)=8$ et $|||A|||=8$.

---

# EXERCICE II — Fonction de deux variables

$f(x,y)=x^2-2xy+2y^2+e^{-x}$.

### Q6

> [!INDICATION]
> Étudier $g(x)=e^{-x}-x$ : stricte monotonie, signe aux bornes de $[0,1]$, théorème des valeurs intermédiaires.

> [!METHODE]
> Pour l'unicité d'une solution, la stricte monotonie est l'outil standard ; calculer explicitement les images de $0$ et $1$ avant de conclure.

#### Solution

$g'(x)=-e^{-x}-1<0$, $g(0)=1>0$, $g(1)=e^{-1}-1<0$ : unique solution $x_0\in\,]0,1[$ de $e^{-x}=x$.

### Q7

> [!INDICATION]
> Annuler les deux dérivées partielles ; $\partial_y f=0$ donne $y=x/2$, et il reste $x=e^{-x}$, à rapprocher de Q6.

> [!METHODE]
> On résout le système « dérivées partielles nulles » en commençant par l'équation la plus simple ($\partial_y f=0$), puis on substitue.

#### Solution

$\partial_x f=2x-2y-e^{-x}$, $\partial_y f=-2x+4y$. Point critique : $y=x/2$ et $x=e^{-x}$, soit $x=x_0$, $y_0=x_0/2$. Unique point critique $(x_0,x_0/2)$.

### Q8

> [!INDICATION]
> Hessienne $H=\begin{pmatrix}2+e^{-x}&-2\\-2&4\end{pmatrix}$ ; signe du déterminant et de la première valeur propre (ou critère de Sylvester) au point critique.

> [!PIEGE]
> Conclure proprement : hessienne définie positive $\Leftrightarrow$ minimum local strict. Le déterminant seul ne suffit pas, il faut aussi le signe de $\partial_x^2 f$.

#### Solution

En $(x_0,y_0)$ : $\det H=4+4e^{-x_0}>0$ et $2+e^{-x_0}>0$ : hessienne définie positive, donc **minimum local strict**.

---

# PROBLÈME — Intégrale $I(\alpha)$, série, Gamma, formule des compléments

## Partie I — Calcul d'une intégrale à l'aide d'une série

### Q9

> [!INDICATION]
> Équivalents aux deux bornes : en $0$ et en $+\infty$, comparer à des intégrales de Riemann.

> [!METHODE]
> Intégrabilité de Riemann : $x^\beta$ intégrable au voisinage de $0$ ssi $\beta>-1$, au voisinage de $+\infty$ ssi $\beta<-1$.

#### Solution

En $0$ : $\frac{x^{\alpha-1}}{1+x}\sim x^{\alpha-1}$, intégrable car $\alpha-1>-1$. En $+\infty$ : $\sim x^{\alpha-2}$, intégrable car $\alpha-2<-1$.

### Q10

> [!INDICATION]
> Changement de variable $x=1/t$ dans $J(\alpha)$.

> [!METHODE]
> Ce changement échange les deux bornes $1$ et $+\infty$ avec $1$ et $0$, et fait apparaître $t^{-\alpha}=t^{(1-\alpha)-1}$ : c'est le cœur de la symétrie $J(\alpha)=I(1-\alpha)$.

#### Solution

$J(\alpha)=\int_0^1\frac{t^{-\alpha}}{1+t}\,dt=I(1-\alpha)$.

### Q11

> [!INDICATION]
> Série géométrique pour $\frac{1}{1+x}$. Pour la convergence uniforme, minorer le sup du reste : utiliser le critère spécial des séries alternées (le reste est majoré par le premier terme omis).

> [!PIEGE]
> L'énoncé oriente vers la réponse « non » : le sup du reste sur $]0,1[$ vaut $1$ (passage à la limite $x\to1^-$), il ne tend pas vers $0$. Ne pas perdre de temps à tenter de montrer la convergence uniforme.

#### Solution

$\frac{x^{\alpha-1}}{1+x}=\sum(-1)^nx^{n+\alpha-1}$ sur $]0,1[$. Le reste vérifie $|R_n(x)|\le x^{n+\alpha}$, de sup $1$ sur $]0,1[$ : **pas de convergence uniforme** sur $]0,1[$ (mais oui sur tout $[0,a]$, $a<1$).

### Q12

> [!INDICATION]
> Théorème de convergence dominée sur $]0,1[$ : majorer $|S_n(x)|$ par le premier terme $x^{\alpha-1}$ (série alternée à termes décroissants), intégrable car $\alpha>0$. Puis intégrer terme à terme les polynômes.

> [!PIEGE]
> L'hypothèse de domination doit être vérifiée avec une fonction **intégrable** et indépendante de $n$ : ici $x^{\alpha-1}$ convient précisément parce que $\alpha>0$.

#### Solution

$|S_n(x)|\le x^{\alpha-1}$ intégrable ; par convergence dominée, $I(\alpha)=\sum_{n=0}^{+\infty}\frac{(-1)^n}{n+\alpha}$.

### Q13

> [!INDICATION]
> Exprimer $J(\alpha)=I(1-\alpha)$ avec la série de Q12, réindexer pour faire apparaître des termes en $n-\alpha$, puis sommer terme à terme avec $I(\alpha)$.

> [!METHODE]
> Le réindexage $n\mapsto n-1$ transforme $\frac{(-1)^n}{n+1-\alpha}$ en $-\frac{(-1)^n}{n-\alpha}$ ; le regroupement avec $\frac{(-1)^n}{n+\alpha}$ fait apparaître $\frac{2\alpha}{\alpha^2-n^2}$.

#### Solution

$I(\alpha)+J(\alpha)=\frac1\alpha+\sum_{n=1}^{+\infty}(-1)^n\left(\frac{1}{n+\alpha}-\frac{1}{n-\alpha}\right)=\frac1\alpha+\sum_{n=1}^{+\infty}\frac{2\alpha(-1)^n}{\alpha^2-n^2}$.

### Q14

> [!INDICATION]
> Évaluer la formule admise en $x=0$ (tous les cosinus valent 1) et reconnaître la série de Q13.

> [!METHODE]
> C'est l'évaluation en $x=0$ qui fait apparaître la série de Q13 ; en $x=1$ on aurait des $\cos n$ inexploitables. Comme $\sin(\pi\alpha)\neq0$ sur $]0,1[$, on peut diviser.

#### Solution

$1=\frac{\sin(\pi\alpha)}{\pi}(I(\alpha)+J(\alpha))$, d'où $\int_0^{+\infty}\frac{x^{\alpha-1}}{1+x}dx=\frac{\pi}{\sin(\pi\alpha)}$.

## Partie II — Lien avec la fonction Gamma

### Q15

> [!INDICATION]
> Équivalents en $0$ ($t^{x-1}$) et en $+\infty$ (exponentielle qui domine toute puissance).

> [!PIEGE]
> En $0$, ne pas croire que $t^{x-1}e^{-t}$ tend vers $0$ : c'est l'exposant $x-1>-1$ qui sauve l'intégrabilité.

#### Solution

$x-1>-1$ en $0$, et $t^{x-1}e^{-t}=O(e^{-t/2})$ en $+\infty$ : $\Gamma$ bien définie sur $]0,+\infty[$.

### Q16

> [!INDICATION]
> Domination indépendante de $x\ge0$ par $\frac{t^{\alpha-1}}{1+t}$ (intégrable d'après Q9) ; conclure par convergence dominée pour la continuité.

> [!METHODE]
> La domination par une fonction indépendante de $x$ sur $[0,+\infty[$ permet à la fois de définir $f_\alpha$ et de montrer sa continuité par convergence dominée.

#### Solution

$\left|\frac{t^{\alpha-1}}{1+t}e^{-xt}\right|\le\frac{t^{\alpha-1}}{1+t}$ intégrable sur $]0,+\infty[$ : $f_\alpha$ bien définie et continue sur $[0,+\infty[$.

### Q17

> [!INDICATION]
> Dériver sous le signe somme sur tout $[a,b]\subset\,]0,+\infty[$ ; dominer la dérivée partielle par $\frac{t^{\alpha}}{1+t}e^{-at}$.

> [!PIEGE]
> Ne pas dominer par $\frac{t^\alpha}{1+t}$ seule : elle n'est pas intégrable en $+\infty$ (équivalent à $t^{\alpha-1}$). C'est le facteur $e^{-at}$, avec $a>0$, qui rend la domination intégrable.

#### Solution

$f_\alpha'(x)=-\int_0^{+\infty}\frac{t^{\alpha}}{1+t}e^{-xt}\,dt$ ; $f_\alpha$ est $C^1$ sur $]0,+\infty[$.

### Q18

> [!INDICATION]
> Convergence dominée quand $x\to+\infty$ : domination par $\frac{t^{\alpha-1}}{1+t}$, convergence simple vers $0$.

> [!PIEGE]
> On ne peut pas utiliser ici la continuité de $f_\alpha$ pour intervertir limite et intégrale (la limite est en $+\infty$, hors du domaine compact) : c'est la convergence dominée qui s'applique.

#### Solution

$\lim_{x\to+\infty}f_\alpha(x)=0$.

### Q19

> [!INDICATION]
> Mêmes équivalents qu'en Q15 avec $\alpha$ à la place de $x-1$. La limite demandée est le reste d'une intégrale convergente.

> [!METHODE]
> Si $\int_0^{+\infty}g$ converge, alors $\int_x^{+\infty}g\to0$ quand $x\to+\infty$ : écrire $\int_x^{+\infty}g=\int_0^{+\infty}g-\int_0^x g$.

#### Solution

$t^\alpha e^{-t}$ intégrable sur $]0,+\infty[$ ; $\lim_{x\to+\infty}\int_x^{+\infty}t^\alpha e^{-t}dt=0$.

## Partie III — Vers la formule des compléments

### Q20

> [!INDICATION]
> Calculer $f_\alpha-f_\alpha'$ avec Q17 : la somme $\frac{t^{\alpha-1}+t^\alpha}{1+t}$ se simplifie en $t^{\alpha-1}$. Reconnaître $\Gamma(\alpha)/x^\alpha$ par le changement $u=xt$.

> [!METHODE]
> L'astuce $\frac{t^{\alpha-1}+t^\alpha}{1+t}=t^{\alpha-1}$ fait disparaître le dénominateur $1+t$ : c'est elle qui prépare le lien avec $\Gamma$.

#### Solution

$f_\alpha(x)-f_\alpha'(x)=\int_0^{+\infty}t^{\alpha-1}e^{-xt}dt=\frac{\Gamma(\alpha)}{x^\alpha}$.

### Q21

> [!INDICATION]
> Dériver $g_\alpha$ (produit + théorème fondamental) pour vérifier l'ED. Pour $f_\alpha=g_\alpha$ : poser $h=f_\alpha-g_\alpha$, résoudre $h-h'=0$, et utiliser les limites en $+\infty$ (Q18 et une majoration de $g_\alpha$ par $\Gamma(\alpha)/x^\alpha$).

> [!PIEGE]
> Une limite en $+\infty$ n'est pas une condition initiale : on ne peut pas invoquer un théorème d'unicité de Cauchy. On résout $h-h'=0$ (solutions $Ce^x$), puis la limite en $+\infty$ fixe la constante.

#### Solution

$g_\alpha-g_\alpha'=\Gamma(\alpha)/x^\alpha$. $h=Ce^x$ et $h\to0$ en $+\infty$ (car $0\le g_\alpha(x)\le\Gamma(\alpha)/x^\alpha\to0$), donc $C=0$ : $f_\alpha=g_\alpha$.

### Q22

> [!INDICATION]
> Faire tendre $x\to0^+$ dans $f_\alpha=g_\alpha$ : à gauche la continuité de $f_\alpha$ en $0$ donne $I(\alpha)+J(\alpha)$ ; à droite, $\Gamma(\alpha)\Gamma(1-\alpha)$.

> [!METHODE]
> La continuité en $0$ (Q16) justifie $f_\alpha(0)=\int_0^{+\infty}\frac{t^{\alpha-1}}{1+t}dt$ ; à droite, $\int_x^{+\infty}t^{-\alpha}e^{-t}dt\to\Gamma(1-\alpha)$ car $1-\alpha>0$.

#### Solution

$\int_0^{+\infty}\frac{t^{\alpha-1}}{1+t}dt=\Gamma(\alpha)\int_0^{+\infty}\frac{e^{-t}}{t^\alpha}dt=\Gamma(\alpha)\Gamma(1-\alpha)$.

### Q23

> [!INDICATION]
> Combiner Q22 et Q14.

> [!METHODE]
> Q22 exprime $\Gamma(\alpha)\Gamma(1-\alpha)$ comme l'intégrale $\int_0^{+\infty}\frac{t^{\alpha-1}}{1+t}dt$, que Q14 a justement évaluée.

#### Solution

$\Gamma(\alpha)\Gamma(1-\alpha)=\frac{\pi}{\sin(\pi\alpha)}$.

### Q24

> [!INDICATION]
> Appliquer Q23 à $\alpha=1/2$, puis le changement $t=u^2$ dans $\Gamma(1/2)$.

> [!METHODE]
> $\Gamma(1/2)=\int_0^{+\infty}t^{-1/2}e^{-t}dt=2\int_0^{+\infty}e^{-u^2}du$ par $t=u^2$ ; comme $\Gamma(1/2)>0$, on prend la racine positive.

#### Solution

$\Gamma(1/2)=\sqrt\pi$ et $\int_0^{+\infty}e^{-t^2}dt=\frac12\Gamma(1/2)=\frac{\sqrt\pi}{2}$.

---

## Bilan

- Exercice I : la norme subordonnée à $\|\cdot\|_\infty$ coïncide avec la norme « max des sommes de valeurs absolues par ligne » (Q4), ce qui justifie le calcul direct de Q5.
- Exercice II : unique point critique $(x_0,x_0/2)$ où $x_0$ est l'unique solution de $e^{-x}=x$ ; hessienne définie positive, donc minimum local strict.
- Problème : $I(\alpha)=\sum\frac{(-1)^n}{n+\alpha}$ par convergence dominée, $\int_0^{+\infty}\frac{x^{\alpha-1}}{1+x}dx=\frac{\pi}{\sin(\pi\alpha)}$, puis via $f_\alpha=g_\alpha$ la formule des compléments $\Gamma(\alpha)\Gamma(1-\alpha)=\frac{\pi}{\sin(\pi\alpha)}$ et $\int_0^{+\infty}e^{-t^2}dt=\frac{\sqrt\pi}{2}$.
- Pièges relevés par le jury : justifier le caractère non vide/majoré du sup (Q2), domination intégrable dans la convergence dominée (Q12, Q16–Q17), limite en $+\infty$ de $g_\alpha$ (Q21).
- Formules à retenir : $|||A|||=N(A)$ (Q4) ; $I(\alpha)=\sum\frac{(-1)^n}{n+\alpha}$ (Q12) ; $\int_0^{+\infty}\frac{x^{\alpha-1}}{1+x}dx=\frac{\pi}{\sin(\pi\alpha)}$ (Q14) ; $f_\alpha-f_\alpha'=\frac{\Gamma(\alpha)}{x^\alpha}$ (Q20) ; $\Gamma(\alpha)\Gamma(1-\alpha)=\frac{\pi}{\sin(\pi\alpha)}$ (Q23) ; $\int_0^{+\infty}e^{-t^2}dt=\frac{\sqrt\pi}{2}$ (Q24).
- Conseils de rédaction du jury : citer tous les théorèmes utilisés (convergence dominée, dérivation sous le signe somme, TVI), rappeler les hypothèses au moment où elles servent, et souligner/encadrer les résultats.
