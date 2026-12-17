# Bac technologique STI2D — Ingénierie, innovation et développement durable (SIN), Polynésie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2904d84e46cf87c600ad505ead25faefd792f079#diff-1ab29fed2805e9b176e2bf5e87fac4360fa22a46faad475af07533342d063b20) |

## Présentation du sujet

L’école maternelle Charles de Gaulle, à Mons-en-Barœul, doit réduire ses dépenses d’énergie tout en améliorant l’accueil des élèves. La partie commune étudie les déperditions de la classe n° 1 et l’éclairage de la salle de jeux. La partie spécifique SIN porte sur la mesure de l’éclairement et le réglage à distance de deux zones d’éclairage.

L’épreuve dure **4 h**. Les deux parties sont indépendantes et obligatoires. Les durées conseillées sont de 2 h 30 pour la partie commune (12 points) et de 1 h 30 pour la partie spécifique (8 points). Les 29 réponses incluent les tableaux et les indications de placement sur les schémas.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

### Q1.1

#### Solution

**Oui, le projet répond aux trois piliers du développement durable.**

| Pilier | Effet de la rénovation |
|---|---|
| Environnemental | L’isolation réduit les pertes de chaleur et donc l’énergie nécessaire pour chauffer l’école. |
| Sociétal | Les personnes à mobilité réduite pourront accéder au réfectoire depuis l’école. |
| Économique | La commune vise une baisse de 30 à 50 % de la facture énergétique de l’école. |

### Q1.2

#### Solution

Selon le DT1, le bâtiment existe déjà et a été construit après 1948. Sa surface de plancher de 1 500 m² dépasse 1 000 m². Les travaux de rénovation thermique coûtent plus de 25 % de la valeur du bâtiment. Ces trois conditions conduisent, dans l’organigramme du DT2, à la **RT globale pour les bâtiments existants, arrêté du 13 juin 2008**.

### Q1.3

#### Solution

Le besoin bioclimatique $B_{\mathrm{bio}}$ traduit les besoins de chauffage, de refroidissement et d’éclairage liés à la conception du bâti. En RT 2012, il ne doit pas dépasser sa valeur maximale. Pour la rénovation étudiée, le DT4 contrôle l’isolation à l’aide du coefficient de transmission global $U_{\text{bât}}$, qui ne doit pas dépasser son propre maximum.

Selon le DT3, la consommation d’énergie primaire $C_{\mathrm{ep}}$ doit baisser d’au moins 30 % par rapport à l’état initial et rester sous la référence du projet. La température opérative maximale $T_{\mathrm{ic}}$ en occupation un jour chaud doit être inférieure à sa référence. Des performances minimales s’imposent aussi aux composants d’isolation, de ventilation et de chauffage.

| Vérification du DT4 | Scénario 1 | Scénario 2 |
|---|---:|---:|
| $U_{\text{bât}}$ pour un maximum de 0,934 W/(m²·K) | 0,576 | 0,576 |
| Baisse de la consommation primaire totale | 32,58 % | 60,81 % |
| Consommation du projet en kWh d’énergie primaire par m² | 171,04 | 99,43 |
| Référence propre au scénario dans la même unité | 144,26 | 133,47 |
| Confort d’été et garde-fous | Conformes | Conformes |

Le premier scénario dépasse sa référence malgré une baisse supérieure à 30 %. **Seul le scénario 2 satisfait toutes les exigences.** Les deux projets prévoient d’isoler les murs et la toiture et de changer les menuiseries. Le second ajoute une ventilation mécanique contrôlée (VMC) double flux et le remplacement de l’éclairage.

### Q1.4

#### Solution

Pour une couche d’épaisseur $e$ et de conductivité thermique $\lambda$, la résistance thermique surfacique vaut

$$R=\frac{e}{\lambda}$$

| Couche du DR1 | Calcul avec $e$ en m et $\lambda$ en W/(m·K) | Résistance en m²·K/W |
|---|---:|---:|
| Béton plein armé | $0{,}20/2{,}3$ | **0,09** |
| Polystyrène expansé | $0{,}05/0{,}05$ | **1,00** |
| Panneau sandwich en mousse rigide | $0{,}14/0{,}022$ | **6,36** |

La lame d’air et le parement en brique sont exclus du calcul, car cet ensemble n’est pas étanche à l’air.

### Q1.5

#### Solution

