# Bac technologique STI2D — au format PDF 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/81389a1d81dca6652e1c3fb500fcbc4a8fbaea2b#diff-032296637ff742e8b880429ab471a9156b9a8e7647fe016619a8886cb45977e0) |

## Présentation du sujet

Comment faire jouer une pièce, un opéra et un concert symphonique dans la même salle de 832 places ? Le théâtre des Quinconces au Mans offre trois moyens d’agir sur le spectacle. La régie commande les projecteurs, le système CARMEN modifie la réverbération et une plateforme élévatrice transforme l’avant-scène.

L’épreuve d’enseignements technologiques transversaux (16ET2D, coefficient 8) dure **4 heures**. La calculatrice est autorisée. Les 32 questions se répartissent en deux parties indépendantes.

| Partie | Travail à mener | Temps conseillé |  
|---|---|---|  
| 1 | Lire les exigences du chantier, comparer deux ciments et proposer des améliorations | 1 h |  
| 2.1 | Comparer deux faisceaux puis contrôler la commande numérique des projecteurs | 50 min |  
| 2.2 | Suivre le traitement du son et lire une durée sur une courbe | 25 min |  
| 2.3 | Justifier les six colonnes, la course et la motorisation du monte-orchestre | 1 h 25 |  
| 2.4 et relecture | Rédiger la synthèse et vérifier les trois documents réponses | 20 min |

Le temps d’une manœuvre se calcule indépendamment de la puissance des moteurs. De même, un blocage sur le diamètre du faisceau LED n’empêche pas de traiter le DMX. Les questions 1.3, 2.1.5, 2.1.7 et 2.2.3 sont des points d’entrée rapides. La difficulté principale est de choisir la bonne grandeur de référence, du pourcentage d’émissions jusqu’à la puissance sur chaque arbre.

## Partie 1 — Impacts environnementaux de la construction du centre culturel

Le cahier des charges DT1 fixe les engagements. DT2 permet de vérifier l’un d’eux à partir des quantités réellement mises en œuvre.

**Rappel de cours.** Le développement durable associe les dimensions sociale, économique et environnementale. Pour chiffrer un impact, on multiplie une quantité par un facteur exprimé par unité de cette quantité. Les deux scénarios doivent rendre le même service.

### Q1.1
> [!INDICATION]
> Repérer qui bénéficie de chaque mesure du DT1 et à quel moment. Le chantier et la salle ouverte au public correspondent à deux phases différentes.

#### Solution

Deux engagements de la branche « Favoriser l’emploi et l’économie locale » concernent directement les personnes qui travaillent sur le chantier.

- **Formation qualifiante (1.3.1).** L’entreprise s’engage à former **20 personnes au métier de coffreur-bancheur**. Cette qualification reste utilisable après la fin des travaux.
- **Sous-traitance locale (1.3.2).** Des entreprises du territoire doivent participer à la construction. Les travaux soutiennent ainsi l’activité et l’emploi locaux.

La mesure de propreté du chantier (1.2.1), confiée à un responsable, a également un effet sur le cadre de vie des riverains en limitant les nuisances.

> [!PIEGE]
> Les boucles magnétiques et les espaces accessibles aux personnes à mobilité réduite sont des mesures sociales dont les spectateurs bénéficient pendant l’exploitation de la salle. La question s’arrête à la construction.

### Q1.2
> [!INDICATION]
> Sur le schéma de DT2, distinguer le CO₂ fourni par le combustible de celui que la matière première libère en se transformant.

> [!INDICATION]
> Pour chaque source, chercher quelle quantité le fabricant peut diminuer par tonne de ciment.

#### Solution

La cuisson du mélange de calcaire et d’argile forme le clinker. Deux phénomènes dégagent du CO₂ au cours de cette fabrication.

| Source de CO₂ | Part des émissions | Mesure de réduction décrite dans DT2 |  
|---|---:|---|  
| Combustion pour chauffer le four | 40 % | Réduire la consommation de charbon et de coke en substituant des combustibles alternatifs tels que pneus et résidus. Ces derniers représentent 30 % des combustibles. |  
| Décarbonatation du calcaire pendant la cuisson | 60 % | Pour une même masse de ciment, fabriquer moins de clinker en le remplaçant en partie par des ajouts, notamment des laitiers et des cendres. |

**La décarbonatation émet le plus de CO₂.** Changer de combustible laisserait subsister les rejets dus à la transformation du calcaire. Le fabricant prévoit que sa gamme à taux de CO₂ réduit représentera près de 60 % des ciments produits.

> [!METHODE]
> Associer chaque pourcentage à son dénominateur. Les 40 % et 60 % se partagent les émissions. Les 30 % décrivent la composition de l’approvisionnement en combustible. La prévision de 60 % porte sur le volume de production de la nouvelle gamme.

### Q1.3
> [!INDICATION]
> Distinguer le plancher de fondation des autres ouvrages en béton. Relever la désignation complète du liant de chaque lot.

#### Solution

Le radier est le plancher de fondation en béton armé. Son volume est déjà donné dans DT2. Les voiles et les autres planchers forment le second lot.

$$
V_{\mathrm{total}}=V_{\mathrm{radier}}+V_{\text{voiles et planchers}}
$$

$$
V_{\mathrm{total}}=(2\,800+12\,200)\ \mathrm{m^3}
$$

$$
\boxed{V_{\mathrm{total}}=15\,000\ \mathrm{m^3}}
$$

Le ciment utilisé dans les deux lots est le **CEM II/B-L 42,5 R**. L’indication C35/45 caractérise le béton du radier. C’est le repère B-L du ciment qui détermine la barre à lire dans le graphe.

### Q1.4
> [!INDICATION]
> Le dosage est exprimé par mètre cube de béton. Le graphe donne des émissions par tonne de ciment. Quelle conversion faut-il faire entre les deux ?

> [!INDICATION]
> Conserver la même masse de liant dans les deux colonnes de DR1. Dans DT2, deux barres portent la mention CEM II.

#### Solution

La dose de 300 kg de ciment par mètre cube correspond à 0,300 tonne par mètre cube. Pour l’ensemble du chantier,

$$
m_{\mathrm{ciment}}=V_{\mathrm{total}}\times\text{dosage}
$$

$$
m_{\mathrm{ciment}}=15\,000\times0{,}300\ \mathrm{t}
$$

