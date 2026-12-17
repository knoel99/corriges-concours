# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/864ec4be29504c607a9bae7b65984a8f31ea8bd4#diff-573df15e57da3dbc102a20bfd46c4379352c8e1c06098261f0bb69167db72e48) |

## Présentation du sujet

L’épreuve du 17 juin 2026 dure 3 h 30. Les durées indicatives sont de 2 h 30 en sciences de l’ingénieur et de 1 h en sciences physiques. Les deux parties se rendent sur des copies distinctes. Le sujet autorise la calculatrice en mode examen ou une calculatrice sans mémoire. Les documents réponses DR1 et DR2 accompagnent la copie de sciences de l’ingénieur.

- **Robot caddie, avancement (Q1.1 à Q1.6).** La géométrie de la pente et la dynamique donnent l’effort à fournir. La chaîne de puissance permet ensuite de remonter de la roue au moteur.
- **Robot caddie, autonomie (Q1.7 à Q1.12).** On identifie les grandeurs de puissance aux interfaces, puis on exploite les courbes de courant et de puissance pour comparer simulation, calcul et autonomie.
- **Robot caddie, gestion de la batterie (Q1.13 à Q1.18).** La tension est adaptée par un pont diviseur, puis numérisée. Le code sert à commander les voyants et à communiquer avec l’application.
- **Sciences physiques.** L’exercice A traite l’atténuation géométrique et les niveaux sonores. L’exercice B fait passer des lois de Kepler sur une ellipse à la dynamique d’une orbite circulaire.

En sciences de l’ingénieur, les calculs directs de Q1.2 et Q1.8 sont rapides. Prévoir davantage de temps pour la projection de Q1.3, le passage roue–moteur de Q1.5 et les tests aux seuils de Q1.16. Garder quelques minutes pour le report des réponses dans DR1 et DR2. En sciences physiques, on peut réserver environ 25 min à l’acoustique, 30 min à l’orbite et 5 min à la relecture.

## Partie 1 — Sciences de l’ingénieur — Robot caddie

Les trois sous-parties évaluent des critères du cahier des charges. Revenir au diagramme des exigences en fin de sous-partie permet d’associer les calculs à la fonction étudiée.

## Sous-partie 1 — Étude de l’avancement du robot

**Rappel de cours.** La résultante des forces extérieures sur le système est le produit de sa masse par l’accélération de son centre de masse. Sur un plan incliné, projeter la résultante suivant la pente donne la composante qui fait varier la vitesse.

**Rappel de cours.** En translation, la puissance mécanique est le produit scalaire de la force par la vitesse. En rotation, pour une action autour de l’axe de rotation, on utilise le couple et la vitesse angulaire. Le rendement d’un réducteur relie la puissance mécanique qu’il délivre à celle qu’il reçoit.

### Q1.1

> [!INDICATION]
> Repérer l’exigence sur l’avancement en pente. Dans le triangle de la figure 3, identifier les côtés opposé et adjacent à l’angle de la pente.

#### Solution

L’exigence 1.3.2 indique une pente maximale de **16 %**, soit 16 m de dénivelé pour 100 m parcourus horizontalement. D’après la figure 3,

$$
\tan\alpha=\frac{16}{100}
$$

d’où $\alpha=\arctan(0{,}16)$ et **$\alpha\simeq 9{,}1^\circ$**.

### Q1.2

> [!INDICATION]
> Relier la distance parcourue en un tour au périmètre de la roue. Exprimer ensuite la vitesse de rotation à partir de la durée de ce tour.

#### Solution

En roulement sans glissement, un tour de roue fait avancer le robot d’une distance égale au périmètre $2\pi R_{\mathrm{roue}}$. Pendant ce temps, la roue tourne de $2\pi$ radians. En divisant ces deux grandeurs par la durée du tour, on obtient $V=R_{\mathrm{roue}}\omega_{\mathrm{roue}}$. Le diamètre de 48 cm donne un rayon de 0,24 m.

$$
\omega_{\mathrm{roue}}=\frac{V_{\max}}{R_{\mathrm{roue}}}
$$

$$
\boxed{\omega_{\mathrm{roue}}=8{,}75\,\mathrm{rad\,s^{-1}}}
$$

> [!PIEGE]
> Dans la relation de roulement, utiliser le rayon en mètres et exprimer la vitesse angulaire en radians par seconde.

### Q1.3

> [!INDICATION]
> Isoler le robot avec sa charge. Choisir un axe qui permette de projeter directement l’accélération.

> [!INDICATION]
> Sur l’axe montant, donner un signe à chaque force. Pour le poids, s’aider de l’angle entre la verticale et la normale au support.

#### Solution

On projette le théorème de la résultante dynamique sur l’axe de la pente orienté vers le haut. La réaction normale a une projection nulle. L’angle entre la verticale et la normale au support vaut $\alpha$. Sur l’axe montant, le poids a pour projection $-mg\sin\alpha$. Les résistances au roulement et à l’air ont également des projections négatives.

$$
ma=F_{\mathrm{motrice}}-mg\sin\alpha-R_r-R_a
$$

