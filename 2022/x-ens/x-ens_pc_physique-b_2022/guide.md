# X-ENS PC — Physique B 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a8433b09c41bee9ad09fe084a467453a5caf791#diff-cbd10b7fa704ab84b70c2ebda1ad506d095fc5c5ad89fb67589b598fdcaabc15) |

## Présentation du sujet

Épreuve de Physique B (code XEULS) du concours X-ENS, filière PC, session 2022 (mercredi 27 avril 2022, 08h00–12h00, 4 h, **calculatrices non autorisées**). Le sujet, « Étude de l'hélium superfluide métastable », comporte **32 questions** en trois parties largement indépendantes :

- **Partie 1 — L'hélium liquide à basse température (Q1–Q4)** : premier principe, transition λ, diagramme de phase, écoulement parfait, critère quantique (longueur d'onde de de Broglie) ;
- **Partie 2 — États métastables de l'hélium liquide (Q5–Q12)** : nucléation d'une bulle et barrière d'énergie, probabilité et pression de cavitation (2.1) ; équation de van der Waals, pressions négatives et sève des arbres (2.2) ;
- **Partie 3 — Étude expérimentale des états métastables (Q13–Q32)** : onde acoustique focalisée (Q13), interférométrie de Jamin et mesure de ρ (3.1, Q14–Q19), diffusion Brillouin stimulée et mesure de la vitesse du son (3.2, Q20–Q32), remontée à l'équation d'état p(ρ).

**Difficulté et gestion du temps** : 4 h pour 32 questions, avec des questions courtes (Q6, Q10, Q15) et des enchaînements de calcul (Q16–Q19, Q25–Q28). Les questions à ne pas manquer : Q1–Q3 (cours direct), Q5–Q6 (nucléation classique), Q8–Q9 (loi exponentielle), Q11–Q12 (van der Waals, hydrostatique), Q14, Q16–Q17 (optique géométrique), Q21 (conservation impulsion–énergie), Q27–Q29 (réponse forcée et gain lorentzien), Q32 (intégration finale). Dans la partie 3.2 (Q20–Q32), les calculs des Q22 à Q28 demandent de bien distinguer les notations $\Omega_B$, $\Gamma_B$, $q$ et $\Delta\Omega$.

## Partie 1 — L'hélium liquide à basse température

**Rappel de cours.** À pression constante, lorsque seules les forces de pression travaillent, la chaleur reçue est la variation d'enthalpie. À la transition λ, on observe un pic de $c_p$ sans chaleur latente ni discontinuité de $\rho$. En mécanique des fluides, on utilisera l'équation d'Euler pour l'écoulement parfait. La relation de de Broglie est $\Lambda=h/p$.

### Q1
> [!INDICATION]
> Appliquer le premier principe à pression constante : quelle est la chaleur échangée par une masse m de liquide dont la température varie de dT ?

> [!INDICATION]
> La puissance de refroidissement Pth < 0 est constante : écrire le bilan thermique, puis discuter le signe et la valeur de la pente de T(t) selon cp(T).

#### Solution
Le premier principe à pression constante donne $\delta Q=dH=m\,c_p(T)\,dT$ pour le liquide soumis au seul travail de pression. Comme $\delta Q=P_{th}\,dt$, on en déduit

$$\boxed{\frac{dT}{dt} = \frac{P_{th}}{m\,c_p(T)} < 0}$$

La température décroît d'autant plus vite que $c_p$ est faible. La figure 1(a), donnée à saturation, sert de guide qualitatif pour l'isobare. Dans la plage représentée, la descente s'accélère de 4 K jusqu'au minimum de $c_p$ vers 2,6 K, puis ralentit fortement au voisinage de $T_\lambda\simeq 2{,}17\ \mathrm K$. **Il n'y a pas de palier**, car la transition se fait sans chaleur latente. En dessous de $T_\lambda$, la pente s'accentue à nouveau, très nettement vers 1 K.

> [!METHODE]
> À pression constante, partir de l'enthalpie. Pour une seule phase, sa variation avec la température fait intervenir $c_p$. Lors d'un changement d'état avec chaleur latente, l'enthalpie peut aussi varier à température constante.

### Q2
> [!INDICATION]
> Quels sont les trois domaines et les trois courbes de coexistence du diagramme (p, T) d'un corps pur ? Où se termine la courbe de vaporisation ?

> [!INDICATION]
> Pour l'hélium, comparer avec la figure 2 : quelle courbe manque par rapport à un corps pur usuel, et pourquoi (quelle condition faut-il pour solidifier l'hélium) ?

> [!INDICATION]
> Le long de la ligne liquide–gaz, quel phénomène se produit à Tλ ≃ 2,17 K, et quelles en sont les conséquences sur cp et ρ (texte et figure 1) ?

#### Solution
Diagramme (p, T) typique d'un corps pur : courbes de sublimation, de fusion (quasi verticale) et de vaporisation issues du **point triple** ; la courbe de vaporisation s'arrête au **point critique C** ; domaines solide, liquide, gaz.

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

Pour l'hélium (figure 2), la phase solide n'existant qu'au-dessus d'environ 25 bar, il n'y a pas de point triple solide–liquide–gaz à basse pression : la ligne liquide–gaz descend jusqu'à T → 0. À **Tλ ≃ 2,17 K** se produit la **transition λ** : passage continu He-I → He-II (superfluide), **sans chaleur latente et sans discontinuité de ρ** (figure 1(b)), avec un pic de cp (figure 1(a)).

### Q3
> [!INDICATION]
> Quelles sont les conséquences de l'absence de forces visqueuses sur la dissipation et sur la vitesse au contact d'une paroi ? Sous quelles hypothèses peut-on appliquer la relation de Bernoulli ?

