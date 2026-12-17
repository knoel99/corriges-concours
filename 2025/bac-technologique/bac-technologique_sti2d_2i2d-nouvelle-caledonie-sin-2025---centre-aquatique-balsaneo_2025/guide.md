# Bac technologique STI2D — 2I2D Nouvelle-Calédonie SIN 2025 - Centre Aquatique Balsan’éo · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a2427863cde179d7ce7edab42cd6aa74f923ceb2#diff-c40552c13c178749ccc9db2c768c953e0eac0f004788bfc987028a582d31eaaa) |

## Présentation du sujet

Le centre aquatique Balsan’éo, à Châteauroux, sert de support à l’épreuve 25-2D2IDSINNC1. Le sujet compte 32 pages numérotées et propose 30 questions en 4 heures. La calculatrice est autorisée en mode examen ou sous la forme d’une calculatrice sans mémoire. Les deux parties sont indépendantes et se rendent sur des copies séparées, avec les documents réponses.

| Partie du sujet | Temps indicatif | Ce qui est évalué |
|---|---:|---|
| Commune · 12 points | 2 h 30 | Profil HQE, pertes et apports thermiques, rétention des eaux pluviales, traitement de l’air et de l’eau |
| Spécifique SIN · 8 points | 1 h 30 | Adressage IPv4, décodage Ethernet et Modbus-TCP, mesure par une CTN et régulation à hystérésis |

La partie commune demande surtout de choisir la donnée adaptée, de calculer avec des unités cohérentes et de comparer au bon seuil. Gardez le DT2 à portée de main pour les conclusions de conformité. En SIN, les premières questions de chaque partie sont accessibles par lecture de document ou calcul direct. Réservez du temps au DRS5 et au DRS6, où la commande dépend du seuil franchi et de l’état courant.

Cherchez chaque question avant de lire son indication. Quand une donnée provient d’un schéma, retrouvez d’abord sa position dans le document technique ou le document réponse.

## Partie commune (12 points)

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

Le DT1 montre le profil choisi par les concepteurs et le DT2 indique les exigences à vérifier. **Rappel de cours.** Le développement durable articule les enjeux environnementaux, sociaux et économiques. Une même solution technique peut produire des effets sur plusieurs piliers.

### Q1.1

> [!INDICATION]
> Reprenez les trois piliers du développement durable et associez à chacun un effet concret de la démarche décrite dans le DT1.

#### Solution

La démarche HQE prend en compte les impacts du bâtiment sur l’ensemble de son cycle de vie et la qualité de son usage. Elle contribue à chacun des trois piliers du développement durable.

- **Environnemental.** La réduction des consommations d’énergie et d’eau, la rétention des eaux pluviales et l’intégration paysagère limitent les effets de l’ouvrage sur les ressources et sur son environnement.
- **Social.** La qualité sanitaire de l’eau et de l’air et les conditions de confort hygrothermique et acoustique améliorent l’accueil des usagers et les conditions de travail du personnel.
- **Économique.** La maîtrise des consommations réduit les dépenses d’exploitation. La maintenance et la pérennité des performances favorisent la maîtrise du coût sur la durée d’utilisation du bâtiment.

### Q1.2

> [!INDICATION]
> Pour chaque cible, cherchez la colonne dans laquelle sa barre se termine. Comptez chaque cible une seule fois.

> [!INDICATION]
> Relevez le seuil de l’exigence 1.1 du DT2 et rapportez le nombre de cibles retenues au nombre total.

#### Solution

La longueur finale de chaque barre du DT1 indique le niveau retenu pour la cible.

| Niveau | Cibles retenues | Nombre |
|---|---|---:|
| Performant | 7. Maintenance, pérennité des performances environnementales · 9. Confort acoustique · 12. Qualité sanitaire des espaces · 13. Qualité sanitaire de l’air | 4 |
| Très performant | 4. Gestion de l’énergie · 5. Gestion de l’eau · 8. Confort hygrothermique · 14. Qualité sanitaire de l’eau | 4 |

**Huit cibles sur quatorze, soit environ 57,1 %, atteignent l’un de ces niveaux.** L’exigence 1.1 du DT2 impose au moins 50 %, soit sept cibles. Elle est satisfaite.

> [!METHODE]
> Pour justifier une conformité à partir d’un diagramme, écrivez la valeur observée, le minimum annoncé et la conclusion. Le lecteur peut ainsi vérifier la comparaison.

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

Cette partie établit la puissance de chauffage à partir des pertes par les parois et par la ventilation, puis estime la part couverte par le soleil. **Rappel de cours.** Pour une paroi, $U$ s’exprime en watts par mètre carré et par kelvin. Le produit de $U$ par la surface donne une déperdition en W·K⁻¹. On multiplie cette déperdition par l’écart de température pour obtenir la puissance perdue en watts.

### Q2.1

