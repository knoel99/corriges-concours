# Mines-Ponts PSI — Maths 2 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PSI, session 2017 (durée 3 h, calculatrice et tout dispositif électronique interdits). Le problème, intitulé « Endomorphismes échangeurs », comporte **six parties A à F et 22 questions**. Tous les espaces vectoriels sont des $\mathbb{C}$-espaces vectoriels.

**Définitions** (les symboles de l'extraction étant partiellement illisibles, on adopte la lecture standard) : un endomorphisme $u$ de $E$ est un **échangeur** s'il existe des sous-espaces vectoriels $F$ et $G$ de $E$ tels que $E = F \oplus G$, $u(F) \subset G$ et $u(G) \subset F$. Deux endomorphismes $u$ et $v$ sont **semblables** s'il existe $\varphi \in \mathrm{GL}(E)$ tel que $v = \varphi \circ u \circ \varphi^{-1}$. $u$ est de **carré nul** si $u^2 = 0$, **nilpotent** s'il existe $n \geq 1$ avec $u^n = 0$.

**Enjeu** : montrer, pour $u \in L(E)$ avec $E$ de dimension finie, l'équivalence entre (C1) $u$ échangeur, (C2) $u = a + b$ avec $a^2 = b^2 = 0$, et (C3) $u$ semblable à $-u$.

**Découpage et notions mobilisées** :

- **Partie A — dimension 2 (Q1–Q3)** : trace et similitude, Cayley–Hamilton en dimension 2, spectre, droites stables — une mise en bouche concrète des trois conditions ;
- **Partie B — (C1) ⇒ (C2), (C3) (Q4–Q7)** : calcul par blocs, matrices de carré nul, similitude par conjugaison diagonale $\operatorname{diag}(I_n, -I_p)$, changement de base ;
- **Partie C — (C2) ⇒ (C1), $u$ bijectif (Q8–Q10)** : $\operatorname{Im} f \subset \operatorname{Ker} f$ pour $f^2 = 0$, théorème du rang, sommes directes ;
- **Partie D — principe de décomposition (Q11–Q15)** : chaîne des noyaux itérés $\operatorname{Ker} v^k$, stabilisation en rang pair, sous-espaces caractéristiques $E_\lambda(f)$, décomposition $E = E_\lambda(f) \oplus \operatorname{Im} v^p$, polynômes caractéristiques et Cayley–Hamilton ;
- **Partie E — (C2) ⇒ (C1), cas non bijectif (Q16–Q18)** : commutation avec $u^2$, restriction à $\operatorname{Im} u^p$, théorème admis « nilpotent ⇒ échangeur » ;
- **Partie F — (C3) ⇒ (C1) (Q19–Q22)** : commutation de $\varphi^2$ avec $u$, décomposition primaire, endomorphisme indécomposable, récurrence sur la dimension.

**Difficulté et gestion du temps** : 3 h pour 22 questions, soit environ 8 minutes par question en moyenne. Les parties A, B, C sont abordables et chaînent vite ; D est le pivot technique (bien maîtriser la stabilisation des noyaux itérés) ; E et F réutilisent D. **Questions à ne pas manquer** : Q1–Q2 (trace, Cayley–Hamilton), Q4–Q5 (blocs), Q8–Q10 (carré nul), Q12–Q13 (stabilisation et décomposition), Q19 (commutation), Q22 (récurrence). Ne pas oublier les cas limites : sous-espace nul en Q7, $E_\lambda = \{0\}$ en Q14, facteur nul en Q21.

**Limite de la source** : extraction de texte avec symboles OCR dégradés (⊕, ⊂, ∈, φ, ∘, −, λ, ≥, ∪ restitués) ; le sujet ne contient aucune figure, donc aucune donnée chiffrée ou graphique n'a été inventée.

## Partie A — Quelques considérations en dimension 2

Cette partie est une mise en bouche en dimension 2 : on y voit (C3) forcer la trace nulle (Q1), Cayley–Hamilton donner $u^2 = \lambda^2 I_E$ (Q2), et une droite non stable fournir la décomposition échangeuse (Q3). **Rappel de cours** : la trace et le déterminant sont invariants par similitude ; en dimension 2, $\chi_u(X) = X^2 - \operatorname{tr}(u)X + \det(u)$ et Cayley–Hamilton s'écrit $u^2 - \operatorname{tr}(u)u + \det(u)I_E = 0$.

### Q1
> [!INDICATION]
> Quelle quantité est invariante par similitude, et que devient-elle quand on remplace $u$ par $-u$ ?

> [!INDICATION]
> Écrire $\operatorname{tr}(-u) = \operatorname{tr}(\varphi \circ u \circ \varphi^{-1})$ et conclure sur $\operatorname{tr}(u)$.

#### Solution
Si (C3) est vérifiée, il existe $\varphi \in \mathrm{GL}(E)$ tel que $-u = \varphi \circ u \circ \varphi^{-1}$. La trace étant invariante par similitude :
$$\operatorname{tr}(-u) = \operatorname{tr}(\varphi \circ u \circ \varphi^{-1}) = \operatorname{tr}(u)$$
donc $-\operatorname{tr}(u) = \operatorname{tr}(u)$, d'où :
$$\boxed{\operatorname{tr}(u) = 0}$$

> [!METHODE]
> Dès qu'une relation de similitude $v = \varphi u \varphi^{-1}$ intervient, penser aux invariants de similitude (trace, déterminant, spectre, polynôme caractéristique) : ici la trace, qui change de signe entre $u$ et $-u$.

### Q2
> [!INDICATION]
> En dimension 2, quel théorème relie $u^2$, $u$ et $I_E$ à la trace et au déterminant ?

> [!INDICATION]
> Avec $\operatorname{tr}(u) = 0$ et $\lambda^2 = -\det(u)$, quelle équation obtient-on pour $u^2$ ? Pour le spectre : si $u(x) = \mu x$, que vaut $\mu^2$ ?

> [!INDICATION]
> Écrire le polynôme caractéristique sous la forme $(X-\lambda)(X+\lambda)$ et conclure sur les multiplicités, donc les dimensions des sous-espaces propres (utiliser $\det(u) \neq 0$ pour écarter $\lambda = 0$).

#### Solution
En dimension 2, $\chi_u(X) = X^2 - \operatorname{tr}(u)X + \det(u)$. Par Cayley–Hamilton :
$$u^2 - \operatorname{tr}(u)\,u + \det(u)\,I_E = 0$$
Comme $\operatorname{tr}(u) = 0$ et $\lambda^2 = -\det(u)$ :
$$\boxed{u^2 = -\det(u)\,I_E = \lambda^2 I_E}$$

Si $u(x) = \mu x$ avec $x \neq 0$, alors $u^2(x) = \mu^2 x = \lambda^2 x$, donc $\mu^2 = \lambda^2$, soit $\mu = \pm\lambda$. De plus $\det(u) \neq 0$ donne $\lambda \neq 0$, donc $\lambda \neq -\lambda$. Le polynôme caractéristique s'écrit :
$$\chi_u(X) = X^2 + \det(u) = X^2 - \lambda^2 = (X - \lambda)(X + \lambda)$$
Les deux valeurs propres $\lambda$ et $-\lambda$ sont chacune de multiplicité algébrique 1, donc chaque sous-espace propre est de dimension exactement 1 :
$$\boxed{\operatorname{Sp}(u) = \{\lambda, -\lambda\}}$$
$$\boxed{\dim E_\lambda(u) = 1}$$
$$\boxed{\dim E_{-\lambda}(u) = 1}$$

> [!PIEGE]
> Ne pas oublier que $\det(u) \neq 0$ implique $\lambda \neq 0$ : c'est ce qui garantit que $\lambda$ et $-\lambda$ sont distincts et que deux vecteurs propres associés forment une base.

### Q3
> [!INDICATION]
> Prendre un vecteur propre $e_1$ pour $\lambda$ et un vecteur propre $e_2$ pour $-\lambda$ ; considérer la droite $D = \operatorname{Vect}(e_1 + e_2)$.

> [!INDICATION]
> Montrer que $u(e_1+e_2) = \lambda e_1 - \lambda e_2$ n'est pas colinéaire à $e_1 + e_2$, donc que $u(D) \not\subset D$. Poser $G := u(D)$ : que vaut $u(G)$ grâce à $u^2 = \lambda^2 I_E$ ?

#### Solution
Soient $e_1 \in E_\lambda(u)$ et $e_2 \in E_{-\lambda}(u)$ non nuls. Comme $\lambda \neq -\lambda$, $(e_1, e_2)$ est une base de $E$. Posons :
$$D := \operatorname{Vect}(e_1 + e_2)$$
Alors $u(e_1 + e_2) = \lambda e_1 - \lambda e_2$, non colinéaire à $e_1 + e_2$ (sinon $\lambda = -\lambda$), donc :
$$u(D) \not\subset D$$
Posons $F := D$ et $G := u(D) = \operatorname{Vect}(e_1 - e_2)$. La famille $(e_1+e_2, e_1-e_2)$ est libre (déterminant $-2$), donc $E = F \oplus G$. Enfin :
$$u(F) = G \subset G$$
$$u(G) = u^2(F) = \lambda^2 F \subset F$$
**$u$ est échangeur.**

> [!METHODE]
> En dimension 2 avec $u^2 = \lambda^2 I_E$ ($\lambda \neq 0$) : toute droite $D$ non stable convient, car $u$ échange alors $D$ et $u(D)$ (puisque $u^2(D) \subset D$). C'est le prototype de la définition d'échangeur.

#### Compléments de cours — Partie A (trace, similitude, dimension 2)

**Invariants de similitude.** Si $v = \varphi u \varphi^{-1}$, alors $\operatorname{tr} v = \operatorname{tr} u$, $\det v = \det u$, $\chi_v = \chi_u$ et les multiplicités (algébriques et géométriques) coincident. En particulier, $u$ et $-u$ semblables imposent $\operatorname{tr} u = 0$ (Q1) — et même $\chi_u(X) = \chi_{-u}(X)$.

**Cayley–Hamilton en dimension 2.** Pour $\dim E = 2$ : $u^2 - \operatorname{tr}(u)\,u + \det(u)\,I_E = 0$, avec $\chi_u(X) = X^2 - \operatorname{tr}(u)X + \det(u)$. Si $\operatorname{tr} u = 0$ et $\lambda^2 = -\det u$ (possible sur $\mathbb{C}$), alors $u^2 = \lambda^2 I_E$ : $u$ est une « racine carrée » de $\lambda^2 I_E$, de spectre inclus dans $\{\pm\lambda\}$ (Q2).

**Diagonalisabilité d'un tel $u$.** Si de plus $\det u \neq 0$, alors $\lambda \neq 0$, $\chi_u$ est scindé à racines simples $\pm\lambda$, donc $u$ est diagonalisable et chaque sous-espace propre est une droite (Q2). Toute combinaison $e_1 + e_2$ de vecteurs propres associés à des valeurs propres distinctes engendre une droite non stable (Q3).

## Partie B — La condition (C1) implique (C2) et (C3)

Cette partie traduit la définition d'échangeur en algèbre linéaire matricielle : dans une base adaptée, la matrice de $u$ est antidiagonale par blocs (Q6), et une telle matrice est somme de deux matrices de carré nul (Q4) et semblable à son opposée (Q5). **Rappel de cours** : produit et similitude de matrices par blocs ; changement de base $\operatorname{Mat}_{\mathcal{B}}(u) = P^{-1} \operatorname{Mat}_{\mathcal{B}'}(u) P$.

