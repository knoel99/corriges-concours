# ENS Groupes C/S, M et I — Informatique 1997 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve commune aux ENS d'Ulm et de Lyon dure quatre heures, sans calculatrice. Ses 25 questions étudient les formes arborescentes sous trois angles. La première partie définit leur épaisseur et leur matrice de ramification, puis propose deux algorithmes de synthèse. La deuxième relie l'épaisseur au coût en registres de l'évaluation d'une expression. La troisième code et dessine des formes par des mots à crochets.

La taille $n$ est le nombre de nœuds internes. La hauteur $H$ est le nombre maximal d'arêtes sur un chemin de la racine à une feuille dans l'arbre sous-jacent. Le tronc appartient à la forme arborescente et porte l'épaisseur de la racine.

## Première Partie

### Q1

#### Solution

On lit les épaisseurs sur la figure 5, qui étiquette l'arbre de la figure 1. Le tableau compte, pour chaque embranchement, les épaisseurs des deux arêtes filles rangées dans l'ordre croissant.

| Biépaisseur | Épaisseur de l'arête entrante | Effectif |
| --- | ---: | ---: |
| $(1,1)$ | 2 | 3 |
| $(1,2)$ | 2 | 4 |
| $(2,2)$ | 3 | 1 |
| $(2,3)$ | 3 | 1 |

Les trois occurrences de $(1,1)$ sont les fourches terminales. L'embranchement de biépaisseur $(2,2)$ est à droite de la racine, de biépaisseur $(2,3)$. Parmi les quatre embranchements de biépaisseur $(1,2)$, un est dans le sous-arbre gauche et trois dans le droit. On compte sept arêtes d'épaisseur 2 et deux d'épaisseur 3, dont le tronc.

$$
\boxed{R(t)=\begin{pmatrix}
1 & 0 & 0 \\
\frac{4}{7} & \frac{3}{7} & 0 \\
0 & \frac{1}{2} & \frac{1}{2}
\end{pmatrix}}
$$

### Q2

#### Solution

La somme de la première ligne vaut 1 par définition. Pour $k\geq 2$, chaque arête d'épaisseur $k$ mène à un nœud interne. En continuant par une fille d'épaisseur maximale, on finit à une feuille. À chaque pas l'épaisseur reste constante ou baisse d'une unité. Ainsi, toutes les épaisseurs de 1 à $\operatorname{ep}(t)$ apparaissent.

Les nœuds au bout des arêtes d'épaisseur $k$ se répartissent en classes disjointes, celles des couples $(i,k)$ avec $1\leq i<k$ et celle du couple $(k-1,k-1)$. Leurs effectifs totalisent $N_t(k)$, qui est le dénominateur commun des coefficients de la ligne. **Chaque ligne a pour somme 1.**

### Q3

#### Solution

Dans un arbre parfait de hauteur $h$, chaque nœud à profondeur $d<h$ a deux fils, car le niveau suivant est plein. Les feuilles sont donc exactement à profondeur $h$. Réciproquement, si toutes les feuilles sont à profondeur $h$, chaque nœud à profondeur $d<h$ a deux fils par stricte binarité. En partant de la racine, on obtient $2^d$ nœuds à chaque profondeur $d\leq h$. **L'arbre est parfait.**

Un sous-arbre de hauteur restante $r$ dans cet arbre a pour épaisseur $r+1$, par récurrence. Aux feuilles, cette épaisseur vaut 1. À tout nœud interne d'épaisseur $k$, les deux arêtes filles ont la même épaisseur $k-1$, donc seul le coefficient diagonal de la ligne $k$ est non nul.

$$
\boxed{R(t)=I_{h+1}}
$$

### Q4

#### Solution

Si $h=0$, l'arbre se réduit à une feuille et $R(t)=(1)$. Pour $h\geq 1$, les $h$ nœuds internes sont sur la chaîne des fils droits. Le dernier a deux feuilles et reçoit l'épaisseur 2. Tous les précédents ont une fille d'épaisseur 1 et une d'épaisseur 2. Ils reçoivent donc eux aussi l'épaisseur 2.

On compte $h-1$ biépaisseurs $(1,2)$ et une biépaisseur $(1,1)$ parmi les $h$ arêtes d'épaisseur 2.

$$
\boxed{R(t)=\begin{pmatrix}
1 & 0 \\
\frac{h-1}{h} & \frac{1}{h}
\end{pmatrix}}
$$

