# CCINP MP — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/31bbe3e325da0eaa95f9ff45709a56178e586503#diff-6cb3dead30ac5157e070b0016e990298460105c87d0ab8c091f06912e4ea514b) |

## Présentation du sujet

Épreuve MP7SI, mutualisée avec e3a-Polytech, session 2022 : durée 4 heures, calculatrices autorisées. Le sujet (16 pages) et son document réponse (DR1 à DR5 et D6, 4 pages) portent sur l’**Exolift** (Fixator), système autonome d’aide à la montée d’échelle dans un parc éolien : une sangle fixée à l’échelle, un galet motorisé y adhère et entraîne l’ensemble {Exolift + technicien} le long de la sangle.

Quatre parties indépendantes, **42 questions** :

- **Q1 et partie I — fonctionnement général** : chaîne structurelle, loi de commande de vitesse $v(F_m)$ (fonction de Heaviside, figure 5), opération de pesée par diagrammes d’états (figures 6 et 7) ;
- **partie II — chaîne d’information (informatique pour tous)** : étalonnage de l’axe dynamométrique par régression linéaire (numpy), filtrage du signal (moyenne glissante, filtre passe-bas par Euler explicite), exploitation d’une base de données (SQL) ;
- **partie III — chaîne d’énergie** : dynamique de l’ensemble {Exolift + utilisateur} (théorème de la résultante dynamique), modélisation du moteur et du réducteur (Laplace, conditions de Heaviside), fonction de transfert en perturbation, diagrammes de Bode, stabilité ;
- **partie IV — sécurité** : adhérence entre le galet motorisé et la sangle (loi de Coulomb, loi de la sangle sur un cylindre), contre-poids du brin mou, réducteur irréversible.

## Chaîne structurelle de l’Exolift

### Q1
#### Solution
D’après le diagramme de blocs interne (figure 4), la chaîne structurelle complétée du DR1 est :

```text
Chaîne d’énergie
  Alimenter  = batterie 3
      | E  énergie électrique de puissance
  Moduler    = carte de puissance
      | E  énergie électrique modulée
  Convertir  = moteur 4
      | E  énergie mécanique de rotation du moteur
  Adapter    = réducteur 5
      | E  énergie mécanique de rotation du galet
  Agir       = galet motorisé 6
  Exolift à l’arrêt --M--> Agir --M--> Exolift en mouvement

Chaîne d’information
  Acquérir (les trois entrées et les signaux transmis sont des flux I)
    Commande utilisateur  -> interface homme/machine (panneau 2)
    Poids utilisateur     -> axe dynamométrique 7
    Vitesse du moteur 4   -> capteur à effet Hall
  Traiter = carte de commande, qui reçoit ces trois informations
  Carte de commande --I (ordres moteurs)--> carte de puissance
```

## Partie I — Étude du fonctionnement général du système

### Q2
#### Solution
En descente, si l’utilisateur se laisse pendre sans toucher l’échelle, toute sa masse est suspendue à l’Exolift : $F_m = P_u$. Comme $P_u > 0{,}8P_u$, la loi de vitesse de la figure 5 donne :

$$\boxed{v = 0}$$

**L’Exolift s’arrête** tant que l’utilisateur reste entièrement suspendu.

### Q3
#### Solution
Le point B marque la fin de la branche décroissante, juste avant la coupure à $0{,}8P_u$. La vitesse y tend vers $v_{min}$.

- Si l’utilisateur **ralentit**, il se suspend davantage. L’effort dépasse $0{,}8P_u$ et **l’Exolift s’arrête**.
- S’il **accélère**, il soulage l’Exolift. Quand $F_m$ diminue de B vers A, **la vitesse augmente linéairement** jusqu’à $v_{max}$ pour $F_m=0{,}3P_u$. Elle reste maximale jusqu’à $0{,}05P_u$, puis s’annule en dessous de ce seuil.

### Q4
#### Solution
Notons $F_1=0{,}05P_u$, $F_A=0{,}3P_u$ et $F_B=0{,}8P_u$. La pente de AB vaut $-k$ avec

$$k=\frac{v_{max}-v_{min}}{F_B-F_A}
=\frac{v_{max}-v_{min}}{0{,}5P_u}.$$

En partant du terme imposé par l’énoncé, on obtient

$$\boxed{\begin{aligned}
v(F_m)={}&v_{max}\,u(F_m-F_1)\\
&-k(F_m-F_A)\,u(F_m-F_A)\\
&+\big[k(F_m-F_B)-v_{min}\big]\,u(F_m-F_B).
\end{aligned}}$$

