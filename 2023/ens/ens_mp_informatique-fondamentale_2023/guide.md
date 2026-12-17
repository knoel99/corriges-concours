# ENS MP — Informatique fondamentale 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/94cea2ed1aeab73ad38d99ae3926b622635d43fc#diff-07dac6c5ea809acd0c8b40d95eea3442c0a43b80c251062e31c062c183967fa0) |

## Présentation du sujet

La composition **Concision et ambiguïté**, commune aux filières MP et MPI, dure quatre heures, sans calculatrice. Elle compte 34 questions. Son fil directeur est le suivant. Un automate peut essayer plusieurs lectures d’un mot. Que gagne-t-on en nombre d’états si on lui permet aussi de réussir de plusieurs façons ?

- **Partie 1, Q1.1 à Q1.8.** On compare trois automates puis on renverse les calculs. Les exemples de la figure 1 donnent des points d’appui pour tout le sujet.
- **Partie 2, Q2.1 à Q2.9.** On synchronise plusieurs lectures et on ramène une question sur les mots à un parcours de graphe. Il faut justifier l’algorithme, sa représentation et sa complexité.
- **Partie 3, Q3.1 à Q3.6.** On compare deux façons de repérer une lettre à distance fixée de la fin. Un argument de prolongement oblige un automate déterministe complet à conserver beaucoup d’information.
- **Partie 4, Q4.1 à Q4.11.** Pour détecter une répétition, on compare le choix d’une lettre et la mémorisation d’un ensemble. La difficulté principale consiste à déduire une borne sur le nombre d’états à partir du rang d’une matrice réelle.

**Gestion du temps.** Une répartition possible est de consacrer 35 minutes à la partie 1, 65 à la partie 2, 40 à la partie 3 et 85 à la partie 4, en gardant 15 minutes de relecture. Les deux premières parties sont indépendantes. Si la généralisation de Q2.8 résiste, on peut passer aux constructions de Q3.1 et Q4.1. En fin d’épreuve, les questions Q4.9 à Q4.11 restent accessibles en admettant le calcul du rang.

**Notations.** Un arc $p\xrightarrow{x}q$ consomme une lettre. Seuls les arcs donnés dans les constructions existent. On note $\varepsilon$ le mot vide. L’étoile dans $\Sigma^*$ autorise toutes les longueurs, y compris zéro.

## Partie 1 — Déterminisme et ambiguïté

**Rappel de cours.** Sur un mot fixé de longueur $m$, un calcul est une suite de $m+1$ états partant d’un état initial et respectant les étiquettes. Il accepte si son dernier état est final. Le degré $d_A(w)$ compte uniquement les calculs acceptants. Sur $\varepsilon$, chaque état à la fois initial et final donne un calcul acceptant.

### Q1.1

> [!INDICATION]
> Dans chaque dessin, repérer le seul arc qui permet de changer d’état. Chercher ce que sa présence impose au mot.

#### Solution

Les trois automates reconnaissent **les mots sur $\{a,b\}$ qui contiennent au moins un $b$**.

### Q1.2

> [!INDICATION]
> Vérifier le nombre d’états initiaux, puis fixer à la fois l’état de départ et la lettre lue. Compter les destinations possibles, boucles comprises.

#### Solution

Les trois automates partent uniquement de $1$. La figure se traduit par la table suivante. Chaque case donne l’ensemble des destinations.

| État de départ et lettre | $\mathcal A_1$ | $\mathcal A_2$ | $\mathcal A_3$ |
|---|---|---|---|
| $1$ sur $a$ | $\{1\}$ | $\{1\}$ | $\{1\}$ |
| $1$ sur $b$ | $\{1,2\}$ | $\{1,2\}$ | $\{2\}$ |
| $2$ sur $a$ | $\{2\}$ | $\{2\}$ | $\{2\}$ |
| $2$ sur $b$ | $\{2\}$ | $\varnothing$ | $\{2\}$ |

Le choix entre la boucle et le changement d’état sur un même $b$ rend **$\mathcal A_1$ et $\mathcal A_2$ non déterministes**. Toutes les cases de la dernière colonne sont des singletons, donc **$\mathcal A_3$ est déterministe**.

> [!PIEGE]
> Une case vide indique un défaut de complétude. La définition du déterminisme donnée ici autorise une telle case, puisqu’elle impose au plus un successeur.

### Q1.3

> [!INDICATION]
> Pour un mot contenant plusieurs $b$, décrire un calcul acceptant par la position où il quitte l’état $1$.

> [!INDICATION]
> Tester une position candidate en examinant les lettres qu’il faudrait lire sur les boucles avant et après le changement d’état.

#### Solution

L’état final est $2$ et il n’y a aucun retour de $2$ à $1$. Un calcul acceptant change donc d’état exactement une fois. Une fois la position du changement choisie, les autres étapes sont forcées.

**Dans $\mathcal A_1$**, les deux états bouclent sur les deux lettres. Chaque occurrence de $b$ convient, donc $d_{\mathcal A_1}(w)$ est le nombre de ces occurrences. En posant $\Sigma=\{a,b\}$, on obtient

$$
\boxed{\operatorname{Amb}(\mathcal A_1)=\Sigma^*b\Sigma^*b\Sigma^*}
$$

Par exemple, $bb$ admet les suites d’états $(1,2,2)$ et $(1,1,2)$. L’automate est **ambigu**.

**Dans $\mathcal A_2$**, si la lecture quitte $1$ avant le dernier $b$, elle se bloque au $b$ suivant. Choisir le dernier $b$ est nécessaire et suffisant. Un mot qui en contient a donc exactement un calcul acceptant. Les autres en ont zéro. L’automate est **non ambigu**.

$$
\boxed{\operatorname{Amb}(\mathcal A_2)=\varnothing}
$$

**Dans $\mathcal A_3$**, le premier $b$ force le passage à $2$, où toutes les lettres sont ensuite autorisées. Là aussi l’automate est **non ambigu**.

$$
\boxed{\operatorname{Amb}(\mathcal A_3)=\varnothing}
$$

> [!METHODE]
> Pour prouver la non-ambiguïté d’un automate qui fait un choix, supposer d’abord que la lecture réussit jusqu’au bout. Chercher alors quelle position de choix cette réussite impose. Le deuxième automate illustre précisément ce raisonnement.

### Q1.4

> [!INDICATION]
> Sur un mot de deux lettres, écrire les deux transitions du calcul initial puis les parcourir en sens inverse. Dans quel ordre lit-on leurs étiquettes ?

#### Solution

Écrivons $w=a_0\ldots a_{n-1}$. Le dernier état $q_n$ est dans $F$, donc initial dans le miroir.

Si $n\ge 1$, le dernier arc inversé va de $q_n$ à $q_{n-1}$ et porte la lettre $a_{n-1}$. Plus généralement, l’arc d’indice $i$ devient $q_{i+1}\xrightarrow{a_i}q_i$. En prenant les indices par ordre décroissant, on lit ainsi

$$
\boxed{\widetilde w=a_{n-1}\ldots a_0}
$$

On arrive en $q_0$, qui appartient à $I$ et qui est donc final dans le miroir. La suite renversée est acceptante. Pour $n=0$, le mot vide reste vide et l’unique état du calcul est encore initial et final.

### Q1.5