### Q5

#### Solution

Un coefficient diagonal élevé indique qu'une arête d'épaisseur $k$ se divise souvent en deux branches de même épaisseur $k-1$. Des divisions répétées de ce type, à plusieurs niveaux d'épaisseur, évoquent une forme **touffue**. Quand le poids se concentre dans les premières colonnes bien en dessous de la diagonale, une branche d'épaisseur $k$ se prolonge souvent par une branche de même épaisseur et porte une branche latérale mince. Cela évoque une forme **effilée**. La matrice décrit des fréquences de branchement et laisse libres la disposition des nœuds et la géométrie du dessin.

### Q6

#### Solution

Le seul arbre de taille nulle est une feuille, d'épaisseur 1. Pour $n\geq 1$, il existe un nœud dont les deux fils sont des feuilles. Il a une épaisseur de 2, qui se propage au moins jusqu'à la racine, puisque l'épaisseur d'un nœud majore celles de ses fils. Un peigne de taille $n$ atteint cette borne.

Dans un arbre d'épaisseur 2, chaque nœud interne a au plus un fils interne. Avec deux fils internes, leurs épaisseurs vaudraient toutes deux 2 et le nœud aurait l'épaisseur 3. Les nœuds internes forment donc une seule chaîne. Réciproquement, une telle chaîne donne une épaisseur de 2. Pour chacun des $n-1$ premiers nœuds de cette chaîne, le fils interne peut être à gauche ou à droite.

$$
\boxed{A(n)=\begin{cases}
1 & \text{si } n=0, \\
2 & \text{si } n\geq 1.
\end{cases}}
$$

**Le nombre d'arbres ordonnés atteignant la borne vaut 1 pour $n=0$ et $2^{n-1}$ pour $n\geq 1$.** Si l'on identifie les arbres à échange des fils près, il reste une seule forme minimale pour chaque $n$.

### Q7

#### Solution

L'épaisseur 1 correspond à la seule taille $n=0$. Pour $h\geq 2$, soit $m_h$ la taille minimale d'un arbre d'épaisseur $h$. Il existe un tel arbre, par Q3. La racine d'un arbre minimal ne peut avoir un fils d'épaisseur $h$, car ce fils donnerait à lui seul un arbre plus petit de la même épaisseur. Ses deux fils ont donc l'épaisseur $h-1$. Réciproquement, on peut joindre deux arbres minimaux d'épaisseur $h-1$ sous une racine.

$$
m_h=1+2m_{h-1}
$$

Avec $m_1=0$, on obtient $m_h=2^{h-1}-1$. À partir d'un arbre minimal, ajouter une nouvelle racine ayant l'ancien arbre et une feuille pour fils augmente la taille d'une unité et conserve l'épaisseur $h\geq 2$. **Toutes les tailles entières $n\geq 2^{h-1}-1$ sont donc possibles lorsque $h\geq 2$.**

### Q8

#### Solution

On peut stocker un enregistrement par nœud, indiquant s'il s'agit d'une feuille et, pour un nœud interne, les références ordonnées vers ses deux fils. Une référence désigne la racine. Pour conserver le dessin à précision fixée, on peut ajouter les coordonnées de chaque sommet et l'épaisseur de chaque arête, tronc compris.

Un arbre de taille $n$ a $2n$ arêtes sans le tronc, puisqu'il a deux arêtes sortantes par nœud interne. Il a donc $2n+1$ nœuds. À raison d'un nombre constant de mots par enregistrement, **le stockage occupe $\Theta(n+1)$ mots**. Si la précision des données géométriques est variable, il faut ajouter leur coût de représentation. Le langage peut changer le format des références ou le surcoût des enregistrements. À représentation de coût constant par nœud, l'ordre de grandeur découle de la structure et du nombre de nœuds.

### Q9

#### Solution

Un parcours postfixe calcule les deux épaisseurs filles avant celle du nœud. À une feuille, il renvoie 1.

```text
épaisseur(t):
    si t est une feuille:
        renvoyer 1
    i ← épaisseur(fils gauche de t)
    j ← épaisseur(fils droit de t)
    si i = j:
        renvoyer i + 1
    renvoyer max(i, j)
```

La correction suit la définition par récurrence sur l'arbre. On effectue un travail constant pour chacun des $2n+1$ nœuds. **Le temps est $\Theta(n+1)$ et la pile d'appels occupe $O(H+1)$ mots** pour un arbre de hauteur $H$.

