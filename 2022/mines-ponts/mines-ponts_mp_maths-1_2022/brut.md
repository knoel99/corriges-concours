# Mines-Ponts MP — Maths 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e7e0ac59db5ae40fba6655e1433c1b624c8bad95#diff-60901af1bd73e4318ca353078ddfee5dd5b91a78fdbd28aeb692991f0119a33b) |

## Présentation du sujet

L'épreuve, d'une durée de trois heures sans calculatrice, établit la formule asymptotique de Hardy et Ramanujan pour le nombre $p_n$ de partitions de $n$. Les parties A et B construisent la fonction génératrice $P$ sur le disque $D=\{z\in\mathbb C:|z|<1\}$ et en extraient les coefficients. Les parties C à F contrôlent l'intégrale ainsi obtenue, en module puis par approximation gaussienne. La partie G conclut à l'aide de l'équivalent admis de $P(e^{-t})$.

## Partie A — Fonctions $L$ et $P$

### Q1
#### Solution
Pour $z\in D$, la majoration $|z^n/n|\le |z|^n$ donne la **convergence absolue** par comparaison à une série géométrique. Pour $x\in(-1,1)$, la série géométrique converge uniformément sur le segment joignant $0$ à $x$. En l'intégrant terme à terme, on trouve
$$\boxed{L(x)=\int_0^x\frac{ds}{1-s}=-\ln(1-x)}$$

### Q2
#### Solution
La série des dérivées des fonctions $t\mapsto (tz)^n/n$ converge normalement sur $[0,1]$, son terme général étant majoré en module par $|z|^n$. La dérivation terme à terme donne
$$\frac{d}{dt}L(tz)=\sum_{n\ge1}z^nt^{n-1}=\frac{z}{1-tz}.$$
Ainsi la dérivée de $(1-tz)e^{L(tz)}$ est nulle. Cette fonction vaut $1$ en $0$ ; en l'évaluant en $1$, on obtient
$$\boxed{\exp(L(z))=\frac{1}{1-z}}$$

### Q3
#### Solution
Avec $r=|z|$, l'inégalité triangulaire et Q1 donnent
$$\boxed{|L(z)|\le L(r)=-\ln(1-r)}$$
Par ailleurs, pour $n\ge1$,
$$|L(z^n)|\le\sum_{j\ge1}r^{nj}\le\frac{r^n}{1-r}.$$
La série $\sum_{n\ge1}L(z^n)$ est donc absolument convergente. Son exponentielle $P(z)$ est non nulle et, en posant $F_N(z)=\prod_{k=1}^N(1-z^k)^{-1}$, la continuité de l'exponentielle et Q2 donnent **$F_N(z)\to P(z)$**.

## Partie B — Développement de $P$ en série entière

### Q4
#### Solution
Dans une liste de $\mathcal P_{n,N}$, on a $0\le a_k\le\lfloor n/k\rfloor$ : l'ensemble est fini. L'ajout d'une dernière coordonnée nulle définit une injection dans $\mathcal P_{n,N+1}$. Si $N\ge\max(n,1)$, toute liste de ce dernier ensemble vérifie $a_{N+1}=0$, car $N+1>n$. L'injection est alors bijective. Ainsi **$p_{n,N}$ croît au sens large en $N$ et se stabilise dès $\max(n,1)$**. En particulier, $p_0=1$.

### Q5
#### Solution
Pour $N=1$, l'unique liste est $(n)$ : l'identité est celle de la série géométrique. Supposons-la établie au rang $N$. En classant les listes suivant la valeur $j$ de $a_{N+1}$, on obtient
$$p_{n,N+1}=\sum_{j=0}^{\lfloor n/(N+1)\rfloor}p_{n-(N+1)j,N}.$$
C'est le coefficient de $z^n$ dans le produit de la série au rang $N$ par $\sum_{j\ge0}z^{(N+1)j}$. Le produit de Cauchy est licite par convergence absolue dans $D$ et donne l'identité au rang $N+1$. Ainsi
$$\boxed{F_N(z)=\sum_{n\ge0}p_{n,N}z^n}$$

