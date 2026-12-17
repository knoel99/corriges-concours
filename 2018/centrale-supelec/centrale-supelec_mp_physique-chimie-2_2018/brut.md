# Centrale-Supélec MP — Physique-chimie 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique-chimie 2 du concours Centrale-Supélec, filière MP, session 2018 (4 h, calculatrices autorisées), intitulée « Géophysique de la planète Terre ». Le sujet comporte **cinq parties et 48 questions** :

- **Partie I (Q1–Q9)** : champ gravitationnel terrestre (théorème de Gauss gravitationnel), variation avec l'altitude et gradient vertical (unité gal), champ de pesanteur dans le référentiel terrestre (force d'inertie d'entraînement) ;
- **Partie II (Q10–Q14)** : mesure de g par pendule (expérience de Richter à Cayenne, 1672) et par ressort vertical ; intérêt du ressort de LaCoste de longueur au repos nulle ;
- **Partie III (Q15–Q27)** : gravimètre à fléau de LaCoste et Romberg — énergie potentielle, couple, montage astate, inclinaison d'un petit angle φ, oscillateur harmonique, sensibilité de 1 µgal ;
- **Partie IV (Q28–Q37)** : anomalie gravimétrique créée par une sphère enterrée (Gauss, superposition), lien profondeur/largeur à mi-hauteur, détection de cavités, dissimulation d'or ;
- **Partie V (Q38–Q48)** : prospection électrique des sols — résistivité, injection de courant par électrodes, facteur géométrique, configuration de Wenner, modèle à deux terrains et abaque CH1.

Notions mobilisées : théorème de Gauss, référentiel non galiléen, oscillateur harmonique et énergie potentielle, électrocinétique en régime quasi stationnaire (loi d'Ohm locale), superposition. Les questions repérées par une barre en marge demandent de l'initiative. Un ensemble de valeurs numériques est donné en fin d'énoncé (G, R_T, M_T, 1 gal = 1 cm·s⁻², 1 µgal).

**Limite de la source** : le sujet a été extrait en texte ; les figures (1 à 19) sont des images sans texte. Pour les questions qui s'y appuient (schémas, courbes, abaque), la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## I.A — Champ gravitationnel créé par la Terre

### Q1
#### Solution
Analogie formelle entre gravitation et électrostatique : la masse joue le rôle de la charge (toujours positive), le champ gravitationnel $\vec{G}$ celui du champ électrostatique $\vec{E}$, et la constante $-G$ celui de $1/(4\pi\varepsilon_0)$ (signe $-$ car la gravitation est uniquement attractive). La force sur un corps de masse $m$ s'écrit $\vec{F} = m\vec{G}$, comme $\vec{F} = q\vec{E}$.

Théorème de Gauss gravitationnel : le flux de $\vec{G}$ à travers une surface fermée ne dépend que de la masse intérieure :

$$\boxed{\oiint_{S} \vec{G}\cdot d\vec{S} = -4\pi G\, M_{\text{int}}}$$

### Q2
#### Solution
Par symétrie sphérique, $\vec{G} = G_r(r)\,\vec{e}_r$. Le flux à travers la sphère de rayon $r = R_T + z > R_T$ vaut $4\pi r^2 G_r$, d'où $G_r = -GM_T/r^2$ :

$$\boxed{\vec{G}_T(z) = -\frac{G M_T}{(R_T+z)^2}\,\vec{e}_r = -\frac{G M_T}{(R_T+z)^2}\,\vec{e}_z}$$

### Q3
#### Solution
On développe à partir de l'expression de Q2 :

$$\mathcal{G}_T(z) = \frac{G M_T}{R_T^2}\left(1+\frac{z}{R_T}\right)^{-2}$$

avec $(1+u)^{-2} \approx 1 - 2u$ pour $u \ll 1$ :

$$\boxed{\mathcal{G}_T(z) \approx \frac{G M_T}{R_T^2}\left(1 - 2\frac{z}{R_T}\right)}$$

## I.B — Variation du champ gravitationnel avec l'altitude

### Q4
#### Solution
D'après Q3, la variation relative vaut $|\Delta\mathcal{G}_T|/\mathcal{G}_T \approx 2z/R_T$. Elle atteint 1,00 % pour :

$$z = \frac{0{,}01}{2}\,R_T = 0{,}005 \times 6{,}37\times 10^{6}\ \text{m}$$

$$\boxed{z \approx 3{,}2\times 10^{4}\ \text{m} \approx 32\ \text{km}}$$

### Q5
#### Solution
En dérivant l'expression exacte de Q2 et en évaluant en $z \approx 0$ :

$$\frac{d\mathcal{G}_T}{dz} = -\frac{2 G M_T}{(R_T+z)^3} \approx -\frac{2 G M_T}{R_T^3}$$

$$\boxed{\frac{d\mathcal{G}_T}{dz} \approx -\frac{2 g_0}{R_T} \quad\text{avec}\quad g_0 = \frac{G M_T}{R_T^2}}$$

Signification physique : c'est la variation de l'attraction par mètre d'altitude — le coefficient de la correction d'altitude dite « free-air » en gravimétrie ; physiquement, c'est le gradient de marée, c'est-à-dire la différence d'attraction gravitationnelle subie par deux points voisins séparés verticalement (c'est lui qui étire les corps le long de la verticale).

