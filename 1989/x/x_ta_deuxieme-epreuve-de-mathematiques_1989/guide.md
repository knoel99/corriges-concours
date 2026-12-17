# X TA — Deuxième épreuve de mathématiques 1989 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures relie les séries de Fourier aux équations différentielles du second ordre. Les 25 sous-questions suivent l’ordre du sujet et le repère imprimé figure au début de chaque solution. Cherchez d’abord chaque question, servez-vous d’une indication si vous bloquez, puis reprenez le calcul avant d’ouvrir la solution.

- **Partie I, Q1 à Q6.** La parité, les raccords périodiques et une intégration par parties suffisent à construire les graphes et les coefficients. Repérez dès cette partie les deux différences de régularité et de décroissance entre les coefficients.
- **Partie II, Q7 à Q18.** Les majorations de séries de fonctions mènent à l’équation différentielle. Le point délicat est le saut de $\psi$ en $\pi$. Une primitive périodique permet de revenir à un second membre continu.
- **Partie III, Q19 à Q25.** Les questions d’équations différentielles se traitent par la méthode de la solution particulière et de l’équation homogène. Les dernières questions demandent surtout de savoir quelle dérivée prendre et de vérifier les indices de départ.

Comme repère de temps, on peut consacrer environ 45 minutes à la partie I, 1 h 35 à la partie II et 1 h 20 à la partie III. Il reste une vingtaine de minutes pour vérifier les facteurs de Fourier, les signes et les limites.

**Rappel de cours — Normalisation de Fourier.** Pour une fonction de période $2\pi$, le terme constant est la moyenne sur une période. La norme au carré de $\cos(nt)$ ou de $\sin(nt)$ sur $[0,\pi]$ vaut $\pi/2$ pour $n\geq1$. Pour une fonction paire, on projette sur les cosinus, et pour une fonction impaire, sur les sinus. Sur le demi-intervalle, ces projections donnent le facteur $2/\pi$.

## Partie I — Développements en séries de Fourier

Les deux fonctions sont affines sur les intervalles usuels d’une période. Les difficultés se concentrent aux raccords, où une fonction peut rester continue tout en perdant sa dérivabilité, ou présenter un saut.

**Rappel de cours — Théorème de Dirichlet.** Pour une fonction périodique de classe $\mathcal C^1$ par morceaux, la série de Fourier converge en chaque point vers la demi-somme des limites latérales. À un point de continuité, cette demi-somme est la valeur de la fonction. On lit ces limites sur le prolongement périodique, même aux extrémités de l’intervalle choisi.

### Q1

> [!INDICATION]
> Construisez d’abord le graphe sur $[0,\pi]$, puis utilisez la parité et la périodicité.

> [!INDICATION]
> Comparez les deux pentes latérales après chaque raccord, y compris à la jonction de deux périodes.

#### Solution

**I-1 a) — Graphe et régularité de $\varphi$.**

La parité donne, sur $[-\pi,\pi]$,

$$
\boxed{\varphi(t)=\frac{\pi}{2}-|t|}.
$$

Le tracé sur une période est la ligne brisée qui joint les points d’abscisses $-\pi$, $0$ et $\pi$.

```text
 π/2                ●
                  ╱   ╲
                ╱       ╲
   0          ╱           ╲
            ╱               ╲
          ╱                   ╲
−π/2    ●                       ●
       −π           0           π   t
```

On la répète par translations horizontales de longueur $2\pi$. Les valeurs coïncident aux raccords, donc **$\varphi$ est continue sur $\mathbb R$**. Les pentes successives sont $1$ et $-1$. La dérivée existe exactement hors de $\pi\mathbb Z$, car les deux pentes latérales diffèrent à chaque sommet.

> [!METHODE]
> Pour étudier un prolongement périodique, choisissez un intervalle fermé de longueur une période. Les deux extrémités représentent la même abscisse modulo la période. Comparez d’abord les ordonnées à ce raccord, puis les pentes qui arrivent de part et d’autre.

### Q2

> [!INDICATION]
> Commencez par les coefficients que la symétrie annule. Pour les autres, utilisez le demi-intervalle.

> [!INDICATION]
> Prenez $\sin(nt)/n$ comme primitive de $\cos(nt)$ et regardez les valeurs du sinus aux bords.

#### Solution

**I-1 b) — Coefficients de Fourier de $\varphi$.**

Les coefficients sinus sont nuls par parité. La moyenne est nulle, car

$$
\int_0^\pi \left(\frac{\pi}{2}-t\right)\,dt=0.
$$

Dans l’intégrale du coefficient cosinus, on fait une intégration par parties. Le terme de bord est nul, puisque $\sin(nt)$ s’annule en $0$ et en $\pi$.

$$
a_n=\frac{2}{\pi n}\int_0^\pi\sin(nt)\,dt.
$$

$$
\boxed{a_n=\frac{2(1-(-1)^n)}{\pi n^2}}.
$$

En particulier, $a_{2p+1}=4/(\pi(2p+1)^2)$ pour $p\geq 0$, et les coefficients d’indice pair sont nuls.

