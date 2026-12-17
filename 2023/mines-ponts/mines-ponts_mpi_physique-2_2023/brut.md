# Mines-Ponts MPI — Physique 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/50ec86ed33c40f4955f028adb77722159f5c4ff6#diff-fc58f5ab5c3b4a647ecf498f5f224c2c81567fb9b7fc4a7d488390d0dff62ccc) |

## Présentation du sujet

Épreuve de Physique II de la filière MPI (concours Mines-Télécom, Centrale-Supélec cycle international), session 2023 : durée 3 h, calculatrice interdite, énoncé de 6 pages, **28 questions** en deux parties largement indépendantes, sur le thème « La Lune, notre satellite ». Applications numériques à 2 chiffres significatifs. Données (G, ε₀, μ₀, loi de Stefan-Boltzmann, gradient et laplacien en coordonnées sphériques) fournies en fin de sujet.

- **Partie I — Les caractéristiques de la Lune et de son orbite** (Q1–Q14) : mesures d'Aristarque de Samos (géométrie céleste : mois sidéral/synodique, diamètre terrestre, rapport des diamètres, distance Terre-Lune, masse et pesanteur lunaires, Q1–Q6), puis télémétrie laser moderne : cavité optique à deux miroirs, réflexion sur un métal parfait, onde stationnaire, vecteur de Poynting, fréquences propres de la cavité, doubleur de fréquence, distance Terre-Lune (Q7–Q14).
- **Partie II — Les origines de la Lune** (Q15–Q28) : théorie de la fission (mécanique dans le référentiel terrestre non galiléen : forces d'inertie, bilan des forces, aplatissement de la Terre, vitesse d'expulsion à l'équateur, Q15–Q19), puis théorie de l'impact et thermique de la Lune (loi de Stefan-Boltzmann, loi de Fourier, équation de la chaleur, conservation du flux aux interfaces, modèle affine à deux couches, énergie interne et temps de refroidissement, Q20–Q28).

## Partie I — Les caractéristiques de la Lune et de son orbite

**I.A — La Lune dans l'antiquité.**

### Q1
#### Solution
Période de révolution de la Terre autour du Soleil : $T_t = 1$ an $\approx 365$ jours. Pendant un cycle lunaire $T_c = 30$ jours, la Terre parcourt la fraction de son orbite :

$$\varphi = \frac{T_c}{T_t} = \frac{30}{365} \approx 8{,}2\times 10^{-2}$$

soit environ $1/12$ de l'orbite, ou un angle $360^\circ\times\varphi\approx 30^\circ$.

### Q2
#### Solution
Les phases de la Lune sont liées à la position relative Soleil-Terre-Lune : comme la direction Terre-Soleil tourne en même temps, la vitesse angulaire relative de la Lune par rapport à cette direction est $\omega_\ell - \omega_t$. Le cycle lunaire vérifie donc :

$$\frac{2\pi}{T_c} = \frac{2\pi}{T_\ell} - \frac{2\pi}{T_t}$$

d'où :

$$\frac{1}{T_\ell} = \frac{1}{T_c} + \frac{1}{T_t}$$

$$T_\ell = \frac{T_c\,T_t}{T_t + T_c} = \frac{30\times 365}{365 + 30} \approx 27{,}7\ \text{j} \approx 28\ \text{j}$$

C'est la période de révolution sidérale de la Lune autour de la Terre (valeur réelle : 27,3 j).

### Q3
#### Solution
Un arc de $7{,}2^\circ$ représente la fraction $7{,}2/360 = 1/50$ de la circonférence terrestre. Celle-ci mesure donc :

$$C_t = 50 \times 800\ \text{km} = 4{,}0\times 10^{4}\ \text{km}$$

Le diamètre terrestre vaut :

$$D_t = \frac{C_t}{\pi} = \frac{4{,}0\times 10^{4}}{\pi} \approx 1{,}3\times 10^{4}\ \text{km}$$

Le rayon vaut donc $R_t \approx 6{,}4\times 10^{6}$ m. Le diamètre obtenu est voisin du diamètre moyen réel de 12 742 km.

### Q4
#### Solution
On suppose l'éclipse centrale et les rayons solaires parallèles. L'ombre a alors pour diamètre $D_t$. Au début de la totalité, le disque lunaire vient d'entrer entièrement dans l'ombre. À la fin, il commence à en sortir. Le centre de la Lune reste donc à un rayon lunaire du bord à chacun de ces deux instants.

```text
               |<---- diamètre de l'ombre ---->|
Début          |(    A    )                    |
Fin            |                    (    B    )|
                     |<-- trajet en 2 h ->|
```

En 1 h, le centre parcourt $D_\ell$. À vitesse constante, en négligeant le déplacement de l'ombre pendant l'éclipse, il parcourt en 2 h

$$AB = D_t - D_\ell = 2D_\ell.$$

On en déduit

$$\boxed{\frac{D_\ell}{D_t}=\frac{1}{3}}$$

$$D_\ell = \frac{40\,000}{3\pi}\ \text{km} \approx 4{,}2\times10^3\ \text{km}.$$

L'écart relatif, calculé avant arrondi, vaut

$$\frac{40\,000/(3\pi)-3\,500}{3\,500}\approx 0{,}21.$$

**Le diamètre est surestimé d'environ 21 %.** L'ordre de grandeur est bon. La taille apparente du Soleil rend en réalité l'ombre conique, donc plus étroite que la Terre à la distance de la Lune.

### Q5
#### Solution
Le diamètre lunaire $D_\ell = 3{,}5\times 10^{3}$ km est vu depuis la Terre sous l'angle $2\alpha = 2^\circ$. La ligne de visée du bord est tangente à la sphère lunaire, donc $\sin\alpha = D_\ell/(2d)$. Comme $\sin\alpha \approx \alpha$ en radians,

$$d \approx \frac{D_\ell}{2\alpha} = \frac{3{,}5\times 10^{3}\ \text{km}}{2\pi/180} \approx 1{,}0\times 10^{5}\ \text{km}.$$

On a utilisé $2\alpha \approx 3{,}5\times 10^{-2}$ rad. La distance Terre-Lune estimée avec l'angle d'Aristarque est donc $d \approx 1{,}0\times 10^{8}$ m.

### Q6
#### Solution
Avec une masse volumique de roche $\rho \approx 3$ t/m³ $= 3{,}0\times 10^{3}$ kg/m³ et un rayon lunaire $R_\ell = 1{,}75\times 10^{6}$ m :

$$V_\ell = \frac{4}{3}\pi R_\ell^{3} \approx 2{,}2\times 10^{19}\ \text{m}^{3}$$

$$m_\ell = \rho V_\ell \approx 6{,}7\times 10^{22}\ \text{kg}$$

Champ de pesanteur lunaire :

$$g_\ell = \frac{G m_\ell}{R_\ell^{2}} = \frac{6{,}7\times 10^{-11}\times 6{,}7\times 10^{22}}{(1{,}75\times 10^{6})^{2}} \approx 1{,}5\ \text{m/s}^{2}$$

$$\frac{g_\ell}{g_t} = \frac{1{,}5}{9{,}8} \approx 0{,}15 \approx \frac{1}{6}$$

**La pesanteur lunaire vaut environ 1,5 m/s², soit le sixième de la pesanteur terrestre.**

**I.B — La mesure moderne de la distance Terre-Lune.**

### Q7
#### Solution
$\vec{E_i} = E_0\cos(\omega t - kx)\,\vec{e_y}$ est une **onde plane progressive sinusoïdale** :

- se propageant dans le sens des $x$ croissants (phase $\omega t - kx$), à la vitesse $c = \omega/k$ ;
- **polarisée rectilignement** selon $\vec{e_y}$.

Grandeurs : $E_0$ est l'**amplitude** du champ électrique (unité : V/m) ; $\omega$ est la **pulsation** (rad/s) ; $k$ est le **nombre d'onde** (rad/m), avec $k = 2\pi/\lambda = \omega/c$. Période $T = 2\pi/\omega$, longueur d'onde $\lambda = 2\pi/k$.

### Q8
#### Solution
Dans un métal parfait, le champ électrique est nul. À l'interface en $x = L$ (normale $\vec{n}_{12} = \vec{e_x}$ dirigée vers le métal), la composante **tangentielle** de $\vec{E}$ est continue : comme $\vec{E}$ vaut 0 dans le métal, le champ tangentiel total côté air doit s'annuler en $x = L$.

Le champ réfléchi, qui se propage vers les $x$ décroissants, vérifie donc $\vec{E_r}(L,t) = -\vec{E_i}(L,t)$ :

$$\vec{E_r}(x,t) = -E_0\cos(\omega t + kx - 2kL)\,\vec{e_y}$$

(vérification : en $x = L$, $\vec{E_r}(L,t) = -E_0\cos(\omega t - kL)\,\vec{e_y} = -\vec{E_i}(L,t)$). La composante normale étant nulle, la charge surfacique $\sigma$ est nulle ici.

### Q9
#### Solution
Pour une onde plane progressive dans le vide, $\vec{B} = \frac{1}{c}\,\vec{u}\wedge\vec{E}$, où $\vec{u}$ est le vecteur unitaire de propagation ($+\vec{e_x}$ pour l'onde incidente, $-\vec{e_x}$ pour l'onde réfléchie). Comme $\vec{e_x}\wedge\vec{e_y} = \vec{e_z}$ :

$$\vec{B_i}(x,t) = \frac{E_0}{c}\cos(\omega t - kx)\,\vec{e_z}$$

$$\vec{B_r}(x,t) = \frac{E_0}{c}\cos(\omega t + kx - 2kL)\,\vec{e_z}$$

### Q10
#### Solution
En sommant les champs incident et réfléchi, avec les formules $\cos A - \cos B = -2\sin\frac{A+B}{2}\sin\frac{A-B}{2}$ et $\cos A + \cos B = 2\cos\frac{A+B}{2}\cos\frac{A-B}{2}$ :

$$E_y(x,t) = -2E_0\,\sin\bigl(k(L-x)\bigr)\,\sin(\omega t - kL)$$

$$B_z(x,t) = \frac{2E_0}{c}\,\cos\bigl(k(L-x)\bigr)\,\cos(\omega t - kL)$$

**C'est une onde stationnaire.** Les amplitudes locales sont $2E_0|\sin(k(L-x))|$ pour $\vec{E}$ et $(2E_0/c)|\cos(k(L-x))|$ pour $\vec{B}$.

Les champs sont en quadrature temporelle et spatiale. Les nœuds de $\vec{E}$, dont celui imposé en $x = L$, sont les ventres de $\vec{B}$, et réciproquement.

### Q11
#### Solution
Le vecteur de Poynting vaut $\vec{\Pi} = \frac{1}{\mu_0}\vec{E}\wedge\vec{B}$. Avec $\vec{e_y}\wedge\vec{e_z} = \vec{e_x}$ :

$$\vec{\Pi}(x,t) = -\frac{E_0^{2}}{\mu_0 c}\,\sin\bigl(2k(L-x)\bigr)\,\sin\bigl(2(\omega t - kL)\bigr)\,\vec{e_x}$$

Sa valeur moyenne sur une période $T = 2\pi/\omega$ est nulle car $\langle\sin(2\omega t - 2kL)\rangle_T = 0$ :

$$\langle\vec{\Pi}\rangle_T = \vec{0}$$

**Interprétation** : en régime d'onde stationnaire parfaite, l'énergie oscille localement sans transport net. **Un miroir imparfaitement réfléchissant sert à laisser sortir une fraction de la puissance** : c'est le coupleur de sortie, qui fournit le faisceau laser utilisé pour la télémétrie. **L'amplificateur optique compense les pertes** (transmission du miroir de sortie, absorption, diffraction). Au démarrage, le gain doit dépasser les pertes. En régime établi, l'énergie fournie sur un aller-retour compense exactement l'énergie perdue.

### Q12
#### Solution
Dans le modèle des miroirs parfaits, le champ électrique doit s'annuler en $x = 0$ et en $x = L$. La forme trouvée en Q10 donne en $x = 0$ : $E_y(0,t) = -2E_0\sin(kL)\sin(\omega t - kL)$, nul pour tout $t$ si et seulement si :

$$\sin(kL) = 0$$

$$k_n L = n\pi$$

(avec $n\in\mathbb{N}^{*}$ entier non nul). Avec $k = 2\pi\nu/c$, les seules fréquences possibles sont les **modes longitudinaux de la cavité** :

$$\nu_n = \frac{n\,c}{2L}$$

(avec $n\in\mathbb{N}^{*}$).

On ne peut donc pas obtenir n'importe quelle fréquence laser avec cette cavité : seules les fréquences discrètes $\nu_n$ peuvent s'y établir.

### Q13
#### Solution
Le doubleur de fréquence (cristal non linéaire) double la fréquence, donc divise la longueur d'onde par 2 :

$$\lambda = \frac{1\,064\ \text{nm}}{2} = 532\ \text{nm} \approx 5{,}3\times10^{-7}\ \text{m}.$$

**532 nm appartient au domaine visible** (lumière verte).

### Q14
#### Solution
La lumière parcourt $2d$ pendant la durée moyenne $\Delta t=2{,}56$ s d'un aller-retour.

$$\begin{aligned}
d &= \frac{c\,\Delta t}{2}\\
  &\approx \frac{3{,}0\times 10^{8}\times 2{,}56}{2}\ \text{m}\\
  &\approx 3{,}8\times 10^{5}\ \text{km}.
\end{aligned}$$

**Comparaison.** La distance mesurée est environ 3,8 fois celle de la Q5, obtenue avec l'angle d'Aristarque et le diamètre réel. Pour un diamètre donné, la distance est inversement proportionnelle à l'angle apparent aux petits angles. L'angle de 2° au lieu d'environ 0,5° explique donc la sous-estimation.

## Partie II — Les origines de la Lune

**II.A — La théorie de la fission.**

### Q15
#### Solution
La masse volumique moyenne de la Lune ($\rho_\ell \approx 3{,}3\times 10^{3}$ kg/m³) est nettement inférieure à celle de la Terre ($\rho_t \approx 5{,}5\times 10^{3}$ kg/m³). La densité élevée de la Terre provient de son noyau de fer ; les couches superficielles (manteau) ont une densité proche de celle de la Lune. Si la Lune a été expulsée de la Terre encore liquide (fission), elle est constituée de matériau mantellique terrestre : **sa plus faible densité est donc un argument en faveur de la théorie de la fission**. La densité seule ne permet pas de déterminer son origine.

### Q16
#### Solution
On prend le référentiel géocentrique d'origine $O$ supposé galiléen. Le référentiel terrestre tourne par rapport à lui à vitesse angulaire constante $\vec{\Omega}=\Omega\,\vec e_z$ autour de l'axe polaire. On note $P$ la position de la roche de masse $m$.

La **force d'inertie d'entraînement** est $\vec F_{ie}=-m\,\vec a_e$, où $\vec a_e$ est l'accélération, dans le référentiel galiléen, du point fixe du référentiel terrestre qui coïncide avec $P$ à l'instant considéré. Pour cette rotation uniforme, $\vec a_e=\vec\Omega\wedge(\vec\Omega\wedge\overrightarrow{OP})$.

Si $s$ désigne la distance à l'axe et $\vec e_s$ la direction radiale cylindrique orientée vers l'extérieur, la force est **centrifuge**.

$$\vec F_{ie}=m\Omega^2s\,\vec e_s.$$

La **force d'inertie de Coriolis** vaut $\vec{F}_{ic} = -2m\,\vec{\Omega}\wedge\vec{v}_r$, où $\vec{v}_r$ est la vitesse du point dans le référentiel terrestre. Elle est **nulle pour un point immobile** dans ce référentiel.

### Q17
#### Solution
À la latitude $\lambda$, la colatitude vaut $\theta=\pi/2-\lambda$. En assimilant la Terre à une sphère de rayon $R_t$, la distance à l'axe vaut $s=R_t\cos\lambda$. Comme $\vec e_\theta$ est orienté vers le sud,

$$\vec e_s=\cos\lambda\,\vec e_r+\sin\lambda\,\vec e_\theta.$$

La roche est immobile dans le référentiel terrestre. La force de Coriolis est nulle et les trois forces restantes sont

- l'attraction gravitationnelle de la Terre : $-m\,g_0\,\vec{e_r}$ avec $g_0 = GM_t/R_t^{2}$,
- la réaction totale du sol $\vec N$,
- la force d'inertie d'entraînement $m\Omega^2R_t\cos\lambda\,\vec e_s$.

Équilibre dans le référentiel terrestre :

$$\vec{N} - m\,g_0\,\vec{e_r} + m\,\Omega^{2}R_t\cos\lambda\,\vec e_s = \vec{0}.$$

```text
       Nord                     N
        ↑ Ω                    ↗
        │                     /
      H ├········ s ········ P ───→ F centrifuge
        │                  ↙
        │                /   F gravitation
        │              /
        │            /
        │          /
        │        /
        │      /  λ
        │    /
        │  /
      O └────────────────────────── équateur
```

La réaction totale $\vec N$ s'oppose à la somme de l'attraction et de la force centrifuge. Sur une sphère, elle comporte en général une composante de frottement statique. Sur une surface liquide à l'équilibre, la normale elle-même s'écarte de la direction radiale.

### Q18
#### Solution
À l'équilibre, la pesanteur effective n'a pas de composante tangente à la surface libre du liquide, sinon celui-ci s'écoulerait. Son travail est donc nul le long de la surface, qui est une **équipotentielle**. Le potentiel centrifuge par unité de masse vaut $-\frac12\Omega^2s^2$ car sa dérivée par rapport à $s$ est $-\Omega^2s$.

Le terme centrifuge abaisse le potentiel vers l'équateur : la matière s'y accumule, d'où le **bourrelet équatorial et l'aplatissement aux pôles** (ellipsoïde de révolution aplati, étape 2 de la figure 2).

Pour estimer l'écart $\Delta R=R_e-R_p$ (noté $\rho$ dans l'énoncé), on néglige l'effet de la déformation sur le champ gravitationnel. Le potentiel effectif est le même au pôle ($s=0$) et à l'équateur ($s=R_e$).

