# Bac technologique STI2D ITEC — Polynésie 2024 — Complexe international multisports et escalade (CIME) · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7607a405a6b8a6504c0a7c49b925f860835dcd16#diff-ddd66acaed26467d1cf15adf7ce62cf96fb8bbc870f702d058c68a8e5b420200) |

## Présentation du sujet

Le Complexe international multisports et escalade (CIME) de Troyes accueille des compétitions d’escalade et des rencontres handisport. L’épreuve de 4 h comporte **deux parties indépendantes et obligatoires**. Les 27 questions communes portent sur le transport d’une délégation, la structure du bâtiment, le renouvellement d’air, le plancher lumineux et le réseau. Les 16 questions d’ITEC portent sur un mousqueton et sur la motorisation d’une caméra.

## Partie commune (12 points)

La durée indicative est de 2 h 30. Les documents réponses DR1 à DR6 sont complétés au fil des cinq études.

## Partie 1 — Comment le complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

### Q1.1
#### Solution

| Pilier | Contribution du CIME |
|---|---|
| Environnemental | Les circuits courts d’approvisionnement réduisent les distances de transport des matériaux et les émissions de CO₂ associées. |
| Sociétal | L’aire adaptée au handisport et les places accessibles en tribune facilitent la participation des sportifs et des spectateurs en situation de handicap. |
| Économique | Les stages et les compétitions apportent une clientèle aux hôtels et restaurants de l’Aube. |

### Q1.2
#### Solution

Pour une consommation $c$ aux 100 km, un véhicule consomme $c\,d/100$ sur la distance $d$ en kilomètres. Pour l’aller de 186 km, on obtient

$$
\begin{aligned}
V_{\mathrm{car}} &= 30{,}5\times\frac{186}{100} \\
&= 56{,}73\ \mathrm{L} \\
E_{\mathrm{van}} &= 20{,}8\times\frac{186}{100} \\
&= 38{,}688\ \mathrm{kWh}.
\end{aligned}
$$

Il faut **56,73 L de gazole par car** ou **38,69 kWh d’électricité par van** au centième près.

### Q1.3
#### Solution

Pour transporter 91 personnes, on arrondit le quotient de l’effectif par la capacité à l’entier supérieur.

$$
\begin{aligned}
n_{\mathrm{cars}} &= \left\lceil\frac{91}{61}\right\rceil \\
&= 2 \\
n_{\mathrm{vans}} &= \left\lceil\frac{91}{7}\right\rceil \\
&= 13.
\end{aligned}
$$

Pour une consommation unitaire $u$ sur le trajet et un tarif $p$, le coût vaut $C=n\,u\,p$. Le litre de gazole coûte 1,90 € et le kilowattheure électrique 0,2062 €.

$$
\begin{aligned}
C_{\mathrm{cars}} &= 2\times56{,}73\times1{,}90 \\
&\approx 215{,}57\ \text{euros} \\
C_{\mathrm{vans}} &= 13\times38{,}688\times0{,}2062 \\
&\approx 103{,}71\ \text{euros}.
\end{aligned}
$$

Le coût de l’énergie est donc de **215,57 € pour 2 cars** ou **103,71 € pour 13 vans**, sans arrondi intermédiaire. Les deux cars consomment au total 113,46 L et les treize vans 502,944 kWh.

### Q1.4
#### Solution

Avec un pouvoir énergétique $e$ de 9,82 kWh par litre et un rendement de raffinage $\eta$ de 94 %, la consommation primaire kilométrique d’un car vaut

$$
\begin{aligned}
q_{\mathrm{car}} &= \frac{c_{\mathrm{car}}\,e}{100\,\eta} \\
&= \frac{30{,}5\times9{,}82}{100\times0{,}94} \\
&\approx 3{,}186\ \mathrm{kWh_{ep}\,km^{-1}}.
\end{aligned}
$$

Le car demande donc **environ 3,2 kWh d’énergie primaire par kilomètre**. Le van consomme 0,71 kWh d’énergie primaire par kilomètre. À pleine occupation, on divise chaque consommation par le nombre de places.

