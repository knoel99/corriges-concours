# ENS MP — Mathématiques-informatique 2007 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de quatre heures étudie les **groupes libres**. Les parties 1 à 3 construisent le produit de deux mots par réduction. Les parties 4 et 5 portent sur le rang et la conjugaison. Les parties 6 et 7 donnent un algorithme de calcul d’une base d’un sous-groupe finiment engendré. La partie 8 réalise des groupes libres à l’aide de matrices et de séries formelles.

On note $1$ le mot vide. La barre échange chaque lettre avec son inverse formel et renverse l’ordre des lettres d’un mot. On distingue la concaténation $uv$ du produit réduit $u\odot v$. Les algorithmes sont décrits par leur principe, conformément à l’énoncé.

## 1 — Préliminaires

### Q1.1.1

#### Solution

Posons $\psi=\varphi^{-1}$. Comme $\varphi(1_M)=1_N$, on a $\psi(1_N)=1_M$. Pour $s,t\in N$, prenons leurs antécédents respectifs $x,y$. Par définition du morphisme,

$$\varphi(x\odot y)=s\otimes t.$$

L’unicité de l’antécédent donne

$$\boxed{\psi(s\otimes t)=\psi(s)\odot\psi(t)}.$$

**La réciproque est un morphisme.**

### Q1.1.2

#### Solution

En appliquant $\varphi$ aux deux produits de $x$ et de son inverse, on obtient

$$\varphi(x)\otimes\varphi(x^{-1})=1_N,$$

$$\varphi(x^{-1})\otimes\varphi(x)=1_N.$$

L’unicité de l’inverse dans $N$ donne $\boxed{\varphi(x^{-1})=\varphi(x)^{-1}}$.

### Q1.2.1

#### Solution

Le produit vide donne $1_M$ et les produits à un facteur donnent les éléments de $R$. Par associativité, multiplier deux produits finis revient à concaténer leurs listes de facteurs. Ainsi $R^*$ est un sous-monoïde contenant $R$.

Tout sous-monoïde contenant $R$ contient le produit vide puis, par récurrence sur le nombre de facteurs, tous les produits finis d’éléments de $R$. **Le plus petit de ces sous-monoïdes est donc $R^*$.**

### Q1.2.2

#### Solution

Posons $S=R\cup R^{-1}$. Le sous-monoïde $S^*$ est stable par passage à l’inverse puisque, pour des facteurs dans $S$,

$$(s_1\cdots s_k)^{-1}=s_k^{-1}\cdots s_1^{-1}$$

et que chaque $s_i^{-1}$ appartient à $S$. Le neutre est son propre inverse. Tout sous-groupe contenant $R$ contient $S$, donc $S^*$ par Q1.2.1. **Le sous-groupe engendré par $R$ est $(R\cup R^{-1})^*$.**

## 2 — Mots réduits

### Q2.1

#### Solution

Chaque suppression d’un facteur $c\bar c$ diminue la longueur de deux. On peut donc effectuer au plus $\lfloor |u|/2\rfloor$ suppressions. En poursuivant tant qu’une suppression est possible, **on aboutit à un mot réduit**, éventuellement en zéro étape.

Pour le mot de l’énoncé, les espaces ci-dessous séparent des groupes de lettres afin de repérer les positions d’origine.

$$u=ab\bar a a\,\bar b\bar b aa\,b\bar b\bar a\bar a\,aab\bar b\,\bar a ab.$$

En numérotant les lettres dès 1, on supprime les couples de positions dans l’ordre donné par la liste suivante.

$$L=\bigl((3,4),(2,5),(9,10),(8,11),(7,12),(15,16),(14,17)\bigr).$$

Les positions $1,6,13,18,19$ subsistent. On obtient le mot réduit

$$\boxed{v=a\bar b aab}.$$

### Q2.2

#### Solution

Si les deux suppressions portent sur les mêmes positions, on prend $z=x$ puisque $x=y$. Si elles portent sur deux paires disjointes, chacune reste possible après l’autre. Supprimer les deux donne le même mot $z$ dans les deux ordres.

Enfin, deux paires distinctes qui se chevauchent forment nécessairement un facteur $c\bar c c$. Chacune des suppressions le remplace par $c$, donc $x=y$. **Dans tous les cas, on atteint un même mot depuis chacun des deux successeurs en au plus une étape.**