> [!INDICATION]
> Examiner ce que donne une seconde application du renversement. En déduire ce qui arrive à deux suites d’états différentes.

#### Solution

Partons d’un calcul acceptant de $A$ sur $w$. La Q1.4 lui associe un calcul acceptant de $\widetilde A$ sur $\widetilde w$. L’opération appliquée au miroir remet toutes les transitions dans leur sens d’origine, restitue les ensembles initiaux et finaux et renverse une seconde fois chaque suite.

On a donc une bijection entre les deux ensembles de calculs acceptants, même si l’un est vide. En particulier,

$$
\boxed{d_{\widetilde A}(\widetilde w)=d_A(w)}
$$

Un mot de degré au moins deux chez l’un fournit, par renversement, un mot de même degré chez l’autre. **L’ambiguïté est préservée dans les deux sens.**

### Q1.6

> [!INDICATION]
> Supposer donnés deux calculs sur un même mot. Comparer leur premier état, puis les états qui suivent un préfixe commun.

#### Solution

Deux calculs éventuels commencent au même état, car il y a au plus un état initial. Supposons qu’ils aient atteint le même état après $i$ lettres. Ils lisent ensuite la même lettre. Comme elle admet au plus un successeur depuis cet état, ils atteignent encore le même état.

Par récurrence, les suites entières coïncident. Il y a donc au plus un calcul sur le mot, a fortiori au plus un calcul acceptant. **Tout automate déterministe est non ambigu.**

> [!PIEGE]
> À ce stade, l’existence d’un calcul n’est pas garantie. Un automate à un état, sans état initial et sans transition, est déterministe au sens du sujet et ne reconnaît aucun mot.

### Q1.7

> [!INDICATION]
> Reformuler l’hypothèse en une propriété du miroir, puis revenir à l’automate de départ avec Q1.5.

#### Solution

Le co-déterminisme de $A$ signifie que $\widetilde A$ est déterministe. La Q1.6 lui donne la non-ambiguïté. Si $A$ avait un mot ambigu, Q1.5 en donnerait aussi un pour son miroir. C’est impossible. **$A$ est non ambigu.**

### Q1.8

> [!INDICATION]
> Pour (i), faire porter le défaut de déterminisme sur des sorties et le défaut de co-déterminisme sur des entrées. Séparer les mots acceptés par leur longueur.

> [!INDICATION]
> Pour (ii) et (iii), réfléchir au nombre de calculs sur le mot vide, puis sur les puissances d’une même lettre. Faire varier les états initiaux.

#### Solution

On utilise l’alphabet $\{a,b\}$, en laissant toutes les transitions sur $b$ absentes.

**(i) Trois états.** Prenons $p$ seul initial et $r$ seul final. Sur $a$, l’état initial mène au choix à $r$ ou à $q$. De $q$, un unique arc sur $a$ mène en $r$. Il n’y a aucune sortie de $r$.

- Les deux arcs sortant de $p$ sur la même lettre excluent le déterminisme.
- Les deux arcs entrant en $r$ sur cette lettre deviennent deux sorties du miroir. Le co-déterminisme est donc exclu.
- Le chemin direct accepte $a$, celui passant par $q$ accepte $aa$. Ces deux chemins épuisent les possibilités. **Aucun mot n’est ambigu.**

**(ii) Deux états.** Donnons à $p$ et $q$ une boucle sur $a$ chacun, sans transition entre eux. Les deux sont initiaux et finaux. Un calcul sur $a^m$ reste sur son état de départ, choisi de deux façons, même lorsque $m=0$. Le langage et l’ensemble des mots ambigus sont donc **tous deux égaux au langage infini $a^*$**.

**(iii) Deux états.** Conservons les boucles et les deux états finaux, gardons seulement $p$ comme état initial et ajoutons $p\xrightarrow{a}q$. On peut ne jamais quitter $p$ ou le quitter à l’une des $m$ lettres. Ainsi

$$
d_A(a^m)=m+1
$$

Le mot vide est accepté une seule fois. Tous les autres mots acceptés sont ambigus. **Le langage $a^*$ contient strictement l’ensemble infini $aa^*$ des mots ambigus.**

## Partie 2 — Test d’ambiguïté

### 2.1 — Une construction utile

**Rappel de cours.** Un produit synchronisé fait avancer plusieurs automates sur la même lettre à chaque étape. Ici, les deux premières composantes du produit décrivent deux lectures de $A$. Le bit supplémentaire renseigne sur leur passé commun. Le sujet suppose $L(A)$ non vide dans cette partie.

### Q2.1

> [!INDICATION]
> Partir du seul triplet initial. Pour chaque lettre, former tous les couples ordonnés de successeurs avant de choisir le bit.

> [!INDICATION]
> Deux lectures peuvent arriver ensemble en $2$ après avoir suivi des chemins différents. Comparer ce cas à deux lectures qui ont toujours coïncidé.

#### Solution

Dans $\mathcal A_1$, on peut rester en $1$ sur les deux lettres. On peut aussi passer de $1$ à $2$ sur $b$. Une fois en $2$, on y reste. Les deux copies commencent en $1$, donc le triplet initial est $X=(1,1,0)$.

La lecture de $a$ ne change aucun état. Depuis $X$, la lecture de $b$ autorise quatre choix. Chaque copie choisit indépendamment de boucler en $1$ ou de passer en $2$. Notons les trois nouveaux états $Y=(2,2,0)$, $U=(1,2,1)$ et $V=(2,1,1)$.

Dans $U$ ou $V$, la copie restée au départ peut rejoindre l’autre sur $b$. On atteint alors $Z=(2,2,1)$. Le bit reste à un, car les copies ont déjà été séparées.

| État | Sur $a$ | Sur $b$ |
|---|---|---|
| $X$ | $X$ | $X,Y,U,V$ |
| $Y$ | $Y$ | $Y$ |
| $U$ | $U$ | $U,Z$ |
| $V$ | $V$ | $V,Z$ |
| $Z$ | $Z$ | $Z$ |

La table est fermée par transitions, et chaque état a été atteint depuis $X$. **Seul $Z$ est final** parmi ces cinq états. Avec $\Sigma=\{a,b\}$, le langage est

$$
\boxed{L(\widehat{\mathcal A}_1)=\Sigma^*b\Sigma^*b\Sigma^*}
$$

> [!PIEGE]
> $Y$ et $Z$ ont les mêmes deux premières composantes. Les fusionner ferait par exemple accepter le mot $b$ par le produit alors qu’il n’a qu’un seul calcul acceptant dans $\mathcal A_1$.

### Q2.2

> [!INDICATION]
> Pour (i) et (iii), examiner séparément le début, les transitions et la fin d’un calcul du produit. Pour (ii), chercher une propriété des deux préfixes de calcul qui soit vraie à tout rang.

> [!INDICATION]
> Pour (iv), exploiter l’hypothèse de non-vacuité du langage et se demander si les deux projections doivent être différentes dans un calcul quelconque du produit.

#### Solution

**(i) Projection.** Par définition de $\widehat I$, les états $q_0$ et $q'_0$ sont tous deux initiaux dans l’automate de départ. Un arc de $T_1$ utilise deux fois la même transition de $A$. Un arc de $T_2$ utilise deux transitions de même source et de même lettre. Un arc de $T_3$ impose encore la même lettre aux deux transitions, cette fois sans condition sur les sources. Donc **les deux projections sont des calculs de $A$ sur le même mot $w$**.

