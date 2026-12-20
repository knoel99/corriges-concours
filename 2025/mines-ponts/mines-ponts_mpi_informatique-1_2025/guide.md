# Mines-Ponts MPI — Informatique 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/86f848714c5825b9abf47f288109046d5125b312#diff-ce7930d0702f1e87f207de49781436b07b98039f82033c06f6a83025bba308c6) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cb4fc3aa376589d65f13a0861524c36c4a905d8a#diff-ce7930d0702f1e87f207de49781436b07b98039f82033c06f6a83025bba308c6) |

## Présentation du sujet

Le même service, retrouver un entier à partir d’une clef, donne lieu à deux questions très différentes : **pourquoi trouve-t-on la bonne valeur ?** et **combien de comparaisons faut-il pour la trouver ?** L’ordre des clefs répond à la première. Pour la seconde, le sujet propose soit une contrainte déterministe sur les hauteurs, soit des raccourcis tirés au hasard.

Les quatre parties sont indépendantes :

- **Q1–Q11 : ABR immuable.** Écrire du C sur des chaînes et des arbres, puis passer d’une contrainte locale d’équilibre à une borne sur toute la hauteur.
- **Q12–Q18 : ramasse-miettes.** Distinguer une référence qui rend un objet vivant d’une entrée dans le registre des allocations. Le point délicat est la modification des liens pendant le balayage.
- **Q19–Q29 : skip list.** Une même descente sert à chercher puis à insérer. L’analyse du coût fait intervenir des indicatrices de présence, le maximum des niveaux et le nombre de déplacements horizontaux.
- **Q30–Q34 : syntaxe.** Décrire des mots par des productions, montrer une dérivation, puis reconnaître les mêmes mots caractère par caractère.

**Organisation possible des 3 heures :** 45 minutes pour l’ABR, 30 pour le ramasse-miettes, 55 pour la skip list, 35 pour la syntaxe et 15 pour relire. Les constructions de base (Q1–Q4, Q13–Q15, Q30–Q31) méritent d’être traitées même si l’analyse asymptotique pose difficulté. En particulier, le résultat annoncé après Q27 permet de poursuivre sans avoir achevé le calcul du maximum.

Les en-têtes C et les structures du sujet sont supposés disponibles. On suppose les assertions actives. On utilise `assert` pour vérifier les préconditions et le succès de chaque allocation avant tout déréférencement.

## Partie I — Implémentation par un arbre binaire de recherche

Un nœud contient une chaîne et deux liens : copier la chaîne et copier les liens n’ont pas le même effet. Pour les questions de complexité, on comptera d’abord les nœuds visités, puis, si nécessaire, le travail sur les caractères à chaque visite.

### Q1
> [!INDICATION]
> Qu’est-ce qui permet à une fonction recevant seulement l’adresse du premier caractère de savoir où s’arrêter ?

#### Solution

Le pointeur `clef` désigne la première case d’une zone contiguë de `char`. La chaîne s’arrête à la première case contenant le caractère de valeur nulle, noté `'\0'`. Pour `"arbre"`, le contenu est :

```text
indice :  0    1    2    3    4     5
case   : 'a'  'r'  'b'  'r'  'e'  '\0'
```

Chaque case occupe un octet : il faut **6 octets pour la chaîne**. La mémoire occupée par le champ pointeur dans le nœud est distincte de ces six cases.

> [!PIEGE]
> `strlen("arbre")` vaut 5 : la longueur utile ne compte pas le terminateur. `sizeof` appliqué à un champ de type `char*` mesure le pointeur, pas la chaîne pointée.

### Q2
> [!INDICATION]
> Décomposer le code décimal en puissances de deux, puis regrouper les bits par quatre depuis la droite.

#### Solution

La plus grande puissance de deux qui ne dépasse pas 97 est 64. Il reste 33, soit 32 et 1. Les bits des poids 64, 32 et 1 sont donc les seuls à valoir 1. Cela donne **`1100001` en binaire**, ou **`01100001`** sur un octet. Le quartet de gauche `0110` représente 6 ; celui de droite `0001` représente 1. L’écriture hexadécimale est **`0x61`**.

### Q3
> [!INDICATION]
> La copie doit survivre au retour de la fonction et pouvoir être modifiée sans toucher à l’original.

> [!INDICATION]
> Déterminer la taille à allouer à partir de la distinction de Q1 ; vérifier l’allocation avant d’appeler la fonction de copie.

#### Solution

On alloue exactement le nombre de cases que `strcpy` va écrire. Son dernier caractère copié est `'\0'` ; il n’y a donc pas à le rajouter après l’appel.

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

Pour la chaîne vide, `taille` vaut 1 : le résultat est bien une chaîne valide. Un simple `return chaine;` donnerait une seconde référence vers les mêmes caractères, non une copie.

### Q4
> [!INDICATION]
> Déterminer, champ par champ, ce que le nouveau nœud doit posséder en propre et ce qu’il doit seulement référencer.

#### Solution

Il faut créer un nouvel objet `abrNoeud` et donner à son champ `clef` l’adresse d’une nouvelle chaîne. En revanche, les fils sont déjà construits ; les recopier récursivement serait inutile et empêcherait le partage recherché.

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

Un fils peut être `NULL`, ce qui ne demande pas de traitement spécial. Si l’appelant modifie ensuite sa propre chaîne, la clef du nœud reste inchangée.

> [!METHODE]
> La question « qui possède cette allocation ? » prépare déjà Q16 : la chaîne est propre au nœud, tandis qu’un sous-arbre désigné par un champ de fils peut servir à plusieurs versions.

### Q5
> [!INDICATION]
> Séparer le calcul d’une hauteur de celui d’une différence de hauteurs. Fixer d’abord le cas de l’arbre vide.

#### Solution

