# Mines-Ponts PSI — Maths 2 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, sans calculatrice ni ordinateur, pose une question de dimension : combien de directions linéairement indépendantes peut-on réunir dans un espace de matrices **sans que la moindre de leurs combinaisons linéaires ait une valeur propre non nulle dans $\mathbb K$** ? Le choix de $\mathbb K$, réel ou complexe, importe dès la première question.

- **A — Exemples (Q1–Q6).** Les matrices d'ordre deux testent la définition. Les espaces symétrique, antisymétrique et triangulaire supérieur strict fournissent ensuite des exemples en dimension quelconque.
- **B — Cas réel (Q7–Q8).** Le théorème spectral permet de trouver un sous-espace qui ne rencontre l'espace étudié qu'en zéro. Un argument de dimension suffit alors.
- **C — Lemme des colonnes (Q9–Q19).** C'est la partie la plus longue. Une récurrence produit des matrices élémentaires ; une permutation de base déplace leurs indices ; un cycle fournit finalement un vecteur propre interdit.
- **D — Cas général (Q20–Q22).** Une seconde récurrence, cette fois sur la borne de dimension, exploite le lemme grâce au théorème du rang.

**Organisation possible.** Consacrer 40 minutes à A et B, 85 minutes à C, 40 minutes à D et 15 minutes à la relecture. Les Q12–Q14 sur les permutations restent accessibles même si Q11 a résisté. De même, on peut chercher la partie D en utilisant le lemme tel qu'il est énoncé, avant d'avoir achevé sa preuve.

## Partie A — Exemples

Pour une matrice $M$, on utilisera la convention $\chi_M(t)=\det(tI-M)$. Les valeurs propres dans $\mathbb K$ sont exactement les racines de ce polynôme qui appartiennent à $\mathbb K$.

### Q1
> [!INDICATION]
> Calculer le polynôme caractéristique une seule fois, puis chercher ses racines successivement dans chacun des deux corps.

#### Solution

Le changement de corps ne modifie pas le calcul :
$$\begin{aligned}
\chi_D(t)&=\det\begin{pmatrix}t&1\\-1&t\end{pmatrix}\\
&=t^2+1.
\end{aligned}$$
Pour $t$ réel, cette expression est strictement positive. La matrice $D$ n'a donc aucune valeur propre réelle et, en particulier, aucune valeur propre réelle non nulle : **elle est quasi-nilpotente sur $\mathbb R$.**

Sur $\mathbb C$, les deux racines $i$ et $-i$ sont non nulles : **elle n'est pas quasi-nilpotente sur $\mathbb C$.**

> [!PIEGE]
> La définition n'exige pas que $0$ soit valeur propre. Ici, $D$ est même inversible. « N'avoir aucune valeur propre réelle non nulle » n'est pas synonyme d'« être nilpotente ».

### Q2
> [!INDICATION]
> Examiner les deux colonnes de $B$. Peut-on écrire $B$ comme le produit d'une colonne par une ligne pour calculer son carré ?

#### Solution

Soit $v=(1,i)^\top$. La première colonne de $B$ est $v$, la seconde est $iv$ ; ainsi $B=vv^\top$. Il s'agit bien de la transposée, sans conjugaison. On obtient
$$B^2=v(v^\top v)v^\top.$$
Le scalaire $v^\top v$ vaut $1+i^2$, donc est nul. Pour toute valeur propre $\lambda$ de $B$ et tout vecteur propre associé $X$, l'égalité $B^2=0$ impose $\lambda^2 X=0$. Comme $X$ n'est pas nul, $\lambda=0$. **$B$ est quasi-nilpotente sur $\mathbb C$, bien que $B$ ne soit pas nulle.**

### Q3
> [!INDICATION]
> Pour la structure de sous-espace, traduire les définitions en équations linéaires homogènes. Pour la dimension, déterminer quels coefficients d'une matrice symétrique peuvent être prescrits indépendamment.

#### Solution

La transposition $\tau:M\mapsto M^\top$ est linéaire sur les deux corps. Les matrices symétriques vérifient $(\tau-\mathrm{Id})(M)=0$, les antisymétriques vérifient $(\tau+\mathrm{Id})(M)=0$ : ces deux ensembles sont des noyaux. Pour une triangulaire supérieure stricte, on impose la nullité de chaque coefficient $m_{i,j}$ tel que $i\ge j$. Chaque condition étant le noyau d'une forme linéaire, leur intersection est aussi un sous-espace.

