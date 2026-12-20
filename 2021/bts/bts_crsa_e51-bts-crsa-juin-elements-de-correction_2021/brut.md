# BTS CRSA — e51 bts crsa juin — elements de correction 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8518380c8e405158ce20f6bffc4710453e5c73e9#diff-b84f5c3f7d8f36ec2819a5473aa385666832c7d21a187da7abba02fe0e3aa789) |

## Présentation du sujet

L’épreuve E51, *Conception détaillée d’une chaîne fonctionnelle* (4 h, coefficient 3), porte sur le conditionnement automatique de deux formats de savons dans des caisses en bois. Un robot transfère des rangées de sept savons A ou de cinq savons B. Il manipule aussi les couvercles et prélève des échantillons.

Les 18 questions portent successivement sur le préhenseur à ventouses, le convoyeur de caisses, le dépileur de boîtes échantillons et le réseau pneumatique. Les réponses graphiques de Q14 et Q18 sont données sous forme de croquis et de raccordements à reporter sur les deux documents réponses.

## Partie 1 — Étude du préhenseur à ventouses

### Q1

#### Solution

On assimile chaque savon à un pavé droit de longueur $L$, de largeur $\ell$ et de hauteur $h$. Sa masse s’obtient en multipliant son volume par la masse volumique.

$$m=\rho L\ell h$$

La masse volumique vaut $960\ \mathrm{kg/m^3}$. Les dimensions sont en millimètres, donc les volumes en millimètres cubes sont à multiplier par $10^{-9}$ pour les exprimer en mètres cubes.

$$m_A=960\times63{,}5\times50\times20\times10^{-9}\ \mathrm{kg}$$

$$\boxed{m_A=60{,}96\ \mathrm{g}}$$

$$m_B=960\times68\times29\times20\times10^{-9}\ \mathrm{kg}$$

$$\boxed{m_B\simeq37{,}86\ \mathrm{g}}$$

Chaque ventouse porte un seul savon. **Le savon A, plus lourd, impose l’effort de prise le plus élevé.** On retiendra la masse unitaire de 70 g imposée pour la suite.

### Q2

#### Solution

La phase 1 dure 0,4 s. La vitesse croît linéairement de zéro à 50 mm/s, valeur retenue pour l’étude. L’accélération est la pente de cette rampe.

$$a_1=\frac{V_{\max}-V_0}{\Delta t}$$

$$a_1=\frac{50-0}{0{,}4}\ \mathrm{mm/s^2}$$

$$\boxed{a_1=125\ \mathrm{mm/s^2}}$$

### Q3

#### Solution

La ventouse garde sa face d’aspiration horizontale. Les phases de montée et de descente relèvent du **cas 1**, le transfert latéral du **cas 2**. Il n’y a pas de prise sur une face verticale.

La masse de calcul est de 0,070 kg par savon et l’accélération prescrite est de 0,130 m/s². Le facteur de sécurité $S$ vaut 2, le coefficient de frottement $\mu$ vaut 0,3 et l’accélération de la pesanteur $g$ vaut 9,81 m/s².

Pour le mouvement vertical, le document ressource 2 donne

$$F_{\mathrm{TH}1}=m(g+a)S$$

$$F_{\mathrm{TH}1}=0{,}070(9{,}81+0{,}130)\times2\ \mathrm{N}$$

$$\boxed{F_{\mathrm{TH}1}=1{,}3916\ \mathrm{N}}$$

Pour le mouvement horizontal, le frottement intervient dans l’expression de la force.

$$F_{\mathrm{TH}2}=m\left(g+\frac{a}{\mu}\right)S$$

$$F_{\mathrm{TH}2}=0{,}070\left(9{,}81+\frac{0{,}130}{0{,}3}\right)\times2\ \mathrm{N}$$

$$\boxed{F_{\mathrm{TH}2}\simeq1{,}434\ \mathrm{N}}$$

Le cas 2 est le plus défavorable. Avec $n=1$ ventouse par savon, la force d’aspiration nécessaire est

$$F_S=\frac{F_{\mathrm{TH}2}}{n}$$

$$\boxed{F_S\simeq1{,}43\ \mathrm{N}\ \text{par ventouse}}$$

### Q4

#### Solution

Dans la colonne « Force d’aspiration » du document ressource 3, la FSGA de 14 mm fournit seulement 1,20 N. Celle de 16 mm fournit 2,30 N, au-dessus des 1,434 N nécessaires. Le plus petit modèle qui convient est la **FSGA de diamètre 16 mm**.

