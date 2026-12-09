# CCINP TPC — Chimie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2025 (code TPC3C, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants** et **51 questions**, avec les données rassemblées en fin de sujet (constantes physiques, masses molaires, rayons ioniques, grandeurs thermodynamiques standard, potentiels standard, pKs, Ke, tables spectrales IR/RMN, fiches de données de sécurité, glossaire).

**Découpage et notions mobilisées** :

- **Problème 1 — L'eau, de son traitement à son utilisation comme source d'énergie (Q1–Q26)** : cristallographie (structure type NaCl de CaO, coordinence, population, masse volumique), thermochimie (loi de Hess, variance, approximation d'Ellingham, pression de CO₂ à l'équilibre), thermochimie des transformations (bilan thermique adiabatique de l'extinction de la chaux), équilibres de précipitation (Ks de Ca(OH)₂, solubilité, pH), diagrammes E–pH (zinc, pentes de Nernst), cinétique en réacteur ouvert parfaitement agité (bilan de matière, temps de passage, taux de conversion), adsorption (modèle de Langmuir, linéarisation), thermodynamique des solutions (potentiel chimique, osmosis, pression osmotique, loi de van't Hoff), électrochimie (couple AgCl/Ag, pile de concentration à électrodialyse inverse) ;
- **Problème 2 — Synthèse du (−)-spirangien A (Q27–Q51)** : stéréochimie (pouvoir rotatoire, centres stéréogènes, descripteurs CIP), estérification de Fischer et mécanisme, réduction d'ester par le borane (mécanisme, chimiosélectivité), orbitales frontalières (contrôle orbitalaire vs contrôle de charge), stratégie de synthèse (protection/déprotection TBS, méthylation, oxydation de Swern, réaction de Wittig stéréosélective), spectroscopie RMN ¹H (attribution, couplages, stéréochimie de la double liaison), chimie organométallique (magnésien, ligands TMEDA/AsPh₃, couplage de Stille, catalyse au fer et cycle catalytique).

**Difficulté et gestion du temps** : 4 h pour deux problèmes et 51 questions, soit environ 4–5 minutes par question en moyenne. Les questions de calcul direct (Q3, Q5, Q9, Q11, Q12, Q15, Q22, Q23, Q24) et de cours (Q2, Q6, Q27, Q46, Q50) rapportent vite : les faire en priorité. Le problème 1 est plus calculatoire, le problème 2 plus « mécanismes et raisonnement » (Q32, Q33, Q35–Q37, Q42, Q43 demandent du recul). **Questions abordables à ne pas laisser passer** : Q1–Q6, Q9, Q11–Q13, Q16–Q17, Q19–Q21, Q24, Q27–Q31, Q34, Q38, Q40, Q46–Q50.

**Limite de la source** : extraction texte sans OCR ; les figures (diagramme E–pH, schémas, structures topologiques, isothermes, spectre RMN, cycle catalytique) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Problème 1 — L'eau, de son traitement à son utilisation comme source d'énergie

**Partie I — Le traitement de l'eau usée**

**I.1 — Traitement par chaulage**

**I.1.1 — Étude de la chaux vive**

> Rappel de cours : dans une structure type **NaCl**, l'un des ions occupe un réseau cubique faces centrées et l'autre occupe **tous les sites octaédriques** de ce réseau (milieux des arêtes + centre du cube). Chaque ion a 6 plus proches voisins (coordinence 6). Contributions à la population d'une maille : sommet = 1/8, face = 1/2, arête = 1/4, centre = 1. Dans cette structure, cation et anion se touchent suivant une **arête** : $a = 2(r_+ + r_-)$.

### Q1
> [!INDICATION]
> Reconnaître la structure type NaCl : un ion en cubique faces centrées, l'autre dans tous les sites octaédriques.

> [!INDICATION]
> Placer les anions O²⁻ aux sommets et aux centres des faces ; les sites octaédriques sont les milieux des 12 arêtes et le centre du cube.

#### Solution
La chaux vive adopte la structure **type NaCl (roche sel)** : les anions O²⁻ forment le réseau cubique faces centrées et les cations Ca²⁺ occupent tous les sites octaédriques.

```text
        O²⁻ aux sommets et aux centres des faces (cubique F)
        Ca²⁺ aux milieux des 12 arêtes et au centre du cube (sites octaédriques)

              O²⁻ ─────────── O²⁻
             /│              /│
            / │             / │
         O²⁻ ─────────── O²⁻ │
         │   │           │   │
         │   Ca²⁺        │   O²⁻   (Ca²⁺ au centre ; O²⁻ au centre des faces)
         │  /            │  /
         │ /             │ /
         O²⁻ ─────────── O²⁻
        (Ca²⁺ aux milieux des arêtes, non dessinés ici)
```

> [!METHODE]
> Pour une structure ionique de type NaCl, retenir : coordinence 6, Z = 4, et contact ionique suivant une arête ($a = 2(r_+ + r_-)$).

### Q2
> [!INDICATION]
> La coordinence est le nombre de plus proches voisins de chaque ion (géométrie autour de l'ion).

> [!INDICATION]
> Population : sommer les contributions (sommet 1/8, face 1/2, arête 1/4, centre 1) pour chaque type d'ion.

#### Solution
Chaque ion est au centre d'un octaèdre de 6 contre-ions : **coordinence 6** (structure 6:6).

Population : anions : $8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ ; cations : $12\times\frac{1}{4} + 1 = 4$.

$$\boxed{Z = 4\ \text{unités CaO par maille}}$$

### Q3
> [!INDICATION]
> Dans la structure NaCl, les ions se touchent suivant une arête : exprimer $a$ avec les rayons ioniques.

> [!INDICATION]
> Masse volumique d'une maille : $\rho = ZM/(N_A a^3)$, puis densité $d = \rho/\rho_{\text{eau}}$.

#### Solution
$$a = 2\,(r_{\mathrm{Ca^{2+}}} + r_{\mathrm{O^{2-}}}) = 2\times(100 + 140)\ \mathrm{pm} = 480\ \mathrm{pm} = 4{,}80\times10^{-10}\ \mathrm{m}$$

$$\rho = \frac{4\times56{,}1\times10^{-3}}{6{,}02\times10^{23}\times(4{,}80\times10^{-10})^3} = 3{,}37\times10^{3}\ \mathrm{kg\cdot m^{-3}}$$

$$\boxed{d = \frac{\rho}{\rho_{\mathrm{eau}}} \approx 3{,}37 \approx 3{,}4}$$

cohérent avec la valeur annoncée.

### Q4
> [!INDICATION]
> Décomposition thermique d'un carbonate alcalino-terreux : oxyde métallique + dioxyde de carbone.

#### Solution
$$\boxed{\mathrm{CaCO_3(s) \rightarrow CaO(s) + CO_2(g)}}$$

### Q5
> [!INDICATION]
> Loi de Hess : $\Delta_r H^\circ = \sum \Delta_f H^\circ(\text{produits}) - \sum \Delta_f H^\circ(\text{réactifs})$.

#### Solution
$$\Delta_r H^\circ(298\ \mathrm{K}) = -635 - 393 + 1208$$

$$\boxed{\Delta_r H^\circ(298\ \mathrm{K}) = +180\ \mathrm{kJ\cdot mol^{-1}}}$$

**Endothermique** : il faut fournir de l'énergie, d'où le chauffage à ≈ 900 °C et le coût énergétique de l'opération.

### Q6
> [!INDICATION]
> Variance d'un système réactif : $v = C + 2 - \varphi - r$ (constituants, phases, réactions indépendantes).

#### Solution
$C = 3$ (CaCO₃, CaO, CO₂), $\varphi = 3$ (2 solides + gaz), $r = 1$ :

$$v = 3 + 2 - 3 - 1$$

$$\boxed{v = 1}$$

Système **monovariant** : à T fixée, $p_{\mathrm{CO_2}}$ à l'équilibre est imposée.

### Q7
> [!INDICATION]
> Approximation d'Ellingham : $\Delta_r H^\circ$ et $\Delta_r S^\circ$ constants ; calculer $\Delta_r S^\circ$ puis $\Delta_r G^\circ(T)$, et $K^\circ(T) = \exp(-\Delta_r G^\circ/RT)$.

> [!INDICATION]
> À l'équilibre, $p_{\mathrm{CO_2},eq} = K^\circ p^\circ$ ; comparer à la pression opératoire (1 bar) et conclure sur le sens de la réaction et la nature de l'état final.

#### Solution
Approximations : Ellingham, CO₂ gaz parfait, solides purs d'activité 1, $p^\circ = 1$ bar.

$$\Delta_r S^\circ = 213{,}6 + 39{,}7 - 92{,}9 = 160{,}4\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ(1173\ \mathrm{K}) = 180\,000 - 1173\times160{,}4 = -8{,}1\times10^{3}\ \mathrm{J\cdot mol^{-1}}$$

$$K^\circ(1173\ \mathrm{K}) = \exp\!\left(\frac{8\,149}{8{,}31\times1173}\right) \approx 2{,}3$$

$$\boxed{p_{\mathrm{CO_2},\acute{eq}} = K^\circ\,p^\circ \approx 2{,}3\ \mathrm{bar}}$$

À 900 °C, $p_{\acute{eq}}(\mathrm{CO_2}) \approx 2{,}3$ bar $> 1$ bar : à $P = 1$ bar, $Q_r \le 1 < K^\circ$, donc $\Delta_r G < 0$ : réaction spontanée dans le sens direct. **L'état final n'est pas un état d'équilibre** : le CO₂ étant évacué, la calcite est entièrement décomposée. Les industriels choisissent ≈ 900 °C pour que la décomposition soit complète et rapide à 1 bar (entraînement du CO₂ = déplacement de l'équilibre, Le Chatelier).

