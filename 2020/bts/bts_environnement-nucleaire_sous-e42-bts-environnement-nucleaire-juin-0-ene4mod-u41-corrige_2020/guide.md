# BTS Environnement nucléaire — sous e42 bts environnement nucleaire juin 0 — ene4mod u41 corrige 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2020/bts/bts_environnement-nucleaire_sous-e42-bts-environnement-nucleaire-juin-0-ene4mod-u41-corrige_2020/guide.md) |

## Présentation du sujet

L’unité **U4.1 — Pré-étude et modélisation** (ENE4MOD, 4 h, coefficient 3) étudie le refroidissement du réacteur à l’arrêt. Trois questions guident l’étude. Comment mieux répartir l’exposition pendant une intervention sur un robinet ? Comment expliquer une dose cutanée élevée malgré un signal faible à distance ? Comment vérifier la puissance que les échangeurs évacuent ?

Les douze pages de la session 2020 fournissent un corrigé chiffré. Les consignes courtes qui précèdent les indications reformulent les tâches à partir des résultats disponibles. Les repères d’origine sont conservés à côté des numéros Q1 à Q34. Les calculs de durée et de dose sont des estimations propres à l’exercice.

| Partie | Travail à mener | Temps conseillé |
|---|---|---:|
| A · Q1 à Q17 | Remplir deux tableaux de doses, étalonner une mesure par ultrasons, vérifier la commande du robinet | 1 h 45 |
| B · Q18 à Q29 | Calculer les autonomies puis séparer les contributions à l’exposition | 1 h 15 |
| C · Q30 à Q34 | Établir le bilan thermique et exploiter le point de réglage du robinet | 40 min |
| Relecture | Vérifier les unités, les ordres de grandeur et les conclusions | 20 min |

Les calculs de trajet (Q5 à Q8), d’autonomie (Q19 et Q20) et de puissance thermique (Q31 et Q32) sont accessibles séparément. Les principales difficultés se trouvent dans le choix des hypothèses mécaniques et dans la comparaison de grandeurs dosimétriques. En cas de blocage, lire une indication et reprendre le calcul avant de déplier la solution.

## A — Intervention sur robinet 1 RRA 013 VP

On étudie successivement l’exposition de l’équipe, l’état de l’obturateur et la commande du robinet.

## A.1 — Étude dosimétrique prévisionnelle

**Rappel de cours.** L’étude dosimétrique prévisionnelle (EDP) additionne, pour chaque personne, les contributions de ses différents postes. Un débit en µSv/h multiplié par une durée en heures donne une dose en µSv. La dose collective tient compte de l’effectif. Son unité est ici la personne·µSv, notée H·µSv dans le document.

### Q1

**A.1.1** · Calculer les doses individuelles de A, B et C avec un coefficient d’exposition de 0,7. Tous occupent PT1 pendant l’opération 10. Ensuite, A reste en PT3 à 12 µSv/h.

| Opération | Durée (h) | Position de B et C | Débit en ce point (µSv/h) |
|---|---:|---|---:|
| 10 | 0,75 | PT1 | 140 |
| 20 | 1 | PT1 | 480 |
| 30 | 0,50 | PT2 | 480 |
| 40 | 1 | PT2 | 240 |
| 50 | 1 | PT1 | 240 |
| 60 | 1,25 | PT1 | 70 |
| 70 | 0,75 | PT1 | 70 |

> [!INDICATION]
> À chaque ligne, repérer qui se trouve à quel poste avant de choisir le débit. Deux personnes au même poste subissent chacune l’exposition de toute la phase.

> [!INDICATION]
> Prendre l’ouverture du circuit comme essai. La durée est commune aux trois intervenants, le débit dépend de leur position.

#### Solution

Pour une opération de durée $t$ au débit d’équivalent de dose $\dot H$, la contribution individuelle s’écrit

$$E=\dot H\,t\,w_T\,C_{\mathrm{expo}}.$$

Pour l’exposition uniforme du corps entier, la somme des pondérations tissulaires vaut 1. On prend donc $w_T=1$ dans cette formule globale. Le coefficient d’exposition vaut $0{,}7$. Au démontage de la partie haute, chacun reçoit $140\times 0{,}75\times 0{,}7$, soit **73,5 µSv**.

On additionne les doses des sept opérations avant d’arrondir.

| Opération | A (µSv) | B (µSv) | C (µSv) |
|---|---:|---:|---:|
| 10 · Démontage haut | 73,5 | 73,5 | 73,5 |
| 20 · Démontage bas, ouverture | 8,4 | 336 | 336 |
| 30 · Décontamination | 4,2 | 168 | 168 |
| 40 · Expertise de l’obturateur | 8,4 | 168 | 168 |
| 50 · Remontage bas, fermeture | 8,4 | 168 | 168 |
| 60 · Remontage haut | 10,5 | 61,25 | 61,25 |
| 70 · Requalification intrinsèque | 6,3 | 36,75 | 36,75 |
| **Total** | **119,7** | **1 011,5** | **1 011,5** |

À l’unité près, **A reçoit 120 µSv, B et C reçoivent chacun 1 012 µSv**.

> [!METHODE]
> À l’ouverture, A reçoit $12\times1\times0{,}7$, soit 8,4 µSv. B et C reçoivent chacun $480\times1\times0{,}7$, soit 336 µSv.

### Q2

**A.1.2** · Comparer les doses individuelles et déterminer la cible d’un partage équilibré.

> [!INDICATION]
> Distinguer la dose reçue par l’équipe de la dose que recevrait chaque personne si le partage était égal.

#### Solution

B et C cumulent les postes les plus exposés. Chacun reçoit environ 8,45 fois la dose de A. La dose collective est la somme des trois doses avant arrondi.

$$S=E_A+E_B+E_C$$

$$\boxed{S=2\,142{,}7\ \text{personnes}\cdot\mu\mathrm{Sv}}$$

Le partage égal donnerait, par personne,

$$\overline E=\frac{119{,}7+2\times1\,011{,}5}{3}.$$

