# CCINP PC — Modélisation de systèmes physiques ou chimiques 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f4d648773b5fe8648707f61fedeaa2ed116d47dd#diff-af301709b096ffd6a4df672953886a8128c2de19a151707fbccfcb6fdfd3cdff) |

## Présentation du sujet

Épreuve spécifique filière PC (PC7MO), mutualisée avec E3A-Polytech, session 2025 : durée 4 h, **calculatrices interdites**, trois parties indépendantes et deux annexes (commandes usuelles de `numpy`/`matplotlib`, rappel de la méthode de Newton). Le sujet, « Impact de la carbonatation d'un béton sur son intégrité structurelle », étudie la carbonatation atmosphérique d'une dalle en béton armé de 20 cm d'épaisseur posée sur un géotextile interdisant tout échange avec le sol :

- **Partie I — Acidification du milieu (Q1 à Q18)** : dissolution du CO₂ de l'air dans la solution interstitielle (loi de Dalton, loi de Henry, hydratation en H₂CO₃), couples acide-base du dioxyde de carbone, produits de solubilité de Ca(OH)₂ et CaCO₃, puis pH de la solution interstitielle par électroneutralité et méthode de Newton (Python) ;
- **Partie II — Propagation du front de carbonatation (Q19 à Q36)** : loi de Fick unidirectionnelle, bilan de carbone, cinétique à deux étapes, équation de transport, discrétisation par différences finies (Euler explicite) et script Python complet, lecture du front de carbonatation ;
- **Partie III — Oxydation des armatures (Q37 à Q45)** : demi-équations d'oxydoréduction, diagramme de Pourbaix du fer, variation de volume à l'oxydation, loi de Faraday, évolution du rayon de l'armature, puis détermination du diamètre par traitement d'une image noir et blanc (contour, plus grande distance euclidienne).

**45 questions** au total.

## Partie I — Acidification du milieu

**I.1 — Risque de carbonatation à l'air ambiant**

### Q1
#### Solution
Loi de Dalton : la pression partielle d'un constituant d'un mélange gazeux est sa fraction molaire fois la pression totale.

$$\boxed{p_{\mathrm{CO_2}} = x_{\mathrm{CO_2}}\,p_{\mathrm{air}}}$$

Avec $x_{\mathrm{CO_2}} = 0{,}04\,\% = 4\times10^{-4}$ et $p_{\mathrm{air}} = 1$ bar : $p_{\mathrm{CO_2}} = 4\times10^{-4}$ bar.

### Q2
#### Solution
Équation de dissolution :

$$\mathrm{CO_2\,(g) \rightleftharpoons CO_2\,(aq)}$$

La constante d'équilibre, avec les activités $p_{\mathrm{CO_2}}/p^0$ et $[\mathrm{CO_2\,(aq)}]/c^0$ :

$$K_d = \frac{[\mathrm{CO_2\,(aq)}]/c^0}{p_{\mathrm{CO_2}}/p^0}$$

d'où :

$$\boxed{[\mathrm{CO_2\,(aq)}] = K_d\,c^0\,\frac{p_{\mathrm{CO_2}}}{p^0}}$$

### Q3
#### Solution
**a.** Équation d'hydratation :

$$\mathrm{CO_2\,(aq) + H_2O\,(l) \rightleftharpoons H_2CO_3\,(aq)}$$

**b.** Par définition de $K_{hyd}$ :

$$\boxed{[\mathrm{H_2CO_3\,(aq)}] = K_{hyd}\,[\mathrm{CO_2\,(aq)}]}$$

**c.** En combinant avec le Q2, $[\mathrm{H_2CO_3\,(aq)}] = K_{hyd}K_d\,c^0\,p_{\mathrm{CO_2}}/p^0$. Avec la forme $[\mathrm{H_2CO_3\,(aq)}] = H\,p_{\mathrm{CO_2}}$ :

$$\boxed{H = K_{hyd}\,K_d\,\frac{c^0}{p^0}}$$

### Q4
#### Solution
D'après Q1 et Q3c :

$$\boxed{[\mathrm{H_2CO_3\,(aq)}] = H\,x_{\mathrm{CO_2}}\,p_{\mathrm{air}}}$$

### Q5
#### Solution
En milieu basique, le diacide réagit avec les ions hydroxyde en deux étapes :

$$\mathrm{H_2CO_3\,(aq) + HO^-\,(aq) \rightleftharpoons HCO_3^-\,(aq) + H_2O\,(l)}$$

$$\mathrm{HCO_3^-\,(aq) + HO^-\,(aq) \rightleftharpoons CO_3^{2-}\,(aq) + H_2O\,(l)}$$

soit globalement $\mathrm{H_2CO_3 + 2\,HO^- \rightleftharpoons CO_3^{2-} + 2\,H_2O}$.

### Q6
#### Solution
Constantes des deux réactions de Q5 (concentrations normalisées par $c^0$) :

$$K_1 = \frac{[\mathrm{HCO_3^-}]/c^0}{\left([\mathrm{H_2CO_3}]/c^0\right)\left([\mathrm{HO^-}]/c^0\right)}$$

