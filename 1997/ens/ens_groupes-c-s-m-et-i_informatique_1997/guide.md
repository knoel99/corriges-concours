# ENS Groupes C/S, M et I — Informatique 1997 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve commune aux ENS d'Ulm et de Lyon dure quatre heures, sans calculatrice. Ses 25 questions étudient les formes arborescentes sous trois angles. La première partie définit leur épaisseur et leur matrice de ramification, puis propose deux algorithmes de synthèse. La deuxième relie l'épaisseur au coût en registres de l'évaluation d'une expression. La troisième code et dessine des formes par des mots à crochets.

La taille $n$ est le nombre de nœuds internes. La hauteur $H$ est le nombre maximal d'arêtes sur un chemin de la racine à une feuille dans l'arbre sous-jacent. Le tronc appartient à la forme arborescente et porte l'épaisseur de la racine.

**Ordre de travail.** Après le préambule, Q2 à Q4 fixent la lecture de la matrice. Q13 à Q16 forment un bloc calculatoire abordable et les programmes donnent un test concret de Q17. Prévoir un temps propre pour les questions de reconnaissance. Le découpage de Q20 se retrouve dans les tests de Q22 à Q24, et les contraintes sur les branches latérales rendent les automates plus simples à construire. En cas de blocage sur le dénombrement ou la terminaison, on peut avancer sur les programmes de la deuxième partie.

## Première Partie

On calcule d'abord une matrice de ramification et on étudie deux formes extrêmes. La suite distingue deux contraintes de synthèse, une taille imposée en Q10 et une épaisseur imposée en Q11.

**Rappel de cours.** Une preuve structurelle sur un arbre commence à la feuille, puis déduit une propriété du père à partir de celles de ses fils. Un parcours postfixe exécute cette dépendance dans le même ordre. Pour une quantité à la racine, un choix de sous-arbre minimal peut être plus simple qu'une récurrence sur toutes les formes. Les matrices utilisent ici des proportions conditionnées par l'épaisseur entrante, avec un dénominateur propre à chaque ligne.

### Q1

> [!INDICATION]
> Repérer dans le sujet le dessin qui reprend le même arbre avec les arêtes étiquetées.

> [!INDICATION]
> À chaque embranchement, noter à la fois la paire des épaisseurs filles et l'épaisseur qui arrive. Quel effectif faut-il utiliser pour normaliser chaque ligne ?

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

Le total de la deuxième ligne est rapporté à 7. Une division par 9 rapporterait le comptage à l'ensemble des nœuds internes et donnerait une autre statistique.

> [!METHODE]
> Faire un tableau d'effectifs bruts avant de diviser. La colonne « épaisseur de l'arête entrante » permet de regrouper les couples qui partagent un dénominateur.

### Q2

> [!INDICATION]
> Fixer une épaisseur $k>1$. Relier les objets du dénominateur aux embranchements comptés dans les numérateurs. Pour justifier leur existence, suivre à chaque embranchement la fille la plus épaisse.

#### Solution

La somme de la première ligne vaut 1 par définition. Pour $k\geq 2$, chaque arête d'épaisseur $k$ mène à un nœud interne. En continuant par une fille d'épaisseur maximale, on finit à une feuille. À chaque pas l'épaisseur reste constante ou baisse d'une unité. Ainsi, toutes les épaisseurs de 1 à $\operatorname{ep}(t)$ apparaissent.

Les nœuds au bout des arêtes d'épaisseur $k$ se répartissent en classes disjointes, celles des couples $(i,k)$ avec $1\leq i<k$ et celle du couple $(k-1,k-1)$. Leurs effectifs totalisent $N_t(k)$, qui est le dénominateur commun des coefficients de la ligne. **Chaque ligne a pour somme 1.**

### Q3

> [!INDICATION]
> Raisonner niveau par niveau. Utiliser la stricte binarité pour déduire le nombre de sommets au niveau suivant si aucune feuille n'est encore possible.

