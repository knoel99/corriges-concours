# ENS PSI — Physique U 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de six heures, avec calculatrice autorisée, étudie les ondes gravitationnelles et leur détection. La partie I (Q1 à Q21) relie le mouvement d'un système binaire de trous noirs au signal qu'il émet et à la variation du temps de parcours de la lumière. La partie II (Q22 à Q40) étudie le détecteur Explorer, de la barre résonante à la détection synchrone. La partie III (Q41 à Q72) modélise l'interféromètre de Michelson, l'amplification par cavités Fabry-Pérot et plusieurs sources de bruit. La partie IV (Q73 à Q75) revient sur la première détection directe par LIGO.

## I. Étude d’une source d’ondes gravitationnelles

**Étude d’un système binaire de deux trous noirs en rotation**

### Q1

#### Solution

Soit $r=\lVert\overrightarrow{M_1M_2}\rVert$. La force de gravitation exercée par $M_1$ sur $M_2$ est dirigée de $M_2$ vers $M_1$.

$$\boxed{\vec F_{1\to2}=-\frac{G_Nm_1m_2}{r^2}\vec u_r}$$

### Q2

#### Solution

En dérivant la relation barycentrique pour des masses constantes, on obtient

$$\boxed{\vec v_G=\frac{m_1\vec v_1+m_2\vec v_2}{m_1+m_2}}$$

Le numérateur est la quantité de mouvement totale du système isolé. La vitesse de $G$ est donc constante.

### Q3

#### Solution

Dans le référentiel barycentrique, le moment cinétique vaut

$$\vec L_G=\sum_{i=1}^2 m_i\overrightarrow{GM_i}\times(\vec v_i-\vec v_G)$$

Le moment résultant des deux forces vaut

$$\frac{\mathrm d\vec L_G}{\mathrm dt}=\overrightarrow{M_1M_2}\times\vec F_{1\to2}$$

Le produit vectoriel est nul car ces vecteurs sont colinéaires. **Le moment cinétique est conservé.** Les deux vecteurs position barycentriques sont proportionnels à $\vec r$ et leurs vitesses relatives sont proportionnelles à $\dot{\vec r}$. Ainsi $\vec L_G$ est perpendiculaire à $\vec r$ à tout instant. **Le mouvement est plan dans $R^*$** si $\vec L_G$ est non nul. Si $\vec L_G$ est nul, le mouvement relatif est rectiligne.

### Q4

#### Solution

Le principe fondamental de la dynamique et la loi des actions réciproques donnent

$$\frac{\mathrm d^2\overrightarrow{OM_1}}{\mathrm dt^2}=-\frac{\vec F_{1\to2}}{m_1}$$

$$\frac{\mathrm d^2\overrightarrow{OM_2}}{\mathrm dt^2}=\frac{\vec F_{1\to2}}{m_2}$$

En soustrayant les deux accélérations dans l'ordre $M_2$ moins $M_1$,

$$\ddot{\vec r}=\left(\frac{1}{m_1}+\frac{1}{m_2}\right)\vec F_{1\to2}$$

On obtient, avec la masse réduite,

$$\boxed{\mu\ddot{\vec r}=\vec F_{1\to2}}$$

### Q5

#### Solution

**Le moment cinétique par rapport au centre et l'énergie mécanique sont conservés.** Pour un moment cinétique non nul, la trajectoire est plane et le rayon vecteur balaie des aires égales en des temps égaux. Dans le cas particulier d'une force attractive en $1/r^2$, avec énergie potentielle nulle à l'infini, l'orbite est une ellipse (éventuellement un cercle) si l'énergie mécanique est négative, une parabole si elle est nulle et une hyperbole si elle est positive.

### Q6

#### Solution

On prend $G$ pour centre du cercle de rayon $a$ et $GM_0$ pour demi-axe de référence. Dans le schéma, $\theta$ est l'angle orienté de $GM_0$ vers $GM$. En $M$, $\vec u_r$ pointe de $G$ vers $M$ et $\vec u_\theta$ est tangent dans le sens des angles croissants. En $M_0$, la vitesse initiale est tangente de même, dans le sens choisi. Le vecteur $\vec u_z$ sort du plan du schéma.

```text
                        ↖ uθ      ↗ ur
                             ● M
                           /
                         / a
                       / θ
                   G ●──────────────● M₀ → x
                                    ↑ v*₀
```

On dérive les vecteurs en tenant compte de la rotation de la base polaire.

$$\boxed{\vec r=a\vec u_r}$$

$$\boxed{\vec v^{\,*}=a\dot\theta\vec u_\theta}$$

$$\boxed{\vec a^{\,*}=-a\dot\theta^2\vec u_r+a\ddot\theta\vec u_\theta}$$

### Q7

#### Solution

La force étant radiale, la projection tangentielle de l'équation (2) donne $\ddot\theta=0$. La projection radiale, avec $r=a$, donne

$$\mu a\dot\theta^2=\frac{G_Nm_1m_2}{a^2}$$

En posant $M_{\rm tot}=m_1+m_2$,

$$\boxed{\lVert\vec v^{\,*}\rVert=\sqrt{\frac{G_NM_{\rm tot}}{a}}}$$

Le rapport du périmètre de l'orbite à cette vitesse constante donne

$$\boxed{T=2\pi\sqrt{\frac{a^3}{G_NM_{\rm tot}}}}$$

C'est la **troisième loi de Kepler**, avec $a$ la séparation des deux corps.

### Q8

#### Solution

La relation barycentrique, combinée avec $\overrightarrow{M_1M_2}=\vec r$, donne

$$\overrightarrow{GM_1}=-\frac{\mu}{m_1}\vec r$$

$$\overrightarrow{GM_2}=\frac{\mu}{m_2}\vec r$$

**Les deux astres décrivent des cercles centrés en $G$**, de rayons

$$\boxed{a_1=\frac{a\mu}{m_1}}$$

$$\boxed{a_2=\frac{a\mu}{m_2}}$$

Le schéma instantané est le suivant. Les trois cercles sont parcourus dans le même sens à la même vitesse angulaire. $M$ et $M_2$ restent sur la même demi-droite, tandis que $M_1$ se trouve sur la demi-droite opposée.

```text
              M₁ ●────────● G ──────● M₂ ──────● M → ur
                 <── a₁ ──> <─ a₂ ─>
                            <──────── a ────────>
```

**Émission des ondes gravitationnelles**

### Q9

#### Solution

Chaque $I_{ij}$ est homogène à une masse fois une longueur au carré. C'est la dimension d'un **moment d'inertie**. Les éléments sont des moments quadratiques de la distribution de masse.

$$m_1a_1^2+m_2a_2^2=\mu a^2$$

La substitution des coordonnées de l'équation (3) donne

$$\boxed{I_{11}(t)=\mu a^2\cos^2(\Omega t)}$$

$$\boxed{I_{22}(t)=\mu a^2\sin^2(\Omega t)}$$

$$\boxed{I_{12}(t)=\tfrac12\mu a^2\sin(2\Omega t)}$$

$$\boxed{I_{21}(t)=I_{12}(t)}$$

### Q10

#### Solution

Les éléments diagonaux de $I$ s'écrivent comme la somme d'une constante et d'un terme en $\cos(2\Omega t)$. Pour chaque terme oscillant, la dérivée seconde multiplie par $-4\Omega^2$. On pose

$$A=\frac{4G_N\mu a^2\Omega^2}{Rc^4}$$

L'évaluation au temps retardé donne

$$\boxed{h_{11}(t)=-A\cos\bigl(2\Omega(t-R/c)\bigr)}$$

$$\boxed{h_{22}(t)=-h_{11}(t)}$$

$$\boxed{h_{12}(t)=-A\sin\bigl(2\Omega(t-R/c)\bigr)}$$

$$\boxed{h_{21}(t)=h_{12}(t)}$$

Les deux polarisations sont sinusoïdales, de même amplitude et en quadrature. **La fréquence de l'onde est le double de la fréquence orbitale.**

$$\boxed{f_{\rm OG}=\frac{\Omega}{\pi}}$$

### Q11

#### Solution

On obtient $M_{\rm tot}=1{,}2\times10^{32}\,\mathrm{kg}$ et $\mu=3{,}0\times10^{31}\,\mathrm{kg}$. La distance orbitale vaut

