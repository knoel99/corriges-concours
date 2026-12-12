# Bac technologique STI2D — Corrigé — Bac STI2D EE 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.3 Astra Max standard

## Présentation du sujet

Le Complexe International Multisports et Escalade (CIME), dans l’Aube, accueille des entraînements et des compétitions de handisport. L’épreuve d’ingénierie, innovation et développement durable dure **4 h**. Ses deux volets indépendants comportent **42 questions**.

- **Partie commune** (12 points, 2 h 30). Les parties 1 à 5 portent sur le déplacement d’une délégation, la structure du bâtiment, la ventilation, le marquage lumineux et le réseau informatique.
- **Énergies et environnement** (8 points, 1 h 30). Les parties A à C étudient l’autonomie d’un fauteuil de foot, la commande de ses moteurs et la recharge entre deux matchs.

Les calculs portent sur un trajet simple de 186 km et, pour le fauteuil, sur un match de 50 min avec prolongations.

## Partie commune (12 points)

## Partie 1 — Comment le complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

### Q1.1
#### Solution
- **Environnement.** Les circuits courts d’approvisionnement en matériaux limitent les distances de transport et les émissions de CO₂ du chantier.
- **Société.** L’aire multisports adaptée au handisport et les 50 places accessibles en tribune facilitent l’accueil des sportifs et des spectateurs à mobilité réduite.
- **Économie.** Les stages et les compétitions amènent des équipes et du public qui font travailler les hôtels et les restaurants de l’Aube.

### Q1.2
#### Solution
Pour une consommation $c_{100}$ aux 100 km, la quantité utilisée sur la distance $d$ en kilomètres vaut

$$Q=c_{100}\frac{d}{100}.$$

Pour **un car**, le volume de gazole est

$$V_{\mathrm{car}}=30{,}5\times\frac{186}{100}\ \mathrm{L}.$$

$$\boxed{V_{\mathrm{car}}=56{,}73\ \mathrm{L}}$$

Pour **un van**, l’énergie électrique consommée est

$$E_{\mathrm{van}}=20{,}8\times\frac{186}{100}\ \mathrm{kWh}.$$

$$\boxed{E_{\mathrm{van}}=38{,}688\ \mathrm{kWh}}$$

### Q1.3
#### Solution
Pour $N$ personnes et $p$ places par véhicule, le nombre minimal de véhicules est

$$n=\left\lceil\frac{N}{p}\right\rceil.$$

- Le quotient $91/61$ vaut environ 1,49. Il faut **2 cars** de 61 places.
- Le quotient $91/7$ vaut exactement 13. Il faut **13 vans** de 7 places.

On multiplie la consommation d’un véhicule par le nombre de véhicules, puis par le tarif applicable (1,90 €/L ou 0,2062 €/kWh).

$$C_{\mathrm{cars}}=2\times56{,}73\times1{,}90\ \text{euros}.$$

$$\boxed{C_{\mathrm{cars}}\approx215{,}57\ \text{euros}}$$

$$C_{\mathrm{vans}}=13\times38{,}688\times0{,}2062\ \text{euros}.$$

$$\boxed{C_{\mathrm{vans}}\approx103{,}71\ \text{euros}}$$

### Q1.4
#### Solution
On note $H$ l’énergie d’un litre de gazole et $\eta$ le rendement du raffinage. L’unité kWhep désigne un kilowattheure d’énergie primaire. Avec 9,82 kWh par litre et un rendement de 94 %, la consommation primaire d’un car par kilomètre est

$$e_{\mathrm{car}}=\frac{c_{100}H}{100\,\eta}.$$

$$e_{\mathrm{car}}=\frac{30{,}5\times9{,}82}{100\times0{,}94}\ \mathrm{kWh_{ep}\,km^{-1}}.$$

$$\boxed{e_{\mathrm{car}}\approx3{,}186\ \mathrm{kWh_{ep}\,km^{-1}}}$$

À pleine occupation, on divise l’énergie par kilomètre par le nombre de places. Le tableau donne directement la consommation primaire du van, soit 0,71 kWhep par kilomètre.

