# Mines-Ponts MP-PC-PSI — Informatique commune 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve comporte **28 questions en 1 h 30**, sans calculatrice. Un même objet, la file de voitures, est envisagé à trois niveaux : sa représentation en mémoire, son évolution en un pas, puis l'ensemble de ses évolutions possibles. La dernière partie change de modèle : le réseau routier est décrit par des tables relationnelles.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| I — Préliminaires | Q1 à Q7 | Choisir le sens d'un booléen, comparer deux listes et chiffrer le coût de la comparaison. |
| II — Déplacement de voitures dans la file | Q8 à Q11 | Traduire l'ordre de passage des voitures en opérations sur des tranches de liste. |
| III — Une étape de simulation à deux files | Q12 et Q13 | Composer les mouvements partiels en respectant la priorité. |
| IV — Transitions | Q14 à Q16 | Construire une situation de blocage, justifier un minimum ou une impossibilité. |
| V — Atteignabilité | Q17 à Q25 | Lire l'algorithme de l'annexe, dédoublonner, chercher par dichotomie, coder en binaire et prouver la terminaison. |
| VI — Base de données | Q26 à Q28 | Interroger des voies orientées et interpréter une autojointure. |

**Gestion du temps.** Une répartition possible est de consacrer 10 minutes aux préliminaires, 25 aux parties II et III, 10 aux transitions, 30 à l'atteignabilité, 10 au SQL et 5 à la relecture. Q1 à Q7 et Q26 à Q28 sont abordables indépendamment des questions les plus délicates, Q11, Q12 et Q24–Q25. Pour Q15 et Q16, l'extrait fourni ne montre pas les cases occupées de la figure 4 ; on peut néanmoins établir les critères de résolution.

## Partie I — Préliminaires

Une représentation est un contrat : une fois le sens de `L[i]` fixé, les fonctions doivent l'utiliser sans changer de convention. On distingue l'indice d'une case, sa valeur et la longueur de la liste.

### Q1
> [!INDICATION]
> Quelle question à réponse « oui ou non » suffit à décrire chacune des cases, puisque les voitures sont indifférenciées ?

#### Solution

On prend une liste `L` de longueur $n$. Son élément d'indice `i` vaut **`True` si une voiture occupe la case `i`, `False` sinon**. L'indice encode la position : il n'est donc pas nécessaire de stocker une position en plus du booléen, ni de donner un numéro à chaque voiture.

### Q2
> [!INDICATION]
> La légende de la figure 1(a) donne la longueur et les indices utiles. Vérifier en particulier le lien entre la longueur et l'indice de la dernière case.

#### Solution

Il y a onze éléments, numérotés de 0 à 10. On peut partir d'une liste entièrement libre, puis ne modifier que les quatre cases occupées :

```python
A = [False] * 11
for i in (0, 2, 3, 10):
    A[i] = True
```

Une écriture équivalente est `[True, False, True, True] + [False] * 6 + [True]` : les six cases intermédiaires libres ont les indices 4 à 9.

### Q3
> [!INDICATION]
> Examiner le type de l'élément lu dans la liste. Faut-il le transformer pour obtenir le type demandé ?

#### Solution

```python
def occupe(L, i):
    return L[i]
```

L'indice est valide par hypothèse. Le contrat de Q1 garantit que la lecture de `L[i]` fournit déjà le booléen attendu ; un `if` qui renverrait à nouveau `True` ou `False` serait superflu.

### Q4
> [!INDICATION]
> À partir d'une file déjà décrite, de combien de façons peut-on choisir l'état d'une case supplémentaire ? Son état dépend-il des cases précédentes ?

#### Solution

Une file est déterminée par une suite de $n$ choix indépendants, chacun entre « libre » et « occupée ». Le principe multiplicatif donne :

$$\boxed{2^n\text{ files}}$$

Deux choix différents donnent deux files différentes car ils diffèrent sur au moins un indice. Il n'y a pas de facteur de permutation des voitures : échanger les identités de deux voitures ne changerait aucun booléen.

