# BEL BL — Mathématiques (oral, tronc commun) — 15 juin, planche 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2a9ca298af57d5b45e1cc304cd0ba8350dd25702#diff-7fd4ba34ab746cb34bfa30f1415ee5aff9bd824db30c43836a3ec91c8ecc150d) |

## Présentation du sujet

Épreuve orale de mathématiques (tronc commun) du concours 2024 d'entrée à l'ENS Paris, voie B/L : planche 2 du 15 juin 2024. La planche comporte deux exercices indépendants, que le candidat présente tous deux dans l'ordre de son choix (préparation de 90 minutes, interrogation d'environ 30 minutes).

- **Exercice 1 — probabilités.** Cent événements $B_1,\dots,B_{100}$ vérifient $\mathbb{P}(B_k)=\frac{1}{100}$ pour tout $k$ ; $X_k$ est l'indicatrice de $B_k$ et $S=\sum_{k=1}^{100}X_k$. Les cinq questions portent sur la loi de $S$ quand les $X_k$ sont indépendantes (Q1), quand les $B_k$ sont deux à deux disjoints (Q2), sur l'espérance de $S$ (Q3), sur un encadrement de $\mathrm{Cov}(X_i,X_j)$ (Q4), et sur la majoration de $\mathbb{E}[S^2]$ avec discussion du cas d'égalité (Q5).
- **Exercice 2 — analyse.** Pour $n\ge 2$ entier, $f(t)=\prod_{k=0}^{n}|t-k|$ sur $[0,n]$. On localise le maximum de $f$ (continuité sur un segment, symétrie $f(n-t)=f(t)$, comparaison de $f(t-1)$ et $f(t)$), puis on l'identifie sur $]0,1[$ grâce à la dérivée logarithmique $g(t)=\sum_{k=0}^{n}\frac{1}{t-k}$ : décroissance stricte, limites, unicité du point $t_n$, relation $\frac{1}{t_n}=\sum_{k=1}^{n}\frac{1}{k-t_n}$.

Notions mobilisées : loi binomiale, linéarité de l'espérance, covariance, variance d'une somme ; continuité sur un segment, dérivation, dérivée logarithmique, théorème des valeurs intermédiaires, stricte monotonie.

## Exercice 1

### Q1
#### Solution
Sous l'hypothèse d'indépendance, les $X_k$ sont des variables de Bernoulli indépendantes de même paramètre $p=\mathbb{P}(B_k)=\frac{1}{100}$ ; leur somme suit la loi binomiale :

$$\boxed{S \sim \mathcal{B}\left(100,\frac{1}{100}\right)}$$

Autrement dit, pour tout $k\in\{0,1,\dots,100\}$ :

$$\boxed{\mathbb{P}(S=k)=\binom{100}{k}\left(\frac{1}{100}\right)^{k}\left(\frac{99}{100}\right)^{100-k}}$$

### Q2
#### Solution
Les $B_k$ étant deux à deux disjoints, au plus un d'entre eux est réalisé : $S$ ne prend que les valeurs $0$ et $1$. L'union étant disjointe (et $\sum_{k=1}^{100}\frac{1}{100}=1$) :

$$\mathbb{P}(S=1)=\mathbb{P}\left(\bigcup_{k=1}^{100}B_k\right)$$

$$=\sum_{k=1}^{100}\mathbb{P}(B_k)$$

$$=1$$

$$\boxed{S=1 \text{ presque sûrement}}$$

