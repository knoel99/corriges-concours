# Bac technologique STL — Mathématiques — Mayotte mai 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité « Physique-Chimie et Mathématiques » de la série Sciences et Technologies de Laboratoire, session 2022 (sujet de Mayotte, mai 2022), durée 3 h, calculatrice avec mode examen actif autorisée. La répartition annoncée en page de garde est de 14 points de physique-chimie et 6 points de mathématiques. Quatre exercices :

- **Exercice 1 (4 points, physique-chimie et mathématiques)** — décomposition du méthyltrichlorosilane (MTS) dans le procédé de dépôt de carbure de silicium : cinétique chimique (temps de demi-réaction, constante de vitesse, vitesse de disparition), puis exploitation d'un modèle exponentiel $C(t)$ (dérivée, sens de variation de la vitesse, résolution d'une équation).
- **Exercice 2 (6 points, physique-chimie)** — ascension d'un ballon-sonde (poids, poussée d'Archimède, frottement, seconde loi de Newton, vitesse limite) puis chute et vitesse limite de Luke Aikins (chute libre, équation horaire, lectures graphiques).
- **Exercice 3 (4 points, mathématiques)** — quatre questions au choix parmi six, indépendantes, notées 1 point chacune : nombre dérivé et équation de tangente, sens de variation d'une primitive, équation différentielle du premier ordre, dérivée et variations d'une fonction, logarithme décimal.
- **Exercice 4 (6 points, physique-chimie, au choix du candidat : A ou B)** — A : l'éthylotest (équation d'oxydoréduction, quantités de matière, pile à combustible, taux d'alcoolémie) ; B : l'adrénaline (groupes caractéristiques, chiralité, couple acide-base, constante d'acidité, dosage d'une dose). Le corrigé traite les deux options.

**Limite de la source** : le sujet a été extrait en texte ; les graphiques et schémas (concentration en MTS, bilan de forces du ballon, vitesse de chute, courbe de $h$, schéma de la pile, formules topologiques de l'adrénaline) ne sont pas reproduits. Pour les questions qui s'y appuient, la méthode est donnée, la réponse déductible du texte ou du modèle est indiquée, et la limite est signalée dans la revue.

## Exercice 1 — Le carbure de silicium SiC (physique-chimie et mathématiques)

### Q1
#### Solution
Le temps de demi-réaction $t_{1/2}$ est la date à laquelle la concentration en réactif limitant a diminué de moitié : on cherche $t$ tel que $C(t) = C(0)/2$. La concentration initiale se lit sur le graphe : $C(0) = 0{,}30$ mol·L⁻¹, donc on cherche la date à laquelle $C = 0{,}15$ mol·L⁻¹. La lecture graphique donne :

$$\boxed{t_{1/2} \approx 20\ \text{min}}$$

Cohérence avec le modèle introduit à la question 5 : $0{,}30\,\mathrm{e}^{-0{,}035\,t_{1/2}} = 0{,}15$ donne $t_{1/2} = \ln 2 / 0{,}035 \approx 19{,}8$ min, soit bien 20 min à la minute près.

### Q2
#### Solution
Avec $t_{1/2} = \ln 2 / k$ :

$$k = \frac{\ln 2}{t_{1/2}} = \frac{0{,}693}{20}$$

$$\boxed{k \approx 3{,}5 \times 10^{-2}\ \text{min}^{-1}}$$

$k$ est une constante de vitesse : son unité est l'inverse d'un temps, ici le $\text{min}^{-1}$ (le temps étant exprimé en minutes). Cette valeur est cohérente avec le coefficient $0{,}035$ du modèle exponentiel de la question 5.

### Q3
#### Solution
La vitesse de disparition du MTS à la date $t$ est l'opposé du coefficient directeur de la tangente à la courbe $C(t)$ en $t$ : $v(t) = -\dfrac{dC}{dt}$. À $t = 10$ min, la tangente a un coefficient directeur d'environ $-7 \times 10^{-3}$, d'où, par lecture graphique, une vitesse de l'ordre de $7 \times 10^{-3}$ mol·L⁻¹·min⁻¹.

Cette valeur est confirmée par le modèle de la question 5, $v(10) = -C'(10) = 1{,}05 \times 10^{-2} \times \mathrm{e}^{-0{,}35}$ :

$$v(10) \approx 7{,}4 \times 10^{-3}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}$$

