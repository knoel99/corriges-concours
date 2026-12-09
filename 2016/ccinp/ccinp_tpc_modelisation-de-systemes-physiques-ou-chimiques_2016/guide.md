# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Modélisation, filière TPC, concours CCINP, session 2016 (jeudi 5 mai, 8 h – 12 h, soit 4 h, calculatrices autorisées, sujet de 16 pages avec annexes Python/Scilab). Le sujet porte sur la **détermination du coefficient de transfert $k_L$ (m.s⁻¹) d'un polluant A d'un gaz vers un solvant liquide**, paramètre indispensable au dimensionnement des colonnes d'absorption utilisées pour la dépollution des gaz (exemple : absorption du CO₂ des gaz de combustion par un solvant aminé).

**Principe de la mesure.** On utilise un réacteur biphasique gaz-liquide de laboratoire, isotherme, alimenté par un débit variable de A ajusté au cours du temps pour maintenir la pression de la phase gazeuse constante. Comme A est seul dans la phase gazeuse, la loi de Dalton donne $p_{tot} = p_A$, et à l'interface $p_A^* = p_A = 1{,}0$ bar. On enregistre le débit molaire d'entrée $F_A(t)$. Deux expériences sont exploitées via le fichier « data.txt » (colonne 1 : temps $t$ en s ; colonne 2 : $F_{A,exp1}$ ; colonne 3 : $F_{A,exp2}$) :

- **expérience 1** (absorption physique seule) : elle livre le produit $k_L a$, où $a$ est l'aire interfaciale par unité de volume de liquide (m².m⁻³) ;
- **expérience 2** (solvant contenant le réactif B, réaction $\mathrm{A}+\mathrm{B}\to$ produits, d'ordre 1 par rapport à chaque réactif) : elle livre $a$, donc $k_L$ séparément.

**Découpage et notions mobilisées** — 40 questions en deux parties :

- **Partie II — Modélisation (Q1.1 à Q2.7)** : loi de Henry, bilans de matière sur réacteur ouvert agité permanent (phase gazeuse) et semi-fermé agité transitoire (phase liquide), EDO linéaire du premier ordre, vitesse apparente de réaction avec diffusion (régime rapide).
- **Partie III — Traitement numérique (Q3.1 à Q3.15)** : chargement de données (`np.loadtxt`), tracé, méthode des moindres carrés, algorithme de Nelder-Mead en dimension 1, tri par sélection, résolution du système d'EDO par la méthode d'Euler à pas fixe, intégration par les trapèzes. Langage au choix (Python ou Scilab) mais un seul pour tout le sujet.

**Données numériques** : $H = 26{,}0$ bar.L.mol⁻¹ ; $p_A = p_A^* = 1{,}0$ bar ; $C_{B0} = 1000{,}0$ mol.m⁻³ ; $D_A = 1{,}83\times10^{-9}$ m².s⁻¹ ; $k = 0{,}10$ m³.mol⁻¹.s⁻¹ ; $\Delta t_{exp} = 10$ s (tableau 1) ; résultats d'optimisation donnés par l'énoncé : $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹ (Q3.4) et $a_{opt} = 10{,}0$ m².m⁻³ (Q3.11), d'où $k_L = 5{,}0\times10^{-4}$ m.s⁻¹.

**Difficulté et gestion du temps.** 4 h pour 40 questions : environ 6 minutes par question. Les questions courtes et sûres (Q1.1, Q1.2, Q1.6–Q1.10, Q2.2, Q2.4, Q2.6, Q3.1, Q3.4, Q3.5, Q3.11, Q3.12, Q3.13) rapportent vite des points et ne doivent pas être laissées de côté ; les questions de code (Q3.2, Q3.3, Q3.6, Q3.8, Q3.9, Q3.10, Q3.14, Q3.15) demandent de la précision sur la syntaxe et des commentaires. On choisira **Python** (ou Scilab) dès le départ et on s'y tient.

**Limite de la source** : extraction texte du PDF sans OCR des équations et figures ; les symboles mathématiques sont illisibles dans le texte extrait et les notations ($k_L$, $a$, $C_A^*$, $v_{app}$, …) ont été reconstruites de façon cohérente avec les unités de l'énoncé et les signatures des fonctions G et H de la partie III.2. Les figures 1 à 7 sont des schémas ; le tableau 1 n'est visible que sur ses six premières lignes. Aucun résultat chiffré non présent dans l'énoncé n'est inventé.

## Partie II — Modélisation des phénomènes

**II.1 — Cas où le solvant ne contient pas le réactif B.** Le transfert de A à l'interface est régi par la diffusion dans la couche limite ; à l'interface, la loi de Henry relie $p_A^*$ et $C_A^*$. **Rappel de cours** : dans un réacteur ouvert parfaitement agité en régime permanent, il n'y a pas d'accumulation (bilan : entrée = sortie) ; dans un réacteur semi-fermé agité en régime transitoire, accumulation = entrée ; les grandeurs intensives y sont homogènes.

### Q1.1
> [!INDICATION]
> La loi de Henry dit que la concentration de gaz dissous est proportionnelle à la pression partielle à l'équilibre ; s'appuyer sur l'analyse dimensionnelle pour placer la constante H (donnée en bar.L.mol⁻¹).

> [!INDICATION]
> Avec $p_A^*$ en bar et $H$ en bar.L.mol⁻¹, la concentration sort en mol.L⁻¹ ; convertir en mol.m⁻³ (1 L = 10⁻³ m³, donc 1 mol.L⁻¹ = 10³ mol.m⁻³).

#### Solution
La loi de Henry s'écrit, dimensionnellement (bar = bar.L.mol⁻¹ × mol.L⁻¹) :

$$
p_A^* = H\,C_A^*
$$

$$
C_A^* = \frac{p_A^*}{H} = \frac{1{,}0\ \text{bar}}{26{,}0\ \text{bar.L.mol}^{-1}} = 3{,}85\times10^{-2}\ \text{mol.L}^{-1}
$$

$$
\boxed{C_A^* = 38{,}5\ \text{mol.m}^{-3}}
$$

> [!METHODE]
> Loi de Henry : toujours commencer par l'analyse dimensionnelle pour savoir où placer H, puis convertir les unités (L ↔ m³) en dernier.

### Q1.2
> [!INDICATION]
> Écrire la dimension de chaque facteur de l'expression (m.s⁻¹, m².m⁻³, mol.m⁻³, m³) et faire le produit.

#### Solution
$$
[k_L\,a\,(C_A^*-C_A)\,V_L] = \text{m.s}^{-1} \times \text{m}^{2}.\text{m}^{-3} \times \text{mol.m}^{-3} \times \text{m}^{3} = \text{mol.s}^{-1}
$$

**L'expression $k_L\,a\,(C_A^*-C_A)\,V_L$ est bien homogène à un débit molaire (mol.s⁻¹).**

> [!PIEGE]
> $a$ est une aire **par unité de volume** (m².m⁻³ = m⁻¹), pas une aire : ne pas oublier le m⁻¹ dans le bilan dimensionnel.

### Q1.3
> [!INDICATION]
> À $t=0$, $C_A = 0$ et $C_A^* > 0$ : quel est le signe de $(C_A^* - C_A)$ ? Que devient ce terme quand $C_A$ approche $C_A^*$ ?

#### Solution
Tant que $C_A < C_A^*$, le terme $k_L\,a\,(C_A^*-C_A)\,V_L$ est **positif** : A pénètre dans le liquide et $C_A$ **croît au cours du temps**. Quand $C_A \to C_A^*$, le terme tend vers 0 et la croissance s'arrête : $C_A$ tend asymptotiquement vers $C_A^*$.

### Q1.4
> [!INDICATION]
> Régime permanent, pas d'accumulation, pas de réaction en phase gazeuse : le bilan s'écrit entrée = sortie. Quels sont les deux débits molaires qui traversent la phase gazeuse ?

#### Solution
Bilan sur A dans la phase gazeuse (réacteur ouvert parfaitement agité, régime permanent) :

$$
F_A - F_A^* = 0
$$

- **terme d'entrée** : $F_A$, débit molaire de A entrant dans le réacteur (ajusté pour maintenir $p_A$ constante) ;
- **terme de sortie** : $F_A^*$, débit molaire de A quittant la phase gazeuse à travers l'interface.

$$
\boxed{F_A = F_A^*}
$$

> [!METHODE]
> Bilan de matière en régime permanent : accumulation nulle, donc somme des débits entrants = somme des débits sortants.

### Q1.5
> [!INDICATION]
> Réacteur semi-fermé agité en transitoire : accumulation = entrée. Exprimer la quantité $n_A = C_A V_L$ et le débit d'entrée $F_A^*$.

#### Solution
Bilan sur A dans la phase liquide :

$$
\frac{d(C_A V_L)}{dt} = F_A^* = k_L\,a\,(C_A^*-C_A)\,V_L
$$

- **terme d'entrée** : $F_A^* = k_L\,a\,(C_A^*-C_A)\,V_L$ ;
- **terme d'accumulation** : $\dfrac{d(C_A V_L)}{dt}$.

### Q1.6
> [!INDICATION]
> $V_L$ est constant au cours du temps : simplifier le bilan de Q1.5.

#### Solution
$$
V_L\frac{dC_A}{dt} = k_L\,a\,(C_A^*-C_A)\,V_L
$$

$$
\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A)}
$$