La hauteur se calcule en remontant : les deux appels sur les fils fournissent toutes les informations utiles à la racine. Avec la convention du sujet, la hauteur d’une feuille vaut 0. La fonction d’équilibre porte, elle, sur une racine non nulle.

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

Vérification du signe : avec une feuille à gauche et un fils vide à droite, l’équilibre vaut $0-(-1)$, soit $+1$. Il ne faut pas prendre la valeur absolue : le signe indique de quel côté l’arbre est le plus haut.

### Q6
> [!INDICATION]
> Même si la hauteur est petite, combien de nœuds faut-il examiner pour la calculer avec Q5 ?

> [!INDICATION]
> Une nouvelle racine est construite à partir de deux sous-arbres déjà disponibles. Quelle information leurs racines pourraient-elles fournir immédiatement ?

#### Solution

Calculer le maximum des deux hauteurs impose de connaître **les deux**. Les appels de Q5 visitent donc l’intégralité des deux sous-arbres, soit $N-1$ nœuds non vides en dehors de la racine. Les tests sur les liens nuls ne changent pas l’ordre de grandeur. Le temps est **$\Theta(N)$**, même si l’arbre est équilibré.

On peut enrichir le nœud d’un champ `hauteur`. Lors d’une construction, la hauteur du nouveau nœud se déduit en temps constant des champs de ses fils, en lisant $-1$ pour un fils nul. L’équilibre se calcule alors en **$\Theta(1)$** par deux lectures et une soustraction. L’immuabilité est utile ici : une hauteur déjà calculée pour un sous-arbre partagé reste valide dans la nouvelle version. En cas de réorganisation, il faut calculer celles des nouvelles racines locales.

### Q7
> [!INDICATION]
> Chercher l’arbre le moins peuplé à hauteur fixée, et non l’arbre parfait. Quelle hauteur doit avoir son fils le plus haut ?

> [!INDICATION]
> Une fois l’autre fils choisi aussi court que l’équilibre le permet, écrire la récurrence de taille. Décaler la suite d’une constante pour obtenir une récurrence homogène.

#### Solution

Notons $m_h$ le minimum cherché. L’arbre vide et la feuille donnent respectivement $m_{-1}=0$ et $m_0=1$.

Pour avoir hauteur $h\geq1$, il faut un fils de hauteur $h-1$. L’équilibre autorise pour l’autre fils une hauteur inférieure d’une unité, pas davantage. Or un arbre équilibré de hauteur $h-1$ contient, outre sa racine, un sous-arbre équilibré de hauteur $h-2$. Ainsi $m_{h-1}\geq 1+m_{h-2}$.

Prendre des sous-arbres minimaux de hauteurs $h-1$ et $h-2$ réalise donc le minimum. Leur différence de hauteur vaut 1, ce qui assure l’équilibre à la nouvelle racine. On trouve

$$m_h=1+m_{h-1}+m_{h-2}.$$

Posons $u_h=m_h+1$. On passe à $u_h=u_{h-1}+u_{h-2}$, avec 1 et 2 pour premières valeurs aux rangs $-1$ et 0. En prenant $F_0=0$ et $F_1=1$, on reconnaît $u_h=F_{h+3}$. Ainsi :

$$\boxed{m_h=F_{h+3}-1}$$

L’équation $x^2=x+1$ a pour racines $\varphi=(1+\sqrt5)/2$ et $\psi=(1-\sqrt5)/2$. Les suites de leurs puissances vérifient donc la récurrence de Fibonacci. Comme $\varphi-\psi=\sqrt5$, la combinaison suivante vaut 0 puis 1 aux rangs 0 et 1.

$$F_j=\frac{\varphi^j-\psi^j}{\sqrt5}.$$

Puisque $|\psi|<1<\varphi$, seule la puissance de $\varphi$ contribue à l’équivalent lorsque $h$ tend vers l’infini.

$$\boxed{m_h\sim\frac{\varphi^{h+3}}{\sqrt5}}$$

> [!METHODE]
> Vérifier le décalage d’indice sur de petits arbres : à hauteur 0, 1 et 2, les minima sont 1, 2 et 4. La taille d’un arbre parfait de hauteur 2 serait 7 : ce n’est pas l’extrémum demandé.

### Q8
> [!INDICATION]
> Pour une taille donnée, la contrainte porte sur la taille minimale nécessaire pour atteindre une certaine hauteur. Écrire l’inégalité dans ce sens avant de prendre un logarithme.

#### Solution

Si l’arbre étudié a hauteur $h$, il contient au moins $m_h$ nœuds. Pour donner une borne valable sans approximation, minorons $u_h=m_h+1$ par $\varphi^{h+1}$.

Aux rangs $-1$ et 0, il suffit de vérifier $1\geq1$ et $2\geq\varphi$.

Ensuite, au rang $h$, la somme des deux minorants précédents vaut $\varphi^{h}+\varphi^{h-1}$, c’est-à-dire $\varphi^{h+1}$. La récurrence est établie.

On a donc $N+1\geq\varphi^{h+1}$. Le logarithme en base $\varphi>1$ étant croissant :

$$\boxed{h\leq\log_{\varphi}(N+1)-1}$$

C’est une borne **logarithmique**. Elle ne prétend pas que tous les arbres équilibrés de même taille ont la même hauteur.

### Q9
> [!INDICATION]
> Comparer le contenu des deux clefs une seule fois à la racine. Quelle moitié de l’alternative gauche/droite peut être éliminée avec certitude ?

#### Solution

`strcmp(clef, noeud->clef)` compare dans l’ordre « cible par rapport à racine ». Un résultat négatif désigne donc le sous-arbre gauche. En cas d’égalité, on doit renvoyer la valeur, pas le nœud.

