# Bac technologique STI2D — Corrigé — Enseignements technologiques transversaux - Bac STI2D - Polynésie - Juin 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2018/bac-technologique/bac-technologique_sti2d_corrige-enseignements-technologiques-transversaux---bac-sti2d---polynesie---juin-2018_2018/brut.md) |

## Présentation du sujet

L’épreuve 18ET2D dure quatre heures, avec calculatrice autorisée. La première partie étudie l’autonomie du Solar Impulse 2, sa propulsion, la charge de ses batteries et l’allègement de son fuselage. La seconde, indépendante, vérifie la masse du hangar gonflable et la résistance de ses câbles anti-soulèvement.

## Partie 1 — Comment rendre un avion autonome en énergie sur une distance illimitée par bonnes conditions météorologiques ?

### Q1.1

#### Solution


La première colonne du DR1 se complète ainsi d’après le DT1.

| Ligne | Critère | Exigence |
| --- | --- | --- |
| 1 | Empreinte de CO₂ en utilisation | 0 kg de CO₂ par kilomètre |
| 4 | Autonomie énergétique en vol | Vol indéfini en bonnes conditions météorologiques |
| 5 | Masse de l’avion | Masse totale inférieure à 2 500 kg |

### Q1.2

#### Solution


Les émissions du DT2 sont de 0,33, 0,12, 0,05 et 0 kg de CO₂ par kilomètre dans l’ordre du tableau. Les portées des trois premiers appareils sont respectivement de 2 250, 160 et 30 km. Celle du Solar Impulse 2 est illimitée en bonnes conditions météorologiques. Le Diamond fonctionne au gazole et seuls les panneaux du Solar Impulse 2 permettent la recharge en vol. Les quatre masses, respectivement 2 000, 1 300, 300 et 2 300 kg, satisfont l’exigence.

| Critère du DR1 | Diamond DA42–VI | X-57 de la NASA | Ehang 184 | Solar Impulse 2 |
| --- | ---: | ---: | ---: | ---: |
| Empreinte de CO₂ en utilisation | −1 | −1 | −1 | +1 |
| 9 000 km sans atterrissage | −1 | −1 | −1 | +1 |
| Indépendance vis-à-vis des carburants fossiles | −1 | +1 | +1 | +1 |
| Autonomie énergétique en vol | −1 | −1 | −1 | +1 |
| Limitation de masse | +1 | +1 | +1 | +1 |
| **Total** | **−3** | **−1** | **−1** | **+5** |

### Q1.3

#### Solution


**Le Solar Impulse 2 est le seul appareil à satisfaire les cinq critères**, avec cinq notes positives.

### Q1.4

#### Solution


Le jour, la production solaire permet de monter de 5 000 à 10 000 m tout en rechargeant les batteries. L’altitude acquise permet ensuite de planer environ quatre heures en début de nuit. En descendant vers 5 000 m, l’avion vole avec ses moteurs au ralenti. **Le vol plané réduit l’énergie prélevée sur les batteries et donc la capacité de batteries à embarquer.**

### Q1.5

#### Solution


Avec la puissance solaire moyenne surfacique $p_s$, la surface $S$, la durée diurne $t_j$ et le rendement $\eta_{\mathrm{cel}}$, on obtient

$$E_{\mathrm{cel}}=p_s S t_j\eta_{\mathrm{cel}}$$

$$E_{\mathrm{cel}}=520\times269{,}5\times12\times0{,}227\ \mathrm{W\cdot h}$$

$$\boxed{E_{\mathrm{cel}}\simeq381{,}7\ \mathrm{kW\cdot h}}$$

La capacité énergétique totale est le produit de la masse des batteries par leur énergie massique $e_m$.

$$C_{\mathrm{bat}}=m_{\mathrm{bat}}e_m$$

$$C_{\mathrm{bat}}=633\times260\ \mathrm{W\cdot h}$$

$$\boxed{C_{\mathrm{bat}}\simeq164{,}6\ \mathrm{kW\cdot h}}$$

### Q1.6

#### Solution


$$E_{\mathrm{c,j}}=\overline P_{\mathrm{j}}t_{\mathrm{j}}$$

$$E_{\mathrm{c,j}}=12{,}88\times12\ \mathrm{kW\cdot h}$$

$$E_{\mathrm{c,j}}=154{,}56\ \mathrm{kW\cdot h}$$

$$E_{\mathrm{c,j}}+C_{\mathrm{bat}}=319{,}14\ \mathrm{kW\cdot h}$$

