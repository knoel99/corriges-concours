# ENS MP — Informatique 2001 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve commune aux ENS d'Ulm, de Lyon et de Cachan dure quatre heures, sans calculatrice. Ses 38 questions portent sur les morphismes de mots et les L-systèmes. Les parties 1 et 2 étudient les itérations, leurs limites et le mot de Thue-Morse. La partie 3 compare les classes de systèmes selon les restrictions posées sur leurs morphismes. La partie 4 construit des mots sans carré et démontre que le mot de Thue-Morse est sans cube. Les algorithmes sont donnés à haut niveau, comme le demande le sujet.

## 1 Morphismes et L-systèmes

### Q1.1

#### Solution

En prenant la longueur de $f(\varepsilon)=f(\varepsilon)f(\varepsilon)$, on obtient $f(\varepsilon)=\varepsilon$. Pour un mot non vide, des applications successives de la définition donnent

$$f(x_1\cdots x_r)=f(x_1)\cdots f(x_r).$$

Réciproquement, cette formule, avec le produit vide égal à $\varepsilon$, définit un morphisme pour tout choix des images des lettres.

### Q1.2

#### Solution

L'échange des lettres $a$ et $b$ laisse $L(G_1)$ invariant. Conjuguons la substitution de $G_1$ par cet échange. Le morphisme obtenu $h$ envoie $a$ sur $bb$ et $b$ sur $a$. En échangeant aussi la lettre initiale, on obtient

$$\boxed{G_2=(A_2,h,b).}$$

Sa suite commence par $b,a,bb,aa,bbbb,aaaa$. Elle diffère de celle de $G_1$ dès le premier terme.

### Q1.3

#### Solution

Les cinq termes sont **a, ab, abba, abbabaab, abbabaabbaababba**. Soit $\iota$ le morphisme lettre-à-lettre qui échange $a$ et $b$. La vérification sur les deux lettres montre que $\iota$ commute avec $\theta$. En appliquant $\theta^n$ à $ab$, on obtient

$$\boxed{\theta^{n+1}(a)=\theta^n(a)\iota(\theta^n(a)).}$$

Chaque application de $\theta$ double la longueur, donc $|\theta^n(a)|=2^n$. Si un automate fini à $r$ états reconnaissait $L(T)$, on pourrait choisir un mot accepté de longueur $2^n>r$. Parmi les $r+1$ premiers états visités, deux coïncident. Répéter la boucle intermédiaire, de longueur $d$ avec $1\le d\le r$, donnerait un mot accepté de longueur strictement comprise entre $2^n$ et $2^{n+1}$. **Le langage n'est pas rationnel.**

### Q1.4

#### Solution

Pour le morphisme interne de $H$, $f^n(a)=ab^n$. Le morphisme externe transforme ce mot en $a^{n+1}$, donc **$L(H)=A_1^+$**.

Dans un D0L de langage $A_1^+$, l'axiome serait $a^k$ avec $k\ge 1$ et l'image de $a$ serait $a^m$ avec $m\ge 1$, puisque l'image de l'axiome appartient à $A_1^+$. Les longueurs des itérés seraient $km^n$. La présence de la longueur $1$ impose $k=1$. Si $m=1$, le langage est fini. Si $m\ge 2$, la longueur $m+1$ manque. **Un tel D0L n'existe pas.**

## 2 Mots infinis engendrés par L-systèmes

### Q2.1

#### Solution

Sur un alphabet fini, un langage infini contient des mots de longueur arbitrairement grande. Si $L$ engendre $y$ et $z$, tout rang $i$ est couvert par un préfixe commun de longueur supérieure à $i$. Ainsi $y=z$. Réciproquement, l'ensemble de tous les préfixes de $y$ contient un mot de chaque longueur et **engendre $y$**.

### Q2.2

#### Solution

Deux préfixes d'un même mot infini sont comparables pour l'ordre préfixe. Inversement, si $L$ est infini et ses mots deux à deux comparables, on définit $y_i$ comme la lettre de rang $i$ d'un mot de $L$ de longueur supérieure à $i$. Un tel mot existe par infinitude et les choix donnent la même lettre par comparabilité. Chaque mot de $L$ est alors préfixe de $y$.

### Q2.3

#### Solution

On prend $Q=(A_2,(a\mapsto ab,\ b\mapsto ab),a)$. Pour $n\ge1$, le mot d'indice $n$ vaut $(ab)^{2^{n-1}}$. Avec l'axiome $a$, tous ces mots sont des préfixes de **$(ab)^\omega$**, et leurs longueurs sont non bornées.

### Q2.4

#### Solution

