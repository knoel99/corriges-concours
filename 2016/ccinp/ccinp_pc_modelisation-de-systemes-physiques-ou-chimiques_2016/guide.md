# CCINP PC — Modélisation de systèmes physiques ou chimiques 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d7ec12b4fdd2756d8f27d7b98e139e72ef4c574c#diff-ba06380549852b7664f629ac71e7690c66e5cc29ae04804eebb4144adb99d129) |

## Présentation du sujet

Épreuve spécifique de la filière PC (code PCMS006), session 2016, jeudi 5 mai 2016, 8 h – 12 h, **calculatrices autorisées**. Le sujet (16 pages, dont deux annexes de fonctions Scilab/Python) s'intitule « Détermination du coefficient de transfert d'un polluant dans une colonne d'absorption ». En industrie, on épure un gaz pollué (ex. CO₂ des fumées) dans une colonne d'absorption où le polluant A est transféré du gaz vers un solvant liquide ; pour dimensionner la colonne, il faut connaître la conductance de transfert $k_L$ (en m·s⁻¹). Comme sa mesure directe en colonne est difficile, on la détermine en deux expériences de laboratoire dans un **réacteur biphasique gaz–liquide** alimenté à débit variable de A de façon à maintenir la pression de la phase gazeuse constante (A seul gaz, donc $p_A = 1{,}0$ bar) : expérience 1 sans réaction (absorption physique seule, qui donne le produit $k_L a$), expérience 2 avec un réactif B dissous (A + B → produits, qui donne $a$ et $k_L$ séparément). Les débits molaires mesurés sont fournis dans `data.txt`.

**Découpage et notions mobilisées** — La partie I présente le problème. Les 40 questions se répartissent entre les parties II et III.

- **Partie II — Modélisation (Q1.1–Q2.7)** : loi de Henry à l'interface gaz–liquide ; bilans de matière sur réacteur ouvert parfaitement agité en régime permanent (phase gazeuse) et sur réacteur semi-fermé/fermé parfaitement agité en régime transitoire (phase liquide) ; équation différentielle du premier ordre et sa résolution par changement de variable ; système de deux EDO couplées avec terme de réaction.
- **Partie III — Traitement numérique (Q3.1.a–Q3.15)** : chargement de données (`np.loadtxt`), tracé (`matplotlib.pyplot`), moindres carrés, algorithme de Nelder–Mead en dimension 1 (réindexation, réflexion, étirement, contraction, réduction), tri par sélection pour la généralisation à $p$ dimensions, méthode d'Euler à pas fixe (avec développements limités), sous-échantillonnage aux instants de mesure, deuxième ajustement de $a$, prédictions et intégration par la méthode des trapèzes.

**Choix du langage** : le sujet impose un seul langage pour toute la partie III (Python ou Scilab) ; les annexes documentent `np.loadtxt`, `plt.plot`, `read`, etc. Nous choisissons **Python** (numpy + matplotlib.pyplot), dont l'annexe B donne la syntaxe exacte.

**Difficulté et gestion du temps** : 4 h pour 40 questions, beaucoup d'entre elles courtes (homogénéité, code de 3–10 lignes). Les bilans de Q1.6–Q1.9 et Q2.7 servent dans toute la partie III. Pour les questions de code, réserver du temps à la vérification des indices et des conditions d'arrêt. Le sujet demande de définir des fonctions uniquement lorsqu'il le précise.

Les figures 2 et 5 donnent le même volume liquide pour les deux expériences, $V_{\mathrm{liq}} = 1{,}0\ \mathrm{L} = 1{,}0\times10^{-3}\ \mathrm{m^3}$.

## Partie II — Modélisation des phénomènes

**Rappel de cours — loi de Henry et bilans de matière.** Loi de Henry : à l'équilibre, $p_A = H\,C_A$ (avec $H$ en bar·L·mol⁻¹, $C_A$ en mol·L⁻¹ ; penser à convertir en mol·m⁻³, 1 L = 10⁻³ m³). Sans réaction, dans un réacteur ouvert en régime permanent, l'entrée compense la sortie. Dans un réacteur semi-fermé sans réaction ni sortie, l'accumulation est égale à l'entrée. À volume constant, $\frac{d(C V)}{dt} = V\frac{dC}{dt}$. Équation différentielle linéaire du premier ordre $\frac{du}{dt} = -\lambda u$ : solution $u(t) = u(0)e^{-\lambda t}$, souvent obtenue par le changement de variable qui annule le terme constant.

**II.1 — Cas où le solvant ne contient pas le réactif B**

