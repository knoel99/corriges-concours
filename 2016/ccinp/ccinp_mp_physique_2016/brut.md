# CCINP MP — Physique 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3206c3d944c89ab791afc72d65807a470cdd180c#diff-a408a3647663b0f97a02a90e61b02a1993e4ac230ed4da62317840073ad11116) |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière MP, session 2016 (vendredi 6 mai, 8 h–12 h, 4 h, calculatrices autorisées). Intitulé : « Physique des ondes et particules associées ».

**Trois parties indépendantes** :

- **Partie I — Dualité onde-corpuscule** : relations d'Einstein–de Broglie pour le photon, onde de matière d'un électron accéléré, phonon acoustique, puis choc photon-phonon (diffusion Brillouin) avec conservation de l'énergie et de la quantité de mouvement et calcul du décalage Brillouin ;
- **Partie II — Interférométrie à fort pouvoir de résolution** : interféromètre de Fabry-Pérot (différence de marche, ordres, intervalle spectral libre, facteur de transmission d'Airy, largeur des pics, pouvoir de résolution), appliqué à la séparation des composantes Brillouin du spectre ;
- **Partie III — Particule encagée dans un puits de potentiel infini** : équation de Schrödinger, niveaux d'énergie quantifiés, fonctions d'onde, inégalité de Heisenberg, caractéristiques de l'état fondamental.

**Remarques sur l'énoncé** : le tableau 1 donne des décalages de 21,4 et 25,6 GHz là où la périodicité $Z = 15$ GHz donne 20,4 et 24,6 GHz (coquille probable, voir II.8.a) ; en II.10.d, le critère « supérieur à $\Delta\lambda/2$ » se lit « supérieur à $\Delta d/2$ » ; en III.9, la valeur $a/\sqrt{3}$ fournie est celle d'une densité uniforme, la valeur exacte du fondamental est donnée en remarque.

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

$$\boxed{p = \hbar k = \frac{h}{\lambda} = \frac{n\,h}{\lambda_0}}$$

où $\lambda_0 = c/\nu$ est la longueur d'onde dans le vide (de façon équivalente, $p = nh\nu/c$).

### I.4
#### Solution
Onde associée à une particule non relativiste d'énergie $E$ et de quantité de mouvement $\vec{p}$ (relations de de Broglie) :

$$\vec{k} = \frac{\vec{p}}{\hbar}, \qquad \omega = \frac{E}{\hbar}$$

Ici $\vec{p} = m\frac{dx}{dt}\vec{e_x}$, donc $\vec{k} = \frac{m}{\hbar}\frac{dx}{dt}\vec{e_x}$ ; pour une particule libre, $E = p^2/(2m)$, soit $k = \sqrt{2mE}/\hbar$.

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

Avec $a \approx 10^{-10}$ m : $\lambda/a \approx 60 \gg 1$. La longueur d'onde de de Broglie est très supérieure au paramètre de maille (et à la distance entre électrons libres, du même ordre) : les fonctions d'onde des électrons s'étendent sur de nombreuses mailles et se recouvrent. **Oui, l'électron de conduction doit être considéré comme quantique** ; un traitement classique ne serait légitime que pour $\lambda \ll a$.

### I.7
#### Solution
Trois physiciens, par ordre chronologique :

- **Max Planck** (1900) : quantification de l'énergie du rayonnement (corps noir) ;
- **Albert Einstein** (1905) : le photon et l'effet photoélectrique ;
- **Louis de Broglie** (1924) : les ondes de matière ($\lambda = h/p$).

(On pouvait aussi citer N. Bohr (1913), W. Heisenberg (1925) ou E. Schrödinger (1926).)

### I.8.a
#### Solution
L'onde sonore de fréquence $\nu$, célérité $V$, a pour vecteur d'onde $\vec{k} = (\omega/V)\,\vec{u} = (2\pi\nu/V)\,\vec{u}$. Le phonon associé a pour quantité de mouvement :

$$\boxed{\vec{q} = \hbar\vec{k} = \frac{h\nu}{V}\,\vec{u}}$$

### I.8.b
#### Solution
$$\boxed{e_p = h\nu}$$

### I.8.c
#### Solution
Pour $\nu = 1{,}0$ kHz et $V = 1{,}5$ km/s :

$$\boxed{q = \frac{h\nu}{V} = \frac{6{,}6\times10^{-34} \times 1{,}0\times10^{3}}{1{,}5\times10^{3}} = 4{,}4\times10^{-34}\ \text{kg.m.s}^{-1}}$$

$$e_p = h\nu = 6{,}6\times10^{-34} \times 10^{3} = 6{,}6\times10^{-31}\ \text{J}$$

$$\boxed{e_p = \frac{6{,}6\times10^{-31}}{1{,}6\times10^{-19}} \approx 4{,}1\times10^{-12}\ \text{eV}}$$

### I.8.d
#### Solution
Photon visible ($\lambda \approx 500$ nm) : $E_{\text{ph}} \approx 2{,}5$ eV et $p_{\text{ph}} = h/\lambda \approx 1{,}3\times10^{-27}$ kg.m.s$^{-1}$.

Le phonon de 1 kHz a une énergie $\approx 4\times10^{-12}$ eV, soit environ **$6\times10^{11}$ fois plus faible** que celle d'un photon visible, et une quantité de mouvement $q \approx 4{,}4\times10^{-34}$ kg.m.s$^{-1}$, soit environ **$3\times10^{6}$ fois plus faible**. Les deux rapports diffèrent du facteur $c/V = 2\times10^{5}$, car $e_p = qV$ pour le phonon et $E = pc$ pour le photon.

### I.9
#### Solution
Un système isolé n'est soumis à aucune force extérieure : $\vec{F}_{\text{ext}} = \vec{0}$. Le théorème de la quantité de mouvement donne $d\vec{P}/dt = \vec{F}_{\text{ext}} = \vec{0}$ : **la quantité de mouvement totale $\vec{P}$ se conserve**.

**L'énergie totale du système se conserve également** (système isolé : aucun échange d'énergie avec l'extérieur).

### I.10.a
#### Solution
La quantité de mouvement du phonon annihilé vaut, d'après l'énoncé :

$$q \simeq \frac{2nh}{\lambda_{inc}}\sin\frac{\theta}{2}$$

La conservation de l'énergie dans le choc (annihilation du phonon : $h\nu_{inc} + e_p = h\nu_{diff}$, où $\nu_{diff}$ est la fréquence $\nu^{+}_{\text{ém}}$ de l'énoncé) donne, avec $e_p = qV$ (I.8) :

