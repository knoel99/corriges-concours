# ENS PC — Informatique 2005 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment trier des mots, puis construire le plus petit cycle contenant tous les blocs d’une longueur donnée ? L’épreuve d’informatique des ENS de Paris et de Lyon, filière PC, groupe I, dure quatre heures sans calculatrice.

Les onze questions se répartissent en trois parties largement indépendantes.

- **Q1.1 à Q1.3.** Trier des indices en exploitant l’ordre des lettres. Les deux algorithmes de la figure 1 illustrent le rôle de la stabilité. La difficulté est de compter le travail sur des mots de longueurs inégales.
- **Q2.1 et Q2.2.** Reconnaître un cycle de De Bruijn, puis en produire un en choisissant à chaque pas la plus grande lettre admissible. Il faut prouver qu’au moment où ce choix devient impossible, toutes les fenêtres ont été rencontrées.
- **Q3.1 à Q3.6.** Passer des rotations d’un mot à sa racine, puis des mots minimaux parmi leurs rotations aux mots primaires. L’énumération de ces derniers mène à la construction du plus petit cycle de De Bruijn.

**Gestion du temps.** On peut consacrer 50 minutes au tri, 45 minutes à la deuxième partie, puis 2 h 15 aux colliers et garder 10 minutes de relecture. Les listes de Q3.1 et les décalages de Q3.2 sont accessibles indépendamment de Q2.2. En Q3.6, traiter d’abord le successeur et les deux énumérations. La preuve finale demande à elle seule plusieurs étapes.

**Conventions.** Les tableaux portent la longueur en case 0 et la première lettre en case 1. On note $H=k-1$ la lettre maximale et $uv$ la concaténation. Les mots sont comparés dans l’ordre lexicographique. Préfixes et suffixes sont propres et non vides. Un « segment initial » peut être le mot entier. Une puissance d’exposant nul désigne le mot vide.

## Partie 1. Tri par paquets et ordre lexicographique

**Rappel de cours.** Un tri est stable si deux éléments de même clé ressortent dans leur ordre d’entrée. Trier sur une clé secondaire, puis de façon stable sur une clé principale, classe les couples de clés dans l’ordre lexicographique.

Les coûts dépendent du modèle retenu. Ici `tête`, `queue`, `ajoute-fin` et `concat` coûtent chacun une opération. Un appel à `concat` a donc le même coût pour deux listes courtes et pour deux listes longues.

### Q1.1

> [!INDICATION]
> Comparer deux mots comme dans un dictionnaire. À quel moment la longueur des mots devient-elle décisive ?

> [!INDICATION]
> Pour construire `SIG`, chercher un tri qui divise le tableau en moitiés et dont on sait borner le nombre de comparaisons à chaque niveau.

#### Solution

**1. Écrire `compare`.** Avant le test en position $i$, les $i-1$ lettres précédentes coïncident. Si les lettres d’indice $i$ diffèrent, leur ordre décide donc de celui des mots.

```text
fonction compare(s, t)
    pour i de 1 à min(s[0], t[0])
        si s[i] ≠ t[i] alors
            renvoyer s[i] < t[i]
    renvoyer s[0] ≤ t[0]
```

La fonction teste $s\le_{\mathrm{lex}}t$. Si on atteint la dernière ligne, les mots de même longueur sont identiques. Sinon le plus court est préfixe de l’autre et doit le précéder.

Pour un début commun de $c$ lettres, il y a au plus $c+1$ passages. Le coût est constant si les mots diffèrent d’emblée et maximal si le plus court est entièrement lu, soit **$\Theta(\min(|s|,|t|))$** au pire.

**2. Trier les indices.** On initialise `SIG` avec les entiers de 1 à $n$. Le tri fusion trie récursivement les deux moitiés de tailles équilibrées, jusqu’aux singletons qui sont déjà triés.

Lors de la fusion, si les premiers indices restants sont $i$ à gauche et $j$ à droite, on évalue `compare(tab[i], tab[j])`. On copie dans le tableau de travail $i$ si le résultat est vrai, $j$ sinon, et on avance dans la moitié choisie. On ajoute le reliquat et on reporte le bloc dans `SIG`.

Chaque extraction fournit un minimum des mots restants, car chaque moitié est triée. Chaque indice sort une fois et le choix à gauche en cas d’égalité conserve l’ordre des doublons.

À chacun des $O(\log n)$ niveaux, on avance les curseurs au plus $n$ fois, avec un coût par comparaison majoré par $O(\ell_{\max})$. Pour des mots identiques de longueur maximale, chaque fusion épuise sa moitié gauche en lisant toutes les lettres à chaque comparaison, soit $\Theta(n\log n)$ comparaisons de coût maximal en tout.

**Le pire coût est $\Theta(n\ell_{\max}\log n)$ pour $n\ge 2$.** Un singleton coûte une écriture.

> [!PIEGE]
> La case 0 n’est jamais une clé prioritaire de comparaison. Par exemple, $012$ précède $1$ malgré sa longueur supérieure. La comparaison des longueurs au début de la fonction inverserait cette paire.

### Q1.2

> [!INDICATION]
> Inscrire les indices sur cinq lignes en face des mots. À chaque passe, lire les lignes dans l’ordre de la file obtenue à la passe précédente.

> [!INDICATION]
> Dans un paquet fixé, quelle information des passes antérieures reste vraie ? Formuler l’invariant en fonction du nombre de lettres déjà examinées.

#### Solution

**1. Exécuter `TriPaquets1`.** Les indices de 1 à 5 désignent $210,100,112,102,110$. Les indices 1, 2 et 5 rejoignent dans cet ordre le paquet 0 de la première passe.

| $j$ | $P[0]$ | $P[1]$ | $P[2]$ | $Q$ après réunion |
| --- | --- | --- | --- | --- |
| 3 | 1, 2, 5 | — | 3, 4 | 1, 2, 5, 3, 4 |
| 2 | 2, 4 | 1, 5, 3 | — | 2, 4, 1, 5, 3 |
| 1 | — | 2, 4, 5, 3 | 1 | 2, 4, 5, 3, 1 |

Dans le tableau, un tiret signale un paquet vide. Les éventuels paquets au-delà de 2 sont toujours vides. Pour vérifier la passe centrale, repartir de la file $1,2,5,3,4$. Les lettres centrales lues dans cet ordre sont $1,0,1,1,0$. Le paquet 1 reçoit donc successivement les indices $1,5,3$.

La dernière file est copiée dans **`SIG = (2, 4, 5, 3, 1)`**. Les mots correspondants sont $100,102,110,112,210$.

**2. Évaluer le coût.** Initialiser puis restituer la file coûte $O(n)$. À chacune des $\ell$ passes, on prépare $k$ listes, on effectue $n$ extractions suivies d’ajouts en fin de paquet, puis on réunit tous les paquets. Le coût total est donc

$$\boxed{O((k+n)\ell)}.$$

**3. Après la première passe.** La lecture des paquets par lettre croissante classe les indices par dernière lettre. Les ajouts en fin de paquet préservent l’ordre initial à lettre égale. C’est la stabilité.

**4. Après plusieurs passes.** Numérotons les passes par $r$ à partir de 1. La boucle sur les positions descend, donc sa variable vaut $j=\ell-r+1$. L’invariant est le suivant.

**À la fin de la passe $r$, la file classe de façon stable tous les indices par les $r$ dernières lettres de leur mot.**

C’est établi pour une lettre. La passe suivante distingue les mots par la lettre située juste à gauche du bloc déjà trié. À lettres différentes, la réunion des paquets impose leur ordre. À lettres égales, la stabilité conserve l’ordre du bloc de droite. La nouvelle clé comprend donc les $r+1$ dernières lettres. Pour $j=1$, on obtient le classement des mots entiers.

**5. Pourquoi commencer à droite ?** Chaque passe impose sa clé comme prioritaire. La première lettre doit donc être traitée en dernier. En allant de gauche à droite, on classerait $01$ avant $10$ puis on inverserait cette paire.

> [!METHODE]
> Pour vérifier une preuve de stabilité, suivre deux indices ayant la même lettre courante et des fins différentes. Ici les indices 5 et 3 portent tous deux un 1 au centre. Le 0 final de $110$ a déjà classé 5 avant 3, qui correspond à $112$. Leur ordre doit survivre à la passe centrale.

### Q1.3

> [!INDICATION]
> Pour la première méthode, comparer un mot à l’un de ses prolongements. Quelle place donner à une case ajoutée après la fin du mot ?