> [!METHODE]
> Quand un profil est affine, l’intégration par parties fait apparaître sa pente constante. L’intégrale qui reste est alors une différence entre les valeurs d’un mode aux bornes. L’alternance de $\cos(n\pi)$ explique pourquoi certaines fréquences disparaissent.

### Q3

> [!INDICATION]
> Appliquez le théorème de Dirichlet en utilisant les limites latérales aux sommets de la ligne brisée.

#### Solution

**I-1 c) — Somme de la série de $\varphi$.**

Le théorème de convergence de Dirichlet s’applique à cette fonction périodique continue et de classe $\mathcal C^1$ par morceaux. La somme vaut $\varphi$ en tout point. Pour $-\pi\leq t\leq\pi$,

$$
\boxed{\frac{4}{\pi}\sum_{p=0}^\infty\frac{\cos((2p+1)t)}{(2p+1)^2}=\frac{\pi}{2}-|t|}.
$$

La série converge aussi normalement sur $\mathbb R$ par sommabilité des $|a_n|$.

> [!METHODE]
> Deux arguments jouent ici des rôles complémentaires. Les majorants en $1/n^2$ donnent la convergence normale. La formule de Dirichlet identifie la somme avec le profil initial, y compris aux sommets où la dérivée varie brusquement.

### Q4

> [!INDICATION]
> Utilisez les symétries pour obtenir les valeurs sur $]-\pi,0[$. Pour la valeur en $\pi$, comparez la périodicité et l’imparité.

> [!INDICATION]
> Dessinez ensuite la période suivante pour lire la limite à droite en $\pi$.

#### Solution

**I-2 a) — Graphe et régularité de $\psi$.**

L’imparité prolonge la formule $\psi(t)=-t$ à tout $]-\pi,\pi[$. La périodicité donne $\psi(-\pi)=\psi(\pi)$ et l’imparité donne $\psi(-\pi)=-\psi(\pi)$. La valeur aux deux bornes est donc nulle. Plus généralement, si $k\in\mathbb Z$ et $t$ appartient à $](2k-1)\pi,(2k+1)\pi[$,

$$
\boxed{\psi(t)=2k\pi-t}.
$$

Aux raccords,

$$
\boxed{\psi((2k+1)\pi)=0}.
$$

Le graphe sur une période est le segment ouvert de $(-\pi,\pi)$ à $(\pi,-\pi)$, complété par les points pleins $(-\pi,0)$ et $(\pi,0)$. Les cercles vides marquent les limites au raccord.

```text
 π      ○                       ○
            ╲
                ╲
 0      ●           ●           ●
                        ╲
                            ╲
−π      ○                       ○
       −π           0           π   t
```

On répète ce motif de période $2\pi$. À chaque multiple impair de $\pi$, la limite à gauche vaut $-\pi$ et celle à droite vaut $\pi$. La fonction est **discontinue en ces points** et **dérivable de dérivée $-1$ partout ailleurs**.

> [!PIEGE]
> Au raccord, distinguez ce que la droite donne à gauche, ce que la période suivante donne à droite et la valeur imposée par les symétries. Sur le graphe, les extrémités ouvertes correspondent aux limites et les points pleins donnent la valeur de $\psi$.

### Q5

> [!INDICATION]
> Réduisez l’intégrale à $[0,\pi]$ avant d’intégrer par parties.

> [!INDICATION]
> Gardez le terme de bord qui contient $\cos(n\pi)$. La valeur ponctuelle en $\pi$ n’affecte pas l’intégrale.

#### Solution

**I-2 b) — Coefficients de Fourier de $\psi$.**

La moyenne sur une période et les coefficients cosinus sont nuls par imparité. Pour $n\geq1$, une intégration par parties donne

$$
b_n=\frac{2}{\pi}\int_0^\pi(-t)\sin(nt)\,dt.
$$

$$
b_n=\frac{2}{\pi}\left[\frac{t\cos(nt)}{n}-\frac{\sin(nt)}{n^2}\right]_0^\pi.
$$

$$
\boxed{b_n=\frac{2(-1)^n}{n}}.
$$

> [!METHODE]
> Dans une intégrale de Fourier, changer la valeur de la fonction en un point laisse le coefficient inchangé. On peut donc intégrer le profil affine jusqu’au bord. Ici, le terme de bord qui en résulte gouverne le signe et l’ordre de grandeur des coefficients.

### Q6

> [!INDICATION]
> Traitez les points intérieurs et les raccords en appliquant la même règle de convergence.

> [!INDICATION]
> Vérifiez les valeurs en $\pm\pi$ directement dans la série.

#### Solution

**I-2 c) — Somme de la série de $\psi$.**

Par le théorème de Dirichlet, la somme vaut $-t$ pour $-\pi<t<\pi$. Aux points $-\pi$ et $\pi$, elle vaut la demi-somme des limites latérales, soit zéro. Chaque terme sinus est d’ailleurs nul aux deux bornes. Ainsi, **la somme sur $[-\pi,\pi]$ est $\psi(t)$**.

$$
2\sum_{n=1}^\infty\frac{(-1)^n\sin(nt)}{n}=\psi(t).
$$

> [!PIEGE]
> La coïncidence de la somme avec $\psi$ aux raccords tient au choix de la valeur de la fonction par imparité et périodicité. En général, au point d’un saut, c’est la demi-somme des limites qui commande la série, même quand la valeur du profil a été choisie autrement.

