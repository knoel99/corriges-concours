# CCINP PC — Modélisation de systèmes physiques ou chimiques 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f85cadbafe5bc7eed92d214aa8f9d4a107134850#diff-75028f806bea21f31c847f097f8a48235bae213bdc1a82c13841f00028201110) |

## Présentation du sujet

Épreuve spécifique filière PC du concours CCINP, session 2023 (épreuve PC7MO, mutualisée avec E3A-Polytech ; **durée 4 h** ; **calculatrices autorisées** ; programmes en Python, bibliothèques numpy et matplotlib documentées en annexe ; un document réponse à rendre contient le mécanisme réactionnel de Q39). Le sujet porte sur le **Kairlin®**, composite biosourcé de Kaïros (renfort de fibres de lin, matrice d'acide polylactique PLA) destiné d'abord aux voiliers de course, que l'on cherche à utiliser comme **isolant thermique et phonique du bâtiment** ; on veut déterminer l'épaisseur minimale de paroi conforme aux recommandations, puis l'énergie grise volumique du matériau.

**Découpage et notions mobilisées** — trois parties indépendantes, **45 questions**, de poids inégaux (partie II 41 %, partie III 26 %, partie IV 33 %, la partie I étant un contexte sans question) :

- **Partie II — Performances thermiques (Q1–Q19, 41 %)** : conduction thermique 1D (équation de la diffusion, diffusivité, conditions aux limites de Dirichlet, régime permanent, résistance thermique surfacique), puis **résolution numérique** : discrétisation spatiale et temporelle, développements de Taylor-Young, schéma explicite, complétion d'un code Python, lecture de courbes de profils de température ;
- **Partie III — Performances acoustiques (Q20–Q31, 26 %)** : acoustique linéaire (conservation de la masse et de la quantité de mouvement linéarisées, loi isentropique, équation de d'Alembert, impédance $Z = \rho_0 c$), réflexion/transmission sur une paroi mince de masse surfacique $\mu$ (coefficients $r$ et $t$, transmission en énergie en dB), puis **traitement de données Python** (lecture d'un fichier texte, calcul de $R_w$, tracé) ;
- **Partie IV — Fabrication du Kairlin® (Q32–Q45, 33 %)** : **traitement d'image** Python (seuillage, pourcentage de fibres, complexité), puis chimie organique et cinétique : estérification de Steglich (DCC/DMAP, catalyse), polycondensation de l'acide lactique, tableau d'avancement et rendement, cinétique d'ordre 2, énergie grise volumique.

**Difficulté et gestion du temps** : 4 h pour 45 questions, avec trois parties indépendantes — on peut panacher. Les questions très rentables et rapides : Q4–Q6 (permanent, résistance thermique), Q7–Q8, Q13–Q17 (compléter du code), Q20–Q25 (acoustique linéaire, cours classique), Q28, Q33–Q36 (code image), Q41–Q45 (cinétique et bilans chiffrés). Les questions qui demandent plus de soin : Q27 (système à deux équations pour $r$ et $t$), Q40 (tableau d'avancement avec $N$ motifs), Q43 (attention aux unités de $k_r$ en cm³·mol⁻¹·s⁻¹). **Questions à ne pas manquer** : Q2–Q6, Q12, Q23, Q27, Q36, Q37, Q40, Q43–Q45.

## Partie I — Contexte de l'étude

Partie introductive sans question : présentation du Kairlin® (fibres de lin + matrice PLA 100 % végétale) et objectif du sujet. Aucune question à traiter ici.

## Partie II — Étude des performances thermiques

Cette partie enchaîne une étude analytique du régime permanent (Q1–Q6) et une résolution numérique du régime transitoire (Q7–Q19). **Rappel de cours** : loi de Fourier $\vec{j} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$ ; bilan d'énergie local sans source → équation de la diffusion $\rho c_p\,\partial T/\partial t = \lambda\,\Delta T$, de diffusivité $k_{\text{th}} = \lambda/(\rho c_p)$ (m²/s) ; conditions de Dirichlet (température imposée) ; en régime permanent 1D, le profil est linéaire ; résistance thermique $R_{\text{th}} = \Delta T/\Phi = L/(\lambda S)$, et résistance surfacique $r_{\text{th}} = S R_{\text{th}} = L/\lambda$.

Pour la partie numérique : discrétisation $\Delta x = L/N_X$, $x_i = i\Delta x$ ; Taylor-Young ; schéma explicite $T^{n+1} = F(T^n)$ ; en numpy, `np.linspace(0, L, N_X+1)`, `np.full`, `np.zeros`.

### Q1
> [!INDICATION]
> Quelles symétries ou invariances la géométrie de la paroi suggère-t-elle ? Quelles grandeurs seront uniformes dans un plan parallèle à la paroi ?

> [!INDICATION]
> Penser « plaque infinie » : quelles directions de l'espace disparaissent du problème ? Quelles hypothèses sur le matériau rendent la conductivité uniforme ?

#### Solution
La modélisation unidimensionnelle selon $x$ repose sur les hypothèses suivantes :

- la paroi a une grande extension latérale devant son épaisseur $L$ (plaque « infinie »), ce qui permet de négliger les effets de bord ;
- le matériau est homogène et isotrope, de conductivité $\lambda_{\text{iso}}$ uniforme ;
- la température initiale est uniforme pour $0<x\le L$ et chaque face est maintenue à une température uniforme.

En l'absence de source interne, ces données sont invariantes par translation selon $y$ et $z$. On a donc $T = T(t,x)$ et le flux conductif est dirigé selon $x$.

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
> [!INDICATION]
> En régime permanent, que devient l'équation de Q2 ? Résoudre l'équation différentielle obtenue avec les deux conditions aux limites.

#### Solution
En régime permanent, $\partial T/\partial t = 0$, donc $\mathrm{d}^2T/\mathrm{d}x^2 = 0$, soit $T(x) = ax + b$. Avec $T(0) = T_{\text{int}}$ et $T(L) = T_{\text{ext}}$ :

$$\boxed{T(x) = T_{\text{int}} + \left(T_{\text{ext}} - T_{\text{int}}\right)\frac{x}{L}}$$

Le profil permanent est linéaire.

> [!METHODE]
> Dans une paroi plane de section et de conductivité constantes, en conduction 1D permanente sans source, le profil est linéaire entre les deux températures imposées — un bon réflexe de vérification.

### Q5
> [!INDICATION]
> Dans l'analogie électrique, quelles grandeurs jouent les rôles de la tension et de l'intensité ? Utiliser ensuite la loi de Fourier pour passer à la résistance surfacique.

#### Solution
La **résistance thermique** est définie par :

$$R_{\text{th}} = \frac{\Delta T}{\Phi}\quad (\text{K}\cdot\text{W}^{-1})$$

En régime permanent, la loi de Fourier $\Phi = \lambda_{\text{iso}} S\,\Delta T/L$ donne $R_{\text{th}} = L/(\lambda_{\text{iso}} S)$. La **résistance thermique surfacique** $r_{\text{th}} = S R_{\text{th}}$ vaut :

$$\boxed{r_{\text{th}} = \frac{L}{\lambda_{\text{iso}}}\quad (\text{m}^2\cdot\text{K}\cdot\text{W}^{-1})}$$

### Q6
> [!INDICATION]
> Exprimer $L$ à partir de $r_{\text{th}}$ et $\lambda_{\text{iso}}$ (résultat de Q5), puis application numérique.

#### Solution
$$
\begin{aligned}
L &= r_{\text{th}}\,\lambda_{\text{iso}}\\
  &= 3{,}15 \times 0{,}037\ \text{m}\\
  &= 0{,}11655\ \text{m}.
\end{aligned}
$$

$$\boxed{L \approx 11{,}7\ \text{cm}}$$

> [!PIEGE]
> Comme $r_{\text{th}} = L/\lambda$, il faut multiplier la résistance surfacique par $\lambda$ pour retrouver une longueur.

### Q7
> [!INDICATION]
> Réécrire l'équation de Q2 sous la forme $\partial T/\partial t = k_{\text{th}}\,\partial^2T/\partial x^2$ et identifier $k_{\text{th}}$.

#### Solution
$$\boxed{k_{\text{th}} = \frac{\lambda_{\text{iso}}}{\rho\, c_p}\quad (\text{m}^2\cdot\text{s}^{-1})}$$

### Q8
> [!INDICATION]
> $N_X+1$ points sur $[0,L]$ : combien d'intervalles entre deux points consécutifs ? Quelle abscisse pour le point d'indice $i$ ?

#### Solution
Les $N_X+1$ points définissent $N_X$ intervalles :

$$\Delta x = \frac{L}{N_X}$$

$$x_i = i\,\Delta x, \qquad i \in \{0,\dots,N_X\}$$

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
On remplace dans l'équation de diffusion les dérivées par les différences de Q11. On multiplie ensuite par $\Delta t$ et on isole la température au pas suivant.

$$\boxed{T_i^{n+1} = T_i^{n} + \Delta t\, k_{\text{th}}\, \frac{T_{i+1}^{n} + T_{i-1}^{n} - 2T_i^{n}}{\Delta x^2}}$$

C'est un **schéma explicite** : $T^{n+1}$ se calcule uniquement à partir des valeurs au pas $n$.

> [!METHODE]
> Un schéma explicite donne la nouvelle valeur à partir de valeurs déjà connues. Ici, la différence avant en temps permet de la calculer à partir du seul pas $n$.

### Q13
> [!INDICATION]
> Une seule ligne Python : définir $k_{\text{th}}$ à partir de $\lambda_{\text{iso}}$, $\rho$ et $c_p$ (Q7).

#### Solution
```python
K = Lambda / (Rho * Cp)    # Instruction 1
```

### Q14
> [!INDICATION]
> L'équation (2) fait intervenir quels indices $i-1$, $i$, $i+1$ ? Pour quelles valeurs de $i$ ces trois points existent-ils dans le tableau ?

#### Solution
**Non.** L'équation (2) fait intervenir $T_{i-1}^n$ et $T_{i+1}^n$ : elle n'est valable que pour les points intérieurs $i \in \{1,\dots,N_X-1\}$. En $i=0$ et $i=N_X$, la température est imposée par les conditions aux limites (Q3).

> [!PIEGE]
> En Python, `Temp[n, -1]` désigne le dernier point de la ligne. En $i=0$, on utiliserait donc par erreur la température du bord opposé. En $i=N_X$, l'accès à `Temp[n, N_X+1]` provoquerait une erreur d'indice.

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
> Dans `Temp[n, i]`, quel indice fixe-t-on pour l'état initial ? Quelles colonnes faut-il ensuite remplir pour tous les instants ?

#### Solution
```python
Temp[0, 0] = T_int             # Instruction 3.1
for i in range(1, N_X + 1):
    Temp[0, i] = T_ext         # Instruction 3.2

for n in range(1, N_t + 1):
    Temp[n, 0] = T_int         # Instruction 3.3
    Temp[n, N_X] = T_ext       # Instruction 3.4
```

### Q17
> [!INDICATION]
> La première boucle doit permettre de remplir la ligne `n+1` à partir de la ligne `n`. Restreindre la seconde boucle aux points intérieurs (Q14).

#### Solution
```python
for n in range(N_t):                   # Instruction 4.1
    for i in range(1, N_X):            # Instruction 4.2
        Temp[n+1, i] = Temp[n, i] + dt * K / dx**2 * (
            Temp[n, i+1] + Temp[n, i-1] - 2 * Temp[n, i]
        )                              # Instruction 4.3
```

### Q18
> [!INDICATION]
> À $t=0$, le profil est la condition initiale (plat à $T_{\text{ext}}$). À $t$ grand, le profil tend vers la droite du régime permanent (Q4). Classer les courbes du plus « plat » au plus « linéaire ».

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
> [!INDICATION]
> Rappel : le régime permanent 1D sans source a un profil linéaire. La dernière courbe de la figure 4 est-elle une droite ? Que vaut alors $\partial T/\partial t$ ?

#### Solution
**Le régime permanent est presque atteint, mais la courbe 2 reste légèrement incurvée.** Pour $x/L=0{,}4$, le profil permanent de Q4 donne $14\,^\circ\mathrm{C}$.

Avec les valeurs de l'algorithme 1, $\Delta t=200\ \mathrm{s}$. À $18\,000\ \mathrm{s}$, on trouve `Temp[90, 2]` proche de $13{,}66\,^\circ\mathrm{C}$, puis $13{,}67\,^\circ\mathrm{C}$ au pas suivant. La température évolue donc encore.

#### Compléments de cours — Partie II (conduction 1D et schéma explicite)

**Loi de Fourier et équation de la chaleur.** Flux conductif $\vec{j} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$ ; bilan d'énergie sur un volume élémentaire sans source : $\rho c_p\,\partial T/\partial t = \lambda\,\Delta T$. En 1D : $\rho c_p\,\partial T/\partial t = \lambda\,\partial^2 T/\partial x^2$, soit $\partial T/\partial t = k_{\text{th}}\,\partial^2 T/\partial x^2$ avec $k_{\text{th}} = \lambda/(\rho c_p)$ (Q7).

**Régime permanent** : $\partial^2 T/\partial x^2 = 0$ → profil linéaire en 1D (Q4). **Résistance thermique** : $R_{\text{th}} = \Delta T/\Phi = L/(\lambda S)$ ; version surfacique $r_{\text{th}} = L/\lambda$ (Q5–Q6 : $L \approx 0{,}117$ m pour $r_{\text{th}} = 3{,}15\ \text{m}^2\cdot\text{K}\cdot\text{W}^{-1}$).

**Discrétisation et Taylor-Young.** Avec $\Delta x = L/N_X$ et $x_i = i\Delta x$ (Q8), on utilise une différence avant en temps et une différence centrée en espace (Q9–Q11). Pour une température suffisamment régulière, les erreurs sont respectivement en $O(\Delta t)$ et $O(\Delta x^2)$. Pour le vérifier, il faut pousser les développements jusqu'à l'ordre deux en temps et quatre en espace, les termes impairs en espace s'annulant dans la somme.

**Stabilité du schéma explicite.** Si $a=k_{\text{th}}\Delta t/\Delta x^2\leqslant 1/2$, les trois coefficients $a,1-2a,a$ de Q12 sont positifs ou nuls et leur somme vaut 1. La nouvelle température est alors une moyenne pondérée des trois anciennes. De même, une erreur sur ces valeurs ne peut croître en valeur absolue au-delà de la plus grande erreur au pas précédent.

**Bords.** L'équation (2) n'est valable qu'aux points intérieurs (Q14). On impose les températures aux deux extrémités de chaque ligne de `Temp`, puis on parcourt les points intérieurs avec `for i in range(1, N_X)` (Q16–Q17).

**Lecture de profils transitoires (Q18–Q19).** Pour vérifier que le régime permanent est atteint, comparer les valeurs du profil à celles de la droite de Q4. Une faible courbure peut être difficile à distinguer à l'échelle du tracé.

## Partie III — Études des performances acoustiques

Cette partie établit d'abord les équations de l'acoustique linéaire (Q20–Q25), puis le problème de réflexion/transmission sur la paroi mince (Q26–Q28), enfin le traitement Python des mesures (Q29–Q31). **Rappel de cours** : petites perturbations $\rho = \rho_0 + \rho_1$, $p = p_0 + p_1$, $\vec{v} = \vec{v}_1$ ; conservation de la masse linéarisée, équation d'Euler linéarisée, loi isentropique $\rho_1 = \rho_0\chi_S p_1$ → équation de d'Alembert, célérité $c = 1/\sqrt{\rho_0\chi_S}$.

Onde plane progressive : $p_1 = +Zv_1$ (directe) ou $-Zv_1$ (rétrograde), impédance $Z = \rho_0 c$ ; pour une onde harmonique vers les $x$ croissants, $\langle pv\rangle = |p_{\text{amp}}|^2/(2Z)$.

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
On dérive la conservation de la masse (Q20) par rapport au temps et l'équation d'Euler (Q21) par rapport à $x$. L'élimination de la dérivée mixte de la vitesse donne

$$
\begin{aligned}
\frac{\partial^2 \rho_1}{\partial t^2}
&= -\rho_0\frac{\partial^2 v_1}{\partial x\,\partial t}\\
&= \frac{\partial^2 p_1}{\partial x^2}.
\end{aligned}
$$

En remplaçant $\rho_1$ par son expression de Q22, on obtient

$$\frac{\partial^2 p_1}{\partial x^2} = \rho_0\, \chi_S\, \frac{\partial^2 p_1}{\partial t^2}$$

soit l'équation (3) :

$$\boxed{\frac{\partial^2 p_1}{\partial x^2} - \frac{1}{c^2}\,\frac{\partial^2 p_1}{\partial t^2} = 0}$$

$$\boxed{c = \frac{1}{\sqrt{\rho_0\,\chi_S}}}$$

Comme $p_0$ est constante, $p=p_0+p_1$ vérifie la même équation.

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
Dans la décomposition de la surpression acoustique, l'onde directe contribue à la vitesse par $f(t-x/c)/Z$ et l'onde rétrograde par $-g(t+x/c)/Z$. Par superposition,

$$\boxed{v_1(x,t) = \frac{1}{\rho_0 c}\left[f\!\left(t - \frac{x}{c}\right) - g\!\left(t + \frac{x}{c}\right)\right]}$$

### Q26
> [!INDICATION]
> Trois ondes : incidente ($\omega t - kx$, milieu 1), réfléchie ($\omega t + kx$, milieu 1), transmise ($\omega t - kx$, milieu 2). Écrire chaque pression, puis chaque vitesse avec le signe $\pm Z$ selon le sens de propagation.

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
> [!INDICATION]
> a. Relier les trois vitesses au mouvement de la plaque. b. Faire le bilan des forces de pression sur une surface $\mathrm{d}S$ de masse $\mu\,\mathrm{d}S$. c. Passer en amplitudes complexes et éliminer une inconnue à l'aide de la première équation.

#### Solution
a. Continuité de la vitesse en $x=0$ :

$$p_i - p_r = p_t$$

b. PFD sur la plaque :

$$\mu\,\frac{\partial v}{\partial t}\bigg|_{x=0} = p(0^-,t) - p(0^+,t)$$

En amplitudes complexes, avec $v_t = p_t/Z$ :

$$i\mu\omega\,\frac{p_t}{Z} = p_i + p_r - p_t$$

c. On remplace $p_r$ par $p_i-p_t$ dans l'équation de la dynamique. Il vient $(2Z+i\mu\omega)p_t=2Zp_i$. On en déduit $t$, puis $r=1-t$.

$$\boxed{r = \frac{p_r}{p_i} = \frac{i\mu\omega}{2Z + i\mu\omega}}$$

$$\boxed{t = \frac{p_t}{p_i} = \frac{2Z}{2Z + i\mu\omega}}$$

> [!PIEGE]
> Pour l'onde rétrograde, la vitesse et la surpression sont en opposition de phase. Le signe moins dans $v_r=-p_r/Z$ explique le terme $-p_r$ de la continuité des vitesses.

### Q28
> [!INDICATION]
> Calculer la moyenne de $pv$ sur une période pour chacune des deux ondes. Quel effet a un déphasage sur la moyenne du carré d'un cosinus ?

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

$$\boxed{\mathcal{T}_{\text{en,dB}} = 10\log_{10}\!\left(\frac{4Z^2}{4Z^2 + \mu^2\omega^2}\right)}$$

(valeur négative : la paroi atténue ; $R_w = -\mathcal{T}_{\text{en,dB}}$).

> [!METHODE]
> Transmission en énergie entre deux milieux identiques : c'est $|t|^2$, pas $t$ (qui est un coefficient en amplitude de pression). Aux basses fréquences ($\mu\omega \ll Z$), $\mathcal{T}_{\text{en}} \to 1$ : la paroi mince devient transparente.

### Q29
> [!INDICATION]
> Une ligne regroupe les valeurs d'une même grandeur. Comment choisir la liste à remplir à chaque passage dans la boucle déjà fournie ?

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
> [!INDICATION]
> Quel logarithme NumPy utiliser pour appliquer l'équation (8) simultanément à toutes les mesures ?

#### Solution
```python
Gain_dB = 10 * np.log10(I_emetteur / I_recepteur)    # Instruction 2
```

### Q31
> [!INDICATION]
> Observer la forme des marqueurs de la figure 7. Repérer dans l'annexe le symbole correspondant et les commandes qui nomment les deux axes et le graphique.

#### Solution
```python
plt.plot(frequence, Gain_dB, 'k+', label='points exp.')  # 3.1
plt.legend()                                             # 3.2
plt.xlabel('fréquence [Hz]')                             # 3.3
plt.ylabel("Indice d'amortissement acoustique [dB]")      # 3.4
plt.title('Évolution du gain en fonction de la fréquence')  # 3.5
plt.show()
```

#### Compléments de cours — Partie III (ondes acoustiques et réflexion/transmission)

**Acoustique linéaire (Q20–Q25).** Pour de petites perturbations autour de l'équilibre ($\rho_0$, $p_0$) : conservation de la masse $\partial\rho/\partial t + \rho_0\,\partial v_1/\partial x = 0$ (Q20) ; équation d'Euler linéarisée $\rho_0\,\partial v_1/\partial t = -\partial p_1/\partial x$ (Q21) ; loi isentropique $\rho_1 = \rho_0\chi_S p_1$ (Q22).

La combinaison donne l'**équation de d'Alembert** $\partial^2 p_1/\partial x^2 - (1/c^2)\partial^2 p_1/\partial t^2 = 0$ avec $c = 1/\sqrt{\rho_0\chi_S}$ (Q23). **Impédance** $Z = \rho_0 c$ (unité kg·m⁻²·s⁻¹, Q24) : pour une onde plane progressive, $p_1 = +Zv_1$ (directe) et $p_1 = -Zv_1$ (rétrograde), d'où le champ de vitesse général (Q25).

**Paroi mince de masse surfacique $\mu$ (Q26–Q28).** En $x=0$ : continuité de la vitesse particulaire et PFD sur la plaque $\mu\,\partial v/\partial t = p(0^-)-p(0^+)$ (Q27). En amplitudes complexes, la résolution donne $r = i\mu\omega/(2Z+i\mu\omega)$ et $t = 2Z/(2Z+i\mu\omega)$ : la paroi se comporte comme une **masse** (inductance acoustique), d'autant plus réfléchissante que $\mu\omega$ est grand.

Transmission en énergie $\mathcal{T}_{\text{en}} = |t|^2 = 4Z^2/(4Z^2+\mu^2\omega^2)$ (Q28), en dB $10\log_{10}\mathcal{T}_{\text{en}}$.

**Traitement de données (Q29–Q31).** Lecture d'un fichier texte ligne à ligne (`open`, boucle, `lu.split("\t")`, `float`), conversion en tableaux (`np.array`), calcul vectoriel (`np.log10`), tracé (`plt.plot`) avec légende et titres, puis `plt.show()`.

## Partie IV — Étude de la fabrication du Kairlin®

Cette partie combine traitement d'image et calcul des masses (Q32–Q37) et chimie (Q38–Q45). **Rappel de cours** : seuillage d'une image en niveaux de gris (fonction `Seuil`), moyenne des intensités, pourcentage ; complexité d'un balayage de $N_{\text{pixel}}$ pixels. Chimie : estérification de Steglich — le DCC active l'acide carboxylique (O-acylisourée, puis DCU), la DMAP (nucléophile) transfère le groupe acyle ; un **catalyseur** est consommé puis régénéré, absent du bilan. Dans le modèle de Q41, la vitesse volumique de réaction est $v_r=k_r[L]^2$. Le coefficient stœchiométrique de l'acide intervient dans sa vitesse de disparition. Tableau d'avancement, rendement $\eta = n_{\text{obtenu}}/n_{\text{th}}$. Énergie grise volumique : énergie de production rapportée au volume produit ; pour un composite, moyenne pondérée par les fractions volumiques.

### Q32
> [!INDICATION]
> Sur les deux courbes de transmittance (figure 9), retenir la longueur d'onde qui maximise l'écart entre les deux matériaux (contraste maximal au seuillage). Quel élément est le plus sombre : celui de transmittance la plus faible ou la plus forte ?

#### Solution
On retient la longueur d'onde $\lambda$ qui maximise $\left|T_{\text{PLA}}(\lambda) - T_{\text{lin}}(\lambda)\right|$. **L'élément le plus sombre est celui de transmittance la plus faible** à cette longueur d'onde : la fibre de lin, milieu hétérogène diffusant (le PLA étant transparent dans le visible). Vers **$350\ \mathrm{nm}$**, la figure 9 donne environ 90 % de transmission pour le PLA et au plus 2 % pour le lin. Le contraste est alors proche du maximum.

### Q33
> [!INDICATION]
> Repérer dans le canevas le nom de l'argument, le test et les deux valeurs de retour. À quelle branche appartient l'égalité au seuil d'après Q33 ?

#### Solution
```python
def Seuil(x):
    Vseuil = 100
    if x > Vseuil:           # Instruction 3.1
        return 255           # Instruction 3.2
    else:
        return 0             # Instruction 3.3
```

### Q34
> [!INDICATION]
> Quelle composante de `image_sortie[i, j]` suffit à lire le niveau de gris ? Parcourir les lignes et les colonnes du tableau déjà créé.

#### Solution
```python
for i in range(nb_lignes):                    # Instruction 3.4
    for j in range(nb_colonnes):              # Instruction 3.5
        image_sortie[i, j] = Seuil(image_sortie[i, j, 0])  # 3.6
        # Ajouter ici l'instruction 3.8 de Q35.
```

La conversion en gris du sujet affecte la même valeur aux trois composantes du pixel. On lit donc une seule composante pour fournir un scalaire à `Seuil`. NumPy recopie le résultat sur les trois composantes.

### Q35
> [!INDICATION]
> Pour obtenir la moyenne au terme de la double boucle, quelle contribution ajouter à chaque pixel ? Identifier le constituant associé à la valeur maximale avant d'interpréter le pourcentage.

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
> [!INDICATION]
> Compter les opérations entre les deux repères : combien de fois `Seuil` est-elle appelée ? Quel est le coût d'un appel ?

#### Solution
Entre les deux repères, chaque pixel est parcouru une seule fois et `Seuil` s'exécute en temps constant : la complexité temporelle asymptotique est

$$\boxed{\Theta(N_{\text{pixel}})}$$

linéaire en le nombre de pixels ($N_{\text{pixel}} = N_{\text{lignes}} \times N_{\text{colonnes}}$).

### Q37
> [!INDICATION]
> Associer le blanc et le noir aux deux constituants grâce à Q32. Si la coupe est représentative, comment passer des fractions de surface aux volumes, puis aux masses ?

#### Solution
Avec l'instruction 3.9 de Q35, les 58,31 % correspondent aux pixels blancs (PLA). En supposant la coupe représentative du composite sans pores, on assimile les fractions de surface aux fractions volumiques. Dans $1\ \mathrm{m}^3$, le lin occupe donc $0{,}4169\ \mathrm{m}^3$ et le PLA $0{,}5831\ \mathrm{m}^3$.

On applique $m=\rho V$ avec $\rho_{\text{lin}}=1400\ \mathrm{kg\,m^{-3}}$ et $\rho_{\text{PLA}}=1250\ \mathrm{kg\,m^{-3}}$.

$$\boxed{m_{\text{fibres}} = 0{,}4169 \times 1400\ \mathrm{kg} \approx 584\ \mathrm{kg}}$$

$$\boxed{m_{\text{PLA}} = 0{,}5831 \times 1250\ \mathrm{kg} \approx 729\ \mathrm{kg}}$$

Si les 58,31 % désignent déjà la part de fibres, comme le suggère la légende, les fractions sont inversées. On obtient alors $816\ \mathrm{kg}$ de lin et $521\ \mathrm{kg}$ de PLA.

### Q38
> [!INDICATION]
> Définition d'un catalyseur : espèce qui accélère la réaction sans apparaître dans l'équation bilan. Où la DMAP intervient-elle dans le mécanisme, et où réapparaît-elle ?

#### Solution
La DMAP attaque le carbonyle de l'acide activé et forme un intermédiaire acyl-DMAP, mais elle est **régénérée à la dernière étape** : consommée puis restituée, elle n'apparaît pas dans le bilan global. C'est un **catalyseur**.

### Q39
> [!INDICATION]
> Suivre chaque ligne du document réponse. Pour toute liaison créée ou rompue, repérer le doublet de départ et sa destination. Tenir compte des transferts de protons et des charges portées par les deux azotes du DCC.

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
> [!INDICATION]
> Combien de liaisons ester relient $N$ motifs dans une chaîne ouverte ? Utiliser le document réponse pour identifier le produit issu du DCC. Comparer ensuite la masse isolée à celle que donnerait la consommation totale de l'acide.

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

Quantité initiale :

$$n_0 = \frac{\rho_A V}{M_A} = \frac{1{,}25 \times 150}{90} \approx 2{,}083\ \text{mol}$$

Pour $N=10$, le bilan formel donnerait $10\times90-9\times18=738\ \mathrm{g\,mol^{-1}}$. Pour le calcul du rendement isolé, on conserve la valeur $M_{\text{PLA}}=700\ \mathrm{g\,mol^{-1}}$ fournie par le sujet. La masse théorique vaut alors

$$m_{\text{th}} = \frac{2{,}083}{10} \times 700 \approx 145{,}8\ \text{g}$$

Rendement :

$$\boxed{\eta = \frac{1{,}22}{145{,}8} \approx 8{,}4\times10^{-3} \approx 0{,}84\ \%}$$

Réaction **lente** (42 h à température ambiante).

> [!PIEGE]
> Dans le tableau, c'est $N\xi$ (et non $\xi$) qui disparaît côté monomère : une macromolécule à $N$ motifs consomme $N$ monomères.

### Q41
> [!INDICATION]
> Distinguer la vitesse volumique de réaction de celle de disparition d'un réactif. Quel coefficient du tableau d'avancement les relie ?

#### Solution
a. On note $[L]=[\mathrm{Lac}]$ la concentration en acide lactique et $k_r$ la constante de vitesse de réaction. À volume constant, la vitesse volumique de réaction est $v_r=(1/V)\,\mathrm{d}\xi/\mathrm{d}t=k_r[L]^2$. Comme $n_{\mathrm{Lac}}=n_0-N\xi$, la vitesse volumique de disparition vaut

$$v_{\mathrm{disp}}=N v_r=N k_r[L]^2.$$

b. Par définition, $v_{\mathrm{disp}}=-\mathrm{d}[L]/\mathrm{d}t$, d'où

$$\boxed{\frac{d[L]}{dt} = -N\, k_r\, [L]^2}$$

### Q42
> [!INDICATION]
> Reconnaître la dérivée de l'inverse de la concentration, puis utiliser la valeur à l'instant initial.

#### Solution
D'après Q41, $\mathrm{d}(1/[L])/\mathrm{d}t=Nk_r$. L'intégration entre $0$ et $t$ donne $1/[L](t)-1/[L]_0=Nk_rt$. On en déduit

$$\boxed{[L](t) = \frac{[L]_0}{1 + N\, k_r\, [L]_0\, t}}$$

### Q43
> [!INDICATION]
> Quelle fraction de l'acide reste-t-il après cette transformation ? Utiliser le volume total du mélange et vérifier la cohérence des unités avec celles de $k_r$.

#### Solution
Il reste 5 % de l'acide initial. D'après Q42, $1+Nk_r[L]_0t_{95}=1/0{,}05=20$, donc

$$t_{95} = \frac{19}{N\, k_r\, [L]_0}$$

En supposant les volumes additifs et les ajouts de DMAP et de DCC de volume négligeable, on a $V_{\text{mélange}}=100+150=250\ \mathrm{cm^3}$.

$$
\begin{aligned}
\left[L\right]_0 &= \frac{n_0}{V_{\text{mélange}}}\\
      &\approx \frac{2{,}083}{0{,}250}\ \mathrm{mol\,L^{-1}}\\
      &\approx 8{,}33\times10^{-3}\ \mathrm{mol\,cm^{-3}}.
\end{aligned}
$$

$$\boxed{t_{95} = \frac{19}{10 \times 1{,}25\times10^{-3} \times 8{,}33\times10^{-3}} \approx 1{,}82\times10^{5}\ \text{s} \approx 50{,}7\ \text{h}}$$

**Les durées sont du même ordre de grandeur.** À 42 h, le modèle prévoit une conversion de $1-1/(1+Nk_r[L]_0\,t)\approx 94{,}0\,\%$. Le seuil de 95 % n'est donc pas tout à fait atteint. Cette conversion théorique de l'acide se distingue du rendement en PLA isolé après purification (Q40).

> [!PIEGE]
> $k_r$ est donnée en mol⁻¹·s⁻¹·**cm³** : il faut $[L]_0$ en mol/**cm³** (8,33×10⁻³ et non 8,33), sinon on se trompe d'un facteur 1000.

### Q44
> [!INDICATION]
> Comment relier la puissance de l'agitateur à l'énergie consommée en Wh ? Quelle donnée permet de convertir la masse isolée en volume ?

#### Solution
L'énergie prise en compte est celle consommée par l'agitateur pendant les 42 h du protocole.

$$E = P\,\Delta t = 1680\ \text{Wh}$$

$$
\begin{aligned}
V_{\text{PLA}} &= \frac{m}{\rho_{\text{PLA}}}\\
               &= \frac{1{,}22}{1{,}25}\ \mathrm{cm^3}\\
               &= 0{,}976\ \mathrm{cm^3}\\
               &= 9{,}76\times10^{-7}\ \mathrm{m^3}.
\end{aligned}
$$

$$\boxed{E_{g,\text{PLA}} = \frac{E}{V_{\text{PLA}}} = \frac{1680}{9{,}76\times10^{-7}} \approx 1{,}72\times10^{9}\ \text{Wh}\cdot\text{m}^{-3}}$$

### Q45
> [!INDICATION]
> Pour un mètre cube de composite, quel volume de chaque matériau a-t-on utilisé ? Exprimer les deux énergies dans la même unité avant de les additionner.

#### Solution
On additionne les énergies nécessaires aux volumes de lin et de PLA trouvés en Q37 pour un mètre cube de composite. Pour le lin, $40\ \mathrm{kWh\,m^{-3}}=4{,}0\times10^4\ \mathrm{Wh\,m^{-3}}$.

$$E_{g,\text{Kairlin}} = 0{,}4169\, E_{g,\text{lin}} + 0{,}5831\, E_{g,\text{PLA}}$$

$$\boxed{E_{g,\text{Kairlin}} \approx 1{,}00\times10^{9}\ \mathrm{Wh\,m^{-3}}}$$

Soit environ $1{,}00\times10^6\ \mathrm{kWh\,m^{-3}}$, essentiellement dus au PLA. Si l'on interprète les 58,31 % comme la fraction de lin, la même pondération avec les fractions inversées donne $7{,}18\times10^8\ \mathrm{Wh\,m^{-3}}$ en utilisant la valeur non arrondie de Q44.

#### Compléments de cours — Partie IV (traitement d'image, chimie, énergie grise)

**Traitement d'image (Q32–Q36).** Seuillage binaire : `Seuil(X)` renvoie 255 (blanc) si `X > Vseuil`, 0 (noir) sinon (Q33) ; application pixel à pixel par double boucle (Q34) ; moyenne des intensités calculée dans la boucle, pourcentage de PLA blanc `100*V_Moyenne/255` (Q35) ; complexité du balayage : $\Theta(N_{\text{pixel}})$ (Q36). Le choix de la longueur d'onde (Q32) maximise le contraste de transmittance entre fibre et matrice.

**Chimie organique et cinétique (Q38–Q43).** Estérification de Steglich : DCC + acide → O-acylisourée (puis DCU) ; la DMAP, nucléophile, forme l'acyl-DMAP et est **régénérée** en fin de cycle : c'est un catalyseur (Q38–Q39). Polycondensation : $N$ monomères → une chaîne et $N-1$ molécules d'eau dans le bilan formel ; rendement $\eta = m_{\text{obtenue}}/m_{\text{th}}$ (Q40 : $n_0 = 2{,}083$ mol, $m_{\text{th}} = 145{,}8$ g, $\eta \approx 0{,}84\ \%$, réaction lente).

Cinétique d'ordre 2 avec $N$ monomères par chaîne : $\mathrm{d}[L]/\mathrm{d}t = -Nk_r[L]^2$ (Q41), $[L] = [L]_0/(1+Nk_r[L]_0t)$ (Q42), $t_{95} = 19/(Nk_r[L]_0) \approx 1{,}8\times10^5$ s $\approx 51$ h (Q43, avec $k_r$ en cm³·mol⁻¹·s⁻¹).

**Énergie grise (Q44–Q45).** $E_{g,\text{PLA}} = P\Delta t/V_{\text{produit}}$ (Q44 : 1680 Wh pour 0,976 cm³ → $1{,}72\times10^9$ Wh/m³). Composite : moyenne pondérée par les fractions volumiques (Q45 : $E_{g,\text{Kairlin}} \approx 1{,}00\times10^9$ Wh/m³, dominée par le PLA).

## Bilan

**Méthodes à retenir** :

- **Conduction 1D (Q1–Q6)** : hypothèses de la plaque infinie → $T(t,x)$ ; équation de la diffusion, diffusivité $k_{\text{th}} = \lambda/(\rho c_p)$ ; CL de Dirichlet + CI ; permanent = profil linéaire ; $r_{\text{th}} = L/\lambda$ → $L \approx 0{,}117$ m.
- **Schéma numérique explicite (Q7–Q19)** : $\Delta x = L/N_X$, Taylor-Young (différence avant en temps, centrée en espace), $T_i^{n+1} = T_i^n + \Delta t\,k_{\text{th}}(T_{i+1}^n+T_{i-1}^n-2T_i^n)/\Delta x^2$ pour $i$ intérieur uniquement, bords imposés à chaque pas ; à 18 000 s, le profil est encore légèrement incurvé.
- **Acoustique (Q20–Q28)** : équations linéarisées → d'Alembert, $c = 1/\sqrt{\rho_0\chi_S}$, $Z = \rho_0 c$, $p_1 = \pm Zv_1$.

  Paroi de masse surfacique $\mu$ : continuité de $v$ + PFD → $r = i\mu\omega/(2Z+i\mu\omega)$, $t = 2Z/(2Z+i\mu\omega)$, $\mathcal{T}_{\text{en}} = |t|^2$.
- **Traitement des données en Python (Q29–Q31)** : `open` + boucle + `split` + `np.array`, `np.log10`, `plt.plot`/`legend`/`xlabel`/`ylabel`/`title`/`show`.
- **Traitement d'image (Q32–Q37)** : seuillage, double boucle, $\Theta(N_{\text{pixel}})$, puis interprétation de la moyenne. Avec 58,31 % de PLA, on obtient 584 kg de lin et 729 kg de PLA par m³.
- **Chimie et énergie grise (Q38–Q45)** : catalyseur = régénéré (DMAP) ; polycondensation $N$ monomères → 1 PLA, rendement 0,84 %, réaction lente ; ordre 2 : $[L] = [L]_0/(1+Nk_r[L]_0t)$, $t_{95} \approx 51$ h ; $E_{g,\text{PLA}} \approx 1{,}7\times10^9$ Wh/m³ ; $E_{g,\text{Kairlin}} \approx 1{,}00\times10^9$ Wh/m³.

**Prérequis à revoir** : loi de Fourier et équation de la chaleur, discrétisation et Taylor-Young (schémas explicite/implicite, stabilité) ; acoustique linéaire (d'Alembert, impédance, réflexion/transmission) ; bases de numpy/matplotlib (tableaux, lecture de fichier, tracé) ; traitement d'image (seuillage, complexité) ; chimie organique (estérification, catalyse) et cinétique formelle (ordre 2, tableau d'avancement, rendement).

**Questions classiques transposables à d'autres sujets** : Q4–Q6 (permanent thermique et résistance surfacique), Q9–Q12 (Taylor-Young et schéma explicite), Q23 (d'Alembert à partir des trois équations linéarisées), Q27–Q28 (réflexion/transmission, $|t|^2$), Q36 (complexité d'un balayage d'image), Q40 (tableau d'avancement d'une polymérisation), Q42–Q43 (loi d'ordre 2 intégrée, durée de transformation à 95 %).
