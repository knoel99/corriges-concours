# ENS MP-PC — Informatique 2003 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures porte sur la conception et l’analyse d’algorithmes sur les mots. Elle comporte 26 questions, avec une numérotation locale à chaque partie. La partie 1 invite à compter soigneusement le coût des algorithmes directs et fait appel aux langages rationnels. La partie 2 réemploie des comparaisons précédentes pour chercher un motif en temps linéaire. La partie 3 construit un trie comprimé des suffixes, puis accélère cette construction par des liens suffixes. La partie 4 exploite l’arbre pour trier et chercher, reconnaître les répétitions maximales et résoudre le problème de la plus longue sous-chaîne commune.

Les trois premières parties peuvent être traitées indépendamment. La dernière reste accessible en admettant la construction et les propriétés de l’arbre. Les questions de dénombrement et les calculs sur les mots donnés permettent de vérifier rapidement les conventions. Pour les preuves plus longues de la partie 3, il est utile de dérouler une étape, puis d’écrire l’invariant sur lequel s’appuie chaque accélération. En cas de blocage, lire une indication, reprendre la recherche, puis déplier la solution.

Les positions commencent à 1 et les bornes de $s[a..b]$ sont incluses. On note $\varepsilon$ le mot vide. Pour les définitions de la recherche de motif et de la sous-chaîne commune, on prend les bornes qui donnent bien la longueur annoncée. La revue détaille les coquilles et les conventions retenues. Le pseudo-code reprend les primitives du sujet et les facteurs retournés peuvent être donnés par leurs indices dans le mot de départ.

## Partie 1 — Quelques problèmes d’algorithmique des mots

**Rappel de cours.** Un facteur est un bloc de lettres consécutives. Son début et sa longueur déterminent sa borne finale. Un automate déterministe complet permet de prendre un complémentaire en échangeant états finaux et non finaux. Pour calculer le coût de boucles imbriquées lorsque leurs bornes varient, on somme le nombre d’itérations ou le travail de chaque tour de la boucle externe.

### Q1

> [!INDICATION]
> Quels tests permettent de rejeter les paramètres avant le premier accès à une lettre ?

> [!INDICATION]
> Traduis le décalage $k$ en nombre de lettres à parcourir.

#### Solution

```text
COMPARE_SOUS_CHAÎNE(s, t, i, j, k)
    si i = 0 ou j = 0 ou i + k > |s| ou j + k > |t|
        renvoyer faux
    pour r de 0 à k inclus
        si s[i+r] ≠ t[j+r]
            renvoyer faux
    renvoyer vrai
```

Après le contrôle des bornes, la boucle compare les $k+1$ lettres homologues et s’arrête au premier désaccord. Le temps au pire sur des indices valides est **$\Theta(k+1)$** et l’espace auxiliaire est constant.

> [!PIEGE]
> Le cas $k=0$ demande une comparaison de lettres. Avec des bornes inclusives, la longueur se calcule en prenant la différence des bornes, puis en ajoutant 1. Une égalité de facteurs peut demander de parcourir toutes leurs lettres, même si l’extraction d’une vue sur un facteur est supposée constante.

### Q2

> [!INDICATION]
> Décompose en trois morceaux un texte où le motif apparaît.

> [!INDICATION]
> Pour l’absence, pense à la complémentation par automate. Quelles propriétés doit avoir cet automate ?

#### Solution

Les mots contenant $c$ forment le langage rationnel

$$\boxed{\mathcal A^*\{c\}\mathcal A^*}$$

L’alphabet et le singleton $\{c\}$ sont des langages rationnels. L’étoile et la concaténation préservent la rationalité. Les mots qui évitent $c$ forment le complémentaire dans $\mathcal A^*$. On déterminise et complète un automate du premier langage, puis on échange les états finaux et non finaux. **Les deux langages sont rationnels.** Avec les bornes imprimées prises à la lettre, toute tranche comparée a une lettre de trop et les deux langages seraient respectivement $\varnothing$ et $\mathcal A^*$.

> [!PIEGE]
> Sur un automate incomplet, un mot peut échouer faute de transition et ne jamais atteindre un état. Échanger les états finaux ne le récupère pas. La complétion ajoute un état puits pour que chaque mot possède une exécution entière.

### Q3

> [!INDICATION]
> Quelles positions pourraient contenir le début d’une copie entière du motif ?

> [!INDICATION]
> Isole le motif vide avant d’appeler le comparateur de Q1 et vérifie le cas où les deux mots ont la même longueur.

#### Solution

```text
OCCURRENCES(c, t)
    m, n ← |c|, |t|
    résultat ← liste vide
    si m = 0
        renvoyer la liste des positions de 1 à n+1
    pour i de 1 à n-m+1 inclus
        si COMPARE_SOUS_CHAÎNE(c, t, 1, i, m-1)
            ajouter i en fin de résultat
    renvoyer résultat
```

Une boucle dont la borne supérieure est inférieure à 1 est vide. Chaque début possible d’une occurrence non vide est testé une fois. Avec ajout en fin de liste en temps constant amorti, le temps est **$O(mn)$** pour des longueurs positives. Le motif vide a $n+1$ occurrences, une par coupure, et leur liste coûte $O(n+1)$.

> [!METHODE]
> Sur un texte formé uniquement de « a » et un motif qui commence par $m-1$ lettres « a » suivies d’un « b », chaque tentative échoue à sa dernière comparaison. Avec $m\le n$, il y a $n-m+1$ tentatives. Ce coût répété explique l’intérêt de conserver une information sur les lettres déjà comparées.

### Q4

> [!INDICATION]
> Choisis le mot de longueur $m$ comme réservoir de facteurs et réutilise la recherche dans l’autre mot.