> [!INDICATION]
> Pour préparer `Présent`, inverser le point de vue. À chaque lettre, associer les positions où on l’a rencontrée. Comment faire ensuite arriver les lettres dans chaque liste en ordre croissant ?

> [!INDICATION]
> Dans `TriPaquets2`, regarder quand un indice rejoint la file pour la première fois. Compter ensuite le nombre total de passages de cet indice dans les paquets.

#### Solution

**1. Longueur commune.** Recodons chaque lettre $a$ en $a+1$ et complétons à droite par des zéros jusqu’à la longueur $\ell_{\max}$, inscrite en case 0. Le recodage conserve tout premier écart entre lettres. Si un mot est préfixe propre d’un autre, le premier zéro ajouté est inférieur à toute lettre recodée. L’ordre est donc respecté.

La préparation coûte $O(n\ell_{\max})$. En appliquant `TriPaquets1` sur $k+1$ paquets, on obtient un coût total de **$O((k+n)\ell_{\max})$**.

> [!PIEGE]
> Compléter avec des zéros en laissant le code de la lettre 0 inchangé rendrait les mots $1$ et $10$ identiques après complétion. Même un tri stable pourrait alors les laisser dans le mauvais ordre.

**2(a). Exemple.** Les indices 1 à 4 désignent $21,0,012,101$. À la position 2, on lit deux fois 1 et une fois 0. `Présent[2]` retient chaque valeur une seule fois. `Longueur[2]` désigne l’unique mot de deux lettres.

| $j$ | `Présent[j]` | `Longueur[j]` |
| --- | --- | --- |
| 1 | 0, 1, 2 | 2 |
| 2 | 0, 1 | 1 |
| 3 | 1, 2 | 3, 4 |

Le troisième temps consiste à suivre la colonne de droite de la figure 1. Avant chaque répartition, on place en tête de $Q$ les nouveaux indices, ceux de `Longueur[j]`.

| $j$ | $Q$ après insertion en tête | $P[0]$ | $P[1]$ | $P[2]$ | $Q$ après réunion |
| --- | --- | --- | --- | --- | --- |
| 3 | 3, 4 | — | 4 | 3 | 4, 3 |
| 2 | 1, 4, 3 | 4 | 1, 3 | — | 4, 1, 3 |
| 1 | 2, 4, 1, 3 | 2, 3 | 4 | 1 | 2, 3, 4, 1 |

Lors de la dernière passe, l’indice 2 du mot $0$ arrive avant l’indice 3 du mot $012$. Ils rejoignent le même paquet et en ressortent dans cet ordre. Ainsi **`SIG = (2, 3, 4, 1)`**, ce qui donne $0,012,101,21$.

**2(b). Préparer `Présent`.** On crée $k$ listes vides `Occ[p]`. Pour chaque lettre $p$ lue en position $j$ dans un mot, on ajoute $j$ en fin de `Occ[p]`, doublons admis. On réalise ensuite le traitement suivant.

```text
pour j de 1 à longueurMax
    Présent[j] ← NIL
    Dernier[j] ← −1
pour p de 0 à k−1
    L ← Occ[p]
    tant que L ≠ NIL
        j ← tête(L)
        L ← queue(L)
        si Dernier[j] ≠ p alors
            ajoute-fin(Présent[j], p)
            Dernier[j] ← p
```

Toutes les occurrences de $p$ sont traitées au même tour de la boucle extérieure. La dernière lettre insérée en position $j$ suffit donc à repérer une répétition du couple $(j,p)$. On obtient bien les lettres distinctes dans l’ordre strictement croissant.

Le coût de création des tableaux est $O(k+\ell_{\max})$. Les listes `Occ` contiennent ensemble $M$ entrées, chacune écrite puis lue une fois. Comme $\ell_{\max}\le M$, **la préparation coûte $O(k+M)$**.

**2(c). Préparer `Longueur`.** On détermine si nécessaire le maximum des longueurs en lisant les cases 0. On initialise ensuite une liste vide par longueur, puis on effectue `ajoute-fin(Longueur[tab[i][0]], i)` pour chaque indice $i$ de 1 à $n$. Le coût est **$\Theta(\ell_{\max}+n)$**.

**2(d). Prouver la correction.** L’invariant doit préciser à la fois quels indices sont présents et quelle portion du mot sert de clé.

**Après la passe $j$, la file contient une fois chaque indice d’un mot de longueur au moins $j$. Elle est triée sur la portion allant de $j$ à la fin du mot.**

Supposons la file triée sur les portions commençant en $j+1$. C’est vrai avant le premier tour puisque la file est vide. Les mots de longueur $j$ ajoutés à gauche ont pour portion le mot vide, qui précède tout mot non vide. L’ancienne clé reste donc triée après l’insertion.

La répartition stable étend le tri d’une lettre vers la gauche. `Présent[j]` permet de réunir dans l’ordre tous les paquets utilisés et de les remettre à vide pour la suite. À la passe 1, la file donne la permutation cherchée.

**2(e). Coût cumulé.** Un mot de longueur $l$ entre dans la file à la passe $l$ et y reste jusqu’à la passe 1. Il subit $l$ distributions, soit $M$ au total pour tous les mots. Chaque entrée de `Présent` correspond à une occurrence distincte. On effectue donc au plus $M$ réunions et autant de remises à vide.

Les autres opérations portent sur les $k$ paquets initiaux, les $\ell_{\max}$ positions et les $n$ indices à restituer. Chacune des quantités $n$ et $\ell_{\max}$ est au plus $M$. En ajoutant les deux préparations, on obtient **$O(k+M)$**.

> [!METHODE]
> Pour apprécier le gain, prendre un mot de longueur $n$ et $n-1$ mots d’une lettre, sur un alphabet fixé. Les tableaux complétés contiendraient $n^2$ cases de lettres. La deuxième méthode distribue seulement les $2n-1$ lettres effectivement présentes.

## Partie 2. Cycles de De Bruijn

**Rappel de cours.** Une fenêtre de longueur $n$ comprend $n$ lettres consécutives. Sur un cercle de $N$ lettres, chaque position est un départ possible. Sur un mot linéaire de même longueur, on compte $N-n+1$ départs lorsque $N\ge n$.

Dans cette partie, $n$ indique l’ordre du cycle. On pose $N=k^n$, le nombre de mots possibles de longueur $n$. Le cas d’un alphabet à une seule lettre se traite par lecture répétée du mot $0$.

### Q2.1

> [!INDICATION]
> Compter les positions de départ des fenêtres, puis regrouper celles-ci selon leur première lettre. Une fenêtre peut-elle apparaître deux fois ?

> [!INDICATION]
> Pour accélérer le test, attribuer à chaque fenêtre une case de tableau. Examiner ce qu’il advient de l’indice de cette case lorsque la fenêtre se décale d’une lettre.

> [!INDICATION]
> Dans le mot infini, séparer les blocs où intervient pour la première fois une nouvelle lettre. Suivre notamment la paire qui reliait le dernier symbole à l’initiale du bloc déjà construit.

#### Solution

**1. Nombre d’occurrences.** Les $N$ fenêtres doivent couvrir les $N$ mots possibles. Chaque mot de longueur $n$ est donc atteint exactement une fois.

Les occurrences d’une lettre $a$ sont les départs des fenêtres commençant par $a$. Les $n-1$ places restantes sont libres. **Chaque lettre figure donc $k^{n-1}$ fois.**

**2. Deux tests d’appartenance.** Dans les deux méthodes, on vérifie la longueur $N$ et l’appartenance des lettres à l’alphabet. Pour $k=1$ il suffit de vérifier que le mot est $0$.

*Avec un nombre constant de variables.* Pour chaque couple de départs distincts, on avance deux curseurs, en revenant à 1 après $N$. Au premier écart, on passe au couple suivant. Si $n$ lettres successives coïncident, on rejette. Sans rejet, les $N$ fenêtres sont distinctes, donc le mot convient.

Il y a moins de $N^2$ couples de départs et au plus $n$ comparaisons par couple. Le test coûte **$O(nk^{2n})$ en temps et $O(1)$ en espace auxiliaire**.

*Avec un tableau de marques.* Pour $k\ge 2$, chaque fenêtre s’interprète comme un entier entre 0 et $N-1$ écrit en base $k$. La longueur fixe, avec zéros initiaux, rend ce codage injectif.