$$
\boxed{m_{\mathrm{ciment}}=4\,500\ \mathrm{t}}
$$

Le CEM I émet 866 kg éq. CO₂ par tonne. Pour le CEM II/B-L, on lit 648 kg éq. CO₂ par tonne. La valeur 759 concerne le CEM II/A-L. En notant $f$ le facteur d’émission, le total vaut $E=mf$.

$$
\begin{aligned}
E_{\mathrm{I}}&=4\,500\times866\ \text{kg éq.}\,\mathrm{CO_2}\\
E_{\mathrm{II}}&=4\,500\times648\ \text{kg éq.}\,\mathrm{CO_2}
\end{aligned}
$$

**DR1 — Comparaison à volume et dosage identiques**

| Grandeur | Ciment standard CEM I | Ciment utilisé CEM II/B-L |  
|---|---:|---:|  
| Masse (t) | 4 500 | 4 500 |  
| Émissions par tonne (kg éq. CO₂/t) | 866 | 648 |  
| Émissions totales (kg éq. CO₂) | 3 897 000 | 2 916 000 |

Pour compléter la dernière ligne commune, on prend le total du ciment choisi et on retranche celui de la référence.

$$
\Delta E=E_{\mathrm{II}}-E_{\mathrm{I}}
$$

$$
\boxed{\Delta E=-981\,000\ \text{kg éq.}\,\mathrm{CO_2}}
$$

Le signe négatif traduit une économie de **981 t éq. CO₂**.

> [!METHODE]
> Contrôle indépendant du tableau. L’écart entre les deux barres est de 218 kg éq. CO₂ par tonne. En le multipliant par 4 500 tonnes, on doit retrouver la quantité évitée.

### Q1.5
> [!INDICATION]
> Identifier le scénario de départ. Pour quelle quantité d’émissions le mot « référence » impose-t-il de prendre 100 % ?

#### Solution

La diminution est positive lorsqu’on écrit l’économie réalisée en proportion des émissions initiales.

$$
r=\frac{E_{\mathrm{I}}-E_{\mathrm{II}}}{E_{\mathrm{I}}}\times100
$$

$$
r=\frac{981\,000}{3\,897\,000}\times100
$$

$$
\boxed{r\simeq 25{,}2\,\%}
$$

Le DT1, exigence 1.5, annonce une baisse de 22 % d’ici 2020. **Le résultat dépasse l’objectif de 3,2 points pour le ciment du chantier.** Il ne permet pas de calculer la réduction de l’empreinte totale du centre, qui inclut d’autres matériaux et les travaux.

> [!METHODE]
> La masse de ciment étant la même dans les deux scénarios, elle se simplifie dans le quotient. Le calcul direct avec les barres du graphe, $100\times(866-648)/866$, donne le même taux.

### Q1.6
> [!INDICATION]
> Examiner aussi les barres à droite du ciment retenu. Le graphe indique-t-il à lui seul si chaque ciment convient au radier ?

> [!INDICATION]
> Chercher ensuite deux autres leviers sur le chantier. Pour chaque proposition, préciser ce qu’elle économise en quelques mots.

#### Solution

**À performances vérifiées, le CEM III/B abaisserait les émissions**  
de 648 à 247 kg éq. CO₂/t. Ajuster les commandes éviterait le gaspillage de béton.  
Grouper les livraisons locales réduirait les kilomètres parcourus.  
Réemployer les coffrages limiterait l’achat de bois neuf et les déchets.

> [!METHODE]
> Le graphe permet de présélectionner plusieurs liants moins émetteurs. On lit 502 pour le CEM V/A, 461 pour le CEM III/A et 247 pour le CEM III/B, en kg éq. CO₂/t. Il faudrait encore vérifier leur résistance et leur durabilité dans l’ouvrage. La réponse tient en quatre lignes en ne gardant qu’un exemple de liant.

## Partie 2 — Adaptation des infrastructures en fonction de la demande

Trois études se succèdent. La première part de la lumière reçue sur scène et remonte aux octets transmis depuis la régie. La deuxième suit le trajet du son. La troisième relie les mouvements de la plateforme aux caractéristiques de deux motoréducteurs.

## 2.1 — Étude de l’éclairage scénique

**Rappel de cours.** Le flux lumineux se mesure en lumens (lm). L’éclairement est un flux reçu par unité de surface. Un lux correspond à un lumen par mètre carré. L’efficacité lumineuse indique combien de lumens le projecteur fournit par watt électrique consommé.

### Q2.1.1
> [!INDICATION]
> Sur DT3, repérer d’abord la distance et la couleur, puis distinguer la largeur totale de la tache de la distance entre son centre et son bord.

> [!INDICATION]
> Si la graduation du dessin est difficile à lire, utiliser l’exemple à 3 m. Dans un faisceau conique, le diamètre est proportionnel à la distance.

#### Solution

Pour la LED, la colonne 5 m de la ligne « White » donne **150 lx**. L’exemple en bleu sert à lire la géométrie du cône commun aux couleurs. La largeur de 0,80 m à 3 m conduit au diamètre estimé à 5 m.

$$
\frac{d_{\mathrm{LED}}}{5}\simeq\frac{0{,}80}{3}
$$

$$
d_{\mathrm{LED}}\simeq 1{,}33\ \mathrm{m}
$$

Pour l’halogène MFL, le tableau inférieur donne directement **2,16 m de diamètre et 947 lx**. Les puissances électriques à relever sont 21 W pour la LED et 500 W pour l’halogène.

Le modèle de DR1 assimile la tache à un disque éclairé uniformément. On calcule successivement

$$
\begin{aligned}
S&=\pi\left(\frac{d}{2}\right)^2\\
F&=S\,E\\
F_e&=\frac{F}{P}
\end{aligned}
$$

**LED PAR 64.** On conserve le rapport des distances dans le calcul de surface.

$$
S_{\mathrm{LED}}\simeq\pi\left(\frac{0{,}80\times5}{2\times3}\right)^2\ \mathrm{m^2}
$$

$$
\begin{aligned}
S_{\mathrm{LED}}&\simeq 1{,}3963\ \mathrm{m^2}\\
F_{\mathrm{LED}}&\simeq 1{,}3963\times150\ \mathrm{lm}\\
F_{e,\mathrm{LED}}&\simeq\frac{209{,}44}{21}\ \mathrm{lm/W}
\end{aligned}
$$

