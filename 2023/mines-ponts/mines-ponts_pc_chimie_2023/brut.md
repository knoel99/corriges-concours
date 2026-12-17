# Mines-Ponts PC — Chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2fa009a9ae4bb519ecbe9e67a7f034e8c95aaa76#diff-e41480d7351c2a2c697b696be2d3916d5f816ac8f91251685e66f2c1f4a2a922) |

## Présentation du sujet

L'épreuve dure 4 h, sans calculatrice. Les Q1 à Q24 portent sur une batterie à flux : choix des couples du vanadium, tension disponible, évolution en charge et mesure optique de l'état de charge. Les Q25 à Q46 étudient la synthèse de la (+)-artémisinine, de l'identification de l'énone initiale à la fermeture des cycles oxygénés.

## Partie I — Utilisation du vanadium dans un système de stockage de l’énergie

**Thermodynamique électrochimique du vanadium en solution aqueuse**

### Q1
#### Solution

L'oxygène a ici le nombre d'oxydation $-\mathrm{II}$. La somme des nombres d'oxydation donne la charge de l'espèce.

| Nombre d'oxydation de V | Espèces |
|---|---|
| $0$ | $\mathrm{V(s)}$ |
| $+\mathrm{II}$ | $\mathrm{V^{2+}}$, $\mathrm{VO(s)}$ |
| $+\mathrm{III}$ | $\mathrm{V^{3+}}$, $\mathrm{V_2O_3(s)}$ |
| $+\mathrm{IV}$ | $\mathrm{VO^{2+}}$, $\mathrm{V_2O_4(s)}$ |
| $+\mathrm{V}$ | $\mathrm{VO_2^+}$, $\mathrm{V_2O_5(s)}$, $\mathrm{V_4O_{12}^{4-}}$ |

### Q2
#### Solution

| Zone | Espèce |
|---|---|
| A | $\mathrm{VO_2^+}$ |
| B | $\mathrm{V_2O_5(s)}$ |
| C | $\mathrm{V_4O_{12}^{4-}}$ |
| D | $\mathrm{VO^{2+}}$ |
| E | $\mathrm{V_2O_4(s)}$ |
| F | $\mathrm{V^{3+}}$ |
| G | $\mathrm{V_2O_3(s)}$ |
| H | $\mathrm{V^{2+}}$ |

À pH fixé, les degrés les plus élevés sont en haut. En milieu très acide, on rencontre les quatre cations, avec notamment la frontière $\mathrm{V^{3+}/V^{2+}}$ à $-0{,}35$ V. À degré fixé, l'augmentation du pH favorise l'oxyde par rapport au cation ; au degré $+\mathrm{V}$, après le précipité B, on atteint l'oxoanion C.

Pour $\mathrm{V^{2+}/V(s)}$, la frontière à $10^{-2}$ mol·L⁻¹ serait à $-1{,}13+0{,}03\log(10^{-2})=-1{,}19$ V, sous le cadre. **Le métal n'est donc pas visible.**

H est le seul domaine visible du vanadium(II). Sa frontière horizontale à $-0{,}35$ V avec F correspond au couple $\mathrm{V^{3+}/V^{2+}}$. Avec $\mathrm{VO(s)}$ en H, la réduction de $\mathrm{V^{3+}}$ consommerait une molécule d'eau et produirait deux protons par électron, d'où une pente de $+0{,}12\ \mathrm{V}$ par unité de pH. Le diagramme ne comporte donc aucun domaine de $\mathrm{VO(s)}$.

### Q3
#### Solution

La demi-équation D/G est

$$2\,\mathrm{VO^{2+}}+\mathrm{H_2O}+2\,e^-\rightleftharpoons\mathrm{V_2O_3(s)}+2\,\mathrm{H^+}.$$

Sur cette frontière avec un solide, $[\mathrm{VO^{2+}}]=10^{-2}$ mol·L⁻¹. Avec les activités assimilées aux concentrations rapportées à $c^\circ=1$ mol·L⁻¹ :

$$E=0{,}05+0{,}03\log\frac{a_{\mathrm{VO^{2+}}}^2}{a_{\mathrm{H^+}}^2}.$$

$$\boxed{E/\mathrm V=-0{,}07+0{,}06\,\mathrm{pH}}$$

### Q4
#### Solution

$$\mathrm{V_2O_5(s)}+2\,\mathrm{H^+}\rightleftharpoons 2\,\mathrm{VO_2^+}+\mathrm{H_2O}.$$

À l'apparition du solide, la concentration en ion dissous vaut encore $10^{-2}$ mol·L⁻¹. Ainsi :

$$\boxed{K=\frac{a_{\mathrm{VO_2^+}}^2}{a_{\mathrm{H^+}}^2}=10^{-4+2(1{,}28)}\simeq3{,}6\times10^{-2}}$$