### Q6
#### Solution
Numériquement, $g_0 = GM_T/R_T^2 = 6{,}67\times10^{-11}\times5{,}97\times10^{24}/(6{,}37\times10^{6})^2 \approx 9{,}81\ \text{m}\cdot\text{s}^{-2}$, donc :

$$\left|\frac{d\mathcal{G}_T}{dz}\right| = \frac{2\times 9{,}81}{6{,}37\times10^{6}} \approx 3{,}08\times10^{-6}\ \text{s}^{-2}$$

Conversion : 1 gal = 1 cm·s⁻² = 10⁻² m·s⁻², donc 1 µgal = 10⁻⁸ m·s⁻² ; exprimée par centimètre :

$$\boxed{\left|\frac{d\mathcal{G}_T}{dz}\right| \approx 3{,}1\ \mu\text{gal}\cdot\text{cm}^{-1}}$$

Commentaire : le gradient est minuscule, mais supérieur à la sensibilité de 1 µgal des gravimètres actuels — un changement d'altitude de 1 cm déplace déjà g d'environ 3 µgal : toute mesure gravimétrique doit être corrigée de l'altitude (correction free-air), et réciproquement une anomalie de 1 µgal correspond à seulement ≈ 3 mm d'altitude.

## I.C — Champ de pesanteur terrestre

### Q7
#### Solution
Le point M, fixe dans le référentiel terrestre, décrit un cercle de rayon $\rho = R_T\cos\varphi$ autour de l'axe de rotation, à la vitesse angulaire $\omega$ ; son accélération dans le référentiel géocentrique est centripète : $\vec{a}_e = -\omega^2 R_T\cos\varphi\ \vec{u}_{(\Delta)}$. La force d'inertie d'entraînement vaut $\vec{F}_{ie} = -m\vec{a}_e$ :

$$\boxed{\vec{F}_{ie} = m\,\omega^2 R_T\cos\varphi\ \vec{u}_{(\Delta)}}$$

### Q8
#### Solution
Par définition, $\vec{P} = m\vec{g} = \vec{F}_{\text{grav}} + \vec{F}_{ie}$, donc :

$$\vec{g} = -\frac{G M_T}{R_T^2}\,\vec{e}_r + \omega^2 R_T\cos\varphi\ \vec{u}_{(\Delta)}$$

Schéma (à tracer) : au point M, le vecteur $-g_0\vec{e}_r$ pointe vers le centre C ; le vecteur $\omega^2 R_T\cos\varphi\ \vec{u}_{(\Delta)}$ est perpendiculaire à l'axe de rotation et dirigé vers l'extérieur (vers l'équateur) ; $\vec{g}$ est leur somme, légèrement inclinée par rapport à la direction radiale vers l'équateur, et légèrement plus faible que $g_0$.

### Q9
#### Solution
À l'équateur, $\varphi = 0$ et $\vec{u}_{(\Delta)} = \vec{e}_r$ : le terme d'inertie est colinéaire au champ gravitationnel et s'y oppose. Avec $\omega = 2\pi/86164\ \text{s} = 7{,}292\times10^{-5}\ \text{rad}\cdot\text{s}^{-1}$ :

$$\frac{\omega^2 R_T}{g_0} = \frac{(7{,}292\times10^{-5})^2\times 6{,}37\times10^{6}}{9{,}81}$$

$$\boxed{\frac{\omega^2 R_T}{g_0} \approx 3{,}5\times10^{-3} \approx 0{,}35\ \% \quad(\approx 1/290)}$$

Commentaire : faible mais non négligeable — à l'équateur, le terme d'« inertie centrifuge » abaisse g d'environ 34 mgal, soit l'essentiel de la différence observée entre g à l'équateur et g aux pôles (le reste vient du bourrelet équatorial, qui rend $R_T$ plus grand à l'équateur).

## II.A — Le pendule de Richter

### Q10
#### Solution
Aux petits angles, le pendule simple vérifie $\ddot{\theta} + (g/l)\theta = 0$, soit $T = 2\pi\sqrt{l/g}$. La mesure de la période $T$ (la longueur $l$ étant connue) remonte à g :

$$\boxed{g = \frac{4\pi^2 l}{T^2}}$$