### Q5

#### Solution

Le couvercle le plus lourd pèse 624,61 g. Les sept ventouses portent ensemble cette masse $m_c=0{,}62461\ \mathrm{kg}$. Leur force totale disponible est

$$F_{\mathrm{disp}}=7F_{\mathrm{ventouse}}$$

$$F_{\mathrm{disp}}=7\times2{,}3\ \mathrm{N}$$

$$\boxed{F_{\mathrm{disp}}=16{,}1\ \mathrm{N}}$$

Cette force correspond au poids de 1 610 g si l’on arrondit la pesanteur à 10 N/kg. En mouvement, le couvercle suit la même loi que les savons. On néglige les frottements avec la caisse. Le cas 2 reste dimensionnant, avec le même facteur de sécurité.

$$F_{\mathrm{requis}}=m_c\left(g+\frac{a}{\mu}\right)S$$

$$F_{\mathrm{requis}}=0{,}62461\left(9{,}81+\frac{0{,}130}{0{,}3}\right)\times2\ \mathrm{N}$$

$$\boxed{F_{\mathrm{requis}}\simeq12{,}80\ \mathrm{N}}$$

**Le préhenseur peut déplacer le couvercle le plus lourd.** Avec une répartition uniforme, chaque ventouse doit fournir environ 1,83 N sur les 2,30 N disponibles.

## Partie 2 — Étude du convoyeur de caisses

### Q6

#### Solution

La caisse parcourt une zone de 540 mm en 3 s. La vitesse croît de 0 à $V_c$ en 0,5 s, reste constante de 0,5 s à 2,5 s puis revient à zéro en 0,5 s. L’aire sous le profil de vitesse se décompose en deux triangles et un rectangle.

$$Z_L=\frac{V_c t_a}{2}+V_c(T-t_a-t_d)+\frac{V_c t_d}{2}$$

$$V_c=\frac{Z_L}{T-(t_a+t_d)/2}$$

$$V_c=\frac{540}{3-(0{,}5+0{,}5)/2}\ \mathrm{mm/s}$$

$$\boxed{V_c=216\ \mathrm{mm/s}}$$

Le profil donne bien 540 mm en fin de freinage.

| Temps (s) | 0 | 0,5 | 2,5 | 3 |
|---|---|---|---|---|
| Vitesse (mm/s) | 0 | 216 | 216 | 0 |
| Distance cumulée (mm) | 0 | 54 | 486 | 540 |

La vitesse de 0,216 m/s appartient à la plage de 0,1 à 1,0 m/s indiquée pour 35 kg dans le document ressource 4. Les deux caisses pleines pèsent moins de 35 kg. **La vitesse demandée est accessible.**

### Q7

#### Solution

La masse linéique d’une caisse pleine est le rapport de sa masse à sa longueur extérieure suivant le déplacement.

$$\lambda=\frac{m_{\mathrm{caisse}}}{L_{\mathrm{caisse}}}$$

Pour le format A, la caisse occupe 0,500 m.

$$\lambda_A=\frac{13{,}4}{0{,}500}\ \mathrm{kg/m}$$

$$\boxed{\lambda_A=26{,}8\ \mathrm{kg/m}}$$

Pour le format B, la caisse occupe 0,390 m.

$$\lambda_B=\frac{10{,}7}{0{,}390}\ \mathrm{kg/m}$$

$$\boxed{\lambda_B\simeq27{,}4\ \mathrm{kg/m}}$$

### Q8

#### Solution

La caisse B impose la plus grande masse par mètre. Le document ressource 4 fixe la capacité maximale du convoyeur à 50 kg/m.

$$27{,}4\ \mathrm{kg/m}<50\ \mathrm{kg/m}$$

**Le convoyeur supporte les deux formats de caisses pleines.**

## Partie 3 — Étude du dépileur de boîtes échantillons

### Q9

#### Solution

La boîte (3) tend à glisser vers les $x$ croissants par rapport au bâti et aux boîtes du magasin. Les deux efforts tangentiels s’opposent à ce mouvement. À la limite du glissement, on a donc

$$X_i=-f_i\lvert Y_i\rvert$$

Les composantes normales en A et B sont respectivement de $+20\ \mathrm{N}$ et de $-20\ \mathrm{N}$. Le document ressource 5 donne 0,2 pour le contact bois sur acier en A et 0,3 pour le contact bois sur bois en B.

$$X_A=-0{,}2\times20\ \mathrm{N}$$

$$\boxed{X_A=-4\ \mathrm{N}}$$