Un morphisme préserve l'ordre préfixe. Si $u_0$ est préfixe de $u_1=f(u_0)$, les itérés sont emboîtés par ordre croissant et Q2.2 s'applique. Si $G$ engendre un mot infini, $u_0$ et $u_1$ sont comparables. Si $u_1$ était préfixe de $u_0$, tous les $u_{n+1}$ seraient préfixes de $u_n$. Leurs longueurs seraient bornées par $|u_0|$, ce qui rendrait le langage fini. **Le critère est donc que $u_0$ soit préfixe de $f(u_0)$.**

### Q2.5

#### Solution

On prend l'axiome $a$ et le morphisme sur $A_3$ donné par $a\mapsto b$, $b\mapsto c$ et $c\mapsto\varepsilon$. Les itérés sont $a,b,c,\varepsilon,\varepsilon,\ldots$. **$L(K_1)=\{a,b,c,\varepsilon\}$** est fini et n'engendre aucun mot infini.

### Q2.6

#### Solution

On prend l'axiome $a$ et le morphisme sur $A_3$ donné par $a\mapsto ab$, $b\mapsto c$ et $c\mapsto\varepsilon$. Les itérés sont $a,ab,abc,abc,\ldots$. **$L(K_2)=\{a,ab,abc\}$** est fini et n'engendre aucun mot infini.

### Q2.7

#### Solution

**Le système $G_1$ du sujet convient.** Son langage contient des mots de longueur arbitraire, mais les mots $a$ et $b$ n'ont aucun préfixe commun de longueur $1$. Ils ne sont donc pas préfixes d'un même mot infini.

### Q2.8

#### Solution

Dans $K_2$, $b$ disparaît en deux étapes et $c$ en une étape. La lettre $a$ est **la seule immortelle**, car son image contient $a$.

En itérant l'égalité $f(u_0)=u_0v$, on obtient, pour $n\ge 1$,

$$f^n(u_0)=u_0v f(v)\cdots f^{n-1}(v).$$

Si $v$ contient une lettre immortelle, chaque nouveau facteur $f^n(v)$ est non vide et les longueurs croissent strictement. Sinon, après le maximum des temps de disparition des lettres de $v$, toutes les images de $v$ sont vides. La suite stationne alors. Le cas $v=\varepsilon$ donne directement une suite constante. **L'infinitude équivaut à la présence d'une lettre immortelle dans $v$.**

### Q2.9

#### Solution

$N[x,y]$ compte les occurrences de $x$ dans $f(y)$. Au début de chaque tour, $M$ contient les lettres mortelles déjà traitées, $T$ des lettres mortelles en attente, et, pour chaque $y$ hors de $M\cup T$, $L[y]$ est le nombre d'occurrences dans $f(y)$ de lettres hors de $M$. Ce nombre est strictement positif à cet instant. L'initialisation place dans $T$ exactement les lettres d'image vide. Lors du transfert de $x$ de $T$ à $M$, la soustraction de $N[x,y]$ donne le nouveau compte. S'il tombe à zéro, $f(y)$ est formé de lettres de $M$. Toutes font partie de l'ensemble des mortelles, ce qui rend $y$ mortelle aussi.

À l'arrêt, toute lettre hors de $M$ a dans son image au moins une lettre hors de $M$. Par récurrence, ses images itérées contiennent toujours une telle lettre. **$M$ est donc exactement l'ensemble des lettres mortelles.**

L'initialisation de $N$ coûte $O(k^2)$ et son remplissage parcourt $m$ occurrences. Avec des tableaux booléens pour les appartenances et une pile pour les choix dans $T$, il y a au plus $k$ retraits, chacun suivi d'un balayage de coût $O(k)$. Le coût total est **$O(k^2+m)$**.

### Q2.10

#### Solution

Pour une longueur demandée $\ell\ge 0$, calculer $f(u_0)$ et tester si $u_0$ en est un préfixe. Si le test échoue, retourner « G n'engendre pas de mot infini » d'après Q2.4. Sinon, écrire $f(u_0)=u_0v$, calculer les lettres mortelles par Q2.9 et tester si $v$ contient une lettre immortelle. Si ce deuxième test échoue, retourner le même message par Q2.8.

Dans le cas restant, itérer $f$ à partir de $u_0$ jusqu'au premier mot de longueur au moins $\ell$. Les longueurs augmentent strictement, et les mots sont des préfixes de $W(G)$. **Retourner les $\ell$ premières lettres de ce mot.**

### Q2.11

#### Solution

Chaque lettre a pour image $ab$, donc tout mot infini a pour image $(ab)^\omega$. **$(ab)^\omega$ est l'unique point fixe**, et il est non trivial puisque $\zeta(a)\ne a$.

### Q2.12

#### Solution

Les mots $\eta^n(a)$ sont emboîtés et de longueurs strictement croissantes. Leur limite $s$ est fixe, car appliquer $\eta$ décale cette suite de préfixes. Puisque $\eta(b)=b$, **$s$ et $bs$** sont deux points fixes non triviaux.

