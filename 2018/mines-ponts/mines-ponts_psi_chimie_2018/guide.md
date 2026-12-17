# Mines-Ponts PSI — Chimie 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2018 : **1 h 30**, calculatrice et tout dispositif électronique interdits, 6 pages de texte. Le sujet, « le bioéthanol », est un **seul problème de 23 questions** (Q1 à Q23), sans parties séparées : il faut donc enchaîner sans perdre de temps, environ **4 minutes par question** en moyenne.

**Découpage et notions mobilisées** :

- **Q1-Q3 — matière et fermentation** : structure de Lewis, liaison hydrogène, loi de Hess (le piège est de déduire ΔfH° du glucose de son enthalpie de combustion fournie) ;
- **Q4-Q6 — combustion et calorimétrie** : équation de combustion, bombe calorimétrique (volume constant → ΔU, puis ΔH = ΔU + Δn(gaz)RT), comparaison expérience/tables ;
- **Q7-Q11 — diagrammes E-pH superposés** (manganèse en traits fins, éthanol en traits épais, C = 10⁻² mol/L, égalité des concentrations aux frontières) : degrés d'oxydation, frontières verticales (pKa, pKs) et obliques (loi de Nernst) ;
- **Q12-Q17 — dosage en retour** de l'éthanol par excès de MnO4⁻ puis titrage de l'excès par Fe²⁺ : dilution, équations redox, stœchiométrie, rôle de l'acide lu sur le diagramme ;
- **Q18-Q21 — pile à combustible à éthanol** : schéma, demi-équations, f.e.m. standard ;
- **Q22-Q23 — rhodium** : position dans la classification, rayon atomique en structure CFC.

**Difficulté et gestion du temps** : le sujet est très classique dans son ensemble, mais chaque question exige des calculs propres (Hess, Nernst, stœchiométrie de dosage, maille CFC). **Questions abordables à ne pas manquer** : Q1, Q2, Q4 (écritures directes), Q5-Q6 (calculs guidés), Q11 (configuration électronique), Q12-Q14 (protocole et équations), Q16 (calcul de dosage en chaîne), Q20-Q21 (demi-équations et f.e.m.), Q22-Q23 (cours + formule de la maille). Les questions de lecture graphique (Q7, Q10, Q17) demandent de décrire la méthode même si la figure est peu lisible.

**Limite de la source** : le diagramme E-pH et le schéma de la pile sont des figures non OCRisées dans l'extraction texte ; pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible des conventions de tracé et des données chiffrées, avec la limite signalée dans la revue.

### Q1
> [!INDICATION]
> Reconnaître la fonction alcool de l'éthanol : quel atome porte des doublets non liants, et quelle liaison est polarisée ?

> [!INDICATION]
> La miscibilité vient des liaisons hydrogène ; réfléchissez à la petite taille de la chaîne carbonée de l'éthanol. Pour la conséquence sur les carburants, demandez-vous ce que devient l'eau (même en trace) au contact d'un mélange essence-éthanol.

#### Solution
Structure de Lewis de l'éthanol CH3–CH2–OH (chaîne carbonée saturée, oxygène porteur de deux doublets non liants) :

```text
      H   H
      |   |
  H—C—C—O—H     (O porte deux doublets non liants)
      |   |
      H   H
```

L'eau et l'éthanol sont **miscibles en toutes proportions** : la liaison O–H polarisée et les doublets non liants de O forment des **liaisons hydrogène** avec l'eau ; la chaîne carbonée, courte (2 carbones), ne gêne pas cette solubilisation.

**Conséquence** : l'eau est miscible à l'éthanol mais immiscible à l'essence ; dans un carburant essence-éthanol, toute trace d'eau est captée par l'éthanol et peut provoquer une **démixtion** (phase aqueuse alcoolisée séparée de la phase hydrocarbure) dans le réservoir, avec panne. D'où l'emploi d'éthanol **anhydre** et de réservoirs étanches, et des teneurs limitées (SP95-E10, E85 sur moteurs adaptés).

> [!METHODE]
> Miscibilité = penser « liaisons hydrogène » ; pour un mélange carburant, penser « qui capte l'eau ? » (ici l'éthanol, pas l'essence).

### Q2
> [!INDICATION]
> Fermentation anaérobie : le glucose donne de l'éthanol et, seul autre produit, du CO2. Équilibrer les atomes C, H, O.

#### Solution
$$\mathrm{C_6H_{12}O_6(s) \rightarrow 2\,C_2H_5OH(l) + 2\,CO_2(g)}$$

(Vérification : C : 6 = 4 + 2 ; H : 12 = 12 ; O : 6 = 2 + 4.)

### Q3
> [!INDICATION]
> Loi de Hess. Le tableau ne donne pas ΔfH° du glucose solide : déduisez-la de l'enthalpie standard de combustion du glucose fournie (6 CO2(g) + 6 H2O(g) formés).