### Q10

#### Solution

On maintient un tableau de références contenant exactement les feuilles courantes. On part d'une feuille seule. Tant que l'arbre contient moins de $n$ nœuds internes, on sélectionne une feuille, on lui crée deux filles, on remplace son entrée par la fille gauche et on ajoute la fille droite en fin de tableau. Le premier développement, pour $n\geq 1$, donne le point de départ de l'énoncé.

Si le tableau a $L$ entrées numérotées de 0 à $L-1$, on choisit celle d'indice $\min(L-1,\lfloor Lr_1()\rfloor)$. Avec une loi uniforme sur $]0,1[$, les $L$ feuilles ont la même probabilité de sélection à cette étape. Le minimum traite aussi le cas où le générateur renvoie exactement 1.

On préalloue un tableau de $n+1$ places. Un développement ajoute un nœud interne et coûte un temps constant, en supposant le tirage de coût constant. **Le temps et l'espace occupé sont $\Theta(n+1)$.**

### Q11

#### Solution

On crée le tronc d'étiquette $s$ et une pile d'arêtes terminales à développer, dans laquelle on place le tronc si $s>1$. Tant que la pile contient une arête, on la dépile, on lit son étiquette $k$ puis on appelle $r_{2,k}()$. Pour une réponse $i<k$, on crée deux arêtes filles d'étiquettes $k$ et $i$. Sinon, on crée deux arêtes d'étiquette $k-1$. On empile chacune des nouvelles arêtes dont l'étiquette dépasse 1.

Si la pile se vide, toutes les arêtes terminales sont d'épaisseur 1 et toutes les étiquettes internes vérifient la règle de calcul de l'épaisseur. Par récurrence depuis les feuilles, le tronc a donc l'épaisseur voulue $s$.

**L'arrêt peut échouer.** Pour $s=2$, la fonction $r_{2,2}$ peut toujours renvoyer 1. Chaque développement d'une arête d'épaisseur 2 crée alors une nouvelle arête terminale de même épaisseur. Pour chaque $k>1$, c'est un tirage diagonal qui met fin à une chaîne persistante d'étiquette $k$.

### Q12

#### Solution

On suppose les coefficients de $M$ positifs ou nuls, comme l'exige leur interprétation en fréquences. Pour un arbre terminé, chaque arête d'épaisseur $k>1$ a donné lieu à un appel de $r_{2,k}$. Pour $i<k$, le nombre de réponses $i$ est le nombre de nœuds de biépaisseur $(i,k)$. Le nombre de réponses $k$ compte les nœuds de biépaisseur $(k-1,k-1)$. **Les coefficients de la ligne $k$ de $R(t)$ sont donc les fréquences mesurées sur les appels de cette ligne.**

On peut espérer retrouver les proportions de $M$ en cumulant les effectifs d'un grand nombre d'appels par épaisseur, typiquement en regroupant plusieurs réalisations. Dans un arbre isolé, l'effectif d'une ligne dépend lui-même des tirages, et la fréquence peut s'écarter de la proportion cible. D'après Q5, privilégier des coefficients diagonaux élevés tend à produire des formes touffues, tandis que favoriser les petites colonnes hors diagonale tend à produire des formes effilées.

Si les tirages sont indépendants, de probabilités données par $M$, et si $M_{k,k}>0$ pour chaque $k>1$, l'arrêt a lieu presque sûrement. Chaque chaîne d'épaisseur $k$ finit alors par rencontrer un tirage diagonal. En raisonnant des épaisseurs les plus grandes vers les plus petites, chaque épaisseur ne reçoit qu'un nombre fini de chaînes issues des épaisseurs supérieures. Si le choix diagonal d'une épaisseur $k>1$ est impossible, une sortie finie d'épaisseur $s\geq k$ est impossible, car cette épaisseur doit apparaître (Q2) et toute chaîne ainsi créée doit se terminer sur un choix diagonal.

## Deuxième Partie

Dans les programmes, `MEM[x]` désigne la case où est stockée la valeur de la variable `x`. Le résultat final est laissé dans `R0`.

### Q13

#### Solution

On charge $a$, on calcule $b-c$, puis $d-e$ en conservant les deux valeurs déjà disponibles. Le produit précède la somme.