$$-\frac{GM_t}{R_p} = -\frac{GM_t}{R_e} - \frac{1}{2}\Omega^{2}R_e^{2}$$

Comme $1/R_p-1/R_e=\Delta R/(R_pR_e)$, on obtient, avec $R_e \approx R_p \approx R_t$ et $g_0 = GM_t/R_t^{2}$,

$$\Delta R = R_e - R_p \approx \frac{\Omega^{2}R_t^{2}}{2g_0}$$

Pour la rotation actuelle, on prend $\Omega=2\pi/(86\,400\ \text{s})\approx7{,}3\times10^{-5}$ rad/s, $R_t = 6{,}4\times 10^{6}$ m et $g_0 = 9{,}8$ m/s².

$$\Delta R \approx \frac{(7{,}3\times 10^{-5})^{2}\times(6{,}4\times 10^{6})^{2}}{2\times 9{,}8} \approx 1{,}1\times 10^{4}\ \text{m} \approx 11\ \text{km}$$

**L'écart entre le rayon équatorial et le rayon polaire est de l'ordre de 10 km** (valeur réelle ≈ 21 km : le facteur ~2 manquant vient de la redistribution de masse elle-même, non prise en compte ici).

### Q19
#### Solution
À l'équateur, $\vec e_s = \vec{e_r}$ ; le bilan de Q17 projeté sur $\vec{e_r}$ donne, à l'équilibre :