### Q1.1
> [!INDICATION]
> Écrire la loi de Henry sous une forme homogène : avec $H$ en bar·L·mol⁻¹, $C = p/H$ s'exprime en mol·L⁻¹. Ne pas oublier la conversion L → m³ (1 mol/L = 10³ mol/m³).

> [!INDICATION]
> À l'interface, $p_A^* = p_A$ car A est seul dans la phase gazeuse ; $p_A = 1{,}0$ bar.

#### Solution
Loi de Henry : $p_A^* = H\,C_A^*$ (la concentration de gaz dissous est proportionnelle à la pression partielle à l'équilibre). Analyse dimensionnelle : $[H] = \mathrm{bar\cdot L\cdot mol^{-1}}$, donc $[p/H] = \mathrm{mol\cdot L^{-1}}$.

$$
\begin{aligned}
C_A^* &= \frac{p_A^*}{H}\\
      &= \frac{1{,}0}{26{,}0}\ \mathrm{mol\cdot L^{-1}}\\
      &= \frac{1000}{26}\ \mathrm{mol\cdot m^{-3}}
\end{aligned}
$$

$$\boxed{C_A^* \approx 38{,}5\ \mathrm{mol\cdot m^{-3}}}$$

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
$C_A(0) = 0 < C_A^*$ : le terme $k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$ est **positif** (débit entrant dans la phase liquide). $C_A$ **augmente** donc au cours du temps, de 0 vers $C_A^*$ (saturation du solvant, équilibre de Henry). Le débit de transfert reste positif tant que $C_A < C_A^*$ et tend vers zéro.

### Q1.4
> [!INDICATION]
> Identifier ce qui entre dans le gaz et ce qui en sort. Que devient le terme d'accumulation en régime permanent ?

#### Solution
Dans le gaz, A ne réagit pas et son accumulation est nulle en régime permanent. Son bilan s'écrit

$$0 = F_A - F_A^*$$

- **terme d'entrée** : $F_A$, débit molaire de A qui entre dans le réacteur ;
- **terme de sortie** : $F_A^* = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$, débit traversant l'interface vers le solvant.

$$\boxed{F_A = F_A^*}$$

### Q1.5
> [!INDICATION]
> Exprimer la quantité de A dissous en fonction de la concentration et du volume avant d'écrire le bilan.

#### Solution
La quantité de A dissous vaut $n_A = C_A V_{\mathrm{liq}}$. En l'absence de réaction et de sortie, tout le débit entrant s'accumule.

$$\frac{dn_A}{dt} = F_A^*$$

**Terme d'entrée** : $F_A^* = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$ ; **terme d'accumulation** : $\dfrac{d(C_A V_{\mathrm{liq}})}{dt}$ :

$$\frac{d(C_A V_{\mathrm{liq}})}{dt} = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$$

### Q1.6
> [!INDICATION]
> $V_{\mathrm{liq}}$ constant : le simplifier des deux côtés.

#### Solution
À volume constant, on sort $V_{\mathrm{liq}}$ de la dérivée de Q1.5 et on divise le bilan par ce volume.

$$\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A)}$$

### Q1.7
> [!INDICATION]
> Chercher l'écart à la concentration d'équilibre. Quelle est sa valeur initiale ?

#### Solution
Comme $C_A^*$ est constante, $u=C_A^*-C_A$ vérifie $u'=-C_A'$ et $u(0)=C_A^*$. La question Q1.6 donne

$$\frac{du}{dt} = -k_L\,a\,u.$$

La solution est donc

$$u(t) = C_A^*\,e^{-k_L a t}.$$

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
On remplace $C_A$ dans le bilan gazeux de Q1.4 par la solution de Q1.8.

$$\boxed{F_A(t) = k_L\,a\,V_{\mathrm{liq}}\,C_A^*\,e^{-k_L a t}}$$

L'exposant $-k_L a t$ est sans dimension puisque $[k_L a] = \mathrm{s^{-1}}$. De plus, $[V_{\mathrm{liq}} C_A^*] = \mathrm{mol}$, donc $[F_A] = \mathrm{mol\cdot s^{-1}}$ : c'est bien un débit molaire.

> [!METHODE]
> Dans un bilan, toujours écrire d'abord l'expression littérale, vérifier son homogénéité, puis seulement passer aux valeurs numériques.

### Q1.10
> [!INDICATION]
> Étudier la limite du facteur exponentiel de Q1.8 et Q1.9. Que devient l'écart à la saturation ?

#### Solution
$$\boxed{F_A \xrightarrow[t\to\infty]{} 0 \qquad C_A \xrightarrow[t\to\infty]{} C_A^*}$$

