# CCINP PC — Modélisation de systèmes physiques ou chimiques 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de la filière PC (code PCMS006), session 2016, jeudi 5 mai 2016, 8 h – 12 h, **calculatrices autorisées**. Le sujet (16 pages + deux annexes de fonctions Scilab/Python) s'intitule « Détermination du coefficient de transfert d'un polluant dans une colonne d'absorption ». En industrie, on épure un gaz pollué (ex. CO₂ des fumées) dans une colonne d'absorption où le polluant A est transféré du gaz vers un solvant liquide ; pour dimensionner la colonne, il faut connaître la conductance de transfert $k_L$ (en m·s⁻¹). Comme on ne peut pas la mesurer directement en colonne, on la détermine en deux expériences de laboratoire dans un **réacteur biphasique gaz–liquide** alimenté à débit variable de A de façon à maintenir la pression de la phase gazeuse constante (A seul gaz, donc $p_A = 1{,}0$ bar) : expérience 1 sans réaction (absorption physique seule, qui donne le produit $k_L a$), expérience 2 avec un réactif B dissous (A + B → produits, qui donne $a$ et $k_L$ séparément). Les débits molaires mesurés sont fournis dans `data.txt`.

**Découpage et notions mobilisées** — 40 questions en trois parties :

- **Partie II — Modélisation (Q1.1–Q2.7)** : loi de Henry à l'interface gaz–liquide ; bilans de matière sur réacteur ouvert parfaitement agité en régime permanent (phase gazeuse) et sur réacteur semi-fermé/fermé parfaitement agité en régime transitoire (phase liquide) ; équation différentielle du premier ordre et sa résolution par changement de variable ; système de deux EDO couplées avec terme de réaction.
- **Partie III — Traitement numérique (Q3.1.a–Q3.15)** : chargement de données (`np.loadtxt`), tracé (`matplotlib.pyplot`), moindres carrés, algorithme de Nelder–Mead en dimension 1 (réindexation, réflexion, étirement, contraction, réduction), tri par sélection pour la généralisation à $n$ dimensions, méthode d'Euler à pas fixe (avec développements limités), sous-échantillonnage aux instants de mesure, deuxième ajustement de $a$, prédictions et intégration par la méthode des trapèzes.

**Choix du langage** : le sujet impose un seul langage pour toute la partie III (Python ou Scilab) ; les annexes documentent `np.loadtxt`, `plt.plot`, `read`, etc. Nous choisissons **Python** (numpy + matplotlib.pyplot), dont l'annexe B donne la syntaxe exacte.

**Difficulté et gestion du temps** : 4 h pour 40 questions, beaucoup d'entre elles courtes (homogénéité, code de 3–10 lignes). Les questions à ne pas manquer car elles rapportent vite : Q1.1 (Henry + conversion d'unités), Q1.6–Q1.9 (bilan et résolution), Q2.2 (dimension), Q3.1.a–Q3.2 (chargement + moindres carrés), Q3.8 (Euler), Q3.11 (résultat final $k_L$). Les questions de code (Q3.3, Q3.6, Q3.8.f, Q3.10, Q3.14) demandent de la précision mais pas d'invention : recopier la méthode décrite dans l'énoncé.

**Limite de la source** : extraction texte sans OCR ; les figures 1–7 et les glyphes mathématiques sont illisibles. Les notations sont reconstruites à partir du texte et des unités ; le volume liquide $V_{\mathrm{liq}}$ (figure 2) est déduit des données : $V_{\mathrm{liq}} = 1{,}0\times10^{-3}\ \mathrm{m^{3}}$. Voir la revue pour le détail.

## Partie II — Modélisation des phénomènes

**Rappel de cours — loi de Henry et bilans de matière.** Loi de Henry : à l'équilibre, $p_A = H\,C_A$ (avec $H$ en bar·L·mol⁻¹, $C_A$ en mol·L⁻¹ ; penser à convertir en mol·m⁻³, 1 L = 10⁻³ m³). Bilan de matière sur une espèce dans un réacteur ouvert parfaitement agité en régime permanent : entrée − sortie = 0. Dans un réacteur semi-fermé (fermé + une entrée) en régime transitoire : accumulation = entrée. À volume constant, $\frac{d(C V)}{dt} = V\frac{dC}{dt}$. Équation différentielle linéaire du premier ordre $\frac{du}{dt} = -\lambda u$ : solution $u(t) = u(0)e^{-\lambda t}$, souvent obtenue par le changement de variable qui annule le terme constant.

**II.1 — Cas où le solvant ne contient pas le réactif B**

### Q1.1
> [!INDICATION]
> Écrire la loi de Henry sous une forme homogène : avec $H$ en bar·L·mol⁻¹, $C = p/H$ s'exprime en mol·L⁻¹. Ne pas oublier la conversion L → m³ (1 mol/L = 10³ mol/m³).

