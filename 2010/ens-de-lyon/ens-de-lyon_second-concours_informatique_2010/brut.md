# ENS de Lyon Second concours — Informatique 2010 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de trois heures « Recherche de chaînes de caractères » compare l’algorithme naïf, une recherche par table de transitions et l’algorithme de Knuth-Morris-Pratt (KMP). Elle étudie leur correction et le nombre d’accès au texte.

On note $m=|M|$ et $t=|T|$. On traite les motifs non vides, conformément à la définition d’occurrence. Les indices de l’énoncé et les positions renvoyées commencent à $1$. Dans le code Python, le tableau des valeurs de $S$ est représenté par la liste dont la première case contient $S[1]$.

## Partie 1 — Préliminaires

### Q1.1

#### Solution

Les départs possibles qui commencent par un `a` sont $1$, $4$ et $6$. Les blocs de longueur trois correspondants sont respectivement `abd`, `aba` et `abc`.

$$
\boxed{\operatorname{Match}(\texttt{abc},\texttt{abdababc})=6}
$$

### Q1.2

#### Solution

Le décompte est pertinent si les lectures du texte dominent le coût, par exemple si $T$ est stocké sur un support plus lent que celui de $M$. Il représente aussi le temps de la recherche à un facteur constant près lorsque les lectures ont un coût comparable et que les opérations qui les accompagnent prennent globalement un temps proportionnel à leur nombre.

Le décompte devient insuffisant si un prétraitement du motif coûte cher, si le calcul entre deux lectures peut être long ou si les lectures ont des coûts très différents selon leur localisation. **Il faut alors compter séparément le prétraitement et le travail effectué pendant la recherche.**

## Partie 2 — Un algorithme naïf

### Q2.1

#### Solution

| $i$ | $k$ à la sortie | Cause de la sortie |
| --- | --- | --- |
| 1 | 4 | `c` comparé à `b` |
| 2 | 1 | `a` comparé à `b` |
| 3 | 4 | `c` comparé à `b` |
| 4 | 1 | `a` comparé à `b` |
| 5 | 5 | Égalité du dernier caractère et **retour de l’indice $5$** à la ligne 8 |

### Q2.2

#### Solution

Pour chaque départ $i$ de la boucle externe, $k$ vaut initialement $1$. Un test réussi avec $k=m$ provoque un retour immédiat. Toute incrémentation est donc effectuée avec $k<m$. À chaque évaluation du test de la ligne 6, on a ainsi $k\in\{1,\ldots,m\}$.

L’indice $i+k-1$ appartient à $\{i,\ldots,i+m-1\}$. La boucle externe impose $i\ge 1$ et $i+m-1\le t$. **Les deux accès sont valides à chaque test.** Si $t<m$, la boucle externe est vide.

### Q2.3

#### Solution

Aux départs $1$, $2$ et $3$, le premier caractère coïncide et le second diffère. Au départ $4$, les deux caractères coïncident. Chaque départ testé demande exactement deux lectures de $T$. On note $N_T$ le nombre total de ces lectures.

$$
\boxed{N_T=8}
$$

### Q2.4

#### Solution

Pour $n\ge 1$, les $n-1$ premiers départs donnent le bloc `aa` et le dernier donne `ab`. Chacun de ces $n$ départs demande deux lectures. Pour $n=0$, le motif est plus long que le texte et aucun départ n’est testé.

$$
\boxed{N_T=2n}
$$

### Q2.5

#### Solution

La boucle externe a au plus $\max(0,t-m+1)$ passages. Chaque passage lit au plus $m$ caractères de $T$.

$$
\boxed{N_T\le m\max(0,t-m+1)}
$$

Supposons $t\ge m$ et choisissons deux lettres distinctes $a$ et $b$ de l’alphabet. Prenons $T=a^t$ et $M=a^{m-1}b$. Chaque départ échoue à sa $m$-ième comparaison, donc la borne est atteinte. Si $t<m$, le coût est nul pour toute entrée.

