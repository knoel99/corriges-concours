# ENS MP-PC — Informatique 2007 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans calculatrice. La première partie étudie les chemins de poids minimal dans un graphe orienté. La seconde traite les stratégies positionnelles dans les jeux d'accessibilité, d'accessibilité répétée et de parité. Le pseudo-code reprend les conventions de l'énoncé, dont l'indexation des tableaux à partir de 1.

## 1 — Chemins optimaux

### Q1.1

#### Solution

Si un sommet est répété dans un chemin fini, le segment qui relie deux occurrences est un cycle. En le supprimant, on conserve les extrémités et le poids ne croît pas, puisque le cycle a un poids positif ou nul, éventuellement infini. La suppression répétée mène à un chemin sans répétition, éventuellement trivial si les extrémités coïncident. Il existe un nombre fini de tels chemins et, sous l'hypothèse de la question, au moins un. **Le minimum de leurs poids est donc atteint et vaut le minimum demandé**, y compris si tous ces poids sont infinis.

### Q1.2

#### Solution

Les lignes donnent les départs et les colonnes les arrivées, dans l'ordre $1,2,3,4$. Les arcs de la figure donnent la matrice des poids suivante.

$$W=\begin{pmatrix}0&3&\infty&\infty\\0&0&\infty&2\\-1&-2&0&-1\\-3&\infty&1&0\end{pmatrix}$$

En appliquant la récurrence de Q1.7 pour les sommets intermédiaires $1,2,3,4$, on trouve

$$\boxed{D^w=\begin{pmatrix}0&3&6&5\\-1&0&3&2\\-4&-2&0&-1\\-3&-1&1&0\end{pmatrix}}$$

Par exemple, le trajet $1\to2\to4\to3$ donne le poids $6$. Le trajet $3\to4\to1$ donne le poids $-4$.

### Q1.3

#### Solution

```text
fonction produit_min_plus(M, N, n):
    créer une matrice P de taille n × n
    pour s de 1 à n:
        pour t de 1 à n:
            P[s][t] ← ∞
            pour u de 1 à n:
                P[s][t] ← min(P[s][t], M[s][u] + N[u][t])
    retourner P
```

Après l'itération d'indice $u$, le coefficient courant est le minimum des $u$ premiers candidats. Il y a $n^2$ coefficients et $n$ opérations de mise à jour par coefficient, soit un **temps $\Theta(n^3)$**.

### Q1.4

#### Solution

Si $\sigma$ a un poids fini, ses trois segments ont des poids finis. Remplacer $\tau$ par un chemin de mêmes extrémités de poids strictement plus petit ferait alors strictement diminuer le poids total, par additivité. **Tout segment d'un chemin optimal de poids fini est donc optimal.**

Avec les seules hypothèses écrites, un arc peut avoir un poids infini. Considérons un graphe acyclique où le seul arc sortant de 1 mène à 2 et coûte $\infty$. Ses trois autres arcs partent de 2 ou de 4. L'arc $2\to3$ coûte 1, tandis que $2\to4$ et $4\to3$ coûtent 0.

Le chemin $(1,2,3)$ est optimal de 1 à 3 car tout chemin entre ces sommets a un poids infini. Son segment $(2,3)$ est battu par $(2,4,3)$. **La finitude du poids de $\sigma$ est nécessaire à l'argument et l'assertion sans cette hypothèse est fausse.**

### Q1.5

#### Solution

Le produit min-plus est associatif car les deux parenthésages de trois facteurs minimisent la même somme sur les deux indices intermédiaires. Notons $W^{*k}$ la puissance pour ce produit, avec $W^{*0}$ égal à la matrice de diagonale nulle et de coefficients hors diagonale infinis.

Le coefficient $(s,t)$ de $W^{*k}$ compare toutes les suites de $k$ transitions entre ces extrémités. Pour chaque suite, on additionne les termes $W_{s_{i-1},s_i}$ et on prend le plus petit total. Tout chemin de longueur au plus $k$ peut être complété à $k$ transitions par des répétitions sur place, de coût nul.

Réciproquement, si une suite a un coût fini, toute transition hors diagonale est un arc de $G$. En supprimant ses répétitions consécutives, on obtient un chemin du même poids. En l'absence d'un tel candidat fini, le minimum vaut $\infty$. D'après Q1.1, toute distance finie est atteinte par un chemin de longueur au plus $n-1$. Il vient

