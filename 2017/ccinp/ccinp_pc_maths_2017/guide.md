# CCINP PC — Mathématiques 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un problème en cinq parties, 46 questions, sur les temps d'attente de séquences de lettres (C, CC, CPC) produites par un automate (P proba $p$, C proba $q=1-p$). **Partie I** : $Y$ = attente de C, géométrique $\mathcal G(q)$, $E(Y)=1/q$, $V(Y)=p/q^2$. **Partie II** : séries entières $u_n(a)=-a^{-n-1}$, produits de Cauchy, décomposition en éléments simples. **Partie III** : $Z$ = attente de CC, récurrence $p_n=pp_{n-1}+pqp_{n-2}$, $G_Z(t)=\frac{q^2t^2}{1-pt-pqt^2}$, $R_Z=|a|>1$, $E(Z)=q^{-1}+q^{-2}$. **Partie IV** : matrice de transition $A$ (4×4), $\chi_A$, $\psi_A$, système $(E_t)$, $S_3=\frac{pq^2t^3}{\psi_A(t)}$, valeurs propres de module $<1$. **Partie V** : $T$ = attente de CPC, $G_T=S_3$, $R_T>1$, $E(T)=\frac1q+\frac1{(1-q)q^2}$. Questions les plus accessibles : Q1–Q6, Q12–Q16, Q24–Q28, Q39–Q41. Durée : 4 h sur l'ensemble.

---

# Partie I — Attente $Y$ de C

### Q1

> [!INDICATION]
> $Y=n$ ssi $n-1$ P puis C.

#### Solution

$P(Y=n)=p^{n-1}q$ : $Y\sim\mathcal G(q)$.

### Q2

> [!INDICATION]
> Série géométrique $\sum (pt)^{n-1}q t$.

#### Solution

$R_Y=\frac1p>1$, $G_Y(t)=\frac{qt}{1-pt}$.

### Q3

> [!INDICATION]
> Dériver deux fois $G_Y$ et évaluer en 1.

#### Solution

$G_Y'(1)=\frac1q$, $G_Y''(1)=\frac{2p}{q^2}$.

### Q4

> [!INDICATION]
> $E(Y)=G_Y'(1)$, $V(Y)=G_Y''(1)+G_Y'(1)-G_Y'(1)^2$.

> [!METHODE]
> Pour une variable à valeurs dans $\mathbb N^*$ de fonction génératrice $G$ : $E(X)=G'(1)$ et $V(X)=G''(1)+G'(1)-G'(1)^2$.

#### Solution

$E(Y)=\frac1q$, $V(Y)=\frac{p}{q^2}$.

# Partie II — Séries entières

### Q5

> [!INDICATION]
> $|u_n(a)z^n|^{1/n}\to|z|/|a|$.

#### Solution

Rayon $|a|$.

### Q6

> [!INDICATION]
> Série géométrique : $-\frac1a\sum(z/a)^n$.

#### Solution

$\sum u_n(a)z^n=\frac1{z-a}$.

### Q7

> [!INDICATION]
> Produit de Cauchy des deux séries de Q6 ; décomposition en éléments simples de $\frac1{(z-a)(z-b)}$.

#### Solution

$v_n=\frac{1}{(ab)^{n+1}}\sum_{k=0}^n\left(\frac ba\right)^k$.

> [!METHODE]
> $v_n=\frac{1}{a-b}(u_n(a)-u_n(b))=\frac{1}{a-b}\left(\frac{1}{b^{n+1}}-\frac{1}{a^{n+1}}\right)$, et la somme géométrique $\sum_{k=0}^n(b/a)^k=\frac{(b/a)^{n+1}-1}{b/a-1}$ redonne la forme de l'énoncé.

### Q8

> [!INDICATION]
> $|a|<|b|$ : le terme en $b^{-n-1}$ est négligeable.

#### Solution

$v_n\sim\frac{1}{(b-a)a^{n+1}}$.

### Q9

> [!INDICATION]
> Rayon par la règle de d'Alembert sur Q8 ; somme par Q7.

#### Solution

Rayon $|a|$ ; $\sum v_nz^n=\frac1{(z-a)(z-b)}$.

### Q10

> [!INDICATION]
> $f(t)=\lambda t^2\sum v_nt^n$ : multiplication par $t^2$ ne change pas le rayon.

#### Solution

$R_f=|a|$.

### Q11

> [!INDICATION]
> Décomposition en éléments simples de $g$ : pôles en $a,b,c$, tous de module $\ge|a|$.

#### Solution

$R_g\ge|a|$.

# Partie III — Attente $Z$ de CC

### Q12

> [!INDICATION]
> CC en 2 : $q^2$ ; en 3 : PCC.

#### Solution

$p_1=0$, $p_2=q^2$, $p_3=pq^2$.

### Q13

> [!INDICATION]
> Trois cas disjoints exhaustifs au bout de 2 lettres.

#### Solution

C'est un système complet.

### Q14

> [!INDICATION]
> Conditionner par les deux premières lettres ; utiliser la structure « retombe au niveau 0 si P ».

#### Solution

