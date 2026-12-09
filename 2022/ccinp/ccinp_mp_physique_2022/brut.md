# CCINP MP — Physique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière MP, session 2022 (épreuve MP5P, durée 4 h, calculatrices autorisées). Le sujet, intitulé « Rayonnement, réaction de rayonnement et décalage de Lamb », comporte **quatre parties et 33 questions**, les données et constantes étant regroupées en début de sujet, et se termine par un document présentant l'expérience historique de Lamb et Retherford (1947) :

- **Partie I — Rayonnement par un dipôle oscillant** (Q1 à Q7) : électromagnétisme — champ lointain d'un dipôle oscillant, vecteur de Poynting, puissance rayonnée, formule de Larmor ;
- **Partie II — Mise en évidence d'une résonance de puissance** (Q8 à Q16) : mécanique et électromagnétisme — force de réaction de rayonnement, oscillateur amorti par rayonnement, modèle de Thomson, régime forcé et résonance de la puissance rayonnée (largeur à mi-hauteur, facteur de qualité) ;
- **Partie III — Étude de la résonance (Informatique Pour Tous)** (Q17 à Q19) : tracé Python de la courbe de résonance, puis recherche des pulsations de coupure par dichotomie et par méthode de Newton ;
- **Partie IV — Déplacement de Lamb des niveaux d'énergie de l'électron dans l'atome d'hydrogène** (Q20 à Q33) : physique quantique semi-classique — fluctuations du vide, déplacement des niveaux ns, structure fine, effet Zeeman, expérience de 1947, bilan énergétique semi-classique du modèle de Bohr.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 5 (coordonnées sphériques, orbitales, schémas de niveaux de Bohr, de Dirac et de Zeeman) sont des images non lisibles. Pour les questions qui s'y appuient (Q28 à Q30), la méthode et la réponse déductible de la physique et des questions précédentes sont données, avec la limite signalée ; aucune valeur graphique n'est inventée.

## Partie I — Rayonnement par un dipôle oscillant

### Q1
#### Solution
« Très éloigné » signifie que la distance $r = OM$ est grande devant la longueur d'onde $\lambda = 2\pi c/\omega$ de l'onde émise (et grande devant la taille $d$ du dipôle) :

$$r \gg \lambda = \frac{2\pi c}{\omega}$$

C'est la **zone de rayonnement** (zone lointaine) : les termes de champ en $1/r^2$ et $1/r^3$ sont négligeables devant le terme en $1/r$, transverse, qui seul transporte de l'énergie à l'infini.

### Q2
#### Solution
La distribution de sources (charge fixe en O, courant élémentaire dirigé selon $\vec{e_z}$) est invariante par toute rotation autour de Oz et par réflexion par rapport à tout plan méridien contenant Oz. Le plan méridien passant par M et Oz est un plan de symétrie des courants : en un point de ce plan, le champ magnétique (grandeur axiale) est perpendiculaire au plan, donc dirigé selon $\vec{e_\varphi}$. On le voit aussi par Biot et Savart, $d\vec{B} \propto \vec{dl}\wedge\vec{r}$ avec $\vec{dl} \parallel \vec{e_z}$ et $\vec{r}$ dans le plan méridien, ce qui donne $\vec{B} \parallel \vec{e_\varphi}$ :

$$\boxed{\vec{B}(M) = B_\varphi\,\vec{e_\varphi}}$$

### Q3
#### Solution
Comme $r$ est très grand, la surface d'onde sphérique ($r = \text{cste}$) est localement assimilable à un plan : en M, $\vec{E}$ et $\vec{B}$ sont tous deux perpendiculaires à la direction de propagation $\vec{e_r}$, perpendiculaires entre eux, en phase, et vérifient $E = cB$ :

$$\frac{E}{B} = \frac{1}{\varepsilon_0\mu_0 c} = c$$

L'onde est donc **localement plane** : c'est localement une onde plane progressive polarisée, se propageant selon $\vec{e_r}$ (avec $\vec{E}\wedge\vec{B}$ dirigé selon $\vec{e_r}$).

### Q4
#### Solution
$$\vec{\Pi} = \frac{1}{\mu_0}\,\vec{E}\wedge\vec{B}$$

avec $\vec{e_\theta}\wedge\vec{e_\varphi} = \vec{e_r}$ :

$$\boxed{\vec{\Pi} = \frac{e^2 d^2\omega^4\sin^2\theta}{16\pi^2\varepsilon_0 c^3 r^2}\cos^2\!\Big(\omega\Big(t-\frac{r}{c}\Big)\Big)\,\vec{e_r}}$$

### Q5
#### Solution
Le flux à travers la sphère de centre O et de rayon $r$ vaut $\Phi = \iint \vec{\Pi}\cdot\vec{e_r}\,r^2\sin\theta\,d\theta\,d\varphi$. Avec $\int_0^\pi \sin^3\theta\,d\theta = \frac{4}{3}$ (donnée) et $\int_0^{2\pi}d\varphi = 2\pi$ :

$$\Phi = \frac{e^2 d^2\omega^4}{16\pi^2\varepsilon_0 c^3}\cos^2\!\Big(\omega\Big(t-\frac{r}{c}\Big)\Big)\times 2\pi\times\frac{4}{3}$$

$$\boxed{\Phi = \frac{e^2 d^2\omega^4}{6\pi\varepsilon_0 c^3}\cos^2\!\Big(\omega\Big(t-\frac{r}{c}\Big)\Big)}$$

### Q6
#### Solution
En moyennant sur une période ($\langle\cos^2\rangle = \frac{1}{2}$), l'énergie moyenne rayonnée par unité de temps par l'électron vaut :

