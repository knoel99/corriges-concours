# CCINP PSI — Modélisation et ingénierie numérique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/364f38a973951791d168daf100ae6ef7ad801064#diff-d0ff0b335f707097b9848742b831b82d4cfbd84532170bb3352d03677231bcca) |

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSI3MO) du concours CCINP, session 2022 : **4 heures, calculatrices interdites**, sujet de 16 pages en **trois parties indépendantes** et **37 questions**, sur un thème unique : la **modélisation de la prévention des tsunamis** (détection sismique, localisation de l'épicentre, propagation de l'onde en mer).

**Découpage et notions mobilisées** :

- **Partie I — Les sismomètres (Q1–Q18)** : électromagnétisme (force de Laplace, f.e.m. induite, loi de Lenz), modèle masse-ressort-amortisseur du sismomètre vertical, équation différentielle du mouvement relatif, transformée de Laplace, fonction de transfert **passe-haut du second ordre**, diagramme de Bode (figure 6), réponse harmonique, réglage de $\omega_0$ et $\xi$ pour satisfaire l'exigence 0,1–100 Hz (tableau 1) ;
- **Partie II — Localisation du séisme (Q19–Q24)** : géométrie (cercles, droites), algèbre linéaire : système $AX = R$ de rang 2, conditionnement $\lVert A' \rVert \lVert (A')^{-1} \rVert$, pseudo-inverse $A^+ = ({}^t\!A A)^{-1}\,{}^t\!A$ et moindres carrés ;
- **Partie III — Propagation d'un tsunami (Q25–Q37)** : mécanique des fluides parfaits incompressibles en eau peu profonde ($h/\lambda \ll 1$), pression hydrostatique, bilan de masse sur une tranche, équation de d'Alembert, célérité $c = \sqrt{gh}$, non-dispersion, amplification côtière, intégration numérique (méthode des rectangles en Python).

