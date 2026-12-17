# ENS PC — Informatique 2007 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Graphes et jeux à deux joueurs** est l’épreuve de quatre heures des ENS de Paris et Lyon pour le groupe I de PC. La première partie calcule les distances dans un graphe orienté pondéré. La seconde construit des stratégies qui ne dépendent que du sommet courant, pour trois conditions de gain successives.

Les tableaux sont indexés à partir de 1. On adopte l’arithmétique de l’énoncé sur $\mathbb Z\cup\{\infty\}$. L’absence de cycle strictement négatif est supposée dans la première partie, sauf en Q1.10.

## 1 — Chemins optimaux

### Q1.1
#### Solution

Entre deux occurrences d’un même sommet, on peut supprimer le cycle parcouru. Son poids est positif ou nul, éventuellement infini. La suppression conserve les extrémités, diminue strictement la longueur et n’augmente pas le poids.

Tout chemin de $s$ à $t$ se réduit ainsi à un chemin sans répétition, de longueur au plus $n-1$, éventuellement trivial. Si $P_{s\leadsto t}$ est non vide, les chemins ainsi réduits forment un ensemble fini non vide. **Leur poids minimal est atteint et minore le poids de tout chemin de $s$ à $t$.** Il vaut éventuellement $\infty$.

### Q1.2
#### Solution

Dans l’ordre des sommets de la figure 1, la matrice des poids directs, complétée par les chemins triviaux, vaut

$$
W=\begin{pmatrix}
0&3&\infty&\infty\\
0&0&\infty&2\\
-1&-2&0&-1\\
-3&\infty&1&0
\end{pmatrix}.
$$

Notons $B_p$ la matrice des minima avec au plus $p$ arêtes. Partant de $B_1=W$, on minimise sur le sommet $u$ précédant la dernière arête. La diagonale nulle permet de ne rien ajouter en prenant $u=t$. D’où

$$
B_{p+1}(s,t)=\min_u\bigl(B_p(s,u)+W_{u,t}\bigr).
$$

Pour deux arêtes au plus, on trouve

$$
B_2=\begin{pmatrix}
0&3&\infty&5\\
-1&0&3&2\\
-4&-2&0&-1\\
-3&-1&1&0
\end{pmatrix}.
$$

Par exemple, $3\to4\to1$ a pour poids $-4$. Au troisième passage, seul le coefficient de ligne 1 et de colonne 3 s’améliore, par $1\to2\to4\to3$. D’après Q1.1, trois arêtes suffisent. Ainsi

$$
\boxed{D^w=\begin{pmatrix}
0&3&6&5\\
-1&0&3&2\\
-4&-2&0&-1\\
-3&-1&1&0
\end{pmatrix}}.
$$

### Q1.3
#### Solution

```text
fonction Produit(M, N, n)
    créer P de taille n × n
    pour s de 1 à n
        pour t de 1 à n
            v ← ∞
            pour u de 1 à n
                v ← min(v, M[s][u] + N[u][t])
            P[s][t] ← v
    renvoyer P
```

Après le traitement de $u$, la variable $v$ contient le minimum pour les indices de 1 à $u$. À la fin, c’est le coefficient voulu de $M*N$. Les $n^2$ cases demandent chacune $n$ opérations de mise à jour de coût constant, soit **un temps en $O(n^3)$** et un espace de $O(n^2)$ pour le résultat.

### Q1.4
#### Solution

Si $w(\sigma)$ est fini, un chemin $\tau'$ de mêmes extrémités que $\tau$ et de poids strictement inférieur donnerait par concaténation

