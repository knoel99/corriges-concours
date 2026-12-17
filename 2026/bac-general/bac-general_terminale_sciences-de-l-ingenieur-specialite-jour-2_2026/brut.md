# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/864ec4be29504c607a9bae7b65984a8f31ea8bd4#diff-90846bb218d72d35fc57893e65ad66855e8d410c18864785de747ec8012bf97d) |

## Présentation du sujet

L’épreuve du 17 juin 2026 dure 3 h 30. Les deux parties sont à traiter sur des copies séparées. La durée indicative est de 2 h 30 pour les sciences de l’ingénieur et de 1 h pour les sciences physiques. Les documents réponses DR1 et DR2 sont à rendre avec la première copie.

La partie 1 étudie l’avancement en pente du robot caddie Gita, l’autonomie de sa batterie et la communication du niveau de charge. La partie 2 comporte deux exercices, sur l’audibilité d’une voix dans une salle de classe et sur les orbites de la sonde JUICE autour de Ganymède.

## Partie 1 — Sciences de l’ingénieur — Robot caddie

## Sous-partie 1 — Étude de l’avancement du robot

### Q1.1

#### Solution

L’exigence 1.3.2 indique une pente maximale de **16 %**, soit 16 m de dénivelé pour 100 m parcourus horizontalement. D’après la figure 3,

$$
\tan\alpha=\frac{16}{100}
$$

d’où $\alpha=\arctan(0{,}16)$ et **$\alpha\simeq 9{,}1^\circ$**.

### Q1.2

#### Solution

En roulement sans glissement, la vitesse du robot est le produit du rayon de la roue par sa vitesse angulaire. Le diamètre de 48 cm donne un rayon de 0,24 m.

$$
\omega_{\mathrm{roue}}=\frac{V_{\max}}{R_{\mathrm{roue}}}
$$

$$
\boxed{\omega_{\mathrm{roue}}=8{,}75\,\mathrm{rad\,s^{-1}}}
$$

### Q1.3

#### Solution

On projette le théorème de la résultante dynamique sur l’axe de la pente orienté vers le haut. La réaction normale a une projection nulle. Le poids a pour projection $-mg\sin\alpha$ et les deux résistances s’opposent au mouvement.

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

### Q1.4

#### Solution

La force motrice et la vitesse sont colinéaires et de même sens. Pour la force totale de 80 N imposée pour la suite,

$$
P_{\mathrm{motrice}}=F_{\mathrm{motrice}}V_{\max}
$$

$$
\boxed{P_{\mathrm{motrice}}=168\,\mathrm{W}}
$$

### Q1.5

#### Solution

Les deux roues se partagent la force motrice en ligne droite. Le couple en sortie d’un réducteur vaut

$$
C_{\mathrm{roue}}=\frac{F_{\mathrm{motrice}}}{2}R_{\mathrm{roue}}
$$

$$
\boxed{C_{\mathrm{roue}}=9{,}6\,\mathrm{N\,m}}
$$

Le rapport de réduction $r$ est le quotient de la vitesse angulaire de la roue par celle du moteur. Avec le rendement $\eta=0{,}90$, le rapport des puissances s’écrit

$$
\eta=\frac{C_{\mathrm{roue}}\omega_{\mathrm{roue}}}{C_{\mathrm{moteur}}\omega_{\mathrm{moteur}}}
$$

$$
C_{\mathrm{moteur}}=\frac{r C_{\mathrm{roue}}}{\eta}
$$

Pour $r=1/35$, on obtient

$$
\boxed{C_{\mathrm{moteur}}\simeq 0{,}30\,\mathrm{N\,m}}
$$

### Q1.6

#### Solution

Le couple demandé à chaque moteur est d’environ $0{,}30\,\mathrm{N\,m}$, inférieur au couple maximal constant de $0{,}655\,\mathrm{N\,m}$ indiqué figure 6. **Le couple disponible permet au robot d’avancer dans la pente de 16 % dans les conditions de l’étude. L’exigence 1.3.2 est satisfaite.**

## Sous-partie 2 — Validation des performances de la batterie

### Q1.7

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

### Q1.8

#### Solution

Pour le moteur équivalent, en utilisant les grandeurs moyennes données sur le plat,