> [!INDICATION]
> Calculez d’abord les coefficients manquants à partir des résistances. L’en-tête du DR1 précise les unités de chaque colonne.

> [!INDICATION]
> Les produits du tableau utilisent les coefficients à deux décimales. Additionnez ensuite les watts par kelvin de chaque ligne.

#### Solution

Pour chaque paroi, on applique les relations suivantes.

$$
U=\frac{1}{R_t}
$$

$$
D=U\,S
$$

Pour la ligne 11, l’inverse de $0{,}71\ \mathrm{m^2\cdot K\cdot W^{-1}}$ donne

$$
U_{11}\approx1{,}41\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}
$$

À la ligne A, l’inverse de $6{,}25\ \mathrm{m^2\cdot K\cdot W^{-1}}$ donne

$$
U_{\mathrm{A}}=0{,}16\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}
$$

À la ligne 10, on multiplie $1{,}52\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}$ par $609\ \mathrm{m^2}$. À la ligne B, on multiplie $0{,}14\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}$ par $1\,829\ \mathrm{m^2}$. Le tableau reprend les produits avec les coefficients à deux décimales du DR1.

| N° | Paroi | $U$ (W·m⁻²·K⁻¹) | $D$ (W·K⁻¹) |
|---|---|---:|---:|
| 1 | Façades RDC et R+1 | 0,13 | 210,60 |
| 2 | Façades cintrées | 0,23 | 96,60 |
| 10 | Menuiseries verticales du hall bassins | 1,52 | **925,68** |
| 11 | Menuiseries verticales du hall balnéo | **1,41** | 214,32 |
| 12 | Menuiseries verticales du hall d’accueil | 1,69 | 300,82 |
| 14 | Menuiseries extérieures horizontales | 1,61 | 310,73 |
| A | Toiture du hall bassins et balnéo | **0,16** | 496,80 |
| B | Autres toitures | 0,14 | **256,06** |
| C | Plancher sur RDC | 0,28 | 1 225,00 |
| D | Plancher sur extérieur | 0,14 | 57,68 |

En additionnant les déperditions de toutes les parois, on obtient

$$
\boxed{D_{\mathrm{totpar}}=4\,094{,}29\ \mathrm{W\cdot K^{-1}}}
$$

> [!PIEGE]
> Le coefficient surfacique caractérise la paroi par unité de surface. La colonne des déperditions tient compte de la taille de l’élément et s’additionne directement.

### Q2.2

> [!INDICATION]
> Rassemblez les lignes qui appartiennent à la même famille, puis rapportez chaque sous-total à la déperdition totale des parois.

> [!INDICATION]
> Pour expliquer les deux plus grandes valeurs, comparez séparément les coefficients de transfert et les surfaces.

#### Solution

Les numéros 1 et 2 vont dans les façades. Les numéros 10, 11, 12 et 14 vont dans les menuiseries. On additionne les lignes A et B pour les toitures, C et D pour les planchers. Pour une famille de déperdition $D_f$, sa part $p_f$ est donnée par

$$
p_f=100\,\frac{D_f}{D_{\mathrm{totpar}}}
$$

| Élément architectural | Déperdition (W·K⁻¹) | Part (%) |
|---|---:|---:|
| Façades | 307,20 | 7,50 |
| Menuiseries | 1 751,55 | 42,78 |
| Toitures | **752,86** | **18,39** |
| Planchers | **1 282,68** | **31,33** |

**Les menuiseries et les planchers** sont les plus déperditifs, avec environ 74,1 % du total à eux deux. Les menuiseries ont les coefficients $U$ les plus élevés du tableau. La déperdition des planchers tient surtout aux $4\,375\ \mathrm{m^2}$ du plancher sur RDC.

### Q2.3

> [!INDICATION]
> Identifiez la grandeur de référence du pourcentage de la VMC. Quelle fraction de cette même grandeur est due aux parois ?

#### Solution

Le bilan additionne les pertes des parois et celles de la ventilation.

$$
D_{\mathrm{totfin}}=D_{\mathrm{totpar}}+D_{\mathrm{vmc}}
$$

Puisque $D_{\mathrm{vmc}}$ vaut $0{,}33\,D_{\mathrm{totfin}}$, on peut regrouper les termes qui dépendent de $D_{\mathrm{totfin}}$.

$$
D_{\mathrm{totpar}}=0{,}67\,D_{\mathrm{totfin}}
$$

On divise alors la déperdition par les parois par la part correspondante du total.

$$
D_{\mathrm{totfin}}=\frac{D_{\mathrm{totpar}}}{0{,}67}
$$

$$
\boxed{D_{\mathrm{totfin}}\approx 6\,111\ \mathrm{W\cdot K^{-1}}}
$$

> [!PIEGE]
> Un pourcentage se rapporte à une grandeur précise. Ici, le total recherché est la référence de la part de la ventilation. Reconstituez le total à partir de la fraction que vous connaissez.

### Q2.4

