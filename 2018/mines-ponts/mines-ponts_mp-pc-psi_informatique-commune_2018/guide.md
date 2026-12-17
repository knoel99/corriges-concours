# Mines-Ponts MP-PC-PSI — Informatique commune 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Que faut-il conserver d'une suite de niveaux de mer pour décrire les vagues ? Le sujet propose deux réponses : repérer les vagues une à une à partir des passages par le niveau moyen, ou décomposer le signal en composantes sinusoïdales. Entre l'acquisition et ces analyses interviennent plusieurs opérations du programme :

| Partie | Questions | Travail demandé |
|---|---|---|
| I. Stockage | Q1–Q4 | Compter des octets et lire un fichier texte en Python. |
| II. Analyse vague par vague | Q5–Q12 | Intégrer par trapèzes, détecter des franchissements, découper une liste. |
| III. Contrôle | Q13–Q18 | Extraire un maximum, combiner deux tris, évaluer le coût d'un calcul statistique. |
| IV. Base relationnelle | Q19 | Sélectionner des bouées, tester l'absence d'événement, agréger par site. |
| V. Analyse spectrale | Q20–Q21 | Justifier une complexité et traduire une récurrence en Python. |

**Gestion des 1 h 30.** Une répartition possible est de consacrer 10 minutes à la partie I, 25 à la partie II, 25 à la partie III, 10 au SQL, 15 à la TFD et 5 à la relecture. Les calculs de volume, la moyenne et la lecture de fichier sont immédiatement accessibles. La difficulté principale des parties II et III est de savoir ce que représente chaque indice. Les parties IV et V peuvent être abordées sans avoir terminé les tris.

La figure 2 n'est pas lisible dans l'extrait : on peut faire tout le raisonnement de Q5, mais pas les lectures numériques. Cela n'empêche pas de programmer les questions suivantes.

## Partie I — Stockage interne des données

On compte ici la taille du **fichier texte** : le nombre d'octets occupés ultérieurement par un flottant en mémoire Python n'intervient pas.

### Q1

> [!INDICATION]
> Écrire les conversions dans l'ordre : durée en secondes, nombre de mesures, nombre de caractères stockés.

#### Solution

À la fréquence $f$, une durée $D$ secondes fournit $fD$ mesures. En vingt minutes, cela donne :

$$N=2\times(20\times60)=2\,400$$

Chaque mesure correspond à une ligne de huit caractères. Un caractère de huit bits occupant un octet, le produit du nombre de lignes par leur longueur donne :

$$\boxed{V_{20}=19\,200\ \text{octets}}$$

> [!PIEGE]
> Ne pas ajouter un neuvième caractère pour passer à la ligne suivante : l'énoncé l'a déjà compté.

### Q2

> [!INDICATION]
> Distinguer la durée d'une séquence de l'espacement entre deux débuts de séquence. Lequel fixe le nombre de séquences par jour ?

#### Solution

Les enregistrements démarrent toutes les demi-heures. Il y a donc 48 démarrages par jour, même si la bouée n'enregistre que vingt minutes à chaque fois. Sur quinze jours :

$$N_{\mathrm{seq}}=15\times 48=720$$

Chaque séquence occupe le volume trouvé en Q1. Hors en-tête, le volume total vaut :

$$V_{\mathrm{campagne}}=720\times19\,200=13\,824\,000\ \text{octets}$$

Cela représente **environ 14 Mo**, contre environ 1 000 Mo disponibles. L'en-tête ne remet pas en cause la conclusion : **la carte de 1 Go suffit**.

### Q3

> [!INDICATION]
> Comparer la longueur de la ligne avant et après modification. Pour un gain relatif, préciser quelle longueur sert de référence.

#### Solution

Le signe, le point décimal et la fin de ligne ne disparaissent pas. Enlever un chiffre économise **un octet sur les huit octets initiaux** de chaque mesure. Le nombre de lignes étant inchangé, le même rapport s'applique à l'ensemble des mesures :

$$\boxed{\frac{V_{\mathrm{initial}}-V_{\mathrm{final}}}{V_{\mathrm{initial}}}=12{,}5\,\%}$$