## Partie II — Équations différentielles vérifiées par les fonctions $C$ et $S$

L’opérateur $y\mapsto -y''+\alpha^2 y$ multiplie les modes cosinus et sinus de fréquence $n$ par $n^2+\alpha^2$. Il faut justifier l’application de cet opérateur aux sommes infinies.

**Rappel de cours — Séries de fonctions.** La convergence de la série des normes uniformes implique la convergence uniforme. Elle permet d’intégrer la série terme à terme sur un segment. Pour la dériver, on peut utiliser la convergence uniforme de la série des dérivées et la convergence de la série initiale en un point de l’intervalle. Lorsqu’on dérive deux fois, on recommence ce raisonnement sur la première série dérivée. Dans ce problème les majorants uniformes valent sur toute la droite.

Pour $n\geq1$, les dénominateurs $n^2+\alpha^2$ sont strictement positifs, y compris pour $\alpha=0$. On note

$$
C(t)=\sum_{n=1}^\infty\frac{a_n\cos(nt)}{n^2+\alpha^2}.
$$

$$
S(t)=\sum_{n=1}^\infty\frac{b_n\sin(nt)}{n^2+\alpha^2}.
$$

### Q7

> [!INDICATION]
> Majorez les fonctions trigonométriques en module puis comparez le dénominateur à $n^2$. Transmettez à la limite les symétries des sommes partielles.

#### Solution

**II-1 a) — Définition et symétries.**

Si $|a_n|\leq M$ et $|b_n|\leq M$ pour tout $n$, chacun des deux termes généraux est majoré en valeur absolue par $M/n^2$. Les deux séries convergent donc absolument en tout $t\in\mathbb R$. La parité et la périodicité des sommes partielles passent à la limite. **Les deux sommes sont $2\pi$-périodiques, $C$ est paire et $S$ est impaire.**

> [!METHODE]
> Vérifier la périodicité et la parité revient à écrire les égalités sur la somme jusqu’au rang $N$, puis à faire tendre $N$ vers l’infini. La convergence simple suffit pour cette étape, car on compare les valeurs des sommes partielles en deux points fixés.

### Q8

> [!INDICATION]
> Le majorant de Q7 dépend-il de $t$ ?

> [!INDICATION]
> Intégrez un cosinus et un sinus sur $[0,\pi]$. Comparez ensuite ce demi-intervalle et un intervalle de longueur une période.

#### Solution

**II-1 b) — Convergence normale, continuité et moyennes.**

Le majorant $M/n^2$ est uniforme en $t$, donc la convergence est normale sur $\mathbb R$. Elle est ainsi uniforme et **$C$ et $S$ sont continues**. L’intégration terme à terme sur $[0,\pi]$ donne

$$
\boxed{\frac1\pi\int_0^\pi C(t)\,dt=0}.
$$

$$
\boxed{\frac1\pi\int_0^\pi S(t)\,dt=\frac{2}{\pi}\sum_{\substack{n\geq1\\ n\ \mathrm{impair}}}\frac{b_n}{n(n^2+\alpha^2)}}.
$$

La moyenne de $S$ sur $[0,\pi]$ annoncée nulle dans l’énoncé vaut $2/(\pi(1+\alpha^2))$ lorsque $b_1=1$ et que tous les autres $b_n$ sont nuls. **La moyenne de $S$ est nulle sur une période entière**, par imparité.

> [!PIEGE]
> L’imparité assure l’annulation de l’intégrale sur un segment symétrique. Sur $[0,\pi]$, les sinus d’indice pair ont une intégrale nulle et les sinus d’indice impair peuvent contribuer. Tester une suite à un seul coefficient non nul permet de vérifier immédiatement l’assertion du sujet.

### Q9

> [!INDICATION]
> Dérivez chaque terme et relevez le facteur introduit par la dérivation.

> [!INDICATION]
> Majorez séparément la série initiale et la série dérivée à l’aide des deux séries numériques données.

#### Solution

**II-2 a) — Première dérivation.**

Les normes uniformes des termes de $C$ et $S$ sont majorées par $|a_n|/n^2$ et $|b_n|/n^2$. Ces majorants sont sommables puisque $\sum |a_n|/n$ et $\sum |b_n|/n$ convergent. Les normes des premières dérivées sont majorées respectivement par $|a_n|/n$ et $|b_n|/n$, grâce à l’inégalité

$$
\frac{n}{n^2+\alpha^2}\leq\frac1n.
$$

Le théorème de dérivation terme à terme donne **$C,S\in\mathcal C^1(\mathbb R)$** et

