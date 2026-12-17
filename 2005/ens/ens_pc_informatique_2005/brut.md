# ENS PC — Informatique 2005 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve d’informatique du groupe I de la filière PC est commune aux ENS de Paris et de Lyon. Elle dure quatre heures, sans calculatrice. Les trois parties étudient le tri lexicographique, la construction gloutonne de cycles de De Bruijn et l’énumération des mots primaires. La dernière question relie ces deux constructions de cycles.

On écrit $uv$ pour la concaténation. Les lettres sont numérotées à partir de 1 dans les tableaux et la case 0 contient la longueur. Les appels aux primitives de listes du sujet ont un coût unitaire. On note $H=k-1$ la plus grande lettre. Entre mots, les comparaisons sont lexicographiques.

## Partie 1. Tri par paquets et ordre lexicographique

### Q1.1

#### Solution

**1. Comparaison.** La fonction renvoie le booléen qui exprime $s\le_{\mathrm{lex}}t$.

```text
fonction compare(s, t)
    pour i de 1 à min(s[0], t[0])
        si s[i] ≠ t[i] alors
            renvoyer s[i] < t[i]
    renvoyer s[0] ≤ t[0]
```

Le premier écart décide de l’ordre. Faute d’écart, les mots sont égaux ou le plus court est un préfixe de l’autre. Le coût maximal, atteint dans ces derniers cas, est **$\Theta(\min(|s|,|t|))$**.

**2. Tri des indices.** On initialise `SIG` par les indices de 1 à $n$. On trie récursivement ses deux moitiés jusqu’au cas trivial d’un singleton. Pour les fusionner, on compare leurs premiers indices restants $i$ et $j$ par `compare(tab[i], tab[j])`. On copie dans un tableau auxiliaire $i$ si le résultat est vrai, $j$ sinon, puis on avance dans la moitié choisie. On recopie le reliquat, puis le résultat dans `SIG`. Chaque extraction prend un minimum des indices restants pour l’ordre des mots. La fusion conserve tous les indices et les ordonne.

Chaque niveau coûte au plus $O(n\ell_{\max})$ et il y a $O(\log n)$ niveaux. Pour $n\ge 2$, le pire coût est **$\Theta(n\ell_{\max}\log n)$**. En effet, avec des mots identiques de longueur maximale, chaque fusion épuise sa moitié gauche au terme de comparaisons de coût maximal. Pour un seul mot, le coût est constant.

### Q1.2

#### Solution

**1. Exécution de `TriPaquets1`.** Au départ, la file contient $(1,2,3,4,5)$. Un tiret désigne une liste vide. Les éventuels paquets de rang supérieur à 2 restent vides.

| $j$ | $P[0]$ | $P[1]$ | $P[2]$ | $Q$ après réunion |
| --- | --- | --- | --- | --- |
| 3 | 1, 2, 5 | — | 3, 4 | 1, 2, 5, 3, 4 |
| 2 | 2, 4 | 1, 5, 3 | — | 2, 4, 1, 5, 3 |
| 1 | — | 2, 4, 5, 3 | 1 | 2, 4, 5, 3, 1 |

On obtient **`SIG = (2, 4, 5, 3, 1)`**, soit les mots $100,102,110,112,210$.

**2. Coût.** La préparation de $Q$ et la copie dans `SIG` coûtent $O(n)$. À chacune des $\ell$ passes, on initialise et réunit $k$ listes, puis on compte un transfert par indice lors de la répartition. Le coût total est **$O((k+n)\ell)$**.

**3. Première passe.** Les indices sont triés par dernière lettre. À lettre égale, `ajoute-fin` conserve l’ordre de lecture de la file. Le tri est **stable**.

**4. Invariant.** Après $r$ passes, $Q$ est triée de façon stable sur les $r$ dernières lettres. C’est acquis au premier passage. À la passe suivante, la réunion des paquets impose l’ordre de la lettre précédant le bloc déjà trié. Dans chaque paquet, la stabilité conserve l’ordre de ce bloc. L’invariant est donc transmis. Après traitement de la position $j$, le bloc trié est $s_i[j..\ell]$. À la fin, **`SIG` trie les mots entiers**.

**5. Sens du parcours.** La dernière répartition impose la clé prioritaire. Il faut donc terminer par la première lettre. En procédant de gauche à droite, on classerait $10$ avant $01$ au dernier passage.

### Q1.3