> [!INDICATION]
> Calculer l'épaisseur d'un sous-arbre parfait à partir de sa hauteur restante, puis repérer le type de bifurcation associé à chaque ligne.

#### Solution

Dans un arbre parfait de hauteur $h$, chaque nœud à profondeur $d<h$ a deux fils, car le niveau suivant est plein. Les feuilles sont donc exactement à profondeur $h$. Réciproquement, si toutes les feuilles sont à profondeur $h$, chaque nœud à profondeur $d<h$ a deux fils par stricte binarité. En partant de la racine, on obtient $2^d$ nœuds à chaque profondeur $d\leq h$. **L'arbre est parfait.**

Un sous-arbre de hauteur restante $r$ dans cet arbre a pour épaisseur $r+1$, par récurrence. Aux feuilles, cette épaisseur vaut 1. À tout nœud interne d'épaisseur $k$, les deux arêtes filles ont la même épaisseur $k-1$, donc seul le coefficient diagonal de la ligne $k$ est non nul.

$$
\boxed{R(t)=I_{h+1}}
$$

> [!PIEGE]
> La hauteur compte les arêtes de l'arbre sous-jacent. L'épaisseur commence à 1 à la feuille et le tronc porte la valeur calculée à la racine. Ces points de départ expliquent le décalage d'une unité.

### Q4

> [!INDICATION]
> Partir du dernier embranchement sur la chaîne des fils droits. Remonter cette chaîne et noter à quel endroit la biépaisseur change.

#### Solution

Si $h=0$, l'arbre se réduit à une feuille et $R(t)=(1)$. Pour $h\geq 1$, les $h$ nœuds internes sont sur la chaîne des fils droits. Le dernier a deux feuilles et reçoit l'épaisseur 2. Tous les précédents ont une fille d'épaisseur 1 et une d'épaisseur 2. Ils reçoivent donc eux aussi l'épaisseur 2.

On compte $h-1$ biépaisseurs $(1,2)$ et une biépaisseur $(1,1)$ parmi les $h$ arêtes d'épaisseur 2.

$$
\boxed{R(t)=\begin{pmatrix}
1 & 0 \\
\frac{h-1}{h} & \frac{1}{h}
\end{pmatrix}}
$$

Par exemple, pour $h=1$, les deux fils de la racine sont des feuilles et la matrice est l'identité d'ordre 2. Pour des peignes plus hauts, l'effectif diagonal de la ligne 2 reste constant pendant que le nombre de prolongements d'épaisseur 2 augmente.

### Q5

> [!INDICATION]
> Comparer une division en deux arêtes de même épaisseur à celle qui conserve une grosse arête et crée une petite branche latérale. Localiser ces deux événements dans la matrice.

#### Solution

Un coefficient diagonal élevé indique qu'une arête d'épaisseur $k$ se divise souvent en deux branches de même épaisseur $k-1$. Des divisions répétées de ce type, à plusieurs niveaux d'épaisseur, évoquent une forme **touffue**. Quand le poids se concentre dans les premières colonnes bien en dessous de la diagonale, une branche d'épaisseur $k$ se prolonge souvent par une branche de même épaisseur et porte une branche latérale mince. Cela évoque une forme **effilée**. La matrice décrit des fréquences de branchement et laisse libres la disposition des nœuds et la géométrie du dessin.

### Q6

> [!INDICATION]
> Dans un arbre non réduit à une feuille, prendre un nœud interne de profondeur maximale. Utiliser ensuite la monotonie de l'épaisseur quand on remonte.

> [!INDICATION]
> Une fois la borne minimale trouvée, se demander si un nœud peut avoir deux fils eux-mêmes internes sans dépasser cette borne.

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

Pour $n=3$, les deux positions successives du fils interne donnent quatre chemins possibles. Le nœud interne terminal a déjà ses deux feuilles, donc il n'ajoute aucun choix gauche-droite au dénombrement.

### Q7

> [!INDICATION]
> Choisir un arbre de taille minimale pour l'épaisseur imposée. Un de ses sous-arbres propres peut-il avoir la même épaisseur ?

