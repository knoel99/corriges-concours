# Bac technologique STI2D — Polynésie 2023 · École (EE) · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ffba439cb248087acff6f84d91319aa964c55070#diff-812ecbd1e2376250a2f36dbfeeea1ece9c39f5a6a70866df109a8947ed7e8409) |

## Présentation du sujet

L’épreuve d’Ingénierie, innovation et développement durable, spécialité Énergies et environnement, dure 4 h. Elle étudie la rénovation de l’école maternelle Charles de Gaulle à Mons-en-Barœul. La partie commune, sur 12 points, porte sur l’isolation et l’éclairage. La partie spécifique, sur 8 points, traite du dimensionnement et du pilotage d’un chauffe-eau solaire avec appoint électrique.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

### Q1.1

#### Solution

- **Environnement.** L’isolation des parois réduit les besoins de chauffage et donc les ressources nécessaires à la production de chaleur.
- **Société.** Le projet rend le réfectoire accessible depuis l’école aux personnes à mobilité réduite.
- **Économie.** Les travaux visent une baisse de 30 à 50 % de la facture énergétique de l’école, ce qui réduit les charges de fonctionnement.

### Q1.2

#### Solution

L’école est un bâtiment existant construit après 1948. Sa surface de plancher, 1 500 m², dépasse 1 000 m², et le coût des travaux dépasse 25 % de sa valeur selon le DT1. Cette branche de l’organigramme DT2 conduit à la **RT globale pour les bâtiments existants**, associée dans le dossier à l’arrêté du 13 juin 2008.

### Q1.3

#### Solution

Le DT3 distingue trois exigences de performance. La conception du bâti doit limiter le besoin bioclimatique $B_{\mathrm{bio}}$ de chauffage, de rafraîchissement et d’éclairage. Le moteur du DT4 vérifie l’isolation du bâti en comparant le coefficient de déperdition $U_{\text{bât}}$ à sa limite. La consommation d’énergie primaire du projet doit diminuer d’au moins 30 % par rapport à l’état initial et rester inférieure à la référence calculée. La température opérative en période occupée lors d’un jour chaud, $T_{\mathrm{ic}}$, doit rester sous sa référence. Les garde-fous imposent en outre des performances minimales aux composants.

| Critère vérifié dans le DT4 | Scénario 1 | Scénario 2 |
| --- | --- | --- |
| Baisse de la consommation d’énergie primaire par rapport à l’état initial | 32,58 % | 60,81 % |
| Consommation du projet par rapport à sa référence, en kWh d’énergie primaire par m² et par an | 171,04 > 144,26 | 99,43 < 133,47 |
| Isolation globale, garde-fous et confort d’été | Satisfaits | Satisfaits |

**On retient le scénario 2.** Il ajoute la VMC double flux et le remplacement de l’éclairage aux travaux d’isolation et de menuiserie. Il satisfait toutes les conditions, tandis que le scénario 1 dépasse la consommation de référence.

### Q1.4

#### Solution

Pour une couche homogène d’épaisseur $e$ et de conductivité thermique $\lambda$, la résistance thermique surfacique vaut

$$R=\frac{e}{\lambda}$$

| Composant du DR1 | Calcul | Résistance en m²·K·W⁻¹ |
| --- | --- | --- |
| Béton plein armé | $0{,}20/2{,}3$ | **0,087** |
| Polystyrène expansé | $0{,}05/0{,}05$ | **1,00** |
| Panneau sandwich en mousse rigide | $0{,}14/0{,}022$ | **6,36** |

Le DR1 exclut de cette somme la lame d’air faiblement ventilée et la vêture en brique en raison de la non-étanchéité de l’ensemble.

### Q1.5

#### Solution

Les couches traversées en série et les résistances superficielles s’ajoutent. Le DR1 donne 0,13 m²·K·W⁻¹ pour $R_i$ et 0,04 m²·K·W⁻¹ pour $R_e$.

