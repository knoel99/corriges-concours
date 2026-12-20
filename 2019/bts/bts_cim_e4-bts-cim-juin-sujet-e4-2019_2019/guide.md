# BTS CIM — e4 bts cim juin — sujet e4 2019 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4b29b72867851813583659a895e9bea218ec81dc#diff-9b4e12115913f1cce67b22089f2de28bfcd9b88f285dcb442395b7f164a79e23) |

## Présentation du sujet

Cette épreuve de quatre heures, coefficient 2, étudie un accessoire ludique pour minidrone. Elle compte 30 questions en huit activités. Les caractéristiques des composants figurent au dossier technique (DT). Les documents réponses (DR) servent aux lectures graphiques et aux tracés.

Les activités 1 à 3 vérifient l’énergie de sortie et orientent les choix de mécanisme et de commande. L’activité 4 dimensionne la chaîne mécanique. Les activités 5 à 7 traitent la commande de puissance, la mesure de courant et la signalisation. L’activité 8 assemble les composants à l’échelle.

Le sujet conseille 15 minutes de lecture, une heure pour l’activité 4, 15 minutes pour chacune des activités 1, 2 et 8 et 30 minutes pour chacune des activités 3, 5, 6 et 7. Q1.1 à Q1.3, Q3.1, Q4.5 et Q5.2 sont des vérifications rapides.

## Activité 1 — Validation de la fonction FC6 « Respecter les normes »

Dans le modèle balistique du sujet, la pesanteur agit verticalement et la composante horizontale de la vitesse reste constante. Le seuil de FC6 fixe l’énergie maximale à la sortie du canon.

### Q1.1

> [!INDICATION]
> Repérer dans FP1 la hauteur et la distance demandées. Identifier la grandeur fixée et celle à lire sur DR1.

> [!INDICATION]
> À distance fixée, comparer les abscisses des intersections avec les quatre courbes. La plus à droite donne la plus grande vitesse.

#### Solution

Le cahier des charges (DT3) fixe la hauteur de départ à $y_0=1\,\mathrm{m}$ et la portée à $d=6\,\mathrm{m}$. Sur DR1, l’horizontale à $6\,\mathrm{m}$ coupe le plus à droite la courbe de **lancement horizontal**, pour laquelle $\theta=0^\circ$. La composante verticale de la vitesse initiale est nulle. Le temps de chute s’obtient en égalant la hauteur de départ à la distance parcourue verticalement sous la pesanteur. Il vaut alors $\sqrt{2y_0/g}$.

$$v_{0,\max}=\frac{d}{\sqrt{2y_0/g}}$$

$$\boxed{v_{0,\max}\simeq13{,}3\,\mathrm{m\,s^{-1}}}$$

> [!PIEGE]
> Une lecture à abscisse fixée compare les portées à vitesse donnée. Repérer la grandeur imposée avant de tracer le trait de lecture.

### Q1.2

> [!INDICATION]
> Convertir la masse de DT3 en kilogrammes. Utiliser la vitesse du cas défavorable à la sortie du canon.

#### Solution

La masse de la bille est $m_b=1{,}2\times10^{-4}\,\mathrm{kg}$.

$$E_{c,\max}=\tfrac12 m_b v_{0,\max}^{2}$$

$$\boxed{E_{c,\max}\simeq0{,}0106\,\mathrm{J}}$$

> [!METHODE]
> À masse fixée, maximiser la vitesse revient à maximiser l’énergie cinétique. Conserver la précision du calcul jusqu’à la comparaison avec le seuil.

### Q1.3

> [!INDICATION]
> Relever le seuil de FC6 sur DT4. Vérifier le sens de l’inégalité avec l’énergie calculée à Q1.2.

#### Solution

$$0{,}0106\,\mathrm{J}<0{,}08\,\mathrm{J}$$

**Le critère d’énergie de la fonction FC6 est respecté dans le cas défavorable étudié.**

## Activité 2 — Choix d’une solution pour la fonction FT2 « Lancer une bille »