Pour une matrice symétrique, la diagonale est arbitraire. À chaque paire $i<j$ correspond ensuite un seul paramètre, le coefficient en $(j,i)$ étant égal à celui en $(i,j)$. La base correspondante est formée des $E_{i,i}$ et des $E_{i,j}+E_{j,i}$ pour $i<j$. Ainsi
$$\begin{aligned}
\dim S_n(\mathbb K)&=n+\frac{n(n-1)}2\\
&=\frac{n(n+1)}2.
\end{aligned}$$

### Q4
> [!INDICATION]
> Lire le polynôme caractéristique sur la diagonale, puis compter les emplacements autorisés dans chaque colonne.

#### Solution

Pour $T$ triangulaire supérieure stricte, $tI_n-T$ est triangulaire supérieure à termes diagonaux tous égaux à $t$. Le déterminant d'une triangulaire est le produit de ces termes, donc $\chi_T(t)=t^n$. La seule valeur propre est $0$, sur $\mathbb R$ comme sur $\mathbb C$.

Dans la colonne $j$, les lignes $1$ à $j-1$ sont libres. En plaçant un $1$ à chaque emplacement libre, on obtient la base des $E_{i,j}$ pour $i<j$. Sa cardinalité est $\sum_{j=1}^n(j-1)$, d'où
$$\boxed{\dim T_n^{++}(\mathbb K)=\frac{n(n-1)}2}$$

> [!METHODE]
> On peut aussi lire la nilpotence sur les colonnes. Si $F_j$ est engendré par $e_1,\ldots,e_j$ et $F_0=\{0\}$, alors $T(F_j)\subset F_{j-1}$ pour $j\ge1$. Partant de $F_n$, on arrive à zéro après $n$ applications : $T^n=0$.

### Q5
> [!INDICATION]
> Que devient le scalaire $X^\top AX$ quand on le transpose ?

> [!INDICATION]
> Prendre ensuite pour $X$ un vecteur propre réel. Quelle propriété de $X^\top X$ permet de conclure ?

#### Solution

Posons $s=X^\top AX$. Comme il s'agit d'une matrice de taille $1$, $s^\top=s$. En transposant le produit dans l'ordre inverse, on obtient
$$\begin{aligned}
s^\top&=X^\top A^\top X\\
&=-X^\top AX.
\end{aligned}$$
Ainsi $s=-s$, ce qui prouve **$X^\top AX=0$ pour tout $X$**.

S'il existe une valeur propre réelle $\lambda$, choisissons $X$ réel non nul tel que $AX=\lambda X$. L'identité précédente donne
$$\lambda\sum_{i=1}^n X_i^2=0.$$
La somme est strictement positive, de sorte que $\lambda=0$. Aucune matrice de $A_n(\mathbb R)$ ne peut donc avoir de valeur propre réelle non nulle.

> [!PIEGE]
> C'est la positivité de la somme des carrés qui fait intervenir le corps réel. Sur $\mathbb C$, le vecteur $v$ de Q2 est non nul mais vérifie $v^\top v=0$.

### Q6
> [!INDICATION]
> Chercher une propriété commune à toutes les triangulaires supérieures strictes et préservée par similitude.

> [!INDICATION]
> Pour exploiter l'exemple de Q1 quand $n>2$, faire agir $D$ sur un plan de coordonnées.

#### Solution

Par Q4, toute matrice $T$ triangulaire supérieure stricte vérifie $T^n=0$. Pour toute matrice inversible $P$, la puissance d'ordre $n$ de $PTP^{-1}$ vaut $PT^nP^{-1}$ ; elle est donc nulle aussi.

Considérons maintenant $H=E_{2,1}-E_{1,2}$. Cette matrice antisymétrique envoie $e_1$ sur $e_2$ et $e_2$ sur $-e_1$. Sa restriction au plan engendré par ces deux vecteurs a donc pour matrice $D$. Sur ce plan, $H^2$ agit par $-I_2$, et aucune puissance de $H$ ne s'annule, puisque sa restriction y est inversible. Pour $n=2$, c'est directement l'exemple de $D$.

Ainsi l'espace antisymétrique contient un élément qui ne peut être semblable à **aucune** triangulaire supérieure stricte. A fortiori, **il n'existe pas de $P$ conjuguant les deux espaces.**