On vise donc **environ 714 µSv par intervenant** pour une dose collective de **2 143 personnes·µSv**.

> [!PIEGE]
> La somme des totaux individuels arrondis donne 2 144 personnes·µSv. Le calcul avec 119,7 et deux fois 1 011,5 donne 2 142,7 personnes·µSv. C’est cette dernière valeur qui doit être arrondie pour le bilan collectif.

### Q3

**A.1.3** · Proposer une rotation entre les postes en gardant les sept opérations entières et les mêmes effectifs à chaque poste.

> [!INDICATION]
> Pour les opérations 20 à 70, une seule décision par ligne suffit. Choisir la personne affectée en PT3.

> [!INDICATION]
> Comparer, pour chaque opération, la dose au poste le plus exposé et celle de PT3. Répartir les plus grands écarts entre les trois personnes.

#### Solution

On alterne les affectations au poste PT3 en conservant les durées et les effectifs à chaque poste. Après l’opération 10, les deux autres intervenants occupent le poste indiqué en troisième colonne.

| Opération | En PT3 | En PT1 ou PT2 | A (µSv) | B (µSv) | C (µSv) |
|---|---|---|---:|---:|---:|
| 10 | Personne | PT1 · A, B et C | 73,5 | 73,5 | 73,5 |
| 20 | A | PT1 · B et C | 8,4 | 336 | 336 |
| 30 | B | PT2 · A et C | 168 | 4,2 | 168 |
| 40 | C | PT2 · A et B | 168 | 168 | 8,4 |
| 50 | B | PT1 · A et C | 168 | 8,4 | 168 |
| 60 | C | PT1 · A et B | 61,25 | 61,25 | 10,5 |
| 70 | C | PT1 · A et B | 36,75 | 36,75 | 6,3 |
| **Total** | | | **683,9** | **688,1** | **770,7** |

Les trois contributions de chaque ligne sont simplement permutées. **La dose collective reste de 2 142,7 personnes·µSv** et l’écart entre les extrêmes passe de 891,8 à **86,8 µSv**.

À l’ouverture du circuit, le passage de PT1 à PT3 évite 327,6 µSv à la personne qui en bénéficie. À la requalification, la différence n’est que de 30,45 µSv. Attribuer le même nombre de passages en PT3 à chacun ne garantirait donc pas un partage équilibré.

> [!METHODE]
> Vérifier les sommes par ligne. La décontamination totalise 340,2 personnes·µSv dans les deux tableaux.

### Q4

**A.1.4** · Dresser le bilan avant et après rotation, puis interpréter la fréquence d’intervention retenue dans le cas étudié.

> [!INDICATION]
> Comparer les deux maxima avec les doses non arrondies. Examiner ensuite l’effet de la répétition d’une telle intervention sur une année.

#### Solution

Les doses individuelles arrondies sont les suivantes.

| Intervenant | EDP initiale (µSv) | EDP optimisée (µSv) |
|---|---:|---:|
| A | 120 | 684 |
| B | 1 012 | 688 |
| C | 1 012 | 771 |

La dose collective arrondie reste de **2 143 personnes·µSv**. La réduction relative du maximum vaut

$$r=\frac{E_{\max,\mathrm{initial}}-E_{\max,\text{optimisé}}}{E_{\max,\mathrm{initial}}}.$$

$$\boxed{r\simeq 23{,}8\,\%}$$

L’intervention reste fortement exposante. Pour cette équipe, le dossier retient **au plus une intervention de ce type par mois**, avec des travaux très peu exposants le reste du temps.

La baisse atteint 240,8 µSv. À raison de 770,7 µSv chaque mois, C cumulerait environ **9,25 mSv** en douze interventions.

> [!PIEGE]
> Cette fréquence est un choix d’organisation propre au dossier. Le suivi individuel doit tenir compte des autres expositions.

## A.2 — Expertise de l’obturateur

**Rappel de cours.** En échographie ultrasonore, une même sonde peut émettre l’impulsion et recevoir ses échos. Pour une propagation à vitesse constante, la longueur du trajet est proportionnelle au temps de vol. L’abscisse d’un écho renseigne sur sa position, sa hauteur sur l’amplitude du signal reçu.

### Q5

**A.2.1** · Déterminer l’épaisseur de l’obturateur à partir d’un écho de fond reçu à 4,80 µs pour une célérité de 5 900 m/s.

> [!INDICATION]
> Dessiner la face d’entrée et la face opposée. Suivre l’onde depuis l’émission jusqu’à sa réception par la sonde.

#### Solution

L’écho de fond revient après un aller-retour dans l’obturateur. La distance parcourue est $2e$. Avec une célérité de 5 900 m/s et un retard de 4,80 µs,

$$e=\frac{vt}{2}$$

$$e=\frac{5\,900\times4{,}80\times10^{-6}}{2}\ \mathrm m$$

$$\boxed{e=14{,}16\ \mathrm{mm}}$$

> [!PIEGE]
> Le produit $vt$ donne ici 28,32 mm. Cette longueur comprend le trajet de retour. La comparer directement à une cote de la pièce doublerait l’épaisseur.

### Q6

**A.2.2** · Vérifier le critère $N>e$ pour un traducteur de 10 mm de diamètre fonctionnant à 4,00 MHz.

> [!INDICATION]
> Exprimer la longueur d’onde à partir de la célérité et de la fréquence. Pour un élément circulaire, le champ proche fait intervenir le carré du diamètre.

#### Solution

Pour le traducteur circulaire de diamètre $D$ et de fréquence $f$, la longueur approchée du champ proche est

$$N\simeq\frac{D^2f}{4v}.$$

$$N\simeq\frac{(10\times10^{-3})^2\times4{,}00\times10^6}{4\times5\,900}\ \mathrm m$$

On trouve **16,9 mm**. Cette longueur dépasse les 14,16 mm d’épaisseur. **La condition $N>e$ est vérifiée.**

On peut aussi travailler en millimètres. La longueur d’onde est