**Sur un alphabet à une seule lettre, le pire cas vaut $m$ pour $t\ge m$ et $0$ pour $t<m$.** Dès qu’un départ est possible, le premier réussit.

## Partie 3 — Algorithmes linéaires en $\lvert T\rvert$

### 3.1 — Recherche par plus long suffixe

### Q3.1

#### Solution

La chaîne de longueur $S[i]$ est un préfixe de $M$. Sa longueur est donc au plus celle de $M$.

$$
\boxed{S[i]\le m}
$$

### Q3.2

#### Solution

Si $S[i]=m$, le préfixe de longueur $m$ est $M$ tout entier. Comme il termine $T[1\ldots i]$, il commence à l’indice $i-m+1$, qui est alors un indice d’occurrence.

Réciproquement, si $i-m+1$ est un indice d’occurrence, cette occurrence se termine en $i$. Le suffixe $M$ est donc candidat dans la définition de $S[i]$. Il donne $S[i]\ge m$, et Q3.1 donne l’autre inégalité. **Les deux conditions sont équivalentes.**

### Q3.3

#### Solution

```python
def rechercher_avec_suffixes(longueur_motif, suffixes):
    for fin, longueur in enumerate(suffixes, start=1):
        if longueur == longueur_motif:
            return fin - longueur_motif + 1
    return 0
```

D’après Q3.2, chaque valeur égale à $m$ donne un début d’occurrence. Comme $i-m+1$ est croissant en $i$, le premier début renvoyé est le plus petit. Si le parcours s’achève sans succès, la fonction renvoie $0$. **Le coût est d’au plus $t$ lectures de $S$, sans lecture des caractères de $T$.**

### Q3.4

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

### Q3.5

#### Solution

**(i)** Si $S[i+1]>0$, retirer le dernier caractère du suffixe considéré donne un suffixe de $T[1\ldots i]$ qui est un préfixe de $M$. Sa longueur $S[i+1]-1$ est au plus $S[i]$. Si $S[i+1]=0$, la même majoration de $S[i+1]$ est immédiate.

$$
\boxed{S[i+1]\le S[i]+1}
$$

**(ii)** Le mot $M[1\ldots S[i]].T[i+1]$ est un suffixe de $T[1\ldots i+1]$ de longueur $S[i]+1$. Par (i), il est au moins aussi long que le suffixe $M[1\ldots S[i+1]]$ de ce même texte. **Le second mot est donc un suffixe du premier.**

### Q3.6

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

### Q3.7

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

### Q3.8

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

### Q3.9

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

### 3.2 — Algorithme de Knuth-Morris-Pratt

### Q3.10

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

### Q3.11

#### Solution

Le tableau donne pour chaque longueur le suffixe retenu, qui doit être strictement plus court que le préfixe examiné.

| $k$ | $M[1\ldots k]$ | Plus long suffixe propre qui est un préfixe de $M$ | $SP[k]$ |
| --- | --- | --- | --- |
| 1 | `a` | Mot vide | 0 |
| 2 | `ab` | Mot vide | 0 |
| 3 | `aba` | `a` | 1 |
| 4 | `abac` | Mot vide | 0 |
| 5 | `abaca` | `a` | 1 |

### Q3.12

#### Solution

Notons $u_p=i_p+k_p$. Les variations d’un passage au suivant se calculent directement à partir des mises à jour de la figure 2, où $k$ désigne la valeur avant le test.

| Test ligne 7 | Test ligne 9 | Variation de $i$ | Variation de $u$ |
| --- | --- | --- | --- |
| Égalité | Sans objet | $0$ | $1$ |
| Inégalité | $k=0$ | $1$ | $1$ |
| Inégalité | $k>0$ | $k-SP[k]$ | $0$ |

Par définition du suffixe propre, $SP[k]<k$ dans la dernière branche. **Les suites $(i_p)$ et $(i_p+k_p)$ sont donc croissantes au sens large.**

### Q3.13

#### Solution

**(i) La somme augmente** si le test de la ligne 7 réussit ou si ce test échoue et que celui de la ligne 9 est vrai. Dans le premier cas $k$ augmente de $1$. Dans le second cas $i$ augmente de $1$ et $k$ reste nul.

