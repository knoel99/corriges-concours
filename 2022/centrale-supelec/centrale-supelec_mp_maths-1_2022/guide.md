# Centrale-Supélec MP — Maths 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/23c6bfee059e59bcc585b9aaff9b97cc2dd3b71d#diff-3f913c8c05ab07fe4db1a14d30e8c9b94749a686104205e8aa0bcffbdcedfd37) |

## Présentation du sujet

Une application linéaire de déterminant 1 peut-elle faire entrer la boule unité dans un cylindre très fin ? Oui, pourvu qu’il reste des directions où l’on puisse dilater. L’intérêt du sujet est de découvrir une quantité qui interdit cette opération lorsqu’elle aussi doit être conservée : la forme bilinéaire $b_s$. Le problème en construit les outils avant de revenir aux boules et aux cylindres.

- **I (Q1–Q2)** : reconnaître une matrice à partir de sa forme bilinéaire ; construire une racine carrée symétrique positive par le théorème spectral.
- **II (Q3–Q17)** : passer de la forme abstraite à ses orthogonaux, puis à la matrice standard $J$ et à l’équation du groupe symplectique.
- **III (Q18–Q42)** : lever l’ambiguïté de signe sur le déterminant. La première preuve sépare un facteur orthogonal et un facteur symétrique positif. La seconde construit une décomposition en transformations élémentaires, les transvections.
- **IV (Q43–Q49)** : traduire les inclusions de boules ou de cylindres en inégalités sur des normes. Cette partie peut être abordée sans avoir réussi la récurrence de III.D.

**Organisation possible sur 4 heures.** Consacrer 60 minutes à I–II, 55 minutes à Q18–Q26, 75 minutes à III.D, 40 minutes à IV et garder 10 minutes de relecture. Les questions sur les noyaux, les blocs de matrices et les premières transvections sont courtes dès que l’on écrit les définitions. Q24, Q36 et Q40 méritent davantage de recherche. La calculatrice est autorisée mais aucun calcul numérique n’est nécessaire.

## Partie I — Préliminaires

Deux procédés vont servir à plusieurs reprises : tester une identité sur des vecteurs de base, et choisir une base orthonormée dans laquelle un problème matriciel devient scalaire.

### Q1
> [!INDICATION]
> Comment lire un coefficient d’une matrice en lui appliquant une colonne à droite et une ligne à gauche ?

#### Solution

Soient $e_i,e_j$ deux colonnes canoniques. Le produit $Ae_j$ sélectionne la colonne $j$ ; le produit à gauche par $e_i^\top$ en sélectionne la ligne $i$. L’hypothèse appliquée à ce couple donne donc $a_{ij}=b_{ij}$. On dispose de tous les couples d’indices, donc **$A=B$.**

> [!PIEGE]
> Tester seulement $X=Y$ ne suffirait pas : pour toute matrice antisymétrique réelle $K$, le scalaire $X^\top KX$ est nul. L’hypothèse porte sur deux colonnes indépendamment choisies.

### Q2
> [!INDICATION]
> Reconnaître un carré de norme dans la forme quadratique associée à $M^\top M$. Où intervient l’inversibilité de $M$ ?

> [!INDICATION]
> Utiliser le théorème spectral avant de chercher une racine carrée.

#### Solution

Posons $H=M^\top M$. Cette matrice est symétrique réelle, donc diagonalisable dans une base orthonormée réelle. Si $v$ est un vecteur propre unitaire de valeur propre $\lambda$, alors
$$\begin{aligned}
\lambda&=v^\top Hv\\
&=(Mv)^\top Mv\\
&=\|Mv\|^2.
\end{aligned}$$
Le vecteur $Mv$ est non nul car $M$ est inversible : $\lambda$ est donc strictement positive.

Soit $P$ la matrice orthogonale des vecteurs de la base propre et soient $\lambda_i$ les valeurs propres correspondantes. Dans cette base, prenons la matrice diagonale $D=\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})$. Dans la base initiale, cela définit $S=PDP^\top$. Cette matrice est symétrique et ses valeurs propres sont les nombres $\sqrt{\lambda_i}>0$. Comme $P^\top P=I_n$, son carré est $PD^2P^\top$, c’est-à-dire **$M^\top M$.**

> [!METHODE]
> Prendre des racines carrées sur une diagonale de valeurs propres, et non coefficient par coefficient dans la matrice initiale. Ici, on demande l’existence de $S$, pas son unicité.

## Partie II — Objets symplectiques

La non-dégénérescence d’une forme signifie qu’aucun vecteur non nul n’est orthogonal à **tout** l’espace. Elle ne dit pas qu’un vecteur non nul ne peut pas être orthogonal à lui-même. Cette distinction explique les premières propriétés de $F^\omega$.

## II.A — Structure d’espace vectoriel symplectique réel

### Q3
> [!INDICATION]
> Échanger les deux arguments dans la définition de l’antisymétrie, lorsqu’ils sont égaux.

#### Solution

Pour un vecteur $x$ fixé, l’antisymétrie dit que le réel $\omega(x,x)$ est égal à son opposé. Ainsi $2\omega(x,x)=0$ et, sur $\mathbb R$,
$$\boxed{\omega(x,x)=0}$$

### Q4
> [!INDICATION]
> Pour $y$ fixé, de quel type d’ensemble relève la condition $\omega(x,y)=0$ sur l’inconnue $x$ ?

#### Solution

La bilinéarité donne une forme linéaire $x\mapsto\omega(x,y)$ pour chaque $y$. Imposer son annulation pour tous les $y$ de $F$ revient à prendre une intersection :
$$F^\omega=\bigcap_{y\in F}\ker\big(x\mapsto\omega(x,y)\big).$$
Une intersection de sous-espaces vectoriels étant un sous-espace vectoriel, **$F^\omega$ est un sous-espace de $E$.**

### Q5
> [!INDICATION]
> Examiner l’exemple d’un sous-espace de dimension 1 en utilisant Q3.

#### Solution

Prenons $a\ne0$ et posons $F=\mathbb R a$. Tout vecteur de $F$ est orthogonal à tout autre vecteur de $F$, car $\omega(sa,ta)=st\,\omega(a,a)=0$. Ainsi $F$ est inclus dans $F^\omega$. Leur intersection est $F$, non réduit à zéro : **la somme n’est pas nécessairement directe.**

> [!PIEGE]
> Dans un espace euclidien, la positivité du produit scalaire rend impossible un tel exemple. Ce n’est pas la seule non-dégénérescence qui fait de l’orthogonal euclidien un supplémentaire.

### Q6
> [!INDICATION]
> Identifier le noyau de $d_\omega$. Pour comparer les dimensions, se demander quelles valeurs déterminent une forme linéaire.

#### Solution

