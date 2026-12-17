# Mines-Ponts PSI — Maths 2 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PSI, session 2017 (durée 3 h, calculatrice et tout dispositif électronique interdits) : le problème « Endomorphismes échangeurs » comporte six parties A à F et 22 questions. Tous les espaces vectoriels sont des $\mathbb{C}$-espaces vectoriels.

**Définitions retenues** (les symboles de l'extraction étant partiellement illisibles, on adopte la lecture standard, unique cohérente avec la suite de l'énoncé) : un endomorphisme $u$ de $E$ est un **échangeur** s'il existe des sous-espaces vectoriels $F$ et $G$ de $E$ tels que $E = F \oplus G$, $u(F) \subset G$ et $u(G) \subset F$. Deux endomorphismes $u$ et $v$ de $E$ sont **semblables** s'il existe $\varphi \in \mathrm{GL}(E)$ tel que $v = \varphi \circ u \circ \varphi^{-1}$. $u$ est de **carré nul** si $u^2 = 0$, **nilpotent** s'il existe $n \geq 1$ tel que $u^n = 0$.

**Objectif** : pour $u \in L(E)$ avec $E$ de dimension finie, établir l'équivalence entre :

- (C1) $u$ est échangeur ;
- (C2) il existe $a, b \in L(E)$, tous deux de carré nul, tels que $u = a + b$ ;
- (C3) $u$ et $-u$ sont semblables.

**Découpage** : la partie A (dimension 2) fait apparaître les trois conditions ; la partie B montre (C1) ⇒ (C2) et (C3) par des matrices par blocs ; la partie C montre (C2) ⇒ (C1) lorsque $u$ est un automorphisme ; la partie D développe un principe de décomposition en noyaux itérés (sous-espaces caractéristiques), essentiel pour les parties E et F ; la partie E traite le cas non bijectif (on y admet que tout endomorphisme nilpotent est échangeur) ; la partie F montre (C3) ⇒ (C1) par récurrence sur la dimension, via l'étude de $\varphi^2$. Les parties A et B sont indépendantes ; les résultats de D servent en E et F.

## Partie A — Quelques considérations en dimension 2

### Q1
#### Solution
Si (C3) est vérifiée, il existe $\varphi \in \mathrm{GL}(E)$ tel que $-u = \varphi \circ u \circ \varphi^{-1}$. La trace étant invariante par similitude :
$$\operatorname{tr}(-u) = \operatorname{tr}(\varphi \circ u \circ \varphi^{-1}) = \operatorname{tr}(u)$$
donc $-\operatorname{tr}(u) = \operatorname{tr}(u)$, d'où :
$$\boxed{\operatorname{tr}(u) = 0}$$

### Q2
#### Solution
En dimension 2, le polynôme caractéristique de $u$ est $\chi_u(X) = X^2 - \operatorname{tr}(u)\,X + \det(u)$. Par le théorème de Cayley–Hamilton :
$$u^2 - \operatorname{tr}(u)\,u + \det(u)\,I_E = 0$$
Comme $\operatorname{tr}(u) = 0$ et $\lambda^2 = -\det(u)$ :
$$\boxed{u^2 = -\det(u)\,I_E = \lambda^2 I_E}$$

Soit $\mu$ une valeur propre de $u$ et $x \neq 0$ un vecteur propre associé : $u(x) = \mu x$ entraîne $u^2(x) = \mu^2 x = \lambda^2 x$, donc $\mu^2 = \lambda^2$, soit $\mu = \lambda$ ou $\mu = -\lambda$. De plus $\det(u) \neq 0$ donne $\lambda \neq 0$, donc $\lambda \neq -\lambda$. Le polynôme caractéristique s'écrit aussi :
$$\chi_u(X) = X^2 + \det(u) = X^2 - \lambda^2 = (X - \lambda)(X + \lambda)$$
Les deux valeurs propres $\lambda$ et $-\lambda$ sont donc chacune de multiplicité algébrique 1, et chaque sous-espace propre est de dimension exactement 1 :
$$\boxed{\operatorname{Sp}(u) = \{\lambda, -\lambda\}}$$
$$\boxed{\dim E_\lambda(u) = 1}$$
$$\boxed{\dim E_{-\lambda}(u) = 1}$$