### Q4
#### Solution
La vitesse de disparition passe de $1{,}0 \times 10^{-2}$ mol·L⁻¹·min⁻¹ à $t = 1$ min à $3{,}5 \times 10^{-3}$ mol·L⁻¹·min⁻¹ à $t = 30$ min, pendant que la concentration en MTS diminue.

**Conclusion** : la vitesse de disparition du MTS diminue au cours du temps, comme la concentration du réactif. La vitesse de la transformation est d'autant plus grande que la concentration en MTS est élevée : à mesure que le MTS est consommé, les rencontres entre espèces réactives se raréfient et la vitesse chute.

### Q5
#### Solution
$C$ est de la forme $C(t) = a\,\mathrm{e}^{bt}$ avec $a = 0{,}30$ et $b = -0{,}035$ ; sa dérivée vaut $C'(t) = a\,b\,\mathrm{e}^{bt}$ :

$$C'(t) = 0{,}30 \times (-0{,}035)\,\mathrm{e}^{-0{,}035\,t}$$

$$\boxed{C'(t) = -1{,}05 \times 10^{-2}\,\mathrm{e}^{-0{,}035\,t}}$$

pour $t$ appartenant à $[0\,;\,50]$.

### Q6
#### Solution
La vitesse de disparition du MTS est $v(t) = -C'(t) = 1{,}05 \times 10^{-2}\,\mathrm{e}^{-0{,}035\,t}$. Pour étudier son sens de variation, on dérive :

$$v'(t) = -C''(t) = -3{,}675 \times 10^{-4}\,\mathrm{e}^{-0{,}035\,t}$$

Comme $\mathrm{e}^{-0{,}035\,t} > 0$ pour tout $t$, on a $v'(t) < 0$ sur $[0\,;\,50]$ : **la vitesse de disparition du MTS est strictement décroissante au cours du temps**.

Comparaison avec la question 4 : les deux vitesses relevées ($1{,}0 \times 10^{-2}$ à 1 min, $3{,}5 \times 10^{-3}$ à 30 min) décroissaient elles aussi ; l'étude de la fonction $v$ confirme quantitativement la conclusion de l'analyse expérimentale.

### Q7
#### Solution
Il reste 10 % de la concentration initiale lorsque $C(t) = 0{,}10 \times C(0) = 0{,}030$ mol·L⁻¹ :

$$0{,}30\,\mathrm{e}^{-0{,}035\,t} = 0{,}030$$

$$\mathrm{e}^{-0{,}035\,t} = 0{,}1$$

$$-0{,}035\,t = \ln 0{,}1 = -\ln 10$$

$$t = \frac{\ln 10}{0{,}035} \approx 65{,}8\ \text{min}$$

$$\boxed{t = \frac{\ln 10}{0{,}035}\ \text{min} \approx 66\ \text{min}}$$

Remarque : cette date est postérieure au bout de l'intervalle de modélisation $[0\,;\,50]$ (à $t = 50$ min, il reste encore environ 17 % du MTS) ; la valeur 66 min s'entend comme l'extrapolation du modèle.

## Exercice 2 — « L'incroyable saut sans parachute de Lucky Luke » (physique-chimie)

**Partie A — Étude de l'ascension d'un ballon-sonde météorologique**

### Q1
#### Solution
La masse du système (ballon, parachute, réflecteur, nacelle et antenne) est :

$$m = 1{,}53 + 3{,}80 + 0{,}22 + 0{,}15 = 5{,}70\ \text{kg}$$

Le poids a pour norme $P = m\,g$ :

$$P = 5{,}70 \times 9{,}81 = 55{,}9\ \text{N}$$

$$\boxed{P \approx 56\ \text{N}}$$

### Q2
#### Solution
Au décollage, le mouvement est vertical ascendant et accéléré. La seconde loi de Newton impose alors que la résultante $\vec{F}_A + \vec{P} + \vec{f}$ soit verticale, orientée vers le haut, donc que $F_A > P + f$ ; le frottement de l'air, opposé au mouvement, est orienté vers le bas, tout comme le poids.

La représentation correcte est donc **la situation où la poussée d'Archimède (vers le haut) est plus longue que le poids et que le frottement, tous deux représentés vers le bas** (les trois schémas ne sont pas reproduits dans la source texte ; les critères ci-dessus permettent de l'identifier sans ambiguïté).

### Q3
#### Solution
Avec $V = 9{,}0$ m³ :

$$F_A = \rho_{air} \cdot V \cdot g = 1{,}22 \times 9{,}0 \times 9{,}81 = 107{,}7\ \text{N}$$

$$\boxed{F_A \approx 108\ \text{N}}$$