> [!INDICATION]
> Dans le DT5, croisez la ligne « Température moyenne » et la colonne du mois étudié. Calculez l’écart de température en suivant le sens indiqué dans l’énoncé.

> [!INDICATION]
> Prenez la valeur de la déperdition finale imposée pour la suite de l’étude et contrôlez le passage des watts aux kilowatts.

#### Solution

D’après le DT5, la température extérieure moyenne à Châteauroux en janvier vaut $4{,}1\ ^\circ\mathrm{C}$. L’écart avec les $28\ ^\circ\mathrm{C}$ intérieurs vaut

$$
\Delta T=23{,}9\ \mathrm{K}
$$

On prend la valeur de $6\,110\ \mathrm{W\cdot K^{-1}}$ imposée pour la suite. Un coefficient de déperdition indique ici le nombre de watts perdus pour un kelvin d’écart. La puissance s’obtient donc par

$$
P_{\mathrm{tp}}=D_{\mathrm{totfin}}\,\Delta T
$$

$$
P_{\mathrm{tp}}=146\,029\ \mathrm{W}
$$

$$
\boxed{P_{\mathrm{tp}}\approx146\ \mathrm{kW}}
$$

> [!METHODE]
> Un écart exprimé en degrés Celsius a la même valeur numérique en kelvins. Multiplier un coefficient en W·K⁻¹ par cet écart donne des watts.

### Q2.5

> [!INDICATION]
> Repérez le département de Châteauroux sur la carte du DT5. Dans le tableau d’irradiation, gardez la colonne de janvier pour cette zone.

> [!INDICATION]
> Appariez chaque irradiation avec la surface vitrée de même orientation. Utilisez les lignes préremplies du DR2 pour vérifier votre choix de zone.

#### Solution

Châteauroux (Indre, 36) se trouve en zone H2 sur la carte du DT5. Chaque ligne combine l’irradiation $I_s$ en W·m⁻² et la surface vitrée $S$ en m².

$$
A_{\mathrm{sth}}=I_s\,S
$$

Les trois premières lignes conduisent aux valeurs déjà inscrites dans le DR2. On ajoute les apports de la façade ouest et du vitrage horizontal.

| Orientation | Calcul de $A_{\mathrm{sth}}$ | $A_{\mathrm{sth}}$ (W) |
|---|---:|---:|
| Verticale Sud | $84{,}5\times292$ | 24 674 |
| Verticale Est | $37\times208$ | 7 696 |
| Verticale Nord | $21{,}8\times274$ | 5 973,2 |
| Verticale Ouest | $37{,}8\times263$ | **9 941,4** |
| Horizontale | $57{,}7\times193$ | **11 136,1** |
| **Total** | Somme des cinq apports | **59 420,7** |

> [!PIEGE]
> Dans un calcul d’apport solaire à travers les vitrages, utilisez la colonne « Surface vitrée » de DT5. La surface brute inclut aussi la partie opaque.

### Q2.6

> [!INDICATION]
> Exprimez les deux puissances dans la même unité. Dans le DT2, relevez la part minimale que l’ensoleillement doit fournir.

#### Solution

La part $r_s$ de la puissance perdue couverte par les apports solaires est

$$
r_s=\frac{A_{\mathrm{sthtot}}}{P_{\mathrm{tp}}}
$$

$$
r_s=\frac{59\,420{,}7}{146\,029}
$$

$$
\boxed{r_s\approx40{,}7\,\%}
$$

Cette part dépasse le tiers de la puissance de chauffage nécessaire, soit environ 33,3 %. **L’exigence 1.2 du DT2 est satisfaite en janvier.**

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

On vérifie deux grandeurs pour le même scénario de pluie, le volume que les bassins peuvent recevoir et la durée de leur vidange. **Rappel de cours.** Le coefficient de ruissellement est sans unité. Pour un débit constant, le volume écoulé est le produit du débit par la durée.

### Q3.1

> [!INDICATION]
> Isolez le volume à absorber dans la relation donnée. Écrivez le taux de ruissellement sous forme décimale.

#### Solution

Dans le modèle de l’énoncé, 82 % du volume précipité doivent être absorbés par la zone de rétention. Le volume cherché s’obtient en multipliant le volume précipité $V_p$ par le coefficient $C_r$ écrit sous la forme $0{,}82$.

$$
V_a=C_r\,V_p
$$

$$
\boxed{V_a=302{,}58\ \mathrm{m^3}}
$$

### Q3.2

> [!INDICATION]
> Choisissez des unités telles que le volume divisé par le débit donne directement une durée en heures.

#### Solution

Une heure comporte $3\,600$ secondes. On multiplie donc le débit en litres par seconde par $3\,600$, puis on divise par $1\,000$ pour exprimer le résultat en mètres cubes par heure.

$$
D_f=14{,}4\ \mathrm{m^3\cdot h^{-1}}
$$

À débit constant, le temps nécessaire pour évacuer le volume reçu est