**(ii) L’indice $i$ augmente** exactement lorsque le test de la ligne 7 échoue. L’incrément est $1$ si la ligne 9 donne vrai et $k-SP[k]$ si elle donne faux.

### Q3.14

#### Solution

Chaque exécution du corps de boucle lit une fois $T$ à la ligne 7. La somme $u=i+k$ part de $1$. Elle ne dépasse jamais $t+1$ puisqu’une itération commence avec $u\le t$ et l’augmente d’au plus $1$. Il y a donc au plus $t$ itérations qui augmentent $u$.

Chaque autre itération est un repli avec $k>0$. Elle augmente strictement $i$ et laisse $u$ inchangé à une valeur au plus $t$. Le nouveau départ vérifie $i\le u$ puisque $k$ reste positif ou nul. Les nouveaux départs des replis sont distincts et compris entre $2$ et $t$. Pour $t\ge 1$, la majoration suivante s’applique à tout préfixe d’exécution.

$$
\boxed{N_T\le 2t-1}
$$

Sur un texte vide, il n’y a aucune lecture.

### Q3.15

#### Solution

On établit par récurrence l’invariant

$$
\boxed{T[i_p\ldots i_p+k_p-1]=M[1\ldots k_p]}
$$

Pour $p=0$, les deux chaînes sont vides. Supposons l’égalité vraie avant une itération.

- En cas d’égalité à la ligne 7, on prolonge les deux chaînes du même caractère, de sorte que l’invariant vaut avec $k$ augmenté de $1$.
- En cas d’échec avec $k=0$, $k$ reste nul et l’égalité des chaînes vides subsiste au nouveau départ.
- En cas de repli, la nouvelle longueur est $k'=SP[k]$ et le nouveau départ est $i'=i+k-k'$. L’extrémité droite reste $i+k-1$. Le nouveau bloc est donc le suffixe de longueur $k'$ de l’ancien bloc, lequel valait $M[1\ldots k]$. Par définition de $SP[k]$, il vaut $M[1\ldots k']$.

### Q3.16

#### Solution

À l’initialisation, toute occurrence a un indice au moins égal à $i_0=1$. Supposons la propriété vraie avant une itération.

- Si la ligne 7 donne une égalité, $i$ reste inchangé.
- Si elle échoue avec $k=0$, la première lettre diffère. Le départ $i$ est exclu et les occurrences éventuelles ont un indice au moins égal à $i+1$.
- Si elle échoue avec $k>0$, l’invariant de Q3.15 donne le préfixe reconnu de longueur $k$, et la comparaison échouée exclut le départ $i$. Pour toute occurrence strictement après $i$, Q3.10(ii) donne un indice au moins égal à $i+k-SP[k]$, qui est le nouveau départ.

**Chaque mise à jour conserve donc la propriété.**

### Q3.17

#### Solution

Le décompte de Q3.14 garantit l’arrêt. S’il a lieu avec $k=m$, Q3.15 donne un bloc égal à $M$. Ce bloc est dans les bornes du texte car $i\ge 1$ et $i+k\le t+1$. Il commence donc à un indice d’occurrence $i$, et Q3.16 assure que c’est le premier.

S’il a lieu avec $k<m$, la garde donne $i+k>t$. Puisque $m-1\ge k$, tout début à partir de $i$ donnerait une fin au-delà de $t$. Q3.16 exclut aussi les indices inférieurs à $i$. Il n’existe donc aucune occurrence et la fonction renvoie $0$.

**KMP renvoie le premier indice d’occurrence s’il existe, et $0$ sinon.**

## Bilan

Le coût maximal du naïf sur un alphabet d’au moins deux lettres est $m\max(0,t-m+1)$. Une table de transitions donne une recherche en $O(t)$ après un prétraitement en $O((m+1)|\Sigma|)$. Pour KMP, l’invariant de préfixe reconnu et la borne sur les départs exclus donnent la correction. Le décompte des lectures et le calcul admis de $SP$ donnent un coût total en $O(m+t)$.