> [!INDICATION]
> Pour obtenir toutes les tailles au-delà de ce minimum, chercher quel type de nouvelle racine augmente la taille sans changer l'épaisseur.

#### Solution

L'épaisseur 1 correspond à la seule taille $n=0$. Pour $h\geq 2$, soit $m_h$ la taille minimale d'un arbre d'épaisseur $h$. Il existe un tel arbre, par Q3. La racine d'un arbre minimal ne peut avoir un fils d'épaisseur $h$, car ce fils donnerait à lui seul un arbre plus petit de la même épaisseur. Ses deux fils ont donc l'épaisseur $h-1$. Réciproquement, on peut joindre deux arbres minimaux d'épaisseur $h-1$ sous une racine.

$$
m_h=1+2m_{h-1}
$$

Avec $m_1=0$, on obtient $m_h=2^{h-1}-1$. À partir d'un arbre minimal, ajouter une nouvelle racine ayant l'ancien arbre et une feuille pour fils augmente la taille d'une unité et conserve l'épaisseur $h\geq 2$. **Toutes les tailles entières $n\geq 2^{h-1}-1$ sont donc possibles lorsque $h\geq 2$.**

> [!METHODE]
> Pour une taille minimale à valeur imposée, écarter d'abord les sous-arbres propres qui satisfont déjà la contrainte. Il reste à étudier les embranchements qui créent cette valeur.

### Q8

> [!INDICATION]
> Décrire les champs d'un enregistrement. Compter ensuite les arêtes en sommant les nombres de fils, puis en déduire le nombre d'enregistrements nécessaires.

#### Solution

On peut stocker un enregistrement par nœud, indiquant s'il s'agit d'une feuille et, pour un nœud interne, les références ordonnées vers ses deux fils. Une référence désigne la racine. Pour conserver le dessin à précision fixée, on peut ajouter les coordonnées de chaque sommet et l'épaisseur de chaque arête, tronc compris.

Un arbre de taille $n$ a $2n$ arêtes sans le tronc, puisqu'il a deux arêtes sortantes par nœud interne. Il a donc $2n+1$ nœuds. À raison d'un nombre constant de mots par enregistrement, **le stockage occupe $\Theta(n+1)$ mots**. Si la précision des données géométriques est variable, il faut ajouter leur coût de représentation. Le langage peut changer le format des références ou le surcoût des enregistrements. À représentation de coût constant par nœud, l'ordre de grandeur découle de la structure et du nombre de nœuds.

Si l'on souhaite uniquement stocker la topologie, un parcours préfixe peut émettre un bit par nœud, par exemple `1` pour un nœud interne et `0` pour une feuille. À la relecture d'un `1`, on décode deux sous-arbres successifs, et à la relecture d'un `0`, on renvoie une feuille. Ce codage occupe $2n+1$ bits, au prix d'un décodage pour obtenir les références explicites.

### Q9

> [!INDICATION]
> Déterminer quelles valeurs doivent être déjà connues lorsqu'on étiquette un nœud. Pour l'espace auxiliaire, compter les appels simultanément actifs.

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

Par exemple, une fourche entre deux feuilles produit l'épaisseur 2. Si son parent a une feuille comme autre fils, la comparaison des deux valeurs conserve l'épaisseur 2. Cette trace manuelle permet de vérifier le cas d'égalité et le cas d'inégalité du programme.

### Q10

> [!INDICATION]
> Maintenir une collection qui donne accès à la feuille de rang $i$ en temps constant. Convertir le tirage réel en indice de cette collection.

> [!INDICATION]
> Un remplacement retire une feuille et en ajoute deux. Chercher comment réutiliser immédiatement la case devenue libre.

#### Solution

On maintient un tableau de références contenant exactement les feuilles courantes. On part d'une feuille seule. Tant que l'arbre contient moins de $n$ nœuds internes, on sélectionne une feuille, on lui crée deux filles, on remplace son entrée par la fille gauche et on ajoute la fille droite en fin de tableau. Le premier développement, pour $n\geq 1$, donne le point de départ de l'énoncé.