$$K_2 = \frac{[\mathrm{CO_3^{2-}}]/c^0}{\left([\mathrm{HCO_3^-}]/c^0\right)\left([\mathrm{HO^-}]/c^0\right)}$$

Cohérence : $K_1 = K_{a1}/K_e = 10^{14-6{,}4} = 10^{7{,}6}$ et $K_2 = K_{a2}/K_e = 10^{14-10{,}3} = 10^{3{,}7}$, conforme aux données $\log K_1 = 7{,}6$ et $\log K_2 = 3{,}7$.

### Q7
#### Solution
Diagramme de prédominance du diacide (frontières à pH = p$K_a$) :

- $pH < 6{,}4$ : $\mathrm{H_2CO_3}$ prédomine ;
- $6{,}4 < pH < 10{,}3$ : $\mathrm{HCO_3^-}$ prédomine ;
- $pH > 10{,}3$ : $\mathrm{CO_3^{2-}}$ prédomine.

```
 H2CO3  |  HCO3−  |  CO3^2−
       6,4       10,3   → pH
```

### Q8
#### Solution
Autoprotolyse de l'eau :

$$\mathrm{2\,H_2O\,(l) \rightleftharpoons H_3O^+\,(aq) + HO^-\,(aq)}$$

$$\boxed{K_e = \frac{[\mathrm{H_3O^+}]}{c^0}\,\frac{[\mathrm{HO^-}]}{c^0} = 10^{-14}\ \text{à 25 °C}}$$

### Q9
#### Solution
Dissolution de la portlandite :

$$\mathrm{Ca(OH)_2\,(s) \rightleftharpoons Ca^{2+}\,(aq) + 2\,HO^-\,(aq)}$$

$$\boxed{K_p = \frac{[\mathrm{Ca^{2+}}]}{c^0}\left(\frac{[\mathrm{HO^-}]}{c^0}\right)^2 = 10^{-5}}$$

### Q10
#### Solution
Précipitation du carbonate de calcium :

$$\mathrm{Ca^{2+}\,(aq) + CO_3^{2-}\,(aq) \rightleftharpoons CaCO_3\,(s)}$$

Le produit de solubilité (réaction de dissolution de $\mathrm{CaCO_3\,(s)}$) :

$$\boxed{K_c = \frac{[\mathrm{Ca^{2+}}]}{c^0}\,\frac{[\mathrm{CO_3^{2-}}]}{c^0} = 10^{-8{,}4}}$$

La constante de la réaction de précipitation écrite ci-dessus vaut $1/K_c = 10^{8{,}4}$.

### Q11
#### Solution
Les deux solides coexistent à l'équilibre. Comme dans l'équation (2) du sujet, les calculs ci-dessous utilisent les valeurs numériques des concentrations en mol/L, c'est-à-dire les concentrations divisées par $c^0$. Les équilibres de Q9 et Q10 donnent les relations suivantes.

$$[\mathrm{Ca^{2+}}] = \frac{K_p}{[\mathrm{HO^-}]^2}$$

$$[\mathrm{CO_3^{2-}}] = \frac{K_c}{[\mathrm{Ca^{2+}}]}$$

$$[\mathrm{CO_3^{2-}}] = \frac{K_c\,[\mathrm{HO^-}]^2}{K_p}$$

On utilise ensuite les deux constantes de Q6.

$$[\mathrm{HCO_3^-}] = \frac{[\mathrm{CO_3^{2-}}]}{K_2\,[\mathrm{HO^-}]}$$

$$[\mathrm{HCO_3^-}] = \frac{K_c\,[\mathrm{HO^-}]}{K_2\,K_p}$$

$$[\mathrm{H_2CO_3}] = \frac{[\mathrm{HCO_3^-}]}{K_1\,[\mathrm{HO^-}]}$$

$$[\mathrm{H_2CO_3}] = \frac{K_c}{K_1\,K_2\,K_p}$$

Application numérique :

$$[\mathrm{H_2CO_3}] = \frac{10^{-8{,}4}}{10^{7{,}6}\times 10^{3{,}7}\times 10^{-5}}\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{[\mathrm{H_2CO_3}] = 10^{-14{,}7}\ \mathrm{mol\cdot L^{-1}}}$$

$$[\mathrm{H_2CO_3}] \approx 2{,}0\times10^{-15}\ \mathrm{mol\cdot L^{-1}}$$

### Q12
#### Solution
La carbonatation (précipitation de $\mathrm{CaCO_3}$) a lieu dès que l'acide carbonique apporté par l'air dépasse la valeur d'équilibre de Q11 :

$$H\,x_{\mathrm{CO_2}}\,p_{\mathrm{air}} > 10^{-14{,}7}\ \mathrm{mol\cdot L^{-1}}$$

soit un seuil sur la fraction molaire :

$$x_{\mathrm{CO_2}}^* = \frac{10^{-14{,}7}\,c^0}{H\,p_{\mathrm{air}}}$$

$$x_{\mathrm{CO_2}}^* = \frac{2{,}0\times10^{-15}}{4\times10^{-2}\times 1}$$