### Q6
#### Solution
Posons $\Delta_{n,N}=p_{n,N+1}-p_{n,N}\ge0$, avec la convention $p_{n,0}=0$. Pour $r=|z|<1$, le télescopage suivi de Q5 donne
$$\sum_{N=0}^{M-1}\sum_{n\ge0}\Delta_{n,N}r^n=F_M(r).$$
Le membre de droite tend vers $P(r)<\infty$. La famille $(\Delta_{n,N}z^n)_{n,N\ge0}$ est donc sommable. En sommant d'abord en $n$, puis en faisant tendre $M$ vers l'infini, on obtient $\lim_M F_M(z)=P(z)$. En sommant d'abord en $N$, on obtient $p_n z^n$ pour chaque $n$, d'où
$$\boxed{P(z)=\sum_{n\ge0}p_nz^n}$$
Le rayon est au moins $1$. Comme $p_n\ge1$ (partition en parts $1$ pour $n\ge1$), la série diverge en $1$. **Son rayon vaut $1$.**

### Q7
#### Solution
Pour $t>0$, la série de $P(e^{-t+i\theta})$ converge normalement en $\theta$, car la somme des majorants vaut $P(e^{-t})$. Après multiplication par $e^{-in\theta}$, on intègre terme à terme sur $[-\pi,\pi]$. L'intégrale de $e^{i(k-n)\theta}$ vaut $2\pi$ si $k=n$, et $0$ sinon. Ainsi
$$p_n=\frac{e^{nt}}{2\pi}\int_{-\pi}^{\pi}e^{-in\theta}P(e^{-t+i\theta})\,d\theta.$$
Puisque $P(e^{-t})>0$, on a la formule (1) :
$$\boxed{p_n=\frac{e^{nt}P(e^{-t})}{2\pi}\int_{-\pi}^{\pi}e^{-in\theta}\frac{P(e^{-t+i\theta})}{P(e^{-t})}\,d\theta}$$

## Partie C — Contrôle de $P$

### Q8
#### Solution
Pour $0\le x<1$, Q2 donne
$$\begin{aligned}
\ln\left|\frac{1-x}{1-xe^{i\theta}}\right|
&=\Re L(xe^{i\theta})-L(x)\\
&=-\sum_{m\ge1}\frac{x^m}{m}(1-\cos(m\theta))\\
&\le -x(1-\cos\theta).
\end{aligned}$$
En exponentiant, on obtient la première majoration. Appliquons-la à $(x^k,k\theta)$, multiplions les inégalités pour $1\le k\le N$, puis passons à la limite. L'exposant majorant est $-\sum_{k\ge1}x^k(1-\cos(k\theta))$, somme de deux séries géométriques, l'une prise en partie réelle. Il vient
$$\boxed{\left|\frac{P(xe^{i\theta})}{P(x)}\right|\le\exp\left(-\frac{1}{1-x}+\Re\frac{1}{1-xe^{i\theta}}\right)}$$

### Q9
#### Solution
Posons $d=1-x$ et $\delta=1-\cos\theta$. La partie réelle de $(1-xe^{i\theta})^{-1}$ est $(1-x\cos\theta)/(d^2+2x\delta)$. Par réduction au même dénominateur,
$$\begin{aligned}
B:=\frac1{1-x}-\Re\frac1{1-xe^{i\theta}}
&=\frac{x(1+x)\delta}{d(d^2+2x\delta)}\\
&\ge\frac{x\delta}{d(d^2+2x\delta)}.
\end{aligned}$$
Si $x\delta\le d^2$, cette dernière borne est au moins $x\delta/(3d^3)$, donc au moins $\delta/(6d^3)$ puisque $x\ge1/2$. Si $x\delta>d^2$, elle est au moins $1/(3d)$. Q8 donne donc l'alternative
$$\boxed{\left|\frac{P(xe^{i\theta})}{P(x)}\right|\le e^{-\delta/(6d^3)}\quad\text{ou}\quad\left|\frac{P(xe^{i\theta})}{P(x)}\right|\le e^{-1/(3d)}}$$

## Partie D — Intermède : quelques estimations de sommes

