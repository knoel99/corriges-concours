# ENS de Lyon Second concours — Informatique 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de trois heures « Recherche de chaînes de caractères » compare l’algorithme naïf, une recherche par table de transitions et l’algorithme de Knuth-Morris-Pratt (KMP). Elle étudie leur correction et le nombre d’accès au texte.

On note $m=|M|$ et $t=|T|$. On traite les motifs non vides, conformément à la définition d’occurrence. Les indices de l’énoncé et les positions renvoyées commencent à $1$. Dans le code Python, le tableau des valeurs de $S$ est représenté par la liste dont la première case contient $S[1]$.

Les préliminaires demandent de repérer des indices et d’interpréter un coût en nombre d’accès. La partie 2 demande de justifier les bornes des indices, puis de construire un pire cas. La partie 3 associe d’abord un état à chaque préfixe lu du texte. Elle montre ensuite comment KMP réutilise les comparaisons réussies à partir d’un tableau calculé sur les préfixes du motif.

Sur trois heures, on peut consacrer environ 40 minutes aux deux premières parties, une heure aux transitions et une heure à KMP, puis garder 20 minutes pour relire les preuves et les indices. En cas de blocage sur Q3.9, on peut passer à Q3.10 puis à l’analyse de KMP. Q2.1 à Q2.4, Q3.1 à Q3.4 et Q3.11 offrent des calculs courts à traiter avec soin.

## Partie 1 — Préliminaires

Le raisonnement part de l’indice d’un bloc de longueur fixée, puis examine les conditions dans lesquelles le nombre de lectures mesure le temps de recherche.

### Q1.1

> [!INDICATION]
> Repérez les départs portant la première lettre du motif, puis vérifiez le bloc associé à chacun dans l’ordre du texte.

#### Solution

Les départs possibles qui commencent par un `a` sont $1$, $4$ et $6$. Les blocs de longueur trois correspondants sont respectivement `abd`, `aba` et `abc`.

$$
\boxed{\operatorname{Match}(\texttt{abc},\texttt{abdababc})=6}
$$

### Q1.2

> [!INDICATION]
> Comparez le coût d’une lecture de $T$ à celui des opérations que l’algorithme effectue entre deux lectures.

> [!INDICATION]
> Distinguez le coût d’une recherche du coût de préparation de ses données.

#### Solution

Le décompte est pertinent si les lectures du texte dominent le coût, par exemple si $T$ est stocké sur un support plus lent que celui de $M$. Il représente aussi le temps de la recherche à un facteur constant près lorsque les lectures ont un coût comparable et que les opérations qui les accompagnent prennent globalement un temps proportionnel à leur nombre.

Le décompte devient insuffisant si un prétraitement du motif coûte cher, si le calcul entre deux lectures peut être long ou si les lectures ont des coûts très différents selon leur localisation. **Il faut alors compter séparément le prétraitement et le travail effectué pendant la recherche.**

Un même motif peut servir à plusieurs recherches. Dans ce cas, on ne construit sa table qu’une fois, et la répartition entre préparation et lecture dépend du nombre de textes traités. Si le texte est court et l’alphabet grand, remplir une table dense peut demander plus de travail que lire le texte tout entier.

## Partie 2 — Un algorithme naïf

Le programme fixe le début du bloc, puis avance dans le motif tant que les lettres correspondent. La figure 1 contient deux mécanismes de sortie de la boucle interne, qu’il faut distinguer dans une trace.

**Rappel de cours.** Un invariant est une propriété vraie à un point choisi de la boucle chaque fois que l’exécution atteint ce point. Pour justifier des accès à un tableau dans une condition de boucle, choisissez le point qui précède l’évaluation de la condition. Vérifiez la propriété à l’initialisation, puis lors de tout retour à ce point.

### Q2.1

> [!INDICATION]
> À chaque nouveau départ, revenez à la ligne 5. Pour lire la position dans le texte, combinez le départ $i$ et le rang $k$.

> [!INDICATION]
> Repérez aussi la sortie déclenchée à l’intérieur de la boucle lorsqu’une comparaison réussit.

#### Solution

| $i$ | $k$ à la sortie | Cause de la sortie |
| --- | --- | --- |
| 1 | 4 | `c` comparé à `b` |
| 2 | 1 | `a` comparé à `b` |
| 3 | 4 | `c` comparé à `b` |
| 4 | 1 | `a` comparé à `b` |
| 5 | 5 | Égalité du dernier caractère et **retour de l’indice $5$** à la ligne 8 |

