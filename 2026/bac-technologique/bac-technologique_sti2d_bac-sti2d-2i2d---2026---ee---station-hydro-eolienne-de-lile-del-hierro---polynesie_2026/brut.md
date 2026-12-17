# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - EE - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/50c21bde3bf2f1499629450501b5cd3904a5a633#diff-35d33deb77ec0208c1277508605b72e1fe6cce9c5cf9b26a5647533334c34285) |

## Présentation du sujet

L’épreuve de spécialité de la session 2026 dure 3 h 30. La partie commune (14 points) étudie le stockage d’eau et d’énergie, le bilan environnemental, l’apport des véhicules électriques au réseau et la supervision du parc. La partie spécifique Énergies et environnement (6 points) porte sur le choix des turbines et des pompes puis sur la réversibilité de la chaîne de puissance d’un véhicule électrique. Les deux parties sont indépendantes et se traitent sur des copies séparées.

## Partie commune (14 points)

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

### Q1.1

#### Solution

| Pilier | Exigence du DT1 | Argument |
| --- | --- | --- |
| Environnemental | **1.1** | Diminuer les émissions de CO₂ associées à la production d’électricité. |
| Sociétal | **1.2** | Mettre de l’eau douce à disposition en altitude pour irriguer les terres agricoles de l’île. |
| Économique | **1.4** | Réduire les coûts de transport du diesel vers l’île. |

### Q1.2

#### Solution

Le DT2 indique un volume prévu de **$556\,000\ \mathrm{m^3}$** pour le réservoir supérieur. L’exigence 1.2.1 du DT1 fixe le besoin annuel de l’agriculture à $350\,000\ \mathrm{m^3}$. Le volume prévu dépasse ce besoin de $206\,000\ \mathrm{m^3}$.

### Q1.3

#### Solution

Dans le modèle d’un réservoir parallélépipédique de longueur $L$, de largeur $\ell$ et de profondeur $d$, le volume vaut

$$V_{\mathrm{Sup}} = L\ell d$$

Le DT3 donne $L = 264{,}19\ \mathrm{m}$ et $\ell = 113{,}78\ \mathrm{m}$. Avec une profondeur de $12\ \mathrm{m}$, on obtient

$$V_{\mathrm{Sup}} = 264{,}19\times113{,}78\times12\ \mathrm{m^3}$$

$$\boxed{V_{\mathrm{Sup}} \approx 3{,}61\times10^5\ \mathrm{m^3}}$$

**Le volume estimé dépasse le besoin agricole de $350\,000\ \mathrm{m^3}$ d’environ $11\,000\ \mathrm{m^3}$. L’exigence est respectée avec ce modèle.**

## Partie 2 — La centrale hydroélectrique de la station répond-t-elle aux appels de puissance électrique de l’île ?

### Q2.1

#### Solution

Dans le DR1, on place les éléments ci-dessous de gauche à droite.

| Fonction | Constituant | Énergie en sortie |
| --- | --- | --- |
| Stocker / alimenter | Réservoir supérieur | Potentielle de pesanteur |
| Distribuer | Conduite forcée | Hydraulique |
| Convertir | Turbine | Mécanique de rotation |
| Convertir | Alternateur | Électrique |
| Transmettre | Réseau électrique | Électrique vers les usagers |

### Q2.2

#### Solution

Les altitudes des réservoirs supérieur et inférieur lues sur le DT2 sont de $714\ \mathrm{m}$ et $54\ \mathrm{m}$. La hauteur de chute vaut

$$h = z_{\mathrm{sup}} - z_{\mathrm{inf}}$$

$$\boxed{h = 660\ \mathrm{m}}$$

Le volume d’eau turbinable est limité par le réservoir inférieur, de capacité $V_{\mathrm{inf}} = 150\,000\ \mathrm{m^3}$. Avec $m = \rho V_{\mathrm{inf}}$, on obtient

$$W_{p,\mathrm{max}} = \rho V_{\mathrm{inf}} g h$$

$$W_{p,\mathrm{max}} = 9{,}7119\times10^{11}\ \mathrm{J}$$

Un mégawattheure vaut $3{,}6\times10^9\ \mathrm{J}$, d’où

$$\boxed{W_{p,\mathrm{max}} \approx 269{,}8\ \mathrm{MWh}}$$