$$\boxed{D^w=W^{*(n-1)}}$$

### Q1.6

#### Solution

```text
fonction distances_par_puissances(W, n):
    R ← matrice de diagonale nulle et de hors-diagonale infinie
    B ← W
    e ← n - 1
    tant que e > 0:
        si e est impair:
            R ← produit_min_plus(R, B, n)
        e ← quotient entier de e par 2
        si e > 0:
            B ← produit_min_plus(B, B, n)
    retourner R
```

Au début de chaque itération, $R*B^{*e}$ vaut $W^{*(n-1)}$. L'itération absorbe dans $R$ le facteur correspondant au reste de la division par 2. Le carré de $B$ préserve le produit restant pour le nouveau quotient. Lorsque ce quotient vaut zéro, ce carré ne sert plus. On obtient donc la matrice de Q1.5, même pour $n=1$.

Il y a $O(\log n)$ produits pour $n\ge2$, d'où un **temps $O(n^3\log n)$**.

### Q1.7

#### Solution

Sans sommet intermédiaire, les seuls candidats sont le chemin trivial sur la diagonale et les chemins d'un arc. Ainsi,

$$\boxed{d_0^w(s,t)=w(s,t)}$$

Pour $u\ge1$, un chemin admissible de poids minimal fini peut être choisi sans répétition par suppression des cycles. Il évite alors $u$ comme sommet intermédiaire ou y passe une seule fois. Dans le second cas, ses deux morceaux ont leurs sommets intermédiaires dans $\{1,\ldots,u-1\}$. Cela donne une borne inférieure par le minimum ci-dessous. En sens inverse, chaque candidat fini est réalisé par un chemin admissible. Pour le second candidat, on concatène deux chemins minimaux en $u$. S'il n'y a aucun candidat fini, aucun chemin admissible n'a de poids fini. On a donc

$$\boxed{d_u^w(s,t)=\min\bigl(d_{u-1}^w(s,t),d_{u-1}^w(s,u)+d_{u-1}^w(u,t)\bigr)}$$

### Q1.8

#### Solution

On initialise la matrice courante à $W$. Pour chaque $u$ de $1$ à $n$, on calcule une nouvelle matrice par la récurrence de Q1.7, en lisant uniquement dans la matrice précédente. Après le tour $u$, elle contient les $d_u^w(s,t)$.

Au dernier tour, tous les sommets intermédiaires sont autorisés, donc la matrice renvoyée est $D^w$. **Le temps est $\Theta(n^3)$ et l'espace auxiliaire est $O(n^2)$.**

### Q1.9

#### Solution

Si $s=t$, on renvoie $[s]$. Sinon, on calcule $D^w$ par Q1.8. Si la distance est finie, on parcourt en sens inverse depuis $t$ le graphe construit ci-dessous. On impose $u\ne v$ et la finitude de $W_{u,v}$ pour désigner un arc réel.

On retient cet arc si $d^w(u,t)$ et $d^w(v,t)$ sont finies et vérifient

$$d^w(u,t)=W_{u,v}+d^w(v,t)$$

Comme chaque suffixe d'un chemin optimal fini est optimal (Q1.4), il existe un chemin de $s$ à $t$ dans ce graphe. À la première découverte d'un prédécesseur, on mémorise le successeur depuis lequel on vient de le découvrir. Suivre ces pointeurs depuis $s$ ramène à $t$ car l'ordre de découverte décroît. Les égalités ci-dessus se télescopent, ce qui donne un poids total $d^w(s,t)$.

Le parcours sur la matrice prend $O(n^2)$, et le **temps total est $O(n^3)$**.

Si $d^w(s,t)=\infty$ et si les poids des arcs sont supposés finis, on renvoie la liste vide. Dans le cadre littéral du sujet, $W$ seule est insuffisante dans ce cas. Le graphe vide à deux sommets et celui dont l'unique arc est $1\to2$ de poids $\infty$ ont la même matrice. La réponse est vide dans le premier et vaut $[1,2]$ dans le second. **Si l'adjacence est aussi fournie**, on cherche un chemin dans le graphe d'origine. Tout chemin trouvé est alors optimal de poids infini, et on renvoie la liste vide si le parcours échoue.

### Q1.10

