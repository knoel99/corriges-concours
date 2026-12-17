# X-ENS PC — Physique B 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a8433b09c41bee9ad09fe084a467453a5caf791#diff-4ec9db6c9a5ddab455caef147d255117e94b1b8ae35e7b03c804b4a8112209e5) |

## Présentation du sujet

Épreuve de Physique B (code XEULS) du concours X-ENS, filière PC, session 2022 (mercredi 27 avril 2022, 08h00–12h00, 4 h, calculatrices non autorisées). Le sujet, « Étude de l'hélium superfluide métastable », comporte **32 questions** réparties en trois parties largement indépendantes :

- **Partie 1 — L'hélium liquide à basse température** (Q1–Q4) : premier principe et transition λ, diagramme de phase, écoulement parfait, critère quantique (longueur d'onde de de Broglie) ;
- **Partie 2 — États métastables de l'hélium liquide** (Q5–Q12) : nucléation d'une bulle et barrière d'énergie (sous-partie 2.1), probabilité de cavitation, pression de cavitation ; équation de van der Waals et pressions négatives (sous-partie 2.2), application à la sève des arbres ;
- **Partie 3 — Étude expérimentale des états métastables de l'hélium** (Q13–Q32) : onde acoustique focalisée (Q13), interférométrie de Jamin et mesure de ρ (sous-partie 3.1, Q14–Q19), diffusion Brillouin stimulée et mesure de la vitesse du son (sous-partie 3.2, Q20–Q32), remontée à l'équation d'état p(ρ).

Notions mobilisées : thermodynamique des transitions de phase et des états métastables, hydrostatique, optique géométrique et ondulatoire (interférences, faisceaux gaussiens), mécanique des ondes (acoustique, relations de dispersion, diffusion Brillouin), interaction lumière–matière (pression strictive), physique quantique élémentaire.

## Partie 1 — L'hélium liquide à basse température

### Q1
#### Solution
À pression constante, si seules les forces de pression travaillent, le premier principe donne $\delta Q=dH=m\,c_p(T)\,dT$. Avec la puissance de refroidissement constante $P_{th}<0$, on obtient

$$m\,c_p(T)\,\frac{dT}{dt} = P_{th}$$

$$\boxed{\frac{dT}{dt} = \frac{P_{th}}{m\,c_p(T)} < 0}$$

La température décroît d'autant plus vite que $c_p$ est faible. La figure 1(a), donnée à saturation, sert de guide qualitatif pour l'isobare. Dans la plage représentée, la descente s'accélère de 4 K jusqu'au minimum de $c_p$ vers 2,6 K, puis ralentit fortement au voisinage de $T_\lambda\simeq 2{,}17\ \mathrm K$. **Il n'y a pas de palier**, car la transition se fait sans chaleur latente. En dessous de $T_\lambda$, la pente s'accentue à nouveau, très nettement vers 1 K.

### Q2
#### Solution
Diagramme (p, T) typique d'un corps pur en équilibre : trois courbes de coexistence — sublimation (solide–gaz), fusion (solide–liquide, quasi verticale) et vaporisation (liquide–gaz) — issues du **point triple**, la courbe de vaporisation s'arrêtant au **point critique C** ; les trois courbes délimitent les domaines solide, liquide et gaz.

```text
p
↑             / fusion
│  solide    /     liquide         • C
│           /                  .-´
│          /              _.-´  vaporisation
│         /       __..--´
│        •-------´
│     .-´ point triple       gaz
│  .-´ sublimation
└──────────────────────────────────────→ T
```

En refroidissant sur la courbe liquide–gaz, on atteint le point triple. Si l'on maintient la coexistence avec la vapeur, le solide remplace alors le liquide et l'on suit la courbe de sublimation. La seule connaissance de $p$ et $T$ sur une courbe de coexistence ne fixe pas les proportions des phases.

Pour l'hélium (figure 2) : il n'y a **pas de point triple solide–liquide–gaz à basse pression** — la phase solide n'existe qu'au-dessus d'environ 25 bar, de sorte que la ligne de coexistence liquide–gaz descend jusqu'à T → 0 sans rencontrer de courbe de sublimation. Lors du refroidissement le long de cette ligne, à **Tλ ≃ 2,17 K**, le liquide subit la **transition λ** : passage continu de la phase He-I à la phase He-II (superfluide), **sans chaleur latente et sans discontinuité de la masse volumique** (figure 1(b)), mais avec un pic de cp (figure 1(a)).

### Q3
#### Solution
Dans un écoulement parfait, on néglige les effets de la viscosité et de la conduction thermique.

- Il n'y a pas de dissipation visqueuse. L'évolution d'une particule de fluide est isentropique en l'absence de choc et d'apport de chaleur.
- Sur une paroi fixe imperméable, seule la composante normale de la vitesse s'annule. Le glissement est permis.
- La dynamique est décrite par l'équation d'Euler. Pour un écoulement parfait, stationnaire, incompressible et homogène dans un champ de pesanteur uniforme, la relation de Bernoulli s'applique le long d'une ligne de courant dans un référentiel galiléen.

