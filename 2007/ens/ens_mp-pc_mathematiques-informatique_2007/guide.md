# ENS MP-PC — Mathématiques-informatique 2007 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve commune dure quatre heures. Elle s'adresse aux filières MP et PC du groupe I et comporte huit parties, pour 38 questions ou sous-questions. Le fil conducteur est la construction de groupes libres sur des alphabets finis. Les outils sont l'algèbre des groupes, les récurrences sur des mots, l'algèbre linéaire et les parcours de graphes. Pour les algorithmes, l'énoncé attend une description du procédé et, aux Q2.4 et Q7.3, une estimation de sa complexité.

- **Parties 1 à 3.** On vérifie les propriétés des monoïdes et des groupes, on construit une réduction de mots et on en tire la loi et la propriété de prolongement du groupe libre.
- **Parties 4 et 5.** On démontre l'invariance du rang par un détour par les espaces vectoriels. Puis on caractérise la conjugaison grâce aux mots cycliquement réduits.
- **Parties 6 et 7.** On lit les mots sur un graphe, on extrait une base par un arbre couvrant et on réduit les graphes représentant des sous-groupes finiment engendrés.
- **Partie 8.** On plonge le groupe libre dans des groupes de matrices ou d'unités de séries formelles.

Les préliminaires et la réduction sont accessibles et fournissent les arguments réutilisés ensuite. Pour gérer les quatre heures, consacrez un premier temps aux parties 1 à 4, puis avancez jusqu'aux questions de construction des parties 6 et 7. Gardez du temps pour Q5.3, Q6.7 et Q8.1, qui demandent chacune de distinguer plusieurs situations. Les vérifications Q5.2, Q6.1 à Q6.4 et Q8.2 restent abordables si une démonstration plus longue vous bloque.

## Partie 1 — Préliminaires

Les deux premières questions vérifient ce qu'un morphisme conserve. Les deux suivantes décrivent ce que l'on obtient en fermant un ensemble pour la loi de composition.

**Rappel de cours.** Un monoïde possède une loi associative et un élément neutre. Dans un groupe, l'inverse d'un produit s'écrit en inversant les facteurs et leur ordre. Pour un ensemble de générateurs, le produit vide représente le neutre, y compris lorsque l'ensemble de départ est vide.

### Q1.1.1

> [!INDICATION]
> Pour montrer que deux éléments de $M$ coïncident, comparez leurs images par $\varphi$. Comment traiter séparément le neutre et un produit de deux éléments de $N$ ?

#### Solution

Si $\varphi$ est un isomorphisme, $\varphi(1_M)=1_N$ donne $\varphi^{-1}(1_N)=1_M$. Pour $s,t\in N$, le morphisme $\varphi$ envoie $\varphi^{-1}(s)\odot\varphi^{-1}(t)$ sur $s\otimes t$. Sa bijectivité donne

$$\varphi^{-1}(s\otimes t)=\varphi^{-1}(s)\odot\varphi^{-1}(t).$$

**L'application réciproque est un morphisme.**

### Q1.1.2

> [!INDICATION]
> Appliquez $\varphi$ à l'identité qui caractérise l'inverse de $x$ dans $M$. Identifiez ensuite l'inverse dans le groupe d'arrivée.

#### Solution

Pour $x\in M$, on obtient

$$\varphi(x)\otimes\varphi(x^{-1})=\varphi(x\odot x^{-1}).$$

Le membre de droite vaut $1_N$. Par unicité de l'inverse dans $N$,

$$\boxed{\varphi(x^{-1})=(\varphi(x))^{-1}.}$$

### Q1.2.1

> [!INDICATION]
> Pour la stabilité, pensez à juxtaposer des listes de facteurs. Pour la minimalité, partez d'un sous-monoïde quelconque contenant $R$.

#### Solution

L'ensemble $R^*$ contient $1_M$, représenté par le produit vide, et chaque élément de $R$, représenté par un produit à un facteur. Le produit de deux produits finis de facteurs dans $R$ est encore un produit fini de facteurs dans $R$, par associativité. Tout sous-monoïde contenant $R$ contient $1_M$ et, par stabilité, chacun de ces produits. **Ainsi $R^*$ est le plus petit sous-monoïde contenant $R$.**

> [!METHODE]
> Pour caractériser un plus petit objet stable contenant $R$, donnez d'abord un objet stable, puis prouvez son inclusion dans tout autre objet stable contenant $R$. L'inclusion finale établit directement la minimalité.

### Q1.2.2

> [!INDICATION]
> Quelle est la forme de l'inverse d'un produit ? Vérifiez à quel ensemble appartient chacun des nouveaux facteurs.

#### Solution

Posons $S=R\cup R^{-1}$. D'après Q1.2.1, $S^*$ est un sous-monoïde. L'inverse d'un produit de facteurs de $S$ est le produit de leurs inverses en ordre opposé, et $S$ est stable par inversion. Le produit vide a pour inverse lui-même. Ainsi $S^*$ est un sous-groupe. Tout sous-groupe contenant $R$ contient $S$, donc $S^*$, qui est **le plus petit sous-groupe contenant $R$**.

> [!PIEGE]
> En général, un sous-monoïde d'un groupe peut manquer des inverses. Dans $(\mathbb Z,+)$, les sommes du seul générateur $1$ donnent les entiers naturels, tandis qu'avec $-1$ elles donnent tous les entiers.

## Partie 2 — Mots réduits

La preuve d'unicité combine deux propriétés différentes. La longueur assure que la réduction finit. La comparaison de deux suppressions isolées permet de retrouver un point commun après une divergence.

**Rappel de cours.** Une récurrence forte sur la longueur autorise l'emploi de l'hypothèse pour tous les mots strictement plus courts que le mot courant. En algorithmique, un invariant de boucle se vérifie à l'initialisation, se propage à chaque étape et se traduit, à l'arrêt, en propriété de la sortie.

### Q2.1

> [!INDICATION]
> Choisissez une quantité qui décroît à chaque suppression. Dans l'exemple, marquez sur le mot les paires déjà adjacentes avant de chercher les annulations créées par leur disparition.

#### Solution

Chaque suppression d'une paire de lettres inverses diminue la longueur de deux. Répéter l'opération tant qu'elle est possible conduit donc à un mot réduit.

Dans le mot donné, on peut supprimer les quatre paires mises entre parenthèses ci-dessous. Les parenthèses repèrent les suppressions.

$$ab(\bar a a)\bar b\bar b aa(b\bar b)\bar a\bar a aa(b\bar b)(\bar a a)b\xrightarrow{\infty} ab\bar b\bar b aa\bar a\bar a aab$$

Dans le mot obtenu, on supprime $b\bar b$, puis on vide $aa\bar a\bar a$ en deux étapes. On obtient le mot réduit **$a\bar b aab$**.

> [!METHODE]
> Après avoir supprimé des paires disjointes, relisez la jonction entre les fragments conservés. Dans l'exemple, $aa\bar a\bar a$ se vide en supprimant d'abord le $a\bar a$ central. La longueur passe de $19$ à $5$, ce qui correspond à sept suppressions.

### Q2.2

> [!INDICATION]
> Repérez les deux intervalles de longueur deux correspondant aux suppressions. Combien de positions peuvent-ils avoir en commun ?

