# CCINP MP — Physique 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière MP, session 2016 (vendredi 6 mai, 8 h–12 h, 4 h, calculatrices autorisées). Intitulé : « Physique des ondes et particules associées ».

**Trois parties indépendantes** :

- **Partie I — Dualité onde-corpuscule** : relations d'Einstein–de Broglie pour le photon, onde de matière d'un électron accéléré, phonon acoustique, puis choc photon-phonon (diffusion Brillouin) avec conservation de l'énergie et de la quantité de mouvement et calcul du décalage Brillouin ;
- **Partie II — Interférométrie à fort pouvoir de résolution** : interféromètre de Fabry-Pérot (différence de marche, ordres, intervalle spectral libre, facteur de transmission d'Airy, largeur des pics, pouvoir de résolution), appliqué à la séparation des composantes Brillouin du spectre ;
- **Partie III — Particule encagée dans un puits de potentiel infini** : équation de Schrödinger, niveaux d'énergie quantifiés, fonctions d'onde, inégalité de Heisenberg, caractéristiques de l'état fondamental.

**Limite de la source** : le fichier texte fourni est une extraction sans les formules en ligne ni l'OCR des figures 1 à 3. Les formules manquantes ont été restituées à partir du contexte et des données chiffrées de l'énoncé ; la longueur d'onde laser $\lambda_{inc} = 532$ nm est déduite de la cohérence avec le tableau 1 (décalage 5,4 GHz à $\theta = 90°$). Les limites sont détaillées dans la revue.

## Partie I — Dualité onde-corpuscule

### I.1
#### Solution
Pour une onde électromagnétique plane monochromatique de pulsation $\omega$ et de vecteur d'onde $\vec{k}$ ($k = 2\pi/\lambda$), la particule associée, le photon, a pour énergie et quantité de mouvement :

$$E = \hbar\omega = h\nu$$

$$\vec{p} = \hbar\vec{k}$$

Le photon étant de masse nulle, $E = pc$, d'où $\omega = c\,k$ dans le vide.

### I.2
#### Solution
L'énergie d'un photon vaut $E = hc/\lambda$, avec $hc = 6{,}6\times10^{-34} \times 3{,}0\times10^{8} = 1{,}98\times10^{-25}$ J·m.

Photon visible ($\lambda \approx 500$ nm, domaine 400–800 nm) :

$$E_{\text{visible}} = \frac{1{,}98\times10^{-25}}{5\times10^{-7}} \approx 4{,}0\times10^{-19}\ \text{J} \approx 2{,}5\ \text{eV}$$

**Ordre de grandeur : quelques eV (1 à 3 eV).**

Photon X diffracté par un réseau cristallin : la loi de Bragg $2d\sin\theta = p\lambda$ avec un paramètre de maille $d \sim 0{,}1$ nm impose $\lambda \sim 0{,}1$ nm :

$$E_{\text{X}} = \frac{1{,}98\times10^{-25}}{10^{-10}} \approx 2{,}0\times10^{-15}\ \text{J} \approx 1{,}2\times10^{4}\ \text{eV}$$

**Ordre de grandeur : la dizaine de keV ($\sim 10^{4}$ eV).**

### I.3
#### Solution
Dans un milieu d'indice $n$, la longueur d'onde vaut $\lambda = \lambda_0/n = c/(n\nu)$ et la vitesse de phase est $v_\varphi = \omega/k = c/n$. La relation de de Broglie $\vec{p} = \hbar\vec{k}$ donne alors, en norme :

$$\boxed{p = \hbar k = \frac{\hbar\, n\omega}{c} = \frac{h\nu}{c/n} = \frac{h}{\lambda} = \frac{n\,h\nu}{c}}$$

### I.4
#### Solution
Onde associée à une particule non relativiste d'énergie $E$ et de quantité de mouvement $\vec{p}$ (relations de de Broglie) :

$$\vec{k} = \frac{\vec{p}}{\hbar}, \qquad \omega = \frac{E}{\hbar}$$

avec $E = p^2/(2m)$, soit $k = \sqrt{2mE}/\hbar$.

### I.5.a
#### Solution
L'électron, initialement immobile, accéléré sous la différence de potentiel $U$ acquiert l'énergie cinétique $eU$ (théorème de l'énergie cinétique) :

$$eU = \frac{p^2}{2m_e}$$

d'où $p = \sqrt{2m_e eU}$ et la longueur d'onde de de Broglie :

$$\boxed{\lambda = \frac{h}{p} = \frac{h}{\sqrt{2m_e eU}}}$$

### I.5.b
#### Solution
On égalise $\lambda = \lambda_X = 0{,}1$ nm, soit $h/\sqrt{2m_e eU} = \lambda_X$ :

$$U = \frac{h^2}{2m_e e \lambda_X^2}$$

$$\boxed{U = \frac{(6{,}6\times10^{-34})^2}{2 \times 9{,}1\times10^{-31} \times 1{,}6\times10^{-19} \times (10^{-10})^2} \approx 1{,}5\times10^{2}\ \text{V} \approx 150\ \text{V}}$$

### I.6
#### Solution
À 300 K, la vitesse d'agitation thermique est donnée par $\frac{1}{2}m_e v^2 = \frac{3}{2}k_B T$ :

$$v = \sqrt{\frac{3k_B T}{m_e}} = \sqrt{\frac{3 \times 1{,}4\times10^{-23} \times 300}{9{,}1\times10^{-31}}} \approx 1{,}2\times10^{5}\ \text{m.s}^{-1}$$

$$\lambda = \frac{h}{m_e v} = \frac{6{,}6\times10^{-34}}{9{,}1\times10^{-31} \times 1{,}2\times10^{5}} \approx 6\times10^{-9}\ \text{m} = 6\ \text{nm}$$

Avec $a \approx 10^{-10}$ m : $\lambda/a \approx 60 \gg 1$. **La longueur d'onde associée est très grande devant le paramètre de maille : l'électron de conduction n'est pas « quantique » vis-à-vis du réseau cristallin** (pas d'effet de diffraction notable) ; le traitement classique est légitime à cette échelle.

### I.7
#### Solution
Trois physiciens, par ordre chronologique :

- **Max Planck** (1900) : quantification de l'énergie du rayonnement (corps noir) ;
- **Albert Einstein** (1905) : le photon et l'effet photoélectrique ;
- **Louis de Broglie** (1924) : les ondes de matière ($\lambda = h/p$).

(On pouvait aussi citer N. Bohr (1913), W. Heisenberg (1925) ou E. Schrödinger (1926).)

### I.8.a
#### Solution
L'onde sonore de fréquence $\nu$, célérité $V$, a pour vecteur d'onde $\vec{q} = (2\pi\nu/V)\,\vec{u}$. Le phonon associé a pour quantité de mouvement :

$$\boxed{\vec{p}_{\text{phonon}} = \hbar\vec{q} = \frac{h\nu}{V}\,\vec{u}}$$

### I.8.b
#### Solution
$$\boxed{E_p = h\nu}$$

### I.8.c
#### Solution
Pour $\nu = 1{,}0$ kHz et $V = 1{,}5$ km/s :

$$\boxed{q = \frac{2\pi\nu}{V} = \frac{2\pi \times 10^{3}}{1{,}5\times10^{3}} \approx 4{,}2\ \text{m}^{-1}}$$

$$E_p = h\nu = 6{,}6\times10^{-34} \times 10^{3} = 6{,}6\times10^{-31}\ \text{J}$$

$$\boxed{E_p = \frac{6{,}6\times10^{-31}}{1{,}6\times10^{-19}} \approx 4{,}1\times10^{-12}\ \text{eV}}$$

### I.8.d
#### Solution
Photon visible ($\lambda \approx 500$ nm) : $E_{\text{ph}} \approx 2{,}5$ eV et $k_{\text{ph}} = 2\pi/\lambda \approx 1{,}3\times10^{7}$ m$^{-1}$.

Le phonon de 1 kHz a une énergie $\approx 4\times10^{-12}$ eV, soit environ **$10^{11}$ fois plus faible** que celle d'un photon visible, et une quantité de mouvement $q \approx 4$ m$^{-1}$, soit environ **$10^{6}$ fois plus faible** que celle d'un photon visible.

### I.9
#### Solution
Un système isolé n'est soumis à aucune force extérieure : $\vec{F}_{\text{ext}} = \vec{0}$. Le théorème de la quantité de mouvement donne $d\vec{P}/dt = \vec{F}_{\text{ext}} = \vec{0}$ : **la quantité de mouvement totale $\vec{P}$ se conserve**.

**L'énergie totale du système se conserve également** (choc élastique : l'énergie cinétique est conservée).

