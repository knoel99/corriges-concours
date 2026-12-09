# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Modélisation de systèmes physiques ou chimiques du concours CCINP, filière TPC, session 2025 (TPC7MO, durée 4 h, calculatrices interdites). Sujet de 16 pages : trois parties indépendantes et deux annexes (annexe 1 : rappels Python numpy/matplotlib ; annexe 2 : algorithme de Newton), 45 questions. Les bibliothèques numpy et matplotlib sont supposées chargées.

Thème : **impact de la carbonatation atmosphérique d'un béton sur son intégrité structurelle** (dalle de béton armé de 20 cm d'épaisseur) :

- **Partie I — Acidification du milieu** (Q1–Q18) : dissolution du CO2 de l'air dans la solution interstitielle (loi de Dalton, loi de Henry, couples acido-basiques, produits de solubilité), puis calcul du pH par électroneutralité et résolution numérique (méthode de Newton, Python) ;
- **Partie II — Propagation du front de carbonatation** (Q19–Q36) : loi de Fick, bilan carbone, cinétique à deux réactions, équation de diffusion-réaction, schéma d'Euler explicite en différences finies, seuillage et visualisation ;
- **Partie III — Oxydation des armatures** (Q37–Q45) : demi-équations de corrosion, diagramme de Pourbaix du fer, variation de volume et loi de Faraday, puis validation numérique par traitement d'images (contour, diamètre).

**Limite de la source** : le fichier `sujet.txt` de la filière TPC ne contient que la page de garde (PDF scanné, non OCRisé) ; le texte intégral retenu est celui de la même épreuve côté PC (PC7MO 2025, épreuve identique — constaté sur la session 2019 où PCMS006 et TPCMO06 ont le même contenu). Les figures 1 à 10 sont des images sans texte : pour les questions qui s'y appuient (Q35, Q38), la méthode est donnée et la réponse déductible du texte ou du cours est indiquée, la limite étant signalée dans la revue.

## Partie I — Acidification du milieu

**I.1 — Risque de carbonatation à l'air ambiant**

### Q1
#### Solution
Loi de Dalton : la pression partielle d'un gaz dans un mélange est le produit de sa fraction molaire par la pression totale :

$$p_{\mathrm{CO_2}} = x_{\mathrm{CO_2}}\, p_{\mathrm{air}}$$

### Q2
#### Solution
Équation de dissolution : $\mathrm{CO_2(g) \rightleftharpoons CO_2(aq)}$, de constante $K_d$. Avec les activités (gaz : $p/p^0$ ; soluté : $[\,] /c^0$) :

$$K_d = \frac{[\mathrm{CO_2(aq)}]/c^0}{p_{\mathrm{CO_2}}/p^0}$$

d'où :

$$\boxed{[\mathrm{CO_2(aq)}] = K_d\, c^0\, \frac{p_{\mathrm{CO_2}}}{p^0}}$$

### Q3
#### Solution
a. Équation d'hydratation : $\mathrm{CO_2(aq) + H_2O(l) \rightleftharpoons H_2CO_3(aq)}$, de constante $K_{hyd}$.

b. À l'équilibre de cette réaction (activité de l'eau = 1) :

$$[\mathrm{H_2CO_3(aq)}] = K_{hyd}\, [\mathrm{CO_2(aq)}]$$

c. En combinant avec Q2, $[\mathrm{H_2CO_3(aq)}] = K_{hyd} K_d \frac{c^0}{p^0} p_{\mathrm{CO_2}}$, donc la constante de Henry $H$ telle que $[\mathrm{H_2CO_3(aq)}] = H\, p_{\mathrm{CO_2}}$ vaut :

$$\boxed{H = K_{hyd}\, K_d\, \frac{c^0}{p^0}}$$

### Q4
#### Solution
D'après Q1 et Q3c :

$$\boxed{[\mathrm{H_2CO_3(aq)}] = H\, x_{\mathrm{CO_2}}\, p_{\mathrm{air}}}$$