$$
\begin{aligned}
q_{\mathrm{car,pass}} &= \frac{q_{\mathrm{car}}}{61} \\
&\approx 0{,}0522\ \mathrm{kWh_{ep}\,km^{-1}\,passager^{-1}} \\
q_{\mathrm{van,pass}} &= \frac{0{,}71}{7} \\
&\approx 0{,}1014\ \mathrm{kWh_{ep}\,km^{-1}\,passager^{-1}}.
\end{aligned}
$$

**À plein, le car consomme par passager et par kilomètre environ la moitié de l’énergie primaire du van.**

### Q1.5
#### Solution

Pour la délégation, l’énergie primaire totale est $E_{\mathrm{p}}=n\,d\,q$, avec $q$ par véhicule. Les deux cars parcourent chacun les 186 km, même si 31 places restent libres.

$$
\begin{aligned}
E_{\mathrm{p,cars}} &= 2\times186\times\frac{30{,}5\times9{,}82}{100\times0{,}94} \\
&\approx 1\,185{,}3\ \mathrm{kWh_{ep}} \\
E_{\mathrm{p,vans}} &= 13\times186\times0{,}71 \\
&= 1\,716{,}78\ \mathrm{kWh_{ep}}.
\end{aligned}
$$

On trouve donc **environ 1 185 kWh d’énergie primaire en car et 1 717 kWh en van**. En multipliant les valeurs arrondies de 0,052 et 0,101 par les 186 km et par les nombres de places offerts (122 et 91), on retrouve les estimations de 1 180 et 1 710 kWh d’énergie primaire.

### Q1.6
#### Solution

Les émissions directes de l’aller valent $M=n\,d\,f$, où $f$ est le facteur d’émission kilométrique d’un véhicule. Pour les deux cars, la conversion des grammes en kilogrammes donne

$$
\begin{aligned}
M_{\mathrm{cars}} &= \frac{2\times186\times1\,409}{1\,000} \\
&= 524{,}148\ \mathrm{kg}\ \text{éq.}\ \mathrm{CO_2}.
\end{aligned}
$$

| Critère pour l’aller | 2 cars | 13 vans électriques |
|---|---:|---:|
| Coût de l’énergie | 215,57 € | 103,71 € |
| Énergie primaire de la délégation | 1 185 kWh | 1 717 kWh |
| Émissions directes par véhicule et par km | 1 409 g éq. CO₂ | 0 g éq. CO₂ |
| Émissions directes de la délégation | 524 kg éq. CO₂ | 0 kg éq. CO₂ |

**Les vans électriques sont préférables pour le coût et les émissions directes en circulation. Les cars consomment moins d’énergie primaire.** Le choix environnemental dépend donc du critère privilégié. Une comparaison sur le cycle de vie intégrerait la fabrication des véhicules et des batteries ainsi que la production de l’électricité. Adapter la capacité des véhicules au groupe et éviter les retours à vide réduiraient les consommations.

## Partie 2 — Dans une démarche d’éco-conception, comment optimiser le choix des matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

### Q2.1
#### Solution

Le DT2 donne une longueur maximale de 7 m pour un poteau en pin massif. Le collage de planches en longueur et en épaisseur permet d’atteindre 45 m en pin lamellé-collé. **Seul le lamellé-collé permet de réaliser le poteau de 12 m parmi les deux solutions en pin.**

### Q2.2
#### Solution

Pour une section constante $S$ exprimée en mm² et une longueur $L$ de 12 m, le volume en m³ et la masse en kg sont donnés par

$$
\begin{aligned}
V &= S\times10^{-6}\times L \\
m &= \rho V.
\end{aligned}
$$

**DR1 — Volumes et masses des poteaux**

