# ENS MP — Informatique 2005 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

En quatre heures, sans calculatrice, le sujet fait passer d’un tri de mots à la construction du plus petit cycle de De Bruijn. Une question revient sous trois formes. Quand deux mots commencent de la même façon, quelle information permet de les départager sans reprendre toute la comparaison ?

- **Partie 1, Q1.1 à Q1.3.** On compare d’abord les mots deux à deux. Le tri par paquets exploite ensuite l’ordre déjà obtenu sur les lettres de droite. L’enjeu de Q1.3 est de payer seulement pour les lettres réellement présentes.
- **Partie 2, Q2.1 et Q2.2.** Une fenêtre de $n$ lettres devient un arc entre deux blocs de $n-1$ lettres. Ce changement de représentation explique pourquoi l’algorithme glouton ne s’arrête pas trop tôt.
- **Partie 3, Q3.1 à Q3.6.** Les rotations permettent de compter les mots. La comparaison aux suffixes donne une factorisation unique, puis une méthode d’énumération. Le dernier point de Q3.6 relie cette énumération aux cycles de la partie 2.

**Gestion du temps.** On peut consacrer environ 45 minutes à chacune des deux premières parties, puis 2 h 15 à la troisième, en gardant un quart d’heure de relecture. Les traces de Q1.2 et Q1.3, le comptage de Q2.1, les listes de Q3.1 et le décalage de Q3.2 se traitent directement à partir des définitions. En cas de blocage sur Q3.5.2, son résultat permet de poursuivre jusqu’à l’algorithme du successeur. Réserver une recherche distincte à Q3.6.4, qui réunit plusieurs preuves.

## Partie 1. Tri par paquets et ordre lexicographique

On utilise les lettres de $0$ à $k-1$. La case 0 d’un mot donne sa longueur, la case 1 sa première lettre. Les listes contiennent des entiers et chaque primitive de liste du sujet coûte une opération. Les conditions composées du pseudo-code se lisent de gauche à droite avec arrêt dès que leur valeur est connue.

**Rappel de cours.** Dans l’ordre lexicographique, abrégé en $<$ ou $\le$ pour les mots, le premier désaccord décide. Lorsque le plus court est entièrement lu sans désaccord, il précède l’autre. Ainsi $1<10$ et $10<2$. Un tri est stable si les entrées de même clé restent dans leur ordre relatif initial.

### Q1.1

> [!INDICATION]
> Que peut-on affirmer des cases déjà lues lorsque l’on s’apprête à comparer deux lettres de même indice ? Prévoir le cas où l’une des deux lettres n’existe plus.

> [!INDICATION]
> Pour calculer la permutation, choisir un tri dont le nombre de comparaisons est maîtrisé au pire. Distinguer le nombre de comparaisons du nombre de lettres examinées par comparaison.

#### Solution

**1. Comparer deux mots.** La boucle saute les lettres égales. Au début de chaque tour, les mots coïncident sur leurs $i-1$ premières positions. Il faut tester la borne avant de lire les lettres pour que le cas d’un mot préfixe de l’autre soit sans danger.

```text
fonction compare(s, t)
    i ← 1
    m ← min(s[0], t[0])
    tant que i ≤ m et s[i] = t[i]
        i ← i + 1
    si i ≤ m
        si s[i] < t[i] alors renvoyer −1
        sinon renvoyer 1
    si s[0] = t[0] alors renvoyer 0
    si s[0] < t[0] alors renvoyer −1
    renvoyer 1
```

Une différence de lettres fournit directement le signe. Sinon, on compare les longueurs, et le résultat 0 caractérise l’égalité. Sur $012$ et $0120$, la boucle s’arrête avec $i=4$. La réponse vaut $-1$ sans lecture de la case 4 du premier mot.

Pour $c$ lettres communes en tête, il faut $c$ tests réussis et au plus un test de lettres infructueux. Le coût est $\Theta(1+c)$, donc **$\Theta(\min(|s|,|t|))$ au pire**.

**2. Trier les indices.** On écrit les indices de 1 à $n$ dans `SIG`. Pour trier un intervalle d’au moins deux cases, on le coupe en deux intervalles équilibrés, on les trie récursivement, puis on les fusionne. Un intervalle d’une case est déjà trié.

Pendant la fusion, on ne lit dans chaque moitié que le premier indice non encore pris. Pour deux tels indices $i,j$, on évalue `compare(tab[i], tab[j])`. Si le résultat est négatif ou nul, on déplace $i$ dans le tableau auxiliaire, sinon on y déplace $j$. Comme les deux moitiés sont ordonnées, c’est bien le plus petit des mots restants qui est retenu. Dès qu’une moitié est vide, on recopie le reste de l’autre. On reporte enfin le résultat dans le segment de `SIG`. Chaque indice a été repris exactement une fois.

Les fusions d’un même niveau traitent en tout au plus $n$ indices. Les tailles sont divisées par deux à l’arrondi près, d’où $O(\log n)$ niveaux. Pour $n\ge 2$, le pire cas coûte

$$
\boxed{T=\Theta(n\ell_{\max}\log n)}.
$$

La borne est atteinte avec $n$ mots identiques de longueur $\ell_{\max}$. Chaque comparaison lit le mot entier, et dans chaque fusion on doit vider au moins la plus petite moitié. Pour $n=1$, une seule affectation suffit.

> [!METHODE]
> Pour obtenir une borne précise au pire, chercher une même entrée qui rende simultanément coûteuses les nombreuses comparaisons du tri. Déplacer les indices évite aussi de recopier les lettres à chaque fusion.

### Q1.2

> [!INDICATION]
> Tracer une ligne par position de lettre. Dans chaque paquet, inscrire les indices dans l’ordre où ils sortent de $Q$.

> [!INDICATION]
> Supposer que les fins de mots sont déjà triées. Que reste-t-il de cet ordre dans un paquet quand on ajoute une lettre à gauche ?

#### Solution

**1. Lecture de `TriPaquets1`.** Les cinq mots en entrée sont $210,100,112,102,110$ dans cet ordre. Pour la première passe, les lettres finales sont $0,0,2,2,0$. La file $Q$ vaut initialement $(1,2,3,4,5)$. Chaque ligne donne les paquets juste avant leur réunion, puis la nouvelle file. Les paquets de rang supérieur à 2 sont toujours vides.

| $j$ | $P[0]$ | $P[1]$ | $P[2]$ | $Q$ en fin de passe |
| --- | --- | --- | --- | --- |
| 3 | $(1,2,5)$ | $\varnothing$ | $(3,4)$ | $(1,2,5,3,4)$ |
| 2 | $(2,4)$ | $(1,5,3)$ | $\varnothing$ | $(2,4,1,5,3)$ |
| 1 | $\varnothing$ | $(2,4,5,3)$ | $(1)$ | $(2,4,5,3,1)$ |

À la passe centrale, l’indice 5 arrive avant l’indice 3, car la file reçue est celle de la ligne précédente. Avec leur même lettre centrale, ils restent dans cet ordre. On lit finalement

$$
\boxed{\mathrm{SIG}=(2,4,5,3,1)}.
$$

La vérification sur les mots donne bien $100,102,110,112,210$.

**2. Coût.** Il faut créer la file puis transférer son contenu final vers `SIG`, pour un coût $O(n)$. Une passe fait un parcours des $k$ paquets pour les initialiser, un parcours des $n$ indices pour les distribuer et un parcours des $k$ paquets pour les concaténer. L’énoncé compte chaque appel à `concat` pour une opération. Les $\ell$ passes donnent **$O((k+n)\ell)$**.

**3. Première passe.** Chaque paquet contient exactement les indices d’une même dernière lettre. En les réunissant par lettre croissante, on obtient les indices triés selon cette lettre. La primitive `ajoute-fin` assure la stabilité, même si tous les mots tombent dans le même paquet.

**4. Invariant et conclusion.** Distinguons le numéro de la passe $r$, qui augmente, et la position $j$, qui diminue. Ils sont liés par

$$
j=\ell-r+1.
$$

Après la passe $r$, la file contient tous les indices triés de façon stable sur les blocs $s_i[j..\ell]$. Le point 3 l’établit pour une lettre. Si l’invariant est vrai sur les $r$ dernières lettres, la nouvelle passe sépare deux situations.

- Deux indices dans des paquets différents sont rangés par la lettre ajoutée à gauche, ce qui décide de l’ordre des nouveaux blocs.
- Deux indices dans le même paquet sont rangés par les $r$ lettres déjà traitées, grâce à la stabilité. L’égalité complète laisse leur ordre inchangé.

Cela donne l’invariant pour $r+1$. À la dernière passe, il porte sur les mots entiers. **La permutation est correcte.**

**5. De droite à gauche.** La dernière passe détermine la clé prioritaire car elle rassemble globalement les indices. Il faut donc qu’elle traite la lettre la plus à gauche. Par exemple, sur $01$ et $10$, une première passe sur la lettre de gauche donnerait le bon ordre, puis la passe sur la lettre de droite remettrait $10$ en tête.

> [!PIEGE]
> Insérer les indices en tête des paquets inverse les ex æquo à chaque passe. L’invariant échoue alors même si les paquets sont bien réunis en ordre croissant.

### Q1.3

> [!INDICATION]
> Comparer $0$ à $00$ avant de choisir le symbole qui sert à remplir les cases manquantes. Quelle place ce symbole doit-il avoir dans l’alphabet ?

