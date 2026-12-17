# Centrale-Supélec MP-MPI — Maths 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/44fa059800cdd924a8d75af7d1d07259ad13ced8#diff-6fdbf51997c6f7962ca7b05902ccab984339399082a26829693849dec2cee537) |

## Présentation du sujet

**Sur le calcul ombral** — L’épreuve dure 4 heures, calculatrice autorisée. Les 49 questions conduisent de trois exemples d’opérateurs sur les polynômes à une formule de duplication des polynômes de Laguerre de paramètre $-1$. La partie II caractérise les opérateurs qui commutent aux translations ; la partie III construit les bases adaptées aux opérateurs delta ; la partie IV utilise ces bases et la dérivée de Pincherle.

On note $F_n=\mathbb K_n[X]$, avec $F_{-1}=\{0\}$, et l’on conserve la convention $\deg 0=-1$. La juxtaposition de deux opérateurs désigne leur composition. On note $e_n=X^n/n!$ les polynômes appelés $q_n$ en II.B, pour les distinguer de la suite associée à un opérateur delta quelconque.

## Partie I — Étude d’endomorphismes de $\mathbb K[X]$

**I.A — Translation**

### Q1
#### Solution

La substitution de $X+a$ à $X$ est linéaire et à valeurs polynomiales. Pour tout $b\in\mathbb K$, on a $E_aE_b=E_{a+b}$ en composant les substitutions. Comme $E_0=I$, **$E_a$ est un automorphisme**, d’inverse
$$\boxed{E_a^{-1}=E_{-a}}$$

**I.B — Intégration sur un intervalle translaté**

### Q2
#### Solution

Soit $A$ une primitive polynomiale de $p\in\mathbb R[X]$. Le théorème fondamental de l’analyse donne
$$Jp=A(X+1)-A(X).$$
Ainsi $Jp$ est polynomial. La linéarité de l’intégrale montre que **$J$ est un endomorphisme de $\mathbb R[X]$.**

### Q3
#### Solution

Pour $k\geq 0$,
$$J(X^k)=\frac{(X+1)^{k+1}-X^{k+1}}{k+1}.$$
Le binôme montre que ce polynôme a pour terme dominant $X^k$. Par linéarité, $J$ conserve le terme dominant de tout polynôme non nul, donc **conserve le degré**, y compris pour le polynôme nul.

En particulier, $J$ est injectif. Sa restriction à chaque $\mathbb R_n[X]$ est un endomorphisme injectif d’un espace de dimension finie, donc surjectif. Tout polynôme appartient à un tel espace ; **$J$ est inversible.**

**I.C — Opérateur intégral $L$**

### Q4
#### Solution

