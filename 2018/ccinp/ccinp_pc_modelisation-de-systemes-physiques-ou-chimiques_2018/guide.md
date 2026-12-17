# CCINP PC — Modélisation de systèmes physiques ou chimiques 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique PC (PCMS006), session 2018, jeudi 3 mai, 8 h – 12 h, **calculatrices autorisées**, langage imposé **Python** (bibliothèques `numpy` et `matplotlib.pyplot`, annexe pages 15–18). Le sujet comporte deux parties et **42 questions** sur un seul problème : la **stabilité thermique d'un réacteur fermé parfaitement agité à double enveloppe**, siège d'une réaction exothermique $\mathrm{A} \to \mathrm{B}$ (motivation : l'accident de Seveso, 1976 — emballement thermique d'un réacteur fermé).

**Découpage et notions mobilisées** :

- **Partie I — Modélisation du réacteur** (Q1–Q20) : premier principe et bilan d'énergie sur une phase liquide (Q1–Q7 : coefficient de transfert global $h$ et temps caractéristique $\tau$ par deux expériences, chauffe puis refroidissement) ; cinétique chimique d'ordre 1, loi d'Arrhenius, bilan de matière en réacteur fermé, taux de conversion, bilan enthalpique couplé (Q8–Q17) ; stabilité en marche adiabatique (Q18–Q20).
- **Partie II — Traitement numérique en Python** (Q21–Q42) : régression linéaire simple sous forme matricielle et moindres carrés (Q21–Q26) ; résolution du système d'EDO par **Euler implicite à pas fixe**, le système non linéaire de chaque pas étant résolu par **Newton-Raphson** (Q27–Q42).

**Difficulté et gestion du temps** : 4 h pour 42 questions, soit environ 5–6 min par question en moyenne. Les questions de cours ou de calcul direct (Q2, Q6, Q8–Q14, Q16, Q18–Q20, Q27–Q34, Q40) rapportent vite des points et ne doivent pas être laissées de côté ; les questions de code (Q22–Q26, Q37–Q39, Q41–Q42) demandent de la précision syntaxique plus que de l'invention. **Questions abordables à ne pas manquer** : Q2–Q4, Q6, Q11–Q13, Q16–Q17, Q19–Q20, Q27–Q34 (formules), Q40 (une ligne).

**Limite de la source** : extraction texte sans OCR des symboles mathématiques et des figures ; notations reconstituées d'après le texte. Les figures 1 à 5 sont des images sans texte : pour Q3 et Q7, la valeur lue sur la figure 2a est recoupée avec les données chiffrées du texte (ordonnée à l'origine 3,68 de la figure 3, $\tau = 75$ s redonné en Q37) ; la limite est signalée dans la revue.

## Partie I — Modélisation du réacteur fermé parfaitement agité avec double enveloppe

**Rappel de cours — bilan d'énergie d'une phase liquide.** Pour un système fermé de volume constant, le premier principe s'écrit $\dfrac{dU}{dt} = P_{re\c{c}ue}$. Pour un liquide incompressible de masse $m = \rho V$ et de capacité thermique massique $c_p$ (supposée indépendante de $T$), $dU = m c_p\,dT$. Un échange thermique avec l'extérieur à travers une paroi de surface $S$ se modélise par la **loi de Newton** : puissance cédée $= hS(T - T_{ext})$, où $h$ est le coefficient de transfert global. En régime permanent ($dT/dt = 0$), la puissance accumulée est nulle : toute la puissance apportée est évacuée. En l'absence d'apport, l'écart à la température extérieure décroît **exponentiellement** avec un temps caractéristique $\tau$.

**I.1 — Étalonnage thermique du réacteur (absence de réaction)**

### Q1
> [!INDICATION]
> L'équation (1) est le premier principe appliqué à la phase liquide : un terme d'accumulation, un terme d'apport (résistance chauffante), un terme d'échange avec la paroi (loi de Newton).

> [!INDICATION]
> Pour l'homogénéité, exprimer les unités de chaque facteur en unités SI de base et montrer que chaque terme vaut des J/s.

#### Solution
Bilan d'énergie (équation (1)) :

$$\rho\,V\,c_p\,\frac{dT}{dt} = P_{ch} - h\,S\,(T - T_p)$$