$p_n=pp_{n-1}+pqp_{n-2}$ pour $n\ge3$.

### Q15

> [!INDICATION]
> Multiplier Q14 par $t^n$, sommer de 3 à $+\infty$, utiliser Q12.

#### Solution

$G_Z(t)(1-pt-pqt^2)=q^2t^2$.

### Q16

> [!INDICATION]
> $Q(-1)=1+p-pq$, $Q(1)=1-p-pq$ ; utiliser $q=1-p$.

#### Solution

$Q(-1)=1+p^2>0$, $Q(1)=q^2>0$.

### Q17

> [!INDICATION]
> Racines du trinôme $-pqt^2-pt+1$.

#### Solution

$Q(t)=-pq(t-a)(t-b)$.

### Q18

> [!INDICATION]
> $ab=-\frac1{pq}$ et $a+b=\frac1q$ ; signe de $a,b$ ; utiliser $Q(1)>0$.

#### Solution

$1<|a|<|b|$.

### Q19

> [!INDICATION]
> $f(t)=\frac{q^2t^2}{Q(t)}=\frac{\lambda t^2}{(t-a)(t-b)}$ ; appliquer Q10.

> [!PIEGE]
> Le rayon est déterminé par le pôle le plus proche, $|a|$ (et non $|b|$).

#### Solution

$R_Z=|a|$, série associée $G_Z$.

### Q20

> [!INDICATION]
> Q15 donne la forme close.

#### Solution

$G_Z(t)=\frac{q^2t^2}{1-pt-pqt^2}$.

### Q21

> [!INDICATION]
> $R_Z=|a|>1$ : $G_Z$ est $C^\infty$ en 1. Calculer $G_Z'(1)$ avec $Q(1)=q^2$, $Q'(1)=-p(1+2q)$.

#### Solution

$E(Z)=q^{-1}+q^{-2}$ (et $V(Z)$ existe).

> [!METHODE]
> Détail : $G_Z'(1)=\frac{2q^2\cdot q^2+q^2\cdot p(1+2q)}{q^4}=\frac{2+p(1+2q)}{q^2}=\frac{1+q}{q^2}$ car $p(1+2q)=(1-q)(1+2q)=1+q-2q^2$.

### Q22

> [!INDICATION]
> $q^{-2}\ge1$.

#### Solution

$E(Z)\ge E(Y)+1$.

### Q23

> [!INDICATION]
> Après le premier C, il faut un nouveau C : au moins un lancer de plus.

#### Solution

Oui, on pouvait le prévoir : attendre CC demande au moins un lancer de plus que attendre le premier C.

# Partie IV — Algèbre linéaire

### Q24

> [!INDICATION]
> Quatrième colonne de $A$ nulle ; chercher $v$ tel que $Av=0$.

#### Solution

$0$ est valeur propre et $e_4=(0,0,0,1)^T$ est un vecteur propre associé (quatrième colonne de $A$ nulle).

> [!METHODE]
> $A e_4$ est la quatrième colonne de $A$, qui est nulle : $A e_4=0$.

### Q25

> [!INDICATION]
> Développer $\det(A-tI_4)$ par la dernière colonne.

#### Solution

$\chi_A(t)=t^4-t^3+pqt^2-p^2qt$ : $\alpha=pq$, $\beta=-p^2q$, $\gamma=0$.

### Q26

> [!INDICATION]
> $S=tAS+L\Leftrightarrow S-tAS=L\Leftrightarrow (I_4-tA)S=L$.

#### Solution

Équivalence évidente.

### Q27

> [!INDICATION]
> $\det(I-tA)=t^4\det(\frac1t I-A)$.

#### Solution

$\psi_A(t)=t^4\chi_A(1/t)$.

### Q28

> [!INDICATION]
> Q27 + Q25.

#### Solution

$\psi_A(t)=1-t+pqt^2-p^2qt^3$.

### Q29

> [!INDICATION]
> $\psi_A(0)=1\neq0$ : $I_4-tA$ inversible au voisinage de 0.

#### Solution

Unique solution $S=(I_4-tA)^{-1}L$.

### Q30

> [!INDICATION]
> $L=U_1$ (première colonne de $I_4-tA$) ; développer $(I_4-tA)S=L$.

#### Solution

$L=\sum_kU_kS_k$.

### Q31

> [!INDICATION]
> Multilinéarité et antisymétrie du déterminant.

#### Solution

$\det(U_1,U_2,U_3,L)=S_3\psi_A(t)$.

### Q32

> [!INDICATION]
> Calculer $\det(U_1,U_2,U_3,L)=pq^2t^3$ et diviser par Q31.

#### Solution

$S_3=\frac{pq^2t^3}{-p^2qt^3+pqt^2-t+1}$.

### Q33

> [!INDICATION]
> $\chi_{A^T}=\chi_A$.

#### Solution

$\lambda$ VP de $A^T$.

### Q34

> [!INDICATION]
> Dernière ligne de $A^T$ nulle et $\lambda\neq0$ ⇒ $x_4=0$ ; écrire les trois autres équations.

#### Solution

