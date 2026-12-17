# CCINP PSI — Maths 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/62220db093037db67df20358cea74c499ce6e493#diff-f918b933ebc18d48329f947ee9ccaef8bf1a1b2c5c77eea7be2cea3dc5acbd99) |

## Présentation du sujet

Épreuve spécifique de Mathématiques du concours CCINP, filière PSI, session 2022 (durée 4 h, **calculatrices interdites**). Le sujet comporte **deux problèmes indépendants**, 38 questions au total.

**Problème 1 — Intégrales de Gauss et théorème de Moivre-Laplace (Q1–Q17)**. Thèmes : intégrales de Wallis $I_m=\int_0^1(1-t^2)^{m/2}dt$ (Q1–Q5), intégrale de Gauss $K$ par convergence dominée (Q6–Q9), majoration du reste dans l'approximation de $\ln\frac{1-x}{1+x}$ par $-2x$ (Q10–Q12), puis convergence simple d'un escalier de probabilités binomiales vers la densité gaussienne (Q13–Q17). Le problème se conclut par l'énoncé du théorème de Moivre-Laplace : pour $a<b$,
$$\lim_{n\to+\infty}P(a\le Z_n\le b)=\int_a^b\frac{e^{-t^2/2}}{\sqrt{2\pi}}\,dt$$
**Problème 2 — Factorisation QR (Q18–Q38)**. Thèmes : matrices de rang 1 et trace (Q18–Q23), exemple de matrice de Householder en dimension 3 (Q24–Q28), symétries orthogonales (Q29–Q32), existence de la factorisation QR par récurrence (Q33–Q38).

**Notions du programme mobilisées** : intégration par parties, changement de variable, produits télescopiques, convexité de l'exponentielle, convergence simple et convergence dominée, développements limités, loi binomiale, variables aléatoires (espérance, variance), rang, trace, polynômes annulateurs, diagonalisation, matrices symétriques et orthogonales, projecteurs et symétries orthogonales, récurrence sur la taille.

**Difficulté et gestion du temps** : 4 h pour deux problèmes ; les questions courtes mais décisives sont Q1–Q5 (Wallis), Q8–Q9 (domination, valeur de $K$), Q20–Q23 (rang 1), Q29–Q32 (Householder), Q35 (calcul direct $Q_{U-V}U=V$) et Q38 (récurrence). Les questions plus longues : Q10 (forme intégrale de $g$), Q12 (application de Q10 au produit de Q11), Q17 (synthèse de Q5, Q12, Q16). **Questions à ne pas manquer** : Q2, Q4–Q6, Q9 ($K=1$), Q20–Q23, Q24 ($A^2=I$), Q31–Q32, Q35–Q38.