### Q1.7
> [!INDICATION]
> L'EDO est linéaire du premier ordre à coefficients constants. Poser $u = C_A^* - C_A$ pour se ramener à une équation du type $du/dt = -k\,u$, et utiliser la condition initiale.

> [!INDICATION]
> La solution de $du/dt = -\lambda u$ avec $u(0) = u_0$ est $u(t) = u_0 e^{-\lambda t}$ ; revenir à $C_A = C_A^* - u$.

#### Solution
Avec $u = C_A^* - C_A$ :

$$
\frac{du}{dt} = -k_L\,a\,u
$$

$$
u(0) = C_A^* - 0 = C_A^*
$$

$$
u(t) = C_A^* e^{-k_L a t}
$$

$$
\boxed{C_A(t) = C_A^*\left(1 - e^{-k_L a t}\right)}
$$

> [!METHODE]
> EDO linéaire du 1er ordre : changement de variable pour annuler le terme constant, solution exponentielle, constante fixée par la condition initiale. Constante de temps du transfert : $\tau = 1/(k_L a)$.

### Q1.8
> [!INDICATION]
> Donner l'expression de $C_A(t)$ et vérifier deux choses : la valeur à $t=0$ et le sens de variation.

#### Solution
$$
C_A(t) = C_A^*\left(1 - e^{-k_L a t}\right)
$$

Vérification : $C_A(0) = 0$ et $\dfrac{dC_A}{dt} = k_L a C_A^* e^{-k_L a t} > 0$ : $C_A$ croît de 0 vers $C_A^*$, conformément à Q1.3 (le terme de transfert reste positif tant que $C_A < C_A^*$).