$$a=\frac{8G_NM_{\rm tot}}{c^2}$$

$$a\simeq7{,}1\times10^5\,\mathrm m$$

Par la loi de Kepler,

$$f_{\rm OG}=\frac1\pi\sqrt{\frac{G_NM_{\rm tot}}{a^3}}$$

$$\boxed{f_{\rm OG}\simeq47\,\mathrm{Hz}}$$

Le rapport de vitesses s'obtient directement à partir de la séparation exprimée en rayons de Schwarzschild.

$$\frac{\lVert\vec v^{\,*}\rVert}{c}=\frac{1}{\sqrt 8}$$

$$\boxed{\frac{\lVert\vec v^{\,*}\rVert}{c}\simeq0{,}35}$$

Pour $R=400\,\mathrm{Mpc}$, soit $1{,}24\times10^{25}\,\mathrm m$, l'amplitude vaut

$$A=\frac{G_N\mu}{2Rc^2}$$

$$\boxed{A\simeq9\times10^{-22}}$$

**Forme de l’onde gravitationnelle et évolution du système binaire**

### Q12

#### Solution

Les vitesses barycentriques ont pour normes $a_1\Omega$ et $a_2\Omega$. D'après l'identité de Q9, la somme des énergies cinétiques est $\mu a^2\Omega^2/2$. L'énergie potentielle mutuelle vaut $-G_Nm_1m_2/a$.

$$E^*=\frac12\mu a^2\Omega^2-\frac{G_N\mu M_{\rm tot}}a$$

La substitution de $\Omega^2=G_NM_{\rm tot}/a^3$ donne

$$\boxed{E^*=-\frac{G_N\mu M_{\rm tot}}{2a}}$$

### Q13

#### Solution

Dans l'approximation d'une évolution lente par orbites quasi circulaires, on différencie $E^*$ et la loi de Kepler.

$$\frac{\dot E^*}{E^*}=-\frac{\dot a}{a}$$

$$\frac{\dot\Omega}{\Omega}=-\frac32\frac{\dot a}{a}$$

Il vient

$$\boxed{\frac{\dot E^*}{E^*}=\frac23\frac{\dot\Omega}{\Omega}}$$

Puisque $\dot E^*<0$ et $E^*<0$, le rapport est positif. **Les rayons orbitaux décroissent et la rotation accélère.**

### Q14

#### Solution

La trace de $I$ vaut $\mu a^2$. On pose $B=\mu a^2/2$.

$$\boxed{Q=B\begin{pmatrix}\cos(2\Omega t)&\sin(2\Omega t)\\\sin(2\Omega t)&-\cos(2\Omega t)\end{pmatrix}}$$

Les dérivées d'ordre trois des deux termes diagonaux sont opposées et proportionnelles à $\sin(2\Omega t)$. Celles des deux termes non diagonaux sont égales et proportionnelles à $\cos(2\Omega t)$. La somme des quatre carrés est constante.

$$\sum_{i,j=1}^{2}\left(\frac{\mathrm d^3Q_{ij}}{\mathrm dt^3}\right)^2=2B^2(2\Omega)^6$$

L'équation (8) donne ainsi

$$P=\frac{32G_N\mu^2a^4\Omega^6}{5c^5}$$

La loi de Kepler permet finalement d'écrire

$$\boxed{P=\frac{32G_N^4\mu^2M_{\rm tot}^3}{5c^5a^5}}$$

### Q15

#### Solution

La puissance $P$ quitte le système. Le bilan énergétique s'écrit

$$\frac{G_N\mu M_{\rm tot}}{2a^2}\dot a=-P$$

Posons la constante positive

$$K=\frac{64G_N^3\mu M_{\rm tot}^2}{5c^5}$$

On obtient

$$\boxed{\dot a=-\frac{K}{a^3}}$$

L'intégration de $a^3\dot a=-K$ avec $a(0)=a_0$ donne

$$\boxed{a(t)=\left(a_0^4-4Kt\right)^{1/4}}$$

Le modèle fait tendre la séparation vers zéro en un temps fini $t_c=a_0^4/(4K)$, avec une décroissance de plus en plus rapide. L'amplitude de Q10 est proportionnelle à $a^2\Omega^2$ et donc à $1/a$. **L'amplitude de l'onde croît à mesure que les deux astres se rapprochent.**

### Q16

#### Solution

La dérivée logarithmique de la loi de Kepler et Q15 donnent

$$\frac{\mathrm df_{\rm OG}}{\mathrm dt}=\frac{3K}{2a^4}f_{\rm OG}$$

On élimine $a$ grâce à $a^3=G_NM_{\rm tot}/(\pi f_{\rm OG})^2$.

$$\boxed{\frac{\mathrm df_{\rm OG}}{\mathrm dt}=\frac{96}{5}\frac{\pi^{8/3}G_N^{5/3}\mu M_{\rm tot}^{2/3}}{c^5}f_{\rm OG}^{11/3}}$$

**Le signal a la forme d'un chirp**, dont les oscillations s'amplifient et se resserrent vers $t_c$. Pour tracer une composante, dessiner les enveloppes $\pm A(0)(1-t/t_c)^{-1/4}$ et placer une oscillation de période locale $1/f_{\rm OG}(t)$ entre elles. La fréquence suit

$$f_{\rm OG}(t)=f_{\rm OG}(0)(1-t/t_c)^{-3/8}$$

Une courbe de tracé est $-A(0)(1-t/t_c)^{-1/4}\cos\Phi(t)$. La phase $\Phi$ s’obtient en intégrant la pulsation instantanée.

$$\Phi(t)=\Phi(0)+\frac{16\pi}{5}f_{\rm OG}(0)t_c\left[1-(1-t/t_c)^{5/8}\right]$$

Avec la séparation initiale de Q11, le modèle donne $t_c\simeq 0{,}095\,\mathrm s$. Exemple de tracé normalisé par $A(0)$, avec l'origine de phase choisie au passage par zéro. Le dernier point affiché précède la singularité du modèle.

```text
h₊/A(0)
│
│
│                                                                      ●
│                                             ●         ●●       ●
│   ●●●            ●●●●          ●●●         ● ●       ●  ●     ● ●     ●
│ ●●   ●●         ●    ●        ●   ●       ●   ●                     ●
┼●───────●──────●●──────●──────●─────●─────●─────●────●────●───●───────────→ t/t_c
│         ●    ●         ●    ●       ●   ●                        ●
│          ●●●●           ●●●●         ●●●        ●  ●      ● ●
│                                                  ●●        ●      ●●
│
│
│                                                                        ●
```

Près de la coalescence, la vitesse relative devient relativiste et la séparation comparable aux rayons de Schwarzschild. Le mouvement newtonien et la description par orbites quasi circulaires évoluant peu pendant une période cessent alors d'être valables. La divergence des enveloppes et de la fréquence appartient à l'extrapolation du modèle.

**Effet des ondes gravitationnelles sur la matière**

### Q17

#### Solution

On note $h_+$ et $h_\times$ les polarisations évaluées à l'arrivée de l'onde. Le retard $R/c$ est déjà inclus si l'on reprend les expressions de Q10. En prenant la particule initialement immobile à sa position de référence avant l'arrivée de l'onde, les deux constantes d'intégration de l'équation (15) sont fixées et $\vec\xi=\tfrac12 h\vec r_0$.

$$\boxed{\delta x=\tfrac12 h_+x_0+\tfrac12 h_\times y_0}$$

$$\boxed{\delta y=-\tfrac12 h_+y_0+\tfrac12 h_\times x_0}$$

$$\boxed{\delta z=0}$$

Le changement relatif de distance est de l'ordre de $h/2$. Sur une distance de $1\,\mathrm m$, l'amplitude de Q11 donne un déplacement de l'ordre de $5\times10^{-22}\,\mathrm m$, imperceptible à l'échelle quotidienne.

### Q18

#### Solution

Pour une polarisation $h_+$ pure, les coordonnées transversales valent

$$x=\left(1+\tfrac12 h_+\right)x_0$$

$$y=\left(1-\tfrac12 h_+\right)y_0$$

On trace les profils en vue dans le plan $xy$, à partir du cercle de rayon $b$.

