# Mines-Ponts MPI — Informatique 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/86f848714c5825b9abf47f288109046d5125b312#diff-62ed758109d18092bdb9ade9f5f0676bb70ec011a77387eb026055d274557495) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cb4fc3aa376589d65f13a0861524c36c4a905d8a#diff-62ed758109d18092bdb9ade9f5f0676bb70ec011a77387eb026055d274557495) |

## Présentation du sujet

L’épreuve dure 3 heures et comporte 34 questions en quatre parties indépendantes : arbre binaire de recherche (Q1–Q11), gestion de la mémoire par marquage et balayage (Q12–Q18), skip list (Q19–Q29) et analyse syntaxique (Q30–Q34). Les clefs sont des chaînes C et les valeurs des `int`. Les programmes ci-dessous utilisent les types et les en-têtes admis par le sujet. Les assertions sont supposées actives pour arrêter le programme en cas d’échec d’une allocation.

## Partie I — Implémentation par un arbre binaire de recherche

### Q1
#### Solution

Une chaîne C est une suite contiguë de `char` terminée par le caractère nul `'\0'`. Le champ `clef` contient l’adresse du premier caractère. Le tableau représentant `"arbre"` contient `a`, `r`, `b`, `r`, `e`, puis `'\0'` : **6 octets**, sans compter le pointeur.

### Q2
#### Solution

On décompose $97$ en $64+32+1$. Sur huit bits, la représentation est **`01100001`**. Les deux groupes `0110` et `0001` donnent en hexadécimal **`0x61`**.

### Q3
#### Solution

```c
char* copie_chaine(char* chaine) {
    assert(chaine != NULL);
    size_t taille = strlen(chaine) + 1;
    char* copie = malloc(taille);
    assert(copie != NULL);
    strcpy(copie, chaine);
    return copie;
}
```

`strcpy` copie également le caractère nul, pour lequel l’octet supplémentaire est réservé.

### Q4
#### Solution

```c
abrNoeud* abr_creer_noeud(char* clef, int valeur,
                          abrNoeud* fils_gauche, abrNoeud* fils_droit) {
    assert(clef != NULL);
    abrNoeud* n = malloc(sizeof *n);
    assert(n != NULL);
    n->clef = copie_chaine(clef);
    n->valeur = valeur;
    n->fils_gauche = fils_gauche;
    n->fils_droit = fils_droit;
    return n;
}
```

Le nouveau nœud possède sa propre clef ; seuls les pointeurs vers les sous-arbres sont recopiés.

### Q5
#### Solution

```c
int hauteur(abrNoeud* n) {
    if (n == NULL) return -1;
    int g = hauteur(n->fils_gauche);
    int d = hauteur(n->fils_droit);
    if (g > d) return 1 + g;
    return 1 + d;
}

int abr_equilibre(abrNoeud* noeud) {
    assert(noeud != NULL);
    return hauteur(noeud->fils_gauche) - hauteur(noeud->fils_droit);
}
```

La valeur d’équilibre est définie pour un nœud, d’où la précondition de la seconde fonction.

### Q6
#### Solution

Les deux calculs de hauteur visitent ensemble tous les descendants de la racine, chacun une fois : **temps $\Theta(N)$**. En ajoutant à chaque nœud sa hauteur, calculée à sa création à partir des hauteurs de ses deux fils, on obtient la valeur d’équilibre en **$\Theta(1)$**. Il faut maintenir cette information pour tout nœud nouvellement construit ou réorganisé.

### Q7
#### Solution

Soit $m_h$ la taille minimale à hauteur $h$. On a $m_{-1}=0$ et $m_0=1$. La suite est strictement croissante, car tout arbre équilibré non vide contient, outre sa racine, un sous-arbre équilibré de hauteur immédiatement inférieure.

Pour $h\geq 1$, un fils a hauteur $h-1$ et l’autre a au moins hauteur $h-2$. Le minimum est donc atteint en prenant deux sous-arbres minimaux de hauteurs respectives $h-1$ et $h-2$. On obtient

$$m_h=1+m_{h-1}+m_{h-2}.$$

La suite $m_h+1$ vérifie la récurrence de Fibonacci. Avec $F_0=0$ et $F_1=1$, les conditions initiales donnent **$m_h=F_{h+3}-1$**.