### Q10
#### Solution
Fixons $n\ge1$ et $\alpha>0$. La fonction $g(x)=(1-e^{-x})/x$ se prolonge en une fonction développable en série entière au voisinage de $0$, avec $g(0)=1$. Ainsi $\varphi_{n,\alpha}(x)=e^{-\alpha x}g(x)^{-n}$ se prolonge en une fonction de classe $C^1$ au voisinage de $0$.

À l'infini, $\varphi_{n,\alpha}(x)=O(x^ne^{-\alpha x})$. Sa dérivée vérifie
$$\varphi'_{n,\alpha}(x)=\varphi_{n,\alpha}(x)\left(\frac nx-\alpha-\frac{n}{e^x-1}\right).$$
Le facteur entre parenthèses est borné à l'infini, d'où la même majoration pour la dérivée. Ainsi **$\varphi_{n,\alpha}$ et $\varphi'_{n,\alpha}$ sont intégrables sur $(0,+\infty)$**.

### Q11
#### Solution
Pour $t>0$ fixé, le terme général de $S_{n,\alpha}(t)$ est strictement positif et équivalent, lorsque $k\to\infty$, à $k^ne^{-\alpha kt}$, terme d'une série convergente. Notons $\varphi=\varphi_{n,\alpha}$, prolongée en $0$ comme en Q10. Sur chaque intervalle $[kt,(k+1)t]$, une intégration par parties donne
$$\int_{kt}^{(k+1)t}\varphi(x)\,dx=t\varphi((k+1)t)-\int_{kt}^{(k+1)t}(x-kt)\varphi'(x)\,dx.$$
La somme des modules des intégrales correctives est majorée par $t\int_0^\infty|\varphi'(x)|\,dx$. Comme $t\sum_{k\ge1}\varphi(kt)=t^{n+1}S_{n,\alpha}(t)$, on obtient
$$\int_0^\infty\varphi(x)\,dx=t^{n+1}S_{n,\alpha}(t)-\sum_{k\ge0}\int_{kt}^{(k+1)t}(x-kt)\varphi'(x)\,dx.$$
Le contrôle précédent du reste donne, lorsque $t\to0^+$,
$$\boxed{S_{n,\alpha}(t)=\frac{1}{t^{n+1}}\int_0^\infty\frac{x^ne^{-\alpha x}}{(1-e^{-x})^n}\,dx+O(t^{-n})}$$

### Q12
#### Solution
Pour $x>0$, on a $xe^{-x}/(1-e^{-x})=\sum_{k\ge1}xe^{-kx}$. Par changement de variable puis intégration par parties, $\int_0^\infty xe^{-kx}\,dx=1/k^2$. Les intégrales des valeurs absolues ont donc une somme finie, ce qui justifie l'intégration terme à terme :
$$\boxed{\int_0^\infty\frac{xe^{-x}}{1-e^{-x}}\,dx=\sum_{k\ge1}\frac1{k^2}=\frac{\pi^2}{6}}$$

## Partie E — Contrôle des fonctions caractéristiques

### Q13
#### Solution
Écrivons $\mathbb E(e^{i\theta X})$ pour désigner $\Phi_X(\theta)=\mathbb E(\cos(\theta X))+i\mathbb E(\sin(\theta X))$. La formule de transfert appliquée au cosinus et au sinus donne
$$\Phi_X(\theta)=\sum_{a\in X(\Omega)}e^{i\theta a}\mathbb P(X=a).$$
L'inégalité triangulaire appliquée à cette somme donne
$$\boxed{|\Phi_X(\theta)|\le\mathbb E(|e^{i\theta X}|)=1}$$

### Q14
#### Solution
La loi géométrique considérée est portée par $\mathbb N^*$, avec $\mathbb P(X=r)=pq^{r-1}$ pour $r\ge1$. On a
$$\Phi_{aX+b}(\theta)=p e^{i(a+b)\theta}\sum_{j\ge0}(q e^{ia\theta})^j.$$
La raison est de module $q<1$, d'où
$$\boxed{\Phi_{aX+b}(\theta)=\frac{p e^{i(a+b)\theta}}{1-qe^{ia\theta}}}$$

