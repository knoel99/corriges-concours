# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique filière TPC du concours CCINP, session 2023 (épreuve TPC7MO, **durée 4 h** ; **calculatrices autorisées** ; programmes en Python, bibliothèques numpy et matplotlib documentées en annexe ; un document réponse à rendre contient le mécanisme réactionnel de Q39). Le sujet porte sur le **Kairlin®**, composite biosourcé de Kaïros (renfort de fibres de lin, matrice d'acide polylactique PLA) destiné d'abord aux voiliers de course, que l'on cherche à utiliser comme **isolant thermique et phonique du bâtiment** ; on veut déterminer l'épaisseur minimale de paroi conforme aux recommandations, puis l'énergie grise volumique du matériau.

**Découpage et notions mobilisées** — trois parties indépendantes, **45 questions**, de poids inégaux (partie II 41 %, partie III 26 %, partie IV 33 %, la partie I étant un contexte sans question) :

- **Partie II — Performances thermiques (Q1–Q19, 41 %)** : conduction thermique 1D (équation de la diffusion, diffusivité, conditions aux limites de Dirichlet, régime permanent, résistance thermique surfacique), puis **résolution numérique** : discrétisation spatiale et temporelle, développements de Taylor-Young, schéma explicite, complétion d'un code Python, lecture de courbes de profils de température ;
- **Partie III — Performances acoustiques (Q20–Q31, 26 %)** : acoustique linéaire (conservation de la masse et de la quantité de mouvement linéarisées, loi isentropique, équation de d'Alembert, impédance $Z = \rho_0 c$), réflexion/transmission sur une paroi mince de masse surfacique $\mu$ (coefficients $r$ et $t$, transmission en énergie en dB), puis **traitement de données Python** (lecture d'un fichier texte, calcul de $R_w$, tracé) ;
- **Partie IV — Fabrication du Kairlin® (Q32–Q45, 33 %)** : **traitement d'image** Python (seuillage, pourcentage de fibres, complexité), puis chimie organique et cinétique : estérification de Steglich (DCC/DMAP, catalyse), polycondensation de l'acide lactique, tableau d'avancement et rendement, cinétique d'ordre 2, énergie grise volumique.