On initialise les $N$ marques à faux. On calcule le premier indice par multiplications par $k$ et ajouts des chiffres successifs. Pour actualiser l’indice $c$, le reste modulo $k^{n-1}$ efface le chiffre de gauche. On décale les autres et on inscrit la lettre entrante $a$.

$$\boxed{c_{\mathrm{suiv}}=k(c\bmod k^{n-1})+a}.$$

On rejette toute case déjà marquée. Sinon on la marque et on accepte après $N$ fenêtres. À coût unitaire sur les indices, cette méthode prend **$O(n+k^n)$ en temps et $O(k^n)$ en espace auxiliaire**. Relire chaque fenêtre pour recalculer son indice porterait le temps à $O(nk^n)$.

> [!METHODE]
> Sur le cycle binaire $0011$ d’ordre 2, les fenêtres sont $00,01,11,10$, d’indices respectifs $0,1,3,2$. La dernière utilise la première lettre du mot. En s’arrêtant après $11$, on n’aurait pas encore testé toutes les positions.

**3. Lecture du mot infini.** On peut découper son début ainsi, les espaces indiquant les blocs successivement ajoutés.

```text
0   011   02122   0313233   041424344   05152535455   06…
```

La règle que suggère cette écriture consiste à partir du mot $0$, puis à ajouter pour chaque entier $j\ge 1$ le bloc

$$B_j=(0\,j)(1\,j)\cdots((j-1)\,j)\,j.$$

Chaque entier représente une seule lettre. Le bloc contient $2j+1$ lettres. On passe donc d’un mot de longueur $j^2$ à un mot de longueur $(j+1)^2$.

Supposons que le début de longueur $j^2$ soit un cycle d’ordre 2 sur les $j$ premières lettres, commençant par 0 et finissant par $j-1$. C’est vrai pour le mot $0$, de paire cyclique $00$. Comme $B_j$ commence par 0, la paire de fermeture devient interne à la jonction et les autres paires anciennes sont conservées.

| Position de lecture | Nouvelles paires |
| --- | --- |
| Dans chaque groupe de deux lettres entre parenthèses | $a\,j$ pour $a$ de 0 à $j-1$ |
| Entre deux groupes successifs | $j\,a$ pour $a$ de 1 à $j-1$ |
| Entre les deux dernières lettres du bloc | $j\,j$ |
| Entre la fin du bloc et le début du cycle | $j\,0$ |

Toutes les paires contenant $j$ sont ajoutées une fois. Le premier symbole reste 0, le dernier devient $j$. Ainsi **le début de longueur $k^2$ de $m$ est un cycle d’ordre 2 sur les $k$ premières lettres**. Chaque fermeture devenant interne au tour suivant, tout couple ordonné d’entiers naturels apparaît exactement une fois dans $m$.

### Q2.2

> [!INDICATION]
> Lorsqu’on ajoute une lettre, une seule nouvelle fenêtre de longueur $n$ apparaît. Quelles fenêtres déjà lues sont susceptibles de l’interdire ?

> [!INDICATION]
> Associer à chaque fenêtre un départ et une arrivée de longueur $n-1$. Au point où la construction s’arrête, comparer le nombre d’arrivées et le nombre de départs effectivement utilisés.

> [!INDICATION]
> Pour la récurrence, examiner l’instant où une sortie étiquetée 0 a été choisie. Quel cas faut-il isoler parce que le début du mot est imposé ?

#### Solution

**1. Chercher la lettre suivante.** Appelons *contexte* les $n-1$ lettres qui, avec la prochaine lettre, formeront la nouvelle fenêtre. À la longueur $i$, le contexte final commence en $i-n+2$.

Une ancienne fenêtre de départ $h$ interdit sa dernière lettre si ses $n-1$ premières lettres coïncident avec le contexte final. Toute répétition serait détectée ainsi en examinant les départs de 1 à $i-n+1$.

```text
fonction suivant(s, n, k)
    i ← s[0]
    pour a de 0 à k−1
        interdit[a] ← faux
    pour h de 1 à i−n+1
        j ← 0
        tant que j < n−1 et s[h+j] = s[i−n+2+j]
            j ← j+1
        si j = n−1 alors
            interdit[s[h+n−1]] ← vrai
    pour a de k−1 à 0 en décroissant
        si non interdit[a] alors renvoyer a
    renvoyer ÉCHEC
```

On teste d’abord la borne sur $j$, nombre de lettres identiques déjà lues. Pour $n=1$, le contexte est vide, la boucle intérieure est sautée et toute lettre déjà rencontrée est interdite.

L’appel coûte $O(k+n(i-n+1))$, initialisation et recherche comprises. On part de $n$ zéros et, à chaque succès, on ajoute la lettre en case $i+1$ et on incrémente la case 0. Le dernier appel constate l’échec.

Posons $D=|s|-n+1$. Le premier appel porte sur une fenêtre déjà écrite, le deuxième sur deux, et le dernier sur $D$. La somme des nombres de fenêtres examinées vaut $D(D+1)/2$. En ajoutant l’écriture initiale et les traitements des $k$ lettres, on trouve

$$\boxed{O(n+kD+nD^2)}.$$

**Amélioration.** Le premier programme repart du mot seul. Pendant la construction, on peut mémoriser les choix. En effet, les lettres de sortie de chaque contexte sont utilisées de $H$ vers 0. Seule exception, la sortie 0 du contexte nul est déjà utilisée par la fenêtre initiale.

Pour $k\ge 2$, on numérote les $K=k^{n-1}$ contextes en base $k$. La case `prochaine[c]` donne la plus grande lettre restant à examiner. Pour $k=1$, il y a un seul contexte, d’indice 0.

```text
fonction construire(n, k)
    K ← k puissance (n−1)
    pour c de 0 à K−1
        prochaine[c] ← k−1
    s[0] ← n
    pour i de 1 à n
        s[i] ← 0
    c ← 0
    tant que vrai
        a ← prochaine[c]
        si a < 0 ou (c = 0 et a = 0) alors renvoyer s
        prochaine[c] ← a−1
        s[0] ← s[0]+1
        s[s[0]] ← a
        c ← (k*c+a) modulo K
```

Le reste modulo $K$ garde les $n-1$ dernières lettres et vaut toujours 0 pour $n=1$. Le tableau de sortie peut contenir au plus $k^n+n-1$ lettres puisqu’aucune fenêtre ne se répète. À coût unitaire sur les indices, cette variante prend **$O(n+k^{n-1}+|s|)$ opérations et $O(k^{n-1})$ cases auxiliaires**.

**2(a). Arrêt du programme.** Dans un graphe orienté, prenons pour sommets les contextes. Un mot de longueur $n$ forme un arc de ses $n-1$ premières lettres vers ses $n-1$ dernières. Ainsi $xa$ désigne la sortie de $x$ étiquetée $a$. Pour $n=1$, les lettres distinguent les boucles.

**Rappel de cours.** Dans une marche, chaque arrivée intermédiaire est suivie d’un départ. Si l’on compte pour un sommet les arrivées moins les départs, le bilan est nul, sauf aux extrémités lorsqu’elles diffèrent, où il vaut $-1$ au départ et $+1$ à l’arrivée.

Le parcours part de $0^{n-1}$ sans jamais répéter un arc. À l’arrêt, les $k$ sorties $za$ du contexte final $z$ sont épuisées. Le bilan impose au moins $k$ arrivées. Or il n’existe que $k$ entrées, une par lettre initiale.

On a obtenu les deux conclusions demandées. **Tous les arcs $az$ ont été empruntés**, et l’arrivée supplémentaire nécessaire pour finir ailleurs qu’au départ est impossible. Par suite **$z=0^{n-1}$**.

**2(b). Les fenêtres terminées par des zéros.** La propriété au rang $r$ affirme que tout mot de longueur $n$ dont les $n-r$ dernières places sont nulles apparaît dans le mot construit. Les $r$ premières lettres restent libres et peuvent elles-mêmes contenir des zéros. Le rang 1 est exactement le résultat précédent.

Supposons la propriété vraie à un rang $r<n$. On veut libérer une place de plus. Prenons un mot visé au rang suivant et écrivons-le $ax$. Le contexte $x$ se termine par au moins $n-r-1$ zéros. C’est donc la fenêtre $x0$ qui permet d’utiliser l’hypothèse au rang $r$.

- Si $x$ diffère du contexte initial, le programme a choisi la lettre 0 à une étape où toute lettre supérieure était déjà interdite. Les $k$ sorties de $x$ sont donc utilisées.
- Si $x$ est le contexte initial, le premier 0 est imposé. On sait néanmoins par 2(a) que toutes les sorties de ce contexte sont épuisées à l’arrêt.

