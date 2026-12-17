# Mines-Ponts PSI — Physique 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/da7859ecfb18ee6cd62899b3cc6fa5bde3c977ad#diff-c813f1ee223b972d6eaafd33c1928ab0f63a89aaf2d1c48ae54c8ffe9441b1a0) |

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts 2018, filière PSI (durée 4 h, calculatrice et tout dispositif électronique interdits). Le sujet, intitulé « Étude d'un transducteur électrodynamique », étudie le haut-parleur électrodynamique en trois parties largement indépendantes, pour 32 questions au total :

- **Partie I — Calcul du champ magnétique dans l'entrefer (Q1–Q10)** : relation entre $\vec{B}$, $\vec{H}$, $\vec{M}$, milieux magnétiques linéaires, cycle d'hystérésis idéalisé d'un aimant permanent, conditions de passage à l'interface fer/air, conservation du flux et théorème d'Ampère dans le circuit magnétique, calcul du champ dans l'entrefer ;
- **Partie II — Équations mécanique et électrique dans le cadre d'un modèle linéaire (Q11–Q16)** : force de Laplace sur la bobine, loi de la résultante dynamique, bilan d'énergie et f.e.m. induite, régime sinusoïdal forcé, impédance motionnelle et fréquence de résonance ;
- **Partie III — Influence du rayonnement du haut-parleur (Q17–Q32)** : acoustique linéaire et équation de d'Alembert, sphère pulsante et monopôle, disque encastré et facteur de directivité, impédance de rayonnement, enceinte close, diagramme asymptotique de la puissance rayonnée et bande passante.

## Partie I — Calcul du champ magnétique dans l'entrefer

### Q1
#### Solution
En tout point P d'un milieu magnétique quelconque :

$$
\vec{B} = \mu_0(\vec{H} + \vec{M})
$$

Unités : $\vec{B}$ en tesla (T), $\vec{H}$ et $\vec{M}$ en ampères par mètre (A·m⁻¹).

### Q2
#### Solution
Un milieu magnétique est **linéaire** lorsque son aimantation est proportionnelle à l'excitation magnétique : $\vec{M} = \chi\vec{H}$, où $\chi$ est la susceptibilité magnétique (sans unité). On a alors :

$$
\vec{B} = \mu_0(1+\chi)\vec{H} = \mu_0\mu_r\vec{H}
$$

La **perméabilité relative** est $\mu_r = 1+\chi$ ; elle est sans unité (adimensionnée). Si $\mu_r \to \infty$ à $\vec{B}$ fini :

$$
\vec{H} = \frac{\vec{B}}{\mu_0\mu_r} \to \vec{0}
$$

Dans le modèle où $\mu_r$ est infinie, **l'excitation magnétique est nulle dans le matériau ferromagnétique**.

### Q3
#### Solution
$H_1$ est le **champ coercitif** de l'aimantation. Dans le cycle rectangulaire de la figure 3, l'aimantation rémanente $M_1$ est aussi l'aimantation à saturation. Les deux paliers de $M_a$ donnent pour $B_a$ deux droites de pente $\mu_0$.

$$
B_\pm(H_a)=\mu_0(H_a\pm M_1)
$$

Voici le cycle $B_a(H_a)$, représenté dans le cas $H_1<M_1$.

```text
                ↑ B_a     ╱
                │       ╱
                │     ●
                │   ↙ ↑
                │ ╱   │
         +B_r   ●     │
              ╱ │     │
            ↙   │     │
          ●     │     │
          ↓     │     │
──────────┼─────┼─────┼──────→ H_a
    −H_1  │     │     ↑ H_1
          │     │     ●
          │     │   ↗
          │     │ ╱
          │     ●  −B_r
          │   ╱ │
          ↓ ↗   │
          ●     │
        ╱       │
      ╱         │
```

Lorsque $H_a = 0$, les valeurs possibles de $B_a$ sont

$$
B_a = \pm\mu_0 M_1
$$

Ce sont les deux **inductions rémanentes** $\pm B_r$, avec $B_r = \mu_0 M_1$.

Sur la branche inférieure, lorsque $H_a$ croît jusqu'à $+H_1$, $M_a$ saute de $-M_1$ à $+M_1$.

Sur la branche supérieure, lorsque $H_a$ décroît jusqu'à $-H_1$, $M_a$ saute de $+M_1$ à $-M_1$.