Les couches sont en série. On ajoute les résistances superficielles intérieure et extérieure du DR1.

$$R_{\mathrm{therm}}=R_i+R_{\text{béton}}+R_{\text{polystyrène}}+R_{\mathrm{panneau}}+R_e$$

$$R_{\mathrm{therm}}=0{,}13+\frac{0{,}20}{2{,}3}+\frac{0{,}05}{0{,}05}+\frac{0{,}14}{0{,}022}+0{,}04$$

$$\boxed{R_{\mathrm{therm}}\approx 7{,}62\ \mathrm{m^2\cdot K/W}}$$

Cette résistance dépasse le minimum de 2,3 m²·K/W fixé par le DT5 pour un mur en rénovation. **La paroi est conforme.**

### Q1.6

#### Solution

| Emplacement sur le DR2 | Bloc | Fonction reconnue |
|---|---|---|
| En haut à gauche | **B** | Chauffage et régulation par comparaison de la température mesurée à la consigne |
| En haut à droite | **C** | Capacité thermique de l’air de la pièce et mesure de sa température |
| En bas à droite | **A** | Déperditions à travers la paroi soumise aux variations de température extérieure |

| Grandeur du tableau du DR2 | Type de variable |
|---|---|
| Conductivité thermique de la paroi | **Interne** |
| Épaisseur de la paroi | **Interne** |
| Variations de la température extérieure | **Externe** |
| Variations de la température intérieure | **Externe** |

La conductivité et l’épaisseur paramètrent le composant « paroi ». La température extérieure est un signal imposé par le climat. La température intérieure est une sortie de la sonde, transmise au régulateur pour commander les mises en marche et les arrêts.

### Q1.7

#### Solution

Sur les 12 h du DT6, la température intérieure oscille entre environ 18 et 20 °C. Après rénovation, le refroidissement est plus lent. Le nombre d’impulsions passe de 23 à 5. Pour une durée moyenne $\tau$ de 305 s par impulsion, le temps de chauffe vaut $t=n\tau$.

$$t_{\mathrm{avant}}=23\times305\ \mathrm{s}$$

$$t_{\text{après}}=5\times305\ \mathrm{s}$$

On obtient 7 015 s avant travaux et 1 525 s après travaux. À puissance inchangée, le rapport des durées est aussi celui des énergies de chauffage simulées.

$$R_t=\frac{t_{\mathrm{avant}}}{t_{\text{après}}}$$

$$\boxed{R_t=4{,}6}$$

Pour le seul poste chauffage du scénario 2 du DT4, les consommations passent de 188,176 à 53,841 kWh d’énergie primaire par m².

$$R_c=\frac{E_{\mathrm{avant}}}{E_{\text{après}}}$$

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\approx 3{,}50}$$

Le modèle de la classe donne une économie relative plus forte que l’étude du bâtiment. En effet, la fraction économisée pour un rapport avant/après $r$ vaut $1-1/r$. Les deux rapports conduisent respectivement à **78,3 % et 71,4 % d’économie de chauffage**.

Le modèle simplifié ne considère que les pertes par les murs extérieurs, avec un cycle extérieur de 6,5 à 14,5 °C. Les échanges par les vitrages, la toiture, les planchers et le renouvellement d’air ainsi que les variations d’occupation et de climat modifient le bilan.

### Q1.8

#### Solution

Le DT1 limite la charge ajoutée à 10 kg/m². Le DT7 compare les deux solutions pour 1 m² de paroi pendant 50 ans.

| Critère | Laine de roche et acier | Mousse rigide et aluminium |
|---|---:|---:|
| Masse surfacique en kg/m² | 19,5 | 4,48 |
| Changement climatique en kg équivalent CO₂ par unité fonctionnelle | 47,7 | 6,99 |
| Conductivité en W/(m·K) | 0,043 | 0,022 |

**Seul le panneau en mousse rigide à parements aluminium respecte la charge admissible.** Son impact climatique est environ 6,8 fois plus faible, d’après le rapport $47{,}7/6{,}99$. À épaisseur égale, le rapport des résistances est l’inverse de celui des conductivités.

$$\frac{R_{\mathrm{mousse}}}{R_{\mathrm{laine}}}=\frac{\lambda_{\mathrm{laine}}}{\lambda_{\mathrm{mousse}}}$$

