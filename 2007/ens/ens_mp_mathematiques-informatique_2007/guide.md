# ENS MP — Mathématiques-informatique 2007 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Peut-on décider si deux écritures désignent le même élément d’un groupe en effaçant simplement des paires de lettres voisines ? Dans un **groupe libre**, cette opération suffit. Le sujet en fait un algorithme, puis s’en sert pour résoudre deux autres problèmes, reconnaître les éléments conjugués et calculer une base d’un sous-groupe donné par des générateurs.

Cette épreuve de **quatre heures** comprend huit parties et 38 questions ou sous-questions. Le texte demande d’expliquer le principe des algorithmes. Il suffit de décrire les opérations, de justifier leur résultat et, quand la question le demande, d’en calculer le coût.

- **Parties 1 à 3.** Les rappels sur les morphismes de monoïdes et les sous-groupes préparent la construction du groupe des mots réduits. Q2.3 et Q3.3 sont les deux résultats à garder sous les yeux.
- **Parties 4 et 5.** L’algèbre linéaire permet de comparer des bases. On étudie ensuite la conjugaison en déplaçant les lettres d’une extrémité d’un mot à l’autre.
- **Parties 6 et 7.** Les chemins dans des graphes étiquetés permettent de construire une base. Ce sont les parties les plus longues à assimiler. Il faut distinguer la réduction d’un mot, celle d’un chemin et celle d’un graphe.
- **Partie 8.** On retrouve l’injectivité d’un morphisme par deux méthodes indépendantes, l’une géométrique, l’autre fondée sur les coefficients de séries formelles.

**Gestion du temps.** On peut réserver une heure aux trois premières parties, une heure au rang et à la conjugaison, une heure et quart aux graphes puis trois quarts d’heure aux représentations et à la relecture. Les questions Q1.1.1 à Q1.2.2, Q2.1, Q3.2 et Q6.4 se traitent directement. En cas de blocage en Q6.7, Q7.1 se cherche séparément. Q8.2 et Q8.3 sont accessibles en admettant Q3.3.

## 1 — Préliminaires

**Rappel de cours.** Une loi associative avec élément neutre définit un monoïde. Le sujet exige d’un morphisme de monoïdes qu’il respecte à la fois le neutre et le produit. Dans un groupe, chaque élément possède de plus un inverse. La notation $\varphi^{-1}$ peut donc désigner une application réciproque, tandis que $\varphi(x)^{-1}$ désigne l’inverse d’un élément du groupe d’arrivée.

### Q1.1.1

> [!INDICATION]
> Écrire les deux propriétés à vérifier pour une application qui part de $N$. Comment revenir à des éléments de $M$ pour utiliser les hypothèses sur $\varphi$ ?

#### Solution

Écrivons $\psi=\varphi^{-1}$. L’égalité $\varphi(1_M)=1_N$ donne $\psi(1_N)=1_M$.

Soient $s,t$ dans $N$. Par bijectivité, leurs antécédents sont $x=\psi(s)$ et $y=\psi(t)$. La propriété de morphisme donne

$$\varphi(x\odot y)=s\otimes t.$$

L’élément $x\odot y$ est donc l’unique antécédent de $s\otimes t$, soit

$$\boxed{\psi(s\otimes t)=\psi(s)\odot\psi(t)}.$$

**La réciproque est un morphisme** de $N$ dans $M$.

### Q1.1.2

> [!INDICATION]
> Pour reconnaître l’inverse d’un élément, chercher un produit qui donne le neutre.

#### Solution

Appliquons $\varphi$ à $x\odot x^{-1}$ puis à $x^{-1}\odot x$. Ces deux produits valent $1_M$, donc

$$\varphi(x)\otimes\varphi(x^{-1})=1_N,$$

$$\varphi(x^{-1})\otimes\varphi(x)=1_N.$$

Dans un groupe, l’inverse d’un élément est unique. Il vient

$$\boxed{\varphi(x^{-1})=\varphi(x)^{-1}}.$$

> [!PIEGE]
> Aucune bijectivité de $\varphi$ n’intervient ici. Même le morphisme constant de valeur $1_N$ respecte les inverses.

### Q1.2.1

> [!INDICATION]
> Représenter chaque produit par la liste de ses facteurs. Que représente la liste vide ?

> [!INDICATION]
> Pour la minimalité, partir d’un sous-monoïde quelconque contenant $R$ et raisonner sur le nombre de facteurs.

#### Solution

Soit $R^*$ l’ensemble des produits finis d’éléments de $R$, produit vide compris. La liste vide fournit $1_M$ et les listes à un terme fournissent tous les éléments de $R$. L’associativité assure que le produit correspondant à deux listes mises bout à bout est le produit de leurs valeurs respectives. On reste donc dans $R^*$.

Considérons un sous-monoïde $P$ qui contient $R$. Le produit vide est dans $P$. Supposons que tous les produits à $k$ facteurs de $R$ soient dans $P$. La stabilité de $P$ permet d’y adjoindre à droite un facteur de $R$. Par récurrence, $P$ contient tous les produits finis. Ainsi **$R^*$ est le plus petit sous-monoïde contenant $R$**.

### Q1.2.2

> [!INDICATION]
> Écrire l’inverse d’un produit de deux éléments, puis généraliser. Examiner la provenance de chaque nouveau facteur.

#### Solution

Avec $S=R\cup R^{-1}$, on sait déjà que $S^*$ est un sous-monoïde. L’inverse du produit vide est le produit vide. Pour les autres produits, on a

$$(s_1\cdots s_k)^{-1}=s_k^{-1}\cdots s_1^{-1}.$$

Chaque facteur du second membre est dans $S$ puisque le passage à l’inverse échange $R$ et $R^{-1}$. Ainsi $S^*$ est un sous-groupe. Tout sous-groupe contenant $R$ doit contenir les inverses des éléments de $R$, puis tous les produits d’éléments de $S$ par Q1.2.1. On obtient

$$\boxed{\langle R\rangle=(R\cup R^{-1})^*}.$$

> [!METHODE]
> Pour identifier un ensemble engendré, vérifier d’abord qu’il contient les générateurs et qu’il est stable sous les opérations requises. Montrer ensuite que tout ensemble satisfaisant ces conditions le contient. Cette double vérification servira pour les lacets de Q7.2.

## 2 — Mots réduits

Pour former $\widetilde A$, on conserve les lettres de $A$. À chaque lettre $a$ on adjoint une nouvelle lettre $\bar a$. On a $\overline{\bar a}=a$. Ainsi les deux facteurs $a\bar a$ et $\bar a a$ peuvent s’effacer. La notation $u\xrightarrow{\infty}v$ autorise ici un nombre **fini** de suppressions, éventuellement nul.

### Q2.1

> [!INDICATION]
> Trouver un entier naturel qui décroît strictement à chaque opération. Pour le calcul, numéroter les lettres avant toute suppression.

#### Solution

À chaque étape, la longueur diminue de deux. Après au plus $\lfloor |u|/2\rfloor$ étapes, le processus s’arrête nécessairement. Si l’on continue tant qu’une paire inverse existe, le dernier mot obtenu est donc réduit. Cette preuve donne **l’existence d’au moins un réduit**.

Pour le calcul, conservons les numéros d’origine, de 1 à 19. Le mot se lit par groupes de quatre lettres, puis trois.

$$u=ab\bar a a\,\bar b\bar b aa\,b\bar b\bar a\bar a\,aab\bar b\,\bar a ab.$$

1. **Positions 3 et 4.** On efface $\bar a a$.
2. **Positions 2 et 5.** Après le premier retrait, $b$ et $\bar b$ sont voisins et s’effacent.
3. **Positions 9 et 10.** On efface $b\bar b$.
4. **Positions 8 et 11.** La suppression précédente rapproche $a$ et $\bar a$. On les efface.
5. **Positions 7 et 12.** Toutes les lettres de 8 à 11 ont disparu. On efface à nouveau $a\bar a$.
6. **Positions 15 et 16.** On efface $b\bar b$.
7. **Positions 14 et 17.** On efface les lettres $a$ et $\bar a$ devenues voisines.

On lit les lettres restantes aux positions 1, 6, 13, 18 et 19. Il n’y a plus de paire inverse. Le résultat a bien cinq lettres après sept suppressions.

$$\boxed{v=a\bar b aab}.$$

### Q2.2

> [!INDICATION]
> Dessiner les deux intervalles de longueur deux correspondant aux suppressions. Combien de positions peuvent-ils avoir en commun ?

> [!INDICATION]
> En cas de chevauchement partiel, choisir la première des trois lettres. Les deux autres sont alors imposées.

#### Solution

On compare les positions supprimées dans $u$ pour obtenir respectivement $x$ et $y$.

- **Deux positions communes.** La même paire a été effacée. On peut prendre $z=x$ puisque $x=y$.
- **Aucune position commune.** Chaque paire est intacte après la suppression de l’autre, même si les deux paires se suivaient. Depuis $x$ comme depuis $y$, on efface la paire restante. On obtient le mot $z$ formé des lettres de $u$ qui n’appartenaient à aucune des deux paires.
- **Une position commune.** Le facteur s’écrit $c\bar c c$, car la barre est une involution. Que l’on efface les deux premières lettres ou les deux dernières, il reste $c$ entre le même préfixe et le même suffixe. On a encore $x=y$.

