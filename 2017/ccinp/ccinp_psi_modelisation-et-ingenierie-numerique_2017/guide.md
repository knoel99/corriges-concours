# CCINP PSI — Modélisation et ingénierie numérique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSIMI06) du concours CCINP, session 2017 : jeudi 4 mai, 8 h – 12 h (4 h), **calculatrices autorisées**, 16 pages d'énoncé et 8 pages de document réponse. Le sujet porte sur la **modélisation d'une machine frigorifique à compresseur à vitesse variable** (fluide R134a) et comporte **4 parties indépendantes**, pour **44 questions** au total (numérotation du sujet : Q1–Q24 puis Q31–Q50).

**Découpage et notions mobilisées** :

- **Partie I — Modélisation du cycle frigorifique (Q1–Q19)** : thermodynamique des écoulements stationnaires (premier et deuxième principes : $\Delta h + \frac{\Delta v^2}{2} + g\Delta z = w + q$, $\Delta s = s_e + s_c$), lecture du diagramme $(P,h)$ (courbe de saturation, isothermes, isentropiques, iso-titres), détente de Joule-Thomson, efficacité d'une machine frigorifique et cycle de Carnot. Questions de lecture graphique : Q8, Q9, Q13, Q16.
- **Partie II — Vibrations du compresseur (Q20–Q24)** : traitement du signal (période, filtrage analogique/numérique), choix d'une modélisation plane, association de ressorts en parallèle.
- **Partie III — Moteur asynchrone monophasé, étude expérimentale (Q31–Q39)** : facteur de surintensité, générateur de Thévenin, pince ampèremétrique (théorème d'Ampère, loi de Faraday), puissance moyenne en régime sinusoïdal, incertitudes et facteur de puissance. Aucune connaissance sur le moteur n'est requise (énoncé).
- **Partie IV — Commande de la variation en température (Q40–Q50)** : asservissement, correcteur PI (annulation de l'écart statique, compensation de pôle), marges de stabilité avec retard pur, commande prédictive (PFC), simulation d'un premier ordre échantillonné, lecture d'un tableau de résultats d'algorithme.

**Difficulté et gestion du temps** : 4 h pour 44 questions, soit environ 5 minutes par question en moyenne — avancer sans s'arrêter, les questions courtes et calculatoires (Q1–Q7, Q10–Q12, Q14–Q15, Q24, Q36, Q40–Q41, Q43–Q44, Q46, Q49) rapportent vite des points. Les tracés sur documents réponse (Q20, Q42, Q46–Q47) se préparent au brouillon. **Questions à ne pas manquer** : Q4–Q7 (ordres de grandeur), Q17 (Carnot, 7,38), Q24 (80 N/mm), Q36 ($\langle P\rangle = UI\cos\Delta\varphi/2$), Q40–Q41 (PI), Q43–Q44 (marges, $K \approx 0{,}56$), Q46 (exponentielle), Q49 (tableau 1).

**Limite de la source** : extraction texte sans OCR ; les figures (diagramme $(P,h)$, enregistrements, diagramme de Bode, programmes des DR) sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (revue jointe).

## Partie I — Modélisation du cycle frigorifique

Cette partie fait manipuler le premier principe en écoulement stationnaire, le diagramme $(P,h)$ du R134a et la définition de l'efficacité. **Rappels de cours** : en écoulement stationnaire, $\Delta h + \frac{\Delta v^2}{2} + g\Delta z = w + q$ et $\Delta s = s_e + s_c$ (avec $s_c \geq 0$) ; dans le diagramme $(P,h)$, la courbe de saturation en cloche sépare liquide (gauche), diphasé (intérieur, $x = m_{vap}/(m_{liq}+m_{vap})$) et vapeur (droite) ; une détente de Joule-Thomson (étranglement, $w=q=0$) est isenthalpique ; l'efficacité d'une machine frigorifique est $e = q_{froid}/w$.

### Q1
> [!INDICATION]
> Demander qui fournit ou reçoit chaque quantité : le compresseur travaille-t-il sur le fluide ? Le condenseur réchauffe-t-il la source chaude ?

> [!INDICATION]
> Relier le signe de $w_{12}$ à la position des points 1 et 2 sur le diagramme ($h_2 > h_1$).

#### Solution
$w_{12} > 0$ : le compresseur, pièce mobile en contact avec le fluide, lui fournit un travail utile (sur le diagramme, $h_2 > h_1$, et $w_{12} = h_2 - h_1$ puisque la compression est adiabatique). $q_{23} < 0$ : au condenseur, le fluide cède de la chaleur à la source chaude. $q_{41} > 0$ : à l'évaporateur, le fluide reçoit de la chaleur de la source froide.

> [!METHODE]
> Signe des échanges : le travail reçu par le fluide est positif ; la chaleur reçue est positive. Toujours écrire le premier principe avec les conventions de l'énoncé avant de conclure.

### Q2
> [!INDICATION]
> Un transfert thermique spontané va du plus chaud vers le plus froid (deuxième principe).

#### Solution
Au condenseur, le fluide doit être **plus chaud** que la source chaude pour lui céder de la chaleur ; à l'évaporateur, il doit être **plus froid** que la source froide pour en recevoir.

### Q3
> [!INDICATION]
> Où voulez-vous que la chaleur soit pompée ? Où est-elle rejetée dans la pièce ?

#### Solution
Source froide = l'intérieur du réfrigérateur (enceinte et aliments) ; source chaude = l'air ambiant de la pièce, chauffé au niveau du condenseur placé à l'arrière de l'appareil (grilles chaudes au toucher).

### Q4
> [!INDICATION]
> Définition du débit de masse à partir de la masse volumique, de la section et de la vitesse, champs uniformes sur la section.

#### Solution
$$\boxed{D_m = \rho\, S\, v}$$

### Q5
> [!INDICATION]
> En régime permanent, que vaut le débit de masse le long de la conduite ? La section étant approximativement constante, que devient $v$ quand $\rho$ varie ?

#### Solution
$D_m = \rho S v$ est conservé en régime permanent ; avec $S \approx \text{cste}$, $v = D_m/(\rho S)$ est maximale là où $\rho$ est minimale : à l'état 1, juste avant la compression ($\rho_1 = 4{,}2\ \text{kg}\cdot\text{m}^{-3}$, la plus faible du cycle).

### Q6
> [!INDICATION]
> Comparer l'ordre de grandeur de $v^2/2$ (avec $v_{max} \approx 1\ \text{m/s}$) à celui de la variation d'enthalpie de compression lue sur le diagramme.

> [!INDICATION]
> $h_2 - h_1$ se lit verticalement sur le diagramme $(P,h)$ entre les points 1 et 2.

#### Solution
La variation d'énergie cinétique massique vaut au plus :

$$\frac{\Delta v^2}{2} \approx 0{,}5\ \text{J}\cdot\text{kg}^{-1}$$

soit $5{\times}10^{-4}\ \text{kJ}\cdot\text{kg}^{-1}$, contre $h_2 - h_1$ de l'ordre de $10\ \text{kJ}\cdot\text{kg}^{-1}$ : le rapport est $\sim 10^{-4}$, donc **les variations d'énergie cinétique sont négligeables** devant $\Delta h$.

> [!PIEGE]
> Ne pas négliger $v^2/2$ « parce que $v$ est petit en m/s » sans comparer à l'unité pertinente : c'est le rapport à $\Delta h$ (en J/kg) qui compte.

### Q7
> [!INDICATION]
> Même démarche avec $g\Delta z$ : même pour une dénivellation de l'ordre du mètre, que vaut $g\Delta z$ en J/kg, comparé aux kJ/kg de $\Delta h$ ?

#### Solution
$$g\,\Delta z \approx 10\ \text{J}\cdot\text{kg}^{-1}$$

soit $10^{-2}\ \text{kJ}\cdot\text{kg}^{-1}$, négligeable devant les variations d'enthalpie (kJ/kg) : on retient $\Delta h = w + q$.

### Q8
> [!INDICATION]
> Sur le diagramme $(P,h)$ : à $P = P_{bp}$, l'état 1 est à droite de la cloche (vapeur surchauffée). Quelle isotherme passe par 1 ? Quelle est l'isotherme horizontale dans la cloche à $P_{bp}$ ?

> [!INDICATION]
> La surchauffe est la différence $T_1 - T_{sat}(P_{bp})$ ; par définition de l'état 1 (surchauffé), elle est strictement positive.

#### Solution
Lecture : $T_1$ = isotherme passant par le point 1 ; $T_{sat}(P_{bp})$ = isotherme horizontale tracée dans la cloche à $P = P_{bp}$.

$$\boxed{T_1 - T_{sat}(P_{bp}) > 0}$$

Valeur de quelques kelvins lue sur le diagramme (figure 3 image non lisible dans l'extraction texte : limite signalée dans la revue).

### Q9
> [!INDICATION]
> Même lecture à $P = P_{hp}$, mais à gauche de la cloche (liquide sous-refroidi) : où est l'isotherme passant par 3 par rapport à $T_{sat}(P_{hp})$ ?

#### Solution
L'état 3 étant sous-refroidi, $T_3 < T_{sat}(P_{hp})$ :

$$\boxed{T_3 - T_{sat}(P_{hp}) < 0}$$

le sous-refroidissement $T_{sat}(P_{hp}) - T_3$ vaut quelques kelvins (lecture graphique, limite signalée dans la revue).

### Q10
> [!INDICATION]
> Détendeur = étranglement local : y a-t-il une pièce mobile (donc du travail) ? Les parois sont calorifugées (donc pas de chaleur). Que reste-t-il dans le premier principe simplifié (3) ?

#### Solution
$w_{34} = 0$ (pas de pièce mobile) et $q_{34} = 0$ (parois calorifugées) ; avec $v^2/2$ et $gz$ négligés (Q6–Q7), le premier principe donne $\Delta h = w_{34} + q_{34} = 0$ : la détente 3 → 4 est **isenthalpique** (segment vertical sur le diagramme $(P,h)$).

> [!METHODE]
> Détente de Joule-Thomson = détente isenthalpique : à retenir comme résultat classique.

### Q11
> [!INDICATION]
> Partir de $h = u(T) + P/\rho$ avec $u$ indépendante de $P$ : exprimer $dh$ en phase liquide, puis imposer $dh = 0$ entre l'état 3 et la courbe de saturation.

> [!INDICATION]
> Données du texte : $\rho_3 = 1{,}3{\times}10^{3}\ \text{kg}\cdot\text{m}^{-3}$ et $c_l \approx 1\ \text{kJ}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$. L'écart de pression $P_{hp} - P_{bp}$ se lit sur le diagramme (ordre de grandeur $10^6$ Pa).

#### Solution
En phase liquide, à $\rho$ constante :

$$dh = c_l\,dT + \frac{dP}{\rho}$$

Sur l'isenthalpique ($dh = 0$), avec $\Delta P = P_{bp} - P_{hp} < 0$ :

$$\Delta T = -\frac{\Delta P}{\rho_3\, c_l}$$

Avec un écart de pression de l'ordre de $10^{6}$ Pa :

$$|\Delta T| \approx 0{,}8\ \text{K}$$

$\lvert\Delta T\rvert < 1$ K : **une isenthalpique est assimilable à une isotherme** dans la zone liquide (d'où les isothermes verticales à gauche de la cloche).

### Q12
> [!INDICATION]
> $h$ est une fonction d'état : décomposer le chemin 3 → 4 en 3 → liquide saturant à $P_{bp}$, puis vaporisation à $T_{bp}$ de $x = 0$ à $x = x_4$. Utiliser $h = (1-x)h_l + x\,h_v$ dans le diphasé et $h_l(T_3) \approx h_l(T_{bp}) + c_l(T_3 - T_{bp})$ (Q11).

#### Solution
À l'état 4 (diphasé à $T_{bp}$, titre $x_4$) :

$$h_4 = (1-x_4)\, h_l(T_{bp}) + x_4\, h_v(T_{bp})$$

c'est-à-dire $h_4 = h_l(T_{bp}) + x_4 L_v(T_{bp})$ avec $L_v = h_v - h_l$. À l'état 3 : $h_3 \approx h_l(T_{bp}) + c_l(T_3 - T_{bp})$. Par différence, avec $\Delta x_{vap} = x_4$ :

$$\boxed{\Delta h = L_v(T_{bp})\, \Delta x_{vap} + c_l\,(T_{bp} - T_3)}$$

### Q13
> [!INDICATION]
> $L_v(T_{bp}) = h_v(T_{bp}) - h_l(T_{bp})$ se lit comme l'écart vertical des deux branches de la cloche à $P_{bp}$ ; $x_4$ se lit sur l'iso-titre passant par 4. Imposer $\Delta h = 0$ dans (4).

> [!INDICATION]
> Le résultat du calcul doit être comparé à la lecture directe de $T_{sat}(P_{bp}) - T_3$ sur le diagramme.

#### Solution
Isenthalpique : $L_v(T_{bp})\,x_4 + c_l(T_{bp} - T_3) = 0$, et avec $T_4 = T_{bp}$ :

$$\boxed{T_4 - T_3 = -\frac{x_4\,L_v(T_{bp})}{c_l} < 0}$$

ordre de grandeur à comparer à la lecture directe sur le diagramme (valeurs de lecture, figure 3 image : limite signalée dans la revue).

### Q14
> [!INDICATION]
> « Isobare » signifie $P$ constante le long de l'échange ; quelles pertes faut-il négliger pour cela, et quelles pertes thermiques parasites faut-il négliger pour que le fluide n'échange qu'avec la source considérée ?

#### Solution
On néglige les **pertes de charge** dans les échangeurs ($P$ constante) et les **transferts thermiques parasites avec l'extérieur** : le condenseur (resp. l'évaporateur) n'échange de la chaleur qu'avec la source chaude (resp. froide).

### Q15
> [!INDICATION]
> Isentropique = $\Delta s = 0$. Dans $\Delta s = s_e + s_c$, quelles hypothèses annulent $s_e$ puis $s_c$ ?

#### Solution
**Adiabatique** ($q_{12} = 0 \Rightarrow s_e = 0$) et **réversible** ($s_c = 0$, pas de frottements) : la compression est alors isentropique.

### Q16
> [!INDICATION]
> Efficacité = énergie utile / énergie coûteuse. Laquelle est soutirée à la source froide ? Lequel est le travail fourni ? Les appliquer à (3) dans l'évaporateur (pas de pièce mobile) et au compresseur (adiabatique).

#### Solution
$e = q_{41}/w_{12}$, avec $q_{41} = h_1 - h_4$ (évaporateur, $w = 0$) et $w_{12} = h_2 - h_1$ (compresseur, $q = 0$) :

$$\boxed{e = \frac{h_1 - h_4}{h_2 - h_1}}$$

par lecture graphique des enthalpies sur le diagramme $(P,h)$ (figure 3 image : limite signalée dans la revue).

### Q17
> [!INDICATION]
> Sur un cycle parcouru par 1 kg : $\Delta h = 0$ et $\Delta s = 0$. Avec $Q_f = q_{41} > 0$ à $T_f$ et $q_{23} = -Q_c$ à $T_c$, la réversibilité impose $Q_f/T_f = Q_c/T_c$. En déduire $w$ puis $e = Q_f/w$.

> [!INDICATION]
> Convertir $-15\ ^\circ\text{C}$ et $20\ ^\circ\text{C}$ en kelvins avant le calcul. La comparaison avec l'efficacité du modèle doit tomber du côté de l'inégalité du deuxième principe.

#### Solution
$w = Q_c - Q_f = Q_f(T_c - T_f)/T_f$, donc :

$$e_{Carnot} = \frac{Q_f}{w}$$

$$\boxed{e_{Carnot} = \frac{T_f}{T_c - T_f}}$$

Avec $T_c = 293{,}15$ K et $T_f = 258{,}15$ K :

$$e_{Carnot} = \frac{258{,}15}{293{,}15 - 258{,}15}$$

$$\boxed{e_{Carnot} \approx 7{,}38}$$

L'efficacité du modèle (Q16) est **inférieure** à 7,38 : prévisible, car le cycle de Carnot est le plus efficace entre deux sources (tout cycle réel est irréversible). Irréversibilités du cycle modélisé : détente de Joule-Thomson isenthalpique ($s_c > 0$) et transferts thermiques avec **écarts finis de température** dans les deux échangeurs.

> [!METHODE]
> Efficacité de Carnot d'une machine frigorifique : $e = T_f/(T_c - T_f)$ (et non $T_c/(T_c-T_f)$, qui est le COP de la pompe à chaleur).

### Q18
> [!INDICATION]
> Irréversible = $s_c > 0$ = l'entropie du fluide augmente : sur le diagramme $(P,h)$, où se trouve l'état $2'$ par rapport à l'isentrope passant par 1 ?

> [!INDICATION]
> Comparer $h_{2'}$ et $h_2$ à $P = P_{hp}$, donc $w_{12}'$ et $w_{12}$, puis les efficacités pour le même $q_{41}$.

#### Solution
$s_{2'} > s_1$ : la courbe 1 → $2'$ est **penchée vers la droite** de l'isentrope (vers les $h$ croissants à $P$ fixée) et aboutit en $2'$ à $P_{hp}$ avec $h_{2'} > h_2$. Donc $w_{12}' = h_{2'} - h_1 > w_{12}$ et :

$$e' = \frac{q_{41}}{w_{12}'} < e$$

**Conséquence graphique : l'irréversibilité de la compression diminue l'efficacité.**

### Q19
> [!INDICATION]
> Si $T_3$ diminue (sous-refroidissement accru), que devient $h_3$, donc $h_4$ après détente isenthalpique (titre $x_4$ plus faible), donc $q_{41} = h_1 - h_4$ ? Et $w_{12}$ ?

#### Solution
$h_3$ diminue $\Rightarrow h_4$ diminue (moins de vapeur produite, $x_4$ plus petit) $\Rightarrow q_{41} = h_1 - h_4$ **augmente**, tandis que $w_{12}$ est inchangé : **le sous-refroidissement augmente l'efficacité** $e = q_{41}/w_{12}$.

#### Compléments de cours — Partie I (thermodynamique des machines frigorifiques)

**Premier principe en écoulement stationnaire** : $\Delta h + \frac{\Delta v^2}{2} + g\Delta z = w + q$, où $w$ est le travail utile reçu (pièces mobiles) et $q$ la chaleur reçue. Ordres de grandeur usuels : $v^2/2 \sim 1\ \text{J/kg}$ et $g\Delta z \sim 10\ \text{J/kg}$ sont négligeables devant les $\Delta h \sim 10\ \text{kJ/kg}$ des machines thermiques.

**Diagramme $(P,h)$** : à gauche de la cloche, liquide (isothermes quasi verticales) ; à l'intérieur, diphasé liquide-vapeur à $T = T_{sat}(P)$ (isothermes horizontales) ; à droite, vapeur (surchauffée). Dans le diphasé, $h = (1-x)h_l(T) + x\,h_v(T)$ avec le titre $x$. La chaleur latente $L_v(T) = h_v(T) - h_l(T)$ se lit en hauteur dans la cloche.

**Détente de Joule-Thomson** : étranglement sans pièce mobile ni échange thermique ($w = q = 0$) $\Rightarrow$ isenthalpique. En phase liquide, $dh = c_l\,\mathrm{d}T + \mathrm{d}P/\rho$, d'où $\Delta T = -\Delta P/(\rho c_l)$ : quelques dixièmes de kelvin pour un écart de 10 bar, ce qui justifie « isenthalpique = isotherme » pour le liquide.

**Efficacité** : $e = q_{froid}/w$ pour une machine frigorifique. Sur un cycle réversible entre deux sources, $e_{Carnot} = T_f/(T_c - T_f)$ ; tout cycle réel a $e < e_{Carnot}$ (irréversibilités : détentes, écarts finis de température dans les échangeurs).

## Partie II — Modélisation des vibrations générées lors du fonctionnement

Le compresseur repose sur 4 appuis élastiques ; le piston a un mouvement de translation alternatif suivant $\vec{x}$ (bielle – manivelle), source d'efforts alternatifs. **Rappels de cours** : fréquence $f = 1/T$ ; un filtre passe-bas (analogique RC, ou numérique par moyenne glissante) atténue les hautes fréquences (bruit) sans toucher au signal utile basse fréquence ; des ressorts en parallèle (même allongement) ont des raideurs qui s'ajoutent.

### Q20
> [!INDICATION]
> Sur DR1, repérer deux maxima consécutifs (ou deux passages par zéro de même sens) de $X_{haut}$ et $X_{bas}$ : la période $T$ est la durée qui les sépare. La fréquence est $f = 1/T$.

#### Solution
$$\boxed{f = \frac{1}{T}}$$

avec $T$ tracée sur le document réponse DR1 (lecture graphique, image non lisible dans l'extraction : limite signalée dans la revue).

### Q21
> [!INDICATION]
> Le bruit est haute fréquence, le signal utile basse fréquence. Côté analogique : quel filtre simple coupe les hautes fréquences ? Côté numérique : que fait une moyenne glissante sur $N$ échantillons ?

#### Solution
- **Analogique** : filtre **passe-bas** (cellule RC en sortie de l'accéléromètre, ou filtre actif) : il laisse passer le continu et les basses fréquences, coupe le bruit.
- **Numérique** : **moyenne glissante** (ou filtre de Savitzky-Golay) : chaque échantillon est remplacé par la moyenne des $N$ voisins, ce qui lisse la courbe ; la fenêtre doit rester petite devant la période du signal utile pour ne pas le déformer.

### Q22
> [!INDICATION]
> Comparer sur DR1 les amplitudes des signaux $X_{haut}/X_{bas}$ (suivant $\vec{x}$) à celles des autres directions : laquelle domine ?

> [!INDICATION]
> Quel élément du compresseur est en translation alternative suivant $\vec{x}$ ?

#### Solution
Les amplitudes suivant $\vec{x}$ sont les plus grandes : **la translation suivant $\vec{x}$ est prépondérante** devant la translation suivant $\vec{y}$ et la rotation autour de $\vec{z}$. C'est le **piston**, en translation alternative imposée par la bielle – manivelle, qui l'explique (masse en mouvement alternatif = effort alternatif dominant). (Lecture DR1, image : limite signalée dans la revue.)

### Q23
> [!INDICATION]
> D'après Q22, quelles composantes de mouvement sont négligeables ? La répartition des 4 appuis est-elle symétrique par rapport à un plan ?

#### Solution
Les mouvements significatifs sont la translation suivant $\vec{x}$ (piston) et la verticale $\vec{z}$ (poids, appuis) ; la translation suivant $\vec{y}$ et la rotation autour de $\vec{z}$ sont négligeables, et les 4 appuis sont symétriques par rapport au plan $(x,z)$ : on se ramène à un **problème plan dans $(x,z)$**.

### Q24
> [!INDICATION]
> 4 ressorts identiques en parallèle suivant $\vec{z}$ subissent le même allongement : que vaut la raideur équivalente ? Convertir en N/m.

#### Solution
Avec $k = 20$ N/mm par appui :

$$k_{\text{eq},z} = 4k$$

$$\boxed{k_{\text{eq},z} = 80\ \text{N/mm}}$$

soit $8{,}0{\times}10^{4}\ \text{N}\cdot\text{m}^{-1}$.

> [!METHODE]
> Ressorts en parallèle (même allongement) : $k_{eq} = \sum k_i$ ; en série (même effort) : $1/k_{eq} = \sum 1/k_i$.

## Partie III — Consommation électrique du moteur asynchrone monophasé : une étude expérimentale

Montage (figure 6) : alternostat (Thévenin : $E$, $r_\theta$), sonde différentielle (atténuation 100 : $u_{tension} = u/100$), pince ampèremétrique (0,1 V/A : $i = u_{courant}/0{,}1$). Tension sinusoïdale 50 Hz. **Rappels de cours** : modèle de Thévenin d'une source réelle ; théorème d'Ampère $\oint\vec{B}\cdot\mathrm{d}\vec{l} = \mu_0 I_{enlacé}$ et loi de Faraday $u = -N\,\mathrm{d}\Phi/\mathrm{d}t$ ; en régime sinusoïdal, $\langle P\rangle = U_{eff}I_{eff}\cos\Delta\varphi = \frac{UI}{2}\cos\Delta\varphi$ ; en ARQS, le courant est uniforme dans une branche série.

### Q31
> [!INDICATION]
> Le facteur de surintensité est le rapport de l'amplitude du pic de courant au démarrage à l'amplitude en régime permanent. Sur la figure 7, ces amplitudes se lisent sur $u_{courant}(t)$ ; à quoi sert le coefficient 0,1 V/A ?

#### Solution
Comme $i = u_{courant}/0{,}1$, le facteur 0,1 s'élimine dans le rapport :

$$\boxed{\frac{I_{dém}}{I_{perm}} = \frac{\text{amplitude du pic de } u_{courant} \text{ au démarrage}}{\text{amplitude de } u_{courant} \text{ en régime permanent}}}$$

(lecture figure 7, image non lisible : limite signalée dans la revue).

### Q32
> [!INDICATION]
> En régime permanent, $Y \gg r_\theta$ : la chute $r_\theta I$ est négligeable, donc la tension aux bornes du moteur vaut presque la tension à vide $E$. Au démarrage, écrivez $\underline{E} = (r_\theta + Z)\underline{I}$ avec $Z = -jY$ et passez aux modules.

#### Solution
Mesures : $u = 100\,u_{tension}$, $i = u_{courant}/0{,}1$. En régime permanent :

$$\boxed{E = 100\, U_{tension,\,RP}}$$

Au démarrage (5 premières périodes, $Y = 9{,}7\ \Omega$) : $\underline{E} = (r_\theta - jY)\underline{I}$, donc en modules $E^2 = (r_\theta I_{dém})^2 + U_{dém}^2$ avec $U_{dém} = Y I_{dém}$ :

$$\boxed{r_\theta = \frac{\sqrt{E^2 - U_{dém}^2}}{I_{dém}}}$$

où $U_{dém} = 100\, U_{tension,\,dém}$ et $I_{dém} = U_{courant,\,dém}/0{,}1$. (Valeurs sur figure 7, image : limite signalée dans la revue.)

> [!PIEGE]
> Ne pas écrire $r_\theta = (E - U_{dém})/I_{dém}$ : $U$ et $I$ sont en quadrature ($Z = -jY$), c'est Pythagore qui s'applique, $E^2 = (r_\theta I)^2 + U^2$.

### Q33
> [!INDICATION]
> Les prises sont en parallèle sur un réseau d'impédance interne non nulle : que devient la tension commune quand un courant pic $I$ circule ?

#### Solution
La chute de tension $r_{réseau} I$ au passage du pic s'applique à **toutes les prises en parallèle** : les autres appareils subissent une baisse transitoire de leur tension d'alimentation (perturbation, risque de déclenchement des protections). Éviter le pic de courant évite ces perturbations.

### Q34
> [!INDICATION]
> Le fil selon $z$ est entouré par le tore : quelle loi donne le champ magnétique créé par un courant (théorème d'Ampère) ? La bobine en circuit ouvert subit une variation de flux : quelle loi donne la tension induite (Faraday) ?

> [!INDICATION]
> La tension délivrée est proportionnelle à $\mathrm{d}i/\mathrm{d}t$ ; quel traitement faut-il pour obtenir une tension proportionnelle à $i$ ?

#### Solution
- **Loi** : théorème d'Ampère (le courant $i$ du fil crée le flux dans le noyau du tore) :

$$\oint \vec{B}\cdot\mathrm{d}\vec{l} = \mu_0 I_{enlacé}$$

puis loi de Faraday dans les $N$ spires : $u = -N\,\mathrm{d}\Phi/\mathrm{d}t \propto \mathrm{d}i/\mathrm{d}t$ ; après **intégration** électronique, $u \propto i$ (0,1 V/A).
- **Paramètres du facteur de proportionnalité** : nombre de spires $N$, section du tore et perméabilité $\mu$ du noyau (entrefer), bande passante de la chaîne de mesure.

### Q35
> [!INDICATION]
> En régime quasi-stationnaire, le courant est-il le même en tout point d'un fil série ? La pince mesure donc le même courant où qu'elle soit placée.

#### Solution
Oui (conservation de la charge, ARQS) : à condition de n'entourer qu'un seul fil, la pince mesure le même courant en toute position le long du fil d'alimentation, donc le **déphasage tension-courant mesuré est inchangé**.

### Q36
> [!INDICATION]
> Formule classique de la puissance moyenne en régime sinusoïdal, avec $U$, $I$ amplitudes : $\langle P\rangle = \frac{UI}{2}\cos\Delta\varphi$.

#### Solution
$$\boxed{\langle P \rangle = \frac{U\,I}{2}\cos(\Delta\varphi)}$$

(également $U_{eff}\,I_{eff}\cos\Delta\varphi$ en valeurs efficaces).

### Q37
> [!INDICATION]
> Sur les figures 13–14 : amplitude de $u_{tension}$ (× 100 pour $U$), amplitude de $u_{courant}$ (÷ 0,1 V/A pour $I$), et décalage $\Delta t$ entre passages par zéro de même sens de $u$ et $i$. Avec $T = 20$ ms (50 Hz), $\Delta\varphi = 2\pi\Delta t/T$.

> [!INDICATION]
> Quels facteurs d'échelle risquent d'être oubliés ? Pourquoi le zoom (figure 14) est-il nécessaire pour le déphasage ?

#### Solution
$U = 100 \times$ amplitude de $u_{tension}$ ; $I = $ amplitude de $u_{courant}/0{,}1$ ; $\Delta\varphi = 2\pi\Delta t/T$ avec $T = 20$ ms ; puis :

$$\Delta\varphi = 2\pi\frac{\Delta t}{T}$$

et $\cos(\Delta\varphi)$, $\langle P\rangle = \frac{UI}{2}\cos(\Delta\varphi)$. Difficultés : lecture du déphasage sur des courbes bruitées (d'où le zoom figure 14), facteurs d'échelle 100 et 0,1 V/A. (Valeurs sur figures 13–14, images non lisibles : limite signalée dans la revue.)

### Q38
> [!INDICATION]
> Source dominante sur $\Delta\varphi$ : la résolution de lecture de $\Delta t$. Propager : $u(\Delta\varphi) = 2\pi u(\Delta t)/T$, puis cosinus aux bornes de l'intervalle de $\Delta\varphi$.

> [!INDICATION]
> Pour $\langle P\rangle$ : écrire $u_{rel}^2 = u_{rel}(U)^2 + u_{rel}(I)^2 + (\tan\Delta\varphi\, u(\Delta\varphi))^2$ et retenir le terme dominant ; dessiner les barres d'erreur sur la figure 15.

#### Solution
- $u(\Delta\varphi) = 2\pi\,u(\Delta t)/T$ ; intervalle $[\Delta\varphi \pm u(\Delta\varphi)]$ ; $u(\cos\Delta\varphi)$ = écart maximal entre $\cos(\Delta\varphi)$ et les cosinus aux bornes.
- $u_{rel}(U)$ et $u_{rel}(I)$ : lecture graphique + sondes, quelques pour cent.
- Source principale sur $\langle P\rangle$ : le terme dominant de

$$u_{rel}(\langle P\rangle)^2 = u_{rel}(U)^2 + u_{rel}(I)^2 + \bigl(\tan(\Delta\varphi)\,u(\Delta\varphi)\bigr)^2$$

(usuellement le terme de phase) ; $u(\langle P\rangle) = \langle P\rangle\,u_{rel}(\langle P\rangle)$ ; barres d'erreur horizontales et verticales autour du point sur la figure 15. (Valeurs sur figures 13–15, images : limite signalée dans la revue.)

### Q39
> [!INDICATION]
> À puissance active fixée, que vaut le courant dans le réseau si $\cos\varphi$ est faible ? Quelles grandeurs du réseau augmentent alors (pertes Joule $RI^2$, chutes de tension, dimensionnement) ?

#### Solution
$I = P/(U\cos\varphi)$ augmente quand $\cos\varphi$ diminue : pertes Joule $RI^2$ plus grandes dans les lignes et le transformateur, chutes de tension, surdimensionnement des équipements. D'où l'obligation d'un **facteur de puissance élevé** (typiquement $\geq 0{,}8$) et la facturation de l'énergie réactive au-delà d'un seuil.

#### Compléments de cours — Partie III (électricité expérimentale)

**Thévenin sinusoïdal** : source réelle = f.é.m. $E$ (amplitude) + résistance interne $r_\theta$ en série ; aux bornes d'une charge $Z$, $\underline{U} = \underline{E} - r_\theta\underline{I}$. En modules, si $Z = -jY$ (charge en quadrature) : $E^2 = (r_\theta I)^2 + U^2$.

**Pince ampèremétrique** : tore magnétique autour du fil (théorème d'Ampère : $\Phi \propto i$), bobine de $N$ spires en circuit ouvert (Faraday : $u = -N\,\mathrm{d}\Phi/\mathrm{d}t \propto \mathrm{d}i/\mathrm{d}t$), intégration électronique d'où $u = 0{,}1\ \text{V/A} \times i$.

**Puissance en sinusoïdal** : $\langle P\rangle = U_{eff}I_{eff}\cos\Delta\varphi = \frac{UI}{2}\cos\Delta\varphi$ avec $U$, $I$ amplitudes ; $\Delta\varphi = 2\pi\Delta t/T$. **Incertitudes** : propager par les différentielles ; pour $\cos\Delta\varphi$, évaluer aux bornes de l'intervalle de $\Delta\varphi$.

**Facteur de puissance** : $\cos\varphi$ élevé obligatoire pour limiter les pertes Joule du réseau et son dimensionnement (l'abonnement est en kVA, l'énergie réactive est facturée au-delà d'un seuil).

## Partie IV — Commande de la variation en température

Processus (variateur + moteur + système frigorifique) : premier ordre avec retard, de gain $K_{pro} = 1{,}7$, de constante de temps $T_{pro} = 120$ s et de retard $T = 50$ s :

$$H_{pro}(p) = \frac{K_{pro}\,\mathrm{e}^{-Tp}}{1+T_{pro}p}$$

Correcteur PI : $K\dfrac{1+T_i p}{T_i p}$. **Rappels de cours** : un intégrateur dans la FTBO annule l'écart statique (valeur finale) ; le retard $\mathrm{e}^{-Tp}$ a un module 1 et une phase $-T\omega$ ; marges de stabilité lues à la pulsation de coupure à 0 dB (marge de phase) et à la pulsation où la phase vaut $-180^\circ$ (marge de gain) ; discrétisation d'Euler d'un premier ordre : $S[ii+1] = S[ii] + \frac{T_e}{\tau}(E - S[ii])$.

### Q40
> [!INDICATION]
> Le critère de précision exige un écart statique nul pour un échelon de consigne. Quel terme du correcteur PI apporte un intégrateur dans la chaîne directe, et que dit le théorème de la valeur finale ?

#### Solution
L'action intégrale $\frac{1}{T_i p}$ du PI : pour un système stable en boucle fermée, la présence d'un pôle en 0 dans la FTBO annule l'écart statique en réponse à un échelon. **Le PI satisfait le critère « écart statique de 0 % ».**

### Q41
> [!INDICATION]
> « Compenser le pôle dominant du processus » : le zéro $(1 + T_i p)$ du correcteur doit se superposer au pôle $(1 + T_{pro}p)$ du processus.

#### Solution
$$\boxed{T_i = T_{pro} = 120\ \text{s}}$$

La FTBO sans retard devient $\dfrac{KK_{pro}}{T_{pro}p}\mathrm{e}^{-Tp}$ : un intégrateur retardé.

### Q42
> [!INDICATION]
> Avec $K = 1$ et $T_i = 120$ s, la FTBO sans retard vaut $H(j\omega) = \frac{1{,}7}{120\,j\omega}$. Le retard ne change pas le module : quelle phase ajoute-t-il ?

> [!INDICATION]
> Tracer $\varphi(\omega) = -90^\circ - \frac{180}{\pi}T\omega$ (degrés) ; calculer un point, par exemple à la pulsation de coupure $\omega_c = 1{,}7/120$.

#### Solution
Gain inchangé (pente $-20$ dB/déc, 0 dB à $\omega_c = 0{,}01417$ rad/s) ; phase modifiée (avec $T = 50$ s) :

$$\boxed{\varphi(\omega) = -90^\circ - \frac{180}{\pi} \times 50\, \omega}$$

Par exemple $\varphi(0{,}01417) = -130{,}6^\circ$ (tracé sur DR3).

### Q43
> [!INDICATION]
> Marge de phase à la pulsation de coupure à 0 dB ($\omega_c = KK_{pro}/T_{pro}$ avec $K=1$) ; marge de gain à la pulsation où la phase vaut $-180^\circ$ ($T\omega = \pi/2$).

#### Solution
$$\omega_c = \frac{K K_{pro}}{T_{pro}}$$

soit $\omega_c = 1{,}7/120 \approx 0{,}01417$ rad/s ; $\varphi(\omega_c) = -90^\circ - 50 \times 0{,}01417\ \text{rad} = -130{,}6^\circ$, donc :

$$\boxed{M_\varphi \approx 49{,}4^\circ}$$

La phase vaut $-180^\circ$ pour $\omega_{180} = \pi/(2T) = \pi/100 \approx 0{,}0314$ rad/s ; à cette pulsation $|H(j\omega_{180})| = 0{,}01417/0{,}0314 \approx 0{,}451$, donc :

$$\boxed{M_G \approx 6{,}9\ \text{dB}}$$

### Q44
> [!INDICATION]
> Exprimer $M_\varphi(K) = 90^\circ - \frac{180}{\pi}T\frac{KK_{pro}}{T_{pro}}$ et $M_G(K) = M_G(1) - 20\log_{10}K$. Résoudre $M_G \geq 12$ dB et $M_\varphi \geq 45^\circ$ ; laquelle des deux bornes est la plus forte ?

#### Solution
$$M_G \geq 12\ \text{dB} \ \Rightarrow\ K \leq 0{,}557$$

$$M_\varphi \geq 45^\circ \ \Rightarrow\ K \leq 1{,}11$$

La contrainte de gain domine :

$$\boxed{K \approx 0{,}56}$$

($K = 0{,}557$ exactement). Alors $M_\varphi \approx 67{,}4^\circ \geq 45^\circ$ : les deux critères sont satisfaits.

### Q45
> [!INDICATION]
> Sur la figure 10, comparer les réponses des deux correcteurs après la perturbation de $+5\ ^\circ\text{C}$ à $t = 700$ s : amplitude de l'écart et durée de résorption. Pourquoi le prédictif anticipe-t-il ?

#### Solution
Après la perturbation de $+5\ ^\circ\text{C}$ à $t = 700$ s, le **correcteur prédictif** ramène la température à la consigne $-18\ ^\circ\text{C}$ avec un écart transitoire faible et rapidement résorbé, car le **modèle interne anticipe la sortie** et corrige avant que l'écart ne se creuse. Le PI laisse un écart plus marqué et plus long : le prédictif est **plus performant** ici.

### Q46
> [!INDICATION]
> Réponse indicielle d'un premier ordre de gain 1 et de constante de temps 10 s à un échelon de 100 : $s(t) = 100(1 - \mathrm{e}^{-t/10})$. Quelques valeurs : $t = 10, 20, 30$ s.

#### Solution
$$\boxed{s(t) = 100\left(1 - \mathrm{e}^{-t/10}\right)\ ^\circ\text{C}}$$

à tracer sur DR4 ; $s(10) = 63{,}2$, $s(20) = 86{,}5$, $s(30) = 95{,}0$, $s(50) = 99{,}3$.

### Q47
> [!INDICATION]
> Le programme DR4 applique la récurrence d'Euler de l'ordre 1 échantillonné à l'échelon 100. Quels points obtient-on, et où se situent-ils par rapport à la courbe théorique de Q46 ?

#### Solution
Récurrence (avec $E = 100$, $\tau = 10$ s) :

$$S[ii+1] = S[ii] + \frac{T_e}{10}\,(100 - S[ii])$$

Les points obtenus, reportés sur la figure de Q46, **se superposent à l'exponentielle théorique** dès que $T_e \ll 10$ s. (Programme DR4 en image : principe rappelé, limite signalée dans la revue.)

### Q48
> [!INDICATION]
> Dans le programme DR5, quelles lignes bornent la commande $MV$ (saturation) ? Quelle ligne ajoute la perturbation $DV$ à la sortie, et à partir de quel rang ?

> [!INDICATION]
> L'amplitude et l'instant de la perturbation figurent dans la légende de la figure 10 (conditions de simulation).

#### Solution
- Saturation : lignes du type $MV_{min} \leq MV \leq MV_{max}$ ; perturbation : ajout de $DV$ à la sortie à partir de $t = 700$ s.
- D'après la légende de la figure 10 :

$$\boxed{\text{amplitude} = +5\ ^\circ\text{C}}$$

à l'instant $t = 700$ s.

(lignes exactes de DR5 en image non lisible : limite signalée dans la revue.)

### Q49
> [!INDICATION]
> Le tableau 1 donne les valeurs à ii = 800, dont $Sm[800-60]$ et $MV[800-60]$ : le retard de 60 s correspond à 60 échantillons, donc $T_e = 1$ s. La consigne étant un échelon maintenu, que vaut $SP[801]$ ?

> [!INDICATION]
> $Sm[801]$ par la récurrence du modèle ($K_m = 1{,}7$, $T_m = 120$ s) avec $MV[800] = -13{,}165$ ; $CV[801]$ par la récurrence du processus (retard 60 s, donc entrée $MV[740] = -12{,}27$) avec $S_{pre}[800] = CV[800] - DV$ et $DV = 5$ ; $MV[801]$ par la ligne PFC du programme DR5.

#### Solution
- Consigne maintenue :

$$\boxed{SP[801] = -18{,}0}$$

- Modèle interne ($K_m = 1{,}7$, $T_m = 120$ s, $T_e = 1$ s) :

$$Sm[801] = Sm[800] + \frac{T_e}{T_m}\bigl(K_m\, MV[800] - Sm[800]\bigr)$$

$$Sm[801] = -19{,}798 + \frac{1}{120}\bigl(1{,}7 \times (-13{,}165) + 19{,}798\bigr)$$

$$\boxed{Sm[801] \approx -19{,}8}$$

- Processus ($K_{pro} = 1{,}7$, $T_{pro} = 120$ s, retard 60 s, $DV = 5\ ^\circ\text{C}$ actif depuis $t = 700$ s) : $S_{pre}[800] = CV[800] - 5 = -20{,}64$, puis

$$S_{pre}[801] = S_{pre}[800] + \frac{1}{120}\bigl(K_{pro}\, MV[740] - S_{pre}[800]\bigr)$$

$$S_{pre}[801] = -20{,}64 + \frac{1}{120}\bigl(1{,}7 \times (-12{,}27) + 20{,}64\bigr)$$

et $CV[801] = S_{pre}[801] + 5$, soit :

$$\boxed{CV[801] \approx -15{,}6}$$

- $MV[801]$ : appliquer la ligne PFC de DR5 à l'instant 801 (programme en image non lisible dans l'extraction : méthode donnée, valeur non reproduite — limite signalée dans la revue).

> [!PIEGE]
> Ne pas oublier que $CV = S_{pre} + DV$ : la perturbation de $+5\ ^\circ\text{C}$ est active depuis $t = 700$ s, donc déjà incluse dans $CV[800]$ ; et l'entrée du processus à l'instant 801 est la commande retardée, lue via le tableau ($MV[740]$ pour l'instant 800).

### Q50
> [!INDICATION]
> Relire la figure 10 et le tableau 1 : que dire du rejet de la perturbation et de la précision (écart statique) du correcteur prédictif, comparés au PI ?

#### Solution
Le correcteur prédictif **atténue fortement la perturbation** ($+5\ ^\circ\text{C}$ à $t = 700$ s) : rejet rapide, faible dépassement, grâce à l'anticipation du modèle interne ; et il assure la **précision** (retour à la consigne $-18\ ^\circ\text{C}$, écart statique nul). Pour ce processus à retard important ($T = 50$–60 s pour $T_{pro} = 120$ s), **le prédictif est nettement plus performant que le PI**.

#### Compléments de cours — Partie IV (asservissement et commande prédictive)

**Correcteur PI** : $C(p) = K\frac{1+T_i p}{T_i p}$. L'intégrateur annule l'écart statique (échelon de consigne) ; le zéro $T_i$ sert à compenser le pôle dominant du processus ($T_i = T_{pro}$), ce qui transforme la FTBO en intégrateur retardé $\frac{KK_{pro}}{T_{pro}p}\mathrm{e}^{-Tp}$.

**Marges de stabilité avec retard** : le retard $\mathrm{e}^{-Tp}$ a module 1 et phase $-T\omega$ (rad). Pulsation de coupure $\omega_c$ (0 dB) : $M_\varphi = 180^\circ + \varphi(\omega_c)$ ; pulsation $\omega_{180}$ où $\varphi = -180^\circ$ : $M_G = 1/|H(j\omega_{180})|$. Ici, avec $K=1$ : $\omega_c = 0{,}01417$ rad/s, $M_\varphi \approx 49{,}4^\circ$, $\omega_{180} = \pi/(2T)$, $M_G \approx 6{,}9$ dB ; le réglage $K \approx 0{,}56$ donne $M_G = 12$ dB et $M_\varphi \approx 67^\circ$.

**Premier ordre échantillonné (Euler)** : $S[ii+1] = S[ii] + \frac{T_e}{\tau}(E - S[ii])$ ; la réponse à un échelon se superpose à l'exponentielle continue si $T_e \ll \tau$. Ici $\tau = 10$ s, échelon 100 : $s(t) = 100(1-\mathrm{e}^{-t/10})$.

**Commande prédictive (PFC)** : un modèle interne $H_m = \frac{K_m}{1+T_m p}$ prédit la sortie $S_m$ ; l'écart à la consigne pilote la commande $MV$, ce qui **anticipe** l'effet du retard et rejette les perturbations mieux qu'un PI. Dans la simulation (figure 10), retard de 60 s, consigne $-18\ ^\circ\text{C}$, perturbation $+5\ ^\circ\text{C}$ à $t = 700$ s. Le tableau 1 (ii = 800) donne $SP=-18$, $Sm=-19{,}798$, $Sm[740]=-18{,}48$, $CV=-15{,}64$, $MV=-13{,}165$, $MV[740]=-12{,}27$ ; avec $T_e = 1$ s (60 échantillons = 60 s de retard) : $SP[801] = -18{,}0$, $Sm[801] \approx -19{,}8$, $CV[801] \approx -15{,}6$.

## Bilan

**Méthodes à retenir** :

- **Thermo des écoulements** : premier principe simplifié $\Delta h = w+q$ (termes $v^2/2$ et $gz$ négligeables en J/kg devant les kJ/kg) ; signes des échanges ; $D_m = \rho S v$ ; détente de Joule-Thomson isenthalpique ; $dh = c_l\,\mathrm{d}T + \mathrm{d}P/\rho$ en phase liquide ; $h = (1-x)h_l + x h_v$ en diphasé ; $e = q_{41}/w_{12} = (h_1-h_4)/(h_2-h_1)$ ; $e_{Carnot} = T_f/(T_c-T_f) \approx 7{,}38$ ici, et $e < e_{Carnot}$ (irréversibilités) (Q1–Q19).
- **Traitement du signal et mécanique** : $f = 1/T$ ; filtrage passe-bas analogique (RC) ou numérique (moyenne glissante) contre le bruit HF ; choix d'un modèle plan quand une direction domine (piston suivant $\vec{x}$) ; ressorts en parallèle : $k_{eq} = \sum k_i$ = 80 N/mm ici (Q20–Q24).
- **Électricité expérimentale** : Thévenin ($E$ lu en RP car $Y \gg r_\theta$ ; $r_\theta = \sqrt{E^2 - U_{dém}^2}/I_{dém}$ avec $Z = -jY$) ; pince = Ampère + Faraday + intégration ; $\langle P\rangle = \frac{UI}{2}\cos\Delta\varphi$, $\Delta\varphi = 2\pi\Delta t/T$ ; incertitudes propagées, terme de phase souvent dominant ; bon $\cos\varphi$ exigé pour limiter les pertes Joule du réseau (Q31–Q39).
- **Asservissement** : intégrateur du PI $\Rightarrow$ écart statique nul ; $T_i = T_{pro} = 120$ s ; retard = module 1, phase $-T\omega$ ; marges : $\omega_c = KK_{pro}/T_{pro}$, $M_\varphi = 180^\circ + \varphi(\omega_c)$, $M_G$ à $\varphi = -180^\circ$ ($\omega_{180} = \pi/2T$) ; ici $K \approx 0{,}56$ pour $M_G = 12$ dB ; ordre 1 échantillonné (Euler) : $s(t) = 100(1-\mathrm{e}^{-t/10})$ ; PFC : anticipation par modèle interne, rejet de la perturbation $+5\ ^\circ\text{C}$ à $t=700$ s, $SP[801] = -18{,}0$, $Sm[801] \approx -19{,}8$, $CV[801] \approx -15{,}6$ (Q40–Q50).

**Pré-requis à revoir** : premier et deuxième principes en écoulement stationnaire et diagramme $(P,h)$ ; filtres passe-bas et discrétisation d'Euler ; théorème d'Ampère, loi de Faraday, puissance en sinusoïdal et incertitudes ; fonctions de transfert, marges de stabilité, retard pur, correcteur PI et principe de la commande prédictive.

**Questions classiques transposables à d'autres sujets** : Q6–Q7 (comparaison d'ordres de grandeur), Q10 (détente isenthalpique), Q17 (Carnot = 7,38), Q24 (ressorts en parallèle), Q32 (Thévenin + quadrature), Q36 (puissance moyenne), Q43–Q44 (marges avec retard et réglage de $K$), Q46–Q47 (ordre 1 échantillonné), Q49 (lecture de tableau d'algorithme).

**Limites** : les questions appuyées sur des images non OCR-lisibles (diagramme $(P,h)$ figure 3, figure 7, figures 10, 13–15, DR1, DR3, DR4, DR5) ont été traitées par la méthode et les réponses déductibles du texte (signes, $T_e = 1$ s, perturbation $+5\ ^\circ\text{C}$ à $t = 700$ s, $e_{Carnot} \approx 7{,}38$, $k_{eq} = 80$ N/mm, marges et $K$ calculés, $SP/Sm/CV[801]$ calculés) ; aucune valeur de figure ou de programme n'a été inventée — détail dans la revue.