### Q1.9
> [!INDICATION]
> En régime permanent, $F_A = F_A^*$ (Q1.4) : remplacer $C_A$ par l'expression de Q1.8 dans $F_A^* = k_L a (C_A^*-C_A) V_L$. Vérifier l'homogénéité (déjà fait en Q1.2).

#### Solution
$$
F_A(t) = F_A^*(t) = k_L\,a\,V_L\,(C_A^* - C_A(t))
$$

$$
\boxed{F_A(t) = k_L\,a\,V_L\,C_A^*\,e^{-k_L a t}}
$$

Homogénéité : $k_L a V_L C_A^*$ est en mol.s⁻¹ (Q1.2) ; l'exposant $-k_L a t$ est sans dimension (s⁻¹ × s).

> [!PIEGE]
> Ne pas écrire $F_A(t) = k_L a C_A^* V_L (1 - e^{-k_L a t})$ : c'est $C_A^* - C_A = C_A^* e^{-k_L a t}$ qui intervient, pas $C_A$.

### Q1.10
> [!INDICATION]
> Lire les limites quand $t \to \infty$ directement sur les expressions de Q1.8 et Q1.9.

#### Solution
$$
\boxed{\lim_{t\to\infty} F_A(t) = 0}
$$

$$
\boxed{\lim_{t\to\infty} C_A(t) = C_A^*}
$$

À l'équilibre de Henry, il n'y a plus de gradient moteur : le débit d'entrée s'annule.

**II.2 — Cas où le réactif B est présent dans le solvant.** La réaction $\mathrm{A}+\mathrm{B}\to$ produits a lieu en phase liquide ; la vitesse apparente de réaction, impactée par la diffusion de A dans la couche limite, est donnée par :

$$
v_{app} = a\,C_A^*\sqrt{D_A\,k\,C_B}
$$

### Q2.1
> [!INDICATION]
> La réaction a-t-elle lieu en phase gazeuse ? B passe-t-il en phase gazeuse ? Le bilan de Q1.4 est-il affecté ?

#### Solution
**Non.** La réaction est uniquement en phase liquide et B ne passe pas en phase gazeuse ; en phase gazeuse, A transite sans réagir, en régime permanent : le bilan reste

$$
F_A = F_A^*
$$

### Q2.2
> [!INDICATION]
> Dimensionner d'abord le contenu de la racine ($D_A$, $k$, $C_B$), puis la racine, puis le produit complet par $a$ et $C_A^*$. Penser « vitesse volumique de réaction ».

#### Solution
$$
[D_A\,k\,C_B] = \text{m}^{2}.\text{s}^{-1} \times \text{m}^{3}.\text{mol}^{-1}.\text{s}^{-1} \times \text{mol.m}^{-3} = \text{m}^{2}.\text{s}^{-2}
$$

$$
\left[\sqrt{D_A k C_B}\right] = \text{m.s}^{-1}
$$

$$
[v_{app}] = \text{m}^{-1} \times \text{mol.m}^{-3} \times \text{m.s}^{-1} = \text{mol.m}^{-3}.\text{s}^{-1}
$$

**Unité SI de $v_{app}$ : mol·m⁻³·s⁻¹** (vitesse volumique de réaction).

> [!METHODE]
> Une vitesse de réaction volumique est toujours en mol.m⁻³.s⁻¹ en SI : c'est un test rapide de cohérence dimensionnelle.

### Q2.3
> [!INDICATION]
> Reprendre le bilan de Q1.5 et ajouter un terme de consommation de A par la réaction. Attention : la réaction consomme A, le signe de ce terme est négatif.

#### Solution
$$
\frac{d(C_A V_L)}{dt} = k_L\,a\,(C_A^*-C_A)\,V_L - v_{app}\,V_L
$$

Le terme de réaction $-v_{app} V_L$ est **négatif** (consommation de A).

> [!PIEGE]
> Le signe du terme de réaction : dans un bilan, une espèce consommée par réaction apparaît avec un signe **moins**.

### Q2.4
> [!INDICATION]
> $V_L$ constant : simplifier.

#### Solution
$$
\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - v_{app}}
$$

### Q2.5
> [!INDICATION]
> B est dans un réacteur fermé parfaitement agité : pas d'entrée, pas de sortie de B. B est consommé par la réaction (stoichiométrie 1:1 avec A). Bilan : accumulation = terme de réaction.

#### Solution
$$
\frac{d(C_B V_L)}{dt} = -v_{app}\,V_L
$$

### Q2.6
> [!INDICATION]
> $V_L$ constant : simplifier le bilan de Q2.5.

#### Solution
$$
\boxed{\frac{dC_B}{dt} = -v_{app}}
$$

### Q2.7
> [!INDICATION]
> Assembler les deux EDO de Q2.4 et Q2.6 en développant $v_{app} = a C_A^* \sqrt{D_A k C_B}$. Ne pas oublier les conditions initiales $C_A(0)=0$ et $C_B(0)=C_{B0}$.

#### Solution
$$
\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - a\,C_A^*\sqrt{D_A\,k\,C_B}}
$$

$$
\boxed{\frac{dC_B}{dt} = -a\,C_A^*\sqrt{D_A\,k\,C_B}}
$$

Conditions initiales : $C_A(0) = 0$ ; $C_B(0) = C_{B0} = 1000{,}0$ mol.m⁻³.

#### Compléments de cours — Partie II (bilans de matière, loi de Henry, EDO)

