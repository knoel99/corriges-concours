# Bac technologique STI2D — Corrigé — Bac STI2D 2024 EE - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/436acc23df61f7dc23feb8921d95ff6970c98e54#diff-16e7dba31c3560aa43d7fd7ce764db2d3823960bfefb51c7bb6bb9314e5a4eb0) |

## Présentation du sujet

Un processeur chauffe lorsqu’il calcule. Le Q.RAD met cette chaleur à la disposition des occupants d’un logement pendant que des entreprises achètent des heures de calcul. Comment répondre à la demande de chauffage et livrer les résultats informatiques, même en cas de coupure de courant dans le local serveur ?

L’épreuve d’ingénierie, innovation et développement durable dure **4 h** et comporte **29 questions**. Les deux parties sont indépendantes et obligatoires, à traiter sur des copies séparées. Les documents réponses sont à rendre avec la copie. La calculatrice en mode examen actif ou sans mémoire de type collège est autorisée.

- **Partie commune, 2 h 30 et 12 points (Q1.1 à Q2.11).** Comparer les radiateurs, compléter les chaînes et le chronogramme, calculer des consommations, lire une trame IP et sélectionner un matériau.
- **Énergies et Environnement, 1 h 30 et 8 points (QA.1 à QD.4).** Dresser le bilan de la baie, choisir l’alimentation de secours, compléter le graphe d’état et étudier les courbes de régulation.

**Gestion du temps.** Les questions Q1.3, Q1.4 et Q2.1 demandent surtout de bien suivre les flèches. Réserver davantage de temps au chronogramme de Q2.5 et au bilan de QA.2. Garder quelques minutes pour vérifier les unités et relire les deux conclusions.

## Partie commune — Le radiateur numérique Q.RAD, une solution de chauffage innovante

Les documents techniques (DT) décrivent les services rendus et le fonctionnement du radiateur. Les documents réponses (DR) rassemblent les tableaux et les schémas à compléter.

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

On passe du besoin de l’occupant aux composants de l’appareil. **Rappel de cours.** Une fonction technique s’exprime par un verbe à l’infinitif. Un composant est la pièce qui réalise cette fonction. Dans une chaîne de puissance, les flèches indiquent la nature et le sens du transfert d’énergie.

### Q1.1

> [!INDICATION]
> Repérer dans le DT1.1 les bénéficiaires du dispositif. Que devient la chaleur lorsque les calculs sont effectués dans un centre de données ou dans un logement ?

#### Solution

- **Environnemental.** La chaleur issue des calculs se substitue à une partie du chauffage. Déporter les calculs dans les logements limite les besoins en nouveaux centres de données et en refroidissement de ces centres.
- **Sociétal.** Les occupants bénéficient d’une chaleur douce, silencieuse, réglable sur place ou à distance. Le remboursement de l’électricité facilite l’accès au confort thermique.
- **Économique.** Carnot Computing vend des heures de calcul aux entreprises, au tarif de 0,25 € par heure indiqué dans le DT1.1. Elle rembourse aux occupants l’électricité consommée par les radiateurs.

**Une même dépense d’électricité rend deux services utiles, le calcul et le chauffage.**

> [!METHODE]
> Pour chaque pilier du développement durable, associer un fait technique à une conséquence. Écrire seulement « écologique » ne précise ni la ressource économisée ni le mécanisme de l’économie.

### Q1.2

> [!INDICATION]
> Classer séparément la puissance disponible, les services rendus et le coût pour l’occupant.

> [!INDICATION]
> Pour la surface, les documents donnent deux intervalles. Choisir le même indicateur pour chacun.

#### Solution

Dans le DR1.1, « + » désigne l’avantage pour l’utilisateur, « − » le désavantage et « = » une prestation comparable. Les surfaces moyennes sont les milieux des plages annoncées dans les DT1.1 et DT1.2.

$$S_{\mathrm{moy}}=\frac{S_{\min}+S_{\max}}{2}$$

$$S_{\mathrm{Q.RAD}}=\frac{14+27}{2}\ \mathrm{m^2}$$

$$S_{\mathrm{inertie}}=\frac{15+19}{2}\ \mathrm{m^2}$$

```text
Critère               Q.RAD             Basse consommation
────────────────────  ────────────────  ──────────────────────────
Puissance de chauffe  −  500 W          +  1 500 W
Chaleur douce         =  oui            =  oui
Pilotage à distance   =  oui            =  en général
Surface moyenne       +  20,5 m²        −  17 m²
Économies à l’usage   +  remboursement  −  à la charge de l’usager
Prix d’achat          −  4 000 €        +  400 à 2 000 €
```

**D’après les surfaces annoncées, le Q.RAD couvre en moyenne 3,5 m² de plus et son chauffage est gratuit à l’usage pour l’occupant.** Sa puissance maximale est plus faible et son investissement initial plus élevé. Les économies sur la facture peuvent compenser ce surcoût avec le temps.

La pièce de 24 m² se situe dans la plage de 14 à 27 m² du Q.RAD. La simulation permettra de vérifier le confort obtenu.

> [!PIEGE]
> Un remboursement change la facture de l’occupant. Pour conclure à une baisse de la consommation physique, il faudrait comparer les kilowattheures dans les mêmes conditions de chauffage.

### Q1.3

> [!INDICATION]
> Suivre sur le diagramme de blocs internes du DT1.4 le chemin qui aboutit à la pièce chauffée. Où commence le transfert de chaleur ?

#### Solution

- **Convertir.** Le **processeur** monté sur la carte mère dissipe sous forme thermique l’énergie électrique consommée pendant les calculs.
- **Transmettre.** Le **dissipateur thermique** reçoit la chaleur du processeur et la diffuse dans le local.

Le DT1.4 relie directement le processeur au dissipateur, puis le dissipateur à la pièce. La carte mère figure déjà dans le bloc « Distribuer ».

### Q1.4

> [!INDICATION]
> Regarder le point de départ de chaque trait de rappel sous le DR1.2. La flèche désigne-t-elle l’entrée ou la sortie du bloc ?

#### Solution

Les quatre flèches repérées dans le DR1.2 se lisent de gauche à droite.

```text
Liaison                     Nature du flux de puissance
─────────────────────────   ───────────────────────────
Réseau → alimentation       Électrique
Alimentation → carte mère   Électrique
Carte mère → processeur     Électrique
Processeur → dissipateur    Thermique
```

**Le flux change de nature dans le processeur.** Du dissipateur au local, il reste thermique.

L’alimentation abaisse et redresse la tension du réseau. Un courant continu reste une forme de transport d’énergie électrique. Les trois premiers transferts portent donc la même indication.

