# Mines-Ponts PSI — Chimie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2021 : 1 h 30, calculatrice et tout dispositif électronique interdits, énoncé de 5 pages en **5 parties indépendantes et 23 questions**, toutes centrées sur l'élément **strontium** :

- **A) Structure électronique (Q1–Q3)** : configurations de Sr et de Ca, stabilité de l'ion $\mathrm{Sr^{2+}}$, schéma de Lewis de l'ion carbonate ;
- **B) Cristallographie (Q4–Q6)** : structure de type fluorine de $\mathrm{SrF_2}$, occupation des sites, coordinences, rayon ionique de $\mathrm{Sr^{2+}}$ ;
- **C) Cinétique (Q7–Q9)** : désintégration $\beta^-$ du strontium 90 (réaction d'ordre 1, demi-vie 30 ans), activité résiduelle de l'accident de Tchernobyl ;
- **D) Thermodynamique du carbonate de strontium (Q10–Q16)** : diagramme de prédominance des espèces du carbone, constante de solubilité $K_s$ à partir des grandeurs thermodynamiques, solubilité dans l'eau pure puis en présence de $\mathrm{CO_2}$ dissous (loi de Henry) ;
- **E) Batterie nucléaire à base d'eau (Q17–Q23)** : montage à trois électrodes, pile à combustible alcaline $\mathrm{H_2/O_2}$ à pH 14, potentiels de Nernst, surtensions, allure des courbes intensité–potentiel, volume de dioxygène consommé.

**Limite de la source** : les documents 1 et 2 (schéma du dispositif nucléaire et schéma de principe de la pile AFC) sont des images non lisibles dans l'extraction texte. Pour Q17 et Q19, la méthode et les conclusions indépendantes de la lecture de la figure sont données ; ce qui exigerait une lecture précise de l'image n'est pas inventé (voir la revue).

## A) Structure électronique

### Q1
#### Solution
Le strontium est à la 5ᵉ ligne et 2ᵉ colonne de la classification : $Z = 38$. Après le cœur $[\mathrm{Kr}]$ (36 électrons), il reste 2 électrons, placés dans la sous-couche $5s$ :

$$\boxed{\mathrm{Sr} : [\mathrm{Kr}]\,5s^2}$$

L'élément situé juste au-dessus est le **calcium** ($Z = 20$, 4ᵉ ligne, 2ᵉ colonne) :

$$\boxed{\mathrm{Ca} : [\mathrm{Ar}]\,4s^2}$$

Le strontium peut se substituer au calcium dans les os parce que les deux éléments appartiennent à la même colonne : même configuration de valence $ns^2$, donc mêmes ions $\mathrm{M^{2+}}$, et rayons ioniques voisins ($\mathrm{Sr^{2+}} \approx 118$ pm, $\mathrm{Ca^{2+}} \approx 100$ pm en coordinence 6). Dans l'os (hydroxyapatite), $\mathrm{Sr^{2+}}$ occupe les sites de $\mathrm{Ca^{2+}}$ à la même charge, et les voies métaboliques du calcium le retiennent dans l'organisme, d'où les troubles osseux observés.

### Q2
#### Solution
L'ionisation $\mathrm{Sr \rightarrow Sr^{2+} + 2e^-}$ arrache les deux électrons $5s$ et laisse le cœur $[\mathrm{Kr}]$, configuration de gaz noble particulièrement stable. Les deux premières énergies d'ionisation sont modérées, tandis que la troisième arracherait un électron au cœur $4p$ plein et coûte beaucoup plus cher : le degré d'oxydation $+2$ est donc quasi exclusif.

$$\boxed{\mathrm{Sr^{2+}} : [\mathrm{Kr}]}$$

### Q3
#### Solution
L'ion carbonate $\mathrm{CO_3^{2-}}$ possède $4 + 3\times 6 + 2 = 24$ électrons de valence, soit 12 doublets. L'atome central est le carbone, entouré de trois oxygènes ; l'octet de chaque atome impose une double liaison $\mathrm{C=O}$ et deux liaisons simples $\mathrm{C-O^-}$, avec trois formes de résonance équivalentes :

