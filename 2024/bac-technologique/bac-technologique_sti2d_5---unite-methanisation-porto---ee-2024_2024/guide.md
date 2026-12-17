# Bac technologique STI2D — 5 - Unité méthanisation Porto - EE 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eaebe94d2437f1fb98107ddfb672007210bf08ec#diff-0dfea76c50f73758c3d440986fb90177712ec348e7a4be197515b516d4e43436) |

## Présentation du sujet

**L'épreuve.** Oral de contrôle (second groupe) du baccalauréat STI2D, session 2024, sujet 2024-04-EE : ingénierie, innovation et développement durable (2I2D), enseignement spécifique énergies et environnement (EE), coefficient 16. Le candidat dispose d'une heure de préparation, sans document et avec calculatrice, puis de vingt minutes d'interrogation : dix minutes pour exposer ses conclusions, puis les questions de l'examinateur. Le règlement rappelé en page 1 précise que le questionnaire résout une problématique technologique sans calculs mathématiques importants : on attend surtout des informations bien trouvées dans les documents, des justifications et des conclusions.

**Le support.** La station d'épuration (STEP) Porto traite les eaux usées de St André de Cubzac et de Fronsac, en Gironde, dont l'extension augmente les besoins. En activité depuis 2021, elle comprend deux files de traitement des eaux et une unité de méthanisation. Le volume d'eaux usées est déshydraté pour obtenir des boues, qui sont brassées et chauffées dans un digesteur où elles produisent du biogaz. La problématique demande de valider les solutions qui limitent l'impact environnemental du projet et de montrer que la station produit plus d'énergie qu'elle n'en consomme.

**Le découpage.**

- **Enseignements communs**
  - **Q1 à Q3** — Du débit d'eaux usées au volume de la cuve du digesteur (DTR1, DTR2, DTR3).
  - **Q4 et Q5** — Tenue de la pale de l'agitateur et choix de l'acier (DTR3, DTR4).
- **Enseignement spécifique EE**
  - **Q6** — Secours de la PAC et type de PAC (DTR3, DTR5).
  - **Q7 à Q10** — Puissance de chauffe, couverture par la PAC, énergie consommée et bilan (figure 2, DTR3).

**Notions mobilisées.** Lecture de graphiques, d'un diagramme de définition de blocs SysML et d'un diagramme de flux ; pourcentages ; débit, volume et temps de séjour ; limite d'élasticité et coefficient de sécurité ; pompe à chaleur et coefficient de performance (COP) ; rendement d'une chaîne de puissance ; énergie, puissance et durée ; bilan énergétique.

**Difficulté.** Les calculs sont courts ; la difficulté est de trouver la bonne donnée au bon endroit. Le DTR3, imprimé pivoté et en petits caractères, rassemble presque toutes les valeurs utiles : volume d'entrée maximal, rapport de déshydratation, volume de la cuve et temps de séjour, acier et coefficient de sécurité de l'agitateur, caractéristiques de la PAC et de la chaudière électrique. Le lire en entier dès le début fait gagner du temps sur six questions.

**Questions à ne pas laisser passer.** Q1, Q2, Q4, Q7 et Q9 sont des lectures ou des calculs d'une ligne. Q3, Q5, Q8 et Q10 demandent en plus une comparaison et une conclusion : c'est là que se joue la différence.

**Gestion du temps.** Parcourir d'abord le questionnaire et les documents (5 minutes), traiter les dix questions en une trentaine de minutes, puis garder 20 à 25 minutes pour préparer l'exposé. Les questions s'enchaînent : une erreur de lecture en Q1 fausse Q2 et Q3, une erreur en Q7 fausse Q8. La valeur de contrôle donnée par le sujet (82 m³·jour⁻¹ en Q2) permet de se rattraper. Les lectures graphiques (DTR1, DTR2) sont arrondies à la précision du tracé.

## Partie relative aux enseignements communs

Cette partie suit le trajet de la matière : du débit d'eaux usées (Q1) au débit de boues (Q2), puis au volume de la cuve du digesteur (Q3). Elle vérifie ensuite que la pale de l'agitateur, qui brasse les boues, résiste aux efforts (Q4 et Q5).

**Rappels de cours.**

