# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique filière TPC du concours CCINP, session 2023 (épreuve TPC7MO, durée 4 h ; calculatrices autorisées ; programmes en Python, bibliothèques numpy et matplotlib documentées en annexe ; un document réponse à rendre contient le mécanisme réactionnel de Q39). Le sujet porte sur le **Kairlin®**, composite biosourcé développé par Kaïros (renfort de fibres de lin, matrice d'acide polylactique PLA) : il s'agit de dimensionner une paroi isolante conforme aux recommandations thermiques et acoustiques du génie civil, puis d'évaluer l'énergie grise volumique du matériau.

**Trois parties indépendantes et 45 questions** (poids annoncés : partie II 41 %, partie III 26 %, partie IV 33 %) :

- **Partie II — Performances thermiques (Q1–Q19)** : modélisation 1D de la conduction dans la paroi (équation de la diffusion, conditions aux limites et initiales, régime permanent, résistance thermique surfacique), puis discrétisation (Taylor-Young) et schéma explicite en Python pour le régime transitoire ;
- **Partie III — Performances acoustiques (Q20–Q31)** : équations de l'acoustique linéaire (conservation de la masse, de la quantité de mouvement, loi isentropique), onde de d'Alembert, impédance acoustique ; réflexion/transmission à travers une paroi mince de masse surfacique $\mu$ (coefficients $r$, $t$, transmission en énergie) ; traitement Python d'un fichier de mesures et tracé de l'indice d'amortissement $R_w$ ;
- **Partie IV — Fabrication du Kairlin® (Q32–Q45)** : traitement d'image Python (seuillage, pourcentage de fibres, complexité), puis chimie : mécanisme de l'estérification de Steglich (DCC/DMAP), cinétique d'ordre 2 de la polycondensation de l'acide lactique, rendement, énergie grise volumique.

**Limite de la source** : le fichier `sujet.txt` de la filière TPC ne contient que la page de garde (PDF scanné, non OCRisé) ; le texte intégral retenu est celui de la même épreuve 7MO côté PC (PC7MO 2023), épreuve identique (même code 7MO ; constat sur les sessions 2019 et 2024 où PC7MO et TPC7MO ont le même contenu page pour page). Les figures 1 à 11, les algorithmes 1 à 3 et le document réponse (mécanisme réactionnel) sont des images sans texte : pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée dans la revue.

## Partie I — Contexte de l'étude

Partie introductive sans question : présentation du Kairlin® et de l'objectif du sujet (épaisseur minimale d'isolant conforme aux exigences thermique et acoustique, puis énergie grise volumique).

## Partie II — Étude des performances thermiques

**II.1 — Étude analytique du régime permanent**

### Q1
#### Solution
La modélisation unidimensionnelle selon $x$ repose sur les hypothèses suivantes :

- la paroi a une grande extension latérale devant son épaisseur $L$ (plaque « infinie ») : par invariance par translation selon $y$ et $z$, la température est uniforme dans tout plan parallèle à la paroi, donc $T = T(t,x)$ ;
- le matériau est homogène et isotrope, de conductivité thermique $\lambda_{\text{iso}}$ uniforme ;
- le transfert thermique se fait uniquement par conduction selon $x$ (pas d'effet de bord, pas de source interne).

### Q2
#### Solution
Équation de la diffusion thermique en régime non permanent, sans source interne (forme 3D) :

$$\rho\, c_p\, \frac{\partial T}{\partial t} = \lambda_{\text{iso}}\, \Delta T$$

Simplifiée en 1D selon $x$ (hypothèse de Q1) :

$$\boxed{\rho\, c_p\, \frac{\partial T}{\partial t} = \lambda_{\text{iso}}\, \frac{\partial^2 T}{\partial x^2}}$$

### Q3
#### Solution
Conditions aux limites (températures imposées aux faces, de Dirichlet), pour $t > 0$ :

$$T(t, x=0) = T_{\text{int}} = 20\ ^\circ\text{C}$$

$$T(t, x=L) = T_{\text{ext}} = 5\ ^\circ\text{C}$$

Conditions initiales, à $t = 0$ :

$$T(0, x>0) = T_{\text{ext}} = 5\ ^\circ\text{C}$$

$$T(0, x=0) = T_{\text{int}} = 20\ ^\circ\text{C}$$

### Q4
#### Solution
En régime permanent, $\partial T/\partial t = 0$, donc d'après Q2 : $\mathrm{d}^2 T/\mathrm{d}x^2 = 0$, soit $T(x) = ax + b$. Les conditions aux limites $T(0) = T_{\text{int}}$ et $T(L) = T_{\text{ext}}$ donnent :

$$\boxed{T(x) = T_{\text{int}} + \left(T_{\text{ext}} - T_{\text{int}}\right)\frac{x}{L}}$$

Le profil de température en régime permanent est linéaire.

### Q5
#### Solution
La **résistance thermique** est l'analogue thermique de la résistance électrique (loi d'Ohm thermique) : c'est le rapport de l'écart de température au flux thermique $\Phi$ traversant la paroi :

