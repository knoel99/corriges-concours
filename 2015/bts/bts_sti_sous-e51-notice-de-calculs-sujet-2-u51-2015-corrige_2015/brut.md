# BTS STI — sous e51 notice de calculs sujet 2 — u51 2015 corrige 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7f3ee0a2bb1ab7e230a2ef8374bb525614e29d7b#diff-57ef5c0dab02855ca15e92bb8da6b9b3bba40da4629800f7a1c90eb4af32ff3a) |

## Présentation du sujet

Cette notice de calculs du BTS Aménagement Finition (E51, session 2015, 2 h) étudie un caisson en MDF suspendu à une cloison sur montants métalliques Stil M48. Les 15 questions portent sur les charges, l'arrachement des fixations, la statique du montant le plus sollicité, sa résistance en flexion et sa flèche.

## 1 — Étude de la charge du caisson

### Q1

#### Solution

Le volume de MDF est de $0{,}12\,\mathrm{m^3}$ d'après le DT1.A. Pour l'épaisseur de $30\,\mathrm{mm}$, le DT2 donne une masse volumique de $710\,\mathrm{kg/m^3}$. Avec $g$ fixé à $10\,\mathrm{m/s^2}$, le poids propre vaut

$$P_p=\rho_{\mathrm{MDF}}V_{\mathrm{MDF}}g$$

$$P_p=710\times 0{,}12\times 10\,\mathrm N$$

$$\boxed{P_p=85{,}2\,\mathrm{daN}}$$

### Q2

#### Solution

Le poids des bidons vides est négligé. Le volume total d'huile vaut

$$V_{\mathrm{huile}}=24\times 5\times 10^{-3}\,\mathrm{m^3}$$

Avec une masse volumique de $920\,\mathrm{kg/m^3}$, la charge d'exploitation est

$$P_e=\rho_{\mathrm{huile}}V_{\mathrm{huile}}g$$

$$P_e=920\times 0{,}120\times 10\,\mathrm N$$

$$\boxed{P_e=110{,}4\,\mathrm{daN}}$$

### Q3

#### Solution

Les deux poids sont verticaux et dirigés vers le bas. La norme de leur résultante vaut

$$P_t=P_p+P_e$$

$$\boxed{P_t=195{,}6\,\mathrm{daN}}$$

## 2 — Choix des fixations du caisson

### Q4

#### Solution

On isole le caisson. Le poids $P_t$ agit en $G$ à $0{,}20\,\mathrm m$ de la cloison. La résultante horizontale des deux fixations, de norme $2F_x$, agit vers la cloison à $0{,}70\,\mathrm m$ au-dessus de l'appui inférieur $O$. La réaction en $O$ et la composante verticale des fixations ont des lignes d'action passant par $O$. L'équilibre en moment autour de $O$ donne

$$2F_x\times 0{,}70-P_t\times 0{,}20=0$$

$$F_x=\frac{P_t\times 0{,}20}{2\times 0{,}70}$$

Le croquis de l'énoncé porte $P_t = 1\,920\,\mathrm N$. L'effort par fixation vaut alors

$$\boxed{F_x\approx 27{,}43\,\mathrm{daN}}$$

En prolongeant le calcul de Q3 avec $1\,956\,\mathrm N$, on obtient $27{,}94\,\mathrm{daN}$ par fixation. La valeur de $27{,}9\,\mathrm{daN}$ est imposée pour l'étude du montant. Le dossier corrigé écrit $557{,}7\,\mathrm N$ pour l'effort total : ce nombre ne correspond ni à $1\,920\,\mathrm N$ ($548{,}6\,\mathrm N$), ni à $1\,956\,\mathrm N$ ($558{,}9\,\mathrm N$), mais il redonne $27{,}9\,\mathrm{daN}$ par fixation.

### Q5

#### Solution

Le DT3.B indique une rupture moyenne en traction axiale de $35\,\mathrm{daN}$ pour la HM 4 lors des essais sur plaque BA13. Cette valeur dépasse les deux efforts calculés en Q4. **La cheville métallique à expansion HM 4 répond donc à la comparaison demandée dans l'épreuve.** Les $35\,\mathrm{daN}$ sont une valeur moyenne de rupture. La marge n'est que de $35/27{,}9\approx 1{,}25$, sans coefficient de sécurité : une vérification de pose exige une charge admissible adaptée au support et une plage de serrage compatible, et conduirait plutôt à une HM 5, HM 6 ou HM 8 (65 daN).

## 3 — Vérification de la résistance d’un montant

### Q6

#### Solution

On reprend les repères du DR1 corrigé : l'abscisse $s$ est comptée de l'extrémité basse ($s=0$) vers l'extrémité haute. Le sens transversal positif est celui de la force d'arrachement $F$ transmise par le caisson au montant. L'action $Q$, poussée transversale du contact inférieur, est dirigée vers la cloison. L'étude néglige les charges verticales et le frottement des liaisons.