Le tableau utilise les notes 0 à 3 pour traduire les caractéristiques de DT5 et DT6. La masse embarquée compte pour la charge du drone. La masse mise en mouvement compte pour la précision.

### Q2.1

> [!INDICATION]
> Pour chaque architecture, relever les pièces qui bougent, le nombre d’actionneurs et le moment où le ressort est armé.

> [!INDICATION]
> Distinguer la durée d’armement de la latence entre ordre et départ. Justifier les notes sur la masse et la simplicité avant d’établir le classement.

#### Solution

Voici une cotation possible de DR1 à partir des solutions de DT5 et DT6. Les notes de masse tiennent compte du guidage du canon mobile et de l’actionneur ajouté dans la solution préarmée.

| Solution | Masse | Simplicité | Temps de réaction | Précision | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 — Canon mobile | 2 | 3 | 2 | 1 | 8 |
| 2 — Percussion | 3 | 3 | 2 | 3 | 11 |
| 3 — Percussion avec doigt escamotable | 1 | 1 | 3 | 3 | 8 |

Les solutions 1 et 2 emploient un seul actionneur et doivent armer le ressort après la commande. Dans la solution 1, le canon et la crémaillère se déplacent ensemble, ce qui pénalise la précision. La solution 2 garde le canon fixe et ne déplace que la crémaillère pour percuter la bille. La solution 3 permet un départ quasi immédiat grâce au préarmement, au prix d’un actionneur supplémentaire et d’une motorisation réversible.

**On retient la solution 2, à percussion avec canon fixe.** Elle est favorable sur les deux critères prioritaires, la masse et la simplicité.

> [!METHODE]
> Justifier chaque note par un élément du dossier. Le rang des critères sert à départager deux solutions aux totaux voisins.

## Activité 3 — Choix et description de la solution microprogrammée

Un niveau logique décrit un état. Un front montant décrit la transition de l’état bas vers l’état haut. DT8 permet de situer ces transitions pendant un cycle.

### Q3.1

> [!INDICATION]
> Dresser la liste des signaux à connecter et les classer selon leur sens. Filtrer ensuite les références de DT13 d’après le nombre de broches utiles et leur plage d’alimentation.

#### Solution

FP1 utilise deux entrées (`CDE`, `Fc`) et trois sorties (`Lr`, `Lv`, `Fm`). Il faut donc cinq lignes d’entrée-sortie et une alimentation admissible de $3{,}7\,\mathrm{V}$.

Les PIC10F320 et PIC10F322 acceptent cette tension et disposent de quatre lignes. Les PIC10LF320, PIC10LF322 et PIC16LF1554 sont limités à $3{,}6\,\mathrm{V}$. **Le PIC12F675 convient** avec six lignes et une plage d’alimentation de $2$ à $5\,\mathrm{V}$.

### Q3.2

> [!INDICATION]
> Sur DT8, identifier l’information qui lance le moteur et celle qui signale la fin du cycle. Repérer l’état de Fm entre ces deux instants.

> [!INDICATION]
> Sur DR2, affecter au premier losange le test de démarrage. Observer quelle branche du second losange revient à l’acquisition de Fc.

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

> [!PIEGE]
> Dans une boucle de lecture d’un front, la valeur basse doit avoir été observée pendant la phase qui précède la transition. Sur DT8, une lecture juste au démarrage peut encore rendre l’état de repos.

## Activité 4 — Choix et validation des composants mécaniques pour la fonction FT2

Au contact primitif du secteur et de la crémaillère, vitesse tangentielle et vitesse de translation ont la même norme.

La puissance mécanique s’exprime par $Fv$ en translation et $C\omega$ en rotation. Les rendements relient les puissances. Les rapports de transmission relient les vitesses.

### Q4.1

> [!INDICATION]
> Utiliser l’hypothèse de conservation de l’énergie donnée dans le TD. Isoler la raideur dans l’expression de l’énergie de déformation.

#### Solution