$$R_{\text{th}} = \frac{\Delta T}{\Phi}$$

En régime permanent, la loi de Fourier $\Phi = \lambda_{\text{iso}} S\,\Delta T / L$ donne :

$$R_{\text{th}} = \frac{L}{\lambda_{\text{iso}}\, S}$$

La **résistance thermique surfacique** est $r_{\text{th}} = S\,R_{\text{th}}$, soit :

$$\boxed{r_{\text{th}} = \frac{L}{\lambda_{\text{iso}}}}$$

en m²·K·W⁻¹.

### Q6
#### Solution
On cherche $L$ telle que $r_{\text{th}} = L/\lambda_{\text{iso}} = 3{,}15\ \text{m}^2\cdot\text{K}\cdot\text{W}^{-1}$, avec $\lambda_{\text{iso}} = 0{,}037\ \text{W}\cdot\text{K}^{-1}\cdot\text{m}^{-1}$ :

$$\boxed{L = r_{\text{th}}\,\lambda_{\text{iso}} = 3{,}15 \times 0{,}037 = 0{,}11655\ \text{m} \approx 0{,}117\ \text{m} \approx 11{,}7\ \text{cm}}$$

**II.2 — Étude numérique du régime transitoire**

### Q7
#### Solution
En divisant l'équation de Q2 par $\rho c_p$, on fait apparaître la diffusivité thermique :

$$\boxed{k_{\text{th}} = \frac{\lambda_{\text{iso}}}{\rho\, c_p}}$$

en m²·s⁻¹.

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
k_th = lambda_iso / (rho * cp)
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
T = np.full(N_X + 1, T_ext)   # Instruction 3.1 : CI, T(0, x > 0) = T_ext
T[0] = T_int                   # Instruction 3.2 : CI, T(0, 0) = T_int
# puis, à chaque pas de temps :
T_new[0] = T_int               # Instruction 3.3 : CL en x = 0 pour t > 0
T_new[N_X] = T_ext             # Instruction 3.4 : CL en x = L pour t > 0
```

### Q17
#### Solution
Instructions 4.1 à 4.3 (boucle de mise à jour, d'après Q12 et Q14) :

```python
for i in range(1, N_X):        # Instruction 4.1 : points intérieurs uniquement
    T_new[i] = T[i] + dt * k_th * (T[i+1] + T[i-1] - 2*T[i]) / dx**2   # Instruction 4.2
