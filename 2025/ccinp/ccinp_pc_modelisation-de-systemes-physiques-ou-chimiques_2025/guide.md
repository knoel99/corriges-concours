# CCINP PC — Modélisation de systèmes physiques ou chimiques 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique filière PC (PC7MO), mutualisée avec E3A-Politech, session 2025 : durée **4 h**, **calculatrices interdites**, trois parties indépendantes et deux annexes (commandes usuelles de `numpy`/`matplotlib` en annexe 1, rappel de la méthode de Newton en annexe 2). Le sujet s'intitule « Impact de la carbonatation d'un béton sur son intégrité structurelle » : il modélise la carbonatation atmosphérique d'une **dalle en béton armé de 20 cm d'épaisseur**, posée sur un géotextile qui interdit tout échange de matière ou d'énergie avec le sol (problème plan, unidirectionnel selon l'épaisseur).

**Découpage et notions mobilisées** — 45 questions en trois parties :

- **Partie I — Acidification du milieu (Q1–Q18)** : chimie des solutions aqueuses. Loi de Dalton (pression partielle), dissolution d'un gaz et loi de Henry, hydratation du CO₂ en acide carbonique, couples acide-base $\mathrm{H_2CO_3/HCO_3^-/CO_3^{2-}}$, produits de solubilité de la portlandite et du carbonate de calcium, condition d'électroneutralité, puis résolution numérique de l'équation obtenue par la **méthode de Newton** en Python (Q14–Q17) pour trouver le pH.
- **Partie II — Propagation du front de carbonatation (Q19–Q36)** : transport et réaction. Première loi de Fick, bilan de l'élément carbone, cinétique réactionnelle à deux étapes ($k_1 \ll k_2$, régime quasi stationnaire), équation de transport (diffusion-réaction), puis **discrétisation par différences finies** (Taylor-Young, schéma d'Euler explicite) et complétion d'un script Python (`numpy`/`matplotlib`) ; lecture du front de carbonatation à la profondeur de l'armature.
- **Partie III — Oxydation des armatures (Q37–Q45)** : oxydoréduction et mécanique. Demi-équations, **diagramme de Pourbaix du fer**, variation de volume à l'oxydation (écaillage), **loi de Faraday** et évolution du rayon de l'armature, puis **traitement d'image** (contour d'une forme noire sur fond blanc, diamètre = plus grande distance euclidienne).

**Difficulté et gestion du temps** : 4 h pour 45 questions (~5 min/question en moyenne), beaucoup de questions courtes de calcul ou de cours (Q1–Q12, Q19–Q24, Q37–Q40) qui rapportent vite des points ; les questions Python (Q14–Q17, Q26–Q36, Q42–Q45) demandent de compléter des scripts — les écrire proprement au brouillon d'abord. Questions à ne pas manquer : Q11–Q12 (seuil de carbonatation), Q18 (pH), Q32 (schéma numérique), Q41 (Faraday), Q45 (diamètre).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (schémas, diagramme de Pourbaix figure 7, courbe du front figure 5) sont des images sans texte. Pour les questions qui s'y appuient (Q35, Q38), la méthode est donnée et la réponse déductible du texte, la limite étant signalée dans la revue. Aucune valeur non déductible du texte n'est inventée.

## Partie I — Acidification du milieu

Cette partie enchaîne la dissolution du CO₂ atmosphérique dans la solution interstitielle (Q1–Q12) et le calcul du pH par électroneutralité + Newton (Q13–Q18). **Rappels de cours** : loi de Dalton $p_i = x_i p_{tot}$ ; loi de Henry $[X_{aq}] \propto p_X$ à saturation ; constante d'équilibre avec activités normalisées ($c^0 = 1$ mol/L, $p^0 = 1$ bar) ; $K_a$ et $pK_a$ ; produit de solubilité ; $K_e = 10^{-14}$ à 25 °C ; une espèce prédomine tant que pH est de son côté du p$K_a$.

**I.1 — Risque de carbonatation à l'air ambiant**

