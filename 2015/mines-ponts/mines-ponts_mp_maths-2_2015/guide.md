# Mines-Ponts MP — Maths 2 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Problème unique de **4 heures** (calculatrices interdites), en **quatre parties mutuellement indépendantes** et **20 questions** : une inégalité de **concentration** pour la norme opérationnelle d'une matrice aléatoire à coefficients mutuellement indépendants et « uniformément sous-gaussiens ».

**Découpage et notions mobilisées.**

- **Partie A — Norme d'opérateur (Q1–Q7)** : compacité de la sphère unité $S^{n-1}$, définition de $\|M\|_{op} = \max_{x\in S^{n-1}}\|Mx\|$, preuve que c'est une norme, cas des matrices symétriques (rayon spectral), spectre de la matrice $J_n$ des coefficients tous égaux à 1, encadrement $\max_{i,j}|M_{ij}| \leq \|M\|_{op} \leq \|M\|_F$ (norme de Frobenius) et condition de rang pour l'égalité, puis les matrices de $\Sigma_n$ (coefficients dans $[-1,1]$) qui atteignent la borne $n$.
- **Partie B — Sous-gaussiennes (Q8–Q14)** : probabilités discrètes. Inégalité $\operatorname{ch}(t) \leq e^{t^2/2}$, convexité de l'exponentielle, variables bornées centrées $\alpha$-sous-gaussiennes, stabilité par combinaison à coefficients de norme 1 et par indépendance, inégalité de Chernoff (Markov sur $e^{tX}$), lien espérance/queue $\sum_k P(X\geq k)$ via la partie entière, et inégalité d'Orlicz $E[e^{X^2/(4\alpha^2)}] \leq 5$ via la fonction $\zeta$.
- **Partie C — Recouvrements (Q15–Q18)** : recouvrement fini d'un compact par des boules de rayon $\varepsilon/2$ (Bolzano-Weierstrass), parties $\varepsilon$-séparées (packing), axiomes d'un « volume » $\mu$ avec $\mu(B_{a,r}) = r^n$, d'où $|\Lambda| \leq ((2+\varepsilon)/\varepsilon)^n$, puis un $1/2$-recouvrement de $S^{n-1}$ par au plus $5^n$ points.
- **Partie D — Matrice aléatoire (Q19–Q20)** : pour $x \in S^{n-1}$, les composantes de $y = M^{(n)}x$ sont $\alpha$-sous-gaussiennes et indépendantes, donc $E[e^{\gamma\|y\|^2}] \leq 5^n$ ; par le recouvrement de la sphère et une réunion bornée, $P(\|M^{(n)}\|_{op} \geq 2r\sqrt n) \leq 25^n e^{-\gamma r^2 n}$.

**Difficulté et gestion du temps.** Compter environ 50 minutes pour A, 70 pour B, 45 pour C et 35 pour D, en gardant 20 minutes de marge. Les questions rapides à ne pas manquer : Q1–Q2 (compacité et norme), Q4 (spectre de $J_n$), Q8–Q10 (sous-gaussiennes de base), Q12 (Chernoff), Q15 (recouvrement), Q18 ($5^n$). Les questions de synthèse sont Q6 (condition de rang), Q14 (Orlicz) et Q20 (concentration finale).

**Limite de la source** : extraction texte du sujet avec signes OCR dégradés ($\geq$ lu « Ê », $\leq$ lu « É », exposants perdus) ; les lectures retenues sont signalées dans la revue. Aucune figure dans le sujet.

## Partie A — Norme d'opérateur d'une matrice

Cette partie installe l'objet central du problème : la norme d'opérateur, définie comme un maximum sur la sphère unité. **Rappel de cours** : dans $\mathbb{R}^n$ de dimension finie, un ensemble est compact ssi il est fermé et borné (Heine) ; une fonction continue réelle sur un compact y atteint ses bornes ; une application linéaire de $\mathbb{R}^n$ est continue. Une matrice symétrique réelle est diagonalisable dans une base orthonormée, et une matrice orthogonale conserve la norme euclidienne.

### Q1
> [!INDICATION]
> Quelles sont les deux propriétés caractérisant les compacts de $\mathbb{R}^n$ en dimension finie ? La sphère est-elle fermée, bornée ?

> [!INDICATION]
> Pour faire exister le max, quelle continuité faut-il invoquer, et sur quel théorème s'appuie-t-on (fonction continue sur un compact) ?

#### Solution
La sphère $S^{n-1} = \{x \in \mathbb{R}^n : \|x\| = 1\}$ est l'image réciproque du fermé $\{1\}$ par l'application continue $x \mapsto \|x\|$ : elle est **fermée** ; elle est **bornée** puisque la norme y vaut 1. Par le théorème de Heine, **$S^{n-1}$ est un compact de $\mathbb{R}^n$**.

L'application $x \mapsto \|Mx\|$ est continue (composée de $M$, application linéaire donc continue en dimension finie, et de la norme). Une fonction continue réelle sur un compact atteint ses bornes : il existe $x_0 \in S^{n-1}$ tel que

$$\|Mx_0\| = \max_{x \in S^{n-1}} \|Mx\|$$

ce qui fonde la définition

$$\boxed{\|M\|_{op} = \max_{x \in S^{n-1}} \|Mx\|}$$

> [!METHODE]
> Pour définir un max sur la sphère : fermer-borne (compacité) puis continuité — le max est atteint, ce qui sera utilisé à chaque fois qu'on voudra réaliser l'égalité.

### Q2
> [!INDICATION]
> Norme : vérifier séparation, homogénéité, inégalité triangulaire. Pour la séparation, que vaut $\|Mx\|$ si $x$ est non nul mais hors de la sphère ?

> [!INDICATION]
> Pour l'inégalité sur $x - y$, introduire le vecteur unitaire $u = (x-y)/\|x-y\|$ (cas $x = y$ trivial).

