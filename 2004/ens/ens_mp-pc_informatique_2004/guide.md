# ENS MP-PC — Informatique 2004 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures et comporte 13 questions. Elle compare deux façons d’exploiter les connecteurs ET et OU. Dans le graphe, un sommet OU peut transmettre l’accessibilité par un successeur, tandis qu’un sommet ET doit la transmettre par tous ses successeurs. Dans l’automate, le connecteur décrit les branches d’un calcul pendant la lecture d’un mot.

- **Q1 à Q7.** Interpréter une définition récursive sur un graphe qui peut contenir des cycles, construire le plus petit point fixe et passer d’un calcul global à un parcours inverse linéaire pour une cible.
- **Q8 à Q13.** Lire un arbre de calcul, raisonner par récurrence sur les suffixes, puis comparer la taille des automates alternants et non déterministes.

Les questions Q4, Q8 à Q11 et la première sous-question de Q13 reposent sur des techniques courtes. Q5 et Q7 demandent de distinguer soigneusement les étapes de l’algorithme et leurs invariants. Pour Q13.2, réserver du temps à l’initialisation du compteur et à son premier débordement. Le sujet laisse le choix du langage et fournit un exemple de pseudo-code en annexe.

## Partie 1 — Accessibilité dans les graphes ET/OU

**Rappel de cours.** Une application est un point fixe d’un opérateur si une application de l’opérateur la laisse inchangée. Pour les tableaux d’ensembles, l’ordre utilisé est l’inclusion case par case. Une suite croissante de tels tableaux de taille finie doit se stabiliser, car chaque changement ajoute au moins un élément dans une case. Pour obtenir le plus petit point fixe, il faut aussi comparer chaque itéré à un point fixe arbitraire.

On peut lire $A_{\mathcal G}$ comme une matrice booléenne. La ligne de $s$ recense les cibles accessibles depuis $s$. La colonne de $t$ recense les sommets depuis lesquels on atteint $t$. Les deux lectures servent à des algorithmes différents dans cette partie.

On note $N=|V|$ et $G(s)$ l’ensemble des successeurs de $s$. L’union vide vaut $\varnothing$ et l’intersection vide, vaut $V$.

On note $F(g)(s)$ le membre de droite de l’équation de compatibilité au sommet $s$. Les applications compatibles sont les points fixes de $F$.

### Q1

> [!INDICATION]
> Substituer la valeur constante dans les deux équations. Commencer par le cas où il n’y a aucun successeur et comparer avec le cas où il y en a au moins un.

#### Solution

Pour l’application constante de valeur $V$, la règle ET donne $V$ pour tout sommet ET, y compris sans successeur. La règle OU donne $V$ lorsque le sommet a au moins un successeur et $\{s\}$ lorsque le sommet $s$ n’en a aucun.

**L’affirmation est fausse pour les graphes autorisés.** Prendre deux sommets $s,t$, tous deux OU, et aucune arête. L’équation en $s$ impose $g(s)=\{s\}$. Pour $N>1$, l’application constante de valeur $V$ est compatible exactement lorsque tout sommet OU possède un successeur.

> [!METHODE]
> Pour éprouver une règle portant sur tous les sommets, tester les listes vides avant les exemples cycliques. Le cas à deux sommets est le premier où le singleton et l’ensemble des sommets peuvent différer.

### Q2

> [!INDICATION]
> Raisonner sur l’appartenance d’une cible donnée. Pour un sommet OU, comparer les témoins possibles dans les deux applications.

> [!INDICATION]
> Construire un exemple où certaines images peuvent varier librement. Pour cela, examiner l’équation de compatibilité d’un sommet dont le seul successeur est lui-même.

#### Solution

**L’affirmation est fausse, même lorsque tout sommet a un successeur.** Considérons quatre sommets OU $r,u,v,t$, les arêtes de $r$ vers $u$ et $v$, puis une boucle sur chacun des sommets $u,v,t$. Posons les applications suivantes.

| Sommet | $g_1$ | $g_2$ | $h=g_1\cap g_2$ |
|---|---|---|---|
| $r$ | $\{r,u,v,t\}$ | $\{r,u,v,t\}$ | $\{r,u,v,t\}$ |
| $u$ | $\{u,t\}$ | $\{u\}$ | $\{u\}$ |
| $v$ | $\{v\}$ | $\{v,t\}$ | $\{v\}$ |
| $t$ | $\{t\}$ | $\{t\}$ | $\{t\}$ |

Sur une boucle seule, la compatibilité exige uniquement que le sommet appartienne à son image. En $r$, l’union des deux images des successeurs contient $t$ dans chacune des deux applications. Ainsi $g_1$ et $g_2$ sont compatibles. Pour leur intersection $h$, l’équation en $r$ donne

$$F(h)(r)=\{r,u,v\}$$

Or $t\in h(r)$. L’intersection point par point ne préserve donc pas la compatibilité.