**Notations du sujet.** Pour $n\in\mathbb N^*$ et $k\in\llbracket 0,2n\rrbracket$, on pose
$$a_{k,n}=\frac{\sqrt{2n}}{2^{2n+1}}\binom{2n}{k}$$
$I_m=\int_0^1(1-t^2)^{m/2}\,dt$, $X_n\sim\mathcal B(2n,\frac12)$, $Z_n=\frac{2X_n-2n}{\sqrt{2n}}$, $t_{k,n}=\frac{2k-2n}{\sqrt{2n}}$. Les intervalles sont de la forme
$$J_{k,n}=\left[t_{k,n}-\frac{1}{\sqrt{2n}};t_{k,n}+\frac{1}{\sqrt{2n}}\right[$$
On a $h_n(t)=\frac{\sqrt{2n}}{2}P(X_n=k)$ sur $J_{k,n}$ (0 sinon).

## Problème 1 — Partie I : Convergence d'une suite (Q1–Q5)

Cette partie établit la récurrence de Wallis et l'encadrement qui fera converger $a_{n,n}$.

**Rappel de cours** : pour $t\in[0,1]$, $0\le 1-t^2\le 1$ ; l'IPP sur $\int_0^1(1-t^2)^{(m+2)/2}dt$ avec $u=(1-t^2)^{(m+2)/2}$, $dv=dt$ fait apparaître $I_m-I_{m+2}$.

Avec $t=\sin\theta$, $I_m=\int_0^{\pi/2}\cos^{m+1}\theta\,d\theta$.

### Q1
> [!INDICATION]
> Comparer les intégrandes point par point : que vaut $(1-t^2)^{1/2}$ sur $[0,1]$ ?

#### Solution
Pour tout $t\in[0,1]$, $0\le 1-t^2\le 1$, donc $(1-t^2)^{(m+1)/2}\le(1-t^2)^{m/2}$. Par positivité de l'intégrale, $I_{m+1}\le I_m$ : la suite $(I_m)$ est **décroissante**.

### Q2
> [!INDICATION]
> Intégrer $I_{m+2}$ par parties en dérivant $(1-t^2)^{(m+2)/2}$ ; le terme de bord est nul.

> [!INDICATION]
> Réécrire $t^2=1-(1-t^2)$ dans l'intégrale restante pour faire apparaître $I_m-I_{m+2}$.

#### Solution
Par IPP avec $u=(1-t^2)^{(m+2)/2}$, $dv=dt$ :
$$I_{m+2}=\Big[t(1-t^2)^{(m+2)/2}\Big]_0^1+(m+2)\int_0^1 t^2(1-t^2)^{m/2}\,dt$$
Le terme de bord est nul et $\int_0^1 t^2(1-t^2)^{m/2}dt=I_m-I_{m+2}$, d'où $I_{m+2}=(m+2)(I_m-I_{m+2})$ :
$$\boxed{I_{m+2}=\frac{m+2}{m+3}\,I_m}$$

> [!METHODE]
> Pour obtenir la récurrence de Wallis, dériver la puissance $(1-t^2)^{(m+2)/2}$ et intégrer $dt$. Le facteur $t^2$ qui apparaît fait intervenir $I_m-I_{m+2}$.

### Q3
> [!INDICATION]
> Itérer la récurrence de Q2 depuis $I_0=1$ pour $I_{2n}$, et depuis $I_1=\frac\pi4$ pour $I_{2n-1}$ ; exprimer le résultat avec $\binom{2n}{n}$.

> [!INDICATION]
> Substituez $a_{n,n}=\frac{\sqrt{2n}}{2}\cdot\frac{\binom{2n}{n}}{2^{2n}}$ pour conclure.

#### Solution
Avec $t=\sin\theta$, $I_m=\int_0^{\pi/2}\cos^{m+1}\theta\,d\theta$. On a $I_0=1$ et $I_1=\int_0^{\pi/2}\cos^2\theta\,d\theta=\frac{\pi}{4}$. En itérant Q2 à partir de ces deux valeurs, on obtient
$$\begin{aligned}
I_{2n}&=\prod_{j=1}^n\frac{2j}{2j+1}\\
&=\frac{2^{2n}(n!)^2}{(2n+1)!}\\
I_{2n-1}&=\frac{\pi}{4}\prod_{j=2}^n\frac{2j-1}{2j}\\
&=\frac{\pi}{2}\cdot\frac{\binom{2n}{n}}{2^{2n}}
\end{aligned}$$
Comme $a_{n,n}=\frac{\sqrt{2n}}{2}\cdot\frac{\binom{2n}{n}}{2^{2n}}$ :
$$\boxed{I_{2n}=\frac{\sqrt{2n}}{2(2n+1)a_{n,n}}}$$
$$\boxed{I_{2n-1}=\frac{\pi}{\sqrt{2n}}\,a_{n,n}}$$

### Q4
> [!INDICATION]
> Utiliser la décroissance de $(I_m)$ pour encadrer $\frac{I_{2n-1}}{I_{2n}}$ par 1 et $\frac{I_{2n-2}}{I_{2n}}$.

> [!INDICATION]
> Calculer explicitement $\frac{I_{2n-2}}{I_{2n}}=\frac{2n+1}{2n}$ et réécrire $\frac{I_{2n-1}}{I_{2n}}$ en fonction de $a_{n,n}$ grâce à Q3.

#### Solution
$I_{2n}\le I_{2n-1}\le I_{2n-2}$ et $I_{2n}>0$, donc
$$1\le\frac{I_{2n-1}}{I_{2n}}\le\frac{I_{2n-2}}{I_{2n}}$$
Q3 donne $\frac{I_{2n-1}}{I_{2n}}=\frac{\pi(2n+1)}{n}a_{n,n}^2$, et un calcul direct donne $\frac{I_{2n-2}}{I_{2n}}=\frac{2n+1}{2n}$. L'encadrement $1\le\frac{\pi(2n+1)}{n}a_{n,n}^2\le\frac{2n+1}{2n}$ se réécrit :
$$\boxed{\frac{1}{1+\frac{1}{2n}}\le 2\pi a_{n,n}^2\le 1}$$

> [!PIEGE]
> Ne pas diviser par $I_{2n-1}$ ou oublier que $I_{2n}>0$ : c'est la positivité qui autorise la division et conserve le sens des inégalités.

### Q5
> [!INDICATION]
> Faire tendre l'encadrement de Q4 : que vaut la limite de $2\pi a_{n,n}^2$ ?

> [!INDICATION]
> Pour l'équivalent de $I_{2n}$, réutiliser la formule de Q3 et l'équivalent de $a_{n,n}$.

#### Solution
Par encadrement, $2\pi a_{n,n}^2\to1$. Comme $a_{n,n}>0$, on en déduit
$$\boxed{a_{n,n}\to\frac{1}{\sqrt{2\pi}}}$$
Puis $I_{2n}=\frac{\sqrt{2n}}{2(2n+1)a_{n,n}}\sim\frac{\sqrt{2n}}{4n}\sqrt{2\pi}$ :
$$\boxed{I_{2n}\sim\frac{1}{2}\sqrt{\frac{\pi}{n}}}$$

> [!METHODE]
> C'est l'**équivalent de Wallis** : $\binom{2n}{n}\sim\frac{2^{2n}}{\sqrt{\pi n}}$, ici caché derrière $a_{n,n}\to\frac{1}{\sqrt{2\pi}}$.

## Problème 1 — Partie II : Calcul d'une intégrale de Gauss (Q6–Q9)

Cette partie relie $J_n$ à $I_{2n}$, puis passe à la limite par convergence dominée. Pour appliquer ce théorème, on vérifiera la continuité par morceaux des fonctions et de leur limite simple, puis on cherchera une majorante intégrable indépendante de $n$.

### Q6
> [!INDICATION]
> Quel changement de variable ramène l'intervalle d'intégration à $[0,1]$ ?

> [!INDICATION]
> Comparer l'exposant de $1-s^2$ à celui qui figure dans la définition de $I_m$, puis utiliser Q5.

#### Solution
Avec $t=\sqrt n s$ :
$$\begin{aligned}
J_n&=\sqrt n\int_0^1(1-s^2)^n\,ds\\
&=\sqrt n\,I_{2n}.
\end{aligned}$$
Comme $I_{2n}\sim\frac12\sqrt{\pi/n}$ d'après Q5, on obtient
$$\boxed{J_n\to\frac{\sqrt{\pi}}{2}}$$

### Q7
> [!INDICATION]
> Pour $t$ fixé, vérifier que $1-t^2/n$ est strictement positif à partir d'un certain rang. Développer alors le logarithme de $u_n(t)$.

#### Solution
Soit $t\ge0$ fixé. Pour $n>t^2$, on a $u_n(t)=(1-t^2/n)^n>0$. Le développement $\ln(1-y)=-y+O(y^2)$ en 0 donne
$$\begin{aligned}
\ln u_n(t)&=n\ln\left(1-\frac{t^2}{n}\right)\\
&=-t^2+O\left(\frac1n\right)\to-t^2.
\end{aligned}$$
Par continuité de l'exponentielle, $(u_n)$ converge simplement sur $\mathbb R_+$ vers $u:t\mapsto e^{-t^2}$.

> [!PIEGE]
> Pour $n=t^2$, on a $u_n(t)=0$ et son logarithme n'est pas défini. Il suffit de considérer les entiers $n>t^2$ pour calculer la limite.

### Q8
> [!INDICATION]
> Comparer l'exponentielle à sa tangente en 0. Appliquer l'inégalité à $x=-t^2/n$, puis élever à la puissance $n$ sur $[0,\sqrt n]$.

#### Solution
L'exponentielle est convexe et sa tangente en 0 a pour équation $y=1+x$. Ainsi $e^x\ge1+x$ pour tout réel $x$. Pour $0\le t\le\sqrt n$, on a $0\le 1-\frac{t^2}{n}\le e^{-t^2/n}$, donc
$$u_n(t)=\left(1-\frac{t^2}{n}\right)^n\le e^{-t^2}.$$
Pour $t>\sqrt n$, $u_n(t)=0$. Ainsi, pour tout $t\in\mathbb R_+$,
$$\boxed{0\le u_n(t)\le e^{-t^2}}$$

### Q9
> [!INDICATION]
> $J_n=\int_0^{+\infty}u_n$ ; appliquer le théorème de convergence dominée avec la domination de Q8.

> [!INDICATION]
> Après avoir utilisé Q6, exploiter la parité de l'intégrande de $K$. Chercher un changement d'échelle qui transforme $t^2/2$ en $s^2$.

#### Solution
La fonction $t\mapsto e^{-t^2/2}$ est continue et intégrable sur $\mathbb R$ car elle est négligeable devant $e^{-|t|/2}$ aux deux infinis. Ainsi $K$ converge.

Chaque $u_n$ est continue sur $[0,+\infty[$, les deux expressions coïncidant en $\sqrt n$. Selon Q7 et Q8, la limite simple $t\mapsto e^{-t^2}$ est aussi une majorante des $|u_n|$. Elle est continue et intégrable par comparaison à $t\mapsto e^{-t^2/2}$. Le théorème de convergence dominée, puis Q6, donnent
$$\begin{aligned}
\int_0^{+\infty}e^{-t^2}\,dt&=\lim_{n\to+\infty}\int_0^{+\infty}u_n(t)\,dt\\
&=\lim_{n\to+\infty}J_n\\
&=\frac{\sqrt\pi}{2}.
\end{aligned}$$
Par parité de l'intégrande de $K$, puis avec $t=\sqrt2\,s$,
$$\begin{aligned}
K&=\frac{2}{\sqrt{2\pi}}\int_0^{+\infty}e^{-t^2/2}\,dt\\
&=\frac{2\sqrt2}{\sqrt{2\pi}}\int_0^{+\infty}e^{-s^2}\,ds.
\end{aligned}$$
$$\boxed{K=1}$$

> [!METHODE]
> C'est le calcul classique de l'intégrale de Gauss : changement de variable pour se ramener à une intégrale sur $[0,1]$, convergence dominée, parité. Résultat à retenir : $\int_{-\infty}^{+\infty}e^{-t^2/2}dt=\sqrt{2\pi}$.

## Problème 1 — Partie III : Calcul d'une majoration (Q10–Q12)

Cette partie prépare la limite de Q17. On va majorer l'écart entre $\ln\frac{1-x}{1+x}$ et $-2x$ sur tout l'intervalle $[0,1/2]$.

Si $g$ est de classe $C^1$ et si $g(0)=0$, on peut écrire $g(x)=\int_0^x g'(s)\,ds$ et majorer l'intégrande en valeur absolue.

### Q10
> [!INDICATION]
> Prendre le logarithme de l'égalité cherchée pour identifier $g$. Calculer $g'$ puis exprimer $g(x)$ sous forme intégrale.

> [!INDICATION]
> Sur $[0;\frac12]$, minorer $1-s^2$ pour majorer $|g(x)|$ par une constante fois $x^3$.

#### Solution
$g(x)=\ln(1-x)-\ln(1+x)+2x$, $g(0)=0$, et
$$g'(x)=-\frac{2x^2}{1-x^2}$$
donc
$$g(x)=-\int_0^x\frac{2s^2}{1-s^2}\,ds$$
Pour $0\le s\le x\le\frac12$ : $\frac{2s^2}{1-s^2}\le\frac{8s^2}{3}$, d'où $|g(x)|\le\frac{8}{9}x^3$. Pour tout $x\in\left[0;\tfrac12\right]$, avec $M=\frac89$ :
$$\boxed{\frac{1-x}{1+x}=e^{-2x+g(x)}}$$
$$\boxed{|g(x)|\le Mx^3}$$

> [!METHODE]
> Pour obtenir une majoration valable sur tout un intervalle, on peut borner la dérivée du reste sur cet intervalle, puis intégrer cette borne.

### Q11
> [!INDICATION]
> Écrire le quotient $\binom{2n}{k}/\binom{2n}{n}$ comme un produit de quotients de coefficients binomiaux consécutifs.

> [!INDICATION]
> Le mettre sous la forme avec $\frac{n}{k}$ et les facteurs $\frac{1-i/n}{1+i/n}$ (forme qui se prête à Q10).

#### Solution
$$\begin{aligned}
\frac{a_{k,n}}{a_{n,n}}&=\frac{\binom{2n}{k}}{\binom{2n}{n}}\\
&=\prod_{i=1}^{k-n}\frac{\binom{2n}{n+i}}{\binom{2n}{n+i-1}}\\
&=\prod_{i=1}^{k-n}\frac{n+1-i}{n+i}.
\end{aligned}$$
Isolons $n$ au numérateur et $k$ au dénominateur. Il reste les facteurs $n-i$ au numérateur et $n+i$ au dénominateur pour $1\le i\le k-n-1$. En divisant chacun par $n$, on obtient
$$\boxed{\frac{a_{k,n}}{a_{n,n}}=\frac{n}{k}\prod_{i=1}^{k-n-1}\frac{1-\frac{i}{n}}{1+\frac{i}{n}}}$$

### Q12
> [!INDICATION]
> Appliquer Q10 à chaque facteur $\frac{1-i/n}{1+i/n}$ du produit de Q11 (vérifier que $\frac{i}{n}\le\frac12$ grâce à la borne $k\le\frac{3n}{2}+1$).

> [!INDICATION]
> Sommer les $-2i/n$, puis borner chaque $|g(i/n)|$ en utilisant la plus grande valeur de $i$.

#### Solution
Posons $m=k-n-1$. Les bornes sur $k$ donnent $0\le m\le n/2$. Ainsi $0\le i/n\le1/2$ pour $1\le i\le m$.

D'après Q10, on a $\frac{1-i/n}{1+i/n}=e^{-2i/n+g(i/n)}$ et $|g(i/n)|\le M i^3/n^3$. Avec $\sum_{i=1}^m i=m(m+1)/2$, le produit de Q11 devient
$$\begin{aligned}
\frac{a_{k,n}}{a_{n,n}}&=\frac{n}{k}e^{b_{k,n}}e^{-\frac{2}{n}\sum_{i=1}^m i}\\
&=\frac{n}{k}e^{b_{k,n}}e^{-\frac{(k-n-1)(k-n)}{n}}
\end{aligned}$$
où $b_{k,n}=\sum_{i=1}^m g(i/n)$ vérifie $|b_{k,n}|\le\frac{M}{n^3}\sum_{i=1}^m i^3\le\frac{M}{n^3}(k-n-1)^4$ :
$$\boxed{\frac{a_{k,n}}{a_{n,n}}=\frac{n}{k}\,e^{b_{k,n}}\,e^{-\frac{1}{n}(k-n-1)(k-n)}}$$
$$\boxed{|b_{k,n}|\le\frac{M}{n^3}(k-n-1)^4}$$

> [!PIEGE]
> La plage $k\le\frac{3n}{2}+1$ sert exactement à garantir $i/n\le\frac12$ : c'est le domaine de validité de Q10. Ne pas l'oublier dans la rédaction.

## Problème 1 — Partie IV : Vers le théorème de Moivre-Laplace (Q13–Q17)

Cette partie interprète $a_{k,n}$ comme valeur d'un escalier $h_n$ associé à la loi binomiale centrée réduite, et conclut à la convergence simple vers la gaussienne.

**Rappel de cours.** Si $X\sim\mathcal B(n,p)$, $\mathbb E[X]=np$, $\operatorname{Var}(X)=np(1-p)$.

Pour une variable aléatoire $X$ de variance finie et $a,b$ réels, $\mathbb E[aX+b]=a\mathbb E[X]+b$ et $\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$.

### Q13
> [!INDICATION]
> La loi de $Z_n$ se lit sur celle de $X_n$ : quelles valeurs prend $Z_n$, avec quelles probabilités ?

> [!INDICATION]
> Espérance et variance de $X_n\sim\mathcal B(2n,\frac12)$, puis formules de passage de $X_n$ à $Z_n$.

#### Solution
$Z_n$ prend les valeurs $t_{k,n}=\frac{2k-2n}{\sqrt{2n}}$, $k\in\llbracket0,2n\rrbracket$, avec $P(Z_n=t_{k,n})=\binom{2n}{k}2^{-2n}$. De plus $\mathbb E[X_n]=n$, $\operatorname{Var}(X_n)=\frac n2$, donc
$$\begin{aligned}
\operatorname{Var}(Z_n)&=\frac{4}{2n}\cdot\frac n2\\
&=1
\end{aligned}$$
$$\boxed{\mathbb E[Z_n]=0}$$
$$\boxed{\operatorname{Var}(Z_n)=1}$$

### Q14
> [!INDICATION]
> Pour $n=2$ : calculer les $t_{k,2}$ et les hauteurs $\frac{\sqrt4}{2}P(X_2=k)=\binom4k/16$ sur chaque $J_{k,2}$.

#### Solution
Pour $n=2$, on a $t_{k,2}=k-2$ et $J_{k,2}=\left[k-\frac52;k-\frac32\right[$ pour $0\le k\le4$. Sur chaque intervalle, $h_2$ vaut $P(X_2=k)=\binom4k/16$.

De gauche à droite, les hauteurs sont $\frac1{16},\frac14,\frac38,\frac14,\frac1{16}$. La fonction est nulle ailleurs. Le point plein indique une borne incluse et le point creux une borne exclue.

```text
                              h₂(t)
                                ↑
 3/8                        ●───┼───○
                                │
 1/4                ●───────○   │   ●───────○
                                │
                                │
1/16        ●───────○           │           ●───────○
   0  ←─────○                   ┼                   ●─────→ t
          -2,5    -1,5    -0,5  0  0,5     1,5     2,5
```

### Q15
> [!INDICATION]
> Combien de valeurs distinctes la fonction $h_n$ peut-elle prendre au plus ?

> [!INDICATION]
> Comparer deux hauteurs consécutives à l'aide de leur quotient. Vérifier quelles extrémités du palier maximal sont incluses.

#### Solution
La fonction $h_n$ prend un nombre fini de valeurs, à savoir 0 et les $a_{k,n}$ sur les intervalles $J_{k,n}$. Elle atteint donc son maximum. Pour $0\le k<2n$,
$$\frac{a_{k+1,n}}{a_{k,n}}=\frac{2n-k}{k+1}.$$
Ce quotient est strictement supérieur à 1 si $k<n$ et strictement inférieur à 1 si $k\ge n$. Ainsi
$$\boxed{\max_{\mathbb R}h_n=a_{n,n}}$$
et ce maximum est atteint exactement sur
$$J_{n,n}=\left[-\frac{1}{\sqrt{2n}};\frac{1}{\sqrt{2n}}\right[.$$

### Q16
> [!INDICATION]
> La réunion des $J_{k,n}$ disjoints est un intervalle dont le bord droit tend vers $+\infty$ : pour $x>0$ fixé, $x$ finit par être dedans.

> [!INDICATION]
> Si $x\in J_{k_n,n}$, alors $|x-t_{k_n,n}|\le \frac{1}{\sqrt{2n}}$ ; utiliser $t_{k,n}=\frac{2(k-n)}{\sqrt{2n}}$ pour les équivalents.

#### Solution
Pour $x>0$ fixé, choisissons $n_0$ tel que $\sqrt{2n_0}>x$.

Pour tout $n\ge n_0$, la réunion des $J_{k,n}$ contient $x$, donc il existe $k_n$ avec $x\in J_{k_n,n}$.

Alors $|x-t_{k_n,n}|\le \frac{1}{\sqrt{2n}}\to0$, donc $t_{k_n,n}\to x$. Comme $k_n-n=\frac{\sqrt{2n}}{2}t_{k_n,n}$ :
$$\boxed{k_n-n\sim\frac{x\sqrt{2n}}{2}}$$
$$\boxed{t_{k_n,n}\sim x}$$
$$\boxed{k_n\sim n}$$

### Q17
> [!INDICATION]
> Vérifier l'égalité demandée aux centres des intervalles. Traiter $x=0$ séparément. Pour $x\ne0$, reprendre la preuve de Q16 afin de repérer l'intervalle qui contient $x$.

> [!INDICATION]
> Si l'indice obtenu est inférieur à $n$, utiliser la symétrie des coefficients binomiaux pour appliquer Q12. Quelle est la limite de chacun des facteurs ?

#### Solution
$h_n(t_{k,n})=\frac{\sqrt{2n}}{2}P(X_n=k)=\frac{\sqrt{2n}}{2}\binom{2n}{k}2^{-2n}=a_{k,n}$.

Pour $x=0$, on a $h_n(0)=a_{n,n}\to1/\sqrt{2\pi}$ d'après Q5.

Fixons $x\ne0$. La réunion des $J_{k,n}$ contient $x$ dès que $\sqrt{2n}>|x|$. Pour l'unique indice $k_n$ tel que $x\in J_{k_n,n}$, on a, comme en Q16,
$$|t_{k_n,n}-x|\le\frac{1}{\sqrt{2n}}.$$
Posons $j_n=n+|k_n-n|$. Par symétrie des coefficients binomiaux, $h_n(x)=a_{k_n,n}=a_{j_n,n}$. Or
$$j_n-n=\frac{\sqrt{2n}}2|t_{k_n,n}|\sim\frac{|x|\sqrt{2n}}2.$$
Ainsi $j_n\sim n$ et $1\le j_n-n\le n/2+1$ pour $n$ assez grand. Q12 donne alors
$$\begin{aligned}
h_n(x)&=a_{j_n,n}\\
&=a_{n,n}\cdot\frac{n}{j_n}\cdot e^{b_{j_n,n}}\cdot e^{-\frac{1}{n}(j_n-n-1)(j_n-n)}
\end{aligned}$$
D'après Q5, $a_{n,n}\to 1/\sqrt{2\pi}$ et, d'après l'équivalent précédent, $n/j_n\to1$. De plus,
$$|b_{j_n,n}|\le\frac{M}{n^3}(j_n-n-1)^4=O(n^{-1})$$
et
$$\frac{(j_n-n-1)(j_n-n)}{n}=\frac{(j_n-n)^2}{n}-\frac{j_n-n}{n}\longrightarrow\frac{x^2}{2}.$$
Par continuité de l'exponentielle, on obtient donc pour tout $x\in\mathbb R$
$$\boxed{h_n(x)\to\frac{1}{\sqrt{2\pi}}e^{-x^2/2}}$$
$(h_n)$ converge simplement sur $\mathbb R$ vers la densité de $\mathcal N(0,1)$ : c'est l'étape clé du théorème de Moivre-Laplace énoncé en fin de problème.

> [!METHODE]
> La hauteur d'un palier est la probabilité correspondante divisée par sa largeur $2/\sqrt{2n}$. Aux points de saut, les intervalles sont fermés à gauche et ouverts à droite. La symétrie porte sur les coefficients binomiaux et ne permet donc pas d'affirmer que $h_n$ est paire.

## Problème 2 — Partie I : Matrices de rang 1 (Q18–Q23)

**Rappel de cours.** Le rang d'une matrice est la dimension de l'espace engendré par ses colonnes. Pour deux colonnes $X,Y$ de même taille, $\operatorname{tr}(XY^T)=Y^TX$. Une matrice est diagonalisable si et seulement si elle admet un polynôme annulateur scindé à racines simples.

### Q18
> [!INDICATION]
> Toutes les colonnes de $A$ sont dans $\operatorname{Im}A$, de dimension 1 : elles sont proportionnelles à un vecteur non nul $X$.

#### Solution
Soit $X$ une colonne non nulle de $A$.

Chaque colonne $A_j$ de $A$ s'écrit $A_j=y_jX$, donc $A=XY^T$ avec $Y=(y_1,\dots,y_n)^T\ne0$ :
$$\boxed{A=XY^T}$$

### Q19
> [!INDICATION]
> Les colonnes de $XY^T$ sont proportionnelles à $X$ ; la matrice est non nulle car $X,Y\ne0$.

#### Solution
$XY^T\ne0$ (il existe $i,j$ avec $x_iy_j\ne0$) et $\operatorname{rg}(XY^T)\le1$ (colonnes dans $\operatorname{Vect}(X)$), donc
$$\boxed{\operatorname{rg}(XY^T)=1}$$

### Q20
> [!INDICATION]
> Calculer $A^2=XY^TXY^T$ en faisant apparaître le scalaire $Y^TX$, et reconnaître $\operatorname{tr}(XY^T)$.

#### Solution
$$\begin{aligned}
A^2&=X(Y^TX)Y^T\\
&=(Y^TX)\,XY^T\\
&=\operatorname{tr}(A)\,A
\end{aligned}$$
$$\boxed{A^2=\operatorname{tr}(A)\,A}$$

### Q21
> [!INDICATION]
> Récurrence immédiate à partir de Q20.

#### Solution
Initialisation $k=1$ ; si $A^k=(\operatorname{tr}A)^{k-1}A$, alors $A^{k+1}=(\operatorname{tr}A)^{k-1}A^2=(\operatorname{tr}A)^kA$ :
$$\boxed{A^k=(\operatorname{tr}A)^{k-1}A\quad(k\ge1)}$$

### Q22
> [!INDICATION]
> Distinguer les cas $\operatorname{tr}A=0$ et $\operatorname{tr}A\ne0$ dans la formule de Q21. Utiliser le fait que $A$ est non nulle.

#### Solution
Si $\operatorname{tr}A=0$, $A^2=0$ : nilpotente. Si $\operatorname{tr}A\ne0$, Q21 donne $A^k=(\operatorname{tr}A)^{k-1}A\ne0$ pour tout $k$ : non nilpotente.
$$\boxed{A\text{ nilpotente}\iff\operatorname{tr}A=0}$$

### Q23
> [!INDICATION]
> Quel polynôme annulateur fournit Q20 ? Examiner ses racines, puis se demander ce que serait une matrice diagonale de carré nul.

#### Solution
D'après Q20, le polynôme $X(X-\operatorname{tr}A)$ annule $A$. Si $\operatorname{tr}A\ne0$, ce polynôme est scindé à racines simples, donc $A$ est diagonalisable.

Si $\operatorname{tr}A=0$, alors $A^2=0$. Si $A$ était diagonalisable, elle serait semblable à une matrice diagonale de carré nul, donc nulle, ce qui contredirait $\operatorname{rg}A=1$.
$$\boxed{A\text{ diagonalisable}\iff\operatorname{tr}A\ne0}$$

## Problème 2 — Partie II : Matrices de Householder (Q24–Q32)

**Rappel de cours** : $P_V=\frac{VV^T}{\|V\|^2}$ est le projecteur orthogonal sur $\operatorname{Vect}(V)$ ; $Q_V=I-2P_V$ est la symétrie orthogonale par rapport à $\operatorname{Vect}(V)^\perp$ ; une matrice symétrique a des sous-espaces propres orthogonaux ; $P^TAP=D$ avec $P$ formée de vecteurs propres orthonormés.

### Q24
> [!INDICATION]
> Calculer $B^2$ pour $A=\frac13B$ en distinguant les termes diagonaux des autres coefficients.

#### Solution
$B=\begin{pmatrix}1&-2&2\\-2&1&2\\2&2&1\end{pmatrix}$ est symétrique. Ses lignes sont deux à deux orthogonales (produits scalaires $-2-2+4$, $2-4+2$ et $-4+2+2$) et de norme 3. Ainsi $B^2=BB^T=9I_3$, donc $A^2=I_3$. Un polynôme annulateur est
$$\boxed{X^2-1}$$

### Q25
> [!INDICATION]
> Utiliser Q24 pour restreindre les valeurs propres possibles. Que donne la trace pour leurs multiplicités ?

> [!INDICATION]
> Résoudre $(A-I)X=0$ et $(A+I)X=0$.

#### Solution
D'après Q24, $X^2-1$ annule $A$ et est scindé à racines simples. Ainsi $A$ est diagonalisable et ses valeurs propres appartiennent à $\{-1,1\}$.

Leur somme avec multiplicité vaut $\operatorname{tr}A=1$. Le spectre est donc $\{-1,1\}$, avec $1$ double et $-1$ simple.

Pour $W=(1,1,-1)^T$, on lit sur la matrice que $A-I_3=-\frac23WW^T$. Ainsi $AX=X$ équivaut à $W^TX=0$ et $AW=-W$ puisque $W^TW=3$. On obtient
$$\begin{aligned}
E_1&=\{(x,y,z)^T\in\mathbb R^3\mid z=x+y\}\\
&=\operatorname{Vect}\big((1,0,1)^T,(0,1,1)^T\big).
\end{aligned}$$
$$E_{-1}=\operatorname{Vect}\big((1,1,-1)^T\big)$$
Les vecteurs propres sont les vecteurs non nuls de ces deux espaces.

### Q26
> [!INDICATION]
> $A$ est symétrique : produit scalaire des vecteurs directeurs de $E_1$ et $E_{-1}$.

#### Solution
$(1,0,1)\cdot(1,1,-1)=0$ et $(0,1,1)\cdot(1,1,-1)=0$ :
$$\boxed{E_1\perp E_{-1}}$$

### Q27
> [!INDICATION]
> Orthonormaliser $( (1,0,1),(0,1,1) )$ par Gram-Schmidt, normaliser $(1,1,-1)$, assembler $P$.

#### Solution
On normalise $(1,0,1)^T$ pour obtenir $e_1$. En retranchant à $(0,1,1)^T$ sa projection sur $\operatorname{Vect}(e_1)$, on trouve $\frac12(-1,2,1)^T$. Après normalisation de ce vecteur et d'un générateur de $E_{-1}$, on a
$$e_1=\frac{1}{\sqrt2}\begin{pmatrix}1\\0\\1\end{pmatrix}$$
$$e_2=\frac{1}{\sqrt6}\begin{pmatrix}-1\\2\\1\end{pmatrix}$$
$$e_3=\frac{1}{\sqrt3}\begin{pmatrix}1\\1\\-1\end{pmatrix}$$
Ces trois vecteurs propres forment une base orthonormée d'après Q26 et la construction de Gram-Schmidt. En les prenant pour colonnes, on obtient
$$P=\begin{pmatrix}\frac{1}{\sqrt2}&-\frac{1}{\sqrt6}&\frac{1}{\sqrt3}\\0&\frac{2}{\sqrt6}&\frac{1}{\sqrt3}\\\frac{1}{\sqrt2}&\frac{1}{\sqrt6}&-\frac{1}{\sqrt3}\end{pmatrix}\in O_3(\mathbb R)$$
$$P^TAP=D$$
avec
$$D=\begin{pmatrix}1&0&0\\0&1&0\\0&0&-1\end{pmatrix}$$

### Q28
> [!INDICATION]
> Examiner l'action de $A$ sur chacun des deux sous-espaces orthogonaux de Q26.

#### Solution
$A$ fixe le plan $E_1:\ x+y-z=0$ et envoie $(1,1,-1)$ sur son opposé : c'est la **symétrie orthogonale (réflexion) par rapport au plan** $x+y-z=0$.

### Q29
> [!INDICATION]
> $P_VX=\frac{V^TX}{\|V\|^2}V$ est toujours colinéaire à $V$, et $P_VV=V$ ; le noyau se lit sur $V^TX=0$.

#### Solution
Pour tout $X$, on a $P_VX=\frac{V^TX}{\|V\|^2}V$. L'image est donc incluse dans $\operatorname{Vect}(V)$ et elle contient $V$ puisque $P_VV=V$.

Comme $V\ne0$, on a aussi $P_VX=0\iff V^TX=0\iff X\in\operatorname{Vect}(V)^\perp$. Ainsi
$$\boxed{\operatorname{Im}P_V=\operatorname{Vect}(V)}$$
$$\boxed{\ker P_V=\operatorname{Vect}(V)^\perp}$$

### Q30
> [!INDICATION]
> Vérifier $P_V^2=P_V$ et $P_V^T=P_V$ : c'est un projecteur orthogonal. Rang et trace ?

#### Solution
D'après Q29, $P_V$ fixe $V$ et donc tout vecteur de son image. Ainsi $P_V^2=P_V$. Son noyau étant l'orthogonal de son image, $P_V$ est le **projecteur orthogonal sur** $\operatorname{Vect}(V)$.

On a aussi $P_V^T=P_V$ car $(VV^T)^T=VV^T$. L'image est une droite, d'où
$$\boxed{\operatorname{rg}P_V=1}$$
$$\begin{aligned}
\operatorname{tr}P_V&=\frac{\operatorname{tr}(VV^T)}{\|V\|^2}\\
&=1
\end{aligned}$$

### Q31
> [!INDICATION]
> $Q_V=I-2P_V$ : symétrie évidente ; pour l'orthogonalité, développer $(I-2P_V)^2$ avec $P_V^2=P_V$.

#### Solution
$Q_V^T=Q_V$ et $Q_V^TQ_V=(I-2P_V)^2=I-4P_V+4P_V^2=I$ :
$$\boxed{Q_V\text{ symétrique orthogonale}}$$

### Q32
> [!INDICATION]
> Évaluer $Q_V$ sur $V$ et sur un vecteur de $V^\perp$.

#### Solution
$Q_VV=-V$ et $Q_VX=X$ pour $X\in V^\perp$ : $Q_V$ est la **symétrie orthogonale par rapport à l'hyperplan** $\operatorname{Vect}(V)^\perp$.

## Problème 2 — Partie III : Factorisation QR (Q33–Q38)

**Rappel de cours.** Pour $U\ne V$ de même norme, l'ensemble des points équidistants de $U$ et $V$ est l'hyperplan médiateur, orthogonal à $U-V$. Si $U=V$, tous les points conviennent. Une matrice orthogonale conserve les normes. Pour obtenir QR, on annule successivement les coefficients situés sous la diagonale de chaque colonne.

### Q33
> [!INDICATION]
> Développer $\|X-U\|^2-\|X-V\|^2$. Les termes en $\|X\|^2$ s'annulent dans la différence. Utiliser ensuite $\|U\|=\|V\|$.

#### Solution
$$\begin{aligned}
\|X-U\|^2-\|X-V\|^2&=-2\langle X,U-V\rangle+(\|U\|^2-\|V\|^2)\\
&=-2\langle X,U-V\rangle
\end{aligned}$$
donc $\|X-U\|=\|X-V\|\iff X\in D^\perp$ :
$$\boxed{D^\perp=\{X:\|X-U\|=\|X-V\|\}}$$

### Q34
> [!INDICATION]
> Décomposer $U$ sur $D\oplus D^\perp$ en écrivant $U=\alpha(U-V)+W$ ; utiliser Q33 (ou le produit scalaire) pour identifier.

#### Solution
$$U=\frac{U-V}{2}+\frac{U+V}{2}$$
et $\langle U+V,U-V\rangle=\|U\|^2-\|V\|^2=0$, donc $\frac{U+V}{2}\in D^\perp$ :
$$\boxed{U=\underbrace{\frac{U-V}{2}}_{\in D}+\underbrace{\frac{U+V}{2}}_{\in D^\perp}}$$

### Q35
> [!INDICATION]
> D'après Q34, la projection de $U$ sur $D=\operatorname{Vect}(U-V)$ vaut $\frac{U-V}{2}$ ; conclure avec $Q_{U-V}=I-2P_{U-V}$.

#### Solution
$P_{U-V}U=\frac{U-V}{2}$, donc
$$\begin{aligned}
Q_{U-V}U&=U-2\cdot\frac{U-V}{2}\\
&=V
\end{aligned}$$
$$\boxed{Q_{U-V}U=V}$$

> [!METHODE]
> Résultat clé de Householder : deux vecteurs de même norme, non colinéaires, sont échangés par la symétrie d'hyperplan médiateur $Q_{U-V}$.

### Q36
> [!INDICATION]
> Commencer par le cas des vecteurs colinéaires, y compris si l'un d'eux est nul. Dans les autres cas, ramener les deux vecteurs à la même norme avant d'appliquer Q35.

#### Solution
Si $\widetilde U$ et $\widetilde V$ sont colinéaires, $Q=I_n$ convient. Cela inclut le cas où l'un des vecteurs est nul, car la famille est alors liée.

Sinon, les deux vecteurs sont non nuls. Posons $U=\widetilde U$ et
$$V=\frac{\|\widetilde U\|}{\|\widetilde V\|}\widetilde V.$$
Les vecteurs $U$ et $V$ sont non colinéaires et de même norme. La matrice $Q=Q_{U-V}$ est orthogonale par Q31 et vérifie $Q\widetilde U=V$ par Q35. Ce vecteur est colinéaire à $\widetilde V$. Ainsi
$$\boxed{\forall \widetilde U,\widetilde V\in M_{n,1}(\mathbb R),\ \exists Q\in O_n(\mathbb R),\ Q\widetilde U\text{ et }\widetilde V\text{ sont colinéaires}}$$

### Q37
> [!INDICATION]
> Appliquer Q36 à la première colonne $A_1$ de $A$ et à $V=\|A_1\|e_1$ ; utiliser la conservation de la norme pour avoir $Q_1A_1=\alpha e_1$. Cas $A_1=0$ : $Q_1=I$.

#### Solution
Notons $A_1$ la première colonne de $A$ et $e_1$ le premier vecteur de la base canonique de $\mathbb R^n$.

Si $A_1\ne0$, Q36 fournit $Q_1$ orthogonale avec $Q_1A_1$ colinéaire à $e_1$.

On a donc $Q_1A_1=\alpha e_1$ avec $|\alpha|=\|A_1\|$ par conservation de la norme.

Si $A_1=0$, $Q_1=I_n$, $\alpha=0$. Dans les deux cas, on obtient
$$Q_1A=\begin{pmatrix}\alpha & * \\ \mathbf{0} & C\end{pmatrix}$$
avec $C\in M_{n-1}(\mathbb R)$.

### Q38
> [!INDICATION]
> Récurrence sur $n$ : Q37 décoince la première colonne, l'hypothèse de récurrence traite le bloc $C$, et on remonte avec une matrice diagonale par blocs.

#### Solution
Pour $n=1$, on prend $Q=(1)$. Soit $n\ge2$. Supposons le résultat vrai en taille $n-1$. D'après Q37, il existe $Q_1$ orthogonale telle que
$$Q_1A=\begin{pmatrix}\alpha&*\\\mathbf0&C\end{pmatrix}.$$
Par hypothèse de récurrence, il existe $\tilde Q\in O_{n-1}(\mathbb R)$ telle que $\tilde QC$ soit triangulaire supérieure. Alors $Q=\begin{pmatrix}1&0\\0&\tilde Q\end{pmatrix}Q_1$ est orthogonale comme produit de deux matrices orthogonales, et
$$QA=\begin{pmatrix}\alpha&*\\\mathbf0&\tilde QC\end{pmatrix}$$
est triangulaire supérieure. La récurrence est établie. En posant $R=QA$ et en utilisant $Q^TQ=I_n$, on obtient
$$\boxed{A=Q^TR}$$

> [!METHODE]
> À l'étape $j$, on travaille sur les lignes $j$ à $n$. Une réflexion de Householder, ou l'identité si les zéros sont déjà en place, annule les coefficients sous le terme diagonal de la colonne $j$. Les colonnes précédentes restent inchangées car elles sont déjà nulles sur ces lignes.

## Bilan

**Méthodes à retenir** :

- **Intégrales de Wallis** : IPP « dériver la puissance » → récurrence $I_{m+2}=\frac{m+2}{m+3}I_m$ (Q2) ; encadrement par monotonie pour obtenir l'équivalent de Wallis $a_{n,n}\to\frac{1}{\sqrt{2\pi}}$ (Q4–Q5).
- **Intégrale de Gauss**. Le changement de variable de Q6 donne $J_n=\sqrt n\,I_{2n}\to\sqrt\pi/2$. La limite simple $t\mapsto e^{-t^2}$ (Q7) domine les $u_n$ (Q8). La convergence dominée et le changement de variable $t=\sqrt2\,s$ donnent alors $K=1$ (Q9).
- **Majoration par forme intégrale**. En intégrant $g'$ entre 0 et $x$, on obtient $|g(x)|\le Mx^3$ (Q10). Dans le produit de Q11, les restes s'additionnent dans l'exposant. On contrôle ainsi le facteur multiplicatif $e^{b_{k,n}}$ de Q12.
- **Convergence vers la gaussienne**. Tout réel fixé $x$ appartient à un unique intervalle $J_{k_n,n}$ pour $n$ assez grand (Q16–Q17). Q5 et Q12 permettent alors de conclure que $h_n(x)\to\frac{1}{\sqrt{2\pi}}e^{-x^2/2}$.
- **Rang 1** : $A=XY^T$, $A^2=\operatorname{tr}(A)A$, $A^k=(\operatorname{tr}A)^{k-1}A$ ; nilpotente $\iff\operatorname{tr}A=0$, diagonalisable $\iff\operatorname{tr}A\ne0$ (Q18–Q23).
- **Householder** : $P_V$ projecteur sur $\operatorname{Vect}(V)$, $Q_V=I-2P_V$ symétrie par rapport à $V^\perp$ (Q29–Q32) ;
  $Q_{U-V}U=V$ si $U\ne V$ et $\|U\|=\|V\|$ (Q33–Q36) ; envoi d'une colonne sur un multiple de $e_1$ (Q37) et factorisation $A=Q^TR$ par récurrence (Q38).

**Pré-requis à revoir** : IPP et changements de variable, convergence dominée, DL usuels, loi binomiale (espérance, variance), rang/trace/polynômes annulateurs, réduction des endomorphismes symétriques, projecteurs et symétries orthogonales, récurrence sur la dimension.

**Questions classiques transposables à d'autres sujets** : Q2 (récurrence de Wallis), Q4–Q5 (équivalent de Wallis), Q6 + Q9 (intégrale de Gauss par convergence dominée), Q10 (reste de DL sous forme intégrale), Q17 (convergence d'un escalier binomial vers la gaussienne), Q20–Q23 (algèbre des matrices de rang 1), Q24–Q28 (exemple de réflexion matricielle), Q35–Q38 (méthode de Householder et QR).
