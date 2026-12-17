# ENS MP — Informatique 2003 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Pourquoi un programme de recherche de motifs devrait-il relire le début d’un texte qui vient d’être reconnu ailleurs ? L’épreuve de quatre heures propose deux façons de réutiliser ce travail. La première mémorise un intervalle de lettres déjà comparées. La seconde construit un arbre dans lequel tous les suffixes du texte partagent leurs préfixes communs.

Les 26 questions sont numérotées à partir de 1 dans chaque partie. Voici une répartition possible du temps de recherche.

| Partie | Travail principal | Temps indicatif |
| --- | --- | --- |
| 1 | Manipuler les indices, reconnaître un langage rationnel, évaluer les recherches directes | 35 min |
| 2 | Calculer et réutiliser les longueurs de préfixes communs | 45 min |
| 3 | Suivre l’évolution de l’arbre, prouver les invariants et établir un coût linéaire | 95 min |
| 4 | Exploiter l’arbre par parcours et remontée d’informations | 50 min |

Il reste un quart d’heure pour contrôler les bornes et les coûts. Les parties 1 à 3 sont indépendantes. Les preuves de la partie 3, notamment Q8 à Q10, sont les plus délicates. On peut admettre la construction linéaire et traiter la partie 4, dont les deux premières questions demandent surtout de comprendre ce que représente une feuille.

**Conventions.** Les indices commencent à 1. Dans $s[i..j]$, les deux bornes sont comprises. Un intervalle vide représente $\varepsilon$. On écrit les algorithmes en pseudo-code avec les primitives du sujet. On désigne un facteur par ses bornes dans un mot connu, sans en recopier les lettres. Le cardinal de l’alphabet est fixé indépendamment de la longueur des mots.

## Partie 1 — Quelques problèmes d’algorithmique des mots

**Rappel de cours.** Un facteur, ou sous-chaîne, est constitué de lettres consécutives. Un préfixe commence à la première lettre, un suffixe finit à la dernière. Par exemple, `ac` est une sous-suite de `abc` mais ses deux lettres n’y forment pas un facteur.

### Q1

> [!INDICATION]
> Commencer par expliciter ce que la fonction doit comparer lorsque le dernier paramètre vaut zéro.

> [!INDICATION]
> Séparer le contrôle de validité, qui ne lit aucune lettre, de la boucle de comparaison.

#### Solution

Les entiers reçus sont positifs ou nuls. Si un départ vaut 0, ou si une borne droite dépasse la longueur du mot correspondant, on doit répondre faux immédiatement. Dans les autres cas, le décalage $r$ entre une lettre et le début de sa tranche prend toutes les valeurs de 0 à $k$.

```text
COMPARE_SOUS_CHAÎNE(s, t, i, j, k)
    si i = 0 ou j = 0 ou i + k > |s| ou j + k > |t|
        renvoyer faux
    pour r de 0 à k inclus
        si s[i + r] ≠ t[j + r]
            renvoyer faux
    renvoyer vrai
```

Au début du passage de rang $r$, toutes les lettres de décalage strictement inférieur à $r$ coïncident. Une différence suffit donc à conclure. Sortir de la boucle normalement établit l’égalité de toutes les lettres des deux facteurs.

Le rejet sur les bornes est de coût constant. Deux facteurs égaux imposent $k+1$ comparaisons, soit **$\Theta(k+1)$ au pire** sur des indices admissibles. Il suffit d’un compteur, donc d’un espace auxiliaire constant.

> [!PIEGE]
> Avec $k=0$, le test porte sur une lettre. Appeler la fonction avec la longueur d’un mot comme dernier paramètre ferait comparer une lettre supplémentaire.

### Q2

> [!INDICATION]
> Marquer une occurrence de $c$ dans un texte qui en contient une. Quelles contraintes portent sur les mots avant et après cette occurrence ?

> [!INDICATION]
> Pour passer au langage des textes qui évitent le motif, se demander sur quel type d’automate on peut échanger les rôles des états finaux et des autres états.

#### Solution

Vérifions les bornes sur le texte réduit au motif lui-même. Si $n=m>0$, le départ 1 doit convenir. Or le dernier départ imprimé serait 0 et le facteur imprimé aurait $m+1$ lettres. Pris à la lettre, ce texte donnerait les langages $\varnothing$ et $\mathcal A^*$, tous deux rationnels.

Pour la recherche de motifs, le dernier départ est $n-m+1$ et le facteur à tester est $t[i..i+m-1]$. Notons $L_+$ le langage des textes ayant au moins une occurrence. Toute occurrence fournit une décomposition $t=xcy$. Réciproquement, une telle écriture donne une occurrence au rang $|x|+1$. D’où

$$\boxed{L_+=\mathcal A^*\{c\}\mathcal A^*}$$

L’alphabet fini et le singleton sont rationnels. L’étoile et le produit conservent cette propriété.

**Rappel de cours.** Un langage rationnel est reconnu par un automate fini que l’on peut déterminiser et compléter. Chaque mot a alors une unique lecture complète. Si l’on remplace l’ensemble des états finaux par son complémentaire, la lecture aboutit à un état acceptant exactement pour les mots auparavant refusés. On reconnaît ainsi

$$\boxed{L_0=\mathcal A^*\setminus L_+}$$

**Les deux langages sont rationnels.** Cela inclut $c=\varepsilon$, auquel cas tout texte contient le motif.

### Q3

> [!INDICATION]
> Dresser la liste des départs possibles avant d’écrire la boucle. Vérifier à la main le cas où l’occurrence se termine sur la dernière lettre du texte.

#### Solution

Pour $m>0$, il faut comparer $m$ lettres à chaque départ admissible. Le dernier décalage de Q1 vaut donc $m-1$. Le parcours décroissant permet de construire la liste dans l’ordre croissant avec une insertion en tête à chaque succès.

```text
OCCURRENCES(c, t)
    m ← |c|
    n ← |t|
    si m = 0
        renvoyer la liste des entiers de 1 à n + 1
    R ← []
    pour i de n - m + 1 à 1 par pas de -1
        si COMPARE_SOUS_CHAÎNE(c, t, 1, i, m - 1)
            R ← i :: R
    renvoyer R
```

Si le motif dépasse la longueur du texte, la borne initiale est inférieure à 1 et il n’y a aucune itération. Pour le mot vide, on énumère les coupures, dont celles placées avant la première lettre et après la dernière. Cela coûte $O(n+1)$.

Pour des longueurs positives, le nombre de départs est au plus $n$, chaque comparaison de facteurs coûte au plus $O(m)$ et l’ajout en tête se fait en temps constant. Le temps est **$O(mn)$**.

> [!METHODE]
> Utiliser un exemple avec chevauchement pour tester la boucle. Dans `ababa`, `aba` commence aux positions 1 et 3. Avancer d’une longueur de motif après un succès ferait perdre une occurrence.

### Q4

> [!INDICATION]
> Pour un candidat de longueur donnée, quels indices suffisent à désigner une occurrence dans chacun des deux mots ?

> [!INDICATION]
> Choisir un ordre de parcours des longueurs qui autorise un arrêt dès la première égalité.

#### Solution

Fixons une longueur $\ell$ positive qui tienne dans les deux mots. Il y a $m-\ell+1$ départs possibles dans $t$. On en compte $n-\ell+1$ dans $s$. Comme en Q2, la borne droite du facteur en $i$ est $i+\ell-1$. La borne $i+\ell$ imprimée est incompatible avec la longueur annoncée.

