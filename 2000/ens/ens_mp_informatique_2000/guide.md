# ENS MP — Informatique 2000 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, commune aux ENS d’Ulm, de Lyon et de Cachan, est composée de 20 questions. La calculatrice est interdite. Le sujet demande des algorithmes à haut niveau et compte leurs opérations élémentaires. Les prérequis sont les parcours de graphes, les preuves par récurrence, l’exponentiation binaire, les automates finis et les opérations sur les mots.

- La partie I compare quatre façons de détecter un circuit strictement positif. Chaque méthode change le paramètre suivi par le calcul, de la longueur des chemins à la stabilité d’une relaxation. Les questions 1.1 à 1.3 s’enchaînent rapidement une fois fixée l’interprétation des coefficients.
- La partie II fait construire des transducteurs et calculer leurs sorties. Les questions 2.1 à 2.3 mobilisent des états qui mémorisent une parité, une phase ou une retenue. La question 2.4 fournit ensuite l’exemple repris en 3.8.
- La partie III établit un critère de séquentialité. Les questions 3.1, 3.3 et 3.5 permettent d’installer les outils avant les preuves sur les boucles et l’algorithme final. Les questions 3.6, 3.7 et 3.10 demandent davantage de rédaction.

On peut prévoir environ une heure pour la partie I, une heure pour la partie II, puis consacrer le reste à la partie III en gardant quelques minutes pour relire les invariants et les sorties finales. On note $\varepsilon$ le mot vide sur l’alphabet considéré. Les sorties des transducteurs sont des mots, et la distance compare leurs préfixes communs. Cherchez d’abord chaque question, puis utilisez les indications pour reprendre le raisonnement avant de lire la solution.

## Partie I — Algorithmique des graphes

Un parcours à partir d’un ensemble de sommets marque ceux qu’un chemin orienté peut atteindre. Un parcours dans le graphe renversé transforme une question de destination en une question de départ. Dans un calcul de poids maximal, $-\infty$ représente l’absence de chemin et le poids d’une concaténation est la somme des poids. Le chemin vide donne la possibilité de rester sur place pour un coût nul.

### Q1.1

> [!INDICATION]
> Distinguer les deux conditions qu’un sommet doit satisfaire pour rester après l’émondage.

> [!INDICATION]
> Transformer la recherche des sommets qui atteignent une destination fixée en un parcours depuis cette destination. Une fois les sommets marqués, relire la définition des arcs de l’émondé.

#### Solution

Parcourir le graphe depuis $i$ pour obtenir l’ensemble $S$ des sommets accessibles depuis $i$. Renverser les arcs, puis parcourir le graphe obtenu depuis $j$. On obtient l’ensemble $R$ des sommets depuis lesquels $j$ est accessible dans le graphe initial. Les sommets de départ de ces parcours sont marqués, ce qui prend en compte les chemins de longueur nulle.

L’ensemble des sommets de l’émondé est $S\cap R$. Un dernier balayage conserve chaque arc dont les deux extrémités appartiennent à cet ensemble, avec son identité dans le multigraphe.

Renversement, parcours et balayage demandent chacun au plus un nombre linéaire d’opérations en la taille du graphe. Le coût total est **$O(n+m)$, optimal dans le pire cas** puisque la sortie peut contenir tous les sommets et tous les arcs.

> [!METHODE]
> Dans un graphe orienté, l’ordre des extrémités compte. Une recherche depuis $j$ dans le graphe initial trouve les sommets que $j$ peut atteindre. En renversant les arcs, chaque chemin vers $j$ devient un chemin issu de $j$. Ce raisonnement se réutilise pour garder les états coaccessibles dans un automate.

### Q1.2

> [!INDICATION]
> Pour a), partir d’un circuit positif et examiner ce que permet une répétition de sommet avant le retour final.

> [!INDICATION]
> Pour b), interpréter le coefficient comme une information sur des chemins de longueur bornée. Décomposer un chemin en réservant au plus un arc pour son dernier morceau.

> [!INDICATION]
> Pour c), compter séparément le nombre de coefficients, le nombre de termes comparés par coefficient et le nombre d’étapes.

#### Solution

**a)** S’il existe un circuit de poids strictement positif, choisissons-en un de longueur minimale. Une répétition de sommet autre que la fermeture du circuit permettrait de le scinder en deux circuits non vides et plus courts. Leurs poids s’additionnent, donc l’un d’eux aurait un poids strictement positif. Le circuit minimal est ainsi élémentaire et sa longueur vaut au plus $n$. La réciproque est immédiate.

**b)** Pour $k\ge 1$, le coefficient $U_{ij}^{(k)}$ est le poids maximal d’un chemin de $i$ à $j$ de longueur au plus $k$, avec la valeur $-\infty$ si aucun chemin ne convient. Pour $k=1$, c’est la définition de $W$. Pour $k\ge 2$, on décompose tout chemin admissible en un préfixe de longueur au plus $k-1$ et un suffixe de longueur au plus un. Réciproquement, toute concaténation de deux tels chemins avec une extrémité commune est admissible. En maximisant sur cette extrémité $\ell\in N$, on retrouve la récurrence

$$
U_{ij}^{(k)}=\max_{\ell}\left(U_{i\ell}^{(k-1)}+W_{\ell j}\right).
$$

Un coefficient diagonal strictement positif correspond à un chemin fermé de poids strictement positif. Le chemin vide ayant un poids nul, ce chemin est un circuit. Par a), tout circuit strictement positif implique l’existence d’un tel coefficient pour une longueur limite au plus $n$. Puisque $U^{(n)}$ couvre toutes ces longueurs, **il suffit de tester si sa diagonale contient une valeur strictement positive**.

**c)** On construit $W$, puis on applique $n-1$ fois la récurrence. Chaque étape calcule $n^2$ coefficients en $O(n)$ opérations par coefficient. La construction de $W$ coûte $O(n^2+m)$, donc le coût total est **$O(n^4)$**. Si $n=0$, on répond directement « non ».