### Q5
#### Solution

À la dissolution de Q4, on ajoute deux fois la réduction de $\mathrm{VO_2^+}$ en $\mathrm{VO^{2+}}$. La somme est

$$\mathrm{V_2O_5(s)}+6\,\mathrm{H^+}+2\,e^-\rightleftharpoons 2\,\mathrm{VO^{2+}}+3\,\mathrm{H_2O}.$$

L'addition des enthalpies libres standard donne $-2FE^\circ=-RT\ln K-2F E^\circ_{\mathrm{V(V)/V(IV)},\,\mathrm{aq}}$. Donc :

$$\boxed{E^\circ=1{,}00+0{,}03\log K\simeq0{,}96\ \mathrm V}$$

### Q6
#### Solution

En décharge, le degré $+\mathrm{V}$ est réduit au pôle positif et le degré $+\mathrm{II}$ est oxydé au pôle négatif :

$$\boxed{\mathrm{VO_2^+}+2\,\mathrm{H^+}+\mathrm{V^{2+}}\longrightarrow\mathrm{VO^{2+}}+\mathrm{H_2O}+\mathrm{V^{3+}}}$$

En milieu très acide, la droite $\mathrm{H^+/H_2}$ est au-dessus de la frontière $\mathrm{V^{3+}/V^{2+}}$. La réaction parasite thermodynamiquement favorisée est **l'oxydation de $\mathrm{V^{2+}}$ avec dégagement de dihydrogène** :

$$2\,\mathrm{V^{2+}}+2\,\mathrm{H^+}\longrightarrow2\,\mathrm{V^{3+}}+\mathrm{H_2}.$$

### Q7
#### Solution

On note $c_j$ la concentration à l'état d'oxydation $j$, supposé représenté par le cation de Q6. La f.é.m. est $E_+-E_-$, différence des deux potentiels de Nernst. À 298 K :

$$\boxed{\Delta E/\mathrm V=1{,}35-0{,}12\,\mathrm{pH}+0{,}06\log\frac{c_5c_2}{c_4c_3}}$$

Ici $1{,}35$ V est la différence $1{,}00-(-0{,}35)$ V ; le pH est celui du compartiment positif. Une forte acidité et de grands rapports $c_5/c_4$ et $c_2/c_3$ augmentent la tension de décharge disponible. Augmenter la quantité totale de vanadium soluble augmente la **capacité**, pas la f.é.m. à rapports fixés. À composition fixée, la température intervient dans le terme de Nernst et dans les potentiels standard. Le coefficient positif indiqué dans l'énoncé montre qu'au voisinage de 298 K, la f.é.m. standard augmente avec la température. Limiter résistance interne, réactions parasites et passage de vanadium à travers la membrane améliore l'énergie effectivement restituée.

### Q8
#### Solution

Un électron est échangé par avancement unitaire de la réaction de Q6. Avec le coefficient standard pris égal à $+10^{-3}$ V·K⁻¹ :

$$\Delta_r G^\circ=-F\Delta E^\circ\simeq\boxed{-135\ \mathrm{kJ\,mol^{-1}}}.$$

$$\Delta_r S^\circ=F\left(\frac{\partial\Delta E^\circ}{\partial T}\right)_p\simeq\boxed{+100\ \mathrm{J\,mol^{-1}\,K^{-1}}}.$$

$$\Delta_r H^\circ=\Delta_r G^\circ+T\Delta_r S^\circ\simeq\boxed{-105\ \mathrm{kJ\,mol^{-1}}}.$$

### Q9
#### Solution

Dans l'approximation des concentrations, le rapport $[\mathrm{H^+}]/[\mathrm{HSO_4^-}]$ vaut 1. L'annexe donne donc

$$\frac{[\mathrm{VO^{2+}}]}{[\mathrm{VOSO_4}]}=K_1\simeq2,$$

$$\frac{[\mathrm{VO_2^+}]}{[\mathrm{VO_2SO_4^-}]}=K_2\simeq13.$$

**V(IV)** : environ deux tiers d'ion vanadyle libre et un tiers de complexe neutre. **V(V)** : environ 93 % de cation dioxo libre et 7 % de complexe anionique. Les deux degrés sont majoritairement sous forme non sulfatée, mais la complexation de V(IV) est notable.

### Q10
#### Solution

La solubilité de $\mathrm{VOSO_4}$ augmente avec la température et diminue lorsque la concentration initiale en acide sulfurique augmente. Pour V(V), c'est la **concentration restant dissoute au cours du temps** qui est mesurée : les solutions se conservent mieux vers 20–30 °C ; à 40–50 °C, le maintien de fortes concentrations devient défavorable. Après environ 1 000 h, une solution initialement à 3 mol·L⁻¹ contient encore près de 3 mol·L⁻¹ à 20–30 °C, contre environ 1,8 mol·L⁻¹ à 50 °C.

