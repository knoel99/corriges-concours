# Centrale-Supélec MP — Maths 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment passer d'une suite de tirages à pile ou face à une moyenne intégrale ? Le sujet fait intervenir deux codages du même tirage : par des signes $-1,1$ pour le calcul trigonométrique, par des chiffres $0,1$ pour la numération. Il faut d'abord raisonner à longueur fixée, puis distinguer deux passages à l'infini : la convergence de probabilités et le codage de tous les réels d'un intervalle.

- **I — Fonction caractéristique (Q1–Q7).** L'indépendance fournit un produit ; la duplication du sinus permet d'en prendre la limite. La convergence uniforme demande un argument différent.
- **II — Écriture binaire (Q8–Q18).** Les entiers codés sur $n$ bits donnent, par changement d'échelle, une grille de pas $2^{-n}$. Les parties entières permettent de relire les bits.
- **III — Développement dyadique, loi et décomposition (Q19–Q23).** On transporte la loi des mots sur la grille, puis on effectue l'opération inverse.
- **IV — Développement dyadique, étude asymptotique (Q24–Q31).** Des probabilités d'intervalles, on passe aux espérances de fonctions continues. Deux applications donnent un sinus cardinal et une intégrale logarithmique.
- **V — Dénombrabilité (Q32–Q37).** Un argument diagonal et une analyse des écritures doubles permettent de comparer les suites de bits aux points de $[0,1[$.

**Gestion des quatre heures.** Les Q8–Q17 comportent plusieurs étapes courtes : identifier précisément les ensembles de départ et d'arrivée évite d'y perdre du temps. Q20–Q22 reposent sur un même décompte. Réserver du temps pour Q29–Q31, où les passages à la limite doivent être justifiés, et pour Q36, où il faut prouver l'unicité aussi bien que l'existence. Q32–Q34 restent abordables indépendamment du calcul intégral. La calculatrice est autorisée mais aucun calcul approché n'est nécessaire.

## Partie I — Fonction caractéristique

Le calcul utilise seulement l'espérance d'une variable d'image finie. **Rappel de cours :** des fonctions appliquées séparément à des variables mutuellement indépendantes donnent encore des variables mutuellement indépendantes.

### Q1
> [!INDICATION]
> Transformer l'exponentielle de la somme en produit. De quelle variable aléatoire dépend chacun de ses facteurs ?

> [!INDICATION]
> Pour calculer l'espérance d'un facteur, écrire ses deux valeurs avec leurs probabilités.

#### Solution

Fixons $t$ et posons $Z_k=e^{it\varepsilon_k/2^k}$. Les $Z_k$ sont indépendantes et d'image finie. La factorisation admise dans l'énoncé s'applique donc à $e^{itX_n}=\prod_{k=1}^n Z_k$. Or
$$\begin{aligned}
\mathbb E(Z_k)&=\tfrac12 e^{it/2^k}+\tfrac12 e^{-it/2^k}\\
&=\cos(t/2^k).
\end{aligned}$$
En multipliant ces espérances, on obtient
$$\boxed{\Phi_{X_n}(t)=\prod_{k=1}^n\cos(t/2^k)}.$$

### Q2
> [!INDICATION]
> Quelle identité fait intervenir le sinus d'un angle, le sinus de sa moitié et le cosinus de cette moitié ?

#### Solution

La première duplication donne $\sin t=2\sin(t/2)\cos(t/2)$. Dans le membre de droite, on peut à son tour développer $\sin(t/2)$, puis $\sin(t/4)$, et ainsi de suite. Après $n$ duplications, le sinus restant a pour argument $t/2^n$ ; on a extrait $n$ facteurs $2$ et précisément les $n$ cosinus de Q1. D'où
$$\boxed{\sin(t/2^n)\Phi_{X_n}(t)=\frac{\sin t}{2^n}}.$$

> [!PIEGE]
> Écrire la duplication sous forme de produit, non de quotient : l'identité demandée doit rester vraie même quand $\sin(t/2^n)=0$.

### Q3
> [!INDICATION]
> Fixer $t$ avant de faire tendre $n$ vers l'infini. Si $t\ne0$, le dénominateur suggéré par Q2 peut-il encore s'annuler pour des $n$ arbitrairement grands ?

#### Solution

Pour $t\ne0$ fixé, dès que $|t|/2^n<\pi$, l'angle $t/2^n$ est non nul et compris strictement entre $-\pi$ et $\pi$. Son sinus ne s'annule donc pas. Q2 donne alors le quotient de $\sin t$ par
$$2^n\sin(t/2^n)=t\,\frac{\sin(t/2^n)}{t/2^n}.$$
Ce dernier nombre tend vers $t$. La limite du quotient est donc $\sin(t)/t$, y compris lorsque le numérateur est nul. Reste $t=0$ : l'espérance de $e^{i0X_n}$ vaut toujours $1$. Finalement,
$$\boxed{\Phi_{X_n}\longrightarrow\operatorname{sinc}\ \text{simplement sur }\mathbb R}.$$

### Q4
> [!INDICATION]
> Étudier la formule de la limite, en séparant le point où celle-ci a été définie par prolongement.

#### Solution

Sur $\mathbb R\setminus\{0\}$, on a un quotient de fonctions continues dont le dénominateur ne s'annule pas. À l'origine, la dérivabilité du sinus et $\sin'(0)=1$ donnent $\lim_{t\to0}\sin(t)/t=1$. C'est bien la valeur retenue à l'origine. **La limite est continue sur toute la droite.**

> [!PIEGE]
> La continuité ne découle pas de la seule convergence simple d'une suite de fonctions continues. Ici, on la vérifie sur l'expression obtenue.

### Q5
> [!INDICATION]
> Au lieu de chercher toutes les valeurs de la somme, comparer la probabilité d'un mot de signes à celle du mot opposé.

#### Solution

Le vecteur des $n$ premiers signes a la loi uniforme sur $\{-1,1\}^n$ : chaque configuration a pour probabilité $(1/2)^n$. La transformation $w\mapsto-w$ conserve cette loi car elle permute les configurations. Notons $S(w)=\sum_{k=1}^nw_k/2^k$. L'égalité des lois des deux vecteurs entraîne celle des lois de leurs images par $S$. Comme $S(-w)=-S(w)$, **$X_n$ et $-X_n$ ont la même loi**.

### Q6
> [!INDICATION]
> Dans la formule d'Euler, examiner la parité de la fonction qui intervient dans la partie imaginaire.

#### Solution

Par Q5, remplacer $X_n$ par $-X_n$ ne change pas l'espérance de $\sin(tX_n)$. Or cette substitution change le signe du sinus. Son espérance est donc nulle. On a ainsi
$$\begin{aligned}
\Phi_{X_n}(t)&=\mathbb E(\cos(tX_n))+i\mathbb E(\sin(tX_n))\\
&=\varphi_n(t).
\end{aligned}$$
Q3 donne $\boxed{\lim_{n\to\infty}\varphi_n(t)=\operatorname{sinc}t}$ pour tout $t$.

### Q7
> [!INDICATION]
> Pour tester la convergence uniforme, on a le droit d'évaluer l'écart en un point qui dépend de $n$.

> [!INDICATION]
> Chercher un multiple de $\pi$ assez grand pour que chacun des angles du produit de Q1 soit un multiple de $2\pi$.

#### Solution

Au point $t_n=2\pi\,2^n$, tous les cosinus de Q1 valent $1$. On a donc $\varphi_n(t_n)=1$. Le sinus cardinal, lui, s'annule en ce multiple non nul de $\pi$. Ainsi, quel que soit le rang,
$$\sup_{t\in\mathbb R}|\varphi_n(t)-\operatorname{sinc}t|\ge|\varphi_n(t_n)-\operatorname{sinc}t_n|=1.$$
**La convergence n'est pas uniforme sur $\mathbb R$.**

> [!METHODE]
> La difficulté vient bien des points éloignés. Sur $[-R,R]$ avec $R$ fixé, Q2 donne $\operatorname{sinc}t=\varphi_n(t)\operatorname{sinc}(t/2^n)$, y compris en zéro. Comme $|\varphi_n|\le1$, l'écart y est majoré par le supremum de $|1-\operatorname{sinc}u|$ pour $|u|\le R/2^n$, qui tend vers zéro par continuité en zéro.

## Partie II — Écriture binaire

Dans $\Phi_n$, le dernier chiffre pèse une unité ; dans $\Psi_n$, il pèse $2^{-n}$. Il est utile de faire d'abord les raisonnements de numération dans les entiers, sans fractions, puis de changer d'échelle.

### Q8
> [!INDICATION]
> Quels mots donnent la plus petite et la plus grande somme possible ? Ne pas oublier la nature des valeurs, en plus des bornes.

#### Solution

Chaque poids $2^{n-j}$ est entier ; la somme l'est donc aussi. Les termes sont positifs ou nuls et la plus grande valeur s'obtient en prenant tous les chiffres égaux à $1$. Cette valeur est la somme géométrique
$$\sum_{j=1}^n2^{n-j}=2^n-1.$$
Ainsi **toute image appartient à $\{0,\ldots,2^n-1\}$**, ce qui rend l'application bien définie avec l'ensemble d'arrivée annoncé.

### Q9
> [!INDICATION]
> Comparer la définition d'une image d'application avec celle du premier ensemble introduit dans les notations.

#### Solution

L'image est l'ensemble de toutes les valeurs prises par la somme lorsque chaque $x_j$ parcourt $\{0,1\}$ indépendamment du choix des autres chiffres. C'est exactement la définition de $A_n$ :
$$\boxed{\operatorname{Im}\Phi_n=A_n}.$$

### Q10
> [!INDICATION]
> Faire la récurrence sur la longueur du mot. Pour passer de $n$ à $n+1$, isoler le chiffre de poids le plus fort.

> [!INDICATION]
> Séparer les entiers à atteindre selon qu'ils sont ou non strictement inférieurs à $2^n$.

#### Solution

Au rang $1$, les deux entiers demandés sont bien atteints. Supposons qu'au rang $n$, chaque entier de $0$ à $2^n-1$ soit représenté. Si l'on place un chiffre $b$ **devant** un mot $w$ de longueur $n$, la nouvelle valeur est
$$\Phi_{n+1}(b,w)=b\,2^n+\Phi_n(w).$$
Soit $k$ un entier entre $0$ et $2^{n+1}-1$.

- Si $k<2^n$, l'hypothèse de récurrence donne un mot représentant $k$. On le fait précéder de $0$.
- Si $k\ge2^n$, alors $k-2^n$ est entre $0$ et $2^n-1$. On prend un mot représentant cette différence et on le fait précéder de $1$.

Dans les deux cas, on a construit un antécédent de $k$. La récurrence prouve **que tous les entiers de l'ensemble d'arrivée sont atteints à chaque rang**.

### Q11
> [!INDICATION]
> Quel renseignement sur les cardinaux permet de ne pas avoir à démontrer séparément l'unicité de l'écriture ?

#### Solution

Par Q10, l'application est surjective. Le domaine a $2^n$ éléments puisqu'on a deux choix à chacune des $n$ positions. Il y a aussi $2^n$ entiers de $0$ à $2^n-1$, bornes incluses. Une surjection entre deux ensembles finis de même cardinal est bijective : **chaque entier de cet intervalle a une unique écriture sur $n$ chiffres**.

### Q12
> [!INDICATION]
> Prolonger une écriture fractionnaire d'un chiffre sans changer sa valeur. Pour la borne supérieure, calculer de nouveau la somme des poids.

#### Solution

En ajoutant un terme $0/2^{n+1}$, on représente dans $D_{n+1}$ chaque élément de $D_n$. Par ailleurs,
$$\max D_n=\sum_{j=1}^n2^{-j}=1-2^{-n}.$$
Ce maximum augmente strictement quand $n$ augmente : le nouveau maximum n'était pas dans l'ensemble précédent. Ainsi la suite est **strictement croissante au sens de l'inclusion**. Tous les points de chacun de ces ensembles appartiennent à $[0,1[$, donc leur réunion $D$ également.

> [!PIEGE]
> Les maxima tendent vers $1$, mais aucun mot fini ne donne $1$. Une réunion d'ensembles ne contient pas nécessairement les limites de suites de leurs éléments.

### Q13
> [!INDICATION]
> Partir de la propriété qui caractérise $\lfloor u\rfloor$, avec un choix de $u$ adapté au dénominateur.

#### Solution

Pour $u=2^nx$, on a $\lfloor u\rfloor\le u<\lfloor u\rfloor+1$. On divise les trois termes par $2^n$, nombre strictement positif. Par définition de $\pi_n$,
$$\boxed{\pi_n(x)\le x<\pi_n(x)+2^{-n}}.$$
Le résultat vaut aussi pour $n=0$ et pour $x<0$. En particulier, $\pi_n(x)$ approche toujours $x$ **par défaut**, avec une erreur inférieure au pas de la grille.

### Q14
> [!INDICATION]
> Réécrire un terme de la somme comme la différence de deux troncatures consécutives. Quel terme de bord subsiste ?

#### Solution

Le facteur $2^j$ figurant dans $d_j$ disparaît après division par $2^j$. La somme se simplifie alors par télescopage :
$$\begin{aligned}
\sum_{j=1}^k\frac{d_j(x)}{2^j}
&=\sum_{j=1}^k\bigl(\pi_j(x)-\pi_{j-1}(x)\bigr)\\
&=\pi_k(x)-\pi_0(x).
\end{aligned}$$
Pour $x\in[0,1[$, la partie entière $\pi_0(x)$ est nulle, ce qui donne **la formule demandée**. Au rang $k=0$, les deux membres valent zéro.

### Q15
> [!INDICATION]
> Séparer $2^{j-1}x$ en sa partie entière et sa partie fractionnaire. Observer ce que devient la partie fractionnaire après multiplication par $2$.

#### Solution

Notons $m=\lfloor2^{j-1}x\rfloor$ et $r=2^{j-1}x-m$. Alors $0\le r<1$, même si $x$ est négatif. Puisque $2^jx=2m+2r$, sa partie entière est $2m+\lfloor2r\rfloor$. En revenant à la définition du chiffre,
$$\begin{aligned}
d_j(x)&=\lfloor2^jx\rfloor-2\lfloor2^{j-1}x\rfloor\\
&=\lfloor2r\rfloor.
\end{aligned}$$
Le nombre $2r$ est dans $[0,2[$ : **le chiffre vaut $0$ ou $1$**.

### Q16
> [!INDICATION]
> Multiplier une somme représentant un point de $D_n$ par un facteur qui élimine tous les dénominateurs. Identifier l'ensemble de toutes les sommes obtenues.

#### Solution

Après multiplication par $2^n$, les poids $1/2^j$ deviennent $2^{n-j}$. Les chiffres disponibles n'ont pas changé. L'ensemble $2^nD_n$ est donc $A_n$, identifié en Q8–Q10 à tout l'intervalle entier de $0$ à $2^n-1$. Cela prouve l'équivalence dans les deux sens. En particulier,
$$\boxed{D_n=\left\{\frac{k}{2^n}:k\in\{0,\ldots,2^n-1\}\right\}}.$$

### Q17
> [!INDICATION]
> Plutôt que de reprendre la récurrence, comparer les applications $\Psi_n$ et $\Phi_n$ sur un même mot.

#### Solution

Pour tout mot $w$, on a $\Psi_n(w)=2^{-n}\Phi_n(w)$. À l'étape entière, Q11 garantit l'existence et l'unicité du mot pour chaque entier $k$ de l'intervalle. À l'étape fractionnaire, le changement d'échelle envoie bijectivement cet intervalle entier sur $D_n$ par Q16, son inverse étant la multiplication par $2^n$. La composée **$\Psi_n$ est donc bijective**.

### Q18
> [!INDICATION]
> Si l'on a déjà lu les $n$ chiffres, reste-t-il une partie fractionnaire dans $2^kx$ ? Sinon, séparer le préfixe lu de la queue du mot.

> [!INDICATION]
> Pour calculer une partie entière, il faut une borne **stricte** sur la contribution des chiffres non lus.

#### Solution

Lorsque $k\ge n$, le produit $2^kx$ est entier : la troncature $\pi_k$ laisse $x$ inchangé. Supposons donc $0\le k<n$. Notons $s_k$ la somme des $k$ premiers chiffres pondérés. Le produit $2^ks_k$ est entier, alors que le reste vérifie
$$0\le 2^k(x-s_k)\le\sum_{j=k+1}^n 2^{k-j}=1-2^{k-n}<1.$$
En ajoutant ce reste à l'entier $2^ks_k$, on ne change pas sa partie entière. Après division par $2^k$, on retrouve $s_k$. Les deux cas se réunissent en
$$\boxed{\pi_k(x)=\sum_{j=1}^{\min(k,n)}\frac{x_j}{2^j}}.$$

> [!METHODE]
> La queue **finie** formée uniquement de $1$ pèse strictement moins qu'une unité du dernier rang conservé. Avec une queue **infinie** de $1$, on aura égalité : c'est l'origine des doubles écritures de la dernière partie.

## Partie III — Développement dyadique, loi et décomposition

Le résultat à utiliser ici est la bijection finie de Q17. Elle permet de compter des événements sur les réels en comptant des mots, sans calcul de convolution de lois.

### Q19
> [!INDICATION]
> Où se situe la somme pour une réalisation donnée des $n$ bits ? La plus grande réalisation possible pose-t-elle un problème à la borne droite ?

#### Solution

Avec probabilité $1$, les $n$ valeurs $U_1,\ldots,U_n$ sont toutes des bits. Leur somme pondérée appartient alors à $D_n$ ; même avec uniquement des $1$, elle ne dépasse pas $1-2^{-n}$. Elle est de plus positive ou nulle. Ainsi
$$\boxed{\mathbb P(0\le Y_n<1)=1}.$$

### Q20
> [!INDICATION]
> Écrire le seuil comme un point numéroté de la grille. Combien de mots correspondent à chacun des points à sa gauche ?

> [!INDICATION]
> Dans le comptage des points, décider si le point d'indice zéro et le point seuil sont retenus.

#### Solution

Pour un mot donné $w$, la probabilité que $(U_1,\ldots,U_n)=w$ vaut $2^{-n}$, par indépendance et équité des bits. À ce mot correspond un seul point $Y_n=\Psi_n(w)$ et, par Q17, à chaque point correspond un seul mot.

Soit maintenant $x=k/2^n\in D_n$. L'événement considéré réunit les mots correspondant aux indices $0,1,\ldots,k$. Ce sont $k+1$ possibilités disjointes et non pas $k$. On obtient
$$\boxed{F_n(x)=(k+1)2^{-n}=x+2^{-n}}.$$

### Q21
> [!INDICATION]
> Reprendre le décompte en modifiant seulement la décision prise pour le point seuil.

#### Solution

Pour $x=k/2^n$, l'inégalité stricte retient les seuls indices de $0$ à $k-1$ : le mot d'indice $k$ est retiré. Il reste $k$ mots de probabilité $2^{-n}$, d'où
$$\boxed{G_n(x)=k2^{-n}=x}.$$
Pour $x=0$, l'événement est vide, en accord avec la formule.

### Q22
> [!INDICATION]
> Quelle information sur une masse ponctuelle est contenue dans l'écart entre les deux fonctions calculées ?

#### Solution

Les événements $\{Y_n<x\}$ et $\{Y_n=x\}$ forment une partition de $\{Y_n\le x\}$. La masse en $x$ est donc $F_n(x)-G_n(x)$. En tout point de $D_n$ cette différence vaut $2^{-n}$. Comme $D_n$ a $2^n$ éléments, on retrouve la totalité de la masse avec la même probabilité en chaque point : **$Y_n$ suit la loi uniforme sur $D_n$.**

### Q23
> [!INDICATION]
> Il faut construire des bits pour le $X_n$ donné, non simplement simuler une variable ayant la même loi. Comment relire ses chiffres ?

> [!INDICATION]
> Une fois la loi du mot entier connue, compter les mots dont certaines positions seulement sont prescrites.

#### Solution

Prenons $V_j=d_j(X_n)$. Ces variables sont mesurables, car les parties entières le sont, et à valeurs dans $\{0,1\}$ par Q15. Pour $x\in D_n$, Q18 montre que les troncatures successives sont les préfixes de l'unique mot $\Psi_n^{-1}(x)$. Leurs différences pondérées $d_j(x)$ sont donc les chiffres de ce mot. Ainsi, sur l'événement $X_n\in D_n$,
$$X_n=\sum_{j=1}^n\frac{V_j}{2^j}.$$
L'égalité est partout vraie pour une variable à valeurs dans $D_n$ ; si l'on suppose uniquement la loi concentrée sur $D_n$, elle est presque sûre.

Le mot $(V_1,\ldots,V_n)$ prend chaque valeur $w$ avec la probabilité de $X_n=\Psi_n(w)$, soit $2^{-n}$. Prescrivons les chiffres à $m$ positions distinctes. Les $n-m$ positions libres peuvent être remplies de $2^{n-m}$ façons, donc la probabilité de la prescription vaut
$$2^{n-m}2^{-n}=2^{-m}.$$
En particulier chaque bit a pour loi $\mathcal B(1/2)$, et la formule générale est le produit des $m$ probabilités individuelles. **Cela prouve l'indépendance mutuelle**, sur l'espace où $X_n$ était déjà définie.

> [!PIEGE]
> Choisir de nouveaux bits indépendants sans les relier à $X_n$ ne donne a priori qu'une égalité **en loi** entre la somme et $X_n$. C'est l'inversion du codage qui donne la décomposition de la variable elle-même.

## Partie IV — Développement dyadique, étude asymptotique

Deux monotonies vont intervenir. À rang fixé, les probabilités cumulées augmentent avec le seuil. À seuil fixé, il faut comparer les réalisations de $Y_n$ à deux rangs consécutifs avant de décider du sens de variation des probabilités.

### Q24
> [!INDICATION]
> Le bit supplémentaire peut-il faire baisser la somme ? Traduire la réponse en une inclusion entre événements de seuil.

#### Solution

La différence entre les sommes de deux rangs successifs est $U_{n+1}/2^{n+1}$, presque sûrement positive ou nulle. Si la nouvelle somme est encore inférieure ou égale à $x$, l'ancienne l'était donc aussi. Il en va de même en remplaçant « inférieure ou égale » par « strictement inférieure ». En passant aux probabilités, on trouve
$$\begin{aligned}
F_{n+1}(x)&\le F_n(x),\\
G_{n+1}(x)&\le G_n(x).
\end{aligned}$$
Les deux suites sont **décroissantes au sens large en $n$**.

### Q25
> [!INDICATION]
> À $x$ fixé, de quel côté faut-il borner une suite ayant le sens de variation obtenu en Q24 ?

#### Solution

Fixons un réel $x$. Les termes des deux suites sont des probabilités, donc sont en particulier minorés par zéro. Le théorème de la limite monotone donne l'existence d'une limite pour chacune des deux suites numériques décroissantes. Comme le raisonnement vaut pour chaque $x$, **on a convergence simple sur $\mathbb R$**. Pour $x<0$, les deux limites sont déjà connues et nulles ; pour $x\ge1$, elles valent $1$ par Q19.

### Q26
> [!INDICATION]
> Si $x$ a une écriture finie de longueur $m$, à partir de quels rangs peut-on appliquer Q20 et Q21 ? Examiner séparément l'extrémité qui n'appartient à aucune grille.

#### Solution

Pour $x\in D$, on peut choisir $m$ tel que $x\in D_m$. Les grilles sont emboîtées, donc $x\in D_n$ dès que $n\ge m$. Pour tous ces rangs, Q20 donne $F_n(x)=x+2^{-n}$ et Q21 donne $G_n(x)=x$. Le passage à la limite donne $x$ dans les deux cas.

On ne peut pas appliquer ces formules de grille au point $1$. En revanche $Y_n<1$ presque sûrement, donc $F_n(1)$ et $G_n(1)$ valent déjà $1$. Ainsi **les deux limites coïncident avec $x$ sur $D\cup\{1\}$**.

### Q27
> [!INDICATION]
> Encadrer un réel quelconque par deux points voisins d'une grille. Quelle monotonie permet de transporter cet encadrement aux fonctions limites ?

#### Solution

Notons $H$ l'une quelconque des limites simples de Q25. Les fonctions dont elle est la limite sont croissantes **en leur argument**, donc $H$ l'est aussi. Fixons $x\in[0,1[$. Pour $m\ge1$, posons $a_m=\pi_m(x)$ et $b_m=a_m+2^{-m}$. D'après Q13, ces deux nombres encadrent $x$. Le premier appartient à $D_m$ et le second à $D_m\cup\{1\}$. Par Q26, $H$ coïncide avec l'identité en ces deux points. On obtient
$$a_m\le H(x)\le b_m.$$
Les bornes tendent toutes deux vers $x$ ; ainsi $H(x)=x$. Le point $1$ est déjà traité, d'où
$$\boxed{\forall x\in[0,1],\qquad \lim_{n\to\infty}F_n(x)=\lim_{n\to\infty}G_n(x)=x}.$$

> [!METHODE]
> Connaître deux fonctions sur une partie dense ne suffit pas en général pour les identifier. Ici on dispose d'un encadrement : l'une est croissante et les valeurs connues aux deux extrémités se rapprochent de la même limite.

### Q28
> [!INDICATION]
> Commencer avec deux bornes distinctes. Écrire les probabilités pour l'intervalle fermé et pour l'intervalle ouvert, sans intervertir inégalité large et inégalité stricte.

> [!INDICATION]
> Quel intervalle non vide reste-t-il à examiner si l'infimum et le supremum sont égaux ?

#### Solution

Soient $a=\inf I$ et $b=\sup I$. Si $a<b$, tout intervalle de ces bornes contient $]a,b[$ et est contenu dans $[a,b]$. Les deux probabilités extrêmes sont
$$\begin{aligned}
\mathbb P(a<Y_n<b)&=G_n(b)-F_n(a),\\
\mathbb P(a\le Y_n\le b)&=F_n(b)-G_n(a).
\end{aligned}$$
En effet, dans le premier cas on retire de $\{Y_n<b\}$ tout l'événement $\{Y_n\le a\}$ ; dans le second, on ne retire que $\{Y_n<a\}$ de $\{Y_n\le b\}$. Les deux différences tendent vers $b-a$, ce qui traite en même temps tous les choix d'extrémités ouvertes ou fermées.

Si $a=b$, on a $I=\{a\}$. Sa probabilité est la différence de $F_n(a)$ et de $G_n(a)$, qui ont même limite. Dans tous les cas,
$$\boxed{\mathbb P(Y_n\in I)\longrightarrow \sup I-\inf I}.$$

### Q29
> [!INDICATION]
> Pour quelles fonctions constantes par morceaux la question précédente donne-t-elle immédiatement la limite de l'espérance ?

> [!INDICATION]
> Utiliser la continuité de $f$ sur un compact pour contrôler l'erreur d'une approximation, indépendamment de $n$.

#### Solution

Si $s$ est constante de valeur $c_j$ sur chacun des intervalles $I_j$ d'une partition finie de $[0,1]$, on peut calculer exactement son espérance par linéarité. Par Q28,
$$\begin{aligned}
\mathbb E(s(Y_n))&=\sum_j c_j\,\mathbb P(Y_n\in I_j)\\
&\longrightarrow \sum_j c_j\,\ell(I_j).
\end{aligned}$$
La dernière somme est l'intégrale de $s$. Les intervalles sont pris disjoints, par exemple fermés à gauche et ouverts à droite, le dernier contenant aussi $1$.

Fixons $\eta>0$. Le théorème de Heine assure l'uniforme continuité de $f$ sur $[0,1]$. En choisissant les intervalles assez courts et en prenant pour $c_j$ la valeur de $f$ en un point de $I_j$, on a $|f-s|\le\eta$ partout. On en déduit
$$\left|\mathbb E(f(Y_n))-\int_0^1 f\right|
\le 2\eta+\left|\mathbb E(s(Y_n))-\int_0^1s\right|.$$
Le dernier terme tend vers zéro pour la partition fixée. On peut ensuite rendre $\eta$ arbitrairement petit. Donc
$$\boxed{\mathbb E(f(Y_n))\longrightarrow\int_0^1 f(u)\,du}.$$

> [!METHODE]
> Vérification directe dans ce problème : par Q22, l'espérance est $2^{-n}\sum_{k=0}^{2^n-1}f(k/2^n)$, la somme de Riemann à gauche de $f$. La preuve par fonctions en escalier explique pourquoi la seule information de Q28 sur les intervalles suffisait.

### Q30
> [!INDICATION]
> Quelle transformation affine d'un bit équitable donne un signe équitable ? L'appliquer terme à terme, sans remplacer la somme finie des poids par sa limite.

> [!INDICATION]
> Q29 s'applique à une fonction fixe. Contrôler l'effet du petit décalage qui dépend encore de $n$ dans l'argument du cosinus.

#### Solution

Les $2U_k-1$ sont indépendantes et valent $-1$ ou $1$ avec probabilités égales. On peut donc les substituer aux $\varepsilon_k$ de la partie I pour un calcul de loi. La somme correspondante est
$$\sum_{k=1}^n\frac{2U_k-1}{2^k}=2Y_n-1+2^{-n}.$$
Pour $t$ fixé, on voudrait utiliser la fonction continue $f_t(u)=\cos(t(2u-1))$. L'erreur dans l'argument du cosinus est $t2^{-n}$. La dérivée du cosinus étant bornée en valeur absolue par $1$, on a
$$|\varphi_n(t)-\mathbb E(f_t(Y_n))|\le |t|2^{-n}.$$
Ce majorant tend vers zéro. Par Q29, la limite cherchée est donc l'intégrale de $f_t$. En posant $v=2u-1$, elle devient
$$\frac12\int_{-1}^1\cos(tv)\,dv.$$
Pour $t\ne0$, l'évaluation aux bornes donne $\sin(t)/t$ ; pour $t=0$, l'intégrale avec son facteur vaut $1$. **On retrouve la convergence simple vers $\operatorname{sinc}$, sans produit trigonométrique.**

### Q31
> [!INDICATION]
> Étudier d'abord le quotient aux deux extrémités. Pour $t$ fixé entre $0$ et $1$, chercher ensuite une primitive de $u\mapsto t^u$.

> [!INDICATION]
> Dans l'intégrale suggérée, comparer deux démarches : faire tendre $n$ vers l'infini sous l'intégrale, ou intégrer d'abord à $n$ fixé.

#### Solution

La fonction $(t-1)/\ln t$ est continue sur $]0,1[$. En zéro, le numérateur tend vers $-1$ et le dénominateur vers $-\infty$, d'où la limite $0$. En $1$, on utilise $\ln t\sim t-1$, d'où la limite $1$. La fonction est donc prolongeable par continuité aux deux bornes : **l'intégrale existe**.

Notons $H_n(t)=\mathbb E(t^{Y_n})$ sur $]0,1[$. À $t$ fixé, la fonction $u\mapsto t^u$ est continue sur $[0,1]$, et sa primitive est $t^u/\ln t$. Par Q29,
$$H_n(t)\longrightarrow \frac{t-1}{\ln t}.$$
Les $H_n$ sont continues comme sommes finies. Elles sont comprises entre $0$ et $1$ puisque $Y_n\ge0$ presque sûrement. La constante $1$ est intégrable sur $]0,1[$ : le théorème de convergence dominée permet d'identifier la limite des intégrales de $H_n$ à l'intégrale du quotient.

Calculons maintenant ces mêmes intégrales **avant** de passer à la limite. Pour toute valeur $u$ prise dans $D_n$, l'intégrale de $t^u$ en $t$ entre $0$ et $1$ est $1/(1+u)$. La somme d'espérance étant finie, il vient
$$\int_0^1 H_n(t)\,dt=\sum_{u\in D_n}\frac{\mathbb P(Y_n=u)}{1+u}.$$
C'est l'espérance de la fonction continue $u\mapsto 1/(1+u)$ en $Y_n$. Q29 donne à présent pour limite $\int_0^1du/(1+u)=\ln 2$. En identifiant les deux limites :
$$\boxed{\int_0^1\frac{t-1}{\ln t}\,dt=\ln 2}.$$

> [!PIEGE]
> Les deux intégrations de la puissance ne donnent pas la même expression : la variable $u$ intervient en exposant, tandis que $t$ est la base. En revanche, il n'est jamais nécessaire d'attribuer une valeur à $0^0$ pour intégrer sur $]0,1[$.

## Partie V — Dénombrabilité

Le mot « infini » recouvre ici deux situations : la réunion de toutes les écritures **finies**, et l'ensemble de toutes les suites **infinies** de chiffres. Le passage de l'une à l'autre n'est pas une réunion sur les longueurs.

### Q32
> [!INDICATION]
> Utiliser la description par grilles finies. Si elle ne donne qu'une borne supérieure sur le cardinal, exhiber des points distincts pour conclure.

#### Solution

Pour tout $n\ge1$, $D_n$ a $2^n$ éléments. Leur réunion, indexée par les entiers positifs, est donc au plus dénombrable. Elle n'est pas finie : pour chaque $n$, le mot ayant un seul $1$ en dernière position donne $2^{-n}$, et ces nombres sont distincts. **$D$ est donc infini dénombrable.**

### Q33
> [!INDICATION]
> L'ensemble construit dans l'énoncé est lui-même une partie de $\mathbb N$. Si la liste donnée par $f$ est exhaustive, examiner l'indice où cette partie apparaît.

#### Solution

La surjectivité supposée donnerait un entier $a$ tel que $f(a)=A$. Tester l'appartenance de cet indice à $A$ conduit à
$$a\in A\iff a\notin f(a).$$
Le membre de droite signifie précisément $a\notin A$. Les deux décisions possibles sur l'appartenance de $a$ se contredisent donc chacune elles-mêmes. **La surjectivité est impossible**, a fortiori la bijectivité.

> [!METHODE]
> L'ensemble diagonal est construit pour différer de $f(k)$ au moins sur la question « contient-il $k$ ? ». Cela exclut en une seule construction tous les éléments d'une liste de parties.

### Q34
> [!INDICATION]
> Quelle partie reconstruire à partir d'une suite de zéros et de uns pour retrouver exactement cette suite en prenant son indicatrice ?

#### Solution

Pour une suite $u$, formons $B=\{n\in\mathbb N:u_n=1\}$. Pour chaque indice $n$, l'indicatrice de $B$ vaut $u_n$, donc $\Phi(B)=u$. En outre, si $u$ était déjà l'indicatrice d'une partie $A$, le procédé sélectionne précisément les membres de $A$, donc redonne $A$. On a ainsi un inverse dans les deux sens :
$$\boxed{\Phi^{-1}(u)=\{n\in\mathbb N:u_n=1\}}.$$

### Q35
> [!INDICATION]
> Comparer la série à une série géométrique. Pour construire un antécédent, réutiliser les troncatures, en faisant attention au premier indice de la suite.

> [!INDICATION]
> Pour l'unicité, comparer le poids d'un chiffre avec la somme de tous les poids qui le suivent.

#### Solution

Les sommes partielles croissent et sont majorées par $\sum_{n\ge0}2^{-(n+1)}=1$. Elles convergent donc vers un réel de $[0,1]$. Cela justifie la définition de $\Psi$ sur toutes les suites.

Pour $x\in[0,1[$, définissons $u_n=d_{n+1}(x)$ pour $n\ge0$. Q15 fournit des chiffres autorisés, et la somme partielle de longueur $m$ vaut, par Q14,
$$\sum_{n=0}^{m-1}\frac{u_n}{2^{n+1}}=\pi_m(x).$$
Par Q13, l'erreur est strictement inférieure à $2^{-m}$ : la série a pour somme $x$. Pour $x=1$, on prend tous les chiffres égaux à $1$. **La surjectivité vaut donc sur l'intervalle fermé.**

Enfin, un $1$ au rang initial suivi uniquement de zéros donne $1/2$. Un $0$ initial suivi uniquement de $1$ donne aussi $1/2$, par sommation géométrique. **L'application n'est pas injective.**

### Q36
> [!INDICATION]
> Commencer par classer toutes les collisions de $\Psi$, et non par appliquer les trois formules de $\Lambda$. Que doit compenser la queue après le premier chiffre différent ?

> [!INDICATION]
> Pour une écriture finie non nulle, repérer le seul chiffre que l'on peut modifier en compensant exactement par la queue.

> [!INDICATION]
> Une fois les écritures classées, déterminer l'image de chaque branche et vérifier à laquelle appartiennent les antécédents de $0$ et de $1/2$.

#### Solution

**1. Contrainte au premier désaccord.** Soient $u,v$ deux suites distinctes de même somme. Au premier indice $p$ où elles diffèrent, échangeons leurs noms si nécessaire pour avoir $u_p=1$ et $v_p=0$. L'avance prise par $u$ à cet indice est $2^{-(p+1)}$. Or le rattrapage maximal que puisse faire $v$ après cet indice est
$$\sum_{j=p+1}^{\infty}2^{-(j+1)}=2^{-(p+1)}.$$
Pour obtenir l'égalité des sommes, il faut réaliser ce maximum **à chaque position** : si un seul terme manque, aucun autre ne peut dépasser son propre maximum. Ainsi $v_j=1$ et $u_j=0$ pour tout $j>p$.

**2. Nombre d'écritures de chaque réel.** La suite $u$ d'un tel couple est stationnaire à $0$, avec un dernier $1$ au rang $p$ : sa somme appartient à $D^\star$. Réciproquement, pour tout $y\in D^\star$, on dispose d'une écriture finie prolongée par des zéros. On peut y changer le dernier $1$ en $0$ et remplir de $1$ toutes les positions suivantes ; la somme géométrique précédente montre que cela ne change pas $y$. Toute autre écriture devrait différer de l'écriture finie au rang de son dernier $1$, avec précisément cette queue. On a donc exactement deux écritures, une de chaque type.

Pour les réels non dyadiques, Q35 donne l'existence et le premier désaccord exclut toute seconde écriture. Le nombre $0$ ne peut avoir que des chiffres nuls, et $1$ exige que tous les poids soient pris. Ces deux extrémités n'ont donc qu'une écriture chacune.

**3. Action de $\Lambda$.** Dans le tableau, $y$ désigne la valeur avant transformation. Dans chaque ligne, $y$ parcourt l'ensemble indiqué **une seule fois**, d'après la classification précédente.

| Suites considérées | Valeurs de $y=\Psi(u)$ | Valeurs de $\Lambda(u)$ |
|---|---|---|
| Écriture de zéro ou d'un non-dyadique de $[0,1[$ | $[0,1[\setminus D^\star$ | Le même ensemble, par $y\mapsto y$ |
| Écriture stationnaire à $1$ | $D^\star\cup\{1\}$ | $D\cap]0,1/2]$, par $y\mapsto y/2$ |
| Écriture stationnaire à $0$, non nulle | $D^\star$ | $D\cap]1/2,1[$, par $y\mapsto(1+y)/2$ |

Pour vérifier que les deux dernières images sont exactes, on peut repartir d'un dyadique cible $z$. Pour $0<z\le1/2$, le nombre $2z$ est un dyadique strictement positif ou vaut $1$ ; on en prend l'écriture stationnaire à $1$. Pour $1/2<z<1$, le nombre $2z-1$ est dans $D^\star$ ; on en prend l'écriture stationnaire à $0$. Ces opérations inversent les formules de $\Lambda$. En particulier $1/2$ provient de la suite tout à $1$, et $0$ de la suite nulle dans la première branche.

Les trois classes épuisent les suites ; leurs images sont disjointes et épuisent $[0,1[$. Il y a dans chaque cas un unique antécédent : **$\Lambda$ est une bijection**.

### Q37
> [!INDICATION]
> Relier l'intervalle à l'ensemble des parties de $\mathbb N$ par les deux bijections obtenues. Quel résultat diagonal s'opposerait à une énumération de l'intervalle ?

#### Solution

À une partie de $\mathbb N$, on associe sa suite indicatrice par $\Phi$, puis un réel par $\Lambda$. Comme ces deux applications sont bijectives, leur composée est une bijection de $\mathcal P(\mathbb N)$ sur $[0,1[$. Une bijection de $\mathbb N$ sur l'intervalle, suivie de l'inverse de cette composée, énumérerait bijectivement $\mathcal P(\mathbb N)$. Q33 l'interdit. Donc
$$\boxed{[0,1[\ \text{n'est pas dénombrable}}.$$

> [!PIEGE]
> La seule surjectivité de $\Psi$ en Q35 ne permettait pas cette conclusion : une application définie sur un ensemble non dénombrable peut très bien avoir une image finie.

## Bilan

- **Indépendance et symétrie :** passer de la somme au produit avant de prendre l'espérance ; pour une loi symétrique, repérer les fonctions impaires dont l'espérance s'annule.
- **Convergence :** fixer l'argument pour la convergence simple ; autoriser un argument mobile pour tester l'uniformité. Ne pas diviser une identité trigonométrique sans vérifier les zéros.
- **Probabilités sur une grille :** numéroter les points à partir de zéro. L'écart entre seuil large et seuil strict est exactement la masse du point considéré.
- **Passage à l'intégrale :** établir le résultat pour les intervalles, puis pour les fonctions en escalier, enfin pour les fonctions continues grâce à l'uniforme continuité. Sur une grille uniforme, reconnaître aussi une somme de Riemann.
- **Écritures infinies :** au premier désaccord, comparer le poids du chiffre à toute la queue restante. L'étude du cas d'égalité, pas seulement la majoration, donne la classification nécessaire à la bijection.