**Halogène PAR 64 MFL.** Le rayon vaut 1,08 m.

$$
S_{\mathrm{hal}}=\pi\times1{,}08^2\ \mathrm{m^2}
$$

$$
\begin{aligned}
S_{\mathrm{hal}}&\simeq 3{,}6644\ \mathrm{m^2}\\
F_{\mathrm{hal}}&\simeq 3{,}6644\times947\ \mathrm{lm}\\
F_{e,\mathrm{hal}}&\simeq\frac{3\,470{,}14}{500}\ \mathrm{lm/W}
\end{aligned}
$$

**DR1 — Résultats à 5 m**

| Projecteur | Puissance (W) | Surface (m²) | Éclairement (lx) | Flux (lm) | Efficacité (lm/W) |  
|---|---:|---:|---:|---:|---:|  
| LED PAR 64 | 21 | 1,40 | 150 | 209 | **9,97** |  
| Halogène PAR 64 MFL | 500 | 3,66 | 947 | 3 470 | **6,94** |

Le flux calculé de l’halogène est voisin des 3 400 lm annoncés pour la lampe MFL. Le tableau demandé repose sur le produit de la surface par l’éclairement du relevé à 5 m.

> [!METHODE]
> On peut contrôler la lecture du diamètre LED avec l’angle d’ouverture de 15°. Le demi-angle du cône vaut 7,5°. Le calcul $2\times5\times\tan(7{,}5^\circ)$ donne environ 1,32 m. Le petit écart avec 1,33 m est cohérent avec la précision du schéma. L’efficacité s’interprète donc comme une valeur voisine de 10 lm/W.

### Q2.1.2
> [!INDICATION]
> Comparer d’abord les lumens obtenus pour un watt. Se demander ensuite ce que verrait le metteur en scène si on remplaçait un seul projecteur par un seul autre au même endroit.

#### Solution

**Je privilégie la LED** pour les effets compatibles avec ses 150 lx à 5 m.  
Elle délivre environ 10 lm/W contre 6,94 pour l’halogène, d’où une économie à flux égal.  
Ses 20 000 h de vie contre 1 000 h limitent les remplacements et les déchets.  
L’halogène éclaire davantage et couvre une surface plus grande par appareil.

> [!PIEGE]
> Le rapport des puissances de 500 W et 21 W concerne deux appareils qui produisent des flux très différents. On ne peut pas en déduire directement l’économie d’énergie pour un même spectacle.

### Q2.1.3
> [!INDICATION]
> Utiliser les pointillés verticaux de DR1 pour relever les deux tensions exactement au même instant. Commencer par le premier plateau à gauche.

> [!INDICATION]
> Calculer aussi la différence pendant le creux de 1 V et pendant la pointe de 1 V avant de décider où placer les fronts.

#### Solution

La tension demandée est la différence $u_d=u_+-u_-$. On garde le même ordre de soustraction du début à la fin.

| Situation sur DR1 | Data+ (V) | Data− (V) | Différence (V) |  
|---|---:|---:|---:|  
| Data+ haut, sans parasite | 5 | 0 | +5 |  
| Data+ bas, sans parasite | 0 | 5 | −5 |  
| Creux commun | −1 | 4 | −5 |  
| Pointe commune | 6 | 1 | +5 |

On part de +5 V. La première plage à −5 V dure deux fois plus longtemps que la plage haute initiale. Les petites impulsions n’ajoutent aucun front.

**DR1 — Tension différentielle à tracer de gauche à droite**

```text
+5 V ───┐       ┌───┐   ┌───┐   ┌─────
        │       │   │   │   │   │
−5 V    └───────┘   └───┘   └───┘       temps →
```

La succession des sept plateaux, en volts, est **+5, −5, +5, −5, +5, −5, +5**. Les changements de niveau se placent à la verticale des six inversions de Data+ et Data−.

### Q2.1.4
> [!INDICATION]
> Représenter par une même lettre la perturbation affectant les deux fils. Développer ensuite la soustraction effectuée par le récepteur.

#### Solution

Si une perturbation $p$ atteint les deux conducteurs de la même façon, le récepteur mesure

$$
u_d=(u_++p)-(u_-+p)
$$

$$
\boxed{u_d=u_+-u_-}
$$

La perturbation commune s’annule. **La transmission symétrique rend la commande moins sensible aux parasites extérieurs.** Sur DR1, même les instants perturbés donnent des niveaux de +5 V ou de −5 V.

> [!METHODE]
> Le récepteur compare deux fils. Une perturbation qui n’atteindrait qu’un seul d’entre eux laisserait une erreur dans la différence. L’efficacité de la méthode vient du caractère commun de la perturbation.

### Q2.1.5
> [!INDICATION]
> Séparer les interrupteurs qui codent l’adresse de celui qui choisit le comportement en cas de coupure de la liaison.

> [!INDICATION]
> Décomposer l’adresse en prenant le plus grand poids disponible qui ne dépasse pas le nombre restant à coder.

#### Solution

**Rappel de cours.** Sur les DIP 1 à 9 du DT5, les poids doublent de gauche à droite, de 1 à 256. Seuls les poids dont l’interrupteur est sur ON s’additionnent.

$$
13=8+4+1
$$

Le poids 8 est porté par le DIP 4, le poids 4 par le DIP 3 et le poids 1 par le DIP 1. Le projecteur doit rester éteint en l’absence de données, ce qui correspond au DIP 10 sur OFF.

**DR2 — Configuration du projecteur**

| DIP | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |  
|---|---|---|---|---|---|---|---|---|---|---|  
| Position | **ON** | OFF | **ON** | **ON** | OFF | OFF | OFF | OFF | OFF | **OFF** |

Le projecteur reçoit désormais les quatre canaux consécutifs 13, 14, 15 et 16. Le mode « Black-Out » intervient en cas de perte du signal.

### Q2.1.6
> [!INDICATION]
> Repérer l’ordre des couleurs dans DT5. Pour le quatrième canal, commencer par choisir le mode qui fait varier la luminosité.

#### Solution

Une couleur seule impose d’annuler les deux autres composantes. Le rouge et le bleu valent donc zéro. Pour le vert, une commande de 50 % sur l’échelle de 0 à 255 donne