### Q2.3

#### Solution

Le rendement de turbinage vaut $\eta = 0{,}85$. L’énergie électrique restituée est donc

$$W_{e,\mathrm{max}} = \eta W_{p,\mathrm{max}}$$

$$\boxed{W_{e,\mathrm{max}} \approx 229{,}3\ \mathrm{MWh}}$$

### Q2.4

#### Solution

Sur une année de 365 jours, la consommation moyenne par jour s’obtient en divisant la consommation annuelle de $42\,000\ \mathrm{MWh}$ par le nombre de jours $n_j$.

$$W_{\mathrm{jour}} = \frac{W_{\mathrm{an}}}{n_j}$$

$$\boxed{W_{\mathrm{jour}} \approx 115\ \mathrm{MWh}}$$

Les $230\ \mathrm{MWh}$ restituables représentent **environ deux jours de consommation moyenne** si le stockage est plein et que la STEP couvre seule la demande.

### Q2.5

#### Solution

Le DT2 indique quatre turbines de puissance unitaire $P_u = 2{,}83\ \mathrm{MW}$.

$$P_{\mathrm{max}} = 4P_u$$

$$\boxed{P_{\mathrm{max}} = 11{,}32\ \mathrm{MW}}$$

Cette puissance dépasse la pointe de $7{,}5\ \mathrm{MW}$. **La STEP peut satisfaire l’appel de puissance maximal tant qu’elle dispose de suffisamment d’eau pour turbiner.**

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

### Q3.1

#### Solution

Les points extrêmes du DT4, lus séparément pour chaque année, donnent les mois suivants.

| Année | Plus forte production éolienne | Plus faible production éolienne |
| --- | --- | --- |
| 2023 | **Août** | **Octobre** |
| 2024 | **Août** | **Novembre** |

### Q3.2

#### Solution

Dans le bilan du DT5, la part renouvelable en pourcentage est le rapport entre la production éolienne $W_{\text{éol}}$ et la production totale $W_{\mathrm{tot}}$, multiplié par 100.

$$r_{\%} = 100\frac{W_{\text{éol}}}{W_{\mathrm{tot}}}$$

| Période du DR2 | Production totale (MWh) | Production éolienne (MWh) | Part renouvelable (%) |
| --- | ---: | ---: | ---: |
| Juillet 2024 | 6 119 | 4 911 | **80,26** |
| Décembre 2024 | 4 560 | 1 921 | **42,13** |
| Année 2024 | 63 677 | 31 845 | **50,01** |

L’exigence 1.3.1 demande 80 % d’énergies renouvelables tout au long de l’année. Le seuil est atteint en juillet. **La valeur de décembre et le bilan annuel montrent que l’exigence n’est pas satisfaite.**

### Q3.3

#### Solution

Le DT6 donne **$956\ \mathrm{g\,CO_2e/kWh}$ pour le diesel** et **$13\ \mathrm{g\,CO_2e/kWh}$ pour l’éolien**. Le DT5 indique $31\,832\ \mathrm{MWh}$ de production diesel et $31\,845\ \mathrm{MWh}$ de production éolienne.

Avec les énergies $W_i$ en mégawattheures et les intensités $I_i$ en grammes par kilowattheure, le facteur $10^{-3}$ convertit le résultat en tonnes.

$$M_{2024} = 10^{-3}\left(W_{\mathrm{diesel}} I_{\mathrm{diesel}} + W_{\text{éol}} I_{\text{éol}}\right)$$

$$M_{2024} = 10^{-3}\left(31\,832\times956 + 31\,845\times13\right)\ \mathrm{t\,CO_2e}$$

$$\boxed{M_{2024} \approx 30\,845\ \mathrm{t\,CO_2e}}$$

### Q3.4

#### Solution

Pour une année 2024 entièrement au diesel, on conserve la production totale du DT5, soit $63\,677\ \mathrm{MWh}$.

$$M_{\mathrm{tout\ diesel}} = 10^{-3}W_{\mathrm{tot}}I_{\mathrm{diesel}}$$

$$M_{\mathrm{tout\ diesel}} \approx 60\,875\ \mathrm{t\,CO_2e}$$

L’économie d’émissions est la différence entre les deux bilans.