Dans le modèle sans pertes de la fonction FT215, l’énergie élastique $\tfrac12 kx^2$ est transmise à la bille. Avec $x=12{,}5\,\mathrm{mm}$ et $E_c=0{,}01\,\mathrm{J}$, on obtient la raideur minimale.

$$k_{\min}=\frac{2E_c}{x^2}$$

$$\boxed{k_{\min}=128\,\mathrm{N\,m^{-1}}}$$

Cette valeur correspond à $0{,}128\,\mathrm{N\,mm^{-1}}$ pour lire le catalogue.

> [!METHODE]
> L’énergie de déformation est le travail de mise en tension. Dans le modèle $F=kx$, l’aire sous la courbe effort-flèche est celle d’un triangle, d’où le facteur $\tfrac12$. Dans le calcul en joules, exprimer la flèche en mètres et la raideur en newtons par mètre.

### Q4.2

> [!INDICATION]
> Examiner simultanément les colonnes R et Sn du catalogue de DT11. Appliquer la même flèche aux deux références admissibles dans la loi d’effort.

#### Solution

On cherche une raideur d’au moins $0{,}128\,\mathrm{N\,mm^{-1}}$ et une course admissible d’au moins $12{,}5\,\mathrm{mm}$. Le ressort de $0{,}21\,\mathrm{N\,mm^{-1}}$ est limité à $11{,}69\,\mathrm{mm}$. Les modèles moins raides que $0{,}128\,\mathrm{N\,mm^{-1}}$ fournissent une énergie élastique insuffisante.

$$F=kx$$

| Ressort retenu (DT11) | Raideur en N/mm | Course maximale en mm | Effort à 12,5 mm selon le modèle |
| --- | ---: | ---: | ---: |
| **E00940100440M** | 0,16 | 14,98 | **2,00 N** |
| **E00940100500M** | 0,14 | 18,54 | **1,75 N** |

> [!PIEGE]
> Comparer la flèche à Sn, la course maximale. Ln désigne la longueur totale sous la charge maximale. Pour calculer l’effort dans le modèle du sujet, multiplier une raideur en N/mm par une flèche en mm.

### Q4.3

> [!INDICATION]
> Associer la course de la crémaillère à la longueur d’un arc au cercle primitif. Écrire la relation en radians avant la conversion demandée.

#### Solution

Pour FT22, au contact primitif du secteur et de la crémaillère, la course $s$ correspond à l’arc de rayon $D_p/2$. L’angle en radians s’écrit donc

$$\alpha=\frac{2s}{D_p}$$

avec $s=12{,}5\,\mathrm{mm}$ et $D_p=6\,\mathrm{mm}$.

$$\alpha\simeq4{,}17\,\mathrm{rad}$$

$$\boxed{\alpha\simeq239^\circ}$$

### Q4.4

> [!INDICATION]
> Calculer d’abord combien de dents aurait le secteur s’il faisait un tour complet. Utiliser ensuite la fraction de tour parcourue pendant l’armement.

#### Solution

Le module du secteur est $m_g=0{,}5\,\mathrm{mm}$. La roue complète fictive aurait

$$Z_f=\frac{D_p}{m_g}$$

$$Z_f=12$$

D’après DT10, le nombre de dents apparentes correspondant à l’angle calculé est donné par

$$Z_a=Z_f\frac{\alpha}{360^\circ}$$

Le calcul donne $Z_a\simeq7{,}96$. On retient **8 dents apparentes**, soit un secteur denté de $240^\circ$ selon la relation de DT10.

> [!METHODE]
> On peut aussi prendre le pas de la denture $p=\pi m_g$ et diviser la course par ce pas. Ce calcul mesure le nombre d’intervalles de denture nécessaires. Retenir un entier qui couvre au moins la course nominale.

### Q4.5

> [!INDICATION]
> Relier déplacement, durée et vitesse constante. Employer la durée maximale admise pour trouver la vitesse minimale.

#### Solution

