# CCINP PC — Modélisation de systèmes physiques ou chimiques 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f85cadbafe5bc7eed92d214aa8f9d4a107134850#diff-e005df884b3a1bd08ef92615911a7df176f32478bc3c2f1ddd87476b92c3373c) |

## Présentation du sujet

Épreuve spécifique filière PC du concours CCINP, session 2023 (épreuve PC7MO, mutualisée avec E3A-Polytech ; durée 4 h ; calculatrices autorisées ; programmes en Python, bibliothèques numpy et matplotlib). Le sujet porte sur le **Kairlin®**, composite biosourcé développé par Kaïros (renfort de fibres de lin, matrice d'acide polylactique PLA) : il s'agit de dimensionner une paroi isolante conforme aux recommandations thermiques et acoustiques du génie civil, puis d'évaluer l'énergie grise volumique du matériau.

**Trois parties indépendantes et 45 questions** (poids annoncés : partie II 41 %, partie III 26 %, partie IV 33 %) :

- **Partie II — Performances thermiques (Q1–Q19)** : modélisation 1D de la conduction dans la paroi (équation de la diffusion, conditions aux limites et initiales, régime permanent, résistance thermique surfacique), puis discrétisation (Taylor-Young) et schéma explicite en Python pour le régime transitoire ;
- **Partie III — Performances acoustiques (Q20–Q31)** : équations de l'acoustique linéaire (conservation de la masse, de la quantité de mouvement, loi isentropique), onde de d'Alembert, impédance acoustique ; réflexion/transmission à travers une paroi mince de masse surfacique $\mu$ (coefficients $r$, $t$, transmission en énergie) ; traitement Python d'un fichier de mesures et tracé de l'indice d'amortissement $R_w$ ;
- **Partie IV — Fabrication du Kairlin® (Q32–Q45)** : traitement d'image Python (seuillage, pourcentage de fibres, complexité), puis chimie : mécanisme de l'estérification de Steglich (DCC/DMAP), cinétique d'ordre 2 de la polycondensation de l'acide lactique, rendement, énergie grise volumique.

## Partie I — Contexte de l'étude

Partie introductive sans question : présentation du Kairlin® et de l'objectif du sujet (épaisseur minimale d'isolant conforme aux exigences thermique et acoustique, puis énergie grise volumique).

## Partie II — Étude des performances thermiques

### Q1
#### Solution
La modélisation unidimensionnelle selon $x$ repose sur les hypothèses suivantes :

- la paroi a une grande extension latérale devant son épaisseur $L$ (plaque « infinie »), ce qui permet de négliger les effets de bord ;
- le matériau est homogène et isotrope, de conductivité thermique $\lambda_{\text{iso}}$ uniforme ;
- la température initiale est uniforme pour $0<x\le L$ et chaque face est maintenue à une température uniforme.

En l'absence de source interne, ces données sont invariantes par translation selon $y$ et $z$. On a donc $T = T(t,x)$ et le flux conductif est dirigé selon $x$.

### Q2
#### Solution
Équation de la diffusion thermique en régime non permanent, sans source interne (forme 3D) :

$$\rho\, c_p\, \frac{\partial T}{\partial t} = \lambda_{\text{iso}}\, \Delta T$$

Simplifiée en 1D selon $x$ (hypothèse de Q1) :

$$\boxed{\rho\, c_p\, \frac{\partial T}{\partial t} = \lambda_{\text{iso}}\, \frac{\partial^2 T}{\partial x^2}}$$

### Q3
#### Solution
Conditions aux limites (températures imposées aux faces, de Dirichlet), pour $t > 0$ :

$$T(t,0) = T_{\text{int}} = 20\ ^\circ\text{C}$$

$$T(t,L) = T_{\text{ext}} = 5\ ^\circ\text{C}$$

À l'instant initial, on distingue la face intérieure du reste de la paroi.

$$
T(0,x)=
\begin{cases}
T_{\text{int}}=20\,^\circ\mathrm{C} & \text{si }x=0,\\
T_{\text{ext}}=5\,^\circ\mathrm{C} & \text{si }0<x\le L.
\end{cases}
$$

### Q4
#### Solution
En régime permanent, $\partial T/\partial t = 0$, donc d'après Q2 : $\mathrm{d}^2 T/\mathrm{d}x^2 = 0$, soit $T(x) = ax + b$. Les conditions aux limites $T(0) = T_{\text{int}}$ et $T(L) = T_{\text{ext}}$ donnent :

$$\boxed{T(x) = T_{\text{int}} + \left(T_{\text{ext}} - T_{\text{int}}\right)\frac{x}{L}}$$

Le profil de température en régime permanent est linéaire.

### Q5
#### Solution
La **résistance thermique** est l'analogue thermique de la résistance électrique (loi d'Ohm thermique) : c'est le rapport de l'écart de température au flux thermique $\Phi$ traversant la paroi :