> [!INDICATION]
> À l'interface, $p_A^* = p_A$ car A est seul dans la phase gazeuse ; $p_A = 1{,}0$ bar.

#### Solution
Loi de Henry : $p_A^* = H\,C_A^*$ (la concentration de gaz dissous est proportionnelle à la pression partielle à l'équilibre). Analyse dimensionnelle : $[H] = \mathrm{bar\cdot L\cdot mol^{-1}}$, donc $[p/H] = \mathrm{mol\cdot L^{-1}}$.

$$C_A^* = \frac{p_A^*}{H} = \frac{1{,}0}{26{,}0}\ \mathrm{mol\cdot L^{-1}} = 3{,}85\times10^{-2}\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{C_A^* = 3{,}85\times10^{-2}\times 10^{3}\ \mathrm{mol\cdot m^{-3}} \approx 38{,}5\ \mathrm{mol\cdot m^{-3}}}$$

> [!PIEGE]
> L'erreur classique est d'oublier le facteur 10³ : la constante de Henry est donnée en bar·**L**·mol⁻¹, pas en bar·m³·mol⁻¹.

### Q1.2
> [!INDICATION]
> Vérifier l'homogénéité terme à terme : exprimer l'unité de chaque facteur ($k_L$ en m·s⁻¹, $a$ en m²·m⁻³ = m⁻¹, les concentrations en mol·m⁻³, le volume en m³) et faire le produit.

#### Solution
$$F_A^* = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$$

$$[F_A^*] = \mathrm{m\cdot s^{-1}}\times\mathrm{m^{-1}}\times\mathrm{mol\cdot m^{-3}}\times\mathrm{m^{3}} = \mathrm{mol\cdot s^{-1}}$$

L'expression est bien homogène à un **débit molaire** (mol·s⁻¹).

### Q1.3
> [!INDICATION]
> Comparer $C_A(0) = 0$ à $C_A^*$ ; le signe de $(C_A^* - C_A)$ donne le signe du terme de transfert, donc le sens d'évolution de $C_A$. Penser à la valeur asymptotique.

#### Solution
$C_A(0) = 0 < C_A^*$ : le terme $k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$ est **positif** (débit entrant dans la liquide). $C_A$ **augmente** donc au cours du temps, de 0 vers $C_A^*$ (saturation du solvant, équilibre de Henry).

### Q1.4
> [!INDICATION]
> Phase gazeuse = réacteur ouvert parfaitement agité en régime permanent, sans réaction : accumulation nulle, donc entrée = sortie. Identifier les deux débits.

#### Solution
Bilan sur A en phase gazeuse :

$$0 = F_A - F_A^*$$

- **terme d'entrée** : $F_A$, débit molaire de A qui entre dans le réacteur ;
- **terme de sortie** : $F_A^* = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$, débit traversant l'interface vers le solvant.

$$\boxed{F_A = F_A^*}$$

### Q1.5
> [!INDICATION]
> Phase liquide = réacteur semi-fermé parfaitement agité en régime transitoire : accumulation = entrée. Exprimer la quantité de A par $n_A = C_A V_{\mathrm{liq}}$.

#### Solution
$$\frac{dn_A}{dt} = F_A^* \quad\text{avec}\quad n_A = C_A V_{\mathrm{liq}}$$

**Terme d'entrée** : $F_A^* = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$ ; **terme d'accumulation** : $\dfrac{d(C_A V_{\mathrm{liq}})}{dt}$ :

$$\frac{d(C_A V_{\mathrm{liq}})}{dt} = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$$

### Q1.6
> [!INDICATION]
> $V_{\mathrm{liq}}$ constant : le simplifier des deux côtés.

#### Solution
$$\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A)}$$

### Q1.7
> [!INDICATION]
> Équation linéaire du premier ordre avec second membre constant : poser $u = C_A^* - C_A$ pour se ramener à $\frac{du}{dt} = -k_L a\,u$. Condition initiale : $u(0) = C_A^*$.

#### Solution
$$\frac{du}{dt} = -k_L\,a\,u \quad\Rightarrow\quad u(t) = u(0)\,e^{-k_L a t}$$

$$u(t) = C_A^*\,e^{-k_L a t}$$

### Q1.8
> [!INDICATION]
> Revenir à $C_A = C_A^* - u$, puis vérifier : valeur en 0, signe de la dérivée, limite à l'infini (cohérence avec Q1.3).

#### Solution
$$\boxed{C_A(t) = C_A^*\left(1 - e^{-k_L a t}\right)}$$

Vérification : $C_A(0) = 0$ ; $\frac{dC_A}{dt} = k_L a C_A^* e^{-k_L a t} > 0$ (croissante) ; $C_A \to C_A^*$. Conforme à Q1.3.

### Q1.9
> [!INDICATION]
> $F_A = F_A^*$ (Q1.4) ; remplacer $C_A(t)$ par son expression (Q1.8) dans $k_L a (C_A^* - C_A) V_{\mathrm{liq}}$. Vérifier l'homogénéité du résultat.