```text
     O               O⁻              O⁻
     ‖               |               |
  ⁻O—C—O⁻   ⇄   O═C—O⁻   ⇄   ⁻O—C═O
```

Charges formelles : carbone 0, oxygène doublement lié 0, oxygène simplement lié $-1$ (total $-2$). La structure réelle est l'**hybride de résonance** des trois formes : molécule plane, angles de 120°, trois liaisons $\mathrm{C-O}$ équivalentes, d'ordre $\frac{4}{3}$.

## B) Cristallographie

### Q4
#### Solution
Dans une maille cubique à faces centrées, le nombre de cations vaut $8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ : il y a 4 ions $\mathrm{Sr^{2+}}$ par maille. Un réseau CFC compte **8 sites tétraédriques** par maille. La stœchiométrie $\mathrm{SrF_2}$ exige 8 ions $\mathrm{F^-}$ par maille (2 par $\mathrm{Sr^{2+}}$), et la neutralité $4\times(+2) + 8\times(-1) = 0$ est alors assurée : **les 8 sites tétraédriques sont tous occupés** (les 4 sites octaédriques restent vides).

### Q5
#### Solution
Maille décrite en projection cotée (coordonnées en fractions de l'arête $a$) :

```text
Sr²⁺ (réseau CFC) : coins (0,0,0) et centres de faces
                   (½,½,0), (½,0,½), (0,½,½), + translations du réseau
F⁻ (8 sites tétraédriques) :
   (¼,¼,¼), (¾,¾,¼), (¾,¼,¾), (¼,¾,¾),
   (¾,¾,¾), (¼,¼,¾), (¼,¾,¼), (¾,¼,¼)
```

Chaque $\mathrm{Sr^{2+}}$ (nœud ou centre de face) est entouré de **8 ions $\mathrm{F^-}$** disposés aux sommets d'un cube : coordinence **8**. Réciproquement, chaque $\mathrm{F^-}$ est au centre d'un tétraèdre formé par 4 $\mathrm{Sr^{2+}}$ : coordinence **4**.

### Q6
#### Solution
Le contact $\mathrm{Sr^{2+}}$–$\mathrm{F^-}$ se fait le long de la diagonale du « huitième de cube » : entre le coin $(0,0,0)$ et le site tétraédrique $(\frac{1}{4},\frac{1}{4},\frac{1}{4})$, la distance vaut $\frac{\sqrt{3}}{4}a$. Au contact ionique :

$$r + R = \frac{\sqrt{3}}{4}\,a$$

$$r = \frac{\sqrt{3}\times 576}{4} - 132 = 144\sqrt{3} - 132 \approx 249{,}4 - 132$$

$$\boxed{r \approx 117\ \mathrm{pm}}$$

(valeur cohérente avec le rayon ionique tabulé de $\mathrm{Sr^{2+}}$, ≈ 118 pm).

## C) Cinétique

### Q7
#### Solution
La désintégration $\beta^-$ du strontium 90 ($Z = 38$, donc $90 - 38 = 52$ neutrons) produit l'yttrium 90 ($Z = 39$), un électron et un antineutrino :

$$\boxed{{}^{90}_{38}\mathrm{Sr} \longrightarrow {}^{90}_{39}\mathrm{Y} + {}^{0}_{-1}\mathrm{e}^{-} + \bar{\nu}}$$

(conservation de $A = 90$ et de $Z$ : $38 = 39 - 1$).

### Q8
#### Solution
Désintégration d'ordre 1 : $A(t) = A_0\,e^{-\lambda t}$ avec $\lambda = \frac{\ln 2}{t_{1/2}}$. En 2016, soit $2016 - 1986 = 30$ ans = une demi-vie après l'accident :

$$A(2016) = \frac{A_0}{2} = \frac{8\,000\ \mathrm{TBq}}{2}$$

$$\boxed{A(2016) \approx 4\,000\ \mathrm{TBq} = 4\times 10^{15}\ \mathrm{Bq}}$$

### Q9
#### Solution
On cherche $t$ tel que $A(t) = 8\,000\ \mathrm{Bq} = 8\times 10^3\ \mathrm{Bq}$ :

$$e^{-\lambda t} = \frac{8\times 10^3}{8\times 10^{15}} = 10^{-12}$$

$$\lambda t = 12\ln 10 \approx 12\times 2{,}3 = 27{,}6$$

$$t = \frac{27{,}6}{\lambda} = \frac{27{,}6 \times 30}{\ln 2} \approx \frac{27{,}6\times 30}{0{,}69}$$

$$\boxed{t \approx 1{,}2\times 10^{3}\ \mathrm{ans}}$$

soit une activité ramenée à celle du corps humain vers l'an $1986 + 1200 \approx 3200$ (environ 40 demi-vies).

## D) Thermodynamique du carbonate de strontium

### Q10
#### Solution
À la frontière entre deux espèces acide/base conjuguées, $\mathrm{pH} = \mathrm{p}K_a$. Le diagramme de prédominance, lu dans le sens des pH croissants, est :

```text
pH :   0        6,4         10,4        14
       ├─────────┼────────────┼──────────┤
       CO₂,H₂O    HCO₃⁻        CO₃²⁻
```

- $\mathrm{pH} < 6{,}4$ : $\mathrm{CO_2,H_2O}$ prédomine ;
- $6{,}4 < \mathrm{pH} < 10{,}4$ : $\mathrm{HCO_3^-}$ prédomine ;
- $\mathrm{pH} > 10{,}4$ : $\mathrm{CO_3^{2-}}$ prédomine.

### Q11
#### Solution
Pour $\mathrm{SrCO_3(s) \rightleftharpoons Sr^{2+}(aq) + CO_3^{2-}(aq)}$ :

$$\Delta_r H^\circ = -546 - 677 + 1219 = -4\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_r S^\circ = -33 - 57 - 97 = -187\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = -4\,000 + 298\times 187 \approx +51\,700\ \mathrm{J\cdot mol^{-1}}$$

$$\ln K_s = -\frac{\Delta_r G^\circ}{RT} = -\frac{51\,700}{8{,}3\times 298} \approx -21$$

$$\boxed{K_s = e^{-21} \approx 7{,}6\times 10^{-10}\ \text{à } 298\ \mathrm{K}}$$

(avec l'approximation $\exp(-21) \approx 7{,}6\times 10^{-10}$ fournie par l'énoncé).

### Q12
#### Solution
En eau pure, la dissolution libère autant de $\mathrm{Sr^{2+}}$ que de $\mathrm{CO_3^{2-}}$ : $[\mathrm{Sr^{2+}}] = [\mathrm{CO_3^{2-}}] = s$, et $K_s = s^2$ :

$$s = \sqrt{K_s} = \sqrt{7{,}6\times 10^{-10}}$$

$$\boxed{s \approx 2{,}8\times 10^{-5}\ \mathrm{mol\cdot L^{-1}}}$$

(soit environ $4\times 10^{-3}\ \mathrm{g\cdot L^{-1}}$).

### Q13
#### Solution
Relation de Van't Hoff :

$$\frac{d\ln K_s}{dT} = \frac{\Delta_r H^\circ}{RT^2}$$

Ici $\Delta_r H^\circ = -4\ \mathrm{kJ\cdot mol^{-1}} < 0$ : $K_s$ **décroît** quand la température augmente, donc la solubilité **diminue** si on chauffe (dissolution exothermique, conforme à la loi de Le Chatelier).

### Q14
#### Solution
Loi de Henry pour l'équilibre $\mathrm{CO_2(g) \rightleftharpoons CO_2(aq)}$, de constante $K = 0{,}024$ :

$$[\mathrm{CO_2,H_2O}] = K \times P(\mathrm{CO_2}) = 0{,}024\times 1{,}0$$

$$\boxed{[\mathrm{CO_2,H_2O}] = 2{,}4\times 10^{-2}\ \mathrm{mol\cdot L^{-1}}}$$

### Q15
#### Solution
L'équation $\mathrm{SrCO_3(s) + CO_2,H_2O \rightleftharpoons Sr^{2+} + 2HCO_3^-}$ s'obtient en sommant la dissolution (constante $K_s$) et la réaction $\mathrm{CO_3^{2-} + CO_2,H_2O \rightleftharpoons 2HCO_3^-}$, de constante $\frac{K_{a1}}{K_{a2}} = 10^{10{,}4-6{,}4} = 10^4$ :

$$K' = K_s\times\frac{K_{a1}}{K_{a2}} = 7{,}6\times 10^{-10}\times 10^4$$

$$\boxed{K' = 7{,}6\times 10^{-6}}$$

À l'équilibre, $[\mathrm{Sr^{2+}}] = s'$ et $[\mathrm{HCO_3^-}] = 2s'$, d'où :

$$K' = \frac{[\mathrm{Sr^{2+}}]\,[\mathrm{HCO_3^-}]^2}{[\mathrm{CO_2,H_2O}]} = \frac{4s'^3}{[\mathrm{CO_2,H_2O}]}$$

### Q16
#### Solution
Avec $[\mathrm{CO_2,H_2O}] = 2{,}4\times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$ :

$$s'^3 = \frac{K'\,[\mathrm{CO_2,H_2O}]}{4} = \frac{7{,}6\times 10^{-6}\times 2{,}4\times 10^{-2}}{4} = 4{,}56\times 10^{-8}$$

