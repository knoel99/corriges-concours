# Bac technologique STI2D — sti2d nc2018 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cd9fae5382b9ba158db45a0bac62c268768ead08#diff-13d5acf086e2cebbb26f6d9ae596500e58ac56675e7e281dd298f492e3942cf4) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux 18ET2DNC3, consacrée au tramway de Reims, dure 4 heures et est de coefficient 8. Ses deux parties sont indépendantes. La première étudie les effets du tramway sur l’agglomération, l’énergie et les émissions d’un trajet, la motorisation du Citadis 302 et la transmission des mesures de surveillance. La seconde vérifie le dimensionnement du rétreint qui maintient le bras de caténaire.

## Partie 1 — Analyse du fonctionnement d’une rame de tramway Citadis 302

### Q1.1
#### Solution

Les acteurs principaux du DT1 sont **les passagers et le pilote**. Les acteurs secondaires non humains sont **les stations, les rails et le réseau électrique**. Les autres usagers des voies de circulation constituent un acteur secondaire humain.

La relation « include » signifie ici que l’autorisation de se déplacer suppose que la fonction d’arrêt soit disponible. La rame doit pouvoir s’arrêter si la circulation ou la sécurité l’exige.

### Q1.2
#### Solution

- **Environnement.** La traction électrique supprime les gaz d’échappement liés à la propulsion le long du trajet. Le DT3 souligne aussi le faible bruit, l’emprise réduite et les plantations qui accompagnent les aménagements.
- **Social.** La desserte est renforcée et le réseau de bus réorganisé. Les trottoirs élargis et les zones piétonnes améliorent le cadre de vie. Remplacer des trajets effectués au diesel réduit l’exposition locale à des fumées que le DT2 associe à un risque accru de cancer du poumon.
- **Économique.** Le chantier bénéficie au secteur des travaux publics. La mise en service doit faciliter les circulations et les échanges, améliorer l’image de la ville et stimuler l’activité dans les rues desservies (DT3).

### Q1.3
#### Solution

Le palier du DT4 commence à 14 s et se termine à 94 s. Sa durée $\Delta t$ vaut donc 80 s. Pour une puissance constante $P_{\mathrm{palier}}$, l’énergie fournie vaut

$$E_{\mathrm{palier}}=P_{\mathrm{palier}}\Delta t$$

Le produit de $214\ \mathrm{kW}$ par $80\ \mathrm{s}$ donne

$$\boxed{E_{\mathrm{palier}}=17\,120\ \mathrm{kJ}}$$

$$E_{\mathrm{palier}}\approx 4{,}76\ \mathrm{kWh}$$

### Q1.4
#### Solution

L’énergie récupérée au freinage est comptée négativement. Le bilan des trois phases du DT4 s’écrit

$$E_{\mathrm{trajet}}=E_{\mathrm{DEM}}+E_{\mathrm{palier}}+E_{\mathrm{FREIN}}$$

La somme algébrique en kilojoules est $5\,495+17\,120-1\,650$. On obtient

$$E_{\mathrm{trajet}}=20\,965\ \mathrm{kJ}$$

$$\boxed{E_{\mathrm{trajet}}\approx 5{,}82\ \mathrm{kWh}}$$

### Q1.5
#### Solution

Le tableau de la page 4 donne pour l’électricité produite en France en 2013 le facteur $f_{\mathrm{FR}}=0{,}069\ \mathrm{kg\,CO_2e/kWh}$. La masse d’équivalent CO₂ associée à l’électricité du trajet vaut

$$m_{\mathrm{CO_2e}}=E_{\mathrm{trajet}}f_{\mathrm{FR}}$$

Le produit de $5{,}82\ \mathrm{kWh}$ par ce facteur donne

$$\boxed{m_{\mathrm{CO_2e}}\approx 0{,}40\ \mathrm{kg\,CO_2e}}$$

### Q1.6
#### Solution