À vitesse supposée constante, la crémaillère doit parcourir $s=12{,}5\,\mathrm{mm}$ en au plus $t_{\max}=2\,\mathrm{s}$.

$$v_{\mathrm{crém,min}}=\frac{s}{t_{\max}}$$

$$\boxed{v_{\mathrm{crém,min}}=6{,}25\,\mathrm{mm\,s^{-1}}}$$

### Q4.6

> [!INDICATION]
> Remonter de la crémaillère au moteur en passant par le rayon primitif, la roue à vis et le réducteur.

> [!INDICATION]
> Un tour de vis fait avancer la roue d’autant de dents que la vis compte de filets. En déduire le rapport de cet étage à partir de TD2.

#### Solution

Le réducteur divise la vitesse du moteur par 26. La vis à un filet et la roue de 49 dents la divisent encore par 49. Le secteur denté tourne à la vitesse de cette roue. Avec $r_p=3\,\mathrm{mm}$, on écrit

$$v_{\mathrm{crém}}=r_p\frac{\omega_m}{26\times49}$$

$$\omega_{m,\min}=\frac{26\times49}{r_p}v_{\mathrm{crém,min}}$$

$$\boxed{\omega_{m,\min}\simeq2{,}65\times10^3\,\mathrm{rad\,s^{-1}}}$$

La conversion $N_m=60\omega_m/(2\pi)$ donne **environ $25\,300\,\mathrm{tr\,min^{-1}}$**.

> [!PIEGE]
> Les deux rapports sont inférieurs à 1 quand on calcule la vitesse de sortie à partir de celle du moteur. Lorsqu’on remonte vers le moteur, on divise par ces rapports. La relation entre la vitesse de la crémaillère et celle du secteur fait intervenir le rayon primitif.

### Q4.7

> [!INDICATION]
> Calculer la puissance utile avec la vitesse de Q4.5 et l’effort de fin d’armement donné dans le TD. Remonter la chaîne en tenant compte des quatre rendements.

#### Solution

Les quatre rendements mécaniques se multiplient.

$$\eta_g=\eta_{\mathrm{réd}}\eta_{\mathrm{vis}}\eta_{\mathrm{pignon}}\eta_{\mathrm{guidages}}$$

$$\boxed{\eta_g=0{,}084}$$

Avec l’effort maximal imposé $F_{\mathrm{crém}}=2\,\mathrm{N}$, la puissance utile à la crémaillère vaut $12{,}5\,\mathrm{mW}$. La puissance mécanique à fournir à l’arbre du moteur est

$$P_m=\frac{F_{\mathrm{crém}}v_{\mathrm{crém,min}}}{\eta_g}$$

$$\boxed{P_m\simeq0{,}149\,\mathrm{W}}$$

> [!METHODE]
> Un rendement global inférieur à 1 impose une puissance amont supérieure à la puissance utile pour le même mouvement. L’effort maximal donne le besoin de puissance en fin d’armement avec l’hypothèse de vitesse constante.

### Q4.8

> [!INDICATION]
> Utiliser la relation de puissance à l’arbre du moteur. Exprimer d’abord la vitesse en radians par seconde.

#### Solution

$$C_m=\frac{P_m}{\omega_{m,\min}}$$

$$\boxed{C_m\simeq0{,}0561\,\mathrm{mN\,m}}$$

> [!PIEGE]
> L’axe horizontal de DR2 est gradué en millinewtons-mètres. Un millinewton-mètre représente $10^{-3}\,\mathrm{N\,m}$. Convertir avant de placer le point de fonctionnement.

### Q4.9

> [!INDICATION]
> Partir du couple imposé sous Q4.8 sur l’axe horizontal de DR2. Suivre la courbe de vitesse jusqu’à l’échelle correspondante.

#### Solution

Tracer sur DR2 la verticale d’abscisse $C_m=0{,}056\,\mathrm{mN\,m}$, puis projeter son intersection avec la courbe décroissante $N(C_m)$ sur l’axe de gauche.

$$\boxed{N_{m,\mathrm{charge}}\simeq47\,000\,\mathrm{tr\,min^{-1}}}$$