- **Débit, volume, temps de séjour.** Un débit volumique $Q$ est un volume par unité de temps, ici en m³·jour⁻¹. Une cuve alimentée en continu, dans laquelle la matière reste en moyenne une durée $T$, contient le volume $V = Q \times T$ : des m³·jour⁻¹ multipliés par des jours donnent des m³.
- **Pourcentage.** Prendre 1,32 % d'une grandeur, c'est la multiplier par 0,0132.
- **Limite d'élasticité.** $R_e$ est la contrainte au-delà de laquelle un matériau garde une déformation permanente ; elle s'exprime en MPa, c'est-à-dire en N·mm⁻². La résistance à la traction $R_m$ est la contrainte maximale supportée lors d'un essai de traction, avant rupture. Une pièce se dimensionne pour rester dans le domaine élastique, donc à partir de $R_e$.
- **Coefficient de sécurité.** $C_s = R_e / \sigma_{\max}$ compare la limite d'élasticité à la contrainte maximale réellement subie. La conception est validée si le coefficient obtenu est au moins égal au coefficient exigé, qui couvre les incertitudes sur les charges, le matériau et le modèle de calcul.
- **Diagramme de définition de blocs (SysML).** Chaque bloc est un constituant du système ; son compartiment « valeurs » donne ses caractéristiques. Le losange noir indique une composition (le méthaniseur est composé de la PAC, du digesteur et de la chaudière électrique) ; un nombre au bout d'un lien est une multiplicité (les deux files d'eau).

### Q1

> [!INDICATION]
> Le DTR1 trace trois courbes. Laquelle représente ce que la STEP reçoit réellement ?

> [!INDICATION]
> Le mois le plus défavorable est celui où la station doit traiter le plus grand volume par jour : cherchez le point le plus haut de cette courbe et lisez son ordonnée.

#### Solution

Le mois le plus défavorable est celui où la STEP reçoit le plus grand volume journalier moyen d'eaux usées : c'est le sommet de la courbe « Total » du DTR1 (figure 3), qui cumule les deux communes. Ce sommet est atteint en **mai**, avec environ 3 550 m³·jour⁻¹ venant de St André de Cubzac et 2 650 m³·jour⁻¹ venant de Fronsac :

$$\boxed{Q_{\max} \approx 6\,200\ \text{m}^3\cdot\text{jour}^{-1}}$$

Deux recoupements confirment la lecture. Le bloc « File d'eau » du DTR3 indique un volume d'entrée maximal $V_{\max} = 6\,200\ \text{m}^3\cdot\text{jour}^{-1}$. La question suivante annonce un débit de boues de 82 m³·jour⁻¹, qui correspond bien à 1,32 % de 6 200 m³·jour⁻¹. Il s'agit d'une moyenne journalière sur le mois : certains jours peuvent dépasser cette valeur.

> [!PIEGE]
> Additionner les maximums des deux communes. Celui de St André de Cubzac est atteint en juin (environ 3 800 m³·jour⁻¹), celui de Fronsac en mai : ces apports ne sont pas simultanés. Le sommet de la courbe « Total » donne le débit journalier moyen maximal des deux communes réunies.

> [!METHODE]
> Relever une valeur, c'est citer le document et la courbe, donner la valeur avec son unité, arrondie à la précision du graphique, puis la recouper quand c'est possible avec un autre document.

### Q2

> [!INDICATION]
> Le rapport de réduction est un pourcentage du volume d'eaux usées : appliquez-le au débit relevé en Q1, puis comparez à la valeur annoncée.

#### Solution

Le déshydrateur ne conserve que 1,32 % du volume d'eaux usées (énoncé, et rapport $V_{\text{sortie}}/V_{\text{entrée}}$ du bloc « Déshydrateur » du DTR3). Pour le mois le plus défavorable :

$$Q_{\text{boues}} = 1{,}32\ \% \times Q_{\max}$$

$$\begin{aligned}
Q_{\text{boues}} &= 0{,}0132 \times 6\,200 \\
&= 81{,}84\ \text{m}^3\cdot\text{jour}^{-1}
\end{aligned}$$

**Le débit de boues entrant dans le méthaniseur vaut 81,84 m³·jour⁻¹, soit environ 82 m³·jour⁻¹ : la valeur annoncée est vérifiée.** L'écart de 0,16 m³·jour⁻¹ vient de l'arrondi.

> [!PIEGE]
> Multiplier par 1,32 au lieu de 0,0132. Un ordre de grandeur détecte l'erreur : 1 % de 6 200 vaut 62, le résultat doit donc être un peu supérieur à 62 m³·jour⁻¹.