```text
FACTEUR_COMMUN(s, t)
    n ← |s|
    m ← |t|
    pour ℓ de min(n, m) à 1 par pas de -1
        pour j de 1 à m - ℓ + 1
            pour i de 1 à n - ℓ + 1
                si COMPARE_SOUS_CHAÎNE(s, t, i, j, ℓ - 1)
                    renvoyer s[i..i + ℓ - 1]
    renvoyer ε
```

Un succès prouve que le mot renvoyé est commun. Toutes les longueurs plus grandes ont été épuisées sans succès, donc il est maximal en longueur. Si aucun test ne réussit, il reste le mot vide. Ce raisonnement s’applique aussi si l’une des entrées est vide.

Pour chaque départ dans $t$, on fait au plus $n$ essais de coût $O(\ell)$. En étendant la somme des bornes supérieures jusqu’à $m$, on majore le nombre de comparaisons de lettres par la quantité suivante.

$$C=n\sum_{\ell}(m-\ell+1)\ell$$

On développe le produit et l’on utilise les sommes des entiers et de leurs carrés.

$$C=n\left((m+1)\frac{m(m+1)}2-\frac{m(m+1)(2m+1)}6\right)$$

$$C=\frac{nm(m+1)(m+2)}6$$

Ainsi **le temps est $O(nm^3)$** pour des mots non vides. On ne stocke que les indices courants.

### Q5

> [!INDICATION]
> Une extension simultanée des deux occurrences modifie-t-elle la distance entre leurs départs ?

> [!INDICATION]
> Pour une distance fixée, écrire une suite de vrais et de faux en comparant le mot à sa copie décalée. Repérer les deux extrémités d’une répétition qui ne peut plus être prolongée.

#### Solution

Pour deux départs $i_1<i_2$, introduisons $d=i_2-i_1$. Dans le tableau des comparaisons $s[a]=s[a+d]$, considérons une plage de vrais allant de $u$ à $v$. Elle traduit l’égalité des facteurs de départs $u$ et $u+d$, de longueur $v-u+1$. Un vrai juste avant ou juste après la plage permettrait une extension. Il faut donc énumérer les plages entières, y compris celles qui touchent un bord.

Par exemple, avec `ababa` et une distance de 2, les trois tests sont vrais. On obtient le facteur `aba` et le triplet $(1,3,2)$. Le troisième entier est le décalage de la dernière lettre. Les deux occurrences ont une lettre en commun.

```text
pour d de 1 à n - 1
    a ← 1
    tant que a ≤ n - d
        si s[a] ≠ s[a + d]
            a ← a + 1
        sinon
            u ← a
            tant que a ≤ n - d et alors s[a] = s[a + d]
                a ← a + 1
            émettre s[u..a - 1] avec le triplet (u, u + d, a - 1 - u)
```

Dans `et alors`, la comparaison des lettres n’est évaluée que lorsque la borne est vérifiée. À la fin de la boucle interne, $a$ désigne la position qui suit la plage. Le décalage final enregistré est donc $a-1-u$. Chaque plage est émise une seule fois pour sa distance. Tout triplet maximal de facteur non vide apparaît ainsi, puisqu’il fixe à la fois la distance et la plage.

La variable $a$ avance sur $n-d$ positions pour chaque distance $d$. En sommant sur les distances de 1 à $n-1$, on obtient

$$\sum_d(n-d)=\frac{n(n-1)}2$$

Le balayage prend donc **$\Theta(n^2)$** opérations.

**Détection des doublons.** Construisons un arbre de préfixes. À partir de la racine, chaque lettre d’un facteur émis sélectionne un fils que l’on crée au besoin. Au dernier sommet, on incrémente un compteur de fins de mots. La deuxième arrivée au même sommet final signale un doublon, même si les indices d’origine sont différents.

L’alphabet étant fixé, avancer d’une lettre coûte un temps constant. Pour une distance donnée, les plages émises sont disjointes et la somme de leurs longueurs est au plus $n-d$. La détection conserve donc **un coût total $O(n^2)$ en temps et en espace**.

> [!PIEGE]
> Un passage par un sommet peut correspondre au début d’un mot plus long. C’est le nombre de fins de mots en ce sommet qui permet de reconnaître les doublons.

## Partie 2 — Algorithme avancé pour la recherche de motifs

La quantité $L(k)$ mesure le nombre de lettres communes au début du mot et au début du suffixe de départ $k$. Pour éviter de refaire certaines comparaisons, on retient parmi les copies non vides de préfixes déjà rencontrées celle qui finit le plus loin possible. En cas d’égalité, on garde celle qui commence le plus tôt.

### Q1

> [!INDICATION]
> Écrire le mot au-dessus d’une règle graduée de 1 à sa longueur. À quelles positions la comparaison avec le préfixe peut-elle réussir dès la première lettre ?

> [!INDICATION]
> Pour tenir à jour les deux bornes, comparer les positions des dernières lettres reconnues. Écarter les correspondances vides.

#### Solution

On lit `aabcaabdaaabc`, soit treize lettres. Le tableau suivant donne les comparaisons qui ne s’arrêtent pas dès la première lettre, en omettant le départ 1 comme demandé.

| Départ | Préfixe reconnu | Motif d’arrêt | Dernière position reconnue |
| --- | --- | --- | --- |
| 2 | `a` | `b` au lieu de `a` | 2 |
| 5 | `aab` | `d` au lieu de `c` | 7 |
| 6 | `a` | `b` au lieu de `a` | 6 |
| 9 | `aa` | `a` au lieu de `b` | 10 |
| 10 | `aabc` | fin du mot | 13 |
| 11 | `a` | `b` au lieu de `a` | 11 |

Au départ 6, par exemple, la reconnaissance d’une lettre se termine avant la fin de la copie commençant en 5. Les bornes 5 et 7 restent donc en mémoire. Au départ 9, le bord droit passe de 7 à 10. Le tableau complet est le suivant.

| $i$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $L(i)$ | 1 | 0 | 0 | 3 | 1 | 0 | 0 | 2 | 4 | 1 | 0 | 0 |
| $g_i$ | 2 | 2 | 2 | 5 | 5 | 5 | 5 | 9 | 10 | 10 | 10 | 10 |
| $d_i$ | 2 | 2 | 2 | 7 | 7 | 7 | 7 | 10 | 13 | 13 | 13 | 13 |

> [!PIEGE]
> Le maximum porte sur la position de fin. Une correspondance plus courte peut l’emporter si son départ est assez tardif. C’est ce qui se passe au rang 9.

### Q2

> [!INDICATION]
> Hors de l’intervalle mémorisé, distinguer une première comparaison qui échoue d’une comparaison qui réussit au moins une fois.

#### Solution

On suppose $k>d_{k-1}$. La comparaison porte sur le suffixe de départ $k$ et le préfixe de départ 1. Si le premier désaccord se produit au rang relatif $i$, les rangs précédents ont tous donné une égalité. Si le suffixe est entièrement reconnu, on pose $i=n-k+2$, rang fictif immédiatement après ses $n-k+1$ lettres. Aucune lecture n’est faite à ce rang.

$$\boxed{L(k)=i-1}$$

**Premier cas.** Si $i=1$, aucun préfixe non vide ne commence ici. On conserve les bornes, éventuellement nulles.

$$(g_k,d_k)=(g_{k-1},d_{k-1})$$

**Second cas.** Si $i>1$, la nouvelle copie commence strictement après la fin de la précédente. Son dernier rang relatif est $i-1$. Comme le rang relatif 1 correspond à la position $k$, les nouvelles bornes sont

$$\boxed{(g_k,d_k)=(k,k+i-2)}$$

### Q3