### I.10.a
#### Solution
La quantité de mouvement du phonon annihilé vaut (d'après l'énoncé, par conservation de $\vec{p}$ avec $|\vec{k}_{inc}| = |\vec{k}_{diff}| = 2\pi n/\lambda_{inc}$) :

$$q = \frac{4\pi n}{\lambda_{inc}}\sin\frac{\theta}{2}$$

La conservation de l'énergie dans le choc (annihilation du phonon : $h\nu_{inc} + h\nu_s = h\nu_{diff}$) donne, avec la relation de dispersion du phonon $\nu_s = Vq/(2\pi)$ :

$$\Delta\nu = \nu_{diff} - \nu_{inc} = \nu_s = \frac{Vq}{2\pi}$$

$$\boxed{\Delta\nu = \pm\frac{2nV}{\lambda_{inc}}\sin\frac{\theta}{2}}$$

(signe $+$ pour l'annihilation d'un phonon, $-$ pour la création).

### I.10.b
#### Solution
Avec $n = 1{,}33$, $V = 1\,525$ m/s, $\lambda_{inc} = 532$ nm et $\theta = 90°$ :

$$\boxed{\Delta\nu = \frac{2 \times 1{,}33 \times 1\,525 \times \sin 45°}{532\times10^{-9}} \approx 5{,}4\times10^{9}\ \text{Hz} = 5{,}4\ \text{GHz}}$$