> [!INDICATION]
> Regroupe les candidats selon leur longueur avant de sommer les coûts.

#### Solution

Initialiser le meilleur facteur à $\varepsilon$. Pour chaque longueur $\ell$ de 1 à $m$, énumérer les $m-\ell+1$ facteurs $t[j..j+\ell-1]$. Tester chacun avec l’algorithme de Q3 dans $s$. Lorsqu’il apparaît et qu’il est plus long que le meilleur facteur mémorisé, mémoriser ses bornes à sa place. Tout facteur commun non vide est testé. Le résultat vaut $\varepsilon$ si aucun n’existe.

Pour chaque longueur $\ell$, le coût est $O(n\ell(m-\ell+1))$. La somme sur les $m$ longueurs donne **$O(nm^3)$**. Si l’un des mots est vide, on renvoie directement $\varepsilon$.

> [!METHODE]
> Pour établir une borne, compte les candidats par position, même lorsque deux positions donnent le même mot. On peut aussi les examiner par longueurs décroissantes et s’arrêter au premier succès. Le gain dépend de l’entrée, tandis que le majorant au pire reste le même.

### Q5

> [!INDICATION]
> Fixe l’écart entre les débuts des occurrences et compare deux parcours de $s$ décalés de cet écart.

> [!INDICATION]
> Examine ce que signifie la maximalité aux deux extrémités d’une plage de coïncidences, jusque sur les bords du mot.

#### Solution

Pour chaque décalage $d$ de 1 à $n-1$, parcourir les indices $a$ de 1 à $n-d$ en testant $s[a]=s[a+d]$. Émettre une répétition pour chaque plage maximale non vide $[u,v]$ de tests vrais, y compris la dernière plage si elle atteint $n-d$. Le triplet associé est $(u,u+d,v-u)$ et le facteur est $s[u..v]$. Chaque plage maximale s’arrête à un désaccord ou à une borne, à gauche comme à droite. Réciproquement, un triplet maximal de facteur non vide détermine une telle plage pour son décalage. Les occurrences peuvent se chevaucher.

Le balayage coûte **$\Theta(n^2)$**. Pour détecter les doublons, insérer les facteurs dans un arbre de préfixes et compter combien de facteurs s’achèvent à chaque sommet. Un compteur supérieur à 1 signale un doublon. L’alphabet étant fixe, une transition coûte $O(1)$. Pour un décalage donné, les plages sont disjointes et leurs longueurs totalisent au plus $n-d$. La détection conserve donc **le temps $O(n^2)$**, avec $O(n^2)$ d’espace dans cette implémentation.

> [!METHODE]
> Dans `abacada`, au décalage 2, les tests sont vrais aux positions 1, 3 et 5. Les trois plages comportent chacune une seule lettre et toutes produisent le mot `a`. Dans l’arbre de préfixes, ces trois témoins incrémentent le même compteur. Si les facteurs `a` et `ab` sont tous deux insérés, le sommet de `a` reste terminal même s’il porte un fils.

## Partie 2 — Algorithme avancé pour la recherche de motifs

**Rappel de cours.** $L(k)$ mesure un plus long préfixe commun entre le mot de départ et son suffixe en $k$. Un intervalle $[g,d]$ déjà identifié recopie un préfixe du mot. Dans cet intervalle, on peut donc traduire un indice du suffixe en indice du préfixe. Le coût linéaire vient de la progression du bord droit des comparaisons réussies, même lorsqu’une itération l’avance de plusieurs lettres.

### Q1

> [!INDICATION]
> Pars de chaque suffixe propre et cherche la première lettre qui diffère du début du mot.

> [!INDICATION]
> Pour les deux dernières lignes, repère les préfixes non vides qui repoussent effectivement le bord droit.

#### Solution

On compare chaque suffixe de `aabcaabdaaabc` au début du mot, lettre par lettre. Pour $g_i$ et $d_i$, on garde l’intervalle précédent tant que le nouveau préfixe apparié ne finit pas strictement plus loin à droite.

| $i$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $L(i)$ | 1 | 0 | 0 | 3 | 1 | 0 | 0 | 2 | 4 | 1 | 0 | 0 |
| $g_i$ | 2 | 2 | 2 | 5 | 5 | 5 | 5 | 9 | 10 | 10 | 10 | 10 |
| $d_i$ | 2 | 2 | 2 | 7 | 7 | 7 | 7 | 10 | 13 | 13 | 13 | 13 |

> [!METHODE]
> Le facteur qui part de 5 contient d’abord `aab`, puis un `d` là où le préfixe contient un `c`. Son dernier indice reconnu est 7. Plus tard, en 10, le facteur `aabc` s’accorde jusqu’à la fin du mot. Quand le nouveau facteur atteint le même bord droit qu’un précédent, le plus petit début reste mémorisé.

### Q2

> [!INDICATION]
> Quand $k$ est après le bord mémorisé, quelles lettres peut-on reconnaître par le seul fait d’avoir calculé les positions précédentes ?

> [!INDICATION]
> Distingue un désaccord immédiat, un désaccord plus tardif et l’épuisement du suffixe.

#### Solution

Si le suffixe $s[k..n]$ est entièrement reconnu, on donne à $i$ la valeur $n-k+2$ sans lire de lettre hors du mot. Avec cette convention, la comparaison de gauche à droite donne

$$\boxed{L(k)=i-1}$$

Si $i=1$, la longueur est nulle et on garde $(g_{k-1},d_{k-1})$. Sinon le nouvel intervalle commence strictement après $d_{k-1}$ et devient donc le meilleur.

$$\boxed{g_k=k}$$

$$\boxed{d_k=k+i-2}$$

> [!PIEGE]
> La dernière position de $s$ est encore une lettre à comparer. Si elle coïncide, l’indice d’arrêt représente la position qui la suit et sert uniquement à compter les lettres reconnues.