- **Car complet.** Le quotient $e_{\mathrm{car}}/61$ donne **0,0522 kWhep par km et par passager**.
- **Van complet.** Le quotient $0{,}71/7$ donne **0,1014 kWhep par km et par passager**.

Pour les **91 voyageurs effectifs**, la moyenne des deux cars est de $2e_{\mathrm{car}}/91$, soit **0,0700 kWhep par km et par passager**. Les vans sont pleins.

### Q1.5
#### Solution
Pour une flotte de $n$ véhicules consommant chacun $e$ par kilomètre sur une distance $d$, l’énergie primaire totale s’écrit

$$E_{\mathrm{ep}}=n\,d\,e.$$

En conservant les valeurs avant arrondi, on obtient pour le trajet de la délégation

$$E_{\mathrm{cars}}=2\times186\times\frac{30{,}5\times9{,}82}{100\times0{,}94}\ \mathrm{kWh_{ep}}.$$

$$\boxed{E_{\mathrm{cars}}\approx1\,185{,}3\ \mathrm{kWh_{ep}}}$$

$$E_{\mathrm{vans}}=13\times186\times0{,}71\ \mathrm{kWh_{ep}}.$$

$$\boxed{E_{\mathrm{vans}}=1\,716{,}78\ \mathrm{kWh_{ep}}}$$

### Q1.6
#### Solution
Les émissions du trajet s’obtiennent en multipliant le facteur d’émission kilométrique par la distance et le nombre de véhicules. Chaque car émet 1 409 g éq. CO₂ par kilomètre, soit pour les deux cars

$$M_{\mathrm{cars}}=\frac{2\times186\times1\,409}{1\,000}\ \text{kg éq. CO}_2.$$

```text
Trajet des 91 personnes           2 cars   13 vans
Coût de l’énergie (euros)         215,57    103,71
Énergie primaire (kWhep)         1 185,3  1 716,78
Émissions directes (kg éq. CO₂)   524,15         0
```

**Les vans sont préférables pour le coût de l’énergie et les émissions directes.** Ils réduisent la dépense d’environ 52 %. **Les cars consomment environ 531 kWhep de moins** sur le trajet.

Pour réduire encore les impacts, on peut mutualiser les places libres et limiter les retours à vide. Une comparaison sur le cycle de vie intégrerait la fabrication des véhicules et des batteries ainsi que la production d’électricité.

## Partie 2 — Dans une démarche d’écoconception, comment optimiser le choix des matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

### Q2.1
#### Solution
Le poteau mesure **12 m**. Le DT2 limite le pin massif à 7 m et autorise jusqu’à 45 m en pin lamellé-collé. L’assemblage de planches en longueur et en épaisseur permet donc de **réaliser le poteau en lamellé-collé**.

### Q2.2
#### Solution
Pour un poteau de section constante $S$ et de longueur $L$, on utilise

$$V=S\,L.$$

$$m=\rho V.$$

Avec $L=12\ \mathrm{m}$, on complète le **DR1** pour le bois lamellé-collé, l’acier de construction HEA et le béton armé à ultra-hautes performances.

```text
Poteau              Section   Masse volumique  Volume  Masse
                       (m²)           (kg/m³)    (m³)   (kg)
Bois lamellé-collé    0,120               430    1,44  619,2
Acier HEA             0,008             7 850   0,096  753,6
Béton armé            0,160             2 500    1,92  4 800
```

### Q2.3
#### Solution
La figure 3 indique une charge de 19 600 N en tête du poteau. La compression est maximale au pied, où s’ajoute le poids de tout le poteau. On prend $g\simeq10\ \mathrm{N\,kg^{-1}}$.

$$F_{\mathrm{pied}}=F_{\text{tête}}+mg.$$

$$\sigma=\frac{F_{\mathrm{pied}}}{S}.$$

```text
Poteau       Poids  Effort au pied  Section  Contrainte
               (N)             (N)    (mm²)       (MPa)
Bois         6 192          25 792  120 000     0,21493
Acier        7 536          27 136    8 000       3,392
Béton armé  48 000          67 600  160 000      0,4225
```

Au centième, en partant des quotients non arrondis, on inscrit **0,21 MPa, 3,39 MPa et 0,42 MPa**.