**Loi de Henry.** À l'équilibre gaz-liquide, à température constante, la concentration de gaz dissous est proportionnelle à sa pression partielle : $p_A = H C_A$ (avec $H$ en bar.L.mol⁻¹ si $C_A$ est en mol.L⁻¹). Ici, A étant seul en phase gazeuse, $p_A^* = p_A = 1{,}0$ bar à l'interface, d'où $C_A^* = 1000/26{,}0 \approx 38{,}5$ mol.m⁻³ (Q1.1).

**Bilans de matière sur les réacteurs idéaux.** Réacteur ouvert agité en régime permanent : pas d'accumulation, entrée = sortie (Q1.4 : $F_A = F_A^*$). Réacteur semi-fermé agité en transitoire : $\dfrac{dn_A}{dt} = F_{entrée}$ (Q1.5). Réacteur fermé agité : $\dfrac{dn_B}{dt} = r V$ avec le signe de la réaction (Q2.5). Si le volume est constant, il se simplifie et il reste une EDO sur la concentration (Q1.6, Q2.4, Q2.6).

**Transfert gaz-liquide.** Le débit molaire traversant l'interface est $F_A^* = k_L a (C_A^* - C_A) V_L$ : force motrice = écart de concentration, conductance $k_L$ (m.s⁻¹), aire interfaciale volumique $a$ (m⁻¹). L'homogénéité (Q1.2) donne bien des mol.s⁻¹.

**Absorption avec réaction chimique (régime rapide).** Quand la réaction est rapide devant la diffusion, A est consommé dans la couche limite et la vitesse apparente de réaction par unité de volume de liquide vaut $v_{app} = a C_A^* \sqrt{D_A k C_B}$ (nombre de Hatta $\mathrm{Ha} = \sqrt{D_A k C_B}/k_L$). Elle est en mol.m⁻³.s⁻¹ (Q2.2). Le bilan sur A comporte alors un terme de consommation $-v_{app}$ (Q2.3), et B, non volatil, est consommé au même taux (Q2.5–Q2.7).

**EDO linéaire du premier ordre.** $\dfrac{dC_A}{dt} = k_L a (C_A^* - C_A)$ se résout par $u = C_A^* - C_A$ : $u(t) = C_A^* e^{-k_L a t}$, donc $C_A(t) = C_A^*(1 - e^{-k_L a t})$ et $F_A(t) = k_L a V_L C_A^* e^{-k_L a t}$ (Q1.7–Q1.9). Constante de temps $\tau = 1/(k_L a)$ ; à $t \to \infty$, $C_A \to C_A^*$ et $F_A \to 0$ (Q1.10).

## Partie III — Traitement numérique des données expérimentales

On choisit **Python** (numpy + matplotlib), un seul langage pour tout le sujet. Constantes du problème :

```python
import numpy as np
import matplotlib.pyplot as plt

C_Aetoile = 1000*1.0/26.0   # mol.m-3, C_A* (Q1.1) : 38,5
V_L = 1.0e-3                # m3, volume de la phase liquide (constante)
C_B0 = 1000.0               # mol.m-3, concentration initiale de B
D_A = 1.83e-9               # m2.s-1
k = 0.10                    # m3.mol-1.s-1
kla_opt = 5.0e-3            # s-1, (k_L a)_opt (Q3.4)
a_opt = 10.0                # m2.m-3, a_opt (Q3.11)
```

**Rappel de cours** : méthode des moindres carrés ($S = \sum (y_{exp} - y_{th})^2$ à minimiser) ; Nelder-Mead en dimension 1 (simplexe = segment, transformations : réflexion, étirement, contraction) ; méthode d'Euler explicite à pas fixe ; intégration par les trapèzes ; tri par sélection ($O(n^2)$).

**III.1 — Détermination du produit $k_L a$ (expérience 1).**

### Q3.1.a
> [!INDICATION]
> Charger le fichier texte en tableau avec `np.loadtxt` (les colonnes sont séparées par des espaces), puis extraire chaque colonne par slicing. Le nombre de points est la longueur du vecteur temps.

#### Solution
```python
data = np.loadtxt('data.txt', delimiter=' ')   # tableau N x 3
t_exp   = data[:, 0]      # temps (s)
Fa_exp1 = data[:, 1]      # debit molaire exp. 1 (mol.s-1), sans reaction
Fa_exp2 = data[:, 2]      # debit molaire exp. 2 (mol.s-1), avec reaction
N = len(t_exp)            # nombre de points experimentaux
```

> [!PIEGE]
> En Python, les indices commencent à 0 : la première colonne s'obtient avec `data[:, 0]` (avec `usecols=[0]` de `np.loadtxt`, la première colonne porte aussi le numéro 0).

### Q3.1.b
> [!INDICATION]
> Un graphe = `plt.plot(x, y)` puis libellés et `plt.show()`.

#### Solution
```python
plt.plot(t_exp, Fa_exp1, 'o')
plt.xlabel('t (s)')
plt.ylabel('F_A (mol.s-1)')
plt.title('Absorption physique seule (experience 1)')
plt.show()
```

### Q3.2
> [!INDICATION]
> Le modèle de Q1.9 s'écrit $F_{A,th}(t) = kla \cdot V_L \cdot C_A^* \cdot e^{-kla\,t}$ (notation formelle $F_{A,th}(t, kla)$ si Q1.9 n'a pas été trouvée). Vectoriser le calcul sur tout le vecteur `t_exp`, puis sommer les carrés des écarts.

