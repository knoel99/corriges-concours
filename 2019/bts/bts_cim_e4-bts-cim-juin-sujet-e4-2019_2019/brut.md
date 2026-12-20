# BTS CIM — e4 bts cim juin — sujet e4 2019 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4b29b72867851813583659a895e9bea218ec81dc#diff-d3adcadd09d84aff3aa8d7f7612cd3c3904118818a38e32edd88af23833aa4f9) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système microtechnique dure quatre heures, coefficient 2. Elle porte sur un lanceur de billes ludique qui se fixe sur un minidrone. Les huit activités et leurs 30 questions suivent la démarche de conception, de la vérification du cahier des charges à l’implantation des composants, en passant par le choix du mécanisme, le dimensionnement de la transmission et la commande électronique.

## Activité 1 — Validation de la fonction FC6 « Respecter les normes »

### Q1.1

#### Solution

Le cahier des charges (DT3) fixe la hauteur de départ à $y_0=1\,\mathrm{m}$ et la portée à $d=6\,\mathrm{m}$. Sur DR1, l’horizontale à $6\,\mathrm{m}$ coupe le plus à droite la courbe de **lancement horizontal**, pour laquelle $\theta=0^\circ$. Le temps de chute vaut alors $\sqrt{2y_0/g}$.

$$v_{0,\max}=\frac{d}{\sqrt{2y_0/g}}$$

$$\boxed{v_{0,\max}\simeq13{,}3\,\mathrm{m\,s^{-1}}}$$

### Q1.2

#### Solution

La masse de la bille est $m_b=1{,}2\times10^{-4}\,\mathrm{kg}$.

$$E_{c,\max}=\tfrac12 m_b v_{0,\max}^{2}$$

$$\boxed{E_{c,\max}\simeq0{,}0106\,\mathrm{J}}$$

### Q1.3

#### Solution

$$0{,}0106\,\mathrm{J}<0{,}08\,\mathrm{J}$$

**Le critère d’énergie de la fonction FC6 est respecté dans le cas défavorable étudié.**

## Activité 2 — Choix d’une solution pour la fonction FT2 « Lancer une bille »

### Q2.1

#### Solution

Voici une cotation qualitative de DR1 à partir des solutions décrites sur DT5 et DT6.

| Solution | Masse | Simplicité | Temps de réaction | Précision | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 — Canon mobile | 2 | 3 | 2 | 1 | 8 |
| 2 — Percussion | 3 | 3 | 2 | 3 | 11 |
| 3 — Percussion avec doigt escamotable | 1 | 1 | 3 | 3 | 8 |

Les solutions 1 et 2 emploient un seul actionneur et doivent armer le ressort après la commande. Dans la solution 1, le canon et la crémaillère se déplacent ensemble, ce qui pénalise la précision. La solution 2 garde le canon fixe et ne déplace que la crémaillère pour percuter la bille. La solution 3 permet un départ quasi immédiat grâce au préarmement, au prix d’un actionneur supplémentaire et d’une motorisation réversible.

**On retient la solution 2, à percussion avec canon fixe.** Elle est favorable sur les deux critères prioritaires, la masse et la simplicité.

## Activité 3 — Choix et description de la solution microprogrammée

### Q3.1

#### Solution

FP1 utilise deux entrées (`CDE`, `Fc`) et trois sorties (`Lr`, `Lv`, `Fm`). Il faut donc cinq lignes d’entrée-sortie et une alimentation admissible de $3{,}7\,\mathrm{V}$.

Les PIC10F320 et PIC10F322 acceptent cette tension et disposent de quatre lignes. Les PIC10LF320, PIC10LF322 et PIC16LF1554 sont limités à $3{,}6\,\mathrm{V}$. **Le PIC12F675 convient** avec six lignes et une plage d’alimentation de $2$ à $5\,\mathrm{V}$.

### Q3.2

#### Solution

