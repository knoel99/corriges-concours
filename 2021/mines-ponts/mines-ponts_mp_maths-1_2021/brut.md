# Mines-Ponts MP — Maths 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4c8d020672efd17feaa47216a3b3c13f4a82146b#diff-7680edaed8734e00747832271d8d2b55bd701739eae41d674d8a93138e0bbf20) |

## Présentation du sujet

Le problème démontre le théorème de De Moivre-Laplace à partir de la formule de Stirling. L’étude de la plus grande masse binomiale fournit un majorant ; celle des masses au voisinage de la moyenne fait apparaître la fonction $\Phi(t)=e^{-t^2/2}/\sqrt{2\pi}$. Le passage des masses aux probabilités d’intervalles se fait par intégration.

Dans la suite, $q=1-p$, avec $0<p<1$. On note $\sigma_n=\sqrt{npq}$ et $h_n=1/\sigma_n$.

## Résultats préliminaires

### Q1
#### Solution

La formule de Stirling s’écrit
$$n!\underset{n\to\infty}{\sim}\sqrt{2\pi n}\left(\frac ne\right)^n.$$
En posant $\varepsilon_n=n!/\bigl(\sqrt{2\pi n}(n/e)^n\bigr)-1$, on a $\varepsilon_n\to0$ et, pour tout $n\ge1$,
$$\boxed{n!=\sqrt{2\pi n}\left(\frac ne\right)^n(1+\varepsilon_n).}$$

### Q2
#### Solution

Pour tout réel $y$,
$$y-1<\lfloor y\rfloor\le y\le\lceil y\rceil<y+1.$$
Appliqué à $y=\lambda x+\mu$, cet encadrement montre que chacun des deux arrondis vaut $\lambda x+O(1)$ lorsque $x\to+\infty$. Comme $\lambda>0$, **le plancher et le plafond de $\lambda x+\mu$ sont tous deux équivalents à $\lambda x$**.

### Q3
#### Solution

La fonction $\Phi$ est continue sur $\mathbb R$. Pour $|t|\ge1$, on a $t^2\ge |t|$, donc
$$0\le\Phi(t)\le\frac{1}{\sqrt{2\pi}}e^{-|t|/2}.$$
Le majorant est intégrable sur les deux demi-droites. **L’intégrale de $\Phi$ sur $\mathbb R$ converge.**

### Q4
#### Solution

On a $\zeta(0)=0$, $\zeta'(x)=1+\ln(1+x)$ et $\zeta''(x)=1/(1+x)$. La formule de Taylor-Young à l’ordre deux en zéro donne
$$\boxed{\zeta(x)=x+\frac{x^2}{2}+o(x^2).}$$

## Étude asymptotique d’une suite

### Q5
#### Solution

Posons $u_k=P(X_n=k)$ pour $0\le k\le n$. Ces masses sont positives et, pour $0\le k<n$,
$$\frac{u_{k+1}}{u_k}=\frac{n-k}{k+1}\frac pq.$$
Ce rapport est supérieur ou égal à $1$ si et seulement si $k\le np-q$. Comme $-1<np-q<n$, l’entier $x_n=\lceil np-q\rceil$ appartient à $\{0,\ldots,n\}$. Pour $k<x_n$, on a $u_{k+1}>u_k$ ; pour $k\ge x_n$ et $k<n$, on a $u_{k+1}\le u_k$. Ainsi
$$\boxed{p_n=\max_{0\le k\le n}P(X_n=k).}$$
Si $np-q$ est entier, $x_n+1$ réalise également ce maximum.

### Q6
#### Solution

Le décalage $d_n=x_n-np$ vérifie $-q\le d_n<p$. Par conséquent, $x_n\sim np$ et $n-x_n\sim nq$ : **les deux indices tendent vers $+\infty$**.

Notons, avec la convention $0^0=1$,
$$R_n(k)=\frac{n^np^kq^{n-k}}{k^k(n-k)^{n-k}}\qquad(0\le k\le n).$$
En appliquant Stirling aux trois factorielles de $\binom{n}{x_n}$, on obtient
$$\sigma_n p_n\sim\frac{1}{\sqrt{2\pi}}\sqrt{\frac{n^2pq}{x_n(n-x_n)}}\,R_n(x_n).$$
Le facteur sous la racine tend vers $1$. Il vient
$$\boxed{\sqrt{npq}\,p_n\sim\frac{n^np^{x_n}q^{n-x_n}}{\sqrt{2\pi}\,x_n^{x_n}(n-x_n)^{n-x_n}}.}$$

### Q7
#### Solution

