# BCE ECS — Mathématiques S (ESSEC-HEC) 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/04fc27c608ae08c98d3557b4e841d2c6dd1eaff0#diff-6cbe3cca2642afcedf680b151291eadbcdb2560f105ae54d6c4d0bb8256d91db) |

## Présentation du sujet

**Identification.** Épreuve de Mathématiques de la Banque Commune d'Épreuves (BCE), filière ECS,
session 2022, épreuve « Mathématiques S » pour ESSEC-HEC. Le code sujet imprimé en couverture est
**282** (référence Imprimerie Nationale « 22 1124 – D'après documents fournis »).

L’épreuve du 5 mai 2022 dure **4 h, sans calculatrice ni document**. Les neuf pages numérotées du sujet comportent **60 questions**.

Un vecteur $e$ peut-il engendrer tout l’espace par ses images successives sous l’action de $u$ ? Cette question relie les trois parties du problème.

- **Q1 à Q25.** Les premières questions portent sur les familles libres et les sous-espaces stables. On en déduit un critère de diagonalisation que l’on teste ensuite en Scilab.
- **Q26 à Q41.** On étudie le cas diagonalisable puis le cas nilpotent. L’exemple sur les polynômes fait intervenir les intégrales impropres et la dérivation.
- **Q42 à Q60.** La construction d’un supplémentaire stable permet de décomposer un endomorphisme quelconque en blocs cycliques. On applique cette décomposition aux matrices nilpotentes puis à la transposition.

**Gestion du temps.** Les questions de dimension du début sont courtes. On peut viser 1 h 30 pour la partie I, 1 h pour la partie II et 1 h 20 pour la partie III, puis garder 10 minutes pour contrôler les indices et les changements de base. Les questions 22 à 25 peuvent être abordées indépendamment du calcul de pgcd.

## Partie I — Premières propriétés

La première dépendance entre les itérés d’un vecteur fournit à la fois une base et une relation polynomiale. Pour suivre les questions 8 à 13, garder sous les yeux la dernière colonne de la matrice obtenue en Q8.

## Section A — Étude des sous-espaces $E_u(e)$

On travaille sur $\mathbb K=\mathbb R$ ou $\mathbb C$. Pour $e\ne 0$, on note
$\mathcal B(e,k)=(e,u(e),\ldots,u^{k-1}(e))$ et $E_u(e)$ le sous-espace engendré par $\mathcal B(e,n)$.

### Q1

> [!INDICATION]
> Comparer le nombre de vecteurs à la dimension de l’espace.

#### Solution

La famille $\mathcal B(e,n+1)$ compte $n+1$ vecteurs dans un espace de dimension $n$. Elle est donc **liée**.

### Q2

> [!INDICATION]
> Chercher une taille possible, puis une borne valable pour toutes les familles libres.

#### Solution

Comme $e\ne 0$, la famille $(e)$ est libre. Les entiers $k$ pour lesquels $\mathcal B(e,k)$ est libre forment donc une partie non vide de $\{1,\ldots,n\}$ par Q1. Cette partie finie admet **un maximum $d(e)$**.

### Q3

> [!INDICATION]
> Dans la première famille liée, isoler le dernier vecteur.

> [!INDICATION]
> Examiner l’image de chacun des générateurs de l’espace engendré par les vecteurs précédents.

#### Solution

Posons $d=d(e)$. Dans une relation non triviale entre les vecteurs de $\mathcal B(e,d+1)$, le coefficient de $u^d(e)$ est non nul, puisque $\mathcal B(e,d)$ est libre. On obtient donc des scalaires $a_i$ tels que

$$
u^d(e)=\sum_{i=0}^{d-1}a_i u^i(e).
$$

Soit $H$ l’espace engendré par $\mathcal B(e,d)$. L’image de chacun des $d-1$ premiers vecteurs est le suivant, et celle du dernier appartient à $H$ par la relation précédente. Ainsi $u(H)\subset H$.
À partir de $u^d(e)\in H$, une récurrence donne $u^k(e)\in H$ pour tout $k\ge d$.

Comme $d\le n$, on a $H\subset E_u(e)$, et l’inclusion inverse résulte de ce qui précède. La famille libre $\mathcal B(e,d)$ est donc **une base de $E_u(e)$**. En particulier,

$$
\boxed{\dim E_u(e)=d(e).}
$$

> [!METHODE]
> Dès qu’un itéré est combinaison des précédents, le sous-espace qu’ils engendrent est stable. On peut arrêter la recherche d’une base à la première dépendance.

### Q4

> [!INDICATION]
> Pour l’inclusion demandée, partir de $e\in F$ et itérer la stabilité.

#### Solution

La stabilité de $H$ établie en Q3 donne celle de $E_u(e)$.
Si un sous-espace $F$ stable par $u$ contient $e$, il contient par récurrence tous les itérés de ce vecteur et leurs combinaisons linéaires. Ainsi **$E_u(e)$ est le plus petit sous-espace stable par $u$ contenant $e$**.

### Q5

> [!INDICATION]
> Traduire la colinéarité des deux premiers vecteurs de la famille.

#### Solution

Comme $e\ne 0$, être vecteur propre de $u$ équivaut à avoir $u(e)\in\operatorname{Vect}(e)$. La première famille liée est alors, et alors seulement, $\mathcal B(e,2)$. La condition est donc **$d(e)=1$**.

### Q6

> [!INDICATION]
> Appliquer Q5 aux vecteurs d’une base.

> [!INDICATION]
> Comparer ensuite les images d’une somme de deux de ces vecteurs.

#### Solution

Si $u$ est une homothétie, tout vecteur non nul est propre, donc vérifie $d(e)=1$ par Q5.

Réciproquement, sous cette condition, choisissons une base $(b_1,\ldots,b_n)$. Par Q5, $u(b_i)=\lambda_i b_i$. Pour $i\ne j$, le vecteur $b_i+b_j$ est aussi propre, de valeur propre $\mu$. Par linéarité,

$$
\lambda_i b_i+\lambda_j b_j=\mu(b_i+b_j).
$$

La liberté de $(b_i,b_j)$ impose $\lambda_i=\lambda_j=\mu$. Les $\lambda_i$ sont donc tous égaux et **$u=\lambda_1\operatorname{id}_E$**.

> [!PIEGE]
> Les vecteurs d’une base peuvent tous être propres sans que l’endomorphisme soit une homothétie. Ce sont leurs sommes qui permettent de comparer les valeurs propres.

### Q7

> [!INDICATION]
> Quand un sous-espace de $E$ a-t-il la même dimension que $E$ ?

#### Solution

Par Q3, $E_u(e)=E$ équivaut à $d(e)=n$. Comme $E_u(0)=\{0\}$, **$u$ est cyclique si et seulement s’il existe $e\ne 0$ tel que $d(e)=n$**.

## Section B — Premières propriétés des endomorphismes cycliques

On suppose désormais dans cette section que $E=E_u(e)$.

### Q8

> [!INDICATION]
> Lire les colonnes d’une matrice comme les coordonnées des images des vecteurs de base.

#### Solution

Notons $e_j=u^j(e)$ pour $0\le j<n$. Par Q7 et Q3, ces vecteurs forment une base. Pour $j<n-1$, on a $u(e_j)=e_{j+1}$. Enfin, $u(e_{n-1})=\sum_{i=0}^{n-1}a_i e_i$ par Q3.

Les $n-1$ premières colonnes de $A$ ont donc un $1$ juste sous la diagonale et des zéros ailleurs. La dernière est $(a_0,\ldots,a_{n-1})^{\mathsf T}$. C’est **une matrice de Frobenius**.

### Q9

> [!INDICATION]
> Écrire $P_A(u)(e)$ à partir de la dernière colonne.

> [!INDICATION]
> Pour passer aux autres vecteurs, regarder comment chaque puissance de $u$ se compose avec $u^k$.

#### Solution

Par Q8, pour $P_A(X)=X^n-\sum_{i=0}^{n-1}a_i X^i$,

$$
\begin{aligned}
P_A(u)(e)&=u^n(e)-\sum_{i=0}^{n-1}a_i u^i(e)\\
&=0.
\end{aligned}
$$

Chaque puissance de $u$ commute avec $u^k$, donc $P_A(u)$ aussi. Pour $1\le k\le n-1$,

$$
\begin{aligned}
P_A(u)(u^k(e))&=u^k(P_A(u)(e))\\
&=0.
\end{aligned}
$$

Cet endomorphisme s’annule sur une base. Ainsi **$P_A(u)=0$**.

> [!PIEGE]
> L’égalité $P_A(u)(e)=0$ ne concerne a priori qu’un vecteur. La commutation et la cyclicité expliquent pourquoi elle s’étend à tout l’espace.

### Q10

> [!INDICATION]
> Évaluer une relation entre endomorphismes sur un vecteur bien choisi.

#### Solution

Supposons $\sum_{k=0}^{n-1}c_k u^k=0$. En appliquant cette égalité à $e$, on obtient $\sum_{k=0}^{n-1}c_k e_k=0$. Tous les $c_k$ sont nuls puisque les $e_k$ forment une base. La famille **$(\operatorname{id}_E,u,\ldots,u^{n-1})$ est libre**.

### Q11

> [!INDICATION]
> Que donnerait un annulateur de degré inférieur à $n$ dans Q10 ?

#### Solution

Un polynôme non nul de degré inférieur à $n$ annulant $u$ fournirait une relation non triviale entre les endomorphismes de Q10. Or $P_A$ est unitaire de degré $n$ et annule $u$ par Q9. Il est donc **de degré minimal parmi les annulateurs non nuls**.

### Q12

> [!INDICATION]
> Pour la réciproque, extraire le facteur $X-\lambda$ et appliquer le quotient en $u$ au vecteur cyclique.

> [!INDICATION]
> Pour la dimension, examiner les $n-1$ premières colonnes de $A-\lambda I_n$ en supprimant leur première ligne.

#### Solution

Si $u(x)=\lambda x$ avec $x\ne 0$, alors $P_A(u)(x)=P_A(\lambda)x$. Par Q9, on en déduit $P_A(\lambda)=0$.

Réciproquement, si $P_A(\lambda)=0$, écrivons $P_A=(X-\lambda)Q$. Le vecteur $y=Q(u)(e)$ est non nul, car $Q$ est unitaire de degré $n-1$ et $\mathcal B(e,n)$ est libre. Or

$$
\begin{aligned}
(u-\lambda\operatorname{id}_E)(y)&=P_A(u)(e)\\
&=0.
\end{aligned}
$$

Ainsi **les valeurs propres de $u$ sont exactement les racines de $P_A$ dans $\mathbb K$**.

Dans les lignes $2$ à $n$, les $n-1$ premières colonnes de $A-\lambda I_n$ forment une matrice triangulaire supérieure à diagonale égale à $1$. Elles sont donc libres. Pour une valeur propre, le noyau est non nul et le rang vaut exactement $n-1$. Par le théorème du rang,

$$
\boxed{\dim\ker(u-\lambda\operatorname{id}_E)=1.}
$$

> [!METHODE]
> La factorisation fournit un vecteur propre explicite. Pour prouver qu’il est non nul, il suffit de lire le coefficient de $u^{n-1}(e)$ dans $Q(u)(e)$.

### Q13

> [!INDICATION]
> Additionner les dimensions des sous-espaces propres trouvées en Q12.

#### Solution

Les sous-espaces propres sont en somme directe. Par Q12, la dimension de leur somme est le nombre de racines distinctes de $P_A$ dans $\mathbb K$. La diagonalisabilité équivaut à ce que cette dimension vaille $n$. Comme $\deg P_A=n$, il faut et il suffit que **$P_A$ soit scindé à racines simples sur $\mathbb K$**.

> [!PIEGE]
> Le critère fait intervenir la cyclicité. Par exemple, l’identité en dimension deux est diagonalisable et n’a qu’une valeur propre.

## Section C — Un premier exemple

### Q14

> [!INDICATION]
> Comparer les coefficients de $F$ de part et d’autre de la diagonale.

#### Solution

La matrice $F$ est réelle et symétrique. Elle est donc diagonalisable dans une base orthonormée de $\mathbb R^3$. En particulier, **$f$ est diagonalisable sur $\mathbb R$**.

### Q15

> [!INDICATION]
> Imposer la première coordonnée dès l’écriture du système propre.

> [!INDICATION]
> Traiter séparément le cas où la valeur propre est nulle avant toute division.

#### Solution

Avec $V=(1,y,z)$, l’équation $f(V)=\lambda V$ s’écrit

$$
\begin{cases}
z=\lambda,\\
-z=\lambda y,\\
1-y-z=\lambda z.
\end{cases}
$$

Si $\lambda=0$, on obtient $z=0$ et $y=1$. Sinon, $y=-1$ et la dernière équation donne $(\lambda+2)(\lambda-1)=0$. On trouve, par ordre croissant,

$$
\begin{aligned}
V_1&=(1,-1,-2),\\
V_2&=(1,1,0),\\
V_3&=(1,-1,1).
\end{aligned}
$$

Ces trois vecteurs propres associés à des valeurs propres distinctes forment **la base demandée**, avec $(\lambda_1,\lambda_2,\lambda_3)=(-2,0,1)$.

### Q16

> [!INDICATION]
> Écrire une relation entre $V,f(V),f^2(V)$ sous la forme $Q(f)(V)=0$.

> [!INDICATION]
> Lire ses trois coordonnées dans la base de Q15.

#### Solution

On a $V=V_1+V_2+V_3$. Si un polynôme $Q$ de degré au plus deux vérifie $Q(f)(V)=0$, alors

$$
Q(-2)V_1+Q(0)V_2+Q(1)V_3=0.
$$

Par liberté, $Q$ s’annule en trois points distincts. Il est donc nul. Cela prouve la liberté de $(V,f(V),f^2(V))$. Ainsi **$d(V)=3$ et $f$ est cyclique** par Q7.

> [!METHODE]
> Dans une base propre, appliquer $Q(f)$ multiplie chaque coordonnée par la valeur de $Q$ au point correspondant. Ici, aucune coordonnée de $V$ dans cette base n’est nulle. La même idée servira en Q29.

### Q17

> [!INDICATION]
> Calculer le carré de $G$, puis examiner si une relation de degré un est possible.

#### Solution

Le produit matriciel donne

$$
\begin{aligned}
G^2&=\begin{pmatrix}2&-2&0\\-2&2&0\\0&0&4\end{pmatrix}\\
&=2G.
\end{aligned}
$$

Ainsi **$X(X-2)$** annule $g$. Aucun polynôme constant non nul ne l’annule et un annulateur de degré un ferait de $G$ une matrice scalaire, alors que son coefficient en position $(1,2)$ vaut $-1$.
Le degré minimal est donc $2$. D’après Q11, il vaudrait $3$ si $g$ était cyclique. **$g$ n’est pas cyclique.**

### Q18

> [!INDICATION]
> Calculer l’action de $G$ sur un triplet, puis substituer les vecteurs de Q15.

#### Solution

On a $g(x,y,z)=(x-y,y-x,2z)$. En particulier,

$$
\begin{aligned}
g(V_1)&=2V_1,\\
g(V_2)&=0,\\
g(V_3)&=2V_3.
\end{aligned}
$$

La base de Q15 est donc **une base propre commune à $f$ et $g$**.

## Section D — Avec Scilab

### Q19

> [!INDICATION]
> Considérer les degrés possibles, puis ajuster le coefficient dominant.

#### Solution

Le polynôme $1$ divise $P$ et $Q$. Les degrés de leurs diviseurs communs forment donc une partie non vide de $\{0,\ldots,\min(\deg P,\deg Q)\}$. Elle admet un maximum, atteint par un diviseur commun $D$.
Si $c$ est son coefficient dominant, **$\Delta=D/c$** reste un diviseur commun de même degré et est unitaire. C’est un pgcd au sens du sujet.

### Q20

> [!INDICATION]
> Factoriser $P$ au voisinage d’une racine et dériver le produit.

> [!INDICATION]
> Pour obtenir un diviseur réel à partir d’une racine non réelle, penser à la conjugaison.

#### Solution

Pour une racine complexe $z$ de multiplicité $r$, écrivons $P=(X-z)^r H$ avec $H(z)\ne 0$. Alors

$$
P'=(X-z)^{r-1}\bigl(rH+(X-z)H'\bigr).
$$