### Q11
#### Solution
« Bat la seconde » signifie $T_{\text{Paris}} = 2$ s. À Cayenne, l'horloge retarde de 2 min 28 s = 148 s par jour : en 86400 s réelles, le pendule effectue $86400/T_C$ oscillations, affichées comme $2\times 86400/T_C$ secondes. D'où :

$$T_C = \frac{2\times 86400}{86400-148} \approx 2{,}0034\ \text{s}$$

Comme $g \propto 1/T^2$ :

$$\frac{g_C}{g_P} = \left(\frac{86400-148}{86400}\right)^2 \approx 1 - 2\times\frac{148}{86400} = 0{,}99657$$

$$\boxed{g_{\text{Cayenne}} \approx 9{,}81\times 0{,}99657 \approx 9{,}78\ \text{m}\cdot\text{s}^{-2}}$$

Les valeurs de g diffèrent à Cayenne et à Paris à cause de la **latitude** (Cayenne ≈ 5° N, Paris ≈ 49° N : le terme d'inertie d'entraînement de Q7–Q9 y est plus grand) et de l'**aplatissement de la Terre** ($R_T$ plus grand à l'équateur, donc attraction plus faible). Les altitudes indiquées (Paris 28–131 m, Cayenne 0–105 m) jouent un rôle négligeable : $2z/R_T \approx 3\times10^{-5}$, soit ≈ 0,003 %, très inférieur aux 0,34 % observés.

### Q12
#### Solution
De $g = 4\pi^2 l/T^2$ vient $\Delta g/g = 2\Delta T/T$, donc :

$$\Delta T = \frac{T}{2}\,\frac{\Delta g}{g} = \frac{2}{2}\times\frac{10^{-8}}{9{,}81}$$

$$\boxed{\Delta T \approx 1\times10^{-9}\ \text{s} \approx 1\ \text{ns}}$$

Il faudrait mesurer la période du pendule de Richter à la nanoseconde — impossible avec une horloge de 1672, qui ne résolvait que des secondes par jour.

## II.B — Le pendule vertical

### Q13
#### Solution
À l'équilibre d'un ressort usuel, $k\,l = m g$, donc une variation $\Delta g$ produit une variation d'allongement :

$$\Delta l = \frac{m\,\Delta g}{k} = l\,\frac{\Delta g}{g}$$

Pour un ressort usuel de laboratoire ($k \approx 10\ \text{N}\cdot\text{m}^{-1}$, $m \approx 0{,}1$ kg, soit $l \approx 0{,}1$ m) et $\Delta g = 10\ \mu\text{gal} = 10^{-7}\ \text{m}\cdot\text{s}^{-2}$ :

$$\boxed{\Delta l \approx 0{,}1\times\frac{10^{-7}}{9{,}81} \approx 10^{-9}\ \text{m} \approx 1\ \text{nm}}$$

C'est indétectable : la résolution d'une règle (≈ 0,1 mm) est 10⁵ fois trop grossière. Un ressort usuel ne peut pas déceler une variation de 10 µgal.

### Q14
#### Solution
Pour un ressort de longueur au repos $s_0$, la tension vaut $k(s-s_0)$ ; si $s_0 = 0$, elle vaut simplement $k s$, proportionnelle à la longueur totale. Comme on le voit en Q18–Q19, le couple élastique comporte alors un terme que l'on peut rendre **identique** au couple de pesanteur pour tout angle $\theta$ (couple nul quel que soit $\theta$) : le fléau est en équilibre indifférent, dit « astate », et une variation même minime de g le déplace fortement. Avec un ressort ordinaire ($s_0 \neq 0$), l'annulation n'est possible qu'à un angle particulier, l'équilibre garde une raideur finie et la sensibilité est très inférieure.

## III — Gravimètre à fléau de LaCoste et Romberg

### Q15
#### Solution
Principe : une masse $m$ fixée à l'extrémité d'une tige pivotant sans frottement autour de $O$ est retenue par un ressort. À l'équilibre, le couple du poids équilibre le couple du ressort ; en réglant la longueur $y$ (position du point d'ancrage du ressort), on amène le fléau à une position de référence, et la valeur de $y$ (ou l'angle d'équilibre) est directement reliée à $g$. Grâce au ressort de longueur au repos nulle, on réalise un réglage astate (couple nul pour tout $\theta$) qui amplifie considérablement les petites variations de g : l'appareil atteint une incertitude typique de 1 µgal.

### Q16
#### Solution
La masse $m$ étant à la cote $-a\sin\theta$, l'énergie potentielle totale (pesanteur + élastique) vaut :

$$\boxed{E_p(\theta) = -m g a\sin\theta + \frac{1}{2}k\,(s-s_0)^2}$$

### Q17
#### Solution
Dans le triangle formé par $O$, le point d'ancrage du ressort et le point d'attache sur la tige, l'angle en $O$ vaut $\pi/2 + \theta$ ; la loi des cosinus donne $s^2 = y^2 + b^2 - 2yb\cos(\pi/2+\theta)$ :