À l'équilibre, le solvant est saturé ($C_A = C_A^*$), la force motrice $(C_A^* - C_A)$ s'annule et le débit d'entrée tend vers 0.

**II.2 — Cas où le réactif B est présent dans le solvant**

**Rappel de cours — réaction en phase liquide.** Le terme de réaction entre dans le bilan avec un signe **−** pour les réactifs (consommation). La vitesse apparente $r_{\mathrm{app}}$ (en mol·m⁻³·s⁻¹, vitesse volumique) joue ici le rôle du terme cinétique $k C_A C_B$, modifié par la diffusion de A dans la couche limite : $r_{\mathrm{app}} = a\,C_A^*\sqrt{D_A k C_B}$.

### Q2.1
> [!INDICATION]
> Dans quelle phase la réaction a-t-elle lieu ? Le gaz peut-il accumuler du polluant ?

#### Solution
**Non.** La réaction A + B a lieu uniquement en phase liquide (B ne passe pas en phase gazeuse). En phase gazeuse, A ne fait que transiter : pas d'accumulation (régime permanent), pas de réaction, donc la relation $F_A = F_A^* = k_L a (C_A^* - C_A) V_{\mathrm{liq}}$ reste valable. La réaction modifie l'évolution de $C_A$ et ainsi celle du débit.

### Q2.2
> [!INDICATION]
> Partir de l'expression $r_{\mathrm{app}} = a\,C_A^*\sqrt{D_A k C_B}$ et faire le produit des dimensions : $[a]$, $[C_A^*]$, puis la dimension de $D_A k C_B$ sous la racine.

#### Solution
$$[D_A k C_B] = \mathrm{m^{2}\cdot s^{-1}}\times\mathrm{m^{3}\cdot mol^{-1}\cdot s^{-1}}\times\mathrm{mol\cdot m^{-3}} = \mathrm{m^{2}\cdot s^{-2}}$$

$$\left[\sqrt{D_A k C_B}\right] = \mathrm{m\cdot s^{-1}}$$

$$\boxed{[r_{\mathrm{app}}] = \mathrm{m^{-1}}\times\mathrm{mol\cdot m^{-3}}\times\mathrm{m\cdot s^{-1}} = \mathrm{mol\cdot m^{-3}\cdot s^{-1}}}$$

La dimension est celle d'une quantité de matière par unité de volume et de temps, $\mathsf{N}\,\mathsf{L}^{-3}\,\mathsf{T}^{-1}$. L'unité SI de cette vitesse volumique est **mol·m⁻³·s⁻¹**.

### Q2.3
> [!INDICATION]
> Reprendre Q1.5. Quel volume associer à la vitesse volumique et quel signe choisir pour un réactif ?

#### Solution
La réaction consomme A au débit $r_{\mathrm{app}}V_{\mathrm{liq}}$. On le retranche du débit transféré.

$$\frac{d(C_A V_{\mathrm{liq}})}{dt} = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}} - r_{\mathrm{app}}\,V_{\mathrm{liq}}$$

### Q2.4
> [!INDICATION]
> $V_{\mathrm{liq}}$ constant : simplifier.

#### Solution
Le volume est constant. On peut donc diviser le bilan de Q2.3 par ce volume.

$$\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - r_{\mathrm{app}}}$$

### Q2.5
> [!INDICATION]
> Examiner les échanges de B avec le gaz et les coefficients stœchiométriques de la réaction.

#### Solution
B ne traverse pas l'interface. Seule la réaction modifie sa quantité, en consommant une mole de B par mole de A.

$$\frac{d(C_B V_{\mathrm{liq}})}{dt} = -r_{\mathrm{app}}\,V_{\mathrm{liq}}$$

### Q2.6
> [!INDICATION]
> $V_{\mathrm{liq}}$ constant.

#### Solution
En divisant le bilan de Q2.5 par le volume constant, on obtient

$$\boxed{\frac{dC_B}{dt} = -r_{\mathrm{app}}}$$

### Q2.7
> [!INDICATION]
> Assembler les deux équations de Q2.4 et Q2.6 en y remplaçant $r_{\mathrm{app}}$ par son expression ; ne pas oublier les conditions initiales $C_A(0) = 0$, $C_B(0) = C_{B0} = 1000{,}0$ mol·m⁻³.

#### Solution
$$
\begin{cases}
\dfrac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - a\,C_A^*\sqrt{D_A\,k\,C_B}\\[8pt]
\dfrac{dC_B}{dt} = -a\,C_A^*\sqrt{D_A\,k\,C_B}
\end{cases}
$$