> [!INDICATION]
> Pour préparer `Présent` sans examiner toute la grille des lettres et des positions, écrire un couple par occurrence. Regrouper ces couples par lettre, puis les relire dans le bon ordre.

> [!INDICATION]
> Pour la preuve de `TriPaquets2`, décrire la clé de tri d’un mot qui vient d’entrer dans la file, juste avant la distribution. Pour le coût, suivre un indice fixé du premier au dernier passage.

#### Solution

**1. Réduction à longueur fixe.** Il faut conserver une différence déjà visible entre lettres et placer un préfixe propre avant tout mot qui le prolonge. On remplace donc chaque lettre $a$ par $a+1$ et on remplit les cases manquantes à droite avec 0. Les deux anciennes lettres $0$ et $1$ ont désormais pour codes 1 et 2. Par exemple, sur trois positions, le couple $(0,012)$ devient $(100,123)$.

Au premier écart entre deux lettres réelles, le décalage commun conserve l’ordre. Au premier écart entre une case ajoutée et une lettre réelle, la case ajoutée est plus petite. On peut appliquer `TriPaquets1` avec $k+1$ paquets. Remplir les tableaux coûte $O(n\ell_{\max})$, et le coût total est **$O((k+n)\ell_{\max})$**.

**2(a). Préparations et trace.** Le quadruplet des mots dans l’ordre d’entrée est $(21,0,012,101)$. Pour `Présent` on lit les colonnes, en ne gardant qu’une fois chaque lettre. Pour `Longueur` on lit les tailles dans les cases 0 des tableaux.

| $j$ | `Présent[j]` | `Longueur[j]` |
| --- | --- | --- |
| 1 | $(0,1,2)$ | $(2)$ |
| 2 | $(0,1)$ | $(1)$ |
| 3 | $(1,2)$ | $(3,4)$ |

La première ligne traitée est celle de $j=3$. À chaque nouvelle passe, on place les indices de `Longueur[j]` devant la file issue de la passe précédente.

| $j$ | $Q$ avant distribution | $P[0]$ | $P[1]$ | $P[2]$ | $Q$ reconstituée |
| --- | --- | --- | --- | --- | --- |
| 3 | $(3,4)$ | $\varnothing$ | $(4)$ | $(3)$ | $(4,3)$ |
| 2 | $(1,4,3)$ | $(4)$ | $(1,3)$ | $\varnothing$ | $(4,1,3)$ |
| 1 | $(2,4,1,3)$ | $(2,3)$ | $(4)$ | $(1)$ | $(2,3,4,1)$ |

Le mot $0$ entre seulement à la dernière passe. Il rejoint le paquet de $012$ devant celui-ci. On obtient

$$
\boxed{\mathrm{SIG}=(2,3,4,1)}
$$

et donc les mots $0,012,101,21$.

**2(b). Construire `Présent`.** Un tableau à $k$ lignes et $\ell_{\max}$ colonnes parcouru intégralement serait trop coûteux si peu de lettres apparaissaient par colonne. On constitue plutôt une liste de positions pour chaque lettre.

```text
pour a de 0 à k−1
    Positions[a] ← NIL
pour i de 1 à n
    pour j de 1 à tab[i][0]
        ajoute-fin(Positions[tab[i][j]], j)
pour j de 1 à ℓmax
    Présent[j] ← NIL
    Dernier[j] ← −1
pour a de 0 à k−1
    tant que Positions[a] ≠ NIL
        j ← tête(Positions[a])
        Positions[a] ← queue(Positions[a])
        si Dernier[j] ≠ a
            ajoute-fin(Présent[j], a)
            Dernier[j] ← a
```

Dans l’exemple, `Positions[0]` contient $(1,1,2)$. Le deuxième 1 est ignoré à la relecture. Même si les deux occurrences étaient séparées dans cette liste, `Dernier[1]` resterait égal à 0 tant que l’on traite cette lettre. Chaque couple lettre-position est donc inscrit exactement une fois et par lettre croissante.

Les initialisations coûtent $O(k+\ell_{\max})$. On range et on relit $M$ positions. Comme le mot le plus long contribue à lui seul $\ell_{\max}$ lettres, le tout coûte **$O(k+M)$**.

**2(c). Construire `Longueur`.** Un premier parcours des cases 0 fournit la longueur maximale. On initialise les $\ell_{\max}$ listes puis, pour chaque indice $i$ croissant, on fait `ajoute-fin(Longueur[tab[i][0]], i)`. Le coût est **$\Theta(n+\ell_{\max})$**.

**2(d). Pourquoi les nouveaux mots entrent-ils en tête ?** Après la passe $j$, on veut que $Q$ contienne exactement les indices des mots de longueur au moins $j$. Ils doivent être triés sur la partie commençant en $j$, et les paquets doivent être vides.

Avant la toute première passe, aucun mot ne dépasse $\ell_{\max}$ et la file est vide. Ensuite, à l’entrée de la passe $j$, les mots déjà présents sont triés sur la partie commençant en $j+1$. Les mots de longueur $j$ ont une partie vide à cet endroit. Placer leurs indices en tête étend donc le tri sur les parties commençant en $j+1$ à tous les mots actifs.

On distribue alors suivant la lettre en position $j$. Comme en Q1.2, la distribution stable conserve le tri sur les lettres suivantes. `Présent[j]` fait réunir précisément les paquets occupés, en ordre croissant. On remet chacun à vide, donc l’invariant est prêt pour le tour suivant. En fin de passe 1, tous les mots sont actifs et triés sur leur totalité. **`SIG` convient.**

**2(e). Somme des coûts.** Soit $n_j$ le nombre de mots actifs à la passe $j$. Un mot de longueur $d$ intervient aux passes $d,d-1,\ldots,1$. En comptant les distributions par mot, on obtient

$$
\sum_j n_j=M.
$$

Chaque paquet occupé consomme au moins un indice de la passe. Il y a donc au plus $n_j$ entrées à lire dans `Présent[j]`. Les paquets sont initialisés tous ensemble une seule fois, pour $O(k)$. Les préparations sont en $O(k+M)$, et la restitution des $n$ indices en $O(n)$. Les mots étant non vides, $n\le M$, d’où

$$
\boxed{T=O(k+M)}.
$$

> [!METHODE]
> Pour voir le gain, prendre un mot de longueur $n$ et $n-1$ mots d’une lettre. Le remplissage à longueur fixe crée $n^2$ cases de lettres alors que les mots n’en contiennent que $2n-1$. Le deuxième tri traite les mots courts à la seule passe qui les concerne.

## Partie 2. Cycles de De Bruijn

Le paramètre $n$ désigne maintenant la longueur d’une fenêtre. On suppose $k,n\ge 1$. Une fenêtre est un bloc de $n$ lettres consécutives. Dans un cycle, on prolonge le mot en le répétant autant que nécessaire. Pour $n=1$, le bloc de $n-1$ lettres est vide.

**Rappel de cours.** Chaque position d’un mot cyclique détermine une fenêtre, même si celle-ci passe par la jonction. Une application entre deux ensembles finis de même cardinal est bijective dès qu’elle est injective ou surjective. Ici, on associe à chaque position de départ la fenêtre qui y commence.

### Q2.1

> [!INDICATION]
> Compter les fenêtres qui commencent par une lettre fixée. Comparer le nombre de positions du cycle au nombre de fenêtres exigées.

> [!INDICATION]
> Pour accélérer la vérification, chercher une façon de numéroter les fenêtres sans ambiguïté. Deux fenêtres successives partagent presque toutes leurs lettres.

> [!INDICATION]
> Dans le mot infini, séparer les blocs terminés par deux copies d’une nouvelle lettre. Suivre le couple qui, avant l’ajout d’un bloc, se lisait à cheval sur la fin et le début.

#### Solution

**1. Fréquence d’une lettre.** Un mot de $\mathcal{DB}(n)$ a $k^n$ positions. Chacune des $k^n$ fenêtres possibles doit apparaître. Par égalité des effectifs, elle apparaît exactement une fois. Fixons une lettre $a$. Après elle, il reste $n-1$ positions à remplir librement pour former une fenêtre de première lettre $a$. Le nombre d’occurrences de $a$ est donc

$$
\boxed{N_a=k^{n-1}}.
$$

Par exemple, dans le cycle binaire $0011$ d’ordre 2, les fenêtres commençant par 1 sont $11$ et $10$. La deuxième utilise la première lettre du mot.

**2. Vérifier un candidat.** Commençons par tester la longueur $N=k^n$ et l’appartenance des lettres à l’alphabet. Le comptage précédent permet ensuite de se ramener à un test d’absence de doublon.

**Avec très peu de mémoire**, on choisit deux positions de départ distinctes et on compare les fenêtres lettre par lettre, en revenant au début après la position $N$. On rejette dès que les $n$ lettres coïncident. Si toutes les paires sont différentes, on accepte. Il y a moins de $N^2$ paires et au plus $n$ comparaisons pour chaque paire. Le coût est **$O(nk^{2n})$ en temps et $O(1)$ en mémoire auxiliaire**.

**Avec une table de présence**, on traite le cas $k=1$ en acceptant le seul mot $0$. Pour $k\ge 2$, chaque fenêtre de taille fixée a un code unique sur $n$ chiffres en base $k$, zéros initiaux compris. On part de 0 et on multiplie par $k$ avant d’ajouter chaque nouveau chiffre. Les codes vont de 0 à $N-1$. On crée donc $N$ cases booléennes initialisées à faux.

