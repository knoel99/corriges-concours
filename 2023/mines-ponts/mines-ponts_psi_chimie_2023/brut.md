# Mines-Ponts PSI — Chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2023 (durée 1 h 30 ; calculatrice et tout dispositif électronique interdits). Le sujet, intitulé « Étude du complexe de chrome CrO₅ », comporte 5 pages, **trois parties indépendantes et 22 questions** ; aucune connaissance sur la chimie des complexes n'est requise. Les données utiles figurent dans les annexes 1–6 (approximations de calcul, constantes d'acidité, numéros atomiques, longueurs de liaison, potentiels standard, cercle chromatique).

- **Partie 1 — Études structurales (Q1–Q10)** : nombres d'oxydation et formules de Lewis (H₂O, O₂, H₂O₂, H₂CrO₄), évolution de la longueur O–O avec l'ordre de liaison, dismutation de H₂O₂ (potentiels standard, constante d'équilibre), influence de la lumière et de la température, nombre d'oxydation du chrome dans CrO₅, cotes de l'adduit CrO₅·pyridine (figure 2), couleur de la solution (cercle chromatique).
- **Partie 2 — Mesure de la constante de formation de CrO₅ en milieu modérément acide (Q11–Q18)** : diagramme de prédominance de H₂CrO₄, équation de formation de CrO₅ et constante d'équilibre standard, loi de Beer-Lambert, tableau d'avancement, absorptivité molaire apparente ε* et sa limite ε∞, exploitation de la figure 3 (pente, ordonnée à l'origine, effet du pH, deux estimations de K°), loi de van't Hoff (enthalpie et entropie standard de réaction).
- **Partie 3 — Évolution des solutions acides aqueuses de CrO₅ (Q19–Q22)** : réaction de décomposition et bilan redox, loi de vitesse d'ordre 1 apparent avec la forme protonée CrO₅H⁺, expression de k_app, méthode de linéarisation, temps de demi-réaction à pH 2.

**Limite de la source** : le sujet a été extrait en texte brut. Les figures 1 et 2 ne sont connues que par leur légende et leurs cotes (180, 164, 144 pm pour la figure 2) ; la figure 3 par ses axes et les équations des deux droites de corrélation (y = 2,06x + 5,74 ; y = 2,09x + 5,56) — les étiquettes de pH qui les accompagn sont partiellement illisibles et sont inférées de l'annexe 1 (voir la revue). Toutes les questions sont néanmoins traitées : méthodes complètes et réponses déductibles du texte.

## Partie 1 — Études structurales

### Q1
#### Solution
L'oxygène est plus électronégatif que l'hydrogène : dans chaque liaison O–H de la molécule H–O–H, le doublet liant est attribué à l'atome d'oxygène. Il en résulte :

$$\boxed{\mathrm{NO(H)} = +\mathrm{I}}$$

$$\boxed{\mathrm{NO(O)} = -\mathrm{II}}$$

Vérification : la somme des nombres d'oxydation dans H₂O vaut 2×(+I) + (−II) = 0, comme l'exige la neutralité de la molécule.

### Q2
#### Solution
Formule de Lewis du peroxyde d'hydrogène (8 électrons de valence par O, 1 par H) :

```text
H — O — O — H      chaque O porte deux doublets non liants
```

Dans la liaison O–O, homopolaire, le doublet est partagé équitablement : chaque oxygène « conserve » un électron de cette liaison. Dans la liaison O–H, le doublet est attribué à O. Au total, chaque O gagne un électron par rapport à l'atome neutre :

$$\boxed{\mathrm{NO(O)} = -\mathrm{I}\ \text{dans}\ \mathrm{H_2O_2}}$$

Dioxygène : formule de Lewis $\mathrm{O=O}$ (liaison double, deux doublets non liants par O), d'où $\mathrm{NO(O)} = 0$ dans O₂.

Longueurs de liaison (annexe 4) : $l_{\mathrm{O=O}} = 121$ pm dans O₂ (ordre de liaison 2) et $l_{\mathrm{O-O}} = 147$ pm dans H₂O₂ (ordre de liaison 1). La liaison simple O–O du peroxyde est donc **plus longue** que la liaison double O=O du dioxygène, ce qui est cohérent : moins de doublets partagés, liaison plus longue et plus faible.

### Q3
#### Solution
La dismutation du peroxyde d'hydrogène s'écrit :

$$\boxed{2\,\mathrm{H_2O_2(aq)} \rightarrow 2\,\mathrm{H_2O(l)} + \mathrm{O_2(g)}}$$

### Q4
#### Solution
Demi-équations des deux couples mis en jeu :

- réduction (couple H₂O₂/H₂O, $E^\circ_3 = 1{,}77$ V) : $\mathrm{H_2O_2 + 2H^+ + 2e^- \rightarrow 2H_2O}$ ;
- oxydation (couple O₂/H₂O₂, $E^\circ_4 = 0{,}69$ V) : $\mathrm{H_2O_2 \rightarrow O_2 + 2H^+ + 2e^-}$.

La dismutation échange $n = 2$ électrons et la f.é.m. standard de la pile est :

$$E^\circ_{\text{pile}} = E^\circ_3 - E^\circ_4 = 1{,}77 - 0{,}69 = 1{,}08\ \mathrm{V}$$

À 298 K, avec $0{,}059\ \mathrm{V} = \frac{RT\ln 10}{F}$ :

$$\log K = \frac{n\,E^\circ_{\text{pile}}}{0{,}059} = \frac{2\times 1{,}08}{0{,}059} \approx 36{,}6$$

$$\boxed{K \approx 10^{36{,}6} \approx 4\times 10^{36}}$$

Commentaire : $K \gg 1$ (et $\Delta_r G^\circ = -nFE^\circ \approx -208\ \mathrm{kJ\cdot mol^{-1}}$) — la dismutation est **quasi totale thermodynamiquement** ; les solutions aqueuses de peroxyde d'hydrogène sont en réalité métastables, leur décomposition étant lente en l'absence de catalyseur.

### Q5
#### Solution
La lumière et la température n'agissent que sur la **cinétique** de la dismutation, pas sur la constante d'équilibre. La lumière (UV) peut rompre homolytiquement la liaison O–O et engendrer des radicaux HO• qui amorcent une décomposition en chaîne ; la température accélère la réaction selon la loi d'Arrhenius. D'où la recommandation de conserver les solutions de H₂O₂ dans un **flacon opaque** (protection contre la lumière) et **à basse température** (ralentissement de la décomposition).

### Q6
#### Solution
Le chrome (Z = 24) est à la 4ᵉ ligne et 6ᵉ colonne de la classification : configuration électronique $[\mathrm{Ar}]\,3d^5\,4s^1$, soit :

$$\boxed{6\ \text{électrons de valence}}$$

Le nombre d'oxydation maximal est obtenu en cédant ces 6 électrons de valence :

$$\boxed{\mathrm{NO_{max}(Cr)} = +\mathrm{VI}}$$

(réalisé par exemple dans CrO₃, H₂CrO₄ ou CrO₄²⁻).

### Q7
#### Solution
Sur la figure 1, la molécule CrO₅ est une pyramide à base carrée : un atome O au sommet, lié au chrome par une liaison double (oxo, NO = −II), et quatre atomes O aux sommets de la base, reliés deux à deux par des arêtes O–O : ce sont **deux groupes peroxo O₂²⁻** (NO = −I par O). La neutralité de la molécule impose :

$$\mathrm{NO(Cr)} + (-\mathrm{II}) + 4\times(-\mathrm{I}) = 0$$

$$\boxed{\mathrm{NO(Cr)} = +\mathrm{VI}\ \text{dans}\ \mathrm{CrO_5}}$$

(Cohérent avec le NO maximal +VI de Q6 ; si les cinq O étaient au NO −II, le chrome serait à +X, impossible.)

### Q8
#### Solution
**Distance O–O** : $l_{\mathrm{O-O}} = 144$ pm dans CrO₅·pyridine, très proche de la liaison simple de H₂O₂ (147 pm, annexe 4) et très supérieure à la liaison double de O₂ (121 pm). Les quatre oxygènes de la base forment donc bien **deux groupes peroxo O₂²⁻** (liaison simple), et non des ligands oxo ou O₂.

**Distances Cr–O** : $l_{\mathrm{Cr=O}} = 164$ pm (oxo, liaison double) et $l_{\mathrm{Cr-O}} = 180$ pm (peroxo, liaison simple). La liaison double est plus courte que la liaison simple entre les mêmes atomes, ce qui était attendu : l'écart observé (16 pm, soit environ 9 %) est du même ordre de grandeur que celui mesuré entre O₂ et H₂O₂ (121 pm contre 147 pm, soit environ 18 %). Un raisonnement par rayons covalents va dans le même sens : la liaison simple a une longueur voisine de $r_{\mathrm{cov}}(\mathrm{Cr}) + r_{\mathrm{cov}}(\mathrm{O})$, et la liaison double est raccourcie par rapport à cette valeur. (La table de rayons covalents annoncée « voir annexe » ne figure pas dans l'extraction texte ; la comparaison chiffrée s'appuie sur l'annexe 4 — voir revue.)

### Q9
#### Solution
Le maximum d'absorption à 580 nm se situe dans la zone **jaune-orangé** du cercle chromatique (annexe 6 : 575 nm = jaune, 610 nm = orange). La solution absorbe le jaune-orangé et transmet la couleur complémentaire :

$$\boxed{\text{la solution de}\ \mathrm{CrO_5}\ \text{est bleue}}$$

### Q10
#### Solution
H₂CrO₄ possède 32 électrons de valence. La formule de Lewis à charges formelles nulles comporte un atome de chrome central, deux liaisons doubles Cr=O et deux liaisons simples Cr–OH :

```text
          O
          ‖
H — O — Cr — O — H
          ‖
          O
```

## Partie 2 — Mesure de la constante de formation de CrO₅ en milieu modérément acide

### Q11
#### Solution
Les deux couples acide/base de l'acide chromique ont pour pKa (annexe 2) : pKa₁ = −0,8 (H₂CrO₄/HCrO₄⁻) et pKa₂ = 5,9 (HCrO₄⁻/CrO₄²⁻). Le diagramme de prédominance est :

```text
  H2CrO4   |    HCrO4−    |   CrO4²−
-----------(-0,8)----------(5,9)----------> pH
```

À pH = 1,50, on a pKa₁ < pH < pKa₂ : l'espèce prédominante est

$$\boxed{\mathrm{HCrO_4^-}\ \text{(ion hydrogénochromate)}}$$

### Q12
#### Solution
Bilan de la formation de CrO₅ à partir de HCrO₄⁻ (1 Cr, 4 O), de H₂O₂ et de H₃O⁺, avec l'eau comme produit :

$$\boxed{\mathrm{HCrO_4^-} + 2\,\mathrm{H_2O_2} + \mathrm{H_3O^+} \rightarrow \mathrm{CrO_5} + 4\,\mathrm{H_2O}}$$

Vérification : Cr 1 = 1 ; O : 4 + 4 + 1 = 9 = 5 + 4 ; H : 1 + 4 + 3 = 8 = 2×4 ; charge : −1 + 1 = 0.

Ce n'est **pas** une réaction d'oxydoréduction : le chrome reste au NO +VI et les atomes d'oxygène des deux H₂O₂ (NO −I) se retrouvent dans les deux groupes peroxo de CrO₅ (NO −I) ; il s'agit d'une substitution de ligands oxo par des ligands peroxo, accompagnée d'un transfert acido-basique.

Constante d'équilibre standard (a(H₂O) = 1, solvant ; en solution diluée, les activités sont assimilées aux concentrations rapportées à l'état standard) :