> [!METHODE]
> Pour un équilibre gaz + solides purs, $K^\circ = p_{gas}/p^\circ$ : une seule grandeur intensive suffit à décrire l'équilibre (v = 1).

**I.1.2 — Obtention de la chaux éteinte**

> Rappel de cours : **bilan thermique en transformation adiabatique monobare** : $\Delta H = Q_p = 0$. On décompose en deux étapes (réaction à 298 K via $\Delta_r H^\circ$, puis chauffage des produits formés de 298 K à $T_f$ via les $C_p^\circ$). **Produit de solubilité** : pour $\mathrm{A_aB_b(s) \rightleftharpoons aA + bB}$, $K_s = [A]^a[B]^b$ à la saturation.

### Q8
> [!INDICATION]
> Calculer $\Delta_r H^\circ$ de l'extinction CaO + H₂O → Ca(OH)₂, identifier le réactif limitant, puis écrire $\Delta H = 0$ : $n\Delta_r H^\circ + C_{tot}(T_f - 298) = 0$.

> [!INDICATION]
> Le milieu final est constitué du Ca(OH)₂ formé et de l'eau **restante** (l'eau est en grand excès) ; ne pas chauffer le CaO initial, qui est entièrement consommé.

#### Solution
$n_{\mathrm{CaO}} = 1782$ mol ; $n_{\mathrm{H_2O}} = 3{,}33\times10^{4}$ mol : CaO limitant.

$$\Delta_r H^\circ = -986 + 635 + 285 = -66\ \mathrm{kJ\cdot mol^{-1}}$$

$$T_f = 298 + \frac{1782\times66\times10^{3}}{1782\times87{,}5 + 31551\times33{,}6}$$

$$\boxed{T_f \approx 395\ \mathrm{K} \approx 122\ ^\circ\mathrm{C}}$$

**Régulation** : serpentin/échangeur d'eau froide dans le malaxeur, ajout progressif de la chaux, ou excès d'eau froide.

> [!PIEGE]
> Ne pas inclure la capacité thermique du CaO initial dans le bilan (il est consommé) et ne pas oublier que seule l'eau restante est chauffée.

### Q9
> [!INDICATION]
> Écrire $K_s = [\mathrm{Ca^{2+}}][\mathrm{OH^-}]^2 = 4s^3$ à la saturation ; en déduire $s$, puis la masse par litre.

> [!INDICATION]
> pH via $[\mathrm{OH^-}] = 2s$, $\mathrm{pOH} = -\log[\mathrm{OH^-}]$ et $\mathrm{pH} = 14 - \mathrm{pOH}$ ($K_e = 10^{-14}$).

#### Solution
$$s = \left(\frac{K_s}{4}\right)^{1/3} = \left(\frac{5{,}0\times10^{-6}}{4}\right)^{1/3} = 1{,}08\times10^{-2}\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{s \approx 1{,}1\times10^{-2}\ \mathrm{mol\cdot L^{-1}} \approx 0{,}80\ \mathrm{g\cdot L^{-1}}}$$

$$\boxed{\mathrm{pH} = 14 - \mathrm{pOH} \approx 12{,}3}$$

**I.1.3 — Chaulage d'une eau usée**

> Rappel de cours : **diagramme E–pH** — chaque frontière sépare deux domaines de prédominance ; une frontière horizontale échange des électrons sans H⁺/OH⁻ (pente 0), une frontière verticale est un équilibre acido-basique, une frontière oblique échange e⁻ et H⁺/OH⁻ avec une pente de $\pm 0{,}06\times(\text{nb H}^+)/n$ V par unité de pH à 25 °C ($RT\ln 10/F = 0{,}06$ V). **Réacteur ouvert parfaitement agité en régime permanent** : bilan entrée − sortie − consommé = 0, avec la concentration interne = concentration de sortie ; on définit le **temps de passage** $\tau = V/D_V$. **Modèle de Langmuir** : adsorption monocouche sur sites équivalents et indépendants ; à l'équilibre $q_e = KC_e/(1+KC_e)$.

### Q10
> [!INDICATION]
> Domaine acide à haut potentiel = ion aqueux ; bas potentiel = métal ; entre les deux, le solide ; à pH élevé, le complexe (amphotère).

#### Solution
- ① = $\mathrm{Zn^{2+}(aq)}$ (domaine acide, haut potentiel) ;
- ② = $\mathrm{Zn(OH)_2(s)}$ (hydroxyde solide) ;
- ③ = $\mathrm{Zn(OH)_4^{2-}(aq)}$ (complexe amphotère, pH élevé) ;
- ④ = $\mathrm{Zn(s)}$ (métal, bas potentiel).

**Conclusion** : ① = Zn²⁺(aq), ② = Zn(OH)₂(s), ③ = Zn(OH)₄²⁻(aq), ④ = Zn(s).

### Q11
> [!INDICATION]
> La frontière horizontale Zn²⁺/Zn(s) est tracée à la concentration du traceur $c = 1{,}0\times10^{-3}$ mol/L : appliquer la loi de Nernst avec $n = 2$.