> [!PIEGE]
> La consigne de température et les ordres du microcontrôleur circulent dans la chaîne d’information. Les quatre cases de Q1.4 correspondent à la chaîne de puissance.

### Q1.5

> [!INDICATION]
> Préciser ce que l’on compare au radiateur classique. S’agit-il du fonctionnement de l’appareil ou de l’usage que ses clients en font ?

#### Solution

**Rappel de cours.** Une innovation incrémentale améliore un produit ou un procédé existant. Une innovation de rupture transforme profondément l’usage ou l’organisation d’un service.

Le Q.RAD adapte la fréquence de ses processeurs au besoin de chaleur. La vente du service informatique finance le chauffage de l’usager. **À l’échelle du service proposé, c’est une innovation de rupture** car les entreprises peuvent désormais faire exécuter leurs calculs dans les logements.

À l’échelle du seul appareil de chauffage, on peut également défendre une **innovation incrémentale**. La fonction de chauffage électrique régulé est conservée, avec une nouvelle source de chaleur utile.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

On étudie une pièce de 24 m² pour laquelle l’occupant souhaite 19,5 °C. Il faut relier la baisse des déperditions à la commande des processeurs, puis à la quantité de calculs que l’entreprise peut vendre.

**Rappel de cours.** La conduction est un transfert de chaleur à travers un matériau. Pour une couche plane d’épaisseur uniforme, la résistance thermique en K/W dépend de l’épaisseur, de la conductivité et de l’aire traversée. À différence de température donnée, une résistance plus grande limite la puissance thermique transférée.

### Q2.1

> [!INDICATION]
> Dans le DT1.5, partir du mur 2, suivre l’agrandissement de « Conduction 1 » puis traduire les trois champs en grandeurs physiques à l’aide de leurs unités.

#### Solution

Le bloc « Conduction 1 » du mur 2, dans le DT1.5, utilise trois paramètres.

- La **surface du mur**, en m², est calculée par `long_mur*haut_mur`.
- L’**épaisseur de béton**, en m, est représentée par `larg_beton`.
- La **conductivité thermique du béton**, en W/(m·K), est désignée par `coef_cond_beton`.

L’aire se mesure parallèlement au mur. L’épaisseur se mesure dans la direction du flux, perpendiculairement au mur.

### Q2.2

> [!INDICATION]
> Le DT1.6 distingue la fenêtre, la porte vitrée et les dimensions de la pièce. Quel élément le bloc encadré du DT1.5 représente-t-il exactement ?

#### Solution

Le bloc « Conduction 1 » du DR1.3 correspond à une vitre de la fenêtre 1. Sa surface est le produit de la hauteur par la largeur.

$$
\begin{aligned}
S&=h\ell\\
S&=1{,}1\times1{,}7\ \mathrm{m^2}\\
S&=\boxed{1{,}87\ \mathrm{m^2}}.
\end{aligned}
$$

L’épaisseur à saisir est celle d’une seule vitre du DT1.6.

$$\boxed{e=0{,}04\ \mathrm{m}}$$

Le champ de conductivité conserve la valeur symbolique `coef_cond`.

La seconde vitre a son propre bloc « Conduction 2 ». Chacune des deux vitres présente la même surface et possède sa propre épaisseur.

> [!PIEGE]
> Additionner les surfaces de la fenêtre et de la porte vitrée modifierait deux éléments que le modèle traite séparément.

### Q2.3

> [!INDICATION]
> Repérer sur le DT1.7 le moment le plus froid de la journée. Comparer l’amplitude des variations des deux températures et la position de la courbe intérieure par rapport à la consigne.

> [!INDICATION]
> Dans la loi de conduction, faire varier chaque paramètre séparément en maintenant le même écart de température entre les faces.

#### Solution

Sur les 24 h du DT1.7, l’extérieur descend vers 3 à 4 °C à 6 h puis remonte près de 20 °C vers 16 h. L’intérieur évolue beaucoup moins, entre environ 18 et 20 °C. **La température intérieure reste proche de la consigne**, un peu en dessous aux heures froides et légèrement au-dessus en milieu d’après-midi.

La consigne tracée est voisine de 19 °C. La simulation montre donc un bon suivi de cette consigne, sans établir que les 24 m² restent en permanence à 19,5 °C, la température souhaitée.

Pour une vitre plane, la valeur du flux thermique par conduction, à écart de température fixé, est donnée par

$$\Phi=\frac{\lambda S}{e}\lvert\Delta T\rvert.$$

On complète le DR1.3 en modifiant un seul paramètre à la fois.

- **Conductivité thermique $\lambda$ (−).** Un matériau moins conducteur réduit le flux.
- **Épaisseur $e$ (+).** Une vitre plus épaisse augmente la résistance thermique.
- **Surface $S$ (−).** Réduire l’aire traversée diminue le flux.

On retrouve les trois sens d’évolution à partir de la résistance d’une vitre.

$$R_{\mathrm{th}}=\frac{e}{\lambda S}$$

$$\Phi=\frac{\lvert\Delta T\rvert}{R_{\mathrm{th}}}$$

Doubler l’épaisseur à matériau et surface inchangés double la résistance et divise par deux le flux de conduction dans cette couche. Ce facteur ne s’applique pas directement à toutes les pertes de l’appartement.

### Q2.4

> [!INDICATION]
> Partir du premier losange déjà complété. Que sait-on de l’écart quand on suit la branche « non » ?

> [!INDICATION]
> Classer les seuils par ordre décroissant et choisir les signes de comparaison à partir des bornes incluses dans le tableau.

#### Solution

Le DR1.4 utilise l’écart signé entre la consigne et la température ambiante.

$$\varepsilon=\theta_c-\theta_a$$

Chaque réponse « non » conduit au test suivant. Chaque affectation de la fréquence conduit à la fin de l’algorigramme.

```text
Début
  Lire θa puis θc
  ε ← θc − θa
  Si ε > 2 °C alors
      Fu ← Fmax
  Sinon si ε > 1 °C alors
      Fu ← 0,8 × Fmax
  Sinon si ε > 0,5 °C alors
      Fu ← 0,6 × Fmax
  Sinon
      Fu ← 0,4 × Fmax
  Fin si
Fin
```

**Le dernier cas couvre tous les écarts inférieurs ou égaux à 0,5 °C**, y compris lorsque la pièce est plus chaude que la consigne.

Malgré la formulation de la dernière ligne du tableau de l’énoncé, le DR1.4 ne prévoit aucun test supplémentaire après le seuil de 0,5 °C. Le DR1.5 corrigé le confirme à 6 h 15 avec un écart positif de 0,2 °C et une fréquence de 40 %.