```c
int abr_rechercher(abrNoeud* noeud, char* clef) {
    assert(noeud != NULL && clef != NULL);
    int c = strcmp(clef, noeud->clef);
    if (c == 0) return noeud->valeur;
    if (c < 0) return abr_rechercher(noeud->fils_gauche, clef);
    return abr_rechercher(noeud->fils_droit, clef);
}
```

Chaque appel récursif porte sur un sous-arbre strict qui contient encore la cible. La clef est annoncée présente ; le parcours n’a donc pas à coder une valeur d’échec.

> [!PIEGE]
> Les tests sont `c < 0` et `c > 0`, non `c == -1` et `c == 1` : seul le signe est spécifié. Un test `clef == noeud->clef` comparerait les adresses.

### Q10
> [!INDICATION]
> Quel est le coût d’un étage de la descente ? Préciser l’unité choisie avant de conclure.

#### Solution

Une comparaison est faite par nœud visité et on ne visite qu’un chemin. Jusqu’à la feuille la plus profonde, il y a $h+1$ nœuds. Q8 donne donc **$O(\log(N+1))$ comparaisons**. Cet ordre est optimal dans le pire cas : même un arbre parfait de hauteur $h$ ne contient que $2^{h+1}-1$ nœuds, et chercher une de ses feuilles exige de descendre toute sa hauteur.

Si les comparaisons de chaînes ne sont pas comptées à coût unitaire, il faut considérer les préfixes communs. Pour une cible de longueur $L$, `strcmp` examine au plus $L+1$ positions de la cible par appel. Une borne du temps est alors **$O((L+1)\log(N+1))$**.

### Q11
> [!INDICATION]
> Imaginer des insertions successives par ordre alphabétique dans un ABR qui ne se réorganise jamais.

#### Solution

Sans contrainte supplémentaire, chaque nouvelle clef, plus grande que les précédentes, peut devenir le fils droit de la dernière : la hauteur atteint $N-1$. Chercher cette dernière clef demande alors $N$ comparaisons. **Maintenir l’équilibre garantit au contraire une descente logarithmique dans le pire cas**, et pas seulement sur un ordre d’arrivée favorable.

Cette propriété profite à la recherche et à la localisation du point d’insertion ou de suppression. Pour que les mises à jour elles-mêmes restent efficaces, il faut aussi réaliser le rééquilibrage sans reparcourir l’arbre entier, d’où l’intérêt de Q6.

## Partie II — Ajout d’un ramasse miettes

Il y a deux parcours à ne pas confondre. On suit les **liens de fils** pour découvrir ce qui vit encore ; on suit les **liens de la liste des allocations** pour retrouver aussi ce qui ne vit plus. La liste est un instrument du collecteur, pas un ensemble de racines à marquer.

### Q12
> [!INDICATION]
> Partir uniquement des références globales désignées et suivre les liens dans leur sens. Avoir un fils vivant suffit-il à rendre son père vivant ?

> [!INDICATION]
> Pour les coûts, distinguer le nombre de nœuds découverts du nombre d’entrées que le collecteur doit inspecter pour savoir lesquelles libérer.

#### Solution

La première vague contient $a_0$ et $b_1$. Les flèches de la figure 1 donnent leurs fils respectifs, $a_1,a_2$ et $b_2,b_3$. La seule flèche issue de ces quatre nœuds va de $a_2$ à $a_3$.

- **Marqués et conservés** — $a_0,a_1,a_2,a_3,b_1,b_2,b_3$.
- **Non marqués et libérés** — $b_0,b_4,c_0,c_2$.

En particulier, partir de $b_1$ n’autorise pas à remonter vers $b_0$ puis à redescendre dans une autre branche.

Pour le marquage, chaque nœud accessible développé fait tester deux liens ; une marque déjà posée arrête la récursion. Avec $R$ nœuds accessibles et un nombre borné de racines, le temps est **$\Theta(1+R)$**. Pour le balayage, chaque entrée du registre est testée, même si aucune n’est détruite. Pour $A$ allocations de nœuds, il faut **$\Theta(1+A)$** opérations, les libérations étant comptées à coût constant.

### Q13
> [!INDICATION]
> Où ajouter un maillon si l’on ne veut ni parcourir la liste ni modifier un ancien maillon ?

#### Solution

Un maillon neuf suffit. Son champ `element` contient le pointeur reçu, et son champ `suivant` doit permettre de retrouver toute l’ancienne liste. Il n’est pas question de créer un autre nœud d’ABR.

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

L’appelant récupère la **nouvelle tête** par la valeur de retour. Si `liste == NULL`, le même code crée une liste à un élément. Le nombre d’affectations ne dépend pas de la longueur de la liste : le temps est **$\Theta(1)$**.

### Q14
> [!INDICATION]
> Se placer juste avant la toute première allocation d’un nœud. Quelles cases le collecteur pourrait-il lire même si aucun arbre n’a encore été créé ?

#### Solution

Le compteur doit correspondre à une liste vide. De plus, le collecteur testera **toutes** les entrées de `arbres`, pas seulement la première ; aucune ne peut rester indéterminée.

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

L’affectation à la variable globale se fait dans `main`, avec le pointeur renvoyé. Plus tard, `nb_elements` comptera les nœuds alloués, et **non** les cases occupées du tableau de racines.

### Q15
> [!INDICATION]
> Adapter un parcours en profondeur au cas où deux chemins conduisent au même nœud. À quel moment enregistrer qu’on l’a vu ?

#### Solution

Avec la structure enrichie de la partie II, chaque nœud nouvellement construit doit avoir `marque == false`. Lors du parcours, un appel sur un lien nul ne fait rien ; un appel sur un nœud marqué non plus. Pour un nœud nouveau, on pose la marque avant les deux appels.

