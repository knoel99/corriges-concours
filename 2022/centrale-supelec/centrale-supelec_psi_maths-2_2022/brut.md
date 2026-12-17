# Centrale-Supélec PSI — Maths 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c2c60c6fdd8d1cca77e2ef51775a4f0dea659695#diff-fdcc6193e07be1904fa0284acb74bc64733dba2198f60548bf48bacacf91d068) |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. On note $w(t)=e^{-t}/t$ pour $t>0$. L'espace $E$ est formé des fonctions réelles continues sur $]0,+\infty[$ telles que $f^2w$ soit intégrable. Les parties I et II étudient cet espace ; la partie III construit un endomorphisme intégral symétrique $U$. La partie IV classe certaines solutions d'une équation différentielle à paramètre. La partie V en déduit des éléments propres de $U$.

## Partie I — Préliminaires : étude de quelques éléments de $E$

**I.A — Des fonctions de $E$ utiles pour la suite**

### Q1
#### Solution
Pour $\alpha>0$, l'intégrande $p_\alpha(t)^2w(t)=t^{2\alpha-1}e^{-t}$ est équivalent en $0$ à $t^{2\alpha-1}$, intégrable car $2\alpha-1>-1$. En $+\infty$, il est dominé par un multiple de $e^{-t/2}$. La fonction $p_\alpha$ est continue, donc **$p_\alpha\in E$**.

### Q2
#### Solution
Pour tout polynôme $P$, la décroissance exponentielle assure l'intégrabilité de $P^2w$ en $+\infty$. Si $P(0)\ne0$, alors $P(t)^2w(t)\sim P(0)^2/t$ en $0$, d'où la divergence. Si $P(0)=0$, alors $P(t)=O(t)$ en $0$, donc $P(t)^2w(t)=O(t)$ y est intégrable. Ainsi
$$\boxed{P_{\mid ]0,+\infty[}\in E\iff P(0)=0.}$$

### Q3
#### Solution
Si $a\ne0$, alors $(ae^t+b)^2w(t)\sim a^2e^t/t$ en $+\infty$ : l'intégrale diverge. Il faut donc $a=0$. Pour $b\ne0$, il reste $b^2w(t)\sim b^2/t$ en $0$, ce qui exclut aussi cette possibilité. Réciproquement, la fonction nulle appartient à $E$. **La condition est $a=b=0$.**

### Q4
#### Solution
Comme $e^t-1\sim t$ en $0$, on a $(e^t-1)^2w(t)\sim t$. L'intégrande est continu sur $]0,x]$ et intégrable en $0$, donc **intégrable sur $]0,x]$**.

### Q5
#### Solution
Pour $x>0$ fixé,
$$k_x(t)=\begin{cases}
e^t-1 & \text{si }0<t\le x,\\
e^x-1 & \text{si }t\ge x.
\end{cases}$$

```text
 k_x(t)
   ^
   |                 ●──────────────  e^x−1
   |                /:
   |              .' :
   |           .-'   :
   |      _..-'      :
   ○─────────────────┼─────────────> t
   0                 x
```

