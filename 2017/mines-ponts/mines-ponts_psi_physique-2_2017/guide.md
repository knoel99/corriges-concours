# Mines-Ponts PSI — Physique 2 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts 2017, filière PSI (durée 4 h, calculatrice et tout dispositif électronique interdits), consacrée à la **mission spatiale Rosetta** et à la comète 67P Churyumov–Gerasimenko (« Churry »), rejointe par la sonde en août 2014 avant l'atterrissage du robot Philae en novembre 2014. Le sujet comporte **trois parties totalement indépendantes** et **32 questions** :

- **Partie I (Q1–Q7)** — mécanique du point en champ newtonien central : troisième loi de Kepler, moment cinétique, énergie potentielle effective, vitesse aréolaire, assistance gravitationnelle. Notions mobilisées : PFD en coordonnées polaires, force centrale et moment cinétique, énergie mécanique, deuxième et troisième lois de Kepler.
- **Partie II (Q8–Q15)** — interaction entre le rayonnement solaire et les grains de poussière de la chevelure : vecteur de Poynting, pression de radiation, rayon critique d'un grain, effet Poynting–Robertson. Notions mobilisées : onde électromagnétique plane (Poynting), théorème de Gauss, flux d'énergie, bilan d'impulsion, équation différentielle à variables séparées.
- **Partie III (Q16–Q32)** — moteur synchrone diphasé à aimants permanents de la foreuse de Philae et son alimentation par onduleur à commande MLI (modulation de largeur d'impulsion) : essais préalables, diagramme vectoriel de Fresnel, couple électromagnétique, puis commande MLI simple, commande MLI précalculée avec élimination d'harmoniques, et surmodulation. Notions mobilisées : machine synchrone en régime sinusoïdal (modèle par phase, f.c.e.m., convention récepteur), puissances en sinusoïdal, séries de Fourier, symétries d'un signal, comparateurs et rapports cycliques.

**Difficulté et gestion du temps** : 4 h pour 32 questions et trois parties indépendantes — on peut choisir son ordre. Les questions de cours ou à calcul direct (Q1, Q6, Q8–Q10, Q16, Q18, Q20–Q21, Q29) rapportent vite ; les questions de MLI (Q23–Q32) demandent de la méthode mais peu de calcul. **Questions abordables à ne pas manquer** : Q1–Q6 (mécanique céleste classique), Q8–Q11 (pressions et rapport de forces), Q16–Q22 (machine synchrone, diagramme de Fresnel), Q25–Q26 (symétries et spectre). Gardez du temps pour la lecture des chronogrammes de la partie III.

**Limite de la source** : l'extraction texte ne comporte pas les figures (fig. 1 à 8 illisibles). Pour les questions qui s'y appuient (diagrammes vectoriels, chronogrammes, formes d'ondes), la méthode est donnée, les conventions sont explicitées et la réponse déductible du texte est indiquée ; les limites sont détaillées dans la revue.

## Partie I — Étude de la comète 67P Churyumov–Gerasimenko

Cette partie enchaîne la mécanique du point en champ central : on part du cas circulaire (Q1) pour généraliser à l'ellipse, puis on exploite la conservation du moment cinétique (Q2) pour construire l'énergie potentielle effective (Q3–Q5) et retrouver la troisième loi de Kepler via la vitesse aréolaire (Q6). Q7 conclut sur l'assistance gravitationnelle qui a permis à Rosetta de rejoindre Churry.

**Rappels de cours** : pour une force centrale, le moment cinétique par rapport au centre de force est conservé et la trajectoire est plane ; en coordonnées polaires $(r,\theta)$ dans ce plan, $\vec{\sigma} = mr^{2}\dot{\theta}\,\vec{e}_{z}$. L'énergie mécanique se met sous la forme $\frac{1}{2}m\dot{r}^{2} = E_{m} - E_{\mathrm{eff}}(r)$, analogue d'un problème à une dimension. Troisième loi de Kepler : $T^{2} = 4\pi^{2}a^{3}/(GM_{\odot})$.

### Q1
> [!INDICATION]
> Pour le cercle : appliquer le PFD à la comète, projeter sur la direction centripète, et éliminer la vitesse avec $v = 2\pi R/T$.

> [!INDICATION]
> Pour l'ellipse : l'énoncé admet que la relation se généralise en remplaçant R par le demi-grand axe a. Calculer a à partir de rmin et rmax, puis conclure en secondes puis en années.

#### Solution
Orbite circulaire : la résultante des forces se réduit à l'attraction solaire, dirigée vers le Soleil :

$$
m\frac{v^{2}}{R} = \frac{GM_{\odot}m}{R^{2}}
$$

avec $v = 2\pi R/T$, d'où la troisième loi de Kepler pour le cercle :

$$
\boxed{T^{2} = \frac{4\pi^{2}R^{3}}{GM_{\odot}}}
$$

Pour l'ellipse, en remplaçant R par a :

$$
\boxed{T^{2} = \frac{4\pi^{2}a^{3}}{GM_{\odot}}}
$$

Application numérique : $a = (r_{\max}+r_{\min})/2 = 3{,}50$ ua $= 5{,}25\times10^{11}$ m.

$$
T_{c}^{2} = \frac{4\pi^{2}\,(5{,}25\times10^{11})^{3}}{(6{,}7\times10^{-11})(2\times10^{30})} \approx 4\times10^{16}\ \text{s}^{2}
$$

$$
\boxed{T_{c} \approx 2\times10^{8}\ \text{s} \approx 6\ \text{ans}}
$$

> [!METHODE]
> Ordre de grandeur : avec un seul chiffre significatif ($4\pi^{2}\approx40$, $a\approx5\times10^{11}$ m, $GM_{\odot}\approx1{,}4\times10^{20}$ SI), on obtient directement $T \approx 2\times10^{8}$ s, soit environ 6 ans avec 1 an $\approx 3\times10^{7}$ s.

### Q2
> [!INDICATION]
> Écrire le moment cinétique $\vec{\sigma}_{S} = \vec{r}\wedge m\vec{v}$, et utiliser le fait que la force est centrale pour montrer qu'il est constant.

> [!INDICATION]
> En coordonnées polaires, $\vec{v} = \dot{r}\,\vec{e}_{r} + r\dot{\theta}\,\vec{e}_{\theta}$ ; conclure sur le plan de la trajectoire via $\vec{r}\cdot\vec{\sigma}_{S}$.

#### Solution
$$
\vec{\sigma}_{S} = \vec{r}\wedge m\vec{v} = m\,r^{2}\dot{\theta}\,\vec{e}_{z}
$$

La force étant centrale, $\vec{\sigma}_{S}$ est constant ; comme $\vec{r}\cdot\vec{\sigma}_{S} = 0$, la trajectoire est contenue dans le **plan perpendiculaire à $\vec{\sigma}_{S}$ passant par le Soleil** :

$$
\boxed{C = \lVert\vec{\sigma}_{S}\rVert = m\,r^{2}\dot{\theta}}
$$

### Q3
> [!INDICATION]
> Partir de l'énergie mécanique en polaires, et éliminer $\dot{\theta}$ grâce à $C = mr^{2}\dot{\theta}$ pour faire apparaître une énergie « potentielle effective » en $1/r^{2}$ et $1/r$.

> [!INDICATION]
> Pour le graphe : étudier les limites en $r\to0$ et $r\to\infty$, et le minimum ; une orbite liée ($E_{m}<0$) coupe la courbe en deux points où $\dot{r}=0$.

#### Solution
$$
E_{m} = \frac{1}{2}m\dot{r}^{2} + \frac{1}{2}mr^{2}\dot{\theta}^{2} - \frac{GM_{\odot}m}{r} = \frac{1}{2}m\dot{r}^{2} + \frac{C^{2}}{2mr^{2}} - \frac{GM_{\odot}m}{r}
$$

$$
\frac{1}{2}m\dot{r}^{2} = E_{m} - E_{\mathrm{eff}}(r)
$$

$$
\boxed{E_{\mathrm{eff}}(r) = \frac{C^{2}}{2mr^{2}} - \frac{GM_{\odot}m}{r}}
$$

Allure : $E_{\mathrm{eff}} \to +\infty$ en $r\to0$, minimum en $r_{0}$, puis $E_{\mathrm{eff}} \to 0^{-}$ en $r\to\infty$. La droite $E_{m}<0$ coupe la courbe en $r_{\min}$ et $r_{\max}$ (aphélie et périhélie, où $\dot{r}=0$) :

```text
E_eff
  +∞ |\
     | \
     |  \              _
   0 |---\------------/----------→ r
     |    \__________/ r0
 Em  |-----●---------●---------  (Em < 0 coupe en rmin et rmax)
     |    rmin      rmax
```

> [!PIEGE]
> Ne pas oublier le terme centrifuge $C^{2}/(2mr^{2})$ dans l'énergie potentielle effective : c'est lui qui assure la barrière de potentiel en $r\to0$.

### Q4
> [!INDICATION]
> Une orbite circulaire correspond au minimum de $E_{\mathrm{eff}}$ : annuler la dérivée pour trouver r0.

> [!INDICATION]
> Exprimer Ec(r0) et Ep(r0) avec r0, et comparer : on doit retrouver le théorème du viriel.

#### Solution
$$
\frac{dE_{\mathrm{eff}}}{dr}(r_{0}) = 0 \ \Rightarrow\ \boxed{r_{0} = \frac{C^{2}}{Gm^{2}M_{\odot}}}
$$

$$
\boxed{E_{0} = E_{\mathrm{eff}}(r_{0}) = -\frac{GM_{\odot}m}{2r_{0}}}
$$

$$
E_{c}(r_{0}) = \frac{C^{2}}{2mr_{0}^{2}} = \frac{GM_{\odot}m}{2r_{0}}
$$
$$
E_{p}(r_{0}) = -\frac{GM_{\odot}m}{r_{0}}
$$

$$
\boxed{E_{c}(r_{0}) = -\frac{1}{2}E_{p}(r_{0})}
$$

### Q5
> [!INDICATION]
> Aux points tournants $\dot{r}=0$, écrire $E_{m} = E_{\mathrm{eff}}(r)$ et multiplier par $r^{2}$ pour obtenir une équation du second degré en r.

> [!INDICATION]
> Somme des racines = 2a (définition de a) ; produit des racines = a²(1−e²). En déduire Em puis e².

#### Solution
$$
E_{m}\,r^{2} + GM_{\odot}m\,r - \frac{C^{2}}{2m} = 0
$$

Somme des racines : $r_{\min}+r_{\max} = 2a = -\dfrac{GM_{\odot}m}{E_{m}}$, d'où

$$
\boxed{E_{m} = -\frac{GM_{\odot}m}{2a}}
$$

Le discriminant $\Delta = (GM_{\odot}m)^{2} + 2E_{m}C^{2}/m$ est positif pour une orbite liée. Produit des racines : $a^{2}(1-e^{2}) = -\dfrac{C^{2}}{2mE_{m}}$, d'où

$$
\boxed{e^{2} = 1 + \frac{2E_{m}C^{2}}{G^{2}m^{3}M_{\odot}^{2}}}
$$

### Q6
> [!INDICATION]
> La vitesse aréolaire, c'est $dS/dt = \frac{1}{2}r^{2}\dot{\theta}$ : l'exprimer avec C. Quel astronome a énoncé la loi des aires ?

> [!INDICATION]
> La période s'obtient en divisant l'aire de l'ellipse par la vitesse aréolaire ; éliminer C avec le résultat de Q5 pour conclure.

#### Solution
$$
\frac{dS}{dt} = \frac{1}{2}r^{2}\dot{\theta} = \frac{C}{2m} = \mathrm{cte}
$$

C'est la **deuxième loi de Kepler**, identifiée par **Johannes Kepler**. Avec $S = \pi a^{2}\sqrt{1-e^{2}}$ :

$$
T = \frac{S}{dS/dt} = \frac{2\pi m a^{2}\sqrt{1-e^{2}}}{C}
$$

En utilisant $C^{2} = Gm^{2}M_{\odot}a(1-e^{2})$ (Q5) :

$$
\boxed{T^{2} = \frac{4\pi^{2}a^{3}}{GM_{\odot}}}
$$

**Commentaire** : T ne dépend que de a — ni de e, ni de m — c'est la troisième loi de Kepler, retrouvée ici par la vitesse aréolaire.

> [!METHODE]
> Le « mouvement à une dimension » $E_{m} = \frac{1}{2}m\dot{r}^{2} + E_{\mathrm{eff}}(r)$ + la conservation de C sont les deux réflexes de toute cette partie.

### Q7
> [!INDICATION]
> Décrire la rencontre sonde–planète dans le référentiel de la planète : la trajectoire y est une hyperbole, que devient la norme de la vitesse relative ?

> [!INDICATION]
> Revenir au référentiel héliocentrique en ajoutant la vitesse de la planète U⃗ : quel est le gain maximal, et dans quelle configuration géométrique (passage « derrière » la planète) ?

#### Solution
L'**assistance gravitationnelle** est le passage de la sonde au voisinage d'une planète : dans le référentiel de la planète, la rencontre est élastique (hyperbole) — la norme de la vitesse relative $\vec{v}_{\mathrm{rel}} = \vec{v} - \vec{U}$ est conservée, seule sa direction tourne. Dans le référentiel héliocentrique, $\vec{v}_{\mathrm{out}} = \vec{v}_{\mathrm{rel},\mathrm{out}} + \vec{U}$ ; le gain est maximal pour un retournement complet de $\vec{v}_{\mathrm{rel}}$ en passant derrière la planète : $\vec{v}_{\mathrm{out}} = \vec{v}_{\mathrm{in}} + 2\vec{U}$. La sonde gagne de l'énergie, empruntée à la planète (qui ralentit imperceptiblement).

```text
référentiel héliocentrique          référentiel de la planète
   planète → U⃗                       v_rel,in = v_in − U⃗
      ●──→                              ↷  hyperbole (norme conservée)
   v_in ↘ sonde                        v_rel,out = −v_rel,in
      ↙ hyperbole                     v_out = v_rel,out + U⃗
   v_out ↗  soit v_out = v_in + 2U⃗ au mieux
```

#### Compléments de cours — Partie I (mécanique en champ central)

**Conservations dans un champ central.** Force centrale ⇒ moment cinétique conservé ⇒ mouvement plan, perpendiculaire à $\vec{\sigma}$, et vitesse aréolaire constante : $\frac{1}{2}r^{2}\dot{\theta} = C/(2m)$ (loi des aires de Kepler). Énergie conservée également (force conservative).

**Forme « 1D » du problème radial.** Avec $C = mr^{2}\dot{\theta}$, $E_{m} = \frac{1}{2}m\dot{r}^{2} + E_{\mathrm{eff}}(r)$, $E_{\mathrm{eff}}(r) = \frac{C^{2}}{2mr^{2}} - \frac{GMm}{r}$ : le terme en $1/r^{2}$ est une « barrière centrifuge ». Orbite circulaire = minimum de $E_{\mathrm{eff}}$ ; orbite liée $E_{m}<0$ = deux points tournants $r_{\min}, r_{\max}$ ; parabole/hyperbole $E_{m}\geq0$ = un seul point tournant.

**Lois de Kepler.** 1) orbites elliptiques de foyer le Soleil ; 2) loi des aires (vitesse aréolaire constante) ; 3) $T^{2}/a^{3} = 4\pi^{2}/(GM_{\odot})$, indépendante de la masse du satellite. Pour le cercle ($e=0$, $r=a=r_{0}$), le viriel donne $E_{c} = -E_{p}/2$ et $E_{m} = -GMm/(2a) = E_{p}/2$.

