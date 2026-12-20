# Bac technologique STI2D — Le sujet STI2D de Sept 2015 au format Pdf 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8b26dc923270a18bbc0e74856d21d2a38886c886#diff-f8a6190dc6560ddeee1c3d01cac5929599f001201307dd542d43919c942296fb) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (15ET2DMLR3, coefficient 8) porte sur une maison près de Lyon. Elle dure 4 h, calculatrice autorisée. Les deux parties sont indépendantes.

- **Partie 1, 1 h.** Deux conduits doivent éclairer le séjour sans percer la façade sur rue. On vérifie le confort visuel et l’économie d’électricité.
- **Partie 2, 3 h.** On étudie un chauffe-eau solaire individuel (CESI) à appoint électrique, de la collecte du rayonnement jusqu’à la régulation du circulateur, en tenant compte des coûts et des impacts environnementaux.

## Partie 1 — Le conduit de lumière

### Q1.1

#### Solution

Le séjour de 44,62 m² est profond et dépourvu de baie côté rue. La lumière entre surtout par l’ouverture en bas du plan. Sur la figure 1 du DT1, le facteur de lumière du jour (FLJ) atteint 3 à 5 % près de cette ouverture, puis descend à 0,7 % et localement à 0,1 % au fond du séjour.

D’après la légende, l’éclairage est faible entre 0,5 et 1 % et insuffisant en dessous de 0,5 %. **Une grande partie du séjour reste trop sombre en journée**, malgré le bon éclairement près de la baie.

### Q1.2

#### Solution

Le **collecteur** muni d’une coupole capte la lumière naturelle en toiture. Une jupe assure l’étanchéité de la traversée. Le **convoyeur**, tube à paroi intérieure réfléchissante éventuellement équipé de coudes, guide la lumière par réflexions successives. Le **diffuseur** prismatique au plafond la répartit dans la pièce.

### Q1.3

#### Solution

Le flux reçu par une surface $S$ sous un éclairement uniforme $E$ vaut $\Phi=ES$. L’éclairement de 35 000 lx correspond à **35 000 lm par mètre carré**.

Pour 1 m², en supposant tout le flux des tubes reçu sur cette surface, le nombre théorique de tubes vaut

$$n=\frac{\Phi}{\Phi_{\mathrm{tube}}}$$

$$n=\frac{35\,000}{3\,400}$$

$$n\approx 10{,}29$$

Dix tubes fournissent 34 000 lm et onze en fournissent 37 400. Il faut donc **11 tubes entiers** pour atteindre au moins le flux demandé.

### Q1.4

#### Solution

Pour le diamètre de 375 mm et le diffuseur rond du DT3, le collecteur transmet 81 % du flux et le diffuseur 91 %. La partie droite de 0,60 m, cotée sous la toiture sur l’implantation du DT3, a un rendement de 98 %. La section du conduit vaut

$$S=\frac{\pi D^2}{4}$$

$$S\approx 0{,}11045\ \mathrm{m^2}$$

Le flux transmis par un conduit est donc

$$F_t=E_{\mathrm{ext}}S T_1T_2\eta$$

$$F_t=35\,000\times\frac{\pi(0{,}375)^2}{4}\times 0{,}81\times 0{,}91\times 0{,}98$$

$$\boxed{F_t\approx 2\,792\ \mathrm{lm}}$$

### Q1.5

#### Solution

Sur la figure 2 du DT1, le fond du séjour, auparavant à environ 0,1 %, atteint localement 4 %. On relève 3 à 5 % dans la zone desservie et jusqu’à 7 % près d’un diffuseur. Le contour à 1 % englobe désormais l’essentiel du séjour.

**Les deux conduits corrigent le défaut d’éclairage au fond de la pièce** sans ouverture sur rue. Des zones moins favorisées subsistent vers l’entrée et l’escalier.

### Q1.6

#### Solution

Pour 2 695 h d’occupation annuelle, les colonnes « Annuel » des DT4 et DT5 donnent les résultats suivants.

