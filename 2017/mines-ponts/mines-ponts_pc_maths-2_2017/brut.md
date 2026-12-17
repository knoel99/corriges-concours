# Mines-Ponts PC — Maths 2 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème, intitulé « Première répétition », comporte 23 questions en cinq parties, pour une durée de 3 heures sans calculatrice. L’étude d’une somme exponentielle tronquée conduit à démontrer la méthode de Laplace, puis les formules de Stirling et de Bernstein. Ces résultats permettent de déterminer l’espérance du rang de la première répétition dans des tirages avec remise.

## Partie I — Exponentielle tronquée

On note $h(u)=ue^{-u}$ et $c_n=n^{n+1}/n!$.

### Q1
#### Solution

Pour $n$ et $x$ fixés, la série de terme général $(nx)^k/k!$ est la série exponentielle, absolument convergente. Son reste $R_n(x)$ existe et
$$\boxed{T_n(x)+R_n(x)=e^{nx}.}$$

### Q2
#### Solution

La dérivée d’ordre $k$ de $t\mapsto e^{nt}$ vaut $n^ke^{nt}$. La formule de Taylor avec reste intégral entre $0$ et $x$, à l’ordre $n$, donne donc
$$R_n(x)=c_n\int_0^x(x-t)^ne^{nt}\,dt.$$
En posant $u=x-t$ et en inversant les bornes, on obtient
$$\boxed{R_n(x)=e^{nx}\frac{n^{n+1}}{n!}\int_0^x(ue^{-u})^n\,du.}$$
Pour $n=0$, les deux membres sont nuls.

### Q3
#### Solution