$$
c_{\mathrm{vert}}^*=0{,}50\times255
$$

$$
c_{\mathrm{vert}}^*=127{,}5
$$

L’octet doit être entier. On arrondit à **128**, ce qui donne environ 50,2 % de vert. Le réglage de luminosité occupe l’intervalle de 0 à 189 du mode 1. Sa borne haute correspond à 100 %.

**DR2 — Valeurs décimales à envoyer**

| 1er canal (13) | 2e canal (14) | 3e canal (15) | 4e canal (16) |  
|---:|---:|---:|---:|  
| Rouge | Vert | Bleu | Luminosité |  
| **0** | **128** | **0** | **189** |

> [!PIEGE]
> Sur le quatrième canal, 255 sélectionne le mode statique. Vérifier le mode avant de calculer une valeur proportionnelle.

### Q2.1.7
> [!INDICATION]
> Convertir la durée d’un bit en secondes, puis chercher combien de ces durées tiennent dans une seconde.

#### Solution

La durée de transmission d’un bit est de 4 µs, soit $4\times10^{-6}\ \mathrm{s}$. Le débit binaire $D$ est le nombre de bits transmis par seconde.

$$
D=\frac{1}{T_{\mathrm{bit}}}
$$

$$
D=\frac{1}{4\times10^{-6}}\ \mathrm{bit\,s^{-1}}
$$

$$
\boxed{D=250\,000\ \mathrm{bit\,s^{-1}}}
$$

Le DT4 impose 250 000 bit/s. **Le débit mesuré est conforme au DMX 512.**

> [!METHODE]
> Un canal occupe onze durées de bit avec son départ et ses deux arrêts, soit 44 µs ici. Ce contrôle de durée aide à délimiter les canaux sur l’oscillogramme.

### Q2.1.8
> [!INDICATION]
> Dans chaque canal du DT4, écarter Start et les deux Stop. Relever le niveau au milieu de chaque case de D0 à D7.

> [!INDICATION]
> Écrire les poids sous les cases dans l’ordre où elles arrivent. Quel poids faut-il donner à la première case de données ?

#### Solution

**Rappel de cours.** Le bit D0 vaut une unité lorsqu’il est à 1. D1 en vaut deux, puis les poids doublent jusqu’à D7. Le DMX transmet D0 en premier. Voici la lecture de gauche à droite sur le relevé.

| Case | D0 | D1 | D2 | D3 | D4 | D5 | D6 | D7 |  
|---|---:|---:|---:|---:|---:|---:|---:|---:|  
| Poids | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 |  
| Canal 13 | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |  
| Canal 14 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |

En additionnant les poids des cases à 1,

$$
\begin{aligned}
c_{13}&=1+2+16+32\\
c_{14}&=1+8+16+64+128
\end{aligned}
$$

Pour remplir la ligne « Valeur binaire » de DR2, on écrit le bit de poids fort à gauche. Il faut donc lire chacune des deux lignes précédentes de droite à gauche.

**DR2 — Valeurs reçues**

| Écriture | Canal 13 | Canal 14 |  
|---|:---:|:---:|  
| Binaire, de D7 à D0 | **00110011** | **11011001** |  
| Décimale | **51** | **217** |

> [!PIEGE]
> Sur le canal 14, D6 et D7 sont hauts comme les deux bits d’arrêt. Le dernier plateau contient quatre durées de bit. Seules les deux premières appartiennent à l’octet.

### Q2.1.9
> [!INDICATION]
> Associer le numéro de départ du projecteur à la première composante de couleur. Recopier aussi les deux valeurs déjà décodées sur le relevé de DT4.

> [!INDICATION]
> Pour convertir un code en pourcentage, vérifier quel code représente le maximum de la fonction correspondante.

#### Solution

Le canal 13 commande le rouge, le 14 le vert, le 15 le bleu et le 16 la luminosité générale. Sur la capture de DT4, les deux derniers codes sont 128 et 100. Le code 100 place bien le canal 16 dans le mode 1 de DT5.

Comme chaque échelle utilisée part de zéro, le pourcentage de réglage se calcule par

$$
r=100\times\frac{\text{code reçu}}{\text{code de pleine échelle}}
$$

| Réglage | Calcul | Valeur obtenue | Consigne |  
|---|---:|---:|---:|  
| Rouge, canal 13 | $100\times51/255$ | **20 %** | 20 % |  
| Vert, canal 14 | $100\times217/255$ | **85,1 %** | 85 % |  
| Bleu, canal 15 | $100\times128/255$ | **50,2 %** | 50 % |  
| Luminosité, canal 16 | $100\times100/189$ | **52,9 %** | 53 % |

La composante verte domine. Les petites différences viennent de la représentation des réglages par des nombres entiers. À l’unité de pourcentage, toutes les valeurs coïncident avec les consignes. Le débit et les quatre commandes vérifiées indiquent **un fonctionnement correct de la liaison sur ce relevé**.

> [!METHODE]
> Le mélange de couleurs et le réglage général sont des commandes distinctes. Il faut comparer chacune à sa consigne avant toute interprétation de la lumière qui atteint la scène.

## 2.2 — Étude de la sonorisation de la salle

Les murs et le plafond renvoient vers les auditeurs des sons qui arrivent après le son direct. Les cellules de CARMEN permettent de modifier ces réflexions selon l’usage de la salle.

**Rappel de cours.** Après l’arrêt d’une source, le temps de réverbération est la durée nécessaire à une diminution de 60 dB du niveau sonore. Il se mesure par une différence de temps entre deux niveaux repérés sur la courbe.

### Q2.2.1
> [!INDICATION]
> Imaginer d’abord deux syllabes prononcées très vite, puis un accord final joué par un orchestre. Que change la persistance du premier son ?

#### Solution

Si le son persiste trop longtemps, la fin d’une syllabe masque le début de la suivante. L’intelligibilité de la parole diminue. À l’autre extrême, dans une salle trop absorbante, le son est faible et manque de relief. L’écoute devient fatigante.

DT6 cite des durées de 0,5 à 1 s pour la parole et de 1,8 à 2,2 s pour la musique symphonique. **Le contrôle du temps de réverbération permet de privilégier la clarté de la parole ou l’ampleur du son musical selon le spectacle.**