ii) Relatif en longueur d'onde, avec $\nu_{inc} = c/\lambda_{inc} \approx 5{,}64\times10^{14}$ Hz :

$$\boxed{\frac{\Delta\lambda}{\lambda_{inc}} = \frac{\Delta\nu}{\nu_{inc}} \approx \frac{5{,}4\times10^{9}}{5{,}64\times10^{14}} \approx 9{,}6\times10^{-6}}$$

(soit $\Delta\lambda \approx 5{,}1$ pm).

### I.10.c
#### Solution
Le pouvoir de résolution requis vaut :

$$\mathcal{R} = \frac{\lambda}{\Delta\lambda} = \frac{\nu}{\Delta\nu} \approx \frac{5{,}64\times10^{14}}{5{,}4\times10^{9}} \approx 1{,}0\times10^{5}$$

Un spectromètre à réseau de bonne qualité atteint $\mathcal{R} = mN \sim 10^{5}$ seulement en premier ordre avec un grand réseau (grand nombre de traits éclairés) : c'est **limite, en pratique insuffisant** pour séparer confortablement le doublet Brillouin. L'interféromètre de Fabry-Pérot (partie II) est nécessaire.

## Partie II — Interférométrie à fort pouvoir de résolution

### II.1
#### Solution
En incidence normale, le rayon émergent suivant a parcouru deux fois la distance $d$ de plus que le précédent :

$$\boxed{\Delta L = 2d}$$

### II.2
#### Solution
Interférences constructives à $N$ ondes lorsque les $N$ ondes émergentes sont **en phase**, c'est-à-dire lorsque le déphasage entre deux rayons successifs est un multiple de $2\pi$ :

$$\boxed{\delta = \frac{2\pi}{\lambda}\Delta L = 2m\pi \quad (m \in \mathbb{Z})}$$

soit $\Delta L = m\lambda$.

### II.3
#### Solution
L'ordre d'interférence est, par définition, $p = \Delta L/\lambda$ ; en incidence normale :

$$\boxed{p = \frac{2d}{\lambda}}$$

### II.4.a
#### Solution
Interférences constructives pour $\lambda_0$ lorsque $2d = p\lambda_0$, soit :

$$\boxed{d_p = p\,\frac{\lambda_0}{2} \qquad (p \in \mathbb{N})}$$

L'intensité reçue en fonction de $d$ est une suite de pics très fins (périodiques, de période $\lambda_0/2$), d'intensité maximale en chaque $d_p$, et **pratiquement nulle ailleurs** (miroirs très réfléchissants) :

```text
I
│    ▲       ▲       ▲       ▲
│    │       │       │       │
└────┴───────┴───────┴───────┴──── d
    d1      d2      d3      d4   (d_{p+1} - d_p = λ0/2)
```

