# Bac technologique STI2D — Corrigé — Bac STI2D 2024 - Systèmes d'Information et Numérique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2e239dd0aa2d1a695472b8549d1fc67eb182dcc4#diff-453fe10b3c9cb722e6e5492152b3a68cd83e28873d20f27696737cf85d179ba0) |

## Présentation du sujet

Le téléphérique urbain **Téléo** parcourt 3 km de l’université Paul-Sabatier (UPS) à l’Oncopole (ONC), avec un arrêt au CHU de Rangueil. Comment offrir un trajet rapide et accessible, tout en limitant la dépense énergétique et en gardant le contact avec une cabine en mouvement ?

L’épreuve du 20 juin 2024 dure **4 h**. Les deux volets sont indépendants, à traiter sur des copies séparées. Le sujet autorise la calculatrice en mode examen ou de type collège et demande de rendre tous les documents réponses.

- **Partie commune · 2 h 30 · 12 points** — 29 questions sur la mobilité, l’énergie, l’accessibilité, la vidéoprotection et la ventilation des cabines.
- **Systèmes d’information et numérique · 1 h 30 · 8 points** — 18 questions sur Ethernet, le Wi-Fi, le bus KNX et la commande thermique d’un coffret.

Les questions de lecture directe (Q1.1, Q2.1, Q4.5, Q5.1, QB.3, QC.1) permettent d’avancer rapidement. Réserver du temps aux deux calculs en plusieurs étapes, de la vitesse à la facture électrique en partie 2, puis de la température au programme Arduino en partie C. Une valeur fournie pour la suite permet de poursuivre même si un calcul précédent manque.

## Partie 1 — Le téléphérique de Toulouse est-il une solution de mobilité urbaine durable et environnementale ?

Deux trajets relient les mêmes terminus. Pour les comparer, il faut distinguer parts de déplacements, temps de parcours et émissions par passager-kilomètre.

### Q1.1

> [!INDICATION]
> Sur les deux diagrammes du DT2, repérer la même catégorie à deux dates différentes. Pour savoir si elle est majoritaire, situer sa part par rapport à la moitié du total.

#### Solution

En France métropolitaine, plus de la moitié des déplacements de 2019 se font en **voiture**. Pour mesurer l’évolution d’une part en points de pourcentage, on retranche la valeur initiale à la valeur finale.

- **Voiture** — De 65 % en 2008 à 63 % en 2019, soit **−2 points**.
- **Transports en commun** — De 8 % en 2008 à 9 % en 2019, soit **+1 point**.

> [!PIEGE]
> Un écart de deux points entre deux parts ne signifie pas que le nombre de trajets a diminué de 2 %. Il faudrait connaître les effectifs totaux des deux années pour conclure sur ce nombre.

### Q1.2

> [!INDICATION]
> Lire tout le bloc « Permettre un débit » du DT1. Distinguer le débit initial du débit visé après ajout de cabines.

> [!INDICATION]
> Vérifier les contraintes simultanément dans chaque colonne du DT3. Quelle ligne du tableau départage les technologies qui transportent assez de voyageurs ?

#### Solution

L’exigence 11 prévoit **1 500 personnes par heure et par sens**, avec une extension à **2 000 personnes par heure et par sens** par simple ajout de cabines. La vitesse maximale possible doit être de **7,5 m/s** et le parcours mesure **3 km**.

Toutes les colonnes du DT3 annoncent un débit maximal supérieur à 2 000 personnes par heure et par sens. C’est la longueur qui départage les solutions.

- Les monocâbles couvrent couramment entre 150 et 300 m.
- Les doubles monocâbles atteignent 800 m sur les installations citées.
- La bicâble atteint 1 500 m, la moitié du parcours demandé.
- La tricâble atteint 3 000 m, ce qui couvre la distance UPS–ONC.

La **solution 3S** atteint aussi 7,5 m/s et peut transporter jusqu’à 4 500 voyageurs par heure et par sens. Dans cette architecture, deux câbles supportent le chariot tandis qu’un câble tracteur le met en mouvement.

### Q1.3

> [!INDICATION]
> Séparer le temps de déplacement du temps passé à l’arrêt. Quelle distance faut-il utiliser pour le trajet aérien ?

> [!INDICATION]
> Travailler en mètres et en secondes, puis convertir la durée totale en minutes avant de la retrancher à chacune des durées en voiture.

#### Solution

**Rappel de cours.** À vitesse constante, la distance parcourue est le produit de la vitesse et du temps de mouvement. On ajoute la durée des arrêts au temps de mouvement.

La liaison aérienne fait 3 000 m. Les 7,4 km du sujet concernent la route. La cabine s’arrête une seule fois, au CHU.

$$
\begin{aligned}
t &= \frac{d}{v}+t_{\mathrm{CHU}}\\
  &= \left(\frac{3\,000}{7{,}5}+20\right)\ \mathrm{s}\\
  &= 420\ \mathrm{s}.
\end{aligned}
$$

La division par 60 donne **7 min**, dont 20 s à l’arrêt. Pour chaque situation, le gain se calcule par

$$g=t_{\mathrm{voiture}}-t_{\text{Téléo}}.$$

- En circulation normale, le trajet en voiture dure 14 min. On gagne donc **7 min**.
- Aux heures de pointe, il dure 28 min. On gagne alors **21 min**.

Le temps de parcours est donc divisé par deux en temps normal et par quatre en pointe dans ce modèle.

### Q1.4

> [!INDICATION]
> Lire l’unité commune de l’infographie du DT4. Placer au numérateur le mode de transport cité en premier dans la question.

#### Solution

Les valeurs du DT4 concernent toutes un passager transporté sur un kilomètre. La voiture émet 300 g de CO₂ dans cette comparaison, le téléphérique 10 g. Les unités disparaissent dans le quotient.

$$
\begin{aligned}
R &= \frac{e_{\mathrm{voiture}}}{e_{\text{Téléo}}}\\
  &= \frac{300}{10}\\
  &= 30.
\end{aligned}
$$

**Les émissions de CO₂ par passager-kilomètre sont divisées par 30 avec Téléo.** Ce facteur correspond à celui communiqué par Tisséo sur le DT5.

> [!PIEGE]
> Multiplier chaque valeur par la distance du trajet correspondant donnerait le bilan de deux parcours de longueurs différentes. La comparaison du DT4 porte sur une même distance.

### Q1.5

> [!INDICATION]
> Formuler un avantage mesurable pour le voyageur et un autre pour la collectivité. À quelle condition le projet peut-il alléger la circulation sur la rocade ?

#### Solution

Pour le voyageur, Téléo permet de rejoindre le CHU et les deux terminus sur un trajet indépendant du trafic routier. Dans le modèle étudié, **le gain de temps passe de 7 min en circulation normale à 21 min en pointe**, lorsque la rocade est la plus chargée.

