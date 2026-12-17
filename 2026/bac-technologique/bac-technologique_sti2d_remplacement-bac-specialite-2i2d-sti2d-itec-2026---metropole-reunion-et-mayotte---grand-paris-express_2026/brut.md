# Bac technologique STI2D — remplacement Bac Spécialité 2I2D/STI2D ITEC 2026 - Métropole, Réunion et Mayotte - Grand Paris Express 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f2aab4c706ba83010db130f2159a471c25a07131#diff-36e8a4a8b0b1f7f5b08b3822364a2fe7d77cf189e13280844749784177bdee15) |

## Présentation du sujet

Cette épreuve de 3 h 30 étudie la ligne 15 Sud du Grand Paris Express et la gare Arcueil-Cachan. La partie commune vaut 14 points et porte sur les transports, l’empreinte carbone du béton, l’éclairage du train et les escaliers mécaniques. La partie spécifique d’innovation technologique et éco-conception vaut 6 points. Elle étudie la fermeture des portes palières et la résistance du vitrage de la façade de quai. Les deux parties sont indépendantes et se traitent sur des copies séparées.

## Partie commune

## Partie 1 — Quel est l’intérêt de la ligne 15 Sud du Grand Paris Express pour les usagers et les riverains ?

### Q1.1

#### Solution

- **Pilier environnemental** — La ligne offre une alternative à la voiture et permet de réduire les émissions de gaz à effet de serre liées aux déplacements.
- **Pilier sociétal** — Le projet facilite l’accès à la santé, à l’enseignement et à la culture grâce à la desserte et aux correspondances.
- **Pilier économique** — Des groupements d’entreprises du territoire réalisent une partie des travaux, ce qui soutient l’activité locale.

### Q1.2

#### Solution

Pour chaque tronçon, l’émission est le produit de la distance parcourue par le facteur d’émission du mode utilisé. Le DT2 donne les résultats suivants par voyageur.

| Mode de transport | Calcul avec les données du DT2 | Émissions (g CO₂e) |
| --- | --- | ---: |
| Métro puis RER | $13\times 3{,}8 + 26\times 6{,}6$ | **221** |
| Bus | $32\times 89$ | **2 848** |
| Voiture | $30\times 134$ | **4 020** |

**La combinaison métro puis RER est la moins carbonée des trois solutions actuelles.**

### Q1.3

#### Solution

Pour un trajet intégralement en métro, on applique le facteur du métro à la distance $d_{15}$ de 33 km.

$$
E_{15} = d_{15}\,f_{\text{métro}}
$$

$$
\boxed{E_{15} = 125{,}4\,\mathrm{g\,CO_2e}\text{ par voyageur}}
$$

L’émission de référence $E_{\text{réf}}$ est de 221 g CO₂e par voyageur (Q1.2).

$$
r = \frac{E_{\text{réf}}-E_{15}}{E_{\text{réf}}}
$$

$$
\boxed{r \approx 43{,}3\,\%}
$$

### Q1.4

#### Solution

Le trajet Arcueil-Cachan–Pont de Sèvres prend 50 min avec la solution actuelle et 10 min 45 s avec la ligne 15 Sud (DT3). La différence donne **un gain de 39 min 15 s par trajet**.

### Q1.5

#### Solution

Les créneaux de pointe sont de 8 h à 10 h et de 17 h à 19 h. Leur durée totale $T_{\mathrm{pointe}}$ est de 240 min. Avec un passage toutes les 2 min dans chaque sens, le nombre de passages comptés par paire de trains est donné par le rapport de cette durée à l’intervalle $\Delta t$.

$$
N_{\mathrm{paires}} = \frac{T_{\mathrm{pointe}}}{\Delta t}
$$

On obtient 120 paires. Chaque paire a une capacité de $2\times 1\,000$ voyageurs, dont 20 % entrent ou sortent de la gare.

$$
N_{\mathrm{pointe}} = 120\times 2\times 1\,000\times 0{,}20
$$

$$
\boxed{N_{\mathrm{pointe}} = 48\,000\text{ voyageurs par jour}}
$$

### Q1.6

#### Solution

$$
N_{\mathrm{jour}} = 48\,000 + 45\,000
$$

