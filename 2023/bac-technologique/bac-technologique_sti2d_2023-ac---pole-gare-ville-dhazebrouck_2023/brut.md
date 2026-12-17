# Bac technologique STI2D — 2023-AC - Pôle Gare de la ville d’Hazebrouck 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4f5900bf5865847c7b28fd0169f1b49134442b57#diff-91625ba366e147f988454f6dcce824fcfb9f2581c0fa8fe63d5f4f43f9f9483f) |

## Présentation du sujet

Cet oral de contrôle d’architecture et construction porte sur la rénovation du pôle gare d’Hazebrouck. La partie commune étudie le développement durable et la production des ombrières photovoltaïques du parking silo. La partie spécifique vérifie les charges sur la passerelle et le dimensionnement de ses haubans. L’épreuve prévoit une heure de préparation et vingt minutes d’interrogation, dont dix minutes d’exposé.

## Partie relative aux enseignements communs

### Q1

#### Solution

Les trois piliers du développement durable sont **environnemental, social et économique**.

- **Environnemental** — Les ombrières du parking produisent de l’électricité solaire et l’aménagement vise à favoriser le train et les mobilités actives.
- **Social** — La passerelle et ses ascenseurs facilitent l’accès direct aux quais aux personnes à mobilité réduite.
- **Économique** — La connexion entre le train, les bus et le parking améliore l’accessibilité du territoire, ce qui contribue à l’objectif de redynamisation économique locale.

### Q2

#### Solution

Les panneaux sont inclinés à $15^\circ$ d’après la figure 5 du DTR1. Pour cette inclinaison, la ligne « Moyenne » du tableau 1 du DTR2 donne l’irradiation journalière moyenne $H_j$.

$$
\boxed{H_j = 3{,}07\,\mathrm{kWh\cdot m^{-2}\cdot j^{-1}}}
$$

La figure 6 du DTR1 montre quatre bandes d’ombrières de longueur $L$ égale à 120 m et de largeur $\ell$ égale à 6,8 m. La figure 5 cote cette largeur dans le plan des panneaux. Pour $n$ bandes, la surface totale vaut

$$
A_{\mathrm{pv}} = nL\ell
$$

Le produit $4\times120\times6{,}8$ donne

$$
\boxed{A_{\mathrm{pv}} = 3\,264\,\mathrm{m^2}}
$$

Pour une année de $N_j$ jours, l’énergie solaire incidente récupérable par l’installation vaut

$$
E_{\mathrm{sol}} = H_j A_{\mathrm{pv}} N_j
$$

Avec $N_j$ égal à 365, le produit $3{,}07\times3\,264\times365$ donne

$$
\boxed{E_{\mathrm{sol}}\simeq 3{,}66\times10^6\,\mathrm{kWh}}
$$

### Q3

#### Solution

**Le rendement est la part de l’énergie solaire reçue par les panneaux que ceux-ci convertissent en énergie électrique.** Sur une même durée, il vaut

$$
\eta = \frac{E_{\mathrm{el}}}{E_{\mathrm{sol}}}
$$

On en déduit

$$
E_{\mathrm{el}} = \eta E_{\mathrm{sol}}
$$

Avec les 3 700 000 kWh par an imposés pour cette question et un rendement de 19,1 %, le calcul est $0{,}191\times3\,700\,000$. On obtient

$$
\boxed{E_{\mathrm{el}} = 706\,700\,\mathrm{kWh}}
$$

L’installation produit donc **environ 707 000 kWh d’électricité par an**.

### Q4

#### Solution

On divise la production électrique annuelle $E_{\mathrm{el}}$ par la consommation électrique annuelle moyenne $E_{\mathrm{foyer}}$ d’un foyer.

$$
N_{\mathrm{eq}} = \frac{E_{\mathrm{el}}}{E_{\mathrm{foyer}}}
$$

Le quotient de 707 000 kWh par 4 700 kWh donne

$$
N_{\mathrm{eq}}\simeq 150{,}43
$$

L’installation couvre donc l’équivalent de la consommation annuelle moyenne de **150 foyers entiers**. L’exigence « Énergie produite » du DTR3 fixe un minimum de 120 foyers. **L’exigence est satisfaite.**

## Partie relative à l'enseignement spécifique

### Q5

#### Solution

La masse $m$ de la travée est la somme des masses du tablier, des quatorze arches lumineuses et des 150 mètres linéaires de garde-corps. Avec les données du tableau 2 du DTR4, on obtient en kilogrammes