Pour la collectivité, **le téléphérique a la plus faible émission par passager-kilomètre du DT4**. Si des automobilistes choisissent cette liaison, ils retirent des véhicules de la rocade et contribuent à réduire les émissions de gaz à effet de serre.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

Deux décisions sont étudiées séparément. Le choix des organes de transmission détermine les pertes. Le choix des vitesses de fonctionnement modifie la puissance demandée au cours de la journée.

### Q2.1

> [!INDICATION]
> Suivre le câble tracteur sur le DT6. Pour chaque poulie touchée, chercher si le dessin lui associe un moteur.

#### Solution

Le câble touche **trois poulies**. Les **deux moteurs** M1 et M2 peuvent entraîner les **deux poulies motrices**. La troisième, mobile, assure la déviation et le réglage de la tension. Chaque moteur peut entraîner seul le câble, comme on le suppose pour la suite.

### Q2.2

> [!INDICATION]
> À chaque frontière du DR1, déterminer si ce qui circule est encore électrique ou si un arbre tourne déjà.

> [!INDICATION]
> Les deux systèmes ont la même fonction en sortie. Repérer le composant qui, dans le premier système, adapte la vitesse à celle de la poulie.

#### Solution

Le variateur règle la vitesse en modifiant l’alimentation du moteur. À la sortie du moteur, on cherche si un organe supplémentaire doit adapter la vitesse et le couple pour entraîner la poulie.

- **Dans les deux systèmes**, le variateur reçoit de l’**énergie électrique** et fournit de l’**énergie électrique modulée** au moteur.
- **Système 1** — Le moteur asynchrone délivre de l’**énergie mécanique de rotation** au réducteur. Celui-ci fournit à la poulie de l’**énergie mécanique de rotation adaptée**.
- **Système 2** — Le moteur sans balais délivre directement à la poulie de l’**énergie mécanique de rotation adaptée**.

> [!METHODE]
> Pour compléter un diagramme de blocs internes, lire chaque flèche du bloc qui fournit l’énergie vers celui qui la reçoit. Nommer le flux sur la flèche.

### Q2.3

> [!INDICATION]
> Imaginer une même puissance électrique à l’entrée de chaque variateur. Quelle fraction en reste-t-il après chaque composant ?

#### Solution

**Rappel de cours.** Le rendement d’un convertisseur est la fraction de la puissance absorbée qui devient utile.

$$\eta=\frac{P_{\mathrm{utile}}}{P_{\text{absorbée}}}.$$

En série, la sortie d’un composant alimente le suivant. Les rendements se multiplient donc. Pour le système 1, il faut tenir compte des trois étages. Pour le système 2, le variateur et le moteur suffisent.

$$
\begin{aligned}
r_1 &= \eta_{\mathrm{var}}\eta_{\mathrm{asyn}}\eta_{\mathrm{red}}\\
    &= 0{,}97\times 0{,}96\times 0{,}92\\
    &= 0{,}856704.
\end{aligned}
$$

$$
\begin{aligned}
r_2 &= \eta_{\mathrm{var}}\eta_{\mathrm{mot}}\\
    &= 0{,}97\times 0{,}95\\
    &= 0{,}9215.
\end{aligned}
$$

Avec 100 kW à l’entrée, il resterait environ 85,7 kW à la poulie du premier système et 92,15 kW à celle du second. **Le système 2 en prise directe (Direct Drive) offre le meilleur rendement global**, même si son moteur seul a un rendement légèrement inférieur. Il évite les pertes dans le réducteur.

### Q2.4

> [!INDICATION]
> Sur le graphe inférieur du DT7, lire d’abord la hauteur du palier, puis l’abscisse du dernier arrêt. Identifier la gare où se produit l’arrêt intermédiaire.

#### Solution

Le palier donne la vitesse maximale. Le premier retour à zéro après le départ marque l’arrivée au CHU. Le second, juste au-delà de la graduation 500 s pour la vitesse 2, marque l’arrivée à l’Oncopole. La lecture inclut les accélérations, les ralentissements et l’arrêt intermédiaire.

La durée de référence en voiture est de 14 minutes, soit 840 secondes. Pour la vitesse 1, le DR3 indique déjà 560 s.

```text
DR3                     Vitesse 1     Vitesse 2
Vitesse maximale          6,0 m/s       6,8 m/s
Durée UPS–ONC               560 s   500 à 510 s
Comparaison à 840 s    Inférieure    Inférieure
```

**Les deux réglages sont plus rapides que la voiture en circulation normale.** Le temps à vitesse 2 est compris entre 8 min 20 s et 8 min 30 s.

> [!PIEGE]
> Le modèle de la Q1.3 impose une vitesse de croisière différente. Pour le DR3, lire le temps sur la courbe complète évite de négliger les phases de démarrage et de freinage.

### Q2.5

> [!INDICATION]
> Le câble avance d’une circonférence à chaque tour de poulie si le contact se fait sans glissement. Relier la vitesse tangentielle à la vitesse angulaire.

#### Solution

**Rappel de cours.** Un point à la distance $R$ de l’axe parcourt un arc de longueur $R\theta$ pour une rotation d’angle $\theta$ en radians. La relation sur les vitesses est donc

$$v=R\omega.$$

La cote de 4,55 m est le diamètre. En la divisant par deux, on obtient un rayon de 2,275 m.

$$
\begin{aligned}
\omega_2 &= \frac{v_2}{R}\\
         &= \frac{6{,}8}{2{,}275}\ \mathrm{rad\,s^{-1}}\\
         &\approx \boxed{2{,}99\ \mathrm{rad\,s^{-1}}}.
\end{aligned}
$$

### Q2.6

> [!INDICATION]
> Quelle est l’expression de la puissance mécanique quand le mouvement est une rotation ? Examiner le préfixe de l’unité de couple.

#### Solution

Le produit du couple en N·m par la vitesse angulaire en rad/s donne une puissance en watts. Le couple de 307 kN·m vaut 307 000 N·m. En gardant le préfixe kilo dans le calcul, le résultat s’exprime directement en kilowatts.

$$
\begin{aligned}
P_2 &= C\,\omega_2\\
    &= 307\times\frac{6{,}8}{2{,}275}\ \mathrm{kW}\\
    &\approx \boxed{917{,}6\ \mathrm{kW}}.
\end{aligned}
$$

Le moteur et la poulie tournent à la même vitesse en prise directe.

> [!PIEGE]
> Arrondir d’abord la vitesse angulaire à 2,99 rad/s conduirait à 917,93 kW. Cet écart vient de l’arrondi intermédiaire.

### Q2.7

> [!INDICATION]
> Repérer de quel côté de l’ensemble variateur-moteur se trouve la puissance déjà connue. La valeur cherchée doit-elle être plus grande ou plus petite ?