La consigne est nulle en dessous de $F_1$, puis égale à $v_{max}$ jusqu’à $F_A$.

De A à B, elle décroît selon $v_{max}-k(F_m-F_A)$. Dès $F_B$, les trois termes se compensent car $k(F_B-F_A)=v_{max}-v_{min}$. Avec $u(0)=1$, la coupure a lieu dès $F_B$ et $v_{min}$ est la limite à gauche en B.

### Q5
#### Solution
À la mise sous tension, ON met `Pmes` à 0. L’entrée dans « attente » remet `défaut` à 0 et les leds 2, 3 et 4 s’allument en vert. Les leds sont monostables. Chaque appui lance trois phases de mesure d’une seconde, puis le résultat s’affiche pendant 3 s (figures 6 et 7).

| $t$ (s) | état actif | leds allumées | Pmes | défaut |
|---|---|---|---|---|
| 0 | attente (ON, suspendu) | 2, 3, 4 vertes | 0 | 0 |
| 1 | mesure, phase 1 (m = 1, BIP) | 2 verte | 0 | 0 |
| 2 | phase 2 (remonté sur l’échelle) | 2, 3 vertes | 0 | 0 |
| 3 | phase 3 | 2, 3, 4 vertes | 0 | 0 |
| 4 | défaut de pesée ($P_u < F_{min}$) | toutes (1 à 5) rouges | 0 | 1 |
| 5 | défaut de pesée | toutes rouges | 0 | 1 |
| 6 | défaut de pesée | toutes rouges | 0 | 1 |
| 7 | attente | 2, 3, 4 vertes | 0 | 0 |
| 8 | mesure, phase 1 (m = 1, BIP) | 2 verte | 0 | 0 |
| 9 | phase 2 | 2, 3 vertes | 0 | 0 |
| 10 | phase 3 | 2, 3, 4 vertes | 0 | 0 |
| 11 | bonne pesée ($P_u$ dans $[F_{min},F_{max}]$) | toutes vertes | 1 | 0 |
| 12 | bonne pesée | toutes vertes | 1 | 0 |
| 13 | bonne pesée | toutes vertes | 1 | 0 |
| 14 | attente | 2, 3, 4 vertes | 1 | 0 |

La première moyenne est trop faible puisque l’utilisateur remonte sur l’échelle à 2 s. Après les 3 s d’affichage en rouge, **l’entrée dans « attente » remet `défaut` à 0 dès 7 s** (figure 6). La seconde mesure est valide, car l’utilisateur reste suspendu de 8 à 11 s. `Pmes` passe alors à 1 et conserve cette valeur au retour en attente à 14 s.

## Partie II — Étude de la chaîne d’information

### Q6
#### Solution
L’écart entre la tension mesurée et la tension modélisée par la droite $u = aP + b$ est :

$$\boxed{\varepsilon_i = u_i - (aP_i + b)}$$

### Q7
#### Solution
```python
SPP = np.dot(P, P)      # S_PP = somme des Pi^2
SPu = np.dot(P, u)      # S_Pu = somme des Pi * ui
```

### Q8
#### Solution
```python
SP = np.sum(P)          # S_P = somme des Pi
Su = np.sum(u)          # S_u = somme des ui
```

### Q9
#### Solution
```python
N = len(P)
a = (N*SPu - SP*Su) / (N*SPP - SP**2)
b = (SP*SPu - Su*SPP) / (SP**2 - N*SPP)
```

### Q10
#### Solution
```python
plt.plot(P, u, 'o')          # points expérimentaux seuls ('o' = sans relier)
x = np.array([0, 600])       # bornes en newtons de la figure 9
plt.plot(x, a*x + b)
plt.xlim(0, 600)
plt.ylim(0, 6)
plt.xlabel('Poids pendu (N)')
plt.ylabel('Tension de sortie (V)')
plt.show()
```

### Q11
#### Solution
Avec $u = [-2,\ 0,\ -1,\ 2{,}5,\ 3]$ et $n = 3$ : pour $i < n-1 = 2$, on moyenne les $i+1$ premières valeurs ; pour $i \ge 2$, on moyenne les 3 dernières.

| $i$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $u_i$ | $-2$ | 0 | $-1$ | $2{,}5$ | 3 |
| $u_i^f$ | $-2$ | $-1$ | $-1$ | $0{,}5$ | $1{,}5$ |

Détail : $u_0^f = -2$ ; $u_1^f = (-2+0)/2 = -1$ ; $u_2^f = (-2+0-1)/3 = -1$ ; $u_3^f = (0-1+2{,}5)/3 = 0{,}5$ ; $u_4^f = (-1+2{,}5+3)/3 = 1{,}5$.