> [!INDICATION]
> Dessiner deux copies du même facteur, l’une commençant en 1 et l’autre au bord gauche mémorisé. Aligner verticalement les lettres identiques et marquer la position correspondant à $k$ sur la première ligne.

> [!INDICATION]
> Le premier désaccord connu sur la ligne du haut est-il encore dans la portion recopiée ? S’il est hors de cette portion, identifier la première lettre qui nécessite une nouvelle comparaison.

#### Solution

**a. Correspondance des indices.** Posons $g=g_{k-1}$ et $d=d_{k-1}$. L’hypothèse $k\le d$ garantit que l’on est dans une copie non vide. Les deux lignes ci-dessous représentent le même mot, avec les positions de chaque lettre dans $s$.

```text
préfixe       1  ...  p  ...  L(g)
copie         g  ...  k  ...  d
```

La position $k$ est à distance $k-g$ du départ de la copie. Sa correspondante est donc $p=k-g+1$. En supprimant les $k-g$ premières lettres dans l’égalité $s[g..d]=s[1..L(g)]$, il reste

$$\boxed{s[k..d]=s[k-g+1..L(g)]}$$

Le départ $g$ est au moins 2 et strictement inférieur à $k$. Le rang $p$ est donc compris entre 2 et $k-1$. La valeur $L(p)$ est disponible.

**b. Désaccord dans la copie.** Posons $b=d-k+1$. La fin de la copie donne $b$ lettres de correspondance entre les deux lignes. Si $L(p)<b$, les $L(p)$ lettres qui coïncident avec le préfixe sont transférables en $k$. La lettre qui suit fait encore partie des $b$ lettres, donc le désaccord se transfère également.

$$\boxed{L(k)=L(p)}$$

La nouvelle copie, si elle existe, s’arrête avant $d$. Les bornes restent **$(g_k,d_k)=(g,d)$**.

Par exemple, au rang 6 de Q1, l’intervalle mémorisé est $[5,7]$. La position correspondante est 2. On y reconnaît une seule lettre alors que la copie en fournit deux. La seconde lettre suffit donc à établir le désaccord, sans la comparer à nouveau.

**c. Accord jusqu’au bord.** Supposons maintenant $L(p)\ge b$. Les $b$ premières lettres en $k$ sont déjà reconnues. La suite de la ligne du haut ne renseigne plus sur la copie. À une position absolue $r$, la lettre du préfixe à consulter est celle de rang $r-k+1$.

L’expression de $j$ imprimée page 4 utilise $j$ dans sa propre définition. On parcourt les indices $r$ de $d+1$ à $n$. On appelle $j$ le premier de ces indices vérifiant $s[r]\ne s[r-k+1]$. Si toutes les lettres concordent, on prend $j=n+1$. La dernière lettre reconnue est donc celle de rang $j-1$.

$$\boxed{L(k)=j-k}$$

$$\boxed{d_k=j-1}$$

- Si $j>d+1$, on a allongé la zone reconnue. On prend **$g_k=k$**.
- Si $j=d+1$, on n’a rien gagné. Le départ le plus ancien reste prioritaire, donc **$g_k=g$**.

Ainsi, à l’indice $k=5$ dans `aaaaa` et dans `aabaa`, l’indice d’arrêt vaut 6. Dans le premier mot la copie finissant en 5 commence au plus tôt en 2, dans le second en 4. Les seules valeurs de $j$ et de $k$ ne permettent pas de trancher cette égalité.

> [!METHODE]
> Distinguer ce que certifie une égalité de facteurs de ce qu’elle laisse ouvert. On peut recopier la longueur exacte si le désaccord est dans la zone connue. Sinon, on ne dispose encore que d’une minoration.

### Q4

> [!INDICATION]
> Maintenir la longueur déjà certifiée au départ courant. Si l’on connaît aussi le désaccord suivant, aucune lecture n’est utile.

> [!INDICATION]
> Pour majorer les comparaisons de toute l’exécution, compter séparément les succès et les échecs. Suivre l’évolution de la borne droite entre deux succès.

#### Solution

Les variables $g,d$ conservent les bornes obtenues au départ précédent. On les initialise à 0 puisque l’on n’a encore traité aucun départ. Les tableaux $G,D$ enregistrent leur évolution. La variable $h$ mesure le nombre de lettres dont l’accord est déjà établi au départ courant.

```text
PRÉFIXES(s)
    n ← |s|
    si n < 2
        renvoyer trois tableaux vides
    g ← 0
    d ← 0
    pour k de 2 à n
        h ← 0
        si k ≤ d
            h ← min(L[k - g + 1], d - k + 1)
        si k + h > d
            tant que k + h ≤ n et alors s[k + h] = s[1 + h]
                h ← h + 1
        L[k] ← h
        si h > 0 et k + h - 1 > d
            g ← k
            d ← k + h - 1
        G[k] ← g
        D[k] ← d
    renvoyer L, G, D sur les indices de 2 à n
```

Si $k>d$, on entre dans la boucle de comparaison avec $h=0$. Sinon, on utilise la partie de la valeur antérieure qui tient dans l’intervalle. Le test $k+h\le d$ caractérise alors Q3b, où le désaccord est connu. Dans le cas complémentaire, la première lettre à lire est juste après $d$. L’évaluation conditionnelle de `et alors` empêche tout dépassement. Enfin, la mise à jour demande une copie non vide et un progrès strict du bord droit.

**Rappel de cours sur le coût amorti.** Le coût total d’une boucle imbriquée se majore parfois en comptant les événements sur l’exécution entière. Ici, deux types de comparaisons suffisent.

- Un succès porte sur un indice strictement supérieur à l’ancien $d$. Ces indices croissent pendant la boucle et le dernier est inclus dans le nouvel intervalle. Deux succès explicites ne peuvent donc pas utiliser la même position à droite.
- Un échec met fin à la boucle courante. Il y en a au plus un par départ.

Il y a au plus $n$ succès et $n-1$ échecs pour $n\ge 2$. Les autres opérations sont en nombre borné par départ ou par comparaison. **Temps, nombre de comparaisons et taille des tableaux sont en $O(n)$.**

> [!PIEGE]
> Pour un mot formé d’une seule lettre répétée, même la plus longue copie peut atteindre la fin du mot. Le test de borne doit précéder la lecture. Une position fictive d’arrêt n’est jamais une position que l’on peut consulter.

### Q5

> [!INDICATION]
> Dans le mot construit par l’énoncé, repérer le premier caractère du texte puis celui d’indice $i$. Examiner le rôle de la lettre qui suit immédiatement le motif dans le préfixe.

#### Solution

Écrivons $m=|P|$ et $n=|T|$. Si le motif est vide, la réponse se compose des $n+1$ coupures. Sinon, on calcule la table de Q4 pour $P\#T$. Le séparateur occupe la position $m+1$. La position $i$ de $T$ est donc décalée de $m+1$.

Un accord sur les $m$ premières lettres est exactement une occurrence de $P$. La comparaison ne peut aller plus loin, puisqu’il faudrait retrouver $\#$ à l’intérieur du texte, ou bien on a déjà atteint sa fin. Le test d’occurrence est ainsi

$$\boxed{L(m+1+i)=m}$$

On énumère les positions $i$ de 1 à $n$ qui satisfont le test. Par exemple, pour `aba#ababa`, les accords de longueur 3 commencent en 5 et 7 dans le mot assemblé. En retirant le décalage 4, on retrouve 1 et 3.

La taille de la table est linéaire en $m+n+1$ et le dernier parcours lit $n$ valeurs. **La recherche s’effectue en $O(m+n)$** pour une entrée non vide.

