# Centrale-Supélec PC — Maths 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9b6e4f3f5fe2f1f4f3d33cd1733b0a442624552e#diff-68d7a56a737ff15a5da4ca48a1cb7992dea2c5289e1e85bcc7745d751aa1c659) |

## Présentation du sujet

Interpoler fixe les valeurs d’un polynôme en des points prescrits. Que peut-on alors garantir **entre** ces points, ou entre le dernier point et le bord du segment ? C’est la question qui relie les trois parties de cette épreuve de quatre heures, calculatrice autorisée.

- **I, Q1 à Q15.** Les valeurs aux nœuds donnent des coordonnées dans une base de polynômes. On utilise ensuite les oscillations du cosinus pour résoudre un problème de minimum en norme uniforme.
- **II, Q16 à Q29.** Le théorème de Rolle conduit à une formule d’erreur à deux facteurs : l’un dépend de la fonction à interpoler, l’autre des nœuds. On apprend à les estimer séparément.
- **III, Q30 à Q40.** Pour détecter une divergence, un majorant ne suffit plus. On calcule l’erreur exacte, puis on étudie la croissance d’un produit à l’aide de son logarithme.

**Organisation possible.** Sur les 40 questions, Q1–Q5, Q7, Q19 et Q23 se traitent rapidement à partir du cours. Les enchaînements Q13–Q15 et Q34–Q39 demandent davantage de soin dans les signes et les indices. On peut réserver 65 minutes à la première partie, 80 à la deuxième, 75 à la troisième et 20 à la relecture. En cas de blocage sur les séries entières, III.A et III.B peuvent être abordées directement.

On note $\|u\|_\infty$ la norme uniforme sur le segment de travail. Dans le guide, chaque indication propose une étape à essayer avant de lire la solution.

## Partie I — Étude de deux familles de polynômes

Les polynômes de Lagrange isolent les valeurs aux nœuds ; ceux de Tchebychev font apparaître deux familles de points, leurs racines et leurs extrema. Ces familles n’auront pas le même rôle.

### I.A — Polynômes de Lagrange

### Q1
> [!INDICATION]
> Reconnaître le produit scalaire usuel de deux vecteurs de valeurs. Que faut-il savoir de l’évaluation d’un polynôme pour obtenir le caractère défini ?

#### Solution

Associons à $P$ le vecteur $(P(a_1),\ldots,P(a_n))$. Cette application est linéaire, et la forme proposée est le produit scalaire usuel des vecteurs associés à $P$ et à $Q$. La bilinéarité et la symétrie s’ensuivent. Pour la positivité, on obtient
$$\langle P,P\rangle=\sum_{k=1}^n P(a_k)^2.$$
Cette somme est positive ou nulle. Elle ne peut être nulle que si toutes les valeurs sont nulles. Un polynôme non nul de degré au plus $n-1$ ne pouvant avoir $n$ racines distinctes, cela impose $P=0$. **La forme est bien un produit scalaire.**

> [!PIEGE]
> Le choix de l’espace est essentiel. Sur $\mathbb R_n[X]$, le produit des $X-a_k$ serait un polynôme non nul de carré scalaire nul pour la même formule.

### Q2
> [!INDICATION]
> Dans le produit définissant $L_i$, distinguer le nœud d’indice $i$ de ceux dont l’indice apparaît au numérateur.

#### Solution

Tous les dénominateurs $a_i-a_j$, avec $j\ne i$, sont non nuls. En $X=a_i$, le numérateur de chaque fraction est égal à son dénominateur. En $X=a_k$ avec $k\ne i$, la fraction d’indice $j=k$ a un numérateur nul. Ainsi
$$\boxed{L_i(a_k)=\delta_{ik}},$$
où $\delta_{ik}$ vaut $1$ lorsque les indices coïncident et $0$ sinon. Pour $n=1$, le produit vide vaut $1$, conformément à cette propriété.

### Q3
> [!INDICATION]
> Écrire le produit scalaire sous forme de somme et examiner ses termes à l’aide de Q2.

#### Solution

Par définition, $\langle L_i,P\rangle$ est la somme des $L_i(a_k)P(a_k)$. Pour $k\ne i$, le coefficient de $P(a_k)$ est nul ; pour $k=i$, il vaut $1$. D’où
$$\boxed{\langle L_i,P\rangle=P(a_i)}.$$
Le produit scalaire contre $L_i$ réalise donc l’évaluation au point $a_i$.

### Q4
> [!INDICATION]
> Tester Q3 sur un autre polynôme de la famille, puis comparer l’effectif de la famille à la dimension de l’espace.

#### Solution

Pour tout couple d’indices, Q3 donne $\langle L_i,L_j\rangle=L_j(a_i)$. Le calcul de Q2 montre que ce nombre est $1$ si $i=j$ et $0$ sinon : la famille est orthonormée. Une famille orthonormée est libre. Or la base des monômes de $1$ à $X^{n-1}$ montre que la dimension de l’espace est $n$. **Les $n$ polynômes $L_i$ en forment donc une base orthonormée.**

### Q5
> [!INDICATION]
> Comment extrait-on une coordonnée lorsqu’une base est orthonormée ?

#### Solution

Écrivons $P=\sum_{j=1}^n c_jL_j$ dans la base de Q4. Le produit scalaire avec $L_i$ élimine tous les termes sauf celui de coefficient $c_i$. D’après Q3, ce produit scalaire est aussi $P(a_i)$. On obtient la formule de reconstruction
$$\boxed{P=\sum_{i=1}^n P(a_i)L_i}.$$

> [!METHODE]
> On peut aussi vérifier une identité entre deux polynômes de degrés au plus $n-1$ en comparant leurs valeurs aux $n$ nœuds : c’est leur différence qui a alors trop de racines.