$$
\boxed{N_{\mathrm{jour}} = 93\,000\text{ voyageurs par jour}}
$$

L’estimation est inférieure de 2 000 voyageurs à la prévision de 95 000, soit un écart d’environ 2,1 %. **Les deux valeurs sont proches.**

### Q1.7

#### Solution

- **Pour les usagers**, le trajet d’Arcueil-Cachan à Pont de Sèvres est raccourci de 39 min 15 s.
- **Pour les riverains**, la ligne offre une alternative à la voiture qui peut réduire la circulation routière. Sur le trajet Pont de Sèvres–Noisy-Champs, elle représente 125,4 g CO₂e par voyageur, contre 4 020 g CO₂e en voiture.

## Partie 2 — Comment les solutions technologiques envisagées limitent-elles les impacts environnementaux lors de la construction de la gare ?

### Q2.1

#### Solution

Le béton est constitué **d’eau, de ciment, de sable et de graviers**. Le sable et les graviers sont les granulats. Selon le DT6, **le ciment représente 98 % de l’empreinte carbone liée à la fabrication des constituants**.

### Q2.2

#### Solution

D’après le DT7, **la décarbonatation du calcaire lors de la cuisson du clinker** est la principale source et représente environ 60 % des rejets. On réduit la quantité de clinker par tonne de ciment en augmentant la part des ajouts, notamment les laitiers et les cendres. Pour les émissions du chauffage du four, le DT7 indique aussi l’emploi de combustibles alternatifs en substitution d’une partie des combustibles fossiles.

### Q2.3

#### Solution

Les parois moulées ont une surface totale $S$ de 30 000 m² et une épaisseur uniforme $e$ de 122 cm, soit 1,22 m.

$$
V = S\,e
$$

$$
\boxed{V = 36\,600\,\mathrm{m^3}}
$$

### Q2.4

#### Solution

Avec un dosage de 385 kg par mètre cube, on utilise 0,385 tonne de ciment par mètre cube. La masse $m_{\mathrm{c}}$ vaut $36\,600\times 0{,}385$ tonnes. Chaque émission totale est le produit de cette masse par le facteur $f$ du ciment, lu dans le DT7.

$$
E = m_{\mathrm{c}}\,f
$$

| Donnée du DR1 | CEM I | CEM III/A |
| --- | ---: | ---: |
| Masse de ciment (t) | 14 091 | 14 091 |
| Facteur d’émission (kg CO₂e par tonne de ciment) | 866 | 461 |
| Émissions totales (kg CO₂e) | 12 202 806 | 6 495 951 |

L’économie à reporter sur le DR1 se calcule en retranchant les émissions du CEM III/A de celles du CEM I.

$$
\boxed{\Delta E = 5\,706\,855\,\mathrm{kg\,CO_2e}}
$$

### Q2.5

#### Solution

Le dénominateur est l’émission totale du CEM I, qui sert de référence.

$$
r_{\mathrm{ciment}} = \frac{E_{\mathrm{CEM\,I}}-E_{\mathrm{CEM\,III/A}}}{E_{\mathrm{CEM\,I}}}
$$

$$
\boxed{r_{\mathrm{ciment}} \approx 46{,}8\,\%}
$$

### Q2.6

#### Solution

Le changement de ciment réduit de 46,8 % la contribution du ciment. En prenant la part de 98 % du DT6 pour le béton de référence et à empreinte inchangée pour les autres constituants, on estime la baisse sur le béton à $0{,}98\times\frac{866-461}{866}$, soit environ 45,8 %. **L’exigence d’au moins 40 % de réduction est satisfaite pour le béton des parois moulées dans cette estimation.**

## Partie 3 — Comment réduire l’énergie consommée par l’éclairage d’un train ?

### Q3.1

#### Solution

Le DT5 donne une puissance linéique de 8 W/m pour les éclairages latéraux et des puissances unitaires de 25 W et 5 W pour les éclairages centraux et les seuils.

| Puissance pour une voiture (DR2) | Latéraux | Centraux | Seuils de porte |
| --- | ---: | ---: | ---: |
| Calcul | $2\times 18\times 8$ | $3\times 25$ | $6\times 5$ |
| Résultat (W) | **288** | **75** | **30** |

### Q3.2