$$
\boxed{C'(t)=-\sum_{n=1}^\infty\frac{na_n\sin(nt)}{n^2+\alpha^2}}.
$$

$$
\boxed{S'(t)=\sum_{n=1}^\infty\frac{nb_n\cos(nt)}{n^2+\alpha^2}}.
$$

> [!METHODE]
> Une dérivation d’un mode de fréquence $n$ fait apparaître un facteur $n$. À partir d’un amortissement en $1/n^2$, la première dérivation laisse donc un facteur d’ordre $1/n$. Cherchez alors une hypothèse de sommabilité qui porte sur le coefficient multiplié par ce facteur.

### Q10

> [!INDICATION]
> Vérifiez d’abord que les hypothèses de Q9 sont satisfaites. Majorez ensuite le facteur de fréquence de la seconde dérivée.

#### Solution

**II-2 b) — Seconde dérivation.**

La convergence de $\sum |a_n|$ et de $\sum |b_n|$ implique les hypothèses de Q9. Puisque $n^2/(n^2+\alpha^2)\leq 1$, les séries des secondes dérivées convergent normalement. On obtient **$C,S\in\mathcal C^2(\mathbb R)$** avec

$$
C''(t)=-\sum_{n=1}^\infty\frac{n^2a_n\cos(nt)}{n^2+\alpha^2}.
$$

$$
S''(t)=-\sum_{n=1}^\infty\frac{n^2b_n\sin(nt)}{n^2+\alpha^2}.
$$

> [!METHODE]
> On sait déjà que les séries de Q9 représentent effectivement $C'$ et $S'$. Appliquer le théorème de dérivation à ces deux séries fournit les secondes dérivées. Chaque nouvelle série doit faire l’objet de sa propre majoration.

### Q11

> [!INDICATION]
> Intégrez par parties dans les coefficients de Fourier pour faire intervenir les dérivées des données.

> [!INDICATION]
> Utilisez l’orthogonalité dans la famille de sinus ou de cosinus correspondante. Combinez la borne sur les carrés des coefficients avec la sommabilité de $\sum 1/n^2$.

#### Solution

**II-3 a) — Régularité sous les hypothèses sur $\varphi$ et $\psi$.**

Ici $\varphi$ et $\psi$ sont $2\pi$-périodiques, continues et $\mathcal C^1$ par morceaux. La fonction $\varphi$ est paire de moyenne nulle et $\psi$ est impaire. On intègre par parties sur chaque morceau de $[0,\pi]$. Les termes aux raccords s’annulent par continuité. Aux extrémités, $\sin(nt)$ et $\psi(t)$ s’annulent. On trouve

$$
na_n=-\frac{2}{\pi}\int_0^\pi\varphi'(t)\sin(nt)\,dt.
$$

$$
nb_n=\frac{2}{\pi}\int_0^\pi\psi'(t)\cos(nt)\,dt.
$$

Pour une fonction $h$ continue par morceaux sur $[0,\pi]$, posons $c_n=(2/\pi)\int_0^\pi h(t)u_n(t)\,dt$, où les $u_n$ sont tous les sinus $\sin(nt)$ ou tous les cosinus $\cos(nt)$ d’indice $n\geq1$. L’orthogonalité, en développant l’intégrale du carré de $h-\sum_{n=1}^N c_nu_n$, donne l’inégalité de Bessel

$$
\sum_{n=1}^N c_n^2\leq\frac{2}{\pi}\int_0^\pi h(t)^2\,dt.
$$

Appliquée aux dérivées par morceaux, elle rend les suites $(na_n)$ et $(nb_n)$ de carré sommable. Cauchy–Schwarz, avec la suite de carré sommable $(1/n)$, donne la convergence de $\sum |a_n|$ et de $\sum |b_n|$. **Par Q10, $C$ et $S$ sont de classe $\mathcal C^2$ sur $\mathbb R$.**

> [!METHODE]
> Une intégration par parties donne un facteur $1/n$. À lui seul, ce facteur donne un majorant harmonique si l’on borne ensuite les intégrales par une constante. L’orthogonalité montre que la suite des intégrales est de carré sommable. Le produit des deux suites est alors absolument sommable par Cauchy–Schwarz.

### Q12

> [!INDICATION]
> Calculez l’effet de $-d^2/dt^2+\alpha^2$ sur un cosinus. Pour les conditions aux bornes, reprenez la formule de Q9.

#### Solution

**II-3 b) — Équation et conditions aux limites pour $C$.**

En combinant les séries normalement convergentes de $-C''$ et de $\alpha^2C$, on annule le dénominateur $n^2+\alpha^2$. La série de Fourier résultante a pour somme $\varphi$ par le théorème de Dirichlet.

$$
\boxed{-C''(t)+\alpha^2C(t)=\varphi(t)}.
$$

La formule de Q9 annule la dérivée aux deux bornes, par les facteurs $\sin(nt)$.