### Q5
> [!INDICATION]
> Chercher d'abord une cause d'inégalité que l'on peut tester sans lire les éléments.

> [!INDICATION]
> Pendant le parcours, quand un seul couple suffit-il à conclure ? Dans quel cas faut-il attendre la fin ?

#### Solution

```python
def egal(L1, L2):
    if len(L1) != len(L2):
        return False
    for i in range(len(L1)):
        if L1[i] != L2[i]:
            return False
    return True
```

Après le test des longueurs, les indices de la première liste existent aussi dans la seconde. Avant l'examen de l'indice `i`, toutes les paires examinées sont égales. Une différence réfute l'égalité ; si la boucle s'achève, l'égalité vaut à tous les indices. Cela traite aussi deux listes vides.

> [!PIEGE]
> Un `return True` dans la boucle, dès la première paire égale, confondrait l'égalité d'une paire avec celle des listes entières.

### Q6
> [!INDICATION]
> Comparer le travail effectué sur deux listes de longueurs distinctes et sur deux longues listes identiques. Quel coût élémentaire retient-on pour des booléens ?

#### Solution

`len` s'obtient en temps constant pour une liste Python, de même que l'accès à un indice et la comparaison de deux booléens. Pour deux listes de longueur $n$, on effectue au plus $n$ comparaisons d'éléments, et cette borne est atteinte pour des listes égales. Le temps dans le **pire cas est en $\Theta(n)$**.

Dans le meilleur cas, par exemple si les longueurs diffèrent, le temps est en $\Theta(1)$. La boucle ne construit aucune liste supplémentaire : l'espace auxiliaire est en $O(1)$.

### Q7
> [!INDICATION]
> Lire les valeurs figurant après les instructions `return`, sans tenir compte du type des paramètres.

#### Solution

Toutes les sorties sont `True` ou `False`. La fonction a donc pour **type de retour `bool`**, même si les deux arguments sont de type `list`.

## Partie II — Déplacement de voitures dans la file

L'ordre de mise à jour est ici décisif : la voiture de droite est traitée avant celle qui la suit. En Python, une tranche `L[p:q]` contient l'indice `p` mais exclut `q`. Ce choix de bornes permet de traduire directement les différents tronçons de la route.

### Q8
> [!INDICATION]
> Au moment où l'on examine l'avant-dernière case, qu'est-il arrivé à une éventuelle voiture de la dernière case ? Poursuivre le raisonnement vers la gauche.

> [!INDICATION]
> Pour calculer les deux appels imbriqués, noter à chaque étape seulement les indices occupés et l'entrée demandée.

#### Solution

La dernière voiture, si elle se trouve sur la dernière case, sort. Plus généralement, quand vient le tour de la case `i`, une éventuelle voiture initialement en `i+1` est déjà partie et aucune voiture venant de gauche n'a encore pris sa place. Toutes les voitures qui ne sortent pas avancent donc d'une case. Le nouvel état est `[b] + L[:-1]`.

| État | Indices occupés |
|---|---|
| `A` | 0, 2, 3, 10 |
| Après l'appel intérieur, entrée `False` | 1, 3, 4 |
| Après l'appel extérieur, entrée `True` | 0, 2, 4, 5 |

La réponse, dans le type demandé, est :

```python
[True, False, True, False, True, True, False, False, False, False, False]
```

> [!PIEGE]
> Si l'on teste toutes les occupations sur une photographie de la file *avant* le pas, on bloque à tort la voiture en 2 derrière celle en 3. Ce serait une autre règle de simulation.

### Q9
> [!INDICATION]
> Découper le résultat en trois morceaux : la partie immobile, la case qui ne peut rien recevoir de sa gauche, puis les anciennes valeurs à décaler.

#### Solution

Les cases d'indices strictement inférieurs à `m` ne bougent pas. En `m`, la voiture éventuelle part et personne ne la remplace. À chaque indice `i > m`, on doit retrouver l'ancienne valeur `L[i-1]`. D'où :

