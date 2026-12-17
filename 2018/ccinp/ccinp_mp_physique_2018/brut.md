# CCINP MP — Physique 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière MP, session 2018 (vendredi 4 mai, 8 h – 12 h, durée 4 h ; calculatrices autorisées ; énoncé de 16 pages dont 3 pages d'annexe). Intitulé « Questionnements et découvertes autour de l'atome le plus simple de l'univers », le sujet retrace les étapes historiques de la détermination des niveaux d'énergie de l'atome d'hydrogène : modèle de Bohr (1913), résolution simplifiée par l'équation de Schrödinger (1926), spectre de Balmer et relation de Ritz, corrections relativistes de Sommerfeld et constante de structure fine (1916), résolution interférométrique d'un doublet spectral (interféromètre de Michelson, expérience de 1887), interaction spin-orbite (1925) et structure hyperfine du niveau fondamental (raie à 21 cm).

**7 parties quasi indépendantes, 40 questions** :

- **Partie I (Q1–Q8)** : modèle historique de Bohr de l'atome d'hydrogène (force de Coulomb, théorème de la quantité de mouvement, théorème du viriel, quantification de Bohr, rayon de Bohr, niveaux d'énergie) ;
- **Partie II (Q9–Q12)** : états stationnaires et résolution simplifiée de l'équation de Schrödinger restreinte à des cercles de rayon quantifié ;
- **Partie III (Q13–Q14)** : énergie du photon émis, relation de Ritz, série de Balmer et comparaison aux valeurs expérimentales de 1885 ;
- **Partie IV (Q15–Q20)** : constante de structure fine, niveaux de Sommerfeld, structure fine de la raie Hα, doublet observé par Michelson et Morley ;
- **Partie V (Q21–Q29)** : interféromètre de Michelson en lame d'air, franges d'égale inclination, brouillage périodique d'un doublet, calcul de la longueur des bras de l'interféromètre de 1887 ;
- **Partie VI (Q30–Q35)** : champ magnétique ressenti par l'électron, énergie spin-orbite, expérience de Stern et Gerlach, couplage spin-orbite et précession de Thomas ;
- **Partie VII (Q36–Q40)** : raie à 21 cm, magnétons de Bohr et nucléaire, estimation classique puis quantique de l'écart hyperfin, définition de la seconde.

Les constantes fondamentales sont données avec 5 chiffres significatifs en début d'énoncé. Les applications numériques sont menées avec **4 chiffres significatifs de Q1 à Q17**, puis **3 chiffres significatifs à partir de Q18**.

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les figures 1, 2, 3 et le schéma 1 sont des images. Pour les questions qui s'y appuient (notamment Q18, Q22, Q23, Q29), la méthode et la réponse déductible du texte sont données, la limite est signalée (voir la revue).

## Partie I — Modèle historique de Bohr de l'atome d'hydrogène (1913)

### Q1
#### Solution
L'interaction gravitationnelle étant négligée, il ne reste que l'interaction électrostatique entre le proton (+e) et l'électron (−e), attractive, décrite par la loi de Coulomb :

$$
\boxed{\vec{F} = -\frac{e^2}{4\pi\varepsilon_0 r^2}\,\vec{u_r}}
$$

### Q2
#### Solution
Théorème de la quantité de mouvement dans le référentiel galiléen du laboratoire où le proton est immobile en O. Le mouvement étant circulaire uniforme de rayon r, l'accélération est $-v^2/r\,\vec{u_r}$ ; en projection sur $\vec{u_r}$ :

$$
-m_e\frac{v^2}{r} = -\frac{e^2}{4\pi\varepsilon_0 r^2}
$$

d'où la norme de la vitesse :

$$
v = \sqrt{\frac{e^2}{4\pi\varepsilon_0 m_e r}}
$$

$$
\boxed{v = \frac{e}{\sqrt{4\pi\varepsilon_0 m_e r}}}
$$

### Q3
#### Solution
Énergie potentielle électrostatique (nulle à l'infini) :

$$
E_p = -\frac{e^2}{4\pi\varepsilon_0 r}
$$

Énergie cinétique, avec la vitesse de Q2 :

$$
E_c = \frac{1}{2}m_e v^2 = \frac{e^2}{8\pi\varepsilon_0 r}
$$

d'où la relation du viriel :

$$
\boxed{E_c = -\frac{E_p}{2}}
$$

### Q4
#### Solution
Moment cinétique en O :

$$
L = \lVert \overrightarrow{OM}\wedge m_e\vec{v}\rVert = m_e v r
$$

En remplaçant v par l'expression de Q2 :

$$
\boxed{L = e\sqrt{\frac{m_e r}{4\pi\varepsilon_0}}}
$$

### Q5
#### Solution
La condition de quantification de Bohr $L = n\hbar$ (n entier strictement positif) donne :

$$
e\sqrt{\frac{m_e r_n}{4\pi\varepsilon_0}} = n\hbar
$$

$$
r_n = \frac{4\pi\varepsilon_0\hbar^2}{m_e e^2}\,n^2
$$

$$
\boxed{r_n = a_B\,n^2}
$$

avec le rayon de Bohr :

$$
\boxed{a_B = \frac{4\pi\varepsilon_0\hbar^2}{m_e e^2}}
$$

### Q6
#### Solution
L'énergie mécanique vaut $E_n = E_c + E_p = E_p/2$ (Q3), soit :

$$
E_n = -\frac{e^2}{8\pi\varepsilon_0 r_n}
$$

En remplaçant $r_n$ par $a_B n^2$ :

$$
E_n = -\frac{m_e e^4}{32\pi^2\varepsilon_0^2\hbar^2 n^2}
$$

Or la constante de Rydberg donnée vaut $R_y = \dfrac{m_e}{2\hbar^2}\left(\dfrac{e^2}{4\pi\varepsilon_0}\right)^2 = \dfrac{m_e e^4}{32\pi^2\varepsilon_0^2\hbar^2}$, donc :

$$
\boxed{E_n = -\frac{R_y}{n^2}}
$$

### Q7
#### Solution
Le rayon de Bohr $a_B$ est le **rayon de la première orbite de Bohr (n = 1)**, c'est-à-dire la distance électron–proton de l'état fondamental dans le modèle de Bohr.

$$
a_B = 5{,}2919\times10^{-11}\ \text{m}
$$

$$
\boxed{a_B = 52{,}92\ \text{pm}}
$$

$$
R_y = \frac{2{,}1799\times10^{-18}\ \text{J}}{1{,}6022\times10^{-19}\ \text{J/eV}}
$$

$$
\boxed{R_y = 13{,}61\ \text{eV}}
$$

### Q8
#### Solution
En injectant $r = r_n = a_B n^2$ dans l'expression de Q2 :

$$
v_n = \frac{1}{n}\sqrt{\frac{e^2}{4\pi\varepsilon_0 m_e a_B}}
$$

Comme $\dfrac{e^2}{4\pi\varepsilon_0 m_e a_B} = \dfrac{2R_y}{m_e}$ (à partir des expressions de $a_B$ et $R_y$) :

$$
\boxed{v_n = \frac{1}{n}\sqrt{\frac{2R_y}{m_e}}}
$$

Valeur numérique pour n = 1 :

$$
v_1 = \sqrt{\frac{2\times2{,}1799\times10^{-18}}{9{,}1094\times10^{-31}}}
$$

$$
\boxed{v_1 = 2{,}188\times10^{6}\ \text{m}\cdot\text{s}^{-1}}
$$

Rapport à la vitesse de la lumière :

$$
\frac{v_1}{c} = \frac{2{,}188\times10^{6}}{2{,}9979\times10^{8}}
$$

$$
\frac{v_1}{c} = 7{,}297\times10^{-3} \ll 1
$$

**Le mouvement n'est pas relativiste** ($v_1 \approx c/137$).

## Partie II — Une résolution simplifiée de l'atome de Bohr par l'équation de Schrödinger (1926)

### Q9
#### Solution
En posant $\psi(\vec{r},t) = \kappa(\vec{r})e^{-iEt/\hbar}$, l'équation de Schrödinger $i\hbar\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m_e}\Delta\psi + E_p\psi$ donne, après simplification par $e^{-iEt/\hbar}$ :

$$
\boxed{-\frac{\hbar^2}{2m_e}\Delta\kappa + E_p\,\kappa = E\,\kappa}
$$

(équation de Schrödinger indépendante du temps).

### Q10
#### Solution
Avec la contrainte r = R, l'énergie potentielle électrostatique de Q3 devient :

$$
\boxed{E_p = -\frac{e^2}{4\pi\varepsilon_0 R}}
$$

### Q11
#### Solution
Dans le plan z = 0 avec r = R fixé, le Laplacien se réduit à $\Delta\kappa = \frac{1}{R^2}\frac{d^2\kappa}{d\theta^2}$. L'équation de Q9 devient :

$$
-\frac{\hbar^2}{2m_e R^2}\frac{d^2\kappa}{d\theta^2} + E_p\kappa = E\kappa
$$

D'après Q3, $E_p = 2E$, donc :

$$
\boxed{\frac{\hbar^2}{2m_e R^2}\frac{d^2\kappa}{d\theta^2} = E\,\kappa}
$$

Les états liés vérifient E < 0, avec $E = E_p/2 = -\dfrac{e^2}{8\pi\varepsilon_0 R}$. En posant $\eta^2 = \dfrac{m_e R e^2}{4\pi\varepsilon_0\hbar^2}$ (soit $\eta^2 = -\dfrac{2m_eR^2E}{\hbar^2}$), l'équation s'écrit $\kappa'' = -\eta^2\kappa$, d'où :

$$
\boxed{\kappa(\theta) = A\cos(\eta\theta) + B\sin(\eta\theta)}
$$

### Q12
#### Solution
La périodicité $\kappa(\theta+2\pi) = \kappa(\theta)$ impose $\eta\cdot2\pi = 2n\pi$, soit $\eta = n$ avec n entier strictement positif. On en déduit :

$$
R_n = \frac{4\pi\varepsilon_0\hbar^2}{m_e e^2}n^2
$$

$$
\boxed{R_n = a_B n^2}
$$

et, avec $E_n = -\dfrac{e^2}{8\pi\varepsilon_0 R_n}$ :

$$
\boxed{E_n = -\frac{R_y}{n^2}}
$$

**Commentaire** : on retrouve exactement les rayons et les niveaux d'énergie du modèle de Bohr. La condition de périodicité de la fonction d'onde sur le cercle est équivalente à la condition de quantification de Bohr ($L = n\hbar$) : ce modèle simplifié redonne le spectre de Bohr.

## Partie III — Spectre de raies de l'hydrogène

### Q13
#### Solution
L'énergie du photon émis lors d'une transition de $E_{sup}$ vers $E_{inf}$ vaut :

$$
E_\gamma = h\nu = \frac{hc}{\lambda} = E_{sup} - E_{inf}
$$

Pour l'atome d'hydrogène, avec $E_n = -R_y/n^2$ et $n' < n$ :

$$
\frac{hc}{\lambda_{nn'}} = E_n - E_{n'}
$$

$$
E_n - E_{n'} = R_y\left(\frac{1}{n'^2}-\frac{1}{n^2}\right)
$$

d'où la relation de Ritz :

$$
\frac{1}{\lambda_{nn'}} = R_H\left(\frac{1}{n'^2}-\frac{1}{n^2}\right)
$$

$$
\boxed{R_H = \frac{R_y}{hc}}
$$

### Q14
#### Solution
Avec $R_H = 1{,}0974\times10^{7}\ \text{m}^{-1}$ (soit $R_y/(hc)$ avec les constantes de l'énoncé), et $n' = 2$ :

| Raie | Transition | $\lambda_{Ritz}$ (nm) | $\lambda_{exp}$ 1885 (nm) | Compatible ? |
|---|---|---|---|---|
| Hα | 3 → 2 | 656,1 | 656,3 ± 0,3 | oui |
| Hβ | 4 → 2 | 486,0 | 486,1 ± 0,2 | oui |
| Hγ | 5 → 2 | 433,9 | 434,0 ± 0,2 | oui |
| Hδ | 6 → 2 | 410,1 | 410,2 ± 0,2 | oui |

Détail du calcul : par exemple Hα (n = 3, n' = 2) : $\frac{1}{\lambda} = \frac{5R_H}{36}$, soit $\lambda = 656{,}1$ nm.

**Les intervalles d'incertitude expérimentaux englobent les quatre valeurs de Ritz** : la formule de Ritz est en accord avec les mesures de 1885.

## Partie IV — Corrections relativistes de Sommerfeld (1916) : introduction de la constante de structure fine

### Q15
#### Solution
D'après Q8, $v_1 = \sqrt{2R_y/m_e}$. Avec $R_y = \dfrac{m_e}{2\hbar^2}\left(\dfrac{e^2}{4\pi\varepsilon_0}\right)^2$, on obtient $\dfrac{2R_y}{m_e} = \dfrac{e^4}{(4\pi\varepsilon_0)^2\hbar^2}$, donc :

$$
v_1 = \frac{e^2}{4\pi\varepsilon_0\hbar}
$$

d'où :

$$
\alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c}
$$

$$
\boxed{\alpha = \frac{v_1}{c}}
$$

$\alpha$ est le rapport de deux vitesses : elle est **sans dimension**.

### Q16
#### Solution

$$
\alpha = \frac{v_1}{c}
$$

$$
\alpha = \frac{2{,}188\times10^{6}}{2{,}9979\times10^{8}}
$$

$$
\boxed{\alpha = 7{,}297\times10^{-3}}
$$

$$
\boxed{\frac{1}{\alpha} = 137{,}0}
$$

### Q17
#### Solution
La formule de Sommerfeld est :

$$
E_{n,l} = -\frac{R_y}{n^2}\left[1 + \frac{\alpha^2}{n^2}\left(\frac{n}{l+1/2}-\frac{3}{4}\right)\right]
$$

Lorsque $\alpha \to 0$, $E_{n,l} \to -R_y/n^2 = E_n$ : **la formule de Sommerfeld redonne celle de Bohr**, et la correction est de l'ordre de $\alpha^2/n^2 \approx 5\times10^{-5}$ en relatif (car $\alpha \approx 1/137$). Chaque niveau n de Bohr est ainsi décomposé en **n sous-niveaux** ($l = 0, 1, \dots, n-1$) : c'est la **structure fine**.

- niveau n = 2 : **2 sous-niveaux** (l = 0 et l = 1) ;
- niveau n = 3 : **3 sous-niveaux** (l = 0, 1 et 2).

### Q18
#### Solution
Sur la partie droite de la figure 2, le niveau n = 2 est décomposé en (2,0) et (2,1), et le niveau n = 3 en (3,0), (3,1) et (3,2) ; la raie Hα résulte des transitions depuis les sous-niveaux de n = 3 vers ceux de n = 2.

$$
E_{2,1} = -\frac{R_y}{4}\left[1 + \frac{\alpha^2}{4}\left(\frac{2}{3/2}-\frac{3}{4}\right)\right]
$$

$$
E_{2,1} = -\frac{R_y}{4}\left[1 + \frac{7\alpha^2}{48}\right]
$$

$$
E_{2,0} = -\frac{R_y}{4}\left[1 + \frac{\alpha^2}{4}\left(\frac{2}{1/2}-\frac{3}{4}\right)\right]
$$

$$
E_{2,0} = -\frac{R_y}{4}\left[1 + \frac{13\alpha^2}{16}\right]
$$

$$
\Delta E_f = E_{2,1} - E_{2,0} = -\frac{R_y\alpha^2}{16}\left(\frac{7}{12}-\frac{13}{4}\right)
$$

$$
\boxed{\Delta E_f = E_{2,1} - E_{2,0} = \frac{R_y\,\alpha^2}{6}}
$$

Application numérique (3 chiffres significatifs à partir de Q18), avec $\alpha^2 = (7{,}297\times10^{-3})^2 = 5{,}325\times10^{-5}$ :

$$
\Delta E_f = \frac{2{,}1799\times10^{-18}\times5{,}325\times10^{-5}}{6}
$$

$$
\Delta E_f = 1{,}93\times10^{-23}\ \text{J}
$$

$$
\boxed{\Delta E_f = 1{,}21\times10^{-4}\ \text{eV}}
$$

### Q19
#### Solution
Transition (a) : (3,1) → (2,0) : $hc\sigma_a = E_{3,1} - E_{2,0}$.
Transition (b) : (3,1) → (2,1) : $hc\sigma_b = E_{3,1} - E_{2,1}$.
Par différence :

$$
hc(\sigma_a - \sigma_b) = E_{2,1} - E_{2,0}
$$

$$
hc(\sigma_a - \sigma_b) = \Delta E_f
$$

$$
\boxed{\Delta\sigma = \sigma_a - \sigma_b = \frac{\Delta E_f}{hc}}
$$

Application numérique :

$$
\Delta\sigma = \frac{1{,}935\times10^{-23}}{6{,}6261\times10^{-34}\times2{,}9979\times10^{8}}
$$

$$
\Delta\sigma = 97{,}4\ \text{m}^{-1}
$$

$$
\boxed{\Delta\sigma = 0{,}974\ \text{cm}^{-1}}
$$

### Q20
#### Solution
Longueur d'onde moyenne du doublet : $\lambda = 1/\sigma_m = 656{,}3$ nm : le doublet Hα est **rouge**.

Écart relatif en nombre d'onde :

$$
\frac{\Delta\sigma_{exp}}{\sigma_m} = \frac{0{,}360}{15237{,}40} = 2{,}36\times10^{-5}
$$

Pour le doublet jaune du sodium ($\lambda_1 = 589{,}0$ nm, $\lambda_2 = 589{,}6$ nm), avec $\Delta\lambda = 0{,}6$ nm et $\lambda \approx 589{,}3$ nm :

$$
\Delta\sigma_{Na} \approx \frac{\Delta\lambda}{\lambda^2}
$$

$$
\Delta\sigma_{Na} = \frac{0{,}6\times10^{-9}}{(589{,}3\times10^{-9})^2}
$$

$$
\Delta\sigma_{Na} = 1{,}73\times10^{3}\ \text{m}^{-1}
$$

$$
\sigma_{m,Na} = \frac{1}{589{,}3\times10^{-9}\ \text{m}}
$$

$$
\sigma_{m,Na} = 1{,}697\times10^{4}\ \text{cm}^{-1}
$$

$$
\frac{\Delta\sigma_{Na}}{\sigma_{m,Na}} = \frac{17{,}3}{1{,}697\times10^{4}}
$$

$$
\boxed{\frac{\Delta\sigma_{Na}}{\sigma_{m,Na}} = 1{,}02\times10^{-3}}
$$

L'écart relatif du doublet Hα ($2{,}36\times10^{-5}$) est environ **43 fois plus faible** que celui du doublet du sodium ($1{,}02\times10^{-3}$) : il est beaucoup plus difficile à résoudre avec un spectroscope classique, d'où le recours à l'interférométrie (partie V).

## Partie V — Résolution interférométrique d'un doublet spectral

### Q21
#### Solution
Le groupe Ls est constitué de deux lames de même matériau et de même épaisseur : la **lame séparatrice** (semi-réfléchissante, semi-argentée), qui divise le faisceau incident en deux, et la **lame compensatrice** (verre simple, sans dépôt réfléchissant).

Nécessité pratique : le rayon réfléchi vers M1 traverse le verre de la séparatrice une seule fois, tandis que le rayon transmis vers M2 le traverse trois fois ; la compensatrice ajoute deux traversées de verre au bras de M1, de sorte que **les deux bras traversent la même épaisseur de verre** (trois fois chacun). Cette compensation est indispensable pour observer des franges nettes en lumière blanche (achromatisme) et avec une source étendue.

### Q22
#### Solution
Tracé (construction raisonnée, sans rapporteur, en utilisant les symétries par rapport à Ls et les reports de longueurs le long des axes, avec SO = OH1 = 2 OH2) :

```text
          y
          │
     M2 ─ H2        (r1) : S → O → H2 → O → (réfléchi sur Ls) → vers Lp
          │         (r2) : S → O → H1 → O → (transmis par Ls) → vers Lp
          O ───────── H1 ────────────────────────────────→ x
         /│ Ls à 45°
        / │          M1 (miroir plan ⊥ Ox en H1)    Lp    E (plan focal, C)
       S  (r)
```

- le rayon (r) émis par S arrive en O sur Ls sous incidence 45° ;
- (r1), composante réfléchie en O, est dirigée vers M2 (perpendiculaire à Oy en H2), réfléchie en H2 (incidence normale), revient en O puis est réfléchie par Ls vers la sortie ;
- (r2), composante transmise en O, est dirigée vers M1 (perpendiculaire à Ox en H1), réfléchie en H1 (incidence normale), revient en O puis est transmise à travers Ls vers la sortie ;
- **les deux rayons émergents (r1) et (r2) sont parallèles** et dirigés vers Lp, qui les focalise en un même point de son plan focal image.

### Q23
#### Solution
Le miroir fictif M′1 est l'image de M1 par réflexion sur la lame Ls : comme M1 est perpendiculaire à Ox en H1, M′1 est perpendiculaire à Oy, à la distance OH1 de O sur l'axe Oy. Comme OH1 = 2 OH2, M′1 se trouve au-delà de M2, à la distance OH1 − OH2 = OH2 de M2.

La « lame d'air » est donc la lame d'air comprise entre les plans parallèles M2 et M′1, d'épaisseur :

$$
e = OH_1 - OH_2
$$

$$
\boxed{e = OH_2}
$$

Le point Q1 est l'intersection du plan de M′1 avec les prolongements fictifs de (r1) et de (r2) (qui se coupent en Q1). Après la lentille Lp, deux rayons parallèles faisant l'angle i avec l'axe optique convergent en un point du plan focal image de Lp, situé à la distance $f'\tan i$ du foyer image C.

### Q24
#### Solution
Les franges observées sur l'écran E sont des **anneaux circulaires centrés sur C**. On les nomme **franges d'égale inclination** (franges de Haidinger), localisées à l'infini.

### Q25
#### Solution
Au centre C de l'écran (incidence normale sur la lame d'air, d'indice n = 1), la différence de marche vaut deux fois l'épaisseur de la lame d'air :

$$
\boxed{\delta(C) = 2e}
$$

### Q26
#### Solution
L'ordre d'interférence en C pour chaque radiation vaut p = δσ. Au centre, δ = 2e :

$$
p_1 = 2e\,\sigma_1
$$

$$
p_2 = 2e\,\sigma_2
$$

### Q27
#### Solution
Il y a brouillage en C lorsque les ordres diffèrent d'un demi-entier (les anneaux brillants d'une radiation coïncident avec les anneaux sombres de l'autre) :

$$
p_1 - p_2 = k + \frac{1}{2}, \quad k \in \mathbb{Z}
$$

Comme $p_1 - p_2 = \delta(\sigma_1-\sigma_2) = 2e\,\Delta\sigma$, deux situations de brouillage consécutives correspondent à $\Delta(2e\Delta\sigma) = 1$, soit une variation de différence de marche :

$$
\boxed{D\delta = \frac{1}{\Delta\sigma}}
$$

Ce sont les **brouillages périodiques** observés lors du déplacement du miroir mobile (la figure d'interférences entière perd périodiquement en visibilité).

Application numérique au doublet Hα ($\Delta\sigma_{exp} = 0{,}360\ \text{cm}^{-1}$) : la variation d'épaisseur de la lame d'air entre deux brouillages consécutifs vaut $D_e = D\delta/2$ :

$$
D_e = \frac{1}{2\Delta\sigma}
$$

$$
D_e = \frac{1}{2\times0{,}360\ \text{cm}^{-1}}
$$

$$
\boxed{D_e = 1{,}39\ \text{cm}}
$$

(soit 13,9 mm).

### Q28
#### Solution
Un déplacement d du miroir mobile fait varier la différence de marche δ de 2d ; le nombre de brouillages balayés vaut donc $2d\,\Delta\sigma$. Avec 3 brouillages de chaque côté du contact optique pour un déplacement $d = L_0/160$ de part et d'autre :

$$
2\,\frac{L_0}{160}\,\Delta\sigma = 3
$$

$$
L_0 = \frac{3\times160}{2\,\Delta\sigma}
$$

$$
L_0 = \frac{240}{36{,}0\ \text{m}^{-1}}
$$

$$
\boxed{L_0 \approx 6{,}67\ \text{m}}
$$

($\Delta\sigma = 0{,}360\ \text{cm}^{-1} = 36{,}0\ \text{m}^{-1}$.)

### Q29
#### Solution
Sur la figure 3, chaque bras est replié par réflexions multiples entre miroirs : le faisceau traverse chaque bras environ 5 fois une distance de l'ordre de 1,1–1,3 m (table de 130 × 110 cm), soit un bras effectif $L_0 \approx 5\times1{,}2\ \text{m} \approx 6$ m. L'ordre de grandeur obtenu (quelques mètres) est **en accord** avec $L_0 \approx 6{,}67$ m trouvé en Q28. (Comptage approché sur une figure non OCRisée — limite signalée dans la revue.)

## Partie VI — Calcul d'une structure fine par l'interaction spin-orbite

### Q30
#### Solution
Moment cinétique orbital en O de l'électron :

$$
\vec{L} = \overrightarrow{OM}\wedge m_e\vec{v}
$$

$$
\vec{L} = r\vec{u_r}\wedge m_e v\vec{u_\theta}
$$

$$
\boxed{\vec{L} = m_e r v\,\vec{u_z}}
$$

### Q31
#### Solution
Dans le référentiel de l'électron, le proton (+e) décrit un cercle de rayon r à la vitesse v, ce qui équivaut à une spire circulaire de courant $I = e/T = ev/(2\pi r)$. Le champ magnétique ressenti par l'électron (au centre de la spire, formule de l'énoncé) vaut :

$$
\vec{B} = \frac{\mu_0 I}{2r}\vec{u_z}
$$

$$
\boxed{\vec{B} = \frac{\mu_0 e v}{4\pi r^2}\,\vec{u_z}}
$$

Avec $\vec{L} = m_e r v\,\vec{u_z}$ (Q30), soit $v = L/(m_e r)$ :

$$
\boxed{\vec{B} = \frac{\mu_0 e}{4\pi m_e r^3}\,\vec{L}}
$$

### Q32
#### Solution
L'énergie d'interaction du moment magnétique de spin $\vec{\mu_s} = g_e\gamma_e\vec{S}$ avec $\vec{B}$ vaut $E_{SO} = -\vec{\mu_s}\cdot\vec{B}$, soit :

$$
E_{SO} = -g_e\gamma_e\,\vec{S}\cdot\vec{B}
$$

$$
E_{SO} = -g_e\gamma_e\frac{\mu_0 e}{4\pi m_e r^3}\,\vec{S}\cdot\vec{L}
$$

Avec $\gamma_e = -e/(2m_e)$ :

$$
E_{SO} = \frac{g_e\mu_0 e^2}{8\pi m_e^2 r^3}\,\vec{L}\cdot\vec{S}
$$

Puis $\dfrac{e^2}{m_e^2} = 4\gamma_e^2$ et l'identité $\gamma_e^2 = \dfrac{2\pi\alpha^2 R_y a_B^3}{\mu_0\hbar^2}$ (conséquence des définitions de $\alpha$, $R_y$, $a_B$ et de $\mu_0\varepsilon_0 c^2 = 1$), qui donne $\dfrac{\mu_0 e^2}{8\pi m_e^2} = \dfrac{\mu_0\gamma_e^2}{2\pi} = \dfrac{\alpha^2 R_y a_B^3}{\hbar^2}$ :

$$
\boxed{E_{SO} = g_e\alpha^2 R_y\left(\frac{a_B}{r}\right)^{3}\frac{\vec{L}\cdot\vec{S}}{\hbar^2}}
$$

### Q33
#### Solution
C'est l'**expérience de Stern et Gerlach (1922)** : un faisceau d'atomes d'argent (Ag), dont le moment magnétique provient d'un électron 5s célibataire, est envoyé à travers un électroaimant produisant un champ magnétique fortement inhomogène. Au lieu d'une tache continue, le faisceau se scinde en **deux taches discrètes** sur l'écran : le moment magnétique de l'atome — et donc son moment cinétique — est **quantifié en projection** selon l'axe du champ, avec deux valeurs possibles ($\pm\hbar/2$), ce qui révéla le spin 1/2 de l'électron.

### Q34
#### Solution
**Commentaire** : en mécanique quantique, la distance r n'est plus fixée ; il faut remplacer le facteur $(a_B/r)^3$, evaluated classiquement en $r = a_B$, par sa **valeur moyenne sur la densité de probabilité** $|\psi_{n,l}|^2$ :

$$
\left\langle\left(\frac{a_B}{r}\right)^3\right\rangle = \iiint |\psi_{n,l}(\vec{r})|^2\left(\frac{a_B}{r}\right)^3 d^3r
$$

Calcul pour n = 2, l = 1, avec la fonction d'onde 2p $\psi_{2,1}(\vec{r}) = \dfrac{1}{(4a_B)^{3/2}\sqrt{\pi a_B}}\dfrac{r}{a_B}\sin\theta\,e^{-r/2a_B}$ et $d^3r = r^2\sin\theta\,dr\,d\theta\,d\phi$ :

$$
|\psi_{2,1}|^2 = \frac{r^2\sin^2\theta\,e^{-r/a_B}}{64\pi a_B^5}
$$

$$
\left\langle\left(\frac{a_B}{r}\right)^3\right\rangle = \frac{a_B^3}{64\pi a_B^5}\int_0^\infty r\,e^{-r/a_B}dr\int_0^\pi\sin^3\theta\,d\theta\int_0^{2\pi}d\phi
$$

Avec les intégrales données dans l'énoncé, $\int_0^\infty r\,e^{-r/a_B}dr = a_B^2$ et $\int_0^\pi\sin^3\theta\,d\theta = 4/3$ :

$$
\left\langle\left(\frac{a_B}{r}\right)^3\right\rangle = \frac{1}{64\pi a_B^2}\times a_B^2\times\frac{4}{3}\times2\pi
$$

$$
\boxed{\left\langle\left(\frac{a_B}{r}\right)^3\right\rangle_{n=2,\,l=1} = \frac{1}{24}}
$$

### Q35
#### Solution
Pour n = 2, les états (2, l, j) possibles sont : **(2,0,1/2)**, **(2,1,1/2)** et **(2,1,3/2)** (soit 4 états en comptant les deux projections du spin).

Avec $\vec{L}\cdot\vec{S} = \dfrac{\hbar^2}{2}\left[j(j+1)-l(l+1)-s(s+1)\right]$ et $s = 1/2$, et $\langle(a_B/r)^3\rangle = 1/24$ pour l = 1 (Q34) :

$$
E_{SO}(2,0,\tfrac12) = 0
$$

(car $j(j+1)-l(l+1)-s(s+1) = 3/4 - 0 - 3/4 = 0$),

$$
E_{SO}(2,1,\tfrac12) = g_e\alpha^2 R_y\times\frac{1}{24}\times\frac{1}{\hbar^2}\times(-\hbar^2)
$$

$$
\boxed{E_{SO}(2,1,\tfrac12) = -\frac{g_e\alpha^2 R_y}{24}}
$$

$$
E_{SO}(2,1,\tfrac32) = g_e\alpha^2 R_y\times\frac{1}{24}\times\frac{1}{\hbar^2}\times\frac{\hbar^2}{2}
$$

$$
\boxed{E_{SO}(2,1,\tfrac32) = +\frac{g_e\alpha^2 R_y}{48}}
$$

D'où :

$$
\boxed{\Delta E_{SO,\,n=2} = E_{SO}^{max} - E_{SO}^{min} = \frac{g_e\alpha^2 R_y}{16}}
$$

Après la correction de Thomas (facteur 1/2, effet relativiste de précession) :

$$
\Delta E_{SO,\,n=2}^{\text{Thomas}} = \frac{g_e\alpha^2 R_y}{32}
$$

$$
\boxed{\Delta E_{SO,\,n=2}^{\text{Thomas}} = 4{,}53\times10^{-5}\ \text{eV}}
$$

**Comparaison avec Q18** : $\Delta E_f = R_y\alpha^2/6 = 1{,}21\times10^{-4}$ eV. Les deux écarts sont du même ordre de grandeur, de l'ordre de $\alpha^2 R_y$ (correction relativiste d'ordre $\alpha^2$ par rapport à la structure grossière $-R_y/n^2$), mais les préfacteurs diffèrent (1/6 contre $g_e/32 \approx 1/16$) : les deux modèles étant simplifiés, seul le traitement exact (équation de Dirac) donne le résultat définitif.

## Partie VII — Encore plus fin (!) : la structure hyperfine du niveau fondamental de l'atome d'hydrogène

### Q36
#### Solution
Morrison et Cocconi (1959) ont suggéré **1420 MHz** parce que c'est la fréquence de la raie hyperfine de l'hydrogène neutre (λ ≈ 21 cm) : l'hydrogène étant l'élément le plus abondant de l'univers et la fenêtre radio (~21 cm) traversant la poussière galactique (contrairement à la lumière visible), cette raie est observable dans toute la Galaxie ; elle sert aussi d'unité naturelle de longueur et de fréquence (plaque de Pioneer, programme SETI). Vérification : $\nu = c/\lambda = 2{,}9979\times10^{8}/0{,}211 = 1{,}42\times10^{9}$ Hz ≈ 1420 MHz.

Écart en énergie entre les deux niveaux hyperfins :

$$
\Delta E_{hf,exp} = h\nu = \frac{hc}{\lambda}
$$

$$
\Delta E_{hf,exp} = \frac{6{,}6261\times10^{-34}\times2{,}9979\times10^{8}}{0{,}211}
$$

$$
\Delta E_{hf,exp} = 9{,}41\times10^{-25}\ \text{J}
$$

$$
\boxed{\Delta E_{hf,exp} = 5{,}88\times10^{-6}\ \text{eV}}
$$

### Q37
#### Solution
Dans le Système International, l'unité de moment magnétique est le **ampère mètre carré** (A·m², équivalent à J/T).

Magnéton de Bohr :

$$
\mu_B = \frac{e\hbar}{2m_e}
$$

$$
\mu_B = \frac{1{,}6022\times10^{-19}\times1{,}0546\times10^{-34}}{2\times9{,}1094\times10^{-31}}
$$

$$
\boxed{\mu_B = 9{,}27\times10^{-24}\ \text{A}\cdot\text{m}^2}
$$

Magnéton nucléaire :

$$
\mu_N = \frac{e\hbar}{2m_p}
$$

$$
\mu_N = \frac{1{,}6022\times10^{-19}\times1{,}0546\times10^{-34}}{2\times1{,}6726\times10^{-27}}
$$

$$
\boxed{\mu_N = 5{,}05\times10^{-27}\ \text{A}\cdot\text{m}^2}
$$

(Les projections des moments de spin valent $\pm g_e\mu_B/2$ pour l'électron et $\pm g_p\mu_N/2$ pour le proton.)

### Q38
#### Solution
En assimilant l'électron et le proton à deux dipôles magnétiques ponctuels $\mu_B$ et $\mu_N$ séparés par la distance $a_B$, l'énergie d'interaction dipôle–dipôle s'écrit :

$$
\boxed{\Delta E_{hf,classique} \sim \frac{\mu_0\mu_B\mu_N}{4\pi a_B^3}}
$$

Application numérique :

$$
\Delta E_{hf,classique} = \frac{10^{-7}\times9{,}274\times10^{-24}\times5{,}051\times10^{-27}}{(5{,}2919\times10^{-11})^3}
$$

$$
\Delta E_{hf,classique} = 3{,}16\times10^{-26}\ \text{J}
$$

(soit environ $1{,}97\times10^{-7}$ eV).

### Q39
#### Solution
La résolution de l'équation de Schrödinger donne $\Delta E_{hf} = \frac{16}{3}\Delta E_{hf,classique}$ :

$$
\Delta E_{hf} = \frac{16}{3}\times3{,}161\times10^{-26}
$$

$$
\Delta E_{hf} = 1{,}69\times10^{-25}\ \text{J}
$$

$$
\boxed{\Delta E_{hf} = 1{,}05\times10^{-6}\ \text{eV}}
$$

La valeur expérimentale (Q36) vaut $5{,}88\times10^{-6}$ eV : le calcul donne le **bon ordre de grandeur** (quelques µeV), donc il est cohérent comme estimation, mais il sous-estime la valeur expérimentale d'un facteur ≈ 5,6 — attendu, car le modèle classique (dipôles ponctuels à la distance $a_B$) est rudimentaire ; les facteurs de Landé et la moyenne quantique sur la fonction d'onde, pris en compte par le traitement exact, expliquent l'écart.

### Q40
#### Solution
C'est la **seconde** : depuis 1967, l'unité de temps du SI est définie par la transition hyperfine de l'état fondamental de l'atome de césium 133, dont la fréquence est fixée par convention à exactement 9 192 631 770 Hz.

## Bilan

- **Partie I (Bohr)** : loi de Coulomb ; théorème de la quantité de mouvement sur l'orbite circulaire ($m_ev^2/r = e^2/(4\pi\varepsilon_0 r^2)$) ; viriel $E_c = -E_p/2$ ; $L = e\sqrt{m_e r/(4\pi\varepsilon_0)}$ ; quantification $L = n\hbar$ → $r_n = a_B n^2$, $a_B = 4\pi\varepsilon_0\hbar^2/(m_ee^2) = 52{,}92$ pm ; $E_n = -R_y/n^2$, $R_y = 13{,}61$ eV ; $v_n = \frac{1}{n}\sqrt{2R_y/m_e}$, $v_1 = 2{,}188\times10^6$ m/s (non relativiste, $v_1/c = 7{,}3\times10^{-3}$).
- **Partie II (Schrödinger simplifié)** : équation indépendante du temps ; sur le cercle de rayon R, $\Delta\kappa = \kappa''/R^2$ ; avec $E_p = 2E$, $\kappa'' = -\eta^2\kappa$, $\eta^2 = m_eRe^2/(4\pi\varepsilon_0\hbar^2)$ ; périodicité → $\eta = n$ → mêmes $R_n = a_Bn^2$ et $E_n = -R_y/n^2$ que Bohr.
- **Partie III (spectre)** : $E_\gamma = hc/\lambda = E_{sup}-E_{inf}$ ; relation de Ritz $1/\lambda = R_H(1/n'^2-1/n^2)$, $R_H = R_y/(hc) = 1{,}0974\times10^7$ m⁻¹ ; série de Balmer (n' = 2) : Hα 656,1 nm, Hβ 486,0 nm, Hγ 433,9 nm, Hδ 410,1 nm — toutes compatibles avec les mesures de 1885.
- **Partie IV (structure fine)** : $\alpha = e^2/(4\pi\varepsilon_0\hbar c) = v_1/c = 7{,}297\times10^{-3}$, $1/\alpha = 137{,}0$ (sans dimension) ; Sommerfeld : $E_{n,l} = -\frac{R_y}{n^2}[1+\frac{\alpha^2}{n^2}(\frac{n}{l+1/2}-\frac{3}{4})]$, qui redonne Bohr pour $\alpha\to0$ et décompose chaque niveau n en n sous-niveaux ; $\Delta E_f = E_{2,1}-E_{2,0} = R_y\alpha^2/6 = 1{,}21\times10^{-4}$ eV ; $\Delta\sigma = \Delta E_f/(hc) = 0{,}974$ cm⁻¹ ; doublet Hα rouge (656,3 nm), écart relatif $2{,}36\times10^{-5}$, ≈ 43 fois plus serré que le doublet du sodium.
- **Partie V (Michelson)** : séparatrice + compensatrice (même épaisseur de verre des deux côtés) ; lame d'air équivalente entre M2 et M′1 (image de M1), épaisseur e ; franges d'égale inclination (anneaux centrés sur C) ; $\delta(C) = 2e$ ; brouillage quand $p_1-p_2 = k+1/2$, soit $D\delta = 1/\Delta\sigma$ entre deux brouillages, d'où $D_e = 1/(2\Delta\sigma) = 1{,}39$ cm pour Hα ; interféromètre de 1887 : $L_0 = 6{,}67$ m (Q28), cohérent avec l'estimation de quelques mètres lue sur la figure 3 (Q29).
- **Partie VI (spin-orbite)** : $\vec{L} = m_e r v\,\vec{u_z}$ ; champ ressenti $\vec{B} = \frac{\mu_0 e}{4\pi m_e r^3}\vec{L}$ ; $E_{SO} = g_e\alpha^2R_y(a_B/r)^3\frac{\vec{L}\cdot\vec{S}}{\hbar^2}$ ; Stern–Gerlach (1922) : quantification du moment magnétique ; $\langle(a_B/r)^3\rangle_{2,1} = 1/24$ ; états (2,0,1/2), (2,1,1/2), (2,1,3/2) ; $\Delta E_{SO,n=2} = g_e\alpha^2R_y/16$, corrigé par Thomas (×1/2) : $4{,}53\times10^{-5}$ eV, du même ordre que $\Delta E_f$ de Q18.
- **Partie VII (hyperfin)** : raie à 21 cm (1420 MHz), $\Delta E_{hf,exp} = 5{,}88\times10^{-6}$ eV ; unité SI du moment magnétique A·m² ; $\mu_B = 9{,}27\times10^{-24}$ A·m², $\mu_N = 5{,}05\times10^{-27}$ A·m² ; $\Delta E_{hf,classique} = \mu_0\mu_B\mu_N/(4\pi a_B^3) = 3{,}16\times10^{-26}$ J, et $\Delta E_{hf} = (16/3)\times$ cette valeur $= 1{,}05\times10^{-6}$ eV (bon ordre de grandeur) ; la seconde est définie par la transition hyperfine du césium 133 (9 192 631 770 Hz).
- **Limites** : les questions appuyées sur les figures non OCRisées (figure 2 pour Q18, schéma 1 pour Q22–Q23, figure 3 pour Q29) ont été traitées par la méthode et les réponses déductibles du texte ; voir la revue pour le détail.