Un point fixe non trivial contient un premier $a$, précédé de $j$ lettres $b$. En appliquant $\eta^n$ au préfixe $b^ja$, on obtient le préfixe $b^j\eta^n(a)$ du même point fixe. Par unicité de la limite, **les points fixes non triviaux sont exactement les $b^js$ pour $j\ge 0$**.

### Q2.13

#### Solution

Soit $ux$ le plus court préfixe de $y$ qui se termine par une lettre $x$ telle que $f(x)\ne x$. Toutes les lettres de $u$ sont fixes, donc $f(u)=u$. Comme $y=f(y)$ et que $f$ est non effaçant, $f(x)$ commence par $x$, d'où $f(x)=xv$ avec $v\ne\varepsilon$. On a alors $f(ux)=uxv$. Toutes les images itérées de $v$ restent non vides. Par Q2.8, les itérés de $ux$ ont des longueurs non bornées, et tous sont préfixes de $y$. **Le D0L $(A,f,ux)$ engendre $y$.**

Si aucune lettre n'est fixe, l'axiome $ux$ se réduit à $x$. Chaque lettre détermine ainsi au plus un point fixe non trivial, d'où la borne **$\operatorname{Card}(A)$**.

### Q2.14

#### Solution

Le système de Q2.3 engendre le mot périodique $(ab)^\omega$. Pour un mot ultimement périodique arbitraire $uv^\omega$, avec $v\ne\varepsilon$, choisir un alphabet interne $\{s,t\}$, l'axiome $s$ et le morphisme $s\mapsto st$, $t\mapsto t$. Le morphisme externe envoie $s$ sur $u$ et $t$ sur $v$. **Les sorties $uv^n$ engendrent $uv^\omega$.**

### Q2.15

#### Solution

Les mots $\theta^n(a)$ sont emboîtés, puisque $a$ est préfixe de $\theta(a)$, et leurs longueurs valent $2^n$. Ils engendrent $t$, qui satisfait $\theta(t)=t$ car l'application de $\theta$ décale la famille de préfixes. En lisant les deux lettres de $\theta(t_j)$, on trouve

$$t_{2j}=t_j.$$

$$t_{2j+1}=\iota(t_j).$$

Ainsi **$t_i$ vaut $a$ si le développement binaire de $i$ a un nombre pair de $1$, et $b$ sinon**. Il suffit de diviser successivement $i$ par $2$ et de lire les restes, en $O(\log(i+1))$ opérations pour $i\ge1$, avec $t_0=a$.

Si $t$ avait une période ultime paire $2p$, la lecture aux indices pairs donnerait la période ultime $p$. Après divisions successives, on aurait donc une période ultime impaire $2k+1$. En utilisant cette période d'abord au rang $2j$, puis au rang $2j+1$, on obtiendrait pour tout $j$ assez grand

$$t_j=\iota(t_{j+k}).$$

$$\iota(t_j)=t_{j+k+1}.$$

On aurait alors $t_{j+k}=t_{j+k+1}$ pour tout $j$ assez grand. Or chaque paire aux rangs $2r,2r+1$ est formée de lettres différentes. **$t$ n'est pas ultimement périodique.**

### Q2.16

#### Solution

Les morphismes $\psi\circ\mu$ et $\theta\circ\psi$ ont les mêmes images sur $a,b,c$, respectivement $abbaba$, $abba$ et $ab$. Par Q1.1, ils sont donc égaux. Il en résulte

$$\psi(\mu^n(a))=\theta^n(abb).$$

