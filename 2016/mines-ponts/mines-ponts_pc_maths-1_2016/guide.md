# Mines-Ponts PC — Maths 1 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de **3 heures sans calculatrice ni ordinateur**, 6 pages, **22 questions** en quatre parties :

- **Partie A — Préliminaire** (Q1) : développement en série entière de $x\mapsto 1/\sqrt{1-x}$ ;
- **Partie B — Identité de Karamata** (Q2 à Q7) : sous l'hypothèse $\lim_{x\to1^-}\sqrt{1-x}\,f(x)=\sqrt{\pi}$, on transfère cette limite à des sommes pondérées $\sum a_k x^k Q(x^k)$, puis à la somme partielle $\sum_{k=0}^n a_k$ grâce à une fonction seuil $h$ et à l'égalité de Karamata admise ;
- **Partie C — Théorème taubérien** (Q8 à Q11) : réciproque partielle — si $(a_n)$ est décroissante positive et $S_n\sim2\sqrt n$, alors $a_n\sim1/\sqrt n$ ;
- **Partie D — Marche aléatoire** (Q12 à Q22) : marche symétrique $(S_n)$ sur $\mathbb Z$, temps de retour à l'origine $T$, fonctions génératrices, loi exacte de $T$.

**Fil directeur** : la suite $a_k=\frac{1}{4^k}\binom{2k}{k}$ de la partie A est exactement $P(S_{2k}=0)$ en partie D (Q17) ; la partie B fournit l'équivalent $\sum_{k\le n}a_k\sim2\sqrt n$ (Q7) dont la partie C déduit $a_n\sim1/\sqrt n$, ce qui servira en Q19.

**Difficulté et gestion du temps** : 3 h pour 22 questions, soit environ 8 minutes par question. Les questions courtes et sûres (Q1, Q3, Q5, Q12, Q15, Q17) rapportent vite des points : ne pas s'y attarder. Les charnières un peu délicates sont Q7 (Karamata), Q10 (passage à la limite dans l'encadrement) et Q19 (réutilisation des parties B et C). La figure 1 de l'énoncé est un dessin illustratif des notations ; aucune question n'en dépend.

**Questions abordables à ne pas manquer** : Q1 (série binomiale classique), Q3 (intégrale de Gauss), Q5 (lecture de $h$), Q8–Q9 (monotonie et parties entières), Q12–Q13 (indépendance), Q15 (partition), Q17 (loi binomiale), Q20 (intersection décroissante), Q22 (identification de coefficients).

## Partie A — Préliminaire

Une seule question, qui fournit la série entière servant en Q18. **Rappel de cours** : pour tout réel $\alpha$ et $|u|<1$, $(1+u)^\alpha=\sum_{k=0}^{+\infty}\binom{\alpha}{k}u^k$ avec $\binom{\alpha}{k}=\frac{\alpha(\alpha-1)\cdots(\alpha-k+1)}{k!}$ ; la convergence absolue pour $|u|<1$ se montre par la règle de d'Alembert.

### Q1
> [!INDICATION]
> Reconnaître le développement binomial de $(1+u)^\alpha$ avec un choix de $\alpha$ et de $u$ adaptés.

> [!INDICATION]
> Exprimer $\binom{-1/2}{k}$ à l'aide de factorielles doubles, puis faire apparaître $\binom{2k}{k}$.

> [!INDICATION]
> Justifier le rayon de convergence par la règle de d'Alembert.

#### Solution

Pour $|u|<1$, la série binomiale donne $(1+u)^{-1/2}=\sum_{k=0}^{+\infty}\binom{-1/2}{k}u^k$, avec

$$\binom{-1/2}{k}=\frac{(-\frac12)(-\frac32)\cdots(-\frac{2k-1}{2})}{k!}=(-1)^k\frac{1\cdot 3\cdots(2k-1)}{2^k k!}=(-1)^k\frac{(2k)!}{4^k(k!)^2}.$$

En posant $u=-x$ avec $|x|<1$, il vient

$$\boxed{\frac{1}{\sqrt{1-x}}=\sum_{k=0}^{+\infty}\frac{1}{4^k}\binom{2k}{k}x^k.}$$

La convergence absolue pour $|x|<1$ se lit au rapport $\frac{a_{k+1}|x|^{k+1}}{a_k|x|^k}\to|x|$ ; le rayon vaut 1.

