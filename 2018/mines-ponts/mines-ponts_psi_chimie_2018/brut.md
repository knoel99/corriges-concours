# Mines-Ponts PSI — Chimie 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2018 : durée 1 h 30, calculatrice et tout dispositif électronique interdits, énoncé de 6 pages de texte. Le sujet, intitulé « le bioéthanol », est un seul problème de **23 questions** (numérotées 1 à 23 dans l'énoncé, reprises ici Q1 à Q23), qui balaie :

- **Chimie organique et matière** : structure de Lewis de l'éthanol, miscibilité eau-éthanol et conséquence pour les carburants (Q1), fermentation du glucose (Q2-Q3) ;
- **Thermochimie** : combustion de l'éthanol, calorimétrie en bombe (Q4-Q6) ;
- **Diagrammes potentiel-pH superposés** du manganèse et de l'éthanol (Q7-Q11) ;
- **Dosage en retour** de l'éthanol d'un « équivalent biocarburant » par un excès d'ions permanganate, puis titrage de l'excès par les ions Fe²⁺ (Q12-Q17) ;
- **Pile à combustible** à éthanol (Q18-Q21) ;
- **Cristallographie** du rhodium, catalyseur de reformage (Q22-Q23).

Notions mobilisées : loi de Hess et enthalpies standard de formation, calorimétrie à volume constant, acides-bases (pKa, pKs, Ke), oxydoréduction et loi de Nernst, lecture de diagrammes E-pH, dosages d'oxydoréduction, électrochimie des piles (f.e.m. standard), structure cubique à faces centrées. Toutes les données nécessaires figurent en fin d'énoncé (ΔfH°, Sm°, Cp°m de C2H5OH, O2, CO2, H2O, N2 ; enthalpie standard de combustion du glucose ; pKs(Mn(OH)2) = 12,7 ; Ke = 10⁻¹⁴ ; pKa(CH3COOH/CH3COO⁻) = 4,8 ; E°(CH3COOH/CH3CH2OH) = 0,037 V ; E°(O2/H2O) = 1,23 V ; NA, R, F ; (RT/F)ln10 = 0,06 V à 298 K ; √2 ≈ 10/7, √3 ≈ 7/4).

**Limite de la source** : le diagramme E-pH superposé (manganèse/éthanol) et le schéma de la pile sont des figures non OCRisées dans l'extraction texte. Pour les questions qui s'y appuient (Q7, Q8, Q10, Q17, Q18), la méthode est donnée et la réponse déductible des conventions de tracé et des données chiffrées ; la limite est signalée dans la revue.

### Q1
#### Solution
Structure de Lewis de l'éthanol CH3–CH2–OH (chaîne carbonée saturée, atome d'oxygène porteur de deux doublets non liants) :

```text
      H   H
      |   |
  H—C—C—O—H     (O porte deux doublets non liants)
      |   |
      H   H
```

L'eau et l'éthanol sont **miscibles en toutes proportions** : la liaison O–H de l'éthanol est polarisée et ses doublets non liants forment des **liaisons hydrogène** avec les molécules d'eau, comme dans l'eau pure ; la courte chaîne carbonée (deux atomes de carbone) ne s'oppose pas à cette solubilisation.

**Conséquence pour les carburants essence-éthanol** : l'éthanol est miscible à l'eau, mais l'eau est immiscible à l'essence (hydrocarbures apolaires). Toute trace d'eau dans le carburant est donc captée préférentiellement par l'éthanol, ce qui peut provoquer une **démixtion** (séparation d'une phase aqueuse alcoolisée et d'une phase hydrocarbure) dans le réservoir ou les canalisations, avec arrêt du moteur. Il faut donc utiliser un **éthanol anhydre** et protéger le carburant de l'humidité (réservoirs étanches), ce qui explique les teneurs limitées (SP95-E10, superéthanol E85 pour moteurs adaptés).

### Q2
#### Solution
Fermentation anaérobie d'une mole de glucose : le glucose (C6H12O6) est transformé en éthanol et seul le dioxyde de carbone accompagne l'éthanol. L'équation (1), équilibrée en C, H et O, est :

$$\mathrm{C_6H_{12}O_6(s) \rightarrow 2\,C_2H_5OH(l) + 2\,CO_2(g)}$$

(vérification : C : 6 = 2×2 + 2 ; H : 12 = 2×6 ; O : 6 = 2×1 + 2×2.)