$$
t_v=\frac{V_a}{D_f}
$$

$$
\boxed{t_v\approx21{,}0\ \mathrm{h}}
$$

### Q3.3

> [!INDICATION]
> Calculez le volume de chaque bassin grisé avec les trois dimensions indiquées dans le DT7.

> [!INDICATION]
> Vérifiez séparément la capacité de stockage et la durée d’évacuation en utilisant les résultats des questions précédentes.

#### Solution

Pour les trois bassins du DT7, le volume utile est le produit de la longueur, de la largeur et de la hauteur utile.

| Bassin du DT7 | Calcul du volume utile (m³) | Volume utile (m³) |
|---|---:|---:|
| Supérieur | $76\times3\times0{,}75$ | 171,00 |
| Central | $100\times1\times0{,}72$ | 72,00 |
| Inférieur | $76\times3\times0{,}69$ | 157,32 |
| **Total $V_{\mathrm{b1}}$** | | **400,32** |

Les $400{,}32\ \mathrm{m^3}$ disponibles dépassent les $302{,}58\ \mathrm{m^3}$ à stocker. Ce volume d’eau est évacué en environ 21 h, durée inférieure à 24 h. **Le stockage et l’évacuation sont conformes à l’exigence 1.3 du DT2 pour la crue étudiée.**

> [!METHODE]
> La durée calculée à la Q3.2 est celle de la vidange du volume centennal reçu. Une durée de vidange à cuves pleines s’évaluerait en utilisant leur capacité géométrique.

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

Le DT8 sert à situer un état de l’air et le DR3 à suivre les flux dans la centrale de traitement d’air (CTA). **Rappel de cours.** À une jonction en régime permanent, la somme des débits entrants égale la somme des débits sortants. Dans une gaine, le débit volumique est le produit de sa section intérieure par la vitesse moyenne.

### Q4.1

> [!INDICATION]
> Reportez la température sur l’axe horizontal du DT8 et l’humidité relative sur l’axe vertical. Lisez le nom de la zone qui contient leur intersection.

#### Solution

La verticale à $26\ ^\circ\mathrm{C}$ en température résultante sèche et l’horizontale à 70 % en humidité relative se croisent **dans la zone de confort commune aux baigneurs secs et mouillés** du DT8. Ce réglage concilie le confort des personnes mouillées, plus sensibles à un air sec, et celui des personnes sèches, qui préfèrent généralement une ambiance moins humide.

Le DT8 indique aussi les effets opposés d’un changement de réglage. Une ambiance plus sèche limite les risques de moisissure sur l’enveloppe. Une humidité plus élevée réduit les coûts énergétiques. Le diagramme permet de choisir une combinaison de température et d’humidité qui maintient le confort des deux publics.

### Q4.2

> [!INDICATION]
> Suivez le sens des flèches entre l’extérieur et l’intérieur à travers l’échangeur. Pour chaque case, relevez les débits de ses seules branches.

#### Solution

Le débit de chaque collecteur est la somme des débits de ses branches, en $\mathrm{m^3\cdot h^{-1}}$. Sur le DR3, la case supérieure correspond à l’extraction d’air vicié. On additionne $30\,000$, $36\,000$ et $14\,000$.

$$
\boxed{Q_{\mathrm{extrait}}=80\,000\ \mathrm{m^3\cdot h^{-1}}}
$$

La case inférieure correspond à l’insufflation d’air neuf après l’échangeur. On additionne $32\,000$ et $48\,000$.

$$
\boxed{Q_{\text{insufflé}}=80\,000\ \mathrm{m^3\cdot h^{-1}}}
$$

> [!METHODE]
> Tracez mentalement chaque courant jusqu’à ses branches. Le croisement au niveau de l’échangeur figure deux circuits qui échangent de la chaleur.

### Q4.3

> [!INDICATION]
> Vérifiez l’unité de l’exigence « Débits des CTA » dans le DT2. Convertissez séparément l’unité de volume et l’unité de temps.

#### Solution

Les deux flux ont le même débit. Pour passer des mètres cubes aux litres, on multiplie par $1\,000$. Pour passer d’un débit par heure à un débit par seconde, on divise par $3\,600$. La conversion pour un flux donne

$$
Q=\frac{80\,000\times1\,000}{3\,600}\ \mathrm{L\cdot s^{-1}}
$$

$$
Q\approx22\,222\ \mathrm{L\cdot s^{-1}}
$$

**Les débits d’insufflation et d’extraction sont conformes.** Ils se situent chacun dans l’intervalle de 20 000 à 25 000 L·s⁻¹ fixé par l’exigence 1.6.2 du DT2.

### Q4.4

> [!INDICATION]
> Répartissez le débit total du circuit considéré entre les gaines. Gardez une unité de débit compatible avec la vitesse recherchée.

> [!INDICATION]
> Calculez l’aire du disque de passage à partir de son diamètre avant d’isoler la vitesse dans la relation du sujet.

