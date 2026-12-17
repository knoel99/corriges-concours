# CCINP PC — Physique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/90aa817333cd41864c39cd99585e68ec2d0782c9#diff-6132a03ac2fbdf0d0db0c942b240c4ed282e0e324c3420ee48e141e3e76d96e0) |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2021 (épreuve PC2P, durée 4 h, **calculatrices autorisées**). Le sujet, intitulé « De la physique dans le vivant », est un problème de **trois parties indépendantes** (répartition indicative 30 % / 30 % / 40 %) comprenant **41 questions** :

- **Partie I — Le gecko (Q1–Q9)** : électrostatique du dipôle (potentiel, champ, énergie d'interaction dipôle–dipôle, force de Van der Waals moyenne), puis modèle de Hamaker de l'adhérence entre deux plans et application au gecko (Q8) et à son freinage sur une paroi (Q9, démarche de résolution de problème). Notions mobilisées : développement dipolaire, gradient en coordonnées sphériques, énergie potentielle d'interaction, analyse dimensionnelle, théorème de l'énergie cinétique ;
- **Partie II — Le manchot empereur (Q10–Q21)** : conduction thermique radiale en géométrie cylindrique (loi de Fourier, bilan sur une couronne, résistance thermique en série/parallèle), échanges conducto-convectif et radiatif à la surface, bilan du métabolisme. Notions mobilisées : loi de Fourier, régime stationnaire, loi de Stefan linéarisée, analogie loi d'Ohm thermique ;
- **Partie III — La feuille de lotus (Q22–Q41)** : tension superficielle (loi de Laplace, manomètre), interférométrie en lame mince (franges d'égale épaisseur, régression linéaire), écoulement de Poiseuille plan avec glissement (Navier-Stokes simplifiée, longueur de glissement, résistance hydraulique). Notions mobilisées : interférences à deux ondes, développements limités, nombre de Reynolds, conditions aux limites de Navier.

**Difficulté et gestion du temps** : 4 h pour 41 questions, soit environ 5–6 min par question en moyenne ; les trois parties sont indépendantes, on peut donc les enchaîner dans l'ordre sans risque. Les questions rapides et sûres sont les applications numériques directes (Q5, Q6, Q7, Q8, Q14, Q16–Q20, Q22–Q24, Q33, Q41) et les questions de cours (Q1, Q10–Q11, Q15, Q25, Q32). **Questions abordables à ne pas manquer** : Q2–Q4 (dipôle, formules classiques), Q12–Q13 (bilan de flux standard), Q22–Q24 (géométrie de calotte + Laplace), Q28–Q31 (interférométrie, prévoir le temps de la régression de Q31), Q35–Q38 (intégrations simples). La question Q9 demande une démarche de résolution de problème structurée (notations, hypothèses, calcul littéral, application numérique) : la soigner.

## Partie I — Le gecko

Cette partie enchaîne l'électrostatique d'un dipôle rigide (Q1–Q6) et son application à l'adhérence du gecko (Q7–Q9). **Rappel de cours** : le potentiel d'une charge ponctuelle q située en S vaut $V(M) = \frac{q}{4\pi\varepsilon_0 SM}$ ; dans l'approximation dipolaire ($r \gg a$), le potentiel d'un dipôle $\vec{p}$ en O vaut $V(M) = \frac{\vec{p}\cdot\vec{u_r}}{4\pi\varepsilon_0 r^2}$, et $\vec{E} = -\overrightarrow{\mathrm{grad}}\,V$.

L'énergie d'interaction d'un dipôle $\vec{p_2}$ placé dans un champ extérieur $\vec{E_1}$ est $\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}$, et le couple subi vaut $\vec{\Gamma} = \vec{p_2}\wedge\vec{E_1}$.

**I.1 — Interactions entre molécules polaires.**

### Q1
> [!INDICATION]
> « Polaire » renvoie à la polarité de la liaison : comparer les électronégativités des deux atomes de HCl.

> [!INDICATION]
> Le moment dipolaire va de la charge négative vers la charge positive ; l'exprimer avec q et la distance a = PN.

#### Solution
Dans HCl, la liaison H–Cl est covalente polarisée : le chlore, plus électronégatif que l'hydrogène, attire le doublet de liaison. La molécule porte une charge partielle +δ sur H et −δ sur Cl : les barycentres des charges positives et négatives sont distincts, d'où un **moment dipolaire permanent**.

Avec +q en P et −q en N, distantes de a = PN :

$$\boxed{\vec{p_1} = q\,\overrightarrow{NP} = qa\,\vec{u_z}}$$

### Q2
> [!INDICATION]
> Écrire V(M) comme la somme des potentiels créés par les deux charges, puis faire un développement limité en a/r.

> [!INDICATION]
> Quelle condition sur r devant a permet de négliger les termes d'ordre supérieur ? C'est l'approximation dipolaire.

#### Solution
$V_1(M) = \frac{q}{4\pi\varepsilon_0}\left(\frac{1}{MP} - \frac{1}{MN}\right)$. Dans l'**approximation dipolaire** $r \gg a$, on se limite au premier ordre en $a/r$.

La géométrie de la figure 1 donne $MP^2=r^2-ar\cos\theta+a^2/4$ et $MN^2=r^2+ar\cos\theta+a^2/4$. Avec $(1+x)^{-1/2}\simeq 1-x/2$, on obtient

$$
\begin{aligned}
\frac{1}{MP}&\simeq\frac{1}{r}\left(1+\frac{a\cos\theta}{2r}\right),\\
\frac{1}{MN}&\simeq\frac{1}{r}\left(1-\frac{a\cos\theta}{2r}\right).
\end{aligned}
$$

Les termes en $1/r$ se compensent. Avec $p_1=qa$, il vient

$$V_1(M) = \frac{\vec{p_1}\cdot\vec{u_r}}{4\pi\varepsilon_0 r^2}$$

En coordonnées sphériques, $\vec{p_1}\cdot\vec{u_r} = p_1\cos\theta$ :

$$\boxed{V_1(M) = \frac{p_1\cos\theta}{4\pi\varepsilon_0 r^2}}$$

### Q3
> [!INDICATION]
> Le champ dérive du potentiel : $\vec{E_1} = -\overrightarrow{\mathrm{grad}}\,V_1$. Utiliser la formule du gradient en coordonnées sphériques donnée dans les données de l'énoncé.

> [!INDICATION]
> Il n'y a pas de dépendance en φ (symétrie de révolution) : quelles composantes reste-t-il à calculer ?

#### Solution
$\overrightarrow{\mathrm{grad}}\,U = \frac{\partial U}{\partial r}\vec{u_r} + \frac{1}{r}\frac{\partial U}{\partial\theta}\vec{u_\theta}$ (pas de terme en $\vec{u_\phi}$ par symétrie) :

$$E_{1r} = -\frac{\partial V_1}{\partial r} = \frac{2p_1\cos\theta}{4\pi\varepsilon_0 r^3}$$

$$E_{1\theta} = -\frac{1}{r}\frac{\partial V_1}{\partial\theta} = \frac{p_1\sin\theta}{4\pi\varepsilon_0 r^3}$$

$$\boxed{\vec{E_1}(M) = \frac{p_1}{4\pi\varepsilon_0 r^3}\left(2\cos\theta\,\vec{u_r} + \sin\theta\,\vec{u_\theta}\right)}$$

> [!METHODE]
> Champ d'un dipôle : toujours passer par le potentiel (scalaire) puis dériver, plutôt que de sommer les champs des deux charges — le calcul est bien plus court en $r \gg a$.

### Q4
> [!INDICATION]
> En θ = 0, quelle est la direction de $\vec{E_1}(M)$ ? Le couple $\vec{p_2}\wedge\vec{E_1}$ fait tourner $\vec{p_2}$ vers quelle orientation ?

> [!INDICATION]
> L'équilibre stable est le minimum de l'énergie $\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}$ : discuter selon l'angle α.

#### Solution
En $\theta = 0$ : $\vec{E_1}(M) = \frac{2p_1}{4\pi\varepsilon_0 r^3}\vec{u_z}$, porté par l'axe. Le couple $\vec{\Gamma} = \vec{p_2}\wedge\vec{E_1}$ ramène $\vec{p_2}$ vers l'alignement avec $\vec{E_1}$ (couple de rappel pour un petit écart angulaire). L'énergie $\mathcal{E}_{12} = -p_2 E_1\cos\alpha$ est minimale pour α = 0 :

$$\boxed{\text{À l'équilibre stable, } \vec{p_2} \text{ est aligné avec } \vec{E_1} \text{ (} \alpha = 0 \text{), même sens}}$$

### Q5
> [!INDICATION]
> Utiliser $\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}(M)$ avec le champ de Q3 évalué en θ = 0, pour des moments alignés.

> [!INDICATION]
> Convertir p = 1 D en C·m avec la définition du debye donnée dans les données, puis comparer à $k_BT$ à T = 293 K.

#### Solution
Moments alignés sur l'axe :

$$\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}(M) = -\frac{2p^2}{4\pi\varepsilon_0 r^3}$$

Avec $p = 3{,}33\times10^{-30}$ C·m et $r = 5\times10^{-10}$ m :

$$\mathcal{E}_{12} = -\frac{2\times(3{,}33\times10^{-30})^2}{4\pi\times8{,}85\times10^{-12}\times(5\times10^{-10})^3} \approx -1{,}6\times10^{-21}\ \text{J}$$

$$k_BT = 1{,}38\times10^{-23}\times293 \approx 4{,}0\times10^{-21}\ \text{J}$$

$$\boxed{\frac{|\mathcal{E}_{12}|}{k_BT} \approx 0{,}4}$$

**Conclusion** : même ordre de grandeur que l'agitation thermique (un peu inférieure) — l'alignement est favorisé mais les orientations fluctuent à température ambiante.

> [!PIEGE]
> Ne pas conclure que l'interaction domine : à $|\mathcal{E}_{12}| < k_BT$, ce sont les fluctuations thermiques qui commandent en moyenne les orientations (c'est le point de départ de Q6).