### Q3

> [!INDICATION]
> Ramène la position $k$ au point correspondant dans le préfixe dont l’intervalle mémorisé est une copie.

> [!INDICATION]
> Regarde si la longueur déjà calculée garantit un désaccord avant le bord. Sinon, commence par la lettre qui vient juste après ce bord.

#### Solution

**a.** Notons $g=g_{k-1}$ et $d=d_{k-1}$. Puisque $k\le d$, l’intervalle $[g,d]$ est non vide. Par définition,

$$s[g..d]=s[1..L(g)]$$

En supprimant les $k-g$ premiers caractères de ces deux facteurs, on obtient

$$\boxed{s[k..d]=s[k-g+1..L(g)]}$$

**b.** Posons $p=k-g+1$ et $b=d-k+1$. Comme $2\le g<k$, $p$ appartient aux indices déjà traités. Si $L(p)<b$, les $L(p)$ premières lettres puis la lettre de désaccord sont toutes dans le facteur identifié en a. Il vient

$$\boxed{L(k)=L(p)}$$

Le nouveau facteur apparié, s’il est non vide, finit avant $d$. **Les deux bornes $g$ et $d$ sont conservées.**

**c.** Si $L(p)\ge b$, les $b$ premières lettres concordent. Dans la définition imprimée de $j$, il faut commencer au premier indice encore inconnu, comparer à l’indice relatif au début $k$ et traiter la fin du mot par $n+1$. Soit $E$ l’ensemble des indices $r$ de $d+1$ à $n$ tels que $s[r]\ne s[r-k+1]$. Le premier désaccord ou l’épuisement du mot donne

$$j=\min\bigl(E\cup\{n+1\}\bigr)$$

$$\boxed{L(k)=j-k}$$

$$\boxed{d_k=j-1}$$

Si $j=d+1$, l’ancien intervalle se termine aussi à $j-1$ et $g_k=g$. Si $j>d+1$, le nouveau facteur finit plus à droite et $g_k=k$.

> [!PIEGE]
> Dans `aaaa`, les préfixes appariés qui commencent en 2 et en 3 s’achèvent tous deux en 4. Le bord reste en 4 et le début reste en 2. Pour le mot de Q1, la position 10 est exactement sur le bord connu. Une seule lettre y est garantie par l’intervalle, puis la comparaison se prolonge jusqu’à la position 13.

### Q4

> [!INDICATION]
> Parcours les positions de gauche à droite et distingue ce qui peut être déduit du tableau de ce qui doit être comparé.

> [!INDICATION]
> Compte les succès selon les positions du texte qu’ils comparent et les échecs selon les itérations qui les produisent.

#### Solution

Les tableaux ont des indices commençant à 1.

```text
PRÉFIXES(s)
    n ← |s|
    si n < 2
        renvoyer trois tableaux de résultats vides
    g[1], d[1] ← 0, 0
    pour k de 2 à n inclus
        g[k], d[k] ← g[k-1], d[k-1]
        longueur ← 0
        si k ≤ d[k-1]
            p ← k - g[k-1] + 1
            longueur ← d[k-1] - k + 1
            si L[p] < longueur
                L[k] ← L[p]
                passer à l'itération suivante
        tant que k + longueur ≤ n
            si s[k+longueur] ≠ s[1+longueur]
                sortir de la boucle tant que
            longueur ← longueur + 1
        L[k] ← longueur
        si longueur > 0 et k + longueur - 1 > d[k-1]
            g[k], d[k] ← k, k + longueur - 1
    renvoyer les tableaux L, g, d sur les indices 2 à n
```

Les branches appliquent Q2, Q3b et Q3c. Chaque comparaison réussie concerne un indice strictement au-delà de l’ancien $d$ et l’indice du dernier succès est couvert par le nouveau $d$. Les succès se chargent donc à des indices distincts. Il y a au plus un échec par itération. **Le temps et l’espace sont $O(n)$.**

> [!METHODE]
> Une boucle interne peut coûter cher lors d’une seule itération. Ici, à chaque réussite, le bord atteint recouvre une position de plus jamais payée auparavant. À la fin de l’itération, la nouvelle borne enregistre ce progrès. Une itération qui échoue immédiatement peut laisser le bord inchangé et effectue au plus une comparaison.

### Q5

> [!INDICATION]
> Dans quel mot construire le tableau pour que le préfixe à reconnaître commence par le motif ?

> [!INDICATION]
> Intercale un caractère qui puisse arrêter un accord au-delà de la fin du motif.

#### Solution

Posons $m=|P|$ et $n=|T|$. Calculer les longueurs $L$ du mot $P\#T$. Pour un motif de longueur positive, une occurrence à la position $i$ de $T$ est reconnue exactement lorsque

$$\boxed{L(m+1+i)=m}$$

Les $m$ premières lettres doivent coïncider avec celles de $P$. La lettre suivante du préfixe est $\#$, absente de $T$, donc la longueur mesurée ne dépasse pas $m$. On parcourt les $n$ positions du texte et on renvoie celles qui satisfont le test. **La complexité est $O(m+n)$.** Pour $P=\varepsilon$, on renvoie directement les $n+1$ coupures de $T$.

> [!METHODE]
> Pour `aba` dans `ababa`, on calcule le tableau sur `aba#ababa`. Les positions 5 et 7 de ce mot donnent les positions 1 et 3 du texte. Les deux occurrences se chevauchent et sont retrouvées car tous les débuts sont examinés.

## Partie 3 — Arbre des suffixes