#### Solution
Dans un écoulement parfait, on néglige les effets de la viscosité et de la conduction thermique. Il n'y a **pas de dissipation visqueuse**. Sans choc ni apport de chaleur, chaque particule de fluide évolue de façon isentropique. À une paroi fixe imperméable, la vitesse normale est nulle et le glissement tangentiel est possible.

La dynamique est décrite par l'équation d'Euler. Pour un écoulement parfait, stationnaire, incompressible et homogène dans un champ de pesanteur uniforme, la relation de Bernoulli s'applique le long d'une ligne de courant dans un référentiel galiléen.

### Q4
> [!INDICATION]
> La distance interatomique a est telle qu'un atome occupe un volume a³ : exprimer a en fonction de mHe et ρ, puis calculer avec ρ ≃ 145 kg/m³ (lu sur la figure 1(b)).

> [!INDICATION]
> Relier l'impulsion à l'énergie cinétique, puis utiliser l'estimation $E_c\sim 3k_BT$ donnée dans l'énoncé. Comment $\Lambda$ varie-t-elle avec $T$ ?

> [!INDICATION]
> Le fluide est quantique quand Λ ∼ a : en déduire l'ordre de grandeur de la température, et rapprocher ce résultat du fait que l'hélium reste liquide à basse pression jusqu'à 0 K et devient superfluide à 2,17 K.

#### Solution
$$a \simeq \left(\frac{m_{He}}{\rho}\right)^{1/3} \simeq \left(\frac{7\times10^{-27}}{145}\right)^{1/3} \simeq 3{,}6\times10^{-10}\ \mathrm{m}$$

Avec $\Lambda=h/p$, $E_c=p^2/(2m_{\mathrm{He}})$ et l'estimation $E_c\sim 3k_BT$ du sujet, on obtient

$$\Lambda = \frac{h}{\sqrt{2\,m_{He}\,E_c}} \simeq \frac{h}{\sqrt{6\,m_{He}\,k_B\,T}}$$

Ainsi, $\boxed{\Lambda\propto T^{-1/2}}$.

Le critère $\Lambda\sim a$ donne une température de **quelques kelvins**.

$$T \sim \frac{h^2}{6\,m_{He}\,k_B\,a^2} \simeq 6\ \mathrm{K}$$

Cette échelle est du même ordre de grandeur que $T_\lambda$. Le recouvrement des ondes de matière rend les effets quantiques importants à ces températures. Ce critère seul ne prédit pas la valeur de $T_\lambda$.

> [!PIEGE]
> Pour obtenir un volume par atome, diviser la masse d'un atome par la masse volumique. On a donc $a=(m_{\mathrm{He}}/\rho)^{1/3}$.

## Partie 2 — États métastables de l'hélium liquide

**Rappel de cours.** Nucléation homogène : l'énergie de formation d'une bulle de rayon r comporte un terme de volume (p − psat)(4/3)πr³ et un terme de surface 4πγr² ; la barrière d'activation commande une loi d'Arrhenius. Probabilité d'un événement rare par unité de volume et de temps : Γ. Équation d'état de van der Waals : (p + aN²/V²)(V − Nb) = NkB T ; le terme attractif −aN²/V² peut rendre p négative. Hydrostatique : dp/dz = −ρg.

### Q5
> [!INDICATION]
> Que représente $4\pi r^2$ dans la géométrie d'une bulle ? Quelle unité doit avoir $\gamma$ pour que le produit soit une énergie ?

> [!INDICATION]
> Étudier le signe de dΔE/dr : montrer que ΔE passe par un maximum en un rayon rc, l'exprimer, et évaluer ΔE en ce point.

> [!INDICATION]
> Quelle énergie minimale faut-il fournir pour qu'une bulle dépasse le rayon critique et croisse spontanément ?

#### Solution
Le terme 4πγr² est le **coût énergétique de création de l'interface liquide–gaz** (aire 4πr², tension superficielle γ). Avec p − psat < 0, ΔE(r) = (4/3)πr³(p−psat) + 4πγr² passe par un maximum en dΔE/dr = 0 :

$$4\pi r^2(p-p_{sat}) + 8\pi\gamma r = 0$$

$$\boxed{r_c = \frac{2\gamma}{p_{sat}-p}}$$

$$\boxed{\Delta E^* = \Delta E(r_c) = \frac{16\pi\gamma^3}{3(p_{sat}-p)^2}}$$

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

**Il faut franchir la barrière $\Delta E^*$ pour provoquer la cavitation.** En dessous de $r_c$, une bulle se résorbe. Au-delà, elle croît spontanément.

> [!METHODE]
> Barrière de nucléation = maximum de l'énergie de formation d'un germe : dériver, trouver le rayon critique, réinjecter.

### Q6
> [!INDICATION]
> La cavitation est un franchissement de barrière activé thermiquement : proposer une loi d'Arrhenius en $\Delta E^*$ et kB T, avec un préfacteur Γ0 de la dimension de Γ.

#### Solution
Le facteur de Boltzmann associé à l'énergie $\Delta E^*$ donne, pour une activation thermique,

$$\boxed{\Gamma = \Gamma_0\exp\!\left(-\frac{\Delta E^*}{k_B T}\right)}$$

### Q7
> [!INDICATION]
> Quel rôle joue une impureté (ou une paroi) dans la nucléation d'une bulle : la barrière $\Delta E^*$ est-elle augmentée ou diminuée ?

> [!INDICATION]
> À quelques kelvins, que deviennent les impuretés présentes dans l'hélium liquide ? Pourquoi la métastabilité y est-elle alors particulièrement robuste ?