| Point d'application | Position $s$ (m) | Action sur le montant |
|---|---:|---|
| Extrémité basse (lettre $B$ du DT4) | $0$ | Pivot : réaction transversale $R_A$ et composante axiale $R_{A,\parallel}$ |
| Contact inférieur | $1{,}00$ | $Q$, vers la cloison, $27{,}9\,\mathrm{daN}$ |
| Fixation supérieure | $1{,}70$ | $F$, vers le caisson, $27{,}9\,\mathrm{daN}$ |
| Extrémité haute (lettre $A$ du DT4) | $2{,}50$ | Appui simple : réaction transversale $R_B$ seule |

Les liaisons ne transmettent aucun couple dans le plan d'étude. Le DT4 place $A$ en haut et $B$ en bas, alors que le DR1 numérote l'origine en bas (son $A$) : les lettres sont inversées. Le pivot est donc en bas ($s=0$) et l'appui simple en haut ($s=2{,}50\,\mathrm m$).

### Q7

#### Solution

L'équilibre axial donne $R_{A,\parallel}=0$, le pivot ne reprenant aucun effort axial. En prenant $F$ et $Q$ comme des normes, les équations d'équilibre transversal et de moment en $A$ s'écrivent

$$R_A-Q+F+R_B=0$$

$$Q\times 1{,}00-F\times 1{,}70-R_B\times 2{,}50=0$$

Il en résulte, avec les repères du DR1 corrigé,

$$\boxed{R_B=-7{,}812\,\mathrm{daN}}$$

$$\boxed{R_A=+7{,}812\,\mathrm{daN}}$$

L'appui inférieur agit dans le sens de $F$ et le supérieur dans le sens de $Q$. Avec les lettres du DT4, la réaction positive est donc en $B$ et la négative en $A$.

### Q8

#### Solution

On adopte la convention de tracé où $V$ est la somme algébrique des efforts transversaux situés avant la coupe et où la pente de $M$ est $V$.

| Intervalle de $s$ (m) | $V$ (daN) |
|---|---:|
| $0<s<1{,}00$ | $+7{,}812$ |
| $1{,}00<s<1{,}70$ | $-20{,}088$ |
| $1{,}70<s<2{,}50$ | $+7{,}812$ |

Le diagramme de $V$ est en escalier. Celui de $M$ s'obtient en reliant par des segments les points suivants.

| $s$ (m) | $M$ ($\mathrm{daN\,m}$) |
|---:|---:|
| $0$ | $0$ |
| $1{,}00$ | $+7{,}812$ |
| $1{,}70$ | $-6{,}2496$ |
| $2{,}50$ | $0$ |

En particulier, le moment à $1{,}70\,\mathrm m$ vaut $7{,}812-20{,}088\times 0{,}70$ en $\mathrm{daN\,m}$. Les valeurs maximales en module sont **$20{,}088\,\mathrm{daN}$ pour l'effort tranchant et $7{,}812\,\mathrm{daN\,m}$ pour le moment fléchissant**.

### Q9

#### Solution

La majoration de $35\,\%$ s'applique au maximum du module du moment.

$$M_{f,\max}=1{,}35\,\max_s|M(s)|$$

$$\boxed{M_{f,\max}=10{,}5462\,\mathrm{daN\,m}}$$

## 4 — Vérification d’un montant à la contrainte de flexion

### Q10

#### Solution

Dans le repère du DR2, $Y$ est vertical et $Z$ va de l'âme vers l'ouverture. La section est symétrique par rapport à l'axe $OZ$, donc $Y_G=0$. On utilise les aires du découpage du DR2. Les abscisses $Z_i$ des centres des rectangles sont approximées par les milieux de leurs largeurs, avec une épaisseur de $0{,}59\,\mathrm{mm}$ et une largeur totale de $36\,\mathrm{mm}$.

| Élément | $S_i$ ($\mathrm{mm^2}$) | $Z_i$ (mm) |
|---|---:|---:|
| Âme | $26{,}74$ | $0{,}295$ |
| Chacune des deux ailes | $21{,}24$ | $18$ |
| Chacun des deux retours | $3{,}54$ | $35{,}705$ |

$$Z_G=\frac{\sum_i S_iZ_i}{\sum_i S_i}$$

$$\boxed{Z_G\approx 13{,}44\,\mathrm{mm}}$$

Pour chaque rectangle, $I_{iz}$ est le moment quadratique autour de l'axe parallèle à $Z$ passant par son propre centre. Avec une largeur $b_i$ parallèle à $Z$ et une hauteur $h_i$ parallèle à $Y$, il vaut