**Chaque successeur rejoint donc un même mot en zéro ou une étape.**

### Q2.3

> [!INDICATION]
> Comparer deux réductions qui aboutissent à des mots réduits. Commencer par regarder leur tout premier pas.

> [!INDICATION]
> Après avoir appliqué Q2.2, poursuivre la réduction du mot de rencontre. À quels mots plus courts que $u$ peut-on appliquer une récurrence forte ?

#### Solution

L’existence est acquise par Q2.1. Pour l’unicité, supposons le résultat vrai pour tout mot strictement plus court que $u$. Si $u$ est déjà réduit, il n’admet aucune suppression et il est son unique réduit. Cela traite en particulier les longueurs zéro et un.

Dans le cas contraire, choisissons deux suites complètes de réductions, aboutissant respectivement à $v$ et $v'$. Appelons $x$ et $y$ les mots obtenus après la première suppression de chaque suite. D’après Q2.2, il existe un mot $z$ accessible à la fois depuis $x$ et depuis $y$. Par Q2.1, on peut réduire $z$ jusqu’à un mot réduit $t$.

Le mot $x$ admet donc $v$ et $t$ comme réduits. Comme $x$ est plus court que $u$, l’hypothèse de récurrence donne $v=t$. Le même argument pour $y$ donne $v'=t$. Les deux résultats coïncident. C’est **l’unicité du réduit**, désormais noté $\rho(u)$.

> [!PIEGE]
> La décroissance de la longueur prouve la terminaison. Pour l’unicité, le point décisif est que les deux premiers choix possibles peuvent être raccordés. Il faut ensuite utiliser la récurrence pour comparer les fins des deux suites.

### Q2.4

> [!INDICATION]
> Supposer que le préfixe déjà parcouru est réduit. Où peut apparaître une nouvelle paire quand on lit une lettre ?

> [!INDICATION]
> Choisir une structure qui permet de consulter et de retirer sa dernière lettre en temps constant.

#### Solution

On utilise une **pile**, dont le sommet est la dernière lettre du mot courant. Elle est vide avant la première lecture. On lit le mot une seule fois, de gauche à droite.

- Si la lettre lue est $c$ et si le sommet existe et vaut $\bar c$, on enlève le sommet. La lettre lue est consommée.
- Sinon, on empile $c$.

L’invariant est que la pile lue du fond au sommet contient le réduit du préfixe déjà parcouru. C’est vrai pour le préfixe vide. Quand on lit $c$, on peut commencer par réduire l’ancien préfixe, car toutes ses suppressions restent possibles. La seule paire inverse éventuelle se trouve alors à la jonction avec $c$. L’enlever laisse un préfixe d’un mot réduit, donc un mot réduit. S’il n’y a pas de paire, le mot prolongé est lui-même réduit. Q2.3 prouve l’invariant dans les deux cas.

Avec un tableau et un indice de sommet, chaque lettre coûte un nombre borné d’opérations. La restitution finale demande au plus $n$ lectures. Le mot $a^n$ doit être restitué intégralement, donc le coût linéaire est optimal pour une sortie explicite.

$$\boxed{T(n)=\Theta(n)}.$$

La pile occupe au plus $n$ cases. Si le tableau d’entrée est modifiable, les lettres empilées peuvent occuper son début, car leur nombre ne dépasse jamais le nombre de lettres déjà lues.

> [!METHODE]
> Le coût vient du mode de suppression. En décalant tout le suffixe du tableau après chaque paire effacée au début de $(a\bar a)^k$, on déplacerait successivement $2k-2$, puis $2k-4$ lettres, et ainsi de suite. La pile évite cette somme quadratique.

## 3 — Groupes libres

**Rappel de cours.** Pour prouver qu’une loi interne définit un groupe, on vérifie l’associativité, le neutre et les inverses. Ici $uv$ désigne la concaténation, tandis que $u\odot v$ désigne son réduit. La notation $\bar u$ inverse l’ordre des lettres et barre chacune d’elles. Ainsi $\overline{ab}=\bar b\bar a$.

### Q3.1

> [!INDICATION]
> Si l’on sait effectuer une suppression dans un mot, peut-on encore l’effectuer lorsqu’il est entouré de deux autres mots ?

> [!INDICATION]
> Comparer les deux parenthésages avec une réduction du même mot de trois facteurs. Pour l’inverse, observer la jonction centrale.

#### Solution

Choisissons une suite de suppressions qui réduit $q$ à $\rho(q)$. Les mêmes suppressions transforment $pqr$ en $p\,\rho(q)\,r$. L’unicité de Q2.3 donne l’identité utile pour toute la suite

$$\boxed{\rho(p\,\rho(q)\,r)=\rho(pqr)}.$$

L’énoncé définit la loi sur les mots réduits et demande une identité pour des mots quelconques. Dans cette identité, on utilise encore la formule $x\odot y=\rho(xy)$. En commençant par le facteur de droite, on obtient

$$u\odot(v\odot w)=\rho\bigl(u\,\rho(vw)\bigr).$$

Le membre de droite est $\rho(uvw)$ par l’identité précédente. En commençant par le facteur de gauche, on trouve de même

$$(u\odot v)\odot w=\rho(uvw).$$

La loi est interne par définition et associative sur $F(A)$. Pour tout $u$ réduit, $\rho(u)=u$, donc le mot vide est neutre de chaque côté.

Enfin, si $\bar u$ contenait deux lettres voisines inverses, en renversant l’ordre et en barrant les lettres on retrouverait une paire inverse dans $u$. Ainsi $\bar u$ est réduit. Dans $u\bar u$, la dernière lettre de $u$ s’annule avec la première de $\bar u$, puis la précédente avec la suivante, jusqu’au mot vide. Le même raisonnement vaut pour $\bar u u$. Ainsi **$F(A)$ est un groupe** et

$$\boxed{u^{-1}=\bar u}.$$

### Q3.2

> [!INDICATION]
> Comparer les deux ordres possibles d’un produit de deux lettres distinctes. Examiner ensuite le cas d’un alphabet à une lettre.

#### Solution

Supposons que $A$ possède deux lettres distinctes $a,b$. Les mots $ab$ et $ba$ sont déjà réduits et diffèrent dès la première lettre. Ils donnent donc des produits différents.

Si $A=\{a\}$, un mot réduit non vide ne peut passer de $a$ à $\bar a$ ni faire le changement inverse. Il est donc de la forme $a^k$ pour un entier relatif $k$, la puissance zéro représentant le mot vide. Les exposants s’ajoutent lors du produit, ce qui donne un groupe commutatif isomorphe à $(\mathbb Z,+)$. Sous la convention des alphabets non vides, **la commutativité équivaut à $|A|=1$.**

### Q3.3

> [!INDICATION]
> Commencer par l’unicité. Quelle valeur le morphisme doit-il prendre sur une lettre barrée ? Puis sur un produit de lettres ?

> [!INDICATION]
> Évaluer d’abord tous les mots dans $G$. Vérifier l’effet d’une suppression élémentaire sur cette évaluation.

#### Solution

Un morphisme prolongeant $\varphi$ doit envoyer $a$ sur $\varphi(a)$. L’image de $\bar a$ vaut alors $\varphi(a)^{-1}$ d’après Q1.1.2. Notons $\widetilde\varphi$ l’application ainsi définie sur les lettres signées. Un mot réduit étant le produit de ses lettres dans $F(A)$, ces valeurs déterminent entièrement le morphisme, s’il existe.

Pour l’existence, évaluons un mot quelconque dans $G$, sans changer l’ordre des facteurs.

$$P(c_1\cdots c_m)=\widetilde\varphi(c_1)\cdots\widetilde\varphi(c_m).$$

On impose $P(1)=1_G$. Les deux facteurs correspondant à $c\bar c$ ont pour produit $1_G$, même si $c$ est elle-même barrée. Par suppressions successives,

$$P(\rho(w))=P(w).$$

Ainsi, pour $u,v$ réduits, l’évaluation de leur produit réduit est celle de leur concaténation. Par construction de $P$,

$$P(u\odot v)=P(u)P(v).$$

La restriction de $P$ aux mots réduits est donc **l’unique morphisme $\varphi_F$ prolongeant $\varphi$**.

> [!METHODE]
> Cette propriété, dite universelle, permet de définir un morphisme en choisissant librement les images des lettres de $A$. Elle donne aussi un test d’égalité de deux morphismes issus de $F(A)$, en les comparant sur les seules lettres de $A$.

### Q3.4

> [!INDICATION]
> Partir d’une bijection entre les deux alphabets. Utiliser deux fois Q3.3, puis examiner les composées sur les lettres.

#### Solution

Soit $f:A\to B$ une bijection. En voyant les lettres comme des mots de longueur un, on prolonge $f$ en un morphisme $F(A)\to F(B)$, et $f^{-1}$ en un morphisme de sens contraire.