> [!PIEGE]
> Une intersection de deux unions exige un témoin dans chaque union. Celui de la première peut être $u$ et celui de la seconde $v$. Une union d’intersections exige un même témoin dans les deux familles. Au contraire, pour la règle ET, l’appartenance à chacune des images des successeurs doit tenir dans les deux applications, ce qui permet d’intervertir les intersections.

### Q3

> [!INDICATION]
> Chercher ce que contient obligatoirement l’image de chaque sommet dans toute application compatible.

> [!INDICATION]
> Appliquer plusieurs fois l’opérateur qui donne le membre de droite. Comparer les itérés entre eux et à une application compatible arbitraire.

#### Solution

L’opérateur $F$ est croissant pour l’inclusion point par point, car l’union et l’intersection sont croissantes en chacun de leurs termes. Soit $B_0(s)=\{s\}$ pour tout $s$. Le singleton $\{s\}$ figure dans $F(B_0)(s)$, donc $B_0\subseteq F(B_0)$ point par point. Posons

$$B_{k+1}=F(B_k)$$

Par croissance de $F$, la suite est croissante. L’ensemble des applications de $V$ dans $2^V$ est fini, donc la suite atteint une valeur stationnaire $B$, point fixe de $F$.

Pour toute application compatible $g$, la famille initiale est incluse dans $g$.

Si $B_k\subseteq g$, la croissance de $F$ donne $F(B_k)\subseteq F(g)$. Comme $g$ est fixe, on obtient $B_{k+1}\subseteq g$.

Ainsi $B$ est incluse dans toute application compatible. Deux applications compatibles minimales en ce sens sont incluses l’une dans l’autre.

$$\boxed{A_{\mathcal G}=B}$$

> [!METHODE]
> La preuve a deux obligations distinctes. La stabilisation donne la compatibilité. La comparaison des itérés avec toute application compatible donne la minimalité. Une condition d’arrêt qui compare deux itérés consécutifs permet de détecter la stabilisation en pratique.

### Q4

> [!INDICATION]
> Avec un tableau de booléens, écrire chacune des opérations sur une seule case puis étendre le calcul à toutes les cases.

> [!INDICATION]
> Pour agréger plusieurs images, déterminer séparément la valeur initiale pour OU et celle pour ET. Compter le coût d’un agrégat en fonction de la longueur de la liste.

#### Solution

Les ensembles manipulés par les fonctions sont des tableaux de booléens indexés par $V$. Les successeurs sont stockés dans des listes sans répétition. `init(b)` initialise un tableau indexé par $V$ à la valeur `b`.

```text
appartient(x, U):
    retourner U[x]

egaux(U, W):
    pour x dans V:
        si U[x] != W[x]:
            retourner faux
    retourner vrai

union(U, W):
    R := init(faux)
    pour x dans V:
        R[x] := U[x] ou W[x]
    retourner R

agreger(L, g, type):
    R := init(type = ET)
    pour u dans L:
        pour x dans V:
            si type = OU:
                R[x] := R[x] ou g[u][x]
            sinon:
                R[x] := R[x] et g[u][x]
    retourner R

union_images(S, g):
    L := liste vide
    pour u dans V:
        si S[u]:
            ajouter u en tête de L
    retourner agreger(L, g, OU)

compatible(g, G, f):
    pour s dans V:
        R := agreger(G[s], g, f[s])
        R[s] := vrai
        si non egaux(R, g[s]):
            retourner faux
    retourner vrai
```

1. L’accès à la case de $x$ donne directement l’appartenance, en **$O(1)$**.
2. Les ensembles coïncident si toutes leurs cases coïncident, d’où **$O(N)$**.
3. Le « ou » des cases calcule l’union, en **$O(N)$**.
4. Après chaque image parcourue, chaque case vaut le « ou » des valeurs déjà lues pour cet indice. Le tableau initial représente l’union vide. Le coût est **$O(N(1+|S|))$**.
5. L’agrégat vaut l’union ou l’intersection voulue, avec l’élément neutre du type considéré. Mettre la case de $s$ à vrai ajoute le singleton, puis le test compare avec $g(s)$. Il coûte $O(N(1+|G(s)|))$ par sommet, soit **$O(N|\mathcal G|)$** au total.

> [!METHODE]
> Pour établir le coût d’un traitement sur toutes les listes de successeurs, sommer leurs longueurs. La somme est $|E|$, et le coût fixe de traitement de chaque liste doit être ajouté, même lorsque la liste est vide. Ici, chaque opération sur une image coûte jusqu’à $N$ accès booléens.

### Q5

> [!INDICATION]
> Pour la figure, relever d’abord chaque liste de successeurs et le type du sommet. Tenir deux colonnes d’étapes distinctes, de façon à lire partout les valeurs du même rang.

