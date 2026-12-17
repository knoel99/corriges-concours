# ENS PC — Informatique 2008 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment choisir des cycles qui suffisent à reconstruire tous les autres, tout en minimisant leur poids total ? L'épreuve de **quatre heures** des ENS de Paris et Lyon (PC, groupe I) sépare les deux difficultés.

- La **partie 1** construit un arbre couvrant. Chaque arête laissée de côté permet de fermer une chaîne de cet arbre. Les Q1.1 et Q1.2 mobilisent la connexité, la récurrence et les listes d'adjacence. En Q1.3, le coût de l'algorithme dépend de la quantité de données qu'il doit écrire.
- La **partie 2** traduit les questions de cycles en questions de parité. Les Q2.1 et Q2.2 établissent le rôle de l'indépendance linéaire et justifient un choix de poids minimal à chaque étape. La Q2.3 organise le calcul des supports. La Q2.4 résout un problème de plus court chemin sur un graphe à deux copies de chaque sommet. La Q2.5 accélère les calculs par blocs.

**Gestion du temps.** On peut réserver une heure à la première partie, une heure aux Q2.1 à Q2.3, trois quarts d'heure à la Q2.4 et le reste à la Q2.5 et à la relecture. Le dessin de Q2.4.1 et les calculs matriciels de Q2.5.1 sont accessibles indépendamment des questions précédentes. Si `Phi` résiste, on peut poursuivre dès qu'on a compris comment une arête ferme une chaîne de l'arbre.

**Conventions.** Le graphe $G=(S,A)$ est connexe, simple et non orienté. Il a $n$ sommets et $m$ arêtes. Le pseudo-code utilise des tableaux commençant à 1. Les procédures locales accèdent aux tableaux de la procédure principale. Tous les coûts sont donnés dans le pire cas.

## Partie 1 — Arbres couvrants et cycles fondamentaux

Un arbre couvrant garde tous les sommets du graphe et juste assez d'arêtes pour les relier. On va d'abord prouver cette propriété, puis s'en servir pour distinguer les arêtes de l'arbre de celles qui ferment un cycle.

### Q1.1

> [!INDICATION]
> **1.** Combien de sommets distincts peut-on écrire avant de fermer un cycle élémentaire ? Pour construire l'arbre, chercher une arête qu'on peut retirer en conservant une chaîne entre ses extrémités.

> [!INDICATION]
> **2.** Pour passer à un arbre plus petit, examiner les voisins d'une extrémité d'une chaîne élémentaire aussi longue que possible.

> [!INDICATION]
> **3.** Utiliser l'hypothèse de connexité avant de choisir un test. Compter combien de fois une arête apparaît dans les listes et se demander à partir de quand la lecture des entrées restantes devient inutile.

#### Solution

**1. (a) Finitude.** Une chaîne peut repasser indéfiniment par une même arête. Dans un cycle élémentaire, en revanche, la seule répétition d'un sommet est celle qui ferme le cycle. Sa longueur est donc comprise entre 3 et $n$. Pour chaque longueur $\ell$, le choix des $\ell$ premiers sommets suffit à décrire le cycle, puisqu'on doit revenir au premier.

Il y a au plus $n^\ell$ choix. Plusieurs choix peuvent représenter le même cycle, mais une majoration suffit. Le nombre de cycles élémentaires est au plus

$$\sum_{\ell=3}^{n} n^\ell$$

Cette somme est vide pour un ou deux sommets. **Le nombre cherché est fini dans tous les cas.**

**1. (b) Existence.** Prenons une arête $(u,v)$ d'un cycle élémentaire. En contournant le cycle par ses autres arêtes, on dispose encore d'une chaîne entre $u$ et $v$. Chaque fois qu'une chaîne de $G$ utilisait l'arête supprimée, on remplace le passage par ce détour, dans le sens voulu. Les répétitions de sommets sont autorisées pour la connexité.

On recommence tant qu'il existe un cycle élémentaire. La connexité est l'invariant de l'opération et le nombre d'arêtes décroît strictement. On s'arrête donc avec les mêmes sommets, tous reliés, et sans cycle élémentaire. **Le graphe obtenu est un arbre couvrant.**

**2. Nombre d'arêtes.** On raisonne par récurrence sur $n$. Un sommet seul forme un arbre à zéro arête. Pour au moins deux sommets, la connexité assure l'existence d'une chaîne élémentaire de longueur positive. Choisissons-en une de longueur maximale.

Examinons une extrémité. Un voisin en dehors de la chaîne permettrait de l'allonger. Un voisin sur la chaîne autre que le voisin immédiat fermerait un cycle élémentaire avec une partie de la chaîne. Les deux possibilités sont exclues. Cette extrémité a donc exactement un voisin. On l'appelle une **feuille**.

Supprimons la feuille et son arête. Entre deux sommets restants, une chaîne de longueur minimale n'empruntait pas la feuille, car il aurait fallu faire un aller-retour par son unique arête. Le graphe restant est donc connexe et demeure sans cycle. Par récurrence, cet arbre à $n-1$ sommets possède $n-2$ arêtes. En remettant la feuille, on obtient

