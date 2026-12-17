# Mines-Ponts PSI — Maths 2 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Une matrice est quasi-nilpotente si elle n'a pas de valeur propre non nulle **dans le corps considéré**, $\mathbb K=\mathbb R$ ou $\mathbb C$. Après des exemples et une preuve propre au cas réel, le problème établit un lemme sur les matrices à une seule colonne éventuellement non nulle. Il en déduit la dimension maximale d'un sous-espace quasi-nilpotent de $M_n(\mathbb K)$.

On note $\chi_M(t)=\det(tI-M)$ le polynôme caractéristique de $M$, et $e_j$ le $j$-ième vecteur de la base canonique.

## Partie A — Exemples

### Q1
#### Solution

Le polynôme caractéristique de $D$ est
$$\begin{aligned}
\chi_D(t)&=\det\begin{pmatrix}t&1\\-1&t\end{pmatrix}\\
&=t^2+1.
\end{aligned}$$
Il n'a aucune racine réelle : **$D$ est quasi-nilpotente dans $M_2(\mathbb R)$.** Ses racines complexes sont $i$ et $-i$, toutes deux non nulles : **$D$ n'est pas quasi-nilpotente dans $M_2(\mathbb C)$.**

### Q2
#### Solution

Le carré de $B$ est nul, car
$$B^2=\begin{pmatrix}1+i^2&i-i\\i-i&i^2+1\end{pmatrix}.$$
Si $X$ est un vecteur propre associé à $\lambda$, il vient $\lambda^2 X=0$. Comme $X\ne0$, on a $\lambda=0$. **$B$ est quasi-nilpotente dans $M_2(\mathbb C)$.**

### Q3
#### Solution

La transposition $\tau$ est linéaire. Les ensembles $S_n(\mathbb K)$ et $A_n(\mathbb K)$ sont les noyaux respectifs de $\tau-\mathrm{Id}$ et de $\tau+\mathrm{Id}$. Quant à $T_n^{++}(\mathbb K)$, il est défini par les équations linéaires homogènes $m_{i,j}=0$ pour $i\ge j$. **Les trois ensembles sont donc des sous-espaces vectoriels.**

Une base de $S_n(\mathbb K)$ est constituée des $E_{i,i}$ et des $E_{i,j}+E_{j,i}$ pour $i<j$ : les coefficients sur et au-dessus de la diagonale sont libres et déterminent tous les autres. En comptant $n$ termes diagonaux et $n(n-1)/2$ paires, on obtient
$$\boxed{\dim S_n(\mathbb K)=\frac{n(n+1)}2}$$

### Q4
#### Solution

Pour $T\in T_n^{++}(\mathbb K)$, la matrice $tI_n-T$ est triangulaire de diagonale constante $t$. Ainsi $\chi_T(t)=t^n$ : **$T_n^{++}(\mathbb K)$ est quasi-nilpotent.**

Les $E_{i,j}$ tels que $i<j$ en forment une base, d'où
$$\boxed{\dim T_n^{++}(\mathbb K)=\frac{n(n-1)}2}$$

### Q5
#### Solution

Le scalaire $s=X^\top AX$ est égal à sa transposée. Or $s^\top=X^\top A^\top X$, et $A^\top=-A$. On a donc $s=-s$, d'où
$$\boxed{X^\top AX=0}$$

Pour une valeur propre réelle $\lambda$ de $A$, prenons un vecteur propre réel $X$ associé. En substituant $AX=\lambda X$ dans l'identité précédente, on obtient $\lambda X^\top X=0$. Or $X^\top X>0$, donc $\lambda=0$. **$A_n(\mathbb R)$ est quasi-nilpotent dans $M_n(\mathbb R)$.**

### Q6
#### Solution

La matrice $H=E_{2,1}-E_{1,2}$ est antisymétrique réelle. Elle agit par $D$ sur le plan engendré par $e_1,e_2$ et par zéro sur les autres vecteurs de la base. Ainsi
$$\chi_H(t)=t^{n-2}(t^2+1).$$
D'après Q4, toute matrice semblable à un élément de $T_n^{++}(\mathbb R)$ a pour polynôme caractéristique $t^n$. Ce n'est pas le cas de $H$. **Il n'existe donc pas de matrice $P$ satisfaisant l'égalité demandée.**

## Partie B — Cas réel

### Q7
#### Solution

Par le théorème spectral réel, une matrice symétrique réelle est diagonalisable sur $\mathbb R$. Si elle est quasi-nilpotente, tous les termes de sa forme diagonale sont nuls : elle est donc nulle. Réciproquement, la matrice nulle convient. **L'ensemble cherché est $\{0\}$.**

Sur $\mathbb C$, pour $n\ge2$, la matrice $B$ de Q2, complétée par un bloc nul si $n>2$, est symétrique, non nulle et de carré nul. **Le résultat est donc faux sur $\mathbb C$ dès que $n\ge2$.** Pour $n=1$, il reste vrai, l'unique coefficient étant la valeur propre de la matrice.