$$\lambda=\frac{v}{f}.$$

Elle vaut 1,475 mm. En divisant le carré du diamètre en millimètres par $4\lambda$, on retrouve directement une longueur en millimètres.

### Q7

**A.2.3** · Compléter l’échelle des profondeurs sous les graduations temporelles de 0 à 6 µs.

> [!INDICATION]
> Reprendre la relation de la Q5 pour une profondeur quelconque. Convertir d’abord la célérité en millimètres par microseconde.

#### Solution

La célérité vaut 5,90 mm/µs. Le trajet aller-retour donne la correspondance suivante, avec $t$ en µs et $x$ en mm.

$$\boxed{x=2{,}95\,t}$$

On place les deux zéros à la verticale l’un de l’autre et on reporte les graduations suivantes.

| Temps (µs) | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profondeur (mm) | 0,00 | 2,95 | 5,90 | 8,85 | 11,80 | 14,75 | 17,70 |

Les petites divisions du graphique de la page 6 valent 0,20 µs. Chacune correspond à **0,59 mm**. La partie de l’axe des temps qui précède zéro ne représente aucune profondeur dans la pièce.

### Q8

**A.2.4** · Localiser le réflecteur dont l’écho apparaît à 1,60 µs.

> [!INDICATION]
> Compter les petites divisions à partir de zéro ou interpoler entre les deux graduations entières qui entourent l’écho.

#### Solution

Pour l’écho reçu à 1,60 µs,

$$x=2{,}95\times1{,}60\ \mathrm{mm}.$$

Le défaut est à **4,72 mm de la face sondée**.

**Contrôle graphique.** Le retard représente huit petites divisions. La profondeur doit être comprise entre les valeurs lues à 1 et 2 µs. Elle représente aussi le tiers de l’épaisseur puisque le retard est le tiers de celui de l’écho de fond.

### Q9

**A.2.5** · Expliquer la difficulté de détection liée à l’axe et proposer une autre position pour la sonde.

> [!INDICATION]
> Comparer le trajet de l’onde vers l’axe et vers le défaut. Quel changement de point de vue modifierait leur ordre de rencontre ?

#### Solution

Depuis la face supérieure, l’écho de l’axe masque celui du défaut. **Le contrôle par la face inférieure** modifie le trajet acoustique et permet de distinguer l’écho du défaut.

> [!METHODE]
> Un écho de géométrie provient d’une interface prévue dans la pièce. L’absence d’un pic distinct ne suffit donc pas à exclure un défaut.

## A.3 — Requalification intrinsèque

**Rappel de cours.** Le travail d’une force constante parallèle au déplacement vaut $F\,\Delta x$. Pour un couple constant, il vaut $C\,\Delta\theta$ avec l’angle en radians. Si l’effort varie, l’aire sous la courbe effort-déplacement donne le travail. Le rendement est le rapport du travail utile au travail fourni.

### Q10

**A.3.1.1** · Déterminer l’effort du ressort de raideur 33,1 daN/mm en fin de course, à 84,0 mm.

> [!INDICATION]
> Utiliser la proportionnalité entre l’effort élastique et la compression. Choisir des unités cohérentes pour la raideur et la course.

#### Solution

La raideur de 33,1 daN/mm correspond à 331 000 N/m. Pour une compression de 84,0 mm à partir de l’état libre, la loi de Hooke donne

$$F_{\max}=k h_{\max}$$

$$F_{\max}=331\,000\times0{,}0840\ \mathrm N.$$

L’effort maximal vaut **27 804 N**, soit environ **2 780 daN**.

> [!METHODE]
> Pour convertir des daN/mm en N/m, multiplier par 10 pour le numérateur et par 1 000 pour le passage du millimètre au mètre au dénominateur. On peut vérifier le résultat en gardant les unités initiales. Le produit de 33,1 par 84,0 donne directement 2 780,4 daN.

### Q11

**A.3.1.2** · Calculer le couple maximal à exercer pour une vis au pas de 4,0 mm et un rendement de 90 %.

> [!INDICATION]
> Comparer le travail d’entrée en rotation et le travail utile en translation pour un même déplacement.

> [!INDICATION]
> Quel déplacement axial correspond à une rotation de $2\pi$ radians ?

#### Solution

La vis avance d’un pas $p$ par tour. Pour un petit angle $\mathrm{d}\theta$, son avance vaut $\mathrm{d}h=p\,\mathrm{d}\theta/(2\pi)$. En fin de course, le travail utile $F_{\max}\,\mathrm{d}h$ vaut une fraction $\eta$ du travail du couple de commande. Après simplification,

$$F_{\max}p=\eta\,2\pi C$$

$$C=\frac{F_{\max}p}{2\pi\eta}$$

$$C=\frac{27\,804\times0{,}0040}{2\pi\times0{,}90}\ \mathrm{N\,m}$$

$$\boxed{C\simeq19{,}7\ \mathrm{N\,m}}$$

**Contrôle de cohérence.** Avec une vis idéale, le couple à effort égal vaudrait environ 17,7 N·m. Les pertes imposent un couple d’entrée supérieur. Ce contrôle permet de choisir le bon sens d’application du rendement.

### Q12

**A.3.1.3** · Déterminer l’effort manuel pour un volant de diamètre 350 mm. Préciser le modèle d’action des mains.

> [!INDICATION]
> Tracer les forces tangentielles aux points de prise et additionner leurs moments autour du centre.

#### Solution

Deux efforts tangentiels opposés, appliqués aux extrémités d’un diamètre du volant, forment un couple de bras $D_V$. L’effort par main vaut alors

$$F_M=\frac{C}{D_V}.$$

Avec un diamètre de 0,350 m, on obtient **56 N par main**, soit **5,6 daN**. L’effort est faible dans cette configuration.

Les deux forces ont des sens opposés et produisent des moments de même sens. Chacune agit à une distance $D_V/2$ de l’axe.

$$C=2F_M\frac{D_V}{2}$$

