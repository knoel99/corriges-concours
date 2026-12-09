# CCINP PC — Chimie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2024 (épreuve PC3C, durée 4 h, **calculatrices interdites**). Le sujet comporte **deux problèmes indépendants** et **50 questions**, avec des données en fin de chaque problème. Durée conseillée : environ 2 h par problème.

**Découpage et notions mobilisées** :

- **Problème 1 — Le zirconium et la zircone (Q1–Q25)** : atomistique (règles de Klechkowski/Pauli/Hund, configurations, place de Hf) ; cristallographie du CFC et sites interstitiels (hydrure ZrH_x, capacité volumique de stockage de H₂) ; théorie des OM appliquée à l'adsorption de H₂ sur Zr (donation/rétrodonation) ; chimie organométallique (métallocène, polymérisation par coordination, β-élimination) ; thermodynamique chimique (variance, loi de Hess, Δ_rG°, K°, loi de van't Hoff, principe de Le Chatelier, rendement à l'équilibre) ; génie chimique (diagramme binaire liquide-vapeur, distillation fractionnée, bilans de matière, taux de reflux) ;
- **Problème 2 — Synthèse des salicylihalamides A et B (Q26–Q50)** : chimie organique de synthèse : groupes fonctionnels, stéréochimie (règles CIP), couplage de Stille (cycle catalytique Pd, addition oxydante/transmétallation/élimination réductrice), allylboration, protections/déprotections (TBS, acétonide, tosylate, PMB, TIPS), ozonolyse, organomagnésiens (acétylure), spectroscopies IR et RMN ¹H, mécanismes réactionnels, cinétique radicalaire (AEQS, loi de vitesse), macrolactonisation.

**Difficulté et gestion du temps** : 4 h pour 50 questions (~ 5 min/question en moyenne) ; les questions de cours ou de calcul direct (Q1–Q3, Q6–Q8, Q16–Q18, Q25, Q41–Q42, Q44–Q45) rapportent vite des points et ne doivent pas être manquées. Les questions de mécanisme (Q12, Q36, Q43, Q45, Q48) demandent de la rigueur mais sont guidées par l'énoncé. **Questions abordables à ne pas laisser passer** : Q1–Q3, Q6–Q8, Q16–Q18, Q19–Q21 (Le Chatelier/van't Hoff), Q24–Q25, Q28–Q31, Q37, Q41–Q42, Q44, Q46.

**Limite de la source** : extraction texte sans OCR ; les figures (1 à 15 et schémas réactionnels) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte ou des données numériques est indiquée ; les limites sont signalées dans la revue. Aucune valeur non déductible n'est inventée.

**Conseils de rédaction pour l'épreuve** : le sujet demande clarté, précision et concision ; annoncer les lois utilisées (Hess, van't Hoff, Le Chatelier, AEQS), poser les bilans (tableau d'avancement, bilans de matière) avant tout calcul, et encadrer les résultats numériques avec unité et nombre de chiffres significatifs cohérent avec les données (ici deux chiffres significatifs dominent).

## Problème 1 — Le zirconium et la zircone

## Partie I — Le zirconium métallique

Cette partie enchaîne atomistique (Q1–Q3), cristallographie de l'hydrure (Q4–Q8), interaction Zr–H₂ par les OM (Q9–Q11) et chimie du métallocène (Q12–Q14). **Rappel de cours** : règle de Klechkowski (remplissage par $(n+\ell)$ croissant, puis $n$ croissant), principe de Pauli (2 e⁻ max par OA, spins antiparallèles), règle de Hund (spins parallèles d'abord sur les OA dégénérées) ; dans une maille CFC (paramètre $a$), les atomes sont en contact sur la diagonale de face : $a\sqrt2 = 4r$, il y a 4 motifs par maille, 4 sites octaédriques et 8 sites tétraédriques.

### Q1
> [!INDICATION]
> Quelles sont les trois règles qui gouvernent le remplissage des orbitales atomiques d'un atome dans son état fondamental ? Les nommer explicitement.

#### Solution
Les trois règles de construction de la configuration électronique d'un atome dans son état fondamental :

- **règle de Klechkowski** : les OA se remplissent par énergie croissante ; à $(n+\ell)$ égal, l'orbitale de $n$ le plus petit est remplie en premier ;
- **principe d'exclusion de Pauli** : une OA ne peut contenir au plus deux électrons, de spins antiparallèles ($m_s = \pm 1/2$) ;
- **règle de Hund** : lorsque des OA sont dégénérées, on les occupe d'abord chacune par un électron, avec des spins parallèles, avant d'apparier les électrons.

### Q2
> [!INDICATION]
> Z(Zr) = 40 : écrire la configuration complète, puis la condensée. Quels électrons de valence le zirconium peut-il perdre au maximum ?

#### Solution
Configuration du zirconium ($Z = 40$) :

$$\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^{10}\,4s^2\,4p^6\,4d^2\,5s^2} \quad\text{soit}\quad \boxed{[\mathrm{Kr}]\,4d^2\,5s^2}$$

Les nombres d'oxydation extrêmes sont **0** (métal) et **+IV** (perte des 4 électrons de valence $4d^2 5s^2$, donnant $\mathrm{Zr^{4+}}$, par exemple dans $\mathrm{ZrO_2}$).

> [!METHODE]
> Pour les NO extrêmes d'un métal de transition : 0 (élément) et +(nombre d'électrons de valence ns + (n−1)d), ici 2 + 2 = +IV.

### Q3
> [!INDICATION]
> Hf est dans la même colonne que Zr, une période plus bas. Quelles sous-couches se remplissent entre la période 5 et la période 6 ?

#### Solution
Hf est dans la colonne 4 (Ti, Zr, Hf), période 6. Entre les périodes 5 et 6, après le xénon ($Z = 54$), se remplit la sous-couche $4f$ (14 électrons, lanthanides) :

$$Z(\mathrm{Hf}) = 54 + 14 + 2 = \boxed{72}$$

Configuration : $[\mathrm{Xe}]\,4f^{14}\,5d^2\,6s^2$.

### Q4
> [!INDICATION]
> Comparer les nombres d'oxydation de H dans H₂ et dans l'hydrure ZrH_x ; que dire de Zr ?

#### Solution
Formation de $\mathrm{ZrH_x}$ : réaction **d'oxydoréduction** (et d'addition) — Zr est oxydé (0 → +x), $\mathrm{H_2}$ est réduit (0 → −I, hydrure $\mathrm{H^-}$) :

$$\mathrm{Zr \rightarrow Zr^{x+} + x\,e^-}$$

$$\mathrm{H_2 + 2\,e^- \rightarrow 2\,H^-}$$

### Q5
> [!INDICATION]
> Dans une maille CFC, où sont les sites octaédriques ? Combien y en a-t-il par maille ? Et les sites tétraédriques ?

#### Solution
Maille CFC : Zr aux 8 sommets et aux centres des 6 faces (4 Zr/maille).

- **sites O** : centre de la maille + milieux des 12 arêtes → $1 + 12/4 = 4$ sites O/maille (chacun entouré de 6 Zr) ;
- **sites T** : les 8 positions $(\pm a/4, \pm a/4, \pm a/4)$ → 8 sites T/maille (chacun entouré de 4 Zr).

