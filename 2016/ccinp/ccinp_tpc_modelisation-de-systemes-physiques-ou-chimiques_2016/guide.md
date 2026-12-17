# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d32ddcf201300e8eb63d2d84da0845d580c67903#diff-7a6710298dd6d6fe22fb7f82a37443b821af6261b6ccdc14a9c4d84400aa79dd) |

## Présentation du sujet

Épreuve spécifique de Modélisation, filière TPC, concours CCINP, session 2016 (jeudi 5 mai, 8 h – 12 h, soit 4 h, calculatrices autorisées, sujet de 16 pages avec annexes Python/Scilab). Le sujet porte sur la **détermination du coefficient de transfert $k_L$ (m.s⁻¹) d'un polluant A d'un gaz vers un solvant liquide**, paramètre indispensable au dimensionnement des colonnes d'absorption utilisées pour la dépollution des gaz (exemple : absorption du CO₂ des gaz de combustion par un solvant aminé).

**Principe de la mesure.** On utilise un réacteur biphasique gaz-liquide de laboratoire, isotherme, alimenté par un débit variable de A ajusté au cours du temps pour maintenir la pression de la phase gazeuse constante. Comme A est seul dans la phase gazeuse, la loi de Dalton donne $P_{tot} = P_A$, et à l'interface $P_A^* = P_A = 1{,}0$ bar. On enregistre le débit molaire d'entrée $F_A(t)$. Deux expériences sont exploitées via le fichier « data.txt » (colonne 1 : temps $t$ en s ; colonne 2 : $F_{A,exp1}$ ; colonne 3 : $F_{A,exp2}$) :