## Partie 3 — Arbre des suffixes

**Rappel de cours.** Dans un arbre de préfixes, deux mots partagent le chemin de leur plus long préfixe commun. Ici, on comprime une suite d’arêtes sans branchement en une seule arête portant plusieurs lettres. L’intervalle $[a,b]$ attaché au nœud d’arrivée représente $s[a..b]$. Un chemin peut donc finir au milieu d’une arête.

Pour un sommet $v$, notons $W(v)$ le mot lu jusqu’au bout de son arête entrante. L’« étiquette depuis la racine » de la page 4 exclut cette dernière arête. Elle vaut donc $W(u)$ pour chaque fils de $u$. Les Q8 à Q10 emploient le mot du **point de branchement**, arête entrante incluse. La racine porte le mot vide. Dans la suite, $n=|s|$ et, pour un mot vide, on retient la racine seule.

### Q1

> [!INDICATION]
> Numéroter les lettres du mot exactement comme il est imprimé. Partir d’une seule arête portant le mot entier. À quel moment faut-il créer une deuxième arête issue de la racine ?

> [!INDICATION]
> Lorsqu’une nouvelle lettre est incompatible avec la suite d’une arête, couper celle-ci après la dernière lettre commune. Conserver les indices du morceau restant de l’ancienne arête.

#### Solution

Le mot `mississipi` a dix lettres et un seul `p`.

| Indice | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lettre | m | i | s | s | i | s | s | i | p | i |

Une branche ajoutée à l’étape $i$ porte immédiatement le facteur $s[i..10]$. C’est pourquoi de nombreuses lectures ultérieures réussissent sans modification.

- À l’initialisation, la racine a un fils $[1,10]$. Les étapes 2 et 3 ajoutent les fils $[2,10]$ et $[3,10]$ à la racine. L’étape 4 ne nécessite aucun ajout.
- À l’étape 5, au stade 4, il faut lire `si`. L’ancienne branche commençant en 3 commence par `ss`. On isole donc `s`, puis on lui donne deux fils, l’ancien reste $[4,10]$ et le nouveau $[5,10]$.
- Les étapes 6 à 8 laissent l’arbre inchangé. En particulier, `issi` à partir de 5 est déjà lisible à partir de 2.
- À l’étape 9, on veut lire `issip`, `ssip`, `sip`, `ip` puis `p` aux stades 5 à 9. Les quatre premiers imposent des scissions après `issi`, `ssi`, `si` et `i`. Le dernier ajoute un fils à la racine. Ces cinq nouvelles feuilles portent toutes $[9,10]$.
- À l’étape 10, `i` se lit déjà depuis la racine.

Chaque ligne ci-dessous donne l’arête entrante d’un sommet. Une flèche indique l’origine du suffixe associé à une feuille. Une insertion à un sommet place le nouveau fils en tête. Lors d’une scission, l’ancien reste vient devant la nouvelle feuille.

```text
[1,0] racine
├── [9,10] pi                          → 9
├── [3,3] s
│   ├── [4,5] si
│   │   ├── [6,10] ssipi               → 3
│   │   └── [9,10] pi                  → 6
│   └── [5,5] i
│       ├── [6,10] ssipi               → 4
│       └── [9,10] pi                  → 7
├── [2,2] i
│   ├── [3,5] ssi
│   │   ├── [6,10] ssipi               → 2
│   │   └── [9,10] pi                  → 5
│   └── [9,10] pi                      → 8
└── [1,10] mississipi                  → 1
```

On obtient **neuf feuilles**. Le dixième suffixe est le mot `i`, qui s’arrête au sommet interne de mot `i`. La Q11 expliquera comment lui réserver sa propre feuille.

> [!METHODE]
> Pour vérifier une feuille, concaténer les étiquettes depuis la racine. Par exemple, `s`, puis `si`, puis `pi` donnent `ssipi`, suffixe de départ 6. Le 9 de l’intervalle final indique le début de la dernière arête.

### Q2

> [!INDICATION]
> Distinguer les deux indices des boucles. Où le chemin demandé au stade $j$ a-t-il été établi à l’étape précédente ? Que vaut-il pour le dernier stade ?

#### Solution

L’invariant de fin d’étape $i$ est le suivant. Pour tout départ $j$ de 1 à $i$, le chemin portant $s[j..i]$ existe et restera présent.

**Initialisation.** Le chemin de la première lettre est déjà contenu dans l’arête initiale $[1,n]$ dès que $n$ est positif.

**Conservation des chemins.** Quand `trouve` réussit, rien ne change. En cas d’ajout à un sommet, tous les anciens fils restent présents. En cas de scission, l’ancienne arête $[a,b]$ devient deux arêtes consécutives $[a,z]$ et $[z+1,b]$ sur l’ancien chemin. Leur concaténation restitue le même mot et le second morceau conserve les anciens descendants.

**Hérédité.** Supposons l’invariant établi à l’étape $i-1$. Pour $j<i$, le chemin de $s[j..i-1]$ existe donc avant l’étape $i$ et les premiers stades n’ont pu le détruire. Pour $j=i$, il s’agit du mot vide à la racine. Si l’on ne peut pas continuer par $s[i]$, on greffe exactement à cet endroit l’arête $[i,n]$, quitte à scinder l’arête traversée. La première lettre de la nouvelle arête suffit à établir le chemin de $s[j..i]$.

On obtient ainsi **le chemin demandé avant chaque appel** et l’invariant de fin d’étape pour tous les départs.

### Q3

> [!INDICATION]
> Étudier séparément l’ajout d’un fils et la scission. Dans le second cas, quelle comparaison a provoqué la scission ?

> [!INDICATION]
> Pour l’unicité, examiner attentivement ce que signifie « se terminer » si la lecture s’arrête juste à un branchement.

#### Solution

La racine ne possède initialement qu’un fils. Supposons que les arêtes issues de chaque sommet aient des premières lettres distinctes avant un appel.

- En l’absence de modification, la propriété subsiste.
- Pour un ajout en fin d’arête, la nouvelle lettre $s[i]$ n’est l’initiale d’aucun fils. Sinon le chemin demandé aurait existé.
- Si l’on coupe une arête après l’indice $z$, la partie conservée en haut commence toujours par la même lettre. Les deux nouveaux fils commencent respectivement par $s[z+1]$ et $s[i]$, lettres dont la différence a imposé la coupure. Le morceau du bas conserve son ancienne famille de fils.

Par récurrence, **chaque lettre détermine au plus une arête sortante**. Le chemin lisant un mot est donc unique s’il existe. À l’intérieur d’une arête aucune décision n’est nécessaire.

Il reste à désigner le nœud terminal. Pour un mot non vide $t$, on retient l’arête sur laquelle on vient de consommer la dernière lettre, y compris si c’est la dernière lettre de l’arête. L’étiquette $e$ lue avant celle-ci est ainsi un préfixe **strict** de $t$. Pour le mot vide, on retient la racine et la position 0.

Cette précision est nécessaire. Avec les deux préfixes larges écrits en Q3, pour le mot `s`, les sommets internes de mots `ssi` et `si` de Q1 conviennent tous deux. Dans les deux cas, $e$ vaut déjà `s`. Le chemin physique est le même, mais on aurait le choix entre plusieurs arêtes sur lesquelles aucune lettre n’a été consommée. Enfin, `trouve` peut renvoyer une feuille lorsque la dernière lettre lue est sur son arête, comme l’exige le cas 1.

### Q4

> [!INDICATION]
> Compter d’abord les appels à `ajoute`. Pour borner le coût d’un appel, se servir du fait qu’une arête différente de l’étiquette vide de la racine consomme au moins une lettre.