### Q3
#### Solution
Soient $e_1 \in E_\lambda(u)$ et $e_2 \in E_{-\lambda}(u)$ non nuls. Comme $\lambda \neq -\lambda$, la famille $(e_1, e_2)$ est libre, donc c'est une base de $E$ (dimension 2). Posons :
$$D := \operatorname{Vect}(e_1 + e_2)$$
Alors :
$$u(e_1 + e_2) = \lambda e_1 - \lambda e_2$$
Les vecteurs $\lambda e_1 - \lambda e_2$ et $e_1 + e_2$ ne sont pas colinéaires (sinon on aurait $\lambda = -\lambda$, contredisant $\lambda \neq 0$), donc :
$$u(D) \not\subset D$$
Posons $F := D$ et $G := u(D) = \operatorname{Vect}(e_1 - e_2)$. La famille $(e_1 + e_2, e_1 - e_2)$ est libre (matrice de passage de déterminant $-2 \neq 0$), donc $E = F \oplus G$. Enfin :
$$u(F) = G \subset G$$
$$u(G) = u^2(F) = \lambda^2 F \subset F$$
**$u$ est échangeur.**

## Partie B — La condition (C1) implique (C2) et (C3)

### Q4
#### Solution
On considère $M = \begin{pmatrix} 0_n & A \\ B & 0_p \end{pmatrix}$ dans $M_{n+p}(\mathbb{C})$, avec $A \in M_{n,p}(\mathbb{C})$ et $B \in M_{p,n}(\mathbb{C})$. Le calcul par blocs donne :
$$M^2 = \begin{pmatrix} AB & 0_n \\ 0_p & BA \end{pmatrix}$$
Posons :
$$M_1 := \begin{pmatrix} 0_n & A \\ 0_{p,n} & 0_p \end{pmatrix}$$
$$M_2 := \begin{pmatrix} 0_n & 0_{n,p} \\ B & 0_p \end{pmatrix}$$
Alors $M = M_1 + M_2$ et, toujours par blocs :
$$M_1^2 = 0_{n+p}$$
$$M_2^2 = 0_{n+p}$$
**$M$ est somme de deux matrices de carré nul.**

### Q5
#### Solution
La matrice $D = \begin{pmatrix} I_n & 0_{n,p} \\ 0_{p,n} & -I_p \end{pmatrix}$ vérifie $D^2 = I_{n+p}$, donc $D$ est inversible et :
$$D^{-1} = D$$
Par blocs :
$$DMD^{-1} = \begin{pmatrix} 0_n & -A \\ -B & 0_p \end{pmatrix} = -M$$
**$M$ est semblable à $-M$.**

### Q6
#### Solution
Pour $i \in [\![1,n]\!]$, $u(f_i) \in G$ s'exprime sur la base $(g_1, \dots, g_p)$ seule, donc sa colonne de coordonnées dans $\mathcal{B}$ a ses $n$ premières composantes nulles. Pour $j \in [\![1,p]\!]$, $u(g_j) \in F$ a ses $p$ dernières composantes nulles. Ainsi :
$$\operatorname{Mat}_{\mathcal{B}}(u) = \begin{pmatrix} 0_n & C \\ D & 0_p \end{pmatrix}$$
où $C \in M_{n,p}(\mathbb{C})$ a pour colonnes les coordonnées des $u(g_j)$ dans $(f_1, \dots, f_n)$, et $D \in M_{p,n}(\mathbb{C})$ a pour colonnes les coordonnées des $u(f_i)$ dans $(g_1, \dots, g_p)$ : la matrice de $u$ dans $\mathcal{B}$ est **antidiagonale par blocs**.

### Q7
#### Solution
Si $F \neq \{0\}$ et $G \neq \{0\}$, la matrice de Q6 relève de Q4. D'après Q4, $\operatorname{Mat}_{\mathcal{B}}(u) = P + Q$ avec $P^2 = Q^2 = 0_{n+p}$ ; soient $a, b \in L(E)$ de matrices respectives $P$ et $Q$ dans $\mathcal{B}$ : $\operatorname{Mat}_{\mathcal{B}}(a^2) = P^2 = 0$ donc $a^2 = 0$, de même $b^2 = 0$, et $u = a + b$ : **(C2)**. D'après Q5, il existe une matrice inversible $D$ telle que $D\operatorname{Mat}_{\mathcal{B}}(u)D^{-1} = -\operatorname{Mat}_{\mathcal{B}}(u)$ ; l'automorphisme $\varphi$ de $E$ de matrice $D$ dans $\mathcal{B}$ vérifie $-u = \varphi \circ u \circ \varphi^{-1}$ : **(C3)**.