Au départ $i=3$, les trois lettres `aba` coïncident, puis la ligne 6 teste `c` contre `b` à la position $6$ du texte. Au départ $i=5$, le bloc reconnu est $T[5\ldots 9]$. La ligne 8 provoque le retour avant que $k$ ait pu être incrémenté à nouveau.

### Q2.2

> [!INDICATION]
> Suivez l’initialisation et les modifications de $k$. À quel moment l’algorithme revient-il à la ligne 6 ?

> [!INDICATION]
> Utilisez ensuite la dernière valeur possible du départ pour borner l’indice lu dans le texte.

#### Solution

Pour chaque départ $i$ de la boucle externe, $k$ vaut initialement $1$. Un test réussi avec $k=m$ provoque un retour immédiat. Toute incrémentation est donc effectuée avec $k<m$. À chaque évaluation du test de la ligne 6, on a ainsi $k\in\{1,\ldots,m\}$.

L’indice $i+k-1$ appartient à $\{i,\ldots,i+m-1\}$. La boucle externe impose $i\ge 1$ et $i+m-1\le t$. **Les deux accès sont valides à chaque test.** Si $t<m$, la boucle externe est vide.

> [!PIEGE]
> Les accès à vérifier ont lieu dès l’évaluation de la garde, y compris quand elle vaut faux. La borne sur $k$ doit donc être établie avant ce test. Le retour de la ligne 8 évite de revenir à la garde avec un indice $k$ égal à $m+1$.

### Q2.3

> [!INDICATION]
> Comptez chaque évaluation de la ligne 6, y compris celle qui rencontre deux lettres différentes.

#### Solution

Aux départs $1$, $2$ et $3$, le premier caractère coïncide et le second diffère. Au départ $4$, les deux caractères coïncident. Chaque départ testé demande exactement deux lectures de $T$. On note $N_T$ le nombre total de ces lectures.

$$
\boxed{N_T=8}
$$

Les deux dernières lectures portent sur les cases $4$ et $5$. La case $4$ avait déjà été lue au départ précédent. Le coût demandé porte sur les lectures effectuées, ce qui inclut les réutilisations d’une même case.

### Q2.4

> [!INDICATION]
> Repérez les blocs de deux caractères que la boucle peut rencontrer et le moment où chacun d’eux provoque la sortie.

#### Solution

Pour $n\ge 1$, les $n-1$ premiers départs donnent le bloc `aa` et le dernier donne `ab`. Chacun de ces $n$ départs demande deux lectures. Pour $n=0$, le motif est plus long que le texte et aucun départ n’est testé.

$$
\boxed{N_T=2n}
$$

### Q2.5

> [!INDICATION]
> Bornez séparément le nombre de départs et le nombre de comparaisons à un départ donné.

> [!INDICATION]
> Pour réaliser le pire cas, cherchez un motif qui oblige à lire jusqu’au bout à chaque départ. Examinez aussi ce qui est possible avec une seule lettre.

#### Solution

La boucle externe a au plus $\max(0,t-m+1)$ passages. Chaque passage lit au plus $m$ caractères de $T$.

$$
\boxed{N_T\le m\max(0,t-m+1)}
$$

Supposons $t\ge m$ et choisissons deux lettres distinctes $a$ et $b$ de l’alphabet. Prenons $T=a^t$ et $M=a^{m-1}b$. Chaque départ échoue à sa $m$-ième comparaison, donc la borne est atteinte. Si $t<m$, le coût est nul pour toute entrée.

**Sur un alphabet à une seule lettre, le pire cas vaut $m$ pour $t\ge m$ et $0$ pour $t<m$.** Dès qu’un départ est possible, le premier réussit.

> [!METHODE]
> Pour établir un pire cas exact, majorez le coût sur toutes les entrées de tailles fixées. Construisez ensuite une famille de mêmes tailles qui réalise ce coût. Ici, le choix du dernier caractère du motif force l’algorithme à effectuer sa dernière lecture à chaque départ, y compris lorsque le motif a une seule lettre.

## Partie 3 — Algorithmes linéaires en $\lvert T\rvert$

Les comparaisons réussies révèlent déjà une partie du texte. Les deux méthodes s’en servent pour poursuivre la recherche à partir d’une information plus précise que le seul départ courant.

### 3.1 — Recherche par plus long suffixe

**Rappel de cours.** Un préfixe commence au premier caractère du mot et un suffixe finit au dernier. Deux suffixes d’un même mot sont emboîtés selon leur longueur. Le suffixe court se retrouve donc à la fin du suffixe long, quelle que soit la chaîne étudiée. Le mot vide sert de candidat quand aucun caractère commun ne fournit de suffixe convenable.