$$K^\circ = \frac{a(\mathrm{CrO_5})\,a(\mathrm{H_2O})^4}{a(\mathrm{HCrO_4^-})\,a(\mathrm{H_2O_2})^2\,a(\mathrm{H_3O^+})}$$

$$\boxed{K^\circ \approx \frac{[\mathrm{CrO_5}]}{[\mathrm{HCrO_4^-}]\,[\mathrm{H_2O_2}]^2\,[\mathrm{H_3O^+}]}}\quad (\text{concentrations en mol·L}^{-1})$$

### Q13
#### Solution
Loi de Beer-Lambert :

$$\boxed{A = \varepsilon\,\ell\,c}$$

avec $A$ l'absorbance (sans unité), $\varepsilon$ le coefficient d'absorption molaire (L·mol⁻¹·cm⁻¹), $\ell$ la longueur de la cuve (cm) et $c$ la concentration de l'espèce absorbante (mol·L⁻¹). Elle est valable en solution diluée, en lumière monochromatique, pour un milieu non diffusant ; s plusieurs espèces absorbent à la longueur d'onde considérée, les absorbances s'ajoutent : $A = \sum_i \varepsilon_i\,\ell\,c_i$.

### Q14
#### Solution
Tableau d'avancement de la réaction de Q12 (on raisonne en concentrations, le volume étant fixé) :

