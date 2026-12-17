# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière TPC (TPCMO06), session 2015 : **durée 4 h, calculatrices interdites**. Le candidat annonce en début de copie le langage choisi — **Python** (avec `numpy` et `matplotlib.pyplot`, annexes B et C) ou **Scilab** (annexe A) — et traite **toutes** les questions dans ce langage ; un bonus est accordé aux programmes bien commentés. Ce corrigé guidé est rédigé en **Python**.

**Thème** : simulation numérique du transfert thermique en régime transitoire dans le mur d'une maison. La température intérieure est constante, $T_{int} = 20\ ^\circ\mathrm{C}$ ; pour $t < 0$ la température extérieure vaut $T_{ext1} = 30\ ^\circ\mathrm{C}$ ; à $t = 0$ elle chute brusquement à $T_{ext2} = -30\ ^\circ\mathrm{C}$ et la conserve pour $t > 0$ (échelon de température). On étudie le profil $T(x,t)$ dans l'épaisseur du mur.

**Données** : épaisseur $e = 40\ \mathrm{cm} = 0{,}40\ \mathrm{m}$ ; conductivité $\lambda = 1{,}67\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}$ ; capacité thermique massique $C_p = 1\,200\ \mathrm{J}\cdot\mathrm{kg}^{-1}\cdot\mathrm{K}^{-1}$ ; masse volumique $\rho = 2\,350\ \mathrm{kg}\cdot\mathrm{m}^{-3}$ ; pour la simulation : $N = 60$ points intérieurs, pas de temps $\Delta t = 2{,}7\ \mathrm{s}$, $\mathit{ItMax} = 2000$, seuil $10^{-15}$.

**Découpage et notions mobilisées** — deux parties indépendantes, **46 questions** :

- **Partie I — Étude préliminaire** (Q1–Q6) : conduction thermique, réduction à un problème 1D (invariance par translation), équation de la chaleur et diffusivité, conditions aux limites de Dirichlet et de Neumann, régime permanent (profil affine) ;
- **Partie II — Résolution numérique** (Q7–Q46) : discrétisation spatiale et temporelle, développements limités et différences finies, schéma explicite (condition de stabilité $r \le 1/2$), schéma implicite et système tridiagonal résolu par l'algorithme de Thomas, programmation Python (`schema_explicite`, `schema_implicite`, `calc_norme`, `CalcTkp1`), programme principal, tracé et temps d'établissement du régime permanent.

**Difficulté et gestion du temps** : 4 h pour 46 questions, dont beaucoup de questions de cours courtes (Q1–Q19). Le cœur du sujet est la programmation (Q20–Q38) : y consacrer au moins 2 h. **Questions abordables à ne pas laisser passer** : Q1–Q5 (cours direct), Q7–Q10 (formules immédiates), Q11–Q18 (DL et algèbre), Q22–Q25, Q33–Q36, Q39–Q43 (lignes de code courtes), Q45–Q46. Ne pas bloquer sur un détail de syntaxe : écrire la structure et commenter.

**Limite de la source** : les figures 1 et 2 de l'énoncé (schéma du mur, discrétisation spatiale) sont des images sans texte dans l'extraction ; elles sont décrites en texte et aucune valeur n'y est lue. Les unités, partiellement lisibles dans l'extraction, sont interprétées comme indiqué ci-dessus et signalées dans la revue.

## Partie I — Étude préliminaire