#### Solution

**1. Complétion.** On recode chaque lettre $a$ en $a+1$ et on complète chaque mot à droite avec des zéros jusqu’à $\ell_{\max}$. L’ordre au premier écart subsiste. Dans le cas d’un préfixe propre, le premier zéro ajouté est inférieur à toute lettre recodée. La transformation coûte $O(n\ell_{\max})$. Avec les $k+1$ paquets, le coût global est **$O((k+n)\ell_{\max})$**.

**2(a). Les trois étapes.** Pour les mots $21,0,012,101$, les deux tableaux préparatoires sont les suivants.

| $j$ | `Présent[j]` | `Longueur[j]` |
| --- | --- | --- |
| 1 | 0, 1, 2 | 2 |
| 2 | 0, 1 | 1 |
| 3 | 1, 2 | 3, 4 |

L’exécution de `TriPaquets2` commence avec $Q$ vide.

| $j$ | $Q$ après insertion en tête | $P[0]$ | $P[1]$ | $P[2]$ | $Q$ après réunion |
| --- | --- | --- | --- | --- | --- |
| 3 | 3, 4 | — | 4 | 3 | 4, 3 |
| 2 | 1, 4, 3 | 4 | 1, 3 | — | 4, 1, 3 |
| 1 | 2, 4, 1, 3 | 2, 3 | 4 | 1 | 2, 3, 4, 1 |

Ainsi **`SIG = (2, 3, 4, 1)`**, soit $0,012,101,21$.

**2(b). Lettres présentes.** On prépare $k$ listes vides `Occ[p]`. Pour chaque lettre $p$ lue en position $j$ dans un mot, on ajoute $j$ en queue de `Occ[p]`. On initialise chaque `Présent[j]` à `NIL` et chaque `Dernier[j]` à $-1$. On parcourt les listes `Occ[p]` par $p$ croissant. Pour chaque $j$ lu, si `Dernier[j]` diffère de $p$, on ajoute $p$ à la fin de `Présent[j]` et on affecte cette lettre à `Dernier[j]`. La première occurrence de chaque couple position-lettre produit donc une insertion unique, dans l’ordre voulu. Les préparations coûtent $O(k+\ell_{\max})$ et les parcours traitent $M$ occurrences, soit **$O(k+M)$** au total.

**2(c). Longueurs.** Après initialisation des $\ell_{\max}$ listes, on ajoute chaque indice $i$ à la fin de `Longueur[tab[i][0]]` dans l’ordre des indices. Le coût est **$\Theta(\ell_{\max}+n)$**, calcul préalable du maximum compris.

**2(d). Correction.** Après la passe $j$, la file contient exactement les indices des mots de longueur au moins $j$, triés suivant leur portion commençant en $j$. En effet, avant la répartition, `concat(Longueur[j], Q)` place devant les indices déjà présents ceux dont la portion à partir de $j+1$ est vide. L’ordre sur cette portion est donc respecté, y compris à la première passe où l’ancienne file est vide. Comme en Q1.2, la répartition stable étend le tri d’une lettre vers la gauche. `Présent[j]` fait réunir tous les paquets non vides dans l’ordre et les remet à vide. À la sortie de la passe 1, la file donne **la permutation cherchée**.

**2(e). Coût total.** Chaque indice $i$ passe dans un paquet exactement $|s_i|$ fois. Il y a donc $M$ transferts. Chaque entrée de `Présent` correspond à au moins une occurrence distincte, soit au plus $M$ réunions de paquets. Les frais restants sont linéaires en $k+n+\ell_{\max}$. Les mots étant non vides, $n$ et $\ell_{\max}$ sont chacun majorés par $M$. Les trois étapes coûtent ensemble **$O(k+M)$**.

## Partie 2. Cycles de De Bruijn

On pose $N=k^n$. La lecture cyclique répète le mot autant de fois que nécessaire. Un contexte est un mot de longueur $n-1$, éventuellement vide lorsque $n=1$.

### Q2.1

#### Solution

**1. Effectifs.** Les $N$ positions de départ donnent $N$ fenêtres de longueur $n$. Comme tous les mots possibles y figurent, chacun apparaît une seule fois. En fixant la première lettre, il reste $n-1$ lettres libres. **Chaque lettre apparaît $k^{n-1}$ fois** dans le cycle.