#### Solution
Les impuretés abaissent $\Delta E^*$ (nucléation hétérogène sur les défauts), facilitant la cavitation. À basse température, les impuretés de l'hélium sont **gelées sur les parois ou sédimentées** : le liquide est extrêmement pur, la barrière reste élevée, les états métastables sont très robustes — d'où l'intérêt de l'hélium basse température pour étudier la métastabilité (pressions fortement négatives accessibles).

### Q8
> [!INDICATION]
> Pour que la première bulle apparaisse entre $t$ et $t+dt$, dans quel état le liquide doit-il se trouver à l'instant $t$ ? Utiliser une probabilité conditionnelle.

> [!INDICATION]
> En passant à la limite dt → 0, quelle équation différentielle obtient-on ? Quelle est la solution avec Σ(0) = 0 ?

#### Solution
À pression et température fixes, si le liquide est encore métastable à $t$, la probabilité de cavitation pendant $dt$ vaut $\Gamma V\,dt$ au premier ordre. On multiplie par la probabilité de survie $1-\Sigma(t)$, ce qui donne

$$\Sigma(t+dt)-\Sigma(t) = (1-\Sigma(t))\,\Gamma V\,dt+o(dt)$$

$$\frac{d\Sigma}{dt} = \Gamma V(1-\Sigma)$$

Avec $\Sigma(0)=0$, la probabilité de survie décroît exponentiellement, d'où

$$\boxed{\Sigma(t) = 1 - e^{-\Gamma V t}}$$

### Q9
> [!INDICATION]
> Σ(τ) = 1/2 se traduit par une condition sur ΓVτ ; y faire entrer l'expression de Γ (Q6) et celle de $\Delta E^*$ (Q5).

> [!INDICATION]
> Isoler pc : quelle racine carrée apparaît ? Que devient-elle quand T → 0 (kB T au dénominateur) ? Quel est le signe de pc à basse température ?

