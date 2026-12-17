# CCINP TSI — Mathématiques 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Contribution (copie source) | Claude Opus 4.8 | high · standard | non renseignée | — |
| Révision | mistral-large-4 | effort non renseigné · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Format.** Épreuve de 4 heures, calculatrice interdite. Un **problème** en trois parties indépendantes et un **exercice** indépendant, soit 17 questions (Q1–Q17).

**Problème (Q1–Q9).** L'opérateur $s$ « inverse l'ordre des coefficients » d'un polynôme de $E=\mathbb{R}_{2n}[X]$.

- Partie I : $s$ est une symétrie diagonalisable, de sous-espaces propres explicites.
- Partie II : les vecteurs propres palindromiques se ramènent, via les polynômes de Tchebychev $R_k$, à un polynôme $\widetilde Q$ de degré moitié.
- Partie III : variable aléatoire $Z$ comptant les « coïncidences » $a_k=a_{2n-k}$ lors d'un tirage uniforme des coefficients.

**Exercice (Q10–Q17).** L'équation différentielle $xy''+y'+xy=0$ (type Bessel) : solutions développables en série entière, lien entre deux représentations intégrales $G$ et $H$, puis comportements asymptotiques de $F=\frac2\pi H$ et $F'$ en $+\infty$.

**Notions mobilisées.** Algèbre linéaire (symétrie, diagonalisabilité, degrés échelonnés) ; polynômes de Tchebychev et changement de variable $x+\tfrac1x$ ; probabilités discrètes (loi uniforme, Bernoulli, binomiale, indépendance, formule des probabilités totales) ; Python (lecture de code) ; séries entières (unicité du DSE, rayon) ; intégrales dépendant d'un paramètre (domination, changement de variable, dérivation sous le signe somme) ; intégration par parties ; formule de Taylor avec reste intégral ; asymptotique.

**Difficulté et gestion du temps.** Le rapport 2025 ne publie pas de statistiques chiffrées. Partie I très accessible (algèbre élémentaire). Les questions discriminantes signalées par le jury : Q4 (notion de symétrie, liberté, dimensions), Q5b–c (récurrence double, non-nullité des solutions), Q6c (intérêt de $\widetilde Q$), Q9 (lois usuelles, formule des probabilités totales), Q10 (rigueur du DSE), Q11 (convergence en $1$), Q14–Q17 (techniques, rarement traitées). Compter environ 2 h 15 pour le problème et 1 h 45 pour l'exercice.

**Ce que le jury a vu (rapport 2025).** Trop de candidats ne comprennent pas l'énoncé de $s$ malgré l'exemple (Q1) ; rédaction « superficielle » en Q2 (quantificateurs attendus) ; en Q3, « l'immense majorité se précipite sur le polynôme caractéristique » ; en Q4, beaucoup ignorent la définition d'une symétrie et croient $\{-1,1\}\subset\mathrm{Sp}(s)$ a priori ; en Q5, la récurrence double et la non-nullité des solutions sont rarement traitées ; en Q8, les candidats se contentent de déchiffrer le code sans en comprendre le sens ; en Q9, des lois fantaisistes (Poisson, normale) et une formule des probabilités totales rarement correcte ; en Q10, la dérivabilité sur l'ouvert et l'unicité du DSE doivent être justifiées ; en Q11, l'intégrale est généralisée en $1$, pas en $0$ ; en Q12, l'hypothèse $\cos\theta\ge0$ est nécessaire ; en Q14, il fallait une formule de Taylor **globale** (reste intégral) ; Q16–Q17, très rarement traitées.

---

# PROBLÈME

## Partie I — Étude d'une application linéaire

Cette partie est de l'algèbre linéaire élémentaire : commencer par là.

### Q1

> [!INDICATION]
> Appliquer la définition de $s$ à chaque monôme $X^j$ : un seul coefficient est non nul.

> [!INDICATION]
> Se référer à l'exemple donné dans l'énoncé ($n=2$, $Q=7X^3+2X^2+1$) pour lever toute ambiguïté sur le sens de « inverser l'ordre des coefficients ».

#### Solution

On a $s(1)=X^{2n}$, $s(X^n)=X^n$ et $s(X^{2n})=1$.

$$s(1)=\boxed{X^{2n}}$$
$$s(X^n)=\boxed{X^n}$$
$$s(X^{2n})=\boxed{1}$$

