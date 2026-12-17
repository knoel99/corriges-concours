# Bac technologique STI2D — Corrigé — Bac STI2D 2I2D SIN 2025 - Station de traitement des eaux usées 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/87bc18185ac978e5b748cdc6b561e6cc2012cdb3#diff-6cd2a906efd7135e9809db06ca4034387cb66f54b4972873853ef20380ef250c) |

## Présentation du sujet

La métropole de Lyon doit traiter les eaux usées d’une population croissante. À la station de traitement des eaux usées (STEU) de la Feyssine, la méthanisation valorise les boues issues de l’épuration. La production de biogaz dépend notamment de la température du digesteur. Comment suivre cette température depuis la sonde jusqu’au poste de supervision ?

L’épreuve du **10 septembre 2025** dure **4 heures**. Ses **35 questions** se répartissent entre deux parties indépendantes, toutes deux à traiter sur des copies séparées. Tous les documents-réponses sont à rendre.

| Temps indicatif | Questions | Travail demandé |
|---|---|---|
| 2 h 30, 12 points | Q1.1 à Q5.4 | Choisir une filière, établir un bilan carbone, étudier le réseau Wi-Fi, la centrifugeuse et l’implantation de la torchère |
| 1 h 30, 8 points | QA.1 à QC.4 | Suivre la température de la sonde à l’interface de supervision, décoder la trame puis compléter un programme Python |

**Organisation du travail.** Les questions Q1.1, Q2.1 et Q4.1 se traitent par lecture des documents. En SIN, QC.1 et QC.3 restent accessibles si le décodage de la trame pose problème. Les principales difficultés sont les changements d’unités, les signes du bilan carbone et le sens de lecture des bits. Garder quelques minutes pour ces contrôles et pour vérifier les valeurs imposées juste avant Q4.3 et QA.5.

## Partie commune — Analyse des performances de la station de traitement des eaux usées de la Feyssine avec unité de méthanisation

Les documents techniques DT1 à DT8 fournissent les données. Les trois documents-réponses DR1 à DR3 regroupent les résultats de dimensionnement, le bilan des émissions et les flux de puissance.

## Partie 1 — Comment la station de la Feyssine permet-elle de répondre aux besoins de la métropole ?

La première décision porte sur la capacité à installer. Il faut ensuite vérifier que le procédé retenu tient sur le terrain disponible.

**Rappel de cours.** La demande biochimique en oxygène à cinq jours (DBO₅) caractérise la charge de pollution organique biodégradable. La charge nominale représente la capacité de traitement prévue. L’équivalent-habitant (EH) est une unité de charge polluante qui permet de dimensionner une installation.

### Q1.1

> [!INDICATION]
> Sur le DT1, comparer le sommet de chaque barre à la ligne horizontale. Séparer les années qui précèdent la mise en service de la Feyssine de celles qui la suivent.

> [!INDICATION]
> Quelle marge restait-il à Saint-Fons pour absorber les effluents liés à la croissance démographique ?

#### Solution

De 2006 à 2010 inclus, les cinq barres de DBO₅ entrante dépassent la ligne de charge nominale. **Avant 2011, la station de Saint-Fons était saturée en DBO₅.**

Entre 2011 et 2021, la population passe de 1 070 000 à 1 170 000 habitants, soit 100 000 habitants de plus. La nouvelle station permet de reprendre une partie des effluents de Saint-Fons et d’absorber cette croissance tout en respectant les exigences de rejet. Sur le DT1, la charge entrante repasse sous la limite en 2011 et y reste les deux années suivantes.

### Q1.2

> [!INDICATION]
> Relever les quatre exigences qui dépendent de l’implantation dans le DT2. Chercher dans la légende du DT3 un élément du plan qui justifie chacune d’elles.

#### Solution

Le plan du DT3 permet de vérifier les quatre exigences du DT2.

| Exigence du DT2 | Observation et conséquence |
|---|---|
| 1.1.1 — Accès | Le périphérique à deux fois deux voies permet aux semi-remorques d’approcher de la station. |
| 1.1.2 — Milieu récepteur | Le Rhône, en bordure du terrain, peut recevoir les eaux après traitement. |
| 1.1.3 — Collecte | Le tracé en tirets de l’égout passe près de la station. Le raccordement au collecteur est donc possible à proximité. |
| 1.1.4 — Environnement direct | Les parcs de la Feyssine et de Crépieux-Charmilles tiennent les habitations à distance des sources de nuisances. |

**Les quatre critères sont satisfaits.** La position basse du terrain mentionnée dans le corrigé favorise aussi l’arrivée gravitaire des effluents. Le plan ne chiffre pas l’altitude.

> [!METHODE]
> Dans une justification sur plan, associer à chaque élément repéré sa fonction précise. Dire où l’eau arrive et où elle repart permet de distinguer le collecteur du milieu récepteur.

### Q1.3

> [!INDICATION]
> Les trois cases vides du DR1 concernent trois procédés différents. Lire les unités des coefficients du DT4 avant de choisir la quantité à multiplier.

> [!INDICATION]
> Une grandeur exprimée par équivalent-habitant dépend de la capacité. Une grandeur rapportée au kilogramme de DBO₅ dépend de la pollution éliminée.

#### Solution

La station a une capacité $N$ de 300 000 EH et élimine une masse $M$ de 17 100 kg de DBO₅. On utilise le coefficient propre à la colonne de chaque case manquante.

**Surface du filtre planté.** Chaque EH demande une surface $s$ de 10 m². Les EH se simplifient dans le produit d’une surface par EH et d’un nombre d’EH.

$$
\begin{aligned}
S_{\text{roseaux}} &= s_{\text{roseaux}} N \\
&= 10 \times 300\,000\ \mathrm{m^2} \\
&= \boxed{3\,000\,000\ \mathrm{m^2}}
\end{aligned}
$$

Cette emprise représente 300 ha, à raison de 10 000 m² par hectare.

**Énergie pour les boues activées.** Le coefficient $e$ vaut 3,2 kWh par kilogramme de DBO₅ éliminée.

$$
\begin{aligned}
E_{\text{boues activées}} &= e_{\text{boues activées}} M \\
&= 3{,}2 \times 17\,100\ \mathrm{kWh} \\
&= \boxed{54\,720\ \mathrm{kWh}}
\end{aligned}
$$

**Investissement du biofiltre.** Le coût unitaire $c$ vaut 2 142 € par EH. Pour remplir le DR1, on divise le coût total en euros par un million.

