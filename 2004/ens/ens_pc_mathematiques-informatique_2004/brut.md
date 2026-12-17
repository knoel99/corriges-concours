# ENS PC — Mathématiques-informatique 2004 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de quatre heures des ENS de Paris et de Lyon (PC, groupe I) comporte 23 questions. On veut décider si une partie d’un ensemble de sommets est un simplexe en interrogeant les sommets un à un. Les trois premières parties donnent deux moyens de calculer les nombres de Betti, par des opérations matricielles ou par des contractions. Les deux dernières en déduisent une borne sur le nombre d’entrées qui obligent à poser toutes les questions.

## Partie 1 — Quelques calculs matriciels

### Q1.1

#### Solution

Posons $F=\operatorname{Vect}(v_1,\ldots,v_{k-1})$. Dans le produit scalaire de $v_i$ avec la somme soustraite à $v$, l’orthogonalité ne laisse que le terme d’indice $i$. Pour chaque $i$ de $1$ à $k-1$,

$$
v_i\cdot v'=v_i\cdot v-\frac{v_i\cdot v}{\lVert v_i\rVert^2}\lVert v_i\rVert^2.
$$

Ce produit est nul, donc **$v'$ est orthogonal à $F$**. Comme $v-v'$ appartient à $F$, chacun des deux vecteurs appartient à l’espace engendré par $F$ et l’autre vecteur. Ainsi