$$\boxed{s' \approx 3{,}6\times 10^{-3}\ \mathrm{mol\cdot L^{-1}}}$$

**Commentaire** : $s' \approx 130\,s$ — le carbonate de strontium est environ 130 fois plus soluble en eau saturée de $\mathrm{CO_2}$ qu'en eau pure. Le $\mathrm{CO_2}$ dissous acidifie le milieu et convertit $\mathrm{CO_3^{2-}}$ en $\mathrm{HCO_3^-}$, ce qui déplace l'équilibre de dissolution vers la droite (principe de Le Chatelier).

## E) Une batterie nucléaire à base d'eau

### Q17
#### Solution
Le document 1 est un **montage à trois électrodes** relié à un potentiostat, dans l'électrolyte KOH 1 M :

- **ET** (électrode de travail, $\mathrm{TiO_2}$ nanostructuré recouvert de platine) : c'est l'électrode dont on trace la courbe intensité–potentiel. Le potentiostat impose son potentiel par rapport à ER, en balayant lentement cette différence de potentiel ; le courant stationnaire $j = I/S$ qui traverse ET (et CE) est mesuré à chaque pas ;
- **CE** (contre-électrode, ou électrode auxiliaire) : elle assure le passage du courant et ferme le circuit électrique ;
- **ER** (électrode de référence) : potentiel fixe et stable, parcourue par un courant quasi nul, elle sert de référence pour mesurer et imposer le potentiel de ET.

La source de $\mathrm{^{90}Sr}$ irradie la solution : la radiolyse de l'eau y produit des électrons solvatés $e^-_{aq}$, du $\mathrm{H_2}$, du $\mathrm{H_2O_2}$ et des radicaux ; l'électrode plasmonique collecte les électrons, d'où le courant mesuré.

### Q18
#### Solution
En milieu alcalin (pH = 14) :

- **anode** (oxydation de $\mathrm{H_2}$) : $\mathrm{H_2(g) + 2OH^- \rightarrow 2H_2O + 2e^-}$ ;
- **cathode** (réduction de $\mathrm{O_2}$) : $\mathrm{O_2(g) + 2H_2O + 4e^- \rightarrow 4OH^-}$ ;
- **bilan** :

$$\boxed{\mathrm{2H_2(g) + O_2(g) \longrightarrow 2H_2O(l)}}$$

### Q19
#### Solution
Les espèces 1 à 4 du document 2 sont les deux gaz réactifs $\mathrm{H_2}$ et $\mathrm{O_2}$, l'eau $\mathrm{H_2O}$ formée et les ions $\mathrm{OH^-}$ de l'électrolyte alcalin (la numérotation exacte se lit sur la figure, image non lisible dans l'extraction texte ; la méthode consiste à repérer les deux entrées de gaz et l'électrolyte au centre du schéma).

L'électrode alimentée en **dihydrogène** est l'**anode** (pôle $-$, siège de l'oxydation) ; celle alimentée en **dioxygène** est la **cathode** (pôle $+$, siège de la réduction) : **a = anode, b = cathode** dans la lecture usuelle du schéma.

### Q20
#### Solution
Couple $\mathrm{O_2/H_2O}$ : $\mathrm{O_2 + 4H^+ + 4e^- \rightleftharpoons 2H_2O}$, d'où, à $P(\mathrm{O_2}) = 1$ bar :

$$E_c = E^\circ(\mathrm{O_2/H_2O}) - \frac{0{,}06}{4}\log\frac{1}{[\mathrm{H^+}]^4} = 1{,}23 - 0{,}06\,\mathrm{pH}$$

$$E_c(\mathrm{pH}=14) = 1{,}23 - 0{,}84 = 0{,}39\ \mathrm{V}$$

Couple $\mathrm{H^+/H_2}$, à $P(\mathrm{H_2}) = 1$ bar :

$$E_a = 0{,}00 - 0{,}06\,\mathrm{pH} = -0{,}84\ \mathrm{V}$$

Force électromotrice théorique :

$$\boxed{E = E_c - E_a = 0{,}39 - (-0{,}84) = 1{,}23\ \mathrm{V}}$$

Elle est en réalité plus faible à cause des **surtensions** (surtout d'activation : 0,5 V pour $\mathrm{O_2/H_2O}$ et 0,1 V pour $\mathrm{H^+/H_2}$ sur platine), de la **chute ohmique** (électrolyte, électrodes, contacts) et des **surtensions de concentration** (transport des gaz dissous vers les électrodes).

### Q21
#### Solution
Allure des courbes intensité–potentiel de la pile :

```text
E (V)
 0,39 ─┬─ cathode : surtension d'activation (−0,5 V) puis plateau de diffusion de O₂
       │
       │   pile : U(j) = E_cathode(j) − E_anode(j)
       │   1,23 V à j = 0 → ≈ 0,63 V en charge → 0 V en court-circuit
       │
−0,84 ─┴─ anode : surtension (+0,1 V) puis plateau de diffusion de H₂
       └────────────→ j
```

Potentiels caractéristiques : $E_c(j=0) = 0{,}39$ V, $E_a(j=0) = -0{,}84$ V, f.é.m. $1{,}23$ V ; en fonctionnement avec les surtensions données, $U \approx 1{,}23 - 0{,}5 - 0{,}1 \approx 0{,}63$ V, puis la tension chute vers 0 aux courants limites (diffusion des gaz).

### Q22
#### Solution
La tension à vide est la f.é.m. à courant nul :

$$\boxed{U_0 = E = 1{,}23\ \mathrm{V}}$$

**Commentaire** : cette valeur ne dépend pas du pH (les deux couples se décalent ensemble de $-0{,}06$ V par unité de pH) ; c'est la f.é.m. standard de la pile hydrogène–oxygène. En pratique, la tension à vide mesurée est inférieure (≈ 1,0 V) : même à courant nul, des potentiels mixtes (courants d'échange locaux, diffusion de $\mathrm{H_2}$ à travers la membrane) activent partiellement les surtensions.

### Q23
#### Solution
Charge débitée par le pacemaker en 8 ans :

$$Q = I\times t = 20\times 10^{-6}\times 8\times 365\times 24\times 3600 \approx 5{,}0\times 10^{3}\ \mathrm{C}$$

Quantité d'électrons échangés :

$$n_e = \frac{Q}{F} = \frac{5{,}0\times 10^{3}}{96\,500} \approx 5{,}2\times 10^{-2}\ \mathrm{mol}$$

À la cathode, $\mathrm{O_2 + 2H_2O + 4e^- \rightarrow 4OH^-}$ : il faut 4 mol d'électrons par mole de $\mathrm{O_2}$ :

$$n(\mathrm{O_2}) = \frac{n_e}{4} \approx 1{,}3\times 10^{-2}\ \mathrm{mol}$$

Volume de dioxygène (volume molaire $V_m = 25\ \mathrm{L\cdot mol^{-1}}$) :

$$V(\mathrm{O_2}) = n(\mathrm{O_2})\,V_m \approx 1{,}3\times 10^{-2}\times 25$$

$$\boxed{V(\mathrm{O_2}) \approx 0{,}33\ \mathrm{L}}$$

(Le rendement de 50 % de la pile joue sur l'énergie délivrée, pas sur le bilan électronique à courant imposé.)

## Bilan

- **A (structure électronique)** : $\mathrm{Sr} = [\mathrm{Kr}]\,5s^2$ et $\mathrm{Ca} = [\mathrm{Ar}]\,4s^2$ ; substitution Sr/Ca dans l'os par valence $ns^2$ commune et rayons ioniques voisins ; $\mathrm{Sr^{2+}} = [\mathrm{Kr}]$ (coeur de gaz noble) ; $\mathrm{CO_3^{2-}}$ : 3 formes de résonance, liaisons C–O d'ordre $\frac{4}{3}$.
- **B (cristallographie)** : structure fluorine — 4 $\mathrm{Sr^{2+}}$ (CFC) et 8 $\mathrm{F^-}$ (tous les sites tétraédriques) par maille ; coordinences 8 (Sr) et 4 (F) ; $r(\mathrm{Sr^{2+}}) = \frac{\sqrt{3}}{4}a - R \approx 117$ pm.
- **C (cinétique)** : ${}^{90}\mathrm{Sr} \rightarrow {}^{90}\mathrm{Y} + e^- + \bar{\nu}$ ; loi $A = A_0 e^{-\lambda t}$, $\lambda = \ln 2/t_{1/2}$ ; $A(2016) \approx 4\,000$ TBq ; $A = 8\,000$ Bq au bout d'environ $1{,}2\times 10^{3}$ ans.
- **D (thermodynamique)** : frontières du diagramme de prédominance à pH = 6,4 et 10,4 ; $\Delta_r G^\circ \approx +51{,}7\ \mathrm{kJ\cdot mol^{-1}}$ donc $K_s = e^{-21} \approx 7{,}6\times 10^{-10}$ ; $s = \sqrt{K_s} \approx 2{,}8\times 10^{-5}\ \mathrm{mol\cdot L^{-1}}$ ; dissolution exothermique ($\Delta_r H^\circ < 0$, Van't Hoff) ; loi de Henry $[\mathrm{CO_2}] = 0{,}024\ \mathrm{mol\cdot L^{-1}}$ à 1 bar ; $K' = K_s\,K_{a1}/K_{a2} = 7{,}6\times 10^{-6}$ et $s' = (K'[\mathrm{CO_2}]/4)^{1/3} \approx 3{,}6\times 10^{-3}\ \mathrm{mol\cdot L^{-1}}$, soit ≈ 130 fois la solubilité en eau pure.
- **E (électrochimie)** : montage à 3 électrodes (ET = travail, CE = contre-électrode, ER = référence) ; AFC alcaline : anode $\mathrm{H_2 + 2OH^- \rightarrow 2H_2O + 2e^-}$, cathode $\mathrm{O_2 + 2H_2O + 4e^- \rightarrow 4OH^-}$ ; à pH 14 : $E_c = 0{,}39$ V, $E_a = -0{,}84$ V, f.é.m. = 1,23 V ; avec les surtensions platine (0,5 V et 0,1 V), $U \approx 0{,}63$ V en charge ; $V(\mathrm{O_2}) \approx 0{,}33$ L pour 20 µA pendant 8 ans.
- **Limites** : documents 1 et 2 en images non lisibles → Q17 et Q19 traitées par la méthode, sans inventer la numérotation des espèces de la figure (voir revue).