| Valeur de $h_+$ | Profil | Demi-axes |
|---|---|---|
| Nulle | Cercle | $b$ dans les deux directions |
| Positive | Ellipse allongée selon $x$ | $b(1+h_+/2)$ selon $x$ et $b(1-h_+/2)$ selon $y$ |
| Négative | Ellipse allongée selon $y$ | Les mêmes expressions, avec $h_+<0$ |

Pour une onde sinusoïdale qui part de zéro et devient d'abord positive, la succession est cercle, ellipse horizontale, cercle, ellipse verticale, cercle. Ces cinq profils correspondent aux phases $0$, $\pi/2$, $\pi$, $3\pi/2$ et $2\pi$, dans le même ordre que sur la figure 3. **Allongement et contraction sont simultanés et orthogonaux.** La polarisation $h_\times$ de la figure 3 donne la même succession dans une base tournée de $45^\circ$.

### Q19

#### Solution

L'onde doit peu évoluer pendant l'aller-retour de durée $2L_0/c$ dans le vide. Avec le critère temporel demandé,

$$\boxed{L_0\ll\frac{c}{2f_{\rm OG}}}$$

$$\frac{c}{2f_{\rm OG}}\simeq3\times10^6\,\mathrm m$$

Pour imposer explicitement une variation de phase très inférieure au radian sur cet aller-retour, l'échelle est $c/(4\pi f_{\rm OG})$, soit environ $5\times10^5\,\mathrm m$. Des bras terrestres kilométriques satisfont ce critère, mais les variations de temps sont trop petites pour un chronométrage direct. Avec des bras de $3\,\mathrm{km}$ et $|h_+|\sim10^{-21}$, la modulation du temps d'aller-retour est de l'ordre de $10^{-26}\,\mathrm s$ par bras. Dans l'espace, des bras plus longs augmentent le signal à basse fréquence. Si le trajet lumineux dure une fraction appréciable de la période de l'onde, sa variation au cours du trajet doit être intégrée.

### Q20

#### Solution

À premier ordre, l'onde change la longueur du segment $\mathrm dx$ en $(1+h_+(t)/2)\,\mathrm dx$. La lumière se propage dans le milieu à la vitesse $c/n$.

$$\boxed{\mathrm d\tau_x=\frac{n}{c}\left(1+\frac12h_+(t)\right)\mathrm dx}$$

Sous l'hypothèse de Q19, $h_+(t)$ est pris constant pendant l'aller-retour. On intègre sur la longueur initiale et on compte les deux trajets.

$$\boxed{\tau_x=\frac{2nL_{01}}c\left(1+\frac12h_+(t)\right)}$$

### Q21

#### Solution

Selon $y$, le signe de la variation de longueur est inversé.

$$\boxed{\mathrm d\tau_y=\frac nc\left(1-\frac12h_+(t)\right)\mathrm dy}$$

$$\boxed{\tau_y=\frac{2nL_{02}}c\left(1-\frac12h_+(t)\right)}$$

Par soustraction,

$$\boxed{\tau_x-\tau_y=\frac{n h_+(t)(L_{02}+L_{01})}{c}+\frac{2n(L_{01}-L_{02})}{c}}$$

Un **interféromètre à deux bras orthogonaux** mesure ce retard sous la forme d'un déphasage. On sépare un faisceau laser à l'entrée des bras et on superpose les deux faisceaux après leur réflexion sur les miroirs d'extrémité. Une photodiode mesure la variation d'intensité liée au déphasage.

## II. Détection des ondes gravitationnelles : les barres résonantes

**Principe d’une barre résonante**

### Q22

#### Solution

Le mode fondamental correspond à $p=0$.

$$\boxed{\omega_0=\frac{\pi v_s}{L}}$$

$$\omega_0\simeq 5{,}65\times10^3\ \mathrm{rad\,s^{-1}}$$

### Q23

#### Solution

Avec la convention $e^{j\omega t}$, une dérivation correspond à la multiplication par $j\omega$. La force motrice, proportionnelle à la dérivée seconde de $h_+$, fournit le numérateur en $-\omega^2$. Posons $K=2L/\pi^2$. L’équation (18) donne

$$\boxed{G(\omega)=-\frac{K\omega^2}{\omega_0^2-\omega^2+j\omega_0\omega/Q}}$$

Le module tend vers zéro à basse fréquence et vers $K$ à haute fréquence. **C’est un passe-haut du second ordre, avec un pic de résonance marqué pour la valeur de $Q$ de la barre.**

### Q24

#### Solution

$$\boxed{|G(\omega)|^2=\frac{K^2\omega^4}{(\omega_0^2-\omega^2)^2+\omega_0^2\omega^2/Q^2}}$$

L’inverse du gain au carré, à un facteur près, s’écrit comme un trinôme en $y=(\omega_0/\omega)^2$.

$$\frac{K^2}{|G(\omega)|^2}=(1-y)^2+\frac{y}{Q^2}$$

Pour $Q>1/\sqrt{2}$, son minimum correspond à la pulsation

$$\omega_{\max}=\frac{\omega_0}{\sqrt{1-1/(2Q^2)}}$$

Le gain maximal en amplitude est donc

$$\boxed{G_{\max}=\frac{KQ}{\sqrt{1-1/(4Q^2)}}}$$

Pour Explorer, $G_{\max}\simeq KQ$ et $\omega_{\max}\simeq\omega_0$.

### Q25

#### Solution

Pour $\omega\ll\omega_0$, l’équivalent est $G(\omega)\sim-K(\omega/\omega_0)^2$. La pente est de **$+40\ \mathrm{dB}$ par décade** et la phase tend vers $180^\circ$ pour les pulsations positives. Pour $\omega\gg\omega_0$, $G$ tend vers le réel positif $K$, de phase nulle et de gain voisin de $-4{,}3\ \mathrm{dB}$ en prenant $1\ \mathrm m$ comme référence.

À la pulsation propre,

$$G(\omega_0)=jKQ$$

Le gain atteint pratiquement son maximum, à environ $153\ \mathrm{dB}$ avec la même référence, et la phase vaut $90^\circ$. Au voisinage de la résonance, la partie réelle du dénominateur est voisine de $-2\omega_0(\omega-\omega_0)$. Les points à demi-puissance sont atteints quand sa valeur absolue est voisine de $\omega_0^2/Q$. La largeur totale correspondante est

$$\Delta\omega\simeq\frac{\omega_0}{Q}$$

Avec Explorer, $\Delta\omega$ vaut environ $8\times10^{-5}\ \mathrm{rad\,s^{-1}}$. La phase passe de $180^\circ$ à $0^\circ$ dans une région très resserrée autour de la résonance. Le tracé de la figure 5 montre le changement de pente et de phase. **Le maximum calculé dépasse l’échelle verticale représentée.**

### Q26

#### Solution

Après l’excitation, le mouvement libre est sous-amorti. Sa pseudo-pulsation est $\omega_0\sqrt{1-1/(4Q^2)}$, pratiquement égale à $\omega_0$. L’enveloppe de la réponse décroît sur le temps caractéristique $2Q/\omega_0$, très grand devant une période. Le premier maximum est donc proche de l’amplitude initiale de l’enveloppe fournie par (20).

$$|\xi|_{\max}\simeq K\omega_0\tau\,|\operatorname{Re} h_+(\omega_0)|$$

Avec $\tau\simeq1/f_{\mathrm{OG}}$ et $f_{\mathrm{OG}}\simeq50\ \mathrm{Hz}$, si la composante utilisée dans (20) est de l’ordre de $10^{-21}$, on obtient **un déplacement de l’ordre de $7\times10^{-20}\ \mathrm m$**. Cette estimation suppose une approximation impulsionnelle. Les $20\ \mathrm{ms}$ ainsi obtenues dépassent la période propre de $1{,}1\ \mathrm{ms}$. L’excitation de la barre dépend de la composante du signal près de $900\ \mathrm{Hz}$, que l’ordre de grandeur temporel de Q11 ne fixe pas à lui seul.

**Système oscillant à deux masses**

### Q27

#### Solution

Les pulsations propres des oscillateurs indépendants valent $\sqrt{K_b/M_b}$ et $\sqrt{k_t/m_t}$. Leur accord impose

