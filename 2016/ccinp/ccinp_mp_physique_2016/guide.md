# CCINP MP — Physique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3206c3d944c89ab791afc72d65807a470cdd180c#diff-7c2c06084a5f864f130c3caf01c929acdcfe51142984ecdd4f5dc8f23a7fc16b) |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière MP, session 2016 (vendredi 6 mai, 8 h–12 h, **4 heures**, calculatrices autorisées). Intitulé : « Physique des ondes et particules associées ». Le sujet comporte **trois parties indépendantes** et une cinquantaine de questions numérotées I.1 à III.10 (avec sous-questions) :

- **Partie I — Dualité onde-corpuscule** : relations d'Einstein–de Broglie ($E = h\nu$, $\vec{p} = \hbar\vec{k}$) pour le photon, onde de matière d'un électron accéléré, phonon acoustique, puis choc photon-phonon (diffusion Brillouin) avec conservation de l'énergie et de la quantité de mouvement et calcul du décalage Brillouin ;
- **Partie II — Interférométrie à fort pouvoir de résolution** : interféromètre de Fabry-Pérot (différence de marche, ordres, intervalle spectral libre, facteur de transmission d'Airy, largeur des pics à mi-hauteur, pouvoir de résolution), appliqué à la séparation des trois composantes Brillouin du spectre issu de la cuve d'eau ;
- **Partie III — Particule encagée dans un puits de potentiel infini** : équation de Schrödinger, niveaux d'énergie quantifiés, fonctions d'onde, inégalité de Heisenberg, caractéristiques de l'état fondamental.

**Notions du programme mobilisées** : ondes (relation de dispersion, interférences à $N$ ondes, différence de marche), optique ondulatoire (Fabry-Pérot, fonction d'Airy, pouvoir de résolution), dualité onde-corpuscule (photon, phonon, électron), mécanique quantique (puits infini, Heisenberg), conservation de la quantité de mouvement et de l'énergie.

**Difficulté et gestion du temps** : 4 h pour une cinquantaine de questions, beaucoup de questions courtes et indépendantes — avancer sans s'arrêter, noter les applications numériques rapides (I.2, I.5.b, I.6, I.8.c, I.10.b, II.8.b, II.10.b, II.11) qui rapportent des points sûrs. Les questions les plus « cours » (I.1, I.4, I.7, I.9, III.1, III.2) se traitent en quelques lignes. Ne pas bloquer sur une question de calcul : la suite est indépendante.

**Questions abordables à ne pas manquer** : I.1–I.4 (relations de de Broglie), I.8 (phonon), I.9 (conservations), II.1–II.3 (géométrie du Fabry-Pérot), II.9.e–II.9.f (Airy), II.12 (modes), III.1–III.4 (puits infini classique).

**Remarques sur l'énoncé** : le tableau 1 donne 21,4 et 25,6 GHz là où la périodicité $Z = 15$ GHz donne 20,4 et 24,6 GHz (coquille probable, II.8.a) ; en II.10.d, « supérieur à $\Delta\lambda/2$ » se lit « supérieur à $\Delta d/2$ » ; en III.9, la valeur $a/\sqrt{3}$ fournie est celle d'une densité uniforme (valeur exacte en remarque).

## Partie I — Dualité onde-corpuscule

Cette partie applique les relations de de Broglie–Einstein au photon, à l'électron et au phonon, puis écrit les lois de conservation dans le choc photon-phonon (diffusion Brillouin). **Rappels de cours** : pour toute particule, $E = \hbar\omega$ et $\vec{p} = \hbar\vec{k}$ ; photon de masse nulle : $E = pc$ ; longueur d'onde de de Broglie $\lambda = h/p$ ; théorème de l'énergie cinétique $eU = \Delta E_c$ pour une charge accélérée ; théorème de la quantité de mouvement pour un système isolé.

### I.1
> [!INDICATION]
> Quelles relations lient énergie/pulsation et quantité de mouvement/vecteur d'onde pour n'importe quelle particule ?

> [!INDICATION]
> Le photon est sans masse : quelle relation relativiste relie alors $E$, $p$ et $c$, et qu'en déduit-on pour $\omega$ et $k$ ?

#### Solution
Pour une onde plane monochromatique ($\omega$, $\vec{k}$), les relations d'Einstein–de Broglie donnent :

$$E = \hbar\omega = h\nu$$

$$\vec{p} = \hbar\vec{k}$$

Le photon ayant une masse nulle, la relation $E^2 = p^2c^2 + m^2c^4$ se réduit à $E = pc$, d'où $\omega = c\,k$ (et $k = 2\pi/\lambda$) dans le vide.

> [!METHODE]
> Retenez le « kit de survie » de la dualité : $E = h\nu = \hbar\omega$, $\vec{p} = \hbar\vec{k} = (h/\lambda)\vec{u}$, valables pour toute particule (photon, phonon, électron).

### I.2
> [!INDICATION]
> Exprimer l'énergie d'un photon en fonction de sa longueur d'onde ($E = hc/\lambda$), puis évaluer avec $\lambda$ au milieu du domaine indiqué.

> [!INDICATION]
> Pour les X diffractés par un cristal : quelle loi relie $\lambda$ au paramètre de maille (loi de Bragg) ? En déduire l'ordre de grandeur de $\lambda$ puis de $E$ en eV.

#### Solution
Avec $hc = 6{,}6\times10^{-34} \times 3{,}0\times10^{8} = 1{,}98\times10^{-25}$ J·m.

Photon visible, $\lambda \approx 500$ nm (domaine 400–800 nm) :

$$E_{\text{visible}} = \frac{1{,}98\times10^{-25}}{5\times10^{-7}} \approx 4{,}0\times10^{-19}\ \text{J} \approx 2{,}5\ \text{eV}$$

**Ordre de grandeur : quelques eV (1 à 3 eV).**

Photon X : la loi de Bragg $2d\sin\theta = p\lambda$ avec $d \sim 0{,}1$ nm impose $\lambda \sim 0{,}1$ nm :

$$E_{\text{X}} = \frac{1{,}98\times10^{-25}}{10^{-10}} \approx 2{,}0\times10^{-15}\ \text{J} \approx 1{,}2\times10^{4}\ \text{eV}$$

**Ordre de grandeur : la dizaine de keV ($\sim 10^{4}$ eV).**

> [!PIEGE]
> Convertir en eV en divisant par $e = 1{,}6\times10^{-19}$ C ; ne pas confondre le domaine visible (quelques centaines de nm, ordre 1 eV) et le domaine X (10 pm à 100 nm dans le tableau de l'énoncé ; la diffraction cristalline sélectionne $\lambda \sim a \sim 0{,}1$ nm).

### I.3
> [!INDICATION]
> Dans le milieu d'indice $n$, quelle est la longueur d'onde $\lambda$ et la vitesse de phase $v_\varphi = \omega/k$ ?

> [!INDICATION]
> Appliquer la relation de de Broglie $p = \hbar k$ avec $k = n\omega/c$. Que vaut $\lambda$ en fonction de $\lambda_0$ ?

#### Solution
Dans le milieu, $\lambda = \lambda_0/n = c/(n\nu)$ et $v_\varphi = \omega/k = c/n$, donc $k = n\omega/c$. Par de Broglie :

$$\boxed{p = \hbar k = \frac{h}{\lambda} = \frac{n\,h}{\lambda_0}}$$

C'est la quantité de mouvement dite « de Minkowski » : $p = h/\lambda$ avec $\lambda$ mesurée **dans le milieu**.

### I.4
> [!INDICATION]
> Écrire directement les relations de de Broglie pour une particule d'énergie $E$ et de quantité de mouvement $\vec{p}$.

#### Solution
$$\vec{k} = \frac{\vec{p}}{\hbar}, \qquad \omega = \frac{E}{\hbar}$$

Pour une particule non relativiste, $E = p^2/(2m)$, donc $k = \sqrt{2mE}/\hbar$ et $\omega = E/\hbar$.

### I.5.a
> [!INDICATION]
> Théorème de l'énergie cinétique pour l'électron accéléré de 0 à $v$ sous la tension $U$ : quelle énergie cinétique acquiert-il ?

> [!INDICATION]
> En déduire $p$, puis $\lambda = h/p$.

#### Solution
$$eU = \frac{p^2}{2m_e} \quad\Rightarrow\quad p = \sqrt{2m_e eU}$$

$$\boxed{\lambda = \frac{h}{\sqrt{2m_e eU}}}$$

### I.5.b
> [!INDICATION]
> Égaler la formule de I.5.a à $\lambda_X = 0{,}1$ nm et isoler $U$. Attention aux unités (tout en SI).

#### Solution
$$U = \frac{h^2}{2m_e e \lambda_X^2} = \frac{(6{,}6\times10^{-34})^2}{2 \times 9{,}1\times10^{-31} \times 1{,}6\times10^{-19} \times (10^{-10})^2}$$

$$\boxed{U \approx 1{,}5\times10^{2}\ \text{V} \approx 150\ \text{V}}$$

> [!METHODE]
> Formule classique à connaître : $\lambda\text{ (nm)} \approx 1{,}23/\sqrt{U\text{ (V)}}$ pour un électron — on retrouve l'ordre de grandeur 0,1 nm pour $U \sim 150$ V.

### I.6
> [!INDICATION]
> Équipartition : à 300 K, quelle est la vitesse « thermique » $v$ de l'électron ($\frac{1}{2}mv^2 = \frac{3}{2}k_BT$) ?

> [!INDICATION]
> Calculer alors $\lambda = h/(m_e v)$ et comparer à $a \approx 10^{-10}$ m. Que conclure sur le caractère quantique de l'électron vis-à-vis du réseau ?

#### Solution
$$v = \sqrt{\frac{3k_B T}{m_e}} = \sqrt{\frac{3 \times 1{,}4\times10^{-23} \times 300}{9{,}1\times10^{-31}}} \approx 1{,}2\times10^{5}\ \text{m.s}^{-1}$$

$$\lambda = \frac{h}{m_e v} \approx \frac{6{,}6\times10^{-34}}{9{,}1\times10^{-31} \times 1{,}2\times10^{5}} \approx 6\ \text{nm}$$

$\lambda/a \approx 60 \gg 1$ : la longueur d'onde de de Broglie dépasse largement le paramètre de maille (et la distance entre électrons libres, du même ordre) ; les fonctions d'onde s'étendent sur de nombreuses mailles et se recouvrent. **Oui, l'électron de conduction doit être considéré comme quantique.**

> [!PIEGE]
> Le critère pertinent est la comparaison de $\lambda_{\text{de Broglie}}$ au paramètre de maille $a$, pas la valeur absolue de $\lambda$. Si $\lambda \ll a$, la particule se comporte en corpuscule classique ; ici $\lambda \gg a$ → comportement quantique.

### I.7
> [!INDICATION]
> Citer trois fondateurs de la physique quantique et dater leurs travaux (pensez : rayonnement du corps noir, effet photoélectrique, ondes de matière).

#### Solution
Par ordre chronologique : **Max Planck** (1900, quantification de l'énergie du rayonnement), **Albert Einstein** (1905, photon et effet photoélectrique), **Louis de Broglie** (1924, ondes de matière). (Sont aussi acceptables : N. Bohr 1913, W. Heisenberg 1925, E. Schrödinger 1926.)

### I.8.a
> [!INDICATION]
> L'onde sonore a pour vecteur d'onde $\vec{k} = (2\pi\nu/V)\vec{u}$. Quelle est la quantité de mouvement du phonon associé (de Broglie) ?

#### Solution
$$\boxed{\vec{q} = \hbar\vec{k} = \frac{h\nu}{V}\,\vec{u}}$$

### I.8.b
> [!INDICATION]
> L'énergie du phonon est celle du quantum d'énergie de l'onde sonore.

#### Solution
$$\boxed{e_p = h\nu}$$

### I.8.c
> [!INDICATION]
> $q = h\nu/V$ (quantité de mouvement, en kg.m.s$^{-1}$) avec $\nu = 1{,}0$ kHz et $V = 1{,}5$ km/s ; puis $e_p = h\nu$ en joules, à convertir en eV.

#### Solution
$$\boxed{q = \frac{h\nu}{V} = \frac{6{,}6\times10^{-34} \times 1{,}0\times10^{3}}{1{,}5\times10^{3}} = 4{,}4\times10^{-34}\ \text{kg.m.s}^{-1}}$$

$$e_p = h\nu = 6{,}6\times10^{-31}\ \text{J} \approx \boxed{4{,}1\times10^{-12}\ \text{eV}}$$

### I.8.d
> [!INDICATION]
> Comparer ordre de grandeur de l'énergie et de la quantité de mouvement du phonon à ceux d'un photon visible ($\lambda \approx 500$ nm).

#### Solution
Photon visible : $E_{\text{ph}} \approx 2{,}5$ eV, $p_{\text{ph}} = h/\lambda \approx 1{,}3\times10^{-27}$ kg.m.s$^{-1}$. Le phonon de 1 kHz a donc une énergie $\approx 6\times10^{11}$ fois plus faible et une quantité de mouvement $\approx 3\times10^{6}$ fois plus faible que le photon visible : **phonon « mou » et peu énergétique** devant le photon.

### I.9
> [!INDICATION]
> Que signifie « système isolé » pour les forces extérieures ? Appliquer le théorème de la quantité de mouvement.

> [!INDICATION]
> Dans un choc entre deux particules, quelle autre grandeur se conserve toujours ?

#### Solution
Système isolé : $\vec{F}_{\text{ext}} = \vec{0}$, donc $d\vec{P}/dt = \vec{F}_{\text{ext}} = \vec{0}$ : **la quantité de mouvement totale $\vec{P}$ est conservée**. **L'énergie totale se conserve aussi** (système isolé : aucun échange d'énergie avec l'extérieur).

> [!METHODE]
> Dans tout choc de particules (Compton, Brillouin…), écrire les deux conservations : $\vec{p}_{\text{avant}} = \vec{p}_{\text{après}}$ et $E_{\text{avant}} = E_{\text{après}}$.

### I.10.a
> [!INDICATION]
> La figure 1 (a) représente la conservation de $\vec{p}$ : $\vec{p}_{diff} = \vec{p}_{inc} + \vec{q}$ (annihilation). Les fréquences étant quasiment égales, $p_{inc} \approx p_{diff} = nh/\lambda_{inc}$ ; en déduire $q$ par la géométrie (triangle isocèle, angle $\theta$).

> [!INDICATION]
> Conservation de l'énergie : $h\nu_{inc} + e_p = h\nu_{diff}$ avec $e_p = qV$ (I.8). En déduire $\Delta\nu_{+} = \nu_{diff} - \nu_{inc}$.

#### Solution
Par conservation de la quantité de mouvement et $p_{inc} \approx p_{diff} = nh/\lambda_{inc}$ (triangle isocèle), on retrouve l'expression de l'énoncé :

$$q \simeq \frac{2nh}{\lambda_{inc}}\sin\frac{\theta}{2}$$

Conservation de l'énergie (annihilation du phonon) :

$$\Delta\nu_{+} = \nu_{diff} - \nu_{inc} = \frac{e_p}{h} = \frac{qV}{h}$$

$$\boxed{\Delta\nu_{+} = \frac{2nV}{\lambda_{inc}}\sin\frac{\theta}{2}}$$

(création d'un phonon : décalage opposé, $-\Delta\nu_{+}$).

> [!PIEGE]
> Le signe dépend du processus : annihilation → le photon gagne l'énergie du phonon ($\nu_{diff} > \nu_{inc}$, composante $\lambda_{+}$) ; création → $\nu_{diff} < \nu_{inc}$ (composante $\lambda_{-}$). Ne pas oublier le facteur $n$ (le photon se propage dans l'eau) ni le $\sin(\theta/2)$.

### I.10.b
> [!INDICATION]
> Appliquer la formule de I.10.a avec $\theta = 90°$, $V = 1\,525$ m/s, $n = 1{,}33$ et $\lambda_{inc} = 0{,}53$ µm (laser). Résultat en Hz.

> [!INDICATION]
> Pour le relatif : $\Delta\lambda/\lambda = -\Delta\nu/\nu$ avec $\nu_{inc} = c/\lambda_{inc}$.

#### Solution
$$\boxed{\Delta\nu = \frac{2 \times 1{,}33 \times 1\,525 \times \sin 45°}{0{,}53\times10^{-6}} \approx 5{,}4\times10^{9}\ \text{Hz} = 5{,}4\ \text{GHz}}$$

$$\boxed{\frac{\Delta\lambda_{+}}{\lambda_{inc}} = -\frac{\Delta\nu_{+}}{\nu_{inc}} = -\frac{2nV}{c}\sin\frac{\theta}{2} \approx -9{,}6\times10^{-6}}$$

(soit $|\Delta\lambda_{+}| \approx 5{,}1$ pm ; $\lambda_{+} < \lambda_{inc}$). Cette valeur de 5,4 GHz est cohérente avec le tableau 1 de l'énoncé.

### I.10.c
> [!INDICATION]
> Quel pouvoir de résolution $\mathcal{R} = \lambda/\Delta\lambda = \nu/\Delta\nu$ faut-il atteindre ? Un réseau atteint $\mathcal{R} = mN$ (ordre $m$, $N$ traits éclairés) : que vaut $mN$ typiquement ?

#### Solution
$$\mathcal{R}_{\text{requis}} = \frac{\nu_{inc}}{\Delta\nu} \approx \frac{5{,}66\times10^{14}}{5{,}4\times10^{9}} \approx 1{,}0\times10^{5}$$

Un spectromètre à réseau atteint $\mathcal{R} = mN \sim 10^{5}$ au mieux (grand réseau, $N$ grand) : **c'est juste, en pratique insuffisant** — d'où l'intérêt de l'interféromètre de Fabry-Pérot étudié en partie II.

#### Compléments de cours — Partie I (dualité onde-corpuscule et diffusion Brillouin)

**Relations de de Broglie–Einstein.** Pour toute particule : $E = \hbar\omega = h\nu$ et $\vec{p} = \hbar\vec{k}$, avec $k = 2\pi/\lambda$. Photon ($m = 0$) : $E = pc$, $\omega = ck$ dans le vide ; dans un milieu d'indice $n$, $p = h/\lambda = nh/\lambda_0$. Onde de matière non relativiste : $\lambda = h/\sqrt{2mE}$.

**Électron accéléré.** $eU = p^2/(2m_e)$ → $\lambda = h/\sqrt{2m_e eU}$ ; application : $\lambda = 0{,}1$ nm pour $U \approx 150$ V. Ordre de grandeur usuel : $\lambda\text{ (nm)} \approx 1{,}23/\sqrt{U\text{ (V)}}$.

**Critère de « quanticité ».** Les effets ondulatoires (diffraction) apparaissent quand $\lambda_{\text{de Broglie}}$ est comparable ou supérieure à la longueur caractéristique du milieu (ici la maille $a$). Électron thermique à 300 K : $v \approx 1{,}2\times10^{5}$ m/s, $\lambda \approx 6$ nm $\gg a \approx 0{,}1$ nm → électron de conduction quantique.

**Phonon.** Quantum de vibration acoustique : $e_p = h\nu$, $\vec{q} = (h\nu/V)\vec{u}$ (soit $e_p = qV$). Énergie et impulsion très faibles devant celles du photon visible.

**Choc photon-phonon (diffusion Brillouin).** Système isolé → conservation de $\vec{P}$ et de $E$. Géométrie : $p_{inc} \approx p_{diff} = nh/\lambda_{inc}$, d'où $q = (2nh/\lambda_{inc})\sin(\theta/2)$ et $\Delta\nu = \pm(2nV/\lambda_{inc})\sin(\theta/2)$. À 90° dans l'eau ($n = 1{,}33$, $V = 1\,525$ m/s, $\lambda_{inc} = 0{,}53$ µm) : $\Delta\nu \approx 5{,}4$ GHz.

## Partie II — Interférométrie à fort pouvoir de résolution

Cette partie étudie l'interféromètre de Fabry-Pérot (deux miroirs parallèles très réfléchissants, séparés par de l'air) : différence de marche, ordres, balayage de $d$, intervalle spectral libre, puis facteur de transmission exact (fonction d'Airy) et largeur des pics, enfin le pouvoir de résolution appliqué au doublet Brillouin. **Rappels de cours** : interférences à $N$ ondes constructives quand toutes les ondes sont en phase ($\varphi = 2m\pi$) ; somme d'une progression géométrique $\sum_{n=0}^{\infty} x^n = 1/(1-x)$ pour $|x| < 1$ ; largeur à mi-hauteur d'une résonance (cf. oscillateur forcé, bande passante à $-3$ dB).

### II.1
> [!INDICATION]
> Sur la figure 2 (incidence normale), comparer le trajet du rayon qui ressort après 0, 1, 2… allers-retours dans la cavité : quelle distance supplémentaire parcourt chaque rayon émergent par rapport au précédent ?

#### Solution
Chaque aller-retour ajoute $2d$ ; entre deux rayons émergents successifs :

$$\boxed{\Delta L = 2d}$$

### II.2
> [!INDICATION]
> Pour que $N$ ondes interfèrent constructivement, quelle condition sur le déphasage entre deux ondes successives ?

#### Solution
Il faut que les $N$ ondes soient en phase : $\varphi = (2\pi/\lambda)\Delta L = 2m\pi$, soit :

$$\boxed{\Delta L = m\lambda \qquad (m \in \mathbb{Z})}$$

### II.3
> [!INDICATION]
> L'ordre d'interférence $p$ est défini par $p = \Delta L/\lambda$. Le remplacer par le $\Delta L$ de II.1.

#### Solution
$$\boxed{p = \frac{2d}{\lambda}}$$

### II.4.a
> [!INDICATION]
> Écrire la condition d'interférence constructive en fonction de $d$ : quelles valeurs $d_p$ de $d$ la satisfont ?

> [!INDICATION]
> Pour des miroirs très réfléchissants, que vaut l'intensité entre deux maxima (cf. partie II.9) ? Tracer l'allure.

#### Solution
$2d = p\lambda_0$ :

$$\boxed{d_p = p\,\frac{\lambda_0}{2}}$$

$I(d)$ : pics très fins et périodiques (période $\lambda_0/2$), intensité maximale en $d_p$, quasi nulle ailleurs :

```text
I
│    ▲       ▲       ▲       ▲
│    │       │       │       │
└────┴───────┴───────┴───────┴──── d
    d1      d2      d3      d4   (d_{p+1} - d_p = λ0/2)
```

### II.4.b
> [!INDICATION]
> Quelle est la période de la courbe $I(d)$ de II.4.a ?

#### Solution
$$\boxed{\delta = d_{p+1} - d_p = \frac{\lambda_0}{2}}$$

### II.5
> [!INDICATION]
> La fréquence $\nu = c/\lambda$ varie en sens inverse de $\lambda$. Ranger $\nu_{-}$, $\nu_{inc}$, $\nu_{+}$ par ordre croissant.

#### Solution
$\lambda_{-} > \lambda_{inc} > \lambda_{+}$ implique :

$$\boxed{\nu_{-} < \nu_{inc} < \nu_{+}}$$

avec $\nu_{\pm} = \nu_{inc} \pm \Delta\nu_{+}$ ($\Delta\nu_{+} \approx 5{,}4$ GHz).

### II.6
> [!INDICATION]
> $d_0$ est un pic d'ordre $p$ pour $\lambda_{inc}$ : écrire $2d_0 = p\lambda_{inc}$ et isoler $p$.

#### Solution
$$\boxed{p = \frac{2d_0}{\lambda_{inc}}}$$

### II.7.a
> [!INDICATION]
> Les ordres $p \pm 1$ pour la même longueur d'onde correspondent à $d = (p \pm 1)\lambda_{inc}/2$. Exprimer avec $d_0$ et $\delta = \lambda_{inc}/2$ (II.4.b).

#### Solution
$$\boxed{d = d_0 \pm \delta = d_0 \pm \frac{\lambda_{inc}}{2}}$$

### II.7.b
> [!INDICATION]
> Les pics d'ordre $p$ des composantes $\lambda_{\pm}$ sont à $d = p\lambda_{\pm}/2$. Remplacer $p$ par $2d_0/\lambda_{inc}$.

#### Solution
$$\boxed{d = d_0\,\frac{\lambda_{\pm}}{\lambda_{inc}} = d_0 \pm \varepsilon, \qquad \varepsilon = d_0\,\frac{|\lambda_{\pm}-\lambda_{inc}|}{\lambda_{inc}}}$$

($d_0 - \varepsilon$ pour $\lambda_{+}$ ; $d_0 + \varepsilon$ pour $\lambda_{-}$ ; aussi $\varepsilon = d_0\,\Delta\nu_{+}/\nu_{inc}$.)

### II.7.c
> [!INDICATION]
> Exprimer $\varepsilon$ avec $\Delta\nu_{+}/\nu_{inc}$ (II.7.b) et $\delta = \lambda_{inc}/2$, puis former $Z = \Delta\nu_{+}\,\delta/\varepsilon$.

> [!INDICATION]
> Si $\Delta\nu_{+} > Z$, où tombent les pics Brillouin d'ordre $p$ par rapport aux pics d'ordres $p \pm 1$ ? En déduire la condition sur $d_0$, puis tester $d_0 = 1{,}25$ cm avec $\Delta\nu_{+} = 5{,}4$ GHz.

#### Solution
Avec $\varepsilon = d_0\,\Delta\nu_{+}/\nu_{inc}$ et $\delta = \lambda_{inc}/2$ :

$$\boxed{Z = \Delta\nu_{+}\,\frac{\varphi}{\varepsilon} = \frac{\lambda_{inc}\,\nu_{inc}}{2d_0} = \frac{c}{2d_0}}$$

Si $\Delta\nu_{+} > Z$, alors $\varepsilon > \delta$ : les pics Brillouin d'ordre $p$ se mêlent aux ordres voisins, **on ne peut pas travailler** (attribution ambiguë). Il faut $Z > \Delta\nu_{+}$, soit $d_0 < c/(2\Delta\nu_{+}) \approx 2{,}8$ cm ; mieux, $Z > 2\Delta\nu_{+}$, soit $d_0 < c/(4\Delta\nu_{+}) \approx 1{,}4$ cm, pour que le pic $\nu_{+}$ d'un ordre ne croise pas le pic $\nu_{-}$ de l'ordre voisin.

Pour $d_0 = 1{,}25$ cm : $Z = c/(2d_0) = 12$ GHz $> 10{,}8$ GHz → **1,25 cm convient**.

> [!METHODE]
> Règle pratique d'un Fabry-Pérot balayé en $d$ : l'intervalle spectral libre vaut $c/(2d)$ ; il doit englober tout le spectre utile pour lever les ambiguïtés d'ordre.

### II.7.d
> [!INDICATION]
> Dans la fenêtre $[d_0-\delta, d_0+\delta]$, placer les pics : ordres $p\pm1$ de $\nu_{inc}$ aux bords, et le triplet d'ordre $p$ ($\nu_{+}$, $\nu_{inc}$, $\nu_{-}$) autour de $d_0$, sans oublier les pics de $\nu_{-}$ à l'ordre $p-1$ et de $\nu_{+}$ à l'ordre $p+1$. Indiquer sur chaque pic son ordre et sa fréquence ; les pics Brillouin sont légèrement plus hauts.

#### Solution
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

Sept pics : chaque composante donne un pic par ordre ; $\nu_{-}$ à l'ordre $p-1$ est en $(p-1)\lambda_{-}/2 \approx d_0-\delta+\varepsilon$, $\nu_{+}$ à l'ordre $p+1$ en $d_0+\delta-\varepsilon$. Pour $d_0 = 1{,}25$ cm : $\varepsilon \approx d_0 \times 9{,}6\times10^{-6} \approx 120$ nm, $\delta = 265$ nm.

### II.8.a
> [!INDICATION]
> Avec $Z = 15$ GHz, les composantes $\nu_{inc} \pm 5{,}4$ GHz se retrouvent à 5,4 GHz et à $15 - 5{,}4 = 9{,}6$ GHz dans l'intervalle spectral libre. Compléter le tableau en affectant à chaque pic un ordre (décroissant quand la fréquence affichée croît, car $\nu = pc/(2d)$) et une fréquence $\nu_{inc}$, $\nu_{+}$, $\nu_{-}$.

#### Solution
| Décalage (GHz) | 0,0 | 5,4 | 9,6 | 15,0 | 21,4 | 25,6 | 30,0 |
|---|---|---|---|---|---|---|---|
| Ordre | $p$ | $p$ | $p-1$ | $p-1$ | $p-1$ | $p-2$ | $p-2$ |
| Fréquence | $\nu_{inc}$ | $\nu_{+}$ | $\nu_{-}$ | $\nu_{inc}$ | $\nu_{+}$ | $\nu_{-}$ | $\nu_{inc}$ |

($\nu_{\pm} = \nu_{inc} \pm 5{,}4$ GHz ; les pics à 0,89 sont les pics centraux $\nu_{inc}$, ceux à 0,99 les pics Brillouin.) Un décalage en fréquence croissant correspond à $d$ décroissant, donc à des ordres décroissants ; dans le sens des $d$ croissants (tracé de II.7.d), les ordres croissent ($p$, $p$, $p+1$…) et $\nu_{+}$, $\nu_{-}$ s'échangent. Les valeurs 21,4 et 25,6 GHz sont vraisemblablement des coquilles de l'énoncé pour 20,4 et 24,6 GHz (périodicité $Z = 15$ GHz).

### II.8.b
> [!INDICATION]
> Repartir de la formule du décalage Brillouin à $\theta = 90°$ (I.10.a) et isoler la célérité $V$. Application numérique avec $\Delta\nu_{+} = 4{,}8$ GHz.

#### Solution
$$V = \frac{\lambda_{inc}\,\Delta\nu_{+}}{2n\sin45°}$$

$$\boxed{V = \frac{0{,}53\times10^{-6} \times 4{,}8\times10^{9}}{2 \times 1{,}33 \times \sin 45°} \approx 1{,}35\times10^{3}\ \text{m/s}}$$

### II.9.a
> [!INDICATION]
> En incidence oblique $\alpha$ (figure 3), le trajet dans la cavité entre deux réflexions est $d/\cos\alpha$ ; le trajet supplémentaire entre deux rayons transmis successifs vaut $2d\cos\alpha$ (géométrie : projeter sur la normale).

#### Solution
Aller-retour oblique $2d/\cos\alpha$, moins le trajet $2d\tan\alpha\sin\alpha$ du rayon précédent jusqu'au plan d'onde commun :

$$\boxed{\Delta L = \frac{2d}{\cos\alpha} - 2d\tan\alpha\sin\alpha = 2d\cos\alpha}$$

### II.9.b
> [!INDICATION]
> Le déphasage entre deux rayons transmis successifs est $\varphi = (2\pi/\lambda_0)\Delta L$. Chaque aller-retour ajoute deux réflexions d'amplitude $r$ : quel facteur d'amplitude $R$ et quel déphasage pour le $n$-ième rayon ?

#### Solution
Pour le $n$-ième rayon ($n \geq 1$, le premier ayant l'amplitude $a$) :

$$\boxed{a_n = a\,R^{\,n-1}\,e^{i(n-1)\varphi}, \qquad \varphi = \frac{4\pi d\cos\alpha}{\lambda_0}}$$

### II.9.c
> [!INDICATION]
> Sommer la progression géométrique de raison $R e^{i\varphi}$ (formule rappelée dans l'énoncé), puis passer au module au carré pour obtenir $G = |A/a|^2$. Faire apparaître $\sin^2(\varphi/2)$.

#### Solution
$$A = \sum_{n=0}^{\infty} a R^n e^{in\varphi} = \frac{a}{1 - R e^{i\varphi}}$$

$$|A|^2 = \frac{a^2}{(1-R)^2 + 4R\sin^2(\varphi/2)}$$

En divisant par le maximum $a^2/(1-R)^2$ (intensité de référence) :

$$\boxed{G(\alpha,d) = \frac{1}{1 + F\sin^2(\varphi/2)}, \qquad F = \frac{4R}{(1-R)^2}}$$

C'est la **fonction d'Airy** de l'interféromètre.

> [!METHODE]
> À retenir : $G = \dfrac{1}{1 + F\sin^2(\varphi/2)}$, $F = \dfrac{4R}{(1-R)^2}$ (coefficient de finesse). $G_{max} = 1$ en $\varphi = 2m\pi$ ; $G_{min} = 1/(1+F)$ en $\varphi = (2m+1)\pi$.

### II.9.d
> [!INDICATION]
> Dans le plan focal d'une lentille, à quelle grandeur géométrique correspond une direction $\alpha$ ? Les maxima forment quelle figure (cf. franges d'égale inclinaison) ?

#### Solution
Chaque direction $\alpha$ donne un point du plan focal à distance $f\tan\alpha$ de l'axe ; les maxima $2d\cos\alpha = m\lambda_0$ forment des **anneaux concentriques centrés sur l'axe optique** (franges d'égale inclinaison).

### II.9.e
> [!INDICATION]
> Les pics d'intensité correspondent au maximum de la fonction d'Airy : à quelles valeurs de $\varphi$ ?

#### Solution
$G = 1$ lorsque $\sin(\varphi/2) = 0$ :

$$\boxed{\varphi = 2m\pi \qquad (m \in \mathbb{Z})}$$

soit $2d\cos\alpha = m\lambda_0$.

### II.9.f
> [!INDICATION]
> Poser $R = 1-\rho$ avec $\rho \ll 1$ : que vaut $F = 4R/(1-R)^2$ à l'ordre dominant ? Au voisinage d'un pic $\varphi = 2m\pi + \varepsilon$, linéariser $\sin^2(\varphi/2)$.

#### Solution
$F \approx 4/\rho^2$, donc :

$$\boxed{G(0,d) \approx \left[1 + \frac{4}{\rho^2}\sin^2\left(\frac{2\pi d}{\lambda_0}\right)\right]^{-1}}$$

Près d'un pic, $\sin^2(\varphi/2) \approx \varepsilon^2/4$ et $G \approx 1/(1 + \varepsilon^2/\rho^2)$ : **profil lorentzien** en $\varphi$, de demi-largeur à mi-hauteur $\rho$.

> [!PIEGE]
> Ne pas confondre $\rho = 1 - R$ (petit) et $R$ (proche de 1) : c'est $\rho$ qui pilote la finesse des pics.

### II.10.a
> [!INDICATION]
> Où a-t-on déjà défini une « largeur à mi-hauteur » ? Penser courbe de résonance d'un oscillateur forcé (électrique ou mécanique).

#### Solution
Dans l'étude de la **résonance d'un oscillateur forcé** (circuit RLC série, pendule forcé) : la largeur à mi-hauteur de la courbe de puissance est la bande passante à $-3$ dB, liée au facteur de qualité $Q$. On la retrouve aussi pour la largeur des raies spectrales.

### II.10.b
> [!INDICATION]
> $d_0 = p\lambda_0/2$ avec $\lambda_0 = 0{,}53$ µm (laser) : calculer $p = 2d_0/\lambda_0$.

#### Solution
$$\boxed{p = \frac{2 \times 1{,}2615\times10^{-2}}{0{,}53\times10^{-6}} \approx 4{,}76\times10^{4} \quad (p = 47\,604)}$$

### II.10.c
> [!INDICATION]
> On veut $G > G_{max}/2 = 1/2$ autour de $d_0$. Avec le profil lorentzien de II.9.f, à quelle condition sur $|\varphi - 2p\pi|$, puis sur $|d - d_0|$ (avec $\varphi = 4\pi d/\lambda_0$), cela correspond-il ? En déduire $\Delta d = d^{+} - d^{-}$.

#### Solution
$G > 1/2 \iff |\varphi - 2p\pi| < \rho \iff |d - d_0| < \rho\lambda_0/(4\pi)$, donc $d^{\pm} = d_0 \pm \rho\lambda_0/(4\pi)$ et :

$$\boxed{\Delta d = d^{+} - d^{-} = \frac{\rho\lambda_0}{2\pi}}$$

### II.10.d
> [!INDICATION]
> À l'ordre $p$ fixé, deux longueurs d'onde $\lambda$ et $\lambda+\Delta\lambda$ donnent des pics séparés de $p\Delta\lambda/2$ en $d$. Le critère de séparation (le « $\Delta\lambda/2$ » de l'énoncé se lit $\Delta d/2$) : cette séparation dépasse la demi-largeur $\Delta d/2 = \rho\lambda_0/(4\pi)$. En déduire $\Delta\lambda_{min}$.

#### Solution
$$\frac{p\,\Delta\lambda}{2} > \frac{\Delta d}{2} = \frac{\rho\lambda_0}{4\pi} \quad\Rightarrow\quad \boxed{\frac{\Delta\lambda_{min}}{\lambda_0} = \frac{\rho}{2\pi p}}$$

(pouvoir de résolution $\mathcal{R} = \lambda_0/\Delta\lambda_{min} = 2\pi p/\rho$.)

> [!METHODE]
> Le pouvoir de résolution d'un Fabry-Pérot vaut $\mathcal{R} = 2\pi p/\rho = 2p\,\mathcal{F}$ avec $\mathcal{F} = \delta/\Delta d = \pi/\rho \approx \pi\sqrt{F}/2$ la finesse (le facteur 2 vient du critère $\Delta d/2$ de l'énoncé) : grand ordre $p$ et grande réflectivité $R$ donnent une excellente résolution.

### II.10.e
> [!INDICATION]
> Si $R \to 1$, que devient $F = 4R/(1-R)^2$ ? Que vaut alors $G$ hors des pics ($|\varphi - 2m\pi| \gg \rho$) ?

#### Solution
$F \to \infty$, donc $G \approx 0$ partout sauf dans les intervalles $|\varphi - 2m\pi| < \rho \to 0$ : **les pics deviennent infiniment fins et l'intensité est négligeable entre les pics**, ce qui justifie l'hypothèse de II.4.a.

### II.11
> [!INDICATION]
> Avec $R = 0{,}95$ ($\rho = 0{,}05$), $p = 47\,604$, $\lambda_0 = 0{,}53$ µm : calculer $\Delta d = \rho\lambda_0/(2\pi)$, $\Delta\lambda/\lambda_0 = \rho/(2\pi p)$ et $G_{min} = 1/(1+F)$.

> [!INDICATION]
> Comparer $\Delta\lambda_{min}$ au décalage Brillouin de l'eau saturante à 50 °C ($\Delta\lambda \approx 5{,}1$ pm, soit 5,4 GHz) : le doublet est-il résolu ?

#### Solution
$$\boxed{\Delta d = \frac{0{,}05 \times 0{,}53\times10^{-6}}{2\pi} \approx 4{,}2\ \text{nm}}$$

$$\boxed{\frac{\Delta\lambda_{min}}{\lambda_0} = \frac{0{,}05}{2\pi \times 47\,604} \approx 1{,}7\times10^{-7} \quad (\Delta\lambda_{min} \approx 0{,}09\ \text{pm})}$$

$$\boxed{G_{min} = \frac{(1-R)^2}{(1-R)^2+4R}}$$

$$G_{min} = \frac{0{,}0025}{3{,}8025} \approx 6{,}6\times10^{-4}$$

**Conclusion** : $\Delta\lambda_{min} \approx 0{,}09$ pm $\ll \Delta\lambda_{Brillouin} \approx 5{,}1$ pm (soit une largeur de pic $\approx 0{,}2$ GHz $\ll 5{,}4$ GHz) : **le décalage Brillouin est parfaitement résolu**, avec un excellent contraste ($G_{min} \approx 7\times10^{-4}$). Observation possible.

### II.12
> [!INDICATION]
> Ondes stationnaires entre deux murs parfaits en $x=0$ et $x=d$ : quelles valeurs de $k$ sont compatibles avec $\phi(0) = \phi(d) = 0$ ?

> [!INDICATION]
> Relier $k$ à $\lambda$ et comparer à la condition d'interférences constructives de II.2.

#### Solution
$\phi(x) = A\sin(kx)$ avec $\phi(d) = 0$ impose $kd = p\pi$, soit :

$$\boxed{2d = p\lambda, \qquad k = \frac{p\pi}{d}}$$

On retrouve la condition $2d = p\lambda$ des pics de transmission : **les pics du Fabry-Pérot sont les modes propres de la cavité** (résonance quand la phase sur un aller-retour vaut $2p\pi$).

#### Compléments de cours — Partie II (Fabry-Pérot et pouvoir de résolution)

**Interféromètre de Fabry-Pérot.** Deux miroirs parallèles, pouvoir de réflexion $R = r^2$ proche de 1, séparés par $d$ (air). Différence de marche : $\Delta L = 2d$ en incidence normale, $2d\cos\alpha$ en incidence $\alpha$. Ordre $p = \Delta L/\lambda$. Balayage de $d$ : pics en $d_p = p\lambda/2$, période $\lambda/2$.

**Fonction d'Airy.** $G = \dfrac{1}{1 + F\sin^2(\varphi/2)}$, $F = \dfrac{4R}{(1-R)^2}$, $\varphi = 4\pi d\cos\alpha/\lambda$. Pics en $\varphi = 2m\pi$ ; pour $R = 1-\rho$, profil lorentzien de demi-largeur $\rho$ en $\varphi$. Franges d'égale inclinaison : anneaux centrés sur l'axe dans le plan focal.

**Intervalle spectral libre (FSR).** $Z = c/(2d)$ ; condition de non-recouvrement : $Z > $ largeur du spectre analysé (ici $2\Delta\nu_{+} \approx 10{,}8$ GHz, donc $d_0 < 1{,}39$ cm ; 1,25 cm convient avec $Z = 12$ GHz).

**Largeur des pics et résolution.** Largeur à mi-hauteur : $\Delta d = \rho\lambda_0/(2\pi)$, $\Delta\lambda_{min}/\lambda_0 = \rho/(2\pi p)$, $\mathcal{R} = 2\pi p/\rho = 2p\mathcal{F}$. $G_{min} = 1/(1+F) = (1-R)^2/((1-R)^2+4R)$.

**Application Brillouin.** $\lambda_{inc} = 0{,}53$ µm ; à 90°, eau à 50 °C ($n = 1{,}33$, $V = 1\,525$ m/s) : $\Delta\nu_{+} \approx 5{,}4$ GHz. Avec $Z = 15$ GHz ($d = 1$ cm), le tableau 1 se lit : ordres $p$, $p-1$, $p-2$ (fréquence affichée croissante) avec $\nu_{inc}$, $\nu_{+} = \nu_{inc}+5{,}4$ GHz, $\nu_{-} = \nu_{inc}-5{,}4$ GHz (repliée à 9,6 GHz). Eau métastable ($\Delta\nu_{+} = 4{,}8$ GHz) : $V \approx 1\,350$ m/s. Pour $R = 0{,}95$ et $p = 47\,604$ : $\Delta\lambda_{min} \approx 0{,}09$ pm $\ll 5{,}1$ pm → doublet résolu.

## Partie III — Particule encagée dans un puits de potentiel infini

Cette partie applique la mécanique quantique à une particule de masse $m$ sur un axe, dans un puits $U(x) = 0$ pour $-a < x < a$ et $U \to +\infty$ ailleurs. **Rappels de cours** : équation de Schrödinger $i\hbar\partial_t\Psi = \hat{H}\Psi$ ; état stationnaire $\Psi = \phi(x)e^{-iEt/\hbar}$ avec $-\frac{\hbar^2}{2m}\phi'' + U\phi = E\phi$ ; continuité de $\phi$ ; inégalité de Heisenberg $\Delta x\,\Delta p \geq \hbar/2$.

### III.1
> [!INDICATION]
> Écrire l'équation de Schrödinger dépendant du temps avec l'hamiltonien $\hat{H} = -\frac{\hbar^2}{2m}\frac{\partial^2}{\partial x^2} + U(x)$.

#### Solution
$$\boxed{i\hbar\frac{\partial\Psi}{\partial t} = -\frac{\hbar^2}{2m}\frac{\partial^2\Psi}{\partial x^2} + U(x)\Psi}$$

Pour $\Psi(x,t) = \phi(x)e^{-iEt/\hbar}$ : $-\frac{\hbar^2}{2m}\phi'' + U\phi = E\phi$.

### III.2
> [!INDICATION]
> Hors du puits, $U \to +\infty$ : que vaut l'équation de Schrödinger stationnaire si $\phi \neq 0$ ? Quelle est la seule solution à énergie finie ?

> [!INDICATION]
> En déduire les conditions aux limites en $x = \pm a$ (continuité de $\phi$).

#### Solution
Si $\phi \neq 0$ là où $U \to +\infty$, l'équation donnerait $E = +\infty$, impossible : la seule solution à énergie finie est

$$\boxed{\phi(x) = 0 \quad (x \leq -a \ \text{ou} \ x \geq a)}$$

**Commentaire** : confinement strict ; par continuité, $\phi(-a) = \phi(a) = 0$.

### III.3
> [!INDICATION]
> Dans le puits, résoudre $\phi'' + k^2\phi = 0$ avec $k = \sqrt{2mE}/\hbar$. Quelles conditions en $\pm a$ pour les solutions paires et impaires ?

> [!INDICATION]
> Montrer que globalement $k_n a = n\pi/2$ et en déduire $E_n$. Commenter (spectre discret, $n^2$, fondamental non nul).

#### Solution
$\phi'' + k^2\phi = 0$, $k = \sqrt{2mE}/\hbar$. Conditions aux limites : paires $\cos kx$ avec $ka = (2q+1)\pi/2$ ; impaires $\sin kx$ avec $ka = q\pi$. Globalement :

$$k_n a = \frac{n\pi}{2}, \qquad n = 1, 2, 3, \dots$$

$$\boxed{E_n = \frac{\hbar^2 k_n^2}{2m} = \frac{n^2\pi^2\hbar^2}{8ma^2}}$$

**Commentaire** : spectre discret, $E_n \propto n^2$, $E_1 = \pi^2\hbar^2/(8ma^2) \neq 0$ (puits de largeur $2a$).

### III.4
> [!INDICATION]
> Écrire les fonctions d'onde paires/impaires et les normaliser sur $[-a,a]$ (l'amplitude vaut $1/\sqrt{a}$).

#### Solution
$$\boxed{\phi_n(x) = \frac{1}{\sqrt{a}}\cos\left(\frac{n\pi x}{2a}\right) \ (n \text{ impair}), \qquad \phi_n(x) = \frac{1}{\sqrt{a}}\sin\left(\frac{n\pi x}{2a}\right) \ (n \text{ pair})}$$

nulles hors du puits. **Commentaire** : parité alternée, $n-1$ nœuds.

### III.5
> [!INDICATION]
> Tracer $\phi_1$ (cosinus, max en 0, nul en $\pm a$) et $\phi_2$ (sinus, nœud en 0, nul en $\pm a$).

#### Solution
```text
φ1 (n = 1, paire)             φ2 (n = 2, impaire)

      ╭───╮                               ╭───╮
    ╱       ╲                            ╱     ╲
──┴─────┼─────┴── x           ──┬───────┼───────┴── x
 -a     0     +a                 ╲     ╱
                                  ╰───╯
                               -a       0       +a
```

### III.6
> [!INDICATION]
> La particule est confinée dans $[-a,a]$ : que vaut au plus $\Delta x$ ? Appliquer Heisenberg pour minorer $\Delta p$, puis $E = \langle p^2\rangle/(2m) \geq (\Delta p)^2/(2m)$.

#### Solution
$\Delta x \leq a$, donc $\Delta p \geq \hbar/(2\Delta x) \geq \hbar/(2a)$ :

$$\boxed{E \geq \frac{(\Delta p)^2}{2m} \geq \frac{\hbar^2}{8ma^2} > 0}$$

**L'énergie ne peut pas être nulle** (une particule au repos est exclue par le confinement).

> [!METHODE]
> Ordre de grandeur de l'énergie de confinement : $E_1 \sim \hbar^2/(ma^2)$, retrouvé rigoureusement par le calcul exact ($\pi^2/8$).

### III.7
> [!INDICATION]
> Comparer avec la cuvette de potentiel classique : énergie minimale, spectre continu ou discret ?

#### Solution
Classiquement : énergie **continue**, minimale nulle (particule au repos au fond). Quantique : spectre **discret** $E_n \propto n^2$, strictement positif dès $n = 1$ (énergie de confinement).

### III.8
> [!INDICATION]
> Dans l'état fondamental, $|\phi_1|^2$ est-elle paire ? Que vaut alors $\langle x \rangle$ ?

#### Solution
$|\phi_1(x)|^2$ est paire :

$$\boxed{\langle x \rangle = 0}$$

### III.9
> [!INDICATION]
> L'énoncé donne $\sqrt{\langle x^2 \rangle} = a/\sqrt{3}$ ; utiliser $\langle x \rangle = 0$ (III.8). En déduire $\Delta x = \sqrt{\langle x^2\rangle - \langle x\rangle^2}$.

#### Solution
$$\boxed{\Delta x = \sqrt{\langle x^2\rangle - \langle x\rangle^2} = \frac{a}{\sqrt{3}} \approx 0{,}58\,a}$$

Remarque : $a/\sqrt{3}$ est la valeur d'une densité uniforme sur $[-a, a]$ ; le calcul exact dans le fondamental donne $\langle x^2 \rangle = a^2(1/3 - 2/\pi^2)$, soit $\Delta x \approx 0{,}36\,a$, du même ordre de grandeur.

### III.10
> [!INDICATION]
> Par Heisenberg, $\Delta p \sim \hbar/(2\Delta x)$ : quel ordre de grandeur en fonction de $a$ ?

> [!INDICATION]
> Comparer $(\Delta p)^2/(2m)$ à $E_1 = \pi^2\hbar^2/(8ma^2)$ : cohérence ?

#### Solution
$\Delta p \sim \hbar/(2\Delta x) = \sqrt{3}\,\hbar/(2a) \sim \hbar/a$ (ordre de grandeur). Alors $(\Delta p)^2/(2m) \sim \hbar^2/(2ma^2)$, du même ordre que $E_1 \approx 1{,}2\,\hbar^2/(ma^2)$ : **oui, cohérent** — l'énergie du fondamental est bien l'énergie cinétique minimale imposée par l'incertitude.

#### Compléments de cours — Partie III (puits infini et incertitude)

**Équation de Schrödinger stationnaire.** $-\frac{\hbar^2}{2m}\phi'' + U\phi = E\phi$. Puits infini ($U = 0$ sur $]-a,a[$, $+\infty$ ailleurs) : $\phi = 0$ dehors et $\phi(\pm a) = 0$.

**Niveaux et fonctions d'onde.** $k_n = n\pi/(2a)$, $E_n = n^2\pi^2\hbar^2/(8ma^2)$ ; $\phi_n = a^{-1/2}\cos(n\pi x/2a)$ ($n$ impair) ou $a^{-1/2}\sin(n\pi x/2a)$ ($n$ pair). Parité alternée, $n-1$ nœuds. (Pour un puits de largeur $L = 2a$ : $E_n = n^2\pi^2\hbar^2/(2mL^2)$, formule à connaître.)

**Inégalité de Heisenberg et énergie de confinement.** $\Delta x \leq a$ → $\Delta p \geq \hbar/(2a)$ → $E \geq \hbar^2/(8ma^2) > 0$. L'état fondamental n'est pas « au repos ».

**État fondamental.** $\langle x \rangle = 0$ (parité), $\Delta x = a/\sqrt{3}$ (énoncé ; valeur exacte $\approx 0{,}36a$), $\Delta p \sim \hbar/a$ cohérent avec $E_1$.

## Bilan

**Méthodes à retenir** :

- **Dualité onde-corpuscule** : $E = h\nu$, $\vec{p} = \hbar\vec{k}$ ; photon dans un milieu d'indice $n$ : $p = h/\lambda = nh/\lambda_0$ ; onde de matière $\lambda = h/p$ (électron accéléré : $\lambda = h/\sqrt{2m_e eU}$, $U \approx 150$ V pour 0,1 nm) ; critère de quanticité $\lambda$ vs $a$ (électron thermique : 6 nm $\gg$ 0,1 nm → quantique) ; phonon ($e_p = h\nu$, $p = h\nu/V$) ; choc photon-phonon : deux conservations, $\Delta\nu = (2nV/\lambda_{inc})\sin(\theta/2)$ (5,4 GHz à 90° dans l'eau).
- **Fabry-Pérot** : $\Delta L = 2d$ (ou $2d\cos\alpha$), $p = 2d/\lambda$, balayage de $d$ (période $\lambda/2$), FSR $Z = c/(2d)$ avec condition de non-recouvrement $Z > 2\Delta\nu_{+}$ ; fonction d'Airy $G = 1/(1+F\sin^2(\varphi/2))$, $F = 4R/(1-R)^2$ ; pour $R = 1-\rho$ : profil lorentzien de demi-largeur $\rho$ ; $\Delta d = \rho\lambda_0/(2\pi)$, $\Delta\lambda_{min}/\lambda_0 = \rho/(2\pi p)$, $\mathcal{R} = 2\pi p/\rho$ ; $G_{min} = (1-R)^2/((1-R)^2+4R)$ ; pics = modes de la cavité ($2d = p\lambda$).
- **Puits infini** : $E_n = n^2\pi^2\hbar^2/(8ma^2)$, $\phi_n$ alternativement paire/impaire, $\phi(\pm a) = 0$ ; $E \geq \hbar^2/(8ma^2) > 0$ par Heisenberg ; $\langle x\rangle = 0$, $\Delta x = a/\sqrt{3}$, $\Delta p \sim \hbar/a$ cohérent avec $E_1$.

**Pré-requis à revoir** : relations de de Broglie–Einstein et loi de Bragg ; interférences à $N$ ondes et différence de marche ; somme géométrique et fonction d'Airy ; oscillateur forcé et largeur à mi-hauteur ; équation de Schrödinger, puits infini, inégalité de Heisenberg ; théorèmes de conservation (quantité de mouvement, énergie).

**Questions classiques transposables à d'autres sujets** : I.5 (onde de matière d'une particule accélérée), I.6 (critère $\lambda$ vs $a$), I.10 (choc de deux particules, décalage Brillouin), II.9 (fonction d'Airy, finesse), II.10 (largeur à mi-hauteur, pouvoir de résolution $\mathcal{R} = 2p\mathcal{F}$), II.12 (modes d'une cavité = pics de transmission), III.3–III.6 (puits infini et énergie de confinement).

**Points d'énoncé à signaler** : valeurs 21,4 et 25,6 GHz du tableau 1 (20,4 et 24,6 attendus), « $\Delta\lambda/2$ » lu $\Delta d/2$ en II.10.d, valeur $a/\sqrt{3}$ approchée en III.9.