**Compromis :** réguler près de la température ambiante, conserver une acidité suffisante pour la tension et la stabilisation de V(V) dissous, sans excès qui ferait précipiter V(IV). Par exemple, pour une concentration initiale en $\mathrm{H_2SO_4}$ d'environ 2 mol·L⁻¹, la solubilité de V(IV) est supérieure à 2 mol·L⁻¹ entre 20 et 30 °C. Sur cette plage, V(V) à 2 mol·L⁻¹ reste également en solution sur la durée de la figure 3. Ce jeu de valeurs convient aux deux degrés étudiés.

**Fonctionnement d’une batterie à flux rédox à base de vanadium**

### Q11
#### Solution

**Montage potentiostatique à trois électrodes**, dans l'électrolyte de chaque compartiment successivement :

```text
Potentiostat (mesure de E) :  carbone ───── référence (i ≈ 0)
Potentiostat (circuit de i) :  carbone ───── contre-électrode
                              └── même électrolyte ─────────┘
```

Le potentiostat balaie $E_{\rm travail}-E_{\text{réf}}$ ; il mesure le courant circulant entre travail et contre-électrode. On reporte ce courant en fonction du potentiel de travail dans une référence commune aux deux enregistrements.

### Q12
#### Solution

Tracé qualitatif de la figure 4, avec les branches (1) à (6) et deux points de fonctionnement en charge.

```text
  i
  ↑                    ╭────── (3)                                 ╱ (6)
  │                   ╱                                   (5)     │
  │                   │                                   ╭──────╯
 +I┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄╱┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄● P₊
  │                  │                                ╱ :
  0─────────────╭───╯─────────────────────╭─────────╯───┼────────────→ E
  │            ╱                         ╱              :
 −I┄┄┄┄┄┄┄┄┄┄┄● P₋                      │               :
  │    ╭─────╯:                         │               :
  │   ╱ (2)   :                        ╱                :
  │   │       :               (4) ─────╯                :
  │  ╱ (1)    :                                         :
              :                                         :
             E₋ ←──────────── U en charge ────────────→ E₊
```

Avec $i>0$ pour une oxydation, les annotations des vagues du vanadium sont les suivantes.

- **(2), réduction au pôle négatif** : $\mathrm{V^{3+}}+e^-\to\mathrm{V^{2+}}$.
- **(3), oxydation au pôle négatif** : $\mathrm{V^{2+}}\to\mathrm{V^{3+}}+e^-$.
- **(4), réduction au pôle positif** : $\mathrm{VO_2^+}+2\,\mathrm{H^+}+e^-\to\mathrm{VO^{2+}}+\mathrm{H_2O}$.
- **(5), oxydation au pôle positif** : $\mathrm{VO^{2+}}+\mathrm{H_2O}\to\mathrm{VO_2^+}+2\,\mathrm{H^+}+e^-$.

Aux potentiels très négatifs, la branche (1) correspond à $2\,\mathrm{H^+}+2e^-\to\mathrm{H_2}$. Aux potentiels très positifs, la branche (6) correspond à $2\,\mathrm{H_2O}\to\mathrm{O_2}+4\,\mathrm{H^+}+4e^-$. Un palier du vanadium traduit la limitation du courant par l'apport de l'espèce dissoute à l'électrode. Une branche du solvant ou des protons en grand excès ne présente pas de palier comparable dans la fenêtre usuelle ; elle peut masquer un palier du vanadium.

En mode pile, le pôle négatif est l'**anode** (oxydation de V(II)) et le pôle positif est la **cathode** (réduction de V(V)).

### Q13
#### Solution

Une traversée de $i=0$ à pente forte, sans plage appréciable de courant nul, indique un **transfert rapide** à l'échelle du tracé. Des branches ne devenant appréciables qu'après des surpotentiels anodique et cathodique marqués indiquent un **transfert lent**. Sur la figure 4, les deux couples présentent une zone de courant quasi nul entre leurs branches. Les transferts sont donc lents sur les électrodes de carbone. Cette zone est plus large pour V(V)/V(IV), qui demande davantage de surpotentiel que V(III)/V(II).

### Q14
#### Solution

En charge, choisir un courant $I>0$ inférieur aux deux courants limites utiles en valeur absolue. Sur le tracé de Q12, $P_+$ est le point d'ordonnée $+I$ sur la branche d'oxydation de V(IV) et $P_-$ celui d'ordonnée $-I$ sur la branche de réduction de V(III). **L'écart des abscisses** donne la tension de charge hors chute ohmique.

$$\boxed{U_{\rm ch}=E_+(+I)-E_-(-I)}$$