> [!INDICATION]
> La fonction `smc` prend en argument le paramètre à ajuster `kla` et les deux vecteurs expérimentaux, et retourne la somme quadratique S.

#### Solution
```python
def smc(kla, t_exp, Fa_exp1):
    # modele de Q1.9 : F_A,th = kla * V_L * C_A* * exp(-kla*t)
    Fa_th = kla * V_L * C_Aetoile * np.exp(-kla * t_exp)
    S = np.sum((Fa_exp1 - Fa_th)**2)   # somme quadratique des ecarts
    return S
```

> [!METHODE]
> Moindres carrés : on ajuste le paramètre du modèle en minimisant la somme des carrés des écarts entre valeurs expérimentales et valeurs théoriques ; en numpy, tout se vectorise (pas de boucle).

### Q3.3.a
> [!INDICATION]
> Comparer $f(x_Z)$ et $f(x_E)$ et échanger les deux abscisses si nécessaire, pour que le point Z soit le « meilleur » (f le plus petit).

#### Solution
```python
if f(xZ) > f(xE):
    xZ, xE = xE, xZ     # echange pour avoir f(xZ) <= f(xE)
```

### Q3.3.b
> [!INDICATION]
> Suivre les étapes de l'énoncé : réflexion $x_C = x_Z + (x_Z - x_E)$ ; si la réflexion améliore le meilleur point, étirer ($x_\Phi = x_Z + 2(x_Z - x_E)$) et choisir entre C et Φ ; sinon contracter ($x_\Psi = x_E + \frac{1}{2}(x_Z - x_E)$) et, à défaut, rétrécir (homothétie de rapport −1 de centre Z).

#### Solution
```python
# 1) reflexion de E par rapport a Z
xC = xZ + (xZ - xE)
if f(xC) < f(xZ):
    # 2a) etirement dans la direction de la reflexion
    xP = xZ + 2*(xZ - xE)
    if f(xC) < f(xP):
        xE = xC          # la reflexion suffit
    else:
        xE = xP          # le point etire est encore meilleur
else:
    # 2b) contraction
    xPsi = xE + 0.5*(xZ - xE)
    if f(xPsi) < f(xZ):
        xE = xPsi
    else:
        xE = xZ + 0.5*(xZ - xE)   # homothetie de rapport -1, centre Z
```

> [!METHODE]
> Nelder-Mead en dimension 1 : à chaque itération, le « mauvais » sommet E est remplacé par réflexion, étirement ou contraction selon la comparaison des valeurs de f ; le segment se déplace et se réduit vers un minimum (éventuellement local).

### Q3.3.c
> [!INDICATION]
> Boucle `while` avec deux conditions d'arrêt : l'écart relatif $|x_E - x_Z|/|x_Z| < 10^{-4}$ et le nombre d'itérations `n < N_max = 1000`. Initialiser le segment à $x_Z = 1$, $x_E = 10^{-5}$.

#### Solution
```python
xZ, xE = 1.0, 1e-5        # segment initial
N_max = 1000              # nombre maximum d'iterations
n = 0
while abs(xE - xZ)/abs(xZ) > 1e-4 and n < N_max:
    # une iteration de Nelder-Mead (reindexation + transformation, Q3.3.a-b)
    if f(xZ) > f(xE):
        xZ, xE = xE, xZ
    xC = xZ + (xZ - xE)
    if f(xC) < f(xZ):
        xP = xZ + 2*(xZ - xE)
        if f(xC) < f(xP):
            xE = xC
        else:
            xE = xP
    else:
        xPsi = xE + 0.5*(xZ - xE)
        if f(xPsi) < f(xZ):
            xE = xPsi
        else:
            xE = xZ + 0.5*(xZ - xE)
    n += 1
```

> [!PIEGE]
> Ne pas oublier la réindexation à l'intérieur de la boucle (l'ordre des sommets change d'une itération à l'autre), et incrémenter le compteur à chaque passage.

### Q3.4
> [!INDICATION]
> Réutiliser le modèle de Q1.9 avec la valeur optimisée $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹ : calculer le vecteur des débits théoriques aux mêmes instants que les données.

#### Solution
```python
kla_opt = 5.0e-3     # s-1, valeur optimisee de k_L*a
Fa_th = kla_opt * V_L * C_Aetoile * np.exp(-kla_opt * t_exp)
```

### Q3.5
> [!INDICATION]
> Superposer deux courbes sur le même graphe : les points expérimentaux (marqueurs) et la courbe théorique (trait continu). Quel renseignement apporte cette superposition ?

#### Solution
```python
plt.plot(t_exp, Fa_exp1, 'o', label='experimental')
plt.plot(t_exp, Fa_th, '-', label='theorique')
plt.xlabel('t (s)')
plt.ylabel('F_A (mol.s-1)')
plt.legend()
plt.show()
```

**Intérêt** : la comparaison visuelle valide (ou invalide) à la fois le modèle de Q1.9 et la valeur optimisée de $k_L a$ ; un écart systématique des points à la courbe signale un mauvais modèle ou une optimisation non convergée.

### Q3.6
> [!INDICATION]
> Tri par sélection : à l'itération $i$, chercher l'indice du plus petit $f(sommet)$ parmi les sommets $i, i+1, \dots, n$, puis échanger ce sommet avec le sommet $i$. La fonction $f$ est déjà définie.

> [!INDICATION]
> Penser à la complexité : deux boucles imbriquées sur $n+1$ sommets donnent $O(n^2)$.