**Difficulté et gestion du temps** : 4 h pour 37 questions, soit environ 6 minutes par question. Les questions rapides et sûres : Q2–Q4 (Laplace), Q6–Q8 (capteur), Q9–Q12 (mise en équations), Q19–Q23 (géométrie/algèbre), Q25–Q26, Q28–Q32 (fluide), Q34–Q35 (intégrale + Python). Les questions demandant une lecture de figure : Q15, Q17 (figure 6), Q20 et Q22 (figure 8), Q27 (figures 10-11), Q33 (figures 12-14), Q36 (figure 15). **Questions à ne pas manquer** : Q12 (forme canonique), Q16–Q18 (choix de $\omega_0$, $\xi$ et conclusion sur l'exigence), Q22–Q24 (rang, conditionnement, pseudo-inverse), Q31 (d'Alembert), Q35 (fonction Python), Q37 (conclusion sur l'alerte). Données numériques : $g \simeq 10\ \mathrm{m\cdot s^{-2}}$, $\rho = 1{,}0\cdot 10^3\ \mathrm{kg\cdot m^{-3}}$.

## Partie I — Les sismomètres

Cette partie enchaîne l'étude du **capteur de vitesse** (Q2–Q8 : force de Laplace, f.e.m., schéma électrique, condition sur $R_S$) et le **modèle de connaissance** du sismomètre vertical (Q9–Q18 : équilibre, équation du mouvement, fonction de transfert, réponse harmonique, réglage).

**Rappels de cours** : force de Laplace $d\vec{F} = i\, d\vec{l} \wedge \vec{B}$ ; loi de Faraday et modération de Lenz ; pour un oscillateur amorti $M\ddot{z} + \lambda\dot{z} + kz = F_{ext}$, la forme canonique fait apparaître $\omega_0 = \sqrt{k/M}$ et $\xi = \lambda/(2\sqrt{kM})$ ; en régime sinusoïdal forcé, la sortie a même pulsation que l'entrée, amplitude $\times |H(j\omega)|$, phase $+ \arg H(j\omega)$.

### Q1
> [!INDICATION]
> Même architecture que le sismomètre vertical, transposée dans une direction horizontale : le ressort et l'amortisseur travaillent horizontalement, le capteur mesure la vitesse relative masse/socle selon cette direction.

#### Solution
La masse $M$ coulisse sans frottement selon l'axe horizontal $\vec{u_x}$ (Est-Ouest, par exemple). Le guide, fixé au socle, compense le poids. Le ressort et l'amortisseur travaillent en parallèle selon cet axe. La bobine, liée à $M$, se déplace devant l'aimant fixé au socle. Le capteur mesure ainsi la vitesse horizontale relative.

```text
              déplacement horizontal ↔
              ┌────[ ressort k ]────┐
   masse M ───┤                     ├── socle fixé au sol
              └──[ amortisseur λ ]──┘
   bobine sur M                     aimant sur le socle
   ═══════════ guide horizontal solidaire du socle ═══════
```

### Q2
> [!INDICATION]
> Formule de cours de la force de Laplace sur un élément de courant $i\, d\vec{l}$ dans un champ $\vec{B}$.

#### Solution
$$\boxed{d\vec{F}_{Lap} = i\, d\vec{l} \wedge \vec{B}}$$

### Q3
> [!INDICATION]
> Le champ de l'aimant torique est radial : projeter $d\vec{F}_{Lap}$ sur $\vec{u_z}$ et sommer sur toute la longueur de fil $l$ du bobinage.

#### Solution
Dans le sens du courant indiqué sur la figure 4, $d\vec{l}=dl\,\vec{u}_\theta$ et $\vec{B}=B\,\vec{u}_r$. Comme $\vec{u}_\theta\wedge\vec{u}_r=-\vec{u}_z$, chaque force élémentaire est axiale et vaut $-iB\,dl\,\vec{u}_z$. On somme sur la longueur $l$ du bobinage.

$$\boxed{\vec{F}_{Lap} = -B\, l\, i\, \vec{u_z}}$$

### Q4
> [!INDICATION]
> Comparer les puissances électrique et mécanique en tenant compte du signe imposé par la conversion d'énergie.

#### Solution
La puissance électrique fournie au circuit est $e\,i$ et la puissance mécanique de la force de Laplace est $\vec{F}_{Lap}\cdot\vec{v_b} = -B l\, i\, v_b$. La conservation de l'énergie impose $e\,i = -\vec{F}_{Lap}\cdot\vec{v_b}$, d'où, avec les conventions de la figure 4 :

$$\boxed{e(t) = B\, l\, v_b(t)}$$

**Interprétation**. Les puissances opposées traduisent une conversion électromécanique sans perte au niveau du couplage. Dans le circuit, la puissance fournie sert à la fois à l'effet Joule et à la variation de l'énergie magnétique de la bobine.

$$e i=R_S i^2+\frac{d}{dt}\left(\frac{L i^2}{2}\right)$$

### Q5
> [!INDICATION]
> Distinguer la f.e.m. de mouvement et l'effet de l'inductance propre. Repérer le sens de $i$ et la polarité de $u$ sur la figure 4.

#### Solution

```text
             i →
    ┌──────[ L ]────────┐
    +                   +
  ( e )              [ R_S ]  u
    −                   −
    └───────────────────┘
```

### Q6
> [!INDICATION]
> Loi des mailles sur la maille $e$, $L$, $R_S$, avec $u = R_S i$ ; éliminer $i$.

#### Solution
$e = L\dfrac{di}{dt} + u$ et $u = R_S i$ donnent :

$$\frac{L}{R_S}\frac{du}{dt} + u = B\, l\, v_b(t)$$

En Laplace (Heaviside) :

$$U(p) = \frac{B\, l\, R_S}{L p + R_S}\, V_b(p) = \frac{B\, l}{1 + \dfrac{L}{R_S}\,p}\, V_b(p)$$

> [!METHODE]
> Un capteur est « instantané » si sa constante de temps est très inférieure aux périodes des signaux utiles : ici le capteur est un passe-bas de constante de temps $\tau = L/R_S$ et de gain statique $B l$.

### Q7
> [!INDICATION]
> Comparer les modules des impédances de la bobine et du résistor à la fréquence la plus élevée. Quel est le déphasage à la coupure ?

#### Solution
D'après Q6, avec $L=100\ \mathrm{mH}=0{,}1\ \mathrm{H}$, le rapport des amplitudes complexes est

$$\frac{\underline{U}}{\underline{V}_b}=\frac{Bl}{1+j\omega L/R_S}.$$

Pour placer la coupure $f_c=R_S/(2\pi L)$ au moins à $f_{\max}=100\ \mathrm{Hz}$, il faut $R_S\geq 2\pi L f_{\max}=20\pi\ \Omega$. À l'égalité, le gain à 100 Hz est encore divisé par $\sqrt{2}$ et le déphasage vaut $-45^\circ$.

Pour que $u(t)\simeq Bl\,v_b(t)$ sur toute la bande, il faut rendre le terme inductif négligeable, donc

$$\boxed{R_S\gg 2\pi L f_{\max}\simeq 63\ \Omega}.$$

Sans tolérance sur le gain et la phase, il n'y a pas de minimum unique. Par exemple, le choix $2\pi f_{\max}L/R_S\leq 0{,}1$ conduit à $R_S\geq 200\pi\ \Omega$, soit environ $630\ \Omega$.

> [!PIEGE]
> Ne pas oublier que $L = 100$ mH $= 0{,}1$ H : l'erreur d'unité change le résultat d'un facteur 1000.

### Q8
> [!INDICATION]
> En régime quasi-statique ($\tau$ négligeable), exprimer $i = u/R_S$ puis réinjecter dans $\vec{F}_{Lap}$. La force obtenue doit s'opposer au mouvement : c'est la loi de Lenz.

#### Solution
$u \approx B l\, v_b$, donc $i = u/R_S \simeq B l\, v_b / R_S$ et :

$$\vec{F}_{Lap} = -B l\, i\, \vec{u_z} \simeq -\frac{(B l)^2}{R_S}\, v_b\, \vec{u_z} = -\lambda_e\, \vec{v_b}$$

$$\boxed{\lambda_e = \frac{(B\, l)^2}{R_S}}$$

Oui : la force de Laplace s'oppose au mouvement (frottement électromagnétique), conformément à la loi de modération de Lenz.

### Q9
> [!INDICATION]
> Bilan statique sur la masse : poids et action du ressort (amortisseur et capteur nuls au repos) ; relier l'allongement $L_0 - L_v$ aux positions $z_0$ et $z_v$ repérées depuis le socle.

#### Solution
Au repos, le poids $-Mg\,\vec{u}_z$ et la traction du ressort $k(L_0-L_v)\,\vec{u}_z$ s'exercent sur $M$. Les forces de l'amortisseur et du capteur sont nulles. La projection du théorème de la résultante statique sur $\vec{u}_z$ donne

$$-Mg+k(L_0-L_v)=0.$$

La figure 5 donne $L_0=h-z_0$ et $L_v=h-z_v$, donc $L_0-L_v=z_v-z_0$.

$$\boxed{k\,(z_v-z_0)=Mg}$$

On en déduit $z_0=z_v-Mg/k$.

> [!METHODE]
> Cette relation d'équilibre statique sert à éliminer la longueur à vide dans le bilan dynamique (Q11) : c'est le poids qui « pré-tend » le ressort.

### Q10
> [!INDICATION]
> Dans le référentiel galiléen $R$, la position de $M$ est la somme de la position du socle et de la position relative ; dériver deux fois.

#### Solution
La cote de $M$ par rapport au socle est $z(t)=h-L(t)$. Son déplacement par rapport à l'équilibre est donc $d_z(t)=z(t)-z_0=L_0-L(t)$. Dans le référentiel galiléen $R$, la cote de $M$ est $Z_s(t)+z(t)$. On en déduit

$$\boxed{\vec{a}(M/R)=\big(\ddot Z_s+\ddot d_z\big)\,\vec{u}_z=\big(\ddot Z_s-\ddot L\big)\,\vec{u}_z}.$$

> [!PIEGE]
> Le référentiel du socle n'est plus galiléen pendant le séisme : le PFD s'écrit dans $R$, d'où le terme d'entraînement $\ddot{Z_s}$.

### Q11
> [!INDICATION]
> PFD dans le référentiel galiléen $R$ sur la masse soumise au poids, au ressort, à l'amortisseur et au capteur ; utiliser Q9 pour simplifier.

#### Solution
Les projections des forces sur $\vec{u}_z$ sont $-Mg$ pour le poids et $k(L-L_v)$ pour le ressort.

L'amortisseur et le capteur exercent respectivement $-\lambda_m\dot d_z$ et $-\lambda_e\dot d_z$, car la vitesse relative est $\dot d_z$.

Le principe fondamental de la dynamique dans $R$ donne

$$M(\ddot Z_s+\ddot d_z)=-Mg+k(L-L_v)-(\lambda_e+\lambda_m)\dot d_z.$$

Avec $L-L_v=(L_0-L_v)-d_z$ et $k(L_0-L_v)=Mg$ (Q9), le poids se compense avec la partie statique de la force du ressort.

$$\boxed{M\ddot d_z+(\lambda_e+\lambda_m)\dot d_z+k d_z=-M\ddot Z_s}$$

### Q12
> [!INDICATION]
> Passer en Laplace avec les conditions d'Heaviside. Diviser par $k$ et identifier les coefficients du dénominateur canonique.

#### Solution
Avec des conditions initiales nulles, la transformation de Q11 donne

$$H(p) = \frac{D_Z(p)}{Z_S(p)} = \frac{-M p^2}{M p^2 + (\lambda_e + \lambda_m)p + k}$$

On divise par $k$ et on identifie les coefficients des termes en $p$ et en $p^2$.

$$\boxed{H(p) = \frac{-\dfrac{p^2}{\omega_0^2}}{1 + \dfrac{2\xi}{\omega_0}\,p + \dfrac{p^2}{\omega_0^2}}}$$

$$\boxed{\omega_0 = \sqrt{\frac{k}{M}}}$$

$$\boxed{\xi = \frac{\lambda_e + \lambda_m}{2\sqrt{k M}}}$$

> [!METHODE]
> Le numérateur en $-p^2$ est caractéristique d'un **passe-haut** : dériver deux fois l'entrée dans le domaine temporel correspond à multiplier par $p^2$ en Laplace.

### Q13
> [!INDICATION]
> Passer $p = j\omega$ et poser $r = \omega/\omega_0$ ; calculer module et argument du quotient ; distinguer $r < 1$, $r = 1$ et $r > 1$.

#### Solution
Pour $r=\omega/\omega_0>0$, on remplace $p$ par $j\omega$ dans la fonction de transfert de Q12.

$$H(j\omega)=\frac{r^2}{1-r^2+2j\xi r}$$

$$|H(j\omega)| = \frac{r^2}{\sqrt{(1 - r^2)^2 + (2\xi r)^2}}$$

- $r \ll 1$ : $|H| \approx r^2$ (pente $+40$ dB/décade), $\arg H \approx 0$ ;
- $r = 1$ : $|H| = \dfrac{1}{2\xi}$, $\arg H = -\dfrac{\pi}{2}$ ;
- $r \gg 1$ : $|H| \to 1$ (0 dB), $\arg H \to -\pi$.

À $r=0$, le gain est nul et la phase n'est pas définie. Pour $0<r<1$, la partie réelle du dénominateur est positive.

$$\arg H(j\omega) = -\arctan\frac{2\xi r}{1 - r^2}$$

Pour $r > 1$ :

$$\arg H(j\omega) = -\pi + \arctan\frac{2\xi r}{r^2 - 1}$$

### Q14
> [!INDICATION]
> En régime sinusoïdal forcé permanent, la sortie a la même pulsation que l'entrée ; amplitude = entrée $\times |H(j\omega)|$, phase = entrée $+ \arg H(j\omega)$.

#### Solution
Le module de $H(j\omega)$ multiplie l'amplitude $Z_s$ et son argument donne le déphasage. Avec Q13, on obtient

$$\boxed{d_z(t) = Z_s\, \frac{r^2}{\sqrt{(1-r^2)^2 + (2\xi r)^2}}\, \cos\big(\omega t + \arg H(j\omega)\big)}$$

### Q15
> [!INDICATION]
> Comparer les asymptotes de gain et de phase aux limites trouvées en Q13. Examiner ensuite les courbes au voisinage de $r=1$.

#### Solution
La figure 6 correspond au diagramme de Bode du passe-haut du second ordre avec une pente asymptotique de $+40$ dB/décade à basse fréquence, un plateau à 0 dB à haute fréquence et un pic de résonance légèrement au-dessus de $\omega_0$ pour $\xi = 0{,}1$.

La phase passe de $0$ à $-180^\circ$ et vaut $-90^\circ$ à $\omega_0$.

À basse fréquence la masse suit le sol ($d_z \to 0$). À haute fréquence l'inertie rend la masse quasi immobile dans $R$ et $d_z \approx -Z_s(t)$ ($|H| \to 1$). Le modèle proposé rend bien compte de ces deux régimes.

### Q16
> [!INDICATION]
> Dans quelle zone du diagramme de Bode le gain est-il voisin de 0 dB ? Y placer toute la bande du tableau 1.

#### Solution
La bande doit se situer sur le plateau de haute fréquence. Pour les amortissements de la figure 6, il faut donc

$$\boxed{\omega_0 \ll \omega_{min} = 2\pi f_{min} \approx 0{,}63\ \mathrm{rad\cdot s^{-1}}}$$

**Interprétation** : sur toute la bande, la masse reste quasi immobile dans le référentiel galiléen ; $d_z(t)\simeq -Z_s(t)$ restitue alors l'amplitude des déplacements du sol.

### Q17
> [!INDICATION]
> Distinguer un échelon d'accélération et un échelon de déplacement. Pour lequel la fonction de transfert a-t-elle un numérateur constant ? Comparer ensuite la fréquence minimale à mesurer au début du plateau sur la figure 6.

#### Solution
Pour un **échelon d'accélération du sol**, la Q11 donne un second ordre de numérateur constant. À $\omega_0$ fixée, le régime le plus rapide sans dépassement est le régime critique

$$\boxed{\xi=1}.$$

En effet, pour $0<\xi<1$, la réponse oscille autour de sa valeur finale. Pour $\xi\geq 1$, le pôle le plus lent vaut $-\omega_0/(\xi+\sqrt{\xi^2-1})$. Sa valeur absolue est maximale pour $\xi=1$.

L'énoncé ne précise pas la nature de l'échelon. Pour un **échelon unité de déplacement** appliqué à $H$, on obtient

$$D_Z(p)=-\frac{p}{p^2+2\xi\omega_0p+\omega_0^2}.$$

Pour $\xi>0$, les pôles sont à partie réelle strictement négative. La réponse tend vers zéro et le théorème de la valeur initiale donne $d_z(0^+)=\lim_{p\to+\infty}pD_Z(p)=-1$. Or, par définition de la transformée de Laplace,

$$\int_0^{+\infty} d_z(t)\,dt=D_Z(0)=0.$$

La réponse prend donc aussi des valeurs positives. **Aucun amortissement ne permet alors de revenir à zéro sans le franchir.**

Pour $\xi=1$, la figure 6 situe le début du plateau à 0 dB vers $r\simeq 10$. En effet, $|H|=r^2/(1+r^2)$ vaut alors $100/101$. Le rapport $r$ est minimal à la fréquence la plus basse à mesurer. On obtient ainsi une **borne supérieure** sur $\omega_0$, sans minimum imposé par la bande.

$$\boxed{\omega_0\lesssim\frac{2\pi f_{\min}}{10}\simeq 0{,}063\ \mathrm{rad\cdot s^{-1}}}$$

À titre d'exemple, si l'on tolère 1 % d'écart sur l'amplitude, $|H|\geq 0{,}99$ équivaut à $r\geq \sqrt{99}$, en accord avec cette lecture. Le tableau 1 ne fixe pas de tolérance.

### Q18
> [!INDICATION]
> Calculer $f_0 = \omega_0/(2\pi)$ ; évaluer $r$ à 0,1 Hz et $|H|$ ; conclure sur la bande mesurable et l'exigence du tableau 1.

#### Solution
$f_0 = \dfrac{0{,}1}{2\pi} \approx 0{,}016$ Hz et $\xi = \dfrac{\sqrt{2}}{2} \approx 0{,}707$. À $f = 0{,}1$ Hz : $r = 2\pi \approx 6{,}28$.

$$|H|=\frac{r^2}{\sqrt{1+r^4}}=\frac{1}{\sqrt{1+r^{-4}}}.$$

Ce module croît avec $r$. À $r=2\pi$, il vaut déjà environ $0{,}9997$. L'écart en amplitude reste donc inférieur à $0{,}04\,\%$ jusqu'à 100 Hz.

**L'exigence du tableau 1 est vérifiée en amplitude sur toute la bande de 0,1 à 100 Hz**, dans l'approximation du capteur instantané admise en Q7.

#### Compléments de cours — Partie I (capteur électromagnétique et sismomètre)

**Conversion électromécanique d'un capteur de vitesse.** Dans la géométrie de la figure 4, la bobine subit la force de Laplace $\vec{F}_{Lap}=-Bli\,\vec{u}_z$ et le mouvement induit la f.e.m. $e=Bl\,v_b$. Les puissances vérifient $e\,i=-\vec{F}_{Lap}\cdot\vec{v_b}$.

Lorsque $R_S\gg 2\pi L f_{\max}$, le courant $i\simeq Bl\,v_b/R_S$ développe en retour une force $-\lambda_e\vec{v_b}$ avec $\lambda_e=(Bl)^2/R_S$. La mesure amortit donc le mouvement de la bobine.

**Oscillateur amorti et forme canonique.** Pour $M\ddot{z}+\lambda\dot{z}+kz=F_{ext}$, la division par $M$ donne

$$\ddot{z}+2\xi\omega_0\dot{z}+\omega_0^2 z=\frac{F_{ext}}{M}$$

avec $\omega_0 = \sqrt{k/M}$ et $\xi = \lambda/(2\sqrt{kM})$. En Laplace, sous les conditions d'Heaviside, on retrouve

$$Z(p)=\frac{F(p)}{M(p^2+2\xi\omega_0p+\omega_0^2)}.$$

**Sismomètre passe-haut du 2nd ordre.** L'équation du mouvement relatif $d_z$ fait apparaître $-M\ddot Z_s$ au second membre. Le dénominateur est celui de l'oscillateur et le numérateur en $-p^2$ donne le caractère passe-haut.

$$H(p)=\frac{D_Z(p)}{Z_S(p)}=\frac{-p^2}{p^2+2\xi\omega_0p+\omega_0^2}$$

En régime harmonique, avec $r=\omega/\omega_0$, on a $|H|=r^2/\sqrt{(1-r^2)^2+(2\xi r)^2}$ et $\arg H=-\arg(1-r^2+2j\xi r)$.

- Pour $r\ll 1$, la masse suit le sol et le gain vaut environ $r^2$.
- À $r=1$, la phase vaut $-90^\circ$ et le module $1/(2\xi)$. Cette pulsation ne correspond pas en général à un maximum du gain.
- Pour $r\gg 1$, la masse est quasi immobile dans $R$. On a $d_z(t)\simeq -Z_s(t)$, un gain voisin de 1 et une phase proche de $-180^\circ$.

**Règle de conception**. Pour mesurer fidèlement les amplitudes sur $[f_{\min},f_{\max}]$, choisir $\omega_0\ll 2\pi f_{\min}$, typiquement $\omega_0\lesssim 2\pi f_{\min}/10$ pour $\xi=1$.

## Partie II — Localisation du séisme

Cette partie passe de la géométrie des cercles (Q19–Q20) au système linéaire (Q21–Q22), puis à l'étude de sa sensibilité (conditionnement, Q23) et à la résolution avec de nombreuses stations (pseudo-inverse, Q24).

**Rappels de cours** : équation d'un cercle ; rang d'une matrice = nombre maximal de lignes indépendantes ; conditionnement de la matrice carrée inversible $A'$ donné par $\kappa(A') = \lVert A' \rVert \lVert (A')^{-1} \rVert \geq 1$ (il majore l'amplification relative des erreurs : $\dfrac{\lVert \delta X \rVert}{\lVert X \rVert} \leq \kappa(A')\, \dfrac{\lVert \delta R \rVert}{\lVert R \rVert}$).

