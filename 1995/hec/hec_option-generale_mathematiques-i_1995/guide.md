# HEC Option générale — Mathématiques I 1995 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème relie deux questions : **que reste-t-il d'un vecteur après un grand nombre d'applications de $f$ ?** Et **dans quelle base peut-on décrire simplement l'action de $f$ ?** Le lien est l'espace des vecteurs fixes, $\ker(f-I)$. Sur cet espace, aucune itération ne modifie le vecteur initial. L'enjeu est d'identifier un supplémentaire et de comprendre ce qui s'y passe.

- **Partie I, Q1 à Q10.** La relation de degré deux permet de ramener toute puissance à une combinaison de $f$ et de $I$. La décomposition des vecteurs se fait ensuite suivant deux espaces propres réels.
- **Partie II, Q11 à Q28.** Une récurrence d'ordre trois fournit les coefficients de la limite. Cette fois, les deux racines autres que $1$ ne sont pas réelles. Il faut remplacer les droites propres manquantes par des plans stables, puis prouver que ces plans suffisent.

**Organisation du travail.** Les calculs des premières puissances et des inverses sont courts et peuvent être traités même si une question de convergence résiste. En II.1 (c), il faut calculer une seule des trois inconnues : chercher les deux autres ferait perdre du temps. La preuve à soigner en fin d'épreuve est celle de II.4 (c) : une fois comprise, elle sert aussi en dimension quelconque. Les raisonnements n'exigent pas de calculatrice.

## Partie I

On travaille dans $E=\mathbb R^m$. La règle de calcul est $2f^2=f+I$, avec $f^0=I$. Deux rappels seront utiles : une famille libre donne des coordonnées uniques dans son espace engendré ; un projecteur est caractérisé par l'identité $p^2=p$.

### Q1

**I.1 — Recherche de solutions particulières de (1).**

> [!INDICATION]
> Pour une homothétie, composer deux fois l'application revient à mettre son coefficient au carré. Ramener la relation à une équation scalaire.

#### Solution

Si $f=aI$, alors $f^2=a^2I$. Comme $I$ n'est pas l'endomorphisme nul, l'égalité (1) équivaut à $2a^2-a-1=0$. Or

$$2a^2-a-1=(a-1)(2a+1).$$

L'équivalence assure aussi la réciproque. Les homothéties solutions sont donc

$$\boxed{f=I\quad\text{ou}\quad f=-\tfrac12 I.}$$

### Q2

**I.2 (a) — Étude des puissances de $f$ et de son inversibilité.**

> [!INDICATION]
> Passer d'une puissance à la suivante par multiplication par $f$. À quelle étape faut-il réutiliser la relation (1) ?

> [!INDICATION]
> Pour l'unicité, soustraire deux écritures supposées d'une même puissance et utiliser l'hypothèse propre à I.2.

#### Solution

On commence par multiplier $f^2=(f+I)/2$ par $f$. On recommence pour la puissance suivante :

$$
\begin{aligned}
f^3&=\tfrac12(f^2+f)\\
&=\tfrac34 f+\tfrac14 I,\\
f^4&=\tfrac34 f^2+\tfrac14 f\\
&=\tfrac58 f+\tfrac38 I.
\end{aligned}
$$

Au rang zéro, $I=0f+I$, et au rang un, $f=f+0I$. Les couples initiaux sont donc $(0,1)$ et $(1,0)$. Supposons l'écriture obtenue au rang $n$. Alors

$$
\begin{aligned}
f^{n+1}&=a_nf^2+b_nf\\
&=\left(\tfrac12a_n+b_n\right)f+\tfrac12a_nI.
\end{aligned}
$$

Ceci construit une écriture au rang suivant. Par récurrence, il en existe une pour chaque entier naturel. Deux écritures distinctes donneraient une relation linéaire non triviale entre $f$ et $I$, exclus par hypothèse de toute telle relation. Les coefficients sont donc déterminés par

$$\boxed{(a_{n+1},b_{n+1})=\left(\tfrac12a_n+b_n,\tfrac12a_n\right).}$$

> [!METHODE]
> Distinguer la **stabilité** de $\operatorname{Vect}(f,I)$ par multiplication par $f$, qui explique l'existence, et la **liberté** de $(f,I)$, qui explique l'unicité. Pour une homothétie de Q1, la même récurrence construit encore une écriture, mais celle-ci n'est plus unique.

### Q3

**I.2 (b).**

> [!INDICATION]
> Composer la relation (1) avec une puissance quelconque de $f$, puis lire séparément les deux coefficients.

> [!INDICATION]
> Pour résoudre la récurrence scalaire, on peut soit chercher des suites géométriques, soit examiner la différence de deux termes consécutifs.

#### Solution

On obtient $2f^{n+2}=f^{n+1}+f^n$. Grâce à l'unicité de Q2, les coefficients de $f$ vérifient cette relation, et il en va de même des coefficients de $I$. Pour l'une ou l'autre des deux suites, notée $u$, on a donc