Calculer le code à nouveau pour chaque fenêtre coûterait $O(nN)$. Notons $c$ le code courant et $a$ la nouvelle lettre. Prendre le reste modulo $k^{n-1}$ conserve les $n-1$ derniers chiffres. Il reste à décaler ces chiffres et à mettre $a$ à droite.

$$
c'=k(c\bmod k^{n-1})+a.
$$

Voici la boucle complète après contrôle de l’entrée. Le tableau de présence est indexé à partir de 0, les lettres du mot à partir de 1.

```text
B ← k puissance (n−1)
vu[0..N−1] ← faux
c ← 0
pour i de 1 à n
    c ← k*c + s[i]
pour i de 1 à N
    si vu[c] alors renvoyer faux
    vu[c] ← vrai
    a ← s[1 + ((i+n−1) modulo N)]
    c ← k*(c modulo B) + a
renvoyer vrai
```

Sur $0011$, on obtient les codes $0,1,3,2$, soit quatre cases distinctes. Les puissances de $k$ se calculent en $O(n)$ multiplications. En comptant les opérations sur les indices de tableau à coût unitaire, le calcul prend **$O(n+k^n)$ en temps et $O(k^n)$ en espace auxiliaire**. Le test est alors linéaire en la taille du mot pour $k\ge 2$.

**3. Construction récurrente de $m$.** Isolons les premières étapes.

| Dernière lettre introduite | Bloc ajouté | Taille cumulée | Fermeture |
| --- | --- | --- | --- |
| 0 | $0$ | 1 | $00$ |
| 1 | $011$ | 4 | $10$ |
| 2 | $02122$ | 9 | $20$ |
| 3 | $0313233$ | 16 | $30$ |

On part de $B_0=0$. Pour $j\ge 1$, le bloc $B_j$ énumère successivement les couples $(a,j)$. La première lettre $a$ croît de 0 à $j-1$. Le bloc s’achève par une dernière lettre $j$. Un entier désigne une seule lettre, même au-delà de 9.

Montrons que le préfixe terminé par $B_{j-1}$ est un cycle d’ordre 2 sur les $j$ premières lettres. Pour $j=1$, la lecture cyclique de $0$ fournit $00$. Pour passer de $j$ à $j+1$, les couples intérieurs de l’ancien mot restent présents. Sa fermeture $(j-1,0)$ se lit désormais à la jonction avec $B_j$, puisque celui-ci commence par 0. Les nouveaux couples se répartissent ainsi.

- Les couples écrits explicitement donnent $(a,j)$ pour $0\le a<j$.
- Le passage d’un couple au suivant donne $(j,a)$ pour $1\le a<j$.
- La lettre finale donne $(j,j)$, puis la fermeture cyclique donne $(j,0)$.

Ce sont exactement les $2j+1$ couples contenant la nouvelle lettre, chacun une fois. C’est aussi la longueur du bloc ajouté. La somme des $k$ premiers nombres impairs vaut $k^2$. On conclut que **le préfixe de $m$ de longueur $k^2$ est un cycle de De Bruijn d’ordre 2 sur les $k$ premières lettres**.

Tout couple d’entiers naturels finit par apparaître à l’intérieur d’un préfixe, puisque chaque fermeture devient intérieure à l’étape suivante. Une répétition serait visible dans un préfixe assez long. Ainsi **chaque couple apparaît exactement une fois** dans le mot infini.

> [!PIEGE]
> Pour $k=3$, on lit le préfixe $001102122$. Le couple $20$ est absent de sa lecture linéaire. Il intervient dans la lecture cyclique puis devient visible dès l’ajout du premier 0 du bloc suivant.

### Q2.2

> [!INDICATION]
> Deux fenêtres de même taille se recouvrent sur $n-1$ lettres lorsqu’on avance d’une place. Pour déterminer les lettres interdites, regarder les anciennes occurrences du bloc qui termine le mot courant.

> [!INDICATION]
> Dessiner un sommet par bloc de $n-1$ lettres. Au point d’arrêt, comparer les nombres d’arrivées et de départs. Que se passerait-il si le sommet final différait du sommet initial ?

> [!INDICATION]
> Pour passer d’un nombre de zéros terminaux au suivant, chercher ce que révèle le choix de la plus petite lettre. Examiner séparément la toute première fenêtre.

#### Solution

**1. Que doit mémoriser `suivant` ?** À l’étape $i$, l’ajout d’une lettre crée une seule fenêtre nouvelle. Elle se compose du contexte final de $n-1$ lettres suivi de cette lettre. On parcourt toutes les anciennes fenêtres. Lorsque les $n-1$ premières lettres d’une fenêtre coïncident avec ce contexte, sa dernière lettre devient interdite.

```text
fonction suivant(s, n, k)
    i ← s[0]
    pour a de 0 à k−1
        interdit[a] ← faux
    pour b de 1 à i−n+1
        h ← 0
        tant que h < n−1 et s[b+h] = s[i−n+2+h]
            h ← h+1
        si h = n−1
            interdit[s[b+n−1]] ← vrai
    pour a de k−1 à 0 par pas de −1
        si non interdit[a] alors renvoyer a
    renvoyer ÉCHEC
```

Dans la comparaison, `h` compte les lettres déjà reconnues. Le début du contexte final est $i-n+2$. Le dernier départ d’une ancienne fenêtre est $i-n+1$. Si $n=1$, le test `h < n−1` échoue immédiatement, et chaque lettre déjà écrite est interdite.

Le programme principal initialise les cases 1 à $n$ à 0, et la case 0 à $n$. Il ajoute la lettre rendue, incrémente la longueur et recommence jusqu’à `ÉCHEC`. Le balayage final décroissant réalise exactement le choix imposé. On ne peut ajouter indéfiniment des fenêtres distinctes, car il n’y en a que $k^n$ possibles.

**Coût sans mémoire des appels précédents.** À longueur $i$, on examine $i-n+1$ fenêtres de $n$ lettres. On fait aussi deux parcours d’au plus $k$ cases. Si $D=|s|-n+1$, on effectue $D-1$ ajouts et un appel final en échec. On écrit aussi les $n$ zéros initiaux. En sommant les nombres de fenêtres examinées, de 1 à $D$, on obtient

$$
T=O\left(n+kD+n\frac{D(D+1)}{2}\right).
$$

On trouve donc **$O(n+kD+nD^2)$**, en particulier $O(k|s|+n|s|^2)$.

**Accélération pour le mot complet.** Pour chaque contexte rencontré, la suite des lettres choisies après l’initialisation est décroissante sans saut. Il suffit d’un tableau de $k^{n-1}$ compteurs, tous initialisés à $k-1$. À chaque visite, on rend la valeur courante puis on la décrémente. Une valeur négative signale l’épuisement. Au contexte tout nul, il faut aussi refuser la valeur 0, car la fenêtre $0^n$ a été écrite au départ.

Supposons $n\ge 2$ et $k\ge 2$. Si $c$ code le contexte, la lettre $a$ mène au nouveau code

$$
c'=k(c\bmod k^{n-2})+a.
$$

À coût unitaire sur les indices, le calcul complet prend **$O(n+k^{n-1}+|s|)$** et utilise $O(k^{n-1})$ cases en plus de la sortie. Pour $n=1$, on garde un seul compteur, celui du contexte vide. Pour $k=1$, on s’arrête dès les $n$ zéros initiaux.

**2(a). Pourquoi revenir au contexte initial ?** Prenons les contextes comme sommets d’un graphe orienté. À une fenêtre $xa$ on associe l’arc issu de $x$ et aboutissant au bloc de ses $n-1$ dernières lettres. En faisant varier la lettre, on obtient $k$ sorties $xa$ et autant d’entrées $ax$ par contexte. Les fenêtres successives forment un parcours sans répétition d’arc.

Dans le cas binaire d’ordre 3, on part de $000$ et on obtient le mot linéaire $0001110100$. Les lignes suivantes donnent le parcours, puis les fenêtres dans le même ordre.

```text
00 → 00 → 01 → 11 → 11 → 10 → 01 → 10 → 00
   000  001  011  111  110  101  010  100
```

Une arrivée en un sommet intérieur est suivie d’un départ. Si l’on termine en un sommet $z$ différent de celui du départ, il y a donc une arrivée de plus qu’il n’y a de départs en $z$. Or l’arrêt signifie que ses $k$ sorties ont été prises. Il faudrait $k+1$ entrées distinctes, ce qui est impossible.

Le parcours est donc fermé. Il compte autant d’entrées que de sorties en tout sommet, y compris en $z$. Ses $k$ entrées en $z$ sont **toutes les fenêtres $az$** et l’on a

$$
\boxed{z=0^{n-1}}.
$$

**2(b). De la fermeture à l’exhaustivité.** Si la fenêtre $x0$ figure dans $s$ et que $x$ n’est pas le contexte initial, la lettre 0 n’a pu être choisie qu’après toutes les lettres plus grandes. Les $k$ sorties ont donc été utilisées. Pour le contexte initial, cette conclusion vient de 2(a). Puisque le parcours est fermé, les $k$ entrées de $x$ sont également utilisées. On dispose de l’implication suivante en mots. **Dès que $x0$ est présent, tous les $ax$ sont présents.**

Montrons par récurrence que tous les mots terminés par au moins $n-r$ zéros figurent parmi les fenêtres.

