# X–ENS–ESPCI PC — Mathématiques 2011 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Pourquoi peut-on élever chacun des coefficients de certaines matrices à n’importe quelle puissance positive sans perdre la positivité de leur forme quadratique ? Le sujet part d’une intégrale classique pour répondre à cette question. La formule limite de la fonction Gamma fournit des matrices exemples. Le produit de Hadamard et les matrices de Gram permettent de les construire. La dernière partie caractérise la divisibilité infinie à partir du logarithme des coefficients, puis applique le critère à des distances dans le plan.

L’épreuve dure quatre heures. Les questions 1 et 2 donnent une entrée par l’analyse, les questions 3 à 8 une entrée indépendante par l’algèbre. Pour aborder la fin, conserver les conclusions de 8b, 11 et 12d sous une forme précise. Les questions 16 et 17 demandent davantage de travail, car elles combinent opérations sur les coefficients et limites de formes quadratiques.

## Première partie — La fonction $\Gamma$

La première formule utile est une représentation de Gamma comme limite de produits finis. Il faut contrôler les intégrales à leurs deux extrémités avant de passer à la limite.

### Question 1a

> [!INDICATION]
> Comparer l’intégrande à une puissance près de zéro. À l’infini, garder une moitié de l’exponentielle pour absorber cette puissance.

#### Solution

Pour $s>0$, l’intégrande est équivalent à $x^{s-1}$ en zéro, où cette puissance est intégrable. À l’infini, $x^{s-1}e^{-x/2}$ est bornée, donc $x^{s-1}e^{-x}=O(e^{-x/2})$. La fonction est continue entre ces deux bornes. **L’intégrale $\Gamma(s)$ converge et est strictement positive.**

### Question 1b

> [!INDICATION]
> Exprimer la valeur à un entier à l’aide de la valeur au précédent. Calculer séparément le terme initial.

#### Solution

On a $\Gamma(1)=1$. Pour $s>0$, une intégration par parties donne $\Gamma(s+1)=s\Gamma(s)$, le terme $x^s e^{-x}$ tendant vers zéro aux deux extrémités. Par récurrence, $\boxed{\Gamma(m)=(m-1)!}$ pour tout entier $m\geq1$.

### Question 1c

> [!INDICATION]
> Localiser le paramètre dans un segment strictement inclus dans son domaine.

> [!INDICATION]
> Pour majorer une puissance de base variable, séparer les bases inférieures et supérieures à 1.

#### Solution

Fixons $0<a<b$. Pour $s\in[a,b]$, on majore l’intégrande par $e^{-x}x^{a-1}$ sur $(0,1]$ et par $e^{-x}x^{b-1}$ sur $[1,+\infty)$. Ces deux majorants sont intégrables par 1a. La continuité en $s$ pour tout $x>0$ et le théorème de continuité sous l’intégrale donnent la continuité sur $[a,b]$, donc **sur $(0,+\infty)$**.

> [!JURY]
> Le rapport de 2011 relève la difficulté de trouver un majorant indépendant du paramètre. Sur $(0,1)$, augmenter l’exposant diminue la puissance. Au-delà de 1, l’ordre s’inverse.

### Question 2a

> [!INDICATION]
> Comparer le graphe de l’exponentielle à sa tangente en zéro. Pour la limite, prendre le logarithme seulement lorsque la base est strictement positive.

#### Solution

Pour $0\leq x\leq m$, l’inégalité $1-x/m\leq e^{-x/m}$ entre réels positifs ou nuls donne $(1-x/m)^m\leq e^{-x}$. Pour $x$ fixé, dès que $m>x$, $m\log(1-x/m)=-x+O(1/m)$. L’exponentiation donne **la limite $e^{-x}$**.

### Question 2b

> [!INDICATION]
> Ramener les bornes à 0 et 1. Choisir ensuite une intégration par parties qui diminue le degré du facteur polynomial.

#### Solution

Posons $I_m(s)=\int_0^1(1-u)^m u^{s-1}\,du$. Pour $m\geq1$, intégrer $u^{s-1}$ et dériver $(1-u)^m$ donne $I_m(s)=mI_{m-1}(s+1)/s$, les termes de bord étant nuls. Comme $I_0(s+m)=1/(s+m)$, la substitution $x=mu$ fournit, pour $m\ge1$,

$$\int_0^m (1-x/m)^m x^{s-1}\,dx=m^sI_m(s)=\frac{m!\,m^s}{s(s+1)\cdots(s+m)}.$$

### Question 2c

