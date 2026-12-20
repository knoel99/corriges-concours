# X-ENS PSI — Physique PSI 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/850758e2d20c4b8571a7cbf876ac43efc77a38f7#diff-f185d1f7d777883860befff28717a24fecada238dd3405465e064c7b4b0c6261) |

## Présentation du sujet

Épreuve de physique de la filière PSI du concours X-ENS, session 2021 (composition XCR du mercredi 14 avril 2021, 4 h, calculatrice interdite). Le sujet, « Autour de la modulation acousto-optique », comporte 47 questions numérotées, la question 16 étant divisée en quatre items (16.a à 16.d). Ses trois parties sont largement indépendantes :

- **I — Génération d'ondes acoustiques** (Q1 à Q13) : réponse en fréquence d'un émetteur ultrasonore, équation de d'Alembert pour la surpression et mesure de la célérité du son, chaîne d'atomes (relation de dispersion, conditions aux limites périodiques, première zone de Brillouin, limite des milieux continus, phonon).
- **II — Fonctionnement d'un transducteur piézoélectrique** (Q14 à Q29) : théorème de Gauss pour le déplacement électrique, condensateur plan à diélectrique, modèle électromécanique (oscillateur forcé, résonance), circuit équivalent (résonance et antirésonance d'impédance), identification des deux modèles.
- **III — Analyseur spectral** (Q30 à Q47) : interaction photon–phonon (conservation de l'énergie et de la quantité de mouvement), montage de conjugaison des angles et sa résolution, détection hétérodyne par une photodiode, changement de fréquence par multiplieur, filtrage passe-bas et analyse spectrale.

Les valeurs tirées des figures 2, 3 et 15 ont été lues sur le PDF du sujet ; leur précision est indiquée. Données : $c = 3{,}00\times10^{8}\ \mathrm{m\cdot s^{-1}}$ ; pour l'air à 20 °C, $\chi_S = 7{,}00\times10^{-6}\ \mathrm{Pa^{-1}}$ et $\rho_0 = 1{,}20\ \mathrm{kg\cdot m^{-3}}$.

## I — Génération d'ondes acoustiques

## I.A — Étude fréquentielle de l'émetteur ultrasonore

### Q1

#### Solution

Le rapport $U_{s,m}/U_0$ est presque nul aux deux bords de la plage étudiée et passe entre les deux par un maximum marqué : la courbe est celle d'un **filtre passe-bande très sélectif**, de type résonant (passe-bande du deuxième ordre de facteur de qualité élevé).

Lecture de la figure 2 :

- le maximum vaut environ 0,35 ; il est atteint à la fréquence propre $f_p \approx 39{,}8\ \mathrm{kHz}$ ;
- le niveau à $-3$ dB est $0{,}35/\sqrt2$, soit environ 0,25 ;
- la courbe coupe ce niveau en $f_1 \approx 39{,}05\ \mathrm{kHz}$ (flanc montant) et en $f_2 \approx 40{,}6\ \mathrm{kHz}$ (flanc descendant).

$$\boxed{f_p \approx 39{,}8\ \mathrm{kHz}}$$

$$\Delta f = f_2 - f_1$$

$$\boxed{\Delta f \approx 1{,}5\ \mathrm{kHz}}$$

$$Q = \frac{f_p}{\Delta f}$$

$$\boxed{Q \approx 26}$$

Chaque fréquence de coupure étant lue à $\pm 0{,}1$ kHz près, $\Delta f$ est connue à environ $\pm 0{,}2$ kHz : $Q$ est compris entre 23 et 30, de l'ordre de 25. La résonance est aiguë.

### Q2

#### Solution

L'oreille humaine perçoit les sons de fréquence comprise entre **20 Hz et 20 kHz** environ. La bande passante de l'émetteur, centrée sur $f_p \approx 40$ kHz, est tout entière au-dessus de 20 kHz : l'onde émise est inaudible, c'est un **ultrason**. L'appellation d'émetteur ultrasonore est justifiée.

## I.B — Étude de la propagation des ondes acoustiques

### Q3

#### Solution

Les perturbations $p$, $\mu$ et $\vec v$ sont des infiniment petits d'ordre 1 ; on ne garde que les termes d'ordre 1. Les grandeurs d'équilibre $P_0$ et $\rho_0$ sont uniformes et stationnaires.

**Équation d'Euler (4).** Comme $\overrightarrow{\mathrm{grad}}\,P_0 = \vec 0$, elle s'écrit :

$$(\rho_0+\mu)\left[\frac{\partial \vec v}{\partial t} + (\vec v\cdot\overrightarrow{\mathrm{grad}})\vec v\right] = -\overrightarrow{\mathrm{grad}}\,p$$

Les termes $\mu\,\partial\vec v/\partial t$ et $(\rho_0+\mu)(\vec v\cdot\overrightarrow{\mathrm{grad}})\vec v$ sont d'ordre 2. Il reste :

$$\boxed{\rho_0\,\frac{\partial \vec v}{\partial t} = -\overrightarrow{\mathrm{grad}}\,p}$$

**Conservation de la masse (5).** Elle s'écrit $\mathrm{div}\big((\rho_0+\mu)\vec v\big) + \partial\mu/\partial t = 0$. Le terme $\mathrm{div}(\mu\vec v)$ est d'ordre 2 et $\rho_0$ est uniforme :

$$\boxed{\rho_0\,\mathrm{div}\,\vec v + \frac{\partial \mu}{\partial t} = 0}$$

**Compressibilité (6).** L'évolution de chaque particule de fluide est isentropique (fluide sans viscosité, échanges thermiques négligeables à l'échelle de l'onde). Au premier ordre, la variation de masse volumique vaut $\mu = (\partial\rho/\partial P)_S\,p$, et (6) donne $(\partial\rho/\partial P)_S = \rho\chi_S$, avec $\rho \approx \rho_0$ :

$$\boxed{\mu = \rho_0\,\chi_S\,p}$$

### Q4

#### Solution

On prend la divergence de l'équation d'Euler linéarisée. Les dérivations par rapport au temps et à l'espace commutent, et $\mathrm{div}(\overrightarrow{\mathrm{grad}}\,p) = \Delta p$ :

$$\rho_0\,\frac{\partial}{\partial t}\left(\mathrm{div}\,\vec v\right) = -\Delta p$$

Les deux autres relations linéarisées donnent $\mathrm{div}\,\vec v$ :

$$\begin{aligned}
\mathrm{div}\,\vec v &= -\frac{1}{\rho_0}\,\frac{\partial \mu}{\partial t}\\
&= -\chi_S\,\frac{\partial p}{\partial t}
\end{aligned}$$

En reportant :

$$-\rho_0\chi_S\,\frac{\partial^2 p}{\partial t^2} = -\Delta p$$

$$\boxed{\Delta p - \frac{1}{c_a^2}\,\frac{\partial^2 p}{\partial t^2} = 0}$$

$$\boxed{c_a = \frac{1}{\sqrt{\rho_0\,\chi_S}}}$$

Application numérique : $\rho_0\chi_S = 8{,}4\times10^{-6}$ en unités SI et $8{,}4^{-0{,}5} \approx 0{,}345$, donc $c_a \approx 345\ \mathrm{m\cdot s^{-1}}$.

### Q5

#### Solution

Les deux récepteurs reçoivent le même train d'onde ; le plus éloigné le reçoit avec un retard $\Delta t$, durée de propagation sur la distance supplémentaire $d_{\mathrm{rec}}$. Le train de la trace jaune (inférieure) commence le premier : c'est le récepteur le plus proche. Le train de la trace verte (supérieure) commence environ 2,5 grandes divisions plus tard :

$$\begin{aligned}
\Delta t &\approx 2{,}5\times 200\ \mu\mathrm s\\
&\approx 0{,}50\ \mathrm{ms}
\end{aligned}$$

$$\begin{aligned}
c_{\mathrm{mes}} &= \frac{d_{\mathrm{rec}}}{\Delta t}\\
&\approx \frac{0{,}17}{5{,}0\times10^{-4}}\\
&\approx 3{,}4\times10^{2}\ \mathrm{m\cdot s^{-1}}
\end{aligned}$$

**Comparaison.** La valeur théorique de Q4 est $c_a \approx 345\ \mathrm{m\cdot s^{-1}}$. L'écart relatif, de l'ordre de 1,5 %, est inférieur à l'incertitude de lecture : le début de chaque train est repéré à $\pm 0{,}1$ division près, soit environ $\pm 0{,}03$ ms sur $\Delta t$ et $\pm 6$ % sur $c_{\mathrm{mes}}$. Mesure et modèle sont en accord.

**Commentaires.**

- La mesure confirme le caractère isentropique de la propagation. Un modèle isotherme donnerait, pour un gaz parfait où $\chi_T = \gamma\chi_S$ avec $\gamma = 1{,}4$, la célérité $c_a/\sqrt{\gamma}$, soit environ 290 m/s, incompatible avec la mesure.
- Le retard vaut une vingtaine de périodes acoustiques ($1/f_p \approx 25\ \mu$s) : une comparaison de phases serait ambiguë, d'où l'emploi de trains d'onde.
- Le début de chaque train est progressif : émetteur et récepteurs, très sélectifs, ont un temps de réponse de l'ordre de $Q/(\pi f_p)$, soit 0,2 ms. Il faut comparer des points homologues des deux enveloppes.

## I.C — Propagation d'ondes acoustiques dans un cristal

### Q6

#### Solution

Système : l'atome $n$, de masse $m$, dans le référentiel galiléen du laboratoire. Le poids est négligé et le mouvement a lieu selon $(Ox)$, avec $\ddot x_n = \ddot u_n$.

- Ressort de droite : sa longueur vaut $a + u_{n+1} - u_n$ pour une longueur à vide $a$ ; son allongement $u_{n+1} - u_n$ donne sur l'atome la force $K(u_{n+1}-u_n)\,\vec e_x$.
- Ressort de gauche : son allongement est $u_n - u_{n-1}$ ; il exerce sur l'atome la force $-K(u_n-u_{n-1})\,\vec e_x$.

Le principe fondamental de la dynamique, projeté sur $\vec e_x$, donne :

$$\boxed{m\,\frac{\mathrm d^2 u_n}{\mathrm dt^2} = K\left(u_{n+1} + u_{n-1} - 2u_n\right)}$$

### Q7

#### Solution

Dans l'approximation des milieux continus, $u_{n\pm1}(t) = u(na \pm a, t)$. Comme $a \ll \lambda_c$, on développe à l'ordre 2 en $a$ :

$$u(x\pm a,t) = u(x,t) \pm a\,\frac{\partial u}{\partial x}(x,t) + \frac{a^2}{2}\,\frac{\partial^2 u}{\partial x^2}(x,t) + o(a^2)$$

Les termes d'ordre 1 se compensent dans la somme. Le terme suivant non nul, d'ordre $a^4$, est plus petit d'un facteur de l'ordre de $(a/\lambda_c)^2$ :

$$u_{n+1} + u_{n-1} - 2u_n \approx a^2\,\frac{\partial^2 u}{\partial x^2}$$

L'équation de Q6 devient :

$$m\,\frac{\partial^2 u}{\partial t^2} = K a^2\,\frac{\partial^2 u}{\partial x^2}$$

C'est une équation de d'Alembert :

$$\boxed{\frac{\partial^2 u}{\partial x^2} - \frac{1}{c_s^2}\,\frac{\partial^2 u}{\partial t^2} = 0}$$

$$\boxed{c_s = a\sqrt{\frac{K}{m}}}$$

### Q8

#### Solution

On reporte la forme (8) dans l'équation de Q6. On a $\ddot u_n = -\omega^2 u_n$ et $u_{n\pm1} = u_n\,e^{\pm\mathrm iqa}$ ; on simplifie par $u_n \neq 0$ :

$$\begin{aligned}
-m\omega^2 &= K\left(e^{\mathrm iqa} + e^{-\mathrm iqa} - 2\right)\\
&= -2K\left(1 - \cos(qa)\right)\\
&= -4K\sin^2\left(\frac{qa}{2}\right)
\end{aligned}$$

Comme $\omega \geq 0$ :

$$\boxed{\omega(q) = 2\sqrt{\frac{K}{m}}\,\left|\sin\left(\frac{qa}{2}\right)\right|}$$

$$\boxed{A = 2\sqrt{\frac{K}{m}}}$$

### Q9

#### Solution

La condition $u_{N+1}(t) = u_1(t)$, valable à chaque instant, s'écrit avec la forme (8) :

$$u_0\,e^{\mathrm i(q(N+1)a - \omega t)} = u_0\,e^{\mathrm i(qa - \omega t)}$$

$$e^{\mathrm iqNa} = 1$$

Il existe donc un entier relatif $p$ tel que $qNa = 2\pi p$ :

$$q = p\,q_0$$

$$\boxed{q_0 = \frac{2\pi}{Na}}$$

La chaîne refermée sur elle-même compte $N$ ressorts de longueur à vide $a$ : sa longueur est $L = Na$, et $q_0 = 2\pi/L$.

### Q10

#### Solution

Soit $q' = q + 2\pi h/a$ avec $h \in \mathbb Z$. Pour tout atome $n$ :

$$\begin{aligned}
u'_n(t) &= u_0\,e^{\mathrm i(qna - \omega t)}\,e^{2\mathrm i\pi hn}\\
&= u_n(t)
\end{aligned}$$

car $hn$ est entier. Les deux ondes imposent exactement le même déplacement à chaque atome ; or le déplacement n'a de sens physique qu'aux nœuds du réseau, puisqu'il n'y a pas de matière entre les atomes. Elles décrivent donc le même mode, avec la même pulsation :

$$\left|\sin\left(\frac{q'a}{2}\right)\right| = \left|\sin\left(\frac{qa}{2} + h\pi\right)\right|$$

$$\left|\sin\left(\frac{qa}{2} + h\pi\right)\right| = \left|\sin\left(\frac{qa}{2}\right)\right|$$

Le nombre d'onde n'est défini qu'à un multiple de $2\pi/a$ près : il suffit d'en garder un représentant par classe, donc de se restreindre à un intervalle de longueur $2\pi/a$. On prend l'intervalle centré $[-\pi/a\,;\,\pi/a[$, semi-ouvert car $-\pi/a$ et $\pi/a$, qui diffèrent de $2\pi/a$, décrivent le même mode.

Cet intervalle contient $N$ valeurs de $q = pq_0$, puisque $(2\pi/a)/q_0 = N$ : la chaîne possède $N$ modes distincts, autant que de degrés de liberté.

### Q11

#### Solution

Sur $[-\pi/a\,;\,\pi/a[$, la fonction $\omega(q) = A\,|\sin(qa/2)|$ est paire, nulle en $q = 0$ et croissante avec $|q|$.

Elle atteint $A$ au bord de la zone avec une tangente horizontale, car $\mathrm d\omega/\mathrm dq = (Aa/2)\cos(qa/2)$ s'annule en $qa = \pi$.

Près de l'origine, $\omega \approx (Aa/2)\,|q|$ : la courbe présente un point anguleux en V, de pentes $\pm Aa/2$, puis s'infléchit (concavité tournée vers le bas).

| $q$ | $-\pi/a$ | $-\pi/(2a)$ | $0$ | $\pi/(2a)$ | $\to \pi/a$ |
|---|---|---|---|---|---|
| $\omega$ | $A$ | $A/\sqrt2 \approx 0{,}71\,A$ | $0$ | $A/\sqrt2$ | $\to A$ |

Allure (étoiles : $\omega(q)$ ; points : droites $\omega = c_s|q|$ de la question 12) :

```text
  ω
  A │* * * *     ·                                       ·     * * * *
    │        * *   ·                                   ·   * *
    │            * * ·                               · * *
    │                * ·                           · *
    │                  * *                       * *
    │                      *                   *
    │                        *               *
    │                          *           *
    │                            *       *
    │                              *   *
  0 └────────────────────────────────*────────────────────────────────→ q
   -π/a                              0                              π/a
```

### Q12

#### Solution

**Critère.** On peut remplacer $\sin(qa/2)$ par $qa/2$ tant que l'erreur relative commise, voisine de $(qa/2)^2/6$, reste petite. Pour une erreur inférieure à 1 % :

$$\frac{1}{6}\left(\frac{qa}{2}\right)^2 \leq 10^{-2}$$

$$|q|\,a \lesssim 0{,}5$$

soit, en termes de longueur d'onde $\lambda = 2\pi/|q|$ :

$$\lambda \gtrsim 4\pi a$$

c'est-à-dire une longueur d'onde supérieure à environ 13 pas du réseau.

**Comparaison.** L'approximation des milieux continus de Q7 suppose $a \ll \lambda_c$, où $\lambda_c$ est l'échelle de variation de $u_n$ avec $n$, c'est-à-dire la longueur d'onde $2\pi/|q|$ pour une onde plane. C'est le même critère, $|q|a \ll 2\pi$, ici chiffré : le domaine où la relation de dispersion est linéaire est celui où la chaîne se comporte comme un milieu continu.

**Relation linéaire.** Dans ce domaine :

$$\begin{aligned}
\omega &\approx \frac{Aa}{2}\,|q|\\
&= a\sqrt{\frac{K}{m}}\,|q|
\end{aligned}$$

$$\boxed{\omega = c_s\,|q|}$$

Le facteur de proportionnalité est la **célérité $c_s$ des ondes de compression** obtenue à Q7. Vitesse de phase et vitesse de groupe valent toutes deux $c_s$ : la propagation n'est pas dispersive. Sur le graphique de Q11, ce sont les deux demi-droites tangentes à la courbe à l'origine (points « · »), dont la courbe s'écarte quand $|q|$ approche $\pi/a$.

### Q13

#### Solution

Les ondes électromagnétiques dans le vide ont la relation de dispersion linéaire $\omega = ck$. La particule associée est le **photon**. Le phonon est le quantum de vibration du réseau, comme le photon est le quantum du champ électromagnétique.

## II — Fonctionnement d'un transducteur piézoélectrique

## II.A — Modèle électromécanique de la piézoélectricité

### Q14

#### Solution

Équation de Maxwell-Gauss :

$$\boxed{\mathrm{div}\,\vec E = \frac{\rho}{\varepsilon_0}}$$

On l'intègre sur un volume $V$ limité par une surface fermée $\Sigma$ orientée vers l'extérieur, et l'on applique le théorème de Green-Ostrogradski :

$$\oint_{\Sigma}\vec E\cdot\mathrm d\vec S = \iiint_V \mathrm{div}\,\vec E\;\mathrm d\tau$$

$$\boxed{\oint_{\Sigma}\vec E\cdot\mathrm d\vec S = \frac{Q_{\mathrm{int}}}{\varepsilon_0}}$$

où $Q_{\mathrm{int}}$, intégrale de $\rho$ sur $V$, est la charge intérieure à $\Sigma$ : c'est le théorème de Gauss.

### Q15

#### Solution

Avec $\rho = \rho_{\text{liée}} + \rho_{\text{libre}}$ et $\rho_{\text{liée}} = -\mathrm{div}\,\vec P$, l'équation de Maxwell-Gauss devient :

$$\varepsilon_0\,\mathrm{div}\,\vec E = -\mathrm{div}\,\vec P + \rho_{\text{libre}}$$

$$\mathrm{div}\,\vec D = \rho_{\text{libre}}$$

Le même passage à la forme intégrale qu'en Q14 donne :

$$\boxed{\oint_{\Sigma}\vec D\cdot\mathrm d\vec S = Q_{\text{libre,int}}}$$

Le flux de $\vec D$ sortant d'une surface fermée ne dépend que des charges libres qu'elle contient.

### Q16.a

#### Solution

On néglige les effets de bord, car $\ell_y$ et $\ell_z$ sont grands devant $L$ : les armatures sont assimilées à des plans infinis et le diélectrique à une couche infinie d'épaisseur $L$.

- **Invariances** : la distribution des charges, libres et liées, est invariante par toute translation selon $\vec e_y$ et selon $\vec e_z$ ; les champs ne dépendent que de $x$.
- **Symétries** : tout plan parallèle à $(Ox)$ est un plan de symétrie de la distribution ; $\vec E$, puis $\vec P$ et $\vec D$, sont donc portés par $\vec e_x$.

Ainsi $\vec D = D(x)\,\vec e_x$ et $\mathrm{div}\,\vec D = \mathrm dD/\mathrm dx$. Les charges libres ne se trouvent que sur les armatures, en $x = 0$ et $x = L$ : dans chaque zone, $\rho_{\text{libre}} = 0$ et

$$\frac{\mathrm dD}{\mathrm dx} = 0$$

$D$ est donc uniforme dans chacune des zones I ($x < 0$), II ($0 < x < L$) et III ($x > L$), et ne peut varier qu'à la traversée d'une armature chargée.

L'énoncé écrit « $x > 0$ » pour la zone III : il s'agit évidemment de $x > L$.

On note $D_{\mathrm I}$, $D_{\mathrm{II}}$ et $D_{\mathrm{III}}$ ses valeurs dans les trois zones.

### Q16.b

#### Solution

**Égalité des champs extérieurs.** On applique le théorème de Gauss pour $\vec D$ à un cylindre d'axe parallèle à $(Ox)$ et de section $S_b$, dont une base est dans la zone I et l'autre dans la zone III.

Le flux latéral est nul, car $\vec D$ est parallèle à $\vec e_x$. Le cylindre contient les portions $-QS_b/S$ et $+QS_b/S$ des charges des deux armatures, de somme nulle :

$$\left(D_{\mathrm{III}} - D_{\mathrm I}\right)S_b = 0$$

donc $D_{\mathrm I}$ et $D_{\mathrm{III}}$ sont égaux.

**Valeur nulle.** Le champ étant uniforme dans la zone II, la polarisation $\vec P$ l'est aussi : les charges liées se réduisent à deux densités surfaciques opposées, sur les faces $x = 0$ et $x = L$. Toutes les charges, libres et liées, sont donc portées par ces deux plans, avec des densités totales opposées.

Un plan infini de densité $\sigma$ crée de part et d'autre un champ de norme $\sigma/(2\varepsilon_0)$ ; à l'extérieur de la couche, les contributions des deux plans se compensent. Donc $\vec E$ est nul hors de $\mathcal S$, et $\vec D = \varepsilon_0\vec E$ aussi, puisque l'extérieur est vide. C'est aussi ce qu'impose un système réel, d'extension finie et globalement neutre, qui ne crée aucun champ uniforme s'étendant à l'infini.

$$\boxed{\vec D = \vec 0 \ \text{hors de } \mathcal S}$$

### Q16.c

#### Solution

On applique le théorème de Gauss à un cylindre de section $S_b$ dont une base est dans la zone I et l'autre dans la zone II. Il contient la seule charge libre $-QS_b/S$ de l'armature $x = 0$, chargée uniformément. Le flux sortant vaut $(D_{\mathrm{II}} - D_{\mathrm I})S_b$, avec $D_{\mathrm I} = 0$ :

$$D_{\mathrm{II}}\,S_b = -\frac{Q}{S}\,S_b$$

Pour $0 < x < L$ :

$$\boxed{\vec D = -\frac{Q}{S}\,\vec e_x}$$

$\vec D$ est dirigé de l'armature positive vers l'armature négative.

### Q16.d

#### Solution

Dans le diélectrique linéaire, homogène et isotrope, $\vec P = \varepsilon_0(\varepsilon_r - 1)\vec E$, donc $\vec D = \varepsilon_0\varepsilon_r\vec E$ :

$$\vec E = -\frac{Q}{\varepsilon_0\varepsilon_r S}\,\vec e_x$$

$$\begin{aligned}
U &= V(L) - V(0)\\
&= -\int_0^L E_x\,\mathrm dx\\
&= \frac{QL}{\varepsilon_0\varepsilon_r S}
\end{aligned}$$

$$C = \frac{Q}{U}$$

$$\boxed{C = \frac{\varepsilon_0\varepsilon_r S}{L}}$$

### Q17

#### Solution

Les ions positifs occupent trois sommets non consécutifs de l'hexagone (en haut à gauche, à droite, en bas à gauche), les ions négatifs les trois autres (en haut à droite, en bas à droite, à gauche). Au repos, chaque famille forme un triangle équilatéral centré sur le centre de l'hexagone : les barycentres $G_+$ et $G_-$ sont confondus.

La maille étirée reste symétrique par rapport à son axe horizontal, parallèle à $\vec F$, qui passe par le sommet négatif de gauche et le sommet positif de droite : $G_+$ et $G_-$ sont sur cet axe. L'étirement écarte surtout ces deux sommets extrêmes : $G_+$ se décale vers le sommet positif de droite, $G_-$ vers le sommet négatif de gauche, et $d_\pm = G_-G_+$.

```text
              (+)---------------(-)
             /                     \
          (-)        G- x   x G+     (+)          F --->
             \                     /
              (+)---------------(-)
```

Pour le chiffrer, on modélise l'étirement par l'ouverture des angles à longueur de liaison $s$ constante. Soit $\beta$ l'angle des côtés obliques avec l'axe, égal à 60° au repos et inférieur à 60° après étirement. Les sommets extrêmes sont aux abscisses $\pm s(1/2 + \cos\beta)$, les quatre autres en $\pm s/2$. D'où :

$$x_{G_+} = \frac{s}{3}\left(\cos\beta - \frac12\right)$$

$$x_{G_-} = -x_{G_+}$$

$$d_\pm = \frac{2s}{3}\left(\cos\beta - \frac12\right)$$

qui est nul au repos et positif après étirement.

Chaque barycentre porte la charge totale de sa famille, pour des ions de charge $\pm e$ : $+3e$ en $G_+$ et $-3e$ en $G_-$.

Le moment dipolaire de la maille est dirigé de $G_-$ vers $G_+$, selon $+\vec e_x$ pour un étirement ; sa norme vaut :

$$\boxed{p_{\mathrm{hex}} = 3e\,d_\pm}$$

Remarque : une dilatation homogène de la maille (affinité de direction $\vec e_x$) conserve les barycentres et laisserait $G_+$ et $G_-$ confondus. Le moment dipolaire vient de ce que la déformation n'est pas homogène à l'échelle de la maille.

### Q18

#### Solution

Avec l'expression (10), le déplacement électrique devient :

$$\vec D = \varepsilon_0\varepsilon_r\vec E + \varepsilon_0\varepsilon_r\,\frac{\gamma\xi}{L}\,\vec e_x$$

Le raisonnement de Q16 s'applique sans changement. Le théorème de Gauss pour $\vec D$ ne fait intervenir que les charges libres, et le terme piézoélectrique, uniforme dans la couche, n'ajoute que deux charges liées surfaciques opposées. Ainsi, $\vec D$ est nul hors de $\mathcal S$ et vaut $-(Q/S)\,\vec e_x$ dans le matériau, d'où le champ :

$$E_x = -\frac{Q}{\varepsilon_0\varepsilon_r S} - \frac{\gamma\xi}{L}$$

La tension est la circulation de $-\vec E$ de $x = 0$ jusqu'à l'armature mobile, située en $L + \xi$.

On linéarise en $Q$ et en $\xi$ : les produits de ces petites grandeurs sont négligés, et $|\xi| \ll L$. On intègre donc sur $[0, L]$ :

$$\begin{aligned}
U &= -\int_0^{L} E_x\,\mathrm dx\\
&= \frac{QL}{\varepsilon_0\varepsilon_r S} + \gamma\xi
\end{aligned}$$

Avec $C = \varepsilon_0\varepsilon_r S/L$ (Q16.d) :

$$\boxed{U = \frac{Q}{C} + \gamma\xi}$$

### Q19

#### Solution

L'équation (12) donne la force $F\,\vec e_x$ qu'un opérateur doit exercer sur l'armature mobile pour la maintenir en équilibre avec l'allongement $\xi$ et la charge $Q$. Cette force compense celle qu'exerce le matériau (élasticité et couplage piézoélectrique) sur l'armature. La force de rappel exercée sur l'armature de charge $+Q$ est donc :

$$\boxed{\vec f_r = -\left(k\xi + \gamma Q\right)\vec e_x}$$

L'attraction électrostatique directe entre les armatures, d'ordre 2 en $Q$, est négligée dans ce modèle linéaire.

En l'absence d'opérateur, l'armature de masse effective $m$ n'est soumise qu'à $\vec f_r$ et à la force dissipative $\vec f_\xi$ ; le poids est négligé. Le principe fondamental de la dynamique, projeté sur $\vec e_x$, donne :

$$m\,\frac{\mathrm d^2\xi}{\mathrm dt^2} = -k\xi - \gamma Q - \alpha\,\frac{\mathrm d\xi}{\mathrm dt}$$

$$\boxed{m\,\frac{\mathrm d^2\xi}{\mathrm dt^2} + \alpha\,\frac{\mathrm d\xi}{\mathrm dt} + k\xi + \gamma Q = 0}$$

### Q20

#### Solution

En notation complexe, la dérivation par rapport au temps devient une multiplication par $\mathrm i\omega$. L'équation (11) donne $\underline Q = C(\underline U - \gamma\underline\xi)$, que l'on reporte dans (13) :

$$\left(k - m\omega^2 + \mathrm i\alpha\omega\right)\underline\xi + \gamma C\left(\underline U - \gamma\underline\xi\right) = 0$$

$$\left(k - \gamma^2C - m\omega^2 + \mathrm i\alpha\omega\right)\underline\xi = -\gamma C\,\underline U$$

Comme $k > \gamma^2 C$, on peut diviser par $k - \gamma^2 C$ :

$$\underline H_{\mathrm{elm}}(\omega) = \frac{-\dfrac{\gamma C}{k-\gamma^2C}}{1 - \dfrac{m\omega^2}{k-\gamma^2C} + \mathrm i\,\dfrac{\alpha\omega}{k-\gamma^2C}}$$

On identifie avec la forme (14) :

$$\boxed{H_0 = -\frac{\gamma C}{k - \gamma^2 C}}$$

$$\boxed{\omega_0 = \sqrt{\frac{k - \gamma^2C}{m}}}$$

$$\boxed{Q_{\mathrm{elm}} = \frac{m\,\omega_0}{\alpha}}$$

En effet, $\alpha\omega/(k-\gamma^2C)$ doit valoir $\omega/(Q_{\mathrm{elm}}\omega_0)$ ; on a aussi $Q_{\mathrm{elm}} = \sqrt{m(k-\gamma^2C)}/\alpha$. À tension imposée, le couplage piézoélectrique abaisse la raideur effective de $k$ à $k - \gamma^2C$.

### Q21

#### Solution

$$|\underline H_{\mathrm{elm}}(\omega)| = \frac{|H_0|}{\sqrt{\left(1 - \dfrac{\omega^2}{\omega_0^2}\right)^2 + \dfrac{\omega^2}{Q_{\mathrm{elm}}^2\,\omega_0^2}}}$$

Le module est maximal quand le radicande est minimal. On pose $x = \omega^2/\omega_0^2$, avec $x \geq 0$ :

$$g(x) = (1-x)^2 + \frac{x}{Q_{\mathrm{elm}}^2}$$

$$g'(x) = -2(1-x) + \frac{1}{Q_{\mathrm{elm}}^2}$$

Le trinôme $g$ est convexe et minimal en $x_m = 1 - 1/(2Q_{\mathrm{elm}}^2)$. Ce minimum correspond à une pulsation $\omega_m > 0$ si et seulement si $x_m > 0$ :

$$\boxed{\omega_m = \omega_0\sqrt{1 - \frac{1}{2Q_{\mathrm{elm}}^2}}}$$

$$\boxed{\omega_m \text{ existe si et seulement si } Q_{\mathrm{elm}} > \frac{1}{\sqrt2}}$$

Si $Q_{\mathrm{elm}} \leq 1/\sqrt2$, $g$ est croissante sur $\mathbb R_+$ et $|\underline H_{\mathrm{elm}}|$ décroît depuis $|H_0|$ : il n'y a pas de résonance.

### Q22

#### Solution

Pour $Q_{\mathrm{elm}} \gg 1$ :

$$\omega_m \approx \omega_0\left(1 - \frac{1}{4Q_{\mathrm{elm}}^2}\right)$$

$$\boxed{\omega_m \approx \omega_0}$$

Au maximum, $g(x_m) = (1 - 1/(4Q_{\mathrm{elm}}^2))/Q_{\mathrm{elm}}^2$, d'où :

$$|\underline H_{\mathrm{elm}}(\omega_m)| = \frac{Q_{\mathrm{elm}}\,|H_0|}{\sqrt{1 - \dfrac{1}{4Q_{\mathrm{elm}}^2}}}$$

$$\boxed{|\underline H_{\mathrm{elm}}(\omega_m)| \approx Q_{\mathrm{elm}}\,|H_0|}$$

Comportements asymptotiques :

- pour $\omega \ll \omega_m$, $|\underline H_{\mathrm{elm}}|$ tend vers $|H_0|$ : palier horizontal, l'armature suit la tension de façon quasi statique ;
- pour $\omega \gg \omega_m$, $|\underline H_{\mathrm{elm}}| \approx |H_0|\,\omega_0^2/\omega^2$, qui tend vers 0 (pente de $-40$ dB par décade en diagramme de Bode).

| $\omega$ | $0$ | $\omega_m \approx \omega_0$ | $\omega \to \infty$ |
|---|---|---|---|
| module | $\lvert H_0\rvert$ | $\approx Q_{\mathrm{elm}}\lvert H_0\rvert$ | $0$ |

La courbe part de $|H_0|$ avec une tangente horizontale, monte en un pic étroit de hauteur voisine de $Q_{\mathrm{elm}}|H_0|$ centré sur $\omega_0$, de largeur à $-3$ dB voisine de $\omega_0/Q_{\mathrm{elm}}$, puis décroît vers 0 comme $1/\omega^2$.

```text
 |H_elm|
  Q|H0| +                 *
        |                * *
        |                * *
        |               *   *
        |               *   *
        |              *     *
  |H0|  +* * * * * * *         *
        |                        *  *
        |                              *     *      *
      0 +-----------------+-------------------------------------> ω
        0             ω_m ≈ ω0
```

### Q23

#### Solution

**Comparaison.** Les deux courbes présentent une résonance aiguë, de facteur de qualité de l'ordre de 25 et située vers 40 kHz sur la figure 2. Elles diffèrent hors résonance : $|\underline H_{\mathrm{elm}}|$ tend vers $|H_0|$, non nul, à basse fréquence (passe-bas d'ordre 2 résonant), alors que la courbe expérimentale tend vers 0 des deux côtés (passe-bande). Ce n'est pas contradictoire :

- la figure 2 ne couvre que $\pm 10$ % environ autour de la résonance. Dans cette fenêtre, la réponse d'un passe-bas de facteur de qualité élevé et celle d'un passe-bande de mêmes $\omega_0$ et $Q$ ne diffèrent que du facteur $\omega_0/\omega$, compris entre 0,9 et 1,1 ; le palier basse fréquence du passe-bas, $1/Q$ fois le pic (4 % environ), est hors de la fenêtre ;
- le microphone ne mesure pas $\xi$ mais la surpression de l'onde émise, liée à la vitesse de la face émettrice. Pour une onde plane, $p = \rho_0 c_a v$ avec $v = \mathrm i\omega\xi$ : la réponse mesurée est proportionnelle à $\omega|\underline H_{\mathrm{elm}}|$, qui est exactement celle d'un passe-bande d'ordre 2 de mêmes $\omega_0$ et $Q_{\mathrm{elm}}$.

Les flancs mesurés décroissent même plus vite qu'une résonance unique ne le prévoit (à 37 kHz, on lit 0,013 au lieu d'environ 0,09) : le récepteur, de même nature que l'émetteur, n'a sans doute pas une réponse tout à fait uniforme.

**Discussion de l'approximation.** La lecture de Q1 donne $Q \approx 26$ : l'hypothèse $Q_{\mathrm{elm}} \gg 1$ est justifiée.

L'écart relatif entre $\omega_m$ et $\omega_0$, égal à $1/(4Q^2)$, vaut environ $4\times10^{-4}$, soit 15 Hz à 40 kHz : c'est bien moins que l'espacement des points de mesure (0,1 à 0,2 kHz).

De même, la hauteur du pic ne diffère de $Q|H_0|$ que de $1/(8Q^2)$ en valeur relative, soit $2\times10^{-4}$. L'approximation de résonance aiguë est excellente.

## II.B — Modèle électrocinétique d'un transducteur piézoélectrique

### Q24

#### Solution

Les deux branches sont en parallèle entre A et B :

$$\underline Z_m = R_m + \mathrm iL_m\omega + \frac{1}{\mathrm iC_m\omega}$$

$$\underline Z_0 = \frac{1}{\mathrm iC_0\omega}$$

$$\underline Z_{AB} = \frac{\underline Z_0\,\underline Z_m}{\underline Z_0 + \underline Z_m}$$

On factorise $R_m$. Avec $\omega_r = 1/\sqrt{L_mC_m}$ et $Q_r = L_m\omega_r/R_m$ :

$$\underline Z_m = R_m\left[1 + \mathrm iQ_r\left(\frac{\omega}{\omega_r} - \frac{\omega_r}{\omega}\right)\right]$$

La somme $\underline Z_m + \underline Z_0$ est l'impédance de $R_m$ et $L_m$ en série avec la capacité $C_s = C_mC_0/(C_m + C_0)$, équivalente aux deux condensateurs en série.

Avec $\omega_a = 1/\sqrt{L_mC_s}$ et $Q_a = L_m\omega_a/R_m$ :

$$\underline Z_m + \underline Z_0 = R_m\left[1 + \mathrm iQ_a\left(\frac{\omega}{\omega_a} - \frac{\omega_a}{\omega}\right)\right]$$

Le facteur $R_m$ se simplifie et l'on obtient la forme (15), avec :

$$\boxed{\omega_r = \frac{1}{\sqrt{L_mC_m}}}$$

$$\boxed{Q_r = \frac{1}{R_m}\sqrt{\frac{L_m}{C_m}}}$$

$$\boxed{\omega_a = \sqrt{\frac{C_m + C_0}{L_mC_mC_0}}}$$

$$\boxed{Q_a = \frac{1}{R_m}\sqrt{\frac{L_m\,(C_m + C_0)}{C_mC_0}}}$$

On remarque que $\omega_a = \omega_r\sqrt{1 + C_m/C_0}$, donc $\omega_a > \omega_r$, et que $Q_r/\omega_r$ et $Q_a/\omega_a$ valent tous deux $L_m/R_m$. Le module de l'impédance vaut :

$$|\underline Z_{AB}| = \frac{1}{C_0\,\omega}\;\frac{\sqrt{1 + Q_r^2\left(\dfrac{\omega}{\omega_r} - \dfrac{\omega_r}{\omega}\right)^2}}{\sqrt{1 + Q_a^2\left(\dfrac{\omega}{\omega_a} - \dfrac{\omega_a}{\omega}\right)^2}}$$

### Q25

#### Solution

Le numérateur $N(\omega) = \sqrt{1 + Q_r^2(\omega/\omega_r - \omega_r/\omega)^2}$ est toujours supérieur ou égal à 1. Il atteint son minimum, égal à 1, pour $\omega = \omega_r$ seulement. De même, le dénominateur $D(\omega)$ est minimal, égal à 1, pour $\omega = \omega_a$ seulement.

- En $\omega = \omega_r$, le numérateur vaut 1 et le dénominateur est grand devant 1 pour une résonance aiguë, c'est-à-dire si $Q_a|\omega_r/\omega_a - \omega_a/\omega_r| \gg 1$. Donc $|\underline Z_{AB}(\omega_r)|$ est très petit : c'est un **minimum** de l'impédance. Il correspond à la résonance série de la branche motionnelle, où $|\underline Z_{AB}(\omega_r)| \approx R_m$ si $R_mC_0\omega_r \ll 1$.
- En $\omega = \omega_a$, le dénominateur vaut 1 et le numérateur est grand : $|\underline Z_{AB}(\omega_a)|$ est un **maximum**. C'est l'antirésonance (résonance parallèle), où $|\underline Z_{AB}(\omega_a)| \approx 1/(R_mC_0^2\omega_a^2)$.

Les extrema exacts de $|\underline Z_{AB}|$ sont légèrement décalés par la variation du préfacteur et de l'autre facteur. Ce décalage relatif, de l'ordre de $C_0/(C_mQ_r^2)$, est petit devant la largeur relative $1/Q_r$ des résonances dans l'hypothèse précédente : il est négligeable. Comme $\omega_r < \omega_a$, l'impédance passe par un minimum puis par un maximum quand $\omega$ croît.

### Q26

#### Solution

La source impose l'amplitude $U_0$ de la tension. Le courant appelé a pour amplitude $U_0/|\underline Z_{AB}|$ et la puissance moyenne reçue par le transducteur est celle que dissipe la seule résistance $R_m$, parcourue par le courant $\underline U/\underline Z_m$ :

$$\mathcal P = \frac{R_m\,U_0^2}{2\,|\underline Z_m|^2}$$

- En $\omega_r$, $|\underline Z_m| = R_m$ est minimal. Le courant de la branche motionnelle, image de la vitesse de vibration (voir II.C), et la puissance convertie sont maximaux : la lame vibre fortement et émet une onde sonore intense. C'est la **résonance**.
- En $\omega_a$, $|\underline Z_{AB}|$ est maximal : le transducteur n'appelle presque aucun courant à la source (circuit bouchon, le courant circulant surtout entre $C_0$ et la branche motionnelle). La puissance reçue, voisine de $R_mC_0^2\omega_a^2U_0^2/2$, n'est plus qu'une fraction $(R_mC_0\omega_a)^2$, très petite, de sa valeur à la résonance : l'émission est très faible. C'est l'**antirésonance**.

## II.C — Lien entre le modèle électromécanique et le circuit équivalent

### Q27

#### Solution

Avec les orientations des figures 7 et 8 (convention récepteur, courant entrant par l'armature $+Q$), $I = \mathrm dQ/\mathrm dt$, soit $\underline I = \mathrm i\omega\underline Q$. L'équation (13) en notation complexe donne $\underline\xi$ en fonction de $\underline Q$ :

$$\underline\xi = -\frac{\gamma\,\underline Q}{k - m\omega^2 + \mathrm i\alpha\omega}$$

En reportant dans (11) :

$$\underline U = \underline Q\left[\frac1C - \frac{\gamma^2}{k - m\omega^2 + \mathrm i\alpha\omega}\right]$$

$$\begin{aligned}
\underline Z_S &= \frac{\underline U}{\underline I}\\
&= \frac{1}{\mathrm iC\omega}\left[1 - \frac{\gamma^2C}{k - m\omega^2 + \mathrm i\alpha\omega}\right]\\
&= \frac{1}{\mathrm iC\omega}\;\frac{k - \gamma^2C - m\omega^2 + \mathrm i\alpha\omega}{k - m\omega^2 + \mathrm i\alpha\omega}
\end{aligned}$$

On divise numérateur et dénominateur par $\mathrm i\alpha\omega$. Pour une raideur $\kappa$ quelconque, en posant $\omega_\kappa = \sqrt{\kappa/m}$ :

$$\frac{\kappa - m\omega^2 + \mathrm i\alpha\omega}{\mathrm i\alpha\omega} = 1 + \mathrm i\,\frac{m\,\omega_\kappa}{\alpha}\left(\frac{\omega}{\omega_\kappa} - \frac{\omega_\kappa}{\omega}\right)$$

On l'applique avec $\kappa = k - \gamma^2C$ au numérateur, ce qui fait apparaître $\omega_0$ de Q20, et avec $\kappa = k$ au dénominateur, en notant $\omega_1 = \sqrt{k/m}$ :

$$\underline Z_S = \frac{1}{\mathrm iC\omega}\;\frac{1 + \mathrm i\,\dfrac{m\omega_0}{\alpha}\left(\dfrac{\omega}{\omega_0} - \dfrac{\omega_0}{\omega}\right)}{1 + \mathrm i\,\dfrac{m\omega_1}{\alpha}\left(\dfrac{\omega}{\omega_1} - \dfrac{\omega_1}{\omega}\right)}$$

C'est exactement la forme (15) de $\underline Z_{AB}$, avec :

- $C_0$ remplacé par $C$ ;
- la résonance en $\omega_0 = \sqrt{(k-\gamma^2C)/m}$, de facteur de qualité $m\omega_0/\alpha$ ;
- l'antirésonance en $\omega_1 = \sqrt{k/m}$, de facteur de qualité $m\omega_1/\alpha$.

### Q28

#### Solution

On identifie les expressions de Q24 et de Q27 :

- $C_0 = C$ ;
- $\omega_r^2 = 1/(L_mC_m)$ et $\omega_r^2 = (k - \gamma^2C)/m$ ;
- $Q_r/\omega_r = L_m/R_m$ et $Q_r/\omega_r = m/\alpha$ ;
- $\omega_a^2/\omega_r^2 = 1 + C_m/C_0$ et $\omega_a^2/\omega_r^2 = k/(k - \gamma^2C)$, donc $C_m/C = \gamma^2C/(k - \gamma^2C)$.

On en déduit :

$$\boxed{C_0 = C}$$

$$\boxed{C_m = \frac{\gamma^2C^2}{k - \gamma^2C}}$$

$$\boxed{L_m = \frac{m}{\gamma^2C^2}}$$

$$\boxed{R_m = \frac{\alpha}{\gamma^2C^2}}$$

Vérification directe : l'admittance du système est

$$\frac{1}{\underline Z_S} = \mathrm iC\omega + \frac{\mathrm i\omega\,\gamma^2C^2}{k - \gamma^2C - m\omega^2 + \mathrm i\alpha\omega}$$

celle de $C$ en parallèle avec une branche d'impédance

$$\underline Z_m = \frac{\alpha}{\gamma^2C^2} + \mathrm i\omega\,\frac{m}{\gamma^2C^2} + \frac{k - \gamma^2C}{\mathrm i\omega\,\gamma^2C^2}$$

c'est-à-dire $R_m$, $L_m$ et $C_m$ en série.

À un facteur $\gamma^2C^2$ près, l'inductance représente l'inertie $m$, la capacité motionnelle la souplesse $1/(k - \gamma^2C)$ et la résistance le frottement $\alpha$.

### Q29

#### Solution

Le seul élément dissipatif du circuit équivalent est la résistance $R_m$, la bobine et les condensateurs étant idéaux. Elle est proportionnelle à $\alpha$, seul terme dissipatif du modèle électromécanique, et s'annule avec lui : c'est cohérent.

Le bilan de puissance le confirme. D'après (11) :

$$\begin{aligned}
\underline I &= \mathrm i\omega\,\underline Q\\
&= \mathrm iC\omega\,\underline U - \gamma C\,\mathrm i\omega\,\underline\xi
\end{aligned}$$

Le premier terme traverse $C_0 = C$ ; le second est le courant de la branche motionnelle, image de la vitesse $v = \mathrm d\xi/\mathrm dt$ de l'armature :

$$I_m = -\gamma C\,v$$

La puissance dissipée dans $R_m$ est alors :

$$\begin{aligned}
R_m\,I_m^2 &= \frac{\alpha}{\gamma^2C^2}\,\gamma^2C^2\,v^2\\
&= \alpha\,v^2
\end{aligned}$$

C'est exactement la puissance dissipée par la force de frottement $-\alpha v\,\vec e_x$.

## III — Analyseur spectral

## III.A — Interaction entre un champ électromagnétique et les phonons

### Q30

#### Solution

Dans le vide, les ondes électromagnétiques se propagent sans dispersion à la célérité $c$ :

$$\boxed{k = \frac{\omega}{c}}$$

### Q31

#### Solution

L'énergie se conserve lors de l'interaction, au cours de laquelle le phonon est absorbé :

$$\hbar\omega + \hbar\Omega = \hbar\omega'$$

$$\boxed{\omega' = \omega + \Omega}$$

### Q32

#### Solution

La longueur d'onde $\lambda = 600$ nm correspond à une lumière **orange**, entre le jaune (vers 580 nm) et le rouge (au-delà de 620 nm).

La fréquence de la lumière est $\nu = c/\lambda$, soit $5{,}0\times10^{14}$ Hz, contre $F = 2{,}0\times10^{8}$ Hz pour le son. Le rapport $F/\nu$ vaut $4\times10^{-7}$ : $\Omega \ll \omega$.

La lumière émergente a la fréquence $\nu + F$ et la longueur d'onde $\lambda' = c/(\nu + F)$ :

$$\begin{aligned}
\lambda - \lambda' &\approx \lambda\,\frac{F}{\nu}\\
&= \frac{\lambda^2 F}{c}\\
&\approx 2{,}4\times10^{-13}\ \mathrm m
\end{aligned}$$

Ce décalage, $2{,}4\times10^{-4}$ nm, est environ 4 000 fois plus petit que la résolution $\Delta\lambda_{\mathrm{spec}}$ de 1 nm. Le spectromètre ne distingue pas $\lambda'$ de $\lambda$ : il ne peut mesurer ni $F$ ni, par conséquent, $\Lambda = c_s/F$, qui vaut ici 50 µm.

**Approximations retenues pour la suite** : $\Omega \ll \omega$, donc $\omega' \approx \omega$, $\lambda' \approx \lambda$ et $k_f \approx k_i$.

### Q33

#### Solution

La quantité de mouvement se conserve lors de l'absorption du phonon :

$$\hbar\vec k_i + \hbar\vec q = \hbar\vec k_f$$

D'après la figure 10, $\vec k_i = k_i\,\vec u_x$ et $\vec q = q\,\vec u_y$, l'onde acoustique se propageant selon $\vec u_y$ ; de plus, $\vec k_f = k_f(\cos\theta\,\vec u_x + \sin\theta\,\vec u_y)$. En projetant sur $\vec u_y$ puis sur $\vec u_x$ :

$$\boxed{q = k_f\sin\theta}$$

$$\boxed{k_i = k_f\cos\theta}$$

Remarque : ces deux relations imposent $k_f^2 = k_i^2 + q^2$, soit $k_f/k_i \approx 1 + \theta^2/2$, de l'ordre de $1 + 7\times10^{-5}$.

La conservation de l'énergie donne au contraire $k_f/k_i = 1 + \Omega/\omega$, de l'ordre de $1 + 4\times10^{-7}$.

En incidence rigoureusement normale, les trois conservations ne sont donc compatibles qu'au premier ordre en $\theta$ ; la compatibilité exacte demanderait une incidence légèrement oblique (incidence de Bragg), sans changer la déviation au premier ordre. À l'ordre de l'énoncé, on confond $k_f$ et $k_i$.

### Q34

#### Solution

$$\sin\theta = \frac{q}{k_f}$$

Pour l'onde acoustique, $q = 2\pi/\Lambda$ avec $\Lambda = c_s/F$ : c'est le domaine linéaire de Q12, puisque $\Lambda \gg a$. Pour la lumière, $k_f \approx 2\pi/\lambda$ d'après Q32. D'où :

$$\boxed{\sin\theta \approx \frac{\lambda F}{c_s}}$$

$$\begin{aligned}
\sin\theta &\approx \frac{6{,}00\times10^{-7}\times2{,}00\times10^{8}}{1{,}00\times10^{4}}\\
&\approx 1{,}2\times10^{-2}
\end{aligned}$$

### Q35

#### Solution

Comme $\sin\theta$ est de l'ordre de $10^{-2}$, très petit devant 1, on confond $\theta$ et $\sin\theta$ :

$$\boxed{\theta \approx \frac{\lambda}{\Lambda}}$$

soit $\theta \approx 1{,}2\times10^{-2}$ rad, environ 0,7°.

C'est la relation de la **diffraction par une structure périodique** de pas $\Lambda$. L'onde acoustique module périodiquement l'indice du cristal et forme un réseau de phase de pas $\Lambda$ ; la formule des réseaux en incidence normale donne, à l'ordre 1, $\sin\theta = \lambda/\Lambda$. Le réseau défile à la vitesse $c_s$ : la lumière diffractée est en outre décalée en fréquence de $F$ par effet Doppler, ce que traduit $\omega' = \omega + \Omega$. On a modélisé la diffraction acousto-optique de la lumière (diffusion Brillouin).

## III.B — Montage optique

## III.B.a — Conjugaison des angles

### Q36

#### Solution

Le cristal est dans le plan focal objet de (L1) ; (L1) et (L2) forment un système afocal ($F'_1 = F_2$), et l'objectif est placé en $F'_2$. On trace pour chaque faisceau diffracté le rayon issu du point $F_1$ de l'axe, où le laser traverse le cristal :

| Tronçon | Rayon $\theta_1$ (trait plein) | Rayon $\theta_2$ (pointillés) |
|---|---|---|
| cristal → (L1) | part de $F_1$, incliné de $\theta_1$ | part de $F_1$, incliné de $\theta_2 > \theta_1$ |
| (L1) → (L2) | parallèle à l'axe, à la hauteur $f_1\theta_1$ | parallèle à l'axe, à la hauteur $f_1\theta_2$ |
| (L2) → objectif | descend vers $F'_2$, pente $f_1\theta_1/f_2$ | descend vers $F'_2$, pente $f_1\theta_2/f_2$ |
| objectif | passe par le centre optique sans déviation | idem |
| plan de détection | point $C_1$, sous l'axe | point $C_2$, sous l'axe, plus loin de $F'_{\mathrm{obj}}$ |

Justification : un rayon issu du foyer objet $F_1$ ressort de (L1) parallèle à l'axe ; un rayon parallèle à l'axe qui traverse (L2) passe par son foyer image $F'_2$, centre de l'objectif, qu'il traverse sans être dévié. Les deux rayons se croisent en $F'_2$ et frappent la caméra de l'autre côté de l'axe, à une distance de $F'_{\mathrm{obj}}$ d'autant plus grande que $\theta$ est grand.

### Q37

#### Solution

Après le système afocal, le faisceau parallèle incliné de $\theta_1$ devient un faisceau parallèle incliné de $f_1\theta_1/f_2$ de l'autre côté de l'axe (grandissement angulaire $-f_1/f_2$). L'objectif le focalise dans son plan focal image, au point où arrive le rayon de ce faisceau qui passe par son centre optique sans être dévié. Avec $\tan\alpha \approx \alpha$ :

$$\boxed{F'_{\mathrm{obj}}C_1 = \frac{f_1\,f_{\mathrm{obj}}}{f_2}\,\theta_1}$$

La position de $C_1$ ne dépend que de la direction $\theta_1$ du faisceau, et non du point du cristal d'où il sort : c'est la conjugaison des angles.

### Q38

#### Solution

D'après Q35, $\theta_j = \lambda/\Lambda_j$. La distance entre les deux points d'impact est :

$$C_1C_2 = \frac{f_1f_{\mathrm{obj}}}{f_2}\left(\theta_2 - \theta_1\right)$$

$$\begin{aligned}
\theta_2 - \theta_1 &= \lambda\,\frac{\Lambda_1 - \Lambda_2}{\Lambda_1\Lambda_2}\\
&\approx \frac{\lambda\,\Delta\Lambda}{\Lambda_0^2}
\end{aligned}$$

car $\Lambda_1\Lambda_2 = \Lambda_0^2 - \Delta\Lambda^2/4$ est très voisin de $\Lambda_0^2$. Les deux taches sont distinguées si elles tombent sur des pixels différents, c'est-à-dire si $C_1C_2 \geq d_{\mathrm{pixel}}$. L'écart minimal résolu est donc :

$$\boxed{\Delta\Lambda_{\min} = \frac{f_2\,d_{\mathrm{pixel}}\,\Lambda_0^2}{f_1\,f_{\mathrm{obj}}\,\lambda}}$$

Application numérique : $\Lambda_0 = c_s/F$, soit 50 µm, et la focale équivalente du montage $f_1f_{\mathrm{obj}}/f_2$ vaut environ 21 mm.

$$\begin{aligned}
\Delta\Lambda_{\min} &= \frac{0{,}060\times5{,}0\times10^{-5}\times\left(5{,}0\times10^{-5}\right)^2}{0{,}50\times2{,}5\times10^{-3}\times6{,}0\times10^{-7}}\\
&\approx 1{,}0\times10^{-5}\ \mathrm m
\end{aligned}$$

$$\boxed{\Delta\Lambda_{\min} \approx 10\ \mu\mathrm m}$$

La résolution relative, $\Delta\Lambda_{\min}/\Lambda_0 \approx 0{,}2$, est médiocre : elle correspond à un écart de fréquence acoustique d'environ $0{,}2\,F$, soit 40 MHz, plus large que toute la bande [200 ; 230] MHz.

**Choix des focales.** La résolution s'améliore quand $f_1f_{\mathrm{obj}}/f_2$ augmente : grande focale $f_1$, petite focale $f_2$ (le système afocal multiplie les angles par $f_1/f_2$, environ 8) et grande focale d'objectif. Avec un objectif de microscope de 2,5 mm, la focale équivalente (21 mm) est plus petite que $f_1$ : la caméra placée directement dans le plan focal de (L1) donnerait $\Delta\Lambda_{\min} \approx 0{,}4\ \mu$m, soit environ 1,7 MHz. L'augmentation de la focale équivalente est limitée par la taille du capteur, qui doit recevoir toutes les directions utiles, et par la largeur des taches, que fixe la diffraction du faisceau laser.

## III.B.b — Superposition d'ondes lumineuses

### Q39

#### Solution

Le faisceau de référence $s_1$, réfléchi par le miroir, ne traverse pas le cristal : sa pulsation est celle du laser. Le faisceau $s_2$ est le faisceau diffracté par le cristal, dont les photons ont absorbé un phonon (Q31) :

$$\boxed{\omega_1 = \omega}$$

$$\boxed{\omega_2 = \omega + \Omega}$$

### Q40

#### Solution

La grandeur scalaire $s$ obéit à l'équation de d'Alembert, qui est linéaire : toute somme de solutions est solution (principe de superposition). Au point M de la photodiode, où les deux faisceaux se superposent, l'onde résultante est la somme des deux ondes, d'où (16). Ce sont les amplitudes qui s'ajoutent, et non les intensités : les deux faisceaux, issus du même laser et de même polarisation, peuvent interférer.

### Q41

#### Solution

Les deux amplitudes valent $s_0$ et les phases sont nulles sur la photodiode :

$$\begin{aligned}
I_l(t) &= s_0^2\left[\cos(\omega_1 t) + \cos(\omega_2 t)\right]^2\\
&= s_0^2\left[1 + \frac{\cos(2\omega_1 t) + \cos(2\omega_2 t)}{2} + \cos\big((\omega_1+\omega_2)t\big) + \cos\big((\omega_2-\omega_1)t\big)\right]
\end{aligned}$$

Les termes en $2\omega_1$, $2\omega_2$ et $\omega_1 + \omega_2$ oscillent à des fréquences de l'ordre de $10^{15}$ Hz (périodes de l'ordre de la femtoseconde), très grandes devant l'inverse du temps de réponse de 10 ps : la photodiode n'en délivre que la moyenne, nulle. Le terme en $\omega_2 - \omega_1 = \Omega$ a une période de l'ordre de 5 ns, très grande devant 10 ps : la photodiode le suit. Le signal de sortie est donc :

$$\boxed{u(t) \propto 1 + \cos(\Omega t)}$$

C'est un battement à la pulsation $\Omega$ : la mesure de sa période $2\pi/\Omega$, ou de sa fréquence, donne $\Omega$. C'est le principe de la détection hétérodyne.

## III.C — Traitement du signal obtenu

### Q42

#### Solution

La composante alternative de $u(t)$ est le terme de battement :

$$\boxed{\omega_{\mathrm{alt}} = \Omega}$$

$$\begin{aligned}
U_m(t) &= K\,u_{\mathrm{alt},0}\,u_{\mathrm{ref},0}\cos(\Omega t)\cos(\omega_{\mathrm{ref}}t)\\
&= \frac{K\,u_{\mathrm{alt},0}\,u_{\mathrm{ref},0}}{2}\Big[\cos\big((\Omega - \omega_{\mathrm{ref}})t\big) + \cos\big((\Omega + \omega_{\mathrm{ref}})t\big)\Big]
\end{aligned}$$

Le premier terme oscille à la fréquence différence $|F - f_{\mathrm{ref}}|$, le second à la fréquence somme $F + f_{\mathrm{ref}}$.

### Q43

#### Solution

La fréquence de référence, 200 MHz, est la borne inférieure de la bande [200 ; 230] MHz des modes acoustiques. Alors :

- la fréquence différence $F - f_{\mathrm{ref}}$ est comprise entre 0 et 30 MHz, dans la bande passante de l'oscilloscope (100 MHz) ;
- la fréquence somme, comprise entre 400 et 430 MHz, est très éloignée et sera éliminée par le filtre passe-bas ;
- comme $F \geq f_{\mathrm{ref}}$ pour tous les modes, une fréquence observée $f_b$ correspond à un seul mode, de fréquence $f_{\mathrm{ref}} + f_b$. Une référence placée au milieu de la bande confondrait deux modes symétriques par rapport à elle (fréquence image).

### Q44

#### Solution

On utilise un filtre RC : résistance $R$ en série, condensateur $C$ aux bornes de la sortie, celle-ci étant reliée à l'entrée de l'oscilloscope, de grande impédance.

```text
           R
  o------[===]------+------o
                    |
  Um(t)           -----  C        uf(t)
                  -----
                    |
  o-----------------+------o
```

$$\underline H(\omega) = \frac{1}{1 + \mathrm iRC\omega}$$

$$f_c = \frac{1}{2\pi RC}$$

Il faut transmettre les fréquences différence, jusqu'à 30 MHz, et atténuer les fréquences somme, d'au moins 400 MHz : $f_c > 30$ MHz et $f_c \ll 400$ MHz.

On vise $f_c \approx 50$ MHz, soit $RC \approx 3{,}2$ ns. Valeurs réalistes : $R = 100\ \Omega$ et $C = 33$ pF, qui donnent $f_c \approx 48$ MHz.

Le gain vaut alors environ 0,85 à 30 MHz et 0,12 à 400 MHz, et l'oscilloscope, de bande passante 100 MHz, atténue encore la composante somme. La capacité d'entrée de l'oscilloscope, de l'ordre de 10 pF, s'ajoute à $C$ et abaisse un peu $f_c$, qui reste au-dessus de 30 MHz.

### Q45

#### Solution

On calcule le spectre par **transformée de Fourier discrète**, en pratique par l'algorithme de transformée de Fourier rapide (FFT), appliqué au signal échantillonné par l'oscilloscope numérique (fonction FFT de l'oscilloscope, ou traitement sur ordinateur). Deux conditions :

- la fréquence d'échantillonnage doit dépasser le double de la plus haute fréquence présente (critère de Nyquist-Shannon), soit plus de 60 MHz ici, les fréquences somme étant filtrées ;
- la durée d'acquisition $T$ doit être assez longue pour séparer des raies voisines, la résolution spectrale étant de l'ordre de $1/T$ : 0,1 MHz pour les 10 µs de la figure 14.

### Q46

#### Solution

Le spectre de la figure 15 présente trois raies, de hauteurs voisines, aux fréquences $f_b \approx 1$ MHz, 3 MHz et 11 MHz (lecture à 0,1 MHz près environ). Ce sont les fréquences différence $F - f_{\mathrm{ref}}$, avec $f_{\mathrm{ref}} = 200$ MHz (Q43). Les modes acoustiques ont donc pour fréquences :

$$\boxed{F_1 \approx 201\ \mathrm{MHz}}$$

$$\boxed{F_2 \approx 203\ \mathrm{MHz}}$$

$$\boxed{F_3 \approx 211\ \mathrm{MHz}}$$

Les valeurs $f_{\mathrm{ref}} - f_b$, inférieures à 200 MHz, sont exclues, puisque les modes sont dans la bande [200 ; 230] MHz.

### Q47

#### Solution

Autres utilisations de la modulation acousto-optique (une seule est demandée) :

- **modulation ou commutation rapide d'un faisceau laser** : en modulant ou en coupant l'onde acoustique, on module ou on éteint le faisceau diffracté (découpage d'impulsions, déclenchement d'un laser) ;
- **déflexion et balayage d'un faisceau** : l'angle $\theta \approx \lambda F/c_s$ se règle par la fréquence acoustique (imprimantes laser, pinces optiques, microscopie à balayage) ;
- **décalage de fréquence** d'un faisceau laser d'exactement $F$ (interférométrie hétérodyne, vélocimétrie laser par effet Doppler, refroidissement d'atomes).

## Bilan

| Partie | Résultats essentiels |
|---|---|
| I.A | passe-bande résonant : $f_p \approx 39{,}8$ kHz, $\Delta f \approx 1{,}5$ kHz, $Q \approx 26$ ; ultrasons |
| I.B | $c_a = 1/\sqrt{\rho_0\chi_S}$, environ 345 m/s ; mesure : environ 340 m/s |
| I.C | $\omega = 2\sqrt{K/m}\,\lvert\sin(qa/2)\rvert$ ; $q_0 = 2\pi/(Na)$ ; zone $[-\pi/a\,;\,\pi/a[$ ; $c_s = a\sqrt{K/m}$ |
| II.A | $C = \varepsilon_0\varepsilon_rS/L$ ; $p_{\mathrm{hex}} = 3e\,d_\pm$ ; $U = Q/C + \gamma\xi$ ; $\omega_0 = \sqrt{(k-\gamma^2C)/m}$ |
| II.B | minimum d'impédance en $\omega_r = 1/\sqrt{L_mC_m}$, maximum en $\omega_a = \omega_r\sqrt{1 + C_m/C_0}$ |
| II.C | $C_0 = C$ ; $L_m = m/(\gamma^2C^2)$ ; $R_m = \alpha/(\gamma^2C^2)$ ; $C_m = \gamma^2C^2/(k-\gamma^2C)$ |
| III.A | $\omega' = \omega + \Omega$ ; $q = k_f\sin\theta$ ; $\theta \approx \lambda/\Lambda$, soit $1{,}2\times10^{-2}$ rad |
| III.B | $F'_{\mathrm{obj}}C_1 = f_1f_{\mathrm{obj}}\theta_1/f_2$ ; $\Delta\Lambda_{\min} \approx 10$ µm ; $u \propto 1 + \cos(\Omega t)$ |
| III.C | changement de fréquence, filtre RC de coupure voisine de 50 MHz, modes à 201, 203 et 211 MHz |

Le sujet assemble trois blocs classiques autour d'un même objet : ondes et dispersion (chaîne d'atomes, phonon), électrostatique des milieux et oscillateur forcé (transducteur, double modélisation mécanique et électrique), optique et traitement du signal (déviation acousto-optique, détection hétérodyne, changement de fréquence, analyse spectrale). Les lectures graphiques (Q1, Q5, Q46) et les ordres de grandeur sans calculatrice (Q4, Q32, Q34, Q38) y tiennent une place importante.