#### Solution
**Séparation.** Si $\|M\|_{op} = 0$, alors $\|Mx\| = 0$ pour tout $x \in S^{n-1}$. Si $x \neq 0$, alors $x/\|x\| \in S^{n-1}$ et

$$\begin{aligned}
\|Mx\| &= \|x\|\, \|M(x/\|x\|)\| \\
&= 0
\end{aligned}$$

donc $M = 0$. **Homogénéité.** Pour $\lambda \in \mathbb{R}$ et $x \in S^{n-1}$ :

$$\|\lambda M x\| = |\lambda|\, \|Mx\|$$

d'où $\|\lambda M\|_{op} = |\lambda|\,\|M\|_{op}$ au max. **Inégalité triangulaire.** Pour $x \in S^{n-1}$ :

$$\begin{aligned}
\|(M+N)x\| &\leq \|Mx\| + \|Nx\| \\
&\leq \|M\|_{op} + \|N\|_{op}
\end{aligned}$$

d'où $\|M+N\|_{op} \leq \|M\|_{op} + \|N\|_{op}$.

**Inégalité demandée.** Si $x = y$, c'est trivial. Sinon $u = (x-y)/\|x-y\| \in S^{n-1}$, donc

$$\begin{aligned}
\|Mx - My\| &= \|M(x-y)\| \\
&= \|x-y\|\, \|Mu\| \\
&\leq \|x-y\|\, \|M\|_{op}
\end{aligned}$$

> [!PIEGE]
> Ne pas oublier le cas $x = y$ (division par $\|x-y\|$) ; ne pas confondre $\|M(x-y)\|$ et $\|M\|_{op}\|x-y\|$ avant d'avoir justifié l'inégalité.

### Q3
> [!INDICATION]
> Commencer par $M$ diagonale : que vaut $\|Mx\|^2$ en fonction des $\lambda_i$ et des $x_i$ ? Quelle borne évidente, et quel vecteur la réalise ?

> [!INDICATION]
> Cas général : utiliser la réduction orthogonale $M = PDP^{-1}$. Que devient $\|Mx\|$ quand on pose $y = P^{-1}x$ ? Pourquoi $y$ décrit-il toute la sphère ?

#### Solution
**Cas diagonal.** Pour $M = \operatorname{diag}(\lambda_1,\dots,\lambda_n)$ et $x \in S^{n-1}$ :

$$\begin{aligned}
\|Mx\|^2 &= \sum_{i=1}^n \lambda_i^2 x_i^2 \\
&\leq \max_i \lambda_i^2
\end{aligned}$$

La borne est atteinte en $x = e_j$ où $|\lambda_j| = \max_i |\lambda_i|$ : $\|M\|_{op} = \max_i |\lambda_i|$.

**Cas symétrique.** $M = PDP^{-1}$ avec $P$ orthogonale. Pour $x \in S^{n-1}$, posons $y = P^{-1}x$ : alors $\|y\| = 1$ et $\|Mx\| = \|Dy\|$. Comme $x \mapsto P^{-1}x$ bijecte $S^{n-1}$ sur elle-même :

$$\begin{aligned}
\|M\|_{op} &= \max_{y \in S^{n-1}} \|Dy\| \\
&= \max_i |\lambda_i|
\end{aligned}$$

d'où

$$\boxed{\|M\|_{op} = \max\{ |\lambda| : \lambda \in \sigma(M) \}}$$

> [!METHODE]
> Matrice symétrique = diagonalisable en base orthonormée ; la norme op est invariante par conjugaison orthogonale, donc elle ne dépend que du spectre.

### Q4
> [!INDICATION]
> Écrire l'action de $J_n$ sur un vecteur $x$ : $J_n x$ s'exprime avec la somme des coordonnées de $x$. Quels vecteurs sont envoyés sur un multiple d'eux-mêmes ?

> [!INDICATION]
> Le noyau de $J_n$ est l'orthogonal de quel vecteur ? Quelle est sa dimension ? Conclure par le rang ou par la somme des dimensions, puis appliquer Q3.

#### Solution
$J_n x = \big(\sum_{j=1}^n x_j\big)\mathbf{1}$ avec $\mathbf{1} = (1,\dots,1)^T$. Donc $J_n\mathbf{1} = n\mathbf{1}$ : **$n$ est valeur propre**, d'espace propre $E_n = \operatorname{Vect}(\mathbf{1})$, de **dimension 1**. Le noyau est $\ker J_n = \{x : \sum_j x_j = 0\} = \mathbf{1}^{\perp}$ : **0 est valeur propre**, d'espace propre de **dimension $n-1$**. Comme $1 + (n-1) = n$ : $\sigma(J_n) = \{0, n\}$. $J_n$ étant symétrique, Q3 donne

$$\boxed{\|J_n\|_{op} = n}$$

> [!PIEGE]
> Ne pas oublier que 0 est valeur propre de multiplicité $n-1$ (matrice de rang 1) ; ne pas conclure $\|J_n\|_{op} = 1$ par lecture des coefficients — c'est justement la partie A qui montre que la norme op peut dépasser le max des coefficients.

### Q5
> [!INDICATION]
> Un coefficient $M_{ij}$ est la $i$-ième coordonnée de l'image de quel vecteur de la sphère ? Majorer une coordonnée par la norme.

#### Solution
Pour $e_j \in S^{n-1}$, $(Me_j)_i = M_{ij}$, donc

$$\begin{aligned}
|M_{ij}| &\leq \|Me_j\| \\
&\leq \|M\|_{op}
\end{aligned}$$

d'où

$$\boxed{\max_{1 \leq i,j \leq n} |M_{ij}| \leq \|M\|_{op}}$$

### Q6
> [!INDICATION]
> Écrire $\|Mx\|^2$ comme une somme sur les lignes, et appliquer Cauchy-Schwarz à chaque ligne (produit scalaire de la ligne et de $x$). Que vaut $\sum_j x_j^2$ ?