$$
I_{\mathrm{moteur}}=\frac{P_{\text{élec}}}{U_{\mathrm{moteur}}}
$$

$$
\boxed{I_{\mathrm{moteur}}\simeq 0{,}67\,\mathrm{A}}
$$

### Q1.9

#### Solution

Le courant est élevé au démarrage, environ 45 A sur la figure 8. La force contre-électromotrice est nulle à l’arrêt. Elle augmente avec la vitesse et le courant diminue. En régime établi, le moteur fournit le couple nécessaire pour compenser les résistances au déplacement.

Le point repéré à 2,664 s sur la courbe donne **un courant simulé d’environ 0,61 A**, contre 0,67 A par le calcul. Le courant simulé est inférieur d’environ 0,06 A, soit 9 % de la valeur théorique.

### Q1.10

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

### Q1.11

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

### Q1.12

#### Solution

Pour quatre heures sur le profil de puissance donné, il faudrait répéter quatre fois le parcours d’une heure.

$$
E_{4\,\mathrm{h}}=4E_{\mathrm{parcours}}
$$

$$
E_{4\,\mathrm{h}}\simeq 207\,\mathrm{W\,h}
$$

Cette énergie dépasse les 144 W·h utilisables. **L’autonomie est inférieure aux 4 h de l’exigence 1.2.2 sur ce parcours.**

## Sous-partie 3 — Gestion de la batterie

### Q1.13

#### Solution

Le CAN ne prélève pas de courant dans le modèle de la figure 12. Les deux résistances sont donc traversées par le même courant. La tension mesurée est prise aux bornes de $R_2$.

$$
U_{\mathrm{mes}}=\frac{R_2}{R_1+R_2}U_{\mathrm{bat}}
$$

Pour 41,92 V aux bornes de la batterie, avec $R_1=910\,\Omega$ et $R_2=120\,\Omega$,

$$
\boxed{U_{\mathrm{mes,max}}\simeq 4{,}88\,\mathrm{V}}
$$

La tension mesurée maximale reste inférieure à la référence de 5 V. **Le pont diviseur adapte la tension à la plage d’entrée du CAN.**

### Q1.14

#### Solution

La colonne à compléter du DR2 est celle à 25 %. La lecture de la courbe de décharge à cette abscisse donne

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

### Q1.15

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

Avec l’arrondi à l’entier le plus proche, cohérent avec le DR2, on complète **$N\simeq 737$**. Une lecture de 30,91 V donnerait 738, dans la limite de précision de la courbe.

### Q1.16

#### Solution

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

### Q1.17

#### Solution

Un octet contient 8 bits. Le plus petit nombre entier d’octets pouvant contenir le code sur 10 bits est donc **$n=2$**. À 75 % de charge, le DR2 associe au niveau de batterie le code **$a=980$**.

La figure 14 donne un en-tête de 20 octets. La longueur totale comprend cet en-tête et les deux octets de données.

$$
X=20+n
$$

$$
\boxed{X=22}
$$

### Q1.18

#### Solution

**L’exigence 1.4.1 est satisfaite** par la signalisation visuelle sur la roue et le bouton et par l’alerte sonore à proximité du robot. **L’exigence 1.4.2 est satisfaite** par l’envoi du niveau de charge à l’application MyGita au moyen d’un datagramme IPv4.

## Partie 2 — Sciences physiques

## Exercice A — Niveau sonore dans une salle de classe

### Q1

#### Solution

À 1,0 m, le niveau sonore de la voix est de 70 dB. En inversant la relation logarithmique,

$$
I_{1\,\mathrm{m}}=I_0\,10^{L_{1\,\mathrm{m}}/10}
$$

$$
\boxed{I_{1\,\mathrm{m}}=1{,}0\times10^{-5}\,\mathrm{W\,m^{-2}}}
$$

### Q2

#### Solution

Comme $Id^2$ est constant et que la distance est multipliée par 8, l’intensité est divisée par $8^2$.

$$
I_{8\,\mathrm{m}}=I_{1\,\mathrm{m}}\left(\frac{d_1}{d_8}\right)^2
$$

$$
\boxed{I_{8\,\mathrm{m}}\simeq 1{,}6\times10^{-7}\,\mathrm{W\,m^{-2}}}
$$

### Q3

#### Solution