$$
F_{\mathrm{motrice}}=ma+mg\sin\alpha+C_rmg+\frac12\rho SC_xV^2
$$

Avec la masse totale de 41 kg, la vitesse maximale de $2{,}1\,\mathrm{m\,s^{-1}}$ et l’angle de Q1.1 gardé sans arrondi, les contributions de l’accélération, du poids, du roulement et de la traînée sont respectivement d’environ 8,2 N, 63,55 N, 8,04 N et 0,67 N.

$$
\boxed{F_{\mathrm{motrice}}\simeq 80{,}5\,\mathrm{N}}
$$

> [!METHODE]
> Le terme de roulement conserve l’expression $C_rmg$ fournie par le sujet. C’est la projection du poids qui fait apparaître le sinus de l’angle de la pente dans le bilan.

### Q1.4

> [!INDICATION]
> Utiliser la valeur d’effort imposée après Q1.3. Identifier la formule de la puissance d’une force qui agit dans le sens du déplacement.

#### Solution

La force motrice et la vitesse sont colinéaires et de même sens. Pour la force totale de 80 N imposée pour la suite,

$$
P_{\mathrm{motrice}}=F_{\mathrm{motrice}}V_{\max}
$$

$$
\boxed{P_{\mathrm{motrice}}=168\,\mathrm{W}}
$$

Chaque roue fournit la moitié de cette puissance, soit 84 W, dans la situation rectiligne symétrique.

### Q1.5

> [!INDICATION]
> Partir de la force totale, puis déterminer l’effort fourni par l’une des roues et son effet autour de l’axe de rotation.

> [!INDICATION]
> Écrire le rendement en fonction des deux produits couple–vitesse du réducteur et utiliser le rapport de réduction pour simplifier.

#### Solution

Les deux roues se partagent la force motrice en ligne droite. Le couple en sortie d’un réducteur vaut

$$
C_{\mathrm{roue}}=\frac{F_{\mathrm{motrice}}}{2}R_{\mathrm{roue}}
$$

$$
\boxed{C_{\mathrm{roue}}=9{,}6\,\mathrm{N\,m}}
$$

Pour remonter au moteur, on exprime la vitesse angulaire de la roue en fonction de celle du moteur.

$$
\omega_{\mathrm{roue}}=r\omega_{\mathrm{moteur}}
$$

Avec $\eta=0{,}90$, le rapport des puissances s’écrit

$$
\eta=\frac{C_{\mathrm{roue}}\omega_{\mathrm{roue}}}{C_{\mathrm{moteur}}\omega_{\mathrm{moteur}}}
$$

$$
C_{\mathrm{moteur}}=\frac{r C_{\mathrm{roue}}}{\eta}
$$

La figure 4 donne $r=1/35$. On obtient

$$
\boxed{C_{\mathrm{moteur}}\simeq 0{,}30\,\mathrm{N\,m}}
$$

> [!METHODE]
> Le réducteur diminue la vitesse angulaire et augmente le couple à sa sortie. Écrire d’abord les puissances permet de placer le rendement du bon côté du calcul.

### Q1.6

> [!INDICATION]
> Chercher dans la figure 6 la limite applicable à la grandeur calculée en Q1.5. Comparer les deux couples pour un même moteur.

#### Solution

Le couple demandé à chaque moteur est d’environ $0{,}30\,\mathrm{N\,m}$, inférieur au couple maximal constant de $0{,}655\,\mathrm{N\,m}$ indiqué figure 6. **Le couple disponible permet au robot d’avancer dans la pente de 16 % dans les conditions de l’étude. L’exigence 1.3.2 est satisfaite.**

On peut aussi comparer la puissance mécanique nécessaire à l’arbre d’un moteur à sa puissance nominale. Il faut restituer les 84 W d’une roue après les pertes du réducteur.

$$
P_{\mathrm{arbre}}=\frac{P_{\mathrm{motrice}}}{2\eta}
$$

$$
P_{\mathrm{arbre}}\simeq 93\,\mathrm{W}
$$

Cette puissance est inférieure aux 200 W nominaux du moteur.

## Sous-partie 2 — Validation des performances de la batterie

Le modèle ramène les deux moteurs à un seul moteur équivalent. Dans une chaîne de puissance, le produit d’une grandeur d’effort par une grandeur de flux s’exprime en watts. Pour passer d’une puissance à une énergie, on tient compte de sa durée d’application.

### Q1.7

> [!INDICATION]
> Suivre le trajet de la puissance en commençant à la batterie. Reconnaître à chaque liaison le domaine électrique, mécanique en rotation ou mécanique en translation.

> [!INDICATION]
> Vérifier que le produit des deux grandeurs de chaque liaison a bien l’unité d’une puissance.

#### Solution

Les échanges de puissance du DR1 se complètent dans le sens de la chaîne. La première liaison est déjà renseignée.