| Indicateur | Sans conduit | Avec deux conduits | Variation |
|---|---:|---:|---:|
| Éclairage artificiel | 1 949 h | 1 262 h | −687 h |
| Autonomie lumineuse | 27 % | 53 % | +26 points |
| Durée de confort | 1 133 h | 1 556 h | +423 h |
| Taux de confort | 41 % | 57 % | +16 points |
| Consommation | 51 kWh | 34 kWh | −17 kWh |

Avec les conduits, l’autonomie dépasse celle du séjour sans conduit chaque mois. Elle atteint 87 % en juin et juillet, mais seulement 21 % en janvier. L’éclairage électrique reste nécessaire, notamment en hiver. Les colonnes mensuelles ne redonnent pas ces totaux : additionnées, elles font 45 kWh sans conduit et 27 kWh avec conduits. Le bilan retient donc les colonnes « Annuel », 51 et 34 kWh.

$$E_{\text{économisée}}=E_{\mathrm{sans}}-E_{\mathrm{avec}}$$

$$\boxed{E_{\text{économisée}}=17\ \mathrm{kWh/an}}$$

Le gain représente **un tiers** de la consommation d’éclairage initiale. Le temps d’utilisation de l’éclairage artificiel diminue même l’été, de 119 à 29 h en juin par exemple.

## Partie 2 — Le chauffe-eau solaire individuel (CESI) – ATLANTIC SOLERIO

### Q2.1

#### Solution

Les cinq cases vides du DR1, lues de haut en bas, se complètent à partir du DT6.

| Exigence du DR1 | Composant à inscrire |
|---|---|
| 1.1.1 — Chauffer un fluide caloporteur | Capteurs solaires thermiques |
| 1.2.1 — Assurer la circulation de l’énergie | Pompe de circulation ou circulateur |
| 1.3.1 et 1.3.2 — Stocker l’eau froide et l’eau chaude | Ballon de stockage |
| 1.5.1 — Restituer l’énergie solaire à l’eau | Échangeur solaire à serpentin |
| 1.5.2 — Pallier l’insuffisance d’ensoleillement | Résistance électrique d’appoint |

### Q2.2

#### Solution

Sur le DR2, le panneau incliné à gauche est le **capteur** et le cercle à triangle dans le groupe de transfert est la **pompe**. À droite, les trois légendes désignent de haut en bas le **ballon**, la **résistance** puis l’**échangeur**.

| Couleur | Trajet à colorier |
|---|---|
| **Vert** | Boucle fermée d’eau glycolée, de la sortie haute du capteur au serpentin, à travers le serpentin puis par la pompe jusqu’au bas du capteur. Inclure les piquages du circuit primaire, dont celui du vase d’expansion. |
| **Rouge** | Partie chaude en haut du ballon, départ supérieur vers le mitigeur thermostatique puis sortie d’eau chaude mitigée. |
| **Bleu** | Arrivée d’eau froide par le compteur, conduite vers le groupe de sécurité et le bas du ballon, dérivation montant au mitigeur par le clapet. |

Les deux fluides échangent de la chaleur à travers la paroi du serpentin sans se mélanger.

### Q2.3

#### Solution

- Le **capteur solaire thermique** absorbe le rayonnement solaire et chauffe le fluide caloporteur.
- L’**échangeur solaire** transfère la chaleur de ce fluide à l’eau sanitaire du ballon.

### Q2.4

#### Solution

L’étoile de Lyon, entre les courbes 3,8 et 4,0 du DT6, donne environ 3,9 kWh par m² et par jour. Sur le plan, la normale au grand côté des capteurs dirigée vers la face exposée s’écarte du sud d’environ 30° vers l’ouest, d’où $f_o\approx 0{,}96$. À 45° d’inclinaison, on lit $f_i\approx 1{,}00$. Le fluide impose $f_c=0{,}9$.

$$E_s=\frac{1}{2}E f_i f_o f_c$$

$$E_s\approx \frac{1}{2}\times 3{,}9\times 1{,}00\times 0{,}96\times 0{,}9$$

