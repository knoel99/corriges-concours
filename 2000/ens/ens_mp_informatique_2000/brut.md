# ENS MP — Informatique 2000 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve commune aux ENS d’Ulm, de Lyon et de Cachan dure quatre heures, sans calculatrice. Ses 20 questions portent sur la détection de circuits de poids strictement positif, la construction de transducteurs et la caractérisation des fonctions séquentielles. Les algorithmes sont décrits à haut niveau, comme le demande le sujet.

On note $\varepsilon$ le mot vide de l’alphabet considéré. On emploie $n$ et $m$ pour le nombre de sommets et d’arcs dans la première partie, puis $n$ pour le nombre d’états dans la troisième. Dans les bornes sur les longueurs de sortie, le maximum d’un ensemble vide vaut zéro.

## Partie I — Algorithmique des graphes

### Q1.1

#### Solution

Parcourir le graphe depuis $i$ pour obtenir l’ensemble $S$ des sommets accessibles depuis $i$. Renverser les arcs, puis parcourir le graphe obtenu depuis $j$. On obtient l’ensemble $R$ des sommets depuis lesquels $j$ est accessible dans le graphe initial. Les sommets de départ de ces parcours sont marqués, ce qui prend en compte les chemins de longueur nulle.

L’ensemble des sommets de l’émondé est $S\cap R$. Un dernier balayage conserve chaque arc dont les deux extrémités appartiennent à cet ensemble, avec son identité dans le multigraphe.

Renversement, parcours et balayage demandent chacun au plus un nombre linéaire d’opérations en la taille du graphe. Le coût total est **$O(n+m)$, optimal dans le pire cas** puisque la sortie peut contenir tous les sommets et tous les arcs.

### Q1.2

#### Solution

**a)** S’il existe un circuit de poids strictement positif, choisissons-en un de longueur minimale. Une répétition de sommet autre que la fermeture du circuit permettrait de le scinder en deux circuits non vides et plus courts. Leurs poids s’additionnent, donc l’un d’eux aurait un poids strictement positif. Le circuit minimal est ainsi élémentaire et sa longueur vaut au plus $n$. La réciproque est immédiate.

**b)** Pour $k\ge 1$, le coefficient $U_{ij}^{(k)}$ est le poids maximal d’un chemin de $i$ à $j$ de longueur au plus $k$, avec la valeur $-\infty$ si aucun chemin ne convient. Pour $k=1$, c’est la définition de $W$. Pour $k\ge 2$, on décompose tout chemin admissible en un préfixe de longueur au plus $k-1$ et un suffixe de longueur au plus un. Réciproquement, toute concaténation de deux tels chemins avec une extrémité commune est admissible. En maximisant sur cette extrémité $\ell\in N$, on retrouve la récurrence

$$
U_{ij}^{(k)}=\max_{\ell}\left(U_{i\ell}^{(k-1)}+W_{\ell j}\right).
$$

Un coefficient diagonal strictement positif correspond à un chemin fermé de poids strictement positif. Le chemin vide ayant un poids nul, ce chemin est un circuit. Par a), tout circuit strictement positif implique l’existence d’un tel coefficient pour une longueur limite au plus $n$. Puisque $U^{(n)}$ couvre toutes ces longueurs, **il suffit de tester si sa diagonale contient une valeur strictement positive**.

**c)** On construit $W$, puis on applique $n-1$ fois la récurrence. Chaque étape calcule $n^2$ coefficients en $O(n)$ opérations par coefficient. La construction de $W$ coûte $O(n^2+m)$, donc le coût total est **$O(n^4)$**. Si $n=0$, on répond directement « non ».

### Q1.3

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

### Q1.4

#### Solution

On part de $V^{(0)}=W$. Pour $k$ de $1$ à $n$, on applique la récurrence

$$
V_{ij}^{(k)}=\max\left(V_{ij}^{(k-1)},V_{ik}^{(k-1)}+V_{kj}^{(k-1)}\right).
$$

Tout coefficient fini de $V^{(k)}$ est le poids d’un chemin de $i$ à $j$. C’est vrai pour $W$. À chaque étape, le premier terme conserve un chemin et le second concatène deux chemins en $k$. Ainsi, un coefficient diagonal strictement positif certifie l’existence d’un circuit strictement positif.

Réciproquement, $V_{ij}^{(k)}$ majore le poids de tout chemin de $i$ à $j$ dont les sommets intérieurs sont deux à deux distincts et appartiennent à $\{1,\ldots,k\}$. Pour $k=0$, ces chemins sont de longueur zéro ou un. Si $k$ n’est pas intérieur au chemin, la majoration résulte de $V_{ij}^{(k-1)}$. S’il l’est, on coupe le chemin en son unique passage intérieur par $k$ et on applique l’hypothèse de récurrence aux deux morceaux.

