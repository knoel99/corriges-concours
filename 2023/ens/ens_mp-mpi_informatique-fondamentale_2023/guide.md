# ENS MP-MPI — Informatique fondamentale 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4354ec56856fec5af9343cd11f205aa6bc9e0bc1#diff-cada022b61926954b032b23fa207de0d0e28ea6f1b9713dbf0ba0d101f3e0705) |

## Présentation du sujet

L’épreuve « Concision et ambiguïté » porte sur les automates finis sans transition spontanée. Elle dure quatre heures et compte 34 questions, calculatrice interdite. L’ambiguïté concerne le nombre de calculs acceptants d’un **même** mot. La concision se mesure au nombre d’états nécessaires pour reconnaître un langage avec un type d’automate donné.

- **Parties 1 et 2.** La lecture des petits graphes, le renversement des calculs et la distinction entre deux chemins mènent à un test d’ambiguïté. La difficulté augmente avec l’invariant du produit et le passage de deux à $k$ calculs.
- **Partie 3.** Un automate devine une position dans le mot, puis un automate complet mémorise un suffixe. La borne inférieure s’obtient en trouvant un prolongement qui distingue deux préfixes.
- **Partie 4.** Le langage des mots qui répètent une lettre conduit à deux constructions élémentaires. La borne inférieure combine recollement de chemins, unicité d’un calcul acceptant et rang d’une matrice.

Les parties 1 et 2 peuvent être abordées indépendamment. En quatre heures, traiter d’abord leurs questions de construction et de preuve courte. Aborder ensuite les constructions de la partie 3 et le début de la partie 4 avant de consacrer une plage continue aux Q4.4 à Q4.11. Si le calcul de rang bloque, on peut l’admettre provisoirement pour rédiger les trois dernières questions.

## Partie 1 — Déterminisme et ambiguïté

**Rappel de cours.** Un calcul sur un mot de longueur $m$ est une suite de $m+1$ états qui part d’un état initial et suit les transitions étiquetées par les lettres du mot dans l’ordre. Un chemin bloqué avant la fin ne définit un calcul que sur le préfixe lu. Le calcul est acceptant exactement quand il se termine dans un état final. Le déterminisme impose au plus un état initial et au plus un successeur par couple état-lettre, tandis que la non-ambiguïté porte sur les calculs qui acceptent. Pour le mot vide, les calculs acceptants sont précisément les états à la fois initiaux et finaux.

### Q1.1

> [!INDICATION]
> Repérer l’arc qu’il faut emprunter pour aller de l’initial au final. Quelle propriété impose son étiquette au mot lu ?

#### Solution

**Le langage commun est celui des mots sur $\{a,b\}$ contenant au moins un $b$.**

> [!METHODE]
> Pour caractériser un langage sur un petit graphe, commencer par les passages obligés entre l’initial et le final. Examiner ensuite si les boucles laissent lire les lettres arbitraires autour de ces passages.

### Q1.2

> [!INDICATION]
> Vérifier le nombre d’états initiaux, puis compter les destinations possibles pour chaque couple formé d’un état et d’une lettre.

#### Solution

Dans les trois automates, $1$ est l’unique état initial, $2$ l’unique état final et l’arc $1\xrightarrow{b}2$ est présent. La figure 1 donne les boucles suivantes.

| Automate | Lettres des boucles en $1$ | Lettres des boucles en $2$ |
| --- | --- | --- |
| $A_1$ | $a,b$ | $a,b$ |
| $A_2$ | $a,b$ | $a$ |
| $A_3$ | $a$ | $a,b$ |

**$A_1$ et $A_2$ sont non déterministes.** La lettre $b$ offre deux successeurs depuis l’état initial. **$A_3$ est déterministe et complet** puisque chaque lettre possède exactement un successeur depuis chacun des états.

### Q1.3

> [!INDICATION]
> Repérer la seule transition qui change d’état sur un calcul acceptant. Un calcul de ce type se décrit en choisissant une position dans le mot.

> [!INDICATION]
> Pour chacun des trois automates, examiner les lettres que les boucles autorisent avant et après cette position.

#### Solution

Tout calcul acceptant franchit une fois l’arc $1\xrightarrow{b}2$. Dans $A_1$, chaque occurrence de $b$ fournit exactement un choix de franchissement, car tous les autres pas sont des boucles imposées. Ainsi $d_{A_1}(w)=|w|_b$, où $|w|_b$ compte les occurrences de $b$.

$$
\boxed{\operatorname{Amb}(A_1)=\{w\in\{a,b\}^*:|w|_b\ge 2\}}
$$

Ce langage contient $bb$, donc **$A_1$ est ambigu**. Dans $A_2$, le franchissement est forcé au dernier $b$, puisque cette lettre ne peut plus être lue après l’arrivée en $2$. Dans $A_3$, il est forcé au premier $b$, puisque cette lettre ne peut être lue en boucle en $1$. On a donc $\operatorname{Amb}(A_2)=\varnothing$ et $\operatorname{Amb}(A_3)=\varnothing$. **Les deux automates sont non ambigus.**

> [!PIEGE]
> L’existence de deux successeurs immédiats sur une lettre ne prouve pas l’ambiguïté. Dans $A_2$, l’une des branches peut devenir bloquée en rencontrant un autre $b$. On compte les chemins complets qui aboutissent à un état final.

### Q1.4

> [!INDICATION]
> La première transition du calcul renversé est la dernière du calcul initial. Relever son étiquette, puis poursuivre dans l’ordre du nouveau calcul.

#### Solution

