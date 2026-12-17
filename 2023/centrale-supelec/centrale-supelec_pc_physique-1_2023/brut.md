# Centrale-Supélec PC — Physique 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f92d8c1fd0585d0678c8a98a8d8510f2e13c4ee2#diff-ffe12ad27098902726b173b0f4da4a8cf8bb57525d3b469389bbfa3fe12e669b) |

## Présentation du sujet

L'épreuve dure 4 h, calculatrice autorisée. La partie I détermine le gain de puissance associé à un casque profilé à partir d'essais en roue libre, puis estime l'effet du positionnement GPS sur ces essais. La partie II relie la traînée au décollement de la couche limite sur le dos du cycliste et évalue l'intérêt d'un casque qui y réinjecte de l'air.

## Partie I — Une première évolution de la forme du casque : du casque classique vers le casque profilé en goutte d’eau

### I.A — Évaluation du gain en puissance par une approche empirique

**I.A.1) Étude de la phase de démarrage**

### Q1
#### Solution

Pour une vitesse relative air-cycliste $U$ et une longueur caractéristique $L$, le rapport des termes d'inertie et de viscosité est

$$\boxed{Re=\frac{\rho UL}{\eta}}$$

En air calme, à $40\,\mathrm{km\,h^{-1}}$, on a $U=11{,}1\,\mathrm{m\,s^{-1}}$. En prenant $L\sim1\,\mathrm m$ pour le cycliste, on trouve $Re\simeq7{,}6\times10^5$. **La traînée quadratique est compatible avec la plage indiquée** à cette vitesse.

### Q2
#### Solution

L'axe $x$ est orienté vers le bas de la pente. L'accélération normale est nulle, donc $N=mg\cos\alpha$. La projection du principe fondamental de la dynamique le long de la route donne

$$m\dot v=mg\sin\alpha-\mu_r mg\cos\alpha-\tfrac12\rho SC_x v^2.$$

Ainsi $\dot v+av^2=b$, avec $v(0)=0$ et

$$\begin{aligned}
a&=\frac{\rho SC_x}{2m}\simeq2{,}30\times10^{-3}\,\mathrm{m^{-1}},\\
b&=g(\sin\alpha-\mu_r\cos\alpha)\simeq0{,}916\,\mathrm{m\,s^{-2}}.
\end{aligned}$$

### Q3
#### Solution

À l'équilibre, $av_{\rm lim}^2=b$. La pente vérifie $\tan\alpha>\mu_r$, donc la racine positive convient :

$$\boxed{v_{\rm lim}=\sqrt{\frac{K}{SC_x}}}$$

$$\boxed{K=\frac{2mg}{\rho}(\sin\alpha-\mu_r\cos\alpha)}$$

### Q4
#### Solution

Avec $K\simeq119{,}6\,\mathrm{m^4\,s^{-2}}$ et $SC_x=0{,}30\,\mathrm{m^2}$,

$$\boxed{v_{\rm lim}\simeq20\,\mathrm{m\,s^{-1}}\simeq72\,\mathrm{km\,h^{-1}}}$$

C'est une vitesse élevée mais plausible dans une descente rectiligne à 10 %. À cette vitesse, la composante motrice du poids équilibre les deux résistances.

### Q5
#### Solution

Les lignes 8–9 définissent le second membre $g(u)=b-au^2$ avec des coefficients arrondis. La ligne 10 construit le tableau des **temps**. La ligne 11 appelle `r` avec la vitesse initiale nulle. La ligne 4 initialise la liste des vitesses ; les lignes 5–6 la prolongent selon

$$V_{i+1}=V_i+(t_{i+1}-t_i)g(V_i).$$

C'est la **méthode d'Euler explicite**. La liste est renvoyée ligne 7 puis tracée en fonction du temps aux lignes 12–13.

### Q6
#### Solution

Les arguments de `linspace` sont le temps initial, le temps final en secondes et le nombre $n$ de points, bornes incluses. Le pas vaut $(t_f-t_i)/(n-1)$.