$$\boxed{u^f = [-2,\ -1,\ -1,\ 0{,}5,\ 1{,}5]}$$

### Q12
#### Solution
```python
def filtre_mg(u, n):
    N = len(u)
    uf = np.zeros(N)
    for i in range(N):
        if i < n - 1:
            uf[i] = np.sum(u[:i+1]) / (i+1)      # moyenne des i+1 premières valeurs
        else:
            uf[i] = np.sum(u[i-n+1:i+1]) / n      # moyenne des n dernières valeurs
    return uf
```

### Q13
#### Solution
Quand l’ordre $n$ augmente, la moyenne **atténue le bruit** mais introduit un **retard** et déforme aussi le signal utile. Sur la figure 11, pour $n=1000$, le premier pic est fortement atténué et les oscillations suivantes sont à peine visibles. L’ordre $n=100$ préserve mieux ces variations tout en lissant davantage le bruit que $n=20$.

### Q14
#### Solution
Par Euler explicite, $\dfrac{du^f}{dt}(t_i) \approx \dfrac{u^f_{i+1}-u^f_i}{t_{i+1}-t_i}$. L’équation $\tau\dfrac{du^f}{dt} + u^f = u$ donne :

$$\boxed{u^f_{i+1} = u^f_i + \frac{t_{i+1}-t_i}{\tau}\left(u_i - u^f_i\right)}$$

avec $\tau = \dfrac{1}{2\pi f}$. On propose naturellement $u^f_0 = u_0$ (première mesure).

### Q15
#### Solution
```python
def filtre_pb(u, temps, f):
    N = len(u)
    tau = 1 / (2*np.pi*f)
    uf = np.zeros(N)
    uf[0] = u[0]                                  # initialisation
    for i in range(N-1):
        uf[i+1] = uf[i] + (temps[i+1]-temps[i])/tau * (u[i]-uf[i])   # Euler explicite
    return uf
```

### Q16
#### Solution
La fréquence de coupure règle la constante de temps $\tau = 1/(2\pi f)$. Plus $f$ est **élevée**, plus $\tau$ est petite et plus le signal filtré **ressemble au signal brut** (peu de lissage, le filtre laisse passer les variations rapides : courbe $f = 300$ Hz de la figure 12 proche du brut). Plus $f$ est **faible**, plus le lissage est fort (courbe $f = 20$ Hz très aplatie) mais le retard et la déformation du signal utile augmentent. Même compromis bruit/fidélité que pour la moyenne glissante.

### Q17
#### Solution
Le **filtre passe-bas** effectue un nombre constant d’opérations par échantillon. Son coût temporel est $\Theta(N)$.

La **moyenne glissante de Q12** additionne $\min(i+1,n)$ valeurs à l’indice $i$. Pour $1\le n\le N$, le nombre total de valeurs à sommer est

$$\begin{aligned}
\sum_{i=0}^{N-1}\min(i+1,n)
&=\frac{n(n-1)}{2}+(N-n+1)n\\
&=Nn-\frac{n(n-1)}{2}.
\end{aligned}$$

Son coût est donc $\Theta(Nn)$. **À ordre fixé, les deux méthodes sont linéaires en $N$**, même sans optimisation. Si $n$ est proportionnel à $N$, seule la moyenne directe devient quadratique. Pour $n>N$, elle le reste puisque chaque somme porte sur les $i+1$ premières mesures.

En mettant à jour la somme par ajout de la mesure entrante et retrait de la mesure sortante, on retrouve un coût $\Theta(N)$ quel que soit l’ordre.

### Q18
#### Solution
```sql
SELECT COUNT(*)
FROM etalonnages
WHERE numero_capteur = 3;
```

### Q19
#### Solution
```sql
SELECT e.date, e.R2
FROM etalonnages e
JOIN capteurs c ON e.numero_capteur = c.num
WHERE c.entreprise = 'XXX';
```

### Q20
#### Solution
```sql
SELECT c.entreprise, AVG(e.R2) AS moyenne_R2
FROM capteurs c
JOIN etalonnages e ON e.numero_capteur = c.num
GROUP BY c.entreprise
ORDER BY c.entreprise ASC;
```

## Partie III — Étude de la chaîne d’énergie

### Q21
#### Solution
On isole l’ensemble {Exolift + utilisateur équipé}, de masse $m_e + m_u$, en translation verticale selon $\vec{z}$ à la vitesse $v(t)\vec{z}$.