$$
\boxed{C'(0)=0}.
$$

$$
\boxed{C'(\pi)=0}.
$$

> [!METHODE]
> Sur chaque mode, on applique le même facteur à l’amplitude. Il suffit ensuite d’identifier la série restante à celle du second membre. La moyenne de $\varphi$ est nulle, ce qui permet de retrouver sa série à partir des seuls modes d’indice au moins $1$.

### Q13

> [!INDICATION]
> Appliquez le calcul de Q12 aux modes sinus et évaluez ces modes aux deux bornes.

#### Solution

**II-3 c) — Équation et conditions aux limites pour $S$.**

Les coefficients de la série de $-S''+\alpha^2S$ sont les $b_n$ de $\psi$. La combinaison terme à terme est licite par convergence normale et la somme est donnée par Dirichlet.

$$
\boxed{-S''(t)+\alpha^2S(t)=\psi(t)}.
$$

Les sinus de la série de $S$ s’annulent aux bornes.

$$
\boxed{S(0)=0}.
$$

$$
\boxed{S(\pi)=0}.
$$

> [!PIEGE]
> Les modes sinus annulent la valeur de la somme aux bornes. Leurs dérivées font intervenir les cosinus, qui peuvent y prendre des valeurs non nulles. Pour une condition au bord, identifiez d’abord la fonction évaluée, puis les modes de la série correspondante.

### Q14

> [!INDICATION]
> Calculez $\chi(-t)$ avec un changement de variable.

> [!INDICATION]
> Exprimez l’accroissement de $\chi$ sur une période par une intégrale de $\psi$ et ramenez-la à un intervalle symétrique.

#### Solution

**II-4 a) — Propriétés de la primitive $\chi$.**

On suppose désormais $\psi$ impaire, $2\pi$-périodique, continue sur $[0,\pi[$ et munie d’une limite à gauche en $\pi$. Elle est bornée par ces hypothèses et les symétries, donc $\chi(t)=\int_0^t\psi(x)\,dx$ est continue, même lipschitzienne. Le changement de variable $x=-u$ et l’imparité de $\psi$ donnent $\chi(-t)=\chi(t)$. De plus, l’intégrale de $\psi$ sur toute période est égale à son intégrale sur $[-\pi,\pi]$, nulle par imparité. Par conséquent,

$$
\chi(t+2\pi)-\chi(t)=0.
$$

La fonction $\psi$ est continue sur $]-\pi,\pi[$, donc $\chi'=\psi$ sur cet intervalle. Cette dérivée possède des limites unilatérales aux deux bornes. **$\chi$ est paire, $2\pi$-périodique, continue sur $\mathbb R$ et de classe $\mathcal C^1$ par morceaux.**

> [!METHODE]
> Une primitive d’une fonction périodique a pour accroissement sur une période l’intégrale de cette fonction sur la période. Ici, l’imparité rend cet accroissement nul. La bornitude de l’intégrande contrôle aussi les accroissements de la primitive, y compris à travers un saut.

### Q15

> [!INDICATION]
> Déterminez l’effet du recentrage de $\chi$ sur les modes non constants.

> [!INDICATION]
> Intégrez ensuite par parties avec une primitive du cosinus qui s’annule aux bornes.

#### Solution

**II-4 b) — Coefficients cosinus de $\varphi=\chi-a_0$.**

On note $a_0$ la moyenne de $\chi$ sur $[-\pi,\pi]$. La fonction $\varphi$ est donc paire et de moyenne nulle. Sur $[0,\pi]$, on intègre son coefficient cosinus par parties, puisque $\varphi'=\psi$ sur $]0,\pi[$ avec une limite à gauche en $\pi$. Le terme de bord est nul.

$$
a_n=-\frac{2}{\pi n}\int_0^\pi\psi(t)\sin(nt)\,dt.
$$

$$
\boxed{a_n=-\frac{b_n}{n}}.
$$

> [!PIEGE]
> Pour intégrer par parties sur $[0,\pi]$, on peut remplacer la valeur de $\psi$ en $\pi$ par sa limite à gauche dans l’intégrale. La dérivée de $\chi$ utilisée sur ce segment est celle obtenue depuis l’intérieur. Le sinus s’annule aux bornes et supprime le terme de bord.

### Q16

> [!INDICATION]
> Reprenez la borne orthogonale de Q11, cette fois directement sur $\psi$.

> [!INDICATION]
> Associez le facteur $1/n$ à la série des carrés des coefficients avant d’étudier la convergence de la série cosinus.

#### Solution

**II-4 c) — Développement de $\varphi$ et sommabilité.**

La fonction $\psi$ est bornée et continue par morceaux sur $[0,\pi]$. L’inégalité de Bessel de Q11 s’applique à ses coefficients sinus. Ainsi $\sum b_n^2$ converge et Cauchy–Schwarz donne **la convergence de $\sum |b_n|/n$**. La série cosinus obtenue en Q15 converge donc normalement. Comme $\varphi$ est continue et $\mathcal C^1$ par morceaux, le théorème de Dirichlet identifie sa somme en tout point.

$$
\boxed{\varphi(t)=-\sum_{n=1}^\infty\frac{b_n\cos(nt)}{n}}.
$$

> [!METHODE]
> L’inégalité de Bessel vaut pour une fonction bornée et continue par morceaux. Elle s’obtient à partir de l’orthogonalité d’un nombre fini de modes. C’est la régularité de la primitive qui permet ensuite d’appliquer Dirichlet à la série de $\varphi$.

### Q17

> [!INDICATION]
> Identifiez dans la série proposée les coefficients de Fourier de la fonction recentrée.

> [!INDICATION]
> Une fois l’équation obtenue, isolez $C''$ et étudiez directement la régularité du membre de droite.

#### Solution

**II-4 d) — Équation et ordre de régularité pour $C$.**

On applique Q10 à la série de $C$ dont les coefficients sont $a_n=-b_n/n$. Ils sont absolument sommables par Q16. Par la même combinaison terme à terme qu’en Q12, on obtient sur $\mathbb R$