Pour un système surdéterminé $AX = R$ ($m > n$, rang $n$), la solution des moindres carrés est $X = A^+ R$ avec $A^+ = ({}^t\!A A)^{-1}\,{}^t\!A$.

### Q19
> [!INDICATION]
> Pour un point courant $(x,y)$, écrire le carré de sa distance à chaque station.

#### Solution
Pour la station $i$, le cercle est l'ensemble des points $(x,y)$ situés à la distance mesurée $r_i$ de $(x_i,y_i)$. Avec les incertitudes de mesure, les trois cercles ne passent pas nécessairement par un même point.

$$\boxed{(x-x_i)^2+(y-y_i)^2=r_i^2\quad (i\in\{1,2,3\})}$$

### Q20
> [!INDICATION]
> Développer chaque équation de cercle, puis soustraire membre à membre : que deviennent les termes en $x^2 + y^2$ ?

#### Solution
Forme développée : $x^2 + y^2 - 2x_i x - 2y_i y + x_i^2 + y_i^2 - r_i^2 = 0$. La différence (cercle 1) − (cercle 2) élimine $x^2 + y^2$ :

$$\boxed{2(x_2 - x_1)\,x + 2(y_2 - y_1)\,y = (x_2^2 + y_2^2 - r_2^2) - (x_1^2 + y_1^2 - r_1^2)}$$