> [!PIEGE]
> L’invariant porte sur les longueurs au plus $k$. Le terme diagonal de $W$ permet de représenter un suffixe vide, et une boucle positive peut aussi contribuer à ce terme. Le test porte sur une valeur strictement positive, ce qui écarte le témoin trivial donné par le chemin vide.

### Q1.3

> [!INDICATION]
> Développer le même coefficient dans les deux parenthésages, en donnant des noms différents aux deux indices intermédiaires.

> [!INDICATION]
> Reprendre le dernier test de la question précédente. Chercher comment atteindre directement l’exposant dont il dépend à partir de son écriture binaire.

#### Solution

Soient $P$, $Q$ et $R$ de même dimension. Le coefficient $(i,j)$ de chacun des produits $(P\otimes Q)\otimes R$ et $P\otimes(Q\otimes R)$ est

$$
\max_{\ell,t\in N}\left(P_{i\ell}+Q_{\ell t}+R_{tj}\right).
$$

En effet, l’addition d’une valeur fixée commute avec un maximum fini, y compris avec les conventions sur $-\infty$. Le produit $\otimes$ est donc associatif. La matrice à diagonale nulle et à coefficients extradiagonaux $-\infty$ est son neutre. Par Q1.2, on a

$$
U^{(n)}=W^{\otimes n}.
$$

On calcule cette puissance par exponentiation binaire et on contrôle sa diagonale. Chaque carré ou multiplication coûte $O(n^3)$ et il y a $O(\log n)$ produits pour $n\ge 2$. On obtient **un algorithme en $O(n^3\log n)$**. Les cas $n=0$ et $n=1$ se traitent directement.

> [!METHODE]
> L’exponentiation binaire repose sur l’associativité. En lisant les bits de l’exposant de gauche à droite, une étape double la puissance courante par un carré, puis la multiplie par $W$ si le bit vaut un. On peut appliquer la même preuve à d’autres produits associatifs, y compris lorsque l’ordre des facteurs compte.

### Q1.4

> [!INDICATION]
> Donner un sens à l’indice $k$ en examinant le sommet commun aux deux termes que la récurrence additionne.

> [!INDICATION]
> Séparer les sens de l’équivalence. Pour partir d’un coefficient fini, construire un chemin témoin. Pour partir d’un circuit positif, choisir un circuit auquel on puisse appliquer des coupures sans passage intérieur répété.

#### Solution

On part de $V^{(0)}=W$. Pour $k$ de $1$ à $n$, on applique la récurrence

$$
V_{ij}^{(k)}=\max\left(V_{ij}^{(k-1)},V_{ik}^{(k-1)}+V_{kj}^{(k-1)}\right).
$$

Tout coefficient fini de $V^{(k)}$ est le poids d’un chemin de $i$ à $j$. C’est vrai pour $W$. À chaque étape, le premier terme conserve un chemin et le second concatène deux chemins en $k$. Ainsi, un coefficient diagonal strictement positif certifie l’existence d’un circuit strictement positif.

Réciproquement, $V_{ij}^{(k)}$ majore le poids de tout chemin de $i$ à $j$ dont les sommets intérieurs sont deux à deux distincts et appartiennent à $\{1,\ldots,k\}$. Pour $k=0$, ces chemins sont de longueur zéro ou un. Si $k$ n’est pas intérieur au chemin, la majoration résulte de $V_{ij}^{(k-1)}$. S’il l’est, on coupe le chemin en son unique passage intérieur par $k$ et on applique l’hypothèse de récurrence aux deux morceaux.

Un circuit élémentaire strictement positif fourni par Q1.2 a des sommets intérieurs deux à deux distincts. Son poids est donc majoré par le coefficient diagonal correspondant de $V^{(n)}$. **On calcule les $n$ couches en $O(n^3)$ et on teste la diagonale de la dernière.**

> [!PIEGE]
> Avec un circuit accessible de poids positif, répéter ce circuit peut rendre certains poids arbitrairement grands. Un coefficient calculé en un nombre fixé d’étapes a donc un autre rôle. Il suffit d’une part de savoir qu’il est réalisé par un chemin, et d’autre part qu’il détecte les circuits élémentaires visés.

### Q1.5

> [!INDICATION]
> Tenir compte du fait qu’une mise à jour est immédiatement visible au cours du même balayage. Chercher simultanément ce que représente une valeur et ce qu’elle majore après un nombre fixé de balayages.

> [!INDICATION]
> En l’absence de circuit positif, raccourcir les chemins en effaçant des portions fermées. Pour l’autre sens, additionner les inégalités qu’impliquerait l’échec du test final.

#### Solution

À tout instant, $\mathrm{valeur}[v]$ est le poids d’un chemin aboutissant en $v$ et dont le départ est quelconque. C’est vrai à l’initialisation grâce au chemin vide. Une mise à jour prolonge par l’arc considéré un chemin qui réalise la valeur courante au sommet de départ.

Après $t$ balayages, $\mathrm{valeur}[v]$ majore les poids de tous les chemins de longueur au plus $t$ aboutissant en $v$. Pour le démontrer par récurrence, considérons un chemin de longueur $t$ et son dernier arc $(u,v)$. Au début du $t$-ième balayage, la valeur en $u$ majore le poids de son préfixe. Les valeurs sont croissantes au cours du balayage, donc le traitement de $(u,v)$ assure la majoration voulue. Les chemins plus courts restent couverts par l’hypothèse de récurrence.

En l’absence de circuit strictement positif, effacer une portion fermée entre deux occurrences d’un sommet ne diminue pas le poids du chemin restant. Tout chemin est ainsi dominé par un chemin de longueur au plus $n-1$ aboutissant au même sommet. Après les $n$ balayages, les valeurs sont donc les poids maximaux des chemins aboutissant à chaque sommet. Aucun arc ne permet de les augmenter.

S’il existe un circuit strictement positif, il reste nécessairement un arc actualisable. Si aucun arc ne l’était, on aurait pour chaque arc

$$
\mathrm{valeur}[v]\ge \mathrm{valeur}[u]+\varphi(u,v).
$$

La somme de ces inégalités le long d’un circuit donnerait un poids inférieur ou égal à zéro. **Le dernier test détecte donc exactement les circuits strictement positifs.**

