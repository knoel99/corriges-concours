# BEL BL — Mathématiques (oral, tronc commun) — 13 juin, planche 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b936046018ea6f308b06b21c97e2b634aa9f365c#diff-defdaff27f38c3b658efe81b6cf7cb8cd0d3d16253048d772f088c98f1c0fe37) |

## Présentation du sujet

Oral de mathématiques du concours d'entrée à l'ENS Paris, voie B/L, session 2024 — planche 1 du 13 juin 2024 (tronc commun). La planche propose **deux exercices indépendants** : 90 minutes de préparation, puis environ 30 minutes d'interrogation. Le candidat présente d'abord les deux exercices dans l'ordre de son choix et expose ses résultats sans intervention du jury (10 à 15 minutes recommandées — il est conseillé de ne pas recopier l'intégralité des calculs mais de se concentrer sur les points clés du raisonnement), puis le jury approfondit les questions de son choix, y compris éventuellement des questions non abordées pendant la préparation, et peut donner des indications.

**Exercice 1 (Q1 à Q4)** — probabilités : inégalité unilatérale de Bienaymé-Tchebychev (dite de Cantelli) et application à la médiane. Soit $X$ une variable aléatoire réelle d'espérance $\mu$ et de variance $\sigma^2 > 0$. Q1 établit une famille d'inégalités indexée par $a \geq 0$, Q2 en déduit l'inégalité de Cantelli par optimisation, Q3 en tire deux probabilités au plus $\frac{1}{2}$, Q4 montre que la distance entre toute médiane et la moyenne est au plus égale à un écart-type. Notions mobilisées : espérance, variance, inégalité de Markov, dérivation et minimisation d'une fonction d'une variable, médiane, symétrie $X \mapsto -X$. Exercice de raisonnement pur, sans calcul numérique.

**Exercice 2 (Q5 à Q10)** — algèbre : applications multiplicatives $\varphi : M_n(\mathbb{R}) \to \mathbb{R}$ non constantes telles que $\varphi(AB) = \varphi(A)\varphi(B)$, **sans hypothèse de linéarité** (c'est le point d'attention de l'énoncé). Q5–Q7 déterminent $\varphi(O)$ et $\varphi(I)$ et montrent que l'image de toute matrice inversible est non nulle ; Q8 montre que le caractère nul de $\varphi(A)$ ne dépend que du rang ; Q9–Q10 concluent que $\varphi$ s'annule exactement sur les matrices non inversibles.

Notions mobilisées : $O$, $I$, $GL_n(\mathbb{R})$, équivalence des matrices de même rang ($B = PAQ$), matrices nilpotentes et bloc de Jordan.

**Difficulté et gestion du temps** : 10 questions en 90 minutes de préparation, c'est confortable si l'on va droit au but ; les enchaînements Q1→Q2→Q3 et Q5→Q6→Q7→Q8→Q9→Q10 sont mécaniques une fois l'astuce de départ trouvée. À l'oral, présenter d'abord les résultats encadrés (inégalité de Cantelli, $|m-\mu| \leq \sigma$, $\varphi(A) \neq 0 \Leftrightarrow A$ inversible) et les arguments-clés (Markov appliqué à $(X-\mu+a)^2$ puis optimisation en $a$ ; équivalence de rang et témoin nilpotent), que le jury pourra demander de préciser. **Questions à ne pas laisser passer** : Q2 (l'optimisation en $a$), Q4 (la borne sur les médianes) et Q10 (la caractérisation des inversibles).

## Exercice 1 — Inégalité unilatérale de Bienaymé-Tchebychev et médiane

**Rappel de cours.** Pour une variable aléatoire réelle $X$ d'espérance $\mu = \mathbb{E}[X]$ et de variance $\sigma^2 = \mathbb{V}(X) = \mathbb{E}[(X-\mu)^2] > 0$ :

- pour tout $a \in \mathbb{R}$, $\mathbb{E}[(X-\mu+a)^2] = \sigma^2 + 2a\,\mathbb{E}[X-\mu] + a^2 = \sigma^2 + a^2$ (le terme croisé est nul) ;
- **inégalité de Markov** : si $Y \geq 0$ est une variable aléatoire d'espérance finie et $c > 0$, alors $c\,\mathbf{1}_{\{Y \geq c\}} \leq Y$, donc $P(Y \geq c) \leq \frac{\mathbb{E}[Y]}{c}$ ;
- une **médiane** de $X$ est un réel $m$ tel que $P(X \leq m) \geq \frac{1}{2}$ et $P(X \geq m) \geq \frac{1}{2}$ ;
- **symétrie** : $-X$ a pour espérance $-\mu$ et pour variance $\sigma^2$.

