# Bac technologique STI2D — au format PDF 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/81389a1d81dca6652e1c3fb500fcbc4a8fbaea2b#diff-1dc404b2f66f15712f53f39d6f2b9a4adc908be554e23bcd072eeff2b4512ad9) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (16ET2D, 4 h, coefficient 8) porte sur le **théâtre des Quinconces au Mans**. Les deux parties sont indépendantes. La première étudie les engagements sociaux du chantier et les émissions dues au ciment. La seconde compare les projecteurs, contrôle leur commande DMX et le réglage acoustique de la salle, puis vérifie le dimensionnement du monte-orchestre.

Les 32 réponses suivent la numérotation du sujet. Les tableaux et les tracés à reporter sur DR1, DR2 et DR3 figurent aux questions correspondantes.

## Partie 1 — Impacts environnementaux de la construction du centre culturel

### Q1.1
#### Solution

Pendant le chantier, l’entreprise s’engage à **former 20 personnes au métier de coffreur-bancheur** (DT1, exigence 1.3.1) et à **confier des travaux en sous-traitance à des entreprises locales** (1.3.2). Le projet favorise ainsi la qualification professionnelle et l’emploi local. La désignation d’un responsable de la propreté du chantier (1.2.1) contribue aussi à limiter les nuisances pour les riverains.

### Q1.2
#### Solution

D’après DT2, **la décarbonatation du calcaire est la principale source de CO₂** lors de la fabrication du ciment.

| Origine des rejets | Part du CO₂ | Actions du fabricant |  
|---|---:|---|  
| Combustion pour chauffer le four | 40 % | Remplacer une partie du charbon et du coke par des combustibles alternatifs, notamment des pneus et des résidus. Ces combustibles alternatifs représentent 30 % des combustibles. |  
| Décarbonatation lors de la formation du clinker | 60 % | Réduire la quantité de clinker par tonne de ciment en incorporant davantage d’ajouts, par exemple des laitiers ou des cendres. |

Le fabricant annonce que sa gamme de ciments à taux de CO₂ réduit représentera près de 60 % de sa production.

### Q1.3
#### Solution

DT2 indique 2 800 m³ pour le radier et 12 200 m³ pour les voiles et les planchers. Le volume total est donc

$$
V=(2\,800+12\,200)\ \mathrm{m^3}
$$

$$
\boxed{V=15\,000\ \mathrm{m^3}}
$$

Les deux lots emploient le même ciment **CEM II/B-L 42,5 R**.

### Q1.4
#### Solution

Au dosage de 300 kg par mètre cube, on obtient la même masse de ciment pour les deux scénarios. On convertit les kilogrammes en tonnes.

$$
m=\frac{15\,000\times 300}{1\,000}\ \mathrm{t}
$$

$$
\boxed{m=4\,500\ \mathrm{t}}
$$

On multiplie cette masse par le facteur d’émission de chaque ciment lu sur le graphe de DT2.

$$
\begin{aligned}
E_{\mathrm{I}}&=4\,500\times866\ \text{kg éq.}\,\mathrm{CO_2}\\
E_{\mathrm{II}}&=4\,500\times648\ \text{kg éq.}\,\mathrm{CO_2}
\end{aligned}
$$

**DR1 — Émissions liées au ciment**

| Grandeur | CEM I | CEM II/B-L |  
|---|---:|---:|  
| Masse de ciment (t) | 4 500 | 4 500 |  
| Facteur d’émission (kg éq. CO₂/t) | 866 | 648 |  
| Émissions totales (kg éq. CO₂) | 3 897 000 | 2 916 000 |

La différence demandée sur DR1 est la variation signée du CEM II/B-L par rapport au CEM I.

$$
\Delta E=(2\,916\,000-3\,897\,000)\ \text{kg éq.}\,\mathrm{CO_2}
$$

$$
\boxed{\Delta E=-981\,000\ \text{kg éq.}\,\mathrm{CO_2}}
$$

Le choix du CEM II/B-L évite donc **981 tonnes équivalent CO₂**.