L’initialisation, les balayages et le test final coûtent respectivement $O(n)$, $O(nm)$ et $O(m)$. Le total est **$O(nm)$ pour $m\ge 1$**. Le cas sans arc donne « non » immédiatement si l’on teste d’abord si $E$ est vide.

> [!METHODE]
> Dans un balayage en place, un chemin de plusieurs arcs peut être découvert au cours du même tour si les arcs arrivent dans un ordre favorable. La preuve s’appuie donc sur la garantie « au moins tous les chemins courts ». Pour justifier l’arrêt, les valeurs stables servent de potentiel et leur contribution s’annule sur une boucle.

## Partie II — Transducteurs

Une transition lit exactement une lettre, mais peut émettre un mot de longueur quelconque, y compris le mot vide. La sortie complète d’un chemin réussi concatène la sortie initiale, les sorties d’arc et la sortie finale. Plusieurs chemins peuvent mener à la même sortie. Un tableau de transitions suffit à spécifier le graphe si l’on donne aussi les états initiaux, les états finaux et leurs sorties.

### Q2.1

> [!INDICATION]
> Établir l’information finie nécessaire pour décider en fin de lecture si un chemin doit accepter.

> [!INDICATION]
> Pour pouvoir commencer à émettre dès la première lettre, autoriser des choix initiaux distincts. Utiliser l’acceptation finale pour valider le choix selon la longueur effectivement lue.

#### Solution

On prend deux composantes disjointes. Pour chaque $x\in\{b,c\}$, la composante $x$ possède un état pair $P_x$ et un état impair $J_x$. Sur la lettre $a$, les deux états s’échangent et la transition émet $x$. Les états initiaux sont $P_b$ et $P_c$. Les états finaux sont $P_b$ et $J_c$. Les sorties initiales et finales sont toutes vides.

Après $k$ lettres, chaque composante est dans l’état de parité de $k$. **La composante $b$ accepte exactement les longueurs paires et émet $b^k$. La composante $c$ accepte exactement les longueurs impaires et émet $c^k$.** Pour le mot vide, seule la composante $b$ accepte et sa sortie est vide.

> [!METHODE]
> Le choix initial fixe la lettre de sortie, puis l’état encode la parité du préfixe lu. La contrainte sur l’état final filtre les choix initiaux. Cet exemple sépare déjà fonctionnalité et déterminisme de la machine. Chaque mot d’entrée possède une seule sortie valide, même si deux chemins le lisent en parallèle.

### Q2.2

> [!INDICATION]
> Repérer les moments où un chemin peut commencer à copier des lettres et celui où il cesse d’en copier.

> [!INDICATION]
> Traiter séparément le facteur vide et le cas d’un facteur qui se termine à la dernière lettre. Examiner quels états doivent pouvoir servir d’arrivée.

#### Solution

On prend trois états $P$, $D$ et $S$, qui signifient respectivement « avant le facteur », « dans le facteur » et « après le facteur ». Seul $P$ est initial et tous les états sont finaux, avec des sorties initiale et finales vides. Pour toute lettre $a\in A$, on prend exactement les transitions suivantes.

| Départ | Arrivée | Sortie sur $a$ |
|---|---|---|
| $P$ | $P$ | $\varepsilon$ |
| $P$ | $D$ | $a$ |
| $D$ | $D$ | $a$ |
| $D$ | $S$ | $\varepsilon$ |
| $S$ | $S$ | $\varepsilon$ |

Les lettres copiées forment un unique intervalle contigu, éventuellement vide si le chemin reste dans $P$. Tout facteur non vide est obtenu en restant dans $P$ jusqu’à sa première lettre, en copiant l’intervalle dans $D$ puis, si nécessaire, en ignorant la suite dans $S$. **La transduction obtenue donne exactement tous les facteurs.**

> [!PIEGE]
> Rendre $D$ final permet au facteur d’atteindre le bout du mot. L’arc qui mène à $S$ lit la première lettre après le facteur et doit donc l’ignorer. Rendre $P$ final suffit pour obtenir le facteur vide, même quand le mot d’entrée contient des lettres.

### Q2.3

> [!INDICATION]
> Écrire l’égalité de l’addition en colonne qui relie le chiffre fourni, le bit de résultat et les deux retenues.

> [!INDICATION]
> Traiter la retenue encore présente à la fin de la lecture. Pour changer de sens, réfléchir à ce que deviennent l’ordre des sorties et les deux sorties de bord lorsqu’on renverse un chemin.

#### Solution

On prend les états $0$ et $1$, qui représentent la retenue. L’état initial est $0$ avec sortie $\varepsilon$. Les deux états sont finaux, avec sorties $\varepsilon$ en $0$ et le chiffre $1$ en $1$.

| Retenue | Chiffre lu | Sortie | Nouvelle retenue |
|---|---|---|---|
| $0$ | $0$ | $0$ | $0$ |
| $0$ | $1$ | $1$ | $0$ |
| $0$ | $2$ | $0$ | $1$ |
| $1$ | $0$ | $1$ | $0$ |
| $1$ | $1$ | $0$ | $1$ |
| $1$ | $2$ | $1$ | $1$ |

Si $r_i$ est la retenue avant le chiffre $w_i$ et $s_i$ le bit émis, chaque transition vérifie

$$
w_i+r_i=s_i+2r_{i+1}.
$$

La somme de ces identités pondérées par $2^i$, avec $r_0=0$, donne

$$
n+m=\sum_{i=0}^k s_i2^i+2^{k+1}r_{k+1}.
$$

La sortie finale écrit le bit de poids fort supplémentaire si la retenue subsiste. Si elle est nulle, le dernier bit émis vaut $1$ puisque le chiffre $w_k$ est non nul. **La sortie est bien le miroir de la représentation binaire canonique de $n+m$.**

Pour obtenir le second transducteur, on renverse chaque arc et on prend le miroir de sa sortie. On échange les rôles des états initiaux et finaux en prenant le miroir de leurs sorties. Ici, les sorties d’arc et de bord sont inchangées par le miroir. Les états $0$ et $1$ deviennent initiaux, de sorties respectives $\varepsilon$ et $1$, et seul $0$ devient final, de sortie $\varepsilon$. Le renversement met les chemins réussis en bijection et inverse simultanément leur mot d’entrée et leur mot de sortie. **Le second transducteur lit $w$ et produit la représentation binaire de $n+m$.**