#### Solution

L’entrée de la chaîne reçoit la puissance électrique $P_{a2}$, la sortie fournit la puissance mécanique $P_2$. Pour les deux plages horaires, l’énoncé fixe directement le rendement global à 95 %. Ce rendement s’utilise une seule fois.

$$\eta=\frac{P_2}{P_{a2}}.$$

On isole la puissance reçue en entrée.

$$
\begin{aligned}
P_{a2} &= \frac{P_2}{\eta}\\
       &= \frac{917{,}6}{0{,}95}\ \mathrm{kW}\\
       &\approx \boxed{965{,}9\ \mathrm{kW}}.
\end{aligned}
$$

La différence de 48,3 kW correspond aux pertes.

### Q2.8

> [!INDICATION]
> Pour calculer ce qui est facturé, choisir la puissance du bon côté du moteur et la durée pendant laquelle la vitesse 2 est utilisée.

#### Solution

**Rappel de cours.** Une puissance constante de 1 kW maintenue pendant une heure correspond à une énergie de 1 kWh. On conserve donc la durée de fonctionnement en heures.

Pour les deux heures de pointe, on obtient

$$
\begin{aligned}
E_2 &= P_{a2}\,\Delta t_2\\
    &\approx 965{,}9\times 2\ \mathrm{kWh}\\
    &\approx \boxed{1\,931{,}8\ \mathrm{kWh}}.
\end{aligned}
$$

Le DR3 fournit la première colonne de résultats.

```text
DR3                         Régime 1      Régime 2
Vitesse angulaire         2,64 rad/s    2,99 rad/s
Puissance mécanique        809,67 kW      917,6 kW
Puissance absorbée         852,28 kW      965,9 kW
Énergie sur la plage   13 636,55 kWh   1 931,8 kWh
```

### Q2.9

> [!INDICATION]
> Identifier les deux scénarios portant chacun sur une journée entière. Trouver d’abord la quantité d’énergie économisée, puis appliquer le tarif unitaire.

#### Solution

Avec les deux consommations journalières données, le gain d’énergie vaut

$$
\begin{aligned}
\Delta E &= E_{\mathrm{max}}-E_{\text{modulé}}\\
         &= (19\,200-15\,569)\ \mathrm{kWh}\\
         &= 3\,631\ \mathrm{kWh}.
\end{aligned}
$$

Au tarif TTC de 0,075 € par kWh, l’économie journalière est

$$
\begin{aligned}
G &= \Delta E\times p_{\mathrm{kWh}}\\
  &= 3\,631\times 0{,}075\ \mathrm{EUR}\\
  &= 272{,}325\ \mathrm{EUR}.
\end{aligned}
$$

**L’économie journalière s’élève à 272,33 € TTC** après arrondi au centime.

> [!METHODE]
> Pour comparer deux stratégies d’exploitation, utiliser la même durée pour les deux bilans. Les deux heures de pointe ne constituent qu’une partie de la journée à vitesse modulée.

### Q2.10

> [!INDICATION]
> Associer à chaque solution une cause physique d’économie. Contrôler ensuite les durées de trajet à l’aide de l’exigence 12 du DT1.

#### Solution

Le **moteur en prise directe** supprime les pertes du réducteur. À puissance mécanique égale, il faut donc fournir moins de puissance électrique. La **variation de vitesse selon l’affluence** agit aussi sur la puissance utile demandée. À couple constant, elle diminue quand la vitesse de rotation diminue.

- **Faible affluence** — Environ 560 s à 6 m/s, sous la limite de 12 min (720 s).
- **Pointe** — Entre 500 et 510 s à 6,8 m/s, sous la limite de 10 min (600 s).

**La modulation économise 3 631 kWh par jour** et laisse dans les deux cas une durée inférieure à celle du trajet en voiture, même en circulation normale.

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

On vérifie sur le plan les conditions de stationnement, puis sur le profil en long la pente d’accès au quai.

### Q3.1

> [!INDICATION]
> Utiliser les rubriques du DR4 comme grille de lecture du DT8. Pour chaque ligne, chercher une cote, un symbole ou une mention du plan qui justifie la réponse.

> [!INDICATION]
> Séparer le parking principal de l’arrêt minute. Distinguer une dimension minimale d’un dévers maximal.

#### Solution

Le parking principal comporte 500 places. La part minimale de places adaptées est de 2 %. L’effectif requis vaut donc

$$
\begin{aligned}
N_{\mathrm{PMR}} &= \frac{p}{100}\,N_{\mathrm{total}}\\
                 &= \frac{2}{100}\times 500\\
                 &= 10.
\end{aligned}
$$

Le DT8 montre deux rangées de cinq places près de la rampe. La rubrique « Repérage » du DR4 est déjà remplie.

- **Situation — oui.** Les dix places adaptées sont proches de la rampe d’accès au quai.
- **Repérage — oui pour les deux critères.** Les places sont signalées par un marquage au sol et des panneaux verticaux.
- **Nombre — oui.** Les dix places requises sont présentes, en plus de celle de l’arrêt minute.
- **Caractéristiques dimensionnelles — oui pour les trois critères.** Le dévers maximal de 1,75 % est inférieur à 2 %. La largeur de 3,30 m et la longueur de 5 m atteignent les minima exigés. La place en épi de l’arrêt minute mesure 6,25 m de long, soit une surlongueur de 1,25 m pour un minimum de 1,20 m.
- **Atteinte et usage — oui.** Les interphones vidéo sur bornes basses permettent de voir le conducteur.

**Le plan respecte toutes les exigences du tableau.** La place supplémentaire de l’arrêt minute n’intervient pas dans le calcul des dix places du parking.

### Q3.2

> [!INDICATION]
> Repérer sur le DT9 les altitudes des deux profils demandés puis les cotes horizontales comprises entre eux. Les deux séries de mesures utilisent-elles la même unité ?

> [!INDICATION]
> Une pente de 1 % correspond à une élévation d’un mètre pour cent mètres parcourus horizontalement. Construire le même rapport avec les données du profil.

#### Solution

Les altitudes sont données en mètres et les distances horizontales en millimètres. Pour la hauteur gagnée, on soustrait l’altitude de départ à celle d’arrivée.

$$
\begin{aligned}
H &= z_{6\mathrm{N}}-z_{1\mathrm{N}}\\
  &= (145{,}649-144{,}414)\ \mathrm{m}\\
  &= 1{,}235\ \mathrm{m}.
\end{aligned}
$$

De 1N à 6N, il y a cinq intervalles. Ainsi, la première cote de 7 310 mm s’écrit 7,310 m. On s’arrête au droit de 6N, avant le dernier tronçon allant vers 7N.