Si $F = \{0\}$ (ou $G = \{0\}$), alors $E = G$ et $u(G) \subset F = \{0\}$, donc $u = 0$ ; on a $u = 0 + 0$ avec $0$ de carré nul, et $-u = u$ : (C2) et (C3) sont alors triviales.

## Partie C — La condition (C2) implique la condition (C1) : cas d'un automorphisme

### Q8
#### Solution
Si $f^2 = 0$, alors pour tout $x \in E$, $f(f(x)) = 0$, donc :
$$\operatorname{Im} f \subset \operatorname{Ker} f$$
Le théorème du rang donne $\dim E = \dim \operatorname{Ker} f + \dim \operatorname{Im} f$, d'où :
$$\dim E \leq 2\dim \operatorname{Ker} f$$
$$\boxed{\dim \operatorname{Ker} f \geq \frac{\dim E}{2}}$$

### Q9
#### Solution
Soit $x \in E$. Comme $u$ est inversible :
$$x = u(u^{-1}(x)) = a(u^{-1}(x)) + b(u^{-1}(x)) \in \operatorname{Im} a + \operatorname{Im} b \subset \operatorname{Ker} a + \operatorname{Ker} b$$
(car $a^2 = b^2 = 0$ donnent $\operatorname{Im} a \subset \operatorname{Ker} a$ et $\operatorname{Im} b \subset \operatorname{Ker} b$). Donc $E = \operatorname{Ker} a + \operatorname{Ker} b$. Si $x \in \operatorname{Ker} a \cap \operatorname{Ker} b$, alors $u(x) = (a+b)(x) = 0$, et l'injectivité de $u$ donne $x = 0$ : la somme est directe.
$$E = \operatorname{Ker} a \oplus \operatorname{Ker} b$$
Par Q8, $\dim \operatorname{Ker} a \geq \frac{\dim E}{2}$ et $\dim \operatorname{Ker} b \geq \frac{\dim E}{2}$ ; comme leur somme vaut $\dim E$, chacune vaut exactement $\frac{\dim E}{2}$. Enfin $\operatorname{Im} a \subset \operatorname{Ker} a$ et $\dim \operatorname{Im} a = \dim E - \dim \operatorname{Ker} a = \frac{\dim E}{2} = \dim \operatorname{Ker} a$, donc :
$$\operatorname{Ker} a = \operatorname{Im} a$$
$$\operatorname{Ker} b = \operatorname{Im} b$$

### Q10
#### Solution
Posons $F := \operatorname{Ker} a$ et $G := \operatorname{Ker} b$. D'après Q9, $E = F \oplus G$. De plus :
$$u(F) = (a+b)(F) = b(F) \subset \operatorname{Im} b = G$$
$$u(G) = (a+b)(G) = a(G) \subset \operatorname{Im} a = F$$
**$u$ est échangeur.**

## Partie D — Intermède : un principe de décomposition

Dans toute cette partie, $f \in L(E)$ avec $E$ de dimension finie, $\lambda \in \mathbb{C}$ est fixé et $v := f - \lambda I_E$.

### Q11
#### Solution
Si $x \in \operatorname{Ker} v^k$, alors $v^k(x) = 0$ donc $v^{k+1}(x) = v(v^k(x)) = 0$ : $x \in \operatorname{Ker} v^{k+1}$. Ainsi :
$$\operatorname{Ker} v^k \subset \operatorname{Ker} v^{k+1}$$
La suite $(\operatorname{Ker} v^k)_{k \in \mathbb{N}}$ est **croissante** pour l'inclusion.