Un circuit élémentaire strictement positif fourni par Q1.2 a des sommets intérieurs deux à deux distincts. Son poids est donc majoré par le coefficient diagonal correspondant de $V^{(n)}$. **On calcule les $n$ couches en $O(n^3)$ et on teste la diagonale de la dernière.**

### Q1.5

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

## Partie II — Transducteurs

### Q2.1

#### Solution

On prend deux composantes disjointes. Pour chaque $x\in\{b,c\}$, la composante $x$ possède un état pair $P_x$ et un état impair $J_x$. Sur la lettre $a$, les deux états s’échangent et la transition émet $x$. Les états initiaux sont $P_b$ et $P_c$. Les états finaux sont $P_b$ et $J_c$. Les sorties initiales et finales sont toutes vides.

Après $k$ lettres, chaque composante est dans l’état de parité de $k$. **La composante $b$ accepte exactement les longueurs paires et émet $b^k$. La composante $c$ accepte exactement les longueurs impaires et émet $c^k$.** Pour le mot vide, seule la composante $b$ accepte et sa sortie est vide.

### Q2.2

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

### Q2.3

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

### Q2.4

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

### Q2.5

#### Solution

On choisit quatre lettres de sortie distinctes $c_{\delta,\eta}$ indexées par $(\delta,\eta)\in\{0,1\}^2$. Les quatre états $(i,j)\in\{0,1\}^2$ indiquent si chacune de deux marques a déjà été posée. L’état initial est $(0,0)$ et l’état final est $(1,1)$, avec sorties de bord vides. Sur chaque lettre de l’alphabet d’entrée, pour chaque $(\delta,\eta)$ tel que $i+\delta\le 1$ et $j+\eta\le 1$, on va de $(i,j)$ à $(i+\delta,j+\eta)$ en émettant $c_{\delta,\eta}$.

Un chemin réussi pose chaque marque exactement une fois. Les deux marques peuvent être posées sur une même position. Chaque couple ordonné de positions donne un chemin réussi et le mot produit permet de relire le couple choisi. **Il y a donc exactement $|u|^2$ sorties**, y compris zéro pour l’entrée vide.

Si l’alphabet de sortie est unaire, notons $M$ la longueur maximale d’une sortie d’arc et $C$ la somme des longueurs maximales d’une sortie initiale et d’une sortie finale. Un chemin lisant une entrée de longueur $k$ emprunte exactement $k$ arcs, donc toute sortie a longueur au plus $Mk+C$. Un mot unaire est déterminé par sa longueur, d’où au plus $Mk+C+1$ sorties distinctes. **La croissance quadratique demandée est impossible sur un alphabet de sortie unaire.**

## Partie III — Transducteurs séquentiels

### Q3.1

#### Solution

Les mots forment un arbre enraciné en $\varepsilon$ lorsque l’on relie chaque mot non vide au mot obtenu en supprimant sa dernière lettre. Chaque sommet rejoint la racine et aucun cycle simple n’existe. Dans un tel cycle, un mot de longueur maximale devrait avoir deux voisins plus courts, alors qu’il n’en a qu’un.

L’unique chemin simple de $u$ à $v$ remonte jusqu’à $u\wedge v$, puis redescend jusqu’à $v$. Sa longueur est $|u|+|v|-2|u\wedge v|$. C’est donc la distance de l’arbre. Elle est positive ou nulle, nulle exactement pour $u=v$, symétrique et satisfait l’inégalité triangulaire par concaténation de chemins.

Pour $u_k=a^{2k}$ et $v_k=a^{2k+1}$, on a $d(u_k,v_k)=1$. Les sorties de Q2.1 sont $b^{2k}$ et $c^{2k+1}$, de préfixe commun vide. Ainsi

$$
d\bigl(f(u_k),f(v_k)\bigr)=4k+1.
$$

**La fonction de Q2.1 n’est pas à variation bornée.**

### Q3.2

#### Solution

On construit le graphe synchronisé sur $Q\times Q$. À deux transitions $p\xrightarrow{a\mid v}p'$ et $q\xrightarrow{a\mid w}q'$ de même lettre d’entrée, on associe un arc de $(p,q)$ à $(p',q')$, de poids $|v|-|w|$. On conserve les sommets accessibles depuis un couple d’états initiaux et les arcs du graphe induit. Les chemins de ce graphe correspondent aux paires de chemins de même entrée, et leur poids mesure l’écart des longueurs de sortie.

Sur un alphabet de sortie unaire, deux sorties non vides répétées à l’infini donnent toujours le même mot infini. Le jumelage demande donc seulement l’égalité des longueurs de sortie des boucles synchronisées précédées d’une entrée commune depuis deux états initiaux. **Le jumelage équivaut à la nullité du poids de tous les circuits du graphe accessible.**