```python
def avancer_fin(L, m):
    return L[:m] + [False] + L[m:-1]
```

`L[m:-1]` exclut l'ancienne dernière case, puisque la voiture qui l'occupait sort. Si `m` est justement le dernier indice, cette tranche est vide : le résultat conserve tout le préfixe et libère seulement la dernière case. La construction par concaténation laisse `L` intacte.

### Q10
> [!INDICATION]
> Cette fois, la case libre est à l'extrémité droite du tronçon mobile. Quelles anciennes cases viennent remplir les positions 1 à `m` ?

#### Solution

L'ancienne case `m` peut recevoir une voiture. Par le raisonnement de Q8, aucune voiture du préfixe `L[:m]` n'est bloquée. Ce préfixe est décalé d'une position vers la droite ; `b` prend la position 0. La partie qui suit `m` n'est pas touchée.

```python
def avancer_debut(L, b, m):
    return [b] + L[:m] + L[m+1:]
```

Les trois morceaux ont respectivement pour longueurs 1, $m$ et $n-m-1$ : la longueur reste $n$. Pour `m == 0`, la formule remplace simplement la case d'entrée, supposée libre, par `b`.

### Q11
> [!INDICATION]
> Partir de la barrière et remonter vers la gauche. Quelles voitures sont certaines de ne pas bouger ?

> [!INDICATION]
> Si l'on rencontre une première case libre en remontant, quelle question précédente décrit alors tout ce qui se passe à sa gauche ?

#### Solution

La voiture en `m-1`, s'il y en a une, ne peut franchir la barrière. Si `m-2` est également occupée, sa voiture reste bloquée à son tour. C'est donc le **bloc consécutif de cases occupées accolé à la barrière** qui reste immobile. On cherche le dernier indice libre `j` du préfixe :

```python
def avancer_debut_bloque(L, b, m):
    j = m - 1
    while j >= 0 and L[j]:
        j -= 1
    if j < 0:
        return L[:]
    return avancer_debut(L, b, j)
```

Deux cas justifient les retours :

- Si `j < 0`, toutes les cases avant `m` sont pleines. Même la première voiture reste en place : on n'introduit rien, et on renvoie une **copie** de la file.
- Sinon, la case `j` est libre. Tout ce qui est à sa droite reste inchangé, et le mouvement jusqu'à `j` inclus relève de Q10. L'entrée est alors possible si `b` vaut `True`.

> [!PIEGE]
> `b == False` signifie « ne pas introduire de voiture », non « vider la case 0 ». Une voiture bloquée en 0 doit y rester.

## Partie III — Une étape de simulation à deux files

La case centrale est physiquement unique. Si une voiture l'occupe, seul le booléen de **sa** file y vaut `True` : il faut pouvoir déterminer dans quelle file elle continuera au pas suivant.

### Q12
> [!INDICATION]
> Construire les deux listes intermédiaires après le mouvement de l'aval, avant de traiter la priorité.

> [!INDICATION]
> À quel instant faut-il observer la file prioritaire pour choisir entre les deux fonctions de déplacement de l'amont de la file secondaire ?

#### Solution

À longueur impaire, l'indice central est `len(L1) // 2`. Après deux appels à `avancer_fin`, tout occupant du croisement l'a quitté. On peut donc appliquer `avancer_debut` à la file prioritaire. Si celle-ci vient de prendre le milieu, on interdit le milieu à l'autre file pour ce pas ; dans le cas contraire, on lui laisse l'accès libre.

```python
def avancer_files(L1, b1, L2, b2):
    m = len(L1) // 2
    if m == 0:
        return [[b1], [b2 and not b1]]

    T1 = avancer_fin(L1, m)
    T2 = avancer_fin(L2, m)

    R1 = avancer_debut(T1, b1, m)
    if R1[m]:
        R2 = avancer_debut_bloque(T2, b2, m)
    else:
        R2 = avancer_debut(T2, b2, m)
    return [R1, R2]
```