### Q1.5
#### Solution

Le taux de diminution est rapporté aux émissions du ciment standard.

$$
r=\frac{E_{\mathrm{I}}-E_{\mathrm{II}}}{E_{\mathrm{I}}}\times100
$$

$$
r=\frac{981\,000}{3\,897\,000}\times 100
$$

$$
\boxed{r\simeq 25{,}2\,\%}
$$

Cette baisse dépasse de 3,2 points l’objectif de 22 % fixé pour 2020 (DT1, exigence 1.5). **L’engagement est respecté pour le ciment de ce chantier.**

### Q1.6
#### Solution

**À résistance et durabilité vérifiées, le CEM III/B limiterait les émissions**  
à 247 kg éq. CO₂/t au lieu de 648. Ajuster les commandes éviterait les surplus.  
Regrouper les livraisons de proximité économiserait du carburant.  
Réemployer les coffrages réduirait les déchets et les achats de bois.

## Partie 2 — Adaptation des infrastructures en fonction de la demande

## 2.1 — Étude de l’éclairage scénique

### Q2.1.1
#### Solution

À 5 m, DT3 donne 150 lx en lumière blanche pour la LED et 947 lx pour l’halogène. Le diamètre du faisceau LED est d’environ 0,80 m à 3 m. Par proportionnalité sur le cône représenté, il atteint environ 1,33 m à 5 m.

$$
d_{\mathrm{LED}}\simeq 0{,}80\times\frac{5}{3}\ \mathrm{m}
$$

Pour un disque de diamètre $d$, la surface éclairée, le flux et l’efficacité demandés sur DR1 se calculent par

$$
\begin{aligned}
S&=\frac{\pi d^2}{4}\\
F&=SE\\
F_e&=\frac{F}{P}
\end{aligned}
$$

Pour la LED, on conserve la valeur non arrondie du diamètre dans les calculs.

$$
\begin{aligned}
S_{\mathrm{LED}}&\simeq \frac{\pi}{4}\left(0{,}80\times\frac{5}{3}\right)^2\ \mathrm{m^2}\\
F_{\mathrm{LED}}&\simeq 1{,}3963\times150\ \mathrm{lm}\\
F_{e,\mathrm{LED}}&\simeq \frac{209{,}44}{21}\ \mathrm{lm/W}
\end{aligned}
$$

Pour l’halogène MFL, le diamètre donné à 5 m est de 2,16 m.

$$
\begin{aligned}
S_{\mathrm{hal}}&=\frac{\pi}{4}\times2{,}16^2\ \mathrm{m^2}\\
F_{\mathrm{hal}}&\simeq 3{,}6644\times947\ \mathrm{lm}\\
F_{e,\mathrm{hal}}&\simeq \frac{3\,470}{500}\ \mathrm{lm/W}
\end{aligned}
$$

**DR1 — Comparaison à 5 m, en blanc**

| Projecteur | Puissance (W) | Surface (m²) | Éclairement (lx) | Flux calculé (lm) | Efficacité (lm/W) |  
|---|---:|---:|---:|---:|---:|  
| LED PAR 64 | 21 | 1,40 | 150 | 209 | **9,97** |  
| Halogène PAR 64 MFL | 500 | 3,66 | 947 | 3 470 | **6,94** |

### Q2.1.2
#### Solution

**Je retiens la LED** si ses 150 lx et sa surface éclairée suffisent.  
Elle fournit environ 10 lm/W contre 6,94 pour l’halogène.  
À flux égal, elle consomme donc moins d’électricité.  
Sa durée de vie de 20 000 h contre 1 000 h limite les remplacements et les déchets.

### Q2.1.3
#### Solution

Sur DR1, la différence des deux tensions vaut **+5 V** quand Data+ est haut et **−5 V** quand Data+ est bas. Les fronts sont alignés sur les six commutations du signal utile.

```text
+5 V ───┐       ┌───┐   ┌───┐   ┌─────
        │       │   │   │   │   │
−5 V    └───────┘   └───┘   └───┘       temps →
```