### Q2.4
#### Solution
Avec le coefficient de sécurité $s=2$, la condition de résistance en compression est

$$\sigma\leq\frac{\sigma_e}{s}.$$

```text
Matériau    Limite élastique  Admissible  Calculée  Vérification
                       (MPa)       (MPa)     (MPa)
Bois                      32          16   0,21493  Conforme
Acier                    295       147,5     3,392  Conforme
Béton armé                60          30    0,4225  Conforme
```

**Les trois poteaux résistent dans le modèle étudié.** La masse intervient dans les charges supportées et la manutention. Le bilan carbone permet également de différencier les solutions.

### Q2.5
#### Solution
Le **DR2** accorde 3 points au meilleur résultat, 2 au suivant et 1 au dernier. On privilégie la faible masse, la plus grande marge mécanique $\sigma_e/\sigma$ et le plus faible bilan carbone.

Le rapport entre la limite élastique et la contrainte calculée vaut environ 149 pour le bois, 142 pour le béton et 87 pour l’acier. Pour un facteur carbone $b$ exprimé par tonne et une masse $m$ en kilogrammes, le bilan d’un poteau vaut

$$B=b\frac{m}{1\,000}.$$

```text
Matériau    Bilan par poteau  Masse  Mécanique  Carbone  Total
                (kg éq. CO₂)  (pts)      (pts)    (pts)  (pts)
Bois                   −29,2      3          3        3      9
Acier HEA           +1 666,2      2          1        1      4
Béton armé            +763,2      1          2        2      5
```

### Q2.6
#### Solution
Le **bois lamellé-collé** permet de réaliser les 12 m, supporte la charge avec la marge exigée et donne le poteau le plus léger. Son bilan carbone est le plus faible. Il obtient **9 points sur 9**, devant le béton armé (5) et l’acier (4). Le choix du bureau d’études est justifié.

## Partie 3 — Comment assurer efficacement le renouvellement d’air du bâtiment « CIME » ?

### Q3.1
#### Solution
Le DT3 prescrit 25 m³/h par sportif et 18 m³/h par spectateur. Le débit horaire total en m³/h est donc

$$q_v=25N_{\mathrm{sportifs}}+18N_{\mathrm{spectateurs}}.$$

Dans le **DR3**, les effectifs incluent les remplaçants. Tous les débits du tableau sont en m³/h.

```text
Discipline     Sportifs   Débit     Débit    Public   Débit   Débit   Total
               (nombre)  indiv.  sportifs  (nombre)  indiv.  public
Tennis double         4      25       100       500      18   9 000   9 100
Basket               17      25       425       500      18   9 000   9 425
Handball             14      25       350       500      18   9 000   9 350
Escalade              4      25       100     3 000      18  54 000  54 100
```

En simple, les deux joueurs de tennis demandent 50 m³/h, soit 9 050 m³/h avec le public. La configuration la plus exigeante est l’escalade. **Le débit d’air neuf à retenir est de 54 100 m³/h.**

### Q3.2
#### Solution
Pour compenser les pertes de charge, le cahier des charges fixe le débit installé à 60 000 m³/h. Le plus grand caisson du DT4 est le SIE20 de 20 000 m³/h. Le nombre minimal de caissons est

$$n_{\min}=\left\lceil\frac{q_{\text{installé}}}{q_{\max}}\right\rceil.$$

$$n_{\min}=\left\lceil\frac{60\,000}{20\,000}\right\rceil.$$

Il faut **3 caissons SIE20 en parallèle**, de dimensions extérieures 2 556 × 940 × 605 mm chacun.

### Q3.3
#### Solution
La section intérieure d’un caisson vaut

$$S=L\,H.$$

$$S=2{,}550\times0{,}935\ \mathrm{m^2}.$$

La section est donc de 2,38425 m². Le débit d’un seul caisson est de 20 000 m³/h, soit environ 5,56 m³/s. La vitesse vaut

$$v=\frac{q_v}{S}.$$

$$v=\frac{20\,000}{3\,600\times2{,}550\times0{,}935}\ \mathrm{m\,s^{-1}}.$$