## Partie B — Cas réel

La symétrie, contrairement à l'antisymétrie de Q5, donne ici accès à une diagonalisation réelle. On l'utilise non pour diagonaliser les éléments de $V$, mais pour déterminer lesquels pourraient être symétriques.

### Q7
> [!INDICATION]
> Appliquer le théorème spectral dans son corps de validité. Pour tester son extension aux matrices symétriques complexes, revenir aux exemples d'ordre deux.

#### Solution

Une matrice symétrique réelle $S$ est orthogonalement diagonalisable. Si $S$ est quasi-nilpotente, toutes les entrées de la diagonale obtenue, qui sont des valeurs propres réelles, sont nulles. $S$ est donc semblable à la matrice nulle et par conséquent nulle. La réciproque est immédiate. **La seule possibilité est $S=0$.**

La symétrie complexe signifie $S^\top=S$, et non que $S$ est hermitienne. La matrice $B$ de Q2 est symétrique au sens de la transposition, non nulle, et son carré est nul. Pour $n>2$, on la place dans le bloc supérieur gauche et on met tous les autres coefficients à zéro : la matrice obtenue a encore les trois propriétés. **La conclusion réelle est fausse sur $\mathbb C$ pour tout $n\ge2$.** En taille $1$, le scalaire est sa propre valeur propre, donc seul zéro convient sur les deux corps.

### Q8
> [!INDICATION]
> Examiner $V\cap S_n(\mathbb R)$ avant d'appliquer la formule de dimension d'une somme de sous-espaces.

#### Solution

Une matrice de cette intersection est symétrique réelle et, puisqu'elle appartient à $V$, quasi-nilpotente. Par Q7, elle est nulle. La somme $V+S_n(\mathbb R)$ est donc directe. Elle est contenue dans $M_n(\mathbb R)$, sans nécessairement lui être égale. On en déduit
$$\begin{aligned}
\dim V&\le n^2-\dim S_n(\mathbb R)\\
&=n^2-\frac{n(n+1)}2\\
&=\frac{n(n-1)}2.
\end{aligned}$$

> [!METHODE]
> Pour majorer la dimension d'un sous-espace, il peut suffire de trouver un sous-espace de grande dimension qu'il ne rencontre qu'en zéro. Nul besoin de construire un supplémentaire exact.

## Partie C — Lemme des colonnes

$C_j(V)$ est un espace de **matrices** : celles de $V$ dont les colonnes autres que la $j$-ième sont nulles. Le lemme affirme qu'au moins un de ces espaces est nul. Sa négation fournit donc un choix de matrice non nulle pour **chaque** indice de colonne.

### Q9
> [!INDICATION]
> Écrire la condition de quasi-nilpotence pour une matrice à un seul coefficient.

#### Solution

Si $(a)\in V$, le vecteur de coordonnée $1$ est propre pour la valeur $a$. Cette valeur doit être nulle. Ainsi $V=\{0\}$ et son unique espace de colonne $C_1(V)$ est nul. C'est le cas initial du lemme.

### Q10
> [!INDICATION]
> Exprimer la dernière colonne comme l'image d'un vecteur fixé. Cela permet de justifier la structure de sous-espace avant d'étudier le spectre.

> [!INDICATION]
> Dans le déterminant caractéristique d'une matrice de $V^0$, développer suivant la dernière colonne.

#### Solution

Pour la suite de la partie, on suppose le lemme établi à l'ordre $n-1$ et on raisonne par l'absurde à l'ordre $n$ : tous les $C_j(V)$ sont supposés non nuls. Notons $V^0$ l'ensemble des matrices de $V$ de dernière colonne nulle. C'est le noyau dans $V$ de $M\mapsto Me_n$, donc un sous-espace. En prenant l'image par l'application linéaire qui extrait le bloc supérieur gauche, on obtient un sous-espace $K(V^0)$ de $M_{n-1}(\mathbb K)$.

Reste la propriété spectrale. Pour $M\in V^0$, on a
$$tI_n-M=\begin{pmatrix}tI_{n-1}-K(M)&0\\-L(M)&t\end{pmatrix}.$$
Le seul terme à considérer dans le développement suivant la dernière colonne est $t$, de cofacteur $\chi_{K(M)}(t)$. Toute racine de $\chi_{K(M)}$ est donc racine de $\chi_M$. Or ce dernier polynôme n'a aucune racine non nulle dans $\mathbb K$. Cela prouve que **$K(V^0)$ est quasi-nilpotent**.