avec $C_A(0) = 0$ et $C_B(0) = 1000{,}0\ \mathrm{mol\cdot m^{-3}}$.

> [!METHODE]
> Un système de deux EDO couplées se résout numériquement « en parallèle » : à chaque pas, on calcule les deux dérivées avec les valeurs courantes, puis on avance les deux concentrations.

## Partie III — Traitement numérique des données expérimentales

**Rappel de cours — outils numériques du sujet.** Les moindres carrés consistent à minimiser $S(\theta) = \sum_i (y_i^{exp} - y_i^{th}(\theta))^2$. En dimension 1, Nelder–Mead fait évoluer le segment $[MN]$. Après réindexation, $f(x_M)\leq f(x_N)$. La figure 6 montre la réflexion, l'étirement et les deux contractions possibles.

Le tri par sélection échange le premier élément de la partie non triée avec le plus petit de cette partie. Pour $p+1$ sommets, il effectue $p(p+1)/2$ comparaisons. La méthode d'Euler explicite utilise le schéma $y_{i+1} = y_i + \Delta t\, f(t_i, y_i)$, justifié par le développement limité de Q3.8. Pour les trapèzes, on multiplie la durée de chaque intervalle par la moyenne des deux débits aux extrémités.

La commande `np.loadtxt('data.txt', usecols=[j])` lit une colonne. Les indices commencent à 0.

Modèle de Q1.9 utilisé pour l'ajustement : $F_A^{th}(t) = k_L a V_{\mathrm{liq}} C_A^* e^{-k_L a t}$. Constantes : $C_A^* \approx 38{,}5$ mol·m⁻³ et $V_{\mathrm{liq}} = 1{,}0\times10^{-3}$ m³ (figures 2 et 5).

**III.1 — Détermination de la valeur du produit $k_L a$**

### Q3.1.a
> [!INDICATION]
> Consulter l'annexe B.1. Quel est l'indice de la première colonne ? La taille de chaque vecteur donne le nombre de mesures.

#### Solution
```python
import numpy as np

# Par défaut, un ou plusieurs espaces séparent les colonnes.
t_exp = np.loadtxt('data.txt', usecols=[0])    # temps (s)
Fa_exp1 = np.loadtxt('data.txt', usecols=[1])  # débit sans réaction (mol/s)
Fa_exp2 = np.loadtxt('data.txt', usecols=[2])  # débit avec réaction (mol/s)
n = len(t_exp)                                # nombre de mesures
```

### Q3.1.b
> [!INDICATION]
> Repérer dans l'annexe B.2 les commandes de tracé et d'affichage. Identifier la colonne correspondant à l'expérience sans B.

#### Solution
```python
import matplotlib.pyplot as plt

plt.plot(t_exp, Fa_exp1, 'o')
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.title('Expérience 1 : absorption physique seule')
plt.show()
```

### Q3.2
> [!INDICATION]
> Reprendre le débit de Q1.9 sur l'ensemble des temps de mesure. Dans quel ordre effectuer la soustraction, le passage au carré et la somme ?

#### Solution
```python
V_liq = 1.0e-3        # m3 : volume de la phase liquide
C_A_etoile = 1000.0 / 26.0   # mol/m3, sans arrondi intermédiaire (Q1.1)

def smc(kla, t_exp, Fa_exp1):
    F_A_th = kla * V_liq * C_A_etoile * np.exp(-kla * t_exp)
    return np.sum((Fa_exp1 - F_A_th)**2)
```

> [!PIEGE]
> `np.exp(-kla*t_exp)` est vectoriel : un seul appel suffit, pas de boucle. Et `**2` élève au carré élément par élément.

### Q3.3.a
> [!INDICATION]
> Le classement porte sur les valeurs de la fonction. Quelles variables faut-il permuter ?

#### Solution
Pour une fonction `f` et deux abscisses `xM` et `xN` données, on impose $f(x_M)\leq f(x_N)$.

```python
if f(xM) > f(xN):
    xM, xN = xN, xM
```

### Q3.3.b
> [!INDICATION]
> Partir de la figure 6. Comparer la valeur en $R$ à celle en $M$ pour choisir entre étirement et contraction. Commenter chaque transformation.

#### Solution
L'énoncé ne précise pas le cas $f(x_R)=f(x_M)$. On choisit alors de contracter le segment.