> [!INDICATION]
> Si les intervalles ont une seule position commune, écrivez les trois lettres concernées en partant d'une lettre $c$. Comparez ce que laisse chaque suppression.

#### Solution

Si les deux suppressions portent sur la même paire, alors $x=y$ et on prend $z=x$. Si les paires sont disjointes, elles peuvent être supprimées dans l'un ou l'autre ordre et $z$ est le mot obtenu en supprimant les deux. Si les paires se chevauchent, leur réunion a la forme $c\bar c c$ et chaque suppression laisse la même lettre $c$ au même endroit. On prend de nouveau $z=x=y$. **Dans chacun des cas, $z$ est accessible en au plus une étape depuis $x$ et depuis $y$.**

> [!PIEGE]
> Quand les paires se chevauchent, on ne peut plus exécuter la seconde après la première. Le motif à trois lettres suffit alors à comparer directement les deux résultats.

### Q2.3

> [!INDICATION]
> Comparez deux réductions complètes en vous concentrant d'abord sur leurs premières étapes. Q2.2 fournit un point de rencontre pour leurs débuts.

> [!INDICATION]
> Appliquez l'hypothèse de récurrence aux deux mots obtenus après le premier pas et utilisez un réduit du mot commun pour les comparer.

#### Solution

L'existence est acquise par Q2.1. Pour l'unicité, on raisonne par récurrence forte sur la longueur de $u$. Si $u$ est déjà réduit, lui seul est accessible. Sinon, considérons deux suites de suppressions aboutissant à des mots réduits $v$ et $v'$, dont les premières étapes donnent $x$ et $y$. Par Q2.2, $x$ et $y$ se réduisent en au plus une étape vers un mot commun $z$. Choisissons un réduit $r$ de $z$. Les mots $x$ et $y$ ont une longueur strictement inférieure à celle de $u$. L'hypothèse de récurrence appliquée à $x$ donne $v=r$, puis appliquée à $y$ donne $v'=r$. **Le mot réduit issu de $u$ est unique.**

> [!METHODE]
> Le mot commun $z$ peut encore être réductible. On choisit donc un réduit de $z$ avant d'appliquer l'unicité aux mots intermédiaires. La décroissance stricte intervient au moment où l'on passe de $u$ à $x$ et $y$.

### Q2.4

> [!INDICATION]
> Lisez les lettres une à une. Si le préfixe déjà lu est réduit, où une nouvelle paire inverse pourrait-elle apparaître à l'ajout d'une lettre ?

> [!INDICATION]
> Cherchez une structure qui permet d'inspecter, d'ajouter ou de retirer la dernière lettre en temps constant. Formulez l'invariant après la lecture d'un préfixe.

#### Solution

On lit le mot de gauche à droite et on maintient une pile initialement vide. Pour chaque lettre lue, on dépile le sommet si celui-ci est l'inverse de la lettre. Sinon, on empile la lettre. Après chaque lecture, le mot formé du fond au sommet est une réduction du préfixe lu. En effet, les suppressions déjà réalisées restent valides quand on ajoute la nouvelle lettre. La seule paire encore susceptible de s'annuler se trouve à la jonction avec cette lettre. Après son traitement, la pile est de nouveau réduite. Son contenu final est donc le réduit recherché.

Le temps est **$\Theta(n)$** et la pile utilise $O(n)$ emplacements. Pour $n\ge 2$, un algorithme exact doit, dans le pire cas, consulter toutes les lettres. Dans $a^n$, remplacer une lettre quelconque par $\bar a$ crée une annulation, donc change le résultat.

> [!METHODE]
> Une pile stockée dans un tableau de capacité $n$, avec un indice de sommet, donne des opérations de coût constant. Une recherche répétée de paire à supprimer sur une chaîne que l'on recopie peut coûter quadratiquement à cause des relectures et des déplacements.

> [!METHODE]
> Sur le mot $ab\bar b\bar a$, les deux premières lettres s'empilent. La troisième dépile $b$ et expose $a$, que la dernière lettre dépile à son tour. L'invariant explique pourquoi il suffit d'observer le sommet.

## Partie 3 — Groupes libres

Les lettres de $A$ sont les générateurs et celles de $\widetilde A$ sont des lettres signées. Une barre sur un mot inverse aussi l'ordre des lettres. Les preuves de cette partie utilisent toutes l'unicité de la forme réduite.

**Rappel de cours.** Si deux morphismes coïncident sur une partie génératrice, l'évaluation des produits montre qu'ils coïncident sur le groupe. La propriété particulière démontrée ici affirme qu'en partant d'un groupe libre, toute attribution de valeurs aux générateurs donne un morphisme.

### Q3.1

> [!INDICATION]
> Une suppression à l'intérieur d'un facteur reste possible après concaténation. Exploitez l'unicité du réduit pour comparer les deux parenthésages.

> [!INDICATION]
> Pour l'inverse, lisez la jonction de $u\bar u$. Justifiez également que la symétrie des lettres envoie un mot réduit sur un mot réduit.

#### Solution

On emploie la formule $u\odot v=\rho(uv)$ aussi pour des mots quelconques. Une suite de suppressions à l'intérieur d'un facteur reste possible dans une concaténation. Ainsi $uvw$ se réduit vers $u\rho(vw)$ et vers $\rho(uv)w$. Par unicité de la forme réduite, on a

$$u\odot(v\odot w)=\rho(uvw).$$

$$(u\odot v)\odot w=\rho(uvw).$$

La loi est associative sur $F(A)$ et le mot vide $1$ en est le neutre. Si $u$ est réduit, $\bar u$ l'est aussi car l'inversion et le renversement préservent l'absence de paires inverses adjacentes. Dans $u\bar u$ et $\bar u u$, les lettres s'annulent deux à deux en partant de la jonction. **Ainsi $(F(A),\odot)$ est un groupe et $u^{-1}=\bar u$.**

> [!PIEGE]
> Dans un triple produit, une paire peut apparaître à la jonction après une suppression au milieu d'un facteur. L'unicité du réduit dispense de deviner l'ordre de toutes ces annulations.

### Q3.2

> [!INDICATION]
> Avec au moins deux lettres, comparez deux mots de longueur deux. Avec une seule lettre, quelles alternances sont possibles dans un mot réduit ?

#### Solution

Si $A$ contient deux lettres distinctes $a,b$, les mots $ab$ et $ba$ sont réduits et distincts. Donc $a\odot b\ne b\odot a$. Si $A=\{a\}$, tout mot réduit est une puissance entière de $a$ et le produit correspond à l'addition des exposants. **Pour un alphabet non vide, $F(A)$ est commutatif exactement quand $\operatorname{card}(A)=1$.**

> [!METHODE]
> Pour une seule lettre, écrire $\bar a^k$ sous la forme $a^{-k}$ permet de voir l'isomorphisme avec $(\mathbb Z,+)$. La preuve de non-commutativité à deux lettres repose sur le fait que les deux mots sont déjà réduits.

### Q3.3

> [!INDICATION]
> L'image d'une lettre barrée est imposée. Définissez d'abord la valeur d'un mot quelconque comme un produit dans $G$.

> [!INDICATION]
> Vérifiez que cette valeur ne change pas lorsqu'une paire disparaît. Pour l'unicité, décomposez tout mot réduit en lettres signées.

#### Solution

