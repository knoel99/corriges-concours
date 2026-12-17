# Bac technologique STI2D — 2I2D (SIN), MobyPost et l’hydrogène, Polynésie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a8f25a1886a12247ef5e6d9596d61b13488101e#diff-a6053f3819437657dad750d098fb7187477cb2d9754be55b8277d4873b7bfc35) |

## Présentation du sujet

L’épreuve de quatre heures porte sur le véhicule postal MobyPost et la station hydrogène MAHYTEC. La partie commune (12 points) examine la production, le stockage et les usages de l’hydrogène. La partie spécifique SIN (8 points) traite de la mesure du courant, de la commande de l’électrolyseur et de la surveillance de la station. Les deux parties sont indépendantes.

## Partie commune — L’hydrogène, vecteur énergétique d’avenir ?

Les parties 1, 2 et 4 sont obligatoires. Le candidat choisit la partie 3 ou la partie 5. Les deux choix sont corrigés ci-dessous.

## Partie 1 — Pourquoi utiliser la technologie à hydrogène dans une démarche de développement durable ?

### Q1.1

#### Solution

Le DT1.1 retient une **baisse mondiale de 60 % des émissions de CO₂ à l’horizon 2050**.

La Poste remplace des véhicules thermiques par des véhicules dont la pile à combustible fournit de l’électricité en combinant l’hydrogène avec le dioxygène de l’air. Elle forme de l’eau sans émettre de CO₂ à l’usage. L’hydrogène est produit sur les plateformes par électrolyse de l’eau, avec l’électricité des panneaux photovoltaïques. La réduction des émissions des tournées contribue à **l’objectif de La Poste de −20 % d’ici 2025**.

### Q1.2

#### Solution

Dans le DT1.2, la tranche « Mobilité » de la colonne 2050 représente **165 millions de tonnes d’hydrogène pur par an**. La somme de toutes les tranches de cette colonne donne la demande totale.

$$D_{\mathrm{total}}=(75+68+165+83+120+68)\,\mathrm{Mt/an}$$

$$D_{\mathrm{total}}=579\,\mathrm{Mt/an}$$

$$p=\frac{D_{\text{mobilité}}}{D_{\mathrm{total}}}$$

$$\frac{165}{579}\simeq\boxed{28{,}5\,\%}$$

### Q1.3

#### Solution

Le DT1.3 indique les sources suivantes.

- **Énergies fossiles** provenant du gaz, du charbon et du pétrole.
- **Énergie nucléaire**, dont l’électricité peut alimenter un électrolyseur.
- **Énergies renouvelables** hydraulique, éolienne, solaire et géothermique pour l’électrolyse, ainsi que biomasse pour les procédés thermochimiques. Le schéma mentionne aussi des voies biologiques faisant intervenir des micro-organismes et une voie de chimie bio-inspirée.

L’utilisation de ressources fossiles entraîne des **émissions de CO₂ en amont**, lors de la transformation de la matière première ou de la production de l’énergie nécessaire. Elle dégrade donc le bilan d’émissions de la filière hydrogène.

## Partie 2 — Quels sont les éléments à prendre en compte pour satisfaire le déploiement de la technologie hydrogène de l’entreprise La Poste ?

### Q2.1

#### Solution

Le DT1.4 distingue **le stockage de l’hydrogène gazeux comprimé en réservoir**, à haute pression, et **le stockage sous forme d’hydrures, dit solide**, à basse pression.

### Q2.2

#### Solution

Le diagramme DT1.5 donne les caractéristiques suivantes pour la station.

| Technologie de stockage | Volume indiqué | Pression |
| --- | ---: | ---: |
| Réservoir composite d’hydrogène gazeux | **850 L** | **28 bar** |
| Bloc « 2 réservoirs à hydrure » | **5 L** | **3 bar** |

### Q2.3

#### Solution

Le bloc qui satisfait l’exigence de production d’hydrogène dans le DT1.5 est **l’électrolyseur à membrane PEM**. Il utilise l’électricité pour décomposer l’eau en dihydrogène et dioxygène.