Initialiser `Fm` à 0. Compléter les cases de la boucle de DR2 dans l’ordre suivant.

| Case ou branche | Contenu |
| --- | --- |
| Première acquisition | Lire `CDE` |
| Premier losange | `CDE = 1 ?` |
| Branche Non | Revenir à la lecture de `CDE` |
| Branche Oui | Mettre `Fm` à 1 |
| Seconde acquisition | Lire `Fc` |
| Second losange | `Fc = 1 ?` |
| Branche Non | Revenir à la lecture de `Fc` |
| Branche Oui | Mettre `Fm` à 0 et revenir à la lecture de `CDE` |

**L’impulsion `CDE` lance le cycle et le front montant de `Fc` l’arrête.** `Fc` étant déjà à 1 au repos sur DT8, le test « `Fc = 1 ?` » de DR2 ne vaut que pour le retour à 1 après le passage à 0 à l’armement. Lu juste après `Fm` à 1, `Fc` vaut encore 1 (repos) et le test arrêterait le moteur aussitôt. Il faut donc attendre d’abord `Fc = 0` (armement engagé, DT8), puis `Fc = 1` (bille envoyée) : le front montant se lit en deux temps. Cette attente n’a pas de case sur DR2 ; elle s’ajoute à la boucle, avant le second losange.

## Activité 4 — Choix et validation des composants mécaniques pour la fonction FT2

### Q4.1

#### Solution

Dans le modèle sans pertes de la fonction FT215, l’énergie élastique $\tfrac12 kx^2$ est transmise à la bille. Avec $x=12{,}5\,\mathrm{mm}$ et $E_c=0{,}01\,\mathrm{J}$, on obtient la raideur minimale.

$$k_{\min}=\frac{2E_c}{x^2}$$

$$\boxed{k_{\min}=128\,\mathrm{N\,m^{-1}}}$$

Cette valeur correspond à $0{,}128\,\mathrm{N\,mm^{-1}}$ pour lire le catalogue.

### Q4.2

#### Solution

On cherche une raideur d’au moins $0{,}128\,\mathrm{N\,mm^{-1}}$ et une course admissible d’au moins $12{,}5\,\mathrm{mm}$. Le ressort de $0{,}21\,\mathrm{N\,mm^{-1}}$ est limité à $11{,}69\,\mathrm{mm}$. Les modèles moins raides que $0{,}128\,\mathrm{N\,mm^{-1}}$ fournissent une énergie élastique insuffisante.

$$F=kx$$

| Ressort retenu (DT11) | Raideur en N/mm | Course maximale en mm | Effort à 12,5 mm selon le modèle |
| --- | ---: | ---: | ---: |
| **E00940100440M** | 0,16 | 14,98 | **2,00 N** |
| **E00940100500M** | 0,14 | 18,54 | **1,75 N** |

### Q4.3

#### Solution

Pour FT22, au contact primitif du secteur et de la crémaillère, la course $s$ correspond à l’arc de rayon $D_p/2$. L’angle en radians s’écrit donc

$$\alpha=\frac{2s}{D_p}$$

avec $s=12{,}5\,\mathrm{mm}$ et $D_p=6\,\mathrm{mm}$.

$$\alpha\simeq4{,}17\,\mathrm{rad}$$

$$\boxed{\alpha\simeq239^\circ}$$

### Q4.4

#### Solution

Le module du secteur est $m_g=0{,}5\,\mathrm{mm}$. La roue complète fictive aurait

$$Z_f=\frac{D_p}{m_g}$$

$$Z_f=12$$

D’après DT10, le nombre de dents apparentes correspondant à l’angle calculé est donné par

$$Z_a=Z_f\frac{\alpha}{360^\circ}$$

Le calcul donne $Z_a\simeq7{,}96$. On retient **8 dents apparentes**, soit un secteur denté de $240^\circ$ selon la relation de DT10.

### Q4.5

#### Solution