**2. Reconnaissance.** On rejette toute longueur différente de $N$ ou toute lettre hors de l’alphabet. Il suffit ensuite de vérifier que les fenêtres cycliques sont distinctes. On peut les comparer deux à deux, lettre à lettre, avec retour au début du tableau. Cela coûte **$O(nk^{2n})$ en temps et $O(1)$ en espace auxiliaire**.

Pour $k\ge 2$, on peut marquer les fenêtres dans un tableau de $N$ booléens initialement faux. Leur écriture en base $k$ sur exactement $n$ chiffres leur attribue des indices distincts entre 0 et $N-1$. On calcule le premier indice par multiplications successives par $k$ et ajouts. Si la prochaine lettre entrante est $a$, on actualise l’indice $c$ par

$$c_{\mathrm{suiv}}=k(c\bmod k^{n-1})+a.$$

Le reste efface la première lettre. On rejette dès qu’une case est déjà marquée, sinon on la marque et l’on accepte après $N$ fenêtres. À coût unitaire sur les indices, le temps est **$O(n+k^n)$** pour **$O(k^n)$ cases**. Pour $k=1$, seul le mot $0$ convient.

**3. Mot infini.** En considérant chaque entier comme une lettre, on lit la récurrence suivante. On part de $0$ et, pour $j$ croissant à partir de 1, on ajoute le bloc

$$B_j=(0\,j)(1\,j)\cdots((j-1)\,j)\,j.$$

Les premiers blocs ajoutés sont $011$, $02122$ et $0313233$. Supposons que le mot avant ajout soit un cycle d’ordre 2 sur les $j$ premières lettres. Sa paire de fermeture $(j-1)\,0$ devient la paire de jonction avec le bloc. On lit dans les groupes les paires $a\,j$ pour $a$ de 0 à $j-1$. Entre groupes, on lit les paires $j\,a$ pour $a$ de 1 à $j-1$. Les deux dernières lettres donnent $j\,j$. La nouvelle fermeture fournit $j\,0$. Toutes les paires contenant $j$ sont ainsi ajoutées exactement une fois. La longueur passe de $j^2$ à $(j+1)^2$.

Le cas initial est le cycle unaire. **Le début de longueur $k^2$ du mot infini est donc un cycle d’ordre 2 sur les $k$ premières lettres.** Comme chaque fermeture devient une paire interne à l’étape suivante, tout couple ordonné d’entiers naturels apparaît exactement une fois dans $m$.

### Q2.2

#### Solution

**1. Prolongement.** À chaque fenêtre antérieure de même contexte initial que le contexte final du mot courant, on interdit sa dernière lettre.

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

On renvoie ainsi la plus grande lettre admissible, ou l’échec si toutes sont interdites. Pour $n=1$, les contextes vides coïncident toujours. L’appel coûte $O(k+n(i-n+1))$. À partir de $0^n$, on ajoute la lettre rendue et on incrémente `s[0]` jusqu’à l’échec. En posant $D=|s|-n+1$, les appels examinent successivement de 1 à $D$ fenêtres. Le coût total est **$O(n+kD+nD^2)$**.

On peut aussi conserver, pour chacun des $K=k^{n-1}$ contextes, un compteur initialisé à $H$. À chaque appel, on renvoie le compteur du contexte courant puis on le décrémente, sauf s’il est négatif ou s’il vaut 0 au contexte nul. Dans ces deux cas, on s’arrête. En effet, les sorties sont prises en ordre décroissant, avec pour seule exception la fenêtre $0^n$ déjà inscrite. L’indice du contexte après ajout de $a$ devient $(kc+a)\bmod K$ si son indice était $c$. Cette version coûte **$O(n+K+|s|)$** en temps et $O(K)$ en espace auxiliaire, avec les mêmes conventions qu’en Q2.1.

**2(a). Contexte terminal.** À une fenêtre on associe l’arc allant de ses $n-1$ premières lettres à ses $n-1$ dernières, étiqueté par la lettre ajoutée. Les fenêtres de $s$ forment une marche sans répétition d’arc depuis $0^{n-1}$. Au contexte final $z$, les $k$ sorties $za$ sont utilisées, sinon le mot se prolongerait.

Les départs et arrivées intermédiaires se compensent. Au moins $k$ arcs arrivent donc en $z$, et il en existe seulement $k$. **Tous les mots $az$ apparaissent.** Une fin distincte du départ exigerait une arrivée supplémentaire. Par conséquent la marche est fermée et **$z=0^{n-1}$**.