T = T_new                      # Instruction 4.3 : mise à jour du tableau
```

### Q18
#### Solution
À $t = 0$ s, le profil est la condition initiale : $T_{\text{ext}}$ partout sauf en $x = 0$ où $T = T_{\text{int}}$. Lorsque $t$ augmente, le profil se rapproche progressivement de la droite du régime permanent (Q4). **Association** : la courbe la plus plate (à $T_{\text{ext}}$, avec le point à $T_{\text{int}}$ en $x=0$) correspond à $t = 0$ s ; les deux courbes intermédiaires, de plus en plus proches de la droite, correspondent à $t = 6\,000$ s puis $t = 12\,000$ s ; la droite elle-même correspond à $t = 18\,000$ s. (Figure 4 en image : l'ordre se déduit de la physique, limite signalée dans la revue.)

### Q19
#### Solution
**Oui.** À $t = 18\,000$ s, le profil est la droite $T(x) = T_{\text{int}} + (T_{\text{ext}} - T_{\text{int}})x/L$ : on a alors $\partial^2 T/\partial x^2 = 0$, donc d'après l'équation de diffusion $\partial T/\partial t = 0$ — le régime permanent est atteint.

## Partie III — Études des performances acoustiques

**III.1 — Modélisation de la propagation des ondes**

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

### Q24
#### Solution
Analyse dimensionnelle :

- $[\rho_0 c] = \text{kg}\cdot\text{m}^{-3} \times \text{m}\cdot\text{s}^{-1} = \text{kg}\cdot\text{m}^{-2}\cdot\text{s}^{-1}$ ;
- $[p/v] = \text{Pa}/(\text{m}\cdot\text{s}^{-1}) = \text{kg}\cdot\text{m}^{-1}\cdot\text{s}^{-2} / (\text{m}\cdot\text{s}^{-1}) = \text{kg}\cdot\text{m}^{-2}\cdot\text{s}^{-1}$.

Les deux unités coïncident : $\rho_0 c$ est bien homogène à un rapport pression sur vitesse.

### Q25
#### Solution
$p(x,t) = f(t - x/c) + g(t + x/c)$ est solution de l'équation (3). D'après (4) et (5), $p_1 = +Z v_1$ pour l'onde directe (argument $t - x/c$) et $p_1 = -Z v_1$ pour l'onde rétrograde (argument $t + x/c$), avec $Z = \rho_0 c$. Le champ de vitesse général dans le fluide est donc :

$$\boxed{v_1(x,t) = \frac{1}{\rho_0 c}\left[f\!\left(t - \frac{x}{c}\right) - g\!\left(t + \frac{x}{c}\right)\right]}$$

**III.2 — Réflexion et transmission des ondes**

### Q26
#### Solution
Onde incidente (milieu 1, vers les $x$ croissants), d'amplitude $p_i$, de pulsation $\omega$ et de nombre d'onde $k = \omega/c$ (équation (6)) :

$$p_i(x,t) = p_i \cos(\omega t - kx)$$

Onde réfléchie (milieu 1, vers les $x$ décroissants), d'amplitude $p_r$ :

$$p_r(x,t) = p_r \cos(\omega t + kx)$$

Onde transmise (milieu 2, vers les $x$ croissants), d'amplitude $p_t$ :

$$p_t(x,t) = p_t \cos(\omega t - kx)$$

Les champs de vitesse associés, d'après (4)-(5) avec $Z = \rho_0 c$ (identique dans les deux milieux) :

$$v_i = \frac{p_i}{Z}$$

$$v_r = -\frac{p_r}{Z}$$

$$v_t = \frac{p_t}{Z}$$

### Q27
#### Solution
a. Continuité de la vitesse particulaire en $x = 0$ (la plaque, sans raideur, est entraînée par le fluide) :

$$p_i - p_r = p_t$$

b. Principe fondamental de la dynamique appliqué à un élément de surface $\mathrm{d}S$ de la plaque, de masse $\mu\,\mathrm{d}S$ :

$$\mu\,\frac{\partial v}{\partial t}\bigg|_{x=0} = p(0^-, t) - p(0^+, t)$$

En amplitudes complexes, avec $v_t = p_t/Z$ et $\partial/\partial t \to i\omega$ :

$$i\mu\omega\,\frac{p_t}{Z} = p_i + p_r - p_t$$

c. En résolvant le système formé par a et b :

$$\boxed{r = \frac{p_r}{p_i} = \frac{i\mu\omega}{2Z + i\mu\omega}}$$

$$\boxed{t = \frac{p_t}{p_i} = \frac{2Z}{2Z + i\mu\omega}}$$

### Q28
#### Solution
Pour une onde progressive, l'intensité moyenne est $\langle I \rangle = \langle p\, v \rangle = \dfrac{p_{\text{amp}}^2}{2Z}$. Les deux milieux étant de même nature, le coefficient de transmission en énergie est le rapport des intensités, soit $|t|^2$ :

$$\mathcal{T}_{\text{en}} = \frac{\langle I_t \rangle}{\langle I_i \rangle} = |t|^2 = \frac{4Z^2}{4Z^2 + \mu^2 \omega^2}$$

En dB :

$$\boxed{\mathcal{T}_{\text{en,dB}} = 10\log_{10}\!\left(\frac{4Z^2}{4Z^2 + \mu^2\omega^2}\right)}$$

(valeur négative : la paroi atténue ; l'indice d'amortissement de l'équation (8) vaut $R_w = -\mathcal{T}_{\text{en,dB}}$).

**III.3 — Analyse des résultats expérimentaux**

### Q29
#### Solution
Instructions 1.1, 1.2 et 1.3 de l'algorithme 2 (chaque ligne du fichier résultat fournit la fréquence et les deux intensités) :

```python
frequence = [] ; I_emetteur = [] ; I_recepteur = []       # Instruction 1.1
with open('resultats.txt', 'r') as f:                     # Instruction 1.2
    for ligne in f:
        val = ligne.split()
        frequence.append(float(val[0]))
        I_emetteur.append(float(val[1]))
        I_recepteur.append(float(val[2]))