$$R_{\mathrm{therm}}=R_i+R_{\text{béton}}+R_{\text{polystyrène}}+R_{\mathrm{panneau}}+R_e$$

$$\boxed{R_{\mathrm{therm}}\simeq7{,}62\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

Cette valeur dépasse les 2,3 m²·K·W⁻¹ demandés par le DT5 pour le mur rénové. **La paroi satisfait le seuil vérifié.**

### Q1.6

#### Solution

Sur le DR2, **B** va dans le cadre supérieur gauche, qui réunit la commande et le chauffage. **C** va dans le cadre supérieur droit, qui contient la capacité thermique de la salle et le capteur de température intérieure. **A** va dans le cadre inférieur, qui relie la température extérieure à la paroi et aux déperditions.

| Paramètre ou variable du DR2 | Type |
| --- | --- |
| Conductivité thermique de la paroi | Interne |
| Épaisseur de la paroi | Interne |
| Variations de la température extérieure | Externe |
| Variations de la température intérieure | Interne |

### Q1.7

#### Solution

Dans le DT6, la température intérieure reste entre 18 et 20 °C dans les deux simulations. Après l’isolation, la salle se refroidit plus lentement et les mises en marche s’espacent. Sur 12 h, on compte 23 impulsions avant rénovation et 5 après. À raison de 305 s par impulsion, les durées sont respectivement de 7 015 s et de 1 525 s.

$$R_t=\frac{23\times305}{5\times305}$$

$$\boxed{R_t=4{,}60}$$

Dans la colonne chauffage du scénario 2 du DT4, les consommations initiale et projetée sont de 188,176 et 53,841 kWh d’énergie primaire par m² et par an.

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\simeq3{,}50}$$

Le modèle de la salle prévoit une réduction du temps de chauffe d’environ 78 %, contre une réduction de 71 % de l’énergie primaire annuelle de chauffage dans le DT4. À puissance de chauffe constante, l’énergie délivrée dans la salle est proportionnelle à la durée de marche selon la relation $E=Pt$. Le DR2 retient les pertes par la paroi, la capacité thermique de l’air et un profil extérieur de 12 h. La ventilation, les infiltrations, les apports des occupants et du soleil, ainsi que l’inertie propre du mobilier et des parois, y sont absents. Le DT4 étudie le bâtiment entier sur l’année et un ensemble de travaux comprenant les menuiseries, la toiture et la VMC double flux.

### Q1.8

#### Solution

Le **panneau sandwich à âme en mousse rigide et parements en aluminium** pèse 4,48 kg·m⁻². Il respecte la limite de 10 kg·m⁻² du DT1. Le panneau laine de roche et parements acier, à 19,5 kg·m⁻², dépasse cette limite.

Pour 1 m² de paroi étudié sur 50 ans, le DT7 donne 6,99 kg éq. CO₂ pour le panneau en mousse rigide contre 47,7 kg éq. CO₂ pour le panneau en laine de roche. Sa conductivité inférieure, 0,022 contre 0,043 W·m⁻¹·K⁻¹, donne une résistance supérieure à épaisseur égale. Les 14 cm de mousse apportent à eux seuls 6,36 m²·K·W⁻¹ et permettent à la paroi rénovée de dépasser le seuil réglementaire.

### Q1.9

#### Solution

La résistance de la paroi passe d’environ 1,26 à 7,62 m²·K·W⁻¹. À écart de température et surface identiques, le flux transmis varie en proportion inverse de cette résistance.

$$\frac{P_{\text{paroi, après}}}{P_{\text{paroi, avant}}}=\frac{R_{\mathrm{avant}}}{R_{\text{après}}}$$

Le flux est ramené à environ 16,5 % de sa valeur initiale, ce qui réduit les besoins de chauffage et ralentit le refroidissement de la classe. **L’ITE avec le panneau en mousse rigide est adaptée.** Le panneau respecte le critère de masse et affiche le plus faible impact climatique des deux produits comparés. La baisse attendue des dépenses de chauffage favorise l’investissement. Son temps de retour dépend du coût des travaux et des économies réellement obtenues.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie DEL est-il nécessaire ?