| Matériau | Section (mm²) | Masse volumique (kg/m³) | Volume (m³) | Masse (kg) |
|---|---:|---:|---:|---:|
| Bois lamellé-collé | 120 000 | 430 | 1,44 | **619,2** |
| Acier de construction HEA | 8 000 | 7 850 | 0,096 | **753,6** |
| Béton armé à ultra-haute performance | 160 000 | 2 500 | 1,92 | **4 800** |

### Q2.3
#### Solution

Le pied du poteau supporte les 19 600 N de la charge $F$ en tête (figure 3) et le poids propre du poteau. On prend $g\simeq10\ \mathrm{N/kg}$. En valeur absolue, la contrainte maximale en compression vaut

$$
\begin{aligned}
N_{\mathrm{pied}} &= F+mg \\
\sigma &= \frac{N_{\mathrm{pied}}}{S}.
\end{aligned}
$$

**DR1 — Contraintes de compression**

Pour les efforts en N et les sections en mm², on utilise $1\ \mathrm{N/mm^2}=1\ \mathrm{MPa}$.

| Matériau | Poids (N) | Effort au pied (N) | Contrainte (MPa) |
|---|---:|---:|---:|
| Bois | 6 192 | 25 792 | **0,21** |
| Acier | 7 536 | 27 136 | **3,39** |
| Béton armé | 48 000 | 67 600 | **0,42** |

### Q2.4
#### Solution

Pour un coefficient de sécurité de 2, la contrainte doit rester au plus égale à la moitié de la limite élastique.

$$
\boxed{\sigma\leqslant\frac{\sigma_e}{2}}
$$

| Matériau | Contrainte (MPa) | Limite élastique (MPa) | Contrainte admissible (MPa) | Vérification |
|---|---:|---:|---:|---|
| Bois | 0,21 | 32 | 16 | Conforme |
| Acier | 3,39 | 295 | 147,5 | Conforme |
| Béton armé | 0,42 | 60 | 30 | Conforme |

**Les trois poteaux vérifient le critère de compression simple.** La masse influe aussi sur les charges transmises aux fondations. Le bilan carbone permet de départager les solutions sur le plan environnemental.

### Q2.5
#### Solution

On attribue 3 points au meilleur résultat de chaque colonne, 2 au suivant et 1 au dernier. La marge mécanique $\sigma_e/\sigma$, calculée avant arrondi, vaut environ 149 pour le bois, 87 pour l’acier et 142 pour le béton. Les bilans par tonne du DR1 sont respectivement de −47,2, +2 211 et +159 kg éq. CO₂. En multipliant chaque valeur par la masse en tonnes du poteau correspondant, on obtient −29,2 kg éq. CO₂ pour le bois, +1 666,2 pour l’acier et +763,2 pour le béton. L’ordre reste le même.

**DR2 — Classement des trois solutions**

| Matériau | Masse | Performances mécaniques | Bilan carbone | Total |
|---|---:|---:|---:|---:|
| Bois lamellé-collé | 3 | 3 | 3 | **9** |
| Acier de construction | 2 | 1 | 1 | **4** |
| Béton armé | 1 | 2 | 2 | **5** |

### Q2.6
#### Solution

**Le choix du bois lamellé-collé est justifié avec 9 points sur 9**, devant le béton armé (5) et l’acier (4). Le poteau en bois est le plus léger, garde la plus grande marge en compression simple et présente le bilan carbone le plus favorable du DR1. Cette vérification porte sur le modèle du sujet, qui exclut le flambement et la flexion.

## Partie 3 — Comment assurer efficacement le renouvellement d’air du bâtiment « CIME » ?

### Q3.1
#### Solution

D’après le DT3, il faut 25 m³/h par sportif, remplaçants compris, et 18 m³/h par spectateur. Pour $n_j$ sportifs et $n_s$ spectateurs, le débit d’air neuf en m³/h vaut

$$
Q=25n_j+18n_s.
$$

**DR3 — Débits d’air neuf**

