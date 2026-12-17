# Mines-Ponts MP — Chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1c0d51c7ae5031f3848153239f8010a373de2861#diff-a6d7459c1b4c0b32feaaa3e3cd8d76161691df8aea0c612d5a5f5305a3fcabfd) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts (concours Mines-Télécom, cycle international Centrale-Supélec), filière MP, session 2023 — durée 1 h 30, calculatrice et tout dispositif électronique interdits, énoncé de 5 pages. Un problème unique, « Étude du complexe de chrome CrO5 », en **trois parties indépendantes et 22 questions** :

- **Partie I — Études structurales (Q1–Q10)** : nombres d'oxydation, formules de Lewis (H2O, H2O2, O2, H2CrO4), dismutation de H2O2 et constante d'équilibre (potentiels standard), structure de CrO5 (pyramide à base carrée : un oxygène oxo et deux groupes peroxo), distances de liaison, couleur de la solution ;
- **Partie II — Mesure de la constante de formation de CrO5 en milieu modérément acide (Q11–Q18)** : diagramme de prédominance de l'acide chromique, équation de formation de CrO5, dosage spectrophotométrique à 580 nm (loi de Beer-Lambert), tableau d'avancement, exploitation de droites log–log, loi de Van't Hoff ;
- **Partie III — Évolution des solutions acides aqueuses de CrO5 (Q19–Q22)** : bilan de la réaction de décomposition (rédox), cinétique formelle d'ordre 1 avec la forme protonée CrO5H+, temps de demi-réaction à pH 2.

Calculatrice interdite : les applications numériques se mènent avec les approximations de l'annexe 1 (log(0,02) = −1,7 ; ln 2 = 0,7) et la valeur 2,303 RT/F ≈ 0,059 V à 298 K.

## Partie I — Études structurales

### Q1
#### Solution
L'oxygène est plus électronégatif que l'hydrogène (χ(O) ≈ 3,4 > χ(H) ≈ 2,2, échelle de Pauling) : dans chaque liaison O–H, le doublet liant est entièrement attribué à l'atome d'oxygène.

$$
\boxed{\mathrm{NO(H) = +I}}
$$

$$
\boxed{\mathrm{NO(O) = -II}}
$$