**2(b). Exhaustivité.** Montrons par récurrence que toutes les fenêtres terminées par au moins $n-r$ zéros figurent dans le mot construit. L’indice $r$ va de 1 à $n$. Le rang 1 vient de 2(a).

Au rang $r<n$, prenons un contexte $x$ finissant par $n-r-1$ zéros. L’arc $x0$ figure dans la marche par hypothèse. Si $x$ est non nul, lorsque 0 a été choisi toutes les sorties plus grandes étaient déjà prises. Pour le contexte nul, la première fenêtre est imposée, mais 2(a) garantit l’utilisation de toutes ses sorties à l’arrêt. Dans les deux cas, les $k$ départs imposent $k$ arrivées puisque la marche est fermée. Tous les mots $ax$ figurent donc dans $s$, ce qui donne le rang suivant.

Au rang $n$, les $k^n$ fenêtres apparaissent une fois chacune. En comptant leurs positions de départ, on obtient

$$\boxed{|s|=k^n+n-1}.$$

Les $n-1$ zéros terminaux assurent le raccordement au début du mot. Ainsi **$s[1..k^n]\in\mathcal{DB}(n)$**.

## Partie 3. Colliers, primaires et cycles

Un collier est le minimum de sa classe de rotations. Un primaire est un collier qui n’est pas une puissance propre. Les préfixes et suffixes du sujet sont propres et non vides. On autorise le mot vide dans les écritures auxiliaires, en particulier pour un exposant nul.

### Q3.1

#### Solution

**1. Rotations.** Soit $s=u^p$ avec $p\ge 2$. Un décalage de $h$ lettres se ramène à décaler chaque copie de $u$ de $h\bmod |u|$ lettres. Si le bloc décalé est $v$, le résultat est $v^p$. **La périodicité est donc conservée.**

**2. Inventaire.** Voici tous les primaires demandés.

| Longueur | Alphabet binaire | Alphabet ternaire |
| --- | --- | --- |
| 1 | $0,1$ | $0,1,2$ |
| 2 | $01$ | $01,02,12$ |
| 3 | $001,011$ | $001,002,011,012,021,022,112,122$ |
| 4 | $0001,0011,0111$ | hors question |

En longueur 2 on garde les couples strictement croissants. En longueur 3 on exclut les constantes. Avec deux lettres $a<b$, les minima sont $aab$ et $abb$. Avec trois lettres, placer 0 en tête laisse deux ordres possibles. En longueur 4 binaire, une lettre isolée donne $0001$ ou $0111$. Deux 1 voisins sur le cercle donnent $0011$, deux 1 opposés donnent une puissance. Les constantes sont exclues.

**3. Concaténations.** Dans le premier cas, les blocs sont $0,0001,0011,01,0111,1$ dans cet ordre. On trouve

$$\boxed{0000100110101111\in\mathcal{DB}(4)}.$$

Les fenêtres lues à partir des positions successives sont

```text
0000 0001 0010 0100 1001 0011 0110 1101
1010 0101 1011 0111 1111 1110 1100 1000
```

Dans le second cas, les blocs sont $0,001,002,011,012,021,022,1,112,122,2$. On obtient

$$\boxed{000100201101202102211121222\in\mathcal{DB}(3)}.$$

Les fenêtres sont

```text
000 001 010 100 002 020 201 011 110
101 012 120 202 021 210 102 022 221
211 111 112 121 212 122 222 220 200
```

Ces listes contiennent respectivement 16 et 27 mots distincts, donc tous les mots requis.

### Q3.2

#### Solution

**1. Décalage.** Dans les écritures $s=xy$ et $s=yx$, on repère les deux copies de $y$. Pour $i$ de 1 à $n-m$, on a

$$s[i]=s[i+m].$$

Pour les deux copies de $x$, on identifie de même les lettres. Pour $i$ de $n-m+1$ à $n$, on trouve

$$s[i]=s[i+m-n].$$

C’est l’invariance par rotation de $m$ positions.

**2. Réduction au PGCD.** Les rotations qui fixent $s$ le fixent encore par composition et passage à l’inverse. Comme $m$ et $n$ conviennent, toute combinaison entière convient. Par Bézout, $d=\operatorname{pgcd}(m,n)$ convient donc aussi. Les blocs de taille $d$ sont égaux et $d$ divise $n$. Avec $z=s[1..d]$, on en déduit