#### Solution

Le train est constitué de six voitures. On multiplie les puissances par six en appliquant l’approximation de l’énoncé pour les seuils.

| Éclairage du train (DR2) | Latéraux | Centraux | Seuils de porte |
| --- | ---: | ---: | --- |
| Puissance retenue (W) | **1 728** | **450** | Négligeable |

$$
\boxed{P_{\text{latéraux}+\text{centraux}} = 2\,178\,\mathrm{W}}
$$

### Q3.3

#### Solution

Pour ce calcul, la puissance imposée par l’énoncé est de 2,150 kW. Les 19 h 45 min correspondent à 19,75 h.

$$
E_{\mathrm{permanent}} = P\,\Delta t
$$

$$
\boxed{E_{\mathrm{permanent}} \approx 42{,}46\,\mathrm{kWh}\text{ par jour}}
$$

### Q3.4

#### Solution

Le premier test du DR3 est prioritaire. Pendant la plage de service, inscrire les valeurs suivantes dans les cases de commande. Pour les créneaux horaires, l’heure de début est incluse et l’heure de fin est exclue.

| Condition testée dans le DR3 | Latéraux | Centraux | Seuils de porte |
| --- | :---: | :---: | :---: |
| Train en gare et portes ouvertes | 3 | 3 | 3 |
| Sinon, de 5 h 30 à 6 h ou de 21 h à 1 h 15 le lendemain | **1** | **1** | **0** |
| Sinon, de 6 h à 9 h, de 12 h à 15 h ou de 18 h à 21 h | **2** | **2** | **0** |
| Sinon, de 9 h à 12 h ou de 15 h à 18 h | **3** | **3** | **0** |

### Q3.5

#### Solution

On utilise les créneaux du cycle horaire. De 21 h à 1 h 15 le lendemain, il s’écoule 4 h 15 min. Les autres créneaux se lisent directement sur le graphe. L’énergie d’un niveau est le produit de sa puissance en kW par sa durée en heures.

$$
E_i = P_i\,\Delta t_i
$$

| Ligne du DR4 | Niveau 1 | Niveau 2 | Niveau 3 |
| --- | ---: | ---: | ---: |
| Puissance absorbée (kW) | 1,2255 | 1,634 | 2,150 |
| Durée (h) | **4,75** | **9** | **6** |
| Énergie consommée (kWh, au centième) | **5,82** | **14,71** | **12,90** |

### Q3.6

#### Solution

$$
E_{\mathrm{cycle}} = E_1 + E_2 + E_3
$$

$$
\boxed{E_{\mathrm{cycle}} \approx 33{,}43\,\mathrm{kWh}\text{ par jour}}
$$

### Q3.7

#### Solution

L’économie est la différence entre la marche à pleine puissance et le cycle horaire.

$$
\Delta E = E_{\mathrm{permanent}} - E_{\mathrm{cycle}}
$$

$$
r_E = \frac{\Delta E}{E_{\mathrm{permanent}}}
$$

Avec les valeurs avant arrondi, **le cycle horaire économise environ 9,04 kWh par jour et par train, soit 21,3 % de l’énergie d’éclairage**. La durée des passages forcés au niveau 3 à l’ouverture des portes serait nécessaire pour évaluer leur effet sur ce bilan.

## Partie 4 — Comment réduire la consommation énergétique des escaliers mécaniques permettant d’accéder aux quais ?

### Q4.1

#### Solution

| Bloc du diagramme DR5 | Fonction |
| --- | --- |
| Coffret d’alimentation électrique et protections | **Alimenter** |
| Variateur de vitesse | **Distribuer** |
| Moteur asynchrone | **Convertir** |
| Réducteur | **Adapter** |
| Transmissions par chaînes | **Transmettre** |

### Q4.2

#### Solution

| Liaison repérée sur le DR5 | Type d’énergie |
| --- | --- |
| Variateur → moteur | **Électrique** |
| Moteur → frein | **Mécanique de rotation** |
| Frein → réducteur | **Mécanique de rotation** |
| Réducteur → transmissions par chaînes | **Mécanique de rotation** |
| Transmissions par chaînes → marches | **Mécanique de translation** |

### Q4.3

#### Solution