Pendant le creux commun, la différence, en volts, vaut $-1-4=-5$. Pendant la pointe commune, elle vaut $6-1=5$. Il n’y a donc aucun front supplémentaire.

### Q2.1.4
#### Solution

Si le même parasite $p$ s’ajoute aux tensions utiles $u_+$ et $u_-$, on obtient

$$
(u_++p)-(u_-+p)=u_+-u_-
$$

**La liaison symétrique élimine les perturbations communes aux deux conducteurs.** Le récepteur retrouve les niveaux logiques malgré les deux parasites de 1 V de DR1.

### Q2.1.5
#### Solution

L’adresse se décompose en $13=1+4+8$. Les interrupteurs 1, 3 et 4 portent ces poids. Le DIP 10 doit être sur OFF pour que le projecteur s’éteigne en l’absence de signal DMX.

**DR2 — Adresse 13, mode « Black-Out »**

| DIP | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |  
|---|---|---|---|---|---|---|---|---|---|---|  
| Position | ON | OFF | ON | ON | OFF | OFF | OFF | OFF | OFF | OFF |

### Q2.1.6
#### Solution

Le rouge et le bleu sont à zéro. La moitié de 255 vaut 127,5, arrondie à 128 pour le vert. La luminosité maximale du mode 1 correspond au code 189 (DT5).

**DR2 — Valeurs décimales**

| 1er canal (13), rouge | 2e canal (14), vert | 3e canal (15), bleu | 4e canal (16), luminosité |  
|---:|---:|---:|---:|  
| **0** | **128** | **0** | **189** |

### Q2.1.7
#### Solution

Le débit est l’inverse de la durée d’un bit.

$$
D=\frac{1}{4\times10^{-6}}\ \mathrm{bit\,s^{-1}}
$$

$$
\boxed{D=250\,000\ \mathrm{bit\,s^{-1}}}
$$

**Le débit est conforme** à celui du DMX 512 indiqué dans DT4.

### Q2.1.8
#### Solution

Sur le relevé de DT4, on conserve les huit bits entre le bit de départ et les deux bits d’arrêt. Le bit de poids faible est transmis en premier.

**DR2 — Décodage des deux canaux**

| Lecture | Canal 13 | Canal 14 |  
|---|:---:|:---:|  
| Ordre temporel de D0 à D7 | 11001100 | 10011011 |  
| Valeur binaire de D7 à D0 | **00110011** | **11011001** |  
| Valeur décimale | **51** | **217** |

Les poids des bits à 1 donnent

$$
\begin{aligned}
51&=32+16+2+1\\
217&=128+64+16+8+1
\end{aligned}
$$

### Q2.1.9
#### Solution

Le canal 13 commande le rouge et le 14 le vert. DT4 indique aussi 128 sur le canal 15 et 100 sur le canal 16. D’après les plages de DT5, les réglages obtenus sont les suivants.

| Canal | Fonction | Calcul du pourcentage | Réglage |  
|---|---|---:|---:|  
| 13 | Rouge | $100\times51/255$ | **20 %** |  
| 14 | Vert | $100\times217/255$ | **85,1 %** |  
| 15 | Bleu | $100\times128/255$ | **50,2 %** |  
| 16 | Luminosité générale, mode 1 | $100\times100/189$ | **52,9 %** |

À l’arrondi près, on retrouve les quatre consignes de 20 %, 85 %, 50 % et 53 %. **La communication est correcte sur la trame vérifiée.**

## 2.2 — Étude de la sonorisation de la salle

### Q2.2.1
#### Solution

Une réverbération trop longue superpose les syllabes et rend la parole difficile à comprendre. Une salle trop absorbante donne un son faible, sans relief et fatigant. **Il faut donc adapter le temps de réverbération au spectacle**, court pour le théâtre parlé et plus long pour la musique symphonique (DT6).

### Q2.2.2
#### Solution

