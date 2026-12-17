# Mines-Ponts MP — Maths 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème étudie le rayon spectral de la matrice de Hilbert $H_n$, de coefficients $h_{j,k}^{(n)}=1/(j+k+1)$ pour $0\le j,k<n$. À un vecteur $X$ de coordonnées $x_0,\ldots,x_{n-1}$, on associe le polynôme $\widetilde X(t)=\sum_{k=0}^{n-1}x_kt^k$. Les parties A et B caractérisent le sous-espace propre maximal et établissent la borne $\pi$. Les parties C et D donnent une caractérisation intégrale de la plus grande valeur propre, puis un majorant explicite dépendant de $n$.

## A. Une propriété de Perron-Frobenius

### Q1
#### Solution

Les coefficients de $H_n$ sont réels et invariants par échange de $j$ et $k$. De plus,
$$
\begin{aligned}
X^\top H_nX
&=\sum_{j,k=0}^{n-1}x_jx_k\int_0^1t^{j+k}\,dt\\
&=\int_0^1\widetilde X(t)^2\,dt.
\end{aligned}
$$
Cette intégrale est positive ou nulle. Si elle est nulle, son intégrande, continu et positif ou nul, est identiquement nul sur $[0,1]$. Le polynôme $\widetilde X$ est donc nul, d'où $X=0$. Ainsi **$H_n$ est symétrique réelle définie positive**. Ses valeurs propres sont strictement positives ; la plus grande, notée $\rho_n$, est son rayon spectral.

### Q2
#### Solution

Dans une base orthonormée de vecteurs propres $(e_i)$ de $H_n$, écrivons $X=\sum_i a_i e_i$ et notons $\lambda_i$ la valeur propre associée à $e_i$. Alors
$$
\rho_n\|X\|^2-X^\top H_nX=\sum_i(\rho_n-\lambda_i)a_i^2.
$$
Les termes sont positifs ou nuls ; leur somme s'annule si et seulement si $a_i=0$ pour tout $i$ tel que $\lambda_i<\rho_n$. En notant $V$ le sous-espace propre associé à $\rho_n$, on obtient
$$\boxed{X\in V\ \Longleftrightarrow\ X^\top H_nX=\rho_n\|X\|^2.}$$

### Q3
#### Solution

Chaque coefficient de $H_n$ est positif et $x_jx_k\le |x_j||x_k|$. En sommant puis en appliquant la majoration de Q2, on trouve, pour $X_0\in V$,
$$
\begin{aligned}
\rho_n\|X_0\|^2
&=X_0^\top H_nX_0\\
&\le |X_0|^\top H_n|X_0|\\
&\le \rho_n\|X_0\|^2,
\end{aligned}
$$
car le passage aux valeurs absolues ne change pas la norme. Le cas d'égalité de Q2 donne **$|X_0|\in V$**.

### Q4
#### Solution

Pour tout $j$, la coordonnée $(H_n|X_0|)_j$ est une somme de termes $h_{j,k}^{(n)}|x_k|\ge 0$, dont l'un au moins est strictement positif puisque $X_0\ne 0$. Ainsi $H_n|X_0|$ est strictement positif coordonnée par coordonnée. Comme $H_n|X_0|=\rho_n|X_0|$, **aucune coordonnée de $X_0$ n'est nulle**.

### Q5
#### Solution

La forme linéaire $X\mapsto x_0$ est injective sur $V$ d'après Q4. Ainsi $\dim V\le 1$, et $V$ est non nul puisque $\rho_n$ est valeur propre. Donc
$$\boxed{\dim V=1.}$$
Ce sous-espace est engendré par un vecteur à coordonnées strictement positives.

## B. Inégalité de Hilbert

### Q6
#### Solution

Soit $F$ une primitive polynomiale de $P$. En dérivant $F(e^{i\theta})$ puis en intégrant, on obtient
$$
\begin{aligned}
i\int_0^\pi P(e^{i\theta})e^{i\theta}\,d\theta
&=F(-1)-F(1)\\
&=-\int_{-1}^1P(t)\,dt.
\end{aligned}
$$
L'inégalité triangulaire donne
$$\boxed{\left|\int_{-1}^1 P(t)\,dt\right|\le \int_0^\pi |P(e^{i\theta})|\,d\theta.}$$
Prenons $P=(\widetilde X)^2$. L'intégrale de ce carré sur $[0,1]$ est majorée par son intégrale sur $[-1,1]$. Il résulte de Q1 que
$$\boxed{X^\top H_nX\le \int_0^\pi |\widetilde X(e^{i\theta})|^2\,d\theta.}$$

### Q7
#### Solution