#### Solution
$$E = E^\circ + \frac{0{,}06}{2}\log[\mathrm{Zn^{2+}}] = E^\circ + 0{,}03\times(-3) = -0{,}85\ \mathrm{V}$$

$$\boxed{E^\circ(\mathrm{Zn^{2+}/Zn}) = -0{,}76\ \mathrm{V}}$$

### Q12
> [!INDICATION]
> Écrire les demi-équations des frontières ②/④ (avec H⁺) et ③/④ (avec OH⁻) ; loi de Nernst, avec $[\mathrm{OH^-}] = 10^{\mathrm{pH}-14}$.

> [!INDICATION]
> Pente = $-\dfrac{0{,}06}{n}\times(\text{nombre de H}^+)$ par unité de pH ; compter les H⁺/OH⁻ impliqués pour $n = 2$ électrons.

#### Solution
Frontière ②/④ : $\mathrm{Zn(OH)_2(s) + 2H^+ + 2e^- \rightleftharpoons Zn(s) + 2H_2O}$ :

$$\boxed{b = -0{,}06\ \mathrm{V}\ \text{par unité de pH}}$$

Frontière ③/④ : $\mathrm{Zn(OH)_4^{2-} + 2e^- \rightleftharpoons Zn(s) + 4OH^-}$ :

$$\boxed{d = -0{,}12\ \mathrm{V}\ \text{par unité de pH}}$$

(Cohérence : $a = -0{,}43$ V ↔ $pK_s(\mathrm{Zn(OH)_2}) \approx 17$ ; $c = +0{,}40$ V ↔ $E^\circ(\mathrm{Zn(OH)_4^{2-}/Zn}) \approx -1{,}2$ V.)

> [!METHODE]
> Pente d'une frontière E–pH : $-0{,}06\,m/n$ V/pH avec $m$ = nombre de H⁺ (ou $+0{,}06\,m/n$ avec OH⁻ exprimés via pH) et $n$ = électrons échangés.

### Q13
> [!INDICATION]
> Le chaulage = ajout de chaux → pH basique (~12) : dans quel domaine du diagramme se trouve alors le zinc dissous ?

#### Solution
À pH ≈ 12, le zinc précipite : l'espèce formée est

$$\boxed{\mathrm{Zn(OH)_2(s)}\ \text{(hydroxyde de zinc précipité)}}$$

### Q14
> [!INDICATION]
> Bilan de matière en régime permanent sur Zn²⁺ : $D_V[\mathrm{Zn^{2+}}]_e - D_V[\mathrm{Zn^{2+}}]_s - V\,v = 0$ avec $v = k[\mathrm{Zn^{2+}}]_s$ (réacteur parfaitement agité).

> [!INDICATION]
> Définir le taux de conversion $\alpha$ et le temps de passage $\tau = V/D_V$, puis éliminer les concentrations.

#### Solution
$$D_V[\mathrm{Zn^{2+}}]_e - D_V[\mathrm{Zn^{2+}}]_s - V\,k\,[\mathrm{Zn^{2+}}]_s = 0$$

$$\boxed{\alpha = \frac{k\tau}{1 + k\tau}}$$

avec le temps de passage $\boxed{\tau = \dfrac{V}{D_V}}$.

> [!METHODE]
> Réacteur ouvert agité (CSTR) en régime permanent, réaction d'ordre 1 : $\alpha = k\tau/(1+k\tau)$ — à rapprocher de la conversion dans un réacteur fermé (loi intégrale du 1er ordre).

### Q15
> [!INDICATION]
> Inverser la relation $\alpha = k\tau/(1+k\tau)$ pour $\alpha = 0{,}99$, puis $V = \tau D_V$.

#### Solution
$k\tau = \dfrac{\alpha}{1-\alpha} = 99$, donc $\tau = \dfrac{99}{40} = 2{,}475$ h (avec $k = 4{,}0\times10^{1}$ h⁻¹) :

$$V = \tau\,D_V = 2{,}475\times5{,}0$$

$$\boxed{V \approx 12\ \mathrm{m^3}\ (12{,}4\ \mathrm{m^3})}$$

**I.2 — Traitement par adsorption (modèle de Langmuir)**

### Q16
> [!INDICATION]
> À l'équilibre, vitesse d'adsorption = vitesse de désorption : $k_a C_e [S_{libre}] = k_d C_{occ}$ ; poser $K = k_a/k_d$.

> [!INDICATION]
> Exprimer $q_e = C_{occ}/([S_{libre}] + C_{occ})$ en divisant numérateur et dénominateur par $[S_{libre}]$.

#### Solution
$$\boxed{q_e = \frac{K\,C_e}{1 + K\,C_e}}$$

avec $K = \dfrac{k_a}{k_d}$ (constante de l'équilibre d'adsorption).

### Q17
> [!INDICATION]
> Inverser l'expression de $q_e$ pour faire apparaître $1/q_e$ en fonction de $1/C_e$.

#### Solution
$$\frac{1}{q_e} = \frac{1 + K\,C_e}{K\,C_e} = 1 + \frac{1}{K}\cdot\frac{1}{C_e}$$

$$\boxed{\frac{1}{q_e} = a' + \frac{b'}{C_e}}$$

avec $a' = 1$ et $b' = \dfrac{1}{K}$.

(sur la figure 4, $q_e$ est exprimée par gramme de plantes broyées : $a' = 1/q_m$ et $b' = 1/(q_m K)$, la méthode de lecture étant la même.)

### Q18
> [!INDICATION]
> Sur le graphe linéaire $1/q_e = f(1/C_e)$, comparer les droites : à $C_e$ donnée, le cation le plus adsorbé a le $q_e$ le plus grand, donc le $1/q_e$ le plus petit.

> [!INDICATION]
> La pente $b' = 1/(q_m K)$ mesure l'affinité : plus elle est faible, plus $K$ est grand.

#### Solution
Le cation le plus efficacement adsorbé est celui dont la droite est **la plus basse** sur la figure 4 (plus grand $q_e$ à $C_e$ donnée, plus grand $K$). La lecture graphique se fait directement sur la figure (1 g/L, pH = 6, 24 °C, [M²⁺] = 1 à 7 mg/L).

> [!PIEGE]
> Ne pas confondre pente et ordonnée à l'origine : c'est la position de la droite (donc $q_e$) qui mesure l'adsorption, et la pente qui mesure l'affinité $K$.

(Figure 4 en image non OCRisée dans la source texte : le critère de lecture est donné ; l'identification exacte du cation se fait sur le graphique — limite signalée dans la revue.)

#### Compléments de cours — Partie I (chaulage, zinc, adsorption)

**Structure type NaCl.** Dans une maille NaCl, l'un des ions (le plus gros, souvent l'anion) occupe un réseau cubique faces centrées et l'autre occupe tous les sites octaédriques (milieux des arêtes + centre). Conséquences : coordinence 6 pour les deux ions, 4 motifs par maille (8 sommets × 1/8 + 6 faces × 1/2 = 4 anions ; 12 arêtes × 1/4 + 1 centre = 4 cations), et contact ionique suivant une arête : $a = 2(r_+ + r_-)$. La masse volumique se calcule par $\rho = ZM/(N_A a^3)$ (Q1–Q3).