> [!INDICATION]
> Choisir un unique intervalle d’intégration pour toute la suite. Comment faire disparaître la partie qui se trouve au-delà de la borne variable ?

#### Solution

Sur $(0,+\infty)$, prolonger l’intégrande de 2b par zéro au-delà de $m$. Il tend simplement vers $e^{-x}x^{s-1}$ et, par 2a, est dominé par cette même fonction intégrable. La convergence dominée et 2b donnent

$$\boxed{\Gamma(s)=\lim_{m\to\infty}\frac{m!\,m^s}{s(s+1)\cdots(s+m)}.}$$

> [!JURY]
> Le rapport de 2011 signale que certains raisonnements oubliaient la borne mobile. Le prolongement par zéro permet d’appliquer la convergence dominée sur un domaine fixé.

## Deuxième partie — Matrices positives et produit de Hadamard

Dans cette partie, la symétrie réelle et le signe des formes quadratiques sont les hypothèses pertinentes. Le signe individuel des coefficients n’intervient pas dans le théorème du produit de Hadamard.

### Question 3

> [!INDICATION]
> Tester les vecteurs de la base canonique. Pour une diagonale strictement positive, compléter un carré.

> [!INDICATION]
> Traiter à part le cas où le coefficient du carré que l’on voulait former s’annule.

#### Solution

La forme quadratique est $q(x,y)=ax^2+2bxy+dy^2$. Si elle est positive, $a=q(1,0)\geq0$ et $d=q(0,1)\geq0$. Si $a>0$, $q(-b/a,1)=d-b^2/a\geq0$. Si $a=0$, $q(x,1)=2bx+d$ ne peut rester positive ou nulle pour tout $x$ que si $b=0$. Dans les deux cas $ad-b^2\geq0$.

Réciproquement, supposons $a,d,ad-b^2\geq0$. Si $a=0$, alors $b=0$ et $q=dy^2\geq0$. Si $a>0$, $q=a(x+by/a)^2+(ad-b^2)y^2/a\geq0$. **Les trois inégalités caractérisent la positivité.**

> [!PIEGE]
> Le déterminant seul ne suffit pas. La matrice $-I_2$ a un déterminant égal à 1 et une forme quadratique strictement négative sur tout vecteur non nul.

### Question 4

> [!INDICATION]
> Écrire le vecteur d’essai dans une base orthonormée qui diagonalise la matrice.

#### Solution

Le théorème spectral donne une base orthonormée de vecteurs propres $u_k$ et des valeurs propres réelles $\mu_k$. Pour $X=\sum_k t_ku_k$, on a $X^\top AX=\sum_k\mu_k t_k^2$. Cette quantité est positive ou nulle pour tout $X$ si et seulement si **tous les $\mu_k$ sont positifs ou nuls**, en prenant notamment $X=u_k$.

### Question 5

> [!INDICATION]
> Déplacer les facteurs portant les indices des coefficients vers les coordonnées du vecteur d’essai.

#### Solution

Avec $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$, on a $B=DAD$. Cette matrice est symétrique et $X^\top BX=(DX)^\top A(DX)\geq0$ pour tout $X$. Ainsi **$B$ est positive**.

### Question 6

> [!INDICATION]
> Développer une norme au carré à l’aide de la bilinéarité du produit scalaire.

#### Solution

La symétrie du produit scalaire entraîne celle de $A$. Par bilinéarité,

$$X^\top AX=\sum_{i,j}x_i x_j\langle u_i,u_j\rangle=\left\|\sum_i x_i u_i\right\|^2\geq0.$$

**Toute matrice de Gram est positive.**

> [!METHODE]
> Dès qu’un coefficient s’écrit comme un produit scalaire entre deux objets indexés, la somme double s’interprète comme le carré d’une norme. Les objets peuvent aussi être des fonctions.

### Question 7

> [!INDICATION]
> Identifier les coefficients qui survivent dans le produit. Tester la forme de la première matrice sur les vecteurs canoniques.

#### Solution

Le produit $A*B$ est diagonal, de coefficient $a_{ii}b_{ii}$ en position $i$. Or $a_{ii}=e_i^\top Ae_i\geq0$, où $e_i$ désigne le $i$-ième vecteur canonique. Tous les $b_{ii}$ étant positifs ou nuls, la forme quadratique $\sum_i a_{ii}b_{ii}x_i^2$ est positive ou nulle. **$A*B$ est positive.**

### Question 8a

> [!INDICATION]
> Décomposer la matrice sur les directions d’une base orthonormée propre.