#### Solution
```python
def trier_simplexe(sommets, f):
    # sommets : liste des n+1 sommets du simplexe (vecteurs de R^n)
    # f : fonction de n variables, deja definie
    n = len(sommets)
    for i in range(n - 1):
        j_min = i                          # indice du plus petit f restant
        for j in range(i + 1, n):
            if f(sommets[j]) < f(sommets[j_min]):
                j_min = j
        sommets[i], sommets[j_min] = sommets[j_min], sommets[i]   # echange
    return sommets
```

Complexité : $O(n^2)$ (recherche du minimum à chaque itération).

> [!METHODE]
> Tri par sélection : à chaque itération, le plus petit élément de la partie non triée est placé en tête ; simple, $O(n^2)$, il sert ici à réindexer les sommets d'un simplexe par valeurs croissantes de f.

**III.2 — Détermination de $a$ et de $k_L$ (expérience 2).** Le modèle est le système de deux EDO de Q2.7, résolu par Euler à pas fixe, avec $(k_L a)_{opt}$ connu.

### Q3.7
> [!INDICATION]
> $G$ est $\dfrac{dC_A}{dt}$ (Q2.7) : terme de transfert $kla\,(C_A^* - C_A)$ moins $v_{app}$. $H$ est $\dfrac{dC_B}{dt}$ : $-v_{app}$ seulement. Développer $v_{app} = A\,C_A^*\sqrt{D_A k C_B}$.

> [!INDICATION]
> Attention aux signatures demandées : G prend aussi `kla` en argument, H ne dépend pas de `kla` (seulement de l'aire A).

#### Solution
```python
def G(t, CA, CB, A, kla):
    # dC_A/dt = kla*(C_A* - C_A) - v_app     (Q2.7)
    return kla*(C_Aetoile - CA) - A*C_Aetoile*np.sqrt(D_A*k*CB)

def H(t, CA, CB, A):
    # dC_B/dt = -v_app                       (Q2.7)
    return -A*C_Aetoile*np.sqrt(D_A*k*CB)
```

> [!PIEGE]
> $v_{app}$ dépend de $C_B$ (sous la racine), pas de $C_A$ : ne pas écrire $\sqrt{D_A k C_A}$.

### Q3.8.a
> [!INDICATION]
> L'intervalle entre deux mesures $\Delta t_{exp}$ se lit sur le vecteur `t_exp` (10 s d'après le tableau 1) ; le pas d'intégration vaut $\Delta t = \Delta t_{exp}/100$ ; le nombre d'intervalles N est l'entier $(t_f - t_0)/\Delta t$.

#### Solution
```python
t0 = t_exp[0]                   # temps initial (s)
tf = t_exp[-1]                  # temps final (s)
dt_exp = t_exp[1] - t_exp[0]    # intervalle entre deux mesures (10 s)
Dt = dt_exp/100                 # pas d'integration, 100 fois plus petit
N = int((tf - t0)/Dt)           # nombre d'intervalles (entier)
```

### Q3.8.b
> [!INDICATION]
> Écrire le développement limité de $C_A$ en $t + \Delta t$ à l'ordre 1.

#### Solution
$$
C_A(t+\Delta t) = C_A(t) + \Delta t\,\frac{dC_A}{dt}(t) + o(\Delta t)
$$

### Q3.8.c
> [!INDICATION]
> Dans le DL de Q3.8.b, isoler la dérivée : à l'ordre 0 en $\Delta t$, elle vaut le taux d'accroissement $(C_A(t+\Delta t) - C_A(t))/\Delta t$. Faire de même pour $C_B$.

#### Solution
$$
\frac{dC_A}{dt}(t) \approx \frac{C_A(t+\Delta t) - C_A(t)}{\Delta t}
$$

$$
\frac{dC_B}{dt}(t) \approx \frac{C_B(t+\Delta t) - C_B(t)}{\Delta t}
$$

### Q3.8.d
> [!INDICATION]
> Même formule avec les notations indicées de la grille : dérivée en $t_k$ en fonction de $C_{A,k}$ et $C_{A,k+1}$ (et idem pour B).

#### Solution
$$
\left.\frac{dC_A}{dt}\right|_{t_k} \approx \frac{C_{A,k+1} - C_{A,k}}{\Delta t}
$$

$$
\left.\frac{dC_B}{dt}\right|_{t_k} \approx \frac{C_{B,k+1} - C_{B,k}}{\Delta t}
$$

### Q3.8.e
> [!INDICATION]
> Schéma d'Euler explicite : $C_{A,k+1} = C_{A,k} + \Delta t \times$ (dérivée évaluée en $k$), avec la dérivée remplacée par G ; idem pour B avec H.

#### Solution
$$
C_{A,k+1} = C_{A,k} + \Delta t\,G(t_k, C_{A,k}, C_{B,k}, a, k_L a)
$$

$$
C_{B,k+1} = C_{B,k} + \Delta t\,H(t_k, C_{A,k}, C_{B,k}, a)
$$

### Q3.8.f
> [!INDICATION]
> Écrire une fonction `Euler` qui construit le vecteur temps, initialise les tableaux CA et CB avec les conditions initiales, boucle sur les N intervalles en appliquant Q3.8.e, et retourne le vecteur temps et le vecteur CA.