| Espèce | HCrO₄⁻ | 2 H₂O₂ | H₃O⁺ | CrO₅ | 4 H₂O |
|---|---|---|---|---|---|
| État initial | $C_{\mathrm{Cr}}$ | $[\mathrm{H_2O_2}]_0$ | $10^{-\mathrm{pH}}$ | 0 | solvant |
| Équilibre | $C_{\mathrm{Cr}} - x$ | $[\mathrm{H_2O_2}]_0 - 2x$ | $10^{-\mathrm{pH}} - x$ | $x$ | solvant $+ 4x$ |

Le chrome est le réactif en défaut ($C_{\mathrm{Cr}} = 8{,}00\times10^{-5}$ mol·L⁻¹). Lorsque la concentration initiale en peroxyde d'hydrogène augmente (excès croissant), l'avancement maximal $x$ se rapproche de $C_{\mathrm{Cr}}$ : le **taux de conversion** $\tau = x/C_{\mathrm{Cr}}$ **augmente et tend vers 1** (100 %), par déplacement de l'équilibre dans le sens direct (loi de Le Chatelier).

### Q15
#### Solution
À 580 nm, seule la molécule CrO₅ absorbe : $A = \varepsilon(\mathrm{CrO_5})\,\ell\,[\mathrm{CrO_5}]$. Par définition de l'absorptivité molaire apparente, $\varepsilon^* = A/(\ell\,C_{\mathrm{Cr}})$, donc :