### Q4
#### Solution
À une distance interatomique a correspond un atome par volume a³, d'où :

$$a \simeq \left(\frac{m_{He}}{\rho}\right)^{1/3}$$

avec ρ ≃ 145 kg/m³ (figure 1(b) à T ≃ 1 K) et mHe ≃ 7×10⁻²⁷ kg :

$$a \simeq \left(\frac{7\times10^{-27}}{145}\right)^{1/3} \simeq 3{,}6\times10^{-10}\ \mathrm{m}$$

Avec $\Lambda=h/p$, $E_c=p^2/(2m_{\mathrm{He}})$ et l'estimation $E_c\sim 3k_BT$ du sujet, on obtient

$$\Lambda = \frac{h}{\sqrt{2\,m_{He}\,E_c}} \simeq \frac{h}{\sqrt{6\,m_{He}\,k_B\,T}}$$

La dépendance en température est donc $\boxed{\Lambda\propto T^{-1/2}}$.

Le critère $\Lambda\sim a$ donne une température de **quelques kelvins**.

$$T \sim \frac{h^2}{6\,m_{He}\,k_B\,a^2} \simeq \frac{(7\times10^{-34})^2}{6 \times 7\times10^{-27} \times 1{,}4\times10^{-23} \times (3{,}6\times10^{-10})^2} \simeq 6\ \mathrm{K}$$

Cette échelle est du même ordre de grandeur que $T_\lambda$. Le recouvrement des ondes de matière rend les effets quantiques importants à ces températures. Ce critère seul ne prédit pas la valeur de $T_\lambda$.

## Partie 2 — États métastables de l'hélium liquide

### Q5
#### Solution
Le second terme 4πγr² est l'énergie qu'il faut fournir pour **créer l'interface liquide–gaz de la bulle**, d'aire 4πr², à raison de γ (tension superficielle) par unité de surface.

Avec $p-p_{\rm sat}<0$, on cherche le maximum de $\Delta E(r)=\frac43\pi r^3(p-p_{\rm sat})+4\pi\gamma r^2$ en annulant sa dérivée.

$$4\pi r^2\,(p - p_{sat}) + 8\pi\gamma r = 0$$

$$\boxed{r_c = \frac{2\gamma}{p_{sat} - p}}$$

$$\boxed{\Delta E^* = \Delta E(r_c) = \frac{16\pi\gamma^3}{3\,(p_{sat}-p)^2}}$$

Pour $r>0$, le signe de la dérivée est celui de $2\gamma-(p_{\rm sat}-p)r$. La courbe part de l'origine avec une tangente horizontale, atteint son maximum en $r_c$, puis recoupe l'axe en $3r_c/2$ et tend vers $-\infty$.

```text
   ΔE
    ↑
ΔE* ┆                  ╭────●────╮
    │               ╭──╯    ┆    ╰─╮
    │            ╭──╯       ┆      ╰╮
    │         ╭──╯          ┆       ╰╮
    │     ╭───╯             ┆        ╰╮
  0 └─────╯─────────────────┴──────────●────→ r
                           r_c      3r_c/2╲
                                           ╲
```

La barrière à franchir pour provoquer la cavitation vaut **$\Delta E^*$**. Une bulle de rayon $r<r_c$ se résorbe spontanément. Au-delà de $r_c$, sa croissance est énergétiquement favorable.

### Q6
#### Solution
D'après le facteur de Boltzmann, le franchissement thermique de la barrière $\Delta E^*$ conduit à proposer la loi d'Arrhenius

$$\boxed{\Gamma = \Gamma_0\,\exp\!\left(-\frac{\Delta E^*}{k_B T}\right)}$$

### Q7
#### Solution
Les impuretés (et les parois du contenant) abaissent la barrière $\Delta E^*$ : une bulle peut alors nucléer sur un défaut — nucléation hétérogène — ce qui facilite grandement la cavitation. Or à quelques kelvins, toute impureté de l'hélium liquide est gelée sur les parois ou sédimentée au fond : le liquide obtenu par filtrage est **extrêmement pur**, la barrière $\Delta E^*$ reste élevée et les états métastables sont très robustes. C'est ce qui rend l'hélium liquide à basse température intéressant pour étudier la métastabilité de la matière condensée (on peut même y atteindre des pressions fortement négatives).

### Q8
#### Solution
À pression et température fixes, si le liquide est encore métastable à $t$, la probabilité de cavitation pendant $dt$ vaut $\Gamma V\,dt$ au premier ordre. On multiplie par la probabilité de survie $1-\Sigma(t)$, ce qui donne

$$\Sigma(t+dt) - \Sigma(t) = \bigl(1 - \Sigma(t)\bigr)\,\Gamma\,V\,dt+o(dt)$$

