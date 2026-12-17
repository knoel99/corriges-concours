# Bac technologique STI2D — 5 - Unité méthanisation Porto - EE 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eaebe94d2437f1fb98107ddfb672007210bf08ec#diff-f7ae586d81fe0efe424b19e72e2332346f54ebc11f683d3e022be46ce118b3a7) |

## Présentation du sujet

Oral de contrôle du baccalauréat STI2D, session 2024 (sujet 2024-04-EE) : ingénierie, innovation et développement durable, enseignement spécifique énergies et environnement, coefficient 16. Le candidat prépare le questionnaire pendant une heure, sans document et avec calculatrice, puis dispose de vingt minutes d'interrogation, dont dix minutes d'exposé de ses conclusions.

Le support est l'unité de méthanisation de la station d'épuration (STEP) Porto, en activité depuis 2021, qui traite les eaux usées de St André de Cubzac et de Fronsac, en Gironde, et produit du biogaz à partir des boues. La problématique consiste à valider des solutions qui limitent l'impact environnemental du projet et à montrer que la station produit plus d'énergie qu'elle n'en consomme.

Les questions Q1 à Q5 (enseignements communs) dimensionnent la cuve du digesteur à partir du débit d'eaux usées et vérifient l'acier de l'agitateur. Les questions Q6 à Q10 (enseignement spécifique) portent sur le chauffage des boues par pompe à chaleur (PAC) et sur le bilan énergétique du mois de mai. Les valeurs lues sur les graphiques sont arrondies à la précision du tracé.

## Partie relative aux enseignements communs

### Q1

#### Solution

Le mois le plus défavorable est celui où la STEP reçoit le plus grand volume journalier moyen d'eaux usées. Sur la courbe « Total » du DTR1 (figure 3), qui cumule les apports des deux communes, le maximum est atteint en **mai**. On y lit environ 3 550 m³·jour⁻¹ venant de St André de Cubzac et 2 650 m³·jour⁻¹ venant de Fronsac.

$$\boxed{Q_{\max} \approx 6\,200\ \text{m}^3\cdot\text{jour}^{-1}}$$

Le maximum propre à St André de Cubzac, en juin, ne coïncide pas avec celui du total : c'est bien le total qui fixe le mois le plus défavorable. La valeur relevée est aussi le volume d'entrée maximal ($V_{\max} = 6\,200\ \text{m}^3\cdot\text{jour}^{-1}$) porté par le bloc « File d'eau » du DTR3.

### Q2

#### Solution

Le déshydrateur ne conserve que 1,32 % du volume d'eaux usées (rapport $V_{\text{sortie}}/V_{\text{entrée}}$ du DTR3). Pour le mois le plus défavorable :

$$Q_{\text{boues}} = 1{,}32\ \% \times Q_{\max}$$

$$\begin{aligned}
Q_{\text{boues}} &= 0{,}0132 \times 6\,200 \\
&= 81{,}84\ \text{m}^3\cdot\text{jour}^{-1}
\end{aligned}$$

**Le débit de boues entrant dans le méthaniseur vaut 81,84 m³·jour⁻¹, soit environ 82 m³·jour⁻¹ : la valeur annoncée est vérifiée.**

### Q3

#### Solution

Pour que les boues séjournent 19 jours dans la cuve, celle-ci doit contenir 19 jours de débit de boues :

$$V = Q_{\text{boues}} \times T_{\text{séjour}}$$

$$\begin{aligned}
V &= 82 \times 19 \\
&= 1\,558\ \text{m}^3
\end{aligned}$$

Le DTR2 (figure 4) donne le volume moyen de biogaz produit en fonction du volume du digesteur. La production de 2 000 m³·jour⁻¹ y correspond à un digesteur de **1 600 m³**, point anguleux de la courbe. La courbe étant croissante, un digesteur de 1 558 m³ produirait un peu moins de 2 000 m³·jour⁻¹. La cuve doit satisfaire les deux exigences : on retient le plus grand des deux volumes.

$$\boxed{V_{\text{cuve}} = 1\,600\ \text{m}^3}$$

Le DTR3 indique une cuve de 1 600 m³ et un temps de séjour de 19 jours. Si les 1 600 m³ sont entièrement utilisables et le débit constant, on peut estimer le temps de séjour moyen théorique par le calcul suivant.