$$I_{iz}=\frac{b_i h_i^3}{12}$$

Le transport de Huygens utilise la distance verticale $d_i$ à l'axe $GZ$.

$$I_{Gz}=\sum_i\left(I_{iz}+S_i d_i^2\right)$$

| Élément | $I_{iz}$ ($\mathrm{mm^4}$) | $d_i$ (mm) | $S_i$ ($\mathrm{mm^2}$) | $S_i d_i^2$ ($\mathrm{mm^4}$) |
|---|---:|---:|---:|---:|
| Retour supérieur | $10{,}62$ | $20{,}5$ | $3{,}54$ | $1\,487{,}7$ |
| Aile supérieure | $0{,}616$ | $22{,}955$ | $21{,}24$ | $11\,192$ |
| Âme | $4\,576{,}4$ | $0$ | $26{,}74$ | $0$ |
| Aile inférieure | $0{,}616$ | $22{,}955$ | $21{,}24$ | $11\,192$ |
| Retour inférieur | $10{,}62$ | $20{,}5$ | $3{,}54$ | $1\,487{,}7$ |
| Totaux recalculés | $4\,598{,}872$ | | $76{,}30$ | $25\,359{,}4$ |

Les lignes arrondies du tableau donnent **$I_{Gz}\approx 29\,958\,\mathrm{mm^4}$**, soit environ $3{,}00\times 10^4\,\mathrm{mm^4}$. Le dossier corrigé retient $29\,920\,\mathrm{mm^4}$ pour la Q11 ; l'énoncé imprime $25\,520\,\mathrm{mm^4}$ (voir Q11).

### Q11

#### Solution

On emploie le moment majoré de Q9 et l'inertie de $29\,920\,\mathrm{mm^4}$ retenue par le dossier corrigé. La fibre extrême se trouve à la demi-hauteur de la section.

$$\nu=\frac{46{,}5}{2}\,\mathrm{mm}$$

$$M_{f,\max}=105\,462\,\mathrm{N\,mm}$$

$$|\sigma_{\max}|=\frac{M_{f,\max}\nu}{I_{Gz}}$$

$$|\sigma_{\max}|=\frac{105\,462\times 23{,}25}{29\,920}\,\mathrm{N/mm^2}$$

$$\boxed{|\sigma_{\max}|\approx 82{,}0\,\mathrm{MPa}}$$

Les contraintes aux deux fibres extrêmes sont opposées, l'une de traction et l'autre de compression.

Le dossier corrigé imprime $83{,}6\,\mathrm{MPa}$, que ces données ne reproduisent pas. L'énoncé donne $I_{Gz}=25\,520\,\mathrm{mm^4}$ : avec cette valeur, $|\sigma_{\max}|\approx 96{,}1\,\mathrm{MPa}$, et la conclusion de la Q12 ne change pas.

### Q12

#### Solution

$$\frac{|\sigma_{\max}|}{\sigma_{\mathrm{adm}}}\approx\frac{81{,}95}{235}$$

**La contrainte de flexion vaut environ $35\,\%$ de la contrainte admissible retenue dans l'exercice. Le montant vérifie le critère de résistance en flexion.**

## 5 — Vérification de la déformée du montant

### Q13

#### Solution

Le DT6 de l'énoncé montre le déplacement transversal du montant. La déformée rejoint l'axe initial aux deux appuis et s'écarte de part et d'autre de cet axe. Le lobe inférieur présente le déplacement le plus important en valeur absolue. **La flèche maximale est de $6{,}37\,\mathrm{mm}$ au niveau repéré à $0{,}848\,\mathrm m$ depuis l'appui inférieur.**

### Q14

#### Solution

Pour une portée de $2\,500\,\mathrm{mm}$, la flèche admissible vaut

$$v_{\mathrm{adm}}=\frac{L}{300}$$

$$v_{\mathrm{adm}}\approx 8{,}33\,\mathrm{mm}$$

$$\boxed{6{,}37\,\mathrm{mm}<8{,}33\,\mathrm{mm}}$$

**Le montant vérifie le critère de flèche.**

### Q15

#### Solution

**Doubler le montant et solidariser les deux profils** permet de faire travailler ensemble les deux sections et d'augmenter la rigidité en flexion $EI_{Gz}$. À charge et portée identiques, la flèche diminue.

## Bilan

Le caisson chargé pèse $195{,}6\,\mathrm{daN}$. L'effort d'arrachement est de l'ordre de $28\,\mathrm{daN}$ par fixation. Dans le modèle de l'épreuve, le montant vérifie les deux critères étudiés, avec une contrainte majorée de $82{,}0\,\mathrm{MPa}$ et une flèche maximale de $6{,}37\,\mathrm{mm}$.