$$u_{n+2}=\tfrac12(u_{n+1}+u_n).$$

Posons $d_n=u_{n+1}-u_n$. En retranchant $u_{n+1}$ aux deux membres, on trouve $d_{n+1}=-d_n/2$. Avec $\rho=-1/2$, on a donc $d_n=(u_1-u_0)\rho^n$. La somme des différences donne, pour $n\geq1$,

$$
\begin{aligned}
u_n&=u_0+\sum_{k=0}^{n-1}d_k\\
&=u_0+(u_1-u_0)\frac{1-\rho^n}{1-\rho}.
\end{aligned}
$$

La dernière expression convient également pour $n=0$. Pour $a$, les premiers termes sont $0,1$ ; pour $b$, ils sont $1,0$. D'où

$$
\begin{aligned}
a_n&=\frac23(1-\rho^n),\\
b_n&=\frac13+\frac23\rho^n.
\end{aligned}
$$

La correction en $\rho^n$ tend vers zéro, même si elle alterne en signe. Ainsi

$$\boxed{\lim_{n\to\infty}(a_n,b_n)=\left(\tfrac23,\tfrac13\right).}$$

### Q4

**I.2 (c).**

> [!INDICATION]
> Développer le carré de l'expression obtenue pour $p$ et réduire le degré par (1). Puis revenir à la définition d'un projecteur.

#### Solution

La limite définie dans l'énoncé est $p=(2f+I)/3$. Son carré se simplifie :

$$
\begin{aligned}
p^2&=\frac{4f^2+4f+I}{9}\\
&=\frac{2(f+I)+4f+I}{9}\\
&=p.
\end{aligned}
$$

Pourquoi cette égalité suffit-elle ? Pour tout $x$, le vecteur $p(x)$ appartient à l'image de $p$ et $p(x-p(x))=0$. On a donc écrit $x$ comme somme d'un élément de l'image et d'un élément du noyau. De plus, si $v=p(w)$ appartient au noyau, alors $v=p^2(w)=p(v)$, donc $v=0$. La somme est directe : **$p$ est le projecteur sur son image dans la direction de son noyau.** Q7 identifiera ces deux espaces en fonction de $f$.

### Q5

**I.2 (d).**

> [!INDICATION]
> Isoler l'identité dans (1), puis chercher une factorisation par l'endomorphisme dont on veut l'inverse.

#### Solution

En réorganisant (1), on trouve $2f^2-f=I$. Le membre de gauche est le produit de $f$ et de $2f-I$. Ces deux facteurs commutent, car le second est un polynôme en $f$. On a donc bien un inverse des deux côtés :

$$\boxed{f^{-1}=2f-I.}$$

> [!PIEGE]
> Il ne faut pas commencer par « diviser par $f$ » : ce serait supposer l'inversibilité que l'on cherche à établir. C'est la factorisation donnant $I$ qui la prouve.

### Q6

**I.3 (a) — Étude des éléments propres de $f$ et des solutions de (1).**

> [!INDICATION]
> Appliquer la relation à un vecteur propre. Quelles sont les actions de $I$, de $f$ et de $f^2$ sur ce même vecteur ?

#### Solution

Soit $x$ un vecteur propre associé à $\lambda$. On a $f(x)=\lambda x$ et $f^2(x)=\lambda^2x$. La relation devient

$$(2\lambda^2-\lambda-1)x=0.$$

Puisque $x\ne0$, le scalaire est nul. La factorisation de Q1 donne **$\lambda=1$ ou $\lambda=-1/2$**. Ce sont des valeurs *éventuelles* : par exemple, l'identité n'a pas $-1/2$ comme valeur propre.

### Q7

**I.3 (b).**

> [!INDICATION]
> Partir d'une décomposition supposée et lui appliquer $f$. On dispose alors de deux équations vectorielles pour retrouver les deux composantes.

> [!INDICATION]
> Pour établir l'existence, repartir d'un $x$ arbitraire. Vérifier que les candidats trouvés sont annulés par les bons facteurs du polynôme de Q1.

#### Solution

Écrivons $F=\ker(f-I)$ et $G=\ker(f+\tfrac12 I)$. **Si la décomposition existe**, $f$ fixe $y\in F$ et multiplie $z\in G$ par $-1/2$. Les deux équations sont

$$
\begin{aligned}
x&=y+z,\\
f(x)&=y-\tfrac12 z.
\end{aligned}
$$

En prenant $x+2f(x)$, on élimine $z$. En prenant $x-f(x)$, on élimine $y$. Les seules composantes possibles sont

$$
\begin{aligned}
y&=\tfrac13(x+2f(x)),\\
z&=\tfrac23(x-f(x)).
\end{aligned}
$$

