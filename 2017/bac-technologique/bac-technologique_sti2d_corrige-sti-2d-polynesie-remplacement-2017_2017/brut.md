# Bac technologique STI2D — Corrigé — sti 2d polynesie remplacement 2017 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7ab3088d6f8430a4a1666ade6ff27ca28b91bf42#diff-d0d55d215a617393600ee2928920414918708159f4575aef603cb2f064d4e1fb) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (4 heures, coefficient 8) étudie la performance énergétique du bâtiment tertiaire Australia. La première partie traite de la supervision, de la commande du chauffage et de l’enveloppe du bâtiment. La seconde étudie la centrale photovoltaïque, sa production et les impacts évités.

## Partie 1 — Limiter les dépenses énergétiques

### Q1.1

#### Solution

Pour obtenir le label BBC, Australia **limite sa consommation d’énergie** et **produit localement de l’électricité grâce aux panneaux photovoltaïques**. Le DT2 fixe une consommation de $45\ \mathrm{kWh_{ep}/(m^2\cdot an)}$ avant déduction d’une production photovoltaïque équivalente à $10\ \mathrm{kWh_{ep}/(m^2\cdot an)}$. La cible nette est donc de $35\ \mathrm{kWh_{ep}/(m^2\cdot an)}$.

### Q1.2

#### Solution

La supervision **mesure et évalue la performance énergétique et technique** d’Australia en suivant les consommations, le confort, les facteurs d’influence et l’efficacité des équipements. Elle repose notamment sur des **capteurs** (température, humidité) et des **compteurs** (électricité, gaz ou eau).

### Q1.3

#### Solution

L’archivage **centralise les mesures et en conserve l’historique**. Leur restitution permet de comparer les consommations dans le temps, de repérer des écarts et de choisir des actions qui réduisent les dépenses énergétiques.

### Q1.4

#### Solution

Les trois usages les plus consommateurs du relevé d’énergie finale du DT3 sont le **chauffage RT**, nettement en tête (environ 500 000 kWh), puis la **bureautique** et l’**éclairage RT**. Ces deux derniers paliers sont voisins (environ 230 000 à 240 000 kWh) : leur ordre ne se lit pas sur le graphique.

### Q1.5

#### Solution

Le remplacement d’une grande partie des câbles par des anneaux optiques **économise environ 90 % du cuivre habituellement déployé**, selon le DT4. La diminution du nombre de composants réduit le dégagement de chaleur dans les locaux techniques et **diminue les besoins de refroidissement et la consommation électrique**.

### Q1.6

#### Solution

| Caractéristique du DR1 | Câblage traditionnel | EcoFlex’IT | Avantage |
|---|---:|---:|---|
| Masse des câbles | 13,22 t | 0,94 t | **Charge réduite sur les supports de câbles**, dont le dimensionnement peut être allégé. |
| Longueur de câble cuivre quatre paires | 242,67 km | 10,20 km | **Moindre quantité de cuivre** à déployer. |
| Durée de déploiement | 614 jours | 157 jours | **Installation plus rapide**, ce qui raccourcit le délai de déploiement du réseau. |
| Puissance électrique par port commuté | 14,38 W | 9,94 W | **Économie d’énergie** à durée de fonctionnement égale. |
| Locaux techniques d’étage | 11 | 0 | **Gain de surface utile** par suppression de ces locaux. |

### Q1.7

#### Solution

Le préfixe /16 place les 16 premiers bits dans la partie réseau. On applique un ET logique entre l’adresse IPv4 de l’automate et le masque de sous-réseau.

| Donnée du DR2 | Octet 1 | Octet 2 | Octet 3 | Octet 4 |
|---|---|---|---|---|
| Adresse IP en binaire | 10101100 | 00010100 | 00011001 | 00101101 |
| Masque en binaire | 11111111 | 11111111 | 00000000 | 00000000 |
| Adresse réseau en binaire | 10101100 | 00010100 | 00000000 | 00000000 |
| Adresse réseau en décimal | 172 | 20 | 0 | 0 |

L’**adresse réseau est 172.20.0.0/16**. Les deux derniers octets donnent l’**identifiant d’hôte 25.45** de l’automate auquel est relié le capteur.

### Q1.8

#### Solution

Le capteur détecte **l’état de la fenêtre, ouverte ou fermée**.

### Q1.9

#### Solution

Un **capteur tout ou rien (TOR)** convient, puisque deux niveaux de sortie suffisent à distinguer les deux états de la fenêtre.

### Q1.10

#### Solution

La température est une grandeur qui peut varier continûment. Le capteur analogique du DT5 la représente par **une tension proportionnelle à la température**, comprise entre 0 et 5 V sur sa plage de mesure.