| Courbe | Pas | Interprétation |
|---|---:|---|
| 1 | $0{,}120\,\mathrm s$ | Montée bien résolue, puis plateau voisin de $20\,\mathrm{m\,s^{-1}}$. |
| 2 | $13{,}3\,\mathrm s$ | Transitoire trop grossièrement discrétisé ; un léger dépassement du plateau est numérique. |
| 3 | $0{,}0120\,\mathrm s$ | Pas fin, mais la simulation s'arrête à $12\,\mathrm s$, pendant la montée. |
| 4 | $33{,}3\,\mathrm s$ | Oscillations non physiques, avec des valeurs négatives : le régime limite est numériquement instable. |

En effet, au voisinage du plateau, un petit écart est multiplié à chaque pas $h$ par $1-2ahv_{\rm lim}$ au premier ordre. Ce facteur est de module supérieur à 1 pour la courbe 4.

### Q7
#### Solution

La vitesse limite n'est atteinte qu'asymptotiquement. Prenons comme critère $v\geq0{,}99v_{\rm lim}$.

Sur la courbe 1 de la figure 5, on lit environ $14{,}5\,\mathrm{m\,s^{-1}}$ à $20\,\mathrm s$ et $19\,\mathrm{m\,s^{-1}}$ à $40\,\mathrm s$. Le seuil de $19{,}8\,\mathrm{m\,s^{-1}}$ est franchi vers $58\,\mathrm s$.

La distance est **l'aire sous la courbe** jusqu'à ce temps. Trois trapèzes, entre les instants 0, 20, 40 et 58 s, donnent environ $0{,}83\,\mathrm{km}$. La même méthode sur le maillage fin donne

$$\boxed{L_{\rm RP}\simeq8{,}5\times10^2\,\mathrm m,\quad\text{soit de l'ordre du kilomètre}.}$$

### Q8
#### Solution

Sur la discrétisation fine, on cumule les aires jusqu'au premier point ayant atteint le seuil choisi :

```python
def distance_rp(t, v, vlim, fraction=0.99):
    distance = 0.0
    for i in range(1, len(t)):
        distance += 0.5 * (v[i-1] + v[i]) * (t[i] - t[i-1])
        if v[i] >= fraction * vlim:
            return distance
    raise ValueError("Seuil non atteint sur cet intervalle")
```

Pour la courbe 1, l'appel est `distance_rp(x, y, 20.0)`, en mètres.

**I.A.2) Étude du régime permanent dans la descente de Laffrey**

**a) Résultats expérimentaux**

### Q9
#### Solution

Pour chaque essai, $v_i=L'/t_i$, avec $L'=5000\,\mathrm m$. Pour $n=10$ et les temps du casque classique :

$$\begin{aligned}
\bar v_c&=\frac1n\sum_i v_i\simeq18{,}526\,\mathrm{m\,s^{-1}},\\
s_c&=\sqrt{\frac{\sum_i(v_i-\bar v_c)^2}{n-1}}\simeq0{,}114\,\mathrm{m\,s^{-1}}.
\end{aligned}$$

L'incertitude-type de répétabilité **sur la moyenne** est

$$\boxed{u(\bar v_c)=s_c/\sqrt n\simeq0{,}036\,\mathrm{m\,s^{-1}}.}$$

### Q10
#### Solution

Les vitesses moyennes diffèrent d'environ $0{,}72\,\mathrm{m\,s^{-1}}$. Les histogrammes simulent la dispersion des **essais individuels**, d'écarts-types voisins de $0{,}11$ et $0{,}13\,\mathrm{m\,s^{-1}}$ ; les deux distributions ne se recouvrent pratiquement pas. L'incertitude-type sur la différence de deux moyennes indépendantes est encore plus faible, environ $0{,}055\,\mathrm{m\,s^{-1}}$. **La répétabilité permet donc de distinguer les configurations**, sous réserve de maîtriser les autres conditions expérimentales.

### Q11
#### Solution

Pour chaque vitesse tirée, on calcule la surface de traînée $A=K/v^2$. L'écart-type des surfaces, et non l'écart-type divisé par $\sqrt N$, estime l'incertitude propagée.

```python
import numpy as np

def MonteCarlo2(vitesseMoyenne, incertitudeType, N, K):
    rng = np.random.default_rng()
    v = rng.normal(vitesseMoyenne, incertitudeType, N)
    A = K / v**2
    return np.mean(A), np.std(A, ddof=1)
```

**Réserve numérique :** avec le $K$ de Q3 et les vitesses mesurées, on attend des valeurs centrales proches de $0{,}349$ et $0{,}323\,\mathrm{m^2}$, différentes du tableau 2. Pour Q13 on utilise le tableau, comme demandé.