**Assistance gravitationnelle.** Dans le référentiel planetaire, choc élastique (hyperbole) ; dans le référentiel héliocentrique, $\Delta\vec{v} = \vec{v}_{\mathrm{rel},\mathrm{out}} - \vec{v}_{\mathrm{rel},\mathrm{in}}$, de norme maximale 2v_rel ; gain maximal $v_{\mathrm{out}} = v_{\mathrm{in}} + 2U$ quand la sonde passe derrière la planète dans son sens de révolution.

## Partie II — Étude de la chevelure et de la queue de la comète

Cette partie confronte deux forces s'exerçant sur un grain de poussière sphérique de rayon R : la gravitation solaire et la pression de radiation. On construit le rapport $\nu = F_{g}/F_{r}$ (Q8–Q10), qui fait apparaître un rayon critique $R_{c}$ (Q11) expliquant la queue et la traînée de la photo 2. La suite (Q12–Q15) quantifie l'effet Poynting–Robertson, chute en spirale des grains vers le Soleil par perte de moment cinétique due à l'aberration de la lumière réémise.

**Rappels de cours** : vecteur de Poynting $\vec{\Pi} = \vec{E}\wedge\vec{B}/\mu_{0}$, flux en W à travers une surface orientée. Onde plane progressive : $\langle\Pi\rangle = \varepsilon_{0}c\langle E^{2}\rangle$, et l'impulsion volumique transportée vaut $\vec{\Pi}/c^{2}$, donc le flux d'impulsion (pression sur un absorbeur) vaut $\langle\Pi\rangle/c$. Théorème de Gauss pour la gravitation à symétrie sphérique : $\vec{g} = -GM/r^{2}\,\vec{e}_{r}$ à l'extérieur. Série de Fourier, symétries, et séparation des variables pour les équations différentielles du type $\dot{L} = -K(r)L$.