$$\boxed{v\approx2{,}33\ \mathrm{m\,s^{-1}}}$$

Cette vitesse reste inférieure à la limite de **4 m/s** fixée pour une salle de sport. **Le critère de vitesse du DT5 est respecté** et aucune gêne sonore liée à une vitesse excessive n’est attendue.

### Q3.4
#### Solution
On choisit **un filtre A7, classe PM2,5, par caisson**. D’après le DT6, ses dimensions de 2 550 × 935 × 600 mm conviennent et son débit de 22 500 m³/h couvre les 20 000 m³/h requis. Sa perte de charge initiale de **85 Pa** respecte le maximum de 100 Pa.

Le filtre A5 (PM10) est trop grossier pour les particules de magnésie de taille inférieure à 10 µm. L’UF7 (PM1) est plus fin mais atteint 120 Pa. L’A7 permet de retenir notamment la fraction comprise entre 2,5 et 10 µm selon les seuils du DT6.

### Q3.5
#### Solution
La **CTA équipée de trois SIE20 et de trois filtres A7** assure les 60 000 m³/h demandés pour un besoin maximal de 54 100 m³/h. La vitesse de 2,33 m/s respecte le critère acoustique et la perte de charge initiale de 85 Pa par branche reste admissible. **La solution répond aux contraintes étudiées.**

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

### Q4.1
#### Solution
Les rubans encastrés permettent d’**afficher uniquement les lignes du sport choisi**. Les joueurs et les spectateurs identifient plus facilement les limites de jeu. Le pupitre permet de changer rapidement de discipline et le revêtement diffuse la lumière sans éblouir les sportifs.

### Q4.2
#### Solution
Le DT7 indique 320 DEL/m et 8 W/m. Les rubans de 5 m sont sécables tous les 5 cm. Pour une longueur installée $L$ en mètres, les calculs du **DR4** sont

$$N_{\mathrm{DEL}}=320L.$$

$$n_{\mathrm{rouleaux}}=\left\lceil\frac{L}{5}\right\rceil.$$

$$P=8L\ \mathrm{W}.$$

$$n_{\mathrm{blocs}}=\left\lceil\frac{P}{400\ \mathrm{W}}\right\rceil.$$

```text
Terrain  Longueur       DEL  Rubans de 5 m   Rouleaux  Puissance  Blocs
              (m)  (nombre)  (équivalents)  (entiers)        (W)  400 W
Foot          156    49 920           31,2         32      1 248      4
Basket        258    82 560           51,6         52      2 064      6
Hand          217    69 440           43,4         44      1 736      5
Tennis        147    47 040           29,4         30      1 176      3
```

Le calcul est fait séparément pour chaque terrain de sport en fauteuil, avec des **blocs de 24 V et 400 W**. Seule la longueur posée intervient dans la consommation.

### Q4.3
#### Solution
La résistance de rappel $R_1$ de 10 kΩ relie la sortie au +5 V. Si le bouton est relâché, le contact est ouvert et l’entrée du microcontrôleur absorbe un courant négligeable. Un appui ferme le contact vers la masse.

- **Bouton relâché.** La tension $V_{\mathrm{Stop}}$ vaut **5 V** et le niveau logique $NL_{\mathrm{Stop}}$ vaut **1**.
- **Bouton appuyé.** La tension $V_{\mathrm{Stop}}$ vaut **0 V** et le niveau logique $NL_{\mathrm{Stop}}$ vaut **0**.

L’entrée Stop est **active à l’état bas**.

### Q4.4
#### Solution
**DR5 — Programme principal.** Chaque branche positive allume le voyant du sport, commande ses rubans et mémorise la sélection.

```text
Début
  Éteindre les rubans de toutes les aires
  X ← 0
  Autoriser les interruptions externes
  Tant que vrai faire
    Tant que X = 0 faire
      Si BP Foot appuyé alors
        Allumer le voyant Foot
        Allumer les rubans de foot fauteuil
        X ← 1
      Sinon si BP Basket appuyé alors
        Allumer le voyant Basket
        Allumer les rubans de basket fauteuil
        X ← 1
      Sinon si BP Hand appuyé alors
        Allumer le voyant Hand
        Allumer les rubans de hand fauteuil
        X ← 1
      Sinon si BP Tennis appuyé alors
        Allumer le voyant Tennis
        Allumer les rubans de tennis fauteuil
        X ← 1
      Fin si
    Fin tant que
  Fin tant que
Fin
```