> [!PIEGE]
> Pour une seule force appliquée au bord du volant, il faudrait diviser le couple par le rayon de 0,175 m. On obtiendrait environ 112 N. La valeur du dossier correspond au modèle à deux mains.

### Q13

**A.3.2** · Déterminer le nombre de tours pour la course complète.

> [!INDICATION]
> Raisonner en millimètres d’avance par tour. Distinguer ce qui fixe le déplacement de ce qui fixe l’effort.

#### Solution

À raison de 4,0 mm par tour, la course complète demande

$$n=\frac{h_{\max}}{p}$$

$$\boxed{n=21\ \text{tours}}$$

Le rendement influence le couple à fournir. La géométrie de la vis fixe l’avance. On peut vérifier la course en multipliant les 21 tours par 4,0 mm par tour.

### Q14

**A.3.3** · Vérifier si la pression du réseau de 6 bar suffit pour un piston de diamètre 280 mm.

> [!INDICATION]
> À quelle position la force à vaincre est-elle maximale ? Écrire à cette position l’équilibre entre la force de pression et l’effort du ressort.

> [!INDICATION]
> Pour obtenir des pascals, calculer la surface du disque en mètres carrés et l’effort en newtons.

#### Solution

Le piston de diamètre 280 mm a pour section utile

$$S_P=\frac{\pi D_P^2}{4}.$$

$$S_P\simeq0{,}061575\ \mathrm{m^2}$$

L’équilibre en fin de course impose la pression différentielle maximale

$$p_{\max}=\frac{F_{\max}}{S_P}.$$

$$p_{\max}\simeq451\,545\ \mathrm{Pa}$$

La pression nécessaire est d’environ **4,52 bar**, soit **4,5 bar** au dixième près. **Le réseau à 6 bar suffit** dans le modèle, avec une marge d’environ 1,48 bar.

> [!METHODE]
> Le critère se vérifie également en force. À 6 bar, le produit de la pression par la section vaut environ 36,9 kN. Cette force dépasse les 27,8 kN demandés en fin de course. Garder la section non arrondie jusqu’à la comparaison.

### Q15

**A.3.4.1** · Évaluer le travail à fournir pour comprimer le ressort sur 84,0 mm.

> [!INDICATION]
> Porter la compression en abscisse et l’effort en ordonnée. Comparer l’effort moyen à l’effort final.

#### Solution

L’effort croît linéairement de zéro à $F_{\max}$. Le travail fourni au ressort est l’aire du triangle sous la droite effort-course.

$$W=\frac12 k h_{\max}^2$$

$$W=\frac12\times331\,000\times0{,}0840^2\ \mathrm J$$

$$\boxed{W\simeq1\,168\ \mathrm J}$$

Dans le modèle linéaire sans précharge, l’effort moyen vaut 13 902 N. Multiplié par 0,0840 m, il redonne 1 167,768 J.

> [!PIEGE]
> Employer l’effort de fin de course sur tout le déplacement revient à prendre l’aire du rectangle qui contient le triangle. On surestime alors le travail d’un facteur deux.

### Q16

**A.3.4.2** · Déterminer la puissance correspondant à la pression requise en fin de course et au débit de 105 L/min.

> [!INDICATION]
> Partir du travail d’une pression qui déplace un volume de fluide. Passer du volume au débit pour obtenir la puissance.

#### Solution

Le débit de 105 L/min correspond à

$$Q_V=\frac{105\times10^{-3}}{60}\ \mathrm{m^3\,s^{-1}}.$$

Ce débit vaut **0,00175 m³/s**. À la pression de fin de course, la puissance est

$$P=p_{\max}Q_V$$

$$P\simeq451\,545\times0{,}00175\ \mathrm W$$

$$\boxed{P\simeq790\ \mathrm W}$$

**Rappel de cours.** À pression différentielle constante, le travail vaut $p\,\Delta V$. En divisant par la durée, on obtient $P=pQ_V$. Un pascal multiplié par un mètre cube par seconde donne un watt.

On emploie la pression nécessaire au piston, environ 4,52 bar. Les 6 bar caractérisent la pression disponible sur le réseau.

### Q17

**A.3.4.3** · Retrouver la durée estimée par le bilan énergétique et préciser son hypothèse.

> [!INDICATION]
> Identifier la grandeur qu’il faut supposer constante pour déduire un temps d’un travail et d’une puissance.

#### Solution

Si les 790 W sont intégralement transmis au ressort à puissance constante, le bilan énergétique donne

$$t=\frac{W}{P}.$$

$$t\simeq\frac{1\,168}{790}\ \mathrm s$$

On retrouve l’estimation de **1,5 s** du dossier sous cette hypothèse.

**Vérification du modèle.** En Q16, les 790 W correspondent à la fin de course. Si le débit effectif au piston reste constant et sert entièrement au déplacement, la durée dépend du volume balayé.

$$t_V=\frac{S_P h_{\max}}{Q_V}$$

$$t_V\simeq\frac{0{,}061575\times0{,}0840}{0{,}00175}\ \mathrm s$$

On obtient alors **2,96 s**. Dans ce second modèle, le piston avance à vitesse constante et la force du ressort croît linéairement. La puissance mécanique moyenne vaut la moitié de celle de fin de course. Cela explique le facteur deux entre les deux durées.

## B — Interventions sur les échangeurs RRA / RRI

Deux études se succèdent. La première porte sur l’air consommé par les équipements ventilés. La seconde met en relation le temps d’exposition, la nature des rayonnements et la distance à la contamination.

## B.1 — Décontamination chimique en TEV

**Rappel de cours.** Un litre normal (NL) désigne un litre de gaz ramené aux conditions de référence. À température constante, le modèle du gaz parfait donne un produit pression-volume constant pour une même quantité de gaz. Les volumes ramenés aux mêmes conditions s’additionnent.

### Q18

**B.1.1** · Retrouver le volume d’air ramené aux conditions de référence avec une capacité unitaire de 6,0 L et les pressions de 300 et 220 bar.