$$X_B=-0{,}3\times20\ \mathrm{N}$$

$$\boxed{X_B=-6\ \mathrm{N}}$$

### Q10

#### Solution

On isole la boîte (3) à la limite du glissement. La projection sur $x$ du principe fondamental de la statique donne

$$F_{2\to3}+X_A+X_B=0$$

$$F_{2\to3}=-(X_A+X_B)$$

$$\boxed{F_{2\to3}=10\ \mathrm{N}}$$

Le tiroir (2) exerce cette poussée en C vers les $x$ croissants.

### Q11

#### Solution

L’effort de dimensionnement du vérin, sécurité comprise, vaut 20 N. La pression relative de 6 bar vaut $0{,}60\ \mathrm{N/mm^2}$. En sortie de tige, l’air agit sur toute la section du piston.

$$F=p\frac{\pi D^2}{4}$$

$$D_{\min}=\sqrt{\frac{4F}{\pi p}}$$

$$D_{\min}=\sqrt{\frac{4\times20}{\pi\times0{,}60}}\ \mathrm{mm}$$

$$\boxed{D_{\min}\simeq6{,}515\ \mathrm{mm}}$$

Le diamètre théorique est d’environ **6,5 mm**. Le diamètre commercial choisi doit couvrir la valeur non arrondie.

### Q12

#### Solution

Sur la vue de côté du document ressource 5, on relève la distance horizontale entre la surface d’appui du vérin rentré et le dos de la boîte en position dépilée. La hauteur disponible pour le vérin se mesure verticalement depuis le socle. Les longueurs du dessin à l’échelle 1/8 sont à multiplier par huit.

$$\boxed{C_{\min}=120\ \mathrm{mm}}$$

$$\boxed{H_{\max}=55\ \mathrm{mm}}$$

### Q13

#### Solution

Dans la gamme DFM à paliers lisses du document ressource 6, les alésages jusqu’à 25 mm offrent au plus 100 mm de course. L’alésage de 32 mm permet une course de 125 mm, supérieure aux 120 mm nécessaires. Il satisfait aussi la condition d’effort de Q11. La hauteur de 47 mm, valeur de référence du modèle de 32 mm, ne figure pas dans les planches fournies : elle est inférieure aux 55 mm disponibles.

La référence est **DFM-32-125-P-A-GF**. Le vérin guidé est à double effet. Le code **P** indique l’amortissement élastique des deux côtés, **A** la détection par capteurs de proximité et **GF** les paliers lisses.

### Q14

#### Solution

Sur le document réponses 1, le dépilage s’effectue vers la gauche. On fixe sur le plateau mobile du vérin un **tiroir en tôle de 2 mm pliée en capot**, avec une face avant verticale, un dessus horizontal prolongé vers le corps du vérin et deux retours latéraux.

```text
Vue de côté en fin de sortie, sans échelle

                       │       pile       │
                       │ [boîte suivante] │
    sortie ←           ┌────────────────────  dessus porteur
        [boîte dépilée]│  plateau mobile
                       │  du vérin
────────────────────────────────────────────  socle
                 face de poussée

Vue de dessus, sans échelle

                      ←──── 125 mm ────→
                      ┌────────────────┐
                      │                │
         sortie ←     │    tablette    │  138 mm
                      │                │
                      └────────────────┘
```

La pièce mesure **138 mm de large et 125 mm dans le sens de la course**. Sa face avant a une hauteur de 49 mm et son bord inférieur passe à 3 mm du socle. Quatre vis M6 à tête bombée à six pans creux la fixent au plateau mobile. Elles sont disposées en deux rangées de deux sur la face avant et laissent le dessus libre.

La face de poussée, large et ébavurée, n’entraîne que la boîte du bas. Le dessus lisse se glisse sous la boîte suivante et soutient la pile pendant l’éjection. **Au retour, le magasin retient la pile et le retrait du dessus libère le passage pour la descente de la boîte suivante.**

## Partie 4 — Étude du réseau pneumatique

### Q15

#### Solution

Chaque ventouse exige un débit d’aspiration $q_v=8{,}3\ \mathrm{L/min}$. Le nombre maximal de ventouses est le plus grand entier dont la demande totale ne dépasse pas la capacité d’aspiration $Q_e$ de l’éjecteur.

$$n_{\max}=\left\lfloor\frac{Q_e}{q_v}\right\rfloor$$

Le document ressource 9 donne respectivement 16 et 36 L/min pour les deux éjecteurs.

$$\boxed{\left\lfloor\frac{16}{8{,}3}\right\rfloor=1}$$

