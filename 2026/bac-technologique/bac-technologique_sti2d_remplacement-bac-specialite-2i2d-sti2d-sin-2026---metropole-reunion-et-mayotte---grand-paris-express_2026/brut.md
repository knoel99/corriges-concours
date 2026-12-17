# Bac technologique STI2D — remplacement Bac Spécialité 2I2D/STI2D SIN 2026 - Métropole, Réunion et Mayotte - Grand Paris Express 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/50dd59a08f80fd0375ed08c05877225527fc0a20#diff-e095c804f2aef3a96602c598dd7f94327be7700ae3132c0cb9018a7473bb14e2) |

## Présentation du sujet

L’épreuve de 3 h 30 porte sur la ligne 15 Sud du Grand Paris Express et la gare Arcueil-Cachan. La partie commune (14 points, 2 h 30 indicatives) étudie l’intérêt de la ligne, l’empreinte carbone des parois moulées, l’éclairage des rames et les escaliers mécaniques. La partie spécifique SIN (6 points, 1 h indicative) étudie la transmission et l’affichage du nombre de passagers par voiture. Les deux parties sont indépendantes et se traitent sur des copies séparées.

## Partie commune — Grand Paris Express, ligne 15 Sud, gare Arcueil-Cachan

## Partie 1 — Quel est l’intérêt de la ligne 15 Sud du Grand Paris Express pour les usagers et les riverains ?

### Q1.1

#### Solution

- **Environnemental.** La ligne facilite le report de la voiture vers les transports collectifs et donc la réduction des émissions de gaz à effet de serre (DT1).
- **Sociétal.** Une part des heures de chantier est réservée à des personnes en insertion (DT1).
- **Économique.** Confier une partie des travaux à des groupements d’entreprises du territoire soutient l’activité économique locale (DT1).

### Q1.2

#### Solution

Pour chaque tronçon, les émissions d’un voyageur sont le produit de la distance $d$ par le facteur d’émission $f$. Les contributions s’additionnent sur un trajet qui combine des modes.

$$E_{\mathrm{trajet}} = \sum_i d_i f_i$$

| Mode actuel | Calcul en g CO₂e par voyageur | Émissions par voyageur |
| --- | ---: | ---: |
| Métro + RER | $13 \times 3{,}8 + 26 \times 6{,}6$ | **221 g CO₂e** |
| Bus | $32 \times 89$ | **2 848 g CO₂e** |
| Voiture | $30 \times 134$ | **4 020 g CO₂e** |

**Le trajet métro + RER est le moins carboné des trois trajets actuels.**

### Q1.3

#### Solution

L’émission $E_{15}$ d’un voyageur est le produit de la distance par le facteur d’émission du métro. On multiplie 33 km par $3{,}8\ \mathrm{g\,CO_2e}$ par voyageur et par kilomètre.

$E_{15} = d_{15} f_{\text{métro}}$

$\boxed{E_{15} = 125{,}4\ \mathrm{g\,CO_2e}}$

Le taux de réduction $r$ est rapporté aux émissions $E_{\mathrm{actuel}}$ du trajet métro + RER.

$r = \frac{E_{\mathrm{actuel}}-E_{15}}{E_{\mathrm{actuel}}}$

$$r = \frac{221-125{,}4}{221}$$

**La ligne 15 Sud réduit les émissions de ce trajet d’environ 43,3 %.**

### Q1.4

#### Solution

Le DT3 indique 50 min sans le Grand Paris Express et 10 min 45 s avec lui pour rejoindre Pont de Sèvres depuis Arcueil-Cachan. Le gain $\Delta t$ est la différence entre ces deux durées.

$$\boxed{\Delta t = 39\ \mathrm{min}\ 15\ \mathrm{s}}$$

### Q1.5

#### Solution

Avec deux trains de capacité $C$, la part $p$ de voyageurs en échange donne $n = 2Cp$ par paire d’arrêts. Cela représente $2 \times 1\,000 \times 0{,}20$, soit 400 voyageurs.

Les deux plages de pointe du DT4 cumulent 240 min. Le nombre $N$ de paires de passages s’obtient en rapportant cette durée $T$ à l’intervalle $\Delta t$ de 2 min.

$$N = \frac{T}{\Delta t}$$

$$N = 120$$