> [!INDICATION]
> Pour la preuve de stabilisation, fixer une cible et ne garder que son appartenance à chaque image. Compter le nombre de changements de cette colonne et examiner ce qui se passe lorsqu’un passage ne la modifie plus.

#### Solution

**1. Calcul sur la figure 1.** Les sommets ET sont $1,4,6,8$. Leurs successeurs, ainsi que ceux des sommets OU, figurent dans la deuxième colonne. Chaque suite de chiffres désigne l’ensemble de ces chiffres. Chaque colonne est calculée à partir de la précédente.

| Sommet | Successeurs | Étape 0 | Étape 1 | Étape 2 | Étape 3 | Étape 4 | Étape 5 | Étape 6 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 1 | 13 | 1346 | 1346 | 13468 | 13468 | 13468 |
| 2 | 1 | 2 | 12 | 123 | 12346 | 12346 | 123468 | 123468 |
| 3 | 46 | 3 | 346 | 346 | 3468 | 3468 | 3468 | 3468 |
| 4 | 25 | 4 | 4 | 4 | 34 | 346 | 346 | 3468 |
| 5 | 8 | 5 | 58 | 358 | 34568 | 34568 | 34568 | 34568 |
| 6 | 79 | 6 | 6 | 68 | 368 | 3468 | 3468 | 3468 |
| 7 | 8 | 7 | 78 | 378 | 34678 | 34678 | 34678 | 34678 |
| 8 | 3 | 8 | 38 | 3468 | 3468 | 3468 | 3468 | 3468 |
| 9 | 68 | 9 | 689 | 3689 | 34689 | 34689 | 34689 | 34689 |

**2. Stabilisation.** Fixons une cible $t$ et notons $X_n(t)$ l’ensemble des sommets qui l’atteignent à l’étape $n$. Par définition, $s$ figure dans cet ensemble si $t\in A_n(s)$.

Cette suite part de $\{t\}$. La règle d’évolution conserve les sommets déjà présents, ajoute les sommets OU qui ont un successeur dans $X_n(t)$ et les sommets ET dont tous les successeurs y sont. Elle dépend uniquement de $X_n(t)$. Une égalité entre deux termes consécutifs est donc définitive. Chaque passage strict ajoute au moins un sommet parmi les $N-1$ absents au départ. La même borne vaut pour toute cible, et le cas du graphe vide est immédiat.

$$\boxed{M=\max(0,N-1)}$$

La borne est atteinte pour une chaîne orientée de $N$ sommets OU et la cible placée à son extrémité terminale.

**3. Identification de la limite.** La récurrence du sujet s’écrit point par point

$$A_{n+1}=A_n\cup F(A_n)$$

En effet, chaque image contient déjà son sommet. On a $A_0\subseteq F(A_0)$. Si $A_n\subseteq F(A_n)$, la formule donne $A_{n+1}=F(A_n)$. La croissance de $F$ entraîne alors $A_{n+1}\subseteq F(A_{n+1})$.

Ainsi les $A_n$ sont exactement les itérés de la Q3. **La limite $A$ est $A_{\mathcal G}$.**

**4. Algorithme.** Dans le code, `agreger` est la fonction de la Q4. Chaque passage calcule un tableau distinct à partir du précédent.

```text
accessibilites(G, f):
    A := tableau indexé par V
    pour s dans V:
        A[s] := init(faux)
        A[s][s] := vrai
    répéter max(0, N - 1) fois:
        B := tableau indexé par V
        pour s dans V:
            B[s] := agreger(G[s], A, f[s])
            B[s][s] := vrai
        A := B
    retourner A
```

L’initialisation prend $O(N^2)$ et un passage prend $O(N|\mathcal G|)$. Le temps total est **$O(N^2|\mathcal G|)$** pour un graphe non vide. Les deux familles de tableaux occupent $O(N^2)$ cases hors stockage du graphe.

Le sommet $6$ fournit une vérification du tableau. Les images initiales des sommets 7 et 9 sont disjointes, ce qui donne $A_1(6)=\{6\}$. Au deuxième passage, elles ont le sommet 8 en commun, donc $A_2(6)=\{6,8\}$. Les deux arêtes de sens opposé entre les sommets 6 et 9 jouent des rôles distincts, puisque l’une intervient dans une conjonction et l’autre dans une disjonction.

> [!PIEGE]
> Modifier les lignes en place change le calcul des étapes. Par exemple, une ligne mise à jour tôt peut transmettre une cible à une ligne calculée plus tard au même passage. Le tableau demandé correspond à des itérations simultanées.

### Q6

> [!INDICATION]
> Développer la condition d’intersection non vide. Repérer l’ordre dans lequel apparaissent le choix d’une cible et les conditions imposées par un sommet ET.

> [!INDICATION]
> Exprimer la réponse à l’aide de colonnes de la relation d’accessibilité et réutiliser le calcul de la Q5.

#### Solution

