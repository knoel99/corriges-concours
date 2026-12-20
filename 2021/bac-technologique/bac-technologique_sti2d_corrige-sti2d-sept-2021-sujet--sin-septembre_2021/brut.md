# Bac technologique STI2D — Corrigé — STI2D sept-2021-sujet -SIN (septembre) 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2021/bac-technologique/bac-technologique_sti2d_corrige-sti2d-sept-2021-sujet--sin-septembre_2021/brut.md) |

## Présentation du sujet

Une maison chauffée au fioul doit passer à une **chaudière à granulés de bois**. L’étude porte sur les émissions, le stock à prévoir pour un hiver, le réglage de la combustion et le suivi de la consommation.

L’épreuve d’ingénierie, innovation et développement durable dure **4 h**. Il est conseillé de consacrer **2 h 30** à la partie commune (**12 points**) et **1 h 30** à la spécialité SIN (**8 points**). Les parties A, D et E sont obligatoires. Le candidat choisit **B ou C**. Les deux choix sont corrigés ici.

## Partie commune — Chaudière à granulés

On compare d’abord les effets du chauffage au bois sur les émissions, puis on dimensionne la réserve annuelle et l’alimentation de la chaudière.

## Partie 1 — Le chauffage au bois permet-il de réduire les émissions de gaz à effet de serre ?

### Q1.1
#### Solution

D’après le DT1, **le fioul** a le facteur d’émission le plus élevé, avec **466 kg équivalent CO₂ par MWh utile** de chaleur.

### Q1.2
#### Solution

**L’électricité** arrive en tête avec **35,1 %** des foyers, devant le gaz (28,6 %).

### Q1.3
#### Solution

Pour chaque énergie, on multiplie la proportion de foyers qui l’utilisent par son facteur d’émission. Les contributions sont exprimées en kg équivalent CO₂ par MWh utile.

| Grandeur | Gaz | Électricité | Fioul | Bois moyen |
|---|---:|---:|---:|---:|
| Part des foyers | 28,6 % | 35,1 % | 15,4 % | 17,3 % |
| Facteur d’émission | 222 | 180 | 466 | 37 |
| Calcul | $0{,}286\times222$ | $0{,}351\times180$ | $0{,}154\times466$ | $0{,}173\times37$ |
| Contribution | **63,5** | **63,2** | **71,8** | **6,4** |

Malgré une part de 15,4 % des foyers, **le fioul contribue le plus aux émissions** des quatre énergies étudiées.

### Q1.4
#### Solution

Avec les quatre contributions arrondies de Q1.3, le bilan de départ vaut, en kg équivalent CO₂ par MWh utile,

$$
\begin{aligned}
e_{\mathrm{actuel}} &= 63{,}5+63{,}2+71{,}8+6{,}4 \\
&= 204{,}9.
\end{aligned}
$$

Pour un chauffage intégralement au bois, le DT1 donne une moyenne de 37 dans la même unité. Le gain par MWh utile est donc

$$
\begin{aligned}
g &= e_{\mathrm{actuel}}-e_{\mathrm{bois}} \\
&= 204{,}9-37 \\
&= 167{,}9\ \text{kg éq. CO}_2/\text{MWh utile}.
\end{aligned}
$$

$$
\frac{g}{e_{\mathrm{actuel}}}\times100 \approx 81{,}9\,\%.
$$

**Le remplacement du fioul par le bois est favorable sur ce critère.** Le scénario tout bois réduit les émissions d’environ **82 %** dans ce calcul simplifié. Les rubriques « autres » et « GPL bouteilles » du DT1 n’entrent pas dans le tableau.

## Partie 2 — Quel est l’impact du chauffage au bois sur les émissions de particules fines ?

### Q2.1
#### Solution

Les PM10 pénètrent dans les voies respiratoires en raison de leur faible diamètre, inférieur à 10 µm. Elles peuvent transporter des métaux lourds et des hydrocarbures cancérogènes. Le DT1 indique des risques accrus **d’accidents cardiaques et vasculaires cérébraux, de cancers du poumon et des sinus de la face**.

### Q2.2
#### Solution

En Île-de-France en 2010, le résidentiel représente 29 % des émissions totales de PM10. La combustion de bois en représente 80 % dans ce secteur.

$$
\begin{aligned}
p_{\mathrm{bois}} &= p_{\text{résidentiel}}\times 0{,}80 \\
&= 0{,}29\times 0{,}80 \\
&= 23{,}2\,\%.
\end{aligned}
$$

