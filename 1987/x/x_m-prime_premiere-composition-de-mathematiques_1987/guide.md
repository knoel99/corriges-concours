# X M prime — Première composition de mathématiques 1987 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1aab79388afad8f294ad649171b20ab48525de1a#diff-564f6295fdc20be4e0169fbc98a758ac4525394a4dbdf0b13fc62fc9925f9a8d) |

## Présentation du sujet

Cette épreuve de quatre heures relie les coefficients de Fourier d'une fonction continue au spectre des matrices qu'ils définissent. La propriété décisive est l'identité intégrale de la partie I. Elle s'obtient en développant un module au carré et permet de ramener des questions d'algèbre linéaire à la positivité d'une fonction.

- **Partie I.** La symétrie des coefficients de Fourier établit le caractère hermitien. La borne sur le nombre de zéros d'un polynôme rend strict l'encadrement des valeurs propres.
- **Partie II.** Sous l'hypothèse d'un seul mode trigonométrique, la matrice est tridiagonale. Une récurrence donne le déterminant. Une identité logarithmique relie sa limite normalisée à la moyenne de $\ln f$.
- **Partie III.** Le développement du logarithme donne les moments du spectre. L'approximation polynomiale passe des moments aux fonctions continues, puis un encadrement par deux fonctions continues traite les intervalles.

La difficulté tient surtout aux passages à la limite de III.1.c et III.3.a. Les calculs de la partie I, la récurrence de II.1.a et la lecture finale sur le cercle trigonométrique sont abordables avec les résultats qui les précèdent. Dans une composition de quatre heures, garder du temps pour rédiger ces deux passages à la limite. La numérotation est reprise à l'intérieur de chaque partie.

## Partie I

On part d'une fonction $f$ réelle, continue, $2\pi$-périodique, positive ou nulle et non identiquement nulle. L'intégrale de Q1 sert ensuite à toutes les comparaisons de cette partie.

**Rappel de cours.** Une matrice $A$ est hermitienne si $A^*=A$. Avec un produit scalaire antilinéaire à gauche, la forme quadratique associée est $z\mapsto\langle z,Az\rangle$. Le théorème spectral assure que les valeurs propres sont réelles. Pour un vecteur propre non nul, diviser la forme quadratique par $\|z\|^2$ redonne la valeur propre correspondante.

### Q1

> [!INDICATION]
> Conjuguer la définition de $c_p$ en utilisant la réalité de $f$. Repérer quelle différence d'indices apparaît dans l'entrée de matrice.

> [!INDICATION]
> Développer le produit de la somme exponentielle et de sa conjuguée avant d'intégrer.

#### Solution

Fixons $n\geq 0$. La réalité de $f$ donne, pour tout entier $p$,

$$
c_{-p}=\overline{c_p}.
$$

L'entrée en ligne $q$ et colonne $p$ vaut $c_{p-q}$. Elle est le conjugué de l'entrée symétrique. Ce placement rend exacte l'identité $H_n(f)(z)=(z\mid A_n(f)(z))$ ; le placement transposé a mêmes valeurs propres et même déterminant. Ainsi **$A_n(f)$ est hermitien et $H_n(f)$ est la forme quadratique hermitienne associée**.

Posons $S_z(\theta)=\sum_{p=0}^{n}z_p e^{-ip\theta}$. En développant le module au carré, on obtient

$$
|S_z(\theta)|^2 =\sum_{p,q=0}^{n}z_p\overline{z_q}e^{-i(p-q)\theta}.
$$

L'intégration contre $f(\theta)/(2\pi)$ donne donc

$$
\boxed{H_n(f)(z)=\frac{1}{2\pi}\int_{0}^{2\pi} f(\theta)\left|\sum_{p=0}^{n}z_p e^{-ip\theta}\right|^2\,\mathrm d\theta}.
$$

> [!METHODE]
> Garder le produit $z_p\overline{z_q}$ dans cet ordre pour repérer l'exponentielle $e^{-i(p-q)\theta}$. Le placement de $c_{p-q}$ en ligne $q$ est celui qui rend exacte l'identité $H_n(f)(z)=(z\mid A_n(f)(z))$ ; c'est lui qui fixe le signe du terme en $b_1$ au-dessus de la diagonale en partie II.

### Q2.a

> [!INDICATION]
> Lire la somme comme l'évaluation d'un polynôme sur le cercle unité.

> [!INDICATION]
> Pour montrer que la borne est atteinte, penser aux racines de l'unité et regarder séparément le degré zéro.

