# CCINP PSI — Maths 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Mathématiques du concours CCINP, filière PSI, session 2022 (durée 4 h, **calculatrices interdites**). Le sujet comporte **deux problèmes indépendants**, 38 questions au total.

**Problème 1 — Intégrales de Gauss et théorème de Moivre-Laplace (Q1–Q17)**. Thèmes : intégrales de Wallis $I_m=\int_0^1(1-t^2)^{m/2}dt$ (Q1–Q5), intégrale de Gauss $K$ par convergence dominée (Q6–Q9), majoration fine de $\frac{1-x}{1+x}$ par développement limité intégral (Q10–Q12), puis convergence simple d'un escalier de probabilités binomiales vers la densité gaussienne (Q13–Q17). Le problème se conclut par l'énoncé du théorème de Moivre-Laplace : pour $a<b$,
$$\lim_{n\to+\infty}P(a\le Z_n\le b)=\int_a^b\frac{e^{-t^2/2}}{\sqrt{2\pi}}\,dt$$
**Problème 2 — Factorisation QR (Q18–Q38)**. Thèmes : matrices de rang 1 et trace (Q18–Q23), exemple de matrice de Householder en dimension 3 (Q24–Q28), symétries orthogonales (Q29–Q32), existence de la factorisation QR par récurrence (Q33–Q38).

**Notions du programme mobilisées** : intégration par parties, changement de variable, sommes télescopiques, convexité de l'exponentielle, convergence simple et convergence dominée, développements limités, lois usuelles (binomiale, normale), variables aléatoires (espérance, variance), rang, trace, polynôme minimal, diagonalisation, matrices symétriques et orthogonales, projecteurs et symétries orthogonales, récurrence sur la taille.

**Difficulté et gestion du temps** : 4 h pour deux problèmes ; les questions courtes mais décisives sont Q1–Q5 (Wallis), Q8–Q9 (domination, valeur de $K$), Q20–Q23 (rang 1), Q29–Q32 (Householder), Q35 (calcul direct $Q_{U-V}U=V$) et Q38 (récurrence). Les questions plus longues : Q10 (forme intégrale de $g$), Q12 (application de Q10 au produit de Q11), Q17 (synthèse de Q5, Q12, Q16). **Questions à ne pas manquer** : Q2, Q4–Q6, Q9 ($K=1$), Q20–Q23, Q24 ($A^2=I$), Q31–Q32, Q35–Q38.