Le facteur entre parenthèses vaut $rH(z)\ne 0$ en $z$. Ainsi $P'(z)=0$ équivaut à $r\ge 2$.

Si $z$ est une racine multiple réelle, $X-z$ divise $P$ et $P'$. Si elle est non réelle, $\bar z$ est aussi racine des deux polynômes, car leurs coefficients sont réels. Le produit $(X-z)(X-\bar z)$ est alors un diviseur commun réel de degré deux. Dans les deux cas, un pgcd est de degré au moins un.

Réciproquement, un pgcd non constant admet une racine complexe par le théorème de d’Alembert-Gauss. Commune à $P$ et $P'$, cette racine est multiple pour $P$. On a donc **l’équivalence demandée**.

> [!PIEGE]
> Un diviseur commun de degré positif doit ici appartenir à $\mathbb R[X]$. Si $z$ n’est pas réel, le facteur $X-z$ seul ne convient pas.

### Q21

> [!INDICATION]
> Traduire la condition de Q20 en un test sur un degré.

> [!INDICATION]
> Bien distinguer les coefficients du polynôme des entrées de la dernière colonne de la matrice.

#### Solution

Pour un polynôme non constant, on teste si le pgcd est constant. On peut aussi traiter à part les constantes non nulles, qui n’ont aucune racine.