**DR5 — Programme d’interruption déclenché par l’appui sur Stop.**

```text
Début de l’interruption
  Éteindre tous les voyants
  Éteindre les rubans de toutes les aires
  X ← 0
  Retour au programme principal
Fin de l’interruption
```

**Tant que $X$ vaut 1, le tracé sélectionné reste seul allumé.** Stop éteint le marquage et permet un nouveau choix.

### Q4.5
#### Solution
À longueur fixée, on peut **réduire la puissance par mètre** en choisissant des rubans plus efficaces à visibilité égale. Si l’on change de gamme, on peut aussi **augmenter la puissance unitaire des blocs** au-delà de 400 W tout en conservant une sortie de 24 V.

Un **écran tactile** avec un bouton par sport, une indication du tracé actif et une commande d’arrêt permettrait de piloter le plancher.

## Partie 5 — Comment le réseau informatique contribue-t-il au fonctionnement des différents systèmes pluritechnologiques du bâtiment « CIME » ?

### Q5.1
#### Solution
Avec le masque **255.255.255.0**, les trois premiers octets sont 172.16.3. Le dernier doit être distinct pour chaque appareil et compris entre 1 et 254. Le tableau donne un exemple d’attribution.

```text
Équipement                            Adresse IPv4
Automate de traitement de l’air       172.16.3.10
Automate de chauffage                 172.16.3.20
Automate du plancher lumineux         172.16.3.30
Automate d’éclairage                  172.16.3.40
Automate de contrôle d’accès          172.16.3.50
Console de supervision des automates  172.16.3.60
```

**Les six équipements appartiennent au même sous-réseau** et peuvent communiquer directement.

### Q5.2
#### Solution
Le dernier octet comporte 8 bits, ce qui donne $2^8$ adresses. On retire l’adresse du réseau 172.16.3.0, l’adresse de diffusion 172.16.3.255 et les six adresses utilisées.

$$N_{\mathrm{libres}}=2^8-2-6.$$

$$\boxed{N_{\mathrm{libres}}=248}$$

### Q5.3
#### Solution
La caméra de l’accueil possède l’adresse 172.16.2.1. On obtient l’adresse du réseau par un **ET logique** entre cette adresse et le masque. Pour la diffusion, on conserve le préfixe et on met tous les bits d’hôte à 1.

```text
Caméra      10101100.00010000.00000010.00000001
Masque      11111111.11111111.11111111.00000000
ET          10101100.00010000.00000010.00000000
Diffusion   10101100.00010000.00000010.11111111
```

Le sous-réseau sécurité est **172.16.2.0/24** et son adresse de diffusion est **172.16.2.255**.

### Q5.4
#### Solution
L’ordinateur du technicien émet la requête ICMP. Les six octets de l’adresse MAC source se lisent aux positions hexadécimales 06 à 0B. L’adresse IPv4 source occupe les positions 1A à 1D.

- L’adresse MAC source en hexadécimal est **54-BF-64-87-72-97**.
- L’adresse IPv4 source en hexadécimal est **AC-10-01-0A**.
- L’adresse IPv4 source en décimal est **172.16.1.10**.

Dans le premier octet, A vaut 10 et C vaut 12. Le calcul $10\times16+12$ donne 172. Les octets 10, 01 et 0A en base seize donnent respectivement 16, 1 et 10 en base dix.

### Q5.5
#### Solution
Le rapport d’expertise indique qu’aucun équipement n’assure le routage entre les trois sous-réseaux. **Seuls les équipements du même /24 communiquent directement.** On obtient pour le **DR6** la matrice suivante.

```text
Équipement                 Ordinateur  Console  Console des
                            d’accueil    vidéo    automates
Imprimante                        OUI      NON          NON
Serveur de stockage vidéo         NON      OUI          NON
Automate d’éclairage              NON      NON          OUI
```