**Rappel de cours.** Un trie est un arbre de préfixes dans lequel les arêtes sortantes d’un sommet se distinguent par leur première lettre. Comprimer une chaîne sans branchement donne une arête étiquetée par un facteur entier. La profondeur en lettres s’obtient en sommant les longueurs des arêtes. Dans l’analyse en Q9 et Q10, on compte les arêtes franchies. La preuve de construction se travaille dans l’ordre suivant. Établir les invariants de la version simple, enlever les stades redondants, puis éviter de refaire chaque parcours depuis la racine.

Dans cette partie, $n=|s|$. Pour $s$ vide, on initialise l’arbre à la racine seule. Pour $s$ non vide, une arête porte le facteur indiqué par le couple attaché à son nœud d’arrivée. On distingue l’étiquette du chemin jusqu’au père, qui est l’« étiquette depuis la racine » définie page 4, du **mot du sommet**, qui inclut sa propre arête. Un chemin peut s’arrêter à un sommet explicite ou à l’intérieur d’une arête.

### Q1

> [!INDICATION]
> Repère les suffixes qui terminent déjà un autre chemin avant d’ajouter une feuille.

> [!INDICATION]
> Lors d’une scission, conserve l’ancien reste de l’arête sous le nouveau branchement.

#### Solution

Pour `mississipi`, on obtient l’arbre suivant. Les nombres entre crochets indiquent les bornes inclusives de chaque étiquette. Les nombres après les flèches sont les positions initiales des suffixes aux feuilles.

```text
racine [1,0]
├─ [9,10] pi → 9
├─ [3,3] s
│  ├─ [4,5] si
│  │  ├─ [6,10] ssipi → 3
│  │  └─ [9,10] pi → 6
│  └─ [5,5] i
│     ├─ [6,10] ssipi → 4
│     └─ [9,10] pi → 7
├─ [2,2] i
│  ├─ [3,5] ssi
│  │  ├─ [6,10] ssipi → 2
│  │  └─ [9,10] pi → 5
│  └─ [9,10] pi → 8
└─ [1,10] mississipi → 1
```

Le suffixe commençant en position 10 s’arrête au sommet de mot `i`. Les neuf autres s’arrêtent chacun à leur propre feuille.

> [!METHODE]
> On peut suivre l’étape 9 du pseudo-code. Aux stades 5, 6, 7 et 8, on scinde successivement après `issi`, `ssi`, `si` et `i`. Chaque nouvelle feuille reçoit l’arête `pi`. Le stade 9 ajoute ensuite `pi` directement à la racine. Ce même libellé apparaît en plusieurs endroits, chaque fois avec un mot différent avant lui.

### Q2

> [!INDICATION]
> À quelle étape le facteur demandé a-t-il pu être inséré ? Traite séparément le stade $j=i$.

#### Solution

À l’initialisation, le chemin du mot $s[1..1]$ est présent. Si, avant un appel, $s[j..i-1]$ existe, `ajoute` laisse l’arbre intact quand $s[j..i]$ existe déjà. Sinon elle ajoute une feuille au point où se termine $s[j..i-1]$, après avoir éventuellement scindé l’arête qui le porte. Le chemin $s[j..i]$ existe après l’appel et tous les anciens chemins sont conservés. En fin d’étape $i-1$, on dispose ainsi de $s[j..i-1]$ pour tout $j<i$. Si $j=i$, le mot vide s’arrête à la racine. **L’invariant demandé suit par récurrence sur les étapes.**

> [!METHODE]
> En récurrence, la propriété conservée porte sur tous les chemins déjà lisibles. Lors d’une scission, un ancien morceau est remplacé par deux morceaux successifs de même concaténation. Les chemins déjà lisibles restent donc lisibles même quand le nœud qui portait leur dernière lettre change.

### Q3

> [!INDICATION]
> À la sortie d’un nœud, quelle information permet de choisir une arête sans ambiguïté ?

> [!INDICATION]
> À un branchement, distingue l’arête par laquelle on vient d’arriver de celles que l’on pourrait emprunter ensuite.

#### Solution

La racine n’a initialement qu’un fils. L’ajout à un sommet introduit une lettre initiale encore absente parmi ses fils, puisque le chemin prolongé manquait. Une scission donne deux fils de lettres initiales distinctes pour la même raison. Le morceau de l’ancienne arête qui mène au nouveau branchement garde son initiale et la suite de l’ancienne arête garde ses fils. **Les initiales des fils d’un même sommet sont donc toujours distinctes.**

Un chemin se détermine alors sans ambiguïté en choisissant à chaque sommet le seul fils compatible. Pour désigner le nœud où finit une lecture non vide, on prend l’arête sur laquelle la dernière lettre a été lue, fin incluse. Si $e$ est le mot de son père, $e$ doit donc être un **préfixe strict** de $t$. Le chemin vide s’arrête à la racine et le résultat de `trouve` peut désigner une feuille comme le requiert le cas 1. Avec deux conditions de préfixe non strictes, la conclusion littérale de Q3 est fausse. Par exemple `s` dans l’arbre de Q1 peut aussi être considéré comme un préfixe arrêté avant la première lettre de l’arête `si`.

> [!PIEGE]
> Une fin de motif à un nœud explicite correspond à la fin de son arête entrante. Autoriser un arrêt avant la première lettre de chaque arête sortante donnerait plusieurs coordonnées pour une même fin de chemin. Cette convention d’adressage rend les tests du pseudo-code déterministes jusque sur les branchements.

### Q4

> [!INDICATION]
> Compte les appels de la double boucle, puis majore la longueur d’un parcours en nombre de nœuds.

#### Solution

Le nombre d’appels est $\sum_{i=2}^n i$, soit $\Theta(n^2)$ au total. Chaque chemin parcouru par `trouve` comporte au plus $n$ arêtes, leurs étiquettes étant non vides. Les modifications finales sont en nombre constant. **Le coût est $O(n^3)$** dans le modèle de l’énoncé.