**(ii) Sens du bit.** Montrons par récurrence que $b_i$ est nul exactement quand les suites $q_0\ldots q_i$ et $q'_0\ldots q'_i$ sont identiques.

- Au rang zéro, les deux parties de $\widehat I$ distinguent précisément les états initiaux égaux des états initiaux différents.
- Si le bit vaut zéro au rang $i$, les deux préfixes sont égaux par hypothèse de récurrence. Avec $T_1$ on leur ajoute le même état et le bit reste nul. Avec $T_2$ on leur ajoute deux états différents et le bit passe à un.
- Si le bit vaut un, les préfixes sont déjà différents. Une extension ne peut effacer une différence passée. Seul $T_3$ s’applique et laisse le bit à un.

En prenant le dernier rang, **$b_n=0$ si et seulement si $\mu=\mu'$**.

**(iii) Acceptation.** L’appartenance du dernier triplet à $\widehat F$ impose l’appartenance de chacune de ses deux premières composantes à $F$. Il en résulte que **les deux projections acceptent**.

**(iv) Exemple en sens inverse.** L’hypothèse sur $L(A)$ permet de choisir un mot accepté et un calcul acceptant $q_0\ldots q_n$ sur ce mot. Prenons pour triplets successifs les $(q_i,q_i,0)$. Le premier est autorisé et chaque pas relève de $T_1$. Les deux projections reproduisent le calcul choisi, mais le dernier triplet a son bit à zéro. **Le produit rejette ce calcul.** On peut faire ce choix pour chaque mot accepté par $A$. Sur un mot refusé, deux projections acceptantes seraient impossibles.

> [!METHODE]
> Renforcer l’énoncé « au dernier rang » en un invariant « à chaque rang » permet d’utiliser directement les règles de transition. L’invariant doit décrire les préfixes entiers, car l’égalité des seuls états courants ne suffit pas.

### Q2.3

> [!INDICATION]
> Procéder par double inclusion. Dans le sens qui manque après Q2.2, partir de deux témoins de l’ambiguïté et construire tous les triplets, y compris le premier.

#### Solution

**Du produit vers l’ambiguïté.** Soit $w$ accepté par $\widehat A$. Par Q2.2, un calcul acceptant sur ce mot se projette sur deux calculs acceptants de $A$. Son bit terminal est un, donc leurs suites d’états sont différentes. Le mot est ambigu.

**De l’ambiguïté vers le produit.** Soient deux calculs acceptants distincts de $A$ sur $w$. Au rang $i$, on associe aux deux états courants un bit valant un si les calculs ont déjà différé au moins une fois, rang $i$ inclus, et zéro sinon.

Le triplet initial est autorisé, même si les calculs partent de deux états différents. Si les préfixes sont identiques, le pas suivant se fait par $T_1$ quand les nouvelles destinations sont égales, par $T_2$ sinon. Dès qu’ils diffèrent, tous les pas suivants sont assurés par $T_3$. Le triplet terminal a deux composantes finales et un bit égal à un. Le produit accepte donc $w$.

$$
\boxed{L(\widehat A)=\operatorname{Amb}(A)}
$$

> [!PIEGE]
> Si deux états distincts appartiennent à la fois à $I$ et à $F$, le mot vide est déjà ambigu. Le produit doit alors pouvoir accepter sans emprunter d’arc. C’est le rôle des couples initiaux distincts.

### 2.2 — L’algorithme

**Rappel de cours.** Une liste d’adjacence contient, pour chaque état, les arcs qui en sortent. Un parcours qui marque chaque sommet dès sa découverte examine chaque liste accessible une seule fois. Pour un graphe à $v$ sommets et $e$ arcs, initialisation comprise, le temps est en $O(v+e)$.

### Q2.4

> [!INDICATION]
> Pour les états initiaux, déterminer combien de bits sont possibles une fois les deux coordonnées fixées. Pour les arcs, chercher quelles données permettent de les reconstruire.

> [!INDICATION]
> Classer les couples ordonnés de transitions en fonction de leur étiquette, de leur source et de leur destination. Un couple peut servir avec plusieurs valeurs du bit de départ.

#### Solution

Posons $m=|Q|$ et $t=|T|$. Tous les triplets font partie de l’ensemble des états, même ceux qui ne sont jamais atteints. Pour un couple initial ordonné, le bit est imposé par l’égalité ou la différence des deux états. Pour un couple final, le bit est imposé à un. On a donc les trois cardinalités exactes

$$
\begin{aligned}
|\widehat Q|&=2m^2\\
|\widehat I|&=|I|^2\\
|\widehat F|&=|F|^2
\end{aligned}
$$

Pour les arcs, il existe $t^2$ couples ordonnés de transitions, dont les couples formés deux fois du même arc. Deux lettres différentes ne produisent aucun arc. Pour deux lettres identiques, on distingue les cas suivants.

| Situation | Bit de départ nul | Bit de départ égal à un |
|---|---|---|
| Sources distinctes | Aucun arc | Un arc de $T_3$ |
| Même source, destinations distinctes | Un arc de $T_2$ | Un arc de $T_3$ |
| Même source, même destination | Un arc de $T_1$ | Un arc de $T_3$ |

Chaque couple fournit au plus deux arcs, et on couvre ainsi tous les arcs du produit.

$$
\boxed{|\widehat T|\le 2t^2}
$$

> [!METHODE]
> Pour borner la taille d’un objet construit, compter les choix que fait l’algorithme pour produire un de ses éléments. Ici, les deux transitions d’origine donnent une borne directement en fonction de $t$, sans facteur supplémentaire lié à l’alphabet.

### Q2.5

> [!INDICATION]
> Chercher une représentation qui permette de ranger un arc dès qu’il est produit et sans parcourir les arcs déjà rangés.

> [!INDICATION]
> Transformer le tableau de Q2.4 en une double boucle. Ne pas oublier les couples où l’on sélectionne deux fois le même arc.

#### Solution

**(i) Représentation et construction.** On choisit des **listes d’adjacence étiquetées** pour $A$ et $\widehat A$. À l’indice d’un sommet, la liste contient un couple (lettre, destination) par arc sortant. Les états de $A$ sont numérotés à partir de zéro. On peut ranger les listes du produit dans un tableau en attribuant au triplet $(p,q,b)$ l’indice

$$
\operatorname{indice}(p,q,b)=2(mp+q)+b
$$

On réserve $2m^2$ listes vides. On construit $\widehat I$ en parcourant $I^2$ et en donnant au couple le bit zéro si ses composantes sont égales, un sinon. On parcourt $F^2$ en donnant systématiquement le bit un pour former $\widehat F$.

On aplatit ensuite les listes de $A$ dans un tableau $E$ de triplets (source, lettre, destination). L’opération `ajouter` insère en tête de la liste de la source.

```text
Pour chaque (p, x, r) de E
    Pour chaque (q, y, s) de E
        Si x = y
            ajouter((p, q, 1), x, (r, s, 1))
            Si p = q
                Si r = s
                    ajouter((p, p, 0), x, (r, r, 0))
                Sinon
                    ajouter((p, p, 0), x, (r, s, 1))
```