Les panneaux, rideaux et réflecteurs passifs nécessitent des installations particulières à chaque changement de spectacle. **La correction active permet un changement immédiat de réglage** par ordinateur. Les cellules électroacoustiques de CARMEN restituent les réflexions manquantes sans réaménagement architectural de la salle.

### Q2.2.3
#### Solution

**DR2 — Chaîne d’information d’une cellule active**, du son mesuré au son réfléchi (DT7).

| Ordre | Fonction | Constituant | Information en sortie |  
|---:|---|---|---|  
| 1 | Capter | Microphone | Signal électrique analogique |  
| 2 | Convertir | Convertisseur A/N | Signal numérique |  
| 3 | Traiter | Processeur numérique DSP | Signal numérique traité |  
| 4 | Convertir | Convertisseur N/A | Signal électrique analogique |  
| 5 | Restituer | Haut-parleur | Son réfléchi |

### Q2.2.4
#### Solution

Sur la simulation de la page 6, la source s’arrête vers 0,25 s à environ 80 dB. Une diminution de 60 dB (DT6) amène le niveau à 20 dB, atteints vers 1,75 s.

$$
T_R\simeq (1{,}75-0{,}25)\ \mathrm{s}
$$

$$
\boxed{T_R\simeq 1{,}5\ \mathrm{s}}
$$

Le préréglage correspondant dans DT7 est celui de **l’opéra**.

## 2.3 — Étude du proscénium modulable (monte-orchestre)

### Q2.3.1
#### Solution

Le DT9 ne réserve que **770 mm de hauteur** au mécanisme sous le plancher de rangement. Le Spiralift présente une **faible hauteur repliée**. Ses deux bandes d’acier sont stockées dans des magasins et s’emboîtent à la montée pour former une colonne rigide (DT8). Il permet ainsi une grande course dans une fosse peu profonde.

### Q2.3.2
#### Solution

Le poids en décanewtons s’obtient en divisant par dix le produit de la masse en kilogrammes par $g$. Les 104 spectateurs représentent 9 360 kg.

$$
F_{\mathrm{public}}=\frac{104\times90\times9{,}81}{10}\ \mathrm{daN}
$$

$$
\boxed{F_{\mathrm{public}}=9\,182{,}16\ \mathrm{daN}}
$$

Avec les 13 350 kg de la structure (DT10), la charge statique totale est

$$
F_{\mathrm{stat}}=\frac{(13\,350+9\,360)\times9{,}81}{10}\ \mathrm{daN}
$$

$$
\boxed{F_{\mathrm{stat}}=22\,278{,}51\ \mathrm{daN}}
$$

### Q2.3.3
#### Solution

Le nombre de colonnes doit satisfaire

$$
n\geq\frac{22\,278{,}51}{4\,450}
$$

Ce quotient vaut environ 5,0064. Cinq colonnes ne portent que $5\times4\,450=22\,250\ \mathrm{daN}$. Il manque 28,51 daN. Six colonnes peuvent porter 26 700 daN, soit davantage que la charge statique totale. **Le minimum est de six Spiralift**, en supposant la charge également répartie.

### Q2.3.4
#### Solution

La colonne solidaire de la plateforme effectue une **translation rectiligne verticale suivant l’axe $y$** du DR3, sans rotation par rapport au bâti. La flèche de montée est orientée vers les $y$ croissants.

### Q2.3.5
#### Solution

Le guidage par galets en spirale se modélise sur DR3 par une **liaison hélicoïdale d’axe vertical $y$** entre l’organe tournant et la colonne. À chaque tour correspond une translation égale au pas.

### Q2.3.6
#### Solution

Du niveau de rangement RP2 à la scène, on additionne les cotes de DT9 comprises entre les deux faces supérieures des planchers.

$$
h=\big[(2\,570+300)+(2\,330+300)+(330+120)\big]\ \mathrm{mm}
$$

$$
\boxed{h=5\,950\ \mathrm{mm}}
$$

À la vitesse constante de 0,05 m/s indiquée dans DT10, le temps de levée vaut

$$
t=\frac{h}{v}
$$