On examine séparément chaque cible de $S$ et on prend l’union des résultats. Pour une cible $t$, le calcul de la Q5 se restreint à la colonne $X_n(t)$. Dans le pseudo-code, `valide` réduit les cases des successeurs par OU ou ET, avec faux ou vrai comme valeur initiale, respectivement.

```text
antecedents(G, f, S):
    R := init(faux)
    pour t dans V tel que S[t]:
        X := init(faux)
        X[t] := vrai
        répéter max(0, N - 1) fois:
            Y := init(faux)
            pour s dans V:
                Y[s] := (s = t) ou valide(G[s], X, f[s])
            X := Y
        R := union(R, X)
    retourner R
```

La preuve de la Q5 donne $X=X_M(t)$ après chaque calcul de colonne. Un sommet figure dans le résultat si, et seulement si, au moins une cible de $S$ appartient à son image par $A_{\mathcal G}$. Chaque passage sur une colonne coûte $O(|\mathcal G|)$. Le temps total est **$O(N+|S|N|\mathcal G|)$**. La propagation de la Q7 donne ensuite une variante en $O((1+|S|)|\mathcal G|)$, en réutilisant les listes de prédécesseurs.

> [!PIEGE]
> Prenons un sommet ET dont les deux seuls successeurs $p$ et $q$ sont des sommets OU sans successeur, et choisissons $S=\{p,q\}$. Le premier successeur atteint seulement $p$ et le second seulement $q$. Le sommet ET n’atteint aucune cible de $S$. Si les deux cibles servaient ensemble de graines à une seule propagation, le sommet ET serait ajouté à tort.

### Q7

> [!INDICATION]
> Suivre le compteur d’un prédécesseur chaque fois qu’un de ses successeurs rejoint $T$. Traiter à part les sommets dont le compteur a été forcé à zéro.

> [!INDICATION]
> Pour la preuve de correction, montrer d’abord que les insertions sont justifiées. À l’arrêt, vérifier la fermeture par les règles ET et OU, y compris pour les listes de successeurs vides.

#### Solution

**1. Coût de la figure 2.** Après la mise à zéro du compteur de $s_0$, les compteurs ne font que décroître. L’ajout déclenché par un décrément se produit uniquement lors du passage de 1 à 0. Chaque sommet est donc extrait au plus une fois. La cible $s_0$, déjà en pile au départ, ne peut y être remise.

Le parcours de $\mathrm{prec}(s)$ est payé une fois pour chaque sommet $s$ extrait. Chaque arête est ainsi examinée au plus une fois. Le temps est **$O(|\mathcal G|)$**.

**2. Correction.** L’algorithme imprimé fonctionne si tout sommet ET a un successeur. En général, **il faut aussi placer initialement dans $S$ tous les sommets ET sans successeur**.

Prenons deux sommets isolés $s_0$ et $u$, de types OU et ET respectivement. L’intersection vide impose $s_0\in A_{\mathcal G}(u)$. La figure 2 renvoie seulement $\{s_0\}$.

Soit $B$ l’ensemble des sommets mis en pile au départ, à savoir la cible et, dans la version corrigée, les sommets ET sans successeur. On initialise leurs compteurs à zéro. À l’entrée dans la boucle externe, hors de $B$, le compteur d’un sommet ET $u$ vérifie

$$n(u)=|G(u)\setminus T|$$

Pour un sommet OU hors de $B$, il vérifie

$$n(u)=1-|G(u)\cap T|$$

Ces identités résultent d’un décrément par arête menant au sommet traité. La preuve du coût reste valable avec l’initialisation corrigée.

Chaque sommet empilé appartient à $X_M(s_0)$. C’est vrai initialement, puis l’insertion d’un sommet OU dispose d’un successeur déjà traité et celle d’un sommet ET dispose de tous ses successeurs déjà traités.

À l’arrêt, tout sommet empilé a été traité. Si un sommet OU hors de $B$ a un successeur dans $T$, son compteur est passé par zéro au premier de ces successeurs. Si un sommet ET hors de $B$ a tous ses successeurs dans $T$, son compteur est passé par zéro au dernier, puisque son degré était positif.

Ainsi $T$ contient $B$ et est fermé sous les deux règles. Par récurrence à partir de $\{s_0\}$, il contient tous les $X_n(s_0)$. Les deux inclusions donnent

$$\boxed{T=A_{\mathcal G}^{-1}(\{s_0\})}$$

**3. Préparation.** On parcourt les listes de successeurs une fois.

```text
preparer(G, f):
    prec := init(liste vide)
    n := init(0)
    pour u dans V:
        si f[u] = OU:
            n[u] := 1
        pour v dans G[u]:
            ajouter u en tête de prec[v]
            si f[u] = ET:
                n[u] := n[u] + 1
    retourner prec, n
```

Une arête de $u$ vers $v$ ajoute $u$ une seule fois à $\mathrm{prec}(v)$. Elle contribue une unité au compteur initial si $u$ est de type ET. Le temps et l’espace sont **$O(|\mathcal G|)$**.

