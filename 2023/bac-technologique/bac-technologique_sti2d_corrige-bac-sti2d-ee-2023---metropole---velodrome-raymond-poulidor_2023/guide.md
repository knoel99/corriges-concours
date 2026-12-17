# Bac technologique STI2D — Corrigé — Bac STI2D EE 2023 - Métropole - Vélodrome Raymond Poulidor 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dc07650c4f064348dc7d62de0d1fb954de75e2f3#diff-87d75404a0905024cc490ee5084a7282cf3e079b98917f50370d833d3880eb7c) |

## Présentation du sujet

Même à l’abri de la pluie, la piste en béton du vélodrome Raymond Poulidor peut se couvrir de gouttelettes. À Bonnac-la-Côte, près de Limoges, la soufflerie doit à la fois soutenir le dôme et fournir un air assez sec pour limiter la condensation.

Les **48 questions** se répartissent en deux parties indépendantes, à traiter sur des copies séparées pendant les **4 h** de l’épreuve.

| Partie | Temps indicatif | Travail demandé |
|---|---|---|
| Commune, 12 points | 2 h 30 | Justifier la piste (1), vérifier le soulèvement du dôme (2), choisir les générateurs (3), détecter la condensation (4) et commander le séchage (5). |
| Énergie et environnement, 8 points | 1 h 30 | Établir un bilan de puissance et une autonomie (A), lire un circuit hydraulique (B), évaluer la qualité et le coût de l’éclairage (C). |

La difficulté tient aux changements de grandeur et d’unité. Les tableaux DR1 et DR4 ainsi que la course du vérin en QB.2 sont abordables. Réserver du temps aux tracés et, en partie C, séparer au brouillon les watts, les lumens et les lux.

## Partie commune

Les sigles DT et DR désignent les documents techniques et les documents réponses. Ils deviennent DTS et DRS dans la partie spécifique.

## Partie 1 — Le type de piste et les dimensions du vélodrome sont-ils justifiés ?

On compare d’abord deux procédés constructifs. Il reste ensuite à vérifier deux exigences géométriques de la fédération. **Rappel de cours.** Dans une comparaison pondérée, chaque note est multipliée par le coefficient du critère avant de former le total.

### Q1.1

> [!INDICATION]
> Dans le DT1, distinguer ce qui concerne le chantier de ce qui concerne l’usage futur de l’espace sous la piste.

> [!INDICATION]
> Le DR1 fournit déjà deux colonnes de notes. Pour les trois autres, attribuer le point à la solution qui présente l’avantage, puis calculer chaque somme pondérée.

#### Solution

Le remblai coûte moins cher mais exige un compactage soigné pour éviter tassements et fissures. L’ossature libère de l’espace sous la dalle. Plus visible, elle exige aussi davantage de béton, dont la fabrication émet des gaz à effet de serre.

| Critère | Coefficient | Béton sur remblai | Béton sur ossature |
|---|---:|---:|---:|
| Prix | 5 | 1 | 0 |
| Mise en œuvre | 2 | 0 | 1 |
| Réalisation de vestiaires ou de locaux de stockage | 3 | 0 | 1 |
| Insertion dans le paysage | 4 | 1 | 0 |
| Bilan carbone | 3 | 1 | 0 |
| **Total pondéré** | **17** | **12** | **5** |

En développant les deux lignes de calcul du DR1, on trouve

$$
\begin{aligned}
N_{\mathrm{remblai}} &= 1\times 5+0\times 2+0\times 3+1\times 4+1\times 3 \\
N_{\mathrm{remblai}} &= 12 \\
N_{\mathrm{ossature}} &= 0\times 5+1\times 2+1\times 3+0\times 4+0\times 3 \\
N_{\mathrm{ossature}} &= 5
\end{aligned}
$$

**Le remblai obtient 12 points contre 5 pour l’ossature.** Le prix et l’intégration au paysage, les deux critères les plus fortement pondérés, lui sont tous deux favorables.

> [!METHODE]
> Ici, chaque critère attribue exactement un point à l’une des solutions. La somme des deux scores doit donc retrouver les 17 points disponibles. Ce contrôle permet de déceler un coefficient oublié ou compté deux fois.

### Q1.2

> [!INDICATION]
> Pour chaque critère du DR1, se demander qui en subit les conséquences et sur quoi elles portent.

#### Solution

| Pilier | Critère retenu | Justification |
|---|---|---|
| **Économique** | Prix | Le maître d’ouvrage finance la construction. |
| **Écologique** | Bilan carbone | La quantité de béton influe sur les émissions de gaz à effet de serre. |
| **Sociétal** | Insertion dans le paysage | L’impact visuel de l’équipement touche les riverains. |

La possibilité de construire des vestiaires aurait aussi pu illustrer le pilier sociétal par le service offert aux usagers.

### Q1.3

> [!INDICATION]
> Déterminer la distance qui correspond à l’unité de comptage choisie par la fédération. Exprimer ensuite les deux distances dans la même unité.

#### Solution

Selon le DT2, un tour mesure 250 m. Un demi-tour représente donc 125 m. Pour une distance $d$ et un tour de longueur $L$, le nombre de demi-tours vaut

$$
\begin{aligned}
n &= \frac{d}{L/2} \\
n &= \frac{1\,000}{125} \\
n &= 8
\end{aligned}
$$

Huit demi-tours, soit quatre tours, forment exactement un kilomètre. **Le nombre de demi-tours est entier, conformément à la règle de la Fédération française de cyclisme.**

> [!PIEGE]
> Donner seulement le nombre de tours complets ne répond pas à la question de la fédération. Une longueur pourrait aussi satisfaire le critère avec un nombre impair de demi-tours.

### Q1.4

> [!INDICATION]
> Repérer le rayon qui aboutit au cycliste. Quelle serait la direction de son mouvement s’il poursuivait sa course en ligne droite à partir de ce point ?

> [!INDICATION]
> La petite flèche de parcours fixe le sens. Pour la longueur du vecteur, employer l’échelle des vitesses inscrite au bas du document.

#### Solution

**Rappel de cours.** La vitesse instantanée est tangente à la trajectoire et orientée dans le sens du mouvement. La tangente à un cercle en $M$ est perpendiculaire au rayon $OM$.

Sur le DR2, $M$ est à droite de $O$. Le rayon est horizontal et le cycliste remonte le côté droit du virage. À 85 km/h, avec une échelle $k$ de 20 km/h par centimètre, la longueur à tracer est

$$
\begin{aligned}
\ell &= \frac{V}{k} \\
\ell &= \frac{85}{20}\,\mathrm{cm} \\
\ell &= 4{,}25\,\mathrm{cm}
\end{aligned}
$$

**Tracer depuis la marque du cycliste une flèche de 4,25 cm vers le haut de la feuille** et la nommer $\vec V_{\mathrm{cycliste/piste}}$.

Schéma de report sur le DR2

```text
        ^  V (4,25 cm)
        |
O ------M
```

> [!METHODE]
> Vérifier l’origine, la direction, le sens, la longueur et la légende du vecteur. Le rayon réel de 27 m n’intervient pas dans l’échelle des vitesses.