Le mot $abb$ est préfixe de $t$, et $\theta(t)=t$. Ainsi toutes les sorties sont des préfixes de $t$ et leurs longueurs valent $3\cdot 2^n$. **$W(T')=t$.**

### Q2.17

#### Solution

Les mots $f^{mnj}(u_0)$ pour $j\ge0$ appartiennent aux deux langages. Ils sont distincts, car une égalité entre deux termes conduirait à une répétition dans l'orbite de $u_0$ sous $f^m$. Une orbite qui se répète devient périodique et son langage est fini, alors que $G_m$ engendre un mot infini. La famille commune est donc infinie et formée de préfixes des deux mots. **$W(G_m)=W(G_n)$** par Q2.1.

## 3 Hiérarchie

### Q3.1

#### Solution

Soit $\sigma$ le morphisme $a\mapsto abccc$, $b\mapsto baccc$, et $\pi$ l'effacement des $c$. Le morphisme de $J_1$ est $\sigma\circ\pi$, avec $\pi\circ\sigma=\theta$. Pour $n\ge1$, son itéré sur $a$ vaut $\sigma(\theta^{n-1}(a))$. Ces mots, ainsi que $a$, sont préfixes de $w=\sigma(t)$ et de longueurs non bornées. Comme $\theta(t)=t$, on a $\pi(w)=t$. Les plages de $c$ de $w$ ont longueur exactement trois et séparent des paires $ab$ ou $ba$.

Supposons qu'un PD0L de morphisme $f$ engendre $w$. Alors $f(w)=w$, puisque les images des itérés forment encore des préfixes de longueurs non bornées. Le facteur $ccc$ donne le facteur $f(c)^3$ de $w$. Sa projection serait un cube de $t$ si $\pi(f(c))$ était non vide, ce qu'exclut la proposition 1. Comme $f$ est non effaçant et que les plages de $c$ ont longueur trois, **$f(c)=c$**.

Les facteurs $ccc\,ab\,ccc$ et $ccc\,ba\,ccc$ apparaissent tous deux, car $a$ et $b$ apparaissent dans $t$ après son premier rang. Leurs images montrent que $f(a)$ et $f(b)$ commencent et finissent par des lettres autres que $c$. Dans l'image du premier facteur, $f(a)$ commence juste après $ccc$, donc à la première position d'une paire. Dans l'image du second, $f(a)$ commence juste après la dernière lettre non $c$ de $f(b)$, donc à la deuxième position d'une paire. Si $f(a)$ avait une deuxième lettre, celle-ci devrait donc être à la fois différente de $c$ et égale à $c$. Ainsi $|f(a)|=1$, et le même argument vaut pour $b$. Le morphisme préserve alors les longueurs, ce qui empêche une génération infinie. **$W(J_1)\notin W_{A_3}(\mathrm{PD0L})$.**

Sur $A_2$, si une lettre est effacée, tout itéré à partir du rang $1$ est une puissance du mot $v$ image de l'autre lettre. Un langage infini impose $v\ne\varepsilon$ et des exposants non bornés. Le seul mot engendré possible est $v^\omega$. Il est engendré par le PD0L d'axiome $v$ envoyant chaque lettre sur $vv$. Si les deux lettres sont effacées, le langage est fini. Ainsi **aucun tel contre-exemple n'existe sur $A_2$**.

### Q3.2

#### Solution

Les sorties de $J_2$ sont des préfixes de $s=\varphi(t)$ de longueurs non bornées. Les facteurs $aa$ et $bb$ de $t$ donnent $a^4$ et $b^4$ dans $s$. Dans $s$, les lettres d'indices absolus $2i$ et $2i+1$ sont égales et les plages constantes ont longueur au plus quatre, par la proposition 1.

Supposons que $v^4$ soit facteur de $s$, avec $|v|\ge2$. Si $v$ est constant, la plage serait de longueur au moins huit. Sinon, une transition entre deux lettres différentes à l'intérieur de $v$ se répète à distance $|v|$. Toutes les transitions de $s$ se produisent après un indice impair, donc $|v|$ est pair. Lire les indices absolus pairs dans le facteur $v^4$ livre quatre répétitions d'un même mot non vide de $t$, ce qui contredit la proposition 1.

Si un D0L de morphisme $f$ engendrait $s$, tout facteur de $s$ apparaîtrait dans un itéré assez long. Son image apparaîtrait dans l'itéré suivant. En particulier, $f(a)^4$ et $f(b)^4$ seraient des facteurs, ce qui force $|f(a)|\le1$ et $|f(b)|\le1$. Les longueurs des itérés seraient bornées par celle de l'axiome. **$W(J_2)\notin W_{A_2}(\mathrm{D0L})$.**

### Q3.3

#### Solution

Considérons un système $H=(B,f,u_0,A,g)$ qui engendre un mot infini et dont $f$ est effaçant. Soit $B'$ l'ensemble des lettres d'image non vide. Cet ensemble est non vide, sans quoi toutes les sorties à partir du rang $1$ seraient vides. Soit $\pi$ le morphisme effaçant les lettres de $B\setminus B'$ et conservant celles de $B'$. Soit $h:B'^*\to B^*$ la restriction de $f$ aux mots sur $B'$. Alors $f=h\circ\pi$, et le système

$$H'=(B',\pi\circ h,\pi(u_0),A,g\circ h)$$

a pour sortie au rang $n$ le mot $g(f^{n+1}(u_0))$. En effet, par associativité, $h(\pi\circ h)^n\pi=(h\circ\pi)^{n+1}$. On perd au plus la première sortie, donc on conserve le mot infini engendré. De plus, si $g$ est non effaçant, $g\circ h$ l'est aussi.

On répète cette réduction, qui diminue strictement la taille de l'alphabet interne, jusqu'à obtenir une substitution interne non effaçante. Un D0L se lit comme un ND0L de morphisme externe identité. On obtient **$W_A(\mathrm{D0L})\subseteq W_A(\mathrm{NPD0L})$**. La réduction sur un ND0L ou un HD0L donne, avec les inclusions évidentes dans l'autre sens,