$$
\begin{aligned}
L &= L_{12}+L_{23}+L_{34}+L_{45}+L_{56}\\
  &= (7{,}310+4{,}700+7{,}680+4{,}700+7{,}680)\ \mathrm{m}\\
  &= 32{,}070\ \mathrm{m}.
\end{aligned}
$$

**Rappel de cours.** Le pourcentage de pente rapporte la dénivelée à la distance horizontale, ces deux longueurs étant exprimées dans la même unité.

$$
\begin{aligned}
p &= 100\,\frac{H}{L}\\
  &= 100\times\frac{1{,}235}{32{,}070}\\
  &\approx 3{,}85.
\end{aligned}
$$

**La pente moyenne est de 3,85 %.** Cela correspond à une montée de 3,85 cm pour un mètre horizontal.

> [!PIEGE]
> La cote globale du dessin s’étend jusqu’à 7N. L’utiliser avec la dénivelée limitée à 6N associerait deux parcours différents.

### Q3.3

> [!INDICATION]
> Rassembler les contrôles du parking et celui de la rampe. Examiner la note qui accompagne la représentation simplifiée du DT9.

#### Solution

Le parking satisfait les cinq rubriques du DR4. La pente de la rampe nord, de **3,85 %**, est inférieure à la limite de **6 %**. **La zone Oncopole est conforme pour les critères étudiés.** Les documents ne permettent pas de contrôler les éventuels ressauts ni la hauteur des garde-corps.

Le dévers concerne l’inclinaison transversale du stationnement. La pente de la rampe se mesure dans le sens de la montée. C’est ce qui explique l’emploi de deux limites différentes dans ce dossier.

## Partie 4 — Comment identifier une personne à distance ?

On vérifie la capacité d’adressage du réseau, puis la résolution utile de la caméra au niveau des portes.

### Q4.1

> [!INDICATION]
> Écrire le masque en décimal pointé. Quels octets doivent rester communs à toutes les adresses ? Relever ensuite les adresses déjà occupées sur le DR2.

#### Solution

**Rappel de cours.** Une adresse IPv4 comporte quatre octets. Le préfixe `/16` réserve les seize premiers bits au réseau. Le masque `255.255.0.0` impose donc de conserver les octets `172.20`. Les seize bits restants permettent de distinguer les hôtes.

Le DR2 réserve déjà les terminaisons `.1`, `.2` et `.100` sur `172.20.0.x`, ainsi que `.11` à `.14` pour UPS et `.21` à `.24` pour ONC. On peut prolonger cette organisation.

```text
Caméra    Adresse IPv4 et préfixe
V_CHU01   172.20.0.31/16
V_CHU02   172.20.0.32/16
V_CHU03   172.20.0.33/16
V_CHU04   172.20.0.34/16
```

**Ces adresses sont compatibles et distinctes.** Toute autre attribution de quatre adresses d’hôtes libres du même réseau convient.

### Q4.2

> [!INDICATION]
> Compter les bits qui restent variables après le préfixe. Deux combinaisons ont un usage collectif et doivent être retirées du nombre d’adresses attribuables.

#### Solution

Avec 16 bits d’hôte, on dispose de 65 536 combinaisons. La première désigne le réseau `172.20.0.0` et la dernière correspond à la diffusion `172.20.255.255`.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{32-16}-2\\
                 &= \boxed{65\,534}.
\end{aligned}
$$

**65 534 hôtes peuvent donc être adressés.** Le nombre de 280 caméras est très inférieur à cette capacité. Le préfixe proposé suffit.

### Q4.3

> [!INDICATION]
> En vue de dessus, tracer l’axe qui relie la caméra au milieu de la zone. Repérer le côté opposé à l’angle situé à la caméra dans l’un des deux triangles rectangles.

#### Solution

L’angle d’ouverture total de 70° se répartit de part et d’autre de l’axe. Dans chaque demi-champ, le côté adjacent mesure 6 m et le côté opposé représente la moitié de la largeur cherchée. Par définition de la tangente,

$$\tan\left(\frac{\alpha}{2}\right)=\frac{L/2}{d}.$$

En isolant la largeur et en calculant en degrés, on obtient

$$
\begin{aligned}
L &= 2d\tan\left(\frac{\alpha}{2}\right)\\
  &= 2\times 6\tan(35^\circ)\ \mathrm{m}\\
  &\approx \boxed{8{,}4\ \mathrm{m}}.
\end{aligned}
$$

Un demi-champ couvre donc environ 4,2 m de part et d’autre du centre.

### Q4.4

> [!INDICATION]
> Employer la nouvelle largeur précisée juste avant cette question. La convertir dans l’unité demandée, puis déterminer quelle portion revient à un pixel.

#### Solution

Pour la suite, le sujet retient 8,5 m. On répartit donc 850 cm sur 2 688 pixels horizontaux.

$$
\begin{aligned}
\ell_{\mathrm{px}} &= \frac{L}{N_{\mathrm{px}}}\\
                   &= \frac{850}{2\,688}\ \mathrm{cm/pixel}\\
                   &\approx \boxed{0{,}316\ \mathrm{cm/pixel}}.
\end{aligned}
$$

Cela correspond à environ **3,16 mm par pixel** sur le quai.

> [!PIEGE]
> Le quotient inverse exprime la densité de pixels par centimètre. Pour choisir le bon sens du rapport, partir de l’unité demandée.

### Q4.5

> [!INDICATION]
> Lire le besoin opérationnel du DT1, puis retrouver exactement son libellé dans une colonne du DT10.

#### Solution

L’exigence 20 concerne l’**identification dans de bonnes conditions**. Dans le DT10, le minimum de 20 pixels correspond à la reconnaissance et celui de 80 pixels à l’identification en conditions difficiles. La colonne qui s’applique ici fixe un minimum de **40 pixels sur la largeur du visage**.

### Q4.6

> [!INDICATION]
> Combien de fois la largeur représentée par un pixel tient-elle dans celle d’un visage ? Comparer le résultat au seuil correspondant au besoin retenu.

#### Solution

Pour un visage de 16 cm de large et la valeur imposée de 0,32 cm par pixel,

$$
\begin{aligned}
N_{\mathrm{visage}} &= \frac{\ell_{\mathrm{visage}}}{\ell_{\mathrm{px}}}\\
                     &= \frac{16}{0{,}32}\\
                     &= 50.
\end{aligned}
$$

**Les 50 pixels obtenus dépassent le minimum de 40.** L’exigence d’identification dans de bonnes conditions est vérifiée.

La marge est de dix pixels. On peut aussi contrôler le résultat dans l’autre sens. Quarante pixels de 0,32 cm représentent 12,8 cm, une largeur inférieure aux 16 cm du visage étudié.

## Partie 5 — Comment assurer le confort thermique des passagers dans une cabine ?

On relie les flux d’air aux commandes des ventilateurs bas (VB) et de l’extracteur (VEX), puis on mesure l’effet des spoilers.