```text
Liaison                    Effort e              Flux f
Alimentation → modulateur  Tension batterie (V)  Courant batterie (A)
Modulateur → moteur        Tension moteur (V)    Courant moteur (A)
Moteur → transmission      Couple moteur (N·m)   Vitesse angulaire moteur
                                                 (rad·s⁻¹)
Transmission → roue        Couple roue (N·m)     Vitesse angulaire roue
                                                 (rad·s⁻¹)
Roue → déplacement         Force motrice (N)     Vitesse du robot (m·s⁻¹)
```

Le modulateur fournit toujours une puissance électrique. Le moteur assure le passage vers la rotation, la transmission adapte couple et vitesse angulaire, puis la roue relie la rotation à la translation. Au dernier port, les unités se vérifient par

$$
\mathrm{N}\cdot\mathrm{m\,s^{-1}}=\mathrm{W}
$$

### Q1.8

> [!INDICATION]
> Écrire le produit qui donne une puissance électrique. Choisir la tension disponible du côté où est alimenté le moteur équivalent.

#### Solution

Les 20 W concernent le moteur équivalent, alimenté sous 30 V en moyenne à la sortie du modulateur. Sur le plat,

$$
I_{\mathrm{moteur}}=\frac{P_{\text{élec}}}{U_{\mathrm{moteur}}}
$$

$$
\boxed{I_{\mathrm{moteur}}\simeq 0{,}67\,\mathrm{A}}
$$

### Q1.9

> [!INDICATION]
> Observer séparément le début et la fin de la courbe. Associer ces deux zones au démarrage et au déplacement à vitesse établie.

> [!INDICATION]
> Relier la force contre-électromotrice à la vitesse du moteur. Comparer le courant repéré après stabilisation à celui de Q1.8.

#### Solution

Dans le modèle électrique de la figure 7, avec la résistance du moteur $R_{\mathrm{m}}$ et la force contre-électromotrice $E$, l’équation de tension est

$$
U_{\mathrm{moteur}}=R_{\mathrm{m}}I_{\mathrm{moteur}}+E
$$

Au démarrage, la force contre-électromotrice est nulle à l’arrêt et le courant est élevé, environ 45 A sur la figure 8. Le moteur entraîne les parties mobiles en accélération et vainc les résistances. La force contre-électromotrice augmente avec la vitesse et le courant diminue. En régime établi, le roulement et la traînée exigent encore un couple, ce qui explique que le courant se stabilise à une valeur positive.

Le point repéré à 2,664 s sur la courbe donne **un courant simulé d’environ 0,61 A**, contre 0,67 A par le calcul. Le courant simulé est inférieur d’environ 0,06 A, soit 9 % de la valeur théorique.

> [!METHODE]
> Pour comparer une courbe à un calcul, relever la valeur dans la phase correspondant aux hypothèses du calcul. Ici, les deux valeurs se rapportent au déplacement établi sur terrain plat.

### Q1.10

> [!INDICATION]
> Pour une puissance constante sur un palier, l’énergie est proportionnelle à sa durée. Repérer les rectangles sous la courbe.

> [!INDICATION]
> Lire chaque largeur par différence de deux abscisses. Convertir les durées en heures ou convertir le total une fois la somme effectuée.

#### Solution

L’énergie consommée est l’aire sous la courbe de puissance. Chaque palier contribue par le produit de sa puissance et de sa durée.

```text
Intervalle (min)   Durée (min)   Puissance (W)
    0 à 10             10             40
   10 à 25             15             60
   25 à 30              5            120
   30 à 40             10             20
   40 à 50             10             60
   50 à 60             10             40
```

$$
E_{\mathrm{parcours}}=\sum_i P_i\Delta t_i
$$

$$
E_{\mathrm{parcours}}=(40\times10+60\times15+120\times5+20\times10+60\times10+40\times10)\,\mathrm{W\,min}
$$

$$
E_{\mathrm{parcours}}=3\,100\,\mathrm{W\,min}
$$

$$
\boxed{E_{\mathrm{parcours}}\simeq 51{,}7\,\mathrm{W\,h}}
$$

> [!PIEGE]
> La durée du palier à 120 W se lit entre 25 et 30 min. Pour obtenir des W·h en partant d’une aire en W·min, diviser le total par 60.

### Q1.11

> [!INDICATION]
> Associer la tension nominale et la capacité donnée en A·h. Appliquer ensuite la profondeur de décharge autorisée.

> [!INDICATION]
> Rapporter l’énergie utilisable à celle d’un parcours, puis interpréter la partie entière du quotient.

#### Solution

L’exigence 1.2.2 est associée à une batterie de 36 V et 5 A·h. À la tension nominale, l’énergie vaut

$$
E_{\mathrm{nom}}=U_{\mathrm{nom}}Q_{\mathrm{nom}}
$$

$$
E_{\mathrm{nom}}=180\,\mathrm{W\,h}
$$

$$
E_{\mathrm{utilisable}}=0{,}80 E_{\mathrm{nom}}
$$

$$
\boxed{E_{\mathrm{utilisable}}=144\,\mathrm{W\,h}}
$$

$$
\frac{E_{\mathrm{utilisable}}}{E_{\mathrm{parcours}}}\simeq 2{,}8
$$