$$\frac{d\Sigma}{dt} = \Gamma V\,(1 - \Sigma)$$

avec Σ(0) = 0 :

$$\boxed{\Sigma(t) = 1 - e^{-\Gamma V t}}$$

### Q9
#### Solution
La condition $\Sigma(\tau)=1/2$ équivaut à $\Gamma V\tau=\ln 2$. Avec la loi de la Q6 et la barrière de la Q5, cela donne

$$\Gamma_0 V\tau\,\exp\!\left(-\frac{16\pi\gamma^3}{3\,k_B T\,(p_{sat}-p_c)^2}\right) = \ln 2$$

$$\boxed{p_c = p_{sat} - \sqrt{\frac{16\pi\gamma^3}{3\,k_B T\,\ln\!\left(\dfrac{\Gamma_0 V\tau}{\ln 2}\right)}}}$$

Une solution finie existe seulement si $\Gamma_0V\tau>\ln 2$, puisque $\Gamma<\Gamma_0$ pour toute barrière strictement positive. On retient la racine telle que $p_c<p_{\rm sat}$.

À $\gamma$ et $\Gamma_0 V\tau$ fixés, le modèle d'activation thermique prévoit **$p_c<0$ à basse température** et $p_c\to-\infty$ quand $T\to0$. Cette limite formelle ne prouve pas que le liquide puisse supporter une tension arbitraire.

Pour augmenter $|p_c|$ lorsque $p_c<0$, on réduit le volume et la durée d'observation en gardant $V\tau>\ln 2/\Gamma_0$. Il n'y a pas de maximum fini dans ce modèle.

### Q10
#### Solution
Interprétation microscopique : la pression d'un gaz parfait résulte des **chocs des molécules sur les parois** — transfert de quantité de mouvement par unité de surface et de temps :

$$p = \frac{1}{3}\,\frac{N}{V}\,m\,\langle v^2\rangle = \frac{N k_B T}{V}$$

Pour un gaz parfait, p = NkB T/V > 0 dès que T > 0 : **la pression ne peut pas être négative**. Une pression négative exige des **interactions attractives** entre particules (cohésion), qui tirent le fluide vers l'intérieur.

### Q11
#### Solution
Van der Waals : (p + aN²/V²)(V − Nb) = NkB T, soit :

$$p = \frac{N k_B T}{V - Nb} - \frac{a N^2}{V^2}$$

À basse température, le terme attractif peut l'emporter. Posons $x=V/N>b$. La condition cherchée s'écrit

$$p<0 \quad\Longleftrightarrow\quad T<F(x),\qquad F(x)=\frac{a}{k_B}\frac{x-b}{x^2}.$$

Quand $x$ tend vers $b$ par valeurs supérieures, la pression tend au contraire vers $+\infty$ pour $T>0$. Pour trouver la plus haute température permettant une pression négative, on maximise $F$.

$$F'(x)=\frac{a}{k_B}\frac{2b-x}{x^3}.$$

La dérivée change de signe de $+$ à $-$ en $x=2b$. Ainsi,

$$\boxed{T^*=F(2b)=\frac{a}{4k_B b}}$$

En dessous de $T^*$, il existe une plage de volumes pour laquelle la pression est négative. À $T=T^*$, la pression s'annule en $x=2b$ sans devenir négative.

### Q12
#### Solution
Hydrostatique dans la sève, assimilée à un liquide au repos de masse volumique ρ : dp/dz = −ρg, avec p(0) = p0 aux racines, d'où :

$$p(z) = p_0 - \rho g z$$

La pression devient négative au-dessus de :

$$z^* = \frac{p_0}{\rho g} \simeq \frac{1{,}013\times10^{5}}{10^{3}\times 9{,}81} \simeq 10{,}3\ \mathrm{m}$$