Notons $E^*=\mathcal L(E,\mathbb R)$. La linéarité dans le second argument assure que $d_\omega(x)$ appartient bien à $E^*$ ; la linéarité dans le premier assure que $d_\omega$ est linéaire. Or $d_\omega(x)=0$ signifie que $\omega(x,y)=0$ pour **tout** $y\in E$. Par non-dégénérescence, cela impose $x=0$.

Pour tout espace réel $H$ de dimension finie $d$, choisissons une base $(h_1,\ldots,h_d)$. L’application $\ell\mapsto(\ell(h_1),\ldots,\ell(h_d))$ est linéaire. Les valeurs sur la base peuvent être fixées librement et déterminent la forme linéaire. L’application est donc bijective de $\mathcal L(H,\mathbb R)$ sur $\mathbb R^d$.

On obtient $\dim\mathcal L(H,\mathbb R)=d$. Appliqué à $E$, ce calcul montre que la source et le but de $d_\omega$ ont la même dimension. Comme $d_\omega$ est injective, **c’est un isomorphisme.**

### Q7
> [!INDICATION]
> Partir d’une forme sur $F$ dont on veut construire un antécédent. Sur quels vecteurs reste-t-il à choisir ses valeurs ?

#### Solution

Prenons $h\in F^*$ et choisissons un supplémentaire $G$ de $F$ dans $E$, par le théorème de la base incomplète. Tout $x\in E$ admet une décomposition unique $x=y+z$, avec $y\in F$ et $z\in G$. Définissons $\ell(x)=h(y)$. C’est une forme linéaire, comme composée de la projection sur $F$ parallèlement à $G$ et de $h$. Pour $x\in F$, la composante $z$ est nulle et $\ell(x)=h(x)$. Ainsi $r_F(\ell)=h$, d’où **la surjectivité.**

### Q8
> [!INDICATION]
> Écrire ce que signifie « la restriction de $\omega(x,\cdot)$ est la forme nulle ». Calculer ensuite le rang de la composée à partir de son espace d’arrivée.

#### Solution

Le vecteur $x$ est dans le noyau de la composée exactement lorsque $\omega(x,y)=0$ pour tout $y\in F$. C’est la définition de **$F^\omega$**. D’après Q6, $d_\omega$ atteint toutes les formes sur $E$, et d’après Q7 leur restriction atteint toutes les formes sur $F$. La composée a donc pour rang $\dim F^*=\dim F$. Le théorème du rang, appliqué avec $E$ comme espace de départ, donne
$$\boxed{\dim F^\omega=\dim E-\dim F}$$

> [!METHODE]
> Pour compter des contraintes linéaires, construire l’application qui les regroupe et déterminer son rang. La formule de dimension ne suppose aucune somme directe de $F$ et $F^\omega$.

### Q9
> [!INDICATION]
> Distinguer le noyau de la restriction sur $F$ et le noyau de l’application de Q8, définie sur $E$.

#### Solution

La restriction est évidemment bilinéaire et antisymétrique. Pour étudier sa non-dégénérescence, on cherche cette fois les vecteurs **de $F$** qui sont orthogonaux à tout $F$. Ils forment $F\cap F^\omega$. Il faut et il suffit donc que cette intersection soit nulle.

Par Q8, la somme des dimensions de $F$ et de $F^\omega$ vaut déjà $\dim E$. Si l’intersection est nulle, la somme est directe et de dimension $\dim E$, donc égale à $E$. Réciproquement, une somme directe a une intersection nulle. Ainsi
$$\boxed{\omega_F\text{ est symplectique}\iff F\oplus F^\omega=E}$$

## II.B — Structure symplectique standard sur $\mathbb R^n$

### Q10
> [!INDICATION]
> Développer les deux vecteurs dans la base canonique avant d’utiliser la bilinéarité.

#### Solution

En notant $X=(x_i)$ et $Y=(y_j)$ les colonnes de coordonnées, on calcule
$$\begin{aligned}
\omega(x,y)
&=\omega\left(\sum_i x_i e_i,\sum_j y_j e_j\right)\\
&=\sum_i\sum_j x_i\omega(e_i,e_j)y_j\\
&=X^\top\Omega Y.
\end{aligned}$$
L’ordre des indices est important : la première entrée de $\omega(e_i,e_j)$ correspond à la **ligne** de $\Omega$.

### Q11
> [!INDICATION]
> Lire l’antisymétrie coefficient par coefficient. Pour l’inversibilité, traduire d’abord l’annulation pour tout second argument.

#### Solution

Par définition, $\Omega_{ji}=\omega(e_j,e_i)=-\Omega_{ij}$ ; ainsi $\Omega^\top=-\Omega$. Si une colonne $X$ appartient au noyau de $\Omega^\top$, la ligne $X^\top\Omega$ est nulle. Elle donne donc $X^\top\Omega Y=0$ quel que soit $Y$. D’après Q10, le vecteur $x$ correspondant est orthogonal à tout l’espace. Par non-dégénérescence, il est nul.

On vient de montrer que la matrice carrée $\Omega^\top$ est injective, donc inversible. **$\Omega$ est elle aussi inversible, et elle est antisymétrique.**

### Q12
> [!INDICATION]
> Comparer les effets de la transposition et de la multiplication par $-1$ sur le déterminant.

#### Solution

La transposition ne modifie pas le déterminant. En revanche, remplacer $\Omega$ par $-\Omega$ revient à multiplier chacune de ses $n$ colonnes par $-1$. De $\Omega^\top=-\Omega$ on tire donc
$$\det\Omega=(-1)^n\det\Omega.$$
Cette égalité ne renseignerait pas sur $n$ si le déterminant était nul. Or il ne l’est pas par Q11 ; ainsi $(-1)^n=1$, donc **$n$ est pair.**

### Q13
> [!INDICATION]
> Calculer $J^\top$ et $J^2$. Pour tester la non-dégénérescence, chercher $y$ tel que $j(y)=x$.

#### Solution

La multiplication des blocs de $J=\begin{pmatrix}0&-I_m\\ I_m&0\end{pmatrix}$ donne $J^2=-I_n$, et leur transposition donne $J^\top=-J$. En particulier, $J$ est inversible et orthogonale. La formule $b_s(x,y)=X^\top JY$ définit bien une forme bilinéaire. Comme un scalaire est égal à sa transposée,
$$\begin{aligned}
b_s(y,x)&=X^\top J^\top Y\\
&=-b_s(x,y).
\end{aligned}$$
Enfin $j(-j(x))=x$. Un vecteur $x$ orthogonal pour $b_s$ à tout l’espace vérifie donc $b_s(x,-j(x))=\|x\|^2=0$, d’où $x=0$. **La forme standard est symplectique.**

> [!METHODE]
> Dans l’ordre des coordonnées $(x_1,\ldots,x_m,y_1,\ldots,y_m)$, $j$ envoie le couple de colonnes $(x,y)$ sur $(-y,x)$. Cette lecture de $J$ fixe notamment le signe du calcul de Q47.