La batterie fournit l’équivalent énergétique de 2,8 parcours. Le robot peut donc effectuer **deux parcours complets et une partie du troisième**.

> [!METHODE]
> La capacité en A·h est une quantité de charge. La tension nominale sert à l’exprimer sous forme d’un budget en W·h. La profondeur de décharge donne la fraction de ce budget qui peut être consommée.

### Q1.12

> [!INDICATION]
> Traduire les quatre heures exigées en nombre de parcours d’une heure. Comparer l’énergie correspondante à celle accessible dans la batterie.

#### Solution

Pour quatre heures sur le profil de puissance donné, il faudrait répéter quatre fois le parcours d’une heure.

$$
E_{4\,\mathrm{h}}=4E_{\mathrm{parcours}}
$$

$$
E_{4\,\mathrm{h}}\simeq 207\,\mathrm{W\,h}
$$

Cette énergie dépasse les 144 W·h utilisables. **L’autonomie est inférieure aux 4 h de l’exigence 1.2.2 sur ce parcours.**

Le quotient de Q1.11 exprime un nombre de parcours en termes d’énergie. Après deux parcours, il reste 40,7 W·h environ. Les 40 premières minutes du troisième parcours prennent 35 W·h. Les 5,7 W·h restants durent environ 5 min 40 s au palier suivant de 60 W. La limite est atteinte **vers 2 h 46 min** en répétant ce profil.

## Sous-partie 3 — Gestion de la batterie

Le pont diviseur met la tension batterie à l’échelle de l’entrée du CAN. L’unité de traitement dispose ensuite d’un code entier. Les paliers d’éclairage, les tests de seuil et la donnée du datagramme s’appuient sur cette même mesure.

**Rappel de cours.** Dans un montage série, les dipôles sont traversés par le même courant. Un convertisseur sur $n$ bits dispose de $2^n$ codes. Le quantum représente l’écart de tension correspondant à un pas de numérisation.

### Q1.13

> [!INDICATION]
> Suivre le courant dans le montage de la figure 12. Repérer la résistance aux bornes de laquelle le CAN mesure la tension.

> [!INDICATION]
> Appliquer la loi d’Ohm aux deux résistances en série et comparer la plus grande tension mesurée à la référence du convertisseur.

#### Solution

Le CAN ne prélève pas de courant dans le modèle de la figure 12. Les résistances partagent donc le même courant $I$, et la tension mesurée est prise aux bornes de $R_2$.

La loi d’Ohm donne une relation pour l’ensemble des résistances et une pour la résistance inférieure.

$$
U_{\mathrm{bat}}=(R_1+R_2)I
$$

$$
U_{\mathrm{mes}}=R_2 I
$$

On élimine $I$.

$$
U_{\mathrm{mes}}=\frac{R_2}{R_1+R_2}U_{\mathrm{bat}}
$$

Pour 41,92 V aux bornes de la batterie, avec $R_1=910\,\Omega$ et $R_2=120\,\Omega$,

$$
\boxed{U_{\mathrm{mes,max}}\simeq 4{,}88\,\mathrm{V}}
$$

La tension mesurée maximale reste inférieure à la référence de 5 V. **Le pont diviseur adapte la tension à la plage d’entrée du CAN.**

> [!METHODE]
> Pour contrôler la saturation, appliquer le rapport du pont à la tension maximale. Le coefficient de division est positif et constant, donc les tensions plus basses donnent aussi une mesure dans la plage autorisée.

### Q1.14

> [!INDICATION]
> Repérer la colonne vide du DR2 et porter son pourcentage sur l’axe horizontal de la figure 13. Lire la tension sur l’axe vertical, puis réutiliser le pont diviseur.

#### Solution

Pour remplir la colonne à 25 % du DR2, monter de cette abscisse jusqu’à la courbe de la figure 13, puis reporter le point obtenu sur l’axe des tensions.

$$
\boxed{U_{\mathrm{bat}}\simeq 30{,}9\,\mathrm{V}}
$$

On applique le coefficient du pont diviseur de Q1.13.

$$
U_{\mathrm{mes}}\simeq \frac{120}{910+120}\times 30{,}9\,\mathrm{V}
$$

$$
\boxed{U_{\mathrm{mes}}\simeq 3{,}60\,\mathrm{V}}
$$

La lecture de la courbe reste approchée. Arrondir la tension mesurée en tenant compte de la précision de la lecture graphique.

### Q1.15

> [!INDICATION]
> Déterminer le nombre de codes distincts sur 10 bits. Répartir la plage de tension du CAN sur autant de pas.

> [!INDICATION]
> Pour trouver combien de pas correspondent à la tension de Q1.14, former le rapport de cette tension au quantum.

#### Solution

Le CAN convertit la plage de 5 V en $2^{10}$ pas.

$$
q=\frac{U_{\mathrm{ref}}}{2^{10}}
$$

$$
\boxed{q\simeq 4{,}88\times 10^{-3}\,\mathrm{V}}
$$

Avec la tension lue à 25 %, le rapport au quantum vaut

$$
\frac{U_{\mathrm{mes}}}{q}\simeq 737{,}3
$$