### Q5.1

> [!INDICATION]
> Dans l’exigence 22 du DT1, relever les deux conditions de fonctionnement et préciser quelle température sert de référence.

#### Solution

Le critère porte sur l’échauffement de la cabine par rapport à l’extérieur. Par temps chaud, on calcule

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}.$$

Cet écart peut atteindre **+2 °C en fonctionnement normal** et **+5 °C en arrêt prolongé**.

La formule « ne doit pas dépasser » autorise l’égalité avec la limite.

### Q5.2

> [!INDICATION]
> Orienter le dessin du DR5 avec la flèche de déplacement. Distinguer les grilles passives des ventilateurs placés en partie basse.

> [!INDICATION]
> Identifier par où l’air doit pouvoir s’échapper quand la cabine roule, puis quand elle est immobile avec des passagers.

#### Solution

En marche, le déplacement impose une circulation naturelle de l’avant vers l’arrière. À l’arrêt, l’extraction en toiture aspire l’air extérieur par les grilles des deux côtés. Pour chaque face, les grilles haute et basse ont le même sens de circulation. L’avant est à gauche sur le DR5.

```text
Emplacement       Marche normale     Arrêt prolongé
Grilles avant     → air entrant      → air entrant
Grilles arrière   → air sortant      ← air entrant
VB avant          → vers le centre   → vers le centre
VB arrière        ← vers le centre   ← vers le centre
VEX en toiture    Arrêté             ↑ air sortant
```

Barrer VEX en marche normale. **Les flèches de VB pointent l’une vers l’autre dans les deux dessins.**

### Q5.3

> [!INDICATION]
> Regrouper les huit lignes du DR5 par couples de même mode. Pour chaque couple, vérifier si une modification de DP change la sortie VB.

#### Solution

B1 et B0 sélectionnent le mode. DP signale une présence au niveau 1. Une sortie à 1 commande la marche.

- En mode normal, seuls les VB sont nécessaires en présence de voyageurs.
- En arrêt prolongé avec des voyageurs, les VB et VEX fonctionnent ensemble.
- En extraction, les deux commandes restent actives quelle que soit la présence.
- En parking, elles restent inactives.

```text
Mode             B1   B0   DP   VB   VEX
Normal            0    0    0    0     0
Normal            0    0    1    1     0
Arrêt prolongé    0    1    0    0     0
Arrêt prolongé    0    1    1    1     1
Extraction        1    0    0    1     1
Extraction        1    0    1    1     1
Parking           1    1    0    0     0
Parking           1    1    1    0     0
```

La colonne **VB** à reporter, de haut en bas, est donc **`0 1 0 1 1 1 0 0`**.

### Q5.4

> [!INDICATION]
> Suivre les branches « oui » et « non » dans l’ordre du DR6. Pour chaque chemin, retrouver la ligne correspondante de la table de vérité.

> [!INDICATION]
> Quand deux branches se rejoignent avant une case d’action, chercher la commande commune aux deux situations.

#### Solution

En mode normal, le test de présence décide uniquement de la commande VB. Les deux chemins aboutissent au même arrêt de VEX. En arrêt prolongé, le test de présence commande les deux sorties. Si les trois tests de mode sont négatifs, la cabine est en parking.

```text
Tant que vrai
    Si fonctionnement normal
        Si présence de passagers
            Activer VB
        Sinon
            Arrêter VB
        Fin si
        Arrêter VEX
    Sinon si arrêt prolongé
        Si présence de passagers
            Activer VB
            Activer VEX
        Sinon
            Arrêter VB
            Arrêter VEX
        Fin si
    Sinon si extraction
        Activer VB
        Activer VEX
    Sinon
        Arrêter VB
        Arrêter VEX
    Fin si
Fin tant que
```

> [!METHODE]
> Vérifier le passage d’un mode à l’autre. Par exemple, une cabine qui quitte l’extraction pour le mode normal doit recevoir une consigne explicite pour VEX, même si les VB restent actifs.

### Q5.5

> [!INDICATION]
> Pour chaque essai du DT11, comparer les températures à la même référence extérieure. Un essai doit satisfaire les deux conditions pour être retenu.

#### Solution

La température extérieure est de 37,5 °C. Avec les limites de la Q5.1, la cabine peut donc atteindre 39,5 °C en marche et 42,5 °C à l’arrêt prolongé. On soustrait 37,5 °C à chaque relevé pour obtenir les écarts.

Les températures sont en degrés Celsius. L’écart figure entre parenthèses.

```text
Essai   Spoilers            Marche   Arrêt prolongé   Conforme
1       Aucun          38,5 (+1,0)      44,0 (+6,5)        Non
2       Arrière seul   38,0 (+0,5)      42,7 (+5,2)        Non
3       Avant seul     38,5 (+1,0)      42,7 (+5,2)        Non
4       Les deux       37,7 (+0,2)      42,0 (+4,5)        Oui
```

Les quatre configurations conviennent en marche. À l’arrêt, le premier essai dépasse la limite de 1,5 °C. Les essais 2 et 3 atteignent 42,7 °C, soit encore 0,2 °C de trop. L’essai 4 à 42 °C laisse une marge de 0,5 °C. **Seule l’association des spoilers avant et arrière respecte les deux contraintes** dans les conditions de ces essais.

## Partie A — Comment communiquer et maintenir la communication entre la cabine et le réseau informatique local tout le long du trajet ?

Après décodage d’une trame, on dimensionne la liaison Wi-Fi. Les sens montant et descendant sont définis **du point de vue de la cabine**.

### QA.1

> [!INDICATION]
> Utiliser le DTS1 pour repérer la position et la longueur des champs. Lire leurs valeurs sur le DRS1, qui contient la trame étudiée.

> [!INDICATION]
> Comparer l’ordre d’apparition des adresses dans l’en-tête Ethernet à celui des adresses dans l’en-tête IP. Poursuivre la lecture sur la ligne suivante si nécessaire.

#### Solution

Une adresse MAC occupe six octets. Ethernet commence par la destination, puis donne la source. Dans l’en-tête IPv4, les deux adresses de quatre octets apparaissent dans l’ordre source puis destination.

```text
Champ                 Source              Destination
Octets MAC            0006 à 000B         0000 à 0005
Adresse MAC           c8:58:c0:9e:9d:eb   14:13:33:ee:b0:e1
Octets IPv4           001A à 001D         001E à 0021
IPv4 en hexadécimal   AC 14 0A 01         AC 14 65 05
IPv4 en décimal       172.20.10.1         172.20.101.5
```

L’adresse IP de destination est à cheval sur deux lignes. Ses deux derniers octets sont `65 05` au début de la ligne `0020`. En hexadécimal, A vaut 10 et C vaut 12. On peut ainsi vérifier deux des conversions du tableau.