### Q1
> [!INDICATION]
> Appliquer l'inégalité de Markov à la variable positive $Y = (X-\mu+a)^2$ et au seuil $c = (t+a)^2$ : que vaut $Y$ sur l'événement $\{X-\mu \geq t\}$ ?

> [!INDICATION]
> Développer $\mathbb{E}[(X-\mu+a)^2]$ ; pourquoi le terme croisé en $a$ disparaît-il ?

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

> [!METHODE]
> Pour $Y \geq 0$ d'espérance finie et $c > 0$, l'inégalité de Markov donne $P(Y \geq c) \leq \mathbb{E}[Y]/c$.
>
> Avec $Y=(X-\mu+a)^2$ et $c=(t+a)^2$, l'événement $\{Y\geq c\}$ contient $\{X-\mu\geq t\}$, mais aussi $\{X-\mu\leq -t-2a\}$. L'inclusion suffit pour majorer la probabilité cherchée.

### Q2
> [!INDICATION]
> Q1 fournit une inégalité valable pour tout $a \geq 0$ : choisir $a$ qui minimise le membre de droite $f(a) = \frac{\sigma^2+a^2}{(t+a)^2}$.

> [!INDICATION]
> Dériver $f$, étudier le signe de $f'(a)$ et conclure sur le minimum. Attention : $a$ est restreint à $[0,+\infty[$, mais le point critique est intérieur.

#### Solution
L'inégalité de Q1 vaut pour tout $a \geq 0$ ; on choisit $a$ qui minimise $f(a) = \frac{\sigma^2+a^2}{(t+a)^2}$ sur $[0,+\infty[$. Sa dérivée vaut :

$$f'(a) = \frac{2a(t+a)^2 - 2(t+a)(\sigma^2+a^2)}{(t+a)^4}$$

$$f'(a) = \frac{2(at-\sigma^2)}{(t+a)^3}$$

