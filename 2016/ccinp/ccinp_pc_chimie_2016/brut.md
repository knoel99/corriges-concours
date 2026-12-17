# CCINP PC — Chimie 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2016 (jeudi 5 mai, 14 h–18 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **51 questions**, avec les données rassemblées à la fin de chaque problème (numéros atomiques, énergies d'OA, potentiels standard biologiques, pKa, enthalpies libres de formation, masses molaires, constantes physiques ; électronégativités, table de pKa, tables IR et RMN pour le problème 2).

- **Problème 1 — Autour du radical hydroxyle (Q1 à Q30)** : construction du diagramme d'orbitales moléculaires de HO• et prédictions spectroscopiques (Partie I, Q1–Q10), électrochimie et thermodynamique des espèces réactives de l'oxygène en milieu biologique (Partie II, Q11–Q20), radiolyse de l'eau et détection résolue en temps par Streak-Camera (Partie III, Q21–Q25), photocatalyse sur la cérine CeO₂ et structure fluorine (Partie IV, Q26–Q30).
- **Problème 2 — Synthèse de l'oséltamivir (Q31 à Q51)** : acide shikimique (chiralité, groupes caractéristiques, spectre IR), chlorure de thionyle (Lewis, VSEPR), synthèse industrielle du phosphate d'oséltamivir (dérivés 1 à 3, mésylate 4, azoture 8, réaction de Staudinger, aziridine 10, composé 11, RMN) et modification de Karpf et Trussardi (imine 14, aziridine 16).

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; le document 2 (diagramme d'OM), les documents 7 à 10 et les schémas 1 à 7 sont des images. Pour les questions qui s'y appuient directement, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée dans la revue.

## Problème 1 — Autour du radical hydroxyle

**Partie I — Approche théorique et détection expérimentale du radical hydroxyle.** On construit le diagramme d'OM de HO• (7 électrons de valence) à partir des OA de valence de H et O, on en déduit polarité, électron célibataire, indice de liaison et transitions électroniques, puis les méthodes de détection (spectroscopie d'absorption UV, RPE, IR).

### Q1
#### Solution
Oxygène (Z = 8) : configuration fondamentale

$$\boxed{\mathrm{1s^2\,2s^2\,2p^4}}$$

Hydrogène (Z = 1) :

$$\boxed{\mathrm{1s^1}}$$

Orbitales de valence et nombres quantiques (n, l, m_l) :