### Q4
> [!INDICATION]
> Calculer $M^2$ bloc par bloc : quels blocs diagonaux obtient-on, quels blocs non diagonaux ?

> [!INDICATION]
> Découper $M$ comme somme de deux matrices ne contenant respectivement que le bloc $A$ et que le bloc $B$ ; calculer leurs carrés.

#### Solution
Pour $M = \begin{pmatrix} 0_n & A \\ B & 0_p \end{pmatrix}$ avec $A \in M_{n,p}(\mathbb{C})$, $B \in M_{p,n}(\mathbb{C})$ :
$$M^2 = \begin{pmatrix} AB & 0_n \\ 0_p & BA \end{pmatrix}$$
Posons :
$$M_1 := \begin{pmatrix} 0_n & A \\ 0_{p,n} & 0_p \end{pmatrix}$$
$$M_2 := \begin{pmatrix} 0_n & 0_{n,p} \\ B & 0_p \end{pmatrix}$$
Alors $M = M_1 + M_2$ et, par blocs :
$$M_1^2 = 0_{n+p}$$
$$M_2^2 = 0_{n+p}$$
**$M$ est somme de deux matrices de carré nul.**

> [!METHODE]
> Une matrice antidiagonale par blocs $\begin{pmatrix} 0 & A \\ B & 0 \end{pmatrix}$ est toujours somme des deux matrices « triangulaires » strictement par blocs, de carré nul : c'est le modèle de (C2) au niveau matriciel.

### Q5
> [!INDICATION]
> Vérifier que $D^2 = I_{n+p}$ : que vaut alors $D^{-1}$ ?

> [!INDICATION]
> Calculer $DMD^{-1}$ bloc par bloc et reconnaître $-M$. Conclure que $M$ et $-M$ sont semblables.

#### Solution
$D = \begin{pmatrix} I_n & 0_{n,p} \\ 0_{p,n} & -I_p \end{pmatrix}$ vérifie $D^2 = I_{n+p}$, donc $D$ est inversible et :
$$D^{-1} = D$$
Par blocs :
$$DMD^{-1} = \begin{pmatrix} 0_n & -A \\ -B & 0_p \end{pmatrix} = -M$$
**$M$ est semblable à $-M$.**

> [!METHODE]
> Conjuguuer par $\operatorname{diag}(I_n, -I_p)$ change le signe des blocs hors diagonale et laisse les blocs diagonaux : c'est l'astuce qui traduit « $M \sim -M$ » pour les matrices antidiagonales par blocs.