#### Solution

On exécute les mêmes mises à jour à deux matrices qu'en Q1.8, en partant de $W$. On renvoie **vrai si et seulement si au moins un coefficient diagonal final est négatif**. Chaque coefficient fini est le poids d'un chemin réel, par induction sur les mises à jour, à partir des arcs et des chemins triviaux. Une diagonale négative atteste donc un cycle négatif.

Réciproquement, en découpant un cycle négatif aux sommets répétés, on trouve un cycle négatif simple, dont les sommets intérieurs sont distincts. Au tour $u$, chaque coefficient calculé est inférieur ou égal au poids de tout chemin dont les sommets intérieurs sont distincts et appartiennent à $\{1,\ldots,u\}$. L'induction se fait en coupant le chemin à l'unique occurrence intérieure de $u$ s'il y en a une. Au dernier tour, le coefficient diagonal correspondant au cycle simple négatif est donc négatif. **Le temps est $O(n^3)$.**

## 2 — Jeux sur une arène

### Q2.1.1

#### Solution

La figure 2 présente les arcs $0\leftrightarrow1$ et $1\leftrightarrow2$. **Le jeu est positionnel**, avec $R_0=\{1,2\}$ et $R_1=\{0\}$. Le joueur 0 choisit $f_0(1)=2$. Le joueur 1 est contraint de jouer de 0 ou de 2 vers 1.

Depuis $R_0$, on reste dans $\{1,2\}$. Depuis $0$, le sommet interdit a déjà été visité à l'instant initial.

### Q2.1.2

#### Solution

Toute stratégie positionnelle du joueur 0 fixe le même départ de $1$ à chaque visite. L'un des sommets $0$ et $2$ n'est alors visité au plus qu'au départ, donc aucun sommet initial n'est gagnant pour le joueur 0. La seule stratégie du joueur 1 autorise, depuis tout sommet initial, une partie où le joueur 0 alterne les choix de $0$ et $2$ aux passages en $1$. Les deux sommets y sont visités indéfiniment. Le joueur 1 ne peut donc garantir son gain depuis aucun sommet. **Le jeu n'est pas positionnel.**

### Q2.2

#### Solution

Si $s$ appartenait à $R_0\cap R_1$, l'application des deux stratégies gagnantes à chaque sommet de leur domaine respectif produirait une partie depuis $s$. Elle existe indéfiniment car chaque stratégie prescrit un coup légal. Elle serait gagnée par les deux joueurs, ce qui contredit la définition de la condition de gain. Ainsi,

$$\boxed{R_0\cap R_1=\varnothing}$$

### 2.1 — Jeux d’accessibilité

### Q2.3

#### Solution

Puisque $S_1=\varnothing$, un sommet est dans $X_0$ exactement quand il peut atteindre $T$. En effet, une partie gagnante possède un préfixe qui atteint $T$. Réciproquement, pour tout sommet capable de l'atteindre, on définit sa distance à $T$ comme la longueur d'un plus court chemin vers $T$. En tout sommet de distance finie strictement positive, le joueur 0 choisit un successeur qui diminue cette distance d'une unité.

Sur $T$ et hors des sommets qui l'atteignent, on complète par des choix légaux quelconques. **La même stratégie gagne depuis tout $X_0$.**

### Q2.4

#### Solution

```text
fonction strategie_matrice(V, n, T):
    créer les tableaux F et marque de taille n
    pour s de 1 à n:
        F[s] ← un indice t tel que V[s][t] = 1, trouvé en balayant la ligne s
        marque[s] ← faux
    créer une file vide
    pour t dans T:
        marque[t] ← vrai
        enfiler(t)
    tant que la file n'est pas vide:
        t ← défiler()
        pour s de 1 à n:
            si V[s][t] = 1 et non marque[s]:
                marque[s] ← vrai
                F[s] ← t
                enfiler(s)
    retourner F
```

Le parcours inverse depuis $T$ marque exactement les sommets qui l'atteignent. Pour chaque sommet marqué hors de $T$, le pointeur choisi mène à un sommet marqué plus tôt. L'enchaînement atteint donc $T$. L'initialisation balaie au plus $n^2$ cases et chaque sommet défilé entraîne le balayage d'une seule colonne. Avec une file à opérations de coût constant, **le temps est $O(n^2)$ et l'espace auxiliaire est $O(n)$**.