## Partie 3 (choix 1) — Quel est le rendement de la chaîne d’hydrogène « Power-to-H2-to-Power » ?

### Q3.1

#### Solution

Le DT1.6 indique une capacité de production de **0,08988 kg d’H₂ par heure** et une puissance électrique absorbée de **5,5 kW**. Pour une heure de fonctionnement, l’énergie consommée est donnée par le produit de la puissance par la durée.

$$E_{\mathrm{1h}}=P\Delta t$$

$$E_{\mathrm{1h}}=5{,}5\,\mathrm{kWh}$$

Le rapport de cette énergie à la masse produite pendant la même durée donne l’énergie par kilogramme.

$$E_{\text{électrolyseur}}=\frac{E_{\mathrm{1h}}}{m_{\mathrm{1h}}}$$

$$\frac{5{,}5}{0{,}08988}\,\mathrm{kWh/kg_{H_2}}\simeq\boxed{61{,}2\,\mathrm{kWh/kg_{H_2}}}$$

### Q3.2

#### Solution

Dans le DR1.1, à la base de calcul de 1 kg d’hydrogène, inscrire **61,2 kWh** dans le cadre « Électricité initiale » et **0,7 kWh** sur la branche de pertes « Détente ».

### Q3.3

#### Solution

Le DT1.7 donne, pour l’AIRCELL 1000 ACS, une consommation de **65 g d’H₂ par kWh**. En kilogrammes par kilowattheure, cela donne

$$C_{\mathrm{PAC}}=0{,}065\,\mathrm{kg_{H_2}/kWh}$$

L’énergie électrique produite par kilogramme est l’inverse de cette consommation.

$$E_{\mathrm{PAC}}=\frac{1}{C_{\mathrm{PAC}}}$$

$$\frac{1}{0{,}065}\,\mathrm{kWh/kg_{H_2}}\simeq\boxed{15{,}4\,\mathrm{kWh/kg_{H_2}}}$$

Inscrire **15,4 kWh** sur le flux « Électricité PàC » du DR1.1.

### Q3.4

#### Solution

À 100 % de la puissance nominale, l’ordonnée de la courbe DT1.8 donne un **rendement d’environ 52 %**. Le DR1.1 indique une énergie d’entrée de la pile de 29,6 kWh sur la base de 1 kg d’H₂.

$$E_{\mathrm{pertes,PAC}}=(1-\eta_{\mathrm{PAC}})E_{\text{entrée,PAC}}$$

$$0{,}48\times29{,}6\,\mathrm{kWh}\simeq\boxed{14{,}2\,\mathrm{kWh}}$$

Inscrire **14,2 kWh** sur la branche « Pertes PàC ».

### Q3.5

#### Solution

Le rendement rapporte l’énergie électrique finale à l’énergie électrique absorbée par l’électrolyseur.

$$\eta=\frac{E_{\mathrm{PAC}}\eta_{\mathrm{DC/DC}}\eta_{\mathrm{DC/AC}}}{E_{\text{électrolyseur}}}$$

$$\frac{(1/0{,}065)\times0{,}98\times0{,}95}{61{,}2}\simeq\boxed{23{,}4\,\%}$$

Avec 14,3 kWh restitués pour 61,2 kWh absorbés, le diagramme DR1.1 donne aussi **23,4 %** à l’arrondi près. Les pertes dominantes sont celles de **l’électrolyseur (30,9 kWh)** et de **la pile à combustible (14,2 kWh)**. Environ un quart de l’électricité initiale est restitué. Le rendement est inférieur à l’ordre de grandeur de 70 % cité pour le stockage par batterie, mais la chaîne hydrogène peut valoriser des excédents d’électricité que les batteries seules ne pourraient stocker.

## Partie 4 — Quelle est l’autonomie d’un véhicule à hydrogène MobyPost et quels sont ses avantages ?