> [!METHODE]
> Pour une question « Vérifier que… », mener le calcul jusqu'au bout, comparer au résultat annoncé et conclure par une phrase. Un écart dû à l'arrondi se signale simplement.

### Q3

> [!INDICATION]
> Deux exigences portent sur la même cuve : un temps de séjour des boues de 19 jours et une production de biogaz de 2 000 m³·jour⁻¹. Traitez-les l'une après l'autre.

> [!INDICATION]
> Temps de séjour : quel volume occupe le débit de boues accumulé pendant 19 jours ? Biogaz : lisez le DTR2 à l'envers, en partant de l'axe vertical.

> [!INDICATION]
> La cuve doit satisfaire les deux exigences à la fois : laquelle impose le plus grand volume ? Comparez ensuite avec la cuve décrite dans le DTR3.

#### Solution

**Critère du temps de séjour.** Pour que les boues restent 19 jours dans la cuve, celle-ci doit contenir 19 jours de débit de boues :

$$V = Q_{\text{boues}} \times T_{\text{séjour}}$$

$$\begin{aligned}
V &= 82 \times 19 \\
&= 1\,558\ \text{m}^3
\end{aligned}$$

**Critère de production de biogaz.** Le DTR2 (figure 4) donne le volume moyen de biogaz produit en fonction du volume du digesteur. En partant de 2 000 m³·jour⁻¹ sur l'axe vertical, on rencontre la courbe à son point anguleux, à l'abscisse **1 600 m³**. La courbe étant croissante, un digesteur de 1 558 m³ produirait un peu moins de 2 000 m³·jour⁻¹.

**Conclusion.** La cuve doit satisfaire les deux critères : on retient le plus grand volume.

$$\boxed{V_{\text{cuve}} = 1\,600\ \text{m}^3}$$

Le DTR3 indique une cuve de 1 600 m³ et un temps de séjour de 19 jours. Si les 1 600 m³ sont entièrement utilisables et le débit constant, on peut estimer le temps de séjour moyen théorique par le calcul suivant.

$$\begin{aligned}
T_{\text{séjour}} &= \frac{V_{\text{cuve}}}{Q_{\text{boues}}} \\
&= \frac{1\,600}{82} \\
&\approx 19{,}5\ \text{jours}
\end{aligned}$$

**Une cuve de 1 600 m³ stocke les boues pendant au moins 19 jours et assure la production de 2 000 m³·jour⁻¹ de biogaz.**

> [!METHODE]
> Dimensionner selon plusieurs critères : calculer la grandeur exigée par chacun (volume, puissance, section…), puis retenir le plus contraignant, ici le plus grand volume.

> [!PIEGE]
> Confondre les deux axes du DTR2 : l'abscisse est le volume du digesteur (en m³), l'ordonnée le volume de biogaz produit chaque jour (en m³·jour⁻¹). Chercher 2 000 sur l'axe horizontal conduirait à une tout autre valeur.

### Q4

> [!INDICATION]
> Trouvez d'abord dans le DTR3 la nuance d'acier de l'hélice (bloc « Agitateur »), puis la ligne correspondante dans le tableau du DTR4.

#### Solution

Le bloc « Agitateur » du DTR3 indique une hélice bipale en acier **S355** galvanisé. Dans le tableau du DTR4 (figure 6), la ligne « Acier S355 » donne :

$$\boxed{R_e = 355\ \text{MPa}}$$

La valeur de 480 MPa de la même ligne est la résistance à la traction, contrainte maximale supportée avant rupture : ce n'est pas la grandeur demandée.

> [!METHODE]
> Dans la désignation européenne des aciers de construction, la lettre S est suivie de la limite d'élasticité minimale en MPa : S235, S275 et S355 se lisent sans tableau, ce qui permet de contrôler la lecture.

> [!PIEGE]
> Prendre la colonne voisine du tableau, celle de la résistance à la traction, ou l'allongement en pourcentage.

### Q5

> [!INDICATION]
> La formule est donnée dans l'énoncé : placez-y la limite d'élasticité trouvée en Q4 et la contrainte maximale issue de la simulation.

> [!INDICATION]
> Le coefficient de sécurité « connu » est une exigence du concepteur : il figure dans le même bloc du DTR3 que la nuance d'acier.