### Q6
> [!INDICATION]
> Exprimer $u(f_i)$ et $u(g_j)$ dans la base $\mathcal{B} = (f_1,\dots,f_n,g_1,\dots,g_p)$ : quelles composantes de leurs colonnes de coordonnées sont nulles ?

#### Solution
Pour $i \in [\![1,n]\!]$, $u(f_i) \in G$ a ses $n$ premières composantes nulles dans $\mathcal{B}$ ; pour $j \in [\![1,p]\!]$, $u(g_j) \in F$ a ses $p$ dernières composantes nulles. Donc :
$$\operatorname{Mat}_{\mathcal{B}}(u) = \begin{pmatrix} 0_n & C \\ D & 0_p \end{pmatrix}$$
avec $C \in M_{n,p}(\mathbb{C})$ (coordonnées des $u(g_j)$ dans $(f_i)$) et $D \in M_{p,n}(\mathbb{C})$ (coordonnées des $u(f_i)$ dans $(g_j)$) : matrice **antidiagonale par blocs**.

### Q7
> [!INDICATION]
> Si $F$ et $G$ sont non nuls, appliquer Q4 et Q5 à la matrice de Q6, puis transporter les résultats à $E$ par l'isomorphisme de coordonnées associé à $\mathcal{B}$.

> [!INDICATION]
> Ne pas oublier le cas où l'un des deux sous-espaces est nul : que vaut alors $u$, et pourquoi (C2) et (C3) sont-elles triviales ?

#### Solution
Si $F \neq \{0\}$ et $G \neq \{0\}$ : d'après Q4, $\operatorname{Mat}_{\mathcal{B}}(u) = P + Q$ avec $P^2 = Q^2 = 0$ ; soient $a, b \in L(E)$ de matrices $P, Q$ dans $\mathcal{B}$ ; alors $a^2 = b^2 = 0$ et $u = a + b$ : **(C2)**. D'après Q5, $D\operatorname{Mat}_{\mathcal{B}}(u)D^{-1} = -\operatorname{Mat}_{\mathcal{B}}(u)$ ; l'automorphisme $\varphi$ de matrice $D$ dans $\mathcal{B}$ vérifie $-u = \varphi \circ u \circ \varphi^{-1}$ : **(C3)**.

Si $F = \{0\}$ (ou $G = \{0\}$), alors $E = G$ et $u(G) \subset F = \{0\}$, donc $u = 0$ ; on a $u = 0 + 0$ avec $0$ de carré nul, et $-u = u$ : (C2) et (C3) sont triviales.

> [!JURY]
> La rédaction attend le cas dégénéré : un échangeur avec $F$ ou $G$ nul est l'endomorphisme nul, et il vérifie (C2) et (C3) trivialement — le signaler explicitement évite de perdre des points.

#### Compléments de cours — Partie B (matrices par blocs, similitude)

**Produit par blocs.** Pour $M = \begin{pmatrix} 0 & A \\ B & 0 \end{pmatrix}$ : $M^2 = \begin{pmatrix} AB & 0 \\ 0 & BA \end{pmatrix}$ (Q4). Plus généralement, deux matrices diagonales par blocs se multiplient bloc à bloc.

**Matrices de carré nul « triangulaires ».** $\begin{pmatrix} 0 & A \\ 0 & 0 \end{pmatrix}^2 = 0$ et $\begin{pmatrix} 0 & 0 \\ B & 0 \end{pmatrix}^2 = 0$ : toute matrice antidiagonale par blocs est somme de deux matrices de carré nul (Q4).

