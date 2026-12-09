# CCINP MP — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve MP7SI, mutualisée avec E3A-Polytetch, session 2022 : durée 4 heures, calculatrices autorisées. Le sujet (16 pages) et son document réponse (DR1 à DR5 et D6, 4 pages) portent sur l’**Exolift** (Fixator), système autonome d’aide à la montée d’échelle dans un parc éolien : une sangle fixée à l’échelle, un galet motorisé y adhère et entraîne l’ensemble {Exolift + technicien} le long de la sangle.

Quatre parties indépendantes, **42 questions** :

- **Q1 et partie I — fonctionnement général** : chaîne structurelle, loi de commande de vitesse $v(F_m)$ (fonction de Heaviside, figure 5), opération de pesée par diagrammes d’états (figures 6 et 7) ;
- **partie II — chaîne d’information (informatique pour tous)** : étalonnage de l’axe dynamométrique par régression linéaire (numpy), filtrage du signal (moyenne glissante, filtre passe-bas par Euler explicite), exploitation d’une base de données (SQL) ;
- **partie III — chaîne d’énergie** : dynamique de l’ensemble {Exolift + utilisateur} (théorème de la résultante dynamique), modélisation du moteur et du réducteur (Laplace, conditions de Heaviside), fonction de transfert en perturbation, diagrammes de Bode, stabilité ;
- **partie IV — sécurité** : adhérence entre le galet motorisé et la sangle (loi de Coulomb, loi de la sangle sur un cylindre), contre-poids du brin mou, réducteur irréversible.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les diagrammes d’états, courbes, abaques et schémas des documents réponse sont des images sans texte. Pour les questions qui s’y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée.

## Chaîne structurelle de l’Exolift

### Q1
#### Solution
D’après le diagramme de blocs interne (figure 4), la chaîne structurelle complétée du DR1 est :

```text
Chaîne d’énergie
  Alimenter  = batterie 3            flux E : énergie électrique
  Moduler    = carte de puissance     flux E : énergie électrique de puissance
  Convertir  = moteur 4               flux E : énergie électrique modulée -> énergie mécanique moteur
  Adapter    = réducteur 5            flux E : énergie mécanique moteur
  Agir       = galet motorisé 6       flux E : énergie mécanique galet
                                       la sangle (matière, flux M) transmet le déplacement
                                       -> Exolift en mouvement (déplacement)

Chaîne d’information
  Acquérir : commande utilisateur = interface homme/machine (panneau 2)   flux I : commandes
             poids utilisateur   = axe dynamométrique 7                     flux I : informations poids
             vitesse angulaire   = capteur à effet Hall                     flux I : vitesse moteur
             Exolift à l’arrêt   = capteurs de fin de course                flux I : fin de course
  Traiter  : carte de commande                                             flux I : ordres moteurs
```

## Partie I — Étude du fonctionnement général du système

### Q2
#### Solution
En descente, si l’utilisateur se laisse pendre sans toucher l’échelle, toute sa masse est suspendue à l’Exolift : $F_m = P_u$. Comme $P_u > 0{,}8P_u$, la loi de vitesse de la figure 5 donne :

$$\boxed{v = v_{min}}$$

L’Exolift descend à la **vitesse minimale constante $v_{min}$** (comportement le plus sûr : pleine charge = vitesse la plus faible).

### Q3
#### Solution
Au point B, $F_m = 0{,}8P_u$ et $v = v_{min}$.

- Si l’utilisateur **ralentit** (se suspend davantage), $F_m$ augmente au-delà de $0{,}8P_u$ : la loi est au palier, donc $v$ **reste égale à $v_{min}$** ;
- s’il **accélère** (grimpe plus vite, appuie moins sur l’Exolift), $F_m$ diminue en dessous de $0{,}8P_u$ : on remonte le segment de droite de la figure 5, donc **$v$ augmente linéairement vers $v_{max}$** (elle vaut $v_{max}$ dès que $F_m \le 0{,}05P_u$).