$$\boxed{E_s\approx 1{,}68\ \mathrm{kWh\,m^{-2}\,jour^{-1}}}$$

Chaque capteur a une surface d’entrée de 2,00 m², égale à celle de son absorbeur. Les deux capteurs offrent donc 4,00 m² de surface utile. Sur une journée moyenne, avec la valeur non arrondie de $E_s$, on obtient

$$E_{\mathrm{installation}}=2S_{\text{entrée}}E_s$$

$$\boxed{E_{\mathrm{installation}}\approx 6{,}74\ \mathrm{kWh/jour}}$$

### Q2.5

#### Solution

L’inclinaison de 45° est proche de l’optimum du DT6, situé vers 40°. L’écart d’orientation coûte environ 4 % de l’apport potentiel. **Orienter les capteurs plein sud**, en évitant les ombres portées, procure le gain principal. Un réglage du châssis vers 40° apporterait un complément faible. Avec les deux facteurs géométriques à 1, l’énergie disponible atteindrait environ 7,02 kWh par jour moyen.

### Q2.6

#### Solution

Pour 140 L d’eau, la masse $m=\rho V$ vaut 140 kg. L’élévation de température de 15 à 60 °C vaut 45 K.

$$Q=mC\Delta T$$

$$Q=140\times 4\,185\times 45\ \mathrm{J}$$

$$\boxed{Q=26\,365\,500\ \mathrm{J}}$$

Un kilowattheure vaut $3{,}6\times 10^6$ J. Le besoin quotidien hors pertes est donc

$$Q_{\mathrm{jour}}=\frac{26\,365\,500}{3\,600\,000}\ \mathrm{kWh}$$

$$\boxed{Q_{\mathrm{jour}}\approx 7{,}32\ \mathrm{kWh}}$$

Pour trente jours identiques, avec la valeur non arrondie,

$$Q_{30}=30\,Q_{\mathrm{jour}}$$

$$\boxed{Q_{30}\approx 219{,}7\ \mathrm{kWh}}$$

### Q2.7

#### Solution

Pour un besoin mensuel $B$ et une fourniture solaire $S$, l’énergie solaire utile $U$ est limitée au besoin du mois. L’appoint $A$ couvre le solde.

$$U=\min(S,B)$$

$$\mathrm{TCS}=100\,\frac{U}{B}$$

$$A=B-U$$

Les cases manquantes du DR3 sont les suivantes.

| Mois | Besoin (kWh) | Solaire fourni (kWh) | TCS | Appoint nécessaire |
|---|---:|---:|---:|---:|
| Juillet | 223 | 326 | **100 %** | **0 kWh** |
| Octobre | 242 | 165 | **68,2 %** | **77 kWh** |
| Décembre | 264 | 48 | **18,2 %** | **216 kWh** |

En juillet, 103 kWh sont excédentaires. Le solaire couvre intégralement les besoins d’avril à septembre. Les excédents de ces mois, soit 393 kWh au total, ne compensent pas les déficits d’hiver. L’appoint annuel atteint **824 kWh**. Sur 2 764 kWh demandés, 1 940 kWh sont donc couverts par le solaire.

$$\mathrm{TCS}_{\mathrm{annuel}}=100\,\frac{1\,940}{2\,764}$$

$$\boxed{\mathrm{TCS}_{\mathrm{annuel}}\approx 70{,}2\,\%}$$

Les 73 % inscrits sur le DR3 correspondent, à l’arrondi près, à la moyenne simple des taux mensuels. Le calcul énergétique annuel pondère chaque mois par son besoin. En mars, les données de 198 kWh solaires pour 254 kWh demandés donnent 78,0 %, contre 79 % préimprimés.

### Q2.8

#### Solution

En notant $x$ le nombre d’années écoulées depuis 2012, les coûts cumulés en euros à prix de l’énergie constant sont, d’après le DT7,

$$C_{\text{électrique}}(x)=950+359{,}32x$$

$$C_{\mathrm{CESI}}(x)=2\,500+107{,}12x$$

