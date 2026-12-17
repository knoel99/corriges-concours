# BEL BL — Mathématiques (oral, tronc commun) — 15 juin, planche 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2a9ca298af57d5b45e1cc304cd0ba8350dd25702#diff-b5b57297ea48e66dd5c158a7219a98e1e38cbd00cc962602f1f9305be0eb88dd) |

## Présentation du sujet

Épreuve orale de mathématiques (tronc commun) du concours 2024 d'entrée à l'ENS Paris, voie B/L : planche 2 du 15 juin 2024. Le candidat présente les **deux exercices indépendants** dans l'ordre de son choix : **90 minutes de préparation**, puis une **interrogation d'environ 30 minutes** (présentation des résultats sans intervention du jury, limitée à 15 minutes, puis entretien).

**Découpage et notions mobilisées** :

- **Exercice 1 — probabilités (Q1 à Q5)** : cent événements $B_k$ de probabilité $1/100$, indicatrices $X_k$, somme $S$. Notions : loi binomiale, loi de Bernoulli, linéarité de l'espérance, covariance, variance d'une somme, inclusion $A\cap B\subseteq A$. Seule la Q1 suppose les variables indépendantes et seule la Q2 suppose les événements deux à deux disjoints. Les Q3 à Q5 reviennent aux seules hypothèses communes.
- **Exercice 2 — analyse (Q1a à Q2b)** : pour $n\ge 2$, étude du maximum de $f(t)=\prod_{k=0}^{n}|t-k|$ sur $[0,n]$. Notions : continuité sur un segment, symétrie, télescopage de produits, dérivation, dérivée logarithmique, stricte monotonie, théorème des valeurs intermédiaires.

