# Bac technologique STI2D — Mathématiques — Métropole — Antilles-Guyane 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Fable 5.2 | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b14a9840ff157dc77e60f289b1736b548264fcb0#diff-2fd1dffa8d56e982bca73de8df3c6d60c60bce1f68101879b4df91a0130d9797) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques du 17 juin 2025 (sujet 25-2DPCMAME1) dure trois heures, calculatrice autorisée. Elle est notée sur 20 points, dont 14 pour la physique-chimie et 6 pour les mathématiques, et comprend 35 questions réparties en quatre exercices.

- L’exercice 1, « Pertes d’énergie dans le réseau électrique » (4 points), exploite une tension sinusoïdale pour calculer une puissance apparente, un facteur de puissance et une énergie, puis confronte la mesure à un modèle au moyen d’une primitive et d’une intégrale.
- L’exercice 2, « La flamme des jeux olympiques » (6 points), porte sur la combustion du propane, le pouvoir calorifique de la paraffine et l’ascension à vitesse constante de la vasque.
- L’exercice 3 (4 points, mathématiques) réunit quatre questions indépendantes : nombre complexe sous forme exponentielle, équation différentielle, équation avec exponentielle, logarithme népérien.
- L’exercice 4, « Au cœur d’un réacteur nucléaire » (6 points), traite la fission de l’uranium 235, le rendement d’un réacteur, le diagramme d’état de l’eau et l’oxydation du zirconium.

Les valeurs lues sur les figures (tension maximale, pente de la droite d’ascension, température de vaporisation) sont données avec la précision des graduations.

## Exercice 1 — Pertes d’énergie dans le réseau électrique (4 points)

### Partie 1

### Q1

#### Solution

Sur la figure 2, les sommets de la sinusoïde se situent juste en dessous de la graduation $6\ \mathrm V$. On lit

$$U_{\max}\approx 5{,}8\ \mathrm V$$

La valeur efficace s’en déduit par la relation donnée dans l’énoncé.

$$U_{\text{eff}}=\frac{U_{\max}}{\sqrt 2}$$

$$\boxed{U_{\text{eff}}\approx 4{,}1\ \mathrm V}$$

### Q2

#### Solution

La puissance apparente est le produit des valeurs efficaces de la tension et de l’intensité.

$$S=U_{\text{eff}}\times I_{\text{eff}}$$

$$S\approx 4{,}1\times 3{,}5\times10^{-3}\ \mathrm{VA}$$

Avec deux chiffres significatifs, on retrouve la valeur annoncée.

$$\boxed{S\approx 1{,}4\times10^{-2}\ \mathrm{VA}}$$

### Q3

#### Solution

$$k=\frac{P}{S}$$

$$k\approx\frac{1{,}2\times10^{-2}}{1{,}4\times10^{-2}}$$

$$\boxed{k\approx 0{,}86}$$

Le facteur de puissance est un nombre sans unité, inférieur à 1.

### Q4

#### Solution

Une minute correspond à $\Delta t=60\ \mathrm s$. L’énergie reçue par l’équipement est le produit de la puissance active par la durée.

$$E=P\times\Delta t$$

$$E=1{,}2\times10^{-2}\times 60\ \mathrm J$$

$$\boxed{E=0{,}72\ \mathrm J}$$

### Q5

#### Solution

La puissance active s’écrit $P=k\,U_{\text{eff}}\,I_{\text{eff}}$. La puissance reçue et la tension d’alimentation étant fixées, l’intensité efficace qui parcourt la ligne vaut

$$I_{\text{eff}}=\frac{P}{k\,U_{\text{eff}}}$$

Les pertes par effet Joule dans une ligne de résistance $R$ valent $R\,I_{\text{eff}}^{2}$. Elles diminuent lorsque l’intensité diminue, donc lorsque $k$ augmente. **Il faut augmenter le facteur de puissance $k$, c’est-à-dire le rapprocher de 1.**

### Partie 2

### Q6

#### Solution