### Q2.3

#### Solution

L’existence résulte de Q2.1. Raisonnons par récurrence forte sur la longueur de $u$. Si $u$ est réduit, notamment s’il est de longueur zéro ou un, il est son seul descendant réduit.

Sinon, soient deux réductions complètes, de premiers successeurs $x$ et $y$. Par Q2.2, ils ont un descendant commun $z$. Réduisons $z$ jusqu’à un mot réduit $t$. Celui-ci est accessible depuis $x$ et depuis $y$, tous deux strictement plus courts que $u$. L’hypothèse de récurrence appliquée à chacun impose que les deux réductions initiales se terminent en $t$. **Le réduit de $u$ est unique.** On le note $\rho(u)$.

### Q2.4

#### Solution

On parcourt le mot de gauche à droite avec une pile initialement vide. Pour chaque lettre $c$, si le sommet est $\bar c$, on dépile ce sommet et on passe à la lettre suivante. Dans tous les autres cas, on empile $c$.

Après chaque lecture, le mot de la pile, du fond au sommet, est le réduit du préfixe lu. C’est vrai au départ. Quand on ajoute une lettre au préfixe déjà réduit, la seule suppression possible implique la lettre ajoutée et le sommet. Si elle a lieu, il reste un préfixe réduit de l’ancienne pile. Sinon le nouveau mot est réduit. Q2.3 justifie donc l’invariant et le résultat final.

À coût constant par lettre, le temps est **$\Theta(n)$** et l’espace de pile **$O(n)$** pour $n=|u|$. Le temps est optimal en ordre de grandeur pour une sortie explicite, puisque $a^n$ conserve ses $n$ lettres.

## 3 — Groupes libres

### Q3.1

#### Solution

Une suite de suppressions dans un facteur reste possible en présence d’un préfixe et d’un suffixe. L’unicité du réduit entraîne, pour tous mots $p,q,r$,

$$\rho(p\,\rho(q)\,r)=\rho(pqr).$$

Pour lire l’identité de la question sur des mots quelconques, on y emploie la formule $x\odot y=\rho(xy)$. En réduisant d’abord $vw$, puis dans un autre calcul $uv$, on trouve

$$u\odot(v\odot w)=\rho(uvw),$$

$$(u\odot v)\odot w=\rho(uvw).$$

La loi est donc associative sur $F(A)$. Le mot vide est neutre car la réduction fixe les mots réduits. Si $u$ est réduit, $\bar u$ l’est aussi, puisqu’une paire inverse dans l’un en donnerait une dans l’autre. Les mots $u\bar u$ et $\bar u u$ se réduisent au mot vide par suppressions successives à la jonction. Ainsi **$F(A)$ est un groupe** et

$$\boxed{u^{-1}=\bar u}.$$

### Q3.2

#### Solution

Supposons que $A$ contienne deux lettres distinctes $a,b$. Les mots $ab$ et $ba$ sont alors réduits et distincts. Si $A=\{a\}$, tout mot réduit est une puissance entière de $a$ et le produit additionne les exposants. Les alphabets étant non vides, **$F(A)$ est commutatif exactement lorsque $|A|=1$.**

### Q3.3

#### Solution

Prolongeons $\varphi$ aux lettres barrées par $\widetilde\varphi(\bar a)=\varphi(a)^{-1}$ et gardons $\widetilde\varphi(a)=\varphi(a)$. À tout mot associons le produit ordonné

$$P(c_1\cdots c_k)=\widetilde\varphi(c_1)\cdots\widetilde\varphi(c_k),$$

avec $P(1)=1_G$. Supprimer une paire inverse ne modifie pas ce produit, donc $P(\rho(u))=P(u)$. Pour deux mots réduits, il en résulte

$$P(u\odot v)=P(u)P(v).$$

La restriction de $P$ à $F(A)$ est un morphisme qui prolonge $\varphi$. Tout prolongement morphique prend les mêmes valeurs sur les inverses par Q1.1.2, puis sur chaque mot, produit de ses lettres. **Le prolongement $\varphi_F$ existe et est unique.**

### Q3.4

#### Solution