## II.C — Endomorphismes et matrices symplectiques réels

### Q14
> [!INDICATION]
> Appliquer la relation de conservation à deux vecteurs propres et sortir les scalaires.

#### Solution

Prenons $x\in E_\lambda(u)$ et $y\in E_\mu(u)$. Alors
$$\begin{aligned}
\omega(x,y)&=\omega(u(x),u(y))\\
&=\omega(\lambda x,\mu y)\\
&=\lambda\mu\,\omega(x,y).
\end{aligned}$$
Si $\lambda\mu\ne1$, le seul réel vérifiant cette égalité est zéro. Le résultat valant pour tous les $x,y$ considérés, **les espaces propres sont $\omega$-orthogonaux.** Lorsque $\lambda\mu=1$, l’égalité ne donne pas de conclusion sur leur appariement.

### Q15
> [!INDICATION]
> Les colonnes des images sont $MX$ et $MY$. Utiliser Q1 après avoir écrit les deux valeurs de la forme standard.

#### Solution

Dans la base canonique, on calcule
$$b_s(u(x),u(y))=X^\top(M^\top JM)Y.$$
La valeur à conserver est $X^\top JY$. Si les deux matrices centrales sont égales, on a bien conservation pour tous les vecteurs. Inversement, la conservation donne l’égalité des deux expressions pour toutes colonnes $X,Y$, donc l’égalité des matrices par Q1. **L’équation cherchée est $M^\top JM=J$.**

### Q16
> [!INDICATION]
> Commencer par le déterminant, puis vérifier produit et inverse. Ne pas présupposer que $M$ est inversible.

> [!INDICATION]
> Pour la transposition, essayer d’isoler $M^\top$ dans la relation de définition, après avoir traité le cas de $J$.

#### Solution

Comme $\det J\ne0$, l’égalité des déterminants dans la relation de Q15 se simplifie en $(\det M)^2=1$. Cela assure déjà l’inversibilité. L’identité vérifie la relation. Si $M,N$ la vérifient, on a
$$\begin{aligned}
(MN)^\top J(MN)&=N^\top(M^\top JM)N\\
&=N^\top JN\\
&=J.
\end{aligned}$$
Pour l’inverse, il suffit de multiplier $M^\top JM=J$ à gauche par $(M^{-1})^\top$ et à droite par $M^{-1}$ ; il vient $J=(M^{-1})^\top JM^{-1}$. **L’ensemble est un sous-groupe de $\mathrm{GL}_n(\mathbb R)$.**

La vérification pour $J$ se réduit à $J^\top JJ=J$, car $J^\top J=I_n$. Écrivons maintenant la relation de $M$ sous la forme
$$M^\top=JM^{-1}J^{-1}.$$
Les trois facteurs appartiennent au groupe. Ainsi **le groupe contient $J$ et est stable par transposition.**

> [!PIEGE]
> Transposer simplement $M^\top JM=J$ ne démontre pas la stabilité par transposition : on retrouve la même équation au signe près. Par ailleurs, le calcul des déterminants n’a pas encore éliminé le signe $-1$.

### Q17
> [!INDICATION]
> Former d’abord $JM$. Dans le produit final, comparer séparément les blocs diagonaux et le bloc supérieur droit à ceux de $J$.

#### Solution

Le premier produit et le produit final sont
$$\begin{aligned}
JM&=\begin{pmatrix}-C&-D\\ A&B\end{pmatrix},\\
M^\top JM&=\begin{pmatrix}
-A^\top C+C^\top A&-A^\top D+C^\top B\\
-B^\top C+D^\top A&-B^\top D+D^\top B
\end{pmatrix}.
\end{aligned}$$
L’annulation du premier bloc diagonal demande que $A^\top C$ soit égal à sa transposée ; celle du second demande la même chose à $B^\top D$. Le bloc supérieur droit doit valoir $-I_m$, ce qui impose
$$A^\top D-C^\top B=I_m.$$
Le bloc inférieur gauche vaut alors $I_m$ puisqu’il est l’opposé de la transposée du bloc supérieur droit. Ainsi **les deux symétries et la dernière équation caractérisent exactement les matrices symplectiques** : aucune quatrième condition n’est à ajouter.

## Partie III — Déterminant d’une matrice symplectique réelle

On sait que le déterminant a pour valeur $1$ ou $-1$. Les questions Q19–Q26 cherchent son signe à l’aide d’une factorisation. Les questions Q27–Q42 reprennent le problème en décomposant les endomorphismes eux-mêmes.

## III.A — Le cas de la dimension 2

### Q18
> [!INDICATION]
> Que deviennent les blocs de Q17 lorsque $2m=2$ ?

#### Solution

Les blocs sont des scalaires. Ils satisfont automatiquement les deux conditions de symétrie de Q17. Pour une matrice de première ligne $(a,b)$ et de seconde ligne $(c,d)$, la condition restante est $ad-cb=1$. C’est exactement la condition de déterminant 1, dans les deux sens :
$$\boxed{\mathrm{Sp}_2(\mathbb R)=\mathrm{SL}_2(\mathbb R)}$$

## III.B — Commutant de $J$

### Q19
> [!INDICATION]
> Calculer les deux produits : multiplier par $J$ à gauche agit sur les lignes de blocs ; multiplier à droite agit sur les colonnes de blocs.

#### Solution

Pour $M=\begin{pmatrix}A&B\\ C&D\end{pmatrix}$, on a
$$\begin{aligned}
JM&=\begin{pmatrix}-C&-D\\ A&B\end{pmatrix},\\
MJ&=\begin{pmatrix}B&-A\\ D&-C\end{pmatrix}.
\end{aligned}$$
L’égalité se ramène à $B=-C$ et $A=D$. Posons $U=A$ et $V=C$. On trouve exactement la forme
$$M=\begin{pmatrix}U&-V\\V&U\end{pmatrix}.$$
Réciproquement, ces blocs vérifient les deux égalités précédentes, sans aucune restriction sur $U,V$. Cela établit **l’équivalence demandée.**

### Q20
> [!INDICATION]
> Dans le produit indiqué par le sujet, les facteurs extérieurs sont inverses l’un de l’autre. Étudier les blocs diagonaux après multiplication.

> [!INDICATION]
> Quel lien y a-t-il entre le déterminant d’une matrice complexe et celui de sa conjuguée ?

#### Solution