Sur le fichier entier, la présence de l'en-tête, non raccourci, ne modifie que très légèrement ce pourcentage.

### Q4

> [!INDICATION]
> Faire une première lecture dont on n'utilise pas le résultat. Que reste-t-il ensuite à parcourir dans le fichier ?

#### Solution

Après la lecture de l'en-tête, un parcours du fichier commence à la première ligne de mesure. On convertit chaque ligne séparément :

```python
with open("donnees.txt", "r") as fichier:
    fichier.readline()
    liste_niveaux = []
    for ligne in fichier:
        liste_niveaux.append(float(ligne))
```

`float` accepte le signe et ignore les espaces ou le saut de ligne en fin de chaîne. Il n'y a pas à découper les lignes suivant les points-virgules : ces séparateurs concernent l'en-tête, pas les mesures. Le bloc `with` assure la fermeture du fichier.

## Partie II — Analyse « vague par vague »

Un PND est un **instant** de traversée du niveau moyen. Dans les données, on dispose non de cet instant exact, mais de deux échantillons qui l'encadrent. Il faudra préciser lequel des deux on mémorise.

### Q5

> [!INDICATION]
> Suivre la courbe de gauche à droite. Une rencontre avec le niveau moyen ne compte pas nécessairement : regarder le sens de traversée.

> [!INDICATION]
> Pour une hauteur, repérer les deux intervalles sur lesquels la définition demande les extrêmes. Pour une période, lire des abscisses, pas des ordonnées.

#### Solution

On trace ou repère l'horizontale $m=2$. Ses franchissements du haut vers le bas fournissent successivement $Z_1,Z_2,\ldots$. En posant $Z_0=0$, on peut préparer sur chaque intervalle $[Z_i,Z_{i+1}]$ deux lectures : la plus grande ordonnée $C_i$ et la plus petite ordonnée $B_i$.

| Valeur | Lecture |
|---|---|
| $H_1$ | Crête du tronçon initial moins creux du tronçon suivant : $C_0-B_1$. |
| $H_2$ | Crête avant $Z_2$ moins creux après $Z_2$ : $C_1-B_2$. |
| $H_3$ | Crête avant $Z_3$ moins creux après $Z_3$ : $C_2-B_3$. |
| $T_1$ | Écart horizontal $Z_2-Z_1$. |
| $T_2$ | Écart horizontal $Z_3-Z_2$. |

Le niveau moyen sert à sélectionner les passages ; sa valeur seule ne fixe ni l'amplitude ni la durée des oscillations. **Sans le tracé gradué de la figure 2, on ne peut pas chiffrer ces différences.**

### Q6

> [!INDICATION]
> Chaque mesure a le même poids dans la moyenne arithmétique. Quel est le dénominateur de cette moyenne ?

#### Solution

Pour $n$ niveaux $y_0,\ldots,y_{n-1}$, la valeur demandée est :

$$\bar y=\frac{1}{n}\sum_{i=0}^{n-1}y_i$$

```python
def moyenne(liste_niveaux):
    return sum(liste_niveaux) / len(liste_niveaux)
```

La division est permise puisque la liste est non vide. Le calcul de la somme parcourt toute la liste : ce coût linéaire interviendra en Q9 et Q17.

### Q7

> [!INDICATION]
> Relier deux points mesurés par un segment. Quelle aire obtient-on en multipliant la largeur de l'intervalle par la moyenne des deux ordonnées ?

> [!INDICATION]
> Placer sur un axe les instants de la première et de la dernière mesure. Il faut distinguer le nombre de mesures du nombre d'intervalles entre elles.

#### Solution

Le pas de temps est l'inverse de la fréquence, soit $h=0{,}5\,\mathrm{s}$. L'intégrale de l'interpolée linéaire entre la première et la dernière mesure est la somme des aires **algébriques** des trapèzes :

$$A=\sum_{i=0}^{n-2}\frac{h}{2}(y_i+y_{i+1})$$