- Au rang $r=1$, c’est précisément la conclusion de 2(a).
- Au rang suivant, avec $r<n$, prenons un mot $ax$ terminé par $n-r-1$ zéros. Le bloc $x$ contient tous ces zéros, donc $x0$ se termine par au moins $n-r$ zéros. L’hypothèse donne $x0$ et l’implication donne $ax$.

Au rang $n$, tous les mots sont couverts et chaque fenêtre n’a été rencontrée qu’une fois. Comme un mot linéaire de longueur $|s|$ offre $|s|-n+1$ départs, on trouve

$$
\boxed{|s|=k^n+n-1}.
$$

Les $n-1$ dernières lettres sont les zéros que l’on retrouvera au début en revenant cycliquement sur les $k^n$ premières lettres. On peut les supprimer du mot linéaire, d’où

$$
\boxed{s[1..k^n]\in\mathcal{DB}(n)}.
$$

> [!METHODE]
> Une marche fermée sans répétition d’arc peut laisser tout un ensemble d’arcs inutilisés. La fermeture sert à égaler les entrées et les sorties. C’est la règle de choix de la lettre qui permet ensuite de propager l’exhaustivité à tous les contextes.

## Partie 3. Colliers, primaires et cycles

**Rappel de cours.** Pour une coupure $s=uv$, la rotation correspondante est $vu$. Un collier est le plus petit mot de sa classe de rotations. Un primaire, aussi appelé mot de Lyndon, est un collier qui n’est pas une puissance propre. Par exemple, $0101$ est un collier périodique. Le mot $10$ est non périodique mais sa rotation $01$ le précède. Cette rotation est primaire. On note $H=k-1$ la plus grande lettre.

Les préfixes et suffixes de l’énoncé sont propres et non vides. Pour inclure le mot entier, on parlera explicitement de « début » ou de « fin » du mot. Dans une décomposition, un bloc de taille nulle désigne le mot vide.

### Q3.1

> [!INDICATION]
> Sur un cercle, couper une puissance au milieu d’une copie du motif. À quelle position relative commenceront les blocs suivants de même taille ?

> [!INDICATION]
> Grouper les petits mots par rotations. Dans chaque classe, retenir le plus petit, puis vérifier qu’il ne s’agit pas d’une puissance propre. Pour la concaténation, refaire un tri commun à toutes les longueurs admissibles.

#### Solution

**1. Tourner une puissance.** Écrivons $s=u^p$ avec $p\ge 2$. Décaler d’une copie entière de $u$ ne change rien. Pour un décalage $m$, on peut donc se limiter au reste de la division de $m$ par $|u|$. Écrivons $u=ab$ où $|a|$ est ce reste, éventuellement nul. La lecture à partir de cette coupure fournit successivement $p$ copies de $ba$. On obtient **une puissance de même exposant**, et la périodicité est conservée.

**2. Énumération.** En longueur 1, toutes les lettres conviennent. En longueur 2, on exclut les deux lettres identiques et on prend les autres en ordre croissant. En longueur 3, toute puissance propre est constante. Pour deux lettres $a<b$, on obtient les représentants $aab$ et $abb$. S’il y a trois lettres différentes, on place la plus petite en tête et on permute les deux autres.

En longueur 4 binaire, il suffit de compter les 1. Les mots constants sont périodiques. Avec un seul 1, on le repousse à la fin du mot. Avec trois 1, on place le seul 0 au début. Avec deux 1, ils sont ou bien voisins sur le cercle, ou bien opposés. Dans ce dernier cas on obtient une puissance de longueur de bloc 2. Dans le premier, le minimum commence par les deux zéros.

| Longueur | $k=2$ | $k=3$ |
| --- | --- | --- |
| 1 | $0,1$ | $0,1,2$ |
| 2 | $01$ | $01,02,12$ |
| 3 | $001,011$ | $001,002,011,012,021,022,112,122$ |
| 4 | $0001,0011,0111$ | Hors de la plage demandée |

**3. Expériences de concaténation.** Pour $n=4$, les diviseurs sont 1, 2 et 4. Le mot $0011$ vient avant $01$ car la deuxième lettre décide. On donne les morceaux, leur concaténation, puis les fenêtres de quatre lettres lues dans l’ordre des départs.

```text
0 | 0001 | 0011 | 01 | 0111 | 1
0000100110101111

0000 0001 0010 0100 1001 0011 0110 1101
1010 0101 1011 0111 1111 1110 1100 1000
```

Il y a bien 16 fenêtres différentes. Les trois dernières nécessitent un retour au début du mot. **La concaténation est un cycle binaire d’ordre 4.**

Pour $n=3$, on écarte tous les primaires de longueur 2. La lettre $1$ précède $112$ et suit tous les mots qui commencent par 0.

```text
0 | 001 | 002 | 011 | 012 | 021 | 022 | 1 | 112 | 122 | 2
000100201101202102211121222

000 001 010 100 002 020 201 011 110
101 012 120 202 021 210 102 022 221
211 111 112 121 212 122 222 220 200
```

Cette fois les 27 fenêtres sont distinctes. **La concaténation est un cycle ternaire d’ordre 3.** La dernière question établira le phénomène pour toutes les valeurs de $n$ et de $k$.

> [!PIEGE]
> Le tableau est organisé par longueur pour vérifier l’exhaustivité des listes. Concaténer ses lignes dans cet ordre ferait notamment apparaître la lettre $1$ bien trop tôt dans le cas binaire.

### Q3.2

> [!INDICATION]
> Comparer les deux écritures de $s$ en repérant d’abord le bloc $y$, puis le bloc $x$. Distinguer les indices qui passent par la jonction.

> [!INDICATION]
> Composer des rotations qui fixent le mot donne une nouvelle rotation qui le fixe. Quelle identité arithmétique permet de produire le décalage demandé ?

#### Solution

**1. Décalage.** Posons $n=|s|$ et $m=|x|$. Dans $s=yx$, les $n-m$ premières lettres constituent $y$. Dans $s=xy$, ce bloc commence en $m+1$. Pour $1\le i\le n-m$, on obtient

$$
s[i]=s[i+m].
$$

La fin de $yx$ est le bloc $x$ qui commence $xy$. Pour $n-m+1\le i\le n$, cela donne

$$
s[i]=s[i+m-n].
$$

**2. Puissance.** La première égalité s’applique lorsqu’ajouter $m$ ne fait pas franchir la dernière case. La seconde retranche un tour de $n$ positions. Ensemble, elles disent que la rotation de décalage $m$ fixe $s$, de même que ses puissances entières, car elle est inversible. Ainsi tout décalage $jm$ convient, même pour un entier $j$ négatif.

La rotation de décalage $n$ est l’identité. Par Bézout, $d=\operatorname{pgcd}(m,n)$ est une combinaison linéaire entière de ces décalages, donc la rotation de décalage $d$ fixe $s$. Les blocs consécutifs de longueur $d$ sont identiques et $d$ divise $n$. En prenant $z=s[1..d]$, on obtient

$$
\boxed{s=z^{n/d}}.
$$

Comme $d\le m<n$, l’exposant est au moins 2.

Pour $m=4$ et $n=6$, les positions visitées à partir de la première sont successivement $1,5,3,1$. Depuis la deuxième, on obtient $2,6,4,2$. Toutes les lettres de rang impair sont donc égales, de même que celles de rang pair. Le mot est la répétition de ses deux premières lettres.

> [!METHODE]
> Si deux rotations de décalages distincts modulo la longueur donnent le même mot, les composer avec l’inverse de l’une d’elles fournit un décalage non trivial qui fixe le mot. Q3.2 montre alors que le mot est périodique.

### Q3.3

> [!INDICATION]
> Inclure un tour complet dans les décalages autorisés. Examiner le plus petit décalage positif qui fixe le mot et le reste d’une division euclidienne par ce décalage.

> [!INDICATION]
> Pour chercher une répétition, étudier la partie où le mot se superpose à lui-même après un décalage. Quel est le lien entre la longueur du recouvrement et le décalage ? Vérifier ensuite que le motif remplit exactement le mot.

> [!INDICATION]
> Distinguer le comptage des représentants de celui des mots qu’ils représentent. Combien de rotations différentes une puissance d’un primaire fournit-elle ?

#### Solution

**1. Racine non périodique.** Notons $N=|s|$ et $r$ le plus petit décalage positif qui fixe $s$ par rotation. Il existe puisque $N$ convient. La différence de deux décalages qui fixent $s$ le fixe encore. En divisant chacun de ces décalages par $r$, le reste fixe donc $s$ et doit être nul. En particulier $r$ divise $N$.

Ainsi $s$ est la puissance de son bloc initial $t$ de longueur $r$. Ce bloc est non périodique, sinon un décalage positif plus petit fixerait $s$. Considérons une autre écriture $s=u^q$ à base non périodique. La rotation de décalage $|u|$ fixe $s$, donc ce décalage est multiple de $r$. Le bloc $u$ est alors une puissance de $t$, nécessairement d’exposant 1. **La racine $t$ et l’exposant $N/r$ sont uniques.**

**2. Calcul linéaire de la racine.** Un *bord* d’un mot est un préfixe propre qui est aussi suffixe. On autorise ici le bord vide. Par exemple, $01010$ admet $0$ et $010$ pour bords non vides. Écrivons `bord[i]` pour la longueur du plus long bord des $i$ premières lettres de $s$.