Pour une lettre positive $a$, posons $g_a=\varphi(a)$ et $g_{\bar a}=\varphi(a)^{-1}$. À tout mot signé $c_1\cdots c_m$, associons le produit $g_{c_1}\cdots g_{c_m}$ dans $G$, avec $1_G$ pour le mot vide. Supprimer une paire $c\bar c$ ne change pas ce produit. L'évaluation est donc la même avant et après passage à $\rho$. En particulier, son application aux mots réduits donne un morphisme $\varphi_F$, car le produit $\odot$ s'obtient en concaténant puis en réduisant. Ce morphisme prolonge $\varphi$.

Tout autre prolongement prend la valeur imposée sur les lettres positives, sur leurs inverses, puis sur les produits de ces lettres. **Il existe exactement un prolongement.**

> [!METHODE]
> Le calcul commence sur les concaténations brutes. L'invariance par suppression permet ensuite de passer aux produits réduits. Ce raisonnement évite de vérifier directement toutes les relations possibles dans le groupe d'arrivée.

### Q3.4

> [!INDICATION]
> Prolongez une bijection entre les alphabets et sa bijection réciproque. Pour identifier les deux composées, revenez aux lettres.

#### Solution

Choisissons une bijection $f:A\to B$. Par Q3.3, $f$ et $f^{-1}$ donnent des morphismes $F(A)\to F(B)$ et $F(B)\to F(A)$. Leurs composées fixent les lettres des alphabets respectifs et sont donc les identités par unicité du prolongement. **Les deux groupes libres sont isomorphes.**

## Partie 4 — Rang d'un groupe libre

L'exemple de changement de base demande un isomorphisme explicite. Pour établir ensuite l'invariance de la taille d'une base, on remplace les mots par des vecteurs qui comptent les occurrences signées.

**Rappel de cours.** Une application linéaire est déterminée par les images des vecteurs d'une base. Une application linéaire surjective entre espaces de dimension finie impose que le départ ait une dimension au moins égale à celle de l'arrivée. Les morphismes de cette partie sont vus dans des groupes additifs lorsque leurs valeurs sont des vecteurs.

### Q4.1

> [!INDICATION]
> Choisissez la bijection la plus simple pour $X=A$. Pour deux paramétrages de la même partie $X$, composez l'un d'eux avec la réciproque de l'autre.

#### Solution

Pour $X=A$, on prend $B=A$ et la bijection identité, qui induit l'identité de $F(A)$. Ainsi **$A$ est une base**.

Soient $f:B\to X$ et $f':B'\to X$ deux bijections. La bijection $f^{-1}\circ f'$ induit un isomorphisme $\theta:F(B')\to F(B)$ d'après Q3.4. Comme $f_F\circ\theta$ et $f'_F$ coïncident sur $B'$, ils sont égaux. **Le caractère isomorphe du prolongement est donc indépendant des choix.**

> [!METHODE]
> Les lettres de $B$ servent à nommer les éléments de $X$. Changer ces noms précompose le morphisme avec un isomorphisme dont l'action sur les lettres est prescrite par la correspondance entre les deux noms du même élément.

### Q4.2.1

> [!INDICATION]
> Comparez $x$ et $y$ à l'aide de leur préfixe commun. Cherchez ensuite un conjugué de $x$ faisant disparaître les lettres aux extrémités.

> [!INDICATION]
> Sur deux lettres nouvelles, écrivez les expressions qui devraient relever $a$ et $b$, puis utilisez-les pour construire un morphisme réciproque.

#### Solution

Pour $x=ab\bar a$ et $y=ab$, le calcul par réduction donne

$$\boxed{a=x^{-1}\odot y.}$$

$$\boxed{b=y^{-1}\odot x\odot y.}$$

Soit $f:F(\{c,d\})\to F(A)$ défini par $c\mapsto x$ et $d\mapsto y$. Définissons $g:F(A)\to F(\{c,d\})$ par $a\mapsto c^{-1}\odot d$ et $b\mapsto d^{-1}\odot c\odot d$. Les deux identités ci-dessus montrent que $f\circ g$ fixe $a,b$. D'autre part, les réductions donnent $g(ab)=d$ et $g(ab\bar a)=c$, donc $g\circ f$ fixe $c,d$. Par Q3.3 les deux compositions sont les identités. **L'ensemble $\{ab\bar a,ab\}$ est une base.**

> [!PIEGE]
> Les deux expressions de $a$ et $b$ donnent immédiatement la génération. Pour obtenir une base, il faut encore exclure une relation entre $x$ et $y$. La construction de $g$ et les deux vérifications sur les lettres établissent la bijectivité.

### Q4.2.2

> [!INDICATION]
> Choisissez une quantité additive lors du produit réduit qui s'annule sur les deux mots. Cherchez une lettre dont cette quantité est différente.

#### Solution

Considérons le morphisme de $F(A)$ dans le groupe additif $\mathbb Z$ qui envoie $a$ sur $1$ et $b$ sur $0$. Les deux mots $ab\bar a\bar b$ et $b\bar a\bar b a$ ont chacun une somme signée d'exposants de $a$ égale à zéro. Le morphisme de la question prend donc toutes ses valeurs dans le noyau de cette somme. Il n'atteint pas $a$, de somme $1$. **Il n'est pas surjectif et, d'après Q4.1, les deux mots ne forment pas une base.**

> [!METHODE]
> Un morphisme vers un groupe additif permet de rejeter un ensemble qui prétend engendrer. Ici, toute combinaison de mots de somme signée nulle conserve cette somme. Il suffit donc d'un seul mot de somme non nulle pour établir l'obstruction.

### Q4.3.1

> [!INDICATION]
> Une application linéaire se définit en prescrivant ses valeurs sur une base. Lisez le diagramme en partant de chaque $a\in A$.

> [!INDICATION]
> Une fois le bas du diagramme construit, comparez les deux composées de $F(A)$ vers $V(B)$ sur les seules lettres de $A$.

#### Solution

Définissons l'unique application linéaire $\widehat\varphi:V(A)\to V(B)$ par ses valeurs sur la base $E_A$. Pour chaque $a\in A$, imposons

$$\widehat\varphi(\sigma(a))=\rho_F(\varphi(a)).$$

Les deux morphismes $\widehat\varphi\circ\sigma_F$ et $\rho_F\circ\varphi$ ont ainsi les mêmes valeurs sur $A$. Par Q3.3, ils coïncident sur $F(A)$.

$$\boxed{\rho_F\circ\varphi=\widehat\varphi\circ\sigma_F.}$$

> [!METHODE]
> On définit $\widehat\varphi$ en faisant parcourir le haut puis la droite du carré à la lettre $a$, et en attribuant ce vecteur à $\sigma(a)$. Le prolongement linéaire donne le bas du carré, et Q3.3 garantit la commutation sur tous les mots.

### Q4.3.2

> [!INDICATION]
> Pour chaque $b\in B$, choisissez un antécédent par $\varphi$ et suivez-le dans le diagramme. Quelle propriété d'un sous-espace suffit à montrer qu'il est tout $V(B)$ ?

#### Solution

Si $\varphi$ est surjectif, pour tout $b\in B$, il existe $u\in F(A)$ tel que $\varphi(u)=b$. La relation de Q4.3.1 donne