```python
xR = xM + (xM - xN)                  # réflexion de N par rapport à M
if f(xR) < f(xM):                    # la réflexion améliore le minimum
    xE = xM + 2*(xM - xN)            # étirement dans la même direction
    if f(xR) < f(xE):
        xN = xR                      # on conserve la réflexion
    else:
        xN = xE                      # on retient E, y compris à égalité
else:
    xC1 = xN + 0.5*(xM - xN)         # contraction au milieu du segment
    if f(xC1) < f(xM):
        xN = xC1                     # le milieu améliore le minimum
    else:
        xN = xM + 0.5*(xM - xN)      # C2, symétrique de C1 par rapport à M
```

> [!METHODE]
> On conserve $M$ pendant la transformation. Le nouveau sommet peut être meilleur que $M$, d'où la nécessité de réindexer le segment avant le test suivant.

### Q3.3.c
> [!INDICATION]
> Réindexer le segment avant chaque test d'arrêt. Pour éviter de diviser par $x_M$, multiplier l'inégalité par $|x_M|$.

#### Solution
Pour $x_M\ne 0$, l'arrêt sur l'écart relatif équivaut à $|x_M-x_N|<10^{-4}|x_M|$. Si $x_M=0$, on poursuit tant que les deux sommets sont distincts et que la limite d'itérations n'est pas atteinte.

```python
xM, xN = 1.0, 1e-5
Itmax = 1000
iteration = 0
if f(xM) > f(xN):
    xM, xN = xN, xM

while iteration < Itmax:
    if xM == xN or abs(xM - xN) < 1e-4 * abs(xM):
        break
    xR = xM + (xM - xN)              # réflexion
    if f(xR) < f(xM):
        xE = xM + 2*(xM - xN)        # étirement
        xN = xR if f(xR) < f(xE) else xE
    else:
        xC1 = xN + 0.5*(xM - xN)     # contraction
        xN = xC1 if f(xC1) < f(xM) else xM + 0.5*(xM - xN)
    if f(xM) > f(xN):                # réindexer avant le prochain test
        xM, xN = xN, xM
    iteration += 1
```

Pour ajuster $k_L a$, chaque évaluation `f(x)` correspond à `smc(x, t_exp, Fa_exp1)`. À la sortie, `xM` est la meilleure des deux abscisses.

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
plt.plot(t_exp, Fa_exp1, 'o', label='expérience 1')
plt.plot(t_exp, F_A_th, '-', label='modèle (k_L a optimisé)')
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.legend()
plt.show()
```

**Intérêt** — La superposition permet de vérifier si l'exponentielle ajustée suit les points expérimentaux. Un écart systématique peut signaler un biais de mesure, un modèle inadapté ou une mauvaise minimisation. Le graphique seul ne garantit pas l'optimalité de $k_L a$.

### Q3.6
> [!INDICATION]
> Parcourir la partie encore non triée en mémorisant l'indice où $z$ est minimale. Quel sommet faut-il échanger avec celui d'indice $i$ ?

#### Solution
```python
# X est la liste des p + 1 sommets. La fonction z est déjà définie.
for i in range(len(X) - 1):
    j_min = i
    for j in range(i + 1, len(X)):
        if z(X[j]) < z(X[j_min]):
            j_min = j
    X[i], X[j_min] = X[j_min], X[i]   # placer le minimum restant en i
