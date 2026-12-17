# Bac général Terminale — Mathématiques (spécialité) — Polynésie 2026, jour 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9eb4aa356c95b21f8fc674154ba70b9b500b5c60#diff-53cb2aa3f88fc056b9a4375d4332a1bc918f61d9e5957df11b91190096421776) |

## Présentation du sujet

L’épreuve dure quatre heures. Elle comprend quatre exercices indépendants de cinq points. L’exercice 1 mobilise les probabilités conditionnelles, le dénombrement et le signe d’un trinôme. L’exercice 2 demande cinq justifications courtes en analyse et en Python. L’exercice 3 part d’une conjecture graphique, établit une convergence et détermine la limite. L’exercice 4 utilise deux projections orthogonales pour calculer le volume d’un tétraèdre.

Les affirmations de l’exercice 2 se traitent séparément. Dans les exercices 1 et 3, les premières questions fournissent des résultats à réutiliser. Dans l’exercice 4, gardez les valeurs exactes des longueurs jusqu’au volume et prévoyez un temps de relecture pour les signes et les coordonnées.

## Exercice 1 (5 points)

## Partie A

**Rappel de cours.** Dans un arbre pondéré, la somme des poids des branches qui partent d’un même nœud vaut $1$. Pour obtenir la probabilité d’une intersection, on multiplie les poids des branches du chemin correspondant.

### Q1

> [!INDICATION]
> Au premier niveau, distinguez les planches par leur matière. Au second niveau, repérez les issues possibles pour chaque matière.

> [!INDICATION]
> Utilisez le complément à $1$ au nœud de départ, puis au nœud $M$. Laissez les poids qui restent à calculer avec la donnée de Q2.

#### Solution

Les planches en mousse représentent $0{,}80$ du stock. Les planches en résine, regroupées dans $\overline M$, représentent donc $1-0{,}80$, soit $0{,}20$ du stock.

Parmi les planches en mousse, la probabilité d’être en bon état vaut $0{,}75$. Toutes les autres sont recyclées, ce qui donne un poids de $0{,}25$ pour la branche de $M$ vers $R$. Parmi les planches en résine, la branche vers $B$ porte $0{,}60$ et les deux autres correspondent au recyclage et à la consolidation.

```text
Départ
|-- 0,80 --> M
|   |-- 0,75 --> B
|   \-- 0,25 --> R
\-- 0,20 --> non M
    |-- 0,60 --> B
    |--    ? --> R
    \--    ? --> C
```

### Q2a

> [!INDICATION]
> Traduisez séparément $\overline M$ et $R$, puis cherchez quel mot relie ces deux événements lorsqu’on prend leur intersection.

#### Solution

L’événement $\overline M\cap R$ se produit si la planche choisie est en résine **et** destinée au recyclage. Comme le choix se fait dans le stock entier, **5 % de l’ensemble des planches sont des planches en résine qui seront recyclées**.

### Q2b

> [!INDICATION]
> Repérez le chemin de la racine jusqu’à $R$ qui passe par $\overline M$. Quel facteur du produit des poids de ce chemin est encore inconnu ?

> [!INDICATION]
> Une fois le poids de la branche de $\overline M$ vers $R$ connu, complétez le nœud $\overline M$ par la règle de la somme des poids.

#### Solution

On se place parmi les planches en résine. Le poids de la branche qui mène de $\overline M$ à $R$ est donc $P_{\overline M}(R)$. Le produit des poids sur le chemin correspondant donne

$$
P(\overline M\cap R)=P(\overline M)P_{\overline M}(R).
$$

Puisque $P(\overline M)=0{,}20$, on peut diviser.

$$
P_{\overline M}(R)=\frac{0{,}05}{0{,}20}.
$$

$$
P_{\overline M}(R)=0{,}25.
$$

Une planche en résine est soit en bon état, soit recyclée, soit consolidée. Les trois poids issus du nœud $\overline M$ ont une somme égale à $1$.