| Sport | Sportifs | Débit sportifs (m³/h) | Spectateurs | Débit public (m³/h) | Total (m³/h) |
|---|---:|---:|---:|---:|---:|
| Tennis en double | 4 | 100 | 500 | 9 000 | 9 100 |
| Basket | 17 | 425 | 500 | 9 000 | 9 425 |
| Handball | 14 | 350 | 500 | 9 000 | 9 350 |
| Escalade | 4 | 100 | 3 000 | 54 000 | 54 100 |

Les effectifs comprennent les 5 joueurs et 12 remplaçants du basket, ainsi que les 7 joueurs et 7 remplaçants du handball indiqués dans le DT3. Le tennis en simple nécessite 9 050 m³/h. L’escalade internationale impose le débit maximal, soit **54 100 m³/h**.

### Q3.2
#### Solution

Le débit de dimensionnement est porté à 60 000 m³/h pour tenir compte des pertes de charge. Le SIE20 offre le plus fort débit du DT4, soit 20 000 m³/h. Le nombre minimal de caissons en parallèle vaut

$$
\begin{aligned}
n_{\min} &= \left\lceil\frac{Q_{\text{demandé}}}{Q_{\mathrm{SIE20}}}\right\rceil \\
&= \left\lceil\frac{60\,000}{20\,000}\right\rceil \\
&= 3.
\end{aligned}
$$

Il faut **trois caissons SIE20** de dimensions extérieures 2 556 × 940 × 605 mm.

### Q3.3
#### Solution

Dans chaque caisson, le débit $q_v$ traverse la section intérieure de largeur $l$ et de hauteur $h$.

$$
\begin{aligned}
v &= \frac{q_v}{lh} \\
&= \frac{20\,000/3\,600}{2{,}550\times0{,}935} \\
&\approx 2{,}33\ \mathrm{m\,s^{-1}}.
\end{aligned}
$$

**La vitesse est inférieure à la limite de 4 m/s fixée pour une salle de sport** par le DT5. Aucune gêne sonore liée à une vitesse excessive de l’air n’est donc attendue.

### Q3.4
#### Solution

La magnésie comporte des particules de moins de 10 µm. Pour la section de 2 550 × 935 mm et un débit de 20 000 m³/h, le DT6 propose trois filtres de largeur adaptée.

| Filtre | Classe | Débit nominal (m³/h) | Perte de charge initiale (Pa) | Décision |
|---|---|---:|---:|---|
| A5 | PM10 | 22 500 | 50 | Seuil trop élevé pour les particules visées |
| A7 | PM2,5 | 22 500 | 85 | Retenu |
| UF7 | PM1 | 22 500 | 120 | Dépasse la limite de 100 Pa |

On choisit **le filtre A7 PM2,5**, de profondeur 600 mm. Il permet de retenir des particules plus fines que le filtre A5 tout en respectant le débit et la perte de charge imposés.

### Q3.5
#### Solution

**La centrale de traitement d’air (CTA) comporte trois caissons SIE20 en parallèle, chacun équipé d’un filtre A7.** Leurs débits cumulés atteignent 60 000 m³/h pour un besoin maximal de 54 100 m³/h. La vitesse de 2,33 m/s et la perte de charge initiale de 85 Pa par branche respectent les limites retenues.

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

### Q4.1
#### Solution

Les rubans de diodes électroluminescentes (DEL) encastrés dans le sol permettent **d’afficher uniquement le tracé du sport sélectionné**. Les joueurs et les spectateurs repèrent mieux les limites du terrain. L’opérateur change le tracé depuis le pupitre et le revêtement diffuse la lumière sans éblouir les sportifs.

### Q4.2
#### Solution

Pour une longueur installée $L$ en mètres, le DT7 indique 320 DEL et 8 W par mètre. Chaque ruban de 5 m est découpable. Le DT8 prévoit des blocs de 24 V et 400 W.

$$
\begin{aligned}
N_{\mathrm{DEL}} &= 320L \\
n_{\mathrm{rubans}} &= \left\lceil\frac{L}{5}\right\rceil \\
P &= 8L \\
n_{\mathrm{blocs}} &= \left\lceil\frac{P}{400}\right\rceil .
\end{aligned}
$$