### Q2.2.2
> [!INDICATION]
> Comparer les interventions nécessaires pour passer d’une conférence à un concert dans la même journée.

#### Solution

La méthode passive agit sur les parois ou le volume de la salle. Elle peut exiger de déplacer des réflecteurs, des panneaux ou des rideaux absorbants pour chaque installation. Ces interventions sont contraignantes et coûteuses.

Avec la méthode active, les microphones captent le son et les haut-parleurs restituent les composantes acoustiques calculées par le système. CARMEN dispose de onze programmes. **Le technicien peut changer immédiatement de configuration par commande informatique, sans travaux sur les parois.**

### Q2.2.3
> [!INDICATION]
> Placer en premier le capteur qui reçoit le son et en dernier l’organe qui le reproduit. Au centre, repérer dans DT7 le composant qui effectue les calculs.

> [!INDICATION]
> Le processeur manipule des nombres. Chercher à quels endroits de la chaîne il faut changer la nature du signal.

#### Solution

Le microphone reçoit une variation de pression acoustique et délivre un signal électrique analogique. Pour que le processeur puisse agir sur ce signal, le convertisseur A/N le représente sous forme d’échantillons numériques. Après traitement, une conversion inverse permet la restitution acoustique.

**DR2 — Les cinq cases de gauche à droite**

| Place | Fonction | Constituant à inscrire sous la case | Signal sortant |  
|---:|---|---|---|  
| 1 | Capter | Microphone | Analogique |  
| 2 | Convertir | Convertisseur A/N | Numérique |  
| 3 | Traiter | Processeur numérique DSP | Numérique |  
| 4 | Convertir | Convertisseur N/A | Analogique |  
| 5 | Restituer | Haut-parleur | Son réfléchi |

Les quatre liaisons internes portent donc, dans cet ordre, les indications **analogique, numérique, numérique, analogique**.

> [!METHODE]
> Lire A/N et N/A dans le sens de circulation du signal. La première lettre décrit l’entrée du convertisseur, la seconde sa sortie. Un même verbe « convertir » remplit donc deux cases de DR2.

### Q2.2.4
> [!INDICATION]
> Utiliser la simulation du bas de la page 6. DT6 donne la règle de mesure et un exemple sur un autre signal.

> [!INDICATION]
> Relever les coordonnées du point marqué « Arrêt de la source sonore ». Abaisser son niveau de 60 dB, puis lire le temps correspondant sur la décroissance.

#### Solution

La flèche de la page 6 repère l’arrêt vers 0,25 s, pour un niveau voisin de 80 dB. Le niveau à rechercher vaut donc

$$
L_{\mathrm{cible}}\simeq(80-60)\ \mathrm{dB}
$$

Le relevé fluctue. La décroissance atteint environ **20 dB vers 1,75 s**. La durée écoulée depuis l’arrêt de la source est

$$
T_R=t_{\mathrm{cible}}-t_{\text{arrêt}}
$$

$$
T_R\simeq(1{,}75-0{,}25)\ \mathrm{s}
$$

$$
\boxed{T_R\simeq 1{,}5\ \mathrm{s}}
$$

Dans les préréglages de DT7, 1,3 s correspond à la musique de chambre, 1,5 s à l’opéra et 1,7 s au concerto ou aux chanteurs solistes. **Le réglage simulé est celui de l’opéra.**

> [!PIEGE]
> Prendre directement 1,75 s inclurait la durée pendant laquelle la source émettait encore. On retrouve la durée cherchée en comptant six intervalles de 0,25 s entre les deux lectures.

## 2.3 — Étude du proscénium modulable (monte-orchestre)

Le plateau de 64 m² dessert quatre niveaux. **Deux situations de charge** gouvernent les calculs. À l’arrêt, la plateforme en extension de salle porte 104 spectateurs. Pendant la montée, elle transporte du matériel sans public.

**Rappel de cours.** Le poids est une force, égale au produit de la masse par l’intensité de la pesanteur. À vitesse de levée constante, l’effort moteur équilibre le poids de l’ensemble soulevé. La puissance utile est alors le produit de cet effort par la vitesse de translation.

### Q2.3.1
> [!INDICATION]
> Sur la coupe de DT9, repérer le volume disponible sous le niveau de rangement. Comparer sur DT8 la colonne déployée et l’appareil replié.

#### Solution

Le système de levée ne dispose que de **770 mm de hauteur** entre les fondations et le dessous du plancher de rangement. Or il doit atteindre la scène plusieurs mètres plus haut.

Le Spiralift stocke une bande verticale perforée autour du mécanisme et une bande horizontale dentelée sous celui-ci. Les bandes s’emboîtent à mesure que la colonne monte et forment un appui rigide. **Sa faible hauteur repliée permet une grande course avec peu de place sous la plateforme.**

### Q2.3.2
> [!INDICATION]
> Commencer par la masse des personnes installées sur la seule plateforme. Quelle masse de DT10 les colonnes soutiennent-elles déjà lorsque les sièges sont vides ?

> [!INDICATION]
> Le produit de la masse en kilogrammes par 9,81 donne des newtons. Vérifier l’unité de charge demandée avant de poursuivre.

#### Solution

Les 104 places concernées représentent une masse de

$$
m_{\mathrm{public}}=104\times90\ \mathrm{kg}
$$

$$
m_{\mathrm{public}}=9\,360\ \mathrm{kg}
$$

Avec $g=9{,}81\ \mathrm{m/s^2}$, le poids du public vaut

$$
F_{\mathrm{public}}=m_{\mathrm{public}}g
$$

$$
F_{\mathrm{public}}=91\,821{,}6\ \mathrm{N}
$$

Un décanewton vaut dix newtons. On divise donc la valeur numérique par dix.

$$
\boxed{F_{\mathrm{public}}=9\,182{,}16\ \mathrm{daN}}
$$

La masse de la structure est de 13 350 kg d’après DT10. En tenant compte des deux masses, la charge totale exprimée en décanewtons vaut

$$
F_{\mathrm{stat}}=\frac{(13\,350+9\,360)\times9{,}81}{10}\ \mathrm{daN}
$$

$$
\boxed{F_{\mathrm{stat}}=22\,278{,}51\ \mathrm{daN}}
$$