### Q1.5

> [!INDICATION]
> Sur la coupe du remblai, repérer le côté opposé à l’angle demandé. Sur quel côté du triangle la largeur de la piste est-elle cotée ?

#### Solution

**Rappel de cours.** Le sinus d’un angle aigu d’un triangle rectangle est le rapport du côté opposé à l’hypoténuse. Le dénivelé $h$ mesure 4,5 m et l’hypoténuse suit la largeur $l$ de 7 m sur la pente.

$$
\begin{aligned}
\sin\alpha_p &= \frac{h}{l} \\
\sin\alpha_p &= \frac{4{,}5}{7} \\
\alpha_p &= \arcsin\left(\frac{4{,}5}{7}\right) \\
\alpha_p &\approx 40{,}0^\circ
\end{aligned}
$$

Le DT2 impose un minimum de 39,39° et un maximum de 40,39°. **L’angle obtenu appartient à l’intervalle admis.**

> [!PIEGE]
> La tangente utiliserait la largeur projetée sur l’horizontale. Vérifier aussi que la calculatrice donne le résultat en degrés.

### Q1.6

> [!INDICATION]
> Distinguer le choix constructif de la conformité géométrique. Associer un résultat de l’étude à chaque conclusion.

#### Solution

**Le béton sur remblai est pertinent.** Le prix, l’insertion paysagère et le bilan carbone expliquent son avantage de 12 points contre 5.

**Les dimensions conviennent également.** Avec 250 m par tour, huit demi-tours donnent un kilomètre. Avec 7 m de largeur sur la pente et 4,5 m de hauteur, l’inclinaison de 40,0° respecte les bornes du DT2.

## Partie 2 — La pression intérieure est-elle suffisante pour soulever le dôme ?

Le soulèvement se décide en comparant deux forces. **Rappel de cours.** Une masse surfacique s’exprime en kilogrammes par mètre carré. Une pression représente une force par unité de surface, un pascal équivalant à un newton par mètre carré.

### Q2.1

> [!INDICATION]
> Isoler la toile. Dans le bloc « Dôme » du DT2, quelles données permettent de retrouver la masse de l’ensemble du matériau ?

#### Solution

D’après le DT2, la masse surfacique $\sigma$ est de 2,17 kg/m². La surface $S$ de 11 158 m² inclut les parties inclinées.

$$
\begin{aligned}
m &= \sigma S \\
m &= 2{,}17\times 11\,158\,\mathrm{kg} \\
m &= 24\,212{,}86\,\mathrm{kg}
\end{aligned}
$$

L’intensité de la pesanteur vaut 9,81 N/kg. La force que la Terre exerce sur la toile a pour valeur

$$
\begin{aligned}
P &= mg \\
P &= 24\,212{,}86\times 9{,}81\,\mathrm N \\
P &\approx 237\,528\,\mathrm N
\end{aligned}
$$

**Le poids vaut environ 238 kN et s’exerce verticalement vers le bas.**

> [!METHODE]
> Un ordre de grandeur permet de vérifier les unités. Une toile d’environ 24 tonnes soumise à une pesanteur proche de 10 N/kg pèse environ 240 000 N.

### Q2.2

> [!INDICATION]
> Sur le DT3, examiner l’orientation des petites flèches de pression. Chercher la surface qui intervient dans leur résultante verticale.

> [!INDICATION]
> Le dôme se soulève si la composante ascendante surpasse la force trouvée en Q2.1.

#### Solution

Les 300 Pa représentent déjà la différence entre intérieur et extérieur. Comme la pression agit perpendiculairement à chaque portion de toile, le DT3 utilise sa projection horizontale de 7 200 m² pour calculer la poussée verticale.

$$
\begin{aligned}
F &= \Delta p\,S_{\mathrm{proj}} \\
F &= 300\times 7\,200\,\mathrm N \\
F &= 2\,160\,000\,\mathrm N
\end{aligned}
$$

La force ascendante représente environ 9,1 fois le poids. **La surpression maximale est donc suffisante pour soulever le dôme sans perturbation extérieure.**

> [!METHODE]
> La pression qui équilibrerait le poids seul vaut $P/S_{\mathrm{proj}}$, soit environ 33 Pa. Les 300 Pa disponibles dépassent largement cette valeur.

### Q2.3

> [!INDICATION]
> Dans la branche « Météo » du DT4, retenir deux éléments susceptibles d’exercer un effort sur la toile.

#### Solution

**Le vent** peut déformer le dôme par sa poussée et **la neige** accumulée sur la toile augmente la charge verticale. La pression intérieure doit résister à ces sollicitations.

## Partie 3 — Comment sélectionner les générateurs d’air chaud ?

Les générateurs doivent remplacer l’air qui s’échappe. **Rappel de cours.** Un débit volumique est un volume par unité de temps. Si la vitesse est uniforme et perpendiculaire à la section de passage, le débit est le produit de la vitesse par l’aire.

### Q3.1

> [!INDICATION]
> Repérer dans la relation de l’énoncé la pression qui provoque l’écoulement. Vérifier que la masse volumique et la pression sont toutes deux en unités du système international.

#### Solution

L’écart de pression entre les deux côtés de la toile vaut 300 Pa. La masse volumique de l’air est de 1,25 kg/m³. La formule de l’énoncé donne

$$
\begin{aligned}
V &= \sqrt{\frac{2\Delta p}{\rho_{\mathrm{air}}}} \\
V &= \sqrt{\frac{2\times 300}{1{,}25}}\,\mathrm{m\,s^{-1}} \\
V &= \sqrt{480}\,\mathrm{m\,s^{-1}}
\end{aligned}
$$

$$
\boxed{V\approx 21{,}91\,\mathrm{m\,s^{-1}}}
$$

### Q3.2

> [!INDICATION]
> Imaginer le volume d’air sorti en une seconde comme un cylindre de base égale à la section des fuites. Quelle serait sa longueur ?

> [!INDICATION]
> Pour la conversion, compter combien de ces volumes sortent en une heure.

#### Solution

On regroupe les fuites en une ouverture équivalente de 0,315 m². Avec la vitesse de Q3.1 arrondie au centième, le débit vaut

$$
\begin{aligned}
Q_f &= S_f V \\
Q_f &\approx 0{,}315\times21{,}91\,\mathrm{m^3\,s^{-1}} \\
Q_f &\approx 6{,}90165\,\mathrm{m^3\,s^{-1}}
\end{aligned}
$$

Une heure compte 3 600 secondes.

$$
\begin{aligned}
Q_f &\approx 6{,}90165\times 3\,600\,\mathrm{m^3\,h^{-1}} \\
Q_f &\approx 24\,846\,\mathrm{m^3\,h^{-1}}
\end{aligned}
$$

**Le débit perdu est d’environ 6,90 m³/s, soit 24 846 m³/h.**

> [!PIEGE]
> La racine carrée non arrondie donne 24 845 m³/h à l’unité près. L’écart de 1 m³/h vient de l’arrondi de la vitesse. Avec 6,9 m³/s, on trouverait 24 840 m³/h.