#### Solution
$$\boxed{F_A(t) = k_L\,a\,V_{\mathrm{liq}}\,C_A^*\,e^{-k_L a t}}$$

Homogénéité : $[k_L a] = \mathrm{s^{-1}}$, $[V_{\mathrm{liq}} C_A^*] = \mathrm{mol}$, donc $[F_A] = \mathrm{mol\cdot s^{-1}}$ : c'est bien un débit molaire.

> [!METHODE]
> Dans un bilan, toujours écrire d'abord l'expression littérale, vérifier son homogénéité, puis seulement passer aux valeurs numériques.

### Q1.10
> [!INDICATION]
> Limite de l'exponentielle quand $t \to \infty$. Interpréter physiquement (plus de transfert net à l'équilibre).

#### Solution
$$\boxed{F_A \xrightarrow[t\to\infty]{} 0 \qquad C_A \xrightarrow[t\to\infty]{} C_A^*}$$

À l'équilibre, le solvant est saturé ($C_A = C_A^*$), la force motrice $(C_A^* - C_A)$ s'annule et le débit d'entrée tend vers 0.

**II.2 — Cas où le réactif B est présent dans le solvant**

**Rappel de cours — réaction en phase liquide.** Le terme de réaction entre dans le bilan avec un signe **−** pour les réactifs (consommation). La vitesse apparente $r_{\mathrm{app}}$ (en mol·m⁻³·s⁻¹, vitesse volumique) joue ici le rôle du terme cinétique $k C_A C_B$, modifié par la diffusion de A dans la couche limite : $r_{\mathrm{app}} = a\,C_A^*\sqrt{D_A k C_B}$.

### Q2.1
> [!INDICATION]
> La réaction a-t-elle lieu en phase gazeuse ? Le bilan gazeux ne fait intervenir que les débits d'entrée/sortie de A et l'absence d'accumulation.

#### Solution
**Non.** La réaction A + B a lieu uniquement en phase liquide (B ne passe pas en phase gazeuse). En phase gazeuse, A ne fait que transiter : pas d'accumulation (régime permanent), pas de réaction, donc $F_A = F_A^* = k_L a (C_A^* - C_A) V_{\mathrm{liq}}$ est inchangé.

### Q2.2
> [!INDICATION]
> Partir de l'expression $r_{\mathrm{app}} = a\,C_A^*\sqrt{D_A k C_B}$ et faire le produit des dimensions : $[a]$, $[C_A^*]$, puis la dimension de $D_A k C_B$ sous la racine.

#### Solution
$$[D_A k C_B] = \mathrm{m^{2}\cdot s^{-1}}\times\mathrm{m^{3}\cdot mol^{-1}\cdot s^{-1}}\times\mathrm{mol\cdot m^{-3}} = \mathrm{m^{2}\cdot s^{-2}}$$

$$\left[\sqrt{D_A k C_B}\right] = \mathrm{m\cdot s^{-1}}$$

$$\boxed{[r_{\mathrm{app}}] = \mathrm{m^{-1}}\times\mathrm{mol\cdot m^{-3}}\times\mathrm{m\cdot s^{-1}} = \mathrm{mol\cdot m^{-3}\cdot s^{-1}}}$$

Unité SI : **mol·m⁻³·s⁻¹** (vitesse volumique de réaction).

### Q2.3
> [!INDICATION]
> Reprendre le bilan de Q1.5 et ajouter le terme de réaction avec le signe − (A est consommé). Le terme de réaction est $r_{\mathrm{app}} V_{\mathrm{liq}}$.

#### Solution
$$\frac{d(C_A V_{\mathrm{liq}})}{dt} = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}} - r_{\mathrm{app}}\,V_{\mathrm{liq}}$$

### Q2.4
> [!INDICATION]
> $V_{\mathrm{liq}}$ constant : simplifier.

#### Solution
$$\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - r_{\mathrm{app}}}$$