Application numérique (sève assimilée à de l'eau) : **au-delà d'environ 10 m de hauteur, la pression de la sève est négative** — un état métastable (liquide en tension) rendu possible par la cohésion de l'eau, cohérent avec Q10–Q11.

## Partie 3 — Étude expérimentale des états métastables de l'hélium

### Q13
#### Solution
Au foyer, choisissons l'origine des temps telle que $p(t)=p_{\rm sat}+\delta p\sin(2\pi f t)$, avec $f=1\ \mathrm{MHz}$. Sur une période $T=1/f$, on obtient

```text
         p
         ↑
p_sat+δp ┆      ╭──●──╮
         │   ╭──╯     ╰──╮
   p_sat ●──╯─────────────╰─●──╮─────────────╭─●──→ t
         │                     ╰──╮       ╭──╯
p_sat−δp ┆                        ╰───●───╯
         0        T/4      T/2      3T/4       T
                            └── métastable ────┘
```

L'hélium est **métastable lorsque $p(t)<p_{\rm sat}$**, soit pour $(j+1/2)T<t<(j+1)T$ à chaque cycle $j$. La durée vaut donc $T/2=1/(2f)=0{,}5\ \mu\mathrm{s}$. L'émetteur hémisphérique a une grande ouverture. La diffraction donne un foyer de l'ordre de la longueur d'onde acoustique.

$$\delta x \simeq \frac{v}{f} = \frac{200}{10^{6}} = 2\times10^{-4}\ \mathrm{m} \simeq 200\ \mu\mathrm{m}$$

Si $\delta p>p_{\rm sat}$, le minimum $p_{\rm sat}-\delta p$ est **négatif**. Le liquide est alors en tension pendant une partie du cycle et reste liquide par hypothèse.

### Q14
#### Solution
Clausius–Mossotti : (n²−1)/(n²+2) = (4πα/3mHe) ρ. Avec n = 1 + ε, ε ≪ 1 : n² − 1 ≃ 2ε = 2(n−1) et n² + 2 ≃ 3, d'où :

$$\frac{n^2-1}{n^2+2} \simeq \frac{2(n-1)}{3} = \frac{4\pi\alpha}{3m_{He}}\,\rho$$

soit n − 1 = (2πα/mHe) ρ. En différentiant à α constant (δρ variation de masse volumique, δn variation d'indice) :

$$\delta n = \frac{2\pi\alpha}{m_{He}}\,\delta\rho$$

$$\boxed{\frac{\delta n}{n-1} = \frac{\delta\rho}{\rho}}$$

### Q15
#### Solution
L'interféromètre de Jamin fonctionne **à division d'amplitude** : la première lame sépare le faisceau incident en deux faisceaux par réflexions sur ses deux faces.

### Q16
#### Solution
Dans une lame d'épaisseur $e$ et d'indice $n_v$, le rayon réfracté sous l'angle $\theta_r$ tel que $\sin\theta_i=n_v\sin\theta_r$ ressort après réflexion sur la face arrière, parallèlement au rayon réfléchi sur la face avant. Les deux traversées du verre décalent le point d'émergence de $2e\tan\theta_r$ le long de la face avant. La projection de ce segment sur la normale aux rayons émergents donne

$$d = 2e\tan\theta_r\cos\theta_i$$

En utilisant sin θr = sin θi/nv et cos θr = √(nv² − sin²θi)/nv :

$$\boxed{d = \frac{e\sin 2\theta_i}{\sqrt{n_v^2 - \sin^2\theta_i}}}$$

### Q17
#### Solution
Pour comparer les phases dans un même plan perpendiculaire aux rayons émergents, on retranche du chemin optique dans le verre la distance parcourue dans l'air par le rayon réfléchi sur la face avant. Avec $\sin\theta_i=n_v\sin\theta_r$,

$$\Delta=\frac{2n_v e}{\cos\theta_r}-2e\tan\theta_r\sin\theta_i=2n_v e\cos\theta_r.$$

Le retard de phase dû à la propagation dans une lame vaut donc

$$\Phi(\theta_i) = \frac{2\pi}{\lambda}\,\Delta = \frac{4\pi e}{\lambda}\sqrt{n_v^2 - \sin^2\theta_i}$$

D'après la figure 4, le bras (1) effectue l'aller-retour dans la première lame et le bras (2) dans la seconde. Les deux faisceaux subissent les mêmes réflexions, dont les déphasages se compensent. En comptant le retard du bras (1) sur le bras (2), on a $\delta\varphi=\Phi(\theta_1)-\Phi(\theta_2)$ au repos. Les lames étant parallèles, $\theta_1=\theta_2$ et **$\delta\varphi=0$**.

### Q18
#### Solution
Notons $\delta\theta=\theta_1-\theta_2$ le petit écart orienté des incidences. Au premier ordre, $\delta(\delta\varphi)\simeq\Phi'(\theta_i)\,\delta\theta$. On calcule

$$\frac{d\Phi}{d\theta_i} = \frac{4\pi e}{\lambda}\cdot\frac{-\sin\theta_i\cos\theta_i}{\sqrt{n_v^2-\sin^2\theta_i}} = -\frac{2\pi d}{\lambda}$$

Avec la séparation $d$ de la Q16 et l'orientation choisie, il vient

$$\boxed{\delta(\delta\varphi) = -\frac{2\pi d}{\lambda}\,\delta\theta}$$

### Q19
#### Solution
Le faisceau (1), à la cote transverse x et à la hauteur z, traverse la région acoustique (rayon R, symétrie radiale autour de Oz) selon la direction y. La différence de phase entre les deux bras est l'intégrale des déphasages optiques le long du trajet :

$$\boxed{\delta\varphi(x,z) = \frac{2\pi}{\lambda}\int_{-\sqrt{R^2-x^2}}^{+\sqrt{R^2-x^2}} \delta n\!\left(\sqrt{x^2+y^2},\,z\right)\,dy}$$

Cette expression vaut pour $|x|\le R$. Pour $|x|>R$, aucun des deux rayons ne traverse le champ acoustique et $\delta\varphi=0$.

À un facteur $2\pi/\lambda$ près, on mesure la transformée d'Abel de $\delta n$. Son inversion donne $\delta n$. Pour appliquer (4), on conserve le petit écart à l'unité de l'indice au repos, négligeable pour le tracé des rayons. On peut aussi utiliser directement la Q14, qui donne $\delta\rho=m_{\mathrm{He}}\,\delta n/(2\pi\alpha)$.

### Q20
#### Solution
a) La diffraction donne l'ordre de grandeur $w_{\min}\sim\lambda/\theta_o$. Pour le rayon gaussien défini à $1/e^2$ de l'intensité maximale, la demi-ouverture vérifie $\theta_o\simeq\lambda/(\pi w_{\min})$. Avec cette convention,

$$w_{\min}\simeq\frac{\lambda}{\pi\theta_o}=\frac{10^{-6}}{\pi\times7\times10^{-2}}\ \mathrm{m}\simeq4{,}5\ \mu\mathrm{m}.$$

Ce rayon est très inférieur à $\delta x\simeq 200\ \mu\mathrm{m}$ (Q13). **La résolution spatiale est suffisante** pour étudier la région métastable.

b) Pour $w=3w_{\min}\simeq14\ \mu\mathrm{m}$, la longueur de Rayleigh vaut