La marche est fermée, donc autant d’arcs entrent en $x$ qu’il en sort. Les $k$ possibilités d’entrée ont toutes servi, y compris $ax$. On a démontré le passage au rang $r+1$.

Pour $r=n$, il n’y a plus aucune condition sur la fin des mots. On a donc exactement $k^n$ fenêtres linéaires distinctes. Leur décompte donne successivement

$$|s|-n+1=k^n.$$

$$\boxed{|s|=k^n+n-1}.$$

La fin de longueur $n-1$ étant formée de zéros, elle reproduit le début nécessaire à la lecture circulaire. En gardant les $k^n$ premières lettres, on conserve donc toutes les fenêtres sous forme cyclique. **Le mot $s[1..k^n]$ appartient à $\mathcal{DB}(n)$.**

> [!METHODE]
> Pour $k=2$ et $n=3$, on obtient $0001110100$. Les fenêtres sont $000,001,011,111,110,101,010,100$. Les deux zéros terminaux servent à lire les fenêtres qui franchissent la coupure du cycle $00011101$.

## Partie 3. Colliers, primaires et cycles

**Rappel de cours.** Une rotation déplace les premières lettres à la fin du mot. Les décalages s’additionnent modulo sa longueur. Le *collier* est le minimum de la classe de rotation. Il est *primaire* s’il n’est pas une puissance propre.

Les trois notions se distinguent sur un exemple. Le mot $1010$ a pour collier $0101$. Ce collier est la puissance d’exposant 2 du primaire $01$. Les rotations de $1010$ ne donnent donc que deux mots distincts.

### Q3.1

> [!INDICATION]
> Pour décaler une puissance, placer la coupure à l’intérieur de l’une de ses copies, puis suivre ce que deviennent les copies successives.

> [!INDICATION]
> En petite longueur, classer les mots par le nombre d’occurrences de chaque lettre. Pour la concaténation, filtrer les longueurs puis comparer tous les mots retenus dans une seule liste.

#### Solution

**1. Transporter la périodicité.** Soit $s=u^p$ avec $p\ge 2$. Un décalage de blocs entiers ne change rien. Écrivons $u=ab$ où la taille de $a$ est le reste du décalage par $|u|$. Après la coupure, chaque fin $b$ est suivie du début $a$ de la copie suivante. On obtient $(ba)^p$, encore **une puissance propre**, même si $a$ est vide.

**2. Dresser les listes.** On peut maintenant éliminer une classe entière dès qu’un mot de la classe est périodique. Pour les autres classes, on retient une seule écriture, celle qui vient en premier dans le dictionnaire.

- Une lettre isolée est toujours primaire. En longueur 2, il faut deux lettres distinctes et la plus petite vient en tête.
- En longueur 3, seule la répétition d’une lettre est une puissance propre. Avec deux lettres $a<b$, les deux multiplicités possibles donnent les représentants $aab$ et $abb$. Avec trois lettres distinctes, la première est 0 et l’ordre des deux autres reste libre.
- En longueur 4 binaire, si l’une des lettres est isolée, son placement optimal donne $0001$ ou $0111$. Avec deux lettres de chaque sorte, les deux 1 sont voisins ou opposés sur le cercle. Le premier cas donne $0011$ et le second donne la classe de $(01)^2$, à rejeter. On écarte également les deux constantes.

| Longueur | Alphabet binaire | Alphabet ternaire |
| --- | --- | --- |
| 1 | $0,1$ | $0,1,2$ |
| 2 | $01$ | $01,02,12$ |
| 3 | $001,011$ | $001,002,011,012,021,022,112,122$ |
| 4 | $0001,0011,0111$ | hors question |

**3. Former et reconnaître les mots obtenus.** En binaire, les longueurs admissibles sont 1, 2 et 4. Le mot $0001$ vient avant $01$ parce qu’ils diffèrent à la deuxième position. La concaténation donne

$$z_2=0\cdot0001\cdot0011\cdot01\cdot0111\cdot1.$$

Le résultat est **$0000100110101111$**. Ses fenêtres, lues en reprenant au début lorsque c’est nécessaire, sont les suivantes.

```text
0000 0001 0010 0100 1001 0011 0110 1101
1010 0101 1011 0111 1111 1110 1100 1000
```

On y reconnaît 16 mots binaires distincts de longueur 4. Le mot obtenu est donc **un cycle de De Bruijn d’ordre 4**.

En ternaire, on garde seulement les longueurs 1 et 3. La concaténation donne

$$z_3=0\cdot001\cdot002\cdot011\cdot012\cdot021\cdot022\cdot1\cdot112\cdot122\cdot2.$$

On obtient **$000100201101202102211121222$**. Voici les fenêtres correspondantes.

```text
000 001 010 100 002 020 201 011 110
101 012 120 202 021 210 102 022 221
211 111 112 121 212 122 222 220 200
```

Les 27 mots ternaires de longueur 3 figurent chacun une fois. On obtient donc **un cycle de De Bruijn d’ordre 3**.

> [!PIEGE]
> Le primaire ternaire $021$ est facile à oublier. La première lettre est la seule occurrence de 0. Toute autre rotation commence donc par une lettre plus grande. Les lettres qui suivent la première n’ont aucune obligation d’être rangées en ordre croissant.

### Q3.2

> [!INDICATION]
> Souligner le bloc $y$ dans chacune des deux écritures de $s$, puis faire de même avec $x$. Quelles positions portent nécessairement la même lettre ?

> [!INDICATION]
> Les décalages qui conservent le mot peuvent s’additionner et se soustraire. Chercher une combinaison entière de $m$ et $n$ qui divise la longueur du mot.

#### Solution

**1. Apparier les positions.** Les hypothèses donnent deux descriptions du même tableau de $n$ lettres.

```text
première lecture     x de taille m        y de taille n−m
seconde lecture      y de taille n−m      x de taille m
```

Considérons les rangs $i$ de 1 à $n-m$. Dans la seconde lecture, on lit à ce rang la lettre de rang $i$ de $y$. Elle apparaît au rang $i+m$ dans la première lecture. Donc

$$s[i]=s[i+m].$$

Considérons ensuite les rangs $i$ de $n-m+1$ à $n$. La lettre lue dans la seconde écriture est celle de rang $i-(n-m)$ de $x$, qui apparaît à ce même rang dans la première. D’où

$$s[i]=s[i+m-n].$$

Ces deux formules disent que le mot est inchangé lorsque l’on avance de $m$ cases sur le cercle.

**2. Trouver un bloc répété.** Si une rotation conserve $s$, on peut l’itérer. Sa rotation inverse conserve aussi $s$, puisqu’elle annule le déplacement. Les décalages de $m$ et de $n$ conservent le mot, le second étant un tour complet.

**Rappel de cours.** L’identité de Bézout donne des entiers $a$ et $b$ tels que

$$am+bn=\operatorname{pgcd}(m,n).$$

Si $d$ désigne ce PGCD, le décalage de $d$ lettres conserve donc $s$. Comme $d$ divise $n$, on peut découper le mot en blocs de taille $d$, chacun égal au suivant. Le premier étant $z=s[1..d]$, on obtient

$$\boxed{s=z^{n/d}}.$$

Puisque les deux blocs sont non vides, $m$ est strictement compris entre 0 et $n$. Le diviseur $d$ est donc strictement plus petit que $n$ et l’exposant vaut au moins 2.

> [!METHODE]
> Un mot de longueur 6 fixé par le décalage 4 est fixé par le décalage 2. En effet, deux pas de 4 avancent de 8 lettres, soit 2 après retrait d’un tour. Les positions impaires coïncident entre elles et les positions paires aussi.

### Q3.3

> [!INDICATION]
> Parmi les rotations qui laissent le mot inchangé, examiner le plus petit décalage strictement positif. Autoriser un tour complet pour que ce minimum existe toujours.

> [!INDICATION]
> Pour éviter de tester séparément tous les décalages, chercher un segment initial qui soit aussi une fin du mot. Lorsqu’un tel segment ne se prolonge pas, ses propres bords fournissent des candidats plus courts.

> [!INDICATION]
> Dans le premier dénombrement, compter les minima des classes. Dans le second, compter les mots de chaque classe en déterminant combien de rotations donnent des résultats différents.

#### Solution