Il y a $n-1$ termes. Si la première mesure est à zéro, les 2 400 mesures de Q1 couvrent ainsi 2 399 intervalles, jusqu'à $1\,199{,}5\,\mathrm{s}$. L'énoncé ne fournit pas la valeur à $1\,200\,\mathrm{s}$. Pour estimer l'intégrale sur la fenêtre **entière**, on peut maintenir le dernier niveau jusqu'à la fin : le dernier trapèze a alors ses deux ordonnées égales. C'est une convention d'approximation, et non une mesure supplémentaire.

```python
def integrale_precise(liste_niveaux):
    h = 0.5
    n = len(liste_niveaux)
    aire = 0.0
    for i in range(n - 1):
        aire += h * (liste_niveaux[i] + liste_niveaux[i + 1]) / 2
    reste = 20 * 60 - (n - 1) * h
    return aire + reste * liste_niveaux[-1]

def moyenne_precise(liste_niveaux):
    return integrale_precise(liste_niveaux) / (20 * 60)
```

**Autre convention :** se limiter aux trapèzes mesurés revient à écrire `return aire`. On peut rapporter cette aire à $1\,200\,\mathrm{s}$ en négligeant la bande finale ; si l'on cherche la moyenne sur l'intervalle réellement couvert, son dénominateur est plutôt $(n-1)h$, pour $n\ge 2$.

> [!METHODE]
> Deux vérifications : l'intégrale d'un niveau est en mètres-secondes, la moyenne en mètres ; avec le prolongement choisi, une entrée constante de niveau $c$ donne exactement la moyenne $c$.

### Q8

> [!INDICATION]
> Examiner les couples de voisins dans l'ordre chronologique. Le changement de côté doit se faire dans le sens demandé.

#### Solution

La moyenne se calcule une seule fois. L'hypothèse d'absence de mesure égale à la moyenne permet des comparaisons strictes. On s'arrête à l'avant-dernier indice pour pouvoir lire le voisin de droite :

```python
def ind_premier_pzd(liste_niveaux):
    m = moyenne(liste_niveaux)
    for i in range(len(liste_niveaux) - 1):
        if liste_niveaux[i] > m > liste_niveaux[i + 1]:
            return i
    return -1
```

Par exemple, sur la liste de Q11 de moyenne nulle, le premier couple est `(1, -1)` : la fonction renvoie l'indice `0`. Le `return -1` est placé **après** la boucle, faute de quoi un seul échec suffirait à interrompre la recherche.

### Q9

> [!INDICATION]
> Dans quel sens parcourir les couples pour que le premier succès rencontré soit celui à renvoyer ?

> [!INDICATION]
> Séparer le coût de la recherche du coût d'obtention de la valeur à laquelle on compare les niveaux.

#### Solution

Le dernier couple possible commence à l'indice $n-2$. On teste les indices décroissants jusqu'à zéro inclus, sans construire de copie renversée de la liste.

```python
def ind_dernier_pzd(liste_niveaux, m=None):
    if m is None:
        m = moyenne(liste_niveaux)
    for i in range(len(liste_niveaux) - 2, -1, -1):
        if liste_niveaux[i] > m > liste_niveaux[i + 1]:
            return i
    return -2
```

Si la moyenne a déjà été calculée pour cet horodate, on la transmet comme second argument. Lorsque le dernier couple convient, on effectue un seul test, d'où un **meilleur cas en $\Theta(1)$**. Dans le pire cas, on parcourt tous les couples, en $\Theta(n)$.

> [!PIEGE]
> Avec la liste seule et une moyenne recalculée à chaque appel de la fonction, le meilleur cas de la **fonction complète** est linéaire. Changer le sens du parcours accélère la recherche, pas le calcul préalable de la moyenne.

### Q10

> [!INDICATION]
> Reporter le test de franchissement dans l'algorithme 1, puis vérifier la signification du mot « succédant » avant de choisir l'indice à ajouter.

#### Solution

Dans le test de Q8, `i` désigne le point **au-dessus** du niveau moyen. Le point immédiatement après la traversée est au-dessous et porte l'indice `i + 1`. Les deux lignes complétées donnent la fonction suivante :