Pour $w=a_0\cdots a_{n-1}$, on prend $\widetilde w=a_{n-1}\cdots a_0$, avec $\widetilde\varepsilon=\varepsilon$. Par définition du miroir, chaque transition $q_i\xrightarrow{a_i}q_{i+1}$ donne $q_{i+1}\xrightarrow{a_i}q_i$. Comme $q_n\in F$ et $q_0\in I$, le calcul renversé part d’un état initial de $\widetilde A$ et termine dans un état final. **$q_n\cdots q_0$ est acceptant sur $\widetilde w$.**

### Q1.5

> [!INDICATION]
> Appliquer le même renversement deux fois. Vérifier que deux suites d’états distinctes restent distinctes après un seul renversement.

#### Solution

Le renversement est involutif sur les mots et sur les suites d’états, et le miroir du miroir redonne $A$. Par Q1.4, il transforme chaque calcul acceptant de $A$ sur $w$ en un calcul acceptant du miroir sur $\widetilde w$. Son caractère involutif fait de cette correspondance une bijection.

$$
d_{\widetilde A}(\widetilde w)=d_A(w)
$$

**Il existe donc un mot ambigu dans $A$ si et seulement s’il en existe un dans $\widetilde A$.**

> [!METHODE]
> Une bijection justifie l’égalité des nombres de calculs. Ici l’inverse est donné par le même renversement appliqué dans l’autre automate, ce qui traite en particulier le mot vide.

### Q1.6

> [!INDICATION]
> Comparer deux calculs sur le même mot au premier rang où ils pourraient diverger, en incluant le choix de l’état initial.

#### Solution

Sans état initial, aucun calcul ne démarre. Sinon, deux calculs sur un même mot partent de l’unique état initial. S’ils coïncident au rang $i$, ils empruntent le même successeur au rang $i+1$, car l’état courant et la lettre lue imposent au plus un successeur. Par récurrence, il existe au plus un calcul par mot. **Tout automate déterministe est non ambigu.**

> [!PIEGE]
> Le déterminisme au sens de l’énoncé autorise un ensemble initial vide ou l’absence de transition sur une lettre. Le raisonnement donne une borne d’un calcul par mot. L’existence pour tout mot sera ajoutée avec la complétude en Q3.4.

### Q1.7

> [!INDICATION]
> Traduire le co-déterminisme en une propriété du miroir, puis revenir à l’automate d’origine à l’aide d’une question précédente.

#### Solution

Si $A$ est co-déterministe, $\widetilde A$ est déterministe, donc non ambigu par Q1.6. Q1.5 entraîne que **$A$ est non ambigu**.

### Q1.8

> [!INDICATION]
> Construire de petits automates en juxtaposant des composantes disjointes. Le nombre de calculs d’un mot est alors la somme des contributions des composantes.

> [!INDICATION]
> Pour (i), choisir des langages disjoints. Pour (ii) et (iii), régler la taille de l’intersection des langages et vérifier si l’union contient d’autres mots.

#### Solution

On prend l’alphabet $\{a,b\}$.

**(i)** Quatre états $p,q,r,s$, avec $I=\{p,r\}$ et $F=\{q,s\}$. Les seuls arcs sont $p\xrightarrow{a}q$ et $r\xrightarrow{b}s$. Le langage est $\{a,b\}$ et chaque mot accepté a un seul calcul. Les deux états initiaux excluent le déterminisme et les deux états finaux excluent le co-déterminisme.

**(ii)** Deux états $p,q$, tous deux initiaux et finaux, chacun muni d’une boucle sur $a$. Chaque mot de $a^*$ possède exactement deux calculs acceptants et aucun autre mot n’est accepté. **$\operatorname{Amb}(A)=L(A)=a^*$**, un langage infini.

**(iii)** On ajoute à l’automate de (ii) une boucle sur $b$ en $p$. Tout mot est accepté depuis $p$ et seuls les mots de $a^*$ sont aussi acceptés depuis $q$. **$\operatorname{Amb}(A)=a^*$ et $L(A)=\{a,b\}^*$**, donc l’inclusion est stricte.

> [!METHODE]
> Pour des composantes disjointes dont chacune a au plus un calcul acceptant par mot, l’ambiguïté vient exactement d’un mot accepté dans plusieurs composantes. Les trois exemples se contrôlent avec cette observation, y compris sur $\varepsilon$.

## Partie 2 — Test d’ambiguïté

**Rappel de cours.** Dans un produit synchronisé, deux transitions sont appariées uniquement lorsqu’elles portent la même lettre. L’état du produit peut aussi mémoriser une propriété du préfixe déjà parcouru. Pour décider si un automate reconnaît un langage non vide, on cherche un état final accessible depuis un état initial dans le graphe orienté des transitions. En listes d’adjacence, un parcours avec marquage examine chaque sommet atteint et chaque arc sortant de celui-ci au plus une fois.

Les Q2.1 à Q2.3 étudient la construction, les Q2.4 à Q2.6 l’algorithme, et les Q2.7 à Q2.9 les degrés d’ambiguïté.

### Q2.1

> [!INDICATION]
> Partir de l’état initial du produit et construire les lignes de la table au fur et à mesure que de nouveaux états apparaissent.

> [!INDICATION]
> Traiter séparément les sources de bit nul et de bit un. Depuis l’état initial, considérer tous les choix ordonnés sur la lettre qui permet de quitter l’état $1$ dans $A_1$.

#### Solution

La table donne les états accessibles de $\widehat A_1$ et leurs transitions. L’état initial est $P$ et le seul état final est $V$.

| État | Triplet | Successeurs sur $a$ | Successeurs sur $b$ |
| --- | --- | --- | --- |
| $P$ | $(1,1,0)$ | $P$ | $P,U,R,S$ |
| $U$ | $(2,2,0)$ | $U$ | $U$ |
| $R$ | $(1,2,1)$ | $R$ | $R,V$ |
| $S$ | $(2,1,1)$ | $S$ | $S,V$ |
| $V$ | $(2,2,1)$ | $V$ | $V$ |

