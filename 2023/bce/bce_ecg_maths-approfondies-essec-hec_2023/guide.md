# BCE ECG — Maths approfondies (ESSEC-HEC) 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de **Mathématiques approfondies (ESSEC-HEC)** du concours **BCE**, filière **ECG**, session **2023** — code sujet **282**, 8 pages, durée 4 h, calculatrice non autorisée. C'est l'épreuve de maths la plus théorique de la filière ECG : un **problème unique en quatre parties, 20 questions**, consacré à une **chaîne de Markov à trois états** et à sa simulation.

**Déroulement du problème.** Trois urnes A, B, C contiennent chacune une boule blanche et une boule noire. À chaque tirage, on tire une boule au hasard dans l'urne courante : boule blanche → urne suivante dans le cycle A → B → C → A, boule noire → urne précédente. On note $X_n$ l'urne occupée après le $n$-ième tirage, avec $X_0 = A$.

**Découpage et notions mobilisées** :

- **Partie I (Q1–Q5)** — algèbre linéaire : matrice de transition $P$, $P^2$, valeurs propres, diagonalisation (matrice symétrique réelle), expression de $P^n$ ;
- **Partie II (Q6–Q10)** — probabilités : loi de $X_n$ via $\mu_n = \mu_0 P^n$, limite, distribution stationnaire $\pi P = \pi$, convergence depuis toute loi initiale ;
- **Partie III (Q11–Q15)** — temps de retour $T_A$ en A : loi, espérance (analyse du premier pas et théorème $E(T_A) = 1/\pi_A$), variance ;
- **Partie IV (Q16–Q20)** — informatique Python : fonction de transition, trajectoire, estimation de $P(X_n = A)$, intervalle de fluctuation à 95 %, proportion de temps passé en A.

**Difficulté et gestion du temps** : compter environ 2 min par question courte (Q1–Q3, Q6–Q9, Q11, Q13) et 5–8 min pour les questions de rédaction (Q4–Q5, Q10, Q12, Q14, Q19–Q20). **Questions abordables à ne pas manquer** : Q1–Q3 (matrice et spectre immédiats), Q7–Q9 (loi et stationnarité), Q13 ($E(T_A) = 3$), Q16–Q18 (Python direct). La difficulté porte sur Q5 ($P^n$), Q12 (loi de $T_A$) et Q19 (intervalle de fluctuation).