Une bijection $f:A\to B$ et sa réciproque se prolongent par Q3.3 en morphismes entre les groupes libres correspondants. Les deux composées fixent chacune les lettres de leur alphabet de départ. Par unicité du prolongement, elles sont les identités. Ainsi

$$\boxed{F(A)\simeq F(B)}.$$

## 4 — Rang d’un groupe libre

### Q4.1

#### Solution

Pour $B=A$, l’inclusion de $A$ dans $F(A)$ induit l’identité. Donc **$A$ est une base**.

Soient $\varphi:B\to X$ et $\psi:C\to X$ deux bijections. La bijection $f=\varphi^{-1}\circ\psi$ de $C$ sur $B$ induit un isomorphisme par Q3.4. Par égalité sur les générateurs,

$$\psi_F=\varphi_F\circ f_F.$$

Ainsi $\psi_F$ est un isomorphisme si et seulement si $\varphi_F$ en est un. **La condition dépend seulement de $X$.**

### Q4.2.1

#### Solution

Dans les calculs de groupe, on omet le symbole $\odot$. Comme $x=ab\bar a$ et $y=ab$, on a $xa=y$, d’où

$$\boxed{a=x^{-1}y},$$

$$\boxed{b=y^{-1}xy}.$$

Soit $f:F(\{c,d\})\to F(\{a,b\})$ défini par $f(c)=x$ et $f(d)=y$. Définissons en sens inverse $g$ par

$$g(a)=c^{-1}d,$$

$$g(b)=d^{-1}cd.$$

Les expressions de $a,b$ donnent $f\circ g=\mathrm{id}$. Par simplification, $g(ab)=d$, puis $g(ab\bar a)=d(d^{-1}c)$, soit $c$. Donc $g\circ f$ fixe aussi ses deux générateurs. Par Q3.3, **$f$ est un isomorphisme et $\{ab\bar a,ab\}$ est une base.**

### Q4.2.2

#### Solution

Soit $\ell:F(\{a,b\})\to(\mathbb Z,+)$ défini par $\ell(a)=1$ et $\ell(b)=0$ sur les générateurs. Ce morphisme compte les $a$ avec signe. Les deux mots $ab\bar a\bar b$ et $b\bar a\bar b a$ ont chacun deux occurrences de la lettre $a$ avec des signes opposés. Ainsi $\ell\circ\varphi_F$ s’annule sur $c,d$, donc partout.

L’image de $\varphi_F$ est contenue dans $\ker\ell$ et ne contient donc pas $a$. **Le morphisme n’est pas surjectif et la paire proposée n’est pas une base.**

### Q4.3.1

#### Solution

Dans cette question et la suivante, $\rho:B\to E_B$ est la bijection de l’énoncé. Les vecteurs $\sigma(a)$, pour $a\in A$, forment une base de $V(A)$. Il existe donc une unique application linéaire $\widehat\varphi:V(A)\to V(B)$ définie sur cette base par

$$\widehat\varphi(\sigma(a))=\rho_F(\varphi(a)).$$

Les deux chemins du diagramme donnent des morphismes de $F(A)$ dans le groupe additif de $V(B)$. Ils coïncident sur $A$, donc par Q3.3

$$\boxed{\rho_F\circ\varphi=\widehat\varphi\circ\sigma_F}.$$

### Q4.3.2

#### Solution

Supposons $\varphi$ surjectif et fixons $b\in B$. Il existe $u\in F(A)$ tel que $\varphi(u)=b$. La commutation donne

$$\widehat\varphi(\sigma_F(u))=\rho(b).$$

L’image de $\widehat\varphi$ est un sous-espace contenant la base $E_B$. Elle est donc égale à $V(B)$. La dimension de l’espace d’arrivée ne dépasse pas celle de l’espace de départ, d’où

$$\boxed{|B|\leq |A|}.$$

### Q4.3.3

#### Solution

Soit $X$ une base de $F(A)$. On dispose d’un isomorphisme de $F(B)$ sur $F(A)$ avec $|B|=|X|$. Appliquée à cet isomorphisme, Q4.3.2 donne $|A|\leq |B|$. Appliquée à son inverse, elle donne l’inégalité opposée. **Toute base de $F(A)$ a pour cardinal $|A|$, le rang du groupe.**

### Q4.4.1