**$L(\widehat A_1)$ est le langage des mots contenant au moins deux $b$.**

> [!METHODE]
> Pour vérifier la table, considérer le mot $bb$. Un calcul atteint $R$ sur le premier $b$ puis $V$ sur le second. Les deux projections ont franchi l’arc $1\xrightarrow{b}2$ à des positions différentes. Les couples de coordonnées sont ordonnés, ce qui explique la présence des deux états $R$ et $S$.

### Q2.2

> [!INDICATION]
> Projeter chaque transition du produit sur son premier et son second état. Pour le bit, formuler une propriété portant sur les deux préfixes entiers de calcul.

> [!INDICATION]
> Pour (iv), utiliser l’hypothèse que $A$ accepte au moins un mot. Les deux projections de $\rho$ doivent-elles être distinctes pour être toutes deux acceptantes ?

#### Solution

**(i)** Les deux premières coordonnées d’un état initial de $\widehat A$ appartiennent à $I$. Dans chacun des trois types de transitions, l’arc du produit se projette sur une transition de $A$ de même lettre dans chacune de ces coordonnées. Les deux projections sont donc des calculs de $A$ sur $w$.

**(ii)** Montrons par récurrence sur $j$ que $b_j$ vaut zéro exactement quand les deux préfixes de calcul lus jusqu’à ce rang coïncident. Au rang $0$, c’est la définition de $\widehat I$. Depuis un bit $0$, $T_1$ conserve l’égalité et $T_2$ crée une première différence. Depuis un bit $1$, une différence existe déjà et $T_3$ conserve le bit $1$. Au dernier rang, **le bit $b_n$ vaut zéro exactement quand $\mu=\mu'$.**

**(iii)** Si $\rho$ est acceptant, ses deux coordonnées d’état finales sont dans $F$, donc les deux projections sont acceptantes.

**(iv)** Pour un mot $w$ fixé, l’existence d’une projection acceptante impose $w\in L(A)$. Réciproquement, prenons $w\in L(A)$, ce qui est possible puisque $L(A)\ne\varnothing$, et choisissons un calcul acceptant $q_0\cdots q_n$ sur $w$.

Dans $\widehat A$, la suite $\rho=(q_0,q_0,0)\cdots(q_n,q_n,0)$ part d’un état initial et n’emploie que des arcs de $T_1$. Ses projections sont toutes deux acceptantes, mais son bit final vaut $0$, donc $\rho$ n’est pas acceptant.

> [!PIEGE]
> Deux calculs peuvent diverger puis revenir au même état. Par exemple, $V$ de Q2.1 a des coordonnées égales et garde le bit $1$. Le bon invariant compare les historiques, ce qui permet de détecter une divergence ancienne.

### Q2.3

> [!INDICATION]
> Pour l’inclusion réciproque, partir de deux calculs acceptants donnés et reconstruire leur trajectoire dans le produit. Le premier désaccord détermine quel type de transition employer.

#### Solution

Un calcul acceptant de $\widehat A$ se projette sur deux calculs acceptants de $A$ et son bit final $1$ garantit qu’ils sont distincts. Réciproquement, pour deux calculs acceptants distincts de $A$ sur le même mot, on les lit en parallèle. On place à chaque rang un bit égal à $1$ si leurs préfixes ont déjà différé. L’état de départ appartient à $\widehat I$. Une paire de pas est dans $T_1$ si les préfixes restent égaux, dans $T_2$ à la première divergence après le départ, et dans $T_3$ si la divergence a déjà eu lieu. Le bit final vaut $1$ et les deux coordonnées d’état sont finales. Ainsi

$$
\boxed{L(\widehat A)=\operatorname{Amb}(A)}
$$

### Q2.4

> [!INDICATION]
> Regrouper les transitions de $A$ par lettre, puis, selon le type d’arc de $\widehat A$, par état source. Compter des couples ordonnés à l’intérieur de chaque groupe.

#### Solution

On note $q=|Q|$ et $t=|T|$. Pour les ensembles initial et final, on note $i=|I|$ et $f=|F|$. Les cardinaux des ensembles d’états sont

$$
|\widehat Q|=2q^2
$$

$$
|\widehat I|=i^2
$$

$$
|\widehat F|=f^2
$$

Dans $\widehat I$, chaque couple ordonné d’initiaux porte un unique bit. Notons $m_a$ le nombre de transitions étiquetées par $a$. Parmi elles, $m_{s,a}$ partent de $s$. Dans $T_3$, on choisit un couple ordonné d’arcs de même lettre. Dans $T_1\cup T_2$, on choisit un couple ordonné d’arcs de même source et de même lettre. Le cas des deux arcs identiques correspond à $T_1$. Ces deux comptages donnent

$$
|T_3|=\sum_{a\in\Sigma}m_a^2
$$

$$
|T_1|+|T_2|=\sum_{s\in Q}\sum_{a\in\Sigma}m_{s,a}^2
$$

Chacune de ces sommes est majorée par $t^2$, d’où $|\widehat T|\le 2t^2$. **Le nombre d’arcs est $O(t^2)$ et le nombre total d’états est $O(q^2)$.** Les nombres d’initiaux et de finaux sont respectivement $O(i^2)$ et $O(f^2)$.

> [!METHODE]
> Les ensembles du produit s’obtiennent par couples, donc on compte les couples de données d’entrée avant de tenir compte des filtres. Pour $\widehat T$, le filtre sur les lettres se traduit dans le comptage exact par une somme de carrés, séparément pour chaque lettre.

### Q2.5

> [!INDICATION]
> Choisir une représentation qui permette d’allouer les listes de sortie puis d’y ajouter un arc au moment où il est trouvé.