Pour $n\ge1$, la simplification des factorielles donne
$$\frac{a_{n+1}}{a_n}=y\left(1+\frac1n\right)^{n+1}.$$
Comme $(n+1)\ln(1+1/n)\to1$, on a
$$\boxed{\lim_{n\to\infty}\frac{a_{n+1}}{a_n}=ey.}$$
Si $y<e^{-1}$, choisissons $q\in]ey,1[$. À partir d’un rang $N$, on a $a_{n+1}\le q a_n$, donc $0\le a_n\le a_Nq^{n-N}$. Ainsi **$a_n\to0$**.

### Q4
#### Solution

On a $h'(u)=(1-u)e^{-u}$. Pour $0<x<1$, le maximum de $h$ sur $[0,x]$ vaut donc $M=h(x)$, strictement inférieur à $h(1)=e^{-1}$. Par Q2,
$$0\le e^{-nx}R_n(x)\le x c_n M^n.$$
Le majorant tend vers zéro par Q3 appliquée à $y=M$. On en déduit $R_n(x)=o(e^{nx})$ et, par Q1,
$$\boxed{T_n(x)\sim e^{nx}\qquad(0<x<1).}$$

### Q5
#### Solution

Posons $G_n=\int_0^{+\infty}t^ne^{-t}\,dt$. L’intégrande est continue sur $[0,+\infty[$ et est un $O(e^{-t/2})$ à l’infini ; l’intégrale converge. On a $G_0=1$. Pour $n\ge1$, une intégration par parties donne $G_n=nG_{n-1}$, car $t^ne^{-t}$ est nul en $0$ et tend vers zéro à l’infini. Par récurrence,
$$\boxed{\int_0^{+\infty}t^ne^{-t}\,dt=n!.}$$

### Q6
#### Solution

Pour $n\ge1$, le changement de variable $t=nu$ dans Q5 donne
$$c_n\int_0^{+\infty}h(u)^n\,du=1.$$
En retranchant de cette identité celle de Q2 divisée par $e^{nx}$, puis en utilisant Q1, il vient
$$\boxed{T_n(x)=e^{nx}\frac{n^{n+1}}{n!}\int_x^{+\infty}(ue^{-u})^n\,du.}$$

### Q7
#### Solution

Pour $x>1$, la fonction $h$ décroît sur $[x,+\infty[$ et $M=h(x)<e^{-1}$. Ainsi $h(u)^n\le M^{n-1}h(u)$ pour $u\ge x$. Or
$$\int_x^{+\infty}h(u)\,du=(x+1)e^{-x}.$$
Par Q6,
$$0\le e^{-nx}T_n(x)\le \frac{(x+1)e^{-x}}{M}\,c_nM^n.$$
Par Q3, le membre de droite tend vers zéro. Ainsi
$$\boxed{T_n(x)=o(e^{nx})\qquad(x>1).}$$

## Partie II — Méthode de Laplace

### Q8
#### Solution

Les hypothèses donnent à $f$ un maximum en $0$, point intérieur de son intervalle de définition. Par dérivabilité, $f'(0)=0$. Puisque $f''(0)=-1$, la formule de Taylor-Young donne
$$f(x)=1-\frac{x^2}{2}+o(x^2).$$
Le développement du logarithme en $1$ entraîne $\ln f(x)=-x^2/2+o(x^2)$. Ainsi
$$\boxed{k=\lim_{x\to0}\frac{-\ln f(x)}{x^2}=\frac12.}$$

### Q9
#### Solution

La fonction $\varphi$ prolongée est continue et strictement positive sur $]-1,1[$. En chaque extrémité $b\in\{-1,1\}$, sa limite vaut $-\ln f(b)>0$ si $f(b)>0$, et $+\infty$ si $f(b)=0$. Elle admet donc un minorant strictement positif au voisinage de chaque extrémité. Sur le segment restant, elle atteint un minimum strictement positif. Il existe ainsi $a>0$ minorant $\varphi$ sur tout $]-1,1[$.

Pour $0<|x|<1$, on en déduit $\ln f(x)\le-ax^2$. L’inégalité après exponentiation vaut aussi en $0$, par égalité, et aux extrémités, par continuité :
$$\boxed{\forall x\in[-1,1],\qquad f(x)\le e^{-ax^2}.}$$

### Q10
#### Solution

La fonction $g_n$ est continue sur $[-\sqrt n,\sqrt n]$ et nulle à l’extérieur ; ses seules discontinuités possibles sont deux sauts aux bornes. Elle est donc continue par morceaux sur $\mathbb R$.

Fixons $u\ne0$. Pour $n>u^2$, on a
$$g_n(u)=\exp\left(-u^2\varphi\left(\frac{u}{\sqrt n}\right)\right).$$
Par Q8, l’exposant tend vers $-u^2/2$. Comme $g_n(0)=1$, on obtient
$$\boxed{\forall u\in\mathbb R,\qquad g_n(u)\longrightarrow e^{-u^2/2}.}$$

### Q11
#### Solution

Par Q9, $0\le g_n(u)\le e^{-au^2}$ sur $\mathbb R$. Ce majorant est intégrable et indépendant de $n$. Le théorème de convergence dominée, Q10 et l’intégrale de Gauss donnent
$$\int_{\mathbb R}g_n(u)\,du\longrightarrow\sqrt{2\pi}.$$
Or, par $u=\sqrt n\,x$, le membre de gauche vaut $\sqrt n\int_{-1}^1 f(x)^n\,dx$. Donc
$$\boxed{\int_{-1}^1 f(x)^n\,dx\sim\sqrt{\frac{2\pi}{n}}.}$$
Sur $[0,+\infty[$, le même raisonnement fait intervenir la moitié de l’intégrale de Gauss, d’où la formule (1) :
$$\boxed{\int_0^1 f(x)^n\,dx\sim\sqrt{\frac{\pi}{2n}}.}$$

## Partie III — Formule de Stirling

### Q12
#### Solution

Dans l’intégrale de Q5, posons $t=n(1+x)$ pour $n\ge1$. Il vient
$$n!=n^{n+1}e^{-n}\int_{-1}^{+\infty}(1+x)^ne^{-nx}\,dx.$$
En posant
$$\begin{aligned}
I_n&=\int_{-1}^1(1+x)^ne^{-nx}\,dx,\\
J_n&=\int_1^{+\infty}(1+x)^ne^{-nx}\,dx,
\end{aligned}$$
on obtient par additivité
$$\boxed{n!=n^{n+1}e^{-n}(I_n+J_n).}$$

### Q13
#### Solution

Pour $x\ge1$, on a $1+x\le2x$. On a également la majoration exponentielle $1+x\le 2^x$ : la fonction $s\mapsto s^x$ est convexe sur $]0,+\infty[$, donc au-dessus de sa tangente en $1$ ; il suffit d’évaluer en $s=2$.

Par conséquent, l’intégrande de $J_n$ est majorée par $e^{-n(1-\ln 2)x}$. Comme $1-\ln 2>0$, l’intégration donne
$$\boxed{0\le J_n\le\frac{(2/e)^n}{n(1-\ln 2)}.}$$

### Q14
#### Solution

Posons $F(x)=(1+x)e^{-x}$ sur $[-1,1]$. Cette fonction est de classe $C^2$, avec $F'(x)=-xe^{-x}$ et $F''(x)=(x-1)e^{-x}$. Elle atteint son unique maximum $1$ en $0$, où $F''(0)=-1$. Elle est strictement positive sur $]-1,1[$ et ses valeurs aux bornes sont $0$ et $2/e<1$. Les hypothèses de Q11 sont vérifiées. Comme $I_n=\int_{-1}^1F(x)^n\,dx$,
$$\boxed{I_n\sim\sqrt{\frac{2\pi}{n}}.}$$

### Q15
#### Solution

La majoration de Q13 assure que $J_n=o(n^{-1/2})$. Ainsi $I_n+J_n\sim\sqrt{2\pi/n}$. En reportant dans Q12 et en simplifiant, on obtient
$$\boxed{n!\sim\sqrt{2\pi n}\left(\frac ne\right)^n.}$$

## Partie IV — Formule de Bernstein

### Q16
#### Solution

Dans Q2, prenons $x=1$ et posons $t=1-u$. Le facteur $e^n$ multiplié par $e^{-n(1-t)}$ donne $e^{nt}$. Après inversion des bornes,
$$\boxed{R_n(1)=\frac{n^{n+1}}{n!}\int_0^1(1-t)^ne^{nt}\,dt.}$$

### Q17
#### Solution

La fonction $H(t)=(1-t)e^t$ est le reflet $F(-t)$ de la fonction de Q14. Elle satisfait donc les hypothèses de la partie II sur $[-1,1]$. La formule (1) donne
$$\int_0^1 H(t)^n\,dt\sim\sqrt{\frac{\pi}{2n}}.$$
Par Q15,
$$\frac{n^{n+1}}{n!}\sim e^n\sqrt{\frac{n}{2\pi}}.$$
Le produit de ces équivalents dans Q16 donne
$$\boxed{R_n(1)\sim\frac{e^n}{2}.}$$
Par Q1, $e^{-n}T_n(1)=1-e^{-n}R_n(1)$ tend donc vers $1/2$, soit
$$\boxed{T_n(1)\sim\frac{e^n}{2}.}$$

## Partie V — Première répétition

### Q18
#### Solution

```python
def premiere_repetition(liste):
    vu = [False] * len(liste)
    for rang, boule in enumerate(liste, start=1):
        if vu[boule]:
            return rang
        vu[boule] = True
```

Le tableau est indexable de $0$ à $n$ et les boules sont numérotées de $1$ à $n$. Au moment du test, `vu[boule]` indique si le numéro a déjà été tiré. Une répétition est certaine parmi $n+1$ tirages ; **le rang renvoyé est donc $X$**.

### Q19
#### Solution

Pour $2\le k\le n+1$, imposons $U_j=j$ pour $1\le j<k$, puis $U_k=1$. Les $k-1$ premiers tirages sont alors distincts et le $k$-ième répète le premier. Cet événement a pour probabilité $n^{-k}$ par indépendance et uniformité. Ainsi
$$\boxed{P(X=k)\ge n^{-k}>0.}$$

### Q20
#### Solution

Notons $A_k=\{X>k\}$. Pour $0\le k\le n-1$, l’événement $A_k$ contient $\{X=n+1\}$, de probabilité strictement positive par Q19. Puisque $A_{k+1}\subset A_k$, la définition de la probabilité conditionnelle donne
$$\boxed{P(X>k+1)=P(X>k+1\mid X>k)\,P(X>k).}$$

### Q21
#### Solution

Sur $A_k$, les $k$ premiers tirages sont distincts. Pour chaque suite fixée de ces tirages, l’indépendance et l’uniformité de $U_{k+1}$ laissent $n-k$ choix sur $n$ permettant $A_{k+1}$. Cette proportion ne dépend pas de la suite. Par Q20,
$$P(A_{k+1})=\frac{n-k}{n}P(A_k).$$
Comme $P(A_0)=1$, l’itération donne, pour $0\le k\le n$,
$$P(A_k)=\prod_{j=0}^{k-1}\frac{n-j}{n},$$
avec la convention du produit vide en $k=0$. Ainsi
$$\boxed{P(X>k)=\frac{n!}{n^k(n-k)!}.}$$

### Q22
#### Solution

Pour une issue telle que $X=m$, les entiers $k$ de $0$ à $n$ vérifiant $X>k$ sont exactement $0,\ldots,m-1$, car $m\le n+1$. Ainsi $X=\sum_{k=0}^n\mathbf 1_{\{X>k\}}$. Par linéarité de l’espérance,
$$\boxed{\mathbb E[X]=\sum_{k=0}^nP(X>k).}$$

### Q23
#### Solution

Par Q21 et Q22, en posant $j=n-k$,
$$\begin{aligned}
\mathbb E[X]
&=\sum_{k=0}^n\frac{n!}{n^k(n-k)!}\\
&=\frac{n!}{n^n}\sum_{j=0}^n\frac{n^j}{j!}\\
&=\frac{n!}{n^n}T_n(1).
\end{aligned}$$
Le premier facteur est équivalent à $\sqrt{2\pi n}\,e^{-n}$ par Q15, et le second à $e^n/2$ par Q17. Donc
$$\boxed{\mathbb E[X]\sim\sqrt{\frac{\pi n}{2}}.}$$

## Bilan

La fraction $e^{-nx}T_n(x)$ de la série exponentielle retenue par la troncature tend vers $1$ si $0<x<1$, vers $1/2$ si $x=1$, et vers $0$ si $x>1$. C’est la valeur critique $x=1$ qui intervient dans l’expression exacte de l’espérance : la première répétition survient en moyenne à un rang d’ordre $\sqrt n$.