Pour $m>0$, `R1[m]` est aussi l'ancienne valeur `L1[m-1]`. Le programme consulte `R1[m]` pour exprimer directement la question physique : **le milieu vient-il d'être attribué ?** Pour la longueur limite 1, les anciennes voitures sortent et les deux demandes d'entrée visent directement le milieu ; la première est prioritaire. Dans tous les cas, les arguments sont préservés.

> [!METHODE]
> Pour composer deux phases de simulation, donner un nom à l'état intermédiaire. On distingue ainsi ce qui dépend de l'état initial, de la fin de la première phase ou de la décision de priorité.

### Q13
> [!INDICATION]
> Repérer le milieu de chaque liste. Suivre séparément la voiture qui quitte le milieu et les voitures qui souhaitent y entrer.

#### Solution

Les deux listes ont cinq cases : le milieu est en 2. Traçons les indices occupés plutôt que de recopier tous les booléens.

| Moment | File issue de `D` | File issue de `E` |
|---|---|---|
| Départ | 1, 3 | 1, 2 |
| Après déplacement à partir de 2 | 1, 4 | 1, 3 |
| Après traitement de l'amont | 2, 4 | 1, 3 |

La voiture prioritaire en 1 peut entrer en 2 alors même que cette case était initialement occupée sur l'autre file : elle a été libérée en première phase. La voiture non prioritaire en 1 ne peut donc pas avancer. Sans entrée nouvelle, l'appel renvoie :

```python
[[False, False, True, False, True],
 [False, True, False, True, False]]
```

## Partie IV — Transitions

Une configuration est maintenant considérée comme un état. Depuis un même état, les choix des deux booléens d'entrée donnent plusieurs transitions possibles. Il faut distinguer l'existence d'un trajet particulier d'une affirmation portant sur **tous** les trajets.

### Q14
> [!INDICATION]
> Il n'est pas nécessaire qu'une voiture reste à l'arrêt sur le croisement. Chercher comment renouveler indéfiniment la demande de passage prioritaire.

#### Solution

Prenons `L1` pleine et demandons une entrée dans `L1` à chaque pas. Une voiture sort, toutes les autres avancent et une nouvelle arrive : la file prioritaire est de nouveau pleine. Ainsi, au début de chaque étape, elle a une voiture en `m-1` prête à prendre le milieu.

Plaçons initialement une voiture de `L2` en `m-1`, pour $m>0$, avec `L2[m]` libre. Elle voit à chaque pas le milieu réattribué à une voiture prioritaire. **Elle attend indéfiniment**, même si les voitures qui lui barrent successivement l'accès sont toutes différentes.

### Q15
> [!INDICATION]
> Après transcription des deux dessins en listes, explorer toutes les possibilités d'entrée à chaque pas, et pas seulement une suite d'entrées prometteuse.

> [!INDICATION]
> Trouver un trajet donne une borne supérieure sur le minimum. Comment organiser l'exploration pour écarter aussi tous les trajets plus courts ?

#### Solution

On relève, dans le sens de circulation de chaque file, le couple de listes $A_4$ pour 4(a) et le couple $B_4$ pour 4(b). On commence à la profondeur zéro avec $E_0=\{A_4\}$. Si $T_{u,v}(x)$ désigne une application de `avancer_files` à l'état $x$, avec entrées $u$ et $v$, on forme :

$$E_{k+1}=E_k\cup\{T_{u,v}(x)\mid x\in E_k,\ (u,v)\in\{0,1\}^2\}$$

On garde les anciens états, et l'on ajoute tout état que l'on peut obtenir d'eux en un pas. Par récurrence, $E_k$ représente les trajets de longueur **au plus** $k$, au sens où il en contient exactement les états d'arrivée. Le premier rang contenant $B_4$ prouve à la fois qu'un trajet de cette longueur existe et qu'aucun rang précédent ne suffit.