Si le tableau a $L$ entrées numérotées de 0 à $L-1$, on choisit celle d'indice $\min(L-1,\lfloor Lr_1()\rfloor)$. Avec une loi uniforme sur $]0,1[$, les $L$ feuilles ont la même probabilité de sélection à cette étape. Le minimum traite aussi le cas où le générateur renvoie exactement 1.

On préalloue un tableau de $n+1$ places. Un développement ajoute un nœud interne et coûte un temps constant, en supposant le tirage de coût constant. **Le temps et l'espace occupé sont $\Theta(n+1)$.**

Même avec des tirages uniformes et indépendants, les formes de taille finale donnée peuvent avoir des probabilités différentes. À taille 3, la forme parfaitement équilibrée peut être obtenue en développant la feuille gauche puis la droite, ou l'inverse. Chacune des quatre formes en chaîne provient d'un seul ordre de développements. Les deux historiques de la forme équilibrée ont chacun probabilité $1/6$.

> [!METHODE]
> Quand une liste de candidats doit permettre à la fois un tirage par rang et des remplacements, un tableau dense donne accès à chaque candidat sans parcourir l'arbre.

### Q11

> [!INDICATION]
> Ne conserver dans les arêtes à traiter que celles qui devront engendrer deux filles.

> [!INDICATION]
> Suivre une seule arête au fil de ses descendantes. Identifier les tirages qui permettent à son épaisseur de rester constante.

#### Solution

On crée le tronc d'étiquette $s$ et une pile d'arêtes terminales à développer, dans laquelle on place le tronc si $s>1$. Tant que la pile contient une arête, on la dépile, on lit son étiquette $k$ puis on appelle $r_{2,k}()$. Pour une réponse $i<k$, on crée deux arêtes filles d'étiquettes $k$ et $i$. Sinon, on crée deux arêtes d'étiquette $k-1$. On empile chacune des nouvelles arêtes dont l'étiquette dépasse 1.

Si la pile se vide, toutes les arêtes terminales sont d'épaisseur 1 et toutes les étiquettes internes vérifient la règle de calcul de l'épaisseur. Par récurrence depuis les feuilles, le tronc a donc l'épaisseur voulue $s$.

**L'arrêt peut échouer.** Pour $s=2$, la fonction $r_{2,2}$ peut toujours renvoyer 1. Chaque développement d'une arête d'épaisseur 2 crée alors une nouvelle arête terminale de même épaisseur. Pour chaque $k>1$, c'est un tirage diagonal qui met fin à une chaîne persistante d'étiquette $k$.

Le cas $s=1$ se termine immédiatement, avec le tronc seul. Pour $s>1$, empiler les deux filles seulement si elles restent à développer suffit, car toute arête étiquetée 1 représente déjà une feuille au sens de la règle.

### Q12

> [!INDICATION]
> Pour une épaisseur fixée, comparer le nombre d'appels du générateur à ce que compte le dénominateur de la ligne correspondante.

> [!INDICATION]
> Distinguer les fréquences mesurées dans un arbre et celles mesurées sur une suite longue de tirages. Reprendre la lecture géométrique des coefficients de Q5.

#### Solution

On suppose les coefficients de $M$ positifs ou nuls, comme l'exige leur interprétation en fréquences. Pour un arbre terminé, chaque arête d'épaisseur $k>1$ a donné lieu à un appel de $r_{2,k}$. Pour $i<k$, le nombre de réponses $i$ est le nombre de nœuds de biépaisseur $(i,k)$. Le nombre de réponses $k$ compte les nœuds de biépaisseur $(k-1,k-1)$. **Les coefficients de la ligne $k$ de $R(t)$ sont donc les fréquences mesurées sur les appels de cette ligne.**