### Q8
> [!INDICATION]
> Définir Π⃗ à partir de E⃗ et B⃗, et son flux à travers une surface orientée. Quelle impulsion transporte un photon d'énergie E ? En déduire la pression sur une surface absorbante.

#### Solution
$$
\vec{\Pi} = \frac{1}{\mu_{0}}\,\vec{E}\wedge\vec{B}, \qquad \Phi_{\Pi} = \iint_{S}\vec{\Pi}\cdot d\vec{S}\ \text{(en W)}
$$

La pression de radiation s'écrit $P_{r} = \langle\Pi\rangle^{\alpha}/c^{\beta}$ avec, pour un absorbeur parfait :

$$
\boxed{\alpha = 1}
$$
$$
\boxed{\beta = 1}
$$

**Interprétation** : un photon d'énergie E transporte une impulsion $p = E/c$ ; l'absorption transfère cette impulsion à la surface, d'où une pression égale au flux d'impulsion $\langle\Pi\rangle/c$ (doublée en réflexion totale).

### Q9
> [!INDICATION]
> Argument dimensionnel ou bilan d'énergie : la luminosité isotrope L⊙ se répartit sur la sphère de rayon r. Relier ⟨Π⟩ à la brillance B(r), puis écrire la force sur la section σ.

#### Solution
$$
B(r) = \frac{L_{\odot}}{4\pi r^{2}}
$$