### Q3.1

> [!INDICATION]
> Relisez les deux conditions imposées à la chaîne de longueur $S[i]$. Laquelle fournit une borne en fonction de la seule longueur du motif ?

#### Solution

La chaîne de longueur $S[i]$ est un préfixe de $M$. Sa longueur est donc au plus celle de $M$.

$$
\boxed{S[i]\le m}
$$

Comme la chaîne considérée est aussi un suffixe de $T[1\ldots i]$, sa longueur est au plus $i$. Pour qu’un état atteigne la longueur $m$, le préfixe du texte doit donc contenir au moins autant de caractères.

### Q3.2

> [!INDICATION]
> Exprimez le début d’un bloc de longueur $m$ qui se termine en $i$, puis examinez les deux sens de l’équivalence.

#### Solution

Si $S[i]=m$, le préfixe de longueur $m$ est $M$ tout entier. Comme il termine $T[1\ldots i]$, il commence à l’indice $i-m+1$, qui est alors un indice d’occurrence.

Réciproquement, si $i-m+1$ est un indice d’occurrence, cette occurrence se termine en $i$. Le suffixe $M$ est donc candidat dans la définition de $S[i]$. Il donne $S[i]\ge m$, et Q3.1 donne l’autre inégalité. **Les deux conditions sont équivalentes.**

Le calcul du départ utilise des bornes incluses. Un bloc qui commence et se termine à la même position a longueur $1$. Si le bloc doit contenir $m$ lettres, on recule de $m-1$ positions depuis sa fin. Cela explique le terme $+1$ dans l’indice.

### Q3.3

> [!INDICATION]
> Comparez l’ordre des fins d’occurrence avec celui des débuts. Quelle valeur du tableau faut-il chercher ?

#### Solution

```python
def rechercher_avec_suffixes(longueur_motif, suffixes):
    for fin, longueur in enumerate(suffixes, start=1):
        if longueur == longueur_motif:
            return fin - longueur_motif + 1
    return 0
```

D’après Q3.2, chaque valeur égale à $m$ donne un début d’occurrence. Comme $i-m+1$ est croissant en $i$, le premier début renvoyé est le plus petit. Si le parcours s’achève sans succès, la fonction renvoie $0$. **Le coût est d’au plus $t$ lectures de $S$, sans lecture des caractères de $T$.**

Le coût concerne ici une étape qui reçoit le tableau déjà rempli. Le parcours de `suffixes` facture une lecture de ce tableau par itération. Pour évaluer le coût d’une recherche complète à partir de $M$ et de $T$, il faut y ajouter le calcul des valeurs de $S$.

### Q3.4

> [!INDICATION]
> Pour chaque case, écrivez le préfixe de départ prolongé par la lettre de la colonne. Essayez ses suffixes du plus long au plus court.

> [!INDICATION]
> Traitez aussi la ligne où le préfixe de départ est le motif entier, comme le prévoit la définition.

#### Solution

Pour chaque état $q$, on ajoute la lettre $x$ à $M[1\ldots q]$ et on retient le plus long suffixe appartenant à la liste des préfixes du motif. Par exemple, pour $q=3$ et $x=b$, `abab` se termine par `ab`, qui est le plus long préfixe recherché.

| $q$ | $M[1\ldots q]$ | $x=a$ | $x=b$ | $x=c$ |
| --- | --- | --- | --- | --- |
| 0 | Mot vide | 1 | 0 | 0 |
| 1 | `a` | 1 | 2 | 0 |
| 2 | `ab` | 3 | 0 | 0 |
| 3 | `aba` | 1 | 2 | 4 |
| 4 | `abac` | 5 | 0 | 0 |
| 5 | `abaca` | 1 | 2 | 0 |

Pour la ligne $4$ et la lettre $b$, le mot prolongé est `abacb`. Le seul préfixe non vide du motif qui se termine par `b` est `ab`. Le suffixe de longueur deux vaut `cb`, ce qui laisse seulement le mot vide. À la ligne $5$, ajouter `b` donne `abacab`, qui se termine par `ab`.

### Q3.5

> [!INDICATION]
> Retirez la dernière lettre du suffixe retenu au rang suivant. Cherchez à quelle définition le mot obtenu satisfait.

> [!INDICATION]
> Replacez les deux suffixes dans le même préfixe du texte. Comparez leurs longueurs et repérez leur dernière position commune.

#### Solution