On peut espérer retrouver les proportions de $M$ en cumulant les effectifs d'un grand nombre d'appels par épaisseur, typiquement en regroupant plusieurs réalisations. Dans un arbre isolé, l'effectif d'une ligne dépend lui-même des tirages, et la fréquence peut s'écarter de la proportion cible. D'après Q5, privilégier des coefficients diagonaux élevés tend à produire des formes touffues, tandis que favoriser les petites colonnes hors diagonale tend à produire des formes effilées.

Si les tirages sont indépendants, de probabilités données par $M$, et si $M_{k,k}>0$ pour chaque $k>1$, l'arrêt a lieu presque sûrement. Chaque chaîne d'épaisseur $k$ finit alors par rencontrer un tirage diagonal. En raisonnant des épaisseurs les plus grandes vers les plus petites, chaque épaisseur ne reçoit qu'un nombre fini de chaînes issues des épaisseurs supérieures. Si le choix diagonal d'une épaisseur $k>1$ est impossible, une sortie finie d'épaisseur $s\geq k$ est impossible, car cette épaisseur doit apparaître (Q2) et toute chaîne ainsi créée doit se terminer sur un choix diagonal.

À l'épaisseur du tronc, une seule chaîne de cette épaisseur existe. Sa dernière bifurcation fournit l'unique tirage diagonal de la ligne correspondante. Si $s=2$ et $M_{2,2}=1/2$, la moitié des arbres obtenus par tirages indépendants ont une unique bifurcation et présentent alors $R_{2,2}=1$. Cet exemple explique pourquoi la fréquence visée par le générateur s'observe sur un ensemble de tirages.

> [!PIEGE]
> Distinguer l'arrêt certain sous une règle qui force la fin de chaque chaîne, l'arrêt presque sûr sous des hypothèses probabilistes et les fréquences annoncées par l'énoncé. Les hypothèses sur le générateur déterminent la conclusion possible.

## Deuxième Partie

Les ordres gauche-droite et droite-gauche modifient la durée pendant laquelle un résultat reste dans un registre. La stratégie de Q15 exploite cette différence localement, à chaque opération binaire.

**Rappel de cours.** Un résultat intermédiaire reste dans un registre jusqu'à sa dernière utilisation. Une instruction du modèle peut écraser une de ses sources, puisque l'opération lit d'abord ses opérandes. Le nombre de registres utilisés par un programme se contrôle donc en suivant les valeurs qui doivent rester disponibles au même instant.

Dans les programmes, `MEM[x]` désigne la case où est stockée la valeur de la variable `x`. Le résultat final est laissé dans `R0`.

### Q13

> [!INDICATION]
> Tracer un tableau des registres occupés après chaque instruction. Pendant le calcul de la seconde différence, conserver les résultats déjà obtenus qui seront relus.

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

On peut contrôler le pic de mémoire au moment de la seconde soustraction. Le registre de $a$ servira pour la somme extérieure, celui de $b-c$ pour le produit, et la soustraction a besoin des deux opérandes chargés.

### Q14

> [!INDICATION]
> Parcourir d'abord chaque fils droit. Au moment de la soustraction, choisir les sources selon la formule, indépendamment de l'ordre dans lequel elles ont été chargées.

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

> [!PIEGE]
> L'ordre d'évaluation commande les chargements. L'ordre des opérandes commande les sources de `-` et de `/`. Écrire explicitement la valeur contenue dans chaque registre avant ces opérations.

### Q15

> [!INDICATION]
> Calculer d'abord les demandes en registres des plus petites sous-expressions. Pour combiner deux calculs, réserver une place au résultat obtenu en premier.

> [!INDICATION]
> Comparer le coût du numérateur et du dénominateur avant d'écrire les chargements. Appliquer de nouveau la comparaison à la somme extérieure.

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

Le fait de garder le produit dans `R0` laisse `R1` et `R2` disponibles pour calculer $f+g$. Une fois la division faite, `R1` peut être réutilisé pour charger $a$. Si le résultat doit être enregistré en mémoire, on ajoute `MEM[W] <- R0`.