Les $x_j$ étant réels, on a
$$
|\widetilde X(e^{i\theta})|^2
=\sum_{j=0}^{n-1}x_j^2+2\sum_{0\le k<j<n}x_jx_k\cos((j-k)\theta).
$$
L'intégrale sur $[0,\pi]$ de chaque cosinus de fréquence entière non nulle est nulle. Le membre de droite de la majoration de Q6 vaut donc $\pi\sum_jx_j^2$, d'où
$$\boxed{X^\top H_nX\le\pi\|X\|^2.}$$

### Q8
#### Solution

D'après Q2, $\rho_n$ est le maximum de $X^\top H_nX$ sur la sphère unité. Complétons un vecteur unitaire maximisant par une dernière coordonnée nulle. Le vecteur $Y$ obtenu est unitaire et $Y^\top H_{n+1}Y=\rho_n$, car le bloc principal d'ordre $n$ de $H_{n+1}$ est $H_n$. Ainsi $\rho_n\le\rho_{n+1}$. L'égalité ferait de $Y$ un vecteur propre maximal de $H_{n+1}$, en contradiction avec Q4. Par Q7, $\rho_n\le\pi$. Ainsi **la suite $(\rho_n)_{n\ge1}$ est strictement croissante, majorée par $\pi$, donc convergente**.

## C. Un opérateur intégral

### Q9
#### Solution

Pour $f\in E$, chaque moment $m_k(f)=\int_0^1t^kf(t)\,dt$ existe car $|t^kf(t)|\le |f(t)|$. En développant $K_n$,
$$
T_n(f)(x)=\sum_{k=0}^{n-1}m_k(f)x^k.
$$
C'est un polynôme de degré au plus $n-1$, restreint à $[0,1[$, donc un élément de $E$. La linéarité des moments assure celle de $T_n$.

Sur l'espace des polynômes de degré au plus $n$, de dimension $n+1$, la restriction de $T_n$ est de rang au plus $n$. Son noyau contient donc une fonction non nulle. Ainsi **$T_n$ est un endomorphisme de $E$ et $0$ en est valeur propre**.

### Q10
#### Solution

Le coefficient de degré $j$ de $T_n(\widetilde X)$ est
$$
m_j(\widetilde X)=\sum_{k=0}^{n-1}\frac{x_k}{j+k+1}=(H_nX)_j.
$$
Ainsi
$$\boxed{T_n(\widetilde X)=\widetilde{H_nX}.}$$
Tout vecteur propre de $H_n$ fournit donc une fonction propre de $T_n$ pour la même valeur propre. Réciproquement, si $T_n(f)=\lambda f$ avec $\lambda\ne0$ et $f\ne0$, alors $f=\lambda^{-1}T_n(f)$ est un polynôme de degré au plus $n-1$. Écrivons $f=\widetilde X$ ; l'identification des coefficients donne $H_nX=\lambda X$ avec $X\ne0$. **Les valeurs propres non nulles coïncident.**

### Q11
#### Solution

Soit $p=\widetilde X$ pour $X\in V$ non nul. Fixons $\varphi\in A$ et posons $M=\sup_{0<x<1}|p(x)|/\varphi(x)$. Ce nombre est fini puisque $p$ et $1/\varphi$ se prolongent continûment sur $[0,1]$, et il est strictement positif. Par positivité du noyau $K_n(tx)$,
$$
\rho_n|p(x)|=|T_n(p)(x)|\le M T_n(\varphi)(x).
$$
Divisons par $\varphi(x)$ puis prenons le supremum : après simplification par $M$, il vient $\rho_n\le\sup_{0<x<1}T_n(\varphi)(x)/\varphi(x)$. Cela vaut pour toute $\varphi\in A$.

D'après Q3 et Q4, on peut choisir $X$ à coordonnées strictement positives. Alors $p(t)\ge x_0>0$ sur $[0,1]$, donc $p\in A$, et $T_n(p)/p$ est constant égal à $\rho_n$. Par conséquent,
$$\boxed{\rho_n=\inf_{\varphi\in A}\ \sup_{0<x<1}\frac{T_n(\varphi)(x)}{\varphi(x)}.}$$

## D. Une majoration explicite des rayons spectraux

Pour $0<x<1$, on note $J_n(x)=\int_0^1t^n\varphi(t)/(1-tx)\,dt$ et $\Phi_n(x)=x^nJ_n(x)/\varphi(x)$, y compris pour $n=0$. Pour $n\ge1$, on note $r_n=T_n(\varphi)/\varphi$.

### Q12
#### Solution