### Q3.3

> [!INDICATION]
> L’énoncé précise que le débit de gonflage est donné indépendamment des fuites. Établir le besoin de l’ensemble avant de consulter les colonnes du DT5.

> [!INDICATION]
> Les trois machines sont identiques. Comparer le débit requis par machine à deux modèles voisins fonctionnant à la pression voulue.

#### Solution

Pendant le gonflage, une partie de l’air envoyé ressort immédiatement. Les générateurs doivent donc fournir à la fois les 60 000 m³/h utiles au gonflage et le débit perdu.

$$
\begin{aligned}
Q_{\mathrm{total}} &= Q_{\mathrm{gonflage}}+Q_f \\
Q_{\mathrm{total}} &\approx 84\,846\,\mathrm{m^3\,h^{-1}} \\
Q_{\mathrm{unitaire}} &= \frac{Q_{\mathrm{total}}}{3} \\
Q_{\mathrm{unitaire}} &\approx 28\,282\,\mathrm{m^3\,h^{-1}}
\end{aligned}
$$

| Modèle du DT5 à 300 Pa | Débit d’un appareil (m³/h) | Conclusion |
|---|---:|---|
| PKE320K | 21 800 | Insuffisant |
| PKE420K | 30 000 | Premier débit suffisant |
| PKE550K | 35 000 | Capacité supérieure au besoin étudié |

**On choisit trois PKE420K.** Ensemble, ils peuvent débiter 90 000 m³/h à 300 Pa pour les 84 846 m³/h requis dans ce calcul.

> [!METHODE]
> Ce dimensionnement vaut pour le gonflage étudié. La pointe exceptionnelle de 105 000 m³/h évoquée en partie A dépasse la capacité des trois seules machines.

### Q3.4

> [!INDICATION]
> À chaque étape du DR3, chercher avec quel espace le sas communique. Si les deux portes sont fermées, retrouver la dernière porte qui a été ouverte.

#### Solution

Le DR3 code la pression atmosphérique par $+$ et la pression du vélodrome par $+++$. Lors de l’entrée dans le sas, la porte extérieure est ouverte. L’air du sas est alors à la pression atmosphérique.

| Étape | État du sas | Pression à inscrire |
|---|---|---|
| 2 | La porte extérieure vient de se refermer. Le sas conserve la pression atmosphérique. | **+** |
| 3 | La porte intérieure est ouverte. Le sas s’équilibre avec le vélodrome. | **+++** |
| 4 | La porte intérieure vient de se refermer. La surpression est conservée dans le sas. | **+++** |

> [!PIEGE]
> Les étapes 2 et 4 montrent toutes deux un sas fermé. La fermeture isole le volume d’air et conserve la pression qu’il vient d’acquérir. C’est l’étape précédente qui distingue ces deux situations.

### Q3.5

> [!INDICATION]
> Comparer le volume d’air échangé lors d’un passage par le sas à celui qui pourrait s’échapper par une ouverture directe prolongée.

#### Solution

La porte extérieure se ferme avant l’ouverture de la porte intérieure. Seul le volume du sas doit être remis en pression. Une ouverture directe créerait un écoulement continu vers l’extérieur.

**Le sas limite le débit supplémentaire à fournir lors des entrées.** Les générateurs peuvent ainsi maintenir la surpression avec moins de pertes, ce qui réduit le risque d’affaissement de la toiture. Cette réduction peut permettre de choisir des générateurs de débit nominal plus faible.

## Partie 4 — Comment évaluer le risque de condensation sur la piste ?

Le DR4 regroupe six zones. **Rappel de cours.** Le point de rosée est la température à laquelle l’air refroidi à teneur en vapeur d’eau constante devient saturé. Au contact d’une piste plus froide, une partie de la vapeur se liquéfie.

### Q4.1

> [!INDICATION]
> Quelle grandeur électrique de la Pt100 varie avec la température ? Retrouver sa valeur à 0 °C pour interpréter le numérateur de la formule.

#### Solution

À 0 °C, la sonde présente une résistance de 100 Ω. Dans le modèle fourni, une hausse de 1 °C augmente sa résistance de 0,385 Ω. Si $R$ est exprimée en ohms, la température en degrés Celsius est donnée par

$$
\theta=\frac{R-100}{0{,}385}
$$

Les deux premières sondes dépassent la résistance de référence de 2,7 Ω et 3,1 Ω respectivement.

$$
\begin{aligned}
\theta_1 &= \frac{2{,}7}{0{,}385}\,^\circ\mathrm C \\
\theta_1 &\approx 7{,}01\,^\circ\mathrm C \\
\theta_2 &= \frac{3{,}1}{0{,}385}\,^\circ\mathrm C \\
\theta_2 &\approx 8{,}05\,^\circ\mathrm C
\end{aligned}
$$

| Zone | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Résistance (Ω) | 102,7 | 103,1 | 102,7 | 102,6 | 102,7 | 102,6 |
| Température du sol (°C) | **7,01** | **8,05** | 7,01 | 6,75 | 7,01 | 6,75 |

> [!METHODE]
> Les zones 1, 3 et 5 présentent la même résistance. Elles doivent donner la même température. La zone 2, où la résistance est la plus élevée, doit aussi être la plus chaude au sol.

### Q4.2

> [!INDICATION]
> Distinguer la température de l’air et celle du sol. Laquelle sert à entrer dans le tableau du DT7 ? Laquelle faut-il comparer à la valeur lue ?

> [!INDICATION]
> Relever dans le DT6 le couple de mesures propre à chaque zone. Comparer ensuite, zone par zone, les deux dernières températures du DR4.

#### Solution

On entre dans le DT7 par la ligne de **température de l’air** et la colonne d’**humidité relative**. En zone 1, la ligne 20,2 °C et la colonne 43 % donnent **7,2 °C**. En zone 2, la ligne 21 °C et la colonne 42 % donnent **7,6 °C**. Les points de rosée des zones 3 à 6 figurent déjà sur le DR4.

On évalue ensuite la différence entre le sol et le point de rosée.

$$
\Delta T=T_{\mathrm{sol}}-T_{\mathrm{cond}}
$$

Une différence négative signale de la condensation dans le modèle du sujet.

| Zone | Sol (°C) | Point de rosée (°C) | Écart (°C) | Condensation |
|---|---:|---:|---:|---|
| 1 | 7,01 | 7,2 | −0,19 | **Oui** |
| 2 | 8,05 | 7,6 | +0,45 | **Non** |
| 3 | 7,01 | 7,4 | −0,39 | **Oui** |
| 4 | 6,75 | 7,0 | −0,25 | **Oui** |
| 5 | 7,01 | 7,4 | −0,39 | **Oui** |
| 6 | 6,75 | 7,2 | −0,45 | **Oui** |

> [!PIEGE]
> Le point de rosée le plus élevé se trouve en zone 2. Dans cette zone, le béton est suffisamment chaud pour rester sec. Lire uniquement l’humidité ou le point de rosée conduirait à une mauvaise décision.

### Q4.3