La partie inclinée est l’hypoténuse du triangle dont la hauteur est $H$. Avec un angle de 30° et une hauteur de 7,4 m, on obtient la longueur $L_1$.

$$
L_1 = \frac{H}{\sin 30^\circ}
$$

$$
\boxed{L_1 = 14{,}8\,\mathrm{m}}
$$

Avec la vitesse $v$ de 0,5 m/s, le temps de parcours sur cette partie vaut alors

$$
t = \frac{L_1}{v}
$$

$$
\boxed{t = 29{,}6\,\mathrm{s}}
$$

### Q4.4

#### Solution

Le DT8 indique **30 s** entre le rez-de-chaussée et le niveau −1 pour l’escalier considéré. Le résultat de 29,6 s s’arrondit à cette valeur.

### Q4.5

#### Solution

La puissance moyenne d’un escalier est de 12 kW pendant les 4 h de pointe du DT4.

$$
E_{\mathrm{pointe}} = P_{\mathrm{moy}}\,T_{\mathrm{pointe}}
$$

$$
\boxed{E_{\mathrm{pointe}} = 48\,\mathrm{kWh}\text{ par jour et par escalier}}
$$

### Q4.6

#### Solution

**Un escalier absorbe 52 kWh aux heures normales, soit 4 kWh de plus que les 48 kWh aux heures de pointe.** Les heures normales durent 15 h 45 min sur la journée de service, contre 4 h de pointe. Leur puissance moyenne est donc plus faible, environ 3,30 kW contre 12 kW.

**Un détecteur de présence peut commander une vitesse réduite en l’absence de voyageurs et rétablir la vitesse nominale à leur approche.**

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment optimiser le temps d’échange voyageur en garantissant la sécurité des usagers ?

### QA.1

#### Solution

Le vantail est modélisé par un parallélépipède entièrement en verre, de largeur $l$, de hauteur $h$ et d’épaisseur $e$.

$$
m = \rho_{\mathrm{verre}}\,l\,h\,e
$$

$$
m = 2\,500\times 0{,}900\times 2{,}200\times 0{,}020\,\mathrm{kg}
$$

$$
\boxed{m = 99\,\mathrm{kg}}
$$

### QA.2

#### Solution

Les deux vantaux identiques suivent le même profil de vitesse et se partagent la limite de 20 J.

$$
E_{\mathrm{c,max,1}} = \frac{E_{\mathrm{c,max,2\ vantaux}}}{2}
$$

$$
\boxed{E_{\mathrm{c,max,1}} = 10\,\mathrm{J}}
$$

### QA.3

#### Solution

Pour la masse de calcul de 100 kg, la relation $E_{\mathrm c}=\frac12 mv^2$ donne la vitesse maximale admissible.

$$
v_{\max} = \sqrt{\frac{2E_{\mathrm{c,max,1}}}{m}}
$$

$$
\boxed{v_{\max} \approx 0{,}447\,\mathrm{m\,s^{-1}}}
$$

### QA.4

#### Solution

Le DTS1 montre un mouvement **uniformément accéléré** en phase 1, **à vitesse constante** en phase 2 et **uniformément décéléré jusqu’à l’arrêt** en phase 3.

### QA.5

#### Solution

Sur le graphe de vitesse du DTS1, la phase 1 va du départ à la première verticale en pointillés, à l’abscisse 0,5 s. **Elle dure 0,5 s.**

### QA.6

#### Solution

Le premier palier du graphe d’accélération du DTS1 donne **une accélération constante de $+0{,}8\,\mathrm{m\,s^{-2}}$** dans le sens de fermeture.

### QA.7

#### Solution

Le vantail démarre au repos. En phase 1, l’accélération est constante pendant $\Delta t_1$.

$$
v_1 = a_1\,\Delta t_1
$$

$$
\boxed{v_1 = 0{,}40\,\mathrm{m\,s^{-1}}}
$$

Cette vitesse est inférieure à la vitesse admissible de 0,447 m/s. À cette vitesse, les deux vantaux ont ensemble une énergie cinétique de 16 J, inférieure à 20 J. **Le critère de sécurité relatif à l’énergie cinétique est respecté.**

### QA.8

#### Solution