Passons aux matrices à coefficients complexes, ce qui ne change pas le déterminant d’une matrice réelle. Avec $I=I_m$, introduisons $T=\begin{pmatrix}I&0\\ \mathrm iI&I\end{pmatrix}$. On vérifie que $T^{-1}=\begin{pmatrix}I&0\\-\mathrm iI&I\end{pmatrix}$. Pour une matrice du commutant écrite comme en Q19, les deux produits successifs donnent
$$\begin{aligned}
MT^{-1}&=\begin{pmatrix}U+\mathrm iV&-V\\V-\mathrm iU&U\end{pmatrix},\\
TMT^{-1}&=\begin{pmatrix}U+\mathrm iV&-V\\0&U-\mathrm iV\end{pmatrix}.
\end{aligned}$$
Par similitude, $\det M$ est le déterminant de la dernière matrice, soit le produit des déterminants de ses blocs diagonaux. Comme $U,V$ sont réelles, ces deux déterminants sont conjugués. On obtient
$$\boxed{\det M=|\det(U+\mathrm iV)|^2\ge0}$$

> [!PIEGE]
> On ne dispose pas d’une formule générale permettant de traiter les quatre blocs comme des nombres et d’écrire $\det M=\det(U^2+V^2)$. La triangularisation ci-dessus ne suppose pas que $U$ et $V$ commutent.

## III.C — Décomposition polaire d’une matrice symplectique réelle

### Q21
> [!INDICATION]
> Séparer la question de groupe et celle de topologie. Pour borner une matrice orthogonale, regarder ses colonnes.

#### Solution

Le groupe orthogonal et le groupe symplectique sont deux sous-groupes de $\mathrm{GL}_n(\mathbb R)$. Leur intersection est donc un sous-groupe, en particulier du groupe symplectique.

Montrons sa compacité dans l’espace de toutes les matrices. Les applications $M\mapsto M^\top JM$ et $M\mapsto M^\top M$ sont continues car leurs coefficients sont polynomiaux en ceux de $M$. Les conditions imposant respectivement les valeurs $J$ et $I_n$ définissent donc des fermés. L’intersection est fermée. De plus, toute matrice de cette intersection a ses $n$ colonnes de norme 1. Sa norme de Frobenius, racine de la somme des carrés de ses coefficients, vaut donc $\sqrt n$. La partie est bornée.

En dimension finie, fermé et borné implique compact. **$\mathrm{OSp}_n(\mathbb R)$ est bien un sous-groupe compact.**

### Q22
> [!INDICATION]
> Dans l’équation symplectique, remplacer la transposée à l’aide de l’orthogonalité.

#### Solution

Soit $M$ orthogonale et symplectique. En utilisant $M^\top=M^{-1}$, son équation symplectique s’écrit $M^{-1}JM=J$. En multipliant à gauche par $M$, on trouve $JM=MJ$. C’est exactement **l’appartenance à $\mathcal C_J$.**

En fait, pour une matrice déjà supposée orthogonale, ces opérations sont réversibles : la commutation à $J$ caractérise alors la conservation de $b_s$.

### Q23
> [!INDICATION]
> Combiner une information sur le signe et une information sur la valeur absolue du déterminant.

#### Solution

Soit $M\in\mathrm{OSp}_n(\mathbb R)$. Par Q22, elle commute à $J$, donc son déterminant est positif ou nul par Q20. Par ailleurs, $M^\top M=I_n$ entraîne $(\det M)^2=1$. De ces deux informations on déduit **$\det M=1$.** La conclusion n’est pas encore établie pour les matrices symplectiques non orthogonales.

### Q24
> [!INDICATION]
> Quelle propriété de groupe permet de commencer avec $S^2$ plutôt qu’avec $S$ ?

> [!INDICATION]
> Prendre deux vecteurs d’une base propre de $S$ et factoriser le coefficient obtenu en utilisant la conservation de $b_s$ par $S^2$.

#### Solution

Fixons $M$ symplectique. Par la stabilité par transposition puis par produit, $M^\top M$ est symplectique. C’est donc **le carré** de $S$ qui conserve déjà la forme. Passons à une base $(v_i)$ de vecteurs propres de $S$, qui existe puisque $S$ est symétrique réelle. Notons $\sigma_i>0$ la valeur propre de $v_i$.

En appliquant la relation de conservation par $S^2$ à $v_i,v_j$, on trouve
$$b_s(v_i,v_j)=\sigma_i^2\sigma_j^2\,b_s(v_i,v_j).$$
Il en résulte
$$(\sigma_i\sigma_j-1)(\sigma_i\sigma_j+1)b_s(v_i,v_j)=0.$$
Puisque les valeurs propres sont positives, le facteur avec le signe $+$ ne s’annule pas. Le produit des deux facteurs restants est donc nul. Cela signifie précisément
$$b_s(Sv_i,Sv_j)=b_s(v_i,v_j).$$
Les deux membres étant bilinéaires en les vecteurs testés, l’égalité sur tous les couples de vecteurs de base l’étend à tous les couples de vecteurs. **$S$ est symplectique.**

> [!METHODE]
> Ne pas diviser par $b_s(v_i,v_j)$ : il peut être nul, et c’est justement ce qui rend l’égalité automatique si les valeurs propres ne sont pas réciproques. On divise seulement par le facteur dont la positivité est prouvée.

### Q25
> [!INDICATION]
> L’appartenance à l’intersection réclame deux vérifications. Pour celle qui ne résulte pas de la structure de groupe, exploiter $M^\top M=S^2$.

#### Solution

Comme $0$ n’est pas valeur propre de $S$, son inverse existe. Q24 et la propriété de sous-groupe assurent que $MS^{-1}$ est symplectique. Il reste à montrer son orthogonalité. La symétrie de $S$ donne celle de $S^{-1}$, donc
$$\begin{aligned}
(MS^{-1})^\top(MS^{-1})&=S^{-1}(M^\top M)S^{-1}\\
&=S^{-1}S^2S^{-1}\\
&=I_n.
\end{aligned}$$
Ainsi **$O=MS^{-1}$ appartient à $\mathrm{OSp}_n(\mathbb R)$.** L’ordre des facteurs fait apparaître le produit $M^\top M$ connu.

### Q26
> [!INDICATION]
> Réunir les informations sur les déterminants des deux facteurs de $M=OS$.

#### Solution

Le facteur $O$ est orthogonal et symplectique : $\det O=1$ par Q23. Le facteur $S$ est symplectique : $(\det S)^2=1$ par Q16. Il est aussi symétrique à valeurs propres strictement positives ; son déterminant, leur produit, est donc strictement positif. Il faut ainsi que $\det S=1$. Finalement,
$$\boxed{\det M=\det(OS)=1}$$

## III.D — Génération du groupe symplectique par les transvections symplectiques

Une transvection de direction $a$ déplace chaque vecteur parallèlement à $a$. L’idée sera de choisir cette direction pour envoyer un vecteur donné sur un autre, puis de répéter l’opération sans déplacer les vecteurs déjà fixés.

## III.D.1) Transvection symplectique

### Q27
> [!INDICATION]
> Identifier la forme linéaire qui intervient dans la définition d’une transvection. Pour la conservation, développer en distinguant les termes de degrés 1 et 2 en $\lambda$.

#### Solution