```scilab
function b = racSimp(c)
    p = poly(c,'x','c');
    if degree(p) <= 0 then
        b = (sum(abs(c)) <> 0);
    else
        d = bezout(p,derivat(p));
        b = (degree(d) == 0);
    end
endfunction
```

Une matrice de Frobenius est cyclique, car les $n$ premiers itérés du premier vecteur canonique forment la base canonique. Si `a` est sa dernière colonne transposée, les coefficients de $P_A$ dans l’ordre croissant des degrés sont $(-a_0,\ldots,-a_{n-1},1)$.

Par Q13 et Q20, **`racSimp([-a,1])` teste la diagonalisabilité sur $\mathbb C$**. Sur $\mathbb R$, il faut en outre que toutes les racines soient réelles. Par exemple, $X^2+1$ a deux racines simples mais aucune racine réelle.

> [!METHODE]
> Pour la dernière colonne $(-1,0)^{\mathsf T}$, essayer `racSimp([1,0,1])`. Le test porte sur la multiplicité des racines, y compris celles qui ne sont pas réelles.

### Q22

> [!INDICATION]
> Sur quels intervalles ouverts le théorème des valeurs intermédiaires fournit-il une racine ?

#### Solution

Le polynôme $P$ est continu et prend des valeurs de signes opposés en $x_k$ et $x_{k+1}$. Il s’annule donc dans $]x_k,x_{k+1}[$ pour $1\le k\le n$. Ces intervalles sont disjoints.
On obtient au moins $n$ racines réelles distinctes, donc **exactement $n$**, toutes simples, puisque $\deg P=n$.

### Q23

> [!INDICATION]
> Distinguer les racines de module au plus un des autres.

> [!INDICATION]
> Dans le second cas, majorer toutes les puissances du membre de droite par une même puissance.

#### Solution

Si $|z|\le 1$, la borne est immédiate. Sinon, $P(z)=0$ et l’inégalité triangulaire donnent

$$
\begin{aligned}
|z|^n&=\left|\sum_{k=0}^{n-1}a_k z^k\right|\\
&\le\sum_{k=0}^{n-1}|a_k|\,|z|^k\\
&\le |z|^{n-1}\sum_{k=0}^{n-1}|a_k|.
\end{aligned}
$$

En divisant par $|z|^{n-1}>0$ et en regroupant les deux cas, on obtient

$$
\boxed{|z|\le \max\left(1,\sum_{k=0}^{n-1}|a_k|\right).}
$$

### Q24

> [!INDICATION]
> Vérifier que le point de départ se trouve à gauche de l’intervalle obtenu en Q23.

> [!INDICATION]
> Conserver la valeur du polynôme au point précédent pour n’effectuer qu’une évaluation à chaque pas.

#### Solution

**Coquille de l’énoncé.** Notons $m$ la borne obtenue en Q23 et posons $h=\mathrm{pas}>0$. En partant de $m-h/2$ comme imprimé, on arrive dès le premier pas en $m+h/2$, à droite de toutes les racines par Q23. On ne peut alors détecter qu’un changement de signe au plus, alors que $n\ge 2$.
Pour parcourir tout $[-m,m]$, on part de **$-m-h/2$**.

Ici `c` contient les $a_k$. Il faut donc changer leurs signes et ajouter le coefficient dominant $1$.

```scilab
function val = racSimpApprox(c,pas)
    p = poly([-c,1],'x','c');
    m = max([1,sum(abs(c))]);
    x = -m-pas/2;
    y = horner(p,x);
    compteur = 0;
    while x <= m+pas/2
        x = x+pas;
        z = horner(p,x);
        if y*z < 0 then
            compteur = compteur+1;
        end
        y = z;
    end
    val = "ind";
    if compteur == degree(p) then
        val = %t;
    end
endfunction
```

À chaque passage, `y` et `z` sont les valeurs en deux points consécutifs. Le compteur relève exactement les changements de signe stricts jusqu’au premier point qui dépasse $m+h/2$.

> [!PIEGE]
> Remplacer le test strict par `y*z <= 0` compterait deux fois une racine située exactement sur la grille. Les deux intervalles qui la touchent seraient retenus.

### Q25

> [!INDICATION]
> Associer à chaque changement de signe un intervalle contenant une racine.

> [!INDICATION]
> Examiner aussi une racine située sur la grille et deux racines situées entre les mêmes points.

#### Solution

Avec `a` défini en Q21, on appelle **`racSimpApprox(a,pas)`**. En arithmétique exacte, chaque changement de signe fournit une racine dans un intervalle ouvert distinct, comme en Q22. Si la fonction renvoie `%t`, les $n$ racines sont réelles et distinctes. Par Q13, **la matrice est diagonalisable sur $\mathbb R$**.

La fonction renvoie `"ind"` si elle détecte moins de $n$ changements de signe. C’est inévitable en présence d’une racine non réelle ou multiple. Même avec $n$ racines réelles simples, le test échoue si une racine tombe sur un point de la grille (produit nul) ou si plusieurs sont dans le même intervalle (au plus un changement compté).

Ces cas épuisent les possibilités en arithmétique exacte. En effet, si les $n$ racines sont chacune à l’intérieur d’un intervalle différent, dans chaque intervalle concerné un seul facteur de la forme $X-z$ change de signe. Ainsi **`"ind"` ne permet pas de conclure**.

> [!METHODE]
> Avec $P=X^2-1$, essayer `racSimpApprox([1,0],1)`. Les points $-1{,}5$, $-0{,}5$, $0{,}5$ et $1{,}5$ font apparaître deux changements de signe. Avec un pas de $7$, les deux racines tombent dans le premier intervalle et le test reste indécis.

## Partie II — Étude de deux cas particuliers

Deux méthodes permettent ici de reconnaître un vecteur cyclique. Dans une base propre, on étudie ses coordonnées. Pour un endomorphisme nilpotent, on cherche combien de fois on peut appliquer l’endomorphisme avant d’obtenir le vecteur nul.

## Section A — Endomorphismes diagonalisables qui sont cycliques

### Q26

> [!INDICATION]
> Calculer l’effet de chaque facteur sur un même vecteur propre.

#### Solution

Notons $\lambda_1,\ldots,\lambda_p$ les valeurs propres distinctes de $u$ et posons $R(X)=\prod_{i=1}^p(X-\lambda_i)$.
Soit $x$ un vecteur propre associé à $\lambda_j$. Chaque facteur $u-\lambda_i\operatorname{id}_E$ agit sur $x$ par multiplication par $\lambda_j-\lambda_i$. Ainsi

$$
\begin{aligned}
R(u)(x)&=\left(\prod_{i=1}^p(\lambda_j-\lambda_i)\right)x\\
&=0
\end{aligned}
$$

à cause du facteur d’indice $j$. Comme $u$ est diagonalisable, ces vecteurs propres engendrent $E$. Le produit demandé est donc **l’endomorphisme nul**.

### Q27

> [!INDICATION]
> Développer le polynôme de Q26 en repérant son terme dominant.

#### Solution

Le polynôme $R$ est unitaire de degré $p$. En notant $c_0,\ldots,c_{p-1}$ ses autres coefficients, Q26 s’écrit

$$
u^p+\sum_{k=0}^{p-1}c_k u^k=0.
$$

Le coefficient de $u^p$ vaut $1$. La relation est non triviale, donc **$(\operatorname{id}_E,u,\ldots,u^p)$ est liée**.

> [!METHODE]
> Pour prouver qu’une famille de puissances est liée, il suffit d’un seul polynôme annulateur non nul de degré assez petit. Sa construction peut se faire sur une base adaptée.

### Q28

> [!INDICATION]
> Comparer la famille de Q27 à celle de Q10.

#### Solution

Si $u$ est cyclique et si $p<n$, la famille liée de Q27 est extraite de la famille libre de Q10, ce qui est impossible. Comme un endomorphisme en dimension $n$ a au plus $n$ valeurs propres distinctes, **$p=n$**.

### Q29

> [!INDICATION]
> Reprendre Q16 dans une base de $n$ vecteurs propres.

> [!INDICATION]
> Associer un polynôme de degré au plus $n-1$ aux coefficients d’une relation entre itérés.

#### Solution

Soit $e=\sum_{i=1}^n e_i$. Pour toute relation $\sum_{k=0}^{n-1}c_k u^k(e)=0$, posons $Q(X)=\sum_{k=0}^{n-1}c_k X^k$. En utilisant $u^k(e_i)=\lambda_i^k e_i$, il vient

$$
\sum_{i=1}^n Q(\lambda_i)e_i=0.
$$

La famille $(e_1,\ldots,e_n)$ est libre. Ainsi $Q$ s’annule aux $n$ points distincts $\lambda_i$.
Comme il est de degré au plus $n-1$, il est nul et tous les $c_k$ sont nuls. **$\mathcal B(e,n)$ est libre**, donc c’est une base de $E$.

Avec Q28, on conclut que **pour un endomorphisme diagonalisable, la cyclicité équivaut à l’existence de $n$ valeurs propres distinctes**.

### Q30

> [!INDICATION]
> Choisir la base commune obtenue en Q18.

> [!INDICATION]
> Comparer deux à deux les trois coefficients diagonaux selon la valeur de $\alpha$.

#### Solution

Par Q15 et Q18, dans la base $(V_1,V_2,V_3)$, la matrice de $u_\alpha=g+\alpha f$ est

$$
\begin{pmatrix}
2-2\alpha&0&0\\
0&0&0\\
0&0&2+\alpha
\end{pmatrix}.
$$

Ainsi **$u_\alpha$ est diagonalisable pour tout réel $\alpha$**. Le premier coefficient diagonal s’annule pour $\alpha=1$, le troisième pour $\alpha=-2$. Le premier et le troisième sont égaux exactement pour $\alpha=0$. Par Q28 et Q29,

$$
\boxed{u_\alpha\text{ est cyclique}\iff \alpha\notin\{-2,0,1\}.}
$$

> [!PIEGE]
> Deux matrices diagonalisables ne se diagonalisent pas toujours dans la même base. Ici, Q18 permet d’additionner les valeurs propres dans l’ordre des vecteurs $V_i$.

## Section B — Endomorphismes nilpotents qui sont cycliques

### Q31

> [!INDICATION]
> Supposer qu’il existe une relation non triviale et repérer le premier coefficient non nul.

> [!INDICATION]
> Choisir une puissance de $u$ qui ramène le terme correspondant à $u^{r-1}(e)$.

#### Solution

Supposons $\sum_{k=0}^{r-1}c_k u^k(e)=0$ et soit $j$ le plus petit indice tel que $c_j\ne 0$, s’il en existe un. Appliquons $u^{r-1-j}$.
Pour $k>j$, l’exposant obtenu est au moins $r$, donc le terme disparaît puisque $u^r=0$. Il reste

$$
c_j u^{r-1}(e)=0,
$$

ce qui contredit $u^{r-1}(e)\ne 0$. La famille **$(e,u(e),\ldots,u^{r-1}(e))$ est libre**.

> [!METHODE]
> Dans une relation entre itérés d’un endomorphisme nilpotent, choisir l’indice le plus petit permet d’éliminer d’un seul coup tous les termes d’indice supérieur.

### Q32

> [!INDICATION]
> Exploiter la minimalité de l’indice pour choisir $e$.

> [!INDICATION]
> Si $r<n$, repérer un vecteur nul dans toute famille de $n$ itérés.

#### Solution

Par définition de l’indice, $u^{r-1}\ne 0$, y compris pour $r=1$ puisque $u^0=\operatorname{id}_E$. Il existe donc un vecteur $e$ comme en Q31. La liberté de la famille de $r$ vecteurs donne **$r\le n$**.

Si $r=n$, cette famille est une base et $u$ est cyclique.
Si $r<n$, pour tout $x\in E$, la famille $\mathcal B(x,n)$ contient $u^r(x)=0$ et ne peut être une base.
Ainsi **$u$ est cyclique si et seulement si $r=n$**.

Lorsque $r=n$, $u$ envoie chacun des $n-1$ premiers vecteurs sur le suivant et le dernier sur $0$.
Sa matrice $J_n$ dans $\mathcal B(e,n)$ est donnée, pour $1\le i,j\le n$, par

$$
(J_n)_{ij}=
\begin{cases}
1 & \text{si } i=j+1,\\
0 & \text{sinon}.
\end{cases}
$$

> [!PIEGE]
> La base est ordonnée par puissances croissantes. Pour $1\le j<n$, le $1$ de la colonne $j$ se trouve à la ligne $j+1$. La dernière colonne est nulle. Inverser l’ordre de la base transposerait le bloc.

## Section C — Un second exemple

On travaille dans $E=\mathbb R_{n-1}[X]$, identifié à l’espace des fonctions polynomiales réelles de degré au plus $n-1$.

### Q33

> [!INDICATION]
> Commencer par un monôme et développer $(x+t)^j$.

> [!INDICATION]
> Comparer chaque terme en $t$ à une fonction intégrable à l’infini.

#### Solution

Pour $k\ge 0$, la fonction $t\mapsto t^k e^{-t}$ est continue sur $[0,+\infty[$ et vaut $o(t^{-2})$ en $+\infty$ par croissances comparées. Son intégrale $I_k$ sur cet intervalle converge.

Pour $0\le j\le n-1$, la formule du binôme et la linéarité de l’intégrale donnent

$$
\int_0^{+\infty}(x+t)^j e^{-t}\,dt
=\sum_{k=0}^j\binom jk I_k x^{j-k}.
$$

L’intégrale converge absolument et le membre de droite est un polynôme en $x$ de degré au plus $j$. En décomposant $P$ sur les monômes, on obtient **la convergence absolue pour tout réel $x$ et l’appartenance de $u(P)$ à $E$**.

> [!METHODE]
> Le développement du binôme sépare $x$ et $t$. Seule une somme finie sort de l’intégrale. Il est inutile de calculer les $I_k$ pour contrôler le degré.

### Q34

> [!INDICATION]
> Séparer la vérification de l’espace d’arrivée de celle de la linéarité.

#### Solution

Par Q33, $u$ envoie $E$ dans $E$. Pour $P,Q\in E$ et $\lambda,\mu\in\mathbb R$, la linéarité de l’intégrale convergente donne en tout point $x$

$$
u(\lambda P+\mu Q)(x)=\lambda u(P)(x)+\mu u(Q)(x).
$$

Ainsi **$u$ est un endomorphisme de $E$**.

### Q35

> [!INDICATION]
> Travailler d’abord sur un segment et choisir le facteur à dériver pour abaisser le degré.

#### Solution

Sur $[0,T]$, on dérive $t\mapsto P(x+t)$ et on prend $-e^{-t}$ comme primitive de $e^{-t}$. L’intégration par parties donne

$$
\begin{aligned}
\int_0^T P(x+t)e^{-t}\,dt
&=\bigl[-P(x+t)e^{-t}\bigr]_0^T+\int_0^T P'(x+t)e^{-t}\,dt\\
&=P(x)-P(x+T)e^{-T}+\int_0^T P'(x+t)e^{-t}\,dt.
\end{aligned}
$$

Le terme $P(x+T)e^{-T}$ tend vers $0$ par croissances comparées. Les deux intégrales convergent par Q33, d’où

$$
\boxed{u(P)(x)=P(x)+u(P')(x).}
$$

### Q36

> [!INDICATION]
> Appliquer Q35 aux dérivées successives et chercher le premier rang où le reste est forcément nul.

#### Solution

Pour $1\le j\le n$, une récurrence donne

$$
u(P)=\sum_{k=0}^{j-1}P^{(k)}+u(P^{(j)}).
$$

Le cas $j=1$ est Q35 et le passage au rang suivant consiste à appliquer Q35 à $P^{(j)}$. Comme $P^{(n)}=0$, la linéarité de $u$ donne

$$
\boxed{u(P)=\sum_{k=0}^{n-1}P^{(k)}.}
$$

### Q37

> [!INDICATION]
> Choisir comme nouvelle variable l’argument de $P$ et transformer les deux bornes.

#### Solution

Pour $x$ fixé, posons $s=x+t$. On a $ds=dt$ et $e^{-t}=e^x e^{-s}$.
L’intervalle $[0,T]$ devient $[x,x+T]$. En faisant tendre $T$ vers $+\infty$ et en utilisant Q33, on obtient

$$
\boxed{u(P)(x)=e^x\int_x^{+\infty}P(s)e^{-s}\,ds.}
$$

### Q38

> [!INDICATION]
> Décomposer l’intégrale en passant par une borne fixe.

> [!INDICATION]
> Dériver ensuite le produit de Q37 et rapprocher le résultat de Q35.

#### Solution

Notons $H(x)=\int_x^{+\infty}P(s)e^{-s}\,ds$. L’intégrale $H(0)$ converge par Q33. Par la relation de Chasles,

$$
H(x)=H(0)-\int_0^xP(s)e^{-s}\,ds.
$$

L’intégrande est continu sur $\mathbb R$. Ainsi $H$ est dérivable sur $\mathbb R$ et $H'(x)=-P(x)e^{-x}$. Par Q37, $u(P)$ est donc dérivable et

$$
\begin{aligned}
(u(P))'(x)&=e^xH(x)+e^xH'(x)\\
&=u(P)(x)-P(x).
\end{aligned}
$$

Par Q35, on en déduit **$(u(P))'=u(P')$**.

> [!PIEGE]
> La variable figure à la borne inférieure. Le signe de $H'$ s’obtient directement en écrivant l’intégrale à partir de $0$, ce qui fonctionne aussi pour $x<0$.

### Q39

> [!INDICATION]
> Pour la colonne associée à $X^j$, chercher dans Q36 la dérivée qui produit un terme en $X^i$.

#### Solution

D’après Q36, pour $0\le j<n$,

$$
\begin{aligned}
u(X^j)&=\sum_{k=0}^j\frac{j!}{(j-k)!}X^{j-k}\\
&=\sum_{i=0}^j\frac{j!}{i!}X^i.
\end{aligned}
$$

En numérotant les lignes et les colonnes de $0$ à $n-1$, la matrice $U$ dans la base des monômes a pour coefficients

$$
U_{ij}=
\begin{cases}
\dfrac{j!}{i!} & \text{si } i\le j,\\
0 & \text{si } i>j.
\end{cases}
$$

Elle est triangulaire supérieure à diagonale égale à $1$. Donc **$\operatorname{Sp}(u)=\{1\}$**.

> [!METHODE]
> Tester la colonne de $X^2$ lorsque $n\ge 3$. On doit retrouver $u(X^2)=X^2+2X+2$, donc les trois premiers coefficients de cette colonne sont $2,2,1$.

### Q40

> [!INDICATION]
> Utiliser Q38 pour écrire $v$ à l’aide de la dérivation.

> [!INDICATION]
> Que dit Q39 sur l’image de $u$ ?

#### Solution

Soit $D$ la dérivation sur $E$. Par Q38, $v=u-\operatorname{id}_E=D\circ u$.
Comme $0$ n’est pas valeur propre de $u$ par Q39, $u$ est bijectif. On a donc $\operatorname{Im}(v)=D(E)$.

La dérivation abaisse le degré et tout polynôme de degré au plus $n-2$ possède une primitive de degré au plus $n-1$. Ainsi

$$
\boxed{\operatorname{Im}(v)=\mathbb R_{n-2}[X].}
$$

### Q41

> [!INDICATION]
> Observer le premier terme non nul après suppression de $P$ dans la somme de Q36.

> [!INDICATION]
> Pour déterminer l’indice exact, suivre le monôme de plus haut degré.

#### Solution

Par Q36, $v(P)=\sum_{k=1}^{n-1}P^{(k)}$. Cet endomorphisme annule les constantes. Supposons que $P$ ait pour terme dominant $aX^j$ avec $j\ge 1$. Seule la première dérivée contribue au degré $j-1$.
Le terme dominant de $v(P)$ est donc $jaX^{j-1}$.

Ainsi $v^n=0$ sur $E$, tandis qu’en itérant cette règle on obtient

$$
v^{n-1}(X^{n-1})=(n-1)!\ne 0.
$$

L’indice de nilpotence est **exactement $n$**. Par Q32, **$v$ est cyclique**.

> [!PIEGE]
> Une matrice strictement triangulaire de taille $n$ garantit seulement que l’indice est au plus $n$. Le calcul sur $X^{n-1}$ justifie ici l’égalité.

## Partie III — Décomposition de Frobenius et applications

On commence par choisir un vecteur dont les itérés engendrent un sous-espace de dimension maximale. Le point délicat est de construire un supplémentaire qui soit lui aussi stable par $u$.

La propriété $(\mathcal R)$ demande d’écrire $E$ comme somme directe de sous-espaces non nuls stables par $u$, sur chacun desquels $u$ induit un endomorphisme cyclique.

## Section A — Cas d’une homothétie

### Q42

> [!INDICATION]
> Quels sous-espaces de dimension un une homothétie laisse-t-elle stables ?

#### Solution

Si $u=\lambda\operatorname{id}_E$, choisissons une base $(b_1,\ldots,b_n)$ et posons $F_i=\operatorname{Vect}(b_i)$. Chaque droite est stable et la restriction de $u$ à une droite est cyclique par convention.
Comme $E=F_1\oplus\cdots\oplus F_n$, **$(\mathcal R)$ est réalisée avec $p=n$**.

## Section B — Cas où $u$ n’est pas une homothétie

### Q43

> [!INDICATION]
> Nier la condition universelle de Q6.

#### Solution

Par Q6, il existe **$e\ne 0$ tel que $d(e)\ne 1$**. Les valeurs de $d(x)$ pour $x\ne 0$ forment une partie non vide de $\{1,\ldots,n\}$.
On peut donc choisir $e$ qui réalise leur maximum $d$, avec $d\ge 2$.

On note $e_k=u^k(e)$ pour $0\le k<d$ et $F_1=E_u(e)$.

### Q44

> [!INDICATION]
> Examiner la dimension de $F_1$.

#### Solution

Si $d=n$, Q3 donne $F_1=E$ et $u$ est cyclique par Q7. **Un seul sous-espace suffit**, avec $p=1$.

### Q45

> [!INDICATION]
> Calculer une coordonnée d’une combinaison linéaire, puis chercher un vecteur où cette coordonnée vaut $1$.

#### Solution

Supposons $2\le d<n$ et complétons $(e_0,\ldots,e_{d-1})$ en une base $\mathcal B=(e_0,\ldots,e_{n-1})$ de $E$. Pour $x,y\in E$ et $\lambda,\mu\in\mathbb K$, l’unicité des coordonnées donne

$$
\begin{aligned}
\varphi(\lambda x+\mu y)&=\lambda x_{d-1}+\mu y_{d-1}\\
&=\lambda\varphi(x)+\mu\varphi(y).
\end{aligned}
$$

L’application est à valeurs dans $\mathbb K$ et $\varphi(e_{d-1})=1$. C’est **une forme linéaire non nulle**.

> [!PIEGE]
> À partir de $e_d$, les vecteurs de la base complétée sont choisis librement pour compléter la famille. En particulier $e_d$ ne peut pas être $u^d(e)$, qui est déjà dans $F_1$.

### Q46

> [!INDICATION]
> Vérifier la linéarité composante par composante.

#### Solution

Les composantes de $\Phi$ sont les applications $\varphi\circ u^j$, prises dans l’ordre $j=d-1,\ldots,0$.
Toutes sont linéaires par composition, donc **$\Phi$ est linéaire de $E$ dans $\mathbb K^d$**.

On note $G=\ker\Phi$ et $\widetilde\Phi$ la restriction de $\Phi$ à $F_1$.

### Q47

> [!INDICATION]
> Numéroter les composantes à partir de zéro et écrire l’exposant de $u$ qui apparaît à la ligne $i$.

> [!INDICATION]
> Comparer cet exposant à $d-1$ selon la position de $i$ par rapport à $k$.

#### Solution

Par définition de $\varphi$, on a $\varphi(e_j)=0$ pour $0\le j<d-1$ et $\varphi(e_{d-1})=1$. De plus, $\varphi(u^d(e))=a_{d-1}$ par Q3. On obtient

$$
\begin{aligned}
\Phi(e_0)&=(1,0,\ldots,0),\\
\Phi(e_1)&=(a_{d-1},1,0,\ldots,0).
\end{aligned}
$$

En numérotant les composantes à partir de zéro, on a pour $0\le i,k<d$

$$
\bigl(\Phi(e_k)\bigr)_i=\varphi\bigl(u^{d-1-i+k}(e)\bigr).
$$

Si $i>k$, l’exposant est compris entre $0$ et $d-2$, donc la composante est nulle. Si $i=k$, elle vaut $1$.
Pour $i<k$, notons-la $\beta_{i,k}$. On a bien, pour $1\le k<d$,

$$
\boxed{\Phi(e_k)=(\beta_{0,k},\ldots,\beta_{k-1,k},1,0,\ldots,0),}
$$

avec $d-1-k$ zéros après le $1$.

> [!METHODE]
> Pour $d=3$, les colonnes commencent par $(1,0,0)$, $(a_2,1,0)$ et $(\varphi(u^4(e)),a_2,1)$. La valeur de la première composante de la dernière colonne est sans effet sur les pivots.

### Q48

> [!INDICATION]
> Placer les vecteurs de Q47 en colonnes et repérer les pivots.

#### Solution

La colonne d’indice $k$ est $\Phi(e_k)$. Dans les bases demandées, la matrice $B$ de $\widetilde\Phi$ est donc donnée, en indices de $0$ à $d-1$, par

$$
B_{ik}=
\begin{cases}
\beta_{i,k} & \text{si } i<k,\\
1 & \text{si } i=k,\\
0 & \text{si } i>k.
\end{cases}
$$

Cette matrice triangulaire supérieure a tous ses coefficients diagonaux égaux à $1$. Elle est inversible, donc **$\widetilde\Phi$ est bijective**.

### Q49

> [!INDICATION]
> Pour $x\in E$, chercher dans $F_1$ un vecteur qui a la même image que $x$ par $\Phi$.

> [!INDICATION]
> Pour $x\in G$, écrire les conditions qui définissent $G$ puis les décaler d’un rang. Utiliser le choix maximal de $d$ pour la condition nouvelle.

#### Solution

Pour $x\in E$, posons $y=\widetilde\Phi^{-1}(\Phi(x))$. Alors $y\in F_1$ et $\Phi(x-y)=0$.
La décomposition $x=y+(x-y)$ donne $E=F_1+G$. De plus, $F_1\cap G=\ker\widetilde\Phi=\{0\}$ par Q48. Ainsi

$$
\boxed{E=F_1\oplus G.}
$$

Soit maintenant $x\in G$. On sait que $\varphi(u^j(x))=0$ pour $0\le j<d$. Pour avoir $u(x)\in G$, il reste seulement à vérifier $\varphi(u^d(x))=0$.

C’est immédiat si $x=0$. Sinon, par maximalité de $d$, on a $d(x)\le d$. Par Q3 appliquée à $x$,

$$
u^d(x)\in\operatorname{Vect}\bigl(x,u(x),\ldots,u^{d-1}(x)\bigr).
$$

La forme linéaire $\varphi$ s’annule sur tous ces générateurs, donc sur $u^d(x)$. Ainsi $\Phi(u(x))=0$ et **$G$ est stable par $u$**.

> [!PIEGE]
> Les coefficients $a_i$ de Q3 ont été obtenus pour $e$. On ne sait pas encore si la même relation vaut sur tout $E$. Pour $x\in G$, seule l’appartenance de $u^d(x)$ à l’espace engendré par ses propres itérés est nécessaire.

### Q50

> [!INDICATION]
> Quelle base de $F_1$ est déjà construite à partir d’un seul vecteur ?

#### Solution

Par Q4, $F_1$ est stable. Les itérés de $e$ par $u_{\mid F_1}$ sont les mêmes que par $u$.
Les $d$ premiers forment la base $\mathcal B(e,d)$ de $F_1$ par Q3. Donc **$u_{\mid F_1}$ est cyclique**.

### Q51

> [!INDICATION]
> Revenir à l’ensemble sur lequel a été pris le maximum définissant $d$.

#### Solution

Tout vecteur non nul $e'$ de $G$ appartient à $E\setminus\{0\}$. Par le choix de $e$ en Q43, **$d(e')\le d$**.
Par stabilité, les itérés de $e'$ par $u_{\mid G}$ et par $u$ coïncident. La même borne vaut donc pour la restriction.

### Q52

> [!INDICATION]
> Raisonner par récurrence forte sur la dimension en incluant la dimension un.

> [!INDICATION]
> Après Q49, à quel endomorphisme de dimension plus petite peut-on appliquer l’hypothèse de récurrence ?

#### Solution

Montrons $(\mathcal R)$ par récurrence forte sur la dimension. En dimension un, tout endomorphisme est cyclique et l’espace lui-même convient.

Soit $n\ge 2$ et supposons la propriété vraie en toute dimension strictement positive inférieure à $n$. Les cas d’une homothétie et de $d=n$ sont réglés par Q42 et Q44. Dans le cas restant, Q49 et Q50 donnent un premier sous-espace cyclique $F_1$ et un supplémentaire stable $G$.
Sa dimension $n-d$ est comprise entre $1$ et $n-1$.

Appliquons l’hypothèse de récurrence à $u_{\mid G}$. On obtient $G=F_2\oplus\cdots\oplus F_p$ avec $p-1\le n-d$. Chaque $F_i$ ainsi obtenu est stable par $u$ et la restriction y est cyclique. En ajoutant $F_1$, on obtient

$$
\boxed{E=F_1\oplus F_2\oplus\cdots\oplus F_p}
$$

avec $1\le p\le 1+n-d\le n$. **La propriété $(\mathcal R)$ est démontrée.**

> [!METHODE]
> La dimension de $G$ diminue strictement. En revanche, la borne de Q51 autorise l’égalité $d(e')=d$. C’est pourquoi la récurrence porte sur la dimension de l’espace.

## Section C — Première application, décomposition de Jordan des endomorphismes nilpotents

### Q53

> [!INDICATION]
> Situer les coordonnées non nulles de l’image d’un vecteur de la base de $F_k$.

#### Solution

Si $b$ appartient à la base de $F_k$, alors $u(b)\in F_k$ par stabilité. Seules les lignes correspondant à $F_k$ peuvent donc être non nulles dans cette colonne.
En notant $A_k$ la matrice de $u_{\mid F_k}$ dans $\mathcal B_{F_k}$, on obtient **une matrice diagonale par blocs**,

$$
\operatorname{Mat}_{\mathcal B}(u)=\operatorname{diag}(A_1,\ldots,A_p).
$$

### Q54

> [!INDICATION]
> Appliquer Q52, puis vérifier ce que devient une puissance nulle de $u$ sur chaque sous-espace.

> [!INDICATION]
> Choisir séparément les bases des sous-espaces à l’aide de Q32.

#### Solution

Soit $p$ l’indice de nilpotence de $u$. Par Q52, on dispose d’une somme directe de $q$ sous-espaces stables $F_k$ de dimensions $n_k$, sur lesquels les restrictions sont cycliques. Comme $u^p=0$, chaque restriction est nilpotente.

Par Q32, on peut choisir dans chaque $F_k$ une base où la matrice de la restriction est $J_{n_k}$, avec $J_1=(0)$ en dimension un. D’après Q53, la concaténation de ces bases donne

$$
\boxed{T=\operatorname{diag}(J_{n_1},\ldots,J_{n_q}).}
$$

La diagonale est nulle. La première sous-diagonale contient des $1$ à l’intérieur de chaque bloc et des $0$ aux jonctions. Tous les autres coefficients sont nuls.

> [!PIEGE]
> L’indice $p$ de nilpotence n’est pas nécessairement le nombre $q$ de blocs. Par exemple, pour l’endomorphisme nul en dimension $n$, l’indice vaut $1$ et il y a $n$ blocs de taille un.

## Section D — Deuxième application, toute matrice carrée est semblable à sa transposée

On se place sur $\mathbb R$. La matrice de $u$ dans la base canonique est $M$. De Q55 à Q59, $u$ est cyclique.
On note $A$ sa matrice dans la base $(e_0,\ldots,e_{n-1})$ où $e_j=u^j(e)$. Dans cette même base, $S$ représente l’endomorphisme $f$ défini dans cette section.

### Q55

> [!INDICATION]
> Appliquer $u$ à chaque terme de l’expression donnée pour $f(e_j)$.

> [!INDICATION]
> Isoler le cas $j=0$, le seul qui fasse intervenir $u^n(e)$.

#### Solution

Pour la première colonne, la relation de Q8 permet la simplification

$$
\begin{aligned}
u(f(e))&=u^n(e)-\sum_{k=1}^{n-1}a_k e_k\\
&=a_0e.
\end{aligned}
$$

Pour la deuxième colonne, on obtient

$$
u(f(u(e)))=e_{n-1}-\sum_{k=2}^{n-1}a_k e_{k-1}.
$$

Plus généralement, pour $1\le j\le n-2$, on applique $u$ à chaque vecteur $e_{k-j-1}$ et à $e_{n-j-1}$. Tous les indices augmentent d’une unité, d’où

$$
\boxed{u(f(u^j(e)))=e_{n-j}-\sum_{k=j+1}^{n-1}a_k e_{k-j}.}
$$

Enfin, $f(e_{n-1})=e$ donne **$u(f(u^{n-1}(e)))=e_1$**. Cela concorde avec la formule précédente en prenant une somme vide, y compris pour la deuxième colonne lorsque $n=2$.

### Q56

> [!INDICATION]
> La colonne d’indice $j$ de $AS$ est donnée par Q55. À quelle condition un terme d’indice $k$ contribue-t-il à la ligne $i$ ?

#### Solution

Le produit $S_1=AS$ représente $u\circ f$. En indices de $0$ à $n-1$, sa première colonne vaut $(a_0,0,\ldots,0)^{\mathsf T}$ et la première ligne est nulle après $a_0$.

Pour $i,j\ge 1$, le terme $e_{n-j}$ de Q55 contribue lorsque $i+j=n$. Dans la somme, $e_{k-j}$ intervient à la ligne $i$ pour $k=i+j$. On obtient donc le bloc restant de la matrice demandée,

$$
(S_1)_{ij}=
\begin{cases}
-a_{i+j} & \text{si } i+j<n,\\
1 & \text{si } i+j=n,\\
0 & \text{si } i+j>n.
\end{cases}
$$

Cette expression est inchangée en échangeant $i$ et $j$. Ainsi **$S_1$ est symétrique**.

> [!METHODE]
> En taille trois, les colonnes de $AS$ sont $(a_0,0,0)^{\mathsf T}$, $(0,-a_2,1)^{\mathsf T}$ et $(0,1,0)^{\mathsf T}$. Ce calcul permet de vérifier le décalage des indices.

### Q57

> [!INDICATION]
> Lire les colonnes de $S$ de droite à gauche.

#### Solution

La matrice $S$ est symétrique, avec des $1$ sur l’antidiagonale et des zéros au-dessous de celle-ci. En inversant l’ordre des colonnes, on obtient une matrice triangulaire supérieure à diagonale égale à $1$. Comme la permutation des colonnes est réversible, **$S$ est inversible**.

Posons $S_2=S^{-1}$. On a $S_2^{\mathsf T}=(S^{\mathsf T})^{-1}=S_2$. De $S_1=AS$, on tire **$A=S_1S_2$**, produit de deux matrices symétriques réelles dont la seconde est inversible.

### Q58

> [!INDICATION]
> Écrire la formule de changement de base pour $M$.

> [!INDICATION]
> Insérer une matrice identité entre les deux facteurs de Q57 pour faire apparaître deux produits symétriques.

#### Solution

Les colonnes de $P$ sont les coordonnées des $e_j$ dans la base canonique. La formule de changement de base et Q57 donnent

$$
\begin{aligned}
M&=PAP^{-1}\\
&=PS_1S_2P^{-1}\\
&=(PS_1P^{\mathsf T})\bigl((P^{\mathsf T})^{-1}S_2P^{-1}\bigr).
\end{aligned}
$$

Posons $V=PS_1P^{\mathsf T}$ et $W=(P^{-1})^{\mathsf T}S_2P^{-1}$. La transposition de chaque produit le laisse inchangé puisque $S_1$ et $S_2$ sont symétriques. De plus, $W$ est un produit de matrices inversibles.
Ainsi **$M=VW$ vérifie $(\mathcal S)$**.

> [!METHODE]
> Si $B$ est symétrique, $RBR^{\mathsf T}$ l’est aussi. Cette propriété explique la place de la transposée de $P$ dans le produit. Une simple similitude ne préserve pas en général la symétrie.

### Q59

> [!INDICATION]
> Transposer le produit précédent et utiliser le facteur dont l’inversibilité est assurée.

#### Solution

Par symétrie des facteurs,

$$
\begin{aligned}
M^{\mathsf T}&=WV\\
&=W(VW)W^{-1}\\
&=WMW^{-1}.
\end{aligned}
$$

La matrice cherchée est donc

$$
\boxed{Q=W^{-1}=PSP^{\mathsf T}.}
$$

Elle est réelle, symétrique et inversible par Q57 et Q58. On a bien **$M^{\mathsf T}=Q^{-1}MQ$**.

> [!PIEGE]
> Rien ne garantit que $V$ soit inversible. Quand $a_0=0$, la première colonne de $S_1$ est nulle. Seul le facteur $W$ doit être inversé.

### Q60

> [!INDICATION]
> Appliquer la décomposition de Q52 à l’endomorphisme associé à $M$.

> [!INDICATION]
> Assembler les matrices de similitude des blocs, puis transposer avec soin la formule de changement de base.

#### Solution

Par Q52 et Q53, il existe une matrice réelle inversible $P$ telle que $M=PDP^{-1}$, où $D=\operatorname{diag}(A_1,\ldots,A_p)$ et chaque bloc représente un endomorphisme cyclique.

Par Q59, pour chaque bloc de taille au moins deux, il existe une matrice symétrique réelle inversible $Q_i$ telle que $A_i^{\mathsf T}=Q_i^{-1}A_iQ_i$. En taille un, on prend $Q_i=(1)$. Alors $T=\operatorname{diag}(Q_1,\ldots,Q_p)$ est symétrique inversible et $D^{\mathsf T}=T^{-1}DT$.

Posons $Q=PTP^{\mathsf T}$, également symétrique inversible. On calcule

$$
\begin{aligned}
M^{\mathsf T}&=(P^{\mathsf T})^{-1}D^{\mathsf T}P^{\mathsf T}\\
&=(P^{\mathsf T})^{-1}T^{-1}DT P^{\mathsf T}\\
&=(PTP^{\mathsf T})^{-1}M(PTP^{\mathsf T})\\
&=Q^{-1}MQ.
\end{aligned}
$$

**Toute matrice carrée réelle est donc semblable à sa transposée.**

## Bilan

Trois raisonnements permettent de retrouver les résultats essentiels du problème.

- **Évaluer une relation sur un vecteur.** En Q10, le choix d’un vecteur cyclique transforme une relation entre endomorphismes en une relation entre vecteurs d’une base. En Q29, la base propre transforme à son tour cette relation en conditions sur les racines d’un polynôme.
- **Mesurer la longueur d’une famille d’itérés.** Pour un endomorphisme nilpotent, chercher le dernier itéré non nul. L’exemple de Q41 montre comment un calcul sur un seul monôme suffit à établir l’indice exact.
- **Construire un supplémentaire stable.** En Q49, la bijectivité de la restriction de $\Phi$ fournit la somme directe. La maximalité de $d$ garantit ensuite la stabilité du noyau. Ces deux arguments ont des rôles différents dans la récurrence de Q52.

Pour s’entraîner, refaire Q12 sans déterminant, puis Q55 à Q60 en taille trois avant de reprendre les indices généraux. À chaque changement de base, préciser les coordonnées que transporte la matrice de passage.