Avec l’arrondi à l’entier le plus proche, cohérent avec le DR2, on complète **$N\simeq 737$**. La précision de ce code dépend de la lecture graphique.

Le quotient est calculé avec le quantum exact. On peut vérifier la convention du DR2 sur la colonne 50 %. En partant de 36 V et en conservant la tension divisée sans l’arrondir, le rapport au quantum vaut environ 858,97, cohérent avec le code 859 donné. Près de 25 %, une lecture de 30,91 V porterait le rapport à environ 737,52 et ferait basculer l’arrondi à 738.

### Q1.16

> [!INDICATION]
> Retrouver dans le DR2 les codes correspondant aux trois changements d’état. Partir des inégalités déjà écrites pour attribuer chaque seuil à une branche.

> [!INDICATION]
> Dans le cas du jaune clignotant, repérer quelles sorties sont remises à zéro après la première temporisation. Les mêmes sorties doivent être allumées auparavant.

#### Solution

La réinitialisation des sorties au début de chaque tour de boucle éteint les voyants de l’état précédent. Le bloc jaune clignotant comporte une phase allumée de 500 ms et une phase éteinte de 500 ms avant le délai de fin de boucle.

Les codes des seuils de 50 %, 10 % et 5 % sont respectivement **859, 721 et 719**. Le DR2 complété donne le programme suivant.

```python
# Configuration des DEL et du buzzer
DEL_2 = pin2  # Bandeau blanc de la roue
DEL_3 = pin3  # Bandeau jaune de la roue
DEL_4 = pin4  # DEL jaune du bouton
DEL_5 = pin5  # Bandeau rouge et DEL rouge du bouton
BUZZER = pin6

while True:
    Batterie = pin0.read_analog()
    display.clear()
    DEL_5.write_digital(0)
    DEL_4.write_digital(0)
    DEL_3.write_digital(0)
    DEL_2.write_digital(0)
    BUZZER.write_digital(0)

    if Batterie >= 859:
        DEL_2.write_digital(1)
    if 721 < Batterie < 859:
        DEL_3.write_digital(1)
    elif 719 < Batterie <= 721:
        DEL_3.write_digital(1)
        DEL_4.write_digital(1)
        BUZZER.write_digital(1)
        sleep(500)
        DEL_3.write_digital(0)
        DEL_4.write_digital(0)
        BUZZER.write_digital(0)
        sleep(500)
    elif Batterie <= 719:
        DEL_5.write_digital(1)
        BUZZER.write_digital(1)
        display.scroll("Batterie faible")
    sleep(100)
```

Au code 859, le DR2 impose le blanc. Pour appliquer le passage au jaune dès 50 % décrit dans le texte, le premier test serait `Batterie > 859` et le deuxième `721 < Batterie <= 859`.

```text
Codes du DR2   Voyants commandés                  Signal sonore
859 à 1023     Blanc continu sur la roue          Éteint
722 à 858      Jaune continu sur la roue          Éteint
720 à 721      Jaune clignotant sur la roue       Discontinu
               et le bouton
  0 à 719      Rouge continu sur la roue          Actif dans la
               et le bouton                       branche critique
```

> [!METHODE]
> Tester les codes frontières 859, 721 et 719, puis leurs voisins, permet de vérifier qu’à chaque lecture correspond une seule couleur. Les codes 721 et 719 passent dans l’état d’alerte atteint à leur seuil respectif.

### Q1.17

> [!INDICATION]
> Déterminer combien d’octets entiers sont nécessaires pour ranger un mot de 10 bits. Retrouver le code à transmettre dans la ligne numérique du DR2.

> [!INDICATION]
> Additionner les tailles de l’en-tête de la figure 14. Observer comment sont rangés les champs VER et HLEN.

#### Solution

Un octet contient 8 bits. Le plus petit nombre entier d’octets pouvant contenir le code sur 10 bits est donc **$n=2$**. À 75 % de charge, le DR2 associe au niveau de batterie le code **$a=980$**.

Les champs VER et HLEN partagent le premier octet. Viennent ensuite TOS, LT, les champs non étudiés et les deux adresses IPv4. Le décompte en octets est

$$
L_{\text{en-tête}}=1+1+2+8+4+4
$$

La figure 14 donne un en-tête de 20 octets. La longueur totale comprend cet en-tête et les deux octets de données.

$$
X=20+n
$$

$$
\boxed{X=22}
$$

Dans la notation de la figure 14, le champ LT porte donc les deux octets de valeurs décimales 0 et 22.

### Q1.18

> [!INDICATION]
> Reprendre les libellés de 1.4.1 et 1.4.2. Pour chacun, identifier l’information communiquée, son support et la façon dont l’utilisateur la reçoit.

#### Solution

**L’exigence 1.4.1 est satisfaite** par la signalisation visuelle sur la roue et le bouton et par l’alerte sonore à proximité du robot. **L’exigence 1.4.2 est satisfaite** par l’envoi du niveau de charge à l’application MyGita au moyen d’un datagramme IPv4.

## Partie 2 — Sciences physiques