> [!INDICATION]
> Absorber chaque valeur propre dans le vecteur qui lui correspond.

#### Solution

Avec la base propre orthonormée de 4, $A=\sum_k\mu_k u_k u_k^\top$ puisque les deux membres ont même action sur chaque vecteur de cette base. Comme $\mu_k\geq0$, poser $Y_k=\sqrt{\mu_k}\,u_k$ donne la décomposition demandée,

$$\boxed{A=\sum_k Y_kY_k^\top.}$$

> [!JURY]
> Le rapport de 2011 distingue la décomposition demandée en colonnes de la simple factorisation par une matrice carrée. La décomposition en colonnes permet d’appliquer la question 5 dans la preuve suivante.

### Question 8b

> [!INDICATION]
> Utiliser 8a sur un seul des deux facteurs.

> [!INDICATION]
> Pour une colonne fixée, comparer le produit de Hadamard obtenu à la transformation de la question 5.

#### Solution

Décomposons $B=\sum_k Y_kY_k^\top$ selon 8a. Avec $D_k$ la matrice diagonale ayant les coordonnées de $Y_k$ pour diagonale, $A*(Y_kY_k^\top)=D_kAD_k$. Par 5 chaque terme est positif, donc **$A*B=\sum_k D_kAD_k$ est positive**.

## Troisième partie — Matrices infiniment divisibles

Les exposants sont désormais réels. Une représentation par un produit scalaire fournit des exemples valables pour toute puissance, tandis qu’un passage à la limite étend certains résultats établis sur les rationnels.

### Question 9a

> [!INDICATION]
> Reprendre les trois inégalités de la question 3 en exploitant le signe individuel des coefficients.

#### Solution

Écrivons $A=\left(\begin{smallmatrix}a&b\\b&d\end{smallmatrix}\right)$. Par 3, $ad\geq b^2$. Pour $r>0$, tous les coefficients étant positifs ou nuls, $(ad)^r\geq (b^2)^r$. Le déterminant de $A^{*r}$ et ses deux termes diagonaux sont donc positifs ou nuls. Par 3, **$A$ est infiniment divisible**.

### Question 9b

> [!INDICATION]
> Écrire la forme quadratique en trois variables. Chercher à absorber les termes croisés dans deux carrés.

> [!INDICATION]
> Pour prouver la nécessité de la condition obtenue, annuler les deux carrés simultanément.

#### Solution

Pour $X=(x,y,z)^\top$, la forme de $A^{*r}$ est

$$X^\top A^{*r}X=(x+y)^2+(z+y)^2+(2^r-2)y^2.$$

Si $r\geq1$, elle est positive ou nulle. Si $0<r<1$, prendre $x=z=-1$, $y=1$ donne une valeur strictement négative. Ainsi **$A$ est positive et $A^{*r}$ est positive exactement pour $r\geq1$**.

> [!PIEGE]
> La puissance agit sur les coefficients. Le coefficient central devient $2^r$, alors que ceux qui valent 0 ou 1 gardent leur valeur. Élever les valeurs propres de $A$ à la puissance $r$ décrirait une autre opération.

### Question 10

> [!INDICATION]
> Élever séparément à la puissance demandée les facteurs qui dépendent de la ligne et de la colonne.

#### Solution

Si $r>0$, poser $D_r=\operatorname{diag}(\lambda_i^r)$. Alors $B^{*r}=D_r A^{*r}D_r$, positive par 5. Les coefficients de $B$ sont positifs ou nuls et $B$ est symétrique. **$B$ est infiniment divisible.**

### Question 11

> [!INDICATION]
> Commencer avec un exposant rationnel positif. Que devient le numérateur quand on utilise le produit de Hadamard ?

> [!INDICATION]
> Pour aller des rationnels aux réels, fixer le vecteur sur lequel on teste la positivité et examiner chaque terme de la somme.

#### Solution

Pour des entiers $p,m\geq1$, $A^{*(p/m)}$ est le produit de Hadamard de $p$ copies de $A^{*(1/m)}$, donc est positive par 8b. Fixons $r>0$ et des rationnels positifs $q_k\to r$. Pour tout $a_{ij}>0$, $a_{ij}^{q_k}\to a_{ij}^r$ par continuité, tandis qu’un coefficient nul reste nul. Pour tout $X$, la somme finie $X^\top A^{*q_k}X$ tend ainsi vers $X^\top A^{*r}X$. Sa limite est positive ou nulle. **$A$ est infiniment divisible.**