$$N - m\,g_0 + m\,\Omega^{2}R_t = 0$$

Le seuil de décollement est atteint lorsque la réaction s'annule ($N = 0$). On a alors

$$\Omega_c^{2} = \frac{g_0}{R_t}$$

$$T_c = 2\pi\sqrt{\frac{R_t}{g_0}}$$

$$T_c = 2\pi\sqrt{\frac{6{,}4\times 10^{6}}{9{,}8}} \approx 5{,}1\times 10^{3}\ \text{s} \approx 1{,}4\ \text{h}$$

**Il faudrait une période de rotation d'environ 1,4 h** (contre 24 h actuellement, soit une rotation environ $86\,400/5\,100 \approx 17$ fois plus rapide).

Pour une période plus courte, le maintien au sol exigerait une réaction négative. Au seuil, la vitesse $\Omega_cR_t=\sqrt{g_0R_t}$ est celle d'une orbite circulaire au ras du sol. Le décollement ne garantit donc pas l'échappement.

La fission exigerait une rotation initiale très rapide. La seule comparaison avec la période actuelle ne permet pas de l'exclure, car la rotation terrestre a pu ralentir.

**II.B — La théorie de l'impact.**

### Q20
#### Solution
La puissance solaire totale rayonnée par le Soleil (corps noir de rayon $R_s$ à la température $T_s$) est $4\pi R_s^{2}\sigma T_s^{4}$ ; à la distance $D_{s\ell}$, le flux surfacique vaut $\sigma T_s^{4}(R_s/D_{s\ell})^{2}$.