La composée de ces deux prolongements dans le premier sens envoie chaque $a$ sur $f^{-1}(f(a))$, donc sur $a$. Elle coïncide avec l’identité de $F(A)$ sur les générateurs, donc partout par Q3.3. L’autre composée fixe de même chaque lettre de $B$. Les deux prolongements sont réciproques, ce qui prouve

$$\boxed{F(A)\simeq F(B)}.$$

## 4 — Rang d’un groupe libre

Une partie $X$ est une base si le remplacement des lettres d’un alphabet auxiliaire par les éléments de $X$ induit un isomorphisme. Il faut pouvoir écrire tout élément à l’aide de $X$ et de ses inverses, et cette écriture doit être unique après réduction sur l’alphabet auxiliaire.

**Rappel de cours.** Un morphisme de groupes est injectif si et seulement si son noyau est trivial. En effet, dès que $f(x)=f(y)$, on a $f(x^{-1}y)=1$. Si seul le neutre a pour image le neutre, il vient $x=y$.

### Q4.1

> [!INDICATION]
> Tester d’abord la définition avec l’alphabet de départ. Pour comparer deux choix d’alphabet auxiliaire, composer les bijections en utilisant leur ensemble d’arrivée commun.

#### Solution

Choisissons $B=A$ et envoyons chaque lettre sur elle-même dans $F(A)$. L’identité de $F(A)$ est le prolongement correspondant, par Q3.3. C’est un isomorphisme, donc **$A$ est une base**.

Pour une partie $X$ donnée, prenons deux bijections $\varphi:B\to X$ et $\psi:C\to X$. Chaque lettre de $C$ peut être renommée en l’unique lettre de $B$ qui représente le même élément de $X$. La bijection de renommage est $f=\varphi^{-1}\circ\psi$. Elle induit un isomorphisme $f_F$ par Q3.4. Sur chaque lettre de $C$, on peut maintenant comparer les deux chemins vers $F(A)$. Q3.3 donne

$$\psi_F=\varphi_F\circ f_F.$$

Comme on peut aussi composer à droite par l’inverse de $f_F$, **les deux morphismes sont simultanément des isomorphismes ou ne le sont ni l’un ni l’autre**.

### Q4.2.1

> [!INDICATION]
> Comparer les écritures de $x$ et de $y$ en regardant leur préfixe commun. Pour isoler un facteur, choisir de quel côté multiplier par un inverse.

> [!INDICATION]
> Une fois $a$ et $b$ exprimés, remplacer $x,y$ par deux lettres nouvelles. Contrôler les deux composées des morphismes ainsi obtenus.

#### Solution

Dans ce calcul, les produits s’effectuent dans le groupe. Le mot $x=ab\bar a$ est le produit de $y=ab$ par $a^{-1}$ à droite. On a donc $xa=y$. En multipliant à gauche par $x^{-1}$, on obtient

$$\boxed{a=x^{-1}y}.$$

Puis $b=a^{-1}y$. Comme l’inverse de $x^{-1}y$ vaut $y^{-1}x$, il vient

$$\boxed{b=y^{-1}xy}.$$

Montrons que ces substitutions permettent de revenir aux lettres de départ dans les deux sens. Soit $f:F(\{c,d\})\to F(\{a,b\})$ le morphisme défini par $f(c)=x$ et $f(d)=y$. Par Q3.3, les expressions suivantes définissent un morphisme $g$ en sens inverse.

$$g(a)=c^{-1}d,$$

$$g(b)=d^{-1}cd.$$

Les expressions encadrées disent que $f(g(a))=a$ et $f(g(b))=b$. Ainsi $f\circ g$ est l’identité sur le groupe engendré par $a,b$.

Dans l’autre sens, le calcul donne

$$g(y)=(c^{-1}d)(d^{-1}cd).$$

Les facteurs centraux $d,d^{-1}$ disparaissent, puis $c^{-1},c$. Il reste $d$. Enfin $x=ya^{-1}$, donc

$$g(x)=d(d^{-1}c).$$

Il reste $c$. Par Q3.3, $g\circ f$ est aussi l’identité. Le morphisme $f$ est bijectif et **$\{ab\bar a,ab\}$ est une base**.

> [!PIEGE]
> Exprimer les deux lettres de départ à l’aide de $x$ et $y$ prouve la surjectivité. Vérifier que $g$ redonne $c$ et $d$ prouve l’injectivité sans supposer qu’une famille génératrice est libre.

### Q4.2.2

> [!INDICATION]
> Au lieu d’essayer de former tous les produits possibles, chercher une quantité additive que l’effacement d’une paire inverse laisse inchangée.

#### Solution

À un mot $w$, associons le nombre d’occurrences de $a$ diminué de celui de $\bar a$. Cette différence est additive par concaténation et invariante par réduction. Elle définit donc un morphisme $\ell$ à valeurs dans $(\mathbb Z,+)$.

Calculons sa valeur sur les images des deux lettres auxiliaires.

$$\ell(ab\bar a\bar b)=0,$$

$$\ell(b\bar a\bar b a)=0.$$

La composée $\ell\circ\varphi_F$ est donc nulle sur les générateurs $c,d$, puis sur tout $F(\{c,d\})$. Or $\ell(a)=1$. Il est impossible d’obtenir $a$ comme image. **Le morphisme proposé n’est pas surjectif, donc les deux mots ne forment pas une base.**

> [!METHODE]
> Un morphisme vers un groupe additif peut suffire à exclure l’appartenance à un sous-groupe. La question suivante emploie simultanément un compteur signé par lettre.

### Q4.3.1

> [!INDICATION]
> Partir d’un générateur $a$ en haut à gauche du diagramme. Suivre les deux chemins jusqu’en bas à droite pour déterminer la valeur à prescrire sur un vecteur de base.

#### Solution

Ici $\rho:B\to E_B$ désigne la bijection de l’énoncé qui attribue un vecteur de base à chaque lettre de $B$. Le morphisme $\rho_F$ additionne ces vecteurs avec les signes donnés par les lettres. Il en va de même de $\sigma_F$ pour $A$.

**Rappel de cours.** Pour définir une application linéaire de $V(A)$ vers $V(B)$, on peut choisir librement dans l’espace d’arrivée l’image de chaque vecteur d’une base de l’espace de départ. Les valeurs sur les autres vecteurs sont imposées par linéarité.

Or $E_A$ est la famille des $\sigma(a)$ pour $a\in A$. Définissons donc $\widehat\varphi$ par

$$\widehat\varphi(\sigma(a))=\rho_F(\varphi(a)).$$

La composée $\widehat\varphi\circ\sigma_F$ est un morphisme de groupes puisque toute application linéaire respecte l’addition. Le chemin qui consiste à appliquer $\varphi$, puis $\rho_F$, est aussi un morphisme. La prescription sur la base les rend égaux sur $A$. Par Q3.3,

$$\boxed{\rho_F\circ\varphi=\widehat\varphi\circ\sigma_F}.$$

### Q4.3.2

> [!INDICATION]
> Pour prouver qu’une application linéaire est surjective, que suffit-il de trouver dans son image ? Utiliser la surjectivité de $\varphi$ sur les mots d’une seule lettre.

#### Solution

Soit $b\in B$. Il existe $u\in F(A)$ tel que $\varphi(u)=b$. En évaluant le diagramme de Q4.3.1 en $u$, on obtient

$$\widehat\varphi(\sigma_F(u))=\rho(b).$$

L’image de $\widehat\varphi$ contient donc tous les vecteurs de $E_B$. Puisque c’est un sous-espace, elle contient toutes leurs combinaisons linéaires réelles. Ainsi $\widehat\varphi$ est surjective. Son rang vaut $\dim V(B)$ et ne dépasse pas $\dim V(A)$. Par définition des dimensions,

$$\boxed{|B|\leq |A|}.$$

> [!PIEGE]
> Les coordonnées des vecteurs $\rho_F(w)$ dans $E_B$ sont des entiers. Ainsi, la moitié d’un vecteur de base ne figure pas dans l’image de $\rho_F$. C’est la linéarité de $\widehat\varphi$ qui donne accès à tous les coefficients réels.

### Q4.3.3

> [!INDICATION]
> Utiliser la définition d’une base, puis appliquer l’inégalité de Q4.3.2 dans deux sens.

#### Solution

Soit $X$ une base de $F(A)$ et choisissons un alphabet $B$ comme dans la définition. Son cardinal vaut $|X|$ et on dispose d’un isomorphisme de $F(B)$ vers $F(A)$. Sa surjectivité impose $|A|\leq |B|$. Sa réciproque est également un morphisme surjectif par Q1.1.1, donc $|B|\leq |A|$. Il vient

$$\boxed{|X|=|A|}.$$

Ce cardinal est le **rang** de $F(A)$. La base peut changer, comme en Q4.2.1, mais sa taille est fixée.

### Q4.4.1

> [!INDICATION]
> Écrire deux copies consécutives de l’image de $c_i$, puis calculer séparément l’image de $c_i^{-1}$.