> [!METHODE]
> Le coefficient central normalisé $\frac{1}{4^k}\binom{2k}{k}$ est le coefficient de $x^k$ dans $(1-x)^{-1/2}$ : c'est la série génératrice classique de la loi $P(S_{2k}=0)$ d'une marche aléatoire symétrique (on le retrouve en Q17).

## Partie B — Identité de Karamata

Cette partie met en place un **transfert taubérien** : une limite quand $x\to1^-$ sur la fonction génératrice $f(x)=\sum a_k x^k$ se transmet aux sommes partielles $\sum_{k\le n}a_k$. **Rappels de cours** : si $f(x)=\sum a_k x^k$ avec $\sqrt{1-x}f(x)\to L$ quand $x\to1^-$, alors en remplaçant $x$ par $x^{p+1}$ (qui tend aussi vers $1^-$) et en factorisant $1-x^{p+1}=(1-x)(1+x+\cdots+x^p)$, on obtient la limite de $\sqrt{1-x}\sum a_k x^{(p+1)k}$. L'intégrale de Gauss $\int_0^{+\infty}e^{-\alpha u^2}du=\frac12\sqrt{\pi/\alpha}$ sert à évaluer $\int_0^{+\infty}\frac{e^{-(p+1)t}}{\sqrt t}dt$ par $t=u^2$.

### Q2
> [!INDICATION]
> Remarquer que $\sum_k a_k x^{(p+1)k}=f(x^{p+1})$ et que $x^{p+1}\to1^-$ quand $x\to1^-$.

> [!INDICATION]
> Écrire $\sqrt{1-x}=\sqrt{\frac{1-x}{1-x^{p+1}}}\,\sqrt{1-x^{p+1}}$ et utiliser la factorisation de $1-x^{p+1}$.

#### Solution

On a $\sum_{k=0}^{+\infty} a_k x^{(p+1)k}=f(x^{p+1})$, donc

$$\sqrt{1-x}\sum_{k=0}^{+\infty} a_k x^{(p+1)k}=\sqrt{\frac{1-x}{1-x^{p+1}}}\;\sqrt{1-x^{p+1}}\,f(x^{p+1}).$$

Or $\frac{1-x}{1-x^{p+1}}=\frac{1}{1+x+\cdots+x^p}\to\frac{1}{p+1}$ et $\sqrt{1-x^{p+1}}f(x^{p+1})\to\sqrt\pi$ par hypothèse. D'où

$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{+\infty} a_k x^{(p+1)k}=\sqrt{\frac{\pi}{p+1}}.}$$

> [!METHODE]
> Changement d'échelle $x\mapsto x^{p+1}$ : c'est le cœur du transfert, il fait apparaître le facteur $1/(p+1)$ sous la racine.

### Q3
> [!INDICATION]
> Séparer les deux problèmes de convergence : en 0 (comparer à $1/\sqrt t$) et en $+\infty$ (dominer par l'exponentielle).

> [!INDICATION]
> Pour la valeur, poser $t=u^2$ et reconnaître une intégrale de Gauss.

#### Solution

**Convergence.** Au voisinage de 0, $\frac{e^{-(p+1)t}}{\sqrt t}\sim\frac{1}{\sqrt t}$, intégrable sur $]0,1]$. Au voisinage de $+\infty$, $\frac{e^{-(p+1)t}}{\sqrt t}\le e^{-(p+1)t}$, intégrable.

**Valeur.** Par $t=u^2$ :

$$\int_0^{+\infty}\frac{e^{-(p+1)t}}{\sqrt t}\,dt=2\int_0^{+\infty}e^{-(p+1)u^2}\,du=\sqrt{\frac{\pi}{p+1}}.$$

Par Q2, on en déduit l'égalité demandée :

$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{+\infty} a_k x^{(p+1)k}=\int_0^{+\infty}\frac{e^{-(p+1)t}}{\sqrt t}\,dt.}$$

### Q4
> [!INDICATION]
> Écrire le polynôme $Q$ comme combinaison de monômes $Y^p$, puis échanger somme finie et série infinie.

> [!INDICATION]
> Justifier l'échange par la convergence absolue de $\sum_k |a_k|x^{(p+1)k}$, et conclure avec Q3.

#### Solution