La forme $\ell:x\mapsto\lambda\omega(a,x)$ est linéaire et s’annule sur $a$ par Q3. L’application de l’énoncé a donc la forme $x\mapsto x+\ell(x)a$ avec $a\in\ker\ell$ : c’est bien une transvection.

Calculons maintenant la variation de la forme. Le terme qui fait intervenir deux fois le vecteur ajouté contient $\omega(a,a)$, donc il est nul. Il reste
$$\begin{aligned}
\omega(\tau_a^\lambda(x),\tau_a^\lambda(y))-\omega(x,y)
&=\lambda\omega(a,x)\omega(a,y)+\lambda\omega(a,y)\omega(x,a)\\
&=\lambda\omega(a,y)\big(\omega(a,x)+\omega(x,a)\big)\\
&=0.
\end{aligned}$$
Ainsi **$\tau_a^\lambda$ est symplectique**, y compris pour $\lambda=0$, cas où la définition du sujet autorise l’identité.

### Q28
> [!INDICATION]
> Avant de composer, évaluer la forme $\omega(a,\cdot)$ sur le vecteur déjà transformé.

#### Solution

L’ajout d’un multiple de $a$ à $x$ ne change pas $\omega(a,x)$, puisque $\omega(a,a)=0$. Après la première transvection, la seconde utilise donc exactement le même scalaire $\omega(a,x)$. On obtient
$$\begin{aligned}
\tau_a^\mu(\tau_a^\lambda(x))
&=x+\lambda\omega(a,x)a+\mu\omega(a,x)a\\
&=\tau_a^{\lambda+\mu}(x).
\end{aligned}$$
C’est la **loi d’addition des paramètres pour une direction fixée**.

### Q29
> [!INDICATION]
> Dans quelle base le fait que tous les déplacements sont parallèles à $a$ sera-t-il le plus lisible ?

#### Solution

Comme $a\ne0$, choisissons une base $(a,v_2,\ldots,v_n)$. Son premier vecteur est fixé car $\omega(a,a)=0$. Dans la colonne de $v_k$ pour $k\ge2$, on trouve un 1 en ligne $k$, le coefficient $\lambda\omega(a,v_k)$ en première ligne et des zéros ailleurs. La matrice est donc triangulaire supérieure avec des 1 sur la diagonale. On a même le résultat exact
$$\boxed{\det(\tau_a^\lambda)=1>0}$$
Cette preuve ne dépend pas de celle du déterminant menée en III.C.

### Q30
> [!INDICATION]
> Quel paramètre associer à $\lambda$ dans Q28 pour que la composée n’effectue aucun déplacement ?

#### Solution

Comme $\tau_a^0$ est l’identité, Q28 appliquée avec les paramètres $\lambda$ et $-\lambda$ donne l’identité dans les deux ordres de composition. Ainsi
$$(\tau_a^\lambda)^{-1}=\tau_a^{-\lambda}.$$
**L’inverse est encore une transvection symplectique**, de même direction.

## III.D.2) Un lemme

### Q31
> [!INDICATION]
> Avec la direction proposée par le sujet, il suffit de régler le coefficient du déplacement. Garder l’ordre des arguments imposé par la définition de $\tau$.

#### Solution

Posons $a=y-x$. Il est non nul, sinon on aurait $\omega(x,y)=\omega(x,x)=0$. Par définition,
$$\tau_a^\lambda(x)=x+\lambda\omega(y-x,x)(y-x).$$
Le facteur $\omega(y-x,x)$ vaut $\omega(y,x)$, non nul par hypothèse. Pour que le coefficient de $y-x$ soit 1, choisissons donc
$$\boxed{\lambda=\frac{1}{\omega(y,x)}=-\frac{1}{\omega(x,y)}}$$
L’image de $x$ est alors $y$.

### Q32
> [!INDICATION]
> Il faut éviter simultanément les noyaux de deux formes linéaires non nulles.

> [!INDICATION]
> Choisir un vecteur qui échappe au premier noyau et une direction qui échappe au second ; faire varier un paramètre réel.

#### Solution

Comme $x$ et $y$ sont non nuls, la non-dégénérescence fournit $p,q$ avec $\omega(x,p)\ne0$ et $\omega(y,q)\ne0$. Cherchons $z$ sous la forme $p+tq$. La fonction $t\mapsto\omega(x,p+tq)$ est affine et ne s’annule pas identiquement puisqu’elle est non nulle en $0$. La fonction $t\mapsto\omega(y,p+tq)$ est affine de pente non nulle. Pour chacune, il y a donc au plus une valeur interdite de $t$. Il suffit de choisir un réel distinct de ces valeurs pour obtenir
$$\omega(x,z)\ne0\quad\text{et}\quad\omega(y,z)\ne0.$$
En particulier, **ce $z$ existe même lorsque $x$ et $y$ sont colinéaires** ; la preuve n’a pas supposé l’indépendance des deux formes.

### Q33
> [!INDICATION]
> Si l’envoi direct de Q31 n’est pas disponible, utiliser le vecteur de Q32 comme étape intermédiaire.

#### Solution

Si $\omega(x,y)\ne0$, une transvection suffit par Q31. Sinon, Q32 fournit $z$ tel que $\omega(x,z)\ne0$ et $\omega(z,y)\ne0$, la seconde inégalité résultant de l’antisymétrie. Q31 s’applique donc à $(x,z)$ puis à $(z,y)$. En composant dans cet ordre, on obtient **un envoi de $x$ sur $y$ en au plus deux transvections**. Si $x=y$, on peut aussi prendre directement l’identité.

## III.D.3) Le théorème

### Q34
> [!INDICATION]
> La non-dégénérescence permet de trouver un appariement non nul. Comment le normaliser sans changer $e_1$ ?

#### Solution

Le vecteur $e_1$ étant non nul, la forme $\omega(e_1,\cdot)$ n’est pas nulle. Prenons $h$ tel que $\omega(e_1,h)\ne0$, puis multiplions $h$ par l’inverse de ce réel. Le vecteur obtenu,
$$f_1=\frac{h}{\omega(e_1,h)},$$
satisfait $\omega(e_1,f_1)=1$. Un multiple de $e_1$ donnerait un appariement nul par Q3 ; **$f_1$ n’est donc pas colinéaire à $e_1$.**

### Q35
> [!INDICATION]
> Pour utiliser le lemme, il reste une hypothèse à vérifier sur l’image de $e_1$. Tester son appariement avec l’image de $f_1$.

#### Solution

La transformation $u$ conserve $\omega$ ; en particulier $\omega(u(e_1),u(f_1))=1$. Le premier vecteur ne peut donc pas être nul. Les vecteurs de départ $u(e_1)$ et d’arrivée $e_1$ sont tous deux non nuls. Le lemme de Q33 fournit **une composée $\delta_1$ d’au plus deux transvections telle que $\delta_1(u(e_1))=e_1$.**