Le premier ajout produit exactement $T_3$. Les deux branches finales produisent respectivement $T_1$ et $T_2$. En projetant un arc construit, on retrouve ses deux transitions d’origine, dans l’ordre. Comme $T$ est un ensemble, chaque arc du produit est écrit une seule fois.

**(ii) Temps.** Notons $N=m+t+|I|+|F|$. La numérotation et les comparaisons de lettres sont supposées de coût constant par opération.

| Opération | Temps |
|---|---|
| Préparation du tableau des transitions | $O(m+t)$ |
| Initialisation des listes du produit | $O(m^2)$ |
| Construction des deux ensembles distingués | $O(\lvert I\rvert^2+\lvert F\rvert^2)$ |
| Examen des couples d’arcs | $O(t^2)$ |

Le dernier coût vaut pour tous les couples, même ceux qui ne produisent rien. La somme est majorée à une constante près par le carré de la taille d’entrée. **La construction s’effectue en $O(N^2)$.**

> [!PIEGE]
> Une matrice d’adjacence ordinaire du produit demanderait une case par couple de triplets, soit $4m^4$ cases à initialiser. Un grand nombre de cases peuvent rester vides lorsque l’automate de départ a peu d’arcs.

### Q2.6

> [!INDICATION]
> Traduire la non-vacuité du langage du produit en une propriété de son graphe. Penser aux chemins de longueur nulle.

#### Solution

D’après Q2.3, une réponse positive revient à trouver un mot accepté par $\widehat A$. Un tel mot étiquette un chemin d’un état initial à un état final. Réciproquement, les étiquettes de tout chemin de ce type forment un mot accepté. Il suffit donc de tester **l’accessibilité d’un état final du produit depuis un état initial**.

1. Construire $\widehat A$ et un tableau booléen indiquant ses états finaux.
2. Marquer puis enfiler tous ses états initiaux.
3. Tant que la file n’est pas vide, retirer son premier état. S’il est final, répondre oui. Sinon, marquer et enfiler chacun de ses successeurs encore non marqués.
4. Si la file se vide, répondre non.

Les états enfilés sont accessibles par construction. Si le parcours s’achève sans succès, tous les états accessibles ont été examinés, par récurrence sur la longueur d’un chemin qui y conduit. Le test est donc correct.

Chaque sommet est enfilé au plus une fois et chaque arc est examiné au plus une fois. Les bornes de Q2.4 donnent un temps de parcours en $O(N^2)$. La construction de Q2.5 a le même ordre de majoration. **Le test complet prend un temps en $O(N^2)$.**

> [!METHODE]
> Le parcours peut ignorer les étiquettes parce que le produit a déjà imposé la synchronisation. Supprimer les étiquettes avant de construire le produit ferait perdre la garantie que les deux calculs lisent le même mot.

### 2.3 — Généralisation

Le paramètre $k$ joue deux rôles successifs. Dans Q2.7 il fixe la longueur du mot. Dans Q2.8 et Q2.9 il fixe un nombre de calculs, et les mots ont des longueurs quelconques.

### Q2.7

> [!INDICATION]
> Compter les positions dans la suite d’états d’un calcul. Pour atteindre la borne, lever toutes les contraintes sur les états de départ, les transitions et les états d’arrivée.

#### Solution

**(i)** À chacune des $k$ lettres correspond un pas. En comptant aussi l’état initial, on doit choisir $k+1$ états. Un calcul est entièrement déterminé par cette suite puisque le mot est fixé. Le nombre de suites possibles donne

$$
\boxed{d_A(w)\le |Q|^{k+1}}
$$

**(ii)** Prenons un ensemble non vide $Q$, l’alphabet $\{a\}$ et le mot $a^k$. Tous les états sont initiaux et finaux. On met une transition sur $a$ de chaque état vers chaque état, y compris lui-même.

Chaque suite de $k+1$ états est alors un calcul valide et acceptant, sans contrainte d’une position à la suivante. **La borne est atteinte** pour chaque cardinal strictement positif de $Q$.

### Q2.8

> [!INDICATION]
> Imaginer $k$ lectures simultanées du même mot. Que faut-il conserver pour certifier à la fin que deux lectures données ont été différentes ?

> [!INDICATION]
> Considérer chaque paire d’indices séparément, en appliquant l’invariant de Q2.2. Préciser la mémoire dès l’initialisation.

#### Solution

Fixons $k\ge 1$. Soit $P$ l’ensemble des paires non ordonnées d’indices distincts parmi $1,\ldots,k$. Pour un $k$-uplet d’états $\mathbf q$, notons $\Delta(\mathbf q)$ l’ensemble des paires d’indices dont les composantes sont différentes.

L’état du nouvel automate est un couple $(\mathbf q,D)$. Le $k$-uplet décrit les états courants et $D$ est une partie de $P$. L’ensemble $Q_k$ de tous ces couples est fini. Comme chaque paire peut être présente ou absente de $D$, on a

$$
|Q_k|=|Q|^k\,2^{\binom{k}{2}}
$$

- **Départ.** Pour chaque $\mathbf i\in I^k$, on prend l’état initial $(\mathbf i,\Delta(\mathbf i))$.
- **Lecture.** Sur une lettre $x$, on choisit dans chaque composante une transition de $A$ étiquetée $x$. Si $\mathbf r$ est le nouveau $k$-uplet, la nouvelle mémoire est donnée par

$$
D'=D\cup\Delta(\mathbf r)
$$

- **Arrivée.** L’état est final lorsque toutes les composantes sont finales dans $A$ et que $D=P$.

Par récurrence sur la longueur lue, une paire appartient à $D$ si et seulement si les deux suites d’états correspondantes diffèrent à au moins un rang. C’est vrai initialement par définition de $\Delta$. L’union conserve les différences passées et enregistre celles du nouveau rang.

Un calcul acceptant se projette ainsi sur $k$ calculs acceptants deux à deux distincts. Réciproquement, si un mot possède au moins $k$ calculs acceptants, on en choisit $k$ distincts et on les lit de front. À la fin, toutes les paires sont enregistrées et les $k$ états sont finaux. L’automate reconnaît exactement le langage demandé. **$\operatorname{Amb}_{\ge k}(A)$ est régulier.**

> [!PIEGE]
> Exiger des états terminaux tous différents éliminerait des calculs distincts qui se rejoignent. Sur $bb$ dans $\mathcal A_1$, les deux calculs acceptants finissent tous deux en $2$. Pour $k=1$, aucune paire n’est à surveiller et la construction redonne la reconnaissance de $L(A)$.

### Q2.9

> [!INDICATION]
> Exprimer la condition « exactement » à l’aide de deux seuils consécutifs. Quelle opération ensembliste permet de retirer les mots qui dépassent le seuil voulu ?

#### Solution

Un entier vaut $k$ lorsqu’il est au moins égal à $k$ et strictement inférieur à $k+1$. Par conséquent,

$$
\boxed{\operatorname{Amb}_k(A)=\operatorname{Amb}_{\ge k}(A)\setminus\operatorname{Amb}_{\ge k+1}(A)}
$$

Les deux langages de droite sont réguliers par Q2.8. La différence est l’intersection du premier avec le complémentaire du second dans $\Sigma^*$. **Le langage $\operatorname{Amb}_k(A)$ est donc régulier.**