$$
\begin{aligned}
(\mathrm{AC})_{16} &= 10\times16+12\\
                   &= 172\\
(65)_{16} &= 6\times16+5\\
          &= 101.
\end{aligned}
$$

Le schéma du réseau permet de conclure que **le poste de supervision envoie le message à l’écran voyageurs de la cabine n° 1**.

> [!PIEGE]
> Les adresses de l’exemple du DTS1 appartiennent à une autre trame. Seule la position des champs de cet exemple sert au décodage du DRS1.

### QA.2

> [!INDICATION]
> Chercher la ligne et la colonne dont les repères donnent ensemble `0x0042`. Avancer octet par octet jusqu’au marqueur de fin de chaîne.

#### Solution

L’octet de départ se trouve ligne `0040`, colonne `02`. La table ASCII du DTS2 permet de lire la suite jusqu’à la colonne `0B` incluse.

```text
Octets   43 48 55 3E 31 33 3A 32 30 00
ASCII     C  H  U  >  1  3  :  2  0 fin
```

La suite `43 48 55 3E 31 33 3A 32 30 00` occupe dix octets. **L’écran affiche `CHU>13:20`.** L’octet `30` code le chiffre zéro tandis que l’octet `00` arrête la lecture.

### QA.3

> [!INDICATION]
> Situer l’intervalle de temps sur le graphe par rapport aux pylônes. Rechercher dans le DTS3 la règle qui fait choisir un client fixe à la cabine.

#### Solution

D’après le DTS3, la cabine se connecte à un seul client fixe à la fois. Entre 442 et 463 s, elle se trouve entre P3 et P2.

La baisse du débit montant traduit l’éloignement de P3. **La remontée brusque correspond à la connexion au client de P2**, dont le signal est alors plus puissant. La cabine change ainsi de zone de couverture sans attendre d’arriver sous le pylône suivant.

### QA.4

> [!INDICATION]
> Identifier chaque courbe grâce à la légende de droite. Chercher pour chacune le creux le plus bas et le sommet le plus haut sur l’ensemble du trajet.

#### Solution

La courbe supérieure représente les transmissions émises par la cabine et la courbe inférieure les données reçues. La graduation verticale est commune aux deux.

- **Liaison montante (UPLINK)** — minimum de **22 Mbit/s**, maximum de **68 Mbit/s**.
- **Liaison descendante (DOWNLINK)** — minimum de **2 Mbit/s**, maximum d’environ **17 Mbit/s** à l’arrivée à ONC. Sur le reste du trajet, les crêtes les plus hautes avoisinent 15 Mbit/s.

Ce sont des lectures graphiques approchées. Pour vérifier la continuité de la communication, la valeur décisive dans chaque sens est le débit minimal disponible.

### QA.5

> [!INDICATION]
> Mettre les quatre débits dans la même unité. Dans chaque sens, comparer la demande maximale d’une cabine à ce que le réseau peut offrir au point le plus défavorable.

#### Solution

La liaison montante porte les données émises par la cabine. La liaison descendante porte celles qu’elle reçoit. Comme un mégabit vaut mille kilobits, 200 kbit/s correspondent à 0,2 Mbit/s.

```text
Sens         Besoin maximal   Débit minimal        Marge
Montant            7 Mbit/s       22 Mbit/s    15 Mbit/s
Descendant       0,2 Mbit/s        2 Mbit/s   1,8 Mbit/s
```

**Les deux marges sont positives.** Dans les conditions mesurées, le réseau permet donc la communication d’une cabine sur l’ensemble du parcours.

### QA.6

> [!INDICATION]
> Si plusieurs cabines utilisent simultanément un client, additionner leurs besoins dans chaque sens. Combien de besoins entiers tiennent dans chaque débit minimal ?

> [!INDICATION]
> Tester le nombre retenu puis une cabine supplémentaire. Une capacité excédentaire en réception peut-elle compenser un manque en émission ?

#### Solution

Pour un même sens de communication, la capacité en cabines est le quotient du débit disponible par le besoin d’une cabine, arrondi à l’entier inférieur.

$$n=\left\lfloor\frac{D_{\mathrm{disponible}}}{D_{\mathrm{cabine}}}\right\rfloor.$$

À la sortie du CHU, les débits exprimés en Mbit/s donnent

$$
\begin{aligned}
n_{\mathrm{montant}} &= \left\lfloor\frac{22}{7}\right\rfloor\\
                     &= 3\\
n_{\mathrm{descendant}} &= \left\lfloor\frac{2}{0{,}2}\right\rfloor\\
                        &= 10.
\end{aligned}
$$

**On retient trois cabines**, la plus petite des deux capacités. Trois cabines demandent 21 Mbit/s en montée et 0,6 Mbit/s en descente. Une quatrième porterait le seul besoin montant à 28 Mbit/s, au-delà des 22 Mbit/s disponibles.

## Partie B — Comment piloter l’éclairage de la gare ONC depuis le poste de supervision situé à plusieurs kilomètres ?

On suit la commande d’éclairage depuis la liaison entre les gares jusqu’au relais du quai, en décodant au passage une adresse physique KNX.

### QB.1

> [!INDICATION]
> Dans le DTS4, repérer la colonne qui permet de savoir si un seul segment peut relier les gares. Convertir toutes les distances dans la même unité.

#### Solution

UPS et ONC sont séparées de 3 000 m. Les liaisons cuivre du tableau ont une portée inférieure à 100 m par segment. Parmi les solutions optiques du DTS4, une liaison Gigabit Ethernet de type 1000BASE-LX permet de couvrir 3 km, dans la limite indiquée de 5 km.

**La fibre intégrée à l’un des câbles porteurs relie donc directement les commutateurs des deux gares.**

### QB.2

> [!INDICATION]
> Repérer les bits de début et de fin avec l’octet de contrôle déjà décodé. Isoler les huit bits utiles de chacun des deux octets suivants.

> [!INDICATION]
> Le DTS5 précise quel bit part le premier. Reconstituer séparément chaque octet dans l’ordre des poids décroissants, puis suivre les trois champs indiqués sous le tableau.

#### Solution

**Rappel de cours.** Sur l’oscillogramme, une impulsion qui descend puis remonte autour du niveau de repos code un 0. Un intervalle au niveau de repos code un 1. Après le bit de départ, les données arrivent du poids faible D0 au poids fort D7. Les bits de parité et d’arrêt et la pause sont exclus des données.

```text
Octet   Émis (D0 à D7)   Écrit (D7 à D0)   Hexadécimal
2       10101000         0001 0101         0x15
3       00011100         0011 1000         0x38
```

Chaque octet contient trois bits à 1. La parité paire ajoute dans chaque cas un bit à 1, ce qui concorde avec l’oscillogramme.