La ligne supplémentaire « Passerelle Internet » de la version texte indique **OUI, OUI, OUI**. Cette ligne est absente du DR6 à remplir. Les masques /24 fournis ne suffisent pas à établir que les trois postes peuvent joindre cette passerelle.

## Partie spécifique — Énergies et environnement (8 points)

## Partie A — La batterie dimensionnée pour un usage classique d’un fauteuil électrique permet-elle de jouer un match de foot fauteuil ?

### QA.1
#### Solution
La chaîne de puissance du **DRS1** se lit des batteries aux roues. Pour chaque module, on indique les grandeurs sur la liaison de sortie.

1. **Alimenter.** Les deux batteries en série fournissent au hacheur de l’énergie électrique. L’effort est la tension $U$ et le flux est le courant $I$.
2. **Distribuer.** Le hacheur délivre aux motoréducteurs de l’énergie électrique. L’effort est la tension de sortie $U$ et le flux est le courant $I$.
3. **Convertir.** Chaque motoréducteur fournit à sa roue une énergie mécanique de rotation. L’effort est le couple $C$ et le flux est la vitesse angulaire $\Omega$.
4. **Transmettre.** Les roues motrices transmettent au fauteuil une énergie mécanique de translation. L’effort est la force de traction $F$ et le flux est la vitesse linéaire $v$.

**L’action finale est le déplacement de la personne et du fauteuil du point A au point B.**

### QA.2
#### Solution
Deux batteries de 12 V et 70 Ah sont montées en série. Leurs tensions s’additionnent et la capacité du groupe reste de 70 Ah.

$$U_{\mathrm{bats}}=U_1+U_2.$$

$$\boxed{U_{\mathrm{bats}}=24\ \mathrm{V}}$$

$$E_{\mathrm{bats}}=Q\,U_{\mathrm{bats}}.$$

$$E_{\mathrm{bats}}=70\times24\ \mathrm{Wh}.$$

$$\boxed{E_{\mathrm{bats}}=1\,680\ \mathrm{Wh}}$$

### QA.3
#### Solution
Pour 50 min de jeu, on utilise $t=5/6\ \mathrm{h}$. La puissance moyenne que peuvent fournir les batteries sur cette durée vaut

$$P_{\mathrm{bat}}=\frac{E_{\mathrm{bats}}}{t}.$$

$$P_{\mathrm{bat}}=\frac{1\,680}{5/6}\ \mathrm{W}.$$

$$\boxed{P_{\mathrm{bat}}=2\,016\ \mathrm{W}}$$

Le DTS2 indique un **rendement du hacheur de 90 %**.

$$P_{\mathrm{u,hach}}=\eta_{\mathrm{hach}}P_{\mathrm{bat}}.$$

$$P_{\mathrm{u,hach}}=0{,}90\times2\,016\ \mathrm{W}.$$

$$\boxed{P_{\mathrm{u,hach}}=1\,814{,}4\ \mathrm{W}}$$

La répartition à parts égales donne 907,2 W par moteur. L’énoncé retient **900 W par moteur** pour la suite.

### QA.4
#### Solution
Le DTS2 donne 23,8 V et 39,1 A pour un moteur. Sa puissance électrique absorbée vaut

$$P_{\mathrm{a,mot}}=U_{\mathrm{mot}} I_{\mathrm{mot}}.$$

$$P_{\mathrm{a,mot}}=23{,}8\times39{,}1\ \mathrm{W}.$$

$$\boxed{P_{\mathrm{a,mot}}=930{,}58\ \mathrm{W}}$$

### QA.5
#### Solution
Chaque moteur demande 930,58 W pour 900 W disponibles selon l’hypothèse de l’énoncé. Sur un match, l’énergie disponible par moteur vaut

$$E_{\mathrm{dispo,1}}=900\times\frac{5}{6}\ \mathrm{Wh}.$$

$$E_{\mathrm{dispo,1}}=750\ \mathrm{Wh}.$$

Le besoin par moteur est

$$E_{\mathrm{besoin,1}}=P_{\mathrm{a,mot}}\,t.$$