- **expérience 1** (absorption physique seule) : elle livre le produit $k_L a$, où $a$ est l'aire interfaciale par unité de volume de liquide (m².m⁻³) ;
- **expérience 2** (solvant contenant le réactif B, réaction $\mathrm{A}+\mathrm{B}\to$ produits, d'ordre 1 par rapport à chaque réactif) : elle livre $a$, donc $k_L$ séparément.

**Découpage et notions mobilisées** — 40 questions en deux parties :

- **Partie II — Modélisation (Q1.1 à Q2.7)** : loi de Henry, bilans de matière sur réacteur ouvert agité permanent (phase gazeuse) et semi-fermé agité transitoire (phase liquide), EDO linéaire du premier ordre, vitesse apparente de réaction limitée par la diffusion (expression fournie par l'énoncé).
- **Partie III — Traitement numérique (Q3.1 à Q3.15)** : chargement de données (`np.loadtxt`), tracé, méthode des moindres carrés, algorithme de Nelder-Mead en dimension 1, tri par sélection, résolution du système d'EDO par la méthode d'Euler à pas fixe, intégration par les trapèzes. Langage au choix (Python ou Scilab) mais un seul pour tout le sujet.

**Données numériques** : $H = 26{,}0$ bar.L.mol⁻¹ ; $P_A = P_A^* = 1{,}0$ bar ; $V_{liq} = 1{,}0$ L $= 1{,}0\times10^{-3}$ m³ (figures 2 et 5) ; $C_{B0} = 1000{,}0$ mol.m⁻³ ; $D_A = 1{,}83\times10^{-9}$ m².s⁻¹ ; $k = 0{,}10$ m³.mol⁻¹.s⁻¹ ; $\Delta t_{exp} = 10$ s (tableau 1) ; résultats d'optimisation donnés par l'énoncé : $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹ (Q3.4) et $a_{opt} = 10{,}0$ m².m⁻³ (Q3.11), d'où $k_L = 5{,}0\times10^{-4}$ m.s⁻¹.

**Difficulté et gestion du temps.** 4 h pour 40 questions : environ 6 minutes par question. Les questions courtes et sûres (Q1.1, Q1.2, Q1.6–Q1.10, Q2.2, Q2.4, Q2.6, Q3.1, Q3.4, Q3.5, Q3.11, Q3.12, Q3.13) rapportent vite des points et ne doivent pas être laissées de côté ; les questions de code (Q3.2, Q3.3, Q3.6, Q3.8, Q3.9, Q3.10, Q3.14, Q3.15) demandent de la précision sur la syntaxe et des commentaires. On choisira **Python** (ou Scilab) dès le départ et on s'y tient.

**Lecture de l'énoncé** : le volume $V_{liq}$ n'apparaît que sur les figures 2 et 5 ; le tableau 1 ne montre que les six premières lignes de « data.txt » (une mesure toutes les 10 s à partir de $t = 0$). L'énoncé numérote les mesures de 1 à $n$ ; en Python, elles portent les indices 0 à $n-1$, et la mesure d'indice $i$ est faite à l'instant $i\,\Delta t_{exp}$.

## Partie II — Modélisation des phénomènes

**II.1 — Cas où le solvant ne contient pas le réactif B.** Le transfert de A à l'interface est régi par la diffusion dans la couche limite ; à l'interface, la loi de Henry relie $P_A^*$ et $C_A^*$. **Rappel de cours** : dans un réacteur ouvert parfaitement agité en régime permanent, il n'y a pas d'accumulation (bilan : entrée = sortie) ; dans un réacteur semi-fermé agité en régime transitoire, accumulation = entrée ; les grandeurs intensives y sont homogènes.

### Q1.1
> [!INDICATION]
> La loi de Henry dit que la concentration de gaz dissous est proportionnelle à la pression partielle à l'équilibre ; s'appuyer sur l'analyse dimensionnelle pour placer la constante H (donnée en bar.L.mol⁻¹).

> [!INDICATION]
> Avec $P_A^*$ en bar et $H$ en bar.L.mol⁻¹, la concentration sort en mol.L⁻¹ ; convertir en mol.m⁻³ (1 L = 10⁻³ m³, donc 1 mol.L⁻¹ = 10³ mol.m⁻³).

#### Solution
La loi de Henry s'écrit, dimensionnellement (bar = bar.L.mol⁻¹ × mol.L⁻¹) :

$$
P_A^* = H\,C_A^*
$$

$$
C_A^* = \frac{P_A^*}{H} = \frac{1{,}0\ \text{bar}}{26{,}0\ \text{bar.L.mol}^{-1}} = 3{,}85\times10^{-2}\ \text{mol.L}^{-1}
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
[k_L\,a\,(C_A^*-C_A)\,V_{liq}] = \text{m.s}^{-1} \times \text{m}^{2}.\text{m}^{-3} \times \text{mol.m}^{-3} \times \text{m}^{3} = \text{mol.s}^{-1}
$$

**L'expression $k_L\,a\,(C_A^*-C_A)\,V_{liq}$ est bien homogène à un débit molaire (mol.s⁻¹).**

> [!PIEGE]
> $a$ est une aire **par unité de volume** (m².m⁻³ = m⁻¹), pas une aire : ne pas oublier le m⁻¹ dans le bilan dimensionnel.

### Q1.3
> [!INDICATION]
> À $t=0$, $C_A = 0$ et $C_A^* > 0$ : quel est le signe de $(C_A^* - C_A)$ ? Que devient ce terme quand $C_A$ approche $C_A^*$ ?

#### Solution
Tant que $C_A < C_A^*$, le terme $k_L\,a\,(C_A^*-C_A)\,V_{liq}$ est **positif** : A pénètre dans le liquide et $C_A$ **croît au cours du temps**. Quand $C_A \to C_A^*$, le terme tend vers 0 et la croissance s'arrête : $C_A$ tend asymptotiquement vers $C_A^*$.

### Q1.4
> [!INDICATION]
> Régime permanent, pas d'accumulation, pas de réaction en phase gazeuse : le bilan s'écrit entrée = sortie. Quels sont les deux débits molaires qui traversent la phase gazeuse ?

#### Solution
Bilan sur A dans la phase gazeuse (réacteur ouvert parfaitement agité, régime permanent) :

$$
F_A - F_A^* = 0
$$

- **terme d'entrée** : $F_A$, débit molaire de A entrant dans le réacteur (ajusté pour maintenir $P_A$ constante) ;
- **terme de sortie** : $F_A^*$, débit molaire de A quittant la phase gazeuse à travers l'interface.

$$
\boxed{F_A = F_A^*}
$$

> [!METHODE]
> Bilan de matière en régime permanent : accumulation nulle, donc somme des débits entrants = somme des débits sortants.

### Q1.5
> [!INDICATION]
> Réacteur semi-fermé agité en transitoire : accumulation = entrée. Exprimer la quantité $n_A = C_A V_{liq}$ et le débit d'entrée $F_A^*$.

#### Solution
Bilan sur A dans la phase liquide :

$$
\frac{d(C_A V_{liq})}{dt} = F_A^* = k_L\,a\,(C_A^*-C_A)\,V_{liq}
$$

- **terme d'entrée** : $F_A^* = k_L\,a\,(C_A^*-C_A)\,V_{liq}$ ;
- **terme d'accumulation** : $\dfrac{d(C_A V_{liq})}{dt}$.

### Q1.6
> [!INDICATION]
> $V_{liq}$ est constant au cours du temps : simplifier le bilan de Q1.5.

#### Solution
$$
V_{liq}\frac{dC_A}{dt} = k_L\,a\,(C_A^*-C_A)\,V_{liq}
$$

$$
\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A)}
$$