La Lune l'intercepte sur sa section efficace $\pi R_\ell^{2}$, d'où la puissance reçue, puis absorbée (fraction $1-A$ non réfléchie) :

$$P_{abs} = (1-A)\,\pi R_\ell^{2}\,\sigma T_s^{4}\left(\frac{R_s}{D_{s\ell}}\right)^{2}$$

Assimilée à un corps noir à la température $T_\ell$, la Lune rayonne :

$$P_{\acute{e}m} = 4\pi R_\ell^{2}\,\sigma T_\ell^{4}$$

La puissance totale perdue par la Lune est la différence :

$$P_{perdue} = P_{\acute{e}m} - P_{abs} = 4\pi R_\ell^{2}\sigma T_\ell^{4} - (1-A)\pi R_\ell^{2}\sigma T_s^{4}\left(\frac{R_s}{D_{s\ell}}\right)^{2} \approx 10^{15}\ \text{W}$$

### Q21
#### Solution
**Loi de Fourier** : la densité de flux thermique (vecteur $\vec{j}_{th}$, en W/m²) est opposée au gradient de température :

$$\vec{j}_{th} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$$

$\lambda$ est la **conductivité thermique** (unité : W·m⁻¹·K⁻¹), $T$ la température (K). Le gradient de température s'exprime en $\text{K}\cdot\text{m}^{-1}$.