> [!JURY]
> Le rapport 2025 note que « trop de candidats ne comprennent pas l'énoncé malgré l'exemple donné ».

### Q2

> [!INDICATION]
> Écrire la linéarité avec des quantificateurs explicites, en nommant les coefficients avant de calculer.

> [!INDICATION]
> Ne pas oublier la question explicite : montrer que $s(Q)\in E$, c'est-à-dire $\deg s(Q)\le 2n$.

#### Solution

Soient $Q=\sum a_kX^k$, $R=\sum b_kX^k$ dans $E$ et $(\lambda,\mu)\in\mathbb{R}^2$. Alors
$$s(\lambda Q+\mu R)=\sum_{k=0}^{2n}(\lambda a_{2n-k}+\mu b_{2n-k})X^k.$$

D'où $s(\lambda Q+\mu R)=\lambda\,s(Q)+\mu\,s(R)$.
De plus $s(Q)\in E$ car c'est une combinaison de monômes de degré $\le2n$. **$s$ est un endomorphisme de $E$.**

> [!JURY]
> Le jury attend « l'introduction explicite des quantificateurs » et une justification précise de $s(Q)\in E$.

### Q3

> [!INDICATION]
> a) Lire les colonnes de la matrice comme les coordonnées des images des vecteurs de la base canonique, déjà calculées en Q1.

> [!INDICATION]
> b) Ne pas chercher le polynôme caractéristique : déterminer directement $E_1(s)$ et $E_{-1}(s)$ en résolvant $s(P)=\pm P$, puis conclure par les dimensions.

#### Solution

a) $M=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix}$, symétrique réelle, donc diagonalisable (théorème spectral).

b) $s(P)=P\iff a=c$, donc $E_1(s)=\mathrm{Vect}(1+X^2,X)$ et $\dim E_1=2$.

$s(P)=-P\iff (b=0,c=-a)$, donc $E_{-1}(s)=\mathrm{Vect}(1-X^2)$ et $\dim E_{-1}=1$.

Comme $2+1=3=\dim E$, les seules valeurs propres sont $-1$ et $1$.

c) $\mathcal B=(1+X^2,X,1-X^2)$ est une base de vecteurs propres et $\mathrm{Mat}_{\mathcal B}(s)=\mathrm{diag}(1,1,-1)$.

> [!PIEGE]
> Donner les vecteurs propres comme des triplets de $\mathbb{R}^3$ (on attend des polynômes), ou oublier de justifier que la famille génératrice est une base.

> [!JURY]
> « L'immense majorité se précipite sur le polynôme caractéristique, alors qu'il suffisait d'étudier la dimension des sous-espaces propres » (rapport 2025).

### Q4

> [!INDICATION]
> a) Montrer $s\circ s=\mathrm{id}_E$ directement sur les coefficients ; en déduire le spectre sans le supposer.

> [!INDICATION]
> b) Appliquer $s(X^j)=X^{2n-j}$ à chaque $A_k$, en distinguant selon la position de $k$ par rapport à $n$.

> [!INDICATION]
> c) d) Séparer les $A_k$ selon leur valeur propre et invoquer les degrés échelonnés dans chaque paquet ; conclure par la somme directe.

#### Solution

a) $s\bigl(s(Q)\bigr)=Q$, donc $s\circ s=\mathrm{id}_E$ : $s$ est une **symétrie**. $X^2-1$ est annulateur scindé à racines simples, donc $s$ est diagonalisable et $\mathrm{Sp}(s)\subset\{-1,1\}$.

b) $s(A_k)=A_k$ pour $k\le n$ et $s(A_k)=-A_k$ pour $k\ge n+1$.

c) d) Les $A_0,\dots,A_n$ ont des degrés échelonnés, de même que $A_{n+1},\dots,A_{2n}$ ; la concaténation est libre et a $2n+1=\dim E$ éléments : c'est une base de vecteurs propres. Donc
$$\dim E_1(s)=\boxed{n+1}$$
$$\dim E_{-1}(s)=\boxed{n}$$

> [!PIEGE]
> Croire que le spectre d'une symétrie contient nécessairement $-1$ et $1$ : c'est l'existence des $A_k$ qui le prouve.