Sur le graphique du DR3, la droite du CESI à appoint électrique relie les points de 2012 et de 2032 de la colonne « CESI à appoint électrique » du tableau ci-dessous.

| Année | Chauffe-eau électrique | CESI à appoint électrique |
|---|---:|---:|
| 2012 | 950,00 € | 2 500,00 € |
| 2022 | 4 543,20 € | 3 571,20 € |
| 2032 | 8 136,40 € | 4 642,40 € |

L’abscisse de l’intersection avec la droite du chauffe-eau électrique, exprimée en années écoulées, vérifie

$$x=\frac{2\,500-950}{359{,}32-107{,}12}$$

$$\boxed{x\approx 6{,}15\ \mathrm{ans}}$$

L’économie annuelle de 252,20 € compense le surcoût de 1 550 € vers **2018**, pour un coût cumulé voisin de 3 158 €. Le gain net sur vingt ans est **3 494 €** par rapport au tout électrique, hors frais non chiffrés. En 2032, la droite ajoutée se situe aussi en dessous de celle du chauffe-eau à gaz classique, mais au-dessus de celle du CESI à appoint gaz.

### Q2.9

#### Solution

Dans le DT8, le CESI à appoint électrique correspond à **Esthace 2**. Sur vingt ans, **l’utilisation** domine à la fois les émissions de $\mathrm{CO_2}$ équivalent et la consommation d’énergie primaire non renouvelable. On lit pour cette phase environ 3 800 kg éq. CO₂ et 480 000 MJ d’énergie primaire non renouvelable. Pour chacun des quatre systèmes, la barre d’utilisation dépasse celles de fabrication et de fin de vie.

### Q2.10

#### Solution

**Économie.** L’investissement initial est supérieur à celui du chauffe-eau électrique. La dépense annuelle d’énergie passe de 359,32 € à 107,12 €. L’investissement est avantageux si l’installation sert au-delà du délai de retour. L’entretien du circuit solaire peut réduire le gain.

**Environnement.** Les capteurs et le circuit supplémentaire alourdissent le bilan de fabrication. En exploitation, l’appoint réduit permet d’abaisser les deux impacts par rapport au tout électrique. Il reste une consommation d’électricité, notamment en hiver. Le DT8 donne au CESI électrique des émissions d’usage plus faibles que celles du CESI à appoint gaz, mais une consommation d’énergie primaire non renouvelable plus élevée.

### Q2.11

#### Solution

Pour l’isolation en polyuréthane de l’EC 300, les deux paramètres manquants du modèle sont, d’après le DT9, **l’épaisseur** et **la conductivité thermique**.

$$\boxed{e=31\ \mathrm{mm}}$$

$$\boxed{\lambda=0{,}03\ \mathrm{W\,m^{-1}\,K^{-1}}}$$

### Q2.12

#### Solution

Le dessin cote le diamètre **extérieur** à 600 mm et la hauteur **intérieure** à 1 200 mm. Le rayon extérieur vaut 0,300 m et le rayon intérieur 0,269 m. La hauteur totale, fonds compris, vaut 1,262 m.

Le volume d’isolant est la différence entre le volume extérieur et le volume de la cavité.

$$V_{\mathrm{isol}}=\pi R^2(H+2e)-\pi(R-e)^2H$$

$$V_{\mathrm{isol}}=\pi\left(0{,}300^2\times 1{,}262-0{,}269^2\times 1{,}200\right)\ \mathrm{m^3}$$

$$V_{\mathrm{isol}}\approx 0{,}08403\ \mathrm{m^3}$$

Avec la masse volumique de 40 kg/m³ indiquée dans le DT9,

$$m_{\mathrm{isol}}=\rho_{\mathrm{isol}}V_{\mathrm{isol}}$$

$$\boxed{m_{\mathrm{isol}}\approx 3{,}36\ \mathrm{kg}}$$

### Q2.13

#### Solution

À 86 400 s, la courbe de droite du DT9 indique **environ 2 550 Wh perdus en 24 h**, soit 2,55 kWh. Sur la courbe de gauche, l’eau passe d’environ 60 à 53 °C dans un local à 15 °C.