Le courant conventionnel entre par l'anode positive et ressort par la cathode négative. $U_{\rm ch}$ excède la f.é.m. réversible si les surtensions sont sensibles. En charge, les paliers d'oxydation de V(IV) et de réduction de V(III) diminuent en valeur absolue ; les paliers inverses augmentent. À acidité fixée, $E_{+,\rm eq}$ augmente et $E_{-,\rm eq}$ diminue.

### Q15
#### Solution

Notons $\mathcal V$ le volume commun, $I=|i|$ et $x=It/(F\mathcal V)$. La quantité transformée dans **chaque** réservoir vaut $It/F$. Avec uniquement les réactifs de l'opération choisie à la concentration initiale $C_0$ :

| Opération | $c_2$ | $c_3$ | $c_4$ | $c_5$ |
|---|---:|---:|---:|---:|
| Charge | $x$ | $C_0-x$ | $C_0-x$ | $x$ |
| Décharge | $C_0-x$ | $x$ | $x$ | $C_0-x$ |

Le modèle vaut jusqu'à $t_{\max}=F\mathcal V C_0/I$. Pour deux volumes différents, employer dans chaque colonne le volume du réservoir concerné.

### Q16
#### Solution

À acidité fixée, la différence des potentiels standard formels est

$$U_f^\circ=\Delta E^\circ+\frac{2RT}{F}\ln a_{\mathrm{H^+}}.$$

Dans chacun des réservoirs de volume $\mathcal V_\pm$, le rapport entre espèce chargée et espèce déchargée vaut $It/(F\mathcal V_\pm C_0-It)$ en charge et son inverse en décharge. La tension réversible de Q7 s'écrit donc

$$
\begin{aligned}
P(t)&=\frac{(It)^2}{(F\mathcal V_+ C_0-It)(F\mathcal V_- C_0-It)},\\
U_{\text{ch}}(t)&=U_f^\circ+\frac{RT}{F}\ln P(t),\\
U_{\text{déch}}(t)&=U_f^\circ-\frac{RT}{F}\ln P(t).
\end{aligned}
$$

On se place pour $0<t<F C_0\min(\mathcal V_+,\mathcal V_-)/I$. Le quotient $P(t)$ augmente au cours du temps. La tension **croît en charge et décroît en décharge**, comme sur la figure 5. Pour deux volumes égaux, $P(t)$ est le carré du rapport commun. Les deux tensions réversibles coïncident alors à un même état de charge et valent $U_f^\circ$ à mi-parcours. Les divergences aux extrémités viennent du modèle, qui suppose les deux formes présentes à chaque pôle.

**Suivi de l’état de charge de la batterie par spectrométrie UV-visible**

### Q17
#### Solution

L'atome V a pour configuration $[\mathrm{Ar}]\,3d^3 4s^2$. L'ionisation enlève les deux électrons $4s$ : **$\mathrm{V^{2+}} : [\mathrm{Ar}]\,3d^3$.**

### Q18
#### Solution

| Fragment | $d_{xy}$ | $d_{xz}$ | $d_{yz}$ | $d_{x^2-y^2}$ | $d_{z^2}$ | $s$ |
|---|---|---|---|---|---|---|
| $\Phi_1$ | | | | | | oui |
| $\Phi_2$ | | | | | oui | |
| $\Phi_3$ | | | | oui | | |
| $\Phi_4$ | | | | | | |
| $\Phi_5$ | | | | | | |
| $\Phi_6$ | | | | | | |

La combinaison $\Phi_1$ met les six sites en phase et recouvre $s$.

Dans $\Phi_2$, les sites axiaux sont de phase opposée aux quatre sites équatoriaux, comme dans $d_{z^2}$.

Les phases de $\Phi_3$ sur $x$ et $y$ correspondent à $d_{x^2-y^2}$.

Les orbitales $d_{xy}$, $d_{xz}$ et $d_{yz}$ ont des nœuds sur les axes des ligands.

Les combinaisons $\Phi_4$ à $\Phi_6$ sont impaires par rapport au métal. Leurs recouvrements avec les orbitales métalliques $s$ et $d$, paires, s'annulent.

Le dessin montre deux fois une combinaison impaire suivant $z$ ($\Phi_5$ et $\Phi_6$). Une base complète utilise une combinaison impaire suivant chacun des trois axes. Cette coquille de la figure ne change aucune case du tableau.

### Q19
#### Solution

Les interactions de Q18 donnent trois OM $\sigma$ liantes et trois OM $\sigma^*$ antiliantes. On complète les six étages de la figure 7.

```text
 Énergie croissante                        Électrons
 ↑   ──             σ* à dominante 4s      vide
 │   ──  ──         σ* à dominante 3d      vides
 │   ──  ──  ──     t2g, −13 eV            ↑   ↑   ↑
 │   ──  ──  ──     ligands, −15 eV        ↑↓  ↑↓  ↑↓
 │   ──  ──         σ liantes              ↑↓  ↑↓
 │   ──             σ liante               ↑↓
```