### Q22
#### Solution
Dans chaque couche $i=1,2,3,4$, on suppose la diffusion purement radiale, sans source volumique ni mouvement de matière, y compris dans le noyau liquide. On note $\rho_i$ la masse volumique en kg/m³ et $c_i$ la capacité thermique massique en J·kg⁻¹·K⁻¹. D'après la loi de Fourier, la puissance sortante à travers la sphère de rayon $r$ vaut

$$\Phi_i(r,t)=-4\pi r^2\lambda_i\frac{\partial T_i}{\partial r}(r,t).$$

Pour la coquille comprise entre $r$ et $r+dr$, la variation d'énergie interne par unité de temps est la différence entre les puissances entrante et sortante. Au premier ordre en $dr$,

$$\begin{aligned}
4\pi r^2dr\,\rho_i c_i\frac{\partial T_i}{\partial t}
&=\Phi_i(r,t)-\Phi_i(r+dr,t)\\
&=-\frac{\partial\Phi_i}{\partial r}\,dr.
\end{aligned}$$

Comme $\lambda_i$ est uniforme et constante, on obtient l'**équation de la chaleur** pour $T_i(r,t)$ en divisant par la capacité thermique de la coquille.

$$\frac{\partial T_i}{\partial t}=\frac{D_i}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial T_i}{\partial r}\right)=D_i\Delta T_i.$$