### Q36
> [!INDICATION]
> Calculer l’appariement de $e_1$ avec $\widetilde f_1$. Chercher à effectuer tous les déplacements dans l’ensemble affine où cet appariement est constant.

> [!INDICATION]
> Si un intermédiaire est nécessaire, essayer d’ajouter à $f_1$ un multiple de $e_1$. Vérifier que les deux directions de transvection ainsi obtenues laissent $e_1$ fixe.

#### Solution

Notons $e=e_1$, $f=f_1$ et $g=\widetilde f_1$. La composée $\delta_1\circ u$ envoie $(e,f)$ sur $(e,g)$ et est symplectique, donc $\omega(e,g)=1$. Les deux vecteurs $f$ et $g$ sont dans l’hyperplan affine
$$H=\{h\in E:\omega(e,h)=1\}.$$
C’est ici que se règle la contrainte supplémentaire. Si $p,q\in H$ sont distincts, alors $\omega(e,q-p)=0$. Par antisymétrie, toute transvection de direction $q-p$ fixe $e$. Ainsi **un passage de Q31 entre deux points de $H$ conserve le premier vecteur déjà fixé.**

- Si $g=f$, il n’y a rien à corriger : prendre l’identité.
- Si $\omega(g,f)\ne0$, Q31 envoie directement $g$ sur $f$ par une transvection de direction $f-g$ ; celle-ci fixe $e$.
- Il reste le cas $g\ne f$ et $\omega(g,f)=0$. Prenons $z=f+e$. Ce vecteur appartient encore à $H$ puisque $\omega(e,e)=0$. Les appariements nécessaires valent
$$\begin{aligned}
\omega(g,z)&=\omega(g,f)+\omega(g,e)=-1,\\
\omega(z,f)&=\omega(f,f)+\omega(e,f)=1.
\end{aligned}$$
On peut donc passer de $g$ à $z$, puis de $z$ à $f$, par Q31. À chaque étape les deux points sont dans $H$, donc chacune des deux transvections fixe $e$.

La composée construite dans chaque cas donne bien **$\delta_2(e_1)=e_1$ et $\delta_2(\widetilde f_1)=f_1$ en au plus deux facteurs.**

> [!PIEGE]
> Appliquer seulement Q33 à $(\widetilde f_1,f_1)$ donnerait le bon envoi, sans garantie que $e_1$ reste fixe. C’est la condition sur les **directions** des déplacements qui préserve le résultat de Q35.

### Q37
> [!INDICATION]
> Que sait-on des images par $v$ des deux générateurs de $P$ ?

#### Solution

Prenons $\delta=\delta_2\circ\delta_1$ et $v=\delta\circ u$. La première correction avait ramené $u(e_1)$ sur $e_1$ et la seconde ne déplace pas $e_1$. La seconde ramène aussi $\widetilde f_1$ sur $f_1$. Ainsi les deux vecteurs de la base $(e_1,f_1)$ sont fixés par $v$. Toutes leurs combinaisons linéaires le sont : **$P$ est stable et $v_P=\mathrm{id}_P$.**

### Q38
> [!INDICATION]
> Tester $v(x)$ contre un vecteur arbitraire du plan. Comment faire apparaître $v$ dans les deux arguments ?

#### Solution

Prenons $x\in P^\omega$ et $p\in P$. Par Q37, $p=v(p)$. La transformation $v$ étant une composée d’applications qui conservent $\omega$, on a
$$\begin{aligned}
\omega(v(x),p)&=\omega(v(x),v(p))\\
&=\omega(x,p)\\
&=0.
\end{aligned}$$
Ce résultat vaut pour tout $p$, donc $v(x)\in P^\omega$. **L’orthogonal du plan est stable.**

### Q39
> [!INDICATION]
> Vérifier d’abord la non-dégénérescence sur $P$ pour obtenir une décomposition de $E$ par Q9.

> [!INDICATION]
> Un vecteur de $P^\omega$ annulant la forme restreinte est orthogonal à deux sous-espaces. Que forment-ils ensemble ?

#### Solution

Pour $p=\alpha e_1+\beta f_1$, on a $\omega(p,e_1)=-\beta$ et $\omega(p,f_1)=\alpha$. Si les deux valeurs s’annulent, $p=0$. Ainsi $\omega$ est non dégénérée sur $P$, et Q9 donne
$$E=P\oplus P^\omega.$$
Soit à présent $x\in P^\omega$ annulant la forme restreinte à $P^\omega$, c’est-à-dire orthogonal à tout $P^\omega$. Par son appartenance à $P^\omega$, il est aussi orthogonal à tout $P$. La décomposition précédente et la bilinéarité entraînent qu’il est orthogonal à tout $E$ : il est donc nul. La restriction à $P^\omega$ a gardé bilinéarité et antisymétrie, et nous venons de prouver sa non-dégénérescence. **C’est une forme symplectique.**

Enfin Q38 permet de définir l’endomorphisme induit sur $P^\omega$. Pour deux vecteurs de cet espace, l’égalité de conservation par $v$ est exactement celle pour l’endomorphisme induit et la forme restreinte. **$v_{P^\omega}$ est donc symplectique.**

### Q40
> [!INDICATION]
> Faire porter la récurrence sur la demi-dimension, pour un espace symplectique quelconque. En dimension 2, que reste-t-il après la correction sur le plan ?

> [!INDICATION]
> Une transvection obtenue par récurrence agit seulement sur $P^\omega$. Examiner ce que donne sa formule sur tout $E$ avant de compter les facteurs.

#### Solution

Prouvons l’assertion pour tous les espaces symplectiques de dimension $2m$, par récurrence sur $m$.

**Initialisation.** Si $m=1$, le plan $P$ est l’espace entier. La composée $v=\delta\circ u$ est donc l’identité par Q37. Ainsi $u=\delta^{-1}$. Or $\delta$ a au plus quatre facteurs et Q30 permet d’inverser chacun d’eux sans sortir de la famille des transvections symplectiques. La borne est respectée.

**Passage au rang suivant.** Supposons $m\ge2$ et le théorème vrai en dimension $2(m-1)$. Pour $u$ donné, construisons $P,\delta,v$ comme précédemment. Posons $W=P^\omega$. Q8 donne $\dim W=2m-2$ ; Q39 dit que $W$ est symplectique et que $v_W$ est symplectique sur $W$. La récurrence s’applique : $v_W$ se décompose en au plus $4(m-1)$ transvections de $W$.

Pour une de ces transvections, notons $a\in W\setminus\{0\}$ sa direction et $\lambda$ son paramètre. Sur $E$, prenons l’application
$$x\longmapsto x+\lambda\omega(a,x)a.$$
Elle est symplectique par Q27 et donne bien la transvection prévue sur $W$. Pour $p\in P$, on a $\omega(a,p)=0$ car $a\in P^\omega$ : le prolongement fixe $P$ point par point. La composée des prolongements agit donc comme $v_W$ sur $W$ et comme l’identité sur $P$. Puisque ces sous-espaces sont supplémentaires et que $v_P=\mathrm{id}_P$, cette composée est exactement $v$.