### Q1
> [!INDICATION]
> Reconnaître la loi de Dalton : la pression partielle d'un gaz dans un mélange est sa fraction molaire fois la pression totale.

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
> Combiner les quatre constantes pour éliminer $[\mathrm{Ca^{2+}}]$, $[\mathrm{CO_3^{2-}}]$, $[\mathrm{HCO_3^-}]$ et ne garder que $[\mathrm{H_2CO_3}]$ : partir de $K_p$ et $K_c$ pour $[\mathrm{Ca^{2+}}][\mathrm{CO_3^{2-}}]$, puis remonter avec $K_2$ puis $K_1$.

> [!INDICATION]
> Avec $c^0 = 1$ mol/L : $[\mathrm{CO_3^{2-}}] = K_c/[\mathrm{Ca^{2+}}]$ et $[\mathrm{Ca^{2+}}] = K_p/[\mathrm{HO^-}]^2$, donc $[\mathrm{CO_3^{2-}}] = K_c[\mathrm{HO^-}]^2/K_p$ ; en déduire $[\mathrm{HCO_3^-}]$ puis $[\mathrm{H_2CO_3}]$. Le résultat ne dépend plus de $[\mathrm{HO^-}]$.

#### Solution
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

$$x_{\mathrm{CO_2}}^* = \frac{10^{-14{,}7}}{H\,p_{\mathrm{air}}}$$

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
> On doit retrouver une équation du type $f(x) = \frac{2K_p}{x^2} + \frac{K_e}{x} - \frac{2K_c}{K_2K_p}x^2 - \frac{K_c}{K_2K_p}x - x = 0$.

#### Solution
Avec $x = [\mathrm{HO^-}]$ (et $c^0 = 1$ mol/L) :

$$[\mathrm{H_3O^+}] = \frac{K_e}{x}$$

$$[\mathrm{Ca^{2+}}] = \frac{K_p}{x^2}$$

$$[\mathrm{HCO_3^-}] = \frac{K_c\,x}{K_2\,K_p}$$

$$[\mathrm{CO_3^{2-}}] = \frac{K_c\,x^2}{K_2\,K_p}$$

L'électroneutralité (1) donne :

$$\frac{K_e}{x} + \frac{2K_p}{x^2} = \frac{K_c\,x}{K_2\,K_p} + \frac{2K_c\,x^2}{K_2\,K_p} + x$$

soit bien l'équation (2) :

$$\boxed{f(x) = \frac{2K_p}{x^2} + \frac{K_e}{x} - \frac{2K_c}{K_2\,K_p}\,x^2 - \frac{K_c}{K_2\,K_p}\,x - x = 0}$$

### Q14
> [!INDICATION]
> Justifier l'intervalle de $x = [\mathrm{HO^-}]$ par les pH usuels (0 à 14). Pour le point de départ, remarquer que le terme dominant est $2K_p/x^2$ contre $x$ : l'équilibre approché $2K_p/x^2 \approx x$ donne $x_0 = (2K_p)^{1/3}$.

#### Solution
**a.** $x \in [10^{-14}; 1]$ mol/L (pH entre 0 et 14). Point de départ : $x_0 = (2K_p)^{1/3} \approx 2{,}7\times10^{-2}$ mol/L (pH ≈ 12,4), ou simplement `pH_depart = 12`.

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
    return 2*Kp/x**2 + Ke/x - 2*Kc*x**2/(K2*Kp) - Kc*x/(K2*Kp) - x
```

**b.** Dérivée terme à terme :

$$f'(x) = -\frac{4K_p}{x^3} - \frac{K_e}{x^2} - \frac{4K_c\,x}{K_2\,K_p} - \frac{K_c}{K_2\,K_p} - 1$$

**c.**

```python
def Derive(x):
    return -4*Kp/x**3 - Ke/x**2 - 4*Kc*x/(K2*Kp) - Kc/(K2*Kp) - 1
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
> Un seul appel : `OH_Sol = Newton(Fonction, Derive, OH_depart, ...)` avec une précision choisie (ex. `1e-10`).

#### Solution

```python
OH_Sol = Newton(Fonction, Derive, OH_depart, 1e-10)
```

qui renvoie bien `OH_Sol = 10**(-1.6)` (la racine est $(2K_p)^{1/3} \approx 10^{-1{,}57}$ mol/L).