$$
\boxed{-C''+\alpha^2C=\varphi}.
$$

Sur $[0,\pi[$, $\varphi$ est de classe $\mathcal C^1$. L’égalité $C''=\alpha^2C-\varphi$ donne une dérivée continue de $C''$ sur cet intervalle. **$C$ est de classe $\mathcal C^2$ sur $\mathbb R$ et de classe $\mathcal C^3$ sur $[0,\pi[$.**

> [!METHODE]
> Une équation différentielle sert aussi à gagner de la régularité. Une fois $C''$ exprimée par des fonctions de classe $\mathcal C^1$ sur un intervalle, elle appartient à cette même classe. Ce raisonnement évite d’imposer une condition de sommabilité supplémentaire à une série de troisièmes dérivées.

### Q18

> [!INDICATION]
> Comparez la série de $S$ à une dérivée de la série de $C$.

> [!INDICATION]
> Dérivez l’équation sur l’intervalle où son second membre est $\mathcal C^1$, puis traitez séparément la limite en $\pi$.

#### Solution

**II-4 e) — Équation et conditions aux limites pour $S$.**

En dérivant la série de $C$ une fois, par Q9 appliquée aux coefficients $-b_n/n$, on obtient **$S=C'$** sur $\mathbb R$. Ainsi $S$ est de classe $\mathcal C^1$ sur $\mathbb R$ et de classe $\mathcal C^2$ sur $[0,\pi[$. On dérive l’équation de Q17 sur cet intervalle, où $\varphi'=\psi$.

$$
\boxed{-S''+\alpha^2S=\psi}.
$$

Les termes sinus donnent $S(0)=S(\pi)=0$. Par continuité globale de $S$,

$$
\boxed{\lim_{t\to\pi^-}S(t)=0}.
$$

> [!PIEGE]
> Au bord droit, le second membre peut avoir un saut. La série de $S$ converge vers une fonction continue jusqu’au bord, ce qui suffit pour sa valeur limite. Si les limites latérales de $\psi$ diffèrent, l’équation donne des limites latérales différentes pour $S''$. La classe $\mathcal C^2$ s’obtient sur l’intervalle indiqué dans la question.

## Partie III — Applications aux calculs de sommes de séries du type (1) ou (2)

Pour $\alpha>0$, l’équation homogène a pour solutions les combinaisons de $\cosh(\alpha t)$ et de $\sinh(\alpha t)$. On peut décaler l’origine dans ces deux fonctions et conserver une base de solutions. Pour un second membre affine, un multiple de cette même fonction affine fournit une solution particulière. Pour $\alpha=0$, deux intégrations donnent directement la forme des solutions.

**Rappel de cours — Conditions aux limites.** Des valeurs de $y$ imposées aux bornes sont des conditions de Dirichlet. Des valeurs de $y'$ imposées aux bornes sont des conditions de Neumann. Ici, les constantes de l’équation homogène se déterminent en appliquant ces conditions à la solution générale. Vérifiez séparément le cas où l’équation homogène admet les constantes et où seules des dérivées sont prescrites.

### Q19

> [!INDICATION]
> Décalez l’origine au milieu de l’intervalle et choisissez une solution particulière affine.

> [!INDICATION]
> Comparez les deux conditions sur la dérivée aux abscisses opposées de la variable centrée.

#### Solution

**III-1 a) — Série cosinus pour $\alpha>0$.**

On reprend la fonction $\varphi$ de I-1. Posons $m=\pi/2$ et $x=t-m$. Sur $[0,\pi]$, le second membre est $-x$. La solution générale de $-y''+\alpha^2 y=-x$ est

$$
y(t)=-\frac{x}{\alpha^2}+A\cosh(\alpha x)+B\sinh(\alpha x).
$$

En appliquant les conditions $y'(0)=0$ et $y'(\pi)=0$ à la dérivée, leur différence donne $2\alpha A\sinh(\alpha m)=0$, donc $A=0$. L’une ou l’autre donne $B=1/(\alpha^3\cosh(\alpha m))$. L’unique solution est

$$
\boxed{f_\alpha(t)=-\frac{x}{\alpha^2}+\frac{\sinh(\alpha x)}{\alpha^3\cosh(\alpha m)}}.
$$

Elle a une moyenne nulle, car l’expression en $x$ est impaire sur $[-m,m]$. D’après Q12, $C=f_\alpha$ sur $[0,\pi]$. En employant les coefficients de Q2, on obtient, pour $0\leq t\leq\pi$,

$$
\boxed{\sum_{p=0}^\infty\frac{\cos((2p+1)t)}{(2p+1)^2((2p+1)^2+\alpha^2)}=\frac{\pi}{4}\left(-\frac{x}{\alpha^2}+\frac{\sinh(\alpha x)}{\alpha^3\cosh(\alpha m)}\right)}.
$$

> [!METHODE]
> Le centrage transforme l’intervalle en segment symétrique. On peut résoudre les conditions aux limites en additionnant ou soustrayant les relations aux deux bords. On peut aussi vérifier la moyenne en intégrant l’équation sur le segment, puisque les conditions de Neumann annulent l’intégrale de la dérivée seconde.

### Q20

> [!INDICATION]
> Intégrez deux fois dans la variable centrée. Repérez à quel moment intervient chaque condition.

> [!INDICATION]
> Pour identifier la série, reprenez les propriétés de $C$ en partie II, avec la valeur du paramètre de la question.

#### Solution

**III-1 b) — Série cosinus pour $\alpha=0$.**

Avec les mêmes notations, l’équation est $y''=x$ et sa solution générale s’écrit $x^3/6+Ax+B$. Les deux conditions sur la dérivée donnent chacune $A=-m^2/2$. Les termes impairs ont une moyenne nulle, donc la condition de moyenne impose $B=0$.

$$
\boxed{f_0(t)=\frac{x^3}{6}-\frac{m^2x}{2}}.
$$

Pour $\alpha=0$, Q12 donne l’équation et les deux conditions sur la dérivée, tandis que Q8 donne la moyenne nulle de $C$. Cette somme est donc $f_0$. Pour $0\leq t\leq\pi$,

$$
\boxed{\sum_{p=0}^\infty\frac{\cos((2p+1)t)}{(2p+1)^4}=\frac{\pi}{4}\left(\frac{x^3}{6}-\frac{m^2x}{2}\right)}.
$$

> [!PIEGE]
> Les dérivées aux bornes ne fixent que le coefficient du terme linéaire ajouté à la primitive double. Vérifiez leur compatibilité avant de déterminer le terme constant à l’aide de la moyenne. Les termes de la série de $C$ ont justement chacun une moyenne nulle sur le demi-intervalle.

### Q21

> [!INDICATION]
> Sur la série, cherchez un majorant sommable qui ne dépend pas de $\alpha$.

> [!INDICATION]
> Dans l’expression hyperbolique, repérez l’ordre du premier écart entre le numérateur et le terme linéaire qu’il faut retrancher.

#### Solution

**III-1 c) — Passage à la limite.**