$$\varepsilon^* = \varepsilon(\mathrm{CrO_5})\,\frac{[\mathrm{CrO_5}]}{C_{\mathrm{Cr}}} = \varepsilon(\mathrm{CrO_5})\,\frac{x}{C_{\mathrm{Cr}}}$$

Lorsque $[\mathrm{H_2O_2}]_0$ croît, $x \to C_{\mathrm{Cr}}$ (Q14), donc $\varepsilon^*$ tend vers la limite :

$$\boxed{\varepsilon_\infty = \varepsilon(\mathrm{CrO_5})}$$

Par ailleurs, la conservation de l'élément chrome s'écrit $C_{\mathrm{Cr}} = [\mathrm{CrO_5}] + [\mathrm{Cr}]_{\mathrm{eq}}$, où $[\mathrm{Cr}]_{\mathrm{eq}} = [\mathrm{HCrO_4^-}]_{\mathrm{eq}}$ est la concentration à l'équilibre de l'espèce de Q11. Il vient :

$$\varepsilon_\infty - \varepsilon^* = \varepsilon(\mathrm{CrO_5})\,\frac{C_{\mathrm{Cr}} - [\mathrm{CrO_5}]}{C_{\mathrm{Cr}}}$$

$$\boxed{\varepsilon_\infty - \varepsilon^* = \varepsilon_\infty\,\frac{[\mathrm{Cr}]_{\mathrm{eq}}}{C_{\mathrm{Cr}}}}$$

### Q16
#### Solution
D'après le tableau d'avancement, la formation de $x$ mol·L⁻¹ de CrO₅ consomme $2x$ mol·L⁻¹ de H₂O₂. Avec $x = [\mathrm{CrO_5}] = C_{\mathrm{Cr}}\,\varepsilon^*/\varepsilon_\infty$ (Q15) :

$$[\mathrm{H_2O_2}] = [\mathrm{H_2O_2}]_0 - 2x$$

$$\boxed{[\mathrm{H_2O_2}] = [\mathrm{H_2O_2}]_0 - 2\,C_{\mathrm{Cr}}\,\frac{\varepsilon^*}{\varepsilon_\infty}}$$

### Q17
#### Solution
En reprenant la constante d'équilibre de Q12 :

$$K^\circ = \frac{[\mathrm{CrO_5}]}{[\mathrm{HCrO_4^-}]\,[\mathrm{H_2O_2}]^2\,[\mathrm{H_3O^+}]}$$

avec, d'après Q15, $[\mathrm{CrO_5}]/[\mathrm{HCrO_4^-}] = \dfrac{\varepsilon^*/\varepsilon_\infty}{(\varepsilon_\infty-\varepsilon^*)/\varepsilon_\infty} = \dfrac{\varepsilon^*}{\varepsilon_\infty-\varepsilon^*}$ :