> [!INDICATION]
> Parcourir les arcs seuls et les couples d’arcs. Identifier les tests locaux à faire pour que chaque type de transition du produit soit généré.

#### Solution

On utilise des **listes d’adjacence étiquetées** pour les deux automates. Les états de $A$ sont numérotés. Les listes de $\widehat A$ sont indexées par les triplets $(s,s',b)$, de sorte qu’on ajoute un arc en tête de sa liste en temps constant. Une lecture des listes de $A$ donne la liste de ses $t$ arcs.

~~~text
Allouer une liste vide pour chaque état (s, s', b).
Pour chaque couple ordonné (u, v) de I × I,
    ajouter (u, v, 0) aux initiaux si u = v, et (u, v, 1) sinon.
Pour chaque couple ordonné (u, v) de F × F,
    ajouter (u, v, 1) aux finaux.
Pour chaque arc s --a--> u de A,
    ajouter l'arc (s, s, 0) --a--> (u, u, 0).
Pour chaque couple ordonné d'arcs s --a--> u et s' --a'--> v de A,
    si a = a',
        ajouter l'arc (s, s', 1) --a--> (u, v, 1).
        si s = s' et u ≠ v,
            ajouter l'arc (s, s, 0) --a--> (u, v, 1).
~~~

Le parcours des arcs produit $T_1$ et celui des couples produit $T_3$ et $T_2$. L’allocation prend $O(q^2)$, les couples d’états $O(i^2+f^2)$ et le parcours des arcs puis des couples d’arcs $O(q+t+t^2)$. Pour $N=q+t+i+f$, **le temps de construction est $O(N^2)$**.

> [!METHODE]
> Numéroter les états donne un accès direct à chaque liste de sortie. Le coût du double parcours dépend du nombre total d’arcs, et sa justification ne demande aucun tri préalable des lettres. Les comparaisons d’états et de lettres se font dans le modèle usuel à symboles codés.

### Q2.6

> [!INDICATION]
> Reformuler le problème en une question d’accessibilité. Prévoir le traitement des états de départ avant toute lecture d’une lettre.

#### Solution

On construit $\widehat A$ puis on lance un parcours en largeur depuis tous les états de $\widehat I$, avec un tableau de marquage des états visités et un tableau des états finaux. Les sources sont marquées et mises dans la file avant la première extraction. Si un état extrait est final, on répond **ambigu**. Si la file se vide sans rencontre d’un état final, on répond **non ambigu**.

Une suite d’arcs depuis un état initial jusqu’à un final fournit un mot accepté par concaténation de ses étiquettes. Une source finale fournit le mot vide. Réciproquement, chaque calcul acceptant donne un tel chemin. Le test est donc correct par Q2.3. Le parcours et ses initialisations prennent $O(|\widehat Q|+|\widehat T|+|\widehat I|+|\widehat F|)$. **Le temps total, construction comprise, est $O(N^2)$.**

> [!PIEGE]
> Pour le test de vacuité, un chemin quelconque suffit et ses étiquettes fournissent un mot témoin. Deux états initiaux de $A$ peuvent être aussi finaux. Le produit a alors un état à la fois initial et final, que le parcours doit détecter dès le départ.

### Q2.7

> [!INDICATION]
> Compter les suites d’états de la bonne longueur. Pour atteindre la borne, chercher des conditions sur les états initiaux, les états finaux et les arcs qui rendent chacune de ces suites valide.

#### Solution

**(i)** Sur un mot de longueur $k$, un calcul est déterminé par ses $k+1$ états successifs. En comptant toutes les suites possibles,

$$
\boxed{d_A(w)\le |Q|^{k+1}}
$$

**(ii)** Sur $\{a\}$, prenons un ensemble non vide $Q$ dont tous les états sont initiaux et finaux. On place un arc $q\xrightarrow{a}q'$ pour tout couple ordonné $(q,q')$. Chaque suite de $k+1$ états est un calcul acceptant sur $a^k$. **La borne est atteinte pour toute taille positive de $Q$.**

> [!METHODE]
> Ne pas fixer a priori la première ou la dernière coordonnée dans le dénombrement. L’énoncé autorise plusieurs états initiaux et finaux. L’exemple qui atteint la borne utilise cette liberté autant que les transitions.

### Q2.8

> [!INDICATION]
> Suivre en parallèle autant de calculs que le seuil l’exige. Décider quelle information issue du produit de la Q2.2 doit être conservée pour chaque paire.

> [!INDICATION]
> Définir la mise à jour à partir des états d’arrivée et d’une information déjà mémorisée. Décrire ensuite comment relever une famille de calculs donnés.

#### Solution

On construit un automate fini dont les états mémorisent $k$ états de $A$. On stocke également un bit $b_{rs}$ par paire d’indices $1\le r<s\le k$. À l’initialisation, toutes les coordonnées sont dans $I$. Le bit $b_{rs}$ vaut un exactement si les états d’indices $r$ et $s$ diffèrent. Sur une lettre $a$, on choisit dans chaque coordonnée une transition de $A$ étiquetée par $a$. On note $\delta_{rs}$ l’indicatrice de l’événement « les deux états d’arrivée sont différents ». On met à jour

$$
b'_{rs}=b_{rs}\lor\delta_{rs}
$$

Les états finaux ont leurs $k$ coordonnées dans $F$ et tous les bits à $1$. À chaque rang, le bit d’une paire signale que ses deux préfixes de calcul ont différé à un rang déjà lu. Ainsi tout calcul acceptant se projette sur $k$ calculs acceptants deux à deux distincts. Réciproquement, tout choix ordonné de $k$ calculs acceptants distincts se relève avec les bits déterminés par ces préfixes. Pour $k=1$, il n’y a aucun bit à stocker. **L’automate reconnaît $\operatorname{Amb}_{\ge k}(A)$, qui est régulier.**

