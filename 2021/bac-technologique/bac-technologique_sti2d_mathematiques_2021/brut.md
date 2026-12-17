# Bac technologique STI2D — Mathématiques 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2ef7c56e6b3a7623585a7ef9bb57fa7120277560#diff-0c621e8b8a6e21fcee16e0873b7bc676030b904d5ef92c10fad456ad53018f65) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques du 7 juin 2021 dure trois heures. Elle porte sur le chauffage d’un four, la motorisation d’un volet de piscine, des questions indépendantes de mathématiques et, au choix, le traitement de l’eau ou un casque à réduction de bruit.

Les exercices 1 et 2 sont communs à tous les candidats. Dans l’exercice 3, quatre questions sur six sont à traiter. Dans l’exercice 4, une seule des deux variantes est à traiter. Le corrigé traite les six questions de l’exercice 3 et les deux variantes de l’exercice 4.

## Exercice 1 — Four de recuit de détente

### Q1

#### Solution

L’équation vérifiée par la température s’écrit sous la forme suivante.

$$
\theta'(t)=-\frac{\theta(t)-600}{800}
$$

L’écart initial à la température d’équilibre de $600\,^\circ\mathrm C$ est multiplié par $\mathrm e^{-t/800}$. Ce facteur tend vers zéro et vaut $\mathrm e^{-1}$ au bout de $800\,\mathrm s$.

**La durée caractéristique est de 800 s (13 min 20 s) et la température limite est de 600 °C.**

### Q2

#### Solution

