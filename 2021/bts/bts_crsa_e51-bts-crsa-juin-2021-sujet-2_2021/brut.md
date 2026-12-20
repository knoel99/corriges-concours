# BTS CRSA — e51 bts crsa juin — 2021 sujet 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5558b5e3f667e968bd555761ed116f595c2454db#diff-e884ddffeaec9f07d6188abf3cfbb36611734213facf2fbd9bae95a674d1a310) |

## Présentation du sujet

L'épreuve E51 « Conception détaillée d'une chaîne fonctionnelle » dure quatre heures, coefficient 3. Elle porte sur l'unité de conditionnement de la savonnerie des Iscles. Le robot transfère les savons en rangées de sept ou de cinq, selon le format, dans des caisses en bois. Le système prélève aussi des savons pour le contrôle qualité.

Les 18 questions couvrent le préhenseur à ventouses, le convoyeur de caisses à accumulation sans pression, le dépileur des boîtes échantillons et l'alimentation pneumatique. Les questions 14 et 18 se traitent sur les documents réponses.

## Partie 1 — Étude du préhenseur à ventouses

### Q1

#### Solution

On assimile chaque savon à un pavé de dimensions $L$, $l$ et $h$. Sa masse vaut

$$m=\rho Llh$$

Avec les longueurs en mètres et la masse volumique de $960\,\mathrm{kg/m^3}$, on trouve

$$\boxed{m_A=60{,}96\,\mathrm{g}}$$

$$\boxed{m_B\simeq37{,}86\,\mathrm{g}}$$

**Le savon A est le plus défavorable**, car sa masse unitaire est la plus élevée.

### Q2

#### Solution

Sur la première rampe, la vitesse passe de zéro à $V_{\max}$ en $\Delta t=0{,}4\,\mathrm{s}$. L'accélération est constante et vaut

$$a_1=\frac{V_{\max}}{\Delta t}$$

En prenant pour $V_{\max}$ les $50\,\mathrm{mm/s}$ de la ligne « Limite de vitesse » de la ressource 1, on obtient

$$\boxed{a_1=125\,\mathrm{mm/s^2}}$$

Cette limite est celle de la fonction de sécurité du fournisseur, que l'énoncé désigne comme vitesse limite ; la colonne de ces valeurs porte l'en-tête « Tolérance ». La vitesse nominale du TCP ($1\,\mathrm{m/s}$) n'est donc pas celle retenue. Le sujet impose ensuite $130\,\mathrm{mm/s^2}$, valeur légèrement supérieure à ce résultat.

### Q3

#### Solution

La ventouse est horizontale pendant tout le transfert. Les déplacements verticaux relèvent du **cas 1** et la translation latérale du **cas 2** de la ressource 2. On utilise $m=0{,}070\,\mathrm{kg}$, $a=0{,}130\,\mathrm{m/s^2}$, $\mu=0{,}3$ et $S=2$.

$$F_{\mathrm{TH},1}=m(g+a)S$$

$$\boxed{F_{\mathrm{TH},1}\simeq1{,}392\,\mathrm{N}}$$

$$F_{\mathrm{TH},2}=m\left(g+\frac{a}{\mu}\right)S$$

$$\boxed{F_{\mathrm{TH},2}\simeq1{,}434\,\mathrm{N}}$$

Le cas 2 est dimensionnant. Chaque savon est pris par une seule ventouse, donc

$$F_{\mathrm S}=\frac{F_{\mathrm{TH},2}}{1}$$

$$\boxed{F_{\mathrm S}\simeq1{,}43\,\mathrm{N}\ \text{par ventouse}}$$

### Q4

#### Solution

Dans la colonne « Force d'aspiration » de la ressource 3, la FSGA 14 fournit $1{,}20\,\mathrm{N}$ et la FSGA 16 fournit $2{,}30\,\mathrm{N}$. **Le premier diamètre satisfaisant le besoin de la Q3 est 16 mm**, soit la **FSGA 16**.

### Q5

#### Solution

Le grand couvercle a une masse $m_C$ de $624{,}61\,\mathrm{g}$ (page 7). Avec les formules de la Q3, l'effort du cas vertical est de $12{,}42\,\mathrm{N}$. Le cas horizontal reste dimensionnant.

$$F_{\mathrm{TH},2}=m_C\left(g+\frac{a}{\mu}\right)S$$

$$F_{\mathrm{TH},2}\simeq12{,}80\,\mathrm{N}$$

La force d'aspiration totale des sept ventouses est

$$F_{\mathrm{disponible}}=7F_{\mathrm{ventouse}}$$

$$F_{\mathrm{disponible}}=16{,}1\,\mathrm{N}$$

**Le préhenseur peut manipuler le grand couvercle** selon le modèle de l'énoncé. La force disponible dépasse les $12{,}80\,\mathrm{N}$ nécessaires dans le cas le plus défavorable.

## Partie 2 — Étude du convoyeur de caisses

### Q6

#### Solution