### Q6
> [!INDICATION]
> Dans l’identité de Q5, quel coefficient est nécessairement nul sous l’hypothèse de degré de cette question ?

> [!INDICATION]
> Pour lire le coefficient de plus haut degré d’un produit, il n’est pas nécessaire de développer le produit entier.

#### Solution

Le numérateur de $L_i$ est le produit de $n-1$ facteurs unitaires du premier degré. Le coefficient de $X^{n-1}$ dans $L_i$ est donc
$$\frac{1}{\prod_{j\ne i}(a_i-a_j)}.$$
Dans le membre de gauche de Q5, le coefficient de cette même puissance est nul puisque $\deg P\le n-2$. Identifier les coefficients donne exactement
$$\boxed{\sum_{i=1}^n\frac{P(a_i)}{\prod_{j\ne i}(a_i-a_j)}=0}.$$

> [!METHODE]
> Le mécanisme ne se limite pas au cas d’une somme nulle : pour tout $P$ de degré au plus $n-1$, cette somme calcule le coefficient de $X^{n-1}$ dans $P$.

### I.B — Polynômes de Tchebychev

### Q7
> [!INDICATION]
> Chercher deux évaluations du binôme dans lesquelles les termes d’indice impair ont des signes opposés.

#### Solution

Évaluons $(1+x)^n$ en $1$ et en $-1$. Pour un indice $j$, la somme des contributions vaut $\binom nj(1+(-1)^j)$. Le facteur entre parenthèses annule les indices impairs et vaut $2$ pour les indices pairs. Comme $n$ est non nul,
$$2\sum_{p=0}^{\lfloor n/2\rfloor}\binom n{2p}=2^n.$$
**La somme demandée vaut donc $2^{n-1}$.**

### Q8
> [!INDICATION]
> Une borne supérieure du degré ne suffit pas. Suivre les signes des contributions à la puissance maximale.

#### Solution

Dans $X^{n-2p}(1-X^2)^p$, la plus grande puissance possible est $X^n$, et son coefficient vaut $(-1)^p$. Le coefficient placé devant ce produit dans la définition de $T_n$ apporte un second $(-1)^p$. Toutes les contributions à $X^n$ s’additionnent donc avec le même signe. Par Q7, leur somme est $2^{n-1}$. Elle ne s’annule pas : **$T_n$ est de degré exactement $n$ et son coefficient dominant est $2^{n-1}$.**

### Q9
> [!INDICATION]
> Relier la présence des indices pairs à une partie réelle dans la formule de Moivre.

> [!INDICATION]
> Pour l’unicité, déterminer sur quel ensemble de réels la relation impose les valeurs du polynôme.

#### Solution

Le réel $\cos(n\theta)$ est la partie réelle de $(\cos\theta+\mathrm i\sin\theta)^n$. Les termes du binôme contenant une puissance impaire de $\mathrm i$ ont une partie réelle nulle. Pour la puissance $2p$, le facteur complexe est $(-1)^p$. On trouve
$$\cos(n\theta)=\sum_{p=0}^{\lfloor n/2\rfloor}(-1)^p\binom n{2p}
(\cos\theta)^{n-2p}(\sin^2\theta)^p.$$
En remplaçant $\sin^2\theta$ par $1-\cos^2\theta$, on reconnaît $T_n(\cos\theta)$. Si un polynôme $U$ satisfait la même relation, $U-T_n$ s’annule en chaque $\cos\theta$, donc sur tout le segment $[-1,1]$. Seul le polynôme nul possède une infinité de racines. **L’unicité ne requiert même pas que le degré de $U$ soit fixé à l’avance.**

### Q10
> [!INDICATION]
> Transporter des zéros du cosinus par la relation précédente. Vérifier qu’on obtient bien des abscisses distinctes.

#### Solution