> [!METHODE]
> Lorsque plusieurs courbes partagent une abscisse, associer d’abord chaque courbe à son axe et à son unité. Sur DR2, le courant et le rendement ont deux graduations distinctes à droite.

### Q4.10

> [!INDICATION]
> Lire aussi la vitesse du moteur en l’absence de couple sur DR2. Former la moyenne indiquée dans l’énoncé.

> [!INDICATION]
> Réutiliser la transmission de Q4.6 avec cette vitesse moyenne pour obtenir la distance parcourue par la crémaillère en une seconde.

#### Solution

La courbe de DR2 donne environ $56\,000\,\mathrm{tr\,min^{-1}}$ à couple nul. En suivant l’hypothèse de moyenne imposée par l’énoncé,

$$\overline N_m=\frac{N_{m,0}+N_{m,\mathrm{charge}}}{2}$$

$$\overline N_m\simeq51\,500\,\mathrm{tr\,min^{-1}}$$

Avec $\overline N_m$ en tours par minute, le temps pour parcourir $s$ à la vitesse moyenne de la crémaillère est

$$t_{\mathrm{arm}}=\frac{60\,s\,(26\times49)}{\pi D_p\,\overline N_m}$$

$$\boxed{t_{\mathrm{arm}}\simeq0{,}98\,\mathrm{s}}$$

On retrouve ce temps en divisant la course par la vitesse moyenne de la crémaillère, d’environ $12{,}7\,\mathrm{mm\,s^{-1}}$. Les deux vitesses sont proportionnelles car le rayon primitif et les rapports de transmission restent constants.

### Q4.11

> [!INDICATION]
> Traduire la cadence exigée en durée maximale d’un cycle. Identifier l’étape du cycle dont la durée a été calculée.

#### Solution

**La chaîne cinématique satisfait le critère de cadence de FP1 dans le modèle du sujet.** Il reste environ une seconde pour la libération de la bille et le retour à l’attente avant d’atteindre la durée maximale de deux secondes par cycle.

Pour la portée, le ressort retenu stocke une énergie de déformation $E_{\mathrm{ressort}}=\tfrac12 k s^2$, soit $0{,}0125\,\mathrm{J}$ à pleine course. Cela couvre les $0{,}0106\,\mathrm{J}$ requis à Q1.2 dans le modèle sans pertes. La validation des $6\,\mathrm{m}$ en fonctionnement dépend du rendement de la percussion.

## Activité 5 — Choix de l’interface de commande permettant le pilotage du moteur

Q1 fonctionne en interrupteur dans la commande du moteur. Quand il conduit en saturation, son courant de base passe par $R_{10}$ et son émetteur est au potentiel de la borne haute du shunt $R_{20}$. La loi des mailles doit tenir compte de ce potentiel dans le calcul de la commande de base.

### Q5.1

> [!INDICATION]
> Reprendre l’abscisse utilisée à Q4.9. Repérer cette fois l’intersection avec la courbe de courant et son axe gradué.

#### Solution

Sur la verticale de Q4.9, relever l’ordonnée de la courbe croissante $I(C_m)$ sur l’échelle de droite en milliampères.

$$\boxed{I_{\max}\simeq0{,}20\,\mathrm{A}}$$

Cette valeur correspond à la fin d’armement. Le bref appel de courant au démarrage est repéré séparément sur DT8.

### Q5.2

> [!INDICATION]
> Identifier sur DR3 la résistance parcourue par le courant mesuré. Appliquer la loi d’Ohm à son point de fonctionnement maximal.

#### Solution

La résistance de mesure du courant sur DR3 vaut $R_{20}=1\,\Omega$. Avec le courant désigné $I_M$ sur DR3,

$$V_{R20,\max}=R_{20}I_{\max}$$

$$\boxed{V_{R20,\max}\simeq0{,}20\,\mathrm{V}}$$