**Calcul de la table.** Imaginons que l’on passe du début de longueur $i-1$ à celui de longueur $i$. En supprimant la dernière lettre d’un bord non vide du nouveau mot, on obtient un bord de l’ancien mot. Inversement, un ancien bord de longueur $j$ se prolonge exactement lorsque $s[j+1]=s[i]$.

On essaie d’abord le bord le plus long. S’il échoue, tout autre bord plus court est un bord de celui-ci, car celui-ci se trouve aux deux extrémités du mot. Réciproquement, chaque bord de celui-ci est bien un bord du mot. On peut donc passer directement de $j$ à `bord[j]`. À $j=0$, il reste à vérifier la première lettre.

```text
fonction racine(s)
    N ← s[0]
    bord[1] ← 0
    j ← 0
    pour i de 2 à N
        tant que j > 0 et s[j+1] ≠ s[i]
            j ← bord[j]
        si s[j+1] = s[i] alors j ← j+1
        bord[i] ← j
    d ← N − bord[N]
    si N modulo d ≠ 0 alors d ← N
    t[0] ← d
    pour i de 1 à d
        t[i] ← s[i]
    renvoyer t
```

**Pourquoi le test de divisibilité suffit-il ?** Avant la ligne `si N modulo d ≠ 0`, on a

$$
d=N-\mathrm{bord}[N].
$$

Une coïncidence de $s$ avec lui-même décalé de $d$ sur les $N-d$ positions communes est exactement un bord de cette longueur. Le décalage $d$ est donc le plus petit qui fonctionne sur la zone commune. Le décalage circulaire minimal $r$ de la question 1 fonctionne sur cette zone, donc $d\le r$.

- Si $d$ divise $N$, on retrouve des blocs identiques de longueur $d$ jusqu’au bout. La rotation de décalage $d$ fixe alors $s$. Par minimalité de $r$, on a $r=d$.
- Si $d$ ne divise pas $N$, supposons qu’il existe une racine plus courte que le mot. Sa longueur $r$ vérifie $2r\le N$, car elle se répète au moins deux fois. Comme $d\le r$, on peut comparer les $r$ premières lettres à celles qui sont $d$ positions plus loin. Toutes sont égales deux à deux. Le second bloc lu est la rotation de décalage $d$ de la racine, à cheval sur ses deux premières copies. La racine est donc fixée par cette rotation, et il en va de même pour $s$. Il faudrait $d=r$, en contradiction avec la non-divisibilité. La seule possibilité est $r=N$.

Deux exemples permettent de suivre la dernière décision.

| Mot | Table des longueurs de bords | Décalage sur la zone commune | Racine rendue |
| --- | --- | --- | --- |
| $010010$ | $(0,0,1,1,2,3)$ | 3 | $010$ |
| $01010$ | $(0,0,1,2,3)$ | 2 | $01010$ |

**Coût.** La variable $j$ augmente au plus une fois par lettre lue, et de 1 seulement. Chaque retour via `bord[j]` la diminue d’au moins 1. Sur toute l’exécution, le nombre de retours ne peut donc dépasser le nombre d’augmentations. La boucle extérieure et la copie finale portent sur au plus $N$ cases. On a **$\Theta(N)$ en temps et $O(N)$ en mémoire**.

> [!PIEGE]
> Le décalage 2 de $01010$ convient sur le recouvrement. La lecture circulaire révèle deux zéros consécutifs à la jonction. Il n’y a aucune décomposition en copies entières de $01$.

**3. Compter les colliers.** Par Q3.1, si l’on tourne $t^p$, on obtient la puissance d’une rotation de $t$. Toute rotation de $t$ intervient ainsi. Entre deux blocs distincts de même longueur, le premier écart se lit dans le premier bloc, même si l’on décide de les répéter.

Si un collier avait une racine non périodique $t$ admettant une rotation plus petite, la puissance de cette rotation serait plus petite que le collier. La racine est donc primaire. Réciproquement, prenons un primaire $t$ de longueur $d$ divisant $n$. En le répétant, on obtient le collier $t^{n/d}$. La première question garantit qu’on ne compte aucun collier deux fois.

$$
\boxed{C_n=\sum_{d\mid n}L_d}
$$

**4. Compter tous les mots.** Un primaire de longueur $d$ a exactement $d$ rotations distinctes. Deux rotations égales mèneraient en effet à un décalage non trivial fixant ce primaire, exclu par Q3.2. Les puissances de longueur $n$ des $d$ rotations sont distinctes dès le premier bloc. Un collier de racine de longueur $d$ représente donc $d$ mots. Les classes partitionnent les $k^n$ mots de longueur $n$.

$$
\boxed{\sum_{d\mid n}dL_d=k^n}
$$

Pour les mots binaires de longueur 4, les listes de Q3.1 donnent 2 primaires de longueur 1, un de longueur 2 et 3 de longueur 4. Cela fait six colliers. Les tailles des classes donnent bien $2+2+12$ mots, soit 16.

> [!METHODE]
> Pour décider du poids à mettre dans une somme, écrire une classe entière. Par exemple, le collier $0101$ n’a que deux représentants distincts sous rotation, $0101$ et $1010$. Son poids pour compter les mots est donc la longueur de sa racine.

### Q3.4

> [!INDICATION]
> Commencer par rapprocher la définition d’un primaire de Q3.2. Pour comparer ensuite $uv$ à $v$, traiter à part le cas où toute la comparaison s’épuise sur les lettres de $v$.

> [!INDICATION]
> Pour étudier un produit de deux primaires, classer ses suffixes selon que leur première lettre est dans le premier ou le second facteur.

> [!INDICATION]
> Partir de la décomposition en lettres et chercher quels facteurs voisins on peut réunir. Pour l’unicité, se demander comment retrouver le dernier facteur en examinant seulement les fins du mot.

#### Solution

**1. Trois descriptions d’un primaire.** Le cas d’une lettre est immédiat, puisqu’il n’y a alors ni suffixe propre ni rotation non triviale. Pour un mot plus long, fixons une coupure $s=uv$ avec $u,v$ non vides.

**De (i) à (ii) et retour.** Si $s$ est primaire, sa minimalité parmi ses rotations donne $uv\le vu$. Une égalité rendrait $s$ périodique d’après Q3.2. L’inégalité est donc stricte à chaque coupure. Réciproquement, ces inégalités donnent bien un collier. Une puissance propre, en coupant après la première copie de sa base, donnerait une égalité. Le collier est donc primaire.

**De (ii) à (iii).** Si le premier désaccord avec la rotation $vu$ survient dans $v$, on a $s<v$. Le seul autre cas possible est que le mot $s$ commence par $v$. Il s’écrirait alors $s=vw$. Comme $vw<vu$, la suppression du même préfixe donne $w<u$.

Les mots $w$ et $u$ ont la même longueur. Leur premier écart subsiste quand on leur ajoute $v$ à droite, ce qui donne $wv<uv$. Or $wv$ est une rotation de $s$ obtenue en coupant l’écriture $vw$. Elle est strictement plus petite que $s$, en contradiction avec (ii).

**De (iii) à (ii).** Le mot $s$ est plus petit que $v$, qui précède lui-même $vu$ comme préfixe propre. Donc $s<vu$. On dispose désormais du **critère des suffixes**. Un mot est primaire exactement lorsqu’il précède strictement chacun de ses suffixes propres.

> [!PIEGE]
> On peut supprimer un même début dans une comparaison lexicographique. En revanche, ajouter une même fin peut changer l’ordre quand l’un des mots est préfixe de l’autre. Par exemple, $0<00$ mais $01>001$. L’égalité des longueurs de $w$ et $u$ écarte ce risque ici.

**2(a). Concaténer deux primaires $u<v$.** On commence par établir $uv<v$.

- Si $u$ et $v$ diffèrent sur leurs positions communes, le premier écart suffit.
- Sinon $u$ est préfixe propre de $v$. Écrivons $v=ut$. Le suffixe $t$ de ce primaire vérifie $v<t$. En plaçant $u$ à gauche, il vient $uv<ut$, donc $uv<v$.

Un suffixe de $uv$ commençant dans $v$ est ce mot ou l’un de ses suffixes, donc il est au moins égal à $v$. Les suffixes propres commençant dans le premier bloc s’écrivent $wv$ où $w$ est un suffixe propre de $u$. On sait que $u<w$. Puisque $w$ est plus court, le premier désaccord survient avant son épuisement, donc $uv<wv$. Le critère s’applique et **$uv$ est primaire**.

**2(b). Construire une factorisation.** Chaque lettre est un primaire. Dans la décomposition initiale en lettres, on réunit deux voisins chaque fois qu’ils sont en ordre strictement croissant. Leur produit est primaire par 2(a). Le nombre de facteurs diminue de 1 à chaque réunion, donc le procédé termine. Lorsqu’il n’y a plus de montée stricte, les facteurs sont en ordre décroissant au sens large.

Voici une exécution possible sur $1010010010$. On peut effectuer sur une ligne plusieurs réunions disjointes.

```text
1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0
1 | 01    | 0 | 01    | 0 | 01    | 0
1 | 01    | 001       | 001       | 0
```

Les deux facteurs $001$ restent séparés. Leur produit serait périodique.

**2(c). Retrouver le dernier facteur.** Soit une factorisation admissible $s=p_1\cdots p_m$. Considérons l’ensemble constitué du mot entier et de ses suffixes propres. Un de ses éléments $v$ commence dans un certain facteur $p_i$. Appelons $w$ la fin de $p_i$ qui commence à cet endroit.