Posons $\varphi=(1+\sqrt{5})/2$ et $\psi=(1-\sqrt{5})/2$. La suite de terme $(\varphi^j-\psi^j)/\sqrt{5}$ vérifie la récurrence et les conditions initiales de $F_j$. Comme $|\psi|<1<\varphi$, on obtient, lorsque $h$ tend vers l’infini,

$$\boxed{m_h\sim\frac{\varphi^{h+3}}{\sqrt{5}}}$$

### Q8
#### Solution

On a $m_h+1\geq\varphi^{h+1}$ : c’est vrai aux rangs $-1$ et $0$, et la récurrence de Fibonacci conserve cette inégalité puisque $\varphi^2=\varphi+1$. Or $N\geq m_h$. On en déduit la borne :

$$\boxed{h\leq\log_{\varphi}(N+1)-1}$$

La hauteur est donc **$O(\log(N+1))$** pour $N\geq 1$.

### Q9
#### Solution

```c
int abr_rechercher(abrNoeud* noeud, char* clef) {
    assert(noeud != NULL && clef != NULL);
    int c = strcmp(clef, noeud->clef);
    if (c == 0) return noeud->valeur;
    if (c < 0) return abr_rechercher(noeud->fils_gauche, clef);
    return abr_rechercher(noeud->fils_droit, clef);
}
```

Le signe de `c` désigne l’unique sous-arbre susceptible de contenir la clef. Sa présence est garantie.

### Q10
#### Solution

La recherche effectue au plus $h+1$ comparaisons, soit **$O(\log(N+1))$ comparaisons** sur un arbre équilibré. Cet ordre est atteint en cherchant une feuille de profondeur $h$, car $N\leq 2^{h+1}-1$. Si l’on compte les caractères et si la clef cherchée est de longueur $L$, le temps est majoré par $O((L+1)\log(N+1))$.

### Q11
#### Solution

**L’équilibre garantit une hauteur logarithmique indépendamment de l’ordre des insertions.** La recherche et la descente vers un emplacement d’insertion ou de suppression restent logarithmiques en nombre de comparaisons. Sans équilibrage, des clefs insérées dans l’ordre peuvent former une chaîne de $N$ nœuds.

## Partie II — Ajout d’un ramasse miettes

### Q12
#### Solution

On marque $a_0$, $b_1$ et tous leurs descendants en suivant les flèches de la figure 1. On atteint notamment $a_3$ par $a_2$.

- **marqués** : $a_0,a_1,a_2,a_3,b_1,b_2,b_3$ ;
- **libérés** : $b_0,b_4,c_0,c_2$.

Pour $R$ nœuds distincts atteignables et $A$ nœuds alloués, le **marquage coûte $\Theta(1+R)$** avec un nombre borné de racines, et le **balayage coûte $\Theta(1+A)$**. On suppose les opérations de libération élémentaires à coût constant.

### Q13
#### Solution

```c
rmListeMemoire* rm_inserer_tete(abrNoeud* element, rmListeMemoire* liste) {
    assert(element != NULL);
    rmListeMemoire* m = malloc(sizeof *m);
    assert(m != NULL);
    m->element = element;
    m->suivant = liste;
    return m;
}
```

L’ancienne liste n’est pas modifiée ; l’insertion prend un **temps constant**.

### Q14
#### Solution

```c
RM* rm_creer_rm(void) {
    RM* r = malloc(sizeof *r);
    assert(r != NULL);
    for (int i = 0; i < MAX_NB_ARBRES; i = i + 1)
        r->arbres[i] = NULL;
    r->nb_elements = 0;
    r->premierElement = NULL;
    return r;
}
```

### Q15
#### Solution

```c
void rm_marquer_elements_accessibles(abrNoeud* element) {
    if (element == NULL || element->marque) return;
    element->marque = true;
    rm_marquer_elements_accessibles(element->fils_gauche);
    rm_marquer_elements_accessibles(element->fils_droit);
}
```

La marque, initialement fausse pour tout nœud, évite de retraiter un sous-arbre partagé.

### Q16
#### Solution

La partie A se trouve dans la branche `!objet->element->marque` : **il faut libérer le nœud non marqué**, contrairement au mot « marqué » dans la question.

```c
free(a_detruire->element->clef);
free(a_detruire->element);
free(a_detruire);
```

La clef appartient au nœud. On ne libère pas ses fils récursivement : ils peuvent être partagés et ont chacun leur propre entrée dans la liste.

### Q17
#### Solution