Sur tout segment $[a,b]\subset ]0,1[$, le dénominateur $1-tx$ est minoré par $1-b$ pour $0\le t<1$. L'intégrande est dérivable en $x$ et sa dérivée est dominée en valeur absolue par $|\varphi(t)|/(1-b)^2$, intégrable. Par dérivation sous le signe intégral,
$$
J_n'(x)=\int_0^1\frac{t^{n+1}\varphi(t)}{(1-tx)^2}\,dt.
$$
Écrire $tx=1-(1-tx)$ donne
$$\boxed{xJ_n'(x)=\int_0^1\frac{t^n\varphi(t)}{(1-tx)^2}\,dt-J_n(x).}$$

### Q13
#### Solution

À $x$ fixé, posons $g(t)=(1-t)/(1-tx)$. Sa dérivée est $g'(t)=(x-1)/(1-tx)^2$. Intégrons la dérivée de $t^ng(t)\varphi(t)$ sur $[0,b]$, puis faisons tendre $b$ vers $1$. Le terme de bord en $1$ est nul par hypothèse ; celui en $0$, avant soustraction, vaut
$$
c=\begin{cases}
0 & \text{si }n\ge1,\\
\varphi(0) & \text{si }n=0.
\end{cases}
$$
La dérivation de $t^n$ fournit $n(J_{n-1}-J_n)$ si $n\ge1$, et rien si $n=0$. La dérivation de $g$ fournit une intégrale absolument convergente. L'intégrale restante, issue de $\varphi'$, converge donc au sens impropre par l'identité sur $[0,b]$. En réordonnant, on obtient
$$
\boxed{nJ_n(x)=c+nJ_{n-1}(x)+(x-1)\int_0^1\frac{t^n\varphi(t)}{(1-tx)^2}\,dt+\int_0^1\frac{t^n(1-t)\varphi'(t)}{1-tx}\,dt.}
$$
Le terme $nJ_{n-1}$ est omis lorsque $n=0$.

### Q14
#### Solution

Notons $D_n(x)$ la dernière intégrale de Q13. En substituant Q12 dans Q13, on trouve
$$
x(1-x)J_n'(x)=c+nJ_{n-1}(x)+(x-1-n)J_n(x)+D_n(x).
$$
Pour $n\ge1$, la différence $J_{n-1}(x)-xJ_n(x)$ vaut $\int_0^1t^{n-1}\varphi(t)\,dt$ par simplification de $1-tx$. Il vient donc
$$
\boxed{x(1-x)J_n'(x)=c+(n+1)(x-1)J_n(x)+n\int_0^1t^{n-1}\varphi(t)\,dt+\int_0^1\frac{t^n(1-t)\varphi'(t)}{1-tx}\,dt.}
$$
Pour $n=0$, le terme de moment précédé de $n$ est absent et la formule résulte directement de la substitution.

### Q15
#### Solution

L'équation équivaut à $\big((1-t)^{-\gamma}y(t)\big)'=0$. Ses solutions sur $[0,1[$ sont donc $y(t)=C(1-t)^\gamma$, où $C\in\mathbb R$. La positivité demandée impose $C>0$. L'intégrabilité et la condition $(1-t)y(t)\to0$ sont alors vérifiées si et seulement si $\gamma>-1$. Enfin $1/y(t)=C^{-1}(1-t)^{-\gamma}$ a une limite finie en $1$ si et seulement si $\gamma\le0$. La régularité $C^1$ sur $[0,1[$ est acquise. Les conditions sont
$$\boxed{C>0,\qquad -1<\gamma\le0.}$$
La normalisation $\varphi(0)=1$ donne désormais $\varphi(t)=(1-t)^\gamma$.

### Q16
#### Solution

Avec cette fonction, $D_n=-\gamma J_n$. Posons $c_n=c+n\int_0^1t^{n-1}(1-t)^\gamma\,dt$ pour $n\ge1$ et $c_0=1$. Par Q14,
$$
x(1-x)J_n'=c_n+\big((n+1)(x-1)-\gamma\big)J_n.
$$
La fonction $\Phi_n=x^n(1-x)^{-\gamma}J_n$ est dérivable sur $]0,1[$. Sa dérivée est
$$
\Phi_n'=\left(\frac{n}{x}+\frac{\gamma}{1-x}\right)\Phi_n+x^n(1-x)^{-\gamma}J_n',
$$
soit, par substitution,
$$\boxed{\Phi_n'(x)=-(1+\gamma)\frac{\Phi_n(x)}{x}+c_n\frac{x^{n-1}}{(1-x)^{1+\gamma}}.}$$
Pour $n\ge1$, on a $c=0$ et la formule bêta donne $c_n=n\Gamma(n)\Gamma(1+\gamma)/\Gamma(n+1+\gamma)$. L'expression suivante vaut aussi pour $n=0$ :
$$\boxed{c_n=\frac{n!\,\Gamma(1+\gamma)}{\Gamma(n+1+\gamma)}.}$$

### Q17
#### Solution

L'équation précédente s'écrit
$$
\big(x^{1+\gamma}\Phi_n(x)\big)'=c_n\frac{x^{n+\gamma}}{(1-x)^{1+\gamma}}.
$$
Au voisinage de $0$, $J_n$ est bornée puisque $1-tx\ge1/2$ pour $x\le1/2$. Comme $\varphi(x)\to1$, on a $\Phi_n(x)=O(x^n)$. Ainsi $x^{1+\gamma}\Phi_n(x)\to0$. Le membre de droite est intégrable au voisinage de $0$ car $n+\gamma>-1$. D'où
$$\boxed{\Phi_n(x)=\frac{c_n}{x^{1+\gamma}}\int_0^x\frac{t^{n+\gamma}}{(1-t)^{1+\gamma}}\,dt.}$$

### Q18
#### Solution

La somme géométrique donne $K_n(tx)=(1-(tx)^n)/(1-tx)$, donc $r_n=\Phi_0-\Phi_n$. Choisissons $\gamma=-\alpha$ avec $0<\alpha<1$. Par récurrence de la fonction Gamma, $c_0=1$ et, pour $n\ge1$,
$$
c_n=\theta_n=\frac{n!}{(1-\alpha)(2-\alpha)\cdots(n-\alpha)}.
$$
En soustrayant les deux représentations de Q17,
$$
r_n(x)=\frac{1}{x^{1-\alpha}}\int_0^x\frac{1-\theta_n t^n}{t^\alpha(1-t)^{1-\alpha}}\,dt.
$$
Chacune de ces fonctions tests est admissible par Q15. La majoration de Q11 donne donc
$$\boxed{\rho_n\le\inf_{0<\alpha<1}\ \sup_{0<x<1}\frac{1}{x^{1-\alpha}}\int_0^x\frac{1-\theta_n t^n}{t^\alpha(1-t)^{1-\alpha}}\,dt.}$$

### Q19
#### Solution

Choisissons $\alpha=1/2$ dans la majoration admise après Q18. En séparant facteurs pairs et impairs dans $(2n)!$, on obtient
$$
\theta_n=\frac{4^n(n!)^2}{(2n)!}.
$$
Ainsi $\theta_n^{1/(2n)}=\omega_n$, avec
$$
\omega_n=2\left(\frac{(n!)^2}{(2n)!}\right)^{1/(2n)}.
$$
On a $\theta_n>1$ puisque chaque facteur $k/(k-1/2)$ est supérieur à $1$. La borne admise devient
$$
\rho_n\le\omega_n\int_0^{1/\omega_n^2}\frac{dt}{\sqrt{t(1-t)}}.
$$
Le changement de variable $t=\sin^2 u$, avec $0\le u\le\arcsin(1/\omega_n)$, donne
$$\boxed{\rho_n\le 2\omega_n\arcsin(1/\omega_n).}$$

### Q20
#### Solution

La formule de Stirling donne
$$
\omega_n^{2n}=\frac{4^n(n!)^2}{(2n)!}\sim\sqrt{\pi n}.
$$
Il en résulte $\ln\omega_n=\ln(\pi n)/(4n)+o(1/n)$. Comme $\ln\omega_n\to0$, on obtient
$$\boxed{\omega_n-1\sim\frac{\ln n}{4n}.}$$

Posons $\varepsilon_n=\omega_n-1$ et $u_n=\arccos(1/\omega_n)$. Alors $u_n\to0$ et $1-\cos u_n=\varepsilon_n/\omega_n\sim\varepsilon_n$. Ainsi $u_n\sim\sqrt{2\varepsilon_n}$. Par complémentarité des fonctions trigonométriques inverses,
$$
\pi-2\omega_n\arcsin(1/\omega_n)=2\omega_n u_n-\pi\varepsilon_n.
$$
Le second terme est négligeable devant le premier, d'où
$$\boxed{\pi-2\omega_n\arcsin(1/\omega_n)\sim\sqrt{\frac{2\ln n}{n}}.}$$

## Bilan

Le rayon spectral de $H_n$ est une valeur propre simple, associée à un vecteur strictement positif. La comparaison de l'opérateur intégral à une fonction positive fournit le majorant $2\omega_n\arcsin(1/\omega_n)$. L'équivalent final porte sur l'écart entre **ce majorant** et $\pi$, non sur l'écart entre $\rho_n$ et $\pi$.