$$\Delta\nu_{+} = \nu_{diff} - \nu_{inc} = \frac{e_p}{h} = \frac{qV}{h}$$

$$\boxed{\Delta\nu_{+} = \frac{2nV}{\lambda_{inc}}\sin\frac{\theta}{2}}$$

(Pour la création d'un phonon, figure 1 (b), le décalage est opposé : $-\Delta\nu_{+}$.)

### I.10.b
#### Solution
Avec $n = 1{,}33$, $V = 1\,525$ m/s, $\lambda_{inc} = 0{,}53$ µm et $\theta = 90°$ :

i) Décalage absolu en fréquence :

$$\boxed{\Delta\nu_{+} = \frac{2 \times 1{,}33 \times 1\,525 \times \sin 45°}{0{,}53\times10^{-6}} \approx 5{,}4\times10^{9}\ \text{Hz} = 5{,}4\ \text{GHz}}$$

ii) Relatif en longueur d'onde : $\lambda = c/\nu$ donne $\Delta\lambda/\lambda = -\Delta\nu/\nu$, avec $\nu_{inc} = c/\lambda_{inc} \approx 5{,}66\times10^{14}$ Hz :

$$\boxed{\frac{\Delta\lambda_{+}}{\lambda_{inc}} = -\frac{\Delta\nu_{+}}{\nu_{inc}} = -\frac{2nV}{c}\sin\frac{\theta}{2} \approx -9{,}6\times10^{-6}}$$

(soit $|\Delta\lambda_{+}| \approx 5{,}1$ pm ; le signe traduit $\lambda_{+} < \lambda_{inc}$).