> [!INDICATION]
> Pour valider le choix, comparez, puis concluez. Tester aussi les deux autres aciers du DTR4 renforce l'argument.

#### Solution

$$\begin{aligned}
C_{s,\text{théo}} &= \frac{R_e}{\sigma_{\max}} \\
&= \frac{355}{166} \\
&\approx \boxed{2{,}14}
\end{aligned}$$

Le bloc « Agitateur » du DTR3 impose un coefficient de sécurité $C_s = 2$. Le coefficient théorique de 2,14 lui est supérieur. On peut le dire autrement : la contrainte admissible, c'est-à-dire la plus grande contrainte acceptée avec ce coefficient, vaut

$$\begin{aligned}
\sigma_{\text{adm}} &= \frac{R_e}{C_s} \\
&= \frac{355}{2} \\
&= 177{,}5\ \text{MPa}
\end{aligned}$$

et la contrainte maximale simulée, 166 MPa, reste en dessous.

On compare les coefficients théoriques des trois aciers du DTR4 au seuil de 2.

- **S235** ($R_e = 235\ \text{MPa}$) — $235/166 \approx 1{,}42$, insuffisant.
- **S275** ($R_e = 275\ \text{MPa}$) — $275/166 \approx 1{,}66$, insuffisant.
- **S355** ($R_e = 355\ \text{MPa}$) — $355/166 \approx 2{,}14$, suffisant.

**Le coefficient de sécurité théorique (≈ 2,14) dépasse le coefficient exigé (2) : la pale reste dans le domaine élastique avec la marge requise. Le choix de l'acier S355, seul des trois aciers du DTR4 à convenir, est validé.**

> [!METHODE]
> Deux vérifications équivalentes : comparer le coefficient théorique au coefficient exigé, ou comparer la contrainte maximale à la contrainte admissible $R_e / C_s$.

> [!PIEGE]
> Inverser le rapport : $\sigma_{\max} / R_e \approx 0{,}47$ n'est pas un coefficient de sécurité. Un coefficient de sécurité supérieur à 1 signifie que la contrainte maximale reste inférieure à la limite d'élasticité.

## Partie relative à l'enseignement spécifique

Cette partie traite de l'énergie : comment le digesteur reste chauffé (Q6), quelle puissance thermique il faut produire (Q7), si la PAC suffit (Q8), ce qu'elle consomme (Q9) et si la station produit plus qu'elle ne consomme (Q10).

**Rappels de cours.**

- **Pourquoi chauffer le digesteur.** Le biogaz, composé surtout de méthane et de dioxyde de carbone, résulte de la dégradation des boues par des micro-organismes en l'absence d'oxygène. La chauffe maintient une température favorable à leur activité, en général autour de 35 à 40 °C en digestion mésophile.
- **Pompe à chaleur.** Elle prélève de la chaleur à une source froide et la restitue, à plus haute température, au fluide à chauffer, en consommant de l'énergie électrique pour faire tourner son compresseur. En négligeant les pertes, la puissance restituée est la somme de la puissance prélevée et de la puissance électrique absorbée.
- **Coefficient de performance.** $\text{COP} = P_{\text{restituée}} / P_{\text{absorbée}}$ ; il est supérieur à 1, alors qu'une chaudière électrique (effet Joule) restitue au mieux l'énergie électrique qu'elle reçoit.
- **Types de PAC.** Le premier mot désigne la source froide, le second le fluide chauffé. Une PAC air-eau prend la chaleur de l'air extérieur et chauffe de l'eau ; une PAC eau-eau prend la chaleur d'une eau (nappe, rivière, effluent) et chauffe de l'eau ; une PAC air-air chauffe directement l'air d'un local.
- **Bouteille de couplage.** Ce réservoir, dit aussi de découplage hydraulique, relie les circuits de production de chaleur (PAC, chaudière) aux circuits d'utilisation, chacun gardant son propre débit. Elle ne produit pas de chaleur.
- **Rendement.** Pour un bloc, $\eta = P_{\text{sortie}} / P_{\text{entrée}}$. Pour des blocs en série, le rendement global est le produit des rendements. On remonte de la sortie vers l'entrée en divisant par chaque rendement.
- **Énergie.** $E = P \times t$ : des kW multipliés par des heures donnent des kW·h, et 1 kW·h vaut 3,6 × 10⁶ J.
- **Bilan énergétique.** Différence entre l'énergie produite et l'énergie consommée sur une même période ; il est positif quand la production l'emporte.