**(i)** Si $S[i+1]>0$, retirer le dernier caractère du suffixe considéré donne un suffixe de $T[1\ldots i]$ qui est un préfixe de $M$. Sa longueur $S[i+1]-1$ est au plus $S[i]$. Si $S[i+1]=0$, la même majoration de $S[i+1]$ est immédiate.

$$
\boxed{S[i+1]\le S[i]+1}
$$

**(ii)** Le mot $M[1\ldots S[i]].T[i+1]$ est un suffixe de $T[1\ldots i+1]$ de longueur $S[i]+1$. Par (i), il est au moins aussi long que le suffixe $M[1\ldots S[i+1]]$ de ce même texte. **Le second mot est donc un suffixe du premier.**

Dans (ii), la comparaison des longueurs suffit parce que les deux mots se terminent à la même position $i+1$. En termes d’indices, le début du mot court est à droite du début du mot long ou coïncide avec lui. Le suffixe vide est aussi couvert par la convention de l’énoncé.

### Q3.6

> [!INDICATION]
> Pour comparer deux longueurs maximales, vérifiez ce qui se passe pour un suffixe candidat de chaque côté.

> [!INDICATION]
> Introduisez un état correspondant à l’instant où aucune lettre du texte n’a encore été lue.

#### Solution

Pour le préfixe vide du texte, on pose

$$
S[0]=0
$$

Pour $i\ge 2$, Q3.5(ii) fait de $M[1\ldots S[i]]$ un candidat dans $\operatorname{Trans}(M,S[i-1],T[i])$. Réciproquement, tout suffixe candidat pour cette transition termine aussi $T[1\ldots i]$, puisque $M[1\ldots S[i-1]].T[i]$ en est un suffixe. Les deux longueurs maximales coïncident. Pour $i=1$, elles sont toutes deux calculées sur la chaîne réduite à $T[1]$.

La relation vaut pour tout $i$ de $1$ à $t$.

$$
\boxed{S[i]=\operatorname{Trans}(M,S[i-1],T[i])}
$$

Appliquons les transitions de Q3.4 à `ababaca`. Après avoir reconnu `aba` au troisième caractère, la lecture du `b` donne l’état correspondant au suffixe `ab`. Le parcours continue à partir de cet état.

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lettre lue | Aucune | `a` | `b` | `a` | `b` | `a` | `c` | `a` |
| $S[i]$ | 0 | 1 | 2 | 3 | 2 | 3 | 4 | 5 |

### Q3.7

> [!INDICATION]
> Conservez la dernière valeur calculée pendant le parcours du texte. Pour obtenir la suivante, de quelles données avez-vous besoin ?

#### Solution

Le code entier `code[caractere]` désigne la colonne associée à la lettre. La case `transitions[etat][code[caractere]]` représente la transition de l’état courant pour cette lettre.

```python
def calculer_suffixes(texte, code, transitions):
    suffixes = []
    etat = 0
    for caractere in texte:
        etat = transitions[etat][code[caractere]]
        suffixes.append(etat)
    return suffixes
```

Par la récurrence de Q3.6, après la lecture du $i$-ième caractère, `etat` vaut $S[i]$. La liste contient ainsi les valeurs demandées dans l’ordre. **Il y a exactement $t$ lectures de $T$ et $t$ transitions.**

Chaque appel à `append` ajoute le nouvel état à la fin de la liste. La valeur initiale $S[0]$ sert au premier calcul et le tableau demandé commence avec $S[1]$. Il occupe donc $t$ cases, même si un état correspondant à une occurrence est rencontré en cours de parcours.

### Q3.8

> [!INDICATION]
> Reprenez la mise à jour de Q3.7 et appliquez le test de Q3.2 dès qu’une nouvelle valeur est produite. Demandez-vous quand une ancienne valeur de $S$ sera encore utile.

#### Solution

```python
def rechercher_avec_transitions(longueur_motif, texte, code, transitions):
    etat = 0
    for fin, caractere in enumerate(texte, start=1):
        etat = transitions[etat][code[caractere]]
        if etat == longueur_motif:
            return fin - longueur_motif + 1
    return 0
```

Après la mise à jour, `etat` vaut $S[\texttt{fin}]$. Le test de Q3.2 permet donc de renvoyer immédiatement le premier départ valide ou de renvoyer $0$ à la fin du parcours. **La recherche fait au plus $t$ lectures de $T$ et utilise une mémoire auxiliaire constante une fois la table disponible.**