> [!METHODE]
> Pour justifier la stabilité par complémentaire, on peut d’abord déterminiser et compléter l’automate. Chaque mot possède alors un unique calcul et l’échange des états finaux et non finaux inverse la décision. Pour l’intersection, on utilise un produit qui exige l’acceptation des deux composantes.

## Partie 3 — Concision des automates non ambigus

On fixe $\Sigma=\{a,b\}$ et $n\ge 1$. Le langage $L_n$ est formé des mots dont la $n$-ième lettre en partant de la fin est $b$. Les mots strictement plus courts que $n$ sont donc refusés.

**Rappel de cours.** Un automate déterministe complet conserve dans son état toute l’information nécessaire pour décider de la suite. Si deux préfixes le conduisent au même état, une même continuation donnera la même réponse dans les deux cas. On pourra utiliser cette propriété en sens inverse pour compter les états nécessaires.

### Q3.1

> [!INDICATION]
> Pour le premier automate, se demander combien de lettres doivent rester après le $b$ choisi. Pour le second, chercher quelles lettres du passé seront encore utiles si le mot s’arrête au prochain pas.

> [!INDICATION]
> Penser à l’état initial du second automate comme à une mémoire déjà remplie d’une lettre qui ne déclenche jamais l’acceptation.

#### Solution

**Automate non ambigu.** On part de $0$. L’état $3$ est seul final. Voici la table complète des successeurs.

| État | Sur $a$ | Sur $b$ |
|---|---|---|
| $0$ | $\{0\}$ | $\{0,1\}$ |
| $1$ | $\{2\}$ | $\{2\}$ |
| $2$ | $\{3\}$ | $\{3\}$ |
| $3$ | $\varnothing$ | $\varnothing$ |

Le passage de $0$ à $1$ choisit un $b$. Après ce passage, il faut lire deux lettres pour atteindre $3$. Comme $3$ n’a aucune sortie, la lecture doit s’achever dès qu’on l’atteint. Il existe donc un calcul acceptant si et seulement si le troisième symbole en partant de la fin est $b$. Dans ce cas, sa position impose l’unique moment de quitter la boucle.

**Automate déterministe complet.** On prend les huit triplets de lettres comme états. L’état initial est $aaa$. L’ensemble des états finaux est $\{baa,bab,bba,bbb\}$. Pour chaque triplet et chaque lettre $t$, on décale la mémoire d’une case selon la règle

$$
\boxed{\delta(xyz,t)=yzt}
$$

Chaque lettre possède un unique effet. Après le mot $w$, le triplet contient les trois dernières lettres de $aaa\,w$. Lorsque $w$ est trop court, la première case contient encore un $a$ de remplissage. Dès que trois lettres ont été lues, cette case donne la lettre recherchée. **Les deux automates reconnaissent $L_3$.**

> [!METHODE]
> Sur $bbab$, seul le passage au deuxième $b$ permet de finir en $3$. Dans le second automate, la suite d’états est $(aaa,aab,abb,bba,bab)$. Les deux descriptions repèrent bien la même lettre.

### Q3.2

> [!INDICATION]
> Généraliser la chaîne de Q3.1. Donner à chaque état atteint après le choix du $b$ une signification en nombre de lettres restant à lire.

#### Solution

Prenons les états $0,1,\ldots,n$, avec $0$ seul initial et $n$ seul final. Les transitions sont les suivantes.

- En $0$, les deux lettres permettent de rester en $0$. La lettre $b$ permet aussi d’aller en $1$.
- De chaque état $i$ strictement compris entre $0$ et $n$, les deux lettres mènent à l’état suivant.
- Aucune transition ne quitte $n$.

Après le choix du $b$, l’automate est en $1$. Lorsqu’il atteint $i$ sur cette chaîne, il lui faut encore exactement $n-i$ lettres pour terminer en $n$. Une sortie de $0$ trop précoce bloque la lecture avant la fin du mot. Une sortie trop tardive ne permet pas d’atteindre l’état final.

Si le mot appartient à $L_n$, on boucle jusqu’au $b$ visé, on le lit en allant en $1$, puis on suit la chaîne. Si un calcul accepte, il a nécessairement procédé ainsi puisque la longueur du suffixe après le choix est imposée. **L’automate possède $n+1$ états et reconnaît $L_n$ sans ambiguïté.**

> [!PIEGE]
> Pour $n=1$, la chaîne après le choix ne comporte aucun arc. Le calcul n’accepte donc que si le $b$ choisi était la dernière lettre. Cela vérifie le décompte des états au plus petit rang.

### Q3.3

> [!INDICATION]
> Généraliser l’automate à triplets. Après la lecture d’un préfixe $w$, exprimer l’état en fonction d’un suffixe d’un mot qui a toujours au moins $n$ lettres.

#### Solution

Les états sont les mots de $\Sigma^n$. On choisit $a^n$ comme état initial et $b\Sigma^{n-1}$ comme ensemble final. Pour un état écrit $xu$, où $x$ est sa première lettre, et pour une lettre lue $t$, on pose

$$
\boxed{\delta(xu,t)=ut}
$$

La décomposition de l’état en sa première lettre et son suffixe est unique. La règle est définie pour toute lettre. On obtient donc un automate déterministe et complet.

Montrons par récurrence que l’état après $w$ est le suffixe de longueur $n$ de $a^nw$. C’est vrai pour le mot vide. Quand on ajoute une lettre, la fenêtre des $n$ dernières lettres perd sa première lettre et gagne la nouvelle à droite. C’est exactement la transition définie ci-dessus.

Si la longueur de $w$ est strictement inférieure à $n$, la fenêtre commence encore par un $a$ de remplissage. Dans le cas contraire, elle commence par la $n$-ième lettre de $w$ à partir de la fin. L’automate accepte exactement $L_n$. Il comporte **$2^n$ états**, car chacune des $n$ cases a deux valeurs possibles.

### Q3.4

> [!INDICATION]
> Distinguer ce qui garantit l’existence et ce qui garantit l’unicité, d’abord pour le mot vide puis pour l’ajout d’une lettre.

#### Solution

Un automate complet a au moins un état initial et un automate déterministe en a au plus un. Le calcul sur $\varepsilon$ existe donc et il est unique.

Supposons l’existence et l’unicité du calcul sur $u$. Depuis son dernier état, la complétude assure une transition sur la lettre suivante $t$, et le déterminisme en assure l’unicité. Tout calcul sur $ut$ commence par le calcul sur $u$, puis suit cette transition. L’induction établit **l’existence d’un unique calcul sur tout mot**.

Le dernier état de ce calcul est bien défini, ce qui autorise la notation $q_w$. Sa qualité d’état final dépend du mot lu.

### Q3.5

> [!INDICATION]
> Si deux préfixes atteignent le même état, comparer les effets de la lecture d’un même suffixe. Chercher un suffixe qui rende décisive une position où les deux préfixes diffèrent.

> [!INDICATION]
> Numéroter les lettres depuis la gauche à partir de $1$. Compter les lettres déjà présentes à droite de la position choisie et compléter jusqu’à la longueur voulue.

#### Solution

L’égalité des mots implique celle des états par Q3.4. Pour l’autre sens, prenons deux mots différents de longueur $n$. Soit $i$ une position où ils diffèrent, comptée depuis la gauche à partir de $1$. À cet endroit, l’un porte $a$ et l’autre $b$.