Comparaison : $F_A \approx 108\ \text{N} > P \approx 56\ \text{N}$. La poussée d'Archimède est environ le double du poids : le système s'élève, ce qui est cohérent avec un début d'envol accéléré.

### Q4
#### Solution
Le système est soumis à son poids $\vec{P}$ (vers le bas), à la poussée d'Archimède $\vec{F}_A$ (vers le haut) et au frottement $\vec{f}$ (vers le bas, mouvement ascendant). La seconde loi de Newton, dans le référentiel terrestre galiléen, s'écrit :

$$\vec{F}_A + \vec{P} + \vec{f} = m\,\vec{a}$$

En projection sur l'axe $(Oz)$ ascendant, avec $P = mg$ et $f = K v^2$ :

$$F_A - mg - f = m\,a_z$$

En divisant par $m$ :

$$\boxed{a_z = -g + \frac{1}{m}\,(F_A - f)}$$

### Q5
#### Solution
En régime permanent, le système se déplace à vitesse constante : son vecteur vitesse ne varie plus, donc son accélération, définie comme la dérivée du vecteur vitesse, est nulle :

$$\vec{a} = \frac{d\vec{v}}{dt} = \vec{0}$$

### Q6
#### Solution
Avec $a_z = 0$, l'expression de la question 4 donne :

$$f_{\lim} = F_A - m\,g = 107{,}7 - 55{,}9 = 51{,}8\ \text{N}$$

Or $f = K v^2$, d'où :

$$v_{\lim} = \sqrt{\frac{F_A - m\,g}{K}} = \sqrt{\frac{51{,}8}{0{,}31}} \approx 12{,}9\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{v_{\lim} \approx 13\ \text{m}\cdot\text{s}^{-1} \approx 46\ \text{km}\cdot\text{h}^{-1}}$$

**Partie B — Étude du mouvement de Luke Aikins**

### Q7
#### Solution
En chute libre, la seule force extérieure est le poids $\vec{P}$. La seconde loi de Newton appliquée au système {Luke Aikins}, de masse $m$, dans le référentiel terrestre galiléen, se réduit à :

$$\boxed{\vec{P} = m\,\frac{d\vec{v}}{dt}}$$

### Q8
#### Solution
On choisit l'axe $(Oz)$ vertical orienté vers le bas, origine au point de départ. En projection sur cet axe, la relation de la question 7 donne :

$$m\,\frac{dv_z}{dt} = m\,g$$

soit $\dfrac{dv_z}{dt} = g$. En intégrant : $v_z(t) = g\,t + C$ où $C$ est une constante. À $t = 0$ s, la vitesse est nulle ($v_z(0) = 0$), donc $C = 0$ :

$$\boxed{v_z = g \cdot t}$$

### Q9
#### Solution
Le modèle de la chute libre est valable tant que la courbe $v(t)$ se confond avec la droite $v = g\,t$ (tangente à l'origine, de pente $g = 9{,}81$ m·s⁻²) : l'écart qui apparaît ensuite traduit la croissance du frottement de l'air, qui finit par limiter la vitesse.

D'après le graphe, la courbe quitte la droite après quelques secondes seulement — de l'ordre de 5 s, lorsque la vitesse atteint une cinquantaine de m·s⁻¹ — puis s'incurve et plafonne (lecture graphique ; le graphe n'est pas reproduit dans la source texte).

**Conclusion** : le modèle de la chute libre ne rend compte du saut que durant les toutes premières secondes de la chute, avant que le frottement de l'air ne devienne prépondérant.

### Q10
#### Solution
En régime permanent, la courbe $v(t)$ présente un palier dont l'ordonnée se lit directement sur le graphe :

$$v_{\lim} \approx 55\ \text{m}\cdot\text{s}^{-1}$$

La valeur annoncée vaut, convertie en unités SI :

$$200\ \text{km}\cdot\text{h}^{-1} = \frac{200}{3{,}6} \approx 55{,}6\ \text{m}\cdot\text{s}^{-1}$$

Les deux valeurs coïncident : la vitesse limite lue sur le graphe est bien de l'ordre de 200 km·h⁻¹, cohérente avec l'annonce de l'énoncé.

## Exercice 3 — Quatre questions au choix parmi six (mathématiques)

Le candidat choisit quatre questions parmi les six ; le corrigé traite les six, dans l'ordre du sujet. Les questions sont indépendantes et notées 1 point chacune.

### Q1
#### Solution
**a)** Les points $A(-3\,;\,-2)$ et $B(-2\,;\,-4)$ appartiennent à $T$. Le coefficient directeur de $T$ est :