Si la première occurrence commence en $j$, la boucle s’arrête à son dernier caractère. Elle a alors lu exactement $j+m-1$ caractères. L’état courant résume ce qui est nécessaire à la prochaine transition. En l’absence d’occurrence, les $t$ caractères sont lus.

### Q3.9

> [!INDICATION]
> Chaque couple état-lettre doit conduire directement à une case. Cherchez quel état de longueur inférieure pourrait fournir une ligne déjà calculée.

> [!INDICATION]
> Quand le préfixe courant ne se prolonge pas, retirez la nouvelle lettre d’un suffixe candidat. Quel est le plus long mot déjà reconnu qui puisse contenir ce qui reste ?

> [!INDICATION]
> Pour mettre à jour la longueur de repli, appliquez le même raisonnement en imposant que le suffixe du nouveau préfixe soit propre.

#### Solution

On numérote les $s=|\Sigma|$ lettres de $0$ à $s-1$. Une table dense de $m+1$ lignes et $s$ colonnes contient $\delta(q,x)=\operatorname{Trans}(M,q,x)$ à la ligne $q$ et dans la colonne de $x$.

Pour $q\ge 1$, notons $b_q$ la longueur du plus long suffixe propre de $M[1\ldots q]$ qui est un préfixe du motif. Dans la ligne initiale, seule la colonne de $M[1]$ vaut $1$. Les autres cases sont nulles. Si $q<m$ et $x=M[q+1]$, on prolonge le préfixe entier et la transition vaut $q+1$.

Dans tous les autres cas avec $q\ge 1$, retirer la dernière lettre d’un candidat non vide donne un suffixe propre de $M[1\ldots q]$ qui est un préfixe de $M$. Sa longueur est au plus $b_q$, donc il termine $M[1\ldots b_q]$. Réciproquement, $M[1\ldots b_q].x$ termine $M[1\ldots q].x$, donc tout candidat de la chaîne courte est également candidat de la chaîne longue.

$$
\delta(q,x)=\delta(b_q,x)
$$

On a $b_1=0$. Prenons un suffixe propre non vide de $M[1\ldots q+1]$ qui est un préfixe du motif. La suppression de sa dernière lettre laisse un suffixe propre de $M[1\ldots q]$ qui est encore un préfixe du motif. Il est donc aussi un suffixe de $M[1\ldots b_q]$. Réciproquement, un suffixe de $M[1\ldots b_q].M[q+1]$ est bien un suffixe propre de $M[1\ldots q+1]$, car sa longueur est au plus $b_q+1$. Cette dernière longueur est au plus $q$.

La récurrence suivante vaut pour $q$ de $1$ à $m-1$.

$$
b_{q+1}=\delta(b_q,M[q+1])
$$

On construit les lignes par $q$ croissant. La ligne de repli est déjà disponible car $b_q<q$.

```python
def calculer_transitions(motif, alphabet):
    code = {lettre: colonne for colonne, lettre in enumerate(alphabet)}
    transitions = [[0] * len(code)]
    transitions[0][code[motif[0]]] = 1
    repli = 0
    for etat in range(1, len(motif)):
        colonne = code[motif[etat]]
        ligne_repli = transitions[repli]
        ligne = ligne_repli.copy()
        ligne[colonne] = etat + 1
        transitions.append(ligne)
        repli = ligne_repli[colonne]
    transitions.append(transitions[repli].copy())
    return code, transitions
```

La variable `repli` vaut $b_q$ au moment de construire la ligne $q$. À la ligne $m$, tous les caractères suivent le repli. **Le code effectue exactement $m$ lectures de caractères de $M$, indépendamment de $s$.** Dans le modèle d’un accès unitaire au code d’une lettre, le temps et l’espace de la table dense sont en $\Theta((m+1)s)$. Le seul nombre de lectures de $M$ masque le coût d’écriture des lignes, notamment pour un alphabet de grand cardinal.

Pour `abaca`, le préfixe `aba` a pour plus long suffixe propre qui soit un préfixe le mot `a`. La ligne $3$ reprend donc la ligne $1$, avec une seule modification dans la colonne de `c`, qui mène à l’état $4$. Pour calculer ensuite $b_4$, on lit la colonne de `c` dans la ligne $1$, ce qui donne $0$.

Dans le code, `ligne_repli` reste la ligne d’origine. Faire une copie garantit que l’écriture dans la colonne qui prolonge le préfixe courant préserve les transitions déjà calculées. Le calcul de la longueur de repli suivante utilise alors bien la valeur d’origine de cette colonne.