Pour $\theta_k=(2k-1)\pi/(2n)$, le nombre $n\theta_k$ est un multiple impair de $\pi/2$. Il s’ensuit par Q9 que $T_n(y_{k,n})=0$. Les $\theta_k$ sont strictement croissants dans $]0,\pi[$ ; leurs cosinus sont donc strictement décroissants. On a ainsi trouvé $n$ racines distinctes pour un polynôme de degré $n$. Le facteur constant dans la factorisation est le coefficient dominant, calculé en Q8 :
$$\boxed{T_n(X)=2^{n-1}\prod_{k=1}^n(X-y_{k,n})}.$$

### I.C — Norme uniforme d’un polynôme unitaire

### Q11
> [!INDICATION]
> Reparamétrer le segment par le cosinus. Pour obtenir une norme exacte, chercher aussi un point où le majorant est atteint.

#### Solution

Pour chaque $x$ du segment, écrivons $x=\cos\theta$ avec $0\le\theta\le\pi$. La formule de Q9 donne $|T_n(x)|=|\cos(n\theta)|\le 1$. Pour $\theta=0$, la valeur obtenue est $1$. Ainsi **$\|T_n\|_\infty=1$**. Pour rendre le polynôme unitaire, divisons-le par son coefficient dominant. En notant $m=2^{1-n}$, on obtient **$mT_n$, unitaire de degré $n$ et de norme $m$.**

### Q12
> [!INDICATION]
> Comparer les termes de plus haut degré avant d’étudier les valeurs de la différence.

#### Solution

Le coefficient de $X^n$ est $1$ à la fois dans $mT_n$ et dans $W$. Il est donc nul dans $Q=mT_n-W$, qui ne contient aucune puissance supérieure à $n$. Ainsi **$Q\in\mathbb R_{n-1}[X]$**, ce qui inclut la possibilité que $Q$ soit nul.

### Q13
> [!INDICATION]
> Les points $z_k$ ne sont pas les racines de Q10. Calculer la valeur de $T_n$ en ces nouveaux points.

> [!INDICATION]
> Sous l’hypothèse stricte, examiner le signe de la différence en deux points successifs, puis compter les intervalles ouverts entre ces points.

#### Solution

On a $T_n(z_k)=\cos(k\pi)=(-1)^k$. En supposant $\|W\|_\infty<m$, il vient
$$(-1)^kQ(z_k)=m-(-1)^kW(z_k)>0.$$
Les valeurs de $Q$ aux points $z_k$ et $z_{k+1}$ sont donc non nulles, de signes opposés : leur produit est strictement négatif. Le cosinus étant strictement décroissant sur $[0,\pi]$, les $n$ intervalles ouverts $]z_{k+1},z_k[$ sont disjoints. Par continuité, chacun contient au moins une racine de $Q$. Cela est impossible pour un polynôme de degré au plus $n-1$ qui n’est pas nul, et $Q(z_0)>0$ exclut le polynôme nul. On conclut que
$$\boxed{\|W\|_\infty\ge 2^{1-n}}.$$

> [!METHODE]
> Pour établir qu’un candidat est optimal, le comparer à un candidat supposé strictement meilleur. Ici, les valeurs alternées du premier forcent la différence à avoir plus de zéros que ne le permet son degré.

### Q14
> [!INDICATION]
> L’inégalité sur la norme n’est plus stricte. Pour le dénominateur, séparer les indices $j<k$ des indices $j>k$.

#### Solution

On dispose encore de $(-1)^kQ(z_k)=m-(-1)^kW(z_k)$, mais cette quantité est seulement positive ou nulle. Dans le dénominateur $D_k=\prod_{j\ne k}(z_k-z_j)$, les $z_j$ plus grands que $z_k$ sont exactement ceux d’indices $0,\ldots,k-1$. Il y a $k$ facteurs négatifs et tous les autres sont positifs. Ainsi $D_k=(-1)^k|D_k|$. Il s’ensuit que
$$\boxed{\frac{Q(z_k)}{D_k}=\frac{(-1)^kQ(z_k)}{|D_k|}\ge 0}.$$

### Q15
> [!INDICATION]
> Une somme de termes de même signe peut être plus informative que chacun de ces termes. Repérer dans Q6 le nombre de points à utiliser ici.

#### Solution

Les points disponibles sont au nombre de $n+1$, extrémités comprises. La condition de degré de Q6, avec ce nombre de points, devient $\deg Q\le n-1$ ; c’est précisément Q12. On peut donc écrire
$$\sum_{k=0}^n \frac{Q(z_k)}{D_k}=0.$$
Or Q14 rend chaque terme positif ou nul. Tous sont donc nuls. Les dénominateurs n’étant pas nuls, $Q$ possède les $n+1$ racines $z_k$ et est nul identiquement. **Le seul cas d’égalité est $W=2^{1-n}T_n$**, dont Q11 a déjà vérifié qu’il convient.

> [!PIEGE]
> Dans le cas d’égalité, un zéro à une extrémité commune à deux intervalles pourrait être compté deux fois. C’est pourquoi le simple comptage par changement de signe de Q13 est remplacé par l’identité de Q6.

## Partie II — Interpolation et convergence des polynômes d’interpolation pour une fonction de classe $\mathcal C^\infty$

L’interpolateur a degré au plus $n-1$, tandis que le produit nodal $W(X)=\prod_{i=1}^n(X-a_i)$ est unitaire de degré $n$. La dérivation à l’ordre $n$ permettra de distinguer ces deux termes.

### II.A — Interpolation d’une fonction de classe $\mathcal C^n$

### Q16
> [!INDICATION]
> Ordonner les zéros et appliquer Rolle dans chaque intervalle entre deux zéros successifs. Combien de zéros conserve-t-on en passant à la dérivée ?

#### Solution

Soient $t_0<\cdots<t_n$ des zéros de $r$. Sur chaque segment $[t_j,t_{j+1}]$, le théorème de Rolle donne un zéro de $r'$ dans l’intervalle ouvert correspondant. Ces zéros sont distincts. On peut recommencer avec les $n$ zéros ainsi trouvés : après $j$ dérivations, il reste au moins $n+1-j$ zéros distincts. Les hypothèses de continuité et de dérivabilité sont vérifiées à chaque étape puisque $r$ est de classe $\mathcal C^n$. Pour $j=n$, il reste **au moins un zéro de $r^{(n)}$ dans $I$.**

### Q17
> [!INDICATION]
> Traiter les nœuds à part. En un autre point $x$, chercher une fonction auxiliaire qui conserve les zéros aux nœuds et possède un zéro supplémentaire en $x$.

> [!INDICATION]
> Une fois $x$ fixé, ajuster le coefficient d’un multiple de $W$ avant de dériver par rapport à la variable $t$.

#### Solution

En un nœud, $f(x)-P(x)$ et $W(x)$ sont nuls : l’égalité est vraie quel que soit $c$. Fixons maintenant $x$ distinct des nœuds. Pour que $r(t)=f(t)-P(t)-KW(t)$ soit nulle en $x$, il faut choisir
$$K=\frac{f(x)-P(x)}{W(x)}.$$
Aux nœuds, le terme $KW$ s’annule et $P$ coïncide avec $f$. La fonction $r$, de classe $\mathcal C^n$, possède donc les $n+1$ zéros distincts requis par Q16. En un point $c\in I$ où sa dérivée d’ordre $n$ s’annule, il reste
$$0=f^{(n)}(c)-K n!,$$
car le terme $P$ a disparu et le terme dominant $X^n$ de $W$ a pour dérivée d’ordre $n$ la constante $n!$. En revenant au choix de $K$,
$$\boxed{f(x)-P(x)=\frac{f^{(n)}(c)}{n!}W(x)}.$$

> [!PIEGE]
> Le point $c$ peut dépendre de $x$. La formule n’affirme pas que l’erreur est un multiple constant de $W$ sur tout le segment.

### Q18
> [!INDICATION]
> Majoriser séparément la dérivée, dont le point d’évaluation est inconnu, et la distance entre deux points du segment.

#### Solution

La continuité de $f^{(n)}$ sur $[a,b]$ assure l’existence d’un maximum $M_n$ de sa valeur absolue. Peu importe donc le point $c$ de Q17 pour obtenir la première estimation :
$$\|f-P\|_\infty\le \frac{M_n}{n!}\|W\|_\infty.$$
Comme $a_i$ et $x$ appartiennent tous deux à $[a,b]$, chacun des $n$ facteurs $|x-a_i|$ est majoré par $b-a$. On obtient
$$\boxed{\|f-P\|_\infty\le \frac{M_n(b-a)^n}{n!}}.$$

> [!METHODE]
> Conserver les deux versions de l’estimation. Celle avec la longueur du segment s’applique sans connaître les nœuds ; celle avec $\|W\|_\infty$ permet de tirer parti de leur position.

### II.B — Suites de polynômes interpolateurs

### II.B.1 — Convergence uniforme vers la fonction exponentielle

### Q19
> [!INDICATION]
> Examiner la dépendance en $n$ du maximum de la dérivée, puis comparer une puissance de base fixe à une factorielle.

#### Solution

Toutes les dérivées de l’exponentielle sont l’exponentielle elle-même. Sur $[a,b]$, leur maximum commun est $e^b$. Q18 donne
$$\|P_n-f\|_\infty\le e^b\frac{(b-a)^n}{n!}.$$
Le quotient du terme majorant au rang $n+1$ par celui au rang $n$ tend vers zéro, car il vaut $(b-a)/(n+1)$. À partir d’un certain rang, le majorant décroît donc au moins géométriquement vers zéro. **La convergence est uniforme pour tout choix des nœuds**, sans condition reliant les nœuds de deux rangs successifs.

### Q20
> [!INDICATION]
> Chercher une approximation polynomiale de l’exponentielle qui ne provienne pas d’une interpolation en des points distincts.

> [!INDICATION]
> S’inspirer de Q17 pour fabriquer un zéro en $x$ tout en conservant les dérivées nulles en zéro. Appliquer ensuite Rolle successivement.

#### Solution

Utilisons les polynômes de Taylor en zéro, de même degré maximal que les interpolateurs précédents :
$$Q_n(X)=\sum_{k=0}^{n-1}\frac{X^k}{k!}.$$
Fixons $x\ne 0$ et posons $K=(e^x-Q_n(x))/x^n$. La fonction auxiliaire $r(t)=e^t-Q_n(t)-Kt^n$ s’annule en $x$. Ses dérivées d’ordre $j$ pour $0\le j<n$ s’annulent aussi en zéro, puisque $Q_n^{(j)}(0)=1$ et que le terme $Kt^n$ n’y contribue pas à ces ordres.

Entre $0$ et $x$, Rolle donne un zéro de $r'$. On répète l’argument entre zéro et le zéro nouvellement trouvé, en utilisant à chaque étape l’annulation de la dérivée correspondante en zéro. Après $n$ applications, on obtient $r^{(n)}(\xi)=0$ pour un $\xi$ entre $0$ et $x$. En remplaçant $r^{(n)}(\xi)$ par $e^\xi-n!K$, on trouve
$$e^x-Q_n(x)=\frac{e^\xi x^n}{n!}.$$
Le facteur $e^\xi$ est strictement positif et $x^n$ ne s’annule pas. Hors de zéro, $Q_n$ ne prend donc jamais la valeur de l’exponentielle au même point. En zéro, les deux valeurs sont $1$. Enfin, avec $A=\max(|a|,|b|)$, on a $|\xi|\le A$ pour tout $x\in I$, même si $0\notin I$. Par suite,
$$\|e^{(\cdot)}-Q_n\|_\infty\le e^A\frac{A^n}{n!}\longrightarrow 0.$$
**Ces polynômes donnent la suite cherchée.**

> [!PIEGE]
> Pour $x<0$, les termes de la série de l’exponentielle ne sont pas tous positifs. La formule obtenue par Rolle donne directement le signe du reste, qui est celui de $x^n$.

### II.B.2 — Convergence uniforme vers une fonction rationnelle

### Q21
> [!INDICATION]
> Pour raisonner par récurrence, poser $F_k(t)=f^{(k)}(\tan t)$. Distinguer une dérivée par rapport à $t$ d’une dérivée par rapport à l’argument de $f$.

> [!INDICATION]
> Après dérivation du produit de deux facteurs trigonométriques, chercher une formule d’addition du sinus.

#### Solution

Le dénominateur de $f$ est strictement positif sur $\mathbb R$, donc $f$ est de classe $\mathcal C^\infty$. Sur $]-\pi/2,\pi/2[$, la règle de la chaîne donne
$$F_{k+1}(t)=\cos^2(t)F_k'(t).$$
Pour $k=0$, on a $F_0(t)=\cos^2 t$, ce qui est la formule voulue. Supposons-la vraie à l’ordre $k$ et posons $\varphi=(k+1)t+k\pi/2$. En dérivant $k!\cos^{k+1}(t)\cos\varphi$, on obtient
$$\begin{aligned}
F_k'(t)
&=-(k+1)!\cos^k(t)\big(\sin t\cos\varphi+\cos t\sin\varphi\big)\\
&=-(k+1)!\cos^k(t)\sin(t+\varphi).
\end{aligned}$$
Or $-\sin u=\cos(u+\pi/2)$. Après multiplication par $\cos^2 t$, l’angle du cosinus devient $(k+2)t+(k+1)\pi/2$, ce qui établit l’hérédité. Ainsi
$$\boxed{f^{(k)}(\tan t)=k!\cos^{k+1}(t)\cos\big((k+1)t+k\pi/2\big)}.$$

> [!METHODE]
> Autre façon de retrouver la phase : $f$ est la partie réelle de $(1-\mathrm i x)^{-1}$. Chaque dérivation apporte un facteur $\mathrm i$, et $(1-\mathrm i\tan t)^{-1}$ a pour argument $t$ sur l’intervalle considéré.

### Q22
> [!INDICATION]
> La formule exacte de Q21 contient plus d’information que nécessaire. En extraire une borne indépendante de l’angle.

#### Solution

Pour tout $x\in[-a,a]$, prenons $t=\arctan x$. Dans Q21, chacun des deux facteurs en cosinus a une valeur absolue au plus $1$. Il en résulte $|f^{(n)}(x)|\le n!$. Dans Q18, cette factorielle compense le dénominateur, si bien que
$$\|f-P_n\|_\infty\le (2a)^n.$$
Pour $a<1/2$, la base est strictement inférieure à $1$ : **l’interpolation converge uniformément vers $f$.** L’estimation ne permet pas de conclure en sens inverse si la condition échoue.

### II.B.3 — Cas de la somme d’une série entière

### Q23
> [!INDICATION]
> Sommer la série géométrique avant de calculer les dérivées.

#### Solution

Pour $|x|<1$, la somme de la série géométrique est $(1-x)^{-1}$, fonction $\mathcal C^\infty$ sur cet intervalle. C’est la formule demandée pour $j=0$. À chaque dérivation, l’exposant négatif de $1-x$ et la dérivée de $1-x$ fournissent deux signes moins qui se compensent. La dérivée de $j!(1-x)^{-j-1}$ est ainsi $(j+1)!(1-x)^{-j-2}$. Par récurrence,
$$\boxed{g^{(j)}(x)=\frac{j!}{(1-x)^{j+1}}}.$$

### Q24
> [!INDICATION]
> Fixer $r$ à l’intérieur du rayon. Que sait-on du terme général d’une série numérique convergente ?

#### Solution

La série $\sum c_k r^k$ converge pour ce $r$. En particulier, $c_k r^k$ tend vers zéro ; la suite de ses modules est bornée. On peut prendre $C=\sup_{k\ge 0}|c_k|r^k$, qui est fini. En divisant par $r^k>0$, on obtient
$$\boxed{|c_k|\le C/r^k}.$$
La constante dépend éventuellement du rayon auxiliaire $r$, mais pas de l’indice $k$.

### Q25
> [!INDICATION]
> Dériver terme à terme à l’intérieur du rayon et appliquer Q24 aux coefficients de la série obtenue.

> [!INDICATION]
> Pour sommer le majorant, comparer ses coefficients à ceux d’une dérivée de la série géométrique. Quelle variable sans dimension apparaît ?

#### Solution

La série dérivée à l’ordre $n$ a pour premier indice $k=n$. Pour $|x|<r$, elle converge absolument, et Q24 entraîne
$$\begin{aligned}
|f^{(n)}(x)|
&\le\sum_{k=n}^{\infty}\frac{k!}{(k-n)!}\frac{C}{r^k}|x|^{k-n}\\
&=\frac{C}{r^n}\sum_{k=n}^{\infty}\frac{k!}{(k-n)!}
\left(\frac{|x|}{r}\right)^{k-n}.
\end{aligned}$$
La somme restante est la série dérivée de $g$ à l’ordre $n$, évaluée en $|x|/r<1$. Par Q23, elle vaut $n!/(1-|x|/r)^{n+1}$. En tenant compte du facteur $r^{-n}$ déjà sorti de la somme, il reste
$$\boxed{|f^{(n)}(x)|\le\frac{n!\,rC}{(r-|x|)^{n+1}}}.$$

### Q26
> [!INDICATION]
> Fixer d’abord $r>a$. Écrire le majorant de l’erreur sous la forme d’une constante multipliée par une puissance, puis ajuster $r$.

#### Solution

Sur $[-a,a]$, le dénominateur $r-|x|$ est au moins $r-a$. D’après Q25, le quotient $M_n/n!$ est donc au plus $rC/(r-a)^{n+1}$. En multipliant par la puissance de la longueur du segment, comme en Q18, on obtient
$$\|P_n-f\|_\infty\le \frac{rC}{r-a}\left(\frac{2a}{r-a}\right)^n.$$
Pour que la puissance tende vers zéro, il suffit de choisir $r-a>2a$. Un tel choix est compatible avec Q24 : puisque $a<R/3$, on peut fixer $3a<r<R$. Le préfacteur ne dépend dès lors plus de $n$, et **la convergence est uniforme sur $[-a,a]$.**

> [!PIEGE]
> Ne pas prendre $r=R$ : on n’a fait aucune hypothèse de convergence de la série au bord de son intervalle de convergence.

### II.B.4 — Interpolation aux points de Tchebychev

### Q27
> [!INDICATION]
> Revenir de $[-a,a]$ à $[-1,1]$ en sortant un facteur $a$ de chaque facteur linéaire. Contrôler ensuite la normalisation par le coefficient dominant.

#### Solution

Chaque nœud de Tchebychev s’écrit $ay_{k,n}$. L’ordre décroissant de ces nœuds n’affecte pas leur produit. La factorisation de Q10 donne
$$\begin{aligned}
W_n^*(X)
&=a^n\prod_{k=1}^n(X/a-y_{k,n})\\
&=a^n2^{1-n}T_n(X/a).
\end{aligned}$$
Si $|x|\le a$, alors $|x/a|\le 1$ ; Q11 majore donc $|W_n^*(x)|$ par $2(a/2)^n$. La borne est atteinte en $x=a$ :
$$\boxed{\|W_n^*\|_\infty=2(a/2)^n}.$$

> [!METHODE]
> Si $U$ est un autre polynôme unitaire de degré $n$, alors $a^{-n}U(aX)$ est unitaire. Q13 sur $[-1,1]$ montre ainsi que la norme de $U$ sur $[-a,a]$ ne peut être plus petite. C’est le **produit nodal** qui est optimisé, pas nécessairement l’erreur exacte pour chaque fonction.

### Q28
> [!INDICATION]
> Reprendre la borne de Q22 sur les dérivées et utiliser la première estimation de Q18 pour conserver le facteur nodal.

#### Solution

Pour la fonction rationnelle, le calcul des dérivées a déjà donné $M_n/n!\le 1$. La première estimation de Q18, directement issue de Q17, permet de conserver le facteur nodal exact. Il vient par Q27
$$\|P_n^*-f\|_\infty\le 2(a/2)^n.$$
**La convergence uniforme est donc assurée pour $a<2$.** Le changement par rapport à Q22 vient entièrement des points d’interpolation : la borne sur les dérivées est la même.

### Q29
> [!INDICATION]
> Dans le raisonnement de Q26, modifier seulement l’estimation du produit nodal. Recalculer la condition à imposer au rayon auxiliaire.

#### Solution

Choisissons provisoirement $a<r<R$. La borne de Q25 sur $M_n/n!$ reste $rC/(r-a)^{n+1}$. Au lieu de $(2a)^n$, on utilise maintenant $2(a/2)^n$ comme norme du produit nodal. La formule d’erreur fournit
$$\|P_n^*-f\|_\infty\le\frac{2rC}{r-a}
\left(\frac{a}{2(r-a)}\right)^n.$$
Il faut rendre la base strictement inférieure à $1$, ce qui revient à demander $r>3a/2$. L’hypothèse $a<2R/3$ permet de fixer $r$ entre $3a/2$ et $R$. Le membre de droite tend alors vers zéro et **les interpolateurs convergent uniformément vers $f$.**

## Partie III — Phénomène de Runge

Cette fois, on veut prouver qu’une erreur devient grande. L’intégrale de III.A déterminera le signe de la limite d’un **logarithme moyen** ; ce signe décidera de la croissance d’un produit dans III.C.

### III.A — Étude d’une intégrale généralisée

### Q30
> [!INDICATION]
> Séparer la monotonie de la question d’intégrabilité. Pour cette dernière, factoriser $1-t^2$ afin d’isoler le seul terme singulier au bord.

#### Solution

Le quotient dans le logarithme est continu et strictement positif pour $0\le t<1$, car $\alpha>0$. La fonction $h_\alpha$ y est donc continue. Sa dérivée est
$$h_\alpha'(t)=-\frac{2t}{1-t^2}-\frac{2t}{\alpha^2+t^2}.$$
Elle est négative pour $0<t<1$, donc $h_\alpha$ est décroissante. Pour étudier l’intégrabilité, écrivons
$$h_\alpha(t)=\ln(1-t)+B_\alpha(t),$$
où $B_\alpha(t)=\ln(1+t)-\ln(\alpha^2+t^2)$ se prolonge continûment sur $[0,1]$. Le terme $B_\alpha$ est borné, et la valeur absolue du terme singulier a pour intégrale
$$\int_0^1|\ln(1-t)|\,dt=\int_0^1(-\ln u)\,du.$$
Cette dernière intégrale vaut $1$, par la primitive $u-u\ln u$ et sa limite en $0^+$. **L’intégrabilité absolue est établie**, même si la fonction n’est pas bornée au voisinage de $1$.

### Q31
> [!INDICATION]
> Dans les deux logarithmes venant du numérateur, choisir le contenu du logarithme comme nouvelle variable et examiner les intervalles obtenus.

#### Solution

La décomposition logarithmique de Q30 est une somme de termes intégrables. Elle peut donc être intégrée terme à terme :
$$J_\alpha=\int_0^1\ln(1-t)\,dt+\int_0^1\ln(1+t)\,dt-\int_0^1\ln(\alpha^2+t^2)\,dt.$$
Dans la première intégrale, $u=1-t$ conduit à l’intégrale de $\ln u$ entre $0$ et $1$ après inversion des bornes. Dans la deuxième, $u=1+t$ donne l’intégrale de la même fonction entre $1$ et $2$. Par additivité,
$$\boxed{J_\alpha=\int_0^2\ln u\,du-\int_0^1\ln(\alpha^2+t^2)\,dt}.$$

### Q32
> [!INDICATION]
> Pour l’intégrale contenant le paramètre, dériver le logarithme dans une intégration par parties.

> [!INDICATION]
> Dans la fraction rationnelle obtenue, comparer le numérateur au dénominateur afin de faire apparaître une primitive en arctangente.

#### Solution

La première intégrale de Q31 vaut $2\ln 2-2$, par la primitive $u\ln u-u$ et sa limite nulle en $0^+$. Pour la seconde, une intégration par parties avec primitive de $1$ égale à $t$ donne
$$\int_0^1\ln(\alpha^2+t^2)\,dt
=\ln(1+\alpha^2)-2\int_0^1\frac{t^2}{\alpha^2+t^2}\,dt.$$
La fraction vaut $1-\alpha^2/(\alpha^2+t^2)$. Une primitive de $1/(\alpha^2+t^2)$ est $\alpha^{-1}\arctan(t/\alpha)$. Il en résulte
$$\int_0^1\ln(\alpha^2+t^2)\,dt
=\ln(1+\alpha^2)-2+2\alpha\arctan(1/\alpha).$$
Dans la différence de Q31, les termes constants $-2$ se compensent :
$$\boxed{J_\alpha=2\ln 2-\ln(1+\alpha^2)-2\alpha\arctan(1/\alpha)}.$$

### Q33
> [!INDICATION]
> La question demande un intervalle d’existence, pas une valeur optimale de sa borne. Examiner la limite au bord pertinent.

#### Solution

Quand $\alpha$ tend vers $0$ par valeurs positives, $\ln(1+\alpha^2)$ tend vers zéro. De plus, $\arctan(1/\alpha)$ reste compris entre $0$ et $\pi/2$, donc le produit par $\alpha$ tend également vers zéro. La formule explicite montre que
$$\lim_{\alpha\to0^+}J_\alpha=2\ln 2.$$
Cette limite étant strictement positive, il existe $\gamma>0$ tel que $|J_\alpha-2\ln 2|<\ln 2$ pour $0<\alpha<\gamma$. On a alors **$J_\alpha>0$ sur cet intervalle**. Il n’est pas nécessaire de donner un signe constant à l’intégrande.

### III.B — Application à une somme de Riemann

### Q34
> [!INDICATION]
> Comparer l’intégrale sur l’intervalle entre deux milieux successifs, et non sur une maille touchant $1$, aux rectangles construits avec ses valeurs aux extrémités.

> [!INDICATION]
> En sommant, repérer quelle valeur manque dans la somme des rectangles de gauche et dans celle des rectangles de droite.

#### Solution

Écrivons $u_k=a_{k,n}$ et $h_k=h_\alpha(u_k)$. L’intervalle entre $u_k$ et $u_{k+1}$ a pour longueur $1/n$. La décroissance place $h_\alpha(t)$ entre $h_{k+1}$ et $h_k$ sur cet intervalle, quel que soit leur signe. Par intégration,
$$\frac{h_{k+1}}{n}\le\int_{u_k}^{u_{k+1}}h_\alpha(t)\,dt\le\frac{h_k}{n}.$$
Notons $I_n$ l’intégrale de $h_\alpha$ sur $[u_0,u_{n-1}]$. Pour l’encadrer, sommons les inégalités pour $0\le k\le n-2$. La somme des valeurs de droite omet $h_0$, celle des valeurs de gauche omet $h_{n-1}$. Ainsi
$$S_n(h_\alpha)-\frac{h_0}{n}\le I_n\le S_n(h_\alpha)-\frac{h_{n-1}}{n}.$$
En isolant la somme de Riemann, on trouve bien
$$\boxed{I_n+\frac{h_{n-1}}{n}\le S_n(h_\alpha)\le I_n+\frac{h_0}{n}},$$
avec $u_0=1/(2n)$ et $u_{n-1}=1-1/(2n)$. Pour $n=1$, les milieux extrêmes coïncident et l’encadrement est une égalité.

### Q35
> [!INDICATION]
> Dans l’encadrement précédent, étudier séparément l’intégrale tronquée et les deux termes de bord. Pour le dernier milieu, réutiliser la décomposition de Q30.

#### Solution

Comme $h_\alpha$ est intégrable, l’intégrale entre $u_0$ et $u_{n-1}$ tend vers $J_\alpha$ : les deux morceaux omis ont des intégrales tendant vers zéro. À gauche, $h_\alpha(u_0)$ tend vers la valeur finie $h_\alpha(0)$, donc sa contribution divisée par $n$ disparaît.

À droite, $h_\alpha(u_{n-1})$ ne reste pas borné. Toutefois $1-u_{n-1}=1/(2n)$, et le terme $B_\alpha$ de Q30 est borné. Ainsi
$$h_\alpha(u_{n-1})=-\ln(2n)+O(1).$$
La division par $n$ rend là encore le terme négligeable. Les deux bornes de Q34 ayant la même limite,
$$\boxed{\lim_{n\to\infty} S_n(h_\alpha)=J_\alpha}.$$

> [!PIEGE]
> Le théorème usuel sur les sommes de Riemann d’une fonction continue sur un segment ne s’applique pas directement : $h_\alpha$ n’est pas continue sur le segment fermé $[0,1]$. Il fallait contrôler le milieu le plus proche de la singularité.

### Q36
> [!INDICATION]
> Transformer le produit en somme. Faire attention à la distinction entre la somme des logarithmes et leur moyenne.

#### Solution

Notons $D_n$ le produit de la question. Tous les nœuds sont strictement entre $0$ et $1$, donc ses facteurs sont positifs. Son logarithme vérifie
$$\ln D_n=\sum_{k=0}^{n-1}h_\alpha(a_{k,n}).$$
Ainsi $\ln D_n/n=S_n(h_\alpha)$. Pour $0<\alpha<\gamma$, la moyenne tend vers $J_\alpha>0$. À partir d’un certain rang, elle dépasse $J_\alpha/2$, si bien que $D_n\ge\exp(nJ_\alpha/2)$. **Le produit, égal à sa valeur absolue, tend vers $+\infty$.**

> [!METHODE]
> Il n’est pas nécessaire que tous les facteurs dépassent $1$. C’est le signe de la limite du logarithme **moyen** qui contrôle la croissance ou la décroissance exponentielle du produit.

### III.C — Le phénomène de Runge

### Q37
> [!INDICATION]
> Utiliser l’unicité de l’interpolateur plutôt que la formule explicite de Lagrange. Pour la valeur complexe demandée, revenir à la définition de $Q_n$.

#### Solution

La réflexion $x\mapsto -x$ permute les $2n$ nœuds. Pour chaque nœud $u$, on a donc $R_n(-u)=f_\alpha(-u)$, et cette valeur vaut $f_\alpha(u)$ par parité de la fonction. Le polynôme $R_n(-X)$ a en outre degré au plus $2n-1$. Il vérifie toutes les conditions qui déterminent de manière unique $R_n(X)$, donc **$R_n$ est pair**. Enfin, en $\alpha\mathrm i$, le facteur $X^2+\alpha^2$ est nul. Dans $1-(X^2+\alpha^2)R_n(X)$ il reste seulement
$$\boxed{Q_n(\alpha\mathrm i)=1}.$$

### Q38
> [!INDICATION]
> Compter les racines imposées par l’interpolation. Avant de comparer avec le degré, affiner la borne sur le degré de $R_n$ grâce à Q37.

#### Solution

La puissance $X^{2n-1}$ est impaire et ne peut intervenir dans $R_n$. Ainsi la borne de degré s’abaisse à $2n-2$ pour $R_n$, puis à $2n$ pour $Q_n$. Aux nœuds, la valeur de $(X^2+\alpha^2)R_n(X)$ est $1$, donc chacun des $2n$ nœuds est racine de $Q_n$. Ces points sont distincts et $Q_n$ n’est pas identiquement nul d’après sa valeur en $\alpha\mathrm i$.

Le produit unitaire des $2n$ facteurs correspondants divise $Q_n$ et atteint déjà le degré maximal possible. Le quotient est une constante réelle non nulle. En regroupant les facteurs correspondant à $u$ et $-u$, on obtient l’identité polynomiale
$$\boxed{Q_n(X)=\lambda_n\prod_{k=0}^{n-1}(X^2-a_{k,n}^2)}.$$

> [!PIEGE]
> Sans la parité, la majoration immédiate du degré de $Q_n$ serait $2n+1$. Les racines seules ne suffiraient alors pas à prouver que le quotient est constant.

### Q39
> [!INDICATION]
> Les nœuds permettent de trouver les facteurs, mais pas le multiplicateur. Choisir un point hors des nœuds où la valeur de $Q_n$ est déjà connue.

#### Solution

La factorisation de Q38 est une identité entre polynômes, donc on peut l’évaluer en un complexe. Pour $X=\alpha\mathrm i$, chacun des $n$ facteurs vaut $-(\alpha^2+a_{k,n}^2)$. La valeur trouvée en Q37 impose
$$\lambda_n=\frac{(-1)^n}{\prod_{k=0}^{n-1}(\alpha^2+a_{k,n}^2)}.$$
Pour revenir à l’erreur, il suffit de diviser $Q_n(x)$ par $x^2+\alpha^2$ : ce dénominateur ne s’annule pas sur le segment réel. En effet, par définition de $f_\alpha$, le quotient est précisément $f_\alpha(x)-R_n(x)$. D’où
$$\boxed{f_\alpha(x)-R_n(x)=\frac{(-1)^n}{x^2+\alpha^2}\prod_{k=0}^{n-1}\frac{x^2-a_{k,n}^2}{\alpha^2+a_{k,n}^2}}.$$

### Q40
> [!INDICATION]
> Évaluer l’identité précédente à l’extrémité droite et reconnaître le produit étudié en III.B.

#### Solution

Le point $1$ n’est pas un nœud. À cette extrémité, les numérateurs $1-a_{k,n}^2$ sont tous positifs. Le seul facteur de signe variable dans l’erreur est $(-1)^n$. Après passage à la valeur absolue,
$$|f_\alpha(1)-R_n(1)|=\frac{1}{1+\alpha^2}\prod_{k=0}^{n-1}\frac{1-a_{k,n}^2}{\alpha^2+a_{k,n}^2}.$$
Le préfacteur est fixe et positif. Le produit est celui de Q36, donc pour $0<\alpha<\gamma$,
$$\boxed{|f_\alpha(1)-R_n(1)|\longrightarrow+\infty}.$$
Il ne s’agit pas seulement d’une absence de convergence uniforme : **les valeurs des interpolateurs ne convergent même pas vers la valeur de la fonction au point $1$.** Par parité, la même observation vaut en $-1$.

## Bilan

**Pour prouver une convergence**, conserver aussi longtemps que possible les deux facteurs $M_n/n!$ et $\|W_n\|_\infty$ de la borne d’erreur. Pour l’exponentielle, la factorielle suffit à emporter la convergence sur tout segment. Pour les deux autres classes étudiées, voici les conditions **suffisantes** obtenues sur $[-a,a]$ :

| Fonction | Nœuds quelconques | Nœuds de Tchebychev |
|---|---|---|
| $x\mapsto 1/(1+x^2)$ | $a<1/2$ | $a<2$ |
| Somme d’une série entière de rayon $R$ | $a<R/3$ | $a<2R/3$ |

**Pour prouver une divergence**, l’échec d’un majorant ne suffit pas. La partie III donne une autre démarche : éliminer le dénominateur pour former un polynôme, le factoriser à partir des nœuds, déterminer sa constante par une évaluation complexe, puis étudier le produit exact à une extrémité.

Trois raisonnements sont particulièrement transposables : compter les racines après avoir abaissé le degré (Q12–Q15), fabriquer un zéro supplémentaire pour itérer Rolle (Q16–Q17), et contrôler les termes de bord avant de passer d’une somme à une intégrale impropre (Q34–Q35).