### Q2.5

#### Solution

```text
fonction strategie_listes(Succ, n, T):
    créer les tableaux F, marque et Pred de taille n
    pour s de 1 à n:
        Pred[s] ← liste vide
        marque[s] ← faux
    pour s de 1 à n:
        F[s] ← premier élément de Succ[s]
        pour t dans Succ[s]:
            ajouter s en tête de Pred[t]
    créer une file vide
    pour t dans T:
        marque[t] ← vrai
        enfiler(t)
    tant que la file n'est pas vide:
        t ← défiler()
        pour s dans Pred[t]:
            si non marque[s]:
                marque[s] ← vrai
                F[s] ← t
                enfiler(s)
    retourner F
```

On implémente le même parcours inverse qu'en Q2.4. L'inversion des listes et le parcours coûtent chacun $O(n+m)$, car chaque arête est traitée au plus une fois à chaque phase. Tout sommet a un successeur, donc $m\ge n$. **Le temps est $O(m)$.**

### Q2.6.1

#### Solution

Dans $R_0=\operatorname{Attr}(T)$, le rang d'un sommet est son premier indice d'apparition dans les ensembles $\operatorname{Attr}_i(T)$. En un sommet de rang $r>0$ du joueur 0, on choisit un successeur de rang au plus $r-1$. En un sommet de rang $r>0$ du joueur 1, tous les successeurs ont un rang au plus $r-1$. Cela suit de la règle d'entrée dans l'attracteur.

Le rang décroît jusqu'à $0$, donc on atteint $T$. Les choix du joueur 0 sont complétés légalement ailleurs. **La stratégie gagne depuis $R_0$.**

### Q2.6.2

#### Solution

La suite croissante des ensembles $\operatorname{Attr}_i(T)$ se stabilise. En dehors de l'attracteur, tout sommet du joueur 0 a tous ses successeurs à l'extérieur, et tout sommet du joueur 1 en a au moins un à l'extérieur. Le joueur 1 choisit un tel successeur en chacun de ses sommets de $R_1=S\setminus\operatorname{Attr}(T)$ et complète sa stratégie par des choix légaux ailleurs. La partie reste dans $R_1$, qui est disjoint de $T$. **Le joueur 1 gagne depuis $R_1$, et les deux régions couvrent l'arène.**

### Q2.7

#### Solution

On construit les listes de prédécesseurs, on marque $T$ et on enfile ses sommets. Pour chaque sommet $s$ du joueur 1, on initialise un compteur au nombre de ses successeurs. À l'extraction d'un sommet marqué $t$, on traite chacun de ses prédécesseurs $s$ encore non marqués.

- Si $s\in S_0$, on marque et enfile $s$, et on fixe $F[s]=t$.
- Si $s\in S_1$, on décrémente son compteur. On marque et enfile $s$ dès qu'il atteint zéro.

On complète $F$ par des choix légaux aux sommets de $S_0$ où aucun choix n'a été fixé. Tout sommet marqué appartient à l'attracteur, d'après la règle qui a déclenché le marquage. À la fin, l'ensemble marqué contient $T$ et est clos par les règles de l'attracteur. C'est donc exactement l'attracteur. Hors de $T$, le successeur prescrit en $S_0$ et tous les successeurs en $S_1$ ont été marqués plus tôt.

Le jeu atteint donc $T$. **Le coût est $O(n+m)=O(m)$.**

### Q2.8

#### Solution

L'ensemble $S$ est fini et contient $(1,1,0)$ puisque $a,b>0$. Les ensembles $S_0$ et $S_1$ le partitionnent.

Chaque soustraction légale conserve des coordonnées positives, ne dépasse pas leurs bornes initiales et change $z$ en $1-z$. Si $x\ne y$, le plus grand peut être diminué une fois du plus petit.

Si $x=y$, la boucle autorisée donne un successeur. Cela définit une arène finie et une condition de gain sur ses parties infinies. Hors de la diagonale, $x+y$ décroît strictement. Chaque partie atteint donc la diagonale et y boucle pour toujours avec le même $z$. **Le joueur 0 gagne exactement quand le sommet diagonal atteint a $z=1$.**

### Q2.8.1

#### Solution