Sur la figure 8a, les tirets donnent $(x_1,y_1,r_1)=(2,5,5)$ et le trait mixte $(x_2,y_2,r_2)=(5,10,4)$. Les deux équations développées sont donc

$$\begin{aligned}
C_1 &\colon x^2+y^2-4x-10y+4=0,\\
C_2 &\colon x^2+y^2-10x-20y+109=0.
\end{aligned}$$

En soustrayant la seconde à la première, on trouve

$$\boxed{d_{12}\colon 6x+10y=105}.$$

> [!METHODE]
> La droite obtenue est l'axe radical des deux cercles. Elle passe par leurs points d'intersection éventuels. Elle passe par l'épicentre si les deux distances sont exactes.

### Q21
> [!INDICATION]
> Écrire chaque droite sous la forme $a\,x+b\,y=c$ (Q20). Empiler les trois lignes de coefficients et les trois seconds membres dans le même ordre.

#### Solution
Dans l'ordre $d_{12}$, $d_{13}$, $d_{23}$, on obtient les trois équations suivantes du système $AX=R$.

$$2(x_2-x_1)\,x + 2(y_2-y_1)\,y = (x_2^2+y_2^2-r_2^2)-(x_1^2+y_1^2-r_1^2)$$

$$2(x_3-x_1)\,x + 2(y_3-y_1)\,y = (x_3^2+y_3^2-r_3^2)-(x_1^2+y_1^2-r_1^2)$$