#### Solution

En répartissant le débit de la halle des bassins sur les huit gaines identiques, on obtient

$$
Q_{\mathrm{gaine}}=\frac{Q}{8}
$$

**Chaque gaine transporte $10\,000\ \mathrm{m^3\cdot h^{-1}}$, soit environ $2{,}78\ \mathrm{m^3\cdot s^{-1}}$.** Avec un diamètre $d$ de $0{,}800\ \mathrm{m}$, la section vaut

$$
S=\frac{\pi d^2}{4}
$$

$$
S\approx0{,}503\ \mathrm{m^2}
$$

On utilise la relation $Q_{\mathrm{gaine}}=S\,V$ pour une seule gaine. Avec le débit en mètres cubes par seconde et la section en mètres carrés, le quotient s’exprime en mètres par seconde. La vitesse moyenne vaut

$$
V=\frac{Q_{\mathrm{gaine}}}{S}
$$

$$
\boxed{V\approx5{,}53\ \mathrm{m\cdot s^{-1}}}
$$

**Cette vitesse est conforme à l’exigence 1.6.1 du DT2**, qui impose une vitesse inférieure à $6\ \mathrm{m\cdot s^{-1}}$.

> [!PIEGE]
> Le sujet donne un diamètre en millimètres. Convertissez-le en mètres avant de calculer le carré nécessaire à l’aire.

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

Deux rapports interviennent ici, la consommation par usager sur une année et la masse de chlore par litre d’eau traitée pendant une journée d’ouverture. **Rappel de cours.** Les données d’un rapport doivent porter sur le même périmètre et la même durée.

### Q5.1

> [!INDICATION]
> Divisez les consommations annuelles du DT9, converties en litres, par le nombre de baigneurs de la même année.

> [!INDICATION]
> Additionnez les contributions du DR4 puis situez le total à la fois sur l’étiquette et par rapport au seuil du DT2.

#### Solution

Le ratio d’un poste de volume annuel $V_{\mathrm{poste}}$ exprimé en mètres cubes s’obtient en divisant le volume en litres par la fréquentation annuelle $N$.

$$
r_{\mathrm{poste}}=\frac{1\,000\,V_{\mathrm{poste}}}{N}
$$

Avec $N$ égal à $245\,000$ baigneurs, chaque poste se ramène à la même fréquentation. Les ratios peuvent donc être additionnés, comme si l’on divisait par la fréquentation la somme des consommations. Le DR4 se complète ainsi.

| Poste | Calcul pour les valeurs manquantes | Ratio (L/baigneur) |
|---|---:|---:|
| Nettoyage, lavabos et sanitaires | | 12 |
| Évaporation | | 13,15 |
| Vidange | | 13 |
| Renouvellement des bassins | $8\,082\,000/245\,000$ | **32,99** |
| Douches | $4\,893\,000/245\,000$ | **19,97** |
| Arrosage | | Négligeable |
| **Total** | Somme des ratios | **91,11** |

**Il faut entourer C**, classe de 80 à 100 L par baigneur. Le total est inférieur à 100 L par baigneur. L’exigence 1.5.3 du DT2 est satisfaite.

### Q5.2

> [!INDICATION]
> Calculez d’abord le volume traité entre l’ouverture et la fermeture avec le débit fourni.

> [!INDICATION]
> Choisissez les unités de masse et de volume à partir de l’unité demandée pour la quantité de chlore par litre.

#### Solution

Entre 7 h et 19 h, la durée d’ouverture $\Delta t$ vaut 12 h. On utilise le débit $Q_{\mathrm{eau}}$ de $526\ \mathrm{m^3\cdot h^{-1}}$ fourni pour le bassin sportif. Le volume traité sur cet intervalle vaut

$$
V_{\mathrm{eau}}=Q_{\mathrm{eau}}\,\Delta t
$$

On obtient $6\,312\ \mathrm{m^3}$, soit $6\,312\,000\ \mathrm{L}$. Un kilogramme correspond à un million de milligrammes, d’où $1\,500\,000\ \mathrm{mg}$ pour la masse de chlore utilisée. On rapporte la masse de chlore $m_{\mathrm{chlore}}$ au volume traité $V_{\mathrm{eau}}$.

$$
Q_c=\frac{m_{\mathrm{chlore}}}{V_{\mathrm{eau}}}
$$

$$
\boxed{Q_c\approx0{,}238\ \mathrm{mg\cdot L^{-1}}}
$$

**L’exigence 1.5.2 du DT2 est satisfaite**, car la quantité calculée est supérieure à $0{,}2\ \mathrm{mg\cdot L^{-1}}$.

> [!PIEGE]
> Le volume à utiliser est celui qui a circulé pendant les heures d’ouverture. On l’obtient en multipliant le débit supposé constant par cette durée.

## Partie spécifique — Systèmes d’information et numérique (8 points)