```c
void rm_marquer_elements_accessibles(abrNoeud* element) {
    if (element == NULL || element->marque) return;
    element->marque = true;
    rm_marquer_elements_accessibles(element->fils_gauche);
    rm_marquer_elements_accessibles(element->fils_droit);
}
```

Seuls des fils de nœuds déjà atteints sont ajoutés, donc aucun nœud inaccessible n’est marqué. Réciproquement, sur tout chemin issu d’une racine, le traitement de chaque nœud déclenche l’examen du lien vers le suivant : tout nœud accessible sera marqué.

> [!PIEGE]
> Ne pas retirer la marque en revenant d’un appel récursif. Elle doit rester en place pour les autres racines, puis pour la phase de balayage.

### Q16
> [!INDICATION]
> Relire la condition du `if`, puis reprendre la liste des allocations distinctes faites en Q3, Q4 et Q13.

#### Solution

La condition est `!objet->element->marque`. Le texte de la question dit « marqué », mais libérer un nœud marqué détruirait un objet que le programme peut encore utiliser. **C’est bien le non-marqué qu’il faut libérer dans la partie A.**

À cet endroit `objet` a déjà avancé. `a_detruire` donne toujours accès au maillon, au nœud et à sa copie de la clef. On libère dans l’ordre qui ne nécessite jamais de relire un objet détruit :

```c
free(a_detruire->element->clef);
free(a_detruire->element);
free(a_detruire);
```

Le décrément du compteur est déjà dans le squelette. Les deux fils ne sont pas des allocations appartenant exclusivement à ce nœud. S’ils sont inaccessibles, leur propre passage dans le balayage les détruira ; sinon, il faut les conserver.

### Q17
> [!INDICATION]
> Distinguer le résultat attendu de l’algorithme et la valeur effectivement affectée à `premierElement` dans le programme imprimé.

#### Solution

Dans l’algorithme voulu, chaque nœud non marqué est retiré. Les autres, c’est-à-dire **exactement les nœuds atteignables**, gardent chacun une entrée dans le registre. Au moment de leur conservation, leur marque est remise à `false` pour que le prochain cycle recalcule l’accessibilité depuis ses propres racines.

Mais, à la lettre, la fonction fournie se termine par `rm->premierElement = objets_conserves;`, et la partie B imprimée ne modifie jamais cette variable initialisée à `NULL`. **La liste finale du code non corrigé est donc vide**, même si `nb_elements` est encore positif. Les nœuds vivants n’ont pas pour autant été libérés : c’est le registre qui ne les recense plus.

### Q18
> [!INDICATION]
> Essayer la boucle avec un seul nœud marqué. Par quel lien ce maillon sera-t-il retrouvé après l’affectation finale ?

> [!INDICATION]
> Organiser la boucle autour de deux listes : ce qui reste à examiner et les survivants déjà examinés.

#### Solution

Le code imprimé démarque le nœud, note son maillon dans `a_garder` et avance, mais n’ajoute jamais ce maillon à `objets_conserves`. Cette variable vaut donc encore `NULL` lors de l’affectation finale : **le registre est vidé alors que des nœuds vivent encore**, comme constaté en Q17. Leurs maillons deviennent inatteignables et aucune collecte ultérieure ne pourra libérer ces nœuds quand ils ne serviront plus.

La partie B doit déplacer un maillon d’une liste à l’autre. Le lien qui conduit au reste du travail est aussi le champ que l’on va modifier pour fabriquer la liste des survivants : l’ordre des opérations est donc essentiel.

```c
rmListeMemoire* a_garder = objet;
objet = a_garder->suivant;
a_garder->element->marque = false;
a_garder->suivant = objets_conserves;
objets_conserves = a_garder;
```

Après chaque tour, `objet` désigne la partie encore non lue et `objets_conserves` contient exactement les survivants déjà vus, démarqués. À la fin, la première liste est vide et la seconde peut devenir le nouveau registre. L’insertion en tête inverse l’ordre des maillons ; aucun traitement du sujet ne requiert l’ordre d’allocation.

> [!METHODE]
> Lors d’un filtrage en place de liste chaînée, sauvegarder le prochain élément à traiter **avant** d’écraser un lien ou de libérer un maillon. Cela se vérifie sur les deux branches, conservation comme destruction.

## Partie III — Implémentation par l’utilisation d’un algorithme probabiliste

**3.1. Principe des skip lists.** Le niveau supérieur ne contient qu’une partie des clefs du niveau inférieur. Être placé au bon endroit à un niveau donne donc déjà un point de départ pour le niveau suivant.

**3.2. Implémentation.** La sentinelle possède toutes les cases de 0 à `MAX_NIVEAU`. Chez un nœud ordinaire, on ne peut utiliser une case d’indice $i$ que si ce nœud appartient au niveau $i$.

### Q19
> [!INDICATION]
> Quelle propriété voudrait-on avoir au niveau 0 juste avant le test final : être sur la cible, ou disposer d’un prédécesseur et d’un unique candidat ?

> [!INDICATION]
> Avant de se déplacer, examiner le **successeur** du nœud courant. Prévoir la fin de liste sans appeler `strcmp` sur un pointeur invalide.

#### Solution

On conserve l’invariant suivant : `courant` est la sentinelle ou un nœud de clef strictement inférieure à la cible. Au niveau $i$, on avance tant que l’invariant restera vrai après le déplacement. Quand on s’arrête, le prochain lien est nul ou conduirait à une clef trop grande ou égale. Descendre permet d’affiner la recherche sans revenir en arrière.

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

Au niveau 0, aucune clef intermédiaire n’est omise ; le premier successeur est donc le seul candidat. Si la liste est vide, ce successeur est nul et on renvoie bien `-1`.

> [!PIEGE]
> Le contrat impose `-1` en cas d’absence mais le type `int` autorise aussi une valeur stockée de `-1`. La fonction demandée est correcte ; son seul résultat ne permet simplement pas de distinguer les deux situations.

