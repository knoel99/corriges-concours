# CCINP PC — Physique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/baf440d4608fca13124acd1361cb44dd4ead2a86#diff-95101f4c2914bddc77b8f98bf2e140d4ba234452e8740c2b6ded1044ad40352f) |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2023 (PC2P, durée 4 h, calculatrices autorisées). Le problème, « La qualité de l'air dans l'habitat », comporte **trois parties indépendantes** et **44 questions**, réparties approximativement à 25 % (partie I), 30 % (partie II), 45 % (partie III).

**Découpage et notions du programme mobilisées** :

- **Partie I — Le renouvellement de l'air dans l'habitat (Q1–Q10)** : thermodynamique des systèmes ouverts (système fermé fictif, débit massique, travail des forces pressantes, premier principe en écoulement stationnaire), gaz parfait (relation de Mayer, capacité thermique massique), transferts thermiques (résistance thermique, échangeur parfait, VMC double flux vs simple flux, bilan de puissance et pourcentage d'économie) ;
- **Partie II — L'humidité de l'air dans l'habitat (Q11–Q23)** : changements d'état du corps pur (diagramme p–T, points triple et critique), mélange idéal de gaz parfaits (loi de Dalton, humidité relative et spécifique), bilan de masse sur un volume ventilé (équation différentielle, régime permanent), électromagnétisme en régime quasi-statique (symétries, théorème de Gauss, capacité d'un condensateur cylindrique), pont de Sauty en régime sinusoïdal (impédances, diviseur de tension, condition d'équilibre) ;
- **Partie III — Nuisances sonores (Q24–Q44)** : acoustique linéaire (approximation acoustique, équations d'Euler et de conservation de la masse linéarisées, équation de d'Alembert, célérité, impédance caractéristique, énergie et intensité sonores), théorie de Sabine (champ réverbéré, temps de réverbération), oscillateur mécanique (résonateur de Helmholtz : raideur équivalente, fréquence propre, facteur de qualité, résonance forcée) et filtrage (ondes incidente/réfléchie/transmise, conservation du débit, indice de perte de transmission, filtre coupe-bande).

**Difficulté et gestion du temps** : 4 h pour 44 questions (~5 min/question en moyenne) ; les trois parties sont indépendantes, on peut les aborder dans l'ordre. Questions de calcul rapide à ne pas manquer : Q5, Q6, Q12–Q13, Q15, Q18, Q20, Q22–Q23, Q28–Q31, Q34, Q37. Les questions plus longues (Q4, Q7, Q9–Q10, Q14, Q33–Q35, Q36, Q40, Q42–Q43) demandent un raisonnement structuré. Q35 est explicitement une démarche de résolution de problème : notations, hypothèses, calculs littéraux avant numériques.

**Lectures graphiques** : les questions Q23, Q35, Q38, Q39 et Q44 s'appuient sur les figures 6, 7, 9 et 11 du sujet ; les valeurs lues le sont à la précision du tracé.

## Partie I — Le renouvellement de l'air dans l'habitat

Cette partie enchaîne la démonstration du premier principe pour un écoulement stationnaire (Q1–Q4) et son application à une VMC double flux (Q5–Q10). **Rappel de cours** : pour un système fermé, $\Delta U + \Delta E_c + \Delta E_p = W + Q$ ; le travail des forces pressantes à l'entrée d'un système ouvert fait intervenir $p/\rho$ ; l'enthalpie massique d'un gaz parfait ne dépend que de $T$ ($h = c_P T$) ; loi d'Ohm thermique $\mathcal{P} = \Delta T/R_{th}$.

**I.1 — Bilan énergétique pour un fluide en écoulement stationnaire**

### Q1
> [!INDICATION]
> Le système $(\mathcal{S}^*)$ est un système **fermé** : sa masse totale est constante entre $t$ et $t+dt$.

> [!INDICATION]
> Écrire la masse de $(\mathcal{S}^*)$ à $t$ (contenu de $(\mathcal{S})$ + masse entrante $\delta m_1$) et à $t+dt$ (contenu de $(\mathcal{S})$ + masse sortante $\delta m_2$) ; en régime stationnaire, le contenu du volume de contrôle a même masse aux deux instants.

#### Solution
La masse de $(\mathcal{S}^*)$ vaut $m(\mathcal{S},t) + \delta m_1$ à l'instant $t$ et $m(\mathcal{S},t+dt) + \delta m_2$ à l'instant $t+dt$. Système fermé = masse constante, et régime stationnaire = $m(\mathcal{S},t) = m(\mathcal{S},t+dt)$, donc :

$$\delta m_1 = \delta m_2$$

$$\boxed{\frac{\delta m_1}{dt} = \frac{\delta m_2}{dt} = D_m}$$

> [!METHODE]
> Pour un écoulement stationnaire dans un volume de contrôle à une entrée et une sortie, le débit massique est le même en tout point : écrire la conservation de la masse sur le système fermé « contenu à t + ce qui entre pendant dt ».

### Q2
> [!INDICATION]
> Seules les sections d'entrée $(\Sigma_1)$ et de sortie $(\Sigma_2)$ sont le siège de forces pressantes extérieures sur $(\mathcal{S}^*)$.

> [!INDICATION]
> À l'entrée, le fluide extérieur pousse $\delta m_1$ : travail reçu $p_1 s_1 v_1 dt = p_1\delta m_1/\rho_1$. À la sortie, le système cède $p_2 \delta m_2/\rho_2$ : travail reçu négatif. Diviser par la masse totale $D_m dt$.

#### Solution
Travail reçu à l'entrée pendant $dt$ :

$$\delta W_1 = p_1 s_1 v_1\,dt = \frac{p_1}{\rho_1}\,\delta m_1 = \frac{p_1}{\rho_1}D_m\,dt$$

Travail reçu à la sortie :

$$\delta W_2 = -\frac{p_2}{\rho_2}D_m\,dt$$

Le travail massique reçu par le fluide de $(\mathcal{S}^*)$ vaut donc :

$$\boxed{w_p = \frac{\delta W_1 + \delta W_2}{D_m\,dt} = \frac{p_1}{\rho_1} - \frac{p_2}{\rho_2}}$$

> [!PIEGE]
> Ne pas oublier le signe négatif à la sortie : le fluide du système fournit un travail au milieu extérieur, il en « reçoit » un négatif.

### Q3
> [!INDICATION]
> En régime stationnaire, l'énergie interne du contenu de $(\mathcal{S})$ est la même à $t$ et $t+dt$ ; seules comptent les masses $\delta m_1$ et $\delta m_2$ échangées.

#### Solution
$$\boxed{dU = u_2\,\delta m_2 - u_1\,\delta m_1 = D_m\,(u_2 - u_1)\,dt}$$

Même raisonnement pour l'énergie cinétique macroscopique et l'énergie potentielle de pesanteur :

$$dE_c = D_m\,(e_{c,2} - e_{c,1})\,dt$$

$$dE_p = D_m\,(e_{p,2} - e_{p,1})\,dt$$

### Q4
> [!INDICATION]
> Appliquer le premier principe au système fermé $(\mathcal{S}^*)$ : $\Delta U + \Delta E_c + \Delta E_p = W_{\text{pressantes}} + \mathcal{P}_u dt + \mathcal{P}_{th} dt$.

> [!INDICATION]
> Remplacer le travail des forces pressantes par le résultat de Q2, puis faire apparaître $h = u + p/\rho$ : les termes en $p/\rho$ se compensent avec ceux de Q2.

#### Solution
Premier principe sur $(\mathcal{S}^*)$ entre $t$ et $t+dt$ :

$$dU + dE_c + dE_p = D_m\left(\frac{p_1}{\rho_1} - \frac{p_2}{\rho_2}\right)dt + \mathcal{P}_u\,dt + \mathcal{P}_{th}\,dt$$

En remplaçant $dU$, $dE_c$, $dE_p$ par les expressions de Q3 et en regroupant $u_i + p_i/\rho_i = h_i$ :

$$\boxed{D_m\left[(h_2 + e_{c,2} + e_{p,2}) - (h_1 + e_{c,1} + e_{p,1})\right] = \mathcal{P}_u + \mathcal{P}_{th}}$$

> [!METHODE]
> Premier principe en écoulement stationnaire : c'est la **forme « enthalpique »** qui est opérationnelle — le terme $p/\rho$ du travail des forces pressantes fusionne avec l'énergie interne pour former l'enthalpie.

**I.2 — Étude d'une ventilation mécanique contrôlée à double flux**

### Q5
> [!INDICATION]
> Loi d'Ohm thermique : le flux traversant les parois vaut $\mathcal{P} = (T_{int} - T_{ext})/R_{th}$ en régime stationnaire.

#### Solution
$$\boxed{R_{th} = \frac{T_{int} - T_{ext}}{\mathcal{P}_{th,p}} = \frac{20{,}0}{5{,}0\cdot 10^3} = 4{,}0\cdot 10^{-3}\ \mathrm{K\cdot W^{-1}}}$$

### Q6
> [!INDICATION]
> Combiner la relation de Mayer $C_P - C_V = nR$ avec $C_P/C_V = \gamma$ pour exprimer $C_P$ en fonction de $n$, $R$, $\gamma$ ; diviser par la masse $m = n M_{as}$.

#### Solution
$C_P = \gamma C_V$ et $C_P - C_V = nR$ donnent $C_V = nR/(\gamma-1)$ puis :

$$C_P = \frac{\gamma n R}{\gamma - 1}$$

La capacité thermique **massique** est $c_P = C_P/m = C_P/(n M_{as})$ :

$$\boxed{c_P = \frac{\gamma R}{(\gamma - 1) M_{as}}}$$

$$c_P = \frac{1{,}4 \times 8{,}3}{0{,}4 \times 29\cdot 10^{-3}} \approx 1{,}0\cdot 10^3\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$$

(plus précisément $c_P \approx 1002\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$).

> [!PIEGE]
> $C_P$ est une capacité thermique (en J/K, extensive) ; $c_P$ est massique (en J·kg⁻¹·K⁻¹) — ne pas oublier de diviser par $M_{as}$, et de passer $M_{as}$ en kg/mol.

### Q7
> [!INDICATION]
> Choisir comme systèmes ouverts les deux courants d'air passant dans l'échangeur ; l'échangeur est isolé de l'extérieur (ce que cède l'air vicié est reçu par l'air neuf) et sans pièce mobile ($\mathcal{P}_u=0$), et on néglige $\Delta e_c$, $\Delta e_p$.

> [!INDICATION]
> Pour un gaz parfait $h = c_P T$ : le bilan de la Q4 appliqué aux deux courants donne une relation entre les quatre températures.

#### Solution
Systèmes ouverts : la conduite d'air neuf ($T_{ext} \to T'_{ext}$) et la conduite d'air vicié ($T_{int} \to T'_{int}$), de même débit $D_m$. L'échangeur étant isolé du reste du système, le flux thermique $\mathcal{P}_{th}$ reçu par l'air neuf est cédé par l'air vicié : $D_m c_P (T'_{ext} - T_{ext}) = \mathcal{P}_{th}$ et $D_m c_P (T'_{int} - T_{int}) = -\mathcal{P}_{th}$. En sommant :

$$D_m\,c_P (T'_{ext} - T_{ext}) + D_m\,c_P (T'_{int} - T_{int}) = 0$$

d'où :

$$\boxed{T_{int} - T'_{int} = T'_{ext} - T_{ext}}$$

$$T'_{int} = 20{,}0 - (15{,}0 - 0{,}0)$$

$$\boxed{T'_{int} = 5{,}0\ \degree\mathrm{C}}$$

> [!METHODE]
> Un échangeur parfait (isolé, sans travail) conserve la « puissance enthalpique » totale des courants qui le traversent : ce que perd le courant chaud est gagné par le courant froid.

### Q8
> [!INDICATION]
> L'air insufflé passe de $T'_{ext}$ à $T_{int}$ à débit $D_m$ : appliquer la Q4 (ou directement $\mathcal{P} = D_m c_P \Delta T$). Convertir $D_m = 150\ \mathrm{kg/h}$ en kg/s.

#### Solution
$$\boxed{\mathcal{P}_{th,a} = D_m\, c_P\,(T_{int} - T'_{ext})}$$

Avec $D_m = 150/3600 = 4{,}17\cdot 10^{-2}\ \mathrm{kg\cdot s^{-1}}$ :

$$\mathcal{P}_{th,a} = 4{,}17\cdot 10^{-2} \times 1002 \times 5{,}0$$

$$\boxed{\mathcal{P}_{th,a} \approx 2{,}1\cdot 10^2\ \mathrm{W}}$$

### Q9
> [!INDICATION]
> Bilan d'énergie pour l'air de la pièce en régime stationnaire : le chauffage $\mathcal{P}_c$ compense les pertes pariétales $\mathcal{P}_{th,p}$ et le réchauffage de l'air de ventilation de $T'_{ext}$ à $T_{int}$.

#### Solution
$$\boxed{\mathcal{P}_c = \mathcal{P}_{th,p} + \mathcal{P}_{th,a}}$$

$$\mathcal{P}_c = 5{,}0\cdot 10^3 + 209 \approx 5{,}2\cdot 10^3\ \mathrm{W}$$

$$\boxed{\mathcal{P}_c \approx 5{,}2\ \mathrm{kW}}$$

> [!PIEGE]
> Ne pas retrancher $\mathcal{P}_{th,a}$ à $\mathcal{P}_{th,p}$ : l'air insufflé arrive à 15 °C, il faut encore lui fournir de la chaleur pour atteindre 20 °C — le chauffage fournit les deux postes.

### Q10
> [!INDICATION]
> En simple flux, l'air entre à $T_{ext} = 0{,}0\ \degree\mathrm{C}$ : recommencer Q8–Q9 avec $T'_{ext}$ remplacé par $T_{ext}$, puis calculer le pourcentage $(\mathcal{P}'_c - \mathcal{P}_c)/\mathcal{P}'_c$.

> [!INDICATION]
> Échange parfait = l'air vicié ressort à $T_{ext}$ : utiliser la relation de Q7 pour trouver $T'_{ext}$ dans ce cas limite.

#### Solution
Flux de réchauffage de l'air insufflé :

$$\mathcal{P}'_{th,a} = D_m\, c_P\,(T_{int} - T_{ext}) = 4{,}17\cdot 10^{-2} \times 1002 \times 20{,}0 \approx 8{,}3\cdot 10^2\ \mathrm{W}$$

Puissance de chauffage : $\mathcal{P}'_c = \mathcal{P}_{th,p} + \mathcal{P}'_{th,a} \approx 5{,}8\ \mathrm{kW}$ (5 835 W). Pourcentage économisé avec la double flux :

$$\boxed{\frac{\mathcal{P}'_c - \mathcal{P}_c}{\mathcal{P}'_c} = \frac{5835 - 5209}{5835} \approx 0{,}107 \ \text{soit} \approx 11\ \%}$$

Si l'échange est parfait ($T'_{int} = T_{ext}$), la relation de Q7 donne $T'_{ext} = T_{int}$ : l'air est insufflé à 20 °C, $\mathcal{P}_c = \mathcal{P}_{th,p} = 5{,}0\ \mathrm{kW}$, et :

$$\boxed{\frac{\mathcal{P}'_c - \mathcal{P}_c}{\mathcal{P}'_c} = \frac{835}{5835} \approx 0{,}143 \ \text{soit} \approx 14\ \%}$$

#### Compléments de cours — Partie I (thermodynamique des systèmes ouverts, transferts thermiques)

**Premier principe pour un écoulement stationnaire.** Pour un volume de contrôle fixe parcouru par un fluide, on construit le système fermé constitué du fluide contenu à $t$ plus la masse qui entre pendant $dt$. La conservation de la masse donne l'égalité des débits massiques entrée/sortie ($D_m$). Le premier principe, avec le travail des forces pressantes $p/\rho$ à chaque section, se réécrit avec l'enthalpie massique $h = u + p/\rho$ :

$$D_m\left[(h_2+e_{c,2}+e_{p,2}) - (h_1+e_{c,1}+e_{p,1})\right] = \mathcal{P}_u + \mathcal{P}_{th}$$

**Gaz parfait.** Relation de Mayer $C_P - C_V = nR$, rapport $\gamma = C_P/C_V$, d'où $c_P = \gamma R/((\gamma-1)M)$ et $c_V = R/((\gamma-1)M)$ ; pour l'air ($M \approx 29\ \mathrm{g/mol}$, $\gamma = 1{,}4$) : $c_P \approx 1{,}0\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$. L'enthalpie massique d'un gaz parfait ne dépend que de $T$ : $h = c_P T$ (de même $u = c_V T$).

**Transferts thermiques en régime stationnaire.** Loi d'Ohm thermique $\mathcal{P} = \Delta T/R_{th}$ (flux = différence de température sur résistance thermique, en K/W). Un échangeur thermique isolé, parcouru par deux courants de même débit, conserve la somme des puissances enthalpiques : $D_m c_P(T'_{ext}-T_{ext}) + D_m c_P(T'_{int}-T_{int}) = 0$. Pour un logement ventilé, le chauffage compense à la fois les pertes pariétales et le réchauffage de l'air neuf : $\mathcal{P}_c = \mathcal{P}_{th,p} + D_m c_P (T_{int} - T_{air\ insufflé})$.

## Partie II — L'humidité de l'air dans l'habitat

Cette partie passe du corps pur (diagramme des phases) au mélange air sec + vapeur d'eau (Q11–Q15), puis au capteur capacitif : électromagnétisme en régime quasi-statique dans le condensateur (Q16–Q20) et pont de Sauty (Q21–Q23). **Rappel de cours** : loi de Dalton $p = \sum p_i$ et gaz parfait $p_i V = (m_i/M_i)RT$ pour chaque espèce ; degré hygrométrique $\varphi = p_e/p_{e,sat}$ ; un plan de symétrie de la distribution de charges contient le champ électrique ; théorème de Gauss ; ARQS valide si les dimensions $\ll \lambda = c/f$ ; impédance d'un dipôle parallèle $Z = (1/R + jC\omega)^{-1}$.

**II.1 — L'air humide**

### Q11
> [!INDICATION]
> Tracer les trois courbes de coexistence issues du point triple ; marquer les domaines solide, liquide, gaz, et le point critique, extrémité de la courbe de vaporisation.

#### Solution
Diagramme $(p,T)$ de l'eau : courbes de sublimation (solide–gaz), de fusion (solide–liquide, quasi verticale, pente négative pour l'eau) et de vaporisation (liquide–gaz), toutes issues du **point triple** ($T_t \approx 273{,}16\ \mathrm{K}$, $p_t \approx 6{,}1\cdot 10^2\ \mathrm{Pa}$) où coexistent les trois phases ; la courbe de vaporisation s'arrête au **point critique** ($T_c \approx 647\ \mathrm{K}$, $p_c \approx 2{,}2\cdot 10^7\ \mathrm{Pa}$) au-delà duquel liquide et vapeur ne sont plus distinguables (fluide supercritique).

```text
p
^            fusion
|               \
|     SOLIDE     \          LIQUIDE              • C (point critique)
|                 \                          . '
|                  \                    . '
|                   \              . '   vaporisation
|                    \        . '
|                     \  . '
|                      • T (point triple)        GAZ (vapeur)
|                 . '
|            . '   sublimation
|       . '
+----------------------------------------------------------> T
```

### Q12
> [!INDICATION]
> Loi de Dalton : $p_0 = p_{as} + p_e$, avec $p_e = \varphi\,p_{e,sat}(T)$. Chaque espèce obéit à l'équation des gaz parfaits.

> [!INDICATION]
> $m_i = M_i p_i V/(RT)$ ; l'humidité spécifique est le rapport $m_e/m_{as}$, qui se simplifie en $(M_e p_e)/(M_{as} p_{as})$.

#### Solution
$$p_e = 0{,}55 \times 2{,}3\cdot 10^3 = 1{,}27\cdot 10^3\ \mathrm{Pa}$$

$$p_{as} = 1{,}0\cdot 10^5 - 1{,}27\cdot 10^3 \approx 9{,}87\cdot 10^4\ \mathrm{Pa}$$

Avec $V = 50\ \mathrm{m^3}$, $T = 293\ \mathrm{K}$, $RT = 2432\ \mathrm{J\cdot mol^{-1}}$ :

$$m_e = \frac{18\cdot 10^{-3} \times 1265 \times 50}{2432} \approx 0{,}47\ \mathrm{kg}$$

$$m_{as} = \frac{29\cdot 10^{-3} \times 9{,}87\cdot 10^4 \times 50}{2432} \approx 58{,}9\ \mathrm{kg}$$

$$\boxed{\phi = \frac{m_e}{m_{as}} = \frac{M_e\,p_e}{M_{as}\,p_{as}} \approx 8{,}0\cdot 10^{-3}\ \mathrm{kg_{eau}/kg_{as}}}$$

### Q13
> [!INDICATION]
> Saturer = porter $p_e$ à $p_{e,sat}$ ; la masse de vapeur ajoutée se calcule comme en Q12 avec la différence de pressions partielles.

#### Solution
$$\Delta m_e = \frac{M_e V\,(p_{e,sat} - p_e)}{R T} = \frac{18\cdot 10^{-3} \times 50 \times (2300 - 1265)}{2432} \approx 0{,}383\ \mathrm{kg}$$

$$\boxed{V_e = \frac{\Delta m_e}{\rho_e} \approx 3{,}8\cdot 10^{-4}\ \mathrm{m^3} \approx 0{,}38\ \mathrm{L}}$$

### Q14
> [!INDICATION]
> Bilan de masse sur la vapeur d'eau dans le volume $V$ entre $t$ et $t+dt$ : variation = apports (source $S$ + air entrant $D_v C_{ext}$) − pertes (air sortant $D_v C$).

> [!INDICATION]
> En régime stationnaire, imposer $C \leq C_{lim}$ et isoler $D_v$.

#### Solution
$$V\,C(t+dt) - V\,C(t) = \bigl(S + D_v C_{ext} - D_v C(t)\bigr)dt$$

d'où l'équation différentielle :

$$\boxed{V\frac{dC}{dt} = S - D_v\,(C - C_{ext})}$$

En régime permanent : $C_{st} = C_{ext} + S/D_v$. La condition $C_{st} \leq C_{lim}$ donne $D_v \geq S/(C_{lim}-C_{ext})$ :

$$\boxed{D_{v,m} = \frac{S}{C_{lim} - C_{ext}}}$$

> [!METHODE]
> Bilan sur une espèce dans un volume balayé : $\dfrac{d(\text{masse})}{dt} = \sum \text{flux entrants} - \sum \text{flux sortants} + \text{sources}$. Le régime permanent s'obtient en annulant la dérivée.

### Q15
> [!INDICATION]
> Application numérique directe de $D_{v,m} = S/(C_{lim}-C_{ext})$ avec les valeurs de l'énoncé (attention aux unités, tout en kg et m³).

> [!INDICATION]
> Pour commenter : convertir le débit massique $D_m = 150\ \mathrm{kg/h}$ de la partie I en débit volumique via $\rho_{air} \approx p_0 M_{as}/(RT) \approx 1{,}2\ \mathrm{kg/m^3}$ et comparer à $D_{v,m}$.

#### Solution
$$\boxed{D_{v,m} = \frac{0{,}30}{1{,}0\cdot 10^{-2} - 7{,}0\cdot 10^{-3}} = \frac{0{,}30}{3{,}0\cdot 10^{-3}} = 100\ \mathrm{m^3\cdot h^{-1}}}$$

À $20\ \degree\mathrm{C}$, $\rho_{air} \approx \dfrac{p_0 M_{as}}{RT} \approx 1{,}19\ \mathrm{kg\cdot m^{-3}}$, donc $D_v \approx 150/1{,}19 \approx 126\ \mathrm{m^3\cdot h^{-1}} > 100\ \mathrm{m^3\cdot h^{-1}}$ : **le débit de la VMC double flux convient**, avec une marge d'environ 25 %.

**II.2 — Principe d'un capteur d'humidité capacitif**

### Q16
> [!INDICATION]
> Invariance par rotation autour de $(O,\vec{u_z})$ → pas de dépendance en $\theta$. Tout plan contenant l'axe est plan de symétrie des charges → le champ y est contenu.

#### Solution
Invariance par rotation autour de $(O,\vec{u_z})$ : les composantes de $\vec{E}$ ne dépendent pas de $\theta$. Le plan $(\vec{u_r},\vec{u_z})$ passant par M est un plan de symétrie de la distribution de charges et de courants, donc $E_\theta = 0$ :

$$\boxed{\vec{E}(M,t) = E_r(r, z, t)\,\vec{u_r} + E_z(r, z, t)\,\vec{u_z}}$$

### Q17
> [!INDICATION]
> Si $rot\,\vec{E} \approx 0$, regarder la composante orthoradiale du rotationnel en coordonnées cylindriques (donnée dans l'énoncé) : elle relie $\partial E_r/\partial z$ et $\partial E_z/\partial r$. Ordre de grandeur avec les échelles $d$ et $a$.

> [!INDICATION]
> Avec $E_r \approx 0$ (effets de bord négligeables, $d \ll a$), utiliser l'équation de Maxwell-Gauss dans le vide entre armatures pour conclure sur la dépendance en $z$ de $E_z$.

#### Solution
Composante selon $\vec{u_\theta}$ de $\overrightarrow{rot}\,\vec{E}$ : $\dfrac{\partial E_r}{\partial z} - \dfrac{\partial E_z}{\partial r} = 0$. En ordre de grandeur :

$$\frac{E_r}{d} \sim \frac{E_z}{a}$$

$$\boxed{\frac{E_r}{E_z} \sim \frac{d}{a} \ll 1}$$

On retient $E_r \approx 0$. Maxwell-Gauss dans le vide ($div\,\vec{E} = 0$) : $\dfrac{1}{r}\dfrac{\partial(rE_r)}{\partial r} + \dfrac{\partial E_z}{\partial z} = 0$ donne $\partial E_z/\partial z = 0$ :

$$\boxed{\vec{E}(M,t) = E_z(r,t)\,\vec{u_z}}$$

> [!METHODE]
> En électromagnétisme, commencer toujours par les symétries/invariances (ici : symétrie cylindrique + plan de symétrie), puis une équation de Maxwell pour éliminer les composantes parasites.

### Q18
> [!INDICATION]
> Appliquer le théorème de Gauss à un cylindre fermé d'axe $(O,\vec{u_z})$ qui entoure l'armature supérieure : une base entre les armatures, l'autre à l'extérieur (champ nul d'après l'énoncé). Attention à l'orientation de la normale sortante.

#### Solution
Surface de Gauss : cylindre fermé d'axe $(O,\vec{u_z})$ et de rayon $a$ entourant l'armature supérieure (charge $q(t)$, en $z=d$) ; base inférieure entre les armatures (normale sortante $-\vec{u_z}$), base supérieure à l'extérieur (champ nul). Le flux latéral est nul (champ selon $\vec{u_z}$), celui de la base inférieure vaut $-E_{0,z}(t)\,\pi a^2$ ; la charge intérieure est $q(t)$ :

$$-E_{0,z}(t)\,\pi a^2 = \frac{q(t)}{\varepsilon_0}$$

$$\boxed{\vec{E}_0(t) = -\frac{q(t)}{\varepsilon_0\,\pi a^2}\,\vec{u_z} = -\frac{q_0\cos(2\pi f t)}{\varepsilon_0\,\pi a^2}\,\vec{u_z}}$$

> [!PIEGE]
> L'armature supérieure porte $q(t)$ et $\vec{u_z}$ est dirigé vers le haut : pour $q>0$, le champ va de l'armature positive vers l'armature négative, donc selon $-\vec{u_z}$. Le signe se retrouve en Q20 : $V_0(z=d) - V_0(z=0) = +q/C$.

### Q19
> [!INDICATION]
> Le champ total est $\vec{E}_0 + \vec{E}_2$ ; la condition $rot\,\vec{E} \approx 0$ exige que le terme correctif soit négligeable devant le terme principal.

> [!INDICATION]
> $c/f$ est la longueur d'onde $\lambda$ : interpréter en termes de longueur d'onde et de régime quasi-statique.

#### Solution
Condition : $\boxed{\dfrac{E_2}{E_0} \ll 1}$. Elle est réalisée si $a \ll \dfrac{c}{f} = \lambda$. **Interprétation** : la taille du condensateur est très petite devant la longueur d'onde $\lambda$ à la fréquence $f$ (durée de propagation $a/c$ très petite devant la période $1/f$) ; on est en **régime quasi-statique** (ARQS) — le champ à l'instant $t$ est le champ électrostatique des charges présentes à ce même instant, les effets de propagation étant négligeables.

### Q20
> [!INDICATION]
> $\vec{E}_0 = -\overrightarrow{grad}\,V_0$ avec un champ uniforme selon $\vec{u_z}$ s'intègre directement en $z$.

> [!INDICATION]
> $V_0(d) - V_0(0) = -E_{0,z}\,d$, positif si $q > 0$ ; la capacité est définie par $q = C\,[V_0(d) - V_0(0)]$ ($q$ : charge de l'armature en $z = d$).

#### Solution
$$\frac{\partial V_0}{\partial z} = -E_{0,z}(t) = \frac{q(t)}{\varepsilon_0\,\pi a^2}$$

$$\boxed{V_0(M,t) = \frac{q(t)}{\varepsilon_0\,\pi a^2}\,z + \mathrm{cste}}$$

$$V_0(d) - V_0(0) = \frac{q(t)\,d}{\varepsilon_0\,\pi a^2}$$

$$\boxed{C = \frac{q}{V_0(d) - V_0(0)} = \frac{\varepsilon_0\,\pi a^2}{d}}$$

### Q21
> [!INDICATION]
> Voir le pont comme deux branches en parallèle sous la tension $e$ : l'une $(R_1, R_2)$ avec le point A au milieu, l'autre $(Z_0, Z)$ avec le point B au milieu. Exprimer $u_{AN}$ et $u_{BN}$ par le diviseur de tension.

#### Solution
$$u_{AN} = e\,\frac{R_2}{R_1+R_2}$$

$$u_{BN} = e\,\frac{Z}{Z_0+Z}$$

$$u = u_{AN} - u_{BN} = e\left(\frac{R_2}{R_1+R_2} - \frac{Z}{Z_0+Z}\right)$$

$$\boxed{u = \frac{R_2 Z_0 - R_1 Z}{(R_1+R_2)(Z_0+Z)}\,e}$$

### Q22
> [!INDICATION]
> Équilibre = $u = 0$ pour tout $e$, soit $R_2 Z_0 = R_1 Z$. Écrire $Z_0$ et $Z$ (associations parallèles $R//C$) sous la forme $R/(1+jRC\omega)$.

> [!INDICATION]
> Après produit en croix, identifier parties réelle et imaginaire : une égalité entre deux complexes équivaut à deux égalités réelles.

#### Solution
$Z_0 = \dfrac{R_0}{1+jR_0C_0\omega}$, $Z = \dfrac{R}{1+jRC\omega}$. La condition $R_2Z_0 = R_1Z$ s'écrit :

$$\frac{R_2 R_0}{1+jR_0C_0\omega} = \frac{R_1 R}{1+jRC\omega}$$

Par identification des parties réelle et imaginaire :

$$\boxed{R = \frac{R_2}{R_1}\,R_0}$$

$$\boxed{C = \frac{R_1}{R_2}\,C_0}$$

> [!PIEGE]
> La condition d'équilibre est une égalité entre **complexes** : elle fournit deux conditions réelles (une pour $R$, une pour $C$), d'où les deux réglages $R_0$ et $C_0$. Ici, elles ne dépendent pas de $\omega$.

### Q23
> [!INDICATION]
> À l'équilibre, $C = (R_1/R_2)C_0$ : calculer cette capacité, puis lire le degré hygrométrique correspondant sur la courbe d'étalonnage du capteur.

#### Solution
$$C = \frac{R_1}{R_2}\,C_0 = 0{,}1 \times 1{,}44\ \mathrm{nF} = 144\ \mathrm{pF} = 1{,}44\cdot 10^{-10}\ \mathrm{F}$$

Lecture de la **courbe d'étalonnage (figure 6)** à l'ordonnée $C = 144\ \mathrm{pF}$ (la courbe passe par $140\ \mathrm{pF}$ à 30 % et $145\ \mathrm{pF}$ vers 52 %) :

$$\boxed{\varphi \approx 48\ \%}$$

(lecture graphique, à quelques pour cent près).

#### Compléments de cours — Partie II (air humide, condensateur, pont de Sauty)

**Air humide.** Mélange idéal de gaz parfaits : loi de Dalton $p = p_{as} + p_e$ ; chaque espèce vérifie $p_i V = (m_i/M_i)RT$. Degré hygrométrique $\varphi = p_e/p_{e,sat}(T)$ ; humidité spécifique $\phi = m_e/m_{as} = (M_e p_e)/(M_{as} p_{as})$. Saturer un volume $V$ à $T$ fixée : ajouter $\Delta m_e = M_e V (p_{e,sat}-p_e)/(RT)$ de vapeur. Bilan sur une espèce dans un volume balayé à débit $D_v$ : $V\,dC/dt = S + D_v C_{ext} - D_v C$.

**Condensateur cylindrique en régime quasi-statique.** Symétrie cylindrique + plans de symétrie contenant l'axe → $\vec{E} = E_r(r,z,t)\vec{u_r} + E_z(r,z,t)\vec{u_z}$. Si $rot\,\vec{E}\approx 0$ et $d \ll a$ : $E_r/E_z \sim d/a \ll 1$, puis $div\,\vec{E}=0$ (vide) → $\vec{E} = E_z(r,t)\vec{u_z}$. Champ uniforme (effets de bord négligeables) : Gauss sur un cylindre entourant l'armature supérieure → $\vec{E}_0 = -q/(\varepsilon_0\pi a^2)\,\vec{u_z}$ ; $V_0(z) = qz/(\varepsilon_0\pi a^2) + \mathrm{cste}$ ; $C = \varepsilon_0\pi a^2/d$. Validité de l'ARQS : $a \ll \lambda = c/f$.

**Pont de Sauty.** Deux branches en parallèle sous $e$ : $(R_1,R_2)$ et $(Z_0,Z)$ ; $u = u_{AN}-u_{BN}$ avec les diviseurs de tension. Impédance d'un parallèle $R//C$ : $Z = R/(1+jRC\omega)$. Équilibre ($u=0$ à toute pulsation) : $R_2Z_0 = R_1Z$, d'où $R = (R_2/R_1)R_0$ et $C = (R_1/R_2)C_0$ — le pont mesure simultanément la résistance de fuite et la capacité du capteur.

## Partie III — Nuisances sonores

Cette partie construit l'acoustique linéaire (Q24–Q31), la théorie de Sabine (Q32–Q35), puis le résonateur de Helmholtz seul (Q36–Q40) et en charge sur une conduite (Q41–Q44). **Rappel de cours** : équation d'Euler $\rho\,[\partial\vec{v}/\partial t + (\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v}] = -\overrightarrow{\mathrm{grad}}\,p$ ; conservation de la masse $\partial\rho/\partial t + div(\rho\vec{v}) = 0$ ; isentropique $p\rho^{-\gamma} = cste$ ; d'Alembert $\partial^2 p_1/\partial t^2 = c^2\partial^2 p_1/\partial x^2$ ; onde plane progressive : $v_1 = \pm p_1/(\rho_0 c)$ ; énergie sonore $\langle e\rangle_T = \frac{1}{2}\rho_0\langle v_1^2\rangle + \frac{1}{2}\chi_{S,0}\langle p_1^2\rangle$ ; intensité $I = \langle p_1 v_1\rangle = c\langle e\rangle_T$ ; niveau $L_I = 10\log(I/I_0)$.

**III.1 — Correction acoustique et théorie de la réverbération de Sabine**

### Q24
> [!INDICATION]
> « Approximation acoustique » = petites perturbations : comparer $p_1$ à $p_0$, $\rho_1$ à $\rho_0$, $v_1$ à $c$ ; linéariser au premier ordre.

#### Solution
On suppose $|p_1| \ll p_0$, $|\rho_1| \ll \rho_0$ et $|v_1| \ll c$ : on linéarise les équations de la mécanique des fluides au **premier ordre** en les perturbations (on néglige tous les produits de perturbations).

### Q25
> [!INDICATION]
> Équation d'Euler 1D sans pesanteur (ne pas oublier l'accélération convective $v\,\partial v/\partial x$, du second ordre), linéarisée avec $\rho = \rho_0 + \rho_1$, $p = p_0 + p_1$, $v = v_1$.

> [!INDICATION]
> Seconde équation : conservation de la masse $\partial\rho/\partial t + \partial(\rho v)/\partial x = 0$, linéarisée (le produit $\rho_1 v_1$ est du second ordre).

#### Solution
Euler : $\rho\left(\dfrac{\partial v}{\partial t} + v\dfrac{\partial v}{\partial x}\right) = -\dfrac{\partial p}{\partial x}$ ; le terme convectif et $\rho_1\,\partial v_1/\partial t$ sont du second ordre, d'où l'équation linéarisée :

$$\boxed{\rho_0\frac{\partial v_1}{\partial t} + \frac{\partial p_1}{\partial x} = 0}$$

Conservation de la masse : $\dfrac{\partial\rho}{\partial t} + \dfrac{\partial(\rho v)}{\partial x} = 0$, linéarisée :

$$\boxed{\frac{\partial\rho_1}{\partial t} + \rho_0\frac{\partial v_1}{\partial x} = 0}$$

### Q26
> [!INDICATION]
> Évolution isentropique : linéariser $d\rho = (\partial\rho/\partial p)_S\,dp$ à l'équilibre, et reconnaître la définition de $\chi_S$.

#### Solution
$\rho_1 = \left(\dfrac{\partial\rho}{\partial p}\right)_{S,0} p_1$ et $\chi_S = \dfrac{1}{\rho}\left(\dfrac{\partial\rho}{\partial p}\right)_S$, donc :

$$\boxed{\rho_1 = \rho_0\,\chi_{S,0}\,p_1}$$

### Q27
> [!INDICATION]
> Dériver l'équation d'Euler par rapport à $x$, l'équation de masse par rapport à $t$, éliminer $v_1$ puis $\rho_1$ : il apparaît une équation de d'Alembert pour $p_1$.

#### Solution
Euler dérivée par rapport à $x$ et masse dérivée par rapport à $t$ donnent $\dfrac{\partial^2\rho_1}{\partial t^2} = \dfrac{\partial^2 p_1}{\partial x^2}$ ; avec $\rho_1 = \rho_0\chi_{S,0}\,p_1$ (Q26) :

$$\frac{\partial^2 p_1}{\partial t^2} = \frac{1}{\rho_0\chi_{S,0}}\frac{\partial^2 p_1}{\partial x^2}$$

Célérité :

$$\boxed{c = \frac{1}{\sqrt{\rho_0\chi_{S,0}}}}$$

### Q28
> [!INDICATION]
> Gaz parfait isentropique : loi de Laplace $pV^\gamma = cste$, à réécrire avec $\rho = m/V$. En déduire $\chi_{S,0} = 1/(\gamma p_0)$ et réinjecter dans l'expression de $c$.

#### Solution
$p\,\rho^{-\gamma} = \mathrm{cste}$ → $\dfrac{dp}{p} = \gamma\dfrac{d\rho}{\rho}$ → $\chi_{S,0} = \dfrac{1}{\gamma p_0}$. Alors $c^2 = \dfrac{1}{\rho_0\chi_{S,0}} = \dfrac{\gamma p_0}{\rho_0}$ :

$$\boxed{c = \sqrt{\frac{\gamma p_0}{\rho_0}}}$$

### Q29
> [!INDICATION]
> Partir de l'équation d'Euler linéarisée avec $p_1 = p_{1,m}\cos(\omega t - kx)$ : intégrer $\partial v_1/\partial t$ en utilisant $k/\omega = 1/c$.

#### Solution
$$v_1 = \frac{k}{\rho_0\omega}p_{1,m}\cos(\omega t - kx) = \frac{p_1}{\rho_0 c}$$

$$\boxed{Z_c = \frac{p_1}{v_1} = \rho_0 c}$$

Pour l'onde rétrograde ($\omega t + kx$) : $v_1 = -p_1/(\rho_0 c)$, soit $p_1/v_1 = -\rho_0 c$.

> [!METHODE]
> Onde plane progressive : la surpression et la vitesse particulaire sont **en phase** dans le sens de propagation, en opposition de phase dans l'autre sens ; $Z_c = \rho_0 c$ est réelle.

### Q30
> [!INDICATION]
> Identifier les deux termes de $\langle e\rangle_T$ (cinétique et élastique) ; utiliser $v_1 = p_1/(\rho_0 c)$ et $\chi_{S,0} = 1/(\rho_0 c^2)$ pour tout exprimer avec $p_{1,m}$.

#### Solution
Terme $\frac{1}{2}\rho_0\langle v_1^2\rangle$ : énergie **cinétique** volumique moyenne. Terme $\frac{1}{2}\chi_{S,0}\langle p_1^2\rangle$ : énergie **potentielle élastique** (compression) volumique moyenne. Avec $\langle p_1^2\rangle = p_{1,m}^2/2$ :

$$\langle e\rangle_T = \frac{1}{2}\rho_0\frac{p_{1,m}^2}{2\rho_0^2c^2} + \frac{1}{2}\frac{1}{\rho_0 c^2}\frac{p_{1,m}^2}{2}$$

$$\boxed{\langle e\rangle_T = \frac{p_{1,m}^2}{2\rho_0 c^2}}$$

### Q31
> [!INDICATION]
> $I = \langle p_1 v_1\rangle$ ; vérifier l'homogénéité de $p_1 v_1$ (Pa·m/s = W/m²) ; pour l'onde progressive, remplacer $v_1$ par $p_1/(\rho_0 c)$ et comparer à $\langle e\rangle_T$.

#### Solution
$[p_1 v_1] = \mathrm{Pa\cdot m\cdot s^{-1}} = \mathrm{W\cdot m^{-2}}$ : c'est une puissance surfacique. Pour l'onde progressive :

$$I = \left\langle \frac{p_1^2}{\rho_0 c}\right\rangle = \frac{p_{1,m}^2}{2\rho_0 c}$$

$$\boxed{I = c\,\langle e\rangle_T}$$

### Q32
> [!INDICATION]
> Puissance incidente sur les parois = intensité réverbérée × surface $S$ ; la fraction absorbée est $\alpha_m$. Pour l'énergie : utiliser $I_r = c\langle e_r\rangle_T/4$ et multiplier par $V$.

#### Solution
$$\boxed{\mathcal{P}_a = \alpha_m S\,I_r}$$

$$\mathcal{E}(t) = V\,\langle e_r\rangle_T = V\cdot\frac{4I_r}{c}$$

$$\boxed{\mathcal{E}(t) = \frac{4V\,I_r(t)}{c}}$$

### Q33
> [!INDICATION]
> Bilan d'énergie de la pièce après coupure de la source : $d\mathcal{E}/dt = -\mathcal{P}_a$. Substituer Q32.

> [!INDICATION]
> On obtient une équation du premier ordre ; poser $\tau$ et intégrer avec $I_r(0) = I_{r,0}$.

#### Solution
$$\frac{4V}{c}\frac{dI_r}{dt} = -\alpha_m S I_r$$

$$\boxed{\frac{dI_r}{dt} + \frac{\alpha_m S c}{4V}I_r = 0}$$

$$\tau = \frac{4V}{\alpha_m S c}$$

$$\boxed{I_r(t) = I_{r,0}e^{-t/\tau}}$$

### Q34
> [!INDICATION]
> $\Delta L_I = 10\log(I_r(T_r)/I_{r,0}) = -60$ dB ; utiliser $I_r(T_r) = I_{r,0}e^{-T_r/\tau}$ et $\log = \ln/\ln 10$ (donné dans l'énoncé).

> [!INDICATION]
> Avec $\tau = 4V/(\alpha_m S c)$ et $c = 3{,}4\cdot 10^2\ \mathrm{m/s}$, retrouver le coefficient 0,16 de la formule de Sabine.

#### Solution
$$-60 = 10\log\left(e^{-T_r/\tau}\right) = -\frac{10\,T_r}{\tau\ln 10}$$

$$\boxed{T_r = 6\ln(10)\,\tau = \frac{24\ln 10}{c}\frac{V}{\alpha_m S}}$$

Avec $c = 3{,}4\cdot 10^2\ \mathrm{m\cdot s^{-1}}$ : $\dfrac{24\ln 10}{c} \approx 0{,}16\ \mathrm{s\cdot m^{-1}}$ :

$$\boxed{T_r = 0{,}16\,\frac{V}{\alpha_m S}}$$

### Q35
> [!INDICATION]
> Démarche de résolution de problème : définir $V$ et $S$ de la salle parallélépipédique ; utiliser la mesure salle vide ($T_r = 5{,}0$ s) pour fixer l'absorption $(\alpha_m S)_{vide}$ ; remplacer, sur la surface occupée par le public, $\alpha_m$ par $\alpha_{m,p}$ ; calculer le nouveau $T_r$.

> [!INDICATION]
> Comparer au temps optimal lu sur la figure 7 (courbe « musique symphonique, audition directe ») à $V = 5000\ \mathrm{m^3}$.

#### Solution
Hypothèses : salle parallélépipédique, $V = L\ell h$, $S = 2(L\ell + Lh + \ell h)$ ; le public occupe tout le sol ($S_p = L\ell = 500\ \mathrm{m^2}$), dont le coefficient d'absorption passe de $\alpha_m$ à $\alpha_{m,p}$, les autres parois gardant $\alpha_m$. Littéralement, $\alpha_m = \dfrac{0{,}16\,V}{S\,T_r}$ (salle vide) puis :

$$T'_r = \frac{0{,}16\,V}{\alpha_m\,(S - S_p) + \alpha_{m,p}\,S_p}$$

Numériquement :

$$V = 25\times20\times10 = 5{,}0\cdot10^3\ \mathrm{m^3}$$

$$S = 2(500+250+200) = 1900\ \mathrm{m^2}$$

Salle vide : $\alpha_m = 0{,}16\times5000/(1900\times5{,}0) \approx 0{,}084$. Avec le public : $0{,}084\times1400 + 0{,}90\times500 \approx 568\ \mathrm{m^2}$ :

$$\boxed{T'_r = \frac{0{,}16\times5000}{568} \approx 1{,}4\ \mathrm{s}}$$

La figure 7 (courbe 2 à $V = 5{,}0\cdot10^3\ \mathrm{m^3}$, lecture graphique) donne $T_{r,op} \approx 1{,}7$ à $1{,}8\ \mathrm{s}$. **Conclusion : oui**, le public ramène $T_r$ de $5{,}0\ \mathrm{s}$ à environ $1{,}4\ \mathrm{s}$, du même ordre que l'optimal (un peu en dessous si tout le sol est occupé ; un public sur environ 70 % du sol donnerait $T'_r \approx T_{r,op}$) : la qualité d'écoute devient satisfaisante.

#### Compléments de cours — Partie III.1 (ondes sonores, Sabine)

**Acoustique linéaire.** Approximation acoustique : $p_1 \ll p_0$, $\rho_1 \ll \rho_0$, $v_1 \ll c$ → équations linéarisées (Euler + conservation de la masse). Isentropique : $\rho_1 = \rho_0\chi_{S,0}p_1$. On aboutit à d'Alembert pour $p_1$ : $c = 1/\sqrt{\rho_0\chi_{S,0}}$ ; gaz parfait : $c = \sqrt{\gamma p_0/\rho_0}$ (Laplace $p\rho^{-\gamma} = cste$). Onde plane progressive $p_1 = p_{1,m}\cos(\omega t - kx)$ : $v_1 = p_1/(\rho_0 c)$ (signe $-$ en sens inverse), $Z_c = \rho_0 c$. Énergie volumique moyenne $\langle e\rangle_T = \frac{1}{2}\rho_0\langle v_1^2\rangle + \frac{1}{2}\chi_{S,0}\langle p_1^2\rangle = p_{1,m}^2/(2\rho_0 c^2)$ (équipartition cinétique/élastique) ; intensité $I = \langle p_1 v_1\rangle = c\langle e\rangle_T$ (W/m²).

**Théorie de Sabine.** Champ réverbéré supposé uniforme : $I_r = c\langle e_r\rangle_T/4$. Puissance absorbée $\mathcal{P}_a = \alpha_m S I_r$ ; énergie $\mathcal{E} = 4V I_r/c$. Bilan après coupure de la source : $\dfrac{dI_r}{dt} + \dfrac{\alpha_m S c}{4V}I_r = 0$ → décroissance exponentielle de temps $\tau = 4V/(\alpha_m S c)$. Temps de réverbération ($-60$ dB) : $T_r = 6\ln 10\,\tau = \dfrac{24\ln 10}{c}\dfrac{V}{\alpha_m S} \approx 0{,}16\,\dfrac{V}{\alpha_m S}$ (Sabine, avec $c \approx 340\ \mathrm{m/s}$ à 20 °C).

**III.2 — Principe d'un silencieux à résonateur de Helmholtz**

### Q36
> [!INDICATION]
> La tranche d'air du col est soumise à $p_0$ d'un côté, $p_c(t)$ de l'autre : résultante $(p_0 - p_c)s\,\vec{u_x}$.

> [!INDICATION]
> Pour la cavité : isentropique ($p\rho^{-\gamma}=cste$) + conservation de la masse $\rho_c(V_c - sx) = \rho_0 V_c$ → $p_c \approx p_0(1+\gamma sx/V_c)$ au premier ordre. En déduire la raideur $k$, et utiliser $c^2 = \gamma p_0/\rho_0$ (Q28).

#### Solution
$$\boxed{\vec{F}_p = (p_0 - p_c)s\,\vec{u_x}}$$

$\dfrac{\rho_c}{\rho_0} = \left(1-\dfrac{sx}{V_c}\right)^{-1} \approx 1 + \dfrac{sx}{V_c}$, donc :

$$\boxed{p_c(t) \approx p_0\left(1 + \frac{\gamma s x}{V_c}\right)}$$

$$\vec{F}_p = -\frac{\gamma p_0 s^2}{V_c}x\,\vec{u_x} = -k x\,\vec{u_x}$$

$$\boxed{k = \frac{\gamma p_0 s^2}{V_c} = \frac{\rho_0 c^2 s^2}{V_c}}$$

### Q37
> [!INDICATION]
> PFD sur la tranche d'air de masse $m = \rho_0 s\ell$ soumise à la seule force de rappel : équation d'oscillateur harmonique.

> [!INDICATION]
> $\omega_0^2 = k/m$ ; exprimer $f_0 = \omega_0/(2\pi)$ avec le $k$ de Q36.

#### Solution
$$m\ddot{x} = -kx$$

$$\ddot{x} + \frac{k}{m}x = 0$$

Oscillateur harmonique, $\omega_0^2 = \dfrac{k}{m} = \dfrac{c^2 s}{\ell V_c}$ :

$$\boxed{f_0 = \frac{1}{2\pi}\sqrt{\frac{c^2 s}{\ell V_c}} = \frac{c}{2\pi}\sqrt{\frac{s}{\ell V_c}}}$$

### Q38
> [!INDICATION]
> Dans le modèle non dissipatif, quelle allure a le signal libre ? Comparer avec l'enregistrement (figure 9) : enveloppe constante ou décroissante ?

> [!INDICATION]
> Pour $Q$ : calculer d'abord $f_0$ avec les valeurs numériques ($V_c$, $s$, $\ell$, $c$), puis utiliser la décroissance de l'amplitude lue sur la figure 9 : $Q = \pi f_0\, t/\ln(A_0/A(t))$.

#### Solution
Modèle : **sinusoïde pure** (harmonique, amplitude constante). Figure 9 : régime **pseudo-périodique amorti** (enveloppe exponentielle). Écart = dissipations négligées (viscosité dans le col, pertes thermiques, rayonnement).

Fréquence propre du modèle avec $V_c = 7{,}91\cdot10^{-4}\ \mathrm{m^3}$, $s = 1{,}89\cdot10^{-4}\ \mathrm{m^2}$, $\ell = 5{,}0\cdot10^{-2}\ \mathrm{m}$, $c = 343\ \mathrm{m/s}$ :

$$f_0 = \frac{343}{2\pi}\sqrt{\frac{1{,}89\cdot10^{-4}}{5{,}0\cdot10^{-2}\times7{,}91\cdot10^{-4}}} \approx 119\ \mathrm{Hz}$$

Facteur de qualité : l'enveloppe décroît comme $e^{-\omega_0 t/(2Q)}$ ; avec $A_0 \approx 0{,}8\ \mathrm{V}$, $A(0{,}10\ \mathrm{s}) \approx 0{,}2\ \mathrm{V}$ et une pseudo-fréquence voisine de $100\ \mathrm{Hz}$ (lecture figure 9, Q39) :

$$Q = \pi f\frac{t}{\ln(A_0/A(t))} \approx \pi\times100\times\frac{0{,}10}{\ln 4} \approx 23$$

$$\boxed{Q \approx 2\cdot10^{1} \ \text{(ordre de grandeur, lecture graphique)}}$$

### Q39
> [!INDICATION]
> Mesurer la pseudo-période sur la figure 9 et comparer à $1/f_0$ du modèle (Q38). Quel terme du modèle est sous-estimé ?

> [!INDICATION]
> Les couches d'air de part et d'autre du col sont entraînées : la masse oscillante est plus grande → longueur effective $\ell_{eff} > \ell$ (corrections d'extrémité en $r = \sqrt{s/\pi}$).

#### Solution
Une vingtaine de pseudo-périodes en $0{,}20\ \mathrm{s}$ : $T \approx 10\ \mathrm{ms}$, soit $f \approx 100$–$105\ \mathrm{Hz}$ (lecture graphique), environ 15 % sous $f_0 \approx 119\ \mathrm{Hz}$ : le modèle surestime la fréquence. La prise en compte des couches d'air situées **de part et d'autre du col** revient à remplacer $\ell$ par $\ell_{eff} = \ell + \delta_1 + \delta_2$ (typiquement $\delta \approx 0{,}8r$ par extrémité, $r = \sqrt{s/\pi} \approx 7{,}8\ \mathrm{mm}$, soit $\ell_{eff} \approx 62\ \mathrm{mm}$ ; ordre de grandeur hors programme), ce qui augmente la masse oscillante et abaisse la fréquence calculée à $f \approx 107\ \mathrm{Hz}$ : meilleur accord avec la mesure.

### Q40
> [!INDICATION]
> PFD sur la tranche : $m\ddot{x} = s\,p(t) - kx$. En complexe, $x = x_m e^{j\omega t}$ : résoudre pour $x_m$, puis dériver pour obtenir $v_m = j\omega x_m$.

> [!INDICATION]
> Que se passe-t-il quand $\omega \to \omega_0$ dans ce modèle ? Pourquoi la pratique est-elle différente ?

#### Solution
$$m\ddot{x} + kx = s\,p(t)$$

$$(-m\omega^2 + k)x_m = s\,p_m$$

$$x_m = \frac{p_m}{\rho_0\ell(\omega_0^2 - \omega^2)}$$

$$\boxed{\underline{x}(t) = \frac{p_m}{\rho_0\ell(\omega_0^2-\omega^2)}e^{j\omega t}}$$

$$\boxed{v_m = \frac{j\omega\,p_m}{\rho_0\ell(\omega_0^2 - \omega^2)}}$$

À $\omega = \omega_0$ : $\lvert v_m\rvert \to \infty$ (résonance du modèle non amorti). En pratique, les pertes bornent l'amplitude.

> [!PIEGE]
> Ne pas oublier que la force motrice est $s\,p(t)$ (force = pression × section du col), et que la masse de la tranche est $\rho_0 s\ell$ — le $s$ se simplifie dans $x_m$.

### Q41
> [!INDICATION]
> Utiliser le résultat de Q29 : pour une onde selon $+z$, $v = p/Z_c$ ; selon $-z$, $v = -p/Z_c$. Appliquer aux trois ondes.

#### Solution
$$\underline{v_i} = \frac{p_{i,m}}{Z_c}e^{j(\omega t - kz)}$$

$$\underline{v_r} = -\frac{p_{r,m}}{Z_c}e^{j(\omega t + kz)}$$

$$\underline{v_t} = \frac{p_{t,m}}{Z_c}e^{j(\omega t - kz)}$$

### Q42
> [!INDICATION]
> En $z=0$ : continuité de la pression (le col « voit » la pression totale) → $p_m = p_{i,m}+p_{r,m} = p_{t,m}$. Conservation du débit volumique : ce qui entre dans la portion de conduite en $z=0$ alimente l'onde transmise + le col.

#### Solution
$$\boxed{p_m = p_{i,m} + p_{r,m}}$$

$$\boxed{p_m = p_{t,m}}$$

$$S(v_i(0)+v_r(0)) = S\,v_t(0) + s\,v_m$$

$$\boxed{\frac{S}{Z_c}(p_{i,m} - p_{r,m}) = \frac{S}{Z_c}p_{t,m} + s\,v_m}$$

### Q43
> [!INDICATION]
> $L_{TL} = 10\log(|p_{i,m}|^2/|p_{t,m}|^2) = -20\log|p_{t,m}/p_{i,m}|$. Reprendre la relation donnée dans l'énoncé pour $p_{t,m}/p_{i,m}$ (avec $\beta = \ell S\omega_0/(sc)$) et calculer le module.

#### Solution
Avec $\dfrac{p_{t,m}}{p_{i,m}} = \dfrac{1}{1 - \dfrac{j}{2\beta(\omega/\omega_0 - \omega_0/\omega)}}$ :

$$\left|\frac{p_{t,m}}{p_{i,m}}\right|^2 = \frac{1}{1 + \dfrac{1}{4\beta^2(\omega/\omega_0 - \omega_0/\omega)^2}}$$

$$\boxed{L_{TL} = 10\log\left(1 + \frac{1}{4\beta^2\left(\frac{\omega}{\omega_0} - \frac{\omega_0}{\omega}\right)^2}\right)\ \mathrm{dB}}$$

> [!METHODE]
> L'indice de perte de transmission mesure le rapport des puissances (ou des pressions quadratiques) incidente et transmise, en dB : un grand $L_{TL}$ = forte atténuation.

### Q44
> [!INDICATION]
> Sur la figure 11, où se situe le maximum de $L_{TL}$ ? Quelle est donc la nature du filtre ?

> [!INDICATION]
> Pour $\beta$ fixé, faire varier $\alpha$ sur les courbes : que devient le pic de résonance (hauteur, largeur) ? Quel intérêt pratique ?

#### Solution
Les courbes de la figure 11 présentent un **maximum d'atténuation centré sur $f_0$** : le résonateur de Helmholtz est un **filtre coupe-bande** (réjecteur) autour de sa fréquence de résonance. Pour $\beta$ fixé, quand $\alpha$ augmente, le pic **s'abaisse et s'élargit** : l'atténuation est moins intense mais s'étend sur une **bande plus large** autour de $f_0$ — intéressant pour un bruit dont la fréquence varie ou est mal définie (matériaux poreux dans le col) ; cela évite aussi l'amplitude infinie du modèle non amorti.

#### Compléments de cours — Partie III.2 (résonateur de Helmholtz, filtrage)

**Résonateur de Helmholtz.** La tranche d'air du col (masse $m = \rho_0 s\ell$) sur la cavité (compression isentropique) forme un oscillateur de raideur $k = \gamma p_0 s^2/V_c = \rho_0 c^2 s^2/V_c$ et de fréquence propre $f_0 = \dfrac{c}{2\pi}\sqrt{\dfrac{s}{\ell V_c}}$. En pratique : oscillations amorties (viscosité, pertes thermiques), facteur de qualité $Q = \pi f_0\tau_a$ lu sur l'enveloppe ; longueur effective $\ell_{eff} > \ell$ (couches d'air entraînées aux extrémités du col). En régime forcé : $v_m = \dfrac{j\omega p_m}{\rho_0\ell(\omega_0^2-\omega^2)}$, résonance à $\omega_0$ (amplitude infinie sans amortissement, bornée en pratique).

**Résonateur en dérivation sur une conduite.** Ondes incidente/réfléchie/transmise : $v_i = p_i/Z_c$, $v_r = -p_r/Z_c$, $v_t = p_t/Z_c$ avec $Z_c = \rho_0 c$. En $z=0$ : continuité de la pression ($p_m = p_{i,m}+p_{r,m} = p_{t,m}$) et conservation du débit volumique ($S(v_i+v_r) = S v_t + s v_m$). Il en résulte un filtre **coupe-bande** centré sur $f_0$ : $L_{TL} = 10\log\left(1 + \dfrac{1}{4\beta^2(\omega/\omega_0-\omega_0/\omega)^2}\right)$ dB avec $\beta = \ell S\omega_0/(sc)$ ; l'amortissement $\alpha$ (matériaux poreux) abaisse et élargit le pic de résonance.

## Bilan

**Méthodes à retenir** :

- **Thermodynamique des systèmes ouverts** : construire le système fermé « contenu à t + masse entrante pendant dt » ; conservation de la masse → $D_m$ ; premier principe → forme enthalpique $D_m\Delta(h+e_c+e_p) = \mathcal{P}_u+\mathcal{P}_{th}$ (Q1–Q4) ; échangeur isolé = conservation des puissances enthalpiques (Q7) ; bilan de logement : chauffage = pertes pariétales + réchauffage de l'air neuf (Q9–Q10).
- **Air humide** : Dalton + gaz parfaits espèce par espèce (Q12–Q13) ; bilan d'espèce dans un volume balayé, régime permanent (Q14–Q15) ; symétries puis Maxwell-Gauss en ARQS pour le condensateur (Q16–Q20) ; pont de Sauty : diviseurs de tension, impédances parallèles, identification réel/imaginaire (Q21–Q23).
- **Acoustique linéaire** : linéarisation (Euler + masse) + isentropique → d'Alembert, $c = \sqrt{\gamma p_0/\rho_0}$, $Z_c = \rho_0 c$, $I = c\langle e\rangle_T$ (Q24–Q31) ; Sabine : bilan d'énergie du champ réverbéré, $T_r = 0{,}16\,V/(\alpha_m S)$ (Q32–Q35) ; Helmholtz : oscillateur $k = \rho_0c^2s^2/V_c$, $f_0 = \dfrac{c}{2\pi}\sqrt{s/(\ell V_c)}$, résonance forcée, filtre coupe-bande en charge (Q36–Q44).

**Pré-requis à revoir** : premier principe et enthalpie, loi de Laplace et capacités thermiques des gaz parfaits, transferts thermiques conductifs (résistance thermique), équations de Maxwell (symétries, Gauss, ARQS), ponts en régime sinusoïdal (impédances complexes), équations différentielles du premier ordre et oscillateur harmonique, ondes mécaniques (d'Alembert, impédance, intensité).

**Questions classiques transposables** : Q4 (premier principe en écoulement), Q7 (échangeur), Q10 (pourcentage d'économie), Q14 (bilan d'espèce), Q18/Q20 (capacité par Gauss), Q22 (équilibre d'un pont), Q27–Q29 (célérité et impédance acoustiques), Q33–Q34 (décroissance exponentielle et temps de réverbération), Q36–Q37 (modèle masse-ressort d'un résonateur), Q40 (résonance forcée), Q43–Q44 (filtre coupe-bande).

**Lectures graphiques** : figure 6 (Q23, $\varphi \approx 48\ \%$), figure 7 (Q35, $T_{r,op} \approx 1{,}7$–$1{,}8\ \mathrm{s}$), figure 9 (Q38–Q39, $Q \approx 20$, $f \approx 100$–$105\ \mathrm{Hz}$), figure 11 (Q44) : valeurs données à la précision du tracé.