### Q6

> [!INDICATION]
> Sur le DTR5, cherchez un second producteur de chaleur raccordé au même circuit d'eau chaude que la PAC : son annotation est explicite.

> [!INDICATION]
> Pour le type de PAC, regardez les deux boucles qui la relient au reste de l'installation : d'où vient la chaleur qu'elle prélève, et quel fluide chauffe-t-elle ?

#### Solution

**Élément de secours.** Sur le diagramme de flux (DTR5, figure 7), la **chaudière électrique**, annotée « secours PAC », est raccordée comme la PAC à la bouteille de couplage. Quand la PAC s'arrête (panne, maintenance), elle chauffe à sa place l'eau du circuit, avec un départ à 60 °C et un retour à 45 °C. Cette eau chaude continue d'alimenter l'échangeur tubulaire, qui cède sa chaleur aux boues du digesteur : la chauffe n'est pas interrompue. Le DTR3 range cette chaudière parmi les constituants du méthaniseur, avec une puissance nominale de 208 kW, du même ordre que celle de la PAC.

**Type de PAC : eau-eau.**

- Côté source froide, la PAC prélève de la chaleur à l'eau traitée issue du clarificateur, par l'intermédiaire d'un échangeur et d'une boucle d'eau qui entre dans la PAC à 9 °C et en ressort à 4 °C : cette eau se refroidit, elle cède de la chaleur.
- Côté restitution, la PAC chauffe l'eau du circuit de chauffage de 45 °C à 50 °C.

La PAC n'échange de chaleur avec l'air ni en entrée ni en sortie : elle n'est ni air-air, ni air-eau. Elle valorise une chaleur disponible sur le site, celle des eaux traitées.

> [!PIEGE]
> Répondre « la bouteille de couplage » : elle répartit l'eau chaude entre les circuits mais ne produit aucune chaleur. Autre confusion possible : répondre « air-eau » par habitude, ce type étant courant dans l'habitat ; ici, aucune boucle de la PAC ne passe par l'air.

> [!METHODE]
> Dans un diagramme de flux, suivre chaque fluide de sa source à son utilisation et relever les températures aller et retour : une eau qui se refroidit (9 °C vers 4 °C) cède de la chaleur, une eau qui se réchauffe (45 °C vers 50 °C) en reçoit.

### Q7

> [!INDICATION]
> Sur la figure 2, on connaît la puissance de sortie de la chaîne et l'on cherche sa puissance d'entrée.

> [!INDICATION]
> Chaque bloc perd une partie de la puissance qu'il reçoit : la puissance d'entrée est donc plus grande que la puissance de sortie. Remontez la chaîne bloc par bloc avec la définition du rendement.

#### Solution

La chaîne comporte deux blocs en série : l'échangeur, de rendement $\eta_{\text{éch}} = 95\ \%$, puis le digesteur, de rendement 83 %. Sur la figure 2, ce second rendement porte lui aussi l'étiquette $\eta_{\text{éch}}$ (coquille) ; on le note ici $\eta_{\text{dig}}$.

On remonte la chaîne depuis la sortie. Pour le digesteur :

$$P_{\text{dig}} = \eta_{\text{dig}} \times P_{\text{éch}}$$

$$\begin{aligned}
P_{\text{éch}} &= \frac{P_{\text{dig}}}{\eta_{\text{dig}}} \\
&= \frac{150}{0{,}83} \\
&\approx 180{,}7\ \text{kW}
\end{aligned}$$

Pour l'échangeur :

$$P_{\text{éch}} = \eta_{\text{éch}} \times P_{\text{besoin}}$$

$$\begin{aligned}
P_{\text{besoin}} &= \frac{P_{\text{éch}}}{\eta_{\text{éch}}} \\
&= \frac{150/0{,}83}{0{,}95} \\
&\approx 190{,}2\ \text{kW}
\end{aligned}$$

$$\boxed{P_{\text{besoin}} \approx 190\ \text{kW}}$$

On obtient le même résultat d'un seul calcul avec le rendement global :

$$\begin{aligned}
\eta_{\text{global}} &= 0{,}95 \times 0{,}83 \\
&= 0{,}7885
\end{aligned}$$