Pour détecter un circuit de poids non nul, on cherche un circuit strictement positif avec les poids d’origine, puis avec leurs opposés, en appliquant Q1.4. Pour chacun des deux tests, on remplace les arcs parallèles par un arc du poids maximal pour le signe considéré. Ce maximum est atteint par un arc, donc chaque circuit du graphe simplifié peut être relevé avec le même poids. Réciproquement, le remplacement ne diminue aucun poids de circuit lors du test considéré.

Il y a au plus $n^2$ sommets et $|A|n^4$ arcs avant simplification, puisque $T$ associe au plus une sortie à un triplet $(p,a,q)$. La construction et l’accessibilité coûtent $O(|A|n^4+n^2)$ à partir des longueurs des sorties. Les deux tests matriciels coûtent **$O(n^6)$**. Cette borne globale s’entend à alphabet d’entrée fixé et avec les longueurs disponibles. Si ces paramètres ne sont pas fixés, on ajoute le coût de construction en $|A|$ et celui de lecture des sorties pour obtenir leurs longueurs.

### Q3.3

#### Solution

Soit un transducteur séquentiel réalisant $f$. Notons $M$ la longueur maximale d’une sortie d’arc et $H$ la longueur maximale d’une sortie finale, avec maximum nul pour un ensemble vide. Pour deux mots $u,v$ du domaine, écrivons $u=xs$ et $v=xt$, avec $x=u\wedge v$. Les chemins réussis de $u$ et $v$ ont le même début jusqu’à la lecture de $x$, par unicité de l’état initial et des transitions sur chaque lettre.

Leurs sorties partagent donc le préfixe produit en lisant $x$. Au-delà de ce préfixe, elles ont des longueurs au plus $M|s|+H$ et $M|t|+H$. Par définition de la distance,

$$
d\bigl(f(u),f(v)\bigr)\le M\,d(u,v)+2H.
$$

**On peut prendre $K=Mk+2H$ pour une distance d’entrée au plus $k$.** En particulier, Q3.1 exclut la séquentialité de la fonction de Q2.1.

### Q3.4

#### Solution

**La fonction de $\mathcal T_1$ est séquentielle.** L’état initial est unique et la retenue courante et le chiffre lu déterminent la transition. La sortie finale dépend de la seule retenue restante.

Pour $\mathcal T_2$, considérons $u_k=1^k0$ et $v_k=1^k2$, pour $k\ge 2$. Les deux entrées sont admissibles pour deux entiers strictement positifs. Pour $u_k$, on peut répartir les chiffres $1$ entre les deux opérandes, avec au moins un $1$ pour chacun. Pour $v_k$, les deux opérandes ont un bit d’unité égal à $1$ et les $k$ autres chiffres $1$ peuvent être attribués à un seul des deux.

On a $d(u_k,v_k)=2$. La première sortie est $1^k0$, car aucune retenue ne se produit. Dans le second cas, le $2$ produit une retenue propagée à travers les $k$ chiffres $1$, d’où la sortie $10^{k+1}$. Le préfixe commun des deux sorties est le seul chiffre $1$, donc

$$
d\bigl(f_{\mathcal T_2}(u_k),f_{\mathcal T_2}(v_k)\bigr)=2k+1.
$$

La variation n’est pas bornée pour ces entrées à distance $2$. Par Q3.3, **la fonction de $\mathcal T_2$ n’est pas séquentielle**.

### Q3.5

#### Solution

Pour tout préfixe commun fixé $z$, la distance est invariante par préfixage. En effet, le plus long préfixe commun de $zs$ et $zt$ est $z(s\wedge t)$, d’où

$$
d(zs,zt)=d(s,t).
$$

Dans le premier cas de l’énoncé, $w_1=v_1x$ et $xw_2=v_2x$, donc $w_1w_2=v_1v_2x$. On retire $v_1v_2$ dans la distance de gauche et $v_1$ dans celle de droite. Dans les deux cas, il reste $d(v_3,xw_3)$. Dans le second cas, on échange les familles $v$ et $w$ et on utilise la symétrie de la distance. On obtient

$$
\boxed{d(v_1v_2v_3,w_1w_2w_3)=d(v_1v_3,w_1w_3)}.
$$

### Q3.6

#### Solution

Suivons, dans $Q\times Q$, les couples d’états atteints après chaque préfixe de l’entrée commune des deux chemins. Si un couple se répète, les deux portions comprises entre ses occurrences sont des boucles de même entrée. Notons $v_2,w_2$ leurs sorties, $v_1,w_1$ les sorties avant les boucles et $v_3,w_3$ celles après les boucles.

Par jumelage, soit les deux sorties de boucle sont vides, soit on est dans l’un des cas de Q3.5. Dans les deux situations, effacer les deux boucles préserve la distance entre les sorties complètes. Les chemins abrégés partent toujours des mêmes états initiaux et lisent une même entrée, si bien que l’on peut recommencer.