frequence = np.array(frequence)                           # Instruction 1.3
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
plt.plot(frequence, Gain_dB)                          # Instruction 3.1
plt.legend(['Gain_dB'])                               # Instruction 3.2
plt.xlabel('Fréquence (Hz)')                          # Instruction 3.3
plt.ylabel('Gain (dB)')                               # Instruction 3.4
plt.title('Amortissement acoustique du Kairlin')     # Instruction 3.5
plt.show()
```

## Partie IV — Étude de la fabrication du Kairlin®

**IV.1 — Étude macroscopique du matériau**

### Q32
#### Solution
Sur les courbes de transmittance de la figure 9, on retient la longueur d'onde $\lambda$ qui **maximise le contraste** entre les deux constituants, c'est-à-dire qui maximise $\left|T_{\text{PLA}}(\lambda) - T_{\text{lin}}(\lambda)\right|$ : c'est à cette longueur d'onde que le seuillage séparera le mieux les deux éléments. **L'élément le plus sombre est celui de transmittance la plus faible** à cette longueur d'onde : la fibre de lin, milieu hétérogène et diffusant, a la transmittance la plus faible (le PLA étant transparent dans le visible). (Figure 9 en image : le critère est déductible du texte ; la valeur exacte de $\lambda$ se lit sur la figure — limite signalée dans la revue.)

### Q33
#### Solution
Fonction `Seuil(X)` (Instructions 3.1 à 3.3) :

```python
def Seuil(X):                 # Instruction 3.1
    if X > Vseuil:            # Instruction 3.2
        return 255            # pixel blanc
    else:
        return 0              # Instruction 3.3 : pixel noir
```

### Q34
#### Solution
Application de `Seuil` à toute l'image (Instructions 3.4 à 3.6) :

```python
Image = plt.imread('kairlin.png')                 # Instruction 3.4 : tableau des nuances de gris
Image_seuil = np.zeros(Image.shape)               # Instruction 3.5 : image de sortie
for i in range(Image.shape[0]):                   # Instruction 3.6 : balayage des pixels
    for j in range(Image.shape[1]):
        Image_seuil[i, j] = Seuil(Image[i, j])