### I.10.c
#### Solution
Le pouvoir de résolution requis vaut :

$$\mathcal{R} = \frac{\lambda}{\Delta\lambda} = \frac{\nu}{\Delta\nu} \approx \frac{5{,}66\times10^{14}}{5{,}4\times10^{9}} \approx 1{,}0\times10^{5}$$

Un spectromètre à réseau de bonne qualité atteint $\mathcal{R} = mN \sim 10^{5}$ seulement en premier ordre avec un grand réseau (grand nombre de traits éclairés) : c'est **limite, en pratique insuffisant** pour séparer confortablement le doublet Brillouin. L'interféromètre de Fabry-Pérot (partie II) est nécessaire.

## Partie II — Interférométrie à fort pouvoir de résolution

### II.1
#### Solution
En incidence normale, le rayon émergent suivant a parcouru deux fois la distance $d$ de plus que le précédent :

$$\boxed{\Delta L = 2d}$$

### II.2
#### Solution
Interférences constructives à $N$ ondes lorsque les $N$ ondes émergentes sont **en phase**, c'est-à-dire lorsque le déphasage entre deux rayons successifs est un multiple de $2\pi$ :

$$\boxed{\varphi = \frac{2\pi}{\lambda}\Delta L = 2m\pi \quad (m \in \mathbb{Z})}$$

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

($d_0 - \varepsilon$ pour $\lambda_{+} < \lambda_{inc}$ ; $d_0 + \varepsilon$ pour $\lambda_{-} > \lambda_{inc}$). Comme $|\lambda_{\pm} - \lambda_{inc}|/\lambda_{inc} = \Delta\nu_{+}/\nu_{inc}$, on a aussi $\varepsilon = d_0\,\Delta\nu_{+}/\nu_{inc}$.

### II.7.c
#### Solution
Avec $\delta = \lambda_{inc}/2$ (II.4.b) et $\varepsilon = d_0\,\Delta\nu_{+}/\nu_{inc}$ (II.7.b) :

$$\boxed{Z = \Delta\nu_{+}\,\frac{\delta}{\varepsilon} = \frac{\lambda_{inc}\,\nu_{inc}}{2d_0} = \frac{c}{2d_0}}$$

$Z$ est l'écart de fréquence qui correspond au passage d'un ordre au suivant (un déplacement $\varepsilon$ vaut $\Delta\nu_{+}$, un déplacement $\delta$ vaut $Z$) : c'est l'**intervalle spectral libre**.

Si $\Delta\nu_{+} > Z$, alors $\varepsilon > \delta$ : les pics Brillouin d'ordre $p$ sortent de l'intervalle $[d_0 - \delta, d_0 + \delta]$ et se mêlent aux pics des ordres voisins. **On ne peut pas travailler ainsi** : l'attribution des pics est ambiguë ($\Delta\nu_{+}$ n'est connu que modulo $Z$).

Il faut donc choisir $d_0$ tel que $Z > \Delta\nu_{+}$, soit $d_0 < c/(2\Delta\nu_{+}) \approx 2{,}8$ cm ; mieux, $Z > 2\Delta\nu_{+}$, soit $d_0 < c/(4\Delta\nu_{+}) \approx 1{,}4$ cm, pour que le pic $\nu_{+}$ d'un ordre ne croise pas le pic $\nu_{-}$ de l'ordre voisin (sans prendre $d_0$ trop petit : la résolution croît avec $p$, donc avec $d_0$).

Pour $d_0 = 1{,}25$ cm : $Z = c/(2d_0) = 12$ GHz $> 2 \times 5{,}4 = 10{,}8$ GHz : **oui, la valeur 1,25 cm convient**.

### II.7.d
#### Solution
Allure de $I(d)$ sur $[d_0 - \delta, d_0 + \delta]$ (pics Brillouin légèrement plus intenses, $G \approx 0{,}99$ contre $0{,}89$) :

```text
I
│         2 3               5 6
│  1      ▲ ▲       4       ▲ ▲      7
│  ▲      │ │       ▲       │ │      ▲
│  │      │ │       │       │ │      │
└──┴──────┴─┴───────┴───────┴─┴──────┴──► d
```