L'arc d'exponentielle part de l'origine exclue et se raccorde continûment à la demi-droite horizontale. Sur $]0,x]$, Q4 donne l'intégrabilité de $k_x^2w$. Sur $[x,+\infty[$, on utilise $w(t)\le e^{-t}/x$ et la constance de $k_x$. Ainsi **$k_x\in E$**.

**I.B — Une condition suffisante d'appartenance à $E$**

### Q6
#### Solution
La fonction $t\mapsto e^{t/2}/\sqrt t$ est continue sur $]0,+\infty[$ et équivalente à $1/\sqrt t$ en $0$. Son intégrale de $0$ à $x$ tend donc vers $0$ en $0$ et définit une primitive sur $]0,+\infty[$. Le premier terme de $\Phi$ tend aussi vers $0$. Ainsi $\Phi$ est de classe $\mathcal C^1$ sur cet intervalle et $\Phi(0^+)=0$. Par dérivation,
$$\begin{aligned}
\Phi'(x)
&=\frac{e^{x/2}}{\sqrt x}\left(\frac{2(1+x^2)}{(1+x)^2}-1\right)\\
&=\frac{e^{x/2}}{\sqrt x}\frac{(x-1)^2}{(1+x)^2}.
\end{aligned}$$
La dérivée est positive ou nulle. Par croissance et passage à la limite en $0$, **$\Phi(x)\ge0$ pour tout $x>0$**.

### Q7
#### Solution
On intègre $f'$ sur $[\varepsilon,x]$, puis on fait tendre $\varepsilon$ vers $0$. La majoration de $|f'|$ assure son intégrabilité en $0$ et $f(\varepsilon)\to0$. D'après Q6,
$$\begin{aligned}
|f(x)|&\le C\int_0^x\frac{e^{t/2}}{\sqrt t}\,dt\\
&\le 4C\frac{\sqrt x\,e^{x/2}}{1+x}.
\end{aligned}$$

### Q8
#### Solution
Q7 donne
$$f(x)^2w(x)\le \frac{16C^2}{(1+x)^2}.$$
Le majorant est intégrable sur $]0,+\infty[$ et $f$ est continue. Donc **$f\in E$**.

## Partie II — Structure préhilbertienne de $E$

### Q9
#### Solution
L'inégalité $2|fg|\le f^2+g^2$, multipliée par $w$, donne un majorant intégrable de $2|fg|w$ pour $f,g\in E$. L'intégrale de $fgw$ est donc **absolument convergente**.

### Q10
#### Solution
La fonction nulle appartient à $E$. Pour $f,g\in E$ et $a,b\in\mathbb R$, la fonction $af+bg$ est continue. Le développement de $(af+bg)^2w$ est une combinaison linéaire de $f^2w$, $fgw$ et $g^2w$, toutes intégrables par définition et par Q9. Ainsi **$E$ est un sous-espace vectoriel de $\mathcal C(]0,+\infty[,\mathbb R)$**.

### Q11
#### Solution
L'intégrale est bien définie par Q9. Elle est bilinéaire par linéarité de l'intégrale, symétrique par commutativité du produit et positive sur la diagonale. Si $\langle f\mid f\rangle=0$, la fonction continue positive ou nulle $f^2w$ est d'intégrale nulle ; elle est donc identiquement nulle. Comme $w>0$, il vient $f=0$. **Il s'agit d'un produit scalaire réel.**

### Q12
#### Solution
Pour chaque $t>0$, $k_x(t)\to0$ lorsque $x\to0^+$. Pour $0<x\le1$, on a $0\le k_x(t)\le k_1(t)$. Le majorant $k_1^2w$ est intégrable par Q5.

Pour toute suite $(x_n)$ de $]0,1]$ tendant vers $0$, le théorème de convergence dominée donne $\|k_{x_n}\|^2\to0$. Par caractérisation séquentielle de la limite et continuité de la racine carrée,
$$\boxed{\lim_{x\to0^+}\|k_x\|=0.}$$

### Q13
#### Solution
Posons $I_k=\int_0^\infty t^ke^{-t}\,dt$, qui converge par continuité en $0$ et décroissance exponentielle à l'infini. On a $I_0=1$. Pour $k\ge1$, une intégration par parties donne $I_k=kI_{k-1}$, car $t^ke^{-t}$ tend vers $0$ aux deux bornes. Par récurrence,
$$\boxed{I_k=k!\quad(k\in\mathbb N).}$$

### Q14
#### Solution
Par Q13, pour $m,n\ge1$,
$$\begin{aligned}
\langle p_m\mid p_n\rangle&=\int_0^\infty t^{m+n-1}e^{-t}\,dt\\
&=(m+n-1)!.
\end{aligned}$$
Ce nombre est non nul même si $m\ne n$ : **la famille n'est pas orthogonale**.

## Partie III — Un opérateur sur $E$

**III.A**

On écrit $u_f=U(f)$.

### Q15
#### Solution
Q5 et Q9 assurent l'existence de $u_f(x)$. Par Cauchy-Schwarz, $|u_f(x)|\le\|k_x\|\,\|f\|$. Par Q12,
$$\boxed{\lim_{x\to0^+}u_f(x)=0.}$$