**Vérifions qu'elles conviennent pour tout $x$.** Leur somme vaut $x$. Or $(f-I)(2f+I)=0$ par développement et utilisation de (1). Ainsi $y$, qui est l'image de $x$ par $(2f+I)/3$, appartient à $F$. Les facteurs commutant, l'image de $I-f$ est annulée par $2f+I$, donc $z\in G$.

La décomposition existe et les formules la rendent unique. On a **$E=F\oplus G$**, et la composante sur $F$ est précisément $p(x)$. Par conséquent, **$p$ projette sur $F$ dans la direction $G$**. En réunissant des bases des deux espaces, on obtient une base de vecteurs propres : $f$ est diagonalisable.

> [!METHODE]
> Dans une preuve de somme directe par calcul des composantes, la résolution du système établit d'abord « au plus une décomposition ». C'est la vérification d'appartenance aux deux sous-espaces qui établit « au moins une ».

### Q8

**I.3 (c).**

> [!INDICATION]
> Dans la somme directe précédente, la dimension d'un espace détermine celle de l'autre. Lire ensuite la matrice en appliquant $f$ à chaque vecteur de la base proposée.

#### Solution

Avec $r=\dim F$, on a $\dim G=m-r$. Si $r=0$, tout vecteur est dans $G$, donc **$f=-I/2$**. Si $r=m$, tout vecteur est fixé, donc **$f=I$**.

Dans les autres cas, les $r$ premières colonnes décrivent l'identité sur $F$ et les $m-r$ autres décrivent $-I/2$ sur $G$. Aucun vecteur de la base n'a d'image dans l'autre bloc. On obtient

$$M=\begin{pmatrix}I_r&0\\0&-\tfrac12 I_{m-r}\end{pmatrix}.$$

### Q9

**I.3 (d).**

> [!INDICATION]
> Une égalité entre les deux matrices diagonales par blocs se vérifie séparément sur chaque bloc.

#### Solution

Sur le premier bloc, élever l'identité au carré ou lui ajouter l'identité puis diviser par deux donne la même identité. Sur le second, on compare le carré de $-1/2$, qui est $1/4$, à la demi-somme de $-1/2$ et $1$, également $1/4$. Les deux membres de l'égalité demandée valent donc

$$\begin{pmatrix}I_r&0\\0&\tfrac14 I_{m-r}\end{pmatrix}.$$

Cela prouve la réciproque : **tout choix d'une telle matrice dans une base définit un endomorphisme solution.**

### Q10

**I.3 (e).**

> [!INDICATION]
> Traduire l'annulation d'un produit en inclusion d'une image dans un noyau. Pour l'inclusion inverse, comparer les dimensions plutôt que de chercher un antécédent.

#### Solution

En développant le produit demandé, on retrouve exactement (1) :

$$
\begin{aligned}
\left(f+\tfrac12 I\right)(f-I)&=f^2-\tfrac12 f-\tfrac12 I\\
&=0.
\end{aligned}
$$

Pour tout $x$, le vecteur $(f-I)x$ appartient donc à $G$. D'autre part, le théorème du rang appliqué à $f-I$ donne

$$\dim\operatorname{Im}(f-I)=m-\dim F.$$

D'après Q7, le membre de droite est $\dim G$. L'inclusion est donc une égalité, et l'on peut décrire la limite sans mentionner la seconde valeur propre : **$p$ projette sur $\ker(f-I)$ dans la direction $\operatorname{Im}(f-I)$.**

## Partie II

La relation (2) définit le terme suivant d'une suite à partir de trois termes consécutifs. Trois valeurs initiales déterminent donc toute la suite. Pour les endomorphismes, c'est désormais la relation (3), $3f^3=f^2+f+I$, qui permet de réduire le degré des puissances.

### Q11

**II.1 (a) — Étude d'une suite récurrente.**

> [!INDICATION]
> Ramener l'équation à un polynôme nul. Chercher d'abord une racine évidente du polynôme de degré trois.

#### Solution

Après multiplication par $3$, le polynôme à annuler est $P(r)=3r^3-r^2-r-1$. On vérifie que $P(1)=0$. La division par $r-1$ donne

$$P(r)=(r-1)H(r),\qquad H(r)=3r^2+2r+1.$$

Le discriminant du second facteur est $4-12=-8$. Il fournit deux racines non réelles, que nous notons

$$
\begin{aligned}
\alpha&=\frac{-1+i\sqrt2}{3},\\
\bar\alpha&=\frac{-1-i\sqrt2}{3}.
\end{aligned}
$$

**Les trois solutions sont $1,\alpha,\bar\alpha$.** En particulier, elles sont distinctes.

### Q12

**II.1 (b).**

> [!INDICATION]
> Tester la relation au rang zéro, puis vérifier que cette seule condition suffit à tous les rangs pour une suite de la forme demandée.

#### Solution