Le quotient $0{,}043/0{,}022$ vaut environ 1,95. La mousse offre presque le double de la résistance thermique de la laine de roche.

### Q1.9

#### Solution

**L’isolation extérieure par 14 cm de mousse rigide est justifiée.** Le panneau respecte la limite de charge et porte la résistance du mur à 7,62 m²·K/W. Il réduit les besoins de chauffage à confort comparable et présente le meilleur bilan climatique des deux panneaux étudiés.

Le scénario 2 réduit de 60,81 % la consommation primaire totale calculée. Ce résultat va dans le sens de l’objectif de baisse de 30 à 50 % de la facture. La part du gain due aux seuls murs et l’économie exacte en euros ne se déduisent pas de cette simulation globale.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie LED est-il nécessaire ?

### Q1.10

#### Solution

Sur le DT8, le coût d’achat de la LED est plus élevé, mais sa courbe de coût global présente la plus faible pente. Sur dix ans, elle ne nécessite aucun rachat, contre un remplacement vers six ans pour la lampe fluocompacte et un remplacement environ tous les deux ans pour l’halogène. **La LED revient à environ 20 € sur dix ans**, contre 25 € et 78 € respectivement pour les deux autres technologies dans cet exemple.

### Q1.11

#### Solution

Pour le CoreLine Downlight du DT9, le **flux lumineux initial est de 2 200 lm** et l’**angle d’ouverture de 120°**. Avec le modèle de l’énoncé et une distance $d$ de 2,8 m jusqu’au sol, on obtient

$$E=\frac{\Phi\cos(\alpha/2)}{d^2}$$

$$E=\frac{2\,200\cos(60^\circ)}{2{,}8^2}$$

$$\boxed{E\approx 140\ \mathrm{lx}}$$

### Q1.12

#### Solution

La surface équivalente éclairée se déduit de l’éclairement moyen.

$$S=\frac{\Phi}{E}$$

En remplaçant $E$ par l’expression de Q1.11, on obtient

$$S=\frac{2{,}8^2}{\cos(60^\circ)}\ \mathrm{m^2}$$

La surface vaut 15,68 m², soit **environ 15,7 m² par luminaire**.

### Q1.13

#### Solution

Un luminaire fournit environ 140 lx pour une exigence de 300 lx sur le plan d’activité. **Un seul luminaire est insuffisant.** Le facteur d’insuffisance vaut

$$f=\frac{E_{\text{exigé}}}{E}$$

$$f\approx\frac{300}{140{,}3}$$

$$\boxed{f\approx 2{,}14}$$

Les courbes isolux du DT10 montrent des zones sous 300 lx au centre pour les implantations 1 et 2, avec 19 et 29 appareils. L’implantation 3 procure un éclairement assez uniforme, de l’ordre de 350 lx dans la zone d’activité. L’implantation 4 atteint environ 450 lx au centre avec 54 appareils. On retient **l’implantation 3, avec 41 luminaires**, la moins équipée des solutions simulées qui satisfont le besoin au centre.

### Q1.14

#### Solution

Avec le facteur imposé de 2,15, le nombre théorique avant arrondi vaut

$$N_{\mathrm{th}}=\frac{S_{\mathrm{salle}}}{S}\,f$$

$$N_{\mathrm{th}}=\frac{215}{15{,}68}\times2{,}15$$

Il faut arrondir 29,48 à l’entier supérieur, soit **30 luminaires au minimum théorique**. Cette estimation sur la surface totale ne garantit pas l’uniformité locale.

### Q1.15

#### Solution

L’efficacité lumineuse du modèle du DT9 est de **107 lm/W**. Le gain par rapport aux tubes de 80 lm/W vaut

$$g=\frac{\eta_{\mathrm{LED}}-\eta_{\mathrm{tube}}}{\eta_{\mathrm{tube}}}$$

$$g=\frac{107-80}{80}$$

$$\boxed{g=33{,}75\,\%}$$

À flux égal, la puissance est inversement proportionnelle à l’efficacité. La baisse de puissance correspondante vaut $1-80/107$, soit **environ 25,2 %**.

### Q1.16

#### Solution

Chaque appareil absorbe 20,5 W. Pour 30 appareils, la puissance totale $P=N P_u$ vaut 615 W. La durée annuelle d’ouverture $t=36\times5\times10$ vaut 1 800 h.

$$E_0=P\,t$$

$$E_0=0{,}615\times1\,800\ \mathrm{kWh}$$