Pour $\alpha\geq0$, le terme de (3) est majoré en module par $(2p+1)^{-4}$, indépendamment de $t$ et de $\alpha$. La limite à $\alpha=0$ passe donc sous le signe somme. D’autre part, les développements limités au voisinage de zéro donnent, pour tout $x\in[-m,m]$,

$$
\frac{\sinh(\alpha x)}{\cosh(\alpha m)}=\alpha x+\alpha^3\left(\frac{x^3}{6}-\frac{m^2x}{2}\right)+O(\alpha^5).
$$

Dans $f_\alpha$, le terme $\alpha x$ ainsi obtenu annule exactement $-x/\alpha^2$ après division par $\alpha^3$. Il reste

$$
\lim_{\alpha\to0^+}f_\alpha(t)=\frac{x^3}{6}-\frac{m^2x}{2}.
$$

**La limite de (3) redonne la somme de Q20.**

> [!METHODE]
> Pour faire passer une limite sous un signe somme, fixez d’abord un rang tel que la queue du majorant soit petite, puis passez à la limite dans la somme finie qui précède. Ici le même rang contrôle tous les $t$. Du côté de la formule explicite, le terme cubique du développement est nécessaire puisque l’on divise par $\alpha^3$.

### Q22

> [!INDICATION]
> Choisissez une solution particulière affine puis ajoutez les solutions de l’équation homogène.

> [!INDICATION]
> Appliquez d’abord la valeur en zéro, puis la limite en $\pi$. Comparez la normalisation de la somme demandée à celle de $S$.

#### Solution

**III-2 a) — Série sinus pour $\alpha>0$.**