### Q12
#### Solution
La suite des $\dim \operatorname{Ker} v^k$ est croissante (Q11) et majorée par $\dim E$ : il existe $p \in \mathbb{N}$ tel que $\dim \operatorname{Ker} v^p = \dim \operatorname{Ker} v^{p+1}$, d'où $\operatorname{Ker} v^p = \operatorname{Ker} v^{p+1}$. Montrons par récurrence que $\operatorname{Ker} v^k = \operatorname{Ker} v^{k+1}$ pour tout $k \geq p$ : si $\operatorname{Ker} v^k = \operatorname{Ker} v^{k+1}$ et $x \in \operatorname{Ker} v^{k+2}$, alors $v(x) \in \operatorname{Ker} v^{k+1} = \operatorname{Ker} v^k$, donc $v^{k+1}(x) = 0$, c'est-à-dire $x \in \operatorname{Ker} v^{k+1}$. D'où :
$$\forall k \geq p,\quad \operatorname{Ker} v^k = \operatorname{Ker} v^p$$
et :
$$\bigcup_{k \in \mathbb{N}} \operatorname{Ker} v^k = \operatorname{Ker} v^p$$
Si $p$ est impair, on remplace $p$ par $p+1 \geq p$ : **$p$ peut être choisi pair**.

### Q13
#### Solution
On fixe $p$ pair tel que la chaîne est stable à partir de $p$. Comme $2p \geq p$ et $\operatorname{Ker} v^{2p} = \operatorname{Ker} v^p$ :
$$E_\lambda(f) = \bigcup_{k \in \mathbb{N}} \operatorname{Ker} v^k = \operatorname{Ker} v^p = \operatorname{Ker} v^{2p}$$
Par le théorème du rang, $\dim \operatorname{Im} v^{2p} = \dim E - \dim \operatorname{Ker} v^{2p} = \dim E - \dim \operatorname{Ker} v^p = \dim \operatorname{Im} v^p$ ; comme $\operatorname{Im} v^{2p} \subset \operatorname{Im} v^p$, on a $\operatorname{Im} v^{2p} = \operatorname{Im} v^p$ : l'endomorphisme $v^p$ restreint à $\operatorname{Im} v^p$ est surjectif, donc bijectif (dimension finie).

Soit $x \in E$ : $v^p(x) \in \operatorname{Im} v^p$, donc il existe $y \in \operatorname{Im} v^p$ tel que $v^p(y) = v^p(x)$, c'est-à-dire $x - y \in \operatorname{Ker} v^p = E_\lambda(f)$. Si $z \in E_\lambda(f) \cap \operatorname{Im} v^p$, avec $z = v^p(x)$, alors $v^p(z) = 0$ donne $x \in \operatorname{Ker} v^{2p} = \operatorname{Ker} v^p$, donc $z = 0$. Finalement :
$$E = E_\lambda(f) \oplus \operatorname{Im} v^p$$

Stabilité : $v$ commute avec $f$ ; si $x \in \operatorname{Ker} v^{2p}$ alors $v^{2p}(v(x)) = v(v^{2p}(x)) = 0$, donc $v(x) \in E_\lambda(f)$ ; et $v(\operatorname{Im} v^p) \subset \operatorname{Im} v^p$. Les deux sous-espaces sont stables par $v$, donc par $f = v + \lambda I_E$.

### Q14
#### Solution
Sur $\operatorname{Im} v^p$, $v^p$ est bijectif (Q13), donc $v$ y est injectif : $f - \lambda I_E = v$ n'y admet pas 0 comme valeur propre, c'est-à-dire :
$$\lambda \notin \operatorname{Sp}\bigl(f|_{\operatorname{Im} v^p}\bigr)$$

Si $E_\lambda(f) \neq \{0\}$ : $v$ est nilpotent sur $E_\lambda(f)$ (car $v^{2p} = 0$ sur $\operatorname{Ker} v^{2p}$), donc non injectif sur ce sous-espace non nul, et 0 est sa seule valeur propre. Ainsi $\lambda$ est valeur propre de $f|_{E_\lambda(f)}$, et c'est l'unique :
$$\operatorname{Sp}\bigl(f|_{E_\lambda(f)}\bigr) = \{\lambda\}$$