Posons $r=\max(x,y)/\min(x,y)$ et $\varphi=(1+\sqrt5)/2$. On a $\gamma(x,y)=\lfloor r-1/r\rfloor$. Comme $r\ge1$, l'annulation du plancher équivaut à $r-1/r<1$. La résolution de cette inégalité donne $r<\varphi$.

Supposons $\gamma(x,y)\ne0$, donc $r>\varphi$ puisque $r$ est rationnel. Soit $k$ le plus grand entier strictement inférieur à $r$, et posons $d=r-k$.

On a $0<d\le1$. Si $d>1/\varphi$, soustraire $k$ fois le plus petit au plus grand donne un nouveau rapport $1/d<\varphi$. Sinon $d<1/\varphi$, l'égalité étant impossible.

Alors $k\ge2$, puisque $r>\varphi=1+1/\varphi$. Soustraire $k-1$ fois le plus petit donne le rapport $1+d<\varphi$. Dans les deux cas, la soustraction est légale et **le successeur a $\gamma(x',y')=0$**.

### Q2.8.2

#### Solution

Si $r=1$, aucun successeur ne change $z$. Sinon $\gamma(x,y)=0$ implique $1<r<\varphi<2$. La seule soustraction possible retranche une fois le plus petit du plus grand.

Le nouveau rapport vaut $1/(r-1)$ et dépasse $\varphi$, puisque $r-1<1/\varphi$. **Tout successeur qui change $z$ a donc $\gamma(x',y')\ne0$.**

### Q2.8.3

#### Solution

Soit $Y$ l'ensemble formé des sommets du joueur 0 où $\gamma\ne0$ et des sommets du joueur 1 où $\gamma=0$. Dans $Y\cap S_0$, le joueur 0 joue vers un sommet où $\gamma=0$ d'après Q2.8.1.

Dans $Y\cap S_1$, les coups non diagonaux donnent $\gamma\ne0$ d'après Q2.8.2, tandis que les boucles diagonales restent dans $Y$. La partie reste donc dans $Y$ et sa diagonale a $z=1$.

Sur le complément, le joueur 1 choisit un coup vers $\gamma=0$ quand il a la main et $\gamma\ne0$. Les coups du joueur 0 y restent également, par Q2.8.2 ou par la boucle diagonale. La diagonale atteinte a alors $z=0$. **Les sommets gagnants du joueur 0 sont exactement ceux de $Y$.**

### 2.2 — Jeux d’accessibilité répétée

### Q2.9

#### Solution

Pour chaque cible $t$, on balaie sa ligne dans $V_G$. On cherche une case indiquant un arc vers un sommet $u$ tel que $D^w_{u,t}<\infty$. Ce test reconnaît les sommets $t$ par lesquels passe un circuit non trivial. Il couvre les boucles réelles grâce au test d'adjacence.

Pour chaque $t$ qui réussit le test, on ajoute au résultat tous les $s$ tels que $D^w_{s,t}<\infty$.

En effet, une partie gagnante doit passer infiniment souvent par un même $t\in T$, donc atteindre un tel circuit. Réciproquement, un circuit non trivial par $t$ de longueur minimale est un cycle sans répétition autre que ses extrémités. Un plus court chemin de $s$ à ce cycle ne rencontre celui-ci qu'à son arrivée. On choisit à chaque sommet du chemin ou du cycle le successeur correspondant, ce qui définit sans conflit une stratégie positionnelle. La compléter ailleurs donne une stratégie gagnante depuis $s$.

**Le temps est $O(n|T|)$ pour $T$ non vide**, avec retour immédiat de l'ensemble vide si $T=\varnothing$.

### Q2.10

#### Solution

Si $T$ est vide, on renvoie immédiatement l'ensemble vide. Sinon, on construit les listes de prédécesseurs. Pour chaque $t\in T$, un parcours inverse depuis $t$ donne l'ensemble $P_t$ des sommets qui l'atteignent. On regarde si $t$ a dans sa liste un successeur appartenant à $P_t$.

Si oui, on ajoute tout $P_t$ au résultat. La caractérisation de Q2.9 assure la correction. Il faut $O(n+m)$ pour l'inversion et au plus $O(n+m)$ par cible, y compris pour l'union. Comme $m\ge n$, **le temps est $O(m|T|)$ lorsque $T$ est non vide**.

### Q2.11.1

#### Solution