### Q15
#### Solution
Pour tout $k\in\mathbb N$, la série $\sum_{r\ge1}r^kpq^{r-1}$ converge par le critère de d'Alembert ; c'est $\mathbb E(X^k)$. La série obtenue en dérivant $k$ fois les termes de $\sum_{r\ge1}pq^{r-1}e^{ir\theta}$ est normalement convergente sur $\mathbb R$ par ce même majorant. La dérivation terme à terme à tout ordre montre que **$\Phi_X$ est de classe $C^\infty$** et que
$$\boxed{\Phi_X^{(k)}(0)=i^k\mathbb E(X^k)}$$

### Q16
#### Solution
Q14 donne la formule au rang $0$ avec $P_0=1$. Posons $w=qe^{i\theta}$, de sorte que $w'=iw$. En dérivant la formule au rang $k$ et en réduisant au dénominateur $(1-w)^{k+2}$, on obtient au rang suivant le polynôme
$$P_{k+1}(w)=(1+kw)P_k(w)+w(1-w)P_k'(w).$$
Il est indépendant de $p$ et $P_{k+1}(0)=P_k(0)$. Ainsi, pour tout $k$, on a $P_k(0)=1$ et
$$\boxed{\Phi_X^{(k)}(\theta)=p i^k e^{i\theta}\frac{P_k(qe^{i\theta})}{(1-qe^{i\theta})^{k+1}}}$$

### Q17
#### Solution
En $\theta=0$, Q15 et Q16 donnent $\mathbb E(X^k)=P_k(q)/p^k$. Comme $P_k(0)=1$, il existe un polynôme $R_k$ tel que $P_k(w)-1=wR_k(w)$. Prenons $C_k=1+\max_{[0,1]}|R_k|$, indépendant de $p$. Alors
$$\boxed{\left|\mathbb E(X^k)-\frac1{p^k}\right|\le\frac{C_kq}{p^k}}$$

### Q18
#### Solution
La récurrence de Q16 donne $P_1=1$, donc $\mu=\mathbb E(X)=1/p$. Par la formule du binôme et puisque $(\mu-\mu)^4=0$,
$$\mathbb E((X-\mu)^4)=\sum_{j=0}^4\binom4j(-\mu)^{4-j}\big(\mathbb E(X^j)-\mu^j\big).$$
Par Q17, chaque terme est majoré en module par $\binom4j C_jq/p^4$. Avec $K=\sum_{j=0}^4\binom4j C_j$, il vient
$$\boxed{\mathbb E((X-\mathbb E(X))^4)\le\frac{Kq}{p^4}}$$

### Q19
#### Solution
Les inégalités $|Y|^j\le1+Y^4$ pour $j=2,3$ assurent l'existence des moments demandés. Par Cauchy-Schwarz appliquée à $1$ et $Y^2$,
$$\boxed{\mathbb E(Y^2)\le(\mathbb E(Y^4))^{1/2}}$$
En l'appliquant ensuite à $|Y|$ et $Y^2$, on obtient
$$\mathbb E(|Y|^3)\le\big(\mathbb E(Y^2)\mathbb E(Y^4)\big)^{1/2}\le\big(\mathbb E(Y^4)\big)^{3/4}.$$

### Q20
#### Solution
La formule de Taylor avec reste intégral donne, pour tout $u\in\mathbb R$,
$$e^{iu}-1-iu+\frac{u^2}{2}=\frac{(iu)^3}{2}\int_0^1(1-s)^2e^{isu}\,ds.$$
Le module du reste est donc **au plus $|u|^3/6$**. En prenant $u=\theta Y$, puis l'espérance, le terme linéaire disparaît puisque $Y$ est centrée. Q19 donne
$$\left|\Phi_Y(\theta)-1+\frac{\mathbb E(Y^2)\theta^2}{2}\right|\le\frac{|\theta|^3}{6}\big(\mathbb E(Y^4)\big)^{3/4}.$$
C'est plus fort que la borne demandée avec le coefficient $1/3$.

### Q21
#### Solution
Pour $v\ge0$, le reste intégral à l'ordre $1$ donne $|e^{-v}-1+v|\le v^2/2$, car $e^{-s}\le1$ pour $0\le s\le v$. Prenons $v=\mathbb E(Y^2)\theta^2/2$. Par Q19, $v^2/2\le\theta^4\mathbb E(Y^4)/8$. L'inégalité triangulaire et Q20 entraînent
$$\boxed{\left|\Phi_Y(\theta)-e^{-\mathbb E(Y^2)\theta^2/2}\right|\le\frac{|\theta|^3}{3}\big(\mathbb E(Y^4)\big)^{3/4}+\frac{\theta^4}{8}\mathbb E(Y^4)}$$

