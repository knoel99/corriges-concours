# ENS MP-PC — Mathématiques-informatique 2004 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures est commune aux ENS de Paris, Lyon et Cachan en MP (groupe I), et aux ENS de Paris et Lyon en PC (groupe I). Ses 23 questions relient l'orthogonalisation de Gram–Schmidt, l'homologie des complexes simpliciaux et le nombre de questions nécessaires à un algorithme de reconnaissance.

Les cinq parties passent du calcul du rang à la définition des nombres de Betti, puis à leur calcul et à leur invariance par contraction. Les deux dernières parties établissent les inégalités de Morse discrètes et les appliquent à l'évasivité.

## Partie 1 — Quelques calculs matriciels

### Q1.1

#### Solution

Soit $J$ l'ensemble des indices $j$ compris entre $1$ et $k-1$ tels que $v_j\ne 0$. Pour $i\in J$, l'orthogonalité deux à deux donne

$$
v_i\cdot v' = v_i\cdot v-\frac{v_i\cdot v}{|v_i|^2}|v_i|^2.
$$

Ainsi $v_i\cdot v'=0$, ce qui vaut aussi si $v_i=0$. **Le vecteur $v'$ est orthogonal à toutes les colonnes précédentes.**

La différence $v-v'$ appartient à $\operatorname{Vect}(v_1,\ldots,v_{k-1})$. On obtient les deux inclusions en écrivant successivement $v'$ en fonction de $v$ et $v$ en fonction de $v'$, d'où