### Q1.7
> [!INDICATION]
> L'EDO est linéaire du premier ordre à coefficients constants. Poser $u = C_A^* - C_A$ pour se ramener à une équation du type $du/dt = -\lambda u$, et utiliser la condition initiale.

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
> En régime permanent, $F_A = F_A^*$ (Q1.4) : remplacer $C_A$ par l'expression de Q1.8 dans $F_A^* = k_L a (C_A^*-C_A) V_{liq}$. Vérifier l'homogénéité (déjà fait en Q1.2).

#### Solution
$$
F_A(t) = F_A^*(t) = k_L\,a\,V_{liq}\,(C_A^* - C_A(t))
$$

$$
\boxed{F_A(t) = k_L\,a\,V_{liq}\,C_A^*\,e^{-k_L a t}}
$$

Homogénéité : $k_L a V_{liq} C_A^*$ est en mol.s⁻¹ (Q1.2) ; l'exposant $-k_L a t$ est sans dimension (s⁻¹ × s).

> [!PIEGE]
> Ne pas écrire $F_A(t) = k_L a C_A^* V_{liq} (1 - e^{-k_L a t})$ : c'est $C_A^* - C_A = C_A^* e^{-k_L a t}$ qui intervient, pas $C_A$.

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
r_{app} = a\,C_A^*\sqrt{D_A\,k\,C_B}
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
[r_{app}] = \text{m}^{-1} \times \text{mol.m}^{-3} \times \text{m.s}^{-1} = \text{mol.m}^{-3}.\text{s}^{-1}
$$

**Dimension de $r_{app}$ : quantité de matière par unité de volume et de temps ($N\,L^{-3}\,T^{-1}$). Unité SI : mol·m⁻³·s⁻¹** (vitesse volumique de réaction).

> [!METHODE]
> Une vitesse de réaction volumique est toujours en mol.m⁻³.s⁻¹ en SI : c'est un test rapide de cohérence dimensionnelle.

### Q2.3
> [!INDICATION]
> Reprendre le bilan de Q1.5 et lui ajouter le terme de réaction $r_{app} V_{liq}$. Attention au signe : la réaction produit-elle ou consomme-t-elle A ?

#### Solution
$$
\frac{d(C_A V_{liq})}{dt} = k_L\,a\,(C_A^*-C_A)\,V_{liq} - r_{app}\,V_{liq}
$$

Le terme de réaction $-r_{app} V_{liq}$ est **négatif** (consommation de A).

> [!PIEGE]
> Le signe du terme de réaction : dans un bilan, une espèce consommée par réaction apparaît avec un signe **moins**.

### Q2.4
> [!INDICATION]
> $V_{liq}$ constant : simplifier.

#### Solution
$$
\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - r_{app}}
$$

### Q2.5
> [!INDICATION]
> B est dans un réacteur fermé parfaitement agité : pas d'entrée, pas de sortie de B. B est consommé par la réaction (stœchiométrie 1:1 avec A). Bilan : accumulation = terme de réaction.

#### Solution
$$
\frac{d(C_B V_{liq})}{dt} = -r_{app}\,V_{liq}
$$

### Q2.6
> [!INDICATION]
> $V_{liq}$ constant : simplifier le bilan de Q2.5.

#### Solution
$$
\boxed{\frac{dC_B}{dt} = -r_{app}}
$$

### Q2.7
> [!INDICATION]
> Assembler les deux EDO de Q2.4 et Q2.6 en développant $r_{app} = a C_A^* \sqrt{D_A k C_B}$. Ne pas oublier les conditions initiales $C_A(0)=0$ et $C_B(0)=C_{B0}$.