$$\boxed{s = \sqrt{y^2 + b^2 + 2yb\sin\theta}}$$

### Q18
#### Solution
Pour une rotation pure, $\Gamma = -\partial E_p/\partial\theta$. Avec $\partial s/\partial\theta = yb\cos\theta/s$ :

$$\Gamma = mga\cos\theta - k(s-s_0)\frac{yb\cos\theta}{s} = \left(mga - kyb + \frac{kyb\,s_0}{s}\right)\cos\theta$$

$$\boxed{\Gamma = \left(mga - kyb + \frac{kyb\,s_0}{\sqrt{y^2+b^2+2yb\sin\theta}}\right)\cos\theta}$$

### Q19
#### Solution
Si $s_0 = 0$ : $\Gamma = (mga - kyb)\cos\theta$. Le couple s'annule pour **tout** $\theta$ lorsque $y = mga/(kb)$, et alors :

$$\boxed{g = \frac{k\,b\,y}{m\,a}}$$

On détermine g en mesurant le $y$ qui amène le fléau à l'équilibre (couple nul). Un ressort « classique » ($s_0 \neq 0$) ne convient pas : le terme résiduel $kyb\,s_0/s$ dépend de $\theta$, l'annulation n'est possible qu'en des angles isolés, l'équilibre garde une raideur finie — pas d'amplification astate.

### Q20
#### Solution
Le point d'ancrage étant incliné d'un angle $\varphi$, l'angle en $O$ vaut $\pi/2 + \theta - \varphi$, d'où :

$$\boxed{s = \sqrt{y^2 + b^2 + 2yb\sin(\theta-\varphi)}}$$

et, avec $s_0 = 0$ :

$$E'_p(\theta) = -mga\sin\theta + \frac{1}{2}k\,s^2$$