$$
\boxed{\operatorname{Vect}(v_1,\ldots,v_{k-1},v')=\operatorname{Vect}(v_1,\ldots,v_{k-1},v)}.
$$

### Q1.2

#### Solution

À l'itération $j$, désignons par $w$ la colonne $k$ dans son état courant. Les lignes 3 à 5 calculent le produit scalaire $s=v_j\cdot w$ et le carré de norme $x=|v_j|^2$.

Lorsque $x\ne 0$, la colonne est remplacée par $w-\frac{s}{x}v_j$. La différence $w-v_k$ est une combinaison des colonnes précédemment traitées, toutes orthogonales à $v_j$. Par conséquent $v_j\cdot w=v_j\cdot v_k$.

En notant $J$ l'ensemble des indices des colonnes non nulles parmi les $k-1$ premières, la seule colonne modifiée, la colonne $k$, devient

$$
\boxed{v_k'=v_k-\sum_{j\in J}\frac{v_j\cdot v_k}{|v_j|^2}v_j}.
$$

C'est la composante de $v_k$ orthogonale à l'espace engendré par les colonnes précédentes.

### Q1.3

#### Solution

Avant l'appel d'indice $k$, les $k-1$ premières colonnes sont deux à deux orthogonales. L'invariant est vrai pour $k=1$ et se propage par les questions 1.1 et 1.2. Chaque appel conserve l'espace engendré par les colonnes, puisque la colonne modifiée diffère de sa valeur d'entrée par une combinaison de colonnes laissées intactes. **En sortie, les $n$ colonnes sont deux à deux orthogonales et engendrent l'espace initial.**

Pour $m,n\ge 1$, chaque itération de la boucle en $j$ dans $\mathrm{GS1}$ coûte $O(m)$ opérations. Le coût de l'appel d'indice $k$ est donc majoré par une constante fois $m(k-1)+1$.

Sur les $n$ appels, on somme les $k-1$, dont la somme vaut $n(n-1)/2$. Le coût total de $\mathrm{GS}$ est **$O(mn^2)$**.

### Q1.4

#### Solution

On applique $\mathrm{GS}$ à $A$ et on compte le nombre $r$ de colonnes non nulles du résultat. Ces colonnes orthogonales sont libres et engendrent l'image de la matrice d'entrée. Le théorème du rang donne

$$
\boxed{\dim\ker A=n-r}.
$$

Le comptage coûte $O(mn)$, donc le coût total est **$O(mn^2)$**.

### Q1.5

#### Solution

Pour tout $y\in\mathbb R^m$, $A^{\mathsf t}y=0$ équivaut à l'annulation de $y\cdot Ax$ pour tout $x\in\mathbb R^n$. Par conséquent

$$
\ker A^{\mathsf t}=(\operatorname{Im}A)^\perp.
$$

On forme la transposée en $O(mn)$ opérations et on applique la question 1.4 à cette matrice à $n$ lignes et $m$ colonnes pour obtenir $d=\dim\ker A^{\mathsf t}$ en $O(m^2n)$. Il vient

$$
\boxed{\dim\ker A=n-m+d}.
$$

Le coût total est **$O(m^2n)$**.

### Q1.6

#### Solution

Dans l'algorithme `DimKer(A, m, n)`, on retourne $n$ si l'une des dimensions est nulle. Sinon, si $n\le m$, on applique l'algorithme de la Q1.4 à $A$. Si $m<n$, on applique celui de la Q1.5. Pour des dimensions positives, le coût est

$$
\boxed{O\bigl(\min(m,n)^2\max(m,n)\bigr)}.
$$

## Partie 2 — Complexes simpliciaux et homologie

### Q2.1

#### Solution

Soit $\alpha=\{x_0,\ldots,x_p\}$, avec $x_0<\cdots<x_p$. Comme $i<j$, retirer d'abord $x_j$ laisse $x_i$ à la position $i$.

Retirer d'abord $x_i$ déplace $x_j$ à la position $j-1$.

Les deux compositions donnent donc $\alpha\setminus\{x_i,x_j\}$, d'où

$$
\boxed{\partial_{p-1}^{i}\partial_p^{j}\alpha=\partial_{p-1}^{j-1}\partial_p^{i}\alpha}.
$$

Pour $p=1$, l'identité est une égalité d'ensembles dont la valeur commune est l'ensemble vide.

### Q2.2

#### Solution

Si $p=1$, la composition est nulle puisque $d_0=0$. Posons $I_q=\{0,\ldots,q\}$. Pour $p\ge 2$, le calcul sur un vecteur de base donne

$$
d_{p-1}d_p(\widehat\alpha)=\sum_{j\in I_p}\sum_{i\in I_{p-1}}(-1)^{i+j}\widehat{\partial_{p-1}^{i}\partial_p^{j}\alpha}.
$$

Chaque couple d'indices $(i,j)$ avec $i<j$ s'apparie bijectivement avec le couple $(j-1,i)$, dont le premier indice est supérieur ou égal au second. D'après la question 2.1, les deux termes portent sur la même face et leurs exposants $i+j$ et $j-1+i$ ont des parités opposées. La somme s'annule. Par linéarité, **$d_{p-1}\circ d_p$ est l'application nulle**, donc

$$
\boxed{\operatorname{Im}d_p\subseteq\ker d_{p-1}}.
$$

### Q2.3

#### Solution

Posons $r_p=\operatorname{rg}d_p$. Par décomposition orthogonale de $Z_p$, on a

$$
\beta_p=\dim Z_p-r_{p+1}.
$$

Le théorème du rang appliqué à $d_p$ donne alors

$$
\operatorname{card}K_p=\beta_p+r_p+r_{p+1}.
$$

Les sommes sont finies, puisque $K$ est fini. Dans la somme alternée, le terme en $r_0$ est nul et chaque $r_p$ pour $p\ge 1$ intervient deux fois avec des signes opposés. On obtient

$$
\boxed{\chi(K)=\sum_{p\ge 0}(-1)^p\beta_p}.
$$

### Q2.4

#### Solution

Dans les bases ordonnées par $u,v,w$ et par les arêtes $uv,uw,vw$, la matrice de $d_1$ est

$$
[d_1]=\begin{pmatrix}-1&-1&0\\1&0&-1\\0&1&1\end{pmatrix}.
$$

Ses deux premières colonnes sont indépendantes et la troisième est la deuxième moins la première. Ainsi $\operatorname{rg}d_1=2$. Le complexe ne contient aucun simplexe de dimension supérieure ou égale à $2$, donc $d_2$ est nul. Avec $d_0=0$, on obtient

$$
\boxed{\beta_0=1}.
$$

$$
\boxed{\beta_1=1}.
$$

Pour tout $p\ge 2$, on a

$$
\boxed{\beta_p=0}.
$$

Les trois sommets et les trois arêtes contribuent avec des signes opposés. Ainsi

$$
\boxed{\chi(K)=0}.
$$

## Partie 3 — Calcul des nombres de Betti

### Q3.1

#### Solution

Dans les bases canoniques orthonormées, un vecteur $x$ de $C_p$ est orthogonal à $B_p=\operatorname{Im}d_{p+1}$ si et seulement si $d_{p+1}^{t}x=0$. En effet, pour tout $y\in C_{p+1}$, on a

$$
\langle x,d_{p+1}y\rangle=\langle d_{p+1}^{t}x,y\rangle
$$

L'orthogonal de $B_p$ dans $Z_p$ est donc l'intersection des noyaux de $d_{p+1}^{t}$ et de $d_p$.

$$
\boxed{H_p=\ker\begin{pmatrix}d_{p+1}^{t}\\d_p\end{pmatrix}}
$$

### Q3.2

#### Solution

Posons $c[q]=0$ hors de $[0,n]$. Écrivons $r=c[p-1]$ et $s=c[p+1]$. Traitons le cas $p\le n$.

La matrice de Q3.1 a alors $t=c[p]$ colonnes et $m=r+s$ lignes.

Pour $p\ge1$, la colonne $j$ de $d_p$ contient le coefficient $(-1)^i$ à la ligne $\mathrm{face}[p,j,i]$.

En haut de $A$, la transposition échange le numéro du simplexe de dimension $p+1$ et celui de sa face directe. En bas, les lignes de $d_p$ sont décalées de $s$.

```text
Betti(n, c, face, p)
  si p > n alors retourner 0
  t := c[p]
  si t = 0 alors retourner 0

  r := 0
  s := 0
  si p > 0 alors r := c[p - 1]
  si p < n alors s := c[p + 1]
  m := r + s
  si m = 0 alors retourner t

  créer le tableau A de m lignes et t colonnes
  pour i de 1 à m faire
    pour j de 1 à t faire
      A[i, j] := 0

  pour j de 1 à s faire
    signe := 1
    pour i de 0 à p + 1 faire
      A[j, face[p + 1, j, i]] := signe
      signe := -signe

  si p > 0 alors
    pour j de 1 à t faire
      signe := 1
      pour i de 0 à p faire
        A[s + face[p, j, i], j] := signe
        signe := -signe

  retourner DimKer(A, m, t)
```

Les faces directes d'un simplexe sont distinctes. Le premier remplissage effectue au plus $st$ écritures et le second au plus $rt$. Avec la mise à zéro, la construction coûte donc $O(mt)$ dans le cas $m,t\ge 1$. L'algorithme `DimKer` de Q1.6 domine ce coût. Notons $T$ le nombre total d'opérations élémentaires.

$$
\boxed{T\in O\bigl(1+mt\min(m,t)\bigr)}
$$

Le terme constant couvre les retours immédiats. L'exactitude découle de $\beta_p=\dim\ker A$.

### Q3.3

#### Solution

Les faces propres non vides de $\gamma$ sont dans $K$. Posons $p=\dim\gamma$ et $r_q=\operatorname{rg}d_q$. Le théorème du rang et la décomposition orthogonale de $Z_q$ donnent

$$
\beta_q=\dim C_q-r_q-r_{q+1}
$$

Seul $C_p$ gagne une dimension. Aucun ancien simplexe ne peut avoir pour face $\gamma$. Les images par $d'_{p+1}$ restent donc dans $C_p$, et le rang est celui de $d_{p+1}$.

Les opérateurs de degrés autres que $p$ et $p+1$ restent identiques. En degré $p$, on ajoute à l'image de $d_p$ le vecteur $d'_p(\widehat\gamma)$.

- Si $\gamma$ crée un cycle au sens de l'énoncé, ce vecteur appartient déjà à $\operatorname{Im}d_p$. Tous les rangs restent constants. **Seul $\beta_p$ augmente de $1$.**
- Sinon, le rang de $d_p$ gagne une unité. Ce cas impose $p\ge 1$, car $d'_0$ est nul. En degré $p$, le gain de dimension est compensé par celui du rang. **Seul $\beta_{p-1}$ diminue de $1$.**

### Q3.4

#### Solution

Écrivons $p=\dim\alpha$, de sorte que $\dim\beta=p+1$.

Toute face propre non vide de $\alpha$ appartient à $K$, puisqu'elle appartient à $K'$ et diffère des deux simplexes supprimés. Ainsi $\widetilde K=K\cup\{\alpha\}$ est un complexe.

En revanche, $K\cup\{\beta\}$ contient $\beta$ tout en omettant sa face $\alpha$.

Notons $d'$ le bord de $K'$. Le coefficient de la face directe $\alpha$ dans le bord de $\beta$ est $\varepsilon\in\{-1,1\}$.

Dans la somme ci-dessous, $\eta$ parcourt les autres faces directes de $\beta$, toutes dans $K$.

$$
d'_{p+1}(\widehat\beta)=\varepsilon\widehat\alpha+\sum_\eta\varepsilon_\eta\widehat\eta
$$

Puisque $d'_p\circ d'_{p+1}=0$, on a

$$
d'_p(\widehat\alpha)=-\varepsilon\sum_\eta\varepsilon_\eta d_p(\widehat\eta)
$$

Ainsi $\alpha$ crée un cycle dans $K$. En revanche, l'image du bord de degré $p+1$ de $\widetilde K$ est contenue dans $C_p(K)$.

Le coefficient non nul en $\widehat\alpha$ montre que $\beta$ ne crée pas de cycle dans $\widetilde K$.

Par Q3.3, les deux ajouts successifs augmentent puis diminuent $\beta_p$ de $1$. **$K$ et $K'$ ont les mêmes nombres de Betti.**

### Q3.5

#### Solution

Chaque contraction préserve tous les nombres de Betti par Q3.4. Il en va de même du passage inverse, donc **deux complexes simplement homotopes ont les mêmes nombres de Betti**.

Dans le complexe de droite de la figure 1, contractons les paires de simplexes $(\alpha,\beta)$ dans l'ordre suivant.

| Étape | Face directe $\alpha$ | Simplexe $\beta$ |
|---|---|---|
| 1 | $\{e,f\}$ | $\{d,e,f\}$ |
| 2 | $\{b,d\}$ | $\{b,c,d\}$ |
| 3 | $\{a\}$ | $\{a,b\}$ |
| 4 | $\{g\}$ | $\{e,g\}$ |
| 5 | $\{f\}$ | $\{d,f\}$ |
| 6 | $\{b\}$ | $\{b,c\}$ |

À chaque étape, $\beta$ est le seul simplexe contenant strictement $\alpha$. Le retrait de la paire conserve donc toutes les faces des simplexes restants. On obtient les trois sommets $c,d,e$ et les trois arêtes du triangle non rempli, comme à gauche de la figure 1. Par Q2.4,

$$
\boxed{\beta_0=1}
$$

$$
\boxed{\beta_1=1}
$$

Pour $p\ge 2$, il reste

$$
\boxed{\beta_p=0}
$$

Le complexe initial compte sept sommets, neuf arêtes et deux triangles. Sa caractéristique d'Euler est

$$
\chi(K)=7-9+2
$$

$$
\boxed{\chi(K)=0}
$$

## Partie 4 — Champs de vecteurs discrets

### Q4.1

#### Solution

Soit $m$ la dimension maximale dans $K'$. La normalité donne $\beta\in K'$.

Comme $\alpha$ est de dimension $m$, elle ne peut être la face directe de son partenaire. On a donc $\beta\triangleright\alpha$ et $\dim\beta=m-1$.

Supposons que $\gamma$ soit une autre coface directe de $\beta$ dans $K'$. La flèche descend vers $\beta$, déjà apparié avec $\alpha$.

Le chemin $\gamma\to\beta\to\alpha$ part d'un simplexe $\gamma$ de dimension $m$, ce qui contredit le choix de $\alpha_{\max}(K')$.

Ainsi, $\alpha$ est l'unique coface directe de $\beta$ dans $K'$. Il ne peut y avoir de coface stricte de dimension supérieure, par maximalité de $m$.

En retirant $\alpha$ et $\beta$, on conserve donc toutes les faces non vides des simplexes restants. On a retiré une paire entière et aucun autre appariement ne rencontre cette paire. **Le complexe $K'\setminus\{\alpha,\beta\}$ est normal.**

### Q4.2

#### Solution

Comme $\alpha$ est de dimension maximale dans $K'$, aucun simplexe restant n'a $\alpha$ pour face. Comme $\alpha$ est critique, sa suppression ne coupe aucune paire. **Le complexe $K'\setminus\{\alpha\}$ est normal.**

### Q4.3

#### Solution

Pour un sous-complexe normal $L$, notons $c_p(L)$ le nombre de simplexes critiques de degré $p$. Pour tout $m\ge0$, posons

$$
D_m(L)=\sum_{p=0}^m(-1)^{m-p}\bigl(c_p(L)-\beta_p(L)\bigr).
$$

On raisonne par récurrence sur le nombre de simplexes, avec $D_m(\varnothing)=0$. Pour $L$ non vide, on prend $\alpha=\alpha_{\max}(L)$. Si $\alpha$ est apparié, la Q4.1 fournit un complexe normal $M$ en retirant sa paire. Les nombres critiques sont inchangés et les nombres de Betti aussi, par la Q3.4. Ainsi $D_m(L)=D_m(M)$.

Si $\alpha$ est critique, on note $M=L\setminus\{\alpha\}$, normal par la Q4.2, et $k=\dim\alpha$.

En passant de $M$ à $L$, seul $c_k$ augmente de $1$.

Si $\alpha$ crée un cycle, seul $\beta_k$ augmente de $1$ par la Q3.3, donc $D_m$ est inchangé.

Sinon, $k\ge1$ et seul $\beta_{k-1}$ diminue de $1$. Dans chacun des degrés $k-1$ et $k$, la différence $c_p-\beta_p$ gagne une unité.

Ces deux contributions se compensent lorsque $m\ge k$, sont absentes lorsque $m<k-1$ et donnent un terme $+1$ lorsque $m=k-1$.

Ainsi la récurrence donne les inégalités demandées.

$$
\boxed{D_m(K')\ge0}
$$

Dans un complexe normal, chaque simplexe non critique appartient à une paire contenue dans le complexe. Les deux dimensions d'une paire sont consécutives, de sorte que ses deux termes dans la somme d'Euler s'annulent. Il reste exactement les termes des simplexes critiques.

$$
\boxed{\chi(K')=\sum_{p\ge0}(-1)^p c_p(K')}
$$

### Q4.4

#### Solution

On applique la Q4.3 au complexe normal $K$ lui-même et on pose $D_{-1}(K)=0$. Pour tout $p\ge0$, les termes des degrés inférieurs à $p$ s'annulent entre $D_p(K)$ et $D_{p-1}(K)$.

$$
c_p(K)-\beta_p(K)=D_p(K)+D_{p-1}(K)
$$

Les deux termes du membre de droite sont positifs ou nuls.

$$
\boxed{c_p(K)\ge\beta_p(K)}
$$

## Partie 5 — Évasivité

### Q5.1

#### Solution

Soient deux parties de $V$ qui diffèrent seulement par un sommet $x$. En appliquant (‡) à la plus grande, on voit que le rang de la question sur $x$ est le même pour les deux parties. Leurs permutations coïncident jusqu’à ce rang inclus.

Pour $\alpha\subseteq V$, posons $\widetilde\alpha=\alpha\mathbin{\Delta}\{v_{\sigma_\alpha(n)}\}$. Le sommet basculé est interrogé en dernier aussi pour $\widetilde\alpha$. Les deux permutations sont donc identiques et le basculement échange ces deux parties. Selon celle qui contient ce sommet, on a $\alpha\triangleright\widetilde\alpha$ ou $\widetilde\alpha\triangleright\alpha$.

Réciproquement, si $\alpha\bowtie\beta$, la question sur le sommet par lequel elles diffèrent est la dernière pour la plus grande partie, donc pour les deux. On obtient ainsi **l’unique partenaire** $\beta=\widetilde\alpha$.

### Q5.2

#### Solution

Prolongeons chaque suite finie par des termes $+\infty$, plus grands que tous les entiers naturels. Deux suites distinctes ont alors un premier indice où leurs prolongements diffèrent. La définition de $\prec$ revient à comparer les termes à ce premier indice. Cette lecture inclut le cas où la suite de droite se termine avant celle de gauche.

L’irréflexivité est immédiate. Si $a\prec b$ et $b\prec c$, soient $j$ et $k$ les premiers indices de différence pour les deux comparaisons. Les trois prolongements coïncident avant $\min(j,k)$.

À cet indice, le terme de $a$ est strictement inférieur à celui de $c$.

Pour $j<k$, les deux derniers termes sont égaux. Pour $k<j$, les deux premiers sont égaux. Si $j=k$, les deux inégalités sont strictes.

Ainsi $a\prec c$ et **$\prec$ est un ordre strict**.

### Q5.3

#### Solution

Notons $L(\gamma)$ la liste croissante des rangs où la réponse vaut oui pour $\gamma$, c’est-à-dire la suite entre doubles crochets de l’énoncé. D’après Q5.1, $\gamma$ et $\widetilde\gamma$ partagent la même permutation et leurs réponses coïncident avant le dernier rang.

Si $\beta\triangleright\alpha$, les deux parties sont partenaires et $\alpha$ contient leur dernier sommet interrogé. La liste $L(\widetilde\beta)=L(\alpha)$ prolonge $L(\widetilde\alpha)=L(\beta)$ en ajoutant $n$. Elle précède donc cette dernière pour $\prec$.

Sinon, une flèche $\beta\longrightarrow\alpha$ descend vers une face directe. Écrivons $\alpha=\beta\setminus\{v_{\sigma_\beta(k)}\}$. On a $k<n$, car $k=n$ donnerait $\alpha\triangleright\beta$ et exclurait la flèche descendante. Par (‡), les deux permutations coïncident jusqu’au rang $k$.

Les réponses concordent avant ce rang, puis sont oui pour $\beta$ et non pour $\alpha$. Les basculements en dernière position conservent ces réponses et ces rangs.

Après le préfixe commun de $L(\widetilde\beta)$ et $L(\widetilde\alpha)$, la première liste contient donc $k$, tandis que la seconde se termine ou présente un entier strictement supérieur à $k$.

Dans les deux cas, on obtient

$$
\boxed{L(\widetilde\beta)\prec L(\widetilde\alpha)}
$$

Sur $K$, les paires internes relient une face directe à une coface et sont disjointes par Q5.1. Elles forment donc un champ de vecteurs discret. Un cycle de flèches engendrerait une comparaison stricte d’une liste avec elle-même par transitivité, d’où **l’acyclicité**.

### Q5.4

#### Solution

Dans le champ restreint à $K$, un simplexe est critique exactement quand son partenaire est hors de $K$.

Posons $C=\sum_{p\geq 0}c_p(K)$ et notons $\varepsilon$ le nombre de simplexes dont le partenaire est $\varnothing$. L’unicité du partenaire de $\varnothing$ donne $\varepsilon\leq1$.

Chaque simplexe critique dont le partenaire est non vide fournit une paire constituée d’un simplexe et d’une partie non vide hors de $K$. Les deux membres sont évasifs, et ces paires sont disjointes. Toute partie évasive appartient à une telle paire. Le nombre $N_{\text{év}}$ de parties évasives vérifie donc

$$
N_{\text{év}}=2(C-\varepsilon)
$$

Par Q4.4, $c_p(K)\geq\beta_p(K)$ pour tout $p$. On en déduit le théorème de Kahn–Saks–Sturtevant.

$$
\boxed{N_{\text{év}}\geq 2\left(\sum_{p\geq0}\beta_p(K)-1\right)}
$$

Si $\sum_{p\geq0}\beta_p(K)\geq 2$, il existe des parties évasives pour tout reconnaisseur. Les deux membres d’une paire évasive donnent les mêmes réponses aux $n-1$ premières questions et exigent des décisions différentes. **Aucun reconnaisseur efficace n’existe alors**, y compris si l’on exige la décision sur l’entrée vide.

D’après Q2.4 et Q3.5, chacun des complexes de la figure 1 possède $\beta_0=1$ et $\beta_1=1$. Les autres nombres de Betti sont nuls. **Aucun des deux complexes de la figure 1 n’admet de reconnaisseur efficace.**

## Bilan

Les nombres de Betti se calculent à partir de deux opérateurs de bord consécutifs. Une contraction préserve ces nombres et les inégalités de Morse les majorent par les effectifs de simplexes critiques. Pour chacun des deux complexes de la figure 1, les seuls nombres de Betti non nuls sont $\beta_0$ et $\beta_1$, tous deux égaux à $1$. Le théorème de Kahn–Saks–Sturtevant impose donc au moins deux parties évasives pour tout reconnaisseur de l'un ou l'autre complexe.