La fonction $F$ est dérivable sur $[0;+\infty[$. La dérivée de $t\mapsto\cos(12\,466\,t)$ est $t\mapsto-12\,466\sin(12\,466\,t)$. Pour tout $t\ge 0$,

$$F'(t)=12{,}25+\frac{13{,}91}{12\,466}\times\bigl(-12\,466\sin(12\,466\,t)\bigr)$$

$$F'(t)=12{,}25-13{,}91\sin(12\,466\,t)$$

On reconnaît l’expression de $f(t)$. **La fonction $F$ est donc une primitive de $f$ sur $[0;+\infty[$.**

### Q7

#### Solution

Puisque $F$ est une primitive de $f$,

$$E_{\text{mod}}=F(60)-F(0)$$

$$F(60)=735+\frac{13{,}91}{12\,466}\cos(747\,960)$$

$$F(0)=\frac{13{,}91}{12\,466}$$

$$E_{\text{mod}}=735+\frac{13{,}91}{12\,466}\bigl(\cos(747\,960)-1\bigr)$$

Un cosinus est compris entre $-1$ et $1$. Le second terme est donc compris entre $-0{,}0023$ et $0$ ; la calculatrice, réglée en radians, donne environ $-0{,}002$. À l’unité près,

$$\boxed{E_{\text{mod}}\approx 735\ \mathrm{mJ}}$$

### Q8

#### Solution

On exprime les trois grandeurs en millijoules : la valeur mesurée $E=0{,}72\ \mathrm J$ correspond à $720\ \mathrm{mJ}$.

$$z=\frac{\lvert 720-735\rvert}{10}$$

$$\boxed{z=1{,}5}$$

L’écart entre la mesure et le modèle vaut 1,5 incertitude-type : il est inférieur à 2 incertitudes-types. **La valeur mesurée et la valeur calculée sont compatibles ; le modèle adopté est en accord avec la mesure de $E$.**

## Exercice 2 — La flamme des jeux olympiques (6 points)

### Partie 1 — La flamme olympique

### Q1

#### Solution

La combustion complète du propane dans le dioxygène produit uniquement du dioxyde de carbone et de l’eau.

$$\boxed{\mathrm{C_3H_8}+5\,\mathrm{O_2}\longrightarrow 3\,\mathrm{CO_2}+4\,\mathrm{H_2O}}$$

De part et d’autre de la flèche, on compte 3 atomes de carbone, 8 atomes d’hydrogène et 10 atomes d’oxygène.

### Q2

#### Solution

La masse d’eau chauffée est $m_{\text{eau}}=\rho_{\text{eau}}\times V_{\text{eau}}$, soit $100\ \mathrm g$, c’est-à-dire $0{,}100\ \mathrm{kg}$. La température de l’eau augmente de 23,2 °C, soit de $23{,}2\ \mathrm K$.

$$E_{\text{th}}=m_{\text{eau}}\,c_{\text{eau}}\,(\theta_f-\theta_i)$$

$$E_{\text{th}}=0{,}100\times 4{,}18\times10^{3}\times 23{,}2\ \mathrm J$$

$$E_{\text{th}}\approx 9{,}70\times10^{3}\ \mathrm J$$

**L’eau a bien reçu $E_{\text{th}}=9{,}70\ \mathrm{kJ}$.**

### Q3

#### Solution

La masse de paraffine brûlée est $m_i-m_f$, soit $0{,}31\ \mathrm g$, c’est-à-dire $3{,}1\times10^{-4}\ \mathrm{kg}$. Si toute l’énergie libérée par la combustion est transmise à l’eau, le pouvoir calorifique est l’énergie $E_{\text{th}}$ rapportée à cette masse.

$$PC=\frac{E_{\text{th}}}{m_i-m_f}$$

$$PC=\frac{9{,}70}{3{,}1\times10^{-4}}\ \mathrm{kJ\cdot kg^{-1}}$$

$$\boxed{PC\approx 3{,}13\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}}$$

### Q4

#### Solution

La valeur expérimentale, calculée à la question Q3, est inférieure d’environ 22 % à la valeur publiée de $4{,}0\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}$.

L’hypothèse d’un transfert intégral de l’énergie à l’eau n’est pas réalisée : une partie de l’énergie libérée par la combustion échauffe la canette, le thermomètre et l’air environnant, malgré l’enceinte. L’eau reçoit donc moins d’énergie que la paraffine n’en libère, et le pouvoir calorifique mesuré est sous-estimé. Une combustion incomplète de la paraffine, qui libère moins d’énergie, agirait dans le même sens.

### Q5

#### Solution

On convertit le pouvoir calorifique du propane en kilojoules par kilogramme.

$$PC_{\text{propane}}=12{,}8\times 3{,}6\times10^{3}\ \mathrm{kJ\cdot kg^{-1}}$$

$$PC_{\text{propane}}\approx 4{,}6\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}$$

Cette valeur est supérieure au pouvoir calorifique de la paraffine, que l’on retienne la valeur publiée ($4{,}0\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}$) ou la valeur mesurée ($3{,}13\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}$). À masse égale, le propane libère donc davantage d’énergie : environ 15 % de plus que la paraffine d’après la valeur publiée.