> [!PIEGE]
> Les 832 places concernent la salle entière. Seuls les spectateurs installés sur l’extension de salle chargent les colonnes du monte-orchestre.

### Q2.3.3
> [!INDICATION]
> Calculer le quotient de la charge totale par la charge admissible d’une colonne. Garder les décimales jusqu’au choix du nombre entier.

#### Solution

Sous l’hypothèse d’une répartition uniforme, $n$ colonnes de 4 450 daN chacune doivent satisfaire

$$
4\,450\,n\geq 22\,278{,}51
$$

$$
\frac{22\,278{,}51}{4\,450}\simeq 5{,}0064
$$

Avec cinq colonnes, la capacité totale serait de 22 250 daN. Le déficit serait de 28,51 daN. Avec six colonnes, la capacité atteint 26 700 daN, pour une charge moyenne de 3 713 daN par colonne.

$$
\boxed{n_{\min}=6}
$$

> [!METHODE]
> Un nombre minimal d’appuis se choisit par arrondi à l’entier supérieur. Même un dépassement inférieur à 1 % suffit à imposer l’appui supplémentaire. Ici, arrondir le quotient à un chiffre après la virgule donnerait 5,0 et masquerait le dépassement.

### Q2.3.4
> [!INDICATION]
> Sur DR3, suivre le point d’attache de la colonne à la plateforme par rapport au sol. Le mouvement du tambour et celui de la plateforme se décrivent séparément.

#### Solution

La plateforme conserve son orientation et se déplace entre les niveaux. La colonne assemblée qui la soutient effectue donc une **translation rectiligne verticale suivant $y$ par rapport au bâti**. Sur DR3, on indique une flèche parallèle à $y$, vers le haut en montée et vers le bas en descente.

### Q2.3.5
> [!INDICATION]
> Chercher dans DT8 la disposition des galets autour du tambour. Quel type de liaison associe un tour relatif à un déplacement axial imposé ?

#### Solution

Le rotor entraîne les galets disposés en spirale. Un tour du mécanisme impose à la colonne une avance verticale égale à un pas. Sur le schéma plan de DR3, le symbole traversé par une oblique au pied de la colonne représente une **liaison hélicoïdale d’axe vertical $y$**.

> [!PIEGE]
> La liaison avec le bâti figurée à droite modélise le guidage en translation. La transformation de la rotation en translation se situe entre l’organe tournant et la colonne.

### Q2.3.6
> [!INDICATION]
> Pointer sur DT9 la surface où roulerait un chariot à chaque niveau. Suivre les cotes entre ces surfaces en partant du rangement RP2.

> [!INDICATION]
> Vérifier quelles épaisseurs de plancher on franchit. Le logement du mécanisme est sous le niveau de départ.

#### Solution

Les cotes de DT9 sont en millimètres. En lisant la coupe de bas en haut, on trouve trois déplacements.

| Trajet | Cotes à additionner (mm) | Dénivelé (mm) |  
|---|---:|---:|  
| Rangement RP2 vers fosse RP1 | 2 570 + 300 | 2 870 |  
| Fosse RP1 vers extension de salle | 2 330 + 300 | 2 630 |  
| Extension de salle vers scène | 330 + 120 | 450 |

Le logement de 770 mm et la dalle de 300 mm située sous RP2 sont en dessous du départ. La course utile est donc

$$
h=(2\,870+2\,630+450)\ \mathrm{mm}
$$

$$
\boxed{h=5\,950\ \mathrm{mm}}
$$

À vitesse constante, $h=vt$. La vitesse donnée par DT10 est de 0,05 m/s, soit 50 mm/s.

$$
t=\frac{h}{v}
$$

$$
t=\frac{5\,950}{50}\ \mathrm{s}
$$

$$
\boxed{t=119\ \mathrm{s}}
$$

**La levée prend 1 min 59 s.** La limite de 3 min, soit 180 s, laisse une marge de 61 s dans le modèle à vitesse constante.

### Q2.3.7
> [!INDICATION]
> Partir du moteur triphasé sur DR3. Le détail AB de DT11 donne les noms des pièces autour du moteur et la coupe AA-AA précise la transmission aux colonnes.

#### Solution

Le moteur et le réducteur sont rassemblés dans un seul cadre. En sortie, un organe relie deux arbres de même direction, puis un boîtier change l’orientation de la rotation. Enfin, la chaîne atteint la roue du Spiralift.

**DR3 — Légendes à porter sur les traits de rappel**

| Trait de rappel | Désignation | Rôle dans la transmission |  
|---|---|---|  
| En haut à gauche | **Motoréducteur** | Entraîner la transmission à vitesse réduite |  
| En bas à gauche | **Accouplement élastique** | Transmettre le couple entre les arbres |  
| En bas au centre | **Renvoi d’angle** | Passer de l’axe horizontal à l’axe vertical |  
| En haut, trois flèches | **Pignon de 21 dents, chaîne, roue de 54 dents** | Entraîner à distance la roue du Spiralift et réduire sa vitesse |

Le schéma du haut représente une seule colonne. Sur la vue d’ensemble de DT11, des arbres à cardans relient les groupes de levage. Dans la chaîne d’énergie du bas, la puissance des deux motoréducteurs passe par les renvois d’angle, les transmissions par chaîne et les six Spiralift avant d’atteindre la plateforme.

### Q2.3.8
> [!INDICATION]
> Revenir à l’exigence « Déplacer » de DT10. La charge transportée est-elle la seule masse qui gagne de l’altitude ?

> [!INDICATION]
> Chercher la puissance sur la dernière flèche de DR3, juste avant la plateforme. À ce stade, aucune perte de la transmission n’intervient.

#### Solution

La plateforme est manœuvrée sans public. À la masse de la structure de 13 350 kg s’ajoutent au maximum 10 tonnes de charge, soit 10 000 kg. La masse totale en mouvement est de **23 350 kg**.

L’effort de levée à vitesse constante équilibre le poids. On l’exprime cette fois en newtons puisque la puissance est recherchée en watts.

$$
F_{\text{levée}}=23\,350\times9{,}81\ \mathrm{N}
$$

$$
F_{\text{levée}}=229\,063{,}5\ \mathrm{N}
$$

La force et la vitesse sont verticales et de même sens en montée.

$$
P_{\mathrm{Mont\,orche}}=F_{\text{levée}}\,v
$$