$$
\boxed{F+\mathbb R v'=F+\mathbb R v}.
$$

### Q1.2

#### Solution

La colonne $k$ vaut $v_k$ à l’entrée de `GS1`. Notons $w$ sa valeur au début du tour d’indice $j$. La boucle sur les lignes calcule $s=v_j\cdot w$ et $x=\lVert v_j\rVert^2$. Or $w-v_k$ est une combinaison des colonnes d’indices strictement inférieurs à $j$. Elles sont toutes orthogonales à $v_j$, donc $s=v_j\cdot v_k$.

Si $v_j$ est nul, le test de la ligne 6 évite la division par zéro. Sinon, le programme retranche à $w$ le vecteur $(s/x)v_j$. Soit $J$ l’ensemble des indices des colonnes non nulles précédant la colonne $k$. **Seule la colonne $k$ peut être réécrite par `GS1`**, avec pour valeur finale

$$
\boxed{v_k'=v_k-\sum_{j\in J}\frac{v_j\cdot v_k}{\lVert v_j\rVert^2}v_j}.
$$

C’est la projection orthogonale de $v_k$ sur l’orthogonal de l’espace engendré par les colonnes précédentes.

### Q1.3

#### Solution

Après $k$ appels, les $k$ premières colonnes sont deux à deux orthogonales et engendrent le même espace que les $k$ premières colonnes initiales. Les suivantes sont intactes.

La propriété est vraie avant tout appel. Si elle vaut après $k-1$ appels, on applique Q1.1 aux colonnes non nulles déjà traitées et à la colonne $k$. D’après Q1.2, `GS1` effectue exactement cette opération. Omettre les colonnes nulles ne change ni l’espace engendré ni l’orthogonalité. La propriété est donc héréditaire. Pour $k=n$, on obtient **une famille orthogonale qui engendre l’image de la matrice initiale**.

Pour $m,n$ strictement positifs, chaque couple $j<k$ entraîne un parcours de $m$ lignes et, au plus, un second parcours. Chaque ligne demande un nombre borné d’opérations élémentaires. Il y a $n(n-1)/2$ couples et $n$ appels, d’où

$$
\boxed{T_{\mathrm{GS}}(m,n)=O(mn^2)}.
$$

### Q1.4

#### Solution

Soit $r$ le nombre de colonnes non nulles après `GS`. Elles engendrent l’image initiale et sont libres, car le produit scalaire d’une relation de dépendance avec l’une d’elles annule tous les autres termes. Ainsi $r$ est le rang de $A$. Par le théorème du rang,

$$
\boxed{\dim\ker A=n-r}.
$$

Le comptage par lecture des colonnes demande $O(mn)$ opérations. Le coût total reste **$O(mn^2)$**.

### Q1.5

#### Solution

Fixons $y\in\mathbb R^m$. La nullité de $A^t y$ équivaut à celle de $\langle y,Ax\rangle$ pour tout $x\in\mathbb R^n$. Ainsi $\ker A^t$ est l’orthogonal de l’image de $A$. En posant $d=\dim\ker A^t$, on obtient $\operatorname{rg} A=m-d$, puis

$$
\boxed{\dim\ker A=n-m+d}.
$$

On forme $A^t$ en $O(mn)$ opérations. On applique Q1.4 aux $m$ colonnes de longueur $n$ pour obtenir $d$. Le coût total est donc **$O(m^2n)$**.

### Q1.6

#### Solution

On orthogonalise celle des deux matrices qui a le moins de colonnes. Dans les deux cas, le nombre de colonnes non nulles obtenu est le rang de $A$.

```text
DimKer(A, m, n)
    si m = 0 ou n = 0 alors retourner n
    si n ≤ m alors
        B ← A
        h ← m
        l ← n
    sinon
        B ← transposée de A
        h ← n
        l ← m
    GS(B, h, l)
    r ← 0
    pour j de 1 à l faire
        x ← 0
        pour i de 1 à h faire
            x ← x + B[i,j] × B[i,j]
        si x ≠ 0 alors r ← r + 1
    retourner n - r
```

Pour des dimensions positives, la copie éventuelle et le comptage sont absorbés par le coût de `GS`. On obtient

$$
\boxed{T(m,n)=O\bigl(\min(m,n)^2\max(m,n)\bigr)}.
$$

Si une dimension est nulle, le rang est nul et le retour est immédiat.

## Partie 2 — Complexes simpliciaux et homologie

On note $xy$ le simplexe $\{x,y\}$ et de même pour trois sommets. Le chapeau désigne le vecteur de base associé au simplexe. On pose $n_p=\operatorname{card} K_p$ et $r_p=\operatorname{rg}d_p$.

### Q2.1

#### Solution

Écrivons les sommets de $\alpha$ dans l’ordre croissant, à partir de l’indice zéro. Si $i<j$, la suppression de $x_j$ laisse $x_i$ à sa place initiale. Dans l’ordre inverse, la suppression de $x_i$ fait passer $x_j$ à la place $j-1$. Les deux opérations donnent $\alpha\setminus\{x_i,x_j\}$, donc

$$
\boxed{\partial_{p-1}^i\partial_p^j\alpha=\partial_{p-1}^{j-1}\partial_p^i\alpha}.
$$

Pour $p=1$, les deux ensembles obtenus sont vides.

### Q2.2

#### Solution

Pour $p=1$, la composée est nulle par définition de $d_0$. Pour $p\ge 2$, développons $d_{p-1}d_p(\widehat\alpha)$ sur un vecteur de base. Chaque face obtenue en retirant deux sommets $x_i,x_j$ avec $i<j$ intervient exactement deux fois. Par Q2.1, son coefficient total est

$$
(-1)^j(-1)^i+(-1)^i(-1)^{j-1}=0.
$$

L’annulation sur la base et la linéarité donnent, pour tout $p\ge 1$,

$$
\boxed{d_{p-1}\circ d_p=0}.
$$

Tout vecteur de la forme $d_p(x)$ est donc annulé par $d_{p-1}$, soit

$$
\boxed{\operatorname{Im}d_p\subseteq\ker d_{p-1}}.
$$

### Q2.3

#### Solution

Par Q2.2, $B_p$ est un sous-espace de $Z_p$. La définition de $H_p$ donne la décomposition orthogonale $Z_p=B_p\oplus H_p$. Or $\dim B_p=r_{p+1}$ et le théorème du rang donne $\dim Z_p=n_p-r_p$. Par différence,

$$
\boxed{\beta_p=n_p-r_p-r_{p+1}}.
$$

Remplaçons les effectifs par cette expression dans la somme d’Euler. Chaque rang $r_q$ d’indice strictement positif apparaît en degrés $q-1$ et $q$, avec des signes opposés. De plus $r_0$ est nul et les sommes sont finies puisque $V$ est fini. Il vient le théorème d’Euler–Poincaré

$$
\boxed{\chi(K)=\sum_{p\in\mathbb N}(-1)^p\beta_p}.
$$

### Q2.4

#### Solution

À gauche de la figure 1, il y a trois sommets et trois arêtes. L’intérieur du triangle ne fait pas partie du complexe. Pour les sommets dans l’ordre $u,v,w$ et les arêtes dans l’ordre $uv,uw,vw$, on a

$$
[d_1]=\begin{pmatrix}
-1&-1&0\\
1&0&-1\\
0&1&1
\end{pmatrix}.
$$

Les deux premières colonnes sont indépendantes. En retranchant la première de la deuxième, on obtient la troisième. Le rang vaut donc $2$. Comme $d_0$ et $d_2$ sont nuls, Q2.3 donne

$$
\boxed{(\beta_0,\beta_1,\beta_2,\ldots)=(1,1,0,\ldots)}.
$$

Le cycle $\widehat{uv}-\widehat{uw}+\widehat{vw}$ engendre $H_1$. Les trois arêtes compensent les trois sommets dans la somme d’Euler, d’où

$$
\boxed{\chi(K)=0}.
$$

## Partie 3 — Calcul des nombres de Betti

### Q3.1

#### Solution

Dans les bases canoniques orthonormées, pour $x\in C_p$ et $y\in C_{p+1}$, on a

$$
\langle x,d_{p+1}y\rangle=\langle d_{p+1}^t x,y\rangle.
$$

L’annulation pour tout $y$ équivaut à $d_{p+1}^t x=0$. Pour que $x$ appartienne à $H_p$, il faut et il suffit qu’il vérifie cette condition d’orthogonalité aux bords et qu’il soit un cycle, donc que $d_p x=0$. En superposant les deux matrices, il vient

$$
\boxed{H_p=\ker\begin{pmatrix}d_{p+1}^t\\d_p\end{pmatrix}}.
$$

### Q3.2

#### Solution

Convenons que $c[q]$ vaut zéro hors de l’intervalle des degrés représentés. Posons $r=c[p-1]$, $t=c[p]$ et $s=c[p+1]$. La matrice $A$ de Q3.1 a $m=r+s$ lignes et $t$ colonnes.

Pour le bloc supérieur, le simplexe de degré $p+1$ donne la ligne et sa face donne la colonne. Dans le bloc inférieur, le simplexe de degré $p$ donne la colonne et sa face donne la ligne, décalée de $s$. Le signe alterne à chaque retrait. Les faces directes d’un même simplexe étant distinctes, aucune écriture de signe n’écrase la précédente.

```text
Betti(n, c, face, p)
    si p > n alors retourner 0
    t ← c[p]
    si t = 0 alors retourner 0
    r ← 0
    s ← 0
    si p > 0 alors r ← c[p - 1]
    si p < n alors s ← c[p + 1]
    m ← r + s
    si m = 0 alors retourner t

    créer A à m lignes et t colonnes
    pour i de 1 à m faire
        pour j de 1 à t faire
            A[i,j] ← 0

    pour j de 1 à s faire
        signe ← 1
        pour i de 0 à p + 1 faire
            A[j,face[p + 1,j,i]] ← signe
            signe ← -signe

    si p > 0 alors
        pour j de 1 à t faire
            signe ← 1
            pour i de 0 à p faire
                A[s + face[p,j,i],j] ← signe
                signe ← -signe

    retourner DimKer(A, m, t)
```

Si le domaine est nul, le résultat vaut zéro. En l’absence de lignes, le noyau est tout le domaine. Dans les autres cas, Q1.6 et Q3.1 justifient le retour de **$\dim H_p$, soit $\beta_p$**.

La mise à zéro coûte $O(mt)$. Le bloc supérieur reçoit au plus $st$ coefficients non nuls et le bloc inférieur au plus $rt$. La construction coûte donc $O(mt)$ pour des dimensions positives. Le calcul du noyau domine et, en incluant les retours immédiats, on obtient

$$
\boxed{T=O\bigl(1+mt\min(m,t)\bigr)}.
$$

### Q3.3

#### Solution

Soit $p=\dim\gamma$. On suppose que toutes les faces propres non vides de $\gamma$ appartiennent à $K$. Au passage à $K'$, seul $n_p$ augmente d’une unité. La matrice de $d_p$ gagne la colonne $b=d'_p(\widehat\gamma)$. Celle de $d_{p+1}$ gagne une ligne nulle, car aucun ancien simplexe ne peut avoir pour face $\gamma$. Tous les autres opérateurs sont inchangés.

**Si $b\in\operatorname{Im}d_p$**, le rang ne change pas. Prenons $u\in C_p(K)$ tel que $d_pu=b$. La chaîne $\widehat\gamma-u$ est un cycle de degré $p$. Son coefficient en $\widehat\gamma$ vaut un, alors que tout bord a un coefficient nul à cette place. Par Q2.3,

$$
\boxed{\beta'_p=\beta_p+1}.
$$

Tous les autres nombres de Betti restent inchangés.

**Si $b\notin\operatorname{Im}d_p$**, on a nécessairement $p\ge 1$ puisque $d'_0$ est nul. Le rang $r_p$ augmente d’une unité, ce qui compense l’augmentation de $n_p$ dans $\beta'_p$. En degré $p-1$, on obtient

$$
\boxed{\beta'_{p-1}=\beta_{p-1}-1}.
$$

Là encore, tous les autres nombres de Betti sont conservés.

### Q3.4

#### Solution

Posons $p=\dim\alpha$ et $L=K\cup\{\alpha\}$. Les faces propres non vides de $\alpha$ sont dans $K'$, et aucune n’a été retirée pour former $K$. Ainsi **$L$ est un complexe**. L’ensemble $K\cup\{\beta\}$ contient $\beta$ sans sa face $\alpha$. **Cet ensemble n’est donc pas un complexe.**

Dans $K'$, la face directe $\alpha$ apparaît une seule fois dans le bord de $\beta$. Pour un signe $\varepsilon\in\{-1,1\}$ et une chaîne $u\in C_p(K)$, on a donc

$$
d'_{p+1}(\widehat\beta)=\varepsilon\widehat\alpha+u.
$$

Appliquons $d'_p$. Le bord d’un bord étant nul, il vient

$$
d'_p(\widehat\alpha)=-\varepsilon d_p(u).
$$

Ce vecteur appartient à l’image de $d_p$ sur $K$. Ainsi **$\alpha$ crée un cycle dans $K$**.

Les simplexes de dimension $p+1$ de $L$ étaient tous dans $K$. Toute chaîne de l’image du bord de degré $p+1$ de $L$ a donc un coefficient nul en $\widehat\alpha$. Le bord de $\beta$ a pour coefficient $\varepsilon$ à cette place. Il est donc extérieur à cette image et **$\beta$ ne crée pas de cycle dans $L$**.

Par Q3.3, le passage de $K$ à $L$ augmente uniquement le nombre de Betti de degré $p$, d’une unité. Le passage de $L$ à $K'$ le diminue d’autant, sans autre changement. Ainsi

$$
\boxed{\beta_q(K)=\beta_q(K')\text{ pour tout degré }q}.
$$

### Q3.5

#### Solution

L’égalité de Q3.4 se conserve à chaque contraction et à chaque opération inverse. Par transitivité, **deux complexes simplement homotopes ont les mêmes nombres de Betti**.

À droite de la figure 1, on peut effectuer les retraits suivants dans l’ordre du tableau.

| Étape | Face retirée | Simplexe retiré avec elle |
|---|---|---|
| 1 | $ef$ | $def$ |
| 2 | $bd$ | $bcd$ |
| 3 | $a$ | $ab$ |
| 4 | $g$ | $eg$ |
| 5 | $f$ | $df$ |
| 6 | $b$ | $bc$ |

Les deux premières arêtes n’appartiennent chacune qu’au triangle indiqué. Les sommets retirés ensuite n’appartiennent, au moment de leur retrait, qu’à l’arête indiquée. Chaque ligne est donc une contraction licite. Il reste le contour $cd,ce,de$ sur les trois sommets $c,d,e$. Par Q2.4,

$$
\boxed{(\beta_0,\beta_1,\beta_2,\ldots)=(1,1,0,\ldots)}.
$$

Le complexe initial compte sept sommets, neuf arêtes et deux triangles. La somme alternée $7-9+2$ donne directement

$$
\boxed{\chi(K)=0}.
$$

## Partie 4 — Champs de vecteurs discrets

Le champ apparie une face directe avec un simplexe qui la contient. La flèche d’une paire monte de la face vers le simplexe. Toute autre incidence directe donne une flèche descendante. Un sous-complexe normal contient le partenaire de chacun de ses simplexes appariés.

### Q4.1

#### Solution

La normalité de $K'$ entraîne **$\beta\in K'$**. Comme $\alpha=\alpha_{\max}(K')$ est de dimension maximale $m$, son partenaire ne peut être de dimension $m+1$. On a donc **$\beta\triangleright\alpha$** et $\dim\beta=m-1$.

Supposons qu’un autre simplexe $\gamma$ de $K'$ contienne strictement $\beta$. Il serait lui aussi de dimension $m$. La face $\beta$ est déjà appariée avec $\alpha$. Il y aurait donc une flèche descendante de $\gamma$ vers $\beta$, puis une flèche montante vers $\alpha$. Ce chemin issu d’un simplexe de dimension maximale contredirait le choix de $\alpha$.

Ainsi $\alpha$ est le seul simplexe de $K'$ contenant strictement $\beta$. Aucun simplexe conservé ne perd de face et aucune paire n’est scindée. **$K'\setminus\{\alpha,\beta\}$ est un sous-complexe normal de $K$.**

### Q4.2

#### Solution

Aucun simplexe de $K'$ ne contient strictement $\alpha$, par maximalité de sa dimension. Son retrait préserve donc la fermeture par faces non vides. Comme $\alpha$ est critique, il n’a aucun partenaire. Toutes les paires de $K'$ subsistent et **$K'\setminus\{\alpha\}$ est un sous-complexe normal de $K$**.

### Q4.3

#### Solution

Notons $c_p(K')$ le nombre de simplexes critiques de dimension $p$ dans $K'$. Tant que le sous-complexe courant est non vide, choisissons son $\alpha_{\max}$ et retirons sa paire par Q4.1 ou ce seul simplexe par Q4.2. Le cardinal décroît strictement et tous les sous-complexes restent normaux. Aucune paire n’étant scindée, les simplexes qui restent conservent leur statut critique ou apparié. On aboutit au complexe vide.

Reparcourons les étapes en sens inverse. Les réinsertions de paires laissent les nombres de Betti inchangés par Q3.4. Pour les réinsertions de simplexes critiques, distinguons les deux cas de Q3.3. Notons

- $b_p$ le nombre de réinsertions qui augmentent $\beta_p$,
- $a_p$ le nombre de réinsertions qui diminuent $\beta_p$.

On pose $a_{-1}=0$. Le complexe vide a tous ses nombres de Betti nuls. À l’arrivée,

$$
\beta_p(K')=b_p-a_p.
$$

Chaque simplexe critique de dimension $p$ a été réinséré seul une fois. Cet ajout a augmenté $\beta_p$ ou, si $p$ est positif, diminué $\beta_{p-1}$. Un sommet ajouté seul relève toujours du premier cas. Ainsi

$$
c_p(K')=b_p+a_{p-1}.
$$

Par soustraction,

$$
c_p(K')-\beta_p(K')=a_{p-1}+a_p.
$$

Dans la somme alternée arrêtée à $m$, il reste seulement $a_m$, qui est positif ou nul. Pour tout entier naturel $m$, posons $I_m=\{0,\ldots,m\}$. On obtient les **inégalités de Morse**

$$
\boxed{\sum_{p\in I_m}(-1)^{m-p}c_p(K')\ge \sum_{p\in I_m}(-1)^{m-p}\beta_p(K')}.
$$

Enfin, dans la somme d’Euler, les deux simplexes d’une même paire ont des dimensions consécutives et leurs contributions s’annulent. Par normalité, tous les simplexes non critiques sont ainsi comptés par paires. Il reste l’**égalité de Morse**

$$
\boxed{\chi(K')=\sum_{p\in\mathbb N}(-1)^p c_p(K')}.
$$

### Q4.4

#### Solution

Prenons $K'=K$, qui est normal. Notons $D_m$ la différence entre les deux membres de l’inégalité de Q4.3, avec $D_{-1}=0$. En ajoutant deux différences consécutives, tous les termes de degré strictement inférieur à $p$ disparaissent. Ainsi

$$
c_p(K)-\beta_p(K)=D_p+D_{p-1}.
$$

Les deux termes de droite étant positifs ou nuls, pour tout $p\in\mathbb N$ on a

$$
\boxed{c_p(K)\ge\beta_p(K)}.
$$

## Partie 5 — Évasivité

On note $\sigma_\alpha$ la permutation des indices des sommets interrogés pour l’entrée $\alpha$. On mémorise les réponses pour éviter les répétitions. En cas d’arrêt anticipé, on complète fictivement la liste par les sommets non interrogés dans leur ordre initial. Ces choix respectent la propriété (‡) de l’énoncé.

### Q5.1

#### Solution

Si deux parties diffèrent par un seul sommet $x$, appliquons (‡) à celle qui contient $x$. Leurs permutations coïncident jusqu’au rang de $x$ inclus. Ce rang est donc le même pour les deux parties.

Posons $x_\alpha=v_{\sigma_\alpha(n)}$ et introduisons la notation de Q5.3,

$$
\breve{\alpha}=\alpha\mathbin{\Delta}\{x_\alpha\}.
$$

Le sommet $x_\alpha$ est interrogé en dernier pour $\alpha$, donc aussi pour $\breve{\alpha}$. Les deux permutations coïncident entièrement. La plus grande des deux parties contient leur dernier sommet et la plus petite s’obtient en le supprimant. Elles sont donc appariées.

Réciproquement, si $\alpha\bowtie\beta$, le sommet qui les distingue est le dernier pour la plus grande d’entre elles, donc aussi pour $\alpha$. **L’unique partenaire de $\alpha$ est ainsi $\breve{\alpha}$**, et l’opération est une involution sur toutes les parties de $V$.

### Q5.2

#### Solution

Complétons chaque suite finie par une infinité de symboles $+\infty$, supérieurs à tout entier. Pour deux suites distinctes, la relation $\prec$ compare leurs prolongements au premier indice où ils diffèrent. Si l’une est un préfixe strict de l’autre, la plus courte présente alors $+\infty$ face à un entier. C’est donc le prolongement strict qui précède son préfixe. Dans les autres cas de suites distinctes, on compare deux entiers.

Aucune suite ne diffère d’elle-même, d’où l’irréflexivité. Supposons $u\prec v$ et $v\prec w$. Notons $j$ et $k$ les premiers indices de différence respectifs. Avant le plus petit de ces indices, les trois suites prolongées coïncident.

- Si $j<k$, on a $u_j<v_j$ et $v_j=w_j$.
- Si $k<j$, on a $u_k=v_k$ et $v_k<w_k$.
- Si $j=k$, les deux comparaisons à cet indice sont strictes.

Dans chaque cas, le premier terme qui distingue $u$ de $w$ est plus petit dans $u$. Ainsi $u\prec w$, ce qui établit la transitivité. **La relation $\prec$ est un ordre strict.**

### Q5.3

#### Solution

Notons $L(\gamma)$ la suite $\llbracket\gamma\rrbracket$ des rangs des réponses positives pour $\gamma$. D’après Q5.1, remplacer $\gamma$ par $\breve{\gamma}$ conserve l’ordre des sommets interrogés et inverse seulement la dernière réponse.

Considérons une flèche $\beta\to\alpha$.

**Flèche montante.** On a $\beta\triangleright\alpha$. Par Q5.1, $\breve{\beta}=\alpha$ et $\breve{\alpha}=\beta$. La liste $L(\alpha)$ prolonge $L(\beta)$ par le terme $n$. D’après Q5.2, un prolongement strict précède son préfixe.

**Flèche descendante.** On retire de $\beta$ le sommet interrogé à un certain rang $k$ pour former $\alpha$. Ce rang est strictement inférieur à $n$, sans quoi la paire serait orientée de $\alpha$ vers $\beta$. D’après (‡), les questions coïncident jusqu’à $k$ inclus. Les réponses sont identiques avant $k$. À ce rang, la réponse est positive pour $\beta$ et négative pour $\alpha$.

Ces premières réponses sont conservées quand on inverse la dernière. Après le préfixe commun, le terme suivant de $L(\breve{\beta})$ est donc $k$. À cet endroit, $L(\breve{\alpha})$ s’arrête ou présente un terme strictement plus grand.

Dans les deux cas, on a bien

$$
\boxed{\llbracket\breve{\beta}\rrbracket\prec\llbracket\breve{\alpha}\rrbracket}.
$$

Les paires dont les deux membres appartiennent à $K$ sont disjointes par Q5.1. Chacune relie une face directe au simplexe obtenu en lui ajoutant le dernier sommet interrogé. Elles définissent un champ de vecteurs discret. Un cycle de flèches donnerait par transitivité une liste strictement antérieure à elle-même. **Le champ restreint à $K$ est donc acyclique.**

### Q5.4

#### Solution

Dans le champ de Q5.3, les simplexes critiques sont exactement ceux dont le partenaire dans l’ensemble des parties de $V$ est extérieur à $K$. Soit $C$ leur nombre total et $\varepsilon$ le nombre de ceux dont le partenaire est vide. Par Q5.1, $\varepsilon$ vaut zéro ou un.

Chacun des $C-\varepsilon$ autres simplexes critiques fournit deux parties évasives, à savoir le simplexe lui-même et son partenaire non vide hors de $K$. Les paires sont disjointes et toute partie évasive appartient à l’une d’elles par définition. Le nombre de parties évasives vérifie donc

$$
N_{\text{év}}=2(C-\varepsilon).
$$

Comme $C$ est la somme des $c_p(K)$, les inégalités faibles de Q4.4 donnent

$$
C\ge\sum_{p\in\mathbb N}\beta_p(K).
$$

On peut perdre au plus une paire du fait de l’ensemble vide. Il vient le **théorème de Kahn–Saks–Sturtevant**

$$
\boxed{N_{\text{év}}\ge 2\left(\sum_{p\in\mathbb N}\beta_p(K)-1\right)}.
$$

Dès que la somme des nombres de Betti vaut au moins $2$, il existe une paire évasive pour tout reconnaisseur. Ses deux entrées non vides ont les mêmes réponses aux $n-1$ premières questions et exigent des décisions opposées. Il faut poser la dernière question. **Aucun reconnaisseur efficace n’existe dans ce cas.**

D’après Q2.4 et Q3.5, la somme vaut $2$ pour chacun des complexes de la figure 1. **Ni le complexe de gauche ni celui de droite n’admet de reconnaisseur efficace.** Dans le pire cas, les trois sommets à gauche et les sept sommets à droite doivent tous être interrogés.

## Bilan

La dimension du noyau de la matrice de Q3.1 est le nombre de Betti cherché. Les contractions de Q3.4 permettent de réduire le calcul à un complexe plus petit. Pour chacun des deux exemples, seuls $\beta_0$ et $\beta_1$ sont non nuls et valent un. Leurs contributions se compensent dans la caractéristique d’Euler et s’ajoutent dans la borne de Q5.4. Tout reconnaisseur rencontre donc au moins deux entrées évasives, même s’il adapte l’ordre des questions aux réponses.