> [!METHODE]
> Pour une boucle triangulaire, la somme du nombre de stades par étape est quadratique. La compression des arêtes ne fournit pas une borne logarithmique sur la hauteur. La borne utilisable ici vient du minimum d’une lettre par arête.

### Q5

> [!INDICATION]
> Associe à chaque feuille l’indice de départ du suffixe qu’elle représente. Quand cette feuille a-t-elle été créée ?

> [!INDICATION]
> Si le préfixe qui a déclenché une création apparaissait plus à gauche, à quelle étape son chemin serait-il apparu ?

#### Solution

Une feuille d’origine $q$ porte le suffixe complet $s[q..n]$. Les scissions changent le découpage de son chemin en arêtes et conservent son mot. Si la feuille a été créée à l’étape $h$, le préfixe $s[q..h]$ était absent avant l’insertion. Ce préfixe ne peut donc pas apparaître en une position $p<q$. Une telle occurrence finirait en $p+h-q<h$ et son chemin serait déjà présent d’après Q2. La propriété vaut aussi pour la feuille initiale d’origine 1.

Au stade $j$ de l’étape $i$, toute feuille dont le chemin porte $s[j..i]$ a une origine $q\le j$. En effet, si $q>j$, elle a été créée à une étape $h<i$. Son préfixe de création, de longueur $h-q+1$, serait reconnu en $j$, contrairement à la propriété précédente. De plus, si la feuille d’origine $j$ existe, aucune feuille d’origine $q<j$ ne peut aussi porter ce chemin, par la même propriété appliquée cette fois à la feuille $j$. Le point d’arrêt est donc sur l’arête de cette seule feuille, à la position $i$ dans son intervalle, ce qui caractérise le cas 1. **Cette feuille persiste et le cas 1 se répète à ce stade à toutes les étapes ultérieures.**

> [!METHODE]
> Utilise le préfixe qui a déclenché la création comme certificat. La feuille d’origine 4 de `mississipi` est créée à l’étape 5 car le facteur `si` y est nouveau à ce stade. Lorsqu’une arête est ensuite scindée, la position de la feuille dans l’arbre peut changer, mais le mot du chemin jusqu’à elle et son origine restent les mêmes.

### Q6

> [!INDICATION]
> Dans le cas 3, prends une feuille témoin et compare son indice d’origine au stade courant.

> [!INDICATION]
> Décale du même nombre les débuts des deux occurrences et calcule la fin de celle qui commence le plus tôt.

#### Solution

Au cas 3, le chemin de $s[j..i]$ existe mais ne s’arrête pas sur l’arête de la feuille d’origine $j$ à la position $i$. Il est donc porté par une feuille d’origine $q<j$, d’après Q5. Pour $j'>j$ à la même étape, le facteur $s[j'..i]$ apparaît aussi à la position $q+j'-j$. Cette position est inférieure à $j'$ et l’occurrence finit avant $i$, donc son chemin était déjà présent avant l’étape $i$. Le cas 2 est exclu. Une feuille d’origine $j'$ est également exclue, car son préfixe de création serait reconnu en une position strictement plus petite. **Tous les stades suivants de cette étape relèvent donc du cas 3.**

> [!PIEGE]
> Le cas 3 permet d’arrêter l’étape courante. À l’étape 6 de `mississipi`, `is` au stade 5 est déjà représenté par l’occurrence en 2, et le stade suivant demande `s`, déjà présent lui aussi. Le stade 5 revient en cas 2 à l’étape 9, quand le facteur `issip` doit être inséré.

### Q7

> [!INDICATION]
> Quels stades peut-on ignorer définitivement grâce à Q5 ?

> [!INDICATION]
> Quels stades de la seule étape courante peut-on éviter grâce à Q6 ? Compte les événements qui restent.

#### Solution

Conserver le plus petit indice $j$ pour lequel aucune feuille n’a été créée. On démarre en $j=2$ et on reprend cet indice à chaque étape. Un cas 2 crée la feuille d’origine $j$ et fait avancer $j$ d’une unité. Au premier cas 3 on termine l’étape en laissant $j$ inchangé. S’il ne reste aucun stade à traiter, on passe aussi à l’étape suivante. Q5 permet d’omettre les stades précédant $j$ et Q6 ceux qui suivent le premier cas 3.

On visite ainsi **$O(n)$ stades** au total, car chaque visite crée une feuille ou termine une étape. On obtient en particulier le **temps $O(n^2)$** avec `trouve` en $O(n)$ par appel. Le pseudo-code initial avait déjà $O(n^2)$ itérations et sa borne d’opérations est cubique.

> [!METHODE]
> Le début de la partie active dans la double boucle avance seulement lors des créations de feuilles. Sur une étape sans création, il garde sa valeur. La borne s’obtient en comptant séparément ces avancements et les fins d’étape, ce qui contrôle le nombre global de passages dans la boucle.

### Q8

> [!INDICATION]
> Repère les deux continuations divergentes au point de scission et retire la première lettre des deux chemins.

> [!INDICATION]
> Pour la continuation ancienne, localise une occurrence qui justifie la présence de sa version raccourcie avant le stade suivant.

#### Solution

On considère une vraie scission au stade $j$ de l’étape $i+1$. Pour les liens suffixes, le libellé d’un sommet est son mot à la fin de son arête. Soit $\alpha=s[j..i]$, soit $c=s[i+1]$ et soit $b$ la lettre qui prolongeait $\alpha$ sur l’ancienne arête. On a $b\ne c$. Cette arête est portée par une ancienne feuille d’origine $q$. Si $q>j$, sa création a eu lieu au plus tard à l’étape $i$ et son préfixe de création serait reconnu en $j$, comme dans Q5. Si $q=j$, la lettre suivante serait $c$. Ainsi $q<j$.