**Le choix du propane est pertinent pour la torche, au regard de l’énergie : à masse égale, il fournit davantage d’énergie que la paraffine.** L’énoncé ne donne aucune donnée sur la tenue des deux flammes au vent ou à la pluie : la conclusion ne repose donc que sur le pouvoir calorifique.

### Partie 2 — La vasque olympique

### Q6

#### Solution

Sur la figure 2, les points de mesure sont alignés sur une droite passant par l’origine : l’altitude $y$ est proportionnelle au temps $t$. La vasque s’élève donc de la même hauteur pendant des durées égales. **La vitesse, égale au coefficient directeur de cette droite, peut être considérée comme constante pendant l’ascension.**

### Q7

#### Solution

La droite tracée passe par l’origine et par le point d’abscisse $56\ \mathrm s$ et d’ordonnée $40\ \mathrm m$.

$$v=\frac{\Delta y}{\Delta t}$$

$$v\approx\frac{40}{56}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v\approx 0{,}71\ \mathrm{m\cdot s^{-1}}}$$

### Q8

#### Solution

La durée de l’ascension est $\Delta t=90\ \mathrm s$. La vitesse restant constante et la vasque partant du sol, l’altitude atteinte est

$$h=v\times\Delta t$$

$$h\approx 0{,}71\times 90\ \mathrm m$$

$$\boxed{h\approx 64\ \mathrm m}$$

### Q9

#### Solution

Le mouvement est rectiligne, puisque l’ascension est verticale, et la valeur de la vitesse est constante (Q6). Le vecteur vitesse $\vec v$ garde donc la même direction, le même sens et la même valeur : il ne varie pas au cours du temps. L’accélération, dérivée du vecteur vitesse par rapport au temps, est nulle.

$$\boxed{\vec a=\vec 0}$$

### Q10

#### Solution

$$P=m\times g$$

$$P=2\,300\times 9{,}8\ \mathrm N$$

$$\boxed{P\approx 2{,}3\times10^{4}\ \mathrm N}$$

### Q11

#### Solution

L’accélération étant nulle (Q9), le principe fondamental de la dynamique impose que la somme des forces appliquées au système soit nulle.

$$\vec P+\vec\pi+\vec T=\vec 0$$

Le poids est vertical et dirigé vers le bas, la poussée d’Archimède verticale et dirigée vers le haut. La vitesse est dirigée vers le haut, donc la tension $\vec T$, de sens opposé, est dirigée vers le bas. En projetant sur la verticale ascendante, on obtient

$$\pi=P+T$$

La flèche de $\vec\pi$ doit avoir pour longueur la somme des longueurs des flèches de $\vec P$ et de $\vec T$. Sur le schéma B, la flèche de $\vec T$ est à elle seule plus longue que celle de $\vec\pi$. Sur le schéma C, la flèche de $\vec\pi$ est nettement plus longue que les deux autres réunies. **Seul le schéma A représente correctement les forces.**