$$E_{\mathrm{besoin,1}}\approx775{,}48\ \mathrm{Wh}.$$

Les deux moteurs exigent donc environ **1 551 Wh**. Même en retenant toute l’énergie disponible en sortie du hacheur, on ne dispose que de $0{,}90\times1\,680$ Wh, soit **1 512 Wh**. **Le fauteuil initial ne peut pas tenir 50 min à la vitesse simulée.**

### QA.6
#### Solution
L’exigence 2.12 du DTS3 fixe le couple nécessaire à 10 km/h.

$$\boxed{C_{\mathrm{mot}}=22{,}4\ \mathrm{N\,m}}$$

À 150 tr/min, les modèles CCM 30 et BL 030 ne fournissent que 20 N·m. Dans chaque famille, on retient le premier modèle qui atteint le couple demandé.

- **Réducteur conique — CCM 40**, noté CCM 040 sur le DRS2. Il délivre **22,5 N·m** pour 38,6 A.
- **Moteur sans balais — BL 040.** Il délivre **25 N·m** pour 38,6 A.

Les CCM 50 et BL 050 fournissent respectivement 24,5 et 30 N·m. Ils demandent 40,6 A à la même vitesse, sans que ce supplément de couple soit nécessaire.

### QA.7
#### Solution
Pour chaque motoréducteur du **DRS2**, la puissance et l’énergie absorbées sont

$$P_{\mathrm{abs}}=UI.$$

$$E_{\mathrm{abs}}=P_{\mathrm{abs}}\,t.$$

```text
Référence  Tension  Courant  Puissance     Temps       Énergie      Énergie
               (V)      (A)        (W)  DRS2 (h)  0,833 h (Wh)  50 min (Wh)
CCM 040         24     38,6      926,4     0,833        771,69          772
BL 040        22,5     38,6      868,5     0,833        723,46       723,75
```

Les 50 min exactes correspondent à $5/6$ h. Avec cette durée, **deux CCM 040 absorbent 1 544 Wh** et **deux BL 040 absorbent 1 447,5 Wh**.

### QA.8
#### Solution
**On choisit le BL 040.** Il atteint le couple demandé et n’absorbe que 868,5 W sur les 900 W disponibles par moteur. Le CCM 040 réclame 926,4 W et dépasse cette limite.

Le bilan sur 50 min confirme le choix. Les deux BL 040 utilisent 1 447,5 Wh sur les 1 512 Wh disponibles après le hacheur, soit **64,5 Wh de marge**. Les deux CCM 040 exigent 1 544 Wh, soit **32 Wh de trop**. Seul le BL 040 satisfait à la fois les critères mécanique et énergétique du modèle.

## Partie B — Comment paramétrer le modulateur d’énergie pour obtenir les vitesses de déplacement souhaitées ?

### QB.1
#### Solution
Un BL 040 demande **22,5 V et 38,6 A** au point de fonctionnement du DTS4. Les deux motoréducteurs absorbent ensemble

$$I_{\mathrm{total}}=2I_{\mathrm{mot}}.$$

$$\boxed{I_{\mathrm{total}}=77{,}2\ \mathrm{A}}$$

On choisit le **D51086** alimenté en 24 V continu. Il accepte **90 A au total et 42 A par moteur**, au-delà des 77,2 A et 38,6 A requis. Les autres modules du DTS5 fournissent au plus 70 A au total.

### QB.2
#### Solution
En marche avant, le DTS5 donne

$$\langle V\rangle=\alpha U.$$

Pour 10 km/h, la valeur moyenne demandée est 22,5 V sous une alimentation de 24 V.

$$\alpha=\frac{\langle V\rangle}{U}.$$

$$\alpha=\frac{22{,}5}{24}.$$

$$\boxed{\alpha=0{,}9375}$$

Le rapport cyclique est donc **93,75 %**, soit environ 0,94.

### QB.3
#### Solution
Le hacheur doit **inverser la polarité** appliquée aux moteurs. Dans le modèle proportionnel retenu, la tension moyenne est négative et sa valeur absolue est proportionnelle à la vitesse.

$$\langle V\rangle_{\mathrm{ar}}=-22{,}5\times\frac{3{,}2}{10}\ \mathrm{V}.$$

