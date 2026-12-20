# Centrale-Supélec TSI — Maths 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/93988a5004e8cb70ace516ad5d0b7ab1d8d608d3#diff-430dcb0206b13a5dd0c95758e89a0f39dd920e4b8bc878959a603e9b9d04f0d5) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1fd5464524b040e5c9dd769b5d8afacdeaf4a95e#diff-430dcb0206b13a5dd0c95758e89a0f39dd920e4b8bc878959a603e9b9d04f0d5) |

## Présentation du sujet

**Introduction à l’optimisation convexe** — 4 heures, calculatrice autorisée. Les 44 questions portent sur l’existence, la caractérisation et l’approximation d’un minimum. La partie A établit des résultats d’analyse et les applique à la réfraction ; la partie B distingue trois notions de convexité. Les parties C et D, indépendantes entre elles, traitent respectivement des fonctions quadratiques et de la descente de gradient à pas fixe.

On omet les flèches sur les vecteurs ; $0$ désigne notamment le vecteur nul.

## Partie A – Généralités

### I – Préliminaires : propriétés de la norme euclidienne

### Q1
#### Solution

Par bilinéarité, $\|\lambda u\|^2=\lambda^2\|u\|^2$. En prenant la racine carrée, on obtient
$$\boxed{\|\lambda u\|=|\lambda|\,\|u\|}$$

En développant $\langle u+v\mid u+v\rangle$ et en utilisant la symétrie du produit scalaire, on trouve
$$\boxed{\|u+v\|^2=\|u\|^2+2\langle u\mid v\rangle+\|v\|^2}$$

### Q2
#### Solution

Pour tous $u,v\in\mathbb R^n$, **l’inégalité de Cauchy-Schwarz** s’écrit
$$\boxed{|\langle u\mid v\rangle|\le \|u\|\,\|v\|}$$
Il y a égalité si et seulement si les deux vecteurs sont linéairement dépendants.

### Q3
#### Solution

D’après Q1 et Q2,
$$
\begin{aligned}
\|u+v\|^2 &\le \|u\|^2+2\|u\|\|v\|+\|v\|^2\\
&=(\|u\|+\|v\|)^2.
\end{aligned}
$$
Les deux normes et leur somme étant positives ou nulles, il vient
$$\boxed{\|u+v\|\le\|u\|+\|v\|}$$

### Q4
#### Solution

Appliquée à $u=(u+v)-v$, l’inégalité triangulaire donne $\|u\|-\|v\|\le\|u+v\|$, car $\|-v\|=\|v\|$ d’après Q1. En échangeant $u$ et $v$, on obtient la majoration de la différence opposée. Ainsi,
$$\boxed{\big|\,\|u\|-\|v\|\,\big|\le\|u+v\|}$$

### II – Tout minimum est un point critique

### Q5
#### Solution