## Exercice 3 — Mathématiques (4 points)

### Q1

#### Solution

**La réponse exacte est la réponse C.**

Le point M appartient au plus grand des cinq cercles de centre O, dont les rayons valent 1, 2, 3, 4 et 5. Le module de son affixe est donc $\lvert z_M\rvert=5$.

Le segment [OM] suit la diagonale des carreaux vers la droite et vers le bas : M est sur la bissectrice du quatrième quadrant et un argument de $z_M$ est $-\frac{\pi}{4}$.

$$\boxed{z_M=5\,\mathrm e^{-\mathrm i\frac{\pi}{4}}}$$

Les autres propositions sont exclues. La réponse A a pour module 4. La réponse B a pour argument $\frac{\pi}{4}$ et correspond à un point situé au-dessus de l’axe des réels. La réponse D est l’opposé de C, soit $5\,\mathrm e^{\mathrm i\frac{3\pi}{4}}$, affixe d’un point du deuxième quadrant.

### Q2.1

#### Solution

L’équation est de la forme $y'=ay+b$, avec $a=2$ et $b=-0{,}5$.

Ses solutions sur $\mathbb R$ sont les fonctions $x\mapsto k\,\mathrm e^{ax}-\frac{b}{a}$, où $k$ est une constante réelle. Ici,

$$-\frac{b}{a}=0{,}25$$

Les solutions de l’équation sont donc les fonctions définies sur $\mathbb R$ par

$$\boxed{y(x)=k\,\mathrm e^{2x}+0{,}25}$$

où $k$ est un réel quelconque.

### Q2.2

#### Solution

La fonction cherchée s’écrit $f(x)=k\,\mathrm e^{2x}+0{,}25$. Sa dérivée est donnée par

$$f'(x)=2k\,\mathrm e^{2x}$$

Comme $\mathrm e^{0}=1$, on a $f'(0)=2k$. La condition $f'(0)=-3$ impose $k=-1{,}5$.

$$\boxed{f(x)=-1{,}5\,\mathrm e^{2x}+0{,}25}$$

### Q3

#### Solution

L’équation $f(x)=0$ s’écrit

$$\mathrm e^{-0{,}016\,x}=2$$

Le nombre 2 étant strictement positif, elle équivaut à

$$-0{,}016\,x=\ln 2$$

L’équation admet donc une unique solution, de valeur exacte

$$\boxed{x=-\frac{\ln 2}{0{,}016}}$$

soit $-62{,}5\ln 2$. Une valeur approchée à $10^{-2}$ près est

$$\boxed{x\approx-43{,}32}$$

### Q4

#### Solution

Soit $x>0$. Les nombres $\frac{x^{4}}{9}$ et $\frac{9}{x}$ sont strictement positifs, donc les trois logarithmes existent. Les propriétés du logarithme d’un quotient et d’une puissance donnent

$$\ln\!\left(\frac{x^{4}}{9}\right)=4\ln(x)-\ln(9)$$

$$\ln\!\left(\frac{9}{x}\right)=\ln(9)-\ln(x)$$

En remplaçant dans le membre de gauche de l’égalité à démontrer, on obtient

$$\ln\!\left(\frac{x^{4}}{9}\right)-3\ln(x)+\ln\!\left(\frac{9}{x}\right)=4\ln(x)-\ln(9)-3\ln(x)+\ln(9)-\ln(x)$$

Les termes en $\ln(9)$ s’annulent et il reste $(4-3-1)\ln(x)$, c’est-à-dire 0. **L’égalité est donc vraie pour tout $x>0$.**

## Exercice 4 — Au cœur d’un réacteur nucléaire (6 points)

### Partie 1 — Étude du combustible

### Q1

#### Solution

Une tonne d’uranium naturel, soit $1\,000\ \mathrm{kg}$, contient $7{,}1\ \mathrm{kg}$ d’uranium 235. La proportion en masse de cet isotope est