#### Solution

Dans le produit de deux copies de $a^ib\bar a^i$, le bloc central $\bar a^i a^i$ s’efface. Une récurrence donne la formule pour les puissances positives. L’inverse d’une copie est $a^i\bar b\bar a^i$, ce qui donne le même calcul pour les puissances négatives. Pour tout entier $k$ non nul, le résultat est réduit et vaut

$$\boxed{\varphi(c_i^k)=a^i b^k a^{-i}}.$$

### Q4.4.2

#### Solution

Écrivons tout mot réduit non vide de $F(C)$ en blocs maximaux

$$w=c_{i_1}^{k_1}\cdots c_{i_m}^{k_m},$$

avec les $k_j$ non nuls et les indices consécutifs distincts. En appliquant Q4.4.1 et en regroupant les puissances de $a$ aux jonctions, on obtient

$$\varphi(w)=a^{i_1}b^{k_1}\left(\prod_{j} a^{i_j-i_{j-1}}b^{k_j}\right)a^{-i_m}.$$

Le produit parcourt les blocs dans leur ordre d’apparition, pour $j$ de 2 à $m$. Si $m=1$, le produit entre parenthèses est vide. Tous les exposants écrits sont non nuls. L’alternance des puissances de $a$ et de $b$ donne un mot réduit non vide. **Le noyau est trivial, donc $\varphi$ est injectif.**

### Q4.4.3

#### Solution

L’image de $\varphi$ est le sous-groupe engendré par les $a^i b a^{-i}$ pour $1\leq i\leq n$. Par Q4.4.2, il est isomorphe à $F(C)$, donc libre de rang $n$. Un isomorphisme transporte ces sous-groupes dans tout groupe libre de rang deux. **Tous les rangs entiers strictement positifs sont réalisés.**

Pour inclure le rang zéro, on prend le sous-groupe trivial. On convient pour ce cas, également utile en Q6.7 et Q7.2, que $F(\varnothing)=\{1\}$ a pour base l’ensemble vide. C’est l’extension naturelle des définitions données pour les alphabets non vides.

## 5 — Mots cycliquement réduits et conjugaison

### Q5.1

#### Solution

Tant que les deux lettres extrêmes du mot réduit sont inverses, on les retire. Les facteurs restants sont réduits. On s’arrête sur un mot cycliquement réduit $v$. Soit $w$ le suffixe retiré, lu dans l’ordre du mot initial. On obtient la factorisation par concaténation

$$\boxed{u=\bar w v w}.$$

Chaque paire retirée est imposée. On ne peut ni s’arrêter avant la première apparition d’un facteur cycliquement réduit, ni poursuivre après. Cela prouve l’unicité et couvre le mot vide.

Pour $u$ non vide, $v$ ne peut être vide. En effet, $\bar w w$ avec $w$ non vide n’est pas réduit. Dans le produit de $n$ copies de $u$, on efface les jonctions $w\bar w$. Les raccords entre copies de $v$ sont réduits par réduction cyclique, et les deux raccords extérieurs sont ceux de $u$. Ainsi, pour $n>0$,

$$\rho(u^n)=\bar w v^n w.$$

Ce mot a pour longueur $2|w|+n|v|$, strictement positive. **Aucune puissance positive d’un élément non trivial ne vaut le neutre.**

### Q5.2

#### Solution

Notons $C_w(u)=\bar w\odot u\odot w$ dans le groupe. Le conjugateur $1$ laisse $u$ fixe, d’où la réflexivité. Si $v=C_w(u)$, alors $u=C_{w^{-1}}(v)$, ce qui donne la symétrie. Enfin,

$$C_t(C_w(u))=C_{w\odot t}(u)$$

donne la transitivité. **La conjugaison est une relation d’équivalence.**

### Q5.3

#### Solution

Supposons $u=rs$ et $v=sr$ comme mots. Dans $\bar r rsr$, le préfixe $\bar r r$ s’efface. Il reste $v$, ce qui prouve que $r$ conjugue $u$ en ce mot.

Réciproquement, supposons $v=\rho(\bar w u w)$, avec $w$ réduit. Raisonnons par récurrence sur sa longueur. Si $w=1$, alors $v=u$. Sinon écrivons $w=ct$ avec $c$ une lettre. Si aucune simplification n’est possible dans $\bar c u c$ aux deux jonctions, $\bar w u w$ est réduit et ses lettres extrêmes sont inverses, ce qui contredit la réduction cyclique de $v$.