> [!INDICATION]
> Pour l'égalité : l'égalité dans une somme d'inégalités de Cauchy-Schwarz exige l'égalité terme à terme. Que signifie « chaque ligne colinéaire à $x$ » pour le rang ? Réciproque : si $M = u\,{}^tv$, quel $x$ unité réalise l'égalité ?

#### Solution
Pour $x \in S^{n-1}$, par Cauchy-Schwarz ligne à ligne :

$$\begin{aligned}
\|Mx\|^2 &= \sum_{i=1}^n \Big(\sum_{j=1}^n M_{ij} x_j\Big)^2 \\
&\leq \sum_{i=1}^n \Big(\sum_{j=1}^n M_{ij}^2\Big) \Big(\sum_{j=1}^n x_j^2\Big) \\
&= \sum_{i,j} M_{ij}^2
\end{aligned}$$

d'où

$$\boxed{\|M\|_{op} \leq \sqrt{\sum_{i=1}^n \sum_{j=1}^n M_{ij}^2}}$$

**Égalité.** L'égalité $\|M\|_{op} = \|M\|_F$ exige qu'il existe $x \in S^{n-1}$ avec $\|Mx\| = \|M\|_F$, donc l'égalité dans chaque inégalité de Cauchy-Schwarz : chaque ligne de $M$ est colinéaire à $x$, donc toutes les lignes sont colinéaires entre elles, i.e. $\operatorname{rang}(M) \leq 1$. Réciproquement, si $M = u\,{}^tv$ (rang $\leq 1$), le choix $x = v/\|v\|$ (ou n'importe quel $x$ si $M = 0$) donne

$$\begin{aligned}
\|Mx\| &= \|u\|\,\|v\| \\
&= \|M\|_F
\end{aligned}$$

**L'égalité a lieu si et seulement si $\operatorname{rang}(M) \leq 1$.**

> [!METHODE]
> Deux bornes classiques de la norme op : max des coefficients (Q5, via les vecteurs de base) et norme de Frobenius (Q6, via Cauchy-Schwarz) ; l'égalité Frobenius caractérise le rang $\leq 1$.

### Q7
> [!INDICATION]
> Majorer $\|M\|_{op}$ pour $M \in \Sigma_n$ en combinant Q6 et $|M_{ij}| \leq 1$. Quelles sont alors les deux conditions nécessaires pour avoir égalité à $n$ ?

> [!INDICATION]
> Égalité : tous les coefficients doivent être $\pm 1$ (égalité dans Frobenius) et le rang $\leq 1$ (Q6). Quelles matrices de rang 1 ont toutes leurs entrées $\pm 1$ ? Les écrire $u\,{}^tv$ avec $u, v \in \{\pm1\}^n$, et compter en éliminant la redondance $(u,v) \sim (-u,-v)$.

#### Solution
Si $M \in \Sigma_n$, alors par Q6 :

$$\begin{aligned}
\|M\|_{op} &\leq \sqrt{\sum_{i,j} M_{ij}^2} \\
&\leq \sqrt{n^2} \\
&= n
\end{aligned}$$

**Égalité.** $\|M\|_{op} = n$ exige $\sum_{i,j} M_{ij}^2 = n^2$ avec $|M_{ij}| \leq 1$, donc tous les $M_{ij} = \pm 1$, et $\|M\|_{op} = \|M\|_F$, donc $\operatorname{rang}(M) \leq 1$ (Q6). Ainsi $M = u\,{}^t v$ avec $u, v \in \{\pm1\}^n$. Réciproquement, pour une telle matrice, $x = v/\sqrt{n} \in S^{n-1}$ donne $(Mx)_i = u_i\sqrt{n}$, donc $\|Mx\| = n$.

**Les matrices de $\Sigma_n$ avec $\|M\|_{op} = n$ sont les $u\,{}^tv$, $u, v \in \{\pm1\}^n$ ; il y en a**

$$\boxed{2^{2n-1}}$$

(car $(u,v)$ et $(-u,-v)$ donnent la même matrice).

> [!PIEGE]
> Compter $2^n \times 2^n = 4^n$ oublie la redondance de signe ; diviser par 2.

#### Compléments de cours — Partie A

**Norme d'opérateur.** Pour $M \in M_n(\mathbb{R})$, $\|M\|_{op} = \max_{\|x\|=1} \|Mx\| = \max_{x \neq 0} \frac{\|Mx\|}{\|x\|}$ ; c'est la plus petite constante $C$ telle que $\|Mx\| \leq C\|x\|$ pour tout $x$. C'est une norme d'algèbre « sous-multiplicative » ($\|MN\|_{op} \leq \|M\|_{op}\|N\|_{op}$), propriété non demandée ici mais utile.

**Spectre et norme.** Pour $M$ symétrique, $\|M\|_{op} = \rho(M)$ (rayon spectral). Pour $M$ quelconque, en général seulement $\rho(M) \leq \|M\|_{op}$.

**Rang 1.** Une matrice de rang $\leq 1$ s'écrit $u\,{}^tv$ ; alors $\|M\|_{op} = \|u\|\|v\| = \|M\|_F$, ce qui explique Q6.

## Partie B — Variables aléatoires sous-gaussiennes

Cette partie développe les outils de concentration discrets qui serviront en partie D. **Rappel de cours** : inégalité de Markov ($Y \geq 0$, $a > 0$ : $P(Y \geq a) \leq E[Y]/a$) ; indépendance mutuelle ($E[\prod f_i(X_i)] = \prod E[f_i(X_i)]$) ; convexité de $x \mapsto e^{tx}$ ; série entière de ch ; pour $X$ à valeurs dans $\mathbb{N}$, $E[X] = \sum_{k\geq1} P(X \geq k)$.