> [!JURY]
> Question jugée difficile : la liberté de $(A_0,\dots,A_{2n})$ « n'est démontrée que par une minorité » (rapport 2025).

## Partie II — Recherche des racines d'un vecteur propre de $s$

Le cœur du problème : réduire de moitié le degré grâce aux polynômes de Tchebychev.

### Q5

> [!INDICATION]
> b) La relation de récurrence lie trois rangs : poser une récurrence **double**, avec la proposition « degré $k$ et valeur en $x+\tfrac1x$ ».

> [!INDICATION]
> c) Traduire $x+\tfrac1x=a$ en équation du second degré en $x$ ; discuter selon le discriminant, et vérifier que les solutions sont non nulles.

#### Solution

a) $R_3=\boxed{X^3-3X}$, $R_4=\boxed{X^4-4X^2+2}$.

b) Par récurrence double, $\deg R_k=k$ et $R_k(x+\tfrac1x)=x^k+x^{-k}$ pour tout $x\in\mathbb{C}^*$.

c) $x+\tfrac1x=a\iff x^2-ax+1=0$, de discriminant $a^2-4$.

Le produit des racines vaut $1$, donc aucune n'est nulle. Discussion selon $|a|>2$, $|a|=2$, $|a|<2$ (deux réelles distinctes, une double $x=\pm1$, deux complexes conjuguées).

> [!JURY]
> « Très peu identifient la nécessité d'une récurrence double » et « quasiment aucun ne vérifie que les solutions sont non nulles » (rapport 2025).

### Q6

> [!INDICATION]
> a) L'hypothèse de symétrie des coefficients s'étend de $\llbracket0,n\rrbracket$ à $\llbracket0,2n\rrbracket$.

> [!INDICATION]
> c) Développer $x^n\widetilde Q(x+\tfrac1x)$ avec Q5b, puis réindexer en utilisant $a_{n-k}=a_{n+k}$.

> [!INDICATION]
> d) ii) Factoriser $\widetilde Q$, puis résoudre $x^2-yx+1=0$ pour chaque racine $y$.

#### Solution

a) $s(Q)=Q$ : $Q\in E_1(s)$.

b) $Q(0)=a_0=a_{2n}\ne0$ : $0$ n'est pas racine de $Q$.

c) On obtient $x^n\widetilde Q(x+\tfrac1x)=Q(x)$, donc $Q(x)=0\iff\widetilde Q(x+\tfrac1x)=0$ : la recherche des racines de $Q$ (degré $2n$) se ramène à celle de $\widetilde Q$ (degré $n$). **On divise par deux le degré.**

d) i) $\widetilde Q=\boxed{X^3+X^2-12X}$. ii) Les six racines de $Q$ sont $i,-i,-2\pm\sqrt3,\frac{3\pm\sqrt5}{2}$.

> [!JURY]
> « Quasiment aucun candidat n'a compris l'intérêt de $\widetilde Q$ » (rapport 2025) : la phrase de réduction de degré était attendue.

## Partie III — Étude d'une variable aléatoire

Partie probabiliste, jugée « clivante » par le jury.

### Q7

> [!INDICATION]
> Dénombrer $\Omega$, lister les 8 polynômes, puis repérer quelles coïncidences sont automatiques ou équivalentes.

#### Solution

$\mathrm{Card}(\Omega)=8$. La coïncidence en $k=1$ est toujours réalisée ; celles en $0$ et $2$ équivalent à $a_0=a_2$. Donc $P(Z=1)=P(Z=3)=\tfrac12$, puis
$$E(Z)=\boxed{2}$$
$$V(Z)=\boxed{1}$$

> [!JURY]
> « Trop peu [de candidats] en déduisent la loi, l'espérance, la variance » (rapport 2025) : mener le dénombrement jusqu'au bout.

### Q8

> [!INDICATION]
> Ne pas déchiffrer le code mot à mot : dire ce que simule le programme, ce que renvoie `tabeff`, et ce que représente le diagramme.

#### Solution

a) La ligne 5 simule $N=10000$ réalisations indépendantes de $Z$.

b) `tabeff(Obs)` renvoie le vecteur des effectifs des valeurs de $Z$.