**4. Test d’accessibilité.** On initialise la pile avec $t$ et les sommets ET de compteur nul, chacun une seule fois. Le tableau booléen `T` marque les sommets traités.

```text
accessible(G, f, s, t):
    prec, n := preparer(G, f)
    S := liste vide
    T := init(faux)
    pour u dans V:
        si u = t ou (f[u] = ET et n[u] = 0):
            n[u] := 0
            ajouter u en tête de S
    tant que S est non vide:
        v := retirer la tête de S
        T[v] := vrai
        pour u dans prec[v]:
            n[u] := n[u] - 1
            si n[u] = 0:
                ajouter u en tête de S
    retourner T[s]
```

L’algorithme renvoie **vrai exactement lorsque $t\in A_{\mathcal G}(s)$**, en **$O(|\mathcal G|)$**.

Sur la figure 1, prenons le sommet 8 comme cible. Son traitement met en pile ses trois prédécesseurs, 5, 7 et 9, car ils sont de type OU. Pour que le sommet 6 soit mis en pile, il faut que les sommets 7 et 9 aient tous deux été traités. Le compteur de 6 passe de 2 à 1 puis à 0, quel que soit l’ordre de traitement de ces deux successeurs.

> [!METHODE]
> L’invariant s’évalue après un traitement complet, lorsque tous les prédécesseurs du dernier sommet extrait ont reçu leur décrément. Pour un sommet OU, un compteur négatif peut apparaître après le traitement de plusieurs successeurs. Le test d’insertion est l’égalité à zéro à l’instant du décrément.

## Partie 2 — Automates alternants

**Rappel de cours.** Dans un automate non déterministe, un chemin réussi suffit à accepter un mot. Dans un automate alternant, un choix OU demande un seul fils, tandis qu’un choix ET demande tous les fils. Les types dépendent de l’état et de la lettre. À la fin du mot, le test porte seulement sur l’état final. Avant la fin du mot, un OU vide rend le calcul impossible et un ET vide termine la branche avec succès.

Si plusieurs branches débouchent sur le même état au même rang de lecture, elles ont la même question à résoudre sur le suffixe restant. Cette observation permet de remplacer un arbre potentiellement grand par un tableau de booléens.

Pour un automate alternant, soit $B_q(w)$ le booléen d’acceptation de $w$ depuis l’état $q$. Sur le mot vide, ce booléen vaut vrai si et seulement si $q\in Q_f$.

Sur un mot $av$, on combine les booléens $B_p(v)$ pour $p\in\delta(q,a)$ par OU si $\tau(q,a)=\lor$ et par ET si $\tau(q,a)=\land$. Un OU vide vaut faux et un ET vide vaut vrai. Ces règles découlent respectivement du choix d’un fils et de l’obligation de réussir depuis chaque fils.

### Q8

> [!INDICATION]
> Dessiner les fils à la lecture du premier symbole. Ensuite, à chaque profondeur, utiliser une seule colonne de la table des transitions.

> [!INDICATION]
> Une branche peut se terminer avant la fin du mot. Repérer quelle transition le permet et quelle transition empêche au contraire de poursuivre le calcul.

#### Solution

Pour chaque mot, $q_0$ lit le premier $0$. La racine a alors deux fils, $q_1$ et $q_0$. Le tableau donne les deux branches à partir de ces fils. La notation « $\mathrm{true}$ » indique un arrêt au nœud qui lit la lettre portée par la dernière flèche. Ce nœud n’a aucun fils.

| Mot | Branche depuis $q_1$ | Branche depuis $q_0$ |
|---|---|---|
| $0101$ | $q_1\xrightarrow{1}q_1\xrightarrow{0}\mathrm{true}$ | $q_0\xrightarrow{1}q_3\xrightarrow{0}q_2\xrightarrow{1}\mathrm{true}$ |
| $0110$ | $q_1\xrightarrow{1}q_1\xrightarrow{1}q_1\xrightarrow{0}\mathrm{true}$ | $q_0\xrightarrow{1}q_2\xrightarrow{1}\mathrm{true}$ |
| $0111$ | $q_1\xrightarrow{1}q_0\xrightarrow{1}q_2\xrightarrow{1}\mathrm{true}$ | $q_0\xrightarrow{1}q_2\xrightarrow{1}\mathrm{true}$ |

Tous les autres pas des branches respectent la table. Sur chacun des trois mots, les feuilles s’arrêtent à une profondeur strictement inférieure à la longueur du mot. **Les trois calculs réussissent**, bien que $Q_f$ soit vide.

> [!PIEGE]
> Sur $0101$, choisir $q_2$ depuis le second $q_0$ ferait arriver sur un $0$ avec une transition de type OU vide. Même si l’autre branche réussissait, la conjonction de la racine échouerait. Dans le calcul retenu, le choix $q_3$ permet de franchir ce $0$.