> [!INDICATION]
> Imaginer la conclusion d’un exploitant disposant des seules mesures de la zone où le sol est le plus chaud.

#### Solution

En zone 2, la piste est 0,45 °C au-dessus du point de rosée. En zone 6, elle est 0,45 °C en dessous. Un relevé en zone 2 conclurait à une piste sèche alors que des gouttelettes peuvent se former dans les cinq autres zones.

**Plusieurs zones de mesures sont nécessaires** parce que l’humidité et la température de l’air, donc le point de rosée, varient dans le vélodrome, tout comme la température du béton.

## Partie 5 — Comment éliminer le risque de condensation sur la piste ?

On passe du diagnostic à la commande de la roue. **Rappel de cours.** À température donnée, retirer de la vapeur d’eau à l’air abaisse son point de rosée. La piste peut ainsi rester sèche sans que sa température augmente.

### Q5.1

> [!INDICATION]
> Dans le DT8, suivre séparément l’air destiné aux sportifs et celui qui sert à régénérer le matériau hygroscopique.

> [!INDICATION]
> Sur le DR5, partir des deux sorties « Dôme » et « Vers extérieur » et remonter les conduites. Repérer où la vapeur d’eau est retirée et où elle est restituée.

#### Solution

Après le filtre, la roue retient l’humidité. Le ventilateur 2 envoie alors l’air sec vers le dôme. La rotation place la portion humide de la roue devant le courant d’air réchauffé. Celui-ci emporte l’eau vers le rejet extérieur par le ventilateur 1.

La légende du tracé est **bleu pour l’air humide, vert pour l’air sec**. Les flèches à suivre sont celles des ports d’air.

| Couleur | Trajet à repasser dans le sens de l’air |
|---|---|
| Bleu | Entrée d’air extérieur → filtre → entrée supérieure gauche de la roue |
| Vert | Sortie supérieure droite de la roue → ventilateur 2 → dôme |
| Bleu | Dérivation supérieure de l’entrée d’air extérieur → réchauffeur → entrée inférieure droite de la roue |
| Bleu | Sortie inférieure gauche de la roue → ventilateur 1 → rejet extérieur |

Le courant destiné au dôme traverse la roue de gauche à droite et celui de régénération de droite à gauche.

> [!PIEGE]
> Chauffer l’air de régénération ne lui retire pas sa vapeur d’eau. Sa conduite croise celle de soufflage sans s’y raccorder, comme le montre le petit pont sur le DR5.

### Q5.2

> [!INDICATION]
> Lire la destination des branches « Vrai » et « Faux » du losange. Calculer le second membre du test avant de décider quelle branche suivre.

#### Solution

Le DR6 compare deux minima. Il ajoute la marge à la température minimale de condensation. La condition de **désactivation** est

$$
T_{\mathrm{sol,min}}>T_{\mathrm{cond,min}}+5\,^\circ\mathrm C
$$

La roue fonctionne lorsque la condition est fausse, y compris en cas d’égalité.

| Cas | Minimum du sol (°C) | Minimum de condensation (°C) | Seuil majoré (°C) | Test | Activation |
|---|---:|---:|---:|---|---|
| 1 | 14 | 15 | 20 | Faux | **Oui** |
| 2 | 14 | 8 | 13 | Vrai | **Non** |
| 3 | 10 | 8 | 13 | Faux | **Oui** |

Dans le cas 3, le sol est encore 2 °C au-dessus de la température minimale de condensation. Cette avance est inférieure à la marge fixée, ce qui explique le démarrage de la roue.

> [!METHODE]
> En Q4.2, on diagnostique la présence d’eau dans chaque zone. En Q5.2, les deux minima du DR6 servent à commander une seule machine.

### Q5.3

> [!INDICATION]
> Entre le démarrage de la roue et la modification des conditions au niveau de la piste, quel phénomène prend du temps ?

#### Solution

Le renouvellement de l’air du dôme prend environ 4 h. Pendant que l’air sec entrant se mélange à l’air intérieur, le sol peut refroidir ou le point de rosée monter.

**La marge de 5 °C relève le seuil de déclenchement pour commencer à assécher l’air plus tôt.** Les deux minima du DR6 peuvent provenir de zones différentes. Dans chaque zone, on évalue le risque de condensation en comparant la température de la piste au point de rosée local, comme en Q4.2. Pour calculer la valeur optimale de la marge, il faudrait connaître les vitesses d’évolution des températures et de l’humidité.

## Partie spécifique — Énergie et environnement

Les fiches de cette partie distinguent le régime maximal d’un générateur, les relevés annuels de toute la soufflerie et le fonctionnement en secours.

## Partie A — Comment maintenir gonflé le dôme du vélodrome tous les jours de l’année ?

La chaîne de puissance relie le réseau à l’air soufflé. **Rappel de cours.** Le rendement d’un composant est le quotient de sa puissance utile par sa puissance absorbée. Délimiter le composant sur le schéma pour les identifier.

### QA.1

> [!INDICATION]
> Chercher dans le DTS1 un avantage concernant l’achat des trois appareils et un autre concernant leur fonctionnement quotidien à proximité du public.

#### Solution

Les ventilateurs centrifuges représentent **un investissement modéré** pour équiper les trois générateurs. Ils sont aussi **relativement silencieux**, ce qui limite la gêne pour les usagers et les riverains lors d’un fonctionnement continu.

### QA.2

> [!INDICATION]
> Partir du commutateur du DRS1 et suivre la ligne de puissance. Repérer d’abord les deux organes qui changent la nature de l’énergie.

> [!INDICATION]
> Pour chaque liaison, identifier ce qui transporte la puissance. Est-ce un conducteur, un arbre en rotation ou un courant d’air ?

#### Solution

Du disjoncteur au moteur, le circuit transporte de l’énergie électrique. Le moteur transforme cette énergie en rotation, que la courroie transmet au ventilateur. Celui-ci communique sa puissance utile à l’air.

| Liaison | Nature de l’énergie |
|---|---|
| Disjoncteur-sectionneur → contacteur | **Électrique** |
| Contacteur → variateur de fréquence | **Électrique** |
| Variateur → moteur asynchrone (repère 1) | **Électrique** |
| Moteur → poulies et courroie (repère 2) | **Mécanique** |
| Poulies et courroie → ventilateur centrifuge | **Mécanique** |
| Ventilateur → échangeur de chaleur (repère 3) | **Fluidique** |

Au niveau de l’échangeur, la branche du brûleur apporte de l’énergie thermique. L’air soufflé dans le dôme emporte alors de l’énergie fluidique et thermique.

> [!PIEGE]
> Les traits reliant la carte électronique aux actionneurs servent à la commande. Pour remplir les cadres du DRS1, suivre le trajet de la puissance qui met l’air en mouvement.

### QA.3

> [!INDICATION]
> Le DTS2 donne le débit d’un appareil par heure. Quelle unité de durée doit apparaître dans le débit pour que le produit par des pascals donne des watts ?

#### Solution