c) Le diagramme représente la **distribution empirique** de $Z$ (fréquences $f_i=\#\{Z=i\}/N$), qui approche la loi par la loi des grands nombres.

> [!JURY]
> « C'est précisément cette prise de recul qui était attendue » (rapport 2025).

### Q9

> [!INDICATION]
> a) La coïncidence en l'indice central $k=n$ est automatique.

> [!INDICATION]
> c) $N_k$ et $N_{2n-k}$ portent sur des coefficients distincts, donc sont indépendantes ; appliquer la formule des probabilités totales avec le système complet $(N_{2n-k}=j)$.

> [!INDICATION]
> d) e) Les paires $\{k,2n-k\}$ sont deux à deux disjointes : les $Z_k$ sont indépendantes ; conclure $Z=2Y+1$.

#### Solution

a) $Z_n=1$ p.s.

b) $N_k$ suit la loi uniforme sur $\llbracket1,p\rrbracket$ : $E(N_k)=\frac{p+1}{2}$, $V(N_k)=\frac{p^2-1}{12}$.

c) $\boxed{P(N_k=N_{2n-k})=\frac1p.}$

d) $Z_k\hookrightarrow\mathcal B(1/p)$, indépendantes, donc $Y=\sum_{k=0}^{n-1}Z_k\hookrightarrow\mathcal B(n,1/p)$.

e) $Z=2Y+1$, d'où
$$E(Z)=\frac{2n}{p}+1,$$
$$V(Z)=\frac{4n(p-1)}{p^2}.$$

> [!PIEGE]
> Des lois fantaisistes (Poisson, normale) : $Z$ est une somme de Bernoulli indépendantes, c'est une binomiale décalée.

> [!JURY]
> « La formule des probabilités totales [est] très rarement appliquée correctement », avec son système complet d'événements (rapport 2025).

---

# EXERCICE

Équation $(E):\ xy''+y'+xy=0$.

### Q10

> [!INDICATION]
> a) Reporter la série et ses dérivées dans $(E)$, identifier les coefficients par unicité du DSE — en justifiant la dérivabilité terme à terme sur l'ouvert de convergence.

> [!INDICATION]
> b) Pour la réciproque, poser les coefficients trouvés, calculer le rayon par la règle de d'Alembert, et conclure sur la structure de l'ensemble des solutions.

#### Solution

a) i) $a_1=0$ et $\forall n\ge2,\ a_n=-\frac1{n^2}a_{n-2}$. ii) $a_{2p+1}=0$. iii) $a_{2p}=(-1)^p\frac{a_0}{4^p(p!)^2}$.

b) Rayon $+\infty$ ; les solutions de $(E)$ développables en série entière forment la droite $\mathrm{Vect}(F)$ avec $F(0)=1$.

> [!JURY]
> Le jury attend la justification de la dérivabilité sur l'ouvert, l'unicité du DSE, le rayon discuté, et la structure (droite) de l'ensemble des solutions (rapport 2025).

### Q11

> [!INDICATION]
> Localiser l'unique point singulier de l'intégrande, et dominer par une fonction intégrable indépendante de $x$.

#### Solution

L'intégrale est généralisée en $1$ uniquement, et converge absolument car $|\cos(xt)/\sqrt{1-t^2}|\le1/\sqrt{1-t^2}$ avec $\int_0^1\frac{\mathrm dt}{\sqrt{1-t^2}}=\frac\pi2$.

> [!PIEGE]
> Invoquer Riemann en $0$ : c'est en $1$ que l'intégrale est généralisée.

### Q12

> [!INDICATION]
> Changement de variable $t=\sin\theta$ ; vérifier ses hypothèses et le signe de $\cos\theta$ sur l'intervalle.

#### Solution

$t=\sin\theta$ est $\mathcal C^1$, strictement croissante sur $[0,\tfrac\pi2]$ avec $\cos\theta\ge0$, donc
$$\boxed{G(x)=\int_0^{\pi/2}\cos(x\sin\theta)\,\mathrm d\theta=H(x).}$$

> [!JURY]
> Le jury insiste sur les hypothèses du théorème et sur $\cos\theta=\sqrt{1-t^2}$ (rapport 2025).

### Q13

> [!INDICATION]
> a) b) Dériver un cosinus : la dérivée n-ième décale la phase de $\tfrac\pi2$ et multiplie par la pulsation.

> [!INDICATION]
> c) Majorer la dérivée partielle par une constante, indépendante de $x$, intégrable en $\theta$.

