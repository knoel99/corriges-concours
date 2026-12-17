# BEL BL — Mathématiques (oral, tronc commun) — 13 juin, planche 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b936046018ea6f308b06b21c97e2b634aa9f365c#diff-4756620bc0645f558b780447cd7ead27c31f3b80c7b064c1424d0029c3b3758a) |

## Présentation du sujet

Oral de mathématiques du concours d'entrée à l'ENS Paris, voie B/L, session 2024 — planche 1 du 13 juin 2024 (tronc commun). La planche propose **deux exercices indépendants**, à préparer pendant 90 minutes et à présenter tous deux à l'oral (30 minutes environ), dans l'ordre de son choix : d'abord une présentation des résultats sans intervention du jury (10 à 15 minutes recommandées — ne pas recopier l'intégralité des calculs, se concentrer sur les points clés du raisonnement), puis un échange avec le jury, qui peut approfondir n'importe quelle question, y compris non abordée pendant la préparation.

- **Exercice 1 — Inégalité unilatérale et médiane** (Q1 à Q4). Soit $X$ une variable aléatoire réelle d'espérance $\mu \in \mathbb{R}$ et de variance $\sigma^2 > 0$.
  On montre que pour tous $t > 0$ et $a \geq 0$, $P(X-\mu \geq t) \leq \frac{\sigma^2+a^2}{(t+a)^2}$ (Q1).
  On en déduit l'inégalité de Cantelli $P(X-\mu \geq t) \leq \frac{\sigma^2}{\sigma^2+t^2}$ (Q2), puis $P(X \geq \mu+\sigma) \leq \frac{1}{2}$ et $P(X \leq \mu-\sigma) \leq \frac{1}{2}$ (Q3), et enfin $|m-\mu| \leq \sigma$ pour toute médiane $m$ de $X$ (Q4).
  Notions mobilisées : espérance, variance, inégalité de Markov, minimisation d'une fonction d'une variable, médiane, symétrie $X \mapsto -X$.
- **Exercice 2 — Application multiplicative sur $M_n(\mathbb{R})$** (Q5 à Q10). Soit $\varphi : M_n(\mathbb{R}) \to \mathbb{R}$ non constante telle que $\varphi(AB) = \varphi(A)\varphi(B)$ pour toutes matrices $A, B$ — sans hypothèse de linéarité.
  On détermine $\varphi(O)$ et $\varphi(I)$ (Q5, Q6).
  On montre que $A$ inversible entraîne $\varphi(A) \neq 0$ (Q7), que $\varphi(A) = 0$ ou non ne dépend que du rang de $A$ (Q8), qu'une matrice nilpotente a une image nulle (Q9), et l'on en déduit que $\varphi(A) \neq 0$ entraîne $A$ inversible (Q10).
  Notions mobilisées : morphisme multiplicatif, $GL_n(\mathbb{R})$, équivalence des matrices de même rang, matrices nilpotentes (bloc de Jordan).

## Exercice 1 — Inégalité unilatérale de Bienaymé-Tchebychev et médiane

### Q1
#### Solution

Soit $t > 0$ et $a \geq 0$. Sur l'événement $\{X-\mu \geq t\}$, on a $X-\mu+a \geq t+a > 0$, donc $(X-\mu+a)^2 \geq (t+a)^2$. En dehors de cet événement, le carré reste positif ou nul. On a donc partout

$$(t+a)^2\,\mathbf{1}_{\{X-\mu \geq t\}} \leq (X-\mu+a)^2.$$

Par croissance de l'espérance, il vient

$$(t+a)^2\, P(X-\mu \geq t) \leq \mathbb{E}\left[(X-\mu+a)^2\right]$$

Par définition de $\mu$ et $\sigma^2$, $\mathbb{E}[X-\mu] = 0$ et $\mathbb{E}[(X-\mu)^2] = \sigma^2$, donc en développant :

$$\mathbb{E}\left[(X-\mu+a)^2\right] = \sigma^2 + 2a\,\mathbb{E}[X-\mu] + a^2$$

$$\mathbb{E}\left[(X-\mu+a)^2\right] = \sigma^2 + a^2$$

D'où :

$$\boxed{P(X-\mu \geq t) \leq \frac{\sigma^2+a^2}{(t+a)^2}}$$

### Q2
#### Solution

L'inégalité de Q1 vaut pour tout $a \geq 0$ ; on choisit $a$ qui minimise $f(a) = \frac{\sigma^2+a^2}{(t+a)^2}$ sur $[0,+\infty[$. Sa dérivée vaut :

$$f'(a) = \frac{2a(t+a)^2 - 2(t+a)(\sigma^2+a^2)}{(t+a)^4}$$

$$f'(a) = \frac{2(at-\sigma^2)}{(t+a)^3}$$