**b) Exploitation des résultats de l’expérience**

### Q12
#### Solution

La puissance d'une force sur le point matériel vaut $\vec F\cdot\vec v$. En descente :

$$\begin{aligned}
\mathcal P_P&=mgv\sin\alpha,\\
\mathcal P_N&=0,\\
\mathcal P_r&=-\mu_r mgv\cos\alpha,\\
\mathcal P_T&=-\tfrac12\rho SC_x v^3.
\end{aligned}$$

Il n'y a pas de pédalage. La somme de ces puissances est nulle en régime permanent.

### Q13
#### Solution

À même vitesse, la puissance résistante économisée est positive si $A_c>A_p$, où $A=SC_x$. En traitant $\rho$ et $v$ comme fixés et les deux surfaces du tableau 2 comme indépendantes :

$$\begin{aligned}
\Delta\mathcal P&=\tfrac12\rho v^3(A_c-A_p),\\
u(\Delta\mathcal P)&=\tfrac12\rho v^3\sqrt{u(A_c)^2+u(A_p)^2}.
\end{aligned}$$

Avec $v=54{,}5/3{,}6\,\mathrm{m\,s^{-1}}$ et $A_c-A_p=0{,}0114\,\mathrm{m^2}$,

$$\boxed{\Delta\mathcal P=(24\pm11)\,\mathrm W\quad\text{(incertitude-type)}.}$$

Le gain estimé représente environ 3,7 % de la puissance aérodynamique avec casque classique ; son incertitude relative reste importante.

### I.B — Détermination de la précision du repérage par GPS

### Q14
#### Solution

On néglige la partie magnétique de la force de Lorentz. Pour le mouvement oscillant des électrons, $i\omega m_e\underline{\vec V}=-e\underline{\vec E}$. Les cations étant fixes, $\underline{\vec j}=-ne\underline{\vec V}$. Il vient

$$\boxed{\sigma=-i\varepsilon_0\frac{\omega_p^2}{\omega}}$$

avec

$$\boxed{\omega_p=\sqrt{\frac{ne^2}{m_e\varepsilon_0}}.}$$

### Q15
#### Solution

Le champ est transverse et de divergence nulle. Le rotationnel de Maxwell-Faraday, puis Maxwell-Ampère, donnent

$$\partial_z^2 E_x=\frac{1}{c^2}\partial_t^2 E_x+\mu_0\partial_t j_x.$$

Or l'équation du mouvement électronique impose $\partial_t j_x=\varepsilon_0\omega_p^2 E_x$. Ainsi

$$\boxed{\partial_t^2 E_x-c^2\partial_z^2 E_x+\omega_p^2E_x=0.}$$

### Q16
#### Solution

La substitution de $\exp(i(\omega t+kz))$ donne

$$\boxed{k^2=\frac{\omega^2-\omega_p^2}{c^2}.}$$

Pour $\omega>\omega_p$, $k$ est réel : l'onde se propage sans atténuation dans ce modèle sans collisions. C'est le **domaine de transparence**. Pour $\omega<\omega_p$, $k$ est imaginaire pur et l'onde est évanescente. La pulsation $\omega_p$ est la coupure.

### Q17
#### Solution

Avec les données du plasma, $\omega_p\simeq5{,}6\times10^7\,\mathrm{rad\,s^{-1}}$, soit $\nu_p=\omega_p/(2\pi)\simeq8{,}9\,\mathrm{MHz}$. Les deux fréquences, $1575{,}4$ et $1227{,}6\,\mathrm{MHz}$, sont **très supérieures à la fréquence de coupure**.

### Q18
#### Solution

Pour $k>0$, la phase constante se déplace vers les $z$ décroissants. La norme de la vitesse de phase est

$$\boxed{V_\varphi=\frac{\omega}{k}=\frac{c}{\sqrt{1-\omega_p^2/\omega^2}}.}$$

### Q19
#### Solution

La vitesse de groupe est la vitesse de déplacement de l'enveloppe d'un paquet d'ondes à bande étroite. En dérivant la relation de dispersion, on obtient $\mathrm d\omega/\mathrm dk=c^2k/\omega$. La norme vaut alors

$$\boxed{V_g=c\sqrt{1-\omega_p^2/\omega^2}.}$$