$$z_R = \frac{\pi w^2}{\lambda} = \frac{9\pi w_{min}^2}{\lambda} \simeq \frac{9\lambda}{\pi\theta_o^2} \simeq 6\times10^{-4}\ \mathrm{m} \simeq 0{,}6\ \mathrm{mm}$$

La région centrée sur le foyer ne s'étend que jusqu'à $\delta x/2\simeq0{,}1\ \mathrm{mm}$ de part et d'autre, soit environ $z_R/6$. Le faisceau y est donc **quasi cylindrique**, de rayon voisin de $w$.

### Q21
#### Solution
a) Relations de dispersion : pour la lumière dans l'hélium (n ≃ 1) et pour le son de vitesse v :

$$k_i \simeq \frac{\omega_i}{c} \qquad (i = 1, 2)$$

$$\Omega_B = v\,q_B$$

b) Conservation de l'impulsion et de l'énergie lors de la collision photon 1 + phonon → photon 2 :

$$\vec k_1 + \vec q_B = \vec k_2$$

$$\omega_1 + \Omega_B = \omega_2$$

c) Comme $\Omega_B\ll\omega_1,\omega_2$, les **normes** sont presque égales, $k_1\simeq k_2\simeq k=\omega/c$. En revanche, l'angle entre les directions peut être grand. La conservation de l'impulsion donne

$$q_B^2=\lVert\vec k_2-\vec k_1\rVert^2=k_1^2+k_2^2-2k_1k_2\cos\theta\simeq4k^2\sin^2(\theta/2).$$

$$q_B \simeq 2k\sin\frac{\theta}{2}$$

$$\boxed{\Omega_B = v\,q_B = \frac{2\omega v}{c}\sin\frac{\theta}{2}}$$

avec ω ≃ ω1 ≃ ω2. Pour θ ≃ π/2 et λ ≃ 1 µm :

$$f_B = \frac{\Omega_B}{2\pi} = \frac{2v}{\lambda}\sin\frac{\pi}{4} \simeq \frac{2\times200\times0{,}707}{10^{-6}} \simeq 2{,}8\times10^{8}\ \mathrm{Hz} \simeq 280\ \mathrm{MHz}$$

Validité de l'hypothèse : ΩB/ω1 = fB λ/c ≈ (2,8×10⁸ × 10⁻⁶)/(3×10⁸) ≈ 10⁻⁶ ≪ 1 — **l'hypothèse ΩB ≪ ω1, ω2 est excellente**.

### Q22
#### Solution
Pour une onde en $e^{i(\Omega_B t-Qz)}$, la dérivation temporelle multiplie par $i\Omega_B$ et le laplacien par $-Q^2$. L'équation (7) sans forçage donne

$$-\Omega_B^2+i\Gamma'\Omega_B Q^2+v^2Q^2=0,$$