#### Solution
$$
\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - a\,C_A^*\sqrt{D_A\,k\,C_B}}
$$

$$
\boxed{\frac{dC_B}{dt} = -a\,C_A^*\sqrt{D_A\,k\,C_B}}
$$

Conditions initiales : $C_A(0) = 0$ ; $C_B(0) = C_{B0} = 1000{,}0$ mol.m⁻³.

#### Compléments de cours — Partie II (bilans de matière, loi de Henry, EDO)

**Loi de Henry.** À l'équilibre gaz-liquide, à température constante, la concentration de gaz dissous est proportionnelle à sa pression partielle : $P_A = H C_A$ (avec $H$ en bar.L.mol⁻¹ si $C_A$ est en mol.L⁻¹). Ici, A étant seul en phase gazeuse, $P_A^* = P_A = 1{,}0$ bar à l'interface, d'où $C_A^* = 1000/26{,}0 \approx 38{,}5$ mol.m⁻³ (Q1.1).

**Bilans de matière sur les réacteurs idéaux.** Réacteur ouvert agité en régime permanent : pas d'accumulation, entrée = sortie (Q1.4 : $F_A = F_A^*$). Réacteur semi-fermé agité en transitoire : $\dfrac{dn_A}{dt} = F_{entrée}$ (Q1.5). Réacteur fermé agité : $\dfrac{dn_B}{dt} = r V$ avec le signe de la réaction (Q2.5). Si le volume est constant, il se simplifie et il reste une EDO sur la concentration (Q1.6, Q2.4, Q2.6).

**Transfert gaz-liquide.** Le débit molaire traversant l'interface est $F_A^* = k_L a (C_A^* - C_A) V_{liq}$ : force motrice = écart de concentration, conductance $k_L$ (m.s⁻¹), aire interfaciale volumique $a$ (m⁻¹). L'homogénéité (Q1.2) donne bien des mol.s⁻¹.

**Absorption avec réaction chimique.** L'énoncé admet que la vitesse apparente de réaction par unité de volume de liquide, limitée par la diffusion de A dans la couche limite, vaut $r_{app} = a C_A^* \sqrt{D_A k C_B}$ ; cette loi n'est pas à établir. Elle est en mol.m⁻³.s⁻¹ (Q2.2). Le bilan sur A comporte alors un terme de consommation $-r_{app}$ (Q2.3), et B, non volatil, est consommé au même taux (Q2.5–Q2.7).

**EDO linéaire du premier ordre.** $\dfrac{dC_A}{dt} = k_L a (C_A^* - C_A)$ se résout par $u = C_A^* - C_A$ : $u(t) = C_A^* e^{-k_L a t}$, donc $C_A(t) = C_A^*(1 - e^{-k_L a t})$ et $F_A(t) = k_L a V_{liq} C_A^* e^{-k_L a t}$ (Q1.7–Q1.9). Constante de temps $\tau = 1/(k_L a)$ ; à $t \to \infty$, $C_A \to C_A^*$ et $F_A \to 0$ (Q1.10).

## Partie III — Traitement numérique des données expérimentales

On choisit **Python** (numpy + matplotlib), un seul langage pour tout le sujet. Constantes du problème :

```python
import numpy as np
import matplotlib.pyplot as plt

C_Aetoile = 1000*1.0/26.0   # mol.m-3, C_A* (Q1.1) : 38,5
V_liq = 1.0e-3                # m3, volume de la phase liquide : 1,0 litre (figures 2 et 5)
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
data = np.loadtxt('data.txt', delimiter=' ')   # tableau n x 3
t_exp   = data[:, 0]      # temps (s)
Fa_exp1 = data[:, 1]      # debit molaire exp. 1 (mol.s-1), sans reaction
Fa_exp2 = data[:, 2]      # debit molaire exp. 2 (mol.s-1), avec reaction
n = len(t_exp)            # nombre de points experimentaux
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
> Le modèle de Q1.9 s'écrit $F_{A,th}(t) = kla \cdot V_{liq} \cdot C_A^* \cdot e^{-kla\,t}$ (notation formelle $F_{A,th}(t, kla)$ si Q1.9 n'a pas été trouvée). Vectoriser le calcul sur tout le vecteur `t_exp`, puis sommer les carrés des écarts.

> [!INDICATION]
> La fonction `smc` prend en argument le paramètre à ajuster `kla` et les deux vecteurs expérimentaux, et retourne la somme quadratique S.

#### Solution
```python
def smc(kla, t_exp, Fa_exp1):
    # modele de Q1.9 : F_A,th = kla * V_liq * C_A* * exp(-kla*t)
    Fa_th = kla * V_liq * C_Aetoile * np.exp(-kla * t_exp)
    S = np.sum((Fa_exp1 - Fa_th)**2)   # somme quadratique des ecarts
    return S