- Le critère des suffixes donne $p_i\le w$, avec égalité si l’on commence à la première lettre du facteur.
- Puisque $v$ commence par $w$, on a $w\le v$.
- L’ordre des facteurs donne $p_m\le p_i$.

Ainsi $p_m\le v$ pour chaque $v$. Le mot $p_m$ appartient lui-même à l’ensemble considéré. **Le minimum détermine le dernier facteur**. On le supprime, puis on recommence sur le mot restant. Les facteurs de toute décomposition admissible sont imposés de droite à gauche. La factorisation est unique.

Dans l’exemple, le minimum est d’abord $0$. Après suppression de cette dernière lettre, c’est $001$. Inclure le mot entier dans la recherche est essentiel s’il ne reste qu’un seul facteur.

**2(d). Retrouver le premier facteur.** Si $s$ n’est pas primaire, $p_1$ en est un préfixe propre. Prolongeons $p_1$ jusqu’à un début $v$ de $s$ strictement plus long. Ce début s’arrête dans un facteur $p_i$ avec $i\ge 2$. La partie $b$ de ce facteur déjà lue est un suffixe propre non vide de $v$.

Cette partie $b$ est au plus égale à $p_i$, lui-même au plus égal à $p_1$. Or $p_1$ est strictement inférieur à $v$ comme préfixe propre. Donc $b<v$, ce qui empêche $v$ d’être primaire. **Le premier facteur est le plus long préfixe primaire de $s$.**

> [!METHODE]
> Pour prouver l’unicité, il suffit souvent de reconnaître un des facteurs par une propriété du mot seul. Ici, le dernier facteur se retrouve par un minimum lexicographique et le premier par une longueur maximale.

### Q3.5

> [!INDICATION]
> Pour obtenir un préfixe propre, chercher une lettre à placer après des copies du primaire. Examiner séparément le primaire qui commence par la lettre maximale.

> [!INDICATION]
> Dans la question 2, écrire le primaire de départ sous la forme $tbR$. Pour un suffixe du nouveau mot, retrouver le suffixe de l’ancien primaire qui commence au même endroit. Jusqu’où les comparaisons coïncident-elles ?

> [!INDICATION]
> Pour la question 3, superposer le préprimaire et une copie décalée de la longueur du premier facteur. S’il y avait un premier écart avec la répétition de ce facteur, quel serait son sens ? Revenir à la question 2.

#### Solution

**1. Les puissances d’un primaire.** On doit construire un primaire *plus long* que $p^m$, sauf dans le cas de la répétition de la lettre maximale. Un primaire commençant par $H$ est nécessairement la lettre $H$. Une lettre plus petite ailleurs fournirait un suffixe plus petit, et un mot constant de longueur supérieure à 1 serait périodique. Pour $p=H$, le mot $p^m$ est préprimaire par définition.

Dans les autres cas, $p[1]<H$. Les primaires $p$ et $H$ sont dans l’ordre strictement croissant, donc $pH$ est primaire par Q3.4.2(a). Comme $p$ est préfixe propre de $pH$, on peut lui adjoindre encore une copie de $p$ à gauche par la même propriété. À chaque étape, le nouveau mot commence par $p$ et le dépasse strictement. Cette récurrence donne un primaire $p^mH$ pour tout $m\ge 1$. Donc **$p^m$ est préprimaire**.

**2. Augmenter une lettre et couper.** Posons $s=tbR$, où $b$ est la lettre qui suit le préfixe propre $t$. La fin $R$ peut être vide. L’hypothèse $s<ta$ impose $b<a$. En effet, en cas d’égalité des lettres, $ta$ serait un début de $s$ et ne pourrait être plus grand que $s$.

Posons $u=ta$. Tout suffixe propre de $u$ a la forme $ca$. Ici $c$ est une fin de $t$ de longueur strictement moindre, éventuellement vide. À la même position dans $s$ commence le suffixe $cbR$. La comparaison de $s$ avec $cbR$ est strictement favorable à $s$, puisqu’il est primaire. Deux cas se présentent.

- Un désaccord se produit dans $c$. Les deux lettres comparées sont inchangées quand on passe à $u$ et à $ca$. Il donne donc $u<ca$.
- Les $|c|$ lettres coïncident. À la position suivante, la comparaison de $s$ avec son suffixe interdit que $s[|c|+1]$ soit plus grande que $b$. Comme $|c|<|t|$, la lettre de gauche est toujours dans $t$. À droite, le remplacement de $b$ par $a$ donne maintenant une inégalité stricte dans le sens voulu.

On obtient $u<ca$ pour tout suffixe propre, donc **$u$ est primaire**. Par exemple, à partir de $s=00101$, on peut garder $t=001$ et remplacer le 0 suivant par 1. On obtient $0011$. Ce nouveau mot précède bien $011$, $11$ et $1$.

**3. Lire un préprimaire par répétition.** Un préprimaire $w$ de longueur $N$ vérifie pour chaque décalage $0<h<N$ la comparaison

$$
w[1..N-h]\le w[h+1..N].
$$

En effet, si un primaire commence par $w$ et le prolonge, il précède son suffixe commençant en $h+1$. On garde seulement les $N-h$ premières lettres de chaque côté. Le premier écart est conservé ou disparaît, d’où l’inégalité large. Pour $w=H^N$, on a toujours l’égalité.

Prenons le premier facteur $p=p_1$ de $s$ et posons $d=|p|$. C’est le plus long début primaire de $s$ d’après Q3.4.2(d), en incluant $s$ lui-même s’il est primaire. Supposons que $s$ s’écarte de la répétition de $p$ pour la première fois en position $i$. Cette position vient après $d$. Les comparaisons entre cases distantes de $d$ donnent donc des égalités jusqu’à la comparaison des positions $i-d$ et $i$. L’inégalité sur les deux blocs décalés impose alors

$$
s[i-d]<s[i].
$$

Cette augmentation est impossible si $p=H$. Sinon, choisissons $m$ tel que $md\ge i$. Le primaire $p^mH$ de la question 1 a le même début que $s$ sur $i-1$ lettres. À la position $i$, il porte la lettre $s[i-d]$. En la remplaçant par la lettre plus grande $s[i]$ puis en coupant, on obtient le primaire $s[1..i]$ par la question 2. Il est plus long que $p$, contradiction. **Le mot $s$ est donc la $|s|$-extension de $p_1$.**

**4. Réciproque et unicité.** La question 3 fournit un primaire convenable pour chaque préprimaire. Inversement, choisissons un primaire $p$ et une longueur $N\ge |p|$. Soit $s$ le début de longueur $N$ de la répétition de $p$. Pour $p=H$, le mot $s$ est constant égal à $H$ et convient. Sinon on répète $p$ suffisamment de fois pour que $p^mH$ prolonge strictement $s$. La question 1 donne un primaire dont $s$ est préfixe.

Montrons qu’un tel $p$ est imposé. Dans n’importe quel début de $s$ plus long que $p$, supprimons la première copie de $p$. La partie qui reste est non vide. Par construction de l’extension, elle est à la fois suffixe propre et préfixe propre de ce début. Elle le précède donc strictement, ce qui l’empêche d’être primaire. Ainsi **$p$ est l’unique plus long début primaire de $s$**.

**5. Reconnaître les deux cas particuliers.** Si $s$ est primaire, on peut le prendre lui-même pour engendrer son extension. Par unicité, **$s$ est primaire exactement lorsque $p=s$**. Si la longueur du bloc divise celle de $s$, sa répétition donne une puissance entière d’un primaire, donc un collier. Inversement, tout collier est une puissance de primaire par Q3.3.3. Ce primaire engendre l’extension, donc c’est $p$ par unicité. Ainsi **$s$ est un collier exactement lorsque $|p|$ divise $|s|$**.

Le primaire $001$ permet de distinguer ces situations.

| Extension | Préprimaire | Collier | Primaire |
| --- | --- | --- | --- |
| $001$ | Oui | Oui | Oui |
| $00100$ | Oui | Non | Non |
| $001001$ | Oui | Oui | Non |

> [!PIEGE]
> Pour $00100$, la rotation $00001$ est plus petite. Le bloc générateur $001$ est primaire mais sa dernière copie est incomplète. La fonction `racine` de Q3.3, qui cherche une puissance entière, rendrait ici le mot entier.

### Q3.6

> [!INDICATION]
> Pour obtenir le mot suivant, conserver le plus long début possible. Une fois la première différence imposée, utiliser la comparaison des blocs décalés de Q3.5 pour contraindre les lettres suivantes.

> [!INDICATION]
> Garder la trace de la position où la lettre a été augmentée. Pour prouver que l’ordre des mots émis est le bon, comparer $pq$ et $qp$ pour deux primaires distincts, puis échanger des blocs voisins dans un produit de puissances.

> [!INDICATION]
> Pour le dernier point, revenir au graphe de Q2.2. Quel circuit obtient-on en faisant tourner un collier ? Chercher un contexte commun qui permette d’insérer un circuit dans un autre. Pour la minimalité, surveiller les fenêtres qui passent par la jonction du cycle.

#### Solution

**1. Trouver le successeur.** Soit $j$ la dernière position de $s$ contenant une lettre différente de $H$. On cherche à conserver le début de longueur $j-1$. La plus petite augmentation de la lettre suivante conduit au mot