```python
def construction_successeurs(liste_niveaux):
    n = len(liste_niveaux)
    successeurs = []
    m = moyenne(liste_niveaux)
    for i in range(n - 1):
        if liste_niveaux[i] > m > liste_niveaux[i + 1]:
            successeurs.append(i + 1)
    return successeurs
```

La liste est déjà en ordre chronologique, puisque les indices sont visités dans l'ordre croissant. Aucune sentinelle n'y est ajoutée : sans passage, la liste est vide.

### Q11

> [!INDICATION]
> Écrire, pour l'exemple fourni, les indices de début de deux vagues successives. À laquelle doit appartenir l'échantillon qui commence la seconde ?

#### Solution

Deux successeurs consécutifs $a$ et $b$ délimitent une vague. On garde les indices $k$ tels que $a\le k<b$, exactement la convention d'une tranche Python. Commencer au premier successeur et ne construire une tranche que si la borne suivante existe élimine les deux tronçons incomplets.

```python
def decompose_vagues(liste_niveaux):
    s = construction_successeurs(liste_niveaux)
    vagues = []
    for j in range(len(s) - 1):
        debut = s[j]
        fin = s[j + 1]
        vagues.append(liste_niveaux[debut:fin])
    return vagues
```

Dans l'exemple, les passages sont situés entre les indices 0 et 1, 3 et 4, puis 7 et 8 :

| Tranche | Niveaux de la vague |
|---|---|
| `liste_niveaux[1:4]` | `[-1, -2, 2]` |
| `liste_niveaux[4:8]` | `[-2, -1, 6, 4]` |

Il n'y a pas de tranche commençant en 8 : on ne connaît pas le début de la vague suivante. Avec zéro ou un seul successeur, la boucle n'effectue aucune itération et la fonction renvoie `[]`.

### Q12

> [!INDICATION]
> Pour la durée, calculer le temps qui sépare deux *débuts* successifs. Pour la hauteur, préciser sur quel intervalle on prend chacun des deux extrêmes.

#### Solution

**Lecture par blocs de Q11.** Le bloc `vague` contient les niveaux d'une vague complète. Son étendue verticale est `max(vague) - min(vague)`, en mètres. S'il est délimité par les successeurs $a$ et $b$, sa longueur est $b-a$. En datant les PND par leurs successeurs, l'estimation de la période est donc :

$$T=\frac{b-a}{f}$$

```python
def proprietes(liste_niveaux):
    resultat = []
    for vague in decompose_vagues(liste_niveaux):
        hauteur = max(vague) - min(vague)
        periode = len(vague) / 2
        resultat.append([hauteur, periode])
    return resultat
```

Vérification sur Q11 : le premier bloc a pour extrêmes $2$ et $-2$, et pour longueur 3. Il fournit `[4, 1.5]`. Le second fournit `[8, 2.0]`.

**Lecture avec la crête précédant le PND.** La formule de la partie continue, utilisée en Q5, n'est pas en général égale à l'étendue d'un bloc : le creux est dans le bloc qui *commence* au PND, mais la crête est dans le tronçon qui le *précède*. Pour conserver cette définition, il faut reprendre les niveaux initiaux, puisque la crête intervenant dans $H_1$ peut avoir disparu de la décomposition de Q11 :

```python
def proprietes_pnd(liste_niveaux):
    s = construction_successeurs(liste_niveaux)
    resultat = []
    precedent = 0
    for j in range(len(s) - 1):
        a, b = s[j], s[j + 1]
        crete = max(liste_niveaux[precedent:a])
        creux = min(liste_niveaux[a:b])
        resultat.append([crete - creux, (b - a) / 2])
        precedent = a
    return resultat
```

Dans l'exemple, cette seconde convention prend d'abord la crête $1$, puis la crête $2$ ; les creux correspondants valent tous deux $-2$. Elle fournit `[[3, 1.5], [4, 2.0]]`. Les périodes sont les mêmes dans les deux interprétations.