Cette partie pose le modèle physique : pourquoi le problème est unidimensionnel, quelle équation gouverne $T(x,t)$, quelles conditions aux limites, et à quoi ressemblent les profils en régime permanent (avant et après l'échelon de température extérieure). **Rappel de cours** : loi de Fourier $\varphi = -\lambda\,\partial T/\partial x$ (flux surfacique) ; premier principe sur une tranche d'épaisseur $\mathrm{d}x$ sans source : $\rho C_p\,\partial T/\partial t = \lambda\,\Delta T$ ; diffusivité thermique $\alpha = \lambda/(\rho C_p)$ en $\mathrm{m^2\cdot s^{-1}}$ ; en régime permanent ($\partial T/\partial t = 0$), le laplacien est nul donc le profil est affine en 1D.

### Q1 — I.A.1
> [!INDICATION]
> Quelles sont les directions dans lesquelles le mur est très étendu ? Que devient une grandeur invariante par translation selon $y$ et $z$ ?

> [!INDICATION]
> Penser « effets de bord négligeables » et uniformité des conditions aux limites selon $y$ et $z$.

#### Solution
On peut supposer $T$ indépendante de $y$ et $z$ si le mur est **très étendu dans les directions $y$ et $z$** devant son épaisseur $e$ : les effets de bord sont négligeables, et comme les conditions aux limites et les propriétés du matériau sont uniformes selon $y$ et $z$, le problème est **invariant par translation selon $y$ et $z$**, d'où $T(x,y,z,t) = T(x,t)$.

> [!METHODE]
> « Ne dépendre que de $x$ » = invariance par translation selon les autres directions + conditions aux limites uniformes : toujours le formuler ainsi.

### Q2 — I.A.2
> [!INDICATION]
> Écrire le bilan d'énergie (premier principe) d'une tranche de mur entre $x$ et $x+\mathrm{d}x$, avec la loi de Fourier. Quelle est l'équation générale (avec laplacien) ?

> [!INDICATION]
> Sous l'hypothèse 1D, quels termes du laplacien disparaissent ? Introduire la diffusivité $\alpha$.

#### Solution
Bilan sur une tranche de section $S$ entre $x$ et $x+\mathrm{d}x$, sans source, avec $\varphi = -\lambda\,\partial T/\partial x$ :

$$
\rho\, S\, \mathrm{d}x\, C_p\, \frac{\partial T}{\partial t} = \varphi(x,t)\,S - \varphi(x+\mathrm{d}x,t)\,S
$$

d'où l'équation générale du transport de chaleur dans un solide sans source :

$$
\rho\, C_p\, \frac{\partial T}{\partial t} = \lambda\left(\frac{\partial^2 T}{\partial x^2} + \frac{\partial^2 T}{\partial y^2} + \frac{\partial^2 T}{\partial z^2}\right)
$$

Sous l'hypothèse de la question I.A.1, les dérivées selon $y$ et $z$ disparaissent :

$$
\boxed{\rho\, C_p\, \frac{\partial T}{\partial t} = \lambda\, \frac{\partial^2 T}{\partial x^2}}
$$

soit $\frac{\partial T}{\partial t} = \alpha\, \frac{\partial^2 T}{\partial x^2}$ avec $\alpha = \frac{\lambda}{\rho C_p}$ (diffusivité thermique, en $\mathrm{m^2\cdot s^{-1}}$).

### Q3 — I.B.1
> [!INDICATION]
> « Température imposée » se traduit directement sur $T$ au bord. « Paroi isolée » signifie flux nul : exprimer le flux avec la loi de Fourier.

#### Solution
(i) Température imposée aux limites (conditions de Dirichlet) :

$$
T(0,t) = T_{int} \quad \text{et} \quad T(e,t) = T_{ext}
$$

(ii) Paroi extérieure isolée : le flux qui la traverse est nul, $\varphi = -\lambda\,\partial T/\partial x = 0$, soit (condition de Neumann) :

$$
\boxed{\left.\frac{\partial T}{\partial x}\right|_{x=e} = 0}
$$

### Q4 — I.C.1
> [!INDICATION]
> En régime permanent, que devient l'équation de la chaleur ? Quelle est la forme du profil en 1D ?

> [!INDICATION]
> Deux inconnues, deux conditions aux limites : $T(0) = T_{int}$ et $T(e) = T_{ext}$ (quelle température extérieure à chaque instant ?).

#### Solution
En régime permanent, $\partial T/\partial t = 0$, donc $\frac{\partial^2 T}{\partial x^2} = 0$ : le profil est **affine**, $T(x) = A x + B$.

- À un instant $t_1 < 0$ : $T(0) = T_{int}$ et $T(e) = T_{ext1}$, donc

$$
\boxed{T(x) = T_{int} + (T_{ext1} - T_{int})\,\frac{x}{e} = 20 + 25\,x \quad (^{\circ}\mathrm{C},\ x\ \text{en m})}
$$

- À un instant $t_2 > 0$, très longtemps après la variation : $T(e) = T_{ext2}$, donc

$$
\boxed{T(x) = T_{int} + (T_{ext2} - T_{int})\,\frac{x}{e} = 20 - 125\,x \quad (^{\circ}\mathrm{C},\ x\ \text{en m})}
$$

> [!METHODE]
> En régime permanent 1D, le profil est toujours une droite joignant les deux températures imposées aux bords.

### Q5 — I.C.2
> [!INDICATION]
> Un profil affine est une droite : placer les deux extrémités $(0, T_{int})$ et $(e, T_{ext})$ pour chaque instant, sur un même graphique.

#### Solution
Les deux profils permanents sont des **droites** : à $t_1 < 0$, droite croissante de $20\ ^\circ\mathrm{C}$ en $x=0$ à $30\ ^\circ\mathrm{C}$ en $x=e$ ; à $t_2 > 0$, droite décroissante de $20\ ^\circ\mathrm{C}$ à $-30\ ^\circ\mathrm{C}$.

```
T (°C)
 30 ┤                           ●────── t₁ < 0 : T(x) = 20 + 25x
 20 ┤ ●                        ╱
    │   ╲                    ╱
  0 ┤     ╲                ╱
-30 ┤       ●────────────●─────────── t₂ > 0 : T(x) = 20 − 125x
    └───────┬───────────────────┬──────→ x (m)
            0                   e = 0,40
```

### Q6 — I.C.3
> [!INDICATION]
> Pour $t > 0$, les bords restent fixés à $20\ ^\circ\mathrm{C}$ et $-30\ ^\circ\mathrm{C}$. Comment la perturbation pénètre-t-elle dans le mur (épaisseur caractéristique) ?

> [!INDICATION]
> Tracer plusieurs profils intermédiaires entre les deux droites : quelle est leur allure, leur monotonie ?

#### Solution
Aux instants intermédiaires ($0 < t < t_2$), les températures aux bords restent fixées. Juste après $t=0$, le profil reste proche de l'ancien profil permanent à l'intérieur du mur et chute dans une **couche limite** d'épaisseur caractéristique $\sqrt{\alpha t}$ au voisinage de $x=e$ ; quand $t$ augmente, cette couche s'épaissit, et le profil — toujours décroissant de $x=0$ à $x=e$ — se redresse progressivement jusqu'à devenir la droite du régime permanent $t_2$.

```
T (°C)
 30 ┤· · · · · · · · · · · · · · · ·    profil à t = 0 (ancien permanent)
 20 ┤ ●
    │   ╲ ╲
  0 ┤     ╲   ╲   profils intermédiaires t > 0
    │      ╲    ╲  (couche limite ~ √(αt) près de x = e,
-30 ┤───────●─────●──────────────────  profil de plus en plus proche
    └───────┬───────────────────┬──────→ x (m)    de la droite finale)
            0                   e
```

> [!PIEGE]
> Ne pas tracer de profils qui dépassent les températures des bords ($20$ et $-30\ ^\circ\mathrm{C}$) ni qui remontent vers l'ancien profil : la diffusion lisse, elle n'inverse pas le sens du gradient.

## Partie II — Résolution numérique

Cette partie construit et programme deux schémas aux différences finies pour l'équation de la diffusion $\frac{\partial T}{\partial t} = \alpha\, \frac{\partial^2 T}{\partial x^2}$. **Rappel de cours** : discrétisation $x_i = i\,\Delta x$, $t_k = k\,\Delta t$ ; développements limités (DL) pour approcher les dérivées ; schéma explicite (dérivées au temps $t_k$) : stable seulement si $r = \alpha\Delta t/\Delta x^2 \le 1/2$ ; schéma implicite (dérivée seconde en espace au temps $t_{k+1}$) : inconditionnellement stable, mais il faut résoudre un système linéaire à chaque pas — ici tridiagonal, résolu en $O(N)$ par l'algorithme de Thomas ; norme 2 d'un vecteur $v$ : $\|v\|_2 = \sqrt{\sum_i v_i^2}$.

**II.A — Équation à résoudre.**

### Q7 — II.A.1
> [!INDICATION]
> Identifier $\alpha$ dans l'équation de la chaleur de I.A.2, puis application numérique avec $\lambda$, $\rho$, $C_p$ (unités SI).

#### Solution
Par identification avec $\rho C_p\,\partial T/\partial t = \lambda\,\partial^2 T/\partial x^2$ :

$$
\boxed{\alpha = \frac{\lambda}{\rho\, C_p} = \frac{1{,}67}{2\,350 \cdot 1\,200} \approx 5{,}92\cdot 10^{-7}\ \mathrm{m^2\cdot s^{-1}}}
$$

### Q8 — II.A.2
> [!INDICATION]
> Deux inconnues $a$, $b$ et deux conditions : $T(0,0)$ et $T(e,0)$. Quelle température extérieure intervient à $t = 0$ (avant la chute) ?

#### Solution
$T(x,0) = a x + b$ avec $T(0,0) = T_{int}$ et $T(e,0) = T_{ext1}$ (profil initial = ancien régime permanent, établi pour $t<0$) :

$$
\boxed{a = \frac{T_{ext1} - T_{int}}{e} = \frac{30-20}{0{,}40} = 25\ ^\circ\mathrm{C}\cdot\mathrm{m}^{-1}, \qquad b = T_{int} = 20\ ^\circ\mathrm{C}}
$$

**II.B — Méthode des différences finies.**

### Q9 — II.B.1.a
> [!INDICATION]
> $N+2$ points régulièrement espacés entre $0$ et $e$ : quel est le pas d'espace ?

#### Solution

$$
\boxed{\Delta x = \frac{e}{N+1}}
$$

### Q10 — II.B.1.b
> [!INDICATION]
> $x_0 = 0$, $x_{N+1} = e$, et les points sont équidistants de $\Delta x$. Le temps est discrétisé en $t_k = k\,\Delta t$.

#### Solution

$$
\boxed{x_i = i\,\Delta x \qquad (i = 0, 1, \dots, N+1)}
$$

### Q11 — II.B.2.a
> [!INDICATION]
> DL de la fonction $x \mapsto T(x,t)$ en $x+\Delta x$ et en $x-\Delta x$, à l'ordre 3 (reste en $O(\Delta x^4)$).

#### Solution
Par unicité du DL, à l'ordre 3 (dérivées évaluées en $(x,t)$) :

$$
T(x+\Delta x, t) = T(x,t) + \Delta x\,\frac{\partial T}{\partial x} + \frac{\Delta x^2}{2}\,\frac{\partial^2 T}{\partial x^2} + \frac{\Delta x^3}{6}\,\frac{\partial^3 T}{\partial x^3} + O(\Delta x^4)
$$

$$
T(x-\Delta x, t) = T(x,t) - \Delta x\,\frac{\partial T}{\partial x} + \frac{\Delta x^2}{2}\,\frac{\partial^2 T}{\partial x^2} - \frac{\Delta x^3}{6}\,\frac{\partial^3 T}{\partial x^3} + O(\Delta x^4)
$$

### Q12 — II.B.2.b
> [!INDICATION]
> Sommer les deux DL de Q11 : quels termes disparaissent ? Diviser par $\Delta x^2$ pour isoler la dérivée seconde.

#### Solution
En sommant, les termes impairs (dérivées première et troisième) disparaissent :

$$
\boxed{\frac{\partial^2 T}{\partial x^2}(x,t) = \frac{T(x+\Delta x,t) - 2\,T(x,t) + T(x-\Delta x,t)}{\Delta x^2} + O(\Delta x^2)}
$$

(l'erreur est même $O(\Delta x^2)$, a fortiori $O(\Delta x)$).

> [!METHODE]
> « Dérivée seconde centrée » = somme des deux DL voisins, divisée par $\Delta x^2$ : la formule-clé des différences finies en espace.

### Q13 — II.B.2.c
> [!INDICATION]
> Appliquer la formule de Q12 au point $(x_i, t_k)$ avec les notations $T_i^k$, $T_{i\pm1}^k$.

#### Solution

$$
\boxed{\left.\frac{\partial^2 T}{\partial x^2}\right|_{(x_i,t_k)} \approx \frac{T_{i+1}^k - 2\,T_i^k + T_{i-1}^k}{\Delta x^2}}
$$

### Q14 — II.B.2.d
> [!INDICATION]
> DL de la fonction $t \mapsto T(x,t)$ en $t+\Delta t$, à l'ordre 1.

#### Solution

$$
T(x, t+\Delta t) = T(x,t) + \Delta t\,\frac{\partial T}{\partial t} + O(\Delta t^2)
$$

### Q15 — II.B.2.e
> [!INDICATION]
> Isoler $\partial T/\partial t$ dans le DL de Q14.

#### Solution

$$
\boxed{\frac{\partial T}{\partial t}(x,t) = \frac{T(x,t+\Delta t) - T(x,t)}{\Delta t} + O(\Delta t)}
$$

### Q16 — II.B.2.f
> [!INDICATION]
> Appliquer Q15 en $(x_i, t_k)$, avec $T_i^{k+1} = T(x_i, t_k+\Delta t)$.

#### Solution

$$
\boxed{\left.\frac{\partial T}{\partial t}\right|_{(x_i,t_k)} \approx \frac{T_i^{k+1} - T_i^k}{\Delta t}}
$$

### Q17 — II.B.2.g
> [!INDICATION]
> Écrire l'équation (1) en $(x_i,t_k)$ en remplaçant la dérivée seconde par Q13 et la dérivée temporelle par Q16.

#### Solution

$$
\alpha\,\frac{T_{i+1}^k - 2\,T_i^k + T_{i-1}^k}{\Delta x^2} = \frac{T_i^{k+1} - T_i^k}{\Delta t}
$$

### Q18 — II.B.2.h
> [!INDICATION]
> Isoler $T_i^{k+1}$ ; regrouper les $T^k$ et reconnaître le paramètre $r$.

#### Solution
En isolant $T_i^{k+1}$ :

$$
\boxed{T_i^{k+1} = r\,T_{i-1}^k + (1-2r)\,T_i^k + r\,T_{i+1}^k}
$$

$$
\boxed{r = \frac{\alpha\,\Delta t}{\Delta x^2}}
$$

> [!METHODE]
> Schéma explicite de la diffusion : $T_i^{k+1} = r\,T_{i-1}^k + (1-2r)\,T_i^k + r\,T_{i+1}^k$, **stable seulement si $r \le 1/2$** (condition de von Neumann, à rapprocher de la CFL).

### Q19 — II.B.2.i
> [!INDICATION]
> La formule (2) fait intervenir $T_{i-1}^k$ et $T_{i+1}^k$ : jusqu'où peut aller $i$ ? Quelles valeurs imposées aux bords $x_0 = 0$ et $x_{N+1} = e$ ?

#### Solution
**Non** : la formule (2) n'est valable que pour les points intérieurs, $1 \le i \le N$. Aux bords, pour tout $k$ :

$$
T_0^k = T_{int} \quad \text{et} \quad T_{N+1}^k = T_{ext2}\ \ (k \ge 1)
$$

> [!PIEGE]
> Au coin $(e, 0)$ il y a un saut : la condition initiale donne $T(e,0) = T_{ext1}$, mais la condition au bord pour $t>0$ est $T_{ext2}$ ; dans le schéma, c'est $T_{ext2}$ qui intervient dès le premier pas.

### Q20 — II.B.2.j.(i)
> [!INDICATION]
> Signature de la fonction : quelles entrées (géométrie, temps, physique, critères d'arrêt) et quelles sorties (nombre d'itérations, matrice des profils) ? Le vecteur `T0` est défini en dehors de la fonction.

#### Solution
En Python, avec `T0`, `N`, `Tint`, `Text2` définis comme variables globales et lus par la fonction :

```python
def schema_explicite(dx, dt, alpha, ItMax, tol):
    # entrées : dx, dt, alpha, ItMax, tol
    # (T0, N, Tint, Text2 sont des variables globales)
    # sorties : nbIter, T_tous_k
    ...
    return nbIter, T_tous_k
```

- entrées : `dx`, `dt`, `alpha`, `ItMax`, `tol` (et, en globales, `T0` vecteur des $N$ températures initiales aux points intérieurs, `N`, `Tint`, `Text2`) ;
- sorties : `nbIter` (nombre d'itérations réellement effectuées) et `T_tous_k`, matrice $N \times \mathit{ItMax}$ dont la colonne $k$ contient le vecteur $T^k = (T_1^k, \dots, T_N^k)^{T}$.

### Q21 — II.B.2.j.(ii)
> [!INDICATION]
> Calculer $r$ à partir de $\alpha$, $\Delta t$, $\Delta x$ ; si $r > 1/2$, afficher un avertissement.

#### Solution

```python
r = alpha*dt/dx**2
if r > 0.5:
    print("AVERTISSEMENT : r =", r, "> 1/2, le schéma explicite diverge")
```

### Q22 — II.B.2.j.(iii)
> [!INDICATION]
> `ItMax = 2000` ; créer la matrice $N \times \mathit{ItMax}$ remplie de zéros (`np.zeros`).

#### Solution

```python
ItMax = 2000
T_tous_k = np.zeros((N, ItMax))
```

### Q23 — II.B.2.j.(iv)
> [!INDICATION]
> La première colonne de `T_tous_k` reçoit les valeurs initiales.

#### Solution

```python
T_tous_k[:, 0] = T0
```

### Q24 — II.B.2.j.(v)
> [!INDICATION]
> Appliquer (2) à $k=0$ en distinguant $i=1$, $2 \le i \le N-1$, $i=N$ : les bords $T_0^0 = T_{int}$ et $T_{N+1}^0 = T_{ext2}$ sont connus et n'ont pas besoin d'être stockés.

> [!INDICATION]
> Attention aux indices Python (0..N-1) qui correspondent aux indices du sujet (1..N).

#### Solution
```python
# profil à l'instant k = 1 (t = dt)
T_tous_k[0, 1]   = r*Tint + (1-2*r)*T_tous_k[0, 0] + r*T_tous_k[1, 0]        # i = 1
for i in range(1, N-1):                                                        # 2 <= i <= N-1
    T_tous_k[i, 1] = r*T_tous_k[i-1, 0] + (1-2*r)*T_tous_k[i, 0] + r*T_tous_k[i+1, 0]
T_tous_k[N-1, 1] = r*T_tous_k[N-2, 0] + (1-2*r)*T_tous_k[N-1, 0] + r*Text2    # i = N
```

> [!PIEGE]
> Décalage d'indices : l'indice $i$ du sujet va de 1 à $N$, l'indice Python de 0 à $N-1$ ; les bords $T_0$ et $T_{N+1}$ du sujet sont les valeurs `Tint` et `Text2`, pas des cases du tableau.

### Q25 — II.B.2.j.(vi)
> [!INDICATION]
> Norme 2 : racine carrée de la somme des carrés des composantes.

#### Solution
$$\|v\|_2 = \sqrt{\sum_{i=1}^{n} v_i^2}$$

```python
def calc_norme(v):
    """Norme 2 du vecteur v : sqrt(sum(v_i^2))."""
    return np.sqrt(np.sum(v**2))
```

### Q26 — II.B.2.j.(vii)
> [!INDICATION]
> Boucle sur $k \ge 2$ : calculer la colonne $k+1$ à partir de la colonne $k$, puis tester la norme de la différence ; prévoir **les deux** cas d'arrêt (convergence et `ItMax`).

#### Solution
```python
nbIter = 1
for k in range(1, ItMax-1):
    T_tous_k[0, k+1]   = r*Tint + (1-2*r)*T_tous_k[0, k] + r*T_tous_k[1, k]
    for i in range(1, N-1):
        T_tous_k[i, k+1] = r*T_tous_k[i-1, k] + (1-2*r)*T_tous_k[i, k] + r*T_tous_k[i+1, k]
    T_tous_k[N-1, k+1] = r*T_tous_k[N-2, k] + (1-2*r)*T_tous_k[N-1, k] + r*Text2
    nbIter = k+1
    if calc_norme(T_tous_k[:, k+1] - T_tous_k[:, k]) < tol:   # arrêt sur convergence
        break
```

> [!PIEGE]
> Deux conditions de sortie : `norme < tol` (régime permanent atteint) **ou** `k` atteint `ItMax-1` ; la boucle `for` avec `break` ne couvre que le premier cas, le second est implicite (fin de boucle).

### Q27 — II.B.2.j.(viii)
> [!INDICATION]
> Assembler toutes les étapes précédentes dans une seule fonction et renvoyer les sorties.

#### Solution
```python
def schema_explicite(dx, dt, alpha, ItMax, tol):
    # T0, N, Tint, Text2 : variables globales définies dans le programme principal
    r = alpha*dt/dx**2
    if r > 0.5:
        print("AVERTISSEMENT : r =", r, "> 1/2, le schéma explicite diverge")
    T_tous_k = np.zeros((N, ItMax))          # (iii)
    T_tous_k[:, 0] = T0                      # (iv)
    # (v) colonne k = 1
    T_tous_k[0, 1]   = r*Tint + (1-2*r)*T_tous_k[0, 0] + r*T_tous_k[1, 0]
    for i in range(1, N-1):
        T_tous_k[i, 1] = r*T_tous_k[i-1, 0] + (1-2*r)*T_tous_k[i, 0] + r*T_tous_k[i+1, 0]
    T_tous_k[N-1, 1] = r*T_tous_k[N-2, 0] + (1-2*r)*T_tous_k[N-1, 0] + r*Text2
    # (vii) boucle pour k >= 2
    nbIter = 1
    for k in range(1, ItMax-1):
        T_tous_k[0, k+1]   = r*Tint + (1-2*r)*T_tous_k[0, k] + r*T_tous_k[1, k]
        for i in range(1, N-1):
            T_tous_k[i, k+1] = r*T_tous_k[i-1, k] + (1-2*r)*T_tous_k[i, k] + r*T_tous_k[i+1, k]
        T_tous_k[N-1, k+1] = r*T_tous_k[N-2, k] + (1-2*r)*T_tous_k[N-1, k] + r*Text2
        nbIter = k+1
        if calc_norme(T_tous_k[:, k+1] - T_tous_k[:, k]) < tol:
            break
    return nbIter, T_tous_k                  # (viii)
```

**II.B.3 — Schéma implicite.** L'avantage : pas de condition de stabilité sur $\Delta t$ (utile pour les temps de calcul longs), au prix d'une résolution de système à chaque pas.

### Q28 — II.B.3.a
> [!INDICATION]
> Réécrire (1) en évaluant la dérivée seconde en espace en $(x_i, t_{k+1})$ (formule de Q13 avec $k+1$) et la dérivée temporelle en $(x_i, t_k)$ (formule de Q16).

#### Solution

$$
\alpha\,\frac{T_{i+1}^{k+1} - 2\,T_i^{k+1} + T_{i-1}^{k+1}}{\Delta x^2} = \frac{T_i^{k+1} - T_i^k}{\Delta t}
$$

### Q29 — II.B.3.b
> [!INDICATION]
> Passer tous les termes en $T^{k+1}$ à gauche, diviser par $\Delta t$, et faire apparaître $r = \alpha\Delta t/\Delta x^2$.

#### Solution

$$
-r\,T_{i-1}^{k+1} + (1+2r)\,T_i^{k+1} - r\,T_{i+1}^{k+1} = T_i^k
$$

avec $r = \alpha\,\Delta t/\Delta x^2$, ce qui est bien la formule (3).

### Q30 — II.B.3.c
> [!INDICATION]
> Pour chaque $i$, l'équation (3) relie $T_{i-1}^{k+1}$, $T_i^{k+1}$, $T_{i+1}^{k+1}$ : reconnaître un système linéaire $M\,T^{k+1} = T^k + r\,v$ avec $M$ tridiagonale. Quels termes des bords ($T_0^{k+1} = T_{int}$, $T_{N+1}^{k+1} = T_{ext2}$) passent au second membre ?

#### Solution
Le système s'écrit $M\,T^{k+1} = T^k + r\,v$ (équation (4)), avec $T^k = (T_1^k, \dots, T_N^k)^{T}$, $M$ matrice tridiagonale $N \times N$ :

$$
M = \begin{pmatrix}
1+2r & -r & 0 & \cdots & 0 \\
-r & 1+2r & -r & \ddots & \vdots \\
0 & -r & \ddots & \ddots & 0 \\
\vdots & \ddots & \ddots & 1+2r & -r \\
0 & \cdots & 0 & -r & 1+2r
\end{pmatrix}
$$

et $v$ vecteur de taille $N$ qui fait intervenir les conditions aux limites :

$$
v = \begin{pmatrix}
T_{int} \\
0 \\
\vdots \\
0 \\
T_{ext2}
\end{pmatrix}
$$

> [!METHODE]
> Ne jamais inverser $M$ explicitement : un système tridiagonal se résout en $O(N)$ par l'algorithme de Thomas.

### Q31 — II.B.3.d.(i)
> [!INDICATION]
> Programmer l'algorithme de Thomas : récurrence descendante sur `cp`, `dp` (formules de l'énoncé), puis remontée pour les inconnues. Signature : les trois diagonales `a`, `b`, `c` et le second membre `d`.

#### Solution
```python
def CalcTkp1(a, b, c, d):
    """Résout M y = d (M tridiagonale) par l'algorithme de Thomas."""
    N = len(d)
    cp = np.zeros(N)
    dp = np.zeros(N)
    cp[0] = c[0]/b[0]
    dp[0] = d[0]/b[0]
    for i in range(1, N):                       # descente
        denom = b[i] - a[i]*cp[i-1]
        if i < N-1:
            cp[i] = c[i]/denom
        dp[i] = (d[i] - a[i]*dp[i-1])/denom
    y = np.zeros(N)
    y[N-1] = dp[N-1]                            # remontée
    for i in range(N-2, -1, -1):
        y[i] = dp[i] - cp[i]*y[i+1]
    return y
```

### Q32 — II.B.3.e.(i)
> [!INDICATION]
> Même contrat que `schema_explicite` (mêmes entrées, mêmes sorties, mêmes critères d'arrêt).

#### Solution
```python
def schema_implicite(dx, dt, alpha, ItMax, tol):
    # entrées : dx, dt, alpha, ItMax, tol (T0, N, Tint, Text2 globales)
    # sorties : nbIter, T_tous_k
    ...
    return nbIter, T_tous_k
```

### Q33 — II.B.3.e.(ii)
> [!INDICATION]
> Comme pour le schéma explicite : `ItMax = 2000`, matrice `N x ItMax` de zéros.

#### Solution
```python
ItMax = 2000
T_tous_k = np.zeros((N, ItMax))
```

### Q34 — II.B.3.e.(iii)
> [!INDICATION]
> Première colonne = vecteur initial `T0`.

#### Solution
```python
T_tous_k[:, 0] = T0
```

### Q35 — II.B.3.e.(iv)
> [!INDICATION]
> Construire les trois diagonales de $M$ à partir de $r$, et le vecteur $v$ à partir des températures des bords.

#### Solution
```python
r = alpha*dt/dx**2
a = -r*np.ones(N)          # diagonale inférieure (a[0] inutilisée)
b = (1+2*r)*np.ones(N)     # diagonale principale
c = -r*np.ones(N)          # diagonale supérieure (c[N-1] inutilisée)
v = np.zeros(N)
v[0]   = Tint              # condition au bord x = 0
v[N-1] = Text2             # condition au bord x = e
```

### Q36 — II.B.3.e.(v)
> [!INDICATION]
> Colonne $k=1$ : résoudre $M\,T^1 = T^0 + r\,v$ avec `CalcTkp1`.

#### Solution
```python
T_tous_k[:, 1] = CalcTkp1(a, b, c, T_tous_k[:, 0] + r*v)
```

### Q37 — II.B.3.e.(vi)
> [!INDICATION]
> Boucle pour $k \ge 2$ : à chaque pas, résoudre $M\,T^{k+1} = T^k + r\,v$ ; mêmes critères d'arrêt (norme 2 < seuil ou `ItMax`).

#### Solution
```python
nbIter = 1
for k in range(1, ItMax-1):
    T_tous_k[:, k+1] = CalcTkp1(a, b, c, T_tous_k[:, k] + r*v)
    nbIter = k+1
    if calc_norme(T_tous_k[:, k+1] - T_tous_k[:, k]) < tol:
        break
```

### Q38 — II.B.3.e.(vii)
> [!INDICATION]
> Assembler la fonction complète et renvoyer `nbIter, T_tous_k`.

#### Solution
```python
def schema_implicite(dx, dt, alpha, ItMax, tol):
    # T0, N, Tint, Text2 : variables globales
    r = alpha*dt/dx**2
    T_tous_k = np.zeros((N, ItMax))                       # (ii)
    T_tous_k[:, 0] = T0                                   # (iii)
    a = -r*np.ones(N)                                     # (iv)
    b = (1+2*r)*np.ones(N)
    c = -r*np.ones(N)
    v = np.zeros(N)
    v[0]   = Tint
    v[N-1] = Text2
    T_tous_k[:, 1] = CalcTkp1(a, b, c, T_tous_k[:, 0] + r*v)   # (v)
    nbIter = 1                                            # (vi)
    for k in range(1, ItMax-1):
        T_tous_k[:, k+1] = CalcTkp1(a, b, c, T_tous_k[:, k] + r*v)
        nbIter = k+1
        if calc_norme(T_tous_k[:, k+1] - T_tous_k[:, k]) < tol:
            break
    return nbIter, T_tous_k                               # (vii)
```

**II.C — Programme principal.**

### Q39 — II.C.1.a
> [!INDICATION]
> Recopier les données de l'énoncé en unités SI : `epais`, `conduc`, `rho`, `Cp`, `Tint`, `Text1`, `Text2`, `N = 60`, `Dt = 2,7` s (plus `ItMax = 2000` et le seuil).

#### Solution
```python
import numpy as np
import matplotlib.pyplot as plt

# ---- Données du problème ----
epais = 0.40      # épaisseur du mur (m)
conduc = 1.67     # conductivité thermique (W.m-1.K-1)
rho   = 2350.0    # masse volumique (kg.m-3)
Cp    = 1200.0    # capacité thermique massique (J.kg-1.K-1)
Tint  = 20.0      # température intérieure (°C)
Text1 = 30.0      # température extérieure pour t < 0 (°C)
Text2 = -30.0     # température extérieure pour t > 0 (°C)
N     = 60        # nombre de points de calcul à l'intérieur du mur
Dt    = 2.7       # intervalle de temps élémentaire (s)
ItMax = 2000      # nombre maximal d'itérations
tol   = 1e-15     # seuil d'arrêt sur la norme 2
```

### Q40 — II.C.1.b
> [!INDICATION]
> Formules de la question II.A.2 appliquées aux variables du programme.

#### Solution
```python
a = (Text1 - Tint)/epais     # a = 25 °C/m
b = Tint                     # b = 20 °C
```

### Q41 — II.C.1.c
> [!INDICATION]
> `dx = epais/(N+1)` puis le vecteur des $x_i = i\,dx$ pour $i = 1..N$ (`np.linspace` ou boucle).

#### Solution
```python
dx = epais/(N+1)              # pas d'espace
x  = np.linspace(dx, N*dx, N) # x_i = i*dx pour i = 1..N
```

### Q42 — II.C.1.d
> [!INDICATION]
> Le vecteur initial `T0` est le profil permanent pour $t<0$ : évaluer $a x + b$ sur le vecteur `x`.

#### Solution
```python
T0 = a*x + b
```

### Q43 — II.C.1.e
> [!INDICATION]
> `alpha = conduc/(rho*Cp)` (II.A.1) puis `r = alpha*Dt/dx**2` (II.B.2.h). Vérifier numériquement que $r \le 1/2$.

#### Solution
```python
alpha = conduc/(rho*Cp)      # diffusivité thermique (m2/s)
r = alpha*Dt/dx**2           # paramètre du schéma
# valeurs numériques : alpha ≈ 5,92e-7 m2/s ; dx ≈ 6,56e-3 m ; r ≈ 3,72e-2 ≤ 1/2
```

> [!PIEGE]
> Toujours vérifier $r \le 1/2$ avant de lancer le schéma explicite : ici $r \approx 0{,}037$, le schéma est stable.

### Q44 — II.C.2.a
> [!INDICATION]
> Demander le choix à l'utilisateur (`input`), puis appeler la fonction correspondante avec les mêmes arguments.

#### Solution
```python
choix = input("Schéma explicite (E) ou implicite (I) ? ")
if choix == "E":
    nbIter, T_tous_k = schema_explicite(dx, Dt, alpha, ItMax, tol)
else:
    nbIter, T_tous_k = schema_implicite(dx, Dt, alpha, ItMax, tol)
```

### Q45 — II.C.3.a
> [!INDICATION]
> Tracer sur un même graphique le profil en fonction de `x`, tous les 100 pas de temps : boucler sur les colonnes de `T_tous_k` et appeler `plt.plot` (puis `plt.show()`).

#### Solution
```python
for k in range(0, nbIter+1, 100):        # un profil tous les 100 pas de temps
    plt.plot(x, T_tous_k[:, k], label="k = %d" % k)
plt.xlabel("x (m)")
plt.ylabel("T (°C)")
plt.legend()
plt.show()
```

### Q46 — II.C.3.b
> [!INDICATION]
> Le temps physique simulé est `nbIter*Dt` (secondes) ; l'afficher en heures (diviser par 3600).

#### Solution
```python
print("Régime permanent établi au bout de", nbIter*Dt/3600, "heures")
```

> [!METHODE]
> Ordre de grandeur utile : temps caractéristique de diffusion à travers le mur $\tau \sim e^2/\alpha \approx 2{,}7\cdot10^{5}\ \mathrm{s} \approx 75\ \mathrm{h}$. Avec $\Delta t = 2{,}7\ \mathrm{s}$ et $\mathit{ItMax} = 2000$, on simule au plus $5400\ \mathrm{s} = 1{,}5\ \mathrm{h}$ : le critère de convergence ($10^{-15}$) ne sera probablement pas atteint, la boucle s'arrête sur `ItMax` et le temps affiché vaut alors `ItMax*Dt/3600`.

## Bilan

**Méthodes à retenir** :

- **Modélisation thermique 1D** (Q1–Q4) : invariance par translation → une seule variable d'espace ; loi de Fourier + premier principe → équation de la chaleur $\rho C_p\,\partial T/\partial t = \lambda\,\partial^2 T/\partial x^2$ ; diffusivité $\alpha = \lambda/(\rho C_p)$ ; conditions de Dirichlet (température imposée) et de Neumann (flux nul, paroi isolée) ; régime permanent → profil affine entre les deux températures des bords (Q4–Q6).
- **Différences finies** (Q9–Q18) : discrétisation $\Delta x = e/(N+1)$, $x_i = i\,\Delta x$, $t_k = k\,\Delta t$ ; DL à l'ordre 3 en espace → dérivée seconde centrée $(T_{i+1}^k - 2T_i^k + T_{i-1}^k)/\Delta x^2$ ; DL à l'ordre 1 en temps → $(T_i^{k+1} - T_i^k)/\Delta t$ ; schéma explicite $T_i^{k+1} = r\,T_{i-1}^k + (1-2r)\,T_i^k + r\,T_{i+1}^k$ avec $r = \alpha\Delta t/\Delta x^2$, **stable ssi $r \le 1/2$** ; bords $T_0^k = T_{int}$, $T_{N+1}^k = T_{ext2}$ (Q19).
- **Programmation Python** (Q20–Q27) : fonction `schema_explicite(dx, dt, alpha, ItMax, tol)` renvoyant `nbIter` et la matrice `T_tous_k` ($N \times \mathit{ItMax}$, colonne $k$ = vecteur $T^k$) ; test de stabilité $r \le 1/2$ ; `calc_norme` (norme 2) ; boucle avec double critère d'arrêt (norme $< 10^{-15}$ ou `ItMax`) ; décalage d'indices Python/sujet.
- **Schéma implicite et Thomas** (Q28–Q38) : $-r\,T_{i-1}^{k+1} + (1+2r)\,T_i^{k+1} - r\,T_{i+1}^{k+1} = T_i^k$ → système tridiagonal $M\,T^{k+1} = T^k + r\,v$, $M = \mathrm{tridiag}(-r, 1+2r, -r)$, $v = (T_{int}, 0, \dots, 0, T_{ext2})^T$ ; résolution en $O(N)$ par l'algorithme de Thomas (`CalcTkp1`) ; inconditionnellement stable.
- **Programme principal** (Q39–Q46) : données en SI, $a = (T_{ext1}-T_{int})/e$, $b = T_{int}$, $T_0 = a x + b$, `alpha` et `r` calculés, choix du schéma par `input`, tracé d'un profil tous les 100 pas, temps d'établissement affiché en heures.

**Pré-requis à revoir** : loi de Fourier et bilan thermique, développements limités (ordre 3 en espace, ordre 1 en temps), EDP de diffusion et diffusivité, conditions aux limites, stabilité d'un schéma explicite, systèmes tridiagonaux et algorithme de Thomas, norme 2, bases de numpy/matplotlib (`np.zeros`, `np.linspace`, `np.sum`, `np.sqrt`, `plt.plot`).

**Questions classiques transposables à d'autres sujets** : Q2 (équation de la chaleur), Q4 (profil permanent affine), Q12 (dérivée seconde centrée), Q18 (condition de stabilité $r \le 1/2$), Q30 (passage au système matriciel, termes de bord au second membre), Q31 (Thomas), Q43 (vérification numérique de la stabilité), Q45–Q46 (tracé et conversion d'unités de temps).

**Limites** : figures 1 et 2 de l'énoncé en images non OCRisées (décrites en texte, aucune valeur lue) ; unités partiellement lisibles interprétées ($e = 40$ cm, $\lambda = 1{,}67\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}$, $C_p = 1\,200\ \mathrm{J}\cdot\mathrm{kg}^{-1}\cdot\mathrm{K}^{-1}$, $\rho = 2\,350\ \mathrm{kg}\cdot\mathrm{m}^{-3}$) et signalées dans la revue.