$$
v=s[1..j-1]\cdot(s[j]+1).
$$

Si $j=1$, le début conservé est vide et $v$ est une lettre, donc un primaire. Sinon, par définition du préprimaire et puisque $s\ne H^n$, il existe un primaire commençant par $s$ et le prolongeant. Le mot $v$ dépasse ce primaire au rang $j$. Il est donc primaire par Q3.5.2.

Soit $t$ la $n$-extension de $v$. Elle appartient à $\mathcal P(n)$ d’après Q3.5.4 et dépasse $s$ au rang $j$. Il faut encore vérifier qu’on ne peut placer aucun préprimaire entre $s$ et $t$.

Prenons $u\in\mathcal P(n)$ avec $s<u$. Toutes les lettres de $s$ après $j$ sont maximales. Le premier désaccord est donc au plus tard en $j$.

- S’il survient avant $j$, alors $t<u$, puisque le candidat y coïncide encore avec $s$.
- S’il survient en $j$ avec une lettre plus grande que $v[j]$, on a de nouveau $t<u$.
- Dans le dernier cas, $u$ commence par $v$. Supposons que $u$ s’écarte de $t$ pour la première fois en $i>j$. Jusque-là $u$ reproduisait les lettres de $v$ avec décalage $j$. Au premier écart entre les blocs décalés de $j$, on compare donc $u[i-j]$ à $u[i]$. Par Q3.5.3, la seconde lettre est strictement plus grande. Or la première est précisément $t[i]$. On a alors $t<u$. En l’absence d’écart, $u=t$.

Ainsi **le successeur est la $n$-extension du début que l’on vient d’augmenter**. Par exemple, sur l’alphabet binaire, le mot $0011$ donne le début $01$ puis le successeur $0101$. Le candidat $0100$ échoue à la comparaison avec son bloc décalé de deux lettres.

**2. Calcul de `successeur`.** L’hypothèse sur l’entrée garantit que l’on trouvera une lettre à augmenter avant de lire la case 0. La répétition se fait de gauche à droite, car chaque case à copier a déjà été écrite.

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

La recherche du rang $j$ et le remplissage du tableau prennent **$\Theta(n)$ en temps**, avec un nombre constant de variables en plus du tableau de sortie.

**3. Deux énumérations.** Pour la première, on part de $0^n$ et l’on émet le mot courant. S’il vaut $H^n$, on a fini. Sinon on passe au successeur et l’on recommence. Les deux extrémités sont des puissances de lettres, donc des préprimaires. Le successeur étant immédiat dans cet ensemble fini, on les énumère tous dans l’ordre.

Pour la deuxième, on peut récupérer en même temps que le successeur la position $j$ qu’il a utilisée. C’est la longueur du primaire associé au mot produit, par l’unicité de Q3.5.4. Il suffit donc d’adapter la dernière ligne de `successeur` pour renvoyer également $j$. Dans le pseudo-code ci-dessous, cette variante s’appelle `successeur_avec_indice`.

```text
s[0] ← n
pour i de 1 à n
    s[i] ← 0
d ← 1
répéter
    si n modulo d = 0
        émettre les lettres s[1..d] comme un mot
    si s est formé de n lettres maximales alors terminer
    (s, d) ← successeur_avec_indice(s, k)
```

Le test de divisibilité est exactement le critère de Q3.5.5 pour retenir les colliers de longueur $n$. Par Q3.3.3, chacun correspond à un unique primaire de longueur divisant $n$, et chacun de ces primaires est obtenu. Lorsque $k=1$, on émet une fois la lettre 0 puis on termine.

**Ordre de sortie.** Comparer des puissances peut sembler délicat lorsqu’un des mots est préfixe de l’autre. Pour deux primaires $p<q$, on sait que $pq$ est primaire d’après Q3.4.2(a). En comparant ce mot à sa rotation, on obtient

$$
pq<qp.
$$

Posons $P=p^{n/|p|}$ et $Q=q^{n/|q|}$ pour deux longueurs divisant $n$. Dans le produit $PQ$, déplaçons chaque bloc $q$ vers la gauche par échanges successifs avec les blocs $p$. Chaque échange conserve la longueur du morceau déplacé et l’augmente strictement dans l’ordre lexicographique. On aboutit à $QP$, donc $PQ<QP$. Les deux premiers blocs $P,Q$ ayant longueur $n$, il vient $P<Q$. L’ordre des colliers parcourus est ainsi **l’ordre lexicographique des primaires émis**.

Pour $k=2$ et $n=4$, on retrouve les six morceaux de Q3.1.

| Préprimaire | Longueur $d$ | Mot émis |
| --- | --- | --- |
| $0000$ | 1 | $0$ |
| $0001$ | 4 | $0001$ |
| $0010$ | 3 | — |
| $0011$ | 4 | $0011$ |
| $0101$ | 2 | $01$ |
| $0110$ | 3 | — |
| $0111$ | 4 | $0111$ |
| $1111$ | 1 | $1$ |

**4. Pourquoi la concaténation est-elle le plus petit cycle ?** Appelons $z$ le mot émis par la seconde énumération. Sa longueur est la somme de Q3.3.4, donc $k^n$. Il reste à contrôler les fenêtres qui chevauchent les morceaux, puis à comparer $z$ aux autres cycles. Pour $k=1$, le seul primaire et le seul cycle sont $0$. Pour $n=1$, on obtient les lettres dans l’ordre croissant, ce qui donne bien la plus petite permutation. Supposons $n,k\ge 2$.

**Étape A. Construire un circuit par collier.** Dans le graphe de Q2.2, on nomme un arc par sa fenêtre $xa$ et on lui fait émettre sa dernière lettre $a$. Après cette émission, le contexte courant est la fin de longueur $n-1$ de $xa$. Si le parcours est fermé, les arcs sont donc exactement les fenêtres cycliques du mot émis.

Pour un collier $w=p^{n/d}$ où $p$ est primaire de longueur $d$, lisons ses lettres sur un cercle. Émettons la lettre de rang $i$ depuis le contexte des $n-1$ lettres qui la précèdent. L’arc parcouru est la rotation de $w$ se terminant en $i$. Les $d$ émissions consécutives parcourent toutes les rotations distinctes. Au bout de ces $d$ lettres on a retrouvé le contexte initial. Par exemple, le collier $0101$ donne le circuit

```text
010 → 101 → 010
   0101  1010
```

Les circuits des colliers se répartissent tous les arcs, chacun exactement une fois. Pour en faire un seul parcours, on peut insérer un circuit à un sommet d’un autre circuit, puisque le détour revient exactement au sommet de départ.

**Étape B. Organiser les insertions.** Pour $w\ne H^n$, appelons $j(w)$ la dernière position portant une lettre inférieure à $H$. Écrivons $j=j(w)$. Pour construire le père de $w$, on augmente la lettre en $j$ de 1 et on laisse toutes les lettres suivantes à $H$.

Vérifions que le père est un collier. Par Q3.3 et Q3.5, $w$ est une puissance d’un primaire, donc un préprimaire. Le point 1 montre que le début jusqu’à la lettre augmentée est primaire. S’il commence par $H$, c’est la lettre $H$ seule, et le père est $H^n$. Sinon ce début est plus petit que la lettre $H$. On peut alors y ajouter autant de lettres $H$ à droite que nécessaire en gardant un primaire par Q3.4.2(a). Le père est donc bien un collier.

Chaque collier, sauf $H^n$, a un père unique strictement supérieur. Comme l’ensemble est fini, toutes les chaînes de pères aboutissent à $H^n$, racine de l’arbre. Reprenons le cas binaire d’ordre 4. L’indice écrit sur la flèche est la position modifiée entre l’enfant et le père.

```text
0000 ─4→ 0001 ─3→ 0011 ─2→ 0111 ─1→ 1111
                           ↑
                           3
                          0101
```

Le fils $0011$ de $0111$ doit passer avant le fils $0101$, car la lettre diminuée est plus à gauche. Pour voir comment réaliser ce choix dans le graphe, observons que l’enfant $w$ et son père diffèrent en une seule position $j$. Au moment d’émettre cette lettre, les deux circuits ont le même contexte

$$
X_w=H^{n-j}w[1..j-1].
$$

On commence le circuit de $w$ à cette position $j$. On prend par convention $j(H^n)=1$, ce qui fait partir le parcours total du sommet $H^{n-1}$. **Juste avant d’émettre la lettre du père en position $h$, on parcourt entièrement le sous-arbre du fils de rang $h$**, s’il existe, à partir du contexte commun. Puis on émet la lettre du père. Pour un rang donné, le fils éventuel est unique, car il faut diminuer la lettre de 1.

Il faut vérifier que les $d$ émissions d’un circuit suffisent pour rencontrer tous les rangs de ses enfants. Si $w\ne H^n$, un tel rang $h$ vérifie $h\ge j(w)$. En effet, toutes les lettres qui suivent ce rang sont maximales. Or les $d$ dernières lettres de $w$ contiennent au moins une lettre non maximale. On a donc

$$
n-j(w)+1\le d.
$$

En commençant en $j(w)$, on rencontre ainsi toutes les positions jusqu’à $n$ inclus, avant de revenir au début du mot. Les enfants sont visités dans l’ordre des rangs croissants. À la racine, seul le rang 1 est possible. Diminuer une lettre plus loin dans $H^n$ donnerait un mot dont la rotation commençant par la lettre diminuée serait plus petite. L’unique enfant est $(H-1)H^{n-1}$.