### Q8
> [!INDICATION]
> Développer ch en série entière (rayon infini). Développer $\exp(t^2/2)$ en série entière en $t^2$. Comparer les coefficients.

> [!INDICATION]
> Montrer $(2k)! \geq 2^k k!$ (développer le produit $(2k)! = 2^k k! \times$ produit des impairs). Conclure terme à terme, les $t^{2k}$ étant positifs.

#### Solution
$$\operatorname{ch}(t) = \sum_{k=0}^{+\infty} \frac{t^{2k}}{(2k)!}$$

$$\exp\Big(\frac{t^2}{2}\Big) = \sum_{k=0}^{+\infty} \frac{t^{2k}}{2^k k!}$$

Or

$$\begin{aligned}
(2k)! &= 2^k k! \times (1\cdot3\cdots(2k-1)) \\
&\geq 2^k k!
\end{aligned}$$

donc $\frac{1}{(2k)!} \leq \frac{1}{2^k k!}$, et terme à terme :

$$\boxed{\operatorname{ch}(t) \leq \exp\Big(\frac{t^2}{2}\Big)}$$

### Q9
> [!INDICATION]
> Quelle fonction de $x$ est convexe ici ? Écrire $x \in [-1,1]$ comme combinaison convexe des bornes $-1$ et $1$ : quels poids ?

#### Solution
$x \mapsto e^{tx}$ est convexe. Pour $x \in [-1,1]$ :

$$x = \frac{1+x}{2}\cdot 1 + \frac{1-x}{2}\cdot(-1)$$

avec des poids positifs de somme 1, d'où

$$\boxed{\exp(tx) \leq \frac{1+x}{2}\exp(t) + \frac{1-x}{2}\exp(-t)}$$

### Q10
> [!INDICATION]
> Appliquer Q9 point par point à $x = X(\omega)$, puis prendre l'espérance. Que devient le membre de droite quand $X$ est centrée ?

> [!INDICATION]
> Pour le cas borné par $\alpha$ : se ramener à $|Y| \leq 1$ par $Y = X/\alpha$, et remarquer $E[e^{tX}] = E[e^{(t\alpha)Y}]$. Conclure avec Q8.

#### Solution
Si $|X| \leq 1$ et $E[X] = 0$, alors par Q9 et positivité de l'espérance :

$$\begin{aligned}
E[e^{tX}] &\leq \frac{1+E[X]}{2}e^t + \frac{1-E[X]}{2}e^{-t} \\
&= \operatorname{ch}(t) \\
&\leq e^{t^2/2}
\end{aligned}$$

: $X$ est **1-sous-gaussienne**. Si $|X| \leq \alpha$, $Y = X/\alpha$ est bornée par 1 et centrée, donc

$$\begin{aligned}
E[e^{tX}] &= E[e^{(t\alpha)Y}] \\
&\leq \exp\Big(\frac{\alpha^2 t^2}{2}\Big)
\end{aligned}$$

: **$X$ est $\alpha$-sous-gaussienne.**

> [!METHODE]
> Toute variable centrée bornée par $\alpha$ est $\alpha$-sous-gaussienne : c'est le « lemme de Hoeffding » de base, obtenu ici par convexité + ch.

### Q11
> [!INDICATION]
> Pour $t$ fixé, factoriser $e^{t\sum \mu_i X_i}$ en produit. Quelles hypothèses donnent $E[\prod] = \prod E$ ?

> [!INDICATION]
> Majorer chaque facteur avec la définition de $\alpha$-sous-gaussienne appliquée à $t\mu_i$, puis utiliser $\sum \mu_i^2 = 1$.

#### Solution
Par indépendance mutuelle :

$$\begin{aligned}
E\Big[\exp\Big(t\sum_i \mu_i X_i\Big)\Big] &= \prod_{i=1}^n E\big[e^{t\mu_i X_i}\big] \\
&\leq \prod_{i=1}^n \exp\Big(\frac{\alpha^2 t^2 \mu_i^2}{2}\Big) \\
&= \exp\Big(\frac{\alpha^2 t^2}{2}\Big)
\end{aligned}$$

**La combinaison $\sum_i \mu_i X_i$ est $\alpha$-sous-gaussienne.**

> [!PIEGE]
> La sous-gaussianité est stable par combinaison à coefficients de **norme euclidienne 1** (pas de somme quelconque) : c'est la condition $\sum \mu_i^2 = 1$ qui fait marcher l'exposant.

### Q12
> [!INDICATION]
> Inégalité de Markov appliquée à $e^{tX}$ (positive) au seuil $e^{t\lambda}$, pour $t > 0$ : écrire $P(X \geq \lambda) = P(e^{tX} \geq e^{t\lambda}) \leq e^{-t\lambda}E[e^{tX}]$. Majorer par la définition.

> [!INDICATION]
> Optimiser en $t$ le trinôme $\alpha^2 t^2/2 - t\lambda$ (minimum en $t = \lambda/\alpha^2$). Pour la version bilatérale, appliquer le résultat à $-X$ (aussi $\alpha$-sous-gaussienne) et réunir.

#### Solution
Pour $t > 0$ :

$$\begin{aligned}
P(X \geq \lambda) &\leq e^{-t\lambda} E[e^{tX}] \\
&\leq \exp\Big(\frac{\alpha^2 t^2}{2} - t\lambda\Big)
\end{aligned}$$

Le minimum du trinôme est atteint en $t = \lambda/\alpha^2$ et vaut $-\lambda^2/(2\alpha^2)$ :

$$P(X \geq \lambda) \leq \exp\Big(-\frac{\lambda^2}{2\alpha^2}\Big)$$

Comme $-X$ est aussi $\alpha$-sous-gaussienne, $P(-X \geq \lambda) \leq \exp(-\lambda^2/(2\alpha^2))$, d'où par réunion :

$$\boxed{P(|X| \geq \lambda) \leq 2\exp\Big(-\frac{\lambda^2}{2\alpha^2}\Big)}$$