#### Solution

Le mot $\varphi(c_i)=a^ib a^{-i}$ est un conjugué de $b$. Quand on le multiplie par lui-même, toutes les lettres du facteur central $a^{-i}a^i$ s’annulent. Pour une puissance positive, chaque copie supplémentaire augmente de un l’exposant du bloc central de $b$, sans modifier les deux blocs extérieurs de $a$.

Pour traiter une puissance négative, prenons d’abord l’inverse du mot entier, en renversant l’ordre des facteurs.

$$\varphi(c_i^{-1})=a^i b^{-1}a^{-i}.$$

Le même calcul sur $|k|$ copies de cet inverse donne, comme pour $k$ positif,

$$\boxed{\varphi(c_i^k)=a^i b^k a^{-i}}.$$

Comme $k$ est non nul, le bloc central sépare bien les deux puissances de $a$.

### Q4.4.2

> [!INDICATION]
> Chercher à exclure du noyau tout mot réduit non vide. Regrouper d’abord les lettres ayant le même indice en blocs maximaux.

> [!INDICATION]
> Entre deux blocs consécutifs, calculer l’exposant de $a$ qui subsiste. Que signifierait son annulation ?

#### Solution

Soit $w$ un mot réduit non vide. Les lettres consécutives de même indice ont nécessairement le même signe, sinon elles se simplifieraient. On peut donc écrire

$$w=c_{i_1}^{k_1}\cdots c_{i_m}^{k_m}.$$

Chaque $k_j$ est non nul et deux indices consécutifs sont différents. Par Q4.4.1, chaque bloc fournit une puissance de $b$ encadrée de deux puissances de $a$. À la jonction des blocs de numéros $j-1$ et $j$, la réduction donne

$$\rho(a^{-i_{j-1}}a^{i_j})=a^{i_j-i_{j-1}}.$$

La différence des indices est non nulle, même lorsque les indices décroissent. Ainsi l’image commence par $a^{i_1}b^{k_1}$. Pour chaque $j$ de 2 à $m$, on ajoute, dans l’ordre du mot, le bloc $a^{i_j-i_{j-1}}b^{k_j}$. On termine par $a^{-i_m}$.

Cette écriture alterne des blocs non vides de deux lettres de base distinctes. Il n’y a plus de suppression possible, et au moins le premier bloc de $b$ subsiste. L’image de $w$ diffère donc du neutre. **Le noyau est trivial et $\varphi$ est injectif.**

> [!METHODE]
> Par exemple, pour $w=c_2^{-1}c_1^2c_2$, les deux différences d’indices sont $-1$ puis $1$. L’image réduite est $a^2 b^{-1}a^{-1}b^2ab a^{-2}$. Les deux occurrences de l’indice 2 ne se rencontrent jamais. Seuls les indices voisins doivent être distincts.

### Q4.4.3

> [!INDICATION]
> Une injection de groupes est un isomorphisme sur son image. Identifier l’image du morphisme précédent en faisant varier l’alphabet de départ.

#### Solution

Pour tout entier $n\geq 1$, Q4.4.2 fournit un isomorphisme de $F(\{c_1,\ldots,c_n\})$ sur le sous-groupe

$$H_n=\langle aba^{-1},\,a^2ba^{-2},\,\ldots,\,a^nba^{-n}\rangle.$$

Ce groupe est libre de rang $n$ par Q4.3.3. En transportant $H_n$ par un isomorphisme de $F(\{a,b\})$ vers un groupe libre de rang deux donné, on y obtient **des sous-groupes libres de tout rang fini positif**.

Le cas du rang zéro correspond au sous-groupe trivial. Les définitions initiales imposent des alphabets et des bases non vides. Pour ce cas et pour les arbres de la partie 6, on les étend en convenant que $F(\varnothing)=\{1\}$ a pour base la famille vide. Le seul produit possible est alors le produit vide.

> [!PIEGE]
> L’inégalité de Q4.3.2 concerne une surjection. Elle ne donne aucune borne supérieure sur le rang d’un sous-groupe à partir du rang du groupe ambiant.

## 5 — Mots cycliquement réduits et conjugaison

Un mot réduit non vide peut encore présenter une paire inverse si l’on rapproche sa fin de son début. Il est **cycliquement réduit** si cette dernière paire est elle aussi exclue. Cela revient à dire que la concaténation du mot avec lui-même est réduite, puisque la seule nouvelle jonction est celle des deux copies. Le mot vide est cycliquement réduit par convention.

### Q5.1

> [!INDICATION]
> Comparer les deux lettres extrêmes, puis, si nécessaire, les deux lettres qui deviennent extrêmes après leur retrait. Conserver la trace du suffixe retiré.

> [!INDICATION]
> Pour les puissances, examiner séparément ce qui s’efface entre les copies et ce qui reste à la jonction des facteurs centraux.

#### Solution

On cherche une égalité de **mots**, avant toute réduction. Si $u$ est cycliquement réduit, on prend $v=u$ et $w=1$. Aucune factorisation avec $w$ non vide ne convient, car les deux lettres extrêmes seraient inverses.

Sinon, la première et la dernière lettre sont inverses. Retirons-les et recommençons sur le facteur restant, qui est réduit comme facteur de $u$. La longueur décroît de deux à chaque retrait, donc le procédé s’arrête. Le facteur final $v$ est cycliquement réduit. Notons $w$ le suffixe retiré, lu de gauche à droite dans le mot initial. Les lettres retirées à gauche constituent alors $\bar w$, d’où

$$\boxed{u=\bar w v w}.$$

Pour l’unicité, tant que les extrémités sont inverses, le facteur central ne peut pas encore être le mot restant et le retrait des deux lettres est imposé. Dès qu’elles ne sont plus inverses, aucun retrait supplémentaire n’est possible. Dans le cas vide, les trois facteurs sont nécessairement vides.

Supposons $u$ non vide. Le facteur $v$ est non vide, car $\bar w w$ contiendrait une paire inverse centrale si $w$ était non vide. Dans la concaténation de $n$ copies de $u$, chaque jonction $w\bar w$ s’efface. Il reste

$$\rho(u^n)=\bar w v^n w.$$

Il n’y a plus de suppression possible. Les jonctions extérieures étaient présentes dans $u$ et les jonctions intérieures sont réduites parce que $v$ est cycliquement réduit. La longueur obtenue est donc

$$|\rho(u^n)|=2|w|+n|v|.$$

Elle est strictement positive pour tout $n>0$. **Un élément différent du neutre ne peut avoir de puissance positive égale au neutre.**

> [!PIEGE]
> Dans $ab\bar a$, les lettres extrêmes ne sont pas voisines. Les retirer pour isoler $b$ change l’élément du groupe, tout en conservant sa classe de conjugaison. La réduction ordinaire, elle, laisse $ab\bar a$ intact.

### Q5.2

> [!INDICATION]
> Trouver un conjugateur pour chacune des trois propriétés. Pour la transitivité, développer deux conjugaisons successives en gardant l’ordre des facteurs.

#### Solution

Écrivons $C_w(u)=\bar w\odot u\odot w$. La relation $u\equiv v$ signifie que $v=C_w(u)$ pour un certain mot réduit $w$.

- **Réflexivité.** Le mot vide convient, car $C_1(u)=u$.
- **Symétrie.** Si $v=C_w(u)$, la conjugaison par $\bar w$ efface les deux facteurs ajoutés et donne $C_{\bar w}(v)=u$.
- **Transitivité.** Si $v=C_w(u)$ et $z=C_t(v)$, l’associativité donne

$$z=\bar t\odot\bar w\odot u\odot w\odot t.$$

Or $\bar t\odot\bar w$ est l’inverse de $w\odot t$. Le produit réduit $w\odot t$ conjugue donc $u$ en $z$. **La conjugaison est une relation d’équivalence.**

### Q5.3

> [!INDICATION]
> Pour vérifier qu’une rotation est une conjugaison, partir d’une coupure $u=rs$. Quel facteur faut-il faire passer du début à la fin ?

> [!INDICATION]
> Dans l’autre sens, isoler la première lettre du conjugateur. Que deviendraient les extrémités du résultat si cette lettre ne permettait aucune suppression au contact de $u$ ?

#### Solution

**De la rotation à la conjugaison.** Supposons $u=rs$ et $v=sr$. Dans $\bar r rsr$, la partie $\bar r r$ se réduit au mot vide. Le mot restant est $sr$, déjà réduit. Ainsi $v=C_r(u)$.

**De la conjugaison à la rotation.** Écrivons $v=\rho(\bar w u w)$ pour un mot réduit $w$. Raisonnons par récurrence sur $|w|$. Pour $w=1$, les mots sont égaux et le décalage nul convient.

Sinon écrivons $w=ct$, où $c$ est une lettre signée. Avant réduction, le mot à examiner est

$$\bar w u w=\bar t\,\bar c\,u\,c\,t.$$