#### Solution

À l’étape $i$, il y a $i$ stades. Pour $n\ge 1$, le nombre total d’appels est

$$N=\frac{n(n+1)}2-1$$

Un chemin lu à partir de la racine contient au plus $n$ arêtes, car leurs étiquettes sont non vides. Le modèle de coût donne ainsi $O(n)$ pour `trouve`. Créer une feuille, modifier deux bornes ou rattacher une liste existante de fils demande un nombre borné d’opérations. En particulier, les étiquettes sont représentées par leurs indices.

Le produit des deux majorations donne **$O(n^3)$ opérations**. Il s’agit d’une majoration du coût du programme initial.

### Q5

> [!INDICATION]
> Pour une feuille, distinguer l’origine du suffixe complet et le début de son arête terminale. Suivre ces deux indices quand une arête est coupée.

> [!INDICATION]
> Lorsqu’une feuille est créée, le facteur qui a imposé cet ajout pouvait-il déjà apparaître plus à gauche dans le mot ?

#### Solution

Appelons **origine** le départ du suffixe lu de la racine jusqu’à une feuille. Suivons une insertion au stade $q$ de l’étape $h$. Le chemin existant porte $s[q..h-1]$ et l’arête ajoutée porte $s[h..n]$. L’origine est donc $q$. Les scissions ne modifient pas ce suffixe complet. Sur la dernière arête, les indices restent les indices réels des lettres du suffixe, même si son début est repoussé vers la droite.

Deux observations permettent de suivre une feuille.

**1. Le préfixe qui a motivé la création n’est pas apparu plus tôt.** Si $s[q..h]$ apparaissait en $p<q$, cette occurrence finirait en $p+h-q$, avant l’étape de création. Son chemin serait déjà présent par Q2. Cela contredit l’échec ayant provoqué l’insertion. Pour la feuille initiale, il n’existe aucun départ avant 1.

**2. Une feuille d’origine supérieure au stade courant ne peut témoigner de la lecture.** Considérons le stade $j$ de l’étape $m$. Supposons qu’une feuille d’origine $q>j$, créée à une étape $h\le m$, ait un chemin commençant par $s[j..m]$. Son préfixe de création tient tout entier dans le mot lu, car

$$h-q+1\le m-j+1$$

Il apparaîtrait donc en $j$, à gauche de $q$, ce qui contredit l’observation 1.

Au cas 1 du stade $j$ de l’étape $i$, la dernière lettre lue sur l’arête d’une feuille est à la position $i$. La longueur lue étant $i-j+1$, cette feuille a pour origine $j$.

Aux étapes suivantes, $s[j..m]$ est toujours un préfixe du suffixe de cette feuille. Une autre origine plus petite est exclue par l’observation 1 appliquée à la feuille $j$. Une origine plus grande est exclue par l’observation 2. Une nouvelle feuille de même origine ne peut être créée, puisque le suffixe est déjà représenté.

Chaque sommet interne non racine a au moins deux fils, car il est apparu par scission. Un chemin non vide qui se poursuit vers une seule feuille se termine donc sur l’arête de cette feuille. La lettre finale a alors l’indice $m$. **On reste au cas 1 pour le même stade à toutes les étapes ultérieures.**

> [!METHODE]
> Les trois cas se distinguent par l’état de la lecture. Dans le cas 1 on lit sur la feuille du départ traité. Dans le cas 2 il manque la lettre d’extension. Dans le cas 3 la lecture réussit grâce à une occurrence antérieure, comme on va le montrer.

### Q6

> [!INDICATION]
> Prendre une feuille prolongeant le chemin déjà reconnu. Comparer son origine au stade courant grâce à Q5. Que deviennent deux occurrences égales quand on les ampute du même préfixe ?

#### Solution

Au cas 3, $s[j..i]$ est lisible. Choisissons une feuille sous son point d’arrivée et notons $q$ son origine. L’observation 2 de Q5 exclut $q>j$. Si $q=j$, le raisonnement de Q5 montrerait que la lecture aboutit sur la feuille d’origine $j$ à l’indice $i$, ce qui serait le cas 1. On a donc $q<j$.

Le mot lu possède une occurrence antérieure qui finit à l’indice $r=q+i-j$, strictement inférieur à $i$. En supprimant les $h$ premières lettres des deux occurrences, on obtient pour chaque entier $h$ de 1 à $i-j$

$$s[j+h..i]=s[q+h..r]$$

Le membre de droite est déjà représenté depuis l’étape $r$, par Q2. Le stade $j+h$ ne peut donc nécessiter une insertion. Il ne peut pas non plus donner le cas 1, car une feuille de cette origine aurait son préfixe de création reproduit à la position antérieure $q+h$. Il reste **le cas 3 pour tous les stades suivants de cette même étape**.

> [!PIEGE]
> Les deux résultats de persistance ne se lisent pas dans le même sens. Q5 fixe le départ et fait avancer la fin. Q6 fixe la fin et fait avancer le départ.

### Q7

> [!INDICATION]
> Dans le tableau triangulaire des appels, quels stades peut-on sauter en début d’étape grâce à Q5 ? Quel événement permet d’abandonner la fin de la ligne grâce à Q6 ?

#### Solution

Une insertion au stade $j$ ajoute le suffixe entier d’origine $j$. L’argument de Q5 s’applique donc à cette feuille dès l’étape suivante. Puisqu’il suffit de s’arrêter au premier cas 3, les feuilles sont créées dans l’ordre des origines, sans trou. On maintient $j$, le plus petit départ encore dépourvu de feuille.

Au départ, l’unique feuille est celle d’origine 1. On initialise donc $j$ à 2. Cette variable survit au passage à l’étape suivante.

```text
initialiser A comme dans l’énoncé pour n ≥ 1
j ← 2
pour i de 2 à n
    tant que j ≤ i
        si le chemin s[j..i] existe dans A
            sortir de la boucle tant que
        insérer la feuille [i,n] au point atteint pour s[j..i-1]
        j ← j + 1
renvoyer A
```

Le test et la localisation du point d’insertion s’obtiennent par le même appel à `trouve`. Lors d’une insertion, on passe au départ suivant. Lors d’un succès, le départ courant n’a pas encore sa feuille et doit être repris à l’étape suivante.

Pour le mot de Q1, au début de l’étape 9, on a déjà les feuilles d’origines 1 à 4. Les cinq insertions de cette étape font passer $j$ de 5 à 10. La lecture au départ 10 réussit à l’étape 10 et aucune feuille ne s’ajoute.

Chaque itération augmente $j$ ou termine une étape. Le premier événement survient au plus $n-1$ fois, le second aussi. On a donc **$O(n)$ itérations utiles** et **$O(n^2)$ opérations** tant que l’on recherche chaque chemin depuis la racine. Le nombre d’itérations du programme de départ était déjà quadratique. L’amélioration porte bien sur le coût total.

### Q8

> [!INDICATION]
> Relever les deux lettres qui suivent le mot au point de scission, l’une sur l’ancienne branche et l’autre sur la branche ajoutée.

> [!INDICATION]
> Supprimer la première lettre de chacune des deux occurrences ainsi prolongées. Chercher à quelle étape, ou à quel stade, l’existence de chacun de ces chemins est garantie.

#### Solution

Le stade $j$ de l’étape $i+1$ provoque une scission après $x=s[j..i]$. La prochaine lettre sur l’ancienne branche est $b$. Celle de l’occurrence en cours est $c=s[i+1]$. On a $b\ne c$. Écrivons $x=ay$, où $a$ est une lettre et $y=s[j+1..i]$.