```

**III.2 — Détermination des valeurs de $a$ et $k_L$**

**Rappel de cours — Euler explicite.** Pour $\frac{dy}{dt} = f(t, y)$ : DL à l'ordre 1, $y(t+\Delta t) = y(t) + \Delta t f(t,y) + o(\Delta t)$, d'où le schéma $y_{i+1} = y_i + \Delta t f(t_i, y_i)$. Pour un système, on avance toutes les composantes en même temps avec les valeurs à l'instant $t_i$. Le pas doit être « suffisamment faible » : ici 100 fois plus petit que l'intervalle de mesure.

### Q3.7
> [!INDICATION]
> Identifier les deux membres de droite en Q2.7. Quelles grandeurs sont passées en argument et lesquelles sont des constantes de l'expérience ?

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
> Combien d'intervalles séparent $n$ mesures ? Subdiviser chacun de ces intervalles en cent pas.

#### Solution
Le tableau 1 commence à $t_0=0$. Avec la numérotation de $1$ à $n$, on a donc $t_i^{\mathrm{exp}}=t_0+(i-1)\Delta t^{\mathrm{exp}}$. La formule de l'énoncé avec $i$ au lieu de $i-1$ décalerait les mesures d'un intervalle.

On compte $m=100(n-1)$ pas d'Euler.

```python
t0 = t_exp[0]                      # premier élément du vecteur temps
tf = t_exp[-1]                     # dernier élément du vecteur temps
Dt_exp = t_exp[1] - t_exp[0]       # intervalle entre deux mesures (10 s)
Dt = Dt_exp/100                    # pas d'intégration (0,1 s)
m = int(round((tf - t0)/Dt))       # nombre d'intervalles
```

### Q3.8.b
> [!INDICATION]
> DL de $t \mapsto C_A(t)$ à l'ordre 1 en $t$ : faire apparaître $C_A(t)$, $\Delta t$ et la dérivée en $t$.

#### Solution
$$C_A(t + \Delta t) = C_A(t) + \Delta t\,\frac{dC_A}{dt}(t) + o(\Delta t)$$

### Q3.8.c
> [!INDICATION]
> Isoler la dérivée dans le développement de Q3.8.b. Que devient le reste après division par le pas ?

#### Solution
On soustrait $C_A(t)$ dans le développement de Q3.8.b puis on divise par $\Delta t$. Le reste devient $o(\Delta t)/\Delta t=o(1)$. Le même calcul pour B donne les deux approximations à l'ordre 0.

$$\left.\frac{dC_A}{dt}\right|_{t} = \frac{C_A(t + \Delta t) - C_A(t)}{\Delta t} + o(1)$$

$$\left.\frac{dC_B}{dt}\right|_{t} = \frac{C_B(t + \Delta t) - C_B(t)}{\Delta t} + o(1)$$

### Q3.8.d
> [!INDICATION]
> Appliquer Q3.8.c aux instants discrets $t_j$ avec les notations $C_{A,j}$, $C_{A,j+1}$.

#### Solution
$$\left.\frac{dC_A}{dt}\right|_{t_j} \approx \frac{C_{A,j+1} - C_{A,j}}{\Delta t}$$

$$\left.\frac{dC_B}{dt}\right|_{t_j} \approx \frac{C_{B,j+1} - C_{B,j}}{\Delta t}$$

### Q3.8.e
> [!INDICATION]
> Combiner Q3.8.d avec le système $\frac{dC_A}{dt} = G(\ldots)$, $\frac{dC_B}{dt} = H(\ldots)$ évalué en $t_j$ : c'est le schéma d'Euler explicite.

#### Solution
$$C_{A,j+1} = C_{A,j} + \Delta t\,G(t_j,\,C_{A,j},\,C_{B,j},\,a,\,k_L a)$$

$$C_{B,j+1} = C_{B,j} + \Delta t\,H(t_j,\,C_{A,j},\,C_{B,j},\,a)$$

### Q3.8.f
> [!INDICATION]
> Distinguer le nombre d'intervalles du nombre d'instants. Calculer les deux variations à partir du même état au début du pas.

#### Solution
```python
def Euler(G, H, t0, tf, CA0, CB0, Dt, m, a, kla):
    t = np.linspace(t0, tf, m + 1)   # m intervalles de longueur Dt
    CA = np.zeros(m + 1)
    CB = np.zeros(m + 1)
    CA[0] = CA0
    CB[0] = CB0
    for j in range(m):
        CA[j+1] = CA[j] + Dt*G(t[j], CA[j], CB[j], a, kla)
        CB[j+1] = CB[j] + Dt*H(t[j], CA[j], CB[j], a)
        # En cas d'épuisement de B, limiter la consommation des deux réactifs.
        if CB[j+1] < 0:
            CA[j+1] -= CB[j+1]
            CB[j+1] = 0.0
    return t, CA
```

Si le pas d'Euler consomme plus de B qu'il n'en reste, on réduit d'autant la consommation de A (stœchiométrie 1:1) et on fixe $C_B$ à zéro. La réaction cesse alors et la racine carrée reste définie.

> [!METHODE]
> Pour résoudre un système d'EDO avec Euler : deux tableaux (un par espèce), une seule boucle, les deux mises à jour à chaque pas. Toujours initialiser les conditions initiales avant la boucle.

### Q3.9
> [!INDICATION]
> Repérer le premier instant du tableau 1, puis déterminer le nombre de pas séparant deux mesures. Revenir ensuite au bilan gazeux de Q2.1.

#### Solution
Avec la convention de Q3.8.a, la mesure $i$ correspond à l'indice $100(i-1)$ du tableau d'Euler. On retient donc `CA[::100]`, y compris la valeur initiale. D'après Q2.1, $F_A=k_L a V_{\mathrm{liq}}(C_A^*-C_A)$.

```python
C_B0_exp = 1000.0  # mol/m3, concentration initiale de B dans l'expérience 2
a = 10.0           # exemple en m2/m3, valeur fournie en Q3.11