**La combustion du bois par les ménages représente 23,2 % du total régional**, soit 1,8 point de moins que le trafic routier (25 %). Les deux contributions sont du même ordre de grandeur.

### Q2.3
#### Solution

Les foyers ouverts produisent la moitié des émissions domestiques dues au bois.

$$
\begin{aligned}
p_{\mathrm{ouvert}} &= p_{\mathrm{bois}}\times 0{,}50 \\
&= 23{,}2\,\%\times 0{,}50 \\
&= \boxed{11{,}6\,\%}.
\end{aligned}
$$

Cette part se rapporte à l’ensemble des émissions régionales de PM10.

### Q2.4
#### Solution

À service de chauffage égal, le passage aux granulés divise par huit les émissions des appareils remplacés. Rapportées au total initial des émissions de PM10, elles représentent désormais

$$
\begin{aligned}
p_{\mathrm{remplacement}} &= \frac{p_{\mathrm{ouvert}}}{8} \\
&= 1{,}45\,\%.
\end{aligned}
$$

La contribution des appareils concernés baisse donc de **10,15 points** sur cette base. Si les autres sources restent inchangées, les émissions régionales passent de 100 à **89,85 unités**, soit **10,15 % de PM10 en moins**. Le chauffage aux granulés réduit donc sensiblement les rejets des anciens foyers ouverts.

## Partie 3 — Comment évaluer la consommation annuelle en granulés ?

### Q3.1
#### Solution

Le DT2 donne les pouvoirs calorifiques inférieurs suivants.

| Combustible | Unité de produit | Énergie libérée |
|---|---|---:|
| Fioul domestique | 1 litre | **9,97 kWh** |
| Granulés de bois | 1 tonne | **4 600 kWh** |

Un kilogramme de granulés fournit ainsi 4,6 kWh avant prise en compte du rendement.

### Q3.2
#### Solution

La chaleur utile annuelle est le produit de l’énergie du combustible par le rendement de l’ancienne chaudière.

$$
\begin{aligned}
E_T &= \eta_f V_f\,\mathrm{PCI}_f \\
&= 0{,}75\times1\,380\times9{,}97 \\
&= \boxed{10\,318{,}95\ \mathrm{kWh}}.
\end{aligned}
$$

### Q3.3
#### Solution

La chaudière Euroclima 32 a un rendement à charge partielle de **91 %** (DT3). Pour produire la même chaleur utile avec un PCI de 4,6 kWh par kilogramme,

$$
\begin{aligned}
m_G &= \frac{E_T}{\eta_G\,\mathrm{PCI}_G} \\
&= \frac{10\,318{,}95}{0{,}91\times4{,}6} \\
&\approx \boxed{2\,465\ \mathrm{kg}}.
\end{aligned}
$$

### Q3.4
#### Solution

La masse volumique en vrac vaut 600 kg par mètre cube (DT4).

$$
\begin{aligned}
V_G &= \frac{m_G}{\rho_G} \\
&\approx \frac{2\,465}{600} \\
&\approx \boxed{4{,}11\ \mathrm{m^3}}.
\end{aligned}
$$

Le silo ECO200P du DT5 offre, suivant son réglage, de 3,2 à 4,6 m³ et de 2,1 à 3,1 t. **Il convient dans une configuration offrant au moins 4,11 m³ et permettant de stocker 2,47 t.** Le réglage minimal serait insuffisant.

### Q3.5
#### Solution

À l’abscisse 2019, les deux courbes supérieures du DT6 donnent environ **1 800 000 t consommées** et **1 650 000 t produites** en France. L’écart est d’environ **150 000 t**. Les importations dépassent les exportations et compensent ce déficit, aux variations de stocks près.

### Q3.6
#### Solution

Avec une consommation moyenne de 2,5 t par foyer et par an, la production française de 2019 aurait permis de chauffer

$$
\begin{aligned}
N &= \frac{M_{\mathrm{produite}}}{m_{\mathrm{foyer}}} \\
&\approx \frac{1\,650\,000}{2{,}5} \\
&\approx \boxed{660\,000\ \text{foyers}}.
\end{aligned}
$$

### Q3.7
#### Solution