### Q20
> [!INDICATION]
> Distinguer l’événement « atteindre au moins $k$ » de « s’arrêter exactement en $k$ ».

> [!INDICATION]
> Au dernier niveau autorisé, faut-il encore un tirage de parité particulière pour que la valeur renvoyée soit ce niveau ?

#### Solution

Posons $M=\texttt{MAX\_NIVEAU}$. Un tirage impair permet de monter d’un étage tant que le plafond n’est pas atteint. Le niveau retourné $H$ est toujours entre 0 et $M$.

Dans le modèle de tirages indépendants dont la parité est équilibrée, franchir $k$ étages exige que les $k$ premiers tirages soient impairs. Pour $0\leq k\leq M$, on obtient

$$\Pr(H\geq k)=2^{-k}.$$

Pour renvoyer $k<M$, il faut en plus un tirage pair. Pour renvoyer $M$, les $M$ premiers succès suffisent, quelle que soit la parité lue ensuite. On a donc :

$$\Pr(H=k)=
\begin{cases}
2^{-(k+1)} & \text{pour }0\leq k<M,\\
2^{-M} & \text{pour }k=M.
\end{cases}$$

C’est une **géométrique plafonnée**, comptée à partir de zéro. Par exemple, pour un plafond d’au moins 2, un nœud a une chance sur deux de s’arrêter en 0 et une chance sur quatre d’atteindre **au moins** 2. En sommant les probabilités d’atteindre les étages 1 à $M$, on trouve une hauteur individuelle moyenne de $1-2^{-M}$.

La portée de l’hypothèse est importante : connaître les bornes de `rand()` ne prouve ni l’équiprobabilité des parités ni leur indépendance. Par ailleurs, dans l’expression C imprimée, `rand()` est évaluée avant le test du plafond ; un appel de plus au plafond ne change pas le résultat renvoyé.

### Q21
> [!INDICATION]
> Reprendre le chemin de Q19. À quel instant connaît-on le lien qu’une insertion devra modifier à l’étage courant ?

#### Solution

À la sortie de la boucle horizontale, `courant` est le dernier nœud de l’étage dont la clef est strictement inférieure à la nouvelle, ou la sentinelle s’il n’en existe aucun. Il faut sauvegarder cette adresse **avant de poursuivre la recherche au niveau inférieur**.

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

Le tableau contient des **prédécesseurs**, non leurs successeurs : ce sont les premiers qui possèdent les liens à changer. On ne repart pas de la sentinelle à chaque niveau, puisque le dernier prédécesseur trouvé appartient aussi au niveau inférieur.

### Q22
> [!INDICATION]
> La partie A n’a pas examiné les étages qui n’étaient pas encore actifs. Quel nœud y possède déjà des cases de pointeurs ?

#### Solution

Cette partie est exécutée seulement si `niveau > liste->niveau_actuel`. Pour chaque étage entre l’ancien sommet exclu et le nouveau inclus, la chaîne des données est encore vide. Son premier lien part de la sentinelle et vaut `NULL`. On complète donc le tableau des prédécesseurs, puis on actualise le sommet :

```c
for (int i = liste->niveau_actuel + 1; i <= niveau; i = i + 1)
    noeuds_a_mettre_a_jour[i] = liste->sentinelle;
liste->niveau_actuel = niveau;
```

Aucune réallocation de la sentinelle n’est nécessaire. Modifier `niveau_actuel` **avant** d’utiliser son ancienne valeur comme borne de départ ferait perdre l’intervalle à remplir.

### Q23
> [!INDICATION]
> Dessiner un seul étage : un prédécesseur pointe sur une suite, éventuellement vide. Quelle affectation préservera cette suite ?

#### Solution

Si l’ancien lien est `pred -> suite`, le résultat doit être `pred -> nouveau_noeud -> suite`. On prépare d’abord le second lien pendant que l’adresse de `suite` est encore disponible. La même opération se fait à chacun des niveaux **du nouveau nœud**, y compris 0.

```c
for (int i = 0; i <= niveau; i = i + 1) {
    slNoeud* pred = noeuds_a_mettre_a_jour[i];
    nouveau_noeud->suivant_par_niveau[i] = pred->suivant_par_niveau[i];
    pred->suivant_par_niveau[i] = nouveau_noeud;
}
```

Les liens strictement au-dessus de `niveau` restent inchangés. Cette borne évite également d’indexer le tableau flexible du nouveau nœud au-delà de sa taille.

Le squelette décrit l’ajout d’un nœud, sans politique de doublons. Pour une clef nouvelle, il n’y a aucune ambiguïté. Si la clef existe, les tests stricts de Q21 placent la nouvelle occurrence avant l’ancienne, et Q19 lira la première au niveau 0. **Variante à clefs uniques :** rechercher d’abord les prédécesseurs, examiner le successeur au niveau 0, remplacer sa valeur en cas d’égalité, et reporter la création du nouveau nœud au seul cas d’absence. Cela évite une allocation à défaire.

### Q24
> [!INDICATION]
> Envisager le tirage le moins favorable, puis séparer ses conséquences sur la réponse de ses conséquences sur le temps de calcul.

#### Solution

Si tous les nœuds restent au niveau 0, la recherche n’a aucun raccourci. Elle peut être longue, mais, puisque le niveau 0 contient toutes les clefs dans l’ordre, elle ne manque pas une clef présente et ne signale pas une clef absente comme présente. Le même raisonnement vaut pour toute configuration des étages.

**L’algorithme est de type Las Vegas** : le résultat est correct pour tous les tirages, le coût dépend du hasard. Dans un algorithme de type Monte-Carlo, il y aurait une probabilité d’erreur sur le résultat lui-même.