À vitesse supposée constante, la crémaillère doit parcourir $s=12{,}5\,\mathrm{mm}$ en au plus $t_{\max}=2\,\mathrm{s}$.

$$v_{\mathrm{crém,min}}=\frac{s}{t_{\max}}$$

$$\boxed{v_{\mathrm{crém,min}}=6{,}25\,\mathrm{mm\,s^{-1}}}$$

### Q4.6

#### Solution

Le réducteur divise la vitesse du moteur par 26. La vis à un filet et la roue de 49 dents la divisent encore par 49. Le secteur denté tourne à la vitesse de cette roue. Avec $r_p=3\,\mathrm{mm}$, on écrit

$$v_{\mathrm{crém}}=r_p\frac{\omega_m}{26\times49}$$

$$\omega_{m,\min}=\frac{26\times49}{r_p}v_{\mathrm{crém,min}}$$

$$\boxed{\omega_{m,\min}\simeq2{,}65\times10^3\,\mathrm{rad\,s^{-1}}}$$

La conversion $N_m=60\omega_m/(2\pi)$ donne **environ $25\,300\,\mathrm{tr\,min^{-1}}$**.

### Q4.7

#### Solution

Les quatre rendements mécaniques se multiplient.

$$\eta_g=\eta_{\mathrm{réd}}\eta_{\mathrm{vis}}\eta_{\mathrm{pignon}}\eta_{\mathrm{guidages}}$$

$$\boxed{\eta_g=0{,}084}$$

Avec l’effort maximal imposé $F_{\mathrm{crém}}=2\,\mathrm{N}$, la puissance utile à la crémaillère vaut $12{,}5\,\mathrm{mW}$. La puissance mécanique à fournir à l’arbre du moteur est

$$P_m=\frac{F_{\mathrm{crém}}v_{\mathrm{crém,min}}}{\eta_g}$$

$$\boxed{P_m\simeq0{,}149\,\mathrm{W}}$$

### Q4.8

#### Solution

$$C_m=\frac{P_m}{\omega_{m,\min}}$$

$$\boxed{C_m\simeq0{,}0561\,\mathrm{mN\,m}}$$

### Q4.9

#### Solution

Tracer sur DR2 la verticale d’abscisse $C_m=0{,}056\,\mathrm{mN\,m}$, puis projeter son intersection avec la courbe décroissante $N(C_m)$ sur l’axe de gauche.

$$\boxed{N_{m,\mathrm{charge}}\simeq47\,000\,\mathrm{tr\,min^{-1}}}$$

### Q4.10

#### Solution

La courbe de DR2 donne environ $56\,000\,\mathrm{tr\,min^{-1}}$ à couple nul. En suivant l’hypothèse de moyenne imposée par l’énoncé,

$$\overline N_m=\frac{N_{m,0}+N_{m,\mathrm{charge}}}{2}$$

$$\overline N_m\simeq51\,500\,\mathrm{tr\,min^{-1}}$$

Avec $\overline N_m$ en tours par minute, le temps pour parcourir $s$ à la vitesse moyenne de la crémaillère est

$$t_{\mathrm{arm}}=\frac{60\,s\,(26\times49)}{\pi D_p\,\overline N_m}$$

$$\boxed{t_{\mathrm{arm}}\simeq0{,}98\,\mathrm{s}}$$

### Q4.11

#### Solution

**La chaîne cinématique satisfait le critère de cadence de FP1 dans le modèle du sujet.** Il reste environ une seconde pour la libération de la bille et le retour à l’attente avant d’atteindre la durée maximale de deux secondes par cycle.

Pour la portée, le ressort retenu stocke une énergie de déformation $E_{\mathrm{ressort}}=\tfrac12 k s^2$, soit $0{,}0125\,\mathrm{J}$ à pleine course. Cela couvre les $0{,}0106\,\mathrm{J}$ requis à Q1.2 dans le modèle sans pertes. La validation des $6\,\mathrm{m}$ en fonctionnement dépend du rendement de la percussion.