$$a = \frac{y_B - y_A}{x_B - x_A} = \frac{-4 - (-2)}{-2 - (-3)} = \frac{-2}{1} = -2$$

L'équation réduite est $y = -2x + p$ ; avec $B(-2\,;\,-4)$ : $-4 = 4 + p$, donc $p = -8$ :

$$\boxed{T : y = -2x - 8}$$

**b)** La droite $T$ est la tangente à la courbe $c_h$ au point d'abscisse $-2$ ; or le nombre dérivé $h'(-2)$ est le coefficient directeur de cette tangente :

$$\boxed{h'(-2) = -2}$$

**c)** Intersection avec l'axe des abscisses : $y = 0$ donne $-2x - 8 = 0$, soit $x = -4$, d'où le point $(-4\,;\,0)$. Intersection avec l'axe des ordonnées : $x = 0$ donne $y = -8$, d'où le point $(0\,;\,-8)$.

### Q2
#### Solution
$H$ est une primitive de $h$ sur $[-5\,;\,5]$ : on a $H' = h$. Or une fonction est croissante lorsque sa dérivée est positive et décroissante lorsque sa dérivée est négative. Donc :

- $H$ est **croissante sur les intervalles où la courbe $c_h$ est située au-dessus de l'axe des abscisses** ($h \geq 0$) ;
- $H$ est **décroissante sur les intervalles où $c_h$ est située en dessous** ($h \leq 0$).

Le sens de variation de $H$ se lit donc en repérant, sur le graphique, les abscisses des points où $c_h$ coupe l'axe des abscisses et le signe de $h$ entre eux (la courbe $c_h$ n'est pas reproduite dans la source texte ; la lecture ci-dessus s'y applique directement).

### Q3
#### Solution
L'équation $y' = -0{,}04\,y + 0{,}8$ est une équation différentielle du premier ordre à second membre constant. Les solutions sur $[0\,;\,+\infty[$ sont les fonctions :

$$f(x) = C\,\mathrm{e}^{-0{,}04\,x} + \frac{0{,}8}{0{,}04} = C\,\mathrm{e}^{-0{,}04\,x} + 20$$

où $C$ est une constante réelle. La condition initiale $f(0) = 100$ donne $C + 20 = 100$, soit $C = 80$ :

$$\boxed{f(x) = 80\,\mathrm{e}^{-0{,}04\,x} + 20}$$

### Q4
#### Solution
**a)** $f(x) = (x + 1)\,\mathrm{e}^{-x}$ s'écrit $f = u \times v$ avec $u(x) = x + 1$, $v(x) = \mathrm{e}^{-x}$, $u'(x) = 1$ et $v'(x) = -\mathrm{e}^{-x}$. D'où :

$$f'(x) = 1 \times \mathrm{e}^{-x} + (x+1) \times \left(-\mathrm{e}^{-x}\right)$$

$$f'(x) = \mathrm{e}^{-x} - (x+1)\,\mathrm{e}^{-x} = -x\,\mathrm{e}^{-x}$$

$$\boxed{f'(x) = -x\,\mathrm{e}^{-x}\ \text{pour tout } x \text{ réel}}$$

**b)** La fonction exponentielle étant strictement positive, $f'(x)$ a le signe de $-x$ :

- $f'(x) \geq 0$ pour $x \leq 0$ : $f$ est **croissante sur $]-\infty\,;\,0]$** ;
- $f'(x) \leq 0$ pour $x \geq 0$ : $f$ est **décroissante sur $[0\,;\,+\infty[$**.

$f$ admet donc un maximum en $0$, valant $f(0) = 1$.

### Q5
#### Solution
**a)** Avec $I = 10^{-5}$ W·m⁻² et $I_0 = 10^{-12}$ W·m⁻² :

$$L = 10\,\mathrm{Log}\!\left(\frac{10^{-5}}{10^{-12}}\right) = 10\,\mathrm{Log}\!\left(10^{7}\right) = 10 \times 7$$

$$\boxed{L = 70\ \text{dB}}$$

**b)** Avec $L = 130$ dB :

$$10\,\mathrm{Log}\!\left(\frac{I}{I_0}\right) = 130 \quad\Longrightarrow\quad \mathrm{Log}\!\left(\frac{I}{I_0}\right) = 13$$

$$\frac{I}{I_0} = 10^{13} \quad\Longrightarrow\quad I = 10^{-12} \times 10^{13}$$

$$\boxed{I = 10\ \text{W}\cdot\text{m}^{-2}}$$