$$
\begin{aligned}
C_{\text{biofiltre}} &= c_{\text{biofiltre}} N \\
&= 2\,142 \times 300\,000\ \text{euros} \\
&= \boxed{642{,}6\ \text{millions d'euros}}
\end{aligned}
$$

Les trois cases calculées figurent en gras dans le **DR1**.

| Grandeur | Filtre planté de roseaux | Boues activées à aération prolongée | Biofiltre |
|---|---:|---:|---:|
| Surface (m²) | **3 000 000** | 318 000 | 75 000 |
| Énergie (kWh) | 8 550 | **54 720** | 76 950 |
| Investissement (M€) | 540 | 68,4 | **642,6** |

> [!PIEGE]
> Le DT4 donne des coefficients unitaires. Le DR1 demande des valeurs pour l’installation entière. Une surface finale en m² par EH indiquerait qu’une étape manque.

### Q1.4

> [!INDICATION]
> Commencer par la contrainte qui peut rendre un procédé impossible à implanter. Comparer ensuite les deux autres lignes du DR1 pour les procédés encore envisageables.

#### Solution

Le site offre 400 000 m², soit 40 ha. Le lit planté demanderait 300 ha, soit 7,5 fois la surface disponible. Sa faible consommation ne compense pas cette impossibilité d’implantation.

Le biofiltre et les boues activées tiennent sur le terrain. Les boues activées laissent encore 82 000 m² disponibles. Pour une même masse de pollution éliminée, leur consommation est de 54 720 kWh contre 76 950 kWh, soit une économie de 22 230 kWh. L’investissement passe de 642,6 M€ pour le biofiltre à 68,4 M€ pour les boues activées.

**On retient les boues activées à aération prolongée.** Des deux solutions réalisables, c’est celle qui consomme le moins d’énergie et demande le plus faible investissement.

## Partie 2 — Comment la digestion des boues permet-elle d’améliorer les performances d’une STEU dans une démarche de développement durable ?

On compare deux stations qui rendent le même service. Le type 1 évacue les boues après centrifugation. Le type 2 ajoute une digestion et un séchage qui modifient à la fois les besoins énergétiques et la valeur des produits sortants.

**Rappel de cours.** Un bilan carbone rapporte les effets de plusieurs postes à une même unité, ici le kilogramme équivalent CO₂ par an. On attribue un signe positif aux émissions et un signe négatif aux émissions évitées selon les conventions du dossier. La siccité est la proportion en masse de matière sèche dans les boues.

### Q2.1

> [!INDICATION]
> Dans la légende du DT5, repérer le trait réservé aux flux d’énergie. Ne suivre que les flèches qui traversent le contour de la station.

#### Solution

Sur le premier schéma, l’électricité entre dans la station et se répartit entre le traitement de l’eau et celui des boues. Les boues et l’eau traitée quittent l’installation sous forme de flux de matière. Le second schéma fait aussi intervenir le réseau de gaz et la torchère.

| Station | Entrées | Sorties |
|---|---|---|
| Type 1, sans digestion | Énergie électrique | Aucune sortie énergétique représentée |
| Type 2, avec digestion | Énergie électrique et énergie chimique du gaz naturel fourni par le réseau GRDF | Énergie chimique du biométhane réinjecté dans le réseau et énergie thermique dissipée par la torchère |

Une partie du biogaz chauffe le digesteur. Les deux extrémités de cette flèche se trouvent dans la station. **Cette réutilisation interne ne constitue ni un achat ni une vente de gaz.**

> [!METHODE]
> Suivre la frontière du système avec le doigt et relever chaque flèche qui la traverse une seule fois. Cette méthode évite de compter deux fois l’électricité lorsqu’elle se répartit entre plusieurs blocs.

### Q2.2

> [!INDICATION]
> Associer la consommation annuelle du type 1 au facteur d’émission de l’électricité. Vérifier que les kWh se simplifient.

#### Solution

La station sans digestion consomme 6 160 000 kWh en un an. Chaque kilowattheure consommé entraîne 0,1 kg éq. CO₂. L’énergie annuelle $E$ multipliée par le facteur d’émission $f$ donne l’impact annuel.

$$
\begin{aligned}
B_{\text{élec},1} &= E_{\text{élec},1}\,f_{\text{élec}} \\
&= 6\,160\,000 \times 0{,}1\ \text{kg éq. CO}_2/\text{an} \\
&= \boxed{616\,000\ \text{kg éq. CO}_2/\text{an}}
\end{aligned}
$$

Il faut donc inscrire **616 000** dans la colonne « type 1 » de la ligne (1) du DR2. Cette valeur représente 616 tonnes éq. CO₂ par an.

### Q2.3

> [!INDICATION]
> Lire la ligne (4) du DR2 en se plaçant du point de vue du réseau qui reçoit le biogaz. Quel effet la substitution a-t-elle sur le total des émissions ?

#### Solution

La production réinjectée en 2022 est de 5 296 000 kWh sur l’année. Selon la convention du dossier, chaque kilowattheure injecté évite 0,2 kg éq. CO₂. Le facteur de substitution est donc négatif.

$$
\begin{aligned}
B_{\text{gaz produit},2} &= E_{\text{injectée}}\,f_{\text{substitution}} \\
&= 5\,296\,000 \times (-0{,}2)\ \text{kg éq. CO}_2/\text{an} \\
&= \boxed{-1\,059\,200\ \text{kg éq. CO}_2/\text{an}}
\end{aligned}
$$

Sur la **ligne (4)**, le type 1 a un impact nul pour ce poste. Pour le type 2, on associe **5 296 000 kWh/an** à **−1 059 200 kg éq. CO₂/an**.

> [!PIEGE]
> Le signe moins est déjà imprimé dans la case à compléter du DR2. L’énergie injectée reste une quantité positive. C’est la contribution au bilan qui est négative.

### Q2.4

> [!INDICATION]
> Faire l’addition verticalement dans chaque colonne d’émissions. Écarter de cette somme les quantités de gaz, les distances et les nombres de trajets.

> [!INDICATION]
> Pour conclure, chercher un effet pour le climat, une ressource que l’exploitant peut valoriser et une conséquence pour les riverains.

#### Solution

Chaque bilan total s’obtient en additionnant les cinq contributions du **DR2**, exprimées en kg éq. CO₂ par an.

| Poste | Type 1, sans digestion | Type 2, avec digestion |
|---|---:|---:|
| (1) Électricité consommée | 616 000 | 760 000 |
| (2) Gaz naturel consommé | 0 | 1 284 700 |
| (3) Transport des boues | 89 005 | 9 767 |
| (4) Gaz produit | 0 | −1 059 200 |
| (5) Fin de vie des boues | 575 600 | −106 000 |
| **Total** | **1 280 605** | **889 267** |

Pour le type 1, les trois postes non nuls sont des émissions. Pour le type 2, il faut soustraire les deux crédits du sous-total des émissions.

$$
\begin{aligned}
B_{\text{sans}} &= 616\,000+89\,005+575\,600 \\
&= 1\,280\,605\ \text{kg éq. CO}_2/\text{an} \\
B_{\text{avec}} &= 760\,000+1\,284\,700+9\,767-1\,059\,200-106\,000 \\
&= 889\,267\ \text{kg éq. CO}_2/\text{an}
\end{aligned}
$$

On prend la station sans digestion comme référence pour chiffrer la baisse.

$$
\begin{aligned}
\Delta B &= B_{\text{sans}}-B_{\text{avec}} \\
&= 391\,338\ \text{kg éq. CO}_2/\text{an} \\
p &= \frac{\Delta B}{B_{\text{sans}}} \\
&\approx \boxed{30{,}6\ \%}
\end{aligned}
$$

**La digestion est favorable sur les trois plans du développement durable.**

- Les émissions nettes diminuent même si la station consomme davantage d’électricité et de gaz. Le transport des boues passe de 2 665 à 91 allers-retours.
- La vente du biométhane procure une recette. Avec le séchage, les boues atteignent 89 % de matière sèche contre 21,6 % pour le type 1. Elles peuvent alors servir de combustible de substitution.
- Les nuisances olfactives diminuent, de même que le trafic associé à l’évacuation des boues.

> [!METHODE]
> Pour expliquer un bilan qui s’améliore malgré une consommation accrue, repérer les postes qui changent de signe. La fin de vie des boues passe ici d’une source d’émissions à un crédit.

## Partie 3 — Comment la maîtrise de l’information permet-elle de garantir la sécurité des personnes ?

Le réseau relie les détecteurs portés par les agents au poste de supervision. Il faut distinguer la capacité d’adressage du réseau entier de celle de la plage réservée aux bornes.

**Rappel de cours.** Une adresse IPv4 se compose de quatre octets. Les bits à 1 du masque repèrent le préfixe du réseau. Les autres positions identifient l’hôte. Dans un octet binaire écrit avec le poids fort à gauche, les poids successifs sont 128, 64, 32, 16, 8, 4, 2 et 1.

### Q3.1

> [!INDICATION]
> Écrire le masque en binaire. Combien de positions peut-on faire varier en gardant le même préfixe ? Penser aux deux adresses à usage particulier.

> [!INDICATION]
> Pour la première borne, traiter séparément chacun des groupes de huit bits du DT6. Additionner seulement les poids correspondant à un 1.

#### Solution

Dans `255.255.0.0`, les deux premiers octets sont composés de bits à 1. Il s’agit donc d’un réseau `/16`. Les deux derniers octets offrent chacun 256 possibilités, soit 65 536 adresses au total.

Quand les 16 bits d’hôte valent tous zéro, on obtient le réseau `172.16.0.0`. Quand ils valent tous un, on obtient l’adresse de diffusion `172.16.255.255`. Il reste pour les hôtes

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{32-16}-2 \\
&= \boxed{65\,534}
\end{aligned}
$$

Le DT6 donne l’adresse binaire complète de la borne n° 1.

| Binaire | Poids des bits à 1 | Décimal |
|---|---|---:|
| `10101100` | 128 + 32 + 8 + 4 | 172 |
| `00010000` | 16 | 16 |
| `00110010` | 32 + 16 + 2 | 50 |
| `11001000` | 128 + 64 + 8 | 200 |

En réunissant les quatre résultats dans le même ordre, on obtient **`172.16.50.200`**.

### Q3.2

> [!INDICATION]
> Repérer le cadre « Bornes WiFi » dans le DT6. Parmi les adresses de ce cadre, choisir une valeur distincte de celles qui figurent déjà sur le schéma.

#### Solution

L’administrateur réserve aux bornes les adresses de `172.16.50.0` à `172.16.50.255`. On peut proposer **`172.16.50.201`**.

- Les deux premiers octets, `172.16`, sont ceux du réseau de la station.
- Le troisième octet, `50`, place cette adresse dans la plage des bornes.
- Le dernier octet, `201`, distingue cette borne de la première, qui utilise `200`. Le DT6 n’indique aucun autre équipement à l’adresse proposée.

> [!PIEGE]
> Une adresse peut appartenir au réseau de la station tout en étant réservée à une autre famille d’équipements. La plage d’affectation du DT6 apporte une contrainte supplémentaire au masque.

### Q3.3

> [!INDICATION]
> Suivre l’information depuis l’agent exposé jusqu’au personnel qui peut déclencher une intervention. Préciser l’intérêt de la couverture du site.

#### Solution

Chaque intervenant porte un **détecteur multigaz**. La mesure suit donc la personne pendant ses déplacements. Les 150 bornes Wi-Fi assurent la couverture des installations et transmettent les informations au réseau Ethernet du site.

**L’exposition de chaque agent peut être surveillée en temps réel.** Cette remontée d’information permet de repérer rapidement une exposition dangereuse et d’organiser l’intervention. La protection repose à la fois sur la détection et sur la prise en compte des alertes.

## Partie 4 — Comment justifier l’utilisation d’un séparateur de boues biologiques ?

La centrifugeuse épaissit les boues avant leur valorisation. Le moteur entraîne à la fois le bol et une vis conique qui évacue les particules concentrées à la périphérie.

**Rappel de cours.** Moduler une puissance, c’est en régler la valeur. Convertir une énergie, c’est en changer la forme. Pour un corps de masse $m$ en rotation à la distance $r$ de l’axe, la force centrifuge dans le repère tournant a pour intensité $mr\Omega^2$.

### Q4.1

> [!INDICATION]
> Suivre le trajet de la puissance sur le DR3, depuis le variateur jusqu’au bol et à la vis. Repérer le composant à partir duquel le transfert se fait par un arbre tournant.

#### Solution

L’alimentation électrique du variateur est déjà indiquée. Les trois autres flèches de la chaîne de puissance se complètent dans l’ordre suivant.

| Liaison | Nature de l’énergie |
|---|---|
| Variateur de vitesse vers moteur | **Électrique** |
| Moteur vers multiplicateur à arbres parallèles | **Mécanique de rotation** |
| Multiplicateur vers bol et vis conique | **Mécanique de rotation** |

Le variateur adapte l’alimentation du moteur, qui convertit l’énergie électrique en rotation de son arbre. Le multiplicateur permet à la vis de tourner plus vite que le bol tout en conservant la nature mécanique du transfert.

### Q4.2

> [!INDICATION]
> Convertir d’abord le nombre de tours par minute en tours par seconde. De quel angle le bol tourne-t-il en un tour ?

#### Solution

La fréquence de rotation $n$ vaut 2 600 tr/min. En une seconde, le bol effectue environ 43,33 tours. Chaque tour correspond à $2\pi$ radians.

$$
\begin{aligned}
\Omega_{\text{bol}} &= \frac{2\pi n}{60} \\
&= \frac{2\pi\times 2\,600}{60}\ \mathrm{rad\,s^{-1}} \\
&\approx \boxed{272\ \mathrm{rad\,s^{-1}}}
\end{aligned}
$$

> [!PIEGE]
> La division par 60 convertit les minutes en secondes. Il faut encore convertir les tours en radians pour obtenir une vitesse angulaire.

### Q4.3

> [!INDICATION]
> Relire la phrase juste après Q4.2. Puis, dans la formule du DT7, chercher quel produit de deux grandeurs représente la masse mise en rotation.

> [!INDICATION]
> Vérifier à quelle grandeur s’applique le carré et dans quelle unité sort le résultat avant la conversion en kilonewtons.

#### Solution

L’énoncé impose maintenant **300 rad/s**. La masse volumique de 1 200 kg/m³ et le volume de 1 m³ donnent une masse de 1 200 kg. Le modèle du DT7 utilise le rayon du bol, soit 0,335 m.

$$
\begin{aligned}
F_{\mathrm{cb}} &= \rho_{\text{boues}}V_{\text{bol}}R_{\text{bol}}\Omega_{\text{bol}}^2 \\
&= 1\,200\times 1\times 0{,}335\times 300^2\ \mathrm{N} \\
&= 36\,180\,000\ \mathrm{N} \\
&= \boxed{36\,180\ \mathrm{kN}}
\end{aligned}
$$

Le facteur de conversion est de 1 000 N par kN. La dépendance au carré de la vitesse explique pourquoi l’emploi des 272 rad/s de la question précédente changerait sensiblement le résultat.

### Q4.4

> [!INDICATION]
> Comparer les deux forces à volume, rayon et vitesse identiques. En déduire quelle phase vient au contact de la vis de convoyage.

#### Solution

La force atteint 36 180 kN pour les boues et 30 200 kN pour l’eau. Le rapport de ces forces vaut environ 1,20. À volume égal, la force centrifuge sur les boues est donc supérieure d’environ 20 %.

Dans le bol, les particules les plus denses se déplacent vers la périphérie par rapport à l’eau. La vis conique les racle et les conduit vers l’évacuation des boues. L’eau sort à l’autre extrémité. **La séparation par centrifugation réduit la teneur en eau et augmente la siccité.**

> [!METHODE]
> À rayon et vitesse donnés, l’accélération centrifuge est la même pour les deux phases. La différence de masse volumique explique la différence de force sur des volumes égaux.

## Partie 5 — Peut-on valider l’implantation d’une torchère ?

La torchère sert à éliminer le méthane excédentaire. Pour étudier son implantation, il faut distinguer le poids du fût, la charge de la torchère équipée sur ses appuis et la charge de l’ensemble sur le sol.

**Rappel de cours.** Une masse se mesure en kilogrammes. Son poids est une force $P=mg$ en newtons. Si une charge normale se répartit uniformément sur une surface $S$, la contrainte moyenne de compression vaut $P/S$. Un pascal correspond à un newton par mètre carré.

### Q5.1

> [!INDICATION]
> Observer la section du fût simplifié du DT8. Quelle partie de la section circulaire contient effectivement de l’inox ?

> [!INDICATION]
> Déduire le rayon intérieur du rayon extérieur et de l’épaisseur. Convertir toutes les dimensions dans la même unité avant de calculer le volume.

#### Solution

Le diamètre extérieur de 1 500 mm vaut 1,500 m et l’épaisseur vaut 0,010 m. Pour passer du bord extérieur au bord intérieur le long d’un rayon, on traverse une épaisseur de paroi.

$$
\begin{aligned}
R &= \frac{D}{2} \\
&= 0{,}750\ \mathrm{m} \\
r &= R-E_p \\
&= 0{,}740\ \mathrm{m}
\end{aligned}
$$

La section d’inox est la couronne comprise entre les deux disques. Cette section est constante sur les 7 m de hauteur.

$$
\begin{aligned}
V &= \pi H(R^2-r^2) \\
&= 7\pi(0{,}750^2-0{,}740^2)\ \mathrm{m^3} \\
&\approx \boxed{0{,}328\ \mathrm{m^3}}
\end{aligned}
$$

Cela représente environ $3{,}28\times10^8\ \mathrm{mm^3}$.

> [!PIEGE]
> L’aire d’une couronne fait intervenir la différence des carrés des rayons. Le carré de leur différence ne tiendrait compte que de l’épaisseur et donnerait le même résultat pour tous les diamètres.

### Q5.2

> [!INDICATION]
> La masse volumique permet de passer du volume d’inox à la masse du fût. Faire ensuite l’inventaire de tout ce qui repose sur les cornières avant de partager la charge.

#### Solution

Le fût est en inox 316 de masse volumique 8 000 kg/m³. En conservant le volume arrondi de la question précédente, on trouve

$$
\begin{aligned}
m_{\text{fût}} &= \rho_{\text{inox}}V \\
&\approx 8\,000\times 0{,}328\ \mathrm{kg} \\
&= \boxed{2\,624\ \mathrm{kg}}
\end{aligned}
$$

Les accessoires représentent 1 250 kg supplémentaires. Les quatre cornières soutiennent donc ensemble une masse d’environ 3 874 kg, soit un poids de 38 004 N. En supposant quatre appuis également chargés,

$$
\begin{aligned}
P_c &= \frac{(m_{\text{fût}}+m_{\text{équipements}})g}{4} \\
&\approx \frac{(2\,624+1\,250)\times 9{,}81}{4}\ \mathrm{N} \\
&\approx \boxed{9\,501\ \mathrm{N}}
\end{aligned}
$$

**Chaque cornière reprend environ 9,5 kN.**

> [!METHODE]
> Avec le volume conservé en mémoire sans arrondi intermédiaire, on obtient environ 2 621 kg et 9 494 N par appui. L’écart avec le calcul précédent vient du volume arrondi à 0,328 m³. À deux chiffres significatifs, la charge par appui est identique.

### Q5.3

> [!INDICATION]
> Changer de surface d’appui. Pour le sol, relever les deux cotes hors tout de la dalle sur la vue de dessus du DT8 et le poids qui inclut la dalle elle-même.

> [!INDICATION]
> Exprimer la contrainte calculée et la résistance à la compression dans la même unité avant toute comparaison.

#### Solution

Les cotes du DT8 donnent une longueur de 4,00 m et une largeur de 2,50 m. Toute la face inférieure de la dalle est supposée en contact avec le sol.

$$
\begin{aligned}
S &= L\ell \\
&= 4{,}00\times 2{,}50\ \mathrm{m^2} \\
&= \boxed{10\ \mathrm{m^2}}
\end{aligned}
$$

La charge totale de 200 000 N donnée par l’énoncé inclut le béton, la torchère et les autres équipements. On utilise un million de pascals par mégapascal.

$$
\begin{aligned}
\sigma_{\text{sol}} &= \frac{P_{\text{total}}}{S} \\
&= \frac{200\,000}{10}\ \mathrm{Pa} \\
&= 20\,000\ \mathrm{Pa} \\
&= \boxed{0{,}020\ \mathrm{MPa}}
\end{aligned}
$$

La contrainte admissible vaut 0,10 MPa. La contrainte calculée n’en représente que 20 %. **Le sol peut donc supporter l’installation dans ce modèle de répartition uniforme.**

### Q5.4

> [!INDICATION]
> Pour l’intérêt environnemental, comparer les deux destinations possibles du méthane excédentaire. Pour la faisabilité, préciser ce que vérifie chacun des deux calculs de charge précédents.

#### Solution

La réinjection valorise le méthane produit. Quand le stockage tampon ne suffit plus et que le réseau ne peut absorber l’excédent, une partie du méthane risque d’être émise directement. La combustion complète transforme ce méthane en CO₂ et en eau. Le méthane ayant un pouvoir de réchauffement plus élevé que le CO₂ à masse égale, **la combustion de l’excédent limite l’impact climatique du rejet**.

La torchère équipée transmet environ 9,5 kN par cornière à la dalle. L’ensemble transmet au sol une contrainte moyenne de 0,020 MPa, inférieure à la limite de 0,10 MPa. **Le corrigé retient l’implantation sur la dalle existante.** La portance du sol est vérifiée et la résistance propre de la dalle est admise, faute de valeur admissible spécifique dans le dossier.

> [!PIEGE]
> Une résistance donnée pour le sol ne permet pas de conclure sur la résistance du béton au droit de chaque appui. Il faut toujours nommer le matériau et la surface auxquels s’applique la comparaison.

## Partie enseignement spécifique — Systèmes d’information et numérique

La production de biogaz dépend notamment de la température du digesteur. Les documents DTS1 à DTS4 décrivent la mesure, les DTS5 à DTS8 sa transmission et le DTS9 son exploitation par le programme de surveillance.

## Partie A — Comment maîtriser la température au sein du digesteur pour garantir son bon fonctionnement ?

La station doit disposer d’une mesure assez fine et assez rapide pour suivre la température du digesteur. On remonte des exigences à la sonde et au convertisseur.

**Rappel de cours.** Une PT100 est une thermorésistance dont la valeur nominale est de 100 Ω à 0 °C. Une grandeur analogique peut varier continûment. Un convertisseur analogique-numérique (CAN) associe à un intervalle de tension un code parmi un nombre fini de codes. L’écart de tension correspondant à un pas de code se nomme le quantum.

### QA.1

> [!INDICATION]
> Sur le DRS1, suivre les flèches de gauche à droite. Pour chaque groupe de composants, chercher le verbe qui décrit sa fonction. Pour chaque flèche, identifier la grandeur qui porte l’information à cet endroit.

> [!INDICATION]
> Comparer l’emplacement du pont de Wheatstone aux unités prévues dans le DRS2. Repérer le composant qui marque le passage à une suite de bits.

#### Solution

Le premier bloc reçoit directement la température du digesteur. Le bloc central prépare puis numérise le signal. Le dernier permet de consulter la température sur place et de l’envoyer à la supervision.

| Fonction à inscrire sur le DRS1 | Constituants |
|---|---|
| **Acquérir** | Sonde PT100 |
| **Traiter** | Pont de Wheatstone, amplification, filtre et CAN |
| **Communiquer** | Module de communication PROFIBUS-PA et afficheur |

Les quatre repères de flux permettent de suivre les transformations successives.

| Flux | Emplacement | Nature de l’information |
|---|---|---|
| F1 | Entrée de la PT100 | Grandeur physique, température du digesteur |
| F2 | De la PT100 au pont | Information analogique portée par la résistance de la sonde |
| F3 | Du filtre au convertisseur analogique-numérique (CAN) | Tension analogique conditionnée |
| F4 | Sortie du CAN | Information numérique sur 15 bits |

Le DRS1 corrigé indique « tension analogique » pour F2. Or la flèche F2 arrive **avant le pont** et le DRS2 indique des ohms. La PT100 y présente une résistance variable. Le pont transforme ensuite cette variation en une tension analogique que l’on peut amplifier et filtrer.

### QA.2

> [!INDICATION]
> Reporter les deux températures extrêmes du DTS2 sur les abscisses des caractéristiques. Lire en ordonnée ce que deviennent ces deux valeurs pour F2 et F3.

> [!INDICATION]
> Un code sur $N$ bits admet $2^N$ combinaisons. Si le premier code porte le numéro zéro, quel numéro porte le dernier ?

#### Solution

La plage de la PT100 s’étend de −50 °C à 400 °C. Sur la première courbe, les résistances correspondantes se lisent à quelques ohms près. La seconde courbe montre que le conditionneur utilise toute la plage de tension disponible à l’entrée du CAN.

Pour F4, les codes sont des entiers non signés sur 15 bits. On distingue leur nombre et le plus grand entier représentable.

$$
\begin{aligned}
N_{\text{codes}} &= 2^{15} \\
&= 32\,768 \\
C_{\max} &= N_{\text{codes}}-1 \\
&= 32\,767
\end{aligned}
$$

**DRS2 complété**

| Flux | Minimum | Maximum | Unité |
|---|---:|---:|---|
| F1 | −50 | 400 | °C |
| F2 | ≈ 80 | ≈ 255 | Ω |
| F3 | 0 | 5 | V |
| F4 | 0 | 32 767 | Sans unité |

Pour F2, le barème accepte les lectures de 80 à 85 Ω au minimum et de 250 à 260 Ω au maximum.

### QA.3

> [!INDICATION]
> Comparer les échelles verticales des trois relevés du DTS3. Quels tracés présentent les mêmes irrégularités à des amplitudes très différentes ?

> [!INDICATION]
> Entre l’entrée et la sortie du filtre, observer séparément la tendance sur plusieurs minutes et les fluctuations beaucoup plus rapides.

#### Solution

Le relevé n° 3 montre une tension de l’ordre de 0,002 à 0,003 V, soit quelques millivolts. Le n° 1 présente la même allure irrégulière à l’échelle de plusieurs volts. L’amplification relie donc le n° 3 au n° 1.

Sur le relevé n° 2, la tension suit toujours la montée lente observée sur le n° 1, mais les oscillations rapides sont très atténuées. Le filtre laisse passer les basses fréquences. On obtient ainsi le **DRS3** suivant.

| Composant | Entrée | Sortie |
|---|---|---|
| Amplificateur | Relevé n° 3 | Relevé n° 1 |
| Filtre **passe-bas** | Relevé n° 1 | Relevé n° 2 |

> [!METHODE]
> Pour reconnaître un amplificateur, comparer les amplitudes en tenant compte des graduations. Pour identifier un filtre, chercher quelles composantes du signal sont atténuées.

### QA.4

> [!INDICATION]
> Utiliser la formule du DTS2 avec le nombre d’intervalles entre le premier et le dernier code. Convertir la pleine échelle en millivolts avant de diviser.

#### Solution

Les deux codes extrêmes sont 0 et 32 767. L’étendue de tension vaut 5 V, soit 5 000 mV. Avec la convention du DTS2, on partage cette étendue en 32 767 intervalles.

$$
\begin{aligned}
q &= \frac{U_{\max}-U_{\min}}{2^N-1} \\
&= \frac{5\,000}{32\,767}\ \mathrm{mV} \\
&\approx \boxed{0{,}1526\ \mathrm{mV}}
\end{aligned}
$$

Un pas de code correspond donc à environ **0,153 mV**, soit un peu plus de 150 µV.

### QA.5

> [!INDICATION]
> Partir du quantum que l’énoncé impose pour la suite. Combien de degrés correspondent à un volt sur la caractéristique de conditionnement ?

> [!INDICATION]
> Calculer chaque étendue par différence entre maximum et minimum. Garder les parenthèses autour de la température minimale.

#### Solution

La température parcourt 450 °C pendant que la tension varie de 5 V. La pente inverse de la caractéristique est donc de 90 °C par volt. Il faut exprimer le quantum dans l’unité de tension utilisée pour cette pente.

$$
\begin{aligned}
q_{\text{imposé}} &= 0{,}16\ \mathrm{mV} \\
&= 1{,}6\times10^{-4}\ \mathrm{V}
\end{aligned}
$$

Un pas de tension correspond à la variation de température suivante.

$$
\begin{aligned}
R &= q\,\frac{T_{\max}-T_{\min}}{U_{\max}-U_{\min}} \\
&= 1{,}6\times10^{-4}\times\frac{400-(-50)}{5-0}\ {}^\circ\mathrm{C} \\
&= \boxed{0{,}0144\ {}^\circ\mathrm{C}}
\end{aligned}
$$

Le résultat de 0,018 °C du corrigé fourni s’explique par l’emploi de 0,20 mV. Avec les 0,16 mV fixés dans l’énoncé, on retient **0,0144 °C par pas**.

> [!PIEGE]
> Un dixième de millivolt est de l’ordre de $10^{-4}$ V. Un résultat de plusieurs degrés par pas signalerait ici un oubli de conversion.

### QA.6

> [!INDICATION]
> Chercher les deux exigences de mesure dans le DTS4. Laquelle s’évalue avec la plus petite variation détectable ? Quelle donnée de la sonde permet de vérifier la seconde ?

#### Solution

Le temps de réponse à 90 % est la durée nécessaire pour que la mesure accomplisse 90 % de sa variation finale après un changement brusque de température. Le DTS1 donne ce temps pour la sonde choisie.

| Critère du DTS4 | Exigence | Résultat | Conclusion |
|---|---|---|---|
| Résolution | Distinguer 0,02 °C | Un pas de 0,0144 °C | Conforme |
| Temps de réponse à 90 % | Inférieur à 30 s | 21 s | Conforme |

**La chaîne satisfait les deux critères étudiés.** Même la valeur de 0,018 °C indiquée dans le barème reste inférieure à 0,02 °C et conduit à la même décision.

> [!METHODE]
> Une résolution plus petite permet de discerner des variations plus fines. La justesse de la mesure dépend aussi d’autres caractéristiques, comme l’étalonnage.

## Partie B — Comment garantir la transmission des informations et la sécurité du site ?

Le capteur partage le bus de terrain avec d’autres équipements. Il doit être identifiable, transmettre assez vite et convenir à l’environnement du digesteur.

**Rappel de cours.** Le débit binaire indique le nombre de bits transmis par seconde. Un octet contient huit bits de données. Le format de transmission du DTS6 ajoute à chaque octet des bits de synchronisation et de contrôle. Le bit de poids faible est appelé LSB, celui de poids fort MSB.

### QB.1

> [!INDICATION]
> Construire une grille avec trois lignes pour le débit, la distance et le classement de zone. Relever les exigences dans l’énoncé et le DTS4, puis lire une seule colonne à la fois dans le DTS5.

#### Solution

L’exigence 5.3.3 du DTS4 demande une vitesse de transmission **strictement supérieure à 10 kbit/s**. Le bus doit couvrir au moins 200 m. Les équipements étudiés doivent convenir à une atmosphère explosible de zone 0.

| Critère | Besoin du site | PROFIBUS-PA dans le DTS5 |
|---|---|---|
| Débit | Plus de 10 kbit/s | 31,2 kbit/s |
| Longueur | Au moins 200 m | 1 900 m au maximum |
| Atmosphère explosible | Zone 0 | Zone 0, marquage II 1G |

**PROFIBUS-PA satisfait simultanément les trois conditions.** Parmi les autres colonnes, HART est également donné pour la zone 0, mais son débit de 3 600 bit/s reste insuffisant. Les autres solutions du tableau sont données pour les zones 1 ou 2.

> [!PIEGE]
> Les valeurs de 300 m et de 19,2 kbit/s lues dans le corrigé fourni appartiennent à la colonne MODBUS. La colonne PROFIBUS-PA se trouve à l’extrémité droite du DTS5.

### QB.2

> [!INDICATION]
> Décomposer l’adresse décimale en une somme de puissances de deux distinctes. Reporter chaque chiffre binaire sous son poids en respectant le sens du DRS4.

> [!INDICATION]
> Après les sept bits d’adresse, deux sélecteurs restent à positionner. Relever dans le texte comment valider l’adressage matériel.

#### Solution

À partir de 89, on retire d’abord 64. Il reste 25, puis 9 après retrait de 16 et enfin 1 après retrait de 8.

$$
\begin{aligned}
89 &= 64+16+8+1 \\
(89)_{10} &= \boxed{(1011001)_2}
\end{aligned}
$$

L’écriture binaire habituelle commence par le poids 64. Le DRS4 commence à gauche par le poids 1. On grise la case haute pour ON, la case basse pour OFF.

| Poids du commutateur | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| Position | ON | OFF | OFF | ON | ON | OFF | ON |

Le sélecteur **SW/HW se place sur HW**, en bas, pour utiliser ces sept commutateurs. **ADDR ACTIVE se place sur ON**, en haut, pour valider cette adresse. Les trois commutateurs barrés restent hors de la question.

> [!METHODE]
> Contrôler le dessin en additionnant les poids inscrits au-dessus des seuls commutateurs d’adresse placés sur ON. Ce contrôle fonctionne quel que soit l’ordre des commutateurs.

### QB.3

> [!INDICATION]
> Prendre le débit précis indiqué dans le DTS6 et l’exprimer en bits par seconde. Quelle opération donne le temps occupé par un seul bit ?

> [!INDICATION]
> Compter les cases comprises entre le début du bit de départ et la fin du bit d’arrêt pour un octet. Répéter ce motif sur toute la trame.

#### Solution

Le DTS6 donne 31,25 kbit/s, soit 31 250 bit/s. C’est cette valeur précise qui sert au calcul de durée.

$$
\begin{aligned}
t_b &= \frac{1}{D} \\
&= \frac{1}{31\,250}\ \mathrm{s} \\
&= \boxed{32\ \mu\mathrm{s}}
\end{aligned}
$$

Le format transmis est celui du DTS6. Le chronogramme DRS5 permet d’en vérifier la longueur sur l’un des octets déjà complets.

| Champ | Nombre de bits | Rôle |
|---|---:|---|
| Départ | 1 | Marquer le début du mot |
| Données | 8 | Porter la valeur de l’octet |
| Parité | 1 | Permettre un contrôle de parité paire |
| Arrêt | 1 | Marquer la fin du mot |
| **Total** | **11** | **Transmission d’un octet complet** |

Les 14 octets du DTS7 comprennent les champs de service et les données utiles. Chaque octet occupe 11 temps de bit, soit 352 µs. On trouve pour la trame sans pause supplémentaire

$$
\begin{aligned}
N_{\text{bits}} &= 14\times(1+8+1+1) \\
&= 154 \\
t_{\text{trame}} &= N_{\text{bits}}\,t_b \\
&= 154\times32\ \mu\mathrm{s} \\
&= \boxed{4{,}928\ \mathrm{ms}}
\end{aligned}
$$

**La trame dure environ 4,93 ms.** Le corrigé fourni annonce 13 bits par octet, 182 bits et environ 5,8 ms. L’addition des quatre champs donne 11 bits et le diagramme ne comporte aucun des deux bits supplémentaires par octet que ce calcul supposerait.

### QB.4

> [!INDICATION]
> Identifier l’expéditeur de la réponse. Écrire chacun des deux chiffres hexadécimaux de son adresse sur quatre bits.

> [!INDICATION]
> Le sens d’écriture d’un octet et l’ordre temporel d’émission sont différents. Utiliser les étiquettes LSB et MSB du DRS5, puis vérifier la parité.

#### Solution

Le maître `0x2F` a demandé une mesure. Dans la réponse, il est le destinataire (DA) et le capteur est la source (SA). L’adresse de celui-ci est `0x59`. Les chiffres 5 et 9 donnent les groupes `0101` et `1001`. L’octet usuel s’écrit ainsi **`01011001`**, du poids fort au poids faible.

La transmission commence par D0, le bit le plus à droite dans cette écriture. Les huit cases de données à tracer dans le sens du temps sont donc **`1 0 0 1 1 0 1 0`**. Les données comportent déjà quatre bits à 1. Le bit de parité doit donc valoir **0** pour que ce nombre reste pair.

| Départ | D0 | D1 | D2 | D3 | D4 | D5 | D6 | D7 | Parité | Arrêt |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |

Sur le DRS5, le niveau est haut sur D0, sur les deux cases consécutives D3 et D4, puis sur D6. Les autres cases de données restent au niveau bas. Chaque case dure 32 µs.

> [!PIEGE]
> La parité se calcule sur les données et le bit de parité. Le départ et l’arrêt servent au cadrage. Ils ne participent pas au calcul de parité.

### QB.5

> [!INDICATION]
> À partir du DTS7, repérer où commence et où finit le champ PDU sur les deux lignes du DRS5. Lire les valeurs hexadécimales associées à ce seul champ.

> [!INDICATION]
> Consulter la colonne HEX du DTS8 pour chaque valeur. Conserver les signes de ponctuation et le symbole de l’unité.

#### Solution

Le champ PDU occupe les positions 5 à 12. Les trois premiers octets de données se trouvent à la fin de la première ligne. Les cinq suivants se lisent au début de la seconde ligne, avant le contrôle FCS. Le DTS8 associe chaque octet à un caractère.

| Hexadécimal | 30 | 33 | 36 | 2C | 31 | 34 | B0 | 43 |
|---|---|---|---|---|---|---|---|---|
| Caractère | 0 | 3 | 6 | , | 1 | 4 | ° | C |

La table étendue du sujet associe notamment `2C` à la virgule et `B0` au symbole degré. La chaîne transmise est **`036,14°C`**. Une fois le zéro de présentation retiré, la mesure vaut **36,14 °C**.

> [!METHODE]
> Les valeurs hexadécimales inscrites sous le chronogramme représentent déjà les octets reconstitués. On peut les chercher directement dans la table de caractères.

### QB.6

> [!INDICATION]
> Relier les critères de sélection du bus à ce que prouve la trame de réponse. Traiter séparément l’aptitude à transmettre et la compatibilité avec l’environnement.

#### Solution

La réponse identifie le capteur d’adresse 89 et livre les huit caractères de la mesure. La température de 36,14 °C est cohérente avec la plage de fonctionnement de 35 à 37 °C. La portée couvre les 200 m requis et le débit dépasse les 10 kbit/s demandés.

**Le choix de PROFIBUS-PA est pertinent pour transmettre les mesures en zone ATEX 0**, avec les équipements de catégorie II 1G prévus dans le dossier. C’est la compatibilité du matériel retenu avec cette zone qui justifie le volet sécurité du choix.

## Partie C — Comment le traitement des informations délivrées par les capteurs permet-il d’optimiser la surveillance ?

Le système surveille la température présente et ses variations. Une valeur encore acceptable peut s’accompagner d’une évolution assez rapide pour déclencher une alarme.

**Rappel de cours.** Un diagramme de séquence se lit de haut en bas. Un appel de fonction peut regrouper plusieurs messages, dont une requête et sa réponse. En Python, les indices d’une liste commencent à zéro. Le bloc `else` est exécuté quand la condition du `if` est fausse.

### QC.1

> [!INDICATION]
> Identifier sur le DTS9 le dialogue avec chacune des deux tables de données. Lire les commentaires des lignes 134 et 135 pour attribuer le calcul des variations et les tests d’alarme.

#### Solution

Le script initialise les états à zéro puis demande l’historique des températures. Une fois les données reçues, il détermine les écarts de température, effectue quatre tests et écrit le résultat dans la table des alarmes. Le **DRS6** se complète ainsi.

| Ligne | Instruction Python | Messages | Rôle |
|---|---|---|---|
| 12 | `alarmes = [0, 0, 0, 0]` | 1 | Initialisation des quatre états |
| 134 | `read_data_digesteur()` | 2, 3 et 4 | Lecture des relevés de la dernière heure et calcul des variations de température |
| 135 | `check_alarms()` | 5, 6, 7 et 8 | Tests et mise à jour des quatre alarmes |
| 136 | `write_data_alarmes_digesteur()` | 9 | Écriture des états dans la table `alarmes_digesteur` |

Le commentaire de la ligne 134 lui attribue le calcul des écarts sur 5 minutes et sur 1 heure, qui correspond au message 4. Le barème rattache ce message à la ligne 135. Les messages 5 à 8 correspondent successivement aux alarmes de température haute, de température basse, de variation sur 5 minutes et de variation sur 1 heure. Chaque cadre `opt` indique la condition à remplir pour que l’alarme correspondante passe à 1.

### QC.2

> [!INDICATION]
> Lire dans le commentaire du DRS7 l’ordre des quatre alarmes. Retrouver la position de `alarm_Tinf` en comptant les indices à partir de zéro.

> [!INDICATION]
> Le test est déjà écrit à la ligne 86. S’inspirer du bloc précédent pour définir la valeur de la case dans les deux branches, même lorsque la température revient dans la plage admise.

#### Solution

L’alarme basse est le deuxième élément de la liste. Son indice est donc **1**. La ligne 86 compare la température au seuil bas `T_sinf`, fixé à 35,1 °C. Les lignes 87 à 89 complètent cette ligne de la manière suivante.

```python
if T < T_sinf:
    alarmes[1] = 1
else:
    alarmes[1] = 0
```

Le `else` s’aligne sur le `if`. Chaque affectation est décalée d’un niveau supplémentaire. Le test strict permet de vérifier les trois cas autour du seuil.

| Température d’essai | Résultat du test `T < T_sinf` | Valeur de `alarmes[1]` |
|---|---|---:|
| 35,0 °C | Vrai | 1 |
| 35,1 °C | Faux | 0 |
| 35,2 °C | Faux | 0 |

**L’alarme est donc remise à zéro dès que la température atteint ou dépasse le seuil bas.**

> [!PIEGE]
> Le seuil d’alarme basse de 35,1 °C laisse une marge de 0,1 °C avant la limite de fonctionnement de 35 °C. Conserver la variable `T_sinf` dans le test.

### QC.3

> [!INDICATION]
> Repérer dans le texte la périodicité propre au stockage de l’ensemble des capteurs. Combien d’enregistrements un capteur produit-il en une heure à cette cadence ?

> [!INDICATION]
> Calculer successivement le nombre de relevés en 30 jours pour un capteur, le nombre total de relevés et le volume d’octets. Convertir en Mo à la fin.

#### Solution

Le digesteur fait l’objet de mesures toutes les 10 secondes et le programme d’alarme s’exécute toutes les minutes. Pour dimensionner l’archivage de l’ensemble du site, le texte spécifie **un enregistrement toutes les 5 minutes par capteur**.

Si $\Delta t$ est le temps en minutes entre deux enregistrements, le nombre horaire de relevés par capteur est

$$
\begin{aligned}
f &= \frac{60}{\Delta t} \\
&= \frac{60}{5} \\
&= 12\ \text{relevés par heure}
\end{aligned}
$$

Sur 30 jours, un capteur fournit 8 640 relevés. Avec 320 capteurs, on en conserve 2 764 800. On note $n$ le nombre de capteurs et $b$ la taille moyenne d’un relevé en octets. La durée de conservation $d$ s’exprime en jours.

$$
\begin{aligned}
V &= n\,b\,f\times 24\,d \\
&= 320\times 10\times 12\times 24\times 30\ \text{octets} \\
&= 27\,648\,000\ \text{octets} \\
&= \boxed{27{,}648\ \mathrm{Mo}}
\end{aligned}
$$

Il faut donc prévoir **environ 28 Mo de données utiles** pour les 30 jours. On utilise ici le mégaoctet décimal, soit un million d’octets. Le volume des index et des autres éléments de gestion de la base n’est pas précisé.

### QC.4

> [!INDICATION]
> Une mesure dans la plage normale suffit-elle à exclure une alarme de variation ? Distinguer le suivi immédiat de la conservation de l’historique.

#### Solution

La supervision recueille la température, la hauteur des boues et la pression toutes les 10 s. Le script examine chaque minute la température actuelle et l’historique de la dernière heure. Il peut signaler quatre situations.

| Alarme | Condition d’activation du DRS7 |
|---|---|
| Température haute | Température supérieure à 36,9 °C |
| Température basse | Température inférieure à 35,1 °C |
| Variation sur 5 min | Écart absolu supérieur à 0,2 °C |
| Variation sur 1 h | Écart absolu supérieur à 0,8 °C |

Avec les 36,14 °C de la trame, aucune des deux alarmes de seuil ne se déclenche. Il faudrait aussi connaître les mesures d’il y a 5 min et d’il y a 1 h pour conclure sur les deux autres alarmes. Cette distinction explique l’intérêt de lire l’historique.

**La supervision aide l’opérateur à détecter aussi bien un dépassement qu’une dérive.** Les états sont inscrits dans la table des alarmes. L’historique des 320 capteurs représente environ 28 Mo de données utiles pour 30 jours sur le serveur local, avant transfert pour archivage externe.

## Bilan

Une même démarche sert dans les deux parties. Identifier la grandeur demandée, relever la donnée qui s’y rapporte, faire le calcul dans une unité cohérente puis comparer à une exigence précise.

| Savoir-faire à réutiliser | Contrôle à faire sur ce sujet |
|---|---|
| Exploiter un tableau de dimensionnement | Distinguer les coefficients par équivalent-habitant des coefficients par kilogramme de pollution. |
| Comparer deux bilans | Vérifier le signe de la production de gaz et de la valorisation finale. Le bilan du type 2 baisse de 30,6 %. |
| Passer d’une charge à une contrainte | Identifier le support. Une cornière reçoit environ 9,5 kN et le sol subit en moyenne 0,020 MPa. |
| Suivre une chaîne d’acquisition | Nommer l’unité à chaque étape. Les 0,16 mV imposés correspondent à 0,0144 °C. |
| Lire un codage binaire | Distinguer les sept bits d’adresse, l’octet de données et les onze bits effectivement transmis. |
| Interpréter un programme | Tester une valeur juste au seuil puis de chaque côté. Identifier la cadence propre à chaque traitement. |

**Pour s’entraîner**, refaire le passage de l’adresse 89 aux commutateurs puis à l’octet SA sans regarder le tableau. Reprendre ensuite le calcul du stockage en divisant par deux l’intervalle d’enregistrement. À durée de conservation constante, le nombre de relevés et le volume doivent doubler.