$$
P_{\overline M}(C)=1-0{,}60-0{,}25.
$$

$$
\boxed{P_{\overline M}(C)=0{,}15}
$$

Les branches de $\overline M$ vers $R$ et $C$ portent respectivement $0{,}25$ et $0{,}15$.

```text
non M
|-- 0,60 --> B
|-- 0,25 --> R
\-- 0,15 --> C
```

> [!METHODE]
> Quand on lit « parmi les planches en résine », le groupe de référence est $\overline M$. Si l’énoncé donne la proportion dans le stock entier d’une intersection avec $\overline M$, on la divise par la part des planches en résine pour obtenir la proportion dans ce groupe.

### Q3

> [!INDICATION]
> Relevez les deux chemins qui aboutissent à $B$. Faites intervenir la proportion de chaque matière avant de comparer avec le seuil annoncé.

#### Solution

Les planches en bon état se répartissent en deux groupes disjoints, selon qu’elles sont en mousse ou en résine. La formule des probabilités totales donne

$$
P(B)=P(M\cap B)+P(\overline M\cap B).
$$

Pour le groupe en mousse, on multiplie la part du stock correspondant à cette matière par la part des planches en bon état dans ce groupe.

$$
P(M\cap B)=0{,}80\times 0{,}75.
$$

On fait le même calcul pour le groupe en résine.

$$
P(\overline M\cap B)=0{,}20\times 0{,}60.
$$

Les deux contributions valent respectivement $0{,}60$ et $0{,}12$, d’où

$$
\boxed{P(B)=0{,}72}.
$$

Le seuil de trois quarts correspond à $75\,\%$. Comme la proportion obtenue est de $72\,\%$, **la gérante a tort**.

## Partie B

**Rappel de cours.** Le coefficient $\binom m2$ compte les sous-ensembles de deux éléments d’un ensemble de $m$ éléments. On peut numéroter les boules pour compter les paires, même si les boules d’une même couleur ont le même aspect.

### Q1

> [!INDICATION]
> Comptez les tirages de deux boules en tenant compte du mot « simultanément ». Décomposez ensuite l’événement « gagner une remise » en deux cas selon la couleur de la paire.

#### Solution

Les tirages simultanés correspondent à des paires sans ordre. Puisque le tirage s’effectue au hasard, les $\binom{n+5}{2}$ paires de boules distinctes sont équiprobables.

Pour gagner, il faut tirer deux boules noires ou deux boules rouges. Les deux cas sont disjoints. Il y a $\binom52$ paires noires et $\binom n2$ paires rouges, avec zéro paire rouge quand $n$ vaut $0$ ou $1$. Le rapport du nombre de paires gagnantes au nombre total de paires donne

$$
\boxed{p=\frac{\binom52+\binom n2}{\binom{n+5}{2}}}.
$$

### Q2

> [!INDICATION]
> Comptez d’abord les choix de deux éléments distincts en tenant compte de l’ordre. Combien de fois chaque paire figure-t-elle dans ce décompte ?

#### Solution

Dans un ensemble de $m$ éléments, pour $m\ge 2$, il y a $m$ choix du premier élément et $m-1$ choix du second. Chaque paire donne deux choix ordonnés, d’où la formule

$$
\binom m2=\frac{m(m-1)}{2}.
$$

Le membre de droite vaut aussi zéro pour $m=0$ ou $m=1$, conformément au nombre de paires. En remplaçant les trois coefficients binomiaux,

$$
p=\frac{\frac{5\times 4}{2}+\frac{n(n-1)}{2}}{\frac{(n+5)(n+4)}{2}}.
$$

On multiplie le numérateur et le dénominateur par $2$.

$$
\boxed{p=\frac{20+n(n-1)}{(n+5)(n+4)}}.
$$

### Q3

> [!INDICATION]
> Vérifiez le signe du dénominateur sur les valeurs possibles de $n$. Multipliez l’inégalité pour ramener tous les termes dans un même membre.