### Q18
> [!INDICATION]
> $pH = -\log[\mathrm{H_3O^+}]$ et $[\mathrm{H_3O^+}] = K_e/[\mathrm{HO^-}]$, donc $pH = 14 + \log[\mathrm{HO^-}]$. Placer ce pH sur le diagramme de prédominance de Q7.

#### Solution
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

**Électroneutralité et méthode de Newton.** Toute solution aqueuse est électriquement neutre : somme des charges positives = somme des charges négatives, en comptant la multiplicité des charges (équation (1), avec le facteur 2 devant $[\mathrm{Ca^{2+}}]$ et $[\mathrm{CO_3^{2-}}]$). Après substitution des constantes, on obtient une équation scalaire $f(x) = 0$ (équation (2)) résolue par Newton (annexe 2) : $x_{i+1} = x_i - f(x_i)/f'(x_i)$, critère d'arrêt $|x_{i+1}-x_i| \le Er$. Ici le terme dominant est $2K_p/x^2$ (ions calcium) qui équilibre $[\mathrm{HO^-}]$, d'où $[\mathrm{HO^-}] \approx (2K_p)^{1/3}$ et $pH \approx 14 - \frac{1}{3}\log(2K_p) \approx 12{,}4$ (Q17–Q18).

## Partie II — Propagation du front de carbonatation

Cette partie met en équation la diffusion-réaction du CO₂ dans le béton (Q19–Q25), puis la résout numériquement par un schéma d'Euler explicite (Q26–Q36). **Rappels de cours** : loi de Fick $\vec{j} = -D\vec{\nabla}C$ ; bilan local $\partial C/\partial t = -\vec{\nabla}\cdot\vec{j}$ ; cinétique d'ordre 1, $dC/dt = -kC$ donne $C(t) = C_0e^{-kt}$ ; pour deux réactions enchaînées $A \xrightarrow{k_1} B \xrightarrow{k_2} C$ avec $k_1 \ll k_2$, l'intermédiaire $B$ reste en régime quasi stationnaire : $[B] \approx (k_1/k_2)[A]$ ; Taylor-Young et différences finies centrées.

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
> Ordre apparent 1 : $v = k_1[\mathrm{CO_2\,(g)}]$ ; le CO₂(g) est consommé par (3), donc $d[\mathrm{CO_2\,(g)}]/dt = -v$. Équation différentielle linéaire du premier ordre.

#### Solution
$$\frac{d[\mathrm{CO_2\,(g)}]}{dt} = -k_1\,[\mathrm{CO_2\,(g)}]$$

$$\boxed{[\mathrm{CO_2\,(g)}](t) = c_0\,e^{-k_1 t}}$$

### Q22
> [!INDICATION]
> Bilan de $\mathrm{H_2CO_3}$ : formé par (3) ($k_1[\mathrm{CO_2\,(g)}]$), consommé par (4) ($k_2[\mathrm{H_2CO_3}]$). Pour vérifier (6), dériver $y(t)$ et montrer que $y' + k_2 y = k_1[\mathrm{CO_2\,(g)}]$ avec $y(0)=0$.

#### Solution
$$\frac{d[\mathrm{H_2CO_3}]}{dt} = k_1[\mathrm{CO_2\,(g)}] - k_2[\mathrm{H_2CO_3}]$$

Avec $y(t) = \dfrac{c_0 k_1}{k_2-k_1}\left(e^{-k_1 t} - e^{-k_2 t}\right)$ :

$$\frac{dy}{dt} = \frac{c_0 k_1}{k_2-k_1}\left(-k_1 e^{-k_1 t} + k_2 e^{-k_2 t}\right)$$

$$\frac{dy}{dt} + k_2\,y = c_0\,k_1\,e^{-k_1 t}$$

Comme $[\mathrm{CO_2\,(g)}](t) = c_0 e^{-k_1 t}$ (Q21) :

$$\frac{dy}{dt} + k_2\,y = k_1[\mathrm{CO_2\,(g)}]$$

et $y(0) = 0$ : (6) est bien la solution.

### Q23
> [!INDICATION]
> $k_1 \ll k_2$ : le terme $e^{-k_2 t}$ s'éteint beaucoup plus vite que $e^{-k_1 t}$. Après un temps de l'ordre de $1/k_2$, il reste $y \approx \frac{c_0k_1}{k_2-k_1}e^{-k_1t}$, à comparer à $[\mathrm{CO_2\,(g)}] = c_0e^{-k_1t}$.