```text
R0 <- MEM[a];
R1 <- MEM[b];
R2 <- MEM[c];
R1 <- R1 - R2;
R2 <- MEM[d];
R3 <- MEM[e];
R2 <- R2 - R3;
R1 <- R1 * R2;
R0 <- R0 + R1
```

**Quatre registres** sont employés. Au chargement de $e$, ils contiennent $a$, $b-c$, $d$ et $e$.

### Q14

#### Solution

On charge $e$ avant $d$, puis $c$ avant $b$. On conserve $d-e$ le temps de calculer $b-c$, puis on multiplie et on charge $a$.

```text
R0 <- MEM[e];
R1 <- MEM[d];
R0 <- R1 - R0;
R1 <- MEM[c];
R2 <- MEM[b];
R1 <- R2 - R1;
R0 <- R1 * R0;
R1 <- MEM[a];
R0 <- R1 + R0
```

**Trois registres** sont employés. Au chargement de $b$, ils contiennent $d-e$, $c$ et $b$.

### Q15

#### Solution

On lit le produit et le quotient selon l'associativité usuelle, soit une division de $(b-c)(d-e)$ par $f+g$. Chaque différence et la somme $f+g$ nécessitent deux registres. Le produit en demande trois, car la première différence doit être conservée pendant le calcul de la seconde. On évalue donc le produit avant le dénominateur et le quotient avant de charger $a$. En cas d'égalité, on calcule le fils gauche en premier.

```text
R0 <- MEM[b];
R1 <- MEM[c];
R0 <- R0 - R1;
R1 <- MEM[d];
R2 <- MEM[e];
R1 <- R1 - R2;
R0 <- R0 * R1;
R1 <- MEM[f];
R2 <- MEM[g];
R1 <- R1 + R2;
R0 <- R0 / R1;
R1 <- MEM[a];
R0 <- R1 + R0
```

**Trois registres** sont employés.

### Q16

#### Solution

L'arbre de $W$ est le suivant. L'ordre des fils est celui des opérandes.

```text
+
├── a
└── /
    ├── *
    │   ├── -
    │   │   ├── b
    │   │   └── c
    │   └── -
    │       ├── d
    │       └── e
    └── +
        ├── f
        └── g
```

### Q17

#### Solution

On efface les symboles de Q16, on place la racine sous les descendants par symétrie et on lui ajoute le tronc. Pour décrire le dessin obtenu, chaque ligne du tableau donne l'épaisseur d'une arête entrante et celles des deux arêtes qui la poursuivent en montant.

| Nœud repéré avant effacement | Arête entrante | Fille gauche | Fille droite |
| --- | ---: | ---: | ---: |
| Somme à la racine | 3 (tronc) | 1 | 3 |
| Division | 3 | 3 | 2 |
| Produit | 3 | 2 | 2 |
| Chaque différence | 2 | 1 | 1 |
| Somme $f+g$ | 2 | 1 | 1 |

Soit $r(E)$ le nombre de registres utilisés par la stratégie de Q15 pour une expression $E$. Une feuille demande un seul registre. À un nœud interne, soient $p$ et $q$ les besoins respectifs des deux sous-expressions. Si $p\geq q$, le premier calcul utilise $p$ registres et le second en utilise $q$ pendant qu'un registre conserve le premier résultat. L'opération finale peut écraser l'un de ses opérandes, d'où un maximum de $\max(p,q+1)$ registres. Le cas $q>p$ donne $\max(q,p+1)$.

$$
r(E)=\begin{cases}
p+1 & \text{si } p=q, \\
\max(p,q) & \text{si } p\neq q.
\end{cases}
$$

Cette récurrence, avec la même valeur initiale aux feuilles, est celle de l'épaisseur. Par récurrence, **le besoin en registres de la stratégie de Q15 est exactement l'épaisseur de la forme associée**, soit 3 pour $W$. L'optimalité admise s'entend pour ces évaluations récursives, où les résultats intermédiaires sont conservés en registres.

## Troisième Partie

On lit chaque `a` comme une arête. Après cette arête, on arrive à une feuille, on continue sur l'axe, ou on explore une branche entre crochets avant de poursuivre l'axe. Lors d'un embranchement, le fils latéral joue le rôle du fils gauche et le fils axial celui du fils droit. Cet ordre du codage est indépendant des coordonnées du dessin.

### Q18

#### Solution

