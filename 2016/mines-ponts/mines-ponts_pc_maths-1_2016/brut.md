# Mines-Ponts PC — Maths 1 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de 3 heures sans calculatrice ni ordinateur, en 6 pages et **22 questions** réparties en quatre parties :

- **Partie A — Préliminaire** (Q1) : développement en série entière de $x \mapsto 1/\sqrt{1-x}$ ;
- **Partie B — Identité de Karamata** (Q2 à Q7) : sous l'hypothèse $\lim_{x\to1^-}\sqrt{1-x}\,f(x)=\sqrt{\pi}$, transfert de cette limite à des sommes pondérées $\sum a_k x^k Q(x^k)$, puis à la somme partielle $\sum_{k=0}^n a_k$ ;
- **Partie C — Théorème taubérien** (Q8 à Q11) : si $(a_n)$ est décroissante positive et $S_n=\sum_{k=0}^n a_k \sim 2\sqrt n$, alors $a_n \sim 1/\sqrt n$ ;
- **Partie D — Marche aléatoire** (Q12 à Q22) : marche aléatoire symétrique $(S_n)$ sur $\mathbb Z$, temps de retour à l'origine $T$, fonctions génératrices, loi de $T$.

Fil directeur : la suite $a_k=\frac{1}{4^k}\binom{2k}{k}$ de la partie A est exactement $P(S_{2k}=0)$ en partie D (Q17), ce qui relie les deux moitiés du sujet.

La figure 1 de l'énoncé est un dessin illustratif des notations (un exemple de trajectoire) ; aucune question n'en dépend.

## Partie A — Préliminaire

### Q1
#### Solution

Pour $|u|<1$, la série binomiale donne $(1+u)^{-1/2}=\sum_{k=0}^{+\infty}\binom{-1/2}{k}u^k$, avec

$$\binom{-1/2}{k}=\frac{(-\frac12)(-\frac32)\cdots(-\frac{2k-1}{2})}{k!}=(-1)^k\frac{1\cdot 3\cdots(2k-1)}{2^k k!}=(-1)^k\frac{(2k)!}{4^k(k!)^2}.$$

En posant $u=-x$ avec $|x|<1$, il vient

$$\boxed{\frac{1}{\sqrt{1-x}}=\sum_{k=0}^{+\infty}\frac{1}{4^k}\binom{2k}{k}x^k.}$$

La convergence absolue pour $|x|<1$ se lit au rapport $\frac{a_{k+1}|x|^{k+1}}{a_k|x|^k}\to|x|$ (règle de d'Alembert) ; le rayon de convergence vaut 1.

## Partie B — Identité de Karamata

### Q2
#### Solution

On a $\sum_{k=0}^{+\infty} a_k x^{(p+1)k}=f(x^{p+1})$, donc

$$\sqrt{1-x}\sum_{k=0}^{+\infty} a_k x^{(p+1)k}=\sqrt{\frac{1-x}{1-x^{p+1}}}\;\sqrt{1-x^{p+1}}\,f(x^{p+1}).$$

Or $\frac{1-x}{1-x^{p+1}}=\frac{1}{1+x+\cdots+x^p}\to\frac{1}{p+1}$ quand $x\to1^-$, et $x^{p+1}\to1^-$ donc $\sqrt{1-x^{p+1}}\,f(x^{p+1})\to\sqrt{\pi}$ par hypothèse. D'où

$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{+\infty} a_k x^{(p+1)k}=\sqrt{\frac{\pi}{p+1}}.}$$

### Q3
#### Solution

**Convergence.** Au voisinage de 0, $\frac{e^{-(p+1)t}}{\sqrt t}\sim\frac{1}{\sqrt t}$, intégrable sur $]0,1]$. Au voisinage de $+\infty$, $\frac{e^{-(p+1)t}}{\sqrt t}\le e^{-(p+1)t}$, intégrable. L'intégrale converge.

**Valeur.** Par le changement de variable $t=u^2$ ($dt=2u\,du$) :

$$\int_0^{+\infty}\frac{e^{-(p+1)t}}{\sqrt t}\,dt=2\int_0^{+\infty}e^{-(p+1)u^2}\,du=\sqrt{\frac{\pi}{p+1}},$$

grâce à l'intégrale de Gauss $\int_0^{+\infty}e^{-\alpha u^2}du=\frac12\sqrt{\pi/\alpha}$ (et à la valeur admise $\int_0^{+\infty}\frac{e^{-t}}{\sqrt t}dt=\sqrt\pi$ pour $\alpha=1$). Par Q2 :