### II.4.b
#### Solution
$$\boxed{\delta = d_{p+1} - d_p = \frac{\lambda_0}{2}}$$

### II.5
#### Solution
Comme $\nu = c/\lambda$ est décroissante en $\lambda$, avec $\lambda_{-} > \lambda_{inc} > \lambda_{+}$ :

$$\boxed{\nu_{-} < \nu_{inc} < \nu_{+}}$$

(ordre croissant des fréquences : $\nu_{-} = \nu_{inc} - \Delta\nu$, $\nu_{inc}$, $\nu_{+} = \nu_{inc} + \Delta\nu$).

### II.6
#### Solution
$d_0$ correspond au pic d'intensité d'ordre $p$ pour $\lambda_{inc}$ : $2d_0 = p\lambda_{inc}$, donc :

$$\boxed{p = \frac{2d_0}{\lambda_{inc}}}$$

### II.7.a
#### Solution
Les ordres $p+1$ et $p-1$ pour la même longueur d'onde $\lambda_{inc}$ correspondent à :

$$\boxed{d = d_0 \pm \delta = d_0 \pm \frac{\lambda_{inc}}{2} = (p \pm 1)\frac{\lambda_{inc}}{2}}$$

### II.7.b
#### Solution
Les pics d'ordre $p$ des deux autres composantes ($\lambda_{\pm}$) sont à $d = p\lambda_{\pm}/2$, soit, puisque $p = 2d_0/\lambda_{inc}$ :

$$\boxed{d = d_0\,\frac{\lambda_{\pm}}{\lambda_{inc}} = d_0 \pm \varepsilon \quad \text{avec} \quad \varepsilon = d_0\,\frac{|\lambda_{\pm} - \lambda_{inc}|}{\lambda_{inc}}}$$

($d_0 - \varepsilon$ pour $\lambda_{+} < \lambda_{inc}$ ; $d_0 + \varepsilon$ pour $\lambda_{-} > \lambda_{inc}$).

### II.7.c
#### Solution
À $d$ fixé, la fréquence transmise à l'ordre $p$ vaut $\nu = pc/(2d)$. Deux ordres successifs ($p$ et $p+1$) d'une même longueur d'onde sont donc séparés en fréquence de :

$$\boxed{Z = \Delta\nu_{\text{FSR}} = \frac{c}{2d}}$$

C'est l'**intervalle spectral libre**. Pour éviter le recouvrement des ordres (ambiguïté), il faut que $Z$ dépasse la largeur totale du spectre analysé, ici $\nu_{+} - \nu_{-} = 2\Delta\nu_{+}$ : **on ne peut pas travailler si $Z < 2\Delta\nu_{+}$**. Il faut donc choisir $d_0$ tel que $c/(2d_0) > 2\Delta\nu_{+}$, c'est-à-dire $d_0 < c/(4\Delta\nu_{+})$.

Avec $\Delta\nu_{+} = 5{,}4$ GHz : $d_0 < 3{,}0\times10^{8}/(4 \times 5{,}4\times10^{9}) \approx 1{,}39$ cm. Pour $d_0 = 1{,}25$ cm : $Z = c/(2d_0) = 12$ GHz $> 2 \times 5{,}4 = 10{,}8$ GHz : **oui, la valeur 1,25 cm convient**.

### II.7.d
#### Solution
Allure de $I(d)$ sur $[d_0 - \delta, d_0 + \delta]$ (pics Brillouin légèrement plus intenses, $G \approx 0{,}99$ contre $0{,}89$) :

```text
I
│        ▲          ▲▲▲          ▲
│        │          │││          │
└────────┴──────────┴┴┴──────────┴─── d
      d0-δ       d0-|ε| d0 d0+ε   d0+δ
      νinc      ν+      │  ν-     νinc
      p-1       p       p  p       p+1
                   νinc (p)
```

Cinq pics : en $d_0 - \delta$ et $d_0 + \delta$ la composante $\nu_{inc}$ aux ordres $p-1$ et $p+1$ ; au voisinage de $d_0$ le triplet d'ordre $p$ : $\nu_{+}$ en $d_0 - \varepsilon$, $\nu_{inc}$ en $d_0$, $\nu_{-}$ en $d_0 + \varepsilon$. ($|\varepsilon| \approx d_0 \times 9{,}6\times10^{-6} \approx 120$ nm $< \delta = \lambda/2 \approx 266$ nm.)