> [!METHODE]
> Technique de Chernoff : Markov sur l'exponentielle, puis optimisation du paramètre $t$ — c'est le ressort de toutes les inégalités de concentration.

### Q13
> [!INDICATION]
> Poser $Y = \lfloor X \rfloor \in \mathbb{N}$. Quelles relations entre les événements $\{Y \geq k\}$ et $\{X \geq k\}$ pour $k$ entier ?

> [!INDICATION]
> Appliquer le résultat admis à $Y$ (espérance = somme des queues). Encadrer $X$ par $Y$ et $Y+1$ pour conclure sur $E[X]$.

#### Solution
Pour $k \geq 1$ entier, $\{Y \geq k\} = \{X \geq k\}$. Par le résultat admis, $Y$ est d'espérance finie ssi $\sum_{k\geq1} P(Y \geq k)$ converge, et alors $E[Y] = \sum_{k\geq1} P(Y \geq k)$. Comme $Y \leq X < Y+1$ :

$$\begin{aligned}
E[Y] &\leq E[X] \\
&\leq E[Y] + 1
\end{aligned}$$

d'où le critère et l'encadrement :

**Encadrement :**

$$\begin{aligned}
\sum_{k=1}^{+\infty} P(X \geq k) &\leq E[X] \\
&\leq 1 + \sum_{k=1}^{+\infty} P(X \geq k)
\end{aligned}$$

### Q14
> [!INDICATION]
> Traduire l'événement $\{e^{\beta^2 X^2/2} \geq k\}$ en un événement sur $|X|$ (prendre le log) : quel seuil $\lambda_k$ ? Appliquer Q12.

> [!INDICATION]
> Calculer $\lambda_k^2/(2\alpha^2) = \eta \ln k$ pour obtenir $2k^{-\eta}$. Si $\alpha\beta < 1$, que vaut $\eta$ et pourquoi $\zeta(\eta)$ converge-t-elle ? Conclure avec Q13 appliquée à $Z = e^{\beta^2X^2/2}$.

#### Solution
$\{e^{\beta^2X^2/2} \geq k\} = \{|X| \geq \lambda_k\}$ avec $\lambda_k = \sqrt{2\ln k}/\beta$. Par Q12 :

$$\begin{aligned}
P\Big(e^{\beta^2X^2/2} \geq k\Big) &\leq 2\exp\Big(-\frac{\lambda_k^2}{2\alpha^2}\Big) \\
&= 2\exp(-\eta\ln k) \\
&= 2k^{-\eta}
\end{aligned}$$

Si $\alpha\beta < 1$, alors $\eta > 1$ et $\zeta(\eta) < +\infty$. Par Q13 appliquée à $Z = e^{\beta^2X^2/2} \geq 0$ :

$$\boxed{E\Big[e^{\beta^2X^2/2}\Big] \leq 1 + 2\zeta(\eta)}$$

Avec $\alpha\beta = 1/\sqrt2$ (donc $\eta = 2$, $\beta^2 = 1/(2\alpha^2)$) et $1 + 2\zeta(2) \leq 5$, on obtient l'inégalité d'Orlicz :

$$E\Big[e^{X^2/(4\alpha^2)}\Big] \leq 5$$

> [!METHODE]
> Chaîne des inégalités utiles en partie D : sous-gaussien → queue gaussienne (Q12) → queue de l'exponentielle du carré (Q14) → espérance finie de cette exponentielle (Q13 + $\zeta$).

#### Compléments de cours — Partie B

**Sous-gaussianité.** $X$ est $\alpha$-sous-gaussienne si $E[e^{tX}] \leq e^{\alpha^2t^2/2}$ pour tout $t$. Conséquences : $E[X] = 0$ (dériver en $t=0$ deux fois) et $P(|X|\geq\lambda) \leq 2e^{-\lambda^2/(2\alpha^2)}$ (Q12, Chernoff). La classe est stable par combinaison linéaire à coefficients de norme 1 (Q11) et par indépendance.

**Espérance et queues.** Pour $X \geq 0$ : $E[X] = \int_0^{+\infty} P(X \geq t)\,dt$ ; version discrète (Q13) : $E[X] \approx \sum_{k\geq1} P(X \geq k)$ à 1 près, via la partie entière.

**Inégalité d'Orlicz.** Toute variable $\alpha$-sous-gaussienne vérifie $E[e^{X^2/(4\alpha^2)}] \leq 5$ (Q14 avec $\alpha\beta = 1/\sqrt2$). C'est le résultat clé pour contrôler $e^{\gamma\|y\|^2}$ en partie D.

## Partie C — Recouvrements de la sphère

Cette partie construit l'outil géométrique du « covering-packing » : un recouvrement fini de la sphère par des petites boules, avec un cardinal contrôlé par un volume. **Rappel de cours** : théorème de Bolzano-Weierstrass (toute suite d'un compact de $\mathbb{R}^n$ admet une sous-suite convergente) ; une suite convergente est de Cauchy ; propriétés (i)–(iii) du volume $\mu$ données par l'énoncé (volume de la boule = $r^n$, additivité, monotonie).

### Q15
> [!INDICATION]
> Raisonnement par l'absurde suggéré : si aucun sous-ensemble fini ne recouvre, construire une suite infinie de points de $K$ deux à deux distants de plus de $\varepsilon/2$ (récurrence : à chaque étape, le fini choisi ne recouvre pas).

> [!INDICATION]
> Appliquer Bolzano-Weierstrass à cette suite dans le compact $K$ : une sous-suite convergente est de Cauchy, donc deux points sont à distance $\leq \varepsilon/2$ — contradiction.