### Q1.10

#### Solution

Dans le DT8, la DEL coûte plus cher à l’achat. Son coût cumulé sur dix ans est toutefois d’environ **20 €**, contre environ 25 € pour la fluocompacte et 78 € pour l’halogène. Sur cette période, le graphique indique plusieurs rachats de lampes halogènes, un rachat de fluocompacte et aucun rachat de DEL. **La DEL présente le coût global le plus faible sur dix ans et la plus longue durée de service dans cette comparaison.**

### Q1.11

#### Solution

Le DT9 indique un flux lumineux initial de **2 200 lm** et un angle d’ouverture du faisceau de lumière de **120°**.

$$E=\frac{\Phi\cos(\alpha/2)}{d^2}$$

$$E=\frac{2200\cos(60^\circ)}{2{,}8^2}\ \mathrm{lx}$$

$$\boxed{E\simeq140{,}3\ \mathrm{lx}}$$

### Q1.12

#### Solution

La relation entre le flux, l’éclairement et la surface donne

$$S=\frac{\Phi}{E}$$

$$\boxed{S\simeq15{,}68\ \mathrm{m^2}}$$

### Q1.13

#### Solution

Le DT1 exige **300 lx** sur les plans d’activité. Un luminaire apporte environ 140 lx selon le modèle de l’énoncé. Il faut donc combiner les apports de plusieurs appareils.

$$f=\frac{E_{\text{exigé}}}{E_{\mathrm{luminaire}}}$$

$$\boxed{f\simeq2{,}14}$$

Dans le DT10, 19 luminaires donnent moins de 300 lx au centre. Avec 29 luminaires, le seuil est atteint localement, avec des zones à 240 lx entre les taches à 300 lx. **L’implantation 3, avec 41 luminaires, est la moins nombreuse qui couvre la zone centrale d’activité au-dessus de 300 lx.** L’isolux à 350 lx y délimite une zone centrale continue. L’implantation à 54 luminaires accroît l’éclairement au prix d’un équipement plus important.

### Q1.14

#### Solution

Dans le modèle théorique, le facteur d’insuffisance multiplie le nombre d’appareils nécessaire pour couvrir la surface de la salle avec la surface unitaire $S$.

$$N_{\mathrm{th}}=\frac{f S_{\mathrm{salle}}}{S}$$

$$N_{\mathrm{th}}\simeq29{,}48$$

Avec $f$ fixé à 2,15 et une salle de 215 m², on arrondit à l’entier supérieur. Il faut **30 luminaires au minimum dans ce modèle**.

### Q1.15

#### Solution

L’efficacité lumineuse initiale du luminaire à DEL est de **107 lm·W⁻¹** selon le DT9, contre 80 lm·W⁻¹ pour les tubes fluorescents.

$$g=\frac{107-80}{80}$$

$$\boxed{g=33{,}75\,\%}$$

### Q1.16

#### Solution

Chaque luminaire absorbe 20,5 W d’après le DT9. La puissance pour 30 luminaires est de 0,615 kW et la durée annuelle d’ouverture est de 1 800 h, obtenue en multipliant 5 jours par semaine par 10 h par jour et par 36 semaines.

$$E_{\mathrm{sans\ gestion}}=P_{\mathrm{totale}}t$$

$$E_{\mathrm{sans\ gestion}}=1\,107\ \mathrm{kWh}$$

Avec une économie de 60 %, il reste 40 % de cette énergie à consommer.

$$E_{\mathrm{avec\ gestion}}=0{,}40E_{\mathrm{sans\ gestion}}$$

$$\boxed{E_{\mathrm{avec\ gestion}}=442{,}8\ \mathrm{kWh}}$$

Le gain de 664,2 kWh par an est valorisé à 0,20 € par kWh.