$$\boxed{\langle P\rangle = \frac{e^2 d^2\omega^4}{12\pi\varepsilon_0 c^3}}$$

### Q7
#### Solution
a) La position de l'électron est $z(t) = d\cos(\omega t)$, donc son accélération est $\vec{\gamma} = -d\omega^2\cos(\omega t)\,\vec{e_z}$, d'où $\vec{\gamma}\cdot\vec{\gamma} = d^2\omega^4\cos^2(\omega t)$. La puissance instantanée rayonnée (formule de Larmor) s'écrit :

$$\boxed{P_L = K_e\,\vec{\gamma}\cdot\vec{\gamma}}$$

b) Par identification avec la puissance moyenne de Q6, $\langle P_L\rangle = K_e\frac{d^2\omega^4}{2} = \frac{e^2d^2\omega^4}{12\pi\varepsilon_0c^3}$ :

$$\boxed{K_e = \frac{e^2}{6\pi\varepsilon_0 c^3} \approx 5{,}7\times10^{-54}\ \text{SI}}$$

Dimension : $[K_e] = [P]/[\gamma^2] = (ML^2T^{-3})/(L^2T^{-4}) = MT$, soit une masse fois un temps. **Unité SI : le kg·s.**

## Partie II — Mise en évidence d'une résonance de puissance

### Q8
#### Solution
a) La puissance instantanée associée à la force de réaction de rayonnement est :

$$P_{ray} = \vec{f}_{ray}\cdot\vec{\gamma} = K_e\,\vec{\gamma}\cdot\frac{d\vec{\gamma}}{dt} = \frac{K_e}{2}\frac{d(\vec{\gamma}\cdot\vec{\gamma})}{dt}$$

b) Pour $\vec{OP} = d\cos(\omega t)\,\vec{e_z}$ : $\vec{\gamma} = -d\omega^2\cos(\omega t)\,\vec{e_z}$ et $\frac{d\vec{\gamma}}{dt} = d\omega^3\sin(\omega t)\,\vec{e_z}$, d'où :

$$P_{ray}(t) = -K_e d^2\omega^5\sin(\omega t)\cos(\omega t) = -\frac{K_e d^2\omega^5}{2}\sin(2\omega t)$$

La valeur moyenne sur une période est nulle :

$$\boxed{\langle P_{ray}\rangle = 0}$$

(la réaction de rayonnement restitue en moyenne sur un cycle l'énergie rayonnée : elle ne travaille pas en moyenne sur un mouvement périodique établi).

### Q9
#### Solution
Principe fondamental de la dynamique appliqué à l'électron (charge $-e$, masse $m_e$), soumis à la force de rappel élastique et à la force de réaction de rayonnement, selon Oz :

$$m_e\ddot{z} = -m_e\omega_0^2 z + K_e\dddot{z}$$

$$\boxed{m_e\ddot{z} - K_e\dddot{z} + m_e\omega_0^2 z = 0}$$

### Q10
#### Solution
En injectant $z = e^{i\Omega t}$ ($\ddot{z} = -\Omega^2 z$, $\dddot{z} = -i\Omega^3 z$) dans l'équation de Q9 :

$$-m_e\Omega^2 = -m_e\omega_0^2 - iK_e\Omega^3$$

$$\boxed{\Omega^2 - \omega_0^2 = i\tau\Omega^3 \qquad\text{avec}\qquad \tau = \frac{K_e}{m_e}}$$

En posant $\Omega \simeq \pm\omega_0 + \frac{i}{2\tau_0}$ avec $\tau_0\omega_0 \ll 1$, l'équation est satisfaite à l'ordre 1 en $\tau$ à condition que $\frac{\omega_0}{\tau_0} = \tau\omega_0^3$, c'est-à-dire $\frac{1}{\tau_0} = \tau\omega_0^2$. Les solutions sont donc $\Omega = \pm\omega_0 + \frac{i}{2\tau_0}$ (amortissement, partie imaginaire positive puisque $z \propto e^{i\Omega t}$).

### Q11
#### Solution
$$\boxed{\frac{1}{\tau_0} = \tau\omega_0^2 = \frac{K_e\omega_0^2}{m_e}}$$

$\tau_0 = \dfrac{m_e}{K_e\omega_0^2}$ est le **temps d'amortissement (durée de vie) de l'oscillation libre par rayonnement** : l'amplitude décroît comme $e^{-t/(2\tau_0)}$ (l'énergie comme $e^{-t/\tau_0}$), avec $\tau_0\omega_0 \gg 1$. C'est le temps caractéristique de retour à l'équilibre de l'oscillateur rayonnant.

### Q12
#### Solution
**Théorème de Gauss** : le flux du champ électrostatique à travers une surface fermée $\mathcal{S}$ vaut la charge intérieure divisée par $\varepsilon_0$ :

$$\oiint_{\mathcal{S}} \vec{E}\cdot d\vec{S} = \frac{Q_{int}}{\varepsilon_0}$$

Pour une sphère de centre O et de rayon $r = OP < a_0$, la charge du proton uniformément répartie à l'intérieur vaut $Q_{int} = e\,(r/a_0)^3$. Par symétrie sphérique, $\vec{E} = E(r)\,\vec{e_r}$ :

$$E(r)\,4\pi r^2 = \frac{e r^3}{\varepsilon_0 a_0^3}$$

$$\boxed{\vec{E}(P) = \frac{e}{4\pi\varepsilon_0 a_0^3}\,\vec{OP}}$$