$$\boxed{s=z^{n/d}}.$$

Comme $d\le m$ et $m<n$, l’exposant vaut au moins 2.

### Q3.3

#### Solution

**1. Racine non périodique.** Soit $N=|s|$. Prenons le plus petit décalage positif $e$ fixant $s$, le décalage $N$ étant admis. Le reste de la division par $e$ de tout décalage fixant $s$ fixe encore $s$. Il est donc nul. En particulier, $e$ divise $N$. Le mot $s$ est la puissance d’exposant $N/e$ du bloc $t=s[1..e]$. Une puissance propre pour $t$ fournirait un décalage positif plus petit.

Si $s=u^q$ avec $u$ non périodique, le décalage $|u|$ conserve le mot. Il est donc multiple de $e$. Le bloc initial $u$ est donc une puissance de $t$, nécessairement $t$ lui-même. **La racine et l’exposant sont uniques.**

**2. Calcul de `racine`.** Un bord d’un mot est un préfixe propre qui en est aussi un suffixe, le bord vide étant admis. On calcule en `b[i]` la longueur du plus long bord de $s[1..i]$.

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

Un bord non vide au rang $i$ prolonge d’une lettre un bord au rang précédent. Tous les bords plus courts que le plus long sont exactement les bords de celui-ci. Les replis `j ← b[j]` testent donc les possibilités par longueur décroissante, jusqu’à la première prolongeable ou à l’échec.

Avant le test de divisibilité, $d$ est le plus petit décalage positif donnant égalité sur la zone commune, puisque cette zone est un bord de longueur $N-d$. Si $d$ divise $N$, les blocs se répètent exactement et $d$ est minimal. Sinon, supposons que $s$ soit une puissance propre de racine non périodique de longueur $e$. Alors $d\le e$ et $2e\le N$. L’égalité après décalage de $d$ vaut donc sur les $e$ premières positions. Elle signifie que la racine est fixée par rotation de $d$ lettres. Sa non-périodicité force $d=e$, en contradiction avec la non-divisibilité. Le retour du mot entier est donc justifié dans ce cas.

Chaque repli diminue strictement $j$, qui augmente au plus une fois par lettre. Avec la copie finale, le coût est **$\Theta(N)$ en temps et $O(N)$ en espace**.

**3. Colliers.** Les rotations de $t^p$ sont les puissances d’exposant $p$ des rotations de $t$. L’ordre de deux telles puissances est celui de leurs premiers blocs, de même longueur. Ainsi un mot est un collier si et seulement si sa racine non périodique est primaire. La correspondance $t\mapsto t^{n/|t|}$ donne une bijection des primaires de longueur divisant $n$ sur les colliers de longueur $n$. Donc

$$\boxed{C_n=\sum_{d\mid n}L_d}.$$

**4. Taille des classes.** Un primaire de longueur $d$ a $d$ rotations distinctes, car une coïncidence impliquerait par Q3.2 une puissance propre. Le collier obtenu en le répétant a donc exactement $d$ rotations distinctes. Les classes de rotation partitionnent les mots de longueur $n$, d’où

$$\boxed{\sum_{d\mid n}dL_d=k^n}.$$

### Q3.4

#### Solution

**1. Critères.** Un primaire est minimal parmi ses rotations. L’égalité avec une rotation non triviale le rendrait périodique par Q3.2. Ainsi (i) implique (ii). Réciproquement (ii) assure la minimalité et exclut toute puissance propre, fixée par le décalage d’un bloc.

Supposons (ii) et écrivons $s=uv$ avec $u,v$ non vides. On sait que $s<vu$. Si le premier écart intervient dans le bloc $v$, il donne $s<v$. Si $v$ était préfixe de $s$, on pourrait écrire $s=vw$. De $vw<vu$ on déduirait $w<u$. Ces derniers mots ayant même longueur, on aurait $wv<uv$, ce qui contredit (ii) puisque $wv$ est une rotation de $s$. Ainsi (iii) est établie.

Enfin (iii) donne $s<v$. Comme $v$ est plus court, le premier écart existe dans $v$ et subsiste dans $vu$, d’où (ii). **Les trois propriétés sont équivalentes.**