Si $n>\max\{p/q,q/p\}$, alors $np>q$ et $nq>p$. L’encadrement de $d_n$ donne $0<x_n<n$. Posons $u=d_n/(np)$ et $v=-d_n/(nq)$. On a $x_n=np(1+u)$ et $n-x_n=nq(1+v)$, d’où
$$\begin{aligned}
\ln R_n(x_n)
&=-x_n\ln(1+u)-(n-x_n)\ln(1+v)\\
&=-np\,\zeta(u)-nq\,\zeta(v).
\end{aligned}$$
Par exponentiation,
$$\boxed{R_n(x_n)=\exp\left[-np\,\zeta\left(\frac{x_n-np}{np}\right)-nq\,\zeta\left(\frac{np-x_n}{nq}\right)\right].}$$

### Q8
#### Solution

Avec les notations de Q7, $u$ et $v$ sont en $O(1/n)$ puisque $d_n$ est borné. Or $np\,u+nq\,v=0$. En utilisant $\zeta(s)=s+O(s^2)$, on en déduit
$$np\,\zeta(u)+nq\,\zeta(v)=O(1/n).$$
Ainsi $R_n(x_n)\to1$ et Q6 donne
$$\boxed{\sigma_n p_n\longrightarrow\frac1{\sqrt{2\pi}}.}$$
En particulier, $p_n\to0$ et $M=\sup_{n\ge1}\sigma_n p_n$ est fini.

## Convergence en loi

### Q9
#### Solution

La transformation $k\mapsto\tau_{n,k}=(k-np)/\sigma_n$ est injective. Le support de $Y_n$ est $\{\tau_{n,k}:0\le k\le n,\ k\in\mathbb Z\}$ et
$$\boxed{P(Y_n=\tau_{n,k})=\binom nk p^kq^{n-k}\qquad(0\le k\le n).}$$
La loi binomiale donne $\mathbb E(X_n)=np$ et $\operatorname{Var}(X_n)=npq$. La variable $Y_n=(X_n-np)/\sigma_n$ a donc une **espérance nulle et une variance égale à $1$**.

### Q10
#### Solution

Les extrémités du support vérifient
$$\begin{aligned}
\tau_{n,0}&=-\sqrt{np/q}\longrightarrow-\infty,\\
\tau_{n,n}&=\sqrt{nq/p}\longrightarrow+\infty.
\end{aligned}$$
De plus, $h_n\to0$ et $b-a>0$. Il existe donc **un rang $N$** à partir duquel $\tau_{n,0}\le a$, $\tau_{n,n}\ge b$ et $h_n\le b-a$ simultanément.

### Q11
#### Solution