Les deux numérateurs sont positifs ou nuls par minimalité. Comme $x_1-x_*<0$ et $x_2-x_*>0$,
$$
\begin{aligned}
\frac{g(x_1)-g(x_*)}{x_1-x_*}&\le 0,\\
\frac{g(x_2)-g(x_*)}{x_2-x_*}&\ge 0.
\end{aligned}
$$
Les limites à gauche et à droite sont égales à $g'(x_*)$ par dérivabilité. Cette valeur est donc à la fois négative ou nulle et positive ou nulle :
$$\boxed{g'(x_*)=0}$$

### Q6
#### Solution

La fonction $x\mapsto f(x,y_*)$ atteint un minimum en $x_*$ ; Q5 donne $\partial_x f(x_*,y_*)=0$. De même, $y\mapsto f(x_*,y)$ atteint un minimum en $y_*$ et $\partial_y f(x_*,y_*)=0$. Ainsi,
$$\boxed{\nabla f(u_*)=0}$$

### Q7
#### Solution

Pour $f(x,y)=(x-y)^3$, on a $\nabla f(x,y)=3(x-y)^2(1,-1)$. Tout point $(a,a)$ est donc critique, de valeur $0$. Or, pour $t>0$, $f(a-t,a)=-t^3<0$. **Aucun de ces points critiques n’est un point de minimum.**

### III – Fonctions coercives

### Q8
#### Solution

L’origine appartient à $A=\{u:f(u)\le f(0)\}$.

Par coercivité au seuil $m=f(0)+1$, il existe $a>0$ tel que $\|u\|\ge a$ entraîne $f(u)\ge m>f(0)$. Ainsi $A\subset B(0,a)$ : **$A$ est non vide et borné.**

### Q9
#### Solution

Pour $u\notin A$, posons $\varepsilon=f(u)-f(0)>0$. La continuité en $u$ fournit $\delta>0$ tel que $\|v-u\|<\delta$ entraîne $|f(v)-f(u)|<\varepsilon/2$.

En prenant $r=\delta/2$, cette implication vaut sur la boule fermée de rayon $r$. En particulier, pour $\|v-u\|\le r$,
$$\boxed{f(v)-f(u)\ge-\varepsilon/2}$$

### Q10
#### Solution

Pour $v\in B_F(u,r)$, on a
$$
\begin{aligned}
f(v)-f(0)&=f(v)-f(u)+\varepsilon\\
&\ge \varepsilon/2.
\end{aligned}
$$
Comme cette borne est strictement positive, $v\notin A$. Donc
$$\boxed{B_F(u,r)\subset\mathbb R^2\setminus A}$$

### Q11
#### Solution

Tout $u\in\mathbb R^2\setminus A$ est centre d’une boule ouverte de rayon $r>0$ incluse dans $B_F(u,r)$, donc dans $\mathbb R^2\setminus A$. **Le complémentaire de $A$ est ouvert ; $A$ est fermé.**

### Q12
#### Solution

D’après Q8 et Q11, $A$ est une partie non vide, fermée et bornée de $\mathbb R^2$. La fonction $f$ est continue sur $A$.

Par le théorème des bornes atteintes, **il existe $u_*\in A$ tel que $f(u)\ge f(u_*)$ pour tout $u\in A$.**

### Q13
#### Solution

Puisque $0\in A$, on a $f(0)\ge f(u_*)$. Pour $u\notin A$, on a $f(u)>f(0)$, donc $f(u)>f(u_*)$.

Sur $A$, Q12 donne déjà la minoration cherchée. Ainsi **$f$ atteint en $u_*$ un minimum sur $\mathbb R^2$.**

### IV – Application : loi de réfraction de la lumière de Descartes

### Q14
#### Solution

Notons $H=M_1=M_2$. Par orthogonalité, $A_iM^2=A_iH^2+HM^2$ pour chaque $i$. Les deux distances sont simultanément minimales en $H$ seulement.

Les coefficients $n_i=c/v_i$ étant strictement positifs, **l’unique minimum du chemin optique est atteint en $M=H$.** Le trajet suit alors la normale à $P$ et les deux sinus sont nuls : la loi de Descartes est satisfaite.

### Q15
#### Solution

Posons $d_i=A_iM=\sqrt{(x-x_i)^2+y^2+z_i^2}$. Comme $A_i\notin P$, on a $d_i\ge |z_i|>0$.

La racine carrée est de classe $C^1$ sur $]0,+\infty[$, donc $d_i$, puis $f=n_1d_1+n_2d_2$, sont de classe $C^1$. Par dérivation,
$$\boxed{\partial_x f(x,y)=\sum_{i=1}^2 n_i\frac{x-x_i}{d_i}}$$
$$\boxed{\partial_y f(x,y)=y\sum_{i=1}^2\frac{n_i}{d_i}}$$

### Q16
#### Solution

Comme $\overrightarrow{A_iM}=\overrightarrow{OM}-\overrightarrow{OA_i}$, Q4 donne $A_iM\ge |OM-OA_i|$, où $OM$ et $OA_i$ désignent des longueurs. En multipliant par les indices et en sommant,
$$
\begin{aligned}
f(x,y)&\ge n_1|OM-OA_1|+n_2|OM-OA_2|\\
&\ge(n_1+n_2)\|(x,y)\|-n_1OA_1-n_2OA_2.
\end{aligned}
$$
Le dernier membre tend vers $+\infty$ lorsque $\|(x,y)\|\to+\infty$. Avec la continuité de Q15, **$f$ est coercive.**

### Q17
#### Solution

En un minimum, les deux dérivées de Q15 sont nulles d’après Q6. Posons $w_i=n_i/d_i>0$. L’équation en $y$ s’écrit $(w_1+w_2)y=0$, donc $y=0$. L’équation en $x$ donne
$$x=\frac{w_1x_1+w_2x_2}{w_1+w_2}.$$
Cette moyenne à poids strictement positifs est strictement comprise entre les abscisses distinctes $x_1$ et $x_2$. **$M$ appartient donc au segment $[M_1M_2]$ et est distinct de ses extrémités.**

### Q18
#### Solution

L’équation $\partial_x f=0$ s’écrit
$$n_1\frac{x-x_1}{A_1M}=-n_2\frac{x-x_2}{A_2M}.$$
Comme $y=0$, les valeurs absolues des numérateurs $x-x_i$ sont les longueurs $M_iM$. En prenant les valeurs absolues,
$$\boxed{n_1\frac{M_1M}{A_1M}=n_2\frac{M_2M}{A_2M}}$$

### Q19
#### Solution

Le minimum existe par Q13 et Q16. Le point $M$ de Q17 appartient au plan $y=0$, perpendiculaire à $P$ et contenant $A_1,A_2$.

Dans le triangle $A_jM_jM$ rectangle en $M_j$, l’angle du rayon avec la normale vérifie $\sin(i_j)=M_jM/A_jM$. Q18 donne donc
$$\boxed{n_1\sin(i_1)=n_2\sin(i_2)}$$
Les deux conditions de la loi de Descartes sont vérifiées au minimum du chemin optique, donc aussi au minimum de la durée $f/c$.

## Partie B – Convexités de fonctions

### I – Fonctions convexes ; strictement convexes

### Q20
#### Solution

Pour $u\ne v$, l’inégalité stricte implique l’inégalité large ; pour $u=v$, les deux membres sont égaux. **Toute fonction strictement convexe est convexe.** Une fonction constante a un gradient nul et réalise toujours l’égalité : **elle est convexe mais non strictement convexe.**

### Q21
#### Solution

L’équation du plan tangent en $(x_0,y_0,f(x_0,y_0))$ est donnée par la partie affine du développement au premier ordre :
$$\boxed{z=f(x_0,y_0)+\partial_x f(x_0,y_0)(x-x_0)+\partial_y f(x_0,y_0)(y-y_0)}$$
La convexité signifie que **le graphe est au-dessus de chacun de ses plans tangents**, au sens large. Pour la stricte convexité, il est strictement au-dessus sauf au point de tangence.

### Q22
#### Solution

Pour $\nabla f(u_*)=0$, l’inégalité de convexité avec $v=u_*$ se réduit à $f(u)\ge f(u_*)$ pour tout $u$. **Le point critique est un point de minimum global.** En cas de stricte convexité, $f(u)>f(u_*)$ pour tout $u\ne u_*$ : **le minimiseur est unique.**

### Q23
#### Solution

La dérivée $g_a'(x)=e^x-e^a$ a le signe de $x-a$ et $g_a(a)=0$. À gauche, $-e^a(1+x-a)$ tend vers $+\infty$ ; à droite, $e^x$ domine le terme affine. Ainsi :
$$
\begin{array}{c|ccccc}
x&-\infty&&a&&+\infty\\ \hline
g_a'(x)&&-&0&+&\\ \hline
g_a(x)&+\infty&\searrow&0&\nearrow&+\infty
\end{array}
$$
**$g_a$ est positive ou nulle et ne s’annule qu’en $a$.**

### Q24
#### Solution

Pour $f(x,y)=e^x+e^y$, on a $\nabla f(a,b)=(e^a,e^b)$. L’écart à la hauteur du plan tangent en $v=(a,b)$, évalué en $u=(x,y)$, vaut
$$f(u)-f(v)-\langle\nabla f(v)\mid u-v\rangle=g_a(x)+g_b(y).$$
Par Q23, cet écart est strictement positif dès que $u\ne v$. **$f$ est strictement convexe.** Son gradient ne s’annule nulle part : par Q6, **elle n’admet aucun minimum.**

### II – Fonctions fortement convexes

### Q25
#### Solution

Pour $u\ne v$ et $\alpha>0$, le terme $\alpha\|u-v\|^2$ est strictement positif. L’inégalité de forte convexité entraîne alors l’inégalité stricte au-dessus du plan tangent. **Toute fonction fortement convexe est strictement convexe.**

### Q26
#### Solution

Pour $f(u)=\|u\|^2$, le gradient vaut $2u$. En développant $\|v+(u-v)\|^2$,
$$f(u)-f(v)-\langle 2v\mid u-v\rangle=\|u-v\|^2.$$
La condition à vérifier est $\|u-v\|^2\ge\alpha\|u-v\|^2$ pour tous $u,v$. La fonction est donc **fortement convexe**, exactement pour
$$\boxed{0<\alpha\le 1}$$

### Q27
#### Solution

Cauchy-Schwarz et l’inégalité triangulaire donnent
$$
\begin{aligned}
\langle\nabla f(v)\mid u-v\rangle
&\ge-\|\nabla f(v)\|\,\|u-v\|\\
&\ge-\|\nabla f(v)\|(\|u\|+\|v\|).
\end{aligned}
$$
D’autre part, Q4 appliquée à $u$ et $-v$ donne $\|u-v\|\ge\big|\,\|u\|-\|v\|\,\big|$. En élevant cette dernière inégalité au carré et en utilisant la forte convexité, on obtient
$$\boxed{f(u)\ge f(v)-\|\nabla f(v)\|(\|u\|+\|v\|)+\alpha(\|u\|-\|v\|)^2}$$

### Q28
#### Solution

Dans Q27, prenons $v=0$. Il vient
$$f(u)\ge f(0)-\|\nabla f(0)\|\,\|u\|+\alpha\|u\|^2.$$
Le terme quadratique de coefficient $\alpha>0$ l’emporte à l’infini. Continue, **$f$ est coercive** et atteint son minimum par Q13. Par Q6, le minimiseur est critique ; par Q25 et Q22, tout point critique est l’unique minimiseur. **L’équation $\nabla f(u)=0$ caractérise donc l’unique point $u_*$.**

## Partie C – Cas particulier des fonctions quadratiques

### Q29
#### Solution

Pour une matrice symétrique de coefficients diagonaux $a,c$ et hors diagonale $b$, la partie quadratique vaut $ax^2/2+bxy+cy^2/2$. La partie linéaire est l’opposé du produit scalaire avec $n$. **Par identification :**
$$
\begin{aligned}
M&=\begin{pmatrix}2\alpha&\beta\\ \beta&2\gamma\end{pmatrix},\\
n&=\begin{pmatrix}-\delta\\-\varepsilon\end{pmatrix}.
\end{aligned}
$$

### Q30
#### Solution

La fonction $f$ est polynomiale, donc de classe $C^1$.

Avec $n$ de composantes $d,e$, les dérivées de $f$ sont respectivement $ax+by-d$ et $bx+cy-e$. Ainsi
$$\boxed{\nabla f(u)=Mu-n}$$

### Q31
#### Solution

Dans la base canonique et puisque $M^{\mathsf T}=M$,
$$
\begin{aligned}
\langle Mu\mid v\rangle&=u^{\mathsf T}M^{\mathsf T}v\\
&=u^{\mathsf T}Mv\\
&=\langle Mv\mid u\rangle.
\end{aligned}
$$

### Q32
#### Solution

Dans le développement de $\langle M(v+x)\mid v+x\rangle$, les deux termes croisés sont égaux par Q31. Après soustraction de $f(v)$, il reste $\langle Mv\mid x\rangle-\langle n\mid x\rangle+\tfrac12\langle Mx\mid x\rangle$. D’après Q30,
$$\boxed{f(v+x)-f(v)=\langle\nabla f(v)\mid x\rangle+\tfrac12\langle Mx\mid x\rangle}$$

### Q33
#### Solution

Posons $u=v+x$. L’écart à la hauteur du plan tangent en $v$ est exactement $\tfrac12\langle Mx\mid x\rangle$ par Q32. Comme $x$ parcourt tout $\mathbb R^2$ :

- **$f$ est convexe si et seulement si $M$ est positive**, l’écart devant être positif ou nul ;
- **$f$ est strictement convexe si et seulement si $M$ est strictement positive**, l’écart devant être strictement positif pour $x\ne 0$ ;
- **$f$ est $\alpha$-fortement convexe si et seulement si** cet écart majore $\alpha\|x\|^2$, soit
$$\boxed{\forall x\ne 0,\quad \langle Mx\mid x\rangle\ge 2\alpha\|x\|^2}$$
Pour $x=0$, cette dernière inégalité est automatique.

### Q34
#### Solution

Le théorème spectral appliqué à $M$, réelle symétrique, fournit une base orthonormée de vecteurs propres. La matrice $P$ de leurs colonnes est orthogonale, et $D$ désignant la diagonale des valeurs propres correspondantes, $MP=PD$. Ainsi
$$
\boxed{\begin{aligned}
M&=PDP^{-1},\\
P^{-1}&=P^{\mathsf T}.
\end{aligned}}
$$

### Q35
#### Solution

Notons $\lambda_1,\lambda_2$ les valeurs propres. Pour $x=Py$, l’orthogonalité de $P$ donne
$$\langle Mx\mid x\rangle=\lambda_1 y_1^2+\lambda_2 y_2^2.$$
Cette expression est positive ou nulle pour tout $y$ si les deux valeurs propres sont positives ou nulles. Réciproquement, en prenant successivement $y=(1,0)$ et $y=(0,1)$, la positivité de la forme impose celle de chaque valeur propre. Par Q33, **$f$ est convexe si et seulement si $\lambda_1,\lambda_2\ge 0$.**

### Q36
#### Solution

Si $f$ est strictement convexe, Q33 appliquée à chacun des vecteurs propres unitaires donne $\lambda_i>0$. Si, inversement, les deux valeurs propres sont strictement positives, posons $\lambda_{\min}=\min(\lambda_1,\lambda_2)$. L’expression de Q35 donne
$$\langle Mx\mid x\rangle\ge\lambda_{\min}\|x\|^2.$$
Par Q33, $f$ est $(\lambda_{\min}/2)$-fortement convexe. Enfin, la forte convexité entraîne la stricte convexité par Q25. Ainsi, **pour une quadratique, stricte convexité, positivité stricte des deux valeurs propres et forte convexité sont équivalentes.**

### Q37
#### Solution

Posons $T=\operatorname{tr}(M)$ et $p=\det(M)$. Les valeurs propres réelles ont pour somme $T$ et pour produit $p$.

Si $p>0$, elles sont de même signe, déterminé par $T$. Si $p=0$, elles sont $0$ et $T$. Si $p<0$, elles sont de signes opposés. Par Q35 et Q36 :
$$\boxed{f\text{ convexe}\ \Longleftrightarrow\ T\ge0\ \text{et}\ p\ge0}$$
$$\boxed{f\text{ strictement ou fortement convexe}\ \Longleftrightarrow\ T>0\ \text{et}\ p>0}$$

### Q38
#### Solution

Si $u_*$ est un minimiseur, Q6 et Q30 imposent $Mu_*=n$. La formule de Q32 devient alors
$$f(u_*+x)-f(u_*)=\tfrac12\langle Mx\mid x\rangle.$$
Ainsi un minimum impose aussi la positivité de $M$. Réciproquement, pour $M$ positive, cette même formule prouve que toute solution est un minimiseur. **La méthode est donc la suivante :**

- Si $\operatorname{tr}(M)<0$ ou $\det(M)<0$, il n’y a aucun minimiseur.
- Sinon, résoudre $Mu=n$ : **l’ensemble des minimiseurs est exactement l’ensemble des solutions**, éventuellement vide. Si $\det(M)>0$, il s’agit d’un point unique. Si $\det(M)=0$, le système compatible donne une droite ou, pour $M=0$ et $n=0$, tout le plan.

## Partie D – Recherche approchée de minimum par une méthode de descente de gradient

### Q39
#### Solution

D’après Q21, la hauteur du plan tangent au-dessus de $u$ est
$$\boxed{z(u)=f(u_n)+\langle\nabla f(u_n)\mid u-u_n\rangle}$$
Posons $g=\nabla f(u_n)\ne 0$. Pour $\|w\|=1$, l’inégalité de Cauchy-Schwarz donne $\langle g\mid w\rangle\ge-\|g\|$. Comme $r>0$,
$$
\begin{aligned}
z(u_n+rw)&=f(u_n)+r\langle g\mid w\rangle\\
&\ge f(u_n)-r\|g\|.
\end{aligned}
$$
La borne est atteinte en prenant le vecteur unitaire opposé à $g$, seul cas d’égalité du côté inférieur :
$$\boxed{w=-\frac{\nabla f(u_n)}{\|\nabla f(u_n)\|}}$$

### Q40
#### Solution

D’après Q6, $\nabla f(u_*)=0$, si bien que $u_*=u_*-\rho\nabla f(u_*)$. En soustrayant cette identité de la récurrence,
$$\boxed{u_{n+1}-u_*=(u_n-u_*)-\rho\big(\nabla f(u_n)-\nabla f(u_*)\big)}$$

### Q41
#### Solution

Écrivons la forte convexité pour $(u,v)$ et pour $(v,u)$, puis additionnons. Les valeurs de $f$ se simplifient et il vient
$$0\ge-\langle\nabla f(u)-\nabla f(v)\mid u-v\rangle+2\alpha\|u-v\|^2.$$
Ainsi
$$\boxed{\langle\nabla f(u)-\nabla f(v)\mid u-v\rangle\ge 2\alpha\|u-v\|^2}$$

### Q42
#### Solution

Notons $e_n=u_n-u_*$ et $h_n=\nabla f(u_n)-\nabla f(u_*)$. D’après Q40,
$$\|e_{n+1}\|^2=\|e_n\|^2-2\rho\langle h_n\mid e_n\rangle+\rho^2\|h_n\|^2.$$
Q41 minore le produit scalaire par $2\alpha\|e_n\|^2$, tandis que l’hypothèse de Lipschitz donne $\|h_n\|\le M\|e_n\|$. Comme $\rho>0$,
$$\boxed{\|u_{n+1}-u_*\|^2\le(1-4\alpha\rho+M^2\rho^2)\|u_n-u_*\|^2}$$

### Q43
#### Solution

La forme canonique du trinôme est
$$t(\rho)=M^2\left(\rho-\frac{2\alpha}{M^2}\right)^2+1-\frac{4\alpha^2}{M^2}.$$
Son minimum est donc atteint en $\rho_0=2\alpha/M^2$. Q42 est valable pour ce pas et pour un choix initial $u_0\ne u_*$. Comme $\|u_1-u_*\|^2\ge0$, on a nécessairement $t(\rho_0)\ge0$. Il vient
$$\boxed{\alpha\le M/2}$$

### Q44
#### Solution

D’après Q43, $t(\rho)\ge t(\rho_0)\ge 0$. De plus,
$$t(\rho)-1=\rho(M^2\rho-4\alpha).$$
Cette différence est strictement négative pour $0<\rho<4\alpha/M^2$. Ainsi $k=\sqrt{t(\rho)}$ appartient à $[0,1[$. En prenant la racine dans Q42 puis en itérant,
$$\boxed{\|u_n-u_*\|\le k^n\|u_0-u_*\|}$$
Le majorant tend vers zéro ; si $k=0$, le minimum est atteint dès le premier pas. **La suite converge géométriquement vers l’unique minimiseur.**

## Bilan

La coercivité assure l’existence d’un minimiseur ; la convexité rend la condition de gradient nul suffisante ; la forte convexité assure existence et unicité. Pour une quadratique, on teste la positivité de la matrice avant de résoudre $Mu=n$. Dans le cas général de la partie D, un pas convenable transforme la mise à jour du gradient en une diminution géométrique de la distance au minimiseur.