$$\boxed{W_A(\mathrm{ND0L})=W_A(\mathrm{NPD0L}).}$$

$$\boxed{W_A(\mathrm{HD0L})=W_A(\mathrm{HPD0L}).}$$

### Q3.4

#### Solution

Pour un HPD0L $(B,f,u_0,A,g)$, considérons le profil des ensembles $\operatorname{Alph}(f^n(x))$ pour $x\in B$. Le profil suivant s'obtient à partir du précédent en remplaçant chaque lettre présente par l'ensemble des lettres de son image et en prenant l'union. Cette suite déterministe à valeurs dans un ensemble fini est ultimement périodique. Prenons $N\ge1$ multiple d'une période et assez grand pour que les profils aux rangs $N$ et $2N$ coïncident.

Parmi les résidus modulo $N$, l'un, noté $r$, donne des sorties de longueurs non bornées. Posons $F=f^N$, $u=f^r(u_0)$ et $G=g\circ F$. Les sorties $G(F^n(u))$ sont les sorties originales aux rangs $r+N(n+1)$. Elles engendrent donc le même mot infini. Les mots $F(x)$ et $F^2(x)$ contiennent les mêmes lettres pour tout $x$. Ainsi $G(F(x))$ est vide si et seulement si $G(x)$ est vide.

Soit $C=\{x\in B:G(x)\ne\varepsilon\}$ et $\pi$ la projection qui efface les autres lettres. L'équivalence montre que $F$ envoie une lettre hors de $C$ sur un mot sans lettre de $C$ et une lettre de $C$ sur un mot qui en contient une. Ainsi $F_C=\pi\circ F|_{C^*}$ est non effaçant et $\pi\circ F=F_C\circ\pi$. La restriction $G_C$ de $G$ à $C^*$ est non effaçante et $G=G_C\circ\pi$. **Le NPD0L $(C,F_C,\pi(u),A,G_C)$ donne exactement les mêmes sorties que le système normalisé.**

### Q3.5

#### Solution

Partons d'un NPD0L $(B,f,u_0,A,g)$ qui engendre un mot infini. Pour chaque $x$, la suite des longueurs $|f^n(x)|$ est croissante au sens large. Si elle est bornée, l'orbite de $x$ est ultimement périodique, car elle évolue dans un ensemble fini. Sinon elle tend vers l'infini et $|g(f^n(x))|$ aussi. On choisit $p$ après toutes les prépériodes des orbites bornées, puis $N\ge1$ multiple de leurs périodes et assez grand pour avoir, pour toute lettre $x$,

$$|g(f^{p+N}(x))|\ge |g(f^p(x))|.$$

Posons $F=f^N$ et $G=g\circ f^p$. Pour un résidu $r$ modulo $N$, la famille des sorties $G(F^n(f^r(u_0)))$ a des longueurs non bornées, puisque les $N$ familles couvrent toutes les sorties à partir du rang $p$. Elle engendre le même mot infini.

Sur l'alphabet $\widetilde B=\{(x,i):x\in B,\ 1\le i\le |G(x)|\}$, le morphisme $E$ envoie $x$ sur $(x,1)\cdots(x,|G(x)|)$. Le codage lettre-à-lettre $c$ envoie $(x,i)$ sur la $i$-ième lettre de $G(x)$. Comme $|E(F(x))|\ge |G(x)|$, on découpe $E(F(x))$ en $|G(x)|$ blocs consécutifs non vides, qui sont les images des $(x,i)$ par le morphisme $\widetilde F$. On a $\widetilde F\circ E=E\circ F$ et $c\circ E=G$. **Le CPD0L d'axiome $E(f^r(u_0))$, de substitution $\widetilde F$ et de codage $c$ donne les sorties de la famille choisie.**

Pour $\varphi(t)$, prendre l'axiome $a_1a_2$, le codage $a_i\mapsto a$, $b_i\mapsto b$, et les images suivantes.

| Lettre | Image |
| --- | --- |
| $a_1$ | $a_1a_2$ |
| $a_2$ | $b_1b_2$ |
| $b_1$ | $b_1b_2$ |
| $b_2$ | $a_1a_2$ |

En prenant $E(a)=a_1a_2$ et $E(b)=b_1b_2$, les images de $E(a)$ et $E(b)$ sont respectivement $E(ab)$ et $E(ba)$. Le codage de $E(x)$ est $\varphi(x)$ pour les deux lettres.

### Q3.6

#### Solution

Les résultats de Q3.3 à Q3.5 et les inclusions du diagramme donnent **une classe commune aux six types CD0L, ND0L, HD0L, CPD0L, NPD0L et HPD0L**. En effet, HPD0L est inclus dans NPD0L, lui-même inclus dans CPD0L, et le passage de CPD0L à HPD0L est une inclusion du diagramme. Quant aux classes de la ligne supérieure, elles sont comprises entre CPD0L et HD0L, qui coïncident par Q3.3.