> [!METHODE]
> Un shunt transforme un courant en tension. DR3 indique un courant d’entrée nul vers l’amplificateur, ce qui permet de considérer la mesure comme sans prélèvement dans le modèle.

### Q5.3

> [!INDICATION]
> Lire le type de transistor sur le symbole de DR3. Parmi les références compatibles, vérifier le courant de collecteur admissible et la tenue en tension.

#### Solution

La flèche de l’émetteur de Q1 sur DR3 pointe vers l’extérieur. Q1 est donc un transistor **NPN**, placé entre le moteur et la résistance de mesure. Le BC847 est limité à $100\,\mathrm{mA}$. Le **MMBT2222A** accepte jusqu’à $1\,\mathrm{A}$ et sa tension $V_{CEO}$ de $40\,\mathrm{V}$ couvre l’alimentation de $3{,}7\,\mathrm{V}$. On choisit ce dernier.

### Q5.4

> [!INDICATION]
> Comparer la tension de la sortie Fm dans ses deux états. Chercher l’état qui polarise en direct la jonction base-émetteur.

#### Solution

Sur DR3, inscrire **niveau logique 1** sous Q1. À ce niveau, $V_o=3{,}7\,\mathrm{V}$ et la sortie fournit un courant à la base de Q1 par $R_{10}$.

### Q5.5

> [!INDICATION]
> À partir du courant moteur et de la valeur de bêta de DT14, trouver le courant de base à assurer dans le modèle du sujet.

> [!INDICATION]
> Écrire une maille de la sortie du microcontrôleur jusqu’à la masse en passant par la base et l’émetteur. Pour choisir la valeur E12, vérifier dans quel sens la résistance fait varier le courant de base.

#### Solution

D’après DT14, on prend $\beta=100$ et $V_{BE,\mathrm{sat}}=1{,}2\,\mathrm{V}$. Dans le modèle de dimensionnement du sujet, le courant de base doit atteindre

$$I_{B,\min}=\frac{I_{\max}}{\beta}$$

$$I_{B,\min}\simeq2{,}0\,\mathrm{mA}$$

En tenant compte du potentiel d’émetteur $V_{R20,\max}$,

$$R_{10,\max}=\frac{V_o-V_{BE,\mathrm{sat}}-V_{R20,\max}}{I_{B,\min}}$$

$$R_{10,\max}\simeq1{,}15\,\mathrm{k\Omega}$$

**On choisit $R_{10}=1{,}0\,\mathrm{k\Omega}$ dans la série E12.** Le courant de base vaut alors environ $2{,}3\,\mathrm{mA}$, ce que la sortie `Fm` peut fournir dans la limite de $10\,\mathrm{mA}$.

> [!PIEGE]
> La saturation impose ici une borne supérieure sur la résistance de base. Le courant maximal de la sortie du microcontrôleur donne une borne inférieure. La valeur E12 doit être comprise entre ces deux bornes.

### Q5.6

> [!INDICATION]
> Identifier la grandeur du DT2 affectée lorsque le courant pris sur la batterie augmente. Préciser à quels instants circule le courant dans R10.

#### Solution

**La commande de base ajoute une consommation pendant les phases d’armement.** Une résistance plus faible accroît le courant prélevé sur la batterie et réduit l’autonomie à usage identique. Avec $1\,\mathrm{k\Omega}$, le courant calculé reste dans la capacité de la sortie `Fm`. Le temps total passé à armer serait nécessaire pour chiffrer l’effet sur les huit minutes annoncées avec accessoires.

## Activité 6 — Choix des composants de la fonction Transformer

FS53 fournit une tension représentative du courant, FS52 l’amplifie et FS51 la compare à un seuil. En régime linéaire avec contre-réaction, le modèle idéal de l’amplificateur opérationnel donne des courants d’entrée nuls et des potentiels égaux aux deux entrées.

### Q6.1

> [!INDICATION]
> Chercher dans DT15 une structure qui amplifie une tension positive et présente une impédance d’entrée élevée.