Soit $P(Y)$ l'ensemble des sommets du joueur 0 qui ont un successeur dans $Y$, réuni avec les sommets du joueur 1 dont tous les successeurs sont dans $Y$. Les définitions donnent par récurrence

$$\operatorname{Attr}_i(X)=X\cup\operatorname{Attr}_i^+(X)$$

En effet, l'égalité est réalisée pour $i=0$ et les deux suites ajoutent alors le même ensemble $P(\operatorname{Attr}_i(X))$ au tour suivant. Tout nouveau sommet de $\operatorname{Attr}^+(X)$ est ainsi entré par une règle testant les successeurs dans $\operatorname{Attr}_i(X)$ pour un certain $i$. Une fois la suite stabilisée, cette règle donne l'identité

$$\operatorname{Attr}^+(X)=P\bigl(\operatorname{Attr}(X)\bigr)$$

**En particulier, tout sommet de $\operatorname{Attr}^+(X)\cap S_0$ a un successeur dans $\operatorname{Attr}(X)$.**

### Q2.11.2

#### Solution

D'après l'identité de Q2.11.1, appartenir à $\operatorname{Attr}^+(X)\cap S_1$ exige que **tous les successeurs soient dans $\operatorname{Attr}(X)$**.

### Q2.12

#### Solution

La suite $W_i(T)$ décroît car $W_1(T)\subseteq T$ et que l'attracteur positif est monotone par sa définition. Sur l'arène finie, elle se stabilise sur $W=W(T)$, avec

$$W=T\cap\operatorname{Attr}^+(W)$$

Dans $\operatorname{Attr}(W)\setminus W$, le joueur 0 choisit la stratégie de rang décroissant de Q2.6.1. Sur $W\cap S_0$, il choisit un successeur dans $\operatorname{Attr}(W)$, et sur $W\cap S_1$ tous les successeurs y restent par Q2.11.1–2.11.2. On complète la stratégie par un choix légal hors de l'attracteur. Depuis l'attracteur, la partie atteint $W$, puis y revient en un nombre fini et strictement positif de coups après chaque visite. **Elle visite donc $T$ infiniment souvent.**

### Q2.13

#### Solution

Posons $B_i=S\setminus\operatorname{Attr}(W_i(T))$. Les $B_i$ sont croissants et se stabilisent sur $B=S\setminus\operatorname{Attr}(W(T))$. À chaque $s\in B$, on attribue le rang $r(s)=\min\{i:s\in B_i\}$.

Pour $s\notin T$, le complément de l'attracteur permet de rester dans $B_{r(s)}$ comme en Q2.6.2. Au joueur 0, tous les coups le permettent. Au joueur 1, on choisit un tel coup. Pour $s\in T$, notons $r=r(s)$.

On a $r\ge1$, car $T$ est disjoint de $B_0$. Puisque $s$ est dans la cible et hors de $W_r(T)$, la définition de cet ensemble donne $s\notin\operatorname{Attr}^+(W_{r-1}(T))$.

L'identité de Q2.11.1 montre qu'au joueur 0 tous les successeurs sont dans $B_{r-1}$, et qu'au joueur 1 il existe un tel successeur, que l'on choisit.

Les choix du joueur 1, complétés légalement hors de $B$, donnent un rang non croissant le long de toute partie issue de $B$, avec une décroissance stricte après chaque visite à $T$. **Les visites à $T$ sont donc en nombre fini et le joueur 1 gagne.**

### 2.3 — Jeux de parité

### Q2.14

#### Solution

Dans la figure, nommons $a,b,c$ les sommets de la rangée du haut, de gauche à droite, de couleurs $8,3,2$. Nommons $d,e,f,g$ ceux du bas, de gauche à droite, de couleurs $5,2,1,3$.

- **Joueur 0, région $\{a,d,e\}$.** Il joue $a\to d$ et $e\to a$. Il complète sa stratégie par $c\to b$.

  Depuis sa région, il impose le cycle $a\to d\to e\to a$ car $d$ n'a que le successeur $e$. La couleur maximale récurrente est 8.

- **Joueur 1, région $\{b,c,f,g\}$.** Il joue $b\to c$, $f\to g$ et $g\to f$. Le coup $d\to e$ complète sa stratégie.

  Depuis sa région, la partie alterne indéfiniment entre $b$ et $c$ ou finit dans le cycle $f\leftrightarrow g$. En effet, depuis le cercle du haut de couleur 2, les choix mènent à l'un des trois carrés $b$, $f$ ou $g$. Dans les deux cas la couleur maximale récurrente est 3.