(champ radial, linéaire en $r$, dirigé vers l'extérieur).

### Q13
#### Solution
a) La force sur l'électron (charge $-e$) est $\vec{F} = -e\vec{E} = -\dfrac{e^2}{4\pi\varepsilon_0 a_0^3}\,\vec{OP}$. Par identification avec $\vec{f}_{rappel} = -m_e\omega_0^2\,\vec{OP}$ :

$$\boxed{\omega_0^2 = \frac{e^2}{4\pi\varepsilon_0 m_e a_0^3}}$$

b) Numériquement, avec $\dfrac{e^2}{4\pi\varepsilon_0} = \alpha\hbar c \approx 2{,}30\times10^{-28}$ J·m et $m_e a_0^3 \approx 1{,}35\times10^{-61}$ kg·m³ :

$$\omega_0 \approx 4{,}1\times10^{16}\ \text{rad/s}$$

$$\lambda = \frac{2\pi c}{\omega_0} \approx 4{,}6\times10^{-8}\ \text{m} \approx 46\ \text{nm}$$

(On peut aussi écrire, avec $a_0 = \hbar/(m_ec\alpha)$ et $R_Y = m_ec^2\alpha^2/2$ : $\omega_0 = 2R_Y/\hbar$ et $\lambda = \pi\hbar c/R_Y \approx 45{,}6$ nm.)

**Commentaire** : la longueur d'onde associée tombe dans l'**ultraviolet** (UV lointain). Le modèle de Thomson prévoit une unique résonance dans l'UV, et non les raies visibles de la série de Balmer : le modèle classique de l'atome est insuffisant (il manque la quantification des niveaux).

### Q14
#### Solution
a) Avec le champ extérieur, le PFD selon Oz s'écrit :

$$\boxed{m_e\ddot{z} = -m_e\omega_0^2 z + K_e\dddot{z} - eE_0\cos(\omega t)}$$

b) En notation complexe, $z(t) = \mathrm{Re}(\underline{z}\,e^{i\omega t})$ et $\vec{E}_{ext} = \mathrm{Re}(E_0 e^{i\omega t})\,\vec{e_z}$ :

$$-m_e\omega^2\underline{z} = -m_e\omega_0^2\underline{z} - iK_e\omega^3\underline{z} - eE_0$$

$$\boxed{\underline{z} = -\frac{eE_0/m_e}{(\omega_0^2-\omega^2) + i\tau\omega^3}}$$

L'accélération complexe vaut $\underline{\gamma} = -\omega^2\underline{z}$ :

$$\boxed{\underline{\gamma} = \frac{eE_0\omega^2/m_e}{(\omega_0^2-\omega^2) + i\tau\omega^3}, \qquad \vec{\gamma}(t) = \mathrm{Re}\big(\underline{\gamma}\,e^{i\omega t}\big)}$$

### Q15
#### Solution
a) En régime forcé, $\vec{\gamma}(t) = \mathrm{Re}(\underline{\gamma}e^{i\omega t})$ avec $\langle\vec{\gamma}\cdot\vec{\gamma}\rangle = \frac{1}{2}|\underline{\gamma}|^2$, donc $P = \langle P_L\rangle = \frac{K_e}{2}|\underline{\gamma}|^2$ :

$$\boxed{P(\omega) = \frac{K_e}{2}\left(\frac{eE_0}{m_e}\right)^{2}\frac{\omega^4}{(\omega_0^2-\omega^2)^2 + \tau^2\omega^6}}$$

b) À la résonance $\omega = \omega_0$ :

$$\boxed{P_0 = P(\omega_0) = \frac{K_e e^2 E_0^2}{2m_e^2\tau^2\omega_0^2}}$$

Pour $\omega \ll \omega_0$ : $P \simeq \frac{K_e}{2}\left(\frac{eE_0}{m_e}\right)^{2}\frac{\omega^4}{\omega_0^4}$ (croissance en $\omega^4$, comme une diffusion Rayleigh). Pour $\omega \gg \omega_0$ : $P \simeq \frac{K_e}{2}\left(\frac{eE_0}{m_e}\right)^{2}\frac{1}{\tau^2\omega^2} \to 0$. On a $P(0) = 0$ et $P(\omega\to\infty) = 0$ : il y a bien **résonance aiguë de la puissance en $\omega_0$**.

### Q16
#### Solution
a) Avec $g(\omega) \simeq \left[1 + \left(\dfrac{\omega_0^2-\omega^2}{\tau\omega_0^3}\right)^{2}\right]^{-1}$ au voisinage de $\omega_0$ (résonance étroite, $\tau\omega_0 \ll 1$), le maximum de g est atteint pour $\omega_0^2 - \omega^2 = 0$ :

$$\boxed{\omega_{res} = \omega_0}$$

La mi-hauteur ($g = 1/2$) est atteinte quand $|\omega_0^2-\omega^2| = \tau\omega_0^3$. Avec $\omega \simeq \omega_0$, $\omega_0^2-\omega^2 = (\omega_0-\omega)(\omega_0+\omega) \simeq 2\omega_0(\omega_0-\omega)$, donc $|\omega_0-\omega| = \frac{\tau\omega_0^2}{2}$ :

$$\boxed{\Delta\omega = \omega_2-\omega_1 = \tau\omega_0^2, \qquad Q = \frac{\omega_0}{\Delta\omega} = \frac{1}{\tau\omega_0}}$$

b) Avec $K_e = 5{,}75\times10^{-54}$ SI, $\tau = K_e/m_e \simeq 6{,}3\times10^{-24}$ s. Dans le domaine optique ($\omega_0 \simeq 4{,}0\times10^{15}$ rad/s) :