```

### Q35
#### Solution
Instructions 3.7 à 3.9 (moyenne des intensités, puis pourcentage) :

```python
Somme = np.sum(Image_seuil)                       # Instruction 3.7
V_Moyenne = Somme / N_pixel                       # Instruction 3.8
Pourcentage = 100 * V_Moyenne / 255              # Instruction 3.9 (255 = 100 %)
```

### Q36
#### Solution
Entre les deux repères, le code balaie une seule fois chacun des $N_{\text{pixel}}$ pixels et appelle `Seuil`, qui s'exécute en temps constant. La complexité temporelle asymptotique est donc :

$$\boxed{\Theta(N_{\text{pixel}})}$$

(linéaire en le nombre de pixels, avec $N_{\text{pixel}} = N_{\text{lignes}} \times N_{\text{colonnes}}$).

### Q37
#### Solution
Le pourcentage de fibres obtenu en surface (58,31 %) est assimilé à la fraction volumique de fibres (matériau homogène). Pour un volume de $1\ \text{m}^3$ : $V_{\text{fibres}} = 0{,}5831\ \text{m}^3$ et $V_{\text{PLA}} = 0{,}4169\ \text{m}^3$. Avec $\rho_{\text{lin}} = 1{,}4\ \text{g}\cdot\text{cm}^{-3} = 1400\ \text{kg}\cdot\text{m}^{-3}$ et $\rho_{\text{PLA}} = 1{,}25\ \text{g}\cdot\text{cm}^{-3} = 1250\ \text{kg}\cdot\text{m}^{-3}$ :

$$\boxed{m_{\text{fibres}} = 0{,}5831 \times 1400 \approx 816\ \text{kg}}$$

$$\boxed{m_{\text{PLA}} = 0{,}4169 \times 1250 \approx 521\ \text{kg}}$$

(par mètre cube de composite).

**IV.2 — Étude de la fabrication du polymère**

### Q38
#### Solution
La DMAP intervient bien dans le mécanisme (elle attaque le carbone carbonyle de l'acide activé et forme un intermédiaire acyl-DMAP), mais elle est **régénérée à la dernière étape** du cycle : consommée puis restituée, elle n'apparaît pas dans l'équation bilan globale de la réaction. C'est donc un **catalyseur**.

### Q39
#### Solution
Sur le document réponse, les flèches courbes à tracer pour le mécanisme de l'estérification de Steglich sont :

- la paire libre de l'azote de la DMAP attaque le carbone du carbonyle de l'acide activé (O-acylisouée formée avec le DCC) ; les électrons $\pi$ de C=O remontent sur l'oxygène ;
- la paire de cet oxygène reforme C=O en expulsant la dicyclohexylurée (DCU) : il se forme l'intermédiaire acyl-DMAP ;
- l'hydroxyle de l'alcool (acide lactique, ou chaîne en croissance) attaque le carbonyle de l'acyl-DMAP ; les électrons $\pi$ de C=O remontent sur O (intermédiaire tétraédrique) ;
- la paire de O reforme C=O en expulsant la DMAP, qui est régénérée : la liaison ester est formée.

(Le DR est une image : la description textuelle ci-dessus restitue les flèches du mécanisme — limite signalée dans la revue.)

### Q40
#### Solution
Équation de polycondensation générale (chaque motif du PLA provient d'un monomère d'acide lactique ayant perdu une molécule d'eau) ; pour un PLA à $N$ motifs élémentaires, $N$ monomères réagissent :

$$N\,\mathrm{C_3H_6O_3 \longrightarrow (C_3H_4O_2)_N + N\,H_2O}$$

Tableau d'avancement de la synthèse d'un PLA à $N$ motifs :

| | $N\ \mathrm{C_3H_6O_3}$ | $\mathrm{PLA}$ | $N\ \mathrm{H_2O}$ |
|---|---|---|---|
| état initial | $n_0$ | 0 | 0 |
| en cours | $n_0 - N\xi$ | $\xi$ | $N\xi$ |
| état final | $n_0 - N\xi_{\max}$ | $\xi_{\max}$ | $N\xi_{\max}$ |

avec $\xi_{\max} = n_0/N$. Quantité initiale d'acide lactique ($V = 150$ mL, $\rho_A = 1{,}25\ \text{g}\cdot\text{cm}^{-3}$, $M_A = 90\ \text{g}\cdot\text{mol}^{-1}$) :

$$n_0 = \frac{\rho_A V}{M_A} = \frac{1{,}25 \times 150}{90} \approx 2{,}083\ \text{mol}$$

Masse théorique de PLA ($M_{\text{PLA}} = 700\ \text{g}\cdot\text{mol}^{-1}$, $N = 10$) :

$$m_{\text{th}} = \xi_{\max}\, M_{\text{PLA}} = \frac{2{,}083}{10} \times 700 \approx 145{,}8\ \text{g}$$

**Rendement** :

$$\boxed{\eta = \frac{m_{\text{obtenue}}}{m_{\text{th}}} = \frac{1{,}22}{145{,}8} \approx 8{,}4\times10^{-3} \approx 0{,}84\ \%}$$

Le protocole laisse réagir le mélange **42 h à température ambiante** : la réaction est **lente**.

### Q41
#### Solution
a. La réaction étant d'ordre 2 par rapport à l'acide lactique, et chaque macromolécule de PLA consommant $N$ monomères, la vitesse volumique de disparition de l'acide lactique est :

$$v = -\frac{d[L]}{dt}$$

$$v = N\, k_r\, [L]^2$$

b. Soit :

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

$$[L]_0 = \frac{n_0}{V_{\text{mélange}}} = \frac{2{,}083}{0{,}250} = 8{,}33\ \text{mol}\cdot\text{L}^{-1} = 8{,}33\times10^{-3}\ \text{mol}\cdot\text{cm}^{-3}$$

Application numérique avec $k_r = 1{,}25\times10^{-3}\ \text{mol}^{-1}\cdot\text{s}^{-1}\cdot\text{cm}^{3}$ et $N = 10$ (unités cohérentes en mol/cm³ et cm³) :

$$\boxed{t_{95} = \frac{19}{10 \times 1{,}25\times10^{-3} \times 8{,}33\times10^{-3}} \approx 1{,}82\times10^{5}\ \text{s} \approx 50{,}7\ \text{h}}$$

**Accord avec le protocole** : oui — même ordre de grandeur que les 42 h de réaction (à 42 h, environ 94 % de l'acide lactique est transformé) ; la réaction est lente mais bien avancée à l'issue du protocole.

### Q44
#### Solution
Énergie fournie par l'agitateur (puissance électrique 40 W pendant 42 h) :

$$E = P\,\Delta t = 40 \times 42 \times 3600 = 6{,}048\times10^{6}\ \text{J} = 1680\ \text{Wh}$$

Volume de PLA produit :

$$V_{\text{PLA}} = \frac{m}{\rho_{\text{PLA}}} = \frac{1{,}22}{1{,}25} = 0{,}976\ \text{cm}^3 = 9{,}76\times10^{-7}\ \text{m}^3$$

Énergie volumique grise du PLA :

$$\boxed{E_{g,\text{PLA}} = \frac{E}{V_{\text{PLA}}} = \frac{1680}{9{,}76\times10^{-7}} \approx 1{,}72\times10^{9}\ \text{Wh}\cdot\text{m}^{-3}}$$

### Q45
#### Solution
L'énergie grise volumique du composite est la moyenne des énergies grises volumiques des constituants, pondérée par leurs fractions volumiques (Q37) :

$$E_{g,\text{Kairlin}} = 0{,}5831\, E_{g,\text{lin}} + 0{,}4169\, E_{g,\text{PLA}}$$

Avec $E_{g,\text{lin}} = 40\ \text{kWh}\cdot\text{m}^{-3} = 4{,}0\times10^{4}\ \text{Wh}\cdot\text{m}^{-3}$ et $E_{g,\text{PLA}} \approx 1{,}72\times10^{9}\ \text{Wh}\cdot\text{m}^{-3}$ :

$$\boxed{E_{g,\text{Kairlin}} \approx 0{,}5831 \times 4{,}0\times10^{4} + 0{,}4169 \times 1{,}72\times10^{9} \approx 7{,}2\times10^{8}\ \text{Wh}\cdot\text{m}^{-3}}$$

(soit environ $7{,}2\times10^{5}\ \text{kWh}\cdot\text{m}^{-3}$ ; l'empreinte est largement dominée par la production du PLA).

## Bilan

- **Partie II (thermique)** : hypothèses 1D (plaque infinie, matériau homogène isotrope) → $T = T(t,x)$ ; équation $\rho c_p\,\partial T/\partial t = \lambda_{\text{iso}}\,\partial^2 T/\partial x^2$ ; CL de Dirichlet et CI ; régime permanent : profil linéaire $T_{\text{int}} + (T_{\text{ext}} - T_{\text{int}})x/L$ ; $r_{\text{th}} = L/\lambda_{\text{iso}}$ → $L \approx 0{,}117$ m ; diffusivité $k_{\text{th}} = \lambda_{\text{iso}}/(\rho c_p)$ ; discrétisation $\Delta x = L/N_X$, Taylor-Young, schéma explicite $T_i^{n+1} = T_i^n + \Delta t\,k_{\text{th}}(T_{i+1}^n + T_{i-1}^n - 2T_i^n)/\Delta x^2$, valable seulement pour $i \in \{1,\dots,N_X-1\}$ (bords imposés) ; régime permanent atteint à $t = 18\,000$ s.
- **Partie III (acoustique)** : acoustique linéaire → $\partial\rho/\partial t + \rho_0\,\partial v_1/\partial x = 0$, $\rho_0\,\partial v_1/\partial t = -\partial p_1/\partial x$, $\rho_1 = \rho_0\chi_S p_1$ → onde de d'Alembert, $c = 1/\sqrt{\rho_0\chi_S}$, impédance $Z = \rho_0 c$ ; paroi mince de masse $\mu$ : continuité de $v$ en $x=0$ + PFD sur la plaque → $r = i\mu\omega/(2Z+i\mu\omega)$, $t = 2Z/(2Z+i\mu\omega)$ ; $\mathcal{T}_{\text{en}} = |t|^2 = 4Z^2/(4Z^2+\mu^2\omega^2)$ ; Python : lecture ligne à ligne (`split`), conversion `np.array`, $R_w = 10\log_{10}(I_e/I_r)$, tracé `plt.plot` avec légende et titres.
- **Partie IV (fabrication)** : seuillage d'image (`Seuil`, double boucle sur les pixels, complexité $\Theta(N_{\text{pixel}})$), pourcentage de fibres 58,31 % → $m_{\text{fibres}} \approx 816$ kg et $m_{\text{PLA}} \approx 521$ kg par m³ ; DMAP = catalyseur (consommée puis régénérée) ; polycondensation : $N$ monomères → 1 PLA + eau, rendement $\approx 0{,}84\ \%$, réaction lente (42 h) ; cinétique d'ordre 2 : $[L] = [L]_0/(1 + N k_r [L]_0 t)$, $t_{95} \approx 1{,}8\times10^5$ s $\approx 51$ h ; $E_{g,\text{PLA}} \approx 1{,}7\times10^9$ Wh·m⁻³ ; $E_{g,\text{Kairlin}} \approx 7{,}2\times10^8$ Wh·m⁻³.
- **Limites** : figures, algorithmes et DR en images non OCRisées (figures 4, 7, 9, algorithmes 1 à 3, DR de Q39) → méthodes données, réponses déduites du texte, aucune valeur inventée ; voir la revue.