> [!METHODE]
> Les bits concernent toutes les paires, même les paires de coordonnées qui ont le même état à l’arrivée. Pour $k$ fixé, il y a au plus $|Q|^k2^{\binom{k}{2}}$ états. La taille peut croître vite avec $k$, ce qui reste compatible avec la régularité pour chaque seuil.

### Q2.9

> [!INDICATION]
> Exprimer l’égalité à un seuil en termes de deux seuils consécutifs. Utiliser ensuite les propriétés de fermeture des langages réguliers.

#### Solution

Un mot a exactement $k$ calculs acceptants si son degré atteint le seuil $k$ et reste en dessous du seuil $k+1$. On a donc

$$
\operatorname{Amb}_k(A)=\operatorname{Amb}_{\ge k}(A)\setminus\operatorname{Amb}_{\ge k+1}(A)
$$

Les deux langages du membre de droite sont réguliers par Q2.8. La différence s’obtient par complémentation d’un automate déterministe complet pour le second langage, puis intersection par produit avec le premier. **$\operatorname{Amb}_k(A)$ est régulier.**

> [!PIEGE]
> L’échange des états finaux et non finaux inverse le verdict de chaque calcul. Pour qu’il inverse le verdict de chaque mot, il suffit donc que tout mot admette un unique calcul. La déterminisation et la complétion assurent cette propriété avant l’échange.

## Partie 3 — Concision des automates non ambigus

**Rappel de cours.** Dans un automate déterministe complet, la lecture d’un suffixe à partir d’un état fixé a un résultat unique. Deux préfixes qui mènent au même état donnent donc le même verdict après tout prolongement commun. Pour obtenir une borne inférieure sur le nombre d’états, on cherche une famille de préfixes dont chaque paire peut être distinguée par un prolongement.

### Q3.1

> [!INDICATION]
> Dans le premier automate, réserver une chaîne à la fin du mot. Dans le second, choisir une mémoire de taille fixe qui se met à jour à chaque lettre.

> [!INDICATION]
> Pour l’automate déterministe, vérifier séparément le comportement sur les mots de longueur inférieure à trois.

#### Solution

**Automate non ambigu.** Il a quatre états $0,1,2,3$, avec $0$ initial et $3$ final. L’état $0$ boucle sur $a$ et $b$. Il possède aussi un arc sur $b$ vers $1$. Les seuls autres arcs vont de $1$ à $2$, puis de ce dernier état à $3$, dans chaque cas sur les deux lettres. Un calcul acceptant quitte $0$ sur un $b$ exactement deux lettres avant la fin. Ce choix est unique lorsqu’il existe.

**Automate déterministe complet.** Il a pour états les huit mots de trois lettres et pour initial $aaa$. Ses états finaux sont les mots de trois lettres qui commencent par $b$. Depuis $xyz$, la lecture de $c\in\{a,b\}$ mène à $yzc$. Après lecture de $w$, l’état est le suffixe de longueur trois de $aaa\cdot w$. Le premier caractère est un $b$ exactement lorsque $w\in L_3$.

> [!METHODE]
> Tester les deux constructions sur $abb$ et $baa$. Dans les deux cas il y a au moins un $b$, mais seul $baa$ a un $b$ à la position demandée. Tester aussi un mot court, par exemple $bb$.

### Q3.2

> [!INDICATION]
> Généraliser la chaîne du premier automate de Q3.1. Sur un mot fixé, compter à rebours le nombre de lettres que la chaîne peut encore lire.

#### Solution

On prend les états $0,1,\ldots,n$. L’état $0$ est initial et possède deux boucles, l’une sur $a$ et l’autre sur $b$. On place aussi l’arc $0\xrightarrow{b}1$. Pour $1\le j<n$, on ajoute les deux arcs de $j$ à $j+1$, l’un sur chaque lettre. L’état $n$ est le seul final et n’a aucun arc sortant.

Tout calcul acceptant quitte $0$ sur un $b$ puis lit exactement $n-1$ lettres. Le rang de ce départ est donc imposé par la longueur du mot et les transitions avant et après ce départ sont alors imposées. Réciproquement, si la $n$-ième lettre depuis la fin est $b$, ce départ fournit un calcul acceptant. **L’automate reconnaît $L_n$, est non ambigu et a $n+1$ états.**

> [!PIEGE]
> Le choix non déterministe n’importe que s’il peut être prolongé en un calcul acceptant. Un départ trop tardif s’arrête avant l’état final. Un départ trop précoce atteint l’état final avec des lettres encore à lire.

### Q3.3

> [!INDICATION]
> Généraliser la mise à jour de la mémoire de Q3.1. Pour écrire un invariant valable sur tout mot, représenter l’état initial comme un préfixe fictif.

#### Solution

On prend $\{a,b\}^n$ pour ensemble d’états, $a^n$ pour initial et tous les états commençant par $b$ pour finaux. La transition sur $x\in\{a,b\}$ supprime le premier caractère de l’état et ajoute $x$ à droite. Elle est définie et unique pour chaque couple état-lettre.

Par récurrence sur la longueur de $w$, l’état atteint est le suffixe de longueur $n$ de $a^n\cdot w$. Si $|w|<n$, ce suffixe commence par une lettre de remplissage $a$. Si $|w|\ge n$, sa première lettre est la $n$-ième depuis la fin de $w$. **Cet automate déterministe complet reconnaît $L_n$ et a $2^n$ états.**

> [!METHODE]
> L’invariant sur le suffixe inclut les mots courts grâce à l’initial $a^n$. Choisir $b^n$ comme remplissage ferait accepter certains mots trop courts, notamment le mot vide.

### Q3.4