```
Face de la maille CFC (carré d'arête a) :

    ●─────────────●
    │╲           ╱│
    │  ╲   T    ╱ │    ●  = atome de Zr (sommets, centres de faces)
    │ O───●────│ │    O  = site octaédrique (centre de la maille,
    │  ╱   T  ╲ │    │      milieux des arêtes)  → 4 sites O / maille
    │╱           ╲│    T  = sites tétraédriques (±a/4, ±a/4, ±a/4)
    ●─────────────●        dans le volume      → 8 sites T / maille
```

### Q6
> [!INDICATION]
> Contact CFC le long de la diagonale de face : a√2 = 4 r(Zr). Pour un site O au centre, la distance au Zr le plus proche vaut a/2 ; pour un site T en (a/4,a/4,a/4), elle vaut a√3/4.

#### Solution
Avec $a = 2\sqrt2\,r(\mathrm{Zr})$ :

- site O : $r_O = \dfrac{a}{2} - r(\mathrm{Zr})$, d'où $\boxed{\dfrac{r_O}{r(\mathrm{Zr})} = \sqrt2 - 1 \approx 0{,}41}$ ;
- site T : $r_T = \dfrac{a\sqrt3}{4} - r(\mathrm{Zr})$, d'où $\boxed{\dfrac{r_T}{r(\mathrm{Zr})} = \dfrac{\sqrt3-\sqrt2}{\sqrt2} = \sqrt{\dfrac32} - 1 \approx 0{,}22}$.

> [!PIEGE]
> Ne pas confondre : le site O (rayon relatif 0,41) est plus gros que le site T (0,22) — c'est l'inverse en apparence sur certains schémas, mais la géométrie du CFC tranche.

### Q7
> [!INDICATION]
> H occupe tous les sites tétraédriques : rapporter le nombre de sites T au nombre de Zr par maille.

#### Solution
8 sites T pour 4 Zr par maille :

$$x = \frac{8}{4} = 2 \quad\Rightarrow\quad \boxed{\mathrm{ZrH_2}}$$

### Q8
> [!INDICATION]
> Cva = m(H)/V avec m(H) = masse des 8 H de la maille = 8 M(H)/N_A et V = a³ = (2√2 r(Zr))³.

> [!INDICATION]
> Vérifier l'homogénéité du résultat : une masse divisée par un volume (kg/m³). Combien d'atomes H par maille (Q7) et quelle est la maille CFC (arête a = 2√2 r) ?

#### Solution
$$V = \left(2\sqrt2\,r(\mathrm{Zr})\right)^3 = 16\sqrt2\;r(\mathrm{Zr})^3$$

$$\boxed{C_{va}(\mathrm{Zr}) = \frac{8\,M(\mathrm{H})}{N_A \times 16\sqrt2\;r(\mathrm{Zr})^3} = \frac{M(\mathrm{H})}{2\sqrt2\;N_A\;r(\mathrm{Zr})^3}}$$

**I.3 — Étude de la liaison zirconium – dihydrogène**

**Rappel de cours (théorie des OM)** : deux OA (ou OM) n'interagissent efficacement que si (1) leur recouvrement est non nul (même symétrie par rapport aux éléments de symétrie communs) et (2) leurs énergies sont voisines. La combinaison de deux OA donne une OM liante (énergie abaissée) et une OM antiliante (énergie élevée, notée *). Pour H₂ : $\sigma_g(1s) = 1s_A + 1s_B$ (liante) et $\sigma_u^*(1s) = 1s_A - 1s_B$ (antiliaiante, plan nodal).

### Q9
> [!INDICATION]
> Diagramme LCAO de H₂ sur les deux OA 1s : deux niveaux seulement. Lequel est liant, lequel antiliant ? Quelle symétrie par rapport à l'axe H–H ?

#### Solution
- **$\sigma_g(1s) = 1s_A + 1s_B$** : OM **liante**, $-18$ eV, occupée par 2 e⁻, symétrie $\sigma$ (recouvrement constructif) ;
- **$\sigma_u^*(1s) = 1s_A - 1s_B$** : OM **antiliaiante**, $+4{,}2$ eV, vide, symétrie $\sigma^*$ (recouvrement destructif, plan nodal entre les noyaux).

Pas d'OM non liante ; la liaison H–H vient des 2 e⁻ dans $\sigma_g$. Représentation :

```
E (eV)
 +4,2 ─── σu*(1s) = 1sA − 1sB   (antiliaiante, vide, plan nodal au centre)
        ...
 −8,3 ─── OA d du Zr (5 niveaux dégénérés)
        ...
 −18   ─── σg(1s) = 1sA + 1sB    (liante, 2 e⁻, densité entre les noyaux)
```

### Q10
> [!INDICATION]
> Rappeler les deux conditions d'interaction. H₂ approche selon Oz, axe H–H selon Oy : quelles OA d ont la bonne symétrie par rapport à Oz et aux plans de symétrie ?

#### Solution
Conditions : **recouvrement non nul** (même symétrie) et **énergies voisines**. Avec l'approche selon $Oz$ et l'axe H–H selon $Oy$ (les OA d à $-8{,}3$ eV) :

- $\sigma_g$ ($m=0$ par rapport à $Oz$) interagit avec **$d_{z^2}$** ;
- $\sigma_u^*$ (antisymétrique par rapport au plan $Oxz$, $m=\pm1$) interagit avec **$d_{yz}$** ;
- $d_{xz}$, $d_{xy}$, $d_{x^2-y^2}$ : recouvrement nul.

### Q11
> [!INDICATION]
> Deux transferts : σg pleine vers une OA d vide (donation) ; OA d pleine vers σu* vide (rétrodonation). Que devient la liaison H–H si σu* est peuplée ?

#### Solution
**Donation $\mathrm{H_2 \rightarrow Zr}$** : $\sigma_g$ pleine ($-18$ eV) + $d_{z^2}$ vide ($-8{,}3$ eV) → la combinaison liante est peuplée : transfert de charge de H₂ vers Zr, formation des liaisons Zr–H (σ).

**Rétrodonation $\mathrm{Zr \rightarrow H_2}$** : $d_{yz}$ pleine ($-8{,}3$ eV) + $\sigma_u^*$ vide ($+4{,}2$ eV) → peuplement partiel de l'OM antiliante de H₂.

**Conséquence** : la rétrodonation peuple $\sigma_u^*$, l'ordre de liaison H–H diminue : **la liaison H–H est affaiblie, voire rompue** quand H₂ se lie au zirconium (adsorption dissociative), d'où la formation de l'hydrure $\mathrm{ZrH_2}$.

> [!METHODE]
> Modèle de Dewar–Chatt–Duncanson : donation du ligand (σ pleine → métal vide) + rétrodonation (métal plein → ligand * vide) ; peupler une OM * affaiblit la liaison interne du ligand.

### Q12
> [!INDICATION]
> Combien de formes mésomères pour C₅H₅⁻ ? Combien d'électrons π ? Quelle règle célèbre s'applique ?

#### Solution
L'anion $\mathrm{Cp^-}$ admet **5 formes mésomères** (charge − sur chaque carbone du cycle, doubles liaisons déplacées). Chaque C est $sp^2$ ; le cycle compte **6 électrons π délocalisés** : système **aromatique** (règle de Hückel, $4n+2 = 6$, $n=1$) → grande stabilité de l'anion, d'où son rôle de ligand (métallocènes).

### Q13
> [!INDICATION]
> L'étape iii est une insertion migratoire du propène dans la liaison Zr–C. Quelles sont les deux orientations possibles d'insertion du propène CH₂=CH–CH₃ ?

#### Solution
Deux complexes régioisomères à l'issue de l'étape iii(3) :