$$
t=\frac{5{,}95}{0{,}05}\ \mathrm{s}
$$

$$
\boxed{t=119\ \mathrm{s}}
$$

La levée dure **1 min 59 s**, en deçà des 3 min imposées.

### Q2.3.7
#### Solution

**DR3 — Repères du schéma cinématique**, en suivant la transmission depuis le moteur (DT11).

| Emplacement sur DR3 | Organe à inscrire |  
|---|---|  
| Cadre en pointillés à gauche | Motoréducteur triphasé, composé du moteur et du réducteur |  
| Entre la sortie du réducteur et le boîtier central | Accouplement élastique |  
| Boîtier central à axes perpendiculaires | Renvoi d’angle |  
| Ensemble supérieur à trois flèches | Pignon menant de 21 dents, chaîne et roue menée de 54 dents du Spiralift |

Sur la vue d’ensemble de DT11, les arbres à cardans relient les groupes de levage. La chaîne d’énergie relie les **deux motoréducteurs, les renvois d’angle, les transmissions par chaîne, les six Spiralift et la plateforme**.

### Q2.3.8
#### Solution

La manœuvre s’effectue sans spectateurs. À la structure de 13 350 kg s’ajoutent les 10 000 kg de charge maximale à déplacer (DT10). À vitesse constante, la force de levée équilibre le poids.

$$
P_{\mathrm{Mont\,orche}}=(m_{\mathrm{structure}}+m_{\mathrm{charge}})gv
$$

$$
P_{\mathrm{Mont\,orche}}=23\,350\times9{,}81\times0{,}05\ \mathrm{W}
$$

$$
\boxed{P_{\mathrm{Mont\,orche}}\simeq 11{,}45\ \mathrm{kW}}
$$

C’est la puissance utile en translation à inscrire sur DR3.

### Q2.3.9
#### Solution

Entre les arbres de sortie des motoréducteurs et la plateforme, les rendements successifs de DR3 se multiplient.

$$
\eta_{\text{chaîne}}=\eta_{\mathrm{renvoi}}\,\eta_{\mathrm{transmission}}\,\eta_{\mathrm{Spiralift}}
$$

$$
\eta_{\text{chaîne}}=0{,}98\times0{,}96\times0{,}70
$$

$$
\boxed{\eta_{\text{chaîne}}=0{,}65856}
$$

La puissance totale demandée en sortie des deux motoréducteurs vaut

$$
P_{\mathrm{2Motred}}=\frac{P_{\mathrm{Mont\,orche}}}{\eta_{\text{chaîne}}}
$$

$$
P_{\mathrm{2Motred}}=\frac{11\,453{,}175}{0{,}65856}\ \mathrm{W}
$$

$$
\boxed{P_{\mathrm{2Motred}}\simeq 17{,}39\ \mathrm{kW}}
$$

L’implantation symétrique conduit à répartir cette puissance à parts égales.

$$
P_{\mathrm{Motred}}=\frac{P_{\mathrm{2Motred}}}{2}
$$

$$
\boxed{P_{\mathrm{Motred}}\simeq 8{,}70\ \mathrm{kW}}
$$

### Q2.3.10
#### Solution

Un tour fait monter la colonne de 52,9 mm, soit 0,0529 m (DR3). Avec $v=N_{\mathrm{Spiralift}}\,p$, on obtient

$$
N_{\mathrm{Spiralift}}=\frac{v}{p}
$$

$$
N_{\mathrm{Spiralift}}=\frac{0{,}05}{0{,}0529}\ \mathrm{tr/s}
$$

$$
\boxed{N_{\mathrm{Spiralift}}\simeq 0{,}945\ \mathrm{tr/s}}
$$

La vitesse à reporter sur DR3 s’obtient en multipliant par 60.

$$
\boxed{N_{\mathrm{Spiralift}}\simeq 56{,}71\ \mathrm{tr/min}}
$$

### Q2.3.11
#### Solution

Le renvoi d’angle a un rapport unitaire. Le pignon de 21 dents entraîne par chaîne la roue de 54 dents.