Par exemple, pour un écart de 1 °C, la réponse aux deux premiers tests est « non ». Le troisième est vrai, donc on affecte 60 % de la fréquence maximale. Pour 0,5 °C, les trois tests échouent et on affecte 40 %.

> [!PIEGE]
> L’écart est signé. Prendre une valeur absolue ferait augmenter la puissance de chauffe quand la pièce devient trop chaude.

### Q2.5

> [!INDICATION]
> Distinguer la courbe en marches de la température désirée et la courbe en pointillés de la température ambiante. Aux changements de consigne, utiliser la nouvelle valeur.

> [!INDICATION]
> Un changement de fréquence peut se produire entre deux colonnes du tableau. Chercher les températures ambiantes qui correspondent aux seuils de Q2.4, puis lire leurs heures de franchissement.

#### Solution

Sur le DR1.5, à 7 h 15, la consigne vaut 19,5 °C. On lit 17,3 °C sur les pointillés.

$$\varepsilon=(19{,}5-17{,}3)\,^\circ\mathrm{C}$$

L’écart de 2,2 °C dépasse le premier seuil. À 9 h, la consigne redescend alors que la pièce est encore chaude. L’écart devient négatif et on suit la dernière branche.

```text
Heure     Désirée (°C)   Ambiante (°C)   Écart (°C)   Fu / Fmax
───────   ────────────   ─────────────   ──────────   ─────────
6 h 15            16,5            16,3          0,2        40 %
6 h 45            19,5            16,3          3,2       100 %
7 h 15            19,5            17,3          2,2       100 %
7 h 45            19,5            18,5          1,0        60 %
8 h               19,5            19,0          0,5        40 %
8 h 30            19,5            19,5          0,0        40 %
9 h               16,5            19,7         −3,2        40 %
9 h 30            16,5            19,2         −2,7        40 %
10 h 30           16,5            17,5         −1,0        40 %
```

Le chronogramme se lit en paliers. Entre 7 h 15 et 7 h 45, la température ambiante franchit 17,5 °C vers 7 h 20. L’écart atteint alors 2 °C et la commande passe à 80 %.

```text
100 %          ┌──────┐
 80 %          │      └────┐
 60 %          │           └──┐
 40 % ─────────┘              └────────────────────────────────────
      6 h      A      B    C  D                                11 h
```

Le palier initial est à 40 %. On monte en **A** à 6 h 45 (100 %), puis on redescend en **B** vers 7 h 20 (80 %), en **C** vers 7 h 45 (60 %) et en **D** vers 8 h (40 %). À 9 h, la baisse de consigne maintient la fréquence au minimum. On prolonge ce palier jusqu’à 11 h à consigne inchangée.

**Le niveau le plus utilisé est 40 % de la fréquence maximale**, pendant environ 3 h 45 sur 5 h.

Pour retrouver les heures de descente des marches, on isole la température ambiante.

$$\theta_{a,\mathrm{seuil}}=\theta_c-\varepsilon_{\mathrm{seuil}}$$

Tant que la consigne vaut 19,5 °C, les trois seuils correspondent à 17,5 °C, 18,5 °C et 19 °C sur les pointillés. Les deux périodes au régime minimal durent 45 min puis 3 h. Cela représente 75 % de la matinée.

> [!METHODE]
> Pour tracer une commande par paliers, reporter aussi les franchissements intermédiaires. Ne retenir que les heures du tableau ferait disparaître une marche entière.

### Q2.6

> [!INDICATION]
> Distinguer la durée du film, le temps nécessaire aux calculs et le nombre de jours de fonctionnement du radiateur.

> [!INDICATION]
> Exprimer la puissance en kilowatts et garder les heures comme unité de temps. Quelle donnée permet de convertir l’énergie totale en jours ?

#### Solution

**Rappel de cours.** Un appareil de 1 kW consomme 1 kWh en une heure. Les 1 h 38 correspondent à la projection du film. Seule la durée de calcul intervient ici.

Pour un Q.RAD, la puissance électrique moyenne vaut 0,425 kW et la durée de calcul du film est de 5 000 h.

$$
\begin{aligned}
E&=P_{\mathrm{moy}}\,t\\
E&=0{,}425\times 5\,000\ \mathrm{kWh}\\
E&=\boxed{2\,125\ \mathrm{kWh}}
\end{aligned}
$$

Avec la consommation journalière donnée de 10 kWh par radiateur, on obtient

$$
\begin{aligned}
N&=\frac{E}{E_{\mathrm{jour}}}\\
N&=\frac{2\,125}{10}\\
N&=212{,}5\ \text{jours}.
\end{aligned}
$$

**La durée estimée est de 212,5 jours, soit une fin de calcul au cours du 213ᵉ jour.** À puissance constante de 425 W, 5 000 h de marche continue représentent 208 jours et 8 h. Ce second calcul correspond à 10,2 kWh par jour, ce qui explique la différence entre les deux estimations.

Vérifions la consommation sur une journée complète à 425 W.

$$E_{24\,\mathrm{h}}=0{,}425\times24\ \mathrm{kWh}$$

La différence avec la moyenne journalière de l’énoncé est de 0,2 kWh. Ce faible écart s’accumule sur plus de deux cents jours.

> [!PIEGE]
> Les 5 000 h sont données pour chaque radiateur. Le calcul demandé concerne un seul appareil, sans multiplication par l’effectif du parc ni par le nombre de processeurs.

### Q2.7

> [!INDICATION]
> Combien de configurations peut prendre un octet ? Repérer celles où tous les bits de la partie hôte ont la même valeur.

> [!INDICATION]
> Pour l’adresse source du DT1.8, traiter chaque paire de chiffres hexadécimaux séparément, dans l’ordre de la trame.

#### Solution

**Rappel de cours.** Un masque de 24 bits fixe les trois premiers octets d’une adresse IPv4. Le dernier octet identifie l’hôte.

Sur le réseau `192.168.23.0/24`, les huit bits du dernier octet donnent 256 possibilités. L’adresse de réseau `192.168.23.0` et l’adresse de diffusion `192.168.23.255` sont réservées.

$$N_{\text{hôtes}}=2^8-2$$

**Les 254 adresses utilisables suffisent pour les 240 radiateurs.** Il reste 14 adresses disponibles.

Les quatre premiers octets du DT1.8 donnent l’adresse source.

```text
Hexadécimal   Calcul en base dix   Décimal
───────────   ──────────────────   ───────
C0                   12 × 16 + 0       192
A8                   10 × 16 + 8       168
00                    0 × 16 + 0         0
16                    1 × 16 + 6        22
```