## Partie F — Convergence vers une gaussienne

### Q22
#### Solution
Par télescopage,
$$\prod_{k=1}^n z_k-\prod_{k=1}^n u_k
=\sum_{k=1}^n\left(\prod_{j<k}z_j\right)(z_k-u_k)\left(\prod_{j>k}u_j\right),$$
où les produits vides valent $1$. Les deux produits encadrant chaque différence sont de module au plus $1$. D'où
$$\boxed{\left|\prod_{k=1}^nz_k-\prod_{k=1}^nu_k\right|\le\sum_{k=1}^n|z_k-u_k|}$$

### Q23
#### Solution
Posons $r_k=e^{-kt}$. Par Q16, $P_1=1$ et $P_2(w)=1+w$, d'où $\mathbb E(Z_k)=1/(1-r_k)$ et $\operatorname{Var}(Z_k)=r_k/(1-r_k)^2$. Q14 appliquée à $Y_k=k(Z_k-\mathbb E(Z_k))$ donne
$$\Phi_{Y_k}(\theta)=\exp\left(-i\theta\frac{kr_k}{1-r_k}\right)\frac{1-r_k}{1-r_ke^{ik\theta}}.$$
Dans le produit jusqu'au rang $N$, la somme des $kr_k/(1-r_k)$ tend vers $m_t=S_{1,1}(t)$. Le produit des quotients est $F_N(e^{-t+i\theta})/F_N(e^{-t})$. Ainsi
$$\boxed{\lim_{N\to\infty}\prod_{k=1}^N\Phi_{Y_k}(\theta)=e^{-im_t\theta}\frac{P(e^{-t+i\theta})}{P(e^{-t})}=h(t,\theta)}$$

Notons $v_k=\mathbb E(Y_k^2)=k^2r_k/(1-r_k)^2$ et $M_k=\mathbb E(Y_k^4)$. On a $\sum_{k\ge1}v_k=\sigma_t^2$ et, par Q18,
$$M_k\le K\frac{k^4r_k}{(1-r_k)^4}.$$
Comparons les produits de $\Phi_{Y_k}(\theta)$ et de $e^{-v_k\theta^2/2}$ par Q22 : tous les facteurs sont de module au plus $1$ par Q13 ou par positivité de $v_k$. Par Q21, l'erreur est majorée par la somme des $|\theta|^3M_k^{3/4}/3+\theta^4 M_k/8$. Or les sommes des $M_k^{3/4}$ et des $M_k$ sont respectivement majorées par $K^{3/4}S_{3,3/4}(t)$ et $KS_{4,1}(t)$, finies par Q11. Le passage à la limite donne, en relâchant les constantes, l'inégalité (2) :
$$\boxed{\left|h(t,\theta)-e^{-\sigma_t^2\theta^2/2}\right|\le K^{3/4}|\theta|^3 S_{3,3/4}(t)+K\theta^4 S_{4,1}(t)}$$

### Q24
#### Solution
Q11 et l'intégrale admise après Q12 donnent $\sigma_t^2=\pi^2/(3t^3)+O(t^{-2})$. Par positivité,
$$\boxed{\sigma_t\sim\frac{\pi}{\sqrt3\,t^{3/2}}}$$
De même, Q11 et Q12 donnent $m_t=\pi^2/(6t^2)+O(t^{-1})$. Par Q11, on a aussi $S_{3,3/4}(t)=O(t^{-4})$ et $S_{4,1}(t)=O(t^{-5})$. Dans (2), pour $\theta=u/\sigma_t$ et $u$ fixé, les deux termes de droite sont donc respectivement $O_u(t^{1/2})$ et $O_u(t)$. Ainsi $h(t,u/\sigma_t)\to e^{-u^2/2}$. Comme $(m_t-\pi^2/(6t^2))/\sigma_t=O(t^{1/2})$, le facteur de phase dans $j$ tend vers $1$. Par conséquent,
$$\boxed{j(t,u)\xrightarrow[t\to0^+]{}e^{-u^2/2}}$$