```

> [!METHODE]
> Moindres carrés : on ajuste le paramètre du modèle en minimisant la somme des carrés des écarts entre valeurs expérimentales et valeurs théoriques ; en numpy, tout se vectorise (pas de boucle).

### Q3.3.a
> [!INDICATION]
> Comparer $f(x_M)$ et $f(x_N)$ et échanger les deux abscisses si nécessaire, pour que le point M soit le « meilleur » (f le plus petit).

#### Solution
```python
if f(xM) > f(xN):
    xM, xN = xN, xM     # echange pour avoir f(xM) <= f(xN)
```

### Q3.3.b
> [!INDICATION]
> Suivre les étapes de l'énoncé : réflexion $x_R = x_M + (x_M - x_N)$ ; si la réflexion améliore le meilleur point, étirer ($x_E = x_M + 2(x_M - x_N)$) et choisir entre R et E ; sinon contracter ($x_{C_1} = x_N + \frac{1}{2}(x_M - x_N)$) et, à défaut, rétrécir (homothétie de rapport −1 de centre M, qui donne le point $C_2$).

#### Solution
```python
# 1) point R : reflexion de N par rapport a M
xR = xM + (xM - xN)
if f(xR) < f(xM):
    # 2a) etirement dans la direction de la reflexion
    xE = xM + 2*(xM - xN)
    if f(xR) < f(xE):
        xN = xR          # la reflexion suffit
    else:
        xN = xE          # le point etire est encore meilleur
else:
    # 2b) contraction
    xC1 = xN + 0.5*(xM - xN)
    if f(xC1) < f(xM):
        xN = xC1
    else:
        xN = xM + 0.5*(xM - xN)   # point C2 : image de C1 par l'homothetie de centre M, rapport -1
```

> [!METHODE]
> Nelder-Mead en dimension 1 : à chaque itération, le « mauvais » sommet N est remplacé par réflexion, étirement ou contraction selon la comparaison des valeurs de f ; le segment se déplace et se réduit vers un minimum (éventuellement local).

### Q3.3.c
> [!INDICATION]
> Boucle `while` avec deux conditions d'arrêt : l'écart relatif $|x_N - x_M|/|x_M| < 10^{-4}$ et le nombre d'itérations `it < Itmax`, avec `Itmax = 1000`. Initialiser le segment à $x_M = 1$, $x_N = 10^{-5}$.

#### Solution
```python
xM, xN = 1.0, 1e-5        # segment initial
Itmax = 1000              # nombre maximum d'iterations
it = 0                    # compteur d'iterations
while abs((xM - xN)/xM) > 1e-4 and it < Itmax:
    # une iteration de Nelder-Mead (reindexation + transformation, Q3.3.a-b)
    if f(xM) > f(xN):
        xM, xN = xN, xM
    xR = xM + (xM - xN)
    if f(xR) < f(xM):
        xE = xM + 2*(xM - xN)
        if f(xR) < f(xE):
            xN = xR
        else:
            xN = xE
    else:
        xC1 = xN + 0.5*(xM - xN)
        if f(xC1) < f(xM):
            xN = xC1
        else:
            xN = xM + 0.5*(xM - xN)
    it += 1
```

> [!PIEGE]
> Ne pas oublier la réindexation à l'intérieur de la boucle (l'ordre des sommets change d'une itération à l'autre), et incrémenter le compteur à chaque passage.

### Q3.4
> [!INDICATION]
> Réutiliser le modèle de Q1.9 avec la valeur optimisée $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹ : calculer le vecteur des débits théoriques aux mêmes instants que les données.

#### Solution
```python
kla_opt = 5.0e-3     # s-1, valeur optimisee de k_L*a
Fa_th = kla_opt * V_liq * C_Aetoile * np.exp(-kla_opt * t_exp)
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
> Tri par sélection : à l'itération $i$, chercher l'indice du sommet de plus petite valeur de $z$ parmi les sommets non encore classés, puis l'échanger avec le sommet de rang $i$. La fonction $z$ est déjà définie et l'énoncé ne demande pas d'écrire une fonction.