#### Solution
```python
def Euler(G, H, t0, tf, CA0, CB0, Dt, m, a, kla):
    N = int(m)                        # nombre d'intervalles
    t = t0 + Dt*np.arange(N + 1)      # vecteur temps
    CA = np.zeros(N + 1)
    CB = np.zeros(N + 1)
    CA[0], CB[0] = CA0, CB0           # conditions initiales
    for i in range(N):
        CA[i+1] = CA[i] + Dt*G(t[i], CA[i], CB[i], a, kla)
        CB[i+1] = CB[i] + Dt*H(t[i], CA[i], CB[i], a)
    return t, CA
```

> [!PIEGE]
> La méthode d'Euler n'est correcte que si le pas $\Delta t$ est suffisamment petit — d'où le choix $\Delta t = \Delta t_{exp}/100$ (Q3.8.a).

### Q3.9
> [!INDICATION]
> Après l'appel à `Euler`, les instants de mesure $t_i = i\Delta t_{exp}$ correspondent aux indices multiples de 100 de la grille (car $\Delta t_{exp}/\Delta t = 100$) : extraire ces valeurs de CA, puis calculer $F_{A,th} = kla\,(C_A^* - C_A)\,V_L$.

#### Solution
```python
t, CA = Euler(G, H, t0, tf, 0.0, C_B0, Dt, N, a, kla_opt)
Fa_th = kla_opt*(C_Aetoile - CA[::100])*V_L   # F_A,th aux instants t_i = i*dt_exp
```

> [!PIEGE]
> Ne garder que les valeurs aux instants de mesure (tous les 100 pas) pour que les vecteurs expérimental et théorique aient la même longueur avant le calcul de S2.

### Q3.10
> [!INDICATION]
> Même structure que `smc` (Q3.2), mais le débit théorique provient cette fois de la résolution par Euler du système de Q2.7, avec l'aire `a` comme paramètre à ajuster.

#### Solution
```python
def smc2(a, t_exp, Fa_exp2):
    t0, tf = t_exp[0], t_exp[-1]
    dt_exp = t_exp[1] - t_exp[0]
    Dt = dt_exp/100
    N = int((tf - t0)/Dt)
    t, CA = Euler(G, H, t0, tf, 0.0, C_B0, Dt, N, a, kla_opt)
    Fa_th = kla_opt*(C_Aetoile - CA[::100])*V_L
    S2 = np.sum((Fa_exp2 - Fa_th)**2)
    return S2
```

### Q3.11
> [!INDICATION]
> $k_L$ s'obtient en divisant le produit $k_L a$ par $a$ : utiliser les deux valeurs optimisées données par l'énoncé, et afficher les deux résultats.

#### Solution
$$
\boxed{k_L = \frac{(k_L a)_{opt}}{a_{opt}} = \frac{5{,}0\times10^{-3}}{10{,}0} = 5{,}0\times10^{-4}\ \text{m.s}^{-1}}
$$

```python
a_opt = 10.0          # m2.m-3 (Nelder-Mead sur smc2)
kL = kla_opt/a_opt    # m.s-1
print("a_opt =", a_opt, "m2.m-3")
print("kL =", kL, "m.s-1")
```

**III.3 — Simulations avec le modèle ajusté.**

### Q3.12
> [!INDICATION]
> Plus $C_{B0}$ est grand, plus la réaction consomme A vite dans le liquide : que devient $C_A$, donc le gradient $(C_A^* - C_A)$, donc le débit $F_A$ ?

#### Solution
Plus $C_{B0}$ est élevée, plus $C_A$ reste faible (A consommé dès son arrivée), plus le gradient $(C_A^* - C_A)$ reste fort : **le débit molaire d'entrée $F_A$ augmente avec $C_{B0}$** et décroît moins vite au cours du temps.

### Q3.13
> [!INDICATION]
> « Accélération du transfert par la réaction » : la réaction entretient le gradient de concentration à l'interface. Comparer le flux $k_L(C_A^* - C_A)$ avec et sans réaction.