### Q8
#### Solution

D'après Q7, $V\cap S_n(\mathbb R)=\{0\}$. La somme de ces deux sous-espaces est donc directe dans $M_n(\mathbb R)$, d'où
$$\dim V+\dim S_n(\mathbb R)\le n^2.$$
En retranchant la dimension calculée en Q3, on trouve
$$\boxed{\dim V\le\frac{n(n-1)}2}$$

## Partie C — Lemme des colonnes

### Q9
#### Solution

Une matrice $(a)$ d'ordre $1$ a $a$ pour valeur propre. Un sous-espace quasi-nilpotent de $M_1(\mathbb K)$ est donc nul. Par suite, **$C_1(V)=\{0\}$**, ce qui initialise la récurrence.

### Q10
#### Solution

Supposons le lemme vrai à l'ordre $n-1$ et, par l'absurde, tous les $C_j(V)$ non nuls à l'ordre $n$. L'ensemble $V^0$ des matrices de $V$ de dernière colonne nulle est le noyau de l'application linéaire $M\mapsto Me_n$ sur $V$. Son image $K(V^0)$ par l'application linéaire $K$ est un sous-espace de $M_{n-1}(\mathbb K)$.

Pour $M\in V^0$, le développement de $\det(tI_n-M)$ suivant la dernière colonne donne
$$\chi_M(t)=t\,\chi_{K(M)}(t).$$
Toute valeur propre de $K(M)$ dans $\mathbb K$ est donc valeur propre de $M$. Comme $M\in V$, elle ne peut être non nulle. **$K(V^0)$ est quasi-nilpotent.**

### Q11
#### Solution

Appliquons l'hypothèse de récurrence à $K(V^0)$ : il existe $j<n$ tel que $C_j(K(V^0))=\{0\}$. Par l'hypothèse d'absurde, choisissons $M\ne0$ dans $C_j(V)$. Comme $j<n$, sa dernière colonne est nulle, donc $M\in V^0$. Le bloc $K(M)$ appartient à $C_j(K(V^0))$, donc est nul.

Dans $M$, seul le coefficient d'indices $(n,j)$ peut alors subsister. Ainsi $M=\alpha E_{n,j}$ avec $\alpha\ne0$. En divisant par $\alpha$, on obtient
$$\boxed{E_{n,j}\in V}$$

### Q12
#### Solution

L'application $u_\sigma$ envoie la base canonique sur une base, car $\sigma$ est une permutation. Elle est inversible et son inverse envoie $e_{\sigma(j)}$ sur $e_j$, d'où
$$\boxed{u_\sigma^{-1}=u_{\sigma^{-1}}}$$

### Q13
#### Solution

La colonne $j$ de la matrice de $u_\sigma$ est $e_{\sigma(j)}$, de coefficient $\delta_{i,\sigma(j)}$ en ligne $i$. **La matrice cherchée est donc $P_\sigma$.** Par Q12, elle est inversible, d'inverse $P_{\sigma^{-1}}$. Ses coefficients sont donnés par
$$\boxed{(P_\sigma^{-1})_{i,j}=\delta_{i,\sigma^{-1}(j)}}$$
Comme $i=\sigma^{-1}(j)$ équivaut à $\sigma(i)=j$, cet inverse est aussi $P_\sigma^\top$.

### Q14
#### Solution

Pour $M=(m_{i,j})$, la colonne $j$ du produit est
$$P_\sigma^{-1}MP_\sigma e_j=\sum_{k=1}^n m_{k,\sigma(j)}e_{\sigma^{-1}(k)}.$$
Le coefficient sur $e_i$ correspond à $k=\sigma(i)$. Par conséquent,
$$\boxed{(P_\sigma^{-1}MP_\sigma)_{i,j}=m_{\sigma(i),\sigma(j)}}$$

### Q15
#### Solution

L'application $\Phi_\sigma:M\mapsto P_\sigma^{-1}MP_\sigma$ est un automorphisme linéaire de $M_n(\mathbb K)$. Elle conserve le polynôme caractéristique par similitude. **Son image $V^\sigma=\Phi_\sigma(V)$ est donc un sous-espace quasi-nilpotent.**

D'après Q14, la colonne $k$ de $\Phi_\sigma(M)$ est nulle exactement quand la colonne $\sigma(k)$ de $M$ est nulle. Par bijectivité,
$$C_j(V^\sigma)=\Phi_\sigma\bigl(C_{\sigma(j)}(V)\bigr).$$
Comme $C_{\sigma(j)}(V)$ est non nul et $\Phi_\sigma$ injective, **$C_j(V^\sigma)\ne\{0\}$ pour tout $j$.**

### Q16
#### Solution

Fixons $j$ et choisissons $\sigma$ telle que $\sigma(n)=j$. Par Q15, on peut appliquer Q11 à $V^\sigma$. On obtient $k<n$ tel que $E_{n,k}\in V^\sigma$. En revenant dans $V$, on trouve
$$P_\sigma E_{n,k}P_\sigma^{-1}=E_{\sigma(n),\sigma(k)}\in V.$$
Comme $\sigma(k)\ne j$, on peut choisir $f(j)=\sigma(k)$. En effectuant ce choix pour chaque ligne, on obtient **une fonction $f$ sans point fixe telle que $E_{j,f(j)}\in V$ pour tout $j$.**