La suite $u_n=r^n$ commence par $1,r,r^2,r^3$. La relation au rang zéro est donc précisément $3r^3=r^2+r+1$. Inversement, si cette égalité est vraie, sa multiplication par $r^n$ donne

$$3r^{n+3}=r^{n+2}+r^{n+1}+r^n.$$

La condition est nécessaire et suffisante. Les suites de la forme demandée sont **$(1)$, $(\alpha^n)$ et $(\bar\alpha^n)$**. C'est parce que (2) est linéaire que l'on pourra ensuite combiner ces trois solutions.

### Q13

**II.1 (c).**

> [!INDICATION]
> Dans la combinaison des trois lignes indiquée par le sujet, examiner les coefficients de $y$ et de $z$ à la lumière de la factorisation de Q11.

> [!INDICATION]
> Une fois $x$ fixé, utiliser seulement les deux premières lignes pour déterminer si $y,z$ existent et sont uniques. Pour la suite elle-même, comparer trois valeurs initiales et une récurrence.

#### Solution

On veut ajuster une combinaison des trois suites de Q12 aux valeurs initiales :

$$
\begin{cases}
x+y+z=u_0,\\
x+\alpha y+\bar\alpha z=u_1,\\
x+\alpha^2y+\bar\alpha^2z=u_2.
\end{cases}
$$

Dans trois fois la troisième ligne, plus deux fois la deuxième, plus la première, le coefficient de $y$ est $H(\alpha)$ et celui de $z$ est $H(\bar\alpha)$. Tous deux sont nuls. Il reste $6x$ à gauche, d'où

$$x=\frac{3u_2+2u_1+u_0}{6}.$$

Fixons cette valeur. Les deux premières équations en $y,z$ ont pour matrice

$$\begin{pmatrix}1&1\\\alpha&\bar\alpha\end{pmatrix}.$$

Son déterminant est $\bar\alpha-\alpha\ne0$. Il existe donc un unique couple $y,z$ vérifiant ces deux lignes. Si $v_2$ désigne alors le membre de gauche de la troisième ligne, la combinaison précédente donne $3v_2+2u_1+u_0=6x$. Le choix de $x$ entraîne $v_2=u_2$. On a bien prouvé l'existence et l'unicité pour **les trois** lignes.

Posons $v_n=x+\alpha^ny+\bar\alpha^nz$. Cette suite vérifie (2) par linéarité. Par construction, elle coïncide avec $u$ aux trois premiers rangs. Si les termes coïncident aux rangs $n,n+1,n+2$, les mêmes trois nombres servent à calculer le terme de rang $n+3$, qui coïncide donc aussi. Par récurrence,

$$u_n=x+\alpha^ny+\bar\alpha^nz.$$

Enfin, $|\alpha|^2=(1+2)/9=1/3$. Les deux racines conjuguées ont le même module $1/\sqrt3$, strictement inférieur à $1$. Les deux termes non constants tendent donc vers zéro, même lorsque les données initiales sont complexes. Ainsi

$$\boxed{\lim_{n\to\infty}u_n=\frac{u_0+2u_1+3u_2}{6}.}$$

> [!METHODE]
> On peut contrôler les poids de la limite sans refaire le système. La quantité $S_n=u_n+2u_{n+1}+3u_{n+2}$ est constante : la différence $S_{n+1}-S_n$ s'annule par (2). Une fois la convergence établie, cette constante vaut six fois la limite. L'invariance, à elle seule, n'aurait pas prouvé la convergence.

### Q14

**II.2 (a) — Étude des puissances de $f$ et de son inversibilité.**

> [!INDICATION]
> Reprendre le passage du rang $n$ au rang $n+1$ de Q2. Cette fois, ranger les coefficients dans l'ordre $f^2,f,I$.

#### Solution

L'hypothèse de II.2 est la liberté de $(I,f,f^2)$. Pour lire les données initiales sans intervertir $a_n$ et $c_n$, écrivons les coefficients de $f^n$ dans l'ordre de l'énoncé :

| $n$ | $a_n$ devant $f^2$ | $b_n$ devant $f$ | $c_n$ devant $I$ |
|---|---:|---:|---:|
| $0$ | $0$ | $0$ | $1$ |
| $1$ | $0$ | $1$ | $0$ |
| $2$ | $1$ | $0$ | $0$ |

Supposons une écriture disponible au rang $n$. La multiplication par $f$ donne

$$f^{n+1}=a_nf^3+b_nf^2+c_nf.$$

On répartit $a_nf^3$ entre les trois puissances de degré au plus deux en utilisant (3). Les autres termes sont déjà du bon degré. On obtient

$$
\begin{aligned}
a_{n+1}&=b_n+\tfrac13a_n,\\
b_{n+1}&=c_n+\tfrac13a_n,\\
c_{n+1}&=\tfrac13a_n.
\end{aligned}
$$