| Pic | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Position | $d_0-\delta$ | $d_0-\delta+\varepsilon$ | $d_0-\varepsilon$ | $d_0$ | $d_0+\varepsilon$ | $d_0+\delta-\varepsilon$ | $d_0+\delta$ |
| Ordre | $p-1$ | $p-1$ | $p$ | $p$ | $p$ | $p+1$ | $p+1$ |
| Fréquence | $\nu_{inc}$ | $\nu_{-}$ | $\nu_{+}$ | $\nu_{inc}$ | $\nu_{-}$ | $\nu_{+}$ | $\nu_{inc}$ |

Sept pics : chaque composante donne un pic par ordre. Outre le triplet d'ordre $p$ autour de $d_0$ et les pics $\nu_{inc}$ d'ordres $p \pm 1$ aux bords, la fenêtre contient le pic d'ordre $p-1$ de $\nu_{-}$, en $(p-1)\lambda_{-}/2 \approx d_0 - \delta + \varepsilon$, et le pic d'ordre $p+1$ de $\nu_{+}$, en $(p+1)\lambda_{+}/2 \approx d_0 + \delta - \varepsilon$. Pour $d_0 = 1{,}25$ cm : $\varepsilon \approx d_0 \times 9{,}6\times10^{-6} \approx 120$ nm et $\delta = \lambda_{inc}/2 = 265$ nm, soit $\varepsilon \approx 0{,}45\,\delta$.