### Q16
#### Solution
On scinde l'intégrale absolument convergente au point $t=x$. Le noyau vaut $e^t-1$ avant ce point et $e^x-1$ après. Ainsi
$$\boxed{u_f(x)=\int_0^x(1-e^{-t})\frac{f(t)}{t}\,dt+(e^x-1)\int_x^\infty f(t)w(t)\,dt.}$$

### Q17
#### Solution
Notons $A_f(x)$ la première intégrale de Q16 et $B_f(x)=\int_x^\infty f(t)w(t)\,dt$. Ces deux intégrales convergent par Q16. Par la relation de Chasles, leurs variations entre deux bornes strictement positives s'écrivent comme des intégrales sur un segment. Les intégrandes étant continus, $A_f$ et $B_f$ sont de classe $\mathcal C^1$ et
$$\begin{aligned}
A_f'(x)&=(1-e^{-x})f(x)/x,\\
B_f'(x)&=-f(x)w(x).
\end{aligned}$$
Dans la dérivée de $A_f+(e^x-1)B_f$, les termes $A_f'$ et $(e^x-1)B_f'$ se compensent. Ainsi $u_f$ est de classe $\mathcal C^1$ et
$$\boxed{u_f'(x)=e^x\int_x^\infty f(t)w(t)\,dt.}$$

### Q18
#### Solution
Puisque $B_f$ est de classe $\mathcal C^1$, Q17 montre que $u_f$ est de classe $\mathcal C^2$. En dérivant $e^xB_f(x)$ et en utilisant $B_f'(x)=-f(x)w(x)$, on trouve
$$\boxed{u_f''(x)-u_f'(x)=-\frac{f(x)}x.}$$

### Q19
#### Solution
Par Cauchy-Schwarz sur $[x,+\infty[$,
$$\begin{aligned}
|u_f'(x)|
&\le e^x\left(\int_x^\infty f(t)^2w(t)\,dt\right)^{1/2}
          \left(\int_x^\infty w(t)\,dt\right)^{1/2}\\
&\le e^x\|f\|\left(\int_x^\infty w(t)\,dt\right)^{1/2}.
\end{aligned}$$
Comme $1/t\le1/x$ sur cet intervalle, l'intégrale de $w$ y est majorée par $e^{-x}/x$. D'où
$$\boxed{|u_f'(x)|\le\|f\|\frac{e^{x/2}}{\sqrt x}.}$$

### Q20
#### Solution
Pour $f\ne0$, Q15, Q17 et Q19 permettent d'appliquer Q7 et Q8 à $u_f$ avec $C=\|f\|$. Ainsi $u_f\in E$ et
$$\boxed{|u_f(x)|\le4\|f\|\frac{\sqrt x\,e^{x/2}}{1+x}.}$$
Ces résultats valent aussi pour $f=0$, car $u_0=0$. La linéarité en $f$ résulte de celle de $\langle k_x\mid f\rangle$ pour chaque $x$. Donc **$U$ est un endomorphisme de $E$**.

### Q21
#### Solution
En élevant au carré la majoration de Q20, puis en intégrant avec le poids $w$, on obtient
$$\|u_f\|^2\le16\|f\|^2\int_0^\infty\frac{dx}{(1+x)^2}.$$
L'intégrale vaut $1$, donc **$\|U(f)\|\le4\|f\|$**.

### Q22
#### Solution
Si $u_f=0$, Q18 impose $f(x)/x=0$ pour tout $x>0$. Ainsi $\ker U=\{0\}$ : **$U$ est injectif**.

### Q23
#### Solution
Toute image par $U$ est de classe $\mathcal C^2$ d'après Q18. Or $k_1\in E$ et ses dérivées à gauche et à droite en $1$ valent respectivement $e$ et $0$. Ainsi $k_1$ n'est pas dans l'image : **$U$ n'est pas surjectif**.

**III.B**

On fixe $f,g\in E$ et on pose $F(x)=-u_f'(x)e^{-x}$.

### Q24
#### Solution
D'après Q17, $F(x)=-\int_x^\infty f(t)w(t)\,dt$. Par continuité de l'intégrande,
$$\boxed{F'(x)=f(x)\frac{e^{-x}}x.}$$

### Q25
#### Solution
Q19 donne $|F(x)|\le\|f\|e^{-x/2}/\sqrt x$. En multipliant par la borne de Q20 appliquée à $g$, il vient
$$\boxed{|F(x)u_g(x)|\le\frac{4\|f\|\,\|g\|}{1+x}.}$$

### Q26
#### Solution
Pour $0<x\le1$, on a
$$\begin{aligned}
\int_x^\infty w(t)\,dt
&\le\int_x^1\frac{dt}{t}+\int_1^\infty e^{-t}\,dt\\
&=-\ln x+e^{-1}.
\end{aligned}$$
La première majoration de Q19, multipliée par $e^{-x}$, donne donc
$$\boxed{|F(x)|\le\|f\|\sqrt{e^{-1}-\ln x}.}$$

### Q27
#### Solution
La borne de Q25 tend vers $0$ en $+\infty$. En $0$, Q20 et Q26 donnent $F(x)u_g(x)=O\bigl(\sqrt{x(e^{-1}-\ln x)}\bigr)$, qui tend vers $0$. **Les deux limites existent et sont nulles.**

### Q28
#### Solution
Sur $[a,b]\subset ]0,+\infty[$, l'intégration par parties donne
$$\int_a^b f(t)u_g(t)w(t)\,dt
=[Fu_g]_a^b+\int_a^b u_f'(t)u_g'(t)e^{-t}\,dt.$$
Le membre de gauche converge absolument aux deux bornes par Q9 et Q20 ; le crochet disparaît par Q27. En passant aux limites aux deux bornes, on obtient
$$\boxed{\langle f\mid U(g)\rangle=\int_0^\infty u_f'(t)u_g'(t)e^{-t}\,dt.}$$
En particulier, en prenant deux fois la même fonction, on obtient l'intégrabilité de $(u_f')^2e^{-t}$ et de $(u_g')^2e^{-t}$. Le produit de l'identité encadrée est donc lui aussi absolument intégrable, par $2|u_f'u_g'|\le (u_f')^2+(u_g')^2$.

### Q29
#### Solution
Le membre intégral de Q28 est invariant par échange de $f$ et $g$. Ainsi $\langle f\mid U(g)\rangle=\langle g\mid U(f)\rangle$. Par symétrie du produit scalaire,
$$\boxed{\langle f\mid U(g)\rangle=\langle U(f)\mid g\rangle.}$$

## Partie IV — Solutions d'une équation différentielle développables en série entière

### Q30
#### Solution
La dérivation terme à terme est valable pour tout $x$. Pour $f(x)=\sum_{n\ge0}a_nx^n$, on obtient
$$x(f''-f')+pf=pa_0+\sum_{n\ge1}\bigl(n(n+1)a_{n+1}+(p-n)a_n\bigr)x^n.$$
Si cette somme est nulle sur $]0,+\infty[$, tous ses coefficients sont nuls. En effet, un premier coefficient non nul $c_k$ donnerait un équivalent $c_kx^k$ en $0^+$. Réciproquement, l'annulation des coefficients annule la somme.

Comme $p\ne0$, il faut et il suffit que $a_0=0$ et que
$$n(n+1)a_{n+1}=(n-p)a_n\quad\text{pour tout entier }n\ge1.$$

**IV.A — Recherche de solutions polynomiales**

### Q31
#### Solution
Un polynôme solution non nul a un terme constant nul, donc un degré $d\ge1$. En prenant $n=d$ dans Q30, on obtient $(d-p)a_d=0$, d'où $d=p$.

Réciproquement, pour $p\in\mathbb N^*$, fixons $a_0=0$ et $a_1\ne0$. La récurrence de Q30 donne des coefficients non nuls jusqu'à $a_p$, puis $a_{p+1}=0$ et tous les coefficients suivants sont nuls. On obtient un polynôme solution. **L'existence équivaut à $p\in\mathbb N^*$ ; toute solution polynomiale non nulle est de degré $p$ et appartient à $E$** par Q2.

### Q32
#### Solution
Pour $h=e^{-x}P$, on a $h'=e^{-x}(P'-P)$, puis $h''=e^{-x}(P''-2P'+P)$. Il en résulte
$$x(h''+h')+ph=e^{-x}\bigl(x(P''-P')+pP\bigr).$$
Le membre de droite est nul : **$h$ satisfait l'équation demandée**.

### Q33
#### Solution
$P$ est une somme finie de monômes et $e^{-x}$ est somme d'une série entière de rayon infini. Leur produit est donc **développable en série entière sur $\mathbb R$**, par produit de Cauchy.

### Q34
#### Solution
En itérant la relation donnée pour les $b_n$, on obtient
$$b_n=(-1)^{n-1}b_1\prod_{j=1}^{n-1}\frac{p+j}{j(j+1)}.$$
Le produit vaut $1$ pour $n=1$. En écrivant les trois produits de facteurs consécutifs avec des factorielles, il vient
$$\boxed{b_n=\frac{(-1)^{n-1}(n+p-1)!}{p!\,n!\,(n-1)!}\,b_1\quad(n\ge1).}$$

### Q35
#### Solution
La série de $g_p(x)=\sum_{n\ge0}(-1)^nx^{n+p-1}/n!$ a un rayon infini. On la dérive $p$ fois terme à terme ; le terme d'indice $0$ disparaît. Ainsi $g_p^{(p)}$ a aussi un développement de rayon infini et
$$xg_p^{(p)}(x)=\sum_{n\ge1}\frac{(-1)^n(n+p-1)!}{n!\,(n-1)!}x^n.$$
Q34 et $b_0=0$ donnent $h(x)=-(b_1/p!)xg_p^{(p)}(x)$. Par multiplication par $e^x$,
$$\boxed{P(x)=-\frac{b_1}{p!}\,xe^x g_p^{(p)}(x).}$$
La constante demandée est **$C=-b_1/p!$**.

**IV.B — Solutions développables en séries entières non polynomiales**

### Q36
#### Solution
Pour $p\ne0$ et $p\notin\mathbb N^*$, prenons $a_0=0$, $a_1=1$ et définissons les autres coefficients par Q30. Aucun $a_n$ d'indice $n\ge1$ n'est nul puisque $p\notin\mathbb N^*$. Comme
$$\left|\frac{a_{n+1}}{a_n}\right|=\frac{|n-p|}{n(n+1)}\longrightarrow0,$$
la série a un rayon de convergence infini par le critère de d'Alembert. Par Q30, **sa somme est une solution non nulle**. Tout choix $a_1\ne0$ convient de même.

### Q37
#### Solution
Choisissons un entier $q>\max(1,p,2p)$. Pour $n\ge q$, le nombre $1-p/n$ est positif et au moins égal à $1/2$. Q30 donne
$$\boxed{|a_{n+1}|\ge\frac{|a_n|}{2(n+1)}\quad(n\ge q).}$$

### Q38
#### Solution
En multipliant les minorations successives de Q37 des rangs $q$ à $n-1$, on obtient
$$\boxed{|a_n|\ge\frac{q!\,|a_q|}{2^{n-q}n!}\quad(n\ge q).}$$
Il y a égalité pour $n=q$.

### Q39
#### Solution
Comme la série de $f$ converge absolument pour tout réel, la série qui définit $\psi$ a un rayon de convergence infini. Sa somme est donc continue. Posons $K=2^q q!|a_q|$, strictement positif car la solution fixée est non nulle et la récurrence ne s'annule pas. Par Q38, pour $x>0$,
$$\psi(x)\ge K\left(e^{x/2}-\sum_{n=0}^{q-1}\frac{(x/2)^n}{n!}\right).$$
La somme finie est négligeable devant $e^{x/2}$ en $+\infty$. Pour $x$ assez grand, $\psi(x)\ge Ke^{x/2}/2$, donc $\psi(x)^2w(x)\ge K^2/(4x)$. L'intégrale de ce minorant diverge en $+\infty$ ; **$\psi\notin E$**.

### Q40
#### Solution
Pour $n\ge q$, le quotient $a_{n+1}/a_n$ est positif. Les $a_n$ ont donc, à partir de $q$, le signe $\sigma$ de $a_q$. On a $f=T+\sigma\psi$, où $T(x)=\sum_{n=0}^{q-1}a_nx^n$. Comme $a_0=0$, le polynôme $T$ appartient à $E$ par Q2, y compris s'il est nul. Si $f$ appartenait à $E$, alors $\psi=\sigma(f-T)$ aussi, par Q10, en contradiction avec Q39. Donc **$f\notin E$**.

## Partie V — Éléments propres de $U$

### Q41
#### Solution
L'injectivité de Q22 donne $\ker U=\{0\}$. Ainsi **$0$ n'est pas valeur propre de $U$**.

### Q42
#### Solution
Si $U(f)=\lambda f$ avec $\lambda\ne0$, alors $f=u_f/\lambda$ est de classe $\mathcal C^2$. Par Q18, $\lambda(f''-f')=-f/x$. Ainsi
$$\boxed{x(f''-f')+\frac1\lambda f=0.}$$

### Q43
#### Solution
Posons $p=1/\lambda$. Sous l'hypothèse de série entière de l'énoncé, si $p\notin\mathbb N^*$, Q42 et Q40 impliquent $f\notin E$. C'est impossible pour un vecteur propre de $U$. Ainsi
$$\boxed{\lambda=1/p\quad\text{avec }p\in\mathbb N^*.}$$

Cette nécessité peut aussi se lire sans restriction : pour tout $p\ne0$, soit $s$ la solution entière donnée par Q31 ou Q36 avec $a_1=1$. En $0$, $s(x)\sim x$ et $s'(x)\to1$. Pour un vecteur propre $f$, Q15 et Q19 donnent $f(0^+)=0$ et $f'(x)=O(x^{-1/2})$. L'équation commune de $f$ et $s$ donne $D'=D$ pour $D=fs'-f's$. Or $D(0^+)=0$, donc $D=0$. Le quotient $f/s$ est constant près de $0$ ; l'unicité pour l'équation linéaire en un point strictement positif prolonge la proportionnalité à tout $]0,+\infty[$. Ainsi un tel $f$ admet bien le développement considéré.

### Q44
#### Solution
Par Q31, $P\in E$. Q18 donne $u_P''-u_P'=-P/x$, tandis que $(E_p)$ donne $P''-P'=-pP/x$. Par soustraction,
$$\boxed{(p u_P-P)''-(p u_P-P)'=0.}$$

### Q45
#### Solution
Les solutions de $y''-y'=0$ sont les fonctions $x\mapsto Ae^x+B$. Or $p u_P-P\in E$ par Q20 et Q10. D'après Q3, cette fonction est nulle. Comme $P\ne0$,
$$\boxed{U(P)=\frac1pP,}$$
ce qui fait de $P$ un **vecteur propre pour $1/p$**.

### Q46
#### Solution
Par Q31 et Q35, toute solution polynomiale non nulle de $(E_p)$ est un multiple non nul de $P_p$. Ainsi $P_p$ est lui-même solution et Q45 s'applique. Pour $p\ne r$, la symétrie de $U$ donne
$$\begin{aligned}
\frac1p\langle P_p\mid P_r\rangle
&=\langle U(P_p)\mid P_r\rangle\\
&=\langle P_p\mid U(P_r)\rangle\\
&=\frac1r\langle P_p\mid P_r\rangle.
\end{aligned}$$
Comme $1/p\ne1/r$, **$\langle P_p\mid P_r\rangle=0$**.

## Bilan

$U$ est un endomorphisme injectif, non surjectif et symétrique de $E$, vérifiant $\|U(f)\|\le4\|f\|$. Les valeurs propres sont les $1/p$ pour $p\in\mathbb N^*$. Les polynômes $P_p$, de degré $p$ et de terme constant nul, fournissent des vecteurs propres deux à deux orthogonaux.