**Rappel de cours.** Un pascal multiplié par un mètre cube donne un joule. Le produit d’un gain de pression par un débit en mètres cubes par seconde donne donc des joules par seconde, soit des watts.

Pour le débit maximal d’un appareil, on convertit d’abord la valeur de la fiche.

$$
\begin{aligned}
q_v &= \frac{30\,000}{3\,600}\,\mathrm{m^3\,s^{-1}} \\
q_v &\approx 8{,}33\,\mathrm{m^3\,s^{-1}}
\end{aligned}
$$

En l’absence de pertes de charge, le gain de pression utile est de 300 Pa. On conserve la fraction exacte pour le calcul.

$$
\begin{aligned}
P_v &= q_v\,\Delta P_t \\
P_v &= \frac{30\,000}{3\,600}\times 300\,\mathrm W
\end{aligned}
$$

$$
\boxed{P_v=2\,500\,\mathrm W}
$$

> [!PIEGE]
> Une vitesse en m/s deviendrait un débit après multiplication par une section. Ici, les 30 000 m³/h sont déjà un débit volumique. Il suffit de changer l’unité de temps.

### QA.4

> [!INDICATION]
> Situer les repères 1 et 2 de part et d’autre du moteur. Associer chaque côté aux mots « absorbée » et « utile » du DTS2.

#### Solution

Le DTS2 donne 12,41 kW à l’entrée électrique du moteur et 11 kW utiles sur son arbre. Multiplier par 1 000 pour remplir le DRS1 en watts.

| Repère | Puissance | Valeur |
|---|---|---:|
| 1 | Électrique à l’entrée du moteur | **12 410 W** |
| 2 | Mécanique sur l’arbre du moteur | **11 000 W** |
| 3 | Fluidique communiquée à l’air | 2 500 W |

Le repère 3, déjà renseigné, permet de vérifier QA.3. Le repère 1 est placé après le variateur. Son rendement de 0,95 n’intervient donc pas pour recopier la puissance absorbée par le moteur.

### QA.5

> [!INDICATION]
> Isoler le bloc « Poulies courroie ». Quelle puissance du tableau entre dans ce bloc et quelle fraction de cette puissance est transmise ?

#### Solution

La partie mécanique reçoit 11 000 W à l’arbre du moteur. Les poulies et la courroie en transmettent 93 % au ventilateur.

$$
\begin{aligned}
\eta_{\mathrm{transmission}} &= \frac{P_{\mathrm{transmise}}}{P_2} \\
P_{\mathrm{transmise}} &= \eta_{\mathrm{transmission}}P_2 \\
P_{\mathrm{transmise}} &= 0{,}93\times 11\,000\,\mathrm W
\end{aligned}
$$

$$
\boxed{P_{\mathrm{transmise}}=10\,230\,\mathrm W}
$$

La différence avec la puissance d’entrée représente 770 W de pertes dans la transmission.

### QA.6

> [!INDICATION]
> Sur le DRS1, prendre les deux flux qui touchent directement le ventilateur. Lequel constitue l’effet utile recherché ?

#### Solution

Le ventilateur dispose de 10 230 W sur son arbre. La puissance qu’il transmet au flux d’air vaut 2 500 W. Son rendement propre est donc

$$
\begin{aligned}
\eta_{\mathrm{ventilateur}} &= \frac{P_v}{P_{\mathrm{transmise}}} \\
\eta_{\mathrm{ventilateur}} &= \frac{2\,500}{10\,230} \\
\eta_{\mathrm{ventilateur}} &\approx 0{,}244
\end{aligned}
$$

**Le ventilateur transmet à l’air environ 24,4 % de la puissance mécanique reçue.**

> [!METHODE]
> Le choix du dénominateur définit le système étudié. Avec 11 000 W, on inclurait la transmission. Avec 12 410 W, on inclurait aussi les pertes du moteur.

### QA.7

> [!INDICATION]
> Décomposer la référence 699.B13214 en lisant une colonne du tableau des variantes du DTS3 par caractère. Distinguer les calibres proposés du calibre préréglé.

> [!INDICATION]
> Chercher ensuite la ligne sélectionnée par le dernier chiffre pour déterminer la grandeur électrique transmise au système de commande.

#### Solution

Le préfixe 699 désigne la gamme. Les six caractères suivants précisent la variante.

| Position | Lecture du DTS3 |
|---|---|
| B | Préréglage sur le calibre médian |
| 1 | Mesure de 0 à 100 % de la pleine échelle |
| 3 | Pleines échelles possibles de 100, 300 et 500 Pa |
| 2 | Pression exprimée en pascals |
| 1 | Réponse linéaire sans filtre |
| 4 | Sortie en courant de 4 à 20 mA, montage à trois fils |

**Le calibre médian couvre 0 à 300 Pa** de surpression par rapport à l’extérieur. La consigne de 300 Pa coïncide avec la fin d’échelle du calibre préréglé. Pour mesurer au-delà de 300 Pa et jusqu’à 500 Pa, il faut sélectionner le calibre supérieur. Le signal est **un courant analogique linéaire de 4 à 20 mA**.

> [!PIEGE]
> La ligne « 100/300/500 » énumère trois fins d’échelle sélectionnables. La valeur 100 Pa est le maximum du plus petit calibre. L’origine de la mesure se lit dans la ligne des plages de sortie.

### QA.8

> [!INDICATION]
> Dans le DTS4, repérer la période couverte par le relevé et l’unité du total. Quelle durée d’utilisation permet de retrouver une puissance moyenne ?

#### Solution

**Rappel de cours.** L’énergie consommée sur une durée donnée est le produit de cette durée par la puissance moyenne. Un total en kWh divisé par un nombre d’heures donne des kW.

Le relevé de la soufflerie s’étend du 1er juin 2021 au 31 mai 2022. Sur ces 365 jours, le fonctionnement est continu.

$$
\begin{aligned}
t_{\mathrm{an}} &= 365\times 24\,\mathrm h \\
t_{\mathrm{an}} &= 8\,760\,\mathrm h \\
P_{\mathrm{moy}} &= \frac{E_{\mathrm{an}}}{t_{\mathrm{an}}} \\
P_{\mathrm{moy}} &= \frac{51\,542}{8\,760}\,\mathrm{kW}
\end{aligned}
$$

$$
\boxed{P_{\mathrm{moy}}\approx 5{,}88\,\mathrm{kW}}
$$

Cette moyenne concerne toute la soufflerie, tandis que QA.4 porte sur un moteur à pleine puissance.

### QA.9

> [!INDICATION]
> Le prix est donné par kilowattheure. Calculer l’énergie d’une journée moyenne à partir du relevé annuel, en conservant les décimales.

#### Solution

On note $c$ le tarif de 0,173 €/kWh. La consommation journalière est proche de 141,21 kWh. En utilisant le rapport non arrondi, le coût est

$$
\begin{aligned}
E_{\mathrm{jour}} &= \frac{E_{\mathrm{an}}}{365} \\
C_{\mathrm{jour}} &= c\,E_{\mathrm{jour}} \\
C_{\mathrm{jour}} &= 0{,}173\times\frac{51\,542}{365}\,\mathrm{EUR}
\end{aligned}
$$