### Q9

> [!INDICATION]
> Comparer le choix effectué le long d’un chemin d’automate non déterministe avec le nombre de fils exigé par chacun des deux types de transition.

#### Solution

Pour un automate fini non déterministe à transitions étiquetées par des lettres, on conserve les états, l’état initial, les états finaux et les ensembles de successeurs. On choisit le type OU pour tout couple état-lettre. Un calcul réussi est alors un chemin de l’état initial à un état final qui lit le mot entier. Un ensemble vide de successeurs bloque ce chemin.

**Le langage et la taille sont conservés avec un état initial unique.** Si le modèle non déterministe autorise plusieurs états initiaux, on ajoute un état initial qui recopie leurs transitions sortantes. Il est final si l’un d’entre eux l’est. Cette normalisation conserve le langage et donne une taille linéaire.

> [!METHODE]
> Une construction d’automate se vérifie dans les deux sens. Ici, tout chemin acceptant est un calcul réussi, et comme chaque nœud interne a exactement un fils, tout calcul réussi fournit un chemin acceptant.

### Q10

> [!INDICATION]
> Écrire le booléen qui signifie qu’un calcul peut réussir depuis chaque état sur un suffixe. Commencer la récurrence par le mot vide.

> [!INDICATION]
> Appliquer les lois de De Morgan aux successeurs. Vérifier aussi ce que donne la négation du résultat lorsque l’ensemble des successeurs est vide.

#### Solution

On conserve les transitions et l’état initial, on échange ET et OU pour chaque couple état-lettre et on prend $Q\setminus Q_f$ comme ensemble final. Notons $B_q^c$ les booléens de l’automate construit. Sur $\varepsilon$, l’inversion des états finaux donne

$$B_q^c(\varepsilon)=\neg B_q(\varepsilon)$$

Supposons la propriété vraie sur $v$ pour tout état. Sur $av$, l’échange des types et l’hypothèse de récurrence donnent, par les lois de De Morgan,

$$B_q^c(av)=\neg B_q(av)$$

La propriété vaut aussi avec zéro successeur, puisque vrai et faux s’échangent dans ce cas. À partir de $q_0$, l’automate dual reconnaît donc **le complémentaire dans $A^*$**. Il y a au plus deux lettres, d’où un coût de construction **$O(|\mathcal A|)$**, même si l’on recopie les listes de successeurs.

> [!METHODE]
> L’état initial est sans rôle particulier dans la récurrence. Il faut établir le résultat simultanément depuis tous les états, car les transitions sur la première lettre peuvent mener à n’importe lequel d’entre eux.

### Q11

> [!INDICATION]
> Une branche parvient à un état après avoir lu un préfixe. Identifier les deux informations nécessaires pour calculer si cette branche peut encore réussir.

> [!INDICATION]
> Ranger les sous-problèmes par longueur du suffixe. Compter le coût d’une étape lorsqu’on dispose de toutes les réponses de l’étape précédente.

#### Solution

On calcule les valeurs pour chaque état en remontant les suffixes de $w$. On suppose les lettres accessibles dans un tableau, construit au besoin en temps linéaire.

```text
accepte(w, q0, Q, final, delta, type):
    si w est vide:
        retourner final[q0]
    P := tableau des booléens final[q] pour q dans Q
    pour i de longueur(w) à 1 en décroissant:
        a := w[i]
        R := tableau indexé par Q
        pour q dans Q:
            R[q] := (type[q, a] = ET)
            pour p dans delta[q, a]:
                si type[q, a] = ET:
                    R[q] := R[q] et P[p]
                sinon:
                    R[q] := R[q] ou P[p]
        P := R
    retourner P[q0]
```

Avant de traiter la lettre d’indice $i$, `P[q]` donne l’acceptation depuis $q$ du suffixe situé strictement après cette lettre. Le calcul de `R` applique la récurrence sur le mot commençant en $i$. L’initialisation correspond au suffixe vide.

Chaque lettre coûte au plus $O(|\mathcal A|)$ et la mémoire auxiliaire est $O(|Q|)$ pour les deux tableaux, en plus du mot. **Le temps est $O(|w|\,|\mathcal A|)$ pour $w$ non vide**, avec test direct pour $\varepsilon$ dans le tableau des états finaux.

> [!METHODE]
> L’ordre droite-gauche est un ordre de calcul du tableau, tandis que la définition du mot et des transitions conserve l’ordre de lecture gauche-droite. Chaque case du tableau courant se déduit uniquement du tableau du suffixe suivant. Deux tableaux suffisent, même lorsque les branches d’une même transition se rejoignent plus tard.

### Q12

> [!INDICATION]
> Pour chaque suffixe, regrouper dans un seul ensemble tous les états depuis lesquels ce suffixe est accepté. Identifier l’ensemble associé au suffixe vide.