$$\widehat\varphi(\sigma_F(u))=\rho_F(b).$$

L'image de $\widehat\varphi$ contient ainsi la base $E_B$ et vaut $V(B)$. L'inégalité des dimensions en découle.

$$\boxed{\operatorname{card}(B)\le \operatorname{card}(A).}$$

> [!PIEGE]
> L'image de $\rho_F$ est le réseau des combinaisons entières de la base, puisque les lettres et leurs inverses donnent les vecteurs de base et leurs opposés. L'image de $\widehat\varphi$ est un sous-espace réel. C'est cette différence qui permet de passer des vecteurs de base à l'espace entier.

### Q4.3.3

> [!INDICATION]
> Utilisez successivement l'isomorphisme fourni par une base et son inverse. Appliquez l'inégalité de dimension établie juste avant.

#### Solution

Pour toute base $X$ de $F(A)$, il existe un alphabet $B$ de cardinal $\operatorname{card}(X)$ tel que $F(B)$ soit isomorphe à $F(A)$. Appliquer Q4.3.2 à l'isomorphisme et à son inverse donne les deux inégalités opposées. **Toute base a donc pour cardinal $\operatorname{card}(A)$.**

### Q4.4.1

> [!INDICATION]
> Développez un produit de copies du conjugué et examinez les jonctions. Pour un exposant négatif, commencez par écrire l'inverse du conjugué.

#### Solution

Le morphisme $\varphi$ envoie $c_i^k$ sur la puissance d'exposant $k$ du conjugué $a^ib a^{-i}$. Pour $k>0$, les facteurs intermédiaires $a^{-i}a^i$ s'annulent. Pour $k<0$, on part de l'inverse $a^ib^{-1}a^{-i}$ et on applique le même calcul à la puissance d'exposant $|k|$. Le mot obtenu est réduit car les blocs en $a$ et en $b$ sont non vides.

$$\boxed{\varphi(c_i^k)=a^i b^k a^{-i}.}$$

> [!METHODE]
> L'identité générale $(g h g^{-1})^k=g h^k g^{-1}$ résulte du fait que la conjugaison est un morphisme. Dans cette question, la forme obtenue se lit aussi directement comme un mot réduit.

### Q4.4.2

> [!INDICATION]
> Découpez un mot réduit en blocs maximaux de puissances d'une même lettre. Pourquoi deux indices voisins de blocs sont-ils différents ?

> [!INDICATION]
> Appliquez Q4.4.1 à chaque bloc. Entre deux puissances de $b$, calculez l'exposant obtenu en regroupant les deux puissances de $a$.

#### Solution

Écrivons tout mot réduit non vide de $F(C)$ en blocs maximaux $c_{i_1}^{k_1}\cdots c_{i_m}^{k_m}$, où les exposants sont non nuls et les indices voisins distincts. Dans son image, seules les puissances de $a$ entre deux blocs en $b$ doivent être regroupées. On obtient

$$\varphi(c_{i_1}^{k_1}\cdots c_{i_m}^{k_m})=a^{i_1}b^{k_1}\left(\prod_{j=2}^{m}a^{i_j-i_{j-1}}b^{k_j}\right)a^{-i_m}.$$

Les facteurs du produit sont écrits dans l'ordre croissant de $j$. Toutes les puissances présentes sont non nulles et alternent entre $a$ et $b$. Le mot affiché est donc réduit et non vide. **Le noyau se réduit au neutre, d'où l'injectivité.**

> [!PIEGE]
> Regrouper en blocs maximaux empêche deux indices successifs d'être égaux. Sans cette précaution, un exposant intermédiaire en $a$ peut devenir nul et laisser deux blocs en $b$ se toucher.

### Q4.4.3

> [!INDICATION]
> Identifiez l'image d'un morphisme injectif à son groupe de départ. Faites varier le nombre de lettres de $C$.

#### Solution

Pour chaque entier $n\ge 1$, l'image de $\varphi$ est un sous-groupe de $F(\{a,b\})$ isomorphe à $F(\{c_1,\ldots,c_n\})$, donc **libre de rang $n$**. Un isomorphisme transporte ce sous-groupe dans tout groupe libre de rang deux. Avec la convention $F(\varnothing)=\{1\}$, le sous-groupe trivial réalise aussi le rang zéro.

> [!METHODE]
> Pour le rang un, la même construction fonctionne avec le seul conjugué $aba^{-1}$. Il engendre un sous-groupe cyclique infini. Pour les rangs supérieurs, la différence des indices sépare les blocs en $b$.

## Partie 5 — Mots cycliquement réduits et conjugaison

La réduction de Q2.1 agit sur deux lettres voisines dans un mot linéaire. Ici, après avoir obtenu un mot réduit, on autorise aussi les suppressions aux deux extrémités. Ces suppressions correspondent à des conjugaisons.

**Rappel de cours.** Conjuguer par $w$ signifie appliquer $u\mapsto w^{-1}\odot u\odot w$. C'est un automorphisme, et son inverse est la conjugaison par $w^{-1}$. Dans un mot cycliquement réduit, toutes les jonctions entre deux copies identiques sont sans annulation. On peut donc raisonner sur le mot lu sur un cercle.

### Q5.1

> [!INDICATION]
> Comparez les deux extrémités du mot avant de regarder son intérieur. Quel critère force la prochaine étape ou l'arrêt ?

> [!INDICATION]
> Dans plusieurs copies de la factorisation obtenue, examinez les jonctions entre copies et celles qui subsistent autour du facteur central.

#### Solution

Partons de $u$ réduit et retirons la première et la dernière lettre tant qu'elles sont inverses. Les lettres retirées à droite forment, dans leur ordre d'origine, un suffixe $w$, et celles de gauche forment $\bar w$. Le facteur restant $v$ est cycliquement réduit. Cette procédure impose chaque paire retirée et impose de s'arrêter dès que le facteur restant est cycliquement réduit. **La factorisation littérale $u=\bar w v w$ est donc unique.**

Si $u\ne 1$, le facteur $v$ est non vide. En effet, sans lui, $u=\bar w w$ serait vide ou contiendrait une paire inverse adjacente. Pour $n>0$, les jonctions $w\bar w$ entre les copies de $u$ s'annulent. Le mot $\bar w v^n w$ est réduit car $v$ est cycliquement réduit et les jonctions avec $\bar w$ et $w$ sont celles du mot $u$. **En particulier $u^n\ne 1$.**

> [!PIEGE]
> L'unicité porte sur une factorisation du mot, donc sur sa décomposition littérale. Une écriture avec des produits réduits peut introduire des facteurs qui se compensent et faire perdre cette propriété.

### Q5.2

> [!INDICATION]
> Cherchez un conjugateur pour l'identité, pour le retour au mot de départ, puis pour deux conjugaisons successives. Vérifiez l'ordre des facteurs.

#### Solution

Le neutre conjugue $u$ à lui-même. Si $v=\bar w\odot u\odot w$, alors $u=w\odot v\odot\bar w$, donc la relation est symétrique. Si de plus $z=\bar t\odot v\odot t$, l'associativité donne

$$z=\overline{w\odot t}\odot u\odot(w\odot t).$$

La relation est ainsi transitive et **c'est une relation d'équivalence**.

### Q5.3