## Partie A — Comment transmettre des informations techniques entre plusieurs réseaux de communication ?

Identifiez d’abord le sous-réseau des automates programmables industriels (API), puis suivez l’organisation des octets dans DTS3. **Rappel de cours.** Une adresse IPv4 comporte 32 bits. Un préfixe CIDR donne la longueur de la partie réseau. La partie hôte permet de distinguer les adresses d’un même bloc.

### QA.1

> [!INDICATION]
> Écrivez le masque sur 32 bits avec autant de bits à 1 que l’indique le préfixe. Séparez-le en quatre octets avant la conversion.

#### Solution

Le masque /26 comporte 26 bits à 1 suivis de 6 bits à 0. Les 24 premiers bits forment trois octets à 255. Il reste deux bits à 1 dans le dernier octet, qui valent 128 et 64. Le dernier octet, `11000000` en binaire, vaut 192. **On inscrit `255.255.255.192` sur le DRS1.**

### QA.2

> [!INDICATION]
> Combien de bits restent disponibles pour la partie hôte ? Parmi leurs combinaisons, identifiez les deux réservées.

> [!INDICATION]
> Utilisez une adresse du DTS2 pour choisir le bloc et en déduire le premier et le dernier hôte.

#### Solution

Les six bits d’hôte donnent $2^6$ combinaisons. En retirant l’adresse de réseau et l’adresse de diffusion, il reste $2^6-2$ adresses attribuables.

$$
\boxed{N_{\text{hôtes}}=62}
$$

Les six bits disponibles sur le dernier octet fixent la taille du bloc à 64. Une adresse du DTS2 telle que celle de l’automate de traitement d’eau ARM02 a pour dernier octet 7. Elle se trouve donc dans le bloc dont le dernier octet varie de 0 à 63, le premier bloc de `192.20.1.0/24`. **La plage attribuable sur DRS1 va de `192.20.1.1` à `192.20.1.62` incluses.**

> [!METHODE]
> Le premier et le dernier nombre d’un bloc se retrouvent à partir de ses bits d’hôte. Retirez une adresse à chaque extrémité pour obtenir la plage attribuable.

### QA.3

> [!INDICATION]
> Appliquez le masque à l’une des adresses d’API, octet par octet, au moyen d’un ET logique.

#### Solution

Pour une adresse d’API telle que `192.20.1.7` dans DTS2, le dernier octet s’écrit `00000111` en binaire. Son ET logique avec `11000000` donne `00000000`. **On inscrit l’adresse de sous-réseau `192.20.1.0` sur le DRS1.**

### QA.4

> [!INDICATION]
> Reprenez le préfixe du réseau trouvé en A.3. Quelle configuration de la partie hôte représente la dernière adresse du bloc ?

#### Solution

On met à 1 les six bits d’hôte et on conserve les bits de réseau. Le dernier octet vaut alors `00111111` en binaire, soit 63. **On inscrit l’adresse de diffusion `192.20.1.63` sur le DRS1.**

### QA.5

> [!INDICATION]
> Repérez le type Ethernet et localisez le début de l’en-tête IPv4. Cherchez dans cet en-tête deux champs successifs de quatre octets.

> [!INDICATION]
> Convertissez chaque octet séparément, puis recherchez les deux adresses dans le DTS2 pour identifier les équipements.

#### Solution

Le type Ethernet `08 00` indique IPv4. L’en-tête IPv4 qui suit commence par `45 00`. Dans la représentation de DTS3, ses trois premières lignes, de 32 bits chacune, forment les 12 octets qui précèdent le champ d’adresse source. Les quatre octets suivants codent la source, puis les quatre d’après la destination. La seconde adresse est à cheval sur deux lignes de la capture.

En convertissant chaque octet en décimal puis en recherchant les adresses dans le DTS2, on obtient le DRS2 suivant.

| Champ | Octets lus (hexadécimal) | Décimal pointé | Équipement |
|---|---|---|---|
| Source | `C0 14 01 07` | **`192.20.1.7`** | **Automate Traitement d’Eau n°2 – ARM02** |
| Destination | `C0 14 01 19` | **`192.20.1.25`** | **PC Supervision** |

> [!PIEGE]
> L’en-tête Ethernet place l’adresse MAC destination avant la source. L’en-tête IPv4 place l’adresse IP source avant la destination. Vérifiez de quel en-tête proviennent les octets sélectionnés.

### QA.6

> [!INDICATION]
> Découpez les octets de la réponse en suivant les longueurs de champs de DTS3. Contrôlez le nombre d’octets qui suivent le champ Longueur.

> [!INDICATION]
> Pour la température, appliquez le codage particulier indiqué sous « Données associées ».

#### Solution

Après le numéro de transaction `03 12`, les deux octets `00 00` désignent le protocole. Les deux suivants forment le champ longueur. L’identifiant d’unité `01` vient ensuite, suivi du code fonction, de la taille des données et des données elles-mêmes. On obtient le tableau suivant pour le DRS3.