Sans gestion, la consommation annuelle atteint 1 107 kWh. L’économie prévue de 60 % laisse 40 % de cette consommation.

$$E_{\text{gérée}}=(1-0{,}60)E_0$$

$$\boxed{E_{\text{gérée}}=442{,}8\ \mathrm{kWh/an}}$$

L’énergie économisée est de 664,2 kWh par an. Avec un prix $p$ de 0,20 €/kWh, l’économie annuelle est

$$\Delta C=p\,(E_0-E_{\text{gérée}})$$

$$\Delta C=0{,}20\times664{,}2\ \text{euros}$$

$$\boxed{\Delta C=132{,}84\ \text{euros/an}}$$

### Q1.17

#### Solution

**L’implantation 3 satisfait le seuil de 300 lx dans la zone centrale d’activité.** Le DT10 indique des éclairements inférieurs à 300 lx en bordure. L’interface DALI du luminaire (DT9) permet de moduler l’éclairage artificiel selon la lumière du jour provenant des trois puits de lumière. La détection de présence et les horaires limitent les allumages inutiles.

La LED offre une efficacité et une longévité supérieures à celles des technologies comparées. Le gain de 60 % lié à la gestion est une hypothèse appliquée au parc de 30 appareils de Q1.16. Le coût de l’implantation à 41 luminaires doit être évalué sur son propre effectif.

## Partie spécifique — Gestion de l’éclairage de la salle de jeux avec un bus DALI

## Partie A — Comment acquérir l’information de luminosité pour piloter le système d’éclairage ?

### QA.1

#### Solution

Le DRS1 se complète de gauche à droite avec les constituants du DTS1.

| Fonction | Constituants associés |
|---|---|
| **Acquérir** | Capteurs de luminosité et de présence, boutons variateurs |
| **Traiter** | Contrôleur DALI |
| **Communiquer** | Bus à deux fils « ligne DALI » reliant notamment le contrôleur aux gradateurs |

### QA.2

#### Solution

| Variable du DRS2 | Désignation dans le DTS2 | Type |
|---|---|---|
| **E** | État marche ou arrêt du bouton variateur | Booléen |
| **V** | Niveau lumineux désiré par l’utilisateur | Entier |
| **P** | Présence ou absence d’un usager | Booléen |
| **L** | Éclairement ambiant mesuré en lux | Entier |

### QA.3

#### Solution

La photodiode BPW21 suit la loi suivante, avec $E_x$ en lux et $I_p$ en microampères.

$$I_p=\frac{E_x}{100}$$

| Éclairement | Courant fourni |
|---:|---:|
| 0 lx | **0 µA** |
| 1 000 lx | **10 µA** |
| 10 000 lx | **100 µA** |

Pour le réglage demandé de 0 à 1 000 lx, la tension maximale de 5 V doit être obtenue pour 10 µA. Le schéma équivalent donne $V_{\mathrm{out}}=R_F I_p$ avec le courant en ampères.

$$R_F=\frac{V_{\mathrm{out,max}}}{I_p(1\,000\ \mathrm{lx})}$$

$$R_F=\frac{5}{10\times10^{-6}}\ \Omega$$

$$\boxed{R_F=500\,000\ \Omega}$$

La sensibilité de 5 V pour 1 000 lx correspond à **5 mV par lux**. À 10 000 lx, la sortie théorique dépasse la plage de 0 à 5 V. Le **filtre passe-bas de fréquence de coupure 15 Hz** atténue le bruit et les fluctuations rapides tout en conservant les variations lentes de l’éclairement ambiant.

### QA.4

#### Solution

Un convertisseur analogique-numérique (CAN) de $n$ bits dispose de $2^n$ codes. Sur 10 bits, il donne **1 024 valeurs de 0 à 1 023**. Pour la plage de 5 V, le quantum vaut

$$q=\frac{P_e}{2^n}$$

$$q=\frac{5}{1\,024}\ \mathrm{V}$$

$$\boxed{q\approx 4{,}88\ \mathrm{mV}}$$

Une entrée de 100 mV correspond donc à 20 lx. Le quotient avant troncature vaut

$$\frac{U_e}{q}=\frac{0{,}100\times1\,024}{5}$$

Il vaut 20,48. Sa partie entière vaut 20, soit la somme des poids 16 et 4.

$$\boxed{N_{100}=(20)_{10}}$$