**DR4 — Équipement par aire de jeu**, en comptant séparément les approvisionnements de chaque tracé.

| Sport fauteuil | Longueur (m) | DEL | Équivalents de 5 m | Rubans entiers à prévoir | Puissance (W) | Blocs |
|---|---:|---:|---:|---:|---:|---:|
| Foot | 156 | 49 920 | 31,2 | 32 | 1 248 | **4** |
| Basket | 258 | 82 560 | 51,6 | 52 | 2 064 | **6** |
| Hand | 217 | 69 440 | 43,4 | 44 | 1 736 | **5** |
| Tennis | 147 | 47 040 | 29,4 | 30 | 1 176 | **3** |

Les quotients de la puissance installée par les 400 W d’un bloc valent successivement 3,12, 5,16, 4,34 et 2,94. Leur arrondi par excès donne le nombre de blocs de la dernière colonne.

Le courant maximal de 16,5 A sous 24 V limite la puissance à 396 W par bloc. En répartissant les longueurs à raison de 39 m, 43 m, 43,4 m et 49 m par bloc, respectivement, on atteint au plus 392 W pour le tennis, soit 16,33 A. Les nombres de blocs calculés permettent donc aussi de respecter la limite de courant.

### Q4.3
#### Solution

Sur le DT10, la résistance $R_1$ de 10 kΩ relie la sortie Stop au +5 V. L’appui ferme le contact entre cette sortie et la masse.

| État du bouton Stop | $V_{\mathrm{Stop}}$ | Niveau logique $NL_{\mathrm{Stop}}$ |
|---|---:|---:|
| Relâché | 5 V | **1** |
| Appuyé | 0 V | **0** |

La commande d’arrêt est **active au niveau bas**.

### Q4.4
#### Solution

**DR5 — Programme principal**

```text
Début
  Éteindre tous les rubans des aires de jeu
  X ← 0
  Autoriser les interruptions externes
  Tant que vrai
    Tant que X = 0
      Si BP Foot appuyé alors
        Allumer la DEL Foot et les rubans du foot fauteuil
        X ← 1
      Sinon si BP Basket appuyé alors
        Allumer la DEL Basket et les rubans du basket fauteuil
        X ← 1
      Sinon si BP Hand appuyé alors
        Allumer la DEL Hand et les rubans du hand fauteuil
        X ← 1
      Sinon si BP Tennis appuyé alors
        Allumer la DEL Tennis et les rubans du tennis fauteuil
        X ← 1
      Fin si
    Fin tant que
  Fin tant que
Fin
```

**DR5 — Interruption déclenchée par l’appui sur Stop**

```text
Début interruption
  Éteindre toutes les DEL témoins
  Éteindre tous les rubans des aires de jeu
  X ← 0
  Retour au programme principal
Fin interruption
```

**Un seul tracé reste allumé.** La mise à 1 de $X$ bloque toute nouvelle sélection jusqu’à l’appui sur Stop. L’interruption remet $X$ à zéro et rend le choix d’un sport de nouveau possible.

### Q4.5
#### Solution

Pour réduire le nombre de blocs, on peut **augmenter la puissance disponible par bloc sous 24 V** en changeant de gamme, puisque celle du DT8 est limitée à 400 W. On peut aussi choisir des rubans consommant moins par mètre à éclairement équivalent. Un **écran tactile** permettrait de choisir le sport, de visualiser le tracé actif et de commander son extinction.

## Partie 5 — Comment le réseau informatique contribue au fonctionnement des différents systèmes pluritechnologiques du bâtiment « CIME » ?

### Q5.1
#### Solution

Avec le masque `255.255.255.0`, les six équipements doivent partager le préfixe `172.16.3` et disposer de numéros d’hôte distincts, compris entre 1 et 254. **Un adressage possible** est le suivant.