**Limite de lecture :** les repères « (a) », « (b) », `L1` et `L2` subsistent dans l'extrait, mais pas les cases occupées. On ne peut donc pas initialiser ce calcul pour les dessins demandés ni annoncer un nombre minimal. Une fois les dessins transcrits, l'appel à la fonction de Q25 serait `recherche(B4, A4)`, le but en premier argument.

### Q16
> [!INDICATION]
> Après le croisement, une voiture peut-elle être retardée ? Pour un même indice en aval sur les deux files, remonter d'une case et d'un instant.

> [!INDICATION]
> Si l'examen du dessin ne fournit pas directement une obstruction, quel arrêt de l'exploration précédente prouve qu'aucun nouveau trajet ne pourra atteindre la cible ?

#### Solution

Notons $L_s^t$ la file $s$ après $t$ pas. Pour chaque indice $j>m$, le décalage de l'aval donne :

$$L_s^{t+1}[j]=L_s^t[j-1]$$

Ainsi, pour avoir deux cases occupées au **même indice aval** sur les deux files, il faut que les deux cases à l'indice précédent aient été occupées au pas précédent. Or une double occupation en $m$ est interdite. Si initialement il n'y a aucune double occupation à indice égal en aval, il n'y en aura donc jamais. C'est un **invariant** qui permet de réfuter certaines cibles sans explorer les entrées.

Par exemple, pour les données explicites de l'annexe, `debut` est vide, alors que `fin` exige deux occupations à l'indice 3, juste après le milieu 2. Cette `fin` est donc inaccessible depuis ce `debut`. **Le texte n'identifie toutefois pas ces listes aux dessins 4(a) et 4(c).**

En général, le test décisif consiste à chercher 4(c) dans les ensembles de Q15 : apparition signifie « oui », stabilisation sans apparition signifie « non ». **Faute du contenu des dessins, on ne peut trancher leur cas particulier.**

## Partie V — Atteignabilité

L'annexe représente un ensemble d'états par une **liste triée sans doublons**. Le tri sert à la fois à regrouper les répétitions, à chercher par dichotomie et à comparer deux ensembles par égalité de listes. Les questions sur le binaire demandent, elles, de fixer le sens de lecture des bits.

### Q17
> [!INDICATION]
> Dans quel ordre apparaissent toutes les copies d'une même valeur dans une liste triée ? Pour décider d'un ajout, a-t-on besoin de parcourir toute la sortie déjà construite ?

#### Solution

```python
def elim_double(L):
    R = []
    for x in L:
        if not R or x != R[-1]:
            R.append(x)
    return R
```

Après chaque tour, `R` contient, dans l'ordre, une occurrence de chaque valeur du préfixe déjà lu. Si `R` est vide, on doit conserver `x`. Sinon, le tri garantit qu'une répétition de `x` ne peut que prolonger le dernier groupe. Comparer à `R[-1]` suffit donc. Le `or` évite cet accès lorsque `R` est vide.

Pour $N$ éléments, il y a $N$ tours et au plus $N-1$ comparaisons. Avec des comparaisons de coût constant, le temps est en **$\Theta(N)$**, les `append` ayant un coût amorti constant. Si les éléments sont eux-mêmes des configurations, le **nombre de comparaisons** reste linéaire, mais chacune peut examiner plusieurs booléens.

> [!PIEGE]
> Tester `x not in R` parcourrait potentiellement toute la sortie à chaque tour. Cette solution perdrait le bénéfice du tri et pourrait être quadratique.

### Q18
> [!INDICATION]
> Distinguer la branche qui supprime le deuxième élément de celle qui place définitivement le premier élément dans le résultat.

#### Solution

Les deux premiers `1` étant égaux, `del liste[1]` supprime le second. La tête `1` est maintenant suivie de `2` : la fonction renvoie `[1]` suivi du résultat sur la tranche restante. Le même mécanisme réduit les deux `2` à un seul, puis les trois `3` à un seul. La liste `[5]` relève du cas de base. L'appel renvoie donc **`[1, 2, 3, 5]`**.

La valeur demandée est la **liste renvoyée**. L'instruction `del` peut aussi modifier la liste sur laquelle elle s'exécute, tandis que `liste[1:]` construit une nouvelle liste pour l'appel suivant.