Entre les deux, $M_a$ conserve la valeur acquise (hystérésis). On ne peut pas définir de perméabilité relative constante pour ce matériau : la relation $B(H)$ n'est ni linéaire ni univoque. Avec $\vec{M} = -M_1\vec{u}_x$ en fonctionnement nominal, la relation (1) est :

$$
B_a = \mu_0(H_a - M_1)
$$

### Q4
#### Solution
À l'interface entre le matériau ferromagnétique et l'air, les lignes de champ **côté air** sont **perpendiculaires à la surface** du fer. Les conditions de passage (en l'absence de courant libre surfacique) sont la continuité de la composante normale de $\vec{B}$ et celle de la composante tangentielle de $\vec{H}$.

Comme $\vec{H} = \vec{0}$ dans le fer ($\mu_r = \infty$), on a $H_{t,\text{air}} = 0$ à l'interface : dans l'air, $\vec{H}$ (donc $\vec{B} = \mu_0\vec{H}$) est normal à la surface, ce qui est compatible avec la continuité de $B_n$.

### Q5
#### Solution
Sur la figure 4, la plupart des lignes de champ restent dans le circuit et traversent l'entrefer. On néglige les quelques fuites et les effets de bord. Comme $\mathrm{div}\,\vec B=0$, le flux se conserve le long du tube de champ ainsi délimité.

En partant du noyau dans le sens $+\vec{u}_x$, on traverse l'entrefer vers l'extérieur, selon $+\vec{u}_r$, puis l'aimant selon $-\vec{u}_x$ (figure 2). Les normales orientées dans le sens du parcours donnent

$$
\phi_0 = -B_a S_a
$$

$$
\phi_0 = 2\pi R_b \ell_e B_e
$$

La surface de passage dans l'entrefer est $S_e=2\pi R_b\ell_e$ au rayon de la bobine. Pour $e\ll R_b$, elle varie peu sur l'épaisseur de l'entrefer, ce qui permet de traiter $B_e$ comme uniforme. On obtient la relation (2).

$$
\boxed{-B_a S_a = 2\pi R_b \ell_e B_e}
$$

### Q6
#### Solution
On oriente le contour $(\mathcal L)$ comme en Q5. Le courant libre enlacé est nul et $\vec H=\vec 0$ dans le fer. Dans la circulation de $\vec H$, la traversée radiale de l'entrefer contribue pour $H_e e$ et le retour dans l'aimant pour $-H_a\ell_a$. Le théorème d'Ampère donne la relation (3).

$$
\boxed{H_e e - H_a\ell_a = 0}
$$

### Q7
#### Solution
Dans l'air de l'entrefer, $B_e = \mu_0 H_e$. Des relations (2) et (3) :

$$
H_a = \frac{B_e}{\mu_0}\frac{e}{\ell_a} = -\frac{B_a S_a e}{2\pi R_b\ell_e\mu_0\ell_a}
$$

En reportant dans la relation (1), $B_a = \mu_0(H_a - M_1)$ :

$$
B_a\left(1 + \frac{S_a e}{2\pi R_b\ell_e\ell_a}\right) = -\mu_0 M_1
$$

$$
\boxed{B_a = -\frac{\mu_0 M_1}{1 + \dfrac{S_a e}{2\pi R_b\ell_e\ell_a}}}
$$

Application numérique : $S_a = \pi(\rho'^2 - \rho^2) = 2{,}7\pi\times10^{-3}\ \text{m}^2$ ;

$$
\frac{S_a e}{2\pi R_b\ell_e\ell_a} = \frac{2{,}7\times10^{-3}\times3\times10^{-3}}{2\times2\times10^{-2}\times6\times10^{-3}\times2\times10^{-2}} \simeq 1{,}69
$$

et $\mu_0 M_1 = 16\pi\times10^{-2} \approx 0{,}50$ T (avec $16\pi \simeq 50$). Donc :

$$
\boxed{B_a \approx -0{,}19\ \text{T}}
$$

### Q8
#### Solution
D'après la relation (2) :

$$
B_e = -\frac{B_a S_a}{2\pi R_b\ell_e} = -11{,}25\,B_a
$$

$$
\boxed{B_e = \frac{\mu_0 M_1 S_a}{S_e+S_a e/\ell_a} \approx +2{,}1\ \text{T}}
$$

### Q9
#### Solution
Au point de fonctionnement nominal ($M = -M_1$), la relation (3) donne $H_a = H_e e/\ell_a$, positif puisque $B_e > 0$ (car $H_e = B_e/\mu_0$). Sur le cycle idéalisé, l'état $M = -M_1$ exige $H_a < H_1$ (l'aimant n'a pas basculé au-delà du champ coercitif). La condition est donc :

$$
\boxed{H_1 > |H_a| = \frac{|B_e|\,e}{\mu_0\ell_a} \approx \frac{2{,}1\times3\times10^{-3}}{4\pi\times10^{-7}\times2\times10^{-2}} \approx 2{,}5\times10^{5}\ \text{A}\cdot\text{m}^{-1}}
$$

### Q10
#### Solution
Avec l'orientation de Q6, la normale au contour est $\vec u_\theta$. Le courant enlacé $I_{\mathrm{enl}}$ vérifie $|I_{\mathrm{enl}}|\leq N|i|$. Le théorème d'Ampère donne $H_e e-H_a\ell_a=I_{\mathrm{enl}}$. Tant que $M_a=-M_1$, les relations (1) et (2) donnent $H_a=M_1-B_e S_e/(\mu_0 S_a)$. Ainsi

$$
\frac{B_e}{\mu_0}\left(e+\ell_a\frac{S_e}{S_a}\right)=M_1\ell_a+I_{\mathrm{enl}}.
$$

En notant $B_{e0}$ le champ à courant nul, on obtient

$$
\frac{|B_e-B_{e0}|}{B_{e0}}=\frac{|I_{\mathrm{enl}}|}{M_1\ell_a}
\leq \frac{50}{4\times10^5\times 2\times10^{-2}}.
$$

La variation relative est donc **au plus de 0,625 %**. Le champ peut être traité comme constant si la marge par rapport à $H_1$ évite tout basculement de l'aimant.

## Partie II — Équations mécanique et électrique dans le cadre d'un modèle linéaire

### Q11
#### Solution
La force élémentaire de Laplace s'exerçant sur un conducteur filiforme parcouru par un courant d'intensité $i$ est $d\vec{F} = i\,d\vec{\ell}\wedge\vec{B}$. Pour un fil orienté de $A$ à $B$, la force totale s'écrit

$$
\vec F=i(t)\int_A^B d\vec\ell\wedge\vec B.
$$

En champ uniforme, elle se réduit à $i(t)\,\overrightarrow{AB}\wedge\vec B$. Ici, la direction du champ varie le long du fil. Sur une spire circulaire, $d\vec\ell=R_b\,d\theta\,\vec u_\theta$ et $\vec B=B_e\vec u_r$, d'où

$$
\vec{F}_{\text{spire}} = i\int_0^{2\pi} R_b\,d\theta\,\vec{u}_\theta\wedge B_e\vec{u}_r = -2\pi R_b B_e\,i\,\vec{u}_x
$$

Pour les $N$ spires, avec $\ell = 2\pi N R_b$ :

$$
\boxed{\vec{F}_L = -\ell B_e\,i\,\vec{u}_x}
$$

### Q12
#### Solution
Loi de la résultante dynamique appliquée à l'équipage mobile, projetée sur $\vec{u}_x$ (le poids est supposé orthogonal à $\vec{u}_x$) : $m\ddot{x} = -Kx - h\dot{x} - \ell B_e i$. L'équation (4) est :

$$
\boxed{m\ddot{x} + h\dot{x} + Kx = -\ell B_e i}
$$

### Q13
#### Solution
Lorsque l'équipage se déplace, les spires de la bobine coupent les lignes de champ de l'entrefer : le flux magnétique à travers le circuit varie au cours du mouvement, donc d'après la loi de Faraday il apparaît une f.e.m. induite $e = -d\Phi/dt$ (équivalent : la force de Lorentz $q\vec{v}\wedge\vec{B}$ sur les porteurs, avec $\vec{v} = \dot{x}\vec{u}_x$, crée un champ électromoteur le long du fil). Le flux propre $Li$ varie aussi lorsque le courant change, ce qui produit une f.e.m. d'auto-induction.

### Q14
#### Solution
L'énergie mécanique de l'équipage et du ressort est $E_m=(m\dot x^2+Kx^2)/2$. En multipliant (4) par $\dot x\,dt$, on obtient $dE_m=\delta W_L-h\dot x^2\,dt$. À température constante, les pertes par effet Joule et par frottement sont évacuées sous forme de chaleur. Le bilan du haut-parleur s'écrit donc

$$
ui\,dt=dE_{em}+dE_m+(Ri^2+h\dot x^2)\,dt.
$$

Après substitution de $dE_m$, il reste $(u-Ri)i\,dt=\delta W_L+dE_{em}$. Or $u-Ri=-e$ et $\delta W_{em}=-ei\,dt$, d'où la relation (5).

$$
\delta W_{em} = \delta W_L + dE_{em}
$$

### Q15
#### Solution
Avec $E_{em} \simeq \frac{1}{2}Li^2 + E_{em0}$, on a $dE_{em} = Li\,di$, et $\delta W_L = -\ell B_e i\dot{x}\,dt$. La relation (5) donne :

$$
-ei\,dt = -\ell B_e i\dot{x}\,dt + Li\,di
$$

$$
\boxed{e = \ell B_e\dot{x} - L\frac{di}{dt}}
$$

La loi d'Ohm généralisée $u = Ri - e$ donne l'équation électrique (6) :

$$
\boxed{u = Ri + L\frac{di}{dt} - \ell B_e\dot{x}}
$$

En régime sinusoïdal forcé de pulsation $\omega$ (représentations complexes soulignées) :

$$
\boxed{(K - m\omega^2 + jh\omega)\underline{x} = -\ell B_e\,\underline{i}} \qquad (4')
$$

$$
\boxed{\underline{u} = (R + jL\omega)\underline{i} - j\omega\ell B_e\,\underline{x}} \qquad (6')
$$

### Q16
#### Solution
En éliminant $\underline{x}$ entre (4′) et (6′) :

$$
\underline{u} = \left(R + jL\omega + \frac{j\omega(\ell B_e)^2}{K - m\omega^2 + jh\omega}\right)\underline{i}
$$

L'impédance motionnelle $Z_m = \dfrac{j\omega(\ell B_e)^2}{K-m\omega^2+jh\omega} = \dfrac{(\ell B_e)^2}{h + j(m\omega - K/\omega)}$ est celle d'un circuit RLC parallèle ($R_m = (\ell B_e)^2/h$, $L_m = (\ell B_e)^2/K$, $C_m = m/(\ell B_e)^2$) ; son module est maximal à la résonance $\omega_0 = 1/\sqrt{L_mC_m} = \sqrt{K/m}$, où $Z_m = R_m = (\ell B_e)^2/h \approx 25\ \Omega$.

Près du pic de la figure 6, on a $K/m=2\times10^5\ \text{s}^{-2}$, donc $\omega_0\simeq 450\ \text{rad/s}$ et $L\omega_0\simeq0{,}45\ \Omega\ll R=10{,}4\ \Omega$. En négligeant localement $jL\omega$, l'inégalité triangulaire donne

$$
|R+Z_m|\leq R+|Z_m|\leq R+R_m.
$$

Les deux égalités sont réalisées à $\omega_0$, car $Z_m$ y est réel positif et de module maximal. Le pic dans la gamme étudiée se situe donc à

$$
\boxed{f_0 = \frac{1}{2\pi}\sqrt{\frac{K}{m}} \approx 71\ \text{Hz}}
$$

## Partie III — Influence du rayonnement du haut-parleur

**III.A — Champ rayonné par une sphère pulsante**

### Q17
#### Solution
L'air est assimilé à un gaz parfait non visqueux, initialement au repos, de pression $p_0$ et de masse volumique $\rho_0$ uniformes. On néglige la pesanteur et on suppose les transformations isentropiques.

On écrit la pression totale $P=p_0+p$ et la masse volumique $\rho=\rho_0+\rho'$. La surpression $p$, la variation de masse volumique $\rho'$ et la vitesse du fluide $\vec v$ sont petites au sens où

$$
|p|\ll p_0,\qquad |\rho'|\ll\rho_0,\qquad \|\vec v\|\ll c,
$$

où $c$ est la célérité du son. On ne garde que les termes du premier ordre.

- Dans la conservation de la masse $\partial_t\rho+\mathrm{div}(\rho\vec v)=0$, on néglige le produit $\rho'\vec v$. Il reste $\partial_t\rho'+\rho_0\,\mathrm{div}\,\vec v=0$.
- Dans l'équation d'Euler, l'accélération convective $(\vec v\cdot\vec\nabla)\vec v$ et le produit $\rho'\partial_t\vec v$ sont du deuxième ordre. On obtient $\rho_0\partial_t\vec v=-\mathrm{grad}\,p$.
- La compressibilité isentropique au repos est $\chi_s=\rho_0^{-1}(\partial\rho/\partial P)_{s,0}$, où $s$ désigne l'entropie massique. Le développement au premier ordre à $s$ fixé donne $\rho'=\rho_0\chi_s p$.

En dérivant la continuité par rapport au temps et en prenant la divergence de l'équation d'Euler, on élimine la vitesse.

$$
\frac{\partial^2\rho'}{\partial t^2} = \Delta p
$$

$$
\rho_0\chi_s\frac{\partial^2 p}{\partial t^2} = \Delta p
$$

L'équation de d'Alembert s'écrit donc :

$$
\boxed{\Delta p - A\frac{\partial^2 p}{\partial t^2} = 0}
$$

avec

$$
\boxed{A = \rho_0\chi_s}
$$

et la célérité des ondes acoustiques est :

$$
\boxed{c = \frac{1}{\sqrt{\rho_0\chi_s}}}
$$

### Q18
#### Solution
Pour l'air assimilé à un gaz parfait diatomique, on prend $\gamma=c_p/c_v=7/5$. La loi de Laplace $P\rho^{-\gamma}=\text{constante}$ donne $\chi_s=1/(\gamma p_0)$. Avec $p_0/\rho_0=\mathcal R T_0/M$, où $\mathcal R$ est la constante des gaz parfaits et $M$ la masse molaire de l'air, on trouve

$$
c = \sqrt{\frac{\gamma\mathcal R T_0}{M}} = \sqrt{\frac{1{,}4\times(25/3)\times300}{29\times10^{-3}}}
\approx 347\ \text{m/s}.
$$

$$
\boxed{\lambda = \frac{c}{f} \approx \frac{347}{200}\ \text{m}\approx 1{,}74\ \text{m}}
$$

### Q19
#### Solution
Pour $\underline p = \dfrac{\underline A_1}{r}e^{j[\omega t - k(r-R_0)]}$, le laplacien radial donne $\Delta\underline p=\dfrac{1}{r}\dfrac{\partial^2(r\underline p)}{\partial r^2}=-k^2\underline p$ et $\partial^2\underline p/\partial t^2=-\omega^2\underline p$. L'équation de d'Alembert impose $k^2=\omega^2/c^2$. Pour l'onde sortante, la phase constante se déplace vers les $r$ croissants, donc

$$
\boxed{k = \frac{\omega}{c}}
$$

### Q20
#### Solution
L'équation d'Euler linéarisée, radiale, en représentation complexe : $j\omega\rho_0\underline{v} = -\partial\underline{p}/\partial r$. Avec $\underline{p} = \dfrac{\underline{A_1}}{r}e^{j[\omega t-k(r-R_0)]}$, on a $\partial\underline{p}/\partial r = -(jk + 1/r)\underline{p}$. La relation (7) est :

$$
\boxed{j\omega\rho_0\underline{v} = \left(jk + \frac{1}{r}\right)\underline{p}}
$$

soit $\underline{v} = \dfrac{\underline{p}}{\rho_0 c}\left(1 - \dfrac{j}{kr}\right)$. L'impédance acoustique :

$$
Z_a = \frac{\underline{p}}{\underline{v}} = \frac{\rho_0 c}{1 - j/(kr)}
$$

En champ lointain ($kr \gg 1$), $Z_a \approx \rho_0 c$ est essentiellement réelle (comportement d'onde plane). En champ proche ($kr \ll 1$), $Z_a \approx j\omega\rho_0 r$ est essentiellement imaginaire (charge inertielle).

### Q21
#### Solution
À $r=R_0$, la vitesse radiale du fluide égale celle de la surface. Les amplitudes complexes de la vitesse et de la pression y valent respectivement $Q_0/(4\pi R_0^2)$ et $\underline{A_1}/R_0$. Après simplification du facteur commun $e^{j\omega t}$ dans (7), on obtient

$$
\frac{Q_0}{4\pi R_0^2} = \frac{\underline{A_1}}{R_0\rho_0 c}\left(1 - \frac{j}{kR_0}\right)
$$

$$
\boxed{\underline{A_1} = \frac{\rho_0 c Q_0}{4\pi R_0\left(1 - \dfrac{j}{kR_0}\right)} = \frac{\rho_0\omega Q_0}{4\pi(kR_0 - j)}}
$$

La pression complète s'écrit alors

$$
\underline{p}(r,t)=\frac{\rho_0\omega Q_0}{4\pi r(kR_0-j)}\,e^{j[\omega t-k(r-R_0)]}.
$$

Pour un monopôle, $kR_0\ll 1$ entraîne $e^{jkR_0}\simeq1$ et $1/(kR_0-j)\simeq j$. Il vient

$$
\boxed{\underline{p}(r,t) = \frac{j\omega\rho_0 Q_0}{4\pi r}\,e^{j(\omega t - kr)}}
$$

### Q22
#### Solution
D'après (7) avec le champ du monopôle :

$$
\underline{v} = \frac{\underline{p}}{\rho_0 c}\left(1-\frac{j}{kr}\right) = \frac{Q_0}{4\pi r^2}(1+jkr)\,e^{j(\omega t-kr)}
$$

Le champ de vitesse complexe est radial. On vérifie $\underline{\vec V}=\underline v\,\vec u_r=-\mathrm{grad}\,\underline{\Phi}$ avec

$$
\boxed{\underline{\Phi}(r,t) = \frac{Q_0}{4\pi r}\,e^{j(\omega t-kr)}}
$$

car $-\partial\underline{\Phi}/\partial r = \dfrac{Q_0}{4\pi r^2}(1+jkr)e^{j(\omega t-kr)}$.

**III.B — Champ rayonné par un disque de rayon $R_d$ encastré dans un plan rigide infini**

### Q23
#### Solution
Le monopôle est une source ponctuelle à symétrie sphérique : à un instant donné, sa pression ne dépend que de $r$, le rayonnement est isotrope.

Le disque encastré est la superposition de monopôles élémentaires $dQ_0 = V\,dS$ répartis sur la surface. Les distances $r'$ de ces sources à $M$ dépendent de $\theta$. Les déphasages entre les termes $e^{-jkr'}$ varient donc avec la direction d'observation.

À distance fixée, l'amplitude de pression est proportionnelle à $|D(\theta)|$, fonction de $u=kR_d\sin\theta$ (figure 8). La directivité devient sensible dès que $R_d$ n'est plus négligeable devant $\lambda$.

### Q24
#### Solution
À $f = 200$ Hz, $k = 2\pi f/c \approx 3{,}6\ \text{m}^{-1}$. Dans le demi-espace d'émission, $u=kR_d\sin\theta$ vérifie

$$
0\leq u\leq kR_d\simeq 0{,}36.
$$

Sur la figure 8, $D$ décroît à peine sur cet intervalle, de $1$ à environ $0{,}98$. L'amplitude varie donc d'environ 2 % entre l'axe et le plan du disque.

Le disque est donc **très peu directif** à 200 Hz.

### Q25
#### Solution
En ajoutant $\underline F_{ra}=-Z_{ra}j\omega\underline x$ au second membre de (4′), on fait apparaître au premier membre le coefficient

$$
j\omega Z_{ra}=-\omega\rho_0 c S_d x_{ra}+j\omega\rho_0 c S_d r_{ra}.
$$

On l'identifie à $-m_{ra}\omega^2+j\omega h_{ra}$, ce qui revient à remplacer $m$ par $m+m_{ra}$ et $h$ par $h+h_{ra}$ avec

$$
\begin{aligned}
m_{ra} &= \frac{\rho_0 c S_d\,x_{ra}}{\omega},\\
h_{ra}(\omega) &= \rho_0 c S_d\,r_{ra}.
\end{aligned}
$$

Avec $r_{ra} \simeq \alpha^2/2$ et $x_{ra} \simeq 8\alpha/(3\pi)$, $\alpha = kR_d$, et $\rho_0 = 1{,}2\ \text{kg}\cdot\text{m}^{-3}$ :

$$
m_{ra} = \frac{8}{3\pi}\rho_0 S_d R_d = \frac{8}{3}\rho_0 R_d^3 \approx 3{,}2\times10^{-3}\ \text{kg}
$$

$$
h_{ra}(\omega) = \frac{\pi}{2}\rho_0 c\,k^2R_d^4 = \frac{\pi\rho_0\omega^2R_d^4}{2c}
$$

La masse ajoutée est indépendante de $\omega$ et le frottement croît comme $\omega^2$. À $f=200\ \text{Hz}$, soit $\omega=400\pi\ \text{rad/s}$, on trouve $h_{ra}\simeq0{,}86\ \text{N}\cdot\text{s}\cdot\text{m}^{-1}$.

Les rapports $m_{ra}/m\simeq5{,}5\ \%$ et $h_{ra}/h\simeq12\ \%$ indiquent une **influence modérée sur (4′) à 200 Hz**. On négligera cette correction en première approximation dans la suite.

**III.C — Puissance rayonnée par un haut-parleur en enceinte close**

### Q26
#### Solution
Sur la figure 10, $\vec u_x$ pointe vers l'extérieur de l'enceinte. Un déplacement positif augmente le volume d'air enfermé.

$$
V(x) = V_0 + S_d x
$$

On suppose la pression intérieure uniforme. La loi isentropique du gaz parfait $(p_0+p_i)V^\gamma=p_0V_0^\gamma$ donne, pour $|S_dx|\ll V_0$,

$$
\boxed{p_i=p_0\left[\left(1+\frac{S_dx}{V_0}\right)^{-\gamma}-1\right]\simeq -\gamma p_0\frac{S_d x}{V_0}}
$$

Une surpression intérieure positive pousse la membrane vers l'extérieur. La force correspondante est donc

$$
\boxed{\vec{F}_i = p_i S_d\,\vec{u}_x \simeq -\frac{\gamma p_0 S_d^2}{V_0}\,x\,\vec{u}_x}
$$

### Q27
#### Solution
$\vec{F}_i$ a la forme d'une force de rappel : sa prise en compte dans (4′) revient à remplacer $K$ par $K_1 = K + K_i$ avec :

$$
K_i = \frac{\gamma p_0 S_d^2}{V_0}
$$

Application numérique ($S_d = \pi R_d^2 = 0{,}01\pi\ \text{m}^2$, $\pi^2 \approx 10$) :

$$
\boxed{K_i = \frac{1{,}4\times10^{5}\times10^{-4}\pi^2}{0{,}05} \approx 2{,}8\times10^{3}\ \text{N}\cdot\text{m}^{-1}}
$$

La courbe $|Z|(f)$ de la figure 6 conserve son allure, mais son maximum est déplacé vers les fréquences plus élevées :

$$
\boxed{f_1 = \frac{1}{2\pi}\sqrt{\frac{K+K_i}{m}} = \frac{1}{2\pi}\sqrt{\frac{14{,}4\times10^{3}}{58\times10^{-3}}} \approx 79\ \text{Hz}}
$$

### Q28
#### Solution
Sur la figure 9, la courbe pleine atteint le voisinage de $1$ vers $\alpha=2$, puis oscille autour de $1$.

Pour le diagramme asymptotique, on raccorde le palier $r_{ra}\simeq 1$ au comportement de basse fréquence $r_{ra}\simeq\alpha^2/2$. Leur intersection vérifie $\alpha_2^2/2=1$, soit $\alpha_2=\sqrt{2}$. On propose donc

$$
f_2 = \frac{c\,\alpha_2}{2\pi R_d} \simeq \frac{347\sqrt{2}}{2\pi\times0{,}10}\ \text{Hz}
$$

$$
\boxed{f_2 \approx 7{,}8\times10^{2}\ \text{Hz}}
$$

### Q29
#### Solution
$R + jL\omega \approx R$ dès que $L\omega \ll R$, soit :

$$
f \ll \frac{R}{2\pi L} = \frac{10{,}4}{2\pi\times10^{-3}} \approx 1{,}7\times10^{3}\ \text{Hz}
$$

L'impédance électrique de la bobine est assimilable à sa résistance pour $f \ll 1{,}7$ kHz (en pratique à quelques centaines de hertz).

### Q30
#### Solution
Avec $R+jL\omega \approx R$ et $K_1 = K + K_i$ : $\underline{u} = R\underline{i} - j\omega\ell B_e\underline{x}$ et $(K_1 - m\omega^2 + jh\omega)\underline{x} = -\ell B_e\underline{i}$. En éliminant $\underline{i}$ et $\underline{x} = \underline{v}/(j\omega)$ :

$$
\boxed{\underline{v} = \frac{-j\omega\ell B_e\,\underline{u}}{R(K_1 - m\omega^2 + jh\omega) + j\omega(\ell B_e)^2}}
$$

### Q31
#### Solution
$$
|\underline{v}|^2 = \frac{\omega^2(\ell B_e)^2|\underline{u}|^2}{R^2(K_1-m\omega^2)^2 + \omega^2(Rh+(\ell B_e)^2)^2}
$$

- à basse fréquence ($\omega \ll \omega_1 = \sqrt{K_1/m}$) : $|\underline{v}|^2 \propto \omega^2$, pente **+20 dB/décade** ;
- à haute fréquence ($\omega\gg\omega_1$), $|\underline{v}|^2 \propto 1/\omega^2$, pente **−20 dB/décade** ;
- les asymptotes se coupent lorsque les termes dominants du dénominateur $R^2K_1^2$ et $R^2m^2\omega^4$ sont égaux. Ainsi $\omega_1=\sqrt{K_1/m}$, soit **$f_1\approx 79$ Hz**.

Pour $r_{ra}$ : $r_{ra} \simeq \alpha^2/2 \propto \omega^2$ pour $f < f_2$ (pente **+20 dB/décade**), constante pour $f > f_2$ (pente **0**) ; fréquence de coupure $f_2 \approx 780$ Hz.

### Q32
#### Solution
$P_{ra} = \dfrac{1}{2}\rho_0 c S_d r_{ra}|\underline{v}|^2$, donc $10\log P_{ra} = 10\log r_{ra} + 10\log|\underline{v}|^2 + \text{constante}$. Les pentes asymptotiques de $10\log P_{ra}$ en fonction de $\log f$ sont :

- $f < f_1$ : $+20 + 20 = \mathbf{+40}$ dB/décade ;
- $f_1 < f < f_2$ : $-20 + 20 = \mathbf{0}$ dB/décade (plateau) ;
- $f > f_2$ : $-20 + 0 = \mathbf{-20}$ dB/décade.

Avec $f_1 \approx 79$ Hz et $f_2 \approx 780$ Hz, le plateau de puissance du diagramme asymptotique donne la bande passante estimée

$$
\boxed{f \in [f_1,\, f_2] \approx [80\ \text{Hz},\ 780\ \text{Hz}]}
$$

Cette estimation vaut dans le modèle de Q30. Près de $f_2$, le rapport $2\pi f_2 L/R\simeq0{,}47$ rend l'approximation de Q29 moins précise. La borne haute est donc indicative.

## Bilan

- **Partie I** : $\vec{B} = \mu_0(\vec{H}+\vec{M})$ ; $\vec{H} = \vec{0}$ dans un matériau de $\mu_r = \infty$, d'où des lignes de champ normales au fer.
  La conservation du flux et le théorème d'Ampère sur le circuit magnétique donnent $B_a \approx -0{,}19$ T et $B_e \approx +2{,}1$ T ; condition $H_1 > 2{,}5\times10^{5}$ A·m⁻¹ ; la fluctuation du champ due au courant ($N = 50$, $|i| \leq 1$ A) ne dépasse pas 0,625 % tant que l'aimantation ne bascule pas.
- **Partie II** : force de Laplace $\vec{F}_L = -\ell B_e i\,\vec{u}_x$ ; équations (4) $m\ddot{x}+h\dot{x}+Kx = -\ell B_e i$ et (6) $u = Ri + L\frac{di}{dt} - \ell B_e\dot{x}$ ; impédance motionnelle (RLC parallèle) et résonance $f_0 = \frac{1}{2\pi}\sqrt{K/m} \approx 71$ Hz.
- **Partie III** : acoustique linéaire ($\Delta p - \rho_0\chi_s\ddot{p} = 0$, $c = 1/\sqrt{\rho_0\chi_s} \approx 347$ m/s, $\lambda \approx 1{,}74$ m à 200 Hz) ; monopôle $\underline{p} = \frac{j\omega\rho_0 Q_0}{4\pi r}e^{j(\omega t-kr)}$ ; disque très peu directif à 200 Hz ($kR_d \approx 0{,}36$).
  Masse et frottement de rayonnement ajoutés ($m_{ra} \approx 3{,}2$ g, $h_{ra} \propto \omega^2$) ; enceinte close ($K_i \approx 2{,}8\times10^{3}$ N·m⁻¹, $f_1 \approx 79$ Hz) ; diagramme de $P_{ra}$ : +40 dB/déc, plateau, −20 dB/déc, bande passante $\approx [80, 780]$ Hz.