$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{+\infty} a_k x^{(p+1)k}=\int_0^{+\infty}\frac{e^{-(p+1)t}}{\sqrt t}\,dt.}$$

### Q4
#### Solution

Soit $Q(Y)=\sum_{p=0}^d q_p Y^p$. Pour $x\in\,]0,1[$, la double série est absolument convergente (car $|Q(x^k)|\le\sum_p|q_p|x^{pk}$ et $\sum_k|a_k|x^{(p+1)k}$ converge absolument par hypothèse), donc

$$\sum_{k=0}^{+\infty} a_k x^k Q(x^k)=\sum_{p=0}^d q_p\sum_{k=0}^{+\infty} a_k x^{(p+1)k}.$$

En multipliant par $\sqrt{1-x}$ et en passant à la limite (somme finie, Q3) :

$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{+\infty} a_k x^k Q(x^k)=\int_0^{+\infty}\frac{e^{-t}Q(e^{-t})}{\sqrt t}\,dt.}$$

### Q5
#### Solution

$h(e^{-t})$ vaut $\frac{1}{e^{-t}}=e^t$ si $e^{-t}\ge e^{-1}$, c'est-à-dire $t\le 1$, et 0 si $t>1$. Donc $e^{-t}h(e^{-t})=1$ sur $[0,1]$ et 0 au-delà : l'intégrale porte en fait sur $[0,1]$, où $t^{-1/2}$ est intégrable. Ainsi

$$\boxed{\int_0^{+\infty}\frac{e^{-t}h(e^{-t})}{\sqrt t}\,dt=\int_0^1\frac{dt}{\sqrt t}=2.}$$

### Q6
#### Solution