Les actions extérieures sont : le poids $-(m_e+m_u)g\,\vec{z}$, l’action de la sangle sur l’Exolift $F_{s\to ex}\vec{z}$, et l’action de l’échelle sur l’utilisateur $+F_{u\to ec}\vec{z}$ (l’utilisateur exerce $-F_{u\to ec}\vec{z}$ sur l’échelle). L’effort interne (mousqueton/axe dynamométrique) disparaît. Le **théorème de la résultante dynamique** projeté sur $\vec{z}$ donne :

$$\boxed{(m_e+m_u)\frac{dv(t)}{dt} = F_{s\to ex} + F_{u\to ec} - (m_e+m_u)g}$$

### Q22
#### Solution
En conditions de Heaviside (conditions initiales nulles), les équations du moteur s’écrivent :

$$U_m(p) = (R_m + L_m p)\,I_m(p) + K_e\,\Omega_m(p)$$

$$C_m(p) = K_c\,I_m(p)$$

En éliminant $I_m$, on obtient les deux blocs grisés du DR4.

- Sur la chaîne directe, de $U_m-E$ à $C_m$, le bloc vaut $\boxed{\dfrac{K_c}{R_m+L_m p}}$.
- Sur le retour, de $\Omega_m$ à $E$, le bloc vaut $\boxed{K_e}$. La force contre-électromotrice est soustraite à $U_m$.

### Q23
#### Solution
L’énergie cinétique de l’ensemble {arbre moteur, réducteur, galet} vaut $\frac{1}{2}J_e\,\omega_m^2 = \frac{1}{2}J_m\omega_m^2 + \frac{1}{2}J_r\omega_r^2 + \frac{1}{2}J_g\omega_g^2$, avec $\omega_r = \omega_g = \lambda\omega_m$ (galet directement sur l’arbre de sortie du réducteur). Donc :

$$\boxed{J_e = J_m + (J_r + J_g)\,\lambda^2}$$

Application numérique ($J_g = 62{,}628\ \text{kg·mm}^2 = 62{,}628\times10^{-6}\ \text{kg·m}^2$, $\lambda = 1/30$) :

$$J_e = 1{,}9\times10^{-4} + (1{,}9\times10^{-2} + 62{,}628\times10^{-6})\times\frac{1}{900} \approx 2{,}11\times10^{-4}\ \text{kg·m}^2$$

### Q24
#### Solution
On calcule les puissances des rotations par rapport au châssis. Celui-ci est en translation et les masses des pièces tournantes sont négligées, donc les forces d’inertie d’entraînement ne contribuent pas à ce bilan. Les pivots parfaits ont une puissance relative nulle.

Le couple moteur fournit $c_m\omega_m$. En négligeant le brin mou, la tension du brin tendu vaut $F_{s\to ex}$. Elle exerce sur le galet un moment résistant $-R_g F_{s\to ex}\vec y$. Sans glissement, $v=R_g\omega_g=R_g\lambda\omega_m$, d’où

$$\begin{aligned}
P_{\text{sangle}}&=-F_{s\to ex}R_g\omega_g=-F_{s\to ex}v,\\
P_{ext}&=c_m\omega_m-F_{s\to ex}v.
\end{aligned}$$

### Q25
#### Solution
Les liaisons internes sont parfaites et le réducteur a un rendement unitaire. Le **théorème de l’énergie-puissance** donne donc

$$\frac{d}{dt}\left(\frac12 J_e\omega_m^2\right)
=c_m\omega_m-F_{s\to ex}v.$$

En mouvement, on divise par $\omega_m$ et on utilise $v=R_g\lambda\omega_m$. On obtient $J_e\dot\omega_m=c_m-R_g\lambda F_{s\to ex}$, soit, en fonction de la vitesse demandée,

$$\boxed{\frac{J_e}{R_g\lambda}\frac{dv}{dt}
=c_m-R_g\lambda F_{s\to ex}.}$$

### Q26
#### Solution
On élimine $F_{s\to ex}$ entre Q21 et Q25. De Q21 : $F_{s\to ex} = (m_e+m_u)\left(g + \dfrac{dv}{dt}\right) - F_{u\to ec}$, avec $\dfrac{dv}{dt} = R_g\lambda\dfrac{d\omega_m}{dt}$. En injectant dans Q25 :

$$J_e\frac{d\omega_m}{dt} = c_m - R_g\lambda\left[(m_e+m_u)\left(g + R_g\lambda\frac{d\omega_m}{dt}\right) - F_{u\to ec}\right]$$