Pour retrouver $u$, il reste à composer à gauche par $\delta^{-1}$, soit au plus quatre transvections de plus. Le nombre de facteurs est majoré par
$$4(m-1)+4=4m.$$
La récurrence est établie : **$4m=2n$ transvections au plus suffisent.**

> [!METHODE]
> Une récurrence sur la dimension doit préciser dans quel espace vivent les transformations. Ici la formule de prolongement et la somme directe justifient le retour à $E$ ; la seule factorisation de la restriction ne suffirait pas.

## III.D.4) Une conséquence topologique

### Q41
> [!INDICATION]
> Dans une factorisation de Q40, quel paramètre continu peut-on faire varier dans chaque facteur pour partir de l’identité ?

#### Solution

Appliquons Q40 à l’espace standard. Pour $M\in\mathrm{Sp}_n(\mathbb R)$ fixé, écrivons l’endomorphisme associé comme composée de transvections de directions $a_k$ et de paramètres $\lambda_k$, pour $1\le k\le p$. À $t\in[0,1]$, associons la matrice suivante dans la base canonique.
$$\gamma(t)=\operatorname{Mat}_{\mathrm{can}}\bigl(\tau_{a_p}^{t\lambda_p}\circ\cdots\circ\tau_{a_1}^{t\lambda_1}\bigr).$$
Pour chaque facteur, les coefficients de la matrice sont affines en $t$, et pour le produit ils sont polynomiaux. On a donc un chemin continu dans $\mathcal M_n(\mathbb R)$. Il reste dans le groupe par Q27 et la propriété de groupe. En $t=0$, tous les facteurs sont l’identité ; en $t=1$, on obtient la matrice $M$.

Tout élément peut donc être relié à l’identité. Pour deux éléments, on parcourt en sens inverse le chemin du premier, puis le chemin du second. **Le groupe est connexe par arcs.**

> [!PIEGE]
> Le segment joignant $I_n$ et $M$ dans l’espace des matrices n’est pas forcément dans le groupe : pour $M=-I_n$, il passe par la matrice nulle. Le chemin construit agit sur les paramètres des transvections, non sur la matrice finale par interpolation.

## III.D.5) Deuxième conséquence

### Q42
> [!INDICATION]
> Deux conclusions de III.D sont utilisables : la factorisation, ou l’existence d’un chemin. Pour la seconde, considérer l’image du chemin par le déterminant.

#### Solution

Par Q29, chaque facteur de Q40 est de déterminant 1. Le déterminant d’un produit étant le produit des déterminants, toute matrice symplectique a donc pour déterminant 1 :
$$\boxed{\mathrm{Sp}_n(\mathbb R)\subset\mathrm{SL}_n(\mathbb R)}$$

On peut aussi conclure par Q41 : le long d’un chemin du groupe issu de l’identité, le déterminant varie continûment et ne prend, par Q16, que les valeurs $1$ ou $-1$. Il est donc constant, égal à sa valeur initiale 1. Aucune des deux conclusions ne fait intervenir la décomposition polaire.

## Partie IV — Exemples de problèmes de plongements symplectiques linéaires

On travaille en dimension $2m\ge4$. Une boule impose une contrainte sur la norme complète ; un cylindre n’impose de contrainte que sur la projection sur le plan des coordonnées $x_1,y_1$. L’enjeu est de savoir si l’on peut compenser une contraction dans ce plan par une dilatation ailleurs.

## IV.A — Injection par $u\in\mathrm{SL}(\mathbb R^{2m})$ d’une boule dans un cylindre

### Q43
> [!INDICATION]
> Chercher une application diagonale. Quelles coordonnées doivent être contrôlées, et quelles coordonnées peuvent servir à ajuster le déterminant ?

#### Solution

La distance à contrôler dans la cible est $\sqrt{x_1^2+y_1^2}$. Multiplions les deux coordonnées correspondantes par $r$. Nous avons pour l’instant introduit un facteur $r^2$ dans le déterminant. Comme $m\ge2$, les coordonnées $x_2$ et $y_2$ existent et n’interviennent pas dans la définition du cylindre. Multiplions-les par $r^{-1}$ et conservons toutes les autres. Le déterminant de cet endomorphisme diagonal est
$$r\cdot r\cdot r^{-1}\cdot r^{-1}=1.$$
Si le vecteur initial est dans la boule unité, alors $x_1^2+y_1^2\le1$. Dans l’image, la somme correspondante vaut $r^2(x_1^2+y_1^2)$ et ne dépasse donc pas $r^2$. **Pour tout $r>0$, on obtient l’inclusion demandée par un élément de $\mathrm{SL}$.**

> [!METHODE]
> La condition de déterminant porte sur toutes les directions à la fois. Une inclusion dans un cylindre laisse libres certaines de ces directions, contrairement à une inclusion dans une boule.

## IV.B — Injection par $u\in\mathrm{SL}(\mathbb R^{2m})$ d’une boule dans une autre

### Q44
> [!INDICATION]
> Commencer par transformer l’inclusion de la boule unité en une inégalité valable pour toute colonne réelle.

> [!INDICATION]
> Une colonne propre complexe n’est pas forcément dans le domaine de cette inégalité. Séparer ses parties réelle et imaginaire avant de sommer deux carrés de normes.

#### Solution

Pour une colonne réelle $X\ne0$, le vecteur $X/\|X\|$ appartient à la boule unité. Son image a donc une norme au plus égale à $r$. Par homogénéité,
$$\|UX\|\le r\|X\|.$$
Cette inégalité est également vraie pour $X=0$.

Écrivons une colonne propre non nulle sous la forme $Z=P+\mathrm iQ$ et sa valeur propre sous la forme $\lambda=\alpha+\mathrm i\beta$. Comme la matrice $U$ est réelle, l’égalité $UZ=\lambda Z$ donne
$$\begin{aligned}
UP&=\alpha P-\beta Q,\\
UQ&=\beta P+\alpha Q.
\end{aligned}$$
Dans $\|UP\|^2$, le terme croisé est $-2\alpha\beta\langle P,Q\rangle$ ; dans $\|UQ\|^2$, c’est son opposé. En additionnant, puis en utilisant la majoration réelle séparément pour $P$ et $Q$, on obtient
$$\begin{aligned}
|\lambda|^2(\|P\|^2+\|Q\|^2)
&=\|UP\|^2+\|UQ\|^2\\
&\le r^2(\|P\|^2+\|Q\|^2).
\end{aligned}$$
Puisque $Z\ne0$, le facteur $\|P\|^2+\|Q\|^2$ est strictement positif. Après simplification et prise des racines carrées, **$|\lambda|\le r$.** Le calcul couvre aussi le cas d’une valeur propre réelle.