> [!METHODE]
> La positivité est fermée pour la convergence coefficient par coefficient en dimension finie. Pour le démontrer, fixer un vecteur avant de prendre la limite. Le même raisonnement revient en 13b et 16b.

### Question 12a

> [!INDICATION]
> Calculer le produit de deux exponentielles décroissantes, puis relire la question 6.

#### Solution

Chaque $u_i$ est continue et de carré intégrable, car $\lambda_i>0$. On a $\langle u_i,u_j\rangle=\int_0^\infty e^{-(\lambda_i+\lambda_j)t}\,dt=1/(\lambda_i+\lambda_j)$. **$C$ est leur matrice de Gram**, positive par 6.

### Question 12b

> [!INDICATION]
> Choisir la variable de sorte que l’exposant soit de la forme utilisée pour définir la fonction Gamma.

#### Solution

Pour $r,\alpha>0$, le changement de variable $x=\alpha t$ dans l’intégrale de 1a donne $\Gamma(r)=\alpha^r\int_0^\infty e^{-\alpha t}t^{r-1}\,dt$. Ainsi

$$\boxed{\frac1{\alpha^r}=\frac1{\Gamma(r)}\int_0^\infty e^{-\alpha t}t^{r-1}\,dt.}$$

### Question 12c

> [!INDICATION]
> Avant de vérifier les axiomes, majorer le produit de deux fonctions par leurs carrés.

> [!INDICATION]
> Si une fonction continue ne s’annule pas en un point strictement positif, que dire de son carré sur un petit intervalle autour de ce point ?

#### Solution

Le produit est intégrable avec le poids $t^{r-1}$ puisque $2|uv|\leq u^2+v^2$. L’intégrale définit donc une forme bilinéaire symétrique à valeurs réelles, avec $\langle u,u\rangle_r\geq0$. Si $u$ est non nulle en un point de $(0,\infty)$, la continuité donne un petit intervalle autour de ce point sur lequel $u^2t^{r-1}$ est minorée par une constante strictement positive. Une intégrale nulle impose ainsi $u=0$ sur $(0,\infty)$ puis $u(0)=0$ par continuité. **C’est un produit scalaire sur $H_r$.**

> [!PIEGE]
> Le poids peut tendre vers zéro ou vers l’infini à l’origine. Travailler d’abord sur un intervalle inclus dans $(0,+\infty)$, puis récupérer la valeur en zéro grâce à la continuité.

### Question 12d

> [!INDICATION]
> Conserver les exponentielles de 12a. Changer le produit scalaire de façon à retrouver le poids de 12b.

#### Solution

Par 12b avec $\alpha=2\lambda_i$, $u_i\in H_r$. Avec $\alpha=\lambda_i+\lambda_j$, on obtient $c_{ij}^r=\langle u_i,u_j\rangle_r/\Gamma(r)$. Comme $\Gamma(r)>0$, $C^{*r}$ est un multiple positif d’une matrice de Gram. Ceci vaut pour tout $r>0$, donc **$C$ est infiniment divisible**.

### Question 13a

> [!INDICATION]
> Inscrire au même rang les trois approximations de la question 2c. Compter séparément les puissances de l’indice et les factorielles.

#### Solution

Appliquons 2c aux trois arguments $\lambda_i+\lambda_j+1,\lambda_i+1,\lambda_j+1$. Les limites du dénominateur étant strictement positives, le quotient converge vers $k_{ij}$. Les puissances de $m$ donnent $m^{-1}$, les factorielles donnent $(m!)^{-1}$ et les facteurs des produits vont de $p=1$ à $m+1$. D’où

$$\boxed{k_{ij}=\lim_{m\to\infty}\frac1{m\,m!}\prod_{p=1}^{m+1}\frac{(\lambda_i+p)(\lambda_j+p)}{\lambda_i+\lambda_j+p}.}$$

### Question 13b

> [!INDICATION]
> Décomposer le dénominateur de chaque facteur en la somme de deux paramètres indexés individuellement.

> [!INDICATION]
> Pour faire passer la divisibilité infinie à la limite, fixer d’abord un exposant et un vecteur.

#### Solution

Posons $v_i=\lambda_i+p/2>0$. La matrice de coefficients $1/(v_i+v_j)$ est infiniment divisible par 12d. Par 10, en appliquant les facteurs diagonaux $\lambda_i+p$, la matrice $M_p$ de coefficients $(\lambda_i+p)(\lambda_j+p)/(\lambda_i+\lambda_j+p)$ l’est aussi.