**L’adresse source est `192.168.0.22`.** Avec le masque indiqué, cette adresse se trouve hors du sous-réseau annoncé pour le parc.

En hexadécimal, A vaut 10 et C vaut 12. Pour chaque octet, on multiplie le chiffre de gauche par 16 et on ajoute celui de droite.

### Q2.8

> [!INDICATION]
> Localiser le champ `wattmeter pulses count`. L’octet de longueur de l’en-tête indique combien d’octets de données lire.

> [!INDICATION]
> Reconstituer un seul entier, puis utiliser le nombre d’impulsions par kilowattheure. Pour le gain relatif, choisir la consommation qui servait de référence avant les travaux.

#### Solution

Après l’en-tête `07 04` du DT1.8, le compteur du wattmètre contient **`00 00 07 62`**, soit `0762` en hexadécimal en conservant les deux derniers octets.

$$
\begin{aligned}
n&=7\times16^2+6\times16+2\\
n&=1\,890\ \text{impulsions}.
\end{aligned}
$$

Le compteur fournit 300 impulsions par kilowattheure. Pour le relevé journalier, on obtient

$$E_{\mathrm{nouvelle}}=\frac{n}{300}\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{nouvelle}}=6{,}3\ \mathrm{kWh}}$$

**La nouvelle consommation est de 6,3 kWh par jour.**

Pour obtenir le gain en pourcentage, on rapporte les 3,7 kWh économisés par jour aux 10 kWh consommés initialement.

$$
\begin{aligned}
g&=\frac{E_{\mathrm{initiale}}-E_{\mathrm{nouvelle}}}{E_{\mathrm{initiale}}}\times100\\
g&=\frac{10-6{,}3}{10}\times100
\end{aligned}
$$

**Le gain énergétique est de 37 %.**

Pour vérifier le décodage, on peut repartir de la consommation finale. Les 6,3 kWh donnent bien 1 890 impulsions. Le quotient entier de 1 890 par 256 est 7 et le reste vaut 98, soit `62` en base seize. On retrouve ainsi les deux octets significatifs.

> [!PIEGE]
> Les octets d’une adresse IP donnent quatre nombres distincts. Les quatre octets du compteur donnent les chiffres d’un seul nombre. Le champ `07 04` annonce ce compteur et sa longueur.

### Q2.9

> [!INDICATION]
> Repérer l’unité portée par chaque axe du DT1.9. Pour chaque exigence, tracer une frontière et déterminer de quel côté garder les familles de matériaux.

#### Solution

Sur le diagramme d’Ashby du DT1.9, on retient la zone située au-dessus du seuil de 100 W/(m·°C), seuil inclus, et strictement à gauche de la verticale de prix 10 €/kg.

**Les trois familles retenues sont les alliages d’aluminium, de cuivre et de magnésium.**

La conductivité élevée favorise le transfert de chaleur du processeur vers le dissipateur. L’acier inoxydable est sous le seuil de conductivité. L’or et l’argent sont du côté des prix trop élevés. Les deux critères doivent être satisfaits ensemble.

> [!METHODE]
> Sur une échelle logarithmique, passer d’une graduation principale à la suivante multiplie ici la grandeur par dix. Pour ce tri, il suffit de repérer les deux limites, sans estimer de valeurs précises à l’intérieur des familles.

### Q2.10

> [!INDICATION]
> À volume fixé, quelle propriété du DT1.10 donne accès à la masse de métal utilisée ?

> [!INDICATION]
> Suivre les unités jusqu’à obtenir des kilogrammes de CO₂ pour une pièce entière.

#### Solution

Pour un volume $V$ de 2,5 dm³, la masse de chaque dissipateur dépend de la masse volumique $\rho$. On note $f$ l’empreinte par kilogramme d’alliage donnée par le DT1.10.

$$m=\rho V$$

$$M_{\mathrm{CO_2}}=mf$$

```text
Alliage    ρ (kg/dm³)  m (kg)  f (kg CO₂/kg)  Empreinte (kg CO₂)
─────────  ──────────  ──────  ─────────────  ──────────────────
Aluminium         2,7    6,75           12,5               84,38
Cuivre            8,9   22,25            5,3              117,93
Magnésium         1,8    4,50           23,5              105,75
```

**L’alliage d’aluminium minimise l’empreinte du dissipateur avec 84,38 kg de CO₂.** Le cuivre a le facteur d’émission par kilogramme le plus faible, mais sa masse élevée le pénalise à volume imposé.

Pour le cuivre, on obtient les deux produits suivants.

$$m_{\mathrm{Cu}}=8{,}9\times2{,}5\ \mathrm{kg}$$

$$M_{\mathrm{CO_2,Cu}}=22{,}25\times5{,}3\ \mathrm{kg}$$

L’empreinte du cuivre avant arrondi est de 117,925 kg de CO₂.

> [!METHODE]
> À volume commun, classer les matériaux par le produit de leur masse volumique et de leur empreinte massique donne le même ordre que le calcul complet. Pour donner l’empreinte de la pièce, il reste à multiplier par le volume.

### Q2.11

> [!INDICATION]
> Relier la diminution des déperditions au besoin de chauffage, puis à la fréquence des processeurs. Quel est le produit vendu par Carnot Computing ?

#### Solution

La meilleure isolation réduit les besoins de chauffage, ce qui explique l’économie d’électricité calculée en Q2.8. Une fois la température voulue atteinte, le radiateur maintient ses processeurs à faible fréquence. Il conserve une activité mais traite moins de données pendant la même durée.

Dans un **logement neuf bien isolé**, les faibles déperditions limitent la durée de fonctionnement à fréquence élevée. L’occupant consomme moins d’énergie, mais Carnot Computing dispose de moins de calculs à vendre pour amortir les radiateurs.

Dans un **logement ancien moins isolé**, la demande de chaleur plus soutenue maintient les processeurs plus longtemps à fréquence élevée. Ils peuvent ainsi effectuer davantage de calculs, dans la limite de la puissance de chauffe disponible.

**Les sites à besoin thermique important et régulier sont les plus intéressants** pour cette utilisation, par exemple les halls de piscines couvertes, les établissements scolaires en période de chauffe ou les ateliers industriels ayant besoin de chaleur à basse température.

## Partie spécifique — Gestion de l’énergie de la baie de brassage de l’immeuble

La baie au niveau du parking doit assurer la transmission et la sauvegarde des données malgré les coupures de courant et l’échauffement du local.

## Partie A — Structure et choix des constituants du local réservé au serveur

