# Centrale-Supélec TSI — Maths 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e71d8167c56eaefcfeaa80fbf648eb7c5af59558#diff-6b1ed9d087068421faaa88d6ba718821d1dbf944c3729bb05e60e6d6acacda60) |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée, et comporte 43 questions. La partie I, indépendante, étudie une équation du second ordre dans le plan de phase. La partie II relie les trajectoires d’un système $X'=AX$ aux sous-espaces stables de $A$. La partie III caractérise en dimension 2 les matrices dont toutes les trajectoires sont sphériques, puis construit en dimension 3 un exemple à centre dépendant de la condition initiale.

## Partie I — Une équation différentielle linéaire du second ordre

### I.A — Conservation de l’énergie

### Q1
#### Solution
Les fonctions $x$ et $x'$ sont dérivables, donc leurs carrés et l’énergie $E$ le sont. En dérivant et en utilisant (I.1), on obtient
$$
\begin{aligned}
E'(t)&=kx(t)x'(t)+x'(t)x''(t)\\
&=x'(t)\bigl(kx(t)+x''(t)\bigr)\\
&=0.
\end{aligned}
$$

### Q2
#### Solution
La dérivée de $E$ étant nulle sur l’intervalle $\mathbb R$, l’énergie est constante de valeur $h=E(0)$. Les coordonnées $(x,y)=(x(t),x'(t))$ de $M(t)$ vérifient donc
$$\boxed{kx^2+y^2=2h}$$

### I.B — Cas où $k$ est strictement positif

### Q3
#### Solution
L’équation caractéristique $r^2+\omega^2=0$ a pour racines $\pm i\omega$. Une base réelle des solutions est formée des fonctions $t\mapsto\cos(\omega t)$ et $t\mapsto\sin(\omega t)$.

Les valeurs en zéro de $x$ et de $x'$ donnent respectivement le coefficient du cosinus et $\omega$ fois celui du sinus. Ainsi
$$\boxed{x(t)=a\cos(\omega t)+\frac b\omega\sin(\omega t)}$$

### Q4
#### Solution
On a $2h=\omega^2a^2+b^2$. Si $h>0$, le couple $(\omega a,b)/\sqrt{2h}$ appartient au cercle unité. Il est de la forme $(\cos\theta,\sin\theta)$ pour un $\theta\in[0,2\pi[$. On obtient
$$\boxed{(x(0),x'(0))=\left(\frac{\sqrt{2h}}{\omega}\cos\theta,\sqrt{2h}\sin\theta\right)}$$
Si $h=0$, alors $a=b=0$ et la même égalité vaut pour tout $\theta$, en particulier pour l’angle nul.

### Q5
#### Solution
En substituant Q4 dans Q3 et en appliquant la formule du cosinus d’une différence, on trouve
$$\boxed{x(t)=\frac{\sqrt{2h}}{\omega}\cos(\omega t-\theta)}$$
Sa dérivée est $x'(t)=-\sqrt{2h}\sin(\omega t-\theta)$. Les valeurs absolues des deux coordonnées sont majorées respectivement par $\sqrt{2h}/\omega$ et $\sqrt{2h}$. **Toute trajectoire est bornée.**

### Q6
#### Solution
L’égalité $\omega^2a^2+b^2=0$ impose $a=b=0$. La formule de Q3 donne alors $x=0$. Réciproquement, cette solution a une énergie nulle. **La solution identiquement nulle est la seule.**

### I.C — Cas où $k$ est strictement négatif

### Q7
#### Solution
L’équation caractéristique a pour racines distinctes $\omega$ et $-\omega$. Les fonctions $t\mapsto e^{\omega t}$ et $t\mapsto e^{-\omega t}$ forment une base.

En notant $c_+,c_-$ leurs coefficients, les conditions initiales donnent $c_++c_-=a$ et $\omega(c_+-c_-)=b$. D’où
$$\boxed{x(t)=\frac12\left(a+\frac b\omega\right)e^{\omega t}+\frac12\left(a-\frac b\omega\right)e^{-\omega t}}$$

### Q8
#### Solution
En remplaçant $a$ et $b$ par leurs expressions en $c_+,c_-$, on obtient
$$
\begin{aligned}
2h&=\omega^2(c_+-c_-)^2-\omega^2(c_++c_-)^2\\
&=-4\omega^2c_+c_-.
\end{aligned}
$$
L’énergie est donc nulle exactement pour les solutions **$x(t)=c e^{\omega t}$ ou $x(t)=c e^{-\omega t}$**, avec $c\in\mathbb R$.

Pour $c\ne0$, la trajectoire est une **demi-droite privée de l’origine**, portée par la droite $y=\omega x$ dans le premier cas et par $y=-\omega x$ dans le second. L’abscisse parcourt tous les réels du signe de $c$, car chaque exponentielle parcourt $]0,+\infty[$. Pour $c=0$, la trajectoire est réduite à l’origine.

### Q9
#### Solution
Si $c_+\ne0$, alors $x(t)\sim c_+e^{\omega t}$ lorsque $t\to+\infty$.

Si seul $c_-$ est non nul, alors $|x(t)|=|c_-|e^{-\omega t}$ tend vers l’infini lorsque $t\to-\infty$. Toute solution non nulle a donc au moins une coordonnée non bornée. **Seule la trajectoire de la solution nulle est bornée sur $\mathbb R$.**

## Partie II — Étude des trajectoires de systèmes linéaires

### II.A — Exemple d’un frottement visqueux en dimension 2

### Q10
#### Solution
En posant $y=x'$, l’équation (II.1) donne $y'=-\omega^2x-2\alpha y$. Ainsi, pour la colonne $X$ de coordonnées $x,y$,
$$
X'=\begin{pmatrix}0&1\\-\omega^2&-2\alpha\end{pmatrix}X.
$$
Réciproquement, la première ligne donne $x'=y$, donc $x$ est deux fois dérivable, et la seconde redonne (II.1). **Les deux formulations sont équivalentes.**

### Q11
#### Solution
Le polynôme caractéristique est $\chi_A(r)=r^2+2\alpha r+\omega^2$. Comme $\alpha>\omega>0$, ses racines
$$\lambda_\pm=-\alpha\pm\sqrt{\alpha^2-\omega^2}$$
sont réelles, distinctes et strictement négatives. Pour chacune, le vecteur
$$V_\pm=\begin{pmatrix}1\\\lambda_\pm\end{pmatrix}$$
vérifie $AV_\pm=\lambda_\pm V_\pm$, la seconde coordonnée de l’égalité résultant de $\chi_A(\lambda_\pm)=0$. **La matrice est diagonalisable sur $\mathbb R$, de base propre $(V_+,V_-)$.**

### Q12
#### Solution
Par existence et unicité pour le problème de Cauchy linéaire, l’évaluation $X\mapsto X(0)$ est un isomorphisme de l’espace des solutions sur $\mathbb R^2$. Sa **dimension est 2**. Les fonctions $t\mapsto e^{\lambda_\pm t}V_\pm$ résolvent le système et ont en zéro les valeurs $V_\pm$ : **elles forment une base**.

Les deux exponentielles sont bornées sur $\mathbb R_+$ et tendent vers zéro en $+\infty$. Il en va donc de même de $X$, et en particulier de $x$.

Sur $\mathbb R$, écrivons
$$x(t)=c_-e^{\lambda_-t}+c_+e^{\lambda_+t}.$$
Comme $\lambda_-<\lambda_+<0$, si $c_-\ne0$, le premier terme est dominant en $-\infty$ et son module diverge. Si $c_-=0$ et $c_+\ne0$, le second diverge en module. **Seule la solution nulle est bornée sur $\mathbb R$.**

### II.B — Résultats préliminaires sur le comportement des trajectoires

### II.B.1) Condition initiale propre

### Q13
#### Solution
Puisque $AX_0=\lambda X_0$, la droite $\operatorname{Vect}(X_0)$ est stable par $A$. Elle contient la condition initiale, donc aussi toute la trajectoire, par le résultat admis. Ainsi **$X(t)=a(t)X_0$** pour un réel $a(t)$, unique puisque $X_0\ne0$.

### Q14
#### Solution
En dérivant, on trouve $a'(t)X_0=\lambda a(t)X_0$. Puisque $X_0\ne0$, on a $a'=\lambda a$, avec $a(0)=1$. Par conséquent
$$\boxed{X(t)=e^{\lambda t}X_0}$$

### Q15
#### Solution
Pour une valeur propre réelle $\lambda$, choisissons un vecteur propre réel $X_0$. La norme de la solution vaut $e^{\lambda t}\|X_0\|$.

Si $\lambda>0$, elle diverge en $+\infty$. Si $\lambda<0$, elle diverge en $-\infty$. La bornitude sur $\mathbb R$ pour toute condition initiale impose donc
$$\boxed{\operatorname{Sp}_{\mathbb C}(A)\cap\mathbb R\ \subseteq\ \{0\}}$$

### II.B.2) Condition initiale dans $\ker(A^2)$ mais pas dans $\ker A$

### Q16
#### Solution
Soit une relation $uX_0+vAX_0=0$. En appliquant $A$ et en utilisant $A^2X_0=0$, on trouve $uAX_0=0$.

Or $AX_0\ne0$, donc $u=0$, puis $v=0$ dans la relation initiale. **La famille $(X_0,AX_0)$ est libre.**

### Q17
#### Solution
Dans cette famille libre, $X(0)=X_0$ impose $(a(0),b(0))=(1,0)$. D’autre part, $AX=aAX_0$ tandis que $X'=a'X_0+b'AX_0$. Par identification, $a'=0$ et $b'=a$. Ainsi
$$
\boxed{\begin{aligned}
a(t)&=1,\\
b(t)&=t.
\end{aligned}}
$$
L’image de $X$ est **la droite affine $X_0+\mathbb R AX_0$**. Elle n’est pas bornée car $\|X_0+tAX_0\|\ge |t|\|AX_0\|-\|X_0\|$.

### II.C — Étude de certaines trajectoires pseudo-périodiques

### Q18
#### Solution
Posons $\sigma=\mu\cos\varphi$ et $\nu=\mu\sin\varphi$. Comme $\varphi\notin\pi\mathbb Z$ et $\mu>0$, on a $\nu\ne0$. Le polynôme de l’énoncé s’écrit
$$P(s)=(s-\sigma)^2+\nu^2.$$
Il est strictement positif pour tout réel $s$ et **n’a donc pas de racine réelle**.

### Q19
#### Solution
Si la famille était liée, comme $X_0\ne0$, on aurait $AX_0=cX_0$ pour un réel $c$.

Alors $P(A)X_0=P(c)X_0$ et l’hypothèse entraînerait $P(c)=0$, contrairement à Q18. **La famille est libre.**

### Q20
#### Solution
La relation $P(A)X_0=0$ donne $A^2X_0=2\sigma AX_0-\mu^2X_0$. En identifiant les coefficients de $X'=AX$ dans la base $(X_0,AX_0)$ du plan, on obtient
$$
\begin{aligned}
a'&=-\mu^2 b,\\
b'&=a+2\sigma b.
\end{aligned}
$$
Les membres de droite étant de classe $\mathcal C^1$, **les deux fonctions sont de classe $\mathcal C^2$**. La condition initiale donne $(a(0),b(0))=(1,0)$, d’où $a'(0)=0$. En dérivant la première équation et en utilisant la seconde, il vient $a''=-\mu^2a+2\sigma a'$. Ainsi
$$\boxed{a''-2\mu\cos\varphi\,a'+\mu^2a=0}$$

### Q21
#### Solution
Les racines caractéristiques sont $\sigma\pm i\nu$. La solution réelle est de la forme $e^{\sigma t}(C\cos(\nu t)+D\sin(\nu t))$. La condition $a(0)=1$ donne $C=1$. La condition $a'(0)=0$ donne alors $\sigma+D\nu=0$. Ainsi
$$\boxed{a(t)=e^{\sigma t}\left(\cos(\nu t)-\frac{\sigma}{\nu}\sin(\nu t)\right)}$$

### Q22
#### Solution
Si $\cos\varphi=0$, le facteur $e^{\sigma t}$ vaut 1. Les fonctions $a$ de Q21 et $b(t)=e^{\sigma t}\sin(\nu t)/\nu$ sont bornées, donc $X=aX_0+bAX_0$ l’est aussi.

Si $\sigma\ne0$, posons $t_m=2\pi m/|\nu|$ pour $m\in\mathbb Z$. À ces instants,
$$X(t_m)=e^{\sigma t_m}X_0.$$
En faisant tendre $m$ vers l’infini du signe de $\sigma$, on obtient des normes arbitrairement grandes puisque $X_0\ne0$.

Donc **$X$ est bornée sur $\mathbb R$ si et seulement si $\cos\varphi=0$.**

### Q23
#### Solution
Désormais $\sigma=0$ et $\nu=\pm\mu$. Par imparité du sinus, le quotient $\sin(\nu t)/\nu$ est le même pour les deux signes. Ainsi
$$\boxed{b(t)=\frac{\sin(\mu t)}{\mu}}$$

### Q24
#### Solution
Par Q21, $a(t)=\cos(\mu t)$. Posons $U=X_0$ et $V=AX_0$. Notons $c=\cos(\mu t)$ et $s=\sin(\mu t)$. Comme $X=cU+(s/\mu)V$, la bilinéarité du produit scalaire donne
$$\boxed{\|X(t)\|^2=c^2\|U\|^2+\frac{2cs}{\mu}\langle U,V\rangle+\frac{s^2}{\mu^2}\|V\|^2}$$

### Q25
#### Solution
Les dérivées des coefficients trigonométriques sont
$$
\begin{aligned}
\frac{\mathrm d}{\mathrm dt}(c^2)&=-\mu\sin(2\mu t),\\
\frac{\mathrm d}{\mathrm dt}(2cs)&=2\mu\cos(2\mu t),\\
\frac{\mathrm d}{\mathrm dt}(s^2)&=\mu\sin(2\mu t).
\end{aligned}
$$
En dérivant Q24, on trouve
$$\boxed{\frac{\mathrm d}{\mathrm dt}\|X(t)\|^2=2\cos(2\mu t)\langle X_0,AX_0\rangle+\frac{\sin(2\mu t)}{\mu}\bigl(\|AX_0\|^2-\mu^2\|X_0\|^2\bigr)}$$

### Q26
#### Solution
La trajectoire est dans le plan $\operatorname{Vect}(U,V)$. Elle y est contenue dans un cercle de centre l’origine si et seulement si $\|X(t)\|^2$ est constante. Si sa dérivée est identiquement nulle, Q25 évaluée en zéro donne $\langle U,V\rangle=0$. Son évaluation en $\pi/(4\mu)$ donne $\|V\|^2=\mu^2\|U\|^2$. Réciproquement ces égalités annulent la dérivée. Les conditions nécessaires et suffisantes sont donc
$$
\boxed{\begin{aligned}
\langle X_0,AX_0\rangle&=0,\\
\|AX_0\|&=\mu\|X_0\|.
\end{aligned}}
$$
Le rayon est alors $\|X_0\|$.

## Partie III — Étude des trajectoires sphériques

### III.A — Cas des matrices antisymétriques

### III.A.1) Propriété directe

### Q27
#### Solution
La matrice $X^\top AY$ est de taille $1\times1$ et égale à sa transposée. La transposition renverse l’ordre des facteurs, d’où
$$\boxed{X^\top AY=Y^\top A^\top X}$$

### Q28
#### Solution
Avec $Y=X$ et $A^\top=-A$, Q27 donne $X^\top AX=-X^\top AX$. Ainsi **$X^\top AX=0$ pour tout $X$.**

### III.A.2) Réciproque

### Q29
#### Solution
Par hypothèse, $(X+Y)^\top A(X+Y)=0$. Au développement, les termes $X^\top AX$ et $Y^\top AY$ sont nuls. La somme des deux autres s’écrit, par Q27,
$$Y^\top(A+A^\top)X=0.$$
Cette égalité vaut pour tout $Y$, en particulier pour $Y=(A+A^\top)X$, dont la norme au carré est alors nulle. On obtient **$AX=-A^\top X$ pour tout $X$.**

### Q30
#### Solution
Les matrices $A$ et $-A^\top$ ont même action sur chaque vecteur de la base canonique, donc les mêmes colonnes. Ainsi **$A^\top=-A$**, ce qui prouve l’antisymétrie.

### III.A.3) Trajectoires sphériques

### Q31
#### Solution
La dérivation du carré de la norme et Q28 donnent
$$
\begin{aligned}
\frac{\mathrm d}{\mathrm dt}\|X(t)\|^2&=2\langle X(t),AX(t)\rangle\\
&=0.
\end{aligned}
$$
La fonction étudiée est constante de valeur $\|X(0)\|^2$. **La trajectoire est sphérique, de centre possible $0$ et de rayon $\|X(0)\|$.**

### III.B — Caractérisation du cas où les trajectoires sont sphériques en dimension 2

### Q32
#### Solution
Si $\|X(t)-Z\|=r$ à tout instant, alors $\|X(t)\|\le r+\|Z\|$ à tout instant. Toute trajectoire étant ainsi bornée, Q15 s’applique : **la seule valeur propre réelle possible est $0$.**

### Q33
#### Solution
Si $\chi_A$ est scindé sur $\mathbb R$, ses deux racines sont nulles par Q32. La matrice est trigonalisable sur $\mathbb R$ : en complétant un vecteur propre en une base, on obtient une matrice triangulaire supérieure, dont les deux coefficients diagonaux sont les racines de $\chi_A$. Elle est donc de la forme
$$\begin{pmatrix}0&d\\0&0\end{pmatrix}.$$
Son carré étant nul, **$A^2=0$**.

On a $\ker A\subseteq\ker(A^2)$. Si l’inclusion était stricte, Q16–Q17 fourniraient, pour $X_0$ dans la différence, une trajectoire non bornée, impossible ici. Ainsi **$\ker A=\ker(A^2)$**. Ce dernier noyau étant $\mathbb R^2$, on aurait $A=0$, contrairement à l’hypothèse. **Le polynôme caractéristique n’est pas scindé sur $\mathbb R$.**

### Q34
#### Solution
Le polynôme réel $\chi_A$, de degré 2 et non scindé sur $\mathbb R$, a deux racines complexes non réelles conjuguées, donc distinctes. **$A$ est diagonalisable sur $\mathbb C$.**

Par la proposition 1 et la bornitude de toute trajectoire, ces racines ont une partie réelle nulle. Elles sont donc $i\mu$ et $-i\mu$ avec $\mu>0$. Dans une base propre complexe, le carré de $A$ est $-\mu^2 I_2$. Cette matrice scalaire étant inchangée par similitude,
$$\boxed{A^2=-\mu^2 I_2}$$

### Q35
#### Solution
Ici $n=2$. Pour $X_0=0$, l’égalité est immédiate. Sinon, Q34 permet d’appliquer II.C avec $\varphi=\pi/2$. D’après Q23–Q24,
$$X(t)=\cos(\mu t)X_0+\frac{\sin(\mu t)}{\mu}AX_0.$$
En particulier, $X(t+\pi/\mu)=-X(t)$. Soient $Z,r$ un centre et un rayon de la trajectoire sphérique. Les deux points opposés $X(t)$ et $-X(t)$ ont la même distance $r$ au centre. En ajoutant les carrés de ces distances, on trouve
$$2\|X(t)\|^2+2\|Z\|^2=2r^2.$$
Ainsi $\|X(t)\|^2$ est constante. Sa dérivée en zéro vaut $2\langle X_0,AX_0\rangle$, d’où
$$\boxed{\langle X_0,AX_0\rangle=0}$$

### Q36
#### Solution
Si toutes les trajectoires sont sphériques et $A\ne0$, Q35 donne $X_0^\top AX_0=0$ pour tout $X_0$. Par Q29–Q30, $A$ est antisymétrique. La matrice nulle est elle aussi antisymétrique. Réciproquement, Q31 montre que l’antisymétrie suffit. **En dimension 2, toutes les trajectoires sont sphériques si et seulement si $A^\top=-A$.**

### III.C — Systèmes différentiels à trajectoires sphériques en dimension 3

### Q37
#### Solution
Le produit vectoriel étant bilinéaire, $x\mapsto\omega\wedge x$ est linéaire de $\mathbb R^3$ dans lui-même. Sa matrice dans la base canonique est
$$
\begin{pmatrix}
0&-\omega_3&\omega_2\\
\omega_3&0&-\omega_1\\
-\omega_2&\omega_1&0
\end{pmatrix}.
$$
Sa transposée est son opposée : **$f_\omega$ est un endomorphisme antisymétrique.**

### Q38
#### Solution
En coordonnées dans la base canonique, la première composante du double produit vectoriel vaut
$$
\begin{aligned}
\bigl(x\wedge(y\wedge z)\bigr)_1
&=x_2(y_1z_2-y_2z_1)-x_3(y_3z_1-y_1z_3)\\
&=y_1\langle x,z\rangle-z_1\langle x,y\rangle.
\end{aligned}
$$
La permutation cyclique des indices donne les deux autres composantes. Ainsi
$$\boxed{x\wedge(y\wedge z)=\langle x,z\rangle y-\langle x,y\rangle z}$$

### Q39
#### Solution
Comme $\omega$ est fixe,
$$
\begin{aligned}
\frac{\mathrm d}{\mathrm dt}\langle X,\omega\rangle
&=\langle\omega\wedge X,\omega\rangle+\langle X,\omega\rangle\langle v,\omega\rangle\\
&=0.
\end{aligned}
$$
Le premier terme est nul par orthogonalité du produit vectoriel à $\omega$, le second par hypothèse sur $v$. Ainsi **$\langle X(t),\omega\rangle=K$**, avec $K=\langle X(0),\omega\rangle$.

### Q40
#### Solution
En développant $\|X-a\|^2$ avec $a=\alpha(\omega+\omega\wedge v)$ et en utilisant Q39, on obtient
$$\|X-a\|^2=\|X\|^2-2\alpha\langle X,\omega\wedge v\rangle+\|a\|^2-2\alpha K.$$
La constante cherchée est donc **$C=\|a\|^2-2\alpha K$.**

### Q41
#### Solution
La dérivée du membre de droite de Q40 vaut $2\langle X',X\rangle-2\alpha\langle X',\omega\wedge v\rangle$. Or $\omega\wedge X$ est orthogonal à $X$. De même, $v$ est orthogonal à $\omega\wedge v$. En substituant l’expression de $X'$, il reste
$$\boxed{\frac{\mathrm d}{\mathrm dt}\|X-a\|^2=2\langle X,\omega\rangle\langle X,v\rangle-2\alpha\langle\omega\wedge X,\omega\wedge v\rangle}$$

### Q42
#### Solution
Le produit mixte est invariant par permutation cyclique, donc
$$
\begin{aligned}
\langle\omega\wedge X,\omega\wedge v\rangle
&=\det(\omega,X,\omega\wedge v)\\
&=\det(X,\omega\wedge v,\omega)\\
&=\langle X,(\omega\wedge v)\wedge\omega\rangle.
\end{aligned}
$$
Par antisymétrie du produit vectoriel et Q38, $(\omega\wedge v)\wedge\omega=\|\omega\|^2v-\langle\omega,v\rangle\omega$. Le second terme est nul, d’où
$$\boxed{\langle\omega\wedge X,\omega\wedge v\rangle=\|\omega\|^2\langle X,v\rangle}$$

### Q43
#### Solution
Par Q39, Q41 et Q42, la dérivée de $\|X-a\|^2$ vaut $2(K-\alpha\|\omega\|^2)\langle X,v\rangle$. Elle est nulle puisque $\alpha=K/\|\omega\|^2$. Ainsi
$$\boxed{\|X(t)-a\|=\|X(0)-a\|}$$
**La trajectoire est sphérique**, de centre possible $a$ et de rayon $\|X(0)-a\|$.

## Bilan

Une relation sur $X_0$, $AX_0$ et $A^2X_0$ permet de résoudre le système sur une droite ou dans un plan stable. L’antisymétrie conserve la norme en toute dimension ; en dimension 2, elle est nécessaire pour que toutes les trajectoires soient sphériques. En dimension 3, la distance conservée dans l’exemple de III.C est mesurée au point $a$ construit à partir de $K$.