> [!INDICATION]
> Étudiez le signe du trinôme obtenu. À la fin, gardez les valeurs compatibles avec un nombre de boules.

#### Solution

Pour tout entier $n\ge 0$, les deux facteurs du dénominateur sont strictement positifs. On peut donc multiplier l’inégalité $p<\frac12$ par $2(n+5)(n+4)$ en conservant son sens. On obtient la condition équivalente

$$
2\bigl(20+n(n-1)\bigr)<(n+5)(n+4).
$$

Le membre de gauche se développe en $2n^2-2n+40$ et celui de droite en $n^2+9n+20$. La condition devient

$$
n^2-11n+20<0.
$$

Le discriminant du trinôme vaut

$$
\delta=(-11)^2-4\times 1\times 20.
$$

Il vaut donc $41$. Les deux racines réelles sont

$$
r_-=\frac{11-\sqrt{41}}2.
$$

$$
r_+=\frac{11+\sqrt{41}}2.
$$

Le coefficient dominant est positif. Le trinôme est strictement négatif dans l’intervalle ouvert entre les racines.

En utilisant $6<\sqrt{41}<7$, on situe $r_-$ entre deux et trois et $r_+$ entre huit et neuf. Les entiers admissibles sont donc

$$
\boxed{n\in\{3,4,5,6,7,8\}}.
$$

## Exercice 2 (5 points)

Pour chaque affirmation, donnez un verdict et justifiez-le par le calcul ou le résultat de cours approprié.

### Q1

> [!INDICATION]
> Développez le produit. Identifiez le terme pour lequel on peut utiliser la croissance comparée d’une puissance de $x$ et de l’exponentielle.

#### Solution

On distribue le facteur $e^{-x}$.

$$
f(x)=xe^{-x}+e^{-x}.
$$

Comme $xe^{-x}$ s’écrit $\frac{x}{e^x}$, la croissance comparée de $x$ et de $e^x$ en $+\infty$ donne

$$
\lim_{x\to+\infty}xe^{-x}=0.
$$

De son côté, $e^{-x}$ tend vers $0$ quand $x$ tend vers $+\infty$. Par somme,

$$
\boxed{\lim_{x\to+\infty}f(x)=0}.
$$

**L’affirmation 1 est fausse.**

### Q2

> [!INDICATION]
> Rappelez le critère de convexité qui utilise la dérivée seconde. Après deux dérivations, factorisez par l’exponentielle pour étudier le signe.

#### Solution

On applique la formule de dérivation d’un produit à $g(x)=xe^x$.

$$
g'(x)=(x+1)e^x.
$$

On dérive de nouveau.

$$
g''(x)=(x+2)e^x.
$$