Il y a donc deux possibilités, incompatibles puisque $u$ est cycliquement réduit.

- Si $u=cs$, la réduction de $\bar c u c$ donne $sc$.
- Si $u=s\bar c$, elle donne $\bar c s$.

Le mot $u_1$ obtenu est une rotation de $u$, encore cycliquement réduite puisque les voisinages circulaires sont conservés. Or $v=\rho(\bar t u_1 t)$. Par récurrence, $v$ est une rotation de $u_1$. C’est donc une rotation de $u$ puisque les décalages s’ajoutent modulo $|u|$. **Deux mots cycliquement réduits non vides sont conjugués exactement lorsqu’ils sont permutations cycliques l’un de l’autre.**

### Q5.4

#### Solution

On extrait les facteurs centraux cycliquement réduits $v,v'$ de $u,u'$ par Q5.1. Chaque mot est conjugué à son facteur central, donc Q5.2 permet de comparer $v$ et $v'$.

Si l’un est vide, on répond oui exactement quand l’autre l’est aussi. Si leurs longueurs diffèrent, on répond non. À longueur commune $m>0$, **on répond oui exactement lorsque $v'$ apparaît comme facteur de $vv$**. En effet, les facteurs de longueur $m$ de $vv$ sont les rotations de $v$, avec répétition de la rotation de décalage nul en fin de mot. On conclut par Q5.3. Tester chacun des $m$ décalages donne un coût total $O(|u|+|u'|+m^2)$.

## 6 — Groupe fondamental d’un graphe

### Q6.1

#### Solution

Dans un graphe réduit, pour tout sommet et toute lettre de $\widetilde A$, il existe au plus une arête de $\widetilde E$ qui part de ce sommet avec cette étiquette. Pour une lettre barrée, c’est l’unicité de l’arête entrante d’étiquette non barrée qui intervient.

Un aller-retour immédiat donne deux lettres inverses. Réciproquement, supposons que l’on vient de traverser une arête $e$ d’étiquette $c$. L’arête inverse $\bar e$ est disponible et c’est le seul départ d’étiquette $\bar c$. **Le chemin est donc réduit si et seulement si son étiquette est réduite.**

### Q6.2

#### Solution

À chaque suppression d’une paire de lettres inverses dans $x$ correspond, par Q6.1, la suppression d’un aller-retour. Les deux extrémités du chemin sont conservées. À la fin, l’étiquette est $\rho(x)$ par Q2.3, et Q6.1 assure que **le chemin obtenu de $s$ à $t$ est réduit**.

### Q6.3

#### Solution

Les étiquettes considérées appartiennent à $F(A)$ par Q6.1. Le chemin vide en $s_0$ fournit le neutre. Le parcours en sens inverse d’un lacet réduit d’étiquette $u$ est un lacet réduit d’étiquette $\bar u$. Enfin, la concaténation de deux lacets d’étiquettes $u,v$ se réduit par Q6.2 en un lacet d’étiquette $\rho(uv)$. Ainsi **$G(\Gamma,s_0)$ est un sous-groupe de $F(A)$.**

### Q6.4

#### Solution

Dans une forêt, il existe au plus un chemin réduit de $s_0$ à lui-même. Le chemin vide en est un. Par conséquent

$$\boxed{G(\Gamma,s_0)=\{1\}}.$$

### Q6.5

#### Solution

On marque $s_0$, on le place seul dans une file puis on effectue un parcours en largeur en considérant les deux sens de chaque arête. Quand on atteint un sommet encore non marqué, on le marque, on le place dans la file et on conserve l’arête de découverte dans son orientation initiale.

À chaque ajout, le nouveau sommet n’est relié à l’arbre construit que par une arête. Il ne peut être intérieur à un chemin réduit de cet arbre, car on devrait en repartir aussitôt par l’arête inverse. L’unicité des chemins réduits est donc préservée, et le nouveau sommet est relié à tous les autres. Par connexité, tous les sommets sont atteints. **Les arêtes retenues forment un arbre couvrant** $T$ à $|V|-1$ arêtes. Avec des listes d’incidence, le parcours coûte $O(|V|+|E|)$.