**Rappel de cours.** Le rendement est la part de la puissance absorbée qui remplit la fonction utile. Sur un diagramme de Sankey, la largeur des branches représente la puissance. À chaque séparation, la somme des puissances sortantes redonne la puissance entrante.

### QA.1

> [!INDICATION]
> Construire d’abord un seul étage type en comptant les appareils dans chaque appartement. Combien de fois cet étage se répète-t-il dans l’ensemble du parc ?

#### Solution

Chaque niveau comporte un F5, un F4 et un F2, soit 6, 5 et 2 radiateurs respectivement. Pour quatre bâtiments de six étages, le nombre de radiateurs vaut

$$
\begin{aligned}
N&=N_{\text{bâtiments}}\,N_{\text{étages}}\,(n_{F5}+n_{F4}+n_{F2})\\
N&=4\times6\times(6+5+2)\\
N&=312.
\end{aligned}
$$

À raison d’une liaison par radiateur, il faut diviser ce nombre par les 48 ports disponibles par commutateur.

$$\frac{312}{48}=6{,}5$$

**Il faut 7 commutateurs pour les 312 radiateurs.** Les 336 ports offrent une réserve de 24 liaisons.

Six commutateurs offriraient seulement 288 liaisons. Il manquerait donc 24 ports, soit la moitié d’un commutateur supplémentaire.

> [!PIEGE]
> Les 240 radiateurs de Q2.7 servent à vérifier un plan d’adressage. Pour la partie spécifique, repartir de la répartition par logements donnée dans sa propre mise en situation.

### QA.2

> [!INDICATION]
> Reprendre la branche déjà tracée pour l’extracteur. Quelle fraction de la puissance placée à gauche aboutit dans chacune des deux branches de droite ?

> [!INDICATION]
> Pour les commutateurs, former d’abord la puissance d’entrée du groupe. Garder toutes les décimales jusqu’au calcul des sommes.

#### Solution

Pour chaque équipement, le rendement $\eta$ fixe la part utile de la puissance absorbée. La différence est dissipée sous forme de chaleur.

$$P_{\mathrm{u}}=\eta P_{\mathrm{abs}}$$

$$P_{\text{rejetée}}=P_{\mathrm{abs}}-P_{\mathrm{u}}$$

Le tableau donne les branches du diagramme de Sankey du DRS2.1. Les puissances rejetées rejoignent la sortie haute, les puissances utiles la sortie basse.

```text
Équipement      Absorbée (W)  Rendement  Rejetée (W)  Utile (W)
──────────────  ────────────  ─────────  ───────────  ─────────
7 commutateurs         6 020       95 %          301      5 719
Rafraîchisseur           570       86 %        79,80     490,20
Extracteur                23       80 %         4,60      18,40
Modem                      5       95 %         0,25       4,75
Pare-feu                  19       92 %         1,52      17,48
Serveur                  400       93 %           28        372
Contrôleur                 8       75 %            2          6
──────────────  ────────────  ─────────  ───────────  ─────────
Total                  7 045          —       417,17   6 627,83
```

**Les équipements fournissent environ 6 628 W utiles et dissipent 417 W dans le local.** Les deux sorties totalisent bien 7 045 W.

Les sept commutateurs absorbent chacun 860 W et en dissipent 5 % sous forme de chaleur.

$$P_{\mathrm{pertes,com}}=7\times860\times(1-0{,}95)\ \mathrm{W}$$

Ces 301 W représentent à eux seuls plus de 70 % des pertes recensées.

> [!METHODE]
> Vérifier chaque ligne en additionnant les deux sorties. Pour le pare-feu, 17,48 W et 1,52 W redonnent 19 W. Vérifier ensuite les colonnes avec la même règle.

### QA.3

> [!INDICATION]
> Lire les deux extrémités de l’axe des temps du DTS2.1. Quelle durée sépare deux points successifs ?

> [!INDICATION]
> Chercher la plus basse des températures maximales autorisées. À quel instant la courbe du local franchit-elle ce seuil ?

#### Solution

La simulation du DTS2.1 s’étend sur 3 000 s. En comptant un pas par point pour les 50 000 points demandés, on obtient

$$
\begin{aligned}
\Delta t&=\frac{t_{\mathrm{fin}}-t_{\text{début}}}{N}\\
\Delta t&=\frac{3\,000}{50\,000}\ \mathrm{s}\\
\Delta t&=\boxed{60\ \mathrm{ms}}.
\end{aligned}
$$

Si les 50 000 points incluent les deux bornes, il y a 49 999 intervalles. Le pas reste de 60 ms à la précision retenue.

Avec les 500 W de pertes retenus pour la simulation, le garage reste vers 19 °C. Le local passe d’environ 36 °C à près de 44 °C et franchit 40 °C vers 700 s. Le modem, le pare-feu et le contrôleur dépassent alors leur température maximale de fonctionnement.

**Le refroidissement est insuffisant dans les conditions simulées.** L’écart avec l’air du garage justifie son utilisation pour ventiler le local, avec un rafraîchisseur en complément pour maintenir la température sous 40 °C.

Le serveur accepte 45 °C, l’extracteur et les commutateurs 50 °C. Ils restent sous leurs limites sur cette courbe.

> [!PIEGE]
> La simulation utilise une hypothèse de 500 W de pertes. Le bilan de QA.2 donne les pertes des appareils du tableau. Conserver l’hypothèse propre à chaque étude.

## Partie B — Choix de la solution d’alimentation sans coupures (ASI)

Une alimentation sans interruption (ASI) doit alimenter les équipements au moment de la coupure et tenir pendant toute la durée demandée. Les deux vérifications utilisent des grandeurs différentes.

**Rappel de cours.** La puissance active s’exprime en W et la puissance apparente en VA. Le facteur de puissance relie ces deux grandeurs au même endroit du circuit. Le rendement relie les puissances actives de part et d’autre d’un appareil. Dans le DTS2.3, la capacité de secours est donnée en VAh.

### QB.1

> [!INDICATION]
> Suivre séparément les chemins de couleur du DTS2.2 pour le service normal, l’autonomie et la dérivation.

> [!INDICATION]
> Repérer le composant qui alimente la charge dans les deux premiers modes. Que devient sa source d’énergie lorsque le réseau disparaît ?

#### Solution

Dans une **alimentation sans interruption en ligne à double conversion**, l’onduleur fournit la tension de sortie en fonctionnement normal comme en secours. Le DTS2.2 distingue quatre composants.

- **A, redresseur-chargeur.** Il convertit l’alternatif du réseau en continu et recharge la batterie.
- **B, batterie.** Elle stocke l’énergie et alimente le circuit continu lors d’une coupure.
- **C, onduleur.** Il reconstitue une tension alternative de 230 V à partir du continu.
- **D, contacteur statique de dérivation.** Si la double conversion est indisponible, il transfère la charge vers la voie de dérivation alimentée par le réseau.