> [!INDICATION]
> Repérer le rôle des deux résistances qui fixent le gain. La condition donnée porte sur une borne inférieure de ce gain.

#### Solution

Utiliser **un amplificateur non inverseur à deux résistances**. Sur DR3, relier $V_{R20}$ à l’entrée $+$ de l’amplificateur. Relier l’entrée $-$ à la masse par $R_g$ et à la sortie $U_{\mathrm{amp}}$ par $R_f$. La sortie alimente FS51. Le courant prélevé sur la mesure est nul dans le modèle idéal.

L’entrée inverseuse reçoit une fraction de la tension de sortie, donnée par le pont $R_f$–$R_g$.

$$V_-=\frac{R_g}{R_f+R_g}U_{\mathrm{amp}}$$

En régime linéaire, $V_-$ prend la même valeur que l’entrée non inverseuse $V_{R20}$. On en déduit le gain.

$$\frac{U_{\mathrm{amp}}}{V_{R20}}=1+\frac{R_f}{R_g}$$

Avec $R_g=10\,\mathrm{k\Omega}$ et $R_f=100\,\mathrm{k\Omega}$, le gain nominal vaut **11** et satisfait le minimum de 10. La tension amplifiée atteint environ $2{,}2\,\mathrm{V}$ au courant maximal.

### Q6.2

> [!INDICATION]
> Faire varier mentalement le courant moteur et suivre la tension sur DR3 entre FS52 et FS51. Quel éventail de valeurs cette tension peut-elle prendre ?

#### Solution

Inscrire **A** sous $U_{\mathrm{amp}}$ sur DR3. Le signal est analogique puisque la tension peut prendre tout un intervalle de valeurs en fonction du courant mesuré.

## Activité 7 — Choix des composants de la fonction Visualiser

Une DEL conduit de l’anode vers la cathode lorsqu’elle est polarisée en direct. Sa tension directe dépend du courant. Le tableau constructeur donne un point de fonctionnement qui permet de calculer la résistance série par la loi des mailles.

### Q7.1

> [!INDICATION]
> Se placer pendant l’allumage et partir du potentiel de Lr dans cet état. Tracer un trajet de courant depuis l’alimentation en orientant la DEL dans le sens passant.

#### Solution

Câbler en série sur DR3, de l’alimentation vers la sortie, **$V_{cc}$ → $R_{30}$ → anode de D2 → cathode de D2 → `Lr`**. La résistance peut aussi se placer du côté de la cathode dans la même branche. À l’état bas, `Lr` absorbe le courant et D2 s’allume. À l’état haut, les deux extrémités de la branche sont au potentiel $V_{cc}$ et D2 s’éteint. À la fréquence de 10 Hz, la période est de 100 ms. Le temps d’allumage est la durée de l’état bas au cours de chaque période.

### Q7.2

> [!INDICATION]
> Utiliser la couleur imposée pour D2. Lire la tension directe et le courant auquel le tableau donne l’intensité lumineuse sur DT11.

#### Solution

Choisir **SML-LX1206IC-TR**, la DEL rouge du tableau DT11. Le point nominal de lecture donne

$$\boxed{I_F=20\,\mathrm{mA}}$$

$$\boxed{V_F\simeq2{,}0\,\mathrm{V}}$$

### Q7.3

> [!INDICATION]
> Écrire la maille avec la DEL allumée. La résistance reçoit la tension disponible après la chute directe de D2 et la tension de la sortie basse.

#### Solution

En prenant la tension de la sortie basse $V_{OL}$ égale à $0\,\mathrm{V}$ dans le modèle de calcul, la maille de la DEL donne

$$R_{30}=\frac{V_{cc}-V_F-V_{OL}}{I_F}$$

$$\boxed{R_{30}=85\,\Omega}$$

### Q7.4

> [!INDICATION]
> Encadrer la valeur calculée par deux valeurs E12. Pour la valeur la plus proche, recalculer le courant nominal obtenu.

#### Solution