$$\boxed{\frac{K_b}{M_b}=\frac{k_t}{m_t}}$$

### Q28

#### Solution

On note $\xi_b$ et $\xi_t$ les déplacements mesurés à partir des positions d’équilibre. Pour les oscillateurs considérés séparément,

$$E_b=\frac12 M_b\dot{\xi}_b^{\,2}+\frac12 K_b\xi_b^2$$

$$E_t=\frac12 m_t\dot{\xi}_t^{\,2}+\frac12 k_t\xi_t^2$$

Les énergies à comparer pour un transfert parfait s’évaluent aux extrema des déplacements, où les vitesses sont nulles.

$$\frac12 k_t(\xi_t^{\max})^2=\frac12 K_b(\xi_b^{\max})^2$$

L’accord trouvé en Q27 donne

$$\boxed{\xi_t^{\max}\simeq\sqrt{\frac{M_b}{m_t}}\,\xi_b^{\max}}$$

Pour $m_t=0{,}7\ \mathrm{kg}$, le facteur vaut environ $57$. Sur l’estimation de Q26, **$\xi_t^{\max}$ est de l’ordre de $4\times10^{-18}\ \mathrm m$**.

**Étude d’un transducteur capacitif**

### Q29

#### Solution

L’armature supérieure, située en $z=e_0/2$, porte la charge $+q_0$ sur la figure 6. La surface d’une armature est $S=\pi a^2$ et la densité surfacique de charge de cette armature est $\sigma_0=q_0/S$. Sans effets de bord, chaque armature est assimilée à un plan infini. Le théorème de Gauss, appliqué sur un cylindre traversant ce plan, donne un champ de module $\sigma_0/(2\varepsilon_0)$ de chaque côté. À l’intérieur les deux champs s’ajoutent de l’armature positive vers l’armature négative. À l’extérieur ils se compensent. Ainsi,

$$\boxed{\vec E_0(z)=-\frac{q_0}{\varepsilon_0 S}\vec u_z}$$

pour $|z|<e_0/2$, et $\vec E_0(z)=\vec 0$ pour $|z|>e_0/2$. Si l’armature supérieure est négative, le champ intérieur s’inverse.

### Q30

#### Solution

Dans l’entrefer, $-\partial_z V$ est égal à la composante de $\vec E_0$ suivant $\vec u_z$. Avec $V(0)=0$,

$$V(z)=\frac{q_0}{\varepsilon_0 S}z$$

La tension demandée est donc

$$\boxed{U(e_0)=\frac{q_0 e_0}{\varepsilon_0 S}}$$

### Q31

#### Solution

La capacité est le rapport entre la charge de l’armature supérieure et la tension définie en Q30.

$$\boxed{C_0=\frac{\varepsilon_0\pi a^2}{e_0}}$$

$$C_0\simeq 1{,}2\times10^{-8}\ \mathrm F$$

On trouve environ $12\ \mathrm{nF}$ pour $e_0\simeq10\ \mathrm{\mu m}$.

### Q32

#### Solution

Dans l’entrefer vide, $\operatorname{div}\vec E=0$. En prenant le rotationnel de Maxwell-Faraday et en substituant Maxwell-Ampère, le rotationnel du rotationnel s’écrit

$$\operatorname{rot}(\operatorname{rot}\vec E)=-\frac{1}{c^2}\frac{\partial^2\vec E}{\partial t^2}$$

Comme $\operatorname{div}\vec E=0$, le membre de gauche vaut $-\Delta\vec E$. La partie statique et uniforme disparaît de l’équation. Pour la partie harmonique, $\partial_t^2$ donne $-\omega^2$. Le laplacien cylindrique du formulaire appliqué à l’amplitude $E(r)$ conduit à

$$\boxed{\frac{\mathrm d^2E}{\mathrm dr^2}+\frac1r\frac{\mathrm dE}{\mathrm dr}+\frac{\omega^2}{c^2}E=0}$$

### Q33

#### Solution

La série donne $E(r)=E_1[1-(r\omega/c)^2/4+O((r\omega/c)^4)]$. Comme $r\le a$, le champ harmonique reste proche de sa valeur centrale $E_1$ dans tout l’entrefer si

$$\boxed{\frac{a\omega}{c}\ll 1}$$

Le seuil caractéristique en fréquence est $c/(2\pi a)$, soit **$7\times10^8\ \mathrm{Hz}$**. Il faut rester bien en dessous de ce seuil pour que le champ soit pratiquement uniforme et pour utiliser l’ARQS. La fréquence fondamentale de la barre satisfait largement cette condition.

### Q34

#### Solution

L’invariance par rotation autour de $z$ et la symétrie par rapport aux plans méridiens imposent un champ magnétique azimutal. En effet, $\vec B$ est un vecteur axial et chaque plan méridien de symétrie lui est perpendiculaire aux points du plan. On applique le théorème de Stokes à un cercle de rayon $r$ centré sur l’axe entre les plaques et orienté par $\vec u_z$. L’équation de Maxwell-Ampère, en l’absence de courant de conduction dans l’entrefer, donne

$$2\pi r B_\theta=\frac{\pi r^2}{c^2}\,\frac{\partial E_z}{\partial t}$$

Seule la composante alternative $E_1\cos(\omega t)$ contribue. Le résultat vaut

$$\boxed{\vec B(r,t)=-\frac{r\omega E_1}{2c^2}\sin(\omega t)\,\vec u_\theta}$$

### Q35

#### Solution

On note $E_0$ la composante algébrique de $\vec E_0$ selon $\vec u_z$, négative dans la convention de Q29. Dans l’ARQS, le champ électrique est uniforme et sa composante harmonique vaut approximativement $E_0(\xi_t^{\max}/e_0)\cos(\omega t)$. En intégrant $\partial_z V=-E_z$ et en fixant $V(0,t)=0$,

$$\boxed{V(z,t)\simeq -E_0 z\left[1+\frac{\xi_t^{\max}}{e_0}\cos(\omega t)\right]}$$

Le potentiel est affine en $z$ à chaque instant et comporte une composante alternative à la fréquence de l’oscillation mécanique. À distance nominale $e_0$, son amplitude relative vaut $\xi_t^{\max}/e_0$.

### Q36

#### Solution

La tension de Q35 évaluée à l’écartement de référence vaut approximativement $-E_0[e_0+\xi_t^{\max}\cos(\omega t)]$. Dans le modèle du condensateur mobile à charge $q_0$ fixée, Gauss donne un champ statique de même valeur algébrique $E_0$ entre les armatures. La tension pour l’écartement instantané vaut $-E_0e(t)$. Les deux évaluations de la tension coïncident à l’ordre retenu.

$$\boxed{U(e_0,t)\simeq U(e(t))}$$

La capacité instantanée est

$$\boxed{C_t(t)=\frac{\varepsilon_0\pi a^2}{e(t)}}$$

**La variation d’écartement est ainsi convertie en une variation de tension proportionnelle au déplacement**, puisque la charge est fixée.

### Q37

#### Solution

À charge fixée, la relation $U=q_0e/(\varepsilon_0 S)$ donne le gain en tension par unité de déplacement.

$$\boxed{\alpha=\frac{UC_t}{\varepsilon_0\pi a^2}}$$

$$\alpha\simeq3{,}3\times10^7\ \mathrm{V\,m^{-1}}$$

Pour un déplacement algébrique $\xi_t$ qui augmente l’écartement,

$$\boxed{\delta U=\alpha\xi_t}$$

Avec l’amplitude estimée en Q28, **la variation de tension est de l’ordre de $10^{-10}\ \mathrm V$**.

**Filtrage et détection du signal**

### Q38

#### Solution

L’impédance du condensateur vérifie

$$|Z_{C_p}(\omega)|=\frac{1}{\omega C_p}$$

Sur la figure 7, $C_p$ est en série entre le nœud polarisé de $C_t$ et le primaire du transformateur. **Il bloque la composante continue de la polarisation tout en couplant la tension alternative du transducteur à la chaîne d'amplification.** Si $Z_{\mathrm e}$ est l'impédance d'entrée vue vers le primaire, la fraction de la tension du nœud transmise à cette entrée vaut

$$\frac{U_{\mathrm e}}{U_t}=\frac{Z_{\mathrm e}}{Z_{\mathrm e}+1/(j\omega C_p)}$$