$$\boxed{x_{\mathrm{CO_2}}^* \approx 5\times10^{-14}}$$

La fraction ambiante vaut $x_{\mathrm{CO_2}} = 4\times10^{-4}$ (0,04 %), très supérieure au seuil $x^* \approx 5\times10^{-14}$ (5×10⁻¹² %) :

$$\boxed{\text{il y a risque de carbonatation à l'air ambiant}}$$

En effet, à l'air ambiant $[\mathrm{H_2CO_3}] = H\,x_{\mathrm{CO_2}}\,p_{\mathrm{air}} = 4\times10^{-2}\times 4\times10^{-4} = 1{,}6\times10^{-5}\ \mathrm{mol\cdot L^{-1}} \gg 2\times10^{-15}\ \mathrm{mol\cdot L^{-1}}$ : la solution est sursaturée en $\mathrm{CaCO_3}$, qui précipite.

**I.2 — Calcul du pH dans la solution interstitielle**

### Q13
#### Solution
On pose $x = [\mathrm{HO^-}]$ (avec $c^0 = 1$ mol/L). Les constantes donnent :

$$[\mathrm{H_3O^+}] = \frac{K_e}{x}$$

$$[\mathrm{Ca^{2+}}] = \frac{K_p}{x^2}$$

$$[\mathrm{HCO_3^-}] = \frac{K_c\,x}{K_2\,K_p}$$

$$[\mathrm{CO_3^{2-}}] = \frac{K_c\,x^2}{K_p}$$

L'électroneutralité (1) s'écrit alors :

$$\frac{K_e}{x} + \frac{2K_p}{x^2} = \frac{K_c\,x}{K_2\,K_p} + \frac{2K_c\,x^2}{K_p} + x$$

soit bien l'équation (2) :

$$\boxed{f(x) = \frac{2K_p}{x^2} + \frac{K_e}{x} - \frac{2K_c}{K_p}\,x^2 - \frac{K_c}{K_2\,K_p}\,x - x = 0}$$

### Q14
#### Solution
**a.** $x = [\mathrm{HO^-}]$ est une concentration molaire : usuellement $x \in [10^{-14}; 1]$ mol/L (pH entre 0 et 14). Un bon point de départ est fourni par l'équilibre dominant $2K_p/x^2 \approx x$, soit $x_0 = (2K_p)^{1/3} \approx 2{,}7\times10^{-2}$ mol/L (pH ≈ 12,4) ; on peut partir de `pH_depart = 12`.

**b.**

```python
pH_depart = 12
OH_depart = 10**(pH_depart - 14)      # [HO-] initial = 10**(-2) mol/L
```

### Q15
#### Solution
**a.**

```python
def Fonction(x):
    return 2*Kp/x**2 + Ke/x - 2*Kc*x**2/Kp - Kc*x/(K2*Kp) - x
```

**b.** Dérivée terme à terme de l'équation (2) :

$$f'(x) = -\frac{4K_p}{x^3} - \frac{K_e}{x^2} - \frac{4K_c\,x}{K_p} - \frac{K_c}{K_2\,K_p} - 1$$

**c.**

```python
def Derive(x):
    return -4*Kp/x**3 - Ke/x**2 - 4*Kc*x/Kp - Kc/(K2*Kp) - 1
```

### Q16
#### Solution
Récurrence de Newton (annexe 2) : $x_{i+1} = x_i - f(x_i)/f'(x_i)$, tant que $|x_{i+1}-x_i| > Er$ :

```python
def Newton(g, dg, Pt, Er):
    x = Pt
    x_suivant = x - g(x)/dg(x)
    while abs(x_suivant - x) > Er:
        x = x_suivant
        x_suivant = x - g(x)/dg(x)
    return x_suivant
```

### Q17
#### Solution

```python
OH_Sol = Newton(Fonction, Derive, OH_depart, 1e-10)
```

On obtient $[\mathrm{HO^-}] \approx 2{,}7144\times10^{-2}\ \mathrm{mol\cdot L^{-1}}$. Son logarithme décimal vaut environ $-1{,}5663$. La valeur $10^{-1{,}6}$ donnée dans le sujet correspond à un arrondi de l'exposant.

### Q18
#### Solution
En reprenant l'exposant arrondi de l'énoncé, on obtient

$$[\mathrm{H_3O^+}] = \frac{K_e}{[\mathrm{HO^-}]}$$

$$[\mathrm{H_3O^+}] = 10^{-14+1{,}6}\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{[\mathrm{H_3O^+}] = 10^{-12{,}4}\ \mathrm{mol\cdot L^{-1}}}$$

$$\boxed{pH = -\log_{10}[\mathrm{H_3O^+}] = 12{,}4}$$

À $pH = 12{,}4 > pK_{a2} = 10{,}3$ (diagramme de Q7), l'espèce prédominante du diacide est :

$$\boxed{\mathrm{CO_3^{2-}\,(aq)}}$$

## Partie II — Propagation du front de carbonatation

**II.1 — Mise en équation du problème**

### Q19
#### Solution
Première loi de Fick, cas unidirectionnel selon $\vec{x}$ :

$$\vec{j}_{\mathrm{CO_2}} = -D_{\mathrm{CO_2}}\,\vec{\nabla}[\mathrm{CO_2\,(g)}]$$

$$\boxed{\vec{j}_{\mathrm{CO_2}} = -D_{\mathrm{CO_2}}\,\frac{\partial [\mathrm{CO_2\,(g)}]}{\partial x}\,\vec{x}}$$

### Q20
#### Solution
L'équation (5) $N_C = \Phi(1-S)[\mathrm{CO_2\,(g)}] + \Phi S[\mathrm{H_2CO_3\,(aq)}] + N_{\mathrm{CaCO_3\,(s)}}$ est un bilan de l'élément carbone par unité de volume de béton :

- $\Phi(1-S)[\mathrm{CO_2\,(g)}]$ : carbone sous forme de CO₂ gazeux dans la fraction de pores non saturée $\Phi(1-S)$ ;
- $\Phi S[\mathrm{H_2CO_3\,(aq)}]$ : carbone dissous/hydraté dans la solution interstitielle des pores saturés (fraction $\Phi S$) ;
- $N_{\mathrm{CaCO_3\,(s)}}$ : carbone immobilisé dans le précipité solide de carbonate de calcium.

### Q21
#### Solution
Réaction (3), d'ordre apparent 1 par rapport à $\mathrm{CO_2\,(g)}$ : $v = k_1[\mathrm{CO_2\,(g)}]$. Bilan de matière sur $\mathrm{CO_2\,(g)}$ (consommé) :

$$\frac{d[\mathrm{CO_2\,(g)}]}{dt} = -k_1\,[\mathrm{CO_2\,(g)}]$$

$$\boxed{[\mathrm{CO_2\,(g)}](t) = c_0\,e^{-k_1 t}}$$

### Q22
#### Solution
Bilan de $\mathrm{H_2CO_3}$ : formé par (3), consommé par (4) d'ordre 1 par rapport à $\mathrm{H_2CO_3}$ :

$$\frac{d[\mathrm{H_2CO_3}]}{dt} = k_1[\mathrm{CO_2\,(g)}] - k_2[\mathrm{H_2CO_3}]$$

Vérifions que (6), $y(t) = \dfrac{c_0 k_1}{k_2-k_1}\left(e^{-k_1 t} - e^{-k_2 t}\right)$, est solution. Dérivée :

$$\frac{dy}{dt} = \frac{c_0 k_1}{k_2-k_1}\left(-k_1 e^{-k_1 t} + k_2 e^{-k_2 t}\right)$$

puis :

$$\frac{dy}{dt} + k_2\,y = c_0\,k_1\,e^{-k_1 t}$$

et comme $[\mathrm{CO_2\,(g)}](t) = c_0 e^{-k_1 t}$ (Q21) :

$$\frac{dy}{dt} + k_2\,y = k_1[\mathrm{CO_2\,(g)}]$$

L'équation différentielle est satisfaite, avec $y(0) = 0$ : (6) est bien la solution.

### Q23
#### Solution
Comme $k_1 \ll k_2$, dès que $t \gg 1/k_2$ on a $e^{-k_2 t} \ll e^{-k_1 t}$, donc :

$$[\mathrm{H_2CO_3}](t) \approx \frac{c_0 k_1}{k_2-k_1}\,e^{-k_1 t}$$

tandis que $[\mathrm{CO_2\,(g)}](t) = c_0\,e^{-k_1 t}$, d'où :

$$\boxed{[\mathrm{H_2CO_3}] \approx \alpha\,[\mathrm{CO_2\,(g)}]}$$

$$\alpha = \frac{k_1}{k_2-k_1}$$

$$\alpha \approx \frac{k_1}{k_2}$$

Le terme négligé, rapporté au terme conservé, vaut $e^{-(k_2-k_1)t}$. La proportionnalité est donc valable pour $(k_2-k_1)t \gg 1$, soit après plusieurs temps caractéristiques $1/k_2$ puisque $k_1 \ll k_2$.

### Q24
#### Solution
Réaction (4) d'ordre 1 par rapport à $\mathrm{H_2CO_3\,(aq)}$ : la vitesse d'apparition de $\mathrm{CaCO_3}$ vaut

$$\frac{dN_{\mathrm{CaCO_3}}}{dt} = k_2\,[\mathrm{H_2CO_3\,(aq)}]$$

et avec Q23 :

$$\boxed{\frac{dN_{\mathrm{CaCO_3}}}{dt} \approx k_2\,\alpha\,[\mathrm{CO_2\,(g)}]}$$

### Q25
#### Solution
**a.** Le carbone ne se transporte que par diffusion en phase gazeuse : le bilan local $\partial N_C/\partial t = -\partial j_{\mathrm{CO_2}}/\partial x$ avec la loi de Fick (Q19) donne l'équation de diffusion unidirectionnelle :

$$\boxed{\frac{\partial N_C}{\partial t} = D_{\mathrm{CO_2}}\,\frac{\partial^2[\mathrm{CO_2\,(g)}]}{\partial x^2}}$$

**b.** En dérivant (5) par rapport au temps et en utilisant l'approximation de Q23 ($[\mathrm{H_2CO_3}] = \alpha[\mathrm{CO_2\,(g)}]$, donc $\partial[\mathrm{H_2CO_3}]/\partial t = \alpha\,\partial[\mathrm{CO_2\,(g)}]/\partial t$) et Q24 :

$$\frac{\partial N_C}{\partial t} = \Phi(1-S)\frac{\partial[\mathrm{CO_2\,(g)}]}{\partial t} + \Phi S\,\alpha\,\frac{\partial[\mathrm{CO_2\,(g)}]}{\partial t} + k_2\alpha[\mathrm{CO_2\,(g)}]$$

En égalant avec Q25a, on retrouve l'équation de transport (7) :

$$\boxed{\Phi(1-S+\alpha S)\,\frac{\partial[\mathrm{CO_2\,(g)}]}{\partial t} + k_2\alpha\,[\mathrm{CO_2\,(g)}] = D_{\mathrm{CO_2}}\,\frac{\partial^2[\mathrm{CO_2\,(g)}]}{\partial x^2}}$$

**II.2 — Résolution numérique de l'équation de transport**

### Q26
#### Solution
Instruction 1 (tableau à $N_T$ lignes et $N_x$ colonnes, rempli de zéros) :

```python
C_CO2 = np.zeros((N_T, N_x))
```

### Q27
#### Solution
- **Condition initiale** : à $t = 0$, $c(x,0) = 0$ pour $x > 0$, et $c(0,0) = C_0$ (surface) ;
- **Conditions aux limites** : en $x = 0$ (surface au contact de l'air), $c(0,t) = C_0$ ; en $x = L_{max}$ (géotextile), flux nul donc $\partial c/\partial x = 0$, discrétisé par $c_{i,N_x-1} = c_{i,N_x-2}$.

```python
for i in range(N_T):
    C_CO2[i,0] = C0            # Instruction 2
```

Les zéros de Q26 imposent déjà la condition initiale dans la dalle. Au fond, il faut recopier l'avant-dernière colonne dans la dernière **après chaque mise à jour des points intérieurs** (Q33).

### Q28
#### Solution
Les extrémités sont incluses. Il y a donc $N_x-1$ intervalles sur 20 cm et $N_T-1$ intervalles sur 100 jours.

```python
dx = L_max/(N_x - 1)    # Instruction 3.a, 20/49 cm
dt = T_max/(N_T - 1)    # Instruction 3.b, 100/999 jour
```

### Q29
#### Solution
**a.** Taylor-Young à l'ordre 1 en $t$ :

$$c(x,t+dt) = c(x,t) + dt\,\frac{\partial c}{\partial t}(x,t) + o(dt)$$

**b.** Taylor-Young à l'ordre 2 en $x$ (point $x+dx$) :

$$c(x+dx,t) = c(x,t) + dx\,\frac{\partial c}{\partial x}(x,t) + \frac{dx^2}{2}\,\frac{\partial^2 c}{\partial x^2}(x,t) + o(dx^2)$$

**c.** De même au point $x-dx$ :

$$c(x-dx,t) = c(x,t) - dx\,\frac{\partial c}{\partial x}(x,t) + \frac{dx^2}{2}\,\frac{\partial^2 c}{\partial x^2}(x,t) + o(dx^2)$$

### Q30
#### Solution
**a.** D'après Q29a, au premier ordre :

$$\frac{\partial c}{\partial t}(x,t) \approx \frac{c(x,t+dt)-c(x,t)}{dt}$$

**b.** En additionnant Q29b et Q29c (les dérivées premières se compensent) :

$$\frac{\partial^2 c}{\partial x^2}(x,t) \approx \frac{c(x+dx,t)-2c(x,t)+c(x-dx,t)}{dx^2}$$

### Q31
#### Solution
Avec la notation $c_{i,j} = c(x_j,t_i)$, $x_j = j\,dx$, $t_i = i\,dt$ :

$$\frac{\partial c}{\partial t}(x_j,t_i) \approx \frac{c_{i+1,j}-c_{i,j}}{dt}$$

$$\frac{\partial^2 c}{\partial x^2}(x_j,t_i) \approx \frac{c_{i,j+1}-2c_{i,j}+c_{i,j-1}}{dx^2}$$

### Q32
#### Solution
**a.** En injectant Q31 dans l'équation (7) :

$$\Phi(1-S+\alpha S)\,\frac{c_{i+1,j}-c_{i,j}}{dt} + k_2\alpha\,c_{i,j} = D_{\mathrm{CO_2}}\,\frac{c_{i,j+1}-2c_{i,j}+c_{i,j-1}}{dx^2}$$

d'où la relation de récurrence (9) $A\,c_{i+1,j} = B\,c_{i,j} + C\,c_{i,j-1} + D\,c_{i,j+1}$ avec :

$$A = \Phi(1-S+\alpha S)$$

$$B = A - dt\,k_2\alpha - 2\,dt\,\frac{D_{\mathrm{CO_2}}}{dx^2}$$

$$C = dt\,\frac{D_{\mathrm{CO_2}}}{dx^2}$$

$$D = dt\,\frac{D_{\mathrm{CO_2}}}{dx^2}$$

Valeurs numériques : $A = 5{,}15\times10^{-4}$, $C = D \approx 2{,}39\times10^{-4}$, $B \approx 3{,}66\times10^{-5}$.

**b.** Instruction 4 (définition des coefficients avant les boucles) :

```python
A = Phi*(1 - S + Alpha*S)
B = A - dt*k2*Alpha - 2*dt*D_CO2/dx**2
C = dt*D_CO2/dx**2
D = dt*D_CO2/dx**2
```

### Q33
#### Solution
Instruction 5 (schéma d'Euler explicite) :

```python
for i in range(N_T - 1):
    for j in range(1, N_x - 1):
        # Instruction 5, calcul au point intérieur j
        C_CO2[i+1,j] = (B*C_CO2[i,j] + C*C_CO2[i,j-1] + D*C_CO2[i,j+1])/A
    # Flux nul au niveau du géotextile (Q27)
    C_CO2[i+1,N_x-1] = C_CO2[i+1,N_x-2]
```

### Q34
#### Solution
À chaque instant, on parcourt les profondeurs depuis la surface et on retient le **premier point strictement sous le seuil**. Si le seuil n'est atteint nulle part, on trouve 0 dès la surface. Si toute la dalle a atteint ou dépassé le seuil, on borne la profondeur à $L_{\max}$ pour éviter un retour artificiel à 0.

```python
def C_seuil(C, Vseuil):
    Res = np.zeros(N_T)                    # Instruction 6.a
    for i in range(N_T):                   # Instruction 6.b
        for j in range(N_x):               # Instruction 6.c
            if C[i,j] < Vseuil or j == N_x - 1:  # Instruction 6.d
                Res[i] = j*dx              # Instruction 6.e
                break
    return Res
```

### Q35
#### Solution
Sur la figure 5, l'horizontale à 15 cm coupe la marche qui fait passer le front d'environ 14,7 à 15,1 cm, entre 60 et 80 jours. Le risque de carbonatation au voisinage de l'armature apparaît donc **vers le 69ᵉ jour** (environ 70 jours).

### Q36
#### Solution
Le seuil de 4 × 10⁻⁴ mol/L imposé ici porte sur la concentration de CO₂ gazeux. La Q12 donnait une fraction molaire d'équilibre, sans dimension.

Lorsque le premier point sous le seuil est d'indice $j>0$, le front se situe entre $(j-1)\,dx$ et $j\,dx$. Pour retrouver la **figure 5**, on trace le côté carbonaté de cet intervalle, soit un pas avant la profondeur de Q34. Au fond, la dernière colonne recopie la précédente. Le dernier point intérieur explique ainsi le plateau à $(N_x-2)\,dx \approx 19{,}6$ cm.

```python
LT, Front = np.linspace(0, T_max, N_T), C_seuil(C_CO2, 4e-4)  # 7.a
for i in range(N_T):
    Front[i] = max(0, Front[i] - dx)         # côté carbonaté, figure 5
plt.plot(LT, Front, '-r')                   # 7.b, rouge continu
plt.xlabel('temps (jours)')                 # 7.c
plt.ylabel('Profondeur (cm)')               # 7.d
plt.title('Profondeur de carbonatation')    # 7.e
plt.show()
```

## Partie III — Oxydation des armatures

**III.1 — Oxydation de l'armature**

### Q37
#### Solution
Demi-équation d'oxydation (anode) :

$$\mathrm{Fe\,(s) \rightarrow Fe^{2+}\,(aq) + 2\,e^-}$$

Demi-équation de réduction (cathode) :

$$\mathrm{O_2\,(g) + 2\,H_2O\,(l) + 4\,e^- \rightarrow 4\,HO^-\,(aq)}$$

Formation du précipité à la surface de l'acier :

$$\mathrm{Fe^{2+}\,(aq) + 2\,HO^-\,(aq) \rightarrow Fe(OH)_2\,(s)}$$

Bilan (en multipliant la première demi-équation par 2) : $\mathrm{2\,Fe + O_2 + 2\,H_2O \rightarrow 2\,Fe(OH)_2}$.

### Q38
#### Solution
Le nombre d'oxydation du fer augmente avec le potentiel, de 0 à +II puis +III. À nombre d'oxydation fixé, un pH croissant favorise la précipitation de l'hydroxyde. On obtient le schéma suivant d'après la figure 7.

```text
 E (V)  ↑
  1,5   │         │
        │  Fe³⁺   │
        │         │               Fe(OH)₃
  0,77  ├─────────┘
        │          ╲
        │            ╲
        │              ╲
        │                ╲
        │                  ╲
        │                    ╲
        │                      ╲
  0     │    Fe²⁺               ╲
        │                         ╲
        │                           ╲
 −0,32  │                            ┌────╲
        │                            │     ─────╲
        │                            │           ─────╲
 −0,60  ├────────────────────────────┴────╲   Fe(OH)₂  ─
        │                                  ─────╲
        │            Fe                          ─────╲
 −0,95  │                                              ─
        └─────────┬──────────────────┬─────────────────┬──→ pH
        0        3,3                9,5               15
```

Les verticales vers pH 3,3 et 9,5 séparent respectivement les formes dissoute et solide du fer(III) et du fer(II). Les deux horizontales sont à environ $+0{,}77$ V et $-0{,}60$ V. À pH 9,5, les deux obliques parallèles partent d'environ $-0{,}32$ V et $-0{,}60$ V.

### Q39
#### Solution
- **Béton sain** ($pH \approx 13$, $E \in [-0{,}2; 0{,}3]$ V) : le point $(pH, E)$ tombe dans le domaine de **passivation** ($\mathrm{Fe(OH)_3}$) : le fer est protégé par sa couche passive.
- **Béton carbonaté** ($pH \approx 9$, $E \approx -0{,}5$ V) : le point tombe dans le domaine de **corrosion** ($\mathrm{Fe^{2+}}$) : la passivation est rompue, le fer s'oxyde activement.

### Q40
#### Solution
La stœchiométrie Fe → Fe(OH)₂ est 1:1 : pour $n$ mol de fer oxydées, le volume de fer consommé et le volume d'oxyde formé valent

$$V_{\mathrm{Fe}} = \frac{n\,M_{\mathrm{Fe}}}{\rho_1}$$

$$V_{\mathrm{ox}} = \frac{n\,M_{\mathrm{Fe(OH)_2}}}{\rho_2}$$

d'où :

$$\boxed{\delta V = V_{\mathrm{ox}} - V_{\mathrm{Fe}} = n\left(\frac{M_{\mathrm{Fe(OH)_2}}}{\rho_2} - \frac{M_{\mathrm{Fe}}}{\rho_1}\right)}$$

soit, relativement au volume de fer consommé :

$$\frac{\delta V}{V_{\mathrm{Fe}}} = \frac{M_{\mathrm{Fe(OH)_2}}\,\rho_1}{M_{\mathrm{Fe}}\,\rho_2} - 1$$

Avec les valeurs usuelles ($M_{\mathrm{Fe}} = 55{,}85$ g/mol, $M_{\mathrm{Fe(OH)_2}} = 89{,}86$ g/mol, $\rho_1 \approx 7{,}9$ g/cm³, $\rho_2 \approx 3{,}4$ g/cm³), le volume de l'oxyde est environ $3{,}7$ fois le volume de fer consommé : forte expansion, responsable de l'écaillage du béton.

### Q41
#### Solution
**a.** Loi de Faraday avec $z = 2$ (ion $\mathrm{Fe^{2+}}$) : $m(t) = \dfrac{M\,I\,t}{z\,F}$, donc le volume d'oxyde formé :

$$V_{\mathrm{ox}}(t) = \frac{m(t)}{\rho_2}$$

$$\boxed{V_{\mathrm{ox}}(t) = \frac{M\,I\,t}{z\,F\,\rho_2}}$$

**b.** Pour exprimer le volume formé à l'aide des seuls paramètres géométriques demandés, on néglige le recul du métal. L'hydroxyde occupe alors la couronne de longueur $L$ comprise entre les rayons $r_s$ et $r(t)$.

$$\boxed{V_{\mathrm{ox}}(t) = \pi\,L\left(r(t)^2 - r_s^2\right)}$$

**c.** En égalant **a** et **b** :

$$\pi L\left(r(t)^2 - r_s^2\right) = \frac{M\,I\,t}{z\,F\,\rho_2}$$

$$r(t)^2 = r_s^2 + \frac{M\,I}{\pi\,L\,z\,F\,\rho_2}\,t$$

$$\boxed{r(t) = K_r\sqrt{t + t_0}}$$

avec :

$$K_r = \sqrt{\frac{M\,I}{\pi\,L\,z\,F\,\rho_2}}$$

$$t_0 = \frac{\pi\,L\,r_s^2\,z\,F\,\rho_2}{M\,I}$$

$$t_0 = \frac{r_s^2}{K_r^2}$$

Si l'on tient compte du fer consommé comme en Q40, la couronne extérieure mesure le **gain net** de volume $\delta V = \pi L(r(t)^2-r_s^2)$. En remplaçant $n$ par $It/(zF)$ dans la formule de Q40, on retrouve la même loi pour le rayon, avec $t_0=r_s^2/K_r^2$ et

$$K_r^2 = \frac{I}{\pi L zF}\left(\frac{M}{\rho_2}-\frac{M_{\mathrm{Fe}}}{\rho_1}\right)$$

La section $\pi r(t)^2$ croît linéairement en $t$, conformément à la loi de Faraday.

**III.2 — Validation numérique**

### Q42
#### Solution
On retient les huit voisins, diagonales comprises, pour inclure les pixels de la figure 9 qui touchent le blanc par un sommet. Il suffit qu'une des trois lignes du voisinage contienne un 1, car le pixel central vaut 0. On borne les indices pour ne jamais lire le bord opposé ou sortir du tableau.

```python
Np = len(image)
Contour = []                                     # 1
for i in range(Np):                              # 2
    for j in range(Np):                          # 3
        I = image[i,j]
        debut = max(0, j-1)
        fin = min(Np, j+2)                       # borne exclue
        if I == 0 and (                          # 4
            (i > 0 and 1 in image[i-1, debut:fin])
            or 1 in image[i, debut:fin]
            or (i+1 < Np and 1 in image[i+1, debut:fin])
        ):
            Contour.append([i,j])                # 5
```

### Q43
#### Solution
Distance euclidienne entre deux points du contour :

```python
from math import sqrt

def Distance(CoordA, CoordB):
    return sqrt((CoordA[0]-CoordB[0])**2 + (CoordA[1]-CoordB[1])**2)
```

### Q44
#### Solution
On initialise le diamètre à 0 avant de parcourir les couples de points du contour :

```python
Diametre = 0
```

### Q45
#### Solution
Le diamètre est la plus grande distance entre deux points distincts du contour. Les distances d'un point à lui-même sont nulles et ne modifient pas ce maximum.

```python
Diametre = 0
for A in Contour:
    for B in Contour:
        d = Distance(A, B)
        if d > Diametre:
            Diametre = d
```

## Bilan

- **Partie I (acidification)** : loi de Dalton $p_{\mathrm{CO_2}} = x_{\mathrm{CO_2}}p_{\mathrm{air}}$ ; dissolution + hydratation : $[\mathrm{H_2CO_3}] = H\,x_{\mathrm{CO_2}}p_{\mathrm{air}}$ avec $H = K_{hyd}K_dc^0/p^0$.
  - Couples acide-base ($pK_{a1} = 6{,}4$, $pK_{a2} = 10{,}3$, $K_1 = 10^{7{,}6}$, $K_2 = 10^{3{,}7}$) ; solubilités $K_p = 10^{-5}$, $K_c = 10^{-8{,}4}$.
  - Équilibre global $[\mathrm{H_2CO_3}] = c^0K_c/(K_1K_2K_p) = 10^{-14{,}7}$ mol/L, seuil $x^* \approx 5\times10^{-14} \ll 0{,}04\,\%$ donc **risque de carbonatation à l'air ambiant**.
  - Électroneutralité → équation (2), résolue par Newton en Python ($x = [\mathrm{HO^-}]$, $x \approx 2{,}71\times10^{-2}$ mol/L), d'où $pH = 12{,}4$ et $\mathrm{CO_3^{2-}}$ prédominant.
- **Partie II (front de carbonatation)** : loi de Fick $\vec{j} = -D\,\vec{\nabla}C$ ; bilan carbone (5) ; cinétique $k_1 \ll k_2$ : $[\mathrm{CO_2\,(g)}] = c_0e^{-k_1t}$, $[\mathrm{H_2CO_3}] \approx \alpha[\mathrm{CO_2\,(g)}]$ avec $\alpha = k_1/(k_2-k_1)$ pour $t \gg 1/k_2$.
  - Équation de transport (7) ; différences finies (Taylor-Young, décentrage en temps et centrage en espace) : $A = \Phi(1-S+\alpha S)$, $B = A - dt\,k_2\alpha - 2dt\,D_{\mathrm{CO_2}}/dx^2$, $C = D = dt\,D_{\mathrm{CO_2}}/dx^2$, récurrence $Ac_{i+1,j} = Bc_{i,j} + Cc_{i,j-1} + Dc_{i,j+1}$.
  - `C_seuil` et tracé du front ; le front atteint 15 cm vers 69 jours (figure 5).
- **Partie III (oxydation)** : $\mathrm{Fe \rightarrow Fe^{2+} + 2e^-}$, $\mathrm{O_2 + 2H_2O + 4e^- \rightarrow 4HO^-}$, $\mathrm{Fe^{2+} + 2HO^- \rightarrow Fe(OH)_2}$ ; Pourbaix : béton sain (pH 13) → passivation, béton carbonaté (pH 9, E ≈ −0,5 V) → corrosion ; $\delta V = n(M_{\mathrm{Fe(OH)_2}}/\rho_2 - M_{\mathrm{Fe}}/\rho_1)$ (volume × ≈ 3,7) ; loi de Faraday $V_{\mathrm{ox}} = MIt/(zF\rho_2)$ et $r(t) = K_r\sqrt{t+t_0}$ ; traitement d'image : contour des pixels noirs voisins d'un blanc, diamètre = plus grande distance euclidienne.

**Unités de la simulation.** D'après l'épaisseur de la dalle et les axes de la figure 5, on exprime $dx$ en cm, $dt$ en jours et $D_{\mathrm{CO_2}}$ en cm²/jour. Si `k2` est exprimé en j⁻¹, le produit `k2 * T_max` vaut seulement 3 × 10⁻⁵. Le transitoire de Q23 ne serait donc pas achevé au bout de 100 jours. La simulation applique l'équation (7) dès le départ comme le demande le sujet.