- $\rho V c_p\,dT/dt$ : **puissance accumulée** par la phase liquide (variation d'énergie interne à volume constant, $dU = \rho V c_p\,dT$ pour un liquide incompressible) ;
- $P_{ch} = 96{,}0$ W : **puissance thermique apportée** par la résistance chauffante ;
- $hS(T - T_p)$ : **puissance cédée à la paroi** (loi de Newton), transmise au fluide caloporteur de la double enveloppe ; $h$ est le coefficient de transfert thermique global (convection côté réaction + conduction dans la paroi).

Homogénéité : $[\rho V c_p\,dT/dt] = \mathrm{kg\,m^{-3}\cdot m^3\cdot J\,kg^{-1}\,K^{-1}\cdot K\,s^{-1}} = \mathrm{W}$ et $[hS(T-T_p)] = \mathrm{W\,m^{-2}\,K^{-1}\cdot m^2\cdot K} = \mathrm{W}$ : **les trois termes sont homogènes à des puissances**.

> [!METHODE]
> Dans un bilan thermique, commencer par lister les termes un par un (accumulation, apports, pertes) et vérifier l'homogénéité en unités SI avant tout calcul.

### Q2
> [!INDICATION]
> En régime permanent, la température ne varie plus : poser $dT/dt = 0$ dans l'équation (1) et isoler $T - T_p$.

#### Solution
En régime permanent, $dT/dt = 0$ dans (1), donc $0 = P_{ch} - hS(T - T_p)$ :

$$\boxed{T - T_p = \frac{P_{ch}}{h\,S}}$$

### Q3
> [!INDICATION]
> Lire sur la figure 2a la valeur asymptotique de $T - T_p$ atteinte en fin de chauffe, puis appliquer le résultat de Q2 avec les données numériques ($P_{ch} = 96{,}0$ W, $S = 8{,}0\times 10^{-3}$ m²).

> [!INDICATION]
> Cohérence : la valeur lue doit correspondre à l'ordonnée à l'origine de la figure 3 (Q7), puisque le refroidissement part du régime permanent de la chauffe.

#### Solution
Lecture de la figure 2a : en régime permanent, $T - T_p \approx 40$ K (soit $T \approx 360$ K). Alors :

$$h = \frac{P_{ch}}{S\,(T - T_p)}$$

$$\boxed{h \approx 3{,}0\times 10^{2}\ \mathrm{W\,m^{-2}\,K^{-1}}}$$

> [!PIEGE]
> Ne pas confondre $h$ (coefficient de transfert, en W m⁻² K⁻¹) et la puissance $P_{ch}$ ; le lien entre les deux passe par la surface $S$ et l'écart de température.

### Q4
> [!INDICATION]
> Diviser l'équation (1) par $\rho V c_p$ pour faire apparaître $dT/dt$ seul ; identifier le terme constant et le terme en $(T_p - T)$.

#### Solution
$$\frac{dT}{dt} = \frac{P_{ch}}{\rho V c_p} + \frac{T_p - T}{\rho V c_p/(hS)}$$

soit l'équation (2) :

$$\boxed{\frac{dT}{dt} = \Theta + \frac{T_p - T}{\tau}}$$

avec :

$$\Theta = \frac{P_{ch}}{\rho\,V\,c_p}$$

$$\tau = \frac{\rho\,V\,c_p}{h\,S}$$

Homogénéité : $[\tau] = \mathrm{J\,K^{-1}} / \mathrm{W\,K^{-1}} = \mathrm{s}$. Numériquement, avec $\rho V c_p = 1000{,}0 \times 0{,}1\times 10^{-3} \times 1800{,}0 = 180\ \mathrm{J\,K^{-1}}$ : $\Theta = 96{,}0/180 = 0{,}533\ \mathrm{K\,s^{-1}}$ et, avec $h = 300\ \mathrm{W\,m^{-2}\,K^{-1}}$, $\tau = 180/(300 \times 8{,}0\times 10^{-3}) = 75$ s.

### Q5
> [!INDICATION]
> Pendant le refroidissement, que devient la puissance de la résistance chauffante dans l'équation (1) ?

#### Solution
Oui, le bilan est modifié : le chauffage étant coupé, $P_{ch} = 0$, donc $\Theta = 0$ :

$$\boxed{\frac{dT}{dt} = \frac{T_p - T}{\tau}}$$

### Q6
> [!INDICATION]
> Équation linéaire du premier ordre en $(T - T_p)$ : séparer les variables ou reconnaître la forme $dy/dt = -y/\tau$ avec $y = T - T_p$. Quelle est la condition initiale ?

#### Solution
Avec $y = T - T_p$ (et $T_p$ constante), $\dfrac{dy}{dt} = -\dfrac{y}{\tau}$ ; avec $y(0) = T_i - T_p$ (température initiale $T_i$ de la phase de refroidissement) :

$$\boxed{T(t) - T_p = (T_i - T_p)\,e^{-t/\tau}}$$

### Q7
> [!INDICATION]
> Passer l'expression de Q6 au logarithme népérien : la pente de la droite $\ln(T-T_p) = f(t)$ donne $-1/\tau$. Retrouver ensuite $h$ par la définition de $\tau$.

#### Solution
$\ln(T - T_p) = -\dfrac{t}{\tau} + \ln(T_i - T_p)$ : la droite de la figure 3, $y = -1{,}33\times 10^{-2}\,t + 3{,}68$, a pour pente $-1/\tau$ :

$$\tau = \frac{1}{1{,}33\times 10^{-2}} \approx 75{,}2\ \mathrm{s} \approx 75\ \mathrm{s}$$

puis, par $\tau = \rho V c_p/(hS)$ :

$$h = \frac{\rho V c_p}{\tau S}$$

$$\boxed{h \approx 3{,}0\times 10^{2}\ \mathrm{W\,m^{-2}\,K^{-1}}}$$

C'est la valeur trouvée en Q3 : **les deux expériences sont cohérentes**. L'ordonnée à l'origine donne $T_i - T_p = e^{3{,}68} \approx 39{,}6$ K, cohérent avec la lecture de la figure 2a (≈ 40 K).

> [!METHODE]
> Pour identifier un temps caractéristique expérimental, linéariser (passer en ln) et lire la pente ; c'est plus fiable qu'une lecture directe de « 63 % de la variation ».

**I.2 — Étude d'une réaction exothermique en réacteur fermé à double enveloppe**

**Rappel de cours — cinétique et bilans en réacteur fermé.** Vitesse d'une réaction d'ordre 1 : $v = k c_A$ ($v$ en mol m⁻³ s⁻¹, $k$ en s⁻¹). Loi d'Arrhenius : $k = k_0\exp(-E_a/(RT))$ (constante de vitesse très sensible à $T$ pour les grandes $E_a$). Bilan de matière en réacteur fermé homogène de volume constant : $\dfrac{dc_A}{dt} = -v$. Taux de conversion : $x = \dfrac{c_{A0} - c_A}{c_{A0}}$, donc $c_A = c_{A0}(1-x)$ et $\dfrac{dx}{dt} = \dfrac{v}{c_{A0}}$. Premier principe sur la phase réactionnelle (capacité thermique $\rho V c_p$, les solutés étant négligés devant le solvant) : $\rho V c_p\dfrac{dT}{dt} = Q_{reaction} - hS(T - T_p)$, avec le terme source $Q = -\Delta_r H^\circ V v$ (chaleur dégagée par unité de temps).

### Q8
> [!INDICATION]
> Ordre 1 par rapport à A : la vitesse est proportionnelle à la concentration de A. Préciser l'unité SI d'une vitesse volumique.

#### Solution
$$\boxed{v = k\,c_A}$$

$[v] = \mathrm{mol\,m^{-3}\,s^{-1}}$ (SI), donc $[k] = \mathrm{s^{-1}}$.

### Q9
> [!INDICATION]
> Loi d'Arrhenius : dépendance exponentielle de $k$ en $1/T$. Vérifier l'homogénéité de l'exposant $E_a/(RT)$.

#### Solution
$$\boxed{k = k_0\,\exp\!\left(-\frac{E_a}{R\,T}\right)}$$

$[k] = [k_0] = \mathrm{s^{-1}}$ ; $[E_a] = \mathrm{J\,mol^{-1}}$ ($R$ en $\mathrm{J\,mol^{-1}\,K^{-1}}$) ; l'exposant $E_a/(RT)$ est bien sans dimension.

### Q10
> [!INDICATION]
> Réacteur fermé, volume $V$ constant, réaction homogène dans tout le volume : la quantité de A ne varie que par la réaction. Écrire $V\,dc_A = -V\,v\,dt$.

#### Solution
$$\boxed{\frac{dc_A}{dt} = -v(t, c_A, T)}$$

$$v(t, c_A, T) = k(T)\,c_A$$

### Q11
> [!INDICATION]
> En isotherme, $k$ est une constante : intégrer $\dfrac{dc_A}{dt} = -k c_A$ avec $c_A(0) = c_{A0}$.

#### Solution
$$\boxed{c_A(t) = c_{A0}\,e^{-k\,t}}$$

### Q12
> [!INDICATION]
> Exprimer $x$ à partir de l'expression de $c_A(t)$ de Q11, en utilisant $c_A = c_{A0}(1-x)$.

#### Solution
$$\boxed{x(t) = 1 - e^{-k\,t}}$$

### Q13
> [!INDICATION]
> Reprendre le bilan de Q10 sans supposer $T$ constant, et éliminer $c_A$ au profit de $x$ ($c_A = c_{A0}(1-x)$, donc $dc_A/dt = -c_{A0}\,dx/dt$).

#### Solution
$\dfrac{dc_A}{dt} = -c_{A0}\dfrac{dx}{dt} = -k(T)\,c_{A0}(1-x)$, donc :

$$\boxed{\frac{dx}{dt} = k(T)\,(1-x)}$$

### Q14
> [!INDICATION]
> Le terme source est $Q = -\Delta_r H^\circ \times v \times V$ : écrire les unités de chaque facteur.

#### Solution
$$[Q] = \mathrm{J\,mol^{-1}} \times \mathrm{mol\,m^{-3}\,s^{-1}} \times \mathrm{m^{3}} = \mathrm{J\,s^{-1}}$$

$$\boxed{[Q] = W \ \text{(c'est une puissance)}}$$

### Q15
> [!INDICATION]
> Bilan enthalpique sur la phase réactionnelle (système fermé, $V$ constant, capacité thermique $\rho V c_p$ = celle du solvant) : $\rho V c_p\,dT/dt = Q - hS(T - T_p)$. Exprimer $v$ au moyen de $dx/dt$ (Q13) pour faire apparaître le terme en $dx/dt$, puis diviser par $\rho V c_p$.

#### Solution
Système : la phase réactionnelle (solvant + A + B), de capacité thermique $\rho V c_p$ (on néglige les capacités thermiques des solutés et des accessoires devant celle du solvant). Premier principe :

$$\rho V c_p\,\frac{dT}{dt} = -\Delta_r H^\circ\,V\,v - h\,S\,(T - T_p)$$

avec $v = k\,c_{A0}(1-x) = c_{A0}\,\dfrac{dx}{dt}$. En divisant par $\rho V c_p$ :

$$\frac{dT}{dt} = \frac{-\Delta_r H^\circ c_{A0}}{\rho c_p}\,\frac{dx}{dt} - \frac{T - T_p}{\tau}$$

soit l'équation (4) :

$$\boxed{\frac{dT}{dt} = B\,\frac{dx}{dt} - \frac{T - T_p}{\tau}}$$

avec $B = \dfrac{-\Delta_r H^\circ\,c_{A0}}{\rho\,c_p}$ et $\tau = \dfrac{\rho\,V\,c_p}{h\,S}$ (même $\tau$ qu'en I.1, puisque $h$, $S$ et la capacité thermique n'ont pas changé).

> [!PIEGE]
> Ne pas oublier le signe : la réaction est exothermique ($\Delta_r H^\circ < 0$), donc $B > 0$ et le terme de réaction **chauffe** le milieu.

### Q16
> [!INDICATION]
> Relire le coefficient devant $dx/dt$ dans l'équation (4) de Q15 et en déduire sa dimension par analyse dimensionnelle.

#### Solution
$$\boxed{B = \frac{-\Delta_r H^\circ\,c_{A0}}{\rho\,c_p}}$$

$[B] = \dfrac{\mathrm{J\,mol^{-1}\cdot mol\,m^{-3}}}{\mathrm{kg\,m^{-3}\cdot J\,kg^{-1}\,K^{-1}}} = \mathrm{K}$ : **B est une température**.

### Q17
> [!INDICATION]
> Application numérique directe de l'expression de Q16, en convertissant $\Delta_r H^\circ = -360{,}0$ kJ/mol en J/mol.

#### Solution
$$B = \frac{360{,}0\times 10^{3} \times 500{,}0}{1000{,}0 \times 1800{,}0}$$

$$\boxed{B = 100\ \mathrm{K}}$$

**I.3 — Stabilité thermique du réacteur**

**Rappel de cours — marche adiabatique.** Adiabatique = aucun échange thermique avec l'extérieur ($h = 0$). Toute la chaleur de réaction reste dans le milieu : la température est alors une fonction affine du taux de conversion. La stabilité exige que la température finale reste inférieure à une température maximale admissible.

### Q18
> [!INDICATION]
> « Adiabatique » signifie qu'il n'y a plus d'échange avec la paroi : poser $h = 0$ (ou supprimer le terme en $(T - T_p)$) dans l'équation (4).

#### Solution
$$\boxed{\frac{dT}{dt} = B\,\frac{dx}{dt}}$$

### Q19
> [!INDICATION]
> Intégrer l'équation de Q18 entre l'état initial ($T_0$, $x = 0$) et l'état courant ($T$, $x$) : $dT = B\,dx$.

#### Solution
$$\boxed{T = T_0 + B\,x}$$

### Q20
> [!INDICATION]
> En fin de réaction, $x = 1$ : calculer $T_f$ avec $T_0 = T_p = 320{,}0$ K et $B = 100$ K, puis comparer à $T_{max} = 1{,}25\,T_p$. Interpréter $B$.

#### Solution
$$T_f = T_0 + B$$

$$T_{max} = 1{,}25\,T_p$$

$$\boxed{T_f = 420\ \mathrm{K} > T_{max} = 400\ \mathrm{K} \ \Rightarrow \ \text{réacteur instable en marche adiabatique}}$$

Le paramètre $B$ est l'**élévation adiabatique de température pour une conversion totale** : c'est la variation de température du milieu si toute la chaleur dégagée par la réaction ($x$ passant de 0 à 1) restait accumulée dans le réacteur.

> [!METHODE]
> En adiabatique, $T$ et $x$ sont liés par une relation affine : on peut éliminer le temps et étudier la stabilité directement dans le plan $(x, T)$.

## Partie II — Traitement numérique des données expérimentales (Python)

**Rappel de cours — régression linéaire simple.** Modèle affine $y_i = a\,t_i + b$ pour $N$ points expérimentaux. Sous forme matricielle $Y = X\beta$ avec $X = [t,\ \mathbf{1}]$ (matrice $N \times 2$) et $\beta = \begin{pmatrix} a \\ b \end{pmatrix}$, la solution des moindres carrés est $\beta = (X^T X)^{-1} X^T Y$. En Python : `X.T @ X`, `X.T @ Y`, `np.linalg.inv`.

**II.1 — Détermination des paramètres d'un modèle par régression linéaire**

### Q21
> [!INDICATION]
> Écrire $X^T X$ et $X^T Y$ élément par élément en développant les produits matriciels (sommes sur les $N$ points). Quels sont les coefficients de la ligne $i$ de $X$ ?

#### Solution
$$X^{T}X = \begin{pmatrix} \sum_{i=1}^{N} t_i^{2} & \sum_{i=1}^{N} t_i \\ \sum_{i=1}^{N} t_i & N \end{pmatrix}$$

$$X^{T}Y = \begin{pmatrix} \sum_{i=1}^{N} t_i\,y_i \\ \sum_{i=1}^{N} y_i \end{pmatrix}$$

et les coefficients de la matrice $X$ ($N$ lignes, 2 colonnes) sont $X_{i,1} = t_i$ et $X_{i,2} = 1$. Le vecteur des paramètres est $\beta = \begin{pmatrix} a \\ b \end{pmatrix}$ (puisque $y_i = X_{i,1}a + X_{i,2}b = a t_i + b$).

### Q22
> [!INDICATION]
> Créer une matrice de zéros de dimensions $(N, 2)$ avec `np.zeros`, puis remplir la première colonne avec le vecteur des temps `t` (déjà créé) et la seconde avec des 1. Penser à l'indexation `X[:, 0]` (colonne 0).

#### Solution
```python
X = np.zeros((N, 2))     # matrice à N lignes et 2 colonnes
X[:, 0] = t              # première colonne : les t_i
X[:, 1] = 1.0            # deuxième colonne : des 1
```

### Q23
> [!INDICATION]
> Le produit matriciel se fait avec `@` (ou `np.dot`) : transposer avec `.T`. Quelles sont les dimensions du résultat ?

#### Solution
```python
A = X.T @ X              # A = X^T X
```

$A$ est une matrice **2 × 2**.

### Q24
> [!INDICATION]
> Même produit, avec le vecteur colonne $Y$ des $y_i$. Quelles sont les dimensions du résultat ?

#### Solution
```python
B = X.T @ Y              # B = X^T Y
```

$B$ est un vecteur colonne de dimensions **2 × 1**.

### Q25
> [!INDICATION]
> `numpy` fournit directement l'inverse d'une matrice carrée : `np.linalg.inv(M)`. Écrire une fonction `inv_mat(M)` à un argument qui renvoie cet inverse.

#### Solution
```python
def inv_mat(M):
    return np.linalg.inv(M)   # M est une matrice 2 x 2 ; renvoie son inverse
```

### Q26
> [!INDICATION]
> Il ne reste qu'à appliquer la formule $\beta = (X^T X)^{-1} X^T Y$ avec les matrices des Q23-Q24 et la fonction de Q25. Où se trouvent la pente et l'ordonnée à l'origine dans `beta` ?

#### Solution
```python
beta = inv_mat(A) @ B        # beta = (X^T X)^(-1) X^T Y, vecteur 2 x 1
a = beta[0, 0]               # pente du modèle y = a*t + b
b = beta[1, 0]               # ordonnée à l'origine
```

> [!METHODE]
> En régression linéaire, toujours écrire le modèle sous forme matricielle $Y = X\beta$ avant de coder : les formules des moindres carrés se lisent directement sur les dimensions (ici 2 paramètres, donc des matrices 2×2 et 2×1).

**Rappel de cours — Euler implicite et Newton-Raphson.** Pour $\dfrac{du}{dt} = f(t, u)$, le schéma d'Euler **implicite** à pas fixe $\Delta t$ écrit $u_{n+1} = u_n + \Delta t\,f(t_{n+1}, u_{n+1})$ : la dérivée est évaluée au point *futur*, ce qui stabilise les systèmes raides. Par un DL rétrograde à l'ordre 1, $u_n = u_{n+1} - \Delta t\,f(t_{n+1}, u_{n+1}) + o(\Delta t)$. L'équation implicite est non linéaire en $u_{n+1}$ : on la résout par **Newton-Raphson** sur le système $F(u) = 0$ : $u^{(j+1)} = u^{(j)} - J_F(u^{(j)})^{-1} F(u^{(j)})$, où $J_F$ est la matrice jacobienne des dérivées partielles.

**II.2 — Prédiction du comportement thermique du réacteur**

Le système (équation (6)) est $\dfrac{dx}{dt} = f_1(t,x,T)$, $\dfrac{dT}{dt} = f_2(t,x,T)$ avec $f_1 = k(T)(1-x)$, $f_2 = B k(T)(1-x) - (T-T_p)/\tau$ et $k(T) = k_0\exp(-E_a/(RT))$.

### Q27
> [!INDICATION]
> DL rétrograde de $x(t)$ à l'ordre 1 au voisinage de $t + \Delta t$ : écrire $x(t) = x(t+\Delta t) - \Delta t\,\dot{x}(t+\Delta t) + o(\Delta t)$, puis isoler $x(t+\Delta t)$.

#### Solution
$$\boxed{x(t+\Delta t) = x(t) + \Delta t\,\frac{dx}{dt}(t+\Delta t) + o(\Delta t)}$$

### Q28
> [!INDICATION]
> À l'ordre 0, la dérivée en $t+\Delta t$ s'approche par le quotient $\dfrac{x(t+\Delta t) - x(t)}{\Delta t}$ (taux d'accroissement rétrograde).

#### Solution
$$\boxed{\frac{dx}{dt}(t+\Delta t) \approx \frac{x(t+\Delta t) - x(t)}{\Delta t}}$$

### Q29
> [!INDICATION]
> Même DL rétrograde appliqué cette fois à la fonction $T(t)$.

#### Solution
$$\boxed{T(t+\Delta t) = T(t) + \Delta t\,\frac{dT}{dt}(t+\Delta t) + o(\Delta t)}$$

### Q30
> [!INDICATION]
> Même approximation de la dérivée pour $T$.

#### Solution
$$\boxed{\frac{dT}{dt}(t+\Delta t) \approx \frac{T(t+\Delta t) - T(t)}{\Delta t}}$$

### Q31
> [!INDICATION]
> Traduire le résultat de Q28 en notations discrètes : $x(t_n) = x_n$, $x(t_n + \Delta t) = x_{n+1}$.

#### Solution
$$\boxed{\left(\frac{dx}{dt}\right)_{n+1} = \frac{x_{n+1} - x_n}{\Delta t}}$$

### Q32
> [!INDICATION]
> Le schéma implicite s'écrit $x_{n+1} = x_n + \Delta t\times(\text{dérivée en } t_{n+1})$ ; remplacer cette dérivée par l'expression de Q31 évaluée avec $f_1$.

#### Solution
$$\boxed{x_{n+1} \approx x_n + \Delta t\,f_1(t_{n+1}, x_{n+1}, T_{n+1})}$$

### Q33
> [!INDICATION]
> Traduire Q30 en notations discrètes pour la température.

#### Solution
$$\boxed{\left(\frac{dT}{dt}\right)_{n+1} = \frac{T_{n+1} - T_n}{\Delta t}}$$

### Q34
> [!INDICATION]
> Même démarche que Q32 avec $f_2$.

#### Solution
$$\boxed{T_{n+1} \approx T_n + \Delta t\,f_2(t_{n+1}, x_{n+1}, T_{n+1})}$$

### Q35
> [!INDICATION]
> Mettre les équations de Q32 et Q34 sous la forme $F_1 = 0$, $F_2 = 0$ en passant tout au même membre : les inconnues sont $x_{n+1}$ et $T_{n+1}$.

#### Solution
$$\boxed{F_1(x_{n+1}, T_{n+1}) = x_{n+1} - x_n - \Delta t\,f_1(t_{n+1}, x_{n+1}, T_{n+1}) = 0}$$

$$\boxed{F_2(x_{n+1}, T_{n+1}) = T_{n+1} - T_n - \Delta t\,f_2(t_{n+1}, x_{n+1}, T_{n+1}) = 0}$$

### Q36
> [!INDICATION]
> La jacobienne est la matrice des dérivées partielles de $(F_1, F_2)$ par rapport à $(x_{n+1}, T_{n+1})$. Dériver d'abord $f_1$ et $f_2$ par rapport à $x$ et à $T$ (ne pas oublier la dérivée de $k(T)$ : $\dfrac{dk}{dT} = k\dfrac{E_a}{RT^2}$).

> [!INDICATION]
> $\dfrac{\partial f_1}{\partial x} = -k$, $\dfrac{\partial f_1}{\partial T} = (1-x)\dfrac{dk}{dT}$, $\dfrac{\partial f_2}{\partial x} = -Bk$, $\dfrac{\partial f_2}{\partial T} = B(1-x)\dfrac{dk}{dT} - \dfrac{1}{\tau}$.

#### Solution
$$J = \begin{pmatrix} 1 - \Delta t\,\dfrac{\partial f_1}{\partial x} & -\Delta t\,\dfrac{\partial f_1}{\partial T} \\[3mm] -\Delta t\,\dfrac{\partial f_2}{\partial x} & 1 - \Delta t\,\dfrac{\partial f_2}{\partial T} \end{pmatrix}$$

avec, en notant $k = k(T_{n+1})$ et $\dfrac{dk}{dT} = k\dfrac{E_a}{R T_{n+1}^2}$ :

$$\frac{\partial f_1}{\partial x} = -k$$

$$\frac{\partial f_1}{\partial T} = (1-x_{n+1})\,k\,\frac{E_a}{R\,T_{n+1}^{2}}$$

$$\frac{\partial f_2}{\partial x} = -B\,k$$

$$\frac{\partial f_2}{\partial T} = B\,(1-x_{n+1})\,k\,\frac{E_a}{R\,T_{n+1}^{2}} - \frac{1}{\tau}$$

### Q37
> [!INDICATION]
> Écrire une fonction `mat_Dg(x)` où `x` est le vecteur colonne $[x_{n+1}\,;\,T_{n+1}]$ à l'itération $j$. Calculer d'abord `k` puis `dk_dT` avec les globales, remplir les quatre coefficients de la jacobienne de Q36 et renvoyer une matrice `np.array` 2×2.

#### Solution
```python
def mat_Dg(x):
    # x : vecteur colonne [x_{n+1} ; T_{n+1}] à l'itération j
    # globales : dt = 0.01, k0 = 5.0, Ea = 20000.0, B = 100.0, tau = 75, R = 8.314, T_p = 320.0
    k = k0 * np.exp(-Ea / (R * x[1, 0]))
    dk_dT = k * Ea / (R * x[1, 0]**2)          # dk/dT = k * Ea/(R*T^2)
    dF1_dx = 1 - dt * (-k)                     # 1 + dt*k
    dF1_dT = -dt * (1 - x[0, 0]) * dk_dT
    dF2_dx = -dt * (-B * k)                    # dt*B*k
    dF2_dT = 1 - dt * (B * (1 - x[0, 0]) * dk_dT - 1/tau)
    return np.array([[dF1_dx, dF1_dT],
                     [dF2_dx, dF2_dT]])
```

> [!PIEGE]
> Indexation : `x` est un vecteur colonne, donc ses éléments sont `x[0, 0]` et `x[1, 0]`, pas `x[0]` et `x[1]` (qui donneraient des tableaux de taille 1, source d'erreurs avec `@`).

### Q38
> [!INDICATION]
> Formule de récurrence de Newton (équation (8)) : $x^{(j+1)} = x^{(j)} - J^{-1}F$. Construire le vecteur $F = [F_1\,;\,F_2]$ de Q35 évalué en $x_{old}$, appeler `inv_mat(mat_Dg(x_old))` (Q25, Q37), et faire le produit matriciel.

#### Solution
```python
# x_old : vecteur [x_{n+1}^{(j)} ; T_{n+1}^{(j)}]
F = np.array([[x_old[0, 0] - X_euleri[i] - dt * f1(t_euleri[i+1], x_old[0, 0], x_old[1, 0])],
              [x_old[1, 0] - T_euleri[i] - dt * f2(t_euleri[i+1], x_old[0, 0], x_old[1, 0])]])
x_new = x_old - inv_mat(mat_Dg(x_old)) @ F     # itération j -> j+1
```

### Q39
> [!INDICATION]
> Boucle `while` dont la condition porte sur $|T^{(j+1)} - T^{(j)}| \le 10^{-5}$ K. Initialiser avec $x^{(0)} = 0{,}5$ et $T^{(0)} = T_p + B/2$, et recopier le calcul de `x_new` de Q38 à l'intérieur de la boucle (sans oublier de mettre à jour `x_old`).

#### Solution
```python
x_old = np.array([[0.5], [T_p + B/2]])   # valeurs initiales
ecart = 1.0                              # pour entrer dans la boucle
while ecart > 1e-5:
    # calcul de x_new à partir de x_old (code de la Q38) :
    F = np.array([[x_old[0, 0] - X_euleri[i] - dt * f1(t_euleri[i+1], x_old[0, 0], x_old[1, 0])],
                  [x_old[1, 0] - T_euleri[i] - dt * f2(t_euleri[i+1], x_old[0, 0], x_old[1, 0])]])
    x_new = x_old - inv_mat(mat_Dg(x_old)) @ F
    ecart = abs(x_new[1, 0] - x_old[1, 0])   # condition d'arrêt sur la température
    x_old = x_new
```

> [!METHODE]
> Newton-Raphson converge très vite (quadratiquement) quand l'initialisation est raisonnable : ici, $x = 0{,}5$ et $T = T_p + B/2$ encadrent bien la solution cherchée.

### Q40
> [!INDICATION]
> Le nombre d'intervalles est le quotient de la durée totale par le pas, arrondi à l'entier inférieur (`int`).

#### Solution
```python
N = int((t_f - t_0) / dt)      # t_0 = 0 s, t_f = 1000 s, dt = 0.01 s
```

$$N = \frac{t_f - t_0}{\Delta t}$$

$$\boxed{N = 100\,000 \ \text{intervalles}}$$

### Q41
> [!INDICATION]
> Créer les trois vecteurs de taille $N+1$ (`t_euleri` par `np.linspace`, `X_euleri` et `T_euleri` par `np.zeros`), initialiser avec $x_0 = 0$ et $T_0 = T_p$, puis boucler sur les $N$ pas : à chaque pas, appeler la boucle de Newton (Q38–Q39) pour obtenir $x_{i+1}, T_{i+1}$ et les stocker.

#### Solution
```python
N = int((t_f - t_0) / dt)                 # Q40 : N = 100000
t_euleri = np.linspace(t_0, t_f, N + 1)   # vecteur des temps
X_euleri = np.zeros(N + 1)                # vecteur des x_i
T_euleri = np.zeros(N + 1)                # vecteur des T_i
X_euleri[0] = 0.0                         # x(0) = 0
T_euleri[0] = T_p                         # T(0) = T_p = 320.0 K
for i in range(N):
    x_old = np.array([[X_euleri[i]], [T_euleri[i]]])   # init : pas précédent
    ecart = 1.0
    while ecart > 1e-5:                   # Newton-Raphson (Q38-Q39)
        F = np.array([[x_old[0, 0] - X_euleri[i] - dt * f1(t_euleri[i+1], x_old[0, 0], x_old[1, 0])],
                      [x_old[1, 0] - T_euleri[i] - dt * f2(t_euleri[i+1], x_old[0, 0], x_old[1, 0])]])
        x_new = x_old - inv_mat(mat_Dg(x_old)) @ F
        ecart = abs(x_new[1, 0] - x_old[1, 0])
        x_old = x_new
    X_euleri[i+1] = x_new[0, 0]
    T_euleri[i+1] = x_new[1, 0]
```

> [!PIEGE]
> `np.linspace(t_0, t_f, N+1)` crée $N+1$ points (de 0 à $N$), ce qui correspond bien aux $N$ intervalles de la boucle `for i in range(N)`.

### Q42
> [!INDICATION]
> Deux courbes sur le même graphique avec `plt.plot`, des labels (`label`, `plt.xlabel`, `plt.ylabel`, `plt.title`, `plt.legend`) puis `plt.show()`.

#### Solution
```python
plt.plot(t_euleri, X_euleri, label='conversion x')
plt.plot(t_euleri, T_euleri, label='température T (K)')
plt.xlabel('t (s)')
plt.ylabel('x (-) / T (K)')
plt.title('Évolution de la conversion et de la température du réacteur')
plt.legend()
plt.show()
```

On obtient les courbes de la figure 5 : la conversion $x$ croît de 0 vers 1 ; la température $T$ part de $T_p = 320$ K, **monte** (la réaction exothermique l'emporte d'abord sur le refroidissement) jusqu'à un pic, puis **redescend vers $T_p$** avec le temps caractéristique $\tau = 75$ s une fois la réaction achevée (avec $k_0 = 5{,}0\ \mathrm{s^{-1}}$, $E_a = 20\,000\ \mathrm{J\,mol^{-1}}$, $B = 100$ K, $\tau = 75$ s).

> [!METHODE]
> Euler implicite plutôt qu'explicite ici parce que le système est **raide** (la température évolue vite devant la conversion) : le schéma implicite reste stable avec un pas $\Delta t = 0{,}01$ s bien supérieur à la constante de temps de la réaction.

## Bilan

**Méthodes à retenir** :

- **Bilan thermique d'une phase liquide** : $\rho V c_p\,dT/dt = P_{re\c{c}ue} - hS(T - T_p)$, forme canonique $\dfrac{dT}{dt} = \Theta + \dfrac{T_p - T}{\tau}$ avec $\tau = \dfrac{\rho V c_p}{hS}$ ; refroidissement = exponentielle décroissante, $\tau$ lu comme l'inverse de la pente de $\ln(T - T_p)$ (Q1–Q7).
- **Cinétique et bilan couplé** : $v = k c_A$, Arrhenius $k = k_0 e^{-E_a/(RT)}$, $\dfrac{dx}{dt} = k(T)(1-x)$, bilan enthalpique $\dfrac{dT}{dt} = B\dfrac{dx}{dt} - \dfrac{T-T_p}{\tau}$ avec $B = \dfrac{-\Delta_r H^\circ c_{A0}}{\rho c_p}$ (élévation adiabatique totale, ici 100 K) (Q8–Q17).
- **Stabilité adiabatique** : $T = T_0 + Bx$ ; critère $T_f \le 1{,}25\,T_p$ — ici $T_f = 420$ K > 400 K, réacteur **instable** (Q18–Q20).
- **Régression linéaire en Python** : $Y = X\beta$, $\beta = (X^TX)^{-1}X^TY$, $X = [t,\ \mathbf{1}]$ ; code `X.T @ X`, `X.T @ Y`, `np.linalg.inv` (Q21–Q26).
- **Euler implicite + Newton-Raphson** : $u_{n+1} = u_n + \Delta t f(t_{n+1}, u_{n+1})$ par DL rétrograde ; à chaque pas, résoudre $F(u_{n+1}) = 0$ par $u^{(j+1)} = u^{(j)} - J^{-1}F$ avec la jacobienne des dérivées partielles ; intégration sur $[0; 1000]$ s, $\Delta t = 0{,}01$ s (Q27–Q42).

**Pré-requis à revoir** : premier principe et loi de Newton (transferts thermiques), cinétique formelle (ordre 1, Arrhenius), bilans de matière en réacteur fermé, taux de conversion, moindres carrés matriciels, méthodes numériques (Euler explicite/implicite, DL, Newton-Raphson scalaire et vectoriel), `numpy` (`zeros`, `linspace`, `.T`, `@`, `linalg.inv`) et `matplotlib.pyplot` (`plot`, `xlabel`, `ylabel`, `title`, `legend`, `show`).

**Questions classiques transposables** : Q3/Q7 (identification de $\tau$ et $h$ par deux expériences), Q15 (bilan enthalpique couplé réaction/échange), Q20 (critère de stabilité adiabatique $T_f$ vs $T_{max}$), Q21–Q26 (régression linéaire matricielle en Python), Q35–Q39 (Newton-Raphson à 2 inconnues dans une boucle temporelle).

**Limites** : la figure 2a (valeur asymptotique ≈ 40 K en Q3) et la figure 5 (allure des courbes en Q42) sont des images non OCRisées ; la valeur de Q3 est recoupée avec l'ordonnée à l'origine 3,68 de la figure 3 ($e^{3{,}68} \approx 39{,}6$ K) et avec $\tau = 75$ s redonné en Q37 — voir la revue pour le détail des limites de la source.
