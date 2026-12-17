# CCINP PC — Modélisation de systèmes physiques ou chimiques 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f4d648773b5fe8648707f61fedeaa2ed116d47dd#diff-940880ea4e1b440ae1b5fe3e1b696e171cd810410000dfec7eddcad444cf838e) |

## Présentation du sujet

Épreuve spécifique filière PC (PC7MO), mutualisée avec E3A-Polytech, session 2025 : durée **4 h**, **calculatrices interdites**, trois parties indépendantes et deux annexes (commandes usuelles de `numpy`/`matplotlib` en annexe 1, rappel de la méthode de Newton en annexe 2). Le sujet s'intitule « Impact de la carbonatation d'un béton sur son intégrité structurelle » : il modélise la carbonatation atmosphérique d'une **dalle en béton armé de 20 cm d'épaisseur**, posée sur un géotextile qui interdit tout échange de matière ou d'énergie avec le sol (problème plan, unidirectionnel selon l'épaisseur).

**Découpage et notions mobilisées** — 45 questions en trois parties :

- **Partie I — Acidification du milieu (Q1–Q18)** : chimie des solutions aqueuses. Loi de Dalton (pression partielle), dissolution d'un gaz et loi de Henry, hydratation du CO₂ en acide carbonique, couples acide-base $\mathrm{H_2CO_3/HCO_3^-/CO_3^{2-}}$, produits de solubilité de la portlandite et du carbonate de calcium, condition d'électroneutralité, puis résolution numérique de l'équation obtenue par la **méthode de Newton** en Python (Q14–Q17) pour trouver le pH.
- **Partie II — Propagation du front de carbonatation (Q19–Q36)** : transport et réaction. Première loi de Fick, bilan de l'élément carbone, cinétique réactionnelle à deux étapes ($k_1 \ll k_2$, régime quasi stationnaire), équation de transport (diffusion-réaction), puis **discrétisation par différences finies** (Taylor-Young, schéma d'Euler explicite) et complétion d'un script Python (`numpy`/`matplotlib`) ; lecture du front de carbonatation à la profondeur de l'armature.
- **Partie III — Oxydation des armatures (Q37–Q45)** : oxydoréduction et mécanique. Demi-équations, **diagramme de Pourbaix du fer**, variation de volume à l'oxydation (écaillage), **loi de Faraday** et évolution du rayon de l'armature, puis **traitement d'image** (contour d'une forme noire sur fond blanc, diamètre = plus grande distance euclidienne).

**Difficulté et gestion du temps** : 4 h pour 45 questions (~5 min/question en moyenne), beaucoup de questions courtes de calcul ou de cours (Q1–Q12, Q19–Q24, Q37–Q40) qui rapportent vite des points ; les questions Python (Q14–Q17, Q26–Q36, Q42–Q45) demandent de compléter des scripts — les écrire proprement au brouillon d'abord. Questions à ne pas manquer : Q11–Q12 (seuil de carbonatation), Q18 (pH), Q32 (schéma numérique), Q41 (Faraday), Q45 (diamètre).

## Partie I — Acidification du milieu

Cette partie enchaîne la dissolution du CO₂ atmosphérique dans la solution interstitielle (Q1–Q12) et le calcul du pH par électroneutralité + Newton (Q13–Q18). **Rappels de cours** : loi de Dalton $p_i = x_i p_{tot}$ ; loi de Henry $[X_{aq}] \propto p_X$ à saturation ; constante d'équilibre avec activités normalisées ($c^0 = 1$ mol/L, $p^0 = 1$ bar).

Pour les équilibres en solution, on utilise $K_a$ et $pK_a$, le produit de solubilité et $K_e = 10^{-14}$ à 25 °C. Le pH se compare au $pK_a$ de chaque couple.

**I.1 — Risque de carbonatation à l'air ambiant**

### Q1
> [!INDICATION]
> Appliquer la loi de Dalton en veillant à convertir le pourcentage en fraction molaire.

#### Solution
Loi de Dalton :

$$\boxed{p_{\mathrm{CO_2}} = x_{\mathrm{CO_2}}\,p_{\mathrm{air}}}$$

Avec $x_{\mathrm{CO_2}} = 0{,}04\,\% = 4\times10^{-4}$ et $p_{\mathrm{air}} = 1$ bar : $p_{\mathrm{CO_2}} = 4\times10^{-4}$ bar.

### Q2
> [!INDICATION]
> Écrire l'équation de dissolution, puis exprimer $K_d$ avec les activités (pression relative $p/p^0$, concentration relative $[X]/c^0$) et isoler $[\mathrm{CO_2\,(aq)}]$.

#### Solution
Équation de dissolution :

$$\mathrm{CO_2\,(g) \rightleftharpoons CO_2\,(aq)}$$

$$K_d = \frac{[\mathrm{CO_2\,(aq)}]/c^0}{p_{\mathrm{CO_2}}/p^0}$$

d'où :

$$\boxed{[\mathrm{CO_2\,(aq)}] = K_d\,c^0\,\frac{p_{\mathrm{CO_2}}}{p^0}}$$

### Q3
> [!INDICATION]
> L'hydratation est un équilibre : écrire sa constante $K_{hyd}$ et en déduire $[\mathrm{H_2CO_3}]$ en fonction de $[\mathrm{CO_2\,(aq)}]$, puis combiner avec Q2 pour faire apparaître $H$ tel que $[\mathrm{H_2CO_3}] = H\,p_{\mathrm{CO_2}}$.

#### Solution
**a.** Équation d'hydratation :

$$\mathrm{CO_2\,(aq) + H_2O\,(l) \rightleftharpoons H_2CO_3\,(aq)}$$

**b.** Par définition de $K_{hyd}$ :

$$\boxed{[\mathrm{H_2CO_3\,(aq)}] = K_{hyd}\,[\mathrm{CO_2\,(aq)}]}$$

**c.** En combinant avec Q2, $[\mathrm{H_2CO_3\,(aq)}] = K_{hyd}K_d\,c^0\,p_{\mathrm{CO_2}}/p^0$. Avec la forme $[\mathrm{H_2CO_3\,(aq)}] = H\,p_{\mathrm{CO_2}}$ :

$$\boxed{H = K_{hyd}\,K_d\,\frac{c^0}{p^0}}$$

> [!METHODE]
> Constante de Henry « composée » : enchaîner les équilibres (dissolution puis hydratation) en multipliant les constantes, en faisant attention aux grandeurs normalisées ($c^0$, $p^0$).

### Q4
> [!INDICATION]
> Substituer l'expression de $p_{\mathrm{CO_2}}$ (Q1) dans celle de $[\mathrm{H_2CO_3}]$ (Q3c).