- Les quatre bits `0001` désignent la zone 1.
- Les quatre bits `0101` désignent la ligne 5.
- Les huit bits `0011 1000` désignent le participant dont le numéro vaut

$$
\begin{aligned}
(38)_{16} &= 3\times 16+8\\
          &= 56.
\end{aligned}
$$

L’adresse physique de l’émetteur est donc **`1.5.56`**, celle du module à huit sorties.

> [!PIEGE]
> Inverser l’ordre des bits à l’intérieur de chaque octet conserve la place des octets 2 et 3. Retourner d’un seul bloc les seize bits de l’adresse échangerait aussi les octets.

### QB.3

> [!INDICATION]
> Sur le DTS6, partir du libellé exact de la zone éclairée et remonter la ligne jusqu’à la bobine puis au contact du module.

#### Solution

Il existe deux mentions de quai numéro 2, dont une pour un quai non public. La branche du **quai public 2** porte le repère **KM7**. La bobine est reliée à la borne 14, associée à la borne 13 du contact de **sortie G** du module `1.5.56`.

### QB.4

> [!INDICATION]
> Calculer d’abord le nombre total de lignes utilisables. Utiliser les limites pratiques données pour le site, même si les champs binaires laissent entrevoir davantage de combinaisons.

#### Solution

Les 15 zones de 15 lignes fournissent 225 lignes de 63 participants.

$$
\begin{aligned}
N_{\mathrm{max}} &= n_{\mathrm{zones}}\,n_{\text{lignes par zone}}\,n_{\text{participants par ligne}}\\
                 &= 15\times 15\times 63\\
                 &= \boxed{14\,175}.
\end{aligned}
$$

**La capacité est suffisante pour environ 300 participants.** À titre de vérification, quatre lignes pleines ne permettent d’en raccorder que 252, tandis que cinq lignes en acceptent jusqu’à 315.

## Partie C — Comment optimiser la durée de vie des supercapacités embarquées dans la cabine ?

Les supercapacités alimentent la cabine entre les gares. On suit la mesure de température du coffret, de la thermistance au programme de ventilation.

### QC.1

> [!INDICATION]
> Repérer les deux durées de vie données sur le DTS7. Quelle condition physique change d’une durée à l’autre ? Vérifier ensuite sa plage d’utilisation.

#### Solution

La grandeur déterminante est **la température**. Le DTS7 indique une durée de vie de 10 ans à 25 °C et de seulement 1 500 h à 65 °C. **La température maximale d’utilisation est de 65 °C.**

La ventilation se déclenche bien avant cette limite pour protéger les composants.

### QC.2

> [!INDICATION]
> Suivre les liaisons du DTS8 à partir du capteur de température. Pour chaque bloc manquant, examiner quelle grandeur entre et quelle grandeur sort.

> [!INDICATION]
> Distinguer une grandeur continue, un code entier sur plusieurs bits et une commande à deux états. Repérer où l’alimentation de puissance rejoint la chaîne.

#### Solution

**Rappel de cours.** Une information analogique peut varier continûment. Une information numérique est représentée ici par un entier codé sur plusieurs bits. Une information logique ne possède que deux états, par exemple l’ordre de mise en marche ou d’arrêt.

```text
Grandeur ou signal   Nature       Bloc récepteur
Température T        Analogique   Capteur de température
Résistance RT        Analogique   Adaptation par pont diviseur
Tension UT           Analogique   CAN
Entier N             Numérique    Traitement
CMD_VENT (0 ou 1)    Logique      Interface à relais
Tension U_VENT       Analogique   Ventilateur
```

Le capteur transforme la température en résistance. Le pont adapte cette résistance en tension. **Le convertisseur analogique-numérique (CAN)** transforme ensuite la tension en un entier utilisable par le traitement. Le bloc de traitement compare cet entier à des seuils et produit l’ordre `CMD_VENT`.

L’interface à relais reçoit aussi `UBAT`. Elle commute cette alimentation pour fournir la tension `U_VENT` au ventilateur. Le flux d’air entrant dans le coffret est ainsi renouvelé par extraction.

### QC.3

> [!INDICATION]
> Repérer l’état initial sur le diagramme d’états. Lire la condition portée par la flèche qui part de cet état.

> [!INDICATION]
> À chaque pointillé du DRS4, se demander si la température vient de franchir le seuil actif dans le bon sens. Si aucune transition n’est autorisée, prolonger le palier.

#### Solution

Initialement arrêté, le ventilateur se met en marche au-dessus de 35 °C. Il faut ensuite descendre sous 25 °C pour l’arrêter. À chacun des deux seuils exacts, l’état précédent est conservé.

```text
Repère   Seuil franchi       État juste après
1        25 °C en montée     Arrêt
2        35 °C en montée     Marche
3        35 °C en descente   Marche
4        25 °C en descente   Arrêt
5        25 °C en montée     Arrêt
6        35 °C en montée     Marche
```

Les repères suivent les six pointillés du DRS4 de gauche à droite. Les intervalles du tracé sont schématiques.

```text
Repère        1     2     3     4     5     6
Marche              ┌───────────┐           ┌────
Arrêt    ───────────┘           └───────────┘
```

Le tracé commence au niveau bas, monte au **deuxième pointillé**, redescend au **quatrième**, puis remonte au **sixième** et reste haut jusqu’à la fin du dessin. L’axe du temps ne porte pas de graduation chiffrée.

> [!METHODE]
> Cette commande à deux seuils présente une hystérésis. À 30 °C, le ventilateur peut être arrêté si le coffret vient de chauffer depuis 20 °C, ou en marche s’il refroidit depuis 40 °C. L’état précédent fait partie de l’information nécessaire.

### QC.4

> [!INDICATION]
> Sur la caractéristique du DTS9, partir de l’abscisse demandée et remonter jusqu’à la courbe. Examiner les graduations verticales avant de lire la résistance.

#### Solution

L’axe des ordonnées est logarithmique. Entre 10 000 et 100 000 Ω, les traits intermédiaires représentent 20 000, 30 000, 40 000 Ω et ainsi de suite. À mi-chemin entre 30 et 40 °C sur l’axe horizontal, la courbe passe près du trait de 60 000 Ω.

$$\boxed{R_T\approx 60\ \mathrm{k}\Omega}.$$

Quand la température passe de 25 à 35 °C, la résistance passe de 100 à 60 kΩ. Cette diminution caractérise une thermistance à coefficient de température négatif (CTN).

### QC.5

> [!INDICATION]
> Sur le pont diviseur, identifier le composant situé entre le point de mesure A1 et la masse. C’est sa résistance qui intervient au numérateur.

#### Solution

Les deux résistances sont traversées par le même courant lorsque l’entrée de mesure ne prélève qu’un courant négligeable. La loi d’Ohm donne successivement

$$I=\frac{V_{\mathrm{CC}}}{R_T+R_1}.$$