```
Cp2Zr–CH2–CH(CH3)–R        Cp2Zr–CH(CH3)–CH2–R
  (insertion 1,2)            (insertion 2,1)
```

(insertion 1,2 : liaison Zr–C primaire ; insertion 2,1 : liaison Zr–C secondaire).

### Q14
> [!INDICATION]
> β-élimination 1,2 non réductrice : un H en β du Zr part, il se forme Cα=Cβ et Zr–H. Quelle extrémité de chaîne obtient-on ?

#### Solution
Depuis $\mathrm{Cp_2Zr-CH_2-CH(CH_3)-R_{polym}}$ (insertion 1,2), la β-élimination arrache le H du carbone en β et forme la double liaison Cα=Cβ avec départ de $\mathrm{Zr-H}$ (NO du Zr inchangé) :

$$\boxed{\mathrm{CH_2=C(CH_3)-[CH_2-CH(CH_3)]_n-R}}$$

```
H2C=C(CH3)–[CH2–CH(CH3)]n–R   (bout vinylidène, double liaison terminale)
```

## Partie II — Le dioxyde de zirconium, co-catalyseur dans la synthèse du méthanol

Cette partie enchaîne la thermodynamique de la réaction (1) (Q15–Q22) et le procédé de rectification (Q23–Q25). **Rappel de cours** : variance $v = C + 2 - \varphi - r - s$ ; loi de Hess ; $\Delta_rG^\circ = \Delta_rH^\circ - T\Delta_rS^\circ$ et $K^\circ = e^{-\Delta_rG^\circ/RT}$ ; loi de van't Hoff $\dfrac{d\ln K^\circ}{dT} = \dfrac{\Delta_rH^\circ}{RT^2}$ ; principe de Le Chatelier (une augmentation de P à T constante déplace l'équilibre dans le sens qui diminue le nombre de moles de gaz ; une augmentation de T à P constante déplace l'équilibre dans le sens endothermique) ; diagramme binaire isobare liquide-vapeur d'un mélange idéal sans azéotrope : courbe d'ébullition (liquidus) et courbe de rosée, le composé le plus volatil s'enrichit dans la vapeur.

### Q15
> [!INDICATION]
> Compter les constituants C, les réactions indépendantes r, les phases φ. La variance est v = C + 2 − φ − r. Que rajoute un rapport initial stœchiométrique 1/3 ?

#### Solution
$C = 4$ ($\mathrm{CO_2}$, $\mathrm{H_2}$, $\mathrm{CH_3OH}$, $\mathrm{H_2O}$), $r = 1$, $\varphi = 1$ (gaz) :

$$v = 4 + 2 - 1 - 1 = \boxed{4}$$

Avec un rapport initial stœchiométrique 1/3, le mélange reste stœchiométrique : une relation spéciale $s = 1$ s'ajoute, d'où $v = \boxed{3}$ (et $v = 2$, resp. $v = 1$, à $T$ et $P$ imposées).

### Q16
> [!INDICATION]
> Loi de Hess avec les ΔfH° et les Sm° du tableau. Attention aux signes et au coefficient 3 de H₂.

> [!INDICATION]
> ΔrH° = Σν ΔfH°(produits) − Σν ΔfH°(réactifs) ; ΔrS° = Σν Sm°(produits) − Σν Sm°(réactifs). Le signe de ΔrS° se prévoit aussi par Δν_gaz.