> [!INDICATION]
> Pour maximiser |pc| avec pc < 0, faut-il augmenter ou diminuer V et τ (regarder l'argument du logarithme) ?

#### Solution
La condition $\Sigma(\tau)=1/2$ donne $\Gamma V\tau=\ln 2$. En prenant le logarithme de la loi de la Q6, on trouve $\Delta E^*=k_BT\ln(\Gamma_0V\tau/\ln 2)$. On remplace alors $\Delta E^*$ par sa valeur à la pression $p_c$ (Q5).

$$\boxed{p_c = p_{sat} - \sqrt{\frac{16\pi\gamma^3}{3\,k_B T\,\ln\!\left(\dfrac{\Gamma_0 V\tau}{\ln 2}\right)}}}$$

Une solution finie existe seulement si $\Gamma_0V\tau>\ln 2$, puisque $\Gamma<\Gamma_0$ pour toute barrière strictement positive. On retient la racine telle que $p_c<p_{\rm sat}$.

À $\gamma$ et $\Gamma_0 V\tau$ fixés, le modèle d'activation thermique prévoit **$p_c<0$ à basse température** et $p_c\to-\infty$ quand $T\to0$. Cette limite formelle ne prouve pas que le liquide puisse supporter une tension arbitraire.

Pour augmenter $|p_c|$ lorsque $p_c<0$, on réduit le volume et la durée d'observation en gardant $V\tau>\ln 2/\Gamma_0$. Il n'y a pas de maximum fini dans ce modèle.

> [!PIEGE]
> Ne pas confondre le signe : pc = psat − (terme positif). C'est bien une pression négative quand le terme soustrait dépasse psat.

### Q10
> [!INDICATION]
> D'où vient microscopiquement la pression d'un gaz : que transfèrent les molécules aux parois ? En déduire p en fonction de N, kB, T, V.

> [!INDICATION]
> Cette expression peut-elle être négative ? Quelles interactions faut-il pour qu'une pression négative soit possible ?

#### Solution
La pression résulte des **chocs des molécules sur les parois** (transfert de quantité de mouvement par unité de surface et de temps) :

$$p = \frac{1}{3}\frac{N}{V}m\langle v^2\rangle = \frac{Nk_BT}{V} > 0$$

Un gaz parfait ne peut pas avoir de pression négative ; il faut des **interactions attractives** (cohésion) entre particules.

### Q11
> [!INDICATION]
> Réécrire van der Waals sous la forme p = NkB T/(V−Nb) − aN²/V² : quel terme peut rendre p négative, et à quelles conditions de densité et de température ?

> [!INDICATION]
> Poser $x=V/N>b$ et isoler $T$ dans l'inégalité $p(x)<0$. Quelle borne supérieure sur la température obtient-on pour ce volume par particule ?

> [!INDICATION]
> Chercher le maximum de cette borne lorsque $x$ varie. Quel est le signe de sa dérivée de part et d'autre du maximum ?

#### Solution
$$p = \frac{Nk_BT}{V-Nb} - \frac{aN^2}{V^2}$$

À basse température, le terme attractif peut l'emporter. Posons $x=V/N>b$. La condition cherchée s'écrit

$$p<0 \quad\Longleftrightarrow\quad T<F(x),\qquad F(x)=\frac{a}{k_B}\frac{x-b}{x^2}.$$

Quand $x$ tend vers $b$ par valeurs supérieures, la pression tend au contraire vers $+\infty$ pour $T>0$. Pour trouver la plus haute température permettant une pression négative, on maximise $F$.

$$F'(x)=\frac{a}{k_B}\frac{2b-x}{x^3}.$$

La dérivée change de signe de $+$ à $-$ en $x=2b$. Ainsi,

$$\boxed{T^*=F(2b)=\frac{a}{4k_B b}}$$

Il existe donc des volumes donnant $p<0$ exactement pour $T<T^*$. À la limite $T=T^*$, la pression ne fait que s'annuler en $x=2b$.

### Q12
> [!INDICATION]
> Écrire la loi de l'hydrostatique dans la sève (fluide au repos) avec p(0) = p0 : quelle est la pression à l'altitude z ?

> [!INDICATION]
> Annuler p(z) : au-delà de quelle altitude $z^*$ la pression est-elle négative ? Application numérique avec de l'eau.

#### Solution
L'équation de l'hydrostatique $dp/dz=-\rho g$ s'intègre à masse volumique constante avec $p(0)=p_0$ aux racines.

$$p(z) = p_0 - \rho g z$$

$$z^* = \frac{p_0}{\rho g} \simeq \frac{1{,}013\times10^5}{10^3\times9{,}81} \simeq 10{,}3\ \mathrm{m}$$

Au-delà d'**environ 10 m**, la sève est à pression négative — un état métastable possible grâce à la cohésion de l'eau (Q10–Q11).

## Partie 3 — Étude expérimentale des états métastables de l'hélium

**Rappel de cours (3.1).** Relation de Clausius–Mossotti liant indice et masse volumique. Interférométrie : un interféromètre à division d'amplitude sépare un faisceau en deux par réflexion/transmission ; la différence de marche entre deux rayons issus d'une lame d'épaisseur e et d'indice nv se calcule avec la loi de Descartes. La phase accumulée le long d'un trajet vaut (2π/λ)∫ n dl.

**Rappel de cours (3.2).** La diffraction lie la divergence d'un faisceau gaussien à son rayon minimal. La longueur de Rayleigh est $z_R=\pi w^2/\lambda$ pour un rayon $w$ à $1/e^2$ de l'intensité maximale. La collision photon–phonon conserve l'impulsion et l'énergie totales. Le battement de deux ondes lumineuses module la pression strictive et force une onde acoustique. Pour le son, $v^2=1/(\rho\chi_S)$ avec $\chi_S=(1/\rho)(\partial\rho/\partial p)_S$.

### Q13
> [!INDICATION]
> Autour de quelle pression oscille la sinusoïde ? Repérer sur une période les instants où le liquide est en dépression.

> [!INDICATION]
> Quelle longueur fixe l'ordre de grandeur de la taille du foyer pour la grande ouverture de la figure 3 ? Utiliser $v\simeq200\ \mathrm{m\,s^{-1}}$.

> [!INDICATION]
> Si $\delta p>p_{\rm sat}$, quel est le signe du minimum de $p(t)$ ? Tenir compte de l'hypothèse sur l'état du fluide.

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

$$\delta x \simeq \frac{v}{f} = \frac{200}{10^6} = 2\times10^{-4}\ \mathrm{m} \simeq 200\ \mu\mathrm{m}$$

Si $\delta p>p_{\rm sat}$, le minimum $p_{\rm sat}-\delta p$ est **négatif**. Le liquide est alors en tension pendant une partie du cycle et reste liquide par hypothèse.

### Q14
> [!INDICATION]
> Poser n = 1 + ε avec ε ≪ 1 : que valent n²−1 et n²+2 à l'ordre utile dans Clausius–Mossotti ?

> [!INDICATION]
> En déduire n − 1 proportionnel à ρ, puis différentier pour relier δn et δρ.

#### Solution
Avec n = 1 + ε, ε ≪ 1 : n²−1 ≃ 2(n−1) et n²+2 ≃ 3, donc (n²−1)/(n²+2) ≃ 2(n−1)/3 = (4πα/3mHe)ρ, soit n−1 = (2πα/mHe)ρ. En différentiant :

$$\delta n = \frac{2\pi\alpha}{m_{He}}\delta\rho$$

$$\boxed{\frac{\delta n}{n-1} = \frac{\delta\rho}{\rho}}$$

### Q15
> [!INDICATION]
> Suivre un seul rayon incident sur la première lame. Contribue-t-il à un seul bras ou aux deux ?

#### Solution
**Division d'amplitude** : la première lame réfléchit une partie du faisceau sur chaque face, créant deux faisceaux parallèles.

### Q16
> [!INDICATION]
> Dans une lame d'épaisseur e, deux rayons émergents parallèles à l'angle θi : exprimer leur séparation latérale d en fonction de e, de l'angle réfracté θr et de θi (géométrie : réflexion en face arrière).

> [!INDICATION]
> Utiliser la loi de Snell–Descartes sin θi = nv sin θr pour éliminer θr et faire apparaître sin 2θi et √(nv²−sin²θi).

#### Solution
Les deux traversées du verre décalent le point d'émergence de $2e\tan\theta_r$ le long de la face avant. La projection de ce segment sur la normale aux rayons émergents donne

$$d = 2e\tan\theta_r\cos\theta_i$$

La loi de Snell–Descartes donne $\sin\theta_r=\sin\theta_i/n_v$, donc $\cos\theta_r=\sqrt{n_v^2-\sin^2\theta_i}/n_v$. En substituant, on trouve

$$\boxed{d = \frac{e\sin2\theta_i}{\sqrt{n_v^2-\sin^2\theta_i}}}$$

### Q17
> [!INDICATION]
> Quelle différence de marche une lame introduit-elle entre le rayon réfléchi en face avant et celui réfléchi en face arrière ? (Aller-retour dans la lame, corrigé du trajet dans l'air.)

> [!INDICATION]
> En déduire le déphasage Φ(θi) de chaque lame. Avec deux lames identiques et parallèles et n = 1 dans les deux bras, que vaut le déphasage total δφ en l'absence d'onde sonore ?

#### Solution
Pour comparer les phases dans un même plan perpendiculaire aux rayons émergents, on retranche du chemin optique dans le verre la distance parcourue dans l'air par le rayon réfléchi sur la face avant. Avec $\sin\theta_i=n_v\sin\theta_r$,

$$\Delta=\frac{2n_v e}{\cos\theta_r}-2e\tan\theta_r\sin\theta_i=2n_v e\cos\theta_r.$$

Le retard de phase dû à la propagation dans une lame vaut donc

$$\Phi(\theta_i) = \frac{2\pi}{\lambda}\Delta = \frac{4\pi e}{\lambda}\sqrt{n_v^2-\sin^2\theta_i}$$

D'après la figure 4, le bras (1) effectue l'aller-retour dans la première lame et le bras (2) dans la seconde. Les deux faisceaux subissent les mêmes réflexions, dont les déphasages se compensent. En comptant le retard du bras (1) sur le bras (2), on a $\delta\varphi=\Phi(\theta_1)-\Phi(\theta_2)$ au repos. Les lames étant parallèles, $\theta_1=\theta_2$ et **$\delta\varphi=0$**.

### Q18
> [!INDICATION]
> Comment varie le retard d'une lame avec l'angle d'incidence ? Relier la dérivée de $\Phi$ à la séparation obtenue en Q16.

#### Solution
Avec $\delta\theta=\theta_1-\theta_2$, on développe $\Phi(\theta_1)-\Phi(\theta_2)$ au premier ordre autour de l'incidence commune $\theta_i$.

$$\frac{d\Phi}{d\theta_i} = \frac{4\pi e}{\lambda}\cdot\frac{-\sin\theta_i\cos\theta_i}{\sqrt{n_v^2-\sin^2\theta_i}} = -\frac{2\pi d}{\lambda}$$

$$\boxed{\delta(\delta\varphi) = -\frac{2\pi d}{\lambda}\delta\theta}$$

Le signe s'inverse si l'on choisit l'orientation opposée pour $\delta\theta$.

### Q19
> [!INDICATION]
> Comparer les chemins optiques des deux bras à $x$ et $z$ fixés. Quelle coordonnée varie le long du faisceau (1) ?

> [!INDICATION]
> Déterminer les extrémités de la corde de la figure 5 à partir de $r^2=x^2+y^2$. Quand le faisceau reste-t-il en dehors du champ acoustique ?

#### Solution
Seul le bras (1) subit une variation d'indice. L'excès de chemin optique est l'intégrale de $\delta n$ selon $y$ entre les deux intersections avec le cercle de rayon $R$. Pour $|x|\le R$, le retard vaut

$$\boxed{\delta\varphi(x,z) = \frac{2\pi}{\lambda}\int_{-\sqrt{R^2-x^2}}^{+\sqrt{R^2-x^2}}\delta n\!\left(\sqrt{x^2+y^2},z\right)dy}$$

Pour $|x|>R$, aucun des deux rayons ne traverse le champ acoustique et $\delta\varphi=0$.

À un facteur $2\pi/\lambda$ près, on mesure la transformée d'Abel de $\delta n$. Son inversion donne $\delta n$. Pour appliquer (4), on conserve le petit écart à l'unité de l'indice au repos, négligeable pour le tracé des rayons. On peut aussi utiliser directement la Q14, qui donne $\delta\rho=m_{\mathrm{He}}\,\delta n/(2\pi\alpha)$.

### Q20
> [!INDICATION]
> a) Pour un faisceau gaussien de demi-ouverture θo, quel est le rayon minimal au foyer (diffraction) ? Calculer avec λ = 1 µm et θo = 7×10⁻² rad, et comparer à la taille δx de la région métastable (Q13).

> [!INDICATION]
> b) Si le rayon minimal triple à longueur d'onde fixée, comment varie la longueur de Rayleigh ? La comparer à $\delta x$ pour décrire le faisceau dans la région métastable.

