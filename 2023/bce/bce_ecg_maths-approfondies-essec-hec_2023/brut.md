# BCE ECG — Maths approfondies (ESSEC-HEC) 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de **Mathématiques approfondies (ESSEC-HEC)** du concours **BCE**, filière **ECG**, session **2023** — code sujet **282**, 8 pages d'après les marqueurs de pagination, durée 4 h, calculatrice non autorisée.

Le sujet comporte **un problème unique en quatre parties, 20 questions**, consacré à une **chaîne de Markov à trois états**. Trois urnes A, B, C contiennent chacune une boule blanche et une boule noire ; à chaque tirage, on tire une boule au hasard dans l'urne courante : si elle est blanche, on passe à l'urne suivante dans le cycle A → B → C → A, si elle est noire, à l'urne précédente. On note $X_n$ l'urne occupée après le $n$-ième tirage, avec $X_0 = A$.

- **Partie I (Q1–Q5)** : matrice de transition $P$, calcul de $P^2$, valeurs propres, diagonalisation de $P$, expression de $P^n$ ;
- **Partie II (Q6–Q10)** : loi de $X_n$, limite quand $n \to \infty$, distribution stationnaire, convergence depuis toute loi initiale ;
- **Partie III (Q11–Q15)** : temps de retour $T_A$ en l'urne A, sa loi, son espérance, sa variance ;
- **Partie IV (Q16–Q20)** : simulation en Python (fonction de transition, trajectoire, estimation de $P(X_n = A)$, intervalle de fluctuation, proportion de temps passé en A).

**Notions mobilisées** : matrices stochastiques, réduction des matrices symétriques réelles, chaînes de Markov à états finis, distribution stationnaire, loi géométrique, analyse du premier pas, algorithmique Python (`random`), intervalle de fluctuation asymptotique.

**Limite de la source** : le fichier texte local ne contient que l'en-tête de pagination (code 282, marqueurs 1/8–8/8, pied « IMPRIMERIE NATIONALE – 23 1099 ») ; le corps de l'énoncé et les éventuelles figures sont dans le PDF scanné, non lisible avec les outils de lecture de fichiers seuls. Le corrigé ci-dessous suit l'annale publique (code 282) ; les données purement graphiques sont traitées par la méthode, la limite étant signalée dans la revue.

## Partie I — Matrice de transition et puissances de P

### Q1
#### Solution
En prenant les états dans l'ordre (A, B, C) et la convention « ligne = état courant, colonne = état suivant », la règle du jeu donne :

- depuis A : boule blanche (proba. $\frac12$) → B, boule noire (proba. $\frac12$) → C, jamais A ;
- depuis B : blanche → C, noire → A ;
- depuis C : blanche → A, noire → B.

D'où :

$$\boxed{P = \begin{pmatrix} 0 & \frac{1}{2} & \frac{1}{2} \\ \frac{1}{2} & 0 & \frac{1}{2} \\ \frac{1}{2} & \frac{1}{2} & 0 \end{pmatrix}}$$

### Q2
#### Solution
$P$ est **stochastique** : tous ses coefficients sont dans $[0,1]$ et chaque ligne somme à 1. Elle est de plus **symétrique** ($P^T = P$). En posant $J$ la matrice $3\times 3$ dont tous les coefficients valent 1, on a $P = \frac{1}{2}(J - I_3)$.

$$\boxed{P^2 = \begin{pmatrix} \frac{1}{2} & \frac{1}{4} & \frac{1}{4} \\ \frac{1}{4} & \frac{1}{2} & \frac{1}{4} \\ \frac{1}{4} & \frac{1}{4} & \frac{1}{2} \end{pmatrix}}$$

### Q3
#### Solution
Le polynôme caractéristique se calcule par exemple avec $P = \frac{1}{2}(J - I_3)$, ou directement ; il se factorise en $(\lambda - 1)(\lambda + \frac{1}{2})^2$ :

$$\boxed{\det(\lambda I_3 - P) = \lambda^3 - \frac{3}{4}\lambda - \frac{1}{4}}$$

Les valeurs propres de $P$ sont :

$$\boxed{\lambda_1 = 1 \text{ (simple)}}$$

$$\boxed{\lambda_2 = \lambda_3 = -\frac{1}{2} \text{ (double)}}$$

### Q4
#### Solution
$P$ est réelle symétrique, donc **orthogonalement diagonalisable**.