#### Solution

Soit $P(X)=\sum_{p=0}^{n}z_pX^p$. Pour $z\ne 0$, ce polynôme est non nul et de degré au plus $n$. Les zéros recherchés correspondent aux racines de $P$ de la forme $e^{-i\theta}$.

L'application $\theta\mapsto e^{-i\theta}$ est injective sur $[0,2\pi[$, d'où au plus $n$ zéros.

Pour $n\geq 1$, $P(X)=X^n-1$ donne exactement $n$ zéros sur cet intervalle. Pour $n=0$, un polynôme constant non nul ne s'annule jamais. **Le maximum est $n$.**

> [!PIEGE]
> L'intervalle est semi-ouvert. Inclure ses deux extrémités compterait deux fois le même point du cercle. Pour une somme donnée, on peut affiner la borne avec son degré effectif.

### Q2.b

> [!INDICATION]
> Chercher un intervalle où le poids $f$ est strictement positif. Utiliser Q2.a pour y trouver un point où la somme exponentielle ne s'annule pas.

#### Solution

Puisque $f$ est continue, positive ou nulle et non identiquement nulle, elle est strictement positive sur un intervalle ouvert non vide contenu dans $]0,2\pi[$. Si $z\ne 0$, la somme exponentielle de Q1 s'annule en au plus $n$ points. Il existe donc un point de cet intervalle où l'intégrande est strictement positif, puis un sous-intervalle par continuité. L'intégrande étant positif ou nul partout, $H_n(f)(z)>0$. **La forme $H_n(f)$ est définie positive.**

> [!METHODE]
> Pour prouver qu'une intégrale d'une fonction continue positive ou nulle est strictement positive, il suffit de trouver un point de positivité. La continuité fournit ensuite un intervalle où l'intégrande est minoré par une constante positive.

### Q3.a

> [!INDICATION]
> Pour la fonction constante $1$, intégrer les exponentielles sur une période. Dans l'identité intégrale de Q1, le facteur qui multiplie $f$ a un signe connu.

#### Solution

Pour la fonction constante $1$, le coefficient de Fourier d'indice zéro vaut $1$ et tous les autres valent $0$. Il en résulte

$$
\boxed{H_n(1)(z)=\sum_{p=0}^{n}|z_p|^2}.
$$

On encadre $f$ par $m$ et $M$ dans l'intégrale de Q1. Avec $H_n(1)(z)=\|z\|^2$, les deux bornes sont

$$
\boxed{m\|z\|^2\leq H_n(f)(z)}.
$$

$$
\boxed{H_n(f)(z)\leq M\|z\|^2}.
$$

### Q3.b

> [!INDICATION]
> Écrire chacun des deux écarts aux bornes sous la forme de Q1, puis vérifier quand les hypothèses de Q2.b s'appliquent.

#### Solution

Les écarts aux deux bornes sont donnés par les mêmes intégrales que dans Q1 avec les poids $f-m$ et $M-f$. Si $f$ est non constante, ces deux poids sont continus, positifs ou nuls et chacun strictement positif sur un intervalle. L'argument de Q2.b rend les deux écarts strictement positifs dès que $z\ne 0$.

Si $f$ est constante ou si $z=0$, les deux bornes sont atteintes. **Les deux inégalités sont strictes exactement lorsque $f$ est non constante et $z\ne 0$.**

> [!PIEGE]
> La stricte positivité concerne chaque écart séparément. Les intervalles où $f>m$ et où $f<M$ peuvent être choisis indépendamment. Il faut aussi exclure le vecteur nul.

### Q4

> [!INDICATION]
> Appliquer l'encadrement de la forme quadratique à un vecteur propre non nul. Traiter aussi le cas où la fonction est constante.

#### Solution

Si $f$ est constante de valeur $m=M$, l'endomorphisme est $m\,\mathrm{Id}$. **Sa seule valeur propre est $m$, de multiplicité $n+1$.**

Dans le cas non constant, pour un vecteur propre $z\ne 0$ associé à $\lambda$, on a $H_n(f)(z)=\lambda\|z\|^2$. Q3.b donne

$$
\boxed{\lambda\in\,]m,M[}.
$$

En particulier, **toutes les valeurs propres sont strictement positives**, y compris lorsque $m=0$.

> [!METHODE]
> Dans une base orthonormale de vecteurs propres, la valeur du quotient $H_n(f)(z)/\|z\|^2$ est une moyenne des valeurs propres, pondérée par les carrés des normes des composantes spectrales de $z$ divisés par $\|z\|^2$. Pour obtenir un encadrement de chaque valeur propre à partir du quotient, il suffit ici d'un vecteur propre à la fois.

## Partie II

On spécialise l'étude à $f(\theta)=a_0+2a_1\cos\theta+2b_1\sin\theta$. Deux coefficients hors diagonale suffisent à décrire la matrice. Le produit de ces deux coefficients fixe le signe et la valeur du terme d'ordre deux dans la récurrence.

**Rappel de cours.** L'orthogonalité des exponentielles s'obtient en intégrant $e^{ik\theta}$ sur une période. Une récurrence linéaire d'ordre deux à coefficients constants s'étudie par son équation caractéristique. Lorsqu'une racine est double, on peut vérifier directement la solution affine en l'indice multipliée par la puissance de cette racine. Pour un logarithme impropre, un zéro d'ordre deux conduit à comparer le logarithme à $2\ln x$ près d'une extrémité.

### Q1.a

> [!INDICATION]
> Écrire sinus et cosinus avec des exponentielles. En déduire les seules diagonales éventuellement non nulles de la matrice.

> [!INDICATION]
> Développer le déterminant par sa première ligne, puis regarder la première colonne du second mineur.

#### Solution

Posons $r=\sqrt{a_1^2+b_1^2}$. Les seuls coefficients de Fourier éventuellement non nuls sont

$$
c_0=a_0.
$$

$$
c_1=a_1-i b_1.
$$

$$
c_{-1}=a_1+i b_1.
$$

La matrice est tridiagonale, avec $a_0$ sur la diagonale, $c_1$ au-dessus et $c_{-1}$ au-dessous. Avec $D_{-1}(f)=1$ par convention et $D_0(f)=a_0$, le développement par la première ligne donne, pour $n\geq 1$,

$$
D_n(f)=a_0D_{n-1}(f)-r^2D_{n-2}(f).
$$

En effet, dans le mineur du coefficient $c_1$, la première colonne a pour seule entrée éventuellement non nulle $c_{-1}$. Les deux facteurs hors diagonale ont pour produit $r^2$. L'équation caractéristique de la récurrence est celle du sujet. Si ses racines $\alpha$ et $\beta$ sont distinctes, la suite suivante vérifie la récurrence et les deux valeurs initiales

$$
\boxed{D_n(f)=\frac{\alpha^{n+2}-\beta^{n+2}}{\alpha-\beta}}.
$$

Si $\alpha=\beta$, les relations $a_0=2\alpha$ et $r^2=\alpha^2$ donnent, par substitution dans la même récurrence,

$$
\boxed{D_n(f)=(n+2)\alpha^{n+1}}.
$$

> [!METHODE]
> La convention du déterminant vide permet d'appliquer la même relation dès la taille deux. On peut vérifier le signe du terme à deux pas sur cette taille, où le déterminant est le carré de l'entrée diagonale diminué du produit des deux autres entrées.

### Q1.b

> [!INDICATION]
> Regrouper sinus et cosinus en un cosinus déphasé. Comparer l'amplitude $2r$ à la constante $a_0$, somme des racines du trinôme.

#### Solution

Supposons $r>0$. Choisissons $\delta$ tel que $\cos\delta=a_1/r$ et $\sin\delta=b_1/r$. On obtient

$$
f(\theta)=a_0+2r\cos(\theta-\delta).
$$

Cette formule vaut aussi lorsque $r=0$, avec $\delta=0$. Comme $f$ est positive ou nulle et non identiquement nulle, $a_0\geq 2r$ et $a_0>0$. Le discriminant $a_0^2-4r^2$ est donc positif ou nul.

La somme des racines est $a_0$ et leur produit est $r^2$. Ainsi $\alpha\geq\beta\geq 0$ et $\alpha>0$.

Les extrêmes de $f$ valent $a_0-2r$ et $a_0+2r$, donc

$$
\boxed{m=(\sqrt{\alpha}-\sqrt{\beta})^2}.
$$

$$
\boxed{M=(\sqrt{\alpha}+\sqrt{\beta})^2}.
$$

> [!PIEGE]
> Avant d'introduire les racines carrées, vérifier que les racines du trinôme sont réelles et positives ou nulles. Si $r=0$, la plus petite racine vaut zéro et la formule couvre la fonction constante. Si les deux racines coïncident, le minimum de $f$ vaut zéro.

### Q1.c

> [!INDICATION]
> Extraire la puissance dominante du déterminant. Pour traiter ensemble les racines distinctes et la racine double, faire apparaître une somme géométrique finie.

#### Solution

Dans les deux cas de Q1.a, on a

$$
D_n(f)=\alpha^{n+1}\sum_{j=0}^{n+1}\left(\frac{\beta}{\alpha}\right)^j.
$$

Puisque $\beta/\alpha\in[0,1]$, la somme est comprise entre $1$ et $n+2$. Sa racine d'ordre $n+1$ tend vers $1$, car $\ln(n+2)/(n+1)\to 0$. Ainsi

$$
\boxed{\lim_{n\to+\infty}D_n(f)^{1/(n+1)}=\alpha}.
$$

> [!METHODE]
> Après extraction de $\alpha^{n+1}$, la croissance du facteur restant est au plus linéaire, même si $\alpha=\beta$. Prendre le logarithme puis diviser par $n+1$ permet de voir que cette croissance n'affecte pas la limite de la racine.

### Q2.a

> [!INDICATION]
> Pour les valeurs extrêmes de $\rho$, localiser les zéros de l'argument du logarithme et déterminer leur ordre avec une identité trigonométrique.

#### Solution

Pour $|\rho|\leq 1$, notons $g_\rho(\psi)=1-2\rho\cos\psi+\rho^2$. Pour $\rho=1$,

$$
g_1(\psi)=4\sin^2(\psi/2).
$$

Au voisinage de zéro, $g_1(\psi)\sim\psi^2$. Au voisinage de $2\pi$, on a $g_1(\psi)\sim(2\pi-\psi)^2$. Le logarithme diffère donc respectivement de $2\ln\psi$ et de $2\ln(2\pi-\psi)$ par un terme borné.

L'intégrabilité de $|\ln x|$ au voisinage de zéro établit la convergence absolue de $I(1)$. Comme $g_{-1}(\psi)=g_1(\psi+\pi)$, le même argument s'applique au zéro situé en $\pi$. **Les intégrales impropres $I(1)$ et $I(-1)$ sont absolument convergentes.**

**Rappel de cours.** Une asymptotique $g(\psi)\sim c|\psi-\psi_0|^2$ avec $c>0$ donne un terme singulier $2\ln|\psi-\psi_0|$ et un terme borné dans le logarithme. Au point intérieur $\pi$, on étudie les deux côtés avant de réunir les intégrales.

### Q2.b

> [!INDICATION]
> Comparer les arguments du logarithme aux points $\psi$ et $\psi+\pi$. Multiplier les deux expressions.

> [!INDICATION]
> Chercher un angle double dans le produit. Après intégration, itérer la relation sur le paramètre en isolant les cas où l'itération ne le rapproche pas de zéro.

#### Solution

Pour tout $\rho\in[-1,1]$, un produit donne

$$
g_\rho(\psi)g_\rho(\psi+\pi)=g_{\rho^2}(2\psi).
$$

Prenons les logarithmes en dehors des éventuels zéros et intégrons sur une période. La translation de $\pi$ conserve l'intégrale. Le changement de variable $u=2\psi$ fait parcourir deux périodes, que compense le facteur $1/2$ du changement de variable. Q2.a justifie ces opérations également aux extrémités. On a donc

$$
\boxed{I(\rho)=\tfrac12 I(\rho^2)}.
$$

Pour $|\rho|<1$, l'itération donne

$$
I(\rho)=2^{-j}I\bigl(\rho^{2^j}\bigr).
$$

Comme $\rho^{2^j}\to 0$, la fonction $\ln g_{\rho^{2^j}}$ tend uniformément vers zéro, donc $I(\rho^{2^j})$ reste borné. Le facteur $2^{-j}$ tend vers zéro : il en résulte $I(\rho)=0$.

Pour $\rho=1$, la relation donne $I(1)=I(1)/2$, donc $I(1)=0$ puisque cette intégrale est finie. Pour $\rho=-1$, elle donne alors $I(-1)=I(1)/2=0$. Finalement, pour tout $\rho\in[-1,1]$,

$$
\boxed{I(\rho)=0}.
$$

> [!PIEGE]
> La substitution $u=2\psi$ change à la fois le facteur devant l'intégrale et la longueur du domaine. Les deux effets se compensent par périodicité. Pour $|\rho|=1$, on utilise l'égalité intégrale elle-même, puisque les puissances paires de $\rho$ restent égales à $1$.

### Q2.c

> [!INDICATION]
> Reprendre la phase de II.1.b. Chercher un facteur positif à sortir de $f$ pour que les deux coefficients restants correspondent à l'argument du logarithme dans $I$.

#### Solution

Avec la phase $\delta$ de Q1.b, posons $\rho=-r/\alpha$. Comme $r^2=\alpha\beta$ et $0\leq\beta\leq\alpha$, on a $\rho\in[-1,0]$. Les relations entre les racines donnent

$$
f(\theta)=\alpha\,g_\rho(\theta-\delta).
$$

En effet, le terme constant est $\alpha+r^2/\alpha=a_0$ et le coefficient du cosinus est $2r$. On intègre le logarithme sur une période en interprétant l'intégrale comme impropre aux éventuels zéros de $f$. Par Q2.a et Q2.b,

$$
\boxed{\int_0^{2\pi}\ln f(\theta)\,\mathrm d\theta=2\pi\ln\alpha}.
$$

> [!METHODE]
> Comparer séparément le coefficient du cosinus et le terme constant après factorisation. La relation $\alpha\beta=r^2$ rend compatible le terme quadratique en $\rho$ dans la seconde comparaison. Le choix de phase et le signe de $\rho$ vont ensemble.

### Q2.d

> [!INDICATION]
> Écrire le déterminant comme un produit de valeurs propres. Vérifier que les logarithmes sont définis puis reprendre la normalisation de II.1.c.

#### Solution

Les $n+1$ valeurs propres $\lambda_r$ sont comptées avec multiplicité. Elles sont toutes strictement positives par Q4 de la partie I. Leur produit est $D_n(f)$. Ainsi

$$
\frac{1}{n+1}\sum_{r=0}^{n}\ln\lambda_r=\ln\!\left(D_n(f)^{1/(n+1)}\right).
$$

La limite vaut $\ln\alpha$ par Q1.c et $\alpha>0$. Q2.c donne l'égalité cherchée

$$
\boxed{\lim_{n\to+\infty}\frac{1}{n+1}\sum_{r=0}^{n}\ln\lambda_r =\frac{1}{2\pi}\int_{0}^{2\pi}\ln f(\theta)\,\mathrm d\theta}.
$$

> [!PIEGE]
> Quand $f$ s'annule, $\ln f$ a une singularité intégrable. Chaque matrice de taille finie conserve pourtant des valeurs propres strictement positives par la partie I. On peut donc prendre tous les logarithmes spectraux avant de passer à la limite.

## Partie III

On introduit un paramètre réel dans le déterminant. Le logarithme transforme le produit des valeurs propres décalées en une somme dont chaque coefficient est un moment du spectre.

**Rappel de cours.** Pour $|x|<1$,

$$
\ln(1+x)=\sum_{k=1}^{+\infty}\frac{(-1)^{k-1}}{k}x^k.
$$

Cette convergence est uniforme sur tout segment compact de $]-1,1[$. On peut donc intégrer terme à terme après avoir placé tous les arguments dans un même segment. Pour une fonction discontinue, une autre technique est nécessaire. On l'encadre par des fonctions continues et on contrôle l'intégrale de l'écart.

### Q1.a

> [!INDICATION]
> Borner les puissances de chaque valeur propre par celles de $M$. Reconnaître le développement de $\ln(1+x)$.

> [!INDICATION]
> Appliquer la linéarité de $A_n$ et utiliser la même base de vecteurs propres pour $A_n(f)$ et $A_n(1+tf)$.

#### Solution

Notons $p_{n,k}$ le coefficient $p_k$ de l'énoncé afin de faire apparaître sa dépendance en $n$.

$$
p_{n,k}=\frac{(-1)^{k-1}}{k(n+1)}\sum_{r=0}^{n}\lambda_r^k.
$$

Comme les $\lambda_r$ appartiennent à $[m,M]$, on a

$$
|p_{n,k}|\leq \frac{M^k}{k}.
$$

La série converge absolument pour $|t|<1/M$. Notons $\Phi_n(t)$ sa somme. En développant $\ln(1+t\lambda_r)$ et en échangeant la somme finie en $r$ avec la série, on trouve

$$
\Phi_n(t)=\frac{1}{n+1}\sum_{r=0}^{n}\ln(1+t\lambda_r).
$$

Par linéarité des coefficients de Fourier et par le calcul de $A_n(1)$,

$$
A_n(1+tf)=\mathrm{Id}+t A_n(f).
$$

Ses valeurs propres sont les $1+t\lambda_r$, toutes strictement positives car $|t|M<1$. Leur produit est $D_n(1+tf)$, d'où

$$
\boxed{\Phi_n(t)=\frac{1}{n+1}\ln D_n(1+tf)}.
$$

> [!METHODE]
> Le facteur $1/(n+1)$ transforme la somme des logarithmes en une moyenne. La borne $|t|M<1$ justifie à la fois le développement en série et le signe positif des valeurs propres de l'endomorphisme décalé.

### Q1.b

> [!INDICATION]
> Appliquer les résultats de la partie II à la nouvelle fonction en vérifiant son signe.

> [!INDICATION]
> Établir une borne indépendante de $\theta$ pour la série du logarithme avant d'intégrer.

#### Solution

Pour $|t|<1/M$, la fonction $1+tf$ est strictement positive et reste un polynôme trigonométrique de degré au plus un. Les résultats de la partie II s'appliquent à cette fonction. Par Q1.c et Q2.c de la partie II, le logarithme de la limite de la racine d'ordre $n+1$ du déterminant est la moyenne de $\ln(1+tf)$. Ainsi $\Phi_n(t)$ converge vers

$$
\boxed{\Phi(t)=\frac{1}{2\pi}\int_0^{2\pi}\ln(1+tf(\theta))\,\mathrm d\theta}.
$$

Fixons $s\in\,]0,1/M[$. Pour $|t|\leq s$, le terme d'ordre $k$ de la série du logarithme est majoré en valeur absolue par $(sM)^k/k$. La série converge donc uniformément en $\theta$ et en $t$ sur ce domaine. On intègre terme à terme pour obtenir

$$
\Phi(t)=\sum_{k=1}^{+\infty}p_k^\ast t^k.
$$

$$
\boxed{p_k^\ast=\frac{(-1)^{k-1}}{2\pi k}\int_0^{2\pi} f(\theta)^k\,\mathrm d\theta}.
$$

**Rappel de cours.** Le rayon utile se lit dans la borne $\sup_\theta |tf(\theta)|=|t|M$. Choisir un segment strictement intérieur à l'intervalle de convergence permet de sommer les majorants avec une borne uniforme sur tout ce segment.

### Q1.c

> [!INDICATION]
> Les coefficients des deux séries ont une majoration commune. Pour isoler le coefficient d'ordre $k$, retrancher les termes de degré inférieur et diviser par $t^k$.

> [!INDICATION]
> Fixer d'abord $t$ et passer à la limite en $n$. Majorer la queue restante par une série géométrique avant de faire tendre $t$ vers zéro.

#### Solution

Posons $d_{n,j}=p_{n,j}-p_j^\ast$. La borne commune des coefficients donne $|d_{n,j}|\leq 2M^j/j$.

Fixons $t$ avec $0<t<1/M$. Après avoir isolé le terme de degré $k$ dans la série de $\Phi_n-\Phi$ et divisé par $t^k$, la majoration géométrique de la queue donne

$$
|d_{n,k}|\leq \frac{|\Phi_n(t)-\Phi(t)|}{t^k} +\sum_{j=1}^{k-1}|d_{n,j}|t^{j-k} +\frac{2M^{k+1}t}{1-Mt}.
$$

Pour $k=1$, la somme finie est vide. Pour $k>1$, supposons que $d_{n,j}$ tend vers zéro pour tout $j<k$. Dans les deux cas, Q1.b donne

$$
\limsup_{n\to+\infty}|d_{n,k}|\leq \frac{2M^{k+1}t}{1-Mt}.
$$

En faisant tendre $t$ vers zéro, on obtient $d_{n,k}\to 0$, ce qui établit la convergence par récurrence. On multiplie ensuite la convergence $p_{n,k}\to p_k^\ast$ par $(-1)^{k-1}k$ pour conclure

$$
\boxed{\lim_{n\to+\infty}\frac{1}{n+1}\sum_{r=0}^{n}\lambda_r^k =\frac{1}{2\pi}\int_0^{2\pi}f(\theta)^k\,\mathrm d\theta}.
$$

> [!PIEGE]
> La convergence ponctuelle d'une suite de séries entières ne permet pas à elle seule de faire converger leurs coefficients terme à terme. L'estimation commune de la queue est ce qui permet ici de prendre d'abord la limite en $n$, puis celle en $t$.

### Q2

> [!INDICATION]
> Vérifier la formule pour un polynôme, terme constant compris. Encadrer l'effet d'une petite erreur uniforme sur chacune des deux moyennes.

#### Solution

Pour une fonction $G$ sur $[m,M]$ dont le composé avec $f$ est intégrable, notons

$$
L_n(G)=\frac{1}{n+1}\sum_{r=0}^{n}G(\lambda_r).
$$

$$
L(G)=\frac{1}{2\pi}\int_0^{2\pi}G(f(\theta))\,\mathrm d\theta.
$$

Q1.c donne $L_n(P)\to L(P)$ pour tout polynôme $P$, par linéarité et parce que la fonction constante de valeur $1$ a la même moyenne des deux côtés.

Pour $F$ continue sur $[m,M]$ et $P$ polynomial, on a

$$
|L_n(F)-L(F)|\leq 2\|F-P\|_\infty+|L_n(P)-L(P)|.
$$

En prenant la limite supérieure en $n$ puis en approchant uniformément $F$ par des polynômes, comme l'autorise l'énoncé, on conclut

$$
\boxed{\lim_{n\to+\infty}\frac{1}{n+1}\sum_{r=0}^{n}F(\lambda_r) =\frac{1}{2\pi}\int_0^{2\pi}F(f(\theta))\,\mathrm d\theta}.
$$

> [!METHODE]
> Les deux applications $L_n$ et $L$ sont des moyennes positives normalisées. Si deux fonctions sont à distance uniforme au plus $\varepsilon$, leurs moyennes diffèrent d'au plus $\varepsilon$, uniformément en $n$. On fixe le polynôme avant de prendre la limite.

### Q3.a

> [!INDICATION]
> Construire une rampe continue de chaque côté de l'indicatrice, avec des transitions autour de $a$ et de $b$.

> [!INDICATION]
> Sur une période, observer les solutions de $f(\theta)=a$ et de $f(\theta)=b$. Utiliser leur nombre pour estimer la longueur où les deux rampes composées avec $f$ diffèrent.

#### Solution

Soit $\chi=\mathbf 1_{[a,b]}$ avec $m<a<b<M$. Notons $d(x,E)$ la distance du point $x$ à l'ensemble $E$.

Pour $\varepsilon>0$, considérons les fonctions continues suivantes sur $[m,M]$.

$$
\ell_\varepsilon(x)=\min\!\left(1,\frac{d(x,\mathbb R\setminus]a,b[)}{\varepsilon}\right).
$$

$$
u_\varepsilon(x)=\max\!\left(0,1-\frac{d(x,[a,b])}{\varepsilon}\right).
$$

On a $\ell_\varepsilon\leq\chi$ et $\chi\leq u_\varepsilon$. Par Q2 et monotonie,

$$
L(\ell_\varepsilon)\leq\liminf_{n\to+\infty}L_n(\chi).
$$

$$
\limsup_{n\to+\infty}L_n(\chi)\leq L(u_\varepsilon).
$$

Comme $m<M$, la fonction $f$ est un cosinus déphasé d'amplitude non nulle. Les antécédents de $a$ et de $b$ dans $[0,2\pi]$ forment donc un ensemble fini. En particulier, $\chi\circ f$ est intégrable.

Recouvrons ces antécédents par des intervalles ouverts de longueur totale arbitrairement petite. Sur le complémentaire compact, $f(\theta)$ reste à distance strictement positive de $\{a,b\}$.

Pour $\varepsilon$ assez petit, les deux fonctions composées avec $f$ y coïncident avec $\chi\circ f$. Sur les intervalles de recouvrement, les écarts sont bornés par $1$. Ainsi les deux intégrales normalisées tendent vers $L(\chi)$ lorsque $\varepsilon\to 0$. L'encadrement donne

$$
\boxed{\lim_{n\to+\infty}\frac{1}{n+1}\sum_{r=0}^{n}\chi(\lambda_r) =\frac{1}{2\pi}\int_0^{2\pi}\chi(f(\theta))\,\mathrm d\theta}.
$$

> [!METHODE]
> La distance $d(x,E)$ à un ensemble non vide est continue, même si $E$ est ouvert. Ici les rampes diffèrent seulement quand $x$ approche une borne. Après composition par $f$, la compacité du complémentaire des petits intervalles permet de choisir une même largeur $\varepsilon$ de transition partout.

### Q3.b

> [!INDICATION]
> Prendre une fonction continue en forme de triangle centrée en $a$ et faire rétrécir sa base. Choisir un minorant simple.

#### Solution

Pour $\chi=\mathbf 1_{\{a\}}$ avec $a\in\,]m,M[$, on utilise le minorant continu nul et le majorant continu

$$
u_\varepsilon(x)=\max\!\left(0,1-\frac{|x-a|}{\varepsilon}\right).
$$

L'ensemble des antécédents de $a$ dans $[0,2\pi]$ est fini. En les recouvrant comme en Q3.a, on obtient $L(u_\varepsilon)\to 0$. L'intégrale de $\chi\circ f$ vaut elle aussi zéro, car cette fonction est nulle en dehors d'un ensemble fini. D'après Q2,

$$
\boxed{\lim_{n\to+\infty}\frac{\#\{r\in\{0,\ldots,n\}\mid \lambda_r=a\}}{n+1}=0}.
$$

L'égalité de Q3.a vaut donc également pour un singleton.

> [!PIEGE]
> La limite nulle décrit la fréquence d'une valeur propre égale à $a$. Cette valeur peut apparaître pour certaines tailles de matrice.

### Q3.c

> [!INDICATION]
> Interpréter chaque terme de la somme comme la contribution d'une valeur propre comptée avec multiplicité. Décrire l'ensemble où l'intégrande vaut $1$.

#### Solution

Chaque indice $r$ représente une valeur propre avec sa multiplicité. Ainsi $L_n(\chi)$ est exactement la proportion cherchée pour $\chi=\mathbf 1_{[a,b]}$. L'intégrande $\chi(f(\theta))$ est l'indicatrice de l'image réciproque de $[a,b]$. Celle-ci est une réunion finie d'intervalles sur une période. En notant $\operatorname{long}$ leur longueur totale, Q3.a donne

$$
\boxed{\tau=\frac{\operatorname{long}\!\bigl(f^{-1}([a,b])\cap[0,2\pi[\bigr)}{2\pi}}.
$$

> [!METHODE]
> La variable intégrée est l'angle $\theta$. Le calcul porte sur la longueur des morceaux de la période dont l'image tombe dans $[a,b]$. Une donnée sur l'amplitude seule ne suffit pas à obtenir cette longueur.

### Q3.d

> [!INDICATION]
> Identifier les valeurs que les deux comptages traitent différemment. Reprendre le résultat sur les singletons.

#### Solution

Ouvrir l'intervalle $[a,b]$ retire exactement les valeurs propres égales à $a$ ou à $b$. Par Q3.b, les proportions correspondantes tendent toutes deux vers zéro. **La limite reste $\tau$.** Dans la formule de Q3.c, le retrait des antécédents des deux bornes conserve également la longueur totale.

### Q3.e

> [!INDICATION]
> Substituer les coefficients de $f$, puis tracer mentalement les niveaux correspondants sur la courbe du cosinus. Utiliser le second demi-tour de la période.

#### Solution

Les valeurs données conduisent à $f(\theta)=1+\cos\theta$, avec $a=1$ et $b=3/2$. La condition $f(\theta)\in[1,3/2]$ équivaut à $\cos\theta\in[0,1/2]$. Sur $[0,2\pi[$, l'image réciproque est

$$
f^{-1}([1,3/2])\cap[0,2\pi[=[\pi/3,\pi/2]\cup[3\pi/2,5\pi/3].
$$

La longueur totale est $\pi/3$. La proportion limite vaut

$$
\boxed{\tau=\frac16}.
$$

Cela représente environ $16{,}7\,\%$ des valeurs propres.

> [!METHODE]
> Sur $[0,\pi]$, le cosinus décroît. La borne supérieure du cosinus donne donc la borne inférieure en angle. La symétrie $\theta\mapsto 2\pi-\theta$ donne le second intervalle de même longueur.

## Bilan

- **Relier forme quadratique et spectre.** Développer un module au carré pour retrouver les coefficients de matrice, puis tester l'encadrement sur les vecteurs propres. Revoir les conventions de conjugaison dans le produit scalaire complexe et l'orthogonalité des exponentielles sur une période.
- **Calculer une limite de déterminants.** Développer un déterminant tridiagonal par un bord, vérifier les deux valeurs initiales et normaliser la solution avant de prendre la limite. Dans le cas de la racine double, la somme géométrique finie contrôle le facteur supplémentaire.
- **Passer des moments aux fréquences.** Justifier la convergence des coefficients par une borne uniforme de la queue. Puis utiliser l'approximation polynomiale pour une fonction continue et encadrer l'indicatrice. Le contrôle des antécédents des bornes explique pourquoi le choix d'un intervalle ouvert ou fermé donne ici la même limite.