Chaque sous-parcours revient à son point de départ, donc le parcours de la racine est fermé. Il visite une fois chaque circuit de l’arbre et, par conséquent, **exactement une fois chaque arc du graphe**.

**Étape C. Identifier les lettres émises.** L’insertion a pu interrompre en plein milieu le mot associé à un collier. Il faut démontrer que le mot final est bien $z$.

Regardons d’abord l’ordre des sous-arbres. Au-dessous d’un enfant de rang $h$, on ne modifie plus aucune position strictement antérieure à $h$, puisque les rangs ne décroissent pas quand on descend. En $h$, la lettre a diminué et ne peut que rester égale ou diminuer encore. Ainsi tous les descendants de cet enfant précèdent ceux d’un enfant de rang supérieur. Ils précèdent aussi le père. L’ordre lexicographique des colliers s’obtient donc en traitant les sous-arbres des enfants par rang croissant, puis le père lui-même.

Pour chaque collier $w$, introduisons trois mots.

- $B_w$ est le début de $w$ situé strictement avant $j(w)$, éventuellement vide.
- $E_w$ est la suite réelle des émissions dans le parcours du sous-arbre de $w$.
- $Z_w$ est la concaténation des primaires de ce sous-arbre en ordre lexicographique.

Le lien qui permet de déplacer la coupure du circuit est

$$
\boxed{B_w E_w=Z_w B_w}.
$$

Prenons $w=0001$. On commence au rang 3, donc $B_w=00$. Le circuit propre émet $0100$. Juste avant son 1, on insère la boucle de $0000$ qui émet 0. On a donc $E_w=00100$, alors que les deux primaires à écrire sont $0$ et $0001$. L’identité s’observe en déplaçant les deux zéros de tête.

$$
00\cdot 00100=00001\cdot 00.
$$

Prouvons l’identité par récurrence. Plaçons les $d$ émissions propres à $w$ après $B_w$. Le mot obtenu commence comme la répétition de $p$ et a pour longueur $|B_w|+d$. Il vaut donc $pB_w$. C’est la démonstration pour une feuille.

Lorsqu’on arrive au premier enfant $c$ de rang $h$, on dispose à gauche de son émission du début $w[1..h-1]$. C’est justement $B_c$. Par hypothèse de récurrence, on remplace $B_cE_c$ par $Z_cB_c$. La concaténation de l’enfant passe à gauche et le début nécessaire pour poursuivre la lecture de $w$ reste disponible. Au prochain enfant, le même raisonnement s’applique à droite des blocs $Z_c$ déjà placés. Après la dernière insertion, il reste les concaténations des enfants dans l’ordre, puis $pB_w$. C’est bien $Z_wB_w$.

À la racine, $B_w$ est vide. L’ordre des primaires étant celui de leurs colliers par le point 3, on a démontré que le mot réellement émis est $z$. Le parcours fermé de l’étape B prouve alors

$$
\boxed{z\in\mathcal{DB}(n)}.
$$

**Étape D. Dans quel ordre quitte-t-on un sommet ?** Fixons un sommet $x$ et deux lettres $a<b$. Notons $U,V$ les colliers respectifs des fenêtres $xa$ et $xb$. Appliquons à $xa$ la rotation qui donne $V$ à partir de $xb$. On obtient un mot strictement plus petit que $V$, puisque seule la lettre $b$ est remplacée par $a$. En prenant le minimum des rotations de $xa$, on a donc $U<V$.

Si aucun des deux colliers ne descend de l’autre, les deux sous-arbres sont disjoints. Celui de $U$ est parcouru en premier et l’arc $xa$ précède $xb$. Sinon $V$ est un ancêtre de $U$, puisque les pères sont plus grands. Soit $h$ le rang de l’enfant de $V$ qui conduit à $U$.

Si l’arc $xb$ passait avant l’entrée dans cet enfant, la lettre $b$ serait émise à un rang $i<h$. En effet, tous les enfants sont traités avant le retour en position 1, et l’insertion au rang $h$ précède l’émission du père en $h$. Or $U$ et $V$ ont les mêmes $h-1$ premières lettres. Remplaçons dans $V$ la lettre de rang $i$ par $a$. On obtiendrait une rotation de $xa$ strictement plus petite que $U$. C’est impossible.

Ainsi, **depuis le départ en $H^{n-1}$, le parcours utilise à chaque sommet les lettres de sortie dans l’ordre croissant**. Il prend à chaque pas la plus petite lettre encore disponible à ce sommet.

**Étape E. Comparer tous les cycles, quelle que soit leur coupure.** Un mot concurrent pourrait avoir un autre contexte avant sa première lettre. Il faut donc tenir compte des arcs du début du parcours quand on change le départ.

Pour $0\le r<n$, posons

$$
x_r=H^r0^{n-1-r}.
$$

Les sommets $x_{n-1},x_{n-2},\ldots,x_0$ sont distincts. Partant de $x_{n-1}$, le parcours prend en chacun la lettre 0 lors de son premier passage. Le mot $z$ commence donc par $0^n$.

Pour $1\le r<n$, l’arc $x_{r-1}H$ est une rotation du collier $0^{n-r}H^r$. Son père est $0^{n-r-1}1H^r$. L’enfant s’insère juste avant l’émission de la lettre 1 de ce père en position $n-r$, c’est-à-dire avant l’arc $x_r1$. Par l’ordre des sorties établi à l’étape D, on en déduit la propriété suivante.

**La dernière sortie de $x_{r-1}$ intervient avant la première sortie positive de $x_r$.**

Reprenons l’exemple binaire d’ordre 4 en partant de $111$. Les trois premières fenêtres sont $1110$, $1100$ et $1000$. Si l’on commence en $000$, elles passent à la fin. Imaginons qu’à la place de $1001$ on essaie de prendre $1000$ pour gagner une lettre plus petite. On arriverait en $000$ après avoir déjà utilisé les deux fenêtres $0000$ et $0001$. Il serait impossible de continuer.

Supposons maintenant qu’un cycle $z'$ soit strictement plus petit que $z$. Il commence nécessairement aussi par $0^n$. Comparons les deux mots prolongés $z0^{n-1}$ et $z'0^{n-1}$. Leurs $n-1$ premières lettres forment le même contexte initial $x_0$. Les émissions commencent donc à la position $n$. Chaque lecture doit fournir exactement $k^n$ arcs distincts avant de se terminer.

Au premier écart, $z'$ choisit une lettre plus petite que $z$ à partir du même contexte. Dans le parcours initial de $z$ depuis $H^{n-1}$, cette sortie a donc déjà été prise. Elle ne peut avoir été prise dans la partie commune à partir de la position $n$, car $z'$ répéterait alors un arc. Elle appartient donc aux $n-1$ premières sorties du parcours initial. C’est un arc $x_r0$ avec $r\ge 1$.

Comme $z$ prend à cet instant une sortie positive de $x_r$, toutes les sorties positives de $x_{r-1}$ ont déjà été utilisées. Par la propriété précédente, il en va de même pour celles de tous les sommets de la chaîne jusqu’à $x_0$. Elles ont toutes été prises dans la partie commune, les $n-1$ premières émissions étant nulles. Le concurrent arrive en $x_{r-1}$ et ne peut continuer que par des zéros. Après au plus $r-1$ émissions supplémentaires, il est bloqué en $x_0$, car même la boucle $0^n$ a été utilisée.

Or le premier écart est dans les $k^n$ lettres du mot. Il reste donc encore au moins $n-1$ émissions à faire, en comptant le retour cyclique, et $r-1<n-1$. Cette contradiction établit pour tout autre cycle $z'$ la conclusion demandée.

$$
\boxed{z\le_{\mathrm{lex}}z'}
$$

> [!METHODE]
> Pour prouver qu’une construction gloutonne donne le minimum, placer les deux parcours au premier désaccord. Ici il faut d’abord s’assurer qu’ils utilisent le même contexte initial. Les arcs repoussés à la fin par cette opération expliquent pourquoi un choix localement plus petit conduirait à une impasse.

## Bilan

**Trier sans recommencer les comparaisons.** En Q1.2, la dernière clé traitée devient prioritaire. La stabilité conserve tout le travail déjà fait sur les autres clés. En Q1.3, compter les passages par mot, puis par lettre présente, permet de raisonner sur la taille réelle des données.

**Prouver qu’une construction a tout parcouru.** En Q2.2, distinguer les trois arguments. L’absence de répétition assure la terminaison, le bilan des entrées et des sorties assure la fermeture, et la préférence pour les grandes lettres assure l’exhaustivité. La preuve finale réemploie les mêmes sommets et les mêmes arcs avec un autre ordre de visite.

**Savoir quelle répétition on cherche.** La racine de Q3.3 engendre un nombre entier de copies. Le primaire de Q3.5 peut n’engendrer qu’une dernière copie incomplète. Le test de divisibilité de Q3.6 transforme cette distinction en critère d’énumération.

**Pour reprendre la dernière preuve**, refaire le cas binaire d’ordre 4 en dessinant les six circuits de rotations. Retrouver le contexte où s’insère le circuit de $0101$, puis déplacer le départ de $111$ à $000$. Ces deux opérations expliquent respectivement l’ordre de concaténation des primaires et le rôle des trois fenêtres de fermeture.