### Q4.1

#### Solution

Le modèle WLTP du DT1.10 et les caractéristiques communes du DT1.11 donnent

$$E_u=19{,}2\,SC_x+0{,}82\,C_r m+0{,}011\,m$$

$$E_u=(19{,}2\times0{,}65+0{,}82\times0{,}012\times685+0{,}011\times685)\,\mathrm{MJ/100\,km}$$

$$E_u\simeq\boxed{26{,}76\,\mathrm{MJ/100\,km}}$$

Un kilowattheure vaut 3,6 MJ, car une puissance de 1 kW fournit 1 000 J par seconde et une heure dure 3 600 s.

$$\frac{26{,}7554}{3{,}6}\,\mathrm{kWh/100\,km}\simeq\boxed{7{,}43\,\mathrm{kWh/100\,km}}$$

### Q4.2

#### Solution

Le DT1.12 donne 65 kg pour les batteries, 5,2 kg pour la pile, 5,1 kg pour son refroidissement et 1,8 kg pour le convertisseur DC/DC. Les convertisseurs DC/AC sont communs aux deux véhicules.

$$m_{\mathrm{hydrures}}=m_{\mathrm{total}}-m_{\mathrm{batteries}}-m_{\mathrm{pile}}-m_{\mathrm{refroidissement}}-m_{\mathrm{DC/DC}}$$

$$m_{\mathrm{hydrures}}=(130-65-5{,}2-5{,}1-1{,}8)\,\mathrm{kg}$$

Le tableau DR1.2 complété est le suivant.

| Équipement | Véhicule à batteries | Véhicule à pile à combustible |
| --- | ---: | ---: |
| Batteries | 130 kg | 65 kg |
| Réservoirs à hydrures | Non équipé | **52,9 kg** |
| Pile à combustible et refroidissement | Non équipé | 10,3 kg |
| Convertisseurs DC/AC | Équipements identiques | Équipements identiques |
| Convertisseur DC/DC | Non équipé | 1,8 kg |
| Total comparé | 130 kg | 130 kg |

### Q4.3

#### Solution

La masse disponible de 52,9 kg est assimilée à la masse d’hydrures. La capacité massique de 9 g d’H₂ par kilogramme d’hydrures donne

$$m_{\mathrm{H_2}}=m_{\mathrm{hydrures}}c_{\mathrm{stockage}}$$

$$m_{\mathrm{H_2}}=52{,}9\times9\,\mathrm{g}$$

$$m_{\mathrm{H_2}}\simeq\boxed{476\,\mathrm{g}}$$

Avec la masse d’H₂ en kilogrammes et le pouvoir énergétique de 33 kWh par kilogramme, on obtient

$$E_{\text{stockée}}=m_{\mathrm{H_2}}e_{\mathrm{H_2}}$$

$$0{,}4761\times33\,\mathrm{kWh}\simeq\boxed{15{,}7\,\mathrm{kWh}}$$

Le rendement de 0,32 s’applique à l’énergie stockée.

$$E_{\mathrm{roues}}=\eta E_{\text{stockée}}$$

$$0{,}32\times15{,}7113\,\mathrm{kWh}\simeq\boxed{5{,}0\,\mathrm{kWh}}$$

### Q4.4

#### Solution

Les énergies utiles de la pile et des batteries s’ajoutent. Le trajet consomme par hypothèse 7,5 kWh utiles pour 100 km.

$$d=\frac{E_{\mathrm{pile,utile}}+E_{\mathrm{batteries,utile}}}{E_{100\,\mathrm{km}}}\times100\,\mathrm{km}$$

$$\frac{5+4{,}6}{7{,}5}\times100\,\mathrm{km}=\boxed{128\,\mathrm{km}}$$

### Q4.5

#### Solution