Lorsque l'impédance du condensateur est grande devant $|Z_{\mathrm e}|$, le couplage atténue la composante utile et modifie sa phase. L'inductance du primaire peut également introduire une résonance avec $C_p$. Il faut donc étudier le transfert autour de la pulsation mécanique de Q22. Pour conserver le fonctionnement à charge quasi constante de Q36 dans cette bande, la branche de polarisation doit présenter une impédance suffisamment grande à ces fréquences.

### Q39

#### Solution

On multiplie le signal par une référence de fréquence connue, puis on filtre le produit par un passe-bas. Pour un signal utile $A\cos(\omega_0t+\varphi)$ et une référence $\cos(\omega_0t)$, le produit comporte une composante à $2\omega_0$ et une composante continue égale à

$$\boxed{s_{\mathrm{PB}}=\frac A2\cos\varphi}$$

Un signal de pulsation $\omega$ donne après mélange des composantes aux pulsations somme et différence. Le filtre passe-bas rejette donc celles dont la fréquence est suffisamment éloignée de celle de la référence.

### Q40

#### Solution

Après le passage de l’onde, la barre oscille essentiellement à sa pulsation propre $\omega_0$ et son enveloppe évolue lentement. **On multiplie le signal du transducteur amplifié par des références $\cos(\omega_0t)$ et $\sin(\omega_0t)$**, puis on filtre les deux produits par des passe-bas. La bande passante doit transmettre les variations de l’enveloppe tout en rejetant la composante à $2\omega_0$. Si $X$ et $Y$ désignent les sorties obtenues avec des références d’amplitude unité, on estime l’amplitude de l’oscillation par

$$\boxed{A\simeq2\sqrt{X^2+Y^2}}$$

Les deux quadratures permettent de détecter une oscillation de phase initiale inconnue.

## III. Détection des ondes gravitationnelles : détecteur interférométrique

**Dispositif de Michelson**

### Q41

#### Solution

Les deux ondes subissent chacune une transmission et une réflexion sur la séparatrice, ainsi qu’une réflexion sur le miroir d’extrémité. Leurs trajets ont les mêmes segments communs, de longueurs $L_l$ et $L_d$. Dans le modèle de séparatrice de l’énoncé, les champs complexes reçus sont

$$\boxed{\vec E_1(t)=r_st_sr_1\vec E_0\,e^{j[\omega t-nk(L_l+L_d+2L_1)]}}$$

$$\boxed{\vec E_2(t)=r_st_sr_2\vec E_0\,e^{j[\omega t-nk(L_l+L_d+2L_2)]}}$$

Comme $r_1$ et $r_2$ sont identiques, la phase du bras 2 moins celle du bras 1 donne, modulo $2\pi$,

$$\boxed{\Delta\phi=2nk(L_1-L_2)}$$

### Q42

#### Solution

Soit $s$ l’abscisse sur un profil sinusoïdal de longueur d’onde $\lambda$, avec une origine choisie au maximum de la première onde. On prend une amplitude commune $A$. Le premier profil est $A\cos(2\pi s/\lambda)$. Le second est $A\cos(2\pi s/\lambda+\Delta\phi)$. Voici les points repères des courbes, en unités de $A$.

| Profil | $s=0$ | $s=\lambda/4$ | $s=\lambda/2$ | $s=3\lambda/4$ | $s=\lambda$ |
|---|---:|---:|---:|---:|---:|
| Onde 1 | 1 | 0 | −1 | 0 | 1 |
| Onde 2, $\Delta\phi=2p\pi$ | 1 | 0 | −1 | 0 | 1 |
| Somme en phase | 2 | 0 | −2 | 0 | 2 |
| Onde 2, $\Delta\phi=(2p+1)\pi$ | −1 | 0 | 1 | 0 | −1 |
| Somme en opposition | 0 | 0 | 0 | 0 | 0 |

Dans le premier cas, les sinusoïdes se superposent et l’amplitude résultante double. Les interférences sont **constructives**. Dans le second cas, un maximum coïncide avec un minimum et la somme s’annule pour tout $s$. Les interférences sont **destructives**.

### Q43

#### Solution

On note $\underline{\vec E}_i$ l’amplitude complexe du champ du bras $i$ quand la dépendance $e^{j\omega t}$ est factorisée. La moyenne temporelle du carré du champ réel vaut la moitié du carré de la norme de son amplitude complexe.

$$I=\frac12\big\|\underline{\vec E}_1+\underline{\vec E}_2\big\|^2$$

Les deux amplitudes complexes sont portées par la même polarisation et ont la même norme $A=|r_st_s|\|\vec E_0\|$. Le terme croisé fournit

$$I=A^2(1+\cos\Delta\phi)$$

On obtient ainsi

$$\boxed{I=I_0\cos^2\!\big[nk(L_1-L_2)\big]}$$

$$\boxed{I_0=2|r_st_s|^2\|\vec E_0\|^2}$$

Pour une séparatrice idéale qui partage la puissance par moitié, le maximum est $\|\vec E_0\|^2/2$, soit l’intensité incidente dans la normalisation du sujet.

### Q44

#### Solution

La différence de longueur instantanée s’écrit

$$x=(L_{01}-L_{02})+\delta x$$

On remplace $nk(L_{01}-L_{02})$ par $\phi_0/2$ dans le résultat de Q43.

$$\boxed{I=I_0\cos^2\!\left(\frac{\phi_0}{2}+nk\delta x\right)}$$

### Q45

#### Solution

La dérivée de $\cos^2 u$ vaut $-\sin(2u)$. Au premier ordre en $nk\delta x$,

$$\boxed{\delta I=-I_0nk\,\delta x\sin\phi_0}$$

Pour maximiser la valeur absolue de la réponse à $\delta x$, on choisit $|\sin\phi_0|=1$.

$$\boxed{\phi_0=\frac{\pi}{2}+p\pi}$$

Le réglage au repos se fait **à mi-frange**, où $I=I_0/2$. Aux maxima et aux minima d’intensité décrits en Q42, la réponse du premier ordre s’annule.

### Q46

#### Solution

Chaque temps de parcours $\tau_i$ donne un retard de phase $\omega\tau_i$. Les retards sur les tronçons communs se compensent.

$$\boxed{\Delta\phi=\omega(\tau_x-\tau_y)}$$

En utilisant Q21 et $\omega/c=k$, on obtient

$$\Delta\phi=2nk(L_{01}-L_{02})+nk(L_{01}+L_{02})h_+(t)$$

Or la perturbation de phase du Michelson vaut $2nk\delta x$ d’après Q41. Par identification,

$$\boxed{\delta x=L_0 h_+(t)}$$

### Q47

#### Solution

À déformation relative $h_+$ fixée, le déplacement différentiel et la modulation de phase sont proportionnels à $L_0$. Des bras longs améliorent donc la sensibilité. Pour $L_0=3\,\mathrm{km}$ et $|h_+|\sim10^{-21}$, la relation de Q46 donne

$$\boxed{|\delta x|\sim3\times10^{-18}\,\mathrm m}$$

Le déphasage modulé, estimé pour $n\simeq1$, est donné par

$$|\Delta\phi-\phi_0|=\frac{4\pi n}{\lambda}|\delta x|$$

$$\boxed{|\Delta\phi-\phi_0|\sim4\times10^{-11}\,\mathrm{rad}}$$

Avec $\lambda=1{,}064\,\mathrm{\mu m}$, le rapport $|\delta x|/\lambda$ vaut environ $3\times10^{-12}$. L’approximation de Q45 est vérifiée. Le déplacement est près de huit ordres de grandeur au-dessous d’une dimension atomique typique de $10^{-10}\,\mathrm m$, et quelques centaines de fois plus petit qu’une dimension nucléaire de l’ordre du femtomètre.

**Cavité Fabry-Pérot**

### Q48

#### Solution

Notons $r_1'$ et $t_1'$ les coefficients du miroir d’entrée introduits dans l’énoncé. Le champ réfléchi directement sur ce miroir est