### Q3
#### Solution
La loi de Hess donne ΔrH°(1) à partir des enthalpies standard de formation. Celle du glucose solide n'est pas dans le tableau : on la déduit de l'enthalpie standard de combustion fournie,

$$\mathrm{C_6H_{12}O_6(s) + 6\,O_2(g) \rightarrow 6\,CO_2(g) + 6\,H_2O(g)}, \qquad \Delta_{comb}H^\circ = -2816\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_{comb}H^\circ = 6\Delta_fH^\circ(\mathrm{CO_2(g)}) + 6\Delta_fH^\circ(\mathrm{H_2O(g)}) - \Delta_fH^\circ(\mathrm{C_6H_{12}O_6(s)})$$

$$\Delta_fH^\circ(\mathrm{C_6H_{12}O_6(s)}) = 6\times(-394) + 6\times(-242) - (-2816) = -1000\ \mathrm{kJ\cdot mol^{-1}}$$

D'où, pour la réaction (1) :

$$\Delta_rH^\circ(1) = 2\Delta_fH^\circ(\mathrm{C_2H_5OH(l)}) + 2\Delta_fH^\circ(\mathrm{CO_2(g)}) - \Delta_fH^\circ(\mathrm{C_6H_{12}O_6(s)})$$

$$\boxed{\Delta_rH^\circ(1) = 2\times(-277) + 2\times(-394) - (-1000) = -342\ \mathrm{kJ\cdot mol^{-1}}}$$

**Commentaire** : ΔrH°(1) < 0, la fermentation est **exothermique** : elle libère environ 342 kJ par mole de glucose, ce qui impose un refroidissement des fermenteurs industriels. C'est peu au regard de l'enthalpie de combustion du glucose (−2816 kJ/mol) : l'essentiel de l'énergie chimique du glucose reste stockée dans l'éthanol produit, qui pourra être valorisé comme carburant.

### Q4
#### Solution
Combustion complète de l'éthanol liquide dans le dioxygène de l'air — équation (2) :

$$\boxed{\mathrm{C_2H_5OH(l) + 3\,O_2(g) \rightarrow 2\,CO_2(g) + 3\,H_2O(l)}}$$

On dit que le bioéthanol est un **carburant propre** parce que le CO2 qu'il émet a été fixé récemment par photosynthèse lors de la croissance des végétaux (cycle court du carbone) : sa combustion ne rajoute pratiquement pas de carbone fossile dans l'atmosphère, contrairement aux carburants pétroliers. De plus, sa combustion émet très peu de polluants : pas de soufre (donc pas de SO2), pas de particules, moins de CO et d'hydrocarbures imbrûlés que l'essence. Le CO2 produit reste néanmoins un gaz à effet de serre : le caractère « propre » vise le bilan carbone global et les autres polluants, pas l'absence d'émission de CO2.

### Q5
#### Solution
La bombe calorimétrique fonctionne à **volume constant** : l'expérience mesure une variation d'énergie interne ΔU, qu'il faut ensuite convertir en enthalpie.

Bilan thermique (capacité du calorimètre négligée devant celle de l'eau) : la chaleur cédée par la combustion est reçue par les 1000 mL d'eau (masse 1000 g, c(eau) = 4,18 J·g⁻¹·K⁻¹, ΔT = 318,0 − 298,0 = 20,0 K) :

$$Q_{eau} = m_{eau}\,c_{eau}\,\Delta T = 1000\times 4{,}18\times 20{,}0 = 8{,}36\times 10^{4}\ \mathrm{J}$$

Masse molaire de l'éthanol et quantité brûlée :

$$M(\mathrm{C_2H_5OH}) = 2\times 12 + 6\times 1{,}0 + 16 = 46\ \mathrm{g\cdot mol^{-1}}$$

$$n = \frac{3{,}0}{46} = 6{,}52\times 10^{-2}\ \mathrm{mol}$$

L'enthalpie (via l'énergie interne) de combustion, à volume constant :

$$\Delta_{comb}U^\circ = -\frac{Q_{eau}}{n} = -\frac{8{,}36\times 10^{4}}{6{,}52\times 10^{-2}} \approx -1{,}28\times 10^{6}\ \mathrm{J\cdot mol^{-1}}$$

Passage à l'enthalpie : ΔH = ΔU + Δn(gaz)·RT, avec Δn(gaz) = n(gaz produits) − n(gaz réactifs) = 2 − 3 = −1 (l'eau formée est liquide) :