En service normal, l’énergie passe par A puis C. En secours, la batterie B alimente directement l’onduleur C. **La tension de sortie est régulée et le temps de basculement sur batterie est nul.** Les équipements informatiques sont ainsi protégés des perturbations du réseau en fonctionnement normal.

En contrepartie, les deux conversions diminuent le rendement. Les pertes augmentent la consommation et l’échauffement du local, ce qui impose une ventilation susceptible d’être bruyante.

> [!PIEGE]
> La voie D contourne le redresseur et l’onduleur. Elle exige une source alternative disponible. Son rôle est distinct de celui de la batterie qui assure l’autonomie.

### QB.2

> [!INDICATION]
> Comparer la liste des récepteurs de la question à celle du bilan de QA.2. Quels appareils faut-il réellement maintenir pendant la coupure ?

> [!INDICATION]
> Une fois la marge appliquée, rechercher dans la ligne de puissance du DTS2.3 le premier calibre qui couvre le besoin en watts.

#### Solution

Chaque appareil demande à l’ASI toute sa puissance absorbée, y compris la part qui sera ensuite dissipée.

On additionne les puissances du modem, du pare-feu, du serveur, du contrôleur et des sept commutateurs, puis on applique la marge de 10 % à cet ensemble.

$$
\begin{aligned}
P_{\mathrm{nom}}&=\sum_i n_i P_i\\
P_{\mathrm{nom}}&=(5+19+400+8+7\times860)\ \mathrm{W}\\
P_{\mathrm{nom}}&=6\,452\ \mathrm{W}.
\end{aligned}
$$

$$
\begin{aligned}
P_{\mathrm{requise}}&=1{,}10\,P_{\mathrm{nom}}\\
P_{\mathrm{requise}}&=7\,097{,}2\ \mathrm{W}.
\end{aligned}
$$

**Pour cette première estimation de 7,10 kW, on retient la SRT8KXLI ou la SRT8KRMXLI**, donnée pour 8 kW et 8 kVA dans le DTS2.3. Le calibre inférieur de 6 kW est insuffisant.

Une vérification indépendante consiste à repartir du total de QA.2 et à en retirer les deux appareils thermiques, absents de la liste à secourir.

$$P_{\mathrm{nom}}=(7\,045-570-23)\ \mathrm{W}$$

On retrouve les 6 452 W avant marge.

### QB.3

> [!INDICATION]
> Repérer la valeur de puissance qui remplace celle de la question précédente. Remonter de la puissance utile à la puissance absorbée puis à la puissance apparente.

> [!INDICATION]
> Convertir le temps demandé en heures avant de comparer la capacité calculée aux lignes « Option batterie ». Vérifier séparément le calibre de sortie de l’ASI.

#### Solution

**Rappel de cours.** D’après le DTS2.3, les deux relations de départ concernent des rapports différents.

$$\eta=\frac{P_{\mathrm{u}}}{P_{\mathrm{abs}}}$$

$$F_p=\frac{P_{\mathrm{abs}}}{S}$$

Comme ces deux rapports sont inférieurs à un, la valeur numérique de la puissance apparente en VA doit dépasser celle de la puissance utile en W.

La nouvelle estimation donne 8 050 W utiles. Avec le rendement $\eta$ de 94 % et le facteur de puissance $F_p$ de 0,98, les relations du DTS2.3 donnent

$$
\begin{aligned}
P_{\mathrm{abs}}&=\frac{P_{\mathrm{u}}}{\eta}\\
S&=\frac{P_{\mathrm{u}}}{\eta F_p}\\
S&=\frac{8\,050}{0{,}94\times0{,}98}\ \mathrm{VA}\\
S&\approx8\,738{,}6\ \mathrm{VA}.
\end{aligned}
$$

Pour 15 minutes de maintien, la capacité minimale selon la convention du catalogue vaut

$$
\begin{aligned}
Q_{\min}&=S\,t_{\mathrm{h}}\\
Q_{\min}&\approx8\,738{,}6\times\frac{15}{60}\ \mathrm{VAh}\\
Q_{\min}&\approx2\,185\ \mathrm{VAh}.
\end{aligned}
$$

La capacité de base de 1 805 VAh est insuffisante. **L’option avec un pack SRT192BP2, de 3 610 VAh au total**, est la première qui couvre le besoin.

**Le calibre de l’ASI doit aussi être revu.** Les 8 050 W utiles dépassent les 8 000 W de QB.2. Avec cette charge, il faut passer au calibre 10 kW du DTS2.3, **SRT10KXLI ou SRT10KRMXLI**.

On peut contrôler le choix de capacité par le calcul inverse, avec le modèle simplifié de l’énoncé.

$$t_{\mathrm{h}}=\frac{Q}{S}$$

$$t_{\mathrm{min}}\approx\frac{3\,610}{8\,738{,}6}\times60\ \mathrm{min}$$

Ce calcul donne environ 24,8 min théoriques, au-delà du quart d’heure demandé.

> [!PIEGE]
> Une capacité plus élevée permet de fournir de l’énergie plus longtemps. La puissance maximale en sortie dépend toujours du calibre de l’onduleur. Les deux conditions sont nécessaires.

### QB.4

> [!INDICATION]
> Sur le diagramme de Ragone, situer la durée voulue entre les droites de temps de décharge. Puis identifier les contraintes propres à une batterie de secours en poste fixe.

#### Solution

Sur un diagramme de Ragone, le quotient de l’énergie massique par la puissance massique a la dimension d’une durée.

$$t=\frac{E/m}{P/m}$$

Les kg se simplifient. Avec des Wh/kg et des W/kg, on lit des heures. Le quart d’heure recherché se trouve entre les droites de 6 min et de 1 h.

Le diagramme de Ragone et le tableau du DTS2.4 placent les 15 min demandées dans le domaine du **plomb-acide**, de 10 min à plusieurs dizaines d’heures. Le supercondensateur est limité ici à quelques minutes.

Le plomb présente une faible énergie massique, de 20 à 30 Wh/kg, mais la batterie reste à poste fixe. Les décharges profondes sont rares car le réseau alimente normalement la baie. Le nombre de cycles limité est donc peu pénalisant.

**Le plomb convient à ce secours de courte durée.** Son coût d’investissement comporte une part de 0,2 €/Wh pour l’énergie et de 0,8 €/W pour la puissance. La part liée à l’énergie est inférieure à celle indiquée pour le nickel ou le lithium.