L'onde étant localement plane et radiale, $\langle\Pi\rangle = B(r)$, et la force sur le grain vaut $F_{r} = P_{r}\sigma$ :

$$
\boxed{F_{r} = \frac{\sigma L_{\odot}}{4\pi r^{2}c}}
$$

### Q10
> [!INDICATION]
> Théorème de Gauss appliqué à une sphère de rayon r > R⊙ : quel champ à l'extérieur d'une répartition à symétrie sphérique ?

> [!INDICATION]
> Masse du grain = ρ × (4/3)πR³. Former le rapport ν = Fg/Fr et simplifier : de quoi dépend-il proportionnellement ?

#### Solution
$$
\vec{g} = -\frac{GM_{\odot}}{r^{2}}\,\vec{e}_{r}
$$

$$
F_{g} = \frac{GM_{\odot}m}{r^{2}}, \qquad m = \frac{4}{3}\pi R^{3}\rho
$$

$$
\boxed{\nu = \frac{F_{g}}{F_{r}} = \frac{16\pi}{3}\,\frac{GM_{\odot}c\,\rho\,R}{L_{\odot}}}
$$

**Commentaire** : $\nu \propto R$ — les petits grains sont poussés par la radiation, les gros restent dominés par la gravitation.

> [!PIEGE]
> Ne pas oublier que la section du grain est σ = πR² mais sa masse croît en R³ : c'est ce qui fait apparaître la dépendance linéaire en R dans ν.

### Q11
> [!INDICATION]
> Le rayon critique annule ν = 1 : l'isoler. Application numérique avec πG = 21×10⁻¹¹ (donné) et ρ = 3 g·cm⁻³ = 3×10³ kg·m⁻³.