**Notations retenues** (l'extraction textuelle du sujet laisse plusieurs formules partiellement illisibles ; on adopte les définitions cohérentes avec l'ensemble des questions — limite signalée dans la revue) : pour $n\in\mathbb N^*$, $k\in\llbracket0,2n\rrbracket$,
$$a_{k,n}=\frac{\sqrt{2n}}{2^{2n+1}}\binom{2n}{k}$$
$I_m=\int_0^1(1-t^2)^{m/2}\,dt$, $X_n\sim\mathcal B(2n,\frac12)$, $Z_n=\frac{2X_n-2n}{\sqrt{2n}}$, $t_{k,n}=\frac{2k-2n}{\sqrt{2n}}$, $J_{k,n}=\left]t_{k,n}-\frac{1}{\sqrt{2n}};t_{k,n}+\frac{1}{\sqrt{2n}}\right[$, $h_n(t)=\frac{\sqrt{2n}}{2}P(X_n=k)$ sur $J_{k,n}$ (0 sinon).

## Problème 1 — Partie I : Convergence d'une suite (Q1–Q5)

Cette partie établit la récurrence de Wallis et l'encadrement qui fera converger $a_{n,n}$. **Rappel de cours** : pour $t\in[0,1]$, $0\le 1-t^2\le 1$ ; l'IPP sur $\int_0^1(1-t^2)^{(m+2)/2}dt$ avec $u=(1-t^2)^{(m+2)/2}$, $dv=dt$ fait apparaître $I_m-I_{m+2}$. Avec $t=\sin\theta$, $I_m=\int_0^{\pi/2}\cos^{m+1}\theta\,d\theta$.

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
> Pour une intégrale de Wallis $I_m=\int_0^1(1-t^2)^{m/2}dt$ (ou $\int_0^{\pi/2}\cos^p$), l'IPP « dériver la puissance, intégrer $dt$ » fait apparaître $I_m-I_{m+2}$ et donne la récurrence.

### Q3
> [!INDICATION]
> Itérer la récurrence de Q2 depuis $I_0=1$ pour $I_{2n}$, et depuis $I_1=\frac\pi4$ pour $I_{2n-1}$ ; exprimer le résultat avec $\binom{2n}{n}$.

> [!INDICATION]
> Substituez $a_{n,n}=\frac{\sqrt{2n}}{2}\cdot\frac{\binom{2n}{n}}{2^{2n}}$ pour conclure.

#### Solution
Avec $t=\sin\theta$, $I_m=\int_0^{\pi/2}\cos^{m+1}\theta\,d\theta$, d'où
$$\begin{aligned}
I_{2n}&=\frac{(2n)!!}{(2n+1)!!}\\
&=\frac{2^{2n}(n!)^2}{(2n+1)!}\\
I_{2n-1}&=\frac{(2n-1)!!}{(2n)!!}\cdot\frac{\pi}{2}\\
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
Par encadrement, $2\pi a_{n,n}^2\to1$, donc
$$\boxed{a_{n,n}\to\frac{1}{\sqrt{2\pi}}}$$
Puis $I_{2n}=\frac{\sqrt{2n}}{2(2n+1)a_{n,n}}\sim\frac{\sqrt{2n}}{4n}\sqrt{2\pi}$ :
$$\boxed{I_{2n}\sim\frac{1}{2}\sqrt{\frac{\pi}{n}}}$$

> [!METHODE]
> C'est l'**équivalent de Wallis** : $\binom{2n}{n}\sim\frac{2^{2n}}{\sqrt{\pi n}}$, ici caché derrière $a_{n,n}\to\frac{1}{\sqrt{2\pi}}$.

## Problème 1 — Partie II : Calcul d'une intégrale de Gauss (Q6–Q9)

Cette partie relie $J_n$ à $I_n$, puis passe à la limite par convergence dominée. **Rappel de cours** : changement de variable dans une intégrale ; $1+x\le e^x$ (convexité de exp) ; théorème de convergence dominée : limite simple + domination par une fonction intégrable donnent la convergence des intégrales.

### Q6
> [!INDICATION]
> Le changement de variable $t=\sqrt n\,s$ transforme $J_n$ en $\sqrt n\,I_n$.

> [!INDICATION]
> Traiter séparément $n$ pair et $n$ impair, et utiliser Q4–Q5 pour les deux parités.

#### Solution
Avec $t=\sqrt n s$ :
$$\begin{aligned}
J_n&=\sqrt n\int_0^1(1-s^2)^{n/2}\,ds\\
&=\sqrt n\,I_n
\end{aligned}$$
Si $n=2p$ : $J_{2p}\sim\sqrt{2p}\cdot\frac12\sqrt{\pi/p}=\sqrt{\pi/2}$. Si $n=2p+1$ : Q4 donne $I_{2p-1}/I_{2p}\to1$ et la décroissance donne $I_{2p+1}\sim I_{2p}$, d'où $J_{2p+1}\sim\sqrt{2p}\,I_{2p}\to\sqrt{\pi/2}$. Donc
$$\boxed{J_n\to\sqrt{\frac{\pi}{2}}}$$

### Q7
> [!INDICATION]
> Pour $t$ fixé, écrire $u_n(t)=\exp(\frac n2\ln(1-t^2/n))$ et utiliser $\ln(1-x)\sim-x$.

#### Solution
Soit $t\ge0$ fixé. Pour $n\ge t^2$ :
$$\frac n2\ln\left(1-\frac{t^2}{n}\right)=-\frac{t^2}{2}+O\left(\frac1n\right)\to-\frac{t^2}{2}$$
donc $u_n(t)\to e^{-t^2/2}$. La suite $(u_n)$ converge simplement sur $\mathbb R_+$ vers $u:t\mapsto e^{-t^2/2}$.

> [!PIEGE]
> Ne pas écrire $(1-t^2/n)^{n/2}\to e^{-t^2/2}$ « par cours » sans justifier : c'est le DL de $\ln(1-x)$ au voisinage de 0 qui conclut, $t$ étant fixé.

### Q8
> [!INDICATION]
> Appliquer $1+x\le e^x$ à $x=-t^2/n$, puis élever à la puissance $n/2$.

#### Solution
Par convexité de exp, $e^x\ge1+x$ pour tout $x$. Pour $0\le t\le\sqrt n$, $1-\frac{t^2}{n}\le e^{-t^2/n}$ avec les deux membres positifs, donc
$$u_n(t)=\left(1-\frac{t^2}{n}\right)^{n/2}\le e^{-t^2/2}$$
Pour $t>\sqrt n$, $u_n(t)=0$. Ainsi, pour tout $t\in\mathbb R_+$ :
$$\boxed{0\le u_n(t)\le e^{-t^2/2}}$$

### Q9
> [!INDICATION]
> $J_n=\int_0^{+\infty}u_n$ ; appliquer le théorème de convergence dominée avec la domination de Q8.

> [!INDICATION]
> Conclure par Q6, puis utiliser la parité pour passer de $[0,+\infty[$ à $\mathbb R$ dans $K$.

#### Solution
$e^{-t^2/2}$ est intégrable sur $\mathbb R$ (négligeable devant $e^{-|t|/2}$), donc $K$ converge. Par convergence dominée sur $[0,+\infty[$, $J_n=\int_0^{+\infty}u_n\to\int_0^{+\infty}e^{-t^2/2}dt=\sqrt{\pi/2}$ (Q6). Par parité,
$$K=\frac{1}{\sqrt{2\pi}}\cdot2\sqrt{\frac{\pi}{2}}$$
$$\boxed{K=1}$$

> [!METHODE]
> C'est le calcul classique de l'intégrale de Gauss : changement de variable pour se ramener à une intégrale sur $[0,1]$, convergence dominée, parité. Résultat à retenir : $\int_{-\infty}^{+\infty}e^{-t^2/2}dt=\sqrt{2\pi}$.

## Problème 1 — Partie III : Calcul d'une majoration (Q10–Q12)

Cette partie prépare la limite de Q17 : un DL à l'ordre 3 de $\ln\frac{1-x}{1+x}$, écrit sous forme intégrale pour être majoré proprement. **Rappel de cours** : $\ln(1+x)=\int_0^x\frac{dt}{1+t}$ ; une fonction $C^1$ avec $g(0)=0$ s'écrit $g(x)=\int_0^x g'(t)dt$, ce qui majore $|g|$.

### Q10
> [!INDICATION]
> Poser $g(x)=\ln\frac{1-x}{1+x}+2x$ ; calculer $g'(x)$ et l'écrire sous forme intégrale.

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
> Pour majorer le reste d'un DL, l'écrire comme intégrale de sa dérivée est plus sûr que la formule de Taylor avec reste : on majore directement.

### Q11
> [!INDICATION]
> $a_{k,n}$ est proportionnel à $\binom{2n}{k}$ : écrire le quotient comme un produit télescopique $\prod\frac{n+1-i}{n+i}$.

> [!INDICATION]
> Le mettre sous la forme avec $\frac{n}{k}$ et les facteurs $\frac{1-i/n}{1+i/n}$ (forme qui se prête à Q10).

#### Solution
$$\begin{aligned}
\frac{a_{k,n}}{a_{n,n}}&=\frac{\binom{2n}{k}}{\binom{2n}{n}}\\
&=\prod_{i=1}^{k-n}\frac{n+1-i}{n+i}\\
&=\frac{n!\,n!}{k!\,(2n-k)!}
\end{aligned}$$
ce qui se réécrit aussi
$$\frac{a_{k,n}}{a_{n,n}}=\frac{n}{k}\prod_{i=1}^{k-n-1}\frac{1-\frac{i}{n}}{1+\frac{i}{n}}$$
$$\boxed{\frac{a_{k,n}}{a_{n,n}}=\frac{n}{k}\prod_{i=1}^{k-n-1}\frac{1-\frac{i}{n}}{1+\frac{i}{n}}}$$

### Q12
> [!INDICATION]
> Appliquer Q10 à chaque facteur $\frac{1-i/n}{1+i/n}$ du produit de Q11 (vérifier que $\frac{i}{n}\le\frac12$ grâce à la borne $k\le\frac{3n}{2}+1$).

> [!INDICATION]
> Sommer les $-\frac{2i}{n}$ (somme des entiers) et majorer la somme des $g(i/n)$ par $\frac{M}{n^3}\sum i^3\le\frac{M}{n^3}(k-n-1)^4$.

#### Solution
Avec $m=k-n-1$, Q10 donne $\frac{1-i/n}{1+i/n}=e^{-2i/n+g(i/n)}$, $|g(i/n)|\le M i^3/n^3$, donc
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

Cette partie interprète $a_{k,n}$ comme valeur d'un escalier $h_n$ associé à la loi binomiale centrée réduite, et conclut à la convergence simple vers la gaussienne. **Rappel de cours** : si $X\sim\mathcal B(n,p)$, $\mathbb E[X]=np$, $\operatorname{Var}(X)=np(1-p)$ ; pour une variable aléatoire $X$ et $a,b$ réels, $\mathbb E[aX+b]=a\mathbb E[X]+b$ et $\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$.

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
$t_{k,2}=k-2$ pour $k=0,\dots,4$ ; $h_2$ vaut $\binom4k/16$ sur $]k-\frac52;k-\frac32[$, soit $\frac1{16},\frac14,\frac38,\frac14,\frac1{16}$ sur $]-2{,}5;-1{,}5[,\dots,]1{,}5;2{,}5[$, et 0 ailleurs. Escalier symétrique en cloche centré en 0 :

```text
h2
3/8 |      +------+
1/4 |   +--+      +--+
1/16+--+  |      |  +--+
    +--+--+------+--+--+---> t
     -2.5 -1.5 -0.5 0.5 1.5 2.5
```

### Q15
> [!INDICATION]
> $h_n$ est nulle hors d'un intervalle borné et n'y prend que les valeurs $a_{k,n}$ : le maximum est atteint.

> [!INDICATION]
> Le coefficient binomial $\binom{2n}{k}$ est maximal en $k=n$ : en déduire la valeur du max et le lieu où il est atteint.

#### Solution
$h_n$ est nulle en dehors de la réunion bornée des $J_{k,n}$, et constante par morceaux : elle atteint son maximum, égal au plus grand des $a_{k,n}$, c'est-à-dire $a_{n,n}$. Il est atteint pour tout $t\in J_{n,n}$ :
$$\boxed{\max_{\mathbb R}h_n=a_{n,n}}$$
Il est atteint pour tout $t\in J_{n,n}$, où
$$J_{n,n}=\left]-\frac{1}{\sqrt{2n}};\frac{1}{\sqrt{2n}}\right[$$

### Q16
> [!INDICATION]
> La réunion des $J_{k,n}$ disjoints est un intervalle dont le bord droit tend vers $+\infty$ : pour $x>0$ fixé, $x$ finit par être dedans.

> [!INDICATION]
> Si $x\in J_{k_n,n}$, alors $|x-t_{k_n,n}|<\frac{1}{\sqrt{2n}}$ ; utiliser $t_{k,n}=\frac{2(k-n)}{\sqrt{2n}}$ pour les équivalents.

#### Solution
Pour $n$ assez grand (soit $n_0$ tel que $\sqrt{2n_0}>x$), $x$ appartient à la réunion des $J_{k,n}$, donc il existe $k_n$ avec $x\in J_{k_n,n}$. Alors $|x-t_{k_n,n}|<\frac{1}{\sqrt{2n}}\to0$, donc $t_{k_n,n}\to x$. Comme $k_n-n=\frac{\sqrt{2n}}{2}t_{k_n,n}$ :
$$\boxed{k_n-n\sim\frac{x\sqrt{2n}}{2}}$$
$$\boxed{t_{k_n,n}\sim x}$$
$$\boxed{k_n\sim n}$$

### Q17
> [!INDICATION]
> D'abord vérifier $h_n(t_{k,n})=a_{k,n}$ par définition de $h_n$. Ensuite, pour $x$ fixé, choisir $k_n$ tel que $x\in J_{k_n,n}$ (Q16, et la symétrie $a_{k,n}=a_{2n-k,n}$ pour $x<0$).

> [!INDICATION]
> Appliquer Q12 à $k_n$ : faire tendre $a_{n,n}$ (Q5), $\frac{n}{k_n}$, $b_{k_n,n}$ et l'exposant $\frac{1}{n}(k_n-n)^2$ (Q16) vers leurs limites.

#### Solution
$h_n(t_{k,n})=\frac{\sqrt{2n}}{2}P(X_n=k)=\frac{\sqrt{2n}}{2}\binom{2n}{k}2^{-2n}=a_{k,n}$. Pour $x\in\mathbb R$ et $n$ grand, $h_n(x)=a_{k_n,n}$ avec $x\in J_{k_n,n}$, et (quitte à remplacer $k_n$ par $2n-k_n$ si $x<0$) $n+1\le k_n\le\frac{3n}{2}+1$. Q12 donne
$$\begin{aligned}
h_n(x)&=a_{k_n,n}\\
&=a_{n,n}\cdot\frac{n}{k_n}\cdot e^{b_{k_n,n}}\cdot e^{-\frac{1}{n}(k_n-n-1)(k_n-n)}
\end{aligned}$$
avec $a_{n,n}\to\frac{1}{\sqrt{2\pi}}$, $\frac{n}{k_n}\to1$, $|b_{k_n,n}|\le\frac{M}{n^3}(k_n-n-1)^4=O(n^{-1})\to0$, et $\frac{1}{n}(k_n-n)^2\to\frac{x^2}{2}$. Donc
Pour tout $x\in\mathbb R$ :
$$\boxed{h_n(x)\to\frac{1}{\sqrt{2\pi}}e^{-x^2/2}}$$
$(h_n)$ converge simplement sur $\mathbb R$ vers la densité de $\mathcal N(0,1)$ : c'est l'étape clé du théorème de Moivre-Laplace énoncé en fin de problème.

> [!METHODE]
> Schéma général « convergence vers la gaussienne » : un escalier dont les hauteurs sont des probabilités binomiales centrées réduites, de pas $\frac{2}{\sqrt{2n}}$, converge simplement vers la densité $\mathcal N(0,1)$ — l'exposant $-\frac{(k-n)^2}{n}$ devient $-x^2/2$ via $t_{k,n}\sim x$.

## Problème 2 — Partie I : Matrices de rang 1 (Q18–Q23)

**Rappel de cours** : le rang d'une matrice est la dimension de l'espace engendré par ses colonnes ; $\operatorname{tr}(XY^T)=Y^TX$ ; le polynôme minimal annule la matrice et ses racines sont les valeurs propres ; une matrice est diagonalisable si et seulement si son polynôme minimal est scindé à racines simples.

### Q18
> [!INDICATION]
> Toutes les colonnes de $A$ sont dans $\operatorname{Im}A$, de dimension 1 : elles sont proportionnelles à un vecteur non nul $X$.

#### Solution
Soit $X$ une colonne non nulle de $A$. Chaque colonne $A_j$ de $A$ s'écrit $A_j=y_jX$, donc $A=XY^T$ avec $Y=(y_1,\dots,y_n)^T\ne0$ :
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
> Distinguer $\operatorname{tr}A=0$ (alors $A^2=0$) et $\operatorname{tr}A\ne0$ (alors $A^k\ne0$ pour tout $k$).

#### Solution
Si $\operatorname{tr}A=0$, $A^2=0$ : nilpotente. Si $\operatorname{tr}A\ne0$, Q21 donne $A^k=(\operatorname{tr}A)^{k-1}A\ne0$ pour tout $k$ : non nilpotente.
$$\boxed{A\text{ nilpotente}\iff\operatorname{tr}A=0}$$

### Q23
> [!INDICATION]
> Le polynôme $X(X-\operatorname{tr}A)$ annule $A$ : discuter selon que $\operatorname{tr}A$ est nul ou non, en utilisant que $A\ne\operatorname{tr}(A)I_n$ (rang 1 < n).

#### Solution
Si $\operatorname{tr}A\ne0$ : $A\ne0$ et $A\ne\operatorname{tr}(A)I_n$, donc le polynôme minimal est $X(X-\operatorname{tr}A)$, scindé simple : $A$ diagonalisable. Si $\operatorname{tr}A=0$ : $A^2=0$ avec $A\ne0$, nilpotente non nulle donc non diagonalisable.
$$\boxed{A\text{ diagonalisable}\iff\operatorname{tr}A\ne0}$$

## Problème 2 — Partie II : Matrices de Householder (Q24–Q32)

**Rappel de cours** : $P_V=\frac{VV^T}{\|V\|^2}$ est le projecteur orthogonal sur $\operatorname{Vect}(V)$ ; $Q_V=I-2P_V$ est la symétrie orthogonale par rapport à $\operatorname{Vect}(V)^\perp$ ; une matrice symétrique a des sous-espaces propres orthogonaux ; $P^TAP=D$ avec $P$ formée de vecteurs propres orthonormés.

### Q24
> [!INDICATION]
> Calculer $B^2$ pour $A=\frac13B$ (les termes diagonaux donnent 9, les termes croisés s'annulent).

#### Solution
$B=\begin{pmatrix}1&-2&2\\-2&1&2\\2&2&1\end{pmatrix}$ vérifie $B^2=9I_3$, donc $A^2=I_3$. Polynôme annulateur :
$$\boxed{X^2-1}$$

### Q25
> [!INDICATION]
> $A^2=I$ limite les valeurs propres à $\pm1$ ; la trace (égale à 1) départage : spectre $\{1,1,-1\}$.

> [!INDICATION]
> Résoudre $(A-I)X=0$ et $(A+I)X=0$.

#### Solution
$\operatorname{tr}A=1$, donc les valeurs propres sont $1,1,-1$.
$$E_1=\{z=x+y\}=\operatorname{Vect}\big((1,0,1)^T,(0,1,1)^T\big)$$
$$E_{-1}=\operatorname{Vect}\big((1,1,-1)^T\big)$$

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
$$e_1=\frac{1}{\sqrt2}\begin{pmatrix}1\\0\\1\end{pmatrix}$$
$$e_2=\frac{1}{\sqrt6}\begin{pmatrix}-1\\2\\1\end{pmatrix}$$
$$e_3=\frac{1}{\sqrt3}\begin{pmatrix}1\\1\\-1\end{pmatrix}$$
$$P=\begin{pmatrix}\frac{1}{\sqrt2}&-\frac{1}{\sqrt6}&\frac{1}{\sqrt3}\\0&\frac{2}{\sqrt6}&\frac{1}{\sqrt3}\\\frac{1}{\sqrt2}&\frac{1}{\sqrt6}&-\frac{1}{\sqrt3}\end{pmatrix}\in O_3(\mathbb R)$$
$$P^TAP=D$$
avec
$$D=\begin{pmatrix}1&0&0\\0&1&0\\0&0&-1\end{pmatrix}$$

### Q28
> [!INDICATION]
> Interpréter les valeurs propres 1 et $-1$ : plan fixe, droite envoyée sur son opposée.

#### Solution
$A$ fixe le plan $E_1:\ x+y-z=0$ et envoie $(1,1,-1)$ sur son opposé : c'est la **symétrie orthogonale (réflexion) par rapport au plan** $x+y-z=0$.

### Q29
> [!INDICATION]
> $P_VX=\frac{V^TX}{\|V\|^2}V$ est toujours colinéaire à $V$, et $P_VV=V$ ; le noyau se lit sur $V^TX=0$.

#### Solution
$\operatorname{Im}P_V=\operatorname{Vect}(V)$ et $P_VX=0\iff V^TX=0\iff X\in\operatorname{Vect}(V)^\perp$ :
$$\boxed{\operatorname{Im}P_V=\operatorname{Vect}(V)}$$
$$\boxed{\ker P_V=\operatorname{Vect}(V)^\perp}$$

### Q30
> [!INDICATION]
> Vérifier $P_V^2=P_V$ et $P_V^T=P_V$ : c'est un projecteur orthogonal. Rang et trace ?

#### Solution
$P_V^2=P_V$, $P_V^T=P_V$ : $P_V$ est le **projecteur orthogonal sur** $\operatorname{Vect}(V)$.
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

**Rappel de cours** : si $\|U\|=\|V\|$, l'ensemble des points équidistants de $U$ et $V$ est l'hyperplan médiateur, orthogonal à $U-V$ ; une matrice orthogonale conserve les normes ; pour obtenir QR, on envoie successivement chaque colonne sur la diagonale par une symétrie de Householder.

### Q33
> [!INDICATION]
> Développer $\|X-U\|^2-\|X-V\|^2$ ; l'hypothèse $\|U\|=\|V\|$ fait disparaître les termes en $\|X\|^2$ et les normes.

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
$$\boxed{U=\frac{U-V}{2}\underset{D}{\oplus}\frac{U+V}{2}}$$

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
> Si $\|U\|\ne\|V\|$, remplacer $V$ par $V'=\frac{\|U\|}{\|V\|}V$ (même direction, bonne norme) et appliquer Q35 ; cas colinéaire trivial.

#### Solution
Si $U,V$ colinéaires, $Q=I_n$ convient. Sinon, avec $V'=\frac{\|U\|}{\|V\|}V$, Q35 donne $Q_{U-V'}U=V'$ colinéaire à $V$. Donc
$$\boxed{\forall U,V\ne0,\ \exists Q\in O_n,\ QU\in\operatorname{Vect}(V)}$$

### Q37
> [!INDICATION]
> Appliquer Q36 à la première colonne $A_1$ de $A$ et à $V=\|A_1\|e_1$ ; utiliser la conservation de la norme pour avoir $Q_1A_1=\alpha e_1$. Cas $A_1=0$ : $Q_1=I$.

#### Solution
Si $A_1\ne0$, Q36 fournit $Q_1$ avec $Q_1A_1$ colinéaire à $e_1$, et $\|Q_1A_1\|=\|A_1\|$ donne $Q_1A_1=\alpha e_1$, $|\alpha|=\|A_1\|$. Si $A_1=0$, $Q_1=I_n$, $\alpha=0$. Dans les deux cas :
avec $C\in M_{n-1}(\mathbb R)$ :
$$Q_1A=\begin{pmatrix}\alpha & * \\ \mathbf{0} & C\end{pmatrix}$$

### Q38
> [!INDICATION]
> Récurrence sur $n$ : Q37 décoince la première colonne, l'hypothèse de récurrence traite le bloc $C$, et on remonte avec une matrice diagonale par blocs.

#### Solution
Initialisation $n=1$ triviale. Hérédité : $Q_1A=\begin{pmatrix}\alpha&*\\\mathbf0&C\end{pmatrix}$ ; par récurrence, $\tilde Q\in O_{n-1}$ avec $\tilde QC$ triangulaire supérieure ; alors $Q=\begin{pmatrix}1&0\\0&\tilde Q\end{pmatrix}Q_1$ est orthogonale et $QA=\begin{pmatrix}\alpha&*\\\mathbf0&\tilde QC\end{pmatrix}$ est triangulaire supérieure. Conclusion :
$$\boxed{\forall A\in M_n(\mathbb R),\ \exists Q\in O_n(\mathbb R),\ R\text{ triangulaire supérieure},\ A=Q^TR}$$

> [!METHODE]
> La factorisation QR s'obtient colonne par colonne : chaque étape est une symétrie de Householder qui envoie la colonne courante sur la droite $e_1$ sans toucher aux colonnes déjà traitées (matrice diagonale par blocs).

## Bilan

**Méthodes à retenir** :

- **Intégrales de Wallis** : IPP « dériver la puissance » → récurrence $I_{m+2}=\frac{m+2}{m+3}I_m$ (Q2) ; encadrement par monotonie pour obtenir l'équivalent de Wallis $a_{n,n}\to\frac{1}{\sqrt{2\pi}}$ (Q4–Q5).
- **Intégrale de Gauss** : changement de variable $t=\sqrt n s$ (Q6), limite simple $u_n\to e^{-t^2/2}$ (Q7), domination $u_n\le e^{-t^2/2}$ via $1+x\le e^x$ (Q8), convergence dominée (Q9) → $K=1$.
- **Majoration par forme intégrale** : $g(x)=\int_0^x g'$ majore le reste d'un DL proprement (Q10) ; appliqué à un produit télescopique $\prod\frac{1-i/n}{1+i/n}$, il donne l'exponentielle $e^{-\frac{(k-n-1)(k-n)}{n}}$ plus un reste contrôlé (Q11–Q12).
- **Convergence vers la gaussienne** : recouvrement de $\mathbb R$ par les intervalles $J_{k,n}$ (Q16), puis Q5 + Q12 → $h_n(x)\to\frac{1}{\sqrt{2\pi}}e^{-x^2/2}$ (Q17).
- **Rang 1** : $A=XY^T$, $A^2=\operatorname{tr}(A)A$, $A^k=(\operatorname{tr}A)^{k-1}A$ ; nilpotente $\iff\operatorname{tr}A=0$, diagonalisable $\iff\operatorname{tr}A\ne0$ (Q18–Q23).
- **Householder** : $P_V$ projecteur sur $\operatorname{Vect}(V)$, $Q_V=I-2P_V$ symétrie par rapport à $V^\perp$ (Q29–Q32) ; $Q_{U-V}U=V$ si $\|U\|=\|V\|$ (Q33–Q36) ; envoi d'une colonne sur $e_1$ (Q37) et factorisation $A=Q^TR$ par récurrence (Q38).

**Pré-requis à revoir** : IPP et changements de variable, convergence dominée, DL usuels, lois binomiale et normale (espérance, variance), rang/trace/polynôme minimal, réduction des endomorphismes symétriques, projecteurs et symétries orthogonales, récurrence sur la dimension.

**Questions classiques transposables à d'autres sujets** : Q2 (récurrence de Wallis), Q4–Q5 (équivalent de Wallis), Q6 + Q9 (intégrale de Gauss par convergence dominée), Q10 (reste de DL sous forme intégrale), Q17 (convergence d'un escalier binomial vers la gaussienne), Q20–Q23 (algèbre des matrices de rang 1), Q24–Q28 (exemple de réflexion matricielle), Q35–Q38 (méthode de Householder et QR).

**Limites de la source** : extraction textuelle où quelques formules sont partiellement lisibles ; les définitions retenues ($a_{k,n}$, Q3, Q11, Q12, $h_n$) sont celles cohérentes avec l'ensemble des questions, et Q14 (représentation de $h_2$) est traitée en texte faute de figure — voir la revue.