$$\boxed{\text{Économie annuelle}=132{,}84\ \text{euros}}$$

### Q1.17

#### Solution

Le DT1 demande 300 lx sur les plans d’activité et une gestion intelligente de l’éclairage. **Les DEL du DT9, avec l’implantation 3 dans la zone centrale, répondent au critère d’éclairement.** Leur interface DALI et la fonction de gradation permettent d’adapter l’éclairage aux apports de lumière naturelle, dont ceux des trois puits de lumière, aux périodes d’ouverture et à la présence. Cette gestion répond à la seconde exigence et les 60 % d’économie estimés concernent le poste éclairage. Le calcul avec 30 appareils donne le gain du cas demandé en Q1.16. La conformité de l’implantation se vérifie sur les courbes d’éclairement.

## Partie spécifique — Des calories pour la restauration

## Partie A — Comment produire de l’eau chaude à partir de l’énergie solaire ?

### QA.1

#### Solution

La ligne « Cantine — Cuisine de réchauffage » du DTS1 donne **3 L d’eau à 60 °C par repas**. À raison de 120 repas par jour, le besoin est de **360 L par jour**.

La ligne 350 à 400 L par jour du tableau DTS2 prescrit un **ballon de 500 L**. Elle propose trois capteurs plats Vitosol 100, tous SV1 ou tous SH1. En capteurs à tubes Vitosol 200 ou Vitosol 300, elle propose deux capteurs, un de 2 m² et un de 3 m². On suit ici le tableau de dimensionnement. La règle indicative de 1,5 à 2 fois les besoins donnerait 540 à 720 L.

### QA.2

#### Solution

Le volume journalier vaut 0,360 m³, soit 360 kg d’eau, et l’élévation de température est de 50 K.

$$Q_{\mathrm{jour}}=\rho V C\Delta T$$

$$Q_{\mathrm{jour}}=75\,330\ \mathrm{kJ}$$

$$Q_{\mathrm{jour}}=20{,}925\ \mathrm{kWh}$$

Le réfectoire fonctionne 175 jours dans l’année.

$$Q_{\mathrm{an}}=175Q_{\mathrm{jour}}$$

$$\boxed{Q_{\mathrm{an}}\simeq3\,662\ \mathrm{kWh}}$$

### QA.3

#### Solution

**On retient le Vitosol 200.** Dans le DTS4, sa courbe reste au-dessus de celles des Vitosol 300 et 100 sur toute la plage représentée. À écart de température identique, il convertit en chaleur utile la plus grande fraction du rayonnement reçu.

### QA.4

#### Solution

Pour le Vitosol 200, le rendement optique est de 0,838, le coefficient de perte linéaire vaut 1,18 W·m⁻²·K⁻¹ et le coefficient quadratique 0,0066 W·m⁻²·K⁻².

$$\eta=\eta_0-k_1\frac{\Delta T}{E_0}-k_2\frac{(\Delta T)^2}{E_0}$$

$$\eta(10\ \mathrm{K})=0{,}838-\frac{1{,}18\times10}{1000}-\frac{0{,}0066\times10^2}{1000}$$

Sur le DRS1, reporter **0,82554**, soit environ 82,55 %.

### QA.5

#### Solution

En négligeant $k_2$, le rendement optique et le coefficient de perte linéaire du capteur choisi donnent les champs du DRS2.

$$\boxed{B=0{,}838}$$

$$\boxed{K=1{,}18\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}}$$

- **En bleu, paramètres externes.** Lille, masque absent dans le calcul, albédo du sol 0,5, demande d’ECS de 360 L par jour à 60 °C.
- **En vert, paramètres internes à l’installation modélisée.** Inclinaison de 25° et orientation sud du champ de capteurs, surface de 5,28 m² saisie dans CALSOL, coefficients $B$ et $K$.

### QA.6

#### Solution