Posons $\alpha'=s[j+1..i]$. Le chemin $\alpha'b$ existait avant l’étape $i+1$, car l’occurrence commençant en $q+1$ finit en $q+i-j+1\le i$. Au plus tard à la fin du stade $j+1$, le chemin $\alpha'c$ existe aussi. Comme les continuations sont distinctes, **$\alpha'$ atteint un sommet explicite de branchement**, ou la racine si $\alpha'$ est vide.

> [!METHODE]
> À l’étape 9 de `mississipi`, le facteur `issi` au stade 5 mène à deux continuations qui commencent par `s` et `p`. Au stade suivant, la scission après `ssi` expose les mêmes deux continuations. Le lien relie les deux points de branchement, ce qui enregistre l’effet du retrait du premier `i`.

### Q9

> [!INDICATION]
> Considère tous les sommets explicites rencontrés avant l’extrémité du lien.

> [!INDICATION]
> Que deviennent les préfixes qu’ils représentent lorsqu’on retire leur première lettre ? Détermine combien peuvent se confondre.

#### Solution

Dans un arbre dont les liens suffixes ont été établis, considérons un lien du sommet de mot $\alpha$ vers celui de mot $\alpha'$ obtenu en supprimant la première lettre. Chaque sommet non racine du chemin vers $\alpha$, sommet final compris, est un branchement. Il a, par Q8, un sommet homologue pour son mot privé de la première lettre. Ces mots sont des préfixes de $\alpha'$ de longueurs distinctes. Ils correspondent donc à autant de sommets différents sur le chemin vers $\alpha'$. Il manque au plus un sommet par rapport au chemin initial, d’où

$$\boxed{\operatorname{Prof}(v_1)-\operatorname{Prof}(v_2)\le 1}$$

> [!PIEGE]
> La longueur d’un chemin en lettres diminue exactement de 1 lors du retrait. La profondeur de Q9 compte des sommets. Un chemin de quatre lettres peut être porté par une seule arête ou par plusieurs, selon les points de branchement. L’inégalité demandée repose sur les branchements qui restent explicites après le retrait.

### Q10

> [!INDICATION]
> Mémorise le point où s’arrête le mot avant la lettre à tester. Si ce point a été créé à l’instant, cherche un lien chez un ancêtre.

> [!INDICATION]
> Pour redescendre le long d’un mot dont le chemin existe déjà, détermine ce que la longueur d’une arête permet de sauter. Réutilise ensuite la borne sur les pertes de profondeur.

#### Solution

Utiliser les stades de Q7. Les arêtes sont des couples d’indices. On garde, pour chaque sommet, son père, son lien suffixe s’il existe et un tableau de fils indexé par première lettre. Ce tableau a taille constante puisque l’alphabet est fixe. Une position sur un chemin se représente par un sommet explicite ou par une arête et un décalage. Une scission insère un sommet au milieu de l’arête en préservant l’identité du sommet situé à l’ancienne extrémité, ce qui préserve les liens déjà établis.

Au stade $j$ de l’étape $i+1$, la position active est celle de $s[j..i]$. À la première étape utile, $i=1$ et $j=2$, elle est à la racine. On teste l’unique lettre $s[i+1]$ à partir de cette position en temps constant, par lecture sur l’arête ou par accès au tableau des fils. Si elle est présente, le cas 3 termine l’étape avec la position prolongée, qui sera active à l’étape suivante. Sinon, on ajoute la feuille, avec une scission si nécessaire.

Après un ajout, pour passer au stade suivant de la même étape, il faut atteindre $s[j+1..i]$. Si la position précédente était un ancien sommet non racine, suivre son lien suffixe. Si elle a été créée par scission, partir du lien suffixe de son père $F$ et redescendre avec le morceau d’arête qui allait de $F$ à la position précédente. Si $F$ est la racine, on part de la racine et on retire la première lettre de ce morceau. Le mot recherché est connu et son chemin existe. On choisit donc le fils par sa première lettre, on compare la longueur restante à la longueur de l’arête, puis on saute l’arête ou on s’arrête dedans. Si le nouveau sommet issu d’une scission attend un lien, on l’affecte lors de cette descente quand la cible est déjà explicite, ou après le stade suivant sinon, par Q8. Quand le dernier stade d’une étape crée une feuille à la racine, l’étape suivante repart de la racine.

Pour le coût total, prendre comme potentiel le nombre d’arêtes complètes jusqu’à la position active. Un lien direct le fait baisser d’au plus 1 par Q9. Après une scission, se placer au père coûte au plus une unité de potentiel, puis suivre le lien de ce père en coûte au plus une autre. Les liens nécessaires sont disponibles, car on utilise le lien d’un sommet dont le mot est plus court que celui du sommet fraîchement scindé. Si un lien de l’itération précédente attendait sa cible, sa source était plus longue que la position active, et ne pouvait donc être ce père ni un de ses ancêtres. Les prolongements réussis ne font pas baisser le potentiel. Chaque arête entière sautée augmente le potentiel de 1. Il y a $O(n)$ stades, le potentiel est compris entre 0 et $n$, et le total de ses baisses est $O(n)$. Il y a donc $O(n)$ sauts d’arêtes et au plus un dernier pas partiel par descente. **La construction prend $O(n)$ temps et $O(n)$ espace.**

> [!METHODE]
> Deux comptes se combinent. Q7 compte les insertions et les fins de phase. Q9 borne la remontée en nombre d’arêtes entre deux positions actives. Par exemple, après une perte de deux unités de profondeur on peut franchir beaucoup d’arêtes, mais cette traversée augmente le potentiel d’autant. Pour recommencer souvent des traversées comparables, il faudrait suffisamment de pertes de potentiel entre elles. Une comparaison lettre à lettre pendant la redescente ferait perdre cet argument. Elle reste nécessaire pour vérifier un motif quelconque dans la partie 4.