(la loi de $S$ est la masse de Dirac en 1, c'est-à-dire la loi de Bernoulli de paramètre 1).

### Q3
#### Solution
Par linéarité de l'espérance, valable sans aucune hypothèse d'indépendance, et comme $\mathbb{E}[X_k]=\mathbb{P}(B_k)$ :

$$\mathbb{E}[S]=\sum_{k=1}^{100}\mathbb{E}[X_k]$$

$$=\sum_{k=1}^{100}\frac{1}{100}$$

$$\boxed{\mathbb{E}[S]=1}$$

### Q4
#### Solution
Pour $i,j\in\{1,\dots,100\}$, le produit $X_iX_j$ est l'indicatrice de $B_i\cap B_j$, donc :

$$\mathrm{Cov}(X_i,X_j)=\mathbb{E}[X_iX_j]-\mathbb{E}[X_i]\,\mathbb{E}[X_j]$$

$$=\mathbb{P}(B_i\cap B_j)-\frac{1}{10000}$$

**Majoration.** Si $i=j$ : $\mathrm{Cov}(X_i,X_i)=\mathrm{Var}(X_i)=\frac{1}{100}\times\frac{99}{100}=\frac{99}{10000}$. Si $i\neq j$, l'inclusion $B_i\cap B_j\subseteq B_i$ donne $\mathbb{P}(B_i\cap B_j)\le\mathbb{P}(B_i)=\frac{1}{100}$, donc :

$$\mathrm{Cov}(X_i,X_j)\le\frac{1}{100}-\frac{1}{10000}$$

$$=\frac{99}{10000}$$

**Minoration.** Comme $\mathbb{P}(B_i\cap B_j)\ge 0$ :

$$\mathrm{Cov}(X_i,X_j)\ge-\frac{1}{10000}$$

$$\boxed{-\frac{1}{10000}\le \mathrm{Cov}(X_i,X_j)\le \frac{99}{10000}}$$

### Q5
#### Solution
Comme $X_k^2=X_k$ (indicatrice), on a $S^2=S+2\sum_{1\le i<j\le 100}X_iX_j$, d'où :

$$\mathbb{E}[S^2]=\mathbb{E}[S]+2\sum_{1\le i<j\le 100}\mathbb{P}(B_i\cap B_j)$$

Or $B_i\cap B_j\subseteq B_j$ implique $\mathbb{P}(B_i\cap B_j)\le\frac{1}{100}$, et il y a $\binom{100}{2}=4950$ couples $(i,j)$ avec $i<j$. Avec Q3 :

$$\mathbb{E}[S^2]\le 1+2\times 4950\times\frac{1}{100}$$

$$\boxed{\mathbb{E}[S^2]\le 100}$$

**Cas d'égalité.** Oui : prenons $B_1=B_2=\dots=B_{100}=B$ avec $\mathbb{P}(B)=\frac{1}{100}$. Alors $X_1=\dots=X_{100}=\mathbf{1}_B$, donc $S=100\,\mathbf{1}_B$ et :

$$\mathbb{E}[S^2]=100^2\,\mathbb{P}(B)$$

$$=10000\times\frac{1}{100}$$

$$=100$$

**Il suffit donc que tous les $B_k$ soient un même événement de probabilité $\frac{1}{100}$.**

Si $\mathbb{E}[S^2]=100$, chacune des $4950$ probabilités d'intersection doit atteindre sa borne $1/100$. Pour tout $i<j$, on a donc

$$
\begin{aligned}
\mathbb{P}(X_i\ne X_j)&=\mathbb{P}(B_i)+\mathbb{P}(B_j)-2\mathbb{P}(B_i\cap B_j)\\
&=0.
\end{aligned}
$$

Les couples étant en nombre fini, toutes les indicatrices coïncident presque sûrement. Réciproquement, dans ce cas $S=100X_1$ presque sûrement et le calcul précédent s'applique.

## Exercice 2

### Q1a
#### Solution
$f$ est la valeur absolue du polynôme $t\mapsto\prod_{k=0}^{n}(t-k)$ : elle est continue sur le segment $[0,n]$. Le théorème des bornes atteintes sur un segment donne donc

$$\boxed{f \text{ atteint son maximum sur } [0,n]}$$

### Q1b
#### Solution
Pour $t\in[0,n]$, en posant $j=n-k$ dans le produit (l'indice $j$ parcourt aussi $\{0,\dots,n\}$) :

$$f(n-t)=\prod_{k=0}^{n}|n-t-k|$$

$$f(n-t)=\prod_{j=0}^{n}|j-t|$$

$$\boxed{f(n-t)=f(t)}$$

pour tout $t\in[0,n]$ : $f$ est symétrique par rapport à $\frac{n}{2}$. Les valeurs prises sur $[\frac{n}{2},n]$ sont donc déjà prises sur $[0,\frac{n}{2}]$, et le maximum de Q1a est atteint sur :

$$\boxed{\left[0,\frac{n}{2}\right]}$$

### Q1c
#### Solution
Soit $t\in[1,n]$ non entier, de sorte que $f(t)\neq 0$. Alors :

$$\frac{f(t-1)}{f(t)}=\frac{\prod_{k=0}^{n}|t-1-k|}{\prod_{k=0}^{n}|t-k|}$$

$$\frac{f(t-1)}{f(t)}=\frac{\prod_{j=1}^{n+1}|t-j|}{\prod_{j=0}^{n}|t-j|}$$

$$\frac{f(t-1)}{f(t)}=\frac{|t-(n+1)|}{|t|}$$

Comme $1\le t\le n$, on a $|t|=t$ et $|t-(n+1)|=n+1-t$, donc :

$$\boxed{\frac{f(t-1)}{f(t)}=\frac{n+1-t}{t}}$$

Si de plus $t\in[1,\frac{n}{2}]$ (non entier), alors $t\le\frac{n}{2}<\frac{n+1}{2}$, donc $n+1-t>t$ :

$$\boxed{f(t-1)>f(t)}$$

Soit $t^*\in[0,\frac{n}{2}]$ un point où $f$ atteint son maximum (Q1a–Q1b). Si $t^*$ est un entier de $[1,\frac{n}{2}]$, alors $f(t^*)=0<f(\frac{1}{2})$, absurde. Si $t^*\in[1,\frac{n}{2}]$ non entier, alors $f(t^*-1)>f(t^*)$, absurde. Donc $t^*\in[0,1[$, et comme $f(0)=0<f(\frac{1}{2})$ :

$$\boxed{f \text{ atteint son maximum sur } ]0,1[}$$

### Q2a
#### Solution
Sur $]0,1[$, le polynôme $P(t)=\prod_{k=0}^{n}(t-k)$ ne s'annule pas et garde le signe constant $(-1)^n$ : on a $f=(-1)^nP$ sur $]0,1[$. Ainsi $f$ y est dérivable (c'est un polynôme) et ne s'annule pas. Les facteurs de $f(t)=t\prod_{k=1}^n(k-t)$ étant positifs, on obtient

$$\ln f(t)=\ln t+\sum_{k=1}^n\ln(k-t).$$

Pour $1\le k\le n$, la dérivée de $\ln(k-t)$ vaut $-\frac{1}{k-t}=\frac{1}{t-k}$. On en déduit

$$\frac{f'(t)}{f(t)}=\sum_{k=0}^{n}\frac{1}{t-k}$$

$$\boxed{\frac{f'(t)}{f(t)}=g(t)}$$

pour tout $t\in]0,1[$.

### Q2b
#### Solution
Pour tout $t\in]0,1[$ :

$$g'(t)=-\sum_{k=0}^{n}\frac{1}{(t-k)^2}<0$$

$$\boxed{g \text{ est strictement décroissante sur } ]0,1[}$$

**Limites.** Quand $t\to 0^+$, le terme $\frac{1}{t}$ tend vers $+\infty$ et les autres termes tendent vers des limites finies ; quand $t\to 1^-$, le terme $\frac{1}{t-1}$ tend vers $-\infty$ :

$$\lim_{t\to 0^+}g(t)=+\infty$$

$$\lim_{t\to 1^-}g(t)=-\infty$$

**Maximum de $f$ sur $]0,1[$.** $g$ est continue et strictement décroissante, de $+\infty$ à $-\infty$ : d'après le théorème des valeurs intermédiaires, il existe un unique $t_n\in]0,1[$ tel que :

$$g(t_n)=0$$

Sur $]0,1[$, on a $f>0$, donc le signe de $f'$ est celui de $g$ : $f'>0$ sur $]0,t_n[$ et $f'<0$ sur $]t_n,1[$. Ainsi :

$$\boxed{f \text{ atteint sur } ]0,1[ \text{ son maximum en un unique réel } t_n}$$

**Relation sur $t_n$.** $g(t_n)=0$ s'écrit $\frac{1}{t_n}+\sum_{k=1}^{n}\frac{1}{t_n-k}=0$, soit :

$$\boxed{\frac{1}{t_n}=\sum_{k=1}^{n}\frac{1}{k-t_n}}$$

## Bilan

- **Exercice 1 (probabilités).** Somme d'indicatrices : loi binomiale $\mathcal{B}(100,1/100)$ sous indépendance (Q1) ; sous disjointude deux à deux, $S=1$ presque sûrement car $\sum_k\mathbb{P}(B_k)=1$ (Q2) ; linéarité de l'espérance sans hypothèse d'indépendance, $\mathbb{E}[S]=1$ (Q3) ; $\mathrm{Cov}(X_i,X_j)=\mathbb{P}(B_i\cap B_j)-\frac{1}{10000}$, encadrée par $-\frac{1}{10000}$ et $\frac{99}{10000}$ grâce à $B_i\cap B_j\subseteq B_i$ (Q4) ; $\mathbb{E}[S^2]=\mathbb{E}[S]+2\sum_{i<j}\mathbb{P}(B_i\cap B_j)\le 100$, avec égalité si et seulement si tous les $B_k$ sont confondus presque sûrement (Q5).
- **Exercice 2 (analyse).** $f$ continue sur le segment $[0,n]$ atteint son maximum (Q1a) ; la symétrie $f(n-t)=f(t)$ ramène l'étude à $[0,n/2]$ (Q1b) ; le rapport $\frac{f(t-1)}{f(t)}=\frac{n+1-t}{t}$ montre que $f(t-1)>f(t)$ pour $t\in[1,n/2]$ non entier, donc le maximum est sur $]0,1[$ (Q1c) ; sur $]0,1[$, la dérivée logarithmique $f'/f=g=\sum_k\frac{1}{t-k}$ est strictement décroissante de $+\infty$ à $-\infty$, d'où un unique $t_n$ avec $g(t_n)=0$, unique point où $f$ atteint son maximum sur $]0,1[$, et la relation $\frac{1}{t_n}=\sum_{k=1}^n\frac{1}{k-t_n}$ (Q2a–Q2b). Par symétrie, le maximum global sur $[0,n]$ est aussi atteint en $n-t_n$.
- **Méthodes à retenir** : indicatrice et somme de Bernoulli (loi binomiale) ; $0\le\mathbb{P}(A\cap B)\le\min(\mathbb{P}(A),\mathbb{P}(B))$ ; $S^2=S+2\sum_{i<j}X_iX_j$ ; continuité sur un segment ; dérivée logarithmique d'un produit ; TVI + stricte monotonie pour l'existence et l'unicité d'un zéro.