## Activité 5 — Choix de l’interface de commande permettant le pilotage du moteur

### Q5.1

#### Solution

Sur la verticale de Q4.9, relever l’ordonnée de la courbe croissante $I(C_m)$ sur l’échelle de droite en milliampères.

$$\boxed{I_{\max}\simeq0{,}20\,\mathrm{A}}$$

### Q5.2

#### Solution

La résistance de mesure du courant sur DR3 vaut $R_{20}=1\,\Omega$. Avec le courant désigné $I_M$ sur DR3,

$$V_{R20,\max}=R_{20}I_{\max}$$

$$\boxed{V_{R20,\max}\simeq0{,}20\,\mathrm{V}}$$

### Q5.3

#### Solution

La flèche de l’émetteur de Q1 sur DR3 pointe vers l’extérieur. Q1 est donc un transistor **NPN**, placé entre le moteur et la résistance de mesure. Le BC847 est limité à $100\,\mathrm{mA}$. Le **MMBT2222A** accepte jusqu’à $1\,\mathrm{A}$ et sa tension $V_{CEO}$ de $40\,\mathrm{V}$ couvre l’alimentation de $3{,}7\,\mathrm{V}$. On choisit ce dernier.

### Q5.4

#### Solution

Sur DR3, inscrire **niveau logique 1** sous Q1. À ce niveau, $V_o=3{,}7\,\mathrm{V}$ et la sortie fournit un courant à la base de Q1 par $R_{10}$.

### Q5.5

#### Solution

D’après DT14, on prend $\beta=100$ et $V_{BE,\mathrm{sat}}=1{,}2\,\mathrm{V}$. Dans le modèle de dimensionnement du sujet, le courant de base doit atteindre

$$I_{B,\min}=\frac{I_{\max}}{\beta}$$

$$I_{B,\min}\simeq2{,}0\,\mathrm{mA}$$

En tenant compte du potentiel d’émetteur $V_{R20,\max}$,

$$R_{10,\max}=\frac{V_o-V_{BE,\mathrm{sat}}-V_{R20,\max}}{I_{B,\min}}$$

$$R_{10,\max}\simeq1{,}15\,\mathrm{k\Omega}$$

**On choisit $R_{10}=1{,}0\,\mathrm{k\Omega}$ dans la série E12.** Le courant de base vaut alors environ $2{,}3\,\mathrm{mA}$, ce que la sortie `Fm` peut fournir dans la limite de $10\,\mathrm{mA}$.

### Q5.6

#### Solution

**La commande de base ajoute une consommation pendant les phases d’armement.** Une résistance plus faible accroît le courant prélevé sur la batterie et réduit l’autonomie à usage identique. Avec $1\,\mathrm{k\Omega}$, le courant calculé reste dans la capacité de la sortie `Fm`. Le temps total passé à armer serait nécessaire pour chiffrer l’effet sur les huit minutes annoncées avec accessoires.

## Activité 6 — Choix des composants de la fonction Transformer

### Q6.1

#### Solution

Utiliser **un amplificateur non inverseur à deux résistances**. Sur DR3, relier $V_{R20}$ à l’entrée $+$ de l’amplificateur. Relier l’entrée $-$ à la masse par $R_g$ et à la sortie $U_{\mathrm{amp}}$ par $R_f$. La sortie alimente FS51. Le courant prélevé sur la mesure est nul dans le modèle idéal.

$$\frac{U_{\mathrm{amp}}}{V_{R20}}=1+\frac{R_f}{R_g}$$

Avec $R_g=10\,\mathrm{k\Omega}$ et $R_f=100\,\mathrm{k\Omega}$, le gain nominal vaut **11** et satisfait le minimum de 10. La tension amplifiée atteint environ $2{,}2\,\mathrm{V}$ au courant maximal.