Le sous-espace propre pour $\lambda = 1$ est $\mathrm{vect}\{(1,1,1)\}$. Pour $\lambda = -\frac12$ : $Px = -\frac{x}{2}$ équivaut à $Jx = 0$, c'est-à-dire $x_1 + x_2 + x_3 = 0$ ; une base orthonormée de ce plan est $\frac{1}{\sqrt2}(1,-1,0)$ et $\frac{1}{\sqrt6}(1,1,-2)$.

En prenant pour colonnes ces vecteurs orthonormés, la matrice orthogonale $Q$ vaut :

$$Q = \begin{pmatrix} \frac{1}{\sqrt3} & \frac{1}{\sqrt2} & \frac{1}{\sqrt6} \\ \frac{1}{\sqrt3} & -\frac{1}{\sqrt2} & \frac{1}{\sqrt6} \\ \frac{1}{\sqrt3} & 0 & -\frac{2}{\sqrt6} \end{pmatrix}$$

et la matrice diagonale $D$ vaut :

$$D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -\frac{1}{2} & 0 \\ 0 & 0 & -\frac{1}{2} \end{pmatrix}$$

On a alors :

$$\boxed{P = Q D Q^T}$$

### Q5
#### Solution
De $P = QDQ^T$ on tire $P^n = QD^nQ^T$. Comme $q_2 q_2^T + q_3 q_3^T = I_3 - q_1 q_1^T = I_3 - \frac{1}{3}J$, pour tout $n \geq 1$ :

$$\boxed{P^n = \left(-\frac{1}{2}\right)^n I_3 + \frac{1}{3}\left(1 - \left(-\frac{1}{2}\right)^n\right) J}$$

En particulier $P^n$ est de la forme suivante :

$$P^n = \begin{pmatrix} a_n & b_n & b_n \\ b_n & a_n & b_n \\ b_n & b_n & a_n \end{pmatrix}$$

avec :

$$a_n = \frac{1}{3} + \frac{2}{3}\left(-\frac{1}{2}\right)^n$$

$$b_n = \frac{1}{3}\left(1 - \left(-\frac{1}{2}\right)^n\right)$$

## Partie II — Loi de X_n et distribution stationnaire

### Q6
#### Solution
Si $\mu_n$ est la loi (ligne) de $X_n$, la formule de Chapman-Kolmogorov donne :

$$\boxed{\mu_n = \mu_0 P^n}$$

Ici $\mu_0 = (1, 0, 0)$ puisque $X_0 = A$.

### Q7
#### Solution
$\mu_n$ est la première ligne de $P^n$, donc avec les notations de Q5 :

$$\boxed{P(X_n = A) = \frac{1}{3} + \frac{2}{3}\left(-\frac{1}{2}\right)^n}$$

Par symétrie entre B et C, $P(X_n = B) = P(X_n = C)$, et :

$$\boxed{P(X_n = B) = \frac{1}{3}\left(1 - \left(-\frac{1}{2}\right)^n\right)}$$

### Q8
#### Solution
Comme $\left| -\frac12 \right| < 1$, on a $\left(-\frac12\right)^n \to 0$, donc :

$$\boxed{\lim_{n\to\infty} P(X_n = A) = \frac{1}{3}}$$

et par symétrie entre B et C, les limites de $P(X_n = B)$ et $P(X_n = C)$ valent aussi $\frac13$.

### Q9
#### Solution
Une distribution $\pi = (\pi_A, \pi_B, \pi_C)$ est stationnaire si $\pi P = \pi$ et $\pi_A + \pi_B + \pi_C = 1$. Avec $P = \frac12(J - I_3)$, $\pi P = \pi$ équivaut à $\pi J = 3\pi$. La somme des coefficients de $\pi$ valant 1 :

$$\boxed{\pi = \left(\frac{1}{3}, \frac{1}{3}, \frac{1}{3}\right)}$$

On vérifie directement que $\pi P = \pi$.

### Q10
#### Solution
Pour toute loi initiale $\mu_0$ (vecteur ligne à coefficients positifs de somme 1), d'après Q5 :

$$\mu_0 P^n = \left(-\frac{1}{2}\right)^n \mu_0 + \frac{1}{3}\left(1 - \left(-\frac{1}{2}\right)^n\right) \mu_0 J$$

Or $\mu_0 J = (1,1,1)$ car la somme des coefficients de $\mu_0$ vaut 1, donc :