### Q45
> [!INDICATION]
> Quelle donnée sur $u$ permet de réunir les majorations de Q44 en une minoration de $r$ ?

#### Solution

Notons $\lambda_1,\ldots,\lambda_{2m}$ les racines complexes du polynôme caractéristique, répétées suivant leurs multiplicités. Leur produit est le déterminant, même si $U$ n’est pas diagonalisable. Comme $u\in\mathrm{SL}(\mathbb R^{2m})$,
$$\begin{aligned}
1&=|\det U|\\
&=\prod_{k=1}^{2m}|\lambda_k|\\
&\le r^{2m}.
\end{aligned}$$
La fonction puissance étant strictement croissante sur les réels positifs, **$1\le r$.**

### Q46
> [!INDICATION]
> La nécessité vient d’être démontrée. Pour l’autre sens, faut-il réellement déformer la boule ?

#### Solution

Si un tel $u$ existe, Q45 impose $r\ge1$. Inversement, si $r\ge1$, la boule unité est incluse dans la boule de rayon $r$. L’identité réalise cette inclusion et son déterminant vaut 1. Ainsi **l’existence équivaut à $r\ge1$**, avec égalité possible.

## IV.C — Injection symplectique d’une boule dans un cylindre

### Q47
> [!INDICATION]
> Quel résultat de II.C s’applique à $\psi^\top$ ? Vérifier le signe dans la base standard avant de prendre la valeur absolue.

> [!INDICATION]
> Utiliser ensuite le produit scalaire euclidien dans l’expression de $b_s$, en tenant compte de l’effet de $j$ sur la norme.

#### Solution

La stabilité par transposition de Q16 dit que $\psi^\top$ est symplectique. On peut donc ôter $\psi^\top$ dans les deux arguments de la forme. Avec le choix de $J$ du sujet, $j(f_1)=-e_1$, d’où
$$\begin{aligned}
b_s(\psi^\top(e_1),\psi^\top(f_1))
&=b_s(e_1,f_1)\\
&=\langle e_1,-e_1\rangle\\
&=-1.
\end{aligned}$$
La valeur absolue est bien 1. Par Cauchy-Schwarz, pour tous $a,b$,
$$|b_s(a,b)|\le\|a\|\,\|j(b)\|=\|a\|\,\|b\|,$$
la dernière égalité venant de l’orthogonalité de $J$. En appliquant cette majoration aux deux vecteurs transformés, on trouve
$$\|\psi^\top(e_1)\|\,\|\psi^\top(f_1)\|\ge1.$$
Si les deux normes étaient strictement inférieures à 1, leur produit le serait aussi. **L’une au moins est donc supérieure ou égale à 1.**

> [!PIEGE]
> Le couple $(e_1,f_1)$ de III.D était *choisi* pour avoir un appariement égal à $1$. Ici il s’agit de deux vecteurs imposés de la base canonique ; leur appariement pour $b_s$ vaut $-1$.

### Q48
> [!INDICATION]
> Lire les deux coordonnées contraintes de $\psi(x)$ comme des produits scalaires. Que devient chacun lorsqu’on fait passer $\psi$ sur le second argument ?

#### Solution

Pour $\|x\|=1$, l’hypothèse de plongement donne
$$|\langle\psi(x),e_1\rangle|^2+|\langle\psi(x),f_1\rangle|^2\le r^2.$$
Chacun des deux produits scalaires a donc une valeur absolue au plus égale à $r$. Fixons $h$ égal à $e_1$ ou à $f_1$. Par la définition de la transposée, cela signifie que $|\langle x,\psi^\top(h)\rangle|\le r$ pour tout $x$ unitaire.

Pour tout vecteur $w$, la borne supérieure de $|\langle x,w\rangle|$ sur la sphère unité est $\|w\|$ : Cauchy-Schwarz donne la majoration et, lorsque $w\ne0$, le choix $x=w/\|w\|$ la réalise. En prenant $w=\psi^\top(h)$, on obtient donc $\|\psi^\top(h)\|\le r$ pour chacun des deux choix de $h$. Q47 impose qu’au moins l’une de ces normes soit supérieure ou égale à 1. Par conséquent,
$$\boxed{1\le r}$$

> [!METHODE]
> Une contrainte sur une coordonnée de l’image de **toute** la boule donne une contrainte sur la norme d’une **ligne** de la matrice. C’est pourquoi la transposée, et non seulement $\psi$, intervient dans cette preuve.

### Q49
> [!INDICATION]
> Ramener le rayon de départ à 1 en changeant l’échelle des ensembles, sans modifier l’endomorphisme symplectique. Examiner ensuite l’inclusion sans déformation.

#### Solution

Soient $R,R'>0$. Par linéarité, $\psi(Rx)=R\psi(x)$. Un vecteur $R\psi(x)$ appartient à $Z^{2m}(R')$ si et seulement si $\psi(x)$ appartient à $Z^{2m}(R'/R)$. En faisant parcourir à $x$ la boule unité, on obtient l’équivalence
$$\psi(B^{2m}(R))\subset Z^{2m}(R')
\iff
\psi(B^{2m}(1))\subset Z^{2m}(R'/R).$$
S’il existe un tel endomorphisme symplectique, Q48 impose $R'/R\ge1$, soit $R\le R'$.

Réciproquement, si $R\le R'$, tout point de la boule de rayon $R$ vérifie $x_1^2+y_1^2\le R^2\le R'^2$. L’identité est symplectique et réalise le plongement. **La condition nécessaire et suffisante est donc $R\le R'$.**

> [!PIEGE]
> Ce sont la boule et le cylindre que l’on remet à l’échelle. Remplacer $\psi$ par un multiple scalaire arbitraire ne conserverait pas, en général, son caractère symplectique.

## Bilan

- **Orthogonaux.** Calculer leur dimension avec le rang ; décider de la somme directe en étudiant séparément la restriction de la forme. Q5 et Q9 donnent le contre-exemple et le critère.
- **Déterminants.** L’équation matricielle donne seulement le module. Pour obtenir le signe, on peut construire des facteurs dont le signe est connu, ou relier continûment la matrice à l’identité dans le groupe.
- **Récurrence sur un espace muni d’une forme.** Fixer un plan non dégénéré permet de perdre deux dimensions tout en conservant la structure. Le point décisif est de prolonger les transformations du supplémentaire sans défaire la correction sur le plan.
- **Inclusions géométriques.** Pour une inclusion de boules, l’homogénéité étend à tout vecteur la majoration établie sur la sphère unité. Sur un cylindre, seules deux coordonnées sont contrôlées, mais la forme standard apparie précisément ces deux directions. C’est cette dernière contrainte, absente pour le seul déterminant 1, qui empêche le tassement.