### Q16

> [!INDICATION]
> Commencer par l'opération effectuée en dernier. Ses opérandes forment les deux sous-arbres de la racine. Lire les opérations de même priorité dans leur ordre usuel.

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

> [!INDICATION]
> Associer à chaque sous-expression l'épaisseur de son arête entrante dans la forme.

> [!INDICATION]
> Pour deux besoins $p$ et $q$, séparer le coût de la première évaluation, le coût de la seconde en présence d'un résultat conservé et celui de l'opération finale.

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

Les deux sous-résultats sont conservés simultanément juste avant l'opération finale, mais le maximum les prend déjà en compte, car $q\geq 1$ dans le premier cas et $p\geq 1$ dans le second. Si le modèle permet de sauvegarder librement chaque intermédiaire en mémoire, on peut utiliser deux registres en effectuant davantage de chargements et de rangements. Le coût total en registres de la stratégie demandée reste celui calculé ci-dessus.

> [!METHODE]
> Pour prouver une égalité entre deux paramètres définis sur un arbre, faire correspondre le cas feuille, puis les cas possibles du calcul à un nœud interne.

## Troisième Partie

La fin du sujet passe de l'appariement des crochets à la reconnaissance de familles de formes, puis au dessin. Les parties régulières appellent des automates finis. L'emboîtement arbitraire demande de mémoriser une profondeur ou des points de reprise.

**Rappel de cours.** On associe une variation de $+1$ à une ouverture, de $-1$ à une fermeture et de 0 à une lettre. Un mot bien emboîté a une profondeur non négative sur tous ses préfixes et nulle à la fin. Dans un automate fini déterministe, chaque lecture fixe un unique nouvel état. Un état puits absorbe les préfixes qu'aucun suffixe ne peut rendre valides.

On lit chaque `a` comme une arête. Après cette arête, on arrive à une feuille, on continue sur l'axe, ou on explore une branche entre crochets avant de poursuivre l'axe. Lors d'un embranchement, le fils latéral joue le rôle du fils gauche et le fils axial celui du fils droit. Cet ordre du codage est indépendant des coordonnées du dessin.

### Q18

> [!INDICATION]
> Comparer les deux dessins de la figure 10. Dans le mot fourni pour le dessin étiqueté, distinguer les symboles d'arête des délimiteurs.

#### Solution

Le dessin étiqueté de la figure 10(ii) donne `ab[cd]ef[g[h]i]j[klm]no`. La figure 10(i) a la même structure. On remplace chaque lettre par `a` et on conserve les crochets.

**Le codage est `aa[aa]aa[a[a]a]a[aaa]aa`.**

### Q19

> [!INDICATION]
> Partir du crochet ouvrant considéré et suivre la profondeur relative. À quel moment le crochet fermant qui lui est associé peut-il apparaître ?

#### Solution

Dans un mot $u$ qui code une forme, une occurrence du facteur `[w]` code une branche **si et seulement si $w$ est bien emboîté**. En effet, les deux crochets qui bornent une branche sont appariés. Mesurée juste après le crochet ouvrant, la profondeur relative reste non négative pendant $w$ et revient à zéro à la fin de $w$. Réciproquement, si $w$ a cette propriété, le crochet qui le suit est le premier qui referme le crochet ouvrant choisi. Les deux bornent donc une branche du codage. La condition sur les profondeurs équivaut aux règles d'emboîtement du sujet, par découpage au premier retour à zéro après chaque crochet ouvrant.

Dans `a[a[a]a]a`, si l'on part juste après le crochet extérieur, le crochet fermant intérieur fait passer la profondeur relative de 1 à 0. Si l'on part juste après le crochet intérieur, cette même fermeture fait passer la profondeur de 0 à $-1$. Le premier passage à $-1$ signale le crochet apparié à l'ouverture choisie.

### Q20

> [!INDICATION]
> Chercher à quelle profondeur les lettres appartiennent directement à l'axe de la branche.