**Thermochimie des équilibres solide/gaz.** Pour $\mathrm{CaCO_3(s) \rightleftharpoons CaO(s) + CO_2(g)}$, la variance vaut $v = C + 2 - \varphi - r = 3 + 2 - 3 - 1 = 1$ : à T fixée, $p_{\mathrm{CO_2},eq}$ est imposée (Q6). Dans l'approximation d'Ellingham ($\Delta_r H^\circ$, $\Delta_r S^\circ$ constants), $\Delta_r G^\circ(T) = \Delta_r H^\circ - T\Delta_r S^\circ$ et $K^\circ(T) = \exp(-\Delta_r G^\circ/RT)$ ; comme les solides sont purs (activité 1), $K^\circ = p_{\mathrm{CO_2}}/p^\circ$ (Q7). La température de décomposition à 1 bar est $T = \Delta_r H^\circ/\Delta_r S^\circ \approx 1122$ K (≈ 850 °C) : au-delà, $p_{eq} > 1$ bar, la décomposition est totale à 1 bar.

**Bilan thermique d'une transformation adiabatique monobare.** Si le réacteur est calorifugé et la transformation monobare, $\Delta H = Q_p = 0$. On décompose : réaction à 298 K ($\Delta H = n\Delta_r H^\circ(298)$), puis chauffage des seuls produits formés jusqu'à $T_f$ ($\Delta H = C_{tot}(T_f - 298)$). Le réactif limitant étant entièrement consommé, sa capacité thermique n'intervient pas (Q8). **Solubilité** : $K_s = [\mathrm{Ca^{2+}}][\mathrm{OH^-}]^2 = 4s^3$ à la saturation, d'où $s = (K_s/4)^{1/3}$, puis le pH via $K_e$ (Q9).

**Diagramme E–pH et précipitation.** Conventions : on trace les frontières à la concentration de traceur $c$ ; une frontière horizontale (métal/ion) suit $E = E^\circ + (0{,}06/n)\log c$ ; une frontière oblique échange $n$ électrons et $m$ protons, de pente $-0{,}06\,m/n$ V/pH (Q11–Q12). Le chaulage (ajout de Ca(OH)₂) porte le pH vers 12 : les cations métalliques précipitent sous forme d'hydroxyde (Q13).

**Réacteur ouvert parfaitement agité (CSTR) en régime permanent.** Bilan sur l'espèce consommée : $D_V C_e - D_V C_s - V\,v = 0$, avec $v = kC_s$ (ordre 1, réacteur agité → concentration interne = concentration de sortie). Avec $\alpha = 1 - C_s/C_e$ et $\tau = V/D_V$ (temps de passage), on obtient $\alpha = k\tau/(1+k\tau)$ (Q14–Q15).

**Adsorption de Langmuir.** Hypothèses : monocouche, sites équivalents et indépendants, adsorption totale quand tous les sites sont occupés. Vitesses $v_{ads} = k_a C_e [S_{libre}]$, $v_{des} = k_d C_{occ}$ ; à l'équilibre, $q_e = C_{occ}/([S_{libre}]+C_{occ}) = KC_e/(1+KC_e)$ avec $K = k_a/k_d$. Linéarisation : $1/q_e = 1 + (1/K)(1/C_e)$, qui permet de lire $K$ (pente) et la capacité maximale (ordonnée à l'origine) sur un graphe $1/q_e = f(1/C_e)$ (Q16–Q18).

**Partie II — L'eau comme source d'énergie**

**II.1 — L'osmose à pression retardée**

> Rappel de cours : **potentiel chimique d'un liquide pur incompressible** : $\mu(T,P) = \mu^\circ(T) + V^*(P - p^\circ)$. **Solution idéale** : l'activité du solvant vaut sa fraction molaire, d'où $\mu = \mu^\circ + V^*(P-p^\circ) + RT\ln x$. L'eau migre spontanément vers le potentiel chimique le plus faible. À l'équilibre entre deux compartiments, la différence de pression qui compense l'écart de potentiel chimique est la **pression osmotique** $\pi$. En solution diluée d'électrolyte, $\pi = i\,C_{sel}RT$ (loi de van't Hoff, $i$ = nombre d'ions par formule).

### Q19
> [!INDICATION]
> Eau douce = liquide pur à $P_2$ ; eau de mer = solution à $P_1$ : ajouter $RT\ln x(\mathrm{H_2O})$ au potentiel de l'eau pure dans la solution.

#### Solution
$$\mu_{\text{eau douce}} = \mu^\circ_{\mathrm{H_2O}} + V^*(\mathrm{H_2O(l)})\,(P_2 - p^\circ)$$

$$\mu_{\text{eau de mer}} = \mu^\circ_{\mathrm{H_2O}} + V^*(\mathrm{H_2O(l)})\,(P_1 - p^\circ) + RT\ln x(\mathrm{H_2O(l)})$$

### Q20
> [!INDICATION]
> Initialement $P_1 = P_2$ : comparer les deux potentiels chimiques ; comme $x < 1$, $\ln x < 0$. Dans quel sens migre l'eau ?

#### Solution
$$\mu_{\text{eau de mer}} - \mu_{\text{eau douce}} = RT\ln x(\mathrm{H_2O(l)}) < 0$$

L'eau migre du potentiel chimique le plus élevé vers le plus faible : **de l'eau douce vers l'eau de mer**, à travers la membrane semi-perméable.

### Q21
> [!INDICATION]
> À l'équilibre, égaliser les deux potentiels chimiques ; $\pi = P_1 - P_2$ est la pression osmotique.

#### Solution
$$V^*(\mathrm{H_2O(l)})\,(P_1 - P_2) = -RT\ln x(\mathrm{H_2O(l)})$$

$$\boxed{\pi = -\frac{RT}{V^*(\mathrm{H_2O(l)})}\,\ln x(\mathrm{H_2O(l)})}$$

### Q22
> [!INDICATION]
> En solution diluée, $\ln x(\mathrm{H_2O}) \approx -n_{solutés}/n_{\mathrm{H_2O}}$ et $V^* n_{\mathrm{H_2O}} \approx V_{solution}$ : $\pi = RT\,C_{ions}$. Compter les ions (NaCl donne Na⁺ + Cl⁻).

#### Solution
$$\pi = \frac{RT}{V^*}\cdot\frac{n_{solutés}}{n_{\mathrm{H_2O}}} = RT\,C_{ions}$$

avec $C_{ions} = [\mathrm{Na^+}] + [\mathrm{Cl^-}] = 2C$, $C = [\mathrm{Cl^-}]$ :

$$\boxed{\pi = 2RT\,C}\qquad(C = [\mathrm{Cl^-}]\ \text{en mol·m}^{-3})$$

> [!PIEGE]
> Ne pas oublier le facteur 2 : NaCl est dissocié en deux ions. Et $C$ doit être en mol·m⁻³ (1 mol/L = 10³ mol/m³).

### Q23
> [!INDICATION]
> Calculer $C$ (mol/m³) pour 34 g/L de NaCl, puis $\pi = 2RT C$ à 293 K. Que se passe-t-il si $\Delta P > \pi$ ?

#### Solution
$C = \dfrac{34}{58{,}4} = 0{,}582$ mol/L $= 582$ mol·m⁻³ :

$$\pi = 2\times8{,}31\times293\times582 = 2{,}83\times10^{6}\ \mathrm{Pa}$$

$$\boxed{\pi \approx 28\ \text{bars} \approx 29\ \text{bars}}$$

Si $\Delta P$ dépassait $\pi$, le flux d'eau s'inverserait (osmose inverse) et la turbine ne serait plus entraînée : la différence de pression utile maximale est la pression osmotique, ≈ 29 bars à 20 °C.