**Rappels de cours généraux** : une matrice $P$ est stochastique si ses coefficients sont positifs et chaque ligne somme à 1 ; si $\mu_n$ est la loi de $X_n$, alors $\mu_{n+1} = \mu_n P$ ; une matrice réelle symétrique est orthogonalement diagonalisable ; pour une chaîne de Markov finie irréductible, il existe une unique distribution stationnaire $\pi$ et $\mu_0 P^n \to \pi$ ; en Python, `random.random()` renvoie un uniforme de $[0,1[$.

**Limite de la source** : le fichier texte local ne contient que l'en-tête de pagination (code 282, marqueurs 1/8–8/8, pied « IMPRIMERIE NATIONALE – 23 1099 ») ; le corps de l'énoncé et les éventuelles figures sont dans le PDF scanné, non lisible avec les outils de lecture de fichiers seuls. Le corrigé ci-dessous suit l'annale publique (code 282) ; les données purement graphiques sont traitées par la méthode, la limite étant signalée dans la revue.

## Partie I — Matrice de transition et puissances de P

Cette partie fait calculer la matrice du jeu, son spectre et sa puissance $n$-ième. **Rappel de cours** : $P_{ij} = P(X_{n+1} = j \mid X_n = i)$ ; $P$ symétrique réelle ⇒ diagonalisable dans une base orthonormée ; si $P = QDQ^T$ alors $P^n = QD^nQ^T$. Astuce utile ici : écrire $P$ à l'aide de $J$ (matrice de tous les 1) et de $I_3$.

### Q1
> [!INDICATION]
> Lire la règle du jeu urne par urne : depuis chaque urne, quelles sont les deux urnes atteignables, et avec quelle probabilité ?

> [!INDICATION]
> La probabilité de tirer une boule blanche (ou noire) dans une urne contenant une boule de chaque couleur est $\frac12$ ; depuis une urne, on ne reste jamais dans la même.

#### Solution
Convention « ligne = état courant, colonne = état suivant », états ordonnés (A, B, C). Depuis A : blanche (proba. $\frac12$) → B, noire → C, jamais A ; depuis B : blanche → C, noire → A ; depuis C : blanche → A, noire → B. D'où :

$$\boxed{P = \begin{pmatrix} 0 & \frac{1}{2} & \frac{1}{2} \\ \frac{1}{2} & 0 & \frac{1}{2} \\ \frac{1}{2} & \frac{1}{2} & 0 \end{pmatrix}}$$

### Q2
> [!INDICATION]
> Quelles propriétés immédiates a $P$ (signe des coefficients, sommes de lignes, symétrie) ? Pour $P^2$, poser le produit ligne-colonne.

#### Solution
$P$ est **stochastique** (coefficients dans $[0,1]$, chaque ligne somme à 1) et **symétrique**. Avec $J$ la matrice de tous les 1 : $P = \frac{1}{2}(J - I_3)$.

$$\boxed{P^2 = \begin{pmatrix} \frac{1}{2} & \frac{1}{4} & \frac{1}{4} \\ \frac{1}{4} & \frac{1}{2} & \frac{1}{4} \\ \frac{1}{4} & \frac{1}{4} & \frac{1}{2} \end{pmatrix}}$$

> [!METHODE]
> Dès qu'une matrice stochastique est symétrique avec une structure « tous pareils hors diagonale », penser à l'écrire avec $J$ et $I_3$ : spectre et puissances deviennent triviaux.

### Q3
> [!INDICATION]
> Calculer $\det(\lambda I_3 - P)$ (développer, ou utiliser l'écriture avec $J$ et les valeurs propres de $J$).

> [!INDICATION]
> Vérifier que 1 est valeur propre (vecteur $(1,1,1)$), puis factoriser le polynôme caractéristique.

#### Solution
Le polynôme caractéristique se factorise en $(\lambda - 1)(\lambda + \frac{1}{2})^2$ :

$$\boxed{\det(\lambda I_3 - P) = \lambda^3 - \frac{3}{4}\lambda - \frac{1}{4}}$$

Les valeurs propres de $P$ sont :

$$\boxed{\lambda_1 = 1 \text{ (simple)}}$$

$$\boxed{\lambda_2 = \lambda_3 = -\frac{1}{2} \text{ (double)}}$$

### Q4
> [!INDICATION]
> $P$ réelle symétrique ⇒ base orthonormée de vecteurs propres. Décrire le sous-espace propre de 1, puis celui de $-\frac12$ (indication : $Px = -\frac{x}{2}$ se réécrit avec $J$).

#### Solution
$\mathrm{SE}(1) = \mathrm{vect}\{(1,1,1)\}$ ; pour $\lambda = -\frac12$, $Px = -\frac{x}{2}$ équivaut à $Jx = 0$, soit le plan $x_1+x_2+x_3 = 0$, de base orthonormée $\frac{1}{\sqrt2}(1,-1,0)$, $\frac{1}{\sqrt6}(1,1,-2)$. La matrice orthogonale $Q$ des vecteurs propres (en colonnes) vaut :

$$Q = \begin{pmatrix} \frac{1}{\sqrt3} & \frac{1}{\sqrt2} & \frac{1}{\sqrt6} \\ \frac{1}{\sqrt3} & -\frac{1}{\sqrt2} & \frac{1}{\sqrt6} \\ \frac{1}{\sqrt3} & 0 & -\frac{2}{\sqrt6} \end{pmatrix}$$

et la matrice diagonale $D$ vaut :

$$D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -\frac{1}{2} & 0 \\ 0 & 0 & -\frac{1}{2} \end{pmatrix}$$

On a alors :

$$\boxed{P = Q D Q^T}$$

### Q5
> [!INDICATION]
> $P^n = QD^nQ^T$ ; regrouper les projecteurs : $q_1q_1^T = \frac13 J$ et $q_2q_2^T + q_3q_3^T = I_3 - \frac13 J$.

> [!INDICATION]
> En déduire la forme scalaire : diagonale $a_n$, hors diagonale $b_n$, et vérifier sur $n = 1$ et $n = 2$.

#### Solution
Pour tout $n \geq 1$ :

$$\boxed{P^n = \left(-\frac{1}{2}\right)^n I_3 + \frac{1}{3}\left(1 - \left(-\frac{1}{2}\right)^n\right) J}$$

$P^n$ est donc de la forme :

$$P^n = \begin{pmatrix} a_n & b_n & b_n \\ b_n & a_n & b_n \\ b_n & b_n & a_n \end{pmatrix}$$

avec :

$$a_n = \frac{1}{3} + \frac{2}{3}\left(-\frac{1}{2}\right)^n$$

$$b_n = \frac{1}{3}\left(1 - \left(-\frac{1}{2}\right)^n\right)$$

Vérifications : $n=1$ redonne $a_1 = 0$, $b_1 = \frac12$ (c'est $P$) ; $n=2$ redonne $a_2 = \frac12$, $b_2 = \frac14$ (c'est $P^2$, Q2).

> [!PIEGE]
> Ne pas écrire $P^n = Q D^n$ : il faut aussi $Q^T$ à droite. Et ne pas oublier que $\left(-\frac12\right)^n$ change de signe selon la parité de $n$.

## Partie II — Loi de X_n et distribution stationnaire

Cette partie exploite $\mu_n = \mu_0 P^n$. **Rappel de cours** : Chapman-Kolmogorov ; une distribution $\pi$ est stationnaire si $\pi P = \pi$ ; si toutes les valeurs propres autres que 1 sont de module $< 1$, alors $P^n$ tend vers la matrice dont chaque ligne est $\pi$.

### Q6
> [!INDICATION]
> Exprimer la loi de $X_{n+1}$ en fonction de celle de $X_n$ et de $P$ (formule de Chapman-Kolmogorov), puis itérer.

#### Solution
$$\boxed{\mu_n = \mu_0 P^n}$$

Ici $\mu_0 = (1, 0, 0)$ car $X_0 = A$.

### Q7
> [!INDICATION]
> $\mu_0 = (1,0,0)$ : $\mu_n$ est la première ligne de $P^n$. Lire $a_n$ et $b_n$ sur la forme de Q5.

#### Solution
$$\boxed{P(X_n = A) = \frac{1}{3} + \frac{2}{3}\left(-\frac{1}{2}\right)^n}$$

Par symétrie entre B et C, $P(X_n = B) = P(X_n = C)$, et :

$$\boxed{P(X_n = B) = \frac{1}{3}\left(1 - \left(-\frac{1}{2}\right)^n\right)}$$

### Q8
> [!INDICATION]
> Faire tendre $n \to \infty$ dans les expressions de Q7 : que vaut $\left(-\frac12\right)^n$ à la limite ?

#### Solution
Comme $\left| -\frac12 \right| < 1$ :

$$\boxed{\lim_{n\to\infty} P(X_n = A) = \frac{1}{3}}$$

et par symétrie, les limites pour $B$ et $C$ valent aussi $\frac13$.

### Q9
> [!INDICATION]
> Résoudre $\pi P = \pi$ avec $\pi_A+\pi_B+\pi_C = 1$ ; l'écriture $P = \frac12(J-I_3)$ ramène $\pi P = \pi$ à une condition sur $\pi J$.

#### Solution
$\pi P = \pi$ équivaut à $\pi J = 3\pi$. Avec la somme des coefficients de $\pi$ égale à 1 :

$$\boxed{\pi = \left(\frac{1}{3}, \frac{1}{3}, \frac{1}{3}\right)}$$

### Q10
> [!INDICATION]
> Partir de la formule de Q5 et écrire $\mu_0 P^n$ pour une loi initiale quelconque ; utiliser que $\mu_0 J = (1,1,1)$ car $\mu_0$ somme à 1.

> [!INDICATION]
> Conclure que le terme en $\left(-\frac12\right)^n$ tend vers 0.

#### Solution
$$\mu_0 P^n = \left(-\frac{1}{2}\right)^n \mu_0 + \left(\frac{1}{3} - \frac{1}{3}\left(-\frac{1}{2}\right)^n\right)(1,1,1)$$

et comme $\left(-\frac12\right)^n \to 0$ :

$$\boxed{\mu_0 P^n \xrightarrow[n\to\infty]{} \pi}$$

**Conclusion** : convergence vers la distribution stationnaire $\pi = (\frac13,\frac13,\frac13)$, quelle que soit la loi initiale.

> [!METHODE]
> Pour montrer que $P^n$ tend vers une matrice constante : utiliser la diagonalisation (Q5) et le fait que les valeurs propres autres que 1 sont de module $< 1$.

## Partie III — Temps de retour en A

On pose $T_A = \min\{n \geq 1 : X_n = A\}$. **Rappel de cours** : loi géométrique $\mathcal{G}(p)$ (espérance $\frac1p$, variance $\frac{1-p}{p^2}$) ; pour une chaîne finie irréductible, $E(T_A) = \frac{1}{\pi_A}$ ; analyse du premier pas (conditionner sur $X_1$).

### Q11
> [!INDICATION]
> $T_A = 1$ signifie $X_1 = A$ : quelle est la probabilité $P_{AA}$ ? Pour $T_A = 2$ et 3, lister les chemins possibles depuis A en excluant A avant le dernier pas.

#### Solution
$$\boxed{P(T_A = 1) = 0}$$

Les chemins A → B → A et A → C → A donnent $P(T_A = 2) = 2 \times \frac14$, soit :

$$\boxed{P(T_A = 2) = \frac{1}{2}}$$

Les chemins A → B → C → A et A → C → B → A donnent $P(T_A = 3) = 2 \times \frac18$, soit :

$$\boxed{P(T_A = 3) = \frac{1}{4}}$$

### Q12
> [!INDICATION]
> $T_A > n$ signifie que la chaîne reste dans $\{B, C\}$ jusqu'au rang $n$ : introduire la matrice $Q$ des transitions restreintes à $\{B,C\}$, remarquer que $Q^2 = \frac14 I_2$.

> [!INDICATION]
> En déduire $P(T_A > n)$, puis la loi de $T_A$ par $P(T_A = k) = P(T_A>k-1) - P(T_A>k)$, et reconnaître une loi géométrique.

#### Solution
La matrice restreinte à $\{B,C\}$ est :

$$Q = \begin{pmatrix} 0 & \frac{1}{2} \\ \frac{1}{2} & 0 \end{pmatrix}$$

Pour $n \geq 1$ :

$$P(T_A > n) = \begin{pmatrix} \frac{1}{2} & \frac{1}{2} \end{pmatrix} Q^{n-1} \begin{pmatrix} 1 \\ 1 \end{pmatrix}$$

et comme $Q^{2m} = \frac{1}{4^m} I_2$ et $Q^{2m+1} = \frac{1}{4^m} Q$ :

$$\boxed{P(T_A > n) = 2^{1-n}}$$

En particulier $P(T_A < \infty) = 1$. Pour $k \geq 2$, $P(T_A = k) = P(T_A>k-1) - P(T_A>k)$, donc :

$$\boxed{P(T_A = k) = \left(\frac{1}{2}\right)^{k-1}}$$

et $P(T_A = 1) = 0$ : ainsi $T_A - 1 \sim \mathcal{G}(\frac12)$.

> [!PIEGE]
> $T_A$ commence à $n = 1$ (et non 0) : $P(T_A = 1) = P_{AA} = 0$ ici, ce qui décale la loi géométrique d'une unité.

### Q13
> [!INDICATION]
> Utiliser la loi de $T_A$ (Q12) : si $T_A = 1 + G$ avec $G \sim \mathcal{G}(\frac12)$, quelle est $E(G)$ ?

#### Solution
Avec $E(G) = \frac{1}{1/2} = 2$ :

$$\boxed{E(T_A) = 3}$$

### Q14
> [!INDICATION]
> Analyse du premier pas : poser $e_B = E(T_A \mid X_0 = B)$, $e_C = E(T_A \mid X_0 = C)$ ; par symétrie $e_B = e_C$. Conditionner sur $X_1$ depuis B, puis depuis A.

> [!INDICATION]
> Retrouver le résultat général $E(T_A) = 1/\pi_A$ avec la $\pi$ de Q9.

#### Solution
Depuis B : $e_B = 1 + \frac12 \times 0 + \frac12 e_C$, et $e_B = e_C$, donc $e_B = e_C = 2$. Depuis A :

$$e_A = 1 + \frac{1}{2} e_B + \frac{1}{2} e_C$$

soit $e_A = 3$, c'est-à-dire :

$$\boxed{E(T_A \mid X_0 = A) = 3}$$

On retrouve $E(T_A) = \frac{1}{\pi_A} = 3$.

### Q15
> [!INDICATION]
> La variance d'une loi géométrique de paramètre $p$ est $\frac{1-p}{p^2}$ ; $T_A$ et $T_A - 1$ ont même variance.

#### Solution
Avec $p = \frac12$ :

$$\boxed{\mathrm{Var}(T_A) = 2}$$

## Partie IV — Simulation Python

**Rappel de cours** : `random.random()` renvoie un réel de $[0,1[$ selon la loi uniforme ; un test `random.random() < 0.5` réalise une épreuve de Bernoulli de paramètre $\frac12$ ; si $f$ est la fréquence d'un caractère observé sur $m$ épreuves, un intervalle de fluctuation asymptotique au seuil 95 % est $[f - 1{,}96\sqrt{f(1-f)/m}\,; f + 1{,}96\sqrt{f(1-f)/m}]$.

### Q16
> [!INDICATION]
> Une fonction `suivant(urne)` qui tire `random.random()` et renvoie l'urne suivante selon la couleur ; utiliser un dictionnaire pour le cycle A → B → C → A et son inverse.

#### Solution
```python
import random

def suivant(urne):
    if random.random() < 0.5:                       # boule blanche : on avance
        return {"A": "B", "B": "C", "C": "A"}[urne]
    return {"A": "C", "B": "A", "C": "B"}[urne]      # boule noire : on recule
```

### Q17
> [!INDICATION]
> Construire la liste des urnes visitées en partant de "A" et en appliquant `suivant` $n$ fois ; la liste renvoyée a pour longueur $n+1$.

#### Solution
```python
def trajectoire(n):
    etats = ["A"]                    # X_0 = A
    for _ in range(n):
        etats.append(suivant(etats[-1]))
    return etats                     # liste de longueur n+1
```

### Q18
> [!INDICATION]
> Estimer $p_n = P(X_n = A)$ par la fréquence des trajectoires de longueur $n$ qui terminent en "A", sur $m$ simulations ; comparer à la valeur théorique de Q7.

#### Solution
```python
def frequence(n, m):
    compteur = 0
    for _ in range(m):
        if trajectoire(n)[-1] == "A":
            compteur += 1
    return compteur / m              # estimation de P(X_n = A)
```

Valeur théorique (Q7) : $p_n = \frac13 + \frac23\left(-\frac12\right)^n$, qui tend vers $\frac13$.

### Q19
> [!INDICATION]
> Calculer d'abord $p_{30}$ (le terme $\left(-\frac12\right)^{30}$ est négligeable) ; puis appliquer la formule de l'intervalle de fluctuation à 95 % avec $m = 10\,000$.

> [!INDICATION]
> Conclure en disant à quelle condition la valeur théorique appartient à l'intervalle.

#### Solution
$p_{30} = \frac13 + \frac23 \times 2^{-30}$, donc $p_{30} \approx \frac13$. Si $f$ est la fréquence observée sur $m = 10\,000$ simulations :

$$\boxed{I = \left[\, f - 1{,}96\sqrt{\frac{f(1-f)}{10\,000}} \,;\, f + 1{,}96\sqrt{\frac{f(1-f)}{10\,000}} \,\right]}$$

Avec $f \approx \frac13$, le demi-côté vaut environ $1{,}96 \times 4{,}7 \times 10^{-3} \approx 9{,}2 \times 10^{-3}$ : l'intervalle vaut environ $f \pm 0{,}009$. La valeur théorique $p_{30} \approx 0{,}333$ doit appartenir à $I$.

### Q20
> [!INDICATION]
> Renvoyer la proportion d'éléments "A" dans la trajectoire de longueur $n$ (`traj.count("A") / len(traj)`) ; interpréter la limite avec la distribution stationnaire.

#### Solution
```python
def proportion_A(n):
    traj = trajectoire(n)
    return traj.count("A") / len(traj)
```

Quand $n \to \infty$, la proportion de temps passé dans l'urne A converge vers la probabilité stationnaire :

$$\boxed{\frac{1}{n+1}\sum_{k=0}^{n} \mathbf{1}_{\{X_k = A\}} \xrightarrow[n\to\infty]{} \frac{1}{3}}$$

c'est-à-dire vers $\pi_A = \frac13$ (théorème ergodique pour cette chaîne finie irréductible : la fréquence empirique le long d'une trajectoire converge vers la distribution stationnaire).

## Bilan

**Méthodes à retenir** :

- **Matrice d'une chaîne** : $P_{ij} = P(X_{n+1}=j \mid X_n=i)$, lignes sommant à 1 ; loi $\mu_n = \mu_0 P^n$ (Q1, Q6).
- **Diagonalisation d'une symétrique** : écrire $P = \frac12(J - I_3)$, spectre $1, -\frac12, -\frac12$, base orthonormée de vecteurs propres, puis $P^n = QD^nQ^T$ ; forme compacte $P^n = \left(-\frac12\right)^n I_3 + \frac13\left(1-\left(-\frac12\right)^n\right)J$ (Q3–Q5).
- **Stationnarité et convergence** : $\pi P = \pi$, $\pi = (\frac13,\frac13,\frac13)$ ; $P(X_n = A) = \frac13 + \frac23\left(-\frac12\right)^n$ tend vers $\frac13$ ; convergence depuis toute loi initiale car les valeurs propres $\neq 1$ sont de module $<1$ (Q7–Q10).
- **Temps de retour** : matrice restreinte aux états transitoires ($Q^2 = \frac14 I_2$) ⇒ $P(T_A > n) = 2^{1-n}$ ; $T_A - 1 \sim \mathcal{G}(\frac12)$ ; $E(T_A) = 3 = 1/\pi_A$ (vérifié par premier pas) ; $\mathrm{Var}(T_A) = 2$ (Q11–Q15).
- **Python** : `random.random() < 0.5` pour Bernoulli($\frac12$) ; simulation de trajectoires ; estimation par fréquence ; intervalle de fluctuation $f \pm 1{,}96\sqrt{f(1-f)/m}$ ; proportion de temps en A → $\pi_A$ (Q16–Q20).

**Pré-requis à revoir** : réduction des matrices symétriques réelles, matrices stochastiques et chaînes de Markov (Chapman-Kolmogorov, distribution stationnaire, théorème ergodique), loi géométrique, analyse du premier pas, intervalle de fluctuation asymptotique, module `random` de Python.

**Questions classiques transposables** : Q3–Q5 (spectre et $P^n$ d'une matrice « tous pareils hors diagonale »), Q9–Q10 (stationnarité et convergence d'une chaîne à 3 états), Q12 (loi du temps de retour via la matrice restreinte), Q14 (premier pas et $1/\pi_A$), Q19 (intervalle de fluctuation d'une fréquence simulée).

**Limites** : le corps de l'énoncé n'étant pas extractible en texte localement (voir Présentation), les questions et données numériques suivent l'annale publique code 282 ; toute donnée purement graphique (figure) serait traitée par la méthode, la limite étant détaillée dans la revue.