Pour chaque $r>0$, la puissance coefficient par coefficient de l’approximation de 13a est le produit de Hadamard des $M_p^{*r}$ multiplié par $(m\,m!)^{-r}$. Elle est positive par 8b. Ses coefficients convergent vers $k_{ij}^r$ par 13a. En passant à la limite sur la forme quadratique de tout vecteur, comme en 11, on obtient **la divisibilité infinie de $K$**.

> [!METHODE]
> Le même décalage ajouté à tous les dénominateurs peut être partagé également entre l’indice de ligne et l’indice de colonne. Les facteurs du numérateur s’insèrent ensuite par congruence diagonale.

## Quatrième partie — Matrices conditionnellement positives

On teste ici les formes sur le sous-espace des vecteurs dont la somme des coordonnées est nulle. Cela explique le rôle joué par la matrice dont tous les coefficients valent 1.

### Question 14

> [!INDICATION]
> Étudier en zéro la fonction de l’exposant proposée par l’énoncé. Pourquoi s’annule-t-elle précisément sur les vecteurs de somme nulle ?

> [!INDICATION]
> Exprimer le signe de sa dérivée droite à partir du signe de ses valeurs voisines.

#### Solution

Soit $X$ tel que $\sum_i x_i=0$. Avec $c_{ij}=1/(\lambda_i+\lambda_j)$, posons $f(r)=\sum_{i,j}x_ix_j c_{ij}^r$. Par 12d, $f(r)\geq0$ pour $r>0$, tandis que $f(0)=(\sum_i x_i)^2=0$. La dérivée en zéro vaut donc $f'(0)=\lim_{r\downarrow0} f(r)/r\geq0$. Par dérivation de la somme finie, $f'(0)=-\sum_{i,j}x_ix_j\log(\lambda_i+\lambda_j)$. Cela établit **la positivité conditionnelle de $A$**.

> [!METHODE]
> Pour une fonction dérivable, positive à droite d’un zéro, la dérivée droite y est positive ou nulle. Cette observation permet de récupérer un logarithme en dérivant une puissance.

### Question 15

> [!INDICATION]
> Calculer l’action de la matrice de 1 sur un vecteur dont les coordonnées ont une somme nulle.

#### Solution

Supposons (ii) et fixons $X$ tel que $\sum_i x_i=0$. Alors $X^\top JX=(\sum_i x_i)^2=0$. Pour chaque $\varepsilon>0$, (ii) entraîne $0\leq X^\top BX+\varepsilon\|X\|^2$. En faisant tendre $\varepsilon$ vers zéro, on trouve $X^\top BX\geq0$, soit **(i)**.

### Question 16a

> [!INDICATION]
> Adapter la démarche de 14 au logarithme d’un coefficient quelconque strictement positif.

#### Solution

Pour $X$ de somme nulle et $r>0$, $X^\top A^{*r}X\geq0$. Les coefficients sont strictement positifs, donc $\lim_{r\downarrow0}(a_{ij}^r-1)/r=\log a_{ij}$. Comme $X^\top JX=0$, on en déduit

$$\sum_{i,j}x_ix_j\log a_{ij}=\lim_{r\downarrow0}\frac{X^\top(A^{*r}-J)X}{r}\geq0.$$

**Le logarithme pris coefficient par coefficient est conditionnellement positif.**

### Question 16b

> [!INDICATION]
> Développer l’exponentielle de chaque coefficient en série. Quelle matrice représente le terme constant ?

> [!INDICATION]
> Retirer d’abord le décalage identique de tous les coefficients, avant de faire tendre la perturbation diagonale vers zéro.

#### Solution

Fixons $r>0$ et $\varepsilon>0$. L’équivalence admise en 15 fournit $\lambda>0$ tel que $C=B+\varepsilon I_n+\lambda J$ soit positive. Par 8b, les puissances de Hadamard $C^{*k}$ sont positives pour tout entier $k\geq1$, même si certains coefficients de $C$ sont négatifs. Le terme constant $J$ est positif. Ainsi toutes les sommes $J+\sum_{k=1}^N(r^k/k!)C^{*k}$ sont positives. Elles convergent coefficient par coefficient vers $(e^{rc_{ij}})$. Le passage à la limite dans chaque forme quadratique montre que cette matrice est positive.