On reprend la fonction $\psi$ de I-2. Sur $[0,\pi[$, le second membre est $-t$. La solution générale est

$$
y(t)=-\frac{t}{\alpha^2}+A\cosh(\alpha t)+B\sinh(\alpha t).
$$

La condition $y(0)=0$ fixe $A=0$. La limite nulle en $\pi$ fixe $B=\pi/(\alpha^2\sinh(\alpha\pi))$. L’unique solution est

$$
\boxed{g_\alpha(t)=-\frac{t}{\alpha^2}+\frac{\pi\sinh(\alpha t)}{\alpha^2\sinh(\alpha\pi)}}.
$$

La fonction $S$ de Q18 satisfait ces conditions, donc coïncide avec $g_\alpha$ sur $[0,\pi[$. Le membre de droite se prolonge à $\pi$ par continuité, comme $S$. En utilisant Q5, on en déduit, sur $[0,\pi]$,

$$
\boxed{\sum_{n=1}^\infty\frac{(-1)^n\sin(nt)}{n(n^2+\alpha^2)}=\frac{1}{2\alpha^2}\left(\frac{\pi\sinh(\alpha t)}{\sinh(\alpha\pi)}-t\right)}.
$$

> [!METHODE]
> L’équation est résolue jusqu’à la borne droite exclue. L’expression hyperbolique a une limite finie en cette borne et la série de $S$ est continue sur toute la droite. Cela suffit à lire la somme au point $\pi$ sans utiliser l’équation en ce point.

### Q23

> [!INDICATION]
> Faites deux intégrations de l’équation pour $\alpha=0$. Les conditions portent sur les valeurs du polynôme obtenu.

#### Solution

**III-2 b) — Série sinus pour $\alpha=0$.**

L’équation devient $y''=t$ sur $[0,\pi[$. En intégrant deux fois, la solution générale est $t^3/6+At+B$. La valeur en zéro donne $B=0$, puis la limite en $\pi$ donne $A=-\pi^2/6$. Le résultat de Q18 s’applique encore à $\alpha=0$, donc

$$
S(t)=\frac{t^3-\pi^2t}{6}.
$$

L’égalité se prolonge à $\pi$ par continuité. Avec les coefficients de Q5, on trouve, pour $0\leq t\leq\pi$,

$$
\boxed{\sum_{n=1}^\infty\frac{(-1)^n\sin(nt)}{n^3}=\frac{t^3-\pi^2t}{12}}.
$$

> [!METHODE]
> Une fois les deux intégrations effectuées, la condition à gauche fixe le terme constant et la condition à droite fixe la pente restante. La convergence et la régularité de la série utilisée pour identifier la solution restent justifiées, car les dénominateurs de la partie II commencent à l’indice $1$.

### Q24

> [!INDICATION]
> Comparez les dénominateurs de (3) et (5). Quelle dérivation fait apparaître exactement le facteur de fréquence manquant ?

> [!INDICATION]
> Vérifiez que les normes des termes obtenus sont sommables et contrôlez le signe de la dérivée.

#### Solution

**III-3 a) — Série (5).**

La série (3) est celle de $(\pi/4)f_\alpha$. On peut la dériver deux fois par Q11 appliquée à $\varphi$, ou parce que ses termes dérivés deux fois sont majorés par $(2p+1)^{-2}$ et que les séries d’ordre inférieur convergent normalement. Le facteur $-(2p+1)^2$ annule une puissance du dénominateur. Ainsi (5) vaut $-(\pi/4)f_\alpha''(t)$. Pour $0\leq t\leq\pi$,

$$
\boxed{\sum_{p=0}^\infty\frac{\cos((2p+1)t)}{(2p+1)^2+\alpha^2}=\frac{\pi\sinh(\alpha(m-t))}{4\alpha\cosh(\alpha m)}}.
$$

> [!METHODE]
> On peut également soustraire à la série de Fourier de $\varphi$ la série de $\alpha^2C$. Au niveau d’un mode, cela conserve exactement la fraction qui intervient dans (5), à la normalisation près. L’équation de Q12 montre que cette opération équivaut à prendre $-C''$.

### Q25

> [!INDICATION]
> Pour transformer un sinus en cosinus, regardez la dérivée de (4) et comparez les dénominateurs.

> [!INDICATION]
> Comparez aussi les bornes de sommation des deux séries.

#### Solution

**III-3 b) — Série (6).**

La dérivée terme à terme de (4) est justifiée par le majorant $1/n^2$ de ses termes dérivés. Elle donne les termes de (6) à partir de l’indice $1$, donc la somme de cette série vaut $1/\alpha^2+g_\alpha'(t)/2$. L’égalité des dérivées obtenue sur $]0,\pi[$ s’étend aux bornes, car la série dérivée converge uniformément et l’expression de $g_\alpha'$ admet un prolongement continu. Pour $0\leq t\leq\pi$,

$$
\boxed{\sum_{n=0}^\infty\frac{(-1)^n\cos(nt)}{n^2+\alpha^2}=\frac{1}{2\alpha^2}+\frac{\pi\cosh(\alpha t)}{2\alpha\sinh(\alpha\pi)}}.
$$

> [!PIEGE]
> Le passage de (4) à la série cosinus produit les modes d’indice au moins $1$. La série demandée contient en plus un terme constant complet. Conservez-le jusqu’à la simplification finale de la dérivée de $g_\alpha$.

## Bilan

- **Fourier et raccords.** Refaire Q1 à Q6 en plaçant d’abord les points aux bornes. Vérifier la parité, le facteur de normalisation et la demi-somme de Dirichlet avant de manipuler les séries obtenues.
- **Convergence et régularité.** À chaque ordre de dérivation, écrire le facteur de fréquence introduit. S’entraîner à retrouver Q11 et Q16 à partir de la norme d’un résidu orthogonal, puis refaire Q17 et Q18 pour voir comment l’équation donne une dérivée supplémentaire sur l’intervalle où le second membre est régulier.
- **Équations aux limites.** Comparer Q19–Q20 et Q22–Q23. Le cas à dérivées prescrites demande une vérification de la moyenne quand $\alpha=0$. Le cas à valeurs prescrites fixe les deux constantes par les valeurs aux deux bords.
- **Sommes dérivées et limites.** Refaire Q21 en distinguant la limite de la série et celle de la formule fermée. Dans Q24 et Q25, vérifier le rang du premier mode et le majorant de la série dérivée avant de calculer.

Pour contrôler rapidement les expressions de la partie III, la somme de (3) est antisymétrique autour de $\pi/2$ et celle de (4) s’annule aux deux bornes. La somme de (5) est également antisymétrique, puisque prendre deux dérivées conserve cette symétrie. Enfin, le terme constant de (6) contribue à sa moyenne sur $[0,\pi]$. Ces contrôles aident à repérer les erreurs de signe ou de constante.