### Q19
> [!INDICATION]
> Essayer une liste très courte dans laquelle une valeur se répète, mais avec une autre valeur entre ses deux occurrences.

#### Solution

Avec `[1, 2, 1]`, les deux premiers éléments sont différents : le premier `1` est conservé. Dans `[2, 1]`, le `2` est également conservé, puis le dernier `1` est renvoyé. Le résultat est **`[1, 2, 1]`**, qui contient toujours deux `1`.

La fonction élimine les répétitions **consécutives**. Elle convient si toutes les occurrences de chaque valeur sont groupées, ce que garantit le tri, mais pas pour une liste quelconque.

### Q20
> [!INDICATION]
> Dans `for x in L`, déterminer d'abord ce que représentent `x[0]` et `x[1]`. Compter ensuite les niveaux de listes, notamment dans l'affectation `espace = [init]`.

#### Solution

| Objet | Type et structure |
|---|---|
| Retour de `recherche` dans l'annexe | `bool` : `True` si le but est atteint, `False` sinon. |
| `but` | Une configuration `[L1, L2]` : liste de deux listes de booléens de même longueur impaire. |
| `espace` | Liste de configurations : chacun de ses éléments a la structure de `but`. |
| Retour de `successeurs` | Liste de configurations, comme `espace`. |

`res.append(avancer_files(...))` ajoute **un couple de files comme un seul élément** de `res`. Les quatre appels correspondent aux quatre choix d'entrée, mais leurs résultats ne sont pas nécessairement distincts. C'est pourquoi la recherche prévoit un dédoublonnage.

### Q21
> [!INDICATION]
> Comparer la quantité d'information éliminée par un tour des deux boucles. Un arrêt anticipé dans un cas favorable suffit-il à améliorer le pire cas ?

> [!INDICATION]
> Examiner aussi l'accès réalisé après la boucle de `in2`. Quelle propriété d'`espace` le rend licite ici ?

#### Solution

`in1` avance `a` d'une unité à la fois. Le tri permet un arrêt si l'on dépasse la valeur cherchée, mais, si cette valeur est supérieure à toutes celles de la liste, **tout est parcouru**.

Dans `in2`, si l'élément est présent, une occurrence reste entre `a` et `b` inclus :

- lorsque `liste[pivot] < element`, le pivot et toute sa gauche peuvent être écartés ;
- sinon, on garde la moitié gauche, **pivot compris** : il pourrait être égal à l'élément.

L'intervalle se réduit jusqu'à un seul indice. L'égalité finale indique si l'élément y figure réellement. Pour $N$ éléments, on choisit donc **`in2`**, en $O(\log N)$ comparaisons dans le pire cas, contre $O(N)$ pour `in1`.

> [!PIEGE]
> `in2` telle qu'elle est écrite échoue sur la liste vide : le test final lirait `liste[0]`. L'annexe conserve `init` dans `espace`, qui n'est donc jamais vide. Pour une fonction générale, on ajouterait d'abord `if not liste: return False`.

### Q22
> [!INDICATION]
> Lire les bits dans l'ordre de l'exemple. Lorsqu'on ajoute un chiffre à droite d'un nombre en base deux, comment change le poids de tous les chiffres déjà lus ?

#### Solution

On maintient dans `valeur` l'entier représenté par le préfixe déjà traité. L'ajout d'un bit à droite décale tous les anciens bits d'un rang : leur contribution est multipliée par deux. Le nouveau bit apporte ensuite 0 ou 1.

```python
def versEntier(L):
    valeur = 0
    for bit in L:
        valeur = 2 * valeur + int(bit)
    return valeur
```

Pour `[True, False, False]`, l'accumulateur prend successivement les valeurs 1, 2 et 4. Le premier élément de la liste est donc bien le **bit de poids fort**.

### Q23
> [!INDICATION]
> Déterminer le plus grand entier que l'on peut écrire avec un nombre fixé de bits. Vérifier la borne sur une puissance de deux.