**Difficulté et gestion du temps** : 4 h pour 45 questions, avec trois parties indépendantes — on peut panacher. Les questions très rentables et rapides : Q4–Q6 (permanent, résistance thermique), Q7–Q8, Q13–Q17 (compléter du code), Q20–Q25 (acoustique linéaire, cours classique), Q28, Q33–Q36 (code image), Q41–Q45 (cinétique et bilans chiffrés). Les questions qui demandent plus de soin : Q27 (système à deux équations pour $r$ et $t$), Q40 (tableau d'avancement avec $N$ motifs), Q43 (attention aux unités de $k_r$ en cm³). **Questions à ne pas manquer** : Q2–Q6, Q12, Q23, Q27, Q36, Q37, Q40, Q43–Q45.

**Limite de la source** : le fichier `sujet.txt` de la filière TPC ne contient que la page de garde (PDF scanné, non OCRisé) ; le texte intégral retenu est celui de la même épreuve 7MO côté PC (PC7MO 2023), épreuve identique (même code 7MO ; constat sur les sessions 2019 et 2024 où PC7MO et TPC7MO ont le même contenu page pour page). Les figures 1 à 11, les algorithmes 1 à 3 et le document réponse sont des images sans texte : pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie I — Contexte de l'étude

Partie introductive sans question : présentation du Kairlin® (fibres de lin + matrice PLA 100 % végétale) et objectif du sujet. Aucune question à traiter ici.

## Partie II — Étude des performances thermiques

Cette partie enchaîne une étude analytique du régime permanent (Q1–Q6) et une résolution numérique du régime transitoire (Q7–Q19). **Rappel de cours** : loi de Fourier $\vec{j} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$ ; bilan d'énergie local sans source → équation de la diffusion $\rho c_p\,\partial T/\partial t = \lambda\,\Delta T$, de diffusivité $k_{\text{th}} = \lambda/(\rho c_p)$ (m²/s) ; conditions de Dirichlet (température imposée) ; en régime permanent 1D, le profil est linéaire ; résistance thermique $R_{\text{th}} = \Delta T/\Phi = L/(\lambda S)$, et résistance surfacique $r_{\text{th}} = S R_{\text{th}} = L/\lambda$. Pour la partie numérique : discrétisation $\Delta x = L/N_X$, $x_i = i\Delta x$ ; Taylor-Young ; schéma explicite $T^{n+1} = F(T^n)$ ; en numpy, `np.linspace(0, L, N_X+1)`, `np.full`, `np.zeros`.

### Q1
> [!INDICATION]
> Quelles symétries ou invariances la géométrie de la paroi suggère-t-elle ? Quelles grandeurs seront uniformes dans un plan parallèle à la paroi ?

> [!INDICATION]
> Penser « plaque infinie » : quelles directions de l'espace disparaissent du problème ? Quelles hypothèses sur le matériau rendent la conductivité uniforme ?

#### Solution
La modélisation unidimensionnelle selon $x$ repose sur les hypothèses suivantes :

- la paroi a une grande extension latérale devant son épaisseur $L$ (plaque « infinie ») : par invariance par translation selon $y$ et $z$, la température est uniforme dans tout plan parallèle à la paroi, donc $T = T(t,x)$ ;
- le matériau est homogène et isotrope, de conductivité $\lambda_{\text{iso}}$ uniforme ;
- le transfert se fait uniquement par conduction selon $x$ (pas d'effet de bord, pas de source interne).

### Q2
> [!INDICATION]
> Écrire l'équation de la diffusion thermique 3D sans source (loi de Fourier + bilan d'énergie local), puis la simplifier avec l'hypothèse 1D de Q1.

#### Solution
Équation de la diffusion thermique sans source interne (forme 3D) :

$$\rho\, c_p\, \frac{\partial T}{\partial t} = \lambda_{\text{iso}}\, \Delta T$$

Simplifiée en 1D selon $x$ :

$$\boxed{\rho\, c_p\, \frac{\partial T}{\partial t} = \lambda_{\text{iso}}\, \frac{\partial^2 T}{\partial x^2}}$$

### Q3
> [!INDICATION]
> Relire l'énoncé : quelles températures sont imposées en $x=0$ et $x=L$ pour $t>0$ ? Quelle est la température initiale du matériau ?

#### Solution
Conditions aux limites (Dirichlet), pour $t > 0$ :

$$T(t, x=0) = T_{\text{int}} = 20\ ^\circ\text{C}$$

$$T(t, x=L) = T_{\text{ext}} = 5\ ^\circ\text{C}$$

Conditions initiales, à $t = 0$ :

$$T(0, x>0) = T_{\text{ext}} = 5\ ^\circ\text{C}$$

$$T(0, x=0) = T_{\text{int}} = 20\ ^\circ\text{C}$$

### Q4
> [!INDICATION]
> En régime permanent, que devient l'équation de Q2 ? Résoudre l'équation différentielle obtenue avec les deux conditions aux limites.

#### Solution
En régime permanent, $\partial T/\partial t = 0$, donc $\mathrm{d}^2T/\mathrm{d}x^2 = 0$, soit $T(x) = ax + b$. Avec $T(0) = T_{\text{int}}$ et $T(L) = T_{\text{ext}}$ :

$$\boxed{T(x) = T_{\text{int}} + \left(T_{\text{ext}} - T_{\text{int}}\right)\frac{x}{L}}$$

Le profil permanent est linéaire.

> [!METHODE]
> En conduction 1D permanente sans source, le profil est toujours linéaire entre les deux températures imposées — un bon réflexe de vérification.

### Q5
> [!INDICATION]
> Analogie électrique : définir la résistance thermique comme le rapport écart de température / flux thermique. Exprimer le flux en permanent avec la loi de Fourier, puis définir la version surfacique.

#### Solution
La **résistance thermique** est définie par :

$$R_{\text{th}} = \frac{\Delta T}{\Phi}$$

En régime permanent, la loi de Fourier $\Phi = \lambda_{\text{iso}} S\,\Delta T/L$ donne $R_{\text{th}} = L/(\lambda_{\text{iso}} S)$. La **résistance thermique surfacique** $r_{\text{th}} = S R_{\text{th}}$ vaut :

$$\boxed{r_{\text{th}} = \frac{L}{\lambda_{\text{iso}}}}$$

en m²·K·W⁻¹.

### Q6
> [!INDICATION]
> Exprimer $L$ à partir de $r_{\text{th}}$ et $\lambda_{\text{iso}}$ (résultat de Q5), puis application numérique.

#### Solution
$$\boxed{L = r_{\text{th}}\,\lambda_{\text{iso}} = 3{,}15 \times 0{,}037 = 0{,}11655\ \text{m} \approx 0{,}117\ \text{m} \approx 11{,}7\ \text{cm}}$$

> [!PIEGE]
> Ne pas inverser la relation : c'est $r_{\text{th}} = L/\lambda$, donc $L = r_{\text{th}}\,\lambda$ (et non $r_{\text{th}}/\lambda$).

### Q7
> [!INDICATION]
> Réécrire l'équation de Q2 sous la forme $\partial T/\partial t = k_{\text{th}}\,\partial^2T/\partial x^2$ et identifier $k_{\text{th}}$.

#### Solution
$$\boxed{k_{\text{th}} = \frac{\lambda_{\text{iso}}}{\rho\, c_p}}$$

en m²·s⁻¹.

### Q8
> [!INDICATION]
> $N_X+1$ points sur $[0,L]$ : combien d'intervalles entre deux points consécutifs ? Quelle abscisse pour le point d'indice $i$ ?

#### Solution
Les $N_X+1$ points définissent $N_X$ intervalles :

$$\Delta x = \frac{L}{N_X}$$

$$x_i = i\,\Delta x$$

pour $i \in \{0,\dots,N_X\}$.

### Q9
> [!INDICATION]
> Appliquer la formule de Taylor-Young (1) : une fois au premier ordre en $t$ pour a ; deux fois au second ordre en $x$ (points $x-\Delta x$ et $x+\Delta x$) pour b et c.

#### Solution
a. au premier ordre par rapport à $t$ :

$$T(t+\Delta t, x) = T(t,x) + \Delta t\,\frac{\partial T}{\partial t}(t,x) + o(\Delta t)$$

b. au second ordre par rapport à $x$ :

$$T(t, x-\Delta x) = T(t,x) - \Delta x\,\frac{\partial T}{\partial x}(t,x) + \frac{\Delta x^2}{2}\,\frac{\partial^2 T}{\partial x^2}(t,x) + o(\Delta x^2)$$

c. au second ordre par rapport à $x$ :

$$T(t, x+\Delta x) = T(t,x) + \Delta x\,\frac{\partial T}{\partial x}(t,x) + \frac{\Delta x^2}{2}\,\frac{\partial^2 T}{\partial x^2}(t,x) + o(\Delta x^2)$$

### Q10
> [!INDICATION]
> Sommer les deux développements en $x$ (b + c) : quel terme s'élimine ? Isoler la dérivée seconde.

#### Solution
En sommant b et c, les termes en dérivée première s'éliminent :

$$\boxed{\frac{\partial^2 T}{\partial x^2}(t,x) \approx \frac{T(t,x-\Delta x) + T(t,x+\Delta x) - 2T(t,x)}{\Delta x^2}}$$

### Q11
> [!INDICATION]
> Traduire Q9a et Q10 avec les notations $T_i^n = T(t_n, x_i)$ : une relation pour la dérivée temporelle, une pour la dérivée spatiale seconde.

#### Solution
a. D'après Q9a :

$$\frac{\partial T}{\partial t}(t_n, x_i) \approx \frac{T_i^{n+1} - T_i^{n}}{\Delta t}$$

b. D'après Q10 :

$$\frac{\partial^2 T}{\partial x^2}(t_n, x_i) \approx \frac{T_{i+1}^{n} + T_{i-1}^{n} - 2T_i^{n}}{\Delta x^2}$$

### Q12
> [!INDICATION]
> L'équation de Q2 s'écrit $\partial T/\partial t = k_{\text{th}}\,\partial^2T/\partial x^2$ (Q7). Injecter les deux relations de Q11 et isoler $T_i^{n+1}$.

#### Solution
$$\boxed{T_i^{n+1} = T_i^{n} + \Delta t\, k_{\text{th}}\, \frac{T_{i+1}^{n} + T_{i-1}^{n} - 2T_i^{n}}{\Delta x^2}}$$

C'est un **schéma explicite** : $T^{n+1}$ se calcule uniquement à partir des valeurs au pas $n$.

> [!METHODE]
> Schéma explicite = la valeur au pas $n+1$ ne dépend que du pas $n$ (contrairement à un schéma implicite) : ici, la dérivée temporelle est approchée par une différence avant.

### Q13
> [!INDICATION]
> Une seule ligne Python : définir $k_{\text{th}}$ à partir de $\lambda_{\text{iso}}$, $\rho$ et $c_p$ (Q7).

#### Solution
```python
k_th = lambda_iso / (rho * cp)    # Instruction 1
```

### Q14
> [!INDICATION]
> L'équation (2) fait intervenir quels indices $i-1$, $i$, $i+1$ ? Pour quelles valeurs de $i$ ces trois points existent-ils dans le tableau ?

#### Solution
**Non.** L'équation (2) fait intervenir $T_{i-1}^n$ et $T_{i+1}^n$ : elle n'est valable que pour les points intérieurs $i \in \{1,\dots,N_X-1\}$. En $i=0$ et $i=N_X$, la température est imposée par les conditions aux limites (Q3).

> [!PIEGE]
> Appliquer (2) en $i=0$ ou $i=N_X$ ferait sortir des indices du tableau (`T[-1]`, `T[N_X+1]`) : toujours traiter les bords à part.

### Q15
> [!INDICATION]
> Pas spatial : $N_X$ intervalles dans $[0,L]$. Pas temporel : $N_t$ intervalles dans $[0, t_{\max}]$. Deux divisions.

#### Solution
```python
dx = L / N_X        # Instruction 2.1
dt = t_max / N_t    # Instruction 2.2
```

### Q16
> [!INDICATION]
> Relire Q3 : deux conditions initiales et deux conditions aux limites. Les traduire sur le tableau `T` (ou `T_new`) : initialisation à $T_{\text{ext}}$, puis bord $x=0$ à $T_{\text{int}}$, et à chaque pas de temps bords $x=0$ et $x=L$ imposés.

#### Solution
```python
T = np.full(N_X + 1, T_ext)   # Instruction 3.1 : CI, T(0, x > 0) = T_ext
T[0] = T_int                   # Instruction 3.2 : CI, T(0, 0) = T_int
# puis, à chaque pas de temps :
T_new[0] = T_int               # Instruction 3.3 : CL en x = 0 pour t > 0
T_new[N_X] = T_ext             # Instruction 3.4 : CL en x = L pour t > 0
```

### Q17
> [!INDICATION]
> Boucle sur les points intérieurs uniquement (Q14), corps de boucle = équation (2) (Q12), puis recopie du tableau mis à jour.

#### Solution
```python
for i in range(1, N_X):        # Instruction 4.1 : points intérieurs
    T_new[i] = T[i] + dt * k_th * (T[i+1] + T[i-1] - 2*T[i]) / dx**2   # Instruction 4.2
T = T_new                      # Instruction 4.3 : mise à jour
```

### Q18
> [!INDICATION]
> À $t=0$, le profil est la condition initiale (plat à $T_{\text{ext}}$). À $t$ grand, le profil tend vers la droite du régime permanent (Q4). Classer les courbes du plus « plat » au plus « linéaire ».

#### Solution
Association : la courbe plate à $T_{\text{ext}}$ (avec le point à $T_{\text{int}}$ en $x=0$) correspond à $t = 0$ s ; les deux courbes intermédiaires, de plus en plus proches de la droite, correspondent à $t = 6\,000$ s puis $t = 12\,000$ s ; la droite correspond à $t = 18\,000$ s. (Figure 4 en image : l'ordre se déduit de la physique, limite signalée dans la revue.)

### Q19
> [!INDICATION]
> Rappel : le régime permanent 1D sans source a un profil linéaire. La dernière courbe de la figure 4 est-elle une droite ? Que vaut alors $\partial T/\partial t$ ?

#### Solution
**Oui.** À $t = 18\,000$ s, le profil est la droite du permanent : $\partial^2 T/\partial x^2 = 0$, donc d'après l'équation de diffusion $\partial T/\partial t = 0$ — le régime permanent est atteint.

#### Compléments de cours — Partie II (conduction 1D et schéma explicite)

**Loi de Fourier et équation de la chaleur.** Flux conductif $\vec{j} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$ ; bilan d'énergie sur un volume élémentaire sans source : $\rho c_p\,\partial T/\partial t = \lambda\,\Delta T$. En 1D : $\rho c_p\,\partial T/\partial t = \lambda\,\partial^2 T/\partial x^2$, soit $\partial T/\partial t = k_{\text{th}}\,\partial^2 T/\partial x^2$ avec $k_{\text{th}} = \lambda/(\rho c_p)$ (Q7). **Régime permanent** : $\Delta T = 0$ → profil linéaire en 1D (Q4). **Résistance thermique** : $R_{\text{th}} = \Delta T/\Phi = L/(\lambda S)$ ; version surfacique $r_{\text{th}} = L/\lambda$ (Q5–Q6 : $L \approx 0{,}117$ m pour $r_{\text{th}} = 3{,}15\ \text{m}^2\cdot\text{K}\cdot\text{W}^{-1}$).

**Discrétisation et Taylor-Young.** $\Delta x = L/N_X$, $x_i = i\Delta x$ (Q8) ; développements (Q9) : dérivée temporelle par différence avant (erreur en $O(\Delta t)$), dérivée seconde spatiale par différence centrée (erreur en $O(\Delta x^2)$), obtenue en sommant les développements en $x\pm\Delta x$ (Q10). Le schéma (2) (Q12) est **explicite** ; il est stable sous condition CFL $\Delta t \le \Delta x^2/(2k_{\text{th}})$ (non demandée ici). **Bords** : l'équation (2) n'est valable qu'aux points intérieurs (Q14) ; les températures aux bords sont imposées à chaque pas (Q16–Q17). En numpy : `np.linspace(0, L, N_X+1)`, `np.full(N_X+1, T_ext)`, boucle `for i in range(1, N_X)`.

**Lecture de profils transitoires (Q18–Q19).** Le profil évolue de la condition initiale (plate) vers la droite du permanent ; quand le profil est linéaire, $\partial^2T/\partial x^2 = 0$ donc $\partial T/\partial t = 0$ : permanent atteint.

## Partie III — Études des performances acoustiques

Cette partie établit d'abord les équations de l'acoustique linéaire (Q20–Q25), puis le problème de réflexion/transmission sur la paroi mince (Q26–Q28), enfin le traitement Python des mesures (Q29–Q31). **Rappel de cours** : petites perturbations $\rho = \rho_0 + \rho_1$, $p = p_0 + p_1$, $\vec{v} = \vec{v}_1$ ; conservation de la masse linéarisée, équation d'Euler linéarisée, loi isentropique $\rho_1 = \rho_0\chi_S p_1$ → équation de d'Alembert, célérité $c = 1/\sqrt{\rho_0\chi_S}$ ; onde plane progressive : $p_1 = +Zv_1$ (directe) ou $-Zv_1$ (rétrograde), impédance $Z = \rho_0 c$ ; intensité moyenne d'une progressive : $\langle I\rangle = \langle p v\rangle = p_{\text{amp}}^2/(2Z)$.

### Q20
> [!INDICATION]
> Faire un bilan de conservation de la masse sur une tranche $[x, x+\mathrm{d}x]$ du fluide, en 1D. Linéariser : quels termes sont des produits de petites perturbations ?

#### Solution
Bilan de masse sur la tranche : $\frac{\partial \rho}{\partial t} + \frac{\partial (\rho v_1)}{\partial x} = 0$. Linéarisé ($\rho = \rho_0 + \rho_1$, $v_1$ petit) :

$$\boxed{\frac{\partial \rho}{\partial t} + \rho_0\,\frac{\partial v_1}{\partial x} = 0}$$

### Q21
> [!INDICATION]
> Écrire l'équation d'Euler $\rho\,\mathrm{d}\vec{v}/\mathrm{d}t = -\overrightarrow{\mathrm{grad}}\,p$ en 1D, puis linéariser (le terme convectif est du second ordre).

#### Solution
Équation d'Euler linéarisée, en 1D selon $x$ :

$$\boxed{\rho_0\,\frac{\partial v_1}{\partial t} = -\frac{\partial p}{\partial x}}$$

(il reste $-\partial p_1/\partial x$, le gradient de $p_0$ étant nul à l'équilibre).

### Q22
> [!INDICATION]
> Partir de la définition de $\chi_S$ et linéariser la relation $p = p(\rho, S)$ autour de l'état d'équilibre.

#### Solution
Avec $\chi_S = \frac{1}{\rho}\left(\frac{\partial \rho}{\partial p}\right)_S$, linéarisée en $p = p_0 + p_1$, $\rho = \rho_0 + \rho_1$ :

$$\boxed{\rho_1 = \rho_0\, \chi_S\, p_1}$$

### Q23
> [!INDICATION]
> Dériver Q20 par rapport à $t$, Q21 par rapport à $x$ : éliminer $v_1$. Utiliser Q22 pour relier $\partial \rho_1/\partial t$ à $\partial p_1/\partial t$. Identifier $c$.

#### Solution
On obtient :

$$\frac{\partial^2 p_1}{\partial x^2} = \rho_0\, \chi_S\, \frac{\partial^2 p_1}{\partial t^2}$$

soit l'équation (3) :

$$\boxed{\frac{\partial^2 p_1}{\partial x^2} - \frac{1}{c^2}\,\frac{\partial^2 p_1}{\partial t^2} = 0}$$

$$\boxed{c = \frac{1}{\sqrt{\rho_0\,\chi_S}}}$$

### Q24
> [!INDICATION]
> Analyse dimensionnelle : exprimer $[\rho_0 c]$ et $[p/v]$ en unités SI de base et comparer.

#### Solution
- $[\rho_0 c] = \text{kg}\cdot\text{m}^{-3} \times \text{m}\cdot\text{s}^{-1} = \text{kg}\cdot\text{m}^{-2}\cdot\text{s}^{-1}$ ;
- $[p/v] = \text{Pa}/(\text{m}\cdot\text{s}^{-1}) = \text{kg}\cdot\text{m}^{-1}\cdot\text{s}^{-2}/(\text{m}\cdot\text{s}^{-1}) = \text{kg}\cdot\text{m}^{-2}\cdot\text{s}^{-1}$.

Les unités coïncident : $\rho_0 c$ est homogène à un rapport pression/vitesse.

### Q25
> [!INDICATION]
> $p = f(t-x/c) + g(t+x/c)$ est solution de (3). Utiliser (4)-(5) : $p_1 = +Zv_1$ pour l'onde directe, $-Zv_1$ pour la rétrograde. En déduire $v_1(x,t)$.

#### Solution
$$\boxed{v_1(x,t) = \frac{1}{\rho_0 c}\left[f\!\left(t - \frac{x}{c}\right) - g\!\left(t + \frac{x}{c}\right)\right]}$$

### Q26
> [!INDICATION]
> Trois ondes : incidente ($\omega t - kx$, milieu 1), réfléchie ($\omega t + kx$, milieu 1), transmise ($\omega t - kx$, milieu 2). Écrire chaque pression, puis chaque vitesse avec le signe $\pm Z$ selon le sens de propagation.

#### Solution
Pressions :

$$p_i(x,t) = p_i \cos(\omega t - kx)$$

$$p_r(x,t) = p_r \cos(\omega t + kx)$$

$$p_t(x,t) = p_t \cos(\omega t - kx)$$

Vitesses associées ($Z = \rho_0 c$ identique dans les deux milieux) :

$$v_i = \frac{p_i}{Z}$$

$$v_r = -\frac{p_r}{Z}$$

$$v_t = \frac{p_t}{Z}$$

### Q27
> [!INDICATION]
> a. En $x=0$, la vitesse particulaire est continue (la plaque est entraînée par le fluide) : écrire cette égalité avec les amplitudes. b. Appliquer le PFD à un élément $\mathrm{d}S$ de la plaque de masse $\mu\,\mathrm{d}S$ : $\mu\,\partial v/\partial t = p(0^-) - p(0^+)$. c. Passer en amplitudes complexes ($\partial/\partial t \to i\omega$) et résoudre le système de deux équations à deux inconnues $p_r$, $p_t$.

#### Solution
a. Continuité de la vitesse en $x=0$ :

$$p_i - p_r = p_t$$

b. PFD sur la plaque :

$$\mu\,\frac{\partial v}{\partial t}\bigg|_{x=0} = p(0^-,t) - p(0^+,t)$$

En amplitudes complexes, avec $v_t = p_t/Z$ :

$$i\mu\omega\,\frac{p_t}{Z} = p_i + p_r - p_t$$

c. Résolution :

$$\boxed{r = \frac{p_r}{p_i} = \frac{i\mu\omega}{2Z + i\mu\omega}}$$

$$\boxed{t = \frac{p_t}{p_i} = \frac{2Z}{2Z + i\mu\omega}}$$

> [!PIEGE]
> Le signe de $v_r$ est négatif (onde rétrograde, $p_1 = -Zv_1$) : c'est lui qui fait apparaître le $-p_r$ dans la continuité de la vitesse.

### Q28
> [!INDICATION]
> Pour une onde progressive, $\langle I\rangle = \langle pv\rangle = p_{\text{amp}}^2/(2Z)$. Les deux milieux étant identiques, $\mathcal{T}_{\text{en}} = \langle I_t\rangle/\langle I_i\rangle = |t|^2$. Passer en dB avec $10\log_{10}$.

#### Solution
$$\mathcal{T}_{\text{en}} = \frac{\langle I_t\rangle}{\langle I_i\rangle} = |t|^2 = \frac{4Z^2}{4Z^2 + \mu^2\omega^2}$$

$$\boxed{\mathcal{T}_{\text{en,dB}} = 10\log_{10}\!\left(\frac{4Z^2}{4Z^2 + \mu^2\omega^2}\right)}$$

(valeur négative : la paroi atténue ; $R_w = -\mathcal{T}_{\text{en,dB}}$).

> [!METHODE]
> Transmission en énergie entre deux milieux identiques : c'est $|t|^2$, pas $t$ (qui est un coefficient en amplitude de pression). Aux basses fréquences ($\mu\omega \ll Z$), $\mathcal{T}_{\text{en}} \to 1$ : la paroi mince devient transparente.

### Q29
> [!INDICATION]
> Instruction 1.1 : initialiser trois listes vides. Instruction 1.2 : ouvrir le fichier, boucler sur les lignes, `split()` chaque ligne et convertir en `float`. Instruction 1.3 : convertir les listes en tableaux numpy avec `np.array`.

#### Solution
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
> [!INDICATION]
> Appliquer l'équation (8) avec `np.log10` (vectoriel) : $R_w = 10\log_{10}(I_{\text{émetteur}}/I_{\text{récepteur}})$.

#### Solution
```python
Gain_dB = 10 * np.log10(I_emetteur / I_recepteur)    # Instruction 2
```

### Q31
> [!INDICATION]
> Cinq appels matplotlib : tracer (`plt.plot`), légende (`plt.legend`), titres des axes (`plt.xlabel`, `plt.ylabel`), titre du graphique (`plt.title`), affichage (`plt.show`).

#### Solution
```python
plt.plot(frequence, Gain_dB)                          # Instruction 3.1
plt.legend(['Gain_dB'])                               # Instruction 3.2
plt.xlabel('Fréquence (Hz)')                          # Instruction 3.3
plt.ylabel('Gain (dB)')                               # Instruction 3.4
plt.title('Amortissement acoustique du Kairlin')     # Instruction 3.5
plt.show()
```

#### Compléments de cours — Partie III (ondes acoustiques et réflexion/transmission)

**Acoustique linéaire (Q20–Q25).** Pour de petites perturbations autour de l'équilibre ($\rho_0$, $p_0$) : conservation de la masse $\partial\rho/\partial t + \rho_0\,\partial v_1/\partial x = 0$ (Q20) ; équation d'Euler linéarisée $\rho_0\,\partial v_1/\partial t = -\partial p_1/\partial x$ (Q21) ; loi isentropique $\rho_1 = \rho_0\chi_S p_1$ (Q22). La combinaison donne l'**équation de d'Alembert** $\partial^2 p_1/\partial x^2 - (1/c^2)\partial^2 p_1/\partial t^2 = 0$ avec $c = 1/\sqrt{\rho_0\chi_S}$ (Q23). **Impédance** $Z = \rho_0 c$ (unité kg·m⁻²·s⁻¹, Q24) : pour une onde plane progressive, $p_1 = +Zv_1$ (directe) et $p_1 = -Zv_1$ (rétrograde), d'où le champ de vitesse général (Q25).

**Paroi mince de masse surfacique $\mu$ (Q26–Q28).** En $x=0$ : continuité de la vitesse particulaire et PFD sur la plaque $\mu\,\partial v/\partial t = p(0^-)-p(0^+)$ (Q27). En amplitudes complexes, la résolution donne $r = i\mu\omega/(2Z+i\mu\omega)$ et $t = 2Z/(2Z+i\mu\omega)$ : la paroi se comporte comme une **masse** (inductance acoustique), d'autant plus réfléchissante que $\mu\omega$ est grand. Transmission en énergie $\mathcal{T}_{\text{en}} = |t|^2 = 4Z^2/(4Z^2+\mu^2\omega^2)$ (Q28), en dB $10\log_{10}\mathcal{T}_{\text{en}}$.

**Traitement de données (Q29–Q31).** Lecture d'un fichier texte ligne à ligne (`open`, boucle, `ligne.split()`, `float`), conversion en tableaux (`np.array`), calcul vectoriel (`np.log10`), tracé (`plt.plot`) avec légende et titres, puis `plt.show()`.

## Partie IV — Étude de la fabrication du Kairlin®

Cette partie combine traitement d'image (Q32–Q36) et chimie (Q38–Q45). **Rappel de cours** : seuillage d'une image en niveaux de gris (fonction `Seuil` : 255 si la nuance dépasse le seuil, 0 sinon), moyenne des intensités, pourcentage ; complexité d'un balayage de $N_{\text{pixel}}$ pixels. Chimie : estérification de Steglich — le DCC active l'acide carboxylique (O-acylisouée, puis DCU), la DMAP (nucléophile) transfère le groupe acyle ; un **catalyseur** est consommé puis régénéré, absent du bilan. Cinétique d'ordre 2 : $v = k[L]^2$, $[L](t) = [L]_0/(1+k[L]_0 t)$. Tableau d'avancement, rendement $\eta = n_{\text{obtenu}}/n_{\text{th}}$. Énergie grise volumique : énergie de production rapportée au volume produit ; pour un composite, moyenne pondérée par les fractions volumiques.

### Q32
> [!INDICATION]
> Sur les deux courbes de transmittance (figure 9), retenir la longueur d'onde qui maximise l'écart entre les deux matériaux (contraste maximal au seuillage). Quel élément est le plus sombre : celui de transmittance la plus faible ou la plus forte ?

#### Solution
On retient la longueur d'onde $\lambda$ qui maximise $\left|T_{\text{PLA}}(\lambda) - T_{\text{lin}}(\lambda)\right|$. **L'élément le plus sombre est celui de transmittance la plus faible** à cette longueur d'onde : la fibre de lin, milieu hétérogène diffusant (le PLA étant transparent dans le visible). (Figure 9 en image : critère déductible du texte, valeur exacte de $\lambda$ lisible sur la figure uniquement — limite signalée dans la revue.)

### Q33
> [!INDICATION]
> Écrire une fonction `Seuil(X)` à deux valeurs de retour : 255 si `X > Vseuil`, 0 sinon (test `if` / `else`).

#### Solution
```python
def Seuil(X):                 # Instruction 3.1
    if X > Vseuil:            # Instruction 3.2
        return 255            # pixel blanc
    else:
        return 0              # Instruction 3.3 : pixel noir
```

### Q34
> [!INDICATION]
> Lire l'image en un tableau de nuances de gris, créer un tableau de sortie de même taille, puis appliquer `Seuil` à chaque pixel par une double boucle sur les lignes et les colonnes.

#### Solution
```python
Image = plt.imread('kairlin.png')                 # Instruction 3.4
Image_seuil = np.zeros(Image.shape)               # Instruction 3.5
for i in range(Image.shape[0]):                   # Instruction 3.6
    for j in range(Image.shape[1]):
        Image_seuil[i, j] = Seuil(Image[i, j])
```

### Q35
> [!INDICATION]
> Moyenne des intensités : somme (`np.sum`) divisée par le nombre de pixels `N_pixel`. Pourcentage : rapporte à 255 (blanc = 100 %).

#### Solution
```python
Somme = np.sum(Image_seuil)                       # Instruction 3.7
V_Moyenne = Somme / N_pixel                       # Instruction 3.8
Pourcentage = 100 * V_Moyenne / 255              # Instruction 3.9
```

### Q36
> [!INDICATION]
> Compter les opérations entre les deux repères : combien de fois `Seuil` est-elle appelée ? Quel est le coût d'un appel ?

#### Solution
Entre les deux repères, chaque pixel est parcouru une seule fois et `Seuil` s'exécute en temps constant : la complexité temporelle asymptotique est

$$\boxed{\Theta(N_{\text{pixel}})}$$

linéaire en le nombre de pixels ($N_{\text{pixel}} = N_{\text{lignes}} \times N_{\text{colonnes}}$).

### Q37
> [!INDICATION]
> Le pourcentage de fibres (58,31 %) est une fraction de surface, assimilée à une fraction volumique (matériau homogène). Pour 1 m³ : $m = \rho V$ avec $V_{\text{fibres}} = 0{,}5831$ m³ et $V_{\text{PLA}} = 0{,}4169$ m³ ; convertir g/cm³ en kg/m³ (× 1000).

#### Solution
$$\boxed{m_{\text{fibres}} = 0{,}5831 \times 1400 \approx 816\ \text{kg}}$$

$$\boxed{m_{\text{PLA}} = 0{,}4169 \times 1250 \approx 521\ \text{kg}}$$

par mètre cube de composite.

### Q38
> [!INDICATION]
> Définition d'un catalyseur : espèce qui accélère la réaction sans apparaître dans l'équation bilan. Où la DMAP intervient-elle dans le mécanisme, et où réapparaît-elle ?

#### Solution
La DMAP attaque le carbonyle de l'acide activé et forme un intermédiaire acyl-DMAP, mais elle est **régénérée à la dernière étape** : consommée puis restituée, elle n'apparaît pas dans le bilan global. C'est un **catalyseur**.

### Q39
> [!INDICATION]
> Flèches de mouvement des doublets : attaque nucléophile de la DMAP sur le carbonyle, reformation de C=O avec départ du groupe partant (DCU), attaque de l'alcool sur l'acyl-DMAP, reformation de C=O avec départ de la DMAP.

#### Solution
Flèches à tracer sur le DR (estérification de Steglich) :

- paire libre de N(DMAP) → carbone du carbonyle de l'acide activé ; électrons $\pi$ de C=O → O ;
- paire de O⁻ → reformation de C=O, départ de la DCU (intermédiaire acyl-DMAP) ;
- doublet de l'OH de l'alcool → carbone du carbonyle de l'acyl-DMAP ; électrons $\pi$ de C=O → O (intermédiaire tétraédrique) ;
- paire de O⁻ → reformation de C=O, départ de la DMAP (régénérée) : liaison ester formée.

(DR en image : description textuelle, limite signalée dans la revue.)

### Q40
> [!INDICATION]
> Écrire la polycondensation : $N$ monomères d'acide lactique → 1 macromolécule à $N$ motifs + eau. Tableau d'avancement avec $\xi_{\max} = n_0/N$. Quantité initiale $n_0 = \rho_A V/M_A$. Rendement = masse obtenue / masse théorique. Durée 42 h : rapide ou lent ?

#### Solution
Équation :

$$N\,\mathrm{C_3H_6O_3 \longrightarrow (C_3H_4O_2)_N + N\,H_2O}$$

Tableau d'avancement :

| | $N\ \mathrm{C_3H_6O_3}$ | $\mathrm{PLA}$ | $N\ \mathrm{H_2O}$ |
|---|---|---|---|
| état initial | $n_0$ | 0 | 0 |
| en cours | $n_0 - N\xi$ | $\xi$ | $N\xi$ |
| état final | $n_0 - N\xi_{\max}$ | $\xi_{\max}$ | $N\xi_{\max}$ |

avec $\xi_{\max} = n_0/N$. Quantité initiale :

$$n_0 = \frac{\rho_A V}{M_A} = \frac{1{,}25 \times 150}{90} \approx 2{,}083\ \text{mol}$$

Masse théorique de PLA ($N=10$, $M_{\text{PLA}} = 700\ \text{g}\cdot\text{mol}^{-1}$) :

$$m_{\text{th}} = \frac{2{,}083}{10} \times 700 \approx 145{,}8\ \text{g}$$

Rendement :

$$\boxed{\eta = \frac{1{,}22}{145{,}8} \approx 8{,}4\times10^{-3} \approx 0{,}84\ \%}$$

Réaction **lente** (42 h à température ambiante).

> [!PIEGE]
> Dans le tableau, c'est $N\xi$ (et non $\xi$) qui disparaît côté monomère : une macromolécule à $N$ motifs consomme $N$ monomères.

### Q41
> [!INDICATION]
> Ordre 2 en acide lactique : $v = k_r [L]^2$ par événement de polymérisation. Chaque PLA formé consomme $N$ monomères : multiplier par $N$ pour la disparition de l'acide lactique.

#### Solution
a. Vitesse volumique de disparition de l'acide lactique :

$$v = -\frac{d[L]}{dt}$$

$$v = N\, k_r\, [L]^2$$

b. Soit :

$$\boxed{\frac{d[L]}{dt} = -N\, k_r\, [L]^2}$$

### Q42
> [!INDICATION]
> Séparer les variables : $\mathrm{d}[L]/[L]^2 = -Nk_r\,\mathrm{d}t$, puis primitiver avec $[L](0) = [L]_0$.

#### Solution
$$\boxed{[L](t) = \frac{[L]_0}{1 + N\, k_r\, [L]_0\, t}}$$

### Q43
> [!INDICATION]
> 95 % transformé → $[L] = 0{,}05[L]_0$. Résoudre pour $t_{95}$. $[L]_0 = n_0/V_{\text{mélange}}$ avec $V_{\text{mélange}} = 250$ mL. Attention aux unités de $k_r$ (cm³·mol⁻¹·s⁻¹) : prendre $[L]_0$ en mol/cm³.

#### Solution
$$t_{95} = \frac{19}{N\, k_r\, [L]_0}$$

$$[L]_0 = \frac{2{,}083}{0{,}250} = 8{,}33\ \text{mol}\cdot\text{L}^{-1} = 8{,}33\times10^{-3}\ \text{mol}\cdot\text{cm}^{-3}$$

$$\boxed{t_{95} = \frac{19}{10 \times 1{,}25\times10^{-3} \times 8{,}33\times10^{-3}} \approx 1{,}82\times10^{5}\ \text{s} \approx 50{,}7\ \text{h}}$$

**Accord** : oui, même ordre de grandeur que les 42 h du protocole (à 42 h, ~94 % transformé).

> [!PIEGE]
> $k_r$ est donnée en mol⁻¹·s⁻¹·**cm³** : il faut $[L]_0$ en mol/**cm³** (8,33×10⁻³ et non 8,33), sinon on se trompe d'un facteur 1000.

### Q44
> [!INDICATION]
> Énergie de l'agitateur : $E = P \times$ durée (en Wh = W × h). Volume de PLA produit : $V = m/\rho$. Énergie volumique grise = $E/V$.

#### Solution
$$E = 40 \times 42 = 1680\ \text{Wh}$$

$$V_{\text{PLA}} = \frac{1{,}22}{1{,}25} = 0{,}976\ \text{cm}^3 = 9{,}76\times10^{-7}\ \text{m}^3$$

$$\boxed{E_{g,\text{PLA}} = \frac{1680}{9{,}76\times10^{-7}} \approx 1{,}72\times10^{9}\ \text{Wh}\cdot\text{m}^{-3}}$$

### Q45
> [!INDICATION]
> Énergie grise volumique du composite = moyenne des énergies grises volumiques pondérée par les fractions volumiques de Q37. Convertir $E_{g,\text{lin}}$ en Wh/m³ (40 kWh = 4×10⁴ Wh).

#### Solution
$$E_{g,\text{Kairlin}} = 0{,}5831\, E_{g,\text{lin}} + 0{,}4169\, E_{g,\text{PLA}}$$

$$\boxed{E_{g,\text{Kairlin}} \approx 0{,}5831 \times 4{,}0\times10^{4} + 0{,}4169 \times 1{,}72\times10^{9} \approx 7{,}2\times10^{8}\ \text{Wh}\cdot\text{m}^{-3}}$$

(soit ~$7{,}2\times10^{5}\ \text{kWh}\cdot\text{m}^{-3}$, dominée par le PLA).

#### Compléments de cours — Partie IV (traitement d'image, chimie, énergie grise)

**Traitement d'image (Q32–Q36).** Seuillage binaire : `Seuil(X)` renvoie 255 (blanc) si `X > Vseuil`, 0 (noir) sinon (Q33) ; application pixel à pixel par double boucle (Q34) ; moyenne des intensités `np.sum/N_pixel`, pourcentage `100*V_Moyenne/255` (Q35) ; complexité du balayage : $\Theta(N_{\text{pixel}})$ (Q36). Le choix de la longueur d'onde (Q32) maximise le contraste de transmittance entre fibre et matrice.

**Chimie organique et cinétique (Q38–Q43).** Estérification de Steglich : DCC + acide → O-acylisouée (puis DCU) ; la DMAP, nucléophile, forme l'acyl-DMAP et est **régénérée** en fin de cycle : c'est un catalyseur (Q38–Q39). Polycondensation : $N$ monomères → 1 PLA + eau ; rendement $\eta = m_{\text{obtenue}}/m_{\text{th}}$ (Q40 : $n_0 = 2{,}083$ mol, $m_{\text{th}} = 145{,}8$ g, $\eta \approx 0{,}84\ \%$, réaction lente). Cinétique d'ordre 2 avec $N$ monomères par chaîne : $\mathrm{d}[L]/\mathrm{d}t = -Nk_r[L]^2$ (Q41), $[L] = [L]_0/(1+Nk_r[L]_0t)$ (Q42), $t_{95} = 19/(Nk_r[L]_0) \approx 1{,}8\times10^5$ s $\approx 51$ h (Q43, unités cm³ pour $k_r$).

**Énergie grise (Q44–Q45).** $E_{g,\text{PLA}} = P\Delta t/V_{\text{produit}}$ (Q44 : 1680 Wh pour 0,976 cm³ → $1{,}72\times10^9$ Wh/m³). Composite : moyenne pondérée par les fractions volumiques (Q45 : $E_{g,\text{Kairlin}} \approx 7{,}2\times10^8$ Wh/m³, dominée par le PLA).

## Bilan

**Méthodes à retenir** :

- **Conduction 1D (Q1–Q6)** : hypothèses de la plaque infinie → $T(t,x)$ ; équation de la diffusion, diffusivité $k_{\text{th}} = \lambda/(\rho c_p)$ ; CL de Dirichlet + CI ; permanent = profil linéaire ; $r_{\text{th}} = L/\lambda$ → $L \approx 0{,}117$ m.
- **Schéma numérique explicite (Q7–Q19)** : $\Delta x = L/N_X$, Taylor-Young (différence avant en temps, centrée en espace), $T_i^{n+1} = T_i^n + \Delta t\,k_{\text{th}}(T_{i+1}^n+T_{i-1}^n-2T_i^n)/\Delta x^2$ pour $i$ intérieur uniquement, bords imposés à chaque pas ; permanent atteint quand le profil est linéaire (ici à 18 000 s).
- **Acoustique (Q20–Q28)** : équations linéarisées → d'Alembert, $c = 1/\sqrt{\rho_0\chi_S}$, $Z = \rho_0 c$, $p_1 = \pm Zv_1$ ; paroi de masse $\mu$ : continuité de $v$ + PFD → $r = i\mu\omega/(2Z+i\mu\omega)$, $t = 2Z/(2Z+i\mu\omega)$, $\mathcal{T}_{\text{en}} = |t|^2$.
- **Python data (Q29–Q31)** : `open` + boucle + `split` + `np.array`, `np.log10`, `plt.plot`/`legend`/`xlabel`/`ylabel`/`title`/`show`.
- **Traitement d'image (Q32–Q36)** : seuillage, double boucle, $\Theta(N_{\text{pixel}})$, pourcentage de fibres 58,31 % → 816 kg de lin et 521 kg de PLA par m³.
- **Chimie et énergie grise (Q38–Q45)** : catalyseur = régénéré (DMAP) ; polycondensation $N$ monomères → 1 PLA, rendement 0,84 %, réaction lente ; ordre 2 : $[L] = [L]_0/(1+Nk_r[L]_0t)$, $t_{95} \approx 51$ h ; $E_{g,\text{PLA}} \approx 1{,}7\times10^9$ Wh/m³ ; $E_{g,\text{Kairlin}} \approx 7{,}2\times10^8$ Wh/m³.

**Pré-requis à revoir** : loi de Fourier et équation de la chaleur, discrétisation et Taylor-Young (schémas explicite/implicite, stabilité) ; acoustique linéaire (d'Alembert, impédance, réflexion/transmission) ; bases de numpy/matplotlib (tableaux, lecture de fichier, tracé) ; traitement d'image (seuillage, complexité) ; chimie organique (estérification, catalyse) et cinétique formelle (ordre 2, tableau d'avancement, rendement).

**Questions classiques transposables à d'autres sujets** : Q4–Q6 (permanent thermique et résistance surfacique), Q9–Q12 (Taylor-Young et schéma explicite), Q23 (d'Alembert à partir des trois équations linéarisées), Q27–Q28 (réflexion/transmission, $|t|^2$), Q36 (complexité d'un balayage d'image), Q40 (tableau d'avancement d'une polymérisation), Q42–Q43 (loi d'ordre 2 intégrée, durée de transformation à 95 %).

**Limites** : le `sujet.txt` TPC ne contenant que la page de garde, le texte retenu est celui de l'épreuve 7MO 2023 côté PC (épreuve identique) ; les questions appuyées sur des documents images non OCRisés (figures 4, 7, 9, algorithmes 1 à 3, DR du mécanisme de Q39) ont été traitées par la méthode et les réponses déduites du texte ; aucune valeur non fournie par l'énoncé n'a été inventée — la revue détaille ces limites.