> [!PIEGE]
> Un bloc principal d'une matrice quelconque n'hérite pas nécessairement de ses valeurs propres. Ici, c'est le bloc nul en haut à droite qui permet la factorisation du polynôme caractéristique.

### Q11
> [!INDICATION]
> Appliquer la récurrence à l'espace que Q10 vient de construire, puis conserver l'indice de colonne qu'elle fournit.

> [!INDICATION]
> Pour cet indice, partir d'une matrice non nulle choisie dans $C_j(V)$. Examiner d'abord son bloc supérieur gauche, puis sa dernière ligne.

#### Solution

Le lemme à l'ordre $n-1$ appliqué à $K(V^0)$ fournit $j\in\{1,\ldots,n-1\}$ tel que
$$C_j(K(V^0))=\{0\}.$$
En revanche, l'hypothèse d'absurde à l'ordre $n$ assure que $C_j(V)$ contient une matrice $M$ non nulle. Sa seule colonne éventuellement non nulle porte le numéro $j$. Puisque $j<n$, on a bien $M\in V^0$.

Après suppression de la dernière ligne et de la dernière colonne, $K(M)$ est encore nulle hors de la colonne $j$. Elle appartient donc à $C_j(K(V^0))$ et est nulle. Des coefficients de la colonne $j$ de $M$, il ne reste que le dernier : $m_{n,j}\ne0$ puisque $M\ne0$. Par stabilité de $V$ par multiplication scalaire,
$$\boxed{E_{n,j}=\frac{1}{m_{n,j}}M\in V}$$

### Q12
> [!INDICATION]
> Les images des vecteurs de base forment-elles encore une base ? Comment revenir de chacune de ces images au vecteur de départ ?

#### Solution

La famille $(e_{\sigma(1)},\ldots,e_{\sigma(n)})$ est la base canonique dans un autre ordre. L'application $u_\sigma$ envoyant une base sur une base, c'est un automorphisme. Sur chaque $e_k$, son inverse doit prendre la valeur $e_{\sigma^{-1}(k)}$. Comme une application linéaire est déterminée sur une base, on a **$u_\sigma^{-1}=u_{\sigma^{-1}}$.**

### Q13
> [!INDICATION]
> Lire la colonne $j$ comme la liste des coordonnées de l'image de $e_j$. Appliquer la même lecture à l'inverse.

#### Solution

La colonne $j$ doit représenter $e_{\sigma(j)}$ : elle porte un $1$ en ligne $\sigma(j)$ et des zéros ailleurs. Son coefficient en ligne $i$ est exactement $\delta_{i,\sigma(j)}$, ce qui identifie la matrice à $P_\sigma$.

Par Q12, sa matrice inverse dans la même base est $P_{\sigma^{-1}}$. On a donc
$$\boxed{(P_\sigma^{-1})_{i,j}=\delta_{i,\sigma^{-1}(j)}}$$
La condition $i=\sigma^{-1}(j)$ équivaut à $j=\sigma(i)$. Le coefficient obtenu est aussi celui de $P_\sigma$ en position $(j,i)$ : on retrouve $P_\sigma^{-1}=P_\sigma^\top$.

### Q14
> [!INDICATION]
> Appliquer les trois facteurs à $e_j$, de droite à gauche. Pour lire la ligne $i$, repérer à la fin le coefficient de $e_i$.

#### Solution

Écrivons $M=(m_{a,b})$. La multiplication par $P_\sigma$ sélectionne le vecteur $e_{\sigma(j)}$, puis $M$ utilise donc sa colonne $\sigma(j)$. Il reste à exprimer le résultat après application de $P_\sigma^{-1}$ :
$$\begin{aligned}
P_\sigma^{-1}MP_\sigma e_j
&=P_\sigma^{-1}\left(\sum_{k=1}^n m_{k,\sigma(j)}e_k\right)\\
&=\sum_{k=1}^n m_{k,\sigma(j)}e_{\sigma^{-1}(k)}\\
&=\sum_{i=1}^n m_{\sigma(i),\sigma(j)}e_i .
\end{aligned}$$
La dernière ligne utilise le changement d'indice $k=\sigma(i)$. Le coefficient cherché est donc
$$\boxed{(P_\sigma^{-1}MP_\sigma)_{i,j}=m_{\sigma(i),\sigma(j)}}$$