$$\Delta M = M_{\mathrm{tout\ diesel}} - M_{2024}$$

$$\boxed{\Delta M \approx 30\,030\ \mathrm{t\,CO_2e}}$$

**Le gain dépasse $17\,500$ tonnes, ce qui valide l’exigence 1.1.1.**

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

### Q4.1

#### Solution

Une pente de 5 % correspond à $\tan\alpha = 0{,}05$.

$$\alpha = \arctan(0{,}05)$$

On obtient un angle d’environ $2{,}86^\circ$. Avec $m = 1\,500\ \mathrm{kg}$ et $g = 9{,}81\ \mathrm{m\,s^{-2}}$, la composante du poids qui s’oppose à la montée a pour valeur

$$P_x = mg\sin\alpha$$

$$\boxed{P_x \approx 735\ \mathrm{N}}$$

En ajoutant les résistances au roulement ($178\ \mathrm{N}$) et à la traînée ($55{,}5\ \mathrm{N}$), on obtient

$$F_{\mathrm{motrice}} = F_{\text{traînée}} + F_{\mathrm{roulement}} + P_x$$

$$\boxed{F_{\mathrm{motrice}} \approx 968\ \mathrm{N}}$$

### Q4.2

#### Solution

Avec la valeur de $F = 1\,000\ \mathrm{N}$ imposée pour cette question et la vitesse $v = 40/3{,}6\ \mathrm{m\,s^{-1}}$, la puissance mécanique vaut

$$P = Fv$$

$$\boxed{P \approx 11{,}1\ \mathrm{kW}}$$

Le rendement global batterie–roues est de 0,80. Dans le modèle de l’énoncé, la puissance électrique à fournir à la chaîne de traction est donc

$$P_e = \frac{P}{\eta}$$

$$\boxed{P_e \approx 13{,}9\ \mathrm{kW}}$$

### Q4.3

#### Solution

Sur le trajet aller, la puissance électrique moyenne mesurée est de $14\ \mathrm{kW}$.

$$W_{\mathrm{aller}} = P_{e,\mathrm{moy}}t_{\mathrm{aller}}$$

$$W_{\mathrm{aller}} = 14\times\frac{25}{60}\ \mathrm{kWh}$$

$$\boxed{W_{\mathrm{aller}} \approx 5{,}83\ \mathrm{kWh}}$$

Le retour consomme 65 % de l’énergie de l’aller.

$$W_{\mathrm{retour}} = 0{,}65\,W_{\mathrm{aller}}$$

$$\boxed{W_{\mathrm{retour}} \approx 3{,}79\ \mathrm{kWh}}$$

En partant d’une batterie pleine, l’énergie totale prélevable est limitée à 80 % de sa capacité $W_{\mathrm{bat}}$ de $41\ \mathrm{kWh}$. Le solde disponible pour le réseau après les deux trajets vaut

$$W_{\mathrm{rest}} = 0{,}80\,W_{\mathrm{bat}} - W_{\mathrm{aller}} - W_{\mathrm{retour}}$$

$$\boxed{W_{\mathrm{rest}} \approx 23{,}2\ \mathrm{kWh}}$$

### Q4.4

#### Solution

Deux jours supplémentaires représentent $48\ \mathrm{h}$. Avec une puissance moyenne $P_{\mathrm{moy}} = 5\,200\ \mathrm{kW}$, il faut fournir

$$W_{\mathrm{supp}} = P_{\mathrm{moy}}\Delta t$$

$$\boxed{W_{\mathrm{supp}} = 249\,600\ \mathrm{kWh}}$$

Chaque voiture pouvant fournir $W_{\mathrm{V2G}} = 23\ \mathrm{kWh}$, le nombre minimal de véhicules est l’entier supérieur ou égal au quotient.

$$n_{\mathrm{voitures}} = \left\lceil\frac{W_{\mathrm{supp}}}{W_{\mathrm{V2G}}}\right\rceil$$

$$\boxed{n_{\mathrm{voitures}} = 10\,853}$$

Pour une population de $11\,000$ personnes, cela représente presque un véhicule V2G mobilisable par habitant. **Le V2G peut apporter un appoint. Couvrir à lui seul ces deux jours paraît peu réaliste à l’échelle de l’île.**

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

### Q5.1

#### Solution

