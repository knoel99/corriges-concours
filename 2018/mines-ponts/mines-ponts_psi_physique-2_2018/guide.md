# Mines-Ponts PSI — Physique 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/da7859ecfb18ee6cd62899b3cc6fa5bde3c977ad#diff-3ed6693b5fd6bcb538e343af4bd6b84386ed9d716e6f5c82eb92b4e2bdaccd91) |

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts 2018, filière PSI (durée 4 h, calculatrice et tout dispositif électronique interdits). Le sujet, « Étude d'un transducteur électrodynamique », propose une modélisation complète du **haut-parleur électrodynamique** : on y calcule d'abord le champ magnétique créé par l'aimant permanent dans l'entrefer où siège la bobine, puis on établit les équations couplées mécanique et électrique de l'équipage mobile, et enfin on évalue l'influence du rayonnement acoustique de la membrane sur le comportement du haut-parleur.

**Découpage et notions mobilisées** — trois parties largement indépendantes, 32 questions :

- **Partie I — Champ magnétique dans l'entrefer (Q1–Q10)** : électromagnétisme des milieux magnétiques (relation $\vec{B} = \mu_0(\vec{H}+\vec{M})$, perméabilité relative, modèle $\mu_r = \infty$), cycle d'hystérésis idéalisé d'un aimant dur (champ coercitif, rémanence), conditions de passage à l'interface fer/air, conservation du flux, théorème d'Ampère appliqué au circuit magnétique ;
- **Partie II — Modèle linéaire mécanique/électrique (Q11–Q16)** : force de Laplace sur la bobine, principe fondamental de la dynamique, bilan d'énergie et f.e.m. induite, régime sinusoïdal forcé, impédance motionnelle (équivalent RLC parallèle) et fréquence de résonance ;
- **Partie III — Rayonnement (Q17–Q32)** : acoustique linéaire (équation de d'Alembert, célérité), sphère pulsante et monopôle, disque encastré dans un plan rigide et facteur de directivité, impédance de rayonnement (masse et frottement de rayonnement), enceinte close (raideur acoustique), diagramme asymptotique de la puissance rayonnée et bande passante.

**Difficulté et gestion du temps** : 4 h pour 32 questions, soit environ 7 minutes par question en moyenne. Les parties sont indépendantes : en cas de blocage, passer à la suite. **Questions abordables à ne pas manquer** : Q1–Q2 (cours), Q11–Q12 (Laplace + PFD), Q17–Q19 (acoustique, très guidées), Q24, Q26, Q29 (calculs directs), Q31–Q32 (lecture de pentes). Les questions de calcul numérique (Q7–Q8, Q16, Q18, Q25, Q27–Q28) rapportent vite des points.

## Partie I — Calcul du champ magnétique dans l'entrefer

Cette partie fait déterminer le point de fonctionnement de l'aimant permanent dans le circuit magnétique, puis le champ dans l'entrefer. **Rappels de cours** : dans tout milieu, $\vec{B} = \mu_0(\vec{H}+\vec{M})$ ; un milieu linéaire vérifie $\vec{M} = \chi\vec{H}$ donc $\vec{B} = \mu_0\mu_r\vec{H}$ avec $\mu_r = 1+\chi$ (sans unité).

Si $\mu_r \to \infty$ à $\vec{B}$ fini, $\vec{H} \to \vec{0}$ dans le matériau.

Conditions de passage à une interface sans courant libre surfacique : continuité de $B_n$ et de $H_t$. Le flux de $\vec{B}$ se conserve dans un tube de champ ; le théorème d'Ampère s'applique le long d'une ligne de champ fermée, avec $\vec{H} = \vec{0}$ dans le fer.

### Q1
> [!INDICATION]
> Quelle relation fondamentale lie en tout point d'un milieu magnétique les trois vecteurs $\vec{B}$, $\vec{H}$ et $\vec{M}$ ?

> [!INDICATION]
> Quelles sont les unités SI de $\vec{B}$, de $\vec{H}$ et de $\vec{M}$ ?

#### Solution
En tout point P d'un milieu magnétique quelconque :

$$
\vec{B} = \mu_0(\vec{H} + \vec{M})
$$

Unités : $\vec{B}$ en tesla (T), $\vec{H}$ et $\vec{M}$ en ampères par mètre (A·m⁻¹).

### Q2
> [!INDICATION]
> Définition d'un milieu magnétique linéaire : quelle proportionnalité entre $\vec{M}$ et $\vec{H}$ ?

> [!INDICATION]
> On écrit $\vec{B} = \mu_0\mu_r\vec{H}$ : exprimer $\mu_r$ en fonction de la susceptibilité $\chi$, et donner son unité.

> [!INDICATION]
> Si $\mu_r \to \infty$ tandis que $\vec{B}$ reste fini, que devient $\vec{H}$ dans le matériau ?

#### Solution
Un milieu magnétique est **linéaire** lorsque $\vec{M} = \chi\vec{H}$, avec $\chi$ susceptibilité magnétique sans unité. Alors :

$$
\vec{B} = \mu_0(1+\chi)\vec{H} = \mu_0\mu_r\vec{H}
$$

La **perméabilité relative** $\mu_r = 1+\chi$ est sans unité (adimensionnée). Si $\mu_r \to \infty$ à $\vec{B}$ fini :

$$
\vec{H} = \frac{\vec{B}}{\mu_0\mu_r} \to \vec{0}
$$

Dans le modèle $\mu_r = \infty$, **l'excitation magnétique est nulle dans le matériau ferromagnétique**.

### Q3
> [!INDICATION]
> Sur la figure 3, repérer le seuil de basculement et la valeur du palier d'aimantation. Que devient chaque palier lorsqu'on passe de $M_a$ à $B_a$ ?

> [!INDICATION]
> À $H_a = 0$, quelles valeurs de $B_a = \mu_0(H_a + M_a)$ peut-on obtenir selon l'histoire de l'aimant, et comment les nomme-t-on ?

> [!INDICATION]
> Décrire le cycle selon les variations de $H_a$ (sauts de $M_a$ en $\pm H_1$). Peut-on définir un $\mu_r$ pour ce matériau ? Écrire la relation (1) lorsque $M_a = -M_1$.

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

Ce sont les deux **inductions rémanentes** $\pm B_r$ avec $B_r = \mu_0 M_1$.

Sur la branche inférieure, quand $H_a$ croît jusqu'à $+H_1$, $M_a$ saute de $-M_1$ à $+M_1$.

Sur la branche supérieure, quand $H_a$ décroît jusqu'à $-H_1$, $M_a$ saute de $+M_1$ à $-M_1$.

Entre les deux, $M_a$ garde la valeur acquise (hystérésis). La relation $B(H)$ n'étant ni linéaire ni univoque, **on ne peut pas définir de perméabilité relative constante** pour ce matériau. Avec $\vec{M} = -M_1\vec{u}_x$, la relation (1) est :

$$
B_a = \mu_0(H_a - M_1)
$$

### Q4
> [!INDICATION]
> Dans le fer de $\mu_r = \infty$, que vaut $\vec{H}$ ? En déduire la composante tangentielle de $\vec{H}$ côté air à l'interface (condition de passage, sans courant libre surfacique).

> [!INDICATION]
> Quelle est alors la direction des lignes de champ côté air ? Cette conclusion est-elle compatible avec la continuité de la composante normale de $\vec{B}$ ?

#### Solution
À l'interface fer/air, les lignes de champ **côté air** sont **perpendiculaires à la surface** du matériau ferromagnétique. En effet $\vec{H} = \vec{0}$ dans le fer, donc $H_{t,\text{air}} = H_{t,\text{fer}} = 0$ à l'interface (continuité de $H_t$ en l'absence de courant libre surfacique) : dans l'air, $\vec{H}$ — donc $\vec{B} = \mu_0\vec{H}$ — est normal à la surface. C'est compatible avec la continuité de $B_n$, qui assure le passage des lignes d'un milieu à l'autre.

> [!METHODE]
> Retenir : un matériau de $\mu_r \to \infty$ se comporte comme un « conducteur » des lignes de champ, qui en sortent perpendiculairement (analogie électrostatique avec un conducteur parfait).

### Q5
> [!INDICATION]
> Sur la figure 4, comparer le nombre de lignes qui passent par l'entrefer à celui des lignes de fuite. Quelle propriété du flux magnétique peut-on alors exploiter ?

> [!INDICATION]
> Suivre le flux orienté par $\vec{u}_x$ dans le noyau. Dans quels sens traverse-t-il la section de l'aimant puis la surface cylindrique de l'entrefer ?

> [!INDICATION]
> Justifier que la composante radiale $B_e$ est quasi uniforme dans l'entrefer ($e \ll a$, $e \ll b$, $e \ll R_b$) et en déduire la relation (2) entre $B_a$ et $B_e$.

#### Solution
Sur la figure 4, la plupart des lignes de champ restent dans le circuit et traversent l'entrefer. On néglige les quelques fuites et les effets de bord. Comme $\mathrm{div}\,\vec B=0$, le flux se conserve le long du tube de champ ainsi délimité.

En partant du noyau dans le sens $+\vec{u}_x$, on traverse l'entrefer vers l'extérieur, selon $+\vec{u}_r$, puis l'aimant selon $-\vec{u}_x$ (figure 2). Les normales orientées dans le sens du parcours donnent

$$
\phi_0 = -B_a S_a
$$

$$
\phi_0 = 2\pi R_b\ell_e B_e
$$

La surface de passage dans l'entrefer est $S_e=2\pi R_b\ell_e$ au rayon de la bobine. Pour $e\ll R_b$, elle varie peu sur l'épaisseur de l'entrefer, ce qui permet de traiter $B_e$ comme uniforme. On obtient la relation (2).

$$
\boxed{-B_a S_a = 2\pi R_b \ell_e B_e}
$$

### Q6
> [!INDICATION]
> Appliquer le théorème d'Ampère au contour (L) de la figure 2 (ligne de champ fermée) : quel courant enlacé dans cette partie ? Que vaut $\vec{H}$ dans le fer ?

> [!INDICATION]
> Orienter le contour en montant dans le noyau. Comparer le sens de parcours dans l'aimant et dans l'entrefer aux vecteurs de base utilisés pour $H_a$ et $H_e$.

#### Solution
On oriente le contour $(\mathcal L)$ comme en Q5. Le courant libre enlacé est nul et $\vec H=\vec 0$ dans le fer. Dans la circulation de $\vec H$, la traversée radiale de l'entrefer contribue pour $H_e e$ et le retour dans l'aimant pour $-H_a\ell_a$. Le théorème d'Ampère donne la relation (3).

$$
\boxed{H_e e - H_a\ell_a = 0}
$$

### Q7
> [!INDICATION]
> Éliminer $H_e$ et $B_e$ entre les relations (1), (2), (3), en utilisant $B_e = \mu_0 H_e$ (air, $\mu_r = 1$).

> [!INDICATION]
> Obtenir $B_a$ en fonction de $M_1$ et des paramètres géométriques. Application numérique avec $16\pi \simeq 50$ : calculer d'abord $S_a = \pi(\rho'^2-\rho^2)$, puis le rapport $\dfrac{S_a e}{2\pi R_b\ell_e\ell_a}$.

#### Solution
De (2) et (3), avec $B_e = \mu_0 H_e$ :

$$
H_a = \frac{B_e}{\mu_0}\frac{e}{\ell_a} = -\frac{B_a S_a e}{2\pi R_b\ell_e\mu_0\ell_a}
$$

En reportant dans (1) :

$$
B_a\left(1 + \frac{S_a e}{2\pi R_b\ell_e\ell_a}\right) = -\mu_0 M_1
$$

$$
\boxed{B_a = -\frac{\mu_0 M_1}{1 + \dfrac{S_a e}{2\pi R_b\ell_e\ell_a}}}
$$

Application numérique : $S_a = \pi(\rho'^2-\rho^2) = 2{,}7\pi\times10^{-3}\ \text{m}^2$ ;

$$
\frac{S_a e}{2\pi R_b\ell_e\ell_a} = \frac{2{,}7\times10^{-3}\times3\times10^{-3}}{2\times2\times10^{-2}\times6\times10^{-3}\times2\times10^{-2}} \simeq 1{,}69
$$

et $\mu_0 M_1 = 16\pi\times10^{-2} \approx 0{,}50$ T. Donc :

$$
\boxed{B_a \approx -0{,}19\ \text{T}}
$$

> [!PIEGE]
> La relation (1) montre que $B_a$ est négatif lorsque $H_a<M_1$. Ici, le facteur au dénominateur de Q7 est supérieur à 1, donc $-\mu_0 M_1<B_a<0$ et $0<H_a<M_1$. Le champ dans l'aimant a le même sens que l'aimantation.

### Q8
> [!INDICATION]
> Réexprimer $B_e$ à l'aide de la relation (2) : faire apparaître le rapport de concentration $\dfrac{S_a}{2\pi R_b\ell_e} = \dfrac{\rho'^2-\rho^2}{2R_b\ell_e}$.

> [!INDICATION]
> Application numérique.

#### Solution
D'après (2) :

$$
B_e = -\frac{B_a S_a}{2\pi R_b\ell_e} = -11{,}25\,B_a
$$

$$
\boxed{B_e = \frac{\mu_0 M_1 S_a}{S_e+S_a e/\ell_a} \approx +2{,}1\ \text{T}}
$$

> [!METHODE]
> Le facteur $S_a/(2\pi R_b\ell_e) \approx 11$ est un facteur de concentration de flux : la section de l'entrefer étant beaucoup plus petite que celle de l'aimant, le champ y est amplifié.

### Q9
> [!INDICATION]
> Au point de fonctionnement nominal, quels sont les signes de $H_e$ puis de $H_a$ d'après Q8 et la relation (3) ?

> [!INDICATION]
> Sur le cycle idéalisé de Q3, à quelle condition l'état $M = -M_1$ est-il possible pour cette valeur de $H_a$ ? Exprimer cette condition avec $B_e$, $e$, $\mu_0$, $\ell_a$, puis application numérique.

#### Solution
Au point nominal, (3) donne $H_a = H_e e/\ell_a > 0$ puisque $H_e = B_e/\mu_0 > 0$. Sur le cycle, l'état $M = -M_1$ exige $H_a < H_1$ (l'aimant n'a pas basculé au-delà du champ coercitif) :

$$
\boxed{H_1 > |H_a| = \frac{|B_e|\,e}{\mu_0\ell_a} \approx \frac{2{,}1\times3\times10^{-3}}{4\pi\times10^{-7}\times2\times10^{-2}} \approx 2{,}5\times10^{5}\ \text{A}\cdot\text{m}^{-1}}
$$

### Q10
> [!INDICATION]
> Reprendre le théorème d'Ampère sur $(\mathcal L)$ avec la bobine alimentée. Comment majorer le courant enlacé en valeur absolue ?

> [!INDICATION]
> Tant que l'aimantation reste sur le même palier, utiliser les relations (1) et (2) pour exprimer les deux excitations en fonction de $B_e$. Comparer les contributions de la bobine et de l'aimant.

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

Cette partie établit le modèle couplé du haut-parleur : force de Laplace, équation mécanique, f.e.m. induite, équation électrique, puis impédance en régime sinusoïdal. **Rappels de cours** : force de Laplace $d\vec{F} = i\,d\vec{\ell}\wedge\vec{B}$ ; PFD ; loi de Faraday $e = -d\Phi/dt$ ; en sinusoïdal forcé, $\underline{\dot{x}} = j\omega\underline{x}$. En éliminant la variable mécanique entre les deux équations, on fait apparaître une impédance motionnelle, équivalente à un circuit RLC parallèle dont le module passe par un maximum à la résonance mécanique $\omega_0 = \sqrt{K/m}$.

### Q11
> [!INDICATION]
> Comment passer de la force de Laplace élémentaire à la force totale quand le champ varie le long du fil ?

> [!INDICATION]
> Sur une spire de rayon $R_b$, poser $d\vec{\ell} = R_b\,d\theta\,\vec{u}_\theta$. Calculer le produit vectoriel avec $B_e\vec u_r$ en respectant l'ordre des vecteurs. Intégrer sur $[0,2\pi]$, puis sommer sur les $N$ spires.

#### Solution
La force élémentaire de Laplace est $d\vec{F} = i\,d\vec{\ell}\wedge\vec{B}$. Pour un fil orienté de $A$ à $B$, la force totale s'écrit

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
> [!INDICATION]
> Appliquer la loi de la résultante dynamique à l'équipage mobile projetée sur $\vec{u}_x$ : quelles forces s'exercent (rappel du spider, frottement fluide, Laplace) ? Le poids intervient-il sur $\vec{u}_x$ ?

#### Solution
$m\ddot{x} = -Kx - h\dot{x} - \ell B_e i$ (le poids est orthogonal à $\vec{u}_x$). L'équation (4) est :

$$
\boxed{m\ddot{x} + h\dot{x} + Kx = -\ell B_e i}
$$

### Q13
> [!INDICATION]
> Pourquoi le flux magnétique à travers le circuit de la bobine varie-t-il lorsque l'équipage se déplace ? Invoquer la loi de Faraday (ou la force de Lorentz sur les porteurs).

#### Solution
Lorsque l'équipage se déplace, les spires coupent les lignes de champ de l'entrefer : le flux à travers le circuit varie, donc il apparaît une f.e.m. induite $e = -d\Phi/dt$ (équivalent : la force de Lorentz $q\vec{v}\wedge\vec{B}$ avec $\vec{v} = \dot{x}\vec{u}_x$ crée un champ électromoteur le long du fil). Le flux propre $Li$ varie aussi lorsque le courant change, ce qui produit une f.e.m. d'auto-induction.

### Q14
> [!INDICATION]
> Multiplier (4) par $\dot x\,dt$ pour isoler le travail de la force de Laplace. Dans le bilan total, distinguer l'effet Joule et le frottement mécanique. Que vaut $(u-Ri)i\,dt$ d'après la loi d'Ohm généralisée ?

#### Solution
L'énergie mécanique de l'équipage et du ressort est $E_m=(m\dot x^2+Kx^2)/2$. En multipliant (4) par $\dot x\,dt$, on obtient $dE_m=\delta W_L-h\dot x^2\,dt$. À température constante, les pertes par effet Joule et par frottement sont évacuées sous forme de chaleur. Le bilan du haut-parleur s'écrit donc

$$
ui\,dt=dE_{em}+dE_m+(Ri^2+h\dot x^2)\,dt.
$$

Après substitution de $dE_m$, il reste $(u-Ri)i\,dt=\delta W_L+dE_{em}$. Or $u-Ri=-e$ et $\delta W_{em}=-ei\,dt$, d'où la relation (5).

$$
\delta W_{em} = \delta W_L + dE_{em} \qquad (5)
$$

### Q15
> [!INDICATION]
> Dans (5), remplacer $dE_{em}$ par $Li\,di$ (avec $E_{em} \simeq \frac{1}{2}Li^2 + E_{em0}$) et $\delta W_L$ par $-\ell B_e i\dot{x}\,dt$ : en déduire $e$.

> [!INDICATION]
> Écrire alors la loi d'Ohm généralisée $u = Ri - e$ (équation (6)), puis passer en représentation complexe (équations (4′) et (6′)).

#### Solution
$-ei\,dt = -\ell B_e i\dot{x}\,dt + Li\,di$, donc :

$$
\boxed{e = \ell B_e\dot{x} - L\frac{di}{dt}}
$$

La loi d'Ohm généralisée donne (6) :

$$
\boxed{u = Ri + L\frac{di}{dt} - \ell B_e\dot{x}}
$$

En régime sinusoïdal forcé de pulsation $\omega$ :

$$
\boxed{(K - m\omega^2 + jh\omega)\underline{x} = -\ell B_e\,\underline{i}} \qquad (4')
$$

$$
\boxed{\underline{u} = (R + jL\omega)\underline{i} - j\omega\ell B_e\,\underline{x}} \qquad (6')
$$

> [!PIEGE]
> Avec le sens du courant de la figure 5 et $B_e>0$, une intensité positive donne une force de Laplace dirigée selon $-\vec u_x$. Vérifier les signes en multipliant (4) par $\dot x$ et (6) par $i$ puis en ramenant les termes de couplage du même côté. Ils doivent se compenser dans le bilan global.

### Q16
> [!INDICATION]
> Éliminer $\underline{x}$ entre (4′) et (6′) pour obtenir $Z = \underline{u}/\underline{i} = R + jL\omega + Z_m$ : quelle expression de $Z_m$ ?

> [!INDICATION]
> Montrer que $Z_m = \dfrac{(\ell B_e)^2}{h + j(m\omega - K/\omega)}$ est l'impédance d'un RLC parallèle ($R_m = (\ell B_e)^2/h$, $L_m = (\ell B_e)^2/K$, $C_m = m/(\ell B_e)^2$) : à quelle pulsation son module est-il maximal ?

> [!INDICATION]
> Estimer $L\omega$ au voisinage du pic de la figure 6. Une fois la réactance de la bobine négligée, dans quel cas l'inégalité triangulaire pour $R+Z_m$ devient-elle une égalité ?

#### Solution
En éliminant $\underline{x}$ :

$$
\underline{u} = \left(R + jL\omega + \frac{j\omega(\ell B_e)^2}{K - m\omega^2 + jh\omega}\right)\underline{i}
$$

avec $Z_m = \dfrac{(\ell B_e)^2}{h + j(m\omega - K/\omega)}$. C'est l'impédance d'un circuit RLC parallèle de composants $R_m = (\ell B_e)^2/h \approx 25\ \Omega$, $L_m = (\ell B_e)^2/K$, $C_m = m/(\ell B_e)^2$ ; son module est maximal à la résonance $\omega_0 = 1/\sqrt{L_mC_m} = \sqrt{K/m}$, où $Z_m = R_m$.

Près du pic de la figure 6, on a $K/m=2\times10^5\ \text{s}^{-2}$, donc $\omega_0\simeq 450\ \text{rad/s}$ et $L\omega_0\simeq0{,}45\ \Omega\ll R=10{,}4\ \Omega$. En négligeant localement $jL\omega$, l'inégalité triangulaire donne

$$
|R+Z_m|\leq R+|Z_m|\leq R+R_m.
$$

Les deux égalités sont réalisées à $\omega_0$, car $Z_m$ y est réel positif et de module maximal. Le pic dans la gamme étudiée se situe donc à

$$
\boxed{f_0 = \frac{1}{2\pi}\sqrt{\frac{K}{m}} \approx \frac{450}{2\pi} \approx 71\ \text{Hz}}
$$

> [!METHODE]
> Le pic d'impédance révèle la résonance mécanique. L'énoncé précise que la bande d'utilisation du haut-parleur se situe là où l'impédance reste proche de son minimum.

## Partie III — Influence du rayonnement du haut-parleur

Cette partie quantifie le rayonnement acoustique de la membrane et son effet en retour sur l'équipage mobile. **Rappels de cours** : en acoustique linéaire (petites perturbations, fluide parfait, isentropique), la surpression vérifie l'équation de d'Alembert $\Delta p - \frac{1}{c^2}\ddot{p} = 0$ avec $c = 1/\sqrt{\rho_0\chi_s}$ ; pour un gaz parfait $c = \sqrt{\gamma \mathcal R T/M}$.

En coordonnées sphériques, pour un champ radial $U(r)$ : $\Delta U = \frac{1}{r}\frac{\partial^2(rU)}{\partial r^2}$ et $\mathrm{grad}\,U = \frac{\partial U}{\partial r}\vec{u}_r$.

Une onde sortante en $r$ s'écrit $\frac{A}{r}e^{j(\omega t - kr)}$ avec $k = \omega/c$. Le monopôle (source ponctuelle de débit d'amplitude $Q_0$) rayonne $\underline{p} = \frac{j\omega\rho_0 Q_0}{4\pi r}e^{j(\omega t-kr)}$.

**III.A — Champ rayonné par une sphère pulsante**

### Q17
> [!INDICATION]
> Quelles sont les hypothèses de l'acoustique linéaire (ordres de grandeur des perturbations, fluide, transformations) ?

> [!INDICATION]
> Écrire les trois équations linéarisées : continuité, Euler, relation isentropique entre $p$ et $\rho'$ (définir $\chi_s$).

> [!INDICATION]
> Les combiner (dériver la continuité par rapport au temps, prendre la divergence d'Euler) pour obtenir l'équation de d'Alembert sur $p$ : identifier $A$ et la célérité $c$.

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

$$
\boxed{\Delta p - A\frac{\partial^2 p}{\partial t^2} = 0}
$$

avec

$$
\boxed{A = \rho_0\chi_s}
$$

$$
\boxed{c = \frac{1}{\sqrt{\rho_0\chi_s}}}
$$

### Q18
> [!INDICATION]
> Pour un gaz parfait, déduire $\chi_s$ de la loi de Laplace $P\rho^{-\gamma}=\text{constante}$. Éliminer ensuite $\rho_0$ à l'aide de l'équation d'état.

> [!INDICATION]
> Utiliser la constante des gaz parfaits fournie, $\mathcal R=25/3\ \text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$, et modéliser l'air comme un gaz diatomique. Relier ensuite la longueur d'onde à la fréquence.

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
> [!INDICATION]
> Calculer le laplacien radial de la forme proposée $\underline{p} = \frac{\underline A_1}{r}e^{j[\omega t-k(r-R_0)]}$ (utiliser le laplacien radial donné en formulaire), et $\partial^2\underline p/\partial t^2$. Injecter dans l'équation de d'Alembert.

#### Solution
$\Delta \underline p = \frac{1}{r}\frac{\partial^2(r\underline p)}{\partial r^2} = -k^2 \underline p$ et $\partial^2\underline p/\partial t^2 = -\omega^2 \underline p$. L'équation de d'Alembert impose $k^2 = \omega^2/c^2$, soit pour une onde sortante :

$$
\boxed{k = \frac{\omega}{c}}
$$

### Q20
> [!INDICATION]
> Écrire l'équation d'Euler linéarisée radiale en complexe : $j\omega\rho_0\underline{v} = -\partial\underline{p}/\partial r$, et calculer $\partial\underline{p}/\partial r$ pour la forme de Q19.

> [!INDICATION]
> En déduire la relation (7), puis $Z_a = \underline{p}/\underline{v}$. Discuter les limites $kr \gg 1$ et $kr \ll 1$.

#### Solution
L'équation d'Euler donne $j\omega\rho_0\underline{v}=-\partial\underline{p}/\partial r$. Comme $\partial\underline{p}/\partial r = -(jk + 1/r)\underline{p}$, la relation (7) est :

$$
\boxed{j\omega\rho_0\underline{v} = \left(jk + \frac{1}{r}\right)\underline{p}}
$$

soit $\underline{v} = \frac{\underline{p}}{\rho_0 c}(1 - \frac{j}{kr})$, et :

$$
Z_a = \frac{\underline{p}}{\underline{v}} = \frac{\rho_0 c}{1 - j/(kr)}
$$

En champ lointain ($kr \gg 1$) : $Z_a \approx \rho_0 c$, essentiellement réelle (onde progressive, charge résistive). En champ proche ($kr \ll 1$) : $Z_a \approx j\omega\rho_0 r$, essentiellement imaginaire (charge inertielle, l'air « colle » à la sphère).

### Q21
> [!INDICATION]
> Écrire la continuité de la vitesse en $r=R_0$ en mettant le facteur $e^{j\omega t}$ en évidence des deux côtés. Utiliser (7) pour déterminer $\underline{A_1}$.

> [!INDICATION]
> Dans la limite monopôle ($R_0 \ll \lambda$, $kR_0 \ll 1$), simplifier $\underline{A_1}$ et retrouver le champ du monopôle.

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
\boxed{\underline{p}(r,t) = \frac{j\omega\rho_0 Q_0}{4\pi r}\,e^{j(\omega t-kr)}}
$$

### Q22
> [!INDICATION]
> Partir de (7) avec le $\underline{p}$ du monopôle : simplifier $\frac{1}{\rho_0 c}(1-\frac{j}{kr})\times j\omega\rho_0$ (penser que $k = \omega/c$).

> [!INDICATION]
> Le potentiel $\underline{\Phi}$ du sujet dépend de $r$ et de $t$. Quelle composante du gradient faut-il calculer pour retrouver la vitesse ?

#### Solution
$$
\underline{v} = \frac{\underline{p}}{\rho_0 c}\left(1-\frac{j}{kr}\right) = \frac{Q_0}{4\pi r^2}(1+jkr)\,e^{j(\omega t-kr)}
$$

Le champ de vitesse complexe est radial. On vérifie $\underline{\vec V}=\underline v\,\vec u_r=-\mathrm{grad}\,\underline{\Phi}$ avec

$$
\boxed{\underline{\Phi}(r,t) = \frac{Q_0}{4\pi r}\,e^{j(\omega t-kr)}}
$$

car $-\partial\underline{\Phi}/\partial r = \dfrac{Q_0}{4\pi r^2}(1+jkr)e^{j(\omega t-kr)} = \underline v$.

**III.B — Champ rayonné par un disque encastré dans un plan rigide infini**

Rappel : chaque élément de surface $dS$ du disque se comporte comme un monopôle de débit $dQ_0 = V\,dS$ ; le plan rigide double le potentiel (image). Le potentiel total s'obtient en sommant les contributions $e^{j(\omega t-kr')}/r'$ de tous les éléments, d'où le facteur de directivité $D(\theta)$ avec $u = kR_d\sin\theta$.

### Q23
> [!INDICATION]
> Pourquoi un monopôle (source ponctuelle) rayonne-t-il de façon isotrope ?

> [!INDICATION]
> Pour le disque, en un point $M$, les phases $kr'$ des monopôles élémentaires dépendent de la position de P sur le disque, donc de $\theta$ : que se passe-t-il (interférences) ? Quand la directivité apparaît-elle ?

#### Solution
Le monopôle est à symétrie sphérique : à un instant donné, $p$ ne dépend que de $r$, le rayonnement est isotrope.

Pour le disque, la superposition des monopôles élémentaires $dQ_0 = V\,dS$ crée des interférences. Selon $\theta$, les termes $e^{-jkr'}$ sont plus ou moins en phase.

À distance fixée, l'amplitude de pression est proportionnelle à $|D(\theta)|$, fonction de $u=kR_d\sin\theta$ (figure 8). La directivité devient sensible dès que $R_d$ n'est plus négligeable devant $\lambda$.

### Q24
> [!INDICATION]
> Calculer $k=2\pi f/c$ à $f=200$ Hz. Quel intervalle de valeurs de $u$ décrit-on quand $\theta$ varie de 0 à $\pi/2$ ?

> [!INDICATION]
> Sur la figure 8, comparer $D$ aux deux extrémités de cet intervalle.

#### Solution
À $f = 200$ Hz, $k = 2\pi f/c \approx 3{,}6\ \text{m}^{-1}$. Dans le demi-espace d'émission, $u=kR_d\sin\theta$ vérifie

$$
0\leq u\leq kR_d\simeq 0{,}36.
$$

Sur la figure 8, $D$ décroît à peine sur cet intervalle, de $1$ à environ $0{,}98$. L'amplitude varie donc d'environ 2 % entre l'axe et le plan du disque.

Le disque est **très peu directif** à 200 Hz (rayonnement quasi isotrope dans le demi-espace avant).

### Q25
> [!INDICATION]
> Ajouter $\underline{F}_{ra} = -Z_{ra}\underline{v}$ à l'équation mécanique (4′), avec $\underline{v} = j\omega\underline{x}$ et $Z_{ra} = \rho_0 c S_d(r_{ra}+jx_{ra})$ : quels termes de masse et de frottement apparaissent (regarder les parties réelle et imaginaire de $j\omega Z_{ra}$) ?

> [!INDICATION]
> Introduire les développements limités proposés pour $\alpha<0{,}5$. Utiliser $ck=\omega$ pour identifier la dépendance en fréquence des deux termes.

> [!INDICATION]
> À 200 Hz, calculer la masse et le frottement ajoutés avec $\rho_0=1{,}2\ \text{kg}\cdot\text{m}^{-3}$ et $R_d=0{,}10$ m. Les comparer respectivement à $m=58$ g et à $h=7\ \text{N}\cdot\text{s}\cdot\text{m}^{-1}$.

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

À 200 Hz, $\alpha=kR_d\simeq0{,}36<0{,}5$. On peut donc utiliser $r_{ra}\simeq\alpha^2/2$ et $x_{ra}\simeq8\alpha/(3\pi)$. Avec $ck=\omega$ et $\rho_0=6/5\ \text{kg}\cdot\text{m}^{-3}$, il vient

$$
m_{ra} = \frac{8}{3\pi}\rho_0 S_d R_d = \frac{8}{3}\rho_0 R_d^3 \approx 3{,}2\times10^{-3}\ \text{kg}
$$

$$
h_{ra}(\omega) = \frac{\pi}{2}\rho_0 c\,k^2R_d^4 = \frac{\pi\rho_0\omega^2R_d^4}{2c}
$$

La masse ajoutée est indépendante de $\omega$ et le frottement croît comme $\omega^2$. À $f=200\ \text{Hz}$, soit $\omega=400\pi\ \text{rad/s}$, on trouve $h_{ra}\simeq0{,}86\ \text{N}\cdot\text{s}\cdot\text{m}^{-1}$.

Les rapports $m_{ra}/m\simeq5{,}5\ \%$ et $h_{ra}/h\simeq12\ \%$ indiquent une **influence modérée sur (4′) à 200 Hz**. On négligera cette correction en première approximation dans la suite.

> [!METHODE]
> C'est un résultat général de l'acoustique des sources compactes : le rayonnement ajoute à la structure une « masse d'air entraînée » (terme en $x_{ra}/\omega$) et un « frottement de rayonnement » (terme en $r_{ra}$), qui est responsable de la puissance effectivement rayonnée.

**III.C — Puissance rayonnée par un haut-parleur en enceinte close**

Rappel : pour le gaz parfait de l’enceinte, la loi isentropique $(p_0+p_i)V^\gamma = \text{cste}$ donne au premier ordre $\frac{p_i}{p_0} = -\gamma\frac{V-V_0}{V_0}$. La puissance acoustique moyenne rayonnée est $P_{ra} = \langle -F_{ra}v\rangle = \frac{1}{2}\mathrm{Re}(Z_{ra})|\underline v|^2 = \frac{1}{2}\rho_0 c S_d r_{ra}|\underline v|^2$. En diagramme de Bode asymptotique, les pentes s'ajoutent en dB/décade et les fréquences de coupure se lisent sur chaque facteur.

### Q26
> [!INDICATION]
> Repérer le sens de l'axe $x'x$ sur la figure 10. Comment évolue le volume pour un déplacement positif de la membrane ? Linéariser ensuite la loi de Laplace.

> [!INDICATION]
> En déduire la force $\vec{F}_i$ exercée par la surpression sur la membrane (orientation de $\vec{u}_x$).

#### Solution
Sur la figure 10, $\vec u_x$ pointe vers l'extérieur de l'enceinte. Un déplacement positif augmente le volume d'air enfermé.

$$
V(x) = V_0 + S_d x
$$

On suppose la pression intérieure uniforme. La loi isentropique du gaz parfait $(p_0+p_i)V^\gamma=p_0V_0^\gamma$ donne, pour $|S_dx|\ll V_0$,

$$
\boxed{p_i=p_0\left[\left(1+\frac{S_dx}{V_0}\right)^{-\gamma}-1\right]\simeq -\gamma p_0\frac{S_d x}{V_0}}
$$

$$
\boxed{\vec{F}_i = p_i S_d\,\vec{u}_x \simeq -\frac{\gamma p_0 S_d^2}{V_0}\,x\,\vec{u}_x}
$$

### Q27
> [!INDICATION]
> $\vec{F}_i$ a la forme d'une force de rappel : quel terme $K_i$ faut-il ajouter à $K$ dans (4′) ?

> [!INDICATION]
> Calculer la raideur supplémentaire pour $V_0=0{,}05\ \text{m}^3$ en prenant $\pi^2\simeq10$. Reprendre le raisonnement de Q16 avec la nouvelle raideur. Qu'advient-il du pic de la figure 6 ?

#### Solution
En écrivant $F_i=-K_i x$ au premier ordre, on lit $K_i=\gamma p_0 S_d^2/V_0$, indépendante de la fréquence. Le coefficient de $\underline x$ dans (4′) devient $K_1-m\omega^2+jh\omega$, avec $K_1=K+K_i$. On trouve

$$
\boxed{K_i = \frac{1{,}4\times10^{5}\times10^{-4}\pi^2}{0{,}05} \approx 2{,}8\times10^{3}\ \text{N}\cdot\text{m}^{-1}}
$$

$$
\boxed{f_1 = \frac{1}{2\pi}\sqrt{\frac{K+K_i}{m}} = \frac{1}{2\pi}\sqrt{\frac{14{,}4\times10^{3}}{58\times10^{-3}}} \approx 79\ \text{Hz}}
$$

La courbe $|Z|(f)$ garde son allure mais son maximum est déplacé de $f_0 \approx 71$ Hz vers $f_1 \approx 79$ Hz.

### Q28
> [!INDICATION]
> Suivre la courbe pleine de la figure 9. Autour de quelle valeur oscille $r_{ra}$ pour $\alpha$ grand ? Raccorder ce palier à l'asymptote des basses fréquences de Q25.

> [!INDICATION]
> En déduire $f_2$ par $\alpha_2 = k_2 R_d = 2\pi f_2 R_d/c$.

#### Solution
Sur la figure 9, la courbe pleine atteint le voisinage de $1$ vers $\alpha=2$, puis oscille autour de $1$.

Pour le diagramme asymptotique, on raccorde le palier $r_{ra}\simeq 1$ au comportement de basse fréquence $r_{ra}\simeq\alpha^2/2$. Leur intersection vérifie $\alpha_2^2/2=1$, soit $\alpha_2=\sqrt{2}$. On propose donc

$$
f_2 = \frac{c\,\alpha_2}{2\pi R_d} \simeq \frac{347\sqrt{2}}{2\pi\times0{,}10}\ \text{Hz}
$$

$$
\boxed{f_2 \approx 7{,}8\times10^{2}\ \text{Hz}}
$$

> [!PIEGE]
> Le seuil $\alpha=0{,}5$ de Q25 délimite le domaine de validité des développements limités. À cette abscisse, $r_{ra}$ ne vaut encore qu'environ $0{,}12$. Pour déterminer la cassure du diagramme, on prolonge les deux asymptotes jusqu'à leur intersection.

### Q29
> [!INDICATION]
> À quelle condition $L\omega \ll R$ ? Exprimer la fréquence limite $f_c = R/(2\pi L)$.

#### Solution
$R + jL\omega \approx R$ dès que $L\omega \ll R$ :

$$
f \ll \frac{R}{2\pi L} = \frac{10{,}4}{2\pi\times10^{-3}} \approx 1{,}7\times10^{3}\ \text{Hz}
$$

L'impédance de la bobine est assimilable à $R$ pour $f \ll 1{,}7$ kHz (en pratique à quelques centaines de hertz).

### Q30
> [!INDICATION]
> Avec $R+jL\omega \approx R$ et $K_1 = K + K_i$ : écrire (6′) simplifiée et (4′), éliminer $\underline{i}$ puis $\underline{x} = \underline{v}/(j\omega)$ pour exprimer $\underline{v}$ en fonction de $\underline{u}$.

#### Solution
On néglige $jL\omega$ dans l'impédance électrique de la bobine en conservant le couplage mécanique. On a donc $\underline{u} = R\underline{i} - j\omega\ell B_e\underline{x}$ et $(K_1-m\omega^2+jh\omega)\underline{x} = -\ell B_e\underline{i}$. En éliminant :

$$
\boxed{\underline{v} = \frac{-j\omega\ell B_e\,\underline{u}}{R(K_1-m\omega^2+jh\omega) + j\omega(\ell B_e)^2}}
$$

### Q31
> [!INDICATION]
> Mettre $|\underline{v}|^2$ sous forme de quotient : identifier les comportements asymptotiques basse fréquence ($\omega \ll \sqrt{K_1/m}$) et haute fréquence. Quelles pentes en dB/décade pour $10\log|v|^2$, et quelle fréquence de coupure ?

> [!INDICATION]
> Pour $10\log r_{ra}$ en fonction de $\log f$ : pentes pour $f < f_2$ ($r_{ra} \propto \omega^2$) et $f > f_2$ ($r_{ra} = \text{cste}$) ; fréquence de coupure.

#### Solution
$$
|\underline{v}|^2 = \frac{\omega^2(\ell B_e)^2|\underline{u}|^2}{R^2(K_1-m\omega^2)^2 + \omega^2(Rh+(\ell B_e)^2)^2}
$$

- basse fréquence : $|\underline{v}|^2 \propto \omega^2$ → **+20 dB/décade** ;
- à haute fréquence ($\omega\gg\omega_1$), $|\underline{v}|^2 \propto 1/\omega^2$ → **−20 dB/décade** ;
- les asymptotes se coupent lorsque les termes dominants du dénominateur $R^2K_1^2$ et $R^2m^2\omega^4$ sont égaux. Ainsi $\omega_1=\sqrt{K_1/m}$, soit **$f_1\approx 79$ Hz**.

Pour $r_{ra}$ : $r_{ra} \propto \omega^2$ pour $f < f_2$ (**+20 dB/décade**), constante pour $f > f_2$ (**0**) ; coupure en $f_2 \approx 780$ Hz.

### Q32
> [!INDICATION]
> $P_{ra} = \frac{1}{2}\rho_0 c S_d r_{ra}|v|^2$, donc $10\log P_{ra} = 10\log r_{ra} + 10\log|v|^2 + \text{cste}$ : sommer les pentes domaine par domaine (attention à l'ordre de $f_1$ et $f_2$). Quelles sont les fréquences de coupure ?

> [!INDICATION]
> Sur quel intervalle la puissance rayonnée est-elle plate ? Conclure sur la bande passante du haut-parleur.

#### Solution
Comme $P_{ra}$ est proportionnelle à $r_{ra}|\underline v|^2$, on additionne les pentes des deux diagrammes de Q31.

- $f < f_1$ : $+20 + 20 = \mathbf{+40}$ dB/décade ;
- $f_1 < f < f_2$ : $-20 + 20 = \mathbf{0}$ dB/décade (plateau) ;
- $f > f_2$ : $-20 + 0 = \mathbf{-20}$ dB/décade.

Avec $f_1 \approx 79$ Hz et $f_2 \approx 780$ Hz, le plateau de puissance du diagramme asymptotique donne la bande passante estimée

$$
\boxed{f \in [f_1,\, f_2] \approx [80\ \text{Hz},\ 780\ \text{Hz}]}
$$

Cette estimation vaut dans le modèle de Q30. Près de $f_2$, le rapport $2\pi f_2 L/R\simeq0{,}47$ rend l'approximation de Q29 moins précise. La borne haute est donc indicative.

> [!METHODE]
> Méthode des diagrammes asymptotiques : écrire la grandeur tracée comme un produit de facteurs simples, lire la pente de chaque facteur en dB/décade et les sommer par intervalles entre fréquences de coupure.

## Bilan

**Méthodes à retenir** :

- **Circuit magnétique avec aimant permanent** : $\vec{B} = \mu_0(\vec{H}+\vec{M})$, $\vec{H} = \vec{0}$ dans le fer ($\mu_r = \infty$) donc lignes de champ normales au fer.
  La conservation du flux ($-B_a S_a = B_e\,2\pi R_b\ell_e$), le théorème d'Ampère sur une ligne de champ ($H_e e - H_a\ell_a = 0$) et la relation constitutive de l'aimant ($B_a = \mu_0(H_a - M_1)$) donnent le point de fonctionnement ($B_a \approx -0{,}19$ T, $B_e \approx +2{,}1$ T, $H_1 > 2{,}5\times10^5$ A·m⁻¹) (Q1–Q10).
- **Couplage électromécanique du haut-parleur** : force de Laplace $\vec{F}_L = -\ell B_e i\,\vec{u}_x$ ; équations (4) $m\ddot{x}+h\dot{x}+Kx = -\ell B_e i$ et (6) $u = Ri + L\frac{di}{dt} - \ell B_e\dot{x}$ (obtenue par bilan d'énergie) ; impédance motionnelle = RLC parallèle, pic de $|Z|$ à $f_0 = \frac{1}{2\pi}\sqrt{K/m} \approx 71$ Hz (Q11–Q16).
- **Acoustique linéaire et rayonnement** : d'Alembert $\Delta p - \rho_0\chi_s\ddot{p} = 0$, $c = 1/\sqrt{\rho_0\chi_s} = \sqrt{\gamma \mathcal R T/M} \approx 347$ m/s ; monopôle $\underline{p} = \frac{j\omega\rho_0 Q_0}{4\pi r}e^{j(\omega t-kr)}$ ; disque peu directif si $kR_d \ll 1$.
  Rayonnement = masse ajoutée $m_{ra} = \frac{8}{3}\rho_0 R_d^3 \approx 3{,}2$ g et frottement $h_{ra} \propto \omega^2$ ; enceinte close = raideur ajoutée $K_i = \gamma p_0 S_d^2/V_0 \approx 2{,}8\times10^3$ N/m, $f_1 \approx 79$ Hz ; diagramme de $P_{ra}$ : +40, 0, −20 dB/déc, bande passante $\approx [80, 780]$ Hz (Q17–Q32).

**Prérequis à revoir** : milieux magnétiques et matériaux ferromagnétiques (hystérésis, champ coercitif, rémanence), théorème d'Ampère et conservation du flux dans un circuit magnétique, force de Laplace et loi de Faraday, bilan d'énergie d'un couplage électromécanique, régime sinusoïdal forcé et impédances, acoustique linéaire (équation de d'Alembert, impédance acoustique, monopôle), diagrammes asymptotiques en dB.

**Questions classiques transposables à d'autres sujets** : Q5–Q7 (conservation du flux + Ampère dans un circuit magnétique avec entrefer — transformateur, électroaimant), Q15 (bilan d'énergie d'un couplage électromécanique — moteur à courant continu), Q16 (impédance motionnelle et résonance — haut-parleur, mais aussi actionneurs piézoélectriques), Q20–Q22 (sphère pulsante, monopôle — base de tout rayonnement acoustique), Q25 (masse et résistance de rayonnement d'une source compacte), Q31–Q32 (lecture de pentes en dB/décade et bande passante).