ce qui se met sous la forme $J_{eq}\dfrac{d\omega_m}{dt} = c_m - R_g\lambda\big[(m_e+m_u)g - F_{u\to ec}\big]$ avec :

$$\boxed{J_{eq} = J_e + (m_e+m_u)(R_g\lambda)^2}$$

Valeur numérique avec $m_u = 130$ kg : $J_{eq} \approx 2{,}11\times10^{-4} + 141{,}5\times10^{-6} \approx 3{,}5\times10^{-4}\ \text{kg·m}^2$.

**Signe sur le DR4.** Le premier sommateur de la branche supérieure forme $F_{u\to ec}-P_{ex}-P_u$. D’après le bilan mécanique, il faut **ajouter** cette différence multipliée par $R_g\lambda$ à $c_m$. Le DR4 imprimé la soustrait. Cette inversion change le signe du transfert de perturbation, sans modifier $J_{eq}$.

### Q27
#### Solution
Entrées autres que $F_{u\to ec}$ nulles : $V_{cons} = 0$ donc $U_m = 0$, d’où $I_m(p) = -\dfrac{K_e\Omega_m(p)}{R_m+L_mp}$ et $C_m(p) = -\dfrac{K_cK_e}{R_m+L_mp}\Omega_m(p)$. En suivant le signe imprimé sur le DR4, on a donc

$$\left[J_{eq}p+\frac{K_cK_e}{R_m+L_mp}\right]\Omega_m(p)
=-R_g\lambda\,F_{u\to ec}(p).$$

Comme $V(p)=R_g\lambda\,\Omega_m(p)$, la définition $H_{pert}=-V/F_{u\to ec}$ donne

$$\begin{aligned}
H_{pert}(p)&=\frac{(R_g\lambda)^2(R_m+L_mp)}
{K_eK_c+J_{eq}R_m p+J_{eq}L_m p^2}\\
&=\boxed{K\,\frac{1+\tau_z p}{1+\dfrac{2z}{\omega_0}p+\dfrac{p^2}{\omega_0^2}}}.
\end{aligned}$$

Par identification, pour $m_u=130\ \mathrm{kg}$,

$$\begin{aligned}
K&=\frac{(R_g\lambda)^2R_m}{K_eK_c}
\approx 1{,}71\times10^{-5}\ \mathrm{m\,s^{-1}\,N^{-1}},\\
\tau_z&=\frac{L_m}{R_m}\approx3{,}55\times10^{-3}\ \mathrm{s},\\
\omega_0&=\sqrt{\frac{K_eK_c}{L_mJ_{eq}}}\approx216{,}5\ \mathrm{rad/s},\\
z&=\frac{R_mJ_{eq}\omega_0}{2K_eK_c}\approx0{,}651.
\end{aligned}$$

Avec le signe mécanique de Q26, le second membre de l’équation en $\Omega_m$ est positif et le rapport $-V/F_{u\to ec}$ est l’opposé du transfert ci-dessus. **Pour Q28 à Q30, on utilise la fonction numérique imposée en III.3**, de gain statique positif et de pulsation propre $218\ \mathrm{rad/s}$.

### Q28
#### Solution
La fonction donnée a un gain $K=1{,}7\times10^{-5}$, deux pôles complexes conjugués ($\omega_0=218\ \mathrm{rad/s}$, $z=0{,}65$) et un zéro de pulsation $\omega_z=1/(3{,}5\times10^{-3})\approx285{,}7\ \mathrm{rad/s}$.

**Asymptotes du DR5.**

- Le gain vaut $20\log_{10}K\approx-95{,}4$ dB jusqu’à $\omega_0$.
- La pente passe à $-40$ dB/décade jusqu’à $\omega_z$, où le gain atteint $-100{,}1$ dB. Elle vaut ensuite $-20$ dB/décade et le gain atteint $-131$ dB en $10^4\ \mathrm{rad/s}$.
- La phase vaut $0^\circ$ avant $\omega_0$, $-180^\circ$ entre les deux cassures et $-90^\circ$ après $\omega_z$.

**Courbes réelles.** On calcule le gain et la phase par

$$G_{dB}(\omega) = 20\log_{10}K + 10\log_{10}\!\left(1+\frac{\omega^2}{\omega_z^2}\right) - 20\log_{10}\left|1+\frac{2z\,j\omega}{\omega_0}+\frac{(j\omega)^2}{\omega_0^2}\right|$$

$$\varphi(\omega)=\arctan\frac{\omega}{\omega_z}
-\arg\!\left(1-\frac{\omega^2}{\omega_0^2}+j\frac{2z\omega}{\omega_0}\right).$$