#### Solution
La réaction consomme le A dissous au voisinage de l'interface : $C_A$ y reste faible, donc le gradient $(C_A^* - C_A)$ — force motrice du transfert — reste élevé. Le flux $k_L(C_A^* - C_A)$ est alors **supérieur au flux d'absorption physique seule** (où $C_A$ croîtrait jusqu'à $C_A^*$ et annulerait le gradient). La réaction agit comme un **puits de A** : c'est le facteur d'accélération (enhancement) du transfert par la réaction chimique.

### Q3.14
> [!INDICATION]
> Même chaîne de calcul qu'en Q3.9 (Euler avec $a_{opt}$ et $(k_L a)_{opt}$), mais avec $t_f = 1000$ s, le même pas $\Delta t$, et $C_{B0}$ saisi au clavier par l'utilisateur.

#### Solution
```python
C_B0 = float(input("Concentration initiale de B C_B0 (mol.m-3) : "))
t0, tf = 0.0, 1000.0          # duree d'integration : 1000 s
Dt = 0.1                      # meme pas qu'en Q3.8 (dt_exp/100 = 10/100)
N = int((tf - t0)/Dt)
t, CA = Euler(G, H, t0, tf, 0.0, C_B0, Dt, N, a_opt, kla_opt)
Fa_th = kla_opt*(C_Aetoile - CA)*V_L     # prevision du debit molaire
plt.plot(t, Fa_th)
plt.xlabel('t (s)')
plt.ylabel('F_A (mol.s-1)')
plt.show()
```

### Q3.15
> [!INDICATION]
> La quantité de matière est l'intégrale du débit molaire sur 0 – 1000 s ; en intégration numérique, la méthode des trapèzes se programme en une ligne avec numpy.

#### Solution
```python
n_A = np.trapz(Fa_th, t)     # mol, methode des trapèzes sur 0-1000 s
```

(`np.trapezoid` selon la version de numpy ; Scilab : `n_A = inttrap(t, Fa_th)`.)

#### Compléments de cours — Partie III (optimisation et intégration numérique)

**Chargement et tracé (numpy/matplotlib).** `np.loadtxt('data.txt')` charge un tableau texte ; `data[:, j]` extrait la colonne $j$ (indices à partir de 0). `plt.plot(x, y, 'o')` trace, `plt.xlabel/ylabel/title` libellent, `plt.show()` affiche.

**Moindres carrés.** Pour ajuster un paramètre $\theta$ d'un modèle $y_{th}(x, \theta)$ sur des données $(x_i, y_i)$ : minimiser $S(\theta) = \sum_i (y_i - y_{th}(x_i, \theta))^2$. En numpy, le calcul se vectorise : `np.sum((y - y_th)**2)` (Q3.2 et Q3.10).

**Nelder-Mead en dimension 1 (Q3.3).** Le simplexe est un segment $[x_Z, x_E]$, réindexé pour que $f(x_Z) \le f(x_E)$. À chaque itération, le mauvais sommet E est remplacé : réflexion $x_C = x_Z + (x_Z - x_E)$ ; si $f(x_C) < f(x_Z)$, étirement $x_\Phi = x_Z + 2(x_Z - x_E)$ et on garde le meilleur de C et Φ ; sinon contraction $x_\Psi = x_E + \frac{1}{2}(x_Z - x_E)$, et à défaut homothétie de rapport −1 de centre Z. Arrêt sur l'écart relatif des sommets ($< 10^{-4}$) ou sur le nombre d'itérations (1000).

**Tri par sélection (Q3.6).** À l'itération $i$, on échange le sommet $i$ avec le sommet d'indice $j_{min}$ réalisant le minimum de $f$ sur $i..n$ ; après $n$ itérations, les sommets sont triés par valeurs croissantes de $f$. Complexité $O(n^2)$.

**Méthode d'Euler explicite (Q3.8).** Pour $\dfrac{dC}{dt} = G(t, C)$, on approche la dérivée par le taux d'accroissement : $C_{k+1} = C_k + \Delta t\,G(t_k, C_k)$ (schéma explicite d'ordre 1). Ici, système de deux EDO couplées (Q2.7), pas $\Delta t = \Delta t_{exp}/100$ pour que l'erreur reste faible. Les valeurs utiles pour la comparaison avec l'expérience sont celles aux instants de mesure, soit tous les 100 pas de la grille (Q3.9).

**Intégration par les trapèzes (Q3.15).** $\int_a^b f(t)\,dt \approx \sum_k \frac{f(t_k) + f(t_{k+1})}{2}\Delta t$, soit `np.trapz(f, t)` en numpy.

## Bilan

**Résultats à retenir** :

- $C_A^* = p_A^*/H \approx 38{,}5$ mol.m⁻³ (loi de Henry, Q1.1) ;
- absorption physique : $C_A(t) = C_A^*(1 - e^{-k_L a t})$, $F_A(t) = k_L a V_L C_A^* e^{-k_L a t} \to 0$ (Q1.7–Q1.10) ;
- avec réaction : $v_{app} = a C_A^*\sqrt{D_A k C_B}$ en mol.m⁻³.s⁻¹ (Q2.2), système de Q2.7 ;
- ajustement : $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹ (moindres carrés + Nelder-Mead sur l'expérience 1), $a_{opt} = 10{,}0$ m².m⁻³ (expérience 2, Euler + moindres carrés), donc $k_L = 5{,}0\times10^{-4}$ m.s⁻¹ (Q3.11) ;
- la réaction accélère le transfert en entretenant le gradient $(C_A^* - C_A)$ à l'interface (Q3.12–Q3.13).

**Méthodes à retenir** : analyse dimensionnelle et loi de Henry ; bilans de matière sur réacteurs idéaux (ouvert permanent : entrée = sortie ; semi-fermé transitoire : accumulation = entrée − réaction) ; EDO linéaire du premier ordre (changement de variable) ; moindres carrés vectorisés ; Nelder-Mead 1D ; tri par sélection ($O(n^2)$) ; Euler explicite à pas fixe ; trapèzes.

**Pré-requis à revoir** : homogénéité des expressions ; réacteurs idéaux et régimes permanent/transitoire ; équations différentielles linéaires du premier ordre ; optimisation numérique (moindres carrés, Nelder-Mead) ; schémas numériques d'EDO et d'intégration.

**Questions classiques transposables** : Q1.1 (Henry + unités), Q1.6–Q1.9 (bilan + EDO), Q2.2 (dimension d'une vitesse de réaction), Q3.2/Q3.10 (moindres carrés), Q3.3 (Nelder-Mead), Q3.6 (tri par sélection), Q3.8 (Euler), Q3.15 (trapèzes).

**Limites** : symboles mathématiques du PDF extrait illisibles (notations reconstruites de façon cohérente avec les unités de l'énoncé et les signatures de G et H) ; figures 1 à 7 non OCRisées ; tableau 1 visible seulement sur six lignes ($\Delta t_{exp} = 10$ s, $F_A(0) \approx 1{,}92\times10^{-4}$ mol.s⁻¹) ; valeur numérique de $V_L$ absente du texte extrait (cohérente avec $V_L \approx 1{,}0\times10^{-3}$ m³) ; la formule de Q2.2 est la forme classique du régime rapide, cohérente avec la dimension demandée. Voir la revue pour le détail.