#### Solution
Pour $t \gg 1/k_2$ :

$$[\mathrm{H_2CO_3}](t) \approx \frac{c_0 k_1}{k_2-k_1}\,e^{-k_1 t}$$

$$\boxed{[\mathrm{H_2CO_3}] = \alpha\,[\mathrm{CO_2\,(g)}]}$$

$$\alpha = \frac{k_1}{k_2-k_1}$$

$$\alpha \approx \frac{k_1}{k_2}$$

après un intervalle de temps de l'ordre de $1/k_2$ (régime quasi stationnaire de l'intermédiaire $\mathrm{H_2CO_3}$).

> [!METHODE]
> Régime quasi stationnaire de l'intermédiaire d'une réaction enchaînée : $[B] \approx (k_1/k_2)[A]$ quand $k_2 \gg k_1$.

### Q24
> [!INDICATION]
> Vitesse d'apparition de $\mathrm{CaCO_3}$ = vitesse de la réaction (4), d'ordre 1 par rapport à $\mathrm{H_2CO_3}$ ; conclure avec Q23.

#### Solution
$$\frac{dN_{\mathrm{CaCO_3}}}{dt} = k_2\,[\mathrm{H_2CO_3\,(aq)}]$$

$$\boxed{\frac{dN_{\mathrm{CaCO_3}}}{dt} = k_2\,\alpha\,[\mathrm{CO_2\,(g)}]}$$

### Q25
> [!INDICATION]
> **a.** Le carbone ne se transporte que par diffusion gazeuse : le bilan local $\partial N_C/\partial t = -\partial j/\partial x$ avec la loi de Fick donne une équation de diffusion. **b.** Dériver (5) par rapport au temps, utiliser Q23 et Q24, égaler avec **a**.

#### Solution
**a.** Bilan local de carbone :

$$\frac{\partial N_C}{\partial t} = -\frac{\partial j_{\mathrm{CO_2}}}{\partial x}$$

$$\boxed{\frac{\partial N_C}{\partial t} = D_{\mathrm{CO_2}}\,\frac{\partial^2[\mathrm{CO_2\,(g)}]}{\partial x^2}}$$

**b.** En dérivant (5) par rapport au temps (Q23 : $[\mathrm{H_2CO_3}] = \alpha[\mathrm{CO_2\,(g)}]$ ; Q24) :

$$\frac{\partial N_C}{\partial t} = \Phi(1-S)\frac{\partial[\mathrm{CO_2\,(g)}]}{\partial t} + \Phi S\,\alpha\,\frac{\partial[\mathrm{CO_2\,(g)}]}{\partial t} + k_2\alpha[\mathrm{CO_2\,(g)}]$$

En égalant avec **a**, on retrouve l'équation de transport (7) :

$$\boxed{\Phi(1-S+\alpha S)\,\frac{\partial[\mathrm{CO_2\,(g)}]}{\partial t} + k_2\alpha\,[\mathrm{CO_2\,(g)}] = D_{\mathrm{CO_2}}\,\frac{\partial^2[\mathrm{CO_2\,(g)}]}{\partial x^2}}$$

**II.2 — Résolution numérique de l'équation de transport**

### Q26
> [!INDICATION]
> Un tableau 2D à $N_T$ lignes (temps) et $N_x$ colonnes (espace), rempli de zéros : `np.zeros((N_T, N_x))`.

#### Solution
Instruction 1 :

```python
C_CO2 = np.zeros((N_T, N_x))
```

### Q27
> [!INDICATION]
> Conditions : concentration nulle à $t=0$ sauf en surface ($C_0$) ; en surface $c = C_0$ imposée ; au fond (géotextile) flux nul, soit $\partial c/\partial x = 0$, que l'on discrétise en recopiant la dernière colonne sur l'avant-dernière.

#### Solution
- **Condition initiale** : $c(x,0) = 0$ pour $x>0$, $c(0,0) = C_0$ ;
- **Conditions aux limites** : $c(0,t) = C_0$ et $c_{i,N_x-1} = c_{i,N_x-2}$ (flux nul en $x = L_{max}$).