$$\Delta\omega = \tau\omega_0^2 \approx 1{,}0\times10^{8}\ \text{rad/s} \quad (\Delta f \approx 16\ \text{MHz})$$

$$\boxed{Q = \frac{1}{\tau\omega_0} \approx 4{,}0\times10^{7}}$$

## Partie III — Étude de la résonance (Informatique Pour Tous)

Valeurs de travail : $\tau = 6{,}3\times10^{-24}$ s et $\omega_0 = 4{,}0\times10^{15}$ rad/s.

### Q17
#### Solution
a) `n` est le **nombre de points** de la discrétisation de l'intervalle $[a,b]$ (ici $n = 10\,000$).

b) La fonction est tracée pour $\omega$ dans la fenêtre :

$$\omega \in [a,b] = \left[4\times10^{15}-10^{8},\ 4\times10^{15}+10^{8}\right]\ \text{rad/s}$$

soit une fenêtre de largeur $2\times10^{8}$ rad/s centrée sur $\omega_0$.

c) La bande passante calculée à la Q16b vaut $\Delta\omega \simeq 1{,}0\times10^{8}$ rad/s. Les pulsations de mi-hauteur, $\omega_0 \pm \Delta\omega/2 \approx \omega_0 \pm 5\times10^{7}$ rad/s, sont bien à l'intérieur de la fenêtre (où g vaut encore ≈ 0,2 aux bords). **Oui**, on visualise la largeur à mi-hauteur.

d) `X` contient les $n = 10\,000$ valeurs régulièrement espacées de $\omega$ entre $a$ et $b$ : ce sont les abscisses du tracé, $X[k] = a + (b-a)\dfrac{k}{n-1}$ pour $k = 0,\dots,n-1$.

### Q18
#### Solution
a) La fonction dont on cherche les zéros est $h(\omega) = g(\omega) - \frac{1}{2}$ :

$$\boxed{h(\omega) = \frac{1}{1+\left(\dfrac{\omega_0^2-\omega^2}{\tau\omega_0^3}\right)^{2}} - \frac{1}{2}}$$

Ses deux zéros sont les pulsations de coupure $\omega_1$ et $\omega_2$ (mi-hauteur de la résonance).

b) Ces deux lignes testent le **changement de signe de f sur $[a,b]$** : si $f(a)f(b) > 0$, la fonction continue f ne change pas de signe sur l'intervalle, aucune racine n'est garantie et la dichotomie ne peut pas démarrer ; la fonction renvoie `None`.

c) La boucle s'arrête quand $|v-u| \le 2\varepsilon$ avec $\varepsilon = 10^{6}$ ; le résultat renvoyé $(u+v)/2$ est donc à moins de $\varepsilon$ de la racine :

$$\boxed{\text{précision absolue } \varepsilon = 10^{6}\ \text{rad/s} \quad (\text{précision relative } \approx 2{,}5\times10^{-10})}$$

d) Bande passante :

$$\Delta\omega = \texttt{max} - \texttt{min} = 4000000050781250 - 3999999949218750 = 101562500$$

$$\boxed{\Delta\omega \approx 1{,}016\times10^{8}\ \text{rad/s}, \qquad Q = \frac{\omega_0}{\Delta\omega} \approx \frac{4{,}0\times10^{15}}{1{,}016\times10^{8}} \approx 3{,}9\times10^{7}}$$

(cohérent avec la valeur théorique $\tau\omega_0^2 \approx 1{,}008\times10^{8}$ rad/s de la Q16).

### Q19
#### Solution
a) Le paramètre `d` est la **fonction dérivée** $f'$ de `f` : l'itération de Newton $x_1 = x - f(x)/f'(x)$ exige de passer la dérivée en argument.

b) `expressionA` : le retour de la fonction dérivée de g. Avec $u(x) = \dfrac{\omega_0^2-x^2}{\tau\omega_0^3}$, $g = (1+u^2)^{-1}$ et $g' = -\dfrac{2uu'}{(1+u^2)^2}$ avec $u' = -\dfrac{2x}{\tau\omega_0^3}$ :

```python
def inconnue(x):
    omega_0 = 4*10**15
    tau = 6.3*10**(-24)
    return 4*x*(omega_0**2 - x**2)/((tau*omega_0**3)**2*(1 + ((omega_0**2 - x**2)/(tau*omega_0**3))**2)**2)
```

c) `expressionB` : la mise à jour de l'itérée à chaque tour de boucle :

```python
def methode_newton(f, d, x, epsilon = 10**(6)) : # x : valeur de départ
    dif = 2 * epsilon
    while dif > epsilon :
        x1 = x - f(x) / d(x)
        dif = abs(x1 - x)
        x = x1
    return x
```

## Partie IV — Déplacement de Lamb des niveaux d'énergie de l'électron dans l'atome d'hydrogène

### Q20
#### Solution
Onde plane progressive harmonique se propageant selon $+\vec{e_x}$, polarisée rectilignement selon $\vec{e_z}$ (avec $k = \omega/c$) :

$$\boxed{\vec{E} = E_0\cos(\omega t - kx)\,\vec{e_z}}$$

Le champ magnétique est tel que $\vec{E}\wedge\vec{B}$ soit dirigé selon $\vec{e_x}$ et que $B = E/c$ :

$$\boxed{\vec{B} = -\frac{E_0}{c}\cos(\omega t - kx)\,\vec{e_y}, \qquad B_0 = \frac{E_0}{c}}$$