**2(a). Produit.** Soient $u<v$ primaires. On a $uv<v$ si l’ordre entre $u$ et $v$ résulte d’une différence de lettres. Sinon $v=ut$ avec $t$ non vide. Par (iii), $v<t$, ce qui donne encore $uv<ut$, donc $uv<v$. Cela règle aussi les suffixes propres de $v$, tous supérieurs à $v$. Les suffixes propres restants sont les $wv$ où $w$ est un suffixe propre de $u$. Puisque $u<w$ par un écart dans $w$, on a $uv<wv$. Ainsi **$uv$ est primaire**.

**2(b). Existence.** On prélève successivement le plus long segment initial primaire du mot restant, en autorisant ce reste entier. Une lettre convient toujours et chaque prélèvement raccourcit le reste. Si deux facteurs consécutifs étaient strictement croissants, leur produit serait primaire par 2(a), contredisant le choix du premier. La factorisation obtenue est donc **décroissante au sens large**.

**2(c). Unicité.** Soit $v$ un suffixe de $s$ ou $s$ lui-même. Il commence par la fin non vide $w$ d’un facteur $p_i$, éventuellement ce facteur entier. Par (iii), $p_i\le w$. De plus $w\le v$ et $p_m\le p_i$. Ainsi $p_m$ est le minimum des fins non vides du mot, lui-même inclus. Ce minimum impose le dernier facteur. En le retirant et en raisonnant par récurrence sur la longueur restante, on obtient **l’unicité**.

**2(d). Premier facteur.** La construction de 2(b) et l’unicité imposent que $p_1$ soit le plus long segment initial primaire. Si $s$ n’est pas primaire, il s’agit bien d’un **préfixe propre**.

### Q3.5

#### Solution

On note $E_m(p)$ le début de longueur $m$ de la répétition infinie de $p$.

**1. Puissances.** Un primaire commençant par $H$ se réduit à la lettre $H$, car sinon un suffixe serait plus petit. Ses puissances sont préprimaires par définition. Dans les autres cas $p<H$. Par Q3.4.2(a), $pH$ est primaire. Si $p^{m-1}H$ est primaire pour $m\ge 2$, il est supérieur à son préfixe propre $p$. Le même résultat donne que $p^mH$ est primaire. Ainsi **$p^m$ est préprimaire** pour tout $m\ge 1$.

**2. Augmentation d’une lettre.** Soit $w$ un préprimaire. Pour tout décalage $h$ et toute longueur $l$ strictement positifs tels que $h+l\le |w|$, on a

$$w[1..l]\le_{\mathrm{lex}}w[h+1..h+l].$$

En effet, on tronque la comparaison d’un primaire prolongeant $w$ avec son suffixe décalé. Le cas constant maximal donne l’égalité. L’inégalité vaut aussi pour un primaire directement.

Dans la question, posons $j=|t|+1$. L’hypothèse $s<u$ impose $s[j]<a$. Pour chaque décalage $h$ de 1 à $j-1$, on applique l’inégalité précédente avec $l=j-h$. En passant à $u$, la partie gauche est inchangée et la dernière lettre de la partie droite augmente. L’inégalité devient stricte. Ainsi **$u$ est primaire** par Q3.4.1. L’argument vaut pour tout préprimaire dont on augmente une lettre avant de couper juste après celle-ci.

**3. Premier facteur.** Supposons qu’un préprimaire $w$ commence par un bloc $p$ de longueur $d$. Il ne peut être inférieur à $E_{|w|}(p)$. En effet, au premier écart éventuel $i>d$ avec cette répétition, les positions précédentes coïncident avec leurs correspondantes décalées de $d$ dès que celles-ci existent. La comparaison précédente, avec $h=d$ et $l=i-d$, impose

$$w[i]>w[i-d].$$

Prenons $w=s$ et $p=p_1$, son plus long segment initial primaire. Si cet écart existait, une puissance de $p$ assez longue serait préprimaire par 1. En y augmentant la lettre de rang $i$ jusqu’à $s[i]$ puis en coupant, on obtiendrait par 2 un segment initial primaire plus long que $p_1$. C’est impossible, donc **$s=E_{|s|}(p_1)$**.

**4. Caractérisation et unicité.** Le sens direct vient de 3. Réciproquement, si $p$ est primaire et $|p|\le |s|$, son extension est un début d’une puissance de $p$ assez longue. Les débuts non vides d’un préprimaire sont préprimaires par définition, d’où la réciproque par 1.