```python
for i in range(N_T):
    C_CO2[i,0] = C0
    C_CO2[i,N_x-1] = C_CO2[i,N_x-2]
C_CO2[0,:] = 0
C_CO2[0,0] = C0
```

### Q28
> [!INDICATION]
> Les grilles sont uniformes : $dx = L_{max}/N_x$, $dt = T_{max}/N_T$. (Unités usuelles ici : cm et jour, la dalle faisant 20 cm et la figure 5 étant graduée en jours.)

#### Solution
```python
dx = L_max/N_x      # Instruction 3.a : 20/50 = 0,4 (cm)
dt = T_max/N_T      # Instruction 3.b : 100/1000 = 0,1 (jour)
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

Valeurs numériques : $A = 5{,}15\times10^{-4}$, $C = D \approx 2{,}49\times10^{-4}$, $B \approx 1{,}7\times10^{-5}$.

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
> Instruction 5 : appliquer (9) pour remplir le tableau, boucle sur `i` de 0 à N_T-2 et `j` de 1 à N_x-2 (les bords sont fixés par les conditions aux limites).

#### Solution
```python
C_CO2[i+1,j] = (B*C_CO2[i,j] + C*C_CO2[i,j-1] + D*C_CO2[i,j+1])/A
```

### Q34
> [!INDICATION]
> Pour chaque instant `i`, parcourir les profondeurs `j` ; dès que la concentration passe sous `Vseuil`, stocker la profondeur `j*dx` dans `Res[i]` et sortir de la boucle interne (`break`). Si le seuil n'est jamais atteint, `Res[i]` reste à 0 (tableau initialisé à zéro).

#### Solution
```python
def C_seuil(C, Vseuil):
    Res = np.zeros(N_T)                    # Instruction 6.a
    for i in range(N_T):                   # Instruction 6.b
        for j in range(N_x):               # Instruction 6.c
            if C[i,j] < Vseuil:            # Instruction 6.d
                Res[i] = j*dx              # Instruction 6.e
                break
    return Res