Les deux régions couvrent tous les sommets. Depuis la région adverse, une stratégie gagnante est impossible par l'argument de Q2.2.

### Q2.15

#### Solution

Pour chaque $v$ dans la réunion des $F_i$, on appelle $j(v)$ le premier indice pour lequel le sommet appartient à l'ensemble considéré. On choisit alors $f(v)=f_{j(v)}(v)$. Ailleurs dans $S_0$, on choisit un successeur quelconque.

Partons de $s_i$. Le premier sommet éventuel de $S_0$ appartient à $F_i$, car le chemin qui le précède ne comporte aucun coup du joueur 0. Soit $j$ l'indice du sommet courant $v$.

Il existe un préfixe de $f_j$-partie issue de $s_j$ qui atteint ce sommet. On le prolonge par le coup $f_j(v)$ et les coups adverses qui suivent, jusqu'au prochain sommet du joueur 0. Ce prochain sommet est alors dans $F_j$ et son indice est au plus $j$. Les indices des visites à $S_0$ ne croissent donc pas.

S'il y a une infinité de telles visites, l'indice se stabilise et le suffixe prolonge un préfixe d'une $f_j$-partie gagnante issue de $s_j$. S'il y en a un nombre fini non nul, on utilise le préfixe témoin associé au dernier indice et le suffixe après le dernier choix. Si aucun sommet de $S_0$ n'est visité, la partie est déjà compatible avec $f_i$. La parité ignore tout préfixe fini. **La stratégie $f$ gagne donc depuis tout $X_0$.** Le même argument s'applique au joueur 1.

### Q2.16

#### Solution

Si $k=0$, toutes les couleurs valent $0$. Toute partie est gagnante pour le joueur 0. **On prend $R_0=S$, $R_1=\varnothing$ et des stratégies légales quelconques.**

### Q2.17

#### Solution

Par Q2.15 appliquée au joueur 1, il dispose d'une stratégie $f_1$ valable sur tout $U_1$. Une partie compatible avec elle et issue de $U_1$ reste dans $U_1$. En effet, depuis un sommet atteint, tout prolongement compatible hérite du gain par concaténation avec le préfixe et invariance de la parité.

Un sommet de $S_1\cap U_0$ ne peut avoir un successeur dans $U_1$. Sinon, en y jouant vers ce successeur puis en appliquant $f_1$ sur $U_1$, le joueur 1 gagnerait depuis ce sommet. Un sommet de $S_0\cap U_0$ possède au moins un successeur dans $U_0$.

Sinon tous les premiers coups mèneraient à $U_1$, où $f_1$ gagnerait. Ainsi, **tout sommet de $H$ a un successeur dans $H$**, et la partition des propriétaires induite en fait une arène si $U_0\ne\varnothing$.

### Q2.18

#### Solution

Si $U_0$ est vide, le résultat est immédiat. Dans le cas contraire, aucun sommet de $H$ ne peut être gagnant pour le joueur 1 dans $H$. Une stratégie qui y serait gagnante se prolongerait dans $G$ en appliquant $f_1$ de Q2.17 sur $U_1$.

Une partie qui reste dans $H$ serait gagnée avec la stratégie de cette sous-arène. Une partie qui en sort entrerait dans $U_1$ et y serait gagnée avec $f_1$. La parité ignore le préfixe précédant l'entrée. Cela contredirait la définition de $U_0$.

Soit $C$ l'ensemble des sommets de couleur $k$ dans $H$. On note $L=\operatorname{Attr}_H(C)$ l'attracteur pour le joueur 0 calculé dans cette arène. On pose $B=U_0\setminus L$. Si $B$ est non vide, il induit une arène.

Dans $H$, depuis $B\cap S_0$ tous les successeurs restent dans $B$. Depuis $B\cap S_1$, au moins un y reste. Une stratégie gagnante du joueur 1 dans cette sous-arène serait aussi gagnante dans $H$ depuis le même sommet, puisque le joueur 1 peut maintenir la partie dans $B$.