> [!INDICATION]
> Conjuguez $u$ par la première lettre de $w$. Si aucune de ses deux jonctions ne s'annule, que pouvez-vous dire du mot entier $\bar w u w$ ?

> [!INDICATION]
> Examinez les deux annulations possibles pour cette première lettre. Comparez le mot intermédiaire à $u$ lu sur un cercle, puis raccourcissez $w$.

#### Solution

Si $u=rs$ et $v=sr$, alors $\bar r\odot u\odot r=v$. Les mots sont donc conjugués.

Réciproquement, supposons $v=\bar w\odot u\odot w$. Raisonnons par récurrence sur $|w|$. Si $w=1$, la conclusion est immédiate. Sinon, écrivons $w=cw'$ avec $c$ une lettre signée. Si aucune des deux jonctions de $\bar c u c$ ne s'annule, le mot entier $\bar w u w$ est réduit et ses extrémités sont inverses. Cela contredit le fait que $v$ est cycliquement réduit. Les deux jonctions ne peuvent pas s'annuler simultanément, car il faudrait alors que $u$ commence par $c$ et finisse par $\bar c$.

Si $u=cq$, la réduction de $\bar c u c$ donne $qc$. Si $u=q\bar c$, elle donne $\bar c q$. Dans les deux cas, le mot obtenu est une rotation $u'$ de $u$ et reste cycliquement réduit, puisque toutes les paires adjacentes sur le cercle étaient déjà sans annulation. L'égalité $v=\overline{w'}\odot u'\odot w'$ permet d'appliquer la récurrence. **Une composition de rotations étant une rotation, $v$ est une permutation cyclique de $u$.**

> [!METHODE]
> Lire $u$ sur un cercle rend la conservation de la réduction immédiate. Déplacer le point de départ change l'écriture, tandis que les paires voisines sur le cercle restent les mêmes.

> [!PIEGE]
> La récurrence raccourcit $w$ et conserve la longueur du mot cycliquement réduit. Une tentative de récurrence sur la longueur de $u$ ne progresse pas sous une rotation.

### Q5.4

> [!INDICATION]
> Commencez par réduire cycliquement chacun des mots. Sur les deux facteurs restants, traduisez la permutation cyclique en un test de lecture à partir d'un nouveau point de départ.

#### Solution

On retire, avec deux indices, les paires inverses aux extrémités des deux mots, conformément à Q5.1. Les mots initiaux sont conjugués si et seulement si les facteurs cycliquement réduits le sont. Si l'un est vide, on répond oui exactement quand l'autre est vide. Sinon, on rejette les longueurs différentes. À longueur commune $m$, on teste les $m$ décalages cycliques du premier facteur contre le second. **On répond oui si et seulement si l'un des décalages convient.** Le balayage direct coûte $O(|u|+|u'|+m^2)$ dans ce dernier cas.

> [!METHODE]
> On peut également chercher le second facteur comme sous-mot du premier facteur doublé, en n'essayant que les positions initiales de la première copie. Chaque rotation de longueur $m$ commence à l'une de ces positions.

## Partie 6 — Groupe fondamental d'un graphe

Les arêtes portent des lettres positives. Un trajet peut aussi remonter une arête, auquel cas il lit la lettre barrée. La condition de graphe réduit garantit une lecture déterminée par un sommet de départ et un mot signé, tant que les traversées existent.

**Rappel de cours.** Un arbre couvrant retient tous les sommets et permet de les relier par des chemins réduits uniques. Un parcours en largeur utilise une file de sommets découverts. On mémorise pour chaque sommet autre que la racine l'arête de sa première découverte, ce qui permet de retrouver son chemin dans l'arbre.

### Q6.1

> [!INDICATION]
> Fixez le point de départ et la prochaine lettre signée. Distinguez le cas d'une lettre positive et celui d'une lettre barrée.

#### Solution

Un aller-retour sur une arête produit deux lettres consécutives inverses. Réciproquement, à partir d'un sommet, une lettre signée détermine au plus une arête à parcourir dans $\widetilde E$. Pour une lettre de $A$, cela découle de l'unicité de l'arête sortante de cette étiquette. Pour une lettre barrée, cela découle de l'unicité de l'arête entrante portant la lettre positive correspondante. Après une arête étiquetée $c$, l'unique parcours possible de lettre $\bar c$, s'il est suivi, est donc le retour sur cette arête. **Le chemin est réduit exactement quand son étiquette l'est.**

> [!PIEGE]
> Dans un graphe quelconque, deux lettres inverses peuvent correspondre à des arêtes différentes. La figure 1 illustre ce défaut de déterminisme avec deux arêtes sortantes de même étiquette. C'est la réduction du graphe qui identifie une annulation de lettres à un aller-retour.

### Q6.2

> [!INDICATION]
> Interprétez une étape de réduction du mot comme une opération sur le trajet. Suivez les extrémités du chemin à chaque étape.

#### Solution

On suit une suite de suppressions transformant $x$ en $\rho(x)$. D'après Q6.1, chaque paire de lettres supprimée correspond à un aller-retour sur la même arête. Enlever cet aller-retour conserve les deux extrémités du chemin. À la fin, l'étiquette est $\rho(x)$ et le chemin est réduit par Q6.1. **Il va toujours de $s$ à $t$.**

### Q6.3

> [!INDICATION]
> Pour le neutre et l'inverse, donnez une opération sur les chemins. Pour la loi de groupe, un trajet composé peut nécessiter une étape supplémentaire.

#### Solution

Le chemin vide en $s_0$ fournit le neutre. Renverser un chemin fermé réduit en parcourant ses arêtes en sens inverse donne un chemin fermé réduit étiqueté par l'inverse du mot. Enfin, concaténer deux chemins fermés en $s_0$, puis appliquer Q6.2, donne un chemin fermé réduit dont l'étiquette est le produit $\odot$ de leurs étiquettes. **Ainsi $G(\Gamma,s_0)$ est un sous-groupe de $F(A)$.**

### Q6.4

> [!INDICATION]
> Appliquez l'unicité des chemins réduits avec le même sommet comme départ et arrivée. Quel chemin est toujours disponible ?

#### Solution

Dans une forêt, il existe au plus un chemin réduit de $s_0$ à lui-même. Le chemin vide en est un, donc il est le seul.

$$\boxed{G(\Gamma,s_0)=\{1\}.}$$

### Q6.5

> [!INDICATION]
> Explorez le graphe depuis $s_0$ en autorisant les deux sens de parcours. Quelles arêtes suffisent pour conserver la découverte de chaque sommet ?

> [!INDICATION]
> Pour vérifier le caractère d'arbre, raisonnez par ajout d'une feuille. Un chemin réduit entre deux anciens sommets peut-il passer par la feuille ?

#### Solution

On lance un parcours en largeur à partir de $s_0$, en consultant les arêtes dans les deux sens. On retient l'arête de $E$ sous-jacente chaque fois qu'elle permet de découvrir un nouveau sommet. La connexité assure que tous les sommets sont visités. Au cours de la construction, chaque arête retenue attache un nouveau sommet comme feuille à l'arbre déjà construit. Un chemin réduit entre anciens sommets ne peut faire un détour par cette feuille, car il ferait un aller-retour. Tout chemin réduit de la feuille vers un ancien sommet est déterminé par son premier pas et le chemin réduit entre les anciens sommets. Une boucle réduite non vide à la feuille induirait entre ses premier et dernier pas une boucle réduite au voisin. Cette dernière est vide par l'hypothèse d'unicité, donc la boucle à la feuille serait un aller-retour. L'unicité des chemins réduits est ainsi préservée à chaque étape. **Le graphe des arêtes retenues est un sous-arbre couvrant.**