#### Solution
$$\boxed{[\mathrm{H_2CO_3\,(aq)}] = H\,x_{\mathrm{CO_2}}\,p_{\mathrm{air}}}$$

### Q5
> [!INDICATION]
> En milieu basique, ce sont les ions $\mathrm{HO^-}$ qui réagissent avec le diacide, étape par étape (deux protons à céder).

#### Solution
Deux réactions successives :

$$\mathrm{H_2CO_3\,(aq) + HO^-\,(aq) \rightleftharpoons HCO_3^-\,(aq) + H_2O\,(l)}$$

$$\mathrm{HCO_3^-\,(aq) + HO^-\,(aq) \rightleftharpoons CO_3^{2-}\,(aq) + H_2O\,(l)}$$

soit globalement $\mathrm{H_2CO_3 + 2\,HO^- \rightleftharpoons CO_3^{2-} + 2\,H_2O}$.

### Q6
> [!INDICATION]
> Pour chaque réaction de Q5, écrire le quotient réactionnel avec les activités normalisées ; le relier ensuite aux $pK_a$ et à $K_e$ pour vérifier les valeurs numériques.

#### Solution
$$K_1 = \frac{[\mathrm{HCO_3^-}]/c^0}{\left([\mathrm{H_2CO_3}]/c^0\right)\left([\mathrm{HO^-}]/c^0\right)}$$

$$K_2 = \frac{[\mathrm{CO_3^{2-}}]/c^0}{\left([\mathrm{HCO_3^-}]/c^0\right)\left([\mathrm{HO^-}]/c^0\right)}$$

Cohérence : $K_1 = K_{a1}/K_e = 10^{14-6{,}4} = 10^{7{,}6}$ et $K_2 = K_{a2}/K_e = 10^{14-10{,}3} = 10^{3{,}7}$, conforme aux données.

### Q7
> [!INDICATION]
> Un diagramme de prédominance se lit avec les p$K_a$ : frontière à pH = p$K_a$ entre les deux espèces d'un couple.

#### Solution
- $pH < 6{,}4$ : $\mathrm{H_2CO_3}$ prédomine ;
- $6{,}4 < pH < 10{,}3$ : $\mathrm{HCO_3^-}$ prédomine ;
- $pH > 10{,}3$ : $\mathrm{CO_3^{2-}}$ prédomine.

```
 H2CO3  |  HCO3−  |  CO3^2−
       6,4       10,3   → pH
```

### Q8
> [!INDICATION]
> L'autoprotolyse de l'eau met en jeu deux molécules d'eau ; sa constante $K_e$ vaut $10^{-14}$ à 25 °C.

#### Solution
$$\mathrm{2\,H_2O\,(l) \rightleftharpoons H_3O^+\,(aq) + HO^-\,(aq)}$$

$$\boxed{K_e = \frac{[\mathrm{H_3O^+}]}{c^0}\,\frac{[\mathrm{HO^-}]}{c^0} = 10^{-14}\ \text{à 25 °C}}$$

### Q9
> [!INDICATION]
> Dissolution d'un solide ionique : écrire les produits (cation calcium, ions hydroxyde — compter le nombre stœchiométrique) et le produit de solubilité.

#### Solution
$$\mathrm{Ca(OH)_2\,(s) \rightleftharpoons Ca^{2+}\,(aq) + 2\,HO^-\,(aq)}$$

$$\boxed{K_p = \frac{[\mathrm{Ca^{2+}}]}{c^0}\left(\frac{[\mathrm{HO^-}]}{c^0}\right)^2 = 10^{-5}}$$

> [!PIEGE]
> Le coefficient 2 devant $\mathrm{HO^-}$ donne un **carré** dans $K_p$.

### Q10
> [!INDICATION]
> La précipitation de $\mathrm{CaCO_3}$ consomme $\mathrm{Ca^{2+}}$ et $\mathrm{CO_3^{2-}}$ ; le produit de solubilité $K_c$ est celui de la réaction inverse (dissolution), d'où le signe du log.

#### Solution
$$\mathrm{Ca^{2+}\,(aq) + CO_3^{2-}\,(aq) \rightleftharpoons CaCO_3\,(s)}$$

$$\boxed{K_c = \frac{[\mathrm{Ca^{2+}}]}{c^0}\,\frac{[\mathrm{CO_3^{2-}}]}{c^0} = 10^{-8{,}4}}$$

La constante de la réaction de précipitation écrite ci-dessus vaut $1/K_c = 10^{8{,}4}$.

### Q11
> [!INDICATION]
> Combiner les quatre constantes pour éliminer les ions et isoler $[\mathrm{H_2CO_3}]$.

> [!INDICATION]
> Diviser $K_c$ par $K_p$ pour éliminer les ions calcium. Remonter ensuite les deux équilibres de Q6 en commençant par $K_2$.

#### Solution
Les deux solides coexistent à l'équilibre. Comme dans l'équation (2) du sujet, les calculs ci-dessous utilisent les valeurs numériques des concentrations en mol/L, c'est-à-dire les concentrations divisées par $c^0$.

$$[\mathrm{Ca^{2+}}] = \frac{K_p}{[\mathrm{HO^-}]^2}$$

$$[\mathrm{CO_3^{2-}}] = \frac{K_c}{[\mathrm{Ca^{2+}}]}$$

$$[\mathrm{CO_3^{2-}}] = \frac{K_c\,[\mathrm{HO^-}]^2}{K_p}$$

$$[\mathrm{HCO_3^-}] = \frac{[\mathrm{CO_3^{2-}}]}{K_2\,[\mathrm{HO^-}]}$$

$$[\mathrm{HCO_3^-}] = \frac{K_c\,[\mathrm{HO^-}]}{K_2\,K_p}$$

$$[\mathrm{H_2CO_3}] = \frac{[\mathrm{HCO_3^-}]}{K_1\,[\mathrm{HO^-}]}$$

$$[\mathrm{H_2CO_3}] = \frac{K_c}{K_1\,K_2\,K_p}$$

Application numérique :

$$[\mathrm{H_2CO_3}] = \frac{10^{-8{,}4}}{10^{7{,}6}\times 10^{3{,}7}\times 10^{-5}}\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{[\mathrm{H_2CO_3}] = 10^{-14{,}7}\ \mathrm{mol\cdot L^{-1}}}$$

$$[\mathrm{H_2CO_3}] \approx 2{,}0\times10^{-15}\ \mathrm{mol\cdot L^{-1}}$$

### Q12
> [!INDICATION]
> Le risque de carbonatation existe si la concentration en acide carbonique apportée par l'air, $H\,x_{\mathrm{CO_2}}p_{\mathrm{air}}$ (Q4), dépasse la valeur d'équilibre de Q11 : écrire l'inégalité et en déduire le seuil $x_{\mathrm{CO_2}}^*$, puis comparer à 0,04 %.