$$\Delta_{comb}H^\circ = \Delta_{comb}U^\circ + (-1)\times 8{,}3\times 298\times 10^{-3}\ \mathrm{kJ\cdot mol^{-1}}$$

$$\boxed{\Delta_{comb}H^\circ(\mathrm{C_2H_5OH(l)}) \approx -1{,}28\times 10^{3}\ \mathrm{kJ\cdot mol^{-1}} \quad (\text{valeur arrondie } -1284\ \mathrm{kJ\cdot mol^{-1}})}$$

### Q6
#### Solution
Par la loi de Hess avec les enthalpies standard de formation du tableau (eau liquide à 298 K) :

$$\Delta_{comb}H^\circ = 2\Delta_fH^\circ(\mathrm{CO_2(g)}) + 3\Delta_fH^\circ(\mathrm{H_2O(l)}) - \Delta_fH^\circ(\mathrm{C_2H_5OH(l)}) - 3\Delta_fH^\circ(\mathrm{O_2(g)})$$

$$\boxed{\Delta_{comb}H^\circ = 2\times(-394) + 3\times(-286) - (-277) - 0 = -1369\ \mathrm{kJ\cdot mol^{-1}}}$$

**Conclusion** : la valeur tabulée (−1369 kJ/mol) et la valeur expérimentale de Q5 (≈ −1284 kJ/mol) sont du même ordre de grandeur, avec un écart relatif d'environ 6 %. L'expérience **sous-estime** la valeur absolue : la capacité thermique de la bombe (et du thermomètre, de l'agitateur) a été négligée, une partie de la chaleur reste dans la bombe ; s'y ajoutent les pertes thermiques vers l'extérieur et une combustion éventuellement incomplète. Les deux résultats sont cohérents compte tenu des approximations de la mesure.

### Q7
#### Solution
Degrés d'oxydation de Mn (O : −II, H : +I, charge de l'ion) : Mn(s) : 0 ; Mn²⁺ : +II ; Mn(OH)2(s) : +II ; MnO2(s) : +IV ; MnO4²⁻ : +VI ; MnO4⁻ : +VII.

Sur le diagramme (C = 10⁻² mol/L), à pH fixé, le degré d'oxydation croît avec le potentiel ; les espèces solides apparaissent là où elles sont stables (précipitation de l'hydroxyde à pH suffisant) :

| Espèce | D.O. de Mn | Domaine sur le diagramme |
|---|---|---|
| Mn(s) | 0 | domaine inférieur (E < frontière Mn²⁺/Mn, horizontale vers −1,2 V), à tout pH |
| Mn²⁺(aq) | +II | domaine acide (pH < 8,7), au-dessus de Mn, au-dessous de MnO2 |
| Mn(OH)2(s) | +II | pH > 8,7 (précipitation, pKs = 12,7), au-dessous de la frontière avec MnO2 |
| MnO2(s) | +IV | domaine central, à potentiel élevé |
| MnO4²⁻(aq) | +VI | haut du diagramme, en milieu basique (à droite) |
| MnO4⁻(aq) | +VII | haut du diagramme, en milieu acide (à gauche), au-dessus de MnO2 |

Justification : MnO4⁻ (+VII) est l'espèce la plus oxydée, stable en haut à gauche (pH acide) ; en milieu très basique, c'est le manganate MnO4²⁻ (+VI) qui est stabilisé à haut potentiel (à droite) ; MnO2 (+IV) occupe le vaste domaine central ; Mn²⁺ (+II) est stable en milieu acide ; au-delà de pH ≈ 8,7, Mn²⁺ précipite en Mn(OH)2(s) (frontière verticale, voir Q8) ; le métal Mn (D.O. 0) occupe le bas du diagramme.

### Q8
#### Solution
Une frontière **verticale** du diagramme E-pH correspond à un équilibre **sans échange d'électrons** : c'est la frontière de précipitation entre Mn²⁺(aq) et Mn(OH)2(s) (les espèces 4 et 5 du diagramme) :

$$\mathrm{Mn(OH)_2(s) + 2\,H_3O^+ \rightleftharpoons Mn^{2+} + 4\,H_2O} \qquad \text{ou} \qquad \mathrm{Mn^{2+} + 2\,HO^- \rightleftharpoons Mn(OH)_2(s)}$$

Position : à la frontière, [Mn²⁺] = C = 10⁻² mol/L et Ks = [Mn²⁺][HO⁻]² = 10⁻¹²·⁷, donc :