La résistance thermique surfacique d’une paroi plane vaut $R_{\mathrm{th}}=e/\lambda$. Il faut **augmenter l’épaisseur** ou **diminuer la conductivité thermique** pour accroître la résistance, réduire les pertes et abaisser la constante de refroidissement $C_r$.

### Q2.14

#### Solution

Je retiens la **ouate de cellulose insufflée**. Le DT8 compare 1 m² d’isolant pour une même résistance thermique de $5\ \mathrm{m^2\,K/W}$.

| Indicateur par m² | Polyuréthane | Ouate de cellulose insufflée |
|---|---:|---:|
| Contribution à l’effet de serre (kg éq. CO₂) | environ +14 | environ −10 |
| Énergie primaire non renouvelable (kWh) | environ 118 | environ 20 |

La ouate minimise les deux indicateurs du comparatif. L’épaisseur nécessaire et la tenue du matériau autour du ballon restent à vérifier.

### Q2.15

#### Solution

On note $\Delta T=T_{\mathrm{cap}}-T_{\mathrm{bal}}$. La journée type du DT10 montre la séquence suivante.

- Le matin, la pompe reste à l’arrêt, même lorsque l’écart croissant atteint 3 K.
- Vers midi, quand l’écart dépasse 7 K, le circulateur démarre à **100 %**. Il reste à plein régime tant que l’apport solaire est important.
- Vers 15 h, l’écart redescend de 7 à 3 K. Le régime décroît progressivement de **100 à 30 %**. Sous 3 K, la pompe s’arrête.

Dans la phase de ralentissement, le DT11 donne la fraction de vitesse maximale en fonction de l’écart de température exprimé en kelvins.

$$u=0{,}175\,\Delta T-0{,}225$$

On retrouve 100 % à 7 K et 30 % à 3 K. La commande adapte le débit à la chaleur disponible, évite de refroidir inutilement le ballon et limite les démarrages répétés grâce aux deux seuils distincts.

### Q2.16

#### Solution

Sur le DR2, l’horizontale à chaque hauteur imposée coupe la courbe de la vitesse correspondante. Reporter verticalement chaque intersection sur la courbe de puissance de même vitesse. Les deux points à placer sur chaque graphique se lisent dans le tableau, avec le débit en abscisse.

| Vitesse | Débit (m³/h) | Hauteur (m CE) | Puissance absorbée (kW) |
|---|---:|---:|---:|
| Maximale | ≈ 2,0 | 3,6 | ≈ 0,080 |
| Minimale | ≈ 1,3 | 1,3 | ≈ 0,044 |

Les puissances lues sont donc d’environ **80 W et 44 W**.

$$g=100\,\frac{P_{\max}-P_{\min}}{P_{\max}}$$

$$g\approx 100\,\frac{80-44}{80}$$

$$\boxed{g\approx 45\,\%}$$

### Q2.17

#### Solution

Pour une même durée $t$, l’économie d’énergie vaut

$$\Delta E=(P_{\max}-P_{\min})t$$

Une heure de fonctionnement à vitesse minimale économise donc environ **36 Wh** par rapport à la vitesse maximale. Le régime variable et l’arrêt en l’absence d’échange utile réduisent la consommation du circulateur. Le gain annuel dépend du temps passé à chaque régime.

### Q2.18

#### Solution

**Non.** Le DT10 montre que la pompe protège aussi les capteurs et refroidit le ballon.

- Le ballon chargé à 65 °C, la production ordinaire s’arrête. À 120 °C au capteur, la pompe redémarre par cycles pour faire baisser sa température d’environ 10 °C. Une partie de la chaleur se dissipe dans les tuyaux, le reste chauffe le ballon. La fonction s’interrompt si le ballon atteint 85 °C.
- En fin de journée, quand la température du capteur redescend sous 85 °C (repère 3 du DT10), la pompe repart et les capteurs, plus froids, permettent de rejeter de la chaleur **du ballon vers l’extérieur**. L’eau du ballon revient vers sa consigne.