Le graphique de la page 4 donne, en grammes de CO₂ par kilomètre et par passager, environ 30 pour le métro, 100 pour le bus, 140 pour la voiture moyenne et 315 pour le 4 × 4 de luxe. Avec **53 g par kilomètre et par passager**, le tramway de Reims émet **moins que le bus et les deux types d’automobiles, et davantage que le métro**, dans cette comparaison en cycle urbain.

### Q1.7
#### Solution

Les liaisons de la chaîne d’énergie du DR1 se renseignent d’après le DT5 et les conversions du DT6.

| Liaison | Forme de l’énergie |
| --- | --- |
| Du réseau ERDF au transformateur HTB | Électrique alternative triphasée |
| Entre les deux transformateurs, puis du transformateur HTA au redresseur | Électrique alternative triphasée |
| Du redresseur aux onduleurs 1 et 2, par la ligne aérienne et le pantographe | **Électrique continue** |
| De chaque onduleur aux deux moteurs qu’il alimente | **Électrique alternative triphasée** |
| De chaque moteur à son réducteur | **Mécanique de rotation** |
| De chaque réducteur à l’essieu correspondant, puis aux roues | **Mécanique de rotation** |

### Q1.8
#### Solution

Sur le DR2, on place le point de fonctionnement demandé au croisement de la verticale d’abscisse **0,30** et de l’horizontale d’ordonnée **80 kN**. À cette abscisse, un moteur permet environ 25 kN et deux moteurs environ 50 kN. La courbe à quatre moteurs atteint environ 100 kN, au-dessus de l’effort demandé. **Parmi les configurations représentées, seuls quatre moteurs permettent le démarrage sans dépasser la limite d’adhérence.**

### Q1.9
#### Solution

À vitesse constante, l’effort moteur aux roues compense l’effort résistant $F_{\mathrm{opp}}$. La puissance mécanique totale aux roues vaut

$$P_{\mathrm{roues}}=F_{\mathrm{opp}}v$$

Chaque moteur délivre une puissance mécanique $P_m$ en amont d’un réducteur de rendement $\eta_R$. Pour les quatre chaînes identiques, on a

$$P_{\mathrm{roues}}=4\eta_R P_m$$

$$P_m=\frac{F_{\mathrm{opp}}v}{4\eta_R}$$

Avec $F_{\mathrm{opp}}=14{,}2\ \mathrm{kN}$ et $v\approx 10{,}56\ \mathrm{m/s}$, on obtient

$$\boxed{P_m\approx 44{,}1\ \mathrm{kW}}$$

### Q1.10
#### Solution

Le rendement du moteur est le rapport de sa puissance mécanique de sortie à sa puissance électrique absorbée $P_{\mathrm{élec},m}$.

$$\eta_m=\frac{P_m}{P_{\mathrm{élec},m}}$$

Pour une sortie de $44{,}1\ \mathrm{kW}$ et une entrée de $47{,}4\ \mathrm{kW}$, on obtient

$$\boxed{\eta_m\approx 93\ \%}$$

### Q1.11
#### Solution

Le moteur et le réducteur sont en série. La puissance de sortie du moteur est la puissance d’entrée du réducteur, d’où

$$\eta_{\mathrm{ensemble}}=\eta_m\eta_R$$

Le produit de $0{,}93$ par $0{,}85$ donne

$$\boxed{\eta_{\mathrm{ensemble}}\approx 79\ \%}$$

### Q1.12
#### Solution

Le schéma donne un rendement de 35 % pour la chaîne du bus, de l’énergie du gazole aux roues. La chaîne moteur-réducteur du tramway atteint environ 79 %, de l’énergie électrique absorbée par le moteur à l’énergie mécanique aux roues. **Le tramway présente environ 2,3 fois le rendement du bus sur les chaînes étudiées.**

### Q1.13
#### Solution

Le tableau du DT7 documente des températures allant de **−55 °C à +130 °C**. Ce sont les bornes des valeurs documentées au DT7.

### Q1.14
#### Solution

Dans le DT7, les codes des températures positives commencent par un bit de signe nul. **Pour une température positive, $D_{15}=0$.**

### Q1.15
#### Solution

