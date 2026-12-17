# Mines-Ponts PSI — Chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/adf70c8684570251b619f1975374e4d05415821e#diff-a73e3401995f20f5cf7e3c7df4ef22fcf207513a13c1d79b97944301be99ba65) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2023 : **1 h 30**, calculatrice et tout dispositif électronique interdits, sujet de 5 pages avec 6 annexes. Le sujet, « Étude du complexe de chrome CrO₅ », comporte **trois parties indépendantes et 22 questions** ; l'énoncé précise qu'aucune connaissance sur la chimie des complexes n'est requise.

**Notions du programme mobilisées** :

- **Partie 1 — Études structurales (Q1–Q10)** : règles des nombres d'oxydation (électronégativité), formules de Lewis, ordre de liaison et longueur de liaison, couples redox et constante d'équilibre ($E^\circ$, relation de Nernst à l'équilibre), stabilité thermodynamique et stabilité cinétique, structure d'un complexe oxo-peroxo, cercle chromatique et couleur complémentaire.
- **Partie 2 — Constante de formation de CrO₅ en milieu modérément acide (Q11–Q18)** : diagrammes de prédominance acide/base (pKa), écriture d'une équation bilan, loi de Beer-Lambert et spectrophotométrie, tableau d'avancement, constante d'équilibre en solution diluée, exploitation graphique (pente, ordonnée à l'origine, effet d'un réactif), loi de van't Hoff ($\Delta_r H^\circ$, $\Delta_r S^\circ$).
- **Partie 3 — Évolution des solutions acides de CrO₅ (Q19–Q22)** : bilan redox d'une décomposition, loi de vitesse d'ordre 1 apparent, prise en compte d'un pré-équilibre acido-basique (forme protonée CrO₅H⁺), temps de demi-réaction.

**Difficulté et gestion du temps** : 22 questions en 90 minutes, soit environ 4 minutes par question — il faut avancer sans s'arrêter. Questions rapides et sûres : Q1–Q3, Q6–Q7, Q9, Q11, Q13, Q19 (écriture de bilan). Questions calculatoires à ne pas manquer : Q4 (constante d'équilibre redox), Q17 (deux estimations de K°), Q18 (van't Hoff), Q22 (temps de demi-réaction). Les questions charnières, plus longues mais bien guidées par l'énoncé : Q12 (stœchiométrie de la formation), Q15–Q16 (lien entre ε* et l'avancement), Q20–Q21 (expression de $k_d$ et linéarisation).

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
> Pour deux atomes donnés, la longueur de liaison diminue en général quand l'ordre de liaison augmente. Les distances O=O (121 pm) et O–O (147 pm) servent ici de références.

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
> Relier la constante d'équilibre à la f.é.m. standard à 298 K (0,059 V ≈ RT ln 10 / F) et compter les électrons échangés.

#### Solution
Couple H₂O₂/H₂O ($E^\circ_1 = 1{,}77$ V) : réduction, $\mathrm{H_2O_2 + 2H^+ + 2e^- \to 2H_2O}$. Couple O₂/H₂O₂ ($E^\circ_2 = 0{,}69$ V) : oxydation, $\mathrm{H_2O_2 \to O_2 + 2H^+ + 2e^-}$. La dismutation échange $n = 2$ électrons :

$$E^\circ_{\text{pile}} = 1{,}77 - 0{,}69 = 1{,}08\ \mathrm{V}$$

$$\begin{aligned}
\log K &= \frac{nF E^\circ_{\text{pile}}}{RT\ln 10} \\
&\approx \frac{2\times 1{,}08}{0{,}059} \\
&\approx 36{,}6.
\end{aligned}$$

$$\boxed{K \approx 10^{36{,}6} \approx 4\times10^{36}}$$

Commentaire : $K \gg 1$ ($\Delta_r G^\circ = -nFE^\circ \approx -208$ kJ·mol⁻¹) — la dismutation est quasi totale thermodynamiquement ; les solutions de H₂O₂ ne sont que **métastables** (cinétiquement lentes sans catalyseur).

> [!PIEGE]
> Ne pas confondre constante d'équilibre (thermodynamique, énorme ici) et vitesse de réaction (lente en pratique) : c'est toute la question Q5.

### Q5
> [!INDICATION]
> Distinguer l'effet d'un facteur sur la vitesse de décomposition de son effet éventuel sur la constante d'équilibre. Quel rôle peuvent jouer les UV ?

#### Solution
La lumière UV peut rompre homolytiquement la liaison O–O et former des radicaux HO• qui amorcent une décomposition en chaîne. Une élévation de température accélère la réaction (loi d'Arrhenius) et peut aussi modifier la constante d'équilibre (loi de van't Hoff). Le **flacon opaque** limite l'amorçage par la lumière et la **basse température** ralentit la dismutation.

### Q6
> [!INDICATION]
> Repérer le gaz noble qui termine la troisième période. Combien d'électrons le chrome possède-t-il au-delà de ce cœur ?

#### Solution
Le chrome appartient à la quatrième période et au groupe 6. Au-delà du cœur de l'argon, il possède $24-18=6$ électrons, soit

$$\boxed{6\ \text{électrons de valence}}$$

Le nombre d'oxydation maximal correspond à la perte formelle de tous ces électrons.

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
$l_{\mathrm{O-O}} = 144$ pm ≈ 147 pm (H₂O₂) et > 121 pm (O₂) : les quatre O de la base forment bien **deux groupes peroxo O₂²⁻** (liaison simple). $l_{\mathrm{Cr=O}} = 164$ pm < $l_{\mathrm{Cr-O}} = 180$ pm : la liaison double est plus courte que la simple, comme attendu ; l'écart (16 pm, ≈ 9 %) est du même ordre que celui de O₂/H₂O₂ (26 pm, ≈ 18 %).

En divisant par deux les distances de l'annexe 4, on estime les rayons covalents de l'oxygène à 73,5 pm en liaison simple et 60,5 pm en liaison double. À rayon du chrome supposé inchangé en première approximation, on attend donc un raccourcissement de $73{,}5-60{,}5=13$ pm, proche des 16 pm mesurés.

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

Chaque oxygène porte **deux doublets non liants**. Les huit doublets liants et les huit doublets non liants rendent compte des 32 électrons de valence.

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
Pour un couple $\mathrm{AH/A^-}$, le rapport $[\mathrm{A^-}]/[\mathrm{AH}] = 10^{\mathrm{pH}-\mathrm{p}K_a}$ vaut 1 à la frontière de prédominance et augmente avec le pH.

L'annexe 2 donne pKa₁ = −0,8 (H₂CrO₄/HCrO₄⁻) et pKa₂ = 5,9 (HCrO₄⁻/CrO₄²⁻).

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

$$\boxed{\mathrm{HCrO_4^-} + 2\,\mathrm{H_2O_2} + \mathrm{H_3O^+} \rightleftharpoons \mathrm{CrO_5} + 4\,\mathrm{H_2O}}$$

(Cr 1 = 1 ; O : 4+4+1 = 9 = 5+4 ; H : 1+4+3 = 8 = 2×4 ; charge : −1+1 = 0.) Ce n'est **pas** une réaction d'oxydoréduction : Cr reste à +VI, les O peroxo (−I) de H₂O₂ se retrouvent dans les groupes peroxo de CrO₅ — substitution de ligands + transfert acido-basique. On utilise les activités à l'équilibre.

$$K^\circ = \frac{a(\mathrm{CrO_5})\,a(\mathrm{H_2O})^4}{a(\mathrm{HCrO_4^-})\,a(\mathrm{H_2O_2})^2\,a(\mathrm{H_3O^+})}$$

En solution diluée, l'eau est le solvant d'activité assimilée à 1 et $a_i \approx c_i/c^\circ$ avec $c^\circ = 1\ \mathrm{mol\cdot L^{-1}}$. La constante est sans dimension.

$$\boxed{K^\circ \approx \frac{[\mathrm{CrO_5}]\,(c^\circ)^3}{[\mathrm{HCrO_4^-}]\,[\mathrm{H_2O_2}]^2\,[\mathrm{H_3O^+}]}}$$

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
> Le pH est maintenu constant. Comment évolue le quotient de réaction si l'on ajoute du peroxyde d'hydrogène à volume fixé ?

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
> [!INDICATION]
> À 580 nm, seule la molécule CrO₅ absorbe. Comparer la loi de Beer-Lambert à la définition de $\varepsilon^*$. Que devient le taux de conversion pour un grand excès de peroxyde ?

> [!INDICATION]
> Exprimer $\varepsilon_\infty-\varepsilon^*$ à l'aide du bilan de matière en chrome. Quel rapport de concentrations obtient-on en divisant $\varepsilon^*$ par cette différence ?

#### Solution
$A = \varepsilon(\mathrm{CrO_5})\,\ell\,[\mathrm{CrO_5}]$, donc :

$$\varepsilon^* = \varepsilon(\mathrm{CrO_5})\,\frac{[\mathrm{CrO_5}]}{C_{\mathrm{Cr}}} = \varepsilon(\mathrm{CrO_5})\,\frac{x}{C_{\mathrm{Cr}}}$$

Quand $[\mathrm{H_2O_2}]_0 \to \infty$, $x \to C_{\mathrm{Cr}}$ (Q14) :

$$\boxed{\varepsilon_\infty = \varepsilon(\mathrm{CrO_5})}$$

Conservation du chrome : $C_{\mathrm{Cr}} = [\mathrm{CrO_5}] + [\mathrm{Cr}]_{\mathrm{eq}}$ avec $[\mathrm{Cr}]_{\mathrm{eq}} = [\mathrm{HCrO_4^-}]_{\mathrm{eq}}$ (espèce de Q11). Alors :

$$\varepsilon_\infty - \varepsilon^* = \varepsilon(\mathrm{CrO_5})\,\frac{C_{\mathrm{Cr}} - [\mathrm{CrO_5}]}{C_{\mathrm{Cr}}}$$

$$\varepsilon_\infty - \varepsilon^* = \varepsilon_\infty\,\frac{[\mathrm{Cr}]_{\mathrm{eq}}}{C_{\mathrm{Cr}}}$$

En divisant l'expression de $\varepsilon^*$ par cette différence, on obtient le rapport demandé.

$$\boxed{\frac{\varepsilon^*}{\varepsilon_\infty-\varepsilon^*}=\frac{[\mathrm{CrO_5}]}{[\mathrm{Cr}]_{\mathrm{eq}}}}$$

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
> Associer chaque droite de la figure 3 à sa concentration en ions H₃O⁺ et utiliser l'annexe 1 pour calculer les pH. Où se situe l'abscisse zéro par rapport au domaine des mesures ?

#### Solution
Avec Q15, $[\mathrm{CrO_5}]/[\mathrm{HCrO_4^-}] = \varepsilon^*/(\varepsilon_\infty-\varepsilon^*)$, donc :

$$\frac{\varepsilon^*}{\varepsilon_\infty-\varepsilon^*} = K^\circ\,\frac{[\mathrm{H_3O^+}]}{c^\circ}\left(\frac{[\mathrm{H_2O_2}]}{c^\circ}\right)^2$$

En prenant le logarithme décimal et en utilisant $\log([\mathrm{H_3O^+}]/c^\circ)=-\mathrm{pH}$, on obtient

$$\boxed{\log\frac{\varepsilon^*}{\varepsilon_\infty-\varepsilon^*} = 2\log\frac{[\mathrm{H_2O_2}]}{c^\circ} + \log K^\circ - \mathrm{pH}}$$

Pente 2 attendue (2 H₂O₂ par CrO₅) ; les pentes mesurées 2,06 et 2,09 confirment la **stœchiométrie**. Effet du pH : ordonnée à l'origine = $\log K^\circ - \mathrm{pH}$ ; à $[\mathrm{H_2O_2}]$ fixé, un pH plus élevé (moins de H₃O⁺, réactif) diminue $\varepsilon^*/(\varepsilon_\infty-\varepsilon^*)$ : moins de CrO₅ formé (Le Chatelier).

Pour une pente de 2, l'ordonnée à l'origine $b$ vérifie $\log K^\circ=b+\mathrm{pH}$. Les ordonnées à l'origine des droites ajustées de la figure 3 fournissent donc **deux estimations de K°**.

- Sur le **trait plein**, pour $[\mathrm{H_3O^+}]=0{,}02\ \mathrm{mol\cdot L^{-1}}$, le pH vaut environ 1,70 (annexe 1). On obtient $\log K^\circ\approx 5{,}74+1{,}70=7{,}44$, soit $K^\circ\approx 2{,}75\times10^7$.
- Sur la **droite en pointillés**, pour $[\mathrm{H_3O^+}]=0{,}01\ \mathrm{mol\cdot L^{-1}}$, le pH vaut 2,00. On obtient $\log K^\circ\approx 5{,}56+2{,}00=7{,}56$, soit $K^\circ\approx 3{,}63\times10^7$.

L'extrapolation jusqu'à l'abscisse nulle amplifie l'effet des écarts de pente. À l'abscisse $X=\log([\mathrm{H_2O_2}]/c^\circ)=-2{,}60$, dans la zone des mesures, les ordonnées des deux droites sont respectivement $y=2{,}06X+5{,}74=0{,}384$ et $y=2{,}09X+5{,}56=0{,}126$. Leur écart de 0,258 est proche de $\log 2\simeq 0{,}30$, l'écart attendu lorsqu'on double la concentration en H₃O⁺ avec un coefficient stœchiométrique de 1.

En utilisant la pente théorique sur cette zone, $\log K^\circ=y-2X+\mathrm{pH}$ donne respectivement 7,28 et 7,33, soit **$K^\circ \approx 1{,}9\times10^7$ et $2{,}1\times10^7$**, sans unité.

> [!METHODE]
> La pente renseigne sur la stœchiométrie. Si elle diffère un peu de la valeur théorique, calculer la constante au voisinage des points mesurés limite l'erreur d'extrapolation.

### Q18
> [!INDICATION]
> Rappeler la forme intégrée de la loi de van't Hoff : ln K° en fonction de 1/T, avec la pente et l'ordonnée à l'origine. Quelles grandeurs en déduit-on ?

> [!INDICATION]
> Comment le signe de la pente est-il relié à celui de l'enthalpie standard de réaction ?

#### Solution
Dans l'intervalle étudié, on suppose $\Delta_r H^\circ$ et $\Delta_r S^\circ$ indépendantes de la température. De $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = -RT\ln K^\circ$, on déduit

$$\ln K^\circ = -\frac{\Delta_r H^\circ}{R}\,\frac{1}{T}+\frac{\Delta_r S^\circ}{R}.$$

La pente vaut $a=-\Delta_r H^\circ/R$ et l'ordonnée à l'origine $b=\Delta_r S^\circ/R$. Comme $1/T$ s'exprime en K⁻¹ et que le logarithme est sans dimension, l'unité de la pente est le kelvin. On lit donc $a=7{,}6\times10^3\ \mathrm{K}$ malgré la coquille de l'énoncé.

$$\Delta_r H^\circ = -aR = -7{,}6\times10^{3}\times8{,}314 \approx -6{,}3\times10^{4}\ \mathrm{J\cdot mol^{-1}}$$

$$\Delta_r S^\circ = bR = -8{,}7\times8{,}314 \approx -72\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\boxed{\Delta_r H^\circ \approx -63\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{\Delta_r S^\circ \approx -72\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

$\Delta_r H^\circ < 0$ : la formation de CrO₅ est **exothermique**. Cohérence : à 298 K, $\ln K^\circ = 7{,}6\times10^{3}/298 - 8{,}7 \approx 16{,}8$, soit $\log K^\circ \approx 7{,}3$, en accord avec les estimations de Q17 dans la zone des mesures.

#### Compléments de cours — Partie 2 (équilibres en solution, spectrophotométrie, thermochimie)

**Diagramme de prédominance.** Les deux formes d'un couple sont en concentrations égales lorsque le pH vaut le pKa de ce couple. Pour l'acide chromique, au pH moyen $(\mathrm{p}K_{a1}+\mathrm{p}K_{a2})/2$, ce sont les deux formes extrêmes H₂CrO₄ et CrO₄²⁻ qui sont en concentrations égales, car $[\mathrm{CrO_4^{2-}}]/[\mathrm{H_2CrO_4}]=10^{2\mathrm{pH}-\mathrm{p}K_{a1}-\mathrm{p}K_{a2}}$.

**Beer-Lambert et avancement.** Si une seule espèce absorbe à la longueur d'onde de travail, $A$ est proportionnelle à sa concentration ; l'absorptivité molaire apparente $\varepsilon^* = A/(\ell C_{\text{tot}})$ varie entre 0 (pas de produit) et $\varepsilon_\infty = \varepsilon(\text{produit})$ (conversion totale). La différence $\varepsilon_\infty - \varepsilon^*$ mesure la concentration résiduelle du réactif (Q15), et la stœchiométrie relie la consommation des autres réactifs à la formation du produit (Q16).

**Constante d'équilibre et effet du pH.** $K^\circ$ s'exprime avec les activités ; en solution aqueuse diluée, $a(\mathrm{H_2O}) = 1$ et $a_i \approx c_i/c^\circ$. Si H₃O⁺ est réactif, $\log K^\circ - \mathrm{pH}$ fixe l'ordonnée à l'origine des droites de la figure 3 : milieu plus acide → plus de produit (Le Chatelier).

**Van't Hoff.** $\dfrac{d\ln K^\circ}{d(1/T)} = -\dfrac{\Delta_r H^\circ}{R}$ : pente négative → $\Delta_r H^\circ > 0$ (endothermique), pente positive → exothermique. L'ordonnée à l'origine (1/T → 0) vaut $\Delta_r S^\circ/R$. Toujours recouper $\ln K^\circ(298\ \mathrm{K})$ avec une valeur déterminée par ailleurs (ici Q17).

## Partie 3 — Évolution des solutions acides aqueuses de CrO₅

Dernière partie, plus courte : bilan de la décomposition redox de CrO₅, puis étude cinétique avec un pré-équilibre acido-basique sur CrO₅/CrO₅H⁺. **Rappels de cours** : loi de vitesse d'ordre 1, $t_{1/2} = \ln 2/k$ ; dégénérescence de l'ordre (réactifs en grand excès, $k_d$) ; pré-équilibre rapide (Ka) et répartition des formes acide/base ; linéarisation d'une loi de vitesse pour extraire les constantes.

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
> Sommer les deux vitesses partielles et identifier le coefficient de $[\mathrm{CrO_5}]_{\mathrm{tot}}$ dans la loi de vitesse.

#### Solution
$K_a = \dfrac{[\mathrm{H_3O^+}][\mathrm{CrO_5}]}{[\mathrm{CrO_5H^+}]}$ et $[\mathrm{CrO_5}]_{\mathrm{tot}} = [\mathrm{CrO_5}] + [\mathrm{CrO_5H^+}]$ donnent :

$$[\mathrm{CrO_5}] = [\mathrm{CrO_5}]_{\mathrm{tot}}\,\frac{K_a}{K_a + [\mathrm{H_3O^+}]}$$

$$[\mathrm{CrO_5H^+}] = [\mathrm{CrO_5}]_{\mathrm{tot}}\,\frac{[\mathrm{H_3O^+}]}{K_a + [\mathrm{H_3O^+}]}$$

La vitesse globale est la somme des deux contributions.

$$\begin{aligned}
r &= -\frac{d[\mathrm{CrO_5}]_{\mathrm{tot}}}{dt} \\
&= k_1[\mathrm{CrO_5}][\mathrm{H_3O^+}] + k_2[\mathrm{CrO_5H^+}][\mathrm{H_3O^+}] \\
&= k_d[\mathrm{CrO_5}]_{\mathrm{tot}}.
\end{aligned}$$

En substituant les deux concentrations, on obtient

$$\boxed{k_d = [\mathrm{H_3O^+}]\,\frac{k_1 K_a + k_2[\mathrm{H_3O^+}]}{K_a + [\mathrm{H_3O^+}]}}$$

### Q21
> [!INDICATION]
> Ka étant connue, quelles mesures faut-il faire (dégénérescence de l'ordre) ? Comment vérifier que la loi de Q20 est suivie ?

> [!INDICATION]
> Quelle combinaison de $k_d$, $K_a$ et $[\mathrm{H_3O^+}]$ est une fonction affine de $[\mathrm{H_3O^+}]$ ?

#### Solution
À température fixée, on mesure $k_d$ pour plusieurs $[\mathrm{H_3O^+}]$ (H₃O⁺ et H₂O₂ en grand excès, CrO₅ en défaut). La loi est suivie si les points vérifient la forme de Q20. Linéarisation :

$$k_d\,\frac{K_a + [\mathrm{H_3O^+}]}{[\mathrm{H_3O^+}]} = k_1K_a + k_2[\mathrm{H_3O^+}]$$

Le tracé de $\dfrac{k_d(K_a+[\mathrm{H_3O^+}])}{[\mathrm{H_3O^+}]}$ en fonction de $[\mathrm{H_3O^+}]$ est une droite : **pente = $k_2$**, **ordonnée à l'origine = $k_1K_a$**, d'où $k_1$ (Ka connue).

> [!METHODE]
> Pour extraire deux constantes d'une loi de vitesse, chercher la combinaison des données qui se comporte linéairement en la concentration variable ; pente et ordonnée à l'origine donnent alors les constantes.

### Q22
> [!INDICATION]
> Calculer $k_d$ à pH = 2 avec les valeurs numériques données (Ka = 8, k₁ = 0,13, k₂ = 1,1). Quelle forme de CrO₅ domine à ce pH ?

> [!INDICATION]
> Ordre 1 apparent : relier le temps de demi-réaction à $k_d$ (annexe 1 : ln 2 ≈ 0,7).

#### Solution
Pour le calcul à 20 °C, on suppose que $K_a$ conserve la valeur 8 donnée à 298 K par l'annexe 2. À pH = 2, $[\mathrm{H_3O^+}] = 10^{-2}$ mol·L⁻¹. En appliquant Q20, on obtient

$$k_d = 10^{-2}\times\frac{0{,}13\times8 + 1{,}1\times10^{-2}}{8+10^{-2}} = 10^{-2}\times\frac{1{,}051}{8{,}01} \approx 1{,}31\times10^{-3}\ \mathrm{s^{-1}}$$

$$\boxed{t_{1/2} = \frac{\ln2}{k_d} \approx \frac{0{,}7}{1{,}31\times10^{-3}} \approx 5{,}3\times10^{2}\ \mathrm{s} \approx 8\ \mathrm{min}\ 50\ \mathrm{s}}$$

À pH 2, $[\mathrm{H_3O^+}] \ll K_a = 8$ (pKa ≈ −0,9) : la forme déprotonée CrO₅ domine et $k_d \approx k_1[\mathrm{H_3O^+}]$.

#### Compléments de cours — Partie 3 (cinétique avec pré-équilibre acido-basique)

**Loi d'ordre 1.** $r = k[\text{A}]$ → $[\text{A}](t) = [\text{A}]_0\,e^{-kt}$ et $t_{1/2} = \ln2/k$, indépendant de la concentration initiale.

**Dégénérescence de l'ordre.** Les concentrations des espèces en grand excès restent quasi constantes. Dans une loi de vitesse de la forme $r=k[\mathrm{A}]^p[\mathrm{B}]^q$ avec B en grand excès, on obtient $r\simeq k_d[\mathrm{A}]^p$ avec $k_d=k[\mathrm{B}]_0^q$. L'ordre apparent est l'ordre partiel $p$ du réactif en défaut. Ici, l'énoncé donne un ordre apparent de 1.

**Pré-équilibre acido-basique rapide.** La vitesse de disparition dépend des fractions de la forme déprotonée et de la forme protonée. En posant $h=[\mathrm{H_3O^+}]$, on retrouve la moyenne pondérée de Q20.

$$\frac{k_d}{h}=k_1\frac{K_a}{K_a+h}+k_2\frac{h}{K_a+h}.$$

Quand $h\gg K_a$, la forme protonée domine et $k_d\approx k_2h$. Quand $h\ll K_a$, la forme déprotonée domine et $k_d\approx k_1h$ dans la limite des faibles valeurs de $h$. C'est le cas à pH 2 en Q22.

## Bilan

**Méthodes à retenir** :

- **Lewis et NO** : attribuer les doublets selon l'électronégativité ; comparer les longueurs de liaison à des références (ordre de liaison) ; couleur perçue = complémentaire de la couleur absorbée (Q1–Q2, Q8–Q10).
- **Redox et thermodynamique** : $E^\circ_{\text{pile}} = E^\circ_{\text{ox}} - E^\circ_{\text{red}}$, $\log K = nE^\circ/0{,}059$ à 298 K (Q4 : K ≈ 4×10³⁶ pour la dismutation de H₂O₂) ; la lumière peut amorcer la dismutation et la température influe sur la vitesse et, en général, sur K (Q5).
- **Équilibres en solution** : diagramme de prédominance (Q11) ; Beer-Lambert et lien absorbance-avancement, $\varepsilon^*$, $\varepsilon_\infty$ (Q13–Q16) ; droite expérimentale : pente = stœchiométrie, ordonnée à l'origine = log K° − pH (Q17, K° sans dimension estimé à 2,75×10⁷ et 3,63×10⁷ par extrapolation, voisin de 2×10⁷ dans la zone des mesures) ; van't Hoff : pente → ΔrH° ≈ −63 kJ·mol⁻¹ (exothermique), ordonnée → ΔrS° ≈ −72 J·K⁻¹·mol⁻¹ (Q18).
- **Cinétique** : bilan redox d'une décomposition (Q19) ; loi d'ordre 1 avec pré-équilibre acido-basique, $k_d = [\mathrm{H_3O^+}]\frac{k_1K_a+k_2[\mathrm{H_3O^+}]}{K_a+[\mathrm{H_3O^+}]}$ (Q20) ; linéarisation pour extraire k₁ et k₂ (Q21) ; $t_{1/2} = \ln2/k_d$ ≈ 5,3×10² s à pH 2 (Q22).

**Pré-requis à revoir** : règles des NO et formules de Lewis, potentiels standard et constante d'équilibre redox, diagrammes de prédominance acide/base, Beer-Lambert, tableaux d'avancement, loi de van't Hoff, lois de vitesse d'ordre 1 et dégénérescence de l'ordre, pré-équilibres acido-basiques rapides.

**Questions classiques transposables à d'autres sujets** : Q4 (K d'une dismutation), Q8 (lecture de cotes, ordre de liaison), Q15–Q17 (spectrophotométrie + droite de régression, pente/ordonnée), Q18 (van't Hoff), Q20–Q22 (cinétique avec forme protonée, linéarisation, t₁/₂).