### Q17
#### Solution

Posons $x_0=1$ et $x_{r+1}=f(x_r)$. Parmi $x_0,\ldots,x_n$, deux termes sont égaux. Soit $t$ le premier indice d'une répétition, et $s<t$ l'unique indice tel que $x_s=x_t$. Les termes $x_s,\ldots,x_{t-1}$ sont deux à deux distincts.

Posons $p=t-s$ et $j_k=x_{s+k-1}$ pour $1\le k\le p$. Alors $f(j_k)=j_{k+1}$ pour $k<p$, tandis que $f(j_p)=x_t=j_1$. **Cette suite est le cycle demandé**, de longueur au moins deux puisque $f$ n'a pas de point fixe.

### Q18
#### Solution

On prend en entrée une liste `valeurs` telle que `valeurs[j - 1]` soit $f(j)$.

```python
def cycle(valeurs):
    rang = [-1] * (len(valeurs) + 1)
    chemin = []
    x = 1
    while rang[x] == -1:
        rang[x] = len(chemin)
        chemin.append(x)
        x = valeurs[x - 1]
    return chemin[rang[x]:]
```

Au premier indice répété, `rang[x]` est sa position lors de la première visite. **Le suffixe renvoyé contient donc exactement les termes $x_s,\ldots,x_{t-1}$ de Q17.** La boucle effectue au plus $n$ tours ; le temps et l'espace utilisés sont en $O(n)$.

### Q19
#### Solution

Posons $X=\sum_{k=1}^p e_{j_k}$. Il est non nul et vaut $1$ en chacune des positions du cycle. Comme $f(j_k)$ appartient au cycle, $E_{j_k,f(j_k)}X=e_{j_k}$ pour tout $k$. En sommant, on obtient
$$\boxed{NX=X}$$
Ainsi $1$ est valeur propre de $N$. Or chaque terme de la somme définissant $N$ appartient à $V$ par Q16, donc $N\in V$. C'est contraire à la quasi-nilpotence. L'hypothèse d'absurde est éliminée : il existe $j$ tel que $C_j(V)=\{0\}$. **La récurrence établit le lemme des colonnes pour tout $n\ge1$.**

## Partie D — Cas général

### Q20
#### Solution

Supposons $C_n(V)=\{0\}$. Puisque $W=\ker L$ dans $V$, le théorème du rang donne
$$\dim V=\dim W+\dim L(V).$$
Pour $M\in W$, avoir $K(M)=0$ signifie que les $n-1$ premières colonnes de $M$ sont nulles. Ainsi $\ker(K|_W)=C_n(V)$. La restriction $K|_W$ est donc injective, d'où $\dim W=\dim K(W)$. Enfin, $L(V)$ est contenu dans l'espace des lignes de longueur $n-1$. On conclut que
$$\boxed{\dim V\le\dim K(W)+(n-1)}$$

### Q21
#### Solution

Pour $M\in W$, la matrice est triangulaire supérieure par blocs, car $L(M)=0$. On a
$$\chi_M(t)=(t-a(M))\chi_{K(M)}(t).$$
Ainsi $a(M)=0$ par quasi-nilpotence de $M$, et aucune valeur propre de $K(M)$ dans $\mathbb K$ n'est non nulle. L'image linéaire $K(W)$ est donc un sous-espace quasi-nilpotent de $M_{n-1}(\mathbb K)$.

L'hypothèse de récurrence sur la dimension donne $\dim K(W)\le (n-1)(n-2)/2$. En ajoutant $n-1$ comme en Q20, on obtient
$$\boxed{\dim V\le\frac{n(n-1)}2}$$

### Q22
#### Solution

Sans hypothèse sur $C_n(V)$, le lemme des colonnes fournit $j$ tel que $C_j(V)=\{0\}$. Choisissons $\sigma$ telle que $\sigma(n)=j$. L'identité de transport de Q15 donne
$$C_n(V^\sigma)=\Phi_\sigma(C_j(V))=\{0\}.$$
Le sous-espace $V^\sigma$ est quasi-nilpotent et de même dimension que $V$ par similitude. La borne de Q21 lui est applicable et vaut donc pour $V$. Enfin, à l'ordre $1$, on a $V=\{0\}$ par Q9. **Par récurrence, sur chacun des deux corps,**
$$\boxed{\dim V\le\frac{n(n-1)}2}$$

## Bilan

La borne est optimale : $T_n^{++}(\mathbb K)$ l'atteint. Sur $\mathbb R$, l'espace antisymétrique l'atteint aussi, puisqu'il a un coefficient libre par paire $i<j$. Pour $n\ge2$, ces deux espaces de dimension maximale ne sont pourtant pas conjugués, d'après Q6.