Pour chaque $k\in\mathbb Z$, l’égalité $k_n(t)=k$ équivaut à $k\le np+\sigma_n t<k+1$, soit à $t\in[\tau_{n,k},\tau_{n,k+1}[$. Sur cet intervalle, $e_n(t)=\tau_{n,k}$. La fonction $e_n$ est donc en escalier, croissante au sens large, et vérifie
$$\boxed{e_n(t)\le t<e_n(t)+h_n.}$$
Comme $h_n\to0$, **$e_n$ converge simplement vers $e:t\mapsto t$**, et même uniformément sur $\mathbb R$.

### Q12
#### Solution

Notons $L_n=e_n(a)$ et $U_n=\tau_{n,k_n(b)+1}=e_n(b)+h_n$. On a $0\le a-L_n<h_n$ et $0<U_n-b\le h_n$. Ainsi
$$0\le\int_{L_n}^{U_n}\Phi(t)\,dt-\int_a^b\Phi(t)\,dt\le\frac{2h_n}{\sqrt{2\pi}},$$
ce qui donne la première convergence.

Sur $[\tau_{n,k},\tau_{n,k+1}[$, la fonction $f_n$ vaut $\sigma_n P(Y_n=\tau_{n,k})$, y compris lorsque cette masse est nulle. Chaque intervalle ayant pour longueur $h_n$, on obtient
$$\begin{aligned}
\int_{L_n}^{U_n}f_n(t)\,dt
&=\sum_{k=k_n(a)}^{k_n(b)}P(Y_n=\tau_{n,k})\\
&=P\bigl(e_n(a)\le Y_n\le e_n(b)\bigr).
\end{aligned}$$

### Q13
#### Solution

Pour $1\le k\le n-1$, on a $k_n(\tau_{n,k})=k$. Par conséquent, $f_n(\tau_{n,k})=\sigma_n\binom nk p^kq^{n-k}$. On substitue dans le coefficient binomial les identités de Q1 aux indices $n$, $k$ et $n-k$. Les facteurs exponentiels $e^{-n}$ au numérateur et $e^{-k}e^{-(n-k)}$ au dénominateur se simplifient. Il reste
$$\boxed{f_n(\tau_{n,k})=\frac1{\sqrt{2\pi}}\sqrt{\frac{pqn^2}{k(n-k)}}\,\frac{p^kq^{n-k}}{(k/n)^k((n-k)/n)^{n-k}}\,\frac{1+\varepsilon_n}{(1+\varepsilon_k)(1+\varepsilon_{n-k})}.}$$

### Q14
#### Solution

Fixons $t\in[a,b]$ et notons $k=k_n(t)$. Alors $k=np+\sigma_n t+O(1)$, donc $k/n\to p$ et $(n-k)/n\to q$. Les deux indices $k$ et $n-k$ tendent vers $+\infty$ et sont strictement positifs à partir d’un certain rang. Il s’ensuit, par Q1,
$$\begin{aligned}
\sqrt{\frac{pqn^2}{k(n-k)}}&\longrightarrow1,\\
\frac{1+\varepsilon_n}{(1+\varepsilon_k)(1+\varepsilon_{n-k})}&\longrightarrow1.
\end{aligned}$$

### Q15
#### Solution

Posons $s=\tau_{n,k}$, $u=\sqrt{q/(np)}\,s$ et $v=-\sqrt{p/(nq)}\,s$. L’hypothèse assure $|u|<1$ et $|v|<1$. Comme $k-np=\sigma_n s$, on a
$$\begin{aligned}
k&=np(1+u),\\
n-k&=nq(1+v).
\end{aligned}$$
Le quotient $R_n(k)=p^kq^{n-k}/\bigl((k/n)^k((n-k)/n)^{n-k}\bigr)$ a donc pour logarithme $-np\,\zeta(u)-nq\,\zeta(v)$, par le calcul de Q7. Ainsi
$$\boxed{R_n(k)=\exp\left[-np\,\zeta\left(\sqrt{\frac{q}{np}}\,\tau_{n,k}\right)-nq\,\zeta\left(-\sqrt{\frac{p}{nq}}\,\tau_{n,k}\right)\right].}$$

### Q16
#### Solution

Pour $t$ fixé, prenons $k=k_n(t)$. Alors $s_n=\tau_{n,k}=e_n(t)$ tend vers $t$. Les arguments $u_n=\sqrt{q/(np)}\,s_n$ et $v_n=-\sqrt{p/(nq)}\,s_n$ tendent vers zéro : Q15 s’applique pour $n$ assez grand. On a
$$\begin{aligned}
np\,u_n+nq\,v_n&=0,\\
np\,u_n^2+nq\,v_n^2&=(q+p)s_n^2.
\end{aligned}$$
Les quantités $np\,u_n^2$ et $nq\,v_n^2$ sont bornées, donc les restes de Q4, multipliés respectivement par $np$ et $nq$, sont en $o(1)$. Il vient $\ln R_n(k_n(t))=-s_n^2/2+o(1)$. Ainsi
$$\boxed{R_n(k_n(t))\longrightarrow e^{-t^2/2}.}$$

### Q17
#### Solution

Pour tout $t\in[a,b]$, on a $f_n(t)=f_n(\tau_{n,k_n(t)})$. Les questions 13, 14 et 16 donnent
$$\boxed{f_n(t)\longrightarrow\Phi(t).}$$
De plus, par Q5 et Q8, on a $0\le f_n(t)\le\sigma_n p_n\le M$ pour tout $t$ et tout $n$. Les $f_n$ sont en escalier sur $[a,b]$ et la constante $M$ y est intégrable. Par convergence dominée,
$$\boxed{\int_a^b f_n(t)\,dt\longrightarrow\int_a^b\Phi(t)\,dt.}$$

### Q18
#### Solution

Avec les bornes de Q12 et la majoration de Q17,
$$0\le\int_{L_n}^{U_n}f_n(t)\,dt-\int_a^bf_n(t)\,dt\le2Mh_n.$$
La différence tend vers zéro. D’après Q12 et Q17,
$$P\bigl(e_n(a)\le Y_n\le e_n(b)\bigr)\longrightarrow\int_a^b\Phi(t)\,dt.$$

Sur le réseau des valeurs de $Y_n$, les conditions $Y_n\le b$ et $Y_n\le e_n(b)$ sont équivalentes. En remplaçant $e_n(a)$ par $a$ comme borne inférieure, on retire au plus la valeur $e_n(a)$, de masse au plus $p_n$. Comme $p_n\to0$, on obtient
$$\boxed{P(a\le Y_n\le b)\longrightarrow\int_a^b\Phi(t)\,dt.}$$

## Applications

### Q19
#### Solution

Pour $T>0$, l’inégalité de Bienaymé-Tchebychev donne $P(|Y_n|>T)\le 1/T^2$ puisque $Y_n$ est centrée réduite. Par passage à la limite dans la probabilité de $[-T,T]$ à l’aide de Q18,
$$\boxed{1-\frac1{T^2}\le\int_{-T}^T\Phi(t)\,dt\le1.}$$
En faisant tendre $T$ vers $+\infty$, il vient, compte tenu de Q3,
$$\boxed{\int_{-\infty}^{+\infty}\Phi(t)\,dt=1.}$$

### Q20
#### Solution

Fixons $T>\max\{|a|,|b|\}$. Par la majoration précédente,
$$\begin{aligned}
0&\le P(Y_n\le b)-P(-T\le Y_n\le b)\le T^{-2},\\
0&\le P(Y_n\ge a)-P(a\le Y_n\le T)\le T^{-2}.
\end{aligned}$$
Pour $T$ fixé, les probabilités des segments convergent par Q18. Puis $T^{-2}\to0$ et les intégrales tronquées tendent vers les intégrales sur les demi-droites. **Les deux suites convergent**, avec
$$\begin{aligned}
P(Y_n\le b)&\longrightarrow\int_{-\infty}^b\Phi(t)\,dt,\\
P(Y_n\ge a)&\longrightarrow\int_a^{+\infty}\Phi(t)\,dt.
\end{aligned}$$

## Généralisation

### Q21
#### Solution

La dérivée continue $\varphi'$ ne s’annule pas ; elle garde donc un signe constant. Ainsi $\varphi$ est strictement monotone et sa réciproque $g$ est de classe $C^1$ sur l’intervalle ouvert $I=\varphi(\mathbb R)$.

**Si $I=\mathbb R$**, pour $\alpha<\beta$ finies, l’événement $\alpha\le Z_n\le\beta$ signifie que $Y_n$ est compris entre $g(\alpha)$ et $g(\beta)$, pris dans l’ordre croissant. La question 18 puis le changement de variable $t=\varphi(x)$ donnent pour limite $\int_\alpha^\beta\Psi(t)\,dt$, où
$$\boxed{\Psi(t)=\Phi(g(t))\,|g'(t)|=\frac{\Phi(g(t))}{|\varphi'(g(t))|}.}$$
Cette fonction est continue. La formule s’étend aux demi-droites par Q20 et changement de variable dans l’intégrale impropre, et à la droite entière par Q19. Pour un singleton fini, la probabilité est au plus $p_n\to0$ par injectivité ; un singleton à l’infini a une probabilité nulle. Cela traite tous les couples de bornes de $\overline{\mathbb R}$. Deux fonctions continues ayant les mêmes intégrales sur tous les segments sont égales, par dérivation de leurs primitives. D’où **l’unicité**.

**Si $I\ne\mathbb R$**, la même formule définit $\Psi_I=\Phi(g)|g'|$ sur $I$. On la prolonge par zéro sur $\mathbb R\setminus I$. La préimage d’un intervalle fermé par $\varphi$ est vide, un singleton, un segment, une demi-droite ou la droite entière. Les résultats précédents et le changement de variable sur $I$ donnent encore la limite voulue, en intégrant $\Psi_I$ sur $[\alpha,\beta]\cap I$. L’intégrale est impropre si nécessaire et la masse totale vaut $1$.

Une fonction **continue sur $\mathbb R$** représentant ces limites existe **si et seulement si $\Psi_I$ tend vers zéro à chaque extrémité finie de $I$** : elle est en effet imposée sur $I$ et doit être nulle sur l’extérieur de $\overline I$ par unicité sur les segments. Si la condition est satisfaite, le prolongement par zéro est l’unique solution continue. Elle ne l’est pas toujours : pour $\varphi(x)=\int_{-\infty}^x\Phi(s)\,ds$, on a $I=]0,1[$ et $\varphi'=\Phi$, donc $\Psi_I=1$ sur $I$. Aucun prolongement continu ne peut représenter les limites sur toute la droite.

## Bilan

À l’échelle $\sigma_n$, le mode binomial a une hauteur limite $1/\sqrt{2\pi}$ et les hauteurs au point d’abscisse réduite $t$ tendent vers $\Phi(t)$. La borne obtenue au mode permet d’intégrer cette approximation locale. On en déduit la convergence en loi de $Y_n$ vers la loi normale centrée réduite, sans hypothèse d’indépendance entre les différentes variables $X_n$.