### II.8.a
#### Solution
Avec $Z = 15$ GHz, les composantes se retrouvent à $\pm 5{,}4$ GHz de $\nu_{inc}$, repliées dans l'intervalle spectral libre ($15 - 5{,}4 = 9{,}6$ GHz) :

| Décalage (GHz) | 0,0 | 5,4 | 9,6 | 15,0 | 21,4 | 25,6 | 30,0 |
|---|---|---|---|---|---|---|---|
| Ordre | $p$ | $p$ | $p+1$ | $p+1$ | $p+1$ | $p+2$ | $p+2$ |
| Fréquence | $\nu_{inc}$ | $\nu_{+}$ | $\nu_{-}$ | $\nu_{inc}$ | $\nu_{+}$ | $\nu_{-}$ | $\nu_{inc}$ |

avec $\nu_{\pm} = \nu_{inc} \pm 5{,}4$ GHz.

### II.8.b
#### Solution
D'après I.10.a à $\theta = 90°$ : $\Delta\nu_{+} = 2nV\sin45°/\lambda_{inc}$, donc :

$$V = \frac{\lambda_{inc}\,\Delta\nu_{+}}{2n\sin45°}$$

$$\boxed{V = \frac{532\times10^{-9} \times 4{,}8\times10^{9}}{2 \times 1{,}33 \times \sin 45°} \approx 1{,}36\times10^{3}\ \text{m.s}^{-1} \approx 1\,360\ \text{m/s}}$$