L'enveloppe se déplace également vers le capteur, donc vers $-z$.

### Q20
#### Solution

Allure des deux branches propagatives en coordonnées réduites.

```text
V/c
  ^
  |       :\  V_phi/c
  |       : \
  |       :  \____
  |       :       \___________________
1 | - - - : - - - - - - - - - - - - - -
  |       :      _____________________
  |       :   __/  V_g/c
  |       : _/
  |       :/
0 +-------o-----------------------------> omega/omega_p
  0       1
```

À droite de la coupure $\omega_p$, $V_\varphi$ décroît depuis $+\infty$ et $V_g$ croît depuis 0.

La droite d'ordonnée réduite 1 est asymptote aux deux branches, et $V_\varphi V_g=c^2$. Aux fréquences GPS, les deux vitesses sont proches de $c$, mais **le paquet subit un retard** puisque $V_g<c$.

### Q21
#### Solution

Maxwell-Faraday s'écrit $ik\vec e_z\times\underline{\vec E}=-i\omega\underline{\vec B}$. Ainsi

$$\boxed{\underline{\vec B}=-\frac{k}{\omega}E_0 e^{i(\omega t+kz)}\vec e_y.}$$

Le rapport des normes des forces magnétique et électrique est au plus de l'ordre de $VB/E=V/V_\varphi$. Or $V\ll c\leq V_\varphi$ : **la force magnétique est négligeable**.

### Q22
#### Solution

Au zénith, le paquet parcourt $d=720\,\mathrm{km}$ dans le plasma. Par rapport au vide, son retard est $d/V_g-d/c$. Au premier ordre en $\omega_p^2/\omega^2$ :

$$\boxed{\tau_{\text{zénith}}\simeq\frac{d}{2c}\frac{\omega_p^2}{\omega^2}.}$$

### Q23
#### Solution

À l'horizon, le rayon est tangent à la Terre au capteur. En ramenant la base de la couche au sol comme demandé, la distance $\ell$ dans le plasma vérifie $R_T^2+\ell^2=(R_T+d)^2$. Ainsi

$$\boxed{\tau_{\rm horizon}\simeq\frac{\sqrt{2R_Td+d^2}}{2c}\frac{\omega_p^2}{\omega^2}.}$$

La distance est $\ell\simeq3120\,\mathrm{km}$. Le retard est maximal sur ce trajet pour la fréquence la plus basse, $\nu_2$ :

$$\boxed{\tau_{\max}\simeq2{,}8\times10^{-7}\,\mathrm s.}$$

### Q24
#### Solution

Pour une distance géométrique $R$, le temps de vol est $R/c+\tau$ si l'on ne considère que le retard ionosphérique. Le récepteur utilisant $c$ en déduit $R+c\tau$ : **le rayon de la sphère de localisation est surestimé de $c\tau$**. L'intersection des sphères est donc déplacée.

### Q25
#### Solution

Le maximum du DOP se lit vers 11 h sur la figure 8 et vaut $G\simeq1{,}10$. Le décalage maximal au sol est

$$\boxed{B=Gc\tau_{\max}\simeq91\,\mathrm m.}$$

Pour une erreur **signée le long de la route** modélisée par une loi uniforme sur $[-B,B]$, l'incertitude-type vaut $u_x=B/\sqrt3\simeq53\,\mathrm m$. Pour le **module** du décalage modélisé par une loi uniforme sur $[0,B]$, elle vaut $B/(2\sqrt3)\simeq26\,\mathrm m$.

### Q26
#### Solution

Pour deux extrémités du tronçon affectées d'erreurs longitudinales indépendantes de même incertitude-type $u_x$, l'incertitude sur la différence de positions est $\sqrt2\,u_x$. À vitesse constante, cela équivaut à une incertitude $\sqrt2\,u_x/v$ sur la durée du passage. Avec le modèle signé de Q25,