> [!METHODE]
> Avec des listes d'incidence, le parcours en largeur coûte $O(|V|+|E|)$. Chaque découverte ajoute une arête et un sommet, ce qui donne $|V|-1$ arêtes dans l'arbre. Les boucles et les arêtes qui mènent à un sommet déjà visité ne sont pas des arêtes de découverte.

### Q6.6

> [!INDICATION]
> Isolez les traversées hors de $T$ et les tronçons dans $T$. Pour étiqueter un tronçon de l'arbre, essayez un trajet qui passe par $s_0$.

> [!INDICATION]
> Insérez ce calcul entre deux traversées successives. Comparez le produit ainsi obtenu à celui des boucles associées à chaque traversée hors de l'arbre.

#### Solution

Pour toute arête orientée signée $e=(s,c,t)$ hors de l'arbre, la boucle formée en allant de $s_0$ à $s$ dans $T$, en parcourant $e$, puis en revenant de $t$ à $s_0$ dans $T$ a pour étiquette $x_s c\overline{x_t}$. Elle est réduite. En effet, une annulation à la jonction avec $e$ imposerait, par Q6.1, que $e$ soit le retour d'une arête de $T$. Notons son étiquette $b_e$ aussi lorsque $e$ est parcourue en sens inverse, auquel cas $b_{\bar e}=\overline{b_e}$.

Soit $p=p_0 e_1 p_1\cdots e_k p_k$ un chemin fermé réduit en $s_0$, où les $e_i$ sont les traversées hors de $T$ et les $p_i$ les tronçons dans $T$. Le chemin réduit de $t$ à $s$ dans $T$ a pour étiquette $\overline{x_t}\odot x_s$, car on peut réduire le trajet via $s_0$ et utiliser l'unicité dans $T$. Ainsi, si $e_i=(s_i,c_i,t_i)$, le tronçon $p_i$ entre $e_i$ et $e_{i+1}$ porte l'étiquette $\overline{x_{t_i}}\odot x_{s_{i+1}}$. Les tronçons extrêmes ont pour étiquettes $x_{s_1}$ et $\overline{x_{t_k}}$. En substituant ces étiquettes, on obtient celle de $p$, notée $\ell(p)$.

$$\ell(p)=b_{e_1}\odot\cdots\odot b_{e_k}.$$

Pour $k=0$, le chemin est une boucle réduite dans $T$ et il est vide. **Les mots $b_e$ des arêtes de $E\setminus E_T$ et leurs inverses engendrent donc $G(\Gamma,s_0)$.**

> [!METHODE]
> Le chemin de $s_0$ à $s$ dans $T$ permet d'amener une traversée partant de $s$ au sommet de base. Les retours et les départs par $s_0$ s'ajustent ensuite grâce à l'unicité des chemins dans l'arbre.

### Q6.7

> [!INDICATION]
> Q6.6 fournit un morphisme surjectif. Pour tester une relation éventuelle, enregistrez seulement les traversées hors de $T$, avec un symbole propre pour chaque arête.

> [!INDICATION]
> Quand vous annulez un aller-retour dans le graphe, vérifiez ce que devient l'enregistrement dans les deux cas, selon que l'arête appartient ou non à $T$.

#### Solution

Donnons un symbole $d_e$ à chaque arête $e\in E\setminus E_T$ et notons $D$ l'alphabet obtenu. Par Q3.3, $d_e\mapsto b_e$ induit un morphisme $f:F(D)\to G(\Gamma,s_0)$ surjectif par Q6.6.

Pour $x\in G(\Gamma,s_0)$, le chemin réduit fermé d'étiquette $x$ est unique, car il part de $s_0$ et chaque lettre détermine au plus une traversée. Conservons seulement ses traversées hors de $T$, remplaçons-les par les symboles $d_e$ ou $\overline{d_e}$ suivant leur sens, puis réduisons le mot obtenu. On définit ainsi une application $\psi:G(\Gamma,s_0)\to F(D)$. En concaténant deux boucles, toute suppression d'un aller-retour efface soit deux arêtes de $T$, soit une paire de symboles inverses dans le mot sur $\widetilde D$. Cette suppression ne change pas le réduit de ce mot. Ainsi $\psi$ est un morphisme. La boucle donnant $b_e$ ne traverse que $e$ hors de $T$, donc $\psi(b_e)=d_e$. Par unicité du prolongement, $\psi\circ f$ est l'identité.

**Le groupe $G(\Gamma,s_0)$ est libre de rang $\operatorname{card}(E\setminus E_T)$, de base $\{b_e\mid e\in E\setminus E_T\}$.** Si $D$ est vide, $T=\Gamma$ et Q6.4 donne le groupe trivial, de base vide avec la convention du rang zéro.

> [!PIEGE]
> La trace utilise un symbole par arête hors de l'arbre, même lorsque deux arêtes portent la même lettre de $A$. Ces symboles enregistrent la traversée exacte et sont nécessaires pour distinguer les générateurs cherchés.

> [!METHODE]
> Le rang peut aussi s'écrire $|E|-|V|+1$ par Q6.5. Cette expression ne dépend pas de l'arbre retenu. Les mots qui constituent la base peuvent, eux, dépendre de son choix.

## Partie 7 — Sous-groupes d'un groupe libre

Les circuits rendent visibles les générateurs, puis les fusions éliminent les ambiguïtés de lecture. Le langage $L$ est un ensemble de mots littéraux alors que $\rho(L)$ retient uniquement leur valeur après réduction.

**Principe de preuve.** Dans une identification de sommets, toute arête descend au quotient. Pour remonter un chemin, ses arêtes se relèvent séparément, puis on répare les décalages entre extrémités. Les détours d'étiquette réduite vide préservent la valeur du mot dans $F(A)$.

### Q7.1

> [!INDICATION]
> Projetez les chemins du graphe initial pour traiter l'inclusion. En sens inverse, relevez une arête à la fois et repérez où deux relèvements peuvent ne pas se raccorder.

> [!INDICATION]
> Les deux arêtes qui ont provoqué l'identification permettent de relier les deux représentants. Comparez l'étiquette de ce détour au mot vide. Pensez aussi aux deux extrémités du chemin.

#### Solution

Le quotient qui identifie $v$ et $v'$ envoie chaque chemin fermé en $s_0$ sur un chemin fermé au nouveau sommet de base, avec la même étiquette. Ainsi

$$L(\mathcal A)\subseteq L(\mathcal B).$$

Pour l'inclusion réciproque après réduction, relevons séparément les traversées d'un chemin fermé de $\mathcal B$ en choisissant pour chacune une arête signée de $\Gamma$ qui s'y projette. Entre deux traversées, les représentants du sommet commun coïncident ou forment la paire $\{v,v'\}$. Dans le second cas, on relie les représentants par un chemin passant par $u$ dont l'étiquette est $\bar a a$ pour un conflit sortant, ou $a\bar a$ pour un conflit entrant. On peut parcourir ce chemin dans les deux sens. Les mêmes raccords permettent de partir de $s_0$ et d'y revenir si ce sommet a été fusionné. Chaque raccord a pour réduit le mot vide. La boucle relevée a donc la même étiquette réduite que la boucle de départ.