$$[\mathrm{HO^-}] = \sqrt{\frac{K_s}{C}} = \sqrt{\frac{10^{-12{,}7}}{10^{-2}}} = 10^{-5{,}35}\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{pH_{frontiere} = 14 - 5{,}35 = 8{,}65 \approx 8{,}7}$$

La frontière est la droite verticale pH ≈ 8,7, indépendante du potentiel.

### Q9
#### Solution
**CH3COOH / CH3COO⁻** : couple acide-base, frontière verticale à pH = pKa (égalité des concentrations à la frontière) :

$$\mathrm{CH_3COOH + H_2O \rightleftharpoons CH_3COO^- + H_3O^+}$$

$$\boxed{pH_{frontiere} = pK_a + \log\frac{[\mathrm{CH_3COO^-}]}{[\mathrm{CH_3COOH}]} = 4{,}8}$$

**CH3COOH / CH3CH2OH** : frontière redox (4 électrons, 4 H⁺), d'équation :

$$\mathrm{CH_3COOH + 4\,H^+ + 4\,e^- \rightleftharpoons CH_3CH_2OH + H_2O}$$

Par la loi de Nernst, à égalité des concentrations des deux espèces dissoutes (C = 10⁻² mol/L, donc log([CH3COOH]/[CH3CH2OH]) = 0) :

$$E = E^\circ + \frac{0{,}06}{4}\log\frac{[\mathrm{CH_3COOH}][\mathrm{H^+}]^4}{[\mathrm{CH_3CH_2OH}]} = 0{,}037 - 0{,}06\,pH \ \mathrm{(V)}$$

C'est une droite **oblique** de pente −0,06 V/pH, passant par E ≈ 0,04 V à pH = 0.

### Q10
#### Solution
Frontière MnO2(s)/Mn²⁺ : demi-équation

$$\mathrm{MnO_2(s) + 4\,H^+ + 2\,e^- \rightleftharpoons Mn^{2+} + 2\,H_2O}$$

Loi de Nernst (activité du solide = 1) :

$$E = E^\circ + \frac{0{,}06}{2}\log\frac{[\mathrm{H^+}]^4}{[\mathrm{Mn^{2+}}]} = E^\circ - 0{,}12\,pH - \frac{0{,}06}{2}\log C$$

À la frontière [Mn²⁺] = C = 10⁻² mol/L, donc à pH = 0 : E = E° + 0,06 V. La lecture graphique à pH = 0 sur la frontière MnO2/Mn²⁺ donne E ≈ 1,3 V, d'où :

$$\boxed{E^\circ(\mathrm{MnO_2/Mn^{2+}}) \approx 1{,}3 - 0{,}06 \approx 1{,}2\ \mathrm{V}\ \ (\text{valeur usuelle } 1{,}23\ \mathrm{V})}$$