L'initialisation et ce passage prouvent l'existence par récurrence. La liberté de $(f^2,f,I)$ assure **l'unicité** du triplet à chaque rang.

### Q15

**II.2 (b).**

> [!INDICATION]
> Plutôt que d'éliminer deux suites dans les trois équations de Q14, partir directement de (3) composée avec $f^n$. Quelle question donne ensuite la limite à partir du tableau initial ?

#### Solution

La relation sur les puissances est

$$3f^{n+3}=f^{n+2}+f^{n+1}+f^n.$$

Les coefficients de $f^2$ des deux côtés sont égaux : cela donne (2) pour la suite $(a_n)$. La même identification sur $f$ puis sur $I$ donne (2) pour $(b_n)$ et $(c_n)$.

On lit maintenant **les colonnes** du tableau de Q14. Pour la suite $a$, seul le troisième terme initial vaut $1$ : son poids dans la limite de Q13 est $3/6$. Pour $b$, seul le deuxième terme initial vaut $1$, de poids $2/6$. Pour $c$, c'est le premier, de poids $1/6$. D'où

$$\boxed{(a,b,c)=\left(\tfrac12,\tfrac13,\tfrac16\right).}$$

La somme vaut $1$, ce qui est cohérent avec le fait que sur un vecteur fixé par $f$, chaque puissance agit comme l'identité.

### Q16

**II.2 (c).**

> [!INDICATION]
> Reconnaître dans le numérateur de $q$ un facteur du polynôme de Q11. Avant de développer un carré de degré quatre, calculer le produit de ce facteur par $f-I$.

#### Solution

Les limites précédentes donnent $q=(3f^2+2f+I)/6$, soit $q=H(f)/6$. La factorisation de Q11 peut être évaluée en $f$ :

$$
\begin{aligned}
(f-I)H(f)&=3f^3-f^2-f-I\\
&=0.
\end{aligned}
$$

En divisant par $6$, on voit que $(f-I)q=0$ : **tout vecteur de l'image de $q$ est fixé par $f$**. En notation de composition, $fq=q$, et une seconde composition donne $f^2q=q$. Calculons alors

$$
\begin{aligned}
q^2&=\tfrac16(3f^2q+2fq+q)\\
&=\tfrac16(3q+2q+q)\\
&=q.
\end{aligned}
$$

C'est le critère de Q4 : **$q$ est un projecteur.** L'argument ne demande aucune indépendance linéaire ; il vaut dès que (3) est satisfaite.

### Q17

**II.2 (d).**

> [!INDICATION]
> Reprendre la méthode de Q5 : faire passer le terme constant d'un côté de la relation et factoriser l'autre côté.

#### Solution

La relation $3f^3-f^2-f=I$ se factorise sous la forme $f(3f^2-f-I)=I$. Comme $f$ commute avec chacun des termes entre parenthèses, le produit vaut aussi $I$ dans l'autre ordre. On a donc

$$\boxed{f^{-1}=3f^2-f-I.}$$

### Q18

**II.3 (a) — Étude du projecteur $q$.**

> [!INDICATION]
> Revenir au polynôme scalaire satisfait par une valeur propre. Si une base réelle de vecteurs propres existe, comment $f$ agit-il sur cette base ?

#### Solution

Pour $f(x)=\lambda x$ avec $x\ne0$, la relation $P(f)=0$ donne $P(\lambda)x=0$. La seule racine réelle de $P$ est $1$, car le facteur $H$ a un discriminant négatif. **La seule valeur propre réelle possible est donc $1$** ; cela ne dit pas qu'elle existe pour tout $f$.

Si $f$ est diagonalisable sur $\mathbb R$, tous les vecteurs d'une base sont alors fixés. Par linéarité, $f=I$. Réciproquement, l'identité est diagonalisable, et les deux membres de (3) valent $I$ pour $f=I$. **La réponse à la question d'existence est donc oui, pour la seule identité.**

> [!PIEGE]
> L'indépendance de $I,f,f^2$ était supposée « dans cette question », c'est-à-dire en II.2. La conserver en II.3 ferait écarter à tort la solution $f=I$.

### Q19

**II.3 (b).**

> [!INDICATION]
> Appliquer $H(f)$ à $y+z$. Son action sur un vecteur fixé se calcule en évaluant un polynôme scalaire ; son action sur le second sous-espace est donnée par définition.

> [!INDICATION]
> Pour la réciproque, utiliser les identités de Q16 afin de vérifier que $q(x)$ et $x-q(x)$ appartiennent aux espaces voulus.

#### Solution

Posons $F=\ker(f-I)$ et $K=\ker H(f)$. Supposons d'abord $x=y+z$ comme dans le sujet. Sur $y$, les trois applications $f^2,f,I$ ont la même valeur $y$ ; ainsi $H(f)y=6y$. Sur $z$, on a $H(f)z=0$. Il s'ensuit que $H(f)x=6y$. Les composantes imposées sont