**Similitude et changement de base.** $A$ et $B$ sont semblables s'il existe $P$ inversible avec $B = P^{-1}AP$ ; si $\mathcal{B}$, $\mathcal{B}'$ sont deux bases, $\operatorname{Mat}_{\mathcal{B}'}(u) = P^{-1}\operatorname{Mat}_{\mathcal{B}}(u)P$ avec $P$ matrice de passage. Ici, $\operatorname{diag}(I_n,-I_p)\,M\,\operatorname{diag}(I_n,-I_p)^{-1} = -M$ (Q5), et l'on transporte par l'isomorphisme $x \mapsto \operatorname{Mat}_{\mathcal{B}}(x)$ (Q7).

## Partie C — La condition (C2) implique la condition (C1) : cas d'un automorphisme

Cette partie est le cœur de (C2) ⇒ (C1) quand $u$ est bijectif : un endomorphisme de carré nul a son image dans son noyau (Q8), ce qui borne la dimension du noyau par le rang (Q8) et permet de montrer $E = \operatorname{Ker} a \oplus \operatorname{Ker} b$ (Q9) ; $u$ échange alors ces deux noyaux (Q10). **Rappel de cours** : théorème du rang $\dim E = \dim \operatorname{Ker} f + \dim \operatorname{Im} f$ ; somme directe $E = F \oplus G$ si $F \cap G = \{0\}$ et $F + G = E$.

### Q8
> [!INDICATION]
> $f^2 = 0$ : que vaut $f(f(x))$ ? Comparer alors $\operatorname{Im} f$ et $\operatorname{Ker} f$.

> [!INDICATION]
> Appliquer le théorème du rang et conclure sur $\dim \operatorname{Ker} f$.

#### Solution
Si $f^2 = 0$, alors pour tout $x \in E$, $f(f(x)) = 0$, donc :
$$\operatorname{Im} f \subset \operatorname{Ker} f$$
Le théorème du rang donne $\dim E = \dim \operatorname{Ker} f + \dim \operatorname{Im} f \leq 2\dim \operatorname{Ker} f$, d'où :
$$\boxed{\dim \operatorname{Ker} f \geq \frac{\dim E}{2}}$$

> [!METHODE]
> Pour tout endomorphisme de carré nul : $\operatorname{Im} f \subset \operatorname{Ker} f$ et $\dim \operatorname{Ker} f \geq \frac{\dim E}{2}$. C'est le lemme de base de toute la partie C.

### Q9
> [!INDICATION]
> Pour $x \in E$, écrire $x = u(u^{-1}(x)) = a(u^{-1}(x)) + b(u^{-1}(x))$ (on utilise que $u$ est inversible) : dans quels sous-espaces vivent les deux termes ?

> [!INDICATION]
> Montrer que $\operatorname{Ker} a \cap \operatorname{Ker} b = \{0\}$ grâce à l'injectivité de $u$. Conclure $E = \operatorname{Ker} a \oplus \operatorname{Ker} b$, puis utiliser Q8 sur les dimensions pour obtenir $\operatorname{Ker} a = \operatorname{Im} a$ et $\operatorname{Ker} b = \operatorname{Im} b$.

#### Solution
Soit $x \in E$ :
$$x = u(u^{-1}(x)) = a(u^{-1}(x)) + b(u^{-1}(x)) \in \operatorname{Im} a + \operatorname{Im} b \subset \operatorname{Ker} a + \operatorname{Ker} b$$
Donc $E = \operatorname{Ker} a + \operatorname{Ker} b$. Si $x \in \operatorname{Ker} a \cap \operatorname{Ker} b$, alors $u(x) = (a+b)(x) = 0$ et $u$ injectif donne $x = 0$ : la somme est directe.
$$E = \operatorname{Ker} a \oplus \operatorname{Ker} b$$
Par Q8, $\dim \operatorname{Ker} a \geq \frac{\dim E}{2}$ et $\dim \operatorname{Ker} b \geq \frac{\dim E}{2}$ ; la somme directe donne $\dim \operatorname{Ker} a + \dim \operatorname{Ker} b = \dim E$, donc chacune vaut exactement $\frac{\dim E}{2}$. Comme $\operatorname{Im} a \subset \operatorname{Ker} a$ et $\dim \operatorname{Im} a = \dim E - \dim \operatorname{Ker} a = \frac{\dim E}{2}$ :
$$\operatorname{Ker} a = \operatorname{Im} a$$
$$\operatorname{Ker} b = \operatorname{Im} b$$

> [!PIEGE]
> C'est bien l'inversibilité de $u$ qui permet d'écrire $x = u(u^{-1}(x))$ et d'atteindre tout $E$ par $\operatorname{Ker} a + \operatorname{Ker} b$ ; sans elle, la somme pourrait être propre (c'est le rôle de la partie E).

### Q10
> [!INDICATION]
> Poser $F := \operatorname{Ker} a$ et $G := \operatorname{Ker} b$, puis calculer $u(F) = (a+b)(F)$ et $u(G) = (a+b)(G)$ en utilisant Q9.

#### Solution
Avec $F := \operatorname{Ker} a$ et $G := \operatorname{Ker} b$, Q9 donne $E = F \oplus G$. De plus :
$$u(F) = (a+b)(F) = b(F) \subset \operatorname{Im} b = G$$
$$u(G) = (a+b)(G) = a(G) \subset \operatorname{Im} a = F$$
**$u$ est échangeur.**

> [!METHODE]
> Si $u = a + b$ avec $a^2 = b^2 = 0$ et $u$ inversible, la décomposition échangeuse est toujours $F = \operatorname{Ker} a$, $G = \operatorname{Ker} b$ : c'est le résultat final de la partie C, réutilisé en Q18.

#### Compléments de cours — Partie C (carré nul, rang, somme directe)

**Endomorphismes de carré nul.** $f^2 = 0$ équivaut à $\operatorname{Im} f \subset \operatorname{Ker} f$ ; alors $\dim \operatorname{Ker} f \geq \frac{\dim E}{2}$ et $\dim \operatorname{Im} f \leq \frac{\dim E}{2}$ (Q8). Exemples : dérivation sur les polynômes de degré borné, matrices triangulaires strictes.

**Somme directe.** $E = F \oplus G$ si et seulement si $F \cap G = \{0\}$ et $F + G = E$, ce qui équivaut à $\dim F + \dim G = \dim E$ dès que $F \cap G = \{0\}$ (ou dès que $F + G = E$). En Q9, l'injectivité de $u$ fournit l'intersection nulle, et l'écriture $x = a(u^{-1}x) + b(u^{-1}x)$ fournit la somme égale à $E$.

**Le cas automorphe.** Si $u = a+b$ est inversible avec $a^2 = b^2 = 0$, alors $E = \operatorname{Ker} a \oplus \operatorname{Ker} b = \operatorname{Im} a \oplus \operatorname{Im} b$ et $u$ échange les deux facteurs (Q9–Q10) : les dimensions égales $\frac{\dim E}{2}$ viennent du rang appliqué à $a$ et $b$.

## Partie D — Intermède : un principe de décomposition

Cette partie est le pivot technique du problème, réutilisé en E et F. On y fixe $f \in L(E)$ ($E$ de dimension finie), $\lambda \in \mathbb{C}$, et l'on pose $v := f - \lambda I_E$. **Rappel de cours** : les $\operatorname{Ker} v^k$ forment une chaîne croissante (Q11) qui se stabilise en dimension finie (Q12) ; on note $E_\lambda(f) = \bigcup_k \operatorname{Ker} v^k = \operatorname{Ker} v^p$ le **sous-espace caractéristique** de $f$ pour $\lambda$, et l'on obtient la décomposition $E = E_\lambda(f) \oplus \operatorname{Im} v^p$ (Q13), avec $v^p$ bijectif sur $\operatorname{Im} v^p$.

### Q11
> [!INDICATION]
> Si $v^k(x) = 0$, que vaut $v^{k+1}(x)$ ?

#### Solution
Si $x \in \operatorname{Ker} v^k$, alors $v^{k+1}(x) = v(v^k(x)) = 0$, donc $x \in \operatorname{Ker} v^{k+1}$ :
$$\operatorname{Ker} v^k \subset \operatorname{Ker} v^{k+1}$$
La suite $(\operatorname{Ker} v^k)_{k \in \mathbb{N}}$ est **croissante** pour l'inclusion.

### Q12
> [!INDICATION]
> Les dimensions $\dim \operatorname{Ker} v^k$ forment une suite croissante majorée par $\dim E$ : pourquoi existe-t-il un rang $p$ de stabilisation ?

> [!INDICATION]
> Montrer que si $\operatorname{Ker} v^k = \operatorname{Ker} v^{k+1}$ alors $\operatorname{Ker} v^{k+1} = \operatorname{Ker} v^{k+2}$ (regarder où tombe $v(x)$ pour $x \in \operatorname{Ker} v^{k+2}$). En déduire la valeur de $\bigcup_k \operatorname{Ker} v^k$, et un $p$ pair (penser à $p+1$).

#### Solution
La suite $\dim \operatorname{Ker} v^k$ est croissante (Q11) et majorée par $\dim E$ : il existe $p$ tel que $\dim \operatorname{Ker} v^p = \dim \operatorname{Ker} v^{p+1}$, d'où $\operatorname{Ker} v^p = \operatorname{Ker} v^{p+1}$. Par récurrence, si $\operatorname{Ker} v^k = \operatorname{Ker} v^{k+1}$ et $x \in \operatorname{Ker} v^{k+2}$, alors $v(x) \in \operatorname{Ker} v^{k+1} = \operatorname{Ker} v^k$, donc $x \in \operatorname{Ker} v^{k+1}$ : la chaîne est stable à partir de $p$. D'où :
$$\forall k \geq p,\quad \operatorname{Ker} v^k = \operatorname{Ker} v^p$$
$$\bigcup_{k \in \mathbb{N}} \operatorname{Ker} v^k = \operatorname{Ker} v^p$$
Si $p$ est impair, on prend $p+1$ : **$p$ peut être choisi pair**.

> [!METHODE]
> Chaîne croissante de sous-espaces en dimension finie = stabilisation (regarder les dimensions, puis propager l'égalité des noyaux successifs). Le rang $p$ pair sera crucial en Q17, où il faudra faire commuter $a$ avec $u^p = (u^2)^{p/2}$.

### Q13
> [!INDICATION]
> Comme $2p \geq p$ et la chaîne est stable, que vaut $\operatorname{Ker} v^{2p}$ ? En déduire $E_\lambda(f) = \operatorname{Ker} v^{2p}$.

> [!INDICATION]
> Appliquer le théorème du rang à $v^p$ et $v^{2p}$ : que dire de $\operatorname{Im} v^{2p}$ et $\operatorname{Im} v^p$ ? Pourquoi $v^p$ est-il bijectif sur $\operatorname{Im} v^p$ ?

> [!INDICATION]
> Pour $x \in E$, écrire $x = (x - y) + y$ avec $y \in \operatorname{Im} v^p$ tel que $v^p(y) = v^p(x)$ ; vérifier que l'intersection $E_\lambda(f) \cap \operatorname{Im} v^p$ est nulle, et que les deux espaces sont stables par $f$.

#### Solution
Comme $2p \geq p$ :
$$E_\lambda(f) = \operatorname{Ker} v^p = \operatorname{Ker} v^{2p}$$
Par le rang, $\dim \operatorname{Im} v^{2p} = \dim E - \dim \operatorname{Ker} v^{2p} = \dim E - \dim \operatorname{Ker} v^p = \dim \operatorname{Im} v^p$, et comme $\operatorname{Im} v^{2p} \subset \operatorname{Im} v^p$ : $\operatorname{Im} v^{2p} = \operatorname{Im} v^p$, donc $v^p$ restreint à $\operatorname{Im} v^p$ est surjectif, donc bijectif (dimension finie).

Soit $x \in E$ : il existe $y \in \operatorname{Im} v^p$ tel que $v^p(y) = v^p(x)$, donc $x - y \in \operatorname{Ker} v^p = E_\lambda(f)$. Si $z = v^p(x) \in E_\lambda(f) \cap \operatorname{Im} v^p$, alors $v^p(z) = 0$ donne $x \in \operatorname{Ker} v^{2p} = \operatorname{Ker} v^p$, donc $z = 0$. D'où :
$$E = E_\lambda(f) \oplus \operatorname{Im} v^p$$

Stabilité : $v$ commute avec $f$ ; $v(x) \in E_\lambda(f)$ pour $x \in E_\lambda(f)$ (car $v^{2p}v = v v^{2p}$), et $v(\operatorname{Im} v^p) \subset \operatorname{Im} v^p$ ; les deux espaces sont donc stables par $f = v + \lambda I_E$.

> [!PIEGE]
> L'égalité $\operatorname{Ker} v^{2p} = \operatorname{Ker} v^p$ vient de la stabilisation (et de $2p \geq p$), pas d'une propriété générale : sans stabilisation, $\operatorname{Ker} v^{2p}$ peut être strictement plus grand que $\operatorname{Ker} v^p$.

### Q14
> [!INDICATION]
> Sur $\operatorname{Im} v^p$, on sait que $v^p$ est bijectif : pourquoi $v$ y est-il injectif, et pourquoi $\lambda$ n'est-il pas valeur propre de $f|_{\operatorname{Im} v^p}$ ?

> [!INDICATION]
> Sur $E_\lambda(f) \neq \{0\}$, $v$ est nilpotent : quelles sont les valeurs propres de $v|_{E_\lambda(f)}$, donc de $f|_{E_\lambda(f)} = (v + \lambda I_E)|_{E_\lambda(f)}$ ?

#### Solution
Sur $\operatorname{Im} v^p$, $v^p$ bijectif implique $v$ injectif, donc $f - \lambda I_E = v$ n'y a pas de vecteur propre pour 0 :
$$\lambda \notin \operatorname{Sp}\bigl(f|_{\operatorname{Im} v^p}\bigr)$$

Si $E_\lambda(f) \neq \{0\}$ : $v^{2p} = 0$ sur $E_\lambda(f)$, donc $v|_{E_\lambda(f)}$ est nilpotent, non injectif (espace non nul), et 0 est sa seule valeur propre. Ainsi $\lambda$ est valeur propre de $f|_{E_\lambda(f)}$, et c'est l'unique :
$$\operatorname{Sp}\bigl(f|_{E_\lambda(f)}\bigr) = \{\lambda\}$$

### Q15
> [!INDICATION]
> Sur $\operatorname{Im} v^p$, quelles sont les valeurs propres de $f$ (Q14 et l'hypothèse sur $\mu$) ? Quel est le polynôme caractéristique de $f|_{\operatorname{Im} v^p}$ ?

> [!INDICATION]
> Appliquer Cayley–Hamilton à $f|_{\operatorname{Im} v^p}$ pour montrer $\operatorname{Im} v^p \subset E_\mu(f)$, puis conclure avec Q13.

#### Solution
Soit $q := \dim \operatorname{Im} v^p$. Sur $\operatorname{Im} v^p$, les valeurs propres de $f$ sont des valeurs propres de $f$ différentes de $\lambda$ (Q14), donc toutes égales à $\mu$ :
$$\chi_{f|_{\operatorname{Im} v^p}}(X) = (X - \mu)^q$$
Par Cayley–Hamilton, $(f - \mu I_E)^q = 0$ sur $\operatorname{Im} v^p$, d'où :
$$\operatorname{Im} v^p \subset \operatorname{Ker}(f - \mu I_E)^q \subset E_\mu(f)$$
Avec Q13, $E = E_\lambda(f) \oplus \operatorname{Im} v^p \subset E_\lambda(f) \oplus E_\mu(f)$, donc :
$$\boxed{E = E_\lambda(f) \oplus E_\mu(f)}$$

> [!METHODE]
> Si $f$ n'a que deux valeurs propres $\lambda$ et $\mu$, la décomposition $E = E_\lambda(f) \oplus E_\mu(f)$ se prouve par Q13 + Q15 : la partie « sans $\lambda$ » tombe dans le sous-espace caractéristique de $\mu$ via Cayley–Hamilton. C'est exactement ce qui servira en Q21 avec $f = \varphi$.

#### Compléments de cours — Partie D (noyaux itérés, sous-espaces caractéristiques)

**Chaîne des noyaux itérés.** Pour $v = f - \lambda I_E$ : $\operatorname{Ker} v^k \subset \operatorname{Ker} v^{k+1}$ (Q11), et en dimension finie la chaîne se stabilise à partir d'un rang $p$ (Q12) ; on peut prendre $p$ pair. Alors $E_\lambda(f) := \bigcup_k \operatorname{Ker} v^k = \operatorname{Ker} v^p$ est le **sous-espace caractéristique** (ou « espace caractéristique ») de $f$ associé à $\lambda$ : c'est l'ensemble des vecteurs annulés par une puissance de $f - \lambda I_E$.

**Décomposition noyau-image itérée.** Avec $p$ pair : $E_\lambda(f) = \operatorname{Ker} v^{2p}$ et $E = E_\lambda(f) \oplus \operatorname{Im} v^p$ (Q13). Conséquence clé : $v^p$ est bijectif sur $\operatorname{Im} v^p$, donc $v$ (et $f - \lambda I_E$) est injectif sur $\operatorname{Im} v^p$ : $\lambda$ n'est pas valeur propre de $f$ sur $\operatorname{Im} v^p$ (Q14). Sur $E_\lambda(f)$, $v$ est nilpotent : $\lambda$ est l'unique valeur propre de $f$ sur $E_\lambda(f)$ (Q14).

**Deux valeurs propres.** Si toutes les valeurs propres de $f$ autres que $\lambda$ valent $\mu$, alors $E = E_\lambda(f) \oplus E_\mu(f)$ (Q15, via le polynôme caractéristique de $f|_{\operatorname{Im} v^p}$ et Cayley–Hamilton). C'est la décomposition primaire dans le cas de deux valeurs propres.

## Partie E — La condition (C2) implique la condition (C1) : cas non bijectif

Ici $u$ n'est plus supposée inversible : on ne peut plus écrire $x = u(u^{-1}x)$ comme en Q9. L'astuce est de se ramener à la partie C sur $\operatorname{Im} u^p$ (où $u$ redevient inversible, Q13) et d'utiliser le théorème admis « nilpotent ⇒ échangeur » sur $E_0(u) = \operatorname{Ker} u^p$. **Rappel de cours** : si $w$ commute avec $u^2$, alors $w$ commute avec toute puissance paire de $u$.

### Q16
> [!INDICATION]
> Développer $u^2 = (a+b)^2$ en utilisant $a^2 = b^2 = 0$ : que reste-t-il ?

> [!INDICATION]
> Calculer $a u^2$ et $u^2 a$ à partir de cette expression : quels termes disparaissent grâce à $a^2 = 0$ ?

#### Solution
$u^2 = (a+b)^2 = a^2 + ab + ba + b^2 = ab + ba$. Alors :
$$a u^2 = a(ab + ba) = a^2 b + aba = aba$$
$$u^2 a = (ab + ba)a = aba + ba^2 = aba$$
Donc $a u^2 = u^2 a$, et de même :
$$b u^2 = u^2 b$$
**$a$ et $b$ commutent avec $u^2$.**

### Q17
> [!INDICATION]
> $p$ est pair : écrire $u^p$ comme puissance de $u^2$ et en déduire que $a$ et $b$ commutent avec $u^p$ (Q16). Pour $x = u^p(y) \in G$, où tombe $a(x)$ ?

> [!INDICATION]
> Conclure que $G = \operatorname{Im} u^p$ est stable par $a$ et $b$, et que les induits vérifient $a_G^2 = (a^2)_G = 0$.

#### Solution
$p$ pair s'écrit $p = 2k$, donc $u^p = (u^2)^k$ commute avec $a$ et $b$ (Q16). Pour $x = u^p(y) \in G$ :
$$a(x) = a u^p(y) = u^p(a(y)) \in G$$
Donc $G$ est stable par $a$, et de même par $b$. Les endomorphismes induits vérifient :
$$a_G^2 = (a^2)_G = 0$$
$$b_G^2 = (b^2)_G = 0$$

> [!PIEGE]
> C'est précisément le choix de $p$ **pair** (Q12) qui fait fonctionner la commutation avec $u^p$ : avec un $p$ impair, $a$ ne commuterait a priori qu'avec $u^{2p}$, pas avec $u^p$.

### Q18
> [!INDICATION]
> Appliquer Q13 à $f = u$, $\lambda = 0$ : quelle décomposition obtient-on, et pourquoi $u^p$ est-il bijectif sur $G$ ? Pourquoi $u|_G$ est-il alors un automorphisme de $G$ ?

> [!INDICATION]
> Sur $G$, appliquer le résultat de la partie C (Q10) à $u_G = a_G + b_G$ ; sur $E_0(u)$, utiliser le théorème admis (nilpotent ⇒ échangeur) ; recoller les deux décompositions.

#### Solution
D'après Q13 ($f = u$, $\lambda = 0$) : $E = E_0(u) \oplus G$ et $u^p$ est bijectif sur $G$ ; donc $u|_G$ est surjectif, puis bijectif. Sur $G$, $u_G = a_G + b_G$ avec $a_G^2 = b_G^2 = 0$ et $u_G$ inversible : par Q10, $u_G$ est échangeur, i.e. $G = G_1 \oplus G_2$ avec $u(G_1) \subset G_2$, $u(G_2) \subset G_1$.

Sur $E_0(u) = \operatorname{Ker} u^p$, $u$ est nilpotent ($u^p = 0$), donc échangeur par le théorème admis : $E_0(u) = F_1 \oplus F_2$ avec $u(F_1) \subset F_2$, $u(F_2) \subset F_1$.

Posons $F := F_1 \oplus G_1$ et $H := F_2 \oplus G_2$ :
$$E = F \oplus H$$
$$u(F) \subset H$$
$$u(H) \subset F$$
**$u$ est échangeur.**

> [!METHODE]
> Stratégie générale de E : couper $E$ en la partie nilpotente $E_0(u)$ (théorème admis) et la partie où $u$ est inversible ($\operatorname{Im} u^p$, Q13), traiter chaque morceau, recoller. C'est la décomposition $E = E_0(u) \oplus \operatorname{Im} u^p$ de Q13 qui fait tout le travail.

#### Compléments de cours — Partie E (cas non bijectif)

**Commutation avec les puissances paires.** Si $w u^2 = u^2 w$, alors $w u^{2k} = u^{2k} w$ pour tout $k$ (récurrence) : en Q16–Q17, $a$ et $b$ commutent avec $u^p$ dès que $p$ est pair.

**Restriction et endomorphismes induits.** Si $G$ est stable par $u$, on note $u_G$ l'endomorphisme induit ; si $a^2 = 0$ alors $a_G^2 = 0$. Sur $G = \operatorname{Im} u^p$, $u^p$ est bijectif (Q13), donc $u_G$ est un automorphisme de $G$ : on peut lui appliquer la partie C.

**Théorème admis.** Tout endomorphisme nilpotent d'un espace de dimension finie est échangeur. Sur $E_0(u) = \operatorname{Ker} u^p$, $u$ est nilpotent, donc échangeur ; avec $E = E_0(u) \oplus \operatorname{Im} u^p$ (Q13), on recolle en posant $F = F_1 \oplus G_1$, $H = F_2 \oplus G_2$ (Q18).

## Partie F — La condition (C3) implique la condition (C1)

Dernière partie : on suppose $u \sim -u$ via $\varphi$, et l'on veut construire la décomposition échangeuse. L'astuce est d'étudier $\varphi^2$ (qui commute avec $u$, Q19) : dans le cas indécomposable, $\varphi^2$ n'a qu'une valeur propre (Q20), donc $\operatorname{Sp}(\varphi) \subset \{\pm\nu\}$, et Q15 appliquée à $\varphi$ découpe $E$ en deux morceaux que $u$ échange (Q21) ; le cas général suit par récurrence (Q22). **Rappel de cours** : décomposition primaire (partie D) ; si $w$ commute avec $u$, les sous-espaces stables par $w$ (noyaux de polynômes en $w$) sont stables par $u$.

### Q19
> [!INDICATION]
> De $-u = \varphi u \varphi^{-1}$, tirer $\varphi u = -u \varphi$. Calculer alors $\varphi^2 u$ de deux façons.

#### Solution
De $-u = \varphi \circ u \circ \varphi^{-1}$ vient $\varphi \circ u = -u \circ \varphi$. Alors :
$$\varphi^2 \circ u = \varphi \circ (\varphi \circ u) = -\varphi \circ u \circ \varphi = u \circ \varphi^2$$
**$\varphi^2$ commute avec $u$.**

### Q20
> [!INDICATION]
> Soit $\lambda$ une valeur propre de $\varphi^2$. Pourquoi les sous-espaces caractéristiques $E_\lambda(\varphi^2)$ sont-ils stables par $u$ ? Écrire la décomposition primaire de $\varphi^2$.

> [!INDICATION]
> Montrer que $\varphi$ stabilise aussi chaque $E_\lambda(\varphi^2)$, et que la relation $-u = \varphi u \varphi^{-1}$ s'y restreint : chaque induit $u_\lambda$ vérifie (C3). Conclure avec l'indécomposabilité de $u$.

> [!INDICATION]
> En déduire $\operatorname{Sp}(\varphi^2) = \{\lambda\}$ avec $\lambda \neq 0$ (pourquoi ?) ; si $\mu \in \operatorname{Sp}(\varphi)$, que vaut $\mu^2$ ?

#### Solution
Soit $\lambda \in \operatorname{Sp}(\varphi^2)$. Comme $u$ commute avec $\varphi^2$, $u$ commute avec $(\varphi^2 - \lambda I_E)^k$ pour tout $k$, donc stabilise chaque $\operatorname{Ker}(\varphi^2 - \lambda I_E)^k$, puis $E_\lambda(\varphi^2)$. La décomposition primaire (itération de Q13) s'écrit :
$$E = \bigoplus_{\lambda \in \operatorname{Sp}(\varphi^2)} E_\lambda(\varphi^2)$$
Chaque sommemand est stable par $u$ et par $\varphi$ (qui commute avec $\varphi^2$) ; sur $E_\lambda(\varphi^2)$, la relation $-u = \varphi \circ u \circ \varphi^{-1}$ se restreint en $-u_\lambda = \varphi_\lambda \circ u_\lambda \circ \varphi_\lambda^{-1}$ : chaque $u_\lambda$ vérifie (C3). Par indécomposabilité de $u$, un seul sommemand est non nul :
$$\operatorname{Sp}(\varphi^2) = \{\lambda\}$$
$$E = E_\lambda(\varphi^2)$$
$\varphi$ inversible ⇒ $\varphi^2$ inversible ⇒ $\lambda \neq 0$. Si $\mu \in \operatorname{Sp}(\varphi)$, alors $\mu^2 \in \operatorname{Sp}(\varphi^2) = \{\lambda\}$, donc avec $\nu^2 = \lambda$, $\nu \neq 0$ :
$$\operatorname{Sp}(\varphi) \subset \{\nu, -\nu\}$$

> [!METHODE]
> L'indécomposabilité sert exactement à ceci : une décomposition de $E$ en somme de sous-espaces stables par $u$ et dont les induits vérifient (C3) force tous les morceaux à être nuls sauf un. Ici, ce sont les $E_\lambda(\varphi^2)$ de la décomposition primaire de $\varphi^2$.

### Q21
> [!INDICATION]
> Appliquer Q15 à $f = \varphi$ avec $\lambda = \nu$ et $\mu = -\nu$ (Q20) : quelle décomposition de $E$ obtient-on ?

> [!INDICATION]
> De $\varphi u = -u \varphi$, obtenir $(\varphi + \nu I)u = -u(\varphi - \nu I)$ et $(\varphi - \nu I)u = -u(\varphi + \nu I)$. En déduire, pour $x \in E_\nu(\varphi)$, que $u(x) \in E_{-\nu}(\varphi)$, et réciproquement.

#### Solution
Q15 appliqué à $f = \varphi$, $\lambda = \nu$, $\mu = -\nu$ (toute valeur propre de $\varphi$ différente de $\nu$ vaut $-\nu$ d'après Q20) donne :
$$E = E_\nu(\varphi) \oplus E_{-\nu}(\varphi)$$
De $\varphi \circ u = -u \circ \varphi$ vient $(\varphi + \nu I_E) \circ u = -u \circ (\varphi - \nu I_E)$. Soit $p$ pair de Q12 pour $\varphi - \nu I_E$ ; pour $x \in E_\nu(\varphi) = \operatorname{Ker}(\varphi - \nu I_E)^{2p}$ :
$$(\varphi + \nu I_E)^{2p}(u(x)) = (-1)^{2p}\, u\bigl((\varphi - \nu I_E)^{2p}(x)\bigr) = 0$$
donc $u(x) \in \operatorname{Ker}(\varphi + \nu I_E)^{2p} = E_{-\nu}(\varphi)$. Ainsi $u(E_\nu(\varphi)) \subset E_{-\nu}(\varphi)$, et symétriquement $u(E_{-\nu}(\varphi)) \subset E_\nu(\varphi)$. Avec $F := E_\nu(\varphi)$ et $G := E_{-\nu}(\varphi)$ :
$$E = F \oplus G$$
$$u(F) \subset G$$
$$u(G) \subset F$$
**$u$ est échangeur.** (Si $G = \{0\}$, alors $u = 0$, échangeur trivial.)

> [!PIEGE]
> $u$ ne commute pas avec $\varphi$ (au contraire, $\varphi u = -u\varphi$) : c'est pourquoi on ne peut pas conclure que les $E_\nu(\varphi)$ sont stables par $u$ — au contraire, $u$ les **échange**, ce qui est exactement la définition d'échangeur.

### Q22
> [!INDICATION]
> Récurrence sur $n = \dim E$ : si $u$ est indécomposable, Q21 conclut. Sinon, utiliser la définition : il existe une décomposition en deux morceaux non nuls stables par $u$ dont les induits vérifient (C3).

> [!INDICATION]
> Appliquer l'hypothèse de récurrence à chaque morceau (dimensions $< n$), obtenir deux décompositions échangeuses, et les recoller.

#### Solution
Récurrence sur $n = \dim E$. Pour $n = 0$, rien à montrer. Soit $n \geq 1$, $u$ vérifiant (C3). Si $u$ est indécomposable, Q21 donne $u$ échangeur. Sinon, il existe $E = F \oplus G$ avec $F, G$ non nuls, stables par $u$, et $u_F$, $u_G$ vérifiant (C3) ; comme $\dim F, \dim G < n$, l'hypothèse de récurrence rend $u_F$ et $u_G$ échangeurs : $F = F_1 \oplus F_2$, $u(F_1) \subset F_2$, $u(F_2) \subset F_1$, et $G = G_1 \oplus G_2$, $u(G_1) \subset G_2$, $u(G_2) \subset G_1$. Alors :
$$E = (F_1 \oplus G_1) \oplus (F_2 \oplus G_2)$$
avec $u(F_1 \oplus G_1) \subset F_2 \oplus G_2$ et $u(F_2 \oplus G_2) \subset F_1 \oplus G_1$ : **$u$ est échangeur**. La récurrence est terminée : (C3) ⇒ (C1) pour tout endomorphisme d'un $\mathbb{C}$-espace de dimension finie, ce qui achève l'équivalence (C1) ⇔ (C2) ⇔ (C3).

> [!METHODE]
> Récurrence sur la dimension avec « cas indécomposable » traité à part (Q21) et « cas décomposable » recollé : c'est le schéma classique pour les propriétés additives sur les décompositions primaires.

#### Compléments de cours — Partie F (similitude à l'opposé, indécomposabilité)

**De $u \sim -u$ à la commutation.** Si $-u = \varphi u \varphi^{-1}$, alors $\varphi u = -u\varphi$ et $\varphi^2 u = u \varphi^2$ (Q19). Conséquence : tout sous-espace stable par $\varphi^2$ (en particulier ses noyaux itérés et ses sous-espaces caractéristiques) est stable par $u$.

**Endomorphisme indécomposable.** $u$ est indécomposable si (C3) est vérifiée et si toute décomposition $E = F \oplus G$ en deux sous-espaces non nuls stables par $u$ a au moins un induit ne vérifiant pas (C3). Dans ce cas, la décomposition primaire de $\varphi^2$ (Q20) ne peut pas couper $E$ : $\varphi^2$ a une unique valeur propre $\lambda \neq 0$, et $\operatorname{Sp}(\varphi) \subset \{\pm\nu\}$ avec $\nu^2 = \lambda$.

**Le cas indécomposable est échangeur.** Q15 appliqué à $\varphi$ découpe $E = E_\nu(\varphi) \oplus E_{-\nu}(\varphi)$, et la relation $\varphi u = -u\varphi$ montre que $u$ échange ces deux morceaux (Q21) : $u(E_\nu(\varphi)) \subset E_{-\nu}(\varphi)$ et réciproquement, via $(\varphi+\nu I)u = -u(\varphi-\nu I)$.

**Cas général.** Par récurrence sur $\dim E$ (Q22) : ou bien $u$ est indécomposable (Q21), ou bien on décompose selon la définition et l'hypothèse de récurrence s'applique à chaque morceau, que l'on recolle.

## Bilan

**Résultat central** : pour $u \in L(E)$, $E$ de dimension finie sur $\mathbb{C}$, les conditions (C1) $u$ échangeur, (C2) $u = a + b$ avec $a^2 = b^2 = 0$, et (C3) $u \sim -u$ sont **équivalentes**. La démonstration enchaîne : B donne (C1) ⇒ (C2), (C3) ; C et E donnent (C2) ⇒ (C1) (selon que $u$ est bijectif ou non) ; F donne (C3) ⇒ (C1).

**Méthodes à retenir** :

- Invariants de similitude (trace en Q1) ; Cayley–Hamilton en dimension 2 ($u^2 = \lambda^2 I_E$ en Q2) ; droite non stable $D = \operatorname{Vect}(e_1+e_2)$ en Q3.
- Matrices par blocs : $\begin{pmatrix} 0 & A \\ B & 0 \end{pmatrix}^2 = \begin{pmatrix} AB & 0 \\ 0 & BA \end{pmatrix}$, somme de deux carrés nuls (Q4), similitude à l'opposé via $\operatorname{diag}(I_n, -I_p)$ (Q5), transport par changement de base (Q6–Q7) ; ne pas oublier le cas $u = 0$.
- Carré nul : $\operatorname{Im} f \subset \operatorname{Ker} f$, $\dim \operatorname{Ker} f \geq \frac{\dim E}{2}$ (Q8) ; si $u = a+b$ inversible, $x = a(u^{-1}x) + b(u^{-1}x)$ donne $E = \operatorname{Ker} a \oplus \operatorname{Ker} b = \operatorname{Im} a \oplus \operatorname{Im} b$ (Q9), et $u$ échange les deux facteurs (Q10).
- Noyaux itérés : chaîne croissante $\operatorname{Ker} v^k$ (Q11), stabilisation en un rang $p$ choisi pair (Q12), décomposition $E = E_\lambda(f) \oplus \operatorname{Im} v^p$ avec $v^p$ bijectif sur $\operatorname{Im} v^p$ (Q13) ; $\lambda$ unique valeur propre sur $E_\lambda(f)$, absente sur $\operatorname{Im} v^p$ (Q14) ; deux valeurs propres $\lambda, \mu$ ⇒ $E = E_\lambda(f) \oplus E_\mu(f)$ (Q15, Cayley–Hamilton sur $\operatorname{Im} v^p$).
- Cas non bijectif : $a, b$ commutent avec $u^2$ (Q16), donc avec $u^p$ pour $p$ pair (Q17) ; sur $\operatorname{Im} u^p$, retour au cas automorphe de C ; sur $\operatorname{Ker} u^p$, théorème admis nilpotent ⇒ échangeur ; recollement (Q18).
- De $u \sim -u$ : $\varphi^2$ commute avec $u$ (Q19) ; cas indécomposable ⇒ $\varphi^2$ a une unique valeur propre $\lambda \neq 0$, $\operatorname{Sp}(\varphi) \subset \{\pm\nu\}$ (Q20) ; Q15 sur $\varphi$ et $\varphi u = -u\varphi$ montrent que $u$ échange $E_\nu(\varphi)$ et $E_{-\nu}(\varphi)$ (Q21) ; cas général par récurrence (Q22).

**Pré-requis à revoir** : invariants de similitude et changement de base ; calcul par blocs ; théorème du rang et sommes directes ; polynôme caractéristique et Cayley–Hamilton ; noyaux itérés et sous-espaces caractéristiques ; nilpotence ; décompositions primaires et récurrence sur la dimension.

**Questions classiques transposables à d'autres sujets** : Q2 (Cayley–Hamilton en dimension 2, spectre $\{\pm\lambda\}$) ; Q4–Q5 (matrice antidiagonale par blocs : somme de carrés nuls, similitude à l'opposé) ; Q8–Q10 (lemme du carré nul et cas automorphe de $u = a+b$) ; Q12–Q13 (stabilisation des noyaux itérés, décomposition $E_\lambda \oplus \operatorname{Im} v^p$) ; Q15 (deux valeurs propres ⇒ décomposition caractéristique) ; Q19–Q21 (de $u \sim -u$ à l'échange des sous-espaces caractéristiques de $\varphi$) ; Q22 (récurrence sur la dimension avec cas indécomposable).

**Limites de la source** : extraction de texte avec symboles OCR dégradés restitués (⊕, ⊂, ∈, φ, ∘, −, λ, μ, ≥, ∪ ; blocs de $M$ et $D$ lus de façon cohérente avec $DMD^{-1} = -M$) ; le sujet ne contient aucune figure, donc aucune donnée chiffrée ou graphique n'a été inventée. La revue détaille ces points.