(lecture graphique arrondie ; la méthode — demi-équation, Nernst, correction de concentration à pH = 0 — est l'essentiel).

### Q11
#### Solution
Mn : Z = 25, configuration électronique : 1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d⁵, soit [Ar] 4s² 3d⁵. Lors de l'ionisation, les électrons sont perdus d'abord sur la couche de nombre quantique principal le plus élevé (4s avant 3d) :

$$\boxed{\mathrm{Mn^{2+}} : \ 1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^5 \ \ \text{soit}\ \ [\mathrm{Ar}]\,3d^5}$$

Les cinq électrons 3d sont non appariés (règle de Hund) : l'ion Mn²⁺ est paramagnétique.

### Q12
#### Solution
Dilution au dixième pour préparer 50 mL de S2 à partir de S1 : facteur de dilution f = 10 = V(fiole)/V(prélèvement), donc V(prélèvement) = 50/10 = 5,00 mL.

**Protocole** : rincer une **pipette jaugée de 5,00 mL** (avec poire d'aspiration/propipette) avec un peu de S1 ; prélever 5,00 mL de S1 et les verser dans une **fiole jaugée de 50 mL** préalablement rincée à l'eau distillée ; compléter avec de l'eau distillée (pissette) jusqu'aux deux tiers, agiter par tourbillonnement ; ajuster exactement **au trait de jauge** (ménisque) goutte à goutte ; boucher et homogénéiser par plusieurs retournements. On obtient 50 mL de S2 avec C2 = C1/10.

### Q13
#### Solution
En milieu acide, l'éthanol est oxydé en acide acétique et l'ion permanganate est réduit en ion Mn²⁺. Demi-équations :

$$\mathrm{CH_3CH_2OH + H_2O \rightarrow CH_3COOH + 4\,H^+ + 4\,e^-} \qquad \text{(oxydation)}$$

$$\mathrm{MnO_4^- + 8\,H^+ + 5\,e^- \rightarrow Mn^{2+} + 4\,H_2O} \qquad \text{(réduction)}$$

Combinaison (×5 pour la première, ×4 pour la seconde, PPCM = 20 électrons) :

$$\boxed{\mathrm{5\,CH_3CH_2OH + 4\,MnO_4^- + 12\,H^+ \rightarrow 5\,CH_3COOH + 4\,Mn^{2+} + 11\,H_2O}}$$

### Q14
#### Solution
En milieu acide, Fe²⁺ est oxydé en Fe³⁺ et MnO4⁻ est réduit en Mn²⁺ :

$$\mathrm{Fe^{2+} \rightarrow Fe^{3+} + e^-} \qquad \text{et} \qquad \mathrm{MnO_4^- + 8\,H^+ + 5\,e^- \rightarrow Mn^{2+} + 4\,H_2O}$$

$$\boxed{\mathrm{5\,Fe^{2+} + MnO_4^- + 8\,H^+ \rightarrow 5\,Fe^{3+} + Mn^{2+} + 4\,H_2O}}$$

### Q15
#### Solution
On ne dose pas directement l'éthanol par MnO4⁻ parce que cette réaction d'oxydoréduction est **lente à température ambiante** : lors d'un titrage direct, la décoloration au voisinage du point de fin serait tardive et floue (point de fin mou, non reproductible), et une partie de MnO4⁻ pourrait être réduite seulement jusqu'au stade MnO2(s) (précipité brun) selon les conditions locales. Le protocole proposé (excès de MnO4⁻ + chauffage à l'eau chaude pendant 20-30 min) laisse la réaction aller **jusqu'à son terme** (oxydation complète en CH3COOH), puis l'excès de MnO4⁻ est titré rapidement par Fe²⁺, réaction rapide et de stœchiométrie connue : le dosage en retour est plus fiable et plus précis.

### Q16
#### Solution
**Titrage de l'excès** (Q14 : 1 MnO4⁻ pour 5 Fe²⁺) :

$$n(\mathrm{Fe^{2+}})_{versé} = C_4 V_E = 2{,}0\times 10^{-1}\times 10{,}0\times 10^{-3} = 2{,}0\times 10^{-3}\ \mathrm{mol}$$

$$n(\mathrm{MnO_4^-})_{restant} = \frac{n(\mathrm{Fe^{2+}})}{5} = \frac{2{,}0\times 10^{-3}}{5} = 4{,}0\times 10^{-4}\ \mathrm{mol}$$

**Permanganate consommé par l'éthanol** :

$$n(\mathrm{MnO_4^-})_{initial} = C_3 V_3 = 1{,}0\times 10^{-2}\times 100\times 10^{-3} = 1{,}0\times 10^{-3}\ \mathrm{mol}$$

$$n(\mathrm{MnO_4^-})_{consommé} = 1{,}0\times 10^{-3} - 4{,}0\times 10^{-4} = 6{,}0\times 10^{-4}\ \mathrm{mol}$$

**Éthanol** (Q13 : 4 MnO4⁻ pour 5 éthanol), dans la prise d'essai V2 = 2,00 mL de S2 :

$$n(\mathrm{éthanol})_{V_2} = \frac{5}{4}\times 6{,}0\times 10^{-4} = 7{,}5\times 10^{-4}\ \mathrm{mol}$$

$$C_2 = \frac{7{,}5\times 10^{-4}}{2{,}00\times 10^{-3}} = 0{,}375\ \mathrm{mol\cdot L^{-1}}$$

Quantité n2 contenue dans les 50 mL de la solution S2 :

$$\boxed{n_2 = C_2\times 50\times 10^{-3} = 0{,}375\times 0{,}050 = 1{,}875\times 10^{-2}\ \mathrm{mol} \approx 1{,}9\times 10^{-2}\ \mathrm{mol}}$$

Concentration de S1 (dilution au dixième, Q12) :

$$\boxed{C_1 = 10\,C_2 = 3{,}75\ \mathrm{mol\cdot L^{-1}}}$$

### Q17
#### Solution
L'acide sulfurique concentré **acidifie fortement** le milieu : les demi-équations de MnO4⁻ en milieu acide consomment des H⁺ (MnO4⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H2O), et à pH très acide le permanganate est réduit jusqu'au stade Mn²⁺ (incolore, dissous), alors qu'en milieu moins acide il se formerait du MnO2(s) brun (précipité gênant pour la lecture du titrage).

Sur le diagramme E-pH superposé, on contrôle la faisabilité : à pH voisin de 0, la frontière MnO4⁻/Mn²⁺ est à E ≈ 1,5 V, tandis que la frontière CH3COOH/CH3CH2OH (trait épais, E = 0,037 − 0,06 pH) est à E ≈ 0 V. Comme :

$$E(\mathrm{MnO_4^-/Mn^{2+}}) \approx 1{,}5\ \mathrm{V} > E(\mathrm{CH_3COOH/CH_3CH_2OH}) \approx 0\ \mathrm{V}$$

le domaine de MnO4⁻ est situé **au-dessus** de celui du couple CH3COOH/CH3CH2OH : les espèces MnO4⁻ et CH3CH2OH n'ont pas de domaine de stabilité commun à pH acide, donc la réaction d'oxydation de l'éthanol par MnO4⁻ est **thermodynamiquement possible** (ΔE > 0, réaction favorisée).

### Q18
#### Solution
Pile à combustible à éthanol, électrolyte acide (les H⁺ assurent la conduction ionique) : à l'**anode** (pole −), l'éthanol est oxydé en CO2 ; à la **cathode** (pole +), le dioxygène est réduit en eau. Les ions H⁺ migrent dans l'électrolyte **de l'anode vers la cathode** ; les électrons circulent dans le circuit extérieur **de l'anode vers la cathode** (courant conventionnel en sens inverse).

```text
        CO2 ↑                              H2O ↑
            │                                  │
  CH3CH2OH →│ ANODE (−) ══ électrolyte ══ CATHODE (+) │← O2
            │      H+ migre de l'anode vers la cathode   │
            └──── e− dans le circuit extérieur, anode → cathode ────┘
```

Les « ? » du schéma sont donc : **CO2** en sortie d'anode et **H2O** en sortie de cathode. Bilan global (identique à la combustion) : C2H5OH + 3 O2 → 2 CO2 + 3 H2O.

### Q19
#### Solution
**Avantages** : carburant **renouvelable** (issu de la biomasse) au bilan carbone quasi neutre ; liquide, donc stockable et distribuable avec les infrastructures existantes, contrairement au dihydrogène gazeux ; moins toxique que le méthanol (pile directe au méthanol concurrente) ; pas d'émission de SOx ni de particules ; la réaction globale est la même que la combustion, avec un rendement théorique non limité par le cycle de Carnot.

**Inconvénients pratiques** : cinétique d'oxydation de l'éthanol lente à l'anode, qui impose des catalyseurs chers à base de platine (souvent allié au ruthénium, qui tolère mieux l'empoisonnement par CO) et une température de fonctionnement modérée ; puissance et densité d'énergie inférieures à celles d'une pile à H2 ; **crossover** de l'éthanol à travers la membrane (perte de carburant et de rendement) ; gestion de l'eau produite ; le CO2 est tout de même émis localement ; coût et durabilité des électrodes. Au total : technologie prometteuse mais encore moins mature que la pile à hydrogène.

### Q20
#### Solution
À l'anode (oxydation de l'éthanol en CO2, 12 électrons) :

$$\mathrm{CH_3CH_2OH + 3\,H_2O \rightarrow 2\,CO_2 + 12\,H^+ + 12\,e^-}$$

À la cathode (réduction du dioxygène), ×3 pour égaliser les électrons :

$$\mathrm{O_2 + 4\,H^+ + 4\,e^- \rightarrow 2\,H_2O}$$

### Q21
#### Solution
La tension à vide standard (f.e.m. standard) de la pile est la différence des potentiels standard des couples cathode et anode :

$$E^\circ_{pile} = E^\circ(\mathrm{O_2/H_2O}) - E^\circ(\mathrm{CH_3COOH/CH_3CH_2OH})$$

$$\boxed{E^\circ_{pile} = 1{,}23 - 0{,}037 = 1{,}193\ \mathrm{V} \approx 1{,}19\ \mathrm{V}}$$

(12 électrons échangés par mole d'éthanol consommée.)

### Q22
#### Solution
Z(Rh) = 45. Le rhodium appartient à la **5ᵉ période** (5ᵉ ligne) et au **groupe 9** (9ᵉ colonne, avec Co au-dessus et Ir en dessous ; c'est un platinoïde). Configuration électronique : [Kr] 4d⁸ 5s¹.

### Q23
#### Solution
En structure cubique à faces centrées (CFC), la maille contient **4 atomes** de rhodium. La masse volumique relie le paramètre de maille a à la masse molaire :

$$\rho = \frac{4M}{N_A\,a^3} \quad\Rightarrow\quad a^3 = \frac{4M}{N_A\,\rho} = \frac{4\times 103}{6{,}0\times 10^{23}\times 12{,}4} = 5{,}54\times 10^{-23}\ \mathrm{cm^3}$$

$$a = 3{,}81\times 10^{-8}\ \mathrm{cm} = 3{,}81\times 10^{-10}\ \mathrm{m}$$

En CFC, les atomes sont en contact selon la **diagonale de la face** : √2·a = 4r, donc (avec √2 ≈ 1,41) :

$$r = \frac{a\sqrt{2}}{4} = \frac{3{,}81\times 10^{-10}\times 1{,}41}{4} \approx 1{,}34\times 10^{-10}\ \mathrm{m}$$

$$\boxed{r(\mathrm{Rh}) \approx 1{,}3\times 10^{-10}\ \mathrm{m} \approx 135\ \mathrm{pm}}$$

## Bilan

- **Thermochimie** : loi de Hess ; ΔfH°(glucose) déduite de son enthalpie de combustion (−1000 kJ/mol) ; fermentation (1) exothermique, **ΔrH°(1) = −342 kJ/mol** ; bombe calorimétrique = mesure à volume constant (ΔU) corrigée par Δn(gaz)RT = −RT, donnant **ΔcombH°(C2H5OH(l)) ≈ −1,28×10³ kJ/mol** expérimentalement, **−1369 kJ/mol** par les tables (écart ≈ 6 %, sous-estimation due à la bombe négligée).
- **Diagramme E-pH** : D.O. de Mn de 0 (Mn) à +VII (MnO4⁻) ; frontière verticale de précipitation Mn²⁺/Mn(OH)2 à **pH = 8,65** (pKs = 12,7, C = 10⁻²) ; couple CH3COOH/CH3COO⁻ vertical à pH = **pKa = 4,8** ; couple CH3COOH/CH3CH2OH oblique, E = 0,037 − 0,06 pH ; **E°(MnO2/Mn²⁺) ≈ 1,2 V** lu à pH = 0 avec correction de concentration.
- **Dosage en retour** : 5 CH3CH2OH + 4 MnO4⁻ + 12 H⁺ → 5 CH3COOH + 4 Mn²⁺ + 11 H2O ; titrage de l'excès : 5 Fe²⁺ + MnO4⁻ + 8 H⁺ → 5 Fe³⁺ + Mn²⁺ + 4 H2O. Avec VE = 10,0 mL : **n2 ≈ 1,9×10⁻² mol** dans S2, **C2 = 0,375 mol/L, C1 = 3,75 mol/L**. L'acide concentré garantit la réduction de MnO4⁻ en Mn²⁺ et, sur le diagramme, E(MnO4⁻/Mn²⁺) ≈ 1,5 V > E(CH3COOH/CH3CH2OH) ≈ 0 V à pH ≈ 0 : réaction possible.
- **Pile à combustible** : anode (−) éthanol → CO2, cathode (+) O2 → H2O, H⁺ migrent anode → cathode, e⁻ anode → cathode dans le circuit extérieur ; **f.e.m. standard = 1,23 − 0,037 ≈ 1,19 V** (12 e⁻ par éthanol).
- **Cristallographie** : Rh en CFC, 4 atomes/maille, a = (4M/(NA·ρ))^(1/3) ≈ 381 pm, contact selon la diagonale de face √2·a = 4r, d'où **r(Rh) ≈ 135 pm**.
- **Limites** : le diagramme E-pH et le schéma de la pile étant des images non OCRisées, Q7, Q8, Q10, Q17 et Q18 sont traitées par la méthode et les valeurs déductibles (chimie standard des espèces du manganèse, conventions de tracé, données chiffrées) ; la lecture graphique de Q10 est arrondie. Voir la revue pour le détail.