> [!METHODE]
> Pour obtenir le coût d’un prétraitement, dénombrez aussi les cases écrites. Pour un alphabet fixé, le temps est linéaire en $m$. Si la taille de l’alphabet intervient dans la comparaison des méthodes, chaque ligne dense coûte $s$ écritures.

### 3.2 — Algorithme de Knuth-Morris-Pratt

KMP représente son avancement par le départ courant $i$ et le nombre $k$ de lettres déjà reconnues depuis ce départ. Le tableau $SP$ indique quelle partie de ce bloc peut servir à poursuivre la recherche après un échec.

**Rappel de cours.** Un bord est ici un préfixe qui est aussi un suffixe propre. Par exemple, `ab` est le plus long bord de `abab`. L’adjectif « propre » impose une longueur strictement inférieure à celle du mot. Lorsqu’on réutilise un tel suffixe après une comparaison échouée, la prochaine comparaison peut porter à nouveau sur le même caractère du texte.

### Q3.10

> [!INDICATION]
> Vérifiez que le prochain caractère à comparer existe des deux côtés. Examinez en particulier un départ proche de la fin du texte.

> [!INDICATION]
> Lorsqu’une occurrence commence à l’intérieur du bloc reconnu, étudiez le rôle de la zone commune dans chacun des deux blocs.

#### Solution

**(i) L’énoncé est faux tel quel.** Prenons $M=\texttt{aaa}$, $T=\texttt{baa}$ et $i=2$. Cet indice est strictement inférieur à la longueur du texte et aucune occurrence n’y commence. Les deux lettres disponibles coïncident avec le préfixe de longueur $2$, puis $T[i+2]$ est hors bornes.

Fixons un indice $i$ du texte auquel aucune occurrence ne commence. Soit $k$ la plus grande longueur, parmi les entiers de $0$ à $\min(m,t-i+1)$, qui vérifie l’égalité suivante.

$$
M[1\ldots k]=T[i\ldots i+k-1]
$$

Cette longueur existe grâce au mot vide, et $k<m$ puisque $i$ n’est pas une occurrence. Si $i+k\le t$, la maximalité de $k$ entraîne

$$
M[k+1]\ne T[i+k]
$$

Toute longueur plus petite est suivie d’une égalité, et toute longueur plus grande échoue sur l’égalité des blocs ou sort des bornes. **Le $k$ demandé est donc unique lorsque le prochain caractère du texte existe**, en particulier lorsque $i$ est un départ admissible de la boucle naïve. Sinon le texte est épuisé après les $k$ caractères reconnus.

**(ii)** Supposons $k>0$ et soit $j>i$ un indice d’occurrence. Si $j\ge i+k$, la minoration découle de $n\ge 0$. Si $j<i+k$, le bloc $T[j\ldots i+k-1]$ est à la fois un suffixe propre du bloc reconnu et un préfixe du motif. Sa longueur vérifie $i+k-j\le n$, d’où la minoration.

$$
\boxed{j\ge i+k-n}
$$

Si $k=0$, tout départ strictement ultérieur vérifie $j\ge i+1$. Le bloc vide n’a aucun suffixe propre au sens strict, et la borne écrite avec la convention $n=0$ reste valable.

Dans l’exemple de Q3.6, un essai au départ $1$ reconnaît `aba` et échoue sur la quatrième lettre. Un départ en $2$ partagerait `ba` avec le bloc reconnu, alors que le motif commence par `ab`. Le départ en $3$ partage la lettre `a`, ce qui correspond au suffixe propre de longueur $1$.

Dans KMP, la garde de la ligne 5 garantit à la fois l’existence du prochain caractère du texte et celle du prochain caractère du motif. Un échec à la ligne 7 est donc bien une inégalité entre deux lettres effectivement lues.

### Q3.11

> [!INDICATION]
> Pour chaque préfixe, essayez ses suffixes de longueur strictement inférieure, dans l’ordre décroissant des longueurs.

#### Solution

Le tableau donne pour chaque longueur le suffixe retenu, qui doit être strictement plus court que le préfixe examiné.

| $k$ | $M[1\ldots k]$ | Plus long suffixe propre qui est un préfixe de $M$ | $SP[k]$ |
| --- | --- | --- | --- |
| 1 | `a` | Mot vide | 0 |
| 2 | `ab` | Mot vide | 0 |
| 3 | `aba` | `a` | 1 |
| 4 | `abac` | Mot vide | 0 |
| 5 | `abaca` | `a` | 1 |