- H : OA 1s, soit $n = 1$, $l = 0$, $m_l = 0$ (et $m_s = \pm\tfrac12$ pour l'électron) ;
- O : OA 2s ($n = 2$, $l = 0$, $m_l = 0$) et OA 2p ($n = 2$, $l = 1$, $m_l \in \{-1, 0, +1\}$).

### Q2
#### Solution
Énergies des OA (données) : H 1s à −13,6 eV ; O 2s à −32,4 eV ; O 2p à −15,9 eV. Axe internucléaire choisi : y.

Deux OA ne peuvent interagir efficacement que si elles ont la **même symétrie par rapport à l'axe internucléaire** et des **énergies voisines** :

- O 2p_y (portée selon l'axe) et H 1s ont la symétrie σ (symétrie cylindrique autour de y) et des énergies proches (ΔE = 2,3 eV) : elles se combinent en une OM **σ liante** et une OM **σ\*** **antiliaison** ;
- O 2p_x et 2p_z (perpendiculaires à l'axe) ont la symétrie π ; H ne possède aucune OA de symétrie π : elles restent **non liantes** ;
- O 2s est trop éloignée en énergie de H 1s (ΔE ≈ 19 eV) pour interagir : elle reste **non liante** (de symétrie σ).

### Q3
#### Solution
Le document 2 (image) donne le diagramme standard de HO•, reproduit ci-dessous en texte :

```
E ↑                OM de HO•
        ┌─────────────────────┐
        │ 3σ*   (σ*, antiliant)│  vide
        ├─────────────────────┤
        │ 1πx , 1πz (π, non    │  3 e−  (πx² πz¹ : SOMO)
        │        liantes)       │
        ├─────────────────────┤
        │ 2σ    (σ, liante)    │  2 e−
        ├─────────────────────┤
        │ 1σ    (σ, non liante,│  2 e−
        │        ≈ 2s de O)    │
        └─────────────────────┘
   OA de O : 2s, 2p_x, 2p_z non liantes ;  2p_y + H 1s → 2σ et 3σ*
```

Symétrie et caractère : 1σ (σ, non liante), 2σ (σ, liante), 1πx et 1πz (π, non liantes, dégénérées), 3σ* (σ*, antiliante).

HO• possède 7 électrons de valence (6 de O + 1 de H), placés selon la règle de Klechkowski :

$$\boxed{(1\sigma)^2\,(2\sigma)^2\,(\pi_x)^2\,(\pi_z)^1}$$

### Q4
#### Solution
L'OM liante 2σ est formée à partir d'OA d'énergies différentes : elle est plus localisée sur l'atome le plus électronégatif, O (son OA 2p_y est à −15,9 eV, plus basse que H 1s à −13,6 eV). La densité électronique de la liaison est donc déplacée vers O : la liaison H–O est polarisée $\mathrm{O^{\delta-} - H^{\delta+}}$, ce qui est cohérent avec le moment dipolaire mesuré $\mu = 1{,}66\ \mathrm{D} = 1{,}66 \times 3{,}34\times10^{-30} \approx 5{,}5\times10^{-30}\ \mathrm{C\,m}$ (des charges partielles d'environ 0,3–0,4 e sur une distance O–H d'environ 0,096 nm donnent un tel moment).

L'électron célibataire occupe l'OM π non liante (πz), localisée sur l'oxygène (H n'y contribue pas) :

$$\boxed{\text{l'électron célibataire est porté par l'atome d'oxygène}}$$

### Q5
#### Solution
Indice (ordre) de liaison :

$$\boxed{i = \frac{n_{\text{liants}} - n_{\text{antiliants}}}{2} = \frac{2 - 0}{2} = 1}$$

Liaison simple O–H : le radical HO• est **stable vis-à-vis de la dissociation** en H + O (indice > 0), même s'il reste très réactif chimiquement (c'est un radical).

### Q6
#### Solution
Structure de Lewis de HO• (7 électrons de valence) : liaison simple H–O, deux doublets non liants et un électron célibataire sur O :

$$\mathrm{H - \overset{\bullet\bullet}{O}^{\bullet}}$$

Accord avec la théorie des OM : indice de liaison de Lewis = 1, identique à l'indice de liaison des OM (Q5) ; l'électron célibataire de Lewis est sur O, comme l'OM π non liante (SOMO) de la théorie des OM. **Oui, le formalisme de Lewis est en accord avec les OM.**

### Q7
#### Solution
Énergie de la transition : $E = 7{,}75\ \mathrm{eV} = 7{,}75 \times 1{,}6\times10^{-19} = 1{,}24\times10^{-18}\ \mathrm{J}$. Longueur d'onde :

$$\lambda = \frac{hc}{E} = \frac{6{,}62\times10^{-34} \times 3\times10^{8}}{1{,}24\times10^{-18}}$$

$$\boxed{\lambda_{\max} \approx 1{,}60\times10^{-7}\ \mathrm{m} \approx 160\ \mathrm{nm}}$$

D'après le diagramme de Q3, la transition de plus basse énergie excite l'électron célibataire de l'OM occupée la plus haute (SOMO = π non liante) vers la plus basse OM vide (BV = 3σ\*) : c'est une transition **π → σ\*** (équivalent n → σ\*).

### Q8
#### Solution
Un radical est une espèce transitoire, très réactive, de durée de vie très courte (de l'ordre de la nanoseconde en solution aqueuse) : sa concentration stationnaire est extrêmement faible, ce qui rend son observation directe difficile en phase gazeuse comme en phase condensée.

Décalage spectral gaz → eau : en phase aqueuse, la solvatation (liaisons hydrogène) stabilise davantage l'état excité — où l'électron occupe l'OM σ\*, la liaison O–H est affaiblie et l'espèce est plus polaire — que l'état fondamental. L'écart énergétique π → σ\* diminue donc en phase condensée, d'où un déplacement **bathochrome** : 160 nm (gaz, UV lointain) → 234 nm (eau). (Noter que 160 nm, dans l'UV lointain, est de toute façon difficile d'accès expérimental, l'air et O₂ absorbant en dessous d'environ 200 nm.)

### Q9
#### Solution
La RPE détecte spécifiquement les espèces **paramagnétiques**, c'est-à-dire possédant au moins un électron célibataire : placés dans un champ magnétique B, les deux états de spin de l'électron célibataire sont séparés par l'effet Zeeman ($\Delta E = g\,\mu_B\,B$) et l'électron absorbe de façon résonante une onde électromagnétique (micro-ondes) lorsque $h\nu = g\mu_B B$. Seuls les radicaux répondent : la méthode est sélective.

La basse température est nécessaire pour **piéger** les radicaux (ralentir considérablement leurs réactions de recombinaison/dimérisation, cf. Q14, et figer leur durée de vie) et pour augmenter la différence de population entre les deux niveaux de spin (loi de Boltzmann), donc l'intensité du signal.

### Q10
#### Solution
HO• et HS• sont **isoélectroniques** : 7 électrons de valence chacun, et O et S appartiennent à la même colonne (configuration de valence $ns^2 np^4$). Ils possèdent donc le même diagramme d'OM, les mêmes transitions électroniques et vibrationnelles : leurs propriétés spectroscopiques sont analogues.

Le mode de vibration de HO• à 3 570 cm⁻¹ est la vibration d'élongation O–H : on la détecte par **spectroscopie d'absorption infrarouge (IR)** (vibrationnelle).

**Partie II — Réactivité du radical hydroxyle en milieu biologique.** Réduction tétravalente de O₂ en quatre étapes monoélectroniques, potentiels standard biologiques à pH 7, loi de Nernst, équilibres acido-basiques et constantes d'équilibre.

### Q11
#### Solution
Demi-équations de réduction, équilibrées avec H⁺ et H₂O :

$$\mathrm{(i)\quad O_2 + e^- \rightarrow O_2^{\bullet-}}$$

$$\mathrm{(ii)\quad O_2^{\bullet-} + 2\,H^+ + e^- \rightarrow H_2O_2}$$

$$\mathrm{(iii)\quad H_2O_2 + H^+ + e^- \rightarrow H_2O + HO^{\bullet}}$$

$$\mathrm{(iv)\quad HO^{\bullet} + H^+ + e^- \rightarrow H_2O}$$

Somme (v), 4 électrons échangés au total :

$$\boxed{\mathrm{(v)\quad O_2 + 4\,H^+ + 4\,e^- \rightarrow 2\,H_2O}}$$

### Q12
#### Solution
Le potentiel standard E° quantifie le **pouvoir oxydant** du couple Ox/Red (puissance de la forme Ox à capter des électrons ; symétriquement, pouvoir réducteur de la forme Red) : plus E° est élevé, plus Ox est oxydant.

C'est une grandeur **intensive**. Justification : pour la demi-équation Ox + n e⁻ → Red, $\Delta_r G^\circ = -n F E^\circ$, donc $E^\circ = -\Delta_r G^\circ/(nF)$ ; $\Delta_r G^\circ$ et $n$ sont deux grandeurs **extensives** (proportionnelles à la quantité de matière), leur rapport est **intensif**. Physiquement, le potentiel d'une électrode ne dépend ni de la quantité de substance présente ni de la taille de l'électrode.

### Q13
#### Solution
La réaction (v) est la somme des réactions (i) à (iv), chacune échangeant 1 électron (4 au total). Les enthalpies libres étant additives :

$$-4F\,E'°_v = -F\,E'°_i - F\,E'°_{ii} - F\,E'°_{iii} - F\,E'°_{iv}$$

$$E'°_v = \frac{E'°_i + E'°_{ii} + E'°_{iii} + E'°_{iv}}{4} = \frac{-0{,}33 + 0{,}93 + 0{,}30 + 2{,}34}{4}$$

$$\boxed{E'°_v(\mathrm{O_2/H_2O}) = \frac{3{,}24}{4} = 0{,}81\ \mathrm{V}\ \text{à}\ 298\ \mathrm{K}}$$

### Q14
#### Solution
Dimerisation (couplage radicalaire) à pH 7 :

$$\boxed{\mathrm{2\,HO^{\bullet} \rightarrow H_2O_2}}$$

Elle s'obtient par (iii) − (iv) (ou (iv) − (iii) selon le sens ; ici : renverser (iii) et ajouter (iv)), soit $\Delta_r G'° = F\,(E'°_{iii} - E'°_{iv})$ :

$$\Delta_r G'° = F\,(0{,}30 - 2{,}34) = -2{,}04\,F \approx -2{,}04 \times 96\,485 \approx -197\ \mathrm{kJ\,mol^{-1}}$$

$$\log K'° = \frac{-\Delta_r G'°}{2{,}3\,RT} = \frac{2{,}04\,F}{2{,}3\,RT} = \frac{2{,}04}{0{,}06}$$

$$\boxed{K'° \approx 10^{34}}$$

$K'° \gg 1$ : la réaction est **quantitative**.

Interprétation structurale : chaque HO• porte un électron célibataire dans une OM π non liante (SOMO). Le couplage des deux radicaux apparie ces deux électrons dans une nouvelle OM σ liante O–O de H₂O₂ : la formation de cette liaison libère beaucoup d'énergie, le radical étant une espèce de haute énergie.

### Q15
#### Solution
Couple (iv) : $\mathrm{HO^{\bullet} + H^+ + e^- \rightarrow H_2O}$. Loi de Nernst à 298 K ($a(\mathrm{H_2O}) = 1$) :

$$E_{iv} = E°_{iv} + \frac{RT}{F}\ln\left([\mathrm{HO^{\bullet}}]\,[\mathrm{H^+}]\right) = E°_{iv} + 0{,}06\,\log[\mathrm{HO^{\bullet}}] - 0{,}06\,\mathrm{pH}$$

Le potentiel standard apparent à un pH donné (tous les constituants autres que H⁺ à l'activité unité, donc $[\mathrm{HO^{\bullet}}] = 1$) vaut :

$$\boxed{E'°_{iv,\mathrm{pH}} = E°_{iv} - 0{,}06\,\mathrm{pH}}$$

D'où, avec $E'°_{iv,7} = 2{,}34$ V :

$$E°_{iv} = 2{,}34 + 0{,}06 \times 7 = 2{,}34 + 0{,}42$$

$$\boxed{E°_{iv} = 2{,}76\ \mathrm{V}}$$

### Q16
#### Solution
Réaction acido-basique (sens de la dissociation de l'acide) :

$$\mathrm{HO^{\bullet} + H_2O \rightleftharpoons O^{\bullet-} + H_3O^+}$$

avec $pK_a = 11{,}9$.

À pH = 7, d'après la relation de Henderson :

$$\frac{[\mathrm{O^{\bullet-}}]}{[\mathrm{HO^{\bullet}}]} = 10^{\,\mathrm{pH} - pK_a} = 10^{\,7 - 11{,}9} = 10^{-4{,}9}$$

$$\boxed{\frac{[\mathrm{O^{\bullet-}}]}{[\mathrm{HO^{\bullet}}]} \approx 1{,}3\times10^{-5} \ll 1}$$

À 298 K et pH 7, la forme O•⁻ est donc négligeable devant HO• in vivo.

### Q17
#### Solution
Réaction (sens de la dissociation de l'acide) :

$$\mathrm{HO_2^{\bullet} + H_2O \rightleftharpoons O_2^{\bullet-} + H_3O^+}$$

Enthalpie libre standard de réaction :

$$\Delta_r G° = \Delta_f G°(\mathrm{O_2^{\bullet-}}) + \Delta_f G°(\mathrm{H^+}) - \Delta_f G°(\mathrm{HO_2^{\bullet}}) = 31{,}77 + 0 - 5{,}02$$

$$\boxed{\Delta_r G° = 26{,}75\ \mathrm{kJ\,mol^{-1}} \approx 26{,}8\ \mathrm{kJ\,mol^{-1}}}$$

On retrouve le pKa :

$$pK_a = \frac{\Delta_r G°}{2{,}3\,RT} = \frac{26\,750}{2{,}3 \times 8{,}31 \times 298} \approx 4{,}7$$

$$\boxed{pK_a(\mathrm{HO_2^{\bullet}/O_2^{\bullet-}}) = 4{,}7\ \text{à}\ 298\ \mathrm{K}}$$

### Q18
#### Solution
$\Delta_r G° = \Delta_r H° - T\Delta_r S°$, donc :

$$\Delta_r S° = \frac{\Delta_r H° - \Delta_r G°}{T} = \frac{(454{,}20 - 26{,}75)\times10^{3}}{298}$$

$$\boxed{\Delta_r S° \approx +1{,}43\times10^{3}\ \mathrm{J\,K^{-1}\,mol^{-1}} = +1{,}43\ \mathrm{kJ\,K^{-1}\,mol^{-1}}}$$

Le signe est **positif** : la dissociation de l'acide transforme une molécule neutre en deux ions ($\mathrm{H^+ + O_2^{\bullet-}}$), le nombre d'entités indépendantes augmente, le désordre augmente.

### Q19
#### Solution
Demi-équation (vi) :

$$\mathrm{(vi)\quad HO_2^{\bullet} + H^+ + e^- \rightarrow H_2O_2}$$

(vi) = (ii) + dissociation acide $\mathrm{HO_2^{\bullet} \rightarrow O_2^{\bullet-} + H^+}$ (le couple (ii) étant $\mathrm{O_2^{\bullet-} + 2H^+ + e^- \rightarrow H_2O_2}$). D'où :

$$\Delta_r G°_{vi} = -F E°_{ii} + 2{,}3\,RT\,pK_a = -F E°_{vi}$$

$$E°_{vi} = E°_{ii} - \frac{2{,}3\,RT}{F}\,pK_a = 1{,}77 - 0{,}06 \times 4{,}7 = 1{,}77 - 0{,}28$$

$$\boxed{E°_{vi} \approx 1{,}49\ \mathrm{V}\ \text{à}\ 298\ \mathrm{K}}$$

### Q20
#### Solution
(vi) fait intervenir 1 H⁺ et 1 e⁻ (rapport 1:1), donc, comme en Q15 :

$$\boxed{E'°_{vi,\mathrm{pH}} = E°_{vi} - 0{,}06\,\mathrm{pH}}$$

À pH 7, potentiel standard biologique :

$$E'°_{vi} = 1{,}49 - 0{,}06 \times 7 = 1{,}49 - 0{,}42$$

$$\boxed{E'°_{vi}(\mathrm{HO_2^{\bullet}/H_2O_2}) \approx 1{,}07\ \mathrm{V}}$$

Comparaison à pH 7 (plus E'° est élevé, plus la forme oxydante est puissante) :

$$E'°_{iv}(\mathrm{HO^{\bullet}/H_2O}) = 2{,}34\ \mathrm{V} > E'°_{vi}(\mathrm{HO_2^{\bullet}/H_2O_2}) = 1{,}07\ \mathrm{V} > E'°_{ii}(\mathrm{O_2^{\bullet-}/H_2O_2}) = 0{,}93\ \mathrm{V}$$

$$\boxed{\text{À pH 7, HO}^{\bullet}\text{ est plus oxydant que }\mathrm{HO_2^{\bullet}}\text{ et }\mathrm{O_2^{\bullet-}}}$$

**Partie III — Génération du radical hydroxyle par radiolyse de l'eau.** Décroissance radioactive du ⁶⁰Co, réactions primaires et secondaires de la radiolyse, principe de la Streak-Camera, piégeage de HO• par les ions carbonate.

### Q21
#### Solution
Le cobalt naturel ne comporte qu'un seul isotope stable, ⁵⁹Co ; de nombreux isotopes radioactifs artificiels existent, dont ⁶⁰Co. ⁵⁹Co et ⁶⁰Co ont le même nombre de protons Z = 27 (mêmes propriétés chimiques) mais des nombres de masse différents : ce sont des **isotopes**. ⁵⁹Co possède N = 32 neutrons (noyau stable), ⁶⁰Co possède N = 33 neutrons (noyau radioactif, émetteur β⁻).

Décroissance du premier ordre : $k = \ln 2 / T$. Avec $T = 5{,}27\ \mathrm{a} = 5{,}27 \times 3{,}156\times10^{7}\ \mathrm{s} = 1{,}66\times10^{8}\ \mathrm{s}$ :

$$k = \frac{\ln 2}{1{,}66\times10^{8}}$$

$$\boxed{k \approx 4{,}2\times10^{-9}\ \mathrm{s^{-1}} \quad (\approx 0{,}13\ \mathrm{a^{-1}})}$$

### Q22
#### Solution
Processus primaires (document 1 : ruptures homolytiques / ionisation) :

$$\mathrm{H_2O \rightarrow H_2O^*}$$

$$\mathrm{H_2O \rightarrow H_2O^{\bullet+} + e^-}$$

$$\mathrm{e^- \rightarrow e^-_{aq}}$$

Processus secondaires conduisant aux espèces observées (HO•, H•, H₂O₂, H₂, HO₂•) :

$$\mathrm{H_2O^{\bullet+} + H_2O \rightarrow HO^{\bullet} + H_3O^+}$$

$$\mathrm{H_2O^* \rightarrow HO^{\bullet} + H^{\bullet}}$$

$$\mathrm{e^-_{aq} + H_2O \rightarrow H^{\bullet} + HO^-}$$

$$\mathrm{H^{\bullet} + O_2 \rightarrow HO_2^{\bullet}}$$

$$\mathrm{e^-_{aq} + O_2 \rightarrow O_2^{\bullet-}}$$

Recombinations (ruptures homolytiques inverses) :

$$\mathrm{2\,HO^{\bullet} \rightarrow H_2O_2}$$

$$\mathrm{2\,H^{\bullet} \rightarrow H_2}$$

$$\mathrm{HO^{\bullet} + HO_2^{\bullet} \rightarrow H_2O_2 + O_2}$$

Ces réactions expliquent la distribution observée 1 µs après le passage du rayonnement.

### Q23
#### Solution
HO• absorbe à 234 nm (document 5), mais le domaine spectral de la Streak-Camera C7700 est **250 nm – 850 nm** (document 6) : 234 nm est hors de la gamme de détection. On ne peut donc pas détecter directement HO• avec cette caméra ; on le convertit d'abord en une espèce absorbant dans la gamme, par exemple CO₃•⁻ (absorption à 600 nm) par réaction avec les ions carbonate (Q24).

### Q24
#### Solution
Réaction quantitative de piégeage :

$$\boxed{\mathrm{HO^{\bullet} + CO_3^{2-} \rightarrow CO_3^{\bullet-} + HO^-}}$$

### Q25
#### Solution
L'absorbance à 600 nm ne monte pas instantanément après le pulse car CO₃•⁻ n'est pas créé directement par le rayonnement : il faut d'abord que le pulse génère HO•, puis que HO• réagisse avec CO₃²⁻ (Q24). La caméra a un temps de réponse rapide (3,7 ps), mais la réaction de piégeage possède sa propre cinétique (finie) : la montée de A(600 nm) reflète la cinétique de $\mathrm{HO^{\bullet} + CO_3^{2-}}$.

Spectre à 2 µs après le pulse : bande d'absorption de CO₃•⁻ avec

$$\boxed{\lambda_{\max} = 600\ \mathrm{nm}}$$

La valeur de l'absorbance maximale $A_{\max}(600\ \mathrm{nm})$ à 2 µs se lit sur le document 9 (profil cinétique, image 2D non OCRisée) : elle n'est pas déductible du texte seul (limite signalée dans la revue). Allure : une cloche centrée sur 600 nm.

**Partie IV — Production du radical hydroxyle en photocatalyse.** Semi-conducteur CeO₂, structure fluorine, masse volumique, rayons ioniques et compacité.

### Q26
#### Solution
Les photocatalyseurs usuels (TiO₂, CeO₂) ont une large bande interdite et n'absorbent que les photons UV (λ ≲ 390 nm), qui ne représentent qu'environ **4 à 5 %** de l'énergie du spectre solaire au sol, alors que le visible (400–800 nm) en représente environ **45 %**. Élargir la réponse spectrale au visible permettrait d'utiliser directement l'énergie solaire (abondante et gratuite) au lieu de lampes UV artificielles (coûteuses en énergie), avec un bien meilleur rendement global de dépollution.

### Q27
#### Solution
Dans CeO₂, l'oxygène est au degré d'oxydation −II, donc :

$$\boxed{\text{le cérium est au nombre d'oxydation} +\mathrm{IV}}$$

Ce (Z = 58) : configuration électronique externe $\mathrm{[Xe]\,4f^1\,5d^1\,6s^2}$. L'ion Ce⁴⁺ a la configuration $\mathrm{[Xe]}$ du xénon (couche 4f vide) : configuration de gaz noble, particulièrement stable, ce qui explique la stabilité du nombre d'oxydation +IV. Le cérium appartient au **bloc f** (lanthanides).

### Q28
#### Solution
Structure fluorine (type CaF₂) : les cations Ce⁴⁺ forment le réseau **cubique à faces centrées** (cfc) et les anions O²⁻ occupent **tous les sites interstitiels tétraédriques** (8 par maille, aux positions du type (¼,¼,¼)). Nombre d'entités par maille : Ce⁴⁺ : 8 coins × ⅛ + 6 faces × ½ = 4 ; O²⁻ : 8 × 1 = 8, soit **Z = 4** unités CeO₂ par maille.

```
        maille cubique (arête a), Ce⁴⁺ en cfc :
        • coins et centres de faces  →  4 Ce⁴⁺
        • 8 sites tétraédriques (¼,¼,¼)-type  →  8 O²⁻
        • chaque Ce⁴⁺ est au centre d'un cube de 8 O²⁻
        • chaque O²⁻ est au centre d'un tétraèdre de 4 Ce⁴⁺
```

Coordinences (nombre de voisins de charge opposée) :

$$\boxed{\text{coordinence de Ce}^{4+} = 8}$$

$$\boxed{\text{coordinence de O}^{2-} = 4}$$

Justification : un anion en site tétraédrique a 4 cations aux sommets du tétraèdre ; dans la structure fluorine, chaque nœud du réseau cfc est entouré de 8 sites tétraédriques occupés (cube de coordination 8).

### Q29
#### Solution
Masse molaire : $M(\mathrm{CeO_2}) = 140{,}1 + 2 \times 16{,}0 = 172{,}1\ \mathrm{g\,mol^{-1}}$. Avec Z = 4 et $a = 0{,}541\ \mathrm{nm} = 5{,}41\times10^{-10}\ \mathrm{m}$ :

$$\rho = \frac{Z\,M}{N_A\,a^3} = \frac{4 \times 172{,}1\times10^{-3}}{6{,}02\times10^{23} \times (5{,}41\times10^{-10})^3}$$

$$\boxed{\rho \approx 7{,}2\times10^{3}\ \mathrm{kg\,m^{-3}} \quad (\approx 7{,}2\ \mathrm{g\,cm^{-3}})}$$

### Q30
#### Solution
Dans la structure fluorine, le contact cation–anion se fait suivant la direction ⟨111⟩ (diagonale du petit cube) : le cation en (0,0,0) et l'anion en (¼,¼,¼) sont tangents, donc :

$$r_+ + r_- = \frac{a\sqrt{3}}{4} = \frac{0{,}541 \times 1{,}732}{4} \approx 0{,}234\ \mathrm{nm}$$

$$r_+ = 0{,}234 - 0{,}140$$

$$\boxed{r_+ \approx 0{,}094\ \mathrm{nm} = 94\ \mathrm{pm}}$$

Compacité (4 Ce⁴⁺ et 8 O²⁻ par maille) :

$$C = \frac{4\times\frac{4}{3}\pi r_+^3 + 8\times\frac{4}{3}\pi r_-^3}{a^3} = \frac{\frac{4}{3}\pi\,(4 r_+^3 + 8 r_-^3)}{a^3}$$

$$C = \frac{4{,}19 \times \left(4\times(0{,}094)^3 + 8\times(0{,}140)^3\right)}{(0{,}541)^3} \approx \frac{0{,}106}{0{,}158}$$

$$\boxed{C \approx 0{,}67}$$

## Problème 2 — Synthèse de l'oséltamivir

**Partie I — Synthèse industrielle du phosphate d'oséltamivir.** L'acide shikimique est transformé en 13 étapes (schéma 1) ; on étudie ici les premières étapes (composé bicyclique 3, schéma 2), la séquence menant à l'azoture 8 (schéma 3), la réaction de Staudinger (schéma 4) et les dernières étapes (schéma 5).

### Q31
#### Solution
L'acide shikimique est l'acide (3R,4S,5R)-3,4,5-trihydroxycyclohex-1-ène-1-carboxylique (C₇H₁₀O₅) :

```
            COOH
             |
        C6   C1 = C2
        |         |
       (C5)–OH   C3–OH
             \   /
              C4–OH
   3 atomes de carbone stéréogènes : C3, C4, C5 (chacun porte OH et H)
```

Les carbones C3, C4 et C5 sont stéréogènes (4 substituants différents) et la molécule ne possède aucun plan de symétrie (la double liaison C1=C2 porte le COOH) : l'acide shikimique est **chiral** (8 stéréoisomères possibles, 2³).

Son **énantiomère** est l'image dans un miroir, de configurations inversées : acide (3S,4R,5S)-3,4,5-trihydroxycyclohex-1-ène-1-carboxylique (les trois OH et H sont échangés en chaque centre).

### Q32
#### Solution
Groupes caractéristiques de l'acide shikimique :

- **acide carboxylique** –COOH (en C1) ;
- **trois fonctions alcool** secondaires –OH (en C3, C4, C5) ;
- **une double liaison C=C** (alcène en C1–C2), conjuguée avec le C=O de l'acide : c'est un acide **α,β-insaturé**.

### Q33
#### Solution
L'acide shikimique possède les chromophores O–H (acide et alcools), C=O (acide) et C=C. D'après la table IR fournie en données :

- la bande large et intense à **2 500 – 3 300 cm⁻¹** est la vibration d'élongation **ν(O–H) de l'acide carboxylique** (liaison hydrogène) ;
- la bande intense à **1 690 – 1 715 cm⁻¹** est la vibration d'élongation **ν(C=O) de l'acide conjugué** (α,β-insaturé).

Les deux flèches du document 10 désignent ces deux bandes (la correspondance flèche/bande exacte et les nombres d'onde précis se lisent sur le spectre, image non OCRisée — limite signalée dans la revue).

### Q34
#### Solution
Schéma de Lewis de SOCl₂ (26 électrons de valence) : S central, double liaison S=O, deux liaisons simples S–Cl, un doublet non liant sur S (et 2 doublets sur O, 3 sur chaque Cl) :

$$\mathrm{O = S^{\bullet\bullet}(-Cl)_2}$$

VSEPR : 4 doublets autour de S dont 1 non liant → famille **AX₃E** → géométrie **pyramidale trigonale**. Angles théoriques : disposition tétraédrique, soit environ **109°28′** (en pratique légèrement inférieurs à 109,5°, le doublet non liant repoussant davantage les liaisons).

Polarité : avec χ(O) = 3,4, χ(Cl) = 3,2 > χ(S) = 2,6, les trois liaisons sont polarisées vers les ligands ; la géométrie pyramidale et la présence du doublet non liant donnent une résultante non nulle :

$$\boxed{\text{SOCl}_2 \text{ est polaire } (\mu \neq 0)}$$

### Q35
#### Solution
Sur le schéma 2 (image non OCRisée), 1 et 2 sont les deux intermédiaires de la séquence en 3 étapes acide shikimique → 3 bicyclique. Lecture déduite du texte (SOCl₂ étudié en Q34, « alcool 3 » en Q37) : la première étape est l'estérification de l'acide shikimique, la seconde la chloration d'un groupe –OH par SOCl₂ (réaction classique R–OH → R–Cl) :

- **1 = shikimate d'éthyle** (ester éthylique de l'acide shikimique) ;
- **2 = chlorure d'alkyle** correspondant (un –OH du shikimate d'éthyle remplacé par –Cl).

(Les structures dessinées exactes se lisent sur le schéma 2 — limite signalée dans la revue.)

### Q36
#### Solution
La formation du composé bicyclique 3 à partir de 2 est une **substitution nucléophile intramoléculaire (SN2, Williamson)** : l'alcoolate voisin du C–Cl attaque le carbone chloré, avec départ de Cl⁻, ce qui ferme un cycle à 3 atomes. La fonction créée est une fonction **éther-oxyde, ici un époxyde (oxirane ponté)** :

$$\boxed{\text{fonction créée : époxyde (pont oxygène)}}$$

Conditions expérimentales : milieu **basique** (soude NaOH, potasse KOH, ou NaH dans un solvant anhydre), qui déprotonne l'alcool en alcoolate, nucléophile ; SN2 intramoléculaire favorisée par la proximité des deux fonctions.

### Q37
#### Solution
Équation de la mésylation :

$$\mathrm{R-OH + CH_3SO_2Cl \xrightarrow{Et_3N} R-O-SO_2CH_3 + HCl}$$

(avec R = squelette du composé 3). La triéthylamine Et₃N est une **base auxiliaire** : elle capte le HCl formé ($\mathrm{Et_3N + HCl \rightarrow Et_3NH^+Cl^-}$), évitant un milieu acide qui dégraderait le substrat (ouverture de l'époxyde, hydrolyse, etc.).

### Q38
#### Solution
Le composé 5 est traité en milieu basique pour donner 6, qui évolue spontanément vers 7 : 5 possède un groupe –OH acide (pKa d'un alcool ≈ 15,5 d'après la table : CH₃OH/CH₃O⁻) ; la base le déprotonne :

$$\boxed{\text{6 = alcoolate de 5 } (\mathrm{R-O^-})}$$

Base proposée (table des pKa) : il faut une base dont l'acide conjugué a un pKa **nettement supérieur à 15,5** pour une déprotonation totale et sélective. Le couple $[(\mathrm{CH_3})_2\mathrm{CH}]_2\mathrm{NH} / [(\mathrm{CH_3})_2\mathrm{CH}]_2\mathrm{N^-}$ (pKa = 36, c'est-à-dire le LDA, diisopropylamidure de lithium) convient :

$$\boxed{\text{base : } [(\mathrm{CH_3})_2\mathrm{CH}]_2\mathrm{N^-}\ \text{(LDA, pKa 36 ≫ 15,5)}}$$

La triéthylamine (pKa 10,8) est insuffisante ; les bases de la table de pKa inférieur à 15,5 ne déprotonneraient pas l'alcool.

### Q39
#### Solution
Intérêt du mésylate : –OH est un **mauvais nucléofuge** (HO⁻ est une base forte, pKa de H₂O ≈ 15,7). Le mésylate –OSO₂CH₃ est un excellent nucléofuge : MsO⁻ est la base conjuguée de l'acide méthanesulfonique CH₃SO₃H (pKa = −2,6), acide fort, donc base très faible (doc 11 : un bon nucléofuge est la base conjuguée d'un acide fort).

Autres réactifs possibles a priori (d'après la table des pKa, tout réactif donnant un groupe partant, base conjuguée d'un acide fort) : chlorure de **tosyle** TsCl (CH₃C₆H₄SO₃⁻, pKa = −6,5), chlorure d'acyle ou SOCl₂ (Cl⁻, pKa de HCl = −8), anhydride triflique (CF₃SO₃⁻, pKa = −14).

Interprétation du choix de MsCl : compromis idéal entre labilité suffisante pour la SN2 et sélectivité — un nucléofuge trop labile (triflate, pKa −14) peut, d'après le document 11, conduire à la perte de l'information stéréochimique (passage par carbocation) lorsqu'il est porté par un centre stéréogène ; le mésylate, moins labile, préserve la stéréochimie, et il est peu coûteux et maniable.

### Q40
#### Solution
L'alcoolate 6 évolue spontanément vers 7 par **SN2 intramoléculaire** : l'oxygène de l'alcoolate attaque le carbone portant le groupe partant (mésylate), avec départ de MsO⁻, ce qui ferme le pont éther/époxyde du bicyclique 7 (C₁₄H₂₂O₄) :

$$\boxed{\text{7 = composé bicyclique obtenu par cyclisation SN2 de 6}}$$

Stéréosélectivité : la SN2 s'effectue par attaque **en face arrière** du groupe partant, avec inversion de configuration au carbone attaqué ; une seule face étant accessible (géométrie contrainte du substrat), un **seul stéréoisomère** est formé. (La structure dessinée de 7 se lit sur le schéma 3, image non OCRisée — limite signalée dans la revue.)

### Q41
#### Solution
Ion azoture N₃⁻ (16 électrons de valence). Trois structures limites respectant l'octet pour tous les atomes :

$$\mathrm{^{-}N = N^{+} = N^{-}} \qquad (\text{charges } -1,\,+1,\,-1)$$

$$\mathrm{N \equiv N^{+} - N^{2-}} \qquad (\text{charges } 0,\,+1,\,-2)$$

$$\mathrm{N^{2-} - N^{+} \equiv N} \qquad (\text{charges } -2,\,+1,\,0)$$

La plus contributive est la première, **symétrique** $\mathrm{^{-}N=N^{+}=N^{-}}$ : elle minimise les charges formelles (valeurs absolues ≤ 1, contre 2 pour les deux autres), respecte l'octet partout et place les charges négatives sur les atomes terminaux.

### Q42
#### Solution
Le composé 7 est traité par NaN₃ : ouverture **SN2 de l'époxyde** par l'azoture (nucléophile), avec inversion au carbone attaqué. Le produit majoritaire 8 correspond à l'attaque sur un des deux carbones de l'oxirane ; l'isomère 8bis est le **régioisomère** obtenu par attaque de N₃⁻ sur l'autre carbone de l'époxyde :

$$\boxed{\text{8bis = régioisomère de 8 (N}_3\text{ porté par l'autre carbone de l'ancien oxirane)}}$$

(Les positions exactes de N₃ dans 8 et 8bis se lisent sur le schéma 3, image non OCRisée — limite signalée dans la revue.)

### Q43
#### Solution
D'après le document 12, la première étape de la réaction de Staudinger est l'addition nucléophile de la triphénylphosphine sur l'azoture (avec départ de N₂), qui conduit à un **iminophosphorane** (phosphazène) :

$$\boxed{\text{9 = iminophosphorane } \mathrm{R-N=P(C_6H_5)_3}}$$

(R = squelette carboné du composé 8 portant l'azoture.)

### Q44
#### Solution
Mécanisme de la cyclisation de 9 en aziridine 10 (le groupement –OH joue le même rôle que l'eau dans la seconde étape de Staudinger, mais en intramoléculaire, d'où l'instabilité de 9) :

1. Addition intramoléculaire de l'OH sur la liaison P=N : l'oxygène attaque le phosphore et l'azote attaque le carbone voisin portant l'OH, formant un **cycle à 4 atomes P–O–C–N** (oxazaphosphetane, analogue de l'intermédiaire de la Staudinger avec l'eau) ;
2. Fragmentation de ce cycle : formation de la double liaison **P=O** (sous-produit Ph₃P=O) et de la liaison **N–C** intramoléculaire, ce qui ferme le cycle à 3 sommets.

$$\boxed{\mathrm{9 \rightarrow aziridine\ 10 + Ph_3P=O}}$$

L'aziridine 10 est le cycle à 3 atomes C–C–N (l'azote du cycle provient du groupement iminophosphorane).

### Q45
#### Solution
L'acide phosphorique H₃PO₄ est un acide : il protonne une amine. Pour que H₃PO₄ donne **directement** le phosphate d'oséltamivir (sel [oséltamivirH]⁺[H₂PO₄]⁻), le composé 11 doit être l'oséltamivir sous forme de **base libre** (amine primaire) :

$$\boxed{\text{11 = oséltamivir (base libre) } \mathrm{R-NH_2}}$$

$$\mathrm{R-NH_2 + H_3PO_4 \rightarrow [R-NH_3]^+[H_2PO_4]^-}$$

Structure de 11 (oséltamivir) : ester éthylique d'un cyclohex-1-ène-1-carboxylate portant en C3 un groupe 3-pentyloxy, en C4 un groupe acétamido –NHCOCH₃ et en C5 le groupe amine –NH₂.

### Q46
#### Solution
D'après le document 13, NH₃ n'est pas envisageable : l'amine primaire formée (11) est **plus nucléophile que NH₃**, donc elle réagit à son tour sur l'aziridine 10 → polyalkylation et mélange d'amines primaire, secondaire et tertiaire.

Séquence proposée avec un équivalent masqué de NH₂ (tableau du document 13) : ouverture SN2 de l'aziridine 10 par l'ion benzènesulfonamide, puis coupure du groupe protecteur :

$$\mathrm{10 + C_6H_5SO_2NH^- \rightarrow R-NH-SO_2C_6H_5 \quad (intermédiaire\ N\text{-sulfonylé})}$$

$$\mathrm{R-NH-SO_2C_6H_5 \xrightarrow{Na,\,NH_3(l)} R-NH_2\ (= 11) + C_6H_5SO_2^-Na^+}$$

Autres voies du tableau : N₃⁻ (SN2) puis LiAlH₄ ; NH₂CONH₂ (urée, SN1) puis KOH/H₂O ; NO₂⁻ puis réduction (H₂/Ni, Fe/CH₃CO₂H, LiAlH₄).

### Q47
#### Solution
Dans la table RMN fournie, la plage **4,6 – 7,0 ppm** correspond aux protons vinyliques RCH=CHR′. Le signal à δ = 6,87 ppm (intégration 1H) est donc attribué au **proton vinylique =CH– du cycle cyclohex-1-ène** de l'oséltamivir (le =CH– porteur de l'ester, en C2).

Multiplicité : **doublet** car ce proton ne couple significativement qu'avec un seul proton voisin (couplage vicinal/allylique faible, J = 2,1 Hz) ; il n'a pas d'autre voisin magnétique (l'autre carbone de la double liaison est substitué par CO₂Et).

**Partie II — Modification de Karpf et Trussardi.** Cette variante évite les azotures : l'intermédiaire 7 est transformé en imine 14 (schéma 6), puis en aziridine 16 (schéma 7).

### Q48
#### Solution
D'après le document 14, une imine s'obtient par condensation d'une **amine primaire** avec un **composé carbonylé** (aldéhyde ou cétone), avec élimination d'eau, en milieu légèrement acide (pH optimal 4–5). Le réactif 13 est donc :

$$\boxed{\text{13 = un aldéhyde ou une cétone } \mathrm{R-CHO\ ou\ R_2C=O}}$$

Distillation hétéroazéotropique : l'eau formée au cours de la condensation est entraînée sous forme d'**azéotrope eau–solvant organique** (par exemple toluène, ou benzène) que l'on distille en continu (montage de Dean-Stark). Rôle : éliminer l'eau au fur et à mesure, donc déplacer l'équilibre (réaction équilibrée) vers la formation de l'imine 14 (loi de Le Chatelier) et améliorer le rendement.

### Q49
#### Solution
La configuration de la double liaison C=N se détermine comme celle d'une double liaison C=C, par les règles de Cahn-Ingold-Prelog — avec, sur l'azote, le **doublet non liant de priorité la plus faible**.

L'imine 14 est de configuration **E** : les groupes de plus haute priorité, situés de part et d'autre de C=N, sont placés de part et d'autre de la double liaison, ce qui minimise les répulsions stériques entre substituants encombrés (stéréoisomère thermodynamiquement favorisé).

$$\boxed{\text{configuration } E}$$

(La configuration exacte dessinée sur le schéma 6, image non OCRisée, est cohérente avec E — limite signalée dans la revue.)

### Q50
#### Solution
Formation de l'aziridine 16 à partir de 15 : **cyclisation intramoléculaire par SN2** — l'atome d'azote (nucléophile, sous forme d'amine/amidure après déprotonation) attaque en face arrière le carbone portant le nucléofuge, avec départ de ce groupe et inversion de configuration au carbone attaqué ; il se forme le cycle à 3 sommets C–C–N de l'aziridine 16.

$$\boxed{\mathrm{15 \xrightarrow{SN2\ intramoléculaire} aziridine\ 16 + \text{groupe partant}^{-}}}$$

(La structure exacte de 15 se lit sur le schéma 7, image non OCRisée — limite signalée dans la revue.)

### Q51
#### Solution
Le produit 18 est l'intermédiaire obtenu à la suite de l'aziridine 16 dans le schéma 7 (image non OCRisée) : la lecture de sa structure exacte n'est pas déductible du texte seul. Méthode : suivre les étapes du schéma 7 (ouverture de l'aziridine 16 par un équivalent masqué de NH₂, acétylation, hydrolyse éventuelle) jusqu'au phosphate d'oséltamivir. **Limite signalée dans la revue.**

## Bilan

- **Problème 1, Partie I (OM et spectroscopies)** : interaction OA–OA = même symétrie + énergies voisines (H 1s / O 2p_y → σ, σ\*) ; HO• : 7 e⁻ de valence, configuration $(1\sigma)^2(2\sigma)^2(\pi_x)^2(\pi_z)^1$, indice de liaison 1, électron célibataire sur O (π non liante), liaison polarisée O^δ−–H^δ+ ; transition π→σ\* à 160 nm (gaz), déplacée à 234 nm en solution (solvatation de l'état excité) ; RPE = détection des électrons célibataires (effet Zeeman), piégeage à basse température ; HO• et HS• isoélectroniques ; vibration O–H à 3570 cm⁻¹ détectée en IR.
- **Problème 1, Partie II (électrochimie biologique)** : réduction de O₂ en 4 étapes monoélectroniques, (v) = somme, E'°_v = moyenne des E'° (0,81 V) ; E° grandeur intensive (rapport de deux extensives) ; dimérisation 2 HO• → H₂O₂, ΔrG'° = F(E'°_iii − E'°_iv) = −2,04 F, K'° ≈ 10³⁴ (quantitative, couplage des SOMO en liaison σ) ; Nernst avec H⁺/e⁻ 1:1 → E'°(pH) = E° − 0,06 pH, E°_iv = 2,76 V ; pKa = 11,9 → O•⁻ négligeable à pH 7 (10⁻⁴·⁹) ; ΔrG°(HO₂•) = 26,75 kJ/mol → pKa = 4,7 ; ΔrS° = +1,43 kJ/K/mol ; E°_vi = E°_ii − 0,06 pKa = 1,49 V, E'°_vi(pH 7) = 1,07 V < E'°_iv = 2,34 V : HO• reste le plus oxydant à pH 7.
- **Problème 1, Partie III (radiolyse)** : isotopes (même Z, N différents), k = ln2/T ≈ 4,2×10⁻⁹ s⁻¹ pour ⁶⁰Co ; réactions primaires (H₂O•+, e⁻_aq) et secondaires (HO•, H•, HO₂•, puis H₂O₂ et H₂ par recombinaison) ; la Streak-Camera C7700 (250–850 nm) ne voit pas HO• (234 nm) → piégeage par CO₃²⁻ en CO₃•⁻ (600 nm), dont la montée reflète la cinétique de piégeage.
- **Problème 1, Partie IV (cérine)** : réponse spectrale à élargir au visible (UV solaire ≈ 5 % vs visible ≈ 45 %) ; Ce⁴⁺ = [Xe], bloc f ; structure fluorine (Ce⁴⁺ cfc, O²⁻ dans les 8 sites tétraédriques, Z = 4, coordinences 8 et 4) ; ρ ≈ 7,2×10³ kg/m³ ; r₊ + r₋ = a√3/4 → r₊ ≈ 94 pm ; compacité C ≈ 0,67.
- **Problème 2 (synthèse organique)** : chiralité de l'acide shikimique (3 centres stéréogènes) ; groupes COOH, 3 alcools, C=C conjugué ; IR : ν(O–H) acide 2500–3300 cm⁻¹, ν(C=O) acide conjugué 1690–1715 cm⁻¹ ; SOCl₂ : AX₃E, pyramide trigonale, polaire ; mésylation (bon nucléofuge, base conjuguée d'acide fort, pKa MsOH = −2,6) ; SN2 intramoléculaire (Williamson → époxyde/cyclisation, inversion, stéréosélectivité) ; résonance de N₃⁻ (forme symétrique ⁻N=N⁺=N⁻ la plus contributive) ; Staudinger : iminophosphorane R–N=PPh₃ puis hydrolyse/cyclisation intramoléculaire → aziridine + Ph₃P=O ; amine primaire par NH₂ masqué (polyalkylation de NH₃) ; RMN : proton vinylique à 6,87 ppm (doublet, J = 2,1 Hz) ; imine par condensation aldéhyde/cétone + amine, Dean-Stark (élimination de l'eau), configuration E.
- **Limites** : document 2 (diagramme d'OM, reconstruit en standard), documents 7–9 (Streak-Camera : A_max non lisible), document 10 (positions des flèches IR), schémas 1–7 (structures des composés 1, 2, 6, 7, 8bis, 15, 18 non OCRisées) → méthodes et réponses déductibles du texte données, limites détaillées dans la revue.