### Q2.19

#### Solution

Les transitions du DR4, en mode économique hors absence, se complètent dans l’ordre ci-dessous. Les températures sont en degrés Celsius et le symbole `&&` impose de satisfaire toutes les conditions de la ligne.

| Destination | Condition à inscrire |
|---|---|
| Production d’eau chaude sanitaire | `[(Tcap-Tbal)>7 && Tbal<65 && Tcap<120]` |
| Gestion des surchauffes | `[Tcap>=120 && Tbal<85]` |
| Refroidissement | `[Tbal>65 && Tcap<(Tbal-2)]` |

Si aucune condition n’est vraie, le système revient à l’**acquisition des tensions des capteurs**, pompe arrêtée. Le seuil de 3 °C concerne l’arrêt dans le macro-état de production.

### Q2.20

#### Solution

En partant de l’acquisition, on applique les conditions du DR4 aux températures relevées.

| Point | Capteur / ballon | Décision et action |
|---|---|---|
| 1 | 20 °C / 32 °C | **Acquisition, pompe arrêtée.** Le capteur est plus froid que le ballon et le ballon est sous 65 °C. |
| 2 | 55 °C / 43 °C | **Production d’eau chaude, pompe à 100 %.** L’écart de 12 K dépasse 7 K et les deux températures restent sous leurs limites. Le ballon reçoit de la chaleur. |
| 3 | 121 °C / 65 °C | **Gestion des surchauffes, pompe en marche.** Le capteur dépasse 120 °C et le ballon est sous 85 °C. La circulation refroidit le capteur. |
| 4 | 67 °C / 70 °C | **Refroidissement du ballon, pompe commandée à 100 % à l’entrée.** Le ballon dépasse 65 °C et le capteur est à moins de 68 °C. Le ballon cède de la chaleur. |

Au point 4, la condition interne d’arrêt `[Tbal<85°C]` du DT11 est déjà vraie à 70 °C. Sa lecture littérale conduit à un **arrêt immédiat après la commande de marche**. Le DR4 fixe bien l’entrée en refroidissement, mais cette condition du DT11 ne permet pas d’expliquer le cycle prolongé du DT10. Le repère 3 du DT10 va dans le sens de la marche : la pompe se met en route pour refroidir le ballon quand le capteur passe sous 85 °C, et à 67 °C il est sous ce seuil.

### Q2.21

#### Solution

L’unité de régulation compare les températures mesurées aux consignes. Elle privilégie la chaleur solaire, module la pompe quand l’apport baisse et évite de décharger le ballon lors d’une production devenue inefficace. Le mode économique inhibe l’appoint. Les cycles de protection limitent la surchauffe des capteurs et la dégradation du fluide glycolé. Le refroidissement du ballon rend à nouveau possible le stockage d’énergie solaire.

### Q2.22

#### Solution

**Le CESI est adapté à cette famille si elle conserve l’installation au-delà du délai de retour.** Les deux capteurs couvrent tous les besoins d’avril à septembre et environ 70 % de l’énergie annuelle. L’appoint garantit le complément en période peu ensoleillée. D’après le DT9, il peut chauffer 184 L, pour un besoin journalier de 140 L.

Face au chauffe-eau électrique, le surcoût est compensé en un peu plus de six ans et les impacts d’usage diminuent. Le ballon perd encore environ 2,55 kWh en une journée de simulation. Renforcer son isolation et orienter les capteurs plein sud amélioreraient le bilan. La régulation adapte les échanges et protège le circuit des surchauffes, ce qui contribue à sa durée de vie.

## Bilan

Les deux conduits apportent la lumière au fond du séjour et économisent **17 kWh d’électricité par an**. Pour l’eau chaude, le solaire fournit **1 940 kWh utiles par an** et l’appoint apporte **824 kWh**. Sur les vingt ans étudiés, le CESI à appoint électrique procure une économie nette de **3 494 €** par rapport au chauffe-eau électrique, aux conditions du DT7.