Il y a déjà $n-i$ lettres après la position choisie. Pour qu’elle devienne la $n$-ième depuis la fin, il faut qu’il y en ait $n-1$. Le nombre de lettres à ajouter est donc

$$
(n-1)-(n-i)=i-1
$$

Choisissons $z=a^{i-1}$. Un seul des mots $wz$ et $w'z$ est dans $L_n$. Si $q_w$ et $q_{w'}$ étaient égaux, la lecture de $z$ depuis cet état unique donnerait la même décision. Cela contredirait la reconnaissance de $L_n$.

**Deux mots de longueur $n$ atteignent donc le même état si et seulement s’ils sont égaux.**

> [!METHODE]
> Pour $n=3$, les mots $aba$ et $aaa$ sont tous deux refusés. Leur deuxième lettre diffère. En ajoutant $a$, on obtient $abaa$, accepté, et $aaaa$, refusé. Deux refus immédiats peuvent donc cacher deux états nécessairement distincts.

### Q3.6

> [!INDICATION]
> Restreindre l’application qui associe à un mot son état d’arrivée à un ensemble fini de mots de même longueur, puis utiliser Q3.5.

#### Solution

La Q3.4 permet d’associer à chaque mot $w$ de $\Sigma^n$ l’état $q_w$ de l’automate déterministe complet. La Q3.5 prouve que cette application est injective. Son ensemble de départ contient $2^n$ mots. Il faut donc au moins autant d’états.

La construction de Q3.3 atteint cette borne. **Le nombre minimal d’états d’un automate déterministe complet reconnaissant $L_n$ vaut exactement $2^n$.** La Q3.2 fournit déjà un automate non ambigu avec seulement $n+1$ états.

## Partie 4 — Concision des automates ambigus

Sur un alphabet $\Sigma_n$ à $n$ lettres, $K_n$ est le langage des mots qui contiennent une répétition. Un mot peut en contenir plusieurs. La question est de savoir si l’automate peut profiter de cette multiplicité pour économiser des états.

**Rappel de cours.** Un automate non déterministe accepte dès qu’un calcul réussit. Pour prouver qu’il reconnaît un langage, on doit donc vérifier deux implications. Toute réussite doit établir la propriété voulue et tout mot qui possède la propriété doit permettre au moins une réussite. Si l’automate doit aussi être non ambigu, il faut encore prouver l’unicité de cette réussite.

### Q4.1

> [!INDICATION]
> Pour (i), imaginer que l’automate choisit une position du mot. Quelle information sur cette position doit-il retenir pour constater une répétition plus loin ?

> [!INDICATION]
> Pour (ii), avant qu’une répétition ne se produise, se demander si l’ordre des lettres déjà vues modifie les possibilités d’acceptation.

#### Solution

**(i) Cinq états.** Prenons un état initial $p$, trois états d’attente $r_a,r_b,r_c$ et un état final $f$. Les états $p$ et $f$ bouclent sur toutes les lettres. Sur la lettre $x$, on peut aussi quitter $p$ pour $r_x$. L’état $r_x$ boucle sur les deux autres lettres et mène à $f$ sur $x$.

Pour parvenir en $f$, un calcul a nécessairement lu la même lettre en quittant $p$ et en quittant $r_x$. Réciproquement, si une lettre apparaît au moins deux fois, on quitte $p$ à sa première occurrence. La suivante mène à $f$, où l’on lit le reste du mot.

**(ii) Neuf états.** Prenons les huit parties de $\{a,b,c\}$ et un état supplémentaire $f$. L’état initial est $\varnothing$, le seul final est $f$. Depuis une partie $S$, on examine la lettre $x$. Si elle appartient déjà à $S$, on va en $f$. Sinon, on passe à $S\cup\{x\}$. L’état $f$ boucle sur les trois lettres.

Un préfixe sans répétition conduit à l’ensemble de ses lettres. La première répétition conduit à $f$ et l’on y reste. L’automate est déterministe, donc **non ambigu** par Q1.6.

> [!METHODE]
> Essayer le mot $abacb$. Dans le premier automate on peut choisir le premier $a$ ou le premier $b$ et réussir. Dans le second, on passe successivement par $\varnothing$, $\{a\}$ et $\{a,b\}$. Le deuxième $a$ envoie ensuite en $f$ pour de bon.

### Q4.2

> [!INDICATION]
> Dans la première construction de Q4.1, distinguer les états attachés à une lettre des états communs à tout l’alphabet.

#### Solution

Prenons $p$ seul initial et $f$ seul final. Ajoutons un état $r_x$ pour chaque lettre $x$ de $\Sigma_n$. Pour une lettre lue $y$, toutes les transitions sont données par la table suivante.

| Source | Successeurs sur $y$ |
|---|---|
| $p$ | $p$ et $r_y$ |
| $r_x$ avec $x\ne y$ | $r_x$ |
| $r_y$ | $f$ |
| $f$ | $f$ |

Un calcul acceptant doit avoir suivi un arc de $p$ vers un état $r_x$ puis un arc de cet état vers $f$. Tous deux portent $x$. Le mot contient donc une répétition.

Réciproquement, choisissons une lettre répétée du mot. On reste en $p$ avant sa première occurrence, on entre alors dans l’état qui lui correspond, on y attend l’occurrence suivante puis on termine dans $f$. **Les $n+2$ états suffisent à reconnaître $K_n$.**

### Q4.3

> [!INDICATION]
> Chercher un invariant pour chaque préfixe lu. Distinguer le cas où toutes ses lettres sont distinctes du cas où une répétition est déjà certaine.

#### Solution

Les états sont toutes les parties de $\Sigma_n$ et un état supplémentaire $f$. On part de $\varnothing$, et seul $f$ est final. Toutes les lettres ramènent de $f$ à $f$. Depuis une partie $S$, on ajoute la lettre lue à cet ensemble si elle est nouvelle. Si elle appartient déjà à $S$, on passe à $f$.

L’invariant est le suivant. Après un préfixe sans répétition, l’état est l’ensemble de ses lettres. Après un préfixe contenant une répétition, l’état est $f$.

L’invariant est vrai sur le mot vide. Une lettre nouvelle actualise l’ensemble, une lettre déjà lue provoque la première répétition et une répétition existante persiste quelle que soit la suite. L’invariant est donc conservé et établit la reconnaissance de $K_n$.

Il y a deux possibilités pour chaque lettre dans une partie, présente ou absente. On obtient **$2^n+1$ états et un automate non ambigu**, puisque chaque transition est imposée. Pour $n=0$, les constructions de Q4.2 et Q4.3 refusent le seul mot possible, $\varepsilon$, comme il convient.

> [!PIEGE]
> L’état $\Sigma_n$ doit encore refuser le mot lu. On a pu voir toutes les lettres une fois chacune. La lettre suivante, quelle qu’elle soit, provoquera une répétition.

### Q4.4

> [!INDICATION]
> Couper chacun des deux calculs acceptants au point indiqué. Examiner quels débuts et quelles fins peuvent être raccordés.

> [!INDICATION]
> Distinguer l’existence d’un calcul sur un mot croisé de l’identification de l’état traversé par son unique calcul acceptant.

#### Solution