et $150 / 0{,}7885 \approx 190{,}2$ kW. Les pertes de la chaîne atteignent donc environ 40 kW. Ce besoin correspond à l'indication « PAC 190 kW » du diagramme de flux (DTR5). L'indication « Digesteur 100 kW » de ce même diagramme n'est pas utilisée : la question impose les données de la figure 2.

> [!PIEGE]
> Multiplier par les rendements : $150 \times 0{,}95 \times 0{,}83 \approx 118$ kW serait inférieur à la puissance de sortie, ce qui est impossible pour une puissance d'entrée. Autre piège : reprendre l'indication « Digesteur 100 kW » du DTR5 alors que la question impose la figure 2.

> [!METHODE]
> Contrôler un résultat par un autre document : les 190 kW trouvés sont la puissance de la PAC portée sur le diagramme de flux.

### Q8

> [!INDICATION]
> La référence de la PAC est décrite dans le bloc « Pompe à chaleur » du DTR3 : sur les trois valeurs, une seule est la puissance thermique restituée.

> [!INDICATION]
> Justifier, c'est comparer cette puissance au besoin calculé en Q7, puis conclure par une phrase.

#### Solution

Le bloc « Pompe à chaleur » du DTR3, qui décrit le modèle CXWF 215 installé, indique une puissance absorbée de 46,7 kW, un COP de 4,43 et :

$$\boxed{P_{\max,\text{restituée}} = 206{,}8\ \text{kW}}$$

Ces trois valeurs sont cohérentes :

$$\begin{aligned}
\text{COP} &= \frac{P_{\max,\text{restituée}}}{P_{\text{absorbée}}} \\
&= \frac{206{,}8}{46{,}7} \\
&\approx 4{,}43
\end{aligned}$$

La PAC doit fournir $P_{\text{besoin}} \approx 190{,}2$ kW à l'entrée de l'échangeur (Q7). Comme 206,8 kW est supérieur à 190,2 kW, elle couvre ce besoin avec une marge :

$$\begin{aligned}
\Delta P &= P_{\max,\text{restituée}} - P_{\text{besoin}} \\
&= 206{,}8 - \frac{150}{0{,}7885} \\
&\approx 16{,}6\ \text{kW}
\end{aligned}$$

soit environ 8,7 % du besoin. La puissance nécessaire représente environ 92 % de la puissance maximale de la PAC.

**La PAC couvre à elle seule les besoins de chauffage du digesteur.**

À pleine puissance, en négligeant les pertes, la puissance thermique prélevée à l'eau traitée vaut 206,8 − 46,7 ≈ 160 kW. Plus des trois quarts de la chaleur fournie sont récupérés sur le site, le reste venant de l'électricité absorbée.

> [!PIEGE]
> Comparer la puissance absorbée (46,7 kW, électrique) au besoin thermique : c'est la puissance restituée, thermique, qui doit couvrir le besoin.

> [!METHODE]
> Le COP sert de contrôle de lecture : le rapport des deux puissances relevées doit redonner la valeur annoncée.

### Q9

> [!INDICATION]
> L'énergie électrique consommée dépend de la puissance électrique absorbée, et non de la puissance restituée, ainsi que de la durée d'utilisation. Des kW multipliés par des heures donnent des kW·h.

#### Solution

$$E_{\text{PAC}} = P_{\text{abs}} \times t$$

$$\begin{aligned}
E_{\text{PAC}} &= 46{,}7\ \text{kW} \times 400\ \text{h} \\
&= \boxed{18\,680\ \text{kW}\cdot\text{h}}
\end{aligned}$$

soit environ 18,7 MW·h, ou $6{,}7 \times 10^{10}$ J. Les 400 heures représentent un peu plus de la moitié des 744 heures du mois de mai. Le calcul suppose que la PAC absorbe sa puissance de 46,7 kW pendant toute cette durée. Si elle fonctionne parfois à charge réduite, elle consomme en général moins.

> [!PIEGE]
> Multiplier par la puissance restituée (206,8 kW) : on obtiendrait la chaleur fournie par la PAC, pas l'énergie électrique qu'elle consomme.

### Q10

> [!INDICATION]
> Repérez la PAC dans le DTR3. À quelle condition faudrait-il ajouter sa consommation aux 22 702 kW·h indiqués pour les « consommateurs de la STEP » ?

> [!INDICATION]
> Un bilan est positif si la production dépasse la consommation sur la même période : calculez la différence, et éventuellement le rapport des deux.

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