**1. Existence et unicité.** Posons $N=|s|$. Soit $e$ le premier décalage positif qui fixe $s$. Il existe puisqu’un tour complet convient. Pour tout décalage $h$ fixant $s$, écrivons la division euclidienne

$$h=qe+r.$$

Après le déplacement de $h$ lettres, revenons en arrière de $q$ fois $e$ lettres. Le décalage résultant $r$ fixe donc $s$. La minimalité de $e$ donne $r=0$. Réciproquement, tout multiple de $e$ fixe $s$.

En particulier $N$ est multiple de $e$. Comme en Q3.2, le bloc $t=s[1..e]$ se répète exactement $N/e$ fois. Si $t$ était une puissance propre, son bloc de base fournirait un décalage plus petit que $e$ fixant le mot entier. Ainsi $t$ est non périodique.

Dans toute écriture $s=u^q$ avec $u$ non périodique, le décalage $|u|$ fixe le mot entier. Il est multiple de $e$, donc le bloc initial $u$ est une puissance de $t$. Son exposant vaut 1. On a donc nécessairement **$u=t$ et $q=N/e$**.

**2. Calcul linéaire.** Un *bord* est un début propre qui est aussi une fin du mot. On inclut ici le bord vide. L’égalité des lettres distantes de $d$ positions sur toute leur zone commune équivaut à l’existence d’un bord de longueur $N-d$. On cherche le plus long bord.

On note `b[i]` la longueur du plus long bord de $s[1..i]$. Pour $i=1$, elle est nulle. À chaque nouvelle lettre, on tente de prolonger le plus long bord du segment déjà lu. Si cette tentative échoue, on passe de sa longueur $j$ à `b[j]`.

En effet, tout bord plus court est à la fois un début de la première copie du bord de longueur $j$ et une fin de sa seconde copie. C’est donc un bord de ce bord, et réciproquement. Le repli n’oublie ainsi aucun candidat.

```text
fonction racine(s)
    N ← s[0]
    b[1] ← 0
    j ← 0
    pour i de 2 à N
        tant que j > 0 et s[j+1] ≠ s[i]
            j ← b[j]
        si s[j+1] = s[i] alors j ← j+1
        b[i] ← j
    d ← N−b[N]
    si N modulo d ≠ 0 alors d ← N
    t[0] ← d
    pour i de 1 à d
        t[i] ← s[i]
    renvoyer t
```

À la fin de la boucle, $d=N-b[N]$ est le plus petit décalage positif qui donne égalité sur la partie commune. Il reste à vérifier la fermeture du mot.

- Si $d$ divise $N$, le découpage en blocs de taille $d$ est exact. Tous les blocs coïncident et une racine plus courte contredirait la minimalité de $d$.
- Si $d$ ne divise pas $N$, supposons que le mot répète au moins deux fois une racine non périodique de longueur $e$. On aurait $d\le e$ par minimalité et $2e\le N$. Les $e$ premières lettres coïncideraient donc avec les $e$ lettres situées $d$ places plus loin. La racine serait fixée par rotation de $d$ lettres. Par Q3.2 cela impose $d=e$, en contradiction avec la non-divisibilité. Il faut donc rendre $s$ entier.

Chaque repli diminue strictement $j$, qui augmente au plus d’une unité par lettre. Le nombre total de replis est donc linéaire. Avec la copie finale, le coût est **$\Theta(N)$ en temps et $O(N)$ en espace**.

> [!PIEGE]
> Le mot $01010$ a pour plus long bord $010$. Le décalage de deux lettres fonctionne jusqu’au bout de la zone commune, mais 2 ne divise pas 5. Sa racine non périodique est $01010$ lui-même. En revanche, pour $010101$, le même décalage donne bien la racine $01$.

**3. Compter les colliers.** Pour $s=t^p$, ses rotations sont exactement les puissances d’exposant $p$ des rotations de $t$. Il suffit de déplacer la coupure dans le premier bloc. Comme ces blocs ont même longueur, le premier écart entre deux puissances distinctes intervient dès le premier bloc.

Le mot $s$ est donc minimal parmi ses rotations si et seulement si sa racine non périodique $t$ est primaire. On choisit une longueur $d$ divisant $n$, puis un primaire de cette longueur, et on le répète $n/d$ fois. L’unicité de la racine évite les doubles comptes.

$$\boxed{C_n=\sum_{d\mid n}L_d}.$$

**4. Compter les mots.** Pour un primaire de longueur $d$, deux rotations de décalages différents entre 0 et $d-1$ ne peuvent coïncider. En annulant l’une des deux rotations, on obtiendrait un décalage non trivial qui conserve le primaire, ce qui est impossible par Q3.2.

Chacun des $L_d$ primaires fournit donc une classe de $d$ mots de longueur $n$ après répétition des blocs. Les classes ne se recouvrent pas et couvrent tous les mots. Ainsi

$$\boxed{\sum_{d\mid n}dL_d=k^n}.$$

Ce résultat explique déjà la longueur de la concaténation de Q3.1. Il reste à contrôler les fenêtres qui traversent les jonctions entre blocs.

> [!METHODE]
> En binaire à la longueur 4, on trouve deux primaires de longueur 1, un de longueur 2 et trois de longueur 4. Cela donne six colliers. En comptant les rotations de chacun, on retrouve les seize mots, dont deux constantes et deux alternés.

### Q3.4

> [!INDICATION]
> En comparant $uv$ à $vu$, examiner séparément le cas où la comparaison reste indécise après avoir lu les $|v|$ premières lettres. Quelle deuxième coupure de $s$ peut-on alors utiliser ?

> [!INDICATION]
> Pour établir qu’un produit de deux primaires est primaire, distinguer les suffixes qui commencent dans le premier facteur de ceux qui commencent dans le second.

> [!INDICATION]
> Pour construire la factorisation, essayer de choisir ses facteurs à partir de la gauche. Pour en montrer l’unicité, chercher à reconnaître dans le mot un facteur imposé à droite.

#### Solution

**1. Les trois caractérisations.** La propriété (i) dit que le mot est primaire. La propriété (ii) le place strictement avant chaque rotation de décalage non trivial. La propriété (iii) le place strictement avant chacun de ses suffixes propres non vides.

**De (i) à (ii) et retour.** Un primaire est minimal parmi ses rotations. Une égalité avec une rotation non triviale contredirait Q3.2. Réciproquement, les inégalités strictes de (ii) assurent la minimalité et excluent une puissance propre, fixée par le décalage d’un bloc.

**De (ii) à (iii).** Écrivons $s=uv$ avec $u$ et $v$ non vides. L’hypothèse est que $s<vu$ pour toute telle coupure. Si le premier écart avec $vu$ intervient dans les $|v|$ premières lettres, il donne directement $s<v$.

La difficulté est que $v$ pourrait être aussi un préfixe de $s$. Supposons-le. Alors $s=vw$ avec $|w|=|u|$. La comparaison de $vw$ et $vu$ donne après retrait du début commun

$$w<u.$$

Comme les deux blocs ont même longueur, ajouter la même fin $v$ ne change pas l’ordre. Donc

$$wv<uv.$$

Mais $wv$ est une rotation de $s=vw$ et $uv$ est le mot initial. Cela contredit (ii) pour cette autre coupure. La difficulté est levée et $s<v$ pour tout suffixe propre.

**De (iii) à (ii).** Le suffixe $v$ étant plus court que le mot entier, l’inégalité $s<v$ est décidée par un écart dans $v$. Cet écart subsiste face à $vu$. Les trois propriétés sont donc **équivalentes**, y compris pour une lettre seule qui n’admet aucune coupure.

**2(a). Concaténer deux primaires croissants.** Prenons $u$ et $v$ primaires avec $u<v$. On commence par comparer $uv$ à son suffixe $v$.

Si une lettre de $u$ décide de l’ordre avant épuisement des deux mots, la même lettre donne $uv<v$. Si $u$ est préfixe de $v$, écrivons $v=ut$. Le mot $t$ est un suffixe propre de $v$. D’après (iii), $v<t$. En plaçant $u$ à gauche des deux membres, on obtient $uv<ut$, soit encore $uv<v$.

Les suffixes propres de $v$ dépassent $v$, donc aussi $uv$. Les autres suffixes à examiner s’écrivent $wv$, où $w$ est un suffixe propre de $u$. L’écart qui donne $u<w$ survient dans $w$, donc $uv<wv$. Ainsi **$uv$ est primaire**.