Le DTS6 prévoit **3 158 kWh d’apport solaire pour 7 624 kWh de besoins** sur l’année.

$$\tau_{\mathrm{solaire}}=\frac{3158}{7624}$$

$$\boxed{\tau_{\mathrm{solaire}}\simeq41{,}4\,\%}$$

L’appoint doit fournir le solde, soit **4 466 kWh** dans ce bilan. La couverture va de 8,9 % en décembre à 76,8 % en juin. Le modèle estime à 316 € par an le coût évité en énergie d’appoint et à 8,4 ans le retour brut, ou 10,8 ans en actualisant. Pour l’électricité de référence France, le gain est estimé à 281 kg de CO₂ par an. Le résultat dépend de l’énergie d’appoint remplacée.

CALSOL utilise les conditions climatiques de Lille, sans masque dans le réglage retenu, et un modèle simplifié du capteur. Le profil de 360 L par jour sur l’année explique des besoins proches du double de ceux calculés en QA.2 pour 175 jours de service. Les besoins et les apports utilisables doivent être recalculés pour le calendrier scolaire. Les gains financiers et climatiques dépendent aussi des tarifs et des facteurs d’émission retenus.

## Partie B — Comment piloter une installation bi-énergie ?

### QB.1

#### Solution

| Repère du DTS7 | Fonction |
| --- | --- |
| **A** | Apport solaire au capteur. Le capteur absorbe le rayonnement et transfère la chaleur produite au fluide caloporteur. |
| **B** | Appoint électrique. La résistance transforme l’énergie électrique en chaleur transmise à l’eau du ballon. |
| **C** | Régulation. Le régulateur exploite les températures mesurées et la consigne pour commander le circulateur et la distribution électrique de l’appoint. |

### QB.2

#### Solution

Sur le DRS4, compléter les quatre flux suivants.

| Liaison | Énergie |
| --- | --- |
| Soleil vers capteur | Lumineuse ou rayonnante |
| Échangeur vers ballon | Thermique |
| Distribuer vers résistance | Électrique |
| Résistance vers ballon | Thermique |

**Entourer en bleu les deux branches de puissance jusqu’au ballon.** La branche solaire passe par le capteur, la pompe et l’échangeur. La branche d’appoint va du réseau électrique aux blocs « Alimenter », « Distribuer » et « Résistance électrique ». Les sondes et le régulateur appartiennent à la chaîne d’information.

### QB.3

#### Solution

Sur le DRS3, inscrire **60 °C** dans le champ de la consigne et **0 K** comme seuil dans la case $\varepsilon>\ldots$.

$$\varepsilon=T_{\mathrm{consigne}}-T_{\mathrm{ECS}}$$

$$\varepsilon=5\ \mathrm{K}$$

Le premier comparateur autorise la chauffe. Le second compare la température du fluide caloporteur aux 55 °C du ballon. Écrire **« activée »** si le fluide est plus chaud que l’eau, afin que l’échangeur puisse lui céder de la chaleur. Sinon, écrire **« arrêtée »**. La température du fluide reste inconnue dans les données de cette question, d’où la réponse conditionnelle.

### QB.4

#### Solution

Le régulateur reçoit la consigne et les températures du capteur et de l’eau du ballon. Il commande la distribution électrique à la résistance **si la température de l’eau est inférieure à la consigne et que le solaire est insuffisant**. C’est le cas, en particulier, si le capteur est à une température inférieure ou égale à celle de l’eau. Une fois la consigne atteinte, la demande d’appoint cesse.

## Bilan

Le scénario 2 satisfait les critères thermiques du bâtiment dans le DT4. La paroi rénovée atteint 7,62 m²·K·W⁻¹. L’implantation Dialux à 41 DEL couvre la zone centrale au seuil demandé. Pour la cantine, le choix est un ballon de 500 L avec deux capteurs Vitosol 200. La couverture solaire simulée, de 41,4 %, justifie le recours à un appoint piloté par les températures du capteur et du ballon.