L’apport de la pile à combustible augmente l’énergie utile disponible et donc l’autonomie, qui atteint **128 km dans le modèle de l’étude**. Le DT1.13 met également en avant **le remplissage rapide**, une sensibilité réduite aux conditions climatiques et une large gamme de puissances. La propulsion électrique offre un couple disponible immédiatement, un bon rendement à l’usage et un fonctionnement silencieux. La pile ne rejette pas de CO₂ à l’usage et l’hydrogène peut être produit localement, comme sur les plateformes étudiées.

## Partie 5 (choix 2) — Quelles perspectives énergétiques apporte l’utilisation de cette station à hydrogène sur un site isolé ?

### Q5.1

#### Solution

Sur les quatre mois d’ouverture, l’irradiation moyenne journalière du DT1.14 est minimale **en septembre, à 4,03 kWh·m⁻² par jour**. Les panneaux recouvrent au total 9,8 m² et leur rendement est de 20,4 %.

$$E_{\mathrm{PV}}=I_{\min}S_{\mathrm{totale}}\eta_{\mathrm{PV}}$$

$$4{,}03\times9{,}8\times0{,}204\,\mathrm{kWh/j}\simeq\boxed{8{,}06\,\mathrm{kWh/j}}$$

Après le local technique, de rendement 70 %, on dispose de

$$E_{\mathrm{usages}}=\eta_{\mathrm{local}}E_{\mathrm{PV}}$$

$$0{,}70\times8{,}0568\,\mathrm{kWh/j}\simeq\boxed{5{,}64\,\mathrm{kWh/j}}$$

### Q5.2

#### Solution

**Les 5,5 kWh de besoins journaliers sont couverts en moyenne** même pour le mois d’ouverture le moins ensoleillé, avec une marge d’environ 0,14 kWh par jour. Lors de plusieurs jours peu ensoleillés, la production journalière peut être insuffisante. **Une capacité de stockage accrue est pertinente** pour mettre en réserve les excédents des jours favorables et les restituer pendant le déficit.

### Q5.3

#### Solution

Le DT1.15 indique **4,6 kg d’H₂ au total** dans les deux réservoirs. La pile AIRCELL 2000 ACS consomme **65 g d’H₂ par kWh** électrique produit. Avec une masse totale de 4 600 g, l’énergie produite à la sortie de la pile vaut

$$E_{\mathrm{PAC,totale}}=\frac{m_{\mathrm{H_2}}}{C_{\mathrm{PAC}}}$$

$$\frac{4600}{65}\,\mathrm{kWh}\simeq\boxed{70{,}8\,\mathrm{kWh}}$$

### Q5.4

#### Solution

Le schéma de la station donne un rendement de 72 % entre la sortie de la pile et les usages. Avec les réservoirs pleins, l’énergie disponible aux usages à partir de la réserve d’H₂ vaut

$$E_{\mathrm{disponible}}=\eta_{\mathrm{global}}E_{\mathrm{PAC,totale}}$$

$$0{,}72\times\frac{4600}{65}\,\mathrm{kWh}\simeq\boxed{51{,}0\,\mathrm{kWh}}$$

L’autonomie de cette réserve, sans nouvel apport solaire, se déduit du besoin journalier.

$$t=\frac{E_{\mathrm{disponible}}}{E_{\mathrm{jour}}}$$

$$\frac{50{,}95}{5{,}5}\,\mathrm{j}\simeq\boxed{9{,}3\,\mathrm{j}}$$

**L’objectif de 11 à 12 jours reste hors d’atteinte avec ce stockage.**

### Q5.5

#### Solution

On peut **porter le stockage d’hydrogène à environ 6,0 kg**, sous réserve de pouvoir remplir les réservoirs pendant la fermeture. À consommation et rendement identiques, la masse nécessaire pour couvrir 12 jours est donnée par

$$m_{\mathrm{H_2,cible}}=\frac{t_{\mathrm{cible}}E_{\mathrm{jour}}C_{\mathrm{PAC}}}{\eta_{\mathrm{global}}}$$

$$\frac{12\times5{,}5\times0{,}065}{0{,}72}\,\mathrm{kg}\simeq\boxed{6{,}0\,\mathrm{kg}}$$