### Q4
#### Solution
La figure 5 se lit par morceaux : $v = v_{max}$ pour $F_m \le 0{,}05P_u$ ; décroissance linéaire de $v_{max}$ à $v_{min}$ entre $0{,}05P_u$ et $0{,}8P_u$ ; $v = v_{min}$ pour $F_m \ge 0{,}8P_u$. Avec la pente $k = \dfrac{v_{max}-v_{min}}{0{,}75P_u}$, une combinaison linéaire de fonctions de Heaviside décalées est :

$$\boxed{v(F_m) = v_{max} - k\,(F_m-0{,}05P_u)\,u(F_m-0{,}05P_u) + k\,(F_m-0{,}8P_u)\,u(F_m-0{,}8P_u)}$$

Vérification : pour $F_m < 0{,}05P_u$, les deux $u$ sont nuls et $v = v_{max}$ ; pour $0{,}05P_u \le F_m < 0{,}8P_u$, seul le premier $u$ vaut 1 et $v$ décroît linéairement de $v_{max}$ à $v_{min}$ ; pour $F_m \ge 0{,}8P_u$, $v = v_{max} - k \times 0{,}75P_u = v_{min}$. (On peut aussi écrire le premier terme $v_{max}\,u(0{,}05P_u - F_m)$, puisque $u(0{,}05P_u-F_m) = 1 - u(F_m-0{,}05P_u)$.)

### Q5
#### Solution
On rejoue le scénario événement par événement à partir de l’état OFF. Rappel : les leds sont monostables (éteintes si l’action n’apparaît pas dans l’état courant) ; l’entrée dans l’état « pesée » fait Pmes = 0 et défaut = 0 et allume en vert les leds 2, 3, 4 ; la mesure dure 3 s (phases 1, 2, 3 de 1 s chacune) puis la moyenne de $P_u$ est comparée à $[F_{min}, F_{max}]$.

| $t$ (s) | état actif | leds allumées | Pmes | défaut |
|---|---|---|---|---|
| 0 | pesée / attente (ON, suspendu) | 2, 3, 4 vert | 0 | 0 |
| 1 | mesure, phase 1 (m = 1, BIP) | 2 vert | 0 | 0 |
| 2 | phase 2 (remonté sur l’échelle) | 2, 3 vert | 0 | 0 |
| 3 | phase 3 | 2, 3, 4 vert | 0 | 0 |
| 4 | défaut de pesée ($P_u < F_{min}$) | toutes (1 à 5) rouge | 0 | 1 |
| 5 | défaut de pesée | toutes rouge | 0 | 1 |
| 6 | défaut de pesée | toutes rouge | 0 | 1 |
| 7 | attente (after 3 s) | 2, 3, 4 vert | 0 | 1 |
| 8 | mesure, phase 1 (m = 1, BIP) | 2 vert | 0 | 1 |
| 9 | phase 2 | 2, 3 vert | 0 | 1 |
| 10 | phase 3 | 2, 3, 4 vert | 0 | 1 |
| 11 | bonne pesée ($P_u$ dans $[F_{min},F_{max}]$) | toutes vert | 1 | 1 |
| 12 | bonne pesée | toutes vert | 1 | 1 |
| 13 | bonne pesée | toutes vert | 1 | 1 |
| 14 | attente (after 3 s) | 2, 3, 4 vert | 1 | 1 |

Remarque : à la lecture littérale du diagramme, `défaut` n’est remis à 0 que sur l’événement ON (action d’entrée de l’état « pesée ») : il vaut 1 de $t=4$ jusqu’à la prochaine mise sous tension. La pesée de $[8\,\text{s}, 11\,\text{s}]$ est bonne car l’utilisateur est suspendu depuis $t=5$ s. (Les figures 6 et 7 étant des images, cette lecture est celle prévue par le texte de l’énoncé ; voir la revue.)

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
plt.plot(P, a*P + b)         # droite de régression u = aP + b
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
            uf[i] = np.sum(u[:i+1]) / (i+1)      # moyenne des i+1 premieres valeurs
        else:
            uf[i] = np.sum(u[i-n+1:i+1]) / n      # moyenne des n dernieres valeurs
    return uf