$$U_T=R_1 I.$$

On remplace le courant par son expression. Les deux résistances du rapport peuvent rester en kΩ.

$$
\begin{aligned}
U_T &= V_{\mathrm{CC}}\frac{R_1}{R_1+R_T}\\
    &= 5\times\frac{100}{100+60}\ \mathrm{V}\\
    &= \boxed{3{,}125\ \mathrm{V}}.
\end{aligned}
$$

À 25 °C, les résistances égales partagent les 5 V en deux. À 35 °C, $R_T$ a diminué, la part de tension aux bornes de $R_1$ augmente. Le résultat dépasse bien 2,5 V.

### QC.6

> [!INDICATION]
> Déterminer combien de codes un mot de dix bits peut représenter. Répartir la plage de tension sur ce nombre d’intervalles.

> [!INDICATION]
> Pour trouver le code de la tension mesurée, compter les quanta entiers qu’elle contient. Conserver le quotient exact pour éviter une erreur d’arrondi.

#### Solution

Un mot de dix bits permet de représenter 1 024 valeurs, de 0 à 1 023. Selon la convention du DTS9, le quantum est la largeur en volts d’un intervalle de conversion.

$$
\begin{aligned}
q &= \frac{V_{\mathrm{REF}}}{2^n}\\
  &= \frac{5}{1\,024}\ \mathrm{V}\\
  &\approx \boxed{4{,}88\ \mathrm{mV}}.
\end{aligned}
$$

La tension d’entrée est strictement inférieure à la tension de référence. La partie entière du nombre de quanta donne le résultat de la conversion.

$$
\begin{aligned}
N &= \left\lfloor\frac{U_T}{q}\right\rfloor\\
  &= \left\lfloor\frac{1\,024\times 3{,}125}{5}\right\rfloor\\
  &= \boxed{640}.
\end{aligned}
$$

Pour 25 °C, la tension de 2,5 V vaut la moitié de la référence. Elle donne donc la moitié de 1 024, soit 512. Les deux seuils du DRS4 sont maintenant connus.

```text
Température   Résistance RT   Tension UT   Code N
25 °C                100 kΩ        2,5 V      512
35 °C               ≈ 60 kΩ      3,125 V      640
```

> [!PIEGE]
> Le plus grand code et le nombre de codes diffèrent d’une unité puisque la numérotation commence à zéro. Le dénominateur du quantum est le nombre de codes.

### QC.7

> [!INDICATION]
> Sur le DRS5, distinguer les deux connexions d’alimentation de la mesure analogique et de la commande logique. Retrouver les broches dans les commentaires du programme.

> [!INDICATION]
> Reprendre les conditions strictes du diagramme d’états. Quelle instruction faut-il éviter lorsque la mesure se trouve dans la bande où l’état précédent doit persister ?

#### Solution

On alimente le pont sous 5 V avec une masse commune à la carte. La mesure va sur l’entrée analogique et la commande du relais sur une sortie numérique.

```text
Pont, borne VCC               ───  5V
Point commun RT et R1 (UT)    ───  A1
Masse du pont                 ───  GND
Commande du relais CMD_VENT   ←──  D2
```

La fonction `setup()` s’exécute une fois. La fonction `loop()` relit ensuite le code du CAN à chaque passage. La température et le code évoluent dans le même sens, ce qui fixe le sens des comparaisons.

```cpp
int N;

void setup() {
    pinMode(A1, INPUT);
    pinMode(2, OUTPUT);
    digitalWrite(2, LOW);
}

void loop() {
    N = analogRead(A1);
    if (N > 640) digitalWrite(2, HIGH);
    if (N < 512) digitalWrite(2, LOW);
}
```

Les deux comparaisons sont strictes. **De 512 à 640 inclus, la sortie conserve sa valeur.** On peut le vérifier avec une suite de mesures appliquée juste après l’initialisation.

```text
Code lu     550   641   640   550   512   511
Sortie D2     0     1     1     1     1     0
```

Le même code 550 donne d’abord un arrêt, puis une marche après le dépassement du seuil haut. Cette vérification retrouve l’effet de mémoire du chronogramme.

> [!PIEGE]
> Ajouter un arrêt systématique dans un `else` associé au seul test du seuil haut supprimerait l’hystérésis. Le ventilateur s’arrêterait dès que le code reviendrait à 640.

## Partie D — Synthèse

La synthèse met les performances calculées en regard des trois contraintes du site.

### QD.1

> [!INDICATION]
> Reprendre successivement la contrainte de mouvement, l’étendue du site et la durée de vie des composants. Associer à chacune une solution technique et une preuve tirée des questions précédentes.

#### Solution

**Maintenir la communication pendant le trajet.** La cabine en mouvement ne peut pas garder une connexion filaire au réseau fixe. Elle sélectionne automatiquement le client Wi-Fi offrant le signal le plus puissant en traversant les treize zones. Même à la sortie du CHU, le débit montant minimal de 22 Mbit/s permet à trois cabines d’émettre chacune 7 Mbit/s. Leur réception reste également assurée.

**Piloter l’éclairage à distance.** Sur les 3 km entre UPS et ONC, une fibre intégrée à un câble porteur relie les deux gares. À ONC, le routeur IP/KNX communique avec le réseau d’éclairage. Les 14 175 adresses possibles suffisent aux quelque 300 participants. Le module `1.5.56` commande notamment le relais KM7 du quai public 2.

**Préserver les supercapacités.** Rechargées en gare, elles alimentent les équipements pendant le trajet. Comme la chaleur réduit leur durée de vie, on extrait l’air du coffret dès que sa température dépasse 35 °C. Le ventilateur ne s’arrête qu’en dessous de 25 °C. Cette commande limite l’échauffement et les commutations répétées.

## Bilan

- **Comparer deux transports.** Fixer une même unité de comparaison et distinguer temps de mouvement et temps d’arrêt.
- **Passer de la vitesse au coût.** Utiliser le rayon de la poulie, calculer la puissance mécanique, remonter à la puissance absorbée puis tenir compte des heures de marche.
- **Vérifier une exigence.** Associer à chaque seuil une mesure dans la même unité et préciser les conditions de validité de la conclusion.
- **Décoder une transmission.** Repérer les limites des champs, l’ordre des octets et l’ordre des bits dans chaque octet.
- **Dimensionner une liaison.** Comparer les besoins maximaux aux capacités minimales dans chaque sens et retenir la contrainte la plus forte.
- **Programmer une régulation.** Suivre le sens de variation de la mesure, convertir les seuils et tester le programme à la montée comme à la descente.

Pour vérifier la distinction entre les deux ventilations de Téléo, reprendre une situation où la cabine change de mode, puis une situation où le coffret revient à 30 °C. La première se résout avec une ligne de la table de vérité. La seconde exige de connaître le dernier seuil actif franchi.