Le nombre de voyageurs en échange est $Nn$, soit **48 000 voyageurs pendant les quatre heures de pointe**.

### Q1.6

#### Solution

La fréquentation journalière est la somme de celle des heures de pointe et de celle des heures normales.

$$N_{\mathrm{jour}} = N_{\mathrm{pointe}} + N_{\mathrm{normales}}$$

$$\boxed{N_{\mathrm{jour}} = 93\,000\ \text{voyageurs par jour}}$$

La somme de 48 000 et 45 000 donne un résultat **inférieur de 2 000 voyageurs** aux 95 000 prévus, soit un écart d’environ 2,1 % par rapport à la prévision.

### Q1.7

#### Solution

- **Pour les usagers**, le trajet Arcueil-Cachan – Pont de Sèvres est raccourci de 39 min 15 s.
- **Pour les riverains**, la ligne offre une alternative à la voiture. Le report d’une partie du trafic automobile vers le métro peut réduire la circulation routière et les émissions qui en résultent.

## Partie 2 — Comment les solutions technologiques envisagées limitent les impacts environnementaux lors de la construction de la gare ?

### Q2.1

#### Solution

Le béton est constitué **d’eau, de ciment, de sable et de graviers**. Le DT6 attribue **98 % de l’empreinte carbone des constituants au ciment**, qui représente 12 % de la masse du béton.

### Q2.2

#### Solution

La **décarbonatation du calcaire lors de la cuisson du clinker** est la principale source de CO₂, avec 60 % des émissions d’après le DT7. Pour la réduire, on **diminue la proportion de clinker dans le ciment et on augmente la part d’ajouts** tels que les laitiers ou les cendres.

### Q2.3

#### Solution

Le DT6 donne une surface totale de parois $S$ de 30 000 m² et une épaisseur $e$ de 122 cm, soit 1,22 m.

$$V = Se$$

$$\boxed{V = 36\,600\ \mathrm{m^3}}$$

### Q2.4

#### Solution

Le dosage $d$ de 385 kg de ciment par mètre cube correspond à $0{,}385\ \mathrm{t\,m^{-3}}$. La masse est $m = Vd$. Elle vaut 14 091 t pour chacun des deux ciments. Pour un facteur d’émission $f$, les émissions de fabrication du ciment sont $E = mf$.

| DR1 | CEM I | CEM III/A |
| --- | ---: | ---: |
| Masse de ciment (t) | 14 091 | 14 091 |
| Facteur d’émission (kg CO₂e/t de ciment, DT7) | 866 | 461 |
| Émissions totales du ciment (kg CO₂e) | **12 202 806** | **6 495 951** |

$$\Delta E = E_{\mathrm{CEM\,I}} - E_{\mathrm{CEM\,III/A}}$$

Le CEM III/A évite **5 706 855 kg CO₂e** pour le ciment des parois moulées.

### Q2.5

#### Solution

$$r = \frac{\Delta E}{E_{\mathrm{CEM\,I}}}$$

$$r = \frac{5\,706\,855}{12\,202\,806}$$

La ligne en pourcentage du DR1 indique **une réduction de 46,8 %** avec le CEM III/A.

### Q2.6

#### Solution

La réduction de 46,8 % porte sur les émissions liées au ciment. Dans le modèle des DT6 et DT7, à dosage identique et à empreinte inchangée pour les autres constituants, la réduction de l’empreinte des constituants du béton vaut $r_{\text{béton}} = 0{,}98\,r$, soit **environ 45,8 %**. **L’exigence d’au moins 40 % est donc satisfaite pour le béton des parois moulées dans ce modèle.**

## Partie 3 — Comment réduire l’énergie consommée par l’éclairage d’un train ?

### Q3.1

#### Solution

On multiplie la puissance unitaire du DT5 par le nombre d’éclairages. Pour les bandeaux latéraux, on multiplie aussi la puissance linéique par leur longueur.

| DR2 pour une voiture | Éclairages latéraux | Éclairages centraux | Seuils de porte |
| --- | ---: | ---: | ---: |
| Calcul | $2 \times 18\ \mathrm{m} \times 8\ \mathrm{W\,m^{-1}}$ | $3 \times 25\ \mathrm{W}$ | $6 \times 5\ \mathrm{W}$ |
| Puissance | **288 W** | **75 W** | **30 W** |