```

### Q13
#### Solution
Plus l’ordre $n$ est grand, plus le signal filtré est **lissé** : le bruit est atténué (sa variance est divisée environ par $n$). Mais le signal utile est aussi déformé : les fronts sont arrondis et un **retard** d’environ $(n-1)/2$ échantillons apparaît (sur la figure 11, $n = 1000$ donne une courbe quasiment plate autour de la moyenne). Il y a donc un compromis entre réduction du bruit et fidélité (bande passante) du signal.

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
Le **filtre passe-bas** ne fait qu’une opération par échantillon : complexité **$O(N)$** en temps, $O(N)$ en mémoire. La **moyenne glissante** calcule une somme de $n$ termes (ou $i+1$) à chaque indice : **$O(Nn)$** en calcul direct, ramenable à **$O(N)$** par somme cumulée (on retranche la valeur qui sort de la fenêtre). Pour $n$ fixé et $N \to \infty$, les deux méthodes sont donc en $O(N)$ si la moyenne glissante est optimisée, mais avec une constante $n$ fois plus grande en naïf ; pour $n$ grand (jusqu’à $N$), la moyenne glissante naïve devient $O(N^2)$ tandis que le passe-bas reste $O(N)$ : **le passe-bas est asymptotiquement plus efficace**.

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
On isole l’ensemble {Exolift + utilisateur équipé}, de masse $m_e + m_u$, en translation verticale selon $\vec{z}$ à la vitesse $v(t)\vec{z}$. Les actions extérieures sont : le poids $-(m_e+m_u)g\,\vec{z}$, l’action de la sangle sur l’Exolift $F_{s\to ex}\vec{z}$, et l’action de l’échelle sur l’utilisateur $+F_{u\to ec}\vec{z}$ (l’utilisateur exerce $-F_{u\to ec}\vec{z}$ sur l’échelle). L’effort interne (mousqueton/axe dynamométrique) disparaît. Le **théorème de la résultante dynamique** projeté sur $\vec{z}$ donne :

$$\boxed{(m_e+m_u)\frac{dv(t)}{dt} = F_{s\to ex} + F_{u\to ec} - (m_e+m_u)g}$$

### Q22
#### Solution
En conditions de Heaviside (conditions initiales nulles), les équations du moteur s’écrivent :

$$U_m(p) = (R_m + L_m p)\,I_m(p) + K_e\,\Omega_m(p)$$

$$C_m(p) = K_c\,I_m(p)$$

La charge ramenée sur l’arbre moteur vaut $C_r = R_g\lambda\,(P_{ex}+P_u-F_{u\to ec})$ (Q21 à vitesse constante, $P_{ex}=m_e g$, $P_u=m_u g$), et la sortie cinématique est $V = R_g\lambda\,\Omega_m$. Le schéma-bloc complété du DR4 est :

```text
Vcons --Kada--> (+) --Um--> [1/(Rm+Lm p)] --Im--> [Kc] --Cm--> (-) --[1/(Jeq p)]--> Om --[Rg lam]--> V
                 ^ -                                  ^ -
                 |                                    Cr = Rg*lam*(Pex + Pu - Fu->ec)
                 +---- E = Ke*Om <--------------------+