Le DT8 porte deux adresses IPv4 pour l’éolienne 5. Celle de son interface sur le réseau exploitant est **172.16.32.25/20**.

### Q5.2

#### Solution

Après réservation des adresses de réseau et de diffusion, onze bits d’hôte permettent d’adresser $2^{11}-2 = 2\,046$ machines et douze bits en permettent $2^{12}-2 = 4\,094$. Pour accueillir les $2\,500$ machines prévues par l’exigence 1.5.1 du DT1, le préfixe le plus long possible est donc de $32-12 = 20$ bits.

Le réseau exploitant est 172.16.32.0/20 sur le DT8. Le masque comporte vingt bits à 1 suivis de douze bits à 0. Les deux premiers octets valent 255 et le troisième est 11110000 en binaire, soit 240. Le quatrième est nul. On retrouve le masque **255.255.240.0**.

L’adresse de diffusion a ses douze bits hôte à 1. Les adresses utilisables se trouvent entre l’adresse de réseau et celle de diffusion.

| Adresse recherchée | Valeur |
| --- | --- |
| Première machine | **172.16.32.1** |
| Dernière machine | **172.16.47.254** |
| Diffusion (broadcast) | **172.16.47.255** |

### Q5.3

#### Solution

Un préfixe de 20 bits laisse 12 bits pour la partie hôte. Deux adresses sont réservées, l’adresse du réseau et celle de diffusion.

$$n_{\text{hôtes}} = 2^{32-20} - 2$$

$$\boxed{n_{\text{hôtes}} = 4\,094}$$

**La capacité d’adressage permet de connecter les $2\,500$ machines prévues au maximum par l’exigence 1.5.1.**

### Q5.4

#### Solution

La conversion de l’octet en base dix donne

$$n = 2^6 + 2^5 + 2^2 + 2^1 + 2^0$$

$$\boxed{n = 103}$$

Sur le DT9, la droite passe par l’origine et atteint $100\ ^\circ\mathrm{C}$ pour le code 200. La température correspondant au code $n$ vaut

$$T = \frac{100}{200}\,n\ ^\circ\mathrm{C}$$

$$\boxed{T = 51{,}5\ ^\circ\mathrm{C}}$$

**La température reste sous le seuil de $80\ ^\circ\mathrm{C}$. Elle ne déclenche pas d’alerte d’échauffement.**

## Partie spécifique (6 points) — Énergies et environnement

## Partie A — Comment valider les solutions techniques en turbinage et en pompage de la centrale hydroélectrique ?

### QA.1

#### Solution

D’après le DTS1, les valeurs unitaires sont

$$\boxed{Q_t = 0{,}50\ \mathrm{m^3\,s^{-1}}}$$

$$\boxed{P = 2{,}83\ \mathrm{MW}}$$

Sur le DRS1, tracer la verticale de hauteur de chute $H = 660\ \mathrm{m}$ et l’horizontale de débit $Q = 0{,}50\ \mathrm{m^3\,s^{-1}}$. Leur intersection est dans la zone des **turbines Pelton**.

### QA.2

#### Solution

Le DTS1 indique **quatre turbines**. La puissance totale installée est

$$P_{\text{installée}} = n_{\mathrm{turbines}}P$$

$$\boxed{P_{\text{installée}} = 11{,}32\ \mathrm{MW}}$$

**Les quatre turbines permettent de couvrir la demande de $7{,}5\ \mathrm{MW}$.**

### QA.3

#### Solution

Le DTS1 donne les débits pompés unitaires sous la forme maximum puis minimum.

$$\boxed{Q_{p,\mathrm{min}} = 0{,}138\ \mathrm{m^3\,s^{-1}}}$$

$$\boxed{Q_{p,\mathrm{max}} = 0{,}46\ \mathrm{m^3\,s^{-1}}}$$

Sur le DRS2, tracer l’horizontale de hauteur manométrique $H_m = 660\ \mathrm{mCE}$ et les deux verticales aux débits lus. Les deux points obtenus appartiennent au domaine des **pompes centrifuges**.

### QA.4

#### Solution

La part affectée au pompage est le solde de 40 % de la puissance éolienne disponible.

$$P_e = 0{,}40\,P_{\text{éol}}$$

$$\boxed{P_e = 4{,}60\ \mathrm{MW}}$$