**Configuration du bloc $d$ : $t_{2g}^3(e_g^*)^0$, trois électrons célibataires.** Chaque eau fournit un doublet occupé pour un recouvrement axial avec le métal : c'est le caractère **$\sigma$-donneur**.

### Q20
#### Solution

Lewis représente deux doublets non liants sur O sans les distinguer. Les deux OM occupées les plus hautes sont **inéquivalentes** : l'une, vers $-16$ eV, est dans le plan de l'eau et peut participer aux liaisons O–H ; l'autre, vers $-15$ eV, est essentiellement une orbitale $p$ de O perpendiculaire à ce plan. Lewis donne le compte électronique, non ces symétries et énergies.

### Q21
#### Solution

Plaçons l'eau dans le plan $xz$, avec sa bissectrice suivant M–O. Le doublet dans ce plan ($-16$ eV) est dirigé vers le métal. Il recouvre axialement $4s$ et $3d_{z^2}$, ce qui donne le couplage $\sigma$. Les phases des lobes qui se font face peuvent être choisies de même signe.

Le doublet perpendiculaire au plan de l'eau ($-15$ eV) est de type $p_y$ et se recouvre latéralement avec $3d_{yz}$.

```text
  Couplage σ, dans xz
          4s ou 3d_z² (V)          doublet axial de l'eau
  ───────── V ── (+)  · · · · · ·  (+) ── O ────→ +z

  Couplage π, projection dans yz
           d_yz (V)                p_y (O)
       (−)     (+)  · · · · · ·      (+)
  ───────── V ────────────────────── O ────→ +z
       (+)     (−)  · · · · · ·      (−)
```

Le bloc $\sigma$ se construit comme en Q19 avec l'orbitale axiale réelle de l'eau. Dans le bloc latéral, le diagramme d'interaction pour cette seule eau est le suivant. Les trois colonnes donnent les orbitales initiales et les deux nouvelles OM.

```text
 Énergie ↑     V                  OM résultantes             H₂O
 > −13 eV                         ──  π* (dominante V)
   −13 eV      ──  d_yz
   −15 eV                                                     ──  p_y
 < −15 eV                         ──  π  (dominante eau)
```

Le doublet de l'eau occupe l'OM $\pi$ liante. Dans le bloc métallique, $d_{yz}$ est relevée en $\pi^*$, tandis que $d_{xy}$ et $d_{xz}$ restent inchangées par ce seul couplage latéral.

Si l'on place l'eau dans $yz$, les rôles de $d_{xz}$ et $d_{yz}$ s'échangent.

### Q22
#### Solution

La figure 9 montre deux maxima de V(II), vers **570 nm** et **850 nm**. Avec $E_{\text{photon}}=hc/\lambda$, ils correspondent respectivement à environ $3{,}5\times10^{-19}$ J et $2{,}3\times10^{-19}$ J.

Dans le modèle de Q21, on peut proposer deux transitions $d$–$d$ vers le groupe supérieur $e_g^*$, supposé au-dessus de $\pi^*$.

La bande à **570 nm**, plus énergétique, correspond à une transition depuis $d_{xy}$ ou $d_{xz}$, restées non liantes. Celle à **850 nm** part du niveau $\pi^*$, à dominante $d_{yz}$, relevé par le couplage avec l'eau. L'écart à franchir est alors plus petit.

V(III) est $d^2$ et V(II) est $d^3$. Le diagramme permet de comparer leurs peuplements et de proposer des transitions. Les seules occupations d'un diagramme à niveaux fixés ne permettent pas de prévoir les déplacements des bandes de V(III), vers 400 et 610 nm. Les deux ions peuvent avoir des écarts énergétiques différents, et le schéma d'une seule liaison V–eau reste qualitatif.

### Q23
#### Solution

Avec un blanc soustrait, un trajet optique $\ell$ et les coefficients d'absorption molaires $\varepsilon_j(\lambda)$, la solution négative est entièrement V(III) à l'état déchargé, entièrement V(II) à l'état chargé :

$$\boxed{A_0=\ell\varepsilon_3 C_0}$$

$$\boxed{A_1=\ell\varepsilon_2 C_0}$$

### Q24
#### Solution

Soit $s=c_2/C_0$. Par additivité des absorbances, $A=(1-s)A_0+sA_1$. Pour des compartiments équilibrés, $s$ est le SOC de la batterie, donc

$$\boxed{\mathrm{SOC}=\frac{A-A_0}{A_1-A_0}}.$$

Il faut $A_1\ne A_0$. Si les deux pôles se déséquilibrent, la formule mesure seulement la fraction chargée du pôle négatif, pas nécessairement le minimum des deux fractions.