**Après un balayage correct**, la liste contient exactement les nœuds qui étaient marqués, donc ceux qui sont encore accessibles ; toutes leurs marques ont été remises à `false`. **Dans le code imprimé**, `objets_conserves` reste à `NULL` : la liste désignée par `premierElement` est en réalité vide, même s’il y a des survivants.

### Q18
#### Solution

La partie B démarque le nœud et avance le curseur, mais ne chaîne jamais le maillon conservé à `objets_conserves`. Cette variable vaut donc encore `NULL` lors de l’affectation finale à `premierElement` : **la liste des nœuds alloués est perdue**. Les maillons des survivants deviennent inatteignables et ces nœuds ne pourront plus être libérés par les collectes suivantes.

Pour corriger, on insère le maillon en tête de `objets_conserves`, en sauvegardant la suite avant de réutiliser le champ `suivant` :

```c
rmListeMemoire* a_garder = objet;
objet = a_garder->suivant;
a_garder->element->marque = false;
a_garder->suivant = objets_conserves;
objets_conserves = a_garder;
```

L’ordre des maillons survivants est inversé, ce qui est sans incidence sur le registre des allocations.

## Partie III — Implémentation par l’utilisation d’un algorithme probabiliste

**3.1. Principe des skip lists.** Le niveau 0 contient toutes les clefs ; un nœud d’un niveau supérieur appartient aussi à tous les niveaux inférieurs.

**3.2. Implémentation.** Les indices de la sentinelle vont de 0 à `MAX_NIVEAU` inclus.

### Q19
#### Solution

```c
int sl_rechercher(slListe* liste, char* clef) {
    assert(liste != NULL && liste->sentinelle != NULL && clef != NULL);
    slNoeud* courant = liste->sentinelle;
    for (int i = liste->niveau_actuel; i >= 0; i = i - 1) {
        slNoeud* s = courant->suivant_par_niveau[i];
        while (s != NULL && strcmp(s->clef, clef) < 0) {
            courant = s;
            s = courant->suivant_par_niveau[i];
        }
    }
    slNoeud* candidat = courant->suivant_par_niveau[0];
    if (candidat != NULL && strcmp(candidat->clef, clef) == 0)
        return candidat->valeur;
    return -1;
}
```

On ne franchit que des clefs strictement inférieures à la cible. Le successeur final est donc le seul candidat à tester.

### Q20
#### Solution

La fonction renvoie un niveau $H$ compris entre $0$ et $M$, où $M$ désigne `MAX_NIVEAU`.

Avec des parités indépendantes et équiprobables, atteindre le niveau $k$ exige $k$ tirages impairs successifs. Donc $\Pr(H\geq k)=2^{-k}$ pour $0\leq k\leq M$. On en déduit la loi exacte.

$$\Pr(H=k)=
\begin{cases}
2^{-(k+1)} & \text{si }0\leq k<M,\\
2^{-M} & \text{si }k=M.
\end{cases}$$

C’est une **loi géométrique du nombre de succès avant le premier échec, plafonnée en $M$**. La seule spécification de l’intervalle des résultats de `rand()` ne garantit pas l’équité ni l’indépendance des parités.

### Q21
#### Solution

```c
assert(nouveau_noeud != NULL);
for (int i = liste->niveau_actuel; i >= 0; i = i - 1) {
    slNoeud* s = courant->suivant_par_niveau[i];
    while (s != NULL && strcmp(s->clef, clef) < 0) {
        courant = s;
        s = courant->suivant_par_niveau[i];
    }
    noeuds_a_mettre_a_jour[i] = courant;
}
```

Pour une clef nouvelle, chaque case mémorise son prédécesseur au niveau considéré, éventuellement la sentinelle.

### Q22
#### Solution

```c
for (int i = liste->niveau_actuel + 1; i <= niveau; i = i + 1)
    noeuds_a_mettre_a_jour[i] = liste->sentinelle;
liste->niveau_actuel = niveau;
```

Dans les niveaux nouvellement ouverts, le seul prédécesseur possible est la sentinelle.

### Q23
#### Solution

```c
for (int i = 0; i <= niveau; i = i + 1) {
    slNoeud* pred = noeuds_a_mettre_a_jour[i];
    nouveau_noeud->suivant_par_niveau[i] = pred->suivant_par_niveau[i];
    pred->suivant_par_niveau[i] = nouveau_noeud;
}
```