> [!INDICATION]
> Sur la photo : quels grains forment la queue (poussée anti-solaire) et lesquels la traînée (restés sur l'orbite) ? Où est le Soleil sur la photo ?

#### Solution
$$
\boxed{R_{c} = \frac{3L_{\odot}}{16\pi GM_{\odot}c\,\rho}}
$$

$$
R_{c} = \frac{3\times4\times10^{26}}{16\times21\times10^{-11}\times2\times10^{30}\times3\times10^{8}\times3\times10^{3}} \approx 2\times10^{-7}\ \mathrm{m}
$$

$$
\boxed{R_{c} \approx 0{,}2\ \mu\mathrm{m}}
$$

Sur la photo 2 : les grains $R < R_{c}$ forment la **queue**, repoussée à l'opposé du Soleil ; les grains $R > R_{c}$ forment la **traînée de poussière** le long de l'orbite. **Le Soleil est du côté opposé à la queue.**

### Q12
> [!INDICATION]
> Le grain réémet tout ce qu'il absorbe : sa « luminosité » = puissance absorbée = σ × B(r). Application numérique avec R = 1 cm et r = 5×10⁸ km.

#### Solution
$$
L_{\mathrm{grain}} = \sigma B(r) = \frac{R^{2}L_{\odot}}{4r^{2}}
$$

$$
L_{\mathrm{grain}} = \frac{(10^{-2})^{2}\times4\times10^{26}}{4\times(5\times10^{11})^{2}} \approx 4\times10^{-2}\ \mathrm{W}
$$

$$
\boxed{L_{\mathrm{grain}} \approx 4\times10^{-2}\ \mathrm{W}}
$$

### Q13
> [!INDICATION]
> Bilan de moment cinétique entre t et t+dt : énergie absorbée-réémise dE = (σL⊙/4πr²)dt ; les photons réémis emportent dE/c, et l'aberration les concentre suivant v⃗ → recul (dE/c)(v/c).

> [!INDICATION]
> dL⃗/dt = r⃗ ∧ F⃗ avec F⃗ = −(dE/dt)(v⃗/c²)/dt ; poser L = mvr et conclure.

#### Solution
$$
dE = \frac{\sigma L_{\odot}}{4\pi r^{2}}\,dt
$$

$$
d\vec{p} = -\frac{dE}{c}\,\frac{\vec{v}}{c}
$$

$$
\boxed{\dot{L} = -\frac{\sigma L_{\odot}}{4\pi m r^{2}c^{2}}\,L}
$$

(avec $\sigma = \pi R^{2}$ : $\dot{L} = -\dfrac{R^{2}L_{\odot}}{4mr^{2}c^{2}}L$).

> [!METHODE]
> L'astuce est le changement de référentiel implicite : l'aberration rend la réémission anisotrope dans le référentiel héliocentrique, ce qui crée la force de freinage tangentiale de Poynting–Robertson.

### Q14
> [!INDICATION]
> Orbite quasi circulaire : lier r à L via la condition de circularité (centripète = attraction). Substituer dans l'équation de Q13 et séparer les variables.

> [!INDICATION]
> Intégrer de L0 (distance initiale r) à 0 : L0⁴/4 = … ; exprimer L0² avec r, m, M⊙, G, puis m/σ avec ρ et R.

#### Solution
Orbite quasi circulaire : $L^{2} = Gm^{2}M_{\odot}r$. L'équation de Q13 devient

$$
L^{3}\,dL = -\frac{\sigma L_{\odot}G^{2}m^{3}M_{\odot}^{2}}{4\pi c^{2}}\,dt
$$

L'intégration de $L_{0}$ à 0 donne $L_{0}^{4}/4 = \dfrac{\sigma L_{\odot}G^{2}m^{3}M_{\odot}^{2}}{4\pi c^{2}}t_{\odot}$, avec $L_{0}^{2} = Gm^{2}M_{\odot}r$, d'où :

$$
t_{\odot} = \frac{\pi m r^{2}c^{2}}{\sigma L_{\odot}}
$$

$$
\boxed{t_{\odot} = \frac{4\pi\rho R\,c^{2}r^{2}}{3L_{\odot}}}
$$

### Q15
> [!INDICATION]
> Inverser la formule de Q14 : R = 3L⊙t/(4πρc²r²). t ≈ 10¹⁷ s (4,5 milliards d'années), r = distance moyenne de Mars ≈ 1,5 ua.

#### Solution
$$
R = \frac{3L_{\odot}\,t}{4\pi\rho c^{2}r^{2}}
$$

$$
R = \frac{3\times4\times10^{26}\times1{,}4\times10^{17}}{4\pi\times3\times10^{3}\times9\times10^{16}\times(2{,}25\times10^{11})^{2}} \approx 1\ \mathrm{m}
$$

$$
\boxed{R \approx 1\ \mathrm{m}}
$$

> [!PIEGE]
> Convertir : 4,5 milliards d'années ≈ 1,4×10¹⁷ s, et 1 ua = 1,5×10¹¹ m. Un grain plus gros que ~1 m n'a pas eu le temps de tomber : il peuple encore la traînée de poussière.

#### Compléments de cours — Partie II (onde électromagnétique et pression de radiation, effet Poynting–Robertson)

**Poynting et pression de radiation.** $\vec{\Pi} = \vec{E}\wedge\vec{B}/\mu_{0}$ ; pour une OPPM, $\vec{\Pi}$ est colinéaire à la propagation et $\langle\Pi\rangle = \varepsilon_{0}c\langle E^{2}\rangle$. Densité d'impulsion électromagnétique : $\vec{\Pi}/c^{2}$ ; un absorbeur parfait subit donc une pression $P = \langle\Pi\rangle/c$ (×2 pour un réflecteur). La brillance à la distance r d'une étoile de luminosité isotrope L⊙ vaut $B(r) = L_{\odot}/(4\pi r^{2})$.

**Rayon critique.** En comparant $F_{g} = GM_{\odot}m/r^{2}$ ($m = \frac{4}{3}\pi R^{3}\rho$) et $F_{r} = \sigma L_{\odot}/(4\pi r^{2}c)$ ($\sigma = \pi R^{2}$), on obtient $\nu = F_{g}/F_{r} = \frac{16\pi}{3}\frac{GM_{\odot}c\rho R}{L_{\odot}}$, d'où $R_{c} = \frac{3L_{\odot}}{16\pi GM_{\odot}c\rho} \approx 0{,}2\ \mu$m pour la densité d'un grain de poussière cométaire. Queue (anti-solaire) = petits grains ; traînée orbitale = gros grains.

**Effet Poynting–Robertson.** Un grain en orbite circulaire réémet la lumière absorbée ; à cause de l'aberration, cette réémission est dirigée suivant sa vitesse dans le référentiel héliocentrique, ce qui le freine : $\dot{L} = -\dfrac{\sigma L_{\odot}}{4\pi m r^{2}c^{2}}L$. Avec $L^{2} = Gm^{2}M_{\odot}r$ (quasi-circularité), la séparation des variables donne le temps de chute $t_{\odot} = \dfrac{\pi m r^{2}c^{2}}{\sigma L_{\odot}} = \dfrac{4\pi\rho R c^{2}r^{2}}{3L_{\odot}}$, proportionnel à R : les gros grains tombent moins vite.

## Partie III — Étude de la motorisation de la foreuse du robot Philae

Cette partie étudie le **moteur synchrone diphasé à aimants permanents** (8 pôles, donc p = 4 paires de pôles) de la foreuse : essais préalables (Q16–Q18) pour trouver f, L et la constante A, modèle vectoriel (Q19–Q22) pour le couple, puis l'**onduleur à commande MLI** : logique à comparateurs (Q23–Q24), commande précalculée à six angles avec élimination d'harmoniques (Q25–Q28), et surmodulation (Q29–Q32).

**Rappels de cours** : machine synchrone en convention récepteur, modèle par phase $\underline{V} = \underline{E} + (R + jL\omega)\underline{I}$ ; f.c.e.m. $E = \Phi_{0}\omega = A\Omega$ avec $\omega = p\Omega$. Diagramme de Fresnel : ψ = angle (E⃗, I⃗), ϕ = angle (V⃗, I⃗). Puissances : $P = VI\cos\phi = \mathrm{Re}(\underline{V}\underline{I}^{*})$. Couple : $C = P_{m}/\Omega$. Séries de Fourier : symétrie de demi-onde $f(t+T/2) = -f(t)$ ⇒ harmoniques impairs seuls. Comparateur : sortie à deux niveaux commandée par le signe de la différence des entrées.

### Q16
> [!INDICATION]
> Condition de synchronisme ω = pΩ, avec Ω = 2πn/60. p = 4 paires de pôles à n = 1500 tr·min⁻¹.

#### Solution
$$
\boxed{f = \frac{\omega}{2\pi} = p\,\frac{n}{60} = 4\times\frac{1500}{60} = 100\ \mathrm{Hz}}
$$

### Q17
> [!INDICATION]
> Essai 1 à vide (I ≈ 0) à 1500 tr·min⁻¹ : V = E, ce qui calibre E. Essai 2 avec ψ = 0 : I⃗ et E⃗ colinéaires, donc V² = (E+RI)² + (LωI)² (triangle rectangle).

> [!INDICATION]
> Isoler LωI = √(V²−(E+RI)²), puis L = …/(ωI) avec ω = 200π rad·s⁻¹.

#### Solution
Essai 1 : $E = 57$ V à 1500 tr·min⁻¹. Essai 2 ($\psi=0$, $I = 185$ A, $V = 72$ V, $R = 0{,}03\ \Omega$) :

$$
V^{2} = (E + RI)^{2} + (L\omega I)^{2}
$$

$$
L\omega I = \sqrt{72^{2} - (57 + 5{,}55)^{2}} \approx 36\ \mathrm{V}
$$

$$
L = \frac{36}{185\times200\pi} \approx 3\times10^{-4}\ \mathrm{H}
$$

$$
\boxed{L \approx 3\times10^{-4}\ \mathrm{H}}
$$

> [!PIEGE]
> Ne pas oublier la chute ohmique RI dans l'essai 2 (elle n'est négligée que « dans toute la suite »).

### Q18
> [!INDICATION]
> E = Φ0ω : par analyse dimensionnelle, quelle est l'unité de Φ0 ? Que représente ce flux ? Avec ω = pΩ, mettre E sous la forme AΩ et calculer A = E/Ω.

#### Solution
$\Phi_{0}$ s'exprime en **V·s/rad = Wb (weber)** : c'est le **flux maximal du champ des aimants du rotor à travers un enroulement statorique** ; il dépend de l'induction rémanente des aimants, du nombre de spires et de la géométrie (surface polaire, entrefer).

$$
E = \Phi_{0}\omega = A\Omega, \qquad A = p\Phi_{0} = \frac{E}{\Omega} = \frac{57}{2\pi\times25} \approx 0{,}36\ \mathrm{Wb}
$$

$$
\boxed{A \approx 0{,}36\ \mathrm{Wb}}
$$

### Q19
> [!INDICATION]
> R négligé : V⃗ = E⃗ + jLωI⃗. Projeter cette égalité vectorielle sur la direction perpendiculaire à E⃗.

> [!INDICATION]
> Les angles : ϕ = (V⃗,I⃗) et ψ = (E⃗,I⃗), donc (V⃗,E⃗) = ϕ−ψ ; le vecteur jLωI⃗ est perpendiculaire à I⃗, donc fait l'angle ψ avec la perpendiculaire à E⃗.

#### Solution
$$
\boxed{V\sin(\phi-\psi) = L\omega I\cos\psi}
$$

(et sur la direction de $\vec{E}$ : $V\cos(\phi-\psi) = E + L\omega I\sin\psi$).

### Q20
> [!INDICATION]
> En sinusoïdal, Pa = VI cos ϕ = Re(V̲ I̲*). Avec V̲ = E̲ + jLωI̲, la partie réelle ne retient que E̲I̲*.

> [!INDICATION]
> Quelles pertes sont négligées dans l'énoncé ? Conclure sur Pa = Pm.

#### Solution
$$
P_{a} = VI\cos\phi = EI\cos\psi
$$

$$
\boxed{P_{a} = EI\cos\psi}
$$
$$
\boxed{P_{m} = P_{a}}
$$

### Q21
> [!INDICATION]
> C = Pm/Ω ; remplacer E par AΩ et Pm par EI cos ψ. Pour I fixé, maximiser cos ψ.

> [!INDICATION]
> À ψ = 0, de quelle seule variable dépend C ? À quel moteur classique ce fonctionnement ressemble-t-il ?

#### Solution
$$
\boxed{C = \frac{P_{m}}{\Omega} = A\,I\cos\psi}
$$

Maximal à **ψ = 0** : $C = AI$, qui ne dépend plus que de I — fonctionnement de **moteur à courant continu** (couple ∝ courant).

### Q22
> [!INDICATION]
> Point ψ = 0, I = IN = 155 A : C = A·IN. Diagramme : E⃗ ∥ I⃗, V⃗ = E⃗ + jLωI⃗ (triangle rectangle) → V = √(E²+(LωIN)²) et tan ϕ = LωIN/E.

#### Solution
$$
C = A I_{N} = 0{,}36\times155 \approx 6\times10^{1}\ \mathrm{N\cdot m}
$$

$$
V = \sqrt{57^{2} + (0{,}19\times155)^{2}} \approx 6\times10^{1}\ \mathrm{V}
$$

$$
\tan\phi = \frac{L\omega I_{N}}{E} \Rightarrow \phi \approx 3\times10^{1}\ {}^{\circ}
$$

$$
\boxed{C \approx 6\times10^{1}\ \mathrm{N\cdot m}}
$$
$$
\boxed{V \approx 6\times10^{1}\ \mathrm{V}}
$$
$$
\boxed{\phi \approx 3\times10^{1}\ {}^{\circ}}
$$

### Q23
> [!INDICATION]
> Sur la rampe descendante du triangle, VT(t) = VT,m(1 − 4t/T) ; l'intersection avec le niveau constant VC donne t1.

> [!INDICATION]
> V13 = +Vcc quand VT > VC, V24 = −V13 : sur une période, V13 est haut sur [0,t1] ∪ [T−t1,T].

#### Solution
$$
\boxed{t_{1} = \frac{T}{4}\left(1 - \frac{V_{C}}{V_{T,m}}\right)}
$$

Chronogrammes : VT triangulaire $\pm V_{T,m}$, VC constant ; V13 créneau valant $+V_{cc}$ sur $[0,t_{1}]$ et $[T-t_{1},T]$, $-V_{cc}$ ailleurs ; V24 complémentaire.

### Q24
> [!INDICATION]
> vch = V13 − V24 = ±2Vcc. Le rapport cyclique est la fraction de la période passée à +2Vcc : α = 2t1/T. Exprimer la valeur moyenne.

> [!INDICATION]
> Quel est le spectre d'un créneau à deux niveaux ? Quels harmoniques contient-il ?

#### Solution
$$
\boxed{\alpha = \frac{2t_{1}}{T} = \frac{1}{2}\left(1 - \frac{V_{C}}{V_{T,m}}\right)}
$$

$v_{ch}$ est un créneau $\pm2V_{cc}$ de valeur moyenne $\langle v_{ch}\rangle = -2V_{cc}V_{C}/V_{T,m}$.

**Inconvénient** : amplitude fixe, spectre riche — tous les harmoniques impairs sont présents (en 1/n) ; la commande ne règle que la valeur moyenne et n'élimine aucun harmonique.

### Q25
> [!INDICATION]
> La symétrie de demi-onde vch(θ+π) = −vch(θ) (angles de [π,2π] déduits de ceux de [0,π]) ne laisse subsister que les rangs impairs. Écrire le coefficient de Fourier bn avec les six angles de commutation.

> [!INDICATION]
> Vch,eff désigne la valeur efficace du fondamental (Vch,eff/f = cte commande le flux) : Vch,eff = |b1|/√2.

#### Solution
Pour n impair :

$$
b_{n} = \frac{4E}{n\pi}\left[1 + \sum_{i=1}^{6}(-1)^{i}\cos(n\alpha_{i})\right]
$$

$$
\boxed{V_{ch,\mathrm{eff}} = \frac{|b_{1}|}{\sqrt{2}} = \frac{2\sqrt{2}\,E}{\pi}\left|1 + \sum_{i=1}^{6}(-1)^{i}\cos\alpha_{i}\right|}
$$

(la valeur efficace totale vaut E puisque $|v_{ch}| = E$ ; ce sont les $\alpha_{i}$ qui règlent le spectre.)

### Q26
> [!INDICATION]
> Quels rangs apparaissent dans le spectre (symétrie de demi-onde) ? Donner les quatre premiers.

> [!INDICATION]
> Combien d'inconnues (les αi) et combien de conditions (b1 fixé + harmoniques à annuler) pour que le premier harmonique non nul après le fondamental soit d'ordre 13 ?

#### Solution
Seuls les **rangs impairs** figurent : les quatre premiers harmoniques sont aux rangs **1, 3, 5, 7**. Les 6 paramètres $\alpha_{i}$ permettent de fixer $b_{1}$ et d'annuler $b_{3}, b_{5}, b_{7}, b_{9}, b_{11}$ (6 équations, 6 inconnues) : le premier harmonique non nul après le fondamental est d'**ordre 13**.

### Q27
> [!INDICATION]
> Tracer m1 et m2 (créneaux ±1 commutant en α1 et α2, symétrie de demi-onde) : m1 − m2 est une impulsion de largeur α2−α1. Comment combiner les mi pour reconstruire la forme de la figure 6 ?

#### Solution
$m_{i}(\theta)$ vaut $+1$ sur $[0,\alpha_{i}]$, $-1$ sur $[\alpha_{i},\pi]$ ; son développement ne contient que les harmoniques impairs :

$$
m_{i}(\theta) = -\frac{4}{\pi}\sum_{k\geq0}\frac{\cos\big((2k+1)\alpha_{i}\big)}{2k+1}\sin\big((2k+1)\theta\big)
$$

$m_{1}-m_{2}$ vaut 0, puis $-2$ sur $[\alpha_{1},\alpha_{2}]$, puis 0. La reconstruction de la figure 6 donne :

$$
\boxed{v_{ch}(\theta) = E\left[1 + m_{1} - m_{2} + m_{3} - m_{4} + m_{5} - m_{6}\right](\theta)}
$$

### Q28
> [!INDICATION]
> L'harmonique 5 de vch est proportionnel à la somme des cos(5αi) pondérés par les signes de Q27, plus la constante. Écrire la condition b5 = 0.

#### Solution
$$
\boxed{1 - \cos(5\alpha_{1}) + \cos(5\alpha_{2}) - \cos(5\alpha_{3}) + \cos(5\alpha_{4}) - \cos(5\alpha_{5}) + \cos(5\alpha_{6}) = 0}
$$

### Q29
> [!INDICATION]
> D(t) vaut 1 pendant la fraction η de la période et 0 sinon : sa composante continue A0 est sa valeur moyenne.

#### Solution
$$
\boxed{A_{0} = \eta}
$$

### Q30
> [!INDICATION]
> vch,F*(t) = vch*(t) × D(t) : en fréquence, convolution des spectres. Quelle composante de D multiplie le fondamental de vch* ? Quelles fréquences pour les autres produits ?

#### Solution
La composante continue $A_{0} = \eta$ de D multiplie le fondamental de $v_{ch}^{*}$ ; les autres composantes placent le spectre de $v_{ch}^{*}$ autour des $k\omega_{d}$. Donc :

$$
\boxed{V_{ch,F,\mathrm{eff}} = \eta\,V_{ch,\mathrm{eff}} = \frac{2\sqrt{2}\,\eta E}{\pi}\left|1 + \sum_{i=1}^{6}(-1)^{i}\cos\alpha_{i}\right|}
$$

### Q31
> [!INDICATION]
> Quel paramètre règle le fondamental en surmodulation, et jusqu'où peut-on monter (η = 1) ? Où partent les harmoniques (fd ≫ f) et qui les filtre ?

#### Solution
Le rapport cyclique η règle continûment l'amplitude du fondamental **jusqu'au créneau complet (η = 1)**, c'est-à-dire jusqu'à exploiter toute la tension du bus E — au-delà de la zone linéaire de la MLI classique. Les harmoniques sont rejetées autour de $f_{d} \gg f$ et filtrées par l'inductance du moteur.

### Q32
> [!INDICATION]
> Spectre de vch,F* : une raie en f (amplitude ηb1), et des raies autour de chaque kfd (kf d ± nf). Conséquence sur le courant dans le moteur (inductance L) ?

#### Solution
Le spectre comporte une raie au fondamental f et des raies groupées autour des multiples $kf_{d}$ de la fréquence de découpage. Comme $f_{d} \gg f$, tout est rejeté en haute fréquence : **le courant, filtré par l'inductance du moteur, est quasi sinusoïdal de fréquence f** — la machine ne voit que le fondamental $\eta\,v_{ch,1}$.

#### Compléments de cours — Partie III (machine synchrone et commande MLI)

**Machine synchrone diphasée (convention récepteur).** Par phase : $\underline{V} = \underline{E} + (R+jL\omega)\underline{I}$. f.c.e.m. $E = \Phi_{0}\omega = A\Omega$ ($\omega = p\Omega$, p paires de pôles) ; $A = p\Phi_{0}$ en Wb. Angles : $\psi = (\vec{E},\vec{I})$, $\phi = (\vec{V},\vec{I})$. En négligeant R : $V\sin(\phi-\psi) = L\omega I\cos\psi$. Puissances : $P_{a} = VI\cos\phi = EI\cos\psi$ ; sans pertes, $P_{m} = P_{a}$. Couple : $C = P_{m}/\Omega = AI\cos\psi$, maximal à $\psi=0$ ($C = AI$, type moteur à courant continu).

**Essais.** À vide (I≈0) à vitesse donnée : V = E calibre la f.c.e.m. ; essai en charge à ψ = 0 : $V^{2} = (E+RI)^{2} + (L\omega I)^{2}$ donne L.

**Commande MLI.** Comparateur à deux niveaux $\pm V_{cc}$ ; porteuse triangulaire $\pm V_{T,m}$ de période T et modulation continue $V_{C}$ : intersection $t_{1} = (T/4)(1-V_{C}/V_{T,m})$, rapport cyclique de la sortie $\alpha = \frac{1}{2}(1-V_{C}/V_{T,m})$, créneau $\pm2V_{cc}$ riche en harmoniques. **MLI précalculée** : $v_{ch} = \pm E$ à six angles $\alpha_{i}$ par demi-période, symétrie de demi-onde ⇒ rangs impairs seuls, $b_{n} = \frac{4E}{n\pi}[1+\sum(-1)^{i}\cos(n\alpha_{i})]$ ; 6 angles règlent le fondamental et annulent les rangs 3–11 (premier harmonique : 13). Signaux de base $m_{i}$ (créneaux ±1) : $v_{ch} = E[1+m_{1}-m_{2}+m_{3}-m_{4}+m_{5}-m_{6}]$, et l'élimination du rang 5 s'écrit $1+\sum(-1)^{i}\cos(5\alpha_{i}) = 0$. **Surmodulation** : $v_{ch,F^{*}} = v_{ch}^{*}\times D(t)$ avec D de rapport cyclique η et de fréquence $f_{d}\gg f$ ; le fondamental vaut $\eta V_{ch,\mathrm{eff}}$ et les harmoniques sont rejetées autour des $kf_{d}$ : courant quasi sinusoïdal.

## Bilan

**Méthodes à retenir** :

- Mécanique en champ central (Q1–Q7) : PFD en polaires, $C = mr^{2}\dot{\theta}$, $E_{\mathrm{eff}} = C^{2}/(2mr^{2}) - GMm/r$, points tournants = racines de $E_{m} = E_{\mathrm{eff}}(r)$, loi des aires, $T^{2} = 4\pi^{2}a^{3}/(GM_{\odot})$. Assistance gravitationnelle : choc élastique dans le référentiel planetaire, gain $\Delta\vec{v}$ jusqu'à $2\vec{U}$.
- Pression de radiation (Q8–Q11) : $P_{r} = \langle\Pi\rangle/c$, $B(r) = L_{\odot}/(4\pi r^{2})$, $F_{r} = \sigma L_{\odot}/(4\pi r^{2}c)$, $\nu = F_{g}/F_{r} \propto R$, $R_{c} \approx 0{,}2\ \mu$m ; queue = grains $R<R_{c}$ anti-solaires, traînée = grains $R>R_{c}$.
- Poynting–Robertson (Q12–Q15) : $\dot{L} = -\sigma L_{\odot}L/(4\pi m r^{2}c^{2})$, $t_{\odot} = 4\pi\rho R c^{2}r^{2}/(3L_{\odot}) \propto R$, d'où $R_{\max} \approx 1$ m depuis l'orbite de Mars en 4,5 Ga.
- Machine synchrone (Q16–Q22) : $f = pn/60$, $E = A\Omega$, $A = p\Phi_{0} \approx 0{,}36$ Wb, $V\sin(\phi-\psi) = L\omega I\cos\psi$, $P_{a} = VI\cos\phi = EI\cos\psi$, $C = AI\cos\psi$ (max à $\psi=0$).
- MLI (Q23–Q32) : MLI à porteuse triangulaire → créneau $\pm2V_{cc}$, $\alpha = \frac{1}{2}(1-V_{C}/V_{T,m})$ ; MLI précalculée → rangs impairs, 6 angles pour fondamental + élimination des rangs 3–11 ; surmodulation → fondamental $\eta V_{ch,\mathrm{eff}}$, harmoniques rejetées vers $kf_{d} \gg f$, courant sinusoïdal.

**Pré-requis à revoir** : PFD en coordonnées polaires et forces centrales, théorème de Gauss, onde électromagnétique plane et vecteur de Poynting, séries de Fourier et symétries d'un signal, modèle de la machine synchrone (diagramme de Fresnel, puissances en sinusoïdal), comparateurs et rapport cyclique.

**Questions classiques transposables** : Q1/Q6 (Kepler par deux voies), Q4 (viriel), Q10–Q11 (rapport de deux forces en 1/r², rayon critique), Q13–Q14 (équation différentielle à variables séparées sur le moment cinétique), Q17/Q19/Q22 (diagramme de Fresnel d'une machine synchrone), Q24–Q26 (spectre d'un signal à symétrie de demi-onde, élimination d'harmoniques), Q30 (convolution des spectres, produit de signaux).

**Limites** : les figures 1 à 8 n'ont pas été OCRisées ; pour les questions qui s'y appuient (diagrammes vectoriels fig. 3, chronogrammes fig. 5–8, photo 2), la méthode est donnée, les conventions sont explicitées et les réponses déductibles du texte sont indiquées — la revue détaille ces limites.