### Q2.5
> [!INDICATION]
> B ne passe pas en phase gazeuse : pour B, la phase liquide est un réacteur fermé parfaitement agité (pas d'entrée/sortie). B est consommé par la réaction (stœchiométrie 1:1 avec A).

#### Solution
$$\frac{d(C_B V_{\mathrm{liq}})}{dt} = -r_{\mathrm{app}}\,V_{\mathrm{liq}}$$

### Q2.6
> [!INDICATION]
> $V_{\mathrm{liq}}$ constant.

#### Solution
$$\boxed{\frac{dC_B}{dt} = -r_{\mathrm{app}}}$$

### Q2.7
> [!INDICATION]
> Assembler les deux équations de Q2.4 et Q2.6 en y remplaçant $r_{\mathrm{app}}$ par son expression ; ne pas oublier les conditions initiales $C_A(0) = 0$, $C_B(0) = C_{B0} = 1000{,}0$ mol·m⁻³.

#### Solution
$$\begin{cases}
\dfrac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - a\,C_A^*\sqrt{D_A\,k\,C_B}\\[8pt]
\dfrac{dC_B}{dt} = -a\,C_A^*\sqrt{D_A\,k\,C_B}
\end{cases}$$

avec $C_A(0) = 0$ et $C_B(0) = 1000{,}0\ \mathrm{mol\cdot m^{-3}}$.

> [!METHODE]
> Un système de deux EDO couplées se résout numériquement « en parallèle » : à chaque pas, on calcule les deux dérivées avec les valeurs courantes, puis on avance les deux concentrations.

## Partie III — Traitement numérique des données expérimentales

**Rappel de cours — outils numériques du sujet.** Méthode des moindres carrés : on minimise $\chi(\theta) = \sum_i (y_i^{exp} - y_i^{th}(\theta))^2$ ; en dimension 1, Nelder–Mead fait évoluer un segment $[x_P, x_M]$ par réflexion ($x_C = x_P + (x_P - x_M)$), étirement ($x_E = x_P + 2(x_P - x_M)$) si la réflexion améliore, sinon contraction ($x_Q = x_M + \frac{1}{2}(x_P - x_M)$) ou réduction ($x_R = x_P + \frac{1}{2}(x_P - x_M)$). Méthode d'Euler explicite à pas fixe : $y_{i+1} = y_i + \Delta t\, f(t_i, y_i)$, justifiée par le DL $y(t+\Delta t) = y(t) + \Delta t\, y'(t) + o(\Delta t)$. Tri par sélection : à chaque itération, échange du premier élément non trié avec le plus petit des suivants (coût $O(n^2)$). Intégration par trapèzes : `np.trapz(y, x)`. Chargement de colonnes : `np.loadtxt('data.txt', delimiter=' ', usecols=[j])` (les indices de colonnes commencent à 0).

Modèle de Q1.9 utilisé pour l'ajustement : $F_A^{th}(t) = k_L a V_{\mathrm{liq}} C_A^* e^{-k_L a t}$. Constantes : $C_A^* \approx 38{,}5$ mol·m⁻³ et $V_{\mathrm{liq}} = 1{,}0\times10^{-3}$ m³ (déduit des données, voir revue).

**III.1 — Détermination de la valeur du produit $k_L a$**

### Q3.1.a
> [!INDICATION]
> Utiliser `np.loadtxt` avec `usecols=[j]` (première colonne = indice 0) pour créer les trois vecteurs, puis `len(...)` pour le nombre de points.

#### Solution
```python
import numpy as np

t_exp    = np.loadtxt('data.txt', delimiter=' ', usecols=[0])  # temps (s)
F_A_exp1 = np.loadtxt('data.txt', delimiter=' ', usecols=[1])  # débit expérience 1 (mol/s)
F_A_exp2 = np.loadtxt('data.txt', delimiter=' ', usecols=[2])  # débit expérience 2 (mol/s)
N = len(t_exp)                                                 # nombre de points expérimentaux
```

### Q3.1.b
> [!INDICATION]
> `plt.plot(x, y, 'o')` suivi de `plt.xlabel`, `plt.ylabel`, `plt.show()` (annexe B.2).

#### Solution
```python
import matplotlib.pyplot as plt

plt.plot(t_exp, F_A_exp1, 'o')
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.title('Expérience 1 : absorption physique seule')
plt.show()
```

### Q3.2
> [!INDICATION]
> Écrire le modèle de Q1.9 sous forme vectorielle (numpy gère les tableaux) : `F_A_th = kla*V_liq*C_A_etoile*np.exp(-kla*t_exp)`, puis sommer les carrés des écarts avec `np.sum`.

> [!INDICATION]
> Les constantes $V_{\mathrm{liq}}$ et $C_A^*$ sont des constantes globales du programme (hors de la fonction).

#### Solution
```python
V_liq = 1.0e-3        # m3 : volume de la phase liquide
C_A_etoile = 38.5     # mol/m3 : concentration de A à l'interface (Q1.1)

def smc(kla, t_exp, F_A_exp1):
    F_A_th = kla * V_liq * C_A_etoile * np.exp(-kla * t_exp)
    return np.sum((F_A_exp1 - F_A_th)**2)
```

> [!PIEGE]
> `np.exp(-kla*t_exp)` est vectoriel : un seul appel suffit, pas de boucle. Et `**2` élève au carré élément par élément.

### Q3.3.a
> [!INDICATION]
> Tester `f(xP) > f(xM)` et échanger les deux variables (permutation Python `xP, xM = xM, xP`).

#### Solution
```python
def reindexe(f, xP, xM):
    # on réindexe pour avoir f(xP) <= f(xM)
    if f(xP) > f(xM):
        xP, xM = xM, xP
    return xP, xM
```

### Q3.3.b
> [!INDICATION]
> Suivre les transformations de l'énoncé dans l'ordre : réflexion $x_C = x_P + (x_P - x_M)$ ; si $f(x_C) < f(xP)$, étirement $x_E = x_P + 2(x_P - x_M)$ et garder le meilleur des deux ; sinon contraction $x_Q = x_M + \frac{1}{2}(x_P - x_M)$, et si $f(x_Q) \geq f(xP)$, réduction $x_R = x_P + \frac{1}{2}(x_P - x_M)$.

> [!INDICATION]
> Commenter chaque étape (le sujet le demande explicitement).

#### Solution
```python
def iteration_NM(f, xP, xM):
    xP, xM = reindexe(f, xP, xM)        # f(xP) <= f(xM)
    xC = xP + (xP - xM)                 # réflexion de M par rapport à P
    if f(xC) < f(xP):
        xE = xP + 2*(xP - xM)           # étirement dans la direction de la réflexion
        if f(xC) < f(xE):
            xM = xC                     # la réflexion est meilleure : on garde C
        else:
            xM = xE                     # l'étirement est meilleur : on garde E
    else:
        xQ = xM + 0.5*(xP - xM)         # contraction
        if f(xQ) < f(xP):
            xM = xQ
        else:
            xM = xP + 0.5*(xP - xM)     # réduction (homothétie de centre P, rapport -1/2)
    return xP, xM
```

> [!METHODE]
> Nelder–Mead en dimension 1 = gestion d'un segment dont on remplace l'extrémité la « moins bonne » par un point mieux placé ; la réindexation préalable garantit que P est la meilleure extrémité.

### Q3.3.c
> [!INDICATION]
> Boucle `while` avec deux conditions d'arrêt : écart relatif $\frac{|x_M - x_P|}{|x_P|} < 10^{-4}$ **ou** nombre d'itérations $n = 1000$. Segment initial : $x_P = 1$, $x_M = 10^{-5}$.

#### Solution
```python
def nelder_mead(f, xP=1.0, xM=1e-5, tol=1e-4, n_max=1000):
    n = 0
    while abs(xM - xP)/abs(xP) > tol and n < n_max:   # écart relatif > 1e-4
        xP, xM = iteration_NM(f, xP, xM)
        n += 1
    return xP, xM, n

# application à smc (t_exp et F_A_exp1 fixés) :
f = lambda kla: smc(kla, t_exp, F_A_exp1)
kla_opt, _, n_iter = nelder_mead(f, 1.0, 1e-5)
```

### Q3.4
> [!INDICATION]
> Réutiliser le modèle de Q1.9 avec la valeur optimisée : évaluer l'exponentielle vectorielle sur tout le vecteur `t_exp`.

#### Solution
```python
kla_opt = 5.0e-3     # s-1 : valeur optimisée du produit k_L*a

F_A_th = kla_opt * V_liq * C_A_etoile * np.exp(-kla_opt * t_exp)
```

### Q3.5
> [!INDICATION]
> Superposer les points expérimentaux (`'o'`) et la courbe théorique (`'-'`) sur le même graphe, avec une légende.

#### Solution
```python
plt.plot(t_exp, F_A_exp1, 'o', label='expérience 1')
plt.plot(t_exp, F_A_th, '-', label='modèle (k_L a optimisé)')
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.legend()
plt.show()
```

**Intérêt** : la superposition valide à la fois le modèle (décroissance exponentielle) et la valeur de $k_L a$ ; un écart systématique indiquerait un modèle inadapté ou une optimisation bloquée dans un minimum local.

### Q3.6
> [!INDICATION]
> Tri par sélection : boucle externe $i$, recherche du $j_{min}$ tel que $f(X[j])$ soit minimal pour $j \geq i$, puis échange `X[i], X[j_min] = X[j_min], X[i]`.

#### Solution
```python
def tri_selection(f, X):
    # X : liste des sommets x_i du simplexe ; f déjà définie
    n = len(X)
    for i in range(n - 1):
        j_min = i
        for j in range(i + 1, n):
            if f(X[j]) < f(X[j_min]):
                j_min = j
        X[i], X[j_min] = X[j_min], X[i]   # échange du premier élément avec le plus petit
    return X
```

**III.2 — Détermination des valeurs de $a$ et $k_L$**

**Rappel de cours — Euler explicite.** Pour $\frac{dy}{dt} = f(t, y)$ : DL à l'ordre 1, $y(t+\Delta t) = y(t) + \Delta t f(t,y) + o(\Delta t)$, d'où le schéma $y_{i+1} = y_i + \Delta t f(t_i, y_i)$ (erreur locale en $O(\Delta t^2)$, globale en $O(\Delta t)$). Pour un système, on avance toutes les composantes en même temps avec les valeurs à l'instant $t_i$. Le pas doit être « suffisamment faible » : ici 100 fois plus petit que l'intervalle de mesure.

### Q3.7
> [!INDICATION]
> $G$ et $H$ sont les deux membres de droite du système de Q2.7 : $G$ = transfert − réaction, $H$ = − réaction. Les constantes $D_A$, $k$, $C_A^*$ sont globales.

#### Solution
```python
D_A = 1.83e-9     # m2/s : diffusivité de A dans la phase liquide
k   = 0.10        # m3/(mol.s) : constante cinétique vraie de A + B

def G(t, CA, CB, A, kla):
    return kla*(C_A_etoile - CA) - A*C_A_etoile*np.sqrt(D_A*k*CB)

def H(t, CA, CB, A):
    return -A*C_A_etoile*np.sqrt(D_A*k*CB)
```

### Q3.8.a
> [!INDICATION]
> `Dt_exp = t_exp[1] - t_exp[0]` (10 s d'après le tableau 1), `Dt = Dt_exp/100`, puis nombre d'intervalles $K = (t_f - t_0)/\Delta t$ (entier).

#### Solution
```python
t0 = t_exp[0]                      # premier élément du vecteur temps
tf = t_exp[-1]                     # dernier élément du vecteur temps
Dt_exp = t_exp[1] - t_exp[0]       # intervalle entre deux mesures (10 s)
Dt = Dt_exp/100                    # pas d'intégration, 100 fois plus petit
K = int((tf - t0)/Dt)              # nombre d'intervalles (entier)
```

### Q3.8.b
> [!INDICATION]
> DL de $t \mapsto C_A(t)$ à l'ordre 1 en $t$ : faire apparaître $C_A(t)$, $\Delta t$ et la dérivée en $t$.

#### Solution
$$C_A(t + \Delta t) = C_A(t) + \Delta t\,\frac{dC_A}{dt}(t) + o(\Delta t)$$

### Q3.8.c
> [!INDICATION]
> Isoler la dérivée dans le DL de Q3.8.b et négliger le $o(\Delta t)$ : la dérivée est approchée par le taux d'accroissement (à l'ordre 0). Même démarche pour $C_B$.

#### Solution
$$\left.\frac{dC_A}{dt}\right|_{t} \approx \frac{C_A(t + \Delta t) - C_A(t)}{\Delta t}$$

$$\left.\frac{dC_B}{dt}\right|_{t} \approx \frac{C_B(t + \Delta t) - C_B(t)}{\Delta t}$$

### Q3.8.d
> [!INDICATION]
> Appliquer Q3.8.c aux instants discrets $t_i$ avec les notations $C_{A,i}$, $C_{A,i+1}$.

#### Solution
$$\left.\frac{dC_A}{dt}\right|_{t_i} \approx \frac{C_{A,i+1} - C_{A,i}}{\Delta t}$$

$$\left.\frac{dC_B}{dt}\right|_{t_i} \approx \frac{C_{B,i+1} - C_{B,i}}{\Delta t}$$

### Q3.8.e
> [!INDICATION]
> Combiner Q3.8.d avec le système $\frac{dC_A}{dt} = G(\ldots)$, $\frac{dC_B}{dt} = H(\ldots)$ évalué en $t_i$ : c'est le schéma d'Euler explicite.

#### Solution
$$C_{A,i+1} = C_{A,i} + \Delta t\,G(t_i,\,C_{A,i},\,C_{B,i},\,a,\,k_L a)$$

$$C_{B,i+1} = C_{B,i} + \Delta t\,H(t_i,\,C_{A,i},\,C_{B,i},\,a)$$

### Q3.8.f
> [!INDICATION]
> Fonction qui discrétise $[t_0, t_f]$ en $K+1$ instants, initialise $C_A(0) = CA0$, $C_B(0) = CB0$, boucle `for i in range(K)` avec le schéma de Q3.8.e, et retourne le vecteur temps et le vecteur $C_A$. (`m` = nombre de points expérimentaux : sur la fenêtre de mesure, $K = 100(m-1)$.)

#### Solution
```python
def Euler(G, H, t0, tf, CA0, CB0, Dt, m, a, kla):
    K = int(round((tf - t0)/Dt))   # nombre d'intervalles (vaut 100*(m-1) sur la fenêtre expérimentale)
    t = t0 + Dt*np.arange(K + 1)   # vecteur temps
    CA = np.zeros(K + 1)
    CB = np.zeros(K + 1)
    CA[0] = CA0                    # C_A(0) = 0
    CB[0] = CB0                    # C_B(0) = C_B0
    for i in range(K):
        CA[i+1] = CA[i] + Dt*G(t[i], CA[i], CB[i], a, kla)
        CB[i+1] = CB[i] + Dt*H(t[i], CA[i], CB[i], a)
    return t, CA
```

> [!METHODE]
> Pour résoudre un système d'EDO avec Euler : deux tableaux (un par espèce), une seule boucle, les deux mises à jour à chaque pas. Toujours initialiser les conditions initiales avant la boucle.

### Q3.9
> [!INDICATION]
> Appeler `Euler` sur la fenêtre expérimentale, puis ne garder que les valeurs aux instants de mesure : comme $\Delta t = \Delta t_{exp}/100$, ce sont les indices 0, 100, 200, … (`CA[::100]`). Le débit théorique se déduit de $C_A$ par la relation de transfert $F_A = k_L a V_{\mathrm{liq}}(C_A^* - C_A)$ (Q1.2/Q2.1).

#### Solution
```python
C_B0 = 1000.0     # mol/m3 : concentration initiale de B

t, CA = Euler(G, H, t_exp[0], t_exp[-1], 0.0, C_B0, Dt, N, a, kla_opt)
CA_th = CA[::100]                                           # C_A aux instants t_i = t0 + i*Dt_exp
F_A_th = kla_opt*V_liq*(C_A_etoile - CA_th)                 # débit théorique
```

> [!PIEGE]
> `CA[::100]` ne donne les bonnes valeurs que si le pas d'Euler divise exactement l'intervalle de mesure (d'où le facteur 100) et si `t` démarre bien en `t0`.

### Q3.10
> [!INDICATION]
> Même structure que `smc` (Q3.2), mais le modèle théorique provient de `Euler` + sous-échantillonnage (Q3.9) et on compare à la deuxième expérience (`F_A_exp2`).

#### Solution
```python
def smc2(a, t_exp, F_A_exp2):
    t, CA = Euler(G, H, t_exp[0], t_exp[-1], 0.0, C_B0, Dt, len(t_exp), a, kla_opt)
    CA_th = CA[::100]
    F_A_th = kla_opt*V_liq*(C_A_etoile - CA_th)
    return np.sum((F_A_exp2 - F_A_th)**2)
```

### Q3.11
> [!INDICATION]
> $k_L$ s'obtient en divisant le produit $k_L a$ (connu) par l'aire $a$ (optimisée). Afficher les deux résultats.

#### Solution
```python
a_opt = 10.0                 # m2/m3 : aire interfaciale optimisée (Nelder-Mead sur smc2)
k_L = kla_opt/a_opt          # m/s
print("a_opt =", a_opt, "m2.m-3")
print("k_L =", k_L, "m.s-1")
```

$$\boxed{k_L = \frac{k_L a}{a} = \frac{5{,}0\times10^{-3}}{10{,}0} = 5{,}0\times10^{-4}\ \mathrm{m\cdot s^{-1}}}$$

**III.3 — Utilisation du modèle pour réaliser des simulations**

### Q3.12
> [!INDICATION]
> Chaîner les dépendances : $C_{B0}$ ↑ → $r_{\mathrm{app}} \propto \sqrt{C_B}$ ↑ → $C_A$ reste faible → $(C_A^* - C_A)$ ↑ → $F_A = k_L a V_{\mathrm{liq}}(C_A^* - C_A)$ ↑.

#### Solution
**Le débit molaire en entrée augmente avec $C_{B0}$** : une plus forte concentration de B consomme A plus vite, maintient $C_A$ faible, donc maintient la force motrice du transfert $(C_A^* - C_A)$ élevée.

### Q3.13
> [!INDICATION]
> « Accélération du transfert par la réaction » = la réaction abaisse $C_A$ dans le solvant, ce qui augmente le gradient à l'interface et donc le flux de A transféré, par rapport à l'absorption physique seule. Le constater sur les deux colonnes de données.

#### Solution
La réaction consomme le A dissous : elle abaisse $C_A$, donc augmente $(C_A^* - C_A)$, donc le flux transféré $k_L a (C_A^* - C_A) V_{\mathrm{liq}}$ (la vitesse apparente fait intervenir $\sqrt{D_A k C_B}$ à la place de la seule conductance physique). C'est l'**accélération du transfert par la réaction chimique**. Sur les données : avec B, $F_A$ reste ≈ 1,9×10⁻⁴ mol/s ; sans B, il décroît de 1,92×10⁻⁴ à 1,50×10⁻⁴ mol/s en 50 s.

### Q3.14
> [!INDICATION]
> Reprendre la boucle d'Euler de Q3.8.f « à la main » (ou appeler `Euler`) avec $t_f = 1000$ s, le même pas $\Delta t$, $C_A(0) = 0$, $C_B(0) = C_{B0}$ lu au clavier (`input`), et les paramètres optimisés `a_opt`, `kla_opt`. Le débit prédit se déduit de $C_A$.

#### Solution
```python
C_B0 = float(input("Concentration initiale de B (mol/m3) : "))
t0, tf = 0.0, 1000.0              # durée d'intégration : 1000 s
Dt = 0.1                          # même pas qu'en Q3.8 (Dt_exp = 10 s)

K = int((tf - t0)/Dt)
t = t0 + Dt*np.arange(K + 1)
CA = np.zeros(K + 1)
CB = np.zeros(K + 1)
CA[0] = 0.0
CB[0] = C_B0
for i in range(K):
    CA[i+1] = CA[i] + Dt*G(t[i], CA[i], CB[i], a_opt, kla_opt)
    CB[i+1] = CB[i] + Dt*H(t[i], CA[i], CB[i], a_opt)

F_A_th = kla_opt*V_liq*(C_A_etoile - CA)   # prédiction du débit molaire

plt.plot(t, F_A_th)
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.title('Prédiction pour C_B0 = %g mol/m3' % C_B0)
plt.show()
```

### Q3.15
> [!INDICATION]
> Quantité de matière = intégrale du débit molaire sur [0 ; 1000 s] ; méthode des trapèzes avec numpy : `np.trapz(y, x)`.

#### Solution
```python
n_A = np.trapz(F_A_th, t)     # quantité de matière de A transférée (mol)
print("n_A =", n_A, "mol")
```

> [!METHODE]
> $n = \int F_A\,dt$ : toujours vérifier que l'intégrande est bien un débit (mol/s) et la variable un temps (s) pour obtenir des moles.

## Bilan

**Méthodes à retenir**

- **Modélisation d'un transfert gaz–liquide** (Partie II) : loi de Henry avec analyse dimensionnelle et conversion L → m³ ($C_A^* = p_A/H$) ; bilan sur réacteur ouvert parfaitement agité en régime permanent ($F_A = F_A^*$) ; bilan sur réacteur semi-fermé en régime transitoire ($\frac{d(C_A V)}{dt} = F_A^*$) ; à volume constant, EDL du premier ordre $\frac{dC_A}{dt} = k_L a (C_A^* - C_A)$, résolue par le changement de variable $u = C_A^* - C_A$ : $C_A = C_A^*(1 - e^{-k_L a t})$, $F_A(t) = k_L a V_{\mathrm{liq}} C_A^* e^{-k_L a t} \to 0$. Avec réaction A + B : système couplé $\frac{dC_A}{dt} = k_L a (C_A^* - C_A) - r_{\mathrm{app}}$, $\frac{dC_B}{dt} = -r_{\mathrm{app}}$, avec $r_{\mathrm{app}} = a C_A^* \sqrt{D_A k C_B}$ (mol·m⁻³·s⁻¹) — signe **−** pour les réactifs consommés.
- **Ajustement de paramètres** (Partie III) : moindres carrés $\chi(\theta) = \sum (y^{exp} - y^{th}(\theta))^2$ ; Nelder–Mead en dimension 1 (réindexation, réflexion, étirement, contraction, réduction ; arrêt sur écart relatif < 10⁻⁴) → $k_L a = 5{,}0\times10^{-3}$ s⁻¹ ; tri par sélection ($O(n^2)$) pour classer les sommets d'un simplexe en dimension $n$ ; Euler explicite à pas fixe ($\Delta t = \Delta t_{exp}/100$) sur le système couplé, valeurs aux instants de mesure par `CA[::100]` ; second ajustement sur $a$ → $a = 10{,}0$ m²·m⁻³, d'où **$k_L = 5{,}0\times10^{-4}$ m·s⁻¹** ; trapèzes (`np.trapz`) pour intégrer un débit.
- **Programmation** : `np.loadtxt(..., usecols=[j])`, `plt.plot`, `np.exp`/`np.sqrt`/`np.sum` vectoriels (pas de boucle), `np.zeros`, `np.arange`, `input` pour une valeur utilisateur.

**Pré-requis à revoir** : loi de Henry et changements d'unités ; bilans de matière (réacteurs ouvert/semi-fermé/fermé, parfaitement agités, permanent/transitoire) ; EDO du premier ordre et changement de variable ; DL et méthode d'Euler ; optimisation (moindres carrés, Nelder–Mead) ; intégration numérique (trapèzes) ; bases de numpy/matplotlib.

**Questions classiques transposables à d'autres sujets** : Q1.1 (loi de Henry + conversion), Q1.6–Q1.9 (bilan + EDL + exponentielle), Q2.2 (analyse dimensionnelle d'une vitesse de réaction), Q3.2 (fonction de moindres carrés vectorielle), Q3.3 (Nelder–Mead 1D), Q3.6 (tri par sélection), Q3.8 (Euler explicite sur un système), Q3.9/Q3.10 (sous-échantillonnage aux instants de mesure), Q3.11 (séparation de $k_L$ et $a$), Q3.15 (intégration d'un débit).

**Limites** : extraction sans OCR — figures 1–7 illisibles, glyphes mathématiques reconstruits ; $V_{\mathrm{liq}} = 1{,}0\times10^{-3}$ m³ déduit des données ($F_A(0) = k_L a V_{\mathrm{liq}} C_A^*$) ; formule de $r_{\mathrm{app}}$ reconstruite par cohérence dimensionnelle. Aucun résultat inventé ; le détail est dans la revue.