### II.9.a
#### Solution
En incidence oblique $\alpha$ (cavité d'air, $n = 1$), le trajet supplémentaire entre deux rayons transmis successifs est $2d\cos\alpha$ :

$$\boxed{\Delta L = 2d\cos\alpha}$$

### II.9.b
#### Solution
Le déphasage entre deux rayons transmis successifs est $\delta = (2\pi/\lambda_0)\Delta L = (4\pi d\cos\alpha)/\lambda_0$. Chaque aller-retour dans la cavité ajoute deux réflexions d'amplitude $r$, soit un facteur $r^2 = R$ et un déphasage $\delta$. Le $n$-ième rayon transmis ($n = 0,1,2,\dots$) a donc pour amplitude complexe :

$$\boxed{a_n = a\,R^{n}\,e^{in\delta}}$$

### II.9.c
#### Solution
Amplitude totale (somme géométrique de raison $R e^{i\delta}$) :

$$A = \sum_{n=0}^{\infty} a_n = \frac{a}{1 - R e^{i\delta}}$$

Le facteur de transmission $G = I/I_{ref} = |A/a|^2$ vaut :

$$\boxed{G(\alpha,d) = \frac{1}{|1 - R e^{i\delta}|^2} = \frac{1}{1 + F\sin^2(\delta/2)} \qquad \text{avec} \qquad F = \frac{4R}{(1-R)^2}}$$

(fonction d'Airy), avec $\delta = 4\pi d\cos\alpha/\lambda_0$.

### II.9.d
#### Solution
Dans le plan focal de la lentille, les maxima correspondent aux directions $\alpha$ telles que $2d\cos\alpha = m\lambda_0$ : ce sont des **anneaux concentriques centrés sur l'axe optique** (franges d'égale inclinaison).

### II.9.e
#### Solution
Les pics d'intensité ($G = 1$) correspondent à $\delta = 2m\pi$, soit :

$$\boxed{2d\cos\alpha = m\lambda_0 \qquad (m \in \mathbb{Z})}$$

### II.9.f
#### Solution
Pour $\alpha = 0$ et $R = 1 - \rho$ avec $\rho \ll 1$ : $F = 4R/(1-R)^2 \approx 4/\rho^2$. Au voisinage d'un pic $\delta = 2m\pi + \varepsilon$ (avec $|\varepsilon| \ll 1$, $\sin^2(\delta/2) \approx \varepsilon^2/4$) :

$$\boxed{G \approx \frac{1}{1 + \left(\dfrac{\varepsilon}{\rho}\right)^2} = \frac{\rho^2}{\rho^2 + (\delta - 2m\pi)^2}}$$

**Profil lorentzien** en $\delta$, de demi-largeur à mi-hauteur $\rho$.

### II.10.a
#### Solution
On a déjà rencontré cette notion de **largeur à mi-hauteur** avec la courbe de résonance d'un oscillateur forcé (circuit RLC série ou oscillateur mécanique) : bande passante à $-3$ dB (puissance divisée par deux), ou encore la largeur naturelle des raies spectrales.

### II.10.b
#### Solution
$d_0 = p\lambda_0/2$ avec $\lambda_0 = 532$ nm :

$$\boxed{p = \frac{2d_0}{\lambda_0} = \frac{2 \times 1{,}2615\times10^{-2}}{532\times10^{-9}} \approx 4{,}74\times10^{4} \quad (p = 47\,426)}$$

### II.10.c
#### Solution
$G_{max} = 1$ ; on cherche l'intervalle autour de $d_0$ où $G > 1/2$. D'après II.9.f, $G > 1/2 \iff |\varepsilon| = |\delta - 2p\pi| < \rho$. La demi-largeur en phase vaut donc :

$$\boxed{\Delta\delta = \rho}$$

### II.10.d
#### Solution
À l'ordre $p$ fixé, deux longueurs d'onde $\lambda$ et $\lambda + \Delta\lambda$ donnent des pics en $d = p\lambda/2$ et $d + p\Delta\lambda/2$, séparés de $p\Delta\lambda/2$. Ils sont distinguables si cette séparation dépasse la demi-largeur $\Delta d = \rho\lambda_0/(4\pi)$ (de II.10.c, avec $\delta = 4\pi d/\lambda_0$) :

$$\frac{p\,\Delta\lambda}{2} > \Delta d = \frac{\rho\lambda_0}{4\pi}$$

$$\boxed{\Delta\lambda_{min} = \frac{\rho\,\lambda_0}{2\pi p} \qquad \text{soit} \qquad \frac{\Delta\lambda_{min}}{\lambda_0} = \frac{\rho}{2\pi p}}$$

(pouvoir de résolution $\mathcal{R} = \lambda_0/\Delta\lambda_{min} = 2\pi p/\rho$.)

### II.10.e
#### Solution
Si $R \to 1$ ($\rho \to 0$), alors $F = 4R/(1-R)^2 \to \infty$ : $G \approx 0$ partout sauf dans l'intervalle $|\delta - 2m\pi| < \rho \to 0$. **Les pics deviennent infiniment fins et l'intensité est négligeable entre les pics**, ce qui justifie l'hypothèse de II.4.a (intensité très faible hors des $d_p$).

### II.11
#### Solution
$R = 0{,}95$, donc $\rho = 0{,}05$, et $p = 47\,426$, $\lambda_0 = 532$ nm.

Demi-largeur en $d$ :

$$\boxed{\Delta d = \frac{\rho\lambda_0}{4\pi} = \frac{0{,}05 \times 532\times10^{-9}}{4\pi} \approx 2{,}1\ \text{nm}}$$

Résolution spectrale :

$$\boxed{\frac{\Delta\lambda_{min}}{\lambda_0} = \frac{\rho}{2\pi p} = \frac{0{,}05}{2\pi \times 47\,426} \approx 1{,}7\times10^{-7} \quad (\Delta\lambda_{min} \approx 0{,}09\ \text{pm})}$$

Minimum du facteur de transmission (entre les pics) :

$$\boxed{G_{min} = \frac{1}{1+F} = \frac{(1-R)^2}{(1-R)^2 + 4R} = \frac{0{,}0025}{3{,}8025} \approx 6{,}6\times10^{-4}}$$

**Conclusion** : le décalage Brillouin de l'eau saturante à 50 °C vaut $\Delta\lambda \approx 5{,}1$ pm (5,4 GHz), très supérieur à $\Delta\lambda_{min} \approx 0{,}09$ pm (largeur des pics $\approx 0{,}2$ GHz en fréquence) : **le décalage est parfaitement résolu**, avec un contraste élevé ($G_{min} \approx 7\times10^{-4}$). L'observation est possible.

### II.12
#### Solution
Ondes stationnaires dans la cavité ($0 < x < d$, murs parfaitement réfléchissants) : $\phi(x) = A\sin(kx)$ avec $\phi(d) = 0$, soit $kd = p\pi$, c'est-à-dire :

$$\boxed{2d = p\lambda, \qquad k = \frac{p\pi}{d}}$$

On retrouve la condition d'interférences constructives (et de pics de transmission) de II.2–II.3 : **les pics de l'interféromètre sont les modes propres (résonances) de la cavité**, la phase accumulée sur un aller-retour valant $2p\pi$.

## Partie III — Particule encagée dans un puits de potentiel infini

### III.1
#### Solution
Équation de Schrödinger dépendant du temps :

$$\boxed{i\hbar\frac{\partial\Psi}{\partial t} = \hat{H}\Psi = -\frac{\hbar^2}{2m}\frac{\partial^2\Psi}{\partial x^2} + V(x)\Psi}$$

Pour une fonction d'onde stationnaire $\Psi(x,t) = \phi(x)e^{-iEt/\hbar}$ : $-\frac{\hbar^2}{2m}\phi'' + V\phi = E\phi$.

### III.2
#### Solution
Pour $x < -a$ et $x > a$, $V = +\infty$. L'équation $-\frac{\hbar^2}{2m}\phi'' + V\phi = E\phi$ à énergie $E$ finie impose :

$$\boxed{\phi(x) = 0 \quad \text{pour} \quad x \leq -a \ \text{et} \ x \geq a}$$

**Commentaire** : la particule est strictement confinée dans le puits ; par continuité de $\phi$, on a les conditions aux limites $\phi(-a) = \phi(a) = 0$.

### III.3
#### Solution
Dans $-a < x < a$ ($V = 0$) : $\phi'' + k^2\phi = 0$ avec $k = \sqrt{2mE}/\hbar$. Les conditions $\phi(\pm a) = 0$ sélectionnent les solutions paires ($\cos kx$, $ka = (2q+1)\pi/2$) et impaires ($\sin kx$, $ka = q\pi$), soit globalement :

$$k_n a = \frac{n\pi}{2}, \qquad n = 1, 2, 3, \dots$$

$$\boxed{E_n = \frac{\hbar^2 k_n^2}{2m} = \frac{n^2\pi^2\hbar^2}{8ma^2}}$$

**Commentaire** : spectre **discret**, $E_n \propto n^2$, et énergie du fondamental $E_1 = \pi^2\hbar^2/(8ma^2) \neq 0$.

### III.4
#### Solution
Fonctions d'onde normalisées ($\int_{-a}^{a}|\phi|^2dx = 1$, donc amplitude $1/\sqrt{a}$), nulles hors du puits :

$$\boxed{\phi_n(x) = \frac{1}{\sqrt{a}}\cos\left(\frac{n\pi x}{2a}\right) \ \ (n \text{ impair}) \qquad \phi_n(x) = \frac{1}{\sqrt{a}}\sin\left(\frac{n\pi x}{2a}\right) \ \ (n \text{ pair})}$$

**Commentaire** : parité alternée (paire pour $n$ impair, impaire pour $n$ pair), $n-1$ nœuds dans le puits.

### III.5
#### Solution
Allure des deux premiers niveaux :

```text
φ1 (n=1, paire)          φ2 (n=2, impaire)
│    ╭─╮                 │   ╭──╮   ╭──╮
│   ╱   ╲                │  ╱    ╲ ╱    ╲
┼──┴─────┴── x           ┼─┘      ╳      └─ x
-a  0   +a               -a      0      +a
```

$\phi_1 = a^{-1/2}\cos(\pi x/2a)$ : maximale en $x=0$, nulle en $\pm a$, sans nœud. $\phi_2 = a^{-1/2}\sin(\pi x/a)$ : nulle en $-a$, $0$, $+a$ (un nœud en 0), deux lobes de signes opposés.

### III.6
#### Solution
La particule étant confinée dans $[-a,a]$, on a $\Delta x \leq a$. L'inégalité de Heisenberg $\Delta x\,\Delta p \geq \hbar/2$ impose :

$$\Delta p \geq \frac{\hbar}{2\Delta x} \geq \frac{\hbar}{2a}$$

L'énergie cinétique moyenne vaut $\langle p^2\rangle/(2m) \geq (\Delta p)^2/(2m)$, donc :

$$\boxed{E \geq \frac{\hbar^2}{8ma^2} > 0}$$

**L'énergie ne peut pas être nulle** : une particule au repos ($p = 0$, $\Delta p = 0$) est incompatible avec le confinement ($\Delta x$ fini).

### III.7
#### Solution
Classiquement, une particule dans une cuvette de potentiel peut avoir une énergie **nulle** (posée au fond, au repos) et son énergie varie **continûment**. Dans le puits quantique, l'énergie est **quantifiée** ($E_n \propto n^2$) et strictement positive dès le niveau fondamental : c'est l'énergie de confinement.

### III.8
#### Solution
Dans l'état fondamental, $|\phi_1(x)|^2$ est paire :

$$\boxed{\langle x \rangle = \int_{-a}^{a} x\,|\phi_1(x)|^2\,dx = 0}$$

### III.9
#### Solution
Le calcul de la valeur moyenne du carré de la distance au centre donne :

$$\langle x^2 \rangle = \frac{1}{a}\int_{-a}^{a} x^2\cos^2\left(\frac{\pi x}{2a}\right)dx = a^2\left(\frac{1}{3} - \frac{2}{\pi^2}\right)$$

Comme $\langle x \rangle = 0$, l'écart-type de position vaut :

$$\boxed{\Delta x = \sqrt{\langle x^2\rangle} = a\sqrt{\frac{1}{3} - \frac{2}{\pi^2}} \approx 0{,}36\,a}$$

(On trouve aussi $\langle |x| \rangle = a\left(\frac{1}{2} - \frac{2}{\pi^2}\right) \approx 0{,}30\,a$.)

### III.10
#### Solution
Par Heisenberg, $\Delta p \sim \hbar/(2\Delta x) \approx \hbar/(0{,}72a)$, soit **l'ordre de grandeur $\Delta p \sim \hbar/a$**.

L'énergie du fondamental vaut $E_1 = \pi^2\hbar^2/(8ma^2) \approx 1{,}2\,\hbar^2/(ma^2)$, du même ordre que $(\Delta p)^2/(2m) \sim \hbar^2/(2ma^2)$ : **oui, c'est cohérent** — l'énergie de confinement est bien l'énergie cinétique minimale imposée par l'incertitude de position.

## Bilan

- **Dualité onde-corpuscule** : $E = h\nu = \hbar\omega$, $\vec{p} = \hbar\vec{k}$ (photon : $p = h/\lambda = nh\nu/c$ dans un milieu d'indice $n$) ; onde de matière $\lambda = h/\sqrt{2mE}$ (électron accéléré : $U \approx 150$ V pour $\lambda = 0{,}1$ nm) ; à 300 K, $\lambda_{\text{électron}} \approx 6$ nm $\gg a$, traitement classique ; phonon : $p = h\nu/V$, $E = h\nu$ (très inférieurs aux photons visibles) ; choc photon-phonon : conservation de $\vec{p}$ et de $E$, décalage Brillouin $\Delta\nu = (2nV/\lambda_{inc})\sin(\theta/2) \approx 5{,}4$ GHz à 90° ($\Delta\lambda/\lambda \approx 9{,}6\times10^{-6}$).
- **Fabry-Pérot** : $\Delta L = 2d$ (incidence normale), $p = 2d/\lambda$, FSR $Z = c/(2d)$, facteur d'Airy $G = 1/(1 + F\sin^2(\delta/2))$ avec $F = 4R/(1-R)^2$, pics lorentziens de demi-largeur $\rho = 1-R$ en phase, $\Delta d = \rho\lambda_0/(4\pi)$, $\Delta\lambda_{min}/\lambda_0 = \rho/(2\pi p)$ ; pour $R = 0{,}95$ : $\Delta\lambda_{min} \approx 0{,}09$ pm, $G_{min} \approx 6{,}6\times10^{-4}$ → le doublet Brillouin (5,4 GHz) est résolu. Les pics sont les modes de la cavité ($2d = p\lambda$).
- **Puits infini** : $E_n = n^2\pi^2\hbar^2/(8ma^2)$, $\phi_n$ paire/impaire alternée, $\langle x\rangle = 0$, $\Delta x \approx 0{,}36a$, $E \geq \hbar^2/(8ma^2) > 0$ (Heisenberg), $\Delta p \sim \hbar/a$ cohérent avec $E_1$.
- **Limites** : extraction texte sans formules en ligne ni OCR des figures 1–3 ; formules restituées, $\lambda_{inc} = 532$ nm déduit du tableau 1 ; voir la revue.