**II.2 — L'électrodialyse inverse**

> Rappel de cours : pour un couple mettant en jeu un solide peu soluble, $E = E^\circ(\text{couple ion/ion}) + \frac{0{,}06}{n}\log[\text{ion}]$, avec $[\text{ion}] = K_s/[\text{contre-ion}]$ ; on en déduit le potentiel standard du couple avec le solide. Dans une **pile de concentration**, la f.é.m. provient du gradient de concentration ; aux électrodes, les réactions sont réversibles (Ag/AgCl) ; la tension réelle est diminuée par les irréversibilités (chute ohmique $RI$, surtensions, polarisation de concentration, permselectivité imparfaite).

### Q24
> [!INDICATION]
> $E(\mathrm{AgCl/Ag}) = E^\circ(\mathrm{Ag^+/Ag}) + 0{,}06\log[\mathrm{Ag^+}]$ avec $[\mathrm{Ag^+}] = K_s/[\mathrm{Cl^-}]$ ; à l'état standard du couple AgCl/Ag, $[\mathrm{Cl^-}] = 1$ mol/L.

#### Solution
$$E^\circ(\mathrm{AgCl/Ag}) = 0{,}80 + 0{,}06\times(-9{,}7)$$

$$\boxed{E^\circ(\mathrm{AgCl/Ag}) = 0{,}22\ \mathrm{V}}$$

### Q25
> [!INDICATION]
> Écrire les deux demi-réactions du couple AgCl/Ag aux deux électrodes ; repérer l'anode comme l'électrode de potentiel le plus bas ($E$ diminue quand $[\mathrm{Cl^-}]$ augmente).

> [!INDICATION]
> Faire le bilan : les électrodes se régénèrent, la réaction globale est le transfert des ions du compartiment concentré vers le dilué.