> [!PIEGE]
> Ajouter un même mot à droite peut changer le sens d’une comparaison lexicographique. On a $0<00$, mais $01>001$. Repérer un premier écart de lettres justifie les prolongements employés dans cette preuve.

**2(b). Existence.** On extrait du reste le plus long segment initial primaire, en acceptant le reste entier s’il est primaire. Une lettre convient toujours et chaque extraction raccourcit strictement le reste.

Si deux facteurs consécutifs vérifiaient $p_i<p_{i+1}$, leur concaténation serait primaire par 2(a). On aurait donc pu prendre un segment initial plus long au moment de choisir $p_i$. Cette contradiction établit la décroissance au sens large.

**2(c). Retrouver le dernier facteur.** Considérons maintenant une factorisation décroissante quelconque $s=p_1\cdots p_m$. Toute fin non vide $v$ du mot commence quelque part dans un facteur $p_i$. Appelons $w$ la portion qui reste de ce facteur jusqu’à sa fin. On a successivement

$$p_m\le p_i,$$

$$p_i\le w,$$

$$w\le v.$$

La première comparaison vient de l’ordre des facteurs. La deuxième est une égalité si $w$ est le facteur entier et découle sinon du critère des suffixes. La troisième tient à ce que $v$ commence par $w$.

Le dernier facteur $p_m$ est lui-même une fin non vide, donc **la plus petite**, même si c’est le mot entier. Ce minimum impose le dernier facteur. En le retirant puis en répétant l’argument jusqu’à épuisement du mot, on prouve l’unicité.

**2(d). Premier facteur.** Par unicité, $p_1$ est le plus long segment initial primaire choisi en 2(b). Si $s$ n’est pas primaire, ce segment est bien un **préfixe propre**.

> [!METHODE]
> Sur $10100$, le choix à gauche donne la décomposition $1\cdot01\cdot0$. En repartant de la droite, la plus petite fin non vide est $0$. Dans le reste $101$, la plus petite fin est $01$. Les deux démarches reconstituent la même factorisation.

### Q3.5

> [!INDICATION]
> Chercher à prolonger une puissance par une lettre maximale. Utiliser le résultat de Q3.4 sur le produit de deux primaires en choisissant bien le côté où ajouter une copie.

> [!INDICATION]
> Tronquer la comparaison d’un primaire avec un suffixe pour obtenir deux blocs de même longueur. Examiner l’effet d’une augmentation de la dernière lettre du bloc de droite.

> [!INDICATION]
> Si $s$ cesse de suivre la répétition de son premier facteur, s’arrêter au tout premier écart. Un écart dans quel sens contredirait le choix de ce facteur ?

#### Solution

**Notations.** On écrit $E_m(p)$ pour le mot de longueur $m$ obtenu en répétant $p$ et en coupant à la longueur voulue. Par exemple, $E_5(01)$ vaut $01010$. Un préprimaire est, d’après le sujet, soit un préfixe propre d’un primaire, soit un mot ne contenant que la lettre maximale $H$.

**1. Les puissances d’un primaire.** Si $p$ commence par $H$, toute lettre moindre amorcerait un suffixe inférieur à $p$. Comme $p$ ne peut être périodique, il se réduit alors à $H$ et ses puissances sont préprimaires par définition.

Sinon $p<H$ et $pH$ est primaire par Q3.4.2(a). Pour $m\ge 2$, si $p^{m-1}H$ est primaire, il est supérieur à son préfixe propre $p$. Ajouter une copie de $p$ à gauche donne encore un primaire par Q3.4.2(a). Ainsi $p^mH$ prolonge strictement $p^m$ en un primaire. **Chaque $p^m$ est préprimaire.**

**2. Augmenter une lettre.** En comparant un primaire $w$ à son suffixe décalé de $h$ lettres, puis en tronquant à la longueur $l$, on peut perdre le premier écart mais jamais inverser l’ordre. Pour $h,l$ positifs et $h+l\le |w|$, on obtient

$$\boxed{w[1..l]\le_{\mathrm{lex}}w[h+1..h+l]}.$$

La propriété reste vraie pour tout préprimaire. Si $w$ est le début d’un primaire plus long, on applique la comparaison à ce dernier en ne gardant que les lettres de $w$. Si $w$ est constant maximal, les deux blocs sont égaux.

Revenons au primaire $s$ et au mot $u=ta$. Posons $j=|t|+1$. Les $j-1$ premières lettres de $s$ et de $u$ sont les mêmes. Comme $s<u$ et que le second mot n’est pas plus long que le premier, on a $s[j]<a$.

Choisissons un décalage $h$ de 1 à $j-1$. Pour comparer le mot à son suffixe, prenons $l=j-h$. On dispose de l’inégalité

$$s[1..j-h]\le s[h+1..j].$$

Dans le passage à $u$, le membre gauche est intact car il s’arrête avant $j$. Le membre droit augmente strictement car sa dernière lettre augmente. On obtient alors

$$u[1..j-h]<u[h+1..j].$$

Par Q3.4, **$u$ est primaire**. Seule la comparaison encadrée a servi. On peut donc augmenter une lettre de tout préprimaire puis couper juste après pour obtenir un primaire. En position 1, le résultat est directement une lettre primaire.

**3. Pourquoi le premier facteur se répète.** Commençons avec n’importe quel bloc initial $p$ de longueur $d$ d’un préprimaire $w$. Comparons $w$ au mot $E_{|w|}(p)$. Si les deux mots diffèrent, le premier écart se place à un indice $i>d$.

Jusqu’au rang $i-1$, le mot $w$ suit la répétition. Dans la comparaison encadrée avec $h=d$ et $l=i-d$, toutes les lettres comparées sont donc égales sauf les dernières. Le bloc de droite ne peut être plus petit que celui de gauche. Comme ses dernières lettres comparées sont différentes, on a

$$w[i]>w[i-d].$$

La lettre $w[i-d]$ est précisément celle attendue en suivant la répétition. On vient de montrer que **la répétition donne une borne inférieure pour les préprimaires qui commencent par $p$**.

Appliquons-le à $s$ et à son premier facteur $p_1$, son plus long segment initial primaire par Q3.4. Supposons qu’il y ait un premier écart en $i$. Une puissance de $p_1$ assez longue serait préprimaire par 1 et coïnciderait avec $s$ jusqu’en $i-1$. Sa lettre suivante serait inférieure à $s[i]$. L’augmenter puis couper donnerait par 2 un segment initial primaire $s[1..i]$ plus long que $p_1$. C’est impossible, donc

$$\boxed{s=E_{|s|}(p_1)}.$$

**4. Caractérisation et unicité.** Le sens direct est acquis. Inversement, tout début non vide d’un préprimaire est préprimaire, avec le même prolongement ou par le cas constant maximal. Or toute extension de $p$ est le début d’une puissance assez longue, préprimaire par 1.

Soit $v$ un segment initial plus long que $p$. Supprimer les $d=|p|$ premières lettres laisse un suffixe de longueur $|v|-d$ qui est aussi préfixe propre de $v$. Il lui est donc inférieur, ce qui exclut que $v$ soit primaire. Ainsi **$p$ est unique** comme plus long segment initial primaire de $s$.

**5. Reconnaître les primaires et les colliers.** Si $s$ est primaire, il est sa propre extension et l’unicité donne $s=p$. La réciproque découle de la définition de $p$. Donc **$s$ est primaire exactement lorsque $s=p$**.

Si $|p|$ divise $|s|$, l’extension juxtapose des copies entières de $p$. Il est alors un collier d’après Q3.3.3. Inversement, tout collier est la puissance d’un primaire par cette même question. Ce primaire fournit une extension égale à $s$, donc coïncide avec $p$ par 4. Sa longueur divise ainsi $|s|$.

> [!METHODE]
> Pour le primaire $01$, les extensions de longueurs 2, 4 et 5 donnent les trois situations. Le mot $01$ est primaire. Le mot $0101$ est un collier périodique. Le mot $01010$ est préprimaire, mais la rotation $00101$ est plus petite. Ce dernier exemple distingue le primaire d’une extension de la racine non périodique de Q3.3.

### Q3.6

> [!INDICATION]
> Pour obtenir le plus petit mot strictement supérieur, quelle est la dernière position à laquelle une augmentation est encore possible ? Utiliser Q3.5 pour déterminer comment compléter le nouveau début.

> [!INDICATION]
> Pour la dernière question, reprendre le graphe des contextes. Étudier le circuit obtenu en lisant périodiquement un primaire. Pour raccorder ces circuits, essayer de traiter les colliers de longueur $n$ en ordre décroissant en commençant par le mot constant maximal.