$$\boxed{N_{100}=(0000010100)_2}$$

### QA.5

#### Solution

Le mot de commande du gradateur a ses bits à 1 aux rangs 7, 5, 4 et 2, comptés depuis la droite à partir du rang 0.

$$(0010110100)_2=2^7+2^5+2^4+2^2$$

La valeur décimale est **180**. Sur le DTS3, l’horizontale d’ordonnée 180 coupe la courbe à l’abscisse **30 % d’éclairement environ**.

### QA.6

#### Solution

La photodiode convertit la lumière en courant. Le montage amplificateur transforme ce faible courant en tension adaptée au CAN et le filtre limite le bruit. Le CAN fournit une mesure numérique au contrôleur. Celui-ci tient compte de la commande manuelle, de la consigne, de la présence et de la lumière ambiante pour calculer la gradation.

Le bus DALI transmet l’ordre aux gradateurs adressés, qui règlent la puissance des LED. **Les deux zones peuvent ainsi être réglées séparément** pour tenir compte de l’apport de lumière naturelle sous les puits de lumière.

## Partie B — Comment piloter le système à distance ?

### QB.1

#### Solution

Le DTS4 indique **Ethernet Gigabit, Wi-Fi bibande à 2,4 et 5 GHz (802.11ac à 5 GHz) et Bluetooth 5.0 avec BLE** (Bluetooth basse consommation). La passerelle de l’école utilise la liaison Ethernet filaire.

### QB.2

#### Solution

Dans l’adressage IPv4 par classes du DTS5, la classe B impose les deux premiers bits à `10`. Sur les 16 bits du préfixe, 14 restent variables. Les 16 derniers bits identifient les hôtes. On réserve deux adresses par réseau pour le réseau lui-même et pour la diffusion.

$$N_{\text{réseaux}}=2^{14}$$

$$N_{\text{hôtes}}=2^{16}-2$$

On dispose de **16 384 réseaux de classe B et de 65 534 hôtes par réseau**.

### QB.3

#### Solution

Le masque `255.255.0.0` conserve les deux premiers octets du réseau `172.16.0.0`. L’adresse de diffusion est `172.16.255.255`. Les adresses attribuables vont donc **de `172.16.0.1` à `172.16.255.254`** incluses.

Dans le DTS6, l’adresse MAC `28:47:E6:D5:62:44` correspond à **`172.16.48.41`**. Le statut `Static` et l’absence d’échéance indiquent une attribution fixe à la passerelle tant que cette configuration est conservée.

### QB.4

#### Solution

L’attribut `method="get"` de la balise `<form>` du DTS7 indique la **méthode HTTP GET**.

### QB.5

#### Solution

Le navigateur appelle la page **`save_seuil.php`**, désignée par l’attribut `action`. Il ajoute après `?` les couples `nom=valeur` séparés par `&`. Les champs affichent 250 pour la zone 1 et 300 pour la zone 2. Seul le bouton utilisé transmet sa valeur sous le nom `btn`.

Avec la convention HTTP du DTS8 et le formulaire à la racine du site, **Valider** produit

`http://www.serverdali.fr/save_seuil.php?Z1=250&Z2=300&btn=Valider`

**Annuler** produit

`http://www.serverdali.fr/save_seuil.php?Z1=250&Z2=300&btn=Annuler`

Les deux boutons sont de type `submit`. Le traitement de l’annulation revient donc au serveur.

### QB.6

#### Solution

Depuis un navigateur relié au réseau de l’école, l’utilisateur règle les seuils des deux zones sur la page web. Le serveur reçoit les valeurs et l’action choisie. En cas de validation, la passerelle Raspberry Pi, joignable à son adresse IP fixe par Ethernet, assure la liaison avec le bus grâce à la carte AL DALI HAT. Les ordres de gradation sont adressés aux équipements de la zone concernée. **Le réglage à distance est possible sans intervenir sur chaque luminaire.**

## Bilan

L’isolation extérieure en mousse rigide porte la résistance de la paroi à **7,62 m²·K/W**. Le scénario 2 satisfait les critères de l’étude thermique. Pour la salle de jeux, **41 luminaires** assurent la couverture centrale recherchée parmi les implantations étudiées. La mesure d’éclairement et les ordres DALI permettent d’adapter la puissance par zone, avec des seuils réglables depuis le réseau de l’école.