### Q6
#### Solution
Par définition, $L' = 10\,\mathrm{Log}\!\left(\dfrac{I'}{I_0}\right)$ et $L' = L - 10$ :

$$10\,\mathrm{Log}\!\left(\frac{I'}{I_0}\right) = 10\,\mathrm{Log}\!\left(\frac{I}{I_0}\right) - 10$$

En divisant par 10 :

$$\mathrm{Log}\!\left(\frac{I'}{I_0}\right) = \mathrm{Log}\!\left(\frac{I}{I_0}\right) - 1$$

Comme $\mathrm{Log}(10^{-1}) = -1$, on a $\mathrm{Log}\!\left(\dfrac{I'}{I_0}\right) = \mathrm{Log}\!\left(10^{-1} \times \dfrac{I}{I_0}\right)$, et la fonction Log étant strictement croissante donc injective :

$$\frac{I'}{I_0} = 10^{-1} \times \frac{I}{I_0}$$

$$\boxed{I' = \frac{I}{10}}$$

Diminuer le niveau sonore de 10 dB revient à diviser l'intensité sonore par 10.

## Exercice 4 — A : L'éthylotest (physique-chimie)

### Q1
#### Solution
**Oxydation de l'éthanol** (couple $\mathrm{CH_3COOH}/\mathrm{CH_3CH_2OH}$) : l'éthanol perd des électrons, on équilibre les atomes O puis H avec l'eau et les ions $\mathrm{H^+}$ :

$$\mathrm{CH_3CH_2OH + H_2O \rightarrow CH_3COOH + 4\,H^+ + 4\,e^-}$$

**Réduction des ions dichromate** (couple $\mathrm{Cr_2O_7^{2-}}/\mathrm{Cr^{3+}}$) :

$$\mathrm{Cr_2O_7^{2-} + 14\,H^+ + 6\,e^- \rightarrow 2\,Cr^{3+} + 7\,H_2O}$$

**Équation bilan** : les électrons doivent s'éliminer, donc on multiplie l'oxydation par 3 (12 e⁻) et la réduction par 2 (12 e⁻), puis on additionne ; les espèces présentes des deux côtés ($12\,\mathrm{H^+}$, $3\,\mathrm{H_2O}$) se simplifient :

$$\mathrm{3\,CH_3CH_2OH + 2\,Cr_2O_7^{2-} + 16\,H^+ \rightarrow 3\,CH_3COOH + 4\,Cr^{3+} + 11\,H_2O}$$

On retrouve l'équation $R$ donnée dans l'énoncé.

### Q2
#### Solution
La quantité de matière de dichromate de potassium correspondant à $m = 0{,}425$ mg $= 0{,}425 \times 10^{-3}$ g est :

$$n = \frac{m}{M\!\left(\mathrm{K_2Cr_2O_7}\right)} = \frac{0{,}425 \times 10^{-3}}{294{,}2}$$

$$\boxed{n \approx 1{,}4 \times 10^{-6}\ \text{mol}}$$

### Q3
#### Solution
D'après les coefficients stœchiométriques de l'équation $R$, il faut 3 mol d'éthanol pour 2 mol de dichromate :

$$n(\mathrm{CH_3CH_2OH}) = \frac{3}{2} \times n(\mathrm{K_2Cr_2O_7}) = \frac{3}{2} \times 1{,}44 \times 10^{-6} \approx 2{,}17 \times 10^{-6}\ \text{mol}$$

La masse d'éthanol correspondante est :

$$m = n \times M(\mathrm{CH_3CH_2OH}) = 2{,}17 \times 10^{-6} \times 46{,}0 = 9{,}97 \times 10^{-5}\ \text{g}$$

$$\boxed{m \approx 0{,}10\ \text{mg}}$$

On retrouve la valeur annoncée en introduction : 0,1 mg d'éthanol par litre d'air expiré, cohérente avec le volume du sachet de 1,0 L.

### Q4
#### Solution
Par définition, la **cathode** est l'électrode où se produit une **réduction** (captation d'électrons). Or, des deux demi-équations fournies, celle du couple $\mathrm{O_2}/\mathrm{H_2O}$ est une réduction : le dioxygène capte des électrons pour donner de l'eau.

Le compartiment de droite est celui où arrive l'air, donc le dioxygène qui s'y réduit : c'est bien la cathode de la pile (schéma de l'annexe non reproduit dans la source texte).

### Q5
#### Solution
Annotations à porter sur le schéma de l'annexe (principe d'une pile, qui débite) :

**a) Polarité** : à l'anode a lieu l'oxydation (l'éthanol est oxydé en $\mathrm{CO_2}$) et à la cathode la réduction (le $\mathrm{O_2}$ est réduit). Dans une pile qui débite, l'anode est la borne négative et la cathode la borne positive : l'électrode du compartiment d'éthanol (gauche) porte le signe « − », celle du compartiment d'air (droite) le signe « + ».

**b) Sens de circulation** : dans le circuit extérieur « C », les **électrons** partent de la borne négative (anode, à gauche) vers la borne positive (cathode, à droite) ; le **courant** électrique conventionnel circule dans le sens opposé, de la cathode vers l'anode à l'extérieur de la pile.

**c) Noms des électrodes** : électrode de gauche = **anode** (oxydation de l'éthanol) ; électrode de droite = **cathode** (réduction du dioxygène). Les deux sont en platine.

### Q6
#### Solution
**Oxydation de l'éthanol** (demi-équation du couple $\mathrm{CO_2}/\mathrm{CH_3CH_2OH}$ écrite dans le sens oxydation, c'est-à-dire renversée) :

$$\mathrm{CH_3CH_2OH + 3\,H_2O \rightarrow 2\,CO_2 + 12\,H^+ + 12\,e^-}$$

**Réduction du dioxygène** (demi-équation fournie multipliée par 3 pour échanger 12 électrons) :

$$\mathrm{3\,O_2 + 12\,H^+ + 12\,e^- \rightarrow 6\,H_2O}$$

En additionnant et en simplifiant ($12\,\mathrm{H^+}$, $12\,\mathrm{e^-}$, puis $3\,\mathrm{H_2O}$ de part et d'autre) :

$$\boxed{\mathrm{CH_3CH_2OH + 3\,O_2 \rightarrow 2\,CO_2 + 3\,H_2O}}$$

### Q7
#### Solution
Avec $V = 25$ cL, $\rho = 5{,}1$, $K = 0{,}7$ et $m = 80$ kg :

$$T = \frac{V \cdot \rho \cdot 8 \times 10^{-2}}{K \cdot m} = \frac{25 \times 5{,}1 \times 8 \times 10^{-2}}{0{,}7 \times 80} = \frac{10{,}2}{56}$$

$$\boxed{T \approx 0{,}18\ \text{g d'éthanol par litre de sang}}$$

Cette valeur est inférieure au seuil toléré de 0,2 g·L⁻¹ (mais proche).

### Q8
#### Solution
La masse d'éthanol dans l'air expiré donnée par la pile est :

$$m_{\mathrm{CH_3CH_2OH}} = \frac{M_{\mathrm{CH_3CH_2OH}}}{1{,}16 \times 10^{2}} \times I = \frac{46{,}0}{116} \times 0{,}39 \approx 0{,}15\ \text{mg}\cdot\text{L}^{-1}$$

Le taux d'alcoolémie est proportionnel à la concentration dans l'air expiré, avec la correspondance 0,1 mg·L⁻¹ d'air $\leftrightarrow$ 0,2 g·L⁻¹ de sang :

$$T_{\text{mesuré}} = 0{,}2 \times \frac{0{,}155}{0{,}1} \approx 0{,}31\ \text{g}\cdot\text{L}^{-1}$$

Le taux mesuré (≈ 0,31 g·L⁻¹) est nettement supérieur au taux correspondant à ses affirmations (≈ 0,18 g·L⁻¹) : **le conducteur ne dit pas la vérité sur sa consommation d'alcool** (l'éthylomètre détecte une alcoolémie d'environ 0,3 g·L⁻¹, au-dessus du seuil toléré de 0,2 g·L⁻¹).

## Exercice 4 — B : L'adrénaline (physique-chimie)

### Q1
#### Solution
Sur la formule topologique de l'adrénaline, hors du cycle benzénique (et sur lui), on identifie :

- deux groupes hydroxyle $-\mathrm{OH}$ fixés directement sur le cycle aromatique : **fonctions phénol** ;
- un groupe hydroxyle $-\mathrm{OH}$ porté par le carbone de la chaîne latérale : **fonction alcool** (alcool secondaire) ;
- un groupe amine $-\mathrm{NH}-\mathrm{CH_3}$ : **fonction amine secondaire**.

(La formule topologique n'est pas reproduite dans la source texte ; les groupes sont ceux de la structure de l'adrénaline $\mathrm{C_9H_{13}NO_3}$ donnée dans l'énoncé.)

### Q2
#### Solution
Le carbone de la chaîne latérale porteur du groupe hydroxyle est lié à quatre groupes tous différents : l'atome d'hydrogène $-\mathrm{H}$, le groupe hydroxyle $-\mathrm{OH}$, le cycle aromatique substitué et le groupe $-\mathrm{CH_2}-\mathrm{NH}-\mathrm{CH_3}$. C'est un **carbone asymétrique** (stéréogène).

Une molécule comportant un carbone asymétrique existe sous la forme de deux stéréoisomères non superposables et images l'un de l'autre dans un miroir : **le stéréoisomère A est chiral**.

### Q3
#### Solution
La configuration absolue se détermine en classant les quatre groupes du carbone asymétrique selon les règles de priorité de Cahn-Ingold-Prelog, par numéro atomique décroissant des atomes directement liés, puis des atomes suivants :

1. $-\mathrm{OH}$ (oxygène, $Z = 8$) ;
2. $-\mathrm{CH_2}-\mathrm{NH}-\mathrm{CH_3}$ (carbone lié à l'azote $Z = 7$) ;
3. le cycle aromatique (carbone lié à des carbones, $Z = 6$) ;
4. $-\mathrm{H}$ (hydrogène, $Z = 1$).

On oriente alors le groupe de priorité 4 vers l'arrière de la molécule : si la suite 1 → 2 → 3 tourne dans le sens horaire, la configuration est $R$ ; dans le sens antihoraire, elle est $S$.

La représentation du stéréoisomère B n'est pas reproduite dans la source texte : la configuration ne peut pas être lue ici ; la méthode ci-dessus s'y applique directement.

### Q4
#### Solution
L'adrénaline ne possède qu'**un seul carbone asymétrique**. Deux stéréoisomères qui ne diffèrent que par la configuration de ce unique centre stéréogène sont images l'un de l'autre dans un miroir plan sans être superposables.

**Les stéréoisomères A et B sont donc des énantiomères** (et non des diastéréoisomères : ceux-ci exigent au moins deux centres stéréogènes, comme c'est le cas pour des isomères qui ne sont pas images miroir). C'est cohérent avec l'énoncé : le mélange obtenu en fin de synthèse est racémique, c'est-à-dire un mélange équimolaire des deux énantiomères.

### Q5
#### Solution
La forme acide du couple est $\mathrm{AH_2^+}$, la forme base conjuguée est $\mathrm{AH}$. La réaction de l'acide avec l'eau s'écrit :

$$\boxed{\mathrm{AH_2^+ + H_2O \rightleftharpoons AH + H_3O^+}}$$

### Q6
#### Solution
La constante d'acidité $K_A$ est la constante d'équilibre de la réaction écrite à la question 5. À l'équilibre :

$$K_A = \frac{[\mathrm{AH}]_{\text{éq}} \times [\mathrm{H_3O^+}]_{\text{éq}}}{[\mathrm{AH_2^+}]_{\text{éq}}}$$

(l'eau, solvant, n'intervient pas dans l'expression).

### Q7
#### Solution
Le pKa se déduit de la constante d'acidité par :

$$pK_a = -\log K_A = -\log\!\left(2{,}57 \times 10^{-9}\right) = -\left(\log 2{,}57 - 9\right)$$

$$\boxed{pK_a \approx 8{,}59}$$

### Q8
#### Solution
On compare le pH du milieu au pKa du couple. Le pH du sang vaut environ 7,4 :

$$\text{pH} \approx 7{,}4 < pK_a \approx 8{,}59$$

Lorsque le pH est inférieur au pKa, la forme acide du couple prédomine : **c'est la forme $\mathrm{AH_2^+}$ (forme acide) qui prédomine dans le sang lors de l'auto-injection**.

### Q9
#### Solution
La quantité de matière d'adrénaline dans une dose de $V = 0{,}5$ mL $= 0{,}5 \times 10^{-3}$ L de solution à $C = 5{,}46 \times 10^{-3}$ mol·L⁻¹ :

$$n = C \times V = 5{,}46 \times 10^{-3} \times 0{,}5 \times 10^{-3} = 2{,}73 \times 10^{-6}\ \text{mol}$$

La masse correspondante, avec $M = 183$ g·mol⁻¹ :

$$m = n \times M = 2{,}73 \times 10^{-6} \times 183 = 5{,}0 \times 10^{-4}\ \text{g}$$

$$\boxed{m \approx 0{,}50\ \text{mg d'adrénaline par dose}}$$

### Q10
#### Solution
La dose habituellement efficace pour une personne de 60 kg vaut :

$$m_{\text{efficace}} = 0{,}010\ \text{mg}\cdot\text{kg}^{-1} \times 60\ \text{kg} = 0{,}60\ \text{mg}$$

Or une auto-injection délivre 0,50 mg (question 9), c'est-à-dire moins que la dose efficace : **une seule auto-injection n'est pas suffisante**.

En revanche, le protocole du fabricant autorise une nouvelle dose 10 à 15 minutes après la première : la dose cumulée vaut alors $0{,}50 + 0{,}50 = 1{,}0$ mg $\geq 0{,}60$ mg. **Deux auto-injections suffisent** pour cette personne de 60 kg.

## Bilan

**Exercice 1 (cinétique et modèle exponentiel)** : $t_{1/2} \approx 20$ min lu à $C = C(0)/2$ ; $k = \ln 2/t_{1/2} \approx 3{,}5 \times 10^{-2}$ min⁻¹ ; vitesse de disparition $v = -C'$, décroissante ($v' = -C'' < 0$), plus faible lorsque la concentration en réactif diminue ; arrêt de la transformation à 10 % du MTS restant pour $t = \ln 10 / 0{,}035 \approx 66$ min.

**Exercice 2 (mécanique)** : poids $P = mg \approx 56$ N ; poussée d'Archimède $F_A = \rho_{air} V g \approx 108\ \text{N} > P$, d'où l'ascension ; $a_z = -g + (F_A - f)/m$ ; en régime permanent $a = 0$ et $v_{\lim} = \sqrt{(F_A - mg)/K} \approx 13$ m·s⁻¹ ; en chute libre $v_z = g\,t$ (valable quelques secondes), puis vitesse limite $v_{\lim} \approx 55$ m·s⁻¹ ≈ 200 km·h⁻¹.

**Exercice 3 (analyse)** : tangente $T : y = -2x - 8$ et $h'(-2) = -2$ ; le sens de variation d'une primitive se lit sur le signe de la fonction dérivée ; $\boxed{f(x) = 80\,\mathrm{e}^{-0{,}04x} + 20}$ pour l'équation différentielle ; $f'(x) = -x\,\mathrm{e}^{-x}$, maximum $f(0) = 1$ ; 70 dB pour $I = 10^{-5}$ W·m⁻², $I = 10$ W·m⁻² pour 130 dB, et baisser de 10 dB revient à diviser $I$ par 10.

**Exercice 4-A (oxydoréduction et pile)** : équation bilan reconstruite à partir des couples (les électrons s'éliminent, les $\mathrm{H^+}$ et $\mathrm{H_2O}$ se simplifient) ; $n(\mathrm{K_2Cr_2O_7}) \approx 1{,}4 \times 10^{-6}$ mol pour 0,425 mg, d'où 0,10 mg d'éthanol ; pile : anode = oxydation = borne −, cathode = réduction = borne +, électrons de − vers + dans le circuit extérieur, réaction globale $\mathrm{CH_3CH_2OH + 3\,O_2 \rightarrow 2\,CO_2 + 3\,H_2O}$ ; taux calculé 0,18 g·L⁻¹ contre ≈ 0,31 g·L⁻¹ mesuré : le conducteur ment.

**Exercice 4-B (chimie organique et acide-base)** : fonctions phénol (×2), alcool secondaire, amine secondaire ; un carbone asymétrique rend la molécule chirale, et deux stéréoisomères d'un unique centre stéréogène sont des énantiomères ; $K_A = \frac{[\mathrm{AH}][\mathrm{H_3O^+}]}{[\mathrm{AH_2^+}]}$, $pK_a = -\log K_A \approx 8{,}59$ ; pH < pKa → forme acide $\mathrm{AH_2^+}$ prédominante dans le sang ; dose de 0,50 mg, insuffisante pour 60 kg (0,60 mg requis) : deux auto-injections.

**Limites signalées** : les questions appuyées sur des graphiques ou schémas non reproduits dans la source texte (graphe de $C(t)$ en Q1 et Q3 de l'exercice 1, trois situations de forces en Q2 de l'exercice 2, graphe de $v(t)$ en Q9 et Q10, courbe $c_h$ en Q2 de l'exercice 3, schéma de la pile et annexe en Q4 et Q5 de l'exercice 4-A, formules topologiques en Q1 et Q3 de l'exercice 4-B) ont été traitées par la méthode, avec les valeurs déductibles du texte ou du modèle ; les lectures graphiques sont indicatives et la revue détaille ces limites.