Densités d'énergie moyennes ($\langle\cos^2\rangle = 1/2$) :

$$\langle u_E\rangle = \frac{\varepsilon_0}{2}\langle E^2\rangle = \frac{\varepsilon_0 E_0^2}{4}$$

$$\langle u_B\rangle = \frac{1}{2\mu_0}\langle B^2\rangle = \frac{E_0^2}{4\mu_0 c^2} = \frac{\varepsilon_0 E_0^2}{4}$$

$$\boxed{\langle u_{em}\rangle = \langle u_E\rangle + \langle u_B\rangle = \frac{\varepsilon_0 E_0^2}{2}}$$

Les contributions électrique et magnétique sont égales.

### Q21
#### Solution
L'énergie électromagnétique moyenne dans la boîte de volume V vaut l'énergie moyenne d'un oscillateur harmonique quantique de pulsation $\omega$, soit $\hbar\omega/2$ (hypothèse de l'énoncé) :

$$\langle u_{em}\rangle V = \frac{\hbar\omega}{2}$$

Avec $\langle u_{em}\rangle = \dfrac{\varepsilon_0}{2}\delta E^2$ (mêmes moyennes qu'en Q20 pour une amplitude $\delta E$) :

$$\frac{\varepsilon_0}{2}\delta E^2 V = \frac{\hbar\omega}{2}$$

$$\boxed{\delta E = \sqrt{\frac{\hbar\omega}{\varepsilon_0 V}}}$$

### Q22
#### Solution
PFD sur l'électron soumis au seul champ électrique fluctuant : $m_e\dfrac{d\vec{v}}{dt} = -e\vec{E}$. En ordre de grandeur, $\dfrac{d}{dt} \sim \omega$ (régime forcé de pulsation $\omega$) :

$$m_e\omega\,\delta v = e\,\delta E$$

$$\boxed{\delta v = \frac{e\,\delta E}{m_e\omega}}$$

Le déplacement moyen d'énergie cinétique vaut alors :

$$\delta E_c = \frac{1}{2}m_e\,\delta v^2 = \frac{e^2\delta E^2}{2m_e\omega^2}$$

$$\boxed{\delta E_c = \frac{e^2\hbar}{2m_e\varepsilon_0 V\omega}}$$

### Q23
#### Solution
En ordre de grandeur, $\gamma \sim \omega\,\delta v$ et $\dfrac{d\gamma}{dt} \sim \omega\gamma$, donc la puissance de réaction de rayonnement vaut :

$$P_{ray} \sim K_e\,\omega\,\gamma^2 \sim K_e\omega^3\delta v^2 = \frac{K_e e^2\hbar\omega^2}{m_e^2\varepsilon_0 V}$$

Avec l'égalité admise $K_e = \dfrac{m_e}{\tau_0\omega^2}$ :

$$P_{ray} \sim \frac{e^2\hbar}{m_e\varepsilon_0 V\tau_0}$$

La durée pendant laquelle cette puissance "équilibre" la fluctuation $\delta E_c$ vaut $\Delta t = \delta E_c/P_{ray}$ :

$$\Delta t = \frac{e^2\hbar}{2m_e\varepsilon_0 V\omega}\times\frac{m_e\varepsilon_0 V\tau_0}{e^2\hbar}$$

$$\boxed{\Delta t = \frac{\tau_0}{2\omega} \ll \tau_0}$$

(car $\omega\tau_0 \gg 1$) : la fluctuation d'énergie cinétique est compensée par le rayonnement sur une durée très inférieure à $\tau_0$, du même ordre que $\tau_0$ à un facteur $2\omega$ près.

### Q24
#### Solution
$$\boxed{\delta E_{c,tot} = \int_{\omega_-}^{\omega_+} \delta E_c(\omega)\,\frac{d\omega}{\omega_+-\omega_-} = \frac{e^2\hbar}{2m_e\varepsilon_0 V(\omega_+-\omega_-)}\int_{\omega_-}^{\omega_+}\frac{d\omega}{\omega}}$$

$$\boxed{\delta E_{c,tot} = \frac{e^2\hbar}{2m_e\varepsilon_0 V(\omega_+-\omega_-)}\ln\frac{\omega_+}{\omega_-}}$$

### Q25
#### Solution
a) Avec $\hbar\omega_- = 20\,R_Y = 20\times\dfrac{m_ec^2\alpha^2}{2} = 10\,m_ec^2\alpha^2$ et $\hbar\omega_+ = m_ec^2$ :

$$\frac{\omega_+}{\omega_-} = \frac{m_ec^2}{10\,m_ec^2\alpha^2} = \frac{1}{10\alpha^2} \approx 1{,}9\times10^{3} \gg 1$$

La coupure haute domine : $\omega_+ - \omega_- \simeq \omega_+$, d'où :

$$\boxed{\delta E_{c,tot} \simeq \frac{e^2\hbar}{2m_e\varepsilon_0 V\omega_+}\ln\frac{1}{10\alpha^2}}$$

b) Avec $V = (4a_0)^3 = 64a_0^3 \approx 9{,}47\times10^{-30}$ m³ et $\omega_+ = m_ec^2/\hbar \approx 7{,}8\times10^{20}$ rad/s, $\ln\frac{1}{10\alpha^2} \approx 7{,}54$ :

$$\delta E_{c,tot} \approx 1{,}7\times10^{-22}\ \text{J}$$

$$\boxed{\delta E_{c,tot} = h\times C \quad\text{avec}\quad C \approx 2{,}6\times10^{11}}$$

