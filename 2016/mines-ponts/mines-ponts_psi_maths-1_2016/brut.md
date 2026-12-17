# Mines-Ponts PSI — Maths 1 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures étudie le premier retour à zéro d’une marche aléatoire symétrique sur les entiers. La partie A fournit un développement en série entière. Les parties B et C relient le comportement d’une série entière au voisinage de $1$ à celui de ses sommes partielles, puis de ses coefficients. La partie D applique ces résultats aux probabilités de non-retour et détermine la loi du premier retour.

## Partie A — Préliminaire

### Q1
#### Solution

Pour $|x|<1$, on applique le développement du binôme à $(1-x)^{-1/2}$. Le coefficient constant vaut $1$ et, pour $k\ge 1$, le coefficient de $x^k$ est
$$
\begin{aligned}
c_k
&=\frac{1\cdot 3\cdots(2k-1)}{2^k k!}\\
&=\frac{(2k)!}{4^k(k!)^2}.
\end{aligned}
$$
En effet, le produit des facteurs pairs de $(2k)!$ vaut $2^k k!$. La formule pour $c_k$ vaut aussi pour $k=0$, d’où
$$\boxed{\frac{1}{\sqrt{1-x}}=\sum_{k=0}^{\infty}\frac{\binom{2k}{k}}{4^k}x^k}$$

## Partie B — Identité de Karamata

### Q2
#### Solution

La série considérée a pour somme $f(x^{p+1})$. Pour $0<x<1$, la factorisation de $1-x^{p+1}$ donne
$$
\sqrt{1-x}\,f(x^{p+1})
=\frac{\sqrt{1-x^{p+1}}\,f(x^{p+1})}{\sqrt{\sum_{j=0}^p x^j}}.
$$
Lorsque $x\to1^-$, le numérateur tend vers $\sqrt\pi$ par hypothèse et le dénominateur vers $\sqrt{p+1}$. Ainsi
$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{\infty}a_k x^{(p+1)k}=\sqrt{\frac{\pi}{p+1}}}$$

### Q3
#### Solution

En $0^+$, l’intégrande est équivalent à $t^{-1/2}$, intégrable en $0$. Pour $t\ge 1$, il est positif et majoré par $e^{-(p+1)t}$, intégrable à l’infini. Le changement de variable $u=(p+1)t$ donne alors
$$
\begin{aligned}
I_p:=\int_0^{+\infty}\frac{e^{-(p+1)t}}{\sqrt t}\,\mathrm dt
&=\frac{1}{\sqrt{p+1}}\int_0^{+\infty}\frac{e^{-u}}{\sqrt u}\,\mathrm du\\
&=\sqrt{\frac{\pi}{p+1}}.
\end{aligned}
$$
D’après Q2,
$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{\infty}a_k x^{(p+1)k}=I_p}$$

### Q4
#### Solution

Le polynôme $Q$ est borné sur $[-1,1]$. La série pondérée par $Q(x^k)$ et l’intégrale pondérée par $Q(e^{-t})$ convergent donc absolument, par comparaison respectivement avec $\sum |a_k x^k|$ et avec l’intégrale de Q3 pour $p=0$.

Pour le monôme $Q(z)=z^p$, l’identité demandée est exactement Q3. Tout polynôme étant une combinaison linéaire **finie** de monômes, la linéarité de la somme, de la limite et de l’intégrale donne
$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{\infty}a_k x^k Q(x^k)=\int_0^{+\infty}\frac{e^{-t}Q(e^{-t})}{\sqrt t}\,\mathrm dt}$$

### Q5
#### Solution

Pour $0<t\le 1$, on a $e^{-t}\ge e^{-1}$, donc $e^{-t}h(e^{-t})=1$. Pour $t>1$, ce produit est nul. L’intégrale converge et vaut
$$
\begin{aligned}
\int_0^{+\infty}\frac{e^{-t}h(e^{-t})}{\sqrt t}\,\mathrm dt
&=\int_0^1\frac{\mathrm dt}{\sqrt t}\\
&=\boxed{2}.
\end{aligned}
$$