### Q3.2

#### Solution

Chaque puissance par voiture est multipliée par les six voitures de la rame. Les seuils sont négligés conformément à la consigne.

| DR2 pour le train | Éclairages latéraux | Éclairages centraux | Seuils de porte |
| --- | ---: | ---: | ---: |
| Puissance retenue | **1 728 W** | **450 W** | Négligée (0 W dans le calcul) |

$$\boxed{P_{\mathrm{rame}} = 2\,178\ \mathrm{W}}$$

### Q3.3

#### Solution

Pour la suite, l’énoncé fixe la puissance à 2 150 W, soit 2,150 kW. Sur la durée quotidienne de 19,75 h, l’énergie consommée vaut $E = Pt$.

$\boxed{E_{\mathrm{constant}} \simeq 42{,}46\ \mathrm{kWh}\ \text{par jour}}$

### Q3.4

#### Solution

Dans le DR3, on teste d’abord l’ouverture des portes. Si le premier test donne « Non », l’horaire détermine lequel des trois autres blocs est exécuté. Les niveaux à inscrire sont les suivants.

| Branche « Oui » du DR3 | Éclairages latéraux | Éclairages centraux | Seuils de porte |
| --- | ---: | ---: | ---: |
| Train en gare, portes ouvertes | 3 | 3 | 3 |
| 5 h 30 à 6 h ou 21 h à 1 h 15 | **1** | **1** | **0** |
| 6 h à 9 h, 12 h à 15 h ou 18 h à 21 h | **2** | **2** | **0** |
| 9 h à 12 h ou 15 h à 18 h | **3** | **3** | **0** |

Les plages horaires se succèdent sans chevauchement en prenant leur début inclus et leur fin exclue. Après chaque affectation, l’algorigramme revient au test d’ouverture des portes.

### Q3.5

#### Solution

La plage de niveau 1 qui traverse minuit dure 4 h 15, auxquelles s’ajoutent les 30 min du matin. Chacun des trois plateaux de niveau 2 et des deux plateaux de niveau 3 dure 3 h. Pour chaque niveau, l’énergie est $E_i = P_i t_i$, avec la puissance exprimée en kW.

| DR4 | Niveau 1 | Niveau 2 | Niveau 3 |
| --- | ---: | ---: | ---: |
| Durée totale (h) | **4,75** | **9** | **6** |
| Puissance (kW) | 1,2255 | 1,634 | 2,150 |
| Énergie (kWh, arrondie au Wh) | **5,821** | **14,706** | **12,900** |

La somme des trois durées est bien de 19,75 h.

### Q3.6

#### Solution

$$E_{\mathrm{cycle}} = E_1 + E_2 + E_3$$

$\boxed{E_{\mathrm{cycle}} \simeq 33{,}43\ \mathrm{kWh}\ \text{par jour}}$

### Q3.7

#### Solution

L’économie $\Delta E$ est la différence entre les consommations à puissance constante et avec le cycle. On la rapporte à la consommation à puissance constante pour obtenir le taux d’économie.

$$\Delta E = E_{\mathrm{constant}} - E_{\mathrm{cycle}}$$

$$\Delta E \simeq 9{,}04\ \mathrm{kWh}$$

$$r = \frac{\Delta E}{E_{\mathrm{constant}}}$$

**Le cycle circadien économise environ 9,04 kWh par train et par jour dans le modèle du sujet, soit 21,3 %.** Le retour ponctuel au niveau 3 à l’ouverture des portes peut réduire cette économie. Les durées correspondantes ne sont pas fournies.

## Partie 4 — Comment réduire la consommation énergétique des escaliers mécaniques permettant d’accéder aux quais ?

### Q4.1

#### Solution

| Bloc du DR5 | Fonction |
| --- | --- |
| Coffret d’alimentation électrique et protections | **Alimenter** |
| Variateur de vitesse | **Distribuer** |
| Moteur asynchrone | **Convertir** |
| Réducteur | **Adapter** |
| Transmissions par chaînes | **Transmettre** |

### Q4.2

#### Solution

