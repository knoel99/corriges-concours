# B/L · Mathématiques · 15 juin 2023 · Planche 2 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

Pendant les 90 minutes de préparation, justifier le passage des probabilités au calcul matriciel et garder du temps pour le dessin des domaines complexes. Dans la présentation initiale de 10 à 15 minutes conseillée, on peut donner la matrice de passage et expliquer la vérification d’existence de l’antécédent. Les deux exercices sont à présenter dans l’ordre choisi.

## Exercice 1 · Parité d’une somme de variables de Bernoulli

Les variables indépendantes $X_k$ ont la loi de Bernoulli de paramètre $1/4$. Pour $n\ge1$, posons $S_n=\sum_{k=1}^nX_k$ et $Z_n=(-1)^{S_n}$. La colonne $v_n=(p_n,q_n)^{\mathsf T}$ donne les probabilités des signes $+1$ et $-1$, dans cet ordre. La matrice donnée est
$$
A=\begin{pmatrix}3/4&1/4\\1/4&3/4\end{pmatrix}.
$$

### Question 1.1

> [!INDICATION]
> Conditionner selon la parité de la somme avant le dernier tirage. Le dernier tirage est indépendant de cette somme.

#### Solution

Le signe $Z_n=1$ indique que $S_n$ est paire. Pour avoir $Z_{n+1}=1$, il faut soit $Z_n=1$ et $X_{n+1}=0$, soit $Z_n=-1$ et $X_{n+1}=1$. Les deux événements sont disjoints. Comme $Z_n$ dépend uniquement des $n$ premiers tirages, l’indépendance permet de multiplier dans chaque cas. Il vient $p_{n+1}=3p_n/4+q_n/4$. En échangeant les deux parités, on trouve $q_{n+1}=p_n/4+3q_n/4$. Lues en colonne, ces relations donnent la multiplication à gauche par $A$.

### Question 1.2

> [!INDICATION]
> Partir du rang un et compter le nombre de transitions nécessaires.

#### Solution

Pour un seul tirage, $(-1)^0=1$ et $(-1)^1=-1$, d’où $v_1=(3/4,1/4)^{\mathsf T}$. On a $v_2=Av_1$, puis $v_3=A^2v_1$. La récurrence donne $v_n=A^{n-1}v_1$. Au premier rang, la puissance est $A^0=I$ comme il se doit.

### Question 1.3

> [!INDICATION]
> Essayer les directions somme et différence des coordonnées.

#### Solution

Comme chaque ligne de $A$ a une somme égale à 1, la colonne $(1,1)^{\mathsf T}$ est propre pour la valeur 1. En multipliant la colonne $(1,-1)^{\mathsf T}$, on obtient $(1/2,-1/2)^{\mathsf T}$, donc la seconde valeur propre est $1/2$. Ces colonnes indépendantes forment la matrice de passage $P$. Avec $D=\operatorname{diag}(1,1/2)$, l’égalité $AP=PD$ donne $A=PDP^{-1}$. Ici $P^2=2I$, donc $P^{-1}=P/2$. Cette particularité explique pourquoi inverser formellement $P$ et $P^{-1}$ dans ce produit aurait donné le même calcul numérique pour cette matrice.

### Question 1.4

> [!INDICATION]
> Décomposer le vecteur initial dans la base propre. Une seule de ses deux composantes décroît.

#### Solution

Pour écrire $v_1=\alpha u+\beta v$, on résout $\alpha+\beta=3/4$ et $\alpha-\beta=1/4$. On trouve $\alpha=1/2$, $\beta=1/4$. La puissance $A^{n-1}$ conserve $u$ et multiplie $v$ par $(1/2)^{n-1}$. La colonne cherchée a donc pour coordonnées $p_n=1/2+1/2^{n+1}$ et $q_n=1/2-1/2^{n+1}$. Leur somme vaut bien 1.

### Question 1.5

> [!INDICATION]
> Lire la première coordonnée et faire tendre le rang vers l’infini.

#### Solution

La formule de la première coordonnée donne $p_n-1/2=2^{-(n+1)}$. L’écart est positif et tend vers zéro. Les parités paire et impaire deviennent donc équiprobables à la limite.