Le bit de signe est nul. Les douze bits $D_{14}$ à $D_3$ donnent le nombre binaire $0011\,1010\,1100$. Les bits $D_2$ à $D_0$ sont réservés à l’état du capteur.

$$N=2^9+2^8+2^7+2^5+2^3+2^2$$

$$N=940$$

La température est le produit du code $N$ par le quantum $q$.

$$\theta=Nq$$

Avec $q=0{,}0625\ ^\circ\mathrm{C}$, on obtient

$$\boxed{\theta=58{,}75\ ^\circ\mathrm{C}}$$

### Q1.16
#### Solution

Sur le premier tracé du DR3, chaque case dure $T$. On trace le palier à $+V$ pour un 1 et à $-V$ pour un 0.

| Case | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bit | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 |
| Niveau | +V | +V | −V | +V | −V | −V | −V | +V | −V | +V |

### Q1.17
#### Solution

Chaque bit occupe $T=2\times 10^{-6}\ \mathrm{s}$. Le débit binaire $D_b$ est l’inverse de cette durée.

$$D_b=\frac{1}{T}$$

$$\boxed{D_b=500\,000\ \mathrm{bit\cdot s^{-1}}}$$

### Q1.18
#### Solution

Le signal de départ du second tracé du DR3 occupe les cases 1 à 21. On insère un **0 après le bit d’origine 7** (cinq 1 des cases 3 à 7), puis un **1 après le bit d’origine 14** (cinq 0 des cases 10 à 14).

**Trame à reporter** — 1 0 1 1 1 1 1 **0** 1 1 0 0 0 0 0 **1** 0 1 1 1 1 0 1

Les bits ajoutés, en gras, occupent les positions 8 et 16 de la trame de 23 bits. On trace les paliers hauts pour les 1 et les paliers bas pour les 0.

### Q1.19
#### Solution

Les cartes recueillent les mesures, dont la température acquise par le LM92, et les transmettent à la supervision par le bus CAN à **500 kbit/s**. La liaison différentielle atténue l’effet des perturbations communes aux deux fils. Les transitions introduites par le bourrage de bits facilitent la synchronisation. Une suite de plus de cinq bits identiques dans la partie soumise au bourrage signale une anomalie. **La solution permet de suivre les organes de la rame et contribue à la sûreté de la transmission.**

### Q1.20
#### Solution

Le Citadis 302 apporte une capacité de transport qui répond à la saturation de la ligne de bus H et accompagne le réaménagement de l’espace public. Le trajet type demande environ **5,82 kWh nets** grâce à la récupération au freinage. Les émissions de **53 g de CO₂ par kilomètre et par passager** sur le réseau étudié sont inférieures à celles du bus et des automobiles du graphique. Les quatre moteurs satisfont l’exigence d’adhérence au démarrage et la chaîne moteur-réducteur atteint environ **79 %** de rendement en régime étudié. Enfin, la supervision reçoit les mesures par le bus CAN et peut signaler des anomalies. **Les résultats répondent aux objectifs de service, d’efficacité énergétique et de surveillance étudiés dans la partie 1.**

## Partie 2 — Ligne de contact pour l’alimentation en énergie

### Q2.1
#### Solution

Le DT8 indique une portée de longueur $L=25\ \mathrm{m}$ et une masse linéique $\mu=1{,}52\ \mathrm{kg/m}$ pour la caténaire de tramway. Le produit $\mu L$ donne une masse de $38\ \mathrm{kg}$. Le poids de la caténaire sur une portée vaut

$$P_{\mathrm{cat}}=\mu Lg$$

Avec $g=9{,}81\ \mathrm{m/s^2}$, on obtient

$$\boxed{P_{\mathrm{cat}}\approx 373\ \mathrm{N}}$$

### Q2.2
#### Solution

Dans le modèle du DT9, la caténaire exerce en $D$ une force verticale de $373\ \mathrm{N}$ orientée vers le bas, suivant $-\vec y$. Cette force est appliquée en $D$, donc son moment en $D$ est nul. La colonne de gauche donne la résultante en newtons et celle de droite le moment en newtons-mètres.