$$\boxed{\left\lfloor\frac{36}{8{,}3}\right\rfloor=4}$$

Le **SCPS-07 commande une seule ventouse** et le **SCPS-10 en commande quatre au maximum**.

### Q16

#### Solution

Toutes les ventouses d’un même circuit de vide doivent être en contact pour assurer la prise. Il faut donc une ventouse indépendante pour l’échantillon. Les six autres ne peuvent pas dépendre d’un seul éjecteur, limité à quatre ventouses. Il faut au moins trois éjecteurs.

| Éjecteur | Modèle et référence article | Ventouses reliées | Débit nécessaire |
|---|---|---|---|
| 1 | SCPS-07 (10.02.02.04111) | 1 ventouse, repère 1 | 8,3 L/min |
| 2 | SCPS-10 (10.02.02.04113) | 4 ventouses, repères 2 à 5 | 33,2 L/min |
| 3 | SCPS-10 (10.02.02.04113) | 2 ventouses, repères 6 et 7 | 16,6 L/min |

Le troisième groupe exige 16,6 L/min, au-delà des 16 L/min du SCPS-07. Il lui faut donc aussi un SCPS-10. L’éjecteur 1 seul assure la prise d’un échantillon. Les éjecteurs 1 et 2 prennent les cinq savons B. Les trois réunis prennent les sept savons A et les couvercles. **Le minimum est donc de trois éjecteurs, un SCPS-07 et deux SCPS-10.**

### Q17

#### Solution

Le distributeur **5/2 monostable** de largeur 18 mm, taille A2, débite 700 L/min d’après le document ressource 10. Il couvre les 30 L/min demandés. Le document ressource 11 donne les codes M52 pour la fonction, M pour le ressort mécanique, 1 pour la bobine 24 V continu et C1 pour le connecteur DIN de forme C.

On retient **VSVA-B-M52-M-A2-1C1**. Au repos, la position imposée par le ressort doit alimenter la chambre côté tige pour maintenir le vérin rentré.

### Q18

#### Solution

Sur le document réponses 2, on raccorde le manomètre en dérivation entre le régulateur et le lubrificateur de l’unité FRL. En aval du distributeur général YVG, on alimente en parallèle le distributeur du vérin et les trois éjecteurs.

```text
Sortie de YVG
  ├── 1 du distributeur 5/2 du vérin 1A
  ├── 1 de l’éjecteur 1      V ── ventouse 1
  ├── 1 de l’éjecteur 2      V ── ventouses 2, 3, 4 et 5
  └── 1 de l’éjecteur 3      V ── ventouses 6 et 7
```

Chaque orifice V est relié à son propre groupe de ventouses en parallèle. Les sorties 3 des éjecteurs débouchent à l’atmosphère par leurs silencieux intégrés.

On place le 5/2 entre l’arrivée d’air et le vérin 1A, avec la commande électromagnétique 1YV12 à gauche et le ressort de rappel à droite. Les numéros d’orifices sont ceux du document ressource 12.

| Orifice du 5/2 | Raccordement |
|---|---|
| 1 | Alimentation depuis YVG |
| 4 | Régleur unidirectionnel 1Q2 puis chambre côté fond |
| 2 | Régleur unidirectionnel 1Q4 puis chambre côté tige |
| 5 et 3 | Échappements réunis vers le silencieux du document réponses |

Les clapets laissent passer l’air librement vers le vérin. Les régleurs étranglent l’air qui en sort.

| État du 5/2 | Admission | Échappement | Orifice fermé | Mouvement et réglage |
|---|---|---|---|---|
| Au repos, côté ressort | 1 vers 2 | 4 vers 5 | 3 | Rentrée réglée par 1Q2 |
| Bobine excitée | 1 vers 4 | 2 vers 3 | 5 | Sortie réglée par 1Q4 |

**Le vérin revient en position rentrée au repos sous pression. Les vitesses de rentrée et de sortie sont réglables séparément.**

## Bilan

Le préhenseur équipé de **sept ventouses de 16 mm** assure la prise des savons et du couvercle le plus lourd. Le convoyeur réglé à **0,216 m/s** transporte une caisse pleine en 3 s sur une zone, avec une charge maximale de 27,4 kg/m pour le format B.

Le vérin **DFM-32-125-P-A-GF**, piloté par le **VSVA-B-M52-M-A2-1C1**, assure les 125 mm de course du tiroir. La répartition des ventouses en **trois groupes de 1, 4 et 2** permet les trois prises demandées.