### Q25
> [!INDICATION]
> Compter d’une part les divisions par deux nécessaires pour obtenir un étage de taille constante, d’autre part les repères qu’on peut dépasser après une descente.

#### Solution

Dans la liste idéale, le niveau $k$ contient environ $n/2^k$ éléments régulièrement espacés. Quand on poursuit la construction jusqu’à un sommet de taille constante, le nombre d’étages est de l’ordre de $\log_2(n+1)$.

À un étage donné, on s’est arrêté juste avant de dépasser la cible. Les deux repères qui l’encadrent à cet étage sont séparés, à l’étage inférieur, par **au plus un repère intermédiaire** dans la répartition idéale. Il suffit donc d’un nombre constant de tests pour savoir où descendre à nouveau. Le coût total est **$\Theta(\log(n+1))$ dans le pire cas**, en comptant une comparaison comme une opération. L’espacement régulier est essentiel ici : diviser seulement l’effectif par deux ne garantit pas de petits intervalles partout.

### Q26
> [!INDICATION]
> Pour chaque clef, introduire une variable valant 1 si elle est visible au niveau $k$, 0 sinon. De quel événement de Q20 s’agit-il ?

#### Solution

Pour le nœud $j$, notons $I_{j,k}$ l’indicatrice de la présence à l’étage $k$. Un nœud dont le sommet est plus haut reste présent à cet étage. L’événement à considérer est donc $H\geq k$.

Il en résulte $\mathbb E[I_{j,k}]=2^{-k}$.

Le nombre $N_k$ de nœuds de données présents est la somme des $n$ indicatrices. Par linéarité de l’espérance :

$$\boxed{\mathbb E[N_k]=\frac{n}{2^k}}$$

Au niveau 0, on retrouve bien $n$ ; il n’y a pas de terme supplémentaire pour la sentinelle. Si le plafond est appliqué, la formule vaut de 0 à `MAX_NIVEAU`, et il n’y a aucun niveau au-delà.

### Q27
> [!INDICATION]
> Le niveau le plus haut est un **maximum**, pas la hauteur d’un nœud pris au hasard. Écrire l’événement contraire de « au moins une clef atteint le niveau $k$ ».

> [!INDICATION]
> Pour obtenir un ordre de grandeur, repérer l’étage où l’effectif moyen passe en dessous de un. Pour obtenir une espérance exacte, sommer les probabilités de présence d’un étage.

#### Solution

Fixons $n\geq1$ et notons $H_n$ le plus grand niveau des $n$ nœuds.

Au niveau $k$, un nœud donné manque avec probabilité $1-2^{-k}$. Dans le modèle indépendant entre nœuds, l’événement « aucun nœud en $k$ » a pour probabilité ce nombre à la puissance $n$.

Or les niveaux sont emboîtés : ne trouver personne en $k$ équivaut à avoir $H_n<k$. On obtient, pour chaque étage autorisé :

$$\Pr(H_n\geq k)=1-(1-2^{-k})^n.$$

Une hauteur entière $h$ compte une unité pour chacun des étages de 1 à $h$. En prenant l’espérance de ce décompte, avec $M=\texttt{MAX\_NIVEAU}$, on trouve :

$$\boxed{\mathbb E[H_n]=\sum_{k=1}^{M}\left[1-(1-2^{-k})^n\right]}$$

**Ordre de grandeur dans le modèle théorique sans plafond.** La même formule vaut avec une somme infinie. Le seuil suggéré par Q26 est $m=\lfloor\log_2 n\rfloor$. On peut justifier que la somme diffère de $m$ d’une quantité bornée :

- Pour $1\leq k\leq m$, le déficit du terme par rapport à 1 vaut $(1-2^{-k})^n$. L’inégalité $1-x\leq e^{-x}$ le majore par $\exp(-n2^{-k})$, donc par $\exp(-2^{m-k})$.

  La somme de ces déficits est majorée par la constante $\sum_{j\geq0}\exp(-2^j)$. Cette série converge par comparaison avec la série géométrique de terme $e^{-(j+1)}$, puisque $2^j\geq j+1$.
- Pour $k>m$, la probabilité d’avoir au moins un nœud ne dépasse pas la somme des probabilités individuelles, soit $n2^{-k}$. La somme de cette queue géométrique est au plus $n2^{-m}$, donc inférieure à 2.

Ainsi **$\mathbb E[H_n]=\log_2 n+O(1)$**. Ce résultat reste vrai si le plafond est au moins $m$, car on ne retranche alors qu’une queue bornée. Pour un plafond fixe, en revanche, chaque terme de la somme finie tend vers 1 quand $n$ grandit : **l’espérance tend vers $M$**. Le nombre d’étages vaut dans tous les cas $H_n+1$, puisque les indices commencent à 0.

> [!PIEGE]
> Résoudre $n2^{-k}=1$ localise le seuil, mais ne donne pas l’égalité exacte $\mathbb E[H_n]=\log_2 n$. Par exemple, avec un seul nœud, celui-ci peut déjà monter au-dessus du niveau 0.

### Q28
> [!INDICATION]
> Fixer une cible indépendante des tirages. Au lieu de suivre la recherche de gauche à droite, partir du dernier prédécesseur de la cible à l’étage $k$ et retrouver l’endroit où la recherche est descendue.

> [!INDICATION]
> Parmi les nœuds présents en $k$, quel événement permet de reprendre le chemin à rebours à l’étage supérieur ?

#### Solution

Fixons la cible indépendamment des tirages. Notons $r$ le nombre de clefs strictement inférieures à la cible au niveau 0 et $X_k$ le nombre de pas horizontaux au niveau $k$, pris nul si cet étage est absent. On suppose d’abord qu’une promotion depuis cet étage est possible.