Il faut donc ajouter **environ 1,4 kg de capacité de stockage** aux 4,6 kg actuels.

## Partie spécifique — Systèmes d’information et numérique

## Partie A — Influence de l’auto-consommation énergétique de la station sur la commande du cycle de recharge de la batterie

### QA.1

#### Solution

Le DR2.1 se complète de gauche à droite pour chacune des deux voies de mesure. Le calibre du CAN est choisi en accord avec la sortie du GS75000 (DT2.2).

| Position dans la chaîne | Nature | Plage |
| --- | --- | --- |
| Entrée du shunt | Courant en A | **0 à 10 A** |
| Sortie du shunt et entrée de l’amplificateur | Tension en mV | **0 à 100 mV** |
| Sortie de l’amplificateur et entrée du CAN | Tension en V | **0 à 5 V** |
| Sortie du CAN | Nombre binaire sur 12 bits | **`0000 0000 0000` à `1111 1111 1111`**, soit 0 à 4 095 |

### QA.2

#### Solution

À 10 A, le shunt présente une chute de tension de 100 mV. La puissance dissipée est

$$P_{\mathrm{shunt}}=U_{\mathrm{shunt}}I$$

$$P_{\mathrm{shunt}}=0{,}100\times10\,\mathrm{W}$$

$$P_{\mathrm{shunt}}=\boxed{1{,}0\,\mathrm{W}}$$

À ce même courant, la batterie de 48 V délivre

$$P_{\mathrm{batterie}}=U_{\mathrm{batterie}}I$$

$$P_{\mathrm{batterie}}=48\times10\,\mathrm{W}$$

$$P_{\mathrm{batterie}}=\boxed{480\,\mathrm{W}}$$

Le shunt prélève environ **0,21 %** de la puissance de la batterie et sa dissipation est inférieure aux 60 W admissibles du DT2.1. **Son utilisation est adaptée.**

### QA.3

#### Solution

Le mot `0010 0001 0100` a ses bits de poids $2^9$, $2^4$ et $2^2$ à 1.

$$N=2^9+2^4+2^2$$

$$N=\boxed{532}$$

Avec 12 bits sur la plage 0 à 5 V, le pas de quantification vaut

$$q=\frac{5\,\mathrm{V}}{2^{12}}$$

La tension d’entrée du CAN s’obtient à partir du code.

$$U_{\mathrm{CAN}}\simeq Nq$$

$$532\times\frac{5}{4096}\,\mathrm{V}\simeq\boxed{0{,}649\,\mathrm{V}}$$

### QA.4

#### Solution

Le gain de l’amplificateur est le rapport entre 5 V en sortie et 0,100 V en entrée à pleine échelle.

$$G=\frac{5}{0{,}100}$$

$$G=50$$

La tension d’entrée de l’amplificateur est la chute de tension aux bornes du shunt.

$$U_{\mathrm{shunt}}=\frac{U_{\mathrm{CAN}}}{G}$$

$$\frac{0{,}6494}{50}\,\mathrm{V}\simeq\boxed{13{,}0\,\mathrm{mV}}$$

Les 100 mV à 10 A correspondent à une résistance de 0,010 Ω. La loi d’Ohm donne

$$I=\frac{U_{\mathrm{shunt}}}{R_{\mathrm{shunt}}}$$

$$\frac{0{,}01299}{0{,}010}\,\mathrm{A}\simeq\boxed{1{,}30\,\mathrm{A}}$$

### QA.5

#### Solution

La charge correspondant à 10 % de la capacité de 180 Ah est de **18 Ah**. Pour le courant de veille imposé de 1,3 A,

$$t=\frac{\Delta Q}{I}$$

$$\frac{18}{1{,}3}\,\mathrm{h}\simeq\boxed{13{,}85\,\mathrm{h}}$$