Tout segment initial de l’extension strictement plus long que $p$ a, après suppression des $|p|$ premières lettres, un suffixe non vide qui est aussi son préfixe propre. Ce suffixe lui est inférieur, ce qui exclut un primaire. Ainsi **$p$ est unique**, comme plus long segment initial primaire.

**5. Deux tests.** Par unicité, **$s$ est primaire si et seulement si $s=p$**. Si $|p|$ divise $|s|$, l’extension est une puissance de $p$, donc un collier. Inversement, un collier est une puissance d’un primaire par Q3.3.3. Celui-ci définit son extension et vaut donc $p$ par unicité. Ainsi **$s$ est un collier si et seulement si $|p|$ divise $|s|$**.

### Q3.6

#### Solution

**1. Successeur.** Soit $j$ la dernière position telle que $s[j]<H$. Posons

$$v=s[1..j-1]\cdot(s[j]+1).$$

Par Q3.5.2, $v$ est primaire, y compris pour $j=1$ où c’est une lettre. Son extension $t=E_n(v)$ est préprimaire et dépasse $s$ au rang $j$. Tout mot plus grand que $s$ diffère de lui au plus tard en $j$. Un écart plus tôt ou une augmentation plus forte en $j$ donne un mot supérieur à $t$. Sinon le mot commence par $v$. Parmi les préprimaires ayant ce début, Q3.5.3 montre que $t$ est minimal. **Le successeur est donc $E_n(v)$.**

**2. Pseudo-programme.** Sous l’hypothèse $s\ne H^n$, la recherche de $j$ aboutit avant la case 0.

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

La dernière boucle répète le bloc de longueur $j$. Le coût est **$\Theta(n)$** pour un nouveau tableau.

**3. Énumérations.** On émet $0^n$ puis ses successeurs jusqu’à $H^n$ inclus. Les deux extrêmes sont préprimaires et aucun élément intermédiaire de $\mathcal P(n)$ n’est sauté.

Pour la seconde énumération, on conserve la longueur $d$ du primaire définissant l’extension, initialement 1, puis égale au $j$ du dernier appel. À chaque mot visité, si $d$ divise $n$, on émet seulement ses $d$ premières lettres. Par Q3.5.5 et Q3.3.3 on parcourt ainsi les colliers et on extrait exactement une fois chaque primaire demandé.

L’ordre est conservé. Pour deux primaires $p<q$ de longueurs au plus $n$, tout premier écart de lettres subsiste après extension. Si $p$ est préfixe propre de $q$, alors $q\ge E_{|q|}(p)$ par Q3.5.3. L’égalité est impossible par Q3.5.5 puisque $q$ est primaire et plus long que $p$. L’écart strict subsiste donc à longueur $n$.

**4. Construction du cycle minimal.** Pour $k=1$, on obtient le seul cycle $0$. Pour $n=1$, on obtient les lettres dans l’ordre croissant, la plus petite permutation. Supposons désormais $k,n\ge 2$.

**Les circuits de rotation.** Reprenons les arcs de Q2.2. Depuis un contexte $x$, lire une lettre $a$ parcourt l’arc $xa$ et décale le contexte d’une place. Soit $w=p^{n/d}$ un collier de racine primaire $p$ de longueur $d$. Si l’on lit $w$ cycliquement, en partant des $n-1$ lettres qui précèdent la position choisie, $d$ pas ramènent au même contexte. Ils parcourent exactement les $d$ rotations distinctes de $w$. Ces circuits partitionnent les arcs.

**Insertion dans l’ordre décroissant.** Partons du contexte $H^{n-1}$ et de la boucle qui émet $H$. Traitons ensuite les colliers de longueur $n$ du plus grand au plus petit, en omettant $H^n$ déjà traité. À chaque insertion, le mot émis doit rester la concaténation croissante des racines traitées et commencer par le collier que l’on vient d’insérer.

Écrivons le nouveau collier $w=B a H^r$ avec $a<H$, et posons $j=|B|+1$. Le mot $B(a+1)H^r$ est un collier. En effet, $B(a+1)$ est primaire par Q3.5.2. Si ce bloc commence par $H$, il est réduit à $H$. Sinon on peut lui adjoindre des $H$ successifs en appliquant Q3.4.2(a). Le collier immédiatement supérieur à $w$ commence donc par $B$, puisque les deux bornes de cet intervalle ont ce début. Le mot déjà émis $W$ commence aussi par $B$ d’après l’invariant. À la première insertion, $w=(H-1)H^{n-1}$ et $B$ est vide.