> [!INDICATION]
> ΔrH°(1) = ΣνΔfH°(produits) − ΣνΔfH°(réactifs) ; concluez sur le signe et comparez à l'enthalpie de combustion du glucose.

#### Solution
De la combustion du glucose : ΔcombH° = 6ΔfH°(CO2,g) + 6ΔfH°(H2O,g) − ΔfH°(glucose) = −2816 kJ/mol, donc :

$$\Delta_fH^\circ(\mathrm{C_6H_{12}O_6(s)}) = 6\times(-394) + 6\times(-242) + 2816 = -1000\ \mathrm{kJ\cdot mol^{-1}}$$

Pour la réaction (1) :

$$\Delta_rH^\circ(1) = 2\Delta_fH^\circ(\mathrm{C_2H_5OH(l)}) + 2\Delta_fH^\circ(\mathrm{CO_2(g)}) - \Delta_fH^\circ(\mathrm{C_6H_{12}O_6(s)})$$

$$\boxed{\Delta_rH^\circ(1) = 2\times(-277) + 2\times(-394) - (-1000) = -342\ \mathrm{kJ\cdot mol^{-1}}}$$

**Commentaire** : réaction **exothermique** (ΔrH° < 0) : environ 342 kJ libérés par mole de glucose (refroidissement des fermenteurs à prévoir). C'est faible devant −2816 kJ/mol (combustion du glucose) : presque toute l'énergie chimique reste stockée dans l'éthanol formé.

> [!PIEGE]
> Ne pas utiliser directement −2816 kJ/mol comme enthalpie de la fermentation : c'est une combustion (avec O2), pas la fermentation. Passer par ΔfH° du glucose.

#### Compléments de cours — thermochimie (Q2-Q6)

**Loi de Hess** : ΔrH° = ΣνiΔfH°(produits) − ΣνiΔfH°(réactifs), avec ν algébriques. Une enthalpie de combustion se lit de la même manière : ΔcombH°(A) = ΣνΔfH°(produits de combustion) − ΔfH°(A).

**Bombe calorimétrique** : récipient fermé, volume constant → la chaleur mesurée est QV = ΔU. On convertit en enthalpie par ΔH = ΔU + Δn(gaz)RT, où Δn(gaz) compte seulement les espèces gazeuses (ici 2 CO2 formés − 3 O2 consommés = −1, l'eau formée étant liquide). À 298 K, RT ≈ 2,5 kJ/mol.

**Bilan thermique d'un calorimètre** : chaleur cédée par la réaction = chaleur reçue par l'eau (et le calorimètre) : |Qréaction| = m·c·ΔT. Négliger la capacité du calorimètre revient à sous-estimer |Q|.

### Q4
> [!INDICATION]
> Combustion complète d'un composé organique liquide : produits CO2(g) et H2O(l) ; compter les atomes d'oxygène pour le coefficient de O2.

> [!INDICATION]
> « Carburant propre » : pensez au cycle du carbone (photosynthèse → CO2 refixé) et aux polluants évités par rapport à l'essence (soufre, particules, imbrûlés).

#### Solution
$$\boxed{\mathrm{C_2H_5OH(l) + 3\,O_2(g) \rightarrow 2\,CO_2(g) + 3\,H_2O(l)}}$$

Le bioéthanol est dit « propre » car le CO2 émis a été fixé récemment par photosynthèse (cycle court du carbone : pas d'ajout net de carbone fossile), et sa combustion émet peu de polluants (pas de SO2, pas de particules, moins de CO et d'imbrûlés). Le CO2 reste un gaz à effet de serre : « propre » vise le bilan carbone global et les autres polluants.

### Q5
> [!INDICATION]
> Une bombe calorimétrique est à volume constant : on mesure ΔU, pas directement ΔH. Pensez à convertir ensuite.

> [!INDICATION]
> Bilan thermique : chaleur cédée par la combustion = chaleur reçue par les 1000 mL d'eau (c(eau) = 4,18 J·g⁻¹·K⁻¹, ρ(eau) = 1 g/mL). Masse molaire de l'éthanol : 46 g/mol.

> [!INDICATION]
> ΔH = ΔU + Δn(gaz)·RT ; comptez Δn(gaz) sur l'équation (2) de Q4 (l'eau formée est liquide).

#### Solution
$$Q_{eau} = m\,c\,\Delta T = 1000\times 4{,}18\times (318{,}0-298{,}0) = 8{,}36\times 10^{4}\ \mathrm{J}$$

$$M(\mathrm{C_2H_5OH}) = 2\times 12 + 6\times 1{,}0 + 16 = 46\ \mathrm{g\cdot mol^{-1}}, \qquad n = \frac{3{,}0}{46} = 6{,}52\times 10^{-2}\ \mathrm{mol}$$

$$\Delta_{comb}U^\circ = -\frac{Q_{eau}}{n} \approx -1{,}28\times 10^{6}\ \mathrm{J\cdot mol^{-1}}$$

$$\Delta_{comb}H^\circ = \Delta_{comb}U^\circ + \Delta n_{gaz}RT, \qquad \Delta n_{gaz} = 2 - 3 = -1$$