La constante peut s'exprimer comme une **fréquence**, en **hertz** : $C \approx 2{,}6\times10^{11}$ Hz $\approx 257$ GHz (soit encore $\delta E_{c,tot} \approx 1{,}1$ meV).

c) La valeur expérimentale pour le niveau 2s est 1 058 MHz $\approx 1{,}06\times10^{9}$ Hz. Le modèle donne $\approx 2{,}6\times10^{11}$ Hz, soit un facteur $\frac{2{,}6\times10^{11}}{1{,}06\times10^{9}} \approx 240$ trop grand. **Commentaire** : le modèle semi-classique est trop grossier (champ fluctuant uniforme dans une boîte, sans densité d'états des modes électromagnétiques, sans pondération par la fonction d'onde de l'électron). Pour l'améliorer : compter la **densité de modes du vide** (nombre de modes par intervalle de fréquence, $\propto \omega^2$), pondérer par $|\psi(0)|^2$ (seuls les états s participent), c'est-à-dire mener le calcul complet d'électrodynamique quantique (calcul de Bethe), qui retrouve bien 1 058 MHz.

### Q26
#### Solution
a) La fluctuation totale s'écrit $\delta E_{tot} = (\text{expression})\times|\psi(r_0=0)|^2$ : elle n'est non nulle que si la probabilité de présence de l'électron au noyau est non nulle. D'après la figure 2, seules les orbitales **ns** ont $|\psi(0)|^2 \neq 0$ (les autres ne sont pas à symétrie sphérique) :

$$\boxed{\text{le déplacement de Lamb ne concerne donc que les niveaux } ns}$$

b) 1 058 MHz correspond à $\Delta E = h\nu = 6{,}62\times10^{-34}\times1{,}058\times10^{9} \approx 7{,}0\times10^{-25}$ J $\approx 4{,}4\times10^{-6}$ eV. La transition de désexcitation 2p→1s vaut $E_2 - E_1 = R_Y\left(1-\frac{1}{4}\right) = 10{,}2$ eV. Rapport :

$$\frac{4{,}4\times10^{-6}\ \text{eV}}{10{,}2\ \text{eV}} \approx 4{,}3\times10^{-7}$$

Le décalage de Lamb vaut environ $10^{-7}$ de l'énergie de la transition 2p→1s : c'est un effet extrêmement fin.

c) Dans le modèle de Bohr, $v_{2s} = \dfrac{\alpha c}{2}$, soit $\dfrac{v}{c} = \dfrac{\alpha}{2} \approx 3{,}6\times10^{-3} \ll 1$ : l'électron du niveau 2s est **non relativiste**. Il faut néanmoins une correction relativiste, car les corrections relativistes et spin-orbite sont d'ordre $\alpha^2$ en relatif, soit $\sim 10^{-4}$ eV — environ mille fois plus grandes que le décalage de Lamb ($\sim 10^{-6}$ eV) : pour discuter finement du niveau 2s, il faut partir de l'équation de Dirac, qui lève la dégénérescence 2s/2p de l'équation de Schrödinger.

d) Raie Lyman-α ($n=2 \to n=1$) : $\Delta E = 10{,}2$ eV.

$$\lambda = \frac{hc}{\Delta E} = \frac{6{,}62\times10^{-34}\times3{,}00\times10^{8}}{10{,}2\times1{,}60\times10^{-19}}$$

$$\boxed{\lambda \approx 1{,}22\times10^{-7}\ \text{m} = 121{,}6\ \text{nm}}$$

Domaine spectral : **ultraviolet** (UV).

### Q27
#### Solution
Avec $\Delta = 4{,}5\times10^{-5}$ eV :

$$\lambda = \frac{hc}{\Delta} = \frac{1{,}986\times10^{-25}}{4{,}5\times10^{-5}\times1{,}60\times10^{-19}}$$

$$\boxed{\lambda \approx 2{,}8\times10^{-2}\ \text{m} \approx 2{,}8\ \text{cm}}$$

Domaine : **micro-ondes** (ondes hertziennes centimétriques ; $\Delta\nu = \Delta/h \approx 10{,}9$ GHz). **Conséquence sur la raie Lyman-α** : la transition 2p→1s est en réalité un **doublet** (2p₁/₂→1s₁/₂ et 2p₃/₂→1s₁/₂), les deux composantes étant séparées d'environ 10,9 GHz ; à résolution usuelle la raie paraît simple (structure fine).

### Q28
#### Solution
Figure 3 (modèle de Bohr ; image non lisible en texte — réponse déductible). Le niveau $n=2$ comporte les deux orbitales dégénérées **2s et 2p** ; la transition $n=2 \to n=1$ (orbitale 1s) est indiquée à 10,2 eV sur la figure, d'où :

$$\boxed{\text{Orbitales } n=2 :\ 2s,\ 2p \qquad \lambda = \frac{hc}{10{,}2\ \text{eV}} \approx 121{,}6\ \text{nm} \qquad \text{Domaine : UV}}$$

### Q29
#### Solution
Figure 4 (niveaux $n=2$ avec équation de Dirac + décalage de Lamb + structure fine ; image non lisible — valeurs déduites de Q26–Q27). Les trois sous-niveaux, du haut vers le bas, sont **2p₃/₂**, **2s₁/₂** (rehaussé par le Lamb shift $\delta E_{tot} \approx h\times1058$ MHz $\approx 4{,}4\ \mu$eV au-dessus de 2p₁/₂) et **2p₁/₂** (2p₃/₂ au-dessus de 2p₁/₂ de $\Delta = 4{,}5\times10^{-5}$ eV). Les « ? » de la figure se remplacent donc par :