### QA.5

#### Solution

La somme des puissances nominales des huit pompes vaut

$$P_{\mathrm{nom,tot}} = 6P_{\mathrm{petite}} + 2P_{\mathrm{grande}}$$

$$\boxed{P_{\mathrm{nom,tot}} = 6{,}0\ \mathrm{MW}}$$

Le rendement de l’ensemble moteur-pompe indiqué dans le DTS1 vaut **0,72**. Si les $6{,}0\ \mathrm{MW}$ représentent la puissance électrique nominale absorbée, les $4{,}60\ \mathrm{MW}$ disponibles sont déjà insuffisants. Si les $6{,}0\ \mathrm{MW}$ représentent une puissance utile en sortie de l’ensemble, il faudrait fournir en entrée

$$P_{\mathrm{abs}} = \frac{P_{\mathrm{utile}}}{\eta}$$

$$P_{\mathrm{abs}} \approx 8{,}33\ \mathrm{MW}$$

**Dans les deux cas, le solde éolien ne permet pas d’alimenter simultanément les huit pompes à leur régime nominal.**

## Partie B — Comment caractériser la réversibilité de la chaîne de puissance d’un véhicule électrique lors d’un trajet urbain tout en évitant une décharge profonde de sa batterie ?

### QB.1

#### Solution

Sur le DRS3, les blocs et leurs puissances de sortie se placent dans l’ordre suivant.

| Fonction (composant) | Puissance en sortie |
| --- | --- |
| **Alimenter** (batterie haute tension) | Électrique |
| **Moduler** (variateur électronique de puissance) | Électrique modulée |
| **Convertir** (moteur électrique) | Mécanique de rotation |
| **Adapter** (réducteur) | Mécanique de rotation adaptée |

### QB.2

#### Solution

| Puissance | Grandeur d’effort | Grandeur de flux |
| --- | --- | --- |
| Électrique | Tension $U_{\mathrm{bat}}$ (V) | Courant $I_{\mathrm{bat}}$ (A) |
| Électrique modulée | Tension en sortie du variateur (V) | Courant en sortie du variateur (A) |
| Mécanique de rotation | Couple moteur $C$ (N·m) | Vitesse angulaire moteur $\Omega$ (rad·s⁻¹) |
| Mécanique de rotation adaptée | Couple en sortie du réducteur (N·m) | Vitesse angulaire en sortie du réducteur (rad·s⁻¹) |

### QB.3

#### Solution

Sur la courbe de $I_{\mathrm{bat}}$ du DTS2, les deux pics principaux atteignent **environ $65\ \mathrm{A}$ vers $13{,}5\ \mathrm{s}$** et **$175\ \mathrm{A}$ vers $28{,}5\ \mathrm{s}$**. Ils coïncident avec les deux phases d’accélération, qui commencent respectivement à 10 et à 25 s.

### QB.4

#### Solution

Sur le DTS2, la charge passe d’environ $Q_0 = 123{,}53\ \mathrm{Ah}$ au départ à $Q_f = 123{,}11\ \mathrm{Ah}$ en fin de cycle. La décharge nette estimée est

$$\Delta Q = Q_0 - Q_f$$

$$\Delta Q \approx 0{,}42\ \mathrm{Ah}$$

En prenant la charge initiale comme référence, le taux de décharge en fin de trajet est

$$\mathrm{DoD}_{\mathrm{trajet}} = \frac{\Delta Q}{Q_0}$$

$$\boxed{\mathrm{DoD}_{\mathrm{trajet}} \approx 0{,}34\,\%}$$

Avec une batterie initialement pleine et des trajets identiques sans recharge externe, le bilan en fin de trajet impose d’arrondir le quotient à l’entier inférieur.

$$n_{\mathrm{fin}} = \left\lfloor\frac{0{,}80Q_0}{\Delta Q}\right\rfloor$$

soit **environ 235 trajets** pour cette lecture graphique. Pour respecter le seuil à chaque instant, on tient aussi compte du minimum de charge en cours de trajet, lu à environ $122{,}91\ \mathrm{Ah}$. La baisse maximale sur un cycle vaut alors $\Delta Q_{\mathrm{pic}}\approx0{,}62\ \mathrm{Ah}$.