Il s’agit d’une **atténuation géométrique**. La puissance sonore se répartit sur une surface qui croît avec le carré de la distance.

### Q4

#### Solution

$$
L_{8\,\mathrm{m}}=10\log_{10}\!\left(\frac{I_{8\,\mathrm{m}}}{I_0}\right)
$$

$$
\boxed{L_{8\,\mathrm{m}}\simeq 52\,\mathrm{dB}}
$$

Le bruit ambiant vaut 35 dB, ce qui donne un écart d’environ 17 dB en faveur de la voix. Il est supérieur aux 15 dB requis. **Lorsque les élèves sont silencieux, la voix se distingue correctement au dernier rang.**

### Q5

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

### Q6

#### Solution

Le niveau du bruit total devient

$$
L_{\mathrm{bruit}}=10\log_{10}\!\left(\frac{I_{\mathrm{tot}}}{I_0}\right)
$$

$$
L_{\mathrm{bruit}}\simeq 41\,\mathrm{dB}
$$

La voix reste à 52 dB environ au dernier rang. L’écart avec le bruit est d’environ 11 dB, en dessous des 15 dB requis. **L’élève ne peut plus suivre correctement le cours selon le critère du sujet.**

## Exercice B — Mission JUICE : percer les secrets des lunes glacées de Jupiter

### Q1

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

### Q2

#### Solution

**Deuxième loi de Kepler.** Le rayon vecteur joignant Ganymède à la sonde balaie des aires égales pendant des durées égales.

Sur l’ellipse, on marque les positions de la sonde un peu avant et un peu après chacun des passages en $J_1$ et en $J_2$, en choisissant deux intervalles de même durée. On relie les quatre points à $G$ et on hachure les secteurs limités par ces rayons et par les arcs correspondants. **Le secteur près de $J_1$ est plus ouvert et celui près de $J_2$ s’étend plus loin de $G$. Leurs aires sont égales.** Le schéma complété figure à la fin de la Q3.

### Q3

#### Solution

Près du périastre ou de l’apoastre, sur une courte durée, l’aire balayée est approximativement le demi-produit de la distance à $G$ par la longueur d’arc parcourue. L’aire étant la même pour les deux durées, la sonde parcourt un arc plus long près de $J_1$, où elle est plus proche de $G$. Sa vitesse y est donc plus grande.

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

### Q5

#### Solution

Dans le repère de Frenet, la composante normale de l’accélération sur le cercle vaut $v^2/R$. L’expression précédente donne

$$
\frac{v^2}{R}=\frac{GM}{R^2}
$$

$$
\boxed{v=\sqrt{\frac{GM}{R}}}
$$

La vitesse a une norme constante puisque l’accélération tangentielle est nulle.

### Q6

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

### Q7

#### Solution

On utilise $R_1=5\,000\,\mathrm{km}$ comme rayon orbital, conformément à la question, soit $5{,}00\times10^6\,\mathrm{m}$.

$$
T_1=2\pi\sqrt{\frac{R_1^3}{GM}}
$$

$$
\boxed{T_1\simeq 2{,}24\times10^4\,\mathrm{s}}
$$

Cela correspond à **environ 6,21 h**. Pour les 5 000 km d’altitude cités en introduction, il faudrait ajouter le rayon de Ganymède à l’altitude avant d’appliquer la formule.

### Q8

#### Solution

Sur une orbite circulaire, on relève la distance $R$ du centre de Ganymède à la sonde. On mesure $T$ entre deux passages successifs dans une même direction fixe du référentiel ganymédocentrique. La troisième loi de Kepler permet alors de déduire la masse de Ganymède.

$$
\boxed{M=\frac{4\pi^2 R^3}{GT^2}}
$$

## Bilan

Sur la pente de 16 %, le couple nécessaire est d’environ 0,30 N·m par moteur. Les 144 W·h utilisables représentent deux parcours complets et une partie du troisième, en deçà de l’autonomie demandée. Le niveau de charge est signalé sur le robot et transmis à l’application.

La voix est suffisamment distincte au dernier rang quand la salle est silencieuse. Les bavardages ramènent l’écart à environ 11 dB. Avec le rayon orbital donné à la Q7, la période de JUICE vaut environ 6,21 h. Une mesure conjointe du rayon et de la période permet de déterminer la masse de Ganymède.