> [!INDICATION]
> Quand un crochet ouvrant est rencontré à cette profondeur, utiliser son appariement pour délimiter d'un seul coup un facteur latéral.

#### Solution

On balaie l'intérieur $w$ de la branche à partir d'une profondeur nulle. Chaque `a` lu à profondeur nulle appartient à l'axe. Chaque ouverture lue à cette profondeur commence une branche latérale, que l'on lit jusqu'au crochet fermant apparié. Les blocs de lettres entre ces branches, avant la première et après la dernière, donnent les mots $x_j$.

$$
[w]=[x_1[\alpha_1]x_2[\alpha_2]\cdots x_n[\alpha_n]x_{n+1}]
$$

Pour $n=0$, l'axe est simplement $x_1$. Les limites de toutes les branches latérales sont imposées par les appariements et celles des blocs $x_j$ en découlent. **La décomposition est unique.**

Dans `[a[a]aa[aa]a]`, les deux branches latérales sont `[a]` et `[aa]`. Les trois blocs axiaux sont `a`, `aa` et `a`. L'axe est `aaaa` et l'axe marqué `a#aa#a`. Cette lecture ne remplace que les branches latérales immédiates par des marqueurs, même lorsque leur contenu est lui-même emboîté.

### Q21

> [!INDICATION]
> Entre deux marqueurs, que doit faire l'axe pour que les deux branches soient attachées à des sommets distincts ? Examiner aussi ses deux extrémités.

> [!INDICATION]
> Pour construire l'automate, mémoriser si une arête axiale est encore nécessaire avant d'accepter un nouveau marqueur ou la fin.

#### Solution

Une branche possède une première arête, une continuation à chaque embranchement et au plus une branche latérale par sommet. Dans sa décomposition, les blocs $x_j$ sont donc tous non vides. L'axe marqué appartient à **`a+(#a+)*`**, où `+` indique une ou plusieurs répétitions. Réciproquement, remplacer chaque `#` d'un tel axe par `[a]` donne un corps de branche valable. Si $w$ est le corps ainsi obtenu, le codage complet `a[w]a`, avec substitution de $w$, réalise l'axe voulu.

L'état $I$ est initial, $A$ est le seul état final et $P$ est un puits.

| État | `a` | `#` |
| --- | --- | --- |
| $I$ | $A$ | $P$ |
| $A$ | $A$ | $I$ |
| $P$ | $P$ | $P$ |

L'état $I$ exige la première arête d'un nouveau bloc axial. L'état $A$ indique qu'on en a lu au moins une et qu'un marqueur ou la fin du mot est possible.

Un marqueur final serait une bifurcation sans arête de continuation. Deux marqueurs consécutifs décriraient deux départs latéraux au même sommet en plus de cette continuation. Ces deux préfixes expliquent l'attente d'un `a` après un marqueur.

### Q22

> [!INDICATION]
> Identifier la première bifurcation du mot et appliquer le même test à chacun de ses deux fils. Que doit-on renvoyer en plus d'un booléen ?

> [!INDICATION]
> Pour la version où seules les bifurcations comptent, examiner le rôle d'une suite de plusieurs `a` avant le premier crochet.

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

Le mot `aa[a]aa` est accepté avec contraction à hauteur 1. Son préfixe de deux arêtes arrive au premier embranchement et chacun des deux fils aboutit à une feuille sans autre bifurcation. En revanche, dans `a[a]a[a]a`, le corps latéral de la première bifurcation a hauteur 0 et sa continuation hauteur 1.

> [!METHODE]
> Associer au test d'une propriété récursive la donnée qui permet de combiner deux réponses. Ici, calculer la hauteur en même temps que la validité évite de refaire des parcours.

### Q23

> [!INDICATION]
> Demander à quoi se réduit un fils latéral et ce que cela interdit dans son facteur entre crochets.

> [!INDICATION]
> Dans l'automate, distinguer la lecture de l'axe et celle d'une branche latérale. Dans chacun de ces contextes, mémoriser si une première arête a été lue.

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