Cette demande est inférieure aux 381,74 kW·h produits. **La production diurne suffit au vol et à une recharge complète, même en supposant les batteries initialement vides.**

### Q1.7

#### Solution


$$E_{\mathrm{c,n}}=\overline P_{\mathrm{n}}t_{\mathrm{n}}$$

$$E_{\mathrm{c,n}}=9{,}2\times12\ \mathrm{kW\cdot h}$$

$$\boxed{E_{\mathrm{c,n}}=110{,}4\ \mathrm{kW\cdot h}}$$

La capacité de 164,58 kW·h couvre cette dépense. Il reste 54,18 kW·h à l’aube si les batteries étaient pleines au début de la nuit. Le taux de charge restant vaut

$$\boxed{\frac{C_{\mathrm{bat}}-E_{\mathrm{c,n}}}{C_{\mathrm{bat}}}\simeq 32{,}9\,\%}$$

### Q1.8

#### Solution


**Le cycle journalier peut se répéter en conditions météorologiques favorables.** Le jour, les cellules alimentent les moteurs et rechargent les batteries. La nuit, les batteries suffisent à alimenter l’avion. La descente planée diminue la dépense nocturne et la capacité de stockage requise.

### Q1.9

#### Solution


Sur le DT5, le sommet de la courbe correspond à $\gamma\simeq0{,}05$ et $\eta_{\mathrm h}\simeq0{,}80$. Le DT1 fixe $V_a=70$ km·h⁻¹ et $d=3{,}50$ m. Avec $V_a$ en km·h⁻¹, $d$ en mètres et $N_{\mathrm h}$ en tr·min⁻¹, comme le prévoit la relation de l’énoncé, on obtient

$$N_{\mathrm h}=\frac{V_a}{d\gamma}$$

$$N_{\mathrm h}\simeq\frac{70}{3{,}50\times0{,}05}\ \mathrm{tr\cdot min^{-1}}$$

$$\boxed{N_{\mathrm h}\simeq400\ \mathrm{tr\cdot min^{-1}}}$$

Le rendement maximal associé est **d’environ 80 %**.

### Q1.10

#### Solution


$$i_{\mathrm{idéal}}=\frac{N_{\mathrm{m,opt}}}{N_{\mathrm{h,opt}}}$$

$$i_{\mathrm{idéal}}=\frac{4\,000}{400}$$

Le rapport idéal est de 10:1. Le rapport disponible le plus proche est 9:1, celui du **DHE008-9**. Pour 4 000 tr·min⁻¹ en entrée, il donne environ 444 tr·min⁻¹ à l’hélice. Les deux vitesses restent sous les limites catalogue respectives de 5 000 et 555,5 tr·min⁻¹.

### Q1.11

#### Solution


Le rendement global est le produit des quatre rendements successifs.

$$\eta_{\mathrm{global}}=\eta_{\mathrm{contrôleur}}\eta_{\mathrm{moteur}}\eta_{\mathrm{réducteur}}\eta_{\mathrm{h}}$$

$$\eta_{\mathrm{global}}=0{,}99\times0{,}91\times0{,}92\times0{,}80$$

$$\boxed{\eta_{\mathrm{global}}\simeq 0{,}663}$$

Avec les rendements retenus dans le bilan, la valeur obtenue dépasse la valeur recherchée de 0,65 d’environ 1,3 point de pourcentage.

### Q1.12

#### Solution


**Au rendement de référence, la chaîne atteint 66,3 %, ce qui satisfait l’exigence de 65 %.** Ce calcul suppose le rendement maximal de l’hélice. Avec le réducteur 9:1 et le moteur à 4 000 tr·min⁻¹, l’hélice tourne vers 444 tr·min⁻¹. Le DT5 indique alors un rendement d’hélice d’environ 0,78, soit un rendement global d’environ 64,6 %, juste sous le seuil. La conformité n’est donc pas démontrée à ce régime. Pour la garantir, il faut améliorer le rendement de chaque composant (contrôleur, moteur, réducteur, hélice) et adapter leurs vitesses de rotation.

### Q1.13

#### Solution


En série, les tensions à vide s’additionnent et le courant de court-circuit reste celui d’un élément identique. En parallèle, la tension à vide commune est conservée et les courants de court-circuit s’additionnent.