$h$ est bornée sur $[0,1]$ : $0\le h(y)\le e$ (car $h(y)=1/y\le e$ pour $y\ge e^{-1}$). Pour $x\in[0,1[$ :

$$|a_k x^k h(x^k)|\le e\,|a_k|x^k,$$

et $\sum_k |a_k|x^k$ converge absolument par hypothèse ($x\in\,]-1,1[$). La série $\sum_k a_k x^k h(x^k)$ converge donc absolument.

### Q7
#### Solution

Appliquons l'égalité de Karamata admise avec $x=e^{-1/n}$, qui tend vers $1^-$ :

$$\sqrt{1-e^{-1/n}}\sum_{k=0}^{+\infty} a_k e^{-k/n}h(e^{-k/n})\xrightarrow[n\to\infty]{}\int_0^{+\infty}\frac{e^{-t}h(e^{-t})}{\sqrt t}\,dt=2.$$

Or $h(e^{-k/n})$ vaut $e^{k/n}$ si $k\le n$ et 0 si $k>n$, donc $e^{-k/n}h(e^{-k/n})=1$ pour $k\le n$ : la somme vaut $\sum_{k=0}^n a_k$. Comme $\sqrt{1-e^{-1/n}}\sim\frac{1}{\sqrt n}$ (car $1-e^{-1/n}\sim\frac1n$) :

$$\boxed{\sum_{k=0}^n a_k\sim 2\sqrt n.}$$

## Partie C — Théorème taubérien

### Q8
#### Solution

La suite $(a_n)$ est décroissante, donc pour $n+1\le k\le[\beta n]$ : $a_k\le a_n$, d'où

$$S_{[\beta n]}-S_n=\sum_{k=n+1}^{[\beta n]}a_k\le([\beta n]-n)\,a_n.$$

De même, pour $[\alpha n]+1\le k\le n$ : $a_k\ge a_n$, d'où

$$S_n-S_{[\alpha n]}=\sum_{k=[\alpha n]+1}^n a_k\ge(n-[\alpha n])\,a_n.$$

D'où l'encadrement (les dénominateurs sont strictement positifs par hypothèse)

$$\boxed{\frac{S_{[\beta n]}-S_n}{[\beta n]-n}\le a_n\le\frac{S_n-S_{[\alpha n]}}{n-[\alpha n]}.}$$

### Q9
#### Solution

De $\gamma n-1<[\gamma n]\le\gamma n$ vient $[\gamma n]\sim\gamma n$, donc

$$\boxed{\frac{n}{[\gamma n]}\xrightarrow[n\to\infty]{}\frac1\gamma.}$$

D'autre part, avec $S_m\sim2\sqrt m$ :

$$\frac{S_{[\gamma n]}}{\sqrt n}=\frac{S_{[\gamma n]}}{\sqrt{[\gamma n]}}\sqrt{\frac{[\gamma n]}{n}}\xrightarrow[n\to\infty]{}2\sqrt\gamma,$$

soit

$$\boxed{\frac{S_{[\gamma n]}}{\sqrt n}\xrightarrow[n\to\infty]{}2\sqrt\gamma.}$$

### Q10
#### Solution

Multiplions l'encadrement de Q8 par $\sqrt n$ et écrivons

$$\sqrt n\,\frac{S_{[\beta n]}-S_n}{[\beta n]-n}=\left(\frac{S_{[\beta n]}}{\sqrt n}-\frac{S_n}{\sqrt n}\right)\frac{n}{[\beta n]-n}.$$

D'après Q9, $\frac{S_{[\beta n]}}{\sqrt n}\to2\sqrt\beta$, $\frac{S_n}{\sqrt n}\to2$ et $\frac{n}{[\beta n]-n}\to\frac{1}{\beta-1}$. Donc $\liminf\sqrt n\,a_n\ge\frac{2(\sqrt\beta-1)}{\beta-1}=\frac{2}{\sqrt\beta+1}$. Par le même calcul avec $\alpha$, $\limsup\sqrt n\,a_n\le\frac{2(1-\sqrt\alpha)}{1-\alpha}=\frac{2}{1+\sqrt\alpha}$. Ainsi, pour tout $\varepsilon>0$ et $n$ assez grand :

$$\boxed{\frac{2(\sqrt\beta-1)}{\beta-1}-\varepsilon\le\sqrt n\,a_n\le\frac{2(1-\sqrt\alpha)}{1-\alpha}+\varepsilon.}$$

### Q11
#### Solution

Prenons $\alpha=1-\delta$ et $\beta=1+\delta$ avec $\delta>0$ : quand $\delta\to0^+$, les deux bornes de Q10 tendent vers $\frac{2}{1+1}=1$. Par encadrement, pour tout $\varepsilon>0$ et $n$ assez grand, $1-\varepsilon\le\sqrt n\,a_n\le1+\varepsilon$, donc

$$\boxed{\lim_{n\to\infty}\sqrt n\,a_n=1,\qquad\text{c'est-à-dire}\qquad a_n\sim\frac{1}{\sqrt n}.}$$

## Partie D — Marche aléatoire

### Q12
#### Solution

Par indépendance des $X_i$ et loi identique ($P(X_1=\pm1)=1/2$) :

$$P(X_{k+1}=i_1,\dots,X_n=i_{n-k})=\prod_{j=1}^{n-k}P(X_{k+j}=i_j)=\left(\frac12\right)^{n-k},$$

et de même $P(X_1=i_1,\dots,X_{n-k}=i_{n-k})=(1/2)^{n-k}$. Donc

$$\boxed{P(X_{k+1}=i_1,\dots,X_n=i_{n-k})=P(X_1=i_1,\dots,X_{n-k}=i_{n-k})=2^{-(n-k)}.}$$

### Q13
#### Solution

$S_{k+m}-S_k=\sum_{i=k+1}^{k+m}X_i$, donc $(S_{k+1}-S_k,\dots,S_n-S_k)=\theta(X_{k+1},\dots,X_n)$ où $\theta(z_1,\dots,z_{n-k})=(z_1,z_1+z_2,\dots,\sum_{j=1}^{n-k}z_j)$. D'après Q12, $(X_{k+1},\dots,X_n)$ a même loi que $(X_1,\dots,X_{n-k})$, donc $\theta(X_{k+1},\dots,X_n)$ a même loi que $\theta(X_1,\dots,X_{n-k})=(S_1,\dots,S_{n-k})$. En particulier, pour tout $(j_1,\dots,j_{n-k})\in\mathbb Z^{n-k}$ :

$$\boxed{P(S_{k+1}-S_k=j_1,\dots,S_n-S_k=j_{n-k})=P(S_1=j_1,\dots,S_{n-k}=j_{n-k}).}$$

### Q14
#### Solution

$A_{n,k}=\{S_k=0\}\cap\bigcap_{i=k+1}^n\{S_i\ne0\}$. Sur $\{S_k=0\}$, on a $\{S_i\ne0\}=\{S_i-S_k\ne0\}$. Les blocs $(X_1,\dots,X_k)$ et $(X_{k+1},\dots,X_n)$ sont indépendants, donc

$$P(A_{n,k})=P(S_k=0)\,P(S_{k+1}-S_k\ne0,\dots,S_n-S_k\ne0).$$

D'après Q13, le second facteur vaut $P(S_1\ne0,\dots,S_{n-k}\ne0)=P(T>n-k)=P(E_{n-k})$. D'où, pour tout $k\in\{0,\dots,n\}$ (avec les conventions $A_{n,n}=A_n$ et $E_0=\Omega$, puisque $T\ge1$) :

$$\boxed{P(A_{n,k})=P(S_k=0)\,P(E_{n-k}).}$$

### Q15
#### Solution

Les $A_{n,k}$, $k\in\{0,\dots,n\}$, forment une partition de $\Omega$ : tout $\omega$ possède un dernier instant $k\le n$ tel que $S_k(\omega)=0$ (au moins $k=0$ puisque $S_0=0$), et il appartient alors à $A_{n,k}$ et à nul autre. Donc $\sum_{k=0}^nP(A_{n,k})=1$, et par Q14 :

$$\boxed{\sum_{k=0}^n P(S_k=0)\,P(E_{n-k})=1.}$$

### Q16
#### Solution

Multiplions Q15 par $x^n$ et sommons pour $n\ge0$ ($x\in\,]0,1[$) :

$$\sum_{n=0}^{+\infty}x^n=\sum_{n=0}^{+\infty}\sum_{k=0}^n P(S_k=0)P(E_{n-k})x^n.$$

Le membre de droite est le produit de Cauchy des séries $\sum_n P(S_n=0)x^n$ et $\sum_n P(E_n)x^n$ (convergence absolue car $0\le P\le1$ et $x<1$). D'où

$$\boxed{\frac{1}{1-x}=\left(\sum_{n=0}^{+\infty}P(S_n=0)x^n\right)\left(\sum_{n=0}^{+\infty}P(E_n)x^n\right).}$$

### Q17
#### Solution

$S_n$ a la parité de $n$ : $S_n=0$ impose $n$ pair, $n=2p$, avec exactement $p$ pas $+1$ parmi les $n$ :

$$\boxed{P(S_{2p}=0)=\frac{1}{2^{2p}}\binom{2p}{p}=\frac{1}{4^p}\binom{2p}{p},\qquad P(S_{2p+1}=0)=0.}$$

### Q18
#### Solution

D'après Q17 et Q1 appliqué à $x^2$ (valide car $x^2<1$) :

$$\sum_{n=0}^{+\infty}P(S_n=0)x^n=\sum_{p=0}^{+\infty}\frac{1}{4^p}\binom{2p}{p}x^{2p}=\frac{1}{\sqrt{1-x^2}}.$$

Q16 donne alors

$$\boxed{\sum_{n=0}^{+\infty}P(E_n)x^n=\frac{1}{(1-x)\frac{1}{\sqrt{1-x^2}}}=\sqrt{\frac{1+x}{1-x}}.}$$

### Q19
#### Solution

Posons $b_n=P(E_n)$ : c'est une suite décroissante positive (les $E_n$ sont emboîtés), et $g(x)=\sum_{n}b_nx^n=\sqrt{\frac{1+x}{1-x}}$ d'après Q18. On a

$$\lim_{x\to1^-}\sqrt{1-x}\,g(x)=\lim_{x\to1^-}\sqrt{1+x}=\sqrt2.$$

Appliquons la partie B à la suite $a'_n=c\,b_n$ avec $c=\sqrt{\pi/2}$ : l'hypothèse $\lim\sqrt{1-x}\sum a'_nx^n=\sqrt\pi$ est satisfaite, donc Q7 donne $\sum_{k=0}^n a'_k\sim2\sqrt n$, soit $\sum_{k=0}^n b_k\sim\frac{2}{c}\sqrt n=2\sqrt{\frac{2}{\pi}}\sqrt n$. La suite $(a'_n)$ est décroissante positive et sa somme partielle est $\sim2\sqrt n$ : la partie C (Q11) donne $a'_n\sim\frac{1}{\sqrt n}$, d'où

$$\boxed{P(E_n)=b_n\sim\frac{1}{c\sqrt n}=\sqrt{\frac{2}{\pi n}}.}$$

### Q20
#### Solution

$\{T=+\infty\}=\bigcap_{n\ge0}E_n$ est une intersection décroissante d'événements, donc

$$P(T=+\infty)=\lim_{n\to\infty}P(E_n)=\lim_{n\to\infty}\sqrt{\frac{2}{\pi n}}=0.$$

$$\boxed{P(T=+\infty)=0.}$$

### Q21
#### Solution

Pour $n\ge1$, $\{T=n\}=E_{n-1}\setminus E_n$, donc $P(T=n)=P(E_{n-1})-P(E_n)$. Pour $x\in[0,1[$ :

$$\sum_{n=1}^{+\infty}P(T=n)x^n=x\sum_{m=0}^{+\infty}P(E_m)x^m-\left(\sum_{m=0}^{+\infty}P(E_m)x^m-1\right)=1-(1-x)\sum_{m=0}^{+\infty}P(E_m)x^m.$$

D'après Q18, $(1-x)\sum_m P(E_m)x^m=(1-x)\sqrt{\frac{1+x}{1-x}}=\sqrt{1-x^2}$. Donc pour $x\in[0,1[$ :

$$\sum_{n=1}^{+\infty}P(T=n)x^n=1-\sqrt{1-x^2}.$$

Pour $x=1$, par convergence monotone des séries à termes positifs, $\sum_n P(T=n)=\lim_{x\to1^-}\sum_nP(T=n)x^n=1-\sqrt{1-1}=1$, ce qui est cohérent avec Q20 ($\sum_nP(T=n)=P(T<\infty)=1$). Ainsi

$$\boxed{1-\sqrt{1-x^2}=\sum_{n=1}^{+\infty}P(T=n)x^n\qquad(x\in[0,1]).}$$

### Q22
#### Solution

Intégrons terme à terme le développement de Q1, $(1-u)^{-1/2}=\sum_{m=0}^{+\infty}\frac{1}{4^m}\binom{2m}{m}u^m$ (valide pour $|u|<1$, intégration licite sur $[0,u]$) :

$$2(1-\sqrt{1-u})=\sum_{m=0}^{+\infty}\frac{1}{4^m}\binom{2m}{m}\frac{u^{m+1}}{m+1}.$$

Le coefficient de $u^m$ ($m\ge1$) dans $1-\sqrt{1-u}$ vaut $\frac{1}{2m}\frac{1}{4^{m-1}}\binom{2m-2}{m-1}=\frac{1}{2m-1}\frac{1}{4^m}\binom{2m}{m}$ (car $\binom{2m}{m}=\frac{2(2m-1)}{m}\binom{2m-2}{m-1}$). Avec $u=x^2$ et Q21 :

$$\sum_{n=1}^{+\infty}P(T=n)x^n=\sum_{m=1}^{+\infty}\frac{1}{2m-1}\frac{1}{4^m}\binom{2m}{m}x^{2m}.$$

Par unicité des coefficients d'une série entière, $P(T=2m+1)=0$ (un retour à 0 ne peut avoir lieu qu'à un instant pair, par parité de $S_n$) et

$$\boxed{P(T=2n)=\frac{1}{2n-1}\binom{2n}{n}\frac{1}{4^n}.}$$

## Bilan

- **Séries entières** : développement binomial de $(1-x)^{-1/2}$ en $\sum\frac{1}{4^k}\binom{2k}{k}x^k$ (Q1), rayon 1, règle de d'Alembert ; produit de Cauchy de séries entières (Q16).
- **Transfert taubérien (Karamata)** : si $\sqrt{1-x}f(x)\to L$, alors $\sum_{k\le n}a_k\sim\frac{2L}{\sqrt\pi}\sqrt n$ (Q2–Q7, via les polynômes puis la fonction seuil $h$, ici de valeur 2) ; réciproquement, si $(a_n)$ est décroissante positive et $S_n\sim\lambda\sqrt n$, alors $a_n\sim\frac{\lambda}{2\sqrt n}$ (Q8–Q11, par encadrement entre $[\alpha n]$ et $[\beta n]$).
- **Marche aléatoire symétrique** : indépendance des accroissements (Q12–Q13) ; décomposition au dernier zéro avant $n$ (Q14–Q15), qui donne la convolution $\sum_{k=0}^nP(S_k=0)P(E_{n-k})=1$ et les fonctions génératrices (Q16, Q18, Q21) ; $P(S_{2p}=0)=\frac{1}{4^p}\binom{2p}{p}$ (Q17) relie la marche au coefficient binomial central de la partie A.
- **Résultats clés à retenir** : $P(E_n)\sim\sqrt{\frac{2}{\pi n}}$ (Q19), $P(T=+\infty)=0$ (Q20), $1-\sqrt{1-x^2}=\sum_{n\ge1}P(T=n)x^n$ (Q21), $P(T=2n)=\frac{1}{2n-1}\binom{2n}{n}4^{-n}$ (Q22).
- **Prérequis à revoir** : séries entières (rayon, produit de Cauchy), intégrale de Gauss, théorèmes de convergence dominée/monotone, probabilités discrètes (indépendance, partition d'un univers fini d'événements), partie entière et équivalents usuels.
