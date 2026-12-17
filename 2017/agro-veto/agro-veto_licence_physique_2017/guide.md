# Agro-Véto Licence — Physique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Le cahier commun B–MP17 totalise 20 points. Ce fichier couvre les pages 3 et 4 de physique, sur 8 points. Les pages 1 et 2 sont corrigées dans le dossier de mathématiques.

## Aborder le sujet

Conservez des volumes en mètres cubes et des températures absolues dans la loi des gaz parfaits. Fixez le signe de chaque transfert avant de calculer.

## A — État initial

### A1 — Volume et hauteur de confiture

> [!INDICATION]
> Convertissez les masses et longueurs en unités SI.

#### Solution

La section cylindrique vaut $S_c=\pi(0{,}070)^2/4$. Le volume $V_c=m/\rho=0{,}350/1230=2{,}846\times10^{-4}$ m³ et la hauteur $H_c=V_c/S_c=0{,}07394$ m.

### A2 — Espace occupé par le gaz

> [!INDICATION]
> Soustrayez le volume de confiture au volume intérieur.

#### Solution

$V_g=S_cH-V_c=\pi(0{,}070)^2(0{,}085)/4-0{,}350/1230\simeq4{,}26\times10^{-5}$ m³.

### A3 — Quantités de gaz initiales

> [!INDICATION]
> Travaillez en kelvins et appliquez les fractions molaires.

#### Solution

$n_{\rm gaz}=p_iV_g/(RT_i)$. La moitié est vapeur d’eau et la moitié diazote, donc $n_{e,i}=n_a=0{,}5(1{,}013\times10^5)(4{,}26\times10^{-5})/(8{,}314\times363{,}15)\simeq7{,}14\times10^{-4}$ mol.

### A4 — Pression au fond

> [!INDICATION]
> Ajoutez le poids par unité de surface de la colonne liquide.

#### Solution

$p_{\rm fond,i}=p_i+\rho gH_c\simeq101300+1230(9{,}81)(0{,}07394)=1{,}022\times10^5$ Pa.

## B — État final

### B1 — Pression finale d’azote

> [!INDICATION]
> La quantité d’azote et le volume gazeux sont conservés.

#### Solution

$p_{a,f}=n_aRT_a/V_g=(0{,}5p_i)293{,}15/363{,}15\simeq4{,}09\times10^4$ Pa.

### B2 — Pression totale finale

> [!INDICATION]
> L’eau liquide fixe la pression partielle de sa vapeur.

#### Solution

La loi de Dalton donne $p_f=p_{a,f}+p_{\rm sat}(20^\circ\mathrm C)\simeq4{,}09\times10^4+2337=4{,}32\times10^4$ Pa.

### B3 — Force sur le couvercle

> [!INDICATION]
> Choisissez un sens positif et soustrayez les deux poussées.

#### Solution

En prenant la verticale montante positive, $F_z=(p_f-p_{\rm atm})S_c\simeq(43200-101300)\pi(0{,}070)^2/4=-224$ N. La résultante est dirigée vers le bas.

## C — Énergie et condensation

### C1 — Variation d’énergie interne

> [!INDICATION]
> Additionnez les capacités thermiques de la confiture et du verre.

#### Solution

$\Delta U=(mc+m_vc_v)(T_a-T_i)=[0{,}350(2750)+0{,}195(800)](20-90)=-7{,}83\times10^4$ J environ.

### C2 — Quantité finale de vapeur

> [!INDICATION]
> Appliquez la loi des gaz parfaits à la pression partielle de l’eau.

#### Solution

$n_{e,f}=p_{\rm sat}V_g/(RT_a)=2337(4{,}26\times10^{-5})/(8{,}314\times293{,}15)\simeq4{,}08\times10^{-5}$ mol.

### C3 — Masse condensée

> [!INDICATION]
> Convertissez la différence de quantités de matière en masse.

#### Solution

$m_{\rm cond}=(n_{e,i}-n_{e,f})M_e=(7{,}14\times10^{-4}-4{,}08\times10^{-5})0{,}018\simeq1{,}21\times10^{-5}$ kg.

### C4 — Énergie cédée à l’ambiance

> [!INDICATION]
> La condensation libère de l’énergie.

#### Solution

Dans les approximations de l’énoncé, $Q_{\rm cédé}=(mc+m_vc_v)(T_i-T_a)+m_{\rm cond}L\simeq78\,295+27\simeq7{,}83\times10^4$ J. La contribution de condensation est faible devant le refroidissement du verre et de la confiture.

## D — Refroidissement convectif

### D1 — Bilan thermique instantané

> [!INDICATION]
> Comparez énergie interne perdue et flux sortant sur une durée élémentaire.

#### Solution

Posons $C=mc+m_vc_v$. Comme $dU=C\,dT$ et que la chaleur reçue est $-hS(T-T_a)\,dt$, on trouve $C\,dT/dt=-hS(T-T_a)$.

### D2 — Résoudre l’équation

> [!INDICATION]
> Appliquez la condition initiale après intégration.

#### Solution

L’écart $\theta=T-T_a$ vérifie $\theta'=-(hS/C)\theta$. Comme $\theta(0)=T_i-T_a$, $T(t)=T_a+(T_i-T_a)\exp(-hSt/C)$.

### D3 — Temps caractéristique

> [!INDICATION]
> Vérifiez les unités du quotient capacité sur conductance.

#### Solution

$(T-T_a)/(T_i-T_a)=e^{-t/\tau}$ avec $\tau=C/(hS)$. Les unités sont $(\mathrm{J/K})/(\mathrm{W/K})=\mathrm s$. Avec $S=0{,}0225$ m², $\tau=1118{,}5/(10\times0{,}0225)\simeq4970$ s, soit 83 min.

### D4 — Atteindre le seuil de 45 degrés

> [!INDICATION]
> Résolvez l’inégalité sur l’écart à l’ambiante.

#### Solution

$70e^{-t/\tau}<25$ donne $t>\tau\ln(70/25)$. Avec l’approximation proposée il faut un peu plus d’environ 83 min. Avec le logarithme plus précis, le seuil est franchi vers 85 min.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_physique_b_2017.pdf)

Aucun rapport pédagogique associé dans les archives officielles consultées.