Un D0L ou un PD0L qui engendre un mot sur un alphabet plus petit peut se restreindre aux lettres effectivement présentes dans ce mot. L'axiome est un de ses préfixes, et toute lettre présente apparaît dans un itéré. Son image est donc formée de lettres qui apparaissent dans l'itéré suivant, lui-même préfixe du mot. Les contre-exemples de Q3.1 et Q3.2 restent ainsi valables dans des alphabets plus grands.

| Taille de $A$ | $W_A(\mathrm{PD0L})$ vers $W_A(\mathrm{D0L})$ | $W_A(\mathrm{D0L})$ vers la classe commune | $W_A(\mathrm{PD0L})$ vers la classe commune |
| --- | --- | --- | --- |
| $1$ | Égalité | Égalité | Égalité |
| $2$ | Égalité (Q3.1) | Inclusion stricte (Q3.2) | Inclusion stricte (Q3.2) |
| Au moins $3$ | Inclusion stricte (Q3.1) | Inclusion stricte (Q3.2) | Inclusion stricte (Q3.2) |

Pour une seule lettre $a$, le mot $a^\omega$ est engendré par le PD0L d'axiome $a$ et de substitution $a\mapsto aa$. Les flèches du diagramme entre les six classes communes sont toutes des égalités.

## 4 Mots sans carré, mots sans cube

### Q4.1

#### Solution

En binaire, l'absence de $aa$ et de $bb$ impose l'alternance. Un mot alterné de longueur au moins quatre commence par $(ab)^2$ ou $(ba)^2$. Les mots alternés de longueur au plus trois sont sans carré. Ainsi

$$\boxed{E^2(A_2)=\{\varepsilon,a,b,ab,ba,aba,bab\}.}$$

### Q4.2

#### Solution

Pour un mot de longueur $n$, parcourir les décalages $d$ de $1$ à $\lfloor n/2\rfloor$. Pour chaque décalage, balayer les indices $i$ de $0$ à $n-d-1$ en comptant le nombre courant d'égalités consécutives $w[i]=w[i+d]$, remis à zéro en cas de différence. Dès que le compte atteint $d$, retourner « w contient un carré ». En effet, $d$ égalités consécutives signifient que deux blocs adjacents de longueur $d$ sont identiques. Tout carré de racine de longueur $d$ produit ces égalités. Si aucun test n'aboutit, retourner « w est sans carré ».

Le balayage de chaque décalage coûte $O(n)$, d'où **$O(n^2)$ opérations et $O(1)$ espace auxiliaire**.

### Q4.3

#### Solution

Parcourir l'arbre des préfixes sans carré depuis $\varepsilon$. À chaque mot $u$ produit de longueur strictement inférieure à $\ell$, essayer chaque lettre $x\in A$. Le seul carré nouveau possible dans $ux$ se termine à sa dernière lettre. Pour le détecter, comparer les deux moitiés de chacun des suffixes de longueur paire. Si aucun n'est un carré, produire $ux$ et poursuivre depuis ce mot. Chaque mot sans carré est atteint une seule fois, depuis son préfixe privé de la dernière lettre, qui est lui-même sans carré.

Pour $\ell\ge1$, un essai coûte $O(\ell^2)$, car il y a $O(\ell)$ suffixes et chaque comparaison coûte $O(\ell)$. Il y a au plus $km$ essais pour $m$ mots produits. Le temps est donc **$O(k\ell^2m)$**. Pour $\ell=0$, retourner seulement $\varepsilon$.

### Q4.4

#### Solution

Aucun des mots $abc$, $ac$ et $b$ n'est préfixe d'un autre. En lisant une concaténation de ces mots de gauche à droite, le premier bloc complet est donc unique. On le retire et on recommence jusqu'à la fin, ce qui reconstitue un unique antécédent. **$\mu$ est injectif.**

### Q4.5

#### Solution

Dans $\mu(w)$, chaque $a$ commence un bloc $abc$ ou $ac$, et chaque $c$ termine un tel bloc. Aucun bloc ne finit par $a$ ni ne commence par $c$. Les facteurs $aa$, $cc$ et $aba$ sont donc impossibles. Un facteur $bb$ doit être formé de deux blocs $b$ consécutifs, car un $b$ dans $abc$ est précédé de $a$ et suivi de $c$. Il proviendrait de $cc$ dans $w$.

Enfin, le $b$ de $cbc$ ne peut être interne à $abc$, où il est précédé de $a$. S'il formait un bloc $b$, la lettre suivante serait au début d'un bloc et ne pourrait être $c$. **Pour $w\in V$, on a $\mu(w)\in V$.**

### Q4.6

