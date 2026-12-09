# Mines-Ponts PSI — Chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2023 : **1 h 30**, calculatrice et tout dispositif électronique interdits, sujet de 5 pages avec 6 annexes. Le sujet, « Étude du complexe de chrome CrO₅ », comporte **trois parties indépendantes et 22 questions** ; l'énoncé précise qu'aucune connaissance sur la chimie des complexes n'est requise — tout est ramené à des outils de première année.

**Notions du programme mobilisées** :

- **Partie 1 — Études structurales (Q1–Q10)** : règles des nombres d'oxydation (électronégativité), formules de Lewis, ordre de liaison et longueur de liaison, couples redox et constante d'équilibre ($E^\circ$, relation de Nernst à l'équilibre), stabilité thermodynamique vs cinétique, structure d'un complexe oxo-peroxo, cercle chromatique et couleur complémentaire.
- **Partie 2 — Constante de formation de CrO₅ en milieu modérément acide (Q11–Q18)** : diagrammes de prédominance acide/base (pKa), écriture d'une équation bilan, loi de Beer-Lambert et spectrophotométrie, tableau d'avancement, constante d'équilibre en solution diluée, exploitation graphique (pente, ordonnée à l'origine, effet d'un réactif), loi de van't Hoff ($\Delta_r H^\circ$, $\Delta_r S^\circ$).
- **Partie 3 — Évolution des solutions acides de CrO₅ (Q19–Q22)** : bilan redox d'une décomposition, loi de vitesse d'ordre 1 apparent, prise en compte d'un pré-équilibre acido-basique (forme protonée CrO₅H⁺), temps de demi-réaction.

**Difficulté et gestion du temps** : 22 questions en 90 minutes, soit environ 4 minutes par question — il faut avancer sans s'arrêter. Questions rapides et sûres : Q1–Q3, Q6–Q7, Q9, Q11, Q13, Q19 (écriture de bilan). Questions calculatoires à ne pas manquer : Q4 (constante d'équilibre redox), Q17 (deux estimations de K°), Q18 (van't Hoff), Q22 (temps de demi-réaction). Les questions charnières, plus longues mais bien guidées par l'énoncé : Q12 (stœchiométrie de la formation), Q15–Q16 (lien entre ε* et l'avancement), Q20–Q21 (expression de k_app et linéarisation).

**Limite de la source** : extraction en texte brut ; les figures 1 et 2 ne sont connues que par leur légende et leurs cotes (180, 164, 144 pm), la figure 3 par ses axes et les équations des deux droites (y = 2,06x + 5,74 ; y = 2,09x + 5,56), les étiquettes de pH étant partiellement illisibles (valeurs inférées de l'annexe 1, voir revue). Toutes les questions sont traitées, avec la méthode complète et les réponses déductibles du texte.

## Partie 1 — Études structurales

Cette partie enchaîne des questions de cours (Lewis, nombres d'oxydation) et une mini-étude thermodynamique de la dismutation de H₂O₂, avant d'aborder la structure du complexe CrO₅. **Rappels de cours** : dans une liaison entre deux atomes différents, le doublet liant est attribué à l'atome le plus électronégatif (règle de calcul des NO) ; la somme des NO dans une espèce vaut sa charge. Une liaison d'ordre 2 est plus courte qu'une liaison d'ordre 1 entre les mêmes atomes. Pour une réaction redox, à l'équilibre $\log K = nE^\circ_{\text{pile}}/0{,}059$ à 298 K.

### Q1
> [!INDICATION]
> Rappeler la règle d'attribution des doublets liants dans une liaison (électronégativité de O et de H).

> [!INDICATION]
> Vérifier le résultat par la neutralité électrique de la molécule.

#### Solution
L'oxygène est plus électronégatif que l'hydrogène : dans chaque liaison O–H de H–O–H, le doublet liant est attribué à l'oxygène. Il en résulte :

$$\boxed{\mathrm{NO(H)} = +\mathrm{I}}$$

$$\boxed{\mathrm{NO(O)} = -\mathrm{II}}$$

Vérification : 2×(+I) + (−II) = 0, la molécule étant neutre.

### Q2
> [!INDICATION]
> Écrire le squelette H–O–O–H et répartir les doublets non liants pour épuiser les électrons de valence.

> [!INDICATION]
> Pour le NO de O dans H₂O₂, distinguer la liaison O–O (homopolaire : doublet partagé équitablement) de la liaison O–H (doublet attribué à O).

> [!INDICATION]
> Comparer les ordres de liaison de O₂ et de H₂O₂, et relier cette comparaison aux longueurs de liaison données en annexe 4.

#### Solution
Formule de Lewis de H₂O₂ :

```text
H — O — O — H      chaque O porte deux doublets non liants
```

Chaque O gagne un électron via la liaison O–H et en partage un dans la liaison O–O homopolaire :

$$\boxed{\mathrm{NO(O)} = -\mathrm{I}\ \text{dans}\ \mathrm{H_2O_2}}$$

Dioxygène : $\mathrm{O=O}$ (liaison double, deux doublets non liants par O), NO(O) = 0. Annexe 4 : $l_{\mathrm{O=O}} = 121$ pm (ordre 2) dans O₂, $l_{\mathrm{O-O}} = 147$ pm (ordre 1) dans H₂O₂. La liaison simple est donc **plus longue** que la liaison double : moins de doublets partagés, liaison plus longue et plus faible.

> [!METHODE]
> Longueur de liaison et ordre de liaison sont anti-liés : retenir l'ancrage chiffré O=O (121 pm) vs O–O (147 pm) pour discuter toute liaison O–O.

### Q3
> [!INDICATION]
> « Dismutation » : une même espèce est à la fois oxydée et réduite. Écrire la demi-oxydation et la demi-réduction de H₂O₂, puis les combiner.

#### Solution
H₂O₂ est oxydé en O₂ et réduit en H₂O :

$$\boxed{2\,\mathrm{H_2O_2(aq)} \rightarrow 2\,\mathrm{H_2O(l)} + \mathrm{O_2(g)}}$$

### Q4
> [!INDICATION]
> Identifier l'oxydant et le réducteur parmi les deux couples de l'annexe 5, et calculer la f.é.m. standard de la dismutation.

> [!INDICATION]
> Relier la constante d'équilibre à la f.é.m. standard à 298 K (0,059 V = RT ln 10 / F) et compter les électrons échangés.

#### Solution
Couple H₂O₂/H₂O ($E^\circ = 1{,}77$ V) : réduction, $\mathrm{H_2O_2 + 2H^+ + 2e^- \to 2H_2O}$. Couple O₂/H₂O₂ ($E^\circ = 0{,}69$ V) : oxydation, $\mathrm{H_2O_2 \to O_2 + 2H^+ + 2e^-}$. La dismutation échange $n = 2$ électrons :

$$E^\circ_{\text{pile}} = 1{,}77 - 0{,}69 = 1{,}08\ \mathrm{V}$$

$$\log K = \frac{nE^\circ_{\text{pile}}}{0{,}059} = \frac{2\times1{,}08}{0{,}059} \approx 36{,}6$$

$$\boxed{K \approx 10^{36{,}6} \approx 4\times10^{36}}$$

Commentaire : $K \gg 1$ ($\Delta_r G^\circ = -nFE^\circ \approx -208$ kJ·mol⁻¹) — la dismutation est quasi totale thermodynamiquement ; les solutions de H₂O₂ ne sont que **métastables** (cinétiquement lentes sans catalyseur).

> [!PIEGE]
> Ne pas confondre constante d'équilibre (thermodynamique, énorme ici) et vitesse de réaction (lente en pratique) : c'est toute la question Q5.

### Q5
> [!INDICATION]
> La lumière et la température changent-elles K ? Non : ce sont des facteurs cinétiques. Quels processus physiques accélèrent la rupture de la liaison O–O ?

#### Solution
La lumière (UV) et la température agissent uniquement sur la **cinétique**. La lumière peut rompre homolytiquement la liaison O–O et former des radicaux HO• qui amorcent une décomposition en chaîne ; la température accélère la réaction (loi d'Arrhenius). D'où flacon **opaque** et **basse température** pour ralentir la dismutation.

### Q6
> [!INDICATION]
> 4ᵉ ligne, 6ᵉ colonne : écrire la configuration électronique de Cr (Z = 24, annexe 3) et compter les électrons de valence. Le NO maximal s'obtient en cédant tous ces électrons.

#### Solution
Configuration $[\mathrm{Ar}]\,3d^5\,4s^1$ :

$$\boxed{6\ \text{électrons de valence}}$$

$$\boxed{\mathrm{NO_{max}(Cr)} = +\mathrm{VI}}$$

(réalisé dans CrO₃, H₂CrO₄, CrO₄²⁻).

### Q7
> [!INDICATION]
> Sur la figure 1 (pyramide à base carrée), distinguer l'oxygène du sommet (oxo) des quatre oxygènes de la base reliés deux à deux par des arêtes : quels groupes forment-ils, et quel est leur NO ?

> [!INDICATION]
> Écrire la neutralité de la molécule avec les NO des oxygènes ; recouper avec le NO maximal du chrome (Q6).

#### Solution
Un O au sommet (oxo, liaison double Cr=O, NO = −II) et quatre O à la base formant deux arêtes O–O : deux groupes peroxo O₂²⁻ (NO = −I). Neutralité :

$$\mathrm{NO(Cr)} + (-\mathrm{II}) + 4\times(-\mathrm{I}) = 0$$

$$\boxed{\mathrm{NO(Cr)} = +\mathrm{VI}\ \text{dans}\ \mathrm{CrO_5}}$$

(Si les cinq O étaient à −II, le chrome serait à +X > +VI, impossible.)

### Q8
> [!INDICATION]
> Comparer l(O–O) = 144 pm de la figure 2 aux deux longueurs de l'annexe 4 (O=O 121 pm ; O–O de H₂O₂ 147 pm) : quelle nature pour les quatre O de la base ?

> [!INDICATION]
> Pour Cr–O : une liaison double est-elle plus longue ou plus courte qu'une liaison simple entre les mêmes atomes ? L'ordre de grandeur de l'écart observé est-il cohérent ?

#### Solution
$l_{\mathrm{O-O}} = 144$ pm ≈ 147 pm (H₂O₂) et ≫ 121 pm (O₂) : les quatre O de la base forment bien **deux groupes peroxo O₂²⁻** (liaison simple). $l_{\mathrm{Cr=O}} = 164$ pm < $l_{\mathrm{Cr-O}} = 180$ pm : la liaison double est plus courte que la simple, comme attendu ; l'écart (16 pm, ≈ 9 %) est du même ordre que celui de O₂/H₂O₂ (26 pm, ≈ 18 %). Le raisonnement par rayons covalents ($l_{\text{simple}} \approx r_{\mathrm{cov}}(\mathrm{Cr}) + r_{\mathrm{cov}}(\mathrm{O})$, liaison double raccourcie) conduit au même ordre de grandeur. (Table de rayons covalents absente de l'extraction texte : comparaison ancrée sur l'annexe 4 — voir revue.)

> [!METHODE]
> Pour commenter des longueurs de liaison : les comparer à des longueurs de référence connues (annexe 4) et relier la différence à l'ordre de liaison.

### Q9
> [!INDICATION]
> Placer 580 nm sur le cercle chromatique de l'annexe 6 : quelle couleur est absorbée ? La couleur perçue est la couleur complémentaire.

#### Solution
580 nm tombe dans la zone **jaune-orangé** (575 nm = jaune, 610 nm = orange). La solution absorbe le jaune-orangé et transmet le complémentaire :

$$\boxed{\text{la solution de}\ \mathrm{CrO_5}\ \text{est bleue}}$$

### Q10
> [!INDICATION]
> Compter les électrons de valence de H₂CrO₄, placer Cr au centre, et répartir les liaisons (doubles ou simples, groupes OH) pour annuler toutes les charges formelles.

#### Solution
32 électrons de valence ; structure à charges formelles nulles :

```text
          O
          ‖
H — O — Cr — O — H
          ‖
          O
```

#### Compléments de cours — Partie 1 (Lewis, nombres d'oxydation, redox)

**Nombres d'oxydation.** Dans une liaison, le doublet liant est attribué à l'atome le plus électronégatif ; une liaison homopolaire ne change rien. La somme des NO égale la charge de l'espèce. Ordres de liaison usuels pour l'oxygène : O₂ (ordre 2, 121 pm, NO 0), peroxyde O₂²⁻ (ordre 1, ~147 pm, NO −I), oxo O²⁻ (NO −II).

**Constante d'équilibre d'une réaction redox.** À 298 K, $\log K = \dfrac{nE^\circ_{\text{pile}}}{0{,}059}$ avec $E^\circ_{\text{pile}} = E^\circ_{\text{oxydant}} - E^\circ_{\text{réducteur}}$ et $n$ le nombre d'électrons échangés. $K \gg 1$ signifie réaction quasi totale (mais pas nécessairement rapide : distinguer thermodynamique et cinétique).

**Couleur et absorption.** La couleur perçue est la complémentaire de la couleur absorbée (cercle chromatique) : absorption vers 580 nm (jaune-orangé) → solution bleue.

## Partie 2 — Mesure de la constante de formation de CrO₅ en milieu modérément acide

Cette partie est le cœur quantitatif du sujet : après le diagramme de prédominance, on écrit la réaction de formation, puis on exploite la spectrophotométrie (Beer-Lambert) pour relier l'absorbance à l'avancement, et enfin la figure 3 pour obtenir K° et son évolution avec la température. **Rappels de cours** : diagramme de prédominance acide/base à partir des pKa ; loi de Beer-Lambert $A = \varepsilon\ell c$ ; constante d'équilibre en solution diluée (a(H₂O) = 1) ; $\log K = nE^\circ/0{,}059$ n'intervient pas ici (pas de redox) ; van't Hoff : $\ln K^\circ = -\dfrac{\Delta_r H^\circ}{RT} + \dfrac{\Delta_r S^\circ}{R}$.

### Q11
> [!INDICATION]
> À partir des deux pKa de l'annexe 2, dresser l'axe des pH avec les trois espèces de l'acide chromique et leurs zones de prédominance.

> [!INDICATION]
> Où se situe pH = 1,50 par rapport aux deux pKa ?

#### Solution
pKa₁ = −0,8 (H₂CrO₄/HCrO₄⁻), pKa₂ = 5,9 (HCrO₄⁻/CrO₄²⁻) :

```text
  H2CrO4   |    HCrO4−    |   CrO4²−
-----------(-0,8)----------(5,9)----------> pH
```

À pH = 1,50 (pKa₁ < pH < pKa₂) :

$$\boxed{\mathrm{HCrO_4^-}\ \text{prédomine}}$$

### Q12
> [!INDICATION]
> Équilibrer la réaction entre HCrO₄⁻, H₂O₂, H₃O⁺ d'une part, CrO₅ et H₂O d'autre part (Cr, O, H, charge). Combien de H₂O₂ par CrO₅ ?

> [!INDICATION]
> Comparer les NO du chrome et des oxygènes de part et d'autre : y a-t-il eu transfert d'électrons ?

> [!INDICATION]
> Écrire K° avec les activités, puis simplifier en solution diluée (a(H₂O) = 1).

#### Solution
Bilan :

$$\boxed{\mathrm{HCrO_4^-} + 2\,\mathrm{H_2O_2} + \mathrm{H_3O^+} \rightarrow \mathrm{CrO_5} + 4\,\mathrm{H_2O}}$$

(Cr 1 = 1 ; O : 4+4+1 = 9 = 5+4 ; H : 1+4+3 = 8 = 2×4 ; charge : −1+1 = 0.) Ce n'est **pas** une réaction d'oxydoréduction : Cr reste à +VI, les O peroxo (−I) de H₂O₂ se retrouvent dans les groupes peroxo de CrO₅ — substitution de ligands + transfert acido-basique. Constante d'équilibre :

$$K^\circ = \frac{a(\mathrm{CrO_5})\,a(\mathrm{H_2O})^4}{a(\mathrm{HCrO_4^-})\,a(\mathrm{H_2O_2})^2\,a(\mathrm{H_3O^+})}$$

$$\boxed{K^\circ \approx \frac{[\mathrm{CrO_5}]}{[\mathrm{HCrO_4^-}]\,[\mathrm{H_2O_2}]^2\,[\mathrm{H_3O^+}]}}\quad (\text{mol·L}^{-1})$$

> [!PIEGE]
> Le coefficient 2 devant H₂O₂ (visible aussi en Q16) est l'indice clé de la stœchiométrie ; ne pas l'oublier dans K° (il apparaîtra comme exposant 2, confirmé par la pente de la figure 3 en Q17).

### Q13
> [!INDICATION]
> Énoncer la loi de Beer-Lambert et définir chaque terme avec ses unités. Quelles sont les conditions de validité ?

#### Solution

$$\boxed{A = \varepsilon\,\ell\,c}$$

$A$ : absorbance (sans unité) ; $\varepsilon$ : coefficient d'absorption molaire (L·mol⁻¹·cm⁻¹) ; $\ell$ : longueur de la cuve (cm) ; $c$ : concentration (mol·L⁻¹). Valable en solution diluée, lumière monochromatique, milieu non diffusant ; absorbances additives ($A = \sum_i \varepsilon_i\ell c_i$).

### Q14
> [!INDICATION]
> Dresser le tableau d'avancement de la réaction de Q12 en concentrations (état initial, équilibre, avancement x). Qui est le réactif en défaut ?

> [!INDICATION]
> Que devient l'avancement maximal x quand l'excès de H₂O₂ augmente ? Penser à Le Chatelier.

#### Solution

| Espèce | HCrO₄⁻ | 2 H₂O₂ | H₃O⁺ | CrO₅ | 4 H₂O |
|---|---|---|---|---|---|
| État initial | $C_{\mathrm{Cr}}$ | $[\mathrm{H_2O_2}]_0$ | $10^{-\mathrm{pH}}$ | 0 | solvant |
| Équilibre | $C_{\mathrm{Cr}} - x$ | $[\mathrm{H_2O_2}]_0 - 2x$ | $10^{-\mathrm{pH}} - x$ | $x$ | solvant $+ 4x$ |

Le chrome est en défaut ($C_{\mathrm{Cr}} = 8{,}00\times10^{-5}$ mol·L⁻¹). Quand $[\mathrm{H_2O_2}]_0$ augmente, $x \to C_{\mathrm{Cr}}$ : le taux de conversion $\tau = x/C_{\mathrm{Cr}}$ **tend vers 1** (Le Chatelier).

### Q15
> [!INDICATION]
> À 580 nm, seule CrO₅ absorbe : écrire A avec Beer-Lambert, puis ε* = A/(ℓ C_Cr) en fonction de [CrO₅]. Que devient ε* quand [H₂O₂]₀ → ∞ ?

> [!INDICATION]
> Exprimer la conservation de l'élément chrome (C_Cr = [CrO₅] + [Cr]eq) et en déduire ε∞ − ε*.

#### Solution
$A = \varepsilon(\mathrm{CrO_5})\,\ell\,[\mathrm{CrO_5}]$, donc :

$$\varepsilon^* = \varepsilon(\mathrm{CrO_5})\,\frac{[\mathrm{CrO_5}]}{C_{\mathrm{Cr}}} = \varepsilon(\mathrm{CrO_5})\,\frac{x}{C_{\mathrm{Cr}}}$$

Quand $[\mathrm{H_2O_2}]_0 \to \infty$, $x \to C_{\mathrm{Cr}}$ (Q14) :

$$\boxed{\varepsilon_\infty = \varepsilon(\mathrm{CrO_5})}$$

Conservation du chrome : $C_{\mathrm{Cr}} = [\mathrm{CrO_5}] + [\mathrm{Cr}]_{\mathrm{eq}}$ avec $[\mathrm{Cr}]_{\mathrm{eq}} = [\mathrm{HCrO_4^-}]_{\mathrm{eq}}$ (espèce de Q11). Alors :

$$\varepsilon_\infty - \varepsilon^* = \varepsilon(\mathrm{CrO_5})\,\frac{C_{\mathrm{Cr}} - [\mathrm{CrO_5}]}{C_{\mathrm{Cr}}}$$

$$\boxed{\varepsilon_\infty - \varepsilon^* = \varepsilon_\infty\,\frac{[\mathrm{Cr}]_{\mathrm{eq}}}{C_{\mathrm{Cr}}}}$$

### Q16
> [!INDICATION]
> D'après le tableau d'avancement, combien de H₂O₂ sont consommés par CrO₅ formé ? Exprimer x avec ε*/ε∞ (Q15).

#### Solution
$2x$ mol·L⁻¹ de H₂O₂ consommés pour $x$ de CrO₅, avec $x = C_{\mathrm{Cr}}\varepsilon^*/\varepsilon_\infty$ :

$$\boxed{[\mathrm{H_2O_2}] = [\mathrm{H_2O_2}]_0 - 2\,C_{\mathrm{Cr}}\,\frac{\varepsilon^*}{\varepsilon_\infty}}$$

### Q17
> [!INDICATION]
> Réécrire K° avec les concentrations à l'équilibre ; exprimer [CrO₅]/[HCrO₄⁻] avec ε* et ε∞ (Q15), et passer au logarithme décimal.

> [!INDICATION]
> Quelle pente la droite doit-elle avoir ? Que vaut l'ordonnée à l'origine en fonction de log K° et du pH ? Quel est l'effet d'une augmentation de pH à [H₂O₂] fixé ?

> [!INDICATION]
> Pour les deux estimations de K° : log K° = ordonnée à l'origine + pH. Lire les deux ordonnées à l'origine sur la figure 3 et utiliser les deux valeurs de [H₃O⁺] des séries (annexe 1 : log 0,02 = −1,7).

#### Solution
Avec Q15, $[\mathrm{CrO_5}]/[\mathrm{HCrO_4^-}] = \varepsilon^*/(\varepsilon_\infty-\varepsilon^*)$, donc :

$$\frac{\varepsilon^*}{\varepsilon_\infty-\varepsilon^*} = K^\circ\,[\mathrm{H_3O^+}]\,[\mathrm{H_2O_2}]^2$$

$$\boxed{\log\frac{\varepsilon^*}{\varepsilon_\infty-\varepsilon^*} = 2\log[\mathrm{H_2O_2}] + \log K^\circ - \mathrm{pH}}$$

Pente 2 attendue (2 H₂O₂ par CrO₅) ; les pentes mesurées 2,06 et 2,09 confirment la **stœchiométrie**. Effet du pH : ordonnée à l'origine = $\log K^\circ - \mathrm{pH}$ ; à $[\mathrm{H_2O_2}]$ fixé, un pH plus élevé (moins de H₃O⁺, réactif) diminue $\varepsilon^*/(\varepsilon_\infty-\varepsilon^*)$ : moins de CrO₅ formé (Le Chatelier). Estimations de K° : $\log K^\circ = b + \mathrm{pH}$ avec $b_1 = 5{,}74$, $b_2 = 5{,}56$ et les deux séries à $[\mathrm{H_3O^+}] = 0{,}03$ mol·L⁻¹ (pH ≈ 1,52) et 0,02 mol·L⁻¹ (pH = 1,70 ; log 0,02 = −1,7 en annexe 1, et 5,74 − 5,56 = 0,18 = log(0,03/0,02)) :

$$\log K^\circ \approx 5{,}74 + 1{,}52 \approx 7{,}26$$

$$\log K^\circ \approx 5{,}56 + 1{,}70 \approx 7{,}26$$

$$\boxed{K^\circ \approx 10^{7{,}26} \approx 2\times10^{7}\ \mathrm{L^2\cdot mol^{-2}}}$$

> [!METHODE]
> Exploitation d'une droite de régression : la pente livre la stœchiométrie (exposant), l'ordonnée à l'origine livre la constante (corrigée ici du pH). Toujours confronter les deux séries entre elles.

### Q18
> [!INDICATION]
> Rappeler la forme intégrée de la loi de van't Hoff : ln K° en fonction de 1/T, avec la pente et l'ordonnée à l'origine. Quelles grandeurs en déduit-on ?

> [!INDICATION]
> Le signe de la pente donne le signe de ΔrH° : la réaction est-elle endo- ou exothermique ?

#### Solution
$\ln K^\circ = -\dfrac{\Delta_r H^\circ}{R}\,\dfrac{1}{T} + \dfrac{\Delta_r S^\circ}{R}$ : pente $a = -\Delta_r H^\circ/R$, ordonnée à l'origine $b = \Delta_r S^\circ/R$. Numériquement ($a = 7{,}6\times10^{3}$ K, $b = -8{,}7$) :

$$\Delta_r H^\circ = -aR = -7{,}6\times10^{3}\times8{,}314 \approx -6{,}3\times10^{4}\ \mathrm{J\cdot mol^{-1}}$$

$$\Delta_r S^\circ = bR = -8{,}7\times8{,}314 \approx -72\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\boxed{\Delta_r H^\circ \approx -63\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{\Delta_r S^\circ \approx -72\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

$\Delta_r H^\circ < 0$ : la formation de CrO₅ est **exothermique**. Cohérence : à 298 K, $\ln K^\circ = 7{,}6\times10^{3}/298 - 8{,}7 \approx 16{,}8$, soit $\log K^\circ \approx 7{,}3$, conforme à Q17.

#### Compléments de cours — Partie 2 (équilibres en solution, spectrophotométrie, thermochimie)

**Diagramme de prédominance.** Pour un polyacide, les zones de prédominance se lisent directement sur l'axe des pH avec les pKa ; à pH = (pKa₁+pKa₂)/2, les deux espèces conjuguées sont à concentrations égales.

**Beer-Lambert et avancement.** Si une seule espèce absorbe à la longueur d'onde de travail, $A$ est proportionnelle à sa concentration ; l'absorptivité molaire apparente $\varepsilon^* = A/(\ell C_{\text{tot}})$ varie entre 0 (pas de produit) et $\varepsilon_\infty = \varepsilon(\text{produit})$ (conversion totale). La différence $\varepsilon_\infty - \varepsilon^*$ mesure la concentration résiduelle du réactif (Q15), et la stœchiométrie relie la consommation des autres réactifs à celle du produit (Q16).

**Constante d'équilibre et effet du pH.** $K^\circ$ s'exprime avec les activités ; en solution aqueuse diluée, $a(\mathrm{H_2O}) = 1$ et $a_i \approx c_i/c^\circ$. Si H₃O⁺ est réactif, $\log K^\circ - \mathrm{pH}$ fixe l'ordonnée à l'origine des droites de la figure 3 : milieu plus acide → plus de produit (Le Chatelier).

**Van't Hoff.** $\dfrac{d\ln K^\circ}{d(1/T)} = -\dfrac{\Delta_r H^\circ}{R}$ : pente négative → $\Delta_r H^\circ > 0$ (endothermique), pente positive → exothermique. L'ordonnée à l'origine (1/T → 0) vaut $\Delta_r S^\circ/R$. Toujours recouper $\ln K^\circ(298\ \mathrm{K})$ avec une valeur déterminée par ailleurs (ici Q17).

## Partie 3 — Évolution des solutions acides aqueuses de CrO₅

Dernière partie, plus courte : bilan de la décomposition redox de CrO₅, puis étude cinétique avec un pré-équilibre acido-basique sur CrO₅/CrO₅H⁺. **Rappels de cours** : loi de vitesse d'ordre 1, $t_{1/2} = \ln 2/k$ ; dégénérescence de l'ordre (réactifs en grand excès, k_app) ; pré-équilibre rapide (Ka) et répartition des formes acide/base ; linéarisation d'une loi de vitesse pour extraire les constantes.

### Q19
> [!INDICATION]
> Écrire le bilan avec les équivalents donnés (1,5 O₂ et 0,5 H₂O₂ par CrO₅, chrome final Cr³⁺), multiplier par 2 pour avoir des coefficients entiers, équilibrer en H₃O⁺ et H₂O (O, H, charge).

> [!INDICATION]
> Comparer les NO du chrome et des oxygènes de part et d'autre : qui est oxydé, qui est réduit ?

#### Solution
Bilan (×2) :

$$\boxed{2\,\mathrm{CrO_5} + 6\,\mathrm{H_3O^+} \rightarrow 2\,\mathrm{Cr^{3+}} + 3\,\mathrm{O_2} + \mathrm{H_2O_2} + 8\,\mathrm{H_2O}}$$

(O : 10+6 = 16 = 6+2+8 ; H : 18 = 2+16 ; charge : +6 = +6.) C'est une **réaction d'oxydoréduction** : Cr passe de +VI à +III (réduction, 3 e⁻ par Cr, 6 e⁻ pour 2 Cr) pendant que 6 O peroxo (−I) sont oxydés en O₂ (0), libérant 6 e⁻. **Oxydant : CrO₅ (Cr +VI) ; réducteur : CrO₅ (groupes peroxo)** — redox interne.

### Q20
> [!INDICATION]
> Exprimer la répartition acido-basique [CrO₅] et [CrO₅H⁺] en fonction de [CrO₅]tot, de Ka et de [H₃O⁺] (pré-équilibre rapide).

> [!INDICATION]
> Sommer les deux vitesses partielles k₃[CrO₅][H₃O⁺] et k₄[CrO₅H⁺][H₃O⁺], identifier k_app[CrO₅]tot.

#### Solution
$K_a = \dfrac{[\mathrm{H_3O^+}][\mathrm{CrO_5}]}{[\mathrm{CrO_5H^+}]}$ et $[\mathrm{CrO_5}]_{\mathrm{tot}} = [\mathrm{CrO_5}] + [\mathrm{CrO_5H^+}]$ donnent :

$$[\mathrm{CrO_5}] = [\mathrm{CrO_5}]_{\mathrm{tot}}\,\frac{K_a}{K_a + [\mathrm{H_3O^+}]}$$

$$[\mathrm{CrO_5H^+}] = [\mathrm{CrO_5}]_{\mathrm{tot}}\,\frac{[\mathrm{H_3O^+}]}{K_a + [\mathrm{H_3O^+}]}$$

La vitesse globale $r = -\dfrac{d[\mathrm{CrO_5}]_{\mathrm{tot}}}{dt} = k_3[\mathrm{CrO_5}][\mathrm{H_3O^+}] + k_4[\mathrm{CrO_5H^+}][\mathrm{H_3O^+}] = k_{\mathrm{app}}[\mathrm{CrO_5}]_{\mathrm{tot}}$ conduit à :

$$\boxed{k_{\mathrm{app}} = [\mathrm{H_3O^+}]\,\frac{k_3K_a + k_4[\mathrm{H_3O^+}]}{K_a + [\mathrm{H_3O^+}]}}$$

### Q21
> [!INDICATION]
> Ka étant connue, quelles mesures faut-il faire (dégénérescence de l'ordre) ? Comment vérifier que la loi de Q20 est suivie ?

> [!INDICATION]
> Linéariser : réarranger l'expression de k_app pour faire apparaître une droite dont la pente et l'ordonnée à l'origine donnent k₄ et k₃Ka.

#### Solution
On mesure $k_{\mathrm{app}}$ pour plusieurs $[\mathrm{H_3O^+}]$ (H₃O⁺ et H₂O₂ en grand excès, CrO₅ en défaut). La loi est suivie si les points vérifient la forme de Q20. Linéarisation :

$$k_{\mathrm{app}}\,\frac{K_a + [\mathrm{H_3O^+}]}{[\mathrm{H_3O^+}]} = k_3K_a + k_4[\mathrm{H_3O^+}]$$

Le tracé de $\dfrac{k_{\mathrm{app}}(K_a+[\mathrm{H_3O^+}])}{[\mathrm{H_3O^+}]}$ en fonction de $[\mathrm{H_3O^+}]$ est une droite : **pente = $k_4$**, **ordonnée à l'origine = $k_3K_a$**, d'où $k_3$ (Ka connue).

> [!METHODE]
> Pour extraire deux constantes d'une loi de vitesse, chercher la combinaison des données qui se comporte linéairement en la concentration variable ; pente et ordonnée à l'origine donnent alors les constantes.

### Q22
> [!INDICATION]
> Calculer k_app à pH = 2 avec les valeurs numériques données (Ka = 8, k₃ = 0,13, k₄ = 1,1). Quelle forme de CrO₅ domine à ce pH ?

> [!INDICATION]
> Ordre 1 apparent : relier le temps de demi-réaction à k_app (annexe 1 : ln 2 = 0,7).

#### Solution
pH = 2 → $[\mathrm{H_3O^+}] = 10^{-2}$ mol·L⁻¹ :

$$k_{\mathrm{app}} = 10^{-2}\times\frac{0{,}13\times8 + 1{,}1\times10^{-2}}{8+10^{-2}} = 10^{-2}\times\frac{1{,}051}{8{,}01} \approx 1{,}31\times10^{-3}\ \mathrm{s^{-1}}$$

$$\boxed{t_{1/2} = \frac{\ln2}{k_{\mathrm{app}}} \approx \frac{0{,}7}{1{,}31\times10^{-3}} \approx 5{,}3\times10^{2}\ \mathrm{s} \approx 8\ \mathrm{min}\ 50\ \mathrm{s}}$$

À pH 2, $[\mathrm{H_3O^+}] \ll K_a = 8$ (pKa ≈ −0,9) : la forme déprotonée CrO₅ domine et $k_{\mathrm{app}} \approx k_3[\mathrm{H_3O^+}]$.

#### Compléments de cours — Partie 3 (cinétique avec pré-équilibre acido-basique)

**Loi d'ordre 1.** $r = k[\text{A}]$ → $[\text{A}](t) = [\text{A}]_0\,e^{-kt}$ et $t_{1/2} = \ln2/k$, indépendant de la concentration initiale.

**Dégénérescence de l'ordre.** Si tous les réactifs sauf un sont en grand excès, leurs concentrations sont quasi constantes et intégrées dans $k_{\mathrm{app}}$ : la loi devient (pseudo-)premier ordre par rapport au réactif en défaut.

**Pré-équilibre acido-basique rapide.** Si une forme protonée réagit aussi, la concentration totale se répartit selon Ka : $[\text{A}] = [\text{A}]_{\text{tot}}\dfrac{K_a}{K_a+[\mathrm{H_3O^+}]}$, $[\text{HA}] = [\text{A}]_{\text{tot}}\dfrac{[\mathrm{H_3O^+}]}{K_a+[\mathrm{H_3O^+}]}$ (Q20). La vitesse apparente est alors une combinaison de $k_3$ et $k_4$ pondérée par $[\mathrm{H_3O^+}]$. Limite acide ($[\mathrm{H_3O^+}] \gg K_a$) : $k_{\mathrm{app}} \approx k_4[\mathrm{H_3O^+}]$ ; limite basique ($[\mathrm{H_3O^+}] \ll K_a$) : $k_{\mathrm{app}} \approx k_3[\mathrm{H_3O^+}]$ — c'est le cas de Q22 à pH 2.

## Bilan

**Méthodes à retenir** :

- **Lewis et NO** : attribuer les doublets selon l'électronégativité ; comparer les longueurs de liaison à des références (ordre de liaison) ; couleur perçue = complémentaire de la couleur absorbée (Q1–Q2, Q8–Q10).
- **Redox et thermodynamique** : $E^\circ_{\text{pile}} = E^\circ_{\text{ox}} - E^\circ_{\text{red}}$, $\log K = nE^\circ/0{,}059$ à 298 K (Q4 : K ≈ 4×10³⁶ pour la dismutation de H₂O₂) ; thermodynamique (K) vs cinétique (lumière, température) (Q5).
- **Équilibres en solution** : diagramme de prédominance (Q11) ; Beer-Lambert et lien absorbance-avancement, $\varepsilon^*$, $\varepsilon_\infty$ (Q13–Q16) ; droite expérimentale : pente = stœchiométrie, ordonnée à l'origine = log K° − pH (Q17 : K° ≈ 2×10⁷ L²·mol⁻²) ; van't Hoff : pente → ΔrH° ≈ −63 kJ·mol⁻¹ (exothermique), ordonnée → ΔrS° ≈ −72 J·K⁻¹·mol⁻¹ (Q18).
- **Cinétique** : bilan redox d'une décomposition (Q19) ; loi d'ordre 1 avec pré-équilibre acido-basique, $k_{\mathrm{app}} = [\mathrm{H_3O^+}]\frac{k_3K_a+k_4[\mathrm{H_3O^+}]}{K_a+[\mathrm{H_3O^+}]}$ (Q20) ; linéarisation pour extraire k₃ et k₄ (Q21) ; $t_{1/2} = \ln2/k_{\mathrm{app}}$ ≈ 5,3×10² s à pH 2 (Q22).

**Pré-requis à revoir** : règles des NO et formules de Lewis, potentiels standard et constante d'équilibre redox, diagrammes de prédominance acide/base, Beer-Lambert, tableaux d'avancement, loi de van't Hoff, lois de vitesse d'ordre 1 et dégénérescence de l'ordre, pré-équilibres acido-basiques rapides.

**Questions classiques transposables à d'autres sujets** : Q4 (K d'une dismutation), Q8 (lecture de cotes, ordre de liaison), Q15–Q17 (spectrophotométrie + droite de régression, pente/ordonnée), Q18 (van't Hoff), Q20–Q22 (cinétique avec forme protonée, linéarisation, t₁/₂).

**Limites** : les étiquettes de pH de la figure 3 sont partiellement illisibles dans l'extraction texte (valeurs [H₃O⁺] = 0,03 et 0,02 mol·L⁻¹ inférées de l'annexe 1 et de l'écart des ordonnées à l'origine) ; la table de rayons covalents annoncée en Q8 est absente de l'extraction (comparaison faite avec l'annexe 4). Le détail est dans la revue.