### Q5
#### Solution
En milieu basique, formation de $\mathrm{CO_3^{2-}}$ à partir du diacide en deux étapes :

$$\mathrm{H_2CO_3(aq) + OH^-(aq) \rightleftharpoons HCO_3^-(aq) + H_2O(l)}$$

$$\mathrm{HCO_3^-(aq) + OH^-(aq) \rightleftharpoons CO_3^{2-}(aq) + H_2O(l)}$$

### Q6
#### Solution
Constantes d'équilibre des deux réactions de Q5 (première : $\mathrm{H_2CO_3}$ réactif ; seconde : $\mathrm{CO_3^{2-}}$ produit) :

$$K_1 = \frac{[\mathrm{HCO_3^-}]}{[\mathrm{H_2CO_3}]\,[\mathrm{OH^-}]}$$

$$K_2 = \frac{[\mathrm{CO_3^{2-}}]}{[\mathrm{HCO_3^-}]\,[\mathrm{OH^-}]}$$

### Q7
#### Solution
Diagramme de prédominance du diacide en fonction du pH : deux frontières verticales, en pH = pKa1 = 6,4 et pH = pKa2 = 10,3 :

```text
pH :   0 -------- 6,4 -------- 10,3 -------- 14
       H2CO3    |   HCO3−    |   CO3^2−
```

- pH < 6,4 : $\mathrm{H_2CO_3}$ prédomine ;
- 6,4 < pH < 10,3 : $\mathrm{HCO_3^-}$ prédomine ;
- pH > 10,3 : $\mathrm{CO_3^{2-}}$ prédomine.

### Q8
#### Solution
Autoprotolyse de l'eau : $2\mathrm{H_2O(l) \rightleftharpoons H_3O^+(aq) + OH^-(aq)}$, de constante :

$$K_E = [\mathrm{H_3O^+}]\,[\mathrm{OH^-}] = 10^{-14}\ \text{à 25 °C}$$

### Q9
#### Solution
Dissolution de la portlandite : $\mathrm{Ca(OH)_2(s) \rightleftharpoons Ca^{2+}(aq) + 2OH^-(aq)}$, de produit de solubilité :

$$K_p = [\mathrm{Ca^{2+}}]\,[\mathrm{OH^-}]^2$$

### Q10
#### Solution
Précipitation du carbonate de calcium : $\mathrm{Ca^{2+}(aq) + CO_3^{2-}(aq) \rightleftharpoons CaCO_3(s)}$, de produit de solubilité :

$$K_c = [\mathrm{Ca^{2+}}]\,[\mathrm{CO_3^{2-}}]$$

### Q11
#### Solution
En combinant Q9, Q6 et Q10, la réaction globale $\mathrm{Ca(OH)_2(s) + H_2CO_3(aq) \rightleftharpoons CaCO_3(s) + 2H_2O(l)}$ a pour constante $K = K_p K_1 K_2/K_c$. À l'équilibre, avec les deux solides présents et l'eau en large excès : $K = 1/[\mathrm{H_2CO_3}]$, donc :

$$\boxed{[\mathrm{H_2CO_3(aq)}] = \frac{K_c}{K_1 K_2 K_p}}$$

Application numérique : $\log[\mathrm{H_2CO_3}] = \log K_c - \log K_1 - \log K_2 - \log K_p = -8{,}4 - 7{,}6 - 3{,}7 + 5 = -14{,}7$, soit :

$$\boxed{[\mathrm{H_2CO_3(aq)}] = 10^{-14{,}7} \approx 2{,}0\times 10^{-15}\ \mathrm{mol\cdot L^{-1}}}$$

### Q12
#### Solution
Seuil de carbonatation : $[\mathrm{H_2CO_3}] = H\, p_{\mathrm{CO_2}}$, d'où la pression partielle seuil :

$$p_{\mathrm{CO_2}}^* = \frac{10^{-14{,}7}}{H} = \frac{10^{-14{,}7}}{4\times 10^{-2}} \approx 5\times 10^{-14}\ \mathrm{bar}$$

