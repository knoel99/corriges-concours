# CCINP PC — Mathématiques 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Trois exercices indépendants, 39 questions. **Exercice 1** : produit scalaire $(P|Q)=\int_0^{+\infty}PQe^{-t}dt$, endomorphisme $\alpha(P)=XP''+(1-X)P'$ de spectre $\{-k\}$, polynômes de Laguerre $P_k$ (base orthogonale), quadrature de Gauss exacte sur $\mathbb R_{n-1}[X]$ avec les racines de $P_n$. **Exercice 2** : ED $x^2(1-x)y''-x(1+x)y'+y=2x^3$ — solutions DSE de l'homogène ($\frac{\lambda x}{1-x}$), changement $z=(\frac1x-1)y$, solutions explicites. **Exercice 3** : marche aléatoire sur un triangle avec matrice de transition $M$, $V_n=M^nV_0$, $p_n=\frac13+\frac{2(-1)^n}{3\cdot4^n}$, nombre moyen de passages $a_n=\frac n3-\frac2{15}(1-(-\frac14)^n)$, temps d'attente $T_B\sim\mathcal G(\frac14)$, $E(T_B)=4$. Questions les plus accessibles : Q1–Q4, Q6–Q11, Q15–Q16, Q18–Q22, Q28–Q31, Q35. Durée : environ 1 h 20 par exercice.

---

# EXERCICE 1 — Polynômes de Laguerre et quadrature de Gauss

## Partie I — Produit scalaire

### Q1

> [!INDICATION]
> En $+\infty$, un polynôme est négligeable devant $e^{t/2}$.

#### Solution

L'intégrale converge.

### Q2

> [!INDICATION]
> Symétrie/bilinéarité évidentes ; pour la positivité, utiliser la continuité de $P^2e^{-t}$.

> [!METHODE]
> Si $\int_0^{+\infty}P^2e^{-t}dt=0$ avec $P^2e^{-t}\ge0$ continue, alors $P^2e^{-t}\equiv0$, donc $P\equiv0$.

#### Solution

C'est un produit scalaire.

### Q3

> [!INDICATION]
> IPP avec $u=t^k$, $dv=e^{-t}dt$ ; les bords sont nuls.

#### Solution

$\int_0^{+\infty}t^ke^{-t}dt=k\int_0^{+\infty}t^{k-1}e^{-t}dt$.

### Q4

> [!INDICATION]
> Récurrence avec Q3 et $(1|1)=1$.

#### Solution

$(X^k|1)=k!$.

## Partie II — Base orthogonale

### Q5