Pour déplacer le branchement de $ay$ vers $y$, il faut localiser les deux continuations de $y$.

| Mot à retrouver | Départ d’une occurrence | Fin de l’occurrence |
| --- | --- | --- |
| $yb$ | $q+1$ si l’ancienne occurrence de $ayb$ commence en $q$ | $q+i+1-j$ |
| $yc$ | $j+1$ | $i+1$ |

D’après l’ordre des insertions établi en Q7, toute ancienne feuille témoin commence en $q<j$. La première ligne finit donc au plus en $i$. On sait par Q2 que son chemin existait dès avant le début de l’étape $i+1$.

La seconde ligne est justement le mot à traiter au stade $j+1$. Son chemin est donc présent au plus tard à la fin de ce stade. Or, à l’intérieur d’une même arête, il n’y a qu’une seule lettre suivante. Les deux continuations distinctes imposent **un sommet explicite de mot $y$**, ou la racine si $y$ est vide.

Dans l’exemple, à l’étape 9, le sommet `issi` vient de la divergence entre `issis` et `issip`. En enlevant la première lettre, on obtient `ssis` et `ssip`. Leur divergence impose le sommet `ssi`. Il est effectivement créé au stade suivant.

> [!METHODE]
> Le lien suffixe d’un branchement de mot $ay$ vise le branchement de mot $y$. Q8 donne à la fois l’existence de la cible et le moment où l’on pourra enregistrer le lien.

### Q9

> [!INDICATION]
> Plutôt que de soustraire les longueurs des deux mots, associer à chaque branchement du premier chemin un branchement sur le second. Vérifier que deux images différentes ne se confondent pas.

#### Solution

**Rappel de cours.** Dans un arbre comprimé, la profondeur en lettres est la somme des longueurs d’arêtes. La profondeur $\operatorname{Prof}$ du sujet compte les sommets rencontrés. Les deux différences de profondeur peuvent être différentes. Compter en arêtes au lieu de compter en sommets change toutes les profondeurs d’une même unité et préserve leurs différences.

Soit un lien de $v_1$ vers $v_2$. Écrivons $W(v_1)=ay$ et $W(v_2)=y$. Sur le chemin vers $v_1$, extrémité comprise, tout sommet autre que la racine est un branchement. Son mot s’écrit $au$, où $u$ est préfixe de $y$. Par Q8, son lien aboutit au sommet de mot $u$, situé sur le chemin vers $v_2$.

Les mots initiaux ont des longueurs strictement croissantes. En retirant une lettre à chacun, ces longueurs restent distinctes. On a donc placé dans le chemin d’arrivée autant de sommets distincts qu’il y a de sommets non racine dans le chemin de départ.

$$\boxed{\operatorname{Prof}(v_1)-\operatorname{Prof}(v_2)\le 1}$$

Dans l’arbre achevé, tous ces liens existent. Pour utiliser l’inégalité pendant la construction, il suffira que les cibles des liens du chemin de départ soient déjà explicites. C’est le point à contrôler en Q10.

### Q10

> [!INDICATION]
> Avant d’examiner la lettre de l’étape courante, quelle portion du chemin est déjà connue ? La représenter par un sommet et une portion d’arête.

> [!INDICATION]
> Après une scission, le branchement nouveau peut ne pas encore avoir de lien. Trouver un sommet un peu plus haut dont le lien est déjà disponible. Comment redescendre sur un chemin dont on connaît l’existence ?

> [!INDICATION]
> Pour compter les arêtes sautées au cours des descentes, prendre comme compteur la profondeur en arêtes du dernier sommet entièrement atteint. Utiliser Q9 pour contrôler ses baisses.

#### Solution

Le programme de Q7 n’examine plus qu’un nombre linéaire de stades. Ce qui coûte encore cher est de repartir de la racine pour retrouver, à chaque stade, un mot que l’on sait présent. Conservons sa position d’un stade au suivant.

**Représenter la position active.** Avant le stade $j$ de l’étape $m$, le chemin de $x=s[j..m-1]$ est connu. On garde un sommet $B$ et un reste $w$ vérifiant

$$x=W(B)w$$

Le sommet $B$ est le dernier atteint en entier. Le reste est vide ou strictement plus court que l’arête engagée. Il suffit d’enregistrer ses bornes dans $s$. Au premier stade utile, le stade 2 de l’étape 2, le mot est vide et $B$ est la racine.

Chaque sommet possède un tableau de fils classés par initiale, un pointeur vers son père et, pour les sommets internes hors racine, un lien suffixe dès qu’il est connu. Le coût du tableau est constant puisque l’alphabet est fixé.

**Tester l’extension.** Si $w$ est vide, on consulte le fils de $B$ d’initiale $s[m]$. Si $w$ est non vide, on compare $s[m]$ à la prochaine lettre sur l’arête. Ces deux tests prennent un temps constant.

- En cas de succès, on avance d’une lettre en remplaçant si nécessaire le sommet courant par l’extrémité de l’arête et en vidant le reste. On passe à l’étape $m+1$ sans modifier $j$. La position obtenue désigne bien $s[j..m]$.
- En cas d’échec, on greffe la feuille $[m,n]$ au bout de $x$. Si ce point est intérieur à une arête, on insère un sommet entre son père et son ancienne extrémité. Cette extrémité conserve son identité et ses liens. Seuls son père et le début de son arête changent.

**Passer au stade suivant après une insertion.** Il faut enlever la première lettre du mot $x$ pour obtenir $s[j+1..m-1]$. On garde à cet effet les valeurs de $B$ et de $w$ antérieures à l’insertion. Si $x$ est vide, on vient de traiter le dernier stade. On repart à la racine avec $j=m+1$ à l’étape suivante. Dans les autres cas, on incrémente $j$ et l’on effectue la descente suivante.

| Ancienne position | Point de départ | Mot à parcourir |
| --- | --- | --- |
| $B$ hors racine | cible du lien de $B$ | $w$ entier |
| $B$ à la racine | racine | $w$ privé de sa première lettre |

En effet, dans le premier cas, le lien a déjà enlevé la première lettre de $W(B)$. Dans le second, la lettre à retirer appartient au reste lui-même.

**Sauter les arêtes.** On sait par Q2 que le mot recherché est présent. Si le mot restant à parcourir est décrit par $s[a..b]$, la descente se fait ainsi à partir du sommet $U$ fourni par le tableau.

```text
DESCENDRE(U, a, b)
    tant que a ≤ b
        V ← fils de U d’initiale s[a]
        longueur ← fin(V) - début(V) + 1
        si b - a + 1 < longueur
            renvoyer (U, s[a..b])
        a ← a + longueur
        U ← V
    renvoyer (U, ε)
```

Les lettres intérieures d’une arête n’ont pas à être vérifiées. Lorsque la longueur restante égale celle de l’arête, on atteint son extrémité avec un reste vide. Ainsi le test d’extension du prochain stade utilisera le bon tableau de fils.

**Construire les liens.** Quand une scission crée le sommet de mot $x$, la position obtenue après le passage au suffixe est précisément sa cible. Si elle est explicite, on renseigne le lien. Sinon, on garde en attente le sommet qui vient d’être créé. Q8 garantit que le stade suivant rend la cible explicite par scission. On résout l’attente avant de mémoriser à son tour le nouveau sommet.

Il ne peut donc manquer en début de stade que le lien du sommet créé au stade précédent. Son mot est plus long d’une lettre que le mot actif $x$. Il ne peut s’agir de $B$ ni d’un ancêtre de $B$. Le lien à suivre est disponible et l’argument de Q9 vaut sur tout son chemin source.