**a.** La fonction constante de valeur 600 est une solution particulière. Les solutions de l’équation homogène sont les fonctions $t\mapsto C\mathrm e^{-t/800}$, avec $C$ réel. La condition initiale impose $600+C=25$, d’où $C=-575$. On obtient, sur $[0\,;\,+\infty[$, l’expression suivante.

$$
\boxed{\theta(t)=600-575\mathrm e^{-0{,}00125t}}
$$

**b.** Au bout de 10 min, on a $t=600\,\mathrm s$.

$$
\theta(600)=600-575\mathrm e^{-0{,}75}
$$

**La température du four est alors d’environ 328 °C.**

### Q3

#### Solution

**a.** La température croît strictement de 25 °C vers 600 °C. Elle atteint donc 550 °C une seule fois. L’équation $\theta(t)=550$ donne

$$
\mathrm e^{-t/800}=\frac{50}{575}
$$

En prenant le logarithme népérien, on obtient

$$
t=800\ln\!\left(\frac{575}{50}\right)
$$

Cette durée vaut environ $1\,954\,\mathrm s$, soit $32{,}56\,\mathrm{min}$. **Le temps d’attente arrondi à la minute est de 33 min.**

**b.** Pour tout $t$ fini, le terme $575\mathrm e^{-t/800}$ est strictement positif. **La température reste strictement inférieure à 600 °C.**

### Q4

#### Solution

L’élévation de température $\Delta T$ est de $525\,\mathrm K$. L’énergie transférée à la charge s’écrit

$$
E_{\mathrm{charge}}=mc_m\Delta T
$$

$$
E_{\mathrm{charge}}=2{,}50\times460\times525\,\mathrm J
$$

**Il faut fournir environ $6{,}0\times10^5\,\mathrm J$ à la charge.** Sur la durée $t_{550}$ calculée en Q3.a, la puissance moyenne dédiée à la charge vaut

$$
P_{\mathrm{moy}}=\frac{E_{\mathrm{charge}}}{t_{550}}
$$

$$
\boxed{P_{\mathrm{moy}}\approx 0{,}31\,\mathrm{kW}}
$$

Cette puissance représente environ 15 % des 2,0 kW du four. Le reste de la puissance sert notamment à chauffer le four et à compenser les pertes thermiques.

## Exercice 2 — Mise en sécurité d’une piscine avec un volet roulant

### 1. Étude du moteur

### Q1.1

#### Solution

Pour un rayon moyen $R$, un tour déroule une longueur $2\pi R$. Avec $n$ exprimé en tours par minute, la vitesse moyenne est

$$
v=2\pi Rn
$$

$$
v=2\pi\times0{,}25\times3\,\mathrm{m\,min^{-1}}
$$

**Le volet se déroule à environ $4{,}7\,\mathrm{m\,min^{-1}}$, soit $7{,}9\times10^{-2}\,\mathrm{m\,s^{-1}}$.**

### Q1.2

#### Solution

Le volet se déroule sur la longueur $\ell$ du bassin, soit 7,0 m. La durée est donnée par

$$
\Delta t=\frac{\ell}{v}
$$

**La fermeture dure environ 1 min 30 s.** Cet ordre de grandeur est cohérent avec les 3 min annoncées pour un cycle d’ouverture et de fermeture.

### Q1.3

#### Solution

Avec le rendement $\eta$ du moteur, la puissance mécanique vaut

$$
P_{\text{méc}}=\eta P_{\text{élec}}
$$

$$
P_{\text{méc}}=0{,}90\times120\,\mathrm W
$$

Le moteur développe **108 W, soit environ 110 W**. La puissance dissipée est principalement **thermique**, notamment par effet Joule et par frottement.

### Q1.4

#### Solution

À 3 tours par minute, la vitesse angulaire vaut

$$
\omega=\frac{2\pi\times3}{60}\,\mathrm{rad\,s^{-1}}
$$

Le couple moteur $C$ se calcule par

$$
C=\frac{P_{\text{méc}}}{\omega}
$$

$$
\boxed{C\approx 3{,}4\times10^2\,\mathrm{N\,m}}
$$

### 2. Étude de la batterie

### Q2.1

#### Solution

L’énergie contenue dans une batterie de tension $U$ et de capacité $Q$ est

$$
E_{\mathrm{bat}}=UQ
$$

Avec une tension de 12 V et une capacité de $8{,}0\,\mathrm{A\,h}$, **une batterie contient $96\,\mathrm{W\,h}$.**

### Q2.2

#### Solution

Un cycle de 3 min dure $0{,}050\,\mathrm h$. L’énergie consommée par le moteur pendant un cycle vaut

$$
E_{\mathrm{cycle}}=P_{\text{élec}}\Delta t
$$

$$
E_{\mathrm{cycle}}=120\times0{,}050\,\mathrm{W\,h}
$$

**Un cycle consomme environ $6\,\mathrm{W\,h}$.**

### Q2.3

#### Solution

Les deux batteries en série stockent au total $192\,\mathrm{W\,h}$. Le nombre de cycles réalisables en utilisant toute cette énergie est donné par

$$
N=\frac{2E_{\mathrm{bat}}}{E_{\mathrm{cycle}}}
$$

**Il faut recharger les batteries au bout d’environ 32 cycles.**

### 3. Étude du panneau photovoltaïque

### Q3.1

#### Solution

Sur la caractéristique du document réponse, reporter $U_{\max}$ sur l’axe horizontal et $I_{\max}$ sur l’axe vertical. Le point de fonctionnement à la puissance crête se place au voisinage du coude de la courbe.

**Le point a pour abscisse 36,50 V et pour ordonnée 2,74 A.**

### Q3.2

#### Solution

- **Tension à vide, montage 1.** La branche de charge est ouverte. Le voltmètre mesure la tension aux bornes du panneau.
- **Intensité de court-circuit, montage 3.** L’ampèremètre ferme le circuit sans récepteur et mesure le courant de court-circuit.

### Q3.3

#### Solution

En supposant que toute l’énergie délivrée par le panneau à la puissance crête $P_c$ est stockée, la durée de recharge vaut

$$
t_{\mathrm{recharge}}=\frac{2E_{\mathrm{bat}}}{P_c}
$$

$$
t_{\mathrm{recharge}}=\frac{192}{100}\,\mathrm h
$$

**La recharge complète dure 1,92 h, soit environ 1 h 55 min.**

## Exercice 3 — Mathématiques

### Q1

#### Solution

La dérivée de $\ln$ vaut $1/x$ pour $x>0$. La tangente au point d’abscisse $\mathrm e$ a donc pour équation

$$
y=1+\frac{x-\mathrm e}{\mathrm e}
$$

$$
y=\frac{x}{\mathrm e}
$$

Pour $x=0$, on obtient $y=0$. **La tangente passe par l’origine.**

### Q2

#### Solution

**a.** Pour tout $x\in[0{,}5\,;10]$, on obtient en dérivant terme à terme

$$
f'(x)=2x-1-\frac3x
$$

Le numérateur après réduction au même dénominateur se factorise ainsi.

$$
2x^2-x-3=(x+1)(2x-3)
$$

$$
\boxed{f'(x)=\frac{(x+1)(2x-3)}{x}}
$$

**b.** Le quotient $(x+1)/x$ est strictement positif sur l’intervalle. Le signe de $f'(x)$ est celui de $2x-3$. La fonction décroît jusqu’à $3/2$, puis croît. Son minimum est atteint en $3/2$ et vaut

$$
\boxed{f\!\left(\frac32\right)=-\frac54-3\ln\!\left(\frac32\right)}
$$

### Q3

#### Solution

**a.** Le second membre est positif. En appliquant le logarithme népérien, on obtient une équation équivalente.

$$
-0{,}0434x=\ln(0{,}01)
$$

L’équation a pour unique solution exacte

$$
\boxed{x=\frac{\ln(100)}{0{,}0434}}
$$

**b.** Après une perte de 99 %, il reste 1 % de la puissance initiale. La condition est $P(x)=0{,}01P(0)$. En divisant par $P(0)$, on retrouve l’équation de la question a. La solution vaut environ $106{,}11\,\mathrm{km}$. **La distance arrondie au kilomètre est de 106 km.**

### Q4

#### Solution

En utilisant le cosinus et le sinus de $-\pi/3$, on trouve

$$
z_A=\frac32\left(1-\mathrm i\sqrt3\right)
$$

Or $z_B=-1+\mathrm i\sqrt3$, d’où

$$
z_B=-\frac23 z_A
$$

Le coefficient $-2/3$ est réel, donc $\overrightarrow{OA}$ et $\overrightarrow{OB}$ sont colinéaires. **Les points O, A et B sont alignés.**

### Q5

#### Solution

**a.** Sur $[1\,;2]$, la courbe est au-dessus de $[CD]$, qui est lui-même au-dessus de l’axe des abscisses. L’intégrale représente donc une aire comprise entre celles des trapèzes $ABDC$ et $ABFE$. Les bases parallèles sont verticales et distantes d’une unité.

$$
\mathcal A(ABDC)=\frac{2+8}{2}\times1
$$

$$
\mathcal A(ABFE)=\frac{3+9}{2}\times1
$$

L’encadrement d’amplitude 1 est

$$
\boxed{\int_1^2f(x)\,\mathrm dx\in[5\,;6]}
$$

**b.** Une primitive sur $[1\,;2]$ est donnée par

$$
G(x)=\frac{x^2}{2}+\mathrm e^x-\ln(x)
$$

L’intégrale est égale à $G(2)-G(1)$. Comme $\ln(1)=0$, on obtient

$$
\boxed{\int_1^2f(x)\,\mathrm dx=\frac32+\mathrm e^2-\mathrm e-\ln(2)}
$$

### Q6

#### Solution

**a.** Le sinus et le cosinus de $\pi/4$ valent chacun $\sqrt2/2$. La formule d’addition donne

$$
\cos\!\left(70t+\frac{\pi}{4}\right)=\frac{\sqrt2}{2}\cos(70t)-\frac{\sqrt2}{2}\sin(70t)
$$

En multipliant par $120\sqrt2$, on obtient pour tout $t\ge 0$

$$
\boxed{u(t)=120\sqrt2\cos\!\left(70t+\frac{\pi}{4}\right)}
$$

**b.** Le coefficient de $t$ est la pulsation, soit $70\,\mathrm{rad\,s^{-1}}$. La fréquence est

$$
f=\frac{70}{2\pi}\,\mathrm{Hz}
$$

**À l’unité près, la fréquence est de 11 Hz.**

## Exercice 4 – A — L’électrolyse au sel

### Q1

#### Solution

La demi-équation du couple $\mathrm{Cl}_2/\mathrm{Cl}^-$ s’écrit dans le sens de la réduction

$$
\boxed{\mathrm{Cl}_2(\mathrm{aq})+2\,\mathrm e^-\longrightarrow 2\,\mathrm{Cl}^-(\mathrm{aq})}
$$

### Q2

#### Solution

Dans le bilan de l’électrolyse, les ions chlorure se transforment en dichlore et cèdent des électrons.

$$
2\,\mathrm{Cl}^-(\mathrm{aq})\longrightarrow\mathrm{Cl}_2(\mathrm{aq})+2\,\mathrm e^-
$$

**Les ions chlorure sont oxydés.**

### Q3

#### Solution

Le volume du bassin est $7{,}0\times3{,}5\times1{,}5\,\mathrm{m^3}$, soit $36\,750\,\mathrm L$. Pour la concentration minimale de $2{,}5\,\mathrm{g\,L^{-1}}$, la masse de sel vaut

$$
m_{\min}=c_{\min}V
$$

$$
m_{\min}=2{,}5\times36\,750\,\mathrm g
$$

**La masse minimale est d’environ 92 kg. Il faut acheter quatre sacs de 25 kg.** Trois sacs ne fournissent que 75 kg.

### Q4

#### Solution

- **Corrosif** (liquide attaquant une main et un métal). Porter des gants et des lunettes de protection et éviter tout contact avec la peau et les yeux.
- **Dangereux pour le milieu aquatique** (arbre et poisson). Éviter les rejets dans l’environnement et déposer les restes de produit dans la filière de collecte adaptée.

### Q5

#### Solution

Avec la concentration exprimée en $\mathrm{mol\,L^{-1}}$, la relation est

$$
\boxed{\mathrm{pH}=-\log_{10}\!\left(\frac{[\mathrm{H_3O^+}]}{1\,\mathrm{mol\,L^{-1}}}\right)}
$$

### Q6

#### Solution

En inversant la relation à un pH de 7,4, on obtient

$$
[\mathrm{H_3O^+}]=10^{-7{,}4}\,\mathrm{mol\,L^{-1}}
$$

$$
\boxed{[\mathrm{H_3O^+}]\approx4{,}0\times10^{-8}\,\mathrm{mol\,L^{-1}}}
$$

### Q7

#### Solution

Prélever de l’eau de la piscine dans un récipient propre. Y tremper la zone réactive d’une bandelette, puis la retirer. Après le délai indiqué sur la notice, **comparer la couleur de la zone pH au nuancier et lire la valeur correspondante**. Vérifier si elle se situe entre 7,0 et 7,4.

## Exercice 4 – B — Casque audio à réduction de bruit active

### 1. Production d’un son

### Q1.1

#### Solution

Le chronogramme présente une sinusoïde. **Le son est pur.**

### Q1.2

#### Solution

Le chronogramme montre environ 22 périodes en $0{,}050\,\mathrm s$. La période est la durée totale lue divisée par le nombre de périodes.

$$
T=\frac{\Delta t}{N}
$$

$$
\boxed{T\approx2{,}3\times10^{-3}\,\mathrm s}
$$

### Q1.3

#### Solution

La fréquence est l’inverse de la période. En gardant la lecture $T\approx 0{,}050/22\,\mathrm s$, on obtient

$$
f=\frac1T
$$

$$
\boxed{f\approx440\,\mathrm{Hz}}
$$

### Q1.4

#### Solution

Un signal sinusoïdal a une seule fréquence. **Le spectre en amplitude présente donc une unique raie vers 440 Hz**, d’amplitude voisine de 0,8 dans l’échelle du chronogramme.

```text
Amplitude
   ↑
   │             │
   │             │
   └─────────────┴────────────→ Fréquence (Hz)
                440
```

### 2. Mesures des risques encourus par le personnel de piste d’un aéroport

### Q2.1

#### Solution

L’échelle du sujet indique environ 130 dB à 1 m pour un avion au décollage. Ce niveau est dans la zone des sons pouvant occasionner des dommages irréversibles. **Le personnel de piste risque des lésions auditives irréversibles.**

### Q2.2

#### Solution

L’échelle donne 130 dB pour l’avion au décollage et 110 dB pour le marteau piqueur. En notant $I_A$ et $I_M$ leurs intensités sonores respectives, la différence de niveaux s’écrit

$$
L_A-L_M=10\log_{10}\!\left(\frac{I_A}{I_M}\right)
$$

L’écart est de 20 dB. Il en résulte

$$
\frac{I_A}{I_M}=10^{20/10}
$$

**L’intensité sonore de l’avion est 100 fois celle du marteau piqueur.**

### Q2.3

#### Solution

À partir de 130 dB à 1 m, la baisse visée est de 30 dB, soit cinq fois 6 dB. La distance initiale $d_0$ doit donc être doublée cinq fois.

$$
d=2^5d_0
$$

**Le niveau est ramené à 100 dB à une distance d’environ 32 m, selon le modèle de l’énoncé.**

### 3. Étude de l’efficacité du casque à réduction de bruit active

### Q3.1

#### Solution

Sur le graphe de la page 15, on repère les fréquences où la courbe du niveau avec casque en mode passif passe sous celle du niveau sans casque. **Les deux principales plages d’atténuation vont d’environ 25 à 60 Hz et d’un peu plus de 300 Hz jusqu’à la fin du tracé.** Le gain est surtout net sous 40 Hz et au-delà d’environ 500 Hz. Vers 80 Hz, il reste inférieur à 1 dB.

### Q3.2

#### Solution

Le niveau sonore de l’avion est réparti sur une large bande de fréquences. Le graphe ne présente pas une série de raies aux multiples entiers d’une fréquence fondamentale. **Le spectre correspond à un bruit non périodique.**

### Q3.3

#### Solution

Le spectre du décollage présente des niveaux élevés aux basses fréquences, notamment entre environ 150 et 300 Hz. Dans cette zone, les courbes sans casque et avec casque en mode passif sont très proches. **Le casque sans réduction active atténue trop peu une partie importante du bruit du décollage.**

### Q4

#### Solution

À 80 Hz, le graphe donne environ 110 dB sans casque et 85 dB avec la réduction active. L’atténuation $A$ est leur différence.

$$
A=L_{\mathrm{sans}}-L_{\mathrm{actif}}
$$

$$
\boxed{A\approx25\,\mathrm{dB}}
$$

La différence des niveaux vérifie

$$
A=10\log_{10}\!\left(\frac{I_{80}}{I^*_{80}}\right)
$$

$$
r=10^{A/10}
$$

$$
\boxed{r\approx3{,}2\times10^2}
$$

**À 80 Hz, l’intensité sonore avec la réduction active est environ 300 fois plus faible que sans casque.**

## Bilan

Le chauffage du four et l’atténuation dans la fibre conduisent tous deux à résoudre une équation exponentielle pour atteindre un seuil. Dans l’étude du volet, la durée, l’énergie et la puissance se relient par des conversions d’unités. Pour le casque, une différence en décibels se traduit par un rapport d’intensités.