| Liaison repérée sur le DR5 | Énergie |
| --- | --- |
| Variateur → moteur | **Électrique** |
| Moteur → frein mécanique | **Mécanique de rotation** |
| Frein mécanique → réducteur | **Mécanique de rotation** |
| Réducteur → transmissions par chaînes | **Mécanique de rotation** |
| Transmissions par chaînes → marches | **Mécanique de translation des marches** |

### Q4.3

#### Solution

La longueur inclinée $L_1$ est l’hypoténuse du triangle. La hauteur $H$ de 7,4 m est le côté opposé à l’angle de 30°.

$$L_1 = \frac{H}{\sin(30^\circ)}$$

$$\boxed{L_1 = 14{,}8\ \mathrm{m}}$$

Avec $v = 0{,}5\ \mathrm{m\,s^{-1}}$, le temps de parcours sur cette longueur est donné par le quotient suivant.

$$t = \frac{L_1}{v}$$

$$\boxed{t = 29{,}6\ \mathrm{s}}$$

### Q4.4

#### Solution

Le DT8 indique **30 s** pour l’escalier entre le rez-de-chaussée et le niveau −1. La durée calculée de **29,6 s** s’arrondit à 30 s. Les deux valeurs sont cohérentes.

### Q4.5

#### Solution

Les deux plages de pointe du DT4 totalisent 4 h. À la puissance moyenne absorbée de 12 kW par escalier, l’énergie vaut $E = Pt$.

$\boxed{E_{\mathrm{pointe}} = 48\ \mathrm{kWh}\ \text{par escalier et par jour}}$

### Q4.6

#### Solution

Sur une journée, un escalier absorbe 52 kWh aux heures normales contre 48 kWh aux heures de pointe. **Les heures normales représentent 4 kWh de plus** sur leur plage horaire cumulée.

On peut utiliser **un détecteur de présence couplé au variateur**. L’escalier ralentit en l’absence de voyageurs et revient à sa vitesse nominale lorsqu’une personne se présente.

## Partie spécifique — Systèmes d’information et numérique

## Partie A — Comment communiquer des informations entre le train et le quai ?

### QA.1

#### Solution

Le DTS1 code l’effectif d’une voiture sur deux chiffres hexadécimaux, soit un octet. Un effectif est un entier non signé. Sa valeur maximale est donc celle de l’octet `0xFF`.

$N_{\max} = 2^8-1$

**Le champ peut ainsi représenter jusqu’à 255 personnes par voiture.**

### QA.2

#### Solution

Le DTS1 donne `0x79` dans le champ « Voiture 3 ». En base 16, la valeur de ce champ est $7 \times 16 + 9$, soit **121 personnes**.

### QA.3

#### Solution

D’après le DTS1, le code du service Express est `0x03`, celui de la station Arcueil-Cachan `0x06` et celui de la direction Noisy-Champs `0x01`. La division de 197 par 16 donne un quotient de 12 et un reste de 5. Le chiffre hexadécimal de valeur 12 est `C`, d’où `0xC5` pour la voiture 3.

Les quatre champs à compléter, dans l’ordre, sont **`0x03`, `0x06`, `0x01` et `0xC5`**. La trame DRS1 complétée est la suivante.

```text
0xAA 0x06 0x06 0x03 0x06 0x01 0x7D 0x63 0xC5 0x21 0x42 0x78 0xFF
```

### QA.4

#### Solution

La trame contient six champs d’en-tête, dont `Start`, six champs d’effectif et le champ `Stop`. Les 13 champs occupent chacun un octet.

$$\boxed{N_{\mathrm{bits}} = 104\ \mathrm{bits}}$$

### QA.5

#### Solution

Le débit théorique du DTS2 est $D = 5\,500\ \mathrm{bit\,s^{-1}}$ pour le réseau propriétaire. Le temps de transmission des $N$ bits de la trame au débit indiqué est le quotient suivant.

$$t = \frac{N}{D}$$

$$t = \frac{104}{5\,500}\ \mathrm{s}$$

**La durée théorique de transmission est d’environ 18,9 ms.**

### QA.6

#### Solution

**Seul le réseau propriétaire peut satisfaire les deux critères d’après le DTS2.** Les 16,1 km se situent dans sa plage de portée typique annoncée de 15 à 20 km et les 18,9 ms calculées sont inférieures à 20 ms. Il faut vérifier que la portée effective atteint au moins 16,1 km, car 15 km ne suffiraient pas. Les autres technologies proposées ont une portée annoncée d’au plus 10 km.