$$\begin{aligned}
T_{\text{séjour}} &= \frac{V_{\text{cuve}}}{Q_{\text{boues}}} \\
&= \frac{1\,600}{82} \\
&\approx 19{,}5\ \text{jours}
\end{aligned}$$

**Une cuve de 1 600 m³ stocke les boues pendant au moins 19 jours et assure la production de 2 000 m³·jour⁻¹ de biogaz.**

### Q4

#### Solution

D'après le bloc « Agitateur » du DTR3, l'hélice bipale est en acier **S355** galvanisé. Le tableau du DTR4 (figure 6) donne pour cet acier :

$$\boxed{R_e = 355\ \text{MPa}}$$

La valeur de 480 MPa de la même ligne est la résistance à la traction, contrainte maximale supportée avant rupture : ce n'est pas la grandeur demandée.

### Q5

#### Solution

$$\begin{aligned}
C_{s,\text{théo}} &= \frac{R_e}{\sigma_{\max}} \\
&= \frac{355}{166} \\
&\approx \boxed{2{,}14}
\end{aligned}$$

Le DTR3 impose pour l'agitateur un coefficient de sécurité $C_s = 2$. Le coefficient théorique de 2,14 lui est supérieur. De façon équivalente, la contrainte admissible vaut :

$$\begin{aligned}
\sigma_{\text{adm}} &= \frac{R_e}{C_s} \\
&= \frac{355}{2} \\
&= 177{,}5\ \text{MPa}
\end{aligned}$$

Elle dépasse la contrainte maximale simulée de 166 MPa. Les deux autres aciers du DTR4 ne conviendraient pas : $275/166 \approx 1{,}66$ pour le S275 et $235/166 \approx 1{,}42$ pour le S235, tous deux inférieurs à 2.

**Le coefficient de sécurité théorique (≈ 2,14) dépasse le coefficient exigé (2) : la pale reste dans le domaine élastique avec la marge requise, et le choix de l'acier S355, seul des trois aciers du DTR4 à convenir, est validé.**

## Partie relative à l'enseignement spécifique

### Q6

#### Solution

Sur le diagramme de flux (DTR5, figure 7), la **chaudière électrique**, annotée « secours PAC », est raccordée comme la PAC à la bouteille de couplage. Quand la PAC est à l'arrêt, c'est elle qui chauffe l'eau du circuit (départ à 60 °C, retour à 45 °C). Cette eau continue de céder sa chaleur aux boues du digesteur par l'échangeur tubulaire. Le DTR3 la range parmi les constituants du méthaniseur, avec une puissance nominale de 208 kW, du même ordre que celle de la PAC.

La PAC est de type **eau-eau** :

- côté source froide, elle prélève de la chaleur à l'eau traitée issue du clarificateur, par l'intermédiaire d'un échangeur et d'une boucle d'eau qui entre dans la PAC à 9 °C et en ressort à 4 °C ;
- côté restitution, elle chauffe l'eau du circuit de chauffage de 45 °C à 50 °C.

Elle n'échange de chaleur avec l'air ni en entrée ni en sortie : elle n'est donc ni air-air, ni air-eau.

### Q7

#### Solution

La chaîne de puissance comporte deux blocs en série : l'échangeur, de rendement $\eta_{\text{éch}} = 95\ \%$, puis le digesteur, de rendement 83 % (étiqueté lui aussi $\eta_{\text{éch}}$ sur la figure 2, noté ici $\eta_{\text{dig}}$). Chaque bloc fournit en sortie le produit de son rendement par sa puissance d'entrée, donc :

$$P_{\text{dig}} = \eta_{\text{dig}} \times \eta_{\text{éch}} \times P_{\text{besoin}}$$

$$\begin{aligned}
P_{\text{besoin}} &= \frac{P_{\text{dig}}}{\eta_{\text{éch}} \times \eta_{\text{dig}}} \\
&= \frac{150}{0{,}95 \times 0{,}83} \\
&= \frac{150}{0{,}7885} \\
&\approx 190{,}2\ \text{kW}
\end{aligned}$$

$$\boxed{P_{\text{besoin}} \approx 190\ \text{kW}}$$

Ce résultat correspond à l'indication « PAC 190 kW » du diagramme de flux (DTR5). L'indication « Digesteur 100 kW » de ce même diagramme n'est pas utilisée : la question impose les données de la figure 2.

### Q8

#### Solution