### Q25
#### Solution
Le quotient $(1-\cos\theta)/\theta^2$ se prolonge en $0$ par $1/2$ et est strictement positif sur le compact $[-\pi,\pi]$. Son minimum $\alpha$ est donc strictement positif, d'où $1-\cos\theta\ge\alpha\theta^2$.

Par Q24, choisissons $C>0$ et $0<t_0\le\ln2$ tels que $\sigma_t\le Ct^{-3/2}$ pour $0<t\le t_0$. Posons $x=e^{-t}$ ; alors $x\ge1/2$ et $1-x\le t$. Le module de $h$ est celui du quotient de Q9. Dans le premier cas de Q9,
$$\frac{1-\cos\theta}{6(1-x)^3}\ge\frac{\alpha}{6C^2}(\sigma_t\theta)^2.$$
Dans le second cas, puisque $|\theta|\le\pi$,
$$\frac1{3(1-x)}\ge\frac{(\sigma_t|\theta|)^{2/3}}{3(C\pi)^{2/3}}.$$
Avec $\beta=\alpha/(6C^2)$ et $\gamma=1/(3(C\pi)^{2/3})$, on a donc
$$\boxed{|h(t,\theta)|\le e^{-\beta(\sigma_t\theta)^2}\quad\text{ou}\quad |h(t,\theta)|\le e^{-\gamma(\sigma_t|\theta|)^{2/3}}}$$

### Q26
#### Solution
Prolongeons par zéro l'intégrande restreint à $[-\pi\sigma_t,\pi\sigma_t]$, et notons $f_t$ la fonction obtenue sur $\mathbb R$. La convergence normale de Q7 donne la continuité de $j(t,\cdot)$, donc $f_t$ est continue par morceaux. Comme $\sigma_t\to\infty$, Q24 donne $f_t(u)\to e^{-u^2/2}$ pour chaque $u$. Le facteur de phase de $j$ est de module $1$, donc Q25 assure que, pour $0<t\le t_0$,
$$|f_t(u)|\le e^{-\beta u^2}+e^{-\gamma |u|^{2/3}}.$$
Ce majorant est intégrable sur $\mathbb R$ : pour le second terme, poser $s=|u|^{2/3}$ sur chaque demi-droite. Le théorème de convergence dominée et l'intégrale gaussienne admise donnent
$$\boxed{\int_{-\pi\sigma_t}^{\pi\sigma_t}j(t,u)\,du\longrightarrow\sqrt{2\pi}}$$

## Partie G — La conclusion

### Q27
#### Solution
Prenons $t=\pi/\sqrt{6n}$, de sorte que $n=\pi^2/(6t^2)$. Par définition de $j$, l'intégrande de (1) vaut alors $j(t,\sigma_t\theta)$. En posant $u=\sigma_t\theta$, on obtient
$$p_n=\frac{e^{nt}P(e^{-t})}{2\pi\sigma_t}\int_{-\pi\sigma_t}^{\pi\sigma_t}j(t,u)\,du.$$
Lorsque $n\to\infty$, on a $t\to0^+$. En utilisant Q26 et l'équivalent admis de $P(e^{-t})$, il vient
$$p_n\sim\frac{\sqrt t}{2\pi\sigma_t}\exp\left(nt+\frac{\pi^2}{6t}\right).$$
L'exposant vaut exactement $2nt=\pi\sqrt{2n/3}$. D'après Q24, le préfacteur est équivalent à $\sqrt3\,t^2/(2\pi^2)=1/(4\sqrt3\,n)$. Finalement,
$$\boxed{p_n\sim\frac{1}{4\sqrt3\,n}\exp\left(\pi\sqrt{\frac{2n}{3}}\right)}$$

## Bilan

Le choix de $t$ accorde la phase de l'intégrale d'extraction avec le centrage gaussien à l'échelle $\sigma_t$. L'intégrale normalisée fournit le facteur $\sqrt{2\pi}$ ; le changement d'échelle et l'équivalent admis de $P(e^{-t})$ déterminent le préfacteur de Hardy et Ramanujan.