Le **coefficient de diffusion thermique** s'exprime en $\mathrm{m^2\,s^{-1}}$ et vaut

$$\boxed{D_i=\frac{\lambda_i}{\rho_i c_i}}.$$

### Q23
#### Solution
D'après la figure 3, $R_\ell>R_2>R_3>R_4$. Une interface fixe sans source ni stockage d'énergie reçoit autant de puissance qu'elle en cède. À chaque interface interne, l'aire $4\pi r^2$ est commune aux deux couches. La continuité de la puissance de Q22 impose donc celle de la densité de flux radial.

- Croûte et manteau, en $r=R_2$

$$\lambda_1\frac{\partial T_1}{\partial r}\bigg|_{R_2} = \lambda_2\frac{\partial T_2}{\partial r}\bigg|_{R_2}$$

- Manteau et noyau liquide, en $r=R_3$

$$\lambda_2\frac{\partial T_2}{\partial r}\bigg|_{R_3} = \lambda_3\frac{\partial T_3}{\partial r}\bigg|_{R_3}$$

- Noyau liquide et graine, en $r=R_4$

$$\lambda_3\frac{\partial T_3}{\partial r}\bigg|_{R_4} = \lambda_4\frac{\partial T_4}{\partial r}\bigg|_{R_4}$$