> [!INDICATION]
> Deux boucles imbriquées : l'une sur le rang $i$ à remplir, l'autre sur les sommets qui restent à classer.

#### Solution
```python
# X : liste Python des p+1 sommets du simplexe ; z : fonction deja definie
nb = len(X)                      # nombre de sommets : p + 1
for i in range(nb - 1):
    i_min = i                          # indice du sommet de plus petit z restant
    for j in range(i + 1, nb):
        if z(X[j]) < z(X[i_min]):
            i_min = j
    X[i], X[i_min] = X[i_min], X[i]   # echange des sommets de rangs i et i_min
```

Coût : de l'ordre de $p^2$ évaluations de $z$ (recherche du minimum à chaque itération).

> [!METHODE]
> Tri par sélection : à chaque itération, le plus petit élément de la partie non triée est placé en tête ; simple, $O(n^2)$, il sert ici à réindexer les sommets d'un simplexe par valeurs croissantes de z.

**III.2 — Détermination de $a$ et de $k_L$ (expérience 2).** Le modèle est le système de deux EDO de Q2.7, résolu par Euler à pas fixe, avec $(k_L a)_{opt}$ connu.

### Q3.7
> [!INDICATION]
> $G$ est $\dfrac{dC_A}{dt}$ (Q2.7) : terme de transfert $kla\,(C_A^* - C_A)$ moins $r_{app}$. $H$ est $\dfrac{dC_B}{dt}$ : $-r_{app}$ seulement. Développer $r_{app} = A\,C_A^*\sqrt{D_A k C_B}$.

> [!INDICATION]
> Attention aux signatures demandées : G prend aussi `kla` en argument, H ne dépend pas de `kla` (seulement de l'aire A).

#### Solution
```python
def G(t, CA, CB, A, kla):
    # dC_A/dt = kla*(C_A* - C_A) - r_app     (Q2.7)
    return kla*(C_Aetoile - CA) - A*C_Aetoile*np.sqrt(D_A*k*CB)

def H(t, CA, CB, A):
    # dC_B/dt = -r_app                       (Q2.7)
    return -A*C_Aetoile*np.sqrt(D_A*k*CB)
```

> [!PIEGE]
> $r_{app}$ dépend de $C_B$ (sous la racine), pas de $C_A$ : ne pas écrire $\sqrt{D_A k C_A}$.

### Q3.8.a
> [!INDICATION]
> L'intervalle entre deux mesures $\Delta t_{exp}$ se lit sur le vecteur `t_exp` (10 s d'après le tableau 1) ; le pas d'intégration vaut $\Delta t = \Delta t_{exp}/100$ ; le nombre d'intervalles $m$ est l'entier $(t_f - t_0)/\Delta t$ (arrondir avant de convertir en entier : une division de flottants peut donner 499,999…).