### Q15
#### Solution
Soit $q := \dim \operatorname{Im} v^p$. Sur $\operatorname{Im} v^p$, les valeurs propres de $f$ sont des valeurs propres de $f$ différentes de $\lambda$ (Q14), donc toutes égales à $\mu$ par hypothèse. Le polynôme caractéristique de $f|_{\operatorname{Im} v^p}$ est donc :
$$\chi_{f|_{\operatorname{Im} v^p}}(X) = (X - \mu)^q$$
Par Cayley–Hamilton, $(f - \mu I_E)^q$ est nul sur $\operatorname{Im} v^p$, d'où :
$$\operatorname{Im} v^p \subset \operatorname{Ker}(f - \mu I_E)^q \subset E_\mu(f)$$
Avec Q13 : $E = E_\lambda(f) \oplus \operatorname{Im} v^p \subset E_\lambda(f) \oplus E_\mu(f)$, donc :
$$\boxed{E = E_\lambda(f) \oplus E_\mu(f)}$$

## Partie E — La condition (C2) implique la condition (C1) : cas non bijectif

On admet dans cette partie le théorème suivant : tout endomorphisme nilpotent d'un espace vectoriel de dimension finie est échangeur.

### Q16
#### Solution
$u^2 = (a+b)^2 = a^2 + ab + ba + b^2 = ab + ba$. Alors :
$$a u^2 = a(ab + ba) = a^2 b + aba = aba$$
$$u^2 a = (ab + ba)a = aba + ba^2 = aba$$
Donc $a u^2 = u^2 a$ ; le même calcul avec $b$ donne :
$$b u^2 = u^2 b$$
**$a$ et $b$ commutent avec $u^2$.**

### Q17
#### Solution
$p$ étant pair, $u^p = (u^2)^{p/2}$ commute avec $a$ et $b$ (Q16). Soit $x \in G = \operatorname{Im} u^p$, c'est-à-dire $x = u^p(y)$ :
$$a(x) = a u^p(y) = u^p(a(y)) \in G$$
Donc $G$ est stable par $a$, et de même par $b$. Les endomorphismes induits vérifient :
$$a_G^2 = (a^2)_G = 0$$
$$b_G^2 = (b^2)_G = 0$$
**$G$ est stable par $a$ et $b$, et les endomorphismes induits $a_G$, $b_G$ sont de carré nul.**

### Q18
#### Solution
D'après Q13 appliquée à $f = u$ et $\lambda = 0$ : $E = E_0(u) \oplus G$ et $u^p$ est bijectif sur $G$ ; donc $u|_G$ est surjectif, puis bijectif (dimension finie). Sur $G$ : $u_G = a_G + b_G$ avec $a_G^2 = b_G^2 = 0$ et $u_G$ inversible, donc d'après le résultat de la partie C (Q10), $u_G$ est échangeur : il existe $G_1, G_2 \subset G$ tels que $G = G_1 \oplus G_2$, $u(G_1) \subset G_2$, $u(G_2) \subset G_1$.

Sur $E_0(u) = \operatorname{Ker} u^p$, $u$ est nilpotent ($u^p = 0$), donc échangeur d'après le théorème admis : $E_0(u) = F_1 \oplus F_2$ avec $u(F_1) \subset F_2$ et $u(F_2) \subset F_1$.

Posons $F := F_1 \oplus G_1$ et $H := F_2 \oplus G_2$. Alors :
$$E = E_0(u) \oplus G = F \oplus H$$
$$u(F) \subset F_2 + G_2 = H$$
$$u(H) \subset F_1 + G_1 = F$$
**$u$ est échangeur.**

## Partie F — La condition (C3) implique la condition (C1)

### Q19
#### Solution
De $-u = \varphi \circ u \circ \varphi^{-1}$ vient $\varphi \circ u = -u \circ \varphi$. Alors :
$$\varphi^2 \circ u = \varphi \circ (\varphi \circ u) = -\varphi \circ u \circ \varphi = u \circ \varphi^2$$
**$\varphi^2$ commute avec $u$.**