La multiplication par le scalaire $e^{-r\lambda}>0$ donne la matrice positive $(e^{r(b_{ij}+\varepsilon\delta_{ij})})$, où $\delta_{ij}$ vaut 1 si $i=j$ et 0 sinon. Quand $\varepsilon\downarrow0$, ses coefficients tendent vers $e^{rb_{ij}}$. On conclut de même que **$(e^{rb_{ij}})$ est positive pour tout $r>0$**.

> [!PIEGE]
> Le nombre $\lambda$ fourni par la question 15 peut dépendre de $\varepsilon$. Il faut le retirer à $\varepsilon$ fixé. Faire directement tendre $\varepsilon$ vers zéro dans $C$ ne donnerait aucune limite identifiée.

### Question 17a

> [!INDICATION]
> Développer la distance au carré avec les conjugués complexes. Utiliser la condition sur la somme des coordonnées avant de regrouper les termes mixtes.

#### Solution

Posons $d_{ij}=|z_i-z_j|$. Pour tout vecteur réel $X$ de somme nulle, les termes en $|z_i|^2$ et $|z_j|^2$ s’annulent dans la somme, donc

$$-\sum_{i,j}x_ix_jd_{ij}^2=2\operatorname{Re}\sum_{i,j}x_ix_j z_i\overline{z_j}=2\left|\sum_i x_i z_i\right|^2\geq0.$$

La matrice $(-d_{ij}^2)$ est conditionnellement positive. Par 16b, **$(e^{-d_{ij}^2})$ est infiniment divisible**.

### Question 17b

> [!INDICATION]
> Représenter l’inverse d’un réel positif par une intégrale d’exponentielles.

> [!INDICATION]
> Dans la seconde expression, écrire le quotient comme une différence faisant intervenir la première matrice. Vérifier les deux bornes de l’intégrale.

#### Solution

Pour $t>0$, les coefficients $R_{ij}(t)=1/(t+d_{ij}^2)$ s’écrivent $\int_0^\infty e^{-st}e^{-sd_{ij}^2}\,ds$. Par 17a, pour tout $s>0$ la matrice $(e^{-sd_{ij}^2})$ est positive. Pour tout $X$, on peut intégrer sa forme quadratique pondérée par $e^{-st}$, car la somme est finie et chaque terme est absolument intégrable. On obtient $X^\top R(t)X\geq0$. **$R(t)$ est positive.**

La matrice de coefficients $-d_{ij}^2/(t+d_{ij}^2)$ est $tR(t)-J$. Pour $X$ de somme nulle, sa forme quadratique est $tX^\top R(t)X\geq0$. Chaque intégrale demandée converge absolument, car $t^{-1/2}d_{ij}^2/(t+d_{ij}^2)$ est majoré par $t^{-1/2}$ près de zéro et par $d_{ij}^2t^{-3/2}$ à l’infini. L’intégration de la forme sur les vecteurs de somme nulle contre $t^{-1/2}\,dt$ donne donc **la positivité conditionnelle de la matrice intégrée**.

> [!METHODE]
> Un terme constant dans tous les coefficients est un multiple de $J$. Il disparaît seulement après restriction aux vecteurs dont la somme des coordonnées est nulle.

### Question 17c

> [!INDICATION]
> Pour une distance strictement positive, choisir une substitution qui ramène le dénominateur à un multiple de celui de la dérivée de l’arctangente.

#### Solution

Si $d>0$, poser $t=d^2u^2$ donne

$$\int_0^\infty t^{-1/2}\frac{d^2}{t+d^2}\,dt=2d\int_0^\infty\frac{du}{1+u^2}=\pi d.$$

Pour $d=0$, l’intégrale est nulle. Ainsi 17b donne la positivité conditionnelle de $(-\pi d_{ij})$, puis de $(-d_{ij})$ par division par $\pi$. Par 16b, **$(e^{-|z_i-z_j|})$ est infiniment divisible**.

## Bilan

La première difficulté d’une preuve de positivité est de choisir ce qu’on teste. Une matrice de Gram se reconnaît en exhibant les vecteurs ou les fonctions dont elle contient les produits scalaires. Un produit de Hadamard se traite en décomposant l’un de ses facteurs en matrices de rang au plus un. Une limite se traite en fixant le vecteur d’essai.

Lorsque seuls les vecteurs de somme nulle sont admis, les matrices constantes disparaissent. En dérivant en zéro les puissances des coefficients, on atteint leurs logarithmes. Réciproquement, la série exponentielle et le produit de Hadamard permettent de remonter du logarithme aux puissances. Les questions 17a à 17c articulent ces deux passages autour d’un même exemple, la distance entre deux points du plan.
