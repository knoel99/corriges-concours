# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Modélisation de systèmes physiques ou chimiques du concours CCINP, filière TPC, session 2025 (TPC7MO, durée 4 h, **calculatrices interdites** — mais Python est utilisable : les bibliothèques numpy et matplotlib sont supposées chargées). Sujet de 16 pages : **trois parties indépendantes** et deux annexes (annexe 1 : rappels des commandes numpy/matplotlib ; annexe 2 : algorithme de Newton), **45 questions** (certaines à sous-parties a, b, c).

**Thème** : la carbonatation atmosphérique d'une dalle de béton armé de 20 cm et ses conséquences sur l'armature métallique.

- **Partie I — Acidification du milieu (Q1–Q18)** : chimie des solutions aqueuses (loi de Dalton, loi de Henry, couples acido-basiques du système CO2/eau, produits de solubilité de Ca(OH)₂ et CaCO₃), puis détermination du pH de la solution interstitielle par électroneutralité et **résolution numérique d'une équation scalaire par la méthode de Newton** (Q13–Q17) ;
- **Partie II — Propagation du front de carbonatation (Q19–Q36)** : modélisation (loi de Fick, bilan de matière sur l'élément carbone, cinétique à deux réactions totales) puis **résolution numérique d'une EDP de diffusion-réaction par différences finies et schéma d'Euler explicite** (Q26–Q36), avec seuillage et tracé de la courbe du front ;
- **Partie III — Oxydation des armatures (Q37–Q45)** : électrochimie (demi-équations, diagramme de Pourbaix du fer, loi de Faraday) puis **traitement d'image élémentaire** (détection de contour, diamètre par distance maximale).

**Difficulté et gestion du temps** : 4 h pour 45 questions, soit environ 5 minutes par question. Les parties I et II sont très liées (les constantes de la partie I servent de seuil en partie II) ; la partie III est indépendante. **Questions rapides à ne pas manquer** : Q1–Q4 (Henry), Q7–Q10 (définitions), Q11–Q12 (calcul), Q18–Q19, Q21, Q26–Q28, Q30–Q33 (code), Q37, Q39–Q40, Q42–Q45 (code image). Les questions de code (Q14–Q17, Q26–Q36, Q42–Q45) se préparent au brouillon sur le sujet même.

**Limite de la source** : le `sujet.txt` TPC ne contient que la page de garde (PDF scanné non OCRisé) ; le texte intégral retenu est celui de la même épreuve côté PC (PC7MO 2025, épreuve identique, constaté sur 2019). Les figures 1 à 10 sont des images : pour Q35 (lecture sur la figure 5) et Q38 (diagramme de Pourbaix, figure 7), la méthode est donnée et la limite signalée dans la revue.

## Partie I — Acidification du milieu

Cette partie enchaîne la dissolution du CO2 atmosphérique dans la solution interstitielle du béton (I.1) et le calcul du pH résultant (I.2). **Rappels de cours** : loi de Dalton ($p_i = x_i p_{tot}$) ; loi de Henry (à saturation, $p_{soluté} \propto [soluté]$) ; constante d'équilibre d'une réaction en solution aqueuse avec activités ($p/p^0$ pour les gaz, $[\,]/c^0$ pour les solutés, activité 1 pour l'eau et les solides) ; pKa et diagramme de prédominance (frontière verticale à pH = pKa) ; produit de solubilité d'un solide ionique ; électroneutralité d'une solution ; méthode de Newton (annexe 2) : $x_{i+1} = x_i - f(x_i)/f'(x_i)$ tant que $|x_{i+1}-x_i| > $ erreur.

**I.1 — Risque de carbonatation à l'air ambiant**

### Q1
> [!INDICATION]
> Un gaz dans un mélange parfait exerce une pression partielle proportionnelle à sa fraction molaire (loi de Dalton).

#### Solution
Loi de Dalton :

$$p_{\mathrm{CO_2}} = x_{\mathrm{CO_2}}\, p_{\mathrm{air}}$$

### Q2
> [!INDICATION]
> Écrire l'équation de dissolution avec sa constante Kd exprimée avec les activités usuelles (p/p° pour le gaz, [ ]/c° pour le soluté).

#### Solution
$\mathrm{CO_2(g) \rightleftharpoons CO_2(aq)}$ ;

$$K_d = \frac{[\mathrm{CO_2(aq)}]/c^0}{p_{\mathrm{CO_2}}/p^0}$$

d'où :

$$\boxed{[\mathrm{CO_2(aq)}] = K_d\, c^0\, \frac{p_{\mathrm{CO_2}}}{p^0}}$$

### Q3
> [!INDICATION]
> a. Le CO2 dissous s'hydrate en acide carbonique. b. Exprimer [H2CO3] via Khyd. c. Chaîner avec Q2 pour faire apparaître pCO2 : identifier H.

#### Solution
a. $\mathrm{CO_2(aq) + H_2O(l) \rightleftharpoons H_2CO_3(aq)}$, constante $K_{hyd}$.

b. $[\mathrm{H_2CO_3(aq)}] = K_{hyd}\, [\mathrm{CO_2(aq)}]$.

c. En combinant avec Q2 : $[\mathrm{H_2CO_3(aq)}] = K_{hyd} K_d \frac{c^0}{p^0} p_{\mathrm{CO_2}}$, donc :

$$\boxed{H = K_{hyd}\, K_d\, \frac{c^0}{p^0}}$$

### Q4
> [!INDICATION]
> Substituer l'expression de pCO2 de Q1 dans le résultat de Q3c.

#### Solution
$$\boxed{[\mathrm{H_2CO_3(aq)}] = H\, x_{\mathrm{CO_2}}\, p_{\mathrm{air}}}$$

### Q5
> [!INDICATION]
> En milieu basique, ce sont les ions OH− qui réagissent avec le diacide (et non H3O+). Deux réactions successives mènent au carbonate.

#### Solution
$$\mathrm{H_2CO_3(aq) + OH^-(aq) \rightleftharpoons HCO_3^-(aq) + H_2O(l)}$$

$$\mathrm{HCO_3^-(aq) + OH^-(aq) \rightleftharpoons CO_3^{2-}(aq) + H_2O(l)}$$

### Q6
> [!INDICATION]
> K1 est la constante de la réaction où H2CO3 est réactif (première réaction de Q5) ; K2 celle où CO32− est produit (seconde). Exprimer chaque constante avec les activités.

#### Solution
$$K_1 = \frac{[\mathrm{HCO_3^-}]}{[\mathrm{H_2CO_3}]\,[\mathrm{OH^-}]}$$

$$K_2 = \frac{[\mathrm{CO_3^{2-}}]}{[\mathrm{HCO_3^-}]\,[\mathrm{OH^-}]}$$

> [!METHODE]
> Cohérence à vérifier : K1 = Ka1/KE et K2 = Ka2/KE, soit log K1 = 14 − pKa1 = 7,6 et log K2 = 14 − pKa2 = 3,7, exactement les valeurs données ensuite.

### Q7
> [!INDICATION]
> Diagramme de prédominance d'un diacide : frontières verticales aux pH = pKa. Placer les trois espèces.

#### Solution
```text
pH :   0 -------- 6,4 -------- 10,3 -------- 14
       H2CO3    |   HCO3−    |   CO3^2−
```

- pH < pKa1 = 6,4 : $\mathrm{H_2CO_3}$ prédomine ;
- 6,4 < pH < pKa2 = 10,3 : $\mathrm{HCO_3^-}$ prédomine ;
- pH > 10,3 : $\mathrm{CO_3^{2-}}$ prédomine.

### Q8
> [!INDICATION]
> Réaction d'autoprotolyse de l'eau ; sa constante Ke vaut 10−14 à 25 °C.

#### Solution
$2\mathrm{H_2O(l) \rightleftharpoons H_3O^+(aq) + OH^-(aq)}$ ;

$$K_E = [\mathrm{H_3O^+}]\,[\mathrm{OH^-}] = 10^{-14}$$

### Q9
> [!INDICATION]
> Dissolution d'un solide ionique : écrire la réaction de dissolution de la portlandite, puis Kp en fonction des concentrations ioniques.

#### Solution
$\mathrm{Ca(OH)_2(s) \rightleftharpoons Ca^{2+}(aq) + 2OH^-(aq)}$ ;

$$K_p = [\mathrm{Ca^{2+}}]\,[\mathrm{OH^-}]^2$$

### Q10
> [!INDICATION]
> Précipitation de CaCO3 : réaction entre Ca2+ et CO32− ; Kc = produit des concentrations ioniques (le solide a une activité de 1).

#### Solution
$\mathrm{Ca^{2+}(aq) + CO_3^{2-}(aq) \rightleftharpoons CaCO_3(s)}$ ;

$$K_c = [\mathrm{Ca^{2+}}]\,[\mathrm{CO_3^{2-}}]$$

### Q11
> [!INDICATION]
> Combiner Q9 + les deux réactions de Q5 + Q10 pour éliminer Ca2+, HCO3−, CO32−, OH− : il reste Ca(OH)2(s) + H2CO3 ⇌ CaCO3(s) + 2H2O. Écrire sa constante, puis l'égalité des activités à l'équilibre (solides et eau : activité 1).

#### Solution
La réaction globale a pour constante $K = K_p K_1 K_2/K_c$ ; à l'équilibre avec les deux solides présents, $K = 1/[\mathrm{H_2CO_3}]$, donc :

$$\boxed{[\mathrm{H_2CO_3(aq)}] = \frac{K_c}{K_1 K_2 K_p}}$$

Application numérique : $\log[\mathrm{H_2CO_3}] = -8{,}4 - 7{,}6 - 3{,}7 + 5 = -14{,}7$, soit :

$$\boxed{[\mathrm{H_2CO_3(aq)}] = 10^{-14{,}7} \approx 2{,}0\times 10^{-15}\ \mathrm{mol\cdot L^{-1}}}$$

### Q12
> [!INDICATION]
> Le seuil de carbonatation est atteint quand [H2CO3] égale la valeur de Q11 ; utiliser [H2CO3] = H·pCO2 puis pCO2 = xCO2·pair pour trouver le xCO2 seuil. Comparer à 0,04 %.

#### Solution
$p_{\mathrm{CO_2}}^* = \dfrac{10^{-14{,}7}}{H} = \dfrac{10^{-14{,}7}}{4\times 10^{-2}} \approx 5\times 10^{-14}\ \mathrm{bar}$ ;

$$x_{\mathrm{CO_2}}^* = \frac{p_{\mathrm{CO_2}}^*}{p_{\mathrm{air}}} \approx 5\times 10^{-14} \approx 5\times 10^{-12}\ \% \ll 0{,}04\ \%$$

**Oui, risque de carbonatation à l'air ambiant** : à $x_{\mathrm{CO_2}} = 0{,}04\ \%$, $[\mathrm{H_2CO_3}] = 1{,}6\times 10^{-5}\ \mathrm{mol\cdot L^{-1}} \gg 10^{-14{,}7}\ \mathrm{mol\cdot L^{-1}}$, la portlandite précipite en CaCO₃.

> [!PIEGE]
> Ne pas confondre la fraction molaire (0,04 % = 4×10⁻⁴) et le pourcentage ; et ne pas oublier que pair = 1 bar ici, donc xCO2 et pCO2 ont même valeur numérique en bar.

**I.2 — Calcul du pH dans la solution interstitielle**

**Rappel de cours** : électroneutralité d'une solution ; $[\mathrm{H_3O^+}] = K_E/[\mathrm{OH^-}]$ ; produit de solubilité pour exprimer $[\mathrm{Ca^{2+}}]$ ; chaînage des constantes pour exprimer les espèces carbonatées ; méthode de Newton (annexe 2) : récurrence $x_{i+1} = x_i - f(x_i)/f'(x_i)$.

### Q13
> [!INDICATION]
> Exprimer chaque espèce de (1) en fonction de [OH−] seul : [H3O+] via KE, [Ca2+] via Kp, [CO32−] via Kc et [Ca2+], [HCO3−] via K2 et [CO32−]. Porter dans (1).

#### Solution
$[\mathrm{H_3O^+}] = K_E/[\mathrm{OH^-}]$, $[\mathrm{Ca^{2+}}] = K_p/[\mathrm{OH^-}]^2$, $[\mathrm{CO_3^{2-}}] = K_c/[\mathrm{Ca^{2+}}] = K_c[\mathrm{OH^-}]^2/K_p$, $[\mathrm{HCO_3^-}] = [\mathrm{CO_3^{2-}}]/(K_2[\mathrm{OH^-}]) = K_c[\mathrm{OH^-}]/(K_2 K_p)$. L'équation (1) devient l'équation (2) :

$$f([\mathrm{OH^-}]) = \frac{2K_p}{[\mathrm{OH^-}]^2} + \frac{K_E}{[\mathrm{OH^-}]} - \frac{2K_c}{K_p}[\mathrm{OH^-}]^2 - \frac{K_c}{K_2 K_p}[\mathrm{OH^-}] - [\mathrm{OH^-}] = 0$$

Dans l'extraction texte, l'équation (2) imprimée est partiellement illisible (fractions mal alignées) ; la forme ci-dessus est celle obtenue par le chaînage des substitutions de (1).

### Q14
> [!INDICATION]
> a. x = [OH−] est une concentration : intervalle usuel [10−14, 1] (pH entre 0 et 14). Le ciment donne une solution basique : partir d'un pH de l'ordre de 13. b. [OH−] = 10(pH−14).

#### Solution
a. $x \in [10^{-14}, 1]$ (avec $x > 0$) ; valeur initiale proposée : pH_depart = 13.

b. `pH_depart = 13` ; `OH_depart = 10**(pH_depart - 14)` (soit 0,1 mol/L).

### Q15
> [!INDICATION]
> a. La fonction f est celle de l'équation (2) (constantes Kp, Ke, Kc, K2 déjà définies). b. Dériver terme à terme. c. Même dérivée dans une fonction Derive.

#### Solution
a.

```python
def Fonction(x):
    return 2*Kp/x**2 + Ke/x - 2*Kc*x**2/Kp - Kc*x/(K2*Kp) - x
```

b.

$$f'(x) = -\frac{4K_p}{x^3} - \frac{K_E}{x^2} - \frac{4K_c}{K_p}\,x - \frac{K_c}{K_2 K_p} - 1$$

c.

```python
def Derive(x):
    return -4*Kp/x**3 - Ke/x**2 - 4*Kc*x/Kp - Kc/(K2*Kp) - 1
```

### Q16
> [!INDICATION]
> Écrire la boucle de Newton générique : répéter x ← x − g(x)/dg(x) tant que l'écart |x nouveau − x ancien| dépasse Er.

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
> [!INDICATION]
> Appeler Newton avec la fonction de Q15a, sa dérivée de Q15c, le point de départ de Q14b et une précision faible (ex. 1e-12).

#### Solution
```python
OH_Sol = Newton(Fonction, Derive, OH_depart, 1e-12)
```

On trouve $OH_{Sol} = 10^{-1{,}6}$ (énoncé). Numériquement, seuls $2K_p/[\mathrm{OH^-}]^2$ et $[\mathrm{OH^-}]$ comptent : la racine est $[\mathrm{OH^-}] \approx (2K_p)^{1/3} \approx 2{,}7\times 10^{-2} = 10^{-1{,}57}\ \mathrm{mol\cdot L^{-1}}$, cohérent avec $10^{-1{,}6}$.

### Q18
> [!INDICATION]
> pH = 14 − pOH avec pOH = −log[OH−] ; conclure sur l'espèce prédominante avec le diagramme de Q7.

#### Solution
$$\boxed{pH = 14 - 1{,}6 = 12{,}4}$$

pH = 12,4 > pKa2 = 10,3 : **l'espèce prédominante du diacide est $\mathrm{CO_3^{2-}(aq)}$**.

> [!METHODE]
> Dans une solution interstitielle de ciment, le pH est fortement basique (≈ 12,5–13,5) et le carbone dissous est majoritairement sous forme CO32− : c'est ce qui permet la précipitation de CaCO3 (Q10–Q12).

#### Compléments de cours — Partie I

**Loi de Henry et dissolution d'un gaz.** À température constante et à saturation, $p_{soluté} = k_H \cdot [soluté]$ ; avec les constantes d'hydratation, on ramène tout à $[\mathrm{H_2CO_3}] = H\, p_{\mathrm{CO_2}}$ (Q3–Q4), puis à la fraction molaire dans l'air (Q1).

**Constantes en milieu basique.** Pour un acide faible, la réaction avec OH− a pour constante $K = K_a/K_E$ (Q5–Q6) : c'est pourquoi log K1 = 14 − pKa1 et log K2 = 14 − pKa2.

**Carbonatation = précipitation concurrente.** La portlandite Ca(OH)₂(s) et le CaCO₃(s) coexistent à l'équilibre quand $[\mathrm{H_2CO_3}] = K_c/(K_1K_2K_p)$ (Q11) : en dessous, CaCO₃ se redissout ; au-dessus, il précipite. Le seuil en fraction molaire de CO2 (Q12) est extrêmement bas (≈ 5×10⁻¹² %), d'où le risque à l'air ambiant.

**Électroneutralité et Newton.** Toute solution aqueuse est électriquement neutre (équation (1)) ; en y exprimant toutes les espèces en fonction de $[\mathrm{OH^-}]$ (grâce à KE, Kp, Kc, K1, K2), on obtient une équation scalaire (2) résolue par Newton (annexe 2) : $[\mathrm{OH^-}] = 10^{-1{,}6}$, pH = 12,4.

## Partie II — Propagation du front de carbonatation

Cette partie modélise la pénétration du CO2 dans le béton (II.1) puis la résout numériquement (II.2). **Rappels de cours** : première loi de Fick $\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,c$ ; équation de diffusion $\partial c/\partial t = D\,\partial^2 c/\partial x^2$ ; bilan de matière avec terme source/puit ; développement de Taylor-Young à l'ordre 2 ; discrétisation par différences finies (dérivée seconde centrée) et schéma d'Euler explicite ; boucle `for`, tableaux numpy (`np.zeros`, `np.linspace`), tracé `plt.plot`.

**II.1 — Mise en équation du problème**

### Q19
> [!INDICATION]
> Première loi de Fick vectorielle, puis projection sur x (problème unidirectionnel).

#### Solution
$$\vec{j}_{\mathrm{CO_2}} = -D_{\mathrm{CO_2}}\, \overrightarrow{\mathrm{grad}}\,[\mathrm{CO_2(g)}]$$

$$j_{\mathrm{CO_2},x} = -D_{\mathrm{CO_2}}\, \frac{\partial [\mathrm{CO_2(g)}]}{\partial x}$$

### Q20
> [!INDICATION]
> Chaque terme de (5) est une quantité de carbone par unité de volume, dans une phase différente : gaz des pores insaturés, liquide interstitiel des pores saturés, solide CaCO3.

#### Solution
- $\varphi(1-S)[\mathrm{CO_2(g)}]$ : carbone gazeux dans les pores non saturés (fraction $\varphi(1-S)$ du volume) ;
- $\varphi S[\mathrm{H_2CO_3(aq)}]$ : carbone dissous dans la solution interstitielle (pores saturés, fraction $\varphi S$) ;
- $N_{\mathrm{CaCO_3}(s)}$ : carbone immobilisé dans le CaCO₃ solide (colmatage).

### Q21
> [!INDICATION]
> Réaction (3) d'ordre 1 en CO2(g) : v = k1[CO2(g)]. Bilan sur CO2(g) consommé : d[CO2]/dt = −v. Résoudre l'équation différentielle linéaire (condition initiale c0).

#### Solution
$v = k_1[\mathrm{CO_2(g)}]$ ; $d[\mathrm{CO_2(g)}]/dt = -k_1[\mathrm{CO_2(g)}]$ ;

$$\boxed{[\mathrm{CO_2(g)}](t) = c_0\, e^{-k_1 t}}$$

### Q22
> [!INDICATION]
> Bilan sur H2CO3 : produit par (3) à k1[CO2(g)], consommé par (4) à k2[H2CO3]. Pour vérifier que (6) est solution : calculer y′(t) et k1[CO2] − k2y, comparer ; ne pas oublier y(0).

#### Solution
$d[\mathrm{H_2CO_3}]/dt = k_1 c_0 e^{-k_1 t} - k_2[\mathrm{H_2CO_3}]$. Avec (6) : $y(0) = 0$ et

$$y'(t) = \frac{c_0 k_1}{k_2-k_1}\left(-k_1 e^{-k_1 t} + k_2 e^{-k_2 t}\right) = k_1 c_0 e^{-k_1 t} - k_2 y(t)$$

(6) est bien solution.

### Q23
> [!INDICATION]
> k1 ≪ k2 : à partir de quand e−k2t est-il négligeable devant e−k1t ? Exprimer alors [H2CO3] comme un multiple de [CO2(g)].

#### Solution
Pour $t \gg 1/k_2$, $e^{-k_2 t} \approx 0$, donc $[\mathrm{H_2CO_3}] \approx \dfrac{k_1}{k_2-k_1}[\mathrm{CO_2(g)}] = \alpha[\mathrm{CO_2(g)}]$ :

$$\boxed{\alpha = \frac{k_1}{k_2-k_1} \approx \frac{k_1}{k_2}}$$

### Q24
> [!INDICATION]
> (4) est d'ordre 1 en H2CO3 : dNCaCO3/dt = k2[H2CO3]. Avec Q23, réexprimer en fonction de [CO2(g)].

#### Solution
$$\frac{dN_{\mathrm{CaCO_3}}}{dt} = k_2[\mathrm{H_2CO_3(aq)}] = k_2\alpha\,[\mathrm{CO_2(g)}]$$

### Q25
> [!INDICATION]
> a. Seul le carbone gazeux diffuse : appliquer l'équation de diffusion à N_C avec le flux de Q19 (conservation : ∂N_C/∂t = −∂j/∂x). b. Dériver (5) au temps avec [H2CO3] = α[CO2] et Q24.

#### Solution
a.

$$\frac{\partial N_C}{\partial t} = D_{\mathrm{CO_2}}\, \frac{\partial^2 [\mathrm{CO_2(g)}]}{\partial x^2}$$

b. $N_C = \varphi(1-S+\alpha S)[\mathrm{CO_2(g)}] + N_{\mathrm{CaCO_3}}$, d'où en dérivant :

$$\varphi(1-S+\alpha S)\,\frac{\partial [\mathrm{CO_2(g)}]}{\partial t} + k_2\alpha\,[\mathrm{CO_2(g)}] = D_{\mathrm{CO_2}}\,\frac{\partial^2 [\mathrm{CO_2(g)}]}{\partial x^2}$$

(équation (7)).

**II.2 — Résolution numérique de l'équation de transport**

**Rappel de cours** : discrétisation $c_{i,j} = c(x_j,t_i)$, $x_j = j\,dx$, $t_i = i\,dt$ ; Taylor-Young à l'ordre 1 en temps et 2 en espace ; dérivée seconde centrée ; schéma d'Euler explicite pour $\partial c/\partial t$ ; conditions aux limites de Dirichlet ($c(0,t) = C_0$, $c(L,t) = 0$) ; `np.zeros((N_T, N_x))`, `np.linspace`.

### Q26
> [!INDICATION]
> Tableau à deux dimensions, N_T lignes (temps) et N_x colonnes (espace), rempli de zéros : np.zeros avec un tuple de dimensions.

#### Solution
```python
C_CO2 = np.zeros((N_T, N_x))
```

### Q27
> [!INDICATION]
> CI : profil nul sauf en surface (C0). CL : surface maintenue à C0, fond (géotextile) à 0 — la colonne j = N_x−1 n'est jamais modifiée. Où placer C_CO2[i,0] = C0 dans la boucle sur i ?

#### Solution
CI : $c(x,0) = 0$ pour $x>0$, $c(0,0) = C_0$ ; CL : $c(0,t) = C_0$ et $c(L_{max},t) = 0$. Instruction 2 :

```python
C_CO2[i,0] = C0
```

### Q28
> [!INDICATION]
> dx et dt : répartir L_max sur N_x points et T_max sur N_T points (intervalles entre points consécutifs).

#### Solution
```python
dx = L_max/(N_x-1)
dt = T_max/(N_T-1)
```

### Q29
> [!INDICATION]
> Appliquer la formule de Taylor-Young (8) : ordre 1 en t pour a ; ordre 2 en x pour b et c (changer dx en −dx).

#### Solution
a. $c(x,t+dt) = c(x,t) + dt\,\partial c/\partial t + o(dt)$ ;

b. $c(x+dx,t) = c(x,t) + dx\,\partial c/\partial x + \frac{dx^2}{2}\,\partial^2 c/\partial x^2 + o(dx^2)$ ;

c. $c(x-dx,t) = c(x,t) - dx\,\partial c/\partial x + \frac{dx^2}{2}\,\partial^2 c/\partial x^2 + o(dx^2)$.

### Q30
> [!INDICATION]
> a. Isoler ∂c/∂t dans Q29a. b. Additionner Q29b et Q29c pour éliminer la dérivée première.

#### Solution
a.

$$\frac{\partial c}{\partial t}(x,t) \approx \frac{c(x,t+dt) - c(x,t)}{dt}$$

b.

$$\frac{\partial^2 c}{\partial x^2}(x,t) \approx \frac{c(x+dx,t) - 2c(x,t) + c(x-dx,t)}{dx^2}$$

### Q31
> [!INDICATION]
> Traduire Q30 avec les indices i (temps) et j (espace).

#### Solution
a.

$$\frac{\partial c}{\partial t}(x_j,t_i) \approx \frac{c_{i+1,j} - c_{i,j}}{dt}$$

b.

$$\frac{\partial^2 c}{\partial x^2}(x_j,t_i) \approx \frac{c_{i,j+1} - 2c_{i,j} + c_{i,j-1}}{dx^2}$$

### Q32
> [!INDICATION]
> a. Injecter Q31 dans (7), isoler c_{i+1,j} pour obtenir la forme (9) A c_{i+1,j} = B c_{i,j} + C c_{i,j−1} + D c_{i,j+1} ; poser M = φ(1−S+αS). b. Traduire A, B, C, D en Python avec les variables du script (Phi, S, Alpha, k2, D_CO2, dx, dt).

#### Solution
a. Avec $M = \varphi(1-S+\alpha S)$ :

$$A = \frac{M}{dt}$$

$$B = \frac{M}{dt} + \frac{2D_{\mathrm{CO_2}}}{dx^2} - k_2\alpha$$

$$C = \frac{D_{\mathrm{CO_2}}}{dx^2}$$

$$D = \frac{D_{\mathrm{CO_2}}}{dx^2}$$

b.

```python
A = Phi*(1 - S + Alpha*S)/dt
B = Phi*(1 - S + Alpha*S)/dt + 2*D_CO2/dx**2 - k2*Alpha
C = D_CO2/dx**2
D = D_CO2/dx**2
```

> [!PIEGE]
> Le coefficient B contient le terme de réaction −k2α : l'oublier revient à résoudre une simple diffusion. Attention aussi à l'ordre des indices : lignes = temps (i), colonnes = espace (j).

### Q33
> [!INDICATION]
> Résoudre (9) pour c_{i+1,j} et l'affecter dans le tableau (boucles for i, for j déjà fournies).

#### Solution
```python
C_CO2[i+1,j] = (B*C_CO2[i,j] + C*C_CO2[i,j-1] + D*C_CO2[i,j+1])/A
```

### Q34
> [!INDICATION]
> Pour chaque instant i, parcourir les profondeurs j depuis la surface jusqu'à trouver la première concentration sous Vseuil : le front est à la profondeur j·dx. Si le seuil n'est jamais atteint, Res[i] reste à 0 (d'où np.zeros).

#### Solution
```python
Res = np.zeros(N_T)        # 6.a
for i in range(N_T):       # 6.b
    for j in range(N_x):   # 6.c
        if C[i,j] < Vseuil:    # 6.d
            Res[i] = j*dx      # 6.e
            break
```

### Q35
> [!INDICATION]
> L'armature est à 15 cm de profondeur. Sur la figure 5 (profondeur du front en fonction du temps), lire l'instant où la courbe atteint 15 cm.

#### Solution
On lit sur la figure 5 l'abscisse du point où la courbe du front atteint 15 cm : à partir de cet instant, la concentration en $\mathrm{CO_2(g)}$ est inférieure au seuil $V_{seuil} = 4\times 10^{-4}\ \mathrm{mol\cdot L^{-1}}$ au-delà de 15 cm, donc il y a risque de carbonatation aux alentours de l'armature. (Figure 5 = image non OCRisée dans le texte extrait : la réponse est une lecture graphique sur le sujet ; limite signalée dans la revue.)

### Q36
> [!INDICATION]
> a. LT = temps discrétisé de 0 à T_max (np.linspace, N_T points) ; Front = C_seuil(C_CO2, 4e-4). b. Courbe rouge continue ('-r'). c–e. Titres des axes et du graphique.

#### Solution
a. `LT, Front = np.linspace(0, T_max, N_T), C_seuil(C_CO2, 4*10**(-4))`

b. `plt.plot(LT, Front, '-r')`

c. `plt.xlabel('Temps (jours)')`

d. `plt.ylabel('Profondeur de carbonatation (cm)')`

e. `plt.title('Profondeur de carbonatation')`

#### Compléments de cours — Partie II

**Diffusion-réaction.** L'équation (7) couple une dérivée temporelle, un terme de réaction (puit de CO2, $k_2\alpha c$) et une dérivée seconde spatiale. Le régime quasi stationnaire de H2CO3 (Q23, $\alpha = k_1/(k_2-k_1)$) a permis de tout exprimer en fonction de $[\mathrm{CO_2(g)}]$ seul.

**Schéma numérique.** Taylor-Young à l'ordre 1 en temps (Euler explicite) et à l'ordre 2 en espace (dérivée seconde centrée) : $c_{i+1,j} = \dfrac{B c_{i,j} + C c_{i,j-1} + D c_{i,j+1}}{A}$. La stabilité d'un tel schéma explicite exige $dt$ petit devant $dx^2/D$ (condition CFL de diffusion) — d'où les valeurs imposées de N_T et N_x.

**Seuillage.** La fonction `C_seuil` renvoie, pour chaque instant, la profondeur à partir de laquelle $c < V_{seuil}$ (0 si le seuil n'est pas atteint) : c'est la profondeur du front de carbonatation, tracée en fonction du temps (figure 5).

## Partie III — Oxydation des armatures

Cette partie étudie la corrosion électrochimique de l'armature (III.1) puis sa validation numérique par traitement d'images (III.2). **Rappels de cours** : demi-équations d'oxydoréduction (conservation des électrons) ; diagramme de Pourbaix E/pH (domaines d'immunité, corrosion, passivation) ; loi de Faraday ($m = I M t/(F z)$) ; image binaire (0 = noir = armature, 1 = blanc = béton), voisinage 4-connexe, distance euclidienne.

**III.1 — Oxydation de l'armature**

### Q37
> [!INDICATION]
> Anode : le fer métallique s'oxyde en Fe2+. Cathode : le dioxygène dissous se réduit en OH− en milieu neutre/basique. Le Fe2+ formé précipite avec les OH−.

#### Solution
- Anode : $\mathrm{Fe(s) \rightarrow Fe^{2+}(aq) + 2e^-}$
- Cathode : $\mathrm{O_2(g) + 2H_2O(l) + 4e^- \rightarrow 4OH^-(aq)}$
- Précipitation : $\mathrm{Fe^{2+}(aq) + 2OH^-(aq) \rightarrow Fe(OH)_2(s)}$

Bilan : $2\mathrm{Fe(s) + O_2(g) + 2H_2O(l) \rightarrow 2Fe(OH)_2(s)}$.

### Q38
> [!INDICATION]
> Reproduire le diagramme de Pourbaix fourni (figure 7) et y placer chaque espèce dans son domaine usuel : Fe en bas à gauche, Fe2+ au centre gauche, Fe3+ en haut à gauche, Fe(OH)2 au centre droit, Fe(OH)3 en haut à droite.

#### Solution
Placement standard sur le diagramme E(V/ESH) = f(pH) : **Fe** en bas à gauche (immunité), **Fe²⁺** à gauche au centre (corrosion), **Fe³⁺** en haut à gauche, **Fe(OH)₂** au centre à droite et **Fe(OH)₃** en haut à droite (passivation). La frontière Fe/Fe²⁺ est verticale, à $E \approx -0{,}44$ V/ESH. (Figure 7 = image non OCRisée : placement de cours ; limite signalée dans la revue.)

### Q39
> [!INDICATION]
> Placer les deux points (pH, E) donnés sur le diagramme : pH 13 avec E ∈ [−0,2 ; 0,3] V, puis pH 9 avec E ≈ −0,5 V. Lire le domaine atteint.

#### Solution
- Béton sain (pH ≈ 13, E ∈ [−0,2 ; 0,3] V) : domaine de passivation (Fe(OH)₂/oxydes) → **pas de corrosion**, le fer est protégé ;
- Béton carbonaté (pH ≈ 9, E ≈ −0,5 V) : domaine de **Fe²⁺** → **corrosion active** de l'armature.

> [!METHODE]
> La carbonatation fait chuter le pH (12,4 → ≈ 9), ce qui déplace le point de fonctionnement du diagramme de Pourbaix de la zone de passivation vers la zone de corrosion : c'est le mécanisme de l'écaillage.

### Q40
> [!INDICATION]
> Pour un volume V1 de fer consommé : masse, puis quantité de matière (M1 = MFe), puis volume de Fe(OH)2 formé (M2, ρ2). δV = V2 − V1.

#### Solution
$m = \rho_1 V_1$, $n = m/M_1$, $V_2 = n M_2/\rho_2$ :

$$\boxed{\delta V = V_1\left(\frac{\rho_1 M_2}{\rho_2 M_1} - 1\right)}$$

(A.N. usuelle : $M_1 = 55{,}85$, $M_2 = 89{,}85$ g/mol, $\rho_1 = 7{,}87$, $\rho_2 = 3{,}4$ g/cm³ → $\delta V \approx 2{,}7\, V_1$ : l'oxyde occupe ≈ 3,7 fois le volume du fer consommé, d'où les contraintes internes et l'écaillage.)

### Q41
> [!INDICATION]
> a. Volume d'oxyde = masse de Faraday (11) divisée par ρ2. b. Volume d'une couronne cylindrique : πL(r(t)² − rs²). c. Égaler a et b et mettre sous la forme r(t) = Kr√t + r0.

#### Solution
a.

$$V_{oxyde}(t) = \frac{m(t)}{\rho_2} = \frac{I M t}{F z \rho_2}$$

b.

$$V_{oxyde} = \pi L\left(r(t)^2 - r_s^2\right)$$

c. En égalant : $r(t)^2 = r_s^2 + \dfrac{I M}{\pi L F z \rho_2}\, t$, forme de l'énoncé $r(t) = K_r\sqrt{t} + r_0$ :

$$\boxed{K_r = \sqrt{\frac{I M}{\pi L F z \rho_2}}}$$

$$\boxed{r_0 = r_s}$$

**III.2 — Validation numérique**

**Rappel de cours** : image binaire Npx×Npx (0 = armature, 1 = béton) ; le contour = pixels noirs ayant au moins un voisin blanc ; le diamètre = plus grande distance euclidienne entre deux points du contour.

### Q42
> [!INDICATION]
> a. Initialiser une liste vide. b–c. Parcourir les pixels intérieurs (éviter les bords pour les voisins). d. Un pixel noir (I == 0) est sur le contour si au moins un de ses 4 voisins vaut 1. e. Stocker les coordonnées [i, j].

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

### Q43
> [!INDICATION]
> Distance euclidienne entre deux points du plan : racine de la somme des carrés des différences de coordonnées.

#### Solution
```python
def Distance(CoordA, CoordB):
    return ((CoordA[0]-CoordB[0])**2 + (CoordA[1]-CoordB[1])**2)**0.5
```

### Q44
> [!INDICATION]
> Le diamètre est une distance positive : on initialise la variable à 0 avant de parcourir les paires.

#### Solution
`D = 0`

### Q45
> [!INDICATION]
> Double boucle sur tous les points A, B du contour ; garder la plus grande distance rencontrée.

#### Solution
```python
for A in Contour:
    for B in Contour:
        if Distance(A, B) > D:
            D = Distance(A, B)
```

Le diamètre de l'armature est la plus grande distance euclidienne entre deux points du contour.

> [!METHODE]
> Complexité en O(N²) sur le nombre de points du contour : suffisant ici (contour d'un disque dans une image Npx×Npx). On peut ne garder que le max, sans stocker les distances.

#### Compléments de cours — Partie III

**Corrosion électrochimique du fer en milieu basique aéré.** Anode Fe → Fe²⁺ + 2e⁻ ; cathode O₂ + 2H₂O + 4e⁻ → 4OH⁻ ; précipitation de Fe(OH)₂. Sur le diagramme de Pourbaix, la passivation (Fe(OH)₂/Fe(OH)₃) protège le fer tant que le pH reste élevé (béton sain, pH ≈ 13) ; la carbonatation abaisse le pH (≈ 9) et le point (pH, E) bascule dans le domaine de corrosion Fe²⁺ (Q39).

**Loi de Faraday et gonflement.** $m_{oxyde}(t) = I M t/(F z)$ (Q41a) ; comme ρ₂ < ρ₁ et M₂ > M₁, le volume d'oxyde dépasse largement celui du fer consommé ($
\delta V \approx 2{,}7\,V_1$, Q40), ce qui comprime le béton alentour (écaillage). Le rayon de la section oxydée croît comme $r(t) = K_r\sqrt{t} + r_0$ (Q41c).

**Traitement d'image élémentaire.** Sur une image binaire, le contour d'un objet est l'ensemble de ses pixels de valeur 0 possédant au moins un voisin de valeur 1 ; le diamètre s'obtient comme le maximum des distances euclidiennes entre points du contour (Q42–Q45).

## Bilan

**Méthodes à retenir**

- **Chimie des solutions (Partie I)** : loi de Dalton, loi de Henry avec hydratation ($[\mathrm{H_2CO_3}] = H x_{\mathrm{CO_2}} p_{\mathrm{air}}$) ; constantes en milieu basique $K_i = K_{ai}/K_E$ ; combinaison des équilibres de solubilité (seuil $[\mathrm{H_2CO_3}] = K_c/(K_1K_2K_p) = 10^{-14{,}7}\ \mathrm{mol\cdot L^{-1}}$, soit $x_{\mathrm{CO_2}}^* \approx 5\times 10^{-12}\ \%$) ; électroneutralité + Newton pour le pH (pH = 12,4, CO₃²⁻ prédominant).
- **Diffusion-réaction et schéma numérique (Partie II)** : loi de Fick ; bilan carbone ; quasi-stationnaire $\alpha = k_1/(k_2-k_1)$ ; équation (7) ; Taylor-Young + différences finies + Euler explicite (9) ($A = M/dt$, $B = M/dt + 2D/dx^2 - k_2\alpha$, $C = D = D/dx^2$) ; seuillage `C_seuil` ; tracé du front (figure 5).
- **Électrochimie et image (Partie III)** : demi-équations et Pourbaix (sain = passivation, carbonaté = corrosion) ; Faraday $V_{oxyde} = IMt/(Fz\rho_2)$, $r(t) = K_r\sqrt{t} + r_0$ ; contour d'une image binaire et diamètre par distance maximale.

**Pré-requis à revoir** : acido-basicité et produits de solubilité, loi de Henry, électroneutralité et méthode de Newton (récurrence de l'annexe 2), loi de Fick et équation de diffusion, Taylor-Young et différences finies (Euler explicite, condition de stabilité), diagramme de Pourbaix et loi de Faraday, bases de numpy/matplotlib (np.zeros, np.linspace, plt.plot, titres).

**Questions classiques transposables à d'autres sujets** : Q2–Q4 (Henry + hydratation), Q11–Q12 (chaînage de constantes et seuil), Q13–Q17 (électroneutralité + Newton en Python), Q21–Q23 (cinétique à deux réactions, quasi-stationnaire), Q29–Q33 (différences finies + Euler explicite), Q37–Q39 (corrosion et Pourbaix), Q40–Q41 (Faraday et gonflement), Q42–Q45 (contour et diamètre d'une image binaire).

**Limites** : le `sujet.txt` TPC ne contient que la page de garde (PDF scanné) ; le texte utilisé est celui de la même épreuve PC7MO 2025 (identique, vérifié sur 2019). Les figures 1–10 sont des images non OCRisées : Q35 (lecture du front à 15 cm sur la figure 5) et Q38 (placement sur le Pourbaix, figure 7) sont traitées par la méthode, sans valeur inventée ; l'équation (2) et la formule de Q41c, partiellement lisibles, ont été reconstruites — voir la revue.