- orbitales : **2s₁/₂** et **2p₁/₂** ;
- transition 2s₁/₂ → 2p₁/₂ : $\nu = 1058$ MHz, $\lambda = \dfrac{c}{\nu} \approx 28$ cm, domaine **micro-ondes** ;
- transition 2p₃/₂ → 2p₁/₂ : $\lambda \approx 2{,}8$ cm (Q27), domaine **micro-ondes** ;
- transition 2p₃/₂ → 2s₁/₂ : $\Delta - \delta E_{tot} \approx 4{,}1\times10^{-5}$ eV, $\lambda \approx 3{,}0$ cm, domaine **micro-ondes** ;
- transitions vers 1s₁/₂ (raie Lyman-α) : $\lambda \approx 121{,}6$ nm, domaine **UV**.

### Q30
#### Solution
Schéma de Zeeman (figure 5 image non lisible ; niveaux déduits des données de l'énoncé et des facteurs de Landé usuels). En prenant $E(2p_{1/2}) = 0$, $E(2s_{1/2}) = \delta E_{tot}$ et $E(2p_{3/2}) = \Delta$ :

- 2s₁/₂ → deux sous-niveaux à $\delta E_{tot} \pm \mu_B B_{ext}$ (séparation $2\mu_B B_{ext}$) ;
- 2p₁/₂ → deux sous-niveaux à $\pm\frac{1}{3}\mu_B B_{ext}$ (séparation $\frac{2}{3}\mu_B B_{ext}$) ;
- 2p₃/₂ → quatre sous-niveaux à $\Delta + m_j\frac{4}{3}\mu_B B_{ext}$, soit $\Delta \pm 2\mu_B B_{ext}$ et $\Delta \pm \frac{2}{3}\mu_B B_{ext}$ (séparation adjacente $\frac{4}{3}\mu_B B_{ext}$).

Les deux différences d'énergie en gros pointillés de la figure se lisent sur ce schéma ; par exemple l'écart entre les sous-niveaux supérieurs de 2p₃/₂ ($m_j = +3/2$) et de 2s₁/₂ ($m_j = +1/2$) :

$$\boxed{(\Delta + 2\mu_B B_{ext}) - (\delta E_{tot} + \mu_B B_{ext}) = \Delta - \delta E_{tot} + \mu_B B_{ext}}$$

et l'écart entre les deux sous-niveaux de 2s₁/₂ :

$$\boxed{2\mu_B B_{ext}}$$

### Q31
#### Solution
D'après le document :

- **Pourquoi un champ magnétique ?** Il lève la dégénérescence des sous-niveaux de Zeeman des niveaux 2s₁/₂, 2p₁/₂, 2p₃/₂ ; comme on connaît exactement les déplacements Zeeman (formules de l'effet Zeeman), faire varier B fait coïncider un sous-niveau de 2s₁/₂ avec un sous-niveau de 2p, ce qui permet d'accéder à l'écart 2s–2p, c'est-à-dire au décalage de Lamb.
- **Pourquoi un champ électromagnétique micro-ondes ?** Pour induire les transitions résonantes 2s₁/₂ → 2p₁/₂ et 2p₃/₂ (écart de l'ordre du GHz, domaine micro-ondes). L'état 2s est métastable (transition E1 interdite vers 1s, durée de vie ~0,1 s) ; l'état 2p a une durée de vie ~10⁻⁹ s et se désexcite vers 1s.
- **Paramètres que l'on fait varier** : la fréquence du rayonnement micro-ondes et l'intensité du champ magnétique $B_{ext}$.
- **Pourquoi le détecteur mesure-t-il un courant ?** Seuls les atomes encore dans l'état métastable 2s₁/₂ au niveau de la cible de tungstène peuvent en éjecter des électrons (travail d'extraction) ; les électrons éjectés sont recueillis et forment le courant mesuré. À la résonance, les atomes 2s sont transférés vers les états 2p et se désexcitent avant d'atteindre la cible : le courant **baisse** (variation mesurée de l'ordre de 10⁻¹⁴ A). Le courant mesure donc la population d'atomes métastables 2s₁/₂.

## Partie IV (suite) — Modèle semi-classique de Bohr

### Q32
#### Solution
a) Mouvement circulaire uniforme de rayon $\rho$ : la force électrostatique est centripète, $\dfrac{m_ev^2}{\rho} = \dfrac{e^2}{4\pi\varepsilon_0\rho^2}$, donc $v^2 = \dfrac{e^2}{4\pi\varepsilon_0 m_e\rho}$ et l'accélération (centripète) vaut :

$$\boxed{\lVert\vec{\gamma}\rVert = \frac{v^2}{\rho} = \frac{e^2}{4\pi\varepsilon_0 m_e\rho^2}}$$

b) Énergie potentielle, cinétique et totale :

$$\boxed{E_p = -\frac{e^2}{4\pi\varepsilon_0\rho}, \qquad E_c = \frac{1}{2}m_ev^2 = \frac{e^2}{8\pi\varepsilon_0\rho}, \qquad E = E_c + E_p = -\frac{e^2}{8\pi\varepsilon_0\rho} = \frac{E_p}{2} = -E_c}$$

### Q33
#### Solution
a) Ce bilan exprime la **conservation de l'énergie avec perte par rayonnement** : la dérivée de l'énergie mécanique totale $E(\rho) = -\dfrac{e^2}{8\pi\varepsilon_0\rho}$ égale la puissance cédée au champ rayonné, $-P_L = -K_e\gamma^2$ (l'électron rayonne, perd de l'énergie, et son rayon diminue).