## Partie II — Synthèse de la (+)-artémisinine

### Q25
#### Solution

Dans la numérotation de la (+)-artémisinine, les carbones tétraédriques portant quatre substituants distincts sont **3, 5a, 6, 8a, 9, 12 et 12a**, soit **sept centres stéréogènes**.

### Q26
#### Solution

En C6, les priorités CIP sont **voie par C5a > voie par C7 > méthyle > H** : les listes au rang suivant sont respectivement $(\mathrm C,\mathrm C,\mathrm H)$, $(\mathrm C,\mathrm H,\mathrm H)$ et $(\mathrm H,\mathrm H,\mathrm H)$ pour les trois carbones.

En C12, les priorités sont **O de la lactone > O du pont éther > C12a > H**. Pour départager les O, le carbone carbonylé rencontré par la première voie présente la liste $(\mathrm O,\mathrm O,\mathrm C)$, contre $(\mathrm O,\mathrm C,\mathrm C)$ par le pont.

Sur la figure 10, H pointe vers l'observateur aux deux centres. En C6, le méthyle est en liaison hachurée et le parcours $1\to2\to3$ est antihoraire sur le dessin. En C12, H est en coin plein et le parcours est horaire. On inverse les deux lectures, d'où **$6R,\ 12S$**.

### Q27
#### Solution

**(+) désigne l'énantiomère dextrogyre** dans les conditions de mesure. La rotation se fait dans le sens horaire quand on regarde vers la source. En polarimétrie, une lumière monochromatique polarisée rectilignement traverse une cuve de longueur $\ell$. On règle l'analyseur avec le solvant, puis avec la solution ; la différence angulaire signée est la rotation $\alpha$. La loi de Biot $\alpha=[\alpha]_\lambda^T\ell c_m$ fournit le pouvoir rotatoire spécifique à température, longueur d'onde et solvant précisés. Le signe ne se déduit pas des descripteurs $R/S$.

### Q28
#### Solution

$\mathrm{C_6H_8O}$ possède trois insaturations. Le carbonyle et la double liaison en expliquent deux. Les deux CH vinyliques et les trois $\mathrm{CH_2}$ du spectre complètent une cétone cyclique conjuguée : **2 est la cyclohex-2-én-1-one**, cycle $\mathrm{C(=O)-CH=CH-CH_2-CH_2-CH_2}$ refermé sur le carbonyle.

### Q29
#### Solution

On numérote le carbone carbonylé C1 et la double liaison C2=C3.

| Signal | Attribution |
|---|---|
| 1, 2,00–2,04 ppm | $\mathrm{CH_2}$ en C5, non directement voisin d'un système $\pi$ |
| 2, 2,32–2,38 ppm | $\mathrm{CH_2}$ allylique en C4 |
| 3, 2,43 ppm | $\mathrm{CH_2}$ en C6, en $\alpha$ du carbonyle ; triplet par les deux H de C5 |
| 4, 6,01 ppm | H vinylique en C2, doublet par H de C3 |
| 5, 7,00 ppm | H vinylique en C3 |

Le signal 5 est dédoublé par H de C2 ($J=10{,}1$ Hz) ; chaque composante est triplée par les deux H de C4 de couplages voisins ($J=4{,}2$ Hz) : **doublet de triplets**.

### Q30
#### Solution

Dans la numérotation **du tableau 1**, la BV présente $|c_4|=0{,}66$ au carbone $\beta$, contre $|c_2|=0{,}56$ au carbone carbonylé. Pour le nucléophile méthylé dans le système au cuivre, cela favorise **l'addition conjuguée 1,4** par rapport à l'addition 1,2.

Le méthyle forme une liaison en $\beta$ ; les électrons $\pi$ se déplacent vers le carbonyle puis vers O. Il se forme **l'énolate métallique de la 3-méthylcyclohexanone**.

Sa forme mésomère carbanionique en $\alpha$ attaque, par substitution, le carbone $\mathrm{CH_2Br}$ du $(E)$-1-bromobut-2-ène.

Le départ de $\mathrm{Br^-}$ donne **3**, une 3-méthylcyclohexanone substituée en C2 par la chaîne $(E)$-$\mathrm{CH_2-CH=CH-CH_3}$.

### Q31
#### Solution

Le cuivre peut recevoir un méthyle du zinc par transmétallation et faciliter son transfert conjugué. **Le ligand chiral $L^*$ rend les deux faces de l'énone non équivalentes lors de ce transfert** : les deux états de transition sont diastéréoisomères. L'addition est énantiosélective ; l'alkylation de l'énolate déjà chiral peut ensuite être diastéréosélective, en favorisant la face opposée au méthyle.

### Q32
#### Solution

Notons $R_v$ le groupe alcényle porté initialement par Li. Le carbone vinylique nucléophile attaque le carbone du DMF :