$$\boxed{\vec E_0=r_1'\vec E_{\mathrm{inc}}}$$

Après un aller-retour, le champ a subi deux transmissions sur le miroir d’entrée et une réflexion sur le miroir terminal de coefficient $-1$.

$$\boxed{\vec E_1=-(t_1')^2e^{-2jnkL_1}\vec E_{\mathrm{inc}}}$$

Un tour supplémentaire multiplie le champ par le produit des deux coefficients de réflexion internes, $(-r_1')(-1)$, et du facteur de propagation d’aller-retour.

$$\boxed{\vec E_p=r_1'e^{-2jnkL_1}\vec E_{p-1}}$$

Cette relation est valable dès $p=2$. Elle conduit, pour tout $p\geq1$, à

$$\boxed{\vec E_p=-(t_1')^2(r_1')^{p-1}e^{-2jpnkL_1}\vec E_{\mathrm{inc}}}$$

### Q49

#### Solution

On note $u=e^{-2jnkL_1}$. La série des champs issus d’au moins un aller-retour a pour raison $r_1'u$, dont le module est $r_1'<1$.

$$\vec E'_1=\left[r_1'-\frac{(t_1')^2u}{1-r_1'u}\right]\vec E_{\mathrm{inc}}$$

On met au même dénominateur et on utilise $(t_1')^2+(r_1')^2=1$.

$$\boxed{\vec E'_1=\frac{r_1'-e^{-2jnkL_1}}{1-r_1'e^{-2jnkL_1}}\vec E_{\mathrm{inc}}}$$

### Q50

#### Solution

Avec $u=e^{-2jnkL_1}$, on a $|u|=1$. En développant numérateur et dénominateur du module au carré, on trouve

$$|R_1|^2=\frac{1+(r_1')^2-2r_1'\operatorname{Re}u}{1+(r_1')^2-2r_1'\operatorname{Re}u}$$

$$\boxed{|R_1|^2=1}$$

Le miroir terminal ne transmet rien et les miroirs sont supposés sans pertes. En régime monochromatique établi, toute la puissance incidente ressort du côté de l’entrée. **La longueur de la cavité agit sur la phase du champ réfléchi.**

### Q51

#### Solution

À l’accord, $e^{-2jnkL_{01}}=1$. Pour $|nk\delta L_1|\ll1$, le facteur de propagation vérifie

$$e^{-2jnkL_1}=1-2jnk\delta L_1+O\!\left((nk\delta L_1)^2\right)$$

On l’insère dans le numérateur et le dénominateur de Q49.

$$\boxed{R_1\simeq-\frac{1-r_1'-2jnk\delta L_1}{1-r_1'+2jnkr_1'\delta L_1}}$$

### Q52

#### Solution

Au voisinage de l’accord, on choisit une phase continue valant $\pi$ pour $\delta L_1=0$. Les parties réelles du numérateur et du dénominateur à l’intérieur du quotient de Q51 valent $1-r_1'>0$. L’argument s’écrit alors, dans cette approximation,

$$\phi'_{01}\simeq\pi-\arctan\!\left(\frac{2nk\delta L_1}{1-r_1'}\right)-\arctan\!\left(\frac{2nkr_1'\delta L_1}{1-r_1'}\right)$$

Pour $|2nk\delta L_1|\ll1-r_1'$, la linéarisation des deux arctangentes donne

$$\boxed{\phi'_{01}\simeq\pi-\frac{1+r_1'}{1-r_1'}\,2nk\delta L_1}$$

Le second bras se traite de la même façon. Les coefficients $r_1'$ et $r_2'$ étant égaux, on obtient dans la convention de phase de la question

$$\boxed{\Delta\phi'=\phi_0-\frac{1+r_1'}{1-r_1'}\,2nk\delta x}$$

### Q53

#### Solution

Le facteur d’amplification en valeur absolue est

$$F=\frac{1+r_1'}{1-r_1'}$$

$$F=99$$

Le déphasage de Q47 est donc porté à

$$\boxed{|\Delta\phi'-\phi_0|\sim4\times10^{-9}\,\mathrm{rad}}$$

Pour une même déformation relative, la phase varie comme la longueur des bras d’un Michelson simple. La longueur effective de chaque bras dans l’approximation de Q52 est

$$L_{\mathrm{eff}}=F L_0$$

$$\boxed{L_{\mathrm{eff}}\simeq3{,}0\times10^2\,\mathrm{km}}$$

**Suspension des miroirs**

### Q54

#### Solution

Le câble tire vers son point d'attache. Pour un faible écart horizontal $x_1-x_0$, la composante horizontale de sa tension est $-T(x_1-x_0)/L_p$. La projection verticale du principe fondamental de la dynamique donne au premier ordre

$$T=M_mg$$

On introduit la pulsation propre du pendule au repos

$$\omega_0=\sqrt{\frac{g}{L_p}}$$

Avec la force d'amortissement de l'énoncé, la projection horizontale donne

$$\boxed{\ddot x_1+\frac{1}{\tau}\dot x_1+\omega_0^2x_1=\omega_0^2x_0}$$

### Q55

#### Solution

En notation complexe avec la convention $e^{j\omega t}$, la dérivation temporelle multiplie par $j\omega$. On obtient

$$\left(\omega_0^2-\omega^2+j\frac{\omega}{\tau}\right)x_1(\omega)=\omega_0^2x_0(\omega)$$

La fonction de transfert vaut donc

$$\boxed{H(\omega)=\frac{\omega_0^2}{\omega_0^2-\omega^2+j\omega/\tau}}$$

### Q56

#### Solution

À basse fréquence, le gain tend vers l'unité et la phase tend vers zéro. L'amortissement est faible puisque le facteur de qualité $\omega_0\tau$ vaut environ $313$. Le gain à $\omega_0$ vaut $\omega_0\tau$, soit près de $50\,\mathrm{dB}$ après conversion par $20\log_{10}$, et la phase vaut $-90^\circ$.

À haute fréquence, $H(\omega)$ tend asymptotiquement vers $-\omega_0^2/\omega^2$. Le gain décroît avec une pente de $-40\,\mathrm{dB}$ par décade et la phase tend vers $-180^\circ$. **La suspension réalise un passe-bas du deuxième ordre avec résonance. Au-dessus de $1\,\mathrm{Hz}$, on utilise le flanc atténuateur du passe-bas, déjà au-delà de la résonance à environ $0{,}5\,\mathrm{Hz}$.** Ces allures sont celles de la figure 11.

### Q57

#### Solution

La fréquence propre est

$$f_0=\frac{1}{2\pi}\sqrt{\frac{g}{L_p}}$$

$$\boxed{f_0\simeq 0{,}50\,\mathrm{Hz}}$$

Pour $f=10\,\mathrm{Hz}$, on calcule

$$|x_1(f)|=\frac{\omega_0^2|x_0(f)|}{\sqrt{(\omega_0^2-(2\pi f)^2)^2+(2\pi f/\tau)^2}}$$

$$\boxed{|x_1(10\,\mathrm{Hz})|\simeq 2{,}5\times10^{-12}\,\mathrm m}$$

Ce déplacement résiduel est près d'un million de fois plus grand que le déplacement différentiel gravitationnel de la Q47. **Un pendule seul fournit une atténuation insuffisante.**

### Q58

#### Solution

Au dernier étage, on applique Q54 au point d'attache d'abscisse $x_{N-1}$. La tension du dernier fil vaut $T_N=M_mg$ et le mouvement du miroir obéit à

$$\boxed{\ddot x_N+\frac{1}{\tau}\dot x_N+\omega_0^2(x_N-x_{N-1})=0}$$

Pour $1\le i<N$, la projection verticale du bilan sur la masse $i$ donne

$$T_i=T_{i+1}+M_pg$$

Le fil $i$ porte ainsi le miroir et $N-i$ masses intermédiaires.

$$\boxed{T_i=[M_m+(N-i)M_p]g}$$

À l'horizontale, le fil supérieur tire vers $x_{i-1}$ et le fil inférieur vers $x_{i+1}$. La somme des forces horizontales donne

$$\boxed{M_p\ddot x_i=-\frac{M_p}{\tau}\dot x_i+\frac{T_i}{L_p}(x_{i-1}-x_i)+\frac{T_{i+1}}{L_p}(x_{i+1}-x_i)}$$

### Q59

#### Solution

On pose

$$A_0=\frac{-\omega^2+j\omega/\tau}{\omega_0^2}$$

Pour le miroir, la Q58 donne

$$\boxed{A_N x_N=x_{N-1}}$$

avec $A_N=1+A_0$. Pour $1\le i<N$, en divisant l'équation par $M_p\omega_0^2$, on obtient

$$\boxed{A_i x_i=\left(\frac{M_m}{M_p}+N-i\right)x_{i-1}+\left(\frac{M_m}{M_p}+N-i-1\right)x_{i+1}}$$

Le coefficient diagonal s'écrit

$$A_i=A_0+2\left(\frac{M_m}{M_p}+N-i\right)-1$$

### Q60

#### Solution

Lorsque $\omega\gg\omega_0$ à $N$ fixé et que $\omega\tau\gg1$, le terme inertiel domine. Ici, $\omega_0\tau\simeq 313$, donc la seconde condition découle de la première. Pour tous les étages, y compris le miroir, le coefficient dominant est réel et de grande valeur absolue.

$$A_i\sim-\frac{\omega^2}{\omega_0^2}$$

Au dernier étage, la condition terminale donne

$$H_N=\frac{1}{1+A_0}$$

$$H_N\sim\frac{1}{A_0}$$

Pour $1\le i<N$, on pose $c_i=M_m/M_p+N-i$. En substituant $x_{i+1}=H_{i+1}x_i$ dans la Q59, on trouve

$$H_i=\frac{c_i}{A_i-(c_i-1)H_{i+1}}$$

Si $H_{i+1}$ est d'ordre $1/|A_0|$, sa contribution au dénominateur est négligeable devant $A_i\sim A_0$. La condition sur $H_N$ initialise la récurrence descendante, d'où

$$\boxed{H_i\sim\frac{M_m/M_p+N-i}{A_0}}$$

Cette approximation vaut pour $1\le i<N$. L'étage $i=N$ est le miroir et relève de sa propre équation. L'entrée $x_0$ est imposée par le sol.

### Q61

#### Solution

Les rapports de déplacements se multiplient.

$$H_{\mathrm{tot}}=\prod_{i=1}^{N}H_i$$

Le produit des $N-1$ étages intermédiaires et du dernier étage donne

$$\boxed{H_{\mathrm{tot}}\sim\frac{1}{A_0^N}\prod_{j=1}^{N-1}\left(\frac{M_m}{M_p}+j\right)}$$

L'équation (39) de l'énoncé inclut en plus le facteur $M_m/M_p$, issu du terme $j=0$. Ce facteur est incompatible avec la condition terminale $H_N=1/(1+A_0)$ de l'équation (36).

Avec $L_p=1\,\mathrm m$, $N=7$, $M_m/M_p=4$ et $f=10\,\mathrm{Hz}$, la valeur issue des équations du mouvement est

$$|H_{\mathrm{tot}}|\simeq\left(\frac{g}{L_p(2\pi f)^2}\right)^7\prod_{j=1}^{6}(4+j)$$

$$\boxed{|H_{\mathrm{tot}}|\simeq 8{,}8\times10^{-14}}$$

Pour un déplacement du bâti de $10^{-9}\,\mathrm m$, on obtient

$$\boxed{|x_N|\simeq 8{,}8\times10^{-23}\,\mathrm m}$$

L'application directe de (39) donnerait une transmission de $3{,}5\times10^{-13}$ et un déplacement de $3{,}5\times10^{-22}\,\mathrm m$. Dans les deux cas, **le déplacement résiduel modélisé à $10\,\mathrm{Hz}$ est très inférieur au déplacement gravitationnel de référence de la Q47.** La figure 12 illustre la géométrie avec quatre étages. Le calcul numérique utilise les sept étages demandés.

**Nécessité de l’ultra-vide**

### Q62

#### Solution

Pour l'air ambiant dans le domaine optique, **$n$ est voisin de $1$ et $n-1$ est de l'ordre de $10^{-4}$**. Les fluctuations locales de pression, de température, de composition ou d'humidité modifient cet indice. Les courants d'air peuvent déplacer les zones de densités différentes le long des bras.

### Q63

#### Solution

On pose $x_{\mathrm{repos}}=L_{01}-L_{02}$. La variation de l'argument de la fonction $\cos^2$ au premier ordre vaut

$$\delta(nkx)=k x_{\mathrm{repos}}\delta n+nk\delta x$$

Le terme $k\delta x\,\delta n$ est d'ordre deux. La dérivée de $\cos^2 u$ vaut $-\sin(2u)$ et l'argument au repos vaut $\phi_0/2$. D'où

$$\boxed{\delta I\simeq-I_0\sin\phi_0\bigl(kx_{\mathrm{repos}}\delta n+nk\delta x\bigr)}$$

Au premier ordre, on peut remplacer $x_{\mathrm{repos}}$ par $x$ devant $\delta n$, comme dans l'énoncé.

### Q64

#### Solution

Pour un point de fonctionnement où $\sin\phi_0\ne0$, la perturbation commune d'indice est négligeable si

$$\boxed{|\delta n|\ll\frac{n|\delta x|}{|x_{\mathrm{repos}}|}}$$

Au réglage de quadrature le plus proche de l'égalité des bras, on a $|x_{\mathrm{repos}}|=\lambda/(8n)$, soit environ $1{,}3\times10^{-7}\,\mathrm m$. Avec $|\delta x|\sim3\times10^{-18}\,\mathrm m$ et $n\simeq1$, le seuil d'égalité des deux contributions vaut environ $2\times10^{-11}$. **Une fluctuation commune doit rester très inférieure à cet ordre de grandeur.** Le seuil dépend du déséquilibre géométrique effectif, même si la phase de repos est connue modulo $2\pi$.

### Q65

#### Solution

À pression ambiante fixée, la loi des gaz parfaits impose $\rho T=\rho_0T_0$. À partir de $n=1+\alpha\rho$, il vient

$$\delta n=-(n_0-1)\frac{\delta T_0}{T_0}$$

La condition de la Q64 devient

$$\boxed{|\delta T_0|\ll\frac{T_0}{n_0-1}\frac{n_0|\delta x|}{|x_{\mathrm{repos}}|}}$$

Avec $T_0\simeq300\,\mathrm K$ et $n_0-1\sim10^{-4}$, le seuil d'égalité est de l'ordre de $10^{-4}\,\mathrm K$ pour le déséquilibre choisi à la Q64. Une stabilité nettement meilleure serait nécessaire sur tout le trajet dans l'air ambiant. **Les fluctuations propres à chaque bras imposent une condition encore plus sévère**, car une fluctuation indépendante agit sur une longueur de l'ordre de $L_0$ lorsqu'elle s'étend à tout le bras.

### Q66

#### Solution

À température donnée, la densité du gaz résiduel décroît avec sa pression. **L'écart $n-1$ et les variations absolues d'indice associées à une même variation relative de densité décroissent donc avec la pression.** L'ultra-vide réduit ainsi les fluctuations du chemin optique.

### Q67

#### Solution

Pour un gaz parfait de composition fixe, $\rho$ est proportionnelle à $P/T$. On a donc

$$\frac{\rho}{\rho_0}=\frac{P}{P_0}\frac{T_0}{T}$$

En éliminant $\alpha\rho_0$ au moyen de l'indice ambiant, on obtient

$$\boxed{n=1+(n_0-1)\frac{P}{P_0}\frac{T_0}{T}}$$

### Q68

#### Solution

À pression résiduelle fixée, autour de $T_0$, la linéarisation de Q67 donne

$$\boxed{\delta n=-(n_0-1)\frac{P}{P_0}\frac{\delta T}{T_0}}$$

Dans le modèle de perturbation commune de la Q63, la condition de Q64 devient

$$\boxed{P\ll\frac{P_0T_0}{(n_0-1)|\delta T|}\frac{n|\delta x|}{|x_{\mathrm{repos}}|}}$$

Avec $P_0\simeq10^5\,\mathrm{Pa}$ et $|\delta T|\simeq10^{-3}\,\mathrm K$, le membre de droite vaut environ $7\times10^3\,\mathrm{Pa}$ pour le réglage de Q64. À $10^{-7}\,\mathrm{Pa}$, la fluctuation d'indice de ce modèle vaut environ $3\times10^{-22}$ en valeur absolue. Elle est très inférieure au seuil commun d'environ $2\times10^{-11}$.

Si les fluctuations d'indice sont différentes dans les deux bras, c'est la variation du chemin optique différentiel qui intervient. Pour un écart moyen d'indice entre les bras sur leur pleine longueur, le levier est $L_0$. Le seuil d'indice est alors de l'ordre de $n|\delta x|/L_0\sim10^{-21}$, ce qui correspond, avec les mêmes données thermiques, à un seuil de pression de l'ordre de $3\times10^{-7}\,\mathrm{Pa}$. **La spécification de Virgo est très inférieure au seuil commun et du même ordre de grandeur que ce seuil différentiel plus sévère.**

**Bruit de grenaille et caractérisation du laser**

### Q69

#### Solution

On développe $I=(I_0+\delta I_0)\cos^2(\phi_0/2+nk\delta x)$ au premier ordre en $\delta I_0$ et $\delta x$. Le produit des deux perturbations est d'ordre deux. Il vient

$$\boxed{\delta I=\cos^2\!\left(\frac{\phi_0}{2}\right)\delta I_0-I_0 nk\sin\phi_0\,\delta x}$$

### Q70

#### Solution

Comparer le terme de bruit au terme gravitationnel de la Q69 donne

$$\boxed{|\delta I_0|\cos^2\!\left(\frac{\phi_0}{2}\right)\ll I_0 nk|\delta x\sin\phi_0|}$$

Hors de la frange noire, cette condition s'écrit

$$\frac{|\delta I_0|}{I_0}\ll 2nk|\delta x|\left|\tan\!\left(\frac{\phi_0}{2}\right)\right|$$

**Près de la frange noire $\phi_0=\pi$ modulo $2\pi$, le bruit multiplicatif décroît plus vite que la pente du signal.** À la frange noire exacte, les deux contributions du premier ordre s'annulent. La lecture linéaire avec cette photodiode suppose un léger décalage, tandis que la quadrature maximise la pente à puissance incidente fixée.

### Q71

#### Solution

Chaque photon d'une fréquence $\nu$ apporte l'énergie $h\nu$, où $h$ désigne ici la constante de Planck. Pour $N$ photons comptés pendant $\tau$, la puissance moyenne associée au flux compté vaut

$$\boxed{P_0=\frac{Nh\nu}{\tau}}$$

Une fluctuation quadratique moyenne $\delta N=\sqrt N$ donne

$$\boxed{\frac{\delta P_0}{P_0}=\sqrt{\frac{h\nu}{\tau P_0}}}$$

Ce résultat s'applique à la puissance de la lumière effectivement comptée. Le passage de cette puissance à celle du laser dépend de la transmission vers le détecteur.

### Q72

#### Solution

Posons $\epsilon=nk\delta x$, avec $k=2\pi/\lambda$. Avec $|h_+|\sim10^{-21}$, le déplacement effectif prescrit vaut environ $3\times10^{-16}\,\mathrm m$, d'où

$$|\epsilon|\simeq 1{,}8\times10^{-9}$$

À la quadrature $\phi_0=\pi/2$, le rapprochement direct des Q70 et Q71, en assimilant le bruit relatif du flux de référence au bruit relatif de $I_0$, donne

$$P_0\gg\frac{hc}{4\lambda\tau\epsilon^2}$$

Le seuil de rapport signal sur bruit égal à un est alors d'environ $15\,\mathrm W$.

Si l'on compte les photons au port de sortie, précisons la normalisation. Soit $P_{\mathrm b}$ la puissance que ce port recevrait à la frange brillante. Au point de repos, il reçoit $P_{\mathrm b}\cos^2(\phi_0/2)$. Le signal au premier ordre a pour module $P_{\mathrm b}|\epsilon\sin\phi_0|$. À la quadrature, la fluctuation de puissance au détecteur vaut $\sqrt{hcP_{\mathrm b}/(2\lambda\tau)}$. La condition devient

$$P_{\mathrm b}\gg\frac{hc}{2\lambda\tau\epsilon^2}$$

Le seuil correspondant en puissance de référence $P_{\mathrm b}$ est d'environ $30\,\mathrm W$.

À $\phi_0=\pi$ exactement, la Q70 cesse de donner un seuil. L'intensité transmise est quadratique en $\epsilon$. Dans le modèle idéal, le nombre moyen de photons de signal pendant $\tau$ vaut alors

$$N_{\mathrm{sig}}\simeq\frac{\tau P_{\mathrm b}\epsilon^2}{hc/\lambda}$$

Pour en compter beaucoup plus qu'un en moyenne, il faut

$$P_{\mathrm b}\gg\frac{hc}{\lambda\tau\epsilon^2}$$

Le seuil correspondant est d'environ $60\,\mathrm W$. À ce réglage, la réponse seule ne distingue pas les deux signes de $h_+$.

**Ces estimations situent la puissance nécessaire à plusieurs dizaines de watts pour atteindre un rapport signal sur bruit d'ordre un.** Les $20\,\mathrm W$ cités sont de cet ordre. Les $700\,\mathrm W$ après amplification donnent une marge dans ce modèle où l'on retient le seul bruit de grenaille et où l'on assimile la puissance disponible à la puissance de référence optique.

## IV. La découverte des ondes gravitationnelles

### Q73

#### Solution

**Deux détecteurs permettent de vérifier qu'un même signal est présent sur deux sites soumis à des bruits locaux distincts.** Les signaux doivent être compatibles en forme, à un décalage près, après prise en compte de la réponse et de l'orientation des instruments. Pour des sites distants de $D$, le retard maximal d'une onde se propageant à $c$ est

$$|\Delta t|\le\frac{D}{c}$$

Pour $D\simeq3\,000\,\mathrm{km}$, ce maximum vaut environ $10\,\mathrm{ms}$. Le retard renseigne aussi sur la projection de la direction de propagation sur l'axe joignant les sites.

### Q74

#### Solution

Pour les deux masses d'une trentaine de masses solaires du modèle, la Q11 donne une déformation typique de l'ordre de $10^{-21}$ à $400\,\mathrm{Mpc}$ et une fréquence d'environ $50\,\mathrm{Hz}$ à $a=4R_S$. Quand $a$ diminue, la fréquence augmente comme $a^{-3/2}$ et l'amplitude comme $a^{-1}$ dans la description adiabatique. À titre d'échelle issue de ce modèle, une division par deux de la séparation multiplierait la fréquence par $2^{3/2}$ et l'amplitude par deux, ce qui donne une fréquence de l'ordre de $10^2\,\mathrm{Hz}$.

Sur la figure 13, les pics des deux formes enregistrées et des deux formes simulées sont d'ordre un sur l'échelle en unités de $10^{-21}$. Dans les panneaux temps-fréquence, la crête part de quelques dizaines de hertz et monte jusqu'à quelques centaines de hertz, environ $200$ à $250\,\mathrm{Hz}$ près du maximum du signal. On lit la fréquence sur la crête et les amplitudes sur les courbes temporelles. **Les amplitudes, les fréquences initiales et l'augmentation de fréquence concordent avec les ordres de grandeur et la tendance des Q11 et Q16.** Le modèle newtonien simplifié ne décrit pas quantitativement la fin de la coalescence.

### Q75

#### Solution

- **Comparaison à une forme d'onde calculée.** Corréler le signal filtré avec des formes d'onde de coalescence en faisant varier le décalage temporel et les paramètres du système. Retenir une corrélation significative et cohérente entre les deux sites. Le résidu après soustraction de la forme retenue doit être compatible avec le bruit.
- **Recherche d'une crête dans le plan temps-fréquence.** Calculer un spectrogramme du signal filtré et rechercher un excès de puissance suivant une fréquence croissante. Vérifier la cohérence de la trace dans les deux détecteurs après correction d'un retard compatible avec leur séparation.

## Bilan

Le modèle orbital relie le rapprochement des astres à l'augmentation conjointe de la fréquence et de l'amplitude de l'onde. La barre résonante échantillonne une bande étroite autour d'une résonance mécanique. Le Michelson transforme la déformation différentielle en déphasage, que les cavités Fabry-Pérot renforcent. Les suspensions, l'ultra-vide et le contrôle du bruit de grenaille répondent à trois perturbations distinctes avant la comparaison des signaux entre détecteurs.