Donc $f$ décroît sur $[0, \frac{\sigma^2}{t}]$ et croît sur $[\frac{\sigma^2}{t}, +\infty[$ : le minimum est atteint en $a^\star = \frac{\sigma^2}{t}$, et le calcul (numérateur et dénominateur se factorisent par $1 + \frac{\sigma^2}{t^2}$) donne :

$$f(a^\star) = \frac{\sigma^2}{\sigma^2+t^2}$$

En prenant $a = a^\star$ dans Q1 :

$$\boxed{P(X-\mu \geq t) \leq \frac{\sigma^2}{\sigma^2+t^2}}$$

### Q3
#### Solution

On applique Q2 avec $t = \sigma > 0$, en remarquant que $\{X \geq \mu+\sigma\} = \{X-\mu \geq \sigma\}$ :

$$P(X-\mu \geq \sigma) \leq \frac{\sigma^2}{\sigma^2+\sigma^2}$$

$$\boxed{P(X \geq \mu+\sigma) \leq \frac{1}{2}}$$

Pour la seconde inégalité, on applique Q2 à la variable $Y = -X$, dont l'espérance est $-\mu$ et la variance $\sigma^2$, avec $t = \sigma$ :

$$P(X \leq \mu-\sigma) = P\big(Y - (-\mu) \geq \sigma\big)$$

$$\boxed{P(X \leq \mu-\sigma) \leq \frac{1}{2}}$$

### Q4
#### Solution

Soit $m$ une médiane de $X$ : $P(X \leq m) \geq \frac{1}{2}$ et $P(X \geq m) \geq \frac{1}{2}$.

**Cas $m \geq \mu$.** Si $m = \mu$, le résultat est évident. Si $m > \mu$, les événements $\{X \geq m\}$ et $\{X-\mu \geq m-\mu\}$ sont identiques. Par définition de la médiane,

$$\frac{1}{2} \leq P(X-\mu \geq m-\mu).$$

On applique alors Q2 avec $t = m-\mu > 0$ et l'on obtient

$$P(X-\mu \geq m-\mu) \leq \frac{\sigma^2}{\sigma^2+(m-\mu)^2}$$

On en déduit :

$$\frac{1}{2} \leq \frac{\sigma^2}{\sigma^2+(m-\mu)^2}$$

$$\sigma^2 + (m-\mu)^2 \leq 2\sigma^2$$

$$\boxed{(m-\mu)^2 \leq \sigma^2}$$

**Cas $m < \mu$.** On applique le cas précédent à $Y = -X$ : $-m$ est une médiane de $Y$, car
$P(Y \leq -m) = P(X \geq m) \geq \frac{1}{2}$ et $P(Y \geq -m) = P(X \leq m) \geq \frac{1}{2}$.

L'espérance de $Y$ est $-\mu$. On obtient $|-m-(-\mu)| \leq \sigma$, soit :

$$\boxed{|m-\mu| \leq \sigma}$$

## Exercice 2 — Application multiplicative $\varphi : M_n(\mathbb{R}) \to \mathbb{R}$

### Q5 — Exercice 2.(1a) : déterminer $\varphi(O)$
#### Solution

Comme $O = O \cdot O$, la multiplicativité donne $\varphi(O) = \varphi(O)^2$, donc $\varphi(O) \in \{0,1\}$.

Si $\varphi(O) = 1$, alors pour toute matrice $A$, l'égalité $A \cdot O = O$ et la multiplicativité donnent $\varphi(A)\varphi(O) = \varphi(AO) = \varphi(O)$, donc $\varphi(A) = 1$ : $\varphi$ serait constante, ce qui est exclu. Ainsi :

$$\boxed{\varphi(O) = 0}$$

### Q6 — Exercice 2.(1b) : déterminer $\varphi(I)$
#### Solution

Comme $I = I \cdot I$, on a $\varphi(I) = \varphi(I)^2$, donc $\varphi(I) \in \{0,1\}$.

Si $\varphi(I) = 0$, alors pour toute matrice $A$, $A \cdot I = A$ donne $\varphi(A) = \varphi(AI) = \varphi(A)\varphi(I) = 0$ : $\varphi$ serait constante nulle, ce qui est exclu. Ainsi :

$$\boxed{\varphi(I) = 1}$$

### Q7 — Exercice 2.(2) : image d'une matrice inversible
#### Solution

Si $A$ est inversible d'inverse $A^{-1}$, alors $A A^{-1} = I$. La multiplicativité donne :

$$\varphi(A)\varphi(A^{-1}) = \varphi(AA^{-1})$$

$$\varphi(A)\varphi(A^{-1}) = \varphi(I) = 1$$

Un produit de deux réels vaut 1, donc aucun des deux facteurs n'est nul ; en particulier :

$$\boxed{\varphi(A) \neq 0}$$

### Q8 — Exercice 2.(3a) : le rang décide du caractère nul de $\varphi(A)$
#### Solution

Soient $A$ et $B$ de même rang. D'après le théorème de classification des matrices par équivalence, il existe $P, Q \in GL_n(\mathbb{R})$ telles que $B = P A Q$. La multiplicativité, appliquée deux fois, donne :

$$\varphi(B) = \varphi(P)\,\varphi(A)\,\varphi(Q)$$

D'après Q7, $\varphi(P) \neq 0$ et $\varphi(Q) \neq 0$, donc $\varphi(P)\varphi(Q) \neq 0$, et par conséquent :

$$\boxed{\varphi(A) = 0 \iff \varphi(B) = 0}$$

### Q9 — Exercice 2.(3b) : image d'une matrice nilpotente
#### Solution

Supposons $A^m=O$ avec $m\in\mathbb{N}$. Comme $A^0=I\neq O$, on a $m\geq 1$. La multiplicativité donne, par récurrence,

$$\varphi(A)^m = \varphi(A^m)$$

$$\varphi(A)^m = \varphi(O) = 0$$

Un réel dont la puissance $m$-ième est nulle est nul, donc :

$$\boxed{\varphi(A) = 0}$$

### Q10 — Exercice 2.(3c) : $\varphi(A) \neq 0$ entraîne $A$ inversible
#### Solution

On raisonne par contraposée. Soit $A$ non inversible, de rang $r \leq n-1$. Soit $J$ la matrice de taille $r+1$ dont les coefficients valent $1$ sur la première sous-diagonale et $0$ ailleurs (bloc de Jordan nilpotent).

On a $J=(0)$ si $r=0$. Pour $r\geq 1$, le schéma est le suivant.

$$
J = \begin{pmatrix}
0 & 0 & \cdots & 0 \\
1 & 0 & \ddots & \vdots \\
\vdots & \ddots & \ddots & 0 \\
0 & \cdots & 1 & 0
\end{pmatrix}
$$

Complétons $J$ par des lignes nulles en bas et des colonnes nulles à droite jusqu'à obtenir une matrice $N$ de taille $n$. Si $r=n-1$, on a simplement $N=J$.

Dans la base canonique, $Ne_i=e_{i+1}$ pour $1\leq i\leq r$ et $Ne_i=0$ pour $i>r$. Les $r$ premières colonnes sont donc linéairement indépendantes et les autres sont nulles. Ainsi $\operatorname{rg}(N)=r=\operatorname{rg}(A)$.

À chaque application de $N$, on passe au vecteur de base suivant ou au vecteur nul. Or $Ne_{r+1}=0$. Tous les vecteurs de la base sont donc annulés en au plus $r+1$ applications, d'où $N^{r+1}=O$.

D'après Q8, appliquée à $A$ et $N$ qui ont même rang :

$$\varphi(A) = 0 \iff \varphi(N) = 0$$

D'après Q9, $\varphi(N) = 0$. Donc $\varphi(A) = 0$.

Par contraposée :

$$\boxed{\varphi(A) \neq 0 \ \Rightarrow\ A \text{ inversible}}$$

En résumé, $\varphi$ s'annule exactement sur les matrices non inversibles.

## Bilan

- **Exercice 1** : l'argument central est la minoration $(X-\mu+a)^2 \geq (t+a)^2$ sur l'événement $\{X-\mu \geq t\}$, qui fournit une inégalité de Markov « unilatérale » ; le choix optimal $a = \sigma^2/t$ redonne l'inégalité de Cantelli $P(X-\mu \geq t) \leq \frac{\sigma^2}{\sigma^2+t^2}$.
  Avec $t = \sigma$, on obtient $P(X \geq \mu+\sigma) \leq \frac{1}{2}$ et, par symétrie ($X \mapsto -X$), $P(X \leq \mu-\sigma) \leq \frac{1}{2}$.
  En revenant à Q2 avec $t=|m-\mu|$ lorsque $m\ne\mu$, on obtient pour toute médiane $m$ la borne **$|m-\mu|\leq\sigma$**, avec égalité possible.
- **Exercice 2** : la multiplicativité et la non-constance imposent $\varphi(O) = 0$ et $\varphi(I) = 1$ ; l'image d'une matrice inversible est non nulle ; $\varphi(A) = 0$ ou non ne dépend que du rang de $A$ ; toute matrice nilpotente a une image nulle, et toute matrice non inversible est équivalente à une matrice nilpotente de même rang, donc **$\varphi(A) \neq 0$ si et seulement si $A$ est inversible**.
- **Méthodes à retenir pour l'oral** : pour une inégalité de probabilité unilatérale, appliquer Markov à un carré bien choisi $(X-\mu+a)^2$ puis optimiser en $a$ ; utiliser la symétrie $X \mapsto -X$ pour l'autre queue ; pour un morphisme multiplicatif, tester la relation sur $O$, $I$, les produits $AA^{-1}$, et utiliser l'équivalence des matrices de même rang avec un témoin nilpotent explicite.
