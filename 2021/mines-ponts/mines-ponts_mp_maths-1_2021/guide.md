# Mines-Ponts MP — Maths 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4c8d020672efd17feaa47216a3b3c13f4a82146b#diff-6868d36f398862b8fc8b03bb6c9b0d789420ff3efbcac7bfbeb29e5a47a61ec1) |

## Présentation du sujet

Comment une loi discrète, dont chaque masse tend vers zéro, peut-elle faire apparaître une densité non nulle ? Dans cette épreuve de **3 heures, sans calculatrice**, on répond en construisant un histogramme : la largeur d’une cellule est la distance entre deux valeurs successives de la binomiale centrée réduite, et son aire est la probabilité d’une de ces valeurs. Ce sont les **hauteurs**, et non les probabilités ponctuelles, qui tendent vers $\Phi$.

- **Q1–Q4 :** réunir les outils d’analyse : Stirling, parties entières, intégrabilité, développement limité.
- **Q5–Q8 :** repérer une masse maximale et en déterminer un équivalent. Cette partie prépare la domination nécessaire en Q17.
- **Q9–Q18 :** identifier le réseau de la variable centrée réduite, construire les cellules et calculer leur hauteur limite. Le point central du calcul est l’annulation de deux termes linéaires dans un logarithme.
- **Q19–Q20 :** contrôler les queues de la loi pour étendre le résultat des segments aux demi-droites ; en déduire aussi la valeur de l’intégrale gaussienne.
- **Q21 :** transformer la loi limite par changement de variable et examiner la continuité de la densité obtenue.

**Organisation possible :** consacrer 45 minutes aux deux premières parties, 85 minutes à Q9–Q18, 40 minutes aux applications et à la généralisation, et réserver 10 minutes à la relecture. Les préliminaires, la standardisation en Q9 et l’inégalité de Q19 sont abordables indépendamment des calculs les plus longs. Aux questions 12 et 18, il est utile de dessiner deux cellules consécutives au brouillon.

On gardera les notations $\sigma_n=\sqrt{npq}$ et $h_n=1/\sigma_n$. La lettre $\Phi$ désigne ici la **fonction** $t\mapsto e^{-t^2/2}/\sqrt{2\pi}$, et non sa primitive.

## Partie I — Résultats préliminaires

On aura besoin de deux formes de la formule de Stirling : un équivalent pour calculer une limite, puis une identité avec un facteur d’erreur pour décomposer exactement les hauteurs de l’histogramme.

### Q1
> [!INDICATION]
> Traduire la définition d’un équivalent en une information sur le quotient des deux expressions.

#### Solution

La formule de Stirling est
$$n!\underset{n\to\infty}{\sim}\sqrt{2\pi n}\left(\frac ne\right)^n.$$
Le quotient du membre de gauche par celui de droite tend donc vers $1$. Définissons son écart à $1$ :
$$\varepsilon_n=\frac{n!}{\sqrt{2\pi n}(n/e)^n}-1.$$
Cette suite tend vers zéro. Par sa définition même, pour tout entier $n\ge1$,
$$\boxed{n!=\sqrt{2\pi n}\left(\frac ne\right)^n(1+\varepsilon_n).}$$
Notons que $1+\varepsilon_n>0$, ce qui permettra de diviser par ces facteurs.

### Q2
> [!INDICATION]
> Comparer les deux arrondis au réel que l’on arrondit, avant de diviser par la quantité de référence.

#### Solution

Pour un réel $y$, on dispose des encadrements
$$\begin{aligned}
y-1&<\lfloor y\rfloor\le y,\\
y&\le\lceil y\rceil<y+1.
\end{aligned}$$
Prenons $y=\lambda x+\mu$. La différence entre chacun des deux entiers et $\lambda x$ est bornée indépendamment de $x$ : le décalage fixe $\mu$ n’ajoute qu’une constante à l’erreur d’arrondi. Or $\lambda x\to+\infty$ puisque $\lambda>0$. En divisant par $\lambda x$, on obtient
$$\begin{aligned}
\lfloor\lambda x+\mu\rfloor&\sim\lambda x,\\
\lceil\lambda x+\mu\rceil&\sim\lambda x.
\end{aligned}$$

### Q3
> [!INDICATION]
> Sur les deux queues de l’intégrale, chercher une exponentielle intégrable plus grande que la fonction étudiée.

#### Solution

Il n’y a pas de difficulté sur $[-1,1]$, puisque $\Phi$ y est continue. Pour $|t|\ge1$, on a $t^2\ge|t|$, donc
$$0\le\Phi(t)\le\frac1{\sqrt{2\pi}}e^{-|t|/2}.$$
Sur $[1,+\infty[$, le majorant est proportionnel à $e^{-t/2}$, dont l’intégrale converge. Sur $]-\infty,-1]$, on conclut par parité. Par comparaison, **l’intégrale de $\Phi$ sur $\mathbb R$ converge**.