$$\boxed{\rho(L(\mathcal A))=\rho(L(\mathcal B)).}$$

> [!PIEGE]
> Une boucle du quotient peut changer de représentant au sommet fusionné. Les raccords peuvent allonger son étiquette littérale. L'égalité porte sur les réduits et l'argument doit aussi ramener le chemin au sommet de base initial.

### Q7.2

> [!INDICATION]
> Réalisez chaque mot par un circuit, en utilisant des sommets intérieurs distincts. Que peut faire un trajet sans aller-retour après avoir quitté le sommet commun ?

> [!INDICATION]
> À chaque fusion, suivez le nombre de sommets et l'ensemble des étiquettes réduites. Une fois le dernier graphe obtenu, identifiez la question de la partie 6 à appliquer.

#### Solution

Pour chaque générateur non vide $h_i$, construisons un circuit fermé en $s_0$ portant $h_i$, avec des sommets intérieurs neufs et distincts pour chaque circuit. Pour représenter une lettre barrée, on oriente l'arête positive à l'inverse du sens de lecture. Les boucles identiques de longueur un peuvent être gardées en un seul exemplaire. Appelons $\mathcal A$ la paire ainsi construite. Les mots $h_i$ et leurs inverses sont lus sur des parcours des circuits. D'où $G\subseteq\rho(L(\mathcal A))$, en concaténant les parcours.

Réciproquement, dans toute boucle de ce graphe, on peut supprimer les allers-retours sur la même arête en conservant l'étiquette réduite. Un trajet restant entre deux visites successives à $s_0$ doit suivre un circuit entier dans un sens. En effet, à un sommet intérieur, poursuivre autrement serait revenir par l'arête qu'on vient de franchir. Chaque trajet ainsi obtenu porte $h_i$ ou $\bar h_i$ pour un certain $i$. Par conséquent,

$$G=\rho(L(\mathcal A)).$$

Tant que le graphe n'est pas réduit, on effectue une fusion. Les deux sommets fusionnés sont distincts puisque les deux arêtes en conflit sont distinctes. Le nombre de sommets décroît donc strictement, et l'on atteint une paire réduite $\mathcal B$ à graphe connexe. Q7.1 conserve $\rho(L)$ à chaque fusion. Dans la paire réduite, Q6.2 ramène toute boucle à une boucle réduite. Ainsi $\rho(L(\mathcal B))$ est le groupe fondamental au sommet de base de $\mathcal B$, **libre par Q6.7**. Cela donne aussi le cas trivial, avec la base vide.

> [!METHODE]
> On peut enlever un aller-retour réel même avant que le graphe soit réduit. À ce stade, on ne supprime que la traversée d'une arête suivie de cette même arête en sens inverse. La conversion de toute paire de lettres inverses en un aller-retour devient valable après les fusions.

> [!METHODE]
> Si le générateur est une lettre barrée, le circuit de longueur un est une boucle étiquetée par sa lettre positive parcourue en sens inverse. Des générateurs égaux au mot vide ne nécessitent aucun circuit.

### Q7.3

> [!INDICATION]
> Transformez la preuve précédente en étapes de calcul. Comptez les sommets, les arêtes et les fusions à partir de la longueur totale des générateurs.

> [!INDICATION]
> Pour détecter un conflit, comparez les destinations accessibles avec la même lettre depuis un sommet et faites l'analogue pour les arrivées. Comptez aussi le coût d'écriture des mots de la base.

#### Solution

On construit les circuits de Q7.2, on fusionne jusqu'à ce que le graphe soit réduit, puis on calcule un arbre couvrant par Q6.5. Pour chaque arête hors de l'arbre, on lit le mot $b_e$ en utilisant les chemins de l'arbre. **La liste de ces mots est une base de $G$.**

Posons $N=\sum_{i=1}^m|h_i|$. Le graphe initial a au plus $N+1$ sommets et $N$ arêtes. On donne d'abord un indice à chacune des lettres rencontrées, en $O((N+1)^2)$ opérations par recherche dans la liste des lettres déjà vues. Pour trouver un conflit, on constitue les listes de départ et d'arrivée. On traite les listes de départ sommet par sommet. Pour chaque lettre rencontrée au sommet courant, on mémorise la première destination et on détecte les destinations différentes. Un tableau indexé par lettre porte aussi le numéro du sommet où la case a été utilisée, ce qui évite de réinitialiser ce tableau à chaque sommet. On fait de même pour les arrivées.

Après une fusion, un balayage remplace les deux sommets par leur représentant dans la liste des arêtes. Des triples identiques peuvent être gardés provisoirement, puisqu'un conflit exige deux extrémités distinctes. Quand il n'y a plus de conflit, un dernier balayage garde une seule arête par couple formé du sommet de départ et de la lettre. Les balayages coûtent $O(N+1)$ par fusion et il y a au plus $N$ fusions.

Le parcours du graphe réduit est linéaire en sa taille. On conserve les parents dans l'arbre et on déroule chacun des deux chemins nécessaires pour écrire chaque $b_e$. Au plus $N$ mots de longueur au plus $2N+1$ sont écrits. **Le temps total est donc $O(m+(N+1)^2)$**, sortie explicite comprise.

> [!METHODE]
> Une arête est stockée avec son départ, sa lettre et son arrivée. Après fusion, l'identification s'applique aux deux extrémités. Les doublons peuvent être conservés pendant les balayages parce que le test compare la valeur de l'extrémité opposée au sommet en cours.

> [!PIEGE]
> Le nombre de mots sortis est au plus linéaire en $N$, mais chaque mot peut emprunter deux chemins longs dans l'arbre. Il faut compter la longueur de la base lorsqu'on rend les mots explicitement.

## Partie 8 — Représentations des groupes libres

Dans les deux représentations, l'existence du morphisme résulte des valeurs imposées sur les générateurs. La question centrale est l'injectivité. Les matrices permettent de suivre un point dans le plan, et les séries permettent d'extraire un coefficient.

**Rappel de cours.** Un morphisme de groupes est injectif si son noyau est trivial. Pour les séries formelles sur les mots, le coefficient d'un produit en un mot $v$ s'obtient en sommant sur les coupures de $v$ en deux facteurs. Chaque mot admet un nombre fini de coupures, ce qui suffit à définir le produit.

### Q8.1

> [!INDICATION]
> Sur un point dont $|y|$ domine $|x|$, comparez le signe et le module de $x+2y$ et de $x-2y$ à ceux de $y$. Éloignez-vous des frontières communes.

> [!INDICATION]
> Lisez un mot réduit de droite à gauche comme une suite d'applications matricielles. Choisissez le cône de départ en fonction des deux lettres extrêmes, de façon à pouvoir comparer la région initiale et la région finale.

#### Solution

Les matrices

$$\alpha=\begin{pmatrix}1&2\\0&1\end{pmatrix}$$

et

$$\beta=\begin{pmatrix}1&0\\2&1\end{pmatrix}$$