| Équipement | Adresse IPv4 |
|---|---|
| Automate de traitement de l’air | `172.16.3.10` |
| Automate de chauffage | `172.16.3.20` |
| Automate du plancher lumineux | `172.16.3.30` |
| Automate d’éclairage | `172.16.3.40` |
| Automate de contrôle d’accès | `172.16.3.50` |
| Console de supervision des automates | `172.16.3.60` |

### Q5.2
#### Solution

Le préfixe /24 laisse 8 bits pour l’hôte. On exclut l’adresse de réseau `172.16.3.0`, l’adresse de diffusion `172.16.3.255` et les six adresses attribuées.

$$
\begin{aligned}
N_{\mathrm{libres}} &= 2^{32-24}-2-6 \\
&= 248.
\end{aligned}
$$

**Il reste 248 adresses disponibles.**

### Q5.3
#### Solution

La caméra de l’accueil a pour adresse `172.16.2.1/24` et pour masque `255.255.255.0`. L’opération ET bit à bit entre l’adresse et le masque conserve les trois premiers octets. Sur le dernier octet, `00000001` ET `00000000` donne `00000000`. Pour la diffusion, les huit bits d’hôte sont mis à 1, ce qui donne `11111111` en binaire, soit 255.

- **Adresse du sous-réseau sécurité** — `172.16.2.0`.
- **Adresse de diffusion** — `172.16.2.255`.

### Q5.4
#### Solution

Le portable du technicien émet la requête ICMP du DT13. Les six octets source de l’en-tête Ethernet, aux positions hexadécimales `0006` à `000B`, donnent l’**adresse MAC `54-BF-64-87-72-97`**.

Les quatre octets source IPv4, aux positions `001A` à `001D`, donnent **`AC-10-01-0A`**. En base 16, le premier octet vaut $10\times16+12$, soit 172. Les trois suivants valent 16, 1 et 10. L’adresse **IPv4 en décimal** est **`172.16.1.10`**.

### Q5.5
#### Solution

Les trois sous-réseaux /24 partagent le même segment Ethernet. En l’absence de routage entre eux, **seuls les équipements du même sous-réseau IP communiquent directement**.

L’accueil et l’imprimante partagent le préfixe `172.16.1.0/24`, les équipements vidéo le préfixe `172.16.2.0/24`, les automatismes le préfixe `172.16.3.0/24`.

**DR6 — Matrice de communication**

| Équipement | Ordinateur de l’accueil | Console vidéo | Console des automates |
|---|:---:|:---:|:---:|
| Imprimante | OUI | NON | NON |
| Serveur de stockage vidéo | NON | OUI | NON |
| Automate d’éclairage | NON | NON | OUI |

Le texte extrait comporte une ligne supplémentaire « Passerelle Internet » avec les réponses OUI, OUI, OUI. Elle ne figure pas sur le DR6 à compléter. L’adresse `172.16.0.254/16` du DT12 est extérieure aux trois /24 vus par les postes. Leur accès à cette passerelle ne peut être déduit du seul schéma.

## Partie spécifique — Innovation technologique et éco-conception (8 points)

La durée indicative est de 1 h 30. L’étude concerne la résistance d’un mousqueton, puis les mouvements nécessaires pour observer l’esplanade du CIME.

## Partie A — Comment peut-on assurer la sécurité d’un grimpeur ?

### QA.1
#### Solution

Le pictogramme « doigt ouvert » du DTS1 indique 7 kN. L’effort normal retenu pour l’étude est donc **7 000 N**. Les deux forces axiales opposées du DTS2 tendent à allonger la poutre. Il faut entourer **traction** sur le DRS1.

### QA.2
#### Solution

La coupe A–A du DTS3 se décompose en trois rectangles sans recouvrement. Les deux parties latérales mesurent 5 × 10 mm et 3 × 9 mm. La largeur de l’âme centrale vaut $12-5-3$ mm, soit 4 mm. Sa hauteur vaut $9-2\times1{,}5$ mm, soit 6 mm.

$$
\begin{aligned}
S &= S_{\mathrm{gauche}}+S_{\text{âme}}+S_{\mathrm{droite}} \\
&= 5\times10+4\times6+3\times9 \\
&= 101\ \mathrm{mm^2}.
\end{aligned}
$$