> [!METHODE]
> Après un préfixe de chiffres de poids faible, les bits déjà écrits représentent la somme partielle modulo la puissance de deux correspondant à la longueur lue. La retenue est exactement ce qui reste à reporter sur le chiffre suivant. Lors du renversement, une ancienne sortie finale devient une sortie initiale, placée avant les sorties d’arc.

### Q2.4

> [!INDICATION]
> Transcrire les flèches dans une table, en distinguant les flèches d’entrée et de sortie de celles qui lisent $a$.

> [!INDICATION]
> Comme l’alphabet de sortie est unaire, ne comparer que les longueurs. Chercher à les écrire comme un terme constant par arc plus une différence qui se télescope. Étudier ensuite les premiers retours à l’état final.

#### Solution

Les états initiaux sont $1$ et $4$, et le seul état final est $1$. Les trois sorties de bord sont vides. Chaque transition lit $a$.

| Départ | Arrivée | Sortie |
|---|---|---|
| $1$ | $2$ | $b$ |
| $1$ | $3$ | $b^3$ |
| $2$ | $3$ | $b^4$ |
| $2$ | $4$ | $b^3$ |
| $3$ | $4$ | $b$ |
| $4$ | $1$ | $b^2$ |

Dans l’ordre des états $1,2,3,4$, posons $h=(0,-1,1,0)$. Sur chaque arc de $p$ à $q$, la longueur de sortie est $2+h(q)-h(p)$. Le terme en $h$ se télescope le long d’un chemin réussi et s’annule entre ses deux extrémités. Sur l’entrée $a^k$, toute sortie réussie vaut donc $b^{2k}$. **Le transducteur est fonctionnel.**

Un premier retour à $1$ depuis $1$ a longueur $3$ ou $4$, et ces deux longueurs sont réalisables. Un chemin partant de $4$ doit d’abord suivre l’arc vers $1$. Avec $S=\{3r+4s:r,s\in\mathbb N\}$, les longueurs acceptées sont donc $S\cup(1+S)$. Elles incluent $0$, $1$ et les trois longueurs consécutives $3$, $4$, $5$. L’ajout de $3$ préserve l’acceptation, et $2$ n’est pas accepté. Pour $k\ne 2$, on a

$$
\boxed{f(a^k)=\{b^{2k}\}}.
$$

On a $f(a^2)=\varnothing$.

> [!METHODE]
> Pour trouver le potentiel, prendre $h(1)=0$ et soustraire une longueur de référence de deux sur chaque arc. Les deux arcs sortants de $1$ donnent les valeurs de $h$ en $2$ et $3$. On peut ensuite vérifier les autres arcs dans la table. Le calcul du domaine reste une question de chemins réussis, à traiter séparément.

### Q2.5

> [!INDICATION]
> Interpréter le carré d’une longueur comme un nombre de couples ordonnés. Trouver comment encoder chacun des deux choix dans le mot de sortie.

> [!INDICATION]
> Dans le cas unaire, majorer d’abord la longueur de chaque sortie à partir du nombre de transitions empruntées, puis en déduire combien de mots différents sont possibles.

#### Solution

On choisit quatre lettres de sortie distinctes $c_{\delta,\eta}$ indexées par $(\delta,\eta)\in\{0,1\}^2$. Les quatre états $(i,j)\in\{0,1\}^2$ indiquent si chacune de deux marques a déjà été posée. L’état initial est $(0,0)$ et l’état final est $(1,1)$, avec sorties de bord vides. Sur chaque lettre de l’alphabet d’entrée, pour chaque $(\delta,\eta)$ tel que $i+\delta\le 1$ et $j+\eta\le 1$, on va de $(i,j)$ à $(i+\delta,j+\eta)$ en émettant $c_{\delta,\eta}$.

Un chemin réussi pose chaque marque exactement une fois. Les deux marques peuvent être posées sur une même position. Chaque couple ordonné de positions donne un chemin réussi et le mot produit permet de relire le couple choisi. **Il y a donc exactement $|u|^2$ sorties**, y compris zéro pour l’entrée vide.

Si l’alphabet de sortie est unaire, notons $M$ la longueur maximale d’une sortie d’arc et $C$ la somme des longueurs maximales d’une sortie initiale et d’une sortie finale. Un chemin lisant une entrée de longueur $k$ emprunte exactement $k$ arcs, donc toute sortie a longueur au plus $Mk+C$. Un mot unaire est déterminé par sa longueur, d’où au plus $Mk+C+1$ sorties distinctes. **La croissance quadratique demandée est impossible sur un alphabet de sortie unaire.**

> [!PIEGE]
> Compter les chemins réussis ne suffit que si on sait relire le choix à partir de la sortie. Ici les deux coordonnées des lettres donnent les deux marques, y compris lorsqu’elles tombent ensemble. Dans le cas unaire, même un grand nombre de chemins ne crée qu’un mot par longueur distincte.

## Partie III — Transducteurs séquentiels

Un transducteur séquentiel lit l’entrée dans un unique état à chaque étape où son parcours est défini. Pour les machines non déterministes, le produit synchronisé compare deux parcours sur une même entrée. La déterminisation extrait ce que toutes les sorties possibles ont déjà en commun et conserve les suffixes encore incertains. Les hypothèses d’émondage et de sorties initiales vides seront utilisées dans les preuves. Dans les bornes sur les longueurs de sortie, le maximum d’un ensemble vide vaut zéro.

### Q3.1

> [!INDICATION]
> Relier un mot à son préfixe obtenu en supprimant la dernière lettre. Où deux trajets vers le mot vide se rejoignent-ils pour la première fois ?

> [!INDICATION]
> Pour tester la variation bornée, choisir des mots d’entrée voisins qui font changer la parité dans Q2.1. Faire varier leur longueur en gardant leur distance fixée.

#### Solution

