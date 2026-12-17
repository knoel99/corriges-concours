# BEL BL — Mathématiques (oral, tronc commun) — 18 juin, planche 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0823bf191dc9aaf3357d0f2c7cf7a77221464166#diff-2a69d6255e77fdf113cf18e8768cdbee2541744fc2a406224a223cae6737f3a2) |

## Présentation du sujet

Épreuve orale de mathématiques du concours 2024 d'entrée à l'ENS Paris, voie B/L, planche 1 du mardi 18 juin 2024. Le candidat traite **les deux exercices** et les présente tous deux, dans l'ordre de son choix : 90 minutes de préparation, puis une interrogation d'environ 30 minutes (présentation des résultats sans intervention du jury, interrompue au bout de 15 minutes, puis échange avec le jury).

- **Exercice 1 — Analyse** : étude de $F(x) = \int_0^x \frac{dt}{\sqrt{1+t^4}}$ sur $[0,+\infty[$.

  Dérivabilité et monotonie sans calculer $F$ (Q1), majoration par $F(1)+1$ et limite finie $\ell$ en $+\infty$ (Q2), valeur $\ell = 2F(1)$ (Q3).

  On encadre ensuite $F(1)$ par les sommes de Riemann $s_n$ et $S_n$ de $f(t) = 1/\sqrt{1+t^4}$ sur $[0,1]$ (Q4, Q5).
- **Exercice 2 — Algèbre linéaire et probabilités** : la matrice colonne $X={}^t(X_1,\dots,X_n)$ est formée de variables aléatoires réelles indépendantes, d'espérance nulle et de variance $\sigma^2$.

  $P$ est la matrice, dans la base canonique de $\mathbb{R}^n$, de la projection orthogonale sur un sous-espace $H$ de dimension $k$.

  On calcule $E[(PX)_i]$ (Q6), $E[\|X\|^2]$ (Q7), on vérifie ${}^tP = P = P^2$ et $\operatorname{tr}(P) = k$ (Q8).

  On établit $\|PX\|^2 = {}^tX P X$ et $E[\|PX\|^2]$ (Q9), puis $E[\|(I-P)X\|^2]$ par Pythagore (Q10).

**Notions mobilisées** : théorème fondamental de l'analyse, comparaison d'intégrales, changement de variable, limite monotone, sommes de Riemann (sommes de Darboux d'une fonction monotone) ; linéarité de l'espérance, variance, indépendance, matrice d'une projection orthogonale dans une base orthonormée, trace, identité de Pythagore.

## Exercice 1 — Fonction $F$ et sommes de Riemann

### Q1 — Exercice 1.(1) : dérivabilité et monotonie de $F$

#### Solution

Posons $f(t) = \frac{1}{\sqrt{1+t^4}}$. La fonction $f$ est continue et strictement positive sur $[0,+\infty[$. D'après le théorème fondamental de l'analyse, $F$ est de classe $C^1$ sur $[0,+\infty[$. En zéro, la dérivée s'entend à droite. On a

$$F'(x) = f(x) = \frac{1}{\sqrt{1+x^4}}$$

Comme $F'(x) > 0$ pour tout $x \ge 0$, on conclut :

$$\boxed{F \text{ est dérivable sur } [0,+\infty[ \text{ et strictement croissante}}$$

### Q2 — Exercice 1.(2) : majoration par $F(1)+1$, limite en $+\infty$

#### Solution

Pour $t \ge 1$, on a $1+t^4 \ge t^4$, donc :

$$f(t) \le \frac{1}{t^2}$$

Soit $x \ge 1$. En coupant l'intégrale en 1 :

$$F(x) = F(1) + \int_1^x f(t)\,dt \le F(1) + \int_1^x \frac{dt}{t^2}$$

Or :

$$\begin{aligned}
\int_1^x \frac{dt}{t^2} &= \left[-\frac{1}{t}\right]_1^x \\
&= 1 - \frac{1}{x} \le 1.
\end{aligned}$$

Donc $F(x) \le F(1)+1$ pour tout $x \ge 1$. Pour $0 \le x \le 1$, la croissance de $F$ (Q1) donne $F(x) \le F(1) \le F(1)+1$.

Ainsi, $F$ est majorée par $F(1)+1$ sur $[0,+\infty[$. Étant croissante et majorée, $F$ admet une limite finie en $+\infty$ :

$$\boxed{\ell = \lim_{x\to+\infty} F(x) \in \mathbb{R}}$$

avec $\ell \le F(1)+1$.

### Q3 — Exercice 1.(3) : $\ell = 2F(1)$

#### Solution

Pour $x>1$, écrivons

$$F(x)-F(1)=\int_1^x f(t)\,dt.$$

Sur ce segment, posons $t = \frac{1}{u}$, donc $dt = -\frac{du}{u^2}$. Pour $u > 0$,

$$\sqrt{1+t^4} = \sqrt{1+\frac{1}{u^4}} = \frac{\sqrt{1+u^4}}{u^2}$$

d'où :

$$\frac{dt}{\sqrt{1+t^4}} = -\frac{du}{\sqrt{1+u^4}}$$

Quand $t$ va de $1$ à $x$, $u$ décroît de $1$ à $1/x$. Le signe moins permet d'inverser les bornes.

$$\begin{aligned}
F(x)-F(1) &= \int_{1/x}^1 \frac{du}{\sqrt{1+u^4}} \\
           &= F(1)-F(1/x).
\end{aligned}$$

Quand $x\to+\infty$, la continuité de $F$ en zéro donne $F(1/x)\to F(0)=0$. On obtient donc $\ell-F(1)=F(1)$.

$$\boxed{\ell = F(1) + F(1) = 2F(1)}$$

### Q4 — Exercice 1.(4a) : encadrement $s_n \le F(1) \le S_n$

#### Solution

$f$ est dérivable sur $]0,+\infty[$ et :

$$f'(t) = -\frac{2t^3}{(1+t^4)^{3/2}} < 0 \quad (t > 0)$$

La fonction $f$ est donc strictement décroissante sur $[0,+\infty[$. Pour $k \in \{1,\dots,n\}$ et $t \in \left[\frac{k-1}{n},\frac{k}{n}\right]$ :

$$f\left(\frac{k}{n}\right) \le f(t) \le f\left(\frac{k-1}{n}\right)$$

En intégrant sur cet intervalle, de longueur $\frac{1}{n}$ :

$$\frac{1}{n}\,f\left(\frac{k}{n}\right) \le \int_{(k-1)/n}^{k/n} f(t)\,dt \le \frac{1}{n}\,f\left(\frac{k-1}{n}\right)$$

En sommant pour $k = 1,\dots,n$ : le terme central vaut $\int_0^1 f(t)\,dt = F(1)$, la somme de gauche vaut $s_n$ et celle de droite $S_n$. D'où :

$$\boxed{s_n \le F(1) \le S_n}$$

### Q5 — Exercice 1.(4b) : amplitude $S_n - s_n$

#### Solution

Les deux sommes ne diffèrent que par leurs termes extrêmes :

$$\begin{aligned}
S_n-s_n &= \frac{1}{n}\left(\sum_{k=0}^{n-1} f\left(\frac{k}{n}\right) - \sum_{k=1}^{n} f\left(\frac{k}{n}\right)\right) \\
        &= \frac{f(0)-f(1)}{n}.
\end{aligned}$$

Comme $f(0) = 1$ et $f(1) = \frac{1}{\sqrt{2}}$ :

$$\boxed{S_n - s_n = \frac{1}{n}\left(1 - \frac{1}{\sqrt{2}}\right)}$$

## Exercice 2 — Projection orthogonale et espérances

$X$ désigne la matrice colonne :

$$X = \begin{pmatrix} X_1 \\ \vdots \\ X_n \end{pmatrix}$$

### Q6 — Exercice 2.(1) : $E[(PX)_i]$

#### Solution

Pour $i \in \{1,\dots,n\}$ :

$$(PX)_i = \sum_{j=1}^n P_{ij} X_j$$

Par linéarité de l'espérance, et comme $E[X_j] = 0$ pour tout $j$ :

$$E[(PX)_i] = \sum_{j=1}^n P_{ij}\,E[X_j]$$

$$\boxed{E[(PX)_i] = 0}$$

### Q7 — Exercice 2.(2) : $E[\|X\|^2]$

#### Solution

On a $\|X\|^2 = \sum_{i=1}^n X_i^2$, et pour tout $i$ :

$$E[X_i^2] = \operatorname{Var}(X_i) + E[X_i]^2 = \sigma^2$$

Par linéarité de l'espérance :

$$\boxed{\begin{aligned}
E[\|X\|^2] &= \sum_{i=1}^n E[X_i^2] \\
           &= n\sigma^2.
\end{aligned}}$$

### Q8 — Exercice 2.(3a) : ${}^tP = P = P^2$, trace de $P$

#### Solution

Soit $(u_1,\dots,u_k)$ une base orthonormée de $H$. Notons $U$ la matrice dont les colonnes sont ces vecteurs. Leur orthonormalité donne ${}^tU U=I_k$.

Pour tout $x\in\mathbb R^n$, la formule de projection orthogonale donne

$$\begin{aligned}
Px &= \sum_{j=1}^k \langle u_j,x\rangle u_j \\
   &= U\,{}^tU x.
\end{aligned}$$

Ainsi $P=U\,{}^tU$, d'où

$$\begin{aligned}
{}^tP &= U\,{}^tU = P,\\
P^2 &= U({}^tU U){}^tU = P.
\end{aligned}$$

La trace d'un produit est inchangée quand on permute les deux facteurs. On obtient donc $\operatorname{tr}(P)=\operatorname{tr}({}^tU U)=\operatorname{tr}(I_k)$, y compris lorsque $k=n$.

$$\boxed{\operatorname{tr}(P) = k}$$

### Q9 — Exercice 2.(3b) : $\|PX\|^2 = {}^tX P X$ et $E[\|PX\|^2]$

#### Solution

Par définition de la norme euclidienne d'une matrice colonne :

$$\|PX\|^2 = {}^t(PX)\,(PX) = {}^tX\,{}^tP\,P\,X$$

Avec ${}^tP = P$ et $P^2 = P$ (Q8) :

$$\boxed{\|PX\|^2 = {}^tX P X}$$

On développe le produit matriciel, puis on applique la linéarité de l'espérance.

$$\begin{aligned}
{}^tX P X &= \sum_{i=1}^n \sum_{j=1}^n P_{ij} X_i X_j, \\
E[\|PX\|^2] &= \sum_{i=1}^n \sum_{j=1}^n P_{ij}\,E[X_i X_j].
\end{aligned}$$

Pour $i \ne j$, l'indépendance donne $E[X_iX_j] = E[X_i]E[X_j] = 0$ ; pour $i = j$, $E[X_i^2] = \sigma^2$ (Q7). Il reste :

$$\begin{aligned}
E[\|PX\|^2] &= \sigma^2 \sum_{i=1}^n P_{ii} \\
            &= \sigma^2 \operatorname{tr}(P).
\end{aligned}$$

$$\boxed{E[\|PX\|^2] = k\sigma^2}$$

### Q10 — Exercice 2.(3c) : $E[\|(I-P)X\|^2]$

#### Solution

On écrit $X = PX + (I-P)X$, avec $PX \in H$ et $(I-P)X \in H^\perp$, car :

$${}^tP(I-P) = P - P^2 = 0$$

Les deux vecteurs $PX$ et $(I-P)X$ sont donc orthogonaux, et le théorème de Pythagore donne :

$$\|X\|^2 = \|PX\|^2 + \|(I-P)X\|^2$$

Par linéarité de l'espérance, avec Q7 et Q9 :

$$E[\|(I-P)X\|^2] = E[\|X\|^2] - E[\|PX\|^2] = n\sigma^2 - k\sigma^2$$

$$\boxed{E[\|(I-P)X\|^2] = (n-k)\sigma^2}$$

## Bilan

- **Exercice 1** : pour étudier $F(x) = \int_0^x f$ sans la calculer, on dérive (théorème fondamental : $F' = f > 0$, donc $F$ strictement croissante).

  On majore $f$ par une fonction intégrable en $+\infty$ ($f(t) \le 1/t^2$ pour $t \ge 1$), ce qui majore $F$ par $F(1)+1$.

  La croissance de $F$ donne alors l'existence de la limite finie $\ell$.

  Le changement de variable $t = 1/u$ échange $]0,1]$ et $[1,+\infty[$. Comme $\frac{dt}{\sqrt{1+t^4}} = -\frac{du}{\sqrt{1+u^4}}$, on obtient $\ell = 2F(1)$.

  Enfin, $f$ étant décroissante, $s_n$ et $S_n$ sont les sommes de Darboux inférieure et supérieure sur $[0,1]$ : $s_n \le F(1) \le S_n$, d'amplitude $S_n - s_n = \frac{f(0)-f(1)}{n} = \frac{1}{n}\left(1-\frac{1}{\sqrt{2}}\right)$, qui tend vers 0.
- **Exercice 2** : les trois propriétés de la matrice d'une projection orthogonale dans une base orthonormée — $P^2 = P$, ${}^tP = P$, $\operatorname{tr}(P) = k$ — se combinent avec le centrage, la variance commune et l'indépendance des variables.

  On obtient $E[(PX)_i] = 0$, $E[\|X\|^2] = n\sigma^2$, $E[\|PX\|^2] = \sigma^2\operatorname{tr}(P) = k\sigma^2$, et par Pythagore $E[\|(I-P)X\|^2] = (n-k)\sigma^2$ : en espérance, le carré de la norme se répartit au prorata des dimensions de $H$ et $H^\perp$.