$$
\begin{aligned}
y&=\frac{3f^2(x)+2f(x)+x}{6},\\
z&=\frac{5x-2f(x)-3f^2(x)}{6}.
\end{aligned}
$$

Prenons maintenant un $x$ arbitraire. La première formule est $y=q(x)$, donc $y\in F$ puisque $fq=q$. Pour le second vecteur, on a

$$
\begin{aligned}
H(f)(x-q(x))&=6\bigl(q(x)-q^2(x)\bigr)\\
&=0.
\end{aligned}
$$

Ainsi $z=x-q(x)$ appartient à $K$. L'existence est prouvée, et l'unicité résulte des formules nécessaires obtenues au départ. En conclusion,

$$\boxed{\mathbb R^m=\ker(f-I)\oplus\ker(3f^2+2f+I).}$$

**Le projecteur sur le premier terme dans la direction du second est $q$**, car il renvoie exactement la composante $y$. Le dénominateur $6$ de ce projecteur s'explique aussi par la valeur $H(1)=6$ : il faut que le projecteur fixe les vecteurs déjà dans $F$.

### Q20

**II.3 (c).**

> [!INDICATION]
> Dans Q16, les deux facteurs du produit pouvaient être permutés. Exploiter maintenant l'autre ordre, puis appliquer le théorème du rang à la bonne application.

#### Solution

Le calcul demandé est

$$
\begin{aligned}
(3f^2+2f+I)(f-I)&=3f^3-f^2-f-I\\
&=0.
\end{aligned}
$$

Cela signifie que tout vecteur de l'image de $f-I$ appartient à $K$. Pour passer à l'égalité, le théorème du rang pour $f-I$ donne à cette image la dimension $m-\dim F$. Or la somme directe de Q19 donne exactement la même dimension pour $K$. D'où

$$\boxed{\ker(3f^2+2f+I)=\operatorname{Im}(f-I).}$$

La description de la limite est maintenant la même qu'en partie I : on garde le vecteur fixe et on élimine la composante située dans l'image de $f-I$.

### Q21

**II.4 (a) — Étude des solutions de (3).**

> [!INDICATION]
> Il faut montrer deux choses : que l'image de $e_1$ reste dans le noyau étudié, et qu'elle ne peut pas être colinéaire à $e_1$. Pour la seconde, examiner ce que deviendrait $H(f)e_1$.

#### Solution

On garde $K=\ker H(f)$. Pour tout $v\in K$, on a $H(f)f(v)=f(H(f)v)=0$, donc $f(v)\in K$. Autrement dit, **$K$ est stable par $f$**.

Prenons $e_1\ne0$ dans $K$. En cas de liaison, il existerait $t\in\mathbb R$ tel que $f(e_1)=te_1$. On obtiendrait alors

$$H(f)e_1=(3t^2+2t+1)e_1.$$

Le membre de gauche est nul, alors que le polynôme scalaire ne s'annule sur aucun réel et que $e_1\ne0$. Cette contradiction prouve la liberté de $(e_1,f(e_1))$. On a donc **$\dim K\geq2$ si $K\ne\{0\}$**. Il s'agit bien d'une borne large ; la dimension deux est possible.

### Q22

**II.4 (b).**

> [!INDICATION]
> En dimension deux, comparer la borne précédente à la dimension ambiante. Dans le cas non trivial, former les colonnes de la matrice dans la base fournie par Q21.

#### Solution

Puisque $F$ et $K$ sont supplémentaires, les cas possibles sont les suivants.

- **$\dim K=0$, $\dim F=2$.** Tous les vecteurs sont fixés ; la matrice est $I_2$.
- **$\dim K=2$, $\dim F=0$.** Choisissons $e_1\ne0$. Le couple libre $(e_1,f(e_1))$ est une base. La première image est le second vecteur de base. Pour la seconde image, la relation sur $K$ donne
  $$f^2(e_1)=-\tfrac13e_1-\tfrac23 f(e_1).$$

Dans ce dernier cas, on lit les deux colonnes :

$$B=\begin{pmatrix}0&-\tfrac13\\1&-\tfrac23\end{pmatrix}.$$

Les deux cas sont réalisés. L'identité convient ; pour le second, on vérifie $3B^2+2B+I_2=0$ en multipliant les matrices, d'où $P(B)=0$. Enfin, un vecteur propre réel de $B$ donnerait une racine réelle de $H$, ce qui est impossible. **Le bloc $B$ n'est donc pas diagonalisable sur $\mathbb R$.**

> [!METHODE]
> Dans une base de la forme $(v,f(v))$, la première colonne se lit sans calcul. La seconde est donnée par l'expression de $f^2(v)$, et non par les coordonnées de $f(v)$ une deuxième fois.

### Q23

**II.4 (c).**

> [!INDICATION]
> À chaque vecteur non nul de $K$, associer le plan qu'il engendre avec son image. Vérifier que ce plan est stable.