**Le chauffage aux granulés présente un intérêt environnemental, mais sa généralisation dépend des ressources et des conditions d’équipement.** Il valorise les résidus de l’industrie du bois, réduit les émissions de gaz à effet de serre par rapport au fioul et limite les PM10 par rapport aux foyers ouverts. La combustion émet encore des particules. Malgré sa progression, la production nationale de granulés était inférieure à la demande en 2019.

Il faut vérifier la capacité des forêts à se renouveler, les émissions du transport et de la fabrication, puis comparer le coût du silo, de la chaudière, de l’entretien et du combustible aux économies réalisables. L’accès des ménages modestes à l’équipement et les emplois locaux de la filière sont aussi à étudier.

## Partie 4 — Comment optimiser le fonctionnement de la chaudière ?

### Q4.1
#### Solution

Sur le diagramme de blocs internes DR1, les traits à repasser sont les suivants.

| Couleur demandée | Flux | Liaisons à repasser |
|---|---|---|
| Bleu | Information de température | Consigne → tableau de commande. Sonde extérieure → carte de gestion du chauffage. Départ d’eau → sonde de départ → carte de gestion du chauffage. |
| Vert | Matière | Entrée des granulés → silo journalier → vis de dosage → vis anti-retour de flammes → chambre de combustion. |
| Orange ou jaune (rouge dans l'énoncé complet, p. 7/36) | Énergie | Chambre de combustion → échangeur de chaleur, sur la liaison « Chaleur ». |

Les ordres de rotation des vis sont des informations de commande. Le flux de chaleur suit une liaison distincte de celle des fumées chaudes.

### Q4.2
#### Solution

Après 5 h, la consigne de confort passe à 20 °C. Sur le DT7, on trace la verticale à 7 °C extérieurs jusqu’à la courbe de consigne 20 °C. L’ordonnée se lit entre 42 et 43 °C. On retient **43 °C au départ du chauffage** par arrondi à l’entier supérieur. Une lecture à 42 °C est également admise.

### Q4.3
#### Solution

Les 90 L d’eau du DT3 occupent 0,090 m³. Avec une masse volumique de 1 000 kg par mètre cube, leur masse est de 90 kg. Pour un retour à 23 °C,

$$
\begin{aligned}
Q_E &= m_{\mathrm{eau}} C\,(\theta_{\mathrm{edc}}-\theta_{\mathrm{retour}}) \\
&= 90\times4\,185\times(43-23) \\
&= \boxed{7\,533\,000\ \mathrm{J}}.
\end{aligned}
$$

Avec un départ à 42 °C, l’écart est de 19 °C et la chaleur nécessaire vaut **7 156 350 J**.

### Q4.4
#### Solution

La montée en température dure 600 s. La puissance thermique moyenne à fournir à l’eau est

$$
\begin{aligned}
P_c &= \frac{Q_E}{\Delta t} \\
&= \frac{7\,533\,000}{600} \\
&= \boxed{12\,555\ \mathrm{W}}.
\end{aligned}
$$

Il faut donc **environ 12,6 kW** pour 43 °C. Pour 42 °C, on obtient environ **11 927 W**, soit 11,9 kW.

### Q4.5
#### Solution

Un kilogramme contient $10^3$ g et un mètre cube contient $10^9$ mm³. La masse volumique des granulés s’écrit donc

$$
\begin{aligned}
\rho_G &= \frac{600\times10^3}{10^9}\ \mathrm{g\,mm^{-3}} \\
&= \boxed{6{,}0\times10^{-4}\ \mathrm{g\,mm^{-3}}}.
\end{aligned}
$$

Pour un volume utile de 125 000 mm³ par tour (DT4),

$$
\begin{aligned}
m_{\mathrm{tour}} &= \rho_G V_{\mathrm{tour}} \\
&= 6{,}0\times10^{-4}\times125\,000 \\
&= \boxed{75\ \mathrm{g}}.
\end{aligned}
$$

### Q4.6
#### Solution

La vitesse de sortie du motoréducteur est de 3 tours par minute (DT8). Pendant un cycle d’alimentation de 20 s, le nombre de tours effectués est

$$
\begin{aligned}
N_{\mathrm{tour}} &= n\,t_{\mathrm{cycle}} \\
&= 3\times\frac{20}{60} \\
&= \boxed{1\ \text{tour par cycle}}.
\end{aligned}
$$

### Q4.7
#### Solution

À 0,7 g par seconde en moyenne pendant 10 min, la masse nécessaire est

$$
\begin{aligned}
m &= \dot m\,\Delta t \\
&= 0{,}7\times600 \\
&= \boxed{420\ \mathrm{g}}.
\end{aligned}
$$

La vis délivre au maximum 75 g par cycle. Le nombre théorique de cycles à pleine charge vaut

$$
\begin{aligned}
N_{\mathrm{th}} &= \frac{m}{m_{\mathrm{cycle}}} \\
&= \frac{420}{75} \\
&= 5{,}6.
\end{aligned}
$$

**On commande six cycles entiers** en 10 min. Cinq cycles fourniraient au plus 375 g. Six cycles pleins délivrent 450 g, soit 30 g de plus que la cible.

### Q4.8
#### Solution

Pour $\lambda_{\text{réf}}=1{,}3$, on lit sur le DT9 un rapport massique air/granulés **voisin de 7,8**. Pour un cycle apportant 75 g de granulés,

$$
\begin{aligned}
m_{\mathrm{air}} &= \frac{A}{G}\,m_{\mathrm{cycle}} \\
&\approx 7{,}8\times75 \\
&\approx \boxed{585\ \mathrm{g}}.
\end{aligned}
$$

Avec la masse volumique de l’air exprimée en kg par mètre cube,

$$
\begin{aligned}
V_{\mathrm{air}} &= \frac{m_{\mathrm{air}}}{\rho_{\mathrm{air}}} \\
&\approx \frac{0{,}585}{1{,}204} \\
&\approx \boxed{0{,}486\ \mathrm{m^3}}.
\end{aligned}
$$

### Q4.9
#### Solution

Le volume précédent doit entrer pendant les 20 s du cycle. Le débit horaire correspondant est

$$
\begin{aligned}
D_{\mathrm{air}} &= \frac{V_{\mathrm{air}}}{t_{\mathrm{cycle}}} \\
&\approx \frac{0{,}486}{20/3\,600} \\
&\approx \boxed{87{,}5\ \mathrm{m^3\,h^{-1}}}.
\end{aligned}
$$

Dans le modèle, le volume extrait est égal au volume d’air frais admis. Le maximum de 290 m³/h du DT3 dépasse le débit requis. **Le moto-ventilateur convient.**

### Q4.10
#### Solution

Les deux bords de la zone idéale du DT9 donnent **une limite basse de 1,2 et une limite haute de 1,4** pour le coefficient $\lambda$.

### Q4.11
#### Solution

Le premier losange du DR2 teste **$\lambda>1{,}4$**. En cas d’excès d’air, il faut ralentir l’extraction. Si le premier test est faux, le second teste **$\lambda<1{,}2$**. Un manque d’air impose d’accélérer l’extraction pour augmenter l’admission d’air frais.

```text
Début
    Cv ← 512
    Attendre 10 s
    Tant que la chaudière est en marche
        Lire λ
        Si λ > 1,4 alors
            Cv ← Cv - 10
        Sinon si λ < 1,2 alors
            Cv ← Cv + 10
        Fin si
        Attendre 10 s
    Fin tant que
Fin
```

**La consigne reste inchangée dans la zone idéale, bornes comprises.**

## Partie spécifique — Systèmes d’information et numérique

Le silo saisonnier repose sur quatre capteurs. La carte Arduino acquiert leurs mesures et transmet la masse de granulés restante à un serveur local. La partie C étudie séparément les échanges entre les cartes de la chaudière.

## Partie A — Peut-on obtenir 6 mesures de consommation différentes par jour pour un débit moyen de 0,7 g/s ?

### QA.1
#### Solution

Le poids appliqué déforme le barreau métallique du capteur. Les jauges collées au barreau s’allongent ou se compriment avec lui, ce qui fait varier leurs résistances électriques. Dans un pont de mesure alimenté à tension constante, ces variations déséquilibrent le pont. **La tension différentielle obtenue est proportionnelle à la charge** dans le domaine linéaire du capteur.

### QA.2
#### Solution

Chaque pied supporte un quart de la masse propre du silo. Dans le cas défavorable, les pieds 1 et 2 se partagent à eux seuls les 3 000 kg de granulés. Sur chacun de ces deux pieds,

$$
\begin{aligned}
C_{\mathrm{capteur}} &= \frac{m_{\mathrm{silo}}}{4}+\frac{m_{\text{granulés}}}{2} \\
&= \frac{240}{4}+\frac{3\,000}{2} \\
&= \boxed{1\,560\ \mathrm{kg}}.
\end{aligned}
$$

### QA.3
#### Solution

Un capteur de 1 000 kg serait surchargé sous chacun des deux pieds les plus sollicités. **2 000 kg est la première capacité proposée supérieure à 1 560 kg.** Un capteur de ce calibre sous chaque pied permet de recueillir les quatre réactions d’appui et de les additionner, même si la charge est mal répartie.

### QA.4
#### Solution

Les quatre cadres du DRS1 se complètent dans le sens de circulation de l’information.

| Emplacement | Mention à inscrire |
|---|---|
| Action du silo et des granulés sur les capteurs | **Poids de l’ensemble** |
| Du capteur à l’amplificateur | **Tension analogique** |
| De l’amplificateur à l’entrée analogique de l’Arduino | **Tension analogique amplifiée** |
| Du convertisseur analogique-numérique (CAN) au programme | **Information numérique** |

### QA.5
#### Solution

À l’abscisse 2 000 kg, la droite du DTS3 correspondant à une alimentation de 10 V donne la tension nominale différentielle

$$
\boxed{(V_{\mathrm{IN}+}-V_{\mathrm{IN}-})_{\mathrm{nom}}=20\ \mathrm{mV}}.
$$

### QA.6
#### Solution

Le signal de 20 mV n’occupe que 0,4 % de la plage de 0 à 5 V du CAN. L’amplificateur adapte l’amplitude de chaque signal à cette plage. Pour obtenir 5 V à la charge nominale,

$$
\begin{aligned}
G &= \frac{U_{0,\mathrm{nom}}}{(V_{\mathrm{IN}+}-V_{\mathrm{IN}-})_{\mathrm{nom}}} \\
&= \frac{5}{20\times10^{-3}} \\
&= \boxed{250}.
\end{aligned}
$$

### QA.7
#### Solution

Sur 10 bits, le code maximal est $2^{10}-1$, soit 1 023. La droite du DTS4 associe ce code à la pleine échelle de 5 V. La tension correspondant à un incrément de code vaut donc

$$
\begin{aligned}
q &= \frac{U_{\mathrm{PE}}}{2^n-1} \\
&= \frac{5}{1\,023}\ \mathrm{V} \\
&\approx \boxed{4{,}888\ \mathrm{mV}}.
\end{aligned}
$$

### QA.8
#### Solution

Avec le coefficient de 400 kg par volt, un incrément sur une voie représente

$$
\begin{aligned}
m_{\mathrm{mini}} &= 400\,q \\
&= 400\times\frac{5}{1\,023} \\
&\approx \boxed{1{,}955\ \mathrm{kg}}.
\end{aligned}
$$

En comptant un incrément sur chacune des quatre voies, le seuil dû à la conversion est

$$
\begin{aligned}
m_{4\mathrm{mini},\mathrm{CAN}} &= 4\,m_{\mathrm{mini}} \\
&\approx \boxed{7{,}82\ \mathrm{kg}}.
\end{aligned}
$$

### QA.9
#### Solution

Pour la chaîne complète, on ajoute aux 7,82 kg de la conversion l’erreur de mesure de 1,36 kg indiquée pour les capteurs. On retient ainsi **9,18 kg**, soit 9 180 g. À débit constant,

$$
\begin{aligned}
t &= \frac{m_{4\mathrm{mini}}}{\dot m} \\
&= \frac{9\,180}{0{,}7}\ \mathrm{s} \\
&\approx 13\,114\ \mathrm{s} \\
&\approx \boxed{3{,}64\ \mathrm{h}}.
\end{aligned}
$$

Si l’on considère uniquement la conversion, il faut environ 3,10 h pour consommer les 7,82 kg de QA.8.

### QA.10
#### Solution

Six mesures régulièrement espacées sur 24 h imposent un intervalle de 4 h. En 4 h, la consommation atteint $0{,}7\times4\times3\,600$ g, soit **10,08 kg**. Elle dépasse le seuil de 9,18 kg. **Les six relevés peuvent donc être distincts** au débit moyen retenu.

On améliore en priorité **la résolution des CAN**. Leur contribution de 7,82 kg domine l’erreur des capteurs de 1,36 kg et les amplificateurs exploitent déjà toute la plage disponible. Sur 12 bits, la contribution des quatre CAN deviendrait

$$
m_{4\mathrm{mini},\mathrm{CAN\,12}}=\frac{4\times400\times5}{2^{12}-1}\ \mathrm{kg}.
$$

On obtiendrait environ **1,95 kg** pour la conversion, soit 3,31 kg en incluant les capteurs et environ **1,31 h** entre deux valeurs discernables.

## Partie B — Choix 1 — Comment vérifier la bonne réception de la valeur de la masse de granulés par le serveur ?

### QB.1
#### Solution

La boucle a additionné les quatre codes dans `somme`. On convertit cette somme en kilogrammes, puis on retire une seule fois la masse du silo vide. La ligne 17 du DRS2 est

```text
masseGranulesFloat ← somme * NversM - tare
```

### QB.2
#### Solution

Les codes des quatre voies donnent

$$
\begin{aligned}
S &= 307+276+317+245 \\
&= 1\,145.
\end{aligned}
$$

Avec la constante de conversion fixée par le programme et la tare de 240 kg,

$$
\begin{aligned}
m_{\mathrm{nette}} &= S\times1{,}955-240 \\
&= 1\,998{,}475\ \mathrm{kg}.
\end{aligned}
$$

La fonction `INT` garde la partie entière. **`masseGranulesInt` vaut 1 998 kg.**

### QB.3
#### Solution

Les quatre octets qui suivent `masse=` dans la trame 310 du DTS7 se décodent avec le DTS8.

| Octet hexadécimal | `31` | `39` | `39` | `38` |
|---|---|---|---|---|
| Caractère ASCII | `1` | `9` | `9` | `8` |

Le paramètre est **`masse=1998`**. La valeur transmise correspond à la masse entière calculée en QB.2.

### QB.4
#### Solution

La trame 312 est la réponse du serveur à la carte Arduino. Son statut **`HTTP/1.1 200 OK`** indique que le serveur a reçu et traité avec succès la requête portant la valeur 1 998. La vérification de l’écriture en base nécessiterait une relecture de l’enregistrement.

## Partie C — Choix 2 — Comment gérer la transmission d’information au sein de la chaudière ?

### QC1
#### Solution

La carte de gestion de la chaudière (`0B`) interroge la carte de gestion du chauffage (`02`). Les adresses s’inversent pour la réponse. La température extérieure de 7 °C est codée `07`. En réservant la case `TT` à la consigne d’eau de départ, on obtient dans le DRS3 les trames hexadécimales suivantes.

| Trame | Octets dans l’ordre de transmission |
|---|---|
| Requête (1) | `0B 02 05 00 01 AA 77 00 AA` |
| Réponse (2) | `02 0B 05 01 05 AA TT 39 07 64 A2 00 AA` |

### QC.2
#### Solution

Entre les bits de départ et d’arrêt, le chronogramme donne `0 1 0 1 0 1 0 0` dans l’ordre de $D_0$ à $D_7$. L’octet écrit du poids fort au poids faible est **`0010 1010`**, soit **`2A`** en hexadécimal.

$$
\begin{aligned}
T &= 2\times16+10 \\
&= 42.
\end{aligned}
$$

La consigne transmise vaut **42 °C**. La réponse complète du DRS3 est `02 0B 05 01 05 AA 2A 39 07 64 A2 00 AA`.

### QC3
#### Solution

Un caractère comprend un bit de départ, huit bits utiles et un bit d’arrêt, soit **10 bits transmis**.

| Trame | Octets | Bits transmis |
|---|---:|---:|
| Demande | 9 | 90 |
| Réponse | 13 | 130 |
| Fin de transmission | 11 | 110 |
| **Total** | **33** | **330** |

Au débit de 2 400 bit/s, sans délai supplémentaire entre les trames,

$$
\begin{aligned}
t_{\text{échange}} &= \frac{N_{\mathrm{bits}}}{D} \\
&= \frac{330}{2\,400}\ \mathrm{s} \\
&= \boxed{137{,}5\ \mathrm{ms}}.
\end{aligned}
$$

### QC4
#### Solution

Le champ de longueur `05` annonce **cinq paramètres** dans la réponse. On reçoit le statut du chauffage, les consignes de départ et d’eau chaude sanitaire, la température extérieure et la performance de la chaudière. **L’eBUS convient** car un échange complet prend environ 0,14 s, durée très courte devant les 10 s entre deux lectures de la régulation et les 20 s d’un cycle d’alimentation.

## Partie D — Comment suivre la consommation énergétique du chauffage de l’habitation ?

### QD.1
#### Solution

Les numéros à placer de haut en bas sur le DRS4 sont **2, 3, 1, 4**.

| Action | Émetteur → destinataire | Message |
|---|---|---|
| 2 | Ordinateur ou smartphone → serveur HTTP | Demande de la masse restante |
| 3 | Serveur HTTP → base de données | Interrogation de la base |
| 1 | Base de données → serveur HTTP | Retour de la valeur demandée |
| 4 | Serveur HTTP → client | Envoi de la page HTML |

### QD.2
#### Solution

La capture commence directement par les six octets de destination. Les six octets suivants donnent l’**adresse MAC source `78:24:af:82:eb:9a`**. Après le champ de type `08 00`, on compte douze octets dans l’en-tête IPv4 pour atteindre les quatre octets de l’adresse source.

| Hexadécimal | `C0` | `A8` | `00` | `1F` |
|---|---:|---:|---:|---:|
| Décimal | 192 | 168 | 0 | 31 |

L’adresse IP source est **`C0 A8 00 1F`**, soit **`192.168.0.31`**. Le DTS5 identifie le demandeur comme **PC1**.

### QD.3
#### Solution

Pour chacun des douze mois précédant le mois en cours, le premier cadre du DRS5 convertit en kWh la masse $C_n$ consommée en kg. Le second calcule l’écart signé à la référence du même mois.

$$
\boxed{E_n=4{,}6\,C_n}
$$

$$
\boxed{\Delta E_n=E_n-E_{\mathrm{ref},n}}
$$

Un écart positif s’affiche en rouge. Un écart nul ou négatif s’affiche en vert.

### QD.4
#### Solution

Le seuil de rechargement est de 15 % des 3 000 kg de capacité du silo, soit **450 kg**. Le message apparaît si le stock $G$ est strictement inférieur à ce seuil. On complète ainsi le DRS6.

| Grandeur | Mai | Décembre | Mars |
|---|---:|---:|---:|
| Stock $G$ (kg) | 430 | 2 707 | 904 |
| Alerte de rechargement (O/N) | **O** | **N** | **N** |
| $E_n$ (kWh) | 197 | 2 487 | 863 |
| $E_{\mathrm{ref},n}$ (kWh) | 658 | 1 897 | 1 068 |
| $\Delta E_n$ (kWh) | **−461** | **+590** | **−205** |
| Couleur de l’écart | **Vert** | **Rouge** | **Vert** |

Seul **mai** déclenche l’alerte de niveau et seul **décembre** présente une surconsommation.

## Partie E — Conclusion

### QE.1
#### Solution

Chaque relevé occupe 4 octets pour l’index, 2 pour la masse et 20 pour la date et l’heure, soit **26 octets**. On enregistre six relevés par jour de fonctionnement.

$$
\begin{aligned}
N_{\text{relevés}} &= \frac{24}{4}\times245\times10 \\
&= 14\,700.
\end{aligned}
$$

$$
\begin{aligned}
S_{\mathrm{min}} &= 26\,N_{\text{relevés}} \\
&= 382\,200\ \text{octets} \\
&= \boxed{382{,}2\ \mathrm{ko}}.
\end{aligned}
$$

Il s’agit du volume minimal des données, avec 1 000 octets par ko, hors surcoût de gestion de la base.

### QE.2
#### Solution

**La solution est viable au débit de 0,7 g/s.** La baisse de masse en quatre heures est détectable. Les relevés horodatés permettent de calculer la consommation par différence de stocks, en tenant compte des livraisons. La consultation du serveur permet d’anticiper un rechargement et de repérer les mois où la consommation dépasse celle de logements comparables. Dix ans de relevés nécessitent seulement 382,2 ko de données utiles.

## Bilan

La maison a besoin d’environ **10 319 kWh utiles par saison**, fournis par **2,47 t de granulés**. Le silo proposé convient à condition de réserver au moins **4,11 m³**. Pour une dose de 75 g, l’apport visé est d’environ **0,486 m³ d’air en 20 s**. La sonde lambda permet d’ajuster ce débit.

Le dispositif permet d’obtenir **six valeurs distinctes par jour** au débit étudié. L’intérêt climatique du bois doit être apprécié avec les émissions de particules, le coût de l’installation et la disponibilité de la ressource.