Après lecture de $B$, on est en $H^rB$. C’est le contexte qui précède la position $j$ de $w$ lu cycliquement. Insérons ici son circuit de $d$ pas et notons $R$ les lettres émises par ce tour. Par périodicité,

$$BR=pB.$$

En effet, les deux membres sont les $|B|+d$ premières lettres de la répétition de $p$. Les $d$ dernières lettres de $w$ contiennent une lettre différente de $H$. Par conséquent $r<d$. Ainsi $|B|+d\ge n$ et $BR$ commence par $w$. En écrivant $W=BT$, le nouveau mot $BRT$ vaut donc $pW$ et vérifie l’invariant. L’insertion d’un circuit conserve le reste du parcours. Finalement, par l’ordre établi en 3, on émet exactement la concaténation $z$ demandée. Le parcours fermé utilise chaque arc une fois, d’où **$z\in\mathcal{DB}(n)$**.

**Ordre des sorties.** Fixons un contexte $x$ et deux lettres $a<b$. Montrons que **toutes les rotations de $xa$ passent avant l’arc $xb$**. Le collier de $xa$ est moindre que celui de $xb$. En effet, appliquons la rotation qui minimise $xb$ aux deux mots. Les résultats coïncident sauf en une place où $a$ précède $b$. Lorsqu’on insère le circuit du premier collier $w$, l’arc $xb$ est donc déjà présent.

Il ne peut se trouver dans le début $B$ qui précède l’insertion. Supposons en effet que cet arc émette la lettre de rang $i$ du bloc $B$. Le départ en $H^{n-1}$ donnerait $x=H^{n-i}B[1..i-1]$. Considérons la rotation $B[1..i-1]aH^{n-i}$ de $xa$. Au rang $i$, elle porte $a$ au lieu de $b$. Elle serait donc plus petite que le minimum $w$ de sa classe. C’est impossible. Tout le circuit inséré précède donc $xb$, et les insertions ultérieures conservent cet ordre.

**Minimalité.** En particulier les sorties d’un contexte sont prises par lettres croissantes. Notons

$$x_r=H^r0^{n-1-r}$$

pour $r$ de 0 à $n-1$. Juste avant les $n$ premières émissions, on rencontre successivement les contextes $x_{n-1}$ à $x_0$. En effet, chacun est alors visité pour la première fois, donc sa première sortie porte 0 et mène au contexte suivant, ou à lui-même pour $x_0$. Le mot émis commence ainsi par $0^n$. Les $n-1$ premiers arcs sont $e_r=x_r0$ par indices décroissants. Chacun va de $x_r$ vers $x_{r-1}$. Ensuite vient l’arc $0^n$.

Si un cycle plus petit existait, il commencerait aussi par $0^n$. À la première différence, les fenêtres terminées depuis la position $n$ sont communes jusqu’à la veille de cet écart. Le concurrent choisirait une lettre plus petite au même contexte. L’arc correspondant est déjà passé dans le parcours de $z$ par croissance des sorties. Comme le concurrent ne peut répéter une fenêtre, cet arc est nécessairement un des $e_r$, antérieurs à la première fenêtre linéaire. La sortie de référence en $x_r$ est donc positive.

Or $x_{r-1}H$ est une rotation de $e_r$. D’après le résultat précédent, cette sortie maximale de $x_{r-1}$ précède toute sortie positive de $x_r$. Toutes les sorties de $x_{r-1}$ sont donc déjà consommées dans la partie commune, sauf $e_{r-1}$ si $r>1$. Le même argument s’applique aux indices inférieurs puisque leurs sorties maximales précèdent à leur tour celle de $x_{r-1}$. Le concurrent est forcé de descendre jusqu’à $x_0$, où il ne reste aucune sortie. Pourtant la sortie positive écartée en $x_r$ reste à parcourir, même en comptant les fenêtres de fermeture. C’est impossible. Ainsi

$$\boxed{z=\min\nolimits_{\mathrm{lex}}\mathcal{DB}(n)}.$$

## Bilan

Le tri stable par paquets traite chaque lettre une fois après préparation des listes de positions. La construction gloutonne produit un cycle en saturant les sorties des contextes. La factorisation en primaires et le calcul du successeur donnent une autre construction. Les circuits de rotation en prouvent l’exhaustivité, et l’ordre de leurs insertions établit la minimalité lexicographique.