### Q6
> [!INDICATION]
> L'énergie moyenne ne dépend que de $r$. Quelle composante du gradient faut-il calculer pour déterminer le sens de la force ?

> [!INDICATION]
> Pour $C_K$ : repartir de la formule donnée, avec p en C·m (1 D = 3,33×10⁻³⁰ C·m), ε₀ = 8,85×10⁻¹² F·m⁻¹ et $k_BT \approx 4{,}0\times10^{-21}$ J.

#### Solution
$$C_K = \frac{1}{k_BT}\left(\frac{p^2}{2\pi\varepsilon_0}\right)^2 = \frac{1}{4{,}04\times10^{-21}}\left(\frac{1{,}11\times10^{-59}}{5{,}56\times10^{-11}}\right)^2 \approx 9{,}8\times10^{-78}\ \text{J·m}^6$$

$$\boxed{C_K \sim 10^{-77}\ \text{J·m}^6}$$

À température suffisamment élevée, l'énoncé donne $\langle\mathcal{E}_{12}\rangle = -C_K/r^6$. La force qui en dérive vaut

$$\vec{F}_{1/2} = -\overrightarrow{\mathrm{grad}}\,\langle\mathcal{E}_{12}\rangle = -\frac{d\langle\mathcal{E}_{12}\rangle}{dr}\vec{u_r}$$

$$\boxed{\vec{F}_{1/2} = -\frac{6C_K}{r^7}\vec{u_r}}$$

$C_K > 0$ : la force est selon $-\vec{u_r}$, vers l'autre molécule → **attractive**.

> [!METHODE]
> Une énergie potentielle radiale $\mathcal{E}(r)$ donne une force radiale $F_r = -d\mathcal{E}/dr$ ; le signe de $F_r$ (par rapport à $\vec{u_r}$) indique attraction ($F_r<0$) ou répulsion ($F_r>0$).

**I.2 — Calcul de la force d'adhérence du gecko au plafond.**

### Q7
> [!INDICATION]
> f(D) est une force par unité de surface : écrire l'analyse dimensionnelle de $f = A/(6\pi D^3)$.

#### Solution
$[f] = \mathrm{N\cdot m^{-2}}$, donc :

$$
\begin{aligned}
[A] &= [f]\,[D]^3\\
    &= \mathrm{N\cdot m^{-2}\cdot m^3}\\
    &= \mathrm{N\cdot m}.
\end{aligned}
$$

$$\boxed{A \text{ est homogène à une énergie (joule)}}$$