> [!INDICATION]
> Si deux plans stables ont un vecteur non nul en commun, que contient encore leur intersection d'après Q21 ?

#### Solution

Pour $v\in K\setminus\{0\}$, notons $D(v)=\operatorname{Vect}(v,f(v))$. C'est un plan. L'image du premier générateur est le second ; l'image du second reste dans le plan puisque

$$f^2(v)=-\tfrac13 v-\tfrac23 f(v).$$

Considérons $D(e_1)$ et $D(e_2)$. L'hypothèse de liberté sur les trois premiers vecteurs signifie que $e_2\notin D(e_1)$. Si l'intersection des plans contenait un vecteur non nul $w$, elle contiendrait aussi $f(w)$, car les deux plans sont stables. D'après Q21, $w,f(w)$ sont indépendants. Dans le plan $D(e_2)$, ils forment donc une base. Le plan entier serait contenu dans $D(e_1)$, ce qui contredit le choix de $e_2$.

L'intersection est ainsi réduite à zéro. La réunion des deux bases de plans est une famille libre, donc

$$\boxed{\dim K>2\ \Longrightarrow\ \dim K\geq4.}$$

Là encore, la conclusion n'est pas stricte : sur $\mathbb R^4$, deux blocs $B$ fournissent un exemple avec $\dim K=4$.

> [!PIEGE]
> Savoir que chaque couple est libre ne suffit pas à prouver que la réunion des deux couples l'est. L'étape décisive est la preuve que les deux plans ont une intersection nulle.

### Q24

**II.4 (d).**

> [!INDICATION]
> Tester les dimensions de $K$ entre zéro et trois en utilisant successivement Q21 et Q23. Compléter ensuite une base de $K$ dans le supplémentaire déjà identifié.

#### Solution

Une dimension strictement positive est au moins deux. Si elle était strictement supérieure à deux, elle serait au moins quatre, ce qui est impossible dans $\mathbb R^3$. Il reste deux possibilités :

- $(\dim K,\dim F)=(0,3)$ : la matrice est $I_3$ ;
- $(\dim K,\dim F)=(2,1)$ : on choisit $(e_1,f(e_1))$ dans $K$ et un troisième vecteur non nul dans $F$.

Dans la seconde base, les deux premières colonnes reproduisent le bloc $B$ ; le troisième vecteur est fixé. On obtient

$$\begin{pmatrix}0&-\tfrac13&0\\1&-\tfrac23&0\\0&0&1\end{pmatrix}.$$

Cette matrice vérifie (3) puisque chaque bloc le fait. Elle a cette fois une valeur propre réelle, mais cela ne suffit pas pour la diagonalisation : le seul espace propre réel est $F$, de dimension un. **Elle n'est pas diagonalisable sur $\mathbb R$.**

### Q25

**II.4 (e).**

> [!INDICATION]
> En dimension quatre, un cas supplémentaire apparaît quand le sous-espace $K$ occupe tout l'espace. Quelle question donne alors les quatre vecteurs d'une base adaptée ?

#### Solution

Les dimensions un et trois pour $K$ sont exclues par les mêmes arguments qu'en Q24. Si $\dim K=2$, un seul couple engendre $K$ ; si $\dim K=4$, on choisit un second vecteur hors du premier plan et Q23 fournit un deuxième couple. On complète, s'il y a lieu, par une base de $F$. Voici les trois résultats dans l'ordre $(\dim K,\dim F)$ :

- **$(0,4)$** : la matrice est $I_4$ ;
- **$(2,2)$** : dans une base commençant par le couple, la matrice est
  $$\begin{pmatrix}B&0\\0&I_2\end{pmatrix};$$
- **$(4,0)$** : dans une base formée des deux couples, la matrice est
  $$\begin{pmatrix}B&0\\0&B\end{pmatrix}.$$

Chaque possibilité est effective : le polynôme $P$ s'annule sur le bloc $B$ et sur une identité. Dans les deux derniers cas, l'espace des vecteurs fixes n'est pas tout $\mathbb R^4$. Par Q18, **ces deux matrices ne sont pas diagonalisables sur $\mathbb R$**.

### Q26

**II.4 (f).**

> [!INDICATION]
> Reprendre la preuve d'intersection de Q23 en remplaçant le premier plan par tout le sous-espace déjà construit. Quelle propriété de ce sous-espace faut-il conserver ?

> [!INDICATION]
> Pour la parité, regarder ce qui se passe tant que les couples ne forment pas encore une base. Expliquer pourquoi le procédé s'arrête.

#### Solution

Dans cette question, la lettre $q$ désigne aussi un nombre de couples ; appelons cet entier $s$. L'espace $W$ engendré par les $2s$ vecteurs déjà choisis a dimension $2s$ puisqu'ils sont libres. Il est stable : il est la somme des plans stables $D(e_j)$ pour $1\leq j\leq s$.