$$p=\frac{7{,}1}{1\,000}$$

$$\boxed{p=0{,}71\ \%}$$

Cette proportion est très inférieure aux 3 % au minimum requis dans le combustible. **L’uranium naturel ne contient pas assez d’uranium 235 : il doit être enrichi.**

### Q2

#### Solution

Sous l’impact d’un neutron, un noyau lourd d’uranium 235 se scinde en deux noyaux plus légers, le strontium 94 et le xénon 140, en libérant deux neutrons. **Il s’agit d’une réaction de fission.** Une fusion serait au contraire l’assemblage de deux noyaux légers en un noyau plus lourd.

### Q3

#### Solution

L’énergie libérée est donnée par la relation d’équivalence entre masse et énergie.

$$\Delta E=\Delta m\times c^{2}$$

$$\Delta E=2{,}39\times10^{-28}\times\bigl(3{,}00\times10^{8}\bigr)^{2}\ \mathrm J$$

$$\Delta E\approx 2{,}15\times10^{-11}\ \mathrm J$$

**On retrouve bien $\Delta E\approx 2{,}2\times10^{-11}\ \mathrm J$.**

### Q4

#### Solution

Un kilogramme de combustible contient $70\ \mathrm g$ d’uranium 235, soit $70\times10^{-3}\ \mathrm{kg}$. Le nombre de noyaux est le quotient de cette masse par la masse d’un noyau.

$$N=\frac{70\times10^{-3}}{3{,}90\times10^{-25}}$$

$$\boxed{N\approx 1{,}8\times10^{23}\ \text{noyaux}}$$

Le calcul donne $1{,}79\times10^{23}$ avant arrondi.

### Q5

#### Solution

Chaque noyau d’uranium 235 libère l’énergie $\Delta E$. Pour un kilogramme de combustible,

$$E=N\times\Delta E$$

$$E\approx 1{,}79\times10^{23}\times 2{,}2\times10^{-11}\ \mathrm J$$

$$\boxed{E\approx 3{,}9\times10^{12}\ \mathrm J}$$

Le pouvoir calorifique du propane vaut $4{,}6\times10^{7}\ \mathrm{J\cdot kg^{-1}}$. Le rapport des deux énergies libérées par kilogramme est

$$\frac{E}{PC_{\text{propane}}}\approx\frac{3{,}9\times10^{12}}{4{,}6\times10^{7}}$$

Il vaut environ $8{,}5\times10^{4}$. **À masse égale, le combustible nucléaire libère environ 85 000 fois plus d’énergie que le propane** : un gramme de combustible nucléaire fournit autant d’énergie que 85 kg de propane environ.

### Partie 2 — Assemblage de combustible

### Q6

#### Solution

Le volume total de combustible est celui des 157 assemblages.

$$V_{\text{tot}}=157\times 5{,}1\times10^{-2}\ \mathrm{m^{3}}$$

Il vaut environ $8{,}0\ \mathrm{m^{3}}$. La puissance dégagée est le produit de la puissance par unité de volume par ce volume.

$$P\approx 4{,}0\times10^{8}\times 8{,}0\ \mathrm W$$

$$\boxed{P\approx 3{,}2\times10^{9}\ \mathrm W}$$

soit environ $3{,}2\ \mathrm{GW}$.

### Q7

#### Solution

Le rendement est le rapport de la puissance électrique produite à la puissance dégagée par le combustible.

$$\eta=\frac{P_e}{P}$$

$$\eta\approx\frac{1{,}1\times10^{9}}{3{,}2\times10^{9}}$$

$$\boxed{\eta\approx 0{,}34}$$

Le rendement du réacteur est d’environ 34 %.

### Partie 3 — Pression de l’eau contenue dans la cuve du réacteur

### Q8

#### Solution

Dans la cuve, la pression reste égale à 155 bar : sur le diagramme, le point représentant l’état de l’eau se déplace sur l’horizontale d’ordonnée 155 bar. L’eau entre à 190 °C, ce qui correspond au point A, et sort à 325 °C, ce qui correspond au point D.