```

### Q35
> [!INDICATION]
> L'armature est à 15 cm : lire sur la figure 5 l'instant où la courbe du front atteint 15 cm (intersection avec la droite horizontale 15 cm).

#### Solution
$$\boxed{\mathrm{Front}(t) = 15\ \mathrm{cm} \ \Rightarrow\ t_{\text{risque}} \text{ lu sur la figure 5}}$$

La figure 5 étant une image non OCRisée dans l'extraction du sujet, la valeur numérique est une lecture graphique (intersection de la courbe rouge avec la profondeur 15 cm) ; la méthode est donnée ci-dessus et la limite est signalée dans la revue. Aucune valeur non déductible du texte n'est avancée ici.

### Q36
> [!INDICATION]
> **a.** `np.linspace(0, T_max, N_T)` pour les temps, `C_seuil(C_CO2, 4e-4)` pour le front. **b–e.** `plt.plot` en rouge continu `'-r'`, puis `xlabel`, `ylabel`, `title` avec les libellés demandés.

#### Solution
**a.** `LT = np.linspace(0, T_max, N_T)` et `Front = C_seuil(C_CO2, 4e-4)`

**b.** `plt.plot(LT, Front, '-r')`

**c.** `plt.xlabel('Temps (jours)')`

**d.** `plt.ylabel('Profondeur (cm)')`

**e.** `plt.title('Profondeur de carbonatation')`

#### Compléments de cours — Partie II (transport, réaction, différences finies)

**Loi de Fick et équation de diffusion.** $\vec{j} = -D\vec{\nabla}C$ ; avec un bilan local sans réaction, $\partial C/\partial t = D\,\partial^2C/\partial x^2$ en 1D (Q19, Q25a). Le front de diffusion avance en $\sqrt{Dt}$.

**Diffusion-réaction et régime quasi stationnaire.** Quand une espèce intermédiaire réagit beaucoup plus vite qu'elle ne se forme ($k_2 \gg k_1$), sa concentration s'ajuste instantanément : $[\mathrm{H_2CO_3}] = \alpha[\mathrm{CO_2\,(g)}]$ avec $\alpha = k_1/(k_2-k_1)$ (Q22–Q23). L'équation (7) est alors une équation de diffusion-réaction avec terme puits $k_2\alpha[\mathrm{CO_2\,(g)}]$ et porosité effective $\Phi(1-S+\alpha S)$.

**Différences finies et schéma d'Euler explicite.** Taylor-Young à l'ordre 1 en temps, à l'ordre 2 en espace (Q29–Q31) : $\partial c/\partial t \approx (c_{i+1,j}-c_{i,j})/dt$ (décentré avant) et $\partial^2c/\partial x^2 \approx (c_{i,j+1}-2c_{i,j}+c_{i,j-1})/dx^2$ (centré). La récurrence (9) s'obtient en isolant $c_{i+1,j}$ (Q32). Conditions aux limites de Dirichlet ($c = C_0$ en surface) et de Neumann nulle ($c_{N_x-1} = c_{N_x-2}$ au fond, Q27).

**Seuils et lecture graphique.** `C_seuil` renvoie, pour chaque instant, la première profondeur où $c < V_{seuil}$ (0 sinon) ; le tracé `Front = f(t)` se lit à la profondeur visée (15 cm, Q35).

## Partie III — Oxydation des armatures

Dernière partie : oxydoréduction de l'armature de fer dans la solution interstitielle (Q37–Q41), puis validation numérique par traitement d'image (Q42–Q45). **Rappels de cours** : demi-équations redox (conservation de la charge par les électrons) ; diagramme de Pourbaix $E = f(pH)$ (frontières horizontales sans $\mathrm{H^+}$, pente $-0{,}059$ V/pH avec $\mathrm{H^+}$) ; domaines d'immunité, corrosion, passivation ; loi de Faraday $m = MIt/(zF)$ ; en traitement d'image binaire, le contour d'un objet noir est l'ensemble des pixels noirs ayant au moins un voisin blanc.

**III.1 — Oxydation de l'armature**

### Q37
> [!INDICATION]
> Oxydation anodique : le fer métal cède des électrons (Fe → Fe²⁺ + 2e⁻). Réduction cathodique en milieu aéré basique : le dioxygène dissous est réduit en ions hydroxyde. Le précipité vient de la réaction des Fe²⁺ formés avec les HO⁻.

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
> Tracer $E = f(pH)$ : horizontales pour $\mathrm{Fe/Fe^{2+}}$ et $\mathrm{Fe^{2+}/Fe^{3+}}$, droites de pente $-0{,}059$ V/pH pour les frontières avec les hydroxydes. Placer Fe en bas (immunité), Fe²⁺ et Fe³⁺ au centre/haut à gauche (corrosion), Fe(OH)₂ et Fe(OH)₃ à droite (passivation).

#### Solution
Placement des espèces (figure 7, espèces dissoutes à $10^{-6}$ mol/L) :

| Espèce | Domaine |
|---|---|
| $\mathrm{Fe}$ | immunité : bas du diagramme, sous $\mathrm{Fe/Fe^{2+}}$ et $\mathrm{Fe/Fe(OH)_2}$ |
| $\mathrm{Fe^{2+}}$ | corrosion : centre, potentiels modérés, pH acides à neutres |
| $\mathrm{Fe^{3+}}$ | corrosion : hauts potentiels ($E > 0{,}77$ V), pH acides |
| $\mathrm{Fe(OH)_2}$ | passivation : pH basiques, au-dessus de Fe, sous $\mathrm{Fe(OH)_3}$ |
| $\mathrm{Fe(OH)_3}$ | passivation : domaine supérieur droit |

Repères : $E(\mathrm{Fe^{2+}/Fe}) = -0{,}44 + 0{,}03\log[\mathrm{Fe^{2+}}]$ (horizontale), $E(\mathrm{Fe^{3+}/Fe^{2+}}) = +0{,}77$ V (horizontale), frontières avec les hydroxydes de pente $-0{,}059$ V/pH.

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
> **a.** Faraday : $m(t) = MIt/(zF)$ avec $z = 2$ ; diviser par $\rho_2$ pour le volume. **b.** Le volume d'oxyde est la couronne du cylindre : $\pi L(r(t)^2 - r_s^2)$. **c.** Égaler, tirer $r(t)^2$ (affine en $t$), puis prendre la racine carrée.

#### Solution
**a.**

$$m(t) = \frac{M\,I\,t}{z\,F}$$

$$V_{\mathrm{ox}}(t) = \frac{m(t)}{\rho_2}$$

$$\boxed{V_{\mathrm{ox}}(t) = \frac{M\,I\,t}{z\,F\,\rho_2}}$$

**b.**

$$\boxed{V_{\mathrm{ox}}(t) = \pi\,L\left(r(t)^2 - r_s^2\right)}$$

**c.** En égalant :

$$r(t)^2 = r_s^2 + \frac{M\,I}{\pi\,L\,z\,F\,\rho_2}\,t$$

$$\boxed{r(t) = K_r\sqrt{t + t_0}}$$

$$K_r = \sqrt{\frac{M\,I}{\pi\,L\,z\,F\,\rho_2}}$$

$$t_0 = \frac{\pi\,L\,r_s^2\,z\,F\,\rho_2}{M\,I}$$

$$t_0 = \frac{r_s^2}{K_r^2}$$

> [!METHODE]
> La section $\pi r^2$ croît **linéairement** en temps (Faraday), donc le rayon croît en racine carrée : loi parabolique classique de la croissance d'une couche d'oxyde.

**III.2 — Validation numérique**

### Q42
> [!INDICATION]
> Un pixel du contour est un pixel noir (0) ayant au moins un voisin blanc (1) parmi ses 4 voisins. Initialiser une liste vide, parcourir le tableau, tester la condition, stocker `[i,j]`.

#### Solution
```python
Contour = []                                                         # Instruction 1
for i in range(N_px):                                                # Instruction 2
    for j in range(N_px):                                            # Instruction 3
        I = image[i,j]
        if I==0 and (image[i-1,j]==1 or image[i+1,j]==1 or image[i,j-1]==1 or image[i,j+1]==1):  # Instruction 4
            Contour.append([i,j])                                    # Instruction 5