Les points d'arrêt de deux zones successives sont séparés de $ZL=0{,}540\,\mathrm{m}$. Sur la durée $T=3\,\mathrm{s}$, le transfert comporte deux rampes de $0{,}5\,\mathrm{s}$ et un palier à $V_c$. L'aire sous le profil de vitesse donne

$$ZL=\frac{V_ct_a}{2}+V_c(T-t_a-t_d)+\frac{V_ct_d}{2}$$

$$V_c=\frac{ZL}{T-\frac{t_a+t_d}{2}}$$

$$\boxed{V_c=0{,}216\,\mathrm{m/s}}$$

La ressource 4 indique une plage de $0{,}1$ à $0{,}8\,\mathrm{m/s}$ dans la configuration de charge la plus élevée. **Le convoyeur permet le réglage demandé.**

### Q7

#### Solution

La masse linéaire d'une caisse pleine est sa masse divisée par sa longueur extérieure dans le sens du convoyage.

$$\lambda=\frac{m}{L}$$

Pour A, on divise $13{,}4\,\mathrm{kg}$ par $0{,}500\,\mathrm{m}$.

$$\boxed{\lambda_A=26{,}8\,\mathrm{kg/m}}$$

Pour B, on divise $10{,}7\,\mathrm{kg}$ par $0{,}390\,\mathrm{m}$.

$$\boxed{\lambda_B\simeq27{,}4\,\mathrm{kg/m}}$$

### Q8

#### Solution

La caisse B présente la masse linéaire la plus élevée. La ressource 4 donne une capacité de charge maximale de $50\,\mathrm{kg/m}$.

$$27{,}4\,\mathrm{kg/m}<50\,\mathrm{kg/m}$$

**Le convoyeur supporte les deux types de caisses pleines.**

## Partie 3 — Étude du dépileur de boîtes échantillons

### Q9

#### Solution

Le tiroir pousse la boîte dans le sens $+x$. À la limite du glissement, le bâti et la pile freinent tous deux son déplacement. Avec les normales de module $20\,\mathrm{N}$ et les coefficients de la ressource 5, bois–acier en A et bois–bois en B, on obtient

$$X_A=-\mu_A|Y_A|$$

$$\boxed{X_A=-4\,\mathrm{N}}$$

$$X_B=-\mu_B|Y_B|$$

$$\boxed{X_B=-6\,\mathrm{N}}$$

### Q10

#### Solution

En isolant la boîte (3), le bilan des forces suivant $x$ à la limite du glissement donne

$$F_{2\to3}+X_A+X_B=0$$

$$\boxed{F_{2\to3}=10\,\mathrm{N}}$$

Le tiroir exerce cet effort dans le sens $+x$.

### Q11

#### Solution

Le vérin pousse en sortie de tige. Pour l'effort de dimensionnement de $20\,\mathrm{N}$ fixé par le sujet, on utilise la section pleine du piston. Avec les pertes négligées, la force disponible vaut

$$F=p\frac{\pi D^2}{4}$$

$$D_{\min}=\sqrt{\frac{4F}{\pi p}}$$

Avec $p=6\times10^5\,\mathrm{Pa}$,

$$\boxed{D_{\min}\simeq6{,}51\,\mathrm{mm}}$$

### Q12

#### Solution

Sur la vue de côté de la ressource 5, on mesure horizontalement l'écart entre le plan d'appui du vérin rentré et la face de poussée de la boîte dépilée. Pour la hauteur disponible, on relève la hauteur du segment d'appui au-dessus du plan de pose. Sur le PDF à sa taille native, ces mesures valent environ $15{,}5\,\mathrm{mm}$ et $5{,}9\,\mathrm{mm}$ sur le dessin. À l'échelle $1:8$, on multiplie les longueurs par huit.

$$\boxed{c_{\min}\simeq124\,\mathrm{mm}}$$

$$\boxed{H_{\max}\simeq47\,\mathrm{mm}}$$

Ces valeurs sont des lectures graphiques pour une poussée directe.

### Q13

#### Solution

On filtre d'abord les vérins guidés à paliers lisses de la ressource 6 par le diamètre minimal de la Q11 et par la course de la Q12. Les diamètres de 6 et 10 mm sont limités à une course de 20 mm. Ceux de 12 à 25 mm sont limités à 100 mm. Le premier couple compatible avec l'effort et la course mesurée est donc **diamètre 32 mm, course 125 mm**.

La désignation candidate est **`DFM-32-125-P-A-GF`**. Le code `P` désigne l'amortissement élastique des deux côtés, `A` la détection par capteurs de proximité et `GF` le guidage à paliers lisses. **Le choix est conditionné à une hauteur de montage d'environ 47 mm au plus.** Les plans dimensionnels fournis dans les ressources 7 et 8 couvrent les diamètres 6, 10, 12 et 16 mm. La hauteur du modèle de 32 mm reste à vérifier.

### Q14

#### Solution