La section résistante de l’anneau est **101 mm²**.

### QA.3
#### Solution

Dans le modèle de traction simple, la contrainte normale moyenne vaut

$$
\begin{aligned}
\sigma &= \frac{N}{S} \\
&= \frac{7\,000}{101}\ \mathrm{N/mm^2} \\
&\approx \boxed{69{,}3\ \mathrm{MPa}}.
\end{aligned}
$$

### QA.4
#### Solution

Avec un coefficient de sécurité $C_s$ de 2, la résistance minimale recherchée pour la présélection est

$$
\begin{aligned}
\sigma_{\max} &= C_s\,\sigma \\
&= 2\times\frac{7\,000}{101}\ \mathrm{MPa} \\
&\approx 138{,}6\ \mathrm{MPa}.
\end{aligned}
$$

Sur le DTS4, on retient les résistances au moins égales au seuil calculé, soit environ 138,6 MPa, et les prix inférieurs à 4 €/kg. Cette zone recoupe la famille **métaux et alliages**, à entourer sur le DRS2.

### QA.5
#### Solution

Le modèle par éléments finis du DTS5 indique un maximum local de **568 MPa** au raccordement intérieur du coude supérieur. Dans le DTS6, les alliages de fonderie atteignent 386 MPa et les alliages pour forgeage et laminage sans traitement thermique 360 MPa. Seuls les **alliages d’aluminium pour forgeage et laminage avec traitement thermique** présentent une plage incluant 568 MPa, de 180 à 620 MPa.

### QA.6
#### Solution

Les résistances en traction des nuances 2024-T6, 1060 et 3003 sont respectivement de 470, 69 et 110 MPa. Elles sont toutes inférieures à 568 MPa. Le **7075-T6**, à entourer sur le DRS3, atteint **570 MPa**. Sa résistance dépasse de 2 MPa le maximum du modèle détaillé. Ce choix vaut pour le critère de l’exercice.

### QA.7
#### Solution

**DRS4 — De gauche à droite**

| Étape | Opération | Résultat visible |
|---|---|---|
| 1 | **Laminage** | Barre droite de section régulière |
| 2 | **Sciage** | Tronçons à la longueur voulue |
| 3 | **Cintrage** | Ébauche courbée en anneau ouvert |
| 4 | **Forgeage** | Corps mis en forme avec ses reliefs |

## Partie B — Comment est assurée la sécurité du site du « CIME » ?

### QB.1
#### Solution

**DRS5 — Chaîne de puissance de la caméra**

| Énergie à l’entrée du bloc | Fonction | Composant | Énergie en sortie |
|---|---|---|---|
| Électrique | Alimenter | Prise USB | Électrique |
| Électrique | Distribuer | Carte de commande | Électrique |
| Électrique | Convertir | Moteur électrique | Mécanique de rotation |
| Mécanique de rotation | Transmettre | Réducteur | Mécanique de rotation |

Le réducteur transmet à la coque une rotation plus lente que celle du moteur.

### QB.2
#### Solution

La coque 6 tourne par rapport au socle 1 autour de l’axe $Y$, sans translation. La liaison 1–6 est une **liaison pivot d’axe $Y$**. Sur le DRS6, on place le symbole du pivot sur l’axe vertical du dessin, à la traversée du bâti 1 par l’arbre qui relie la roue 5 à la coque 6.

### QB.3
#### Solution

On retient **un guidage par contact direct entre le socle 1 et la coque 6**. D’après le DTS7, cette solution est favorable pour le coût et la reprise des efforts. Pour le pivotement lent et les faibles efforts envisagés, elle évite l’ajout de bagues ou de roulements.

### QB.4
#### Solution

La caméra 7 tourne par rapport à la coque 6 autour de l’axe $Z$, sans translation. La liaison 6–7 est une **liaison pivot d’axe $Z$**. Sur le DRS6, cet axe est perpendiculaire au plan de la feuille. On trace le pivot vu en bout par un cercle au centre de la coque, entre le trait horizontal de 6 et le symbole du capteur 7.