| Champ de DRS3 | Hexadécimal | Décimal |
|---|---|---|
| Numéro de transaction | `0x0312` | **786** |
| Nombre d’octets envoyés après le champ longueur | `0x0005` | **5** |
| Code fonction | `0x03` | **3**, lecture de registres de maintien |
| Nombre d’octets pour la valeur | `0x02` | **2** |
| Température transmise | `19 25` | **25,37 °C** |

Le numéro de transaction se calcule en tenant compte du poids 256 du premier octet. Le second octet `0x12` vaut 18 en décimal.

$$
N_{\mathrm{transaction}}=3\times256+18
$$

Le champ longueur compte les octets `01 03 02 19 25`. Pour la mesure, DTS3 fixe une lecture par octet. On convertit `0x19` en 25 pour les degrés entiers et `0x25` en 37 pour la partie décimale. Le nombre transmis est donc $25{,}37\ ^\circ\mathrm{C}$.

> [!METHODE]
> Vérifiez le champ de longueur puis le compteur de données. Le premier porte sur les octets encore à lire dans le message, le second sur les seuls octets de valeur.

### QA.7

> [!INDICATION]
> Dans le DTS3, suivez l’emplacement du message Modbus-TCP lorsqu’il est transporté par TCP, IP et Ethernet. Associez cette organisation à un choix du DRS4.

#### Solution

**Cocher « Encapsulation » sur le DRS4.** Le message Modbus-TCP est transporté dans un segment TCP, lui-même placé dans un paquet IP puis dans une trame Ethernet.

## Partie B — Comment réguler la température de chauffage de l’air ambiant du centre aquatique ?

La sonde transforme la température en résistance et le pont diviseur transforme cette résistance en tension. **Rappel de cours.** Une commande tout ou rien (TOR) agit à deux niveaux. Avec une hystérésis, l’état courant détermine le seuil auquel la commande suivante change.

### QB.1

> [!INDICATION]
> À partir de l’abscisse demandée du DTS4, montez jusqu’à la courbe puis lisez l’ordonnée sur l’axe des résistances.

#### Solution

On part de $25\ ^\circ\mathrm{C}$ sur l’axe des températures du DTS4 et on suit la verticale jusqu’à la courbe. L’intersection se trouve à hauteur de la graduation $10\,000\ \Omega$. **La résistance de la CTN vaut environ $10\ \mathrm{k\Omega}$.** La pente négative de la courbe correspond au coefficient de température négatif annoncé.

### QB.2

> [!INDICATION]
> Mettez les résistances dans la même unité et utilisez le rapport donné par l’énoncé. Repérez la résistance aux bornes de laquelle la tension est mesurée.

#### Solution

Avec $R_0$ et $R_{\mathrm{CTN}}$ tous deux proches de $10\ \mathrm{k\Omega}$, la résistance totale est d’environ $20\ \mathrm{k\Omega}$. La tension est mesurée aux bornes de $R_0$ et représente donc la moitié de la tension d’alimentation.

$$
V=\frac{R_0}{R_0+R_{\mathrm{CTN}}}\,V_{\mathrm{cc}}
$$

$$
\boxed{V\approx2{,}5\ \mathrm{V}}
$$

Cette tension est dans la plage de 0 à 10 V de l’entrée analogique de la carte.

> [!METHODE]
> Quand les deux résistances du diviseur sont égales, la tension à leurs bornes est identique. La somme de ces deux tensions donne la tension d’alimentation.

### QB.3

> [!INDICATION]
> Déterminez les deux seuils en appliquant les décalages à la consigne centrale. Calculez ensuite la largeur de la bande.

#### Solution

Le DTS5 donne un seuil haut $W_1$ de $26\ ^\circ\mathrm{C}$ et un seuil bas $W_2$ de $24\ ^\circ\mathrm{C}$. La largeur d’hystérésis est l’écart entre les deux seuils.

$$
\Delta W=W_1-W_2
$$

$$
\boxed{\Delta W=2\ ^\circ\mathrm{C}}
$$

### QB.4

> [!INDICATION]
> Sur le DRS5, lisez le sens de chaque axe. Partez de la température initiale et suivez l’évolution jusqu’au premier changement de commande.

> [!INDICATION]
> Sur le graphe temporel, alignez les changements de niveau avec les passages des seuils dans le bon sens. Entre deux changements, conservez la commande.

#### Solution

Sur le cycle du DRS5, $X$ augmente vers le haut et la commande $Y$ augmente vers la gauche. Sur la branche à 100 %, la flèche monte. Au seuil haut, la flèche va vers la droite, de 100 % à 0 %. Sur la branche à 0 %, la température redescend. Au seuil bas, la flèche va vers la gauche, de 0 % à 100 %.