### Q6
#### Solution

Pour $0<x<1$, la suite $(x^k)$ tend vers $0$. À partir d’un certain rang, $x^k<e^{-1}$ et $h(x^k)=0$. Pour $x=0$, seul le terme d’indice $0$ peut être non nul, avec la convention $x^0=1$. **La série converge absolument, car elle n’a qu’un nombre fini de termes non nuls.**

### Q7
#### Solution

Posons $x_n=e^{-1/n}$ pour $n\ge 1$. L’inégalité $x_n^k\ge e^{-1}$ équivaut à $k\le n$. Ainsi $x_n^k h(x_n^k)$ vaut $1$ pour $0\le k\le n$ et $0$ ensuite. Comme $x_n\to1^-$, l’identité admise et Q5 donnent
$$
\sqrt{1-e^{-1/n}}\sum_{k=0}^{n}a_k\longrightarrow 2.
$$
Or $1-e^{-1/n}\sim 1/n$. Par conséquent,
$$\boxed{\sum_{k=0}^{n}a_k\underset{n\to\infty}{\sim}2\sqrt n}$$

## Partie C — Théorème taubérien

Dans cette partie, $(a_n)$ est décroissante, à termes positifs, et ses sommes partielles vérifient $S_n\sim 2\sqrt n$.

### Q8
#### Solution

Posons $r=[\alpha n]$ et $s=[\beta n]$. Pour les indices considérés, $r<n<s$. Par décroissance, chacun des $s-n$ termes de $S_s-S_n$ est inférieur ou égal à $a_n$. Chacun des $n-r$ termes de $S_n-S_r$ est supérieur ou égal à $a_n$. En divisant par ces nombres de termes, on obtient
$$\boxed{\frac{S_{[\beta n]}-S_n}{[\beta n]-n}\le a_n\le\frac{S_n-S_{[\alpha n]}}{n-[\alpha n]}}$$

### Q9
#### Solution

De $\gamma n-1<[\gamma n]\le\gamma n$, on déduit que $[\gamma n]/n\to\gamma$. Comme $\gamma>0$, on peut passer à l’inverse pour $n$ assez grand :
$$\boxed{\lim_{n\to\infty}\frac{n}{[\gamma n]}=\frac1\gamma}$$
Par ailleurs, $m_n=[\gamma n]$ tend vers l’infini. L’hypothèse sur les sommes partielles donne
$$
\frac{S_{m_n}}{\sqrt n}=\frac{S_{m_n}}{\sqrt{m_n}}\sqrt{\frac{m_n}{n}}.
$$
Les deux facteurs tendent respectivement vers $2$ et $\sqrt\gamma$. Ainsi
$$\boxed{\lim_{n\to\infty}\frac{S_{[\gamma n]}}{\sqrt n}=2\sqrt\gamma}$$

### Q10
#### Solution

Pour $\gamma=\alpha$ ou $\gamma=\beta$, posons, pour $n$ assez grand,
$$
\begin{aligned}
D_n(\gamma)
&=\sqrt n\,\frac{S_{[\gamma n]}-S_n}{[\gamma n]-n}\\
&=\frac{S_{[\gamma n]}/\sqrt n-S_n/\sqrt n}{[\gamma n]/n-1}.
\end{aligned}
$$
D’après Q9, ce quotient tend vers $2(\sqrt\gamma-1)/(\gamma-1)$, car $\gamma\ne 1$. L’encadrement de Q8, multiplié par $\sqrt n$, a pour bornes $D_n(\beta)$ et $D_n(\alpha)$. Pour tout $\varepsilon>0$ et tout $n$ assez grand, il vient
$$\boxed{\frac{2(\sqrt\beta-1)}{\beta-1}-\varepsilon\le\sqrt n\,a_n\le\frac{2(1-\sqrt\alpha)}{1-\alpha}+\varepsilon}$$

### Q11
#### Solution