### Q20
#### Solution
Soit $\lambda$ une valeur propre de $\varphi^2$ (elle existe car $E \neq \{0\}$ et $\mathbb{C}$ est algébriquement clos). Pour chaque valeur propre $\lambda$ de $\varphi^2$, le sous-espace $E_\lambda(\varphi^2) = \bigcup_k \operatorname{Ker}(\varphi^2 - \lambda I_E)^k$ est stable par $u$, car $u$ commute avec $\varphi^2$ donc avec $(\varphi^2 - \lambda I_E)^k$. En itérant la décomposition de Q13 sur les valeurs propres de $\varphi^2$ :
$$E = \bigoplus_{\lambda \in \operatorname{Sp}(\varphi^2)} E_\lambda(\varphi^2)$$
Chaque sommemand est stable par $u$ et par $\varphi$ (qui commute avec $\varphi^2$) ; la relation $-u = \varphi \circ u \circ \varphi^{-1}$ s'y restreint en $-u_\lambda = \varphi_\lambda \circ u_\lambda \circ \varphi_\lambda^{-1}$, donc chaque $u_\lambda$ vérifie (C3). Par indécomposabilité de $u$, un seul sommemand est non nul :
$$\operatorname{Sp}(\varphi^2) = \{\lambda\}$$
$$E = E_\lambda(\varphi^2)$$
$\varphi$ inversible implique $\varphi^2$ inversible, donc $\lambda \neq 0$. Si $\mu$ est valeur propre de $\varphi$, alors $\mu^2$ est valeur propre de $\varphi^2$, donc $\mu^2 = \lambda$ : il existe $\nu \in \mathbb{C}^*$ tel que $\nu^2 = \lambda$ et :
$$\operatorname{Sp}(\varphi) \subset \{\nu, -\nu\}$$

### Q21
#### Solution
Appliquons Q15 à $f = \varphi$, avec $\lambda = \nu$ et $\mu = -\nu$ : toute valeur propre de $\varphi$ différente de $\nu$ vaut $-\nu$, donc :
$$E = E_\nu(\varphi) \oplus E_{-\nu}(\varphi)$$
De $\varphi \circ u = -u \circ \varphi$ vient $(\varphi + \nu I_E) \circ u = -u \circ (\varphi - \nu I_E)$ et $(\varphi - \nu I_E) \circ u = -u \circ (\varphi + \nu I_E)$. Soit $p$ pair donné par Q12 pour $\varphi - \nu I_E$ ; pour $x \in E_\nu(\varphi) = \operatorname{Ker}(\varphi - \nu I_E)^{2p}$ :
$$(\varphi + \nu I_E)^{2p}(u(x)) = (-1)^{2p}\, u\bigl((\varphi - \nu I_E)^{2p}(x)\bigr) = 0$$
donc $u(x) \in \operatorname{Ker}(\varphi + \nu I_E)^{2p} = E_{-\nu}(\varphi)$. Ainsi $u(E_\nu(\varphi)) \subset E_{-\nu}(\varphi)$, et symétriquement $u(E_{-\nu}(\varphi)) \subset E_\nu(\varphi)$. Avec $F := E_\nu(\varphi)$ et $G := E_{-\nu}(\varphi)$ :
$$E = F \oplus G$$
$$u(F) \subset G$$
$$u(G) \subset F$$
**$u$ est échangeur.** (Si $G = \{0\}$, alors $u = 0$, échangeur trivial.)

### Q22
#### Solution
Montrons par récurrence sur $n = \dim E$ que (C3) implique (C1). Pour $n = 0$, il n'y a rien à démontrer. Soit $n \geq 1$ et $u$ vérifiant (C3). Si $u$ est indécomposable, Q21 conclut. Sinon, par définition de l'indécomposabilité, il existe $E = F \oplus G$ avec $F, G$ non nuls, stables par $u$, et $u_F$, $u_G$ vérifiant tous deux (C3) ; comme $\dim F, \dim G < n$, l'hypothèse de récurrence rend $u_F$ et $u_G$ échangeurs : $F = F_1 \oplus F_2$ avec $u(F_1) \subset F_2$, $u(F_2) \subset F_1$, et $G = G_1 \oplus G_2$ avec $u(G_1) \subset G_2$, $u(G_2) \subset G_1$. Alors :
$$E = (F_1 \oplus G_1) \oplus (F_2 \oplus G_2)$$
avec $u(F_1 \oplus G_1) \subset F_2 \oplus G_2$ et $u(F_2 \oplus G_2) \subset F_1 \oplus G_1$. **$u$ est échangeur**, ce qui achève la récurrence : (C1), (C2) et (C3) sont équivalentes.