Le bloc « Pompe à chaleur » du DTR3, qui décrit le modèle CXWF 215 installé, indique une puissance absorbée de 46,7 kW, un COP de 4,43 et :

$$\boxed{P_{\max,\text{restituée}} = 206{,}8\ \text{kW}}$$

Ces valeurs sont cohérentes, puisque $206{,}8 / 46{,}7 \approx 4{,}43$. La PAC doit fournir $P_{\text{besoin}} \approx 190{,}2$ kW à l'entrée de l'échangeur (Q7). Or 206,8 kW est supérieur à 190,2 kW, avec une marge :

$$\begin{aligned}
\Delta P &= P_{\max,\text{restituée}} - P_{\text{besoin}} \\
&= 206{,}8 - \frac{150}{0{,}7885} \\
&\approx 16{,}6\ \text{kW}
\end{aligned}$$

soit environ 8,7 % du besoin. **La PAC couvre à elle seule les besoins de chauffage du digesteur.**

### Q9

#### Solution

L'énergie électrique consommée est le produit de la puissance absorbée par la durée d'utilisation :

$$E_{\text{PAC}} = P_{\text{abs}} \times t$$

$$\begin{aligned}
E_{\text{PAC}} &= 46{,}7\ \text{kW} \times 400\ \text{h} \\
&= \boxed{18\,680\ \text{kW}\cdot\text{h}}
\end{aligned}$$

soit environ 18,7 MW·h, ou $6{,}7 \times 10^{10}$ J.

### Q10

#### Solution

Le DTR3 situe la PAC parmi les équipements de la STEP. On prend donc les 22 702 kW·h indiqués pour les « consommateurs de la STEP » comme la consommation totale de mai, PAC comprise. Les 18 680 kW·h calculés en Q9 sont alors déjà comptés.

Le bilan du mois de mai est la différence entre l'énergie du biogaz produit et l'énergie consommée par la station.

$$\begin{aligned}
B &= E_{\text{prod}} - E_{\text{cons}} \\
&= 55\,484 - 22\,702 \\
&= \boxed{32\,782\ \text{kW}\cdot\text{h}}
\end{aligned}$$

$$\begin{aligned}
\frac{E_{\text{prod}}}{E_{\text{cons}}} &= \frac{55\,484}{22\,702} \\
&\approx 2{,}44
\end{aligned}$$

Si les 22 702 kW·h désignaient uniquement les autres consommateurs, il faudrait ajouter la consommation de la PAC. On obtiendrait alors

$$\begin{aligned}
E_{\text{cons}} &= 22\,702 + 18\,680 \\
&= 41\,382\ \text{kW}\cdot\text{h}, \\
B &= 55\,484 - 41\,382 \\
&= 14\,102\ \text{kW}\cdot\text{h}.
\end{aligned}$$

Dans cette hypothèse, la production représenterait $55\,484 / 41\,382 \approx 1{,}34$ fois la consommation.

**Dans les deux cas, le bilan énergétique de mai est positif. La STEP Porto produit plus d'énergie qu'elle n'en consomme.**

## Bilan

- **Dimensionnement du digesteur** : mai est le mois le plus défavorable (≈ 6 200 m³·jour⁻¹ d'eaux usées), d'où 82 m³·jour⁻¹ de boues ; 19 jours de séjour demandent 1 558 m³ et la production de 2 000 m³·jour⁻¹ de biogaz 1 600 m³ : la cuve de 1 600 m³ convient.
- **Agitateur** : acier S355, Re = 355 MPa, coefficient de sécurité théorique ≈ 2,14, supérieur au coefficient exigé de 2 : choix validé.
- **Chauffage** : chaudière électrique de secours en cas d'arrêt de la PAC ; PAC eau-eau ; besoin ≈ 190 kW couvert par les 206,8 kW restitués par la PAC.
- **Énergie** — En mai, la PAC consomme 18 680 kW·h. L'excédent de la STEP atteint 32 782 kW·h si les 22 702 kW·h annoncés incluent la PAC, et 14 102 kW·h s'ils l'excluent.
- **Conclusion** : la valorisation des boues en biogaz et la récupération de chaleur sur les eaux traitées par une PAC de COP 4,43 servent l'objectif de baisse de l'empreinte carbone ; les solutions étudiées sont validées et la station produit plus d'énergie qu'elle n'en consomme sur le mois de mai.
