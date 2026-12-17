# Bac technologique STI2D — 2023-ITEC - Bac à traille sur le Rhin 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4c9815e6d26dda865e454fb05b11e24cd75a44e0#diff-995d8e9102d635be1aab736427a53cb7982b127b8efeb57367cd0ad13a754439) |

## Présentation du sujet

Cet oral de contrôle de la session 2023 (2023-28-ITEC) porte sur le bac qui relie Seltz, sur la rive française du Rhin, à Plittersdorf, sur la rive allemande. L'épreuve dure 20 minutes après une heure de préparation.

Les enseignements communs abordent l'intérêt de la liaison, le principe de propulsion et le bilan électrique du bac. La partie spécifique ITEC estime l'effort hydrodynamique exercé par le courant et dimensionne le câble de retenue.

## Partie relative aux enseignements communs

### Q1

#### Solution

- **Sur le plan social**, le bac facilite les déplacements entre les deux rives pour le travail et les loisirs. Une traversée de trois minutes permet le passage de piétons, de cyclistes et de véhicules légers.
- **Sur le plan environnemental**, d'après la figure 5, le trajet de Seltz à Plittersdorf passe de 16 à 4,1 km, soit 11,9 km gagnés. Le trajet de Seltz à Rastatt passe de 18 à 9,3 km, soit 8,7 km gagnés. Cette réduction peut diminuer la consommation de carburant et les émissions routières associées.
- **Sur le plan économique**, la liaison facilite l'accès aux emplois, aux commerces et aux activités touristiques. Les parcours raccourcis peuvent aussi réduire les frais de déplacement.

### Q2

#### Solution

La propulsion utilise **l'énergie cinétique du courant du Rhin**. L'action de l'eau sur la coque inclinée par rapport au courant et sur les safrans produit une composante latérale qui fait traverser le bac. Le câble de retenue relie le bac à la traille et limite sa dérive vers l'aval.

Utiliser le courant supprime la consommation de gazole et les gaz d'échappement liés à une motorisation Diesel pour la traversée.

### Q3

#### Solution

Sur la figure 6 du DTR1, le bloc de la batterie de service indique **24 V** et **600 A·h**. L'énergie nominale s'obtient en multipliant la tension $U$ par la capacité $Q$.

$$
W_{\mathrm{nom}} = UQ
$$

$$
W_{\mathrm{nom}} = 24\times 600\,\mathrm{W}\cdot\mathrm{h}
$$

$$
\boxed{W_{\mathrm{nom}} = 14\,400\,\mathrm{W}\cdot\mathrm{h}}
$$

L'énergie nominale représente donc 14,4 kW·h. Pour la Q4, l'énoncé fixe l'énergie de calcul à 12 kW·h.

### Q4

#### Solution

À puissance consommée constante, l'autonomie de la batterie seule est le quotient de l'énergie disponible par la puissance.

$$
t_{\mathrm{aut}} = \frac{W_{\mathrm{BS}}}{P_{\mathrm{cons}}}
$$

$$
t_{\mathrm{aut}} = \frac{12}{2{,}36}\,\mathrm{h}
$$

La batterie de service seule assure une autonomie d'**environ 5 h 05 min** dans le scénario donné.

### Q5

#### Solution

Dans le tableau 1 du DTR2, à la colonne $1{,}85\,\mathrm{m}\cdot\mathrm{s}^{-1}$, la ligne « Puissance sur 2 roues » donne **506 W**.

### Q6

#### Solution

Les roues fonctionnent pendant les 100 traversées simples de trois minutes, soit 300 minutes.

$$
\boxed{t_{\mathrm{prod}} = 5\,\mathrm{h}}
$$

L'énoncé fixe la puissance de production à 500 W, soit 0,500 kW. L'énergie produite sur la journée vaut donc

$$
W_{\mathrm{RA}} = P_{\mathrm{RA}}t_{\mathrm{prod}}
$$