#### Solution
$$\boxed{\Delta_r H^\circ(1) = (-200) + (-240) - (-400) - 0 = -40\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{\Delta_r S^\circ(1) = 240 + 190 - 220 - 3\times130 = -180\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

Signes : réaction **exothermique** ($\Delta_rH^\circ < 0$) ; $\Delta_rS^\circ < 0$ car le nombre de moles de gaz diminue ($\Delta\nu_{gaz} = 2 - 4 = -2$), le désordre diminue.

### Q17
> [!INDICATION]
> ΔrG° = ΔrH° − T ΔrS° à 300 K ; conclure sur le signe, puis calculer K° = exp(−ΔrG°/RT).

#### Solution
$$\Delta_r G^\circ(1) = -40\,000 - 300\times(-180) = \boxed{+14\ \mathrm{kJ\cdot mol^{-1}} > 0}$$

$$K^\circ(1) = \exp\!\left(-\frac{14\,000}{8{,}3\times300}\right) \approx \boxed{3{,}6\times10^{-3} \ll 1}$$

À 300 K en conditions standard, la réaction (1) n'est **pas spontanée dans le sens direct** ; l'équilibre est très déplacé vers les réactifs (d'où catalyseur et conditions opératoires industrielles adaptées).

### Q18
> [!INDICATION]
> Rendement α = ξ/n0. Faire le tableau d'avancement, exprimer les fractions molaires x_i en fonction de α (n_tot = 2n0(2−α)), puis K° = ∏(p_i/P°)^ν_i avec p_i = x_i P et Δν_gaz = −2.

> [!INDICATION]
> Tableau d'avancement : n_CO2 = n0−ξ, n_H2 = 3(n0−ξ), n_CH3OH = n_H2O = ξ. K° s'exprime avec les pressions partielles p_i = x_i P ; ne pas oublier la puissance (P°/P)².

#### Solution
$\alpha = \xi/n_0$ (au plus 1). À l'équilibre : $x_{\mathrm{CH_3OH}} = x_{\mathrm{H_2O}} = \dfrac{\alpha}{2(2-\alpha)}$, $x_{\mathrm{CO_2}} = \dfrac{1-\alpha}{2(2-\alpha)}$, $x_{\mathrm{H_2}} = \dfrac{3(1-\alpha)}{2(2-\alpha)}$ :

$$\boxed{K^\circ(1) = \frac{4\,\alpha^2(2-\alpha)^2}{27\,(1-\alpha)^4}\left(\frac{P^\circ}{P}\right)^{\!2}}$$

> [!PIEGE]
> Ne pas oublier le facteur $(P^\circ/P)^2$ (Δν_gaz = −2) ni le 27 = 3³ qui vient des trois H₂ stœchiométriques.

### Q19
> [!INDICATION]
> À T fixée, K° est fixée : exprimer f(α) en fonction de P. Que dit Le Chatelier (Δν_gaz = −2 < 0) ?

#### Solution
À $T$ fixée, $f(\alpha) = K^\circ(P/P^\circ)^2$ avec $f$ croissante : si $P$ augmente, **α augmente**. Le Chatelier dit la même chose : $\Delta\nu_{gaz} = -2 < 0$, une compression isotherme déplace l'équilibre dans le sens direct (moins de moles de gaz) → $\alpha$ augmente. (Figure 3 : à T donnée, plus P est grande, plus la courbe est haute.)

### Q20
> [!INDICATION]
> Loi de van't Hoff : d lnK°/dT = ΔrH°/RT². Signe de ΔrH°(1) ? Conséquence sur α à P fixée ?

#### Solution
$\Delta_rH^\circ(1) < 0$ (exothermique), donc $K^\circ$ **diminue** quand $T$ augmente (van't Hoff). À $P$ fixée, $f(\alpha) = K^\circ(P/P^\circ)^2$ diminue, donc **α diminue** : une élévation isobare de température déplace l'équilibre dans le sens endothermique (sens indirect). (Figure 3 : à P donnée, α décroît avec T.)

### Q21
> [!INDICATION]
> Figure 4 = mesure après 1 h (pas l'équilibre). Deux régimes : cinétique (Arrhenius) à basse T, thermodynamique (K° faible, exothermique) à haute T.

#### Solution
La figure 4 (30 bar, 1 h) montre α croissant avec $T$ jusqu'à un **maximum** vers 473–493 K (~ 200–220 °C), puis décroissant :

- basse $T$ : $K^\circ$ grande (exothermique) mais cinétique lente → en 1 h, pas d'équilibre, α limité par la **cinétique**, il croît avec $T$ (Arrhenius) ;
- haute $T$ : équilibre atteint mais $K^\circ$ faible → α limité par la **thermodynamique**, il décroît avec $T$.

Le maximum est le **compromis cinétique/thermodynamique** (température optimale).

### Q22
> [!INDICATION]
> X_CO2 = (ξ(1)+ξ(2))/n0. Sur la figure 5, S_CO croît avec T : que dit van't Hoff sur la réaction (2) ?

#### Solution
$$X_{\mathrm{CO_2}} = \frac{n_0 - n_{\mathrm{CO_2}}}{n_0} = \frac{\xi(1) + \xi(2)}{n_0}$$

Figure 5 : $X_{\mathrm{CO_2}}$ augmente avec $T$, $S_{\mathrm{CO}}$ augmente et $S_{\mathrm{CH_3OH}}$ diminue : la réaction (2) est de plus en plus favorisée quand $T$ croît. Par van't Hoff, une réaction favorisée par $T\uparrow$ est **endothermique** :

$$\boxed{\Delta_r H^\circ(2) > 0 \text{ : la réaction (2) est endothermique}}$$

(Remarque : $\Delta\nu_{gaz}(2) = 0$, la pression est sans effet sur (2).)

**II.2 — Rectification continue**

**Rappel de cours** : pour un mélange binaire idéal sans azéotrope, le diagramme isobare T = f(x) comporte une courbe d'ébullition (liquidus) et une courbe de rosée ; entre les deux, L + V ; la vapeur est enrichie en composé le plus volatil. Bilan de matière en régime permanent sur la colonne : E = D + R ; au condenseur : C = D + X ; taux de reflux $\tau = X/D$.

### Q23
> [!INDICATION]
> Quel composé est le plus volatil (T_éb) ? Tracer les deux courbes, nommer les domaines et préciser où est le plus riche en méthanol.

#### Solution
Méthanol plus volatil (65 °C < 100 °C). Allure du diagramme (x = fraction molaire en méthanol) :

```
T (°C)
100 ┤●                                    ●── courbe de rosée (V)
    │  ╲                                ╱
    │    ╲   domaine L + V            ╱
 65 ┤      ●────────────────────────●── courbe d'ébullition (L)
    │     liquide seul                vapeur seule
    └──────────────────────────────────────→ x_M
    0                                        1
```

- sous la courbe d'ébullition : liquide seul ; au-dessus de la courbe de rosée : vapeur seule ; entre les deux : L + V ;
- dans le domaine L + V, la vapeur est plus riche en méthanol que le liquide ($x_M^V > x_M^L$).

### Q24
> [!INDICATION]
> À chaque étage, la vapeur s'enrichit en composé le plus volatil. Si on mène la distillation jusqu'au bout, que vaut le distillat ? le résidu ?

#### Solution
La rectification répète les équilibres L/V : la vapeur montante s'enrichit en **méthanol** à chaque étage, le liquide descendant s'appauvrit. Menée jusqu'au terme :

- **distillat = méthanol quasi pur** (composé 1) ;
- **résidu = eau quasi pure** (composé 2).

(Procédé industriel : distillat à 95 % massique en méthanol, résidu à 99 % en eau.)

### Q25
> [!INDICATION]
> Le mélange équimolaire a une fraction massique en méthanol de 32/(32+18) = 0,64. Bilans : E = D + R et bilan méthanol ; au condenseur C = D + X.

#### Solution
Entrée : 5 000 kg/h à 0,64 de méthanol → 3 200 kg/h MeOH, 1 800 kg/h eau. Bilans :

$$E = D + R \qquad 3\,200 = 0{,}95\,D + 0{,}01\,R$$

D'où $0{,}94\,D = 3\,150$ :

$$\boxed{D \approx 3{,}35\times10^{3}\ \mathrm{kg\cdot h^{-1}} \qquad R \approx 1{,}65\times10^{3}\ \mathrm{kg\cdot h^{-1}}}$$

Condenseur : $X = C - D = 7\,000 - 3\,351 \approx 3{,}65\times10^3$ kg/h, et :

$$\boxed{\tau_{\mathrm{reflux}} = \frac{X}{D} \approx 1{,}1 \;\approx\; 1}$$

Ordres de grandeur : $D \sim 3\times10^3$ kg/h, $R \sim 2\times10^3$ kg/h, $\tau \sim 1$.

> [!PIEGE]
> « Équimolaire » ne veut pas dire 50 % en masse : convertir les fractions molaires en fractions massiques avec les masses molaires (32 et 18 g/mol).

## Problème 2 — Synthèse des salicylihalamides A et B

Ce problème suit la **rétrosynthèse** du (−)-salicylihalamide A (figure 8) : couplage de Stille pour allonger la chaîne (Q28–Q32), préparation du vinylstannane 2 (Q33–Q40), préparation du dérivé bromé 3 (Q41–Q46), puis macrolactonisation et fonctionnalisation (Q47–Q50). **Rappel de cours** : règles CIP (priorités par Z décroissant, H = priorité 4 à l'arrière, sens 1→2→3 horaire = R) ; cycle catalytique d'un couplage au Pd(0) : addition oxydante → transmétallation → élimination réductrice ; pKa (alcyne ≈ 25, alcool 16–18, H₂ 35, amine 36, alcane 40–44) ; spectroscopies : IR (ν C=O 1 710–1 750 cm⁻¹, ν C=C aromatique 1 580–1 620 cm⁻¹), RMN ¹H (déplacements donnés en données, couplages J = 8 Hz = ortho aromatique).

**1 — Structure du (−)-salicylihalamide A**

### Q26
> [!INDICATION]
> Repérer sur la figure 7 les quatre groupes encadrés : un OH sur le cycle aromatique, un C(=O)–NH, un C(=O)–O (lactone du macrocycle), un O du cycle.

#### Solution
Les quatre groupes fonctionnels encadrés :

- **phénol** $\mathrm{Ar-OH}$ (OH aromatique, C3) ;
- **amide** (lactame) $\mathrm{-C(=O)-NH-}$ (N17) ;
- **ester** (lactone) $\mathrm{-C(=O)-O-}$ du macrocycle (formé par la macrolactonisation, figure 8) ;
- **éther-oxyde** $\mathrm{-O-}$ du macrocycle (O1).

(La figure montre aussi un OH en C8, énol conjugué à la lactone.)

### Q27
> [!INDICATION]
> Appliquer les règles CIP aux centres C13 et C15 : classer les substituants, orienter le H (priorité 4) à l'arrière, lire le sens 1→2→3. L'orientation des liaisons (traits pleins/pointillés) se lit sur la figure 7.

#### Solution
Méthode : pour chaque centre stéréogène, classer les 4 substituants par priorité CIP (Z décroissant du premier atome, puis règles d'arbitrage) ; placer le substituant 4 (H) à l'arrière ; sens 1→2→3 horaire → **R**, anti-horaire → **S**.

La figure 7 (image non OCRisée dans la source) donne l'orientation des H en C13 et C15 (traits pleins/pointillés) : les descripteurs se lisent directement sur la figure originale ; le texte extrait seul ne permet pas de conclure (limite signalée dans la revue).

**2 — Réaction de couplage de Stille**

**Rappel de cours** : cycle catalytique d'un couplage catalysé au Pd(0) : (a) **addition oxydante** de R′–X sur Pd(0) → R′–Pd(II)–X ; (b) **transmétallation** (échange du groupe organique entre l'organométallique et le Pd) ; (c) isomérisation ; (d) **élimination réductrice** formant la liaison C–C et régénérant Pd(0).

### Q28
> [!INDICATION]
> Étape a : que devient le degré d'oxydation du Pd quand il insère dans C–Br ? Étape d : que devient-il quand la liaison C–C se forme ?

> [!INDICATION]
> Addition oxydante = le métal monte de 2 en degré d'oxydation en insérant dans une liaison C–X ; élimination réductrice = formation d'une liaison C–C avec redescente de 2 du d.o. (régénération du Pd(0)).

#### Solution
- étape a : **addition oxydante** (Pd 0 → +II, insertion dans C–Br) → $\mathrm{R'-Pd^{II}(Br)(PPh_3)_2}$ ;
- étape d : **élimination réductrice** (formation de C–C, Pd +II → 0) → régénération de $\mathrm{Pd(PPh_3)_2}$.

### Q29
> [!INDICATION]
> Quelle espèce du cycle est le vrai catalyseur ? D'où vient-elle (rôle de Pd(OAc)₂) ?

#### Solution
Le **catalyseur** est $\mathrm{Pd(PPh_3)_2}$ (Pd(0), espèce active). $\mathrm{Pd(OAc)_2}$ est le **pré-catalyseur** : source de Pd, réduit *in situ* en Pd(0) par $\mathrm{PPh_3}$ et/ou l'organostannane.

### Q30
> [!INDICATION]
> L'élimination réductrice couple R′ et le groupe vinyle : écrire l'alcène formé avec les notations R et R′.

#### Solution
$$\boxed{\mathrm{R'-CH=CH-R}}$$

### Q31
> [!INDICATION]
> Écrire le bilan en faisant disparaître le catalyseur (régénéré) : réactifs = R′–Br + R–CH=CH–SnBu₃ ; produit stannylé formé ?

#### Solution
$$\boxed{\mathrm{R'-Br + R-CH=CH-SnBu_3 \xrightarrow{Pd(0)/PPh_3} R'-CH=CH-R + Bu_3SnBr}}$$

### Q32
> [!INDICATION]
> Le produit 4 = 3–CH=CH–R : le vinylstannane 2 doit apporter le fragment CH=CH–R. Quel groupe R (porté par 11) faut-il raccorder à SnBu₃ ?

#### Solution
$$\boxed{\mathrm{Bu_3Sn-CH=CH-R}}$$

avec R = groupe alkyle du précurseur 11 (chaîne méthylée portant les groupes protecteurs BMPO, PMP/méthoxy, figures 10–11) :

```
Bu3Sn–CH=CH–CH(CH3)–CH(OBMPO)–CH(OPMP)–OCH3   (R = chaîne de 11)
```

**3 — Préparation du composé 11, précurseur du vinylstannane 2**

**Rappel de cours** : addition d'un allylborane sur un aldéhyde (état de transition chaise de Zimmerman–Traxler → addition **syn**, création de deux centres avec configuration relative syn) ; déprotection d'un éther de silyle par $\mathrm{F^-}$ (Bu₄NF) ; protection d'un diol-1,2 en acétonide (propanone + catalyse acide) ; ozonolyse réductrice (O₃ puis NaBH₄) d'un alcène terminal → aldéhyde ; tosylation (TsCl/pyridine) d'un alcool ; substitution SN2 d'un tosylate par un acétylure ; pKa : alcyne ≈ 25, amine 36, alcane 40–44 (une base B⁻ déprotonne un acide HA si pKa(HA) < pKa(BH)).

### Q33
> [!INDICATION]
> Quels protons de l'allylborane, une fois arrachés, donnent un carbanion stabilisé ? Penser à la mésomérie allylique et à l'effet du bore.

#### Solution
Les **protons du $\mathrm{CH_2}$ lié au bore** (protons allyliques en α du bore) : le carbanion formé est stabilisé par mésomérie allylique, $\mathrm{B-CH^{-}-CH=CH-CH_3 \leftrightarrow B-CH=CH-CH^{-}-CH_3}$, et par l'effet électroattracteur du bore.

### Q34
> [!INDICATION]
> Nature de la sélectivité d'une addition d'allylborane sur un aldéhyde chiral : stéréosélectivité de l'état de transition cyclique (syn) + substrat chiral.

#### Solution
Sélectivité **diastéréosélective** : addition **syn** de l'allylborane (état de transition à 6 centres, type chaise de Zimmerman–Traxler), les deux nouveaux centres étant créés avec une configuration relative **syn**.

### Q35
> [!INDICATION]
> Bu₄NF apporte F⁻, qui attaque le silicium (affinité Si–F) : quel groupe part, lequel arrive ? Pour 6′ → 7, penser à la protection classique d'un diol-1,2.

#### Solution
**6′** = 6 avec $\mathrm{OTBS \rightarrow OH}$ (diol). **6′ → 7** : protection du diol-1,2 en **acétonide** : propanone (ou 2,2-diméthoxypropane) + catalyse acide (APTS/CSA), $\mathrm{CH_2Cl_2}$.

### Q36
> [!INDICATION]
> Mécanisme de formation d'un acétonide : protonation du C=O, attaque d'un OH, départ d'eau, attaque du second OH.

#### Solution
1. protonation du C=O de la propanone ; 2. attaque du premier OH → hémiacétal ; 3. protonation + départ d'eau → oxocarbénium ; 4. attaque du second OH → acétonide ; déprotonation. Excès de propanone pour déplacer l'équilibre.

### Q37
> [!INDICATION]
> O₃ est-elle linéaire et symétrique comme O₂ ? Regarder les formes de Lewis (charges formelles) et la géométrie (coudée).

#### Solution
**Oui, O₃ est polaire** : molécule coudée (≈ 117°), formes de Lewis mésomères à charges formelles ($\mathrm{O=O^+-O^- \leftrightarrow \cdots}$) ; les moments ne se compensent pas → moment dipolaire non nul ($\mu \approx 0{,}53$ D).

### Q38
> [!INDICATION]
> OH est un mauvais groupe partant : avec quel réactif le transformer en bon groupe partant (tosylate) ? Écrire 8′.

#### Solution
TsCl (pyridine) convertit l'alcool en **tosylate** $\mathrm{R-OTs}$ ($\mathrm{OTs^-}$ = excellent groupe partant), ce qui permet la SN2 par l'acétylure. **8′** = 8 avec $\mathrm{OH \rightarrow OTs}$.

### Q39
> [!INDICATION]
> pKa de HC≡CH ≈ 25 : il faut une base dont l'acide conjugué a pKa > 25 (tableau : amine 36, alcane 40–44, NH₃ ≈ 38). Puis transmetalation par Mg.

#### Solution
$$\mathrm{HC{\equiv}CH + BuMgBr \rightarrow HC{\equiv}C^{-}MgBr^{+} + butane}$$

(ou LDA, ou $\mathrm{NaNH_2}$). L'équilibre est déplacé car $pK_a(\mathrm{HC{\equiv}CH}) < pK_a(\mathrm{BH})$ ; on obtient le bromure d'acétylure de magnésium $\mathrm{HC{\equiv}C-MgBr}$.

### Q40
> [!INDICATION]
> Figure 11 : 11 porte un OMe là où 10 porte OH → protection de l'alcool en éther méthylique (Williamson). L'alcyne est ensuite hydrostannylé en vinylstannane 2. Quels inconvénients à la chimie de l'étain ?

#### Solution
**10 → 11** : NaH, THF, 0 °C, puis $\mathrm{CH_3I}$ (éther méthylique). Puis 11 → 2 par hydrostannation ($\mathrm{Bu_3SnH}$, AIBN, $h\nu$ ou Pd). **Inconvénients** : réactifs/sous-produits stannylés **toxiques** et difficiles à éliminer (résidus d'étain), coût ; stéréosélectivité E/Z imparfaite en radicalaire.

**4 — Préparation du dérivé bromé 3**

**Rappel de cours** : spectroscopie IR (ν C=O 1 710–1 750 cm⁻¹ ; ν C=C aromatique 1 580–1 620 cm⁻¹) ; RMN ¹H (déplacements de l'énoncé ; singulet = pas de voisin ; doublet/triplet J = 8 Hz = H aromatiques voisins) ; chlorure d'acyle ≫ acide carboxylique comme électrophile (Cl⁻ bon groupe partant) ; bromation radicalaire en chaîne : amorçage Br₂ → 2 Br• (hν), propagation Br• + RH → HBr + R• et R• + Br₂ → RBr + Br•, AEQS sur les radicaux ; énergie de liaison et photon : E = hc/λ, λ = N_A hc/D.

### Q41
> [!INDICATION]
> Faire correspondre 1 748 et 1 608 cm⁻¹ aux plages de ν données dans les données (C=O et C=C).

#### Solution
- **1 748 cm⁻¹** = $\nu(\mathrm{C=O})$ (ester/lactone ; plage 1 710–1 750 cm⁻¹) ;
- **1 608 cm⁻¹** = $\nu(\mathrm{C=C})$ aromatique (plage 1 580–1 620 cm⁻¹).

### Q42
> [!INDICATION]
> Utiliser les déplacements de l'énoncé, les multiplicités et les intégrations. 6H singulet = deux CH₃ équivalents sur carbone quaternaire ; 2H singulet = CH₂ sans voisin ; d/d/t J = 8 Hz = trois H aromatiques voisins.

#### Solution
| $\delta$ (ppm) | multiplicité | intégration | protons |
|---|---|---|---|
| 1,69 | singulet | 6H | H1′, H3′ : les deux $\mathrm{CH_3}$ de $\mathrm{C(CH_3)_2-Br}$ (C8) |
| 2,67 | singulet | 2H | H6 : $\mathrm{CH_2}$ en α du C=O (plage 2,0–3,0 ppm) |
| 6,79 | doublet, $J = 8$ Hz | 1H | H aromatique (H2 ou H4) |
| 6,91 | doublet, $J = 8$ Hz | 1H | H aromatique (H4 ou H2) |
| 7,37 | triplet, $J = 8$ Hz | 1H | H3 aromatique (couplages ortho avec H2 et H4) |

### Q43
> [!INDICATION]
> Pourquoi le chlorure d'acyle est-il plus électrophile que l'acide (groupe partant, mésomérie) ? Mécanisme : DMAP déprotonne le phénol, qui attaque la propanone, puis acylation intramoléculaire du chlorure d'acyle.

#### Solution
Le chlorure d'acyle est **beaucoup plus électrophile** que l'acide : C plus δ+ (Cl électroattracteur) et $\mathrm{Cl^-}$ excellent groupe partant (vs $\mathrm{HO^-}$ mauvais GP ; mésomérie donneuse de l'OH dans l'acide).

Mécanisme (13) : DMAP (base) déprotonne le phénol (pKa ≈ 10) → phénolate ; attaque du C=O de la **propanone** (électrophile) → hémiacétal ; l'alcoolate attaque **intramoléculairement** le C du chlorure d'acyle → intermédiaire tétraédrique ; départ de $\mathrm{Cl^-}$ → **13** (lactone cyclique à 6 centres, groupe $\mathrm{C(CH_3)_2}$).

### Q44
> [!INDICATION]
> Un photon rompt une liaison Br–Br : E_photon = hc/λ ≥ N_A·D. Isoler λ.

#### Solution
$$\lambda = \frac{N_A\,h\,c}{D} = \frac{6{,}0\times10^{23} \times 6{,}6\times10^{-34} \times 3{,}0\times10^{8}}{190\times10^{3}}$$

$$\boxed{\lambda \approx 6{,}3\times10^{-7}\ \mathrm{m} \approx 630\ \mathrm{nm}}$$

Ordre de grandeur $\lambda \sim 6\times10^{-7}$ m ≈ 600 nm : **domaine visible** (rouge orangé), pas besoin d'UV.

### Q45
> [!INDICATION]
> Écrire les trois étapes avec leurs constantes. AEQS sur Br• et R•. En déduire [Br•] puis v = d[RBr]/dt.

#### Solution
AEQS sur $\mathrm{Br\bullet}$ et $\mathrm{R\bullet}$ (étapes (1) renversable $k_1, k_{-1}$, (2) $k_2$, (3) $k_3$) :

$$2k_1[\mathrm{Br_2}] - 2k_{-1}[\mathrm{Br\bullet}]^2 = 0 \quad\Rightarrow\quad [\mathrm{Br\bullet}] = \sqrt{\frac{k_1[\mathrm{Br_2}]}{k_{-1}}}$$

$$v = k_3[\mathrm{R\bullet}][\mathrm{Br_2}] = k_2[\mathrm{Br\bullet}][\mathrm{RH}]$$

$$\boxed{v = k_2\sqrt{\frac{k_1}{k_{-1}}}\;[\mathrm{RH}]\;[\mathrm{Br_2}]^{1/2}}$$

Ordres : **1 en RH**, **1/2 en Br₂** (réaction en chaîne).

> [!METHODE]
> AEQS sur les intermédiaires radicalaires très réactifs ; la vitesse globale est celle de l'étape limitante de propagation, ici (2).

### Q46
> [!INDICATION]
> Lire les mentions de danger de Br₂ dans les données (H314, H330, volatilité). Pourquoi NBS est-il préféré (source de Br₂ lente, sélectivité) ?

#### Solution
$\mathrm{Br_2}$ : liquide volatil (T_éb 58,8 °C, P_sat 23,3 kPa à 20 °C), **H314** (brûlures graves), **H330** (mortel par inhalation), H400 → manipulation dangereuse ; en concentration élevée, réactions parasites d'addition sur les insaturations et sélectivité médiocre. Le **NBS**, solide stable, fournit $\mathrm{Br_2}$ lentement *in situ* (via HBr + NBS) : bromuration radicalaire **sélective** (allylique/benzylique/α-C=O), peu de réactions d'addition parasites, manipulation sûre.

**5 — Macrolactonisation et fonctionnalisation de la chaîne latérale du composé 1**

**Rappel de cours** : pKa (alcool 16–18, H₂ 35) ; NaH déprotonne quantitativement un alcool ; la cyclisation intramoléculaire est favorisée par la **haute dilution** (1er ordre vs 2nd ordre pour l'intermoléculaire) ; groupes protecteurs orthogonaux : éther de silyle (clivé par F⁻ ou acide doux), éther de PMB (clivé par DDQ ou CAN, oxydant), tosylate (bon groupe partant pour SN2) ; TIPSOTf > TIPSCl (OTf⁻ meilleur groupe partant que Cl⁻).

### Q47
> [!INDICATION]
> Rôle de NaH (base forte, pKa H₂ = 35 ≫ pKa ROH) : former l'alcoolate. Pourquoi diluer : ordre de la cyclisation vs de l'oligomérisation.

> [!INDICATION]
> La vitesse d'une réaction intramoléculaire ne dépend pas de la concentration (1er ordre en substrat) ; celle d'une réaction intermoléculaire est proportionnelle au carré de la concentration : la dilution défavorise donc l'oligomérisation.

#### Solution
$\mathrm{NaH}$ déprotonne l'alcool de 4 en **alcoolate** $\mathrm{RO^-}$ (pKa $\mathrm{H_2}$ ≈ 35 ≫ 16–18), nucléophile de la transestérification intramoléculaire. La **forte dilution** favorise la cyclisation (1er ordre en substrat) par rapport à l'oligomérisation intermoléculaire (2nd ordre) → **macrocycle** plutôt que polymère.

### Q48
> [!INDICATION]
> Mécanisme de transestérification intramoléculaire : attaque de RO⁻ sur le C=O de l'ester, intermédiaire tétraédrique, départ de PMBO⁻. Rôle de l'hydrolyse acide finale.

#### Solution
1. $\mathrm{ROH \rightarrow RO^-}$ (NaH) ; 2. attaque de $\mathrm{RO^-}$ sur le C=O de l'ester $\mathrm{C(=O)-OPMB}$ → intermédiaire tétraédrique ; 3. réformation du C=O + départ de $\mathrm{PMBO^-}$ → **lactone 1** ; 4. hydrolyse acide : protonation, déprotection de P (→ OH), neutralisation.

### Q49
> [!INDICATION]
> À quoi sert de protéger l'OH du macrocycle avant de toucher à la chaîne latérale (orthogonalité TIPS/PMB) ? Pourquoi un triflate plutôt qu'un chlorure (groupe partant, conditions) ?

#### Solution
1 → 14 **protège l'alcool du macrocycle** (OH → OTIPS) : on peut ensuite déprotéger sélectivement le PMB de la chaîne latérale sans toucher le macrocycle (protections **orthogonales**). **TIPSOTf > TIPSCl** : $\mathrm{OTf^-}$ (base d'un superacide) est bien meilleur groupe partant que $\mathrm{Cl^-}$ → silylation plus rapide, conditions plus douces (2,6-lutidine), pas de HCl libéré (qui dégraderait les groupes sensibles).

### Q50
> [!INDICATION]
> La chaîne latérale de 14 porte un PMB : quel réactif clive un éther de PMB en alcool sans toucher un éther de silyle (TIPS) ?

#### Solution
**Déprotection oxydante au DDQ** (1–2 éq.), $\mathrm{CH_2Cl_2/H_2O}$ (ou tamponné), température ambiante : clivage de l'éther de para-méthoxybenzyle en alcool → **15**, le TIPS étant stable. (Alternative : CAN dans MeOH/H₂O.)

#### Compléments de cours — Problème 2 (outils de la synthèse organique)

**Couplage de Stille.** Cycle catalytique : addition oxydante de R′–Br sur Pd(0)L₂, transmétallation avec R–CH=CH–SnBu₃, élimination réductrice donnant R′–CH=CH–R + Bu₃SnBr et régénérant Pd(0). Bilan : $\mathrm{R'-Br + RCH=CHSnBu_3 \rightarrow R'CH=CHR + Bu_3SnBr}$. Inconvénient majeur : les dérivés stannylés toxiques (Bu₃SnX).

**Protections/déprotections usuelles.** Éther de silyle TBS : installé par TBSCl/imidazole, clivé par $\mathrm{F^-}$ (Bu₄NF, affinité Si–F). Acétonide : diol-1,2 + propanone/H⁺. Tosylate : TsCl/pyridine, bon groupe partant pour SN2 (acétylure). PMB : clivé par oxydation (DDQ ou CAN). TIPS : installé par TIPSOTf (OTf⁻ meilleur GP que Cl⁻), résistant au DDQ. L'orthogonalité (deux groupes clivables sélectivement) permet de déprotéger un site en présence de l'autre (Q49–Q50).

**Spectroscopies.** IR : ν(C=O) 1 710–1 750 cm⁻¹ (ester/lactone), ν(C=C) aromatique 1 580–1 620 cm⁻¹. RMN ¹H : δ selon les tables de l'énoncé ; multiplicité = règle des n+1 voisins ; singulet = protons isolés (6H = 2 CH₃ équivalents, 2H = CH₂ isolé) ; J = 8 Hz entre H aromatiques voisins (ortho) → doublets et triplet.

**Cinétique radicalaire (bromation par Br₂/NBS).** Mécanisme en chaîne : amorçage photochimique $\mathrm{Br_2 \xrightarrow{h\nu} 2\,Br\bullet}$ (λ ≈ N_A hc/D ≈ 630 nm, visible) ; propagation Br• + RH → HBr + R• et R• + Br₂ → RBr + Br• ; AEQS sur Br• et R• → $v = k_2\sqrt{k_1/k_{-1}}\,[\mathrm{RH}][\mathrm{Br_2}]^{1/2}$. NBS préféré à Br₂ (toxicité H330/H314, sélectivité, Br₂ fourni lentement in situ).

**Macrolactonisation.** NaH (pKa H₂ = 35 ≫ pKa ROH = 16–18) forme l'alcoolate ; haute dilution favorise la cyclisation intramoléculaire (1er ordre) sur l'oligomérisation (2nd ordre).

#### Compléments de cours — Problème 1 (atomistique, cristallographie, OM, thermodynamique, distillation)

**Atomistique et classification périodique.** Règles de Klechkowski (remplissage par $(n+\ell)$ croissant, $n$ croissant à $(n+\ell)$ égal), Pauli (2 e⁻ max par OA, spins antiparallèles), Hund (spins parallèles d'abord sur les OA dégénérées). Les nombres d'oxydation extrêmes d'un métal de transition sont 0 et +(nombre d'électrons de valence $ns$ et $(n-1)d)$ : pour Zr ($4d^25s^2$), +IV. Le remplissage de la sous-couche $4f$ (14 électrons) entre les périodes 5 et 6 explique le saut de 32 protons entre Zr ($Z=40$) et Hf ($Z=72$).

**Maille cubique faces centrées (CFC).** Paramètre $a$, 4 atomes par maille (8 sommets × 1/8 + 6 faces × 1/2), contact le long de la diagonale de face : $a\sqrt2 = 4r$. Sites interstitiels : 4 sites octaédriques (centre + milieux des arêtes, rayon relatif $\sqrt2-1 \approx 0{,}41$) et 8 sites tétraédriques (positions $(\pm a/4,\pm a/4,\pm a/4)$, rayon relatif $\sqrt{3/2}-1 \approx 0{,}22$). L'hydrogène, petit, occupe les sites tétraédriques (8 H pour 4 Zr → $\mathrm{ZrH_2}$).

**Théorie des orbitales moléculaires appliquée à l'adsorption.** Deux orbitales n'interagissent que si leur recouvrement est non nul (même symétrie) et si leurs énergies sont voisines. Pour H₂ approchant un atome métallique selon $Oz$ (axe H–H selon $Oy$) : $\sigma_g(1s)$ ($m=0$) couple avec $d_{z^2}$ ; $\sigma_u^*(1s)$ (antisymétrique par rapport au plan $Oxz$) couple avec $d_{yz}$. Modèle de Dewar–Chatt–Duncanson : donation du ligand (σ pleine → OA métallique vide) + rétrodonation (OA métallique pleine → OM * vide du ligand) ; peupler $\sigma_u^*$ affaiblit puis rompt la liaison H–H (adsorption dissociative, hydrure).

**Thermodynamique chimique de la réaction (1).** Variance $v = C + 2 - \varphi - r - s$ (ici 4, puis 3 en mélange stœchiométrique). Loi de Hess pour $\Delta_rH^\circ$ et $\Delta_rS^\circ$ ; $\Delta_rG^\circ = \Delta_rH^\circ - T\Delta_rS^\circ$ ; $K^\circ = \exp(-\Delta_rG^\circ/RT)$. Loi de van't Hoff : $\dfrac{d\ln K^\circ}{dT} = \dfrac{\Delta_rH^\circ}{RT^2}$ (K° diminue avec T si exothermique). Le Chatelier : à T constante, P↑ déplace l'équilibre dans le sens où le nombre de moles de gaz diminue ($\Delta\nu_{gaz} = -2$ ici) ; à P constante, T↑ déplace dans le sens endothermique. Rendement à l'équilibre en mélange stœchiométrique : $K^\circ = \dfrac{4\alpha^2(2-\alpha)^2}{27(1-\alpha)^4}(P^\circ/P)^2$. Compromis cinétique/thermodynamique (figure 4) : à basse T, cinétique lente (Arrhenius) ; à haute T, K° faible.

**Diagramme binaire liquide-vapeur et rectification.** Mélange idéal sans azéotrope : courbe d'ébullition (liquidus) et courbe de rosée ; entre les deux, L + V ; la vapeur s'enrichit en composé le plus volatil (méthanol, T_éb = 65 °C < 100 °C). La rectification enchaîne les équilibres L/V (étages) : distillat = composé le plus volatil quasi pur, résidu = le moins volatil quasi pur. Bilans en régime permanent : colonne $E = D + R$, condenseur $C = D + X$, taux de reflux $\tau = X/D$.

#### Pièges fréquents de ce sujet

- **Q6** : confondre site octaédrique (plus gros, 0,41) et site tétraédrique (plus petit, 0,22) ; les rayons relatifs se retrouvent par la géométrie du CFC (contact sur $a\sqrt2 = 4r$), pas par cœur.
- **Q8** : oublier que la maille CFC contient 4 Zr mais 8 sites T (d'où ZrH₂ et les 8 H dans le calcul de $C_{va}$).
- **Q16–Q17** : signe de $\Delta_rS^\circ$ (négatif car $\Delta\nu_{gaz} = -2$) ; $\Delta_rG^\circ = \Delta_rH^\circ - T\Delta_rS^\circ$ avec **T en kelvin** et des unités cohérentes (J/mol).
- **Q18** : le facteur $(P^\circ/P)^2$ vient de $\Delta\nu_{gaz} = -2$ ; le 27 au dénominateur vient des 3 H₂ stœchiométriques.
- **Q19–Q20** : ne pas confondre les deux influences : P agit par Le Chatelier sur $\Delta\nu_{gaz}$, T agit par van't Hoff sur $K^\circ$ (signe de $\Delta_rH^\circ$).
- **Q25** : « équimolaire » se convertit en fractions **massiques** (32/50 = 0,64 pour le méthanol) avant d'écrire les bilans massiques.
- **Q31** : dans le bilan du couplage de Stille, le sous-produit est $\mathrm{Bu_3SnBr}$ (l'étain capte le bromure).
- **Q44** : un photon rompt **une** liaison Br–Br : $\lambda = N_A hc/D$ (et non $hc/D$) ; le résultat tombe dans le visible (~630 nm).
- **Q45** : l'AEQS s'applique aux deux radicaux Br• et R• ; la vitesse retenue est celle de l'étape (2), d'où l'ordre 1/2 en $\mathrm{Br_2}$.

## Bilan

**Méthodes à retenir** :

- Atomistique : Klechkowski/Pauli/Hund ; NO extrêmes d'un métal de transition ; place d'un élément dans la classification (remplissage de 4f entre périodes 5 et 6 → Hf, Z = 72).
- Cristallographie : CFC (4 motifs/maille, contact sur a√2 = 4r, 4 sites O, 8 sites T, rapports de rayons √2−1 ≈ 0,41 et √(3/2)−1 ≈ 0,22) ; ZrH₂ ; $C_{va} = M(\mathrm{H})/(2\sqrt2 N_A r^3)$.
- OM : conditions d'interaction (symétrie + énergies voisines) ; donation/rétrodonation (Dewar–Chatt–Duncanson) ; peupler une OM * affaiblit la liaison du ligand (H–H rompue → hydrure).
- Thermodynamique : variance $v = C+2-\varphi-r-s$ ; Hess ; $\Delta_rG^\circ$ et $K^\circ = e^{-\Delta_rG^\circ/RT}$ ; van't Hoff ; Le Chatelier (P : sens qui diminue les moles de gaz ; T : sens endothermique) ; rendement à l'équilibre $K^\circ = \frac{4\alpha^2(2-\alpha)^2}{27(1-\alpha)^4}(P^\circ/P)^2$ ; compromis cinétique/thermodynamique (figure 4).
- Génie chimique : diagramme binaire L/V (courbes d'ébullition et de rosée, volatil s'enrichit dans la vapeur) ; bilans de matière en RP (E = D + R, C = D + X, τ = X/D ≈ 1).
- Chimie organique : cycle de Stille (addition oxydante/transmétallation/élimination réductrice) ; allylboration syn ; protections orthogonales (TBS, acétonide, Ts, PMB/DDQ, TIPS/TIPSOTf) ; spectroscopies IR/RMN ; cinétique radicalaire (AEQS → v ∝ [RH][Br₂]^{1/2}, λ ≈ 630 nm) ; macrolactonisation à haute dilution.

**Pré-requis à revoir** : remplissage des OA et classification périodique ; mailles cristallines et sites interstitiels ; théorie des OM (LCAO) ; thermodynamique chimique (variance, grandeurs standard, équilibre, Le Chatelier/van't Hoff) ; diagrammes binaires et distillation ; mécanismes réactionnels de la chimie organique (SN2, additions, éliminations, acylation) ; spectroscopies IR/RMN ; cinétique formelle et AEQS.

**Questions classiques transposables** : Q6–Q8 (sites interstitiels CFC), Q11 (rétrodonation), Q15–Q18 (variance, Hess, K° d'un équilibre gaz), Q19–Q21 (Le Chatelier, van't Hoff, compromis cinétique/thermodynamique), Q25 (bilans de matière), Q28–Q31 (couplage de Stille), Q44–Q45 (énergie de liaison/longueur d'onde, loi de vitesse radicalaire), Q47–Q48 (macrolactonisation).

**Limites** : les questions appuyées sur des figures images non OCRisées (figures 1, 2, 7 à 15) ont été traitées par la méthode et les réponses déductibles du texte ou des données ; les stéréodescripteurs de Q27 et les structures exactes de R (Q32), 6′/8′ (Q35, Q38), 13 (Q43) se lisent sur les figures originales — limites détaillées dans la revue.