À la surface, la puissance conduite vers l'extérieur égale la puissance nette perdue de Q20. En moyenne sur la sphère, avec $T_\ell=T_1(R_\ell,t)$,

$$\begin{aligned}
-\lambda_1\left.\frac{\partial T_1}{\partial r}\right|_{R_\ell}
&=\frac{P_{perdue}}{4\pi R_\ell^2}\\
&=\sigma T_\ell^4-\frac{1-A}{4}\,\sigma T_s^4\left(\frac{R_s}{D_{s\ell}}\right)^2.
\end{aligned}$$

Le facteur $1/4$ vient du rapport entre l'aire du disque qui intercepte le rayonnement solaire et celle de la sphère lunaire.

Pour des contacts thermiques parfaits, la température est également continue aux trois interfaces internes.

### Q24
#### Solution
Sur la figure 4, le profil en trait plein s'aplatit vers le centre. La température continue d'augmenter dans la graine, mais plus lentement avec la profondeur.

La pression augmente elle aussi, ce qui élève la température de fusion du fer. Si cette température de fusion croît plus vite que la température locale, elle peut la dépasser à partir de la limite de la graine, située vers 1 490 km de profondeur. Le fer peut alors être liquide dans le noyau externe et solide au centre, bien que celui-ci soit plus chaud.

**Le profil est donc compatible avec une graine solide.** La figure ne donne pas la courbe de fusion qui permettrait de vérifier ce croisement.

### Q25
#### Solution
Le rayon lunaire vaut $R_\ell = 1{,}75\times 10^{6}$ m. Le noyau de fer commence à 1 400 km de profondeur. Son rayon est donc

$$R_n = R_\ell - 1{,}4\times 10^{6}\ \text{m} = 3{,}5\times 10^{5}\ \text{m}$$

Le **modèle en pointillés** de la figure 4 donne $T(0)=2\,000$ K au centre, $T(R_n)=1\,200$ K à l'interface et $T(R_\ell)=500$ K en surface. La valeur de 250 K en surface appartient au trait plein.

Avec $T_n(r)=a_n-b_n r$ et $T_r(r)=a_r-b_r r$, les températures décroissent avec le rayon. Les deux coefficients $b_n$ et $b_r$ sont donc positifs.

$$a_n=T(0)=2{,}0\times10^3\ \mathrm{K}$$

$$\begin{aligned}
b_n&=\frac{T(0)-T(R_n)}{R_n}\\
&=\frac{2\,000-1\,200}{3{,}5\times10^5}\ \mathrm{K\,m^{-1}}\\
&\approx 2{,}3\times10^{-3}\ \mathrm{K\,m^{-1}}
\end{aligned}$$

$$\begin{aligned}
b_r&=\frac{T(R_n)-T(R_\ell)}{R_\ell-R_n}\\
&=\frac{1\,200-500}{1{,}4\times10^6}\ \mathrm{K\,m^{-1}}\\
&=5{,}0\times10^{-4}\ \mathrm{K\,m^{-1}}
\end{aligned}$$

$$\begin{aligned}
a_r&=T(R_\ell)+b_r R_\ell\\
&=1\,375\ \mathrm{K}\\
&\approx 1{,}4\times10^3\ \mathrm{K}.
\end{aligned}$$

### Q26
#### Solution
On choisit l'énergie interne nulle à 0 K dans ce modèle à capacités thermiques constantes, sans changement de phase. On note désormais $c_n$ et $c_r$ les capacités thermiques **volumiques** du noyau et de la roche, en J·m⁻³·K⁻¹. En intégrant $c_i T_i(r)\,dV$ sur chaque couche avec $dV=4\pi r^2dr$, on obtient

$$U = 4\pi c_n\left(\frac{a_n R_n^{3}}{3} - \frac{b_n R_n^{4}}{4}\right) + 4\pi c_r\left(\frac{a_r(R_\ell^{3} - R_n^{3})}{3} - \frac{b_r(R_\ell^{4} - R_n^{4})}{4}\right)$$

Application numérique (donnée) : $\boxed{U \approx 4{,}1\times 10^{28}\ \text{J}}$.