$$\boxed{\frac{u(v)}{v}\simeq\frac{\sqrt2\,u_x}{L'}\simeq1{,}5\,\%.}$$

C'est une estimation haute, de l'ordre du pour cent, contre $s_c/\bar v_c\simeq0{,}62\,\%$ pour la répétabilité d'un essai. **L'effet GPS n'est pas a priori négligeable** à cette échelle, sans nécessairement masquer l'écart d'environ 4 % entre les casques. Un décalage commun aux deux extrémités se compenserait.

## Partie II — Du casque goutte d’eau au casque flux d’air

### II.A — Modélisation du flux d’air autour du cycliste

### Q27
#### Solution

L'irrotationnalité permet d'écrire localement $\vec v_e=\nabla\varphi$. Un potentiel global univoque à l'extérieur du cylindre suppose une circulation nulle autour de celui-ci, comme pour la solution admise dans le sujet. Par incompressibilité, $\nabla\cdot\vec v_e=0$, donc

$$\boxed{\Delta\varphi=0.}$$

### Q28
#### Solution

Loin en amont, $\nabla\varphi=v_0\vec e_x$, donc $\varphi=v_0x+C$. On peut choisir $C=0$. Les équipotentielles sont les **plans $x=\mathrm{constante}$** ; les lignes de courant sont des **droites parallèles à $Ox$**, orthogonales à ces plans.

### Q29
#### Solution

À grande distance, la partie dominante de $\varphi$ est $\gamma r\cos\theta=\gamma x$, dont le gradient est $\gamma\vec e_x$. Le raccord au courant uniforme donne $\boxed{\gamma=v_0}$.

### Q30
#### Solution

En prenant le gradient de $\varphi=v_0(r+a^2/r)\cos\theta$ en coordonnées polaires :

$$\begin{aligned}
v_{er}&=\partial_r\varphi=v_0(1-a^2/r^2)\cos\theta,\\
v_{e\theta}&=\frac1r\partial_\theta\varphi=-v_0(1+a^2/r^2)\sin\theta.
\end{aligned}$$

### Q31
#### Solution

Sur le cylindre, $v_{er}(a,\theta)=0$ : **la paroi est imperméable**. La vitesse tangentielle $v_{e\theta}(a,\theta)=-2v_0\sin\theta$ est permise, car le modèle parfait autorise le glissement. Les points $\theta=0$ et $\theta=\pi$ sont des points d'arrêt.

### Q32
#### Solution

En régime stationnaire, pour un fluide parfait sans force volumique, Navier-Stokes se réduit à $\rho(\vec v_e\cdot\nabla)\vec v_e=-\nabla p_e$. L'irrotationnalité réduit l'accélération convective à $\nabla(v_e^2/2)$. La masse volumique étant uniforme, le gradient de $p_e/\rho+v_e^2/2$ est nul. D'où, **dans tout le domaine fluide**,

$$\boxed{\frac{p_e}{\rho}+\frac{v_e^2}{2}=\frac{p_0}{\rho}+\frac{v_0^2}{2}.}$$

### Q33
#### Solution

Sur la figure 12, les tubes de courant se resserrent du point d'arrêt amont au maître-couple, puis s'élargissent. À débit constant, la vitesse augmente donc, puis diminue. Bernoulli donne sur la surface

$$p_e(a,\theta)=p_0+\tfrac12\rho v_0^2(1-4\sin^2\theta).$$

Sur la moitié amont ($x<0$), la vitesse augmente et **la pression diminue**. Sur la moitié aval ($x>0$), la vitesse diminue et **la pression augmente**. Le minimum de pression sur le cylindre est atteint pour $x=0$.

### II.B — Comportement de la couche limite

**II.B.1) Couche limite le long de la paroi**

### Q34
#### Solution

Posons $u=v_{x'}(y',t)$. Comme $u$ est indépendant de $x'$ et $v_{y'}=0$, l'accélération convective est nulle. Sans gradient de pression ni pesanteur, la projection de Navier-Stokes donne