$$
W_{\mathrm{RA}} = 0{,}500\times 5\,\mathrm{kW}\cdot\mathrm{h}
$$

$$
\boxed{W_{\mathrm{RA}} = 2{,}5\,\mathrm{kW}\cdot\mathrm{h}}
$$

Cet apport représente environ 21 % de l'énergie de 12 kW·h retenue en Q4. **Les roues à aubes réduisent le prélèvement d'énergie sur la batterie pendant les traversées et améliorent l'autonomie.**

## Partie relative à l'enseignement spécifique

### Q7

#### Solution

Sur la figure 8 du DTR3, on projette le point repéré $25^\circ$ sur la courbe épaisse vers l'axe horizontal gradué en $C_t$. On lit le coefficient de traînée sans unité

$$
\boxed{C_t \approx 0{,}40}
$$

### Q8

#### Solution

D'après le DTR4, la force de traînée vaut

$$
F_t = \frac{1}{2}\rho S C_t V^2
$$

$$
F_t \approx \frac{1}{2}\times 1000\times 2{,}59\times 0{,}40\times 2{,}6^2\,\mathrm{N}
$$

$$
\boxed{F_t \approx 3\,500\,\mathrm{N}}
$$

Le tableau 2 du DTR5 donne **$Ra_{\mathrm{TOTAL}} = 3\,814\,\mathrm{N}$** dans la colonne de $2{,}6\,\mathrm{m}\cdot\mathrm{s}^{-1}$. L'effort calculé est inférieur d'environ 310 N, soit environ 8 % de la valeur du tableau. L'énoncé impose un effort de 3 900 N pour la suite.

### Q9

#### Solution

Le câble de retenue est sollicité en **traction**. La résistance pratique de l'acier est

$$
R_{pe} = \frac{R_e}{s}
$$

$$
\boxed{R_{pe} = 36\,\mathrm{MPa}}
$$

La contrainte de traction doit vérifier $\sigma \le R_{pe}$. Avec une traction de 3 900 N et $1\,\mathrm{MPa}$ valant $1\,\mathrm{N}\cdot\mathrm{mm}^{-2}$, la section minimale vaut

$$
S_{\min} = \frac{F}{R_{pe}}
$$

$$
S_{\min} = \frac{3\,900}{36}\,\mathrm{mm}^2
$$

$$
\boxed{S_{\min} \approx 108{,}3\,\mathrm{mm}^2}
$$

Le modèle utilise une section circulaire de surface $\pi d^2/4$. On en déduit le diamètre minimal.

$$
d_{\min} = \sqrt{\frac{4S_{\min}}{\pi}}
$$

$$
\boxed{d_{\min} \approx 11{,}74\,\mathrm{mm}}
$$

Le plus petit diamètre disponible satisfaisant ce seuil est **12 mm, référence PGE180** dans le DTR6. Pour vérifier ce choix, on calcule la contrainte à ce diamètre.

$$
\sigma_{12} = \frac{3\,900}{\pi (12/2)^2}\,\mathrm{MPa}
$$

La contrainte vaut environ 34,5 MPa, ce qui respecte la limite de 36 MPa.

### Q10

#### Solution

**Le courant du Rhin assure l'autonomie de la propulsion lorsque les conditions de courant permettent la traversée.** Pour l'électricité de bord, les roues à aubes et les panneaux photovoltaïques alimentent les batteries. La nuit, l'apport solaire est nul. Dans le scénario hivernal, les 500 W des roues en fonctionnement couvrent une partie des 2,36 kW demandés et la batterie fournit le complément. À quai, une recharge par câble ou par induction peut compléter la production embarquée. **L'autonomie électrique est donc limitée et dépend des apports disponibles et de la consommation.**

## Bilan

La batterie seule fournit environ 5 h 05 min de service au régime défavorable retenu. Les roues à aubes apportent 2,5 kW·h sur la journée de référence. L'effort de 3 900 N fixé pour le dimensionnement conduit, avec le coefficient de sécurité imposé, au câble de 12 mm du catalogue.