```

### Q43
> [!INDICATION]
> Distance euclidienne entre deux points du plan : racine de la somme des carrés des écarts de coordonnées.

#### Solution
```python
from math import sqrt

def Distance(CoordA, CoordB):
    return sqrt((CoordA[0]-CoordB[0])**2 + (CoordA[1]-CoordB[1])**2)
```

### Q44
> [!INDICATION]
> Avant de chercher le maximum des distances, initialiser la variable qui le retiendra à 0.

#### Solution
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

Le diamètre de l'armature est la plus grande distance euclidienne entre deux points du contour.

#### Compléments de cours — Partie III (redox, Pourbaix, Faraday, image)

**Corrosion aqueuse aérée du fer.** En milieu basique aéré (solution interstitielle du béton), la corrosion est une pile électrochimique : oxydation anodique $\mathrm{Fe \rightarrow Fe^{2+} + 2e^-}$ et réduction cathodique $\mathrm{O_2 + 2H_2O + 4e^- \rightarrow 4HO^-}$, suivie de la précipitation de $\mathrm{Fe(OH)_2}$ (Q37).

**Diagramme de Pourbaix.** $E = f(pH)$ à 25 °C ; frontières horizontales quand seuls des électrons sont échangés ($\mathrm{Fe/Fe^{2+}}$ à ≈ −0,44 V, $\mathrm{Fe^{3+}/Fe^{2+}}$ à +0,77 V), droites de pente $-0{,}059$ V/pH quand des $\mathrm{H^+}$ interviennent (frontières avec $\mathrm{Fe(OH)_2}$, $\mathrm{Fe(OH)_3}$). Trois types de domaines : immunité (Fe métallique stable), corrosion (ions dissous Fe²⁺/Fe³⁺), passivation (oxydes/hydroxydes solides protecteurs). La carbonatation fait chuter le pH de ≈ 13 à ≈ 9, ce qui déplace le point de fonctionnement de la passivation vers la corrosion (Q39).

**Loi de Faraday et gonflement.** $m = MIt/(zF)$ (Q41a) ; comme $M_{\mathrm{Fe(OH)_2}}/\rho_2 > M_{\mathrm{Fe}}/\rho_1$, l'oxyde occupe un volume supérieur au métal consommé (× ≈ 3,7 avec les valeurs usuelles), ce qui crée des contraintes et l'écaillage (Q40). La section oxydée croît linéairement en $t$, donc $r(t) = K_r\sqrt{t+t_0}$ (Q41c).

**Traitement d'image binaire.** Image carrée $N_{px}\times N_{px}$, 0 = armature (noir), 1 = béton (blanc). Le contour est l'ensemble des pixels noirs ayant au moins un voisin blanc (Q42) ; le diamètre s'obtient comme le maximum des distances euclidiennes entre points du contour (Q43–Q45).

## Bilan

**Méthodes à retenir** :

- **Chimie des solutions (Partie I)** : loi de Dalton ; loi de Henry composée $H = K_dK_{hyd}c^0/p^0$ (Q2–Q4) ; constantes de réactions acido-basiques en milieu basique $K = K_a/K_e$ (Q6) ; produits de solubilité (Q9–Q10) ; combinaison des constantes pour un équilibre global : $[\mathrm{H_2CO_3}] = K_c/(K_1K_2K_p) = 10^{-14{,}7}$ mol/L (Q11) ; comparaison apport/équilibre pour le risque de carbonatation (Q12) ; électroneutralité + méthode de Newton en Python : $x = [\mathrm{HO^-}]$, $f$ et $f'$ explicites, `OH_Sol = 10**(-1.6)`, $pH = 12{,}4$, $\mathrm{CO_3^{2-}}$ prédominant (Q13–Q18).
- **Transport-réaction et numérique (Partie II)** : loi de Fick $\vec{j} = -D\vec{\nabla}C$ (Q19) ; bilan de carbone (Q20) ; cinétique enchaînée $k_1 \ll k_2$ avec régime quasi stationnaire $[\mathrm{H_2CO_3}] = \alpha[\mathrm{CO_2\,(g)}]$, $\alpha = k_1/(k_2-k_1)$ (Q21–Q24) ; équation de transport (7) (Q25) ; différences finies (Taylor-Young, Euler explicite + centré) : $A = \Phi(1-S+\alpha S)$, $B = A - dt\,k_2\alpha - 2dtD/dx^2$, $C = D = dtD/dx^2$, récurrence (9) (Q29–Q33) ; fonction seuil `C_seuil` et tracé (Q34, Q36) ; lecture du front à 15 cm sur la figure 5 (Q35).
- **Oxydoréduction et image (Partie III)** : demi-équations Fe/O₂ et précipité $\mathrm{Fe(OH)_2}$ (Q37) ; Pourbaix : béton sain → passivation, carbonaté → corrosion (Q38–Q39) ; $\delta V = n(M_{\mathrm{Fe(OH)_2}}/\rho_2 - M_{\mathrm{Fe}}/\rho_1)$ (Q40) ; Faraday $V_{\mathrm{ox}} = MIt/(zF\rho_2)$, $r(t) = K_r\sqrt{t+t_0}$ (Q41) ; contour d'une image binaire et diamètre = max des distances euclidiennes (Q42–Q45).

**Pré-requis à revoir** : loi de Henry et activités normalisées ; $pK_a$, prédominance, $K_e$ ; produits de solubilité et réactions de précipitation ; électroneutralité ; méthode de Newton (récurrence, critère d'arrêt) ; loi de Fick, équation de diffusion, régime quasi stationnaire ; Taylor-Young et différences finies (Euler explicite, schéma centré) ; demi-équations redox, diagramme de Pourbaix ; loi de Faraday ; bases du traitement d'image binaire.

**Questions classiques transposables** : Q11–Q12 (combiner des constantes d'équilibre, seuil de risque), Q13–Q18 (électroneutralité + Newton en Python), Q22–Q23 (intermédiaire en régime quasi stationnaire), Q29–Q33 (différences finies d'une équation de diffusion-réaction), Q38–Q39 (lecture d'un diagramme de Pourbaix), Q41 (Faraday + géométrie cylindrique), Q42–Q45 (contour et diamètre d'une image binaire).

**Limites** : figures 1 à 9 extraites en images non OCRisées (notamment figure 5 pour Q35 et figure 7 pour Q38) : méthodes données, réponses déductibles du texte, aucune valeur inventée — le détail est dans la revue. Unités de $dx$, $dt$, $D_{\mathrm{CO_2}}$ non précisées dans l'extraction : on a pris cm, jour, cm²/jour (dalle de 20 cm, figure 5 en jours).