#### Solution
Supposons qu'aucun sous-ensemble fini $A$ de $K$ ne vérifie $K \subset \bigcup_{a\in A} B_{a,\varepsilon/2}$. On construit $(x_p)_{p\in\mathbb{N}}$ dans $K$ avec $\|x_p - x_q\| > \varepsilon/2$ pour $p \neq q$ : $x_0 \in K$ quelconque ; si $x_0,\dots,x_p$ sont choisis, le fini $\{x_0,\dots,x_p\}$ ne recouvre pas $K$, donc il existe $x_{p+1} \in K$ hors de toutes les boules $B_{x_i,\varepsilon/2}$, i.e. $\|x_{p+1}-x_i\| > \varepsilon/2$ pour $i \leq p$.

Par Bolzano-Weierstrass dans le compact $K$, une sous-suite de $(x_p)$ converge, donc est de Cauchy : il existe $p \neq q$ avec $\|x_p - x_q\| \leq \varepsilon/2$, contradiction. Donc :

$$\boxed{\exists\, A \subset K \text{ fini, } K \subset \bigcup_{a \in A} B_{a, \varepsilon/2}}$$

> [!METHODE]
> « Compact = recouvrement fini par des boules arbitrairement petites » se montre souvent par l'absurde + Bolzano-Weierstrass, comme ici.

### Q16
> [!INDICATION]
> Finitude de $\Lambda$ : si $\Lambda$ est infini, extraire une suite de points distincts et appliquer Bolzano-Weierstrass dans $K$ — contradiction avec la séparation $> \varepsilon$.

> [!INDICATION]
> Majoration : avec $A$ de Q15, associer à chaque $x \in \Lambda$ un $a(x) \in A$ à distance $\leq \varepsilon/2$. Montrer que cette application est injective (sinon deux points de $\Lambda$ seraient à distance $\leq \varepsilon$). Cardinal maximal : si un point de $K$ est hors de toutes les boules de rayon $\varepsilon$, l'ajouter à $\Lambda$.

#### Solution
**Finitude.** Si $\Lambda$ est infini, une suite de points distincts de $\Lambda$ admet, par Bolzano-Weierstrass dans $K$, une sous-suite convergente, donc de Cauchy : deux indices $p \neq q$ vérifient $\|x_p - x_q\| \leq \varepsilon$, contradiction. $\Lambda$ est fini.

**Majoration.** Soit $A$ fini avec $K \subset \bigcup_{a\in A} B_{a,\varepsilon/2}$. Pour $x \in \Lambda$, choisisons $a(x) \in A$ tel que $\|x - a(x)\| \leq \varepsilon/2$. Si $x \neq y$ avaient $a(x) = a(y)$ :

$$\begin{aligned}
\|x-y\| &\leq \|x-a(x)\| + \|a(y)-y\| \\
&\leq \varepsilon
\end{aligned}$$

contre $\|x-y\| > \varepsilon$. L'application $x \mapsto a(x)$ est injective, donc $|\Lambda| \leq |A|$.

**Cardinal maximal.** Si $K \not\subset \bigcup_{a\in\Lambda} B_{a,\varepsilon}$, il existe $x \in K$ à distance $> \varepsilon$ de tout $a \in \Lambda$, et $\Lambda \cup \{x\}$ contredit la maximalité. Donc $K \subset \bigcup_{a\in\Lambda} B_{a,\varepsilon}$.

### Q17
> [!INDICATION]
> Pour $a \in S^{n-1}$ et $x \in B_{a,\varepsilon/2}$ : minorer... majorer $\|x\|$ par l'inégalité triangulaire. Les boules $B_{a,\varepsilon/2}$ sont-elles disjointes (utiliser $\|a-b\| > \varepsilon$) ?

> [!INDICATION]
> Appliquer les axiomes du volume : somme des $\mu(B_{a,\varepsilon/2}) = (\varepsilon/2)^n$, additivité sur la réunion disjointe, monotonie dans $B_{0,1+\varepsilon/2}$ de volume $(1+\varepsilon/2)^n$. Conclure.

#### Solution
Si $a \in \Lambda \subset S^{n-1}$ et $x \in B_{a,\varepsilon/2}$, alors

$$\begin{aligned}
\|x\| &\leq \|x-a\| + \|a\| \\
&\leq 1 + \frac{\varepsilon}{2}
\end{aligned}$$

donc $B_{a,\varepsilon/2} \subset B_{0,1+\varepsilon/2}$. Pour $a \neq b$ dans $\Lambda$, $B_{a,\varepsilon/2} \cap B_{b,\varepsilon/2} = \varnothing$ (un point commun donnerait $\|a-b\| \leq \varepsilon$). Par (ii), (iii), (i) :

$$\begin{aligned}
|\Lambda|\Big(\frac{\varepsilon}{2}\Big)^n &= \mu\Big(\bigcup_{a\in\Lambda} B_{a,\varepsilon/2}\Big) \\
&\leq \mu\big(B_{0,1+\varepsilon/2}\big) \\
&= \Big(1+\frac{\varepsilon}{2}\Big)^n
\end{aligned}$$

d'où

$$\boxed{|\Lambda| \leq \Big(\frac{2+\varepsilon}{\varepsilon}\Big)^n}$$

> [!METHODE]
> Inégalité de packing : des boules disjointes de rayon $\varepsilon/2$ centrées sur la sphère, empilées dans la grosse boule $B_{0,1+\varepsilon/2}$, sont en nombre $\leq$ rapport des volumes. C'est le cœur du contrôle du cardinal d'un recouvrement.

### Q18
> [!INDICATION]
> Appliquer Q16 à $K = S^{n-1}$ (compact, Q1) avec $\varepsilon = 1/2$ : existence d'un $\Lambda_n$ maximal, donc recouvrement de $S^{n-1}$ par des boules de rayon $1/2$.

> [!INDICATION]
> Cardinal : Q17 avec $\varepsilon = 1/2$ donne quelle borne, égale à $5^n$ ?