b) Avec $\gamma = \dfrac{e^2}{4\pi\varepsilon_0 m_e\rho^2}$ :

$$\frac{d}{dt}\left(-\frac{e^2}{8\pi\varepsilon_0\rho}\right) = -K_e\left(\frac{e^2}{4\pi\varepsilon_0 m_e\rho^2}\right)^{2}$$

$$\boxed{\rho^2\frac{d\rho}{dt} = -\frac{K_e e^2}{2\pi\varepsilon_0 m_e^2} \quad\text{soit}\quad \frac{d(\rho^3)}{dt} = -\frac{3K_e e^2}{2\pi\varepsilon_0 m_e^2}}$$

c) $\rho^3$ décroît linéairement en fonction du temps ; le temps de retour de $\rho_n = n^2a_0$ à $\rho_{n-1} = (n-1)^2a_0$ vaut :

$$\boxed{\Delta t = \frac{2\pi\varepsilon_0 m_e^2}{3K_e e^2}\left(\rho_n^3 - \rho_{n-1}^3\right) = \frac{2\pi\varepsilon_0 m_e^2 a_0^3}{3K_e e^2}\left(n^6 - (n-1)^6\right)}$$

d) Pour $n = 2$ ($2^6 - 1^6 = 63$), avec $K_e = 5{,}75\times10^{-54}$ SI :

$$\Delta t = 63\times\frac{2\pi\varepsilon_0 m_e^2 a_0^3}{3K_e e^2} \approx 63\times1{,}54\times10^{-11}\ \text{s}$$

$$\boxed{\Delta t \approx 9{,}7\times10^{-10}\ \text{s} \approx 1\ \text{ns}}$$

Cohérent avec la durée de vie de l'ordre de $10^{-9}$ s indiquée dans le document pour l'état 2p.

## Bilan

- **Partie I (dipôle oscillant)** : zone de rayonnement $r \gg \lambda = 2\pi c/\omega$ ; $\vec{B} \parallel \vec{e_\varphi}$ par symétrie méridienne ; onde localement plane avec $E = cB$ ; $\vec{\Pi} = \frac{1}{\mu_0}\vec{E}\wedge\vec{B}$ radial ; flux $\frac{e^2d^2\omega^4}{6\pi\varepsilon_0c^3}\cos^2(\ldots)$ ; puissance moyenne de Larmor $\langle P_L\rangle = K_e\langle\vec{\gamma}\cdot\vec{\gamma}\rangle$ avec $K_e = \frac{e^2}{6\pi\varepsilon_0c^3}$ (unité kg·s).
- **Partie II (réaction de rayonnement et résonance)** : $\vec{f}_{ray} = K_e\frac{d\vec{\gamma}}{dt}$, puissance moyenne nulle en régime libre périodique ; oscillateur amorti par rayonnement : $\Omega^2-\omega_0^2 = i\tau\Omega^3$, $\Omega \simeq \pm\omega_0 + \frac{i}{2\tau_0}$, $\frac{1}{\tau_0} = \tau\omega_0^2$ ; modèle de Thomson : $\omega_0^2 = \frac{e^2}{4\pi\varepsilon_0 m_e a_0^3} = \left(\frac{2R_Y}{\hbar}\right)^2$, résonance UV à ≈ 46 nm ; régime forcé : $\underline{\gamma} = \frac{eE_0\omega^2/m_e}{(\omega_0^2-\omega^2)+i\tau\omega^3}$, $P = \frac{K_e}{2}|\underline{\gamma}|^2$, résonance en $\omega_0$ de largeur $\Delta\omega = \tau\omega_0^2$ et $Q = \frac{1}{\tau\omega_0} \approx 4\times10^{7}$ dans l'optique.
- **Partie III (informatique)** : tracé de g sur $[\omega_0-10^8, \omega_0+10^8]$ avec $n = 10\,000$ points ; dichotomie (test de changement de signe, précision $10^6$ rad/s) donnant $\Delta\omega \approx 1{,}016\times10^{8}$ rad/s et $Q \approx 3{,}9\times10^{7}$ ; méthode de Newton ($d = f'$, mise à jour `x = x1`).
- **Partie IV (Lamb shift)** : fluctuations du vide $\delta E = \sqrt{\hbar\omega/(\varepsilon_0 V)}$, $\delta E_c = \frac{e^2\hbar}{2m_e\varepsilon_0 V\omega}$, compensation par rayonnement en $\Delta t = \frac{\tau_0}{2\omega}$ ; $\delta E_{c,tot} = \frac{e^2\hbar}{2m_e\varepsilon_0 V\omega_+}\ln\frac{1}{10\alpha^2} \approx h\times2{,}6\times10^{11}$ Hz (≈ 240 fois la valeur expérimentale 1 058 MHz du niveau 2s) ; le Lamb shift ne concerne que les niveaux ns ($|\psi(0)|^2 \neq 0$) ; Lyman-α à 121,6 nm (UV), structure fine à 2,8 cm (micro-ondes) ; expérience de 1947 (Zeeman + micro-ondes + détection du courant d'atomes 2s métastables) ; bilan de Bohr : $\frac{d(\rho^3)}{dt} = -\frac{3K_e e^2}{2\pi\varepsilon_0 m_e^2}$, désexcitation 2→1 en ≈ 1 ns.
- **Limites** : figures 1 à 5 non OCRisées (Q28–Q30 traités par les valeurs déductibles du texte et des questions précédentes, limites signalées dans la revue) ; quelques formules de l'extraction textuelle ont été reconstituées quand la physique l'imposait (Q10, Q16a, Q33a).