$$2(x_3-x_2)\,x + 2(y_3-y_2)\,y = (x_3^2+y_3^2-r_3^2)-(x_2^2+y_2^2-r_2^2)$$

$$
A = \begin{pmatrix}
2(x_2-x_1) & 2(y_2-y_1) \\
2(x_3-x_1) & 2(y_3-y_1) \\
2(x_3-x_2) & 2(y_3-y_2)
\end{pmatrix}
$$

$$
X = \begin{pmatrix} x \\ y \end{pmatrix}
$$

$$
R = \begin{pmatrix}
(x_2^2+y_2^2-r_2^2)-(x_1^2+y_1^2-r_1^2) \\
(x_3^2+y_3^2-r_3^2)-(x_1^2+y_1^2-r_1^2) \\
(x_3^2+y_3^2-r_3^2)-(x_2^2+y_2^2-r_2^2)
\end{pmatrix}
$$

### Q22
> [!INDICATION]
> Chercher une relation entre les trois lignes du système, second membre compris. Vérifier ensuite sur la figure 8 que les deux directions retenues sont indépendantes.

#### Solution
Dans le système augmenté $(A\mid R)$, la troisième ligne est la différence de la deuxième et de la première. Elle est donc redondante. D'après la figure 8a, la station 3 est en $(10,6)$. Le déterminant formé par les deux premières lignes de $A$ vaut

$$\begin{vmatrix}6&10\\16&2\end{vmatrix}=12-160=-148\ne 0.$$

Les deux premières lignes sont donc indépendantes, ce qui traduit le non-alignement des trois stations.

Ainsi $\boxed{\mathrm{rang}(A)=2}$. On conserve les équations de $d_{12}$ et $d_{13}$ pour former $A'X=R'$ avec

$$
A' = \begin{pmatrix}
2(x_2-x_1) & 2(y_2-y_1) \\
2(x_3-x_1) & 2(y_3-y_1)
\end{pmatrix}
$$

$$
R' = \begin{pmatrix}
(x_2^2+y_2^2-r_2^2)-(x_1^2+y_1^2-r_1^2) \\
(x_3^2+y_3^2-r_3^2)-(x_1^2+y_1^2-r_1^2)
\end{pmatrix}
$$

### Q23
> [!INDICATION]
> Choisir une perturbation du second membre proportionnelle à $R$. Quelle est alors l'erreur relative sur $X$ ?

#### Solution
On utilise la majoration annoncée par le sujet pour $R\ne 0$. Il faut en général lire une inégalité à la place de l'égalité imprimée,