### Q1.11

#### Solution

Le capteur fournit une information analogique, qui varie continûment avec la température, alors que le microcontrôleur ne traite que des valeurs binaires. Le convertisseur analogique-numérique **associe une valeur codée en binaire à la tension délivrée par le capteur** : le microcontrôleur peut ainsi traiter la mesure et la comparer à la consigne.

### Q1.12

#### Solution

De 0 à 50 °C inclus, avec un pas de 1 °C, il faut distinguer **51 valeurs**. Un code de cinq bits offre $2^5$ possibilités, soit 32, tandis qu’un code de six bits en offre $2^6$, soit 64. La largeur minimale est donc de **6 bits**.

### Q1.13

#### Solution

Dans l’organigramme du DR3, on teste d’abord la fermeture de l’ouvrant puis, si l’ouvrant est fermé, le besoin de chauffage. On complète les branches ainsi : losange 1 `power = 1`, losange 2 `T_int < T_des`, rectangle de gauche (sortie « oui » du second test) `heat input = 1`, rectangle de droite (sorties « non » des deux tests) `heat input = 0`.

~~~text
Début
Si power = 1 alors
    Si T_int < T_des alors
        heat input ← 1
    Sinon
        heat input ← 0
    Fin si
Sinon
    heat input ← 0
Fin si
Fin
~~~

**Le chauffage est activé lorsque la fenêtre est fermée et que la température intérieure est strictement inférieure à la consigne.** Le DR3 envoie l’égalité vers la branche d’arrêt. Dans le DT6, la transition commandée par la température pour quitter l’état de chauffe est étiquetée par une inégalité stricte dans l’autre sens.

### Q1.14

#### Solution

La température intérieure oscille autour de la consigne de 19 °C puis commence à chuter au moment où le signal du capteur passe de 1 à 0. Sur le DR4, l’arrêt du chauffage se situe **vers 15 min**.

| Intervalle du chronogramme | Niveau du capteur | Information à inscrire |
|---|---:|---|
| Avant le front descendant, de 0 à environ 15 min | 1 | **Fenêtre fermée** |
| Après le front descendant, jusqu’à la fin du tracé à 60 min | 0 | **Fenêtre ouverte** |

### Q1.15

#### Solution

Le capteur signale immédiatement l’ouverture de la fenêtre à la gestion technique du bâtiment. **L’ouverture provoque la coupure du chauffage dans l’algorithme étudié, ainsi que celle de la climatisation et de la ventilation selon le fonctionnement décrit dans l’énoncé.** Cela évite de dépenser de l’énergie pour conditionner une pièce alors qu’elle échange directement de l’air avec l’extérieur.

### Q1.16

#### Solution

La résistance thermique surfacique totale est la somme des résistances superficielles et des résistances des couches traversées. Le DT7 néglige la lame d’air.

$$
R_t = R_{si} + R_{se} + \sum_j \frac{e_j}{\lambda_j}
$$

$$
R_t = 0{,}13+0{,}04+\frac{0{,}160}{0{,}032}+\frac{0{,}180}{1{,}750}+\frac{0{,}005}{50}
$$

$$
\boxed{R_t \simeq 5{,}273\ \mathrm{m^2\cdot K/W}}
$$

Les mêmes termes s’ajoutent quel que soit l’ordre des couches. **Pour une portion courante de mur, la résistance surfacique calculée est la même en isolation intérieure et extérieure.**

### Q1.17

#### Solution

On prend la résistance de $5{,}3\ \mathrm{m^2\cdot K/W}$ prescrite pour la suite de l’étude. Le flux surfacique est dirigé de l’intérieur vers l’extérieur.

$$
\varphi = \frac{T_i-T_e}{R_t}
$$

$$
\varphi = \frac{19-(-5)}{5{,}3}\ \mathrm{W/m^2}
$$

$$
\boxed{\varphi \simeq 4{,}53\ \mathrm{W/m^2}}
$$

La puissance thermique traversant une surface $S$ s’obtient par $\Phi=\varphi S$. Pour **1 m², elle vaut environ 4,53 W**. Avec la résistance non arrondie de Q1.16, on obtient environ **4,55 W/m²**.

### Q1.18

#### Solution

Avec une isolation intérieure, les jonctions entre la façade et les **planchers ou les voiles de refend** interrompent l’isolant. Sur les thermogrammes pris de l’extérieur, ces liaisons apparaissent comme des bandes plus chaudes. Chez Australia, ces bandes sont beaucoup moins marquées. **L’isolation extérieure enveloppe la façade et maintient la continuité de l’isolant au droit des jonctions**, ce qui réduit les ponts thermiques. Les échelles des clichés permettent une comparaison qualitative des motifs.