#### Solution
a) La diffraction donne l'ordre de grandeur $w_{\min}\sim\lambda/\theta_o$. Pour le rayon gaussien défini à $1/e^2$ de l'intensité maximale, la demi-ouverture vérifie $\theta_o\simeq\lambda/(\pi w_{\min})$. Avec cette convention,

$$w_{\min}\simeq\frac{\lambda}{\pi\theta_o}=\frac{10^{-6}}{\pi\times7\times10^{-2}}\ \mathrm{m}\simeq4{,}5\ \mu\mathrm{m}.$$

Ce rayon est très inférieur à $\delta x\simeq 200\ \mu\mathrm{m}$ (Q13). **La résolution spatiale est suffisante** pour étudier la région métastable.

b) Pour $w=3w_{\min}\simeq14\ \mu\mathrm{m}$, la longueur de Rayleigh vaut

$$z_R = \frac{\pi w^2}{\lambda} = \frac{9\pi w_{min}^2}{\lambda} \simeq \frac{9\lambda}{\pi\theta_o^2} \simeq 6\times10^{-4}\ \mathrm{m} \simeq 0{,}6\ \mathrm{mm}$$

La région centrée sur le foyer ne s'étend que jusqu'à $\delta x/2\simeq0{,}1\ \mathrm{mm}$ de part et d'autre, soit environ $z_R/6$. Le faisceau y est donc **quasi cylindrique**, de rayon voisin de $w$.

### Q21
> [!INDICATION]
> a) Quelles relations de dispersion pour la lumière (indice n ≃ 1) et pour le son (vitesse v) ?

> [!INDICATION]
> b) Collision photon 1 + phonon → photon 2 : écrire la conservation de l'impulsion (vecteurs d'onde) et de l'énergie (pulsations).

> [!INDICATION]
> c) Quelle approximation peut-on faire sur les normes des vecteurs d'onde optiques ? Calculer le carré de la norme de leur différence à l'aide de l'angle de diffusion, puis vérifier l'approximation numériquement.