Donc $f$ décroît sur $[0, \frac{\sigma^2}{t}]$ et croît sur $[\frac{\sigma^2}{t}, +\infty[$ : le minimum est atteint en $a^\star = \frac{\sigma^2}{t} > 0$, et le calcul (numérateur et dénominateur se factorisent par $1 + \frac{\sigma^2}{t^2}$) donne :

$$f(a^\star) = \frac{\sigma^2}{\sigma^2+t^2}$$

En prenant $a = a^\star$ dans Q1 :

$$\boxed{P(X-\mu \geq t) \leq \frac{\sigma^2}{\sigma^2+t^2}}$$

> [!METHODE]
> Pour optimiser un quotient du type $\frac{\sigma^2+a^2}{(t+a)^2}$, dériver plutôt que développer : le numérateur de $f'$ se simplifie en $2(at-\sigma^2)$.

> [!PIEGE]
> Ne pas oublier que $a \geq 0$ ; ici le minimum est atteint en $a^\star = \sigma^2/t > 0$, donc la contrainte est inactive. Ne pas diviser par $t+a$ sans précaution : on a $t+a > 0$ puisque $t > 0$ et $a \geq 0$.

### Q3
> [!INDICATION]
> Prendre $t = \sigma$ dans le résultat de Q2 ; quel événement obtient-on ?

> [!INDICATION]
> Pour l'autre inégalité, appliquer Q2 non pas à $X$ mais à $-X$ (même variance, espérance opposée), toujours avec $t = \sigma$.

#### Solution
On applique Q2 avec $t = \sigma > 0$, en remarquant que $\{X \geq \mu+\sigma\} = \{X-\mu \geq \sigma\}$ :

$$P(X-\mu \geq \sigma) \leq \frac{\sigma^2}{\sigma^2+\sigma^2}$$

$$\boxed{P(X \geq \mu+\sigma) \leq \frac{1}{2}}$$

Pour la seconde inégalité, on applique Q2 à la variable $Y = -X$, dont l'espérance est $-\mu$ et la variance $\sigma^2$, avec $t = \sigma$ :

$$P(X \leq \mu-\sigma) = P\big(Y - (-\mu) \geq \sigma\big)$$

$$\boxed{P(X \leq \mu-\sigma) \leq \frac{1}{2}}$$

> [!METHODE]
> Astuce de symétrie : toute inégalité unilatérale « à droite » pour $X$ devient une inégalité « à gauche » pour $-X$, car $-X$ a même variance et espérance opposée.

### Q4
> [!INDICATION]
> Distinguer selon le signe de $m-\mu$. Si $m > \mu$, remarquer l'égalité d'événements $\{X \geq m\} = \{X-\mu \geq m-\mu\}$, utiliser la définition de la médiane, puis appliquer Q2 avec $t = m-\mu$.

> [!INDICATION]
> Si $m < \mu$, se ramener au cas précédent en remplaçant $X$ par $-X$ : vérifier que $-m$ est une médiane de $-X$. Ne pas oublier le cas $m = \mu$, où Q2 ne s'applique pas directement.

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

> [!PIEGE]
> Q2 exige $t > 0$ : si $m = \mu$, conclure directement sans appliquer Q2. Pour le cas $m < \mu$, c'est l'autre inégalité de la définition de la médiane, $P(X \leq m) \geq \frac{1}{2}$, qui sert (via $-X$).

#### Compléments de cours — Exercice 1 (probabilités)

**Inégalité de Cantelli (Bienaymé-Tchebychev unilatérale).** Pour $t > 0$ :

$$P(X-\mu \geq t) \leq \frac{\sigma^2}{\sigma^2+t^2}$$

et, par symétrie, $P(X-\mu \leq -t) \leq \frac{\sigma^2}{\sigma^2+t^2}$. L'inégalité bilatérale de Bienaymé-Tchebychev, $P(|X-\mu| \geq t) \leq \frac{\sigma^2}{t^2}$, est moins fine ici : elle ne donne $\frac{1}{2}$ que pour $t = \sqrt{2}\,\sigma$, tandis que la version unilatérale donne $\frac{1}{2}$ dès $t = \sigma$ (Q3).

**Médiane et espérance.** Q4 montre que toute médiane $m$ de $X$ vérifie $|m-\mu| \leq \sigma$. L'égalité est possible.

Si $X$ est uniforme sur $\{-1,1\}$, alors $\mu=0$ et $\sigma=1$. La valeur $1$ est une médiane qui atteint la borne.

La réciproque est fausse. Si $X$ est uniforme sur $\{-1,0,1\}$, alors $\mu=0$ et $\sigma=\sqrt{2/3}$.
Bien que $\frac12<\sigma$, le réel $\frac12$ n'est pas une médiane puisque $P(X\geq \frac12)=\frac13$.

## Exercice 2 — Application multiplicative $\varphi : M_n(\mathbb{R}) \to \mathbb{R}$

**Rappel de cours.** $O$ désigne la matrice nulle et $I$ la matrice identité de $M_n(\mathbb{R})$.

Une matrice $A$ est **inversible** s'il existe $A^{-1}$ telle que $AA^{-1} = A^{-1}A = I$ ; l'ensemble des matrices inversibles est le groupe $GL_n(\mathbb{R})$.

- **Équivalence et rang** : deux matrices $A$ et $B$ ont même rang si et seulement s'il existe $P, Q \in GL_n(\mathbb{R})$ telles que $B = PAQ$. Le rang caractérise donc les classes d'équivalence.
- **Matrices nilpotentes** : $N$ est nilpotente s'il existe $m \geq 1$ tel que $N^m = O$. Le bloc de Jordan $J_k(0)$ (des 1 sur la première sous-diagonale, des 0 ailleurs) vérifie $J_k(0)^k = O$ et $\operatorname{rg} J_k(0) = k-1$, comme on le vérifie en Q10.
- L'hypothèse cruciale de l'énoncé est que $\varphi$ n'est **pas** supposée linéaire : seuls les produits matriciels seront utilisés.

### Q5 — Exercice 2.(1a) : déterminer $\varphi(O)$
> [!INDICATION]
> Écrire $O = O \cdot O$ et appliquer $\varphi$ des deux côtés : quelles valeurs un réel $x$ vérifiant $x = x^2$ peut-il prendre ?

> [!INDICATION]
> L'une des deux valeurs rendrait $\varphi$ constante : utiliser $A \cdot O = O$ pour une matrice $A$ quelconque, et l'hypothèse « $\varphi$ non constante ».

#### Solution
Comme $O = O \cdot O$, la multiplicativité donne $\varphi(O) = \varphi(O)^2$, donc $\varphi(O) \in \{0,1\}$.

Si $\varphi(O) = 1$, alors pour toute matrice $A$, l'égalité $A \cdot O = O$ et la multiplicativité donnent $\varphi(A)\varphi(O) = \varphi(AO) = \varphi(O)$, donc $\varphi(A) = 1$ : $\varphi$ serait constante, ce qui est exclu. Ainsi :

$$\boxed{\varphi(O) = 0}$$

### Q6 — Exercice 2.(1b) : déterminer $\varphi(I)$
> [!INDICATION]
> Même démarche avec $I = I \cdot I$ : quelles valeurs peut prendre $\varphi(I)$ ?

> [!INDICATION]
> Exclure la valeur qui rendrait $\varphi$ constante, en utilisant $A \cdot I = A$ pour tout $A$.

#### Solution
Comme $I = I \cdot I$, on a $\varphi(I) = \varphi(I)^2$, donc $\varphi(I) \in \{0,1\}$.

Si $\varphi(I) = 0$, alors pour toute matrice $A$, $A \cdot I = A$ donne $\varphi(A) = \varphi(AI) = \varphi(A)\varphi(I) = 0$ : $\varphi$ serait constante nulle, ce qui est exclu. Ainsi :

$$\boxed{\varphi(I) = 1}$$

> [!METHODE]
> Pour un morphisme multiplicatif, tester d'abord la relation sur les matrices remarquables $O$ et $I$ : les équations $x = x^2$ ne laissent que 0 et 1, et l'hypothèse de non-constance écarte la mauvaise valeur.

### Q7 — Exercice 2.(2) : image d'une matrice inversible
> [!INDICATION]
> Si $A$ est inversible d'inverse $A^{-1}$, écrire $A A^{-1} = I$, appliquer $\varphi$, et utiliser Q6.

#### Solution
Si $A$ est inversible d'inverse $A^{-1}$, alors $A A^{-1} = I$. La multiplicativité donne :

$$\varphi(A)\varphi(A^{-1}) = \varphi(AA^{-1})$$

$$\varphi(A)\varphi(A^{-1}) = \varphi(I) = 1$$

Un produit de deux réels vaut 1, donc aucun des deux facteurs n'est nul ; en particulier :

$$\boxed{\varphi(A) \neq 0}$$

### Q8 — Exercice 2.(3a) : le rang décide du caractère nul de $\varphi(A)$
> [!INDICATION]
> Deux matrices de même rang sont équivalentes (cours) : écrire $B = PAQ$ avec $P, Q$ inversibles.

> [!INDICATION]
> Appliquer $\varphi$ aux deux membres de $B = PAQ$, puis utiliser Q7 pour affirmer que $\varphi(P)$ et $\varphi(Q)$ sont non nuls.

#### Solution
Soient $A$ et $B$ de même rang. D'après le théorème de classification des matrices par équivalence, il existe $P, Q \in GL_n(\mathbb{R})$ telles que $B = P A Q$. La multiplicativité, appliquée deux fois, donne :

$$\varphi(B) = \varphi(P)\,\varphi(A)\,\varphi(Q)$$

D'après Q7, $\varphi(P) \neq 0$ et $\varphi(Q) \neq 0$, donc $\varphi(P)\varphi(Q) \neq 0$, et par conséquent :

$$\boxed{\varphi(A) = 0 \iff \varphi(B) = 0}$$

> [!METHODE]
> Conséquence : pour un morphisme multiplicatif, le caractère nul de $\varphi(A)$ est un invariant de rang. Il suffit donc d'étudier une matrice par classe de rang.

### Q9 — Exercice 2.(3b) : image d'une matrice nilpotente
> [!INDICATION]
> Appliquer $\varphi$ à l'égalité $A^m = O$ : que vaut $\varphi(A^m)$ en fonction de $\varphi(A)$ ? Que vaut $\varphi(O)$ (Q5) ?

#### Solution
Supposons $A^m=O$ avec $m\in\mathbb{N}$. Comme $A^0=I\neq O$, on a $m\geq 1$. La multiplicativité donne, par récurrence,

$$\varphi(A)^m = \varphi(A^m)$$

$$\varphi(A)^m = \varphi(O) = 0$$

Un réel dont la puissance $m$-ième est nulle est nul, donc :

$$\boxed{\varphi(A) = 0}$$

### Q10 — Exercice 2.(3c) : $\varphi(A) \neq 0$ entraîne $A$ inversible
> [!INDICATION]
> Raisonnement par contraposée : supposons $A$ non inversible, de rang $r \leq n-1$, et montrons que $\varphi(A) = 0$.

> [!INDICATION]
> Construire une matrice nilpotente $N$ de même rang $r$ que $A$ : essayer de décaler les $r$ premiers vecteurs de la base canonique d'un rang et d'annuler les autres. Conclure avec Q8 (même rang) puis Q9 (nilpotente).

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

> [!PIEGE]
> Pour $r>0$, une matrice idempotente $P$ de rang $r$ ne convient pas. L'égalité $P^2=P$ entraîne que toutes ses puissances d'exposant positif valent $P\neq O$. Au rang zéro, la matrice nulle est à la fois idempotente et nilpotente.

#### Compléments de cours — Exercice 2 (algèbre)

**Morphismes multiplicatifs de matrices.** La multiplicativité et la non-constance suffisent à déterminer où $\varphi$ s'annule. On a $\varphi(O) = 0$, $\varphi(I) = 1$, $\varphi(A) \neq 0$ pour $A \in GL_n(\mathbb{R})$, et $\varphi(A) = 0$ pour toute matrice non inversible (car équivalente à un nilpotent de même rang).

Par exemple, l'application qui vaut $1$ sur les matrices inversibles et $0$ ailleurs est non constante et multiplicative. En effet, un produit de deux matrices carrées est inversible si et seulement si ses deux facteurs le sont.

**Équivalence et rang.** $A$ et $B$ sont équivalentes (même rang) si et seulement si $B = PAQ$ avec $P, Q \in GL_n(\mathbb{R})$ ; le rang caractérise donc les classes d'équivalence. C'est ce qui permet de « transporter » la nullité de $\varphi$ d'une matrice à une autre de même rang (Q8).

**Nilpotence et bloc de Jordan.** $J_k(0)$ a pour rang $k-1$ et vérifie $J_k(0)^k = O$. Si $k<n$, on complète ce bloc par des zéros pour obtenir en Q10 une matrice de taille $n$ de même rang.

## Bilan

**Méthodes à retenir** :

- **Probabilités (Q1–Q4)** : appliquer l'inégalité de Markov à un carré bien choisi, $(X-\mu+a)^2$, avec le seuil $(t+a)^2$. L'inclusion de Q1 permet de majorer la probabilité unilatérale.
  Optimiser ensuite en $a$ (dériver le quotient, le signe de $f'$ se lit sur $at-\sigma^2$) pour obtenir l'inégalité de Cantelli $P(X-\mu \geq t) \leq \frac{\sigma^2}{\sigma^2+t^2}$.
  Utiliser $t = \sigma$ puis la symétrie $X \mapsto -X$ pour les deux queues.
  Pour la médiane, distinguer $m > \mu$ (Q2), $m < \mu$ (symétrie) et $m = \mu$ (immédiat). Résultat : $|m-\mu| \leq \sigma$.
- **Algèbre (Q5–Q10)** : pour un morphisme multiplicatif, tester la relation sur $O = O^2$ et $I = I^2$ (valeurs possibles 0 ou 1, la non-constance tranche) ; utiliser $AA^{-1} = I$ pour les inversibles ; utiliser l'équivalence des matrices de même rang ($B = PAQ$) pour transporter la nullité de $\varphi$.
  Conclure par contraposée avec un témoin nilpotent explicite (bloc de Jordan $J_{r+1}(0)$ complété par des zéros si nécessaire). Résultat : $\varphi(A) \neq 0 \iff A \in GL_n(\mathbb{R})$.

**Prérequis à revoir** : inégalité de Markov, espérance et variance (le terme croisé $2a\,\mathbb{E}[X-\mu]$ est nul), dérivation et tableau de variations d'une fonction d'une variable, médiane d'une variable aléatoire réelle ; produits et puissances de matrices, $GL_n(\mathbb{R})$, changements de bases et rang.

**Questions classiques transposables à d'autres sujets d'oral** : l'inégalité de Cantelli et ses variantes (Q1–Q3, très fréquentes en oral de probabilités) ; la borne sur la distance entre médiane et moyenne (Q4) ; les valeurs en $O$ et $I$ d'un morphisme multiplicatif (Q5–Q6) ; l'invariance par le rang (Q8) ; la caractérisation des inversibles par un morphisme multiplicatif (Q10).