### Q6.2

#### Solution

Inscrire **A** sous $U_{\mathrm{amp}}$ sur DR3. Le signal est analogique puisque la tension peut prendre tout un intervalle de valeurs en fonction du courant mesuré.

## Activité 7 — Choix des composants de la fonction Visualiser

### Q7.1

#### Solution

Câbler en série sur DR3, de l’alimentation vers la sortie, **$V_{cc}$ → $R_{30}$ → anode de D2 → cathode de D2 → `Lr`**. La résistance peut aussi se placer du côté de la cathode dans la même branche. À l’état bas, `Lr` absorbe le courant et D2 s’allume. À l’état haut, les deux extrémités de la branche sont au potentiel $V_{cc}$ et D2 s’éteint.

### Q7.2

#### Solution

Choisir **SML-LX1206IC-TR**, la DEL rouge du tableau DT11. Le point nominal de lecture donne

$$\boxed{I_F=20\,\mathrm{mA}}$$

$$\boxed{V_F\simeq2{,}0\,\mathrm{V}}$$

### Q7.3

#### Solution

En prenant la tension de la sortie basse $V_{OL}$ égale à $0\,\mathrm{V}$ dans le modèle de calcul, la maille de la DEL donne

$$R_{30}=\frac{V_{cc}-V_F-V_{OL}}{I_F}$$

$$\boxed{R_{30}=85\,\Omega}$$

### Q7.4

#### Solution

**La valeur E12 la plus proche de $85\,\Omega$ est $82\,\Omega$.** Elle donne environ $20{,}7\,\mathrm{mA}$ dans le modèle nominal. Les $20\,\mathrm{mA}$ de DT11 correspondent au courant d’essai du tableau.

## Activité 8 — Implantation des composants mécaniques

### Q8.1

#### Solution

En vue de côté sur DR4, le tir est dirigé vers la droite. On peut construire l’implantation suivante avec les gabarits déjà tracés à l’échelle $2:1$.

| Composant | Placement sur le document réponse |
| --- | --- |
| Crémaillère | Tracer le guidage parallèle à l’axe du canon. En position de repos, placer la face d’appui derrière la bille amenée sur cet axe, avec la denture tournée vers le pignon. Réserver vers l’arrière les $25\,\mathrm{mm}$ de course à l’échelle du dessin. |
| Pignon double | Placer le petit secteur du côté denté de la crémaillère. Son cercle primitif est tangent à la droite primitive de la crémaillère, à $6\,\mathrm{mm}$ du centre sur le dessin. En position de repos après échappement, le secteur dégage la crémaillère. Tracer la roue de 49 dents sur le même axe, avec un diamètre primitif de $29{,}4\,\mathrm{mm}$ à l’échelle du dessin. |
| Motoréducteur avec vis | Centrer la zone filetée en regard de la grande roue. Orienter la vis parallèlement à la crémaillère, avec un axe perpendiculaire à celui du pignon double. Loger le corps moteur vers l’arrière dans le plan de la grande roue. |
| Carte électronique | Tracer le rectangle de $40\,\mathrm{mm}$ sur $6\,\mathrm{mm}$ à l’échelle du dessin dans un volume fixe au-dessus du support du drone, à l’écart du débattement de la crémaillère. |

**L’implantation conserve l’alignement de la percussion, les deux engrènements et le dégagement du support Légo.** La roue de 49 dents et le secteur sont dans deux plans distincts sur le même axe.

## Bilan

Dans les conditions modélisées, le cas défavorable de DR1 donne une énergie de sortie de $0{,}0106\,\mathrm{J}$, sous le seuil de FC6. La solution retenue est à percussion avec canon fixe, avec huit dents apparentes et un armement d’environ une seconde. Le PIC12F675 commande le moteur par le MMBT2222A, reçoit le retour issu de la mesure de courant et pilote la DEL rouge avec une sortie active à l’état bas.