Soit $Q(Y)=\sum_{p=0}^d q_p Y^p$. Pour $x\in\,]0,1[$ : $|Q(x^k)|\le\sum_p|q_p|x^{pk}$, donc la double série est absolument convergente et

$$\sum_{k=0}^{+\infty} a_k x^k Q(x^k)=\sum_{p=0}^d q_p\sum_{k=0}^{+\infty} a_k x^{(p+1)k}.$$

En multipliant par $\sqrt{1-x}$ et en passant à la limite (somme finie, Q3) :

$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{+\infty} a_k x^k Q(x^k)=\int_0^{+\infty}\frac{e^{-t}Q(e^{-t})}{\sqrt t}\,dt.}$$

> [!METHODE]
> Toute limite de la forme $\sqrt{1-x}\sum a_k x^k Q(x^k)$ se ramène, pour $Q$ polynomiale, à une combinaison linéaire de limites de Q2–Q3 : c'est le principe de la démonstration de Karamata.

### Q5
> [!INDICATION]
> Déterminer l'ensemble des $t$ pour lesquels $h(e^{-t})\ne0$, en revenant à la définition de $h$ par morceaux.

> [!INDICATION]
> Sur cet ensemble, simplifier le produit $e^{-t}h(e^{-t})$, puis intégrer $t^{-1/2}$.

#### Solution

$h(e^{-t})$ vaut $\frac{1}{e^{-t}}=e^t$ si $e^{-t}\ge e^{-1}$, c'est-à-dire $t\le1$, et 0 si $t>1$. Donc $e^{-t}h(e^{-t})=1$ sur $[0,1]$ et 0 au-delà : l'intégrale porte sur $[0,1]$, où $t^{-1/2}$ est intégrable. Ainsi

$$\boxed{\int_0^{+\infty}\frac{e^{-t}h(e^{-t})}{\sqrt t}\,dt=\int_0^1\frac{dt}{\sqrt t}=2.}$$

> [!PIEGE]
> Ne pas chercher à intégrer $h$ seule : c'est le produit $e^{-t}h(e^{-t})$ qui se simplifie (en 1 sur $[0,1]$), pas $h(e^{-t})$ isolément.

### Q6
> [!INDICATION]
> Majorer $|h|$ sur $[0,1]$ par une constante, puis conclure par comparaison avec $\sum_k|a_k|x^k$.

#### Solution