> [!METHODE]
> Pour lire la **nouvelle** case $(i,j)$, regarder l'**ancienne** case $(\sigma(i),\sigma(j))$. Dans le sens inverse, pour suivre un coefficient ancien jusqu'à sa nouvelle position, utiliser $\sigma^{-1}$.

### Q15
> [!INDICATION]
> Séparer les propriétés conservées par toute similitude de la propriété de support, qui utilise la formule particulière de Q14.

#### Solution

Notons $\Phi_\sigma(M)=P_\sigma^{-1}MP_\sigma$. C'est une bijection linéaire sur l'espace des matrices, de réciproque $\Phi_{\sigma^{-1}}$. L'image $V^\sigma$ est donc un sous-espace. Chaque $\Phi_\sigma(M)$ est semblable à $M$, donc a les mêmes valeurs propres dans $\mathbb K$. Cela donne la quasi-nilpotence de $V^\sigma$.

Pour les colonnes, Q14 indique que la colonne $k$ de $\Phi_\sigma(M)$ reprend la colonne $\sigma(k)$ de $M$, en réordonnant ses lignes. Elle est donc nulle si et seulement si la colonne $\sigma(k)$ était nulle. Quand $k$ parcourt les indices distincts de $j$, $\sigma(k)$ parcourt tous ceux distincts de $\sigma(j)$. On obtient l'identité
$$\boxed{C_j(V^\sigma)=\Phi_\sigma\bigl(C_{\sigma(j)}(V)\bigr)}$$
Cette identité vaut pour tout sous-espace $V$. Sous l'hypothèse d'absurde en cours, le membre de droite est non nul, car $\Phi_\sigma$ ne peut envoyer une matrice non nulle sur zéro. La propriété demandée est établie pour chaque $j$.

### Q16
> [!INDICATION]
> Q11 donne une information sur la dernière ligne. Changer l'ordre de la base pour que cette ligne corresponde à la ligne que l'on souhaite étudier.

> [!INDICATION]
> Appliquer Q11 dans l'espace transformé, puis revenir dans $V$ en faisant attention au sens de la conjugaison.

#### Solution

Soit $j$ la ligne prescrite dans $V$. Prenons $\sigma$ telle que $\sigma(n)=j$ : on peut échanger $n$ et $j$, ou prendre l'identité si $j=n$. D'après Q15, $V^\sigma$ possède toutes les propriétés de $V$ utilisées en Q11. Il existe donc $k<n$ tel que $E_{n,k}\in V^\sigma$.

Pour revenir à $V$, on applique l'inverse de $\Phi_\sigma$. La matrice obtenue envoie $e_{\sigma(k)}$ sur $e_{\sigma(n)}$ et tous les autres vecteurs de base sur zéro. C'est donc $E_{j,\sigma(k)}$, qui appartient à $V$. Enfin, $k\ne n$ entraîne $\sigma(k)\ne \sigma(n)$ par injectivité. On peut retenir **$f(j)=\sigma(k)\ne j$**, puis recommencer pour chaque ligne. On n'a pas besoin que les colonnes choisies pour deux lignes différentes soient différentes.

### Q17
> [!INDICATION]
> Partir de $1$ et surveiller la première répétition. Le cycle commence-t-il nécessairement au point de départ ?

#### Solution

Définissons $x_0=1$, puis $x_{r+1}=f(x_r)$. La liste $x_0,\ldots,x_n$ compte $n+1$ termes dans un ensemble de cardinal $n$. Soit $t$ le plus petit indice tel que $x_t$ ait déjà été rencontré. Les termes précédant $x_t$ sont deux à deux distincts : il y a donc un unique $s<t$ tel que $x_s=x_t$.

Gardons la liste de $x_s$ à $x_{t-1}$ inclus. Elle a $p=t-s$ termes distincts et chacun est envoyé sur le suivant, sauf le dernier dont l'image est précisément $x_s$. Ainsi le choix
$$j_k=x_{s+k-1}\qquad(1\le k\le p)$$
satisfait toutes les conditions. De plus, $p$ ne peut valoir $1$, car $f$ est sans point fixe.