> [!INDICATION]
> Linéarité évidente ; stabilité car $\deg\alpha(P)\le\max(\deg XP'',\deg(1-X)P')\le n$.

#### Solution

$\alpha$ est un endomorphisme de $\mathbb R_n[X]$.

### Q6

> [!INDICATION]
> Calculer $\alpha(X^k)=k^2X^{k-1}-kX^k$ ; lire les colonnes.

> [!PIEGE]
> Ne pas oublier le terme $k^2X^{k-1}$ (venant de $XP''+(1-X)P'$).

#### Solution

Matrice triangulaire : $-k$ en $(k,k)$, $k^2$ en $(k-1,k)$.

### Q7

> [!INDICATION]
> Triangulaire ⇒ spectre sur la diagonale ; $n+1$ VP distinctes en dimension $n+1$ ⇒ diagonalisable.

#### Solution

$\operatorname{Sp}(\alpha)=\{-k\mid k\in\llbracket0,n\rrbracket\}$, $\alpha$ diagonalisable.

### Q8

> [!INDICATION]
> VP simple (diagonalisable) ⇒ dimension du sous-espace propre = 1.

#### Solution

$\dim\ker(\alpha+k\mathrm{Id})=1$.

### Q9

> [!INDICATION]
> Le sous-espace propre est une droite ; fixer le coefficient dominant à 1 fixe le polynôme.

#### Solution

Unique $P_k$ unitaire tel que $\alpha(P_k)=-kP_k$.

### Q10

> [!INDICATION]
> Comparer les degrés dans $\alpha(P_k)=-kP_k$ : le coefficient de $X^d$ dans $\alpha(P_k)$ est $-d\,a_d$.

#### Solution

$\deg P_k=k$.

### Q11

> [!INDICATION]
> Résoudre $\alpha(P)=-kP$ pour $k=0,1$ ; vérifier $P_2$ par le calcul.

#### Solution

$P_0=1$, $P_1=X-1$, $P_2=X^2-4X+2$ ✓.

### Q12

> [!INDICATION]
> Dériver $tP'(t)Q(t)e^{-t}$ et intégrer ; les bords en $0$ et $+\infty$ sont nuls.

> [!METHODE]
> $(tP'Qe^{-t})'=tP''Qe^{-t}+tP'Q'e^{-t}$, d'où le résultat par IPP.

#### Solution

$(\alpha(P)|Q)=-\int_0^{+\infty}tP'(t)Q'(t)e^{-t}dt$.

### Q13

> [!INDICATION]
> Le membre de droite de Q12 est symétrique en $P,Q$.

#### Solution

$(\alpha(P)|Q)=(P|\alpha(Q))$ : $\alpha$ est autoadjoint.

### Q14

> [!INDICATION]
> Pour $k\neq j$ : $(P_k|P_j)=\frac1{-k}(\alpha(P_k)|P_j)=\frac1{-k}(P_k|\alpha(P_j))=\frac j{-k}(P_k|P_j)$ ⇒ orthogonalité. Degrés échelonnés ⇒ base.

#### Solution

$(P_0,\dots,P_n)$ est une base orthogonale de $\mathbb R_n[X]$.

## Partie III — Quadrature de Gauss

### Q15

> [!INDICATION]
> $(*)$ par linéarité équivaut à $(*)$ pour $P=X^k$, $k=0..n-1$ ; utiliser Q4 : $k!=\sum\lambda_ix_i^k$. C'est un système de Vandermonde.

#### Solution

$(*)$ ⇔ $V\lambda=(0!,\dots,(n-1)!)^T$.

### Q16

> [!INDICATION]
> $x_i$ distincts ⇒ Vandermonde inversible.

#### Solution

Unique $(\lambda_1,\dots,\lambda_n)$.

### Q17

> [!INDICATION]
> Prendre $P=P_n^2$ : membre de gauche $>0$ (Q2), membre de droite nul car $P_n(x_i)=0$.

> [!PIEGE]
> La quadrature de Gauss-Laguerre est exacte jusqu'au degré $2n-1$, pas $2n$ : $P_n^2$ (degré $2n$) fait échouer l'égalité.

#### Solution

$P=P_n^2\in\mathbb R_{2n}[X]$ ne vérifie pas $(*)$.

---

# EXERCICE 2 — Équation différentielle

## Partie I — Solutions DSE de (H)

### Q18

> [!INDICATION]
> Une série entière est $C^\infty$ sur son disque ouvert ; dériver terme à terme (même rayon).

#### Solution

$f'(x)=\sum_{n\ge1}na_nx^{n-1}$, $f''(x)=\sum_{n\ge2}n(n-1)a_nx^{n-2}$, rayon $r$.

### Q19

> [!INDICATION]
> Injecter les DSE ; le coefficient de $x^n$ ($n\ge2$) vaut $(n-1)^2(a_n-a_{n-1})$.

> [!METHODE]
> Détail : $x^2f''$ contribue $n(n-1)a_n$, $-x^3f''$ contribue $-(n-1)(n-2)a_{n-1}$, $-xf'$ contribue $-na_n$, $-x^2f'$ contribue $-(n-1)a_{n-1}$, $f$ contribue $a_n$ ; total $(n-1)^2(a_n-a_{n-1})$.

#### Solution

Membre de gauche $=a_0+\sum_{n\ge2}(n-1)^2(a_n-a_{n-1})x^n$.

### Q20

> [!INDICATION]
> Annulation de tous les coefficients.

#### Solution

$f$ solution de (H) ssi $a_0=0$ et $a_n=a_1$ pour tout $n\ge1$.

### Q21

> [!INDICATION]
> $f(x)=a_1\sum_{n\ge1}x^n$ : série géométrique de rayon 1.

#### Solution

$r\ge1$ et $f(x)=\frac{\lambda x}{1-x}$ sur $]-1,1[$.

### Q22

> [!INDICATION]
> Vérifier directement (ou par les coefficients).

#### Solution

$g(x)=\frac{\lambda x}{1-x}$ est solution de (H), DSE sur $]-1,1[$.

## Partie II — Solutions de (E) sur $I$

### Q23

> [!INDICATION]
> $z=(\frac1x-1)y$ est $C^2$ sur $I$ car $x\neq0$ ; dériver deux fois.

#### Solution

$z'=-\frac y{x^2}+(\frac1x-1)y'$, $z''=\frac{2y}{x^3}-\frac{2y'}{x^2}+(\frac1x-1)y''$.

### Q24

> [!INDICATION]
> Avec Q23, calculer $xz''+z'$ et reconnaître $\frac1{x^2}\times$[membre de gauche de (E)].

#### Solution

$y$ solution de (E) ⇔ $z$ solution de $xz''+z'=2x$.

### Q25

> [!INDICATION]
> $(xz')'=2x$ : primitiver.

#### Solution

$z'(x)=x+\frac\lambda x$.

### Q26

> [!INDICATION]
> Intégrer $z'$, puis $y=\frac{xz}{1-x}$.

#### Solution

$y(x)=\frac{x(\frac{x^2}2+\lambda\ln x+\mu)}{1-x}$, $\lambda,\mu\in\mathbb R$.

## Partie III — Sur $]0,+\infty[$

### Q27

> [!INDICATION]
> Prolongement $C^2$ en $1$ : il faut $z(1)=0$ (le dénominateur $1-x$ s'annule), soit $\mu=-\frac12$.

> [!PIEGE]
> Ne pas oublier que $z$ lui-même est $C^\infty$ partout ; c'est le quotient par $1-x$ qui exige $z(1)=0$.

#### Solution

$y(x)=-\frac{x(x+1)}2+\frac{\lambda x\ln x}{1-x}$, $\lambda\in\mathbb R$.

---

# EXERCICE 3 — Marche aléatoire sur A, B, C

## Partie I — Probabilités

### Q28

> [!INDICATION]
> $V_0=e_1$ ; $V_1=MV_0$ (première colonne de $M$).

#### Solution

$p_0=1,q_0=r_0=0$ ; $p_1=\frac12,q_1=r_1=\frac14$.

### Q29

> [!INDICATION]
> Depuis chaque point : $\frac12$ de rester, $\frac14$ vers chacun des deux autres.

#### Solution

$V_{n+1}=MV_n$.

### Q30

> [!INDICATION]
> $V_n=M^nV_0$ ; lire la première colonne de $M^n$ (formule admise).

#### Solution

$p_n=\frac13+\frac{2(-1)^n}{3\cdot4^n}$, $q_n=r_n=\frac13-\frac{(-1)^n}{3\cdot4^n}$.

### Q31

> [!INDICATION]
> $(-1/4)^n\to0$. Interprétation : loi stationnaire uniforme.

#### Solution

$p_n,q_n,r_n\to\frac13$.

## Partie II — Nombre moyen de passages en A

### Q32

> [!INDICATION]
> $X_k$ indicatrice de $A_k$ : la somme compte les passages en A.

#### Solution

$\sum X_k$ = nombre de passages en A entre 1 et $n$ ; $E(\sum X_k)=a_n$.

### Q33

> [!INDICATION]
> $E(X_n)=P(A_n)=p_n$.

#### Solution

$E(X_n)=p_n$.

### Q34

> [!INDICATION]
> $a_n=\sum_{k=1}^np_k$ ; sommer la série géométrique $\sum(-1/4)^k$.

#### Solution

$a_n=\frac n3-\frac2{15}\left(1-(-\frac14)^n\right)$.

## Partie III — Temps d'attente $T_B$

### Q35

> [!INDICATION]
> $P(T_B=1)=P(B_1)$. Pour $T_B=2$ : conditionner par la position à l'étape 1 ($A_1$ ou $C_1$, proba d'aller en B = $\frac14$).

#### Solution

$P(T_B=1)=\frac14$, $P(T_B=2)=\frac12\cdot\frac14+\frac14\cdot\frac14=\frac3{16}$.

### Q36

> [!INDICATION]
> Partition de $\Omega$.

#### Solution

$B_n=\Omega\setminus(A_n\cup C_n)$.

### Q37

> [!INDICATION]
> Si pas en B aux étapes 1,2, le pion est en A ou C à l'étape 2 ; depuis A ou C, proba $\frac14$ d'aller en B.

#### Solution

$P(B_3\,|\,\overline{B_2}\cap\overline{B_1})=\frac14$.

### Q38

> [!INDICATION]
> Récurrence avec la relation admise ; $T_B=0$ est l'événement « jamais B », de proba $\lim(3/4)^n=0$.

> [!METHODE]
> On obtient une loi géométrique de paramètre $\frac14$ sur $\mathbb N^*$ : $P(T_B=k)=\frac14(\frac34)^{k-1}$.

#### Solution

$P(T_B=k)=\frac14(\frac34)^{k-1}$, $P(T_B=0)=0$.

### Q39

> [!INDICATION]
> Espérance d'une géométrique de paramètre $p$ : $\frac1p$.

#### Solution

$E(T_B)=4$.

---

## Bilan

- Exercice 1 : $\alpha$ autoadjoint pour $(P|Q)=\int PQe^{-t}$, spectre $\{-k\}$, Laguerre $P_k$ base orthogonale ; quadrature de Gauss-Laguerre exacte sur $\mathbb R_{n-1}[X]$ (Vandermonde inversible), mais pas sur $\mathbb R_{2n}[X]$ ($P_n^2$).
- Exercice 2 : solutions DSE de (H) = $\frac{\lambda x}{1-x}$ ; changement $z=(\frac1x-1)y$ ⇒ $xz''+z'=2x$ ; solutions de (E) sur $I$ : $y=\frac{x(x^2/2+\lambda\ln x+\mu)}{1-x}$ ; sur $]0,+\infty[$ : $\mu=-\frac12$ (prolongement en 1).
- Exercice 3 : $V_n=M^nV_0$, $p_n=\frac13+\frac{2(-1)^n}{3\cdot4^n}$ (limite $\frac13$), $a_n=\frac n3-\frac2{15}(1-(-\frac14)^n)$, $T_B\sim\mathcal G(\frac14)$, $E(T_B)=4$.
- Formules à retenir : $(X^k|1)=k!$ ; $\alpha(X^k)=k^2X^{k-1}-kX^k$ ; $(\alpha(P)|Q)=-\int tP'Q'e^{-t}$ ; $M^n$ admise ; loi géométrique $P(T=k)=p(1-p)^{k-1}$, $E(T)=1/p$.
- Conseils de rédaction : justifier les bords nuls dans les IPP, l'inversibilité de Vandermonde, et le prolongement en 1 (Q27).