Les deux côtés $\bar t\bar c$ et $ct$ sont réduits. Si rien ne s’annule aux deux jonctions avec $u$, le mot entier est réduit. Il commence et finit alors par deux lettres inverses puisque $w$ est non vide. Il ne pourrait donc être le mot cycliquement réduit $v$.

Une simplification doit avoir lieu. Les deux possibilités s’excluent, car $u$ ne peut à la fois commencer par $c$ et finir par $\bar c$.

- Si $u=cs$, on efface $\bar c c$ à gauche. Il reste $u_1=sc$.
- Si $u=s\bar c$, on efface $\bar c c$ à droite. Il reste $u_1=\bar c s$.

Dans chaque cas, $u_1$ est une rotation de $u$. En disposant les lettres sur un cercle, on voit que les mêmes paires voisines sont conservées, donc $u_1$ est encore cycliquement réduit. Il reste à étudier

$$v=\rho(\bar t u_1 t).$$

Le conjugateur $t$ est plus court d’une lettre. La récurrence fait de $v$ une rotation de $u_1$. Deux décalages se composent en ajoutant leurs valeurs modulo la longueur du mot. **La conjugaison de deux mots cycliquement réduits non vides équivaut donc à une permutation cyclique.**

### Q5.4

> [!INDICATION]
> Utiliser Q5.1 pour se placer dans les hypothèses de Q5.3. Traiter le neutre à part.

> [!INDICATION]
> En plaçant deux copies d’un même mot à la suite, quels facteurs de la longueur d’une copie peut-on lire ?

#### Solution

Pour chaque mot, on place deux indices aux extrémités et on les rapproche tant qu’ils désignent deux lettres inverses. On obtient les facteurs cycliquement réduits $v$ et $v'$ de Q5.1. Comme $u=C_w(v)$ et qu’une égalité analogue vaut pour $u'$, Q5.2 ramène le test à ces deux facteurs.

1. Si l’un est vide, on accepte uniquement si l’autre l’est aussi. Le neutre n’est conjugué qu’à lui-même.
2. Si leurs longueurs sont différentes, on refuse par Q5.3.
3. À longueur commune $m>0$, on cherche $v'$ comme facteur de $vv$. Écrivons $v=rs$. En commençant juste après le préfixe $r$ dans la première copie, on lit $sr$ sur $m$ lettres. Les $m$ positions de départ de la première copie donnent exactement toutes les rotations.