#### Solution

Découpons une occurrence de $v$ selon les blocs $\mu(a)$, $\mu(b)$ et $\mu(c)$ de $\mu(w)$. Elle se compose d'un suffixe propre $x$ du bloc initial, d'images entières formant $\mu(y)$, puis d'un préfixe propre $z$ du bloc final. Les suffixes propres possibles sont $\varepsilon,c,bc$, et les préfixes propres possibles sont $\varepsilon,a,ab$. Si l'occurrence est entièrement dans un seul bloc et sans bloc entier, les facteurs autorisés sont $a,ab,c,bc$. Ils sont traités par un préfixe ou par un suffixe, avec $y=\varepsilon$. Dans tous les cas, $y$ est un facteur de $w$.

Le début de $v$ impose $x=c$ si $v$ commence par $c$, et $x=bc$ si $v$ commence par $bc$. Aucune image ne commence par $c$, et un bloc entier $b$ ne peut être suivi de $c$. Dans les autres cas $x=\varepsilon$, toute amorce $bc$ incomplète étant exclue par l'hypothèse $v\ne b$. Symétriquement, $z=a$ si $v$ finit par $a$, $z=ab$ s'il finit par $ab$, et $z=\varepsilon$ sinon. En effet, un bloc entier ne finit pas par $a$, et un bloc $b$ ne peut être précédé de $a$ à une frontière. Une fois $x$ et $z$ déterminés, l'injectivité de $\mu$ impose $y$. **Le triplet est unique.**

### Q4.7

#### Solution

Si le carré est $bb$, les deux $b$ sont des blocs entiers et donnent le carré $cc$ dans $w$. Sinon, écrire sa racine $v=x\mu(y)z$ selon Q4.6. L'unicité impose la même découpe aux deux occurrences de $v$. À leur jonction, soit $x=z=\varepsilon$ et on trouve $yy$ dans $w$, soit $z$ et $x$ sont tous deux non vides et $zx$ est un bloc entier. En effet, une coupure au milieu d'un bloc laisse un préfixe non vide à gauche et un suffixe non vide à droite. Dans le premier cas, $y\ne\varepsilon$ puisque $v\ne\varepsilon$.

Dans le second cas, écrivons $pyryq$ pour le facteur de $w$ qui va du bloc du suffixe extérieur $x$ au bloc du préfixe extérieur $z$, la lettre $r$ ayant pour image le bloc de la jonction. Les seuls cas sont les suivants.

| Coupure | Conséquence dans $pyryq$ |
| --- | --- |
| $a\mid bc$ | $r=a$ et $p=a$ puisque $bc$ est suffixe de $abc$ uniquement. On a le carré $ayay$. |
| $ab\mid c$ | $r=a$ et $q=a$ puisque $ab$ est préfixe de $abc$ uniquement. On a le carré $yaya$. |
| $a\mid c$ | $r=b$ et $p,q\in\{a,b\}$. Si $p=b$, on a $byby$. Si $q=b$, on a $ybyb$. Sinon, on a $aybya$. |

Ainsi **$w$ contient un carré ou un facteur $aybya$**.

### Q4.8

#### Solution

Si $y=\varepsilon$, le facteur $aybya$ vaut $aba$. Sinon, la première lettre de $y$ se trouve après $a$ dans la première occurrence de $y$ et après $b$ dans la seconde. L'absence de $aa$ et de $bb$ impose qu'elle soit $c$. De même, la dernière lettre de $y$ précède $b$ dans la première occurrence et $a$ dans la seconde, donc elle aussi vaut $c$. Le $b$ central est alors dans un facteur $cbc$. **Un facteur $aybya$ est impossible dans $V$.**

### Q4.9

#### Solution

Par Q4.5, $\mu$ préserve $V$. Si $w$ est dans $V$ et sans carré, Q4.7 et Q4.8 excluent tout carré dans $\mu(w)$. Ainsi $\mu$ préserve $V\cap E^2(A_3)$.

Le système **$G=(A_3,\mu,a)$** part d'un mot de cet ensemble. Comme $\mu(a)=abc$, le mot $\mu^{n+1}(a)$ prolonge $\mu^n(a)$ par $\mu^n(bc)$, qui est non vide. Son langage est donc infini et inclus dans $E^2(A_3)$. De plus, $W(G)$ est sans carré, puisque tout facteur fini apparaît dans un itéré.

### Q4.10

#### Solution

Le palindrome **$abacaba$** est sans carré. Il n'a aucune lettre double, ses facteurs de longueur quatre ont deux moitiés différentes, et il en va de même de $abacab$ et $bacaba$, ses seuls facteurs de longueur six. En ajoutant $a$, $b$ ou $c$ à droite, on obtient respectivement les suffixes carrés $aa$, $abab$ et $(abac)^2$. Par renversement, aucun ajout à gauche ne convient non plus.