Ces deux points, comme tout le segment [AD], sont dans le domaine du liquide, au-dessus de la courbe d’équilibre liquide-vapeur. **Le chauffage de l’eau, qui reste liquide, est donc représenté par le passage de A à D.**

### Q9

#### Solution

À 50 bar, l’eau à 190 °C est représentée par le point B, dans le domaine du liquide, et l’eau à 325 °C par le point E, dans le domaine de la vapeur. Entre ces deux points, l’horizontale d’ordonnée 50 bar coupe la courbe d’équilibre liquide-vapeur vers 260 °C.

**À cette pression, l’eau se vaporiserait avant d’atteindre 325 °C : elle ne pourrait pas rester liquide.**

### Partie 4 — Protection du combustible

### Q10

#### Solution

Dans la première demi-équation, lue de droite à gauche, le zirconium se transforme en oxyde de zirconium en cédant quatre électrons.

$$\mathrm{Zr}(\mathrm s)+2\,\mathrm{H_2O}(\ell)\longrightarrow\mathrm{ZrO_2}(\mathrm s)+4\,\mathrm{H^+}(\mathrm{aq})+4\,\mathrm e^{-}$$

Une espèce qui cède des électrons est un réducteur. **Le zirconium Zr(s) est le réducteur du couple $\mathrm{ZrO_2}/\mathrm{Zr}$ ; il est oxydé par l’eau.**

### Q11

#### Solution

Le zirconium cède quatre électrons, alors que la seconde demi-équation, écrite dans le sens de la formation du dihydrogène, n’en fait intervenir que deux : on la multiplie par 2. Après addition, les quatre électrons, les quatre ions $\mathrm{H^+}$ et les molécules d’eau présentes des deux côtés se simplifient.

$$\boxed{\mathrm{Zr}(\mathrm s)+2\,\mathrm{H_2O}(\ell)\longrightarrow\mathrm{ZrO_2}(\mathrm s)+2\,\mathrm{H_2}(\mathrm g)}$$

### Q12

#### Solution

La couche d’oxyde de zirconium qui se forme à la surface de la gaine est imperméable à l’eau. Une fois formée, elle sépare le métal de l’eau : les deux réactifs ne sont plus en contact et la réaction d’oxydoréduction ne peut plus se poursuivre.

**Le zirconium situé sous la couche d’oxyde n’est plus attaqué : la gaine est protégée de la corrosion et continue d’isoler le combustible.**

## Bilan

- **Exercice 1.** La tension efficace vaut environ 4,1 V, la puissance apparente $1{,}4\times10^{-2}\ \mathrm{VA}$ et le facteur de puissance 0,86 ; il faut augmenter ce facteur pour réduire les pertes en ligne. Le modèle donne une énergie de 735 mJ, compatible avec les 0,72 J mesurés puisque l’écart normalisé vaut 1,5.
- **Exercice 2.** La mesure calorimétrique conduit à $3{,}13\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}$ pour la paraffine, valeur sous-estimée par les pertes thermiques et inférieure au pouvoir calorifique du propane. La vasque s’élève à environ 0,71 mètre par seconde jusqu’à 64 m, sous l’action de forces qui se compensent (schéma A).
- **Exercice 3.** La réponse du QCM est C. Les solutions de l’équation différentielle sont les fonctions $x\mapsto k\,\mathrm e^{2x}+0{,}25$ et la condition sur la dérivée donne $k=-1{,}5$. L’équation avec exponentielle a pour solution $-\frac{\ln 2}{0{,}016}$, soit environ $-43{,}32$.
- **Exercice 4.** L’uranium naturel ne contient que 0,71 % d’uranium 235. La fission libère environ $3{,}9\times10^{12}\ \mathrm J$ par kilogramme de combustible, le réacteur dégage 3,2 GW pour un rendement de 34 %, l’eau reste liquide sous 155 bar, et le zirconium, réducteur, est protégé par sa propre couche d’oxyde.