#### Solution
a) Lumière : ki ≃ ωi/c (i = 1, 2) ; son : ΩB = v qB.

b) En divisant par $\hbar$ les égalités de conservation de l'impulsion et de l'énergie, on obtient $\vec k_1+\vec q_B=\vec k_2$ et $\omega_1+\Omega_B=\omega_2$.

c) Comme $\Omega_B\ll\omega_1,\omega_2$, les **normes** sont presque égales, $k_1\simeq k_2\simeq k=\omega/c$. En revanche, l'angle entre les directions peut être grand. La conservation de l'impulsion donne

$$q_B^2=\lVert\vec k_2-\vec k_1\rVert^2=k_1^2+k_2^2-2k_1k_2\cos\theta\simeq4k^2\sin^2(\theta/2).$$

$$q_B \simeq 2k\sin\frac{\theta}{2}$$

$$\boxed{\Omega_B = \frac{2\omega v}{c}\sin\frac{\theta}{2}}$$

Pour θ = π/2, λ = 1 µm :

$$f_B = \frac{2v}{\lambda}\sin\frac{\pi}{4} \simeq 2{,}8\times10^{8}\ \mathrm{Hz} \simeq 280\ \mathrm{MHz}$$

Validité : ΩB/ω1 = fB λ/c ≈ 10⁻⁶ ≪ 1, **hypothèse excellente**.

> [!METHODE]
> Distinguer la différence des normes $|k_2-k_1|\simeq\Omega_B/c\ll k$ de la norme de la différence $q_B$. À angle droit, $q_B\simeq\sqrt 2\,k$.

### Q22
> [!INDICATION]
> Dans l'équation (7) sans forçage, par quoi remplacer $\partial_t$ et $\Delta$ pour une onde plane de pulsation $\Omega_B$ ? Bien repérer les deux opérateurs appliqués dans le terme d'amortissement.

> [!INDICATION]
> Factoriser $v^2$ dans le dénominateur de $Q^2$ pour identifier le petit paramètre sans dimension. Quelle racine donne une onde qui s'atténue vers les $z$ croissants ?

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
> [!INDICATION]
> Quel est le signe de la contribution du champ à la pression ? Relier le gradient de cette pression à la force volumique pour prévoir le mouvement du fluide.

#### Solution
La pression strictive $p_{st}=-\varepsilon_0\gamma_e E^2/2$ est négative pour $E\ne0$. C'est une contribution à la pression totale. La force volumique qui en résulte **attire le fluide vers les régions de champ intense**, où il tend à se comprimer.

$$\vec f = -\overrightarrow{\mathrm{grad}}\,p_{st} = \frac{\varepsilon_0\gamma_e}{2}\overrightarrow{\mathrm{grad}}\,(E^2)$$

### Q24
> [!INDICATION]
> Pour une onde progressive, moyenner $E^2$ sur un temps long devant $2\pi/\omega_1$. Comment la moyenne dépend-elle du module de l'amplitude complexe ?

#### Solution
Pour une onde polarisée linéairement, sur une durée $\tau\gg 2\pi/\omega_1$, la moyenne du cosinus carré vaut $1/2$. On a donc $\langle\vec E\cdot\vec E\rangle=|\vec E_{1,0}|^2/2$. La pression strictive vaut

$$\boxed{p_{st} = -\frac{\varepsilon_0\gamma_e}{4}|E_{1,0}|^2}$$

### Q25
> [!INDICATION]
> Développer le carré du champ total. Quels termes oscillants subsistent après une moyenne sur une durée longue devant la période optique et courte devant celle du battement ?

> [!INDICATION]
> Appliquer la relation de la Q23 au champ quadratique moyen. Quels facteurs dépendent de $z$ avant l'approximation de la Q26 ?

#### Solution
On développe le carré du champ total $\vec E=\vec E_1+\vec E_2$. Pour $2\pi/\omega_2\ll\tau\ll2\pi/|\Omega|$, les termes à $2\omega_1$, $2\omega_2$ et $\omega_1+\omega_2$ sont éliminés par la moyenne. Le **battement** à $\Omega=\omega_1-\omega_2$ subsiste.

$$\langle\vec E\cdot\vec E\rangle = \frac{1}{2}|E_{1,0}|^2 + \frac{1}{2}|E_{2,0}|^2 + \mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t-qz)}\right]$$

Avec $q=k_1+k_2$, posons $P(z)=\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}$ et $A(z)=(|\vec E_{1,0}|^2+|\vec E_{2,0}|^2)/2$. La force strictive s'obtient en dérivant la moyenne selon $z$ (Q23).

$$\vec f=\frac{\varepsilon_0\gamma_e}{2}\left\{A'(z)+\mathrm{Re}\!\left[(P'(z)-iqP(z))e^{i(\Omega t-qz)}\right]\right\}\vec e_z.$$

> [!PIEGE]
> La moyenne temporelle tue les termes en ω1+ω2 mais conserve le battement en Ω = ω1−ω2 : c'est le battement qui crée le réseau de force.

### Q26
> [!INDICATION]
> Si les amplitudes varient peu sur une longueur d'onde, quel facteur apporte chaque dérivation spatiale du terme de battement ?

#### Solution
En négligeant les variations des amplitudes sur la distance $1/q$, seule la dérivation de l'exponentielle intervient. Chaque dérivation selon $z$ apporte un facteur $-iq$.

$$\mathrm{div}\,\vec f = \frac{\varepsilon_0\gamma_e}{2}\frac{\partial^2}{\partial z^2}\mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t-qz)}\right]$$