Système (H) en $x_1,x_2,x_3$.

### Q35

> [!INDICATION]
> Trois cas selon l'indice réalisant le max $M$ ; dans chaque cas, majorer $|\lambda|M$ strictement par $M$.

#### Solution

$|\lambda|<1$.

### Q36

> [!INDICATION]
> Q24 (racine 0) + Q35 (les trois autres de module $<1$) + degré 4.

#### Solution

$\chi_A(t)=t(t-\lambda_1)(t-\lambda_2)(t-\lambda_3)$, $0<|\lambda_i|<1$.

### Q37

> [!INDICATION]
> Q27 : $\psi_A(t)=(1-\lambda_1t)(1-\lambda_2t)(1-\lambda_3t)$ ; poser $a=1/\lambda_1$, etc.

#### Solution

$\psi_A(t)=\mu(t-a)(t-b)(t-c)$, $1<|a|\le|b|\le|c|$.

# Partie V — Attente $T$ de CPC

### Q38

> [!INDICATION]
> Transitions : 0-C→1, 1-P→2, 2-C→3 ; retours 0-P→0, 2-P→0, 1-C→1.

#### Solution

Schéma complété (état 3 absorbant).

### Q39

> [!INDICATION]
> Au départ, niveau 0.

#### Solution

$p_{0,0}=1$, les autres nuls.

### Q40

> [!INDICATION]
> Lire les transitions entrantes de chaque niveau.

#### Solution

Les quatre relations de récurrence.

### Q41

> [!INDICATION]
> Multiplier Q40 par $t^n$ et sommer.

#### Solution

$S(t)=tpS_0+tpS_2+1$, etc.

### Q42

> [!INDICATION]
> Comparer avec la définition de $A$ et $L$.

#### Solution

$S(t)=tAS(t)+L$.

### Q43

> [!INDICATION]
> $G_T=S_3$ (Q32) ; rayon = plus petit pôle, $|a|>1$ (Q37).

#### Solution

$G_T(t)=\frac{pq^2t^3}{-p^2qt^3+pqt^2-t+1}$, $R_T>1$.

### Q44

> [!INDICATION]
> $R_T>1$ : $G_T$ dérivable deux fois en 1.

#### Solution

$T$ admet espérance et variance.

### Q45

> [!INDICATION]
> $E(T)=G_T'(1)$ ; $\psi_A(1)=pq^2$, $\psi_A'(1)=-3p^2q+2pq-1$ ; remplacer $p=1-q$.

#### Solution

$E(T)=\frac1q+\frac1{(1-q)q^2}$.

### Q46

> [!INDICATION]
> Six niveaux 0..5 ; automate de la séquence CCPPC avec retours au plus long suffixe qui est préfixe ; matrice $5\times5$ ; $G_T=S_4=\det(U_1,\dots,U_4,L)/\psi_{A'}(t)$ ; espérance par $G_T'(1)$.

> [!METHODE]
> Schéma : 0-C→1-C→2-P→3-P→4-P→5 ; retours : 0-P→0, 1-P→0, 2-C→1, 3-C→1, 4-C→1.

#### Solution

Méthode décrite (matrice $A'$ de taille 5, vecteur $L=e_1$, formule de Cramer).

---

## Bilan

- Partie I : $Y\sim\mathcal G(q)$, $G_Y(t)=\frac{qt}{1-pt}$, $E(Y)=1/q$, $V(Y)=p/q^2$.
- Partie II : $u_n(a)=-a^{-n-1}$, $\sum u_n(a)z^n=\frac1{z-a}$ ; produit de Cauchy $v_n\sim\frac{1}{(b-a)a^{n+1}}$ ; rayons $|a|$.
- Partie III : $G_Z(t)=\frac{q^2t^2}{1-pt-pqt^2}$, $R_Z=|a|>1$, $E(Z)=q^{-1}+q^{-2}\ge E(Y)+1$.
- Partie IV : $\chi_A(t)=t^4-t^3+pqt^2-p^2qt$, $\psi_A(t)=1-t+pqt^2-p^2qt^3$, $S_3=\frac{pq^2t^3}{\psi_A(t)}$, valeurs propres de $A$ de module $<1$.
- Partie V : $G_T=S_3$, $R_T>1$, $E(T)=\frac1q+\frac1{(1-q)q^2}$ ; méthode générale pour CCPPC (matrice 5×5).
- Formules à retenir : $E(X)=G'(1)$, $V(X)=G''(1)+G'(1)-G'(1)^2$ ; $\sum u_n(a)z^n=\frac1{z-a}$ ; $G_Z$, $G_T$ ; $\psi_A$.
- Pièges : le rayon est donné par le pôle le plus proche (Q19) ; dans Q24 le vecteur propre de 0 est $e_4$ (colonne nulle de $A$) ; remplacer $p$ par $1-q$ en Q45 ; dans Q35, bien distinguer strictement les trois cas pour obtenir $|\lambda|<1$ et non $\le1$.
- Conseils de rédaction : citer le numéro de la question réutilisée (consigne du sujet), justifier les interversions série/somme et les rayons de convergence.