ont pour déterminant $1$. Q3.3 donne donc un morphisme $\varphi:F(\{a,b\})\to GL_2(\mathbb R)$ qui envoie $a$ sur $\alpha$ et $b$ sur $\beta$. Pour chaque lettre signée $c$, posons $M_c=\varphi(c)$ et notons $C_c$ l'intérieur de la région $Y_c$ donnée par l'énoncé. Les inégalités strictes qui définissent ces quatre cônes se lisent ainsi.

| Cône | Coordonnée dominante | Signes des coordonnées |
|---|---|---|
| $C_a$ | $\lvert x\rvert>\lvert y\rvert$ | mêmes signes, $xy>0$ |
| $C_{\bar a}$ | $\lvert x\rvert>\lvert y\rvert$ | signes opposés, $xy<0$ |
| $C_b$ | $\lvert y\rvert>\lvert x\rvert$ | mêmes signes, $xy>0$ |
| $C_{\bar b}$ | $\lvert y\rvert>\lvert x\rvert$ | signes opposés, $xy<0$ |

Sur les deux cônes à dominante verticale, $x+2y$ a le signe de $y$ et son module est strictement supérieur à $|y|$. Sur $C_a$, il en est de même. Ainsi $\alpha$ envoie ces trois cônes dans $C_a$. Sur les deux cônes à dominante verticale, $x-2y$ est de signe opposé à $y$ et son module est strictement supérieur à $|y|$. Sur $C_{\bar a}$, il en est de même. Cela donne l'énoncé analogue pour $\alpha^{-1}$. L'échange des coordonnées donne les deux résultats pour $\beta$ et $\beta^{-1}$. En résumé, pour $d\ne\bar c$,

$$M_c(C_d)\subseteq C_c.$$

Soit $u=c_1\cdots c_k$ un mot réduit non vide. Choisissons une lettre signée $d$ distincte de $\bar c_k$ et de $c_1$. En appliquant le produit matriciel de droite à gauche, on envoie $C_d$ dans $C_{c_k}$, puis dans $C_{c_{k-1}}$, et ainsi de suite jusqu'à $C_{c_1}$. Chaque étape est permise par la réduction de $u$. Les cônes $C_d$ et $C_{c_1}$ sont non vides et disjoints. Ainsi $\varphi(u)$ diffère de l'identité, et **$\varphi$ est injectif**.

> [!PIEGE]
> Les régions fermées dessinées partagent les axes et les diagonales. Par exemple, un point de la diagonale $x=-y$ reste sur une diagonale sous $\alpha$. La preuve utilise des cônes ouverts disjoints afin que le changement de cône entraîne le déplacement d'un point.

> [!METHODE]
> Le facteur le plus à droite agit le premier sur un vecteur colonne. La condition $c_{i-1}\ne\overline{c_i}$ est précisément celle qui permet d'itérer l'inclusion de cônes. Le choix de $d$ utilise cette règle pour la première application et garantit un cône final distinct.

### Q8.2

> [!INDICATION]
> Essayez une série supportée sur les puissances de $a$. Dans le coefficient de degré $k$ du produit, quelles contributions doivent se neutraliser ?

#### Solution

Pour $a\in A$, considérons la série formelle

$$S_a=\sum_{k\ge 0}(-1)^k a^k.$$

Dans chacun des produits $(1+a)S_a$ et $S_a(1+a)$, les coefficients de $a^k$ pour $k\ge 1$ sont $(-1)^k+(-1)^{k-1}$, donc nuls. Le coefficient du mot vide vaut $1$, et les autres mots ne figurent pas dans le produit. **Ainsi $S_a$ est l'inverse bilatère de $1+a$, qui appartient à $U(A)$.**

> [!METHODE]
> Dans le produit, chaque coefficient s'obtient par somme finie. L'alternance des signes construit donc un inverse coefficient par coefficient, sans hypothèse de convergence.

### Q8.3

> [!INDICATION]
> Décomposez le mot en blocs maximaux. Dans chaque facteur de la série image, étudiez les coefficients du mot vide et de la lettre qui forme le bloc.

> [!INDICATION]
> Le mot dont on cherche le coefficient a une lettre par bloc et aucune répétition voisine. Quelles longueurs peut-on choisir dans les différents facteurs ?

#### Solution

D'après Q8.2 et Q3.3, l'application $a\mapsto 1+a$ induit un morphisme $\varphi:F(A)\to U(A)$. Soit $w=c_1^{n_1}\cdots c_r^{n_r}$ un mot réduit non vide écrit en blocs maximaux, avec $n_i\ne 0$ et $c_i\ne c_{i+1}$. Le facteur $(1+c_i)^{n_i}$ est supporté sur les puissances de $c_i$ et a pour coefficient constant $1$. Son coefficient de $c_i$ est $n_i$. En effet, le coefficient de $c_i$ est additif lors du produit de séries de terme constant $1$, et les coefficients linéaires de $1+c_i$ et de son inverse sont respectivement $1$ et $-1$.

Dans le produit de ces $r$ facteurs, une contribution au coefficient du mot $c_1\cdots c_r$ ne peut utiliser une puissance $c_i^k$ avec $k\ge 2$, car cela créerait deux lettres égales voisines. Comme le mot a longueur $r$, on doit prendre exactement une lettre dans chacun des $r$ facteurs.

$$[c_1\cdots c_r]\,\varphi(w)=\prod_{i=1}^{r}n_i.$$

Ce coefficient est non nul, alors qu'il est nul dans la série unité. **Le morphisme $\varphi$ est injectif.**

> [!PIEGE]
> Les lettres ne commutent pas dans l'anneau des séries. C'est leur ordre dans le mot $c_1\cdots c_r$, et en particulier l'absence de répétitions adjacentes, qui exclut de prendre deux lettres dans un même facteur.

> [!METHODE]
> Les blocs négatifs ne posent pas de difficulté de signe. Pour une série à terme constant $1$, le coefficient de la lettre au premier degré dans son produit avec l'inverse est nul. Le coefficient correspondant dans l'inverse est donc l'opposé de celui de départ.

## Bilan

- **Réduction de mots.** Q2.2 et Q2.3 donnent un modèle de preuve d'unicité par récurrence forte. Q2.4 montre comment l'invariant sur les préfixes transforme cette preuve en un algorithme linéaire.
- **Morphismes et rang.** Revoir l'unicité d'un morphisme sur une partie génératrice et la construction d'une application linéaire par les images d'une base. Q4.2.1 fournit un exemple d'inverse explicite, Q4.2.2 une obstruction additive à la génération, et Q4.3 une comparaison de dimensions.
- **Conjugaison.** Q5.1 identifie la partie du mot qui reste après retrait des extrémités inverses. Le test de rotation de Q5.4 s'appuie sur cette réduction et sur l'argument de Q5.3, qui raccourcit le conjugateur.
- **Graphes et sous-groupes.** Q6.5 et Q6.7 sont à reprendre ensemble. Les arêtes de découverte forment l'arbre et chacune des autres arêtes donne une boucle de base. Pour Q7.1, entraînez-vous à relever le chemin quotient en vérifiant le départ, chaque raccord et l'arrivée.
- **Injectivité.** Relisez Q4.4.2, Q8.1 et Q8.3 en identifiant à chaque fois ce qui prouve qu'un mot réduit non vide a une image distincte du neutre. Les trois preuves utilisent respectivement un mot réduit, le déplacement d'un point et un coefficient non nul.