$$Q^2=\frac{\Omega_B^2}{v^2+i\Gamma'\Omega_B}.$$

Pour une propagation vers les $z$ croissants et $\Gamma'\Omega_B/v^2\ll1$, on développe la racine de partie réelle positive au premier ordre.

$$Q\simeq\frac{\Omega_B}{v}\left(1-i\frac{\Gamma'\Omega_B}{2v^2}\right).$$

On écrit $Q=a-ib$ avec, à cet ordre,

$$\boxed{\begin{aligned}
a&=\frac{\Omega_B}{v},\\
b&=\frac{\Gamma'\Omega_B^2}{2v^3}>0.
\end{aligned}}$$

Le facteur spatial $e^{-iQz}=e^{-iaz}e^{-bz}$ décrit bien une atténuation.

### Q23
#### Solution
La pression strictive $p_{st}=-\varepsilon_0\gamma_e E^2/2$ est négative pour $E\ne0$. C'est une contribution à la pression totale. La force volumique qui en résulte **attire le fluide vers les régions de champ intense**, où il tend à se comprimer.

$$\vec f = -\overrightarrow{\mathrm{grad}}\,p_{st} = \frac{\varepsilon_0\gamma_e}{2}\,\overrightarrow{\mathrm{grad}}\,(E^2)$$

### Q24
#### Solution
Pour une onde polarisée linéairement, sur une durée $\tau\gg 2\pi/\omega_1$, la moyenne du cosinus carré vaut $1/2$. On a donc $\langle\vec E\cdot\vec E\rangle=|\vec E_{1,0}|^2/2$. La pression strictive vaut

$$\boxed{p_{st} = -\frac{\varepsilon_0\gamma_e}{4}\,|E_{1,0}|^2}$$

### Q25
#### Solution
On développe le carré du champ total $\vec E=\vec E_1+\vec E_2$. Pour $2\pi/\omega_2\ll\tau\ll2\pi/|\Omega|$, les termes à $2\omega_1$, $2\omega_2$ et $\omega_1+\omega_2$ sont éliminés par la moyenne. Le **battement** à $\Omega=\omega_1-\omega_2$ subsiste.

$$\langle\vec E\cdot\vec E\rangle = \frac{1}{2}|E_{1,0}|^2 + \frac{1}{2}|E_{2,0}|^2 + \mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t - qz)}\right]$$

Avec $q=k_1+k_2$, posons $P(z)=\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}$ et $A(z)=(|\vec E_{1,0}|^2+|\vec E_{2,0}|^2)/2$. La force strictive s'obtient en dérivant la moyenne selon $z$ (Q23).

$$\vec f=\frac{\varepsilon_0\gamma_e}{2}\left\{A'(z)+\mathrm{Re}\!\left[(P'(z)-iqP(z))e^{i(\Omega t-qz)}\right]\right\}\vec e_z.$$

### Q26
#### Solution
En négligeant les variations des amplitudes sur la distance $1/q$, seule la dérivation de l'exponentielle intervient. Chaque dérivation selon $z$ apporte un facteur $-iq$.

$$\mathrm{div}\,\vec f = \frac{\varepsilon_0\gamma_e}{2}\,\frac{\partial^2}{\partial z^2}\,\mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t - qz)}\right]$$

$$\boxed{\mathrm{div}\,\vec f = -\frac{1}{2}\varepsilon_0\gamma_e\,q^2\,\mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t - qz)}\right]}$$

### Q27
#### Solution
Posons $\Gamma_B=q^2\Gamma'$ et $\Omega_B=qv$. Avec le second membre $+\operatorname{div}\vec f$ imprimé dans (7) et le résultat de Q26, l'amplitude complexe vérifie

$$(\Omega_B^2-\Omega^2+i\Gamma_B\Omega)\,\delta\rho
=-\frac{\varepsilon_0\gamma_e}{2}q^2 P.$$

On retrouve la forme (8), avec $P=\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}$,

$$\boxed{\delta\rho=\frac{\varepsilon_0\gamma_e}{2}\,\eta(q,\Omega)\,P}$$

$$\boxed{\eta_{(7)}(q,\Omega)=\frac{q^2}{\Omega^2-\Omega_B^2-i\Gamma_B\Omega}}$$

**Incompatibilité de signe dans le sujet.** Avec cette réponse, (10) donne l'opposé de (11), comme on le vérifie en Q28. Pour déterminer le signe du forçage, on écrit la conservation de la masse et l'équation d'Euler linéarisées, en laissant provisoirement de côté l'amortissement. En notant $\vec u$ la vitesse du fluide et $\rho_1$ la perturbation de masse volumique, on a

$$\partial_t\rho_1=-\rho_0\operatorname{div}\vec u,$$

$$\rho_0\partial_t\vec u=-v^2\vec\nabla\rho_1+\vec f.$$

En dérivant la première équation par rapport au temps et en utilisant la seconde, on trouve $\partial_t^2\rho_1-v^2\Delta\rho_1=-\operatorname{div}\vec f$. Pour la suite, on conserve l'amortissement de (7) et on corrige son second membre en $-\operatorname{div}\vec f$. La force de Q26 reste inchangée. On utilise donc

$$\boxed{\eta(q,\Omega)=-\eta_{(7)}(q,\Omega)=\frac{q^2}{\Omega_B^2-\Omega^2+i\Gamma_B\Omega}}$$

### Q28
#### Solution
L'équation (10) donne une dérivée selon $z$ de signe opposé à celle prise dans le sens de propagation de l'onde 2. En dérivant $I_2$ et en utilisant $P$ défini en Q25, on obtient