### QB.5
#### Solution

Les axes des deux pivots sont concourants sur le DRS6. La caméra possède deux degrés de liberté en rotation par rapport au socle et aucune liberté en translation. L’ensemble est équivalent à une **liaison sphérique à doigt**, aussi appelée rotule à doigt.

### QB.6
#### Solution

L’axe optique est initialement vertical et dirigé vers le bas. Dans la coupe du DTS9, la largeur $l$ est le côté opposé à l’angle de visée et la hauteur $H$ son côté adjacent.

$$
\begin{aligned}
\tan\alpha &= \frac{l}{H} \\
\alpha &= \arctan\left(\frac{35}{22}\right) \\
&\approx 57{,}8^\circ.
\end{aligned}
$$

Il faut tourner de **57,8° autour de $Z$**.

### QB.7
#### Solution

Pour la longueur $L$ de l’esplanade, la hauteur reste de 22 m.

$$
\begin{aligned}
\tan\beta &= \frac{L}{H} \\
\beta &= \arctan\left(\frac{100}{22}\right) \\
&\approx 77{,}6^\circ.
\end{aligned}
$$

Il faut tourner de **77,6° autour de $Y$**.

### QB.8
#### Solution

On note $n_i$ le nombre de tours de la roue ou du pignon $i$. Le pignon 2 entraîne la roue 3. La roue 3 et le pignon 4 sont solidaires, puis 4 entraîne 5. Les deux engrènements extérieurs inversent chacun le sens de rotation. La sortie tourne donc dans le même sens que l’entrée.

$$
\begin{aligned}
r &= \frac{n_5}{n_2} \\
&= \frac{Z_2}{Z_3}\times\frac{Z_4}{Z_5} \\
&= \frac{12}{28}\times\frac{12}{28} \\
&= \frac{9}{49} \\
&\approx 0{,}1837.
\end{aligned}
$$

La roue 5 est solidaire de la coque 6. Pour 1,3 tour en entrée, l’angle de la coque se déduit du nombre de tours de la roue 5.

$$
\begin{aligned}
n_5 &= r\,n_2 \\
&\approx 0{,}2388\ \text{tour} \\
\theta_5 &= 360^\circ\times n_5 \\
&= 360^\circ\times\frac{9}{49}\times1{,}3 \\
&\approx 85{,}96^\circ.
\end{aligned}
$$

**Le réducteur donne environ 86° de rotation autour de $Y$.**

### QB.9
#### Solution

| Direction | Angle nécessaire | Course annoncée par le constructeur | Vérification |
|---|---:|---:|---|
| Largeur, autour de $Z$ | 57,8° | +60° | 2,2° de marge |
| Longueur, autour de $Y$ | 77,6° | ±90° | Les 86° obtenus en QB.8 laissent 8,4° de marge sur le besoin. |

Pour un point situé plus loin le long de la façade, la distance de visée dans le plan de la longueur augmente. À largeur donnée, la rotation nécessaire autour de l’axe $Z$ de la coque diminue. Les angles extrêmes couvrent donc aussi les points intérieurs.

**La caméra peut balayer l’esplanade dans le modèle étudié.** Une course de 1,3 tour en entrée permet de viser le bord éloigné, tout en restant en deçà de 90°. Elle ne permet pas de vérifier toute la course annoncée de ±90°.

## Bilan

Les vans minimisent la facture énergétique et les émissions directes. Les cars réduisent la consommation d’énergie primaire. Le bois lamellé-collé arrive en tête du classement des poteaux. Les trois caissons SIE20 équipés de filtres A7 couvrent le besoin d’air neuf. Le plancher affiche un seul tracé à la fois et chaque console communique avec les équipements de son sous-réseau.

La comparaison des résistances du DRS3 conduit à l’alliage 7075-T6. Les deux pivots de la caméra autorisent les orientations nécessaires au balayage de l’esplanade.