> [!INDICATION]
> Réutiliser la récurrence de la Q11 pour trouver l’ensemble associé à un suffixe précédé d’une lettre. Pour lire de gauche à droite, chercher comment le non-déterminisme peut deviner le prochain ensemble et comment contrôler ces choix.

#### Solution

Fixons une lettre $a$ et un sous-ensemble $T$ de $Q$. On note $\Phi_a(T)$ l’ensemble des états dont la transition sur cette lettre vaut vrai lorsque seuls les états de $T$ valent vrai.

Soit $H(v)$ l’ensemble des états depuis lesquels $v$ est accepté. La récurrence booléenne donne

$$H(\varepsilon)=Q_f$$

$$H(av)=\Phi_a(H(v))$$

L’automate non déterministe a pour états les sous-ensembles de $Q$ et un état initial neuf $I$. Le seul sous-ensemble final est $Q_f$. Pour chaque $T$ et chaque lettre $a$, on ajoute

$$\Phi_a(T)\xrightarrow{a}T$$

On ajoute aussi $I\xrightarrow{a}T$ si $q_0\in\Phi_a(T)$. L’état $I$ est final exactement si $q_0\in Q_f$.

Sur un mot non vide, une fois le dernier état $Q_f$ fixé, la règle des arêtes impose de droite à gauche l’ensemble $H(v)$ pour chaque suffixe $v$ restant après au moins une lettre lue. L’arête issue de $I$ existe exactement lorsque $q_0\in H(w)$.

À l’inverse, les véritables ensembles $H(v)$ forment le chemin demandé lorsque le mot est accepté. La condition sur $I$ traite le mot vide. **Les deux automates acceptent le même langage.**

Pour $d=|Q|$, la construction donne **$2^d+1$ états** et au plus $2|A|2^d$ arêtes.

On énumère les tableaux de $d$ booléens. Pour chacun et pour chaque lettre, le calcul de $\Phi_a(T)$ balaye une fois les transitions utiles. On identifie le sous-ensemble obtenu en suivant ses $d$ bits dans un arbre binaire de profondeur $d$ qui indexe les sous-ensembles. Le temps total de construction est **$O(2^d|\mathcal A_1|)$**.

Dans l’automate de la Q8, $Q_f$ est vide et, sur la lettre $1$, seul $q_2$ accepte à partir du suffixe vide. La construction produit donc l’arête $\{q_2\}\xrightarrow{1}\varnothing$. L’état initial neuf ne peut pas utiliser cette arête comme premier pas, car $q_0$ n’appartient pas à son ensemble de départ. Le mot $1$ est bien rejeté.

> [!METHODE]
> La récurrence sur les suffixes rend le prédécesseur unique lorsque l’ensemble suivant et la lettre sont connus. Énumérer les ensembles d’arrivée suffit donc à lister toutes les arêtes pour une lettre.

### Q13

> [!INDICATION]
> Pour la première sous-question, repérer ce qu’une répétition d’état permettrait de raccourcir dans un chemin acceptant.

> [!INDICATION]
> Pour la seconde, répartir l’incrément d’un compteur binaire sur deux lectures de $1$. Exprimer le changement d’un bit à partir de la retenue émise par les bits de rang inférieur.

> [!INDICATION]
> Vérifier séparément l’initialisation, la parité de la longueur et l’effet du premier débordement. Demander à l’état initial de reconnaître une valeur précise du compteur à partir de ces informations.

#### Solution

**1. Borne inférieure.** Un chemin acceptant pour $1^{2^n}$ visite $2^n+1$ états en comptant le départ et l’arrivée. Si un état y apparaît deux fois, supprimer la portion du chemin entre ces deux visites conserve un chemin acceptant. Il lit alors un mot strictement plus court, ce qui contredit la définition de $L_n$. **Il faut au moins $2^n+1$ états.**

**2. Construction alternante.** Pour $n=0$, deux états reliés par une seule transition sur $1$ suffisent, avec seulement l’état d’arrivée final. Supposons $n\ge 1$ et posons $m=n-1$.

Sur une longueur impaire $2k+1$, les bits du reste de $k$ modulo $2^m$ forment un compteur. Pour chaque rang, $U_i$ et $V_i$ coderont respectivement les valeurs 0 et 1. On va du rang le moins significatif au rang $m-1$.

Un état $P$ indiquera que $k<2^m$.

On utilise un seul état final $e$, dont les transitions sont toutes de type OU vide. Sur $0$, toutes les transitions de l’automate sont de type OU vide. Sur $1$, les états $U_i,V_i,P$ ont des transitions de type OU.

Chaque terme de la table est un état intermédiaire distinct, atteint en lisant un premier $1$. Cet état a, sur un deuxième $1$, une transition ET vers les états écrits dans son terme. La colonne $e$ indique si l’état final est aussi un successeur direct sur $1$.