Les fragments Q21–Q23 réalisent l’insertion demandée. Le sujet ne spécifie pas le traitement des doublons : en cas d’égalité, ce code insère avant l’ancienne occurrence. Pour imposer l’unicité des clefs lors d’une réaffectation, on rechercherait d’abord le prédécesseur, on modifierait la valeur en cas d’égalité et on n’allouerait un nœud qu’en cas d’absence.

### Q24
#### Solution

**Las Vegas.** Quels que soient les niveaux tirés, le niveau 0 reste une liste triée complète et la recherche est correcte. L’aléa influence le coût des opérations, pas l’exactitude du résultat.

### Q25
#### Solution

Il y a $\Theta(\log(n+1))$ niveaux lorsque la division par deux se poursuit jusqu’à un sommet d’effectif constant. Entre deux repères consécutifs d’un niveau supérieur, il n’y a qu’un repère intermédiaire au niveau immédiatement inférieur. On effectue donc un nombre borné de comparaisons par niveau. **Le temps de recherche est $\Theta(\log(n+1))$ dans le pire cas**, à coût unitaire de comparaison.

### Q26
#### Solution

Un élément est au niveau $k$ s’il a reçu les $k$ promotions successives, de probabilité $2^{-k}$. En sommant les indicatrices de présence des $n$ éléments, sans compter la sentinelle, on obtient :

$$\boxed{\mathbb E[N_k]=n\,2^{-k}}$$

Cette formule vaut pour tout niveau autorisé, y compris $k=0$.

### Q27
#### Solution

Soit $H_n$ le plus grand indice présent parmi $n\geq 1$ éléments. Avec des tirages indépendants entre éléments, pour $1\leq k\leq M$ :

$$\Pr(H_n<k)=(1-2^{-k})^n.$$

En sommant les probabilités d’atteindre chaque étage, on obtient la formule exacte :

$$\boxed{\mathbb E[H_n]=\sum_{k=1}^{M}\left[1-(1-2^{-k})^n\right]}$$

Sans plafond, on somme sur tous les entiers $k\geq1$. Posons $m=\lfloor\log_2 n\rfloor$.

Pour $1\leq k\leq m$, l’inégalité $1-x\leq e^{-x}$ majore le déficit du terme par rapport à 1 par $\exp(-2^{m-k})$. La somme des déficits est bornée par une série géométrique, car $2^j\geq j+1$ pour tout entier $j\geq0$.

Au-delà de $m$, on majore la probabilité d’atteindre l’étage $k$ par la somme des probabilités individuelles, soit $n2^{-k}$. Leur somme sur ces étages vaut $n2^{-m}<2$.

Ainsi, **$\mathbb E[H_n]=\log_2 n+O(1)$** sans plafond ou si $M\geq m$. En revanche, pour $M$ fixé et $n$ tendant vers l’infini, l’espérance tend vers $M$.

### Q28
#### Solution

Fixons une cible indépendante des tirages, précédée de $r$ clefs strictement plus petites au niveau 0. Notons $X_k$ le nombre de déplacements horizontaux de Q19 au niveau $k$, nul si celui-ci est absent. Supposons d’abord les promotions possibles au-delà de cet étage.

Fixons la liste des $b$ prédécesseurs présents en $k$. À rebours, on recule jusqu’au premier promu ou jusqu’à la sentinelle. Pour $1\leq j\leq b$, on fait au moins $j$ pas si et seulement si les $j$ derniers prédécesseurs ne sont pas promus. Par indépendance, le nombre moyen de pas pour cette liste vaut $\sum_{j=1}^{b}2^{-j}=1-2^{-b}$.

Or $2^{-b}$ est aussi la probabilité qu’aucun de ces prédécesseurs ne soit promu. En faisant la moyenne sur les listes possibles, on obtient donc 1 moins la probabilité qu’aucune des $r$ clefs n’atteigne le niveau $k+1$, soit

$$\boxed{\mathbb E[X_k]=1-(1-2^{-(k+1)})^r}.$$

Hors effet de bord, cela donne **un déplacement** en moyenne, ou **deux nœuds examinés** en comptant le premier promu dans le parcours à rebours. Le coût horizontal moyen est donc **$O(1)$ par niveau** sans plafond.

Au niveau maximal imposé $M$, on part de la sentinelle et on franchit tous les prédécesseurs présents. D’après Q26, $\mathbb E[X_M]=r2^{-M}$.

### Q29
#### Solution