Pour $\gamma\ne1$, le quotient $2(\sqrt\gamma-1)/(\gamma-1)$ se simplifie en $2/(1+\sqrt\gamma)$ et tend vers $1$ lorsque $\gamma\to1$. Soit $\eta>0$. Choisissons $\beta>1$ et $\alpha<1$ positif assez proches de $1$ pour que les deux constantes de Q10 soient à moins de $\eta/2$ de $1$. Avec $\varepsilon=\eta/2$, Q10 donne $|\sqrt n\,a_n-1|<\eta$ pour $n$ assez grand. Ainsi
$$\boxed{\lim_{n\to\infty}\sqrt n\,a_n=1}$$

## Partie D — Marche aléatoire

Désormais, $S_n$ désigne la position de la marche à la date $n$. Notons $u_n=\mathbb P(S_n=0)$ et $v_n=\mathbb P(E_n)$, où $E_n=\{T>n\}$. On a $u_0=v_0=1$.

### Q12
#### Solution

Posons $m=n-k$. Par indépendance des pas, chacune des deux probabilités est le produit de $m$ facteurs égaux à $1/2$, puisque chaque signe prescrit a cette probabilité. Leur valeur commune est $2^{-m}$, d’où
$$\boxed{\mathbb P(X_{k+1}=i_1,\ldots,X_n=i_m)=\mathbb P(X_1=i_1,\ldots,X_m=i_m)}$$

### Q13
#### Solution

Pour $j=(j_1,\ldots,j_m)\in\mathbb Z^m$, posons $j_0=0$. Prescrire $S_{k+r}-S_k=j_r$ pour $1\le r\le m$ revient, par différences successives, à prescrire $X_{k+r}=j_r-j_{r-1}$. De même, prescrire $S_r=j_r$ revient à prescrire $X_r=j_r-j_{r-1}$.

Si l’une des différences n’est pas dans $\{-1,1\}$, les deux probabilités sont nulles. Sinon elles sont égales par Q12. Ainsi
$$\boxed{\mathbb P\big((S_{k+r}-S_k)_{r=1}^{m}=j\big)=\mathbb P\big((S_r)_{r=1}^{m}=j\big)}$$

### Q14
#### Solution

Pour $0<k<n$, on peut écrire
$$
A_k^n=\{S_k=0\}\cap\bigcap_{r=1}^{n-k}\{S_{k+r}-S_k\ne0\}.
$$
Le premier événement ne dépend que des $k$ premiers pas, le second des $n-k$ suivants. Ils sont indépendants. Par Q13, le second a pour probabilité $v_{n-k}$. Aux extrémités, $A_0^n=E_n$ et $A_n^n=\{S_n=0\}$. Puisque $u_0=v_0=1$, on a dans tous les cas
$$\boxed{\mathbb P(A_k^n)=\mathbb P(S_k=0)\,\mathbb P(E_{n-k})}$$

### Q15
#### Solution

Toute trajectoire possède un unique dernier instant de passage en zéro entre $0$ et $n$, puisque $S_0=0$. Pour $n\ge1$, l’événement où cet instant est $k$ est exactement $A_k^n$. Ces événements forment donc une partition de $\Omega$. En sommant Q14, on obtient
$$\boxed{\sum_{k=0}^n u_k v_{n-k}=1}$$
Pour $n=0$, l’identité se réduit à $u_0v_0=1$.

### Q16
#### Solution

Posons $U(x)=\sum_{n\ge0}u_nx^n$ et $V(x)=\sum_{n\ge0}v_nx^n$. Ces séries convergent absolument pour $|x|<1$, leurs coefficients étant dans $[0,1]$. Le produit de Cauchy et Q15 donnent
$$
\begin{aligned}
U(x)V(x)
&=\sum_{n=0}^{\infty}\left(\sum_{k=0}^n u_k v_{n-k}\right)x^n\\
&=\sum_{n=0}^{\infty}x^n.
\end{aligned}
$$
Par sommation géométrique,
$$\boxed{U(x)V(x)=\frac{1}{1-x}}$$

### Q17
#### Solution

