# Mines-Ponts PSI — Chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/adf70c8684570251b619f1975374e4d05415821e#diff-eb64a381a344f3d2a8e1325d2c4e53d1a3c5ebf7dbea0430c024c6c490d7e089) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2023 (durée 1 h 30 ; calculatrice et tout dispositif électronique interdits). Le sujet, intitulé « Étude du complexe de chrome CrO₅ », comporte 5 pages, **trois parties indépendantes et 22 questions** ; aucune connaissance sur la chimie des complexes n'est requise. Les données utiles figurent dans les annexes 1–6 (approximations de calcul, constantes d'acidité, numéros atomiques, longueurs de liaison, potentiels standard, cercle chromatique).

- **Partie 1 — Études structurales (Q1–Q10)** : nombres d'oxydation et formules de Lewis (H₂O, O₂, H₂O₂, H₂CrO₄), évolution de la longueur O–O avec l'ordre de liaison, dismutation de H₂O₂ (potentiels standard, constante d'équilibre), influence de la lumière et de la température, nombre d'oxydation du chrome dans CrO₅, cotes de l'adduit CrO₅·pyridine (figure 2), couleur de la solution (cercle chromatique).
- **Partie 2 — Mesure de la constante de formation de CrO₅ en milieu modérément acide (Q11–Q18)** : diagramme de prédominance de H₂CrO₄, équation de formation de CrO₅ et constante d'équilibre standard, loi de Beer-Lambert, tableau d'avancement, absorptivité molaire apparente ε* et sa limite ε∞, exploitation de la figure 3 (pente, ordonnée à l'origine, effet du pH, deux estimations de K°), loi de van't Hoff (enthalpie et entropie standard de réaction).
- **Partie 3 — Évolution des solutions acides aqueuses de CrO₅ (Q19–Q22)** : réaction de décomposition et bilan redox, loi de vitesse d'ordre 1 apparent avec la forme protonée CrO₅H⁺, expression de $k_d$, méthode de linéarisation, temps de demi-réaction à pH 2.

## Partie 1 — Études structurales

### Q1
#### Solution
L'oxygène est plus électronégatif que l'hydrogène : dans chaque liaison O–H de la molécule H–O–H, le doublet liant est attribué à l'atome d'oxygène. Il en résulte :

$$\boxed{\mathrm{NO(H)} = +\mathrm{I}}$$

$$\boxed{\mathrm{NO(O)} = -\mathrm{II}}$$

Vérification : la somme des nombres d'oxydation dans H₂O vaut 2×(+I) + (−II) = 0, comme l'exige la neutralité de la molécule.

### Q2
#### Solution
Formule de Lewis du peroxyde d'hydrogène (6 électrons de valence par O et 1 par H, soit 14 au total) :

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

- réduction (couple H₂O₂/H₂O, $E^\circ_1 = 1{,}77$ V) : $\mathrm{H_2O_2 + 2H^+ + 2e^- \rightarrow 2H_2O}$ ;
- oxydation (couple O₂/H₂O₂, $E^\circ_2 = 0{,}69$ V) : $\mathrm{H_2O_2 \rightarrow O_2 + 2H^+ + 2e^-}$.

La dismutation échange $n = 2$ électrons et la f.é.m. standard de la pile est :

$$\begin{aligned}
E^\circ_{\text{pile}} &= E^\circ_1 - E^\circ_2 \\
&= (1{,}77 - 0{,}69)\ \mathrm{V} \\
&= 1{,}08\ \mathrm{V}.
\end{aligned}$$

À 298 K, avec $0{,}059\ \mathrm{V} \approx \frac{RT\ln 10}{F}$ :

$$\begin{aligned}
\log K &= \frac{nF E^\circ_{\text{pile}}}{RT\ln 10} \\
&\approx \frac{2\times 1{,}08}{0{,}059} \\
&\approx 36{,}6.
\end{aligned}$$

$$\boxed{K \approx 10^{36{,}6} \approx 4\times 10^{36}}$$

Commentaire : $K \gg 1$ (et $\Delta_r G^\circ = -nFE^\circ \approx -208\ \mathrm{kJ\cdot mol^{-1}}$) — la dismutation est **quasi totale thermodynamiquement** ; les solutions aqueuses de peroxyde d'hydrogène sont en réalité métastables, leur décomposition étant lente en l'absence de catalyseur.

### Q5
#### Solution
La lumière (UV) peut rompre homolytiquement la liaison O–O et engendrer des radicaux HO• qui amorcent une décomposition en chaîne. Une élévation de température accélère la réaction selon la loi d'Arrhenius. La température peut aussi modifier la constante d'équilibre (loi de van't Hoff). D'où la recommandation de conserver les solutions de H₂O₂ dans un **flacon opaque** (protection contre la lumière) et **à basse température** (ralentissement de la décomposition).

### Q6
#### Solution
Le chrome appartient à la quatrième période et au groupe 6. Au-delà du cœur de l'argon, il possède $24-18=6$ électrons, soit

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
**Distance O–O** : $l_{\mathrm{O-O}} = 144$ pm dans CrO₅·pyridine, très proche de la liaison simple de H₂O₂ (147 pm, annexe 4) et supérieure à la longueur de la liaison double de O₂ (121 pm). Les quatre oxygènes de la base forment donc bien **deux groupes peroxo O₂²⁻** (liaison simple), et non des ligands oxo ou O₂.

**Distances Cr–O** : $l_{\mathrm{Cr=O}} = 164$ pm (oxo, liaison double) et $l_{\mathrm{Cr-O}} = 180$ pm (peroxo, liaison simple). La liaison double est plus courte que la liaison simple entre les mêmes atomes, ce qui était attendu : l'écart observé (16 pm, soit environ 9 %) est du même ordre de grandeur que celui mesuré entre O₂ et H₂O₂ (121 pm contre 147 pm, soit environ 18 %).

En divisant par deux les distances de l'annexe 4, on estime les rayons covalents de l'oxygène à 73,5 pm en liaison simple et 60,5 pm en liaison double. À rayon du chrome supposé inchangé en première approximation, on attend donc un raccourcissement de $73{,}5-60{,}5=13$ pm, proche des 16 pm mesurés.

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

Chaque oxygène porte **deux doublets non liants**. Les huit doublets liants et les huit doublets non liants rendent compte des 32 électrons de valence.

## Partie 2 — Mesure de la constante de formation de CrO₅ en milieu modérément acide

### Q11
#### Solution
Les deux couples acide/base de l'acide chromique ont pour pKa (annexe 2) : pKa₁ = −0,8 (H₂CrO₄/HCrO₄⁻) et pKa₂ = 5,9 (HCrO₄⁻/CrO₄²⁻).

Pour un couple $\mathrm{AH/A^-}$, le rapport $[\mathrm{A^-}]/[\mathrm{AH}] = 10^{\mathrm{pH}-\mathrm{p}K_a}$ vaut 1 à la frontière de prédominance et augmente avec le pH.

```text
  H2CrO4   |    HCrO4−    |   CrO4²−
-----------(-0,8)----------(5,9)----------> pH
```

À pH = 1,50, on a pKa₁ < pH < pKa₂ : l'espèce prédominante est

$$\boxed{\mathrm{HCrO_4^-}\ \text{(ion hydrogénochromate)}}$$

### Q12
#### Solution
Bilan de la formation de CrO₅ à partir de HCrO₄⁻ (1 Cr, 4 O), de H₂O₂ et de H₃O⁺, avec l'eau comme produit :

$$\boxed{\mathrm{HCrO_4^-} + 2\,\mathrm{H_2O_2} + \mathrm{H_3O^+} \rightleftharpoons \mathrm{CrO_5} + 4\,\mathrm{H_2O}}$$

Vérification : Cr 1 = 1 ; O : 4 + 4 + 1 = 9 = 5 + 4 ; H : 1 + 4 + 3 = 8 = 2×4 ; charge : −1 + 1 = 0.

Ce n'est **pas** une réaction d'oxydoréduction : le chrome reste au NO +VI et les atomes d'oxygène des deux H₂O₂ (NO −I) se retrouvent dans les deux groupes peroxo de CrO₅ (NO −I) ; il s'agit d'une substitution de ligands oxo par des ligands peroxo, accompagnée d'un transfert acido-basique.

On exprime la constante d'équilibre standard avec les activités à l'équilibre.

$$K^\circ = \frac{a(\mathrm{CrO_5})\,a(\mathrm{H_2O})^4}{a(\mathrm{HCrO_4^-})\,a(\mathrm{H_2O_2})^2\,a(\mathrm{H_3O^+})}$$

En solution diluée, l'eau est le solvant d'activité assimilée à 1 et $a_i \approx c_i/c^\circ$ avec $c^\circ = 1\ \mathrm{mol\cdot L^{-1}}$. La constante est sans dimension.

$$\boxed{K^\circ \approx \frac{[\mathrm{CrO_5}]\,(c^\circ)^3}{[\mathrm{HCrO_4^-}]\,[\mathrm{H_2O_2}]^2\,[\mathrm{H_3O^+}]}}$$

### Q13
#### Solution
Loi de Beer-Lambert :

$$\boxed{A = \varepsilon\,\ell\,c}$$

avec $A$ l'absorbance (sans unité), $\varepsilon$ le coefficient d'absorption molaire (L·mol⁻¹·cm⁻¹), $\ell$ la longueur de la cuve (cm) et $c$ la concentration de l'espèce absorbante (mol·L⁻¹). Elle est valable en solution diluée, en lumière monochromatique, pour un milieu non diffusant. Si plusieurs espèces absorbent à la longueur d'onde considérée, les absorbances s'ajoutent : $A = \sum_i \varepsilon_i\,\ell\,c_i$.

### Q14
#### Solution
À volume fixé, on note $x$ l'avancement volumique à l'équilibre. Aux pH des expériences de la figure 3, on assimile tout le chrome non complexé à HCrO₄⁻ (Q11). Le pH est maintenu fixe, donc $h = [\mathrm{H_3O^+}] = c^\circ 10^{-\mathrm{pH}}$ reste constant malgré la consommation de $x$ en ions H₃O⁺.

$$
\begin{array}{l|ccccc}
 & \mathrm{HCrO_4^-} & \mathrm{H_2O_2} & \mathrm{H_3O^+} & \mathrm{CrO_5} & \mathrm{H_2O} \\
\hline
\text{État initial} & C_{\mathrm{Cr}} & [\mathrm{H_2O_2}]_0 & h & 0 & \text{solvant} \\
\text{Réaction seule} & -x & -2x & -x & +x & +4x \\
\text{Équilibre à pH fixé} & C_{\mathrm{Cr}}-x & [\mathrm{H_2O_2}]_0-2x & h & x & \text{solvant}
\end{array}
$$

Le chrome est en défaut, donc $x_{\max}=C_{\mathrm{Cr}}=8{,}00\times10^{-5}\ \mathrm{mol\cdot L^{-1}}$. D'après Q12, le taux de conversion $\tau=x/C_{\mathrm{Cr}}$ vérifie

$$\frac{\tau}{1-\tau}=K^\circ\,10^{-\mathrm{pH}}\left(\frac{[\mathrm{H_2O_2}]_0-2x}{c^\circ}\right)^2.$$

Quand on augmente $[\mathrm{H_2O_2}]_0$, le membre de droite augmente à $x$ fixé. L'équilibre se déplace donc vers les produits, car une hausse de $x$ augmente le membre de gauche et diminue celui de droite. Comme $x$ reste borné par $C_{\mathrm{Cr}}$, le membre de droite tend vers l'infini pour un très grand excès de peroxyde. Le **taux de conversion augmente et tend vers 1**.

### Q15
#### Solution
À 580 nm, seule la molécule CrO₅ absorbe : $A = \varepsilon(\mathrm{CrO_5})\,\ell\,[\mathrm{CrO_5}]$. Par définition de l'absorptivité molaire apparente, $\varepsilon^* = A/(\ell\,C_{\mathrm{Cr}})$, donc :

$$\varepsilon^* = \varepsilon(\mathrm{CrO_5})\,\frac{[\mathrm{CrO_5}]}{C_{\mathrm{Cr}}} = \varepsilon(\mathrm{CrO_5})\,\frac{x}{C_{\mathrm{Cr}}}$$

Lorsque $[\mathrm{H_2O_2}]_0$ croît, $x \to C_{\mathrm{Cr}}$ (Q14), donc $\varepsilon^*$ tend vers la limite :

$$\boxed{\varepsilon_\infty = \varepsilon(\mathrm{CrO_5})}$$

Par ailleurs, la conservation de l'élément chrome s'écrit $C_{\mathrm{Cr}} = [\mathrm{CrO_5}] + [\mathrm{Cr}]_{\mathrm{eq}}$, où $[\mathrm{Cr}]_{\mathrm{eq}} = [\mathrm{HCrO_4^-}]_{\mathrm{eq}}$ est la concentration à l'équilibre de l'espèce de Q11. Il vient :

$$\varepsilon_\infty - \varepsilon^* = \varepsilon(\mathrm{CrO_5})\,\frac{C_{\mathrm{Cr}} - [\mathrm{CrO_5}]}{C_{\mathrm{Cr}}}$$

$$\varepsilon_\infty - \varepsilon^* = \varepsilon_\infty\,\frac{[\mathrm{Cr}]_{\mathrm{eq}}}{C_{\mathrm{Cr}}}$$

En divisant l'expression de $\varepsilon^*$ par cette différence, on obtient le rapport demandé.

$$\boxed{\frac{\varepsilon^*}{\varepsilon_\infty-\varepsilon^*}=\frac{[\mathrm{CrO_5}]}{[\mathrm{Cr}]_{\mathrm{eq}}}}$$

### Q16
#### Solution
D'après le tableau d'avancement, la formation de $x$ mol·L⁻¹ de CrO₅ consomme $2x$ mol·L⁻¹ de H₂O₂. Avec $x = [\mathrm{CrO_5}] = C_{\mathrm{Cr}}\,\varepsilon^*/\varepsilon_\infty$ (Q15) :

$$[\mathrm{H_2O_2}] = [\mathrm{H_2O_2}]_0 - 2x$$

$$\boxed{[\mathrm{H_2O_2}] = [\mathrm{H_2O_2}]_0 - 2\,C_{\mathrm{Cr}}\,\frac{\varepsilon^*}{\varepsilon_\infty}}$$

### Q17
#### Solution
En combinant la constante d'équilibre de Q12 et le rapport de Q15, il vient

$$\frac{\varepsilon^*}{\varepsilon_\infty-\varepsilon^*} = K^\circ\,\frac{[\mathrm{H_3O^+}]}{c^\circ}\left(\frac{[\mathrm{H_2O_2}]}{c^\circ}\right)^2$$

En prenant le logarithme décimal et en utilisant $\log([\mathrm{H_3O^+}]/c^\circ)=-\mathrm{pH}$, on obtient

$$\boxed{\log\frac{\varepsilon^*}{\varepsilon_\infty-\varepsilon^*} = 2\log\frac{[\mathrm{H_2O_2}]}{c^\circ} + \log K^\circ - \mathrm{pH}}$$

**Pente** : la droite tracée en figure 3 doit avoir pour pente 2 (deux H₂O₂ par CrO₅) ; les pentes mesurées, 2,06 et 2,09, confirment bien la **stœchiométrie** de la réaction de Q12.

**Effet du pH** : l'ordonnée à l'origine vaut $\log K^\circ - \mathrm{pH}$. À $[\mathrm{H_2O_2}]$ fixé, augmenter le pH (diminuer $[\mathrm{H_3O^+}]$, réactif) diminue $\varepsilon^*/(\varepsilon_\infty-\varepsilon^*)$, donc la quantité de CrO₅ formée : la formation de CrO₅ est favorisée en milieu plus acide (Le Chatelier).

Pour une pente de 2, l'ordonnée à l'origine $b$ vérifie $\log K^\circ=b+\mathrm{pH}$. Les ordonnées à l'origine des droites ajustées de la figure 3 fournissent donc **deux estimations de K°**.

- Sur le **trait plein**, pour $[\mathrm{H_3O^+}]=0{,}02\ \mathrm{mol\cdot L^{-1}}$, le pH vaut environ 1,70 (annexe 1). On obtient $\log K^\circ\approx 5{,}74+1{,}70=7{,}44$, soit $K^\circ\approx 2{,}75\times10^7$.
- Sur la **droite en pointillés**, pour $[\mathrm{H_3O^+}]=0{,}01\ \mathrm{mol\cdot L^{-1}}$, le pH vaut 2,00. On obtient $\log K^\circ\approx 5{,}56+2{,}00=7{,}56$, soit $K^\circ\approx 3{,}63\times10^7$.

L'extrapolation jusqu'à l'abscisse nulle amplifie l'effet des écarts de pente. À l'abscisse $X=\log([\mathrm{H_2O_2}]/c^\circ)=-2{,}60$, dans la zone des mesures, les ordonnées des deux droites sont respectivement $y=2{,}06X+5{,}74=0{,}384$ et $y=2{,}09X+5{,}56=0{,}126$. Leur écart de 0,258 est proche de $\log 2\simeq 0{,}30$, l'écart attendu lorsqu'on double la concentration en H₃O⁺ avec un coefficient stœchiométrique de 1.

En utilisant la pente théorique sur cette zone, $\log K^\circ=y-2X+\mathrm{pH}$ donne respectivement 7,28 et 7,33, soit **$K^\circ \approx 1{,}9\times10^7$ et $2{,}1\times10^7$**, sans unité.

### Q18
#### Solution
Dans l'intervalle étudié, on suppose $\Delta_r H^\circ$ et $\Delta_r S^\circ$ indépendantes de la température. De $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = -RT\ln K^\circ$, on déduit

$$\ln K^\circ = -\frac{\Delta_r H^\circ}{R}\,\frac{1}{T}+\frac{\Delta_r S^\circ}{R}.$$

La pente vaut $a=-\Delta_r H^\circ/R$ et l'ordonnée à l'origine $b=\Delta_r S^\circ/R$. Comme $1/T$ s'exprime en K⁻¹ et que le logarithme est sans dimension, l'unité de la pente est le kelvin. On lit donc $a=7{,}6\times10^3\ \mathrm{K}$ malgré la coquille de l'énoncé.

$$\Delta_r H^\circ = -aR = -7{,}6\times10^{3}\times 8{,}314 \approx -6{,}3\times10^{4}\ \mathrm{J\cdot mol^{-1}}$$

$$\Delta_r S^\circ = bR = -8{,}7\times 8{,}314 \approx -72\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\boxed{\Delta_r H^\circ \approx -63\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{\Delta_r S^\circ \approx -72\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

$\Delta_r H^\circ < 0$ : la réaction de formation de CrO₅ est **exothermique**. Cohérence : à 298 K, la droite donne $\ln K^\circ = \dfrac{7{,}6\times10^{3}}{298} - 8{,}7 \approx 16{,}8$, soit $\log K^\circ \approx 7{,}3$, en accord avec les estimations de Q17 dans la zone des mesures.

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

$$\begin{aligned}
r &= -\frac{d[\mathrm{CrO_5}]_{\mathrm{tot}}}{dt} \\
&= k_1[\mathrm{CrO_5}][\mathrm{H_3O^+}] + k_2[\mathrm{CrO_5H^+}][\mathrm{H_3O^+}] \\
&= k_d[\mathrm{CrO_5}]_{\mathrm{tot}}.
\end{aligned}$$

D'où, en substituant les répartitions :

$$\boxed{k_d = [\mathrm{H_3O^+}]\,\frac{k_1 K_a + k_2[\mathrm{H_3O^+}]}{K_a + [\mathrm{H_3O^+}]}}$$

### Q21
#### Solution
$K_a$ étant connue, on mesure $k_d$ à différentes concentrations en ions H₃O⁺, à température fixée (dégénérescence de l'ordre par rapport à H₃O⁺ et H₂O₂, CrO₅ réactif en défaut). La loi est effectivement suivie si les points expérimentaux vérifient la forme de $k_d$ trouvée en Q20. Pour accéder à $k_1$ et $k_2$, on linéarise : en réarrangeant Q20,

$$k_d\,\frac{K_a + [\mathrm{H_3O^+}]}{[\mathrm{H_3O^+}]} = k_1 K_a + k_2[\mathrm{H_3O^+}]$$

Le tracé de $\dfrac{k_d(K_a + [\mathrm{H_3O^+}])}{[\mathrm{H_3O^+}]}$ en fonction de $[\mathrm{H_3O^+}]$ doit être une **droite** : sa **pente donne $k_2$** et son **ordonnée à l'origine donne $k_1 K_a$**, d'où $k_1$ puisque $K_a$ est connue.

### Q22
#### Solution
Pour le calcul à 20 °C, on suppose que $K_a$ conserve la valeur 8 donnée à 298 K par l'annexe 2. À pH = 2, $[\mathrm{H_3O^+}] = 10^{-2}$ mol·L⁻¹. Avec $k_1 = 0{,}13$ L·mol⁻¹·s⁻¹ et $k_2 = 1{,}1$ L·mol⁻¹·s⁻¹, on obtient

$$k_d = 10^{-2}\times\frac{0{,}13\times 8 + 1{,}1\times10^{-2}}{8 + 10^{-2}} = 10^{-2}\times\frac{1{,}051}{8{,}01} \approx 1{,}31\times10^{-3}\ \mathrm{s^{-1}}$$

La loi de vitesse étant d'ordre 1 apparent, le temps de demi-réaction vaut $t_{1/2} = \ln 2/k_d$ (annexe 1 : $\ln 2 \approx 0{,}7$) :

$$\boxed{t_{1/2} = \frac{\ln 2}{k_d} \approx \frac{0{,}7}{1{,}31\times10^{-3}} \approx 5{,}3\times10^{2}\ \mathrm{s} \approx 8\ \mathrm{min}\ 50\ \mathrm{s}}$$

(À pH 2, $[\mathrm{H_3O^+}] \ll K_a$ : la forme déprotonée CrO₅ domine, pKa ≈ −0,9, et $k_d \approx k_1[\mathrm{H_3O^+}]$.)

## Bilan

- **Partie 1 (structures)** : NO(H) = +I et NO(O) = −II dans H₂O ; NO(O) = −I dans H₂O₂ (liaison O–O homopolaire), la liaison simple O–O (147 pm) étant plus longue que la double O=O (121 pm). Dismutation $2\mathrm{H_2O_2} \to 2\mathrm{H_2O} + \mathrm{O_2}$ : $E^\circ = 1{,}08$ V, $K \approx 4\times10^{36}$ à 298 K (quasi totale ; métastable cinétiquement, d'où flacon opaque et froid). Cr : 6 électrons de valence, NO max +VI. Dans CrO₅ (pyramide à base carrée) : 1 oxo + 2 peroxo → NO(Cr) = +VI ; dans l'adduit, l(O–O) = 144 pm (peroxo), l(Cr=O) = 164 pm < l(Cr–O) = 180 pm (double plus courte que simple). Absorption à 580 nm (jaune-orangé) → solution **bleue**. Lewis de H₂CrO₄ : (HO)₂Cr(=O)₂.
- **Partie 2 (formation)** : à pH 1,50, HCrO₄⁻ prédomine (pKa₁ = −0,8 ; pKa₂ = 5,9). Réaction : $\mathrm{HCrO_4^- + 2H_2O_2 + H_3O^+ \rightleftharpoons CrO_5 + 4H_2O}$ (pas redox ; 2 H₂O₂ consommés par CrO₅).

  Beer-Lambert $A = \varepsilon\ell c$ ; $\varepsilon^* = A/(\ell C_{\mathrm{Cr}})$, $\varepsilon_\infty = \varepsilon(\mathrm{CrO_5})$, $\varepsilon_\infty - \varepsilon^* = \varepsilon_\infty[\mathrm{Cr}]_{\mathrm{eq}}/C_{\mathrm{Cr}}$, $[\mathrm{H_2O_2}] = [\mathrm{H_2O_2}]_0 - 2C_{\mathrm{Cr}}\varepsilon^*/\varepsilon_\infty$.

  Figure 3 : $\log\frac{\varepsilon^*}{\varepsilon_\infty-\varepsilon^*} = 2\log([\mathrm{H_2O_2}]/c^\circ) + \log K^\circ - \mathrm{pH}$ ; pentes 2,06 et 2,09 ≈ 2 (stœchiométrie confirmée). Aux pH 1,70 et 2,00, les ordonnées à l'origine donnent respectivement $2{,}75\times10^7$ et $3{,}63\times10^7$ pour $K^\circ$. Dans la zone des mesures, on trouve environ $2\times10^7$ pour les deux séries.

  Van't Hoff : $\Delta_r H^\circ \approx -63$ kJ·mol⁻¹ (réaction **exothermique**), $\Delta_r S^\circ \approx -72$ J·K⁻¹·mol⁻¹.
- **Partie 3 (décomposition)** : $2\mathrm{CrO_5} + 6\mathrm{H_3O^+} \to 2\mathrm{Cr^{3+}} + 3\mathrm{O_2} + \mathrm{H_2O_2} + 8\mathrm{H_2O}$ (redox interne : Cr(VI) réduit en Cr(III), peroxo oxydés en O₂).

  $k_d = [\mathrm{H_3O^+}]\frac{k_1K_a + k_2[\mathrm{H_3O^+}]}{K_a + [\mathrm{H_3O^+}]}$ ; linéarisation $k_d\frac{K_a+[\mathrm{H_3O^+}]}{[\mathrm{H_3O^+}]} = k_1K_a + k_2[\mathrm{H_3O^+}]$ (pente $k_2$, ordonnée $k_1K_a$).

  À pH 2 : $k_d \approx 1{,}31\times10^{-3}$ s⁻¹ et $t_{1/2} \approx 5{,}3\times10^{2}$ s ≈ 8 min 50 s.