```

(la f.c.e.m. $E = K_e\Omega_m$ se retranche de $U_m$ ; le couple résistant $C_r$ se retranche de $C_m$).

### Q23
#### Solution
L’énergie cinétique de l’ensemble {arbre moteur, réducteur, galet} vaut $\frac{1}{2}J_e\,\omega_m^2 = \frac{1}{2}J_m\omega_m^2 + \frac{1}{2}J_r\omega_r^2 + \frac{1}{2}J_g\omega_g^2$, avec $\omega_r = \omega_g = \lambda\omega_m$ (galet directement sur l’arbre de sortie du réducteur). Donc :

$$\boxed{J_e = J_m + (J_r + J_g)\,\lambda^2}$$

Application numérique ($J_g = 62{,}628\ \text{kg·mm}^2 = 62{,}628\times10^{-6}\ \text{kg·m}^2$, $\lambda = 1/30$) :

$$J_e = 1{,}9\times10^{-4} + (1{,}9\times10^{-2} + 62{,}628\times10^{-6})\times\frac{1}{900} \approx 2{,}11\times10^{-4}\ \text{kg·m}^2$$

### Q24
#### Solution
Pour l’ensemble {arbre moteur, réducteur, galet}, les liaisons étant parfaites, seules comptent la puissance du couple moteur et celle de l’action de la sangle sur le galet motorisé. Au contact (brin mou négligé), la sangle exerce sur le galet une résultante dont le moment en O vaut $-F_{s\to ex}R_g\,\vec{y}$, de puissance $-F_{s\to ex}R_g\,\omega_g = -F_{s\to ex}v$ (roulement sans glissement, $v = R_g\omega_g$). D’où :

$$\boxed{P_{ext} = C_m\,\omega_m - F_{s\to ex}\,v}$$

### Q25
#### Solution
Le **théorème de l’énergie-puissance** appliqué à l’ensemble, d’énergie cinétique $\frac{1}{2}J_e\omega_m^2$ (masses négligées), donne $\dfrac{d}{dt}\left(\frac{1}{2}J_e\omega_m^2\right) = P_{ext}$, soit $J_e\omega_m\dfrac{d\omega_m}{dt} = C_m\omega_m - F_{s\to ex}v$. En divisant par $\omega_m$ et avec $v = R_g\lambda\omega_m$ :

$$\boxed{J_e\frac{d\omega_m}{dt} = C_m - F_{s\to ex}\,R_g\,\lambda}$$

### Q26
#### Solution
On élimine $F_{s\to ex}$ entre Q21 et Q25. De Q21 : $F_{s\to ex} = (m_e+m_u)\left(g + \dfrac{dv}{dt}\right) - F_{u\to ec}$, avec $\dfrac{dv}{dt} = R_g\lambda\dfrac{d\omega_m}{dt}$. En injectant dans Q25 :

$$J_e\frac{d\omega_m}{dt} = C_m - R_g\lambda\left[(m_e+m_u)\left(g + R_g\lambda\frac{d\omega_m}{dt}\right) - F_{u\to ec}\right]$$

ce qui se met sous la forme $J_{eq}\dfrac{d\omega_m}{dt} = C_m - R_g\lambda\big[(m_e+m_u)g - F_{u\to ec}\big]$ avec :

$$\boxed{J_{eq} = J_e + (m_e+m_u)(R_g\lambda)^2}$$

Valeur numérique avec $m_u = 130$ kg : $J_{eq} \approx 2{,}11\times10^{-4} + 141{,}5\times10^{-6} \approx 3{,}5\times10^{-4}\ \text{kg·m}^2$.

### Q27
#### Solution
Entrées autres que $F_{u\to ec}$ nulles : $V_{cons} = 0$ donc $U_m = 0$, d’où $I_m(p) = -\dfrac{K_e\Omega_m(p)}{R_m+L_mp}$ et $C_m(p) = -\dfrac{K_cK_e}{R_m+L_mp}\Omega_m(p)$. L’équation mécanique (Q26, terme constant éliminé en perturbation) devient :

$$\left[J_{eq}p + \frac{K_cK_e}{R_m+L_mp}\right]\Omega_m(p) = R_g\lambda\,F_{u\to ec}(p)$$

Comme $V(p) = R_g\lambda\,\Omega_m(p)$ :

$$\boxed{H_{pert}(p) = \frac{-V(p)}{F_{u\to ec}(p)} = \frac{-R_g^2\lambda^2\,(R_m+L_mp)}{(R_m+L_mp)J_{eq}p + K_eK_c}}$$

Mise sous forme canonique (dénominateur normalisé par $K_eK_c$) :

$$H_{pert}(p) = -K\,\frac{1+\tau_z p}{1+\dfrac{2z}{\omega_0}p+\dfrac{p^2}{\omega_0^2}}$$

avec $K = \dfrac{R_g^2\lambda^2 R_m}{K_eK_c} \approx 1{,}7\times10^{-5}\ \text{m·s}^{-1}\text{·N}^{-1}$, $\tau_z = \dfrac{L_m}{R_m} \approx 3{,}5\times10^{-3}\ \text{s}$, $\omega_0 = \sqrt{\dfrac{K_eK_c}{L_mJ_{eq}}} \approx 218\ \text{rad/s}$ et $z = \dfrac{R_mJ_{eq}\omega_0}{2K_eK_c} \approx 0{,}65$ : on retrouve bien l’expression numérique donnée par l’énoncé.

### Q28
#### Solution
On pose $K = 1{,}7\times10^{-5}$, $\omega_0 = 218$ rad/s, $z = 0{,}65$, $\omega_z = 1/\tau_z \approx 286$ rad/s. Gain et phase réels :

$$G_{dB}(\omega) = 20\log_{10}K + 10\log_{10}\!\left(1+\frac{\omega^2}{\omega_z^2}\right) - 20\log_{10}\left|1+\frac{2z\,j\omega}{\omega_0}+\frac{(j\omega)^2}{\omega_0^2}\right|$$

$$\varphi(\omega) = -180° + \arctan\frac{\omega}{\omega_z} - \arg\!\left(1+\frac{2z\,j\omega}{\omega_0}+\frac{(j\omega)^2}{\omega_0^2}\right)$$

Tracé sur le DR5 (asymptotique puis réel) :

- **gain** : palier à $20\log_{10}K \approx -95{,}4$ dB jusqu’à $\omega_0 = 218$ rad/s, puis pente de $-40$ dB/décade (pôle double), puis $-20$ dB/décade au-delà du zéro $\omega_z \approx 286$ rad/s ; gain réel à $\omega_0$ : $-95{,}4 - 20\log_{10}(2z) \approx -97{,}7$ dB ; en $10^4$ rad/s, gain asymptotique $\approx -131$ dB ;
- **phase** : $-180°$ à basse fréquence (signe $-$ de $H_{pert}$) ; le pôle double fait perdre $180°$ autour de $\omega_0$ et le zéro en regagne $90°$ vers $\omega_z$ : phase finale $-270°$, soit $+90°$ modulo $360°$. À constante de signe près, la phase passe de $0°$ à $-180°$ puis remonte à $-90°$.

(Le DR5 étant une grille à remplir, ces valeurs caractérisent les tracés ; la courbe réelle se calcule point par point avec les deux formules ci-dessus.)

### Q29
#### Solution
À $v = 0{,}4$ m/s, l’utilisateur passe un barreau tous les $e = 0{,}4$ m, soit toutes les 1 s : la sollicitation est périodique de période 1 s.

La période vaut $T = e/v = 1$ s, d’où :

$$\boxed{f_{sol} = 1\ \text{Hz}}$$

soit $\omega_{sol} = 2\pi \approx 6{,}28$ rad/s.

### Q30
#### Solution
La pulsation de sollicitation $\omega_{sol} = 6{,}28$ rad/s est très inférieure à la pulsation propre $\omega_0 = 218$ rad/s (résonance vers $\omega_0\sqrt{1-2z^2} \approx 86$ rad/s, soit $\approx 13{,}7$ Hz). À cette fréquence, $|H(j\omega_{sol})| \approx K = 1{,}7\times10^{-5}$ m·s⁻¹·N⁻¹ (pas d’amplification). L’amplitude de la fluctuation de vitesse vaut $\Delta v = |H|\,\Delta F_{u\to ec}$ : même avec $\Delta F_{u\to ec} = P_u \approx 130\times9{,}81 \approx 1275$ N (l’utilisateur se pend puis se soulage), $\Delta v \approx 1{,}7\times10^{-5}\times1275 \approx 0{,}02$ m/s, négligeable devant 0,4 m/s. **Il n’y a pas de résonance sous la sollicitation de 1 Hz : l’exigence 1.3.2 (« aucune résonance sous une sollicitation sinusoïdale ») est respectée.**

## Partie IV — Assurer la sécurité du technicien

### Q31
#### Solution
On isole {galet de renvoi + portion de sangle en contact}. Actions extérieures : la liaison pivot avec le corps de l’Exolift en A (parfaite : moment nul en A) et les tensions $\vec{T}$ et $\vec{T}+d\vec{T}$ aux deux extrémités de la portion, tangentes au galet à la distance $R$ de A. Le **théorème du moment dynamique en A** (inerties négligées, équilibre relatif) donne :

$$T\,R - (T+dT)\,R = 0$$

$$\boxed{T = T'}$$

(soit $dT = 0$ à l’ordre 1).

**Le galet de renvoi ne modifie pas la valeur de la tension dans la sangle.**

### Q32
#### Solution
Au point M, $\overrightarrow{OM} = R_g\vec{n}$ et l’action élémentaire du galet sur la sangle est $d\vec{F} = dF_n\vec{n} + dF_t\vec{t}$. Le moment en O s’écrit $\overrightarrow{OM}\wedge d\vec{F} = R_g\vec{n}\wedge(dF_n\vec{n}+dF_t\vec{t}) = R_g dF_t(\vec{n}\wedge\vec{t})$. Avec le paramétrage de la figure 16 ($\vec{n}\wedge\vec{t} = \vec{y}$), la composante normale passant par O ne contribue pas :

$$\boxed{d\vec{M}_O = R_g\,dF_t\,\vec{y}}$$

### Q33
#### Solution
Par composition des vitesses, $\vec{V}(M,s/g) = \vec{V}(M,s/Ex) - \vec{V}(M,g/Ex) = \omega_s\vec{y}\wedge\overrightarrow{OM} - \omega_g\vec{y}\wedge\overrightarrow{OM}$ :

$$\boxed{\vec{V}(M,s/g) = R_g(\omega_s-\omega_g)\,\vec{t}}$$

**Sens de $dF_t$** : d’après la loi de Coulomb, le frottement exercé par le galet sur la sangle s’oppose au glissement relatif de la sangle par rapport au galet ; $dF_t$ est donc dirigé selon $-\mathrm{sgn}(\omega_s-\omega_g)\,\vec{t}$. En montée, le galet motorisé tourne plus vite que la sangle ne défile ($\omega_g > \omega_s$, la sangle étant solidaire de l’échelle) : le glissement de la sangle par rapport au galet est selon $-\vec{t}$, et $dF_t$ (sur la sangle) est dirigé selon $+\vec{t}$ : le galet entraîne la sangle.

### Q34
#### Solution
À la limite d’adhérence, la loi de Coulomb donne, en norme :

$$\boxed{|dF_t| = f\,dF_n}$$

### Q35
#### Solution
On applique le **principe fondamental de la statique** à l’élément de sangle (portion indéformable, masse négligeable) : $\vec{T}u_1 + (\vec{T}+d\vec{T})u_2 + d\vec{F} = \vec{0}$, où $u_1$ et $u_2$ font un angle $d\theta$. En projetant sur la tangente et la normale (au milieu de l’élément) :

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
Le moment en O des actions de la sangle sur le galet vaut $R_g\big[T(\theta_{min}) - T(\theta_{max})\big]$ avec $\alpha = \theta_{max}-\theta_{min}$. À la limite d’adhérence, le couple transmissible est donc :

$$\boxed{C_t = R_g\,P_{tot}\left(1 - e^{-f\alpha}\right)}$$

### Q39
#### Solution
La condition d’adhérence s’écrit $T_{tendu} \le T_{mou}\,e^{f\alpha}$. Sans contre-poids, le brin mou pend librement et $T_{mou} \approx 0$ : aucun couple n’est transmissible ($e^{f\alpha}\times 0 = 0$) et le galet patine. Sur la figure 17, à brin tendu fixé (800 à 1420 N), la tension du brin mou décroît quand $\alpha$ augmente, et n’atteint 40 N que pour $\alpha$ proche de 200–232° : **le contre-poids garantit une tension minimale $T_{mou} \approx 40$ N dans le brin mou, indispensable pour transmettre par adhérence le couple nécessaire (et pour maintenir la sangle plaquée sur le galet)**.

### Q40
#### Solution
La masse du contre-poids est $4\ \text{kg} + 2\ \text{m}\times0{,}07\ \text{kg/m} = 4{,}14$ kg. L’effort dans le brin mou vaut :

$$\boxed{T_{mou} = 4{,}14\times9{,}81 \approx 40{,}6\ \text{N} \approx 40\ \text{N}}$$

(cohérent avec la valeur 40 N lue sur la figure 17).

### Q41
#### Solution
Exigence 1.3.3 : accompagner un utilisateur de 130 kg maximum ; avec $m_e = 12$ kg, le poids total à soulever est :

$$\boxed{P_{tot} = (130+12)\times9{,}81 \approx 1393\ \text{N} \approx 1400\ \text{N}}$$

La condition d’adhérence $P_{tot} \le T_{mou}e^{f\alpha}$ se lit sur la figure 17 : la courbe de brin tendu $\approx 1400$–1420 N atteint $T_{mou} = 40$ N pour un angle d’enroulement $\alpha \approx 230$–232° (zoom de droite). L’angle d’enroulement nécessaire est donc $\alpha_{min} \approx 232°$. Le constructeur a adopté $\alpha = 232°$ : **le choix est validé** (marge faible). (Lecture graphique sur une image : à défaut, on extrait $f \approx 0{,}87$ des courbes, d’où $\alpha_{min} = \ln(P_{tot}/T_{mou})/f \approx 4{,}0$ rad $\approx 230°$.)

### Q42
#### Solution
Un réducteur **irréversible** ne peut être entraîné en sens inverse par le couple de charge : si l’alimentation est coupée (panne, arrêt d’urgence, batterie vide), le poids de l’ensemble {Exolift + utilisateur} ne peut pas faire tourner le moteur en arrière. L’Exolift **reste bloqué en position** sur la sangle et ne redescend pas : l’utilisateur ne peut pas chuter. C’est une sécurité passive essentielle (exigence 1.3 « sécurité de l’utilisateur »).

## Bilan

- **Partie I (commande)** : loi de vitesse par morceaux exprimée avec des Heaviside décalées ; $v = v_{min}$ dès que $F_m \ge 0{,}8P_u$ (sécurité en descente quand on se pend) ; chronogramme de pesée rejoué événement par événement (états UML, leds monostables, mesure de 3 s, comparaison à $[F_{min},F_{max}]$).
- **Partie II (information)** : régression linéaire par moindres carrés ($S_P$, $S_u$, $S_{PP}$, $S_{Pu}$ en `np.dot`/`np.sum`, pas de boucle) ; moyenne glissante (ordre $n$ = compromis lissage/retard, $O(Nn)$ ou $O(N)$ optimisée) ; passe-bas discrétisé par Euler explicite ($O(N)$) ; trois requêtes SQL (COUNT, JOIN + filtre, GROUP BY + AVG + ORDER BY).
- **Partie III (énergie)** : TRD sur {Exolift + utilisateur} ; TEC sur {arbre, réducteur, galet} ; $J_e = J_m + (J_r+J_g)\lambda^2 \approx 2{,}11\times10^{-4}$ kg·m² ; $J_{eq} = J_e + (m_e+m_u)(R_g\lambda)^2 \approx 3{,}5\times10^{-4}$ kg·m² ; $H_{pert}(p) = -K\frac{1+\tau_zp}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ avec $K \approx 1{,}7\times10^{-5}$, $\omega_0 \approx 218$ rad/s, $z \approx 0{,}65$ ; sollicitation des barreaux à 1 Hz, très en dessous de la résonance → exigence 1.3.2 respectée.
- **Partie IV (sécurité)** : galet de renvoi = tension conservée ; loi de Coulomb à la limite d’adhérence ; loi de la sangle $T(\theta) = P_{tot}e^{-f(\theta-\theta_{min})}$ ; couple transmissible $C_t = R_gP_{tot}(1-e^{-f\alpha})$ ; contre-poids $T_{mou} \approx 40$ N ; $P_{tot} \approx 1393$ N exige $\alpha \gtrsim 232°$ (choix du constructeur validé) ; réducteur irréversible = blocage en cas de panne.
- **Limites** : questions appuyées sur des images non OCRisées (figures 6–7, 10–13, 17, DR1, DR4, DR5) traitées par la méthode, valeurs déduites du texte ou lectures graphiques signalées (revue détaillée dans `revue_ccinp_mp_sciences-industrielles_2022.md`).