### II.8.a
#### Solution
L'axe du tableau est gradué en fréquence : un déplacement $\delta$ du miroir vaut $Z = 15$ GHz, un déplacement $\varepsilon$ vaut $\Delta\nu_{+} = 5{,}4$ GHz (I.10.b). Les pics $\nu_{inc}$ ($G = 0{,}89$) sont en 0, 15 et 30 GHz ; les pics Brillouin ($G = 0{,}99$) sont à 5,4 GHz de part et d'autre de chacun ($15 - 5{,}4 = 9{,}6$ GHz). Un décalage en fréquence croissant correspond à $d$ décroissant ($\nu = pc/(2d)$ à l'ordre $p$), donc à des ordres décroissants ; en notant $p$ l'ordre du premier pic :

| Décalage (GHz) | 0,0 | 5,4 | 9,6 | 15,0 | 21,4 | 25,6 | 30,0 |
|---|---|---|---|---|---|---|---|
| Ordre | $p$ | $p$ | $p-1$ | $p-1$ | $p-1$ | $p-2$ | $p-2$ |
| Fréquence | $\nu_{inc}$ | $\nu_{+}$ | $\nu_{-}$ | $\nu_{inc}$ | $\nu_{+}$ | $\nu_{-}$ | $\nu_{inc}$ |

avec $\nu_{\pm} = \nu_{inc} \pm 5{,}4$ GHz. Si l'on gradue au contraire l'axe dans le sens des $d$ croissants (miroirs écartés, comme sur le tracé de II.7.d), les ordres croissent ($p$, $p$, $p+1$, $p+1$, $p+1$, $p+2$, $p+2$) et les rôles de $\nu_{+}$ et $\nu_{-}$ s'échangent ($\nu_{inc}$, $\nu_{-}$, $\nu_{+}$, $\nu_{inc}$, $\nu_{-}$, $\nu_{+}$, $\nu_{inc}$).

Remarque : la périodicité $Z = 15$ GHz donne $15 + 5{,}4 = 20{,}4$ GHz et $30 - 5{,}4 = 24{,}6$ GHz ; les valeurs 21,4 et 25,6 du tableau sont vraisemblablement des coquilles de l'énoncé.

### II.8.b
#### Solution
D'après I.10.a à $\theta = 90°$ : $\Delta\nu_{+} = 2nV\sin45°/\lambda_{inc}$, donc :

$$V = \frac{\lambda_{inc}\,\Delta\nu_{+}}{2n\sin45°}$$

$$\boxed{V = \frac{0{,}53\times10^{-6} \times 4{,}8\times10^{9}}{2 \times 1{,}33 \times \sin 45°} \approx 1{,}35\times10^{3}\ \text{m.s}^{-1}}$$

(en supposant l'indice $n = 1{,}33$ inchangé dans l'eau métastable).

### II.9.a
#### Solution
En incidence oblique $\alpha$ (cavité d'air, $n = 1$), le rayon suivant parcourt en plus un aller-retour oblique dans la cavité, de longueur $2d/\cos\alpha$, et ressort décalé de $2d\tan\alpha$ le long du miroir ; pendant ce temps, le rayon précédent parcourt $2d\tan\alpha\sin\alpha$ jusqu'au plan d'onde commun :

$$\Delta L = \frac{2d}{\cos\alpha} - 2d\tan\alpha\sin\alpha = \frac{2d\,(1-\sin^2\alpha)}{\cos\alpha}$$

$$\boxed{\Delta L = 2d\cos\alpha}$$

### II.9.b
#### Solution
Le déphasage entre deux rayons transmis successifs est $\varphi = (2\pi/\lambda_0)\Delta L = (4\pi d\cos\alpha)/\lambda_0$. Chaque aller-retour dans la cavité ajoute deux réflexions d'amplitude $r$, soit un facteur $r^2 = R$ et un déphasage $\varphi$. Le $n$-ième rayon transmis ($n = 1, 2, 3, \dots$, le premier ayant l'amplitude $a$) a donc pour amplitude complexe :

$$\boxed{a_n = a\,R^{\,n-1}\,e^{i(n-1)\varphi}}$$

### II.9.c
#### Solution
Amplitude totale (somme géométrique de raison $x = R e^{i\varphi}$ ; $|x| = R < 1$, donc $x^{N+1} \to 0$ quand $N \to \infty$) :

$$\boxed{A = a\sum_{n=0}^{\infty} R^{n} e^{in\varphi} = \frac{a}{1 - R e^{i\varphi}}}$$

L'intensité est proportionnelle à $|A|^2$ :

$$|A|^2 = \frac{a^2}{1 + R^2 - 2R\cos\varphi} = \frac{a^2}{(1-R)^2 + 4R\sin^2(\varphi/2)}$$

Elle est maximale pour $\sin(\varphi/2) = 0$ : $I_{ref} = I_{max} \propto a^2/(1-R)^2$. On retrouve le facteur de transmission de l'énoncé, avec $\varphi/2 = 2\pi d\cos\alpha/\lambda_0$ :

$$G(\alpha,d) = \frac{I}{I_{max}} = \left[1 + \frac{4R}{(1-R)^2}\sin^2\left(\frac{2\pi}{\lambda_0}d\cos\alpha\right)\right]^{-1}$$

(fonction d'Airy ; on note $F = 4R/(1-R)^2$).

### II.9.d
#### Solution
Dans le plan focal de la lentille, les maxima correspondent aux directions $\alpha$ telles que $2d\cos\alpha = m\lambda_0$ : ce sont des **anneaux concentriques centrés sur l'axe optique** (franges d'égale inclinaison).

### II.9.e
#### Solution
Les pics d'intensité ($G = 1$) correspondent à $\sin(\varphi/2) = 0$ :

$$\boxed{\varphi = 2m\pi \qquad (m \in \mathbb{Z})}$$

soit $2d\cos\alpha = m\lambda_0$.

### II.9.f
#### Solution
Pour $\alpha = 0$ et $R = 1 - \rho$ avec $\rho \ll 1$ : $F = 4R/(1-R)^2 = 4(1-\rho)/\rho^2 \approx 4/\rho^2$, donc :

$$\boxed{G(0,d) \approx \left[1 + \frac{4}{\rho^2}\sin^2\left(\frac{2\pi d}{\lambda_0}\right)\right]^{-1}}$$

Au voisinage d'un pic ($\varphi = 2m\pi + u$ avec $|u| \ll 1$, $\sin^2(\varphi/2) \approx u^2/4$), $G \approx 1/(1 + u^2/\rho^2)$ : **profil lorentzien** en $\varphi$, de demi-largeur à mi-hauteur $\rho$.

### II.10.a
#### Solution
On a déjà rencontré cette notion de **largeur à mi-hauteur** avec la courbe de résonance d'un oscillateur forcé (circuit RLC série ou oscillateur mécanique) : bande passante à $-3$ dB (puissance divisée par deux), ou encore la largeur naturelle des raies spectrales.

### II.10.b
#### Solution
$d_0 = p\lambda_0/2$ avec $\lambda_0 = \lambda_{inc} = 0{,}53$ µm :

$$\boxed{p = \frac{2d_0}{\lambda_0} = \frac{2 \times 1{,}2615\times10^{-2}}{0{,}53\times10^{-6}} \approx 4{,}76\times10^{4}}$$

(l'entier le plus proche est $p = 47\,604$ ; la précision de $\lambda_0$ ne garantit que les premiers chiffres).

### II.10.c
#### Solution
$G_{max} = 1$ ; on cherche l'intervalle autour de $d_0$ où $G(0,d) > 1/2$. D'après II.9.f, il faut $(4/\rho^2)\sin^2(2\pi d/\lambda_0) < 1$. Avec $d = d_0 + x$ et $2\pi d_0/\lambda_0 = p\pi$, on a $|\sin(2\pi d/\lambda_0)| = |\sin(2\pi x/\lambda_0)| \approx 2\pi|x|/\lambda_0$, d'où $|x| < \rho\lambda_0/(4\pi)$ :

$$d^{\pm} = d_0 \pm \frac{\rho\lambda_0}{4\pi}$$

$$\boxed{\Delta d = d^{+} - d^{-} = \frac{\rho\lambda_0}{2\pi}}$$

### II.10.d
#### Solution
À l'ordre $p$ fixé, deux longueurs d'onde $\lambda$ et $\lambda + \Delta\lambda$ donnent des pics en $d = p\lambda/2$ et $d + p\Delta\lambda/2$, séparés de $p\Delta\lambda/2$. Ils sont distinguables si cette séparation dépasse la demi-largeur $\Delta d/2$ (le « $\Delta\lambda/2$ » de l'énoncé se lit $\Delta d/2$, sinon $\rho$ n'interviendrait pas) :

$$\frac{p\,\Delta\lambda}{2} > \frac{\Delta d}{2} = \frac{\rho\lambda_0}{4\pi}$$

$$\boxed{\Delta\lambda_{min} = \frac{\rho\,\lambda_0}{2\pi p} \qquad \text{soit} \qquad \frac{\Delta\lambda_{min}}{\lambda_0} = \frac{\rho}{2\pi p}}$$

(pouvoir de résolution $\mathcal{R} = \lambda_0/\Delta\lambda_{min} = 2\pi p/\rho$.)

### II.10.e
#### Solution
Pour $\rho \ll 1$, la largeur d'un pic $\Delta d = \rho\lambda_0/(2\pi)$ est très petite devant l'écart $\delta = \lambda_0/2$ entre deux pics ($\Delta d/\delta = \rho/\pi$), et entre les pics $G$ descend jusqu'à $G_{min} \approx \rho^2/4 \ll 1$. **Les pics sont très fins et l'intensité est négligeable entre eux**, ce qui justifie l'hypothèse de II.4.a (intensité très faible hors des $d_p$).

### II.11
#### Solution
$R = 0{,}95$, donc $\rho = 0{,}05$, avec $p \approx 4{,}76\times10^{4}$ et $\lambda_0 = 0{,}53$ µm.

Largeur à mi-hauteur en $d$ :

$$\boxed{\Delta d = \frac{\rho\lambda_0}{2\pi} = \frac{0{,}05 \times 0{,}53\times10^{-6}}{2\pi} \approx 4{,}2\ \text{nm}}$$

Résolution spectrale :

$$\boxed{\frac{\Delta\lambda_{min}}{\lambda_0} = \frac{\rho}{2\pi p} = \frac{0{,}05}{2\pi \times 4{,}76\times10^{4}} \approx 1{,}7\times10^{-7} \quad (\Delta\lambda_{min} \approx 0{,}09\ \text{pm})}$$

Minimum du facteur de transmission (entre les pics) :

$$\boxed{G_{min} = \frac{1}{1+F} = \frac{(1-R)^2}{(1-R)^2 + 4R} = \frac{0{,}0025}{3{,}8025} \approx 6{,}6\times10^{-4}}$$

**Conclusion** : le décalage Brillouin de l'eau saturante à 50 °C vaut $\Delta\lambda \approx 5{,}1$ pm (5,4 GHz), très supérieur à $\Delta\lambda_{min} \approx 0{,}09$ pm (largeur des pics $\approx 0{,}2$ GHz en fréquence) : **le décalage est parfaitement résolu**, avec un contraste élevé ($G_{min} \approx 7\times10^{-4}$). De plus $Z = c/(2d_0) \approx 11{,}9$ GHz $> 2\Delta\nu_{+}$ pour $d_0 = 1{,}2615$ cm : pas de recouvrement d'ordres. L'observation est possible.

### II.12
#### Solution
Ondes stationnaires dans la cavité ($0 < x < d$, murs parfaitement réfléchissants) : $\phi(x) = A\sin(kx)$ avec $\phi(d) = 0$, soit $kd = p\pi$, c'est-à-dire :

$$\boxed{2d = p\lambda, \qquad k_p = \frac{p\pi}{d}, \qquad \nu_p = \frac{pc}{2d}}$$

On retrouve la condition d'interférences constructives $d_p = p\lambda/2$ de II.4.a, et l'écart entre deux modes successifs, $\nu_{p+1} - \nu_p = c/(2d)$, est l'intervalle spectral libre $Z$ de II.7.c : **les pics de l'interféromètre sont les modes propres (résonances) de la cavité**, la phase accumulée sur un aller-retour valant $2p\pi$.

## Partie III — Particule encagée dans un puits de potentiel infini

### III.1
#### Solution
Équation de Schrödinger dépendant du temps :

$$\boxed{i\hbar\frac{\partial\Psi}{\partial t} = \hat{H}\Psi = -\frac{\hbar^2}{2m}\frac{\partial^2\Psi}{\partial x^2} + U(x)\Psi}$$

Pour une fonction d'onde stationnaire $\Psi(x,t) = \phi(x)e^{-iEt/\hbar}$ : $-\frac{\hbar^2}{2m}\phi'' + U\phi = E\phi$.

### III.2
#### Solution
Pour $x < -a$ et $x > a$, $U \to +\infty$. L'équation $-\frac{\hbar^2}{2m}\phi'' + U\phi = E\phi$ à énergie $E$ finie impose :

$$\boxed{\phi(x) = 0 \quad \text{pour} \quad x \leq -a \ \text{et} \ x \geq a}$$

**Commentaire** : la particule est strictement confinée dans le puits ; par continuité de $\phi$, on a les conditions aux limites $\phi(-a) = \phi(a) = 0$.

### III.3
#### Solution
Dans $-a < x < a$ ($U = 0$) : $\phi'' + k^2\phi = 0$ avec $k = \sqrt{2mE}/\hbar$. La solution générale $\phi(x) = A\cos kx + B\sin kx$ et les conditions $\phi(\pm a) = 0$ donnent $A\cos ka = 0$ et $B\sin ka = 0$ : solutions paires ($B = 0$, $ka = (2j+1)\pi/2$) ou impaires ($A = 0$, $ka = j\pi$, $j \geq 1$), soit globalement :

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
φ1 (n = 1, paire)             φ2 (n = 2, impaire)

      ╭───╮                               ╭───╮
    ╱       ╲                            ╱     ╲
──┴─────┼─────┴── x           ──┬───────┼───────┴── x
 -a     0     +a                 ╲     ╱
                                  ╰───╯
                               -a       0       +a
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
L'énoncé donne $\sqrt{\langle x^2 \rangle} = a/\sqrt{3}$. Comme $\langle x \rangle = 0$ (III.8), l'écart-type de position vaut :

$$\boxed{\Delta x = \sqrt{\langle x^2\rangle - \langle x\rangle^2} = \frac{a}{\sqrt{3}} \approx 0{,}58\,a}$$

Remarque : $a/\sqrt{3}$ est la valeur d'une densité de probabilité uniforme sur $[-a, a]$. Le calcul exact dans l'état fondamental (deux intégrations par parties) donne

$$\langle x^2 \rangle = \frac{1}{a}\int_{-a}^{a} x^2\cos^2\left(\frac{\pi x}{2a}\right)dx = a^2\left(\frac{1}{3} - \frac{2}{\pi^2}\right)$$

soit $\Delta x \approx 0{,}36\,a$ : l'ordre de grandeur, une fraction de $a$, est le même.

### III.10
#### Solution
Par Heisenberg, $\Delta p \gtrsim \hbar/(2\Delta x) = \sqrt{3}\,\hbar/(2a) \approx 0{,}9\,\hbar/a$, soit **l'ordre de grandeur $\Delta p \sim \hbar/a$** (valeur exacte, puisque $\langle p \rangle = 0$ : $\Delta p = \sqrt{2mE_1} = \pi\hbar/(2a) \approx 1{,}6\,\hbar/a$).

L'énergie du fondamental vaut $E_1 = \pi^2\hbar^2/(8ma^2) \approx 1{,}2\,\hbar^2/(ma^2)$, du même ordre que $(\Delta p)^2/(2m) \sim \hbar^2/(2ma^2)$ : **oui, c'est cohérent** — l'énergie de confinement est bien l'énergie cinétique minimale imposée par l'incertitude de position.

## Bilan

- **Dualité onde-corpuscule** : $E = h\nu = \hbar\omega$, $\vec{p} = \hbar\vec{k}$ (photon : $p = h/\lambda = nh/\lambda_0$ dans un milieu d'indice $n$) ; onde de matière $\lambda = h/\sqrt{2mE}$ (électron accéléré : $U \approx 150$ V pour $\lambda = 0{,}1$ nm) ; à 300 K, $\lambda_{\text{électron}} \approx 6$ nm $\gg a$, électron de conduction quantique ; phonon : $q = h\nu/V$, $e_p = h\nu$ (très inférieurs aux photons visibles) ; choc photon-phonon : conservation de $\vec{p}$ et de $E$, décalage Brillouin $\Delta\nu = (2nV/\lambda_{inc})\sin(\theta/2) \approx 5{,}4$ GHz à 90° ($\Delta\lambda/\lambda \approx 9{,}6\times10^{-6}$).
- **Fabry-Pérot** : $\Delta L = 2d$ (incidence normale), $p = 2d/\lambda$, FSR $Z = c/(2d)$, facteur d'Airy $G = 1/(1 + F\sin^2(\varphi/2))$ avec $F = 4R/(1-R)^2$ et $\varphi = 4\pi d\cos\alpha/\lambda_0$, pics lorentziens de largeur à mi-hauteur $\Delta d = \rho\lambda_0/(2\pi)$ ($\rho = 1-R$), $\Delta\lambda_{min}/\lambda_0 = \rho/(2\pi p)$ ; pour $R = 0{,}95$ : $\Delta\lambda_{min} \approx 0{,}09$ pm, $G_{min} \approx 6{,}6\times10^{-4}$ → le doublet Brillouin (5,4 GHz) est résolu. Les pics sont les modes de la cavité ($2d = p\lambda$).
- **Puits infini** : $E_n = n^2\pi^2\hbar^2/(8ma^2)$, $\phi_n$ paire/impaire alternée, $\langle x\rangle = 0$, $\Delta x = a/\sqrt{3}$, $E \geq \hbar^2/(8ma^2) > 0$ (Heisenberg), $\Delta p \sim \hbar/a$ cohérent avec $E_1$.
- **Points d'énoncé à signaler** : valeurs 21,4 et 25,6 GHz du tableau 1 (20,4 et 24,6 attendus), « $\Delta\lambda/2$ » lu $\Delta d/2$ en II.10.d, valeur $a/\sqrt{3}$ approchée en III.9.