$$
m = 180\,000 + 14\times180 + 150\times15
$$

$$
\boxed{m = 184\,770\,\mathrm{kg}}
$$

La charge permanente est le poids de la travée.

$$
G = mg
$$

Avec $g$ égal à $9{,}81\,\mathrm{N\cdot kg^{-1}}$, le produit donne 1 812 593,7 N, soit

$$
\boxed{G\simeq 1\,813\,\mathrm{kN}}
$$

### Q6

#### Solution

Le tableau 3 du DTR5 classe les passerelles en catégorie C5, celle des espaces susceptibles d’accueillir des foules importantes.

$$
\boxed{q_k = 5\,\mathrm{kN\cdot m^{-2}}}
$$

La surface chargée est le produit de la portée de 75 m par la largeur de 3,5 m du DTR4, soit 262,5 m². Avec cette surface $A_{\mathrm{tr}}$, la charge d’exploitation totale vaut

$$
Q = q_k A_{\mathrm{tr}}
$$

$$
\boxed{Q = 1\,312{,}5\,\mathrm{kN}}
$$

### Q7

#### Solution

La charge globale $F_{\mathrm{ELU}}$ de 4 700 kN se répartit uniformément entre les $n_{\mathrm{h}}$ haubans. Le DTR4 en indique 24. L’effort de traction repris par un hauban vaut

$$
F = \frac{F_{\mathrm{ELU}}}{n_{\mathrm{h}}}
$$

$$
\boxed{F\simeq 195{,}8\,\mathrm{kN}}
$$

Le tableau 4 du DTR6 donne un diamètre $d$ de 29,2 mm pour la référence M30. Sa section circulaire vaut

$$
S = \frac{\pi d^2}{4}
$$

$$
S\simeq 669{,}7\,\mathrm{mm^2}
$$

En exprimant $F$ en newtons, on calcule

$$
\sigma = \frac{F}{S}
$$

$$
\boxed{\sigma\simeq 292{,}4\,\mathrm{MPa}}
$$

Avec l’effort arrondi à 196 kN, on retrouve environ **293 MPa**, valeur retenue par le sujet pour la vérification suivante.

### Q8

#### Solution

**La limite élastique est la contrainte au-delà de laquelle une déformation permanente apparaît.** Dans le domaine élastique, le hauban retrouve sa forme initiale quand on retire l’effort.

Le tableau 5 du DTR6 indique une limite élastique de 520 MPa pour l’acier inoxydable S520. À l’ELU, la contrainte maximale donnée est inférieure à cette limite.

$$
293\,\mathrm{MPa} < 520\,\mathrm{MPa}
$$

**Le dimensionnement des haubans satisfait le critère de résistance à l’ELU étudié.**

### Q9

#### Solution

À l’ELS, sous la charge globale de 3 300 kN, le maximum de déplacement lu sur la légende de la figure 10 du DTR7 donne l’allongement du hauban le plus long.

$$
\boxed{\Delta L_{\max} = 9{,}235\,\mathrm{mm}}
$$

L’exigence « Allongement haubans » du DTR3 limite l’allongement à 0,1 % de la longueur initiale $L_0$. Pour le hauban de 9,8 m, soit 9 800 mm, la valeur admissible est donnée par

$$
\Delta L_{\mathrm{adm}} = 0{,}001 L_0
$$

$$
\Delta L_{\mathrm{adm}} = 9{,}8\,\mathrm{mm}
$$

Comme l’allongement simulé de 9,235 mm est inférieur à 9,8 mm, **l’exigence d’allongement est satisfaite à l’ELS**.

### Q10

#### Solution

**La rénovation améliore l’accès au train et encourage les mobilités actives**, notamment grâce à la passerelle accessible aux personnes à mobilité réduite. En reliant les différents modes de transport, elle sert l’objectif de redynamisation du territoire. Les ombrières valorisent la toiture du parking en produisant l’équivalent de la consommation électrique annuelle de 150 foyers, au-delà du minimum fixé.

**Les haubans M30 en acier S520 conviennent au regard des deux critères vérifiés.** À l’ELU, la contrainte reste inférieure à la limite élastique. À l’ELS, l’allongement du hauban le plus long reste inférieur à la valeur admissible.

## Bilan

Les deux études ramènent les données du dossier à l’échelle de l’exigence. L’irradiation par mètre carré devient un bilan annuel pour toute l’installation. La charge de la travée est ramenée à l’effort dans un hauban pour la vérification de résistance, complétée par le contrôle de l’allongement en service.