**Le maintien sous pression coûte en moyenne 24,43 € par jour**, soit environ 24 € à l’euro près.

> [!METHODE]
> Multiplier la puissance de QA.8 par 24 h donne aussi l’énergie journalière. L’arrondi à 5,88 kW explique un écart de quelques centimes.

### QA.10

> [!INDICATION]
> Dans le DTS5, sélectionner les caractéristiques de l’alternateur. L’unité de la valeur nominale permet de savoir de quelle puissance il s’agit.

#### Solution

La plaque de l’alternateur annonce une puissance apparente $S_n$ de 100 kVA. En régime sinusoïdal, le facteur de puissance est le rapport de la puissance active à la puissance apparente.

$$
\begin{aligned}
\cos\varphi &= \frac{P_n}{S_n} \\
P_n &= S_n\cos\varphi \\
P_n &= 100\times 0{,}85\,\mathrm{kW}
\end{aligned}
$$

$$
\boxed{P_n=85\,\mathrm{kW}}
$$

La valeur de 100 kVA concerne déjà les trois phases de l’alternateur.

### QA.11

> [!INDICATION]
> Identifier la situation imposée à cette question. Comparer la puissance appelée dans cette situation à une puissance de même nature exprimée dans la même unité.

#### Solution

Portes fermées, le renouvellement d’air de 24 000 m³/h appelle 5 100 W, soit 5,10 kW. La puissance active nominale de l’alternateur est de 85 kW.

$$
\begin{aligned}
\tau &= \frac{P_{\text{demandée}}}{P_n} \\
\tau &= \frac{5{,}10}{85} \\
\tau &= 0{,}06
\end{aligned}
$$

**L’alternateur fonctionne à 6 % de sa charge nominale.** Ce taux est l’abscisse à utiliser sur la courbe du DTS5.

> [!PIEGE]
> La puissance de 5,88 kW de QA.8 est une moyenne sur toutes les conditions d’exploitation. Le calcul d’autonomie se fait dans le cas particulier où les portes restent fermées.

### QA.12

> [!INDICATION]
> Les trois valeurs de consommation du tableau du DTS5 correspondent à des charges assez élevées. Où peut-on lire la consommation pour le taux trouvé en QA.11 ?

> [!INDICATION]
> Une fois la consommation horaire connue, former un quotient dont l’unité est l’heure. Comparer à l’exigence exprimée dans la même unité.

#### Solution

Depuis l’abscisse 6 % du graphique, on monte jusqu’à la courbe, puis on lit sur l’axe vertical une consommation $q_c$ proche de 7,5 L/h. Avec 1 100 L disponibles et une charge stable, le temps de fonctionnement vaut

$$
\begin{aligned}
t &= \frac{V_{\text{réservoir}}}{q_c} \\
t &\approx \frac{1\,100}{7{,}5}\,\mathrm h \\
t &\approx 146{,}7\,\mathrm h
\end{aligned}
$$

Les cinq jours du cahier des charges représentent 120 h. **L’autonomie estimée à environ 6,1 jours convient, portes fermées.**

> [!METHODE]
> Pour contrôler le résultat, calculer la quantité consommée en cinq jours. À 7,5 L/h pendant 120 h, il faut 900 L. Il resterait environ 200 L dans le réservoir. Une ouverture des portes pourrait modifier la charge et la consommation horaire.

## Partie B — Comment permettre aux personnes à mobilité réduite d’accéder aux tribunes ?

**Rappel de cours.** Dans un vérin à simple effet, l’huile exerce l’effort dans un sens et une action extérieure assure le retour. Le clapet impose le sens d’écoulement, le distributeur ouvre ou ferme un passage et l’étranglement limite le débit.

### QB.1

> [!INDICATION]
> Comparer la desserte du vélodrome aux domaines d’emploi du DTS6. Tenir compte de la hauteur et du confort des passagers.

#### Solution

L’élévateur relie le parking au premier rang des tribunes, où huit places sont aménagées pour les personnes à mobilité réduite. Les deux niveaux ne sont séparés que de 3 m, bien en dessous de la limite de 15 m indiquée par le DTS6.

**Une solution hydraulique convient à cette faible hauteur et à un espace restreint.** Les déplacements sont silencieux et progressifs. Une vitesse de 0,15 m/s est compatible avec ce court trajet.

### QB.2

> [!INDICATION]
> Convertir la course totale du DTS7 dans l’unité du dénivelé. Quel signe doit avoir la différence entre course disponible et déplacement demandé ?

#### Solution

La course de 3 240 mm représente le déplacement total de la tige du vérin télescopique. On la convertit en mètres avant la comparaison.

$$
\begin{aligned}
L_{\mathrm{course}} &= \frac{3\,240}{1\,000}\,\mathrm m \\
L_{\mathrm{course}} &= 3{,}24\,\mathrm m \\
\Delta L &= L_{\mathrm{course}}-H \\
\Delta L &= (3{,}24-3{,}00)\,\mathrm m \\
\Delta L &= 0{,}24\,\mathrm m
\end{aligned}
$$

**La course disponible dépasse le dénivelé de 24 cm.** Le vérin peut donc assurer l’élévation prévue.

> [!PIEGE]
> La fiche signale deux éléments télescopiques. La course de 3 240 mm est celle du vérin complet. Il serait incorrect de la doubler.

### QB.3

> [!INDICATION]
> Repérer le moteur portant la lettre M sur le DRS2. À quel composant son arbre fournit-il la puissance mécanique nécessaire pour déplacer l’huile ?

#### Solution

Le moteur entraîne **la pompe hydraulique de 12 L/min**. Elle refoule l’huile dans le circuit. La pression s’établit lorsque la charge s’oppose au déplacement.

Sur le DRS2, entourer en rouge **le cercle sous le moteur qui contient un triangle plein pointant vers la droite**.

### QB.4

> [!INDICATION]
> Chercher une branche qui peut dévier le débit de la pompe vers le réservoir si la pression devient trop élevée. Repérer la valeur inscrite près du ressort.

#### Solution

Sur le DRS2, le limiteur de pression relie le refoulement de la pompe au retour au réservoir. Son tarage fixe la pression maximale du circuit dans le modèle du sujet.

$$
\boxed{p_{\max}=50\,\mathrm{bar}}
$$

Cela équivaut à 5 MPa. Le manomètre affiche la pression et le capteur la détecte.

### QB.5

> [!INDICATION]
> Pour la sortie de tige, le volume d’huile dans la chambre doit augmenter. Partir du réservoir et suivre les clapets qui s’ouvrent dans ce sens.

> [!INDICATION]
> Dans le rectangle du limiteur de débit, observer les deux branches en parallèle. Laquelle laisse passer l’huile librement pendant la montée ?

#### Solution

Sur le DRS2, le distributeur 2/2 normalement fermé isole le retour au réservoir. Le trajet à marquer en bleu se lit ainsi.