## Bilan

- **Résultat central** : pour $u \in L(E)$, $E$ de dimension finie sur $\mathbb{C}$, les conditions (C1) $u$ échangeur, (C2) $u = a + b$ avec $a^2 = b^2 = 0$, et (C3) $u \sim -u$ sont **équivalentes**.
- **Partie A** : en dimension 2, (C3) force $\operatorname{tr} u = 0$ (invariance de la trace par similitude) ; avec $\det u \neq 0$, Cayley–Hamilton donne $u^2 = \lambda^2 I_E$, spectre $\{\lambda, -\lambda\}$, et la droite $D = \operatorname{Vect}(e_1 + e_2)$ n'est pas stable, ce qui fournit la décomposition échangeuse $F = D$, $G = u(D)$.
- **Partie B** : une matrice par blocs $\begin{pmatrix} 0 & A \\ B & 0 \end{pmatrix}$ est somme de deux matrices de carré nul et est semblable à son opposée via $\operatorname{diag}(I_n, -I_p)$ ; on transporte à un échangeur quelconque par sa matrice dans une base adaptée, sans oublier le cas où l'un des deux sous-espaces est nul ($u = 0$).
- **Partie C** : pour $f^2 = 0$, on a $\operatorname{Im} f \subset \operatorname{Ker} f$ et $\dim \operatorname{Ker} f \geq \frac{\dim E}{2}$ ; si $u = a + b$ est inversible avec $a^2 = b^2 = 0$, l'écriture $x = a(u^{-1}x) + b(u^{-1}x)$ donne $E = \operatorname{Ker} a \oplus \operatorname{Ker} b = \operatorname{Im} a \oplus \operatorname{Im} b$, et $u$ échange les deux facteurs.
- **Partie D** : chaîne croissante des $\operatorname{Ker} v^k$ ($v = f - \lambda I_E$), stabilisée en un rang $p$ que l'on peut choisir pair ; décomposition $E = E_\lambda(f) \oplus \operatorname{Im} v^p$ avec $v^p$ bijectif sur $\operatorname{Im} v^p$ ; $\lambda$ est l'unique valeur propre de $f$ sur $E_\lambda(f)$ et n'en est pas une sur $\operatorname{Im} v^p$ ; si toutes les autres valeurs propres valent $\mu$, alors $E = E_\lambda(f) \oplus E_\mu(f)$ (Cayley–Hamilton sur $\operatorname{Im} v^p$).
- **Partie E** : $a$ et $b$ commutent avec $u^2$ ; sur $G = \operatorname{Im} u^p$ ($p$ pair), $u$ reste inversible et somme de deux carrés nuls induits (résultat de la partie C) ; sur $E_0(u)$, $u$ est nilpotent donc échangeur (théorème admis) ; on recolle les deux décompositions grâce à $E = E_0(u) \oplus G$.
- **Partie F** : de $u \sim -u$ via $\varphi$, on tire $\varphi^2 u = u \varphi^2$ ; l'indécomposabilité force $\varphi^2$ à n'avoir qu'une valeur propre $\lambda \neq 0$, donc $\operatorname{Sp}(\varphi) \subset \{\nu, -\nu\}$ avec $\nu^2 = \lambda$ ; Q15 appliqué à $\varphi$ donne $E = E_\nu(\varphi) \oplus E_{-\nu}(\varphi)$, et la relation $\varphi u = -u \varphi$ montre que $u$ échange ces deux sous-espaces ; le cas général suit par récurrence sur la dimension.
- **Méthodes à retenir** : trace invariante par similitude ; Cayley–Hamilton en dimension 2 ; matrices par blocs et conjugaison par $\operatorname{diag}(I, -I)$ ; rang et inclusion $\operatorname{Im} f \subset \operatorname{Ker} f$ pour $f^2 = 0$ ; chaîne stabilisée des noyaux itérés et décomposition $E_\lambda(f) \oplus \operatorname{Im} v^p$ ; décomposition primaire et récurrence sur la dimension.