$$\frac{\|\delta X\|}{\|X\|}\leq\kappa(A')\frac{\|\delta R\|}{\|R\|},$$

où $\kappa(A')=\|A'\|\,\|(A')^{-1}\|$.

Prenons $\delta R=\varepsilon R$ avec $\varepsilon>0$. Comme $A'$ est inversible, $A'\delta X=\varepsilon A'X$ entraîne $\delta X=\varepsilon X$.

Les deux erreurs relatives valent donc $\varepsilon$, d'où $\varepsilon\leq\kappa(A')\varepsilon$.

Ainsi $\kappa(A')\geq 1$. Les valeurs négatives sont exclues. Parmi les valeurs proposées, **1, 1 000 et 10 000 sont plausibles** pour un conditionnement. La plus petite donne la meilleure garantie sur l'erreur relative.

$$\boxed{\kappa=1\ \text{est optimal}}$$

Un grand conditionnement indique qu'une forte amplification des erreurs est possible. Elle dépend de la perturbation du second membre $R$.

### Q24
> [!INDICATION]
> Que représente chaque ligne de $A$ ? Utiliser la formule du sujet et examiner la position du résidu par rapport aux colonnes de $A$.

#### Solution
Pour chacune des $m$ paires de stations retenues, on forme une ligne de $A$ et la composante correspondante de $R$ comme en Q21. Si ces paires comprennent deux directions non parallèles, $A$ est de rang 2. Pour tout vecteur $U\ne 0$, on a alors

$$ {}^t U\,{}^t A A U=\|AU\|_2^2>0.$$

La matrice $\!{}^t A A$ est donc inversible. La formule du sujet donne les coordonnées estimées de l'épicentre

$$\boxed{\widehat X=A^+R=({}^t A A)^{-1}\,{}^t A R}.$$

Lorsque les mesures sont incompatibles, on minimise la **norme du résidu**. En effet, $\!{}^t A(A\widehat X-R)=0$, donc $A\widehat X-R$ est orthogonal aux colonnes de $A$. Pour tout $X$, le théorème de Pythagore donne

$$\|AX-R\|_2^2=\|A\widehat X-R\|_2^2+\|A(X-\widehat X)\|_2^2.$$

Le minimum est atteint uniquement pour $X=\widehat X$, puisque $A$ est de rang 2.

#### Compléments de cours — Partie II (trilatération et moindres carrés)

**Du cercle à la droite.** $(x-x_i)^2 + (y-y_i)^2 = r_i^2$ se développe en $x^2+y^2 - 2x_i x - 2y_i y + x_i^2+y_i^2 - r_i^2 = 0$. La différence de deux telles équations élimine $x^2+y^2$ : on obtient une **équation linéaire** en $(x, y)$, l'axe radical $d_{ij}$. Avec trois stations non alignées, les deux premières lignes sont indépendantes. La troisième est leur différence. Le système $AX=R$ est donc de **rang 2** et deux équations suffisent.

**Conditionnement.** $\kappa(A') = \lVert A' \rVert \lVert (A')^{-1} \rVert \geq 1$ majore l'amplification des erreurs : $\dfrac{\lVert \delta X \rVert}{\lVert X \rVert} \leq \kappa(A')\dfrac{\lVert \delta R \rVert}{\lVert R \rVert}$. Le minimum est atteint pour $\kappa=1$. Des stations presque alignées peuvent donner un mauvais conditionnement. Si elles sont exactement alignées, $A'$ n'est plus inversible.

**Pseudo-inverse et moindres carrés.** Si $A$ est $m \times n$ de rang $n$ avec $m > n$, ${}^t\!A A$ est inversible et $A^+ = ({}^t\!A A)^{-1}\,{}^t\!A$.

Le vecteur $X = A^+ R$ minimise $\lVert AX - R \rVert^2$ (solution unique des moindres carrés). Avec des centaines de stations (séisme du 11 mars 2011, figure 7), c'est la méthode de localisation proposée dans le sujet.

## Partie III — Propagation d'un tsunami

Cette partie établit l'équation de propagation d'une onde de surface en **eau peu profonde** (Q26–Q31), discute la dispersion et l'amplification côtière (Q32–Q33), puis calcule le temps de propagation par intégration numérique (Q34–Q36).

**Rappels de cours** : équation linéarisée (1) fournie par l'énoncé $\dfrac{\partial \vec{v}}{\partial t} = -\dfrac{1}{\rho}\overrightarrow{\mathrm{grad}}\,P + \vec{g}$ ; incompressibilité $\operatorname{div}\,\vec{v} = 0$ ; équation de d'Alembert $\dfrac{\partial^2 u}{\partial t^2} = c^2 \dfrac{\partial^2 u}{\partial x^2}$, non dispersive (toutes les fréquences à la même vitesse $c$) ; méthode des rectangles pour $\int f(x)\,dx$.

Données : $g \simeq 10\ \mathrm{m\cdot s^{-2}}$, $\rho = 1{,}0\cdot 10^3\ \mathrm{kg\cdot m^{-3}}$, $\lambda_T \simeq 100$ km, $T_T \simeq 30$ min en haute mer.

### Q25
> [!INDICATION]
> Comparer l'amplitude $\zeta_{\max}$ et la longueur d'onde $\lambda_T$ en haute mer. Quelle pente et quelle durée de variation un observateur à bord d'un navire peut-il percevoir ?

#### Solution
En haute mer, quelques décimètres d'amplitude pour une longueur d'onde $\lambda_T\simeq 100\ \mathrm{km}$ donnent une pente caractéristique très faible, de l'ordre de $\zeta_{\max}/\lambda_T\sim 10^{-6}$ à $10^{-5}$. Le niveau varie en outre très lentement, sur une période d'environ 30 min. **Une telle déformation est difficile à détecter visuellement** depuis un navire.

### Q26
> [!INDICATION]
> Quelles translations et réflexions la géométrie de l'onde permet-elle de considérer ?

#### Solution
L'invariance par translation suivant $Oy$ exclut toute dépendance en $y$. La symétrie par rapport au plan $(xOz)$ impose alors $v_y=0$. On obtient

$$\boxed{\vec{v} = v_x(x, z, t)\,\vec{u_x} + v_z(x, z, t)\,\vec{u_z}}$$

### Q27
> [!INDICATION]
> Comparer la hauteur et la largeur des trajectoires de la figure 11c, puis les largeurs à différentes profondeurs.

#### Solution
Sur la figure 11c, les ellipses sont très aplaties. La vitesse verticale est donc négligeable devant la vitesse horizontale. L'incompressibilité donne $\partial_x v_x+\partial_z v_z=0$. Comme les variations se font sur les échelles $\lambda$ horizontalement et $h$ verticalement, le rapport des amplitudes des vitesses est de l'ordre de $h/\lambda\ll 1$.

De plus, les ellipses ont pratiquement la même largeur à toutes les profondeurs. Pour l'onde sinusoïdale, à même période et à même abscisse, cela conduit à modéliser le mouvement horizontal comme uniforme sur la hauteur d'eau. On retient donc

$$\boxed{\vec{v} \simeq v_x(x, t)\,\vec{u_x}}$$

### Q28
> [!INDICATION]
> Projeter l'équation (1) avec $\vec{v} \simeq v_x(x,t)\vec{u_x}$ et $\vec{g} = -g\vec{u_z}$ sur $x$ puis sur $z$.

#### Solution
Avec l'approximation de Q27 et $\vec{g}=-g\vec{u}_z$, l'accélération dans (1) se réduit à $(\partial_t v_x)\vec{u}_x$. La projection selon $x$ donne

$$\frac{\partial v_x}{\partial t} = -\frac{1}{\rho}\frac{\partial P}{\partial x}$$

Selon $z$ :

$$0 = -\frac{1}{\rho}\frac{\partial P}{\partial z} - g$$

$$\boxed{\frac{\partial P}{\partial z} = -\rho g}$$

### Q29
> [!INDICATION]
> Intégrer $\partial P/\partial z = -\rho g$ à $x, t$ fixés ; déterminer la fonction d'intégration par continuité de la pression à la surface libre $z = h + \zeta$, où $P = P_0$.

#### Solution
$P(x, z, t) = -\rho g z + f(x, t)$ et, à la surface libre, $P_0 = -\rho g (h + \zeta) + f(x,t)$ donne $f(x,t) = P_0 + \rho g (h + \zeta(x,t))$ :

$$\boxed{P(x, z, t) = P_0 + \rho g\,\big(h + \zeta(x, t) - z\big)}$$

> [!METHODE]
> En eau peu profonde, la pression reste **hydrostatique** à chaque instant : c'est l'hypothèse fondamentale qui fait apparaître $\partial P/\partial x = \rho g\, \partial\zeta/\partial x$.

### Q30
> [!INDICATION]
> Comparer les débits aux deux faces de la tranche entre $x$ et $x+dx$. Comment relier leur différence à la variation du niveau de l'eau ? À quel moment peut-on linéariser ?

#### Solution
Le débit volumique par unité de largeur à l'abscisse $x$ est $q(x,t)=[h+\zeta(x,t)]v_x(x,t)$. La masse entrant algébriquement par les deux faces verticales s'écrit, au premier ordre en $dx$ et $dt$,

$$\begin{aligned}
\delta m_e &\simeq \rho L_y\,[q(x,t)-q(x+dx,t)]\,dt\\
&\simeq -\rho L_y\,\partial_x q\,dx\,dt.
\end{aligned}$$

Cette masse correspond à la variation du volume d'eau dans la tranche multipliée par $\rho$,

$$\delta m_e\simeq \rho L_y\,dx\,\partial_t\zeta\,dt.$$

En identifiant, on obtient $\partial_t\zeta=-\partial_x[(h+\zeta)v_x]$. À profondeur $h$ constante, pour $|\zeta|\ll h$ et une faible vitesse, le produit $\zeta v_x$ est du second ordre en perturbations. On le néglige, d'où

$$\boxed{\frac{\partial \zeta}{\partial t} \simeq -h\, \frac{\partial v_x}{\partial x}}$$

### Q31
> [!INDICATION]
> Dériver l'équation de continuité (Q30) par rapport à $t$ ; éliminer $\partial v_x/\partial t$ grâce à la projection sur $x$ de (1) et à l'expression de $P$ (Q29) ; reconnaître l'équation obtenue.

#### Solution
$\dfrac{\partial v_x}{\partial t} = -\dfrac{1}{\rho}\dfrac{\partial P}{\partial x} = -g\dfrac{\partial\zeta}{\partial x}$, donc :

$$\frac{\partial^2 \zeta}{\partial t^2} = -h\frac{\partial}{\partial x}\left(\frac{\partial v_x}{\partial t}\right) = g h\, \frac{\partial^2 \zeta}{\partial x^2}$$

$$\boxed{\frac{\partial^2 \zeta}{\partial t^2} - c^2 \frac{\partial^2 \zeta}{\partial x^2} = 0}$$

La célérité est $c=\sqrt{gh}$.

C'est l'**équation de d'Alembert**.

### Q32
> [!INDICATION]
> La célérité $c = \sqrt{gh}$ dépend-elle de la fréquence quand $h$ est constante ? Rappel : un milieu est dispersif si la vitesse de phase dépend de la fréquence.

#### Solution
Non : $c = \sqrt{gh}$ est indépendante de $\omega$ (et de $\lambda$) lorsque $h$ est constante ; toutes les composantes de Fourier ont la même vitesse de phase $c_p = c$.

$$\boxed{\text{Non dispersif lorsque } h \text{ est constante.}}$$

### Q33
> [!INDICATION]
> Comparer le domaine en abscisse des figures 12 et 14 au profil de profondeur de la figure 13. Suivre la hauteur, la largeur et la distance parcourue par le pic entre deux instants.

#### Solution
- **Amplitude près des côtes.** La figure 13 montre que la profondeur diminue fortement au-delà de 4 000 km. Pour voir cette zone, il faut consulter la figure 12. L'amplitude y passe d'environ 0,25 m au large à plus de 10 m pour le dernier pic. La simulation rend bien compte de l'amplification.
- **Célérité.** Sur la figure 12, les positions successives sont séparées d'une heure. L'écart entre deux pics passe d'environ 800 km au large à moins de 100 km pour les deux derniers. La diminution de la vitesse est cohérente avec $c=\sqrt{gh}$.
- **Non-dispersion.** La figure 14 se limite aux 2 000 premiers kilomètres, où $h\simeq 5\ \mathrm{km}$. Les trois pics ont même hauteur et même largeur. Ils se déplacent d'environ 660 km en 3 000 s, soit à $220\ \mathrm{m\cdot s^{-1}}$, en accord avec $\sqrt{gh}$. Cette translation sans étalement est compatible avec Q32.

### Q34
> [!INDICATION]
> Exprimer la durée nécessaire pour parcourir un élément de longueur $dx$ à la célérité locale.

#### Solution
En prenant localement $c(x)=\sqrt{g h(x)}$, le trajet de $x$ à $x+dx$ dure $dt=dx/c(x)$. On additionne ces durées entre l'épicentre et le point d'abscisse $d$.

$$\boxed{\tau_p = \int_0^d \frac{dx}{\sqrt{g\, h(x)}}}$$

### Q35
> [!INDICATION]
> Boucler sur les intervalles $[M_i, M_{i+1}]$ ; méthode des rectangles à gauche ($c$ évaluée en $M_i$) ; convertir km → m et s → h.

#### Solution
Chaque élément de `dist` décrit un tronçon, y compris le dernier. Il y a donc `len(dist)` rectangles à additionner.

```python
def Tpropag(dist):
    g = 10.0                        # intensité de la pesanteur, en m/s^2
    tau = 0.0                       # temps de propagation, en secondes
    for i in range(len(dist)):
        dx = dist[i][0] * 1e3       # distance Mi Mi+1, convertie de km en m
        h = dist[i][1]              # profondeur de l'eau en Mi, en m
        tau += dx / (g * h) ** 0.5  # rectangle à gauche : c(xi) = sqrt(g*h(xi))
    return tau / 3600.0             # conversion du résultat en heures
```

> [!PIEGE]
> Multiplier les distances en kilomètres par 1 000 pour obtenir des mètres. Diviser ensuite la durée en secondes par 3 600 pour l'exprimer en heures. Si l'on omet les deux conversions, la valeur renvoyée est 3,6 fois trop grande.

### Q36
> [!INDICATION]
> Écrire la condition d'erreur relative en prenant $\tau_{\text{réel}}$ pour référence. Sur la figure 15, distinguer le début de la montée de la première crête.

#### Solution
En exprimant les durées en heures, le critère est $\lvert 7{,}66-\tau_{\text{réel}}\rvert\leq 0{,}01\,\tau_{\text{réel}}$. Il équivaut à

$$\boxed{\frac{7{,}66}{1{,}01}\leq\tau_{\text{réel}}\leq\frac{7{,}66}{0{,}99}}.$$

Les bornes sont environ 7,584 h et 7,737 h. Sur la figure 15, on repère l'arrivée par le **début de la première montée franche**, vers 7,6 h. L'écart vaut alors $0{,}06\ \mathrm{h}$, soit environ $0{,}79\,\%$ du temps mesuré.

**Le résultat est acceptable à 1 % près avec cette lecture.** Le choix du repère compte à cette précision. Le premier maximum, vers 7,75 h, se situe déjà au-delà de l'intervalle.

### Q37
> [!INDICATION]
> Reprendre la chaîne complète : détection par les sismomètres (ondes rapides), localisation, confirmation par les bouées DART, estimation du temps d'arrivée ; quel préavis pour les côtes ?

#### Solution
**Oui, si le délai disponible est suffisant.** Les sismomètres détectent le séisme et permettent de localiser son épicentre. Les bouées DART confirment la propagation du tsunami et permettent d'affiner la prévision d'arrivée sur les côtes.

Les 7,7 h de Q36 correspondent au trajet jusqu'à la bouée 51407. Pour une côte donnée, le préavis dépend de la durée du trajet jusqu'à cette côte et du temps déjà écoulé lors de la diffusion de l'alerte. Il peut atteindre plusieurs heures au loin et être très court près de l'épicentre.

#### Compléments de cours — Partie III (ondes de surface en eau peu profonde)

**Hypothèse d'eau peu profonde.** Si $h/\lambda \ll 1$, les trajectoires des particules s'aplatissent et $\vec{v} \simeq v_x(x,t)\vec{u_x}$ : l'écoulement est quasi horizontal. L'incompressibilité donne alors $\partial v_x/\partial x + \partial v_z/\partial z = 0$ avec $v_z \sim (h/\lambda) v_x$.

La projection verticale de l'équation linéarisée (1) redonne la loi hydrostatique instantanée $P = P_0 + \rho g (h + \zeta - z)$, d'où $\partial P/\partial x = \rho g\, \partial\zeta/\partial x$.

À profondeur constante, le bilan de masse sur une tranche (équation de continuité linéarisée) $\partial\zeta/\partial t = -h\,\partial v_x/\partial x$ et la projection horizontale $\partial v_x/\partial t = -g\,\partial\zeta/\partial x$ se combinent en l'équation de d'Alembert :

$$\frac{\partial^2 \zeta}{\partial t^2} = g h\, \frac{\partial^2 \zeta}{\partial x^2}$$

La célérité est $c=\sqrt{gh}$.

**Non-dispersion et amplification côtière.** Tant que $h$ est constante, $c$ ne dépend pas de la fréquence. Le paquet conserve sa forme sur la figure 14.

Quand $h$ varie lentement avec $x$, on applique localement $c(x) = \sqrt{g h(x)}$. Le temps de propagation $\tau_p = \int_0^d dx/\sqrt{g h(x)}$ se calcule numériquement par la méthode des rectangles (fonction `Tpropag`).

Vers la côte, $c$ et $\lambda = cT$ diminuent à période fixée. La figure 12 montre le resserrement et l'amplification du paquet.

## Bilan

**Méthodes à retenir** :

- **Capteur électromagnétique de vitesse (Q2–Q8)**. Les relations $\vec{F}_{Lap}=-Bli\,\vec{u}_z$ et $e=Bl\,v_b$ donnent $ei=-\vec{F}_{Lap}\cdot\vec{v_b}$. Pour $R_S\gg 2\pi L f_{\max}$, la mesure est quasi instantanée et le coefficient de frottement électrique vaut $\lambda_e=(Bl)^2/R_S$.
- **Sismomètre (Q9–Q18)**. Le déplacement relatif vérifie $M\ddot d_z+(\lambda_e+\lambda_m)\dot d_z+k d_z=-M\ddot Z_s$. La fonction $H(p)$ est un **passe-haut** du second ordre, avec $\omega_0=\sqrt{k/M}$ et $\xi=(\lambda_e+\lambda_m)/(2\sqrt{kM})$.
  Le module $|H(j\omega)|=r^2/\sqrt{(1-r^2)^2+(2\xi r)^2}$ tend vers 1 à haute fréquence. Avec $\xi=\sqrt{2}/2$ et $\omega_0=0{,}1\ \mathrm{rad\cdot s^{-1}}$, l'exigence en amplitude est vérifiée de 0,1 à 100 Hz.
- **Localisation** : différence des équations de deux cercles pour obtenir leur axe radical ; système 3×2 de rang 2 pour trois stations non alignées ; $\kappa \geq 1$, optimal à 1 ; nombreuses stations → pseudo-inverse $A^+ = ({}^t\!A A)^{-1}\,{}^t\!A$, moindres carrés $X = A^+ R$ (Q19–Q24).
- **Tsunami** : eau peu profonde → $P = P_0 + \rho g(h+\zeta-z)$, continuité $\partial\zeta/\partial t = -h\partial v_x/\partial x$, d'Alembert avec $c = \sqrt{gh}$, non dispersif si $h$ cste ; $\tau_p = \int dx/\sqrt{gh(x)}$ par rectangles (Python) ; amplification côtière visible sur la figure 12 ; alerte possible avec plusieurs heures de préavis pour les côtes éloignées (Q25–Q37).

**Pré-requis à revoir** : force de Laplace et loi de Faraday (électromagnétisme), oscillateur harmonique amorti et forme canonique, transformée de Laplace et passe-haut du 2nd ordre, rang et orthogonalité en algèbre linéaire, projection de l'équation fournie et bilan de masse en mécanique des fluides, méthode des rectangles en intégration numérique.

**Questions classiques transposables à d'autres sujets** : Q6–Q8 (capteur de vitesse à bobine, condition sur $R_S$), Q12–Q14 (forme canonique et réponse harmonique d'un passe-haut), Q16–Q17 (choix de $\omega_0$ et $\xi$ pour une bande passante), Q20–Q22 (droite radicale, rang), Q23 (conditionnement), Q24 (moindres carrés), Q30–Q31 (équation de d'Alembert en eau peu profonde), Q35 (intégration numérique d'un temps de trajet).