$$\boxed{\mathrm{div}\,\vec f = -\frac{1}{2}\varepsilon_0\gamma_e q^2\,\mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t-qz)}\right]}$$

### Q27
> [!INDICATION]
> Injecter $\rho=\rho_0+\mathrm{Re}[\delta\rho\,e^{i(\Omega t-qz)}]$ dans (7) avec le forçage de Q26. Retrouver le terme d'amortissement de Q22.

> [!INDICATION]
> Introduire $\Omega_B=qv$ et $\Gamma_B=q^2\Gamma'$. Pour contrôler le signe du forçage, combiner l'équation de continuité et l'équation d'Euler linéarisée.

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
> [!INDICATION]
> Dériver $I_2$ en tenant compte du conjugué de l'amplitude. Substituer (10) puis (8). Quelle partie de la réponse complexe commande le signe du gain ?

> [!INDICATION]
> Au voisinage de la résonance, factoriser $\Omega^2-\Omega_B^2$, puis rapporter le gain à sa valeur pour $\Delta\Omega=0$.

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

$$\boxed{\frac{dI_2}{dz} = -g_\infty I_1I_2\frac{(\Gamma_B/2)^2}{(\Gamma_B/2)^2+\Delta\Omega^2}}$$

La largeur à mi-hauteur de ce **profil de gain lorentzien** est $\Gamma_B$ en pulsation.

### Q29
> [!INDICATION]
> I1 ≫ I2 ⇒ I1 constante : intégrer l'équation (11). Que vaut le gain à ∆Ω = 0 ? Et pour |∆Ω| ≫ ΓB ?

> [!INDICATION]
> Comment mesurer précisément ΩB : que balayer, que mesurer, et où se situe le maximum ?

#### Solution
Le coefficient dans (11) est indépendant de $z$ lorsque la pompe garde une intensité constante. Notons $L(\Delta\Omega)=(\Gamma_B/2)^2/[(\Gamma_B/2)^2+\Delta\Omega^2]$ le profil normalisé de Q28. En séparant les variables, on obtient

$$I_2(z) = I_2(0)\exp\!\left(-g_\infty I_1 L(\Delta\Omega) z\right)$$

L'onde 2 se propage vers les $z$ décroissants. Pour une cellule de longueur $\ell$, l'entrée est donc en $z=\ell$ et la sortie en $z=0$. À intensité incidente fixée,

$$\ln\!\left(\frac{I_2(0)}{I_2(\ell)}\right)=g_\infty I_1\ell\,L(\Delta\Omega).$$

**À résonance**, $L(0)=1$ et l'amplification est maximale. **Hors résonance**, pour $|\Delta\Omega|\gg\Gamma_B$, on a $L\simeq[\Gamma_B/(2\Delta\Omega)]^2\ll1$ et le gain devient négligeable.

Pour **mesurer $\Omega_B$**, on fixe $\omega_1$, on balaie $\omega_2$ et on ajuste une lorentzienne au logarithme du rapport des intensités de sortie et d'entrée. Sa largeur à mi-hauteur vaut $\Gamma_B$ et son centre donne $\Omega_B=\omega_1-\omega_{2,\max}$, où $\omega_{2,\max}$ maximise l'intensité de sortie.

### Q30
> [!INDICATION]
> Relier une amplification de 1 % au rapport entre les intensités de sortie et d'entrée. Que vaut le logarithme de ce rapport ? Utiliser ensuite la longueur d'interaction de $10\ \mu\mathrm{m}$.

#### Solution
À résonance, une amplification de 1 % sur $\ell=10\ \mu\mathrm{m}$ impose $g_\infty I_1\ell=\ln(1{,}01)\simeq0{,}01$. Ainsi,

$$I_1=\frac{\ln(1{,}01)}{g_\infty\ell}\simeq\frac{0{,}01}{10^{-9}\times10^{-5}}\simeq10^{12}\ \mathrm{W\,m^{-2}}.$$

Cette intensité de **$10^8\ \mathrm{W\,cm^{-2}}$** est très élevée. À titre d'ordre de grandeur, sur une section de rayon $10\ \mu\mathrm{m}$, elle correspond à une puissance de quelques centaines de watts. Un laser pulsé permet d'atteindre cette puissance de crête en limitant la puissance moyenne.

### Q31
> [!INDICATION]
> L'état métastable est créé à chaque période acoustique (f = 1 MHz) et n'existe que pendant la demi-période de dépression : quelle condition sur la durée τl de l'impulsion ?

> [!INDICATION]
> Quel compromis la relation de Fourier impose-t-elle entre la durée d'une impulsion et la résolution en fréquence ?

#### Solution
On synchronise l'impulsion avec le minimum de pression. Elle doit tenir dans la demi-période de dépression (Q13), soit $\tau_l\lesssim1/(2f)=0{,}5\ \mu\mathrm{s}$. Pour sonder une densité presque constante, on choisit une durée nettement plus courte.

La relation de Fourier donne une largeur spectrale minimale de l'ordre de $1/\tau_l$ en fréquence. La **résolution spectrale** est donc au mieux de l'ordre de $2\ \mathrm{MHz}$ pour une impulsion de $0{,}5\ \mu\mathrm{s}$. Une impulsion de $10\ \mathrm{ns}$ pour mieux figer l'état porte cette largeur à environ $100\ \mathrm{MHz}$.

### Q32
> [!INDICATION]
> Q21c donne fB = (2v/λ)sin(θ/2) à θ fixé : en déduire v(ρ). Comment relier v à (∂p/∂ρ)_S via χS ?

> [!INDICATION]
> Inverser la dérivée qui intervient dans $\chi_S$, puis intégrer à entropie fixée en utilisant $p(\rho_{\rm sat})=p_{\rm sat}$. Quel est l'angle entre les deux faisceaux de la Q25 ?