> [!PIEGE]
> L’intégrabilité ne donne pas la valeur de l’intégrale. Utiliser dès maintenant la normalisation d’une densité gaussienne ferait perdre l’un des résultats que le problème cherche à démontrer.

### Q4
> [!INDICATION]
> Appliquer Taylor-Young en zéro ; il suffit de calculer les dérivées utiles en ce point.

#### Solution

La fonction $\zeta$ est de classe $C^2$ sur $]-1,+\infty[$. La dérivation du produit donne
$$\begin{aligned}
\zeta'(x)&=1+\ln(1+x),\\
\zeta''(x)&=\frac1{1+x}.
\end{aligned}$$
En zéro, la fonction vaut $0$, et ses dérivées première et seconde valent $1$. D’où
$$\boxed{\zeta(x)=x+\frac{x^2}{2}+o(x^2)\qquad(x\to0).}$$
Le terme d’ordre deux sera essentiel : dans l’exposant étudié en Q16, les contributions d’ordre un se compenseront.

## Partie II — Étude asymptotique d’une suite

On cherche d’abord **où** la masse binomiale est maximale, puis **combien** elle vaut. Pour la localisation, le quotient de deux masses consécutives est plus simple que leur différence ; pour la valeur, on utilisera Stirling.

### Q5
> [!INDICATION]
> Fixer $n$ et comparer les probabilités de deux valeurs successives de $X_n$.

> [!INDICATION]
> Repérer de quel côté d’un seuil le quotient est supérieur à $1$. Conserver le cas d’égalité.

#### Solution

Pour $0\le k\le n$, écrivons $u_k=\binom nk p^kq^{n-k}$. Comme $p$ et $q$ sont strictement positifs, on peut former, pour $k<n$,
$$\frac{u_{k+1}}{u_k}=\frac{(n-k)p}{(k+1)q}.$$
Comparer le quotient à $1$ revient à comparer $(n-k)p$ et $(k+1)q$. Après regroupement des termes en $k$ et utilisation de $p+q=1$, on trouve
$$u_{k+1}\ge u_k\quad\Longleftrightarrow\quad k\le np-q.$$

Le seuil $np-q$ est strictement compris entre $-1$ et $n$. Son plafond $x_n$ est donc un indice admissible. Si $k<x_n$, alors $k<np-q$ et la masse augmente strictement en passant de $k$ à $k+1$. Si $k\ge x_n$, elle ne peut plus augmenter. Ainsi
$$\boxed{P(X_n=x_n)=\max_{0\le k\le n}P(X_n=k).}$$

> [!PIEGE]
> Le maximum n’est pas nécessairement atteint en un unique indice. Si $np-q$ est entier, le quotient vaut exactement $1$ en $k=x_n$, et $x_n+1$ est un second mode.

### Q6
> [!INDICATION]
> Encadrer le décalage entre $x_n$ et $np$. En déduire aussi un équivalent de l’effectif complémentaire $n-x_n$.

> [!INDICATION]
> Dans le coefficient binomial, traiter séparément le quotient des racines carrées et le quotient des puissances de la formule de Stirling.

#### Solution

La définition du plafond donne $np-q\le x_n<np-q+1$. Posons $d_n=x_n-np$. Puisque $1-q=p$,
$$-q\le d_n<p.$$
Ainsi $x_n=np+O(1)$, tandis que $n-x_n=nq+O(1)$. Comme $p,q>0$, les deux indices tendent vers $+\infty$, avec $x_n\sim np$ et $n-x_n\sim nq$.

On peut donc appliquer Stirling non seulement à $n!$, mais aussi aux deux factorielles au dénominateur. Écrivons $k=x_n$ et introduisons le quotient
$$R_n(k)=\frac{n^n p^k q^{n-k}}{k^k(n-k)^{n-k}}.$$
Dans la formule de Stirling, les exponentielles de base $e$ se simplifient car $n=k+(n-k)$. Les puissances restantes donnent $R_n(k)$ lorsqu’on tient compte de $p^kq^{n-k}$. Les racines carrées donnent le préfacteur :
$$p_n\sim\frac{1}{\sqrt{2\pi}}\sqrt{\frac{n}{k(n-k)}}\,R_n(k).$$
En multipliant par $\sigma_n$, la racine devient $\sqrt{n^2pq/(k(n-k))}$, qui tend vers $1$. D’où
$$\boxed{\sqrt{npq}\,p_n\sim\frac{n^np^{x_n}q^{n-x_n}}{\sqrt{2\pi}\,x_n^{x_n}(n-x_n)^{n-x_n}}.}$$

> [!PIEGE]
> Dans le préfacteur, on peut utiliser $x_n\sim np$. Dans une puissance d’exposant $x_n$ qui tend vers l’infini, remplacer la base par un équivalent n’est en général pas licite.

### Q7
> [!INDICATION]
> Vérifier que les deux effectifs sont strictement positifs, puis passer le quotient de puissances au logarithme.

> [!INDICATION]
> Écrire chaque effectif comme sa valeur centrale multipliée par un facteur de la forme $1+u$.

#### Solution

L’hypothèse sur $n$ donne $np>q$ et $nq>p$. Ainsi $x_n\ge np-q>0$ et $x_n<np+p<n$. Les logarithmes des deux effectifs existent.

Pour $k=x_n$, le facteur $n^n$ se partage en $n^k n^{n-k}$. On en déduit
$$\ln R_n(k)=-k\ln\left(\frac{k}{np}\right)-(n-k)\ln\left(\frac{n-k}{nq}\right).$$
Or, avec $u=(k-np)/(np)$ et $v=(np-k)/(nq)$, les arguments des logarithmes sont respectivement $1+u$ et $1+v$. Mieux, leurs coefficients sont $k=np(1+u)$ et $n-k=nq(1+v)$. On reconnaît donc dans chaque produit la fonction $\zeta$. En revenant à l’exponentielle :
$$\boxed{R_n(x_n)=\exp\left[-np\,\zeta\left(\frac{x_n-np}{np}\right)-nq\,\zeta\left(\frac{np-x_n}{nq}\right)\right].}$$

### Q8
> [!INDICATION]
> Utiliser la précision de l’arrondi obtenue en Q6 pour estimer les arguments de $\zeta$.

> [!INDICATION]
> Avant de majorer l’exposant, regrouper les termes linéaires de son développement.

#### Solution

Reprenons $u=d_n/(np)$ et $v=-d_n/(nq)$. Le numérateur $d_n$ est borné : les deux arguments sont donc en $O(1/n)$. La formule de Q4 implique $\zeta(s)=s+O(s^2)$. Dans la somme pondérée, la partie linéaire est nulle, car
$$np\,u+nq\,v=d_n-d_n=0.$$
Les erreurs quadratiques, même après multiplication par $np$ ou $nq$, sont en $O(1/n)$. Ainsi $\ln R_n(x_n)\to0$, puis $R_n(x_n)\to1$. La question 6 donne
$$\boxed{\sqrt{npq}\,p_n\longrightarrow\frac1{\sqrt{2\pi}}.}$$

Deux conséquences distinctes serviront ensuite. D’une part, $p_n\to0$ : un point isolé porte une masse asymptotiquement nulle. D’autre part, la suite convergente $(\sigma_n p_n)$ est bornée : il existe une constante $M$ telle que $\sigma_n p_n\le M$ pour **tout** $n$.

## Partie III — Convergence en loi

On passe du mode à une abscisse réduite $t$ quelconque. À la différence de Q8, le décalage $k-np$ pourra être de l’ordre de $\sqrt n$ : l’ordre deux dans le logarithme donnera alors une contribution non négligeable.

### Q9
> [!INDICATION]
> Revenir à un événement portant sur $X_n$, puis appliquer les règles de transformation de l’espérance et de la variance.

#### Solution

La transformation $x\mapsto (x-np)/\sigma_n$ est strictement croissante. Chaque entier $k$ du support de $X_n$ est donc envoyé sur une valeur distincte $\tau_{n,k}$ et l’événement $Y_n=\tau_{n,k}$ est exactement l’événement $X_n=k$. La loi est donnée par
$$\boxed{P(Y_n=\tau_{n,k})=\binom nk p^k q^{n-k}\qquad(k\in\{0,\ldots,n\}),}$$
avec masse nulle en dehors de ces points.

Rappelons que pour la loi $\mathcal B(n,p)$ l’espérance vaut $np$ et la variance $npq$. Il s’ensuit que
$$\begin{aligned}
\mathbb E(Y_n)&=\frac{\mathbb E(X_n)-np}{\sigma_n}=0,\\
\operatorname{Var}(Y_n)&=\frac{\operatorname{Var}(X_n)}{\sigma_n^2}=1.
\end{aligned}$$
La variable $Y_n$ est donc **centrée réduite**, sans être pour autant de loi normale : pour tout $n$ fixé, sa loi reste discrète.

### Q10
> [!INDICATION]
> Distinguer l’étendue du support et l’espacement de deux valeurs successives.

#### Solution

Le support a pour extrémités $\tau_{n,0}=-np/\sigma_n$ et $\tau_{n,n}=nq/\sigma_n$. Leurs limites se lisent sur les formes simplifiées :
$$\begin{aligned}
-\sqrt{np/q}&\longrightarrow-\infty,\\
\sqrt{nq/p}&\longrightarrow+\infty.
\end{aligned}$$
Ainsi, à partir d’un premier rang, la première extrémité est à gauche de $a$ et la seconde à droite de $b$. Quant à l’espacement, il vaut $h_n=1/\sqrt{npq}$ et tend vers zéro. Comme $b-a$ est strictement positif, $h_n\le b-a$ à partir d’un autre rang. Le maximum des deux rangs fournit **un même $N$ pour les deux conditions**.

### Q11
> [!INDICATION]
> Résoudre l’égalité $k_n(t)=k$ par rapport à $t$, en gardant les inégalités strictes ou larges du bon côté.

#### Solution

Le plancher de $np+\sigma_n t$ vaut $k$ si et seulement si
$$k\le np+\sigma_n t<k+1.$$
La division par $\sigma_n>0$ après soustraction de $np$ transforme cet encadrement en
$$\tau_{n,k}\le t<\tau_{n,k+1}.$$
Sur cette cellule fermée à gauche et ouverte à droite, $e_n$ est constant, égal à l’abscisse gauche $\tau_{n,k}$. Les valeurs des paliers augmentent de $h_n$ à chaque saut ; sur tout segment il n’y a qu’un nombre fini de sauts. C’est bien une fonction en escalier croissante, et
$$\boxed{0\le t-e_n(t)<h_n.}$$
Pour chaque réel $t$, le membre de droite tend vers zéro : la limite simple est **l’identité $e(t)=t$**. La borne étant indépendante de $t$, la convergence est même uniforme sur la droite.

### Q12
> [!INDICATION]
> Localiser $a$ et $b$ dans leurs cellules. À quelle distance de chaque borne se trouve l’extrémité d’intégration du sujet ?

> [!INDICATION]
> Calculer l’aire sous $f_n$ sur une cellule entière, puis regarder quelles cellules sont comptées.

#### Solution

Écrivons $L_n=\tau_{n,k_n(a)}$ pour le bord gauche de la cellule de $a$, et $U_n=\tau_{n,k_n(b)+1}$ pour le bord droit de celle de $b$. Par Q11, $L_n=e_n(a)$ et $U_n=e_n(b)+h_n$. Le segment $[L_n,U_n]$ contient $[a,b]$. De chaque côté, la longueur ajoutée est au plus $h_n$. Puisque $\Phi$ est majorée par $1/\sqrt{2\pi}$, il vient
$$0\le\int_{L_n}^{U_n}\Phi(t)\,dt-\int_a^b\Phi(t)\,dt\le\frac{2h_n}{\sqrt{2\pi}}.$$
Ainsi l’intégrale à bornes mobiles tend bien vers celle à bornes fixes.

Sur $[\tau_{n,k},\tau_{n,k+1}[$, on a $e_n(t)=\tau_{n,k}$. L’aire du rectangle correspondant est donc
$$h_n\,\sigma_n P(Y_n=\tau_{n,k})=P(Y_n=\tau_{n,k}).$$
Le produit hauteur fois largeur redonne exactement une masse. Un indice $k$ extérieur à $\{0,\ldots,n\}$ ne cause aucune difficulté : le rectangle est de hauteur nulle. En sommant les aires, et puisque la valeur de la fonction à l’extrémité droite ne change pas l’intégrale,
$$\begin{aligned}
\int_{L_n}^{U_n} f_n(t)\,dt
&=\sum_{k=k_n(a)}^{k_n(b)}P(Y_n=\tau_{n,k})\\
&=P\bigl(e_n(a)\le Y_n\le e_n(b)\bigr).
\end{aligned}$$

> [!PIEGE]
> Le $+1$ de la borne supérieure porte sur **l’indice** $k_n(b)$. Il ajoute une dernière cellule entière pour que la masse au point $e_n(b)$ soit comptée.

### Q13
> [!INDICATION]
> À l’extrémité gauche d’une cellule, identifier exactement l’indice du plancher. Employer ensuite la formule avec erreur relative de Q1.

#### Solution

En $t=\tau_{n,k}$, le réel $np+\sigma_n t$ vaut l’entier $k$. Son plancher vaut donc $k$, et la hauteur à calculer est
$$f_n(\tau_{n,k})=\sigma_n\frac{n!}{k!(n-k)!}p^kq^{n-k}.$$
L’hypothèse $1\le k\le n-1$ assure que les trois indices des factorielles sont au moins égaux à $1$. En appliquant Q1, les facteurs se regroupent comme suit :

- Les racines carrées, multipliées par $\sigma_n$, donnent $\sqrt{pqn^2/(k(n-k))}/\sqrt{2\pi}$.
- Les puissances de $e$ se compensent ; les autres puissances donnent $R_n(k)$.
- Chaque écriture exacte d’une factorielle apporte son propre facteur d’erreur, au numérateur ou au dénominateur.

En divisant le numérateur et le dénominateur de $R_n(k)$ par $n^n$, on trouve la forme demandée :
$$\boxed{f_n(\tau_{n,k})=\frac1{\sqrt{2\pi}}\sqrt{\frac{pqn^2}{k(n-k)}}\,\frac{p^kq^{n-k}}{(k/n)^k((n-k)/n)^{n-k}}\,\frac{1+\varepsilon_n}{(1+\varepsilon_k)(1+\varepsilon_{n-k})}.}$$

### Q14
> [!INDICATION]
> Comparer $k_n(t)$ à $n$ en divisant la définition du plancher par $n$. Garder $t$ fixé.

#### Solution

Il existe un réel $\theta_n\in[0,1[$, dépendant de $t$, tel que
$$k_n(t)=np+\sigma_n t-\theta_n.$$
Pour $t$ fixé, le deuxième terme est en $O(\sqrt n)$ et le troisième est borné. En posant $k=k_n(t)$, il vient donc $k/n\to p$. Par soustraction à $1$, on obtient $(n-k)/n\to q$. En particulier $k$ et $n-k$ tendent tous les deux vers $+\infty$ ; les facteurs à étudier sont définis pour $n$ assez grand.

Le produit $(k/n)((n-k)/n)$ tend vers $pq>0$. D’où, par continuité de la racine,
$$\sqrt{\frac{pqn^2}{k(n-k)}}\longrightarrow1.$$
D’autre part, les trois erreurs de Q13 tendent vers zéro, y compris celles d’indice variable puisque leurs indices divergent. Le dénominateur du quotient d’erreurs tend vers $1$, et
$$\frac{1+\varepsilon_n}{(1+\varepsilon_k)(1+\varepsilon_{n-k})}\longrightarrow1.$$

### Q15
> [!INDICATION]
> Reprendre le logarithme de Q7, cette fois pour un indice $k$ quelconque. Exprimer les écarts relatifs des deux effectifs au moyen de $\tau_{n,k}$.

#### Solution

Écrivons $s=\tau_{n,k}$. L’écart absolu $k-np$ vaut $\sigma_n s$. Pour utiliser $\zeta$, il faut deux écarts **relatifs**, qui n’ont ni le même dénominateur ni le même signe :
$$\begin{aligned}
u=\frac{k-np}{np}&=\sqrt{\frac{q}{np}}\,s,\\
v=\frac{(n-k)-nq}{nq}&=-\sqrt{\frac{p}{nq}}\,s.
\end{aligned}$$
L’hypothèse sur le maximum des deux coefficients assure $|u|<1$ et $|v|<1$. Ainsi $1+u$ et $1+v$ sont strictement positifs, et l’on peut écrire
$$\begin{aligned}
\ln R_n(k)&=-k\ln(1+u)-(n-k)\ln(1+v)\\
&=-np(1+u)\ln(1+u)-nq(1+v)\ln(1+v).
\end{aligned}$$
On obtient l’identité exacte
$$\boxed{\frac{p^kq^{n-k}}{(k/n)^k((n-k)/n)^{n-k}}=\exp\left[-np\,\zeta\left(\sqrt{\frac{q}{np}}\,s\right)-nq\,\zeta\left(-\sqrt{\frac{p}{nq}}\,s\right)\right].}$$

### Q16
> [!INDICATION]
> Pour $k=k_n(t)$, l’abscisse réduite de Q15 a déjà été étudiée en Q11. En déduire l’ordre des arguments de $\zeta$.

> [!INDICATION]
> Séparer les termes linéaires, les termes quadratiques et les restes. Pour les restes, tenir compte des facteurs $np$ et $nq$ avant de passer à la limite.

#### Solution

Fixons $t$ et posons $s_n=e_n(t)$. D’après Q11, $s_n\to t$, donc $(s_n)$ est bornée. Pour $k=k_n(t)$, les deux écarts relatifs de Q15 sont
$$\begin{aligned}
u_n&=\sqrt{\frac{q}{np}}\,s_n,\\
v_n&=-\sqrt{\frac{p}{nq}}\,s_n.
\end{aligned}$$
Tous deux tendent vers zéro. Pour $n$ assez grand, $k$ est intérieur au support par Q14 et la condition de Q15 est satisfaite.

Écrivons le développement de Q4 sous la forme $\zeta(w)=w+w^2/2+w^2\eta(w)$, où $\eta(w)\to0$ en zéro et où l’on peut poser $\eta(0)=0$. Calculons les contributions à $np\,\zeta(u_n)+nq\,\zeta(v_n)$ :

- **Ordre un.** Les deux termes se compensent exactement : $np\,u_n=k-np$ et $nq\,v_n=np-k$.
- **Ordre deux.** On a $np\,u_n^2=q s_n^2$ et $nq\,v_n^2=p s_n^2$. Leur demi-somme vaut $s_n^2/2$.
- **Reste.** Il vaut $s_n^2\bigl(q\eta(u_n)+p\eta(v_n)\bigr)$ et tend vers zéro, car $s_n$ est borné.

Le signe moins de Q15 donne finalement
$$\ln R_n(k_n(t))=-\frac{s_n^2}{2}+o(1).$$
L’exponentielle est continue, d’où
$$\boxed{\frac{p^{k_n(t)}q^{n-k_n(t)}}{(k_n(t)/n)^{k_n(t)}((n-k_n(t))/n)^{n-k_n(t)}}\longrightarrow e^{-t^2/2}.}$$

> [!METHODE]
> Quand deux termes dominants s’annulent, un équivalent de chacun ne suffit pas à déterminer leur somme. Le développement limité commun donne ici à la fois le premier terme qui subsiste et un contrôle de l’erreur, valable aussi pour $t=0$.

### Q17
> [!INDICATION]
> Reconstituer la hauteur d’une cellule à partir des trois facteurs de Q13.

> [!INDICATION]
> Pour intégrer la limite, rechercher dans la deuxième partie un majorant de toutes les hauteurs, indépendant de l’indice de cellule et de $n$.

#### Solution

Soit $t\in[a,b]$. Par constance sur la cellule de $t$, on a $f_n(t)=f_n(\tau_{n,k_n(t)})$. Pour $n$ assez grand, Q13 donne une décomposition de cette hauteur : le facteur en racine et le quotient d’erreurs tendent vers $1$ par Q14, tandis que le quotient des puissances tend vers $e^{-t^2/2}$ par Q16. Il reste donc
$$\boxed{f_n(t)\longrightarrow\frac1{\sqrt{2\pi}}e^{-t^2/2}=\Phi(t).}$$

Pour passer aux intégrales, la seule convergence simple ne suffit pas. Or toute hauteur est $\sigma_n$ fois une masse de $Y_n$ ; cette masse vaut soit zéro, soit une masse binomiale, qui est inférieure ou égale à $p_n$ par Q5. Avec la constante de Q8, on a donc
$$0\le f_n(t)\le M\qquad(n\ge1,\ t\in\mathbb R).$$
Sur le segment $[a,b]$, ce majorant constant est intégrable. Les fonctions $f_n$ sont en escalier sur ce segment et leur limite est continue. Le théorème de convergence dominée donne
$$\boxed{\int_a^b f_n(t)\,dt\longrightarrow\int_a^b\Phi(t)\,dt.}$$

> [!PIEGE]
> La même constante $M$ ne serait pas un majorant intégrable sur $\mathbb R$. Le passage aux demi-droites demandera un contrôle supplémentaire des queues.

### Q18
> [!INDICATION]
> Distinguer deux opérations : déplacer les bornes d’une intégrale de hauteurs, puis déplacer les bornes d’un événement sur le réseau.

> [!INDICATION]
> À droite et à gauche, vérifier séparément quelles valeurs possibles de $Y_n$ sont affectées par l’arrondi.

#### Solution

Reprenons l’intervalle $[L_n,U_n]$ de Q12. Pour passer de $[a,b]$ à cet intervalle, on ajoute deux morceaux de longueur totale au plus $2h_n$. D’après Q17, leur contribution à l’intégrale de $f_n$ est au plus $2Mh_n$, qui tend vers zéro. La limite de l’intégrale est donc la même sur les deux intervalles. En utilisant l’égalité exacte entre aire et probabilité de Q12, on trouve
$$P\bigl(e_n(a)\le Y_n\le e_n(b)\bigr)\longrightarrow\int_a^b\Phi(t)\,dt.$$

Considérons ensuite l’événement avec les bornes $a,b$ :

- À droite, $e_n(b)$ est le dernier point du réseau qui ne dépasse pas $b$. Imposer $Y_n\le b$ ou $Y_n\le e_n(b)$ revient au même.
- À gauche, si $a=e_n(a)$, il n’y a pas de changement. Sinon, remplacer $Y_n\ge e_n(a)$ par $Y_n\ge a$ peut exclure le point $e_n(a)$, mais aucun autre point du réseau.

La différence entre la probabilité arrondie et la probabilité cherchée appartient donc à $[0,p_n]$. Puisque $p_n\to0$ d’après Q8,
$$\boxed{P(a\le Y_n\le b)\longrightarrow\int_a^b\Phi(t)\,dt.}$$

## Partie IV — Applications

La convergence précédente s’applique à tout segment **fixé**. Pour traiter une borne infinie, on tronque d’abord à distance $T$, puis on majore ce que la troncature fait perdre.

### Q19
> [!INDICATION]
> Quel contrôle de la probabilité d’un grand écart peut-on obtenir en ne connaissant que l’espérance et la variance ?

#### Solution

**Rappel de cours :** si $U$ est de variance finie, l’inégalité de Bienaymé-Tchebychev majore $P(|U-\mathbb E(U)|\ge T)$ par $\operatorname{Var}(U)/T^2$ pour $T>0$.

Ici $Y_n$ est centrée réduite d’après Q9. La probabilité de l’extérieur de $[-T,T]$ est donc au plus $1/T^2$, et
$$1-\frac{1}{T^2}\le P(-T\le Y_n\le T)\le1.$$
Pour chaque $T>0$ fixé, Q18 permet de faire tendre $n$ vers l’infini :
$$\boxed{1-\frac{1}{T^2}\le\int_{-T}^T\Phi(t)\,dt\le1.}$$
Il reste à faire tendre $T$ vers $+\infty$. La convergence de l’intégrale impropre est déjà établie en Q3. L’encadrement impose sa valeur :
$$\boxed{\int_{-\infty}^{+\infty}\Phi(t)\,dt=1.}$$

> [!METHODE]
> La borne supérieure provient des probabilités et non d’un calcul d’intégrale. Elle est aussi nécessaire que la borne inférieure pour établir la normalisation.

### Q20
> [!INDICATION]
> Approcher chaque demi-droite par un segment et chercher une erreur de troncature valable simultanément pour toutes les lois de la suite.

#### Solution

Choisissons $T>\max\{|a|,|b|\}$. Pour la première demi-droite, la seule partie manquante dans $[-T,b]$ se trouve strictement à gauche de $-T$. Ainsi
$$0\le P(Y_n\le b)-P(-T\le Y_n\le b)\le\frac1{T^2}.$$
Soit $\varepsilon>0$. Choisissons $T$ tel que $T^{-2}<\varepsilon/3$ et que les intégrales de $\Phi$ sur les deux demi-droites extérieures à $[-T,T]$ soient chacune inférieures à $\varepsilon/3$. Ce choix est possible par Q3.

Pour ce $T$ fixé, Q18 assure que l’écart entre $P(-T\le Y_n\le b)$ et $\int_{-T}^b\Phi(t)\,dt$ est inférieur à $\varepsilon/3$ en valeur absolue dès que $n$ est assez grand. En ajoutant l’erreur de troncature de la probabilité et celle de l’intégrale, on obtient un écart total inférieur à $\varepsilon$. Ainsi,
$$\boxed{P(Y_n\le b)\longrightarrow\int_{-\infty}^b\Phi(t)\,dt.}$$

Pour $[a,+\infty[$, on tronque à droite. Cette fois, la différence entre $P(Y_n\ge a)$ et $P(a\le Y_n\le T)$ est $P(Y_n>T)$, encore majorée par $T^{-2}$. Le même raisonnement avec le segment $[a,T]$ et la queue d’intégrale sur $[T,+\infty[$ donne
$$\boxed{P(Y_n\ge a)\longrightarrow\int_a^{+\infty}\Phi(t)\,dt.}$$

> [!PIEGE]
> Prendre d’emblée une borne $T_n$ dépendant de $n$ dans Q18 ne serait pas justifié. C’est l’erreur de troncature indépendante de $n$ qui autorise les deux passages à la limite successifs.

## Partie V — Généralisation

On veut connaître les probabilités d’intervalles de $Z_n=\varphi(Y_n)$. Deux opérations sont à distinguer : prendre la préimage d’un intervalle pour revenir à $Y_n$, puis changer de variable dans l’intégrale limite.

### Q21
> [!INDICATION]
> Déduire le sens de variation de $\varphi$ des hypothèses sur sa dérivée. Examiner l’ordre des bornes de l’intervalle réciproque.

> [!INDICATION]
> Pour l’unicité, demander ce que déterminent les intégrales d’une fonction continue sur tous les segments.

> [!INDICATION]
> Si l’image est un intervalle propre, raisonner séparément dans l’image, à l’extérieur et aux extrémités finies. Pour tester le raccordement, envisager une primitive bornée de $\Phi$.

#### Solution

**1. Inversion de la transformation.** Comme $\varphi'$ est continue et ne s’annule pas, le théorème des valeurs intermédiaires montre qu’elle garde un signe constant sur $\mathbb R$. Ainsi $\varphi$ est strictement monotone. Son image $I$ est l’intervalle ouvert compris entre ses limites aux deux infinis, prises dans l’ordre croissant. La dérivée ne s’annulant pas, la fonction réciproque $g:I\to\mathbb R$ est de classe $C^1$, avec
$$g'(t)=\frac{1}{\varphi'(g(t))}.$$

**2. Cas où $I=\mathbb R$.** Prenons d’abord $\alpha<\beta$ finies. Si $\varphi$ est croissante, $\alpha\le Z_n\le\beta$ équivaut à $g(\alpha)\le Y_n\le g(\beta)$. Si elle est décroissante, les deux bornes réciproques sont interverties. Dans les deux cas, en notant $u$ la plus petite et $v$ la plus grande des deux, Q18 donne
$$P(\alpha\le Z_n\le\beta)\longrightarrow\int_u^v\Phi(x)\,dx.$$
Changeons de variable par $x=g(t)$. Dans le cas décroissant, le renversement des bornes compense le signe négatif de $g'$. On a donc
$$\int_u^v\Phi(x)\,dx=\int_\alpha^\beta\Phi(g(t))\,|g'(t)|\,dt.$$
La fonction cherchée est ainsi
$$\boxed{\Psi(t)=\frac{\Phi(g(t))}{|\varphi'(g(t))|}.}$$
Elle est continue puisque son dénominateur est continu et ne s’annule pas.

Si une seule borne est infinie, la préimage est une demi-droite ; on utilise alors Q20 et le même changement de variable, en passant à la limite à l’extrémité impropre. Pour la droite entière, l’intégrale vaut $1$ par Q19 et changement de variable. Enfin, si $\alpha=\beta$ est finie, la préimage est un singleton et sa probabilité est au plus $p_n$, qui tend vers zéro. Les singletons $\{-\infty\}$ et $\{+\infty\}$ ne portent aucune masse. Tous les cas annoncés sont ainsi couverts.

**3. Unicité.** Si une autre fonction continue représente les mêmes limites, sa différence avec $\Psi$ a une intégrale nulle sur tout segment. Une primitive de cette différence est alors constante. En dérivant, on obtient une différence identiquement nulle.

**4. Cas d’une image propre.** Sur $I$, le calcul précédent impose toujours la densité $\Psi_I(t)=\Phi(g(t))|g'(t)|$. Hors de $I$, les variables $Z_n$ ne prennent aucune valeur. On prolonge donc $\Psi_I$ par zéro ; pour tout intervalle de bornes $\alpha\le\beta$, la formule de limite devient
$$P(\alpha\le Z_n\le\beta)\longrightarrow\int_{[\alpha,\beta]\cap I}\Psi_I(t)\,dt.$$
En effet, si l’intersection est vide la probabilité est nulle ; sinon, la préimage par $\varphi$ est un segment, un singleton, une demi-droite ou la droite entière, cas déjà traités. Lorsqu’on atteint un bord de $I$ par l’intérieur, l’intégrale est comprise au sens impropre : après changement de variable, c’est une intégrale de $\Phi$.

La continuité sur **toute** la droite n’est cependant plus automatique. Une fonction continue représentant les limites est imposée sur $I$ par unicité, et elle doit être nulle sur chaque intervalle ouvert extérieur à $\overline I$ par le même argument d’intégrales nulles. Le raccordement est donc possible **si et seulement si $\Psi_I$ tend vers zéro en chaque extrémité finie de $I$**. Dans ce cas, le prolongement par zéro est continu et unique.

Pour voir que la restriction est réelle, prenons
$$\varphi(x)=\int_{-\infty}^x\Phi(s)\,ds.$$
Cette fonction a pour dérivée $\Phi>0$ et pour image $]0,1[$ d’après Q19. Le quotient définissant $\Psi_I$ vaut identiquement $1$ sur cet intervalle. Une densité continue sur $\mathbb R$ ne peut pas y valoir $1$ tout en valant $0$ sur $]-\infty,0[$ : **la formule de limite subsiste, mais pas l’existence générale d’une densité continue sur $\mathbb R$**.

## Bilan

Trois contrôles expliquent la preuve :

- **Contrôle du calcul local :** passer au logarithme avant de développer des puissances dont l’exposant dépend de $n$. Au mode, le décalage est borné ; à une abscisse réduite fixée, il est en $O(\sqrt n)$, et le terme quadratique subsiste.
- **Contrôle de la sommation :** représenter une masse par l’aire d’un rectangle. Le majorant obtenu au mode permet d’intégrer sur un segment, tandis que la petitesse d’une masse isolée règle la question des bornes arrondies.
- **Contrôle à l’infini :** la variance commune des $Y_n$ permet de tronquer uniformément les demi-droites. Un simple changement de variable transporte ensuite le résultat par une fonction strictement monotone, à condition de respecter le sens de variation et les bords de son image.

Pour refaire le sujet sans aide, les trois étapes à savoir reconstruire sont le quotient de Q5, la compensation des termes en Q16 et la distinction entre aire et probabilité aux bords en Q18.