## Partie C — Gestion du fonctionnement de l’extracteur et du rafraîchisseur

On distingue l’autorisation générale de marche et les commandes de chacun des deux appareils. **Rappel de cours.** Dans un graphe d’état, on part de l’état actif et on examine les conditions des flèches qui en sortent. Une commande à hystérésis utilise deux seuils distincts selon le sens d’évolution de la température.

### QC.1

> [!INDICATION]
> Partir du point initial du DRS2.2. Distinguer les boutons qui autorisent le fonctionnement des conditions qui agissent ensuite sur chacun des deux appareils.

> [!INDICATION]
> Pour chaque boucle d’hystérésis, suivre d’abord les flèches quand la température monte, puis quand elle redescend. Repérer les deux valeurs symétriques autour de la consigne.

#### Solution

Le graphe du DRS2.2 démarre dans `Etat_OFF`. Un bouton actionné vaut 1. Les trois dernières lignes illustrent les arrêts possibles lorsque le bouton de marche est relâché.

```text
Passage                               BP_ON   BP_OFF   ARU
───────────────────────────────────   ─────   ──────   ───
Arrêt → marche                            1        0     0
Marche → arrêt normal                     0        1     0
Marche → arrêt d’urgence                  0        0     1
Marche → arrêt par les deux boutons       0        1     1
```

Dans `Etat_ON`, les deux commandes `KM_Ext` et `KM_Raf` sont initialement à 0. Les demi-largeurs d’hystérésis valent 1 °C autour de 20 °C pour l’extracteur et 3 °C autour de 24 °C pour le rafraîchisseur.

```text
Commande              Condition de transition                   Seuil
────────────────────  ────────────────────────────────────────  ─────────
Extracteur 0 → 1      temperature > consigne_ext + epsilon_ext  T > 21 °C
Extracteur 1 → 0      temperature < consigne_ext - epsilon_ext  T < 19 °C
Rafraîchisseur 0 → 1  temperature > consigne_raf + epsilon_raf  T > 27 °C
Rafraîchisseur 1 → 0  temperature < consigne_raf - epsilon_raf  T < 21 °C
```

**Tant qu’aucune condition de transition n’est satisfaite, chaque appareil conserve son état.** L’extracteur fonctionne donc encore quand le rafraîchisseur vient le renforcer.

**Vérification sur un cycle.** En partant de 18 °C avec les deux appareils au repos, une montée à 23 °C enclenche l’extracteur seul. À 28 °C, les deux appareils fonctionnent. Quand on revient à 23 °C, les deux restent en marche. À 20 °C, seul l’extracteur fonctionne encore. Un retour à 18 °C arrête aussi l’extracteur.

> [!METHODE]
> La même température de 23 °C donne deux états possibles du rafraîchisseur. C’est l’effet mémoire de l’hystérésis. Cet écart entre seuil de marche et seuil d’arrêt évite les commutations répétées au voisinage d’une seule valeur.

### QC.2

> [!INDICATION]
> Traduire les conditions de changement d’état en logique booléenne. Essayer séparément chaque bouton d’arrêt, puis examiner ce qui se passe si une demande de marche est simultanée.

#### Solution

Avec les boutons actifs à 1, $\neg$ inverse une valeur logique. L’opérateur $\land$ exige que toutes les conditions soient vraies. L’opérateur $\lor$ exige qu’au moins l’une le soit.

**La mise en marche** exige une impulsion sur `BP_ON`, sans demande d’arrêt normal ni d’arrêt d’urgence.

$$M=\mathrm{BP\_ON}\land\neg\mathrm{BP\_OFF}\land\neg\mathrm{ARU}$$

**L’arrêt** intervient si l’un ou l’autre des boutons d’arrêt est actionné.

$$A=\mathrm{BP\_OFF}\lor\mathrm{ARU}$$

L’arrêt est prioritaire même si le bouton de marche reste enfoncé. Après le démarrage, le système reste en marche quand on relâche `BP_ON`.

Appuyer sur `ARU` seul suffit donc à arrêter le système. Le même résultat est obtenu avec `BP_OFF` seul.

## Partie D — Contrôle de la température de la pièce

Une fois la climatisation autorisée, il faut mesurer la température, la comparer à la consigne et corriger l’écart. **Rappel de cours.** Une boucle fermée ramène la mesure de la sortie au comparateur. Pour juger sa réponse, on observe la rapidité, l’écart qui demeure après stabilisation et les éventuelles oscillations.

### QD.1

> [!INDICATION]
> Choisir deux points éloignés sur la caractéristique du DTS2.5. Identifier ce que représentent graphiquement la pente et l’ordonnée à l’origine.

> [!INDICATION]
> La grandeur mesurée est un courant. Convertir les milliampères en ampères et utiliser la tension pour obtenir la grandeur portée en ordonnée.

#### Solution

**Rappel de cours.** On cherche un modèle affine de la forme

$$R(\theta)=A\theta+B.$$

La résistance à 0 °C donne directement $B$. La pente $A$ mesure la variation de résistance pour un degré de plus.

Sur le DTS2.5, la sonde présente environ 1 000 Ω à 0 °C et 1 230 Ω à 50 °C. On en déduit l’ordonnée à l’origine et la pente du modèle affine.

$$
\begin{aligned}
B&=1\,000\ \Omega\\
A&=\frac{R_2-R_1}{\theta_2-\theta_1}\\
A&=\frac{1\,230-1\,000}{50-0}\ \Omega/{}^\circ\mathrm{C}\\
A&=4{,}6\ \Omega/{}^\circ\mathrm{C}.
\end{aligned}
$$

Avec $\theta$ en degrés Celsius et $R$ en ohms, la relation est

$$\boxed{R(\theta)=4{,}6\,\theta+1\,000}$$

Pour un courant de 20,3 mA sous 24 V, la loi d’Ohm puis l’inversion de la relation donnent

$$
\begin{aligned}
R&=\frac{U}{I}\\
R&=\frac{24}{0{,}0203}\ \Omega\\
R&\approx1\,182{,}3\ \Omega.
\end{aligned}
$$

$$
\begin{aligned}
\theta&=\frac{R-B}{A}\\
\theta&\approx\frac{1\,182{,}3-1\,000}{4{,}6}\,^\circ\mathrm{C}\\
\theta&\approx39{,}6\,^\circ\mathrm{C}.
\end{aligned}
$$

**La température du local est voisine de 40 °C.**

La lecture directe de la courbe donne un contrôle. À 40 °C, la résistance est un peu inférieure à 1 200 Ω, en accord avec la valeur déduite du courant.