$$\begin{aligned}
\frac{dI_2}{dz}
&=\varepsilon_0 c\,\mathrm{Re}\!\left(\vec E_{2,0}^{\,*}\cdot\frac{d\vec E_{2,0}}{dz}\right)\\
&=\frac{\varepsilon_0\gamma_e\omega_2}{4\rho_0}\,\mathrm{Re}(iP\,\delta\rho^*).
\end{aligned}$$

Les polarisations étant identiques, $|P|^2=4I_1I_2/(\varepsilon_0^2c^2)$. En remplaçant $\delta\rho$ par (8) et en utilisant $\mathrm{Re}(i\eta^*)=\mathrm{Im}\,\eta$, il vient

$$\frac{dI_2}{dz}=\frac{\omega_2\gamma_e^2}{2\rho_0 c^2}\,I_1I_2\,\mathrm{Im}\,\eta.$$

Pour $\Omega>0$, $\mathrm{Im}\,\eta_{(7)}>0$, ce qui contredit (11). Avec le signe corrigé en Q27, on a au voisinage de $\Omega_B$, en posant $\Delta\Omega=\Omega-\Omega_B$,

$$\begin{aligned}
\mathrm{Im}\,\eta
&=-\frac{q^2\Gamma_B\Omega}{(\Omega^2-\Omega_B^2)^2+\Gamma_B^2\Omega^2}\\
&\simeq-\frac{q^2\Gamma_B\Omega_B}{4\Omega_B^2\Delta\Omega^2+\Gamma_B^2\Omega_B^2}.
\end{aligned}$$

On regroupe les facteurs positifs pris à résonance dans $g_\infty$ et on normalise le profil à son maximum.

$$\boxed{\frac{dI_2}{dz} = -g_\infty\,I_1 I_2\,\frac{(\Gamma_B/2)^2}{(\Gamma_B/2)^2 + \Delta\Omega^2}}$$

La largeur à mi-hauteur de ce profil de gain lorentzien est $\Gamma_B$ en pulsation.

### Q29
#### Solution
Si I1 ≫ I2, I1 reste constante et l'équation (11) s'intègre :

$$I_2(z) = I_2(0)\,\exp\!\left(-g_\infty I_1 L(\Delta\Omega)\,z\right)$$

$$L(\Delta\Omega) = \frac{(\Gamma_B/2)^2}{(\Gamma_B/2)^2 + \Delta\Omega^2}$$

L'onde 2 se propage vers les $z$ décroissants. Pour une cellule de longueur $\ell$, l'entrée est donc en $z=\ell$ et la sortie en $z=0$. À intensité incidente fixée,

$$\ln\!\left(\frac{I_2(0)}{I_2(\ell)}\right)=g_\infty I_1\ell\,L(\Delta\Omega).$$

**À résonance**, $L(0)=1$ et l'amplification est maximale. **Hors résonance**, pour $|\Delta\Omega|\gg\Gamma_B$, on a $L\simeq[\Gamma_B/(2\Delta\Omega)]^2\ll1$ et le gain devient négligeable.

Pour **mesurer $\Omega_B$**, on fixe $\omega_1$, on balaie $\omega_2$ et on ajuste une lorentzienne au logarithme du rapport des intensités de sortie et d'entrée. Sa largeur à mi-hauteur vaut $\Gamma_B$ et son centre donne $\Omega_B=\omega_1-\omega_{2,\max}$, où $\omega_{2,\max}$ maximise l'intensité de sortie.

### Q30
#### Solution
À résonance, une amplification de 1 % sur $\ell=10\ \mu\mathrm{m}$ impose $g_\infty I_1\ell=\ln(1{,}01)\simeq0{,}01$. Ainsi,

$$I_1=\frac{\ln(1{,}01)}{g_\infty\ell}\simeq\frac{0{,}01}{10^{-9}\times10^{-5}}\simeq10^{12}\ \mathrm{W\,m^{-2}}.$$

Cette intensité de **$10^8\ \mathrm{W\,cm^{-2}}$** est très élevée. À titre d'ordre de grandeur, sur une section de rayon $10\ \mu\mathrm{m}$, elle correspond à une puissance de quelques centaines de watts. Un laser pulsé permet d'atteindre cette puissance de crête en limitant la puissance moyenne.

### Q31
#### Solution
On synchronise l'impulsion avec le minimum de pression. Elle doit tenir dans la demi-période de dépression (Q13), soit $\tau_l\lesssim1/(2f)=0{,}5\ \mu\mathrm{s}$. Pour sonder une densité presque constante, on choisit une durée nettement plus courte.

La relation de Fourier donne une largeur spectrale minimale de l'ordre de $1/\tau_l$ en fréquence. La **résolution spectrale** est donc au mieux de l'ordre de $2\ \mathrm{MHz}$ pour une impulsion de $0{,}5\ \mu\mathrm{s}$. Une impulsion de $10\ \mathrm{ns}$ pour mieux figer l'état porte cette largeur à environ $100\ \mathrm{MHz}$.

### Q32
#### Solution
La mesure de fB(ρ) à angle de diffusion θ fixé donne la vitesse du son dans l'hélium à la masse volumique ρ, d'après Q21c :