> [!PIEGE]
> $f$ n'a pas été construite comme une permutation. La suite peut comporter des termes avant le cycle : rien ne garantit que l'on reviendra à $1$.

### Q18
> [!INDICATION]
> Mémoriser non seulement les indices déjà visités, mais aussi leur position dans la liste des visites. Quelle portion de cette liste faut-il conserver à l'arrêt ?

#### Solution

L'entrée `valeurs` est la liste $[f(1),\ldots,f(n)]$. On distingue les indices mathématiques, de $1$ à $n$, et les positions dans `chemin`, qui commencent à $0$. Le tableau `rang` réserve une case à chacun des indices mathématiques ; la case $0$ n'y sert pas.

```python
def cycle(valeurs):
    n = len(valeurs)
    rang = [-1] * (n + 1)
    chemin = []
    x = 1
    while rang[x] == -1:
        rang[x] = len(chemin)
        chemin.append(x)
        x = valeurs[x - 1]
    return chemin[rang[x]:]
```

Avant chaque test, `chemin` contient les termes déjà parcourus, sans répétition, et `x` est le terme à examiner. Si sa case vaut `-1`, il est nouveau : on enregistre sa position avant de l'ajouter. Sinon, `rang[x]` repère le début du cycle, alors que la dernière case de `chemin` contient son prédécesseur. La tranche renvoyée est donc la suite de Q17, **sans dupliquer le terme de fermeture**.

Il y a au plus $n$ ajouts. Avec cet accès direct par tableau, temps total et espace mémoire sont en $O(n)$.

### Q19
> [!INDICATION]
> Décrire l'action de $E_{a,b}$ sur les coordonnées d'un vecteur.

> [!INDICATION]
> Sur les indices du cycle, quelle répartition de coordonnées est inchangée lorsque l'on passe de chaque indice au suivant ?

#### Solution

Pour tout vecteur $X$, la matrice $E_{a,b}$ extrait $X_b$ et le place en position $a$ : le résultat est $X_b e_a$. Prenons le vecteur indicateur du cycle,
$$X=\sum_{k=1}^p e_{j_k}.$$
Les indices étant distincts, sa coordonnée en chaque $j_k$ vaut $1$ et il est non nul. Pour chaque $k$, l'indice $f(j_k)$ appartient aussi au cycle. Par conséquent,
$$\begin{aligned}
NX&=\sum_{k=1}^p X_{f(j_k)}e_{j_k}\\
&=\sum_{k=1}^p e_{j_k}\\
&=X.
\end{aligned}$$
On a exhibé un vecteur propre associé à $1$. Mais Q16 place chaque $E_{j_k,f(j_k)}$ dans $V$, et **c'est la structure d'espace vectoriel** qui place leur somme $N$ dans $V$. La contradiction avec la quasi-nilpotence prouve qu'au moins un $C_j(V)$ est nul. Avec Q9, cela termine la récurrence et démontre le lemme.

## Partie D — Cas général

On initialise une nouvelle récurrence : pour $n=1$, Q9 donne une dimension nulle, comme voulu. À l'ordre $n\ge2$, on suppose la borne de dimension acquise à l'ordre $n-1$. Le sous-espace $W$ est défini par $L(M)=0$ : on annule la ligne inférieure gauche, et non la dernière colonne comme dans $V^0$.

### Q20
> [!INDICATION]
> Appliquer le théorème du rang à l'application qui extrait $L(M)$. Il reste ensuite à compter les paramètres dans son noyau.

> [!INDICATION]
> Pour une matrice de ce noyau, quelles colonnes peuvent subsister si son bloc $K(M)$ est nul lui aussi ?

#### Solution

Comme $L$ est définie sur $V$ et que $W=\ker L$, le théorème du rang fournit
$$\dim V=\dim L(V)+\dim W.$$
Le premier terme est majoré par $n-1$, nombre de coefficients de la ligne extraite. Pour le second, étudions $K|_W$. Un élément de son noyau a la forme
$$M=\begin{pmatrix}0&R(M)\\0&a(M)\end{pmatrix}.$$
Ses $n-1$ premières colonnes sont nulles : il appartient à $C_n(V)$. Réciproquement, toute matrice de $C_n(V)$ a ses blocs $L(M)$ et $K(M)$ nuls ; elle est bien dans ce noyau.