| Assemblage du DR2 | Tension à vide | Courant de court-circuit |
| --- | --- | --- |
| Module, 36 cellules en série | $V_{\mathrm{MOC}}=36\times0{,}6\ \mathrm V$, soit **21,6 V** | $I_{\mathrm{MCC}}=7{,}64\ \mathrm A$ |
| Chaîne (string), 29 modules en série | $V_{\mathrm{SOC}}=29\times21{,}6\ \mathrm V$, soit **626,4 V** | $I_{\mathrm{SCC}}=7{,}64\ \mathrm A$ |
| Panneau, 2 chaînes en parallèle | $V_{\mathrm{POC}}=626{,}4\ \mathrm V$ | $I_{\mathrm{PCC}}=2\times7{,}64\ \mathrm A$, soit **15,28 A** |

### Q1.14

#### Solution


Sur le DR3, tracer la verticale d’abscisse 304,5 V. Depuis son intersection avec la caractéristique du panneau, projeter horizontalement sur l’axe des courants. On lit **environ 15 A**.

$$P_{\mathrm{bat}}=U_{\mathrm{bat}}I_{\mathrm{bat}}$$

$$P_{\mathrm{bat}}\simeq 304{,}5\times15\ \mathrm W$$

$$\boxed{P_{\mathrm{bat}}\simeq4{,}57\ \mathrm{kW}}$$

### Q1.15

#### Solution


Le branchement direct impose au panneau la tension du pack, soit 304,5 V au point étudié. Le panneau fournit alors environ 4,57 kW sur les 6,96 kW qu’il pourrait délivrer au point de puissance maximale. **Environ un tiers de la puissance disponible à ce point de comparaison reste inexploité**, ce qui pénalise la recharge et réduit la marge d’autonomie.

### Q1.16

#### Solution


Sur le DR3, projeter le point repéré $P_{\mathrm{MPP}}$ sur les deux axes de la caractéristique. Le module MPPT doit faire fonctionner le panneau à une **tension voisine de 500 V** et à un **courant voisin de 13,9 A** dans les conditions du graphique. La puissance maximale indiquée est **6,96 kW**.

### Q1.17

#### Solution


Intercalé entre le panneau et le pack, le MPPT ajuste le point de fonctionnement côté panneau pour extraire la puissance maximale disponible et améliorer le transfert vers les batteries. **Quand l’ensoleillement change, le module suit le déplacement du maximum**, par exemple au passage d’une zone nuageuse.

### Q1.18

#### Solution


Le DT1 fixe une limite égale au deux-centième de la longueur de la partie du fuselage étudiée.

$$\delta_{\mathrm{adm}}=\frac{L}{200}$$

$$\delta_{\mathrm{adm}}=\frac{13{,}3}{200}\ \mathrm m$$

$$\boxed{\delta_{\mathrm{adm}}\simeq0{,}067\ \mathrm m}$$

### Q1.19

#### Solution


On repère sur le DT8 les droites d’indice $E/\rho$ constant et on cherche celle d’indice le plus élevé atteignant les matériaux repérés. Le meilleur compromis se trouve dans le domaine des **composites renforcés de fibres de carbone**. Le matériau retenu est le **carbone HR**.

### Q1.20

#### Solution


Le DT7 fournit les résultats suivants pour les deux structures en carbone HR.

| Géométrie | Déplacement maximal de l’empennage | Masse |
| --- | ---: | ---: |
| Tube | 0,062 m | 246,3 kg |
| Treillis | 0,062 m | 101,6 kg |

Les deux flèches sont identiques et inférieures à la limite de 0,0665 m. **Le treillis est le plus performant** pour les critères étudiés, avec une masse inférieure de 144,7 kg.

### Q1.21

#### Solution


Le treillis conserve la même flèche sous le chargement simulé, pour une masse qui représente environ 41 % de celle du tube. **La structure en treillis réduit donc la masse d’environ 59 % à déplacement maximal identique** dans la comparaison du DT7.

## Partie 2 — Comment abriter le Solar Impulse 2 entre les étapes ?

### Q2.1

#### Solution


La surface extérieure courbe est le produit du demi-périmètre extérieur par la largeur du module. Le DT9 donne un diamètre extérieur $D$ de 22 m et une largeur $b$ de 8,5 m.

$$S_{\mathrm{ext}}=\frac{\pi D b}{2}$$

$$S_{\mathrm{ext}}\simeq 293{,}74\ \mathrm{m^2}$$

La masse surfacique $\mu$ vaut 0,9 kg·m⁻² et la soufflerie a une masse de 52 kg.

