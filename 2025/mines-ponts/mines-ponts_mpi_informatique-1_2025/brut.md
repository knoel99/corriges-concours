# Mines-Ponts MPI — Informatique 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L’épreuve dure 3 heures et comporte 34 questions en quatre parties indépendantes : arbre binaire de recherche (Q1–Q11), gestion de la mémoire par marquage et balayage (Q12–Q18), skip list (Q19–Q29) et analyse syntaxique (Q30–Q34). Les clefs sont des chaînes C et les valeurs des `int`. Les programmes ci-dessous utilisent les types et les en-têtes admis par le sujet ; en cas d’échec d’une allocation, ils arrêtent le programme.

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
    if (copie == NULL) abort();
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
    if (n == NULL) abort();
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
static int hauteur(abrNoeud* n) {
    if (n == NULL) return -1;
    int g = hauteur(n->fils_gauche);
    int d = hauteur(n->fils_droit);
    return 1 + (g > d ? g : d);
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

Soit $m_h$ la taille minimale à hauteur $h$. On a $m_{-1}=0$ et $m_0=1$. Pour $h\geq 1$, un fils a hauteur $h-1$ et l’autre a au moins hauteur $h-2$. Le minimum est atteint en prenant deux sous-arbres minimaux de ces hauteurs. Ainsi :

$$m_h=1+m_{h-1}+m_{h-2}.$$

La suite $m_h+1$ vérifie la récurrence de Fibonacci. Avec $F_0=0$ et $F_1=1$, les conditions initiales donnent **$m_h=F_{h+3}-1$**. En notant $\varphi=(1+\sqrt{5})/2$, on obtient, lorsque $h$ tend vers l’infini :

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

La recherche effectue au plus $h+1$ comparaisons, soit **$O(\log(N+1))$ comparaisons** sur un arbre équilibré. Cet ordre est atteint dans le pire cas. Si l’on compte les caractères et si la clef cherchée est de longueur $L$, le temps est majoré par $O((L+1)\log(N+1))$.

### Q11
#### Solution

**L’équilibre garantit une hauteur logarithmique indépendamment de l’ordre des insertions.** La recherche et la descente vers un emplacement d’insertion ou de suppression restent logarithmiques en nombre de comparaisons. Sans équilibrage, des clefs insérées dans l’ordre peuvent former une chaîne de $N$ nœuds.

## Partie II — Ajout d’un ramasse miettes

### Q12
#### Solution

On marque $a_0$, $b_1$ et tous leurs descendants par les liens de fils, jamais leurs ancêtres du seul fait de cette parenté. Sous la lecture suggérée par la disposition de la figure 1, où les autres descendants de $a_0$ sont $a_1,a_2,a_3$ et ceux de $b_1$ sont $b_2,b_3$, on obtient :

- **marqués** : $a_0,a_1,a_2,a_3,b_1,b_2,b_3$ ;
- **libérés** : $b_0,b_4,c_0,c_2$.

Les noms sont visibles dans l’extraction, mais pas les traits : l’énumération est sous cette réserve. La règle certaine est de libérer le complément de l’ensemble atteint.

Pour $R$ nœuds distincts atteignables et $A$ nœuds alloués, le **marquage coûte $\Theta(1+R)$** avec un nombre borné de racines, et le **balayage coûte $\Theta(1+A)$**. On suppose les opérations de libération élémentaires à coût constant.

### Q13
#### Solution

```c
rmListeMemoire* rm_inserer_tete(abrNoeud* element, rmListeMemoire* liste) {
    assert(element != NULL);
    rmListeMemoire* m = malloc(sizeof *m);
    if (m == NULL) abort();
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
    if (r == NULL) abort();
    for (int i = 0; i < MAX_NB_ARBRES; ++i)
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

La partie B avance le curseur sans chaîner le maillon conservé à `objets_conserves`. Il faut sauvegarder la suite avant de réutiliser le champ `suivant` :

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
    for (int i = liste->niveau_actuel; i >= 0; --i) {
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

La fonction renvoie un niveau $H$ compris entre $0$ et $M$, où $M$ désigne `MAX_NIVEAU`. Avec des parités indépendantes et équiprobables, atteindre le niveau $k$ exige $k$ tirages impairs successifs. Donc $\Pr(H\geq k)=2^{-k}$ pour $0\leq k\leq M$. La loi exacte est :

$$\Pr(H=k)=
\begin{cases}
2^{-(k+1)} & \text{si }0\leq k<M,\\
2^{-M} & \text{si }k=M.
\end{cases}$$

C’est une **loi géométrique du nombre de succès avant le premier échec, plafonnée en $M$**. La seule spécification de l’intervalle des résultats de `rand()` ne garantit pas l’équité ni l’indépendance des parités.

### Q21
#### Solution

```c
if (nouveau_noeud == NULL) abort();
for (int i = liste->niveau_actuel; i >= 0; --i) {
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
for (int i = liste->niveau_actuel + 1; i <= niveau; ++i)
    noeuds_a_mettre_a_jour[i] = liste->sentinelle;
liste->niveau_actuel = niveau;
```

Dans les niveaux nouvellement ouverts, le seul prédécesseur possible est la sentinelle.

### Q23
#### Solution

```c
for (int i = 0; i <= niveau; ++i) {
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

Sans plafond, la somme va à l’infini. Posons $m=\lfloor\log_2 n\rfloor$. Jusqu’à $m$, le déficit de chaque terme par rapport à 1 est au plus $\exp(-2^{m-k})$, de somme bornée. Au-delà de $m$, la somme des termes est au plus $\sum_{k>m}n2^{-k}<2$. Ainsi, **$\mathbb E[H_n]=\log_2 n+O(1)$** sans plafond ou si $M\geq m$. En revanche, pour $M$ fixé et $n$ tendant vers l’infini, l’espérance tend vers $M$.

### Q28
#### Solution

Pour une cible fixée, lisons le chemin à rebours au niveau $k$. Depuis le dernier prédécesseur de la cible, on recule jusqu’à un nœud promu au niveau $k+1$ ou jusqu’à la sentinelle. Hors effet de bord, le nombre moyen d’essais, nœud promu compris, vaut $1/p$, soit **2 nœuds examinés** ; le nombre moyen de liens horizontaux effectivement suivis vaut $(1-p)/p$, soit **1 déplacement**. La sentinelle peut raccourcir ce trajet.

Le **coût horizontal moyen est donc $O(1)$ par niveau** dans le modèle non plafonné. Au dernier niveau imposé par un plafond, il n’y a pas de promotion suivante ; on peut devoir y parcourir les $n2^{-M}$ éléments présents en moyenne.

### Q29
#### Solution

La recherche descend en moyenne $\Theta(\log(n+1))$ niveaux. Le nombre moyen de déplacements horizontaux à un niveau $k$ est majoré à la fois par 1 et par $\mathbb E[N_k]$. La somme des $\min(1,n2^{-k})$ est logarithmique : jusqu’à $\lfloor\log_2 n\rfloor$ chaque terme est au plus 1, puis la queue est géométrique. En comptant aussi les descentes :

$$\boxed{\text{Temps moyen de recherche : }\Theta(\log(n+1))}$$

Ce résultat, en comparaisons, vaut dans le modèle théorique de Q27–Q28 ou avec un plafond assez haut, par exemple $M\geq\lceil\log_2 n\rceil$. Avec un plafond fixe trop bas, une recherche au-delà de la dernière clef parcourt tout le niveau $M$ s’il est non vide : le temps moyen peut alors être linéaire en $n$.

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

| État | `{` | `a`–`z` | `:` | `0` | `1`–`9` | `,` | `}` |
|---|---|---|---|---|---|---|---|
| I | A | P | P | P | P | P | P |
| A | P | C | P | P | P | P | P |
| C | P | C | V | P | P | P | P |
| V | P | P | P | Z | D | P | P |
| Z | P | P | P | P | P | A | F |
| D | P | P | P | D | D | A | F |
| F | P | P | P | P | P | P | P |
| P | P | P | P | P | P | P | P |

`A` exige une première lettre, `C` lit la suite de la clef, `V` exige un premier chiffre. `Z` termine nécessairement la valeur zéro ; `D` autorise la prolongation d’une valeur ayant commencé par un chiffre non nul. Après une virgule, un nouveau couple est obligatoire. L’automate est **déterministe, sans transition vide**, et n’accepte qu’à la fin de l’entrée.

### Q34
#### Solution

Après `I`, chaque état du tableau correspond à un caractère consommé.

| Mot | États successifs | Décision |
|---|---|---|
| `{code:102}` | `I A C C C C V D D D F` | accepté |
| `{v:0}` | `I A C V Z F` | accepté |
| `{a:1,b:2}` | `I A C V D A C V D F` | accepté |
| `{james:007}` | `I A C C C C C V Z P P P` | rejeté |

Dans le dernier cas, **le deuxième `0` déclenche l’entrée dans `P`** ; l’état final de l’exécution est `P`.

## Bilan

L’ABR équilibré donne une garantie logarithmique dans le pire cas ; la skip list donne une garantie logarithmique en moyenne sous le modèle de promotions indépendantes. Le ramasse-miettes sépare la découverte des nœuds vivants du parcours de toutes les allocations. Enfin, la distinction entre zéro isolé et entier commençant par un chiffre non nul se traduit aussi bien par deux productions que par deux états distincts.