Les mots forment un arbre enraciné en $\varepsilon$ lorsque l’on relie chaque mot non vide au mot obtenu en supprimant sa dernière lettre. Chaque sommet rejoint la racine et aucun cycle simple n’existe. Dans un tel cycle, un mot de longueur maximale devrait avoir deux voisins plus courts, alors qu’il n’en a qu’un.

L’unique chemin simple de $u$ à $v$ remonte jusqu’à $u\wedge v$, puis redescend jusqu’à $v$. Sa longueur est $|u|+|v|-2|u\wedge v|$. C’est donc la distance de l’arbre. Elle est positive ou nulle, nulle exactement pour $u=v$, symétrique et satisfait l’inégalité triangulaire par concaténation de chemins.

Pour $u_k=a^{2k}$ et $v_k=a^{2k+1}$, on a $d(u_k,v_k)=1$. Les sorties de Q2.1 sont $b^{2k}$ et $c^{2k+1}$, de préfixe commun vide. Ainsi

$$
d\bigl(f(u_k),f(v_k)\bigr)=4k+1.
$$

**La fonction de Q2.1 n’est pas à variation bornée.**

> [!METHODE]
> Dans l’arbre des préfixes, la distance se lit en comptant les lettres à retirer et celles à ajouter. Deux mots peuvent être de longueurs voisines et être très éloignés s’ils divergent dès la première lettre. Cette distinction explique pourquoi le contre-exemple utilise des sorties sur deux lettres différentes.

### Q3.2

> [!INDICATION]
> Représenter un couple de parcours simultanés par un chemin de couples d’états. Mettre sur chaque arc l’information numérique qui suffit à comparer les sorties unaires.

> [!INDICATION]
> Repérer quels circuits sont précédés d’un préfixe commun depuis deux états initiaux. Ramener le test sur leur poids à la détection de circuits positifs de la partie I.

#### Solution

On construit le graphe synchronisé sur $Q\times Q$. À deux transitions $p\xrightarrow{a\mid v}p'$ et $q\xrightarrow{a\mid w}q'$ de même lettre d’entrée, on associe un arc de $(p,q)$ à $(p',q')$, de poids $|v|-|w|$. On conserve les sommets accessibles depuis un couple d’états initiaux et les arcs du graphe induit. Les chemins de ce graphe correspondent aux paires de chemins de même entrée, et leur poids mesure l’écart des longueurs de sortie.

Sur un alphabet de sortie unaire, deux sorties non vides répétées à l’infini donnent toujours le même mot infini. Le jumelage demande donc seulement l’égalité des longueurs de sortie des boucles synchronisées précédées d’une entrée commune depuis deux états initiaux. **Le jumelage équivaut à la nullité du poids de tous les circuits du graphe accessible.**

Pour détecter un circuit de poids non nul, on cherche un circuit strictement positif avec les poids d’origine, puis avec leurs opposés, en appliquant Q1.4. Pour chacun des deux tests, on remplace les arcs parallèles par un arc du poids maximal pour le signe considéré. Ce maximum est atteint par un arc, donc chaque circuit du graphe simplifié peut être relevé avec le même poids. Réciproquement, le remplacement ne diminue aucun poids de circuit lors du test considéré.

Il y a au plus $n^2$ sommets et $|A|n^4$ arcs avant simplification, puisque $T$ associe au plus une sortie à un triplet $(p,a,q)$. La construction et l’accessibilité coûtent $O(|A|n^4+n^2)$ à partir des longueurs des sorties. Les deux tests matriciels coûtent **$O(n^6)$**. Cette borne globale s’entend à alphabet d’entrée fixé et avec les longueurs disponibles. Si ces paramètres ne sont pas fixés, on ajoute le coût de construction en $|A|$ et celui de lecture des sorties pour obtenir leurs longueurs.

> [!PIEGE]
> Un état accessible dans chaque coordonnée séparément peut être atteint par deux mots différents. Le produit impose qu’un même mot mène au couple. De plus, le maximum d’arcs parallèles utilisé pour le test avec les poids opposés doit être calculé à partir de ces poids opposés, afin de conserver les témoins du second signe.

### Q3.3

> [!INDICATION]
> Faire lire à la machine le plus long préfixe commun des deux entrées. Utiliser l’unicité de l’état initial et du chemin.

> [!INDICATION]
> Majorer le nombre de lettres émises après ce préfixe, en comptant aussi ce que la machine ajoute quand la lecture se termine.

#### Solution

Soit un transducteur séquentiel réalisant $f$. Notons $M$ la longueur maximale d’une sortie d’arc et $H$ la longueur maximale d’une sortie finale, avec maximum nul pour un ensemble vide. Pour deux mots $u,v$ du domaine, écrivons $u=xs$ et $v=xt$, avec $x=u\wedge v$. Les chemins réussis de $u$ et $v$ ont le même début jusqu’à la lecture de $x$, par unicité de l’état initial et des transitions sur chaque lettre.

Leurs sorties partagent donc le préfixe produit en lisant $x$. Au-delà de ce préfixe, elles ont des longueurs au plus $M|s|+H$ et $M|t|+H$. Par définition de la distance,

$$
d\bigl(f(u),f(v)\bigr)\le M\,d(u,v)+2H.
$$

**On peut prendre $K=Mk+2H$ pour une distance d’entrée au plus $k$.** En particulier, Q3.1 exclut la séquentialité de la fonction de Q2.1.

> [!METHODE]
> Pour appliquer la variation bornée, il suffit de disposer d’un préfixe de sortie commun, même s’il peut être prolongé. La taille des fragments restant à produire donne alors une majoration. Ici l’unicité du parcours fournit ce préfixe directement à partir du plus long préfixe commun des entrées.

### Q3.4

> [!INDICATION]
> Vérifier directement les deux conditions de séquentialité sur le transducteur qui commence par les chiffres de poids faible.

> [!INDICATION]
> Pour le sens usuel, rechercher deux mots qui diffèrent seulement près de leur fin, avec une retenue qui se propage dans un long préfixe. Vérifier que ces mots peuvent être obtenus à partir de deux opérandes positifs.

#### Solution