$$\mathrm{R_vLi+HC(=O)NMe_2\longrightarrow R_vCH(OLi)NMe_2}.$$

Le traitement acide protonne l'alcoolate et permet le départ de la diméthylamine après protonation de l'azote. La reformation de $\mathrm{C=O}$ donne **l'aldéhyde 4, $\mathrm{R_vCHO}$** ; la diméthylamine est protonée en milieu acide.

### Q33
#### Solution

Un solvant protique $\mathrm{ROH}$ consommerait $n$-BuLi par réaction acide-base, donnant du butane et $\mathrm{ROLi}$. Il protonnerait aussi l'alcényllithium en alcène avant l'attaque du DMF. **Le milieu doit rester aprotique et sec jusqu'au piégeage ; le traitement aqueux acide ne vient qu'ensuite.**

### Q34
#### Solution

$$\boxed{\mathrm{CH_3CH_2COOH+SOCl_2\longrightarrow CH_3CH_2COCl+SO_2+HCl}}$$

Le composé 8 de cette séquence est le **chlorure de propanoyle**.

### Q35
#### Solution

Le méthanol attaque le carbonyle du chlorure d'acyle pour former $\mathrm{CH_3CH_2C(Cl)(O^-)(O^+HMe)}$. La reformation de la liaison carbonyle expulse le chlorure. La triéthylamine $\mathrm{N(CH_2CH_3)_3}$ déprotone ensuite l'ester oxonium et fournit **9, le propanoate de méthyle, $\mathrm{CH_3CH_2COOCH_3}$**. Le cation triéthylammonium et l'ion chlorure sont les sous-produits.

### Q36
#### Solution

L'ion diisopropylamidure $\mathrm{[N(iPr)_2]^-}$ arrache un proton en $\alpha$ de 9 et donne de la diisopropylamine. L'énolate obtenu a pour forme oxyanionique $\mathrm{CH_3CH=C(O^-)OMe}$. L'oxygène attaque le silicium de $\mathrm{Cl-Si(iPr)_3}$ avec départ de chlorure. On obtient **5**, $\mathrm{CH_3CH=C(OMe)(O-Si(iPr)_3)}$, et du chlorure de lithium. Chaque carbone de C=C portant deux substituants distincts, 5 existe sous les deux configurations représentées en Q37.

### Q37
#### Solution

On place le méthyle au-dessus de C=C. Les deux dispositions de 5 sont représentées côte à côte.

$$
\begin{array}{ccccc}
\mathrm{CH_3} &&&& \mathrm{OMe}\\
&\backslash&&/&\\
&&\mathrm{C=C}&&\\
&/&&\backslash&\\
\mathrm{H}&&&&\mathrm{O-Si(iPr)_3}\\
&&E&&
\end{array}\qquad
\begin{array}{ccccc}
\mathrm{CH_3} &&&& \mathrm{O-Si(iPr)_3}\\
&\backslash&&/&\\
&&\mathrm{C=C}&&\\
&/&&\backslash&\\
\mathrm{H}&&&&\mathrm{OMe}\\
&&Z&&
\end{array}
$$

La disposition la moins encombrée place $\mathrm{CH_3}$ et $\mathrm{OTIPS}$ de part et d'autre de la double liaison. Les priorités sont $\mathrm{CH_3>H}$ et $\mathrm{OTIPS>OMe}$ (Si prioritaire sur C après l'égalité O/O). **L'isomère $E$ est le plus stable**, majoritaire dans le rapport 3/1.

### Q38
#### Solution

L'énolate est ambident. Une attaque par son carbone en $\alpha$ au lieu de son oxygène donnerait **l'ester $\alpha$-silylé $\mathrm{CH_3CH(Si(iPr)_3)COOMe}$**.

### Q39
#### Solution

Dans le tableau 2, le système $\mathrm{O1=C2-C3=C4}$ de 4 est un hétérodiène. Notons $1',2'$ les carbones de l'alcène 5 ; $2'$ porte OMe et OTIPS. Une **hétéro-Diels–Alder $[4+2]$** peut être examinée dans les deux sens donneur-accepteur :

- HO(4)/BV(5) : aux extrémités, les plus grands modules sont sur C4 ($0{,}56$) et C$2'$ ($0{,}75$) ;
- BV(4)/HO(5) : ils sont sur C4 ($0{,}63$) et C$1'$ ($0{,}77$).

Dans les deux cas, les phases permettent deux recouvrements terminaux simultanément constructifs.

### Q40
#### Solution

| Interaction | Liaisons privilégiées |
|---|---|
| HO(4)/BV(5) | $\mathrm{C4-C2'}$ et $\mathrm{O1-C1'}$ |
| BV(4)/HO(5) | $\mathrm{C4-C1'}$ et $\mathrm{O1-C2'}$ |