$$R_{\text{th}} = \frac{\Delta T}{\Phi}\quad (\text{K}\cdot\text{W}^{-1})$$

En régime permanent, la loi de Fourier $\Phi = \lambda_{\text{iso}} S\,\Delta T / L$ donne :

$$R_{\text{th}} = \frac{L}{\lambda_{\text{iso}}\, S}$$

La **résistance thermique surfacique** est $r_{\text{th}} = S\,R_{\text{th}}$, soit :

$$\boxed{r_{\text{th}} = \frac{L}{\lambda_{\text{iso}}}\quad (\text{m}^2\cdot\text{K}\cdot\text{W}^{-1})}$$

### Q6
#### Solution
On cherche $L$ telle que $r_{\text{th}} = L/\lambda_{\text{iso}} = 3{,}15\ \text{m}^2\cdot\text{K}\cdot\text{W}^{-1}$, avec $\lambda_{\text{iso}} = 0{,}037\ \text{W}\cdot\text{K}^{-1}\cdot\text{m}^{-1}$ :

$$
\begin{aligned}
L &= r_{\text{th}}\,\lambda_{\text{iso}}\\
  &= 3{,}15 \times 0{,}037\ \text{m}\\
  &= 0{,}11655\ \text{m}.
\end{aligned}
$$

$$\boxed{L \approx 11{,}7\ \text{cm}}$$

### Q7
#### Solution
En divisant l'équation de Q2 par $\rho c_p$, on fait apparaître la diffusivité thermique :

$$\boxed{k_{\text{th}} = \frac{\lambda_{\text{iso}}}{\rho\, c_p}\quad (\text{m}^2\cdot\text{s}^{-1})}$$

### Q8
#### Solution
Les $N_X + 1$ points régulièrement espacés sur $[0, L]$ définissent $N_X$ intervalles. Le pas spatial est :

$$\Delta x = \frac{L}{N_X}$$

et l'abscisse du $i$-ème point ($i \in \{0, \dots, N_X\}$) est :

$$x_i = i\,\Delta x$$

### Q9
#### Solution
Par la formule de Taylor-Young (1) :

a. au premier ordre par rapport à $t$ :

$$T(t+\Delta t, x) = T(t,x) + \Delta t\,\frac{\partial T}{\partial t}(t,x) + o(\Delta t)$$

b. au second ordre par rapport à $x$ :

$$T(t, x-\Delta x) = T(t,x) - \Delta x\,\frac{\partial T}{\partial x}(t,x) + \frac{\Delta x^2}{2}\,\frac{\partial^2 T}{\partial x^2}(t,x) + o(\Delta x^2)$$

c. au second ordre par rapport à $x$ :

$$T(t, x+\Delta x) = T(t,x) + \Delta x\,\frac{\partial T}{\partial x}(t,x) + \frac{\Delta x^2}{2}\,\frac{\partial^2 T}{\partial x^2}(t,x) + o(\Delta x^2)$$

### Q10
#### Solution
En sommant b et c, les termes en dérivée première s'éliminent, ce qui donne :

$$\boxed{\frac{\partial^2 T}{\partial x^2}(t,x) \approx \frac{T(t,x-\Delta x) + T(t,x+\Delta x) - 2T(t,x)}{\Delta x^2}}$$

### Q11
#### Solution
a. D'après Q9a, avec $T_i^n = T(t_n, x_i)$ :

$$\frac{\partial T}{\partial t}(t_n, x_i) \approx \frac{T_i^{n+1} - T_i^{n}}{\Delta t}$$

b. D'après Q10 :

$$\frac{\partial^2 T}{\partial x^2}(t_n, x_i) \approx \frac{T_{i+1}^{n} + T_{i-1}^{n} - 2T_i^{n}}{\Delta x^2}$$

### Q12
#### Solution
L'équation de Q2 se réécrit $\partial T/\partial t = k_{\text{th}}\,\partial^2 T/\partial x^2$. En y injectant les relations de Q11 :

$$\boxed{T_i^{n+1} = T_i^{n} + \Delta t\, k_{\text{th}}\, \frac{T_{i+1}^{n} + T_{i-1}^{n} - 2T_i^{n}}{\Delta x^2}}$$

C'est un **schéma explicite** : $T^{n+1}$ se calcule uniquement à partir des valeurs au pas $n$.