Pour `abac`, tout suffixe non vide se termine par `c`. Parmi les préfixes du motif, seul `abac` se termine ainsi, et sa longueur est celle du bloc entier. Pour `abaca`, les deux préfixes propres non vides qui finissent par `a` sont `a` et `aba`. Le suffixe de longueur trois est `aca`, ce qui élimine le second candidat.

### Q3.12

> [!INDICATION]
> Calculez la variation de $i$ et celle de $i+k$ dans chacune des trois branches du corps de boucle.

#### Solution

Notons $u_p=i_p+k_p$. Les variations d’un passage au suivant se calculent directement à partir des mises à jour de la figure 2, où $k$ désigne la valeur avant le test.

| Test ligne 7 | Test ligne 9 | Variation de $i$ | Variation de $u$ |
| --- | --- | --- | --- |
| Égalité | Sans objet | $0$ | $1$ |
| Inégalité | $k=0$ | $1$ | $1$ |
| Inégalité | $k>0$ | $k-SP[k]$ | $0$ |

Par définition du suffixe propre, $SP[k]<k$ dans la dernière branche. **Les suites $(i_p)$ et $(i_p+k_p)$ sont donc croissantes au sens large.**

Après un repli, la garde reste vraie, car $u$ est inchangé et la longueur reconnue, déjà inférieure à $m$, a diminué. Le prochain test relit donc le même caractère du texte avec un nouveau départ du motif.

### Q3.13

> [!INDICATION]
> Reprenez les trois cas de Q3.12 et relevez ceux où la variation étudiée est strictement positive.

#### Solution

**(i) La somme augmente** si le test de la ligne 7 réussit ou si ce test échoue et que celui de la ligne 9 est vrai. Dans le premier cas $k$ augmente de $1$. Dans le second cas $i$ augmente de $1$ et $k$ reste nul.

**(ii) L’indice $i$ augmente** exactement lorsque le test de la ligne 7 échoue. L’incrément est $1$ si la ligne 9 donne vrai et $k-SP[k]$ si elle donne faux.

### Q3.14

> [!INDICATION]
> Séparez les itérations où $i+k$ avance de celles où il reste fixe. Quelle quantité croissante permet de compter le second groupe ?

> [!INDICATION]
> Dans un repli, exprimez le nouveau départ à partir de $i+k$ et de la nouvelle longueur reconnue.

#### Solution

Chaque exécution du corps de boucle lit une fois $T$ à la ligne 7. La somme $u=i+k$ part de $1$. Elle ne dépasse jamais $t+1$ puisqu’une itération commence avec $u\le t$ et l’augmente d’au plus $1$. Il y a donc au plus $t$ itérations qui augmentent $u$.

Chaque autre itération est un repli avec $k>0$. Elle augmente strictement $i$ et laisse $u$ inchangé à une valeur au plus $t$. Le nouveau départ vérifie $i\le u$ puisque $k$ reste positif ou nul. Les nouveaux départs des replis sont distincts et compris entre $2$ et $t$. Pour $t\ge 1$, la majoration suivante s’applique à tout préfixe d’exécution.

$$
\boxed{N_T\le 2t-1}
$$

Sur un texte vide, il n’y a aucune lecture.

Pour $t\ge 1$ et avec deux lettres disponibles, la borne est atteinte pour $M=\texttt{ab}$ et $T=\texttt{a}^t$. Le premier caractère déclenche une comparaison réussie avec `a`. Chacun des suivants est d’abord comparé à `b`, puis à `a` après le repli, d’où une lecture pour le premier caractère et deux pour chacun des autres.

> [!METHODE]
> Une analyse amortie majore le coût cumulé des opérations, même quand certaines cases sont relues. Ici, chaque repli consomme au moins une unité de longueur reconnue et chaque comparaison réussie en ajoute une seule. Cette comptabilité fournit aussi une borne linéaire.

### Q3.15

> [!INDICATION]
> Justifiez l’invariant pour le mot vide, puis regardez comment chaque branche met à jour les deux bornes du bloc reconnu.

> [!INDICATION]
> En cas de repli, comparez la fin du nouveau bloc à celle du bloc précédent et relisez la définition de $SP$.

#### Solution

On établit par récurrence l’invariant

$$
\boxed{T[i_p\ldots i_p+k_p-1]=M[1\ldots k_p]}
$$

Pour $p=0$, les deux chaînes sont vides. Supposons l’égalité vraie avant une itération.