**Compter le coût de l’ensemble des descentes.** Soit $\Phi$ la profondeur en arêtes du dernier sommet complètement atteint. On la mesure en conservant le sommet $B$ d’avant la scission jusqu’au départ de la descente.

- Un succès ne diminue jamais $\Phi$.
- Un départ par lien suffixe fait perdre au plus une unité par Q9. Le départ depuis la racine lorsque $B$ est la racine n’en fait perdre aucune.
- Chaque arête sautée entièrement fait gagner une unité. Il y a au plus un déplacement partiel par descente.

Initialement $\Phi$ est nul et sa valeur finale est au plus $n$. Si $S$ désigne le nombre d’arêtes sautées et $F$ le nombre de liens suivis, le bilan des variations donne

$$S\le n+F$$

Comme il y a au plus un lien suivi par stade et que Q7 borne le nombre de stades par $O(n)$, le nombre total de sauts est linéaire. Toutes les autres opérations coûtent un temps constant par stade. On crée au plus deux sommets par insertion, d’où **un temps et un espace en $O(n)$**.

> [!PIEGE]
> Le test de la lettre suivante est constant. Une descente peut traverser plusieurs arêtes. C’est le bilan sur toute la construction qui donne le coût constant amorti par stade utile.

### Q11

> [!INDICATION]
> Chercher ce qui empêcherait un suffixe de finir sur une feuille. Examiner ensuite la position du symbole final dans deux suffixes de longueurs différentes.

#### Solution

En Q1, le suffixe `i` était préfixe d’un suffixe plus long. Dans $s\#$, une telle situation est impossible. Si un suffixe non vide était préfixe d’un autre, la dernière lettre $\#$ du premier apparaîtrait dans le second à la même distance du départ. Or $\#$ n’apparaît qu’une fois, tout à la fin. Les deux suffixes auraient donc même longueur et seraient identiques.

Après l’étape finale, chaque suffixe non vide a son chemin par Q2. Si son point d’arrivée n’était pas une feuille, on pourrait poursuivre jusqu’à une feuille dont le mot serait un suffixe plus long, contradiction. Réciproquement, l’initialisation et les insertions ne produisent que des feuilles étiquetant des suffixes complets.

Il y a donc **exactement $n+1$ feuilles**. Les $n$ premières origines désignent les suffixes non vides de $s$ prolongés par $\#$. La dernière désigne $\#$ seul. Pour $s=\varepsilon$, il reste bien cette unique feuille.

## Partie 4 — Applications de l’arbre des suffixes

On peut aborder toute cette partie en admettant la construction de l’arbre en temps linéaire. L’arbre d’un mot $T$ est celui de $T\#$, avec un caractère final nouveau. On dispose d’une feuille par origine, y compris celle du caractère final seul.

**Rappel de cours.** Un parcours en profondeur permet de traiter un sommet à l’entrée, pour calculer une information héritée du père, ou à la sortie, pour combiner les résultats de ses fils. Chaque arête est parcourue deux fois. Si le travail local est borné, le temps est linéaire en nombre de sommets.

### Q1

> [!INDICATION]
> Prendre deux feuilles et remonter à leur dernier ancêtre commun. Où se trouvent les premières lettres qui distinguent les suffixes ? Examiner aussi deux suffixes dont l’un est préfixe de l’autre avant l’ajout du marqueur.

#### Solution

Fixons l’ordre des lettres et choisissons $\#$ plus petit que toute lettre ordinaire. Parcourons l’arbre en profondeur en visitant à chaque sommet les fils dans l’ordre croissant de la première lettre de leur arête. À la rencontre d’une feuille, émettons son origine, sauf pour la feuille de mot $\#$ seul.

Deux feuilles distinctes se séparent sur deux arêtes d’initiales différentes. Ces initiales sont les premières lettres différentes dans les deux suffixes terminés. L’ordre des visites est donc l’ordre lexicographique. Si le suffixe original le plus court est préfixe du plus long, sa lettre de divergence est $\#$, ce qui le place bien en tête des deux.

Pour `mississipi`, dans l’ordre alphabétique usuel, les origines triées sont

```text
10, 8, 5, 2, 1, 9, 7, 4, 6, 3
```

On retrouve d’abord `i`, puis `ipi`, puis les deux suffixes commençant par `issi`. Si les origines n’ont pas été stockées à la création des feuilles, on calcule la profondeur $h$ en lettres en ajoutant la longueur de chaque arête descendue. Pour un texte de longueur $n$, le suffixe terminé d’origine $q$ a $n+2-q$ lettres, donc

$$\boxed{q=n+2-h}$$

Avec $f$ feuilles et $b$ sommets internes, un arbre a $f+b-1$ arêtes. Dès que chaque sommet interne a au moins deux fils, leur nombre vérifie $b\le f-1$ par comptage des arêtes sortantes. Le cas du texte vide se traite directement. Comme les tableaux de fils sont de taille fixe, **le parcours coûte $O(n)$ pour $n>0$**.

> [!PIEGE]
> La liste des départs représente tous les suffixes en taille linéaire. Recopier toutes leurs lettres demanderait déjà $n(n+1)/2$ écritures.

### Q2

> [!INDICATION]
> Reformuler « le motif commence en $i$ » en une propriété du suffixe de départ $i$. Distinguer le temps de lecture du motif du temps nécessaire pour énumérer les réponses.

#### Solution

Soit $m$ la longueur du motif. Pour $m>n$, on renvoie immédiatement la liste vide. Sinon, une position $i$ convient exactement lorsque $P$ est préfixe du suffixe commençant en $i$.

On lit $P$ depuis la racine. À un sommet, on suit le fils désigné par la lettre suivante. Sur une arête, on compare les lettres du texte à celles du motif. Si une transition manque ou si deux lettres diffèrent, on répond par la liste vide. Si le motif est épuisé, on parcourt toutes les feuilles sous le point d’arrêt. Quand celui-ci est intérieur à une arête, on part du sommet au bout de cette arête.

Ces feuilles sont exactement celles dont le suffixe commence par le motif. Par exemple, pour `is` dans `mississipi`, la lecture s’arrête dans la branche menant à `issi`. Les deux feuilles de cette branche donnent les positions 2 et 5. Pour le motif vide, le point d’arrêt est la racine et on obtient les $n+1$ coupures.

La lecture coûte $O(m+1)$. Le raisonnement de Q1 appliqué au sous-arbre de $k$ feuilles montre que son parcours coûte $O(k+1)$. Ainsi la requête, une fois l’arbre construit, prend **$O(m+k+1)$**, donc $O(n+k)$ pour un texte non vide puisque les motifs trop longs sont rejetés d’emblée.

| Méthode | Préparation du texte | Recherche pour un motif non vide de longueur au plus $n$ |
| --- | --- | --- |
| Préfixes de la partie 2 | Aucune | $O(m+n)$ |
| Arbre des suffixes | $O(n)$ une seule fois | $O(m+k)$ |

Pour une seule recherche, les deux approches ont un coût total linéaire en la taille des entrées et de la sortie. Pour de nombreuses requêtes sur le même texte, l’arbre permet de ne parcourir que le chemin du motif puis les branches qui fournissent des réponses.

> [!PIEGE]
> En partie 3, Q10, on sautait des arêtes parce que l’existence du chemin était établie. Pour un motif arbitraire, une différence à l’intérieur d’une arête est possible. Il faut vérifier les lettres.

### Q3

> [!INDICATION]
> Regarder les deux lettres qui suivent les occurrences d’une répétition maximale. Si une occurrence se termine au bord droit, utiliser le caractère terminal de l’arbre.