### Q11

> [!INDICATION]
> Où le caractère terminal apparaît-il dans chaque suffixe ? Essaie de faire d’un suffixe terminé un préfixe strict d’un autre.

#### Solution

Dans $s\#$, deux suffixes non vides distincts sont incomparables pour l’ordre préfixe. En effet, $\#$ est leur dernière lettre et apparaît une seule fois dans le mot. Si un suffixe était un préfixe d’un autre, tous deux atteindraient $\#$ après le même nombre de lettres et auraient le même début. Par Q2 et l’insertion du dernier stade, tous les suffixes de $s\#$ ont un chemin. Chacun s’achève sur une feuille distincte, car tout chemin se prolonge jusqu’à une feuille et toute feuille porte un suffixe complet. **Il y a $n+1$ feuilles**, celles des $n$ suffixes non vides de $s$ prolongés par $\#$ et celle du suffixe $\#$ seul.

> [!METHODE]
> Sans caractère terminal, le dernier `i` de `mississipi` s’arrête à un branchement. Après ajout du terminal, le chemin `i#` diverge dès la deuxième lettre des autres suffixes qui commencent par `i`. Il a sa propre feuille. De même, pour le mot vide, l’arbre après ajout du terminal a la seule feuille `#`.

## Partie 4 — Applications de l’arbre des suffixes

**Rappel de cours.** Dans un arbre de suffixes terminés, les feuilles sous un point représentent les suffixes qui partagent son préfixe. Le parcours en profondeur donne un ordre sur les feuilles. Le parcours postfixe combine une information calculée chez les enfants, par exemple la présence de couleurs ou de lettres précédentes. Chaque sommet est visité une fois et l’alphabet fixe permet de traiter ses fils en temps constant.

### Q1

> [!INDICATION]
> À quel symbole deux branches issues du même sommet se départagent-elles ?

> [!INDICATION]
> Dans quel ordre doit apparaître une chaîne face à ses prolongements ? Choisis en conséquence le rang du terminal.

#### Solution

Fixer un ordre sur l’alphabet et placer $\#$ avant toutes les lettres. Parcourir l’arbre en profondeur en visitant les fils dans l’ordre de leur première lettre. Pour deux feuilles, leur première divergence est le premier caractère de deux arêtes issues du même sommet. L’ordre de parcours est donc lexicographique. Le rang de $\#$ assure qu’un suffixe de $s$ précède ses prolongements éventuels. Ignorer la feuille $\#$ et **renvoyer les indices initiaux des suffixes**. Chaque nœud coûte un temps constant, d’où **$O(n)$** avec alphabet fixe.

> [!METHODE]
> Pour `aba`, les suffixes triés sont `a`, `aba`, `ba`, dans l’ordre des origines 3, 1, 2. L’ordre des arêtes après `a` doit donc placer la branche du terminal avant celle qui poursuit par `b`. Les indices suffisent pour produire la liste en temps linéaire.

### Q2

> [!INDICATION]
> Sépare le coût pour atteindre la fin du motif du coût pour énumérer les feuilles correspondantes.

> [!INDICATION]
> Si le motif se termine à l’intérieur d’une arête, quelles origines ont encore ce même préfixe ?

#### Solution

Soit $m=|P|$. Pour $m>n$, renvoyer la liste vide. Sinon, lire $P$ dans l’arbre des suffixes de $T$, en cherchant chaque arête par sa première lettre et en vérifiant l’égalité caractère par caractère sur l’arête. Au premier désaccord, il n’y a aucune occurrence. Si le chemin existe, les feuilles sous le point atteint donnent exactement les positions voulues, y compris si ce point est à l’intérieur d’une arête. Pour le motif vide, elles donnent les $n+1$ coupures.

La lecture coûte $O(m+1)$. Le sous-arbre parcouru a $k$ feuilles et chaque nœud non terminal a au moins deux fils, à l’exception possible de sa racine. On en extrait les positions en $O(k+1)$. Le coût après construction est ainsi **$O(m+k+1)$** si $m\le n$, ce qui donne la borne demandée **$O(n+k)$** pour un texte non vide. La partie 2 coûte $O(n+m+1)$ à chaque recherche. L’arbre coûte $O(n+1)$ à construire une seule fois et évite de reparcourir tout le texte pour chaque motif.

> [!METHODE]
> Dans `mississipi`, le motif `iss` s’arrête dans la branche dont l’étiquette est `ssi`, après le premier `i`. Les deux feuilles sous cette branche donnent les occurrences 2 et 5. Chaque nœud interne visité se charge aux feuilles du sous-arbre car il a plusieurs enfants. Un motif très long peut être rejeté dès la comparaison des longueurs.

### Q3

> [!INDICATION]
> Regarde les deux caractères qui suivent les occurrences, en comptant un symbole spécial en fin de texte.

> [!INDICATION]
> Relis la définition page 4 de l’étiquette depuis la racine. Que partagent les deux fils d’un même branchement ?

#### Solution

Notons $\ell$ la longueur du facteur répété. Dans la partie 1, le troisième paramètre est un décalage égal à $\ell-1$. La formule imprimée dans cette question emploie ce paramètre comme une longueur. Soit $u=T[i_1..i_1+\ell-1]$, qui apparaît aussi en $i_2$. Les deux lettres à droite de ces occurrences sont distinctes en comptant $\#$ en fin de texte. Sinon, le triplet se prolongerait à droite. Dans l’arbre, le point atteint après lecture de $u$ est donc un sommet de branchement. **Le mot $u$ est bien l’étiquette depuis la racine de deux fils distincts**, selon la définition de la page 4.