**La fonction de $\mathcal T_1$ est séquentielle.** L’état initial est unique et la retenue courante et le chiffre lu déterminent la transition. La sortie finale dépend de la seule retenue restante.

Pour $\mathcal T_2$, considérons $u_k=1^k0$ et $v_k=1^k2$, pour $k\ge 2$. Les deux entrées sont admissibles pour deux entiers strictement positifs. Pour $u_k$, on peut répartir les chiffres $1$ entre les deux opérandes, avec au moins un $1$ pour chacun. Pour $v_k$, les deux opérandes ont un bit d’unité égal à $1$ et les $k$ autres chiffres $1$ peuvent être attribués à un seul des deux.

On a $d(u_k,v_k)=2$. La première sortie est $1^k0$, car aucune retenue ne se produit. Dans le second cas, le $2$ produit une retenue propagée à travers les $k$ chiffres $1$, d’où la sortie $10^{k+1}$. Le préfixe commun des deux sorties est le seul chiffre $1$, donc

$$
d\bigl(f_{\mathcal T_2}(u_k),f_{\mathcal T_2}(v_k)\bigr)=2k+1.
$$

La variation n’est pas bornée pour ces entrées à distance $2$. Par Q3.3, **la fonction de $\mathcal T_2$ n’est pas séquentielle**.

> [!METHODE]
> La non-séquentialité est une propriété de la fonction réalisée. Elle se démontre en éliminant toute machine séquentielle possible, par exemple au moyen de Q3.3. Le simple constat que la machine obtenue en inversant les arcs a plusieurs états initiaux ne permettrait de conclure que sur cette machine.

### Q3.5

> [!INDICATION]
> Exprimer la distance lorsque deux mots commencent par un préfixe fixé. Dans le premier cas, remplacer $w_1w_2$ à l’aide des deux égalités fournies.

> [!INDICATION]
> Comparer les mots qui subsistent après suppression des préfixes communs, avec puis sans les sorties de boucle. Le second cas s’obtient par symétrie.

#### Solution

Pour tout préfixe commun fixé $z$, la distance est invariante par préfixage. En effet, le plus long préfixe commun de $zs$ et $zt$ est $z(s\wedge t)$, d’où

$$
d(zs,zt)=d(s,t).
$$

Dans le premier cas de l’énoncé, $w_1=v_1x$ et $xw_2=v_2x$, donc $w_1w_2=v_1v_2x$. On retire $v_1v_2$ dans la distance de gauche et $v_1$ dans celle de droite. Dans les deux cas, il reste $d(v_3,xw_3)$. Dans le second cas, on échange les familles $v$ et $w$ et on utilise la symétrie de la distance. On obtient

$$
\boxed{d(v_1v_2v_3,w_1w_2w_3)=d(v_1v_3,w_1w_3)}.
$$

> [!METHODE]
> La preuve met en évidence ce qui survit après retrait du même préfixe dans les deux mots. C’est pour cela que les suffixes $v_3$ et $w_3$ peuvent être arbitraires. Dans Q3.6, ils représentent toute la suite des chemins au-delà de la boucle effacée.

### Q3.6

> [!INDICATION]
> Observer les couples d’états successifs dans les deux chemins. Que se passe-t-il lorsque le même couple apparaît deux fois ?

> [!INDICATION]
> Couper chaque sortie en trois morceaux autour des boucles ainsi repérées. Examiner quel résultat permet de les enlever tout en contrôlant la distance avec les suffixes encore présents.

#### Solution

Suivons, dans $Q\times Q$, les couples d’états atteints après chaque préfixe de l’entrée commune des deux chemins. Si un couple se répète, les deux portions comprises entre ses occurrences sont des boucles de même entrée. Notons $v_2,w_2$ leurs sorties, $v_1,w_1$ les sorties avant les boucles et $v_3,w_3$ celles après les boucles.

Par jumelage, soit les deux sorties de boucle sont vides, soit on est dans l’un des cas de Q3.5. Dans les deux situations, effacer les deux boucles préserve la distance entre les sorties complètes. Les chemins abrégés partent toujours des mêmes états initiaux et lisent une même entrée, si bien que l’on peut recommencer.

Quand aucun couple d’états ne se répète, il reste au plus $n^2-1$ arcs par chemin. Les deux nouvelles sorties ont chacune une longueur au plus $(n^2-1)M$. Leur distance est au plus la somme de leurs longueurs, donc

$$
\boxed{d(v,w)\le 2n^2M}.
$$

> [!PIEGE]
> Une répétition dans un seul chemin ne permet de supprimer une boucle que sur ce chemin. Les entrées des chemins abrégés risqueraient alors de différer. Répéter le couple garantit une coupure aux mêmes positions dans les deux entrées et fournit les hypothèses du jumelage après chaque raccourcissement.

### Q3.7

> [!INDICATION]
> Dans un sens, appliquer Q3.6 aux préfixes de deux chemins réussis, arrêtés après la même portion d’entrée. Majorer ensuite ce qui est émis au-delà.

> [!INDICATION]
> Dans l’autre sens, répéter les deux boucles un même nombre de fois et prolonger chaque chemin jusqu’à un état final. Contrôler la distance des entrées indépendamment du nombre de répétitions.

> [!INDICATION]
> Pour les sorties de ces boucles répétées, étudier d’abord l’écart des longueurs. Étudier ensuite l’effet qu’aurait une première divergence dans les deux mots infinis.

#### Solution

**Le jumelage implique la variation bornée.** Soient $u$ et $v$ dans le domaine de $f$. On prend un chemin réussi pour chacun et on le coupe après $x=u\wedge v$. Les deux sorties de préfixe ont une distance au plus $2n^2M$ par Q3.6. La somme des longueurs des sorties ajoutées sur les suffixes d’entrée est au plus $M\,d(u,v)$. Chaque sortie finale ajoute au plus $H$ lettres, où $H$ est la longueur maximale des sorties finales. Ajouter un suffixe à un mot le déplace d’une distance égale à la longueur du suffixe. L’inégalité triangulaire donne

$$
d\bigl(f(u),f(v)\bigr)\le 2n^2M+M\,d(u,v)+2H.
$$