#### Solution
```python
t0 = t_exp[0]                   # temps initial (s)
tf = t_exp[-1]                  # temps final (s)
dt_exp = t_exp[1] - t_exp[0]    # intervalle entre deux mesures (10 s)
Dt = dt_exp/100                 # pas d'integration, 100 fois plus petit
m = int(round((tf - t0)/Dt))           # nombre d'intervalles (entier)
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
> Dans le DL de Q3.8.b, isoler la dérivée en divisant par $\Delta t$ : que devient le terme $o(\Delta t)$ ? Faire de même pour $C_B$.

#### Solution
$$
\frac{dC_A}{dt}(t) \approx \frac{C_A(t+\Delta t) - C_A(t)}{\Delta t}
$$

$$
\frac{dC_B}{dt}(t) \approx \frac{C_B(t+\Delta t) - C_B(t)}{\Delta t}
$$

### Q3.8.d
> [!INDICATION]
> Même formule avec les notations indicées de la grille : dérivée en $t_j$ en fonction de $C_{A,j}$ et $C_{A,j+1}$ (et idem pour B).

#### Solution
$$
\left.\frac{dC_A}{dt}\right|_{t_j} \approx \frac{C_{A,j+1} - C_{A,j}}{\Delta t}
$$

$$
\left.\frac{dC_B}{dt}\right|_{t_j} \approx \frac{C_{B,j+1} - C_{B,j}}{\Delta t}
$$

### Q3.8.e
> [!INDICATION]
> Égaler la dérivée approchée de Q3.8.d au second membre du système ($g$ et $h$ évalués en $t_j$), puis isoler $C_{A,j+1}$ et $C_{B,j+1}$.

#### Solution
$$
C_{A,j+1} = C_{A,j} + \Delta t\,g(t_j, C_{A,j}, C_{B,j}, a, k_L a)
$$

$$
C_{B,j+1} = C_{B,j} + \Delta t\,h(t_j, C_{A,j}, C_{B,j}, a)
$$

### Q3.8.f
> [!INDICATION]
> Écrire une fonction `Euler` qui construit le vecteur temps, initialise les tableaux CA et CB avec les conditions initiales, boucle sur les $m$ intervalles en appliquant Q3.8.e, et retourne le vecteur temps et le vecteur CA.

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
> Après l'appel à `Euler`, les instants de mesure $t_i = i\Delta t_{exp}$ correspondent aux indices multiples de 100 de la grille (car $\Delta t_{exp}/\Delta t = 100$) : extraire ces valeurs de CA, puis calculer $F_{A,th} = kla\,(C_A^* - C_A)\,V_{liq}$.

#### Solution
```python
t, CA = Euler(G, H, t0, tf, 0.0, C_B0, Dt, m, a, kla_opt)
Fa_th = kla_opt*(C_Aetoile - CA[::100])*V_liq   # F_A,th aux instants t_i = i*dt_exp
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
    m = int(round((tf - t0)/Dt))
    t, CA = Euler(G, H, t0, tf, 0.0, C_B0, Dt, m, a, kla_opt)
    Fa_th = kla_opt*(C_Aetoile - CA[::100])*V_liq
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
m = int(round((tf - t0)/Dt))
t, CA = Euler(G, H, t0, tf, 0.0, C_B0, Dt, m, a_opt, kla_opt)
Fa_th = kla_opt*(C_Aetoile - CA)*V_liq     # prevision du debit molaire
plt.plot(t, Fa_th)
plt.xlabel('t (s)')
plt.ylabel('F_A (mol.s-1)')
plt.show()
```

### Q3.15
> [!INDICATION]
> La quantité de matière est l'intégrale du débit molaire sur 0 – 1000 s ; sur chaque intervalle $[t_j, t_{j+1}]$, la méthode des trapèzes remplace l'aire sous la courbe par celle d'un trapèze. Écrire cette aire, puis sommer sur les $m$ intervalles avec une boucle.

#### Solution
On somme les aires des $m$ trapèzes de largeur $\Delta t$ :

$$
n_A \approx \sum_{j=0}^{m-1} \frac{F_{A,j}^{th} + F_{A,j+1}^{th}}{2}\,\Delta t
$$

Avec `m`, `Dt` et `Fa_th` de Q3.14 :

```python
n_A = 0.0                    # quantite de matiere de A (mol)
for j in range(m):
    n_A = n_A + (Fa_th[j] + Fa_th[j+1])*Dt/2     # aire du trapeze entre t[j] et t[j+1]