t, CA = Euler(G, H, t0, tf, 0.0, C_B0_exp, Dt, m, a, kla_opt)
CA_th = CA[::100]
F_A_th2 = kla_opt*V_liq*(C_A_etoile - CA_th)
```

> [!PIEGE]
> `CA[::100]` ne donne les bonnes valeurs que si le pas d'Euler divise exactement l'intervalle de mesure (d'où le facteur 100) et si `t` démarre bien en `t0`.

### Q3.10
> [!INDICATION]
> Même structure que `smc` (Q3.2), mais le modèle théorique provient de `Euler` + sous-échantillonnage (Q3.9) et on compare à la deuxième expérience (`Fa_exp2`).

#### Solution
```python
def smc2(a, t_exp, Fa_exp2):
    Dt = (t_exp[1] - t_exp[0])/100
    m = 100*(len(t_exp) - 1)
    t, CA = Euler(G, H, t_exp[0], t_exp[-1], 0.0, C_B0_exp, Dt, m, a, kla_opt)
    CA_th = CA[::100]
    F_A_th2 = kla_opt*V_liq*(C_A_etoile - CA_th)
    return np.sum((Fa_exp2 - F_A_th2)**2)
```

### Q3.11
> [!INDICATION]
> Quelles sont les unités du produit optimisé en Q3.4 et de l'aire interfaciale de Q3.11 ? Chercher la combinaison homogène à une vitesse.

#### Solution
```python
a_opt = 10.0                 # m2/m3, valeur fournie en Q3.11
k_L = kla_opt/a_opt          # m/s
print("a_opt =", a_opt, "m2.m-3")
print("k_L =", k_L, "m.s-1")
```

$$
\begin{aligned}
k_L &= \frac{(k_L a)_{\mathrm{opt}}}{a_{\mathrm{opt}}}\\
    &= \frac{5{,}0\times10^{-3}}{10{,}0}\ \mathrm{m\cdot s^{-1}}
\end{aligned}
$$

$$\boxed{k_L = 5{,}0\times10^{-4}\ \mathrm{m\cdot s^{-1}}}$$

**III.3 — Utilisation du modèle pour réaliser des simulations**

### Q3.12
> [!INDICATION]
> Distinguer le débit à l'instant initial du débit à un instant ultérieur fixé. Suivre l'effet de $C_{B0}$ sur la consommation de A puis sur l'écart à la saturation.

#### Solution
À $t=0$, le solvant ne contient pas encore de A. Le débit initial $F_A(0)=k_L a V_{\mathrm{liq}}C_A^*$ est donc indépendant de $C_{B0}$.

Comme $r_{\mathrm{app}}\propto\sqrt{C_B}$, une concentration initiale de B plus grande favorise la consommation de A et maintient $C_A$ plus faible. **À un instant $t>0$ fixé, le débit d'entrée augmente donc avec $C_{B0}$**, dans le domaine de validité du modèle.

### Q3.13
> [!INDICATION]
> Comparer les deux débits du tableau 1 à un même instant. Quel facteur de la loi de transfert change sous l'effet de la réaction ?

#### Solution
La réaction consomme le polluant A dissous et entretient ainsi un écart de concentration $C_A^*-C_A$ plus grand qu'en absorption physique seule. À $k_L$ et $a$ inchangés, le débit transféré $k_L a V_{\mathrm{liq}}(C_A^*-C_A)$ est donc plus élevé. C'est l'**accélération du transfert par la réaction chimique**.

À 50 s, le tableau 1 donne $1{,}8667\times10^{-4}\ \mathrm{mol\cdot s^{-1}}$ avec B contre $1{,}4977\times10^{-4}\ \mathrm{mol\cdot s^{-1}}$ sans B.

### Q3.14
> [!INDICATION]
> Appeler `Euler` de Q3.8.f avec $t_f = 1000$ s, le même pas $\Delta t$, $C_A(0) = 0$, $C_B(0) = C_{B0}$ lu au clavier (`input`), et les paramètres optimisés `a_opt`, `kla_opt`. Le débit prédit se déduit de $C_A$.

#### Solution
```python
C_B0 = float(input("Concentration initiale de B (mol/m3) : "))
if C_B0 < 0:
    raise ValueError("La concentration doit être positive ou nulle.")
t0, tf = 0.0, 1000.0
Dt = 0.1                          # même pas qu'en Q3.8
m = int(round((tf - t0)/Dt))
t, CA = Euler(G, H, t0, tf, 0.0, C_B0, Dt, m, a_opt, kla_opt)

F_A_th = kla_opt*V_liq*(C_A_etoile - CA)   # prédiction du débit molaire