Au total, les deux applications du théorème du rang donnent l'identité
$$\dim V=\dim L(V)+\dim K(W)+\dim C_n(V).$$
L'hypothèse $C_n(V)=\{0\}$ supprime le dernier terme. C'est exactement ce qui permet la majoration
$$\boxed{\dim V\le\dim K(W)+(n-1)}$$

### Q21
> [!INDICATION]
> Avant d'employer l'hypothèse de récurrence, vérifier la propriété spectrale du bloc $K(M)$ pour $M\in W$. Quel bloc nul rend cette vérification possible ?

#### Solution

Pour $M\in W$, la forme par blocs est cette fois
$$M=\begin{pmatrix}K(M)&R(M)\\0&a(M)\end{pmatrix}.$$
En développant le déterminant caractéristique suivant la dernière ligne, on obtient
$$\chi_M(t)=(t-a(M))\chi_{K(M)}(t).$$
En particulier, $a(M)$ est une valeur propre dans $\mathbb K$ et vaut donc zéro. Surtout, toute valeur propre dans $\mathbb K$ du bloc $K(M)$ serait valeur propre de $M$, si bien qu'elle ne peut être non nulle. L'ensemble $K(W)$ est une image linéaire de sous-espace, donc un sous-espace, et l'on vient de vérifier sa quasi-nilpotence.

L'hypothèse de récurrence s'applique désormais à $K(W)$, dont les matrices sont d'ordre $n-1$. En combinant sa borne avec Q20, on obtient
$$\begin{aligned}
\dim V&\le\frac{(n-1)(n-2)}2+(n-1)\\
&=\frac{n(n-1)}2.
\end{aligned}$$
La conclusion est démontrée sous la seule hypothèse supplémentaire $C_n(V)=\{0\}$.

### Q22
> [!INDICATION]
> Le lemme des colonnes fournit un indice, pas nécessairement le dernier. Réutiliser l'identité de Q15 pour mettre cet indice à la place requise par Q21.

#### Solution

Le lemme donne $j$ tel que $C_j(V)=\{0\}$. Prenons une permutation vérifiant $\sigma(n)=j$ et posons $V^\sigma=P_\sigma^{-1}VP_\sigma$. D'après l'identité de transport de Q15, la nouvelle colonne $n$ correspond à l'ancienne colonne $j$ :
$$C_n(V^\sigma)=P_\sigma^{-1}C_j(V)P_\sigma.$$
Ce sous-espace est donc nul. De plus, la conjugaison conserve la quasi-nilpotence et, étant un isomorphisme de $V$ sur $V^\sigma$, elle conserve la dimension. Appliquons Q21 à $V^\sigma$ et reportons la borne sur $V$ :
$$\boxed{\dim V\le\frac{n(n-1)}2}$$
Le passage de l'ordre $n-1$ à l'ordre $n$ est établi sans restriction sur la position de la colonne. Avec l'initialisation à l'ordre $1$, la preuve est complète.

> [!PIEGE]
> Permuter uniquement les colonnes placerait la bonne colonne en dernier, mais ne préserverait pas nécessairement les valeurs propres. Il faut permuter aussi les lignes, par **conjugaison**.

## Bilan

- **Distinguer corps et spectre.** Sur $\mathbb C$, une matrice quasi-nilpotente est trigonalisable avec diagonale nulle, puisque son polynôme caractéristique est scindé et n'a que zéro pour racine. Elle est donc nilpotente. La matrice réelle $D$ montre pourquoi ce raccourci ne peut fonder la preuve générale.
- **Justifier le passage à un bloc.** En Q10, c'est la dernière colonne nulle qui permet de factoriser le déterminant ; en Q21, c'est la ligne $L(M)$ nulle. Dans les deux cas, la factorisation donne précisément l'inclusion de spectres nécessaire à la récurrence.
- **Retenir le rôle du lemme.** Son intérêt dimensionnel se lit en Q20 : $C_n(V)$ est exactement le noyau qui empêche de remplacer $\dim W$ par $\dim K(W)$. Le lemme et le changement de base permettent de supprimer ce terme.
- **Distinguer borne et classification.** La borne $n(n-1)/2$ est atteinte par les triangulaires supérieures strictes. Sur $\mathbb R$, les antisymétriques ont également cette dimension, un coefficient par paire $i<j$. Pour $n\ge2$, l'égalité des dimensions n'impose pas la similitude des deux espaces.