### Q6.6

#### Solution

Dans l’arbre couvrant, notons $P_s$ le chemin réduit de $s_0$ à $s$. Soit $x_s$ son étiquette. À toute traversée $f=(s,c,t)$ de $\widetilde E$ associons l’élément

$$B(f)=\rho(x_s c\bar x_t).$$

On parcourt $P_s$, puis $f$, puis $P_t$ en sens inverse. Ce lacet montre par Q6.2 que $B(f)$ appartient à $G(\Gamma,s_0)$. Si $f$ est dans l’arbre dans l’un ou l’autre sens, ce lacet reste dans $T$ et Q6.4 donne $B(f)=1$. Pour $e$ hors de l’arbre, le lacet ainsi construit est réduit car aucune jonction avec $e$ ne peut être un aller-retour. On a alors $B(e)=b_e$ et $B(\bar e)=\overline{b_e}$.

Soit $f_1\cdots f_k$ un lacet réduit en $s_0$ d’étiquette $x$. Dans le produit des $B(f_i)$, chaque facteur intermédiaire $\bar x_t x_t$ se réduit au neutre et $x_{s_0}=1$. Il vient

$$x=B(f_1)\odot\cdots\odot B(f_k).$$

En ôtant les termes neutres, **il ne reste que les $b_e$ et leurs inverses**, avec au moins un facteur si $x\ne 1$.

### Q6.7

#### Solution

Prenons une lettre distincte $d_e$ par arête $e\in E\setminus E_T$ et notons $D$ cet alphabet. Le morphisme $f:F(D)\to G(\Gamma,s_0)$ défini par $f(d_e)=b_e$ est surjectif par Q6.6.

À tout chemin $p$, associons un mot sur $\widetilde D$ en ignorant les traversées dans l’arbre. Pour une arête $e$ hors arbre, écrivons $d_e$ dans le sens direct et $\bar d_e$ dans le sens inverse. Notons $\tau(p)$ son réduit. Ôter un aller-retour de $p$ ne modifie pas $\tau(p)$, car on efface soit zéro lettre, soit deux lettres inverses.

Le lacet réduit issu de $s_0$ d’étiquette donnée est unique lorsqu’il existe, par l’unicité de chaque pas de Q6.1. Sa valeur $\tau$ définit donc une application $g:G(\Gamma,s_0)\to F(D)$. Concaténer deux lacets concatène leurs mots codés avant réduction. Les suppressions de Q6.2 ne changent pas le résultat réduit, donc $g$ est un morphisme.

Le lacet de $b_e$ ne traverse hors de $T$ que $e$, une seule fois dans le sens direct. Ainsi $g(b_e)=d_e$. Par Q3.3, $g\circ f$ est l’identité. La surjection $f$ est donc injective et **les $b_e$ forment une base**. Le rang est

$$\boxed{r=|E|-|V|+1}.$$

Si $T=\Gamma$, Q6.4 donne le groupe trivial, de base vide avec la convention de Q4.4.3.

## 7 — Sous-groupes d’un groupe libre

### Q7.1

#### Solution

La projection des sommets envoie tout lacet de $\mathcal A$ en un lacet de $\mathcal B$ de même étiquette. La suppression des arêtes en double n’empêche aucun parcours. Ainsi

$$\boxed{L(\mathcal A)\subseteq L(\mathcal B)}.$$

Dans le graphe initial, on peut aller de $v$ à $v'$ par $u$. Si les deux arêtes partent de $u$, ce trajet porte $\bar a a$. Si les deux arêtes arrivent en $u$, il porte $a\bar a$. Le trajet inverse a lui aussi une étiquette de réduit vide.

Prenons un lacet de $\mathcal B$. Choisissons dans $\mathcal A$ un antécédent de chaque traversée, en respectant son sens. Si deux traversées successives ne se raccordent pas, leurs extrémités à raccorder sont $v$ et $v'$. Insérons le trajet précédent dans le sens voulu. On procède de même entre $s_0$ et le premier départ, puis entre la dernière arrivée et $s_0$ si nécessaire. Le lacet vide admet le lacet vide pour relèvement.