Cela représente environ 13 h 51 min. En déclenchant la recharge au seuil de 10 %, l’intervalle de décharge dépasse 12 h. **La limite de deux cycles de recharge par jour est respectée en veille.**

## Partie B — Pilotage du démarrage de l’électrolyseur

### QB.1

#### Solution

Dans l’en-tête IPv4 de la requête, les quatre octets source précèdent les quatre octets de destination. On convertit chaque octet en décimal, puis on associe les adresses aux appareils à l’aide du DT2.3.

| Champ IPv4 | Octets hexadécimaux | Adresse IPv4 | Appareil |
| --- | --- | --- | --- |
| Source | `0A 0A 03 0A` | **10.10.3.10** | **Automate programmable industriel** |
| Destination | `0A 0A 03 10` | **10.10.3.16** | **Électrolyseur** |

### QB.2

#### Solution

La fin du message contient `03 00 6B 00 01`. Le code **`0x03`** indique une lecture de registres de sortie consécutifs. La requête porte sur **un seul registre, `0x006B`**, qui contient **la pression du ballon de stockage en bar** (DT2.6).

### QB.3

#### Solution

Le dernier octet de la réponse est `0D` en hexadécimal. Le chiffre `D` vaut 13, et la valeur de l’octet en décimal se calcule ainsi.

$$0\times16+13=13$$

La pression est donc **13 bar**, inférieure au seuil de démarrage de 15 bar. Il faut aussi **être un jour du lundi au vendredi et se trouver dans la plage de nuit**, de 20 h inclus à 6 h exclu.

### QB.4

#### Solution

Les quatre losanges du DR2.1 se complètent dans l’ordre suivant.

| Test | Branche « Oui » | Branche « Non » |
| --- | --- | --- |
| **$J=S$** | Tester l’heure | Arrêter |
| **$H=N$** | Tester le seuil bas | Arrêter |
| **$P<15\,\mathrm{bar}$** | Démarrer | Tester le seuil haut |
| **$P\geq27\,\mathrm{bar}$** | Arrêter | Maintenir l’état et reprendre la boucle |

$J=S$ signifie que le jour courant est du lundi au vendredi. $H=N$ est vrai à partir de 20 h ou avant 6 h. Entre 15 bar inclus et 27 bar exclus, en semaine et de nuit, l’état est conservé.

## Partie C — Mise en œuvre du système de surveillance de la station

### QC.1

#### Solution

Le synoptique DT2.3 indique le réseau **10.10.2.0/24**. Les 24 bits de préfixe correspondent au masque **255.255.255.0**. Il reste huit bits pour les hôtes. Une adresse désigne le réseau et une autre la diffusion.

$$n_{\text{hôtes}}=2^8-2$$

$$n_{\text{hôtes}}=\boxed{254}$$

### QC.2

#### Solution

La tablette reçoit l’adresse IPv4 **10.10.2.193**. Avec le masque 255.255.255.0, cette adresse et celle du serveur, 10.10.2.10, donnent toutes deux le préfixe réseau **10.10.2.0/24**. L’adresse 10.10.2.193 est utilisable par un hôte. **La tablette peut donc communiquer avec le serveur sur le réseau de la station.**

### QC.3

#### Solution

Sur la ligne de l’élément `canvas` d’identifiant `cvs1` du DR2.2, entourer **`width="200"` et `height="200"`**. L’augmentation de ces deux dimensions agrandit la surface de dessin de la jauge.

### QC.4

#### Solution

Reporter le noir `#000000` pour l’arrière-plan de `body` et le blanc `#FFFFFF` pour le texte des deux paragraphes `p`.

```css
body {
  background: #000000;
}

p {
  color: #FFFFFF;
}
```

## Bilan

Le bilan énergétique relie les grandeurs à un périmètre précis, de la production à l’usage. Le suivi numérique transforme un courant en un code exploitable par l’automate. Les deux seuils de pression définissent quand l’électrolyseur change d’état, et le préfixe IPv4 permet de vérifier la communication entre la tablette et le serveur.