**Difficulté et gestion du temps** : en préparation, compter environ 40–45 minutes par exercice. **Questions abordables à ne pas laisser passer** : Q1–Q3 (exercice 1, résultats de cours directs) et Q1a–Q1b (exercice 2, continuité et symétrie). Les deux questions de synthèse sont **Q5** (cas d'égalité de $\mathbb{E}[S^2]$) et **Q2b** (unicité de $t_n$ et relation sur $t_n$). L'oral permet de présenter les deux exercices : annoncer d'emblée le plan « exercice 1 : probabilités, exercice 2 : maximum d'un produit ».

## Exercice 1

Cet exercice enchaîne les trois situations classiques autour d'une somme d'indicatrices : indépendance (loi exacte), disjointude (comportement dégénéré), puis cas général (espérance, covariance, moment d'ordre 2). **Rappels de cours** : l'indicatrice $X_k=\mathbf{1}_{B_k}$ vaut 1 si $B_k$ est réalisé, 0 sinon, et $\mathbb{E}[X_k]=\mathbb{P}(B_k)$, $\mathrm{Var}(X_k)=p(1-p)$ avec $p=\mathbb{P}(B_k)$ ; une somme de $n$ variables de Bernoulli **indépendantes et de même paramètre** $p$ suit la loi binomiale $\mathcal{B}(n,p)$ ; la linéarité de l'espérance $\mathbb{E}[\sum X_k]=\sum\mathbb{E}[X_k]$ ne requiert **aucune indépendance** entre les indicatrices ; $\mathrm{Cov}(X_i,X_j)=\mathbb{E}[X_iX_j]-\mathbb{E}[X_i]\mathbb{E}[X_j]$ et $\mathrm{Var}(\sum X_k)=\sum\mathrm{Var}(X_k)+2\sum_{i<j}\mathrm{Cov}(X_i,X_j)$.

### Q1
> [!INDICATION]
> Reconnaître la situation de cours : une somme de variables de Bernoulli indépendantes et de même paramètre.

> [!INDICATION]
> Nommer la loi de $S$ et écrire la formule générale $\mathbb{P}(S=k)$ avec $n=100$ et $p=\frac{1}{100}$.

#### Solution
Sous l'hypothèse d'indépendance, les $X_k$ sont des variables de Bernoulli indépendantes de même paramètre $p=\mathbb{P}(B_k)=\frac{1}{100}$ ; leur somme suit la loi binomiale :

$$\boxed{S \sim \mathcal{B}\left(100,\frac{1}{100}\right)}$$

Autrement dit, pour tout $k\in\{0,1,\dots,100\}$ :

$$\boxed{\mathbb{P}(S=k)=\binom{100}{k}\left(\frac{1}{100}\right)^{k}\left(\frac{99}{100}\right)^{100-k}}$$

> [!METHODE]
> Somme de $n$ Bernoulli i.i.d. de paramètre $p$ ⟹ loi binomiale $\mathcal{B}(n,p)$ : résultat de cours à citer directement, avec la formule des probabilités.

### Q2
> [!INDICATION]
> Si les $B_k$ sont deux à deux disjoints, combien d'entre eux peuvent être réalisés simultanément ? Quelles valeurs peut prendre $S$ ?

> [!INDICATION]
> $S=1$ signifie « au moins un des $B_k$ est réalisé » : calculer $\mathbb{P}(S=1)$ avec la formule de l'union disjointe, en utilisant $\mathbb{P}(B_k)=\frac{1}{100}$.

#### Solution
Les $B_k$ étant deux à deux disjoints, au plus un d'entre eux est réalisé : $S$ ne prend que les valeurs $0$ et $1$. L'union étant disjointe (et $\sum_{k=1}^{100}\frac{1}{100}=1$) :

$$\mathbb{P}(S=1)=\mathbb{P}\left(\bigcup_{k=1}^{100}B_k\right)$$

$$=\sum_{k=1}^{100}\mathbb{P}(B_k)$$

$$=1$$

$$\boxed{S=1 \text{ presque sûrement}}$$

(la loi de $S$ est la masse de Dirac en 1, c'est-à-dire la loi de Bernoulli de paramètre 1).

> [!PIEGE]
> Ne pas conclure que $S$ est nul, ni que $\mathbb{P}(S=1)=\frac{1}{100}$ : c'est la **somme** des 100 probabilités qui vaut exactement 1. Autre piège : ce cas est incompatible avec l'indépendance de Q1 (des événements disjoints de probabilité non nulle ne sont pas indépendants).

### Q3
> [!INDICATION]
> Quelles hypothèses faut-il pour écrire $\mathbb{E}[S]=\sum_k\mathbb{E}[X_k]$ ? Et que vaut $\mathbb{E}[X_k]$ ?

#### Solution
Par linéarité de l'espérance, valable sans aucune hypothèse d'indépendance, et comme $\mathbb{E}[X_k]=\mathbb{P}(B_k)$ :

$$\mathbb{E}[S]=\sum_{k=1}^{100}\mathbb{E}[X_k]$$

$$=\sum_{k=1}^{100}\frac{1}{100}$$

$$\boxed{\mathbb{E}[S]=1}$$

> [!METHODE]
> Pour une somme finie de variables d'espérance finie, la linéarité s'applique même si les variables sont dépendantes. Les indicatrices sont bornées, donc leur covariance existe aussi sans hypothèse d'indépendance.

### Q4
> [!INDICATION]
> Partir de la définition $\mathrm{Cov}(X_i,X_j)=\mathbb{E}[X_iX_j]-\mathbb{E}[X_i]\mathbb{E}[X_j]$ et reconnaître $X_iX_j$ comme l'indicatrice d'un événement.

> [!INDICATION]
> Encadrer $\mathbb{P}(B_i\cap B_j)$ : minoration par 0, majoration par $\mathbb{P}(B_i)$ grâce à l'inclusion $B_i\cap B_j\subseteq B_i$. Ne pas oublier le cas $i=j$, où la covariance est une variance.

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

> [!METHODE]
> Pour deux événements quelconques, $0\le\mathbb{P}(A\cap B)\le\min(\mathbb{P}(A),\mathbb{P}(B))$ : c'est l'inégalité qui pilote tout l'exercice. Les deux bornes sont atteignables ($B_i\cap B_j=\emptyset$ ; $i=j$).

### Q5
> [!INDICATION]
> Comment exprimer $S^2$ en fonction des $X_k$ et des $X_iX_j$ ? (penser que $X_k^2=X_k$). Majorer ensuite chaque $\mathbb{P}(B_i\cap B_j)$ et compter les couples.

> [!INDICATION]
> Pour le cas d'égalité : à quelle condition a-t-on $\mathbb{P}(B_i\cap B_j)=\frac{1}{100}=\mathbb{P}(B_i)$ pour **tous** les couples $i\neq j$ ?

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

> [!PIEGE]
> Le cas d'égalité n'est **pas** le cas indépendant de Q1 : sous indépendance, $\mathrm{Var}(S)=100\times\frac{1}{100}\times\frac{99}{100}=\frac{99}{100}$, donc $\mathbb{E}[S^2]=\mathrm{Var}(S)+\mathbb{E}[S]^2=1+\frac{99}{100}=1{,}99$, bien inférieur à 100. En cas d'égalité, on a presque sûrement $X_1=\dots=X_{100}$, donc $S\in\{0,100\}$ presque sûrement.

#### Compléments de cours — Exercice 1 (somme d'indicatrices)

**Lois usuelles.** Variable de Bernoulli de paramètre $p$ : $\mathbb{P}(X=1)=p$, $\mathbb{P}(X=0)=1-p$, $\mathbb{E}[X]=p$, $\mathrm{Var}(X)=p(1-p)$. Somme de $n$ Bernoulli **indépendantes et de même paramètre** $p$ : loi binomiale $\mathcal{B}(n,p)$, $\mathbb{P}(S=k)=\binom{n}{k}p^k(1-p)^{n-k}$, $\mathbb{E}[S]=np$, $\mathrm{Var}(S)=np(1-p)$.

**Espérance et covariance.** Pour des variables à valeurs dans un ensemble fini, la linéarité de l'espérance et les formules suivantes valent sans hypothèse d'indépendance. $\mathrm{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y]$ ; $\mathrm{Var}(X+Y)=\mathrm{Var}(X)+\mathrm{Var}(Y)+2\mathrm{Cov}(X,Y)$, et pour une somme de $n$ variables, $\mathrm{Var}(S)=\sum_k\mathrm{Var}(X_k)+2\sum_{i<j}\mathrm{Cov}(X_i,X_j)$.

**Inclusion et intersection.** $A\cap B\subseteq A$ et $A\cap B\subseteq B$, donc $\mathbb{P}(A\cap B)\le\min(\mathbb{P}(A),\mathbb{P}(B))$ ; si $A$ et $B$ sont disjoints, $\mathbb{P}(A\cap B)=0$ et $\mathbb{P}(A\cup B)=\mathbb{P}(A)+\mathbb{P}(B)$.

## Exercice 2

Cet exercice localise le maximum de la valeur absolue d'un produit de facteurs affines sur un segment, en trois temps : existence par continuité, réduction par symétrie, puis comparaison de $f(t-1)$ et $f(t)$ qui repousse le maximum vers $]0,1[$ ; l'étude fine sur $]0,1[$ passe par la dérivée logarithmique. **Rappels de cours** : toute fonction continue sur un segment y atteint ses bornes ; la dérivée logarithmique d'un produit non nul : $\frac{P'}{P}=\sum\frac{u_k'}{u_k}$ ; si $g$ est continue et strictement monotone de $+\infty$ à $-\infty$, elle s'annule en un unique point (TVI + unicité par stricte monotonie).

### Q1a
> [!INDICATION]
> $f$ est-elle continue sur $[0,n]$ ? Que dit le théorème des bornes atteintes sur un segment ?

#### Solution
$f$ est la valeur absolue du polynôme $t\mapsto\prod_{k=0}^{n}(t-k)$ : elle est continue sur le segment $[0,n]$. Le théorème des bornes atteintes sur un segment donne donc

$$\boxed{f \text{ atteint son maximum sur } [0,n]}$$

### Q1b
> [!INDICATION]
> Dans le produit $\prod_{k=0}^{n}|n-t-k|$, poser $j=n-k$ : que devient le produit ? Que vaut $f(n-t)$ ?

> [!INDICATION]
> Si un maximum est atteint en $t\in[\frac{n}{2},n]$, à quel intervalle appartient $n-t$ ? Que peut-on en déduire ?

#### Solution
Pour $t\in[0,n]$, en posant $j=n-k$ dans le produit (l'indice $j$ parcourt aussi $\{0,\dots,n\}$) :

$$f(n-t)=\prod_{k=0}^{n}|n-t-k|$$

$$f(n-t)=\prod_{j=0}^{n}|j-t|$$

$$\boxed{f(n-t)=f(t)}$$

pour tout $t\in[0,n]$ : $f$ est symétrique par rapport à $\frac{n}{2}$. Les valeurs prises sur $[\frac{n}{2},n]$ sont donc déjà prises sur $[0,\frac{n}{2}]$, et le maximum de Q1a est atteint sur :

$$\boxed{\left[0,\frac{n}{2}\right]}$$

> [!METHODE]
> Dès qu'une fonction vérifie $f(n-t)=f(t)$, se ramener à $[0,\frac{n}{2}]$ : la moitié droite ne contient aucune valeur nouvelle.

### Q1c
> [!INDICATION]
> Exprimer $f(t-1)$ comme un produit portant sur $j=1,\dots,n+1$, puis télescoper avec le produit de $f(t)$ : il ne reste qu'un rapport de deux facteurs.

> [!INDICATION]
> Pour $t\in[1,\frac{n}{2}]$ non entier, comparer le quotient obtenu à $1$. Un tel $t$ peut-il maximiser $f$ ? Examiner séparément les entiers, y compris $0$.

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

> [!PIEGE]
> Ne pas oublier d'exclure les entiers : en un entier $k$, $f(k)=0$, ce qui ne peut pas être un maximum puisque $f>0$ sur chaque intervalle $]k,k+1[$.

### Q2a
> [!INDICATION]
> Sur $]0,1[$, quel est le signe du polynôme $\prod_{k=0}^{n}(t-k)$ ? $f$ y est-elle dérivable et non nulle ?

> [!INDICATION]
> Écrire $f(t)$ comme un produit de facteurs positifs sur $]0,1[$. Comment transformer ce produit en somme avant de dériver ?

#### Solution
Sur $]0,1[$, le polynôme $P(t)=\prod_{k=0}^{n}(t-k)$ ne s'annule pas et garde le signe constant $(-1)^n$ : on a $f=(-1)^nP$ sur $]0,1[$. Ainsi $f$ y est dérivable (c'est un polynôme) et ne s'annule pas. Les facteurs de $f(t)=t\prod_{k=1}^n(k-t)$ étant positifs, on obtient

$$\ln f(t)=\ln t+\sum_{k=1}^n\ln(k-t).$$

Pour $1\le k\le n$, la dérivée de $\ln(k-t)$ vaut $-\frac{1}{k-t}=\frac{1}{t-k}$. On en déduit

$$\frac{f'(t)}{f(t)}=\sum_{k=0}^{n}\frac{1}{t-k}$$

$$\boxed{\frac{f'(t)}{f(t)}=g(t)}$$

pour tout $t\in]0,1[$.

> [!METHODE]
> Pour un produit de facteurs positifs, dériver le logarithme permet de remplacer le produit par une somme. Comme $f>0$ sur $]0,1[$, le signe de $f'/f$ donne celui de $f'$.

### Q2b
> [!INDICATION]
> Calculer $g'(t)$ : chaque terme $\frac{1}{t-k}$ a pour dérivée $-\frac{1}{(t-k)^2}$. Quelles sont les limites de $g$ en $0^+$ et $1^-$ (termes dominants $\frac{1}{t}$ et $\frac{1}{t-1}$) ?

> [!INDICATION]
> Utiliser le théorème des valeurs intermédiaires et la stricte monotonie pour étudier les zéros de $g$. Relier ensuite le signe de $g$ à celui de $f'$ grâce à Q2a. Pour la dernière relation, isoler le terme d'indice $0$ dans la somme.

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

> [!METHODE]
> Pour localiser le maximum d'un produit positif sur un intervalle où il ne s'annule pas : dérivée logarithmique, étude de $g$, TVI + stricte monotonie pour l'unicité du point critique. Par symétrie (Q1b), le maximum global sur $[0,n]$ est atteint en $t_n$ et en $n-t_n$, avec $f(t_n)=t_n\prod_{k=1}^{n}(k-t_n)$.

#### Compléments de cours — Exercice 2 (maximum d'un produit)

**Existence du maximum.** Toute fonction continue sur un segment $[a,b]$ y est bornée et y atteint ses bornes.

**Dérivée logarithmique.** Si $P=\prod u_k$ avec les $u_k$ dérivables et non nulles, alors $\frac{P'}{P}=\sum\frac{u_k'}{u_k}$. Ici $u_k(t)=t-k$, d'où $\frac{P'}{P}=\sum_{k=0}^{n}\frac{1}{t-k}$.

**Unicité d'un zéro.** Si $g$ est continue et strictement décroissante sur $]a,b[$ avec $\lim_{a^+}g=+\infty$ et $\lim_{b^-}g=-\infty$, alors $g$ s'annule en un unique point (existence par le TVI, unicité par stricte monotonie).

## Bilan

**Méthodes à retenir** :

- **Exercice 1** : somme d'indicatrices — loi binomiale sous indépendance (Q1) ; sous disjointude deux à deux, $S=1$ p.s. car $\sum_k\mathbb{P}(B_k)=1$ (Q2) ; linéarité de l'espérance sans hypothèse d'indépendance, $\mathbb{E}[S]=1$ (Q3) ; $\mathrm{Cov}(X_i,X_j)=\mathbb{P}(B_i\cap B_j)-\frac{1}{10000}$, encadrée par $-\frac{1}{10000}$ et $\frac{99}{10000}$ via $0\le\mathbb{P}(A\cap B)\le\min(\mathbb{P}(A),\mathbb{P}(B))$ (Q4) ; $S^2=S+2\sum_{i<j}X_iX_j$ donne $\mathbb{E}[S^2]\le 100$, avec égalité si et seulement si tous les $B_k$ sont confondus p.s. (Q5).
- **Exercice 2** : continuité sur un segment pour l'existence du maximum (Q1a) ; symétrie $f(n-t)=f(t)$ pour se ramener à $[0,n/2]$ (Q1b) ; télescopage du rapport $\frac{f(t-1)}{f(t)}=\frac{n+1-t}{t}$ pour montrer $f(t-1)>f(t)$ sur $[1,n/2]$ non entier et localiser le maximum sur $]0,1[$ (Q1c) ; dérivée logarithmique $f'/f=g=\sum_k\frac{1}{t-k}$, strictement décroissante de $+\infty$ à $-\infty$, d'où un unique $t_n$ avec $g(t_n)=0$ et la relation $\frac{1}{t_n}=\sum_{k=1}^n\frac{1}{k-t_n}$ (Q2a–Q2b).

**Pré-requis à revoir** : lois usuelles (Bernoulli, binomiale) et leurs moments ; linéarité de l'espérance, covariance, variance d'une somme ; inclusion et probabilité d'une intersection ; continuité sur un segment ; dérivation d'un produit, dérivée logarithmique ; TVI et stricte monotonie.

**Questions classiques transposables à d'autres sujets** : Q1 (somme de Bernoulli i.i.d.) ; Q2 (union disjointe de probabilité totale 1) ; Q4 (encadrement de covariance d'indicatrices) ; Q5 (moment d'ordre 2 d'une somme, cas d'égalité) ; Q1b–Q1c (symétrie et télescopage d'un produit) ; Q2a–Q2b (dérivée logarithmique et unicité du maximum).