> [!PIEGE]
> Entre le premier et le dernier point *affichés dans le bloc*, il n'y a que `len(vague) - 1` pas. Mais le prochain début de vague est encore un pas plus loin : c'est bien `len(vague)` qu'il faut utiliser pour la période.

## Partie III — Contrôle des données

Les couples `[hauteur, période]` permettent de classer les vagues par hauteur sans perdre la période associée. C'est essentiel pour calculer une moyenne des périodes des **plus hautes vagues**, et non une moyenne des plus longues périodes.

### Q13

> [!INDICATION]
> Dans quelle colonne des propriétés se trouve le maximum recherché ? A-t-on besoin de trier pour l'obtenir ?

#### Solution

Il suffit d'extraire la hauteur de chaque couple et d'en prendre le maximum. Le code suivant utilise la convention par bloc de Q12 ; le même traitement convient avec `proprietes_pnd` si l'autre convention est retenue.

```python
def hauteur_max(liste_niveaux):
    p = proprietes(liste_niveaux)
    if not p:
        raise ValueError("aucune vague complète")
    return max(h for h, t in p)
```

Il n'est pas correct de calculer `max(liste_niveaux) - min(liste_niveaux)` : les deux niveaux pourraient appartenir à deux vagues différentes, voire à des tronçons exclus. Sur l'exemple et avec `proprietes`, le maximum cherché est **8 m**.

### Q14

> [!INDICATION]
> Observer les tests sur `i` et `j` dans l'annexe : la borne droite peut-elle être lue ? Observer aussi le type des valeurs comparées au pivot.

#### Solution

Les indices `g` et `d` sont inclus. Pour trier toutes les données, on démarre donc ainsi :

```python
if liste:
    triRapide(liste, 0, len(liste) - 1)
```

Le test protège le cas vide. Dans la ligne 2 de l'algorithme, on choisit une clé de hauteur présente dans la zone à trier, par exemple celle du couple central :

```python
pivot = liste[(g + d) // 2][0]
```

Le pivot n'est **ni l'indice central ni le couple complet**. Les lignes 6 et 8 de l'annexe comparent `liste[i][0]` et `liste[j][0]` à cette valeur numérique.

### Q15

> [!INDICATION]
> Compter les indices de `g` à `d`, tous deux inclus. À quel endroit placer le test pour qu'il soit effectué même au tout premier appel ?

#### Solution

La taille à comparer au seuil est $d-g+1$. Le test se place à l'entrée de `triRapide`, avant toute lecture de pivot :

```python
    if d - g + 1 <= 15:
        triInsertion(liste, g, d)
        return
```

Pour une grande zone, le tri rapide poursuit son partitionnement habituel. Dès qu'un appel porte sur quinze éléments ou moins, le tri par insertion trie **cette zone seulement**, puis `return` termine l'appel. Il n'y a rien à modifier dans les deux appels récursifs de l'annexe.

> [!PIEGE]
> Le test `d - g <= 15` inclurait des zones de seize éléments. Pour contrôler le décompte, essayer mentalement le cas `g == d` : la taille doit être un.

### Q16

> [!INDICATION]
> Supposer la partie gauche déjà triée. Sauvegarder l'élément à insérer avant de décaler les éléments qui lui font obstacle.

> [!INDICATION]
> La clé de comparaison est une hauteur, mais l'affectation doit déplacer aussi la période. Vérifier également la borne gauche avant de lire une case.

#### Solution

Avant l'itération d'indice `i`, la zone de `g` à `i - 1` est triée. On sauvegarde `liste[i]` dans `tmp`. En remontant vers la gauche, on décale d'une case vers la droite les couples dont la hauteur est supérieure à celle de `tmp` :

```python
def triInsertion(liste, g, d):
    for i in range(g + 1, d + 1):
        j = i - 1
        tmp = liste[i]
        while j >= g and liste[j][0] > tmp[0]:
            liste[j + 1] = liste[j]
            j -= 1
        liste[j + 1] = tmp
```