Si $J_n$ est le nombre de pas $+1$ parmi les $n$ premiers, alors $S_n=2J_n-n$ presque sûrement. Pour $n$ impair, $S_n$ ne peut donc être nul qu’avec probabilité nulle :
$$\boxed{u_{2m+1}=0}$$
Pour $n=2m$, il faut exactement $m$ pas $+1$. Les $2^{2m}$ suites de signes étant équiprobables, on a
$$\boxed{u_{2m}=\frac{\binom{2m}{m}}{4^m}}$$
Cette formule inclut $m=0$.

### Q18
#### Solution

Par Q17 puis Q1, pour $0<x<1$,
$$
\begin{aligned}
U(x)
&=\sum_{m=0}^{\infty}\frac{\binom{2m}{m}}{4^m}(x^2)^m\\
&=\frac{1}{\sqrt{1-x^2}}.
\end{aligned}
$$
Q16 donne donc $V(x)=\sqrt{1-x^2}/(1-x)$. Comme $1-x>0$,
$$\boxed{\sum_{n=0}^{\infty}\mathbb P(E_n)x^n=\sqrt{\frac{1+x}{1-x}}}$$

### Q19
#### Solution

Par Q18, $\sqrt{1-x}\,V(x)=\sqrt{1+x}$ tend vers $\sqrt 2$ en $1^-$. Posons $a_n=\sqrt{\pi/2}\,v_n$. La série entière associée converge absolument pour $|x|<1$ et vérifie la limite $\sqrt\pi$ requise en B après multiplication par $\sqrt{1-x}$. Q7 donne donc
$$
\sum_{k=0}^{n}a_k\sim 2\sqrt n.
$$
De plus, $(a_n)$ est positive et décroissante, car $E_{n+1}\subset E_n$. Q11 s’applique et donne $\sqrt n\,a_n\to 1$. En revenant à $v_n$,
$$\boxed{\mathbb P(E_n)\underset{n\to\infty}{\sim}\sqrt{\frac{2}{\pi n}}}$$

### Q20
#### Solution

Les événements $E_n$ décroissent et leur intersection est $\{T=+\infty\}$. Par continuité décroissante de la probabilité et par Q19,
$$\boxed{\mathbb P(T=+\infty)=\lim_{n\to\infty}\mathbb P(E_n)=0}$$

### Q21
#### Solution

Pour $n\ge1$, on a $\{T=n\}=E_{n-1}\setminus E_n$, donc $\mathbb P(T=n)=v_{n-1}-v_n$. Pour $0<x<1$, par convergence absolue et par Q18,
$$
\begin{aligned}
\sum_{n=1}^{\infty}\mathbb P(T=n)x^n
&=xV(x)-(V(x)-1)\\
&=1-(1-x)V(x)\\
&=1-\sqrt{1-x^2}.
\end{aligned}
$$
En $x=0$, les deux membres sont nuls. En $x=1$, la série vaut $\mathbb P(T<+\infty)=1$ par Q20, ce qui est aussi la valeur du membre de droite. **L’identité est donc valable sur tout $[0,1]$.**

### Q22
#### Solution

Avec $c_m=4^{-m}\binom{2m}{m}$, Q1 donne, pour $0\le x<1$,
$$
1-\sqrt{1-x^2}=1-(1-x^2)\sum_{m=0}^{\infty}c_m x^{2m}.
$$
En identifiant dans Q21 les coefficients de $x^{2n}$ pour $n\ge 1$, on trouve $\mathbb P(T=2n)=c_{n-1}-c_n$. Or le quotient des coefficients consécutifs vaut $c_n/c_{n-1}=(2n-1)/(2n)$. Il vient
$$\boxed{\mathbb P(T=2n)=\frac{1}{2n-1}\frac{\binom{2n}{n}}{4^n}}$$
Les coefficients des puissances impaires sont nuls.

## Bilan

La décomposition suivant le dernier zéro fournit le produit des séries génératrices de $(u_n)$ et $(v_n)$. On en déduit que le premier retour est presque sûrement fini, qu’il a lieu à une date paire et que la probabilité de l’attendre plus de $n$ pas est équivalente à $\sqrt{2/(\pi n)}$.