Or aucun sommet de $H$ ne lui est gagnant. Comme toutes les couleurs de $B$ sont strictement inférieures à $k$, l'hypothèse d'induction donne **une stratégie du joueur 0 gagnante sur tout $B$ dans cette sous-arène**. Cela couvre directement le cas $C=\varnothing$, pour lequel $B=U_0$.

On suit cette stratégie sur $B$ et la stratégie de rang décroissant sur $L\setminus C$. En chaque sommet de $C$ du joueur 0, on prend un coup légal dans $H$. Par Q2.17, le joueur 1 ne peut faire sortir la partie de $H$.

Si $C$ est visité infiniment souvent, sa couleur $k$ est maximale et paire.

Si les visites à $C$ sont en nombre fini, on se place après toute visite éventuelle. Dès lors, la partie reste dans $B$, car un passage dans $L\setminus C$ imposerait une nouvelle visite à $C$. Le suffixe dans $B$ est gagnant par induction.

**La stratégie combinée gagne donc depuis $U_0$ dans $G$.**

### Q2.19

#### Solution

On raisonne par induction sur la couleur maximale. Le cas $k=0$ est Q2.16. Si $k$ est pair, sur $U_0$ on utilise Q2.18, et sur $U_1$ la stratégie uniforme du joueur 1 obtenue en Q2.17. Si $k$ est impair, on échange les joueurs dans la construction de Q2.17–2.18 et on prend l'attracteur pour le joueur 1 des sommets de couleur $k$.

Les parties où $k$ revient infiniment souvent sont alors gagnées par ce joueur, et l'induction fournit les stratégies sur la sous-arène de couleurs strictement inférieures à $k$. On obtient dans chaque cas deux régions qui couvrent l'arène et une stratégie positionnelle gagnante sur chacune. **Tout jeu de parité est positionnel.**

### Q2.20

#### Solution

Pour chaque joueur $\ell$, on énumère ses stratégies positionnelles $f$. Pour chacune, on garde dans le graphe uniquement l'arc choisi par $f$ aux sommets de $S_\ell$ et tous les arcs aux autres sommets.

Pour chaque sommet $v$, on appelle $p$ sa couleur. Si elle est de parité défavorable à $\ell$, on y cherche un retour non trivial dans le sous-graphe qui conserve uniquement les couleurs au plus $p$. On peut parcourir le sous-graphe en sens inverse depuis $v$ et vérifier si un successeur de $v$ y a été atteint. Les boucles réelles sont ainsi prises en compte.

On marque les $v$ pour lesquels le test réussit. Un parcours inverse depuis tous les marqués, cette fois dans le graphe entier des coups compatibles avec $f$, trouve tous les départs qui permettent de les atteindre.

Un tel départ permet une partie perdante compatible avec $f$, en rejoignant un sommet marqué puis en répétant son circuit. Réciproquement, dans une partie perdante, la couleur maximale récurrente $p$ est défavorable. Un sommet $v$ de cette couleur revient infiniment souvent puisque l'arène est finie. Deux visites suffisamment tardives délimitent un retour de $v$ à $v$ sans couleur supérieure à $p$.

Le complément des départs trouvés est donc exactement l'ensemble depuis lequel $f$ garantit le gain.

Pour chaque joueur, on retient une stratégie dont cet ensemble est de cardinal maximal et on renvoie cet ensemble comme $R_\ell$. Q2.19 garantit qu'une stratégie couvre toute la région gagnante de chaque joueur. Les deux régions sont disjointes et couvrent $S$. Aucun départ de la région adverse ne peut appartenir à l'ensemble gagnant d'une stratégie testée, par Q2.2.

Il y a au plus $n^{|S_\ell|}$ stratégies pour le joueur $\ell$. Chaque évaluation effectue au plus $n+1$ parcours de coût $O(n+|A|)$. Avec $|A|\le n^2$, **le coût total est $2^{O(n\log n)}$**.

## Bilan

Les deux calculs de distances s'appuient sur des sous-problèmes distincts, définis par le nombre d'arcs ou par les sommets intermédiaires autorisés. La reconstruction se ramène à un parcours sur les arcs qui réalisent les égalités de distance. Dans les jeux, l'accessibilité s'obtient par un rang décroissant. L'accessibilité répétée utilise un point fixe de l'attracteur positif, et la parité se démontre par induction sur la couleur maximale.