Pour construire des mots indéfiniment prolongeables, fixons une longueur $n$. Dans le préfixe de $W(G)$ de longueur $n+2\ell$, prenons le facteur central de longueur $n$. Comme il n'existe qu'un nombre fini de mots de longueur $n$, l'un de ces facteurs est obtenu pour des valeurs de $\ell$ non bornées. En raccourcissant ses deux contextes, on obtient des prolongements sans carré de toute longueur. **Chaque longueur $n$ fournit ainsi un mot indéfiniment prolongeable.**

Pour obtenir des mots non prolongeables de longueurs non bornées, posons $Z_n=\mu^n(c)$ pour $n\ge2$. Montrons par récurrence que les facteurs de $Z_n^\omega$ appartiennent à $V$ et que ce mot périodique ne contient aucun carré dont la racine est de longueur strictement inférieure à $|Z_n|$. C'est vrai pour $Z_2=ac$. Le passage dans $V$ suit de Q4.5, en appliquant le résultat à un préfixe qui couvre le facteur considéré.

Si $vv$ est un carré dans $Z_{n+1}^\omega=\mu(Z_n^\omega)$, la preuve de Q4.7 donne un carré $rr$ dans $Z_n^\omega$ tel que $|\mu(r)|=|v|$. En effet, dans le cas $v=b$, on prend $r=c$. Lorsque les morceaux $x,z$ sont vides, on prend $r=y$. Dans les autres cas, le carré de Q4.7 a pour racine $ey$ ou $ye$, où $e$ est la lettre centrale d'image $zx$. L'autre possibilité, le facteur $aybya$, est exclue par Q4.8. La longueur de l'image de la racine est alors $|\mu(y)|+|zx|$, soit $|v|$. Par hypothèse de récurrence, la racine dans $Z_n^\omega$ a au moins $|Z_n|$ lettres. Un facteur de longueur $|Z_n|$ de ce mot contient exactement un tour du bloc périodique, à une rotation près. Son image a longueur $|Z_{n+1}|$. Ainsi $|v|\ge|Z_{n+1}|$, ce qui conclut la récurrence.

L'identité suivante donne la croissance des longueurs le long des indices pairs.

$$Z_{n+2}=\mu^n(a)Z_n.$$

Pour $n$ pair et $n\ge4$, $Z_n$ commence par $abcac$, préfixe de $\mu^2(a)$, et finit par $Z_4=abcacbac$. Dans $Z_n^\omega$, entre le $b$ d'indice $1$ et le $b$ à la même position au tour suivant, les lettres forment un mot $U_n$. Celui-ci commence par $cac$ et finit par $aca$. Le facteur **$U_nbU_n$** est sans carré, car sa longueur $2|Z_n|-1$ est strictement inférieure à deux fois la longueur minimale d'une racine de carré dans $Z_n^\omega$.

L'ajout de $b$ à l'une ou l'autre extrémité complète un carré de racine de longueur $|Z_n|$. À gauche, l'ajout de $a$ donne le préfixe $acac$, celui de $c$ le préfixe $cc$. À droite, l'ajout de $a$ donne le suffixe $aa$, celui de $c$ le suffixe $acac$. **Les mots $U_nbU_n$ sont non prolongeables et leurs longueurs ne sont pas bornées.**

### Q4.11

#### Solution

Soit $z=W(A_3,\mu,a)$, sans carré par Q4.9. Par Q2.16, $t=\psi(z)$. Les images de $\psi$ sont $abb$, $ab$ et $a$. Chaque $a$ dans $t$ marque donc un début de bloc, et le nombre de $b$ jusqu'au $a$ suivant identifie de façon unique la lettre de $z$.

Supposons que $v^3$ soit un facteur de $t$, avec $v$ non vide. Le mot $v$ contient un $a$, car un cube de $b$ donnerait au moins trois $b$ consécutifs. Repérons le premier $a$ dans chacune des trois copies de $v$. Les deux facteurs compris entre ces trois frontières, en incluant la frontière de départ et en excluant celle d'arrivée, sont égaux par périodicité du cube. Chacun est une concaténation non vide de blocs entiers de $\psi$. Le décodage donne alors deux facteurs non vides, égaux et consécutifs dans $z$, soit un carré. Cette contradiction prouve que **le mot de Thue-Morse est sans cube**.

## Bilan

Les préfixes emboîtés et les longueurs non bornées permettent de construire une limite unique. La mortalité des lettres décide si le suffixe ajouté à chaque itération entretient la croissance. Dans la hiérarchie, la réduction d'alphabet, le passage à une puissance et la subdivision des lettres transforment les systèmes tout en conservant le mot engendré. Enfin, le décodage à partir des frontières des blocs permet de ramener les répétitions binaires aux carrés ternaires.