$$x_{\mathrm{CO_2}}^* = \frac{p_{\mathrm{CO_2}}^*}{p_{\mathrm{air}}} \approx 5\times 10^{-14} \approx 5\times 10^{-12}\ \% \ll 0{,}04\ \%$$

**Oui, il y a risque de carbonatation à l'air ambiant.** À l'air ambiant ($x_{\mathrm{CO_2}} = 0{,}04\ \%$), $[\mathrm{H_2CO_3}] = H x_{\mathrm{CO_2}} p_{\mathrm{air}} = 4\times 10^{-2} \times 4\times 10^{-4} \times 1 = 1{,}6\times 10^{-5}\ \mathrm{mol\cdot L^{-1}} \gg 10^{-14{,}7}\ \mathrm{mol\cdot L^{-1}}$ : la portlandite précipite en $\mathrm{CaCO_3}$ dès que la concentration en acide carbonique dépasse $10^{-14{,}7}\ \mathrm{mol\cdot L^{-1}}$, ce qui est largement le cas dans l'air.

**I.2 — Calcul du pH dans la solution interstitielle**

### Q13
#### Solution
Substitutions dans l'équation d'électroneutralité (1) : $[\mathrm{H_3O^+}] = K_E/[\mathrm{OH^-}]$, $[\mathrm{Ca^{2+}}] = K_p/[\mathrm{OH^-}]^2$, $[\mathrm{CO_3^{2-}}] = K_c/[\mathrm{Ca^{2+}}] = K_c[\mathrm{OH^-}]^2/K_p$ et $[\mathrm{HCO_3^-}] = [\mathrm{CO_3^{2-}}]/(K_2[\mathrm{OH^-}]) = K_c[\mathrm{OH^-}]/(K_2 K_p)$. L'équation (1) devient l'équation (2) :

$$f([\mathrm{OH^-}]) = \frac{2K_p}{[\mathrm{OH^-}]^2} + \frac{K_E}{[\mathrm{OH^-}]} - \frac{2K_c}{K_p}[\mathrm{OH^-}]^2 - \frac{K_c}{K_2 K_p}[\mathrm{OH^-}] - [\mathrm{OH^-}] = 0$$

### Q14
#### Solution
a. $x = [\mathrm{OH^-}]$ est une concentration molaire : $x > 0$ ; usuellement $10^{-14} \le x \le 1$ (pH entre 0 et 14). La solution interstitielle du ciment étant basique, on propose par exemple pH_depart = 13.

b. `pH_depart = 13` puis `OH_depart = 10**(pH_depart - 14)` (soit $0{,}1\ \mathrm{mol\cdot L^{-1}}$, puisque $[\mathrm{OH^-}] = K_E/[\mathrm{H_3O^+}] = 10^{pH-14}$).

### Q15
#### Solution
a.

```python
def Fonction(x):
    return 2*Kp/x**2 + Ke/x - 2*Kc*x**2/Kp - Kc*x/(K2*Kp) - x
```

b. Par dérivation terme à terme :

$$f'(x) = -\frac{4K_p}{x^3} - \frac{K_E}{x^2} - \frac{4K_c}{K_p}\,x - \frac{K_c}{K_2 K_p} - 1$$

c.

```python
def Derive(x):
    return -4*Kp/x**3 - Ke/x**2 - 4*Kc*x/Kp - Kc/(K2*Kp) - 1
```

### Q16
#### Solution
```python
def Newton(g, dg, Pt, Er):
    x = Pt
    x_suiv = x - g(x)/dg(x)
    while abs(x_suiv - x) > Er:
        x = x_suiv
        x_suiv = x - g(x)/dg(x)
    return x_suiv
```

### Q17
#### Solution
```python
OH_Sol = Newton(Fonction, Derive, OH_depart, 1e-12)
```