| Portion du trajet | Sens du débit à la montée |
|---|---|
| Aspiration et refoulement | Réservoir → pompe → entrée du bloc simple effet |
| Traversée du bloc | De bas en haut à travers le clapet anti-retour |
| Conduite supérieure | Vers la droite, par le clapet de la branche supérieure du limiteur de débit |
| Alimentation du vérin | Clapet parachute → chambre inférieure du vérin |

**La chambre se remplit, la tige sort et la cabine s’élève.** En montée normale, le limiteur de pression ne décharge pas l’huile vers le réservoir.

### QB.6

> [!INDICATION]
> Sur le DRS3, partir de la chambre qui se vide. Au premier embranchement, vérifier si le clapet permet de reprendre le même chemin qu’à la montée.

> [!INDICATION]
> Dans le bloc simple effet, suivre la case du distributeur dont la flèche est alignée sur la conduite de retour.

#### Solution

Le poids de la cabine repousse la tige dans le vérin. Le clapet en parallèle de l’étranglement se ferme pour un débit allant de droite à gauche. Le clapet placé au-dessus de la pompe empêche aussi tout retour par cette dernière.

| Portion du trajet | Sens du débit à la descente |
|---|---|
| Sortie du vérin | Chambre inférieure → clapet parachute |
| Conduite supérieure | Vers la gauche, par l’étranglement réglable du limiteur de débit |
| Traversée du bloc | Descendre jusqu’à la dérivation, puis aller à droite vers le distributeur 2/2 ouvert |
| Retour | Traverser le distributeur de haut en bas jusqu’au réservoir |

**Le tracé bleu aboutit au réservoir par le distributeur.** La pompe reste à l’arrêt.

> [!METHODE]
> Les deux dessins se ressemblent. Pour les distinguer, comparer la case active du distributeur et le sens de passage dans le limiteur de débit. Inverser toutes les flèches de montée ferait repasser l’huile par deux clapets fermés.

### QB.7

> [!INDICATION]
> À section de piston donnée, comment la vitesse de la tige dépend-elle du volume d’huile qui quitte le vérin chaque seconde ?

#### Solution

Pour un élément de vérin de section utile $S$, la valeur de la vitesse de déplacement se déduit du débit de retour $Q$.

$$
v=\frac{Q}{S}
$$

**Entourer en rouge le limiteur de débit unidirectionnel**, à gauche du clapet parachute sur le DRS3. Son étranglement réglable ralentit le retour de l’huile et contrôle ainsi la vitesse de descente. Le clapet parachute intervient en cas d’augmentation brutale du débit.

### QB.8

> [!INDICATION]
> Chercher d’une part ce qui fournit l’énergie de descente, d’autre part la commande qui reste disponible lorsque la bobine du distributeur n’est plus alimentée.

#### Solution

L’énergie potentielle de la cabine permet de faire rentrer la tige du vérin. La **commande manuelle de secours** du distributeur 2/2 permet le retour de l’huile même hors tension.

**La cabine peut rejoindre le parking par gravité**, avec un débit de retour limité. Le moteur de la pompe n’a pas à fournir d’énergie pour cette descente.

## Partie C — Comment diminuer la consommation électrique de l’éclairage ?

**Rappel de cours.** Le watt mesure la puissance absorbée, le lumen le flux lumineux émis, le lux l’éclairement reçu. Un lux correspond à un lumen reçu par mètre carré. L’éclairement dépend de l’implantation des appareils et des réflexions.

### QC.1

> [!INDICATION]
> Chercher dans les deux fiches la ligne qui désigne les modules émettant la lumière.

#### Solution

Les DTS9 et DTS10 mentionnent tous deux le flux lumineux des modules LED. **Les deux familles de luminaires utilisent des diodes électroluminescentes.** Les termes « direct » et « indirect » décrivent le trajet de la lumière vers la piste.

### QC.2

> [!INDICATION]
> L’unité lm/W indique le quotient à calculer. Sélectionner la fiche correspondant au trajet indirect avant d’utiliser les intervalles du DTS11.

#### Solution

Pour chaque watt consommé, on cherche combien de lumens le luminaire délivre. Le DTS10 indique un flux de 57 600 lm pour une puissance électrique de 402 W.

$$
\begin{aligned}
e &= \frac{\Phi}{P} \\
e &= \frac{57\,600}{402}\,\mathrm{lm\,W^{-1}} \\
e &\approx 143{,}3\,\mathrm{lm\,W^{-1}}
\end{aligned}
$$

L’intervalle allant de 135 à 160 lm/W correspond à la **classe D** du DTS11, associée à l’ancienne classe A++. **L’efficacité lumineuse de 143,3 lm/W est élevée**, même si elle reste sous les 160 lm/W de la classe C.

> [!PIEGE]
> L’efficacité lumineuse est exprimée en lm/W. Elle peut dépasser 100. Un rendement énergétique, lui, compare deux puissances dans la même unité et s’exprime souvent en pourcentage.

### QC.3

> [!INDICATION]
> Dans le DTS12, compter les appareils allumés par type et par scénario. Plusieurs appareils peuvent être portés par le même pilier.

> [!INDICATION]
> Préparer deux colonnes de calcul avec les caractéristiques unitaires du DTS9 et du DTS10. Former un total par colonne pour chaque mode.

#### Solution

Un appareil indirect consomme 402 W et émet 57 600 lm. Un appareil direct consomme 197 W et émet 21 900 lm. Pour $n_i$ appareils indirects et $n_d$ appareils directs, on additionne séparément les grandeurs de même unité.

$$
\begin{aligned}
P_{\mathrm{tot}} &= n_i P_i+n_d P_d \\
\Phi_{\mathrm{tot}} &= n_i\Phi_i+n_d\Phi_d
\end{aligned}
$$

| Mode | Famille | Calcul de puissance (W) | Calcul du flux (lm) |
|---|---|---:|---:|
| 300 lx | Indirect | $68\times 402$ | $68\times 57\,600$ |
| 300 lx | Direct | 0 | 0 |
| **300 lx** | **Total** | **27 336** | **3 916 800** |
| 1 000 lx | Indirect | $144\times 402$ | $144\times 57\,600$ |
| 1 000 lx | Direct | $56\times 197$ | $56\times 21\,900$ |
| **1 000 lx** | **Total** | **68 920** | **9 520 800** |

À 1 000 lx, les deux familles contribuent à l’éclairage.

$$
\begin{aligned}
P_{1000} &= (57\,888+11\,032)\,\mathrm W \\
P_{1000} &= 68\,920\,\mathrm W \\
\Phi_{1000} &= (8\,294\,400+1\,226\,400)\,\mathrm{lm} \\
\Phi_{1000} &= 9\,520\,800\,\mathrm{lm}
\end{aligned}
$$

> [!METHODE]
> Les consignes en lux ne suffisent pas pour déduire le rapport des puissances. Le nombre d’appareils et la répartition entre éclairage direct et indirect changent d’un mode à l’autre.

### QC.4

> [!INDICATION]
> Identifier le mode utilisé avant le changement. C’est sa puissance qui doit servir de référence pour exprimer la part économisée.

#### Solution