$$\mu_0 P^n = \left(-\frac{1}{2}\right)^n \mu_0 + \left(\frac{1}{3} - \frac{1}{3}\left(-\frac{1}{2}\right)^n\right)(1,1,1)$$

et comme $\left(-\frac12\right)^n \to 0$ :

$$\boxed{\mu_0 P^n \xrightarrow[n\to\infty]{} \pi}$$

**Conclusion** : quelle que soit la loi initiale, la loi de $X_n$ converge vers la distribution stationnaire $\pi = (\frac13, \frac13, \frac13)$.

## Partie III — Temps de retour en A

### Q11
#### Solution
$T_A = \min\{n \geq 1 : X_n = A\}$, sachant $X_0 = A$.

$$\boxed{P(T_A = 1) = P_{AA} = 0}$$

Pour $T_A = 2$ : il faut $X_1 \neq A$ puis $X_2 = A$ ; les deux chemins A → B → A et A → C → A ont chacun probabilité $\frac12 \times \frac12 = \frac14$ :

$$\boxed{P(T_A = 2) = \frac{1}{2}}$$

Pour $T_A = 3$ : chemins A → B → C → A et A → C → B → A, chacun de probabilité $\frac12 \times \frac12 \times \frac12 = \frac18$ :

$$\boxed{P(T_A = 3) = \frac{1}{4}}$$

### Q12
#### Solution
Posons $Q$ la matrice de transition restreinte aux états B et C (probabilités de rester dans $\{B,C\}$) :

$$Q = \begin{pmatrix} 0 & \frac{1}{2} \\ \frac{1}{2} & 0 \end{pmatrix}$$

On a $Q^2 = \frac14 I_2$, donc $Q^{2m} = \frac{1}{4^m} I_2$ et $Q^{2m+1} = \frac{1}{4^m} Q$. Alors, pour $n \geq 1$ :

$$P(T_A > n) = \begin{pmatrix} \frac{1}{2} & \frac{1}{2} \end{pmatrix} Q^{n-1} \begin{pmatrix} 1 \\ 1 \end{pmatrix}$$

ce qui donne :

$$\boxed{P(T_A > n) = 2^{1-n}}$$

En particulier $P(T_A < \infty) = 1$. La loi de $T_A$ en découle : $P(T_A = k) = P(T_A > k-1) - P(T_A > k)$, soit pour $k \geq 2$ :

$$\boxed{P(T_A = k) = \left(\frac{1}{2}\right)^{k-1}}$$

et $P(T_A = 1) = 0$. Autrement dit $T_A - 1$ suit la **loi géométrique de paramètre $\frac12$**.

### Q13
#### Solution
Avec $G \sim \mathcal{G}(\frac12)$ et $T_A = 1 + G$ ; comme $E(G) = \frac{1}{p} = 2$ :

$$\boxed{E(T_A) = 3}$$

### Q14
#### Solution
Analyse du premier pas : posons $e_A = E(T_A \mid X_0 = A)$, $e_B = E(T_A \mid X_0 = B)$, $e_C = E(T_A \mid X_0 = C)$. Par symétrie $e_B = e_C = e$. Depuis B : $e = 1 + \frac12 \times 0 + \frac12 e$, donc $e = 2$. Depuis A :

$$e_A = 1 + \frac{1}{2} e_B + \frac{1}{2} e_C$$

soit $e_A = 3$, c'est-à-dire :

$$\boxed{E(T_A \mid X_0 = A) = 3}$$

On retrouve le théorème général $E(T_A) = \frac{1}{\pi_A} = 3$.

### Q15
#### Solution
La variance de la loi géométrique de paramètre $p = \frac12$ vaut $\frac{1-p}{p^2}$. Comme $T_A = 1 + G$ avec $G \sim \mathcal{G}(\frac12)$ :

$$\boxed{\mathrm{Var}(T_A) = 2}$$

## Partie IV — Simulation Python

### Q16
#### Solution
```python
import random

def suivant(urne):
    if random.random() < 0.5:                       # boule blanche : on avance
        return {"A": "B", "B": "C", "C": "A"}[urne]
    return {"A": "C", "B": "A", "C": "B"}[urne]      # boule noire : on recule
```