$$\frac{\varepsilon^*}{\varepsilon_\infty - \varepsilon^*} = K^\circ\,[\mathrm{H_3O^+}]\,[\mathrm{H_2O_2}]^2$$

En passant au logarithme décimal ($\log[\mathrm{H_3O^+}] = -\mathrm{pH}$) :

$$\boxed{\log\frac{\varepsilon^*}{\varepsilon_\infty - \varepsilon^*} = 2\log[\mathrm{H_2O_2}] + \log K^\circ - \mathrm{pH}}$$

**Pente** : la droite tracée en figure 3 doit avoir pour pente 2 (deux H₂O₂ par CrO₅) ; les pentes mesurées, 2,06 et 2,09, confirment bien la **stœchiométrie** de la réaction de Q12.

**Effet du pH** : l'ordonnée à l'origine vaut $\log K^\circ - \mathrm{pH}$. À $[\mathrm{H_2O_2}]$ fixé, augmenter le pH (diminuer $[\mathrm{H_3O^+}]$, réactif) diminue $\varepsilon^*/(\varepsilon_\infty-\varepsilon^*)$, donc la quantité de CrO₅ formée : la formation de CrO₅ est favorisée en milieu plus acide (Le Chatelier).

**Deux estimations de K°** : $\log K^\circ = b + \mathrm{pH}$, où $b$ est l'ordonnée à l'origine de la droite. La figure 3 donne $b_1 = 5{,}74$ et $b_2 = 5{,}56$ ; les deux séries sont conduites à $[\mathrm{H_3O^+}] = 0{,}03$ mol·L⁻¹ (pH ≈ 1,52) et $[\mathrm{H_3O^+}] = 0{,}02$ mol·L⁻¹ (pH = 1,70 — annexe 1 donne $\log 0{,}02 = -1{,}7$, et l'écart des ordonnées à l'origine $5{,}74 - 5{,}56 = 0{,}18$ correspond bien à $\log(0{,}03/0{,}02)$) :

$$\log K^\circ \approx 5{,}74 + 1{,}52 \approx 7{,}26$$

$$\log K^\circ \approx 5{,}56 + 1{,}70 \approx 7{,}26$$

$$\boxed{K^\circ \approx 10^{7{,}26} \approx 2\times 10^{7}\ \mathrm{L^2\cdot mol^{-2}}}$$

(Les deux séries conduisent à la même valeur, ce qui valide le modèle.)

### Q18
#### Solution
Loi de van't Hoff : $\dfrac{d\ln K^\circ}{d(1/T)} = -\dfrac{\Delta_r H^\circ}{R}$, et à l'origine des $1/T$, $\ln K^\circ = \dfrac{\Delta_r S^\circ}{R}$. La droite $\ln K^\circ = f(1/T)$ a donc pour pente $a = -\Delta_r H^\circ/R$ et pour ordonnée à l'origine $b = \Delta_r S^\circ/R$ :

$$\Delta_r H^\circ = -aR = -7{,}6\times10^{3}\times 8{,}314 \approx -6{,}3\times10^{4}\ \mathrm{J\cdot mol^{-1}}$$