> [!INDICATION]
> Traduire cette propriété locale en un point de l’arbre. Pour le dénombrement, décider si l’on compte des facteurs distincts ou des paires d’occurrences.

#### Solution

La partie 1 note dans le triplet le décalage de la dernière lettre. Ici, la tranche de la question emploie $t$ comme une longueur. Prenons donc un triplet $(i_1,i_2,t-1)$ au sens de la partie 1 et posons

$$u=T[i_1..i_1+t-1]$$

Les deux occurrences de $u$ sont suivies de lettres différentes. En effet, si la seconde finit au bord droit, elle est suivie de $\#$ et la première d’une lettre ordinaire. Sinon, des lettres égales rendraient possible le prolongement simultané à droite, en contradiction avec la maximalité.

Dans l’arbre, les suffixes de départs $i_1$ et $i_2$ lisent donc ensemble $u$, puis empruntent des arêtes différentes. La divergence impose un sommet explicite de mot $u$. Au sens de la page 4, l’étiquette depuis la racine de chaque fils exclut son arête entrante. **Deux fils distincts ont donc bien $u$ pour étiquette depuis la racine.**

Deux mots distincts ne peuvent aboutir au même sommet. L’arbre a $n+1$ feuilles, donc au plus $n$ branchements par le comptage de Q1. On obtient **$O(n)$ répétitions maximales distinctes**.

> [!PIEGE]
> Dans le mot formé de $r$ blocs `bac` suivis de $r$ blocs `dae`, chaque `a` du premier groupe peut être apparié à chacun des `a` du second. Les contextes diffèrent des deux côtés. Cela donne $r^2$ triplets maximaux pour le seul mot `a`.

### Q4

> [!INDICATION]
> Le branchement renseigne sur les prolongements à droite. Quelle information peut-on lire à partir de l’indice d’une feuille pour tester un prolongement à gauche ?

> [!INDICATION]
> Deux feuilles qui diffèrent à gauche peuvent appartenir au même fils. Dans ce cas, choisir une feuille sous un autre fils et la comparer aux deux premières.

#### Solution

Pour une occurrence au début du texte, on utilise un symbole spécial de début, absent de l’alphabet. À la feuille d’origine $i$, on associe ce symbole si $i=1$ et la lettre $T[i-1]$ sinon. Cette information est le contexte gauche de tout facteur qui débute en $i$.

En remontant l’arbre, on calcule en chaque sommet $v$ l’ensemble $C(v)$ des contextes gauches de ses feuilles par union des ensembles de ses fils. On conserve aussi une origine témoin et la profondeur en lettres. On sélectionne **les branchements autres que la racine pour lesquels $C(v)$ contient au moins deux symboles**.

**Nécessité.** D’après Q3, une répétition maximale non vide conduit à un branchement hors racine. Si les deux contextes gauches de ses occurrences étaient identiques, on pourrait prolonger à gauche. Le symbole de début traite le cas où cette extension sort du texte.

**Suffisance.** Choisissons deux feuilles de contextes gauches différents sous un sommet sélectionné.

- Si les feuilles relèvent de deux fils différents, elles ont également des contextes droits différents.
- Si elles relèvent du même fils, prenons une troisième feuille sous un autre fils. Son contexte gauche diffère d’au moins un des deux premiers. En l’appariant avec la feuille correspondante, on obtient une paire différente à gauche et à droite.

Le mot du sommet admet donc deux occurrences qui ne se prolongent ensemble d’aucun côté. Il est maximal au sens de la partie 1.

Chaque ensemble est de taille bornée par le cardinal de l’alphabet augmenté du symbole de début. Pour une profondeur $h$ et une origine témoin $q$, on émet le facteur $T[q..q+h-1]$ par ses bornes. Il n’est émis qu’une fois, à son unique sommet. **Le temps et l’espace sont linéaires.**

> [!METHODE]
> Pour contrôler la taille de sortie, essayer le texte $a^n$. Chaque longueur de 1 à $n-1$ donne une répétition maximale si l’on apparie le préfixe et le suffixe de cette longueur. Les références sont linéaires en nombre, mais écrire tous les mots en toutes lettres coûterait un temps quadratique.

### Q5

> [!INDICATION]
> Faire entrer les suffixes des deux textes dans une structure commune en conservant leur provenance. Empêcher qu’une lecture commune traverse la séparation des textes.

> [!INDICATION]
> Si deux suffixes de provenances différentes atteignent le milieu d’une arête, peuvent-ils se séparer avant son extrémité ? En déduire où chercher le facteur le plus long.

#### Solution

Si l’un des mots est vide, on renvoie $\varepsilon$. Sinon, choisissons deux symboles nouveaux et distincts $\#_1$ et $\#_2$. On applique la construction de la partie 3 au mot

$$S=s\#_1t\#_2$$

Le caractère $\#_2$ est le marqueur terminal. Le premier sépare les mots. On colore une feuille en bleu si le suffixe commence dans $s$, en rouge s’il commence dans $t$. Les deux feuilles qui commencent sur les marqueurs restent sans couleur.

Un facteur commun non vide apparaît au début d’au moins un suffixe bleu et d’au moins un suffixe rouge. Réciproquement, le mot d’un chemin commun à deux telles feuilles est bien un facteur des deux textes. Il ne peut traverser un séparateur, car un symbole unique ne peut être rencontré au même décalage depuis deux départs différents.

On calcule en descendant la longueur totale des étiquettes lues. En remontant, on transmet les couleurs présentes et, si elle existe, l’origine d’une feuille bleue. Tout point situé à l’intérieur d’une arête a les mêmes feuilles sous lui que le sommet d’arrivée de cette arête. Si les deux couleurs y sont présentes, on peut donc aller jusqu’à ce sommet sans en perdre aucune.

Il suffit de garder **un sommet portant les deux couleurs dont la profondeur en lettres est maximale**. Avec l’origine bleue $q$ et la profondeur $h$ retenues, la réponse est $s[q..q+h-1]$. Si seule la racine est bicolore, on renvoie $\varepsilon$.

Avec `banane` et `canal`, par exemple, les suffixes commençant en 2 partagent `ana`, puis se séparent sur `n` et `l`. Aucun facteur plus long n’est commun. Ce sont bien les trois lettres lues qui mesurent la longueur du résultat.

La construction et les deux parcours demandent **$O(|s|+|t|+1)$ opérations**. L’algorithme direct de la partie 1 essayait les paires de départs. Ici, chaque branchement permet de considérer simultanément toutes les feuilles qui en descendent.

## Bilan

Pour reprendre le sujet sans aide, trois vérifications sont particulièrement utiles.

- **Indices.** Refaire la partie 2 sur `aabcaabdaaabc`. Expliquer pourquoi l’indice 6 ne demande aucune comparaison nouvelle, tandis que l’indice 10 oblige à poursuivre jusqu’à la dernière lettre.
- **Coût amorti.** Dans le calcul des préfixes, une comparaison réussie avance la frontière explorée. Dans la construction de l’arbre, un saut entier augmente une profondeur dont les diminutions sont bornées. Dans les deux cas, le comptage sur l’exécution entière donne la borne linéaire.
- **Information portée par l’arbre.** Les origines des feuilles répondent à la question « où ? ». Les fils d’un sommet distinguent les continuations. Les informations remontées des feuilles permettent de savoir ce qui précède chaque occurrence ou dans quel texte elle se trouve.

Pour contrôler une solution, distinguer systématiquement une longueur d’un décalage, une profondeur en lettres d’un nombre d’arêtes et un mot répété d’un couple de ses occurrences.