Dans 6, le carbone de l'orthoester est lié à **trois oxygènes** : O1 s'est donc lié à C$2'$, qui en portait déjà deux. La seconde orientation est la bonne. **Si la transformation était concertée**, elle correspondrait à une hétéro-Diels–Alder à demande électronique inverse, l'alcène riche 5 étant donneur.

### Q41
#### Solution

$\mathrm{Et_2AlCl}$ se coordonne à O1 de l'énal, ce qui accroît l'électrophilie en $\beta$. La double liaison de 5 attaque par C$1'$ le carbone C4 de l'énal. Par déplacement des liaisons $\pi$, on obtient un **énolate coordonné à Al** du côté de 4 et un **oxocarbénium en C$2'$** du côté de 5. L'oxygène O1 de l'énolate attaque ensuite C$2'$ par voie intramoléculaire. Il se ferme un cycle à six chaînons, avec formation de l'orthoester et libération de l'acide de Lewis. **Les liaisons C–C et O–C sont formées successivement** : un réarrangement conformationnel avant la fermeture explique la perte de stéréospécificité.

### Q42
#### Solution

L'addition sur l'alcène coordonné consomme de l'eau et libère un proton. La réoxydation du palladium consomme le dioxygène.

**A** est l'eau, **B** le proton et **C** le dioxygène.

### Q43
#### Solution

| Étape | Transformation |
|---|---|
| I | Coordination de la liaison $\pi$ de l'alcène à Pd(II) |
| III | $\beta$-élimination d'hydrure, donnant un énol coordonné et une liaison Pd–H |
| IV | Réinsertion de l'énol dans Pd–H, avec Pd sur le carbone hydroxylé |
| V | Élimination réductrice. Le carbonyle et $\mathrm{H^+}$ sont libérés et Pd(II) devient Pd(0) |
| VI | Réoxydation de Pd(0) en Pd(II) par $\mathrm{O_2}$ en milieu acide |

### Q44
#### Solution

L'oxydation de l'alcène et la régénération du catalyseur se somment en

$$\boxed{\mathbf{6}+\tfrac12\,\mathrm{O_2}\longrightarrow\mathbf{7}}.$$

Pour l'alcène terminal du cycle modèle (schéma 2), le bilan est

$$\mathrm{R^3-CH=CH_2}+\tfrac12\,\mathrm{O_2}\longrightarrow\mathrm{R^3-C(=O)-CH_3}.$$

Dans **6**, l'alcène est interne. Si $R$ désigne le reste du squelette de 6, l'oxydation du schéma 1 transforme la chaîne $\mathrm{R-CH_2-CH=CH-CH_3}$ en $\mathrm{R-CH_2-CH_2-C(=O)-CH_3}$ dans **7**.

### Q45
#### Solution

Dans l'autre orientation de l'addition de l'eau, le groupe OH se fixe sur le carbone vinylique le plus proche du squelette cyclique. C'est ce carbone qui devient carbonylé. Avec $R$ défini à la Q44, le produit minoritaire est donc la **cétone de position** qui porte la chaîne

$$\boxed{\mathrm{R-CH_2-C(=O)-CH_2-CH_3}}.$$

Le reste du squelette orthoester est conservé.

### Q46
#### Solution

On part ici du **monocycle de la figure 11**, non du chlorure d'acyle de Q34. Une cascade acido-catalysée possible, avec la numérotation du produit final, est la suivante :

1. Protoner la cétone en C3. L'oxygène terminal de l'hydroperoxyde porté par C12a attaque C3 ; déprotoner. On obtient un peroxyhémicétal cyclique, avec l'enchaînement **C12a–O–O–C3** et un OH en C3.
2. Protoner l'aldéhyde en C12. Le OH de C3 l'attaque intramoléculairement ; après transfert de proton, on a le **pont C3–O–C12** et un OH hémiacétalique en C12.
3. Protoner ce dernier OH et éliminer l'eau. L'oxocarbénium en C12 est piégé par l'oxygène hydroxyle du carboxyle en C10. La déprotonation ferme la **lactone C10(=O)–O–C12** et régénère l'acide.

Les fermetures sur les faces correspondant à 1 donnent la (+)-artémisinine. **La liaison peroxyde O–O est conservée.**

## Bilan

La batterie échange un électron par vanadium transformé : la tension standard de décharge vaut **1,35 V**, la capacité idéale d'un réservoir vaut $F\mathcal V C_0$, et une calibration à deux absorbances extrêmes donne la fraction chargée. En synthèse, trois vérifications fixent l'essentiel de la connectivité : le méthyle entre en $\beta$ de l'énone, le carbone de l'orthoester reçoit un troisième oxygène, et l'hydroperoxyde final se cyclise sans rupture de O–O.