Par exemple, `aa[aa]a[a]aa` respecte les deux niveaux de lecture. L'automate interdit une ouverture lorsque la lecture se trouve déjà dans un bloc latéral. C'est ce qui maintient les embranchements sur la tige du peigne.

### Q24

> [!INDICATION]
> Compléter le test d'appariement de Q19 par des contraintes locales. Regarder les deux voisins de chaque ouverture et de chaque fermeture.

> [!INDICATION]
> Pour la suffisance, enlever la première arête et distinguer le cas feuille, le cas unaire et le cas binaire.

#### Solution

Un corps de forme valide suit la grammaire ci-dessous, où une occurrence de $T$ désigne un autre corps.

```text
T ::= a | aT | a[T]T
```

Les trois cas correspondent respectivement à une feuille, à un sommet à un fils et à un sommet à deux fils. Ainsi, **un mot valide commence et finit par `a`, ses crochets sont bien emboîtés et chaque crochet est immédiatement précédé et suivi de `a`.** Ces conditions sont aussi suffisantes. On lit la première arête. Si le corps continue par `a`, le suffixe est un corps valide par récurrence. S'il continue par `[`, l'emboîtement localise le crochet apparié. Le contenu et la continuation axiale satisfont chacun les mêmes conditions et sont plus courts. Le cas d'une seule arête est immédiat.

On rejette le mot vide ou un mot dont une extrémité est différente de `a`. On balaie le mot avec un compteur initialement nul. À chaque crochet, on vérifie ses deux voisins, puis on incrémente pour une ouverture et on décrémente pour une fermeture. On rejette dès que le compteur devient négatif ou qu'un caractère est hors alphabet. On accepte à la fin si le compteur est revenu à zéro. **Ce test prend $O(|u|)$ opérations et $O(1)$ mots auxiliaires.**

Le mot `a[a][a]a` est bien emboîté, mais ses deux crochets centraux se touchent. Il coderait deux départs latéraux au même sommet, en plus d'une continuation. En cours de balayage, un compteur négatif signale une fermeture sans ouverture correspondante, et un compteur final positif signale une ouverture encore en attente.

### Q25

> [!INDICATION]
> Sur `[`, mémoriser l'endroit d'où part la branche. Quel appel utiliser sur `]` pour revenir à cet endroit ?

> [!INDICATION]
> Choisir des coordonnées pour chaque nouveau sommet à partir de la profondeur depuis le pied et d'un compteur propre à cette profondeur.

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

Pour `a[a]a`, le premier segment arrive au point $(0,1)$. La branche mène ensuite à $(0,2)$. Le crochet fermant ramène le point courant à $(0,1)$, d'où le dernier segment rejoint $(1,2)$. Le tableau des abscisses se met à jour à chaque création de sommet, y compris lorsque le point courant revient à une profondeur déjà visitée.

## Bilan

- **Arbres.** Revoir les relations entre feuilles, taille et hauteur, la preuve structurelle et le parcours postfixe. Refaire Q6 avec des arbres ordonnés, puis en identifiant les échanges de fils.
- **Évaluation.** Sur une nouvelle expression, annoter chaque nœud de son besoin en registres avant d'écrire le programme. Q15 à Q17 donnent une méthode de contrôle pour les soustractions et les quotients.
- **Langages.** Refaire Q21 et Q23 en tirant les états des préfixes possibles. Pour des crochets de profondeur arbitraire, partir du compteur de Q24, puis retrouver ce que la pile de Q25 mémorise en plus.

L'épaisseur se calcule par parcours postfixe. Elle augmente quand les deux fils ont la même épaisseur, ce qui explique à la fois les lignes diagonales des arbres parfaits et le besoin d'un registre supplémentaire pour deux calculs de même coût. Pour les codages, l'appariement des crochets donne les sous-arbres. Un automate suffit à reconnaître les axes marqués ou les peignes, et un compteur ou une pile traite les codages emboîtés selon que l'on veut les reconnaître ou les dessiner.