Chaque répétition maximale distincte donne ainsi un sommet de branchement différent, et l’arbre a $n+1$ feuilles. Il y a donc **$O(n)$ mots répétés maximaux distincts**.

> [!PIEGE]
> Dans `abab`, les deux occurrences du mot `ab` ne se prolongent pas à droite, grâce à la fin du mot, ni à gauche, grâce au début. Avec le décalage 1 de la partie 1, la formule imprimée donnerait `a`. Les deux occurrences de `a` sont suivies de `b`, donc ce facteur ne détermine pas le branchement recherché.

### Q4

> [!INDICATION]
> En remontant depuis les feuilles, rassemble les informations sur le caractère qui précède chaque occurrence.

> [!INDICATION]
> Si deux caractères précédents différents se rencontrent dans le même sous-arbre fils, choisis aussi une occurrence dans un autre fils.

#### Solution

Attribuer à chaque feuille d’origine $i$ le caractère $T[i-1]$, sauf si $i=1$, auquel cas on lui attribue un symbole spécial de début. En parcours postfixe, calculer pour chaque sommet l’ensemble des caractères précédant les suffixes de ses feuilles. On le représente par un ensemble sur l’alphabet augmenté, de taille constante.

Pour chaque sommet de branchement non racine dont l’ensemble contient au moins deux caractères, émettre le mot du sommet. La condition est nécessaire par maximalité à gauche. Elle est suffisante, car il existe alors deux feuilles de fils distincts ayant des caractères précédents distincts. En effet, si chaque paire de feuilles de fils différents avait le même caractère précédent, fixer des feuilles dans deux fils différents imposerait ce caractère dans tous les fils et toutes leurs feuilles. La paire obtenue ne peut être prolongée ni à gauche, grâce à ces caractères, ni à droite, grâce aux deux arêtes distinctes.

La profondeur en lettres et l’origine d’une feuille témoin donnent les bornes du mot en temps constant. **Le parcours et la sortie en références prennent $O(n)$**, avec une seule émission par mot. Recopier les lettres ou énumérer tous les triplets peut prendre davantage de temps.

> [!METHODE]
> Dans `abcXabcY`, le facteur `bc` se termine avant deux lettres distinctes et possède un branchement, mais les deux occurrences sont précédées de `a`. Le facteur `abc` satisfait les deux conditions. Le nombre de témoins peut être bien supérieur au nombre de mots. Dans `abac` répété $r$ fois, les deux types d’occurrences de `a` ont des contextes bilatéraux distincts. Les apparier donne $r^2$ triplets maximaux pour le seul mot `a`.

### Q5

> [!INDICATION]
> Attribue une couleur aux suffixes de chacun des deux mots. Comment reconnaître qu’un point est commun aux deux couleurs ?

> [!INDICATION]
> Mesure le chemin en lettres et demande-toi si un motif maximal pourrait s’arrêter au milieu d’une arête.

#### Solution

Construire le trie comprimé de tous les suffixes du mot obtenu en écrivant $s$, un séparateur $\#_1$, puis $t$ et un séparateur final $\#_2$. Les séparateurs sont distincts et absents de l’alphabet. Le second tient lieu de caractère terminal unique. Marquer chaque feuille selon que son suffixe commence à une lettre de $s$ ou de $t$, et ignorer celles qui commencent aux séparateurs. Une marque de chaque couleur sous un même point indique un facteur commun. Un tel facteur ne traverse pas de séparateur, puisque les deux suffixes partent de mots différents et que chaque séparateur est unique.

Calculer en parcours d’arbre les marques présentes sous chaque sommet et sa profondeur en lettres par addition des longueurs d’arêtes. Sur l’intérieur d’une arête, toutes les feuilles descendantes sont celles du sommet à son extrémité. Un plus long facteur commun est donc représenté par **un sommet de profondeur maximale portant les deux couleurs**. Si aucun facteur commun non vide n’existe, renvoyer $\varepsilon$, ce qui couvre aussi le cas où l’un des mots est vide. Les bornes se lisent à l’aide de la profondeur et de l’origine d’une feuille témoin. **Le temps est $O(|s|+|t|+1)$.**

> [!METHODE]
> Dans `banane` et `canard`, `ana` est commun et les deux continuations sont `n` et `r`. La divergence apparaît à l’extrémité d’une arête. Une couleur résume l’existence d’au moins une feuille d’un texte dans le sous-arbre. Deux booléens et une origine témoin suffisent pour propager l’information et restituer un facteur.

## Bilan

Trois raisonnements se transfèrent à d’autres problèmes sur les mots.

- Pour contrôler les bornes d’une comparaison, écrire séparément le début, la longueur et la dernière position lue. Tester le mot vide, une occurrence qui touche la fin du texte et deux occurrences qui se chevauchent.
- Pour établir un coût amorti linéaire, repérer une grandeur qui progresse, puis expliquer quel travail lui est imputé. En partie 2, un succès de comparaison étend la zone à droite. En partie 3, les traversées descendantes se comptent à l’aide du potentiel de profondeur et des pertes limitées lors du suivi d’un lien.
- Pour exploiter l’arbre, déterminer quelles feuilles sont descendantes, quels contextes signalent leur séparation et comment le résultat sera représenté. Des indices de départ et des longueurs évitent de recopier des facteurs. Les répétitions maximales distinctes peuvent être énumérées en temps linéaire, alors que leurs couples d’occurrences peuvent être quadratiquement nombreux.

Pour reprendre les questions longues, refaire d’abord le tableau de la partie 2 et tracer une scission dans l’arbre de la partie 3. Dans chaque trace, distinguer la position lue dans le mot, l’origine du suffixe et le nombre d’arêtes traversées.