#### Solution

a) $\varphi^{(n)}(x)=\omega^n\cos(\omega x+n\tfrac\pi2)$.

b) $\frac{\partial^n g}{\partial x^n}(x,\theta)=(\sin\theta)^n\cos(x\sin\theta+n\tfrac\pi2)$, continue sur $\mathbb R\times[0,\tfrac\pi2]$.

c) $\left|\frac{\partial^n g}{\partial x^n}\right|\le1$.

> [!JURY]
> La proposition de récurrence doit être énoncée « pour tout $x$ » (rapport 2025).

### Q14

> [!INDICATION]
> La formule de Taylor-Young est locale : utiliser la formule de Taylor **avec reste intégral** (globale), majoré uniformément grâce à Q13c.

#### Solution

$|G^{(n)}(x)|\le\frac\pi2$ pour tout $x$, donc le reste intégral est majoré par $\frac\pi2\frac{|x|^{N+1}}{(N+1)!}\to0$ : **$G$ est développable en série entière sur $\mathbb R$**, de rayon $+\infty$.

> [!JURY]
> « Très rarement réussie » (rapport 2025) : il fallait une formule globale.

### Q15

> [!INDICATION]
> a) Évaluer en $0$. b) Exprimer $G$, $G'$, $G''$ via Q13b, puis intégrer par parties avec $u=\cos\theta$. c) Conclure par l'unicité de la solution DSE.

#### Solution

a) $G(0)=\frac\pi2$.

b) L'intégration par parties donne $G'(x)=-x(G''(x)+G(x))$.

c) Donc $G$ est solution de $(E)$, développable en série entière, donc $G=\frac\pi2 F$ :
$$\boxed{F(x)=\frac2\pi G(x)=\frac2\pi H(x).}$$

> [!PIEGE]
> $G(0)$ : « nombre de réponses fausses, de niveau terminale » (rapport 2025).

### Q16

> [!INDICATION]
> Découper $[0,1]=[0,\alpha]\cup[\alpha,1]$ : majoration **uniforme en $x$** près de la singularité, puis intégration par parties sur le compact $[0,\alpha]$.

#### Solution

a) $\left|\int_\alpha^1 h(x,t)\,\mathrm dt\right|\le\frac\pi2-\arcsin\alpha\to0$ quand $\alpha\to1^-$, indépendamment de $x$.

b) Sur $[0,\alpha]$, IPP : les deux termes sont en $O(1/x)$.

c) D'où $|H(x)|<\varepsilon$ pour $x$ assez grand :
$$\boxed{\lim_{x\to+\infty}F(x)=0.}$$

> [!JURY]
> « Beaucoup plus technique, rarement traitée avec succès » (rapport 2025).

### Q17

> [!INDICATION]
> Même découpage avec $H'(x)=-\int_0^1\frac{t\sin(xt)}{\sqrt{1-t^2}}\,\mathrm dt$ ; utiliser $\int\frac{t\,\mathrm dt}{\sqrt{1-t^2}}=-\sqrt{1-t^2}$ pour le bord.

#### Solution

Le terme de bord est contrôlé par $\sqrt{1-\alpha^2}\to0$, et sur $[0,\alpha]$ une IPP donne $O(1/x)$, donc
$$\boxed{\lim_{x\to+\infty}F'(x)=0.}$$

> [!JURY]
> « Quasiment jamais traitée » (rapport 2025).

---

## Bilan

- **Symétrie et réduction** : $s\circ s=\mathrm{id}$ caractérise une symétrie ; ne jamais supposer son spectre. Les polynômes palindromiques se ramènent à un degré moitié via $x+\tfrac1x$ et les polynômes de Tchebychev.
- **Probabilités discrètes** : loi uniforme, Bernoulli, binomiale ; indépendance justifiée par des coefficients disjoints ; formule des probabilités totales avec son système complet d'événements nommé.
- **Séries entières et équations différentielles** : unicité du DSE après justification de la dérivabilité sur l'ouvert ; rayon par d'Alembert ; structure de l'ensemble des solutions.
- **Intégrales à paramètre** : domination par une fonction intégrable indépendante du paramètre ; changement de variable avec vérification du signe ; Taylor **avec reste intégral** pour un développement global ; asymptotique par découpage près de la singularité + IPP sur le compact.