La phase 2 couvre la course totale, diminuée des 0,10 m de la phase 1 et des 0,10 m de la phase 3.

$$
d_2 = d_{\mathrm{tot}} - d_1 - d_3
$$

$$
\boxed{d_2 = 0{,}70\,\mathrm{m}}
$$

Le vantail conserve la vitesse $v_1$ atteinte en fin de phase 1.

$$
\Delta t_2 = \frac{d_2}{v_1}
$$

$$
\boxed{\Delta t_2 = 1{,}75\,\mathrm{s}}
$$

### QA.9

#### Solution

$$
t_{\mathrm{fermeture}} = \Delta t_1 + \Delta t_2 + \Delta t_3
$$

$$
\boxed{t_{\mathrm{fermeture}} = 2{,}75\,\mathrm{s}}
$$

**Le temps obtenu appartient à l’intervalle attendu de 2,50 s à 3,50 s.**

### QA.10

#### Solution

**Le profil étudié ferme la porte en 2,75 s, dans la tolérance et 0,25 s sous la cible de 3 s.** Son énergie cinétique maximale de 16 J pour les deux vantaux respecte le seuil de 20 J fixé par la norme citée dans le sujet.

La fermeture dure 0,25 s de plus que le minimum admis de 2,50 s. Les rampes du DTS1 imposent de parcourir les 0,70 m du palier à 0,40 m/s. Pour fermer plus vite, il faudrait donc modifier ces rampes.

## Partie B — Comment choisir le type de verre des panneaux de la façade de quai et vérifier leur déformation en cas de poussée d’une foule de voyageurs ?

### QB.1

#### Solution

D’après la grille du DTS3, **le verre feuilleté** offre la meilleure combinaison. Il obtient « ++ » en résistance au vandalisme, à l’effraction et à la flexion, ainsi qu’en prévention des coupures lors de la casse. Il obtient « + » pour la protection incendie.

### QB.2

#### Solution

Dans le tableau DTS2, les quais de gare relèvent de la **catégorie C5**, qui correspond aux espaces susceptibles d’accueillir des foules importantes. La charge linéique horizontale associée est **$q=3{,}0\,\mathrm{kN\,m^{-1}}$**.

### QB.3

#### Solution

On applique cette charge linéique horizontale à la largeur $b$ du panneau, soit 0,570 m, avec $q$ en newtons par mètre.

$$
F_{\mathrm{foule}} = q\,b
$$

$$
\boxed{F_{\mathrm{foule}} = 1\,710\,\mathrm{N}}
$$

### QB.4

#### Solution

Le 99.1 comporte deux feuilles de verre de 9 mm et un intercalaire. L’épaisseur des feuilles seules demandée vaut

$$
\boxed{e = 18\,\mathrm{mm}}
$$

### QB.5

#### Solution

Le maximum de l’échelle de déplacement du DTS5 est **8,69 mm**, atteint en partie haute du panneau. Cette valeur est inférieure à **10 mm**. **Le critère de déplacement est satisfait.**

### QB.6

#### Solution

Le maximum de l’échelle de contrainte de Von Mises du DTS5 est **6,036 MPa**.

### QB.7

#### Solution

On rapporte la résistance à la flexion du verre, 120 MPa, à la contrainte maximale de la simulation.

$$
s = \frac{R_{\mathrm{flexion}}}{\sigma_{\max}}
$$

$$
\boxed{s \approx 19{,}9}
$$

**Le coefficient de sécurité est supérieur à 1 et le déplacement reste dans la limite fixée.** Le matériau et l’épaisseur conviennent au cas de charge modélisé.

## Bilan

Sur le trajet étudié, la ligne 15 Sud réduit de 43,3 % les émissions par voyageur par rapport au trajet actuel en métro et RER. Le CEM III/A permet de satisfaire l’objectif de réduction de l’empreinte carbone du béton des parois moulées. Le cycle d’éclairage réduit de 21,3 % la consommation dans le calcul du DR4. La détection de présence permet de moduler le fonctionnement des escaliers aux heures normales.

Le profil de fermeture des vantaux satisfait les limites de durée et d’énergie cinétique. Pour la poussée de foule simulée, le vitrage feuilleté de 18 mm satisfait les critères de déplacement et de résistance du sujet.