Si $\dim K>2s$, choisissons $v=e_{s+1}$ dans $K$ hors de $W$. L'intersection $W\cap D(v)$ est stable. Si elle contenait $w\ne0$, elle contiendrait aussi $f(w)$. Ces deux vecteurs indépendants engendreraient tout $D(v)$ ; il en résulterait $v\in W$, ce qui est exclu. Ainsi $W+D(v)$ est une somme directe. Ajouter $v$ et $f(v)$ à la famille donne bien **$2s+2$ vecteurs libres dans $K$**.

Si $K$ est nul, sa dimension est paire. Sinon, on commence par Q21 avec un couple. Tout espace engendré qui n'est pas encore $K$ peut être agrandi de deux dimensions par la construction précédente. On ne peut pas continuer indéfiniment, car $\dim K\leq m$. À l'arrêt, on a nécessairement une base de $K$, composée uniquement de couples. **La dimension de $K$ est donc paire.**

> [!METHODE]
> La parité ne vient pas seulement de l'existence d'un premier plan stable. Elle vient du fait qu'à chaque étape incomplète on peut ajouter **un plan entier en somme directe**, et non un vecteur isolé.

### Q27

**II.4 (g).**

> [!INDICATION]
> Ordonner la base par couples, sans séparer les $e_j$ de leurs images. Que devient ensuite la matrice sur les derniers vecteurs de la base demandée ?

#### Solution

Écrivons $\dim K=2r$. La construction précédente fournit une base de $K$ de la forme

$$(e_1,f(e_1),\ldots,e_r,f(e_r)).$$

Sur chaque couple, on retrouve les deux colonnes calculées en Q22. Comme chaque plan est stable, il n'y a aucun coefficient reliant un couple aux autres. Ajoutons à la fin les $m-2r$ vecteurs d'une base de $F$. Ces vecteurs sont fixés et apportent un bloc identité. Dans cette base de $E$,

$$\boxed{M=\operatorname{diag}\bigl(\underbrace{B,\ldots,B}_{r\ \mathrm{blocs}},I_{m-2r}\bigr).}$$

Pour $r=0$, seul subsiste le bloc identité. Pour $2r=m$, la partie identité est absente. Le nombre de blocs $B$ ne dépend pas des choix de vecteurs : c'est la moitié de la dimension du noyau de $H(f)$.

### Q28

**II.4 (h).**

> [!INDICATION]
> Ne pas calculer le cube de toute la matrice. Utiliser l'écriture factorisée du polynôme et chercher, sur chaque type de bloc, quel facteur s'annule.

#### Solution

Sur le bloc identité, c'est le facteur $X-1$ qui s'annule. Sur le bloc $B$, on peut contrôler le calcul quadratique directement :

$$B^2=\begin{pmatrix}-\tfrac13&\tfrac29\\-\tfrac23&\tfrac19\end{pmatrix}.$$

En ajoutant $2B+I_2$ à $3B^2$, on trouve la matrice nulle : c'est donc le facteur $H$ qui s'annule. Dans les deux cas, le produit $P(X)=(X-1)H(X)$ est nul lorsqu'on l'évalue sur le bloc.

Les puissances d'une matrice diagonale par blocs se calculent bloc par bloc. On en déduit $P(M)=0$, autrement dit

$$\boxed{M^3=\tfrac13(M^2+M+I_m).}$$

La classification est complète dans les deux sens : tout endomorphisme solution a une telle matrice dans une base convenable, et toute matrice de cette forme définit une solution.

## Bilan

- **Pour calculer les puissances**, utiliser la relation sur $f$ de deux façons : multiplier par $f$ pour passer aux coefficients suivants, puis composer avec $f^n$ pour obtenir une récurrence scalaire sur chaque coefficient. La seconde opération évite des éliminations inutiles entre suites.
- **Pour trouver le projecteur**, isoler le facteur du polynôme autre que $X-1$. En partie II, $H(f)$ annule $K$ et multiplie les vecteurs fixes par $H(1)$. La division par $H(1)$ donne précisément la projection voulue. Les formules polynomiales et les récurrences construites restent valables sans hypothèse de liberté ; c'est l'unicité des coefficients qui utilisait cette hypothèse.
- **Pour déterminer la direction de la projection**, un produit nul donne l'inclusion de $\operatorname{Im}(f-I)$ dans un noyau ; la somme directe et le théorème du rang donnent l'égalité. Il ne faut pas supposer que l'image et le noyau d'un endomorphisme quelconque sont supplémentaires.
- **Pour construire la base réelle**, la distinction décisive est celle entre une racine réelle et un facteur quadratique sans racine réelle. En partie I, des bases d'espaces propres suffisent. En partie II, c'est la preuve que chaque nouveau plan rencontre trivialement l'espace déjà construit qui permet de passer des exemples en petites dimensions au cas général.