### Q8
> [!INDICATION]
> Chaîne de calcul : force surfacique f(D) → force par spatule (aire d'un carré de côté 0,2 μm) → force par sétule (× 500 spatules) → nombre de sétules pour équilibrer le poids mg → pourcentage sur les 6 millions de sétules.

> [!INDICATION]
> Comparer le pourcentage obtenu (ordre de grandeur) aux 0,04 % mesurés par Autumn, et discuter la marge de sécurité réelle du gecko.

#### Solution
Poids : $mg = 0{,}050\times9{,}81 \approx 0{,}49$ N. Force surfacique à $D = 1$ nm, $A = 10^{-19}$ J :

$$f(D) = \frac{A}{6\pi D^3} = \frac{10^{-19}}{6\pi\times10^{-27}} \approx 5{,}3\times10^{6}\ \text{N·m}^{-2}$$

Aire d'une spatule : $s = (2\times10^{-7})^2 = 4\times10^{-14}$ m².

$$f_{\text{spatule}} = f(D)\,s \approx 2{,}1\times10^{-7}\ \text{N}$$

$$f_{\text{sétule}} = 500\,f_{\text{spatule}} \approx 1{,}06\times10^{-4}\ \text{N}$$

$$N_{\text{nécessaires}} = \frac{mg}{f_{\text{sétule}}} \approx \frac{0{,}49}{1{,}06\times10^{-4}} \approx 4{,}6\times10^{3}$$

$$\boxed{\frac{N_{\text{nécessaires}}}{6\times10^{6}} \approx 7{,}7\times10^{-4} \approx 0{,}08\ \%}$$

L'estimation est environ deux fois supérieure aux 0,04 % mesurés. Cet accord en ordre de grandeur **conforte l'explication de l'adhérence par les forces de Van der Waals**. Le gecko mobilise bien plus de sétules que le minimum statique : marge de sécurité pour les efforts dynamiques (courses à plusieurs m/s, chocs), surfaces réelles rugueuses, et possibilité de se détacher/rattacher à volonté.

### Q9
> [!INDICATION]
> Démarche de résolution de problème : définir les notations (m, h, F), poser les hypothèses (chute libre, force de cisaillement constante égale à 50 % de 10 N), mener le calcul littéral (vitesse après la chute par le TEC ou l'énergie, puis distance de freinage par le TEC), conclure par l'application numérique.

> [!INDICATION]
> Pendant le freinage le long du mur vertical, deux forces verticales agissent : le poids (dans le sens du mouvement) et le cisaillement (en sens inverse).

#### Solution
Le gecko de masse $m=50\ \mathrm{g}$ tombe sans vitesse initiale d'une hauteur $h=10\ \mathrm{cm}$. On l'assimile à un point matériel en translation verticale et on néglige la résistance de l'air.

Pendant le freinage, le mur exerce sur la patte une force de cisaillement verticale vers le haut, de norme constante $F=0{,}50\times 10\ \mathrm{N}=5\ \mathrm{N}$. La réaction normale ne travaille pas.

Le travail du poids pendant la chute donne $\tfrac12 mv^2=mgh$, où $v$ est la vitesse à la prise de contact.

Le théorème de l'énergie cinétique sur la distance de freinage $d$ donne $(mg - F)d = -\frac{1}{2}mv^2 = -mgh$.

L'arrêt est possible si $F>mg$, et la distance parcourue vaut

$$d=\frac{mgh}{F-mg}.$$

Numériquement, cette condition est satisfaite puisque $mg\simeq 0{,}49\ \mathrm{N}$.

$$v = \sqrt{2gh} = \sqrt{2\times9{,}81\times0{,}10} \approx 1{,}4\ \text{m·s}^{-1}$$

$$d\simeq\frac{0{,}050\times9{,}81\times0{,}10}{5 - 0{,}49}\ \mathrm{m}\approx 1{,}1\times10^{-2}\ \mathrm{m}$$

$$\boxed{d \approx 1\ \text{cm}}$$

(En négligeant le poids devant F : $d = mgh/F \approx 9{,}8$ mm — même ordre de grandeur.)

> [!METHODE]
> Vérifier la condition d'arrêt avant l'application numérique. La vitesse ne diminue que si $F>mg$, ce qui garantit aussi que $d$ est positive.

#### Compléments de cours — Partie I (dipôle et forces de Van der Waals)

**Dipôle électrique.** Deux charges +q et −q en P et N, distantes de a, forment un dipôle de moment $\vec{p} = q\overrightarrow{NP}$. À grande distance ($r \gg a$) : $V(M) = \frac{\vec{p}\cdot\vec{u_r}}{4\pi\varepsilon_0 r^2}$ et $\vec{E}(M) = \frac{1}{4\pi\varepsilon_0 r^3}\left[3(\vec{p}\cdot\vec{u_r})\vec{u_r} - \vec{p}\right]$, soit en coordonnées sphériques $\vec{E} = \frac{p}{4\pi\varepsilon_0 r^3}(2\cos\theta\,\vec{u_r} + \sin\theta\,\vec{u_\theta})$ (Q2–Q3).

**Énergie et couple d'un dipôle dans un champ extérieur.** $\mathcal{E} = -\vec{p}\cdot\vec{E}$, $\vec{\Gamma} = \vec{p}\wedge\vec{E}$ : le couple aligne le dipôle sur le champ ; l'alignement est l'équilibre stable (Q4). Deux dipôles alignés sur leur axe, à distance r : $\mathcal{E}_{12} = -\frac{2p^2}{4\pi\varepsilon_0 r^3}$ (Q5).

**Interaction moyenne de Keesom.** Les orientations fluctuent sous l'effet de l'agitation thermique. À température suffisamment élevée, le modèle de l'énoncé donne $\langle\mathcal{E}_{12}\rangle = -\frac{C_K}{r^6}$ avec $C_K = \frac{1}{k_BT}\left(\frac{p^2}{2\pi\varepsilon_0}\right)^2$, et la force associée $\vec{F} = -\frac{6C_K}{r^7}\vec{u_r}$ est attractive (Q6) : c'est une interaction de Van der Waals en $1/r^7$. Ordre de grandeur pour p = 1 D à T = 293 K : $C_K \sim 10^{-77}$ J·m⁶.

**Modèle de Hamaker.** Entre deux plans infinis séparés de D, la résultante des interactions de Van der Waals donne une force surfacique $f(D) = \frac{A}{6\pi D^3}$, où la constante de Hamaker A (homogène à une énergie, Q7) dépend des milieux et des densités moléculaires. Application (Q8) : une spatule carrée de 0,2 μm à D = 1 nm supporte ≈ 2×10⁻⁷ N avec A = 10⁻¹⁹ J ; il faut ≈ 0,08 % des sétules du gecko pour porter son poids, cohérent avec les 0,04 % mesurés expérimentalement.

## Partie II — Le manchot empereur

Cette partie construit la résistance thermique d'un cylindre creux (Q10–Q13), l'applique au manchot multicouche (Q14–Q20) et discute la thermorégulation sociale (Q21). **Rappel de cours** : loi de Fourier $\vec{j}_{th} = -\lambda\overrightarrow{\mathrm{grad}}\,T$ ; en régime stationnaire sans source, le flux thermique se conserve dans un tube de flux ; la résistance thermique $R_{th} = \Delta T/\Phi$ (K/W) s'associe en série quand le même flux traverse les milieux, en parallèle quand la même différence de température s'applique (les conductances $1/R_{th}$ s'ajoutent en parallèle). Loi de Stefan : un corps noir à T émet une puissance surfacique $\sigma T^4$ ; linéarisée entre deux températures proches, le flux radiatif surfacique net vaut $\phi_r \approx 4\sigma T_e^3(T_p - T_e)$.

**II.1 — Généralités.**

### Q10
> [!INDICATION]
> Relier l'énergie transférée pendant $dt$ à l'aire d'un élément de surface perpendiculaire au courant thermique.

#### Solution
$\lVert\vec{j}_{th}\rVert$ est la **puissance thermique par unité de surface perpendiculaire au flux** (densité surfacique de flux thermique) :

$$\boxed{\lVert\vec{j}_{th}\rVert \text{ en } \mathrm{W\cdot m^{-2}}}$$

### Q11
> [!INDICATION]
> Utiliser la loi de Fourier. De quelle coordonnée dépend la température et dans quel sens la chaleur se propage-t-elle spontanément ?

#### Solution
La loi de Fourier donne $\vec{j}_{th}=-\lambda\overrightarrow{\mathrm{grad}}\,T$. La température ne dépend que de $\rho$, donc seule la composante radiale du gradient subsiste.

$$\boxed{\vec{j}_{th} = -\lambda\frac{dT}{d\rho}\vec{u_\rho}}$$

Le signe moins traduit le second principe : la chaleur va des températures élevées vers les températures basses, dans le sens opposé à $\overrightarrow{\mathrm{grad}}\,T$.

### Q12
> [!INDICATION]
> Isoler la couronne entre $\rho$ et $\rho+d\rho$. Comment varie l'aire que traverse le courant thermique quand $\rho$ augmente ?

> [!INDICATION]
> En déduire dT/dρ, intégrer une première fois entre R1 et R2 pour exprimer Φ, une seconde fois entre R1 et ρ pour obtenir T(ρ).

#### Solution
La couronne ne contient aucune source et son énergie interne reste constante en régime stationnaire. Son bilan entre $t$ et $t+dt$ s'écrit

$$0=\bigl[\Phi(\rho)-\Phi(\rho+d\rho)\bigr]dt.$$

Le flux sortant à travers un cylindre de rayon $\rho$ est donc indépendant de $\rho$. D'après Q11,

$$\Phi=2\pi\rho\ell\,j_{th}(\rho)=-2\pi\rho\ell\lambda\frac{dT}{d\rho}.$$

On en déduit

$$\frac{dT}{d\rho} = -\frac{\Phi}{2\pi\lambda\ell}\frac{1}{\rho}$$

$$T(\rho) - T_1 = -\frac{\Phi}{2\pi\lambda\ell}\ln\frac{\rho}{R_1}$$

Entre $R_1$ et $R_2$ : $T_2 - T_1 = -\frac{\Phi}{2\pi\lambda\ell}\ln\frac{R_2}{R_1}$. En reportant :

$$\boxed{T(\rho) = \frac{T_1 - T_2}{\ln(R_1/R_2)}\ln\frac{\rho}{R_1} + T_1}$$

> [!METHODE]
> En régime stationnaire sans source, le flux se conserve. Pour un cylindre, l'aire $2\pi\rho\ell$ impose une densité de courant proportionnelle à $1/\rho$. Après intégration, le profil de température est logarithmique.

### Q13
> [!INDICATION]
> Quels rôles jouent la différence de température et le flux dans l'analogie avec la loi d'Ohm ? Reprendre la relation établie en Q12 aux deux bords.

#### Solution
Par définition, pour un flux orienté du cylindre chaud vers le cylindre froid,

$$R_{th} = \frac{T_1 - T_2}{\Phi}.$$

En divisant la relation de Q12 entre les deux bords par $-\Phi$, on obtient

$$\boxed{R_{th} = \frac{1}{2\pi\lambda\ell}\ln\frac{R_2}{R_1}}$$

(unité : K/W).

**II.2 — Détermination du métabolisme d'un manchot.**

### Q14
> [!INDICATION]
> Manchot d'eau : volume = masse / masse volumique ; puis V = πR²ℓ avec ℓ = 1,2 m.

#### Solution
Le volume du cylindre vérifie $V=\pi R^2\ell$. Pour un manchot assimilé à de l'eau,

$$V = \frac{m}{\rho_e} = 3{,}0\times10^{-2}\ \text{m}^3$$

$$R = \sqrt{\frac{V}{\pi\ell}} = \sqrt{\frac{3{,}0\times10^{-2}}{\pi\times1{,}2}} \approx 8{,}9\times10^{-2}\ \text{m}$$

$$\boxed{R \approx 9\ \text{cm} \sim 10\ \text{cm}}$$

### Q15
> [!INDICATION]
> Qu'advient-il de l'énergie fournie par le métabolisme si la température du manchot reste constante ?

#### Solution
En régime stationnaire, le manchot n'accumule pas d'énergie thermique. Pendant $dt$, le bilan entre production métabolique et pertes vers l'extérieur s'écrit $(\Pi_m-\Phi_{th})dt=0$. Ainsi,

$$\boxed{\Phi_{th} = \Pi_m}$$

### Q16
> [!INDICATION]
> Comparer les flux qui traversent les trois couches successives en régime stationnaire. Comment se combinent les écarts de température ?

> [!INDICATION]
> Appliquer Q13 à chaque couche en calculant ses rayons intérieur et extérieur à partir de $R$ et des épaisseurs.

#### Solution
En régime stationnaire sans source dans les couches, le même flux radial traverse la graisse, le duvet puis les plumes. Les écarts de température s'ajoutent, donc les résistances sont **en série**.

On pose $R_0=R$, $R_1=R_0+e_g$, $R_2=R_1+e_a$ et $R_3=R_2+e_p$. D'après Q13,

$$R_{th,1} = \frac{1}{2\pi\ell}\left(\frac{\ln(R_1/R_0)}{\lambda_g}+\frac{\ln(R_2/R_1)}{\lambda_a}+\frac{\ln(R_3/R_2)}{\lambda_p}\right).$$

$$R_{th,g} = \frac{\ln(0{,}12/0{,}10)}{2\pi\times0{,}20\times1{,}2} \approx 0{,}121\ \text{K/W}$$

$$R_{th,a} = \frac{\ln(0{,}13/0{,}12)}{2\pi\times0{,}026\times1{,}2} \approx 0{,}408\ \text{K/W}$$

$$R_{th,p} = \frac{\ln(0{,}15/0{,}13)}{2\pi\times0{,}035\times1{,}2} \approx 0{,}542\ \text{K/W}$$

$$\boxed{R_{th,1} \approx 1{,}07\ \text{K/W}}$$

> [!PIEGE]
> Ne pas remplacer les trois couches par un matériau de conductivité moyenne. Les épaisseurs se cumulent pour calculer les rayons et chaque couche contribue à la résistance par un logarithme du rapport de ses rayons.

### Q17
> [!INDICATION]
> Intégrer la densité de courant donnée sur la surface latérale, puis utiliser la définition de la résistance thermique.

#### Solution
La densité de courant est normale à la surface et de norme uniforme. Le flux vaut donc $\Phi_{cc}=hS(T_p-T_e)$. En divisant $T_p-T_e$ par ce flux, on obtient

$$\boxed{R_{th,cc} = \frac{1}{hS}}$$

### Q18
> [!INDICATION]
> Repérer le coefficient qui joue, pour le rayonnement, le rôle de $h$ en Q17. Exprimer la température absolue en kelvins.

#### Solution
Pour deux températures proches, le flux radiatif net est $\Phi_r=\phi_r S\simeq 4\sigma T_e^3(T_p-T_e)S$. Le rapport $(T_p-T_e)/\Phi_r$ donne, dans cette approximation,

$$\boxed{R_r = \frac{1}{4\sigma T_e^3 S}}$$

### Q19
> [!INDICATION]
> Entre quelles températures s'effectuent les deux transferts ? En déduire l'association des résistances.

> [!INDICATION]
> Calculer l'aire au niveau de la face extérieure du plumage en utilisant le dernier rayon de Q16.

#### Solution
Les deux transferts relient la face extérieure du plumage à l'atmosphère. Ils ont le même écart de température $T_p-T_e$ et leurs flux s'ajoutent. Les résistances sont donc **en parallèle**.

$$\frac{1}{R_{th,2}} = \frac{1}{R_{th,cc}} + \frac{1}{R_r} = hS + 4\sigma T_e^3 S$$

$$\boxed{R_{th,2} = \frac{1}{S(h+4\sigma T_e^3)}}$$

Le rayon extérieur est $R_3=R+e_g+e_a+e_p=0{,}15\ \mathrm{m}$. L'aire d'échange vaut $S=2\pi R_3\ell\approx 1{,}131\ \mathrm{m}^2$.

Pour $V=5{,}0\ \mathrm{m\,s^{-1}}$, on trouve $h=5{,}7+3{,}5\times5{,}0=23{,}2\ \mathrm{W\,m^{-2}\,K^{-1}}$. Avec $T_e\simeq256\ \mathrm K$, on a $4\sigma T_e^3\approx3{,}8\ \mathrm{W\,m^{-2}\,K^{-1}}$.

$$R_{th,2} \simeq \frac{1}{1{,}131\times27{,}0} \approx 3{,}27\times10^{-2}\ \text{K/W}$$

$$\boxed{R_{th,2} \approx 0{,}033\ \text{K/W}}$$

### Q20
> [!INDICATION]
> Suivre le flux du corps du manchot jusqu'à l'atmosphère en passant par la surface du plumage. Quelle température intermédiaire peut-on éliminer ?

#### Solution
Le flux qui arrive à la surface du plumage est intégralement transmis à l'atmosphère. En additionnant $T_i-T_p=R_{th,1}\Phi_{th}$ et $T_p-T_e=R_{th,2}\Phi_{th}$, on retrouve l'association **en série**.

$$R_{th,tot} = R_{th,1} + R_{th,2} \approx 1{,}104\ \text{K/W}$$

En conservant les valeurs non arrondies et en utilisant Q15,

$$\Pi_m = \frac{T_i - T_e}{R_{th,tot}} \simeq \frac{54{,}7}{1{,}104}\ \mathrm{W} \approx 49{,}5\ \mathrm{W}$$

$$\boxed{\Pi_m \approx 50\ \text{W}}$$

### Q21
> [!INDICATION]
> Comparer les ≈ 50 W du modèle aux trois valeurs mesurées (85, 52, 43 W) ; le modèle néglige quels effets (bases du cylindre, géométrie réelle) ?

> [!INDICATION]
> Pourquoi un grand groupe réduit-il les pertes : quelle partie de la surface est à l'abri du vent, et que devient le coefficient d'échange effectif ?

#### Solution
Le modèle (≈ 50 W) donne le bon ordre de grandeur mais sous-estime le manchot isolé (85 W) — il néglige les effets de bord (les deux bases du cylindre) et la géométrie réelle. En groupe compact, chaque individu a une partie de sa surface **à l'abri du vent** : la surface d'échange effective et le coefficient h effectif diminuent, donc les pertes baissent et le métabolisme nécessaire aussi (43 W en grands groupes, 52 W en petits groupes et 85 W en isolement).

#### Compléments de cours — Partie II (conduction thermique et échanges de surface)

**Loi de Fourier et bilan en stationnaire.** $\vec{j}_{th} = -\lambda\overrightarrow{\mathrm{grad}}\,T$ (Q11) ; en régime permanent sans source, la divergence de $\vec{j}_{th}$ est nulle, donc le flux $\Phi = \iint \vec{j}_{th}\cdot d\vec{S}$ se conserve le long d'un tube de flux.

En géométrie cylindrique (Q12) : $\Phi = -\lambda\frac{dT}{d\rho}2\pi\rho\ell = \text{cte}$, d'où $T(\rho)$ logarithmique et $R_{th} = \frac{\ln(R_2/R_1)}{2\pi\lambda\ell}$ (Q13). En cartésien (paroi plane d'épaisseur e) : $R_{th} = \frac{e}{\lambda S}$.

**Associations de résistances thermiques.** Même flux qui traverse → série ($R = \sum R_i$, Q16, Q20) ; même différence de température aux bornes → parallèle ($\frac{1}{R} = \sum \frac{1}{R_i}$, Q19).

**Échanges de surface.** Conducto-convection (loi de Newton) : $\vec{j} = h(T_p - T_e)\vec{u_n}$, d'où $R_{cc} = \frac{1}{hS}$ (Q17). Rayonnement entre corps noirs proches : $\phi_r \approx 4\sigma T_e^3(T_p - T_e)$, d'où $R_r = \frac{1}{4\sigma T_e^3 S}$ (Q18). Les deux effets coexistent en parallèle (Q19).

**Bilan du manchot (Q20).** $R_{th,tot}=R_{th,1}+R_{th,2}\approx 1{,}104$ K/W et $\Pi_m=\Delta T/R_{th,tot}\approx 49{,}5$ W, conforme à l'ordre de grandeur annoncé de 50 W. Les plumes apportent la plus grande résistance thermique (0,542 K/W), devant l'air du duvet (0,408 K/W) et la graisse (0,121 K/W).

## Partie III — La feuille de lotus

Cette partie enchaîne deux mesures (tension superficielle par bulle, Q22–Q24 ; angle de contact par interférométrie, Q25–Q31) et une étude d'écoulement avec glissement (Q32–Q41). **Rappel de cours** : loi de Laplace pour une bulle (deux interfaces) $\Delta P = \frac{4\gamma}{R}$ ; manomètre à liquide : $\Delta P = \rho g h$ ; interférences à deux ondes : différence de marche δ, ordre d'interférences $p = \delta/\lambda_0$, frange brillante si p est entier.

Équation de Navier-Stokes $\rho(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v} = -\overrightarrow{\mathrm{grad}}\,P + \eta\Delta\vec{v}$ ; nombre de Reynolds $Re = \rho V h/\eta$ (pour une hauteur de canal $h$) ; écoulement parallèle $v_x(z)$ : le terme convectif est nul identiquement.

**III.1 — Mesure d'une tension superficielle.**

### Q22
> [!INDICATION]
> La bulle est une portion de sphère de rayon R posée sur un cercle d'ouverture de rayon a ; la hauteur de la calotte est b. Écrire la relation de Pythagore entre a, R−b et R.

#### Solution
Le cercle d'ouverture appartient à la sphère : $a^2 + (R-b)^2 = R^2$, soit $a^2 = 2Rb - b^2$ :

$$\boxed{R = \frac{a^2+b^2}{2b}}$$

### Q23
> [!INDICATION]
> Un manomètre à eau mesure une différence de pression par la dénivellation h : écrire l'hydrostatique dans les deux branches.

#### Solution
La branche ouverte en B est à la pression atmosphérique. En négligeant le poids de l'air, la pression en A est celle de la bulle. Dans l'eau au repos, $P+\rho_e gz$ est constant pour un axe vertical ascendant. Comme $z_B-z_A=h$, on obtient $\Delta P=P_A-P_B=\rho_e g(z_B-z_A)$.

$$\boxed{\Delta P = \rho_e\,g\,h}$$

### Q24
> [!INDICATION]
> Combiner la loi de Laplace $\Delta P = 4\gamma/R$ avec Q22 et Q23 pour exprimer γ, puis appliquer numériquement avec b = 2a = 2,0 mm et h = 9,0 mm.

> [!INDICATION]
> Comparer le résultat à $\gamma_e = 0{,}073\ \mathrm{N\,m^{-1}}$. Quel rôle joue le savon ?

#### Solution
$$\gamma = \frac{R\Delta P}{4} = \frac{\rho_e g h(a^2+b^2)}{8b}$$

$$\gamma = \frac{10^{3}\times9{,}81\times9{,}0\times10^{-3}\times5\times10^{-6}}{1{,}6\times10^{-2}} \approx 2{,}8\times10^{-2}\ \text{N·m}^{-1}$$

$$\boxed{\gamma \approx 0{,}028\ \text{N·m}^{-1}}$$

Environ 2,6 fois moins que $\gamma_e = 0{,}073$ N·m⁻¹ : **le savon (tensioactif) abaisse fortement la tension superficielle**. Ses molécules s'adsorbent à l'interface eau/air et en diminuent l'énergie par unité d'aire.

> [!PIEGE]
> La loi de Laplace d'une bulle comporte 4γ/R (deux interfaces liquide/air), pas 2γ/R (goutte, une interface).

**III.2 — Mesure d'un angle de contact.**

### Q25
> [!INDICATION]
> Comparer les trajets des rayons réfléchis en P et en I. Quelle grandeur locale fixe leur déphasage ? Utiliser la symétrie de la goutte.

#### Solution
La différence de marche en P ne dépend que de e(r) : d'où le nom de **franges d'égale épaisseur**. Par symétrie de révolution autour de $(O,\vec{u_z})$, e ne dépend que de r : les franges sont des **cercles centrés sur l'axe**.

### Q26
> [!INDICATION]
> Quel plan faut-il conjuguer avec le capteur de la caméra pour y former une image nette des franges ?

#### Solution
Les franges sont localisées près du **plan du substrat**. On les observe avec un **microscope focalisé sur le substrat**. On peut aussi former l'image agrandie de ce plan sur le capteur d'une caméra à l'aide d'une lentille convergente.

### Q27
> [!INDICATION]
> P appartient à la sphère de centre O et de rayon R. Exprimer la cote de P au-dessus du substrat ; utiliser la ligne de contact (r = d/2, e = 0) pour situer O.

#### Solution
Ligne de contact : $d/2 = R\sin\theta_E$, donc O est à la profondeur $R\cos\theta_E$ sous le substrat. Le rayon au point de contact est perpendiculaire à la tangente, donc il fait l'angle $\theta_E$ avec la verticale.

Les projections de $\overrightarrow{OP}$ donnent

$$r^2+\bigl(e(r)+R\cos\theta_E\bigr)^2=R^2.$$

Le point P étant au-dessus de O, on retient la racine positive.

$$\boxed{e(r) = \sqrt{R^2 - r^2} - R\cos\theta_E}$$

### Q28
> [!INDICATION]
> Utiliser la relation entre le rayon d'ouverture $d/2$ et le rayon de courbure $R$ obtenue en Q27.

> [!INDICATION]
> Comparer $r/R$ à $\sin\theta_E$ pour déterminer jusqu'à quel ordre développer la racine carrée.

#### Solution
$$R = \frac{d}{2\sin\theta_E} \simeq \frac{d}{2\theta_E}\left(1+\frac{\theta_E^2}{6}\right).$$

En effet, $\sin\theta_E/\theta_E\simeq 1-\theta_E^2/6$ à l'ordre deux. Comme $r/R\leq\sin\theta_E$, les deux termes conservés dans $e(r)/R$ sont déjà d'ordre deux. La valeur dominante $R\simeq d/(2\theta_E)$ suffit donc pour calculer l'épaisseur.

$$e(r) \approx R - \frac{r^2}{2R} - R\left(1-\frac{\theta_E^2}{2}\right) = \frac{R\theta_E^2}{2} - \frac{r^2}{2R}$$

Avec $\frac{R\theta_E^2}{2} \approx \frac{d\theta_E}{4}$ et $\frac{r^2}{2R} \approx \frac{r^2\theta_E}{d}$ :

$$\boxed{e(r) \approx \frac{d\theta_E}{4}\left(1 - \frac{4r^2}{d^2}\right)}$$

### Q29
> [!INDICATION]
> Quelle distance géométrique supplémentaire parcourt le rayon réfléchi sur le substrat ? Passer au chemin optique, puis à l'ordre d'interférences.

#### Solution
Le second rayon effectue un aller-retour supplémentaire dans l'épaisseur $e(r)$ d'indice $n_\ell$. Avec les hypothèses de l'énoncé sur les réflexions,

$$\delta(r) = 2n_\ell e(r)$$

L'ordre d'interférences vaut $\delta(r)/\lambda_0$. Avec Q28,

$$\boxed{p(r) = \frac{2n_\ell e(r)}{\lambda_0} \simeq \frac{n_\ell d\theta_E}{2\lambda_0}\left(1-\frac{4r^2}{d^2}\right)}$$

### Q30
> [!INDICATION]
> Repérer les entiers strictement compris entre $0$ et $p(0)$. Distinguer le cas où le centre lui-même est brillant et examiner séparément le bord de la goutte.

#### Solution
On écrit $p(0)=p_0+\varepsilon$ avec $p_0$ entier et $0\leq\varepsilon<1$. L'ordre décroît du centre jusqu'à zéro au bord. Les anneaux brillants **strictement intérieurs** à la goutte correspondent aux ordres entiers tels que $0<p<p(0)$.

- Si $0<\varepsilon<1$, le premier ordre rencontré est $p_0$ et le dernier est 1, à condition que $p_0\geq 1$.
- Si $\varepsilon=0$, le maximum d'ordre $p_0$ est un point au centre. Le premier anneau éventuel a donc pour ordre $p_0-1$.

Pour les anneaux numérotés à partir de $m=1$, on obtient

$$
\boxed{p(r_m)=\begin{cases}
p_0-m+1 & \text{si } 0<\varepsilon<1,\\
p_0-m & \text{si } \varepsilon=0.
\end{cases}}
$$

$$
\boxed{N_{\mathrm{int}}=\begin{cases}
p_0 & \text{si } 0<\varepsilon<1,\\
p_0-1 & \text{si } \varepsilon=0.
\end{cases}}
$$

Au bord $r=d/2$, l'épaisseur s'annule et les deux interfaces se rejoignent. Si l'on compte aussi ce cercle d'ordre zéro comme un anneau brillant du modèle, on obtient **$p_0+1$ anneaux** pour $\varepsilon>0$ et **$p_0$ anneaux** pour $\varepsilon=0$.

### Q31
> [!INDICATION]
> Égaler les deux expressions de l'ordre obtenues en Q29 et Q30. Quelle fonction de $r_m$ porter en ordonnée pour obtenir une droite en fonction du numéro $m$ ?

> [!INDICATION]
> Ajuster une droite aux six points du tableau 2 sans imposer le passage par l'origine. Dans quelles unités faut-il exprimer la pente ?

#### Solution
Avec $A=n_\ell d\theta_E/(2\lambda_0)$, les questions 29 et 30 donnent, pour un centre d'ordre non entier,

$$p(r_m) = A\left(1-\frac{4r_m^2}{d^2}\right) = p_0 - m + 1.$$

$$\frac{4A}{d^2}r_m^2 = A - p_0 - 1 + m.$$

On trace $r_m^2$ en ordonnée en fonction de $m$ en abscisse. La pente de la droite vaut $s=d^2/(4A)$. Si le centre est brillant, seul le terme constant change.

Régression sur $r_m^2 = 900\ ;\ 2116\ ;\ 3249\ ;\ 4489\ ;\ 5625\ ;\ 6889\ \mu\text{m}^2$ :

$$s \approx 1{,}19\times10^{3}\ \mu\text{m}^2 = 1{,}19\times10^{-9}\ \text{m}^2$$

On en déduit $A=d^2/(4s)$, puis

$$\theta_E = \frac{2\lambda_0 A}{n_\ell d} = \frac{\lambda_0 d}{2n_\ell s}$$

$$\theta_E \simeq \frac{658\times10^{-9}\times174\times10^{-6}}{2\times1{,}4\times1{,}19\times10^{-9}} \approx 3{,}4\times10^{-2}\ \text{rad}$$

$$\boxed{\theta_E \approx 0{,}034\ \text{rad} \approx 2^\circ}$$

Cohérent avec l'hypothèse $\theta_E \ll 1$ rad.

> [!METHODE]
> Pour exploiter des anneaux d'interférence : chercher la combinaison des données expérimentales qui est affine (ici $r_m^2$ en fonction de $m$), la pente donne directement la grandeur cherchée — plus fiable que deux points isolés.

**III.3 — Glissement d'un liquide sur une paroi solide en microfluidique.**

### Q32
> [!INDICATION]
> Identifier l'accélération de la particule fluide en régime stationnaire, puis les deux densités volumiques de force qui la déterminent.

#### Solution
- $\rho(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v}$ : terme d'inertie, produit de la masse volumique par l'accélération convective de la particule fluide ;
- $-\overrightarrow{\mathrm{grad}}\,P$ : force de pression par unité de volume ;
- $\eta\Delta\vec{v}$ : terme visqueux, force de frottement visqueux par unité de volume.

### Q33
> [!INDICATION]
> Choisir la hauteur du canal comme longueur caractéristique du nombre de Reynolds. Quels termes de l'équation ce nombre permet-il de comparer ?

#### Solution
$$Re = \frac{\rho V h}{\eta} = \frac{10^{3}\times10^{-3}\times10^{-5}}{10^{-3}}$$

$$\boxed{Re=10^{-2} \ll 1}$$

Le rapport des ordres de grandeur des termes convectif et visqueux est de l'ordre de $Re$. On néglige donc le premier et l'on obtient l'équation de Stokes $\vec{0} = -\overrightarrow{\mathrm{grad}}\,P + \eta\Delta\vec{v}$.

### Q34
> [!INDICATION]
> Calculer $(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v}$ avec $\vec{v} = v_x(z)\vec{u_x}$ : quelles dérivées partielles de $v_x$ interviennent ?

#### Solution
$$(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v} = v_x(z)\frac{\partial v_x}{\partial x}\vec{u_x} = \vec{0}$$

car $v_x$ ne dépend pas de x : la simplification est **exacte, quel que soit Re** (Q33 n'est qu'un cas particulier).

### Q35
> [!INDICATION]
> Avec $\vec{v} = v_x(z)\vec{u_x}$, projeter l'équation de Stokes sur les trois axes et utiliser ∂P/∂x = −K.

#### Solution
$\Delta\vec{v} = \frac{d^2v_x}{dz^2}\vec{u_x}$ ; les composantes transversales donnent $\partial P/\partial y = \partial P/\partial z = 0$ ; selon $\vec{u_x}$ :

$$\boxed{-\frac{\partial P}{\partial x} + \eta\frac{\partial^2 v_x}{\partial z^2} = 0}$$

### Q36
> [!INDICATION]
> Intégrer deux fois l'équation de Q35. Soustraire les conditions aux deux parois pour éliminer la constante additive.

#### Solution
Puisque $\partial P/\partial x=-K$, on a $v_x''=-K/\eta$. Deux intégrations donnent

$$v_x(z) = -\frac{K}{2\eta}z^2 + C_1 z + C_2.$$

La différence $v_x(h/2)-v_x(-h/2)$ vaut $C_1h$. D'après les conditions de Navier, elle vaut aussi $-L_g[v'_x(h/2)+v'_x(-h/2)]=-2L_gC_1$. Ainsi $(h+2L_g)C_1=0$, donc $C_1=0$.

En $z = +h/2$ : $v_x = -L_g\frac{dv_x}{dz}$ donne

$$-\frac{Kh^2}{8\eta} + C_2 = \frac{KL_g h}{2\eta}$$

$$C_2 = \frac{K}{2\eta}\left(\frac{h^2}{4}+L_g h\right)$$

$$\boxed{v_x(z) = \frac{K}{2\eta}\left(\frac{h^2}{4}-z^2\right) + \frac{KL_g h}{2\eta}}$$

> [!PIEGE]
> Le profil parabolique usuel (Poiseuille sans glissement) correspond à $C_2=Kh^2/(8\eta)$. Le glissement ajoute le terme constant $KL_g h/(2\eta)$ et décale toute la parabole.

### Q37
> [!INDICATION]
> Annuler $v_x(z_0)$, puis développer la racine carrée au premier ordre en $L_g/h$. Comparer avec l'extrapolation de la tangente à la paroi.

#### Solution
La condition $v_x(z_0)=0$ donne $z_0^2=h^2/4+L_g h$. Les deux plans ont pour cotes

$$z_0=\pm\sqrt{\frac{h^2}{4}+L_g h}.$$

Pour $L_g\ll h$, on développe $\sqrt{1+4L_g/h}$ au premier ordre.

$$z_0\approx\pm\left(\frac{h}{2}+L_g\right)$$

$$\boxed{L_g \simeq |z_0| - \frac{h}{2}}$$

Le prolongement de la parabole s'annule donc, au premier ordre, à la distance $L_g$ au-delà de chaque paroi. Pour la tangente au profil, cette distance est exacte, car la condition de Navier donne $v_x(h/2)+L_g v'_x(h/2)=0$ à la paroi supérieure, et de même par symétrie en bas. C'est l'origine du nom de **longueur de glissement**.

### Q38
> [!INDICATION]
> Décomposer la section en bandes de largeur $\ell$ et de hauteur $dz$. Quelle est la vitesse normale à chaque bande ?

#### Solution
Le débit élémentaire à la cote $z$ vaut $dD_v = v_x(z)\,\ell\,dz$. En intégrant le profil de Q36, on obtient

$$D_v = \ell\int_{-h/2}^{h/2}v_x(z)\,dz$$

$$D_v = \ell\frac{K}{2\eta}\left[L_g h^2 + \frac{h^3}{4}-\frac{h^3}{12}\right]$$

$$\boxed{D_v = \frac{K\ell h^3}{12\eta}\left(1+\frac{6L_g}{h}\right)}$$

### Q39
> [!INDICATION]
> Intégrer le gradient de pression constant sur la longueur $L$ en respectant le signe de la perte de charge.

#### Solution
En intégrant $dP/dx=-K$ entre l'entrée et la sortie, on trouve $P(L)-P(0)=-KL$, d'où

$$\Delta P = P(0)-P(L) = KL$$

$$\boxed{K = \frac{\Delta P}{L}}$$

### Q40
> [!INDICATION]
> Éliminer $K$ entre les résultats de Q38 et Q39. Quelles grandeurs jouent les rôles de la tension et du courant dans la loi d'Ohm ?

#### Solution
$$D_v = \frac{\Delta P\,\ell h^3}{12\eta L}\left(1+\frac{6L_g}{h}\right)$$

La relation $\Delta P=R_h D_v$ est donc vérifiée avec

$$\boxed{R_h = \frac{12\eta L}{\ell h^3(1+6L_g/h)}}$$

Analogie électrique : $\Delta P$ joue le rôle de la tension, $D_v$ celui du courant, $R_h = \Delta P/D_v$ celui de la résistance (loi d'Ohm hydraulique).

### Q41
> [!INDICATION]
> Simplifier le rapport en utilisant $L_g=0$ pour le canal sans glissement. Interpréter le résultat à débit fixé, puis à perte de charge fixée.

#### Solution
Pour $L_g=0$, la résistance vaut $R_{h,ng}=12\eta L/(\ell h^3)$. Pour $L_g/h=0{,}5$, on obtient

$$\frac{R_h}{R_{h,ng}} = \frac{1}{1+6L_g/h} = \frac{1}{1+3}$$

$$\boxed{\frac{R_h}{R_{h,ng}} = 0{,}25}$$

**Conclusion** : avec $L_g=h/2$, la résistance hydraulique est divisée par 4. À débit fixé, la perte de charge et la contrainte de cisaillement à la paroi sont donc divisées par 4. En effet, d'après Q36 et Q39,

$$\eta\,|v'_x(\pm h/2)|=\frac{Kh}{2}=\frac{\Delta P\,h}{2L}.$$

À perte de charge fixée, cette contrainte reste inchangée et le débit est multiplié par 4.

#### Compléments de cours — Partie III (tension superficielle, interférences, écoulement avec glissement)

**Tension superficielle et loi de Laplace.** L'interface liquide/air d'énergie surfacique γ présente une surpression de Laplace : $\Delta P = \frac{2\gamma}{R}$ pour une goutte (une interface), $\Delta P = \frac{4\gamma}{R}$ pour une bulle (deux interfaces). Mesure par bulle (Q22–Q24) : géométrie de la calotte $R = \frac{a^2+b^2}{2b}$, manomètre $\Delta P = \rho_e g h$, d'où $\gamma = \frac{\rho_e g h(a^2+b^2)}{8b}$ ; le savon abaisse γ de 0,073 à ≈ 0,028 N·m⁻¹.

**Interférométrie en lame mince.** Deux ondes réfléchies interfèrent ; la différence de marche vaut $\delta=2ne$ pour un aller-retour à incidence normale dans une lame d'épaisseur $e$ et d'indice $n$, en l'absence de déphasage relatif à la réflexion. L'ordre d'interférences vaut $p=\delta/\lambda_0$ ; frange brillante si p entier. Franges d'égale épaisseur : cercles si e = e(r) (Q25).

Pour une calotte sphérique de faible ouverture (Q27–Q28) : $e(r) \approx \frac{d\theta_E}{4}(1-\frac{4r^2}{d^2})$, donc $p(r) \simeq \frac{n_\ell d\theta_E}{2\lambda_0}(1-\frac{4r^2}{d^2})$ (Q29). D'un anneau brillant au suivant, l'ordre diminue d'une unité (Q30). Ainsi $r_m^2$ est affine en $m$ et la pente donne $\theta_E$ (Q31).

**Écoulement de Poiseuille plan avec glissement.** Navier-Stokes : $\rho(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v} = -\overrightarrow{\mathrm{grad}}\,P + \eta\Delta\vec{v}$ (Q32). Nombre de Reynolds $Re = \rho V h/\eta$ : à Re ≪ 1, Stokes (Q33) ; de toute façon, un écoulement parallèle $v_x(z)$ annule le terme convectif identiquement (Q34), d'où $-\partial P/\partial x + \eta\partial^2 v_x/\partial z^2 = 0$ (Q35).

Conditions de Navier (glissement) : $v_x(\pm h/2) = \mp L_g\frac{\partial v_x}{\partial z}$, d'où $v_x(z) = \frac{K}{2\eta}(\frac{h^2}{4}-z^2) + \frac{KL_g h}{2\eta}$ (Q36). Pour $L_g\ll h$, le profil s'annule fictivement à $|z_0| = \sqrt{h^2/4+L_g h} \approx h/2 + L_g$. La **longueur de glissement** $L_g$ s'obtient exactement par extrapolation de la tangente à la paroi (Q37).

Débit $D_v = \frac{K\ell h^3}{12\eta}(1+\frac{6L_g}{h})$ (Q38), perte de charge $\Delta P = KL$ (Q39), d'où la **résistance hydraulique** $R_h = \frac{12\eta L}{\ell h^3(1+6L_g/h)}$ (Q40) — analogue à une résistance électrique. Pour $L_g/h = 0{,}5$, $R_h/R_{h,ng} = 1/4$ (Q41).

## Bilan

**Méthodes à retenir** :

- Électrostatique du dipôle : approximation dipolaire $r \gg a$, $V = \frac{\vec{p}\cdot\vec{u_r}}{4\pi\varepsilon_0 r^2}$, champ par dérivation (Q2–Q3) ; énergie $-\vec{p}\cdot\vec{E}$, couple $\vec{p}\wedge\vec{E}$, équilibre stable dans le sens du champ (Q4).
  Interaction moyenne en $-C_K/r^6$, force attractive en $1/r^7$ (Q5–Q6) ; modèle de Hamaker $f = A/(6\pi D^3)$ et chaîne de calcul spatule → sétule → pourcentage (Q7–Q8) ; TEC pour le freinage (Q9).
- Thermique : loi de Fourier, flux conservé en stationnaire sur un tube de flux, profil logarithmique en cylindrique et $R_{th} = \frac{\ln(R_2/R_1)}{2\pi\lambda\ell}$ (Q11–Q13) ; associations série/parallèle des résistances thermiques (Q16, Q19, Q20) ; échanges de surface conducto-convectif ($1/hS$) et radiatif linéarisé ($1/(4\sigma T_e^3 S)$) (Q17–Q18).
- Ondes et surfaces : loi de Laplace bulle $4\gamma/R$ (Q24), interférences en lame mince $\delta = 2ne$, $p = \delta/\lambda_0$, franges d'égale épaisseur circulaires (Q25–Q29), exploitation par régression affine de $r_m^2$ (Q30–Q31).
- Mécanique des fluides : Navier-Stokes et ses trois termes (Q32), Re et Stokes (Q33), écoulement parallèle (Q34–Q35), conditions de Navier et longueur de glissement (Q36–Q37), débit et résistance hydraulique (Q38–Q41).

**Pré-requis à revoir** : gradient en coordonnées sphériques et cylindriques, développements limités, loi de Fourier et résistances thermiques, loi de Laplace, interférences à deux ondes, Navier-Stokes et nombre de Reynolds, TEC.

**Questions classiques transposables** : Q2–Q3 (champ de dipôle, formule de cours), Q12–Q13 (conduction cylindrique, profil log), Q16/Q19 (série/parallèle thermiques), Q24 (Laplace + manomètre), Q28–Q31 (lame mince, petits angles, régression), Q36–Q41 (Poiseuille avec glissement, résistance hydraulique).

**Grandeurs numériques de référence** : $\mathcal{E}_{12} \approx -1{,}6\times10^{-21}$ J et $k_BT \approx 4{,}0\times10^{-21}$ J (Q5) ; $C_K \sim 10^{-77}$ J·m⁶ (Q6) ; 0,08 % des sétules (Q8) ; d ≈ 1 cm (Q9).

$R_{th,1} \approx 1{,}07$ K/W, $R_{th,2} \approx 0{,}033$ K/W, $\Pi_m \approx 49{,}5$ W (Q16, Q19, Q20) ; $\gamma \approx 0{,}028$ N/m (Q24) ; $\theta_E \approx 0{,}034$ rad (Q31) ; Re = 10⁻² (Q33) ; $R_h/R_{h,ng} = 0{,}25$ (Q41).