Sur le document réponses 1, fixer à la platine mobile du vérin un **tiroir à plateau horizontal**, dont la face avant plane et large pousse la boîte inférieure vers la gauche du dessin (sur la figure de la page 9, l'axe $x$ pointe vers la droite). Prévoir des arêtes arrondies, une surface supérieure lisse et des fixations affleurantes. Le dessus du plateau passe juste sous le plan de séparation des deux premières boîtes. Sa largeur laisse du jeu avec les guides et sa longueur maintient l'appui de la pile lors de la sortie complète.

| Position du tiroir | Situation dans le magasin |
|---|---|
| Rentré | Le plateau dégage l'ouverture. La boîte du bas repose sur le plan de pose. |
| En sortie | La face avant pousse la boîte du bas et le plateau prend progressivement son relais sous la pile. |
| En retour | Les guides retiennent la pile. Lorsque le plateau a dégagé l'ouverture, la boîte suivante descend par gravité. |

## Partie 4 — Étude du réseau pneumatique

### Q15

#### Solution

Pour des ventouses demandant chacune $8{,}3\,\mathrm{L/min}$, le nombre maximal raccordable est la partie entière du rapport entre le débit d'aspiration maximal de l'éjecteur et celui d'une ventouse.

$$n_{\max}=\left\lfloor\frac{Q_{\mathrm{asp,max}}}{Q_{\mathrm{ventouse}}}\right\rfloor$$

D'après la ressource 9, le SCPS-07 aspire au maximum $16\,\mathrm{L/min}$ et le SCPS-10, $36\,\mathrm{L/min}$. On obtient **une ventouse pour le SCPS-07** et **quatre ventouses pour le SCPS-10**.

### Q16

#### Solution

La prise d'un échantillon impose un éjecteur raccordé à une seule ventouse. Avec un seul autre éjecteur, on disposerait au plus de quatre ventouses supplémentaires, alors que les savons A en exigent six de plus. Il faut donc au moins trois éjecteurs.

| Éjecteur | Référence de la ressource 9 | Nombre de ventouses | Ventouses dans un câblage possible |
|---|---|---:|---|
| 1 | `SCPS 07 G02 NO M12-5 PNP` (10.02.02.04111) | 1 | 4 |
| 2 | `SCPS 10 G02 NO M12-5 PNP` (10.02.02.04113) | 4 | 2, 3, 5, 6 |
| 3 | `SCPS 10 G02 NO M12-5 PNP` (10.02.02.04113) | 2 | 1, 7 |

On utilise l'éjecteur 1 seul pour l'échantillon, les éjecteurs 1 et 2 pour les cinq savons B et les trois pour les sept savons A. **Trois éjecteurs suffisent et constituent le minimum.**

### Q17

#### Solution

On retient l'électrodistributeur Festo **`VSVA-B-M52-MH-A2-1C1`**, d'après les ressources 10 et 11.

| Code | Caractéristique |
|---|---|
| `VSVA-B` | Électrodistributeur pour embase |
| `M52` | 5/2 monostable |
| `MH` | Ressort mécanique et commande manuelle auxiliaire monostable, avec pilotage interne |
| `A2` | Taille ISO 02, largeur 18 mm, débit de 700 L/min |
| `1C1` | 24 V continu, prise DIN forme C |

Le débit dépasse le minimum de $30\,\mathrm{L/min}$. La position « vérin rentré » au repos est obtenue par le raccordement des chambres en Q18.

### Q18

#### Solution

Sur le document réponses 2, répartir la sortie du distributeur général YVG vers les entrées d'air des trois éjecteurs et vers l'orifice 1 du distributeur 5/2 du vérin 1A. Relier l'échappement de YVG au silencieux libre. Chaque sortie de vide $V$ est raccordée en parallèle à son groupe de la Q16. Les trois circuits de vide sont indépendants.

Pour le 5/2, raccorder l'orifice 4 à la chambre côté fond et l'orifice 2 à la chambre côté tige. Placer un régleur de débit unidirectionnel sur chaque liaison, **passage libre vers la chambre, passage réglé à la sortie de la chambre**. Les orifices 3 et 5 sont les échappements.

| Position du 5/2 à tracer | Chambre alimentée | Chambre mise à l'échappement | Autre échappement |
|---|---|---|---|
| Repos, case du ressort | Tige, de 1 vers 2 | Fond, de 4 vers 5 | 3 obturé |
| Commande, case de l'électroaimant | Fond, de 1 vers 4 | Tige, de 2 vers 3 | 5 obturé |

**Au repos du 5/2, avec YVG ouvert, le vérin rentre.** La restriction côté fond règle la vitesse de rentrée et celle côté tige règle la vitesse de sortie.

## Bilan

Le dimensionnement conduit à des ventouses FSGA de 16 mm, à un réglage de convoyeur de $0{,}216\,\mathrm{m/s}$ et à trois éjecteurs. Le vérin guidé se sélectionne à partir de l'effort, de la course et de la hauteur disponible. La commande pneumatique assure la rentrée du vérin au repos et la régulation des deux vitesses par étranglement à l'échappement.