**La variation bornée implique le jumelage.** Prenons deux chemins d’entrée commune $u$ allant d’états initiaux à $p$ et $q$, avec sorties $v_1,w_1$, puis deux boucles en $p$ et $q$ de même entrée $z$, avec sorties $v_2,w_2$. Par coaccessibilité, fixons un prolongement jusqu’à un état final depuis chacun de $p$ et $q$. Notons $s,t$ leurs entrées et $\alpha,\beta$ leurs sorties, sortie finale comprise.

Pour tout entier $r\ge 0$, les entrées $uz^rs$ et $uz^rt$ sont dans le domaine et leur distance est au plus $|s|+|t|$. Les sorties correspondantes valent $v_1v_2^r\alpha$ et $w_1w_2^r\beta$ par fonctionnalité. Leur distance reste bornée quand $r$ varie. L’inégalité triangulaire, en retirant $\alpha$ et $\beta$, montre qu’il en est de même de $d(v_1v_2^r,w_1w_2^r)$.

Cette dernière distance majore l’écart en valeur absolue des longueurs. La bornitude impose donc $|v_2|=|w_2|$. Si cette longueur est nulle, le jumelage est acquis pour la paire de chemins. Si elle est strictement positive et si les deux mots infinis $v_1v_2^\omega$ et $w_1w_2^\omega$ diffèrent, leur première divergence borne la longueur du préfixe commun des mots finis à partir d’un certain $r$. Les longueurs des deux mots finis tendent alors vers l’infini et leur distance tend vers l’infini, ce qui est impossible. Les deux mots infinis coïncident. **Les deux conditions du jumelage sont ainsi vérifiées.**

> [!METHODE]
> Pour utiliser la variation bornée lors d’un pompage, faire croître la taille du préfixe commun de manière identique dans les deux entrées. Les prolongements finaux restent fixes. Sur les sorties, une pente non nulle de l’écart des longueurs ou une divergence à une position fixée suffit alors à contredire la borne.

### Q3.8

> [!INDICATION]
> Repartir de la table des transitions de Q2.4 avec un résidu vide pour chaque état initial. Sur la lettre $a$, prolonger chacun des couples possibles.

> [!INDICATION]
> Traduire l’extraction du plus long préfixe commun en un calcul sur les exposants de $b$. Pour chaque état obtenu, chercher quel résidu peut être émis à la fin de la lecture.

#### Solution

On note $(p,r)$ le couple formé de l’état $p$ et du résidu $b^r$. L’état initial est $D_0=\{(1,0),(4,0)\}$ avec sortie initiale vide. Depuis cet ensemble, la lecture de $a$ produit, avant extraction du préfixe commun, les couples $(1,2)$, $(2,1)$ et $(3,3)$. Le préfixe commun est $b$, d’où la première ligne du tableau.

| État | Couples après normalisation | Sortie sur $a$ | État atteint | Sortie finale |
|---|---|---|---|---|
| $D_0$ | $\{(1,0),(4,0)\}$ | $b$ | $D_1$ | $\varepsilon$ |
| $D_1$ | $\{(1,1),(2,0),(3,2)\}$ | $b^2$ | $D_2$ | $b$ |
| $D_2$ | $\{(2,0),(3,2),(4,1)\}$ | $b^3$ | $D_3$ | Indéfinie |
| $D_3$ | $\{(1,0),(3,1),(4,0)\}$ | $b$ | $D_4$ | $\varepsilon$ |
| $D_4$ | $\{(1,1),(2,0),(3,2),(4,1)\}$ | $b^2$ | $D_4$ | $b$ |

Pour chaque ligne, on ajoute la longueur de sortie de la transition d’origine à celle du résidu. La sortie sur $a$ correspond au minimum des longueurs ainsi obtenues et les nouveaux résidus s’obtiennent en retranchant ce minimum. Puisque seul $1$ est final avec sortie vide dans le transducteur d’origine, la sortie finale est le résidu associé à $1$ lorsqu’il figure dans l’ensemble.

**Le transducteur est séquentiel.** Il accepte exactement les longueurs autres que $2$. Il produit les longueurs de sortie $0$ et $2$ pour les entrées de longueurs $0$ et $1$. Pour une entrée de longueur $3$, il émet $1+2+3$ lettres. Pour une entrée de longueur $k\ge 4$, il émet $7+2(k-4)$ lettres sur les arcs puis une lettre en fin de lecture. On retrouve donc $b^{2k}$ sur tout mot accepté.

> [!METHODE]
> À la deuxième étape, $D_1$ donne avant normalisation les couples $(2,2)$, $(3,4)$ et $(4,3)$. Des chemins différents donnent ici les mêmes couples et on les fusionne. Le minimum est $2$, d’où la ligne de $D_1$. La même opération sur $D_4$ redonne exactement cet ensemble et ferme l’exploration.

### Q3.9

> [!INDICATION]
> Demander ce qui arriverait à la normalisation si tous les résidus commençaient par la même lettre.

> [!INDICATION]
> Reconstituer deux sorties de chemins en ajoutant devant leurs résidus tout ce qui a déjà été émis. Appliquer la borne de Q3.6 au couple de chemins ainsi choisi.

#### Solution

À l’état initial $q_0$, tous les résidus sont vides. Dans tout état construit par une transition, le préfixe commun maximal des sorties candidates a été retiré. Le préfixe commun de l’ensemble des résidus est donc vide. Pour un résidu $v$ non vide, si tous les résidus commençaient par la même lettre que $v$, cette lettre serait un préfixe commun. Il existe donc un résidu $w$ tel que $v\wedge w=\varepsilon$. Si $v$ est vide, on peut prendre $w=v$.

Pour une entrée $u$ menant à un état construit $q$, notons $g$ la concaténation des sorties déjà émises. Les couples $(p,v)$ de $q$ correspondent exactement aux chemins d’entrée $u$ issus d’un état initial, d’arrivée $p$ et de sortie $gv$. Cela se vérifie par récurrence. L’état initial représente les chemins vides. Une transition prolonge tous les chemins compatibles avec la lettre lue, puis transfère le préfixe commun de leurs sorties résiduelles dans la sortie émise.