$$
r=\frac{N_{\mathrm{Spiralift}}}{N_{\mathrm{Motred}}}
$$

$$
r=\frac{21}{54}
$$

$$
\boxed{r\simeq 0{,}39}
$$

On conserve la fraction exacte pour calculer la vitesse de sortie du motoréducteur.

$$
N_{\mathrm{Motred}}=N_{\mathrm{Spiralift}}\times\frac{54}{21}
$$

$$
\boxed{N_{\mathrm{Motred}}\simeq 145{,}83\ \mathrm{tr/min}}
$$

### Q2.3.12
#### Solution

Chaque moteur de 11 kW associé à un réducteur de rendement 0,90 peut fournir **9,90 kW en sortie**, pour un besoin de 8,70 kW à 0,05 m/s. À cette vitesse, la relation $P=C\omega$ donne le couple requis, avec $\omega=2\pi N/60$ pour une fréquence de rotation en tr/min.

$$
C_{\mathrm{requis}}\simeq\frac{8\,696}{2\pi\times145{,}83/60}\ \mathrm{N\,m}
$$

$$
\boxed{C_{\mathrm{requis}}\simeq 569\ \mathrm{N\,m}}
$$

Le couple demandé reste inférieur aux 690 N·m indiqués dans DT10. En alimentation directe, les 1 460 tr/min du moteur donnent 152 tr/min en sortie du réducteur de rapport 9,6. La vitesse de levée correspondante est

$$
v_{\mathrm{nom}}=\frac{152}{60}\times\frac{21}{54}\times0{,}0529\ \mathrm{m/s}
$$

$$
\boxed{v_{\mathrm{nom}}\simeq 0{,}0521\ \mathrm{m/s}}
$$

La course de 5,95 m prend alors environ 114 s. À charge et rendements constants, la puissance par motoréducteur augmente dans le rapport des vitesses.

$$
P_{\mathrm{requis,nom}}=P_{\mathrm{Motred}}\frac{v_{\mathrm{nom}}}{0{,}05\ \mathrm{m/s}}
$$

$$
\boxed{P_{\mathrm{requis,nom}}\simeq 9{,}06\ \mathrm{kW}}
$$

Ce besoin reste inférieur aux 9,90 kW disponibles.

La plaque 400/690 V est compatible avec une alimentation triphasée de 400 V entre phases en couplage triangle.

**Les deux motoréducteurs conviennent pour lever la charge imposée en moins de trois minutes.** La vitesse nominale est supérieure d’environ 4,2 % à la valeur de calcul de 0,05 m/s. L’alimentation directe ne garantit donc pas exactement cette dernière vitesse.

## 2.4 — Synthèse partie 2

### Q2.4.1
#### Solution

La régie peut changer les couleurs et l’intensité de chaque projecteur par DMX. Pour les effets qui demandent un éclairement modéré, les LED offrent davantage de lumière par watt et durent vingt fois plus longtemps que les halogènes étudiés. Elles réduisent ainsi les besoins de remplacement.

Les 32 cellules de CARMEN permettent de passer du théâtre parlé à l’opéra ou au concert par changement de préréglage, sans transformer les parois. Le monte-orchestre utilise le même espace pour étendre la scène ou la salle, dégager une fosse ou ranger la plateforme. Ses colonnes compactes en acier inoxydable demandent peu d’entretien et la course complète prend moins de deux minutes à la vitesse de calcul.

**La salle peut ainsi accueillir des spectacles très différents avec les mêmes équipements**, en limitant les travaux d’adaptation, les consommations d’éclairage à flux donné et le renouvellement du matériel.

## Bilan

Le CEM II/B-L évite **981 t éq. CO₂** par rapport au CEM I. Les quatre commandes DMX mesurées sont conformes et le temps de réverbération de **1,5 s** correspond à l’opéra. Les **six colonnes** sont nécessaires à l’arrêt avec public. En mouvement sans public, les deux motoréducteurs suffisent pour la charge et le délai prescrits.