Au niveau $k$, considérons le préfixe des nœuds dont la clef est strictement inférieure à la cible. La recherche descend de l’étage $k+1$ sur le **dernier nœud promu de ce préfixe**, ou part de la sentinelle si aucun ne l’est. Les déplacements horizontaux en $k$ franchissent exactement les nœuds situés après ce point dans le préfixe.

Fixons la liste des $b$ nœuds de ce préfixe avant de tirer leurs promotions. En remontant le chemin à rebours, faire au moins $j$ pas horizontaux exige que les $j$ derniers nœuds ne soient pas promus. Par indépendance, cette probabilité vaut $2^{-j}$ pour $1\leq j\leq b$ et zéro au-delà. Pour ce préfixe, le nombre moyen de pas vaut donc

$$\sum_{j=1}^{b}2^{-j}=1-2^{-b}.$$

Le terme $2^{-b}$ est précisément la probabilité qu’aucun nœud du préfixe ne monte au niveau $k+1$. En faisant la moyenne sur les préfixes possibles, on obtient donc 1 moins la probabilité qu’aucune des $r$ clefs de départ n’atteigne cet étage. Comme en Q27, l’indépendance entre les clefs donne

$$\boxed{\mathbb E[X_k]=1-(1-2^{-(k+1)})^r}.$$

Si la cible précède toutes les clefs, il n’y a aucun pas horizontal. À niveau fixé, quand $r$ grandit, on retrouve **un déplacement horizontal en moyenne** à la limite. Si l’on compte les nœuds examinés à rebours jusqu’au premier promu, celui-ci compris, la moyenne sans bord est **deux**. Dans les deux conventions, le coût moyen est borné par une constante.

Au niveau maximal imposé $M$, aucune promotion n’est possible. On franchit tous les prédécesseurs présents à cet étage, soit en moyenne $r2^{-M}$ d’après Q26 appliquée aux $r$ clefs. Ce nombre peut atteindre $n2^{-M}$ pour une cible supérieure à toutes les clefs.

### Q29
> [!INDICATION]
> Additionner le travail vertical et le travail horizontal. Comment majorer le coût d’un étage très élevé, qui le plus souvent n’existe même pas ?

#### Solution

Q27 donne un nombre moyen logarithmique de niveaux actifs. À chaque étage visité s’ajoute un test pour décider de descendre. Il reste à sommer les déplacements horizontaux.

Dans le modèle sans plafond, Q28 donne un majorant 1 pour l’espérance de $X_k$. Mais $X_k$ est aussi majoré par tout l’effectif de l’étage. Par Q26 :

$$\mathbb E[X_k]\leq\min(1,n2^{-k}).$$

On somme jusqu’à $\lfloor\log_2 n\rfloor$ avec le premier majorant, puis au-delà avec le second : la première somme est logarithmique et la seconde est bornée. Avec les descentes, on obtient donc un coût moyen logarithmique. Réciproquement, le code Q19 descend jusqu’en 0, et ce seul travail est déjà en moyenne d’ordre logarithmique. **Le temps moyen est $\Theta(\log(n+1))$**, à coût unitaire pour chaque comparaison de clefs et chaque test de pointeur.

**Effet du plafond de l’implémentation.** Avec $M\geq\lceil\log_2 n\rceil$, l’étage plafonné ne contient en moyenne qu’un élément au plus ; la conclusion reste valable. Avec $M$ fixé et $n$ arbitrairement grand, chercher une clef supérieure à toutes les autres fait franchir tous les nœuds de cet étage, au nombre moyen de $n2^{-M}$. On ne peut alors pas garantir une recherche logarithmique en moyenne pour toute cible.

> [!METHODE]
> La somme par étages évite une faute de raisonnement : le nombre d’étages et le chemin de recherche dépendent des mêmes tirages. Il n’est pas nécessaire de supposer ces coûts indépendants pour additionner leurs espérances.

## Partie IV — Analyse syntaxique

Une règle de production décrit ce qu’on peut **écrire** ; un état d’automate doit mémoriser juste assez d’information sur ce qu’on vient de **lire**. Les interdictions du format — pas de clef vide, pas de zéro initial superflu, pas de virgule finale — indiquent quelles distinctions conserver.

### Q30
> [!INDICATION]
> Prévoir une possibilité d’arrêt et une possibilité de prolongement, toutes deux compatibles avec l’interdiction de la clef vide.

#### Solution

Le symbole $L$ produit exactement une lettre minuscule. On émet cette lettre et on choisit soit d’avoir fini, soit de produire encore une clef :

$$\boxed{C\longrightarrow L\mid LC}$$

La première alternative produit toute clef de longueur 1. Des applications de la seconde suivies de la première produisent toute longueur positive. Aucune dérivation ne donne une chaîne vide ou un caractère extérieur à `a`–`z`.

### Q31
> [!INDICATION]
> Classer les valeurs selon leur premier chiffre. Une fois le premier chiffre d’une valeur positive lu, quelles contraintes restent sur les suivants ?

#### Solution

La valeur zéro a une écriture particulière, réduite au terminal `0`. Une valeur positive commence par une occurrence de $M$ (chiffres 1 à 9) ; le suffixe éventuel peut contenir n’importe quels chiffres, y compris des zéros.

Introduisons $D$ pour un suffixe **non vide** de chiffres. Un système de productions est :

$$\boxed{V\longrightarrow 0\mid M\mid MD}$$

$$D\longrightarrow N\mid ND.$$

La production $V\longrightarrow M$ est nécessaire avec ce choix de $D$ : elle traite les positifs à un seul chiffre. Par exemple, `10` utilise $MD$ avec un suffixe réduit au chiffre `0` ; `01` ne peut pas commencer par $M$ et n’est pas le mot isolé `0`.