**On accepte dès qu’une occurrence est trouvée.** L’extraction des facteurs centraux demande un temps linéaire. La recherche directe utilise au plus $m$ comparaisons de lettres pour chacun des $m$ décalages, soit un temps total $O(|u|+|u'|+m^2)$.

> [!METHODE]
> Par exemple, en juxtaposant deux copies du mot $aab$, on obtient $aabaab$. Les trois fenêtres de longueur trois qui débutent dans la première copie donnent $aab$, $aba$ et $baa$. Comparer simplement les nombres d’occurrences des lettres autoriserait en général beaucoup trop de permutations.

## 6 — Groupe fondamental d’un graphe

**Rappel de cours.** Considérons une arête $e=(s,a,t)$. On peut aller de $s$ à $t$ en lisant $a$. Pour revenir par la même arête, on lit $\bar a$. Un chemin est réduit s’il ne revient jamais immédiatement par l’arête qu’il vient de traverser. Un graphe est réduit s’il y a, pour chaque lettre de $A$ et chaque sommet, au plus une arête sortante et au plus une arête entrante de cette étiquette.

La figure 1 illustre la différence. De $s_2$ partent deux arêtes étiquetées $a$. L’une va vers $s_3$, l’autre vers $s_4$. Le trajet $s_3\to s_2\to s_4$ se lit donc $\bar a a$. Le chemin ne contient aucun aller-retour immédiat et pourtant son étiquette s’efface. L’hypothèse de graphe réduit qui suit la figure est essentielle.

### Q6.1

> [!INDICATION]
> Après avoir parcouru une arête, identifier une arête disponible qui porte la lettre inverse. Pourquoi aucune autre ne convient-elle ?

#### Solution

Un aller-retour immédiat s’écrit $e\bar e$ et se lit $c\bar c$. Si le chemin n’est pas réduit, son étiquette ne l’est donc pas non plus.

Réciproquement, fixons un sommet et une lettre de $\widetilde A$. Pour une lettre positive $a$, la définition du graphe réduit donne au plus un départ portant cette lettre. Pour une lettre $\bar a$, les départs correspondent aux arrivées portant $a$ dans le graphe initial. Il y en a encore au plus un.

Si l’étiquette contient $c\bar c$, soit $e$ l’arête qui a fourni $c$. Au sommet où l’on se trouve après cette traversée, $\bar e$ permet de lire $\bar c$. Par unicité, c’est l’arête empruntée au pas suivant. Il s’agit donc d’un aller-retour. **La réduction du chemin et celle de son étiquette sont équivalentes.**

> [!METHODE]
> En partant d’un sommet fixé, la première lettre détermine au plus un pas. Par récurrence, un mot donné détermine au plus un chemin de ce sommet. L’existence d’un tel chemin dépend du mot. Cette distinction intervient en Q6.7.

### Q6.2

> [!INDICATION]
> Effectuer une suppression dans l’étiquette. Regarder où se trouvait le chemin juste avant et juste après les deux pas supprimés.

#### Solution

Dans un chemin de $s$ à $t$ d’étiquette $x$, chaque paire de lettres inverses correspond à deux pas qui empruntent la même arête en sens opposés, d’après Q6.1. En retirant ces deux pas, on peut donc raccorder la suite du chemin à la partie déjà parcourue, en conservant le départ $s$ et l’arrivée $t$.

On répète cette opération jusqu’à ce que l’étiquette soit réduite. Q2.3 identifie alors cette étiquette à $\rho(x)$. Q6.1 montre que **le chemin obtenu est réduit et relie encore $s$ à $t$**. S’il est vide, les deux sommets coïncident.

### Q6.3

> [!INDICATION]
> Traduire le neutre, l’inverse et le produit en opérations sur des chemins qui commencent et finissent au même sommet.

#### Solution

Un chemin de $s_0$ à $s_0$ est appelé un lacet basé en $s_0$. Par Q6.1, les étiquettes des lacets réduits appartiennent à $F(A)$.

- Le chemin vide en $s_0$ a pour étiquette $1$.
- Lire un lacet réduit en sens inverse donne encore un lacet réduit. Les lettres sont lues dans l’ordre inverse et chacune est barrée. L’étiquette obtenue est donc l’inverse du mot initial.
- Si deux lacets réduits portent $u$ et $v$, leur concaténation porte $uv$. Il peut y avoir un aller-retour à la jonction. Q6.2 fournit un lacet réduit de même base et d’étiquette $\rho(uv)$, précisément le produit de groupe recherché.

Ainsi **$G(\Gamma,s_0)$ est un sous-groupe de $F(A)$.**

### Q6.4

> [!INDICATION]
> Appliquer la définition d’une forêt à une paire de sommets identiques. Quel chemin existe déjà ?

#### Solution

Le chemin vide est un chemin réduit de $s_0$ à $s_0$. Dans une forêt, il y a au plus un tel chemin. C’est donc le seul, même si le graphe a plusieurs composantes. On obtient

$$\boxed{G(\Gamma,s_0)=\{1\}}.$$

### Q6.5

> [!INDICATION]
> Faire croître un sous-graphe à partir de $s_0$. Choisir les arêtes de façon à ne créer aucun cycle.

> [!INDICATION]
> Lorsqu’un sommet vient d’être ajouté avec une seule arête, peut-il être intérieur à un chemin réduit du sous-graphe construit ?

#### Solution

Utilisons un parcours en largeur. On marque $s_0$ et on le place dans une file. À chaque tour, on retire le premier sommet de la file et on examine toutes les arêtes qui y arrivent ou en partent. Pour chaque voisin encore non marqué, on le marque immédiatement, on l’ajoute à la file et on conserve l’arête qui a permis sa découverte. L’arête est conservée avec son orientation d’origine.

Le sous-graphe initial, réduit à $s_0$, est un arbre. À chaque ajout, le nouveau sommet n’a qu’une arête dans le sous-graphe. Pour y entrer et en ressortir, il faudrait faire un aller-retour. Les chemins réduits entre anciens sommets restent donc inchangés. Tout chemin réduit d’un ancien sommet au nouveau doit finir par l’unique arête ajoutée, précédée de l’unique chemin réduit vers son autre extrémité. L’unicité et la connexité sont préservées.

Si un sommet restait non marqué à la fin, un chemin depuis $s_0$ vers lui présenterait une première arête d’un sommet marqué vers un sommet non marqué. L’examen de cette arête aurait provoqué un marquage, d’où une contradiction. On a donc **un arbre couvrant** $T$. Chaque sommet autre que la racine a fourni une arête, donc

$$|E_T|=|V|-1.$$

Avec des listes d’incidence, chaque sommet quitte une fois la file et chaque arête est examinée depuis ses deux extrémités. Le temps est $O(|V|+|E|)$.

### Q6.6

> [!INDICATION]
> Pour exploiter une traversée de $s$ à $t$, en faire un lacet basé en $s_0$ en ajoutant des chemins dans l’arbre avant et après cette traversée.

> [!INDICATION]
> Multiplier les éléments obtenus pour deux traversées consécutives. Repérer le trajet dans l’arbre qui se simplifie au sommet commun.

#### Solution

Notons $P_s$ l’unique chemin réduit de $s_0$ à $s$ dans l’arbre couvrant. Appelons $x_s$ son étiquette. Le chemin $P_{s_0}$ est vide. Fixons une traversée $f=(s,c,t)$. Effectuons $P_s$, puis $f$, puis le retour le long de $P_t$. D’après Q6.2, ce lacet représente l’élément

$$B(f)=\rho(x_s c\bar x_t).$$

Trois cas se présentent.

- **Dans l’arbre**, quel que soit le sens de $f$, le lacet reste entièrement dans l’arbre. Q6.4 donne $B(f)=1$.
- **Hors arbre, dans le sens direct**, aucune des deux portions parcourues dans l’arbre ne peut contenir l’arête $e$. Les deux jonctions sont donc réduites, d’où $B(e)=b_e$.
- **Hors arbre, dans le sens inverse**, le lacet précédent est parcouru à l’envers. Ainsi $B(\bar e)=\overline{b_e}$.

Soit maintenant un lacet réduit de base $s_0$ et d’étiquette $x$. Notons $f_1,\ldots,f_k$ ses traversées dans l’ordre. Lorsqu’une traversée arrive en $t$ et que la suivante en repart, les deux lacets auxiliaires consécutifs font d’abord le trajet de $t$ à la racine, puis le trajet inverse. Le facteur $\bar x_t x_t$ s’efface. Les trajets supplémentaires au départ et à la fin sont vides. En utilisant Q3.1 pour effectuer les simplifications dans l’ordre choisi, on trouve

$$x=B(f_1)\odot\cdots\odot B(f_k).$$

Les termes issus de l’arbre valent le neutre. Si $x$ est non trivial, il reste au moins une traversée hors arbre. **Les $b_e$ et leurs inverses permettent ainsi d’écrire tout élément de $G(\Gamma,s_0)$.**

> [!METHODE]
> On peut aussi suivre le découpage proposé dans l’énoncé. Entre l’arrivée $t_i$ d’une arête hors arbre et le départ $s_{i+1}$ de la suivante, le chemin réduit dans l’arbre est unique. On le retrouve en passant par la racine puis en réduisant. Son étiquette est donc $\bar x_{t_i}\odot x_{s_{i+1}}$.

### Q6.7

> [!INDICATION]
> Q6.6 donne les générateurs. Pour vérifier qu’ils forment une base, donner un nom distinct à chaque arête hors arbre, indépendamment de son étiquette d’origine.

> [!INDICATION]
> Relever les noms des arêtes hors arbre dans l’ordre où un lacet les traverse, avec leur sens. Que devient ce relevé quand on retire un aller-retour du lacet ?

#### Solution

Pour chaque arête $e\in E\setminus E_T$, introduisons une lettre distincte $d_e$ dans un nouvel alphabet $D$. Le morphisme $f:F(D)\to G(\Gamma,s_0)$ défini sur les générateurs par

$$f(d_e)=b_e$$

est surjectif par Q6.6. Pour montrer l’injectivité, construisons un morphisme en sens inverse.

**Codage d’un chemin.** On parcourt un chemin $p$ en ignorant toutes les arêtes de l’arbre. Pour chaque arête hors arbre, on écrit $d_e$ dans le sens direct et $\bar d_e$ dans le sens inverse. On réduit le mot obtenu sur $\widetilde D$ et on appelle $\tau(p)$ le résultat.

Retirer un aller-retour ne change pas $\tau(p)$. En effet, si l’arête est dans l’arbre, les deux pas ont été ignorés. Sinon, on a ôté deux lettres inverses consécutives, ce qui préserve le réduit par Q2.3.

**Passage au groupe.** Soit $x\in G(\Gamma,s_0)$. Il existe un unique lacet réduit $p_x$ d’étiquette $x$ issu de $s_0$. L’existence est la définition de $G(\Gamma,s_0)$ et l’unicité découle de Q6.1, pas après pas. Posons

$$g(x)=\tau(p_x).$$

Pour multiplier $x$ et $y$, on concatène leurs deux lacets puis on retire des allers-retours par Q6.2. Le codage avant réduction se concatène et les retraits préservent sa valeur réduite. On obtient

$$g(x\odot y)=g(x)\odot g(y).$$

Le chemin vide fournit le neutre. Ainsi $g$ est un morphisme.

**Retour aux lettres.** Dans le lacet construit pour $b_e$, le seul passage hors arbre est $e$ dans le sens direct. Donc $g(f(d_e))=d_e$. Par Q3.3, on obtient

$$g\circ f=\mathrm{id}_{F(D)}.$$

Ainsi $f$ a un inverse à gauche, donc est injectif. Il est déjà surjectif. **Les $b_e$ forment une base** et, par le comptage de Q6.5, son cardinal vaut

$$\boxed{r=|E|-|V|+1}.$$

En l’absence d’arête hors arbre, le graphe est l’arbre lui-même. Le groupe est trivial par Q6.4 et sa base est vide avec la convention de Q4.4.3.

> [!PIEGE]
> On compte les arêtes de $E$, une fois chacune. La traversée en sens inverse crée la lettre inverse d’un générateur déjà compté. Par ailleurs, deux arêtes différentes portant toutes deux $a$ reçoivent deux noms distincts dans $D$.

## 7 — Sous-groupes d’un groupe libre

On travaille maintenant avec un graphe pointé $\mathcal A=(\Gamma,s_0)$ qui peut présenter des conflits entre arêtes de même étiquette. Le langage $L(\mathcal A)$ rassemble toutes les étiquettes des lacets basés en $s_0$. On réduit chaque mot de ce langage pour former $\rho(L(\mathcal A))$. Il faut suivre cet ensemble tout au long des fusions.

### Q7.1

> [!INDICATION]
> Distinguer les deux sens du passage entre le graphe initial et le graphe obtenu par fusion. Dans quel sens un chemin se transporte-t-il directement ?

> [!INDICATION]
> Pour revenir au graphe initial, choisir séparément un antécédent de chaque arête. Si deux pas ne se raccordent plus, utiliser les deux arêtes responsables de la fusion. Penser aussi aux extrémités du lacet.

#### Solution

La fusion identifie les sommets $v$ et $v'$ en un sommet $w$. Notons $\pi$ la projection correspondante, qui laisse les autres sommets inchangés.

**Projection.** Un pas initial de $s$ à $t$ a pour image un pas de même étiquette. Il va de $\pi(s)$ à $\pi(t)$, y compris pour une traversée inverse. Lorsqu’on supprime des doublons, une arête de même origine, de même destination et de même étiquette reste disponible. Tout lacet de base $s_0$ se projette donc en un lacet de base $\pi(s_0)$. Ainsi

$$\boxed{L(\mathcal A)\subseteq L(\mathcal B)}.$$

Il en résulte la même inclusion pour les ensembles de mots réduits.

**Raccordement dans le graphe initial.** Dans $\mathcal B$, un chemin peut arriver en $w$ par l’image d’une arête qui aboutissait à $v$. Il peut ensuite repartir par l’image d’une arête qui partait de $v'$. Dans $\mathcal A$, il faut pouvoir passer de $v$ à $v'$ sans changer le réduit de l’étiquette. Les deux cas de l’énoncé donnent précisément le trajet voulu.

- **Même origine.** Pour les arêtes $(u,a,v)$ et $(u,a,v')$, on parcourt la première à l’envers et la seconde à l’endroit. On lit $\bar a a$.
- **Même destination.** Pour les arêtes $(v,a,u)$ et $(v',a,u)$, on parcourt la première à l’endroit et la seconde à l’envers. On lit $a\bar a$.

Dans les deux cas, l’étiquette se réduit au mot vide. Ce fait vaut aussi pour le trajet inverse.

Fixons un lacet de $\mathcal B$ et choisissons pour chaque traversée un antécédent respectant son sens. Entre deux pas consécutifs, les sommets à raccorder ont même image par $\pi$. S’ils sont distincts, ce sont nécessairement $v$ et $v'$. On insère le trajet passant par $u$ ou son inverse. Si $s_0$ a été fusionné avec un autre sommet, on procède de même au départ pour partir de $s_0$ et à l’arrivée pour y revenir. Le chemin vide se traite directement.

On obtient un lacet de $\mathcal A$ dont l’étiquette se réduit comme celle du lacet choisi, car toutes les insertions s’effacent. L’inclusion réciproque après réduction est démontrée. Finalement,

$$\boxed{\rho(L(\mathcal A))=\rho(L(\mathcal B))}.$$

> [!PIEGE]
> Les deux arêtes du tableau sont différentes. Le trajet ajouté peut donc être réduit comme chemin tout en portant un mot de réduit vide. Q6.1 ne s’applique pas au graphe initial tant qu’il présente un conflit.

### Q7.2

> [!INDICATION]
> Représenter chaque générateur non vide par un cycle que l’on peut parcourir dans les deux sens. Limiter les intersections entre ces cycles pour maîtriser toutes les étiquettes possibles.

> [!INDICATION]
> Montrer les deux inclusions entre le sous-groupe donné et les étiquettes de lacets après réduction. Chercher ensuite une quantité entière qui fait terminer les fusions.

#### Solution

**Construire le graphe.** On part d’un seul sommet $s_0$. Pour chaque $h_i$ non vide de longueur $k$, on se donne un circuit de $k$ pas qui part de ce sommet et y revient. On utilise $k-1$ sommets intérieurs nouveaux, tous distincts et réservés à ce circuit. Pour un pas de $s$ à $t$, on procède ainsi.

- Pour lire $a$, on place l’arête $(s,a,t)$.
- Pour lire $\bar a$, on place l’arête $(t,a,s)$.

Un mot vide ne demande aucune arête. Pour un mot d’une lettre, on place une boucle au sommet $s_0$. Les boucles identiques peuvent être confondues, puisque les deux sens de parcours restent disponibles. Notons $\mathcal A$ ce graphe pointé, connexe par construction.

**Identifier les mots obtenus.** Tout produit de facteurs choisis parmi les $h_i$ et leurs inverses peut être lue sur une suite de circuits complets, à l’endroit ou à l’envers. La réduction de ce mot donne l’élément de $G$ voulu, par Q1.2.2 et Q3.1. Ainsi $G$ est contenu dans $\rho(L(\mathcal A))$.

Pour l’autre inclusion, prenons un lacet et enlevons ses allers-retours immédiats. Chacun efface une paire de lettres inverses, ce qui conserve le réduit de l’étiquette. Découpons le chemin restant à ses visites successives à $s_0$. Tout sommet intérieur d’un circuit a exactement les deux passages du circuit à sa disposition. Une fois arrivé par l’un, il faut poursuivre par l’autre pour éviter de rebrousser chemin. Même pour un circuit de deux pas, les deux arêtes sont distinctes puisque $h_i$ est réduit. Chaque excursion lit donc $h_i$ ou $\overline{h_i}$ pour un certain $i$. On obtient

$$G=\rho(L(\mathcal A)).$$

**Réduire le graphe.** Tant qu’un conflit existe, on applique une fusion de Q7.1. Le nombre de sommets baisse strictement. La connexité est conservée puisque les chemins se projettent, et l’ensemble des étiquettes après réduction reste inchangé. Le procédé termine donc sur un graphe pointé réduit connexe $(\Delta,t_0)$.

Dans ce dernier graphe, Q6.2 transforme chaque lacet en un lacet réduit dont l’étiquette est le réduit du mot initial. Réciproquement, les étiquettes des lacets réduits sont déjà réduites par Q6.1. L’ensemble conservé est donc exactement $G(\Delta,t_0)$. Par Q6.7, **le sous-groupe $G$ est libre**. Si tous les mots sont vides, il n’y a qu’un sommet sans arête et la base est vide.

### Q7.3

> [!INDICATION]
> Reprendre la construction de Q7.2, puis chercher dans le graphe final les arêtes utiles pour construire une base. Garder les informations permettant de restituer les mots demandés.

> [!INDICATION]
> Exprimer la taille du graphe à partir de la longueur totale des mots. Séparer le coût d’un tour de recherche des conflits, le nombre de tours et la taille de la sortie.

#### Solution

**Calcul de la base.** Formons les cycles de Q7.2. On cherche tantôt deux arêtes de même origine et de même lettre mais de buts distincts, tantôt deux arêtes de même but et de même lettre mais d’origines distinctes. On identifie les deux sommets en conflit, on met à jour le sommet de base et on élimine les triplets en double. On recommence jusqu’à ce qu’aucune fusion ne soit possible.

Dans le graphe réduit, un parcours en largeur depuis le sommet de base donne un arbre couvrant $T$. Pour chaque sommet autre que la racine, on mémorise son parent et la lettre signée lue du parent vers lui. Pour une arête $e=(s,a,t)$ hors arbre, on remonte les parents de $s$ et on inverse l’ordre de la liste obtenue pour lire $x_s$. En remontant les parents de $t$, on barre chaque lettre rencontrée pour lire directement $\bar x_t$. On écrit

$$\boxed{b_e=x_s a\bar x_t}.$$

Les Q7.1 et Q7.2 garantissent que le groupe représenté est toujours $G$. Q6.7 prouve que les mots ainsi rendus, un par arête hors arbre, en constituent une base.

**Exemple.** Reprenons les générateurs $ab$ et $ab\bar a$ de Q4.2.1. Appelons $s$ le sommet de base. Les arêtes positives des deux cycles sont les suivantes.

- Pour lire $ab$, on place les arêtes $(s,a,p)$ et $(p,b,s)$.
- Pour lire $ab\bar a$, on place d’abord $(s,a,q)$ et $(q,b,r)$. Pour revenir à la base, on parcourt l’arête $(s,a,r)$ à l’envers.

Les trois départs de $s$ par $a$ imposent de fusionner $p,q,r$. Appelons $z$ le sommet obtenu. De ce sommet partent deux arêtes étiquetées $b$, l’une vers $s$, l’autre vers $z$. La fusion suivante identifie donc $s$ et $z$. Il reste un sommet portant deux boucles étiquetées $a$ et $b$. L’arbre n’a aucune arête, et la base obtenue est $\{a,b\}$. On retrouve bien le groupe entier.

**Évaluation du coût.** Soit $N$ la somme des longueurs des $n$ mots. Il y a au départ au plus $N+1$ sommets et $N$ arêtes. On peut attribuer aux lettres non barrées rencontrées des numéros compris entre 1 et $N$ en comparant chaque nouvelle lettre aux lettres déjà vues. Cela coûte au plus $O(N^2)$ opérations avec des comparaisons en temps constant. Les sommets sont numérotés de 0 à $N$ au plus, et une fusion conserve un des deux numéros.

Pour éviter de comparer toutes les paires d’arêtes à chaque tour, on range les triplets dans deux ordres lexicographiques successifs.

- L’ordre par origine, lettre, destination regroupe les conflits au départ.
- L’ordre par destination, lettre, origine regroupe les conflits à l’arrivée.

Dans chaque ordre, les doublons sont contigus. Après élimination de ces doublons, deux lignes voisines ayant les mêmes deux premières clés révèlent un conflit. Un balayage suffit alors pour renommer partout l’un des sommets.

**Rappel de cours.** Un tri stable conserve l’ordre relatif des éléments de même clé. On peut trier une liste de triplets par trois tris stables en commençant par la clé la moins importante. Ici, pour chaque clé, on répartit les triplets dans des listes suivant son numéro, en les ajoutant en queue, puis on relit les listes par numéros croissants. Le nombre de listes et le nombre de triplets sont tous deux au plus $N+1$. Ainsi un tri, puis le tour entier, coûtent $O(N+1)$ opérations.

Il y a au plus $N$ fusions et un dernier contrôle. La construction de l’arbre demande $O(N+1)$ opérations. Les deux chemins d’arbre d’un mot de sortie ont chacun au plus $N$ lettres. Il y a au plus $N$ mots à produire, de longueur au plus $2N+1$ chacun. En incluant la lecture des $n$ mots, même si certains sont vides, on a donc

$$\boxed{T(n,N)=O(n+N^2+1)}.$$

Les listes de tri, le graphe, les parents et un mot en cours de construction occupent ensemble $O(N+1)$ cases si l’on écrit les résultats au fur et à mesure.

## 8 — Représentations des groupes libres

On cherche deux morphismes injectifs. Q3.3 assure l’existence du morphisme dès que l’on a choisi les images des lettres dans un groupe. Il reste à construire, pour chaque mot réduit non vide, une preuve que son image n’est pas le neutre.

### Q8.1

> [!INDICATION]
> Écrire l’action de chaque matrice sur un vecteur colonne et celle de son inverse. Utiliser des inégalités strictes pour séparer les régions de la figure 2.

> [!INDICATION]
> Pour les matrices associées à $a$ et $\bar a$, suivre le quotient $x/y$. Pour celles associées à $b$ et $\bar b$, échanger les coordonnées.

> [!INDICATION]
> Dans un produit, quelle lettre agit la première sur le vecteur ? Choisir la région initiale en tenant compte de cette lettre et de celle qui agit la dernière.

#### Solution

Les matrices de l’énoncé sont

$$\alpha=\begin{pmatrix}1&2\\0&1\end{pmatrix},$$

$$\beta=\begin{pmatrix}1&0\\2&1\end{pmatrix}.$$

Elles sont de déterminant $1$, donc inversibles. Par Q3.3, on dispose d’un morphisme $\varphi$ de $F(\{a,b\})$ dans $\mathrm{GL}_2(\mathbb R)$. Il est défini par $\varphi(a)=\alpha$ et $\varphi(b)=\beta$. L’inverse de chaque matrice s’obtient en remplaçant le coefficient $2$ par $-2$.

**Choix des domaines.** Les régions fermées de la figure 2 se touchent sur les axes et les diagonales. Prenons pour $D_c$ l’intérieur de $Y_c$. Les quatre domaines sont non vides, deux à deux disjoints, et aucune des coordonnées n’y est nulle.

- **Lorsque la première coordonnée domine en module**, les coordonnées ont même signe dans $D_a$ et des signes opposés dans $D_{\bar a}$. Les tests respectifs sont $x/y>1$ et $x/y<-1$.
- **Lorsque la seconde domine en module**, les coordonnées ont même signe dans $D_b$ et des signes opposés dans $D_{\bar b}$. Les tests respectifs sont $y/x>1$ et $y/x<-1$.

**Action d’une lettre.** Soit $\varepsilon$ égal à $1$ ou à $-1$. La matrice $\alpha^\varepsilon$ transforme $(x,y)$ en $(x+2\varepsilon y,y)$. Prenons $c=a^\varepsilon$. Le test d’appartenance à $D_c$ pour l’image se lit à l’aide de l’égalité

$$\varepsilon\frac{x+2\varepsilon y}{y}=\varepsilon\frac{x}{y}+2.$$

Si le point initial est dans $D_c$, le terme $\varepsilon x/y$ est supérieur à $1$. S’il est dans l’un des deux domaines de type $b$, ce terme est compris strictement entre $-1$ et $1$. Dans les trois cas, ajouter deux donne un nombre strictement supérieur à un. Seul le domaine de la lettre inverse a été écarté.

La matrice $\beta^\varepsilon$ transforme $(x,y)$ en $(x,y+2\varepsilon x)$. En échangeant les rôles des coordonnées, on obtient le même raisonnement à partir de

$$\varepsilon\frac{y+2\varepsilon x}{x}=\varepsilon\frac{y}{x}+2.$$

En résumé, pour toute lettre $c$ et toute lettre $d$ différente de $\bar c$, on a

$$\boxed{\varphi(c)(D_d)\subseteq D_c}.$$

**Action d’un mot.** Soit $u=c_1\cdots c_m$ réduit non vide. Parmi les quatre lettres, choisissons-en une, $d$, qui diffère de $\bar c_m$ et de $c_1$. Ces exclusions laissent au moins deux possibilités.

La première matrice qui agit sur un vecteur de $D_d$ est $\varphi(c_m)$. L’image appartient à $D_{c_m}$. La lettre précédente peut alors agir selon la même règle car $c_m$ n’est pas l’inverse de $c_{m-1}$ si $m\geq 2$. En remontant tout le mot, on obtient

$$\varphi(u)(D_d)\subseteq D_{c_1}.$$

Le choix de $d$ assure que $D_d$ et $D_{c_1}$ sont disjoints. Tout vecteur de $D_d$ a donc été déplacé. L’image de $u$ diffère de l’identité, d’où **l’injectivité de $\varphi$**.

> [!PIEGE]
> La réduction interdit les annulations entre lettres voisines. Elle ne dit rien sur la première et la dernière lettre prises ensemble. Le choix de $d$ fonctionne aussi quand ces deux lettres sont inverses ou quand le mot a une seule lettre.

### Q8.2

> [!INDICATION]
> S’inspirer d’une somme géométrique alternée. Calculer le coefficient d’un mot fixé dans chacun des deux produits envisagés.

#### Solution

**Rappel de cours.** Un mot de longueur $k$ a exactement $k+1$ coupures en un préfixe et un suffixe, en comptant les coupures extrêmes. Le coefficient de ce mot dans un produit de deux séries formelles est donc une somme finie. On peut vérifier une identité coefficient par coefficient, sans hypothèse de convergence.

Pour chaque entier naturel $j$, attribuons au mot $a^j$ le coefficient $(-1)^j$. La série $S$ ainsi définie a un coefficient nul sur tous les autres mots. Autrement dit,

$$S=1-a+a^2-a^3+\cdots.$$

Dans $(1+a)S$, le mot vide a pour coefficient $1$. Si $j$ est strictement positif, deux contributions au mot $a^j$ sont possibles. L’une choisit $1$ dans le premier facteur, l’autre choisit $a$. Leur somme vaut

$$(-1)^j+(-1)^{j-1}=0.$$

Aucun mot contenant une autre lettre ne peut apparaître. En multipliant cette fois à droite par $1+a$, le même calcul s’applique puisque $a$ commute avec ses propres puissances. Ainsi $S$ est un inverse des deux côtés et **$1+a$ appartient à $U(A)$**, avec

$$\boxed{(1+a)^{-1}=1-a+a^2-a^3+\cdots}.$$

### Q8.3

> [!INDICATION]
> Regrouper les lettres consécutives de même nom comme en Q4.4.2. Dans l’image d’un bloc, calculer uniquement les coefficients du mot vide et de la lettre du bloc.

> [!INDICATION]
> Pour former le mot suggéré dans l’énoncé, un facteur pourrait-il fournir deux lettres ? Si un facteur fournissait le mot vide, comment atteindrait-on la longueur voulue ?

#### Solution

Par Q8.2, chaque lettre peut être envoyée sur une série inversible. Q3.3 fournit donc le morphisme $\varphi:F(A)\to U(A)$ tel que $\varphi(a)=1+a$ pour chaque lettre de $A$.

Prenons un mot réduit non vide et écrivons ses blocs maximaux

$$w=c_1^{n_1}\cdots c_r^{n_r}.$$

Les lettres $c_i$ appartiennent à $A$, deux lettres de blocs voisins sont distinctes et les exposants sont des entiers relatifs non nuls. Par la propriété de morphisme et Q1.1.2,

$$\varphi(w)=(1+c_1)^{n_1}\cdots(1+c_r)^{n_r}.$$

**Étude d’un facteur.** Dans $(1+c)^n$, seules les puissances de $c$ ont un coefficient éventuellement non nul, et le coefficient constant vaut $1$.

- Si $n>0$, pour obtenir le mot $c$, on choisit une seule des $n$ copies du facteur pour fournir la lettre. Les autres fournissent le mot vide. Le coefficient est donc $n$.
- Si $n<0$, on multiplie $|n|$ copies de l’inverse de Q8.2. Chacune a pour coefficient de $c$ le nombre $-1$. Le même raisonnement donne $-|n|$, soit encore $n$.

**Choix du coefficient.** Examinons le mot $m=c_1\cdots c_r$. Dans une contribution à son coefficient, chaque facteur doit fournir un morceau consécutif du mot, car le produit de séries concatène les mots dans l’ordre. Si l’un des facteurs fournissait au moins deux lettres, il créerait deux lettres identiques voisines. C’est impossible par définition des blocs.

Il faut donc obtenir $r$ lettres à l’aide de $r$ facteurs fournissant au plus une lettre chacun. Chacun en fournit exactement une. Il n’existe ainsi qu’une seule contribution, y compris quand deux lettres non voisines sont égales. On trouve

$$\boxed{\bigl(\varphi(w)\bigr)_{c_1\cdots c_r}=n_1\cdots n_r}.$$

Le produit de ces entiers non nuls est non nul. Pour la série unité, le coefficient du mot non vide $m$ est nul. Ainsi aucun mot réduit non vide n’appartient au noyau et **$\varphi$ est injectif**.

> [!METHODE]
> Pour $w=a^2b^{-3}a$, le mot à observer est $aba$. Son coefficient est $2\times(-3)\times 1$, soit $-6$. Les deux facteurs qui contiennent des $a$ doivent chacun fournir une lettre, parce que le $b$ les sépare. C’est l’ordre des lettres qui rend ce calcul décisif.

## Bilan

**Trois raisonnements à savoir refaire.**

- En Q2.1 à Q2.4, la longueur décroissante garantit l’arrêt, la comparaison des deux premiers choix établit l’unicité par récurrence, et l’invariant de préfixe prouve la correction de la pile. Ces trois arguments répondent à des questions différentes sur un même algorithme.
- En Q4.2.1 et Q6.7, une famille génératrice donne une surjection. Pour obtenir une base, on construit une application qui retrouve les lettres auxiliaires. En Q6.7, elle mémorise seulement les traversées hors arbre.
- En Q7.1, la projection conserve les mots, tandis que le retour au graphe initial impose parfois des détours. Leur étiquette se réduit au neutre. C’est cette propriété qui permet de calculer une base par fusions successives.

**Pour reprendre le sujet.** Refaire Q5.3 en distinguant les deux extrémités du mot, puis Q8.1 en précisant quel domaine choisir avant la première multiplication. Enfin, reprendre Q8.3 avec un exposant négatif et deux blocs non voisins portant la même lettre. Dans ces trois preuves, l’ordre des facteurs est décisif.

**Prérequis à revoir.** Les morphismes et leurs noyaux, la détermination d’une application linéaire par une base, les récurrences fortes, les piles et les parcours en largeur suffisent pour les sept premières parties. La dernière demande en plus de suivre l’action d’un produit de matrices sur un vecteur et de calculer un coefficient dans un produit formel à partir des coupures d’un mot.