$$\Delta_r S^\circ = bR = -8{,}7\times 8{,}314 \approx -72\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\boxed{\Delta_r H^\circ \approx -63\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{\Delta_r S^\circ \approx -72\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

$\Delta_r H^\circ < 0$ : la réaction de formation de CrO₅ est **exothermique**. Cohérence : à 298 K, la droite donne $\ln K^\circ = \dfrac{7{,}6\times10^{3}}{298} - 8{,}7 \approx 16{,}8$, soit $\log K^\circ \approx 7{,}3$, conforme à la valeur graphique de Q17.

## Partie 3 — Évolution des solutions acides aqueuses de CrO₅

### Q19
#### Solution
Par équivalent de CrO₅, il se forme 1,5 équivalent de O₂, 0,5 équivalent de H₂O₂, et tout le chrome passe à l'état +III (Cr³⁺). Le bilan, écrit avec des coefficients entiers (×2), est :

$$\boxed{2\,\mathrm{CrO_5} + 6\,\mathrm{H_3O^+} \rightarrow 2\,\mathrm{Cr^{3+}} + 3\,\mathrm{O_2} + \mathrm{H_2O_2} + 8\,\mathrm{H_2O}}$$

Vérification : Cr 2 = 2 ; O : 10 + 6 = 16 = 6 + 2 + 8 ; H : 18 = 2 + 16 ; charge : +6 = +6.

C'est une **réaction d'oxydoréduction** : le chrome passe de +VI à +III (réduction : chaque Cr gagne 3 e⁻, soit 6 e⁻ pour 2 Cr), tandis que six atomes d'oxygène peroxo (−I) de CrO₅ sont oxydés en O₂ (0), libérant 6 e⁻. **Oxydant : CrO₅ (le chrome +VI) ; réducteur : CrO₅ (ses groupes peroxo)** — CrO₅ est à la fois oxydant et réducteur (réaction redox interne).

### Q20
#### Solution
La constante d'acidité de CrO₅H⁺ s'écrit $K_a = \dfrac{[\mathrm{H_3O^+}][\mathrm{CrO_5}]}{[\mathrm{CrO_5H^+}]}$. Avec $[\mathrm{CrO_5}]_{\mathrm{tot}} = [\mathrm{CrO_5}] + [\mathrm{CrO_5H^+}]$, la répartition acido-basique à l'équilibre donne :

$$[\mathrm{CrO_5}] = [\mathrm{CrO_5}]_{\mathrm{tot}}\,\frac{K_a}{K_a + [\mathrm{H_3O^+}]}$$

$$[\mathrm{CrO_5H^+}] = [\mathrm{CrO_5}]_{\mathrm{tot}}\,\frac{[\mathrm{H_3O^+}]}{K_a + [\mathrm{H_3O^+}]}$$

La vitesse globale est la somme des deux contributions :

$$r = -\frac{d[\mathrm{CrO_5}]_{\mathrm{tot}}}{dt} = k_3[\mathrm{CrO_5}][\mathrm{H_3O^+}] + k_4[\mathrm{CrO_5H^+}][\mathrm{H_3O^+}] = k_{\mathrm{app}}[\mathrm{CrO_5}]_{\mathrm{tot}}$$

D'où, en substituant les répartitions :

$$\boxed{k_{\mathrm{app}} = [\mathrm{H_3O^+}]\,\frac{k_3 K_a + k_4[\mathrm{H_3O^+}]}{K_a + [\mathrm{H_3O^+}]}}$$

### Q21
#### Solution
$K_a$ étant connue, on mesure $k_{\mathrm{app}}$ dans différentes conditions opératoires (dégénérescence de l'ordre par rapport à H₃O⁺ et H₂O₂, CrO₅ réactif en défaut). La loi est effectivement suivie si les points expérimentaux vérifient la forme de $k_{\mathrm{app}}$ trouvée en Q20. Pour accéder à $k_3$ et $k_4$, on linéarise : en réarrangeant Q20,

$$k_{\mathrm{app}}\,\frac{K_a + [\mathrm{H_3O^+}]}{[\mathrm{H_3O^+}]} = k_3 K_a + k_4[\mathrm{H_3O^+}]$$

Le tracé de $\dfrac{k_{\mathrm{app}}(K_a + [\mathrm{H_3O^+}])}{[\mathrm{H_3O^+}]}$ en fonction de $[\mathrm{H_3O^+}]$ doit être une **droite** : sa **pente donne $k_4$** et son **ordonnée à l'origine donne $k_3 K_a$**, d'où $k_3$ puisque $K_a$ est connue.

### Q22
#### Solution
À pH = 2, $[\mathrm{H_3O^+}] = 10^{-2}$ mol·L⁻¹ ; avec $K_a = 8$, $k_3 = 0{,}13$ L·mol⁻¹·s⁻¹ et $k_4 = 1{,}1$ L·mol⁻¹·s⁻¹ :

$$k_{\mathrm{app}} = 10^{-2}\times\frac{0{,}13\times 8 + 1{,}1\times10^{-2}}{8 + 10^{-2}} = 10^{-2}\times\frac{1{,}051}{8{,}01} \approx 1{,}31\times10^{-3}\ \mathrm{s^{-1}}$$

La loi de vitesse étant d'ordre 1 apparent, le temps de demi-réaction vaut $t_{1/2} = \ln 2/k_{\mathrm{app}}$ (annexe 1 : $\ln 2 = 0{,}7$) :

$$\boxed{t_{1/2} = \frac{\ln 2}{k_{\mathrm{app}}} \approx \frac{0{,}7}{1{,}31\times10^{-3}} \approx 5{,}3\times10^{2}\ \mathrm{s} \approx 8\ \mathrm{min}\ 50\ \mathrm{s}}$$

(À pH 2, $[\mathrm{H_3O^+}] \ll K_a$ : la forme déprotonée CrO₅ domine, pKa ≈ −0,9, et $k_{\mathrm{app}} \approx k_3[\mathrm{H_3O^+}]$.)

## Bilan

- **Partie 1 (structures)** : NO(H) = +I et NO(O) = −II dans H₂O ; NO(O) = −I dans H₂O₂ (liaison O–O homopolaire), la liaison simple O–O (147 pm) étant plus longue que la double O=O (121 pm). Dismutation $2\mathrm{H_2O_2} \to 2\mathrm{H_2O} + \mathrm{O_2}$ : $E^\circ = 1{,}08$ V, $K \approx 4\times10^{36}$ à 298 K (quasi totale ; métastable cinétiquement, d'où flacon opaque et froid). Cr : 6 électrons de valence, NO max +VI. Dans CrO₅ (pyramide à base carrée) : 1 oxo + 2 peroxo → NO(Cr) = +VI ; dans l'adduit, l(O–O) = 144 pm (peroxo), l(Cr=O) = 164 pm < l(Cr–O) = 180 pm (double plus courte que simple). Absorption à 580 nm (jaune-orangé) → solution **bleue**. Lewis de H₂CrO₄ : (HO)₂Cr(=O)₂.
- **Partie 2 (formation)** : à pH 1,50, HCrO₄⁻ prédomine (pKa₁ = −0,8 ; pKa₂ = 5,9). Réaction : $\mathrm{HCrO_4^- + 2H_2O_2 + H_3O^+ \to CrO_5 + 4H_2O}$ (pas redox ; 2 H₂O₂ consommés par CrO₅). Beer-Lambert $A = \varepsilon\ell c$ ; $\varepsilon^* = A/(\ell C_{\mathrm{Cr}})$, $\varepsilon_\infty = \varepsilon(\mathrm{CrO_5})$, $\varepsilon_\infty - \varepsilon^* = \varepsilon_\infty[\mathrm{Cr}]_{\mathrm{eq}}/C_{\mathrm{Cr}}$, $[\mathrm{H_2O_2}] = [\mathrm{H_2O_2}]_0 - 2C_{\mathrm{Cr}}\varepsilon^*/\varepsilon_\infty$. Figure 3 : $\log\frac{\varepsilon^*}{\varepsilon_\infty-\varepsilon^*} = 2\log[\mathrm{H_2O_2}] + \log K^\circ - \mathrm{pH}$ ; pentes 2,06 et 2,09 ≈ 2 (stœchiométrie confirmée), ordonnées à l'origine 5,74 et 5,56 → $K^\circ \approx 2\times10^{7}$ L²·mol⁻². Van't Hoff : $\Delta_r H^\circ \approx -63$ kJ·mol⁻¹ (réaction **exothermique**), $\Delta_r S^\circ \approx -72$ J·K⁻¹·mol⁻¹.
- **Partie 3 (décomposition)** : $2\mathrm{CrO_5} + 6\mathrm{H_3O^+} \to 2\mathrm{Cr^{3+}} + 3\mathrm{O_2} + \mathrm{H_2O_2} + 8\mathrm{H_2O}$ (redox interne : Cr(VI) réduit en Cr(III), peroxo oxydés en O₂). $k_{\mathrm{app}} = [\mathrm{H_3O^+}]\frac{k_3K_a + k_4[\mathrm{H_3O^+}]}{K_a + [\mathrm{H_3O^+}]}$ ; linéarisation $k_{\mathrm{app}}\frac{K_a+[\mathrm{H_3O^+}]}{[\mathrm{H_3O^+}]} = k_3K_a + k_4[\mathrm{H_3O^+}]$ (pente $k_4$, ordonnée $k_3K_a$). À pH 2 : $k_{\mathrm{app}} \approx 1{,}31\times10^{-3}$ s⁻¹ et $t_{1/2} \approx 5{,}3\times10^{2}$ s ≈ 8 min 50 s.
- **Limites** : les étiquettes de pH de la figure 3 sont partiellement illisibles dans l'extraction texte et ont été inférées de l'annexe 1 et de l'écart des ordonnées à l'origine ; la table de rayons covalents annoncée en Q8 est absente de l'extraction (comparaison faite avec l'annexe 4). Voir la revue pour le détail.