plt.plot(t, F_A_th)
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.title('Prédiction pour C_B0 = %g mol/m3' % C_B0)
plt.show()
```

Pour interpréter la prédiction, on vérifie le signe de $C_A'(0)=a C_A^*(k_L-\sqrt{D_A k C_{B0}})$. Si $C_{B0}>k_L^2/(D_A k)\approx 1{,}37\times 10^3\ \mathrm{mol\cdot m^{-3}}$, le modèle prévoit une concentration de A négative dès le départ et perd son sens physique.

### Q3.15
> [!INDICATION]
> Sur chaque intervalle, multiplier le pas par la moyenne des deux débits aux extrémités. Comment sommer ces aires sans oublier le dernier intervalle ?

#### Solution
$$
n_A = \int_0^{1000\,\mathrm{s}} F_A(t)\,dt
\approx \frac{\Delta t}{2}\sum_{j=0}^{m-1}\bigl(F_A(t_j)+F_A(t_{j+1})\bigr).
$$

```python
n_A = 0.5 * Dt * np.sum(F_A_th[:-1] + F_A_th[1:])   # mol
print("n_A =", n_A, "mol")
```

> [!METHODE]
> $n_A = \int F_A\,dt$ : toujours vérifier que l'intégrande est bien un débit (mol/s) et la variable un temps (s) pour obtenir des moles.

## Bilan

**Méthodes à retenir**

- **Modélisation d'un transfert gaz–liquide** (Partie II) : loi de Henry avec analyse dimensionnelle et conversion L → m³ ($C_A^* = p_A/H$) ; bilan sur réacteur ouvert parfaitement agité en régime permanent ($F_A = F_A^*$) ; bilan sur réacteur semi-fermé en régime transitoire ($\frac{d(C_A V)}{dt} = F_A^*$).
- À volume constant, EDL du premier ordre $\frac{dC_A}{dt} = k_L a (C_A^* - C_A)$, résolue par le changement de variable $u = C_A^* - C_A$ : $C_A = C_A^*(1 - e^{-k_L a t})$, $F_A(t) = k_L a V_{\mathrm{liq}} C_A^* e^{-k_L a t} \to 0$.
- Avec réaction A + B : système couplé $\frac{dC_A}{dt} = k_L a (C_A^* - C_A) - r_{\mathrm{app}}$, $\frac{dC_B}{dt} = -r_{\mathrm{app}}$, avec $r_{\mathrm{app}} = a C_A^* \sqrt{D_A k C_B}$ (mol·m⁻³·s⁻¹) — signe **−** pour les réactifs consommés.
- **Ajustement de paramètres** (Partie III) : moindres carrés $S(\theta) = \sum (y^{exp} - y^{th}(\theta))^2$ ; Nelder–Mead en dimension 1 (réindexation, réflexion, étirement, contraction, réduction ; arrêt sur écart relatif < 10⁻⁴ ou après 1 000 itérations) → $k_L a = 5{,}0\times10^{-3}$ s⁻¹ ; tri par sélection ($O(p^2)$ comparaisons) pour classer les sommets d'un simplexe en dimension $p$.
- Euler explicite à pas fixe ($\Delta t = \Delta t_{exp}/100$) sur le système couplé, valeurs aux instants de mesure par `CA[::100]` ; second ajustement sur $a$ → $a = 10{,}0$ m²·m⁻³, d'où **$k_L = 5{,}0\times10^{-4}$ m·s⁻¹** ; somme des aires des trapèzes pour intégrer un débit.
- **Programmation** : `np.loadtxt(..., usecols=[j])`, `plt.plot`, `np.exp`/`np.sqrt`/`np.sum` vectoriels (pas de boucle), `np.zeros`, `np.linspace`, `input` pour une valeur utilisateur.

**Prérequis à revoir** : loi de Henry et changements d'unités ; bilans de matière (réacteurs ouvert/semi-fermé/fermé, parfaitement agités, permanent/transitoire) ; EDO du premier ordre et changement de variable ; DL et méthode d'Euler ; optimisation (moindres carrés, Nelder–Mead) ; intégration numérique (trapèzes) ; bases de numpy/matplotlib.

**Questions classiques transposables à d'autres sujets** : Q1.1 (loi de Henry + conversion), Q1.6–Q1.9 (bilan + EDL + exponentielle), Q2.2 (analyse dimensionnelle d'une vitesse de réaction), Q3.2 (fonction de moindres carrés vectorielle), Q3.3 (Nelder–Mead 1D), Q3.6 (tri par sélection), Q3.8 (Euler explicite sur un système), Q3.9/Q3.10 (sous-échantillonnage aux instants de mesure), Q3.11 (séparation de $k_L$ et $a$), Q3.15 (intégration d'un débit).