On a construit un lacet de $\mathcal A$ dont l’étiquette a le même réduit que celle du lacet choisi. Cette inclusion après réduction, jointe à la première, prouve

$$\boxed{\rho(L(\mathcal A))=\rho(L(\mathcal B))}.$$

### Q7.2

#### Solution

Partons d’un sommet $s_0$. Pour chaque $h_i$ non vide, construisons un cycle de longueur $|h_i|$ basé en $s_0$, avec des sommets intérieurs neufs. Choisissons les étiquettes et les orientations pour lire $h_i$ en parcourant le cycle. Pour lire $\bar a$, on place une arête étiquetée $a$ dans le sens opposé au parcours. Des boucles identiques de longueur un peuvent être confondues. Notons $\mathcal A$ le graphe pointé obtenu.

Tout produit de facteurs choisis parmi les $h_i$ et leurs inverses se lit en parcourant les cycles dans les sens appropriés, puis en réduisant l’étiquette. Réciproquement, dans un lacet on peut supprimer les allers-retours immédiats sans modifier le réduit de son étiquette. Entre deux visites successives à $s_0$, on parcourt alors un cycle entier dans l’un des deux sens, car à chaque sommet intérieur il n’y a qu’une façon de continuer sans rebrousser chemin. On a donc

$$G=\rho(L(\mathcal A)).$$

Tant que le graphe n’est pas réduit, effectuons une fusion de Q7.1. Chaque fusion diminue le nombre de sommets, conserve la connexité et préserve l’ensemble des étiquettes réduites des lacets. Au terme de ce processus, on obtient un graphe réduit connexe $(\Delta,t_0)$. Par Q6.1 et Q6.2, ses étiquettes de lacets, une fois réduites, forment exactement $G(\Delta,t_0)$. Ainsi $G=G(\Delta,t_0)$ et **$G$ est libre** par Q6.7, y compris dans le cas trivial avec la convention de rang zéro.

### Q7.3

#### Solution

On construit les cycles de Q7.2 et on effectue les fusions jusqu’à disparition de tout conflit, en actualisant le sommet de base. Dans le graphe réduit obtenu, on construit un arbre couvrant par Q6.5. On garde pour chaque sommet son parent et la lettre signée du pas depuis ce parent. Pour chaque arête $e=(s,a,t)$ hors arbre, on restitue les chemins de la racine à $s$ et à $t$ en remontant les parents. **On rend la base constituée des mots $x_s a\bar x_t$**, d’après Q6.7.

Posons $N=\sum_{i=1}^n|h_i|$. Le graphe initial a au plus $N+1$ sommets et $N$ arêtes. On peut numéroter les lettres non barrées rencontrées par comparaisons en $O(N^2)$ opérations. Lors d’une fusion, on conserve l’un des deux numéros de sommet.

- À chaque tour, on trie les triplets par origine, lettre, destination, puis par destination, lettre, origine. Dans chaque ordre, on élimine les doublons. Deux triplets distincts dont les deux premières clés coïncident signalent un conflit. Chaque tri lexicographique s’effectue par trois tris stables par comptage, de la dernière clé à la première. Les clés ont au plus $N+1$ valeurs, donc le tour, renommage compris, coûte $O(N+1)$.
- Il y a au plus $N$ fusions et un dernier contrôle. Le parcours de l’arbre coûte $O(N+1)$. On écrit au plus $N$ mots, chacun de longueur au plus $2N+1$.

En comptant la lecture des $n$ mots, même vides, et l’écriture de la base, on obtient

$$\boxed{T(n,N)=O(n+N^2+1)}.$$

L’espace auxiliaire est $O(N+1)$ si l’on écrit les mots de sortie au fur et à mesure.

## 8 — Représentations des groupes libres

### Q8.1

#### Solution

Les deux matrices

$$\alpha=\begin{pmatrix}1&2\\0&1\end{pmatrix},$$

$$\beta=\begin{pmatrix}1&0\\2&1\end{pmatrix}$$

ont pour déterminant $1$. Par Q3.3, elles définissent un morphisme $\varphi$ à valeurs dans $\mathrm{GL}_2(\mathbb R)$. On prescrit $\varphi(a)=\alpha$ et $\varphi(b)=\beta$.