Sur $[-2\,;+\infty[$, le facteur $x+2$ est positif ou nul et l’exponentielle est strictement positive. On en déduit $g''(x)\ge 0$ sur tout l’intervalle, y compris en $-2$ où la dérivée seconde s’annule. Pour une fonction deux fois dérivable, ce signe suffit à établir la convexité. **L’affirmation 2 est vraie.**

### Q3

> [!INDICATION]
> Dans l’intégration par parties, choisissez le facteur qui devient constant après dérivation. Trouvez une primitive de l’autre facteur puis calculez le crochet aux bornes.

#### Solution

On prend $u(x)=x$ et $v(x)=-\cos x$. La dérivée de $u$ vaut $1$ et celle de $v$ vaut $\sin x$. La formule d’intégration par parties donne

$$
\int_0^\pi x\sin x\,\mathrm dx
=\left[-x\cos x\right]_0^\pi+\int_0^\pi\cos x\,\mathrm dx.
$$

La contribution de la borne $0$ au crochet est nulle. À la borne $\pi$, le produit $-\pi\cos\pi$ vaut $\pi$. Par ailleurs,

$$
\int_0^\pi \cos x\,\mathrm dx=\sin\pi-\sin 0.
$$

Cette deuxième contribution vaut zéro. On obtient

$$
\boxed{\int_0^\pi x\sin x\,\mathrm dx=\pi}.
$$

**L’affirmation 3 est fausse.**

### Q4

> [!INDICATION]
> Cherchez la famille des solutions de l’équation différentielle. Utilisez ensuite la condition en $0$ pour déterminer la constante de cette famille.

#### Solution

La fonction constante égale à $\frac52$ vérifie l’équation, car son second membre vaut zéro. En posant $z(x)=y(x)-\frac52$, l’équation de départ devient $z'=2z$. Les solutions de cette dernière équation s’écrivent $z(x)=K e^{2x}$, où $K$ est un réel. On revient à $y$.

$$
y(x)=K e^{2x}+\frac52.
$$

La condition $y(0)=1$ donne

$$
K+\frac52=1.
$$

On obtient $K=-\frac32$. La condition initiale détermine ainsi une unique solution.

$$
\boxed{y(x)=-\frac32e^{2x}+\frac52}
$$

On reconnaît la fonction $h$ de l’énoncé. **L’affirmation 4 est vraie.**

### Q5

> [!INDICATION]
> Pour `n = 5`, écrivez la liste des valeurs prises par `k`. Suivez ensuite la valeur de `f` après chaque passage dans la boucle.

#### Solution

Avec `n = 5`, la boucle utilise `range(1, 6)`. En Python, la borne supérieure de `range` est exclue. À chaque étape, le produit déjà calculé est multiplié par le nouvel entier `k`.

| Étape | Départ | $k=1$ | $k=2$ | $k=3$ | $k=4$ | $k=5$ |
| --- | --- | --- | --- | --- | --- | --- |
| Valeur de `f` | $1$ | $1$ | $2$ | $6$ | $24$ | $120$ |

L’instruction `return f` renvoie la dernière valeur après la boucle. **L’affirmation 5 est vraie.**

## Exercice 3 (5 points)

## Partie A

La relation $u_{n+1}=f(u_n)$ permet de calculer chaque terme à partir du précédent. La croissance de $f$ permet aussi de comparer les images de deux termes déjà ordonnés.

### Q1

> [!INDICATION]
> Dans la relation de récurrence, choisissez le rang qui donne $u_1$ et utilisez la valeur initiale.

#### Solution

Pour $n=0$, la relation donne

$$
u_1=\ln(3u_0^2+1).
$$

Avec $u_0=2$, l’argument du logarithme vaut $3\times 4+1$. Ainsi

$$
\boxed{u_1=\ln(13)}.
$$

On obtient $u_1\approx 2{,}565$ à la calculatrice.

### Q2

> [!INDICATION]
> Suivez les ordonnées des points quand le rang augmente. Regardez dans quel sens elles évoluent et vers quelle valeur elles semblent tendre.

#### Solution

Sur le graphique, les points montent et les écarts verticaux entre deux points consécutifs deviennent petits. Les derniers points sont situés près de l’ordonnée $3{,}8$. **On conjecture que la suite est croissante et qu’elle converge vers une limite voisine de $3{,}8$.**

On peut retrouver la tendance en calculant quelques termes successifs par la relation de récurrence.

| Rang $n$ | 0 | 1 | 2 | 4 | 8 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| Valeur de $u_n$ au millième | 2,000 | 2,565 | 3,032 | 3,547 | 3,765 | 3,781 |

Les deux questions suivantes établissent la croissance et la convergence.

### Q3

> [!INDICATION]
> Pour initialiser la récurrence, vérifiez l’encadrement sur le premier couple de termes consécutifs.

> [!INDICATION]
> Pour l’hérédité, appliquez $f$ aux quatre membres de l’encadrement. Comparez ensuite les images des deux bornes aux bornes de départ.

#### Solution

On note $\mathcal P(n)$ la propriété $2\le u_n\le u_{n+1}\le 4$.

**Initialisation.** On a $u_0=2$ et, d’après Q1, $u_1=\ln(13)$. Comme $\ln(13)\approx 2{,}565$, on a $2\le u_0\le u_1\le4$. La propriété $\mathcal P(0)$ est vérifiée.

**Hérédité.** Supposons $\mathcal P(n)$ vraie pour un entier naturel $n$. Les quatre membres de cet encadrement sont dans le domaine où $f$ est croissante. On peut donc écrire

$$
\begin{aligned}
f(2)&\le f(u_n)\\
f(u_n)&\le f(u_{n+1})\\
f(u_{n+1})&\le f(4).
\end{aligned}
$$

La relation de récurrence transforme les deux termes centraux en $u_{n+1}$ et $u_{n+2}$. Les images des bornes sont $\ln(13)$ et $\ln(49)$, donc

$$
\begin{aligned}
\ln(13)&\le u_{n+1}\\
u_{n+1}&\le u_{n+2}\\
u_{n+2}&\le \ln(49).
\end{aligned}
$$

On sait que $\ln(13)>2$ et que $\ln(49)\approx 3{,}892$, donc $\ln(49)<4$. On en déduit $2\le u_{n+1}\le u_{n+2}\le 4$. C’est la propriété $\mathcal P(n+1)$.

**Conclusion.** Par récurrence, **$2\le u_n\le u_{n+1}\le4$ pour tout entier naturel $n$**.

> [!METHODE]
> Si $f$ est croissante sur l’intervalle considéré, appliquer $f$ à l’encadrement conserve le sens des inégalités et décale d’un rang les termes de la suite. Si les images des bornes restent dans l’intervalle initial, on peut retrouver les mêmes bornes au rang suivant.

### Q4

> [!INDICATION]
> Dans l’encadrement précédent, repérez la comparaison qui donne le sens de variation et la borne qui permet d’appliquer un théorème de convergence.

#### Solution

Pour tout $n$, l’inégalité $u_n\le u_{n+1}$ donne la croissance de $(u_n)$ et $u_n\le 4$ donne un majorant. Par le théorème de convergence des suites monotones, **la suite converge**. En passant à la limite dans $2\le u_n\le 4$, on obtient aussi $\ell\in[2\,;4]$.

## Partie B

Chercher les solutions de $f(x)=x$ revient à chercher les zéros de $g(x)=f(x)-x$. L’encadrement de la partie A donne l’intervalle sur lequel travailler.

### Q1

> [!INDICATION]
> Identifiez la fonction $U$ à l’intérieur du logarithme et utilisez la dérivée de $\ln U$. Dérivez aussi le terme $-x$.

#### Solution

On pose $U(x)=3x^2+1$. Cette fonction est strictement positive et vérifie $U'(x)=6x$. En utilisant la formule $(\ln U)'=\frac{U'}{U}$, on obtient

$$
g'(x)=\frac{6x}{3x^2+1}-1.
$$

En écrivant le second terme avec le même dénominateur puis en développant le numérateur,

$$
\boxed{g'(x)=\frac{-3x^2+6x-1}{3x^2+1}}.
$$

### Q2

> [!INDICATION]
> Examinez le signe du dénominateur de $g'$. Pour le numérateur, une écriture faisant apparaître $(x-1)^2$ exploite directement le fait que $x$ est au moins égal à $2$.

#### Solution

Le dénominateur $3x^2+1$ est strictement positif. On réécrit le numérateur sous la forme

$$
-3x^2+6x-1=2-3(x-1)^2.
$$

Sur $[2\,;4]$, la quantité $x-1$ est au moins égale à $1$. Son carré est donc au moins égal à $1$, ce qui donne

$$
2-3(x-1)^2\le -1.
$$

Le numérateur est strictement négatif. Il s’ensuit que $g'(x)<0$ sur l’intervalle. **La fonction $g$ est strictement décroissante sur $[2\,;4]$.**

### Q3

> [!INDICATION]
> Comparez les signes aux bornes de l’intervalle et utilisez la continuité. Pour l’unicité, exploitez le sens de variation.

> [!INDICATION]
> Avec une table de valeurs, cherchez deux abscisses proches dont les images ont des signes opposés. Resserrez l’encadrement jusqu’à pouvoir décider de l’arrondi demandé.

#### Solution

La fonction $g$ est continue sur $[2\,;4]$, puisqu’elle y est dérivable. Aux deux bornes, on obtient

$$
g(2)=\ln(13)-2.
$$

$$
g(4)=\ln(49)-4.
$$

Le premier nombre est strictement positif et le second strictement négatif. Le théorème des valeurs intermédiaires assure l’existence d’une solution $\alpha$ dans $]2\,;4[$. La stricte décroissance de $g$ fait que la valeur $0$ est atteinte une seule fois sur $[2\,;4]$.

Une table de valeurs permet d’encadrer $\alpha$ plus précisément.

$$
g(3{,}782)\approx 1{,}55\times10^{-4}.
$$

$$
g(3{,}783)\approx -3{,}28\times10^{-4}.
$$

La solution se trouve donc entre $3{,}782$ et $3{,}783$. Tout cet intervalle s’arrondit au même centième.

$$
\boxed{\alpha\approx 3{,}78}
$$

### Q4

> [!INDICATION]
> Faites tendre $n$ vers $+\infty$ dans la relation de récurrence. Quel théorème permet de faire passer la limite à l’intérieur de $f$ ?

> [!INDICATION]
> Vérifiez que la limite est dans l’intervalle où l’unicité du zéro de $g$ a été établie.

#### Solution

La suite $(u_n)$ converge vers $\ell$, donc la suite décalée $(u_{n+1})$ a la même limite. La fonction $f$ est continue sur $[2\,;4]$, qui contient $\ell$, si bien que

$$
\lim_{n\to+\infty}f(u_n)=f(\ell).
$$

En utilisant $u_{n+1}=f(u_n)$, on en déduit

$$
\ell=f(\ell).
$$

Ainsi $g(\ell)=0$. Comme $\ell\in[2\,;4]$ et que $\alpha$ est l’unique zéro de $g$ sur cet intervalle,

$$
\boxed{\ell=\alpha}.
$$

> [!METHODE]
> Pour une suite définie par itération, établissez d’abord sa convergence. La continuité donne ensuite une équation satisfaite par la limite. L’encadrement de la suite permet de choisir l’intervalle sur lequel chercher la solution de cette équation.

## Exercice 4 (5 points)

**Rappel de cours.** Un vecteur non nul est normal à un plan lorsqu’il est orthogonal à deux directions non colinéaires de ce plan. Pour calculer un volume, on utilisera la projection sur le plan de la base pour la hauteur du tétraèdre et une projection sur un côté de la base pour l’aire du triangle.

### Q1a

> [!INDICATION]
> Calculez deux vecteurs ayant la même origine parmi les trois points. Cherchez si un même coefficient rend leurs coordonnées proportionnelles.

#### Solution

En soustrayant les coordonnées de $A$ à celles de $B$ et de $C$, on trouve

$$
\overrightarrow{AB}=\begin{pmatrix}-1\\1\\3\end{pmatrix}.
$$

$$
\overrightarrow{AC}=\begin{pmatrix}-3\\2\\1\end{pmatrix}.
$$

Si $\overrightarrow{AC}$ était un multiple de $\overrightarrow{AB}$, le coefficient serait $3$ d’après les abscisses. D’après les deuxièmes coordonnées, il serait $2$.

Les vecteurs sont donc non colinéaires, ce qui entraîne que **$A$, $B$ et $C$ déterminent un unique plan**.

### Q1b

> [!INDICATION]
> Utilisez deux directions du plan obtenues dans la question précédente. Calculez le produit scalaire de $\vec n$ avec chacune.

#### Solution

Dans le repère orthonormé, le produit scalaire se calcule en additionnant les produits des coordonnées de même rang.

$$
\vec n\cdot\overrightarrow{AB}=5(-1)+8\cdot 1+(-1)\cdot 3.
$$

$$
\vec n\cdot\overrightarrow{AC}=5(-3)+8\cdot 2+(-1)\cdot 1.
$$

Ces deux sommes sont nulles. Le vecteur $\vec n$ est non nul et orthogonal à $\overrightarrow{AB}$ et $\overrightarrow{AC}$. Comme ces vecteurs sont non colinéaires, **$\vec n$ est normal à $(ABC)$**.

### Q1c

> [!INDICATION]
> Les coordonnées du vecteur normal fournissent les coefficients de $x$, $y$ et $z$. Quel point du plan peut servir à déterminer le terme constant ?

#### Solution

Un point $X(x\,;y\,;z)$ appartient au plan si et seulement si le vecteur $\overrightarrow{AX}$ est orthogonal à $\vec n$. Les coordonnées de $\overrightarrow{AX}$ sont $(x-1\,;y-2\,;z+1)$. La condition $\overrightarrow{AX}\cdot\vec n=0$ s’écrit alors

$$
5(x-1)+8(y-2)-(z+1)=0.
$$

En développant, on obtient l’équation cartésienne

$$
\boxed{5x+8y-z-22=0}.
$$

### Q1d

> [!INDICATION]
> Substituez les coordonnées de $D$ dans le membre de gauche de l’équation du plan. Tenez compte du signe de la troisième coordonnée.

#### Solution

Avec $D(8\,;2\,;-11)$, le terme $-z$ vaut $11$. Le membre de gauche prend la valeur

$$
5\times 8+8\times 2+11-22=45.
$$

Cette valeur est non nulle. **Le point $D$ est donc extérieur au plan $(ABC)$.**

### Q2a

> [!INDICATION]
> Quel vecteur déjà trouvé dirige la droite perpendiculaire au plan ? Écrivez les coordonnées d’un point mobile à partir de celles de $D$ et de ce vecteur.

#### Solution

La droite $\Delta$ passe par $D$ et est orthogonale au plan $(ABC)$. Elle est donc dirigée par le vecteur normal $\vec n$. Un point $X$ est sur cette droite si et seulement s’il existe $t\in\mathbb R$ tel que

$$
\overrightarrow{DX}=t\vec n.
$$

En lisant les composantes, on obtient la représentation paramétrique, pour $t$ réel.

$$
\boxed{\begin{cases}
x=8+5t\\
y=2+8t\\
z=-11-t
\end{cases}}
$$

### Q2b

> [!INDICATION]
> Un point de l’intersection vérifie à la fois la représentation paramétrique de la droite et l’équation du plan. Substituez les coordonnées paramétrées pour obtenir une équation en $t$.

#### Solution

On part d’un point quelconque de $\Delta$. Son appartenance au plan exige

$$
5(8+5t)+8(2+8t)-(-11-t)-22=0.
$$

Les termes en $t$ s’ajoutent et donnent $(25+64+1)t$. Les termes constants ont une somme de $45$. L’équation devient

$$
90t+45=0.
$$

On trouve un unique paramètre $t=-\frac12$. Dans la représentation de $\Delta$, les coordonnées correspondantes sont

$$
\begin{aligned}
x&=8-\frac52\\
y&=2-4\\
z&=-11+\frac12.
\end{aligned}
$$

On obtient donc **$E\left(\frac{11}{2}\,;-2\,;-\frac{21}{2}\right)$**.

### Q2c

> [!INDICATION]
> Exprimez $\overrightarrow{DE}$ avec le paramètre trouvé et le vecteur directeur de $\Delta$. Comment se comporte la norme lorsqu’on multiplie un vecteur par un scalaire ?

#### Solution

Comme $\Delta$ est perpendiculaire au plan et le coupe en $E$, le point $E$ est le pied de la perpendiculaire issue de $D$. La distance du point $D$ au plan vaut donc $DE$. D’après la représentation paramétrique,

$$
\overrightarrow{DE}=-\frac12\vec n.
$$

En prenant la norme, le facteur scalaire devient $\left|-\frac12\right|$. Dans le repère orthonormé, la norme de $\vec n$ est $\sqrt{5^2+8^2+(-1)^2}$. Il vient

$$
DE=\frac12\sqrt{90}.
$$

$$
\boxed{DE=\frac{3\sqrt{10}}2}
$$

### Q3a

> [!INDICATION]
> Pour établir que $H$ est un projeté sur $(BC)$, formulez une condition d’appartenance et une condition d’orthogonalité. Associez chacune à une entrée de la feuille de calculs.

> [!INDICATION]
> Retrouvez le paramètre à partir de l’équation de l’abscisse, puis vérifiez les deux autres coordonnées.

#### Solution

L’entrée 1 effectue le produit scalaire de $\overrightarrow{AH}$ par $\overrightarrow{BC}$. Comme la sortie vaut $0$, ces deux vecteurs sont orthogonaux.

L’entrée 2 correspond au système qui doit fournir un paramètre de $H$ sur $(BC)$. La sortie imprimée affiche $k=-\frac13$ avec un signe erroné. L’équation de l’abscisse est

$$
-2k=-\frac23.
$$

Elle impose $k=\frac13$. Pour cette valeur, on obtient bien les trois coordonnées de $H$.

$$
\begin{aligned}
-2\cdot\frac13&=-\frac23\\
3+\frac13&=\frac{10}{3}\\
2-2\cdot\frac13&=\frac43.
\end{aligned}
$$

Le point $H$ est sur $(BC)$ et $(AH)$ lui est perpendiculaire. **Ainsi $H$ est le projeté orthogonal de $A$ sur $(BC)$.**

### Q3b

> [!INDICATION]
> Prenez le triangle $ABC$ comme base du tétraèdre. Repérez d’abord sa hauteur relative au côté $[BC]$, puis la hauteur du tétraèdre relative au plan $(ABC)$.

#### Solution

Les calculs 3 et 4 fournissent les longueurs $AH=\sqrt{10}$ et $BC=3$. La projection trouvée en Q3a montre que la longueur $AH$ est la hauteur du triangle $ABC$ relative à $[BC]$. Son aire est donc

$$
\mathcal B=\frac{BC\times AH}{2}.
$$

$$
\mathcal B=\frac{3\sqrt{10}}{2}.
$$

La hauteur du tétraèdre relative à la base $ABC$ est la distance du sommet $D$ au plan $(ABC)$. Elle vaut $DE=\frac{3\sqrt{10}}2$ d’après Q2c. Le volume est donc

$$
\mathcal V=\frac13\,\mathcal B\,DE.
$$

$$
\mathcal V=\frac13\times\frac{3\sqrt{10}}2\times\frac{3\sqrt{10}}2.
$$

$$
\boxed{\mathcal V=\frac{15}{2}\ \text{unités de volume}}
$$

## Bilan

- **Probabilités.** Dans un arbre, multipliez le long d’un chemin et additionnez les probabilités de chemins disjoints qui réalisent l’événement. Dans un tirage simultané, comptez d’abord les paires afin de construire le rapport entre issues favorables et issues possibles.
- **Analyse et Python.** Pour justifier un verdict, associez chaque affirmation à son critère. Le signe de la dérivée seconde établit la convexité, l’intégration par parties transforme un produit dans l’intégrale et la condition initiale fixe la constante dans la solution d’une équation différentielle. Pour une boucle courte, un tableau des valeurs successives suffit.
- **Suites.** Une récurrence peut établir simultanément la croissance et l’encadrement. Le théorème de convergence, puis la continuité et l’unicité du zéro sur l’intervalle utile, permettent de déterminer la limite.
- **Géométrie.** Pour justifier une projection orthogonale, vérifiez l’appartenance du pied à la droite ou au plan et la perpendicularité. Pour un volume de tétraèdre, distinguez la hauteur du triangle qui sert de base et la distance du quatrième sommet au plan de cette base.