> [!INDICATION]
> Le reste modulo 2 donne le prochain bit à écrire à droite. Que représente le quotient après la division entière ?

#### Solution

Sur $t$ bits, on peut représenter les entiers de 0 à $2^t-1$ inclus. La condition exacte sur $t$ est donc $n<2^t$. Pour un entier strictement positif, le plus petit choix est :

$$\boxed{t_{\min}=\lfloor\log_2 n\rfloor+1}$$

Ainsi, deux bits ne suffisent pas à coder 4 : le maximum sur deux bits est 3. Pour zéro, un bit `False` suffit avec la convention d'une écriture non vide. Si l'on admet la file vide, le programme accepte aussi une taille nulle pour zéro.

```python
def versFile(n, taille):
    res = taille * [False]
    i = taille - 1
    while n > 0:
        if n % 2 != 0:
            res[i] = True
        n = n // 2
        i = i - 1
    return res
```

Après avoir extrait le reste, le quotient représente exactement les bits de poids plus fort restant à écrire. **Quand `n` devient nul**, tous les bits restants valent zéro ; ils ont déjà la bonne valeur dans `res`. Pour reconstruire une file donnée, il faut conserver sa longueur : `[True]` et `[False, True]` ont la même image par `versEntier`.

### Q24
> [!INDICATION]
> Un système fini peut tourner indéfiniment entre deux états. Chercher plutôt une quantité que la boucle conserve ou augmente, sans jamais la diminuer.

> [!INDICATION]
> Pourquoi l'égalité des listes triées sans doublons exprime-t-elle ici la stabilisation d'un ensemble ?

#### Solution

Fixons la longueur $n$ des files. Un état utilise $2n$ booléens : il existe donc **au plus $2^{2n}$ états**. Cette borne suffit, même si elle compte aussi des couples interdits au croisement.

À chaque tour, le nouvel `espace` est formé de l'ancien et de tous ses successeurs. Le tri change l'ordre, pas les valeurs présentes ; l'élimination des doublons conserve un exemplaire de chaque état. On obtient donc un ensemble qui contient le précédent. Comme les deux représentations sont triées sans doublons, un échec de `egal` signifie qu'il y a **au moins un nouvel état**.

Chaque tour qui ne termine pas l'appel augmente ainsi strictement le cardinal. Celui-ci ne peut dépasser la borne finie. Au plus tard lors d'un tour sans ajout, `stop` devient vrai et la boucle s'arrête ; elle peut aussi s'interrompre plus tôt en trouvant `but`.

> [!METHODE]
> Pour que la comparaison avec `ancien` ait un sens, il faut préserver l'ancienne liste. Ici `espace + successeurs(espace)` construit une nouvelle liste, et c'est cette dernière qui est triée. Une modification en place de la liste partagée avec `ancien` ne donnerait pas cette garantie.

### Q25
> [!INDICATION]
> Donner un sens précis au compteur avant le premier tour, puis après une expansion. Les états mémorisés correspondent-ils à un nombre d'étapes exact ou à une borne supérieure ?

> [!INDICATION]
> Placer le test du but de façon à compter correctement un trajet qui ne demande aucun mouvement.

#### Solution

On adopte la convention : **entier non négatif pour le minimum, `None` si le but est inaccessible**. Le test d'appartenance se fait avant de construire l'étape suivante.

```python
def recherche(but, init):
    espace = [init]
    k = 0
    while but not in espace:
        nouveau = espace + successeurs(espace)
        nouveau.sort()
        nouveau = elim_double(nouveau)
        if egal(espace, nouveau):
            return None
        espace = nouveau
        k += 1
    return k
```

L'invariant de boucle est : **au test de rang `k`, `espace` contient exactement les états accessibles en au plus `k` étapes**.

- Au rang 0, le seul état est `init`.
- Lors d'une expansion, tout état ajouté est obtenu en prolongeant un trajet d'au plus `k` étapes. Réciproquement, un trajet de `k+1` étapes possède un avant-dernier état accessible en `k` étapes : son arrivée figure bien parmi les successeurs.