> [!INDICATION]
> Calculer séparément la quantité d’air correspondant à chaque pression. Vérifier ce que les deux pressions doivent représenter pour que les quantités puissent s’ajouter.

#### Solution

Pour retrouver le volume annoncé, on interprète les deux pressions comme celles de deux réserves de 6,0 L, l’une à 300 bar et l’autre à 220 bar. Dans un modèle isotherme simplifié, que le dossier n’énonce pas, on ramène les deux quantités d’air à la pression de référence $p_0$ de 1 bar.

$$V'=\frac{V(p_1+p_2)}{p_0}$$

$$V'=6{,}0\times\frac{300+220}{1}\ \mathrm{NL}$$

$$\boxed{V'=3\,120\ \mathrm{NL}}$$

La première réserve donne 1 800 NL et la seconde 1 320 NL. L’autonomie calculée à partir de leur somme est une autonomie théorique sans réserve de sécurité ni correction de gaz réel.

> [!PIEGE]
> Si les deux pressions décrivaient les états successifs d’une seule bouteille, la variation de quantité d’air correspondrait à 480 NL. Le résultat du document implique que les deux stocks sont cumulés.

### Q19

**B.1.2** · Calculer l’autonomie d’une TEV alimentée à 950 NL/min. Donner aussi le temps en minutes et secondes.

> [!INDICATION]
> Choisir l’ordre de la division en s’aidant des unités. Pour les secondes, repartir de la partie décimale du résultat complet.

#### Solution

La tenue consomme 950 NL/min. Son autonomie théorique vaut

$$t_1=\frac{V'}{Q_{\mathrm{TEV}}}.$$

$$t_1=\frac{3\,120}{950}\ \mathrm{min}$$

On trouve **3,3 min**, soit **3 min 17 s** en convertissant le quotient avant arrondi.

> [!METHODE]
> Seule la partie décimale de 3,2842 min se multiplie par 60. Un arrondi prématuré à 3,3 min donnerait 3 min 18 s.

### Q20

**B.1.3** · Deux TEV et un heaume ventilé (HV) à 300 NL/min sont alimentés simultanément. Recalculer l’autonomie.

> [!INDICATION]
> Faire le bilan du volume consommé par tous les équipements pendant une même minute. Le stock initial reste commun.

#### Solution

Les trois consommations simultanées s’ajoutent.

$$Q_{\mathrm{total}}=2Q_{\mathrm{TEV}}+Q_{\mathrm{HV}}$$

$$Q_{\mathrm{total}}=(2\times950+300)\ \mathrm{NL\,min^{-1}}$$

Le débit total vaut **2 200 NL/min**. L’autonomie théorique devient

$$t_2=\frac{V'}{Q_{\mathrm{total}}}.$$

$$t_2=\frac{3\,120}{2\,200}\ \mathrm{min}$$

On dispose de **1,4 min**, soit environ **1 min 25 s**.

**Ordre de grandeur.** Le débit total dépasse le double du débit initial. Les 85 s obtenues sont bien inférieures à la moitié des 197 s de la Q19.

## B.2 — Incidence dosimétrique

**Rappel de cours.** L’activité, en becquerels, compte des désintégrations par seconde. La dose absorbée, en grays, mesure une énergie déposée par unité de masse. La dose équivalente pondère cette dose selon le rayonnement. La dose efficace tient aussi compte de la sensibilité des tissus. Ces deux dernières grandeurs s’expriment en sieverts.

### Q21

**B.2.1** · Évaluer la dose interne correspondant à une minute à 10 LDCA. L’exposition de référence est de 2 000 h à 1 LDCA pour 20 mSv.

> [!INDICATION]
> La LDCA sert ici d’unité de concentration dans l’air. Comparer les produits concentration-durée.

> [!INDICATION]
> Exprimer la minute en heures avant de faire le rapport des durées.

#### Solution

À conditions d’inhalation identiques, la dose est proportionnelle au produit de l’activité volumique par la durée.

$$E_{\mathrm{int}}=E_{\mathrm{ref}}\frac{A_V}{A_{V,\mathrm{ref}}}\frac{t}{t_{\mathrm{ref}}}$$

Pour une minute à 10 LDCA,

$$E_{\mathrm{int}}=20\,000\times10\times\frac{1}{60\times2\,000}\ \mu\mathrm{Sv}.$$

$$\boxed{E_{\mathrm{int}}\simeq1{,}7\ \mu\mathrm{Sv}}$$

Le raisonnement par proportionnalité est donc correct pour l’inhalation considérée.

**Autre calcul.** Une heure à 1 LDCA correspond à 10 µSv dans ce modèle. À 10 LDCA, le débit associé vaut donc 100 µSv/h. Une minute en représente un soixantième.

> [!PIEGE]
> Cette estimation concerne la voie interne. Une particule qui reste sur la peau irradie aussi les tissus localement. Il faut une évaluation distincte pour cette exposition.

### Q22

**B.2.2** · Expliquer comment exploiter les photons gamma de 1 173 et 1 333 keV pour identifier le contaminant.

> [!INDICATION]
> Distinguer la position d’un pic sur l’axe des énergies et le nombre d’événements enregistrés dans ce pic.

#### Solution

Les niveaux d’énergie du noyau sont discrets. Lors d’une transition gamma, l’énergie du photon émis correspond, au recul près, à la différence entre les deux niveaux. Le spectre présente donc des **raies caractéristiques**. Les deux raies à 1 173 et 1 333 keV permettent d’identifier le **cobalt 60**.

Le cobalt 60 se désintègre par émission $\beta^-$ en nickel 60 excité. Le noyau fils émet les deux photons en se désexcitant. La hauteur des pics dépend aussi des conditions de mesure.

### Q23

**B.2.3** · Calculer la dose reçue par la peau au contact d’une activité de 3,4 MBq pendant 2 h. Le coefficient vaut $0{,}22\ \mu\mathrm{Sv\,h^{-1}\,Bq^{-1}}$.

> [!INDICATION]
> Avec quelles unités d’activité et de temps les facteurs du coefficient se simplifient-ils ?

#### Solution

Le coefficient de débit de dose au contact s’applique à l’activité exprimée en becquerels.

$$\dot H_{\mathrm{peau}}=A\,\dot H_{\mathrm{ref}}$$

$$\dot H_{\mathrm{peau}}=3{,}4\times10^6\times0{,}22\ \mu\mathrm{Sv\,h^{-1}}$$

Le débit vaut **748 mSv/h**. Pour deux heures de présence au contact,

$$H_{\mathrm{peau}}=\dot H_{\mathrm{peau}}\,t$$

$$\boxed{H_{\mathrm{peau}}=1\,496\ \mathrm{mSv}}$$

> [!METHODE]
> L’activité vaut 3 400 000 Bq. Après multiplication par le coefficient, il reste des µSv/h. Les 748 000 µSv/h se convertissent en 748 mSv/h. Ce n’est qu’après multiplication par la durée que l’unité de temps disparaît.

### Q24

**B.2.4** · Comparer la dose à la peau à la référence annuelle de 500 mSv et qualifier l’incident dans le cadre du dossier de 2020.

> [!INDICATION]
> Vérifier que les deux valeurs concernent le même tissu et la même grandeur dosimétrique. Calculer leur rapport.

#### Solution

Par rapport à la limite annuelle de dose équivalente à la peau de 500 mSv prise pour référence dans ce cas,

$$\frac{H_{\mathrm{peau}}}{H_{\mathrm{limite}}}=\frac{1\,496}{500}.$$

Une seule exposition représente **près de trois fois la limite annuelle**. Dans le cadre de la session 2020, il s’agit d’un **événement significatif de radioprotection (ESR)** à déclarer à l’Autorité de sûreté nucléaire (ASN) et à évaluer sur l’échelle INES. Le dossier ne fixe aucun niveau INES.

> [!PIEGE]
> Les 20 mSv de la Q21 servaient de référence au calcul d’une dose efficace interne. La Q24 porte sur une dose équivalente à la peau. Le rapport à la limite cutanée ne fournit pas à lui seul un niveau sur l’échelle INES.

## B.3 — Analyse de l’incident par le PCRP

**Rappel de cours.** Les électrons perdent progressivement leur énergie dans la matière. Leur portée dépend de leur énergie initiale et du milieu traversé. Pour les photons d’une source ponctuelle, à atténuation négligeable, le flux se répartit sur des sphères d’aire $4\pi d^2$. Il faut donc étudier séparément les deux contributions avant de les additionner.

### Q25

**B.3.1** · Estimer la portée maximale des électrons de 318 keV dans l’air de masse volumique $1{,}29\times10^{-3}\ \mathrm{g\,cm^{-3}}$. Comparer à 10 cm et 1 m.

> [!INDICATION]
> Dans la loi empirique de parcours, utiliser la valeur de l’énergie en MeV et le logarithme népérien.

> [!INDICATION]
> Le parcours massique s’exprime en grammes par centimètre carré. Quelle opération avec la masse volumique redonne une longueur ?

#### Solution

L’énergie maximale de l’émission $\beta^-$ retenue est de 318 keV. On note $u$ sa valeur numérique en MeV, soit 0,318. La relation empirique de Katz et Penfold donne l’exposant puis le parcours massique $R_m$.

$$n=1{,}265-0{,}0954\ln u$$

$$n\simeq1{,}374$$

$$R_m=0{,}412\,u^n\ \mathrm{g\,cm^{-2}}$$

$$R_m\simeq0{,}0853\ \mathrm{g\,cm^{-2}}$$

Pour une masse volumique de l’air de $1{,}29\times10^{-3}\ \mathrm{g\,cm^{-3}}$,

$$R=\frac{R_m}{\rho_{\mathrm{air}}}$$

$$\boxed{R\simeq66\ \mathrm{cm}}$$

Les électrons les plus énergétiques parcourent donc jusqu’à 66 cm : ils atteignent 10 cm, mais pas 1 m, où leur contribution est nulle.

> [!METHODE]
> La division des g/cm² par des g/cm³ donne des centimètres. La portée estimée correspond aux électrons d’énergie maximale. Une distance inférieure à cette portée ne garantit pas que tous les électrons l’atteignent.

### Q26

**B.3.2** · Déterminer le débit d’équivalent de dose bêta à 10 cm pour 3,4 MBq et une intensité de 100 %. Le débit absorbé indiqué est de 3,1 mGy/h.

> [!INDICATION]
> Identifier le facteur de pondération propre aux électrons. Distinguer la conversion du débit absorbé en débit équivalent de celle de l’activité en débit absorbé.

#### Solution

Le débit de dose absorbée de **3,1 mGy/h** et l’activité donnent le coefficient correspondant à cette géométrie.

$$k_{\beta,10}=\frac{\dot D_\beta(10\ \mathrm{cm})}{A I_\beta}$$

$$k_{\beta,10}\simeq0{,}91\ \mathrm{mGy\,h^{-1}\,MBq^{-1}}$$

Le facteur de pondération des électrons vaut $w_{R,\beta}=1$.

$$\dot H_\beta=w_{R,\beta}\,\dot D_\beta$$

$$\boxed{\dot H_\beta(10\ \mathrm{cm})\simeq3{,}1\ \mathrm{mSv\,h^{-1}}}$$

Avec un coefficient tabulé à 10 cm, on commencerait par calculer

$$\dot D_\beta(10\ \mathrm{cm})=k_{\beta,10}\,A\,I_\beta.$$

Ici, le coefficient est déduit du débit fourni. Il permet un contrôle des unités, sans vérification indépendante du débit absorbé.

### Q27

**B.3.3** · Calculer les contributions gamma à 1 m puis à 10 cm. L’activité vaut 3,4 MBq et chaque raie a une intensité voisine de 100 %.

> [!INDICATION]
> Convertir chaque énergie en MeV. Pour chaque raie, multiplier l’énergie par le nombre moyen de photons de cette énergie émis par désintégration.

> [!INDICATION]
> Déterminer le rapport des distances, puis celui des aires sur lesquelles les photons se répartissent.

#### Solution

Pour une source ponctuelle sans atténuation appréciable, on exprime $A$ en MBq, $E_i$ en MeV et $d$ en m. La relation approchée suivante donne le débit de dose absorbée de la raie $i$ en µGy/h.

$$\dot D_i(d)\simeq0{,}13\,\frac{A\,I_i E_i}{d^2}$$

Chaque raie a une intensité $I_i$ prise égale à 1.

| Raie | Énergie (MeV) | Calcul à 1 m | Débit absorbé (µGy/h) |
|---|---:|---:|---:|
| 1 | 1,173 | $0{,}13\times3{,}4\times1{,}173$ | 0,52 |
| 2 | 1,333 | $0{,}13\times3{,}4\times1{,}333$ | 0,59 |

La somme vaut environ **1,11 µGy/h à 1 m**. Pour les photons, $w_{R,\gamma}=1$. Le débit d’équivalent de dose vaut ainsi **1,1 µSv/h à 1 m**. La loi en inverse du carré de la distance donne

$$\dot H_\gamma(d_2)=\dot H_\gamma(d_1)\left(\frac{d_1}{d_2}\right)^2.$$

En passant de 1 m à 0,10 m, on multiplie la somme non arrondie par 100.

$$\boxed{\dot H_\gamma(10\ \mathrm{cm})\simeq111\ \mu\mathrm{Sv\,h^{-1}}}$$

> [!PIEGE]
> Les deux photons peuvent se succéder au cours de la même désexcitation. Attribuer 50 % à chaque raie diviserait le résultat par deux. Conserver aussi la somme de 1,107652 µGy/h jusqu’au changement de distance pour retrouver l’arrondi de 111 µSv/h.

### Q28

**B.3.4** · Calculer le débit total dû à la source aux deux distances.

> [!INDICATION]
> Pour chaque distance, vérifier d’abord si les électrons peuvent contribuer. Choisir ensuite une unité commune aux deux rayonnements.

#### Solution

À chaque distance, on additionne les contributions en les exprimant dans la même unité.

$$\dot H_{\beta+\gamma}=\dot H_\beta+\dot H_\gamma$$

| Distance | Bêta | Gamma | Débit total |
|---|---:|---:|---:|
| 10 cm | 3,1 mSv/h | 0,111 mSv/h | **3,2 mSv/h** |
| 1 m | Négligeable | 1,1 µSv/h | **1,1 µSv/h** |

À 10 cm, on additionne 3 100 et 111 µSv/h, soit environ 3 200 µSv/h à la précision des données. À 1 m, seule la contribution gamma subsiste. Le débit ambiant servira de comparaison en Q29.

### Q29

**B.3.5** · Confronter les deux résultats à un débit ambiant de 50 µSv/h et expliquer la dose cutanée de la Q23.

> [!INDICATION]
> Diviser le supplément dû à la source par le débit de fond. Examiner quel rayonnement change le plus entre les deux distances.

#### Solution

À 1 m, le supplément de 1,1 µSv/h représente 2,2 % du débit ambiant de 50 µSv/h. **La contamination se confond avec le fond** dans les conditions de contrôle du dossier.

À 10 cm, les 3 200 µSv/h dus à la contamination représentent environ 64 fois le fond. **La contamination est alors facilement décelable** avec un contaminamètre ou un radiamètre adapté. Au contact, **les électrons bêta dominent la dose à la peau**. La contribution des photons gamma y est comparativement faible.

> [!METHODE]
> À 10 cm, les électrons représentent environ 97 % du débit calculé pour la source. À 1 m, la disparition de cette composante explique le faible contraste avec le fond. Une limite de détection chiffrée exigerait aussi les caractéristiques du détecteur et la durée de mesure.

## C — Requalification fonctionnelle

On contrôle d’abord la chaleur évacuée par le fluide. Le dernier calcul relie ensuite le débit souhaité à la course du robinet.

## C.1 — Performance des échangeurs RRA / RRI

**Rappel de cours.** En régime permanent, sans changement d’état et à capacité thermique massique constante, un kilogramme de fluide qui se refroidit de $\Delta T$ cède l’énergie $c_p\Delta T$. La masse qui traverse l’échangeur en une seconde détermine la puissance transférée.

### Q30

**C.1.1** · Retrouver la surface d’échange à partir de 479 tubes de longueur 2 372 mm et de diamètres 18 et 21 mm. Préciser la longueur active prise en compte.

> [!INDICATION]
> Imaginer le manteau d’un tube déroulé en rectangle. Déterminer ses dimensions en utilisant le diamètre moyen.

> [!INDICATION]
> Calculer d’abord la surface correspondant à une seule longueur sur les 479 tubes, puis identifier le multiplicateur nécessaire au total du dossier.

#### Solution

Les diamètres intérieur et extérieur valent respectivement 18 et 21 mm. On utilise leur moyenne.

$$D_M=\frac{D_I+D_E}{2}$$

$$D_M=19{,}5\ \mathrm{mm}$$

Pour 479 tubes et une longueur de 2,372 m, la surface latérale correspondant à une longueur par tube vaut

$$S_L=N\pi D_M L.$$

$$S_L\simeq479\times\pi\times0{,}0195\times2{,}372\ \mathrm{m^2}$$

On obtient 69,6 m². La surface totale retenue dans le document correspond à **deux longueurs actives équivalentes** par tube compté. La géométrie qui justifie ce doublement n’est pas précisée.

$$S=2S_L$$

$$\boxed{S\simeq139{,}2\ \mathrm{m^2}}$$

> [!PIEGE]
> La section circulaire sert au calcul d’écoulement, alors que l’échange thermique se compte sur la surface latérale. Le dossier retient 4,744 m de longueur active par tube compté, sans préciser la géométrie qui la justifie.

### Q31

**C.1.2** · Calculer la puissance évacuée de 150 à 142 °C. Le débit vaut 910 m³/h, la masse volumique 917 kg/m³ et la capacité thermique massique 4,31 kJ/(kg·K).

> [!INDICATION]
> Commencer par la masse d’eau qui traverse l’échangeur chaque seconde. Déterminer ensuite l’énergie cédée par un kilogramme.

> [!INDICATION]
> Une variation de 1 °C correspond à une variation de 1 K. Choisir le sens de soustraction qui donne une puissance cédée positive.

#### Solution

Le débit volumique de 910 m³/h vaut environ 0,253 m³/s. Pour une masse volumique de 917 kg/m³, le débit massique est

$$Q_M=\rho Q_V$$

$$Q_M=917\times\frac{910}{3\,600}\ \mathrm{kg\,s^{-1}}.$$

Il vaut environ **232 kg/s**. On conserve la valeur non arrondie pour le bilan thermique. La capacité thermique massique vaut 4 310 J/(kg·K). Le fluide chaud se refroidit de 150 à 142 °C.

$$\Phi=Q_M c_p(\theta_{CE}-\theta_{CS})$$

$$\Phi=917\times\frac{910}{3\,600}\times4\,310\times8\ \mathrm W$$

$$\Phi\simeq7\,992\,368\ \mathrm W$$

La puissance évacuée est de **8,0 MW**.

**Contrôle des unités.** Le débit massique vaut environ 231,80 kg/s et chaque kilogramme cède 34,48 kJ. Le produit s’exprime en kJ/s, donc en kW. On attend un ordre de grandeur de 8 000 kW. La surface calculée en Q30 n’intervient pas dans ce bilan sur le fluide.

### Q32

**C.1.3** · Recalculer la puissance lorsque la température de sortie est ramenée à 140 °C.

> [!INDICATION]
> Repérer les facteurs communs dans les deux bilans thermiques. Comparer les écarts de température pour prévoir le sens de variation de la puissance.

#### Solution

À débit et capacité thermique massique inchangés, la chute de température passe à 10 K.

$$\Phi'=Q_M c_p(\theta_{CE}-\theta'_{CS})$$

$$\Phi'=917\times\frac{910}{3\,600}\times4\,310\times10\ \mathrm W$$

$$\Phi'\simeq9\,990\,460\ \mathrm W$$

La puissance de référence est de **10,0 MW**.

On peut contrôler le résultat sans reprendre la conversion du débit. Le rapport des puissances est celui des chutes de température.

$$\frac{\Phi'}{\Phi}=\frac{150-140}{150-142}$$

La puissance de référence est donc 1,25 fois la puissance mesurée.

### Q33

**C.1.4** · Évaluer la perte relative de puissance et conclure sur le besoin de nettoyage.

> [!INDICATION]
> Choisir comme dénominateur la puissance qui serait disponible dans l’état de référence. Relier ensuite la chaleur extraite au rôle du circuit RRA.

#### Solution

Le déficit atteint environ 2,0 MW. Rapporté à la puissance de référence, il représente

$$\delta=\frac{\Phi'-\Phi}{\Phi'}.$$

$$\delta=\frac{10-8}{10}$$

La **perte de 20 %** justifie le nettoyage des échangeurs pour rétablir la capacité d’évacuation de la chaleur résiduelle. Cette capacité participe à la fonction fondamentale de sûreté **refroidissement**.

> [!PIEGE]
> La perte rapportée à 10 MW vaut 20 %. Pour passer de 8 à 10 MW, la hausse nécessaire, rapportée à 8 MW, vaut 25 %. Les deux calculs portent sur le même écart de 2 MW avec des bases différentes.

## C.2 — Réglage du robinet RRA 013 VP

La caractéristique du robinet relie le débit relatif à la course relative. Le document en donne un seul point, exprimé en pourcentages.

### Q34

**C.2** · Déterminer la course pour 300 m³/h, avec un débit de référence de 910 m³/h et une course maximale de 84,0 mm.

> [!INDICATION]
> Passer du débit en m³/h au débit relatif. Utiliser ensuite le repère fourni dans le dossier avant de convertir un pourcentage de course en millimètres.

#### Solution

Pour un débit demandé de 300 m³/h et un débit de référence de 910 m³/h, le débit relatif vaut

$$q=\frac{Q_V}{Q_{V,\mathrm{contour}}}.$$

$$q=\frac{300}{910}$$

Le quotient vaut environ 0,3297. Le document associe **33 % du débit de référence** à **10 % de la course**. Le dossier donne directement cette correspondance, sans courbe ni interpolation. Pour une course totale de 84,0 mm,

$$h=0{,}10\,h_{\max}$$

$$\boxed{h=8{,}4\ \mathrm{mm}}$$

**Lecture du repère fourni.** Le dossier ne donne aucune courbe. Le point fourni suffit pour la demande étudiée : son pourcentage de course s’applique directement à la course totale.

> [!PIEGE]
> Multiplier directement 84,0 mm par la fraction de débit supposerait une proportionnalité entre débit et course. Le point fourni exclut cette hypothèse.

## Bilan

Trois vérifications permettent de contrôler les résultats essentiels.

- **Dosimétrie.** Additionner les doses par intervenant puis par opération. Les deux sommes doivent donner 2 142,7 personnes·µSv pour chacune des répartitions. La rotation réduit le maximum individuel.
- **Rayonnements.** Vérifier les unités avant de rapprocher les résultats. Les 1,7 µSv concernent l’inhalation, les 1 496 mSv la peau au contact. La portée des électrons explique pourquoi le faible signal à 1 m ne permet pas d’écarter une forte exposition cutanée.
- **Échange thermique.** Refaire la comparaison avec les seules chutes de température. Le fluide perd 8 K au lieu de 10 K. Il évacue donc 80 % de la puissance de référence.

Pour réviser, reprendre les couples de questions **Q15 et Q17** sur la différence entre force finale et force moyenne, puis **Q33 et Q34** sur le choix d’une référence pour un pourcentage. Pour chaque résultat, préciser la grandeur calculée, son unité et l’hypothèse qui rend l’interprétation possible.