On trouve $OH_{Sol} = 10^{-1{,}6}$ (valeur annoncée par l'énoncé ; numériquement, seuls les termes $2K_p/[\mathrm{OH^-}]^2$ et $[\mathrm{OH^-}]$ comptent, la racine exacte est $[\mathrm{OH^-}] \approx (2K_p)^{1/3} \approx 2{,}7\times 10^{-2} = 10^{-1{,}57}\ \mathrm{mol\cdot L^{-1}}$).

### Q18
#### Solution
pOH $= -\log(10^{-1{,}6}) = 1{,}6$, donc :

$$\boxed{pH = 14 - 1{,}6 = 12{,}4}$$

À pH = 12,4 > pKa2 = 10,3, **l'espèce prédominante du diacide est $\mathrm{CO_3^{2-}(aq)}$**.

## Partie II — Propagation du front de carbonatation

**II.1 — Mise en équation du problème**

### Q19
#### Solution
Première loi de Fick, cas unidirectionnel selon $x$ :

$$\vec{j}_{\mathrm{CO_2}} = -D_{\mathrm{CO_2}}\, \overrightarrow{\mathrm{grad}}\,[\mathrm{CO_2(g)}]$$

$$j_{\mathrm{CO_2},x} = -D_{\mathrm{CO_2}}\, \frac{\partial [\mathrm{CO_2(g)}]}{\partial x}$$

### Q20
#### Solution
Dans le bilan carbone (5), $N_C = \varphi(1-S)[\mathrm{CO_2(g)}] + \varphi S[\mathrm{H_2CO_3(aq)}] + N_{\mathrm{CaCO_3}(s)}$ :

- $\varphi(1-S)[\mathrm{CO_2(g)}]$ : carbone sous forme de CO2 gazeux dans les pores non saturés (fraction $\varphi(1-S)$ du volume total) ;
- $\varphi S[\mathrm{H_2CO_3(aq)}]$ : carbone dissous dans le liquide interstitiel des pores saturés (fraction $\varphi S$) ;
- $N_{\mathrm{CaCO_3}(s)}$ : carbone immobilisé dans le carbonate de calcium solide formé (colmatage des pores).

### Q21
#### Solution
La réaction (3) est d'ordre apparent 1 par rapport à $\mathrm{CO_2(g)}$ : $v = k_1[\mathrm{CO_2(g)}]$. Bilan sur $\mathrm{CO_2(g)}$ (consommé par (3)) : $d[\mathrm{CO_2(g)}]/dt = -k_1[\mathrm{CO_2(g)}]$, d'où :

$$\boxed{[\mathrm{CO_2(g)}](t) = c_0\, e^{-k_1 t}}$$

### Q22
#### Solution
Bilan sur $\mathrm{H_2CO_3}$ (produit par (3), consommé par (4)) : $d[\mathrm{H_2CO_3}]/dt = k_1[\mathrm{CO_2(g)}] - k_2[\mathrm{H_2CO_3}] = k_1 c_0 e^{-k_1 t} - k_2[\mathrm{H_2CO_3}]$. Vérification de (6) : $y(0) = 0$ et

$$y'(t) = \frac{c_0 k_1}{k_2-k_1}\left(-k_1 e^{-k_1 t} + k_2 e^{-k_2 t}\right)$$

$$k_1 c_0 e^{-k_1 t} - k_2 y(t) = \frac{c_0 k_1}{k_2-k_1}\left(-k_1 e^{-k_1 t} + k_2 e^{-k_2 t}\right) = y'(t)$$

Donc $y(t) = \dfrac{c_0 k_1}{k_2-k_1}\left(e^{-k_1 t} - e^{-k_2 t}\right)$ est bien solution de l'équation de la vitesse de formation de $\mathrm{H_2CO_3}$.

### Q23
#### Solution
Comme $k_1 \ll k_2$, dès que $t \gg 1/k_2$ on a $e^{-k_2 t} \approx 0$, donc $[\mathrm{H_2CO_3}] \approx \dfrac{k_1}{k_2-k_1} c_0 e^{-k_1 t} = \alpha\,[\mathrm{CO_2(g)}]$ avec :

$$\boxed{\alpha = \frac{k_1}{k_2-k_1} \approx \frac{k_1}{k_2}}$$

(intervalle de temps : $t \gg 1/k_2$, régime quasi stationnaire de $\mathrm{H_2CO_3(aq)}$).

### Q24
#### Solution
Réaction (4) d'ordre 1 par rapport à $\mathrm{H_2CO_3(aq)}$ : la vitesse d'apparition de $\mathrm{CaCO_3}$ vaut, d'après le bilan carbone et Q23,

$$\frac{dN_{\mathrm{CaCO_3}}}{dt} = k_2[\mathrm{H_2CO_3(aq)}] = k_2\alpha\,[\mathrm{CO_2(g)}]$$

### Q25
#### Solution
a. Équation de diffusion unidirectionnelle (seul le carbone gazeux diffuse, Q25) :

$$\frac{\partial N_C}{\partial t} = D_{\mathrm{CO_2}}\, \frac{\partial^2 [\mathrm{CO_2(g)}]}{\partial x^2}$$

b. Avec Q23, (5) s'écrit $N_C = \varphi(1-S+\alpha S)[\mathrm{CO_2(g)}] + N_{\mathrm{CaCO_3}}$ ; en dérivant par rapport au temps et avec Q24 :

$$\varphi(1-S+\alpha S)\,\frac{\partial [\mathrm{CO_2(g)}]}{\partial t} + k_2\alpha\,[\mathrm{CO_2(g)}] = D_{\mathrm{CO_2}}\,\frac{\partial^2 [\mathrm{CO_2(g)}]}{\partial x^2}$$

(équation (7) de l'énoncé).

**II.2 — Résolution numérique de l'équation de transport**

### Q26
#### Solution
Instruction 1 (tableau de $N_T$ lignes et $N_x$ colonnes, rempli de zéros) :

```python
C_CO2 = np.zeros((N_T, N_x))
```

### Q27
#### Solution
Conditions : initiale $c(x,0) = 0$ pour $x>0$ avec $c(0,0) = C_0$ ; aux limites $c(0,t) = C_0$ (surface au contact de l'air, à la concentration surfacique $C_0$) et $c(L_{max},t) = 0$ (géotextile : la dernière colonne $j = N_x-1$ reste à 0). Implémentation (Instruction 2, dans la boucle sur les temps) :

```python
C_CO2[i,0] = C0
```

### Q28
#### Solution
Instructions 3.a et 3.b :

```python
dx = L_max/(N_x-1)
dt = T_max/(N_T-1)
```

### Q29
#### Solution
Par la formule de Taylor-Young (8) :

a. au premier ordre en $t$ : $c(x,t+dt) = c(x,t) + dt\, \dfrac{\partial c}{\partial t}(x,t) + o(dt)$ ;

b. au second ordre en $x$ : $c(x+dx,t) = c(x,t) + dx\, \dfrac{\partial c}{\partial x} + \dfrac{dx^2}{2}\,\dfrac{\partial^2 c}{\partial x^2} + o(dx^2)$ ;

c. $c(x-dx,t) = c(x,t) - dx\, \dfrac{\partial c}{\partial x} + \dfrac{dx^2}{2}\,\dfrac{\partial^2 c}{\partial x^2} + o(dx^2)$.

### Q30
#### Solution
a. En isolant la dérivée temporelle :

$$\frac{\partial c}{\partial t}(x,t) \approx \frac{c(x,t+dt) - c(x,t)}{dt}$$

b. En additionnant Q29b et Q29c :

$$\frac{\partial^2 c}{\partial x^2}(x,t) \approx \frac{c(x+dx,t) - 2c(x,t) + c(x-dx,t)}{dx^2}$$

### Q31
#### Solution
a. Avec $c_{i,j} = c(x_j,t_i)$ :

$$\frac{\partial c}{\partial t}(x_j,t_i) \approx \frac{c_{i+1,j} - c_{i,j}}{dt}$$

b.

$$\frac{\partial^2 c}{\partial x^2}(x_j,t_i) \approx \frac{c_{i,j+1} - 2c_{i,j} + c_{i,j-1}}{dx^2}$$

### Q32
#### Solution
a. En injectant Q31 dans (7), avec $M = \varphi(1-S+\alpha S)$ :

$$A\, c_{i+1,j} = B\, c_{i,j} + C\, c_{i,j-1} + D\, c_{i,j+1}$$

avec :

$$A = \frac{M}{dt}$$

$$B = \frac{M}{dt} + \frac{2D_{\mathrm{CO_2}}}{dx^2} - k_2\alpha$$

$$C = \frac{D_{\mathrm{CO_2}}}{dx^2}$$

$$D = \frac{D_{\mathrm{CO_2}}}{dx^2}$$

b. Instruction 4 :

```python
A = Phi*(1 - S + Alpha*S)/dt
B = Phi*(1 - S + Alpha*S)/dt + 2*D_CO2/dx**2 - k2*Alpha
C = D_CO2/dx**2
D = D_CO2/dx**2
```

### Q33
#### Solution
Instruction 5 (schéma d'Euler explicite) :

```python
C_CO2[i+1,j] = (B*C_CO2[i,j] + C*C_CO2[i,j-1] + D*C_CO2[i,j+1])/A
```

### Q34
#### Solution
Instructions 6 (fonction `C_seuil`) :

```python
Res = np.zeros(N_T)        # 6.a : profondeur 0 si le seuil n'est jamais atteint
for i in range(N_T):       # 6.b : parcours des temps (lignes)
    for j in range(N_x):   # 6.c : parcours des profondeurs (colonnes)
        if C[i,j] < Vseuil:    # 6.d : concentration passée sous le seuil
            Res[i] = j*dx      # 6.e : profondeur du front à l'instant i
            break
```

### Q35
#### Solution
Sur la figure 5 (profondeur du front de carbonatation en fonction du temps), on lit l'abscisse du point où la courbe atteint 15 cm (profondeur de l'armature) : c'est l'instant à partir duquel la concentration en $\mathrm{CO_2(g)}$ devient inférieure au seuil $V_{seuil} = 4\times 10^{-4}\ \mathrm{mol\cdot L^{-1}}$ au-delà de 15 cm, c'est-à-dire l'apparition du risque de carbonatation aux alentours de l'armature. (La figure 5 est une image non OCRisée : la réponse est une lecture graphique sur le document du sujet ; limite signalée dans la revue.)

### Q36
#### Solution
a. `LT, Front = np.linspace(0, T_max, N_T), C_seuil(C_CO2, 4*10**(-4))` (LT : temps de 0 à 100 jours, $N_T$ échantillons ; Front : profondeurs du front pour le seuil $4\times 10^{-4}\ \mathrm{mol\cdot L^{-1}}$) ;

b. `plt.plot(LT, Front, '-r')` (rouge, continu) ;

c. `plt.xlabel('Temps (jours)')` ;

d. `plt.ylabel('Profondeur de carbonatation (cm)')` ;

e. `plt.title('Profondeur de carbonatation')`.

## Partie III — Oxydation des armatures

**III.1 — Oxydation de l'armature**

### Q37
#### Solution
- Oxydation anodique : $\mathrm{Fe(s) \rightarrow Fe^{2+}(aq) + 2e^-}$
- Réduction cathodique : $\mathrm{O_2(g) + 2H_2O(l) + 4e^- \rightarrow 4OH^-(aq)}$
- Formation du précipité : $\mathrm{Fe^{2+}(aq) + 2OH^-(aq) \rightarrow Fe(OH)_2(s)}$

Bilan : $2\mathrm{Fe(s) + O_2(g) + 2H_2O(l) \rightarrow 2Fe(OH)_2(s)}$.

### Q38
#### Solution
On reproduit sur la copie le diagramme de Pourbaix du fer fourni (figure 7, axes pH / E en V/ESH) et on y place les espèces dans leurs domaines usuels : **Fe** en bas à gauche (immunité), **Fe²⁺** à gauche au centre (corrosion), **Fe³⁺** en haut à gauche, **Fe(OH)₂** au centre à droite et **Fe(OH)₃** en haut à droite (passivation). La frontière Fe/Fe²⁺ est verticale, à $E \approx -0{,}44$ V/ESH (indépendante du pH). (Figure 7 = image non OCRisée : placement standard du cours ; limite signalée dans la revue.)

### Q39
#### Solution
- **Béton sain** (pH ≈ 13, E entre −0,2 et 0,3 V) : le point (pH, E) tombe dans le domaine de passivation (Fe(OH)₂ / oxydes de fer) → le fer est protégé, **pas de corrosion**.
- **Béton carbonaté** (pH ≈ 9, E ≈ −0,5 V) : le point tombe dans le domaine de **Fe²⁺** → **corrosion active** de l'armature.

### Q40
#### Solution
Pour un volume $V_1$ de fer consommé : masse $m = \rho_1 V_1$, quantité de matière $n = m/M_1$ ; il se forme $n$ moles de $\mathrm{Fe(OH)_2}$, de volume $V_2 = n M_2/\rho_2$. La variation de volume induite est :

$$\boxed{\delta V = V_2 - V_1 = V_1\left(\frac{\rho_1 M_2}{\rho_2 M_1} - 1\right)}$$

(A.N. avec les valeurs usuelles $M_1 = 55{,}85$ g/mol, $M_2 = 89{,}85$ g/mol, $\rho_1 = 7{,}87$ g/cm³, $\rho_2 = 3{,}4$ g/cm³ : $\delta V \approx 2{,}7\, V_1$, l'hydroxyde occupe environ 3,7 fois le volume du fer consommé.)

### Q41
#### Solution
a. Loi de Faraday (11) : $m(t) = \dfrac{I M t}{F z}$, d'où le volume d'oxyde formé :

$$V_{oxyde}(t) = \frac{m(t)}{\rho_2} = \frac{I M t}{F z \rho_2}$$

b. L'ossature étant un cylindre de longueur $L$, de rayon sain $r_s$ et de rayon oxydé $r(t)$ :

$$V_{oxyde} = \pi L\left(r(t)^2 - r_s^2\right)$$

c. En égalant a et b : $\pi L(r(t)^2 - r_s^2) = \dfrac{I M t}{F z \rho_2}$, soit $r(t)^2 = r_s^2 + \dfrac{I M}{\pi L F z \rho_2}\, t$, que l'énoncé met sous la forme $r(t) = K_r\sqrt{t} + r_0$ :

$$\boxed{K_r = \sqrt{\frac{I M}{\pi L F z \rho_2}}}$$

$$\boxed{r_0 = r_s}$$

**III.2 — Validation numérique**

### Q42
#### Solution
```python
Contour = []                                                            # Instruction 1
for i in range(1, Npx-1):                                               # Instruction 2
    for j in range(1, Npx-1):                                           # Instruction 3
        I = image[i,j]
        if I==0 and (image[i-1,j]==1 or image[i+1,j]==1
                     or image[i,j-1]==1 or image[i,j+1]==1):            # Instruction 4
            Contour.append([i,j])                                       # Instruction 5
```

(Le contour est l'ensemble des pixels noirs — valeur 0 — ayant au moins un voisin blanc — valeur 1.)

### Q43
#### Solution
```python
def Distance(CoordA, CoordB):
    return ((CoordA[0]-CoordB[0])**2 + (CoordA[1]-CoordB[1])**2)**0.5
```

### Q44
#### Solution
`D = 0` (le diamètre est une distance, positive ; on initialise à 0 avant de parcourir les paires de points du contour).

### Q45
#### Solution
```python
for A in Contour:
    for B in Contour:
        if Distance(A, B) > D:
            D = Distance(A, B)
```

Le diamètre de l'armature est la plus grande distance euclidienne entre deux points distincts du contour.

## Bilan

- **Partie I (acidification)** : loi de Dalton ($p_{\mathrm{CO_2}} = x_{\mathrm{CO_2}} p_{\mathrm{air}}$) et loi de Henry généralisée ($[\mathrm{H_2CO_3}] = H x_{\mathrm{CO_2}} p_{\mathrm{air}}$, $H = K_{hyd}K_d c^0/p^0$) ; constantes des réactions en milieu basique ($K_1 = K_{a1}/K_E$, $K_2 = K_{a2}/K_E$, cohérentes avec pKa1 = 6,4 et pKa2 = 10,3) ; combinaison des équilibres (Kp, K1, K2, Kc) → seuil $[\mathrm{H_2CO_3}] = K_c/(K_1K_2K_p) = 10^{-14{,}7}\ \mathrm{mol\cdot L^{-1}}$, soit $x_{\mathrm{CO_2}}^* \approx 5\times 10^{-12}\ \% \ll 0{,}04\ \%$ : **risque de carbonatation à l'air ambiant** ; électroneutralité (1) + équilibres → équation (2) en $[\mathrm{OH^-}]$, résolue par la méthode de Newton (Q14–Q17) : $[\mathrm{OH^-}] = 10^{-1{,}6}$, **pH = 12,4**, espèce prédominante $\mathrm{CO_3^{2-}}$ (Q18).
- **Partie II (diffusion-réaction)** : loi de Fick (Q19) ; bilan carbone (5) interprété (Q20) ; deux réactions totales, $k_1 \ll k_2$ → $[\mathrm{CO_2(g)}] = c_0 e^{-k_1 t}$, solution (6) pour $\mathrm{H_2CO_3}$, régime quasi stationnaire $\alpha = k_1/(k_2-k_1)$ (Q21–Q23) ; équation de transport (7) (Q25) ; discrétisation par Taylor-Young et différences finies (Q29–Q31), schéma d'Euler explicite (9) de coefficients $A = M/dt$, $B = M/dt + 2D/dx^2 - k_2\alpha$, $C = D = D/dx^2$ (Q32–Q33) ; fonction de seuillage `C_seuil` (Q34) ; lecture du front sur la figure 5 (Q35) ; tracé matplotlib (Q36).
- **Partie III (corrosion)** : demi-équations anodique/cathodique et précipitation de Fe(OH)₂ (Q37) ; Pourbaix : béton sain → passivation, béton carbonaté → corrosion Fe²⁺ (Q38–Q39) ; expansion $\delta V = V_1(\rho_1 M_2/(\rho_2 M_1) - 1) \approx 2{,}7\, V_1$ (Q40) ; loi de Faraday $V_{oxyde} = IMt/(Fz\rho_2)$ et $r(t) = K_r\sqrt{t} + r_0$ avec $K_r = \sqrt{IM/(\pi L F z \rho_2)}$, $r_0 = r_s$ (Q41) ; traitement d'image : contour = pixels noirs avec au moins un voisin blanc, diamètre = plus grande distance euclidienne du contour (Q42–Q45).
- **Pré-requis à revoir** : acido-basicité (pKa, diagrammes de prédominance), produits de solubilité, loi de Henry, électroneutralité et méthode de Newton, diffusion (loi de Fick, équation de diffusion-réaction), schémas numériques (Taylor-Young, différences finies, Euler explicite), électrochimie (diagramme de Pourbaix, loi de Faraday), Python (numpy, matplotlib).
- **Limites** : questions appuyées sur des images non OCRisées (figures 1 à 10, notamment figure 5 pour Q35 et figure 7 pour Q38) traitées par la méthode ; l'équation (2) et la formule de Q41c, partiellement lisibles dans l'extraction texte, ont été reconstruites à partir de l'énoncé (voir revue).