$$m_{\mathrm{mod}}=\mu S_{\mathrm{ext}}+m_{\mathrm{soufflerie}}$$

$$m_{\mathrm{mod}}\simeq 316{,}4\ \mathrm{kg}$$

Avec l’approximation $g\simeq10\ \mathrm{N\cdot kg^{-1}}$, le poids est

$$P_{\mathrm{mod}}=m_{\mathrm{mod}}g$$

$$\boxed{P_{\mathrm{mod}}\simeq3{,}16\ \mathrm{kN}}$$

### Q2.2

#### Solution


Le hangar comporte six demi-cylindres, deux quarts de sphère et un module central.

$$m_{\mathrm{hangar}}=6m_{\mathrm{mod}}+2m_{\mathrm{quart}}+m_{\mathrm{central}}$$

$$m_{\mathrm{hangar}}\simeq (6\times316{,}4+2\times394+655)\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{hangar}}\simeq3{,}34\ \mathrm t}$$

Masse des câbles négligée, **le seuil de 3,5 t est respecté**.

### Q2.3

#### Solution


$$V=\frac{100}{3{,}6}\ \mathrm{m\cdot s^{-1}}$$

$$V\simeq27{,}78\ \mathrm{m\cdot s^{-1}}$$

Dans le plan vertical du DT10, la projection est un rectangle de hauteur $D/2$ et de largeur $b$.

$$S=\frac D2b$$

$$S=93{,}5\ \mathrm{m^2}$$

À 10 °C, le DT10 donne $\rho\simeq1{,}25\ \mathrm{kg\cdot m^{-3}}$. Avec $C_x=1$, on obtient

$$F_{Vx}=\frac12\rho S C_x V^2$$

$$F_{Vx}\simeq \frac12\times1{,}25\times93{,}5\times1\times\left(\frac{100}{3{,}6}\right)^2\ \mathrm N$$

$$\boxed{F_{Vx}\simeq45{,}09\ \mathrm{kN}}$$

### Q2.4

#### Solution


En limite de basculement, l’action en A est nulle. Le module est soumis aux trois forces appliquées en G, B et C. À l’équilibre, leurs supports sont concourants. Sur le DR4, repérer le point $J$ où le support de la résultante en G rencontre celui de l’action des câbles en C. La réaction en B a pour support **la droite $(BJ)$**.

Tracer le vecteur de la résultante imposée, de longueur 4,52 cm à l’échelle 1 cm pour 10 kN. Depuis sa pointe, tracer une parallèle au support de l’action des câbles et, depuis son origine, une parallèle à $(BJ)$. Fermer le triangle des forces. Les côtés associés aux forces en B et C mesurent environ 4,32 et 1,01 cm. Le vecteur en B est orienté vers le haut et la gauche sur le DR4. Celui en C est orienté vers l’ancrage.

| Case du DR4 | Valeur |
| --- | --- |
| $F_B$ | **43,2 kN** |
| $F_C$ | **10,1 kN** |
| État des câbles | **Tendus** |

### Q2.5

#### Solution


La force totale en C se partage entre trois câbles. Pour le câble EIE180, la section résistante d’acier vaut $A_s=7{,}60\ \mathrm{mm^2}$.

$$\sigma=\frac{F_C}{3A_s}$$

$$\sigma\simeq\frac{10\,100}{3\times7{,}60}\ \mathrm{N\cdot mm^{-2}}$$

$$\boxed{\sigma\simeq443\ \mathrm{MPa}}$$

Avec la limite élastique $R_e$ de 1 560 MPa, le coefficient de sécurité vaut

$$s=\frac{R_e}{\sigma}$$

$$\boxed{s\simeq3{,}52}$$

**Les câbles satisfont la vérification en traction vis-à-vis de la limite élastique.**

### Q2.6

#### Solution


Avec une masse d’environ 3,34 t dans le modèle retenu, le hangar satisfait l’exigence de masse liée au transport. Sous le vent latéral de 100 km·h⁻¹ étudié, les trois câbles sollicités travaillent en traction avec un coefficient de sécurité de 3,52. **Le dispositif anti-soulèvement satisfait la vérification pour le cas de charge étudié.**

## Bilan

Le bilan d’énergie établit l’autonomie de l’avion pour le cycle météorologique étudié. Le MPPT améliore la recharge et le fuselage en treillis réduit la masse à flèche égale. Le hangar reste sous 3,5 t et ses câbles anti-soulèvement satisfont la vérification en traction du sujet.