### Q13
#### Solution
Instruction 1 (définition de la diffusivité, d'après Q7) :

```python
K = Lambda / (Rho * Cp)
```

### Q14
#### Solution
**Non.** L'équation (2) fait intervenir $T_{i-1}^n$ et $T_{i+1}^n$ : elle n'est valable que pour les points **intérieurs**, $i \in \{1, \dots, N_X - 1\}$. Aux points $i = 0$ et $i = N_X$, la température est imposée par les conditions aux limites (Q3).

### Q15
#### Solution
Instruction 2.1 (pas spatial, d'après Q8) :

```python
dx = L / N_X
```

Instruction 2.2 (pas temporel : $N_t$ intervalles dans $[0, t_{\max}]$) :

```python
dt = t_max / N_t
```

### Q16
#### Solution
Les Instructions 3.1 à 3.4 traduisent les conditions initiales et aux limites de Q3 :

```python
Temp[0, 0] = T_int             # Instruction 3.1
for i in range(1, N_X + 1):
    Temp[0, i] = T_ext         # Instruction 3.2

for n in range(1, N_t + 1):
    Temp[n, 0] = T_int         # Instruction 3.3
    Temp[n, N_X] = T_ext       # Instruction 3.4
```

### Q17
#### Solution
Instructions 4.1 à 4.3 (boucle de mise à jour, d'après Q12 et Q14) :

```python
for n in range(N_t):                   # Instruction 4.1
    for i in range(1, N_X):            # Instruction 4.2
        Temp[n+1, i] = Temp[n, i] + dt * K / dx**2 * (
            Temp[n, i+1] + Temp[n, i-1] - 2 * Temp[n, i]
        )                              # Instruction 4.3
```

### Q18
#### Solution
À $t=0$, tous les points sauf le premier sont à $5\,^\circ\mathrm{C}$. Ensuite, les points intérieurs se réchauffent et les profils se rapprochent de la droite de Q4. On classe ainsi les courbes de la figure 4 de bas en haut à l'intérieur de la paroi.

$$
\begin{array}{l|r}
\text{Courbe} & \text{Instant (s)}\\ \hline
3\ \text{(ronds)} & 0\\
1\ \text{(trait plein)} & 6\,000\\
4\ \text{(croix)} & 12\,000\\
2\ \text{(tirets)} & 18\,000
\end{array}
$$

### Q19
#### Solution
**Le régime permanent est presque atteint, mais la courbe 2 reste légèrement incurvée.** Pour $x/L=0{,}4$, le profil permanent de Q4 donne $14\,^\circ\mathrm{C}$.

Avec les valeurs de l'algorithme 1, $\Delta t=200\ \mathrm{s}$. À $18\,000\ \mathrm{s}$, on trouve `Temp[90, 2]` proche de $13{,}66\,^\circ\mathrm{C}$, puis $13{,}67\,^\circ\mathrm{C}$ au pas suivant. La température évolue donc encore.

## Partie III — Études des performances acoustiques

### Q20
#### Solution
Bilan de conservation de la masse sur une tranche $[x, x+\mathrm{d}x]$, en 1D selon $x$ : $\frac{\partial \rho}{\partial t} + \frac{\partial (\rho v_1)}{\partial x} = 0$. Linéarisé ($\rho = \rho_0 + \rho_1$, $v_1$ petit ; les produits de petites perturbations sont négligés) :

$$\boxed{\frac{\partial \rho}{\partial t} + \rho_0\,\frac{\partial v_1}{\partial x} = 0}$$

(au premier ordre, $\partial \rho/\partial t = \partial \rho_1/\partial t$).

### Q21
#### Solution
Loi linéarisée de conservation de la quantité de mouvement (équation d'Euler), en 1D selon $x$ :

$$\boxed{\rho_0\,\frac{\partial v_1}{\partial t} = -\frac{\partial p}{\partial x}}$$

(le gradient de la pression d'équilibre $p_0$ est nul ; il reste $-\partial p_1/\partial x$).

### Q22
#### Solution
Par définition du coefficient de compressibilité isentropique $\chi_S = \frac{1}{\rho}\left(\frac{\partial \rho}{\partial p}\right)_S$, linéarisée en $p = p_0 + p_1$ et $\rho = \rho_0 + \rho_1$ :

$$\boxed{\rho_1 = \rho_0\, \chi_S\, p_1}$$

### Q23
#### Solution
En dérivant Q20 par rapport à $t$ et Q21 par rapport à $x$, on élimine $v_1$ ; avec Q22 ($\partial \rho_1/\partial t = \rho_0 \chi_S\,\partial p_1/\partial t$), il vient :

$$\frac{\partial^2 p_1}{\partial x^2} = \rho_0\, \chi_S\, \frac{\partial^2 p_1}{\partial t^2}$$

soit l'équation (3), avec l'expression de la célérité :

$$\boxed{\frac{\partial^2 p_1}{\partial x^2} - \frac{1}{c^2}\,\frac{\partial^2 p_1}{\partial t^2} = 0}$$

$$\boxed{c = \frac{1}{\sqrt{\rho_0\,\chi_S}}}$$

Comme $p_0$ est constante, $p=p_0+p_1$ vérifie la même équation.

### Q24
#### Solution
Analyse dimensionnelle :

- $[\rho_0 c] = \text{kg}\cdot\text{m}^{-3} \times \text{m}\cdot\text{s}^{-1} = \text{kg}\cdot\text{m}^{-2}\cdot\text{s}^{-1}$ ;
- $[p/v] = \text{Pa}/(\text{m}\cdot\text{s}^{-1}) = \text{kg}\cdot\text{m}^{-1}\cdot\text{s}^{-2} / (\text{m}\cdot\text{s}^{-1}) = \text{kg}\cdot\text{m}^{-2}\cdot\text{s}^{-1}$.

Les deux unités coïncident : $\rho_0 c$ est bien homogène à un rapport pression sur vitesse.

### Q25
#### Solution
On note ici $p(x,t) = f(t - x/c) + g(t + x/c)$ la surpression acoustique, solution de l'équation (3). D'après (4) et (5), $p_1 = +Z v_1$ pour l'onde directe (argument $t - x/c$) et $p_1 = -Z v_1$ pour l'onde rétrograde (argument $t + x/c$), avec $Z = \rho_0 c$. Le champ de vitesse général dans le fluide est donc :

$$\boxed{v_1(x,t) = \frac{1}{\rho_0 c}\left[f\!\left(t - \frac{x}{c}\right) - g\!\left(t + \frac{x}{c}\right)\right]}$$

### Q26
#### Solution
On prend l'onde incidente de (6) comme référence de phase, avec $p_i=p_1$ réel et $k=\omega/c$. Les amplitudes $p_r$ et $p_t$ sont complexes pour tenir compte des déphasages à la réflexion et à la transmission. Les surpressions réelles s'écrivent

$$
\begin{aligned}
p_i(x,t) &= p_i\cos(\omega t-kx),\\
p_r(x,t) &= \operatorname{Re}\!\left(p_r\,e^{i(\omega t+kx)}\right),\\
p_t(x,t) &= \operatorname{Re}\!\left(p_t\,e^{i(\omega t-kx)}\right).
\end{aligned}
$$

D'après Q25, avec $Z=\rho_0 c$ commun aux deux milieux, seule l'onde réfléchie se propage vers les $x$ décroissants. Les vitesses sont donc

$$
\begin{aligned}
v_i(x,t) &= p_i(x,t)/Z,\\
v_r(x,t) &= -p_r(x,t)/Z,\\
v_t(x,t) &= p_t(x,t)/Z.
\end{aligned}
$$

### Q27
#### Solution
a. Continuité de la vitesse particulaire en $x = 0$ (la plaque, sans raideur, est entraînée par le fluide) :

$$p_i - p_r = p_t$$

b. Principe fondamental de la dynamique appliqué à un élément de surface $\mathrm{d}S$ de la plaque, de masse $\mu\,\mathrm{d}S$ :

$$\mu\,\frac{\partial v}{\partial t}\bigg|_{x=0} = p(0^-, t) - p(0^+, t)$$

En amplitudes complexes, avec $v_t = p_t/Z$ et $\partial/\partial t \to i\omega$ :

$$i\mu\omega\,\frac{p_t}{Z} = p_i + p_r - p_t$$

c. On remplace $p_r$ par $p_i-p_t$ dans l'équation de la dynamique. Il vient $(2Z+i\mu\omega)p_t=2Zp_i$. On en déduit $t$, puis $r=1-t$.

$$\boxed{r = \frac{p_r}{p_i} = \frac{i\mu\omega}{2Z + i\mu\omega}}$$

$$\boxed{t = \frac{p_t}{p_i} = \frac{2Z}{2Z + i\mu\omega}}$$

### Q28
#### Solution
Pour les ondes incidente et transmise, dirigées vers les $x$ croissants, $v=p/Z$. La moyenne de $\cos^2$ sur une période vaut $1/2$, quelle que soit la phase. Pour une amplitude complexe $p_{\text{amp}}$, on a donc

$$\langle I\rangle = \langle pv\rangle = \frac{|p_{\text{amp}}|^2}{2Z}.$$

L'impédance étant identique dans les deux milieux, le rapport des flux vaut

$$
\begin{aligned}
\mathcal{T}_{\text{en}} &= \frac{\langle I_t\rangle}{\langle I_i\rangle}\\
&= |t|^2\\
&= \frac{4Z^2}{4Z^2 + \mu^2 \omega^2}.
\end{aligned}
$$

En dB :

$$\boxed{\mathcal{T}_{\text{en,dB}} = 10\log_{10}\!\left(\frac{4Z^2}{4Z^2 + \mu^2\omega^2}\right)}$$

(valeur négative : la paroi atténue ; l'indice d'amortissement de l'équation (8) vaut $R_w = -\mathcal{T}_{\text{en,dB}}$).

### Q29
#### Solution
Le fichier `Resultats.txt` contient **trois lignes** de valeurs séparées par des tabulations. On suppose les lignes dans l'ordre de la première phrase de Q29, à savoir fréquence, intensité au récepteur, intensité à l'émetteur. Si le fichier suit l'ordre des noms de listes dans la suite de la question, il suffit de permuter les deux dernières listes dans `lignes`.

```python
# Instructions 1.1
frequence, I_emetteur, I_recepteur = [], [], []
lignes = [frequence, I_recepteur, I_emetteur]
i = 0

for lu in Fichier:
    ligne = lu.split("\t")
    # Instructions 1.2
    for valeur in ligne:
        lignes[i].append(float(valeur))
    i += 1

# Instructions 1.3
Fichier.close()
frequence = np.array(frequence)
I_emetteur = np.array(I_emetteur)
I_recepteur = np.array(I_recepteur)
```

### Q30
#### Solution
Instruction 2 (équation (8)) :

```python
Gain_dB = 10 * np.log10(I_emetteur / I_recepteur)
```

### Q31
#### Solution
Instructions 3.1 à 3.5 (tracé de la figure 7) :

```python
plt.plot(frequence, Gain_dB, 'k+', label='points exp.')  # 3.1
plt.legend()                                             # 3.2
plt.xlabel('fréquence [Hz]')                             # 3.3
plt.ylabel("Indice d'amortissement acoustique [dB]")      # 3.4
plt.title('Évolution du gain en fonction de la fréquence')  # 3.5
plt.show()
```

## Partie IV — Étude de la fabrication du Kairlin®

### Q32
#### Solution
Sur les courbes de transmittance de la figure 9, on retient la longueur d'onde $\lambda$ qui **maximise le contraste** entre les deux constituants, c'est-à-dire qui maximise $\left|T_{\text{PLA}}(\lambda) - T_{\text{lin}}(\lambda)\right|$ : c'est à cette longueur d'onde que le seuillage séparera le mieux les deux éléments. **L'élément le plus sombre est celui de transmittance la plus faible** à cette longueur d'onde : la fibre de lin, milieu hétérogène et diffusant, a la transmittance la plus faible (le PLA étant transparent dans le visible). Vers **$350\ \mathrm{nm}$**, la figure 9 donne environ 90 % de transmission pour le PLA et au plus 2 % pour le lin. Le contraste est alors proche du maximum.

### Q33
#### Solution
Fonction `Seuil(X)` (Instructions 3.1 à 3.3) :

```python
def Seuil(x):
    Vseuil = 100
    if x > Vseuil:           # Instruction 3.1
        return 255           # Instruction 3.2
    else:
        return 0             # Instruction 3.3
```

### Q34
#### Solution
Application de `Seuil` à toute l'image (Instructions 3.4 à 3.6) :

```python
for i in range(nb_lignes):                    # Instruction 3.4
    for j in range(nb_colonnes):              # Instruction 3.5
        image_sortie[i, j] = Seuil(image_sortie[i, j, 0])  # 3.6
        # Ajouter ici l'instruction 3.8 de Q35.
```

La conversion en gris du sujet affecte la même valeur aux trois composantes du pixel. On lit donc une seule composante pour fournir un scalaire à `Seuil`. NumPy recopie le résultat sur les trois composantes.

### Q35
#### Solution
Chaque pixel contribue à la moyenne par son intensité après seuillage divisée par le nombre de pixels. On complète ainsi l'algorithme 3.

```python
V_Moyenne = 0
N_pixel = nb_lignes * nb_colonnes                        # 3.7
for i in range(nb_lignes):
    for j in range(nb_colonnes):
        image_sortie[i, j] = Seuil(image_sortie[i, j, 0])
        V_Moyenne = V_Moyenne + int(image_sortie[i, j, 0]) / N_pixel  # 3.8
Pourcentage = 100 * V_Moyenne / 255                      # 3.9
```

Seuls les pixels blancs contribuent à la somme. La moyenne exprimée en pourcentage du niveau maximal mesure donc la part de **PLA**. Pour obtenir directement le pourcentage de **fibres** annoncé dans la légende de l'algorithme, on écrirait en 3.9 `Pourcentage = 100 * (1 - V_Moyenne / 255)`.

### Q36
#### Solution
Entre les deux repères, le code balaie une seule fois chacun des $N_{\text{pixel}}$ pixels et appelle `Seuil`, qui s'exécute en temps constant. La complexité temporelle asymptotique est donc :

$$\boxed{\Theta(N_{\text{pixel}})}$$

(linéaire en le nombre de pixels, avec $N_{\text{pixel}} = N_{\text{lignes}} \times N_{\text{colonnes}}$).

### Q37
#### Solution
Avec l'instruction 3.9 de Q35, les 58,31 % correspondent aux pixels blancs (PLA). En supposant la coupe représentative du composite sans pores, on assimile les fractions de surface aux fractions volumiques. Dans $1\ \mathrm{m}^3$, le lin occupe donc $0{,}4169\ \mathrm{m}^3$ et le PLA $0{,}5831\ \mathrm{m}^3$.

On applique $m=\rho V$ avec $\rho_{\text{lin}}=1400\ \mathrm{kg\,m^{-3}}$ et $\rho_{\text{PLA}}=1250\ \mathrm{kg\,m^{-3}}$.

$$\boxed{m_{\text{fibres}} = 0{,}4169 \times 1400\ \mathrm{kg} \approx 584\ \mathrm{kg}}$$

$$\boxed{m_{\text{PLA}} = 0{,}5831 \times 1250\ \mathrm{kg} \approx 729\ \mathrm{kg}}$$

Si les 58,31 % désignent déjà la part de fibres, comme le suggère la légende, les fractions sont inversées. On obtient alors $816\ \mathrm{kg}$ de lin et $521\ \mathrm{kg}$ de PLA.

### Q38
#### Solution
La DMAP intervient bien dans le mécanisme (elle attaque le carbone carbonyle de l'acide activé et forme un intermédiaire acyl-DMAP), mais elle est **régénérée à la dernière étape** du cycle : consommée puis restituée, elle n'apparaît pas dans l'équation bilan globale de la réaction. C'est donc un **catalyseur**.

### Q39
#### Solution
Sur le document réponse, chaque $\curvearrowright$ indique le trajet d'un doublet. On note $C_a$ le carbone du carbonyle de l'acide, $C_d$ le carbone central du DCC, $O_b$ l'oxygène qui les relie après activation et $N_p$ l'azote du cycle pyridinique de la DMAP.

**Première ligne et flèche verticale**

1. Déprotonation du carboxyle. Doublet de $N_p\curvearrowright$ H du groupe COOH, puis liaison $\mathrm{O-H}\curvearrowright$ O. On obtient le lactate et la DMAP protonée.
2. Addition au DCC. Doublet de $\mathrm{O^-}\curvearrowright C_d$ et doublet $\pi$ de la liaison $C_d{=}\mathrm{N}$ du bas $\curvearrowright$ N du bas.
3. Pour retrouver le NH en haut sur le dessin, écrire l'autre forme mésomère de l'anion. Le doublet de l'azote négatif du bas forme la liaison $\pi$ avec $C_d$ et le doublet $\pi$ de la liaison du haut revient sur l'azote du haut. Doublet de cet azote $\curvearrowright$ H de la DMAP protonée et liaison $N_p{-}\mathrm{H}\curvearrowright N_p$. On obtient l'O-acylisourée.

**Deuxième ligne**

4. Protonation. Doublet de l'azote iminé du bas $\curvearrowright \mathrm{H^+}$.
5. Formation de l'acylpyridinium. Doublet de $N_p\curvearrowright C_a$ et doublet $\pi$ du carbonyle $\curvearrowright$ O. Le doublet de $\mathrm{O^-}$ reforme le carbonyle et la liaison $C_a{-}O_b$ cède son doublet à $O_b$.

   Un doublet de $O_b$ forme alors la liaison $\pi$ avec $C_d$ tandis que le doublet $\pi$ de $C_d{=}\mathrm{N^+H}$ revient sur N. On libère la dicyclohexylurée (DCU).

**Dernière ligne**

6. Formation de l'ester. Doublet de l'oxygène **alcoolique** du second acide lactique $\curvearrowright C_a$ et doublet $\pi$ du carbonyle $\curvearrowright$ O. Le doublet de $\mathrm{O^-}$ reforme le carbonyle et la liaison $C_a{-}N_p$ cède son doublet à $N_p$, ce qui régénère la DMAP.

   Enfin, le doublet de la liaison O–H de l'oxonium revient sur O, avec libération de $\mathrm{H^+}$ comme sur le document.

### Q40
#### Solution
La chaîne ouverte de la figure 10, $\mathrm{PLA}_N=\mathrm{H[O{-}C(=O){-}CH(CH_3)]}_N\mathrm{OH}$, possède $N-1$ liaisons ester. Le bilan formel de la polycondensation est

$$N\,\mathrm{C_3H_6O_3}\longrightarrow \mathrm{PLA}_N+(N-1)\,\mathrm{H_2O}.$$

Dans l'estérification de Steglich, chaque liaison formée consomme une molécule de DCC et produit une molécule de DCU (Q39). Le bilan du protocole est donc

$$N\,\mathrm{C_3H_6O_3}+(N-1)\,\mathrm{DCC}\longrightarrow \mathrm{PLA}_N+(N-1)\,\mathrm{DCU}.$$

Tableau d'avancement en moles, avec $n_D$ la quantité initiale de DCC et $\xi_f$ l'avancement final.

$$
\begin{array}{l|ccc}
\text{Espèce} & \text{Départ} & \text{En cours} & \text{Fin}\\ \hline
\text{Acide lactique} & n_0 & n_0-N\xi & n_0-N\xi_f\\
\mathrm{DCC} & n_D & n_D-(N-1)\xi & n_D-(N-1)\xi_f\\
\mathrm{PLA}_N & 0 & \xi & \xi_f\\
\mathrm{DCU} & 0 & (N-1)\xi & (N-1)\xi_f
\end{array}
$$

La quantité de DCC n'étant pas indiquée, on le suppose en quantité suffisante. L'acide est alors limitant et $\xi_{\max}=n_0/N$.

Quantité initiale d'acide lactique ($V = 150$ mL, $\rho_A = 1{,}25\ \text{g}\cdot\text{cm}^{-3}$, $M_A = 90\ \text{g}\cdot\text{mol}^{-1}$) :

$$n_0 = \frac{\rho_A V}{M_A} = \frac{1{,}25 \times 150}{90} \approx 2{,}083\ \text{mol}$$

Pour $N=10$, le bilan formel donnerait $10\times90-9\times18=738\ \mathrm{g\,mol^{-1}}$. Pour le calcul du rendement isolé, on conserve la valeur $M_{\text{PLA}}=700\ \mathrm{g\,mol^{-1}}$ fournie par le sujet. La masse théorique vaut alors

$$m_{\text{th}} = \xi_{\max}\, M_{\text{PLA}} = \frac{2{,}083}{10} \times 700 \approx 145{,}8\ \text{g}$$

**Rendement** :

$$\boxed{\eta = \frac{m_{\text{obtenue}}}{m_{\text{th}}} = \frac{1{,}22}{145{,}8} \approx 8{,}4\times10^{-3} \approx 0{,}84\ \%}$$

Le protocole laisse réagir le mélange **42 h à température ambiante** : la réaction est **lente**.

### Q41
#### Solution
a. On note $[L]=[\mathrm{Lac}]$ la concentration en acide lactique et $k_r$ la constante de vitesse de réaction. À volume constant, la vitesse volumique de réaction est $v_r=(1/V)\,\mathrm{d}\xi/\mathrm{d}t=k_r[L]^2$. Comme $n_{\mathrm{Lac}}=n_0-N\xi$, la vitesse volumique de disparition vaut

$$v_{\mathrm{disp}}=N v_r=N k_r[L]^2.$$

b. Par définition, $v_{\mathrm{disp}}=-\mathrm{d}[L]/\mathrm{d}t$, d'où

$$\boxed{\frac{d[L]}{dt} = -N\, k_r\, [L]^2}$$

### Q42
#### Solution
En séparant les variables, $\mathrm{d}[L]/[L]^2 = -N k_r\,\mathrm{d}t$, et avec $[L](0) = [L]_0$ :

$$\boxed{[L](t) = \frac{[L]_0}{1 + N\, k_r\, [L]_0\, t}}$$

### Q43
#### Solution
« 95 % de l'acide lactique transformé » signifie $[L] = 0{,}05\,[L]_0$, donc $1 + N k_r [L]_0\, t_{95} = 20$ :

$$t_{95} = \frac{19}{N\, k_r\, [L]_0}$$

Concentration initiale dans le mélange (100 mL de toluène + 150 mL d'acide lactique, soit 250 mL) :

$$
\begin{aligned}
\left[L\right]_0 &= \frac{n_0}{V_{\text{mélange}}}\\
      &\approx \frac{2{,}083}{0{,}250}\ \mathrm{mol\,L^{-1}}\\
      &\approx 8{,}33\times10^{-3}\ \mathrm{mol\,cm^{-3}}.
\end{aligned}
$$

Application numérique avec $k_r = 1{,}25\times10^{-3}\ \text{mol}^{-1}\cdot\text{s}^{-1}\cdot\text{cm}^{3}$ et $N = 10$ (unités cohérentes en mol/cm³ et cm³) :

$$\boxed{t_{95} = \frac{19}{10 \times 1{,}25\times10^{-3} \times 8{,}33\times10^{-3}} \approx 1{,}82\times10^{5}\ \text{s} \approx 50{,}7\ \text{h}}$$

**Les durées sont du même ordre de grandeur.** À 42 h, le modèle prévoit une conversion de $1-1/(1+Nk_r[L]_0\,t)\approx 94{,}0\,\%$. Le seuil de 95 % n'est donc pas tout à fait atteint. Cette conversion théorique de l'acide se distingue du rendement en PLA isolé après purification (Q40).

### Q44
#### Solution
Énergie fournie par l'agitateur (puissance électrique 40 W pendant 42 h) :

$$
\begin{aligned}
E &= P\,\Delta t\\
  &= 40 \times 42\ \mathrm{Wh}\\
  &= 1680\ \mathrm{Wh}\\
  &= 6{,}048\times10^6\ \mathrm{J}.
\end{aligned}
$$

Volume de PLA produit :

$$
\begin{aligned}
V_{\text{PLA}} &= \frac{m}{\rho_{\text{PLA}}}\\
               &= \frac{1{,}22}{1{,}25}\ \mathrm{cm^3}\\
               &= 0{,}976\ \mathrm{cm^3}\\
               &= 9{,}76\times10^{-7}\ \mathrm{m^3}.
\end{aligned}
$$

Énergie volumique grise du PLA :

$$\boxed{E_{g,\text{PLA}} = \frac{E}{V_{\text{PLA}}} = \frac{1680}{9{,}76\times10^{-7}} \approx 1{,}72\times10^{9}\ \text{Wh}\cdot\text{m}^{-3}}$$

### Q45
#### Solution
L'énergie grise volumique du composite est la moyenne des énergies grises volumiques des constituants, pondérée par leurs fractions volumiques (Q37) :

$$E_{g,\text{Kairlin}} = 0{,}4169\, E_{g,\text{lin}} + 0{,}5831\, E_{g,\text{PLA}}$$

Avec $E_{g,\text{lin}} = 40\ \text{kWh}\cdot\text{m}^{-3} = 4{,}0\times10^{4}\ \text{Wh}\cdot\text{m}^{-3}$ et $E_{g,\text{PLA}} \approx 1{,}72\times10^{9}\ \text{Wh}\cdot\text{m}^{-3}$ :

$$\boxed{E_{g,\text{Kairlin}} \approx 1{,}00\times10^{9}\ \mathrm{Wh\,m^{-3}}}$$

Soit environ $1{,}00\times10^6\ \mathrm{kWh\,m^{-3}}$, essentiellement dus au PLA. Si l'on interprète les 58,31 % comme la fraction de lin, la même pondération avec les fractions inversées donne $7{,}18\times10^8\ \mathrm{Wh\,m^{-3}}$ en utilisant la valeur non arrondie de Q44.

## Bilan

- **Partie II (thermique)** : hypothèses 1D (plaque infinie, matériau homogène isotrope) → $T = T(t,x)$ ; équation $\rho c_p\,\partial T/\partial t = \lambda_{\text{iso}}\,\partial^2 T/\partial x^2$ ; CL de Dirichlet et CI ; régime permanent : profil linéaire $T_{\text{int}} + (T_{\text{ext}} - T_{\text{int}})x/L$ ; $r_{\text{th}} = L/\lambda_{\text{iso}}$ → $L \approx 0{,}117$ m.

  Diffusivité $k_{\text{th}} = \lambda_{\text{iso}}/(\rho c_p)$ ; discrétisation $\Delta x = L/N_X$, Taylor-Young, schéma explicite $T_i^{n+1} = T_i^n + \Delta t\,k_{\text{th}}(T_{i+1}^n + T_{i-1}^n - 2T_i^n)/\Delta x^2$, valable seulement pour $i \in \{1,\dots,N_X-1\}$ (bords imposés) ; régime permanent presque atteint à $t = 18\,000$ s.
- **Partie III (acoustique)** : acoustique linéaire → $\partial\rho/\partial t + \rho_0\,\partial v_1/\partial x = 0$, $\rho_0\,\partial v_1/\partial t = -\partial p_1/\partial x$, $\rho_1 = \rho_0\chi_S p_1$ → onde de d'Alembert, $c = 1/\sqrt{\rho_0\chi_S}$, impédance $Z = \rho_0 c$.

  Paroi mince de masse surfacique $\mu$ : continuité de $v$ en $x=0$ + PFD sur la plaque → $r = i\mu\omega/(2Z+i\mu\omega)$, $t = 2Z/(2Z+i\mu\omega)$ ; $\mathcal{T}_{\text{en}} = |t|^2 = 4Z^2/(4Z^2+\mu^2\omega^2)$.

  Python : lecture ligne à ligne (`split`), conversion `np.array`, $R_w = 10\log_{10}(I_e/I_r)$, tracé `plt.plot` avec légende et titres.
- **Partie IV (fabrication)** : seuillage d'image (`Seuil`, double boucle sur les pixels, complexité $\Theta(N_{\text{pixel}})$), 58,31 % de pixels blancs (PLA) → $m_{\text{fibres}} \approx 584$ kg et $m_{\text{PLA}} \approx 729$ kg par m³ ; DMAP = catalyseur (consommée puis régénérée) ; polycondensation : $N$ monomères → une chaîne et $N-1$ molécules d'eau dans le bilan formel, rendement $\approx 0{,}84\ \%$, réaction lente (42 h).

  Cinétique d'ordre 2 : $[L] = [L]_0/(1 + N k_r [L]_0 t)$, $t_{95} \approx 1{,}8\times10^5$ s $\approx 51$ h ; $E_{g,\text{PLA}} \approx 1{,}7\times10^9$ Wh·m⁻³ ; $E_{g,\text{Kairlin}} \approx 1{,}00\times10^9$ Wh·m⁻³.