Le premier succès au rang `k` prouve donc la minimalité, et non la seule existence d'un trajet. En particulier, `but == init` donne 0. Si aucun nouvel état n'apparaît alors que le but est absent, refaire l'expansion redonnerait le même ensemble : il faut renvoyer `None`.

## Partie VI — Base de données

Chaque ligne de `Voie` porte **deux rôles distincts** pour les identifiants de croisements : le départ et l'arrivée. La colonne `id` de `Croisement` sert à retrouver les coordonnées d'un identifiant. On écrit `:c` pour la valeur fournie en paramètre.

### Q26
> [!INDICATION]
> Dans quelle table trouve-t-on en même temps la condition sur le départ et l'information demandée sur l'arrivée ?

#### Solution

La table `Voie` suffit : on filtre sur le départ, puis on lit l'autre extrémité.

```sql
SELECT DISTINCT V.id_croisement_fin
FROM Voie AS V
WHERE V.id_croisement_debut = :c;
```

`DISTINCT` évite d'annoncer deux fois le même croisement si deux voies issues de `c` y aboutissent. Aucune condition de longueur n'est nécessaire : une ligne représente déjà **une voie**.

### Q27
> [!INDICATION]
> Reprendre les identifiants d'arrivée obtenus à la question précédente. Où sont stockées les deux colonnes que l'on souhaite maintenant afficher ?

#### Solution

Une sous-requête fournit les identifiants d'arrivée ; la requête extérieure sélectionne les croisements correspondants et lit leurs coordonnées.

```sql
SELECT C.longitude, C.latitude
FROM Croisement AS C
WHERE C.id IN (
    SELECT V.id_croisement_fin
    FROM Voie AS V
    WHERE V.id_croisement_debut = :c
);
```

Le test `IN` exprime l'existence d'au moins une voie convenable : même si plusieurs voies ont la même arrivée, on ne sélectionne qu'une fois la ligne de ce croisement. Avec une jointure, la condition de liaison à utiliser serait `C.id = V.id_croisement_fin` ; la colonne de **départ** sert, elle, au filtre sur `:c`.

### Q28
> [!INDICATION]
> Lire `V1` et `V2` comme les deux tronçons d'un trajet. Repérer l'extrémité fixée par `WHERE`, le point de raccord fixé par `ON` et l'extrémité affichée par `SELECT`.

#### Solution

`V1` est une voie partant de `c`. Pour chaque telle voie, la jointure choisit une `V2` dont le départ coïncide avec l'arrivée de `V1`. Le `SELECT` affiche l'arrivée de `V2`. La requête renvoie donc **un identifiant d'arrivée par parcours de deux voies successives depuis `c`**.

Deux nuances comptent : il n'y a pas de `DISTINCT`, donc les identifiants peuvent se répéter ; rien n'exige que le parcours soit le plus court. Par exemple, un aller par une voie puis un retour par la voie opposée peuvent faire apparaître `c` lui-même.

## Bilan

- **Pour simuler un pas**, déterminer de quel instant provient la valeur lue. Une case occupée au départ peut être libre quand vient le tour de la voiture suivante.
- **Pour écrire une fonction sur les listes**, vérifier les extrémités : dernière case seule en Q9, préfixe entièrement bloqué en Q11, liste vide en Q17. Distinguer une copie d'un second nom donné au même objet.
- **Pour prouver un minimum**, donner la signification du rang d'exploration. Exhiber un trajet ne suffit pas : la première apparition dans une exploration par profondeur croissante fournit aussi la borne inférieure.
- **Pour prouver un arrêt**, associer la finitude des états à la croissance stricte de l'ensemble mémorisé tant que la recherche continue.
- **Pour lire une jointure**, nommer les rôles des colonnes avant d'interpréter le résultat. « Deux voies successives » ne signifie ni « deux voies distinctes imposées par la requête » ni « distance minimale égale à deux ».