Quand aucun couple d’états ne se répète, il reste au plus $n^2-1$ arcs par chemin. Les deux nouvelles sorties ont chacune une longueur au plus $(n^2-1)M$. Leur distance est au plus la somme de leurs longueurs, donc

$$
\boxed{d(v,w)\le 2n^2M}.
$$

### Q3.7

#### Solution

**Le jumelage implique la variation bornée.** Soient $u$ et $v$ dans le domaine de $f$. On prend un chemin réussi pour chacun et on le coupe après $x=u\wedge v$. Les deux sorties de préfixe ont une distance au plus $2n^2M$ par Q3.6. La somme des longueurs des sorties ajoutées sur les suffixes d’entrée est au plus $M\,d(u,v)$. Chaque sortie finale ajoute au plus $H$ lettres, où $H$ est la longueur maximale des sorties finales. Ajouter un suffixe à un mot le déplace d’une distance égale à la longueur du suffixe. L’inégalité triangulaire donne

$$
d\bigl(f(u),f(v)\bigr)\le 2n^2M+M\,d(u,v)+2H.
$$

**La variation bornée implique le jumelage.** Prenons deux chemins d’entrée commune $u$ allant d’états initiaux à $p$ et $q$, avec sorties $v_1,w_1$, puis deux boucles en $p$ et $q$ de même entrée $z$, avec sorties $v_2,w_2$. Par coaccessibilité, fixons un prolongement jusqu’à un état final depuis chacun de $p$ et $q$. Notons $s,t$ leurs entrées et $\alpha,\beta$ leurs sorties, sortie finale comprise.

Pour tout entier $r\ge 0$, les entrées $uz^rs$ et $uz^rt$ sont dans le domaine et leur distance est au plus $|s|+|t|$. Les sorties correspondantes valent $v_1v_2^r\alpha$ et $w_1w_2^r\beta$ par fonctionnalité. Leur distance reste bornée quand $r$ varie. L’inégalité triangulaire, en retirant $\alpha$ et $\beta$, montre qu’il en est de même de $d(v_1v_2^r,w_1w_2^r)$.

Cette dernière distance majore l’écart en valeur absolue des longueurs. La bornitude impose donc $|v_2|=|w_2|$. Si cette longueur est nulle, le jumelage est acquis pour la paire de chemins. Si elle est strictement positive et si les deux mots infinis $v_1v_2^\omega$ et $w_1w_2^\omega$ diffèrent, leur première divergence borne la longueur du préfixe commun des mots finis à partir d’un certain $r$. Les longueurs des deux mots finis tendent alors vers l’infini et leur distance tend vers l’infini, ce qui est impossible. Les deux mots infinis coïncident. **Les deux conditions du jumelage sont ainsi vérifiées.**

### Q3.8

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

### Q3.9

#### Solution

À l’état initial $q_0$, tous les résidus sont vides. Dans tout état construit par une transition, le préfixe commun maximal des sorties candidates a été retiré. Le préfixe commun de l’ensemble des résidus est donc vide. Pour un résidu $v$ non vide, si tous les résidus commençaient par la même lettre que $v$, cette lettre serait un préfixe commun. Il existe donc un résidu $w$ tel que $v\wedge w=\varepsilon$. Si $v$ est vide, on peut prendre $w=v$.

Pour une entrée $u$ menant à un état construit $q$, notons $g$ la concaténation des sorties déjà émises. Les couples $(p,v)$ de $q$ correspondent exactement aux chemins d’entrée $u$ issus d’un état initial, d’arrivée $p$ et de sortie $gv$. Cela se vérifie par récurrence. L’état initial représente les chemins vides. Une transition prolonge tous les chemins compatibles avec la lettre lue, puis transfère le préfixe commun de leurs sorties résiduelles dans la sortie émise.

Si $\mathcal T$ vérifie le jumelage, on applique Q3.6 aux chemins qui donnent $gv$ et $gw$. En supprimant le préfixe commun $g$ par Q3.5, on obtient $d(v,w)\le 2n^2M$. Comme $v\wedge w=\varepsilon$, on a

$$
\boxed{|v|\le 2n^2M}.
$$

L’alphabet $B$ est fini. Il n’existe qu’un nombre fini de mots jusqu’à cette longueur, donc un nombre fini de couples possibles et **un nombre fini d’états construits**.

### Q3.10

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

## Bilan

La partie I établit quatre coûts de détection, en passant de la borne sur la longueur à la puissance matricielle, puis à l’ajout de sommets intermédiaires et à la relaxation des arcs. Les deux dernières parties caractérisent la séquentialité par une contrainte sur des boucles synchronisées et par la variation bornée. Le préfixe commun extrait à chaque lecture et la borne sur les résidus donnent la construction effective.