#### Solution
On inverse la relation de Q21c entre le décalage Brillouin et la célérité du son.

$$v(\rho) = \frac{\lambda f_B(\rho)}{2\sin(\theta/2)}$$

La compressibilité isentropique est $\chi_S=(1/\rho)(\partial\rho/\partial p)_S$. Comme $v^2=1/(\rho\chi_S)$, l'inversion de la dérivée donne

$$\left(\frac{\partial p}{\partial\rho}\right)_S=v(\rho)^2.$$

On intègre le long de l'isentrope passant par $(\rho_{\rm sat},p_{\rm sat})$. À angle de diffusion fixé, on obtient

$$p(\rho)=p_{\rm sat}+\left(\frac{\lambda}{2\sin(\theta/2)}\right)^2\int_{\rho_{\rm sat}}^\rho f_B(\rho')^2\,d\rho'.$$

Dans le montage à deux faisceaux opposés de la Q25, $\theta=\pi$. La mesure de $f_B$ en fonction de la masse volumique déterminée par interférométrie donne donc

$$\boxed{p(\rho)=p_{\rm sat}+\frac{\lambda^2}{4}\int_{\rho_{\rm sat}}^\rho f_B(\rho')^2\,d\rho'}$$

> [!METHODE]
> Vérifier l'unité de l'intégrande avec sa différentielle. Le produit $v^2\,d\rho$ s'exprime en $\mathrm{kg\,m^{-1}\,s^{-2}}$, donc en pascals.

## Bilan

**Méthodes à retenir** :

- Premier principe à pression constante (δQ = m cp dT) et lecture d'un pic de cp sur T(t) (Q1) ; diagrammes de phase et transitions (premier ordre et transition λ) (Q2) ; critère quantique Λ ∼ a avec $\Lambda\simeq h/\sqrt{6m_{\mathrm{He}}k_BT}\propto T^{-1/2}$ (Q4).
- **Nucléation (Q5–Q8).** Le rayon critique $r_c=2\gamma/(p_{\rm sat}-p)$ fixe la barrière $\Delta E^*=16\pi\gamma^3/[3(p_{\rm sat}-p)^2]$. La loi d'Arrhenius $\Gamma=\Gamma_0\exp[-\Delta E^*/(k_BT)]$ donne $\Sigma(t)=1-\exp(-\Gamma Vt)$.
- **Pression de cavitation (Q9).** Dans ce modèle, $p_c\to-\infty$ quand $T\to0$. Pour augmenter la tension atteinte, réduire $V\tau$ en gardant $\Gamma_0V\tau>\ln 2$.
- **Pressions négatives (Q10–Q12).** Les attractions du modèle de van der Waals permettent $p<0$ pour certains volumes lorsque $T<T^*=a/(4k_B b)$. La sève est en tension au-dessus de $z^*=p_0/(\rho g)\simeq10\ \mathrm{m}$.
- Métastabilité acoustique : durée T/2 = 1/(2f), taille du foyer δx ≃ v/f (Q13) ; Clausius–Mossotti linéarisée δn/(n−1) = δρ/ρ (Q14) ; Jamin : division d'amplitude, d = e sin2θi/√(nv²−sin²θi), Φ = (4πe/λ)√(nv²−sin²θi), δφ = (2π/λ)∫δn dl (Q15–Q19) ; faisceau gaussien $w_{\min}\simeq\lambda/(\pi\theta_o)$, $z_R=\pi w^2/\lambda$ (Q20).
- **Diffusion Brillouin (Q21–Q22).** Pour $k_1\simeq k_2$, on trouve $\Omega_B\simeq (2\omega v/c)\sin(\theta/2)$, soit $f_B\simeq280\ \mathrm{MHz}$ à angle droit. L'amortissement donne $Q\simeq\Omega_B/v-i\Gamma'\Omega_B^2/(2v^3)$.
- **Électrostriction (Q23–Q29).** Le battement impose $\operatorname{div}\vec f=-(\varepsilon_0\gamma_e q^2/2)\,\mathrm{Re}[P\,e^{i(\Omega t-qz)}]$. Avec le signe du forçage corrigé en Q27, $\eta=q^2/(\Omega_B^2-\Omega^2+i\Gamma_B\Omega)$. La partie imaginaire donne le profil lorentzien du gain logarithmique.
- **Mesure (Q30–Q32).** Il faut $I_1\sim10^{12}\ \mathrm{W\,m^{-2}}$ pour 1 % de gain sur $10\ \mu\mathrm{m}$. La durée $\tau_l\lesssim0{,}5\ \mu\mathrm{s}$ limite la résolution spectrale à l'échelle de $1/\tau_l$. En rétrodiffusion, l'isentrope s'obtient par $p(\rho)=p_{\rm sat}+(\lambda^2/4)\int_{\rho_{\rm sat}}^\rho f_B(u)^2\,du$.

**Prérequis à revoir** : premier principe et transitions de phase, nucléation et loi d'Arrhenius, équation de van der Waals, optique géométrique (lames épaisses, interférences), faisceaux gaussiens, relations de dispersion et collisions inélastiques, moyennes temporelles de battements, oscillateur forcé (susceptibilité complexe).

**Questions classiques transposables** : Q5–Q6 (nucléation goutte/bulle), Q8–Q9 (loi exponentielle, pression de cavitation), Q11 (seuil $T^*$ de pression négative), Q12 (pression négative de la sève), Q16–Q18 (lames épaisses et interféromètre), Q21 (diffusion Brillouin), Q25–Q28 (réponse forcée et gain paramétrique), Q32 (équation d'état par intégration de $v(\rho)^2$).