### Q32
> [!INDICATION]
> Dessiner le squelette fourni par $T$, $S$ et $K$ avant de développer les lettres et les chiffres. Quelle production de $S$ correspond au dernier couple ?

> [!INDICATION]
> Pour le second mot, essayer de choisir la toute première production de $V$ ; vérifier ce qu’il reste à produire ensuite.

#### Solution

Les trois couples du premier mot exigent deux utilisations de la production « couple, suite », puis une utilisation de « couple seul ». La valeur `12` a un premier chiffre non nul et un suffixe d’un chiffre ; `0` utilise directement la production spéciale de Q31. Voici l’arbre, les sous-arbres de lettres et de chiffres étant écrits avec `X(Y,Z)` pour « `X` a pour fils `Y` puis `Z` ».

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

La lecture des feuilles de gauche à droite donne **`{id:5,valeur:12,ok:0}`**, ce qui prouve l’appartenance.

Dans **`{james:007}`**, la clef est régulière mais `007` n’est pas dérivable depuis $V$. Avec un premier `0`, la seule production possible est $V\longrightarrow 0$, qui n’a plus de non-terminal à développer. Les deux chiffres restants ne peuvent pas être produits : **le mot est rejeté**. Il s’agit d’une contrainte sur l’écriture, pas sur la valeur numérique que pourrait représenter `007` dans une autre notation.

### Q33
> [!INDICATION]
> Pour chaque préfixe utile, demander quels caractères sont possibles juste après : après `{`, au milieu d’une clef, après `:`, après un premier chiffre…

> [!INDICATION]
> Comparer les préfixes `{a:0` et `{a:1`. Peuvent-ils mener au même état si le caractère suivant est un chiffre ? Penser aussi aux caractères lus après l’accolade finale.

#### Solution

On emploie huit états. `I` est initial. Après `{` ou après une virgule, il reste exactement la même obligation, lire une première lettre : un seul état `A` suffit. `C` signifie qu’au moins une lettre de la clef a été lue. Après `:`, l’état `V` attend le premier chiffre. On le quitte vers `Z` pour zéro, vers `D` pour un nombre commencé par un chiffre non nul. `F` est le seul état acceptant, `P` un puits de rejet.

```text
État    Transitions utiles
I       { mène à A
A       a-z mène à C
C       a-z mène à C      : mène à V
V       0 mène à Z        1-9 mène à D
Z       , mène à A        } mène à F
D       0-9 mène à D      , mène à A        } mène à F
F       tout caractère mène à P
P       tout caractère mène à P
```

**Toute transition non indiquée mène à `P`.** Une entrée est acceptée si et seulement si sa lecture complète se termine en `F`. Chaque transition consomme un caractère et les classes d’une même ligne sont disjointes : l’automate est déterministe et sans transition vide.

Pour vérifier le langage reconnu, observons que le seul accès à `F` est la fermeture d’une valeur valide. Une telle valeur a nécessairement été précédée de `:` et d’une clef non vide. La virgule recommence exactement ce cycle. Réciproquement, tout couple conforme peut suivre cette portion de l’automate ; une liste non vide entre accolades se termine donc en `F`.

> [!PIEGE]
> Rendre `Z` bouclant sur les chiffres autoriserait `00`. Autoriser `}` depuis `A` accepterait à la fois le tableau vide et la virgule finale, alors que ni l’un ni l’autre n’est dérivable par la règle de $S$.

### Q34
> [!INDICATION]
> Noter un état après **chaque** caractère, ponctuation comprise. Ne pas s’arrêter à la première valeur qui semble bien formée.

#### Solution

Voici les exécutions ; les étiquettes entre deux états sont les caractères consommés.

```text
{code:102}
I -{→ A -c→ C -o→ C -d→ C -e→ C -:→ V -1→ D -0→ D -2→ D -}→ F

{v:0}
I -{→ A -v→ C -:→ V -0→ Z -}→ F

{a:1,b:2}
I -{→ A -a→ C -:→ V -1→ D -,→ A -b→ C -:→ V -2→ D -}→ F

{james:007}
I -{→ A -j→ C -a→ C -m→ C -e→ C -s→ C -:→ V -0→ Z -0→ P -7→ P -}→ P
```

Les trois premiers mots sont **acceptés**. Ils testent trois difficultés différentes : `0` à l’intérieur d’un entier positif, `0` comme valeur complète et reprise de la lecture après une virgule. Dans le dernier mot, le premier `0` est légal ; c’est **le deuxième `0`** qui est incompatible avec `Z`. L’automate reste alors **dans l’état puits `P`** jusqu’à la fin.

## Bilan

- **Propriété des allocations.** Pour chaque `malloc`, identifier l’objet créé, ses propriétaires et sa durée de vie. C’est ce qui explique aussi bien le `+ 1` de la chaîne que les trois `free` du balayage.
- **Coût d’un parcours.** Une fonction récursive sur un arbre n’est pas automatiquement logarithmique : `hauteur` appelle les deux fils ; `abr_rechercher` n’en appelle qu’un. La récurrence de Fibonacci relie le coût de ce second parcours à la taille de l’arbre équilibré.
- **Invariant de recherche.** Rester sur un prédécesseur strict permet de traiter de la même façon la première clef, la dernière et une clef absente. Sauvegarder ce prédécesseur à chaque étage transforme la recherche en préparation de l’insertion.
- **Rôle de l’aléa.** L’effectif moyen d’un étage, la hauteur maximale et le trajet horizontal ne se calculent pas de la même manière. Savoir passer d’une indicatrice, d’un événement contraire ou d’un trajet lu à rebours à une espérance est transposable à d’autres structures probabilistes.
- **Tests discriminants pour un automate.** Confronter deux préfixes presque identiques dont les prolongements autorisés diffèrent. Ici, cette démarche impose la distinction entre les états `Z` et `D` et localise précisément le rejet de `007`.