Le dessin étiqueté de la figure 10(ii) donne `ab[cd]ef[g[h]i]j[klm]no`. La figure 10(i) a la même structure. On remplace chaque lettre par `a` et on conserve les crochets.

**Le codage est `aa[aa]aa[a[a]a]a[aaa]aa`.**

### Q19

#### Solution

Dans un mot $u$ qui code une forme, une occurrence du facteur `[w]` code une branche **si et seulement si $w$ est bien emboîté**. En effet, les deux crochets qui bornent une branche sont appariés. Mesurée juste après le crochet ouvrant, la profondeur relative reste non négative pendant $w$ et revient à zéro à la fin de $w$. Réciproquement, si $w$ a cette propriété, le crochet qui le suit est le premier qui referme le crochet ouvrant choisi. Les deux bornent donc une branche du codage. La condition sur les profondeurs équivaut aux règles d'emboîtement du sujet, par découpage au premier retour à zéro après chaque crochet ouvrant.

### Q20

#### Solution

On balaie l'intérieur $w$ de la branche à partir d'une profondeur nulle. Chaque `a` lu à profondeur nulle appartient à l'axe. Chaque ouverture lue à cette profondeur commence une branche latérale, que l'on lit jusqu'au crochet fermant apparié. Les blocs de lettres entre ces branches, avant la première et après la dernière, donnent les mots $x_j$.

$$
[w]=[x_1[\alpha_1]x_2[\alpha_2]\cdots x_n[\alpha_n]x_{n+1}]
$$

Pour $n=0$, l'axe est simplement $x_1$. Les limites de toutes les branches latérales sont imposées par les appariements et celles des blocs $x_j$ en découlent. **La décomposition est unique.**

### Q21

#### Solution

Une branche possède une première arête, une continuation à chaque embranchement et au plus une branche latérale par sommet. Dans sa décomposition, les blocs $x_j$ sont donc tous non vides. L'axe marqué appartient à **`a+(#a+)*`**, où `+` indique une ou plusieurs répétitions. Réciproquement, remplacer chaque `#` d'un tel axe par `[a]` donne un corps de branche valable. Si $w$ est le corps ainsi obtenu, le codage complet `a[w]a`, avec substitution de $w$, réalise l'axe voulu.

L'état $I$ est initial, $A$ est le seul état final et $P$ est un puits.

| État | `a` | `#` |
| --- | --- | --- |
| $I$ | $A$ | $P$ |
| $A$ | $A$ | $I$ |
| $P$ | $P$ | $P$ |

L'état $I$ exige la première arête d'un nouveau bloc axial. L'état $A$ indique qu'on en a lu au moins une et qu'un marqueur ou la fin du mot est possible.

### Q22

#### Solution

Pour ne retenir que les embranchements, on contracte les sommets à un seul fils. Soit $P_h$ l'ensemble des mots donnant un arbre parfait de hauteur $h$ après cette contraction et suppression du tronc. On note $a^+$ le langage des mots non vides en `a` et on utilise la concaténation de langages. Les deux crochets de la formule sont des caractères littéraux.

$$
P_0=a^+
$$

$$
P_{h+1}=a^+\mathtt{[}\,P_h\,\mathtt{]}\,P_h
$$

Une chaîne sans bifurcation aboutit à une feuille. Sinon, après la chaîne initiale, les deux sous-formes de la première bifurcation doivent donner deux arbres parfaits de la même hauteur. C'est exactement la propriété de Q3. Si on exige que l'arbre soit parfait avant contraction, on remplace $a^+$ par le singleton $\{a\}$ dans les deux formules.

Pour tester un mot, on le lit de gauche à droite avec un indice partagé. Une procédure de lecture d'un corps, arrêté par la fin du mot ou par un crochet fermant de son contexte, opère ainsi.

1. Consommer un bloc maximal non vide de `a`. Si le corps s'arrête ici, renvoyer 0.
2. Sinon, exiger et consommer un crochet ouvrant. Lire récursivement le corps latéral, puis exiger et consommer son crochet fermant.
3. Lire récursivement le corps axial qui reste. Rejeter si les deux hauteurs renvoyées diffèrent. Sinon, renvoyer leur valeur commune augmentée de 1.

On accepte si la procédure appliquée au mot entier réussit et si l'indice atteint exactement la fin. **Le temps est linéaire en la longueur du mot**, chaque caractère étant consommé une seule fois et testé un nombre borné de fois.