## Exercice 2 · Du demi-plan au disque par une homographie

On note $H=\{z\in\mathbb C:\operatorname{Im}z>0\}$ et $D=\{z\in\mathbb C:|z|<1\}$.

### Question 2.1

> [!INDICATION]
> Dans le plan complexe, écrire z=x+iy. Comparer ses coordonnées aux conditions sur la partie imaginaire et le module.

#### Solution

Plaçons l’axe réel horizontalement et l’axe imaginaire verticalement. Colorions à gauche tous les points au-dessus de l’axe réel. Le point $i$ appartient à cette zone, le point $0$ est sur sa frontière. À droite, la distance à l’origine doit être strictement inférieure à 1. Colorions l’intérieur du cercle passant par $1,i,-1,-i$.

![Le demi-plan supérieur ouvert et le disque unité ouvert. Les zones colorées donnent les deux ensembles et les pointillés en indiquent les frontières.](figures/demi-plan-et-disque.svg)

Les frontières pointillées ne sont pas incluses. Le point $i$ du plan de gauche est envoyé au centre du disque par la fonction de la question suivante.

### Question 2.2

> [!INDICATION]
> Comparer les distances de z à i et à −i. Le numérateur est i fois une différence.

#### Solution

Pour $z\in H$, $z+i$ a une partie imaginaire supérieure à 1, donc ne s’annule pas. Le module du quotient est $|z-i|/|z+i|$, puisque le facteur $i$ du numérateur a pour module 1. Dans le demi-plan supérieur, la différence entre les carrés de ces distances, dans l’ordre dénominateur puis numérateur, vaut $(y+1)^2-(y-1)^2=4y>0$. Le numérateur a donc le plus petit module et $F(z)$ appartient à $D$.

### Question 2.3

> [!INDICATION]
> Fixer un point w du disque, résoudre l’équation en z, puis vérifier le signe de la partie imaginaire de l’antécédent.

#### Solution

Soit $w\in D$. On cherche tous les $z$ tels que $F(z)=w$. En isolant les termes en $z$, on obtient $(w-i)z=1-iw$. Le point $i$ est sur le cercle unité et ne peut être $w$. Il existe donc au plus un antécédent, donné par $G(w)=(1-iw)/(w-i)$.

Vérifions qu’il convient. Pour $w=u+iv$, le numérateur de $G$ est $(1+v)-iu$ et son dénominateur $u+i(v-1)$. La partie imaginaire du produit du numérateur par le conjugué du dénominateur vaut $-u^2-(1+v)(v-1)=1-|w|^2$. Par conséquent $\operatorname{Im}G(w)=(1-|w|^2)/|w-i|^2>0$. Ainsi $G(w)\in H$, et $G(w)+i\ne0$. On peut remonter l’égalité pour obtenir $F(G(w))=w$. Chaque point du disque a donc exactement un antécédent.

### Question 2.4

> [!INDICATION]
> Sur le bord, reprendre le calcul de la réciproque. Quel point du cercle annule son dénominateur ?

#### Solution

L’égalité $|z+i|^2-|1+iz|^2=4\operatorname{Im}z$ montre que l’axe réel est envoyé sur le cercle unité, à ceci près qu’il faut vérifier quels points du cercle sont atteints. Pour $|w|=1$ avec $w\ne i$, la formule de $G$ existe et sa partie imaginaire est nulle. Ce $w$ possède donc un unique antécédent réel. Les points du disque ouvert ont déjà leur unique antécédent dans $H$.

Testons enfin $w=i$. L’équation $(w-i)z=1-iw$ se réduit à $0=2$, sans solution. L’application prolongée aux frontières reste injective et a pour image $\{w:|w|\le1\}\setminus\{i\}$. La surjectivité sur le disque fermé échoue exactement en $i$.

## Bilan

Pour la parité, la direction somme est conservée tandis que la différence est divisée par deux à chaque tirage. Pour l’homographie, la comparaison des modules contrôle l’image et la partie imaginaire de la réciproque contrôle l’existence de l’antécédent jusque sur le bord.