#### Solution
- **Anode** (électrode d'argent, côté concentré) : $\mathrm{Ag(s) + Cl^-(aq) \rightarrow AgCl(s) + e^-}$ ;
- **cathode** (électrode AgCl) : $\mathrm{AgCl(s) + e^- \rightarrow Ag(s) + Cl^-(aq)}$ ;
- bilan : $\boxed{\mathrm{NaCl(conc) \rightarrow NaCl(dil)}}$ (transfert de NaCl de l'eau de mer vers l'eau douce à travers les membranes AEM/CEM).

**Sens des électrons** : dans le circuit extérieur, de l'anode (Ag, oxydation) vers la cathode (AgCl, réduction), car $E(\mathrm{AgCl/Ag}) = E^\circ - 0{,}06\log[\mathrm{Cl^-}]$ est d'autant plus bas que $[\mathrm{Cl^-}]$ est élevé.

### Q26
> [!INDICATION]
> Lister les irréversibilités d'une pile réelle : chute ohmique, surtensions d'activation, polarisation de concentration, défauts des membranes.

#### Solution
$E_{\text{réelle}} = E_{\text{réversible}} - RI - \sum|\eta|$ : résistance des solutions et membranes (chute ohmique $RI$), cinétique des réactions Ag/AgCl (surtensions d'activation), couches de déplétion aux membranes (polarisation de concentration), passage de co-ions (permselectivité imparfaite) et potentiels de jonction.

#### Compléments de cours — Partie II (osmose, pile à électrodialyse inverse)

**Potentiel chimique et osmosis.** Pour un liquide pur incompressible, $\mu(T,P) = \mu^\circ(T) + V^*(P - p^\circ)$ ; dans une solution idéale, le solvant a pour activité sa fraction molaire : $\mu = \mu^\circ + V^*(P-p^\circ) + RT\ln x$ (Q19). Tant que les pressions sont égales, $\Delta\mu = RT\ln x < 0$ : l'eau migre vers la solution (Q20). À l'équilibre, la surpression $\pi = P_1 - P_2$ compense l'écart : $\pi = -(RT/V^*)\ln x$ (Q21). En solution diluée, $\ln x \approx -n_{solutés}/n_{solvant}$ et $V^* n_{solvant} \approx V$, d'où la loi de van't Hoff $\pi = C_{particules}RT$ : pour NaCl ($i = 2$), $\pi = 2RT[\mathrm{Cl^-}]$ avec $[\mathrm{Cl^-}]$ en mol·m⁻³ (Q22–Q23). Si $\Delta P > \pi$, le flux s'inverse (osmose inverse) : la pression osmotique est la différence de pression maximale exploitable (≈ 29 bars pour l'eau de mer à 20 °C).

**Pile de concentration (électrodialyse inverse).** Le couple AgCl/Ag a pour potentiel $E = E^\circ(\mathrm{Ag^+/Ag}) + 0{,}06\log[\mathrm{Ag^+}]$ avec $[\mathrm{Ag^+}] = K_s/[\mathrm{Cl^-}]$ ; à $[\mathrm{Cl^-}] = 1$ mol/L, $E^\circ(\mathrm{AgCl/Ag}) = E^\circ(\mathrm{Ag^+/Ag}) + 0{,}06\log K_s = 0{,}22$ V (Q24). Aux électrodes : anode Ag + Cl⁻ → AgCl + e⁻ (côté concentré, potentiel le plus bas), cathode AgCl + e⁻ → Ag + Cl⁻ ; bilan = transfert de NaCl du concentré vers le dilué (Q25). La tension réelle est inférieure à la f.é.m. réversible à cause de la chute ohmique $RI$ (solutions, membranes), des surtensions d'activation, de la polarisation de concentration aux membranes et de leur permselectivité imparfaite (Q26).

## Problème 2 — Synthèse du (−)-spirangien A

> Rappel de cours : **stéréochimie** — le pouvoir rotatoire signé ([α] > 0 = dextrogyre (+), < 0 = lévogyre (−)) est une propriété physique de la molécule chirale, distincte de la configuration absolue (R/S, règles CIP : priorités par numéro atomique décroissant des atomes liés). Un **centre stéréogène** = carbone à 4 substituants différents ; une molécule à $n$ centres stéréogènes (sans plan de symétrie) possède $2^n$ stéréoisomères. **Orbitales frontalières** : sous contrôle orbitalaire, l'interaction dominante est HO du nucléophile – BV de l'électrophile ; plus l'écart est faible, plus la réaction est rapide.

### Q27
> [!INDICATION]
> Le symbole (−) devant le nom désigne le signe du pouvoir rotatoire (déviation du plan de polarisation vers la gauche), pas la configuration R/S.

#### Solution
Le symbole (−) désigne une molécule **lévogyre** : elle fait tourner le plan de polarisation d'une lumière polarisée rectilignement vers la gauche ($\alpha < 0$), mesuré à la raie D du sodium (589 nm), à température et concentration données. C'est une propriété physique, qui ne préjuge pas de la configuration absolue (R/S).

### Q28
> [!INDICATION]
> Compter sur la figure 7 les atomes de carbone portant 4 substituants différents (exclure C=O, C=C, CH₂, CH₃).

> [!INDICATION]
> Nombre de stéréoisomères d'une molécule à $n$ centres stéréogènes sans plan de symétrie : $2^n$.

#### Solution
En notant $n$ le nombre de centres stéréogènes (carbone asymétriques) de la figure 7 :

$$\boxed{\text{nombre de stéréoisomères} = 2^{n}}$$

($n$ se lit sur la représentation topologique de la figure 7 — image non OCRisée dans la source texte, limite signalée dans la revue.)

### Q29
> [!INDICATION]
> Reconnaître sur la figure 7 les motifs C(=O)–O– (ester), –OH (alcool), –O– (éther, dont le spiroacétal).

#### Solution
Groupes fonctionnels présents (et encadrés sur le sujet) : fonction **ester** $\mathrm{-C(=O)-O-}$, fonctions **alcool** $\mathrm{-OH}$, fonctions **éther** $\mathrm{-O-}$ (dont les oxygènes du motif spiroacétal).

### Q30
> [!INDICATION]
> Règles CIP au carbone stéréogène du malate de diméthyle : classer les 4 substituants par Z décroissant des atomes liés.

> [!INDICATION]
> Priorités : –OH (O) > –CO₂Me (C lié à O,O,O) > –CH₂CO₂Me (C lié à C,H,H) > –H ; conclure avec H derrière.

#### Solution
Avec H placé derrière, la lecture de la configuration représentée (énantiomère naturel, acide L-malique) donne :

$$\boxed{\text{descripteur stéréochimique} = (S)}$$

### Q31
> [!INDICATION]
> Estérification de Fischer : rendre le milieu acide (catalyseur H⁺), utiliser un **excès de méthanol** et **éliminer l'eau** formée pour déplacer l'équilibre.

#### Solution
Méthanol en large excès (réactif + solvant), catalyse acide (H₂SO₄ catalytique ou APTS), reflux, élimination de l'eau (Dean-Stark ou tamis moléculaire) → rendement quasi quantitatif.

### Q32
> [!INDICATION]
> Mécanisme de Fischer : protonation du carbonyle, attaque de MeOH, transferts de protons, départ de H₂O, déprotonation.

#### Solution
1. **Protonation** de l'oxygène du carbonyle par H⁺ → oxonium (C plus électrophile) ;
2. **Attaque nucléophile** de MeOH sur le carbone carbonyle → intermédiaire tétraédrique ;
3. **Transfert de proton** (–OH⁺Me vers –OH) ;
4. **Départ de H₂O** → ester protoné ;
5. **Déprotonation** → ester + H⁺ régénéré.

### Q33
> [!INDICATION]
> Rôle de BH₃ (acide de Lewis) : coordination sur l'oxygène du carbonyle ; puis attaque d'un hydrure H⁻ sur le carbone ; l'intermédiaire s'effondre en aldéhyde, réduit une seconde fois ; hydrolyse finale.

#### Solution
1. **Coordination** de BH₃ sur O du carbonyle (activation) ;
2. **Transfert d'hydrure** (BH₄⁻, cat. NaBH₄) → intermédiaire tétraédrique ;
3. **Effondrement** avec départ de MeO⁻ → aldéhyde ;
4. **Second hydrure** → alcoolate ;
5. **Hydrolyse** (H₂O) → alcool primaire B.

B = $\mathrm{HOCH_2{-}CH(OH){-}CH_2{-}CO_2Me}$ : un seul des deux esters est réduit.

### Q34
> [!INDICATION]
> Deux groupes ester de même nature, un seul transformé : quel type de sélectivité ? (le bore se chélate sur l'OH voisin)

#### Solution
**Chimiosélectivité** : seul l'ester en α de l'alcool libre est réduit (chélation du bore sur l'hydroxyle voisin, délivrance intramoléculaire de l'hydrure).

### Q35
> [!INDICATION]
> Sous contrôle orbitalaire, quelles sont les deux orbitales frontières d'une réaction nucléophile sur un carbonyle ? Lire leurs énergies dans le tableau 1 (HO de BH₄⁻, BV de l'éthanal/propanone).

#### Solution
Interaction **HO(BH₄⁻) = −4,0 eV – BV π*(C=O)** de l'aldéhyde (éthanal : 0,82 eV) ou de la cétone (propanone : 0,84 eV) ; écart ≈ 4,8 eV, faible → interaction forte, réaction rapide.

### Q36
> [!INDICATION]
> Comparer la BV de l'ester (éthanoate de méthyle : 1,1 eV) à celle des aldéhydes/cétones : que devient l'écart HO–BV ? Penser aussi à la mésomérie du groupe alcoxy.

#### Solution
Écart HO(BH₄⁻)–BV(ester) = 5,1 eV > 4,8 eV : interaction plus faible, réaction lente ; de plus la mésomérie $n_{\mathrm{O}} \rightarrow \pi^*_{\mathrm{C=O}}$ relève la BV et diminue la charge δ+ du carbone. NaBH₄ ne réduit pas les esters.

### Q37
> [!INDICATION]
> Tester l'hypothèse du contrôle orbitalaire pour AlH₄⁻ (HO = −5,4 eV) avec l'ester : l'écart serait-il plus grand ou plus petit qu'avec BH₄⁻ ? Que prédit alors le modèle, et que se passe-t-il expérimentalement ?

> [!INDICATION]
> Autre type de contrôle : contrôle de charge (polarité de la liaison M–H, électronégativité de Al vs B) et activation par l'acide de Lewis AlH₃ (BV plus basse).

#### Solution
Sous contrôle orbitalaire seul, AlH₄⁻ (écart 6,5 eV avec l'ester) serait moins réactif que BH₄⁻ (5,1 eV) — contraire à l'expérience. La réduction par LiAlH₄ relève d'un **contrôle de charge** : liaison Al–H plus polarisée (Al moins électronégatif que B), hydrure plus négatif, forte interaction électrostatique avec le carbone δ+ ; AlH₃ (BV = 8,1 eV) est de plus un meilleur acide de Lewis qui active le carbonyle.

### Q38
> [!INDICATION]
> Réaction de silylation : ROH + TBSCl → ROTBS + HCl ; quel rôle joue une base (imidazole, pKa ≈ 7) ?

#### Solution
$$\mathrm{ROH + (CH_3)_3C(CH_3)_2SiCl \xrightarrow{imidazole} RO{-}Si(CH_3)_2C(CH_3)_3 + HCl}$$

**Rôle de l'imidazole** : base qui piège HCl (chlorure d'imidazolium), déplace l'équilibre et catalyse la silylation.

### Q39
> [!INDICATION]
> Objectif des étapes B → C → D → E : différencier les deux alcools de B (protection de l'un, méthylation de l'autre, déprotection) — protection orthogonale.

#### Solution
Protection sélective de l'alcool primaire en éther de silyle TBS (stable en milieu basique, clivable par TBAF), méthylation de l'alcool secondaire (Me₃OBF₄) en éther méthylique, puis déprotection (TBAF/AcOH) : E a un **alcool primaire libre** et un **alcool secondaire protégé** → on peut oxyder sélectivement le primaire (étape suivante) sans toucher l'autre.

### Q40
> [!INDICATION]
> (COCl)₂/DMSO/Et₃N à −78 °C = réaction de **Swern** : quel groupe fonctionnel obtient-on à partir d'un alcool primaire ?

#### Solution
E → F est une **oxydation ménagée** de l'alcool primaire en **aldéhyde** (sans sur-oxydation en acide) : F = $\mathrm{OHC{-}CH(OMe){-}CH_2{-}CO_2Me}$.

### Q41
> [!INDICATION]
> L'eau oxygénée oxyde un aldéhyde en acide carboxylique ; quelle bande IR large apparaît vers 3 000 cm⁻¹ pour un acide ?

#### Solution
L'aldéhyde F (obtenu à partir de E par oxydation de Swern) est oxydé par H₂O₂ en acide carboxylique :

$$\boxed{\mathrm{F' = HO_2C{-}CH(OMe){-}CH_2{-}CO_2Me}}$$

La bande large vers 3 000 cm⁻¹ est la vibration d'élongation $\nu(\mathrm{O{-}H})$ de l'acide carboxylique (2 500–3 300 cm⁻¹, élargie par les liaisons H).

### Q42
> [!INDICATION]
> Attribuer chaque signal avec les tables de données (δ des H vinyliques, CH₂–CO, CH–O ; multiplicité n+1 ; constantes de couplage vicinal 7,0 / 6,0 Hz et cis 8,0 / trans 15 Hz).

> [!INDICATION]
> Stéréochimie de la double liaison : comparer le J mesuré (8,0 Hz) aux valeurs cis/trans du tableau de données.

#### Solution
G = $\mathrm{MeO_2C{-}CH_2{-}CH(OMe){-}CH{=}CH{-}I}$ (Z) ; notations figure 9 (Ha, Hb vinyliques ; Hc = CH–OMe ; Hd = CH₂) :

- $\delta = 6{,}77$ ppm (dd, $J = 8{,}0$ et 6,0 Hz, 1H) → **Hb** (couplé à Ha cis 8,0 Hz et à Hc 6,0 Hz) ;
- $\delta = 6{,}37$ ppm (d, $J = 8{,}0$ Hz, 1H) → **Ha** (carbone lié à I ; couplé seulement à Hb) ;
- $\delta = 4{,}16$ ppm (td, $J = 7{,}0$ et 6,0 Hz, 1H) → **Hc** (triplet des 2H de Hd, doublet de Hb) ;
- $\delta = 2{,}42$ ppm (d, $J = 7{,}0$ Hz, 2H) → **Hd** ($\mathrm{CH_2}$ entre ester et Hc).

$^{3}J(\mathrm{Ha{-}Hb}) = 8{,}0$ Hz = couplage **cis** (trans = 15 Hz) → double liaison $\boxed{(Z)}$.

> [!METHODE]
> Attribution RMN : δ (tables) → multiplicité (règle n+1) → J (identifier les couplages cis/trans et vicinal) → stéréochimie.

### Q43
> [!INDICATION]
> NaHMDS (base forte, pKa ≈ 26) arrache le proton le plus acide de F : lequel (α de l'aldéhyde, pKa ≈ 17) ? Écrire l'énolate et ses formes mésomères.

> [!INDICATION]
> Stabilité = délocalisation de la charge sur l'oxygène (forme énolate) + effets inductifs attracteurs (OMe, CO₂Me). Pourquoi cela menace-t-il la pureté stéréochimique de F ?

#### Solution
L'énolate se forme au carbone stéréogène α de l'aldéhyde :

$$\mathrm{OHC{-}C^{-}(OMe){-}CH_2{-}CO_2Me \ \leftrightarrow\ \ ^{-}O{-}CH{=}C(OMe){-}CH_2{-}CO_2Me}$$

La charge est délocalisée par mésomérie sur l'oxygène du carbonyle, d'où la stabilité relative de l'anion — et, l'énolate étant plan, le risque d'**épimérisation** du centre stéréogène de F (d'où −100 °C, HMPA).

### Q44
> [!INDICATION]
> Peser le pour et le contre : nombre d'étapes et rendement global (0,91 × 0,96 × 0,53), sélectivités, réactifs dangereux (lire les FDS), atomes non incorporés (protections).

#### Solution
- rendement global A → G ≈ 46 % sur plusieurs étapes ; économie d'atomes perfectible (protections/déprotections, ester méthylique) ;
- chimiosélectivités remarquables (réduction d'un seul ester, protection orthogonale, iodure vinylique (Z) stéréocontrôlé) ;
- réactifs coûteux/dangereux (FDS : (COCl)₂, NaHMDS, HMPA, BH₃·SMe₂ ; Pd/Sn du Stille) — d'où la recherche de catalyse au fer (Q48–Q50) ;
- stéréocontrôle délicat (risque d'épimérisation, −100 °C).

> Rappel de cours : **synthèse magnésienne** : R–X + Mg° → R–MgX dans un éther anhydre (THF/Et₂O), sous atmosphère inerte. **VSEPR** : AsPh₃ est de type AX₃E₁ (3 liaisons + 1 doublet) → pyramide trigonale. **Ligands** : TMEDA = diamine bidentate (effet chélate) ; AsPh₃ = monodentate. **Cycle catalytique de Kumada au fer** : addition oxydante de R'–X sur Fe(0), transmétallation avec R–MgX, élimination réductrice → R–R'.

### Q45
> [!INDICATION]
> Quels sont les réactifs et le solvant d'une synthèse magnésienne ? Conditions (atmosphère, anhydre) ?

#### Solution
$$\mathrm{R{-}X + Mg^\circ \xrightarrow{THF\ anhydre} R{-}MgX}$$

Réactifs pour l'organomagnésien figuré (vinyl/aryl-MgBr) : le **bromure (ou iodure) organique** correspondant + **copeaux de magnésium**, dans le **THF anhydre**, sous **atmosphère inerte** (N₂/Ar), avec activation éventuelle de Mg (I₂, dibromoéthane).

### Q46
> [!INDICATION]
> As (Z = 33) a 5 électrons de valence : combien de liaisons et de doublets dans AsPh₃ ? Appliquer VSEPR.

#### Solution
3 liaisons σ As–C + 1 doublet non liant :

```text
        Ph
         |
    Ph — As :      (doublet non liant sur As)
         |
        Ph
```

VSEPR AX₃E₁ → **pyramide trigonale** (angles < 109,5°, ≈ 100°).

### Q47
> [!INDICATION]
> Quels atomes du TMEDA et de AsPh₃ peuvent se coordonner à un métal ? Bidentate vs monodentate → effet chélate.

#### Solution
TMEDA : **2 azotes donneurs** (ligand bidentate, chélate à 5 chaînons) ; AsPh₃ : **1 site** (doublet de As, monodentate encombré). Les complexes au **TMEDA sont plus stables** (effet chélate).

### Q48
> [!INDICATION]
> Écrire le couplage croisé entre l'organomagnésien R–MgBr et le bromure Ph–Br : produits = R–Ph + MgBr₂, catalysé par FeL₂.

#### Solution
$$\boxed{\mathrm{R{-}MgBr + Ph{-}Br \xrightarrow{FeL_2\ cat.} R{-}Ph + MgBr_2}}$$

### Q49
> [!INDICATION]
> Après addition oxydante (Ph–FeL₂–Br) et transmétallation avec R–MgBr, quels ligands restent sur le fer ?

#### Solution
$$\boxed{\mathrm{T = (Ph)(R)FeL_2}}$$

(Fe(II) lié à Ph, R et deux ligands L.)

### Q50
> [!INDICATION]
> Nommer les deux étapes du cycle qui encadrent la transmétallation : entrée du C–Br sur le métal, puis sortie du produit C–C.

#### Solution
- (a) = **addition oxydante** (C–Br sur Fe(0)L₂ → Ph–Fe(II)L₂–Br) ;
- (c) = **élimination réductrice** (liaison C–C Ph–R, retour à Fe(0)L₂) ;
- (b) = transmétallation.

### Q51
> [!INDICATION]
> Pour coupler J et K : transformer K–OH en bon groupe partant puis en organomagnésien (Q45), fonctionnaliser J en halogénure, et coupler au fer (Q48–Q50) ; terminer par les déprotections.

> [!INDICATION]
> Alternative : réduire l'ester de J en aldéhyde et faire un Wittig (comme F → G) avec un ylide dérivé de K.

#### Solution
Proposition : 1. K–OH → K–Br (PBr₃ ou Appel) ; 2. K–Br + Mg° → K–MgBr (THF anhydre) ; 3. double liaison terminale de J → J–I (hydrozirconation/I₂) ; 4. couplage K–MgBr + J–I catalysé par FeL₂ (cycle Q48–Q50) → squelette J–K (ou couplage de Stille au Pd) ; 5. hydrolyse acide de l'acétal → diol, saponification des esters → (−)-spirangien A. (Autre voie : DIBAL sur l'ester de J puis Wittig avec un ylide de K.)

#### Compléments de cours — Problème 2 (stéréochimie, mécanismes, organométalliques)

**Stéréochimie.** Le signe (−) du pouvoir rotatoire (lévogyre) est une mesure physique, distincte de la configuration absolue R/S obtenue par les règles CIP (priorités : Z décroissant des atomes directement liés, puis couches suivantes). Une molécule à $n$ centres stéréogènes sans élément de symétrie possède $2^n$ stéréoisomères (Q27–Q28). Le malate de diméthyle a un seul centre stéréogène ; l'énantiomère naturel (acide L-malique) est (S) (Q30).

**Mécanismes usuels de la séquence.** *Estérification de Fischer* : catalyse acide, protonation du carbonyle, addition de l'alcool, transferts de protons, départ d'eau, déprotonation ; l'excès d'alcool et l'élimination de l'eau déplacent l'équilibre (Q31–Q32). *Réduction au borane* : BH₃ (acide de Lewis) coordonne l'oxygène du carbonyle ; l'hydrure attaque le carbone, l'intermédiaire s'effondre en aldéhyde (départ d'alkoxyde), réduit à son tour ; hydrolyse (Q33). La sélectivité vient de la chélation du bore sur l'OH voisin (Q34). *Contrôle orbitalaire vs contrôle de charge* : sous contrôle orbitalaire, l'interaction HO(nucléophile)–BV(électrophile) domine (écarts du tableau 1 : 4,8 eV pour aldéhyde/cétone + BH₄⁻, 5,1 eV pour ester + BH₄⁻, 6,5 eV pour ester + AlH₄⁻) ; LiAlH₄ réagit pourtant plus vite, ce qui impose un **contrôle de charge** (liaison Al–H plus polarisée) et l'activation par l'acide de Lewis AlH₃ (Q35–Q37). *Protection de fonctions* : éther de silyle TBS (clivable par TBAF) vs éther méthylique (stable) = protection orthogonale des deux alcools (Q38–Q39). *Oxydation de Swern* : (COCl)₂/DMSO/Et₃N à −78 °C oxyde un alcool primaire en aldéhyde sans sur-oxydation (Q40) ; H₂O₂ oxyde l'aldéhyde en acide (bande large ν(O–H) ≈ 3 000 cm⁻¹) (Q41).

**RMN ¹H et stéréochimie.** Déplacement chimique (tables de données), multiplicité (règle n+1), constantes de couplage $^{3}J$ (vicinal ~7 Hz, cis-CH=CH- 8 Hz, trans 15 Hz). L'énolate formé par NaHMDS sur F (Q43) explique le risque d'épimérisation. Pour G, J = 8,0 Hz entre H vinyliques = couplage cis → double liaison (Z) (Q42).

**Organométalliques et catalyse.** Magnésien : R–X + Mg° dans l'éther anhydre, sous inerte (Q45). VSEPR : AsPh₃ (AX₃E₁) pyramidal (Q46). Ligands : TMEDA bidentate (effet chélate → complexes plus stables qu'avec AsPh₃ monodentate) (Q47). Couplage de Kumada au fer : addition oxydante de R'–Br sur Fe(0)L₂, transmétallation (T = (Ph)(R)FeL₂), élimination réductrice → R–R' (Q48–Q50). Le couplage de Stille (G + H → J) utilise Pd et Sn, d'où l'intérêt de la catalyse au fer (Q51).

## Bilan

**Méthodes à retenir** :

- Cristallographie : structure NaCl (coordinence 6, Z = 4, $a = 2(r_++r_-)$, $d = ZM/(N_A a^3)$) (Q1–Q3).
- Thermochimie : loi de Hess, variance $v = C+2-\varphi-r$, Ellingham ($K^\circ(T)$, $p_{eq}$), bilan $\Delta H = 0$ en adiabatique monobare (Q5–Q8) ; $K_s = 4s^3$, pH d'une solution saturée (Q9).
- Diagrammes E–pH : espèces par domaine, $E = E^\circ + (0,06/n)\log c$, pentes $-0,06\,m/n$ V/pH (Q10–Q13) ; CSTR ordre 1 : $\alpha = k\tau/(1+k\tau)$, $\tau = V/D_V$ (Q14–Q15) ; Langmuir : $q_e = KC_e/(1+KC_e)$, $1/q_e = 1 + (1/K)(1/C_e)$ (Q16–Q18).
- Solutions : $\mu = \mu^\circ + V^*(P-p^\circ) + RT\ln x$, $\pi = -(RT/V^*)\ln x \approx i C RT$ (van't Hoff, $i = 2$ pour NaCl) (Q19–Q23) ; électrochimie : $E^\circ(\mathrm{AgCl/Ag})$ via $K_s$, pile de concentration, irréversibilités (Q24–Q26).
- Chimie organique : stéréochimie (2^n, CIP), Fischer, réduction au borane (chimiosélectivité), contrôle orbitalaire (HO–BV) vs contrôle de charge, protection/déprotection, Swern, RMN (δ, multiplicité, J cis/trans → (Z)), énolate (Q27–Q43) ; organométalliques et catalyse : magnésien, VSEPR, chélate, cycle de Kumada au fer (Q45–Q51).

**Pré-requis à revoir** : structures ioniques et empilements, thermochimie (Hess, variance, Ellingham), équilibres de solubilité et E–pH, cinétique en réacteur ouvert, adsorption de Langmuir, potentiel chimique et osmosis, électrochimie des piles, stéréochimie et mécanismes réactionnels (Fischer, réductions, Swern, Wittig), RMN ¹H, organométalliques et catalyse de couplage.

**Questions classiques transposables** : Q3 (densité d'une maille), Q7 (pression d'équilibre d'un gaz sur un solide, Ellingham), Q8 (bilan thermique adiabatique), Q9 (solubilité/pH), Q12 (pente E–pH), Q14–Q15 (CSTR, temps de passage), Q17 (linéarisation de Langmuir), Q21–Q23 (pression osmotique, van't Hoff), Q24 (E° d'un couple avec précipité), Q30 (CIP), Q35–Q37 (orbitales frontalières, contrôle de charge), Q42 (attribution RMN, J cis/trans), Q46–Q50 (VSEPR, ligands, cycle catalytique).

**Limites** : les questions appuyées sur des figures en images non OCRisées (diagramme E–pH, isothermes, structures du spirangien, schémas réactionnels, spectre RMN, cycle catalytique) ont été traitées par la méthode et les réponses déductibles du texte ; les lectures graphiques (Q18) et le comptage des centres stéréogènes (Q28) sont à faire sur les figures — limites détaillées dans la revue.