Les deux exercices se traitent indépendamment. Garder les valeurs intermédiaires en mémoire de la calculatrice permet d’arrondir au moment de donner le résultat final.

## Exercice A — Niveau sonore dans une salle de classe

**Rappel de cours.** L’intensité sonore s’exprime en watts par mètre carré et le niveau sonore en décibels. Passer d’une grandeur à l’autre demande de choisir entre le logarithme décimal et la puissance de dix. Le critère d’audibilité porte ici sur l’écart entre le niveau de la voix et celui du bruit.

### Q1

> [!INDICATION]
> Isoler le logarithme décimal dans la définition du niveau sonore. Utiliser l’opération réciproque pour obtenir l’intensité.

#### Solution

On commence par diviser la définition du niveau $L$ par 10.

$$
\frac{L}{10}=\log_{10}\!\left(\frac{I}{I_0}\right)
$$

La puissance de dix ramène ensuite au rapport $I/I_0$.

À 1,0 m, le niveau sonore de la voix est de 70 dB. En inversant la relation logarithmique,

$$
I_{1\,\mathrm{m}}=I_0\,10^{L_{1\,\mathrm{m}}/10}
$$

$$
\boxed{I_{1\,\mathrm{m}}=1{,}0\times10^{-5}\,\mathrm{W\,m^{-2}}}
$$

### Q2

> [!INDICATION]
> Écrire la loi en fonction de la distance aux deux positions. Éliminer la constante commune à ces deux expressions.

#### Solution

La constante $k$ est la même pour les deux distances car la source est la même. On peut donc écrire

$$
I_{1\,\mathrm{m}}d_1^2=I_{8\,\mathrm{m}}d_8^2
$$

Comme $Id^2$ est constant et que la distance est multipliée par 8, l’intensité est divisée par $8^2$.

$$
I_{8\,\mathrm{m}}=I_{1\,\mathrm{m}}\left(\frac{d_1}{d_8}\right)^2
$$

$$
\boxed{I_{8\,\mathrm{m}}\simeq 1{,}6\times10^{-7}\,\mathrm{W\,m^{-2}}}
$$

> [!METHODE]
> Mettre les deux distances dans un même système d’unités. Leur rapport est sans dimension, et le carré de ce rapport donne le facteur qui s’applique à l’intensité.

### Q3

> [!INDICATION]
> Relier la diminution à la surface sur laquelle se répartit l’onde à mesure qu’elle s’éloigne.

#### Solution

Il s’agit d’une **atténuation géométrique**. La puissance sonore se répartit sur une surface qui croît avec le carré de la distance.

Pour une émission isotrope, la puissance se répartit sur une sphère d’aire $4\pi d^2$. Le modèle de l’énoncé retient cette dépendance avec la distance et rassemble les autres facteurs dans la constante $k$.

### Q4

> [!INDICATION]
> Convertir en décibels la valeur calculée en Q2. Traduire ensuite la condition d’audibilité en une inégalité entre niveaux.

#### Solution

$$
L_{8\,\mathrm{m}}=10\log_{10}\!\left(\frac{I_{8\,\mathrm{m}}}{I_0}\right)
$$

$$
\boxed{L_{8\,\mathrm{m}}\simeq 52\,\mathrm{dB}}
$$

L’écart se calcule dans l’ordre voix moins bruit ambiant.

$$
\Delta L=L_{8\,\mathrm{m}}-L_{\mathrm{amb}}
$$

Le bruit ambiant vaut 35 dB, ce qui donne un écart d’environ 17 dB en faveur de la voix. Il est supérieur aux 15 dB requis. **Lorsque les élèves sont silencieux, la voix se distingue correctement au dernier rang.**

### Q5

> [!INDICATION]
> Ramener les deux contributions sonores à la même grandeur et à la même unité pour écrire la somme demandée.

#### Solution

Le bruit ambiant lorsque les élèves sont silencieux a pour intensité

$$
I_{\mathrm{amb}}=I_0\,10^{L_{\mathrm{amb}}/10}
$$

$$
I_{\mathrm{amb}}\simeq 3{,}16\times10^{-9}\,\mathrm{W\,m^{-2}}
$$

On ajoute l’intensité des bavardages.

$$
I_{\mathrm{tot}}=I_{\mathrm{amb}}+I_{\mathrm{bavardage}}
$$

$$
\boxed{I_{\mathrm{tot}}\simeq 1{,}3\times10^{-8}\,\mathrm{W\,m^{-2}}}
$$

> [!PIEGE]
> Effectuer d’abord la somme des intensités en W·m⁻². La conversion en décibels intervient sur l’intensité totale à la question suivante.

### Q6

> [!INDICATION]
> Convertir l’intensité totale de Q5 en niveau de bruit. Refaire la comparaison avec le niveau de voix déjà calculé au dernier rang.

#### Solution

Le niveau du bruit total devient

$$
L_{\mathrm{bruit}}=10\log_{10}\!\left(\frac{I_{\mathrm{tot}}}{I_0}\right)
$$

$$
L_{\mathrm{bruit}}\simeq 41\,\mathrm{dB}
$$