## Partie B — Comment communiquer au sein du réseau informatique ?

### QB.1

#### Solution

DRS2 donne `10.10.20.2/25` pour l’afficheur de la voiture 1. Le préfixe `/25` donne le masque **`255.255.255.128`**. Les 25 premiers bits sont conservés et les sept bits d’hôte sont mis à zéro. Le dernier octet, `2`, devient `0`. **L’adresse de réseau est `10.10.20.0/25`.**

### QB.2

#### Solution

La caméra 1 a l’adresse `10.10.20.129/25`. Son masque est donc **`255.255.255.128`**. Le dernier octet, `129`, vaut `10000001` en binaire. Le premier bit est conservé et les sept autres sont annulés, ce qui donne `128`. **L’adresse de réseau est `10.10.20.128/25`.**

### QB.3

#### Solution

**Les afficheurs et les caméras appartiennent à deux sous-réseaux différents.** Avec le même masque `/25`, les afficheurs appartiennent à `10.10.20.0/25` et les caméras à `10.10.20.128/25`.

### QB.4

#### Solution

Le DRS2 imprime `172.116.50.225/27` pour le routeur et `172.16.50.254/27` pour le système central de comptage. Un masque `/27` conserve intégralement les trois premiers octets. Ces deux adresses donnent donc deux réseaux différents. Pour adresser les équipements de la même branche dans un sous-réseau commun, on retient le préfixe `172.16.50.224/27` du comptage et on corrige le deuxième octet du routeur, dont l’adresse devient `172.16.50.225/27`.

Les adresses d’hôte vont de `172.16.50.225` à `172.16.50.254`. Une affectation possible est la suivante.

| Équipement | Adresse IP dans cette affectation |
| --- | --- |
| Stockage vidéo | **`172.16.50.226/27`** |
| Système central de comptage | **`172.16.50.254/27`** (déjà indiquée) |
| Système sonore (deuxième case du DRS2) | **`172.16.50.227/27`** |

### QB.5

#### Solution

Le préfixe `/27` laisse cinq bits d’hôte. En retranchant l’adresse de réseau et l’adresse de diffusion, le nombre d’adresses utilisables est $2^5-2$, soit 30. Quatre sont occupées après l’affectation de la question B.4, par le routeur, le comptage, le stockage et le système sonore.

**Le sous-réseau peut accueillir 26 appareils supplémentaires** avec le plan d’adressage retenu.

## Partie C — Comment sont affichées les informations des voitures sur le quai ?

### QC.1

#### Solution

Le nombre de passagers est entier. L’orange comprend donc les valeurs de 50 à 100 incluses et le rouge commence à 101. La fonction utilise `imageElement`, déjà défini dans le DRS3.

À la ligne 30 du DRS3, `else if ((` ouvre deux parenthèses. On inscrit `50)` dans la case qui suit `>=` pour fermer la première comparaison.

```javascript
function changerCouleurVoiture(nombreDePersonnes) {
    if (nombreDePersonnes < 50) {
        imageElement.src = "voiture1.jpg";
    } else if ((nombreDePersonnes >= 50) && nombreDePersonnes < 101) {
        imageElement.src = "voiture2.jpg";
    } else if (nombreDePersonnes >= 101) {
        imageElement.src = "voiture3.jpg";
    }
}
```

### QC.2

#### Solution

**75 passagers**, par exemple, correspondent à un affichage orange, puisque 75 appartient à l’intervalle de 50 à 100 inclus.

## Bilan

Sur Pont de Sèvres – Noisy-Champs, la ligne 15 Sud réduit de 43,3 % les émissions par rapport au trajet métro + RER. Pour les parois moulées, le CEM III/A permet une réduction d’environ 46,8 % des émissions du ciment. Le modèle d’éclairage passe de 42,46 à 33,43 kWh par jour et par rame. Une commande des escaliers mécaniques selon la présence des voyageurs peut également réduire la consommation hors pointe.

Dans la partie SIN, le réseau propriétaire transmet la trame de 104 bits en 18,9 ms au débit annoncé. Le sous-réseau du comptage et les seuils d’affichage déterminent ensuite l’acheminement de l’information et la couleur de la voiture affichée.