> [!INDICATION]
> Faire une récurrence sur la longueur du mot en distinguant ce qui assure l’existence du calcul et ce qui assure son unicité.

#### Solution

Le déterminisme et la complétude garantissent exactement un état initial et exactement un successeur pour chaque couple état-lettre. Le mot vide a donc pour unique calcul l’état initial. En prolongeant le calcul d’un préfixe par le seul successeur sur la lettre suivante, on obtient **un unique calcul sur tout mot**.

### Q3.5

> [!INDICATION]
> Choisir un rang où $w$ et $w'$ diffèrent. Chercher un même prolongement qui place ce rang à la position testée par $L_n$.

> [!INDICATION]
> Écrire d’abord la position de la $n$-ième lettre depuis la fin dans un mot de longueur $n+r$. Déduire le nombre de lettres à ajouter.

#### Solution

On prend $n\ge 1$, dans le domaine de définition de $L_n$. Si $w=w'$, l’unicité du calcul donne $q_w=q_{w'}$. Supposons $w\ne w'$ et choisissons un indice $p\in\{1,\ldots,n\}$ où les lettres diffèrent, en comptant depuis la gauche. On prolonge les deux mots par $a^{p-1}$. Dans chacun des mots prolongés, la $n$-ième lettre depuis la fin est la lettre de rang $p$ du mot de départ. L’un des deux prolongements est donc dans $L_n$ et l’autre hors de $L_n$.