Pour la suite, $n\ge 2$ et $A$ est un automate non ambigu reconnaissant $K_n$. La notation $q_{u,v}$ n’est définie que si $uv$ est accepté. Elle désigne l’état atteint juste après $u$ dans le calcul qui accepte **le mot entier**.

**(i)** Notons $q$ l’état de coupure commun. Dans le tableau, une double flèche représente un chemin dont l’étiquette est le mot lu, éventuellement vide.

| Mot accepté | Début du calcul | Fin du calcul |
|---|---|---|
| $uv$ | $i\overset{u}{\Longrightarrow}q$ | $q\overset{v}{\Longrightarrow}f$ |
| $u'v'$ | $i'\overset{u'}{\Longrightarrow}q$ | $q\overset{v'}{\Longrightarrow}f'$ |

Les états de départ sont initiaux et ceux d’arrivée sont finaux. On peut suivre le premier début jusqu’à $q$, puis la seconde fin jusqu’à $f'$. On lit ainsi $uv'$. Le second début suivi de la première fin donne un calcul acceptant sur $u'v$. **Les deux mots croisés sont dans $K_n$.**

**(ii)** Chacun des calculs construits passe par $q$ à la coupure prescrite. La non-ambiguïté impose que ce soit l’unique calcul acceptant du mot correspondant. Ainsi $q_{u,v'}$ et $q_{u',v}$ valent aussi $q$. **Les quatre états de coupure coïncident.**

> [!PIEGE]
> Il serait injustifié d’écrire que le seul préfixe $u$ détermine l’état atteint. Plusieurs lectures de ce préfixe peuvent exister, et le suffixe peut décider laquelle réussit.

### Q4.5

> [!INDICATION]
> Distinguer deux moitiés parmi les indices de ligne et faire de même pour les colonnes. Dans quelles cases la nouvelle lettre peut-elle à elle seule créer une intersection ?

#### Solution

La suite de départ représente la seule partie de l’alphabet vide. Chaque étape conserve la liste précédente et la duplique en ajoutant la nouvelle lettre à la fin de chaque mot de la copie. Par récurrence, la suite finale énumère chaque partie de $\Sigma_n$ une fois, sous forme d’un mot aux lettres strictement croissantes. En particulier, $s_0$ est le mot vide.

On sépare les indices en deux moitiés de $m=2^{n-1}$ éléments. Notons $t_0,\ldots,t_{m-1}$ les mots de l’étape précédente. Pour $0\le i<m$, on a $s_i=t_i$ et $s_{m+i}=t_i\alpha_n$.

Fixons $i,j$ entre $0$ et $m-1$.

- Les positions $(i,j)$, $(i,m+j)$ et $(m+i,j)$ se trouvent dans les trois premiers blocs. Dans ces trois cas, au moins un des mots est dans la première moitié. Les lettres communes sont exactement celles de $t_i$ et $t_j$. Le coefficient est donc $M_{n-1}[i,j]$.
- À la position $(m+i,m+j)$, les deux mots contiennent $\alpha_n$. Le coefficient vaut $1$.

Avec la notation $\mathbf 1_{n-1}$ pour la matrice dont tous les coefficients valent un, on obtient

$$
\boxed{M_n=\begin{pmatrix}
M_{n-1}&M_{n-1}\\
M_{n-1}&\mathbf 1_{n-1}
\end{pmatrix}}
$$

### Q4.6

> [!INDICATION]
> Si deux lettres identiques se trouvent dans la concaténation, examiner si elles peuvent appartenir au même facteur.

#### Solution

Chaque $s_i$ a ses lettres dans l’ordre strictement croissant. Il n’y a donc de répétition ni dans le premier facteur $s_i$ ni dans le second $s_j$. Une répétition dans le mot entier exige une occurrence dans chaque facteur, ce qui donne une lettre commune. Inversement, une lettre commune apparaît au moins deux fois dans la concaténation.

D’après la définition de la matrice, **$M_n[i,j]$ vaut un exactement lorsque $s_i s_j$ appartient à $K_n$**.

> [!METHODE]
> On peut désormais lire $M_n$ comme une table de décisions. Une ligne fixe le préfixe, une colonne fixe le suffixe et une case de valeur un permet d’écrire un état de coupure. Une case nulle ne possède aucun état de coupure au sens du sujet.

### Q4.7

> [!INDICATION]
> Dans chaque case de valeur un, inscrire l’état de coupure du calcul acceptant. Pour un état donné, repérer les lignes et les colonnes où son nom apparaît.

> [!INDICATION]
> Fixer une colonne et une ligne. Si le même état apparaît quelque part dans cette colonne et quelque part dans cette ligne, appliquer Q4.4. Vérifier aussi combien d’états peuvent contribuer à la case obtenue.

#### Solution

**Rappel de cours.** Pour exprimer une colonne comme somme de vecteurs sur $\mathbb R$, il faut retrouver chaque coordonnée avec sa valeur exacte. Deux contributions égales à un donneraient deux. C’est ici que l’unicité du calcul acceptant intervient.

Fixons $j$ et notons $u_j$ la colonne correspondante. Pour chaque ligne $h$ où $s_h s_j$ est accepté, relevons l’état $q_{s_h,s_j}$. Soit $C_j$ l’ensemble des états ainsi obtenus. Un état apparaissant sur plusieurs lignes de cette colonne n’est retenu qu’une fois.

Considérons la somme des $v_q$ pour $q\in C_j$ et examinons sa coordonnée $i$.

**Existence d’une contribution sur une case de valeur un.** Si $u_j[i]=1$, la Q4.6 assure que $s_i s_j$ est accepté. Son état de coupure est dans $C_j$. Le suffixe $s_j$ témoigne alors que le vecteur de cet état vaut un à la ligne $i$.

**Identification de toute contribution.** Supposons qu’un état $q$ de $C_j$ vérifie $v_q[i]=1$. On dispose de deux témoins.

- Par appartenance à $C_j$, une ligne $h$ donne $q_{s_h,s_j}=q$.
- Par définition de $v_q$, une colonne $\ell$ donne $q_{s_i,s_\ell}=q$.

La Q4.4 appliquée à ces deux calculs permet de croiser la ligne $i$ avec la colonne $j$. Le mot $s_i s_j$ est accepté et son état de coupure est précisément $q$. Toute contribution impose donc une case de valeur un et impose aussi l’identité de l’état qui contribue.

Il y a ainsi exactement une contribution sur les cases de valeur un, aucune ailleurs. On a prouvé

$$
\boxed{u_j=\sum_{q\in C_j}v_q}
$$

**Égalité des espaces.** Les colonnes appartiennent donc à l’espace engendré par les $v_q$. Pour l’autre inclusion, chaque $v_q$ a sa première coordonnée nulle, car $s_0$ est vide et aucun $s_j$ ne comporte de répétition. Les $v_q$ appartiennent ainsi à l’hyperplan $H$ des vecteurs de première coordonnée nulle. La Q4.8 démontre directement, sans utiliser les $v_q$, que les colonnes engendrent $H$. Cela donne bien **l’égalité des deux espaces engendrés**.

> [!METHODE]
> Les cases portant un même état forment un rectangle au sens suivant. Si l’état figure sur une ligne et dans une colonne, il figure à leur intersection. Les lignes ou les colonnes de ce rectangle n’ont aucune raison d’être consécutives. La non-ambiguïté interdit à deux rectangles distincts de se recouvrir.

### Q4.8

> [!INDICATION]
> Observer la ligne indexée par le mot vide pour obtenir une borne supérieure. Pour la borne inférieure, chercher une matrice voisine dont on pourrait établir l’inversibilité par récurrence.

> [!INDICATION]
> Soustraire la matrice de Q4.5 à la matrice de uns. Pour étudier le noyau du résultat, écrire un vecteur en deux blocs et commencer par les lignes du bas.

#### Solution

La ligne d’indice zéro est nulle, car $\varepsilon$ n’a de lettre commune avec aucun mot. Toutes les colonnes sont donc dans $H$, dont la dimension est $2^n-1$. Il reste à montrer que l’on atteint cette dimension.

**Une matrice inversible.** Posons $D_n=\mathbf 1_n-M_n$. Ses coefficients valent un lorsque les deux ensembles de lettres sont disjoints. En soustrayant bloc par bloc dans la formule de Q4.5, on trouve

$$
D_n=\begin{pmatrix}
D_{n-1}&D_{n-1}\\
D_{n-1}&0
\end{pmatrix}
$$

La même définition pour l’alphabet à une lettre, avec les mots $\varepsilon$ et $\alpha_1$, donne

$$
D_1=\begin{pmatrix}
1&1\\
1&0
\end{pmatrix}
$$

Son déterminant vaut $-1$. Supposons $D_{n-1}$ inversible. Prenons un vecteur du noyau de $D_n$, de blocs supérieur $X$ et inférieur $Y$. En lisant le système par le bas, on obtient

$$
\begin{aligned}
D_{n-1}X&=0\\
D_{n-1}(X+Y)&=0
\end{aligned}
$$

La première équation impose $X=0$, puis la seconde impose $Y=0$. Le noyau est réduit au vecteur nul. Comme $D_n$ est carrée, elle est inversible. La récurrence est établie.

**Retour à la matrice du sujet.** Notons $\mathbf e$ le vecteur dont toutes les coordonnées valent un. La colonne d’indice $j$ de $D_n$ est $\mathbf e-u_j$. Pour engendrer toutes les colonnes de $D_n$, il suffit donc d’ajouter $\mathbf e$ aux colonnes de $M_n$. Or l’ajout d’un seul vecteur augmente la dimension d’au plus un et les colonnes de $D_n$ engendrent l’espace entier. D’où

$$
2^n\le \operatorname{rg}(M_n)+1
$$

Compte tenu de la ligne nulle, on conclut

$$
\boxed{\operatorname{rg}(M_n)=2^n-1}
$$

L’espace des colonnes est inclus dans $H$ et de même dimension que $H$. Il lui est donc égal, ce qui complète Q4.7.

> [!PIEGE]
> La matrice $\mathbf 1_n$ du sujet est remplie de uns. Elle a rang un, car toutes ses colonnes sont égales et non nulles. La remplacer par la matrice identité changerait entièrement le calcul par blocs.

### Q4.9

> [!INDICATION]
> Enlever les vecteurs nuls de la famille de Q4.7. Comparer le nombre de vecteurs restants à la dimension calculée en Q4.8.

#### Solution

La suppression des vecteurs nuls ne change aucune combinaison linéaire possible. Les $v_q$ restants engendrent donc encore l’espace des colonnes de $M_n$. Une famille de $r$ vecteurs engendre un espace de dimension au plus $r$. La Q4.8 impose ainsi **au moins $2^n-1$ états $q$ tels que $v_q\ne 0$**.

Il n’est pas nécessaire de savoir si les vecteurs de deux états distincts sont différents. D’éventuelles redondances ne peuvent que réduire la dimension engendrée pour un nombre d’états donné.

### Q4.10

> [!INDICATION]
> Prendre un calcul qui témoigne d’une coordonnée non nulle. Si l’état de coupure était initial, quelle portion du calcul pourrait fonctionner seule ? Refaire le raisonnement pour un état final.

#### Solution

Comme $v_q$ est non nul, il a une coordonnée $i$ de valeur un. Par définition, il existe un suffixe $s_j$ pour lequel le calcul acceptant sur $s_i s_j$ passe par $q$ à la coupure.

- Si $q$ était initial, on pourrait commencer le calcul en $q$ et lire uniquement $s_j$ jusqu’à l’état final. L’automate accepterait donc $s_j$.
- Si $q$ était final, on pourrait arrêter le calcul dès l’arrivée en $q$. L’automate accepterait alors $s_i$.

Chacune de ces conclusions est impossible, puisque chaque mot de la suite a toutes ses lettres distinctes. Par conséquent,

$$
\boxed{q\notin I\cup F}
$$

### Q4.11

> [!INDICATION]
> Trouver un mot qui impose l’existence d’états initiaux et finaux. Se servir ensuite du mot vide pour vérifier que l’on peut compter séparément ces deux rôles.

#### Solution

Le mot $\alpha_1\alpha_1$ appartient à $K_n$. Un calcul acceptant sur ce mot fournit un état initial et un état final. Ils sont nécessairement distincts, car tout état à la fois initial et final accepterait $\varepsilon$, qui n’a aucune répétition.

D’après Q4.10, aucun de ces deux états ne fait partie des états comptés en Q4.9. On peut donc ajouter deux à la borne de cette question. On obtient

$$
\boxed{|Q|\ge 2^n+1}
$$

L’automate de Q4.3 donne l’égalité. Pour $n\ge 2$, **le minimum en nombre d’états pour reconnaître $K_n$ sans ambiguïté est $2^n+1$.**

## Bilan

| Langage | Construction la plus concise présentée | Minimum démontré dans la classe plus contrainte |
|---|---|---|
| $L_n$ pour $n\ge 1$ | $n+1$ états sans ambiguïté | $2^n$ états en déterministe complet |
| $K_n$ pour $n\ge 2$ | $n+2$ états avec ambiguïté permise | $2^n+1$ états sans ambiguïté |

Les deux lignes donnent chacune un écart exponentiel. Dans la première, une lecture réussie impose à elle seule la position du $b$. Dans la seconde, plusieurs lettres du même mot peuvent servir de témoins d’une répétition. Autoriser ces différents succès permet de ne retenir qu’une lettre à la fois.

**Trois raisonnements à savoir refaire.**

- **Comparer des calculs.** Construire un produit sur les mêmes lettres, définir un invariant de préfixe et le vérifier dès le mot vide. On obtient en Q2.6 un test quadratique par parcours de graphe.
- **Séparer des préfixes.** Pour deux mémoires candidates d’un automate déterministe, trouver une continuation dont l’acceptation dépend de leur différence. Le choix de la longueur du suffixe en Q3.5 suffit à distinguer toutes les positions.
- **Compter par le rang.** Quand un préfixe peut mener à plusieurs états, s’appuyer sur l’unique calcul qui accepte le mot entier. La Q4.7 décompose chaque colonne en une somme sans double comptage. La Q4.10 explique ensuite quels états échappent à cette première estimation.

Pour reprendre les points délicats, reconstruire la table de Q2.1 et y suivre les calculs sur $bb$, puis refaire Q4.5 à Q4.8 sur la suite $(\varepsilon,a,b,ab)$. En Q4.7, prendre l’automate de Q4.3 sur $\{a,b\}$ pour calculer les états de coupure et retrouver chaque colonne à partir de ces états.