$$\boxed{|A'|=n-1}$$

**3. Test d'absence de cycle.** L'arbre couvrant construit en 1. (b) utilise déjà $n-1$ arêtes de $G$. Si celui-ci en possède exactement autant, il coïncide avec cet arbre. Réciproquement, si $G$ n'a pas de cycle élémentaire, sa connexité en fait un arbre et le résultat de 2 s'applique.

**Rappel de cours.** Dans les listes d'un graphe non orienté, chaque arête apparaît une fois chez chacune de ses deux extrémités. La somme des longueurs des listes vaut donc $2m$. Il suffit de détecter si cette somme dépasse le double du nombre d'arêtes d'un arbre.

```text
SansCycleElem(Adj)
    total ← 0
    pour s de 1 à n faire
        pour chaque t dans Adj[s] faire
            total ← total + 1
            si total > 2 × (n − 1) alors
                renvoyer faux
    renvoyer vrai
```

Si le parcours s'achève, le total est au plus $2(n-1)$. Le minorant fourni par l'arbre couvrant impose alors l'égalité. L'arrêt anticipé intervient au plus tard à la lecture de la $(2n-1)$-ième entrée, s'il y en a autant. À cela s'ajoutent au plus $n$ débuts de listes. Un arbre impose de tout lire, donc **le coût dans le pire cas est $\Theta(n)$**. Pour un sommet unique, la boucle intérieure est vide et la réponse est vraie.

> [!PIEGE]
> Sans l'hypothèse de connexité, le comptage seul échoue. Un triangle et un sommet isolé ont ensemble quatre sommets et trois arêtes. Le triangle subsiste pourtant.

### Q1.2

> [!INDICATION]
> **1.** Chercher dans les arêtes données une chaîne qui passe une seule fois par chacun des cinq sommets. Écrire ensuite ses listes de voisins.

> [!INDICATION]
> **2.** Distinguer l'examen d'une arête de la découverte d'un sommet. À quel moment faut-il marquer celui-ci pour qu'il ne reçoive pas deux pères ?

#### Solution

**1. Un arbre possible.** La liste $A$ contient les quatre arêtes de la chaîne $(1,2,3,4,5)$. Celle-ci relie tous les sommets et ne comporte aucun cycle.

| Sommet | Liste d'adjacence dans l'arbre |
| --- | --- |
| 1 | 2 |
| 2 | 1, 3 |
| 3 | 2, 4 |
| 4 | 3, 5 |
| 5 | 4 |

La somme des longueurs vaut 8. On retrouve bien deux entrées pour chacune des quatre arêtes retenues.

**2. Construction.** Un **parcours en profondeur** suspend l'exploration d'un sommet pour visiter immédiatement un voisin encore inconnu. Il reprend la liste du premier sommet au retour de l'appel récursif. On garde l'arête qui a permis chaque découverte.

```text
ArbreCouvrant(Adj)
    T ← tableau de n listes vides distinctes
    vu ← tableau de n valeurs faux

    procédure Visiter(s)
        vu[s] ← vrai
        pour chaque t dans Adj[s] faire
            si non vu[t] alors
                ajouter t en tête de T[s]
                ajouter s en tête de T[t]
                Visiter(t)

    Visiter(1)
    renvoyer T
```

**Terminaison.** L'appel en un sommet commence par le marquer. Le sommet restera marqué, y compris après le retour de l'appel. On fait donc au plus $n$ appels et chacun parcourt une liste finie.

**Correction.** Avant toute nouvelle découverte, les sommets déjà visités sont reliés à 1 par les arêtes retenues. Relier un sommet neuf par une seule arête le rattache à cet ensemble sans créer de cycle. L'invariant est initialement vrai avec le seul sommet 1.

À la fin, supposons qu'il reste un sommet inconnu. Sur une chaîne allant de 1 à ce sommet, choisissons la première arête qui quitte l'ensemble visité. Sa première extrémité a été visitée et sa liste entièrement parcourue. L'autre extrémité aurait alors été découverte, ce qui est contradictoire. Toutes les arêtes retenues ont été inscrites dans les deux sens. **Les listes renvoyées décrivent un arbre couvrant.**

**Coût.** Il faut initialiser $n$ cases pour chacun des deux tableaux, lire $2m$ entrées et effectuer deux insertions en tête par découverte après la première. Chaque insertion et chaque test coûtent un temps constant, soit **$\Theta(n+m)$** au total.

> [!METHODE]
> Pour vérifier un parcours qui construit un sous-graphe, séparer les deux arguments. La règle locale de découverte garantit l'absence de cycle. La connexité du graphe de départ garantit que le parcours atteint tous les sommets.

### Q1.3

> [!INDICATION]
> **1.** Supposer qu'il y ait deux chaînes élémentaires et isoler les tronçons compris entre leur première séparation et leurs retrouvailles.

> [!INDICATION]
> **2.** Dans le graphe complet, comparer un arbre de petit diamètre et un arbre où deux sommets peuvent être très éloignés. Pour le second, classer les paires par distance dans l'arbre.

> [!INDICATION]
> **3.** Reprendre la récursion de Q1.2. Quand un voisin a déjà été découvert, distinguer les appels terminés de ceux encore présents dans la pile. Comment reconstituer exactement le tronçon utile à partir des pères ?

#### Solution

**1. La chaîne qui définit $\varphi_a$.** Soit $a=(s,t)$ une arête extérieure à $T$. La connexité de $T$ garantit une chaîne de $s$ à $t$. Prenons-en une de longueur minimale. Si un sommet apparaît deux fois, on peut supprimer le tronçon entre les deux occurrences et obtenir une chaîne plus courte. La chaîne choisie est donc élémentaire.

Supposons qu'il en existe deux. Partons de $s$ et notons $u$ le dernier sommet de leur préfixe commun. En suivant la première chaîne au-delà de $u$, on rencontre de nouveau la seconde au plus tard en $t$.

Notons $v$ le premier point de rencontre après la séparation. Les deux tronçons de $u$ à $v$ n'ont aucun sommet intérieur en commun. Leurs premières arêtes sont différentes. Les parcourir l'un à l'aller, l'autre au retour, fournit donc un cycle élémentaire de $T$, impossible.

**La chaîne élémentaire entre les deux extrémités est unique.** Elle a au moins deux arêtes, puisque l'arête directe est absente de l'arbre. En la refermant avec $a$, on obtient bien un cycle élémentaire de longueur au moins 3.

**2. (a) Majoration.** Appelons *corde* une arête hors de l'arbre. Le cycle fondamental de cette corde ne contient aucune autre corde. Deux cordes distinctes donnent donc deux cycles distincts. Il y en a $m-n+1$, chacun de longueur au plus $n$. On obtient d'abord

$$L_T\le n(m-n+1)$$

Il y a au plus une arête par paire de sommets distincts. En remplaçant $m$ par $\binom n2$, on trouve

$$\boxed{L_T\le \frac{n(n-1)(n-2)}{2}}$$

**2. (b) Deux comportements sur le même graphe.** Le nombre d'arêtes donné est le nombre de paires de sommets, donc $G$ est le graphe complet. Pour toute corde, la longueur du cycle est la distance de ses extrémités dans $T$, augmentée de 1 pour la fermeture.

Dans une **étoile** de centre 1, les cordes sont toutes les paires de feuilles. La chaîne d'une feuille à une autre traverse le centre et a longueur 2. Tous les cycles sont des triangles, d'où

$$\boxed{L_{\text{étoile}}=3\binom{n-1}{2}}$$

Dans la **chaîne** $(1,2,\ldots,n)$, considérons les paires à distance $d$. Elles sont de la forme $(j,j+d)$ pour $j$ allant de 1 à $n-d$. Chaque paire à distance au moins 2 est une corde. Ainsi

$$L_{\text{chaîne}}=\sum_{d=2}^{n-1}(n-d)(d+1)$$

Pour évaluer cette somme, séparons les distances et les arêtes de fermeture. La somme des distances de toutes les paires, y compris celles à distance 1, est

$$D=\sum_{d=1}^{n-1}(nd-d^2)$$

Les formules de somme des entiers et de leurs carrés donnent

$$D=n\frac{n(n-1)}{2}-\frac{(n-1)n(2n-1)}{6}$$

$$D=\frac{(n-1)n(n+1)}{6}$$

Il reste à retirer les $n-1$ distances égales à 1, puis à ajouter une unité pour chacune des $\binom{n-1}{2}$ cordes. Il vient

$$\boxed{L_{\text{chaîne}}=\frac{(n-1)(n-2)(n+6)}{6}}$$

On passe donc **d'un ordre quadratique à un ordre cubique** en changeant seulement l'arbre. Sur quatre sommets, les trois cycles de l'étoile ont longueur 3. La chaîne donne deux triangles et un cycle de longueur 4, soit un total de 10 au lieu de 9.

**3. (a) Construction de `Phi`.** On associe à chaque sommet l'un des trois états du parcours en profondeur.

| État | Signification pendant l'exploration |
| --- | --- |
| `neuf` | Aucun appel n'a encore commencé pour ce sommet. |
| `actif` | Son appel figure dans la pile de récursion. |
| `fini` | Son appel a rendu la main après examen de tous ses voisins. |

Quand on examine la liste de $s$, les autres sommets actifs sont ses ancêtres dans l'arbre des appels. Si un voisin actif $t$ est distinct du père de $s$, l'arête examinée ferme donc la chaîne qui descend de cet ancêtre au sommet courant. C'est le sens de parcours que nous retenons pour ce cycle.

```text
Phi(Adj)
    état ← tableau de n valeurs neuf
    père ← tableau de n zéros
    cycles ← liste vide

    procédure Explorer(s)
        état[s] ← actif
        pour chaque t dans Adj[s] faire
            si état[t] = neuf alors
                père[t] ← s
                Explorer(t)
            sinon si état[t] = actif et t ≠ père[s] alors
                L ← [t]
                x ← s
                tant que x ≠ t faire
                    ajouter x en tête de L
                    x ← père[x]
                ajouter t en tête de L
                ajouter L en tête de cycles
        état[s] ← fini

    Explorer(1)
    renvoyer cycles
```

**Pourquoi toutes les cordes sont-elles traitées ?** Soient deux voisins $u$ et $v$ découverts dans cet ordre. Avant de terminer son appel, $u$ doit examiner l'entrée $v$. À cet instant, ou bien ce voisin a déjà été découvert pendant cet appel, ou bien cet examen déclenche sa découverte. Dans les deux cas, il est un descendant de $u$.

Si l'arête est celle de la découverte, le descendant retrouve son père et le test l'écarte. Sinon, le descendant examine l'arête alors que l'ancêtre est encore actif. L'ancêtre, lui, n'examine cette arête qu'après la fin de l'appel du descendant, sans quoi elle aurait déclenché la découverte de ce dernier. **Une corde donne donc exactement une exécution de la remontée.**

**Que contient la liste ?** Reprenons l'arbre de Q1.2, obtenu en visitant les voisins par ordre croissant. Quand 4 examine l'arête qui le relie à 1, les pères successifs sont 3, 2 et 1. La construction de la liste donne

```text
fermeture réservée        [1]
après insertion de 4      [4, 1]
après insertion de 3      [3, 4, 1]
après insertion de 2      [2, 3, 4, 1]
après ajout de l'ancêtre  [1, 2, 3, 4, 1]
```

Plus généralement, l'insertion en tête inverse le sens de la remontée. Le premier et le dernier sommet de la liste sont l'ancêtre. On a bien écrit le cycle fondamental voulu.

**3. (b) Coût.** Comme en Q1.2, le parcours lui-même coûte $\Theta(n+m)$. Un cycle de longueur $\ell$ entraîne $\ell-1$ remontées et l'écriture de $\ell+1$ sommets. Le coût supplémentaire se somme donc en $\Theta(L_T)$ quand il y a des cycles.

La connexité donne $n\le m+1$. Au total, on obtient **$\Theta(1+m+L_T)$**, ou $\Theta(m+L_T)$ pour un graphe ayant au moins une arête.

> [!METHODE]
> Quand la sortie est une liste de chaînes, compter les sommets effectivement inscrits dans ces chaînes. Ici, rechercher à nouveau un chemin dans tout l'arbre pour chaque corde serait coûteux sur une étoile. La remontée par les pères s'arrête dès que le cycle est écrit.

## Partie 2 — Bases minimales de l'espace des cycles

On fixe désormais un arbre couvrant $T=(S,A')$. Les $N=m-n+1$ premières arêtes sont ses cordes. Un **support** est une partie non vide de ces cordes. L'hypothèse d'existence d'un cycle garantit $N\ge 1$. Les poids des arêtes sont positifs ou nuls.

**Rappel de cours.** Sur le corps $\mathbb K=\mathbb F_2$, les scalaires sont 0 et 1 et l'addition se fait modulo 2. On code une partie de $A$ par un vecteur de $m$ bits. Les calculs de parité ont lieu dans ce corps. Les poids, eux, s'additionnent dans les réels.

### Q2.1

> [!INDICATION]
> **1.** Pour une arête fixée, écrire les quatre couples possibles de bits d'incidence. Examiner séparément leur somme et leur produit.

> [!INDICATION]
> **2.** Choisir une corde du support. Quel cycle de la première partie permet de contrôler exactement les cordes qu'il contient ?

> [!INDICATION]
> **3.** Pour la liberté, ne regarder que les premières coordonnées. Pour la génération, éliminer les cordes d'un cycle, puis étudier les degrés du sous-graphe restant dans l'arbre.

#### Solution

**1. (a) Opérations sur les parties d'arêtes.** La multiplication par 0 annule toutes les coordonnées. La multiplication par 1 les conserve. Ainsi $\alpha e$ représente l'ensemble vide pour $\alpha=0$ et la partie initiale pour $\alpha=1$. Comme chaque bit ajouté à lui-même donne 0, l'opposé de $e$ est $e$.

Pour chaque indice $j$, on obtient la table suivante.

| $e_j$ | $f_j$ | $e_j+f_j$ | $e_j f_j$ |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

La troisième colonne sélectionne les arêtes présentes dans exactement l'un des ensembles. C'est la **différence symétrique**.

$$\boxed{e+f=(e\setminus f)\cup(f\setminus e)}$$

**1. (b) Produit scalaire.** La dernière colonne sélectionne les arêtes communes. On la somme modulo 2, d'où

$$\langle e,f\rangle=|e\cap f|\bmod 2$$

**Le produit vaut 1 si et seulement si le nombre d'arêtes communes est impair.** Deux ensembles ayant deux arêtes communes, par exemple, sont orthogonaux.

**2. Un cycle détecté par un support.** Pour éviter de confondre le support de la question avec l'ensemble des sommets, notons-le $H$. Comme il est non vide, on peut prendre une corde $a$ de $H$. Le cycle $\varphi_a$ comprend cette corde et uniquement des arêtes de l'arbre pour le reste. Le support, lui, ne contient aucune arête de l'arbre. Leur intersection se réduit donc à $\{a\}$ et

$$\boxed{\langle\varphi_a,H\rangle=1}$$

**3. Liberté.** Restreignons chaque cycle fondamental aux $N$ coordonnées des cordes. Le cycle associé à $a_j$ a un 1 à la place $j$ et des zéros partout ailleurs dans cette restriction. Une combinaison nulle des cycles fondamentaux a donc tous ses coefficients nuls, comme on le voit en lisant les $N$ premières coordonnées.

**Génération.** Fixons un sommet. Dans un cycle élémentaire, son degré vaut 0 ou 2. Sa parité dépend linéairement des bits des arêtes incidentes, puisqu'il suffit de les sommer dans $\mathbb F_2$. Tous les éléments de $\mathcal C(G)$ ont donc des degrés pairs.

Prenons $D$ dans cet espace. Pour chaque corde présente dans $D$, ajoutons le cycle fondamental qui la contient. Aucune de ces opérations ne modifie les autres coordonnées de cordes. Le reste

$$R=D+\sum_{a\in D\setminus A'}\varphi_a$$

est constitué uniquement d'arêtes de $T$. Ses degrés sont pairs. S'il restait une arête, sa composante connexe serait un arbre ayant au moins deux sommets. Elle aurait une feuille par Q1.1, donc un sommet de degré impair. Cette contradiction donne $R=\varnothing$. Ainsi

$$\boxed{D=\sum_{a\in D\setminus A'}\varphi_a}$$

La famille fondamentale est libre et génératrice. **Les cycles fondamentaux forment donc une base de $\mathcal C(G)$.** Elle compte $N$ vecteurs, ce qui donne

$$\boxed{\dim\mathcal C(G)=N}$$

**Exemple.** Dans le graphe de Q1.2, les cordes de la chaîne sont $(1,3)$, $(1,4)$ et $(3,5)$. Additionnons les cycles fondamentaux des deux premières. Les arêtes $(1,2)$ et $(2,3)$ sont communes et s'annulent. Il reste le triangle de sommets 1, 3 et 4. Ses coordonnées dans la base fondamentale se lisent directement sur les trois cordes, soit $(1,1,0)$.

**Réciproque utile pour la suite.** Tout ensemble non vide d'arêtes à degrés pairs se décompose en cycles élémentaires disjoints en arêtes. Pour le voir, prenons une chaîne élémentaire maximale dans une composante comportant une arête. Son extrémité, de degré pair et non nul, a un voisin autre que son prédécesseur. Ce voisin est déjà sur la chaîne, sinon on pourrait la prolonger. On obtient donc un cycle élémentaire.

Retirons toutes les arêtes de ce cycle. Chaque sommet concerné perd deux arêtes, si bien que les degrés demeurent pairs. En recommençant, on épuise toutes les arêtes car leur nombre décroît strictement. La décomposition obtenue permet à la fois d'additionner les cycles dans $\mathbb F_2$ et d'additionner leurs poids réels, chaque arête étant utilisée une seule fois.

> [!PIEGE]
> Les cycles de la décomposition peuvent avoir un sommet commun. La disjonction porte sur les arêtes, puisque le sujet représente désormais les cycles par des sous-ensembles de $A$.

### Q2.2

> [!INDICATION]
> **1.** Supposer que le nouveau cycle soit combinaison linéaire des anciens. Appliquer aux deux membres la même forme linéaire, choisie à partir du support courant.

> [!INDICATION]
> **2.** Partir d'une base optimale qui contient déjà les premiers choix. Développer le prochain cycle dans cette base et chercher un terme qui puisse être échangé sans augmenter le poids.

> [!INDICATION]
> L'élément à retirer doit satisfaire deux conditions. Sa présence dans le développement doit permettre de le retrouver après l'échange. Son produit avec le support doit permettre une comparaison de poids.

#### Solution

À l'étape $i$, `BaseMinimale1` choisit un support $S_i$ orthogonal aux cycles déjà retenus. Parmi les cycles de produit 1 avec ce support, il choisit $C_i$ de poids minimal. La Q2.1 garantit qu'au moins un cycle est admissible pour chaque support.

**1. Indépendance.** La forme linéaire associée au support est

$$f_i(D)=\langle D,S_i\rangle$$

Elle s'annule sur chacun des $C_k$ d'indice inférieur à $i$, donc aussi sur chacune de leurs combinaisons linéaires. Mais $f_i(C_i)=1$. Par suite, **le cycle $C_i$ est extérieur à l'espace engendré par les précédents**.

Le même produit montre que $C_1$ est non nul. La famille de $N$ cycles est donc libre dans un espace de dimension $N$. C'est une base.

**2. Optimalité par échange.** L'indépendance ne dit encore rien du poids total. Montrons qu'après chaque étape, les choix déjà faits peuvent figurer ensemble dans une base de poids minimal.

**Initialisation.** L'espace est fini et admet une base par Q2.1. Une base minimale existe donc et contient le préfixe vide.

**Choix de l'élément à échanger.** Supposons acquise une base minimale $B$ qui contient $C_1,\ldots,C_{i-1}$. Écrivons $C_i$ dans cette base. Dans le corps à deux éléments, tout coefficient non nul vaut 1. Si $F$ désigne la partie des éléments qui interviennent, on a

$$C_i=\sum_{D\in F}D$$

Appliquons $f_i$ aux deux membres. Il vient

$$\sum_{D\in F}f_i(D)=1$$

Un élément $D$ de $F$ au moins vérifie $f_i(D)=1$. Il ne peut être l'un des cycles du préfixe, sur lesquels $f_i$ s'annule. C'est un vecteur non nul de l'espace des cycles. D'après la décomposition de Q2.1, il est donc lui-même un cycle au sens du sujet. Il aurait pu être choisi à l'étape $i$. La règle de minimum permet d'écrire

$$w(C_i)\le w(D)$$

**Vérification de l'échange.** Retirons $D$ de $B$ et ajoutons $C_i$. Les anciens vecteurs autres que $D$ sont toujours présents. Le vecteur manquant se reconstruit grâce à son coefficient 1 dans le développement précédent.

$$D=C_i+\sum_{E\in F\setminus\{D\}}E$$

On engendre donc encore tout l'espace avec $N$ vecteurs. La nouvelle base a un poids au plus égal au minimum, donc égal à ce minimum. Elle contient le préfixe prolongé. Si $C_i$ était déjà dans $B$, l'échange le remplace simplement par lui-même.

Au rang $N$, le préfixe remplit à lui seul la base optimale. **La base renvoyée par `BaseMinimale1` est minimale**, même si plusieurs cycles étaient ex æquo lors de certains choix.

> [!METHODE]
> Pour justifier un algorithme glouton par échange, conserver une solution optimale compatible avec les choix déjà faits. Ici, le développement dans une base assure la possibilité de l'échange et la parité donne la comparaison des poids.

### Q2.3

> [!INDICATION]
> **1.** Écrire une équation homogène par cycle déjà choisi. Combien de coordonnées de cordes suffit-il de laisser disponibles pour qu'il y ait nécessairement une variable libre ?

> [!INDICATION]
> **2. (a)** Garder plusieurs supports candidats. Lorsqu'un nouveau cycle arrive, un des supports a avec lui un produit connu. S'en servir comme pivot pour corriger les autres.

> [!INDICATION]
> **2. (b)** Compter les couples formés d'une étape et d'un candidat encore à mettre à jour. Isoler dans ce décompte le travail consacré aux supports.

#### Solution

Dans toute cette question, les vecteurs des cycles sont disponibles au moment voulu. On exclut le coût de leur recherche.

**1. (a) Repartir du système d'équations.** Un support s'écrit avec $m$ bits. Seules ses $N$ premières coordonnées peuvent être non nulles. À l'étape $i$, il faut annuler les produits avec $i-1$ cycles. Comme $i\le N$, il suffit de laisser libres au départ les $i$ premières coordonnées et d'imposer zéro à toutes les autres.

Notons $H$ la matrice de taille $(i-1)\times i$ formée en tronquant les vecteurs $C_k$. On cherche une solution non nulle de $Hx=0$ pour ces seules coordonnées. Le rang de $H$ vaut au plus $i-1$. Il reste donc au moins une variable libre.

**Rappel de cours.** Échanger deux équations ou ajouter une équation à une autre conserve l'ensemble des solutions. Ici tout pivot non nul vaut 1. On peut éliminer les autres 1 de sa colonne par simple addition de lignes, au-dessus et en dessous du pivot.

```text
Support(C[1], …, C[i − 1])
    H ← copie des i premières coordonnées de chaque C[k] en ligne k
    r ← 0
    pour j de 1 à i faire
        chercher h entre r + 1 et i − 1 tel que H[h,j] = 1
        si un tel h existe alors
            r ← r + 1
            échanger les lignes r et h de H
            pivot[r] ← j
            pour k de 1 à i − 1 faire
                si k ≠ r et H[k,j] = 1 alors
                    H[k] ← H[k] + H[r]
    x ← tableau de m zéros
    f ← un indice de 1 à i absent de pivot[1..r]
    x[f] ← 1
    pour k de 1 à r faire
        x[pivot[k]] ← H[k,f]
    renvoyer x
```

Après $r$ pivots, chaque colonne pivot a un unique 1 sur la ligne correspondante. Les lignes encore disponibles ont des zéros dans toutes les colonnes déjà traitées. À la fin, ces lignes sont donc nulles.

Fixons la variable libre d'indice $f$ à 1, toutes les autres variables libres à 0. La ligne $k$ ayant son pivot en $j$ impose alors

$$x_j+H_{kf}=0$$

Comme l'opposé d'un bit est lui-même dans $\mathbb F_2$, l'affectation du pseudo-code vérifie cette ligne. La coordonnée libre choisie garantit que la sortie n'est pas vide, et les positions au-delà de $i$ valent toutes zéro. **La sortie est un support admissible.**

**1. (b) Coût.** La copie de $H$, la recherche de tous les pivots et celle d'une colonne libre peuvent se faire en $O(i^2)$. Pour chacun des pivots, on ajoute au plus $i-2$ fois une ligne de longueur $i$. L'élimination coûte donc $O(i^3)$. Il faut aussi initialiser les bits du résultat. Le coût d'un appel est **$O(m+i^3)$**.

On peut prendre le singleton $\{a_1\}$ pour le premier support. En sommant jusqu'à $N$ et en utilisant $N\le m$, on trouve successivement

$$T_{\text{supports}}=O(mN+N^4)$$

$$\boxed{T_{\text{supports}}=O(m^4)}$$

**2. (a) Réutiliser les calculs.** Après avoir choisi un nouveau cycle, une seule équation s'ajoute aux contraintes. Gardons pour l'étape $i$ une famille libre de candidats $R_i^{(i)},\ldots,R_N^{(i)}$ qui satisfont déjà toutes les contraintes précédentes.

Au départ, posons $R_j^{(1)}=\{a_j\}$. Ces vecteurs sont libres et il n'y a encore aucune équation. À l'étape $i$, prenons $S_i=R_i^{(i)}$. Le cycle $C_i$ choisi ensuite vérifie

$$\langle C_i,S_i\rangle=1$$

Pour un candidat d'indice $j>i$, le produit avec $C_i$ vaut soit 0, auquel cas on conserve ce candidat, soit 1, auquel cas on lui ajoute $S_i$. Ces deux règles s'écrivent en une seule formule.

$$\boxed{R_j^{(i+1)}=R_j^{(i)}+\langle C_i,R_j^{(i)}\rangle S_i}$$

**Orthogonalité.** Les deux vecteurs de la combinaison annulent tous les anciens cycles. Pour le nouveau, posons $b_j=\langle C_i,R_j^{(i)}\rangle$. On obtient

$$\langle C_i,R_j^{(i+1)}\rangle=b_j+b_j\langle C_i,S_i\rangle$$

Le membre de droite est la somme de deux bits identiques, donc vaut zéro.

**Liberté.** Rétablissons provisoirement le pivot $S_i$ dans la famille mise à jour. On retrouve chaque ancien candidat en lui ajoutant à nouveau $b_j S_i$, avec les coefficients déterminés avant transformation. Les opérations sont donc inversibles. La famille reste libre et le demeure quand on retire le pivot. Tous les vecteurs restants sont non nuls et n'utilisent toujours que des cordes. Ce sont bien des supports.

**Exemple sur trois cordes.** Reprenons les coordonnées de Q2.1. Supposons que les deux premiers cycles aient pour restrictions $(1,1,0)$ et $(0,1,1)$. Ces choix sont possibles, par exemple pour des poids tous nuls. On note ici uniquement les bits des cordes.

| Moment | Premier candidat | Deuxième candidat | Troisième candidat |
| --- | --- | --- | --- |
| Initialisation | $(1,0,0)$ | $(0,1,0)$ | $(0,0,1)$ |
| Après $C_1$ | choisi | $(1,1,0)$ | $(0,0,1)$ |
| Après $C_2$ | choisi | choisi | $(1,1,1)$ |

Le dernier vecteur a un produit nul avec chacun des deux cycles, puisque chaque intersection compte deux cordes. Il est aussi la solution non nulle que donnerait le système à deux équations de la première méthode.

**2. (b) Programme et nouveau coût.** La case `R[j]` contient la valeur courante du candidat. Le produit et l'addition se font sur $\mathbb F_2$. La fonction `CycleMinimal` cherche un cycle de poids minimal dont le produit avec le support fourni vaut 1. Son existence est garantie par Q2.1 et par finitude.

```text
BaseMinimale1(G, T)
    pour j de 1 à N faire
        R[j] ← vecteur d'incidence de {a_j}
    pour i de 1 à N faire
        S[i] ← R[i]
        C[i] ← CycleMinimal(G, S[i])
        pour j de i + 1 à N faire
            si produit(C[i], R[j]) = 1 alors
                R[j] ← R[j] + S[i]
    renvoyer C
```

À l'entrée de l'itération $i$, les cases à partir de $i$ vérifient les deux invariants précédents. La case choisie fournit donc le support exigé par l'énoncé. La dernière itération ne nécessite aucune mise à jour.

L'initialisation demande $O(mN)$ opérations. Au rang $i$, il reste $N-i$ candidats à tester. Chaque test coûte $O(m)$, de même que l'éventuelle addition. Le nombre de couples à traiter est $\binom N2$. Le coût total des supports est donc $O(mN^2)$, d'où

$$\boxed{T_{\text{supports}}=O(m^3)}$$

> [!PIEGE]
> Un candidat qui annule tous les cycles connus pourrait a priori être le vecteur nul. C'est la liberté de la famille restante qui exclut ce cas. Une preuve limitée aux produits scalaires laisserait cette condition du sujet sans justification.

### Q2.4

> [!INDICATION]
> **1.** Dessiner d'abord les deux copies de l'étoile de centre 1. Pour chacune des deux arêtes restantes de $G$, appliquer la règle des signes à ses deux extrémités.

> [!INDICATION]
> **2. (a) et (b)** Oublier les signes d'une chaîne et compter les passages sur chaque arête. Quelle information suffit à la fois pour connaître le signe final et pour retrouver des degrés pairs ?

> [!INDICATION]
> **2. (c) et 3.** Pour prouver l'égalité des minima, raisonner dans les deux sens. Après avoir projeté une chaîne, partir d'un cycle admissible quelconque et chercher une partie de celui-ci qu'on puisse parcourir dans le graphe signé.

#### Solution

**1. Les deux graphes.** Le graphe $G$ a six arêtes. Les quatre arêtes issues de 1 forment une étoile. En reliant 2 à 3 et 4 à 5, on obtient les deux triangles suivants.

```text
  2 ----- 3
   \     /
    \   /
      1
    /   \
   /     \
  4 ----- 5
```

Le support $S_i$ contient précisément les deux arêtes ajoutées à l'étoile. Pour passer de $G$ à $G_i$, on duplique chaque sommet. Un trait issu de 1 conserve le signe, tandis qu'un trait reliant 2 à 3 ou 4 à 5 change le signe.

Ainsi, après le trajet de $1^+$ à $2^+$, le passage par l'arête du support mène à $3^-$. On peut ensuite rejoindre $1^-$.

Le dessin suivant représente les quatre chaînes de $G_i$. Les quatre occurrences de `1+` désignent un même sommet, et il en va de même pour `1-`.

```text
1+ ---- 2+ ---- 3- ---- 1-
1+ ---- 3+ ---- 2- ---- 1-
1+ ---- 4+ ---- 5- ---- 1-
1+ ---- 5+ ---- 4- ---- 1-
```

Chaque sommet autre que les deux copies de 1 figure une seule fois à l'intérieur de ces chaînes. Il y a donc **10 sommets et 12 arêtes**. Chaque arête des deux dessins est de poids nul.

**2. (a) Projeter une chaîne.** La chaîne $\sigma$ va de $s^+$ à $s^-$. Une fois les signes retirés, elle décrit une chaîne fermée en $s$. Elle peut rencontrer plusieurs fois le même sommet et même traverser plusieurs fois une arête.

Soit $\nu_a$ le nombre de passages sur l'arête $a$ de $G$, dans un sens ou dans l'autre. Posons

$$C=\{a\in A\mid \nu_a\text{ est impair}\}$$

Il faut vérifier trois propriétés.

- **Parité des degrés.** À chaque sommet de la chaîne fermée, il y a autant d'arrivées que de départs, y compris au sommet initial. En comptant les passages avec leurs multiplicités, le degré est donc pair. Réduire chaque multiplicité modulo 2 conserve cette parité.
- **Produit avec le support.** Le signe bascule à chaque traversée d'une arête de $S_i$ et uniquement à ces traversées. Comme les signes de départ et d'arrivée sont opposés, le nombre total de basculements est impair. En supprimant les paires de passages, on conserve cette parité. Ainsi $\langle C,S_i\rangle=1$, ce qui exclut l'ensemble vide.
- **Poids.** Pour chaque arête, il reste au plus autant de passages qu'il y en avait. Comme les poids sont non négatifs, le poids ne peut augmenter.

La décomposition en cycles élémentaires de Q2.1 s'applique à $C$, qui est non vide et à degrés pairs. **On obtient bien un cycle de produit 1 avec $S_i$** et

$$\boxed{w(C)\le w(\sigma)}$$

**2. (b) Calcul des parités.** L'indice d'arête donné par `chaine` suffit. Si le bit de l'arête vaut 0, le passage le met à 1. S'il vaut 1, un passage supplémentaire le remet à 0.

```text
CycleProjete(chaine, m)
    C ← tableau de m zéros
    pour chaque k dans chaine faire
        C[k] ← 1 − C[k]
    renvoyer C
```

Initialement, aucun passage n'est compté. Après chaque lecture, le bit de chaque arête est la parité de son nombre de passages dans le préfixe lu. Le résultat est donc le vecteur d'incidence du cycle de (a).

Dans l'exemple, la chaîne signée $(1^+,4^+,1^+,2^+,3^-,1^-)$ commence par un aller-retour. L'arête $(1,4)$ reçoit deux inversions et disparaît. Il reste exactement les trois arêtes du triangle sur 1, 2 et 3.

L'initialisation écrit $m$ bits et la boucle exécute $\lambda$ inversions à coût constant. **Le coût est $\Theta(m+\lambda)$.**

**2. (c) Comparaison des minima.** Introduisons la meilleure distance dans le graphe signé,

$$\Delta=\min_{t\in S}\delta(t^+,t^-)$$

et notons $\mu$ le poids minimal d'un élément de $\mathcal C(G)$ ayant un produit 1 avec $S_i$. Un tel élément existe par Q2.1.

**De la chaîne au cycle.** Le cycle $C$ associé à la chaîne de poids $\Delta$ est admissible par (a). Ainsi $\mu\le w(C)$. La projection donne aussi $w(C)\le\Delta$.

**Du cycle à la chaîne.** Soit $D$ un élément admissible quelconque. Décomposons-le en cycles élémentaires disjoints en arêtes. Leurs produits avec le support ont pour somme 1 dans $\mathbb F_2$. Au moins l'un de ces cycles, noté $F$, a donc un produit 1. Puisque les poids sont non négatifs et les arêtes disjointes, $w(F)\le w(D)$.

Choisissons un sommet $t$ de $F$. En partant de $t^+$, parcourons les arêtes de $F$ dans l'ordre. À chaque étape, il existe exactement une copie de l'arête incidente au sommet signé courant. Le nombre de changements de signe est impair, donc on termine en $t^-$. Les copies ont les mêmes poids que les arêtes originales. Il s'ensuit que

$$\delta(t^+,t^-)\le w(F)$$

Le minimum sur tous les sommets est donc au plus $w(D)$ pour tout $D$ admissible. Ainsi $\Delta\le\mu$. En revenant aux deux inégalités du premier sens, on conclut

$$\boxed{w(C)=\mu}$$

En particulier, la valeur de cet optimum est $\Delta$.

> [!PIEGE]
> Le cycle élémentaire choisi dans $D$ n'a aucune raison de passer par un sommet fixé à l'avance. La possibilité de choisir son sommet $t$ explique le minimum sur toutes les paires de copies.

**3. (a) Calcul de $C_i$.** Chaque arête de l'arbre couvrant est extérieure au support. Il y a donc dans $G_i$ une copie de cet arbre sur les sommets positifs et une autre sur les sommets négatifs. Comme le support contient au moins une corde, on peut passer d'une copie à l'autre. Les distances considérées sont toutes finies.

On garde la chaîne associée à la meilleure distance rencontrée. La fonction reçoit le support courant sous le nom $H$.

```text
CycleMinimal(G, H)
    minimum ← +∞
    pour s de 1 à n faire
        (d, chaine) ← PlusCourteChaine(G, H, s)
        si d < minimum alors
            minimum ← d
            témoin ← copie de chaine
    renvoyer CycleProjete(témoin, m)
```

Après le passage au sommet $s$, on connaît la meilleure distance parmi les $s$ premières paires ainsi qu'une chaîne qui la réalise. Au terme de la boucle, la projection fournit le cycle voulu d'après 2. (c). Le test strict conserve la première chaîne en cas d'égalité, ce qui convient aussi lorsque tous les poids sont nuls.

On fait $n$ appels de coût $O(m+n\log n)$ chacun. Le tableau renvoyé par chaque appel est explicite. Son écriture coûte au moins sa longueur, donc sa copie n'augmente pas l'ordre de grandeur du coût. La projection finale ajoute l'initialisation de $m$ bits et une lecture de la meilleure chaîne. Au total, **un cycle coûte $O(nm+n^2\log n)$**.

**3. (b) Coût global.** Les $N$ recherches de cycles s'ajoutent au calcul des supports par la seconde méthode de Q2.3.

$$T_1=O(mN^2+Nnm+Nn^2\log n)$$

Le graphe a un arbre couvrant et au moins une corde, donc $m\ge n$. Par ailleurs $N\le m$. Le terme $Nnm$ est donc majoré par $m^3$, de même que le premier terme. Finalement,

$$\boxed{T_1=O(m^3+mn^2\log n)}$$

> [!METHODE]
> Pour traiter une contrainte de parité dans un problème de chemin, on peut attacher à chaque sommet un bit mémorisant la parité déjà obtenue. Ici, les signes jouent ce rôle et permettent d'utiliser directement l'algorithme de plus courte chaîne fourni.

### Q2.5

> [!INDICATION]
> **1.** Repérer la dimension commune du produit rectangulaire. Pour le système triangulaire, chercher une formule d'inversion qui n'appelle récursivement que l'inversion des deux blocs diagonaux.

> [!INDICATION]
> **2.** Corriger chaque $V_j$ par une combinaison des $U_\ell$. Écrire les conditions d'orthogonalité avec les nouveaux cycles, en réservant une colonne de coefficients à chaque $V_j$. Examiner ensuite la dernière coordonnée non nulle.

> [!INDICATION]
> **3.** Après avoir traité la première moitié des indices, quelles données faut-il conserver pour préparer la seconde ? Pour le coût, grouper les appels qui traitent le même nombre de supports.

#### Solution

On continue à choisir les cycles un à un par la méthode de Q2.4. L'accélération concerne les supports. On va regrouper les corrections de toute une famille de candidats pour les calculer par produits de matrices. On dispose de `MulMat`, qui multiplie deux matrices carrées de taille $p$ en $O(p^\omega)$, pour un exposant au moins égal à 2 et strictement inférieur à $2{,}39$.

**1. (a) Produit rectangulaire.** Les dimensions respectives des deux facteurs sont $p\times q$ et $q\times p$. On découpe la dimension commune $q$ en groupes de $p$ indices consécutifs. Si le dernier groupe est incomplet, on ajoute des colonnes nulles à $P$ et des lignes nulles à $Q$. Cela ne change aucun coefficient du produit.

Avec $b=\lceil q/p\rceil$, les blocs sont carrés et la règle du produit par blocs donne

$$PQ=\begin{pmatrix}P_1&\cdots&P_b\end{pmatrix}\begin{pmatrix}Q_1\\ \vdots\\ Q_b\end{pmatrix}$$

$$PQ=\sum_{h=1}^{b}P_hQ_h$$

Il faut $b$ appels à `MulMat` et $b-1$ additions de matrices. Les additions et le découpage coûtent $O(bp^2)$. Les produits coûtent $O(bp^\omega)$ et absorbent ces opérations. Comme $q\ge p$, on a $b\le 2q/p$. Ainsi

$$\boxed{T_{\text{produit}}=O(qp^{\omega-1})}$$

**1. (b) Résolution triangulaire.** On cherche à résoudre $PX=Q$ pour toutes les colonnes de $Q$ à la fois. Calculons d'abord l'inverse de $P$. Si sa taille n'est pas une puissance de deux, complétons-la par un bloc identité sur la diagonale jusqu'à la première puissance de deux supérieure. La taille augmente d'un facteur inférieur à 2 et l'inverse de départ se lit dans le bloc supérieur gauche de l'inverse complété.

Supposons la matrice triangulaire inférieure. Ses deux blocs diagonaux de demi-taille sont triangulaires à diagonale sans zéro. Ils sont donc inversibles. L'inverse peut se calculer par la formule

$$\begin{pmatrix}A&0\\ B&D\end{pmatrix}^{-1}=\begin{pmatrix}A^{-1}&0\\ -D^{-1}BA^{-1}&D^{-1}\end{pmatrix}$$

Pour la retrouver, écrivons $Y$ à la place du bloc inférieur gauche de l'inverse. Dans le produit de la matrice par son inverse, le bloc inférieur gauche doit être nul. On obtient

$$BA^{-1}+DY=0$$

Il suffit de multiplier à gauche par $D^{-1}$ pour trouver l'expression affichée. Le signe moins coïncide avec le signe plus dans le corps utilisé ici.

On inverse récursivement les deux blocs diagonaux jusqu'aux scalaires et l'on utilise deux produits pour former le bloc restant. Si $P$ est triangulaire supérieure, on inverse sa transposée par ce procédé, puis on transpose le résultat.

**Coût de la récursion.** Pour une taille $h$ puissance de deux, on obtient

$$I(h)\le 2I(h/2)+O(h^\omega)$$

À la profondeur $d$, les $2^d$ sous-problèmes sont de taille $h/2^d$. Hors appels récursifs, ils coûtent au total

$$O\bigl(h^\omega 2^{d(1-\omega)}\bigr)$$

La somme sur les profondeurs est géométrique de raison au plus $1/2$. L'inversion coûte donc $O(p^\omega)$. Le produit final par $Q$ est un dernier appel à `MulMat`. **On obtient $X=P^{-1}Q$ en $O(p^\omega)$**, même si $\omega=2$.

**2. (a) Corriger plusieurs supports.** Si $q=0$, la famille à renvoyer est vide. Supposons désormais $q$ positif. Les $U_\ell$ et les $V_j$ annulent déjà les $p$ premiers cycles. Toute combinaison de ces vecteurs conserve cette propriété. Pour chaque $j$, cherchons donc un support de la forme

$$W_j=V_j+\sum_{\ell=1}^{q}X_{\ell j}U_\ell$$

Il reste à annuler les produits avec les cycles $C_{p+1},\ldots,C_{p+q}$. Pour le cycle de rang $p+r$, la bilinéarité donne la condition

$$\langle C_{p+r},V_j\rangle+\sum_{\ell=1}^{q}\langle C_{p+r},U_\ell\rangle X_{\ell j}=0$$

Posons, pour des indices de 1 à $q$,

$$\boxed{P_{r\ell}=\langle C_{p+r},U_\ell\rangle}$$

$$\boxed{Q_{rj}=\langle C_{p+r},V_j\rangle}$$

La colonne $j$ de $X$ contient les coefficients utilisés pour corriger $V_j$. Comme l'opposé de $Q$ est $Q$ lui-même, les conditions précédentes s'écrivent ensemble

$$\boxed{PX=Q}$$

Lorsque $r<\ell$, le cycle $C_{p+r}$ précède celui associé au choix de $U_\ell$. Son produit avec $U_\ell$ est donc nul. Lorsque $r=\ell$, le produit vaut 1. La matrice $P$ est donc **triangulaire inférieure à diagonale unité**. Par exemple, pour trois supports, elle est de la forme

$$P=\begin{pmatrix}1&0&0\\ *&1&0\\ *&*&1\end{pmatrix}$$

Elle est inversible. Le système fournit donc une unique matrice de correction.

**Pourquoi les colonnes restent-elles des supports ?** Les combinaisons n'introduisent aucune arête de l'arbre. De plus, l'hypothèse sur la matrice $M$ assure que $V_j$ a un 1 en position $p+q+j$ et des zéros après cette position. Tous les $U_\ell$ sont nuls au-delà de $p+q$. Ils ne peuvent donc modifier ce dernier 1 ni les zéros qui le suivent.

**Les $W_j$ sont donc des supports orthogonaux aux $p+q$ premiers cycles.**

> [!PIEGE]
> Les lignes de $M$ numérotées de $p+1$ à $p+2q$ forment un bloc triangulaire supérieur. Pour déterminer l'orientation de $P$, placer les cycles en lignes et les supports en colonnes, puis vérifier ce qui se passe au-dessus de la diagonale.

**2. (b) Algorithme `MiseAJour`.** On utilise les $q$ derniers cycles parmi les $p+q$ cycles déjà choisis. Les $p$ autres contraintes sont automatiquement préservées.

Formons la matrice $D$ de taille $q\times m$. Sa ligne $r$ représente le cycle $C_{p+r}$. Les matrices $U$ et $V$ regroupent chacune une famille de supports, un par colonne.

```text
MiseAJour(D, U, V)
    P ← produit par blocs de D et U
    Q ← produit par blocs de D et V
    X ← solution du système triangulaire P X = Q
    découper U par blocs de q lignes
    pour chaque bloc B de U faire
        calculer B X par MulMat, en complétant B de zéros si nécessaire
        garder les lignes correspondant aux lignes initiales de B
    Z ← blocs de résultats empilés dans leur ordre
    renvoyer V + Z
```

Les deux premiers produits donnent exactement les coefficients de 2. (a). Les blocs empilés forment $UX$. Les colonnes renvoyées sont donc celles de $W=V+UX$.

| Opération | Justification du coût | Coût |
| --- | --- | --- |
| Calcul de $DU$ et $DV$ | Appliquer 1. (a) avec des blocs carrés de taille $q$ | $O(mq^{\omega-1})$ |
| Résolution de $PX=Q$ | Appliquer 1. (b) en taille $q$ | $O(q^\omega)$ |
| Calcul de $UX$ | Multiplier $\lceil m/q\rceil$ blocs par $X$ | $O(mq^{\omega-1})$ |
| Copies et addition de $V$ | Lire ou écrire $mq$ bits par matrice rectangulaire | $O(mq)$ |

Comme $q\le m$ et $\omega\ge 2$, les coûts de la résolution et de l'addition sont absorbés par ceux des produits rectangulaires. Le coût de l'appel est donc

$$\boxed{T_{\text{mise à jour}}=O(mq^{\omega-1})}$$

**3. (a) Organiser les appels.** L'hypothèse $N=2^\nu$ permet de diviser chaque bloc non réduit à un support en deux moitiés de même taille. Un appel `Traiter(p, r)` doit calculer les cycles d'indices $p+1$ à $p+r$. Les $p$ premiers sont connus.

Le tableau `R` sert d'abord à stocker les candidats puis à conserver, à chaque indice traité, le support utilisé pour le choix du cycle. Dans `MiseAJour`, les tranches de cycles sont lues en lignes et celles de supports en colonnes. On ne copie aucun préfixe extérieur au bloc courant.

```text
BaseMinimale2(G, T)
    pour j de 1 à N faire
        R[j] ← vecteur d'incidence de {a_j}

    procédure Traiter(p, r)
        si r = 1 alors
            C[p + 1] ← CycleMinimal(G, R[p + 1])
        sinon
            q ← r / 2
            Traiter(p, q)
            U ← R[p + 1 .. p + q]
            V ← R[p + q + 1 .. p + 2q]
            D ← C[p + 1 .. p + q]
            R[p + q + 1 .. p + 2q] ← MiseAJour(D, U, V)
            Traiter(p + q, q)

    Traiter(0, N)
    renvoyer C
```

**Exemple pour quatre supports.** On commence par choisir le cycle 1. On corrige le support 2 grâce au support 1, puis on choisit le cycle 2. On utilise alors les deux supports effectivement employés, y compris la version corrigée du deuxième, pour corriger ensemble les supports 3 et 4. Le choix du cycle 3 permet une dernière mise à jour du support 4 avant le choix final.

**3. (b) Correction.** L'invariant d'entrée de `Traiter(p, r)` concerne chaque indice $j$ du bloc.

- La dernière coordonnée non nulle de `R[j]` est la coordonnée $j$.
- Ce support annule les $p$ premiers cycles.

À la racine, les candidats sont les singletons des cordes et aucun cycle n'a encore été choisi. L'invariant est donc satisfait. Si $r=1$, l'appel à `CycleMinimal` effectue un choix autorisé par `BaseMinimale1`. Le support est conservé avec un produit 1 sur le cycle obtenu.

Pour un bloc de taille $2q$, on suppose la propriété de correction établie pour les blocs de taille $q$. La moitié gauche satisfait l'invariant d'entrée. Une fois traitée, elle conserve pour chaque $U_\ell$ un support orthogonal à tous les cycles d'indice strictement inférieur à $p+\ell$, de produit 1 avec le cycle de cet indice. Ses dernières positions non nulles sont restées celles qu'impose le sujet.

Les supports $V_j$ de droite n'ont pas bougé. Ils annulent toujours les $p$ premiers cycles. Toutes les hypothèses de `MiseAJour` sont donc satisfaites. Par 2. (a), on obtient l'invariant d'entrée de la moitié droite avec $p+q$ cycles connus. Le second appel récursif est donc correct à son tour et ne touche plus à la moitié gauche.

Les feuilles font ainsi dans l'ordre tous les choix d'une exécution de `BaseMinimale1`. La preuve par échange de Q2.2 montre que **`BaseMinimale2` renvoie une base de poids minimal**.

**Coût des feuilles.** Chacune des $N$ feuilles calcule un cycle par la méthode de Q2.4. On obtient

$$T_{\text{feuilles}}=O\bigl(Nn(m+n\log n)\bigr)$$

**Coût des mises à jour.** Fixons une puissance de deux $q$ entre 1 et $N/2$. Il y a $N/(2q)$ blocs de taille $2q$ au niveau correspondant. Leur coût cumulé est

$$T(q)=O(mNq^{\omega-2})$$

L'exposant $\omega-2$ est strictement inférieur à $1/2$. Comme $q\ge 1$, on peut majorer la puissance de $q$ par $\sqrt q$. Cette majoration donne une somme géométrique simple, valable aussi pour $\omega=2$. En sommant sur les puissances de deux, on utilise

$$\sum_{k=0}^{\nu-1}2^{k/2}=\frac{\sqrt N-1}{\sqrt 2-1}$$

Ainsi les mises à jour coûtent au total $O(mN^{3/2})$. L'initialisation des candidats en $O(mN)$ et la gestion des appels sont absorbées par cette borne. Pour $N=1$, la somme est vide et il ne reste que l'initialisation et une feuille.

**Retour aux paramètres du graphe.** On a $N\le m$. De plus, la simplicité du graphe donne $m\le\binom n2$, donc $\sqrt m\le n$. Ces deux observations permettent d'écrire

$$mN^{3/2}\le m^2\sqrt m$$

$$m^2\sqrt m\le m^2n$$

En majorant aussi $N$ par $m$ dans le coût des feuilles, on obtient la borne demandée.

$$\boxed{T_2=O(m^2n+mn^2\log n)}$$

> [!METHODE]
> Dans une récursion par blocs, multiplier le coût d'un appel par le nombre de blocs de même taille avant de sommer. Ici, le nombre de blocs double quand leur taille est divisée par deux. Le cas $\omega=2$ interdit de supposer que les coûts exacts des mises à jour décroissent strictement d'un niveau au suivant.

## Bilan

**Pour retrouver les preuves**, on peut repartir de trois questions.

- **Quelles arêtes déterminent le cycle ?** Les bits des cordes donnent toutes ses coordonnées dans la base fondamentale. Le seul sous-graphe de l'arbre à degrés pairs est vide.
- **Pourquoi le choix local préserve-t-il l'optimum ?** Le produit avec le support interdit la dépendance. Appliqué à un développement dans une base optimale, il désigne aussi un élément échangeable de poids suffisant.
- **Comment trouver le cycle demandé ?** Le signe mémorise la parité des traversées du support. La projection d'une chaîne et le relèvement d'un cycle élémentaire fournissent les deux comparaisons de poids.

**Pour retrouver les coûts**, séparer la production des cycles du calcul des supports. La Q1.3 fait payer à chaque cycle sa propre longueur. En partie 2, le calcul des cycles conserve le même coût dans les deux algorithmes. Le gain vient du regroupement des corrections de supports, particulièrement utile lorsque le graphe est dense.

Les points de cours à revoir en priorité sont le parcours en profondeur avec sa pile d'appels, le pivot de Gauss, le changement de base et le produit matriciel par blocs. Pour s'entraîner, on peut refaire la Q1.3 sur le graphe de Q1.2, puis retrouver le triangle de Q2.1 à partir des seules coordonnées de ses cordes.