$$\boxed{\langle V\rangle_{\mathrm{ar}}=-7{,}2\ \mathrm{V}}$$

$$\alpha_{\mathrm{ar}}=\frac{\left|\langle V\rangle_{\mathrm{ar}}\right|}{U}.$$

$$\boxed{\alpha_{\mathrm{ar}}=0{,}30}$$

Pour une période de 1 ms, la durée sous tension est $t_{\mathrm{on}}=\alpha_{\mathrm{ar}}T$. Le signal vaut **−24 V pendant 0,30 ms**, puis **0 V pendant 0,70 ms**. Le motif se répète.

```text
 V (V)
   0 ┐     ┌─────────────┐     ┌─────────────┐
     │     │             │     │             │
 −24 └─────┘             └─────┘             └──
     0    0,30          1,00  1,30          2,00   t (ms)
```

À l’échelle demandée, on descend de **2 cm**. Sur une période de **3,03 cm**, le palier à −24 V mesure **0,91 cm** et celui à 0 V **2,12 cm**.

## Partie C — Comment assurer la recharge des fauteuils roulants électriques lors des compétitions de foot fauteuil ?

### QC.1
#### Solution
La décharge représente 95 % de la capacité de 70 Ah du groupe en série.

$$Q_{\mathrm{bat95}}=\frac{95}{100}Q_{\mathrm{bat}}.$$

$$\boxed{Q_{\mathrm{bat95}}=66{,}5\ \mathrm{Ah}}$$

Il faut restituer **66,5 Ah** aux batteries.

### QC.2
#### Solution
Le chargeur **KC204** accepte en entrée une tension alternative de 90 à 264 V à une fréquence de 47 à 63 Hz. Son facteur de puissance est supérieur à 0,92 et son rendement sous 230 V est de 90 %. Il délivre **2 000 W en sortie pour une batterie de 24 V continu**.

$$I_{\mathrm{charge}}=\frac{P_{\mathrm{sortie}}}{U_{\mathrm{bat}}}.$$

$$I_{\mathrm{charge}}=\frac{2\,000}{24}\ \mathrm{A}.$$

$$\boxed{I_{\mathrm{charge}}\approx83{,}3\ \mathrm{A}}$$

Ce courant reste inférieur aux 90 A de recharge admissibles pour le D51086.

### QC.3
#### Solution
À courant constant, la quantité de charge restituée vérifie

$$Q_{\mathrm{bat95}}=I_{\mathrm{charge}}t_{\mathrm{charge}}.$$

$$t_{\mathrm{charge}}=\frac{Q_{\mathrm{bat95}}}{I_{\mathrm{charge}}}.$$

$$t_{\mathrm{charge}}=\frac{66{,}5}{2\,000/24}\ \mathrm{h}.$$

$$\boxed{t_{\mathrm{charge}}=0{,}798\ \mathrm{h}}$$

La recharge demande donc **47,88 min**, soit environ **47 min 53 s**.

### QC.4
#### Solution
**Oui pour un match de 50 min avec prolongations.** Le temps disponible dépasse la durée de recharge de $50-47{,}88$ minutes, soit **2,12 min** de marge, environ 2 min 7 s.

**Un match de 40 min sans prolongation ne suffit pas.** Il manque 7,88 min. La conclusion suppose que le chargeur fournit le courant calculé pendant toute la recharge.

## Bilan

Pour le trajet de la délégation, **les vans électriques** réduisent la facture et les émissions directes. **Les cars** demandent moins d’énergie primaire. Au CIME, le **bois lamellé-collé** arrive en tête des trois critères de choix. La ventilation repose sur **trois caissons SIE20 équipés de filtres A7**. Le plancher n’affiche qu’un sport à la fois et les communications locales étudiées restent limitées à chaque sous-réseau.

Pour les 50 min de jeu simulées, le fauteuil initial manque d’énergie. **Deux BL 040 pilotés par le D51086** respectent le budget disponible. Le KC204 restitue la charge mesurée en **47,88 min** à courant constant. Le créneau de recharge suffit si le match suivant comporte les deux prolongations.