Pour chaque lettre signée $c$, soit $D_c$ l’intérieur de la région $Y_c$ de la figure 2. Ces quatre ouverts sont non vides et deux à deux disjoints. Montrons que, si $d\ne\bar c$,

$$\varphi(c)(D_d)\subseteq D_c.$$

Fixons $\varepsilon\in\{-1,1\}$. Pour $c=a^\varepsilon$, l’image de $(x,y)$ est $(x+2\varepsilon y,y)$. Dans $D_c$, on a $\varepsilon x/y>1$. Dans les deux régions ouvertes de type $b$, on a $|x/y|<1$. Ce sont les trois domaines autorisés, et dans chacun

$$\varepsilon\frac{x+2\varepsilon y}{y}>1.$$

L’image est donc dans $D_c$. Pour $c=b^\varepsilon$, on échange les rôles des deux coordonnées, car l’image est $(x,y+2\varepsilon x)$. On obtient de même

$$\varepsilon\frac{y+2\varepsilon x}{x}>1.$$

Soit $u=c_1\cdots c_m$ réduit non vide. Choisissons $d$ distinct de $\bar c_m$ et de $c_1$. En appliquant les matrices de droite à gauche, la réduction de $u$ autorise chaque transition. Ainsi

$$\varphi(u)(D_d)\subseteq D_{c_1}.$$

Or $D_d$ et $D_{c_1}$ sont disjoints et non vides, donc $\varphi(u)$ n’est pas l’identité. **Le morphisme est injectif.**

### Q8.2

#### Solution

Considérons la série formelle

$$S=1-a+a^2-a^3+\cdots.$$

Dans $(1+a)S$, le coefficient constant vaut $1$. Pour $j\geq 1$, le coefficient de $a^j$ vaut $(-1)^j+(-1)^{j-1}$, donc zéro. Les autres mots n’interviennent pas. Le produit $S(1+a)$ donne les mêmes coefficients car toutes les puissances de $a$ commutent entre elles. Ainsi **$1+a$ appartient à $U(A)$** et

$$\boxed{(1+a)^{-1}=S}.$$

### Q8.3

#### Solution

Par Q8.2 et Q3.3, l’application $a\mapsto 1+a$ induit un morphisme $\varphi:F(A)\to U(A)$. Écrivons un mot réduit non vide en blocs maximaux

$$w=c_1^{n_1}\cdots c_r^{n_r},$$

où les $c_i$ appartiennent à $A$, les exposants sont des entiers non nuls et deux lettres de blocs voisins sont distinctes. On obtient le produit ordonné

$$\varphi(w)=(1+c_1)^{n_1}\cdots(1+c_r)^{n_r}.$$

Le facteur d’indice $i$ ne contient que des puissances de $c_i$. Son coefficient constant vaut $1$ et celui de $c_i$ vaut $n_i$. En effet, pour un exposant positif, on prend le terme de degré un dans une seule copie. Pour un exposant négatif, chacune des $|n_i|$ copies de l’inverse fournit un coefficient linéaire $-1$ par Q8.2.

Pour former le mot $c_1\cdots c_r$, aucun facteur ne peut fournir plus d’une lettre, car il créerait deux lettres consécutives égales. La longueur $r$ oblige donc chacun des $r$ facteurs à en fournir exactement une. D’où

$$\boxed{\bigl(\varphi(w)\bigr)_{c_1\cdots c_r}=n_1\cdots n_r}.$$

Cet entier est non nul, tandis que la série unité a un coefficient nul en ce mot non vide. **Le noyau de $\varphi$ est trivial, donc $\varphi$ est injectif.**

## Bilan

La réduction donne à chaque élément une écriture unique, calculable en temps linéaire. La conjugaison se décide par rotation des mots cycliquement réduits. Le rang d’un groupe libre est indépendant de sa base, et le groupe libre de rang deux contient des sous-groupes libres de tout rang fini.

Les fusions d’un graphe de générateurs préservent les étiquettes de lacets après réduction. Dans le graphe connexe réduit obtenu, une arête hors arbre donne un élément de base, d’où le rang $|E|-|V|+1$. Enfin, l’action sur quatre régions du plan en rang deux et le calcul d’un coefficient de série en rang quelconque distinguent tout mot réduit non vide du neutre.