La température initiale est sous le seuil bas, donc le chauffage démarre à 100 %. Les repères `t1` et `t3` correspondent aux passages montants au seuil haut, `t2` et `t4` aux passages descendants au seuil bas. Placez les fronts du tracé sur les quatre traits verticaux du DRS5. Le premier passage montant du seuil bas intervient pendant que le chauffage fonctionne déjà. Le premier maximum de température est atteint après la coupure. Dans les deux cas, le tracé de la commande garde le niveau fixé au dernier basculement.

```text
Y (%)
100 |───────────────────┐       ┌───────┐       ┌───
    |                   │       │       │       │
  0 |                   └───────┘       └───────┘
    +-------------------|-------|-------|-------|---> t (min)
    0                   t1      t2      t3      t4
```

> [!PIEGE]
> Dans la bande d’hystérésis, le graphe admet deux niveaux de commande. Choisissez la branche suivie à partir de l’état précédent. Respectez aussi l’axe de commande du DRS5, orienté vers la gauche.

### QB.5

> [!INDICATION]
> Commencez par le test déjà écrit sur l’état de la commande. Dans chaque branche, repérez le seuil que la température doit franchir pour modifier cet état.

#### Solution

On complète les deux losanges avec $X$ comme grandeur comparée et les rectangles avec les affectations de $Y$. Les branches du DRS6 se lisent ainsi.

| État à l’entrée | Test | Si vrai | Si faux |
|---|---|---|---|
| $Y=1$ | $X<26\ ^\circ\mathrm{C}$ | Affecter 1 à $Y$ | Affecter 0 à $Y$ |
| $Y=0$ | $X<24\ ^\circ\mathrm{C}$ | Affecter 1 à $Y$ | Affecter 0 à $Y$ |

Le chauffage reste dans son état précédent entre les seuils, pour $24\ ^\circ\mathrm{C}\le X<26\ ^\circ\mathrm{C}$. Par exemple, à la température centrale, le chauffage peut être en marche si l’air se réchauffe depuis le seuil bas, ou à l’arrêt si l’air se refroidit depuis le seuil haut.

À $26\ ^\circ\mathrm{C}$, le test de la branche en marche devient faux et coupe le chauffage. Au seuil bas, le second test est strict. Le chauffage à l’arrêt redémarre dès que la valeur mesurée passe sous $24\ ^\circ\mathrm{C}$.

### QB.6

> [!INDICATION]
> Décrivez la montée initiale puis le régime qui s’installe. Comparez les crêtes et les creux aux seuils.

> [!INDICATION]
> Considérez le sens de variation de la température juste après chaque commutation. Reliez-le à l’écart constaté autour de la consigne.

#### Solution

Après un bref palier initial, la température monte jusqu’au premier passage du seuil haut. Ensuite, **elle oscille autour de la consigne de $25\ ^\circ\mathrm{C}$**. À la coupure, la chaleur accumulée et le temps de réponse thermique expliquent que la température continue de monter un moment au-dessus de $26\ ^\circ\mathrm{C}$. À la remise en marche, la température continue un moment à baisser sous $24\ ^\circ\mathrm{C}$.

Les seuils sont espacés de $2\ ^\circ\mathrm{C}$, ce qui évite des commutations rapprochées au voisinage de la consigne. L’écart entre les extrema du cycle dépasse cette largeur. L’écart instantané à la consigne dépasse donc $1\ ^\circ\mathrm{C}$ aux extrema du tracé. L’axe temporel est indicatif. Il permet d’ordonner les événements sans fournir une valeur chiffrée de la période.

> [!METHODE]
> Distinguez la largeur entre seuils, réglée par le programme, de l’écart entre les extrema, qui dépend aussi de la dynamique thermique.

## Bilan

- **Vérifier une exigence.** Associez à la grandeur calculée le seuil, l’unité et les conditions du DT2. Les Q2.6, Q3.3 et Q4.3 illustrent trois comparaisons différentes, une fraction, un couple de critères et un intervalle.
- **Relier surfaces, débits et puissances.** Revoyez la différence entre résistance thermique, coefficient surfacique, déperdition en W·K⁻¹ et puissance en W. Pour les Q3.2, Q4.4 et Q5.2, écrivez les conversions de litres, mètres cubes, secondes et heures avant de diviser.
- **Lire une communication numérique.** Les QA.1 à QA.4 s’appuient sur le rôle des bits d’hôte et sur les deux adresses réservées. Les QA.5 et QA.6 mobilisent le découpage d’une trame et la conversion des octets d’hexadécimal en décimal.
- **Suivre une commande à mémoire.** Pour les QB.4 à QB.6, repérez le seuil actif selon l’état du chauffage. En marche, il se coupe dès que la température atteint 26 °C. À l’arrêt, il redémarre quand la température passe sous 24 °C. Distinguez l’instant de commutation de celui où la température atteint un extremum.

Les données graphiques sont à lire dans le PDF du sujet. Le DRS5 fournit des repères de changement d’état, et le DTS5 donne une allure de la réponse en température autour des seuils.