$$v(\rho) = \frac{\lambda\,f_B(\rho)}{2\sin(\theta/2)}$$

La compressibilité isentropique est $\chi_S=(1/\rho)(\partial\rho/\partial p)_S$. Comme $v^2=1/(\rho\chi_S)$, l'inversion de la dérivée donne

$$\left(\frac{\partial p}{\partial\rho}\right)_S=v(\rho)^2.$$

On intègre le long de l'isentrope passant par $(\rho_{\rm sat},p_{\rm sat})$. À angle de diffusion fixé, on obtient

$$p(\rho)=p_{\rm sat}+\left(\frac{\lambda}{2\sin(\theta/2)}\right)^2\int_{\rho_{\rm sat}}^\rho f_B(\rho')^2\,d\rho'.$$

Dans le montage à deux faisceaux opposés de la Q25, $\theta=\pi$. La mesure de $f_B$ en fonction de la masse volumique déterminée par interférométrie donne donc

$$\boxed{p(\rho)=p_{\rm sat}+\frac{\lambda^2}{4}\int_{\rho_{\rm sat}}^\rho f_B(\rho')^2\,d\rho'}$$

## Bilan

- **Partie 1** : premier principe à pression constante (dT/dt = Pth/(m cp(T))) → ralentissement au pic λ ; transition λ continue à Tλ ≃ 2,17 K (pas de chaleur latente, pas de saut de ρ) ; écoulement parfait (Euler, Bernoulli sous ses hypothèses) ; critère quantique Λ ∼ a avec $\Lambda\simeq h/\sqrt{6m_{\mathrm{He}}k_BT}\propto T^{-1/2}$, effets quantiques vers $6\ \mathrm K$ (a ≃ 0,36 nm).
- **Nucléation (Q5–Q8).** Le rayon critique $r_c=2\gamma/(p_{\rm sat}-p)$ fixe la barrière $\Delta E^*=16\pi\gamma^3/[3(p_{\rm sat}-p)^2]$. La loi d'Arrhenius $\Gamma=\Gamma_0\exp[-\Delta E^*/(k_BT)]$ donne $\Sigma(t)=1-\exp(-\Gamma Vt)$.
- **Pression de cavitation (Q9).** Dans ce modèle, $p_c\to-\infty$ quand $T\to0$. Pour augmenter la tension atteinte, réduire $V\tau$ en gardant $\Gamma_0V\tau>\ln 2$.
- **Pressions négatives (Q10–Q12).** Les attractions du modèle de van der Waals permettent $p<0$ pour certains volumes lorsque $T<T^*=a/(4k_B b)$. La sève est en tension au-dessus de $z^*=p_0/(\rho g)\simeq10\ \mathrm{m}$.
- **Partie 3** : onde acoustique 1 MHz ⇒ état métastable de durée 0,5 µs dans un foyer de δx ≃ v/f ≈ 200 µm ; Clausius–Mossotti linéarisée δn/(n−1) = δρ/ρ ; interféromètre de Jamin (division d'amplitude, d = e sin2θi/√(nv²−sin²θi), déphasage par lame Φ = (4πe/λ)√(nv²−sin²θi), δφ = (2π/λ)∫δn dl) ; faisceau gaussien : $w_{\min}\simeq\lambda/(\pi\theta_o)\simeq4{,}5\ \mu\mathrm{m}$, $z_R\simeq0{,}6\ \mathrm{mm}$ pour $w=3w_{\min}$.
- **Diffusion Brillouin (Q21–Q22).** Pour $k_1\simeq k_2$, on trouve $\Omega_B\simeq (2\omega v/c)\sin(\theta/2)$, soit $f_B\simeq280\ \mathrm{MHz}$ à angle droit. L'amortissement donne $Q\simeq\Omega_B/v-i\Gamma'\Omega_B^2/(2v^3)$.
- **Électrostriction (Q23–Q29).** Le battement impose $\operatorname{div}\vec f=-(\varepsilon_0\gamma_e q^2/2)\,\mathrm{Re}[P\,e^{i(\Omega t-qz)}]$. Avec le signe du forçage corrigé en Q27, $\eta=q^2/(\Omega_B^2-\Omega^2+i\Gamma_B\Omega)$. La partie imaginaire donne le profil lorentzien du gain logarithmique.
- **Mesure (Q30–Q32).** Il faut $I_1\sim10^{12}\ \mathrm{W\,m^{-2}}$ pour 1 % de gain sur $10\ \mu\mathrm{m}$. La durée $\tau_l\lesssim0{,}5\ \mu\mathrm{s}$ limite la résolution spectrale à l'échelle de $1/\tau_l$. En rétrodiffusion, l'isentrope s'obtient par $p(\rho)=p_{\rm sat}+(\lambda^2/4)\int_{\rho_{\rm sat}}^\rho f_B(u)^2\,du$.