À l'arrêt du `while`, soit `j` est passé à gauche de la zone, soit sa clé est inférieure ou égale à celle de `tmp`. La place d'insertion est donc `j + 1`. La zone triée va désormais de `g` à `i` : c'est l'invariant qui justifie le résultat final jusqu'à `d` inclus.

> [!METHODE]
> Distinguer la **clé** de l'**enregistrement** : on compare `liste[j][0]`, mais on déplace `liste[j]`. Le test strict `>` évite de renverser l'ordre des couples de même hauteur lors d'une insertion.

### Q17

> [!INDICATION]
> Pour chaque appel de fonction dans la boucle de l'annexe, se demander si son argument change entre deux itérations et combien coûte un appel.

#### Solution

L'expression `moyenne(liste_hauteurs)` relit les $n$ hauteurs. Or elle est évaluée pour chaque hauteur alors que la liste ne change pas. Le coût des seuls recalculs de moyenne est donc quadratique. On conserve sa valeur dans une variable avant la boucle, sans modifier la formule de $S$ :

```python
def skewness(liste_hauteurs):
    n = len(liste_hauteurs)
    mu = moyenne(liste_hauteurs)
    et3 = ecartType(liste_hauteurs) ** 3
    s = 0.0
    for h in liste_hauteurs:
        s += (h - mu) ** 3
    return n * s / ((n - 1) * (n - 2) * et3)
```

La moyenne et l'écart type sont maintenant évalués une fois chacun. S'ils sont calculés en temps linéaire, le coût total est **$\Theta(n)$ au lieu de $\Theta(n^2)$**. Outre la condition $n\ge 3$, la normalisation de $S$ suppose un écart type non nul.

### Q18

> [!INDICATION]
> Ce qui change entre les deux sommes est-il le nombre de termes ou seulement le travail effectué pour un terme ?

#### Solution

Dans les deux cas, on calcule des écarts à une moyenne fixée. Le cube d'un écart demande un nombre constant de multiplications, et sa puissance quatrième aussi. Le passage de $S$ à $K$ ne demande pas de parcourir un ensemble de paires ou de quadruplets de hauteurs : il y a toujours **un terme par hauteur**.

La normalisation finale ne dépend que de quelques scalaires. À moyenne et écart type calculés une seule fois en temps linéaire, **les deux fonctions sont en $\Theta(n)$**. La différence porte sur la formule et ses conditions d'emploi, notamment $n\ge 4$ pour $K$, pas sur le type de complexité.

## Partie IV — Base de données relationnelle

La table `Bouee` porte les informations de site ; la table `Tempete` porte les événements. Leur attribut de liaison est `idBouee`. Aucune des trois demandes ne met en jeu les dates des campagnes.

### Q19

> [!INDICATION]
> Pour chaque requête, déterminer ce que représente une ligne de résultat : une bouée choisie selon un critère, ou un ensemble d'événements regroupés par site ?

> [!INDICATION]
> Pour « aucune tempête », raisonner sur l'existence d'une ligne correspondante. Pour « chaque site », se demander ce que doit devenir un site sans tempête.

#### Solution

**1. Bouées de Méditerranée.** La sélection et les deux attributs demandés appartiennent à la même table. Il faut reprendre le libellé stocké, sans accents dans l'exemple de la base.

```sql
SELECT idBouee, nomSite
FROM Bouee
WHERE localisation = 'Mediterranee';
```

**2. Identifiants des bouées sans tempête.** On part de toutes les bouées. Pour la bouée courante `b`, la sous-requête cherche une tempête sur **cette** bouée. `NOT EXISTS` retient `b` si la recherche ne fournit aucune ligne.

```sql
SELECT b.idBouee
FROM Bouee AS b
WHERE NOT EXISTS (
    SELECT 1
    FROM Tempete AS t
    WHERE t.idBouee = b.idBouee
);
```

**3. Maximum de tempête par site.** On rattache les événements aux noms de sites, puis on maximise `Hmax` dans chaque groupe. Si plusieurs bouées ont le même site, leurs observations contribuent au même maximum.

```sql
SELECT b.nomSite, MAX(t.Hmax) AS HmaxSite
FROM Bouee AS b
LEFT JOIN Tempete AS t ON t.idBouee = b.idBouee
GROUP BY b.nomSite;
```