**La valeur E12 la plus proche de $85\,\Omega$ est $82\,\Omega$.** Elle donne environ $20{,}7\,\mathrm{mA}$ dans le modèle nominal. Les $20\,\mathrm{mA}$ de DT11 correspondent au courant d’essai du tableau.

> [!METHODE]
> Pour un point nominal, on peut choisir la valeur normalisée la plus proche puis vérifier le courant. Si une donnée est une borne supérieure de courant, le calcul doit produire une borne inférieure pour la résistance.

## Activité 8 — Implantation des composants mécaniques

À l’échelle 2:1, la longueur tracée sur la feuille est le double de la longueur réelle. Les gabarits de DR4 sont déjà agrandis. Placer les axes et les points de contact avant de vérifier les contours et le volume balayé pendant l’armement.

### Q8.1

> [!INDICATION]
> Repérer le sens du tir et la surface qui appuie sur la bille. Positionner d’abord la crémaillère au repos.

> [!INDICATION]
> Placer le secteur sur la crémaillère, puis la vis sur la grande roue du même pignon double. Reporter la course à l’échelle pour délimiter les zones disponibles pour les pièces fixes.

#### Solution

En vue de côté sur DR4, le tir est dirigé vers la droite. On peut construire l’implantation suivante avec les gabarits déjà tracés à l’échelle $2:1$.

| Composant | Placement sur le document réponse |
| --- | --- |
| Crémaillère | Tracer le guidage parallèle à l’axe du canon. En position de repos, placer la face d’appui derrière la bille amenée sur cet axe, avec la denture tournée vers le pignon. Réserver vers l’arrière les $25\,\mathrm{mm}$ de course à l’échelle du dessin. |
| Pignon double | Placer le petit secteur du côté denté de la crémaillère. Son cercle primitif est tangent à la droite primitive de la crémaillère, à $6\,\mathrm{mm}$ du centre sur le dessin. En position de repos après échappement, le secteur dégage la crémaillère. Tracer la roue de 49 dents sur le même axe, avec un diamètre primitif de $29{,}4\,\mathrm{mm}$ à l’échelle du dessin. |
| Motoréducteur avec vis | Centrer la zone filetée en regard de la grande roue. Orienter la vis parallèlement à la crémaillère, avec un axe perpendiculaire à celui du pignon double. Loger le corps moteur vers l’arrière dans le plan de la grande roue. |
| Carte électronique | Tracer le rectangle de $40\,\mathrm{mm}$ sur $6\,\mathrm{mm}$ à l’échelle du dessin dans un volume fixe au-dessus du support du drone, à l’écart du débattement de la crémaillère. |

**L’implantation conserve l’alignement de la percussion, les deux engrènements et le dégagement du support Légo.** La roue de 49 dents et le secteur sont dans deux plans distincts sur le même axe.

> [!METHODE]
> Sur la vue de côté, les contours de la roue et de la crémaillère peuvent se projeter l’un sur l’autre. Repérer les deux plans de denture. Contrôler séparément le contact crémaillère-secteur et l’engrènement vis-roue, puis vérifier que la carte tient à côté de la crémaillère reculée.

## Bilan

- Pour valider une contrainte, identifier la grandeur, l’unité et le cas de charge. Dans les activités 1 et 4, cela conduit à exploiter une portée imposée puis la durée maximale laissée à un cycle.
- Pour dimensionner une chaîne mécanique, enchaîner le bilan énergétique du ressort, la géométrie primitive des engrènements, les rapports de vitesse, puis les puissances et le couple. La lecture de la caractéristique du moteur ferme la boucle entre le besoin calculé et le fonctionnement disponible.
- Pour dimensionner une chaîne électronique, passer du point de fonctionnement du moteur au shunt, à l’amplification et à la comparaison. Dans les montages à transistor et à DEL, écrire la maille au niveau logique qui fait circuler le courant avant de sélectionner la résistance normalisée.
- Pour traiter une implantation, fixer les positions fonctionnelles avant les contours. Vérifier l’échelle, les déplacements des pièces mobiles et l’accès au support du drone.