Pour $k\geq0$, la fonction $t\mapsto e^{-t}t^k$ est continue sur $[0,+\infty[$ et est un $O(e^{-t/2})$ à l’infini. Son intégrale $I_k$ converge. On a $I_0=1$. Pour $k\geq1$, une intégration par parties sur $[0,R]$ puis le passage à la limite donnent $I_k=kI_{k-1}$, puisque $R^ke^{-R}\to0$. Ainsi
$$\boxed{\int_0^{+\infty}e^{-t}t^k\,dt=k!}$$

### Q5
#### Solution

Pour $m\geq1$, le binôme et Q4 donnent, par intégration d’une somme finie,
$$L(X^m)=-m\sum_{j=0}^{m-1}\binom{m-1}{j}j!\,X^{m-1-j}.$$
Les intégrales sont absolument convergentes et $L1=0$. Par décomposition en monômes et linéarité de la dérivation et de l’intégrale, **$L$ est un endomorphisme de $\mathbb K[X]$. Il n’est pas inversible**, puisque $1$ appartient à son noyau.

## Partie II — Formule de Taylor pour les endomorphismes shift-invariants de $\mathbb K[X]$

**II.A — Stabilité par translation**

### Q6
#### Solution

$I$ commute à tout opérateur, et $D E_b=E_bD$ par dérivation de $p(X+b)$. Les translations commutent entre elles par Q1. Dans $Jp(x)=\int_0^1p(x+t)\,dt$, translater $x$ de $b$ revient à remplacer $p$ par $E_bp$ ; le même argument vaut dans la définition de $L$, car $(E_bp)'=E_bp'$. **Les cinq types d’opérateurs sont shift-invariants**, sur $\mathbb R[X]$ pour $J$.

Les images de $X$ par $I,D,E_a,J,L$ sont respectivement $X$, $1$, $X+a$, $X+\tfrac12$, $-1$. **Seuls $D$ et $L$ sont delta.**

### Q7
#### Solution

Les opérateurs commutant à toutes les translations forment un sous-espace vectoriel contenant $I$. Si $S,T$ en font partie, alors, pour tout $a$,
$$\begin{aligned}
E_aST&=SE_aT\\
&=STE_a.
\end{aligned}$$
C’est donc une **sous-algèbre unitaire**. Les opérateurs delta **ne sont stables ni par addition** ($D$ et $-D$ sont delta, mais pas $0$), **ni par composition** ($D^2X=0$).

**II.B — Développement en puissances de $D$**

### Q8
#### Solution

Si $p$ est de degré $d\geq0$, alors $D^kp=0$ pour $k>d$. Pour $p=0$, tous les termes sont nuls. Ainsi **la somme est finie sur chaque polynôme** et définit un polynôme sans condition sur les scalaires $a_k$.

### Q9
#### Solution

Sur $F_n$, l’application considérée est la somme finie $\sum_{k=0}^n a_kD^k$. Elle y est linéaire et commute aux translations, puisque $E_a$ préserve $F_n$ et commute à $D$. Les espaces $F_n$ étant croissants et de réunion $\mathbb K[X]$, **$\sum_{k\geq0}a_kD^k$ est un endomorphisme shift-invariant.**

### Q10
#### Solution

On applique l’égalité à $e_m$, puis on évalue en zéro. Comme $(D^ke_m)(0)=\delta_{km}$, on obtient
$$\boxed{a_m=b_m\quad(m\geq0)}$$

### Q11
#### Solution

Supposons $T$ shift-invariant. Le binôme donne $E_xe_m=\sum_{k=0}^m e_{m-k}(x)e_k$. Par commutation avec $E_x$,
$$\begin{aligned}
(Te_m)(x)&=(TE_xe_m)(0)\\
&=\sum_{k=0}^m(Te_k)(0)e_{m-k}(x).
\end{aligned}$$
Or $e_{m-k}=D^ke_m$ pour $k\leq m$. L’identité demandée est donc vérifiée sur la base $(e_m)_{m\geq0}$. La réciproque résulte de Q9 :
$$\boxed{T\text{ shift-invariant}\ \Longleftrightarrow\ T=\sum_{k\geq0}(Te_k)(0)D^k}$$

### Q12
#### Solution

D’après Q11, sur chaque $F_n$ deux opérateurs shift-invariants sont des polynômes en la même dérivation restreinte à $F_n$. Leurs restrictions commutent. Par réunion des $F_n$, **les deux opérateurs commutent sur $\mathbb K[X]$.**

**II.C — Applications**

### Q13
#### Solution

Pour $T=E_a$, le coefficient de $D^k$ dans Q11 est $(E_ae_k)(0)=a^k/k!$. En appliquant l’identité à $p\neq0$, on obtient la **formule de Taylor exacte pour les polynômes** :
$$\boxed{p(X+a)=\sum_{k=0}^{\deg p}\frac{a^k}{k!}p^{(k)}(X)}$$

### Q14
#### Solution

Si $\mathbb K=\mathbb C$, on prolonge $J$ par $Jp=\int_0^1 p(X+t)\,dt$, en intégrant coefficient par coefficient. Le calcul de Q6 montre que ce prolongement commute aussi avec les translations complexes.

On a $(Je_k)(0)=\int_0^1 t^k/k!\,dt=1/(k+1)!$. Par Q11, pour $p\in\mathbb K[X]$,
$$\boxed{Jp=\sum_{k\geq0}\frac{p^{(k)}}{(k+1)!}}$$

### Q15
#### Solution

Posons $S=\sum_{k\geq0}D^k$. Par télescopage sur chaque polynôme, $(I-D)S=S(I-D)=I$. Donc **$D-I$ est inversible**, d’inverse $-S$.

Par Q4, $(Le_k)(0)=-1$ pour $k\geq1$, tandis que $Le_0=0$. D’après Q11, $L=-\sum_{k\geq1}D^k$. On en tire
$$\boxed{L=D(D-I)^{-1}}$$
ou, en écrivant $D=(D-I)+I$,
$$\boxed{L=I+(D-I)^{-1}}$$

**II.D — Degré et inversibilité**

### Q16
#### Solution

Écrivons $T=\sum_{k\geq0}a_kD^k$ et posons $m=\min\{k:a_k\neq0\}$, qui existe car $T\neq0$. Si $\deg p<m$, tous les termes sont nuls. Si $d=\deg p\geq m$, le terme $a_mD^mp$ est de degré $d-m$, et tous les termes d’indice supérieur sont nuls ou de degré strictement inférieur. Avec $n(T)=m$ on obtient
$$\boxed{\deg(Tp)=\max\{-1,\deg p-n(T)\}}$$

### Q17
#### Solution

D’après Q16, $Tp=0$ si et seulement si $\deg p<n(T)$. Ainsi
$$\boxed{\ker T=F_{n(T)-1}}$$
ce qui désigne $\{0\}$ lorsque $n(T)=0$.

### Q18
#### Solution

Si $T$ est inversible, alors $T1\neq0$ par injectivité. Comme $T1=a_0$, la condition $T1\neq0$ donne $n(T)=0$, donc la conservation du degré par Q16. Enfin, la conservation du degré donne l’injectivité et la stabilité de chaque $F_n$. Chaque restriction est donc bijective par dimension finie, ce qui donne la surjectivité globale. **Les trois conditions sont équivalentes.**

### Q19
#### Solution

En multipliant $TE_a=E_aT$ à gauche et à droite par $T^{-1}$, on obtient $E_aT^{-1}=T^{-1}E_a$ pour tout $a$. **L’inverse est shift-invariant.**

**II.E — Opérateurs delta**

### Q20
#### Solution

Par Q11, $T=\sum_{k\geq0}\alpha_kD^k$. Comme $TX=\alpha_0 X+\alpha_1$ est une constante non nulle,
$$\boxed{\alpha_0=0,\qquad \alpha_1=TX\neq0}$$
La somme commence donc à $k=1$.

### Q21
#### Solution

Posons
$$\boxed{U=\sum_{j\geq0}\alpha_{j+1}D^j}$$
Pour tout polynôme $p$, la somme définissant $Up$ est finie. En appliquant $D$ à ses termes puis en réindexant, on retrouve $Tp$, donc $DU=T$.

Par Q9, $U$ est shift-invariant. Il est inversible par Q18 car $U1=\alpha_1\neq0$. Pour tout autre facteur shift-invariant $V$, le même calcul sur chaque polynôme montre que les coefficients de $DV$ sont ceux de $V$ décalés d’un rang. Q10 impose $V=U$.

Pour $T=D$, **$U=I$**. Pour $T=L$, **$U=(D-I)^{-1}$** par Q15 et Q19.

### Q22
#### Solution

Q20 donne $n(T)=1$. Pour tout $p\neq0$, Q16 donne donc $\deg(Tp)=\deg p-1$, y compris si $p$ est constant. Ainsi **$\ker T=\mathbb K$**. Zéro est valeur propre. Pour $\lambda\neq0$, $T-\lambda I$ est shift-invariant et envoie $1$ sur $-\lambda$ : il est inversible par Q18. Ainsi
$$\boxed{\operatorname{Sp}(T)=\{0\}}$$

### Q23
#### Solution

D’après Q22, $F_n$ est stable et $T_n^{n+1}=0$. La restriction est donc un endomorphisme nilpotent. Pour $n=0$ elle est nulle, donc diagonalisable. Pour $n\geq1$ elle n’est pas nulle, puisque $T_nX\neq0$, et un endomorphisme nilpotent diagonalisable est nul. **$T_n$ est diagonalisable exactement pour $n=0$.**

### Q24
#### Solution

L’image de $T_n$ est incluse dans $F_{n-1}$ et son noyau est la droite des constantes. Son rang est donc $n=\dim F_{n-1}$, y compris pour $n=0$ avec notre notation. Ainsi
$$\boxed{\operatorname{Im}(T_n)=F_{n-1}}$$
Tout élément de $F_m$ a un antécédent dans $F_{m+1}$ ; **$T$ est surjectif.**

## Partie III — Suite de polynômes associée à un endomorphisme delta

**III.A — Construction et identité d’addition**

### Q25
#### Solution

Fixons $q_0=1$. Supposons $q_{n-1}$ construit, de degré $n-1$, avec $n\geq1$. Par Q24, il existe $h$ tel que $Qh=q_{n-1}$ ; par Q22, $\deg h=n$. Alors $q_n=h-h(0)$ a le degré, la valeur à l’origine et l’image prescrits. Deux choix satisfaisant ces conditions diffèrent d’un élément de $\ker Q=\mathbb K$ nul en zéro, donc coïncident. **La récurrence construit une unique suite associée.**

### Q26
#### Solution

Fixons $y\in\mathbb K$ et posons
$$H_n=E_yq_n-\sum_{k=0}^n q_{n-k}(y)q_k.$$
On a $H_0=0$. Pour $n\geq1$, la commutation de $Q$ et $E_y$, jointe à $Qq_0=0$ et $Qq_k=q_{k-1}$ pour $k\geq1$, donne $QH_n=H_{n-1}$. Si $H_{n-1}=0$, alors $H_n$ est constant. Or $H_n(0)=0$, puisque seul $q_0$ vaut $1$ en zéro, les autres $q_k$ s’y annulant. Par récurrence,
$$\boxed{q_n(x+y)=\sum_{k=0}^n q_k(x)q_{n-k}(y)}$$

**III.B — Réciproque**

### Q27
#### Solution

À l’indice zéro, l’identité donne $q_0=q_0^2$, donc $q_0=1$ puisque cette constante est non nulle. Les $q_k$ étant de degrés successifs, les $n+1$ premiers forment une base de $F_n$. Dans l’identité à $y=0$ et $n\geq1$, la comparaison des coefficients de $q_0$ dans cette base donne $q_n(0)=0$.

La famille entière est une base de $\mathbb K[X]$. Définissons $Q$ par $Qq_0=0$ et $Qq_n=q_{n-1}$ pour $n\geq1$. Pour tout $a$ et tout $n\geq1$,
$$\begin{aligned}
QE_aq_n&=\sum_{k=1}^n q_{n-k}(a)q_{k-1}\\
&=E_aq_{n-1}.
\end{aligned}$$
La commutation est aussi vraie sur $q_0$, donc sur toute la base. De plus $q_1=cX$ avec $c\neq0$, si bien que $QX=1/c$. Ainsi **$Q$ est delta et a pour suite associée $(q_n)$**. Il est unique : tout opérateur delta annule $q_0=1$ et ses valeurs sur les autres vecteurs de base sont imposées.

**III.C — Matrice dans la base associée**

### Q28
#### Solution

Dans une combinaison linéaire non triviale des $q_0,\ldots,q_n$, le terme de plus haut degré ne se compense pas. La famille est donc libre ; de cardinal $n+1=\dim F_n$, **c’est une base de $F_n$.**

### Q29
#### Solution

La colonne d’indice $j\geq1$ a pour seul coefficient non nul un $1$ à la ligne $j-1$ (indices numérotés à partir de zéro). La première colonne est nulle. La matrice de taille $n+1$ est donc
$$\begin{pmatrix}
0&1&&0\\
 &\ddots&\ddots&\\
 &&\ddots&1\\
0&&&0
\end{pmatrix}$$
avec la seule entrée $0$ si $n=0$. Par triangularité, **la trace et le déterminant sont nuls**, et
$$\boxed{\chi_{Q_n}(Z)=Z^{n+1}}$$

**III.D — Deux exemples**

### Q30
#### Solution

Les $e_n$ ont degré $n$, avec $e_0=1$ et $e_n(0)=0$ pour $n\geq1$. De plus $De_n=e_{n-1}$ pour $n\geq1$. Par unicité,
$$\boxed{q_n=\frac{X^n}{n!}}$$

### Q31
#### Solution

L’opérateur $\Delta=E_1-I$ est shift-invariant et $\Delta X=1$, donc delta. Posons $h_0=1$ et $h_n=\prod_{j=0}^{n-1}(X-j)/n!$. Pour $n\geq1$,
$$\begin{aligned}
h_n(X+1)-h_n(X)&=\frac{\prod_{j=0}^{n-2}(X-j)}{n!}\big[(X+1)-(X-n+1)\big]\\
&=h_{n-1}(X).
\end{aligned}$$
Le produit vide vaut $1$. Le degré et la valeur en zéro sont ceux prescrits ; donc
$$\boxed{q_n=\frac{X(X-1)\cdots(X-n+1)}{n!}\quad(n\geq1)}$$

**III.E — Formule de Taylor généralisée**

### Q32
#### Solution

L’opérateur $Q$ abaisse le degré, donc $Q^kp=0$ dès que $k>\deg p$ pour $p\neq0$. La somme définit ainsi un polynôme. Pour $k\leq j$, $Q^kq_j=q_{j-k}$, et pour $k>j$, $Q^kq_j=0$. Il en résulte $(Q^kq_j)(0)=\delta_{kj}$. En décomposant $p$ dans la base de Q28, on identifie son coefficient d’indice $k$ :
$$\boxed{p=\sum_{k\geq0}(Q^kp)(0)q_k}$$
L’égalité vaut aussi pour $p=0$.

### Q33
#### Solution

Appliquons Q32 à $E_xp$, puis $T$, puis l’évaluation en zéro. Par shift-invariance de $T$ et de $Q$, on obtient
$$\begin{aligned}
(Tp)(x)&=(TE_xp)(0)\\
&=\sum_{k\geq0}(Q^kp)(x)(Tq_k)(0).
\end{aligned}$$
Ainsi
$$\boxed{T=\sum_{k\geq0}(Tq_k)(0)Q^k}$$

**III.F — Dérivation numérique**

### Q34
#### Solution

Pour $Q=\Delta$ et $T=D$, le coefficient de $\Delta^k$ dans Q33 est $q_k'(0)$. Il est nul pour $k=0$ et vaut $(-1)^{k-1}(k-1)!/k!=(-1)^{k-1}/k$ pour $k\geq1$, d’après le produit de Q31. Le binôme donne
$$\Delta^k=\sum_{j=0}^k(-1)^{k-j}\binom{k}{j}E_j.$$
En multipliant les signes et en appliquant à $p$ de degré $d\geq1$, on trouve
$$\boxed{p'(X)=\sum_{k=1}^{d}\frac1k\sum_{j=0}^k(-1)^{j+1}\binom{k}{j}p(X+j)}$$

## Partie IV — Un peu de calcul ombral

**IV.A — Dérivée de Pincherle**

### Q35
#### Solution

Pour $k\geq1$, la formule de Leibniz donne $D^k(Xp)=XD^kp+kD^{k-1}p$. Le terme d’indice zéro ne contribue pas à $T(Xp)-XTp$. En sommant, les sommes étant finies sur $Xp$ et sur $p$, on obtient
$$\boxed{T'=\sum_{k\geq1}ka_kD^{k-1}}$$

### Q36
#### Solution

Par Q11, $T$ est une série en $D$. Par Q35, $T'$ aussi ; par Q9, **$T'$ est shift-invariant.**

### Q37
#### Solution

Si $T$ est delta, $T1=0$, de sorte que $T'1=TX\neq0$. Comme $T'$ est shift-invariant par Q36, Q18 donne **l’inversibilité de $T'$.**

### Q38
#### Solution

Notons $M$ la multiplication par $X$. En insérant $SMT$,
$$\begin{aligned}
(ST)'&=STM-SMT+SMT-MST\\
&=S(TM-MT)+(SM-MS)T.
\end{aligned}$$
Ainsi $\boxed{(ST)'=S'T+ST'}$.

**IV.B — Formules pour la suite associée**

### Q39
#### Solution

Comme $D'=I$, Q38 donne $Q'=U+DU'$. Les opérateurs $D,U,U^{-1},U'$ sont shift-invariants, donc commutent entre eux. Par Q38, $(U^n)'=nU^{n-1}U'$ ; en dérivant $U^nU^{-n}=I$, il vient
$$(U^{-n})'=-nU^{-n-1}U'.$$
Par conséquent, pour $n\geq1$,
$$\begin{aligned}
Q'U^{-n-1}(X^n)&=U^{-n}(X^n)+nU^{-n-1}U'(X^{n-1})\\
&=U^{-n}(X^n)-(U^{-n})'(X^{n-1})\\
&=X\,U^{-n}(X^{n-1}),
\end{aligned}$$
la dernière égalité étant la définition de la dérivée de Pincherle.

### Q40
#### Solution

Pour $n\geq0$, posons $b_n=Q'U^{-n-1}(X^n)/n!$. L’opérateur appliqué à $X^n$ est shift-invariant inversible par Q19 et Q37, donc $\deg b_n=n$. Comme $Q'=U+DU'$ et que $D$ commute aux autres facteurs, $b_0=1$. Par Q39, $b_n(0)=0$ pour $n\geq1$. Enfin, pour ces indices, la commutation des facteurs donne
$$Qb_n=\frac{1}{n!}Q'U^{-n}D(X^n)=b_{n-1}.$$
Par unicité, $b_n=q_n$. Q39 donne alors
$$\boxed{n!q_n=X\,U^{-n}(X^{n-1})}$$
Par la définition de $b_{n-1}$, $(Q')^{-1}q_{n-1}=U^{-n}(X^{n-1})/(n-1)!$, d’où
$$\boxed{nq_n=X\,(Q')^{-1}(q_{n-1})}$$

**IV.C — Polynômes associés à $L$**

### Q41
#### Solution

On a $(D-I)L=D$ par Q15 et $L\ell_n=\ell_{n-1}$ pour $n\geq1$. Ainsi
$$\boxed{\ell_n'=\ell_{n-1}'-\ell_{n-1}}$$
En dérivant $(D-I)(D-I)^{-1}=I$ au sens de Pincherle, on obtient $L'=-(D-I)^{-2}$, puisque $L=I+(D-I)^{-1}$. La seconde formule de Q40 donne
$$\begin{aligned}
n\ell_n&=-X(D-I)^2\ell_{n-1}\\
&=-X(D-I)D\ell_n.
\end{aligned}$$
Par conséquent
$$\boxed{X\ell_n''-X\ell_n'+n\ell_n=0}$$

Ici $U=(D-I)^{-1}$. La première formule de Q40 donne $n!\ell_n=X(D-I)^n(X^{n-1})$. Dans le binôme, le terme de dérivation d’ordre $j=n-k$ contribue, après division par $n!$, pour $1\leq k\leq n$, au coefficient de $X^k$ à hauteur de $(-1)^k\binom nk/[n(k-1)!]$. Il vient
$$\boxed{\ell_n(X)=\sum_{k=1}^n(-1)^k\binom{n-1}{k-1}\frac{X^k}{k!}}$$

**IV.D — Conjugaison à la dérivation**

### Q42
#### Solution

Les familles $(q_n)_{n\geq0}$ et $(e_n)_{n\geq0}$ sont deux bases de $\mathbb K[X]$ par Q28 et Q30. **Il existe un unique endomorphisme $T$ envoyant $q_n$ sur $e_n$ pour tout $n$**, et il est inversible car il envoie une base sur une base.

### Q43
#### Solution

Pour $n\geq1$, $TQT^{-1}e_n=Tq_{n-1}=e_{n-1}$. Pour $n=0$, l’image est nulle. Ce sont les valeurs de $D$ sur la base $(e_n)$, donc
$$\boxed{D=TQT^{-1}}$$

**IV.E — Dilatation et duplication**

### Q44
#### Solution

$W$ est linéaire et à valeurs polynomiales. Comme $\alpha\neq0$, la substitution de $X/\alpha$ à $X$ est son inverse des deux côtés. **$W$ est un automorphisme.**

### Q45
#### Solution

La dérivation de $p(X/\alpha)$, suivie de l’application de $W$, donne $WDW^{-1}=\alpha^{-1}D$. La conjugaison préservant compositions et inverses, Q15 donne
$$\boxed{P=\frac1\alpha D\left(\frac1\alpha D-I\right)^{-1}}$$

### Q46
#### Solution

Par Q45 et Q19, $P$ est un produit d’opérateurs shift-invariants. De plus, $W^{-1}X=X/\alpha$ et $LX=-1$, donc $PX=-1/\alpha$. **$P$ est delta.**

Les polynômes $W\ell_n$ ont les degrés et les valeurs en zéro requis, et $PW\ell_n=WL\ell_n=W\ell_{n-1}$ pour $n\geq1$. Par unicité,
$$\boxed{p_n=\ell_n(\alpha X)\quad(n\geq0)}$$

### Q47
#### Solution

Par Q15, $L-I=(D-I)^{-1}$ et $L=D(D-I)^{-1}$, d’où
$$\boxed{D=L(L-I)^{-1}}$$
La formule de Q45 s’écrit $P=D(D-\alpha I)^{-1}$. Or
$$D-\alpha I=\big[\alpha I+(1-\alpha)L\big](L-I)^{-1}.$$
Le crochet est inversible en tant que produit $(D-\alpha I)(L-I)$ de deux inversibles : pour $D-\alpha I$, appliquer Q18. En substituant dans $P$, on obtient
$$\boxed{P=L\big[\alpha I+(1-\alpha)L\big]^{-1}}$$

### Q48
#### Solution

Par Q43 appliquée à $L$, $TLT^{-1}=D$. En conjuguant Q47 par $T$,
$$\boxed{Q=D\big[\alpha I+(1-\alpha)D\big]^{-1}}$$
Notons $A=\alpha I+(1-\alpha)D$. Son inverse est shift-invariant par Q19, et $A^{-1}1=1/\alpha$. Ainsi $Q$ est shift-invariant et $QX=A^{-1}DX=1/\alpha$ ; **$Q$ est delta**.

La première formule de Q40, avec $U=A^{-1}$, donne $n!r_n=XA^n(X^{n-1})$. Le terme en $D^{n-k}$ du binôme donne, après division par $n!$, le coefficient $\binom nk\alpha^k(1-\alpha)^{n-k}/[n(k-1)!]$ de $X^k$. Donc $r_0=1$ et, pour $n\geq1$,
$$\boxed{r_n=\sum_{k=1}^n\binom{n-1}{k-1}\alpha^k(1-\alpha)^{n-k}\frac{X^k}{k!}}$$

### Q49
#### Solution

$T$ envoie la base $(\ell_0,\ldots,\ell_n)$ de $F_n$ sur $(e_0,\ldots,e_n)$, donc préserve les degrés. Il préserve aussi l’évaluation en zéro, puisque $\ell_k(0)=e_k(0)$ sur toute la base. Ainsi $(Tp_n)$ vérifie les normalisations de la suite associée à $Q$, et $QTp_n=TPp_n=Tp_{n-1}$ pour $n\geq1$. Par unicité, $Tp_n=r_n$. En appliquant $T^{-1}$ à Q48 et en utilisant Q46, on obtient
$$\boxed{\ell_n(\alpha X)=\sum_{k=1}^{n}\binom{n-1}{k-1}\alpha^k(1-\alpha)^{n-k}\ell_k(X)\quad(n\geq1)}$$

## Bilan

La représentation en puissances de $D$ caractérise les opérateurs shift-invariants. Pour un opérateur delta, la base associée transforme son action en un décalage d’indice et fournit une nouvelle formule de Taylor. Appliquée à $L=D(D-I)^{-1}$, la conjugaison de ce décalage à la dérivation donne la formule de duplication des polynômes de Laguerre de paramètre $-1$.