#### Solution
Q16 appliqué à $K = S^{n-1}$ et $\varepsilon = 1/2$ fournit une partie finie $\Lambda_n \subset S^{n-1}$, de cardinal maximal pour la séparation $> 1/2$, telle que

$$S^{n-1} \subset \bigcup_{a \in \Lambda_n} B_{a, 1/2}$$

et Q17 donne

$$\begin{aligned}
|\Lambda_n| &\leq \Big(\frac{2+1/2}{1/2}\Big)^n \\
&= 5^n
\end{aligned}$$

**Il existe $\Lambda_n \subset S^{n-1}$ finie, $|\Lambda_n| \leq 5^n$, avec $S^{n-1} \subset \bigcup_{a\in\Lambda_n} B_{a,1/2}$.**

#### Compléments de cours — Partie C

**Covering et packing.** Un $\varepsilon$-recouvrement de $K$ est une famille de boules de rayon $\varepsilon$ couvrant $K$ ; un $\varepsilon$-empilement (packing) est une famille de points deux à deux à distance $> \varepsilon$. Q15–Q16 : tout compact admet un recouvrement fini, et tout empilement a un cardinal majoré par celui d'un recouvrement de moitié rayon ; un empilement maximal est un recouvrement. Q17 : le cardinal d'un empilement sur la sphère est contrôlé par le rapport des volumes (packing bound) $((2+\varepsilon)/\varepsilon)^n$. Avec $\varepsilon = 1/2$, un $1/2$-recouvrement de $S^{n-1}$ par $\leq 5^n$ points (Q18) — c'est la « net » qui servira en Q20.

## Partie D — Norme d'une matrice aléatoire

Dernière partie : on applique les outils des parties B et C à la matrice aléatoire $M^{(n)}$ à coefficients mutuellement indépendants et $\alpha$-sous-gaussiens. **Rappel de cours** : $\gamma = 1/(4\alpha^2)$ ; inégalité d'Orlicz $E[e^{y_i^2/(4\alpha^2)}] \leq 5$ (Q14) ; indépendance des lignes de $M^{(n)}$ ; inégalité de Markov ; réunion bornée.

### Q19
> [!INDICATION]
> $y_i = \sum_j M_{i,j}^{(n)} x_j$ : reconnaître une combinaison linéaire à coefficients $x_j$. Quelle est la norme euclidienne du vecteur de coefficients (car $x \in S^{n-1}$) ? Appliquer Q11.

> [!INDICATION]
> Pour l'espérance de $e^{\gamma\|y\|^2}$ : écrire $\|y\|^2 = \sum_i y_i^2$, factoriser l'exponentielle en produit. Quelles variables sont indépendantes (les lignes de $M^{(n)}$) ? Appliquer Orlicz à chaque $y_i$.

> [!INDICATION]
> Queue : Markov sur $e^{\gamma\|y\|^2}$ au seuil $e^{\gamma r^2 n}$.

#### Solution
Pour $x \in S^{n-1}$, $\sum_j x_j^2 = 1$, donc par Q11 chaque $y_i$ est $\alpha$-sous-gaussienne. Les $y_i$ dépendent de lignes distinctes de $M^{(n)}$, donc sont mutuellement indépendantes. Par l'inégalité d'Orlicz (Q14) :

$$E\big[e^{\gamma y_i^2}\big] \leq 5$$

d'où

$$\begin{aligned}
E\big[e^{\gamma\|y\|^2}\big] &= \prod_{i=1}^n E\big[e^{\gamma y_i^2}\big] \\
&\leq 5^n
\end{aligned}$$

et, par Markov pour $r > 0$ :

$$\begin{aligned}
P\big(\|y\| \geq r\sqrt{n}\big) &= P\big(e^{\gamma\|y\|^2} \geq e^{\gamma r^2 n}\big) \\
&\leq e^{-\gamma r^2 n} E\big[e^{\gamma\|y\|^2}\big]
\end{aligned}$$

donc

$$\boxed{P\big(\|y\| \geq r\sqrt{n}\big) \leq 5^n e^{-\gamma r^2 n}}$$

> [!PIEGE]
> L'indépendance des $y_i$ vient de celle des **lignes** de $M^{(n)}$ (les $M_{i,j}$ sont mutuellement indépendants) ; sans elle, le produit des espérances n'est pas justifié.

### Q20
> [!INDICATION]
> Soit $x \in S^{n-1}$ réalisant le max de $\|M^{(n)}x\|$. Le recouvrement Q18 fournit $a \in \Lambda_n$ avec $\|x-a\| \leq 1/2$. Écrire $\|M^{(n)}x\| \leq \|M^{(n)}a\| + \|M^{(n)}\|_{op}\|x-a\|$ (Q2) et minorer $\|M^{(n)}a\|$.

> [!INDICATION]
> En déduire l'inclusion d'événements $\{\|M^{(n)}\|_{op} \geq 2r\sqrt n\} \subset \bigcup_{a\in\Lambda_n} \{\|M^{(n)}a\| \geq r\sqrt n\}$, puis réunion bornée, Q19 appliquée à chaque $a \in S^{n-1}$, et $|\Lambda_n| \leq 5^n$.

#### Solution
Supposons $\|M^{(n)}\|_{op} \geq 2r\sqrt{n}$ et soit $x \in S^{n-1}$ avec $\|M^{(n)}x\| = \|M^{(n)}\|_{op}$. Choisissons $a \in \Lambda_n$ tel que $\|x-a\| \leq 1/2$. Par Q2 :

$$\begin{aligned}
\|M^{(n)}x\| &\leq \|M^{(n)}a\| + \|M^{(n)}(x-a)\| \\
&\leq \|M^{(n)}a\| + \frac{1}{2}\|M^{(n)}\|_{op}
\end{aligned}$$

donc

$$\begin{aligned}
\|M^{(n)}a\| &\geq \frac{1}{2}\|M^{(n)}\|_{op} \\
&\geq r\sqrt{n}
\end{aligned}$$