#### Solution
Seuil : $H\,x_{\mathrm{CO_2}}^*\,p_{\mathrm{air}} = 10^{-14{,}7}$ mol/L, donc

$$x_{\mathrm{CO_2}}^* = \frac{10^{-14{,}7}\,c^0}{H\,p_{\mathrm{air}}}$$

$$x_{\mathrm{CO_2}}^* = \frac{2{,}0\times10^{-15}}{4\times10^{-2}\times 1}$$

$$\boxed{x_{\mathrm{CO_2}}^* \approx 5\times10^{-14}}$$

La fraction ambiante $x_{\mathrm{CO_2}} = 4\times10^{-4}$ (0,04 %) est très supérieure au seuil ($5\times10^{-14}$, soit 5×10⁻¹² %) :

$$\boxed{\text{il y a risque de carbonatation à l'air ambiant}}$$

En effet, à l'air ambiant $[\mathrm{H_2CO_3}] = 4\times10^{-2}\times 4\times10^{-4} = 1{,}6\times10^{-5}\ \mathrm{mol\cdot L^{-1}} \gg 2\times10^{-15}\ \mathrm{mol\cdot L^{-1}}$ : sursaturation en $\mathrm{CaCO_3}$, qui précipite.

> [!METHODE]
> « Y a-t-il risque ? » se traduit par une comparaison de concentrations (apport vs équilibre), pas par une comparaison de constantes seules.

**I.2 — Calcul du pH dans la solution interstitielle**

### Q13
> [!INDICATION]
> Exprimer chaque concentration de l'électroneutralité (1) en fonction de $x = [\mathrm{HO^-}]$ grâce à $K_e$, $K_p$, $K_c$, $K_2$ (les mêmes substitutions que Q11), puis tout passer du même côté.

> [!INDICATION]
> Pour les ions carbonate, les deux produits de solubilité suffisent. Repérer l'espèce pour laquelle il faut aussi utiliser $K_2$.

#### Solution
Avec $x = [\mathrm{HO^-}]$ (et $c^0 = 1$ mol/L) :

$$[\mathrm{H_3O^+}] = \frac{K_e}{x}$$

$$[\mathrm{Ca^{2+}}] = \frac{K_p}{x^2}$$

$$[\mathrm{HCO_3^-}] = \frac{K_c\,x}{K_2\,K_p}$$

$$[\mathrm{CO_3^{2-}}] = \frac{K_c\,x^2}{K_p}$$

L'électroneutralité (1) donne :

$$\frac{K_e}{x} + \frac{2K_p}{x^2} = \frac{K_c\,x}{K_2\,K_p} + \frac{2K_c\,x^2}{K_p} + x$$

soit bien l'équation (2) :

$$\boxed{f(x) = \frac{2K_p}{x^2} + \frac{K_e}{x} - \frac{2K_c}{K_p}\,x^2 - \frac{K_c}{K_2\,K_p}\,x - x = 0}$$

### Q14
> [!INDICATION]
> Relier $x$ au pH par le produit ionique de l'eau. Pour estimer le point de départ, ne garder dans l'électroneutralité que les ions issus de la dissolution de la portlandite.

#### Solution
**a.** $x \in [10^{-14}; 1]$ mol/L (pH entre 0 et 14). En première approximation, les ions calcium et hydroxyde dominent le bilan des charges, donc $2K_p/x^2 \approx x$. On peut partir de $x_0 = (2K_p)^{1/3} \approx 2{,}7\times10^{-2}$ mol/L (pH ≈ 12,4), ou simplement `pH_depart = 12`.

**b.**

```python
pH_depart = 12
OH_depart = 10**(pH_depart - 14)      # [HO-] initial = 10**(-2) mol/L
```

> [!PIEGE]
> $[\mathrm{HO^-}] = 10^{pH-14}$, pas $10^{-pH}$ : c'est $[\mathrm{H_3O^+}]$ qui vaut $10^{-pH}$.

### Q15
> [!INDICATION]
> La fonction `Fonction(x)` renvoie $f(x)$ de l'équation (2) ; la dérivée s'obtient terme à terme (puissances de $x$), et `Derive(x)` renvoie cette dérivée.

#### Solution
**a.**

```python
def Fonction(x):
    return 2*Kp/x**2 + Ke/x - 2*Kc*x**2/Kp - Kc*x/(K2*Kp) - x
```

**b.** Dérivée terme à terme :

$$f'(x) = -\frac{4K_p}{x^3} - \frac{K_e}{x^2} - \frac{4K_c\,x}{K_p} - \frac{K_c}{K_2\,K_p} - 1$$

**c.**

```python
def Derive(x):
    return -4*Kp/x**3 - Ke/x**2 - 4*Kc*x/Kp - Kc/(K2*Kp) - 1
```

### Q16
> [!INDICATION]
> Implémenter la récurrence de l'annexe 2 : $x_{i+1} = x_i - g(x_i)/dg(x_i)$, boucler tant que $|x_{i+1}-x_i| > Er$, renvoyer la dernière valeur.

#### Solution

```python
def Newton(g, dg, Pt, Er):
    x = Pt
    x_suivant = x - g(x)/dg(x)
    while abs(x_suivant - x) > Er:
        x = x_suivant
        x_suivant = x - g(x)/dg(x)
    return x_suivant
```

> [!METHODE]
> Structure classique de Newton : calculer d'abord le point suivant, tester l'écart, puis avancer. La précision `Er` porte sur l'écart entre deux itérés.

### Q17
> [!INDICATION]
> Passer à `Newton` les deux fonctions de Q15, le point de départ et une tolérance sur l'écart entre deux itérés.

#### Solution

```python
OH_Sol = Newton(Fonction, Derive, OH_depart, 1e-10)
```

On obtient $[\mathrm{HO^-}] \approx 2{,}7144\times10^{-2}\ \mathrm{mol\cdot L^{-1}}$. Son logarithme décimal vaut environ $-1{,}5663$. La valeur $10^{-1{,}6}$ donnée dans le sujet correspond à un arrondi de l'exposant.

### Q18
> [!INDICATION]
> $pH = -\log[\mathrm{H_3O^+}]$ et $[\mathrm{H_3O^+}] = K_e/[\mathrm{HO^-}]$, donc $pH = 14 + \log[\mathrm{HO^-}]$. Placer ce pH sur le diagramme de prédominance de Q7.

#### Solution
En reprenant l'exposant arrondi de l'énoncé, on obtient

$$[\mathrm{H_3O^+}] = \frac{K_e}{[\mathrm{HO^-}]}$$

$$[\mathrm{H_3O^+}] = 10^{-14+1{,}6}\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{[\mathrm{H_3O^+}] = 10^{-12{,}4}\ \mathrm{mol\cdot L^{-1}}}$$

$$\boxed{pH = -\log_{10}[\mathrm{H_3O^+}] = 12{,}4}$$

À $pH = 12{,}4 > pK_{a2} = 10{,}3$ :

$$\boxed{\mathrm{CO_3^{2-}\,(aq)} \text{ prédomine}}$$

#### Compléments de cours — Partie I (chimie des solutions)

**Loi de Henry et dissolution des gaz.** À saturation, $[X_{aq}] = K_H\,p_X$ (avec $p_X$ en bar et $K_H$ en mol/L/bar). Si le gaz réagit ensuite dans la solution (hydratation), la constante de Henry apparente est le produit des constantes des équilibres enchaînés, corrigées des normalisations $c^0/p^0$ (Q2–Q4 : $H = K_d K_{hyd} c^0/p^0$).

**Couples acide-base et diagrammes de prédominance.** Pour un couple $AH/A^-$, la frontière est à $pH = pK_a$ ; l'acide prédomine en dessous, la base au-dessus (Q7). En milieu basique, les réactions avec $\mathrm{HO^-}$ ont pour constantes $K = K_a/K_e$ (Q6 : $10^{7{,}6}$ et $10^{3{,}7}$).

**Produits de solubilité.** $K_s$ se lit sur la réaction de **dissolution** du solide ; la constante de précipitation est $1/K_s$ (Q9–Q10). Attention aux puissances stœchiométriques ($[\mathrm{HO^-}]^2$ dans $K_p$).

**Électroneutralité et méthode de Newton.** Toute solution aqueuse est électriquement neutre : somme des charges positives = somme des charges négatives, en comptant la multiplicité des charges (équation (1), avec le facteur 2 devant $[\mathrm{Ca^{2+}}]$ et $[\mathrm{CO_3^{2-}}]$). Après substitution des constantes, on obtient une équation scalaire $f(x) = 0$ (équation (2)) résolue par Newton (annexe 2) : $x_{i+1} = x_i - f(x_i)/f'(x_i)$, critère d'arrêt $|x_{i+1}-x_i| \le Er$.

Ici le terme dominant est $2K_p/x^2$ (ions calcium) qui équilibre $[\mathrm{HO^-}]$, d'où $[\mathrm{HO^-}] \approx (2K_p)^{1/3}$ et $pH \approx 14 + \frac{1}{3}\log(2K_p) \approx 12{,}4$ (Q17–Q18).

## Partie II — Propagation du front de carbonatation

Cette partie met en équation la diffusion-réaction du CO₂ dans le béton (Q19–Q25), puis la résout numériquement par un schéma d'Euler explicite (Q26–Q36). **Rappels de cours** : loi de Fick $\vec{j} = -D\vec{\nabla}C$ ; bilan local $\partial C/\partial t = -\vec{\nabla}\cdot\vec{j}$ ; cinétique d'ordre 1, $dC/dt = -kC$ donne $C(t) = C_0e^{-kt}$.

Pour deux réactions enchaînées $A \xrightarrow{k_1} B \xrightarrow{k_2} C$ avec $k_1 \ll k_2$, l'intermédiaire $B$ atteint un régime quasi stationnaire après un transitoire : $[B] \approx (k_1/k_2)[A]$.

**II.1 — Mise en équation du problème**

### Q19
> [!INDICATION]
> Première loi de Fick vectorielle, puis projection sur l'axe $x$ du problème plan unidirectionnel.

#### Solution
$$\vec{j}_{\mathrm{CO_2}} = -D_{\mathrm{CO_2}}\,\vec{\nabla}[\mathrm{CO_2\,(g)}]$$

$$\boxed{\vec{j}_{\mathrm{CO_2}} = -D_{\mathrm{CO_2}}\,\frac{\partial [\mathrm{CO_2\,(g)}]}{\partial x}\,\vec{x}}$$

### Q20
> [!INDICATION]
> Lire (5) comme un bilan de carbone par unité de volume : chaque terme est une fraction de pores (gaz ou liquide) fois une concentration, plus le carbone solide précipité.

#### Solution
$N_C = \Phi(1-S)[\mathrm{CO_2\,(g)}] + \Phi S[\mathrm{H_2CO_3\,(aq)}] + N_{\mathrm{CaCO_3\,(s)}}$ :

- $\Phi(1-S)[\mathrm{CO_2\,(g)}]$ : carbone gazeux dans la fraction de pores non saturée $\Phi(1-S)$ ;
- $\Phi S[\mathrm{H_2CO_3\,(aq)}]$ : carbone dissous/hydraté dans la solution interstitielle des pores saturés (fraction $\Phi S$) ;
- $N_{\mathrm{CaCO_3\,(s)}}$ : carbone immobilisé dans le précipité $\mathrm{CaCO_3}$.

### Q21
> [!INDICATION]
> Identifier le signe de la vitesse de formation d'un réactif consommé. Utiliser ensuite l'ordre apparent de la réaction (3).

#### Solution
Le CO₂ est consommé par (3) à la vitesse $k_1[\mathrm{CO_2\,(g)}]$. Sa vitesse de formation est donc négative.

$$\frac{d[\mathrm{CO_2\,(g)}]}{dt} = -k_1\,[\mathrm{CO_2\,(g)}]$$

$$\boxed{[\mathrm{CO_2\,(g)}](t) = c_0\,e^{-k_1 t}}$$

### Q22
> [!INDICATION]
> Distinguer l'étape de formation de l'acide carbonique de celle qui le consomme. Pour vérifier (6), dériver $y(t)$ et regrouper les termes de même exponentielle.

#### Solution
La réaction (3) produit une mole d'acide par mole de CO₂ consommée. La réaction (4) en consomme selon une loi du premier ordre.

$$\frac{d[\mathrm{H_2CO_3}]}{dt} = k_1[\mathrm{CO_2\,(g)}] - k_2[\mathrm{H_2CO_3}]$$

Avec $y(t) = \dfrac{c_0 k_1}{k_2-k_1}\left(e^{-k_1 t} - e^{-k_2 t}\right)$ :

$$\frac{dy}{dt} = \frac{c_0 k_1}{k_2-k_1}\left(-k_1 e^{-k_1 t} + k_2 e^{-k_2 t}\right)$$

$$\frac{dy}{dt} + k_2\,y = c_0\,k_1\,e^{-k_1 t}$$

Comme $[\mathrm{CO_2\,(g)}](t) = c_0 e^{-k_1 t}$ (Q21) :

$$\frac{dy}{dt} + k_2\,y = k_1[\mathrm{CO_2\,(g)}]$$

et $y(0) = 0$ : (6) est bien la solution.

### Q23
> [!INDICATION]
> Diviser (6) par la concentration obtenue en Q21. Repérer le terme qui devient négligeable et son temps caractéristique.

#### Solution
Pour $t \gg 1/k_2$ :

$$[\mathrm{H_2CO_3}](t) \approx \frac{c_0 k_1}{k_2-k_1}\,e^{-k_1 t}$$

$$\boxed{[\mathrm{H_2CO_3}] \approx \alpha\,[\mathrm{CO_2\,(g)}]}$$

$$\alpha = \frac{k_1}{k_2-k_1}$$

$$\alpha \approx \frac{k_1}{k_2}$$

Le terme négligé, rapporté au terme conservé, vaut $e^{-(k_2-k_1)t}$. La proportionnalité est donc valable pour $(k_2-k_1)t \gg 1$, soit après plusieurs temps caractéristiques $1/k_2$ puisque $k_1 \ll k_2$.

> [!METHODE]
> Après le régime transitoire, si $k_2 \gg k_1$, la vitesse de consommation de l'intermédiaire compense presque sa vitesse de formation. On retrouve ainsi $[B] \approx (k_1/k_2)[A]$.

### Q24
> [!INDICATION]
> Vitesse d'apparition de $\mathrm{CaCO_3}$ = vitesse de la réaction (4), d'ordre 1 par rapport à $\mathrm{H_2CO_3}$ ; conclure avec Q23.

#### Solution
$$\frac{dN_{\mathrm{CaCO_3}}}{dt} = k_2\,[\mathrm{H_2CO_3\,(aq)}]$$

$$\boxed{\frac{dN_{\mathrm{CaCO_3}}}{dt} \approx k_2\,\alpha\,[\mathrm{CO_2\,(g)}]}$$

### Q25
> [!INDICATION]
> **a.** Le carbone ne se transporte que par diffusion gazeuse : le bilan local $\partial N_C/\partial t = -\partial j/\partial x$ avec la loi de Fick donne une équation de diffusion. **b.** Dériver (5) par rapport au temps, utiliser Q23 et Q24, égaler avec **a**.

#### Solution
**a.** Bilan local de carbone :

$$\frac{\partial N_C}{\partial t} = -\frac{\partial j_{\mathrm{CO_2}}}{\partial x}$$

$$\boxed{\frac{\partial N_C}{\partial t} = D_{\mathrm{CO_2}}\,\frac{\partial^2[\mathrm{CO_2\,(g)}]}{\partial x^2}}$$

**b.** Dans l'approximation de Q23, on pose $[\mathrm{H_2CO_3}] = \alpha[\mathrm{CO_2\,(g)}]$. En dérivant (5) par rapport au temps et en utilisant Q24, on obtient

$$\frac{\partial N_C}{\partial t} = \Phi(1-S)\frac{\partial[\mathrm{CO_2\,(g)}]}{\partial t} + \Phi S\,\alpha\,\frac{\partial[\mathrm{CO_2\,(g)}]}{\partial t} + k_2\alpha[\mathrm{CO_2\,(g)}]$$

En égalant avec **a**, on retrouve l'équation de transport (7) :

$$\boxed{\Phi(1-S+\alpha S)\,\frac{\partial[\mathrm{CO_2\,(g)}]}{\partial t} + k_2\alpha\,[\mathrm{CO_2\,(g)}] = D_{\mathrm{CO_2}}\,\frac{\partial^2[\mathrm{CO_2\,(g)}]}{\partial x^2}}$$

**II.2 — Résolution numérique de l'équation de transport**

### Q26
> [!INDICATION]
> Utiliser la fonction d'initialisation de l'annexe 1 en lui passant les deux dimensions dans l'ordre des indices de $c_{i,j}$.

#### Solution
Instruction 1 :

```python
C_CO2 = np.zeros((N_T, N_x))
```

### Q27
> [!INDICATION]
> Distinguer la concentration imposée en surface du flux imposé au fond. À quel moment la valeur de l'avant-dernière colonne devient-elle disponible pour chaque instant ?

#### Solution
- **Condition initiale** : $c(x,0) = 0$ pour $x>0$, $c(0,0) = C_0$ ;
- **Conditions aux limites** : $c(0,t) = C_0$ et $\partial c/\partial x = 0$ au fond, soit $c_{i,N_x-1} = c_{i,N_x-2}$ (flux nul en $x = L_{max}$).

```python
for i in range(N_T):
    C_CO2[i,0] = C0            # Instruction 2
```

Les zéros de Q26 imposent déjà la condition initiale dans la dalle. Au fond, il faut recopier l'avant-dernière colonne dans la dernière **après chaque mise à jour des points intérieurs** (Q33).

### Q28
> [!INDICATION]
> Compter les intervalles entre les points, en incluant les deux extrémités de chaque grille.

#### Solution
Les extrémités sont incluses. Il y a donc $N_x-1$ intervalles sur 20 cm et $N_T-1$ intervalles sur 100 jours.

```python
dx = L_max/(N_x - 1)    # Instruction 3.a, 20/49 cm
dt = T_max/(N_T - 1)    # Instruction 3.b, 100/999 jour
```

### Q29
> [!INDICATION]
> Appliquer la formule de Taylor-Young (8) : à l'ordre 1 en $t$ pour **a**, à l'ordre 2 en $x$ pour **b** et **c** (le signe de $dx$ change entre **b** et **c**).

#### Solution
**a.**

$$c(x,t+dt) = c(x,t) + dt\,\frac{\partial c}{\partial t}(x,t) + o(dt)$$

**b.**

$$c(x+dx,t) = c(x,t) + dx\,\frac{\partial c}{\partial x}(x,t) + \frac{dx^2}{2}\,\frac{\partial^2 c}{\partial x^2}(x,t) + o(dx^2)$$

**c.**

$$c(x-dx,t) = c(x,t) - dx\,\frac{\partial c}{\partial x}(x,t) + \frac{dx^2}{2}\,\frac{\partial^2 c}{\partial x^2}(x,t) + o(dx^2)$$

### Q30
> [!INDICATION]
> **a.** Isoler la dérivée temporelle dans Q29a. **b.** Additionner Q29b et Q29c : les dérivées premières se compensent, il reste la dérivée seconde.

#### Solution
**a.**

$$\frac{\partial c}{\partial t}(x,t) \approx \frac{c(x,t+dt)-c(x,t)}{dt}$$

**b.**

$$\frac{\partial^2 c}{\partial x^2}(x,t) \approx \frac{c(x+dx,t)-2c(x,t)+c(x-dx,t)}{dx^2}$$

> [!METHODE]
> Schéma décentré en temps (Euler explicite) + schéma centré en espace : c'est le schéma classique de l'équation de diffusion.

### Q31
> [!INDICATION]
> Traduire Q30 avec la notation $c_{i,j} = c(x_j,t_i)$, $x_j = j\,dx$, $t_i = i\,dt$.

#### Solution
$$\frac{\partial c}{\partial t}(x_j,t_i) \approx \frac{c_{i+1,j}-c_{i,j}}{dt}$$

$$\frac{\partial^2 c}{\partial x^2}(x_j,t_i) \approx \frac{c_{i,j+1}-2c_{i,j}+c_{i,j-1}}{dx^2}$$

### Q32
> [!INDICATION]
> Injecter Q31 dans (7), multiplier par $dt$, isoler $c_{i+1,j}$ pour obtenir (9) ; identifier $A$, $B$, $C$, $D$.

#### Solution
**a.** En injectant Q31 dans (7) :

$$\Phi(1-S+\alpha S)\,\frac{c_{i+1,j}-c_{i,j}}{dt} + k_2\alpha\,c_{i,j} = D_{\mathrm{CO_2}}\,\frac{c_{i,j+1}-2c_{i,j}+c_{i,j-1}}{dx^2}$$

d'où (9) $A\,c_{i+1,j} = B\,c_{i,j} + C\,c_{i,j-1} + D\,c_{i,j+1}$ avec :

$$A = \Phi(1-S+\alpha S)$$

$$B = A - dt\,k_2\alpha - 2\,dt\,\frac{D_{\mathrm{CO_2}}}{dx^2}$$

$$C = dt\,\frac{D_{\mathrm{CO_2}}}{dx^2}$$

$$D = dt\,\frac{D_{\mathrm{CO_2}}}{dx^2}$$

Valeurs numériques : $A = 5{,}15\times10^{-4}$, $C = D \approx 2{,}39\times10^{-4}$, $B \approx 3{,}66\times10^{-5}$.

**b.** Instruction 4 :

```python
A = Phi*(1 - S + Alpha*S)
B = A - dt*k2*Alpha - 2*dt*D_CO2/dx**2
C = dt*D_CO2/dx**2
D = dt*D_CO2/dx**2
```

> [!PIEGE]
> Les noms $A$, $B$, $C$, $D$ de l'énoncé n'ont rien à voir avec la constante $\alpha$ ni avec la concentration $C_0$ : bien distinguer `A` (coefficient) et `Alpha` (constante de Q23).

### Q33
> [!INDICATION]
> Appliquer (9) aux points intérieurs à partir de la ligne précédente. Une fois la boucle sur `j` terminée, imposer le flux nul sur la nouvelle ligne.

#### Solution
```python
for i in range(N_T - 1):
    for j in range(1, N_x - 1):
        # Instruction 5, calcul au point intérieur j
        C_CO2[i+1,j] = (B*C_CO2[i,j] + C*C_CO2[i,j-1] + D*C_CO2[i,j+1])/A
    # Flux nul au niveau du géotextile (Q27)
    C_CO2[i+1,N_x-1] = C_CO2[i+1,N_x-2]
```

### Q34
> [!INDICATION]
> Pour un profil décroissant, situer le seuil entre deux points consécutifs. Examiner le début et le plateau de la figure 5 pour choisir le point à tracer.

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
> [!INDICATION]
> L'armature est à 15 cm : lire sur la figure 5 l'instant où la courbe du front atteint 15 cm (intersection avec la droite horizontale 15 cm).

#### Solution
Sur la figure 5, l'horizontale à 15 cm coupe la marche qui fait passer le front d'environ 14,7 à 15,1 cm, entre 60 et 80 jours. Le risque de carbonatation au voisinage de l'armature apparaît donc **vers le 69ᵉ jour** (environ 70 jours).

### Q36
> [!INDICATION]
> **a.** Utiliser la grille temporelle de Q28 et la fonction de Q34 avec le seuil indiqué. **b–e.** Chercher dans l'annexe 1 les codes de style et de couleur, puis reprendre les libellés de la figure 5.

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

#### Compléments de cours — Partie II (transport, réaction, différences finies)

**Loi de Fick et équation de diffusion.** $\vec{j} = -D\vec{\nabla}C$ ; avec un bilan local sans réaction, $\partial C/\partial t = D\,\partial^2C/\partial x^2$ en 1D (Q19, Q25a). En diffusion pure, avant que le fond n'influence le profil, la longueur caractéristique est de l'ordre de $\sqrt{Dt}$. En Q25a, le bilan porte sur le carbone total $N_C$ et le flux dépend du seul CO₂ gazeux.

**Diffusion-réaction et régime quasi stationnaire.** Pour $k_2 \gg k_1$, après le transitoire de Q23, on a $[\mathrm{H_2CO_3}] \approx \alpha[\mathrm{CO_2\,(g)}]$ avec $\alpha = k_1/(k_2-k_1)$ (Q22–Q23). L'équation (7) est alors une équation de diffusion-réaction avec terme puits $k_2\alpha[\mathrm{CO_2\,(g)}]$ et porosité effective $\Phi(1-S+\alpha S)$.

**Différences finies et schéma d'Euler explicite.** Taylor-Young à l'ordre 1 en temps, à l'ordre 2 en espace (Q29–Q31) : $\partial c/\partial t \approx (c_{i+1,j}-c_{i,j})/dt$ (décentré avant) et $\partial^2c/\partial x^2 \approx (c_{i,j+1}-2c_{i,j}+c_{i,j-1})/dx^2$ (centré). La récurrence (9) s'obtient en isolant $c_{i+1,j}$ (Q32). Conditions aux limites de Dirichlet ($c = C_0$ en surface) et de Neumann nulle ($c_{N_x-1} = c_{N_x-2}$ au fond, Q27).

**Seuils et lecture graphique.** `C_seuil` repère le premier point sous le seuil, dans la limite de l'épaisseur de la dalle. Pour le tracé, on retient le dernier point intérieur où $c \geq V_{\mathrm{seuil}}$, ou 0 si aucun ne convient. On relève le premier instant où cette profondeur atteint ou dépasse 15 cm (Q35).

## Partie III — Oxydation des armatures

Dernière partie : oxydoréduction de l'armature de fer dans la solution interstitielle (Q37–Q41), puis validation numérique par traitement d'image (Q42–Q45). **Rappels de cours** : demi-équations redox (conservation de la charge par les électrons) ; diagramme de Pourbaix $E = f(pH)$ (frontières de précipitation et d'oxydoréduction) ; domaines d'immunité, corrosion, passivation ; loi de Faraday $m = MIt/(zF)$ ; en traitement d'image binaire, le contour d'un objet noir est l'ensemble des pixels noirs ayant au moins un voisin blanc.

**III.1 — Oxydation de l'armature**

### Q37
> [!INDICATION]
> Repérer le sens de l'échange d'électrons à chaque électrode. En milieu basique, équilibrer la réduction du dioxygène à l'aide d'eau et d'ions hydroxyde.

#### Solution
Oxydation (anode) :

$$\mathrm{Fe\,(s) \rightarrow Fe^{2+}\,(aq) + 2\,e^-}$$

Réduction (cathode) :

$$\mathrm{O_2\,(g) + 2\,H_2O\,(l) + 4\,e^- \rightarrow 4\,HO^-\,(aq)}$$

Précipitation :

$$\mathrm{Fe^{2+}\,(aq) + 2\,HO^-\,(aq) \rightarrow Fe(OH)_2\,(s)}$$

Bilan : $\mathrm{2\,Fe + O_2 + 2\,H_2O \rightarrow 2\,Fe(OH)_2}$.

### Q38
> [!INDICATION]
> Classer les espèces par nombre d'oxydation du fer. À nombre d'oxydation donné, chercher de quel côté de chaque verticale l'hydroxyde peut précipiter.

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

La pente de la frontière entre $\mathrm{Fe(OH)_3}$ et $\mathrm{Fe^{2+}}$ se déduit de la demi-équation

$$\mathrm{Fe(OH)_3 + 3\,H^+ + e^- \rightleftharpoons Fe^{2+} + 3\,H_2O}$$

La loi de Nernst donne à 25 °C une pente de $-3\times 0{,}059 \approx -0{,}18$ V par unité de pH. Sur les deux obliques de droite, la réduction consomme un proton par électron, d'où une pente d'environ $-0{,}059$ V par unité de pH.

### Q39
> [!INDICATION]
> Placer les deux points donnés (pH, E) sur le diagramme de Q38 et lire le domaine.

#### Solution
- **Béton sain** ($pH \approx 13$, $E \in [-0{,}2; 0{,}3]$ V) : domaine de **passivation** ($\mathrm{Fe(OH)_3}$) — le fer est protégé.
- **Béton carbonaté** ($pH \approx 9$, $E \approx -0{,}5$ V) : domaine de **corrosion** ($\mathrm{Fe^{2+}}$) — la passivation est rompue, le fer s'oxyde.

### Q40
> [!INDICATION]
> Stœchiométrie 1:1 : $n$ mol de Fe donnent $n$ mol de Fe(OH)₂. Exprimer les deux volumes avec les masses molaires et les masses volumiques $\rho_1$, $\rho_2$, puis faire la différence.

#### Solution
$$V_{\mathrm{Fe}} = \frac{n\,M_{\mathrm{Fe}}}{\rho_1}$$

$$V_{\mathrm{ox}} = \frac{n\,M_{\mathrm{Fe(OH)_2}}}{\rho_2}$$

$$\boxed{\delta V = n\left(\frac{M_{\mathrm{Fe(OH)_2}}}{\rho_2} - \frac{M_{\mathrm{Fe}}}{\rho_1}\right)}$$

$$\frac{\delta V}{V_{\mathrm{Fe}}} = \frac{M_{\mathrm{Fe(OH)_2}}\,\rho_1}{M_{\mathrm{Fe}}\,\rho_2} - 1$$

Valeurs usuelles ($M_{\mathrm{Fe}} = 55{,}85$, $M_{\mathrm{Fe(OH)_2}} = 89{,}86$ g/mol, $\rho_1 \approx 7{,}9$, $\rho_2 \approx 3{,}4$ g/cm³) : le volume est multiplié par ≈ 3,7 — d'où l'écaillage du béton.

### Q41
> [!INDICATION]
> **a.** Relier la masse formée au volume par la masse volumique. **b.** Identifier les deux rayons délimitant la couche si on néglige le recul du fer. **c.** Exprimer le carré du rayon, puis factoriser le coefficient du temps.

#### Solution
**a.** Chaque atome de fer oxydé cède deux électrons (Q37), donc $z=2$. Pour un courant constant, la loi de Faraday donne

$$m(t) = \frac{M\,I\,t}{z\,F}$$

$$V_{\mathrm{ox}}(t) = \frac{m(t)}{\rho_2}$$

$$\boxed{V_{\mathrm{ox}}(t) = \frac{M\,I\,t}{z\,F\,\rho_2}}$$

**b.** Pour exprimer le volume formé à l'aide des seuls paramètres géométriques demandés, on néglige le recul du métal. L'hydroxyde occupe alors la couronne de longueur $L$ comprise entre les rayons $r_s$ et $r(t)$.

$$\boxed{V_{\mathrm{ox}}(t) = \pi\,L\left(r(t)^2 - r_s^2\right)}$$

**c.** On égale les deux expressions du volume de l'hydroxyde.

$$r(t)^2 = r_s^2 + \frac{M\,I}{\pi\,L\,z\,F\,\rho_2}\,t$$

$$\boxed{r(t) = K_r\sqrt{t + t_0}}$$

$$K_r = \sqrt{\frac{M\,I}{\pi\,L\,z\,F\,\rho_2}}$$

$$t_0 = \frac{\pi\,L\,r_s^2\,z\,F\,\rho_2}{M\,I}$$

$$t_0 = \frac{r_s^2}{K_r^2}$$

Si l'on tient compte du fer consommé comme en Q40, la couronne extérieure mesure le **gain net** de volume $\delta V = \pi L(r(t)^2-r_s^2)$. En remplaçant $n$ par $It/(zF)$ dans la formule de Q40, on retrouve la même loi pour le rayon, avec $t_0=r_s^2/K_r^2$ et

$$K_r^2 = \frac{I}{\pi L zF}\left(\frac{M}{\rho_2}-\frac{M_{\mathrm{Fe}}}{\rho_1}\right)$$

> [!METHODE]
> La section totale est une fonction affine du temps. Le décalage $t_0$ garantit que $r(0)=r_s$.

**III.2 — Validation numérique**

### Q42
> [!INDICATION]
> Observer les pixels en escalier de la figure 9. Pour chaque pixel noir, examiner les lignes qui coupent son voisinage, sans déborder de l'image.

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
> [!INDICATION]
> Appliquer le théorème de Pythagore aux écarts entre les coordonnées.

#### Solution
```python
from math import sqrt

def Distance(CoordA, CoordB):
    return sqrt((CoordA[0]-CoordB[0])**2 + (CoordA[1]-CoordB[1])**2)
```

### Q44
> [!INDICATION]
> Choisir une valeur initiale qui ne puisse dépasser aucune des distances à examiner.

#### Solution
Toutes les distances sont positives ou nulles. On peut donc partir de zéro.

```python
Diametre = 0
```

### Q45
> [!INDICATION]
> Double boucle sur tous les couples de points du contour, mettre à jour le diamètre si la distance calculée est plus grande.

#### Solution
```python
Diametre = 0
for A in Contour:
    for B in Contour:
        d = Distance(A, B)
        if d > Diametre:
            Diametre = d
```

Le diamètre de l'armature est la plus grande distance euclidienne entre deux points distincts du contour. Les couples d'un point avec lui-même donnent une distance nulle et ne changent donc pas le maximum.

#### Compléments de cours — Partie III (redox, Pourbaix, Faraday, image)

**Corrosion aqueuse aérée du fer.** En milieu basique aéré (solution interstitielle du béton), la corrosion est une pile électrochimique : oxydation anodique $\mathrm{Fe \rightarrow Fe^{2+} + 2e^-}$ et réduction cathodique $\mathrm{O_2 + 2H_2O + 4e^- \rightarrow 4HO^-}$, suivie de la précipitation de $\mathrm{Fe(OH)_2}$ (Q37).

**Diagramme de Pourbaix.** Une frontière de précipitation est verticale. Pour une demi-équation de réduction qui consomme $m$ protons et $n$ électrons, la pente à 25 °C vaut $-0{,}059\,m/n$ V par unité de pH à activités des autres espèces fixées. Dans la figure 7, les horizontales se lisent à environ −0,60 V et +0,77 V.

Trois types de domaines : immunité (Fe métallique stable), corrosion (ions dissous Fe²⁺/Fe³⁺), passivation (oxydes/hydroxydes solides protecteurs). La carbonatation fait chuter le pH de ≈ 13 à ≈ 9, ce qui déplace le point de fonctionnement de la passivation vers la corrosion (Q39).

**Loi de Faraday et gonflement.** $m = MIt/(zF)$ (Q41a) ; comme $M_{\mathrm{Fe(OH)_2}}/\rho_2 > M_{\mathrm{Fe}}/\rho_1$, l'oxyde occupe un volume supérieur au métal consommé (× ≈ 3,7 avec les valeurs usuelles), ce qui crée des contraintes et l'écaillage (Q40). La section oxydée croît linéairement en $t$, donc $r(t) = K_r\sqrt{t+t_0}$ (Q41c).

**Traitement d'image binaire.** Image carrée $N_p\times N_p$, 0 = armature (noir), 1 = béton (blanc). Le contour est l'ensemble des pixels noirs ayant au moins un voisin blanc, y compris en diagonale (Q42) ; le diamètre s'obtient comme le maximum des distances euclidiennes entre points du contour (Q43–Q45).

## Bilan

**Méthodes à retenir** :

- **Chimie des solutions (Partie I)** : loi de Dalton ; loi de Henry composée $H = K_dK_{hyd}c^0/p^0$ (Q2–Q4) ; constantes de réactions acido-basiques en milieu basique $K = K_a/K_e$ (Q6) ; produits de solubilité (Q9–Q10).
  - Combinaison des constantes pour un équilibre global : $[\mathrm{H_2CO_3}] = c^0K_c/(K_1K_2K_p) = 10^{-14{,}7}$ mol/L (Q11) ; comparaison apport/équilibre pour le risque de carbonatation (Q12).
  - Électroneutralité + méthode de Newton en Python : $x = [\mathrm{HO^-}]$, $f$ et $f'$ explicites, $x \approx 2{,}71\times10^{-2}$ mol/L, $pH = 12{,}4$, $\mathrm{CO_3^{2-}}$ prédominant (Q13–Q18).
- **Transport-réaction et numérique (Partie II)** : loi de Fick $\vec{j} = -D\vec{\nabla}C$ (Q19) ; bilan de carbone (Q20) ; cinétique enchaînée $k_1 \ll k_2$ avec régime quasi stationnaire $[\mathrm{H_2CO_3}] \approx \alpha[\mathrm{CO_2\,(g)}]$, $\alpha = k_1/(k_2-k_1)$ (Q21–Q24).
  - Équation de transport (7) (Q25) ; différences finies (Taylor-Young, Euler explicite + centré) : $A = \Phi(1-S+\alpha S)$, $B = A - dt\,k_2\alpha - 2dt\,D_{\mathrm{CO_2}}/dx^2$, $C = D = dt\,D_{\mathrm{CO_2}}/dx^2$, récurrence (9) (Q29–Q33).
  - Fonction seuil `C_seuil` et tracé (Q34, Q36) ; le front atteint 15 cm vers 69 jours (figure 5, Q35).
- **Oxydoréduction et image (Partie III)** : demi-équations Fe/O₂ et précipité $\mathrm{Fe(OH)_2}$ (Q37) ; Pourbaix : béton sain → passivation, carbonaté → corrosion (Q38–Q39) ; $\delta V = n(M_{\mathrm{Fe(OH)_2}}/\rho_2 - M_{\mathrm{Fe}}/\rho_1)$ (Q40) ; Faraday $V_{\mathrm{ox}} = MIt/(zF\rho_2)$, $r(t) = K_r\sqrt{t+t_0}$ (Q41) ; contour d'une image binaire et diamètre = max des distances euclidiennes (Q42–Q45).

**Pré-requis à revoir** : loi de Henry et activités normalisées ; $pK_a$, prédominance, $K_e$ ; produits de solubilité et réactions de précipitation ; électroneutralité ; méthode de Newton (récurrence, critère d'arrêt) ; loi de Fick, équation de diffusion, régime quasi stationnaire ; Taylor-Young et différences finies (Euler explicite, schéma centré) ; demi-équations redox, diagramme de Pourbaix ; loi de Faraday ; bases du traitement d'image binaire.

**Questions classiques transposables** : Q11–Q12 (combiner des constantes d'équilibre, seuil de risque), Q13–Q18 (électroneutralité + Newton en Python), Q22–Q23 (intermédiaire en régime quasi stationnaire), Q29–Q33 (différences finies d'une équation de diffusion-réaction), Q38–Q39 (lecture d'un diagramme de Pourbaix), Q41 (Faraday + géométrie cylindrique), Q42–Q45 (contour et diamètre d'une image binaire).

**Unités de la simulation.** D'après l'épaisseur de la dalle et les axes de la figure 5, on exprime $dx$ en cm, $dt$ en jours et $D_{\mathrm{CO_2}}$ en cm²/jour. Si `k2` est exprimé en j⁻¹, le produit `k2 * T_max` vaut seulement 3 × 10⁻⁵. Le transitoire de Q23 ne serait donc pas achevé au bout de 100 jours. La simulation applique l'équation (7) dès le départ comme le demande le sujet.