$$
P_{\mathrm{Mont\,orche}}=229\,063{,}5\times0{,}05\ \mathrm{W}
$$

$$
\boxed{P_{\mathrm{Mont\,orche}}\simeq 11{,}45\ \mathrm{kW}}
$$

> [!METHODE]
> Pour contrôler l’ordre de grandeur, un effort voisin de 230 000 N déplaçant la charge de 5 cm chaque seconde fournit environ 11 500 joules par seconde. C’est la puissance totale transmise à la plateforme.

### Q2.3.9
> [!INDICATION]
> Sur DR3, repérer les limites de l’accolade du rendement. Combien d’étages successifs une même fraction de la puissance traverse-t-elle ?

> [!INDICATION]
> En remontant de la plateforme aux sorties des motoréducteurs, décider si la puissance doit augmenter ou diminuer. N’effectuer le partage entre les deux entraînements qu’à la fin.

#### Solution

**Rappel de cours.** Le rendement d’un mécanisme est le quotient de sa puissance utile par sa puissance reçue. Lorsque les étages se suivent, la sortie de l’un alimente le suivant. Les rendements se multiplient.

Entre les arbres de sortie des motoréducteurs et la plateforme, DR3 donne les rendements des renvois d’angle, des chaînes et du système de six Spiralift.

$$
\eta_{\text{chaîne}}=\eta_{\mathrm{renvoi}}\,\eta_{\mathrm{transmission}}\,\eta_{\mathrm{Spiralift}}
$$

$$
\eta_{\text{chaîne}}=0{,}98\times0{,}96\times0{,}70
$$

$$
\boxed{\eta_{\text{chaîne}}=0{,}65856}
$$

La plateforme reçoit donc environ 65,9 % de la puissance mécanique fournie par les deux motoréducteurs. On divise la valeur non arrondie de Q2.3.8 par ce rendement.

$$
P_{\mathrm{2Motred}}=\frac{P_{\mathrm{Mont\,orche}}}{\eta_{\text{chaîne}}}
$$

$$
P_{\mathrm{2Motred}}=\frac{11\,453{,}175}{0{,}65856}\ \mathrm{W}
$$

$$
\boxed{P_{\mathrm{2Motred}}\simeq 17{,}39\ \mathrm{kW}}
$$

Les deux motoréducteurs sont synchronisés et implantés symétriquement. Chaque arbre fournit la moitié de la puissance totale.

$$
P_{\mathrm{Motred}}=\frac{P_{\mathrm{2Motred}}}{2}
$$

$$
\boxed{P_{\mathrm{Motred}}\simeq 8{,}70\ \mathrm{kW}}
$$

> [!PIEGE]
> Les six colonnes travaillent en parallèle. Le rendement de 0,70 est déjà celui du bloc des six Spiralift. Le rendement interne du réducteur, 0,90, interviendra quand on passera de la puissance moteur à celle de son arbre de sortie.

### Q2.3.10
> [!INDICATION]
> Un tour de la roue du Spiralift fait avancer la colonne d’un pas. Exprimer la distance parcourue en une seconde et la longueur du pas dans la même unité.

#### Solution

Le pas indiqué sur DR3 est de 52,9 mm/tr, soit 0,0529 m/tr. Un tour donnant 0,0529 m de montée, le nombre de tours nécessaire pour monter de 0,05 m en une seconde doit être légèrement inférieur à un.

$$
v=N_{\mathrm{Spiralift}}\,p
$$

$$
N_{\mathrm{Spiralift}}=\frac{v}{p}
$$

$$
N_{\mathrm{Spiralift}}=\frac{0{,}05}{0{,}0529}\ \mathrm{tr/s}
$$

$$
\boxed{N_{\mathrm{Spiralift}}\simeq 0{,}945\ \mathrm{tr/s}}
$$

Pendant une minute, le nombre de tours est soixante fois plus grand.

$$
N_{\mathrm{Spiralift}}=60\times\frac{0{,}05}{0{,}0529}\ \mathrm{tr/min}
$$

$$
\boxed{N_{\mathrm{Spiralift}}\simeq 56{,}71\ \mathrm{tr/min}}
$$

### Q2.3.11
> [!INDICATION]
> Lors d’un tour du petit pignon, combien de dents de la grande roue la chaîne fait-elle défiler ? En déduire quelle roue tourne le plus vite.

#### Solution

Le renvoi d’angle a un rapport de 1. Le pignon menant tourne donc à la vitesse de sortie du motoréducteur. En une minute, le nombre de dents entraînant la chaîne égale le nombre de dents entraînées par celle-ci.

$$
21\,N_{\mathrm{Motred}}=54\,N_{\mathrm{Spiralift}}
$$

On en déduit le rapport de réduction de l’ensemble pignons et chaîne.

$$
r=\frac{N_{\mathrm{Spiralift}}}{N_{\mathrm{Motred}}}
$$

$$
r=\frac{21}{54}
$$

$$
\boxed{r\simeq 0{,}39}
$$

Pour remonter à la vitesse du petit pignon, on divise la vitesse de la roue menée par ce rapport.

$$
N_{\mathrm{Motred}}=\frac{N_{\mathrm{Spiralift}}}{r}
$$

$$
N_{\mathrm{Motred}}=60\times\frac{0{,}05}{0{,}0529}\times\frac{54}{21}\ \mathrm{tr/min}
$$

$$
\boxed{N_{\mathrm{Motred}}\simeq 145{,}83\ \mathrm{tr/min}}
$$

Le résultat est bien supérieur à la vitesse de la roue du Spiralift. Si l’on utilise le rapport arrondi à 0,39, on trouve environ 145,4 tr/min.

**DR3 — Valeurs à inscrire dans les cinq bulles de la chaîne d’énergie**

| Emplacement | Grandeur | Valeur |  
|---|---|---:|  
| En haut à gauche | Vitesse de sortie d’un motoréducteur | 145,83 tr/min |  
| En haut à droite | Vitesse du Spiralift | 56,71 tr/min |  
| En bas à gauche | Puissance des deux arbres de sortie | 17,39 kW |  
| Sous l’accolade | Rendement de la chaîne cinématique | 0,65856 |  
| En bas à droite | Puissance en translation | 11,45 kW |