| Pulsation (rad/s) | Gain réel (dB) | Phase réelle (°) |
|---:|---:|---:|
| 1 | −95,39 | −0,1 |
| 10 | −95,38 | −1,4 |
| 100 | −94,80 | −17,8 |
| 138 | −94,64 | −28,2 |
| 218 | −95,68 | −52,7 |
| 285,7 | −97,72 | −67,8 |
| 500 | −103,62 | −84,8 |
| 1 000 | −110,58 | −89,4 |
| 10 000 | −130,97 | −90,0 |

Sur les tracés ci-dessous, l’abscisse est la pulsation en rad/s, en échelle logarithmique. Les étoiles représentent la réponse réelle et les pointillés les asymptotes là où elles s’en écartent.

```text
Gain (dB)
  -94 |                               ******
  -96 |*******************************......**
  -98 |                                       **
 -100 |                                       ..*
 -102 |                                         .*
 -104 |                                          .**
 -106 |                                            .*
 -108 |                                             .*
 -110 |                                               **
 -112 |                                                 *
 -114 |                                                  **
 -116 |                                                    *
 -118 |                                                     **
 -120 |                                                       **
 -122 |                                                         *
 -124 |                                                          **
 -126 |                                                            *
 -128 |                                                             **
 -130 |                                                               **
 -132 |
      +---------------+---------------+---------------+---------------+
      1               10              100             1000            10000

Phase (degrés)
    0 |****************************.........:
      |                            ******   :
      |                                  ** :
  -45 |                                    **
      |                                     :**
      |                                     :  ***
  -90 |                                     : :...**********************
      |                                     : :
      |                                     : :
 -135 |                                     : :
      |                                     : :
      |                                     : :
 -180 |                                     :.:
      +---------------+---------------+---------------+---------------+
      1               10              100             1000            10000
```

### Q29
#### Solution
À $v = 0{,}4$ m/s, l’utilisateur passe un barreau tous les $e = 0{,}4$ m.

La période vaut $T = e/v = 1$ s, d’où :

$$\boxed{f_{sol} = 1\ \text{Hz}}$$

soit $\omega_{sol} = 2\pi \approx 6{,}28$ rad/s.

### Q30
#### Solution
À $\omega_{sol}=2\pi\ \mathrm{rad/s}$, le gain est d’environ $-95{,}4$ dB. Une perturbation sinusoïdale d’amplitude $\Delta F_{u\to ec}$ en newtons produit une oscillation de vitesse de même fréquence, d’amplitude

$$\Delta v=|H_{pert}(j\omega_{sol})|\,\Delta F_{u\to ec}
\approx 1{,}7\times10^{-5}\,\Delta F_{u\to ec}\quad\text{en m/s}.$$

L’amplitude de l’effort n’est pas précisée. **Il n’y a pas de résonance pour la montée à 1 Hz.**

Pour vérifier la portée de l’exigence 1.3.2, posons $x=(\omega/218)^2$ et $a=(0{,}0035\times218)^2=0{,}582169$. Avec le zéro du numérateur,

$$\frac{|H_{pert}(j\omega)|^2}{K^2}=\frac{1+ax}{1-0{,}31x+x^2}.$$

La dérivée par rapport à $x$ a le signe de $a+0{,}31-2x-ax^2$. Elle passe du positif au négatif pour $x\simeq0{,}400$. Le gain présente donc un faible maximum de $1{,}091K$ vers $138\ \mathrm{rad/s}$, soit $21{,}9\ \mathrm{Hz}$. **L’exigence est satisfaite pour la sollicitation étudiée, mais sa formulation générale dans D6 n’est pas vérifiée à toute fréquence.**

## Partie IV — Assurer la sécurité du technicien

### Q31
#### Solution
On isole le galet de renvoi de centre A et la portion de sangle en contact. Leurs masses et inerties sont négligées. La liaison pivot parfaite ne transmet aucun moment **suivant son axe** $(A,\vec y)$. Les tensions $T$ et $T'$ des deux brins ont le même bras de levier $R$, rayon du galet, et des moments opposés en sens. Le **théorème du moment dynamique** projeté sur cet axe donne