Sans plafond, la recherche descend en moyenne $\Theta(\log(n+1))$ niveaux. Le nombre moyen de déplacements horizontaux à un niveau $k$ est majoré à la fois par 1 et par $\mathbb E[N_k]$. La somme des $\min(1,n2^{-k})$ est logarithmique : jusqu’à $\lfloor\log_2 n\rfloor$ chaque terme est au plus 1, puis la queue est géométrique. En comptant aussi les tests de fin de niveau et les descentes de Q19, on obtient à coût unitaire par comparaison

$$\boxed{\text{Temps moyen de recherche : }\Theta(\log(n+1))}$$

Ce résultat vaut dans le modèle théorique de Q27–Q28 ou avec un plafond assez haut, par exemple $M\geq\lceil\log_2 n\rceil$. Avec un plafond fixe trop bas, une recherche au-delà de la dernière clef parcourt tout le niveau $M$ s’il est non vide : le temps moyen peut alors être linéaire en $n$.

## Partie IV — Analyse syntaxique

### Q30
#### Solution

$$\boxed{C\longrightarrow L\mid LC}$$

Chaque production émet une lettre ; la première termine la clef, la seconde permet de la prolonger.

### Q31
#### Solution

Avec $D$ un nouveau non-terminal représentant une suite **non vide** de chiffres :

$$\boxed{V\longrightarrow 0\mid M\mid MD}$$

$$D\longrightarrow N\mid ND.$$

Le zéro isolé est autorisé ; pour tout autre entier, le premier chiffre appartient à $M$ et les suivants, s’il y en a, sont quelconques.

### Q32
#### Solution

**`{id:5,valeur:12,ok:0}` appartient au langage.** Dans l’arbre ci-dessous, `X(Y,Z)` désigne un sous-arbre de racine `X` ayant pour fils `Y` et `Z`, dans cet ordre.

```text
T
├─ '{'
├─ S
│  ├─ K
│  │  ├─ C(L(i),C(L(d)))
│  │  ├─ ':'
│  │  └─ V(M(5))
│  ├─ ','
│  └─ S
│     ├─ K
│     │  ├─ C(L(v),C(L(a),C(L(l),C(L(e),C(L(u),C(L(r)))))))
│     │  ├─ ':'
│     │  └─ V(M(1),D(N(2)))
│     ├─ ','
│     └─ S
│        └─ K
│           ├─ C(L(o),C(L(k)))
│           ├─ ':'
│           └─ V(0)
└─ '}'
```

**`{james:007}` n’appartient pas au langage** : la seule production de $V$ commençant par `0` termine immédiatement la valeur. Elle ne peut produire `007`.

### Q33
#### Solution

L’état initial est `I`, le seul état acceptant est `F`, et `P` est un puits. Voici la table ; tout caractère hors des colonnes indiquées mène également à `P`.

```text
État   {   a-z   :   0   1-9   ,   }
I      A   P     P   P   P     P   P
A      P   C     P   P   P     P   P
C      P   C     V   P   P     P   P
V      P   P     P   Z   D     P   P
Z      P   P     P   P   P     A   F
D      P   P     P   D   D     A   F
F      P   P     P   P   P     P   P
P      P   P     P   P   P     P   P
```

`A` exige une première lettre, `C` lit la suite de la clef, `V` exige un premier chiffre. `Z` termine nécessairement la valeur zéro ; `D` autorise la prolongation d’une valeur ayant commencé par un chiffre non nul. Après une virgule, un nouveau couple est obligatoire. L’automate est **déterministe, sans transition vide**, et n’accepte qu’à la fin de l’entrée.

### Q34
#### Solution

Après `I`, chaque état du tableau correspond à un caractère consommé.

```text
Mot             États successifs          Décision
{code:102}      I A C C C C V D D D F     accepté
{v:0}           I A C V Z F               accepté
{a:1,b:2}       I A C V D A C V D F       accepté
{james:007}     I A C C C C C V Z P P P   rejeté
```

Dans le dernier cas, **le deuxième `0` déclenche l’entrée dans `P`** ; l’état final de l’exécution est `P`.

## Bilan

L’ABR équilibré donne une garantie logarithmique dans le pire cas ; la skip list donne une garantie logarithmique en moyenne sous le modèle de promotions indépendantes sans plafond. Le ramasse-miettes sépare la découverte des nœuds vivants du parcours de toutes les allocations. Enfin, la distinction entre zéro isolé et entier commençant par un chiffre non nul se traduit aussi bien par les productions de $V$ que par les états `Z` et `D`.