Or si les deux états atteints étaient égaux, la lecture du même prolongement donnerait le même état à l’issue du calcul et donc le même verdict. Cette contradiction établit que **les états $q_w$ et $q_{w'}$ coïncident exactement quand les deux mots sont égaux.**

> [!METHODE]
> Par exemple, pour $n=3$, les préfixes $aab$ et $abb$ diffèrent au deuxième rang. En ajoutant $a$, on obtient $aaba$ et $abba$. Leur troisième lettre depuis la fin est respectivement $a$ et $b$. Une même continuation fait apparaître la différence à la position pertinente.

### Q3.6

> [!INDICATION]
> Compter les mots auxquels Q3.5 associe des états distincts. Comparer avec l’automate de Q3.3.

#### Solution

Par Q3.5, l’application $w\mapsto q_w$ sur $\{a,b\}^n$ est injective. **Tout automate déterministe complet reconnaissant $L_n$ a au moins $2^n$ états**, et Q3.3 atteint cette borne.

## Partie 4 — Concision des automates ambigus

**Rappel de cours.** Le rang d’une matrice réelle est la dimension de l’espace engendré par ses colonnes. Il est conservé par les opérations élémentaires inversibles sur les lignes ou les colonnes, et le rang d’une matrice diagonale par blocs est la somme des rangs des blocs. Ici, le lien avec les automates vient du fait qu’un état de coupure permet de recoller un préfixe de calcul et un suffixe de calcul. Dans un automate non ambigu, ce recollement identifie l’unique calcul acceptant du mot obtenu.

### Q4.1

> [!INDICATION]
> Pour (i), mémoriser la lettre que le calcul choisit de guetter. Pour (ii), mémoriser l’ensemble des lettres déjà rencontrées tant qu’aucune répétition n’a eu lieu.

#### Solution

**(i)** On utilise cinq états $p,q_a,q_b,q_c,f$, avec $p$ initial et $f$ final. Chaque état porte une boucle sur chacune des trois lettres. Pour chaque $x\in\{a,b,c\}$, on ajoute $p\xrightarrow{x}q_x$ et $q_x\xrightarrow{x}f$. Un calcul acceptant doit emprunter ces deux arcs pour un même $x$, ce qui exige deux occurrences de $x$. Inversement, toute paire de telles occurrences permet de rejoindre $f$, les autres lettres étant lues sur les boucles.

**(ii)** On utilise les huit parties de $\{a,b,c\}$ et un puits $P$. L’état initial est $\varnothing$ et le seul final est $P$. Sur $x$, depuis une partie $S$, on atteint $P$ si la lettre est déjà dans l’ensemble mémorisé. Sinon, on atteint $S\cup\{x\}$. Depuis $P$, on reste dans $P$. Tant que le mot lu ne contient aucune répétition, l’état est l’ensemble de ses lettres. La première répétition fait atteindre $P$. **Cet automate à neuf états reconnaît $K_3$ et est déterministe, donc non ambigu.**

> [!METHODE]
> Dans la première construction, chaque calcul acceptant choisit une paire d’occurrences. Le mot $aaa$ offre, par exemple, trois paires. Dans la seconde construction, la mise à jour de la mémoire et le passage dans le puits sont à chaque fois imposés.

### Q4.2

> [!INDICATION]
> Dans le premier automate de Q4.1, repérer les états qui dépendent d’une lettre particulière et ceux qui ont un rôle commun à toutes les lettres.

#### Solution

On prend $p$ initial et $f$ final. On ajoute un état $q_x$ pour chaque lettre $x\in\Sigma_n$. On place une boucle pour chaque lettre en chaque état. Les seuls arcs entre états distincts sont $p\xrightarrow{x}q_x$ et $q_x\xrightarrow{x}f$ pour chaque $x$.

Un calcul acceptant désigne par ces deux arcs deux positions distinctes où apparaît la même lettre. Réciproquement, deux telles positions déterminent ces deux pas et l’on lit le reste du mot sur les boucles adéquates. **L’automate reconnaît $K_n$ avec $n+2$ états.** Pour $n=0$, le final est inaccessible et le langage est vide.

### Q4.3

> [!INDICATION]
> Compter le nombre de mémoires possibles avant la première répétition. Après avoir détecté celle-ci, quelle information reste nécessaire ?

#### Solution

On prend pour états les parties de $\Sigma_n$ et un état supplémentaire $P$. L’état initial est $\varnothing$ et l’unique final est $P$. Depuis une partie $S$, lire $x$ mène à $P$ si la lettre est déjà dans l’ensemble mémorisé. Sinon, on atteint $S\cup\{x\}$. Toutes les lettres bouclent en $P$.

Par récurrence sur la longueur du préfixe lu, l’état est $P$ si le préfixe contient une répétition et l’ensemble de ses lettres sinon. **L’automate reconnaît $K_n$ et est non ambigu, car déterministe. Il a $2^n+1$ états.** Pour $n=0$, $P$ est inaccessible et le langage est vide.

### Q4.4

> [!INDICATION]
> Couper les deux calculs acceptants là où leurs états coïncident, puis échanger les morceaux situés après la coupure.

> [!INDICATION]
> L’existence de ces chemins recollés suffit pour (i). Pour (ii), exploiter l’hypothèse qui permet d’identifier ces chemins aux calculs qui définissent les nouveaux états de coupure.

#### Solution

Soit $q$ l’état de coupure commun aux deux calculs acceptants. Le premier calcul fournit un préfixe de calcul sur $u$ arrivant en $q$ et un suffixe sur $v$ qui en repart. Le second fournit les morceaux correspondants sur $u'$ et $v'$.

**(i)** En recollant le préfixe sur $u$ et le suffixe sur $v'$, on obtient un calcul acceptant sur $u\cdot v'$. L’autre recollement donne un calcul acceptant sur $u'\cdot v$. **Les deux mots croisés appartiennent à $K_n$.**

**(ii)** Les deux calculs recollés sont les uniques calculs acceptants de leurs mots puisque $A$ est non ambigu. Leur état de coupure vaut donc $q$, tout comme celui des deux calculs de départ. **Les quatre états de coupure coïncident.**

> [!PIEGE]
> Le recollement lui-même existe même dans un automate ambigu. L’hypothèse de non-ambiguïté intervient pour identifier l’état du calcul recollé à la valeur bien définie $q_{u,v'}$ ou $q_{u',v}$.

### Q4.5

> [!INDICATION]
> Partager la suite selon la présence de la dernière lettre de l’alphabet. Examiner le test d’intersection suivant les moitiés auxquelles appartiennent les deux mots.

#### Solution

La première moitié de la suite à l’étape $n$ est la suite de l’étape $n-1$, dont les mots ne contiennent pas $\alpha_n$. La seconde est obtenue en ajoutant $\alpha_n$ à chacun de ces mots, dans le même ordre. Deux mots de la seconde moitié ont $\alpha_n$ en commun. Pour toute autre paire, l’intersection des lettres est celle des deux mots avant l’éventuel ajout. On obtient

$$
\boxed{M_n=\begin{pmatrix}
M_{n-1}&M_{n-1}\\
M_{n-1}&\mathbf 1_{n-1}
\end{pmatrix}}
$$

> [!METHODE]
> La construction de la suite énumère chaque sous-ensemble de lettres sous la forme de son mot croissant. À chaque étape, les deux moitiés sont appariées terme à terme par l’ajout de la nouvelle lettre. Cet ordre rend identifiables les trois blocs copiés.

### Q4.6

> [!INDICATION]
> Localiser les deux occurrences d’une lettre répétée dans la concaténation. Que garantit la construction de chaque facteur pris seul ?

#### Solution

Chaque mot $s_i$ est sans répétition, puisque les lettres ajoutées dans la construction de la suite sont nouvelles. Dans $s_i\cdot s_j$, une répétition ne peut donc provenir que d’une lettre présente dans les deux facteurs. Par définition de $M_n$, **le coefficient $M_n[i,j]$ vaut un exactement quand $s_i\cdot s_j\in K_n$.**

### Q4.7

> [!INDICATION]
> Fixer une colonne $j$ et travailler à l’indice $i$ dans la somme de l’indication. Un terme non nul donne deux chemins témoins qui ont le même état de coupure.

> [!INDICATION]
> Recoller ces chemins pour obtenir un calcul sur $s_i\cdot s_j$. Utiliser ensuite l’unicité pour compter les termes qui peuvent valoir $1$ au même indice.

#### Solution

Fixons une colonne $j$. Soit $C_j$ l’ensemble des états de coupure des calculs acceptants sur les mots $s_h\cdot s_j$. Prenons $q\in C_j$ tel que $v_q[i]=1$. L’appartenance à $C_j$ donne un calcul acceptant sur $s_h\cdot s_j$ coupé en $q$. La valeur de la coordonnée $v_q[i]$ en donne un sur $s_i\cdot s_\ell$, coupé au même état. Par Q4.4, le mot $s_i\cdot s_j$ est accepté et son état de coupure est $q$. Réciproquement, si ce mot est accepté, son état de coupure appartient à $C_j$ et donne la coordonnée $1$ dans le vecteur correspondant.

Ainsi, à l’indice $i$, il y a zéro terme non nul si $M_n[i,j]=0$ et exactement un si $M_n[i,j]=1$, par unicité du calcul acceptant. Pour la $j$-ième colonne $u_j$,

$$
\boxed{u_j=\sum_{q\in C_j}v_q}
$$

Les $v_q$ engendrent donc toutes les colonnes. Chaque $v_q$ a sa coordonnée d’indice zéro nulle, puisque $\varepsilon\cdot s_j$ est sans répétition pour tout $j$. La Q4.8 montrera que l’espace des colonnes est précisément cet hyperplan, achevant l’égalité des espaces engendrés.

> [!METHODE]
> Pour une colonne fixée, plusieurs états peuvent intervenir dans la somme. Le point décisif est que leurs supports sont disjoints à l’intérieur de cette somme. Deux termes égaux à $1$ à la même ligne fourniraient deux états de coupure distincts sur un même mot accepté.

### Q4.8

> [!INDICATION]
> Introduire la matrice qui vaut $1$ lorsque les deux mots sont disjoints en lettres. Traduire la décomposition de Q4.5 pour cette matrice.

> [!INDICATION]
> Éliminer les blocs hors diagonale par soustraction de lignes et de colonnes de blocs. Utiliser d’abord cette opération sur la matrice de disjonction, puis sur $M_n$.

#### Solution

Pour $m\ge 0$, posons $D_m=\mathbf 1_m-M_m$. Pour la seule paire de mots vides, on prend $M_0=(0)$ et $\mathbf 1_0=(1)$. La matrice $D_m$ indique que les deux mots n’ont aucune lettre commune. Par Q4.5, pour $m\ge 1$,

$$
D_m=\begin{pmatrix}
D_{m-1}&D_{m-1}\\
D_{m-1}&0
\end{pmatrix}
$$

Soustraire la première ligne de blocs à la seconde, puis la première colonne de blocs à la seconde, conserve le rang. Notons $D'_m$ la matrice obtenue.

$$
D'_m=\begin{pmatrix}
D_{m-1}&0\\
0&-D_{m-1}
\end{pmatrix}
$$

Comme $D_0=(1)$, tous les $D_m$ sont inversibles par récurrence. Les mêmes opérations sur $M_m$ donnent la matrice $M'_m$.

$$
M'_m=\begin{pmatrix}
M_{m-1}&0\\
0&D_{m-1}
\end{pmatrix}
$$

On en déduit

$$
\operatorname{rg}M_m=\operatorname{rg}M_{m-1}+2^{m-1}
$$

Avec $\operatorname{rg}M_0=0$, la récurrence donne

$$
\boxed{\operatorname{rg}M_n=2^n-1}
$$

La première ligne de $M_n$ est nulle. L’espace des colonnes est donc inclus dans l’hyperplan de coordonnée d’indice $0$ nulle et a sa dimension. Il lui est égal, ce qui achève aussi la Q4.7.

> [!METHODE]
> La réduction sur les deux matrices emploie le même calcul. Supposons que les trois premiers blocs soient égaux à $B$ et que le dernier soit $C$. La réduction donne une diagonale de blocs $B$ et $C-B$. Tester mentalement le cas à deux lettres de l’énoncé donne un rang de trois, cohérent avec la ligne nulle associée au mot vide.

### Q4.9

> [!INDICATION]
> Traduire le rang en dimension d’un espace engendré. Regarder quels vecteurs de la famille contribuent au nombre de générateurs.

#### Solution

L’espace des colonnes de $M_n$ est engendré par les $v_q$. En supprimant les vecteurs nuls, on conserve le même espace. Par Q4.8, cet espace a pour dimension $2^n-1$. Il faut donc **au moins $2^n-1$ états $q$ tels que $v_q\ne 0$**.

### Q4.10

> [!INDICATION]
> Couper le calcul témoin à l’état $q$. L’un des morceaux est un calcul acceptant si $q$ est initial ou final. Identifier le mot qu’il lirait.

#### Solution

Si $v_q\ne 0$, l’état $q$ est une coupure sur un calcul acceptant de $s_i\cdot s_j$. Si $q\in I$, le suffixe du calcul au départ de $q$ accepterait $s_j$. Si $q\in F$, le préfixe du calcul arrivant en $q$ accepterait $s_i$. Chaque facteur est sans répétition, donc ces deux acceptations sont impossibles. **$q$ n’est ni initial ni final.**

### Q4.11

> [!INDICATION]
> Rechercher deux états qui échappent au comptage de Q4.9. Utiliser un mot accepté pour assurer leur existence et le mot vide pour les distinguer.

#### Solution

Puisqu’un mot de la forme $xx$ est accepté, il existe un état initial et un état final. Les ensembles $I$ et $F$ sont disjoints. Un état commun accepterait $\varepsilon$, qui est hors de $K_n$. On compte donc deux états distincts, dont les vecteurs sont nuls par Q4.10, en plus de ceux de Q4.9.

$$
\boxed{|Q|\ge 2^n+1}
$$

La construction de Q4.3 atteint cette borne pour $n\ge 2$.

> [!PIEGE]
> Dire qu’il existe un état initial et un état final ne suffit pas à les compter deux fois. Leur séparation vient du rejet de $\varepsilon$. Le même raisonnement explique pourquoi une borne obtenue uniquement par le rang perd ces deux états.

## Bilan

Trois preuves de borne inférieure ou de décision se dégagent du sujet.

- **Test d’ambiguïté.** Le produit synchronise les lettres lues. Un bit permanent distingue les historiques des deux calculs. Cette construction donne le test quadratique et se généralise à un seuil fixé en mémorisant un bit par paire.
- **Concision face au déterminisme.** Pour $L_n$, chaque préfixe de longueur $n$ doit avoir un état distinct car on peut choisir une continuation qui expose n’importe quelle position du préfixe. Revoir la preuve de Q3.5 et l’invariant du registre qui atteint la borne $2^n$.
- **Concision face à la non-ambiguïté.** Pour $K_n$, un état représente un ensemble de couples de mots compatibles par recollement. L’unicité des calculs permet de sommer leurs contributions colonne par colonne. Le rang impose au moins $2^n-1$ états de coupure, puis le refus du mot vide impose deux états supplémentaires. On obtient le minimum $2^n+1$ pour $n\ge 2$, alors que $n+2$ états suffisent avec ambiguïté.

Pour refaire l’épreuve, on peut repartir de trois exercices courts. Écrire la preuve du bit à chaque rang, retrouver le prolongement de Q3.5 en comptant les positions, puis refaire l’élimination par blocs de Q4.8 à partir de la matrice pour deux lettres.