La voix reste à 52 dB environ au dernier rang. L’écart avec le bruit est d’environ 11 dB, en dessous des 15 dB requis. **L’élève ne peut plus suivre correctement le cours selon le critère du sujet.**

Le niveau de voix minimal pour satisfaire le critère au dernier rang serait d’environ 56 dB dans ces conditions. On l’obtient en ajoutant la marge demandée de 15 dB aux 41 dB de bruit total.

## Exercice B — Mission JUICE : percer les secrets des lunes glacées de Jupiter

Les trois premières questions se traitent sur le même dessin, en repérant l’ellipse et son foyer, puis en portant les aires et les vecteurs vitesse. Dans la suite, l’orbite est circulaire et le repère de Frenet donne des directions adaptées au mouvement. Le rayon orbital est mesuré depuis le centre de l’astre attracteur.

### Q1

> [!INDICATION]
> Repérer le centre géométrique à l’intersection des axes et le foyer occupé par Ganymède. Comparer les distances de chaque extrémité de l’ellipse à ce foyer.

#### Solution

Sur la figure 2, $G$ est le foyer de gauche et $C$ désigne le centre de l’ellipse. Le **périastre** est $J_1$, à gauche, au plus près de $G$. L’**apoastre** est $J_2$, à droite.

Le **demi-grand axe** est le segment horizontal de $C$ à $J_2$. Le **demi-petit axe** est le segment vertical de $C$ au sommet inférieur $S'$.

```text
                        S
                   .----*----.
              .---'     |     '---.
         .---'          |          '---.
     J1 *----G----------C---------------* J2
         '---.          |          .---'
              '---.     |     .---'
                   '----*----'
                        S'
```

Le segment du centre à l’extrémité supérieure $S$ a la même longueur que le demi-petit axe pointé dans la figure.

### Q2

> [!INDICATION]
> Tracer deux rayons vecteurs qui encadrent chacune des positions données. Retrouver ce que la deuxième loi compare entre deux durées identiques.

> [!INDICATION]
> Pour chacun des deux secteurs, adapter l’ouverture à la distance entre la sonde et Ganymède.

#### Solution

**Deuxième loi de Kepler.** Le rayon vecteur joignant Ganymède à la sonde balaie des aires égales pendant des durées égales.

Sur l’ellipse, on marque les positions de la sonde un peu avant et un peu après chacun des passages en $J_1$ et en $J_2$, en choisissant deux intervalles de même durée. On relie les quatre points à $G$ et on hachure les secteurs limités par ces rayons et par les arcs correspondants. **Le secteur près de $J_1$ est plus ouvert et celui près de $J_2$ s’étend plus loin de $G$. Leurs aires sont égales.** Le schéma complété figure à la fin de la Q3.

### Q3

> [!INDICATION]
> Tracer la tangente en chacun des deux points et repérer son orientation grâce aux flèches de la figure 2.

> [!INDICATION]
> Pour comparer les longueurs des vecteurs vitesse, comparer les arcs parcourus pendant la même courte durée. Utiliser l’aire des secteurs et leur distance au foyer.

#### Solution

Au périastre et à l’apoastre, le rayon vecteur est perpendiculaire à la tangente. Pendant une courte durée $\Delta t$, la longueur d’arc $\Delta s$ est approximativement $v\Delta t$. On peut alors approcher l’aire balayée par celle d’un triangle.

$$
\Delta A\simeq\frac12\,GJ\,v\,\Delta t
$$

Les deux aires sont égales pour la même durée. Ainsi, la plus courte distance à $G$, en $J_1$, correspond à l’arc parcouru le plus long et donc à la plus grande vitesse.

On trace **en $J_1$ une flèche verticale vers le bas, plus longue que la flèche verticale vers le haut tracée en $J_2$**. Les deux flèches sont tangentes à l’ellipse et orientées suivant le sens de parcours indiqué.

Sur le schéma complété des Q2 et Q3, les quatre étoiles délimitent les deux arcs parcourus en une même durée. Les secteurs en pointillés ont la même aire.

```text
                       .-----S-----.
                 .----'      |      '----.
             .--'            |            '--.
          *-'                |                '-.
        .::\                 |                   '.
       /::::\                |                    \
      /::::::\            ...|........-------------*↑ v2
   J1 o:::::::G··········::::C::::::::::::::::::::::o J2
      |.:::::/            '''|''''''''-------------*
      | \:::/                |                    /
      | '::/                 |                   .'
      |   *-.                |                .-'
   v1 ↓      '--.            |            .--'
                 '----.      |      .----'
                       '-----S'----'
```

### Q4

> [!INDICATION]
> Faire le bilan des forces sur la sonde. Sur le cercle, repérer le vecteur de Frenet dirigé vers le centre.

#### Solution

Dans le référentiel ganymédocentrique supposé galiléen, la seule force est l’attraction gravitationnelle de Ganymède. Pour une orbite circulaire, $\vec u_n$ est dirigé de $J$ vers $G$. La force vaut

$$
\vec F_{G\to J}=\frac{GMm}{R^2}\vec u_n
$$