**Si $\|M^{(n)}\|_{op} \geq 2r\sqrt n$, il existe $a \in \Lambda_n$ tel que $\|M^{(n)}a\| \geq r\sqrt n$.**

Par conséquent, avec Q19 appliquée au vecteur $a \in S^{n-1}$ :

$$\begin{aligned}
P\big(\|M^{(n)}\|_{op} \geq 2r\sqrt{n}\big) &\leq \sum_{a\in\Lambda_n} P\big(\|M^{(n)}a\| \geq r\sqrt{n}\big) \\
&\leq |\Lambda_n|\, 5^n e^{-\gamma r^2 n} \\
&\leq 25^n e^{-\gamma r^2 n}
\end{aligned}$$

d'où

$$\boxed{P\big(\|M^{(n)}\|_{op} \geq 2r\sqrt{n}\big) \leq 25^n e^{-\gamma r^2 n}}$$

> [!METHODE]
> Argument de « net » classique : sur un recouvrement de la sphère par $\leq 5^n$ boules de rayon $1/2$, la norme op est contrôlée par 2 fois le max des normes sur les centres du net (inégalité triangulaire + Q2), puis on conclut par réunion bornée. C'est le schéma covering → union bound de toute preuve de concentration matricielle.

> [!PIEGE]
> Le facteur 2 vient du rayon $1/2$ du recouvrement : $\|Mx\| \leq \|Ma\| + \frac12\|M\|_{op}$ donne $\|M\|_{op} \leq 2\max_a \|Ma\|$. Ne pas oublier que $a \in S^{n-1}$ pour appliquer Q19.

#### Compléments de cours — Partie D

**Concentration de la norme d'opérateur.** Le résultat final $P(\|M^{(n)}\|_{op} \geq 2r\sqrt n) \leq 25^n e^{-\gamma r^2 n}$ se lit : pour $r^2 > \ln(25)/\gamma = 4\alpha^2\ln 25$, la probabilité tend vers 0 exponentiellement vite en $n$ — la norme d'opérateur d'une matrice à coefficients sous-gaussiens indépendants est d'ordre $\sqrt{n}$ avec grande probabilité. La preuve enchaîne : sous-gaussianité des combinaisons linéaires (Q11) → Orlicz (Q14) → moment de $e^{\gamma\|y\|^2}$ (Q19) → net de la sphère (Q18) → réunion bornée (Q20).

## Bilan

**Méthodes à retenir.**

- **Norme d'opérateur (A)** : compacité de $S^{n-1}$ et continuité → max atteint (Q1) ; axiomes de norme et inégalité de Lipschitz (Q2) ; cas symétrique = rayon spectral par réduction orthogonale (Q3) ; $J_n$ de rang 1, spectre $\{0, n\}$ (Q4) ; $\max_{i,j}|M_{ij}| \leq \|M\|_{op} \leq \|M\|_F$, égalité Frobenius ssi rang $\leq 1$ (Q5–Q6) ; sur $\Sigma_n$, $\|M\|_{op} = n$ exactement pour les $u\,{}^tv$, $u,v\in\{\pm1\}^n$, en nombre $2^{2n-1}$ (Q7).
- **Sous-gaussiennes (B)** : $\operatorname{ch}(t) \leq e^{t^2/2}$ par séries entières (Q8) ; convexité de $e^{tx}$ sur $[-1,1]$ (Q9) → variable centrée bornée par $\alpha$ est $\alpha$-sous-gaussienne (Q10) ; stabilité par combinaison à coefficients de norme 1 et par indépendance (Q11) ; Chernoff : $P(|X|\geq\lambda) \leq 2e^{-\lambda^2/(2\alpha^2)}$ (Q12) ; espérance = somme des queues à 1 près via la partie entière (Q13) ; queue $2k^{-\eta}$ de $e^{\beta^2X^2/2}$ et Orlicz $E[e^{X^2/(4\alpha^2)}]\leq5$ via $\zeta$ (Q14).
- **Recouvrements (C)** : recouvrement fini d'un compact (Q15, Bolzano-Weierstrass) ; empilement fini, injecté dans un recouvrement, maximal = recouvrement (Q16) ; packing bound $|\Lambda| \leq ((2+\varepsilon)/\varepsilon)^n$ par le volume (Q17) ; $1/2$-recouvrement de $S^{n-1}$ par $\leq 5^n$ points (Q18).
- **Matrice aléatoire (D)** : $y_i$ $\alpha$-sous-gaussienne (Q11), indépendance des lignes → $E[e^{\gamma\|y\|^2}] \leq 5^n$ et $P(\|y\| \geq r\sqrt n) \leq 5^n e^{-\gamma r^2 n}$ (Q19) ; par le net, $P(\|M^{(n)}\|_{op} \geq 2r\sqrt n) \leq 25^n e^{-\gamma r^2 n}$ (Q20).

**Pré-requis à revoir** : compacité en dimension finie et Bolzano-Weierstrass ; normes euclidienne et matricielle, réduction des endomorphismes symétriques ; rang et matrices de rang 1 ; probabilités discrètes (Markov, indépendance, espérance, queues) ; séries entières, fonction $\zeta$ ; inégalité de Cauchy-Schwarz.

**Questions classiques transposables à d'autres sujets** : Q3 (rayon spectral d'une matrice symétrique), Q6 (égalité norme op / Frobenius et rang 1), Q10–Q12 (sous-gaussiennes : Hoeffding et Chernoff), Q13 (espérance et somme des queues), Q14 (Orlicz), Q15–Q18 (covering-packing d'un compact et de la sphère), Q20 (concentration de la norme d'opérateur par la méthode du net).

**Limites** : extraction texte du sujet avec signes OCR dégradés ($\geq$, $\leq$, exposants) ; les lectures retenues sont listées dans la revue. Aucune figure dans le sujet, aucune donnée inventée.