### Q27
#### Solution
Une fois refroidie et thermalisée à $T_f = 250$ K, la Lune a pour énergie interne :

$$U_f = T_f\,(c_n V_n + c_r V_r) = T_f\left(c_n\frac{4\pi R_n^{3}}{3} + c_r\frac{4\pi(R_\ell^{3} - R_n^{3})}{3}\right)$$

Application numérique (donnée) : $\boxed{U_f \approx 1{,}4\times 10^{28}\ \text{J}}$.

### Q28
#### Solution
Énergie restant à évacuer :

$$\Delta U = U - U_f = 2{,}7\times 10^{28}\ \text{J}.$$

En supposant constante la puissance nette perdue $P\approx10^{15}$ W (Q20) et en prenant une année de 365 jours, on trouve

$$\begin{aligned}
\tau &\approx \frac{\Delta U}{P}\\
&\approx 2{,}7\times 10^{13}\ \text{s}\\
&\approx 8{,}6\times 10^{5}\ \text{ans}.
\end{aligned}$$

**Cette durée de l'ordre de $10^6$ ans est très inférieure à l'âge du système solaire** (environ 4,6 milliards d'années). À ce rythme, la Lune aurait déjà refroidi, alors que son noyau est encore partiellement liquide.

Le rayonnement émis varie comme $T_\ell^4$. Pour obtenir la perte nette, il faut en retrancher la puissance solaire absorbée. Cette perte diminue donc quand la surface refroidit. De plus, la conduction à travers la croûte limite l'évacuation de la chaleur interne. Le modèle néglige aussi la radioactivité et la chaleur latente de cristallisation.

## Bilan

- **Partie I (astronomie et ondes)**. Mois synodique et sidéral ($1/T_c = 1/T_\ell - 1/T_t$, $T_\ell \approx 28$ j). Diamètre terrestre d'Ératosthène $D_t \approx 1{,}3\times 10^{4}$ km.
- L'éclipse donne $D_\ell = D_t/3 \approx 4{,}2\times 10^{3}$ km (écart de 21 %). Avec le diamètre réel et l'angle de 2°, on trouve $d \approx 1{,}0\times 10^{5}$ km, environ quatre fois trop peu. On estime $m_\ell \approx 6{,}7\times 10^{22}$ kg et $g_\ell \approx 1{,}5$ m/s², soit environ $g_t/6$.
- La réflexion sur un métal parfait impose un nœud de $\vec{E}$ en $x=L$. Dans l'onde stationnaire, $\vec{E}$ et $\vec{B}$ sont en quadrature et $\langle\vec{\Pi}\rangle=\vec 0$.
- Les modes de la cavité ont pour fréquences $\nu_n=nc/(2L)$. À $\lambda=532$ nm (visible), la télémétrie donne $d=c\Delta t/2\approx 3{,}8\times 10^{5}$ km.
- **Partie II (mécanique non galiléenne et thermique)**. La force centrifuge est $m\Omega^{2}s\,\vec e_s$ et la force de Coriolis est nulle au repos relatif. L'écart de rayons vaut $\Delta R \approx \Omega^{2}R_t^{2}/(2g_0) \approx 11$ km. Le décollement à l'équateur nécessite une rotation environ 17 fois plus rapide qu'aujourd'hui, soit $T_c = 2\pi\sqrt{R_t/g_0} \approx 1{,}4$ h au seuil.
- La puissance nette perdue est la différence entre $P_{\acute{e}m} = 4\pi R_\ell^{2}\sigma T_\ell^{4}$ et $P_{abs} = (1-A)\pi R_\ell^{2}\sigma T_s^{4}(R_s/D_{s\ell})^{2}$.
- La loi de Fourier $\vec{j} = -\lambda\overrightarrow{\mathrm{grad}}\,T$ conduit à $\partial T/\partial t = D\Delta T$ avec $D = \lambda/(\rho c)$ en m²/s. Le flux se conserve aux quatre interfaces.
- Une température inférieure à la température de fusion locale permet l'existence d'une graine solide. Les énergies $U \approx 4{,}1\times 10^{28}$ J et $U_f \approx 1{,}4\times 10^{28}$ J donnent un temps de refroidissement de l'ordre de $10^{6}$ ans à puissance nette constante.