- En cas d’égalité à la ligne 7, on prolonge les deux chaînes du même caractère, de sorte que l’invariant vaut avec $k$ augmenté de $1$.
- En cas d’échec avec $k=0$, $k$ reste nul et l’égalité des chaînes vides subsiste au nouveau départ.
- En cas de repli, la nouvelle longueur est $k'=SP[k]$ et le nouveau départ est $i'=i+k-k'$. L’extrémité droite reste $i+k-1$. Le nouveau bloc est donc le suffixe de longueur $k'$ de l’ancien bloc, lequel valait $M[1\ldots k]$. Par définition de $SP[k]$, il vaut $M[1\ldots k']$.

La figure 2 calcule $i'$ à la ligne 11, pendant que l’ancienne valeur de $k$ est encore disponible. Dans une trace, écrire les deux valeurs avant et après le repli aide à vérifier cet ordre des affectations.

### Q3.16

> [!INDICATION]
> Dans chaque branche où $i$ augmente, justifiez l’exclusion de la position courante. Pour exclure les positions sautées, utilisez la borne de Q3.10(ii).

#### Solution

À l’initialisation, toute occurrence a un indice au moins égal à $i_0=1$. Supposons la propriété vraie avant une itération.

- Si la ligne 7 donne une égalité, $i$ reste inchangé.
- Si elle échoue avec $k=0$, la première lettre diffère. Le départ $i$ est exclu et les occurrences éventuelles ont un indice au moins égal à $i+1$.
- Si elle échoue avec $k>0$, l’invariant de Q3.15 donne le préfixe reconnu de longueur $k$, et la comparaison échouée exclut le départ $i$. Pour toute occurrence strictement après $i$, Q3.10(ii) donne un indice au moins égal à $i+k-SP[k]$, qui est le nouveau départ.

**Chaque mise à jour conserve donc la propriété.**

L’égalité dans la borne est possible. Dans l’exemple de Q3.10, l’algorithme passe du départ $1$ au départ $3$, qui est précisément le premier indice d’occurrence.

### Q3.17

> [!INDICATION]
> Distinguez les deux raisons de sortir de la boucle. Utilisez un invariant pour valider le résultat trouvé et l’autre pour contrôler les départs déjà écartés.

#### Solution

Le décompte de Q3.14 garantit l’arrêt. S’il a lieu avec $k=m$, Q3.15 donne un bloc égal à $M$. Ce bloc est dans les bornes du texte car $i\ge 1$ et $i+k\le t+1$. Il commence donc à un indice d’occurrence $i$, et Q3.16 assure que c’est le premier.

S’il a lieu avec $k<m$, la garde donne $i+k>t$. Puisque $m-1\ge k$, tout début à partir de $i$ donnerait une fin au-delà de $t$. Q3.16 exclut aussi les indices inférieurs à $i$. Il n’existe donc aucune occurrence et la fonction renvoie $0$.

**KMP renvoie le premier indice d’occurrence s’il existe, et $0$ sinon.**

> [!METHODE]
> Dans une preuve de recherche de première occurrence, établissez que le bloc renvoyé correspond au motif, que tous les départs précédents sont exclus, puis que la sortie avec $0$ exclut tout départ. La borne sur le nombre de tours justifie que l’on atteint l’une de ces sorties.

## Bilan

Les trois recherches se distinguent par l’information conservée lorsqu’une comparaison réussit ou échoue.

| Méthode | Information utilisée pendant le parcours | Coût de la recherche |
| --- | --- | --- |
| Naïve | Longueur reconnue au départ testé | Jusqu’à $m\max(0,t-m+1)$ lectures sur un alphabet d’au moins deux lettres |
| Transitions | Longueur du plus long suffixe du texte lu qui est un préfixe de $M$ | Au plus $t$ lectures après construction de la table |
| KMP | Départ courant, longueur reconnue et longueur de repli lue dans $SP$ | Au plus $2t-1$ lectures pour $t\ge 1$, après calcul de $SP$ |

Pour réviser, reprenez Q2.2 avec une boucle qui parcourt un autre tableau et précisez à quel point de la boucle l’invariant est vrai. Rejouez ensuite Q3.5 et Q3.9 sur un autre motif avec des répétitions. Dans chaque cas, dessinez au brouillon le bloc reconnu et le suffixe conservé, puis vérifiez les longueurs et la position de la dernière lettre.

Les preuves de Q3.14 à Q3.17 se transposent à d’autres recherches qui écartent plusieurs candidats à la fois. Choisissez des quantités bornées pour compter les itérations et écrivez séparément la propriété du bloc reconnu et la propriété des indices déjà exclus. En ajoutant le calcul de $SP$, admis linéaire en $m$, le temps total de KMP est en $O(m+t)$.