### Q23

#### Solution

Après contraction des sommets à un seul fils, chaque branche latérale du peigne se réduit à une feuille et la chaîne des fils droits porte tous les embranchements. Chaque branche latérale est donc un bloc non vide de `a` entre crochets. Les blocs axiaux avant, entre et après les branches sont non vides. Réciproquement, cette description donne un peigne après contraction. Le langage est **`a+(\[a+\]a+)*`**.

L'état $I$ est initial et attend un premier `a` axial. L'état $A$, seul état final, a déjà lu un `a` axial depuis le début ou depuis le dernier crochet fermant. Les états $B$ et $C$ sont dans une branche latérale, respectivement avant et après le premier `a`. L'état $P$ est un puits.

| État | `a` | `[` | `]` |
| --- | --- | --- | --- |
| $I$ | $A$ | $P$ | $P$ |
| $A$ | $A$ | $B$ | $P$ |
| $B$ | $C$ | $P$ | $P$ |
| $C$ | $C$ | $P$ | $I$ |
| $P$ | $P$ | $P$ | $P$ |

Pour le peigne strict, sans contraction, le langage est **`a(\[a\]a)*`**. On obtient son automate en envoyant aussi vers $P$ les lectures d'un `a` depuis $A$ et $C$.

### Q24

#### Solution

Un corps de forme valide suit la grammaire ci-dessous, où une occurrence de $T$ désigne un autre corps.

```text
T ::= a | aT | a[T]T
```

Les trois cas correspondent respectivement à une feuille, à un sommet à un fils et à un sommet à deux fils. Ainsi, **un mot valide commence et finit par `a`, ses crochets sont bien emboîtés et chaque crochet est immédiatement précédé et suivi de `a`.** Ces conditions sont aussi suffisantes. On lit la première arête. Si le corps continue par `a`, le suffixe est un corps valide par récurrence. S'il continue par `[`, l'emboîtement localise le crochet apparié. Le contenu et la continuation axiale satisfont chacun les mêmes conditions et sont plus courts. Le cas d'une seule arête est immédiat.

On rejette le mot vide ou un mot dont une extrémité est différente de `a`. On balaie le mot avec un compteur initialement nul. À chaque crochet, on vérifie ses deux voisins, puis on incrémente pour une ouverture et on décrémente pour une fermeture. On rejette dès que le compteur devient négatif ou qu'un caractère est hors alphabet. On accepte à la fin si le compteur est revenu à zéro. **Ce test prend $O(|u|)$ opérations et $O(1)$ mots auxiliaires.**

### Q25

#### Solution

On place le pied du tronc en $(0,0)$. Chaque nouveau sommet reçoit pour ordonnée sa profondeur depuis ce pied et pour abscisse le prochain entier disponible à cette profondeur. Les sommets d'un même niveau sont donc placés dans leur ordre de visite, la branche latérale passant avant la continuation. Une pile mémorise les points où le tracé doit reprendre après une branche.

```text
P ← (0, 0)
aller(P)
pile ← pile vide
prochain[d] ← 0 pour chaque profondeur utilisée d

pour chaque symbole de u:
    si symbole = 'a':
        d ← ordonnée(P) + 1
        Q ← (prochain[d], d)
        prochain[d] ← prochain[d] + 1
        tracer(Q)
        aller(Q)
        P ← Q
    sinon si symbole = '[':
        empiler P
    sinon:
        P ← dépiler
        aller(P)
```

Le tableau `prochain` peut avoir $|u|+1$ cases initialisées à zéro. Chaque `a` ajoute une arête à partir du sommet courant. Le dépilement replace le point courant au sommet de bifurcation, sans ajouter d'arête. L'emboîtement associe à chaque retour le bon point de reprise. **Le dessin réalise ainsi exactement la structure du mot** en temps $O(|u|)$.

## Bilan

L'épaisseur se calcule par parcours postfixe. Elle augmente quand les deux fils ont la même épaisseur, ce qui explique à la fois les lignes diagonales des arbres parfaits et le besoin d'un registre supplémentaire pour deux calculs de même coût. Pour les codages, l'appariement des crochets donne les sous-arbres. Un automate suffit à reconnaître les axes marqués ou les peignes, et un compteur ou une pile traite les codages emboîtés selon que l'on veut les reconnaître ou les dessiner.