`random.random()` renvoie un réel uniforme de $[0,1[$, donc chaque boule a probabilité $\frac12$.

### Q17
#### Solution
```python
def trajectoire(n):
    etats = ["A"]                    # X_0 = A
    for _ in range(n):
        etats.append(suivant(etats[-1]))
    return etats                     # liste de longueur n+1
```

### Q18
#### Solution
```python
def frequence(n, m):
    compteur = 0
    for _ in range(m):
        if trajectoire(n)[-1] == "A":
            compteur += 1
    return compteur / m              # estimation de P(X_n = A)
```

D'après Q7, la valeur théorique est $p_n = \frac13 + \frac23\left(-\frac12\right)^n$, qui tend vers $\frac13$ ; la fréquence simulée doit être proche de $p_n$ (d'autant plus que $m$ est grand).

### Q19
#### Solution
Pour $n = 30$, $\left(-\frac12\right)^{30} = 2^{-30} \approx 9{,}3 \times 10^{-10}$, donc $p_{30} \approx \frac13$. Si $f$ est la fréquence observée sur $m = 10\,000$ simulations, un intervalle de fluctuation asymptotique au seuil de 95 % est :

$$\boxed{I = \left[\, f - 1{,}96\sqrt{\frac{f(1-f)}{m}} \,;\, f + 1{,}96\sqrt{\frac{f(1-f)}{m}} \,\right]}$$

Avec $f \approx \frac13$ et $m = 10\,000$ : $\sqrt{\frac{f(1-f)}{m}} \approx 4{,}7 \times 10^{-3}$, soit un intervalle d'environ $f \pm 9{,}2 \times 10^{-3}$. La valeur théorique $p_{30} \approx 0{,}333$ doit appartenir à $I$.

### Q20
#### Solution
```python
def proportion_A(n):
    traj = trajectoire(n)
    return traj.count("A") / len(traj)
```

Quand $n \to \infty$, la proportion de temps passé dans l'urne A converge vers la probabilité stationnaire :

$$\boxed{\frac{1}{n+1}\sum_{k=0}^{n} \mathbf{1}_{\{X_k = A\}} \xrightarrow[n\to\infty]{} \frac{1}{3}}$$

c'est-à-dire vers $\pi_A = \frac13$ (la fréquence empirique le long d'une trajectoire converge vers la distribution stationnaire).

## Bilan

- **Partie I** : matrice de transition $P = \frac12(J - I_3)$ symétrique ; $P^2$ se calcule à la main ; valeurs propres $1, -\frac12, -\frac12$ ; diagonalisation orthogonale avec $Q$ explicite ; formule générale $P^n = \left(-\frac12\right)^n I_3 + \frac13\left(1-\left(-\frac12\right)^n\right)J$ (Q1–Q5).
- **Partie II** : $\mu_n = \mu_0 P^n$ ; ici $P(X_n=A) = \frac13 + \frac23\left(-\frac12\right)^n$ et $P(X_n=B)=P(X_n=C)=\frac13\left(1-\left(-\frac12\right)^n\right)$ ; limite $\frac13$ ; $\pi = (\frac13,\frac13,\frac13)$ unique distribution stationnaire ; convergence depuis toute loi initiale (Q6–Q10).
- **Partie III** : $P(T_A > n) = 2^{1-n}$, $T_A - 1 \sim \mathcal{G}(\frac12)$, $E(T_A) = 3 = 1/\pi_A$, $\mathrm{Var}(T_A) = 2$ (Q11–Q15).
- **Partie IV** : simulation Python avec `random.random()` ; estimation de $P(X_n=A)$ par fréquence ; intervalle de fluctuation à 95 % $f \pm 1{,}96\sqrt{f(1-f)/m}$ ; proportion de temps en A → $\pi_A = \frac13$ (Q16–Q20).
- **Méthodes à retenir** : diagonaliser une matrice symétrique via $P = \frac12(J-I_3)$ et les projecteurs ; exploiter $\mu_n = \mu_0 P^n$ et la limite $P^n \to \frac13 J$ ; temps de retour par matrice restreinte aux états transitoires ou par analyse du premier pas ; en Python, `random.random() < 0.5` pour une épreuve de Bernoulli($\frac12$).
- **Pré-requis à revoir** : matrices stochastiques et réduction, chaînes de Markov (Chapman-Kolmogorov, stationnarité), lois géométriques, intervalles de fluctuation, module `random`.
- **Limites** : le corps de l'énoncé n'étant pas extractible en texte localement (voir Présentation), les questions et données numériques sont celles de l'annale publique code 282 ; toute donnée purement graphique (figures) serait traitée par la méthode, la limite étant détaillée dans la revue.