On part des 68 920 W du mode 1 000 lx. La puissance économisée en passant à 300 lx est la différence entre la puissance initiale et celle qui reste consommée.

$$
\begin{aligned}
\Delta P &= P_{1000}-P_{300} \\
\Delta P &= (68\,920-27\,336)\,\mathrm W \\
\Delta P &= 41\,584\,\mathrm W
\end{aligned}
$$

On rapporte le gain à la puissance initiale.

$$
\begin{aligned}
r &= \frac{\Delta P}{P_{1000}} \\
r &= \frac{41\,584}{68\,920} \\
r &\approx 60{,}3\,\%
\end{aligned}
$$

**L’économie de puissance est de 60,3 %.** La variation signée de la puissance est de −60,3 %.

### QC.5

> [!INDICATION]
> Le classement impose deux critères. Pour chacun, rapprocher une valeur simulée du DTS13 et le seuil fixé au début de la partie C.

> [!INDICATION]
> Examiner le dénominateur des rapports d’uniformité et de diversité. Lequel est demandé pour la catégorie 2 ?

#### Solution

Le DTS13 simule un éclairement moyen de **994 lx**. Il manque 6 lx pour atteindre les 1 000 lx exigés. Les valeurs locales vont de 705 à 1 330 lx, soit une amplitude de 625 lx.

Le coefficient d’uniformité se calcule en rapportant l’éclairement le plus faible à la moyenne.

$$
\begin{aligned}
U_0 &= \frac{E_{\min}}{E_{\mathrm{moy}}} \\
U_0 &= \frac{705}{994} \\
U_0 &\approx 0{,}71
\end{aligned}
$$

Ce coefficient dépasse le seuil de 0,70. **L’uniformité convient, mais la moyenne est trop faible pour valider la catégorie 2** à partir de cette simulation.

> [!PIEGE]
> Le quotient du minimum par le maximum donne ici 0,53. C’est la diversité indiquée dans la dernière ligne du DTS13. Par ailleurs, arrondir 994 lx à 1 000 lx avant la comparaison effacerait le défaut que l’on cherche à détecter.

### QC.6

> [!INDICATION]
> Choisir la borne qui garantit l’apport minimal dans la plage correspondant à la météo indiquée. Traduire ensuite le pourcentage de transmission en fraction.

#### Solution

Par temps ensoleillé, l’éclairement extérieur donné varie de 35 000 à 130 000 lx. On retient la borne basse. D’après l’énoncé, 3 lx sont transmis pour 100 lx reçus par la membrane.

$$
\begin{aligned}
t &= \frac{3}{100} \\
E_{\mathrm{int,min}} &= t\,E_{\mathrm{ext,min}} \\
E_{\mathrm{int,min}} &= 0{,}03\times 35\,000\,\mathrm{lx} \\
E_{\mathrm{int,min}} &= 1\,050\,\mathrm{lx}
\end{aligned}
$$

**La lumière naturelle apporte au moins 1 050 lx dans le modèle fourni.** Ce résultat dépasse les deux niveaux de 300 et 1 000 lx. La répartition de cette lumière sur la piste reste à vérifier.

### QC.7

> [!INDICATION]
> Quelle part des heures d’éclairage pourrait être supprimée si toutes les heures de soleil coïncidaient avec l’utilisation du vélodrome ?

> [!INDICATION]
> Partir des deux totaux annuels propres à l’éclairage. Appliquer la même fraction à chacun et attendre la fin pour arrondir.

#### Solution

On suppose que les 1 958 h de soleil sont comprises dans les 3 000 h d’utilisation. L’estimation retient la même puissance moyenne sur ces deux périodes et une facture proportionnelle à l’énergie.

$$
\begin{aligned}
f &= \frac{t_{\mathrm{soleil}}}{t_{\mathrm{utilisation}}} \\
f &= \frac{1\,958}{3\,000} \\
f &\approx 65{,}27\,\%
\end{aligned}
$$

La consommation de référence est celle de l’éclairage, soit 89 542 kWh. Sa facture annuelle est de 14 865 €.

$$
\begin{aligned}
\Delta E &= fE_{\mathrm{an}} \\
\Delta E &= \frac{1\,958}{3\,000}\times 89\,542\,\mathrm{kWh} \\
\Delta E &\approx 58\,441\,\mathrm{kWh}
\end{aligned}
$$

$$
\begin{aligned}
\Delta C &= fC_{\mathrm{an}} \\
\Delta C &= \frac{1\,958}{3\,000}\times 14\,865\,\mathrm{EUR} \\
\Delta C &\approx 9\,702\,\mathrm{EUR}
\end{aligned}
$$

**L’économie annuelle estimée est de 58 441 kWh et 9 702 €.** Un calcul avec la fraction arrondie à 65 % dès le départ donne environ 58 202 kWh et 9 662 €.

> [!PIEGE]
> En QC.4, on change de puissance pendant une même durée. Ici, on éteint pendant une partie de l’année. Les deux pourcentages correspondent à deux scénarios distincts. Une heure de soleil hors des horaires d’ouverture ne permet aucune économie supplémentaire.

### QC.8

> [!INDICATION]
> Comparer les besoins à l’entraînement et en compétition. Quelle grandeur faudrait-il mesurer sur place pour tenir compte de la lumière naturelle ?

#### Solution

Les LED indirectes produisent 143,3 lm/W mais la réflexion sur la toile entraîne des pertes. La forme du dôme limite les implantations. À pleine puissance, la moyenne simulée atteint seulement 994 lx. Par beau temps, l’apport naturel estimé à 1 050 lx peut suffire à lui seul.

**Des capteurs peuvent mesurer l’éclairement en plusieurs points de la piste.** La commande sélectionnerait parmi les modes 0, 300, 700 et 1 000 lx le plus économique qui, avec la lumière du jour, satisfait la consigne.

Pour l’entraînement sans spectateurs, le minimum recommandé est de 300 lx. En compétition, il faut vérifier à la fois que l’éclairement total atteint une moyenne d’au moins 1 000 lx et que son uniformité atteint au moins 0,70, quel que soit l’apport naturel. Sans soleil, il faut aussi revoir l’orientation ou l’implantation des appareils, puis vérifier le résultat par simulation et par mesure.

## Bilan

- **Choisir une solution.** Distinguer les avantages que l’on peut pondérer, comme le prix de la piste, des seuils à respecter simultanément, comme les deux critères d’éclairage.
- **Définir la surface utile.** La masse dépend de la quantité de toile, la poussée verticale de sa projection horizontale et le débit perdu de l’aire des ouvertures.
- **Lire un schéma.** Pour la roue ou le vérin, suivre les flèches de chaque courant. Pour le ventilateur, repérer précisément où la puissance entre et où elle sort avant de calculer le rendement.
- **Passer d’une puissance à une dépense.** Une consommation annuelle associe une puissance et une durée. Pour chiffrer une économie, préciser la référence et les heures où la modification est réellement possible.

Avant de rendre la copie, vérifier les conditions de chaque conclusion. Les cinq jours de secours supposent des portes fermées et les économies solaires dépendent des heures de pratique en journée.