$$n_{\mathrm{cycle}} = 1+\left\lfloor\frac{0{,}80Q_0-\Delta Q_{\mathrm{pic}}}{\Delta Q}\right\rfloor$$

Cela donne **environ 234 trajets** si la limite est vérifiée pendant tout le dernier cycle. Ces estimations dépendent de la précision de lecture de la courbe.

### QB.5

#### Solution

Lire $N$ sur la courbe de vitesse du moteur du DTS2 aux temps du tableau. La vitesse angulaire puis la puissance mécanique en kilowatts se calculent par

$$\Omega = \frac{2\pi N}{60}$$

$$P_{\text{méca}} = \frac{C\Omega}{1\,000}$$

Le DRS4 complété est donné ci-dessous. Les valeurs des points 1 et 3 sont celles déjà inscrites sur le document réponse.

| Point | Temps (s) | $C$ (N·m) | $N$ (tr·min⁻¹) | $\Omega$ (rad·s⁻¹) | $P_{\text{méca}}$ (kW) | Signe |
| --- | ---: | ---: | ---: | ---: | ---: | :---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 12,5 | 162 | 800 | 83 | 13,4 | + |
| 2 | 20 | 12,5 | ≈ 1 400 | ≈ 147 | ≈ 1,8 | + |
| 3 | 28 | 190 | 2 300 | 240 | 45,6 | + |
| 4 | 30 | 78 | ≈ 3 200 | ≈ 335 | ≈ 26,1 | + |
| 5 | 45 | 19 | ≈ 5 000 | ≈ 524 | ≈ 9,9 | + |
| 6 | 55 | 0 | ≈ 4 850 | ≈ 508 | 0 | 0 |
| 7 | 70 | −17 | ≈ 3 600 | ≈ 377 | ≈ −6,4 | − |
| 8 | 80 | −54 | ≈ 2 000 | ≈ 209 | ≈ −11,3 | − |

### QB.6

#### Solution

Sur le DRS4, le couple se lit en abscisse et la vitesse angulaire en ordonnée. Reporter les coordonnées des points 0, 2, 4, 5, 6, 7 et 8 données par le tableau de QB.5.

| Position sur le DRS4 | Points | Mode selon le DTS3 |
| --- | --- | --- |
| Au-dessus de l’axe horizontal, à droite de l’axe vertical | 1, 2, 3, 4 et 5 | **Quadrant 1**, moteur en marche avant |
| Au-dessus de l’axe horizontal, à gauche de l’axe vertical | 7 et 8 | **Quadrant 4**, générateur en marche avant |
| Origine puis demi-axe vertical positif | 0 puis 6 | Puissance mécanique nulle |

Les quadrants sont nommés d’après les signes de $C$ et de $\Omega$ du DTS3. Les axes du DRS4 sont intervertis par rapport au DTS3.

### QB.7

#### Solution

Le **freinage régénératif pendant la décélération** entraîne la machine par les roues. La vitesse angulaire reste positive tandis que le couple devient négatif. La machine fonctionne alors en générateur et recharge la batterie, ce que confirme le courant négatif du DRS5.

| Intervalle à reporter sur le DRS5 | Ligne « Batterie » | Ligne « Motorisation » |
| --- | --- | --- |
| Départ à l’arrêt, jusqu’à environ 10 s | Pas de trait coloré | Pas de trait coloré |
| D’environ 10 s au passage par zéro vers 55 s | **Rouge**, décharge | **Rouge**, moteur |
| Du passage par zéro à l’arrêt final, vers 93 s | **Vert**, recharge | **Vert**, générateur |
| Fin du cycle à l’arrêt | Pas de trait coloré | Pas de trait coloré |

Le passage au vert se place au changement de signe du courant pour la batterie et au changement de signe de la puissance mécanique pour la motorisation. La décélération commence vers 50 s, quelques secondes avant le passage en générateur.

## Bilan

La STEP peut couvrir la pointe de puissance et restituer environ deux jours de consommation moyenne avec le stockage plein. En 2024, le gain d’émissions dépasse l’objectif du DT1 et la part renouvelable annuelle avoisine 50 %. Le freinage régénératif restitue une partie de l’énergie à la batterie. À l’échelle de l’île, couvrir deux jours par le V2G exigerait de mobiliser près de 11 000 véhicules.