> [!INDICATION]
> Distinguer la lettre émise et la fenêtre qui se termine à cette lettre. Au premier désaccord avec un autre cycle, quelles fenêtres ont déjà été lues dans les deux mots et lesquelles dépendent encore du point de départ choisi sur le cercle ?

#### Solution

**1. Déterminer le successeur.** Soit $s$ un préprimaire de longueur $n$, différent de $H^n$. Soit $j$ la position la plus à droite où la lettre est strictement inférieure à $H$. On la remplace par la lettre qui suit et on coupe juste après la modification. Le bloc obtenu est

$$v=s[1..j-1]\cdot(s[j]+1).$$

Ce bloc est primaire d’après Q3.5.2 appliquée à un préprimaire. Si $j=1$, il est réduit à une lettre et la conclusion reste vraie. On le répète pour reformer un mot de longueur $n$.

$$\boxed{t=E_n(v)}.$$

Par Q3.5.4, $t$ est préprimaire. Il est plus grand que $s$ et leur première différence se trouve en $j$. Pour vérifier qu’il n’y a pas d’intermédiaire, prenons un préprimaire $u$ de longueur $n$ plus grand que $s$. La première position où $u$ diffère de $s$ ne peut être après $j$, puisque toutes les lettres suivantes du mot initial sont maximales.

- Si $u$ augmente une lettre avant $j$, cette seule différence le place après $t$.
- Si $u$ augmente la lettre en $j$ de plus d’une unité, il dépasse encore $t$.
- Dans le seul cas restant, $u$ commence par $v$. Le résultat intermédiaire de Q3.5.3 dit que la répétition de $v$ donne une borne inférieure pour tous les préprimaires de longueur $n$ ayant ce début. On a donc $t\le u$.

Cela prouve que $t$ est bien le successeur dans $\mathcal P(n)$.

**2. Écrire `successeur`.** Pour reproduire le bloc, chaque lettre de rang $i>j$ est copiée depuis la case $i-j$ du nouveau tableau. Cette case est déjà remplie, même lorsqu’on effectue plusieurs répétitions.

```text
fonction successeur(s, k)
    n ← s[0]
    j ← n
    tant que s[j] = k−1
        j ← j−1
    t[0] ← n
    pour i de 1 à j−1
        t[i] ← s[i]
    t[j] ← s[j]+1
    pour i de j+1 à n
        t[i] ← t[i−j]
    renvoyer t
```

La recherche s’arrête au plus tard en case 1. Le remplissage des $n$ cases de lettres prend **$\Theta(n)$** opérations. On peut conserver $j$ en sortie auxiliaire, car c’est la longueur du primaire associé à $t$ par Q3.5.4.

**3. Énumérer les deux familles.** Les extrêmes $0^n$ et $H^n$ sont préprimaires comme puissances d’une lettre. Partir du premier et itérer le successeur jusqu’au dernier inclus parcourt donc $\mathcal P(n)$ sans saut ni répétition.

Pour la seconde liste, on conserve la longueur $d$ du primaire associé. Initialement égale à 1, elle devient le rang de la lettre augmentée. On note `successeurAvecRang` la fonction de 2 où la dernière ligne devient `renvoyer (t, j)`.

```text
s[0] ← n
pour i de 1 à n
    s[i] ← 0
d ← 1
répéter
    émettre s sur la première liste
    si n modulo d = 0 alors
        émettre les d premières lettres de s sur la seconde liste
    si s = (k−1) répété n fois alors terminer
    (s, d) ← successeurAvecRang(s, k)
```

Le test de divisibilité retient exactement les colliers par Q3.5.5. Or les colliers de longueur $n$ correspondent bijectivement aux primaires de longueur divisant $n$, par Q3.3.3. Cela prouve que la seconde liste contient les bons mots avec la bonne multiplicité.

**Vérifier l’ordre de la seconde liste.** Prenons des primaires $p<q$ de longueurs au plus $n$. Si une lettre les départage avant la fin du plus court, elle départage aussi leurs extensions. Si $p$ est préfixe de $q$, alors Q3.5.3 donne

$$E_{|q|}(p)\le q.$$

L’égalité ferait de $q$ une extension d’un primaire strictement plus court. C’est impossible pour un primaire par Q3.5.5. La comparaison est donc stricte et son premier écart est conservé en prolongeant les deux mots jusqu’à $n$. Les deux ordres coïncident.

> [!METHODE]
> À l’ordre 3 binaire, le successeur de $001$ se calcule en augmentant le deuxième chiffre. On obtient le bloc $01$, puis $010$ en le répétant partiellement. Ce préprimaire figure dans la première liste. Il n’émet rien dans la seconde puisque 2 ne divise pas 3.

**4. Prouver que la concaténation est le plus petit cycle.** Notons $z$ la concaténation des primaires de la seconde liste. Par Q3.3.4, sa longueur est bien $k^n$. Pour $k=1$, on a la seule lettre 0, qui convient par lecture répétée. Pour $n=1$, on a toutes les lettres dans l’ordre croissant, la plus petite permutation possible. Supposons maintenant $k,n\ge 2$.

La preuve comporte deux problèmes distincts. Il faut d’abord expliquer les fenêtres qui apparaissent à cheval sur deux primaires. Il faut ensuite comparer deux mots linéaires, alors que les fenêtres sont lues sur un cercle.

**Étape A. Construire un circuit par collier.** Dans le graphe de Q2.2, émettre $a$ depuis $x$ fait parcourir l’arc $xa$. Si l’on revient au sommet de départ, la lecture circulaire des lettres émises reproduit les arcs du parcours. En répétant les tours, chaque contexte est en effet formé des $n-1$ lettres qui le précèdent.

Prenons un collier $w$ de longueur $n$. Notons $p$ sa racine primaire et $d$ la longueur de celle-ci. Nous avons

$$w=p^{n/d}.$$

Choisissons une position de $w$ et prenons pour contexte les $n-1$ lettres précédentes sur le cercle. Émettre les $d$ lettres suivantes ramène au même contexte par périodicité. Les fenêtres ainsi lues sont les $d$ rotations distinctes de $w$, d’après Q3.3.4. Ces circuits partitionnent donc les arcs.

**Étape B. Insérer les circuits.** On peut suspendre un parcours à un sommet commun avec un circuit, exécuter ce circuit et reprendre le parcours au retour au sommet. Aucun arc du parcours initial ne change.

Commençons en $H^{n-1}$ par la seule boucle associée au plus grand collier $H^n$. Le mot émis est $H$. Nous allons insérer les autres colliers de longueur $n$ **par ordre décroissant** avec l’invariant suivant.

- Le parcours reste fermé depuis $H^{n-1}$ et utilise exactement les classes déjà traitées.
- Le mot émis est la concaténation des racines de ces classes en ordre croissant.
- Dès qu’on a inséré un collier après $H^n$, les $n$ premières lettres du mot émis reproduisent en entier le dernier collier inséré.

Le sens décroissant permet de placer la nouvelle racine au début de la concaténation. Toute la difficulté est de trouver le contexte où insérer son circuit pour que les lettres apparaissent dans le bon ordre.

Soit $w$ le collier à insérer. Écrivons-le en isolant sa dernière lettre $a$ strictement plus petite que $H$, située au rang $j$.

$$w=B a H^r.$$

Ici $B$ a $j-1$ lettres et $r=n-j$. Comme $w$ est préprimaire, $B(a+1)$ est primaire par Q3.5.2. S’il commence par $H$, il se réduit à $H$. Sinon il reste inférieur à la lettre $H$ même après ajout de $H$ à droite. Par Q3.4.2(a), chaque ajout préserve alors le caractère primaire. Dans les deux cas,

$$w'=B(a+1)H^r$$

est un collier strictement plus grand que $w$. Le collier immédiatement supérieur à $w$ est donc compris entre $w$ et $w'$. Il commence lui aussi par $B$.

Appelons $W$ le mot émis avant insertion. Le collier suivant $w$ est précisément le dernier traité. D’après l’invariant, $W$ commence donc par $B$. Pour la toute première insertion, le collier à insérer est $(H-1)H^{n-1}$, car tout collier différent de $H^n$ commence par une lettre au plus égale à $H-1$. Dans ce cas $B$ est vide et la propriété est immédiate bien que $W$ soit réduit à $H$.