```

Contrôle : `np.trapz(Fa_th, t)` (`np.trapezoid` dans les versions récentes de numpy) donne la même valeur.

#### Compléments de cours — Partie III (optimisation et intégration numérique)

**Chargement et tracé (numpy/matplotlib).** `np.loadtxt('data.txt')` charge un tableau texte ; `data[:, j]` extrait la colonne $j$ (indices à partir de 0). `plt.plot(x, y, 'o')` trace, `plt.xlabel/ylabel/title` libellent, `plt.show()` affiche.

**Moindres carrés.** Pour ajuster un paramètre $\theta$ d'un modèle $y_{th}(x, \theta)$ sur des données $(x_i, y_i)$ : minimiser $S(\theta) = \sum_i (y_i - y_{th}(x_i, \theta))^2$. En numpy, le calcul se vectorise : `np.sum((y - y_th)**2)` (Q3.2 et Q3.10).

**Nelder-Mead en dimension 1 (Q3.3).** Le simplexe est un segment $[x_M, x_N]$, réindexé pour que $f(x_M) \le f(x_N)$. À chaque itération, le mauvais sommet N est remplacé : réflexion $x_R = x_M + (x_M - x_N)$ ; si $f(x_R) < f(x_M)$, étirement $x_E = x_M + 2(x_M - x_N)$ et on garde le meilleur de R et E ; sinon contraction $x_{C_1} = x_N + \frac{1}{2}(x_M - x_N)$, et à défaut homothétie de rapport −1 de centre M (point $C_2$). Arrêt sur l'écart relatif des sommets ($< 10^{-4}$) ou sur le nombre d'itérations (1000).

**Tri par sélection (Q3.6).** À l'itération $i$, on échange le sommet de rang $i$ avec celui qui réalise le minimum de $z$ parmi les sommets de rang supérieur ou égal à $i$ ; après $p$ itérations, les $p+1$ sommets sont classés par valeurs croissantes de $z$. Coût de l'ordre de $p^2$ évaluations de $z$.

**Méthode d'Euler explicite (Q3.8).** Pour $\dfrac{dC}{dt} = g(t, C)$, on approche la dérivée par le taux d'accroissement : $C_{j+1} = C_j + \Delta t\,g(t_j, C_j)$ (schéma explicite d'ordre 1). Ici, système de deux EDO couplées (Q2.7), pas $\Delta t = \Delta t_{exp}/100$ pour que l'erreur reste faible. Les valeurs utiles pour la comparaison avec l'expérience sont celles aux instants de mesure, soit tous les 100 pas de la grille (Q3.9).

**Intégration par les trapèzes (Q3.15).** $\int_a^b f(t)\,dt \approx \sum_j \frac{f(t_j) + f(t_{j+1})}{2}\Delta t$ : une boucle sur les intervalles suffit, et `np.trapz(f, t)` fait le même calcul.

## Bilan

**Résultats à retenir** :

- $C_A^* = P_A^*/H \approx 38{,}5$ mol.m⁻³ (loi de Henry, Q1.1) ;
- absorption physique : $C_A(t) = C_A^*(1 - e^{-k_L a t})$, $F_A(t) = k_L a V_{liq} C_A^* e^{-k_L a t} \to 0$ (Q1.7–Q1.10) ;
- avec réaction : $r_{app} = a C_A^*\sqrt{D_A k C_B}$ en mol.m⁻³.s⁻¹ (Q2.2), système de Q2.7 ;
- ajustement : $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹ (moindres carrés + Nelder-Mead sur l'expérience 1), $a_{opt} = 10{,}0$ m².m⁻³ (expérience 2, Euler + moindres carrés), donc $k_L = 5{,}0\times10^{-4}$ m.s⁻¹ (Q3.11) ;
- la réaction accélère le transfert en entretenant le gradient $(C_A^* - C_A)$ à l'interface (Q3.12–Q3.13).

**Méthodes à retenir** : analyse dimensionnelle et loi de Henry ; bilans de matière sur réacteurs idéaux (ouvert permanent : entrée = sortie ; semi-fermé transitoire : accumulation = entrée − réaction) ; EDO linéaire du premier ordre (changement de variable) ; moindres carrés vectorisés ; Nelder-Mead 1D ; tri par sélection ($O(n^2)$) ; Euler explicite à pas fixe ; trapèzes.

**Pré-requis à revoir** : homogénéité des expressions ; réacteurs idéaux et régimes permanent/transitoire ; équations différentielles linéaires du premier ordre ; optimisation numérique (moindres carrés, Nelder-Mead) ; schémas numériques d'EDO et d'intégration.

**Questions classiques transposables** : Q1.1 (Henry + unités), Q1.6–Q1.9 (bilan + EDO), Q2.2 (dimension d'une vitesse de réaction), Q3.2/Q3.10 (moindres carrés), Q3.3 (Nelder-Mead), Q3.6 (tri par sélection), Q3.8 (Euler), Q3.15 (trapèzes).

**Contrôle sur le tableau 1** : à $t = 0$, le modèle donne $F_A(0) = (k_L a)_{opt}\,V_{liq}\,C_A^* \approx 1{,}92\times10^{-4}$ mol.s⁻¹, valeur lue dans les deux colonnes de débit ; à 50 s, le débit vaut encore $1{,}87\times10^{-4}$ mol.s⁻¹ avec réaction, contre $1{,}50\times10^{-4}$ mol.s⁻¹ sans réaction : c'est l'accélération du transfert par la réaction.