Si $\mathcal T$ vérifie le jumelage, on applique Q3.6 aux chemins qui donnent $gv$ et $gw$. En supprimant le préfixe commun $g$ par Q3.5, on obtient $d(v,w)\le 2n^2M$. Comme $v\wedge w=\varepsilon$, on a

$$
\boxed{|v|\le 2n^2M}.
$$

L’alphabet $B$ est fini. Il n’existe qu’un nombre fini de mots jusqu’à cette longueur, donc un nombre fini de couples possibles et **un nombre fini d’états construits**.

> [!METHODE]
> La normalisation ne fait pas forcément apparaître un résidu vide lorsque l’alphabet contient plusieurs lettres. Deux résidus non vides qui commencent par des lettres différentes suffisent à exclure un préfixe commun non vide. Il suffit ainsi de trouver pour le résidu étudié un partenaire convenable, plutôt qu’un unique partenaire commun à tous.

### Q3.10

> [!INDICATION]
> Dans un état normalisé, se demander comment achever une sortie lorsqu’un couple contient un état final. Utiliser la fonctionnalité pour comparer les différents choix.

> [!INDICATION]
> Pour transformer la construction en décision, tirer de Q3.9 une limite vérifiable pendant l’exploration. Chercher également comment détecter que deux chemins représentent déjà des sorties incompatibles.

> [!INDICATION]
> Prouver l’arrêt sur toute entrée de l’algorithme en majorant le nombre d’états qui peuvent encore être explorés sans rejet.

#### Solution

Un état construit $q$ est rendu final si au moins un couple $(p,v)\in q$ a son état $p$ final dans $\mathcal T$. Sa sortie finale est le mot $vF(p)$. Tous les couples d’un même état $q$ proviennent, par l’invariant de Q3.9, de chemins relatifs à une même entrée $u$ menant à $q$ et partageant la sortie déjà émise $g$. Si deux de ces couples sont finaux, la fonctionnalité impose l’égalité des mots complets $gvF(p)$ et donc celle de leurs suffixes $vF(p)$. La sortie finale est bien définie.

La machine ainsi obtenue possède un unique état initial et au plus une transition par état et par lettre. Elle est finie par Q3.9. Tout chemin réussi du transducteur d’origine est représenté par un couple final après la lecture de son entrée. Inversement, tout couple final représente un tel chemin, et l’ajout de la sortie finale reconstitue sa sortie complète. **La machine est séquentielle et réalise $f_{\mathcal T}$.**

Pour décider et construire sur un transducteur donné, on l’émonde et on le met sous la forme à sorties initiales vides prescrite par le sujet. Si une sortie initiale est non vide, on crée une copie initiale de l’état correspondant, de sortie initiale vide. On y recopie les transitions sortantes vers leurs états d’arrivée d’origine, en préfixant l’ancienne sortie initiale à leurs sorties et à la sortie finale éventuelle. L’ancien état reste disponible comme état non initial. On ne garde ensuite que les états accessibles et coaccessibles. Après ce prétraitement, $n$ et $M$ se rapportent à la machine obtenue, avec $M=0$ en l’absence d’arcs.

On explore à partir de $q_0$ les états normalisés de la construction, en ne traitant qu’une fois chaque état découvert. On rejette dans l’un des trois cas suivants.

1. Un résidu dépasse $L=2n^2M$. La séquentialité est alors exclue par Q3.3, Q3.7 et Q3.9.
2. Deux résidus distincts sont associés au même état $p$ dans un ensemble atteint. Prolonger leurs deux chemins par un même chemin de $p$ vers un état final donne deux sorties distinctes pour une même entrée, par simplification du suffixe commun. Ce prolongement existe grâce à l’émondage.
3. Un ensemble atteint possède deux sorties finales candidates distinctes. C’est également un témoin de non-fonctionnalité.

Sans rejet, chaque ensemble exploré associe au plus un résidu à chacun des $n$ états. Il y a donc au plus $(1+\sum_{j=0}^{L}|B|^j)^n$ candidats, en comptant l’option où un état est absent. L’exploration termine et, si elle épuise les candidats accessibles, on retourne la machine construite. Elle est finie, déterministe sur l’entrée et équivalente par l’invariant de Q3.9. **L’algorithme répond donc « non » exactement quand aucune réalisation séquentielle n’existe.**

Si l’émondage ne laisse aucun état, la fonction est partout indéfinie. On la représente directement par un état initial sans transition ni état final, le représentant dégénéré de la fonction vide en dehors de la convention d’émondage.

> [!PIEGE]
> Une exploration sans borne peut produire de nouveaux résidus indéfiniment sur une instance négative. La preuve d’arrêt vient du seuil sur les longueurs et de la finitude de l’alphabet. Il faut aussi vérifier les sorties finales dans chaque ensemble, car des chemins de même entrée peuvent aboutir à des états finaux différents.

## Bilan

- En algorithmique des graphes, distinguer une valeur réalisée par un chemin, une borne sur une famille de chemins et un maximum exact. Ce vocabulaire rend les preuves de Q1.4 et Q1.5 plus précises. Refaire l’exponentiation binaire et le comptage des opérations de chaque récurrence.
- Pour construire un transducteur, donner au sens des états la forme d’un invariant sur les préfixes lus. Vérifier ensuite, séparément, le domaine, le mot vide et la sortie attachée à un état final. Les constructions par parité, mémorisation d’une retenue et changement de phase se réutilisent dans d’autres exercices sur les automates.
- Pour comparer deux calculs sur un même préfixe, utiliser un graphe de couples. Une répétition de couple permet de pomper ou d’effacer simultanément deux boucles. Dans une preuve par pompage, écrire les deux entrées et les deux sorties après répétition aide à contrôler la distance au bon endroit.
- Pour déterminiser, distinguer la sortie déjà garantie, les résidus mémorisés et la sortie finale. S’entraîner à refaire la première puis la dernière ligne du tableau de Q3.8. Dans l’algorithme général, relier chaque motif de rejet à un témoin concret ou à une condition nécessaire démontrée auparavant.