$$\left\{\mathcal T_{\text{caténaire}\to 1}\right\}_D=\begin{pmatrix}0 & 0 \\ -373 & 0 \\ 0 & 0\end{pmatrix}_{R}$$

### Q2.3
#### Solution

Dans le modèle plan, le rétreint (2), de poids négligé, est soumis aux forces des pivots parfaits en $A$ et $C$. Le moment de la force en $A$ est nul au point où elle agit.

À l’équilibre, la force en $C$ doit donc aussi avoir un moment nul en $A$. Sa droite d’action passe par $A$. Les deux forces s’équilibrent et ont **pour support commun la droite $(AC)$**.

### Q2.4
#### Solution

Le bras est soumis à trois forces dans le plan. Leur point de concours $I$ est l’intersection de la verticale de $\vec P$ passant par $G$ et de $(AC)$. L’action $\vec B_{0\to 1}$ a donc pour support $(BI)$.

Sur le DR4, tracer depuis l’origine un vecteur $\vec P$ vertical descendant de $6{,}15\ \mathrm{cm}$ pour les $1\,230\ \mathrm{N}$ imposés.

Depuis sa pointe, tracer une parallèle à $(BI)$. Son intersection avec la parallèle à $(AC)$ passant par l’origine ferme le triangle. Le vecteur $\vec B_{0\to 1}$ monte vers la droite et $\vec C_{2\to 1}$ revient vers l’origine en montant vers la gauche.

À l’échelle de $200\ \mathrm{N/cm}$, on relève environ $9{,}0\ \mathrm{cm}$ en $B$ et $9{,}6\ \mathrm{cm}$ en $C$.

$$\boxed{\lVert\vec B_{0\to 1}\rVert\approx 1{,}8\ \mathrm{kN}}$$

$$\boxed{\lVert\vec C_{2\to 1}\rVert\approx 1{,}9\ \mathrm{kN}}$$

### Q2.5
#### Solution

L’action du rétreint sur le bras est dirigée de $C$ vers $A$. Par action-réaction, le bras tire le rétreint dans le sens opposé, de $A$ vers $C$.

Le fût exerce le long de $(AC)$ l’effort opposé à l’autre extrémité du rétreint. Ces deux forces tendent à écarter les extrémités. **La sollicitation est une traction axiale.**

### Q2.6
#### Solution

Le haut de l’échelle des contraintes équivalentes du DT9 indique $26\,257\,598\ \mathrm{N/m^2}$. En convertissant avec $1\ \mathrm{MPa}=10^6\ \mathrm{Pa}$, on obtient

$$\boxed{\sigma_{\max}\approx 26{,}26\ \mathrm{MPa}}$$

### Q2.7
#### Solution

La limite élastique $R_e$ indiquée au DT9 vaut $203{,}943\ \mathrm{MPa}$. Le coefficient de sécurité est le rapport de cette limite à la contrainte maximale.

$$s=\frac{R_e}{\sigma_{\max}}$$

Le quotient de $203{,}943$ par $26{,}257\,598$ donne

$$\boxed{s\approx 7{,}77}$$

### Q2.8
#### Solution

La limite élastique est environ 7,8 fois la contrainte maximale simulée. **Le rétreint est dimensionné avec une marge importante vis-à-vis de la plastification sous la charge étudiée.** Dans ce modèle statique, il peut maintenir le bras et la caténaire, ce qui contribue à la sécurité des usagers et à la continuité de l’alimentation.

## Bilan

Pour le trajet type, le bilan d’énergie combine les phases de traction et le freinage récupératif. La comparaison des modes de transport se fait à unité commune, en grammes de CO₂ par kilomètre et par passager. Le calcul de rendement suit les puissances de la chaîne en série. La surveillance repose sur une acquisition numérique suivie d’une transmission différentielle surveillée. Pour la caténaire, l’équilibre à trois forces fixe les efforts et la simulation permet de comparer la contrainte maximale à la limite élastique.