Le choix d'une PAC y contribue directement. Pour fournir la même chaleur que la PAC pendant 400 h à pleine puissance (206,8 kW × 400 h ≈ 82 700 kW·h), une chaudière électrique, dont le rendement est voisin de 1, consommerait environ 82 700 kW·h. À elle seule, elle consommerait donc plus que les 55 484 kW·h produits en mai. À production inchangée, le bilan deviendrait négatif.

> [!METHODE]
> Pour conclure sur une problématique, reprendre ses termes (« la station produit plus d'énergie qu'elle n'en consomme »), donner l'excédent chiffré et préciser la période sur laquelle il est établi.

> [!PIEGE]
> Généraliser à l'année : le bilan porte sur le seul mois de mai, qui est aussi le mois des plus forts débits (DTR1). Il faudrait le refaire mois par mois pour conclure sur toute l'année.

## Bilan

**Résultats.** Q1 : 6 200 m³·jour⁻¹ en mai. Q2 : 81,84 ≈ 82 m³·jour⁻¹. Q3 : 1 558 m³ pour 19 jours de séjour, 1 600 m³ pour 2 000 m³·jour⁻¹ de biogaz, d'où une cuve de 1 600 m³. Q4 : Re = 355 MPa. Q5 : coefficient théorique ≈ 2,14, supérieur à 2, acier S355 validé. Q6 : chaudière électrique de secours, PAC eau-eau. Q7 : 190 kW. Q8 : 206,8 kW, supérieur au besoin de 190 kW. Q9 : 18 680 kW·h. En Q10, l'excédent atteint 32 782 kW·h si la PAC est comprise dans les 22 702 kW·h annoncés, et 14 102 kW·h si elle en est exclue.

**Méthodes à retenir.**

- Relever une valeur : document, courbe, point lu, unité, précision ; recouper avec un autre document.
- Relier débit, volume et temps de séjour : $V = Q \times T$.
- Dimensionner selon plusieurs critères et retenir le plus contraignant.
- Vérifier une pièce avec $C_s = R_e / \sigma_{\max}$, comparé au coefficient exigé, en prenant la limite d'élasticité et non la résistance à la traction.
- Remonter une chaîne de puissance en divisant par les rendements.
- Calculer le COP de chauffage d'une PAC en divisant la puissance thermique restituée par la puissance électrique absorbée.
- Calculer une énergie par $E = P \times t$ et établir un bilan sur une période donnée.

**Prérequis à revoir.** Lecture des diagrammes SysML de définition de blocs et des diagrammes de flux ; unités (MPa, kW, kW·h, m³·jour⁻¹) ; principe de la pompe à chaleur ; méthanisation et biogaz comme source d'énergie renouvelable.

**Sujets voisins.** Le temps de séjour se retrouve dans toute étude de bassin, de réservoir ou de station d'épuration ; le coefficient de sécurité dans toute vérification de pièce ; la chaîne de puissance et le choix d'un générateur (chaudière, PAC) dans les études de bâtiments ; le bilan énergétique dans les études de sites dits à énergie positive.

**Préparer l'exposé de dix minutes.** Une trame possible :

1. Contexte et problématique (environ 1 min).
2. Dimensionnement du digesteur : 6 200 m³·jour⁻¹, puis 82 m³·jour⁻¹, puis 1 600 m³ (environ 2 min).
3. Agitateur : coefficient théorique de 2,14 pour un coefficient exigé de 2 (environ 1 min).
4. Chauffage : PAC eau-eau avec secours électrique, besoin de 190 kW couvert par 206,8 kW (2 à 3 min).
5. Bilan de mai — Montrer que le bilan reste positif, que les 22 702 kW·h incluent ou non la PAC (1 à 2 min).
6. Conclusion et limites : bilan établi sur un seul mois ; la PAC est déterminante pour le bilan positif (environ 1 min).

**Questions possibles de l'examinateur.**

- Pourquoi galvaniser l'acier de l'agitateur ? La couche de zinc protège l'acier de la corrosion dans un milieu humide comme les boues.
- Pourquoi ne pas chauffer en permanence avec la chaudière électrique ? Pour la même chaleur, elle consommerait environ 4,4 fois plus d'électricité que la PAC, et le bilan de mai deviendrait négatif.
- Le bilan serait-il positif un autre mois ? Il faudrait comparer, sur ce mois, l'énergie du biogaz produit à la consommation de tous les équipements de la STEP, PAC comprise.