`LEFT JOIN` garde tous les sites de `Bouee`. Pour un site sans hauteur enregistrée, le résultat est `NULL`, et non zéro. Avec `JOIN` à la place de `LEFT JOIN`, on obtient les maxima des seuls sites où une tempête est enregistrée.

## Partie V — Analyse « spectrale »

La formule d'entrelacement est fournie : il n'est pas nécessaire de la redémontrer. La difficulté est de calculer chaque demi-transformée une seule fois et de placer ses contributions aux bons indices. Ici, la longueur $N$ est supposée puissance de deux.

### Q20

> [!INDICATION]
> Représenter deux niveaux de l'arbre des appels. Quand on descend d'un niveau, que devient la somme des tailles des sous-problèmes ?

#### Solution

Chaque appel résout deux problèmes de taille $N/2$, puis combine les résultats en $\Theta(N)$ opérations : $C(N)=2C(N/2)+\Theta(N)$. La somme des tailles reste $N$ à chacun des $\log_2 N$ niveaux de combinaison, d'où :

$$\boxed{C(N)=\Theta(N\log N)}$$

> [!METHODE]
> On peut retrouver ce coût sans théorème de récurrence : au niveau de profondeur $r$, il y a $2^r$ appels de taille $N/2^r$. Les $N$ feuilles de taille un n'ajoutent qu'un coût linéaire.

### Q21

> [!INDICATION]
> Commencer par la TFD d'une donnée unique. Pour l'appel général, extraire les échantillons d'indices pairs et impairs avant d'entrer dans la boucle de combinaison.

> [!INDICATION]
> Une valeur de l'indice de fréquence donne deux coefficients de sortie. Lesquels ont en commun le même produit par la puissance de la racine de l'unité ?

#### Solution

Une liste d'un élément est sa propre TFD. Pour une taille supérieure, `x[::2]` extrait les indices pairs et `x[1::2]` les indices impairs. Leurs TFD `p` et `imp` ont chacune `n // 2` coefficients. L'exponentielle est complexe, avec le signe négatif de la TFD définie par le sujet :

```python
from cmath import exp
from math import pi

def fft(x):
    n = len(x)
    if n == 1:
        return [x[0]]

    p = fft(x[::2])
    imp = fft(x[1::2])
    m = n // 2
    w = exp(-2j * pi / n)
    wk = 1
    X = [0j] * n
    for k in range(m):
        terme = wk * imp[k]
        X[k] = p[k] + terme
        X[k + m] = p[k] - terme
        wk *= w
    return X
```

Au début de l'itération $k$, `wk` vaut $w^k$. Le même `terme` sert pour la somme en case `k` et la différence en case `k + m`. La mise à jour de `wk` prépare l'itération suivante en une multiplication. Les extractions par tranches et la combinaison coûtent ainsi un temps linéaire à l'échelle de chaque appel, conformément à Q20.

> [!METHODE]
> Tester l'ordre des sorties sur deux entrées $a,b$ : les deux demi-transformées sont des singletons et le résultat doit être `[a + b, a - b]`. On détecte ainsi une inversion des signes ou une mauvaise borne de boucle.

## Bilan

- **Compter avant de programmer.** Les caractères par ligne déterminent le volume ; les intervalles entre mesures déterminent les poids des trapèzes. Dans les deux cas, une unité ou une borne mal choisie change le résultat.
- **Donner un sens aux indices.** Distinguer l'indice avant un PND, son successeur et le successeur du PND suivant suffit à retrouver les tranches et les périodes sans mémoriser de décalage arbitraire.
- **Suivre les données qui doivent rester associées.** Le tri déplace des couples entiers. En SQL, la jointure rattache de même une hauteur de tempête au bon site avant l'agrégation.
- **Compter les recalculs.** Sortir une moyenne constante d'une boucle transforme un traitement quadratique en traitement linéaire. Dans la TFD, calculer séparément puis réutiliser les deux demi-transformées conduit au coût en $\Theta(N\log N)$.