$h$ est bornée sur $[0,1]$ : $0\le h(y)\le e$ (car $h(y)=1/y\le e$ pour $y\ge e^{-1}$). Pour $x\in[0,1[$ :

$$|a_k x^k h(x^k)|\le e\,|a_k|x^k,$$

et $\sum_k|a_k|x^k$ converge absolument par hypothèse. La série $\sum_k a_k x^k h(x^k)$ converge donc absolument.

### Q7
> [!INDICATION]
> Appliquer l'égalité de Karamata admise au point $x=e^{-1/n}$.

> [!INDICATION]
> Évaluer $h(x^k)$ avec $x=e^{-1/n}$ : que vaut $x^k h(x^k)$ selon que $k\le n$ ou $k>n$ ?

> [!INDICATION]
> Utiliser un équivalent de $\sqrt{1-e^{-1/n}}$ quand $n\to\infty$.

#### Solution

Avec $x=e^{-1/n}\to1^-$, Karamata et Q5 donnent

$$\sqrt{1-e^{-1/n}}\sum_{k=0}^{+\infty} a_k e^{-k/n}h(e^{-k/n})\xrightarrow[n\to\infty]{}2.$$

Or $h(e^{-k/n})=e^{k/n}$ si $k\le n$ et 0 si $k>n$, donc $e^{-k/n}h(e^{-k/n})=1$ pour $k\le n$ : la somme vaut $\sum_{k=0}^n a_k$. Comme $\sqrt{1-e^{-1/n}}\sim\frac{1}{\sqrt n}$ :

$$\boxed{\sum_{k=0}^n a_k\sim 2\sqrt n.}$$

> [!METHODE]
> La fonction $h$ joue le rôle de « coupure » : $h(x^k)=x^{-k}$ compense exactement le facteur $x^k$ pour $k\le n$, et annule le reste. C'est le mécanisme général de l'identité de Karamata.

#### Compléments de cours — Partie B (transfert taubérien)

**Idée générale.** Si $f(x)=\sum a_k x^k$ vérifie $\sqrt{1-x}f(x)\to L$ quand $x\to1^-$, alors les sommes partielles vérifient $\sum_{k\le n}a_k\sim\frac{2L}{\sqrt\pi}\sqrt n$. La démonstration procède en trois temps : changement d'échelle $x\to x^{p+1}$ (Q2), évaluation par l'intégrale de Gauss (Q3), linéarité sur les polynômes (Q4), puis passage à la fonction seuil $h$ (Q5–Q7) via l'égalité de Karamata admise.

**La fonction seuil.** $h(y)=0$ sur $[0,e^{-1}[$ et $h(y)=1/y$ sur $[e^{-1},1]$ ; pour $x=e^{-1/n}$, on a $x^k\ge e^{-1}\iff k\le n$, d'où $h(x^k)=x^{-k}$ exactement sur les indices $k\le n$. L'intégrale correspondante vaut $\int_0^1 t^{-1/2}dt=2$.

## Partie C — Théorème taubérien

C'est la **réciproque** de la partie B sous hypothèse de monotonie. **Rappels de cours** : si $(a_n)$ est décroissante, les blocs d'indices entre $n$ et $[\beta n]$ (resp. $[\alpha n]$ et $n$) sont encadrés terme à terme par $a_n$ ; la partie entière vérifie $\gamma n-1<[\gamma n]\le\gamma n$, donc $[\gamma n]\sim\gamma n$.

### Q8
> [!INDICATION]
> Dans le bloc $S_{[\beta n]}-S_n=\sum_{k=n+1}^{[\beta n]}a_k$, chaque terme est au plus $a_n$ (penser « décroissante »).

> [!INDICATION]
> Dans le bloc $S_n-S_{[\alpha n]}=\sum_{k=[\alpha n]+1}^n a_k$, chaque terme est au moins $a_n$.

#### Solution

Pour $n+1\le k\le[\beta n]$ : $a_k\le a_n$, d'où

$$S_{[\beta n]}-S_n\le([\beta n]-n)\,a_n.$$

Pour $[\alpha n]+1\le k\le n$ : $a_k\ge a_n$, d'où

$$S_n-S_{[\alpha n]}\ge(n-[\alpha n])\,a_n.$$

D'où

$$\boxed{\frac{S_{[\beta n]}-S_n}{[\beta n]-n}\le a_n\le\frac{S_n-S_{[\alpha n]}}{n-[\alpha n]}.}$$

> [!PIEGE]
> Le sens des inégalités dépend de la décroissance : à droite du point $n$ les termes sont $\le a_n$, à gauche ils sont $\ge a_n$. Inverser les deux bornes est l'erreur classique.

### Q9
> [!INDICATION]
> Encadrer $[\gamma n]$ par $\gamma n-1$ et $\gamma n$ pour obtenir un équivalent.

> [!INDICATION]
> Réécrire $\frac{S_{[\gamma n]}}{\sqrt n}=\frac{S_{[\gamma n]}}{\sqrt{[\gamma n]}}\sqrt{\frac{[\gamma n]}{n}}$ et utiliser $S_m\sim2\sqrt m$.

#### Solution

De $\gamma n-1<[\gamma n]\le\gamma n$ vient $[\gamma n]\sim\gamma n$, donc $\frac{n}{[\gamma n]}\to\frac1\gamma$. D'autre part :

$$\frac{S_{[\gamma n]}}{\sqrt n}=\frac{S_{[\gamma n]}}{\sqrt{[\gamma n]}}\sqrt{\frac{[\gamma n]}{n}}\xrightarrow[n\to\infty]{}2\sqrt\gamma.$$

$$\boxed{\frac{n}{[\gamma n]}\to\frac1\gamma,\qquad \frac{S_{[\gamma n]}}{\sqrt n}\to2\sqrt\gamma.}$$

### Q10
> [!INDICATION]
> Multiplier l'encadrement de Q8 par $\sqrt n$ et réécrire $\frac{\sqrt n}{[\beta n]-n}=\frac{n}{[\beta n]-n}\cdot\frac{1}{\sqrt n}$.

> [!INDICATION]
> Passer à la limite avec Q9 : quelles sont les limites de $\frac{S_{[\beta n]}}{\sqrt n}$, $\frac{S_n}{\sqrt n}$, $\frac{n}{[\beta n]-n}$ ?

#### Solution

$$\sqrt n\,\frac{S_{[\beta n]}-S_n}{[\beta n]-n}=\left(\frac{S_{[\beta n]}}{\sqrt n}-\frac{S_n}{\sqrt n}\right)\frac{n}{[\beta n]-n}\xrightarrow[n\to\infty]{}(2\sqrt\beta-2)\frac{1}{\beta-1}=\frac{2(\sqrt\beta-1)}{\beta-1}=\frac{2}{\sqrt\beta+1}.$$

De même avec $\alpha$, $\sqrt n\frac{S_n-S_{[\alpha n]}}{n-[\alpha n]}\to\frac{2(1-\sqrt\alpha)}{1-\alpha}=\frac{2}{1+\sqrt\alpha}$. Donc pour tout $\varepsilon>0$ et $n$ assez grand :

$$\boxed{\frac{2(\sqrt\beta-1)}{\beta-1}-\varepsilon\le\sqrt n\,a_n\le\frac{2(1-\sqrt\alpha)}{1-\alpha}+\varepsilon.}$$

### Q11
> [!INDICATION]
> Faire tendre $\alpha$ vers $1^-$ et $\beta$ vers $1^+$ dans l'encadrement de Q10 (par exemple $\alpha=1-\delta$, $\beta=1+\delta$).

#### Solution

Avec $\alpha=1-\delta$, $\beta=1+\delta$ et $\delta\to0^+$, les deux bornes tendent vers $\frac{2}{1+1}=1$. Par encadrement, pour tout $\varepsilon>0$ et $n$ assez grand, $1-\varepsilon\le\sqrt n\,a_n\le1+\varepsilon$ :

$$\boxed{\lim_{n\to\infty}\sqrt n\,a_n=1,\qquad\text{c'est-à-dire}\qquad a_n\sim\frac{1}{\sqrt n}.}$$

> [!METHODE]
> Théorème taubérien : limite sur la fonction génératrice (partie B) + monotonie (partie C) = équivalent sur le terme général. L'encadrement entre $[\alpha n]$ et $[\beta n]$ avec $\alpha,\beta\to1$ est la technique standard.

## Partie D — Marche aléatoire

On étudie la marche symétrique $S_n=\sum_{i=1}^n X_i$ sur $\mathbb Z$ et son temps de retour à l'origine $T$. **Rappels de cours** : les $X_i$ sont i.i.d. de loi $P(X_1=\pm1)=1/2$, donc tout bloc de $m$ accroissements consécutifs a la loi de $(X_1,\dots,X_m)$ (Q12) et tout bloc de sommes partielles décalées a la loi de $(S_1,\dots,S_m)$ (Q13). On note $E_n=\{T>n\}$, $A_n=\{S_n=0\}$ et $A_{n,k}$ l'événement « dernier zéro en $k$ avant $n$ ». La figure 1 de l'énoncé illustre ces notations sur un exemple de trajectoire ; elle n'intervient dans aucune démonstration.

### Q12
> [!INDICATION]
> Utiliser l'indépendance des $X_i$ puis leur loi identique : chaque probabilité se calcule comme un produit.

#### Solution

$$P(X_{k+1}=i_1,\dots,X_n=i_{n-k})=\prod_{j=1}^{n-k}P(X_{k+j}=i_j)=\left(\frac12\right)^{n-k},$$

et de même $P(X_1=i_1,\dots,X_{n-k}=i_{n-k})=(1/2)^{n-k}$. Les deux probabilités sont égales à $2^{-(n-k)}$.

### Q13
> [!INDICATION]
> Exprimer $S_{k+m}-S_k$ comme somme des $X_{k+i}$, puis reconnaître l'application $\theta$ de l'indication.

> [!INDICATION]
> Conclure par égalité des lois des vecteurs $(X_{k+1},\dots,X_n)$ et $(X_1,\dots,X_{n-k})$ (Q12).

#### Solution

$(S_{k+1}-S_k,\dots,S_n-S_k)=\theta(X_{k+1},\dots,X_n)$ avec $\theta(z_1,\dots,z_{n-k})=(z_1,z_1+z_2,\dots,\sum_{j=1}^{n-k}z_j)$. D'après Q12, $(X_{k+1},\dots,X_n)$ a même loi que $(X_1,\dots,X_{n-k})$, donc $\theta(X_{k+1},\dots,X_n)$ a même loi que $\theta(X_1,\dots,X_{n-k})=(S_1,\dots,S_{n-k})$. D'où, pour tout $(j_1,\dots,j_{n-k})\in\mathbb Z^{n-k}$ :

$$\boxed{P(S_{k+1}-S_k=j_1,\dots,S_n-S_k=j_{n-k})=P(S_1=j_1,\dots,S_{n-k}=j_{n-k}).}$$

> [!METHODE]
> C'est la **propriété de Markov forte** au temps $k$ : après $k$, la marche « repart de 0 » avec la même loi. L'application $\theta$ est la bijection qui transforme les accroissements en positions.

### Q14
> [!INDICATION]
> Sur $\{S_k=0\}$, remplacer $\{S_i\ne0\}$ par $\{S_i-S_k\ne0\}$, puis utiliser l'indépendance des deux blocs de variables.

> [!INDICATION]
> Appliquer Q13 à l'événement « tous les $j_i$ sont non nuls » et reconnaître $P(E_{n-k})$.

#### Solution

$$P(A_{n,k})=P(S_k=0)\,P(S_{k+1}-S_k\ne0,\dots,S_n-S_k\ne0)$$ par indépendance de $(X_1,\dots,X_k)$ et $(X_{k+1},\dots,X_n)$. Par Q13, le second facteur vaut $P(S_1\ne0,\dots,S_{n-k}\ne0)=P(T>n-k)=P(E_{n-k})$. D'où, pour $k\in\{0,\dots,n\}$ (conventions $A_{n,n}=A_n$, $E_0=\Omega$) :

$$\boxed{P(A_{n,k})=P(S_k=0)\,P(E_{n-k}).}$$

### Q15
> [!INDICATION]
> Montrer que les $A_{n,k}$ forment une partition de $\Omega$ : à chaque trajectoire associer son **dernier** zéro parmi $0,\dots,n$.

#### Solution

Tout $\omega$ possède un dernier instant $k\le n$ avec $S_k(\omega)=0$ (au moins $k=0$ car $S_0=0$) ; les $A_{n,k}$ sont deux à deux disjoints et recouvrent $\Omega$. Donc $\sum_{k=0}^nP(A_{n,k})=1$, et par Q14 :

$$\boxed{\sum_{k=0}^n P(S_k=0)\,P(E_{n-k})=1.}$$

> [!METHODE]
> « Dernier zéro avant $n$ » est la décomposition classique des trajectoires d'une marche aléatoire ; elle produit une convolution, d'où les fonctions génératrices en Q16.

### Q16
> [!INDICATION]
> Multiplier l'égalité de Q15 par $x^n$ et sommer sur $n\ge0$.

> [!INDICATION]
> Reconnaître le produit de Cauchy de deux séries entières, et la somme géométrique $\sum x^n$.

#### Solution

Pour $x\in\,]0,1[$ (séries à termes positifs, convergence absolue car $0\le P\le1$) :

$$\frac{1}{1-x}=\sum_{n=0}^{+\infty}x^n=\sum_{n=0}^{+\infty}\sum_{k=0}^n P(S_k=0)P(E_{n-k})x^n=\left(\sum_{n=0}^{+\infty}P(S_n=0)x^n\right)\left(\sum_{n=0}^{+\infty}P(E_n)x^n\right).$$

$$\boxed{\frac{1}{1-x}=\left(\sum_{n=0}^{+\infty}P(S_n=0)x^n\right)\left(\sum_{n=0}^{+\infty}P(E_n)x^n\right).}$$

### Q17
> [!INDICATION]
> $S_n=0$ exige autant de $+1$ que de $-1$ : discuter la parité de $n$, puis compter les trajectoires favorables.

#### Solution

$S_n$ a la parité de $n$ : $S_{2p+1}\ne0$ toujours, et $S_{2p}=0$ ssi exactement $p$ pas valent $+1$ parmi $2p$, d'où

$$\boxed{P(S_{2p}=0)=\frac{1}{2^{2p}}\binom{2p}{p}=\frac{1}{4^p}\binom{2p}{p},\qquad P(S_{2p+1}=0)=0.}$$

> [!METHODE]
> C'est exactement la suite $a_p$ de la partie A : la série génératrice $\sum_p P(S_{2p}=0)x^{2p}$ se calcule avec Q1.

### Q18
> [!INDICATION]
> Assembler Q16 et Q17 : exprimer $\sum_n P(S_n=0)x^n$ avec Q1 appliqué à $x^2$.

> [!INDICATION]
> En déduire la série génératrice des $P(E_n)$ et simplifier $\frac{\sqrt{1-x^2}}{1-x}$.

#### Solution

$$\sum_{n=0}^{+\infty}P(S_n=0)x^n=\sum_{p=0}^{+\infty}\frac{1}{4^p}\binom{2p}{p}x^{2p}=\frac{1}{\sqrt{1-x^2}}.$$

Q16 donne alors

$$\boxed{\sum_{n=0}^{+\infty}P(E_n)x^n=\frac{1}{(1-x)\frac{1}{\sqrt{1-x^2}}}=\sqrt{\frac{1+x}{1-x}}.}$$

### Q19
> [!INDICATION]
> Poser $b_n=P(E_n)$ (suite décroissante positive) et calculer $\lim_{x\to1^-}\sqrt{1-x}\sum b_nx^n$ grâce à Q18.

> [!INDICATION]
> Se ramener à l'hypothèse $\sqrt{1-x}f(x)\to\sqrt\pi$ de la partie B en multipliant $b_n$ par une constante bien choisie, puis appliquer Q7 et Q11.

#### Solution

$g(x)=\sum_n b_nx^n=\sqrt{\frac{1+x}{1-x}}$, donc $\sqrt{1-x}\,g(x)=\sqrt{1+x}\to\sqrt2$. Avec $c=\sqrt{\pi/2}$ et $a'_n=c\,b_n$, on a $\sqrt{1-x}\sum a'_nx^n\to c\sqrt2=\sqrt\pi$ : Q7 donne $\sum_{k\le n}a'_k\sim2\sqrt n$, et Q11 (appliqué à la suite décroissante $(a'_n)$) donne $a'_n\sim\frac1{\sqrt n}$. D'où

$$\boxed{P(E_n)=b_n\sim\frac{1}{c\sqrt n}=\sqrt{\frac{2}{\pi n}}.}$$

> [!METHODE]
> On peut aussi extraire le coefficient exact de Q18 : $g(x)=\frac{1+x}{\sqrt{1-x^2}}=(1+x)\sum_p\frac{1}{4^p}\binom{2p}{p}x^{2p}$, donc $P(E_{2m})=P(E_{2m+1})=\frac{1}{4^m}\binom{2m}{m}$, dont l'équivalent redonne le même résultat (partie C appliquée à $a_m$).

### Q20
> [!INDICATION]
> Exprimer $\{T=+\infty\}$ comme intersection des $E_n$ et utiliser la continuité décroissante.

#### Solution

$\{T=+\infty\}=\bigcap_{n\ge0}E_n$, intersection décroissante, donc $P(T=+\infty)=\lim_nP(E_n)=\lim_n\sqrt{\frac{2}{\pi n}}=0$ d'après Q19.

$$\boxed{P(T=+\infty)=0.}$$

> [!METHODE]
> La marche symétrique sur $\mathbb Z$ est **récurrente** : le retour à 0 est presque sûr. Q19 donne même la vitesse de décroissance de la probabilité de ne pas être encore revenu.

### Q21
> [!INDICATION]
> Remarquer que $\{T=n\}=E_{n-1}\setminus E_n$, d'où $P(T=n)=P(E_{n-1})-P(E_n)$, puis télescoper la série $\sum P(T=n)x^n$.

> [!INDICATION]
> Utiliser Q18 pour évaluer $(1-x)\sum_m P(E_m)x^m$, et traiter $x=1$ par convergence monotone (avec Q20).

#### Solution

Pour $x\in[0,1[$ :

$$\sum_{n=1}^{+\infty}P(T=n)x^n=1-(1-x)\sum_{m=0}^{+\infty}P(E_m)x^m=1-\sqrt{1-x^2}.$$

Pour $x=1$, par convergence monotone $\sum_nP(T=n)=\lim_{x\to1^-}(1-\sqrt{1-x^2})=1$, cohérent avec Q20. D'où

$$\boxed{1-\sqrt{1-x^2}=\sum_{n=1}^{+\infty}P(T=n)x^n\qquad(x\in[0,1]).}$$

### Q22
> [!INDICATION]
> Développer $1-\sqrt{1-x^2}$ en série entière (intégrer terme à terme Q1, ou série binomiale de $(1-u)^{1/2}$).

> [!INDICATION]
> Identifier les coefficients avec ceux de Q21, en tenant compte de la parité (retour à 0 seulement aux instants pairs).

#### Solution

En intégrant Q1 : $2(1-\sqrt{1-u})=\sum_{m\ge0}\frac{1}{4^m}\binom{2m}{m}\frac{u^{m+1}}{m+1}$, donc le coefficient de $u^m$ ($m\ge1$) dans $1-\sqrt{1-u}$ vaut $\frac{1}{2m-1}\frac{1}{4^m}\binom{2m}{m}$. Avec $u=x^2$ et Q21, par unicité des coefficients :

$$\boxed{P(T=2n)=\frac{1}{2n-1}\binom{2n}{n}\frac{1}{4^n},\qquad P(T=2n+1)=0.}$$

> [!PIEGE]
> Ne pas oublier la parité : la série de Q21 ne contient que des puissances paires, ce qui force $P(T=2n+1)=0$ avant d'identifier $P(T=2n)$.

> [!METHODE]
> Vérification : $P(T=2)=\frac{1}{1}\cdot\frac{2}{4}=\frac12$ et $P(T=4)=\frac{1}{3}\cdot\frac{6}{16}=\frac18$, conforme aux trajectoires $(+,+,-,-)$ et $(-,-,+,+)$ seules favorables à $T=4$.

#### Compléments de cours — Partie D (marche aléatoire symétrique)

**Propriété de Markov forte.** Les accroissements $(X_{k+1},\dots,X_n)$ sont indépendants de $(X_1,\dots,X_k)$ et de même loi que $(X_1,\dots,X_{n-k})$ : la marche « repart de 0 » en $k$ (Q12–Q13).

**Décomposition au dernier zéro.** Les événements $A_{n,k}$ « $S_k=0$ et $S_i\ne0$ pour $k<i\le n$ » partitionnent l'univers (Q15) et vérifient $P(A_{n,k})=P(S_k=0)P(E_{n-k})$ (Q14). En passant aux fonctions génératrices, on obtient la relation fondamentale $\frac{1}{1-x}=F(x)G(x)$ (Q16) entre $F(x)=\sum P(S_n=0)x^n$ et $G(x)=\sum P(E_n)x^n$.

**Résultats classiques retrouvés.** $P(S_{2p}=0)=\frac{1}{4^p}\binom{2p}{p}\sim\frac{1}{\sqrt{\pi p}}$ (Stirling, ou parties A–C) ; $P(T>n)\sim\sqrt{\frac{2}{\pi n}}$ ; $P(T=2n)=\frac{1}{2n-1}\binom{2n}{n}4^{-n}\sim\frac{1}{2\sqrt\pi\,n^{3/2}}$ ; $T$ est p.s. fini mais d'espérance infinie.

## Bilan

**Méthodes à retenir**

- Série binomiale de $(1-x)^{-1/2}$ : $\frac{1}{4^k}\binom{2k}{k}$ est le coefficient central normalisé (Q1) ; produit de Cauchy de séries entières (Q16) ; unicité des coefficients (Q22).
- Transfert taubérien : $\sqrt{1-x}f(x)\to L$ entraîne $\sum_{k\le n}a_k\sim\frac{2L}{\sqrt\pi}\sqrt n$ (Q2–Q7, via $x\mapsto x^{p+1}$, l'intégrale de Gauss, les polynômes, puis la fonction seuil $h$ de valeur 2) ; réciproque sous monotonie : $S_n\sim\lambda\sqrt n$ et $(a_n)$ décroissante positive entraînent $a_n\sim\frac{\lambda}{2\sqrt n}$ (Q8–Q11, encadrement entre $[\alpha n]$ et $[\beta n]$).
- Marche aléatoire : propriété de Markov forte (Q12–Q13), décomposition au dernier zéro (Q14–Q15), fonctions génératrices $F(x)G(x)=\frac{1}{1-x}$ (Q16), télescopage sur $P(T=n)=P(E_{n-1})-P(E_n)$ (Q21).

**Résultats numériques à vérifier dans vos calculs** : $\sum_{k=0}^n a_k\sim2\sqrt n$ avec $a_k=\frac{1}{4^k}\binom{2k}{k}$ (Q7) ; $P(E_n)\sim\sqrt{2/(\pi n)}$ (Q19) ; $P(T=2)=\frac12$, $P(T=4)=\frac18$ (Q22).

**Prérequis à revoir** : séries entières (rayon, produit de Cauchy, unicité des coefficients), intégrale de Gauss et changement de variable, convergence monotone/dominée, probabilités discrètes (indépendance, partition), partie entière et équivalents usuels, formule de Stirling.

**Questions classiques transposables** : Q1 (série génératrice du binôme central), Q7 (Karamata avec fonction seuil), Q10–Q11 (encadrement taubérien), Q15–Q16 (dernier zéro et convolution), Q18 (fonction génératrice d'une marche), Q21–Q22 (loi du temps de retour, coefficients de Catalan déguisés).

**Limites de la source** : la figure 1 de l'énoncé (exemple de trajectoire) n'a pas été extraite en texte, mais elle est purement illustrative ; aucune question n'en dépend, donc aucune réponse n'est affectée.