$$\boxed{\partial_t u=\nu\,\partial_{y'}^2u.}$$

Ainsi $F=\partial_t$, $G=\partial_{y'}^2$ et $D=\nu=\eta/\rho$, **viscosité cinématique** ou diffusivité de quantité de mouvement, en $\mathrm{m^2\,s^{-1}}$.

### Q35
#### Solution

Sur une même distance $\ell$, l'équation de diffusion donne $\tau_{\rm diff}\sim\ell^2/\nu$. Pour une vitesse caractéristique $U$, $\tau_{\rm conv}\sim\ell/U$. Ainsi

$$\boxed{\frac{\tau_{\rm diff}}{\tau_{\rm conv}}\sim\frac{U\ell}{\nu}=Re_\ell.}$$

À grand Reynolds, la convection est plus rapide que la diffusion sur l'échelle considérée. La diffusion peut néanmoins être importante sur une distance transversale bien plus petite.

### Q36
#### Solution

Pendant le temps $L/U$ de parcours longitudinal, la quantité de mouvement diffuse transversalement sur une distance $\delta$ telle que $\delta^2/\nu\sim L/U$. Avec $Re=UL/\nu$,

$$\boxed{\delta\sim\sqrt{\frac{\nu L}{U}}=\frac{L}{\sqrt{Re}}.}$$

### Q37
#### Solution

Pour $L\sim1\,\mathrm m$ et $Re\simeq7{,}6\times10^5$ comme en Q1, $\delta\sim1{,}1\times10^{-3}\,\mathrm m$. **L'épaisseur caractéristique est millimétrique** dans le modèle laminaire.

### Q38
#### Solution

Posons $\epsilon=\delta/L\sim10^{-3}$. L'hypothèse (1) est satisfaite. Avec $v_{y'}=0$ à la paroi, la continuité $\partial_{x'}u+\partial_{y'}v_{y'}=0$ conduit à $|v_{y'}|\sim\epsilon U$ pour une vitesse tangentielle d'échelle $U$. C'est l'hypothèse (2).

Enfin, les rapports des échelles des dérivées longitudinales aux transversales de $u$ sont $\epsilon$ au premier ordre et $\epsilon^2$ au second. On retrouve (3). **Ces estimations concernent une couche attachée.**

**II.B.2) Décollement de la couche limite**

### Q39
#### Solution

À la paroi fixe, $u=v_{y'}=0$, donc les termes convectifs de l'équation stationnaire sont nuls. De plus, $u(x',0)=0$ identiquement, donc sa dérivée seconde longitudinale y est nulle dans les coordonnées locales du modèle. La projection tangentielle donne

$$\boxed{\partial_{x'}p(x',0)=\eta\,\partial_{y'}^2u(x',0).}$$

### Q40
#### Solution

Sur la figure 13, on lit la variation de la longueur des flèches à intervalles égaux de hauteur **tout près de la paroi**. D'après Q39, le gradient de pression a le signe de la courbure de $u(y')$ au mur.

- En $A$, les accroissements diminuent, donc $\partial_{x'}p<0$.
- En $B$, le profil est localement rectiligne à la précision du schéma, donc $\partial_{x'}p\simeq0$.
- En $C$, les accroissements augmentent, donc $\partial_{x'}p>0$.

Au point de décollement $C$, la pente au mur s'annule et $u$ est positif juste au-dessus. Le profil a une courbure positive dans le cas non dégénéré. **Le décollement considéré exige un gradient adverse, $\partial_{x'}p>0$.** Une couche encore attachée peut aussi subir ce gradient.

### Q41
#### Solution

Dans le sens du courant de $M$ vers $N$, la pression extérieure diminue (Q33). Ce gradient favorable ne peut pas provoquer le décollement. De $N$ vers $P$, la pression remonte et son gradient est adverse, également dans la couche limite attachée où $p=p_e$.

**Seule la portion $NP$ présente le gradient adverse nécessaire au décollement.**

### Q42
#### Solution

À abscisse fixée, le déficit de débit massique par unité de largeur est la différence entre $\rho v_e\delta$ et $\rho\int_0^\delta u\,\mathrm dy'$. En l'égalant à $\rho v_e\delta^*$, on obtient

$$\boxed{\delta^*(x')=\int_0^{\delta(x')}\left(1-\frac{u(x',y')}{v_e(x')}\right)\mathrm dy'.}$$

### Q43
#### Solution

En retranchant le déficit au débit parfait,

$$\boxed{D_m(x')=\rho L_t v_e(x')\bigl(\delta(x')-\delta^*(x')\bigr).}$$

Le débit réel est celui d'un écoulement uniforme à $v_e$ sur une **hauteur utile $\delta-\delta^*$**.

### Q44
#### Solution

Notons $s=x'$, $U=v_e$, $h=\delta-\delta^*$ et désignons par une prime la dérivée par rapport à $s$. Par unité de largeur, les flux de masse et de quantité de mouvement par une section droite sont respectivement $q=\rho Uh$ et $j=\rho U^2(h-\theta)$.

En régime stationnaire, le bilan de masse du système fermé donne $\mathrm dm_{e,\rm sup}=\mathrm dm_s-\mathrm dm_e=L_t q'\,\mathrm ds\,\mathrm dt$. Cette masse apporte une quantité de mouvement longitudinale $U\,\mathrm dm_{e,\rm sup}$. La variation de quantité de mouvement du système par unité de temps est donc $L_t(j'-Uq')\,\mathrm ds$.

Les pressions sur les sections droites exercent la force $-L_t(p\delta)'\,\mathrm ds$. Le dessus apporte $+L_t p\delta'\,\mathrm ds$ ; il reste $-L_t\delta p'\,\mathrm ds$. En ajoutant le frottement sur le fond et en divisant par $L_t\,\mathrm ds$, on obtient

$$\boxed{\big[\rho U^2(\delta-\delta^*-\theta)\big]'-U\big[\rho U(\delta-\delta^*)\big]'=-\delta p'-\tau_w.}$$

### Q45
#### Solution

Dans la couche attachée, $p'=p_e'$ est le gradient qui fixe la courbure au mur en Q39. Bernoulli extérieur donne $p'=-\rho UU'$. Le membre de gauche de Q44 se développe en

$$j'-Uq'=\rho UU'(h-2\theta)-\rho U^2\theta'.$$

En l'égalant à $\rho\delta UU'-\tau_w$ et en utilisant $\delta-h=\delta^*$, on obtient l'équation intégrale de von Kármán :

$$\boxed{\frac{\tau_w}{\rho U^2}=\frac{U'}{U}(\delta^*+2\theta)+\theta'.}$$

**Résolution de l'équation de Von Karman**

### Q46
#### Solution

Posons $X=x'/L$. Hors du point d'arrêt, $\tau_w=0$ correspond à $S(\lambda)=0$, soit $\lambda=-0{,}0820$ d'après le tableau 3. Sur le premier intervalle, $\lambda=19\times0{,}0039>0$. Sur le second,

$$\lambda=-0{,}075\left(\frac{49{,}522}{(2-X)^6}-1\right).$$

La solution appartenant à $[0{,}1;1]$ est

$$\boxed{X_{\text{déc}}=2-\left(\frac{49{,}522}{1+0{,}0820/0{,}075}\right)^{1/6}\simeq0{,}306.}$$

La couche décolle donc **dans le premier tiers du dos**, en partant des épaules.

### Q47
#### Solution

Le jet orienté vers l'aval apporte de la **quantité de mouvement longitudinale** au fluide ralenti près du dos. Celui-ci peut remonter plus longtemps le gradient de pression adverse sans refluer. Le décollement est retardé, le sillage de recirculation est moins large et la dissipation associée au sillage diminue, de même que la traînée de pression.

### Q48
#### Solution

Assimilons chaque parcours à un mouvement uniforme sans vent. Pour $D=180\,\mathrm{km}$, les temps sont $t_{16}=16669\,\mathrm s$ et $t_{17}=16133\,\mathrm s$. Les vitesses $U_i=D/t_i$ valent respectivement $10{,}80$ et $11{,}16\,\mathrm{m\,s^{-1}}$. À matériel **2016** inchangé, la puissance aérodynamique supplémentaire serait

$$\boxed{\Delta\mathcal P_T=\tfrac12\rho (SC_x)_{16}(U_{17}^3-U_{16}^3)\simeq20\,\mathrm W.}$$

Si l'on ajoute le roulement sur un parcours assimilé à du plat, $\mu_r mg(U_{17}-U_{16})\simeq1{,}8\,\mathrm W$ supplémentaires portent l'estimation à environ $22\,\mathrm W$. **L'ordre de grandeur est comparable aux $24\,\mathrm W$ de Q13**, à des vitesses et pour des casques différents. Les chronos seuls ne prouvent pas que le gain provient exclusivement du casque.

## Bilan

Le tableau 2 conduit à une économie de $24\pm11\,\mathrm W$ à $54{,}5\,\mathrm{km\,h^{-1}}$ ; la précision GPS peut compter à l'échelle d'un essai. Le modèle de couche limite place le décollement vers $0{,}31L$. L'injection d'air vise à le retarder ; les temps du triathlon suggèrent, sous les hypothèses du calcul, un gain du même ordre de grandeur que celui du premier changement de casque.