### Q2.3.12
> [!INDICATION]
> Sur DT10, repérer à quel arbre correspondent les deux vitesses de rotation. Pour comparer deux puissances, commencer aussi par les ramener au même arbre.

> [!INDICATION]
> En alimentation directe, partir de la vitesse nominale de sortie du constructeur et refaire le trajet de la chaîne jusqu’à la plateforme. Vérifier la durée de levée et la puissance à cette vitesse.

#### Solution

**Puissance et couple requis.** Les 11 kW de DT10 sont donnés pour le moteur. Avec le rendement de 0,90 du réducteur, la puissance disponible par arbre de sortie vaut

$$
P_{\mathrm{disponible}}=0{,}90\times11\ \mathrm{kW}
$$

$$
\boxed{P_{\mathrm{disponible}}=9{,}90\ \mathrm{kW}}
$$

Elle dépasse les 8,70 kW requis par motoréducteur à la vitesse de calcul. Pour contrôler aussi le couple, on utilise $P=C\omega$. Si la fréquence de rotation $N$ est en tr/min, la vitesse angulaire est $\omega=2\pi N/60$ en rad/s.

$$
C_{\mathrm{requis}}\simeq\frac{8\,696}{2\pi\times145{,}83/60}\ \mathrm{N\,m}
$$

$$
\boxed{C_{\mathrm{requis}}\simeq 569\ \mathrm{N\,m}}
$$

Ce couple reste inférieur aux 690 N·m indiqués sur DT10.

**Alimentation directe.** Le moteur est triphasé (DR3) et sa plaque porte 400/690 V (DT10). Sur un réseau de 400 V entre phases, la tension correspond au couplage triangle. Pour le calcul mécanique, on retient le régime nominal indiqué par le constructeur.

Les 1 460 tr/min du moteur sont divisés par 9,6 dans le réducteur. On retrouve ainsi les 152 tr/min annoncés en sortie. Le renvoi d’angle conserve cette vitesse, la transmission par chaîne la réduit et le pas convertit les tours en distance.

$$
v_{\mathrm{nom}}=\frac{N_{\mathrm{sortie}}}{60}\times r\times p
$$

$$
v_{\mathrm{nom}}=\frac{152}{60}\times\frac{21}{54}\times0{,}0529\ \mathrm{m/s}
$$

$$
\boxed{v_{\mathrm{nom}}\simeq 0{,}0521\ \mathrm{m/s}}
$$

La levée de 5,95 m prend alors environ **114 s**, pour une durée maximale de 180 s. À effort et rendements constants, la puissance varie proportionnellement à la vitesse. On en déduit la puissance nécessaire sur chaque arbre de sortie à ce régime.

$$
P_{\mathrm{requis,nom}}=\frac{m_{\mathrm{total}}\,g\,v_{\mathrm{nom}}}{2\,\eta_{\text{chaîne}}}
$$

$$
P_{\mathrm{requis,nom}}\simeq\frac{23\,350\times9{,}81\times0{,}05212}{2\times0{,}65856}\ \mathrm{W}
$$

$$
\boxed{P_{\mathrm{requis,nom}}\simeq 9{,}06\ \mathrm{kW}}
$$

Cette puissance reste inférieure aux 9,90 kW disponibles. **Le choix convient pour déplacer les 10 tonnes en moins de 3 min.** La vitesse calculée en alimentation directe dépasse d’environ 4,2 % la valeur de 0,05 m/s. Si cette dernière devait être tenue exactement, les seules caractéristiques nominales ne le garantiraient pas.

> [!METHODE]
> Pour comparer le matériel choisi au besoin, utiliser successivement les deux sens de calcul. La vitesse imposée donne d’abord la vitesse d’arbre nécessaire. La vitesse catalogue permet ensuite de prévoir le temps de déplacement et de contrôler la puissance demandée dans ces conditions.

## 2.4 — Synthèse partie 2

### Q2.4.1
> [!INDICATION]
> Imaginer le passage d’une pièce de théâtre à un opéra. Pour chacun des trois équipements, relier une possibilité de réglage à un bénéfice concret pour l’exploitation de la salle.

#### Solution

Le régisseur peut modifier depuis le pupitre DMX les couleurs et l’intensité des projecteurs. Pour les effets qui s’accommodent de leur éclairement, les LED étudiées délivrent environ 10 lm/W contre 6,94 lm/W pour l’halogène. Leur durée de vie vingt fois plus longue réduit la fréquence des remplacements.

Les 32 cellules électroacoustiques de CARMEN créent des réflexions contrôlées par traitement numérique. Pour passer du théâtre à l’opéra, le régisseur porte le temps de réverbération de 1,1 à 1,5 s sans déplacer de panneaux. Le public bénéficie ainsi d’une acoustique adaptée au spectacle, avec peu de manutention entre deux représentations.

Enfin, la même plateforme peut ajouter 104 places à la salle, agrandir la scène, créer une fosse d’orchestre ou descendre au niveau de rangement. Les bandes en acier inoxydable des Spiralift forment des colonnes rigides qui occupent peu de place une fois repliées et demandent peu d’entretien. Le changement complet de niveau prend environ deux minutes sans public.

**La salle gagne donc en polyvalence.** La commande numérique et la mécanique modulable permettent de réutiliser les mêmes installations, de limiter les transformations du bâtiment et de réduire certains besoins en énergie et en matériel.

## Bilan

- **Comparer deux solutions.** Fixer le service commun. En Q1.4, c’est le même volume de béton au même dosage. En Q2.1.2, il faut comparer le flux par watt et vérifier que l’éclairement sur scène est suffisant.
- **Lire un signal.** Sur DR1, soustraire deux tensions au même instant. Sur DT4, conserver les huit bits utiles et retrouver les poids. Pour le son, soustraire les instants séparés par une chute de 60 dB.
- **Dimensionner un mécanisme.** Séparer les situations de charge. Un faible dépassement impose la sixième colonne en statique. En mouvement, suivre les rendements pour les puissances et les nombres de dents pour les vitesses.
- **Vérifier les documents réponses.** DR1 rassemble le bilan du ciment, la photométrie et le chronogramme. DR2 regroupe le réglage et le décodage DMX ainsi que la cellule acoustique. DR3 associe les organes mécaniques aux vitesses et aux puissances. Les trois documents sont à rendre avec la copie.