### Q1.19

#### Solution

- **Conduction** : transfert de chaleur à travers un matériau ou entre des corps en contact, sans déplacement macroscopique de matière.
- **Convection** : transfert de chaleur lié au mouvement d’un fluide, par exemple l’air au contact d’une paroi.
- **Rayonnement** : transfert d’énergie par ondes électromagnétiques, possible à travers le vide.

La tôle perforée de la double peau fait office de **brise-soleil** et réduit l’échauffement dû au **rayonnement solaire**. Le dispositif est installé sur les façades les plus ensoleillées, **Est et Sud** dans le dossier, où la protection limite le plus les apports solaires directs.

### Q1.20

#### Solution

Sur le DR5, tracer depuis **C une flèche verticale vers le bas**, représentant la résultante des actions de pesanteur de norme 2 400 N. À l’échelle de 500 N par centimètre, la longueur est de **4,8 cm**.

Le tirant isolé reçoit seulement les deux actions aux articulations A et B, son poids étant négligé. À l’équilibre, elles ont la même droite support. **L’action du tirant sur l’attache inférieure en B est portée par la droite (AB).**

### Q1.21

#### Solution

L’attache inférieure est en équilibre sous trois forces non parallèles. Leurs droites supports sont concourantes. Noter $I$ l’intersection de la verticale menée par C et de la droite (AB). La réaction du bâtiment est portée par (DI), horizontale sur le DR5.

Dans la zone de construction, tracer d’abord la force en C. Depuis son extrémité, tracer une parallèle à (AB) jusqu’à l’horizontale menée par l’origine du vecteur en C. Fermer le triangle en revenant à cette origine. À l’échelle du DR5, on lit environ 5,0 cm pour l’action en B et 1,4 cm pour celle en D.

| Action sur l’attache | Direction et sens | Intensité |
|---|---|---:|
| Résultante des poids en C | Verticale, vers le bas | 2 400 N |
| Action des tirants en B | Suivant (AB), vers A | Environ **2 500 N** |
| Réaction du bâtiment en D | Horizontale, vers la gauche | Environ **700 N** |

Par symétrie, les deux tirants se partagent à parts égales l’effort représenté en B.

$$
\boxed{F_{\text{tirant}} \simeq 1\,250\ \mathrm{N}}
$$

### Q1.22

#### Solution

On utilise l’effort de traction majoré de 1 600 N imposé pour cette vérification, sur une section de 3 200 mm².

$$
\sigma = \frac{F}{S}
$$

$$
\sigma = \frac{1\,600}{3\,200}\ \mathrm{N/mm^2}
$$

Comme 1 N/mm² vaut 1 MPa, on obtient

$$
\boxed{\sigma = 0{,}50\ \mathrm{MPa}}
$$

Cette contrainte est inférieure à la limite élastique de **275 MPa** de l’acier S-275-JR. **Le matériau convient pour le critère de traction étudié.**

### Q1.23

#### Solution

**L’isolation extérieure limite les pertes de chaleur et réduit le besoin de chauffage en hiver. La double peau diminue les apports solaires directs et réduit le besoin de climatisation en été.** Les deux dispositifs contribuent ainsi à la cible de $35\ \mathrm{kWh_{ep}/(m^2\cdot an)}$ de consommation nette, après déduction de la production photovoltaïque.

## Partie 2 — Produire de l’énergie

### Q2.1

#### Solution

Le DT11 donne 7 200 kWh d’électricité photovoltaïque produite pendant les 31 jours d’août 2012. L’énergie électrique moyenne par jour est obtenue en divisant la production mensuelle par le nombre de jours $n$.

$$
E_{\text{élec,j}}=\frac{E_{\text{août}}}{n}
$$

$$
E_{\text{élec,j}} \simeq 232{,}26\ \mathrm{kWh/j}
$$

Le rendement total est le produit des rendements des trois étages : panneaux $\eta_1 = 0{,}15$, modulateur DC-DC $\eta_2 = 0{,}90$, modulateur DC-AC $\eta_3 = 0{,}96$.

$$
\eta_{\mathrm{tot}} = \eta_1\eta_2\eta_3
$$

$$
\eta_{\mathrm{tot}} = 0{,}15 \times 0{,}90 \times 0{,}96 = 0{,}1296
$$

$$
E_{\mathrm{sol,j}}=\frac{E_{\text{élec,j}}}{\eta_{\mathrm{tot}}}
$$

$$
\boxed{E_{\mathrm{sol,j}} \simeq 1\,792\ \mathrm{kWh/j}}
$$