(La somme des nombres d'oxydation dans la molécule neutre H2O est nulle : 2×(+I) + (−II) = 0.)

### Q2
#### Solution
Formule de Lewis de H2O2 (chaque O, tétraédrique, porte deux doublets non liants) :

```text
       ••  ••
   H — O — O — H
       ••  ••
```

Pour le nombre d'oxydation de O : la liaison O–O est entre deux atomes identiques, son doublet est partagé équitablement (un électron par O) ; dans la liaison O–H, les deux électrons sont attribués à O. Chaque O « possède » donc 4 (deux doublets non liants) + 1 (O–O) + 2 (O–H) = 7 électrons, contre 6 électrons de valence :

$$
\boxed{\mathrm{NO(O) = -I \ \text{dans } H_2O_2}}
$$

et NO(H) = +I. Le dioxygène O2 a pour formule de Lewis :O=O: (double liaison, deux doublets non liants par O), d'où NO(O) = 0 dans O2. La distance O–O passe de l(O=O) = 121 pm dans O2 à l(O–O) = 147 pm dans H2O2 : elle **augmente** quand l'ordre de liaison diminue (double liaison → liaison simple), la liaison simple étant plus longue.

### Q3
#### Solution
$$
\boxed{\mathrm{2\,H_2O_2(aq) \rightarrow 2\,H_2O(l) + O_2(g)}}
$$

### Q4
#### Solution
La dismutation combine les deux demi-équations de l'annexe 5 : H2O2 oxydant (couple H2O2/H2O, E° = 1,77 V) et H2O2 réducteur (couple O2/H2O2, E° = 0,69 V). La réaction de Q3 échange n = 2 électrons, avec E° = 1,77 − 0,69 = 1,08 V. À l'équilibre, ΔrG° = −nFE° = −RT ln K, d'où à 298 K :

$$
\log K = \frac{2 \times 1{,}08}{0{,}059} \approx 36{,}6
$$

$$
\boxed{K \approx 10^{36{,}6} \approx 4\times 10^{36}}
$$

K >> 1 : la dismutation est quasi totale à l'équilibre — le peroxyde d'hydrogène est **thermodynamiquement instable** en solution aqueuse (sa décomposition n'est lente que pour des raisons cinétiques).

### Q5
#### Solution
La lumière et la température agissent sur la **cinétique** de la dismutation (très favorable, mais lente : Q4). La lumière (UV) peut rompre homolytiquement la liaison O–O et amorcer la décomposition par des radicaux HO• ; une température plus élevée accélère la réaction (loi d'Arrhenius). La constante d'équilibre dépend aussi de la température, mais elle reste si grande que la dismutation demeure quasi totale. D'où les conseils de conservation : **flacon opaque** (contre la lumière) et **basse température** (pour ralentir la dismutation).

### Q6
#### Solution
Chrome : 4e ligne, 6e colonne (groupe 6), configuration de valence [Ar] 3d⁵ 4s¹ :

$$
\boxed{\text{6 électrons de valence}}
$$

$$
\boxed{\mathrm{NO_{max}(Cr) = +VI}}
$$

(obtenu en cédant les 6 électrons de valence, par exemple dans CrO3, CrO4²⁻ ou H2CrO4).

### Q7
#### Solution
Dans CrO5 (pyramide à base carrée, figure 1), le chrome est lié à un oxygène apical oxo (NO = −II, liaison Cr=O) et à deux groupes peroxo O–O (chaque O au NO = −I). La neutralité de la molécule donne :

$$
\mathrm{NO(Cr)} + (-II) + 4\times(-I) = 0
$$

$$
\boxed{\mathrm{NO(Cr) = +VI}}
$$

Le chrome est au degré +VI dans CrO5, comme dans l'acide chromique de départ.

### Q8
#### Solution
Distances lues sur la figure 2 : l(O–O) = 144 pm, l(Cr=O) = 164 pm, l(Cr–O) = 180 pm.

- l(O–O) = 144 pm est très proche de la liaison simple O–O de H2O2 (147 pm, annexe 4) et nettement supérieure à la double liaison de O2 (121 pm) : les quatre oxygènes équatoriaux forment **deux groupes peroxo** (liaison O–O simple, O au NO −I) ;
- l(Cr=O) = 164 pm < l(Cr–O) = 180 pm : la liaison double Cr=O est plus courte que les liaisons simples Cr–O(peroxo). L'écart Δl = 180 − 164 = 16 pm était **attendu**, comme le montre le modèle des rayons covalents.

Une longueur de liaison est voisine de la somme des rayons covalents des deux atomes liés. L'annexe 4 donne le rayon covalent de l'oxygène, moitié de la distance O–O : 147/2 = 73,5 pm en liaison simple (H2O2) et 121/2 = 60,5 pm en liaison double (O2). Du seul fait de l'oxygène, on attend donc :

$$
l_{\mathrm{Cr-O}} - l_{\mathrm{Cr=O}} \approx 73{,}5 - 60{,}5 = 13\ \mathrm{pm}
$$

L'écart mesuré (16 pm) est bien de cet ordre de grandeur. Le petit surplus peut venir du chrome, dont le rayon covalent diminue aussi en liaison double.

### Q9
#### Solution
Le maximum d'absorption à 580 nm se situe dans le **jaune** du cercle chromatique (annexe 6 : jaune repéré à 575 nm, orange à 610 nm). La couleur perçue est la couleur complémentaire, diamétralement opposée sur le cercle : l'indigo (440 nm) fait face au jaune et le bleu (475 nm) à l'orange, soit un bleu tirant sur l'indigo :

$$
\boxed{\text{la solution de } \mathrm{CrO_5} \text{ est bleue}}
$$

(cohérent avec le « complexe de chrome bleu » de l'énoncé).

### Q10
#### Solution
Dans H2CrO4, le chrome central (NO +VI) est lié à deux oxygènes par double liaison et à deux groupes hydroxyle par liaison simple :

```text
          O
          ‖
     HO — Cr — OH
          ‖
          O
```

(deux liaisons Cr=O et deux liaisons Cr–OH ; chaque O porte deux doublets non liants).

## Partie II — Mesure de la constante de formation de CrO5 en milieu modérément acide

### Q11
#### Solution
Diagramme de prédominance des couples H2CrO4/HCrO4− (pKa1 = −0,8) et HCrO4−/CrO4²⁻ (pKa2 = 5,9) ; à pH = pKa, les deux formes d'un couple sont en concentrations égales :

```text
      H2CrO4             HCrO4−           CrO4²⁻
  ───────────────┬─────────────────────┬───────────  pH
            pKa1 = −0,8           pKa2 = 5,9
```

À pH = 1,50, on a pKa1 < 1,50 < pKa2 :

$$
\boxed{\text{à pH 1,50, l'acide chromique prédomine sous la forme } \mathrm{HCrO_4^-}}
$$

### Q12
#### Solution
Équilibrage (Cr, O, H et charge) à partir de l'espèce de Q11 :

$$
\boxed{\mathrm{HCrO_4^- + 2\,H_2O_2 + H_3O^+ \rightleftharpoons CrO_5 + 4\,H_2O}}
$$

Ce n'est **pas** une réaction d'oxydoréduction : le chrome reste au NO +VI et les oxygènes de H2O2 (−I) restent au NO −I dans les groupes peroxo de CrO5 — c'est une substitution de ligands (deux O²⁻ remplacés par deux O2²⁻). Constante d'équilibre standard :

$$
K^\circ = \frac{a(\mathrm{CrO_5})\,a(\mathrm{H_2O})^4}{a(\mathrm{HCrO_4^-})\,a(\mathrm{H_2O_2})^2\,a(\mathrm{H_3O^+})}
$$

En solution diluée (a(H2O) ≈ 1 et a(X) ≈ [X]/c°) :

$$
K^\circ = \frac{[\mathrm{CrO_5}]/c^\circ}{\left([\mathrm{HCrO_4^-}]/c^\circ\right)\left([\mathrm{H_2O_2}]/c^\circ\right)^2\left([\mathrm{H_3O^+}]/c^\circ\right)}
$$

### Q13
#### Solution
Loi de Beer-Lambert, à longueur d'onde fixée :

$$
A = \varepsilon\, \ell\, C
$$

A = log10(I0/I) est l'absorbance (sans unité), I0 l'intensité incidente et I l'intensité transmise ; ε est le coefficient d'absorption molaire (L·mol⁻¹·cm⁻¹), propre à l'espèce absorbante et à λ ; ℓ est l'épaisseur de solution traversée (cm) ; C est la concentration (mol·L⁻¹). La loi est valable en solution diluée, en milieu non diffusant, en lumière monochromatique ; les absorbances de plusieurs espèces à une même longueur d'onde sont additives.

### Q14
#### Solution
Tableau d'avancement de la réaction de Q12 (x = avancement par litre de solution) :

| espèce | $\mathrm{HCrO_4^-}$ | $\mathrm{2\,H_2O_2}$ | $\mathrm{H_3O^+}$ | $\mathrm{CrO_5}$ |
|---|---|---|---|---|
| état initial | $C_{Cr}$ | $C^0_{\mathrm{H_2O_2}}$ | excès (pH fixé) | 0 |
| en cours | $C_{Cr} - x$ | $C^0_{\mathrm{H_2O_2}} - 2x$ | ≈ constante | $x$ |
| à l'équilibre | $C_{Cr} - x_{eq}$ | $C^0_{\mathrm{H_2O_2}} - 2x_{eq}$ | ≈ constante | $x_{eq}$ |

avec C_Cr = 8,00×10⁻⁵ mol·L⁻¹. La concentration initiale en peroxyde d'hydrogène, notée ici C⁰(H2O2), est celle que l'énoncé note $C_{\mathrm{H_2O_2}}$. Le chrome est le réactif en défaut : x_max = C_Cr. À l'équilibre, x_eq/(C_Cr − x_eq) = K°[H3O+][H2O2]² (Q12) : ce rapport croît avec la concentration en peroxyde d'hydrogène. Lorsque C⁰(H2O2) augmente (excès croissant), x_eq → C_Cr :

$$
\boxed{\text{le taux de conversion } \frac{x_{eq}}{C_{Cr}} \text{ augmente et tend vers } 1}
$$

### Q15
#### Solution
À 580 nm, seul CrO5 absorbe : A = ℓ ε(CrO5) [CrO5]. Par définition de ε*, A = ℓ ε* C_Cr, donc ε* = ε(CrO5)·[CrO5]/C_Cr. Quand C⁰(H2O2) croît, [CrO5]eq → C_Cr, d'où :

$$
\boxed{\varepsilon^* \xrightarrow[C^0_{\mathrm{H_2O_2}} \to \infty]{} \varepsilon_\infty = \varepsilon(\mathrm{CrO_5})}
$$

Bilan de chrome (l'autre espèce chromée est HCrO4−, Q11) : C_Cr = [CrO5] + [HCrO4−], d'où :

$$
\varepsilon_\infty - \varepsilon^* = \frac{\varepsilon_\infty}{C_{Cr}}\,[\mathrm{HCrO_4^-}]
$$

En divisant ε* = ε∞[CrO5]/C_Cr par cette relation, on obtient la relation demandée, où [Cr] désigne [HCrO4−] :

$$
\boxed{\frac{\varepsilon^*}{\varepsilon_\infty - \varepsilon^*} = \frac{[\mathrm{CrO_5}]}{[\mathrm{HCrO_4^-}]}}
$$

### Q16
#### Solution
D'après le tableau d'avancement, [H2O2] = C⁰(H2O2) − 2 x_eq, et d'après Q15, x_eq = [CrO5]eq = C_Cr ε*/ε∞. Donc :

$$
\boxed{[\mathrm{H_2O_2}] = C^0_{\mathrm{H_2O_2}} - 2\,C_{Cr}\,\frac{\varepsilon^*}{\varepsilon_\infty}}
$$

### Q17
#### Solution
D'après Q15 :

$$
\frac{\varepsilon^*}{\varepsilon_\infty - \varepsilon^*} = \frac{[\mathrm{CrO_5}]}{[\mathrm{HCrO_4^-}]}
$$

et d'après Q12, K° = [CrO5]/([HCrO4−][H2O2]²[H3O+]) (en unités c°), donc [CrO5]/[HCrO4−] = K°[H2O2]²[H3O+]. D'où :

$$
\log\frac{\varepsilon^*}{\varepsilon_\infty - \varepsilon^*} = 2\log[\mathrm{H_2O_2}] + \log[\mathrm{H_3O^+}] + \log K^\circ
$$

$$
\boxed{\log\frac{\varepsilon^*}{\varepsilon_\infty - \varepsilon^*} = 2\log[\mathrm{H_2O_2}] - \mathrm{pH} + \log K^\circ}
$$

Les droites de la figure 3 ont pour pentes 2,06 et 2,09 ≈ **2** : la stœchiométrie de Q12 (deux H2O2) est confirmée. Effet du pH : H3O+ étant un réactif, quand le pH augmente ([H3O+] diminue), l'ordonnée à l'origine log K° − pH diminue — la droite est d'autant plus basse que le pH est élevé. Quand [H3O+] double (de 0,01 à 0,02 mol·L⁻¹, soit pH 2,0 puis 1,7), la droite doit monter de log 2 ≈ 0,3. C'est le sens observé sur la figure 3 : la droite [H3O+] = 0,02 mol·L⁻¹ est au-dessus de l'autre, de 0,18 à l'origine (5,74 − 5,56) et d'environ 0,26 au milieu du domaine de mesure (log[H2O2] = −2,7). Cet écart est compatible, aux incertitudes près, avec un seul H3O+ dans l'équation.

Deux estimations de K° : log K° = b − log[H3O+] pour chaque droite, d'ordonnée à l'origine b. Pour [H3O+] = 0,02 mol·L⁻¹, avec log(0,02) = −1,7 (annexe 1), puis pour [H3O+] = 0,01 mol·L⁻¹ (pH = 2) :

$$
\log K^\circ \approx 5{,}74 + 1{,}7 = 7{,}44
$$

$$
\log K^\circ \approx 5{,}56 + 2{,}0 = 7{,}56
$$

$$
\boxed{K^\circ \approx 10^{7{,}5} \approx 3\times 10^{7} \ \text{(deux estimations concordantes)}}
$$

### Q18
#### Solution
Loi de Van't Hoff intégrée : d ln K°/d(1/T) = −ΔrH°/R, soit ln K° = −(ΔrH°/R)(1/T) + ΔrS°/R. Le tracé étant une droite, l'enthalpie et l'entropie standard de réaction sont indépendantes de la température sur l'intervalle étudié (approximation d'Ellingham). L'énoncé donne la pente en K⁻¹ ; une pente en fonction de 1/T s'exprime en K. La droite ln K° = f(1/T) a pour pente a = −ΔrH°/R = 7,6×10³ K et pour ordonnée à l'origine b = ΔrS°/R = −8,7 :

$$
\Delta_r H^\circ = -7{,}6\times10^{3}\times 8{,}314 \approx -63\ \mathrm{kJ\cdot mol^{-1}}
$$

$$
\Delta_r S^\circ = -8{,}7\times 8{,}314 \approx -72\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}
$$

$$
\boxed{\Delta_r H^\circ < 0 \ \text{: la réaction de formation de } \mathrm{CrO_5} \text{ est exothermique}}
$$

(Cohérence : à 298 K, ln K° = 7,6×10³/298 − 8,7 ≈ 16,8, soit K° ≈ 2×10⁷, du même ordre de grandeur que les deux estimations de Q17.)

## Partie III — Évolution des solutions acides aqueuses de CrO5

### Q19
#### Solution
Bilan (1,5 équivalent de O2 et 0,5 équivalent de H2O2 par équivalent de CrO5, chrome final Cr³⁺) :

$$
\boxed{\mathrm{2\,CrO_5 + 6\,H^+ \rightarrow 2\,Cr^{3+} + 3\,O_2 + H_2O_2 + 2\,H_2O}}
$$

C'est une réaction d'oxydoréduction : le chrome passe de +VI dans CrO5 à +III dans Cr³⁺ (**CrO5 est l'oxydant**), tandis que les oxygènes peroxo (−I) de CrO5 sont oxydés en O2 (NO 0) (**le ligand peroxo est le réducteur**). Bilan d'électrons par mole de CrO5 : 3 e⁻ gagnés par Cr (+VI → +III), 3 e⁻ perdus par les 3 O (−I → 0) formant 1,5 O2.

### Q20
#### Solution
Avec Ka = [H3O+][CrO5]/[CrO5H+] et [CrO5]tot = [CrO5] + [CrO5H+] : [CrO5] = [CrO5]tot·Ka/([H3O+] + Ka) et [CrO5H+] = [CrO5]tot·[H3O+]/([H3O+] + Ka). En injectant dans r = k1[CrO5][H3O+] + k2[CrO5H+][H3O+] = k_d[CrO5]tot :

$$
\boxed{k_d = \frac{[\mathrm{H_3O^+}]\,\left(k_1 K_a + k_2[\mathrm{H_3O^+}]\right)}{[\mathrm{H_3O^+}] + K_a}}
$$

### Q21
#### Solution
En réarrangeant l'expression de k_d :

$$
\frac{k_d\left([\mathrm{H_3O^+}] + K_a\right)}{[\mathrm{H_3O^+}]} = k_1 K_a + k_2 [\mathrm{H_3O^+}]
$$

On trace Y = k_d(1 + Ka/[H3O+]) en fonction de X = [H3O+] pour les différentes conditions opératoires (pH variés) : si la loi est suivie, les points sont alignés sur une droite de **pente k2** et d'**ordonnée à l'origine k1 Ka** ; Ka étant connue (annexe 2), on en déduit k2 = pente et k1 = (ordonnée à l'origine)/Ka.

### Q22
#### Solution
pH = 2, donc [H3O+] = 10⁻² mol·L⁻¹. Avec Ka = 8 (annexe 2), k1 = 0,13 L·mol⁻¹·s⁻¹ et k2 = 1,1 L·mol⁻¹·s⁻¹ :

$$
k_d = \frac{10^{-2}\left(0{,}13\times 8 + 1{,}1\times 10^{-2}\right)}{10^{-2} + 8} \approx 1{,}31\times 10^{-3}\ \mathrm{s^{-1}}
$$

La réaction est de premier ordre en [CrO5]tot, donc t1/2 = ln 2/k_d (ln 2 = 0,7, annexe 1) :

$$
\boxed{t_{1/2} = \frac{0{,}7}{1{,}31\times10^{-3}} \approx 5{,}3\times10^{2}\ \mathrm{s}}
$$

(soit ≈ 8,9 min).

## Bilan

- **Partie I** : NO usuels (H +I, O −II sauf peroxo −I) ; Lewis de H2O2 et O2 ; dismutation 2 H2O2 → 2 H2O + O2, n = 2, E° = 1,08 V, log K ≈ 36,6, K ≈ 4×10³⁶ (instabilité thermodynamique, cinétique lente d'où la conservation au froid et à l'obscurité) ; CrO5 = Cr(+VI) avec un oxo (−II) et deux groupes peroxo (−I) ; l(O–O) = 144 pm (peroxo, cf. 147 pm dans H2O2), l(Cr=O) = 164 pm < l(Cr–O) = 180 pm (double liaison plus courte) ; absorption à 580 nm (jaune absorbé) → solution bleue.
- **Partie II** : à pH 1,50, HCrO4− prédomine (pKa1 = −0,8, pKa2 = 5,9) ; formation HCrO4− + 2 H2O2 + H3O+ → CrO5 + 4 H2O (substitution de ligands, pas une redox) ; Beer-Lambert A = εℓC ; ε* → ε∞ = ε(CrO5) et ε∞ − ε* = (ε∞/C_Cr)[HCrO4−]eq ; [H2O2] = C⁰ − 2 C_Cr ε*/ε∞ ; log(ε*/(ε∞−ε*)) = 2 log[H2O2] − pH + log K° (pente 2 = stœchiométrie), K° ≈ 3×10⁷ (log K° = 7,44 et 7,56) ; Van't Hoff : ΔrH° ≈ −63 kJ·mol⁻¹ (exothermique), ΔrS° ≈ −72 J·K⁻¹·mol⁻¹.
- **Partie III** : 2 CrO5 + 6 H+ → 2 Cr³⁺ + 3 O2 + H2O2 + 2 H2O (rédox : CrO5 oxydant, ligand peroxo réducteur) ; k_d = [H3O+](k1Ka + k2[H3O+])/([H3O+]+Ka) ; à pH 2, k_d ≈ 1,31×10⁻³ s⁻¹ et t1/2 ≈ 5,3×10² s ≈ 9 min.