> [!PIEGE]
> Le modèle affine est une approximation graphique. Un résultat au centième de degré donnerait une précision que la lecture de la caractéristique ne permet pas de justifier.

### QD.2

> [!INDICATION]
> Partir de la grandeur à réguler, à droite du DRS2.3. Quel composant la mesure ? Suivre ensuite le trajet de la commande depuis le comparateur jusqu’au local.

#### Solution

En partie D, l’API V350 reçoit l’autorisation de réguler dès 27 °C. Cette température de déclenchement est distincte de la consigne du thermostat.

Le thermostat fixe la consigne à l’entrée positive du comparateur. La sonde d’ambiance renvoie la température mesurée à son entrée négative. Le DRS2.3 se complète ainsi.

```text
Consigne du       +      Correcteur de
thermostat ──────► Σ ──► l’API V350 ──► Climatiseur ──► Local ──┬──► θ
                 − ▲                                            │
                   └────────── Sonde d’ambiance ◄───────────────┘
```

**Le correcteur agit sur le climatiseur en fonction de l’écart** entre la consigne et la température mesurée.

$$e=\theta_{\mathrm{consigne}}-\theta_{\text{mesurée}}$$

L’automate programmable industriel (API) V350 réalise la correction. La liaison GSM informe l’exploitant à distance et n’intervient pas dans la comparaison.

> [!METHODE]
> Pour contrôler le signe de la boucle, imaginer que la pièce se réchauffe à consigne constante. La température mesurée augmente, l’écart défini ci-dessus diminue et la commande de froid doit compenser l’échauffement.

### QD.3

> [!INDICATION]
> Sur chaque paire de graphes du DTS2.6, repérer la mise en marche sur la courbe du haut, puis observer la température sur celle du bas. Comparer l’écart final, les dépassements et le temps de stabilisation.

> [!INDICATION]
> Chercher deux réglages qui diffèrent par un seul gain. Quel changement permet d’isoler l’effet du terme intégral ? Et celui du terme dérivé ?

#### Solution

**Rappel de cours.** L’action proportionnelle dépend de l’écart instantané, l’intégrale tient compte des écarts accumulés et la dérivée dépend de leur vitesse de variation. On juge leur effet sur les courbes obtenues pour ce local.

**On choisit le paramétrage n° 3**, qui correspond à un correcteur proportionnel-intégral (PI).

$$
\begin{aligned}
K_p&=1\\
K_i&=0{,}001\\
K_d&=0
\end{aligned}
$$

Les quatre simulations du DTS2.6 ont la même consigne de 22 °C et le même gain proportionnel. Après le démarrage du climatiseur vers 1 500 s, elles se distinguent par leur retour à la consigne.

- **N° 1.** Sans action intégrale, la température se stabilise légèrement au-dessus de 22 °C. Une erreur statique persiste.
- **N° 2.** Avec un gain intégral de 0,01, dix fois celui du n° 3, la température descend vers 21 °C. Le rafraîchisseur s’arrête et la température remonte.
- **N° 3.** La température rejoint 22 °C vers 2 000 s et s’y maintient, sans oscillation visible.
- **N° 4.** À gains proportionnel et intégral identiques au n° 3, l’action dérivée de gain 100 ralentit ici l’approche de la consigne.

La montée initiale jusqu’à environ 27 °C est commune aux quatre essais. Elle précède l’action du climatiseur. Pour le réglage retenu, le retour au voisinage de 22 °C prend environ 500 s à partir de cette mise en marche, soit un peu plus de huit minutes.

> [!PIEGE]
> Une courbe qui traverse la consigne puis s’en écarte à nouveau n’est pas stabilisée. Vérifier qu’elle reste proche de la valeur demandée jusqu’à la fin de l’essai.

### QD.4

> [!INDICATION]
> Suivre le trajet d’un résultat depuis le radiateur jusqu’à sa sauvegarde. Pour chaque risque étudié, associer un moyen de protection et un résultat chiffré.

> [!INDICATION]
> Comparer le périmètre des équipements mentionné dans la mise en situation à celui du tableau de QB.2. La sauvegarde est-elle possible dans les deux cas ?

#### Solution

Les commutateurs assurent le transfert des résultats des Q.RAD et leur fournissent une partie de leur alimentation par les câbles Ethernet (PoE). L’ASI en ligne régule la tension et, en cas de coupure, la batterie prend le relais sans interruption. Dans le modèle de QB.3, l’ASI de 10 kW et l’option de 3 610 VAh couvrent les 15 min prévues pour terminer les traitements et sauvegarder les résultats sur le serveur local.

En fonctionnement normal, l’extracteur utilise d’abord l’air plus frais du garage. Le rafraîchisseur intervient ensuite. Avec le réglage n° 3, la température se stabilise vers 22 °C, sous la limite de 40 °C des appareils les plus sensibles. Les auxiliaires de refroidissement restent alimentés par le secteur, ce qui impose de vérifier la tenue thermique pendant une coupure.

**La sauvegarde pendant la coupure suppose que le serveur et sa liaison avec les radiateurs restent opérationnels et que la température demeure admissible.** Si seuls les commutateurs sont secourus, comme l’indique la mise en situation, le serveur peut s’arrêter. Les résultats sauvegardés peuvent être transmis à Carnot Computing pendant la coupure si la liaison externe reste disponible, ou après son rétablissement.

## Bilan

**Trois contrôles à retenir.**

1. **Rejouer les valeurs limites.** Reprendre Q2.4 avec un écart exactement égal à un seuil. Pour QC.1, essayer une même température pendant une montée puis pendant une descente. La première commande se déduit de l’écart instantané, la seconde exige de connaître l’état précédent.
2. **Faire un bilan sur le bon ensemble.** En QA.2, la somme des pertes et des puissances utiles doit rendre la puissance absorbée. En QB.2, seuls les appareils secourus entrent dans le calcul. En QB.3, il faut vérifier de nouveau la puissance lorsque la charge change, même si la capacité de la batterie suffit.
3. **Identifier ce qui est fixé avant de comparer.** En Q2.10, le volume imposé fait intervenir la masse volumique. En QD.3, les quatre essais ont le même gain proportionnel. Comparer les essais deux à deux permet d’isoler l’effet d’un réglage.

**Pour réviser**, refaire sans le tableau de réponses la conversion de Q2.8, les deux branches du Sankey pour le pare-feu et le calcul inverse de la sonde en QD.1.

Le résultat d’ensemble tient à deux conditions. La chaleur produite doit trouver un usage pour que le calcul déporté soit intéressant. La baie doit aussi conserver son alimentation et rester assez froide pour que le résultat du calcul parvienne au client.