$$\boxed{\Delta_{comb}H^\circ(\mathrm{C_2H_5OH(l)}) \approx -1{,}28\times 10^{3}\ \mathrm{kJ\cdot mol^{-1}} \ (\text{soit } -1284\ \mathrm{kJ\cdot mol^{-1}})}$$

> [!METHODE]
> En calorimétrie : toujours préciser ce qu'on mesure (QV = ΔU à volume constant, QP = ΔH à pression constante) et convertir si besoin.

### Q6
> [!INDICATION]
> Loi de Hess avec les ΔfH° du tableau — attention, l'eau produite à 298 K est liquide : utiliser ΔfH°(H2O(l)) = −286 kJ/mol, pas −242.

> [!INDICATION]
> Comparez à la valeur expérimentale de Q5 : quelle est la cause systématique d'écart (capacité de la bombe négligée, pertes thermiques) ?

#### Solution
$$\Delta_{comb}H^\circ = 2\Delta_fH^\circ(\mathrm{CO_2(g)}) + 3\Delta_fH^\circ(\mathrm{H_2O(l)}) - \Delta_fH^\circ(\mathrm{C_2H_5OH(l)})$$

$$\boxed{\Delta_{comb}H^\circ = 2\times(-394) + 3\times(-286) - (-277) = -1369\ \mathrm{kJ\cdot mol^{-1}}}$$

**Conclusion** : écart relatif (1369 − 1284)/1369 ≈ 6 % entre la valeur tabulée et la mesure. L'expérience sous-estime la valeur absolue car la capacité thermique de la bombe est négligée (une partie de la chaleur reste dans la bombe), avec les pertes thermiques et une combustion éventuellement incomplète. Résultats cohérents aux incertitudes près.

> [!PIEGE]
> Eau liquide ou vapeur ? Dans la bombe à 298 K, l'eau formée est liquide : −286 kJ/mol. −242 kJ/mol serait pour H2O(g) (Q3, combustion du glucose).

### Q7
> [!INDICATION]
> Calculer d'abord le degré d'oxydation de Mn dans chaque espèce (O : −II, H : +I, somme = charge de l'espèce).

> [!INDICATION]
> À pH fixé, plus le potentiel est élevé, plus le D.O. est élevé. Les solides apparaissent là où ils précipitent : utilisez le pKs de Mn(OH)2 pour situer la frontière verticale de précipitation.

> [!INDICATION]
> En milieu très basique et très oxydant, quelle espèce manganée (+VI ou +VII) est stabilisée ?

#### Solution
D.O. de Mn : Mn(s) : 0 ; Mn²⁺ : +II ; Mn(OH)2(s) : +II ; MnO2(s) : +IV ; MnO4²⁻ : +VI ; MnO4⁻ : +VII.

| Espèce | D.O. | Domaine sur le diagramme |
|---|---|---|
| Mn(s) | 0 | bas du diagramme (sous la frontière horizontale Mn²⁺/Mn, vers −1,2 V), à tout pH |
| Mn²⁺(aq) | +II | domaine acide (pH < 8,7), entre Mn et MnO2 |
| Mn(OH)2(s) | +II | pH > 8,7 (précipitation), sous la frontière avec MnO2 |
| MnO2(s) | +IV | vaste domaine central, à potentiel élevé |
| MnO4²⁻(aq) | +VI | haut du diagramme, côté basique (droite) |
| MnO4⁻(aq) | +VII | haut du diagramme, côté acide (gauche), au-dessus de MnO2 |

Justification : MnO4⁻ (+VII), espèce la plus oxydée, occupe le haut à pH acide ; MnO4²⁻ (+VI) est stabilisé en milieu très basique à droite ; MnO2 (+IV) au centre ; Mn²⁺ (+II) en milieu acide, précipitant en Mn(OH)2 au-delà de pH ≈ 8,7 ; Mn (0) en bas.

> [!METHODE]
> Lecture d'un diagramme E-pH : (1) D.O. de chaque espèce ; (2) à pH fixé, le D.O. croît avec E ; (3) les frontières verticales sont des équilibres acide-base ou de précipitation (pas d'électrons), les frontières obliques sont redox (loi de Nernst).

### Q8
> [!INDICATION]
> Une frontière verticale = aucun électron échangé : c'est un équilibre de précipitation. La seule du diagramme du manganèse est Mn²⁺/Mn(OH)2 (espèces 4 et 5).

> [!INDICATION]
> Écrire Ks = [Mn²⁺][HO⁻]² ; à la frontière [Mn²⁺] = C = 10⁻² mol/L ; en déduire [HO⁻], pOH, puis le pH de la droite verticale.

#### Solution
Équation de la frontière (équilibre de précipitation) :

$$\mathrm{Mn(OH)_2(s) + 2\,H_3O^+ \rightleftharpoons Mn^{2+} + 4\,H_2O} \qquad \text{ou} \qquad \mathrm{Mn^{2+} + 2\,HO^- \rightleftharpoons Mn(OH)_2(s)}$$