$$\begin{aligned}
R(T-T')&=0,\\
T&=T'.
\end{aligned}$$

**Le galet de renvoi ne modifie pas la valeur de la tension dans la sangle.**

### Q32
#### Solution
Au point M, $\overrightarrow{OM} = R_g\vec{n}$ et l’action élémentaire du galet sur la sangle est $d\vec{F} = dF_n\vec{n} + dF_t\vec{t}$. Le moment en O s’écrit $\overrightarrow{OM}\wedge d\vec{F} = R_g\vec{n}\wedge(dF_n\vec{n}+dF_t\vec{t}) = R_g dF_t(\vec{n}\wedge\vec{t})$. Avec le paramétrage de la figure 16 ($\vec{n}\wedge\vec{t} = \vec{y}$), la composante normale passant par O ne contribue pas :

$$\boxed{d\vec{M}_O = R_g\,dF_t\,\vec{y}}$$

### Q33
#### Solution
Par composition des vitesses, $\vec{V}(M,s/g) = \vec{V}(M,s/Ex) - \vec{V}(M,g/Ex) = \omega_s\vec{y}\wedge\overrightarrow{OM} - \omega_g\vec{y}\wedge\overrightarrow{OM}$ :

$$\boxed{\vec{V}(M,s/g) = R_g(\omega_s-\omega_g)\,\vec{t}}$$

À la limite d’adhérence, $\omega_s=\omega_g$ et la vitesse de glissement est encore nulle. En montée, si le galet moteur commençait à patiner, il tournerait plus vite que la portion de sangle ($\omega_g>\omega_s$). La sangle tendrait donc à glisser selon $-\vec t$ par rapport au galet. L’effort tangentiel du galet sur la sangle s’oppose à cette tendance et s’exerce selon **$+\vec t$**, d’où $dF_t>0$.

### Q34
#### Solution
À la limite d’adhérence, la loi de Coulomb donne $|dF_t|=f\,dF_n$. Avec le sens trouvé en Q33,

$$\boxed{dF_t=f\,dF_n}.$$

### Q35
#### Solution
La phrase de la page 14 intervertit les brins par rapport à la figure 16. On suit la figure, en accord avec Q36 et Q37. La tension vaut $T$ du côté tendu et $T+dT$ du côté mou.

La masse de l’élément est négligée. Le **principe fondamental de la dynamique** donne donc un bilan de forces nul,

$$T\vec u_2+(T+dT)\vec u_1+d\vec F=\vec 0.$$

Avec $\delta=d\theta/2$, les deux directions font entre elles l’angle $\pi-d\theta$ et vérifient

$$\begin{aligned}
\vec u_2&=-\cos\delta\,\vec t-\sin\delta\,\vec n,\\
\vec u_1&=\phantom{-}\cos\delta\,\vec t-\sin\delta\,\vec n.
\end{aligned}$$

Sur la tangente, les composantes des tensions se retranchent. Sur la normale, elles s’ajoutent. On obtient

$$dF_t = -dT\cos\frac{d\theta}{2}$$

$$dF_n = (2T+dT)\sin\frac{d\theta}{2}$$

### Q36
#### Solution
Le développement limité à l’ordre 1 en $d\theta$ ($\sin(d\theta/2) \approx d\theta/2$, $\cos(d\theta/2) \approx 1$, $dT\,d\theta$ négligeable) donne bien le système linéaire annoncé :

$$\boxed{dF_n = T\,d\theta}$$

$$\boxed{dF_t = -dT}$$

### Q37
#### Solution
En combinant Q34 et Q36, à la limite d’adhérence : $|dT| = f\,T\,d\theta$. En montée, la tension décroît du brin tendu vers le brin mou, donc $dT = -f\,T\,d\theta$, soit $\dfrac{dT}{T} = -f\,d\theta$. En intégrant de $\theta_{min}$ (où $T = P_{tot}$) à $\theta$ :

$$\boxed{T(\theta) = P_{tot}\,e^{-f(\theta-\theta_{min})}}$$

(c’est la loi de la sangle sur un cylindre, forme $T_{mou} = T_{tendu}\,e^{-f\alpha}$).

### Q38
#### Solution
D’après Q32 et Q36, la composante suivant $\vec y$ du moment élémentaire du **galet sur la sangle** vaut $R_g\,dF_t=-R_g\,dT$. Avec $\theta_{max}=\theta_{min}+\alpha$, le couple transmis vaut donc

$$C_t=-R_g\int_{T(\theta_{min})}^{T(\theta_{max})}dT
=R_g\big[T(\theta_{min})-T(\theta_{max})\big].$$

En appliquant Q37 avec $\alpha$ en radians, on obtient

$$\boxed{C_t=R_gP_{tot}\left(1-e^{-f\alpha}\right)}.$$

### Q39
#### Solution
La figure 17 donne la tension minimale $T_{mou}=T_{tendu}e^{-f\alpha}$ à la limite d’adhérence. À $232^\circ$, on lit environ $37\ \mathrm{N}$ sur la courbe correspondant à $1\,420\ \mathrm{N}$ dans le brin tendu.

Sans contrepoids et en négligeant la masse de la sangle, la tension du brin mou serait nulle. La condition $T_{tendu}\le T_{mou}e^{f\alpha}$ serait alors impossible à satisfaire sous charge. **Le contrepoids maintient la tension nécessaire pour éviter le patinage.**

### Q40
#### Solution
La masse du contre-poids est $4\ \text{kg} + 2\ \text{m}\times0{,}07\ \text{kg/m} = 4{,}14$ kg. L’effort dans le brin mou vaut :

$$\boxed{T_{mou} = 4{,}14\times9{,}81 \approx 40{,}6\ \text{N}}$$

### Q41
#### Solution
Exigence 1.3.3 : accompagner un utilisateur de 130 kg maximum ; avec $m_e = 12$ kg, le poids total à soulever est :

$$\boxed{P_{tot} = (130+12)\times9{,}81 \approx 1393\ \text{N} \approx 1400\ \text{N}}$$

Dans le modèle de Q37, $T_{tendu}=P_{tot}$. La condition d’adhérence est $T_{mou}\ge P_{tot}e^{-f\alpha}$. Sur le zoom de la figure 17, l’horizontale $T_{mou}=40{,}6\ \mathrm{N}$ coupe la courbe de $1\,420\ \mathrm{N}$, légèrement majorante, vers **$226^\circ$**.

Pour affiner la lecture, le point relevé en Q39 donne $f\simeq\ln(1420/37)/(232\pi/180)\simeq0{,}90$. Avec le poids calculé, on trouve

$$\alpha_{min}=\frac{1}{f}\ln\left(\frac{P_{tot}}{T_{mou}}\right)
\simeq3{,}93\ \mathrm{rad}\simeq225^\circ.$$

**Le choix de $232^\circ$ est validé.** Même sur la courbe majorante, l’angle retenu dépasse d’environ $6^\circ$ le minimum requis.

### Q42
#### Solution
Un réducteur **irréversible** empêche la charge appliquée au galet d’entraîner l’arbre moteur. En cas de coupure de l’alimentation, le poids de l’ensemble ne peut donc pas provoquer la redescente par rotation du galet. **Le maintien en position suppose que la sangle reste en adhérence sur le galet.**

## Bilan

- **Partie I (commande)** : loi de vitesse par morceaux exprimée avec des Heaviside décalées ; arrêt pour $F_m<0{,}05P_u$ ou $F_m\ge0{,}8P_u$ ; chronogramme de pesée rejoué événement par événement (états UML, leds monostables, mesure de 3 s, comparaison à $[F_{min},F_{max}]$).
- **Partie II (information)** : régression linéaire par moindres carrés ($S_P$, $S_u$, $S_{PP}$, $S_{Pu}$ en `np.dot`/`np.sum`, pas de boucle).
  Moyenne glissante (ordre $n$ = compromis lissage/retard, $O(Nn)$ ou $O(N)$ optimisée) ; passe-bas discrétisé par Euler explicite ($O(N)$) ; trois requêtes SQL (COUNT, JOIN + filtre, GROUP BY + AVG + ORDER BY).
- **Partie III (énergie)** : TRD sur {Exolift + utilisateur} ; TEP sur {arbre, réducteur, galet} ; $J_e = J_m + (J_r+J_g)\lambda^2 \approx 2{,}11\times10^{-4}$ kg·m² ; $J_{eq} = J_e + (m_e+m_u)(R_g\lambda)^2 \approx 3{,}5\times10^{-4}$ kg·m² ; selon le DR4, $H_{pert}(p) = K\frac{1+\tau_z p}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ avec $K \approx 1{,}7\times10^{-5}$, $\omega_0 \approx 218$ rad/s, $z \approx 0{,}65$ ; aucune résonance à 1 Hz, mais un faible pic vers 21,9 Hz limite la portée de cette vérification.
- **Partie IV (sécurité)** : galet de renvoi = tension conservée ; loi de Coulomb à la limite d’adhérence ; loi de la sangle $T(\theta) = P_{tot}e^{-f(\theta-\theta_{min})}$ ; couple transmissible $C_t = R_gP_{tot}(1-e^{-f\alpha})$ ; contre-poids $T_{mou} \approx 40{,}6$ N ; pour $P_{tot}\approx1393$ N, l’angle minimal est voisin de $225^\circ$ et les $232^\circ$ retenus conviennent. Le réducteur irréversible assure le maintien sous réserve d’adhérence.