$$\boxed{E'_p(\theta) = -mga\sin\theta + \frac{1}{2}k\left(y^2 + b^2 + 2yb\sin(\theta-\varphi)\right)}$$

### Q21
#### Solution
Sans inclinaison ($\varphi = 0$), au réglage astate $y = mga/(kb)$, le potentiel $E_p = -mga\sin\theta + \frac12 k(y^2+b^2+2yb\sin\theta) = \frac12 k(y^2+b^2)$ est **constant** : équilibre indifférent, le fléau n'a aucune position stable (sur la figure 6 à gauche, $E_p$ décroît de façon monotone, sans minimum). En inclinant le support ($\varphi \neq 0$), $E'_p$ présente un minimum net (figure 6 à droite) : l'équilibre redevient **stable**, à une position $\theta_0$ bien définie, et ce minimum reste d'autant plus plat (donc la position d'autant plus sensible à g) que le réglage est proche du réglage astate. L'inclinaison rétablit la stabilité tout en conservant l'amplification.

### Q22
#### Solution
$\Gamma' = -\partial E'_p/\partial\theta$, avec $\partial s/\partial\theta = yb\cos(\theta-\varphi)/s$ et $s_0 = 0$ :

$$\Gamma' = mga\cos\theta - kyb\cos(\theta-\varphi)$$

$$\boxed{\Gamma' = (mga - kyb\cos\varphi)\cos\theta - kyb\sin\varphi\sin\theta}$$

### Q23
#### Solution
Pour $\theta$ petit ($\cos\theta \approx 1$, $\sin\theta \approx \theta$) :

$$\Gamma' \approx (mga - kyb\cos\varphi) - kyb\sin\varphi\ \theta$$

et $J\ddot{\theta} = \Gamma'$ donne l'équation différentielle :

$$\boxed{J\,\ddot{\theta} + kyb\sin\varphi\ \theta = mga - kyb\cos\varphi}$$

(oscillateur harmonique forcé).

### Q24
#### Solution
Par identification avec $J\ddot{\theta} + J\omega_0^2\theta = \text{constante}$ :

$$\boxed{\omega_0 = \sqrt{\frac{kyb\sin\varphi}{J}}}$$

et la position moyenne (valeur de $\theta$ annulant le couple) :

$$\boxed{\theta_0 = \frac{mga - kyb\cos\varphi}{kyb\sin\varphi} = \frac{\dfrac{mga}{kyb}-\cos\varphi}{\sin\varphi}}$$

### Q25
#### Solution
Le réglage de $y$ annule $\theta_0$ pour $g = g_0$ : $mg_0a = kyb\cos\varphi$, d'où $kyb = mg_0a/\cos\varphi$. Alors :

$$\omega_0^2 = \frac{kyb\sin\varphi}{J} = \frac{mg_0a\tan\varphi}{J}$$

Avec $J = ma^2$, $a = b = 1{,}0$ cm et $T = 20$ s ($\omega_0 = 2\pi/T = 0{,}314\ \text{rad}\cdot\text{s}^{-1}$) :

$$\tan\varphi = \frac{a\,\omega_0^2}{g_0} = \frac{0{,}01\times 0{,}0987}{10} = 9{,}87\times10^{-5}$$

$$\boxed{\varphi \approx 9{,}9\times10^{-5}\ \text{rad} \approx 5{,}7\times10^{-3}\ ° \approx 20''}$$

### Q26
#### Solution
Pour $g = g_0 + \Delta g$, avec $kyb\cos\varphi = mg_0a$ :

$$\theta'_0 = \frac{ma(g_0+\Delta g) - kyb\cos\varphi}{kyb\sin\varphi} = \frac{ma\,\Delta g}{mg_0a\tan\varphi}$$

$$\boxed{\theta'_0 = \frac{\Delta g}{g_0\tan\varphi}}$$

### Q27
#### Solution
Avec $\Delta g = 10\ \mu\text{gal} = 10^{-7}\ \text{m}\cdot\text{s}^{-2}$ et $\tan\varphi \approx 9{,}87\times10^{-5}$ :

$$\theta'_0 = \frac{10^{-7}}{10\times 9{,}87\times10^{-5}} \approx 1{,}0\times10^{-4}\ \text{rad}$$

$$\boxed{\theta'_0 \approx 10^{-4}\ \text{rad} \approx 0{,}1\ \text{mrad} \approx 21''}$$

Commentaire : un dixième de milliradian se mesure aisément par levier optique (miroir sur le fléau : une tache à 1 m se déplace d'environ 0,2 mm). C'est ainsi que le gravimètre atteint 1 µgal : le montage quasi astate amplifie la variation de g en un angle d'autant plus grand que $\varphi$ est petit.

## IV — Applications de la gravimétrie

### Q28
#### Solution
Par le théorème de Gauss appliqué à la sphère de rayon $r > R$ centrée sur la boule, de masse $M = \frac{4}{3}\pi R^3\mu'$ avec $\mu' = \mu_m + \Delta\mu$ :

$$\vec{g} = -\frac{GM}{r^2}\vec{e}_r$$

$$\boxed{\vec{g} = -\frac{4\pi G(\mu_m+\Delta\mu)R^3}{3r^2}\,\vec{e}_r}$$

### Q29
#### Solution
Au point M de la surface, à la distance $r = \sqrt{x^2+h^2}$ du centre de la boule, le champ créé par la boule est dirigé vers le centre ; sa composante verticale (vers le bas) vaut $g_B\times h/r$ :

$$\boxed{g_{Bz} = \frac{4\pi G(\mu_m+\Delta\mu)R^3}{3}\,\frac{h}{(x^2+h^2)^{3/2}}}$$

### Q30
#### Solution
Par superposition, le sol réel se décompose en : un milieu uniforme de masse volumique $\mu_m$ (qui produit seul le champ vertical $g_0$ à la surface) + une sphère de masse volumique $\Delta\mu$ venant remplacer $\mu_m$ dans le volume de la boule. Donc $g_z = g_0 + g'_z$, où $g'_z$ est la composante verticale du champ créé par une sphère de masse volumique $\Delta\mu$. Ainsi :

$$\boxed{\Delta g = g_z - g_0 = g'_z \quad\text{(champ vertical d'une sphère de densité } \Delta\mu)}$$

### Q31
#### Solution
D'après Q28–Q30, en remplaçant $\mu'$ par $\Delta\mu$ :

$$\boxed{\Delta g = \frac{4\pi G\,\Delta\mu\,R^3}{3}\,\frac{h}{(x^2+h^2)^{3/2}}}$$

### Q32
#### Solution
$\Delta g(x)$ est une courbe « en cloche » centrée en $x = 0$, de maximum $\Delta g_{\max} = 4\pi G\Delta\mu R^3/(3h^2)$ et de largeur proportionnelle à $h$. Pour deux sphères identiques enterrées à $h_1$ et $h_2 > h_1$ : la cloche associée à $h_2$ est **plus basse** (maximum ∝ 1/h²) et **plus large** (largeur ∝ h). Tracé : deux cloches centrées en 0, celle de $h_2$ aplatie et étalée sous celle de $h_1$.

### Q33
#### Solution
À mi-hauteur, $\Delta g = \Delta g_{\max}/2$, soit :

$$\frac{h}{(x_{1/2}^2+h^2)^{3/2}} = \frac{1}{2h^2}$$

d'où $x_{1/2}^2 + h^2 = 2^{2/3}h^2$ :

$$x_{1/2} = h\sqrt{2^{2/3}-1} \approx 0{,}766\,h$$

$$\boxed{h \approx 1{,}31\,x_{1/2} \qquad \Delta g_{\max} = \frac{4\pi G\,\Delta\mu\,R^3}{3h^2}}$$

La profondeur se déduit donc directement de la largeur à mi-hauteur de la courbe d'anomalie.

### Q34
#### Solution
Méthode, à partir de la figure 8 ($\Delta\mu = 1000\ \text{kg}\cdot\text{m}^{-3}$) : on lit le maximum $\Delta g_{\max} \approx 0{,}25$ mgal $= 2{,}5\times10^{-6}\ \text{m}\cdot\text{s}^{-2}$ (en $x = 0$) et la demi-largeur à mi-hauteur $x_{1/2} \approx 150$ m (lecture graphique). Alors :

$$h \approx \frac{x_{1/2}}{0{,}766} \approx 2{,}0\times10^{2}\ \text{m}$$

$$R^3 = \frac{3h^2\,\Delta g_{\max}}{4\pi G\,\Delta\mu} = \frac{3\times(2{,}0\times10^{2})^2\times 2{,}5\times10^{-6}}{4\pi\times 6{,}67\times10^{-11}\times 10^{3}} \approx 3{,}6\times10^{5}\ \text{m}^3$$

$$\boxed{h \approx 200\ \text{m} \qquad R \approx 70\ \text{m}}$$

(valeurs arrondies, lectures graphiques sur la figure 8).

### Q35
#### Solution
L'anomalie ne dépend que du contraste $\Delta\mu = \rho_{\text{contenu}} - \rho_{\text{roche}}$. Pour la rendre indétectable, il faut $\Delta\mu = 0$, donc $\Delta g = 0$ en tout point : la masse volumique **moyenne** du contenu de la grotte doit être égale à celle de la roche encaissante. En pratique : remplir la grotte (ou noyer l'or dans un matériau) de sorte que la densité moyenne de la sphère soit $\mu_m$ ; ou compenser l'anomalie positive de l'or par une anomalie négative égale (cavité vide de « masse manquante » équivalente, placée à proximité).

### Q36
#### Solution
D'après Q35, la masse d'or maximale cachable sans anomalie est celle qui, avec le reste de la grotte (vide, $\rho \approx 0$), donne une densité moyenne égale à celle du calcaire encaissant $\mu = 2000\ \text{kg}\cdot\text{m}^{-3}$ (figure 9) :

$$M_{\text{or}} = \rho_{\text{or}}V_{\text{or}} = \mu\,V_{\text{grotte}} = \mu\,\frac{4}{3}\pi R^3$$

$$\boxed{M_{\text{or}} = 2000\times\frac{4}{3}\pi\times 1^3 \approx 8{,}4\times10^{3}\ \text{kg} \approx 8{,}4\ \text{t}}$$

L'or occupe alors $V_{\text{or}} = \mu V/\rho_{\text{or}} \approx 0{,}43\ \text{m}^3$, soit environ 43 % du volume de la grotte. (Avec du grès à 2400 kg·m⁻³ : ≈ 10 t.)

### Q37
#### Solution
Par superposition, deux grottes identiques (même $R$, même $\Delta\mu$) situées en $x_1$ et $x_2$ à la profondeur $h$ donnent :

$$\Delta g(x) = \frac{4\pi G\Delta\mu R^3}{3}\left(\frac{h}{((x-x_1)^2+h^2)^{3/2}} + \frac{h}{((x-x_2)^2+h^2)^{3/2}}\right)$$

Allure : si les deux grottes sont éloignées ($d = |x_2-x_1| \gg h$), deux cloches distinctes ; si elles sont proches ($d \lesssim h$), une seule cloche élargie, à sommet aplati — comme le rappelle la figure 10, un corps étendu par rapport à sa profondeur donne une anomalie large, « en plateau ». L'interface plane calcaire/grès, infinie, ne produit aucune anomalie en surface. (La géométrie exacte de la figure 9 n'étant pas lisible en texte, l'allure est donnée par superposition, pour les deux régimes de séparation.)

## V.A — Sol homogène

### Q38
#### Solution
La résistance d'un parallélépipède homogène de longueur $L$, de section $A$ et de résistivité $\rho = 1/\sigma$, parcouru suivant sa longueur, vaut :

$$\boxed{R = \rho\,\frac{L}{A} = \frac{L}{\sigma A}}$$

### Q39
#### Solution
En courant continu, les électrodes se polarisent (double couche électrochimique, dégagements gazeux, dérive de la résistance de contact) : une f.é.m. parasite s'ajoute à la mesure. Un courant **alternatif de très basse fréquence** évite cette polarisation tout en restant quasi stationnaire (régime purement résistif, sans effet de peau ni induction dans le sol) : on mesure alors la véritable résistance ohmique du terrain.

### Q40
#### Solution
Par symétrie de révolution autour de A, les lignes de courant sont des **demi-droites radiales issues de A** (diffusion hémisphérique dans le sol). Le flux de $\vec{j}$ à travers la demi-sphère de rayon $r$ vaut $I$, soit $2\pi r^2 j(r) = I$ :

$$\boxed{\vec{j}(r) = \frac{I}{2\pi r^2}\,\vec{e}_r}$$

### Q41
#### Solution
Loi d'Ohm locale : $\vec{E} = \rho\vec{j}$ :

$$\vec{E}(r) = \frac{\rho I}{2\pi r^2}\,\vec{e}_r$$

Le potentiel, nul à l'infini, vérifie $\vec{E} = -\overrightarrow{\text{grad}}\,V$, soit $E_r = -dV/dr$ :

$$\boxed{V_A(r) = \frac{\rho I}{2\pi r}}$$

### Q42
#### Solution
Par superposition (A injecte $+I$, B prélève $-I$) :

$$\boxed{V(P) = \frac{\rho I}{2\pi}\left(\frac{1}{r_A}-\frac{1}{r_B}\right)}$$

Les équipotentielles sont les surfaces d'équation :

$$\boxed{\frac{1}{r_A}-\frac{1}{r_B} = \text{constante}}$$

(surfaces de révolution autour de la droite (AB)).

### Q43
#### Solution
En appliquant Q42 en M et en N :

$$\Delta V = V_M - V_N = \frac{\rho I}{2\pi}\left(\frac{1}{MA}-\frac{1}{MB}-\frac{1}{NA}+\frac{1}{NB}\right)$$

$$\boxed{\rho = \frac{2\pi\,\Delta V}{I\,f} \quad\text{avec}\quad f = \frac{1}{MA}-\frac{1}{MB}-\frac{1}{NA}+\frac{1}{NB}}$$

### Q44
#### Solution
Configuration de Wenner : $MA = \ell$, $NB = \ell$, $MB = AN = 2\ell$ :

$$f = \frac{1}{\ell}-\frac{1}{2\ell}-\frac{1}{2\ell}+\frac{1}{\ell}$$

$$\boxed{f = \frac{1}{\ell} \qquad\text{donc}\qquad \rho = 2\pi\ell\,\frac{\Delta V}{I}}$$

### Q45
#### Solution
Les électrodes étant en $\pm 5{,}0$ m, on a $AB = 10$ m et $\ell = AB/3 = 10/3$ m :

$$\boxed{f = \frac{1}{\ell} = 0{,}30\ \text{m}^{-1}}$$

La tension prédite entre M et N (situés en $\pm\ell/2 = \pm 5/3$ m) vaut :

$$\Delta V = \frac{\rho I f}{2\pi} = \frac{100\times 0{,}50\times 0{,}30}{2\pi}$$

$$\boxed{\Delta V \approx 2{,}4\ \text{V}}$$

Sur la simulation de la figure 16, à la surface en $x = -5/3$ m et $x = +5/3$ m, les cotes 1 V et 2 V encadrent des potentiels d'environ $+1{,}2$ V en M et $-1{,}2$ V en N : $\Delta V \approx 2{,}4$ V, en accord avec la prédiction (on retrouve $\rho = 2\pi\Delta V/(If) = 100\ \Omega\cdot\text{m}$).

### Q46
#### Solution
Les lignes de courant sont les trajectoires **orthogonales des équipotentielles** de la figure 16 : elles quittent A radialement (perpendiculairement à la surface au voisinage de A), plongent dans le sol en s'incurvant, et convergent radialement vers B. Le motif est symétrique par rapport au plan médiateur de AB ($x = 0$) ; les lignes sont d'autant plus resserrées (donc $j$ grand) près des électrodes, où les équipotentielles sont denses. La profondeur de pénétration est de l'ordre de l'écartement des électrodes (quelques mètres), la ligne la plus profonde passant sous le milieu de AB.

## V.B — Modèle à deux terrains

### Q47
#### Solution
Quand $AB$ est faible, les lignes de courant restent confinées dans la couche supérieure :

$$\boxed{\rho_a \xrightarrow[AB\to 0]{} \rho_1}$$

Quand $AB$ est très grande, le courant pénètre profondément dans la couche inférieure :

$$\boxed{\rho_a \xrightarrow[AB\to\infty]{} \rho_2}$$

### Q48
#### Solution
Lecture de la figure 18 : palier bas $\rho_a \approx 50\ \Omega\cdot\text{m}$, palier haut $\rho_a \approx 400\ \Omega\cdot\text{m}$ :

$$\boxed{\rho_1 \approx 50\ \Omega\cdot\text{m} \qquad \rho_2 \approx 400\ \Omega\cdot\text{m} \qquad \frac{\rho_2}{\rho_1} \approx 8}$$

On superpose la courbe mesurée ($\rho_a/\rho_1$ en fonction de $AB/2$) à la courbe 8 de l'abaque CH1 (figure 19), tracée en fonction de $AB/(2h_1)$ : la montée la plus raide de la courbe mesurée se situe vers $AB/2 \approx 10$ m, ce qui correspond à $AB/(2h_1) \approx 2$ sur l'abaque, d'où :

$$\boxed{h_1 \approx 5\ \text{m}}$$

(ordre de grandeur ; lecture graphique sur les figures 18–19).

## Bilan

- **Partie I** : théorème de Gauss gravitationnel $\oiint \vec{G}\cdot d\vec{S} = -4\pi G M_{\text{int}}$ ; champ d'une boule homogène $-GM/r^2\,\vec{e}_r$ ; développement $(1+z/R_T)^{-2} \approx 1-2z/R_T$ (variation de 1 % à ≈ 32 km) ; gradient vertical $\approx -2g_0/R_T \approx 3{,}1\ \mu\text{gal}\cdot\text{cm}^{-1}$ (correction free-air) ; dans le référentiel terrestre, $\vec{g} = -g_0\vec{e}_r + \omega^2 R_T\cos\varphi\ \vec{u}_{(\Delta)}$, le terme d'inertie vaut ≈ 0,35 % de g à l'équateur.
- **Partie II** : pendule $T = 2\pi\sqrt{l/g}$, $g = 4\pi^2 l/T^2$ (Cayenne : $g \approx 9{,}78\ \text{m}\cdot\text{s}^{-2}$ ; il faudrait $\Delta T \approx 1$ ns pour 1 µgal) ; ressort usuel : $\Delta l = l\,\Delta g/g \approx 1$ nm pour 10 µgal (indétectable) ; le ressort de longueur au repos nulle permet le montage astate.
- **Partie III** : $E_p = -mga\sin\theta + \frac12 k(s-s_0)^2$, $s = \sqrt{y^2+b^2+2yb\sin\theta}$ ; $\Gamma = -\partial E_p/\partial\theta$ ; $s_0 = 0$ → réglage astate $y = mga/(kb)$ et $g = kby/(ma)$ ; avec inclinaison $\varphi$ : $E'_p = -mga\sin\theta + \frac12 k(y^2+b^2+2yb\sin(\theta-\varphi))$, $\Gamma' = (mga-kyb\cos\varphi)\cos\theta - kyb\sin\varphi\sin\theta$, équation $J\ddot{\theta} + kyb\sin\varphi\,\theta = mga - kyb\cos\varphi$ ; $\omega_0 = \sqrt{kyb\sin\varphi/J}$, $\theta_0 = (mga-kyb\cos\varphi)/(kyb\sin\varphi)$ ; réglage $\theta_0 = 0$ à $g_0$ → $\tan\varphi = a\omega_0^2/g_0 \approx 9{,}9\times10^{-5}$ rad (T = 20 s) ; sensibilité $\theta'_0 = \Delta g/(g_0\tan\varphi) \approx 10^{-4}$ rad pour 10 µgal.
- **Partie IV** : sphère enterrée, $\Delta g = 4\pi G\Delta\mu R^3 h/(3(x^2+h^2)^{3/2})$ ; largeur à mi-hauteur $x_{1/2} \approx 0{,}766\,h$ ; $\Delta g_{\max} = 4\pi G\Delta\mu R^3/(3h^2)$ ; figure 8 → $h \approx 200$ m, $R \approx 70$ m ; indétectable si $\Delta\mu = 0$ → masse d'or maximale $M = \mu\,\frac43\pi R^3 \approx 8{,}4$ t dans une grotte de 1 m de rayon.
- **Partie V** : $R = \rho L/A$ ; électrode ponctuelle : $\vec{j} = I/(2\pi r^2)\,\vec{e}_r$, $V = \rho I/(2\pi r)$ ; dipôle : $V = \rho I/(2\pi)(1/r_A - 1/r_B)$ ; $\rho = 2\pi\Delta V/(If)$ avec $f = 1/MA - 1/MB - 1/NA + 1/NB$ ; Wenner : $f = 1/\ell$, $\rho = 2\pi\ell\,\Delta V/I$ (exemple simulé : $\Delta V \approx 2{,}4$ V) ; deux terrains : $\rho_a \to \rho_1$ (petit AB), $\rho_a \to \rho_2$ (grand AB) ; figures 18–19 → $\rho_1 \approx 50\ \Omega\cdot\text{m}$, $\rho_2 \approx 400\ \Omega\cdot\text{m}$, $h_1 \approx 5$ m.
- **Limites** : les questions appuyées sur des figures non lisibles en texte (figures 1, 6, 8, 9, 10, 16, 18, 19 et schémas) ont été traitées par la méthode, les valeurs déduites du texte ou les lectures graphiques étant signalées (voir la revue).