**Où insérer le tour ?** Écrivons $W=BT$. On part de $H^{n-1}$ et on émet les $j-1$ lettres de $B$. Le contexte contient alors les $n-j$ lettres maximales restantes suivies de $B$. C’est $H^rB$, exactement ce qu’on lit avant le $a$ de $w$ sur le cercle. On peut donc insérer à cet endroit le tour du collier $w$, en commençant par son $a$ de rang $j$.

Soit $R$ le bloc de $d$ lettres émises par ce tour. Le mot $BR$ commence comme $w$ et se poursuit par répétition de $p$. En retirant sa première période complète, il reste le bloc initial $B$ de la répétition. Cela donne

$$\boxed{BR=pB}.$$

Le bloc final de longueur $d$ de $w$ est $p$. Il contient une lettre inférieure à $H$. La suite finale de $H$ a donc une longueur $r<d$. La longueur $|B|+d$ est donc au moins $n$. Le début $BR$ contient bien tout $w$. Pour le mot émis après insertion, on obtient

$$\begin{aligned}
W_{\mathrm{nouveau}}&=BRT\\
&=pBT\\
&=pW.
\end{aligned}$$

Les trois points de l’invariant sont établis. On a placé la nouvelle racine en tête du mot émis en insérant un circuit **après** le segment $B$. Lorsque tous les colliers sont traités, l’ordre de la question 3 identifie le mot émis à $z$. Tous les arcs ont été parcourus exactement une fois. On a donc prouvé

$$\boxed{z\in\mathcal{DB}(n)}.$$

**Exemple du raccordement en binaire pour l’ordre 3.** Le contexte de départ est $11$. La boucle initiale donne $W=1$. Le tableau suit les trois insertions, avec un tiret pour un bloc vide.

| Collier ajouté | $B$ | Contexte d’insertion | Lettres $R$ du tour | Nouveau mot émis |
| --- | --- | --- | --- | --- |
| $011$ | — | $11$ | $011$ | $0111$ |
| $001$ | $0$ | $10$ | $010$ | $0010111$ |
| $000$ | $00$ | $00$ | $0$ | $00010111$ |

À la deuxième ligne, après le premier 0 de $0111$, on se trouve au sommet $10$. Le tour de $001$ commence en deuxième position de ce collier et émet donc $010$. Il parcourt les arcs $100,001,010$, puis revient en $10$. Les quatre lettres de $BR$ forment $0010$, qui est bien $pB$.

**Étape C. Établir l’ordre des sorties.** Fixons un contexte $x$ et deux lettres $a<b$. Nous allons prouver un peu plus que la croissance des étiquettes à partir de $x$.

**Tous les arcs qui sont des rotations de $xa$ sont parcourus avant l’arc $xb$.**

Le collier de $xa$ précède celui de $xb$. Pour le vérifier, appliquer aux deux mots la rotation qui minimise $xb$. Les deux mots tournés ne diffèrent qu’à une place, où $a$ précède $b$. Le minimum des rotations de $xa$ est au plus le premier mot tourné, ce qui donne l’inégalité stricte.

Au moment d’insérer le circuit du collier $w$ de $xa$, le parcours contient donc déjà $xb$. L’insertion se fait après un début $B$ de $w$, comme à l’étape B. Supposons que l’arc $xb$ ait été parcouru lors de la lecture de ce début, au moment d’émettre $B[i]=b$. Le contexte initial étant $H^{n-1}$, on aurait

$$x=H^{n-i}B[1..i-1].$$

On obtiendrait la rotation suivante de $xa$.

$$v=B[1..i-1]aH^{n-i}.$$

Elle coïncide avec $w$ avant la position $i$. À cette position, elle porte $a$ au lieu de $b$. Elle serait donc plus petite que le minimum $w$ de la classe, ce qui est impossible. Tout le circuit inséré précède ainsi $xb$. Les insertions suivantes peuvent séparer ses arcs mais conservent leur ordre par rapport à $xb$.

**Étape D. Comparer à tout autre cycle.** La propriété de l’étape C implique que les sorties de chaque contexte sont utilisées dans l’ordre croissant des lettres. Depuis $H^{n-1}$, regardons les contextes qui précèdent les premières émissions de 0. Posons, pour $r$ de 0 à $n-1$,

$$x_r=H^r0^{n-1-r}.$$

Chacun des contextes $x_{n-1}$ à $x_0$ est visité pour la première fois dans cet ordre. En effet, la première sortie de $x_r$ porte 0. Pour $r>0$, l’arc $e_r=x_r0$ mène à $x_{r-1}$. En $x_0$, on lit enfin la boucle $0^n$. Le mot $z$ commence donc par $0^n$.

Il reste une précaution. Le parcours commence en $H^{n-1}$, alors qu’un autre cycle écrit à partir de ses $n$ zéros peut avoir d’autres lettres avant sa coupure. Dans le mot linéaire $z$, la première fenêtre entièrement lisible se termine à la lettre $n$. Les $n-1$ arcs antérieurs $e_r$ correspondent aux fenêtres de fermeture du cycle. Ils ne sont pas encore imposés à un concurrent par la seule connaissance d’un début commun.

Supposons qu’un autre cycle $z'$ soit plus petit que $z$. Il commence nécessairement par les mêmes $n$ zéros. À la première lettre différente, le contexte est le même. La lettre choisie par $z'$ est moindre. D’après l’ordre des sorties, l’arc ainsi choisi est déjà passé dans le parcours de $z$. S’il se terminait à un rang au moins égal à $n$, la fenêtre apparaîtrait déjà dans le début commun et $z'$ la répéterait. Il ne peut donc s’agir que d’un des arcs $e_r$, avec $r\ge 1$. Le concurrent prend 0 depuis $x_r$, là où $z$ choisit une lettre positive.

Or $x_{r-1}H$ est une rotation de $x_r0$, obtenue en déplaçant le premier $H$ à la fin. Par l’étape C, la sortie maximale de $x_{r-1}$ apparaît avant **toute** sortie positive de $x_r$. Toutes les sorties de $x_{r-1}$ sont donc déjà passées dans le parcours de référence au premier écart. La même conclusion s’applique de proche en proche jusqu’à $x_0$, puisque chacune de ces sorties maximales est positive.

Dans le début linéaire commun, il manque à ce décompte seulement les arcs initiaux $e_j$. Dès que le concurrent rejoint $x_{r-1}$, il est donc forcé de prendre $e_{r-1}$ si $r>1$, puis de même à chaque sommet suivant. En $x_0$, il n’existe plus aucune sortie libre. Or la sortie positive de $x_r$ que $z'$ vient d’écarter n’a toujours pas été empruntée. Même en poursuivant la lecture à travers la coupure, il est impossible de terminer le tour de tous les arcs. Cette contradiction prouve

$$\boxed{z=\min\nolimits_{\mathrm{lex}}\mathcal{DB}(n)}.$$

> [!METHODE]
> Dans l’exemple binaire d’ordre 3, le cycle minimal commence par $0001$. Les fenêtres $000$ et $001$ ont déjà utilisé les deux sorties de $00$. Dès que le contexte $10$ se présente, choisir 0 conduirait en $00$ sans sortie disponible. La dernière étape de la preuve généralise cette obstruction à plusieurs contextes successifs.

## Bilan

Trois raisonnements permettent de retrouver les résultats essentiels de l’épreuve.

- **Formuler un invariant avec le domaine exact des indices.** En Q1.3, les mots de longueur $j$ rejoignent la file juste avant la passe $j$. Leur fin encore vide explique à la fois l’insertion en tête et le coût proportionnel au nombre de lettres.
- **Identifier ce que compte un déplacement.** En Q2.2, chaque déplacement parcourt une fenêtre inédite. Une fois la marche fermée, savoir qu’on a épuisé les sorties d’un contexte donne immédiatement la liste de ses entrées. En Q3.6, ce sont les classes de rotation qui répartissent ces mêmes arcs entre circuits.
- **Distinguer comparaison stricte, égalité et troncature.** Le critère des suffixes de Q3.4 caractérise les primaires. En coupant à longueur égale on obtient une inégalité large pour les préprimaires. L’augmentation d’une lettre rend à nouveau cette comparaison stricte et explique le successeur.

Pour reprendre la question finale, reconstruire à la main le parcours de $00010111$ depuis $11$, puis le relire depuis sa première fenêtre $000$. Les deux arcs qui changent de place expliquent pourquoi l’ordre croissant des sorties exige encore un argument de fermeture pour prouver la minimalité.