La deuxième loi de Newton donne $m\vec a=\vec F_{G\to J}$. Après simplification par la masse de la sonde,

$$
\boxed{\vec a=\frac{GM}{R^2}\vec u_n}
$$

La composante selon $\vec u_t$ est nulle.

> [!PIEGE]
> Le vecteur normal de Frenet pointe vers le centre du cercle. L’accélération gravitationnelle se projette donc positivement sur ce vecteur.

### Q5

> [!INDICATION]
> Identifier la composante de l’accélération dans laquelle intervient la norme de la vitesse sur une trajectoire circulaire.

#### Solution

La décomposition de Frenet fait apparaître la variation de la norme de la vitesse et l’effet de la courbure du cercle.

$$
\vec a=\frac{\mathrm{d}v}{\mathrm{d}t}\vec u_t+\frac{v^2}{R}\vec u_n
$$

Dans le repère de Frenet, la composante normale de l’accélération sur le cercle vaut $v^2/R$. L’expression précédente donne

$$
\frac{v^2}{R}=\frac{GM}{R^2}
$$

$$
\boxed{v=\sqrt{\frac{GM}{R}}}
$$

La vitesse a une norme constante puisque l’accélération tangentielle est nulle.

### Q6

> [!INDICATION]
> Exprimer la période à partir de la longueur parcourue en un tour. Utiliser le carré de cette expression avec le résultat de Q5.

#### Solution

En une période, la sonde parcourt la circonférence du cercle à vitesse constante.

$$
T=\frac{2\pi R}{v}
$$

En élevant au carré puis en remplaçant $v^2$ par $GM/R$, on obtient

$$
T^2=\frac{4\pi^2 R^3}{GM}
$$

$$
\boxed{\frac{T^2}{R^3}=\frac{4\pi^2}{GM}}
$$

Le rapport est constant pour les deux orbites circulaires autour du même astre dans le modèle. Le carré de la période est proportionnel au cube du rayon orbital.

### Q7

> [!INDICATION]
> Isoler la période dans la relation de Q6. Convertir la donnée de rayon dans l’unité compatible avec les unités de la constante gravitationnelle.

#### Solution

On utilise $R_1=5\,000\,\mathrm{km}$ comme rayon orbital, conformément à la question, soit $5{,}00\times10^6\,\mathrm{m}$.

$$
T_1=2\pi\sqrt{\frac{R_1^3}{GM}}
$$

$$
\boxed{T_1\simeq 2{,}24\times10^4\,\mathrm{s}}
$$

La racine fournit un résultat en secondes, puisque $GM$ a pour unité $\mathrm{m^3\,s^{-2}}$ et que le rayon est exprimé en mètres. Pour le passage en heures, on conserve les chiffres du calcul avant d’effectuer la division par 3 600.

Cela correspond à **environ 6,21 h**. Pour les 5 000 km d’altitude cités en introduction, il faudrait ajouter le rayon de Ganymède à l’altitude avant d’appliquer la formule.

### Q8

> [!INDICATION]
> Isoler la masse dans la troisième loi de Kepler. Identifier les grandeurs qu’il faudrait obtenir par le suivi de la trajectoire et le chronométrage.

#### Solution

Sur une orbite circulaire, on relève la distance $R$ du centre de Ganymède à la sonde. On mesure $T$ entre deux passages successifs dans une même direction fixe du référentiel ganymédocentrique. La troisième loi de Kepler permet alors de déduire la masse de Ganymède.

$$
\boxed{M=\frac{4\pi^2 R^3}{GT^2}}
$$

Pour la période, on peut mesurer la durée de plusieurs tours complets puis diviser par le nombre de tours. Pour le rayon, une mesure d’altitude au-dessus de la surface peut être combinée avec un rayon de Ganymède mesuré séparément. La procédure peut être répétée sur une seconde orbite circulaire pour comparer les masses obtenues.

## Bilan

- **Robot en pente.** Choisir la pente comme axe de projection, écrire le bilan des forces sur le robot entier, puis répartir la force entre les deux transmissions. Le couple d’une roue se calcule à partir du rayon, et le couple à l’arbre du moteur se retrouve par le rapport des vitesses et le rendement.
- **Batterie.** Additionner les contributions des paliers de puissance avec une unité de durée cohérente. Comparer l’énergie nécessaire à l’énergie utilisable en tenant compte de la profondeur de décharge.
- **Information.** Suivre la même mesure depuis la tension batterie jusqu’au code du CAN. Au moment de programmer les seuils, essayer les trois valeurs frontières et leurs voisines. Pour une trame, compter les octets de l’en-tête et de la donnée.
- **Acoustique.** Utiliser l’inverse du carré de la distance pour la propagation. Additionner les intensités pour calculer un niveau total. Évaluer une voix par l’écart de niveaux avec le bruit.
- **Orbites.** Placer d’abord le foyer et les axes sur l’ellipse. Sur un cercle, identifier la direction de l’attraction et la composante normale de l’accélération. Relier ensuite vitesse, rayon et période. La même relation sert à calculer une période à partir d’une masse ou une masse à partir de mesures orbitales.