$$
w(\sigma_1\circ\tau'\circ\sigma_2)<w(\sigma).
$$

L’optimalité de $\sigma$ l’exclut. **Tout sous-chemin d’un chemin optimal de poids fini est donc optimal.**

Au sens littéral des conditions (1) et (2), une arête peut avoir un poids infini. Considérons les seules arêtes $1\to2$ de poids $\infty$, $2\to3$ de poids 2 et les deux arêtes de $2\to4\to3$ de poids nul. Le graphe est acyclique. Le chemin $(1,2,3)$ est optimal puisque tout chemin de 1 à 3 pèse $\infty$. Son suffixe $(2,3)$ ne l’est pas. **L’affirmation générale est donc fausse si l’on autorise ces arêtes.**

### Q1.5
#### Solution

On définit $W^{*0}$ par des zéros sur la diagonale et des $\infty$ ailleurs. Pour $p$ naturel, on pose

$$
W^{*(p+1)}=W^{*p}*W.
$$

Le coefficient d’indices $s,t$ de $W^{*p}$ est le poids minimal pour une longueur au plus $p$, avec la convention du minimum vide. C’est vrai au rang zéro. Au rang suivant, un chemin de longueur au plus $p$ peut rester inchangé grâce à $W_{t,t}=0$. Un chemin de longueur $p+1$ se décompose en un préfixe de longueur $p$ et une dernière arête. Le produit teste le coût minimal de chaque préfixe augmenté du poids du dernier pas. Réciproquement, chaque somme finie retenue par le produit décrit l’une de ces constructions. En l’absence de candidat fini, le minimum vaut $\infty$.

La borne de Q1.1 donne, y compris pour un seul sommet,

$$
\boxed{D^w=W^{*(n-1)}}.
$$

### Q1.6
#### Solution

```text
fonction Distances(W, n)
    B ← copie de W
    p ← 1
    tant que p < n - 1
        B ← Produit(B, B, n)
        p ← 2 × p
    renvoyer B
```

À l’entrée de la boucle, $B$ donne les poids minimaux pour des chemins d’au plus $p$ arêtes. Tout chemin de longueur au plus $2p$ se coupe après $p$ arêtes, ou à son extrémité s’il est plus court, en deux chemins de longueur au plus $p$. Réciproquement, la concaténation de deux tels chemins a longueur au plus $2p$. Le produit calcule donc les minima pour cette nouvelle borne.

À la sortie, $p\ge n-1$, ce qui suffit par Q1.1. Le doublement impose $O(\log n)$ produits de coût cubique, donc **$O(n^3\log n)$ opérations** et $O(n^2)$ cases mémoire. Pour $n=1$ ou $n=2$, la copie initiale convient déjà.

### Q1.7
#### Solution

Sans sommet intermédiaire, seuls sont disponibles le chemin trivial ou une arête directe. Ainsi

$$
\boxed{d^w_0(s,t)=w(s,t)}.
$$

Pour $u$ entre 1 et $n$, on a

$$
\boxed{d^w_u(s,t)=\min\bigl(d^w_{u-1}(s,t),\ d^w_{u-1}(s,u)+d^w_{u-1}(u,t)\bigr)}.
$$

En effet, effacer des cycles n’introduit aucun intermédiaire. Tout chemin admissible se réduit donc sans surcoût à un chemin qui évite $u$ à l’intérieur ou le rencontre une seule fois à l’intérieur. Dans le second cas, la coupure en $u$ donne deux chemins admissibles au rang précédent. Le membre de droite minore donc tous les poids admissibles.

Inversement, chaque candidat fini est réalisé par un chemin admissible, directement ou par concaténation en $u$. Si les deux valent $\infty$, la minoration suffit.

### Q1.8
#### Solution

Initialiser $D$ à $W$. Pour $u$ de 1 à $n$, remplir une seconde matrice $E$ pour toutes les paires $s,t$ par

$$
E_{s,t}=\min(D_{s,t},D_{s,u}+D_{u,t}).
$$

Échanger ensuite les rôles de $D$ et $E$. Par Q1.7, après le passage $u$, la matrice $D$ contient les $d^w_u(s,t)$. À la fin, tous les intermédiaires sont permis. **La matrice renvoyée est $D^w$.** Les $n$ passages sur $n^2$ cases coûtent $O(n^3)$ en temps et les deux matrices occupent $O(n^2)$ cases.

### Q1.9
#### Solution

Si $s=t$, renvoyer la liste $[s]$. Sinon, calculer $D^w$ par Q1.8 et poser $h(x)=d^w(x,t)$. Si $h(s)$ est fini, ignorer la diagonale de $W$, qui représente aussi les chemins triviaux. Conserver les arcs $x\to y$ de poids fini entre sommets distincts de valeurs $h$ finies qui vérifient

$$
h(x)=w(x,y)+h(y).
$$

Par Q1.1, il existe un chemin optimal de $s$ à $t$ sans répétition. Tous ses suffixes sont optimaux par Q1.4, donc toutes ses arêtes passent le test. Réciproquement, sur tout chemin conservé de $s$ à $t$, la somme des différences $h(x)-h(y)$ se télescope. Le coût vaut $h(s)$ puisque $h(t)=0$.

Parcourir ce graphe à rebours depuis $t$. Lors de la première découverte de $x$ à partir de $y$, enregistrer $y$ comme suivant de $x$. Partant de $s$, suivre ces pointeurs jusqu’à $t$ et renvoyer la liste obtenue. Les dates de découverte décroissent strictement, même en présence de cycles de poids nul. Le parcours coûte $O(n^2)$, soit **$O(n^3)$ au total**.

Si $h(s)$ est infini et que toutes les arêtes sont de poids fini, **renvoyer la liste vide**. Au sens littéral du sujet, **$W$ seul ne suffit pas**. Sur deux sommets, le graphe sans arête et celui dont l’unique arête est $1\to2$ de poids $\infty$ ont la même matrice. Les réponses de 1 à 2 sont respectivement la liste vide et $[1,2]$. Si l’adjacence est fournie en plus, un parcours ordinaire retrouve un chemin quand il en existe un. Tout tel chemin est alors optimal.

### Q1.10
#### Solution

Exécuter la récurrence de Q1.8 sans supposer qu’elle calcule des distances. **Répondre oui si et seulement si un terme diagonal final est strictement négatif.**

Chaque coefficient fini reste le poids d’un chemin réel, trivial ou direct à l’initialisation, conservé ou obtenu par concaténation ensuite. Une diagonale négative atteste donc un cycle négatif.

Réciproquement, choisir un cycle négatif de longueur minimale. Il ne répète aucun sommet en dehors de ses extrémités, car une répétition supplémentaire le scinderait en deux cycles plus courts dont l’un serait négatif. Après le passage $u$, le coefficient calculé est inférieur ou égal au poids de tout chemin sans répétition intérieure dont les intermédiaires ont des numéros au plus $u$. Au rang zéro, cette inégalité résulte de la définition de $W$. Si le sommet $u$ est absent de l’intérieur du chemin, la mise à jour ne peut augmenter la valeur obtenue au rang précédent. Sinon, la coupure à son unique occurrence intérieure donne deux chemins du rang précédent. La somme des deux coefficients, majorée par le poids du chemin par hypothèse de récurrence, est l’un des candidats du minimum. Cette preuve s’applique au cycle choisi. Au dernier passage, le terme diagonal de son origine est donc négatif.

Le calcul puis le balayage de la diagonale coûtent **$O(n^3)$**.

## 2 — Jeux sur une arène

Une stratégie fixe un successeur à chaque sommet du joueur. On complète tout choix partiel par des coups légaux arbitraires aux sommets restants. On note $\operatorname{Succ}(s)$ l’ensemble des successeurs de $s$ et $m$ le nombre d’arêtes. Chaque sommet a un successeur, donc $m\ge n$.

### Q2.1.1
#### Solution

**Le jeu est positionnel.** Le joueur 0 choisit $f_0(1)=2$. Le joueur 1 doit renvoyer chacun des sommets 0 et 2 vers 1. Depuis 1 ou 2, le jeton alterne alors entre ces deux sommets. Depuis 0, la visite interdite a déjà eu lieu. Ainsi

$$
\boxed{R_0=\{1,2\}}.
$$

$$
\boxed{R_1=\{0\}}.
$$

### Q2.1.2
#### Solution

Depuis 1, toute stratégie du joueur 0 choisit toujours le même voisin. L’autre voisin n’est jamais visité. Le joueur 0 n’a donc aucune stratégie gagnante depuis 1.

L’unique stratégie du joueur 1 est compatible avec la répétition de $1,0,1,2$, qui visite les deux extrémités infiniment souvent. Elle n’est donc pas gagnante depuis 1 non plus. **Le jeu n’est pas positionnel**, puisque 1 ne peut appartenir à aucune des deux régions.

### Q2.2
#### Solution

Depuis un sommet de $R_0\cap R_1$, appliquer la stratégie gagnante du propriétaire à chaque coup. On construit une partie infinie compatible avec les deux stratégies. Elle devrait appartenir à $\mathcal W$ et à son complément, ce qui est impossible. Ainsi

$$
\boxed{R_0\cap R_1=\varnothing}.
$$

## 2.1 — Jeux d’accessibilité

### Q2.3
#### Solution

Ici, $S_1$ est vide. Notons $\delta(s)$ la longueur minimale d’un chemin de $s$ à un sommet de $T$, ou $\infty$ en l’absence de chemin. Tout sommet de $X_0$ a une distance finie, puisque la stratégie gagnante conduit à une visite de $T$.

En chaque sommet de distance finie strictement positive, choisir le premier pas d’un chemin de longueur minimale. Il vérifie

$$
\delta(f_0(s))=\delta(s)-1.
$$

La distance atteint donc zéro. Cette règle fournit **une stratégie commune gagnante sur $X_0$** et montre que $X_0$ est exactement l’ensemble des sommets de distance finie.

### Q2.4
#### Solution

```text
fonction StrategieMatrice(V, T, n)
    créer une file vide Q
    pour s de 1 à n
        vu[s] ← faux
        F[s] ← premier t de 1 à n tel que V[s][t] = 1
    pour t dans T
        vu[t] ← vrai
        enfiler(Q, t)
    tant que Q non vide
        t ← défiler(Q)
        pour s de 1 à n
            si V[s][t] = 1 et non vu[s]
                vu[s] ← vrai
                F[s] ← t
                enfiler(Q, s)
    renvoyer F
```

On parcourt le graphe transposé depuis $T$. Les sommets marqués sont exactement ceux qui peuvent atteindre $T$, par remontée des chemins. Hors de $T$, chaque sommet marqué pointe vers un sommet marqué avant lui. On atteint donc $T$. L’initialisation fournit un coup légal partout ailleurs. Chaque ligne est examinée au plus une fois à l’initialisation, chaque colonne au plus une fois au parcours, soit **$O(n^2)$ opérations**.

### Q2.5
#### Solution

```text
fonction StrategieListes(Succ, T, n)
    créer une file vide Q
    pour s de 1 à n
        Pred[s] ← liste vide
        vu[s] ← faux
        F[s] ← tête(Succ[s])
    pour s de 1 à n
        pour t dans Succ[s]
            ajouter s en tête de Pred[t]
    pour t dans T
        vu[t] ← vrai
        enfiler(Q, t)
    tant que Q non vide
        t ← défiler(Q)
        pour s dans Pred[t]
            si non vu[s]
                vu[s] ← vrai
                F[s] ← t
                enfiler(Q, s)
    renvoyer F
```

La liste `Pred[t]` contient exactement les sommets repérés dans la colonne $t$ en Q2.4. La preuve de correction est donc inchangée. Chaque arête est lue une fois à la construction, puis au plus une fois au parcours. Avec l’initialisation, cela donne $O(n+m)$, soit **$O(m)$**.

### Q2.6.1
#### Solution

Pour $s$ dans $\operatorname{Attr}(T)$, soit $r(s)$ le premier indice $i$ pour lequel $s$ appartient à $\operatorname{Attr}_i(T)$. À rang strictement positif, un sommet du joueur 0 admet un successeur de rang strictement inférieur, que l’on choisit. À rang strictement positif chez le joueur 1, tous les successeurs sont de rang strictement inférieur.

Toute partie conforme atteint donc le rang zéro en au plus $r(s)$ coups. **Le joueur 0 gagne sur $R_0=\operatorname{Attr}(T)$.**

### Q2.6.2
#### Solution

La suite croissante des approximations de l’attracteur se stabilise par finitude. Hors de l’attracteur, un sommet du joueur 0 n’a aucun successeur dans l’attracteur, et un sommet du joueur 1 a au moins un successeur à l’extérieur. Sinon, ces sommets seraient ajoutés au pas suivant.

Le joueur 1 choisit un tel successeur extérieur. La partie reste dans $R_1=S\setminus\operatorname{Attr}(T)$ et évite donc $T$. **Le joueur 1 gagne sur $R_1$ et le jeu est positionnel.**

### Q2.7
#### Solution

Construire les listes de prédécesseurs comme en Q2.5. Initialiser pour chaque sommet du joueur 1 un compteur égal à son nombre de successeurs. Marquer et enfiler tous les sommets de $T$. À chaque retrait de $t$, examiner ses prédécesseurs $s$ encore non marqués.

- Si $s$ appartient au joueur 0, le marquer, poser $f_0(s)=t$ et l’enfiler.
- Si $s$ appartient au joueur 1, décrémenter son compteur. Le marquer et l’enfiler lorsque le compteur tombe à zéro.

Après le traitement de chaque sommet retiré, le compteur d’un sommet non marqué de 1 dénombre les successeurs de ce dernier qui n’ont pas encore été traités. Lors d’un marquage hors de $T$, le successeur choisi chez 0 ou tous les successeurs chez 1 ont donc été marqués plus tôt. Cela prouve à la fois l’appartenance à l’attracteur et la victoire par décroissance de la date de marquage.

À l’arrêt, l’ensemble marqué contient $T$ et est stable par les règles d’attraction. Il contient donc chaque $\operatorname{Attr}_i(T)$. **L’ensemble obtenu est exactement l’attracteur et les choix enregistrés y sont gagnants.** Chaque arête est examinée un nombre borné de fois, soit **$O(m)$** opérations.

### Q2.8
#### Solution

Les $2ab$ sommets sont répartis entre les deux joueurs par leur troisième coordonnée. Si $x\ne y$, soustraire une fois le plus petit entier du plus grand donne un successeur légal. Si $x=y$, le seul coup est la boucle, définie pour $x$ de 1 à $\min(a,b)$. **L’arène et la condition de gain sont donc bien définies.**

Hors des boucles, la somme $x+y$ décroît strictement. Toute partie finit donc sur une boucle, où $z$ reste inchangé. **Le joueur 0 gagne exactement quand la valeur finale de $z$ est 1.**

### Q2.8.1
#### Solution

Posons $r=\max(x,y)/\min(x,y)$ et $\varphi=(1+\sqrt5)/2$. Puisque $r\ge1$, la quantité $r-1/r$ est positive ou nulle et sa partie entière est $\gamma(x,y)$. Elle est strictement inférieure à 1 si et seulement si

$$
r^2-r-1<0.
$$

La seule racine positive du trinôme est $\varphi$. Ainsi $\gamma(x,y)$ est nul exactement lorsque $r<\varphi$.

Si $\gamma(x,y)\ne0$, on a $r>\varphi$ par irrationalité de $\varphi$. Soustrayons du plus grand le plus petit multiplié par

$$
\boxed{q=\left\lfloor r-\frac1\varphi\right\rfloor}.
$$

L’identité $\varphi-1/\varphi=1$ assure que $q$ est au moins 1. Le quotient de la coordonnée modifiée par l’autre vaut $r-q$. Il est strictement supérieur à $1/\varphi$ par irrationalité de cette borne, et strictement inférieur à $\varphi$ par définition de la partie entière. Le coup est légal. Ce quotient et son inverse sont inférieurs à $\varphi$, donc **$\gamma(x',y')=0$**.

### Q2.8.2
#### Solution

Si $x=y$, aucun coup ne change $z$. Sinon, pour $\gamma(x,y)=0$, le rapport $r$ est strictement compris entre 1 et $\varphi$, donc inférieur à 2. On peut donc retrancher le plus petit des deux entiers une seule fois. La coordonnée modifiée devient la plus petite et

$$
r'=\frac1{r-1}.
$$

Comme $r-1<1/\varphi$, on a $r'>\varphi$. Ainsi **tout coup changeant le joueur donne $\gamma(x',y')\ne0$**.

### Q2.8.3
#### Solution

Chaque joueur peut appliquer la règle de Q2.8.1 dès que $\gamma$ est non nul à son tour. Notons $A_0$ la classe des sommets où $z=0$ et $\gamma(x,y)\ne0$. Notons $B_0$ celle où $z=1$ et $\gamma(x,y)=0$. Alors

$$
\boxed{R_0=A_0\cup B_0}.
$$

Le choix de 0 mène de la première classe à la seconde. Par Q2.8.2, tout coup de 1 dans la seconde classe ramène à la première ou reste sur la boucle. La boucle finale a donc $z=1$ et le joueur 0 gagne.

Dans le complément, le joueur 1 peut de même donner une position de $\gamma$ nul à 0. Tout coup de 0 lui rend alors une position de $\gamma$ non nul ou reste sur une boucle de troisième coordonnée 0. Le joueur 1 gagne donc dans le complément. **La région annoncée est exacte.**

## 2.2 — Jeux d’accessibilité répétée

### Q2.9
#### Solution

Quand $S_1$ est vide, **un sommet est gagnant si et seulement s’il permet d’atteindre un sommet de $T$ situé sur un cycle non trivial**. En effet, une partie gagnante passe deux fois par un même sommet de $T$ puisque $T$ est fini. Entre ces deux passages, elle décrit un cycle non trivial. Réciproquement, si une telle cible est accessible, prendre un retour à cette cible de longueur strictement positive minimale. Ce cycle est simple car toute répétition supplémentaire donnerait un retour plus court. Choisir ensuite un plus court chemin d’accès à l’ensemble des sommets du cycle. Ce chemin ne rencontre le cycle qu’à son extrémité. Le suivre puis tourner sur le cycle définit des choix positionnels cohérents.

Avec les poids donnés, une entrée finie de $D^w$ indique l’existence d’un chemin. Pour chaque $t$ de $T$, chercher un $u$ tel que $V_G[t][u]=1$ et $d^w(u,t)<\infty$. C’est le critère d’un retour après au moins une arête, boucle comprise. En cas de succès, ajouter à $X_0$ tous les $s$ tels que $d^w(s,t)<\infty$.

Deux balayages de $n$ sommets par cible et un tableau de marquage donnent un coût total de **$O(n|T|)$**. Si $T$ est vide, renvoyer aussitôt l’ensemble vide.

### Q2.10
#### Solution

Construire une fois les listes de prédécesseurs. Pour chaque cible $t$, parcourir le graphe transposé depuis $t$ et noter $P_t$ l’ensemble atteint, qui contient exactement les sommets pouvant rejoindre $t$. Si la liste des successeurs de $t$ rencontre $P_t$, réunir $P_t$ à la réponse, initialement vide.

Le test caractérise les cibles sur un cycle non trivial, ce qui donne $X_0$ par Q2.9. Les marquages, le parcours, le test et la réunion coûtent $O(n+m)$ par cible, soit **$O(m|T|)$ au total** puisque $m\ge n$. Pour $T$ vide, retourner l’ensemble vide avant tout parcours.

### Q2.11.1
#### Solution

Notons $P(Y)$ l’ensemble des sommets du joueur 0 ayant au moins un successeur dans $Y$, réuni aux sommets du joueur 1 dont tous les successeurs sont dans $Y$. L’opérateur $P$ est croissant pour l’inclusion. La récurrence de l’énoncé donne

$$
X\cup\operatorname{Attr}^+_i(X)=\operatorname{Attr}_i(X).
$$

En effet, au rang zéro les deux membres valent $X$, puis on adjoint à chacun les prédécesseurs au sens de $P$ du même ensemble. Ainsi, tout sommet nouvellement admis dans $\operatorname{Attr}^+_{i+1}(X)$ appartient à $P(\operatorname{Attr}_i(X))$. Réciproquement, à stabilisation de l’attracteur ordinaire, tous les éléments de $P(\operatorname{Attr}(X))$ sont admis au pas suivant. Donc

$$
\boxed{\operatorname{Attr}^+(X)=P(\operatorname{Attr}(X))}.
$$

Sur $S_0$, cela garantit **au moins un successeur dans $\operatorname{Attr}(X)$**.

### Q2.11.2
#### Solution

Soit $s$ dans $\operatorname{Attr}^+(X)\cap S_1$. Au premier rang d’admission de $s$, tous ses successeurs sont dans l’union de $X$ et de l’attracteur positif du rang précédent. Par Q2.11.1, cette union est incluse dans l’attracteur ordinaire. Ainsi

$$
\boxed{\operatorname{Succ}(s)\subseteq\operatorname{Attr}(X)}.
$$

### Q2.12
#### Solution

Abrégeons $W_i(T)$ en $W_i$. L’application qui à $Y$ associe $T\cap\operatorname{Attr}^+(Y)$ est croissante par les règles de construction. Comme $W_1\subseteq W_0$, les $W_i$ décroissent par récurrence. Ils se stabilisent sur leur intersection $W(T)$, notée $W$ dans cette question et la suivante. On a

$$
W=T\cap\operatorname{Attr}^+(W).
$$

Dans $\operatorname{Attr}(W)\setminus W$, le joueur 0 choisit un coup de rang décroissant vers $W$ comme en Q2.6.1. Sur $W$, il choisit un successeur de $\operatorname{Attr}(W)$, possible par Q2.11.1. Aux sommets de $W$ du joueur 1, tous les coups ont cette propriété par Q2.11.2.

Une première visite de $W$ est donc assurée, puis après chaque visite, un coup et une nouvelle descente éventuelle assurent une visite strictement ultérieure. Comme $W\subseteq T$, **le joueur 0 gagne depuis $\operatorname{Attr}(W)$**.

### Q2.13
#### Solution

Posons $C_i=S\setminus\operatorname{Attr}(W_i)$. Ces ensembles croissent et leur réunion est $S\setminus\operatorname{Attr}(W)$ par stabilisation. À chaque sommet $s$ de cette réunion, attribuons le plus petit indice $i$ tel que $s\in C_i$.

- Si $s$ est hors de $T$, le joueur 1 maintient la partie dans $C_i$ par Q2.6.2 appliquée à $W_i$. Chez 0, tout coup y reste.
- Si $s$ appartient à $T$, alors $i\ge1$ car $W_0=T$. Comme $s\notin W_i$, il est hors de $\operatorname{Attr}^+(W_{i-1})$. Par l’égalité de Q2.11.1, le joueur 1 peut choisir un successeur dans $C_{i-1}$, et chez 0 tous les successeurs y sont.

Ces prescriptions dépendent uniquement de $s$. L’indice ne croît jamais et décroît strictement à chaque départ de $T$. Les visites de $T$ sont donc en nombre fini. **Le joueur 1 gagne sur tout le complément de $\operatorname{Attr}(W)$.**

## 2.3 — Jeux de parité

Les couleurs sont en nombre fini. Au-delà des dernières apparitions des couleurs vues un nombre fini de fois, chaque suffixe a pour maximum la plus grande couleur vue infiniment souvent. La limite supérieure $v(\sigma)$ vaut donc cette couleur. Elle est inchangée par ajout ou suppression d’un préfixe fini.

### Q2.14
#### Solution

Nommons $a,b,c$ les sommets de la ligne supérieure de gauche à droite, puis $d,e,f,g$ ceux de la ligne inférieure, dans le même sens.

| Sommet | $a$ | $b$ | $c$ | $d$ | $e$ | $f$ | $g$ |
|---|---|---|---|---|---|---|---|
| Couleur | 8 | 3 | 2 | 5 | 2 | 1 | 3 |
| Joueur | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| Successeurs | $b,d,f$ | $a,c$ | $b,f,g$ | $e$ | $a,d,f$ | $g$ | $c,f$ |

Le joueur 0 choisit $a\to d$, $e\to a$ et $c\to b$. Le coup $d\to e$ est forcé. Depuis $a,d,e$, la partie tourne sur un cycle de couleur maximale 8. Donc

$$
\boxed{R_0=\{a,d,e\}}.
$$

Le joueur 1 choisit $b\to c$ et $g\to f$. Ses deux autres coups, $d\to e$ et $f\to g$, sont forcés. Depuis $b,c,f,g$, la partie alterne entre $b$ et $c$ tant qu’elle reste en haut. Si elle passe en bas, elle alterne entre $f$ et $g$. Dans les deux cas, la plus grande couleur récurrente est 3. Donc

$$
\boxed{R_1=\{b,c,f,g\}}.
$$

Ces stratégies communes couvrent l’arène. L’argument de Q2.2 exclut tout autre sommet gagnant pour chacun.

### Q2.15
#### Solution

Sur la réunion des $F_i$, donner priorité au plus petit indice disponible. En posant $j(x)=\min\{i\mid x\in F_i\}$, on choisit

$$
\boxed{f(x)=f_{j(x)}(x)}.
$$

Ailleurs dans $S_0$, choisir un coup légal quelconque. Considérons une $f$-partie issue de $s_i$. Son premier sommet du joueur 0, s’il existe, appartient à $F_i$, car tous les coups précédents sont ceux de 1.

À un sommet $x$ d’indice choisi $j$, il existe un préfixe conforme à $f_j$ de $s_j$ à $x$. On peut lui adjoindre le coup prescrit et les coups de 1 jusqu’au prochain sommet du joueur 0. S’il existe, ce prochain sommet appartient à $F_j$, car le préfixe se prolonge en une partie conforme à $f_j$. La suite des indices choisis est donc décroissante au sens large.

S’il y a une infinité de choix de 0, les indices finissent par se stabiliser. À partir de là, le suffixe est conforme à une même stratégie $f_j$ et se raccorde au préfixe témoin depuis $s_j$. S’il y a un dernier choix de 0, le même raisonnement s’applique à ce choix et à toute la suite. S’il n’y en a aucun, la partie est déjà conforme à $f_i$. La parité ignore le préfixe fini, donc **$f$ gagne depuis tout $X_0$**. La preuve vaut aussi en échangeant les joueurs.

### Q2.16
#### Solution

Si $k=0$, toute partie a pour valeur zéro. **Le joueur 0 gagne sur $S$ et la région du joueur 1 est vide.** Des stratégies légales quelconques conviennent.

### Q2.17
#### Solution

Par Q2.15, le joueur 1 dispose d’une stratégie $g$ gagnante depuis tout $U_1$. Toute partie conforme à $g$ issue de $U_1$ y reste. En effet, à tout sommet atteint, chaque continuation conforme se raccorde au préfixe parcouru. Elle est donc gagnante pour 1, ce qui place ce sommet dans $U_1$.

En un sommet de $U_0$ du joueur 1, aucun coup ne mène à $U_1$. Sinon, le jouer puis appliquer $g$ donnerait une stratégie gagnante en ce sommet. En un sommet de $U_0$ du joueur 0, au moins un coup reste dans $U_0$, sinon $g$ gagnerait après n’importe quel premier coup.

Le graphe induit sur $U_0$ conserve donc au moins un successeur par sommet. Les ensembles $S_0\cap U_0$ et $S_1\cap U_0$ forment encore une partition de $U_0$. **Si $U_0$ est non vide, $H$ définit une arène.**

### Q2.18
#### Solution

Si $U_0$ est vide, la conclusion est immédiate. Sinon, **aucun sommet de $H$ n’est gagnant pour 1 dans $H$**. Une stratégie qui y gagnerait se prolongerait dans $G$ par $g$ sur $U_1$. Toute sortie de $H$ entrerait alors dans $U_1$ pour y rester, et une partie sans sortie serait gagnée dans $H$. Ce serait une contradiction.

Si la couleur $k$ est absente de $H$, l’hypothèse de récurrence y donne donc une stratégie de 0 gagnante partout. Elle reste gagnante dans $G$, car 1 ne peut sortir de $H$.

Sinon, soit $K$ l’ensemble des sommets de couleur $k$ dans $H$. Calculons dans $H$ l’attracteur $B$ de $K$ pour 0. Posons $C=U_0\setminus B$. Dans $H$, tous les coups de 0 depuis $C$ restent dans $C$, et 1 peut y rester. Si $C$ est non vide, le jeu induit sur $C$ est donc une arène de couleurs strictement inférieures à $k$. Toute stratégie gagnante de 1 dans ce jeu gagnerait dans $H$ en y confinant la partie. C’est impossible. Par récurrence, 0 gagne sur tout $C$ dans le jeu induit.

Le joueur 0 adopte cette stratégie sur $C$, descend les rangs vers $K$ sur $B\setminus K$ et joue un coup quelconque de $H$ sur $K$. Le jeu reste dans $H$. Si $K$ est visité infiniment souvent, la valeur est $k$, paire. Sinon, après la dernière visite éventuelle, toute entrée dans $B$ forcerait une nouvelle visite de $K$. La partie finit donc par rester dans $C$ et 0 gagne encore. **La stratégie obtenue gagne depuis $U_0$.**

### Q2.19
#### Solution

Si $k$ est pair, les stratégies de Q2.17 et Q2.18 gagnent sur deux régions complémentaires. Si $k$ est impair, on reprend l’argument en échangeant les rôles. Isoler d’abord la région gagnante de 0 et y réunir ses stratégies. Dans le complément, construire cette fois l’attracteur de la couleur $k$ pour 1. Le sous-jeu restant est de couleurs plus petites et 0 ne peut y gagner. Le joueur 1 y gagne donc par récurrence, et les visites infinies de la couleur maximale lui donnent aussi la victoire.

Avec Q2.16, l’induction est complète. **Tout jeu de parité sur une arène finie est positionnel.**

### Q2.20
#### Solution

Pour chaque joueur $\ell$, énumérer ses stratégies $f$. Pour chacune, énumérer toutes les stratégies $g$ de l’adversaire. Depuis chaque sommet, suivre les choix fixés par le couple jusqu’à la première répétition, en mémorisant les sommets parcourus et l’indice de leur première visite. Au bout de $n$ coups au plus, le sommet répété délimite un cycle qui se reproduit ensuite indéfiniment. Relever le maximum des couleurs du cycle et retenir dans $Y_\ell(f)$ les sommets où ce maximum a la parité $\ell$ pour **toutes** les stratégies $g$.

Cette vérification suffit. Dans l’arène où les coups de $\ell$ sont restreints à $f$, Q2.19 s’applique. Si une partie conforme à $f$ est perdante depuis un sommet, le seul choix possible de $\ell$ n’y est pas gagnant. L’adversaire y possède donc une stratégie positionnelle gagnante, rencontrée dans l’énumération.

Pour chaque joueur, prendre la réunion des $Y_\ell(f)$ comme région $R_\ell$ et retenir une stratégie $f$ maximisant le cardinal de $Y_\ell(f)$. En effet, Q2.19 donne deux stratégies gagnantes sur des régions couvrant $S$. Aucun élément de la réunion ne peut appartenir à la région adverse, par Q2.2. La stratégie commune fournie par Q2.19 gagne donc sur toute la réunion. Tout ensemble de cardinal maximal parmi les $Y_\ell(f)$ atteint ce même cardinal et coïncide ainsi avec la réunion. **Les deux stratégies retenues gagnent sur les deux régions complémentaires demandées.**

Il y a au plus $n^n$ couples puisque chacun fixe un successeur par sommet. Le calcul pour les $n$ départs coûte $O(n^2)$ par couple. Un temps $O(n^{n+2})$ convient donc, soit **$2^{O(n\log n)}$**.

## Bilan

Un optimum de poids se réalise en au plus $n-1$ arêtes en l’absence de cycle négatif. Le calcul par intermédiaires donne les distances en temps cubique. Dans une arène, la décroissance d’un rang force l’accès à une cible. L’accessibilité répétée exige en outre un retour après au moins un coup. Pour la parité, l’indépendance du gain vis-à-vis des préfixes finis permet de réunir les stratégies et de raisonner par récurrence sur la couleur maximale.