Cette valeur représente **l’énergie solaire moyenne reçue par l’ensemble des panneaux lors d’une journée d’août**.

### Q2.2

#### Solution

La puissance crête de la centrale est la somme des puissances crêtes de ses 216 panneaux identiques, chacun de 240 Wc.

$$
P_{\text{crête}}=N P_{\mathrm{panneau}}
$$

$$
\boxed{P_{\text{crête}}=216 \times 240\ \mathrm{Wc}=51\,840\ \mathrm{Wc}}
$$

Cela représente **51,84 kWc**.

### Q2.3

#### Solution

La longueur et la largeur du panneau (DT12) sont de 1,640 m et 0,990 m.

$$
S_{\mathrm{panneau}}=L\ell
$$

$$
S_{\mathrm{panneau}}=1{,}640\times 0{,}990\ \mathrm{m^2}
$$

$$
S_{\mathrm{tot}}=N S_{\mathrm{panneau}}
$$

$$
S_{\mathrm{tot}}=216\times 1{,}6236\ \mathrm{m^2}
$$

**Un panneau a une surface d’environ 1,62 m². Les 216 panneaux totalisent environ 351 m².**

### Q2.4

#### Solution

La tension alternative de sortie a une valeur efficace de 230 V. En supposant une grandeur sinusoïdale, sa valeur maximale vaut la valeur efficace multipliée par $\sqrt{2}$.

$$
U_{\max}=\sqrt{2}\,U_{\text{eff}}
$$

$$
U_{\max}=\sqrt{2}\times 230\ \mathrm{V}\simeq 325\ \mathrm{V}
$$

**La tension maximale de sortie est donc d’environ 325 V.** Le tracé du DT13, dont l’enveloppe atteint 325 V en régime établi, confirme ce résultat.

### Q2.5

#### Solution

Après le régime transitoire, le DT13 indique environ 280 V à l’entrée du modulateur DC-DC et 325 V à sa sortie. **La tension de sortie est supérieure à celle d’entrée, donc le modulateur est élévateur.** La tension fournie par les panneaux, à son entrée, reste positive et voisine d’une valeur fixe en régime établi. **Le signal délivré est continu.**

### Q2.6

#### Solution

On additionne les douze valeurs mensuelles de la ligne « Production réelle » du DT11.

$$
E_{2012}=\sum_m E_m
$$

Les sous-totaux trimestriels sont de 7 900, 14 700, 17 800 et 4 800 kWh. **La production photovoltaïque réelle de 2012 est de 45 200 kWh.**

### Q2.7

#### Solution

Le coefficient d’équivalence $k$ vaut 2,58 kWh d’énergie primaire par kilowattheure électrique produit. On l’applique à la production annuelle puis on rapporte le résultat aux 10 000 m² du bâtiment.

$$
E_{\mathrm{ep}}=k E_{2012}
$$

$$
\boxed{E_{\mathrm{ep}}=116\,616\ \mathrm{kWh_{ep}}}
$$

$$
e_{\mathrm{ep}}=\frac{E_{\mathrm{ep}}}{S_{\text{bâtiment}}}
$$

$$
\boxed{e_{\mathrm{ep}}\simeq 11{,}66\ \mathrm{kWh_{ep}/(m^2\cdot an)}}
$$

**La cible de 10 kWh d’énergie primaire par mètre carré et par an est dépassée en 2012.**

### Q2.8

#### Solution

Pour les 7 200 kWh produits en août, on applique le facteur $f_{\mathrm{CO_2}}$ de 0,089 kg par kilowattheure.

$$
m_{\mathrm{CO_2}}=E_{\text{août}}f_{\mathrm{CO_2}}
$$

$$
\boxed{m_{\mathrm{CO_2}}=640{,}8\ \mathrm{kg}}
$$

### Q2.9

#### Solution

On applique à la production d’août le facteur $f_{\mathrm{rad}}$ de 0,0034 g de matières hautement radioactives à longue durée de vie par kilowattheure.

$$
m_{\mathrm{rad}}=E_{\text{août}}f_{\mathrm{rad}}
$$

$$
\boxed{m_{\mathrm{rad}}=24{,}48\ \mathrm{g}}
$$

### Q2.10

#### Solution

Pour l’électricité remplacée et selon les facteurs du sujet, **la production photovoltaïque réduit les émissions de CO₂ et la quantité de matières hautement radioactives à longue durée de vie produites**.

## Bilan

La supervision et les protections de façade réduisent les besoins énergétiques du bâtiment. La production photovoltaïque apporte en 2012 l’équivalent de 11,66 kWh d’énergie primaire par mètre carré, au-delà de la cible de production de 10.