Avec Ks = 10⁻¹²·⁷ et [Mn²⁺] = C = 10⁻² mol/L à la frontière :

$$[\mathrm{HO^-}] = \sqrt{\frac{K_s}{C}} = 10^{-5{,}35}\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{pH_{frontiere} = 14 - pOH = 14 - 5{,}35 = 8{,}65 \approx 8{,}7}$$

Droite verticale d'équation pH ≈ 8,7 (indépendante de E).

> [!PIEGE]
> pKs = 12,7 avec C = 10⁻² mol/L : ne pas oublier que [HO⁻]² = Ks/C, d'où pOH = (pKs + log C)/2 = (12,7 − 2)/2 = 5,35.

### Q9
> [!INDICATION]
> CH3COOH/CH3COO⁻ est un couple acide-base : frontière verticale à pH = pKa + log([base]/[acide]) ; à égalité des concentrations, pH = pKa.

> [!INDICATION]
> CH3COOH/CH3CH2OH est un couple redox : écrire la demi-équation (combien d'électrons, combien de H⁺ ?) puis appliquer la loi de Nernst à égalité des concentrations.

#### Solution
Couple acide-base :

$$\mathrm{CH_3COOH + H_2O \rightleftharpoons CH_3COO^- + H_3O^+}$$

$$\boxed{pH_{frontiere} = pK_a = 4{,}8}\ \text{(droite verticale, pas d'électrons échangés)}$$

Couple redox :

$$\mathrm{CH_3COOH + 4\,H^+ + 4\,e^- \rightleftharpoons CH_3CH_2OH + H_2O}$$

Loi de Nernst à égalité des concentrations ([CH3COOH] = [CH3CH2OH]) :

$$E = E^\circ + \frac{0{,}06}{4}\log[\mathrm{H^+}]^4 = 0{,}037 - 0{,}06\,pH\ \mathrm{(V)}$$

Frontière **oblique** de pente −0,06 V/pH, passant par E ≈ 0,04 V à pH = 0.

### Q10
> [!INDICATION]
> Écrire la demi-équation MnO2/Mn²⁺ (4 H⁺, 2 e⁻) et la loi de Nernst. À la frontière [Mn²⁺] = C = 10⁻² mol/L.

> [!INDICATION]
> À pH = 0, la lecture donne E = E° + (0,06/2)·log(1/C) = E° + 0,06 V : corriger la valeur lue pour obtenir E°.

#### Solution
$$\mathrm{MnO_2(s) + 4\,H^+ + 2\,e^- \rightleftharpoons Mn^{2+} + 2\,H_2O}$$

$$E = E^\circ + \frac{0{,}06}{2}\log\frac{[\mathrm{H^+}]^4}{[\mathrm{Mn^{2+}}]} = E^\circ - 0{,}12\,pH + 0{,}06\ \mathrm{(V)}$$

Lecture à pH = 0 sur le graphique : E ≈ 1,3 V, donc :

$$\boxed{E^\circ(\mathrm{MnO_2/Mn^{2+}}) = E(pH{=}0) - 0{,}06 \approx 1{,}2\ \mathrm{V}\ \ (\text{valeur usuelle } 1{,}23\ \mathrm{V})}$$

(lecture graphique arrondie ; la méthode — demi-équation, Nernst, correction de concentration — est l'essentiel).

#### Compléments de cours — diagrammes E-pH (Q7-Q11)

**Conventions** : C = 10⁻² mol/L ; à la frontière entre deux espèces dissoutes, leurs concentrations sont égales (souvent égales à C pour une frontière avec un solide). Une frontière **verticale** (pH constant) = équilibre sans électron (acide-base, précipitation) ; une frontière **oblique** = équilibre redox, de pente −0,06·(a/n) V/pH où a = nombre de H⁺ et n = nombre d'électrons de la demi-équation.

**Loi de Nernst à 298 K** : E = E° + (0,06/n)·log([Ox]^a/[Red]^b) pour Ox + n e⁻ + a H⁺ → Red. Le potentiel standard se lit à pH = 0 après correction de la concentration de l'espèce dissoute (terme −(0,06/n)log C).

**Précipitation** : pour un hydroxyde M(OH)s, Ks = [M^s+][HO⁻]^s ; la frontière verticale avec l'ion aqueux est à pH = 14 − (pKs + log C)/s.

**Lecture de faisabilité** (Q17) : une réaction redox est possible si, au pH considéré, le couple oxydant a un potentiel supérieur à celui du couple réducteur (les domaines de l'oxydant et du réducteur ne se recouvrent pas).

### Q11
> [!INDICATION]
> Écrire la configuration électronique de Mn (Z = 25) ; pour former l'ion, retirer d'abord les électrons de la couche de n le plus grand (4s avant 3d).

#### Solution
Mn (Z = 25) : 1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d⁵, soit [Ar] 4s² 3d⁵. L'ion Mn²⁺ perd les deux électrons 4s :

$$\boxed{\mathrm{Mn^{2+}} : [\mathrm{Ar}]\,3d^5 \ \ (1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^5)}$$

Cinq électrons 3d non appariés (règle de Hund) : Mn²⁺ est paramagnétique.

### Q12
> [!INDICATION]
> Facteur de dilution 10 pour obtenir 50 mL : quel volume de S1 prélever (V = 50/10) ?

> [!INDICATION]
> Verrerie de précision : pipette jaugée pour le prélèvement, fiole jaugée pour le volume final ; ne pas oublier l'ajustage au trait de jauge et l'homogénéisation.

#### Solution
Prélever **5,00 mL** de S1 à la **pipette jaugée de 5,00 mL** (poire d'aspiration), après rinçage à S1 ; verser dans une **fiole jaugée de 50 mL** ; compléter à l'eau distillée aux deux tiers, agiter, ajuster **au trait de jauge** goutte à goutte, boucher et homogénéiser par retournements. Dilution au dixième : C2 = C1/10.

> [!METHODE]
> Dilution : f = Vfinal/Vprélèvement = C1/C2. Toujours rincer la verrerie de prélèvement avec la solution mère, et ajuster le ménisque au trait de jauge.

### Q13
> [!INDICATION]
> En milieu acide, jusqu'où l'éthanol est-il oxydé par MnO4⁻ ? (couple du diagramme : CH3COOH/CH3CH2OH, 4 électrons). Et MnO4⁻ devient Mn²⁺ (5 électrons en milieu acide).

> [!INDICATION]
> Écrire les deux demi-équations (avec H⁺ et H2O pour équilibrer), puis les combiner en égalisant les électrons échangés (PPCM de 4 et 5).

#### Solution
$$\mathrm{CH_3CH_2OH + H_2O \rightarrow CH_3COOH + 4\,H^+ + 4\,e^-}$$

$$\mathrm{MnO_4^- + 8\,H^+ + 5\,e^- \rightarrow Mn^{2+} + 4\,H_2O}$$

Combinaison ×5 et ×4 (20 électrons) :

$$\boxed{\mathrm{5\,CH_3CH_2OH + 4\,MnO_4^- + 12\,H^+ \rightarrow 5\,CH_3COOH + 4\,Mn^{2+} + 11\,H_2O}}$$

> [!PIEGE]
> Ne pas réduire MnO4⁻ en MnO2 ici : le milieu est fortement acide (H2SO4 concentré), donc le stade final est Mn²⁺. Vérifier l'équation en charges et en atomes (H : 30 + 12 = 20 + 22 ; O : 5 + 16 = 10 + 11).

### Q14
> [!INDICATION]
> Fe²⁺ → Fe³⁺ (1 électron) ; en milieu acide MnO4⁻ → Mn²⁺ (5 électrons, 8 H⁺). Combiner (PPCM = 5).

#### Solution
$$\mathrm{Fe^{2+} \rightarrow Fe^{3+} + e^-} \qquad \mathrm{MnO_4^- + 8\,H^+ + 5\,e^- \rightarrow Mn^{2+} + 4\,H_2O}$$

$$\boxed{\mathrm{5\,Fe^{2+} + MnO_4^- + 8\,H^+ \rightarrow 5\,Fe^{3+} + Mn^{2+} + 4\,H_2O}}$$

### Q15
> [!INDICATION]
> Quelle est la cinétique de la réaction éthanol–MnO4⁻ à température ambiante ? Un titrage direct aurait-il un point de fin net ?

> [!INDICATION]
> Le protocole chauffe 20-30 min avec un excès de MnO4⁻ : à quoi sert cette étape, et pourquoi titrer ensuite l'excès par Fe²⁺ (réaction rapide) ?

#### Solution
La réaction entre l'éthanol et MnO4⁻ est **lente à température ambiante** : en titrage direct, la décoloration serait tardive et floue (point de fin mou, non reproductible), et MnO4⁻ pourrait n'être réduit que jusqu'à MnO2(s) brun selon les conditions locales. Le protocole (excès de MnO4⁻ + chauffage à l'eau chaude 20-30 min) assure l'oxydation **complète** de l'éthanol en CH3COOH ; l'excès de MnO4⁻ est ensuite titré par Fe²⁺, réaction rapide et de stœchiométrie connue (Q14) : le **dosage en retour** est fiable et précis.

> [!METHODE]
> Dosage en retour = faire réagir le réactif à doser avec un excès de réactif titrant (réaction lente mais complète à chaud), puis titrer l'excès restant (réaction rapide, virage net).

### Q16
> [!INDICATION]
> Titrage de l'excès (Q14) : n(Fe²⁺) versé à l'équivalence = 5 × n(MnO4⁻) restant. En déduire n(MnO4⁻) initial − restant = consommé par l'éthanol.

> [!INDICATION]
> Stœchiométrie de Q13 : 4 MnO4⁻ pour 5 éthanol → quantité d'éthanol dans la prise de 2,00 mL → C2, puis n2 dans les 50 mL de S2 et C1 = 10·C2 (dilution Q12).

#### Solution
$$n(\mathrm{Fe^{2+}}) = C_4V_E = 2{,}0\times 10^{-1}\times 10{,}0\times 10^{-3} = 2{,}0\times 10^{-3}\ \mathrm{mol}$$

$$n(\mathrm{MnO_4^-})_{restant} = \frac{2{,}0\times 10^{-3}}{5} = 4{,}0\times 10^{-4}\ \mathrm{mol}$$

$$n(\mathrm{MnO_4^-})_{initial} = C_3V_3 = 1{,}0\times 10^{-2}\times 0{,}100 = 1{,}0\times 10^{-3}\ \mathrm{mol}$$

$$n(\mathrm{MnO_4^-})_{consommé} = 1{,}0\times 10^{-3} - 4{,}0\times 10^{-4} = 6{,}0\times 10^{-4}\ \mathrm{mol}$$

$$n(\mathrm{éthanol})_{2{,}00\,mL} = \frac{5}{4}\times 6{,}0\times 10^{-4} = 7{,}5\times 10^{-4}\ \mathrm{mol} \quad\Rightarrow\quad C_2 = \frac{7{,}5\times 10^{-4}}{2{,}00\times 10^{-3}} = 0{,}375\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{n_2 = C_2 \times 0{,}050 = 1{,}875\times 10^{-2}\ \mathrm{mol} \approx 1{,}9\times 10^{-2}\ \mathrm{mol}, \qquad C_1 = 10\,C_2 = 3{,}75\ \mathrm{mol\cdot L^{-1}}}$$

> [!PIEGE]
> n2 est la quantité dans les **50 mL** de S2, pas dans la prise de 2,00 mL (qui sert à trouver C2). Ne pas oublier le facteur de dilution 10 entre C1 et C2.

#### Compléments de cours — oxydoréduction et dosages (Q13-Q17)

**Demi-équations en milieu acide** : équilibrer les atomes autres que H et O, puis O avec H2O, puis H avec H⁺, puis les charges avec e⁻. Permanganate en milieu acide : MnO4⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H2O (réduction jusqu'à Mn²⁺ incolore) ; en milieu neutre/basique, il s'arrêterait à MnO2(s) brun.

**Équilibrage redox** : écrire les deux demi-équations, multiplier par les entiers qui égalisent les électrons échangés (PPCM), sommer.

**Dosage en retour** : n(espèce cherchée) se déduit de la différence « réactif titrant initial − réactif titrant restant », via les stœchiométries des deux réactions. À l'équivalence du titrage de l'excès, les proportions sont stœchiométriques (pas d'excès de l'un ou de l'autre).

**Rôle de l'acide fort** : fournir les H⁺ consommés par la demi-équation de MnO4⁻ et maintenir le pH dans le domaine où MnO4⁻ est réduit en Mn²⁺.

### Q17
> [!INDICATION]
> À quoi sert l'acide sulfurique concentré ? (pensez aux H⁺ de la demi-équation de MnO4⁻, et au domaine de stabilité de MnO4⁻ vs MnO2 sur le diagramme).

> [!INDICATION]
> Sur le diagramme superposé, à pH ≈ 0, comparez le potentiel de la frontière MnO4⁻/Mn²⁺ (haut du diagramme) à celui de la frontière épaisse CH3COOH/CH3CH2OH (E = 0,037 − 0,06 pH). Que concluez-vous si E(oxydant) > E(réducteur) ?

#### Solution
L'acide concentré **acidifie fortement** le milieu : la demi-équation MnO4⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H2O consomme des H⁺, et à pH très acide MnO4⁻ est réduit jusqu'à Mn²⁺ (dissous, incolore), alors qu'à pH plus élevé se formerait le précipité brun de MnO2.

Sur le diagramme, à pH ≈ 0 : E(MnO4⁻/Mn²⁺) ≈ 1,5 V (haut du diagramme) et E(CH3COOH/CH3CH2OH) = 0,037 − 0,06×0 ≈ 0 V (trait épais). Comme :

$$E(\mathrm{MnO_4^-/Mn^{2+}}) > E(\mathrm{CH_3COOH/CH_3CH_2OH})$$

les domaines de MnO4⁻ et de CH3CH2OH ne se recouvrent pas à pH acide : la réaction est **thermodynamiquement possible** (favorisée).

> [!METHODE]
> Sur un diagramme E-pH, la faisabilité d'une réaction redox se lit directement : réaction possible si le domaine de l'oxydant est au-dessus de celui du réducteur, au pH considéré.

### Q18
> [!INDICATION]
> Dans une pile, l'anode est le siège de l'oxydation (ici l'éthanol), la cathode de la réduction (ici O2). L'équation bilan est celle de la combustion : quels produits globaux ?

> [!INDICATION]
> Électrolyte acide : ce sont les cations H⁺ qui migrent (anode → cathode) ; dans le circuit extérieur, les électrons vont de l'anode (−) vers la cathode (+).

#### Solution
Schéma complété (électrolyte acide) :

```text
        CO2 ↑                              H2O ↑
            │                                  │
  CH3CH2OH →│ ANODE (−) ══ électrolyte ══ CATHODE (+) │← O2
            │      H+ migre de l'anode vers la cathode   │
            └──── e− dans le circuit extérieur, anode → cathode ────┘
```

Les « ? » sont **CO2** (sortie d'anode) et **H2O** (sortie de cathode). Bilan : C2H5OH + 3 O2 → 2 CO2 + 3 H2O.

### Q19
> [!INDICATION]
> Pesez le pour (carburant renouvelable, liquide, bilan carbone, toxicité, rendement théorique) et le contre (cinétique lente à l'anode, catalyseurs Pt chers, crossover à travers la membrane, puissance limitée, CO2 émis).

#### Solution
**Avantages** : carburant renouvelable au bilan carbone quasi neutre ; liquide, stockable et distribuable avec les infrastructures existantes ; moins toxique que le méthanol ; pas de SOx ni de particules ; rendement théorique non limité par Carnot. **Inconvénients** : oxydation de l'éthanol lente à l'anode (catalyseurs à base de Pt, souvent Pt-Ru contre l'empoisonnement par CO), puissance et densité d'énergie inférieures à la pile à H2, crossover de l'éthanol à travers la membrane, gestion de l'eau, émissions locales de CO2, coût et durabilité. Technologie prometteuse mais moins mature que la pile à hydrogène.

### Q20
> [!INDICATION]
> Demi-équations en milieu acide : à l'anode, CH3CH2OH → CO2 (combien d'électrons ? 12) ; à la cathode, O2 + 4H⁺ + 4e⁻ → 2H2O.

#### Solution
Anode (oxydation) :

$$\mathrm{CH_3CH_2OH + 3\,H_2O \rightarrow 2\,CO_2 + 12\,H^+ + 12\,e^-}$$

Cathode (réduction, ×3) :

$$\mathrm{O_2 + 4\,H^+ + 4\,e^- \rightarrow 2\,H_2O}$$

> [!PIEGE]
> À l'anode, c'est l'eau qui est consommée (3 H2O réactifs) et des H⁺ produits ; à la cathode, H⁺ consommés et H2O produites. Les H⁺ traversent l'électrolyte de l'anode vers la cathode.

### Q21
> [!INDICATION]
> La f.e.m. standard d'une pile est E°(couple de la cathode) − E°(couple de l'anode) ; les deux E° utiles sont donnés en annexe (O2/H2O et CH3COOH/CH3CH2OH).

#### Solution
$$E^\circ_{pile} = E^\circ(\mathrm{O_2/H_2O}) - E^\circ(\mathrm{CH_3COOH/CH_3CH_2OH})$$

$$\boxed{E^\circ_{pile} = 1{,}23 - 0{,}037 = 1{,}193\ \mathrm{V} \approx 1{,}19\ \mathrm{V}}$$

(12 électrons par mole d'éthanol.)

> [!METHODE]
> f.e.m. standard = E°(cathode, réduction) − E°(anode, oxydation) ; c'est aussi −ΔrG°/(nF) de la réaction globale de la pile.

#### Compléments de cours — pile à combustible (Q18-Q21)

**Principe** : une pile transforme l'énergie chimique d'une réaction redox en énergie électrique ; les deux demi-réactions sont séparées (anode = oxydation, pole − ; cathode = réduction, pole +), reliées par un électrolyte (conducteur ionique) et un circuit extérieur (conducteur électronique). Dans une pile acide (membrane échangeuse de protons), les H⁺ migrent de l'anode vers la cathode et les e⁻ passent par le circuit extérieur de l'anode vers la cathode.

**Pile à éthanol direct (DEFC)** : anode CH3CH2OH + 3H2O → 2CO2 + 12H⁺ + 12e⁻ ; cathode O2 + 4H⁺ + 4e⁻ → 2H2O (×3) ; bilan = combustion de l'éthanol. f.e.m. standard ≈ 1,19 V. Limites pratiques : cinétique anodique lente (catalyseurs Pt/Ru), crossover de l'éthanol, gestion de l'eau et du CO2.

### Q22
> [!INDICATION]
> Z = 45 : compter les périodes (lignes) remplies dans la classification et repérer la colonne (groupe).

#### Solution
Rh (Z = 45) : **5ᵉ période**, **groupe 9** (colonne 9 : Co, Rh, Ir), platinoïde. Configuration : [Kr] 4d⁸ 5s¹.

### Q23
> [!INDICATION]
> Structure CFC : combien d'atomes par maille ? Relier la masse volumique au paramètre a : ρ = Z·M/(NA·a³) avec Z = 4.

> [!INDICATION]
> En CFC, les atomes se touchent selon la diagonale de la face : quelle relation entre a et le rayon r ? (√2 ≈ 10/7 ou 1,41)

#### Solution
$$a^3 = \frac{4M}{N_A\,\rho} = \frac{4\times 103}{6{,}0\times 10^{23}\times 12{,}4} = 5{,}54\times 10^{-23}\ \mathrm{cm^3}$$

$$a = 3{,}81\times 10^{-8}\ \mathrm{cm} = 3{,}81\times 10^{-10}\ \mathrm{m}$$

Contact selon la diagonale de face : √2·a = 4r, donc :

$$r = \frac{a\sqrt{2}}{4} = \frac{3{,}81\times 10^{-10}\times 1{,}41}{4} \approx 1{,}34\times 10^{-10}\ \mathrm{m}$$

$$\boxed{r(\mathrm{Rh}) \approx 1{,}3\times 10^{-10}\ \mathrm{m} \approx 135\ \mathrm{pm}}$$

> [!METHODE]
> Empilement CFC : 4 atomes/maille, compacité π/(3√2) ≈ 0,74, contact selon la diagonale de face (√2·a = 4r) — et non selon l'arête (a = 2r serait le cas du cubique simple).

> [!PIEGE]
> Unités : ρ en g/cm³ avec M en g/mol et NA en mol⁻¹ donnent a en cm ; convertir en m ou pm seulement à la fin. Ne pas confondre cubique simple (1 atome/maille, a = 2r) et CFC (4 atomes/maille, √2·a = 4r).

#### Compléments de cours — cristallographie (Q22-Q23)

**Maille cubique à faces centrées (CFC)** : atomes aux nœuds du réseau cubique et au centre des faces ; **Z = 4** atomes par maille ; les sphères dures se touchent suivant la diagonale d'une face : √2·a = 4r. Masse volumique : ρ = 4M/(NA·a³).

**Rayon métallique** : r = a√2/4 en CFC. Ordre de grandeur : quelques 10⁻¹⁰ m (centaine de pm). Application au rhodium (M = 103 g/mol, ρ = 12,4 g/cm³) : a ≈ 381 pm et r ≈ 135 pm.

## Bilan

**Méthodes à retenir** :

- **Thermochimie** : loi de Hess ; déduire une ΔfH° manquante d'une enthalpie de combustion fournie (Q3) ; bombe calorimétrique = ΔU à volume constant, puis ΔH = ΔU + Δn(gaz)RT (Q5) ; comparer mesure et tables en discutant les causes d'écart systématique (Q6).
- **Diagrammes E-pH** : D.O. des espèces ; frontière verticale = acide-base ou précipitation (pH = pKa ; pH = 14 − (pKs + log C)/s) ; frontière oblique = redox, pente −0,06·(a/n) V/pH ; E° lu à pH = 0 après correction de concentration (Q7-Q10). Faisabilité d'une redox : E(oxydant) > E(réducteur) au pH considéré (Q17).
- **Dosages en retour** : équations redox équilibrées en milieu acide (MnO4⁻ → Mn²⁺, 5 e⁻) ; chaîne de calcul n(Fe²⁺) → n(MnO4⁻) restant → consommé → n(éthanol) → C2 → C1 (Q13-Q16). Un titrage direct est exclu si la réaction est lente (point de fin mou) : on chauffe avec un excès de réactif (Q15).
- **Pile** : anode = oxydation (−), cathode = réduction (+), H⁺ migrent anode → cathode, e⁻ anode → cathode ; f.e.m. standard = E°(cathode) − E°(anode) = 1,23 − 0,037 ≈ 1,19 V (Q18-Q21).
- **Cristallographie** : CFC → Z = 4, ρ = 4M/(NA·a³), contact sur la diagonale de face √2·a = 4r → r(Rh) ≈ 135 pm (Q22-Q23).

**Pré-requis à revoir** : loi de Hess et enthalpies de formation/combustion ; calorimétrie (QV vs QP) ; acide-base (pKa, pKs, Ke) ; loi de Nernst et lecture de diagrammes E-pH ; équilibrage des réactions redox en milieu acide ; dosages (équivalence, dosage en retour) ; fonctionnement d'une pile (demi-équations, f.e.m.) ; empilements compacts (CFC) et rayon atomique.

**Questions classiques transposables** : Q3 (Hess avec combustion du réactif), Q5 (bombe calorimétrique et ΔU/ΔH), Q8-Q9 (frontières verticales d'un diagramme E-pH), Q10 (E° lu sur un diagramme), Q13-Q16 (dosage en retour d'un alcool par MnO4⁻/Fe²⁺), Q21 (f.e.m. d'une pile à carburant), Q23 (rayon atomique en CFC).

**Limites** : le diagramme E-pH et le schéma de la pile étant des images non OCRisées, Q7, Q8, Q10, Q17 et Q18 ont été traités par la méthode et les valeurs déductibles des conventions de tracé et des données chiffrées (chimie standard du manganèse) ; la lecture graphique de Q10 est arrondie à E° ≈ 1,2 V. La revue détaille ces limites.