| État | Termes donnant les successeurs intermédiaires | Successeur direct $e$ |
|---|---|---|
| $U_i$ | Un terme $U_i\land U_j$ par $j<i$, puis le terme $V_i\land\bigwedge_{j<i} V_j$ | oui |
| $V_i$ | Un terme $V_i\land U_j$ par $j<i$, puis le terme $U_i\land\bigwedge_{j<i} V_j$ | non |
| $P$ | Un terme $P\land U_j$ par $j<m$ | oui |

Au rang zéro, la conjonction sur les rangs inférieurs est neutre. Le dernier terme conserve donc son facteur $V_0$ ou $U_0$. Pour $m=0$, la ligne de $P$ donne seulement le successeur $e$.

Sur la longueur 1, la transition vers $e$ rend vrais tous les $U_i$ et $P$. Les $V_i$ sont faux, car aucun intermédiaire n’est final.

Sur une longueur $2k+3$, les termes de la table évaluent les états du compteur sur la longueur $2k+1$. Un bit conserve sa valeur s’il existe un bit inférieur nul. Il bascule si tous les bits inférieurs valent 1. C’est donc l’incrément modulo $2^m$.

L’état $P$ reste vrai tant qu’il était vrai au pas précédent et qu’un bit était nul. Il devient faux au premier débordement et le reste. Cela établit les significations annoncées par récurrence.

Sur toute longueur paire, $U_i,V_i,P$ sont faux. Ils sont non finaux pour $\varepsilon$. Pour une longueur paire positive, $e$ ne peut réussir après la première lettre, et chaque terme intermédiaire non vide exige des états de ces mêmes types sur une longueur paire réduite de deux. De plus, la lecture d’un $0$ est impossible dans tout calcul réussi. En effet, toute branche doit lire le mot entier, car les transitions ET utilisées sont toutes non vides.

L’état initial, non final, a sur $1$ une transition ET vers $P$ et tous les $V_i$. Le suffixe restant doit avoir une longueur impaire. Il doit donner un compteur actif avec tous les bits à 1. La seule valeur possible est $k=2^m-1$, y compris pour $m=0$. La longueur totale est

$$2(k+1)=2^n$$

Pour chaque rang $i$, les deux familles de termes utilisent $O(i+1)$ états et arêtes, car les termes binaires sont au nombre de $2i$ et les deux termes de retenue ont chacun $i+1$ facteurs. L’état $P$, ses intermédiaires et l’état initial ajoutent $O(m+1)$ à la taille.

**L’automate accepte exactement $L_n$ et sa taille est $O(n^2)$ lorsque $n$ croît.**

Pour $n=3$, le compteur a deux bits. Les suffixes de longueurs 1, 3, 5 et 7 donnent successivement les écritures binaires 00, 01, 10 et 11. Dans les quatre cas, $P$ est vrai.

Le premier retour à 00 se produit à la longueur 9. À cette longueur et aux suivantes, $P$ est faux. L’état initial accepte avec le suffixe de longueur 7, ce qui donne le mot de longueur 8.

> [!METHODE]
> Les états intermédiaires rendent possible un calcul sur deux symboles. Le premier choisit un terme par OU et le second impose tous les littéraux de ce terme par ET. Pour estimer la taille, compter chaque occurrence de littéral, puisqu’elle devient une arête, ainsi que chaque terme, qui devient un état.

> [!PIEGE]
> Tester seulement que les bits sont tous à $1$ accepterait aussi les longueurs où le compteur modulaire revient à cette valeur. L’état $P$ mémorise le franchissement du premier débordement. Sa mise à jour exige que $P$ ait été vrai au pas précédent, ce qui empêche toute réactivation.

## Bilan

- **Graphes ET/OU.** Pour construire un plus petit point fixe, partir d’une famille incluse dans tout point fixe, vérifier la croissance, puis prouver la minimalité par récurrence. Examiner séparément la convention sur les sommets sans successeur.
- **Accessibilité vers une cible.** Fixer la cible transforme les ensembles associés à chaque sommet en booléens. Le parcours inverse déclenche le type OU au premier successeur traité et le type ET au dernier. Les listes inverses et les compteurs évitent de rescanner les arêtes à chaque ajout.
- **Automates.** Sur un mot fixé, le parcours des suffixes partage les sous-calculs. L’échange des types et des états finaux repose sur les mêmes valeurs booléennes. La construction de la Q12 réemploie ces valeurs sous forme d’ensembles d’états.
- **Comparaison de tailles.** Un chemin d’un automate non déterministe qui accepte un unique mot ne peut répéter un état. Pour construire un automate alternant court, on peut répartir un calcul booléen sur plusieurs transitions et contrôler précisément quand ses états cessent d’accepter.

Pour s’entraîner, refaire le tableau de la Q5 en suivant une seule cible, puis retrouver la même colonne avec la Q7. Sur un automate, comparer l’arbre de la Q8 avec le tableau de suffixes de la Q11 permet de voir où les branches partagent un même sous-problème.
