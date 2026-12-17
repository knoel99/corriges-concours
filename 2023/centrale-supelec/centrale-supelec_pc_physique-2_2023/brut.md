# Centrale-Supélec PC — Physique 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e36738c0b7d08947eda545d36e03c7964a7d61be#diff-ade45e83b96102cde271dfd715d31aba4d008fd50417eac961fd2d1738149770) |

## Présentation du sujet

L'épreuve, d'une durée de 4 heures avec calculatrice autorisée, porte sur la révision du SI entrée en vigueur en 2019. Les Q1 à Q20 relient une masse à des mesures électriques et cinématiques au moyen de la balance de Kibble. Les Q21 à Q43 relient une température aux fréquences de résonance acoustique d'un gaz. Dans les deux expériences, il faut distinguer la relation physique idéale des conditions de sa réalisation.

## Partie I — Redéfinition du kilogramme

### I.A – Prototype international du kilogramme

### Q1
#### Solution

Rapportée à la masse du prototype, la différence vaut, en valeur absolue,

$$\boxed{\frac{|\Delta m|}{m}=\frac{35\times10^{-9}\ \mathrm{kg}}{1\ \mathrm{kg}}=3{,}5\times10^{-8}}$$

L'adsorption d'eau ou de contaminants, leur élimination par nettoyage et les pertes de matière par manipulation peuvent affecter différemment le prototype et ses copies. La comparaison seule ne permet pas d'attribuer l'écart au prototype plutôt qu'aux copies.

### Q2
#### Solution

**Un artéfact unique ne permet pas de reproduire indépendamment l'unité.** Il faut y accéder ou utiliser des étalons secondaires, avec des incertitudes de transfert. Il peut être altéré, perdu ou détruit ; sa propre dérive n'est pas décelable par comparaison avec lui-même.

### I.B – Principe de la balance de Kibble

**I.B.1) Phase statique**

### Q3
#### Solution

La masse et la bobine étant de part et d'autre du pivot, la force magnétique sur la bobine doit être **vers le bas** pour que son moment s'oppose à celui du poids ajouté.

```text
        bobine ───────── pivot ───────── masse
           ↓ F                             ↓ mg

Vue de dessus, au point le plus à droite de la spire :
           ↑ courant
           • ──→ B radial
           ⊗ force (vers le bas, entrant dans la vue)
```

On compte $I$ positivement dans ce sens : **antihoraire vu de dessus**, soit $-\vec u_\theta$ avec $\vec u_z$ vers le bas et une base cylindrique directe. Chaque élément de force de Laplace $I\,\mathrm d\vec l\times\vec B$ est dirigé suivant $+\vec u_z$. Sur la longueur totale $l$,

$$\boxed{\vec F=BlI\,\vec u_z}$$

### Q4
#### Solution

Les moments des charges initiales s'annulent. La figure 1 montre des bras de levier égaux par symétrie par rapport au plan $(yCz)$ (le plan $(xCz)$ cité dans le sujet est une coquille). L'équilibre des moments des deux forces supplémentaires impose $BlI=mg$. Ainsi,

$$\boxed{m=\frac{BlI}{g}}$$

### Q5
#### Solution

Pour $N$ spires de diamètre moyen $d$, $l=N\pi d$, soit environ $490\ \mathrm m$. La masse vaut

$$\boxed{m=\frac{BN\pi d\,|I|}{g}\simeq 0{,}50\ \mathrm{kg}}$$

### Q6
#### Solution

On retranche l'équilibre initial avec la tare. Avec le courant positif pour une force descendante sur la bobine, les deux équilibres successifs donnent

$$BlI_1=m'g$$

$$BlI_2+mg=m'g$$

D'où, par différence,

$$\boxed{m=\frac{Bl}{g}(I_1-I_2)}$$

Ni $M$ ni $m'$ n'ont à être connus pour calculer $m$. Un décalage de force constant entre les deux pesées s'élimine. De plus, dans la différence, le poids de $m$ et la variation de force magnétique agissent **du même côté, avec le même bras de levier** : le rapport des longueurs des deux bras n'intervient plus. Le choix de $m'$ permet aussi de répartir l'effort entre les deux courants.

### Q7
#### Solution

Pour $m'=m/2$, $BlI_1=mg/2$ et $BlI_2=-mg/2$, donc

$$\boxed{I_2=-I_1}$$

Les puissances dissipées par effet Joule sont alors identiques dans les deux pesées, à résistance inchangée.

**I.B.2) Phase dynamique**

### Q8
#### Solution

Le couplage idéal de la bobine avec le champ vérifie le bilan de puissance $EI+\vec F\cdot\vec v=0$. En effet, la puissance de la force de Laplace vaut $BlIv$ d'après Q3, et la puissance électrique orientée $EI$ vaut $-BlIv$. Avec la force d'équilibrage de Q4, $BlI=mg$, ce bilan s'écrit

$$\boxed{EI+mgv=0}$$

On égalise en valeur absolue une **puissance électrique** et une **puissance mécanique**, exprimées en watts. Il s'agit de puissances virtuelles : la force est déterminée en phase statique, la vitesse et la f.é.m. en phase dynamique.

### Q9
#### Solution

On utilise un interféromètre de Michelson éclairé par le laser. Le miroir mobile, solidaire de la bobine, se déplace suivant le faisceau à incidence normale. Le miroir de référence est fixe sur le bâti et légèrement incliné pour former un coin d'air. À la sortie de la séparatrice, dans la zone de recouvrement des deux faisceaux, une lentille forme sur le CCD une image du plan des franges près des miroirs.

Sur un pixel fixe, on enregistre l'intensité avec une cadence supérieure à $2f_d$ et un temps de pose court devant $1/f_d$. On compte $N_f$ cycles de l'intensité pendant $\Delta t$, au cours du déplacement uniforme. En assimilant l'indice du trajet à 1, le déplacement $v\Delta t$ modifie la différence de marche de $2v\Delta t$. Chaque cycle correspond à une variation d'une longueur d'onde. Ainsi,

$$2v\Delta t=N_f\lambda$$

Avec $f_d=N_f/\Delta t$, on obtient

$$\boxed{v=\frac{\lambda f_d}{2}=2{,}00\times10^{-3}\ \mathrm{m\,s^{-1}}}$$

### Q10
#### Solution

Avec la bobine de Q5 et la vitesse de Q9,

$$\boxed{E=-BN\pi d\,v\simeq-0{,}98\ \mathrm V}$$

**I.B.3) Effet d'une dilatation**

### Q11
#### Solution

**Un échauffement de la spire**, notamment par effet Joule pendant la phase statique, provoque une dilatation thermique du fil et donc une augmentation du rayon. Une élévation de température ambiante aurait le même effet.

### Q12
#### Solution

Avec l'orientation de Q3, un élément de longueur $\mathrm dl$ subit la force $I(B_r\vec u_z-B_z\vec u_r)\,\mathrm dl$. Les composantes radiales se compensent par révolution ; la composante verticale vaut $F_z=2\pi I R B_r(R,z)$. À courant et cote fixés,

$$\boxed{\frac{\partial F_z}{\partial R}=2\pi I\,\frac{\partial(RB_r)}{\partial R}}$$

### Q13
#### Solution

Le flux magnétique à travers toute surface fermée est nul : $\operatorname{div}\vec B=0$. En symétrie de révolution,

$$\frac{1}{R}\frac{\partial(RB_r)}{\partial R}=-\frac{\partial B_z}{\partial z}$$

Il vient donc

$$\boxed{\frac{\partial F_z}{\partial R}=-2\pi I R\,\frac{\partial B_z}{\partial z}}$$

En divisant par $F_z=2\pi IRB_r$ lorsque cette force est non nulle,

$$\boxed{\frac{R}{F_z}\frac{\partial F_z}{\partial R}=-\frac{R}{B_r}\frac{\partial B_z}{\partial z}}$$

### Q14
#### Solution

On place deux spires circulaires coaxiales identiques en $z=-a$ et $z=+a$. Elles portent des courants **égaux en valeur absolue et de sens opposés**. On oriente leurs moments magnétiques vers le centre : $+\vec u_z$ pour la spire du haut, $-\vec u_z$ pour celle du bas. Le plan médian et les plans méridiens sont des plans d'antisymétrie des courants. Le champ magnétique est tangent à ces plans. Dans le plan médian, leurs champs axiaux s'annulent et leurs champs radiaux s'ajoutent vers l'extérieur.

Coupe dans le plan $(xOz)$, avec $z$ vers le bas ; ⊙ et ⊗ indiquent respectivement un courant sortant de la coupe et y entrant. Les flèches figurent des lignes de champ.

```text
              ↗──→──↘       │       ↙──←──↖
 z = −a       ↑  ⊗  ↓       ↓       ↓  ⊙  ↑
              ↖──←──↙       │       ↘──→──↗

 z =  0   ←──────────────── O ────────────────→ x

              ↙──←──↖       │       ↗──→──↘
 z = +a       ↓  ⊙  ↑       ↑       ↑  ⊗  ↓
              ↘──→──↗       │       ↖──←──↙
                            z ↓
```

Allure de deux lignes de retour à droite de l'axe. À gauche, la figure se déduit par symétrie.

```text
                       ←──────────────────╮
                                           ↑
 proche de l'axe   ↘───────→──────────────↗   loin de l'axe
 plan z = 0     O ───────────────────────────────→ x
                    ↗───────→──────────────↘
                                           ↓
                       ←──────────────────╯
```

### Q15
#### Solution

Dans le plan médian, $B_z=B_\theta=0$ et **$\vec B=B_r(r,0)\vec u_r$**, indépendant de $\theta$, sortant pour $r>0$, nul au centre et tendant vers zéro à grande distance.

Sur l'axe, en passant du haut vers le bas au voisinage de $O$, le champ de la spire du haut, dirigé vers $+z$, s'affaiblit ; celui de la spire du bas, dirigé vers $-z$, se renforce. Donc **$\partial_z B_z<0$ près de $r=0$**.

Loin de l'axe, les lignes de retour s'écartent du plan médian. Juste au-dessus, $B_z$ est orienté vers le haut, et juste au-dessous, vers le bas. L'inclinaison au premier ordre des lignes de part et d'autre du plan donne ainsi **$\partial_z B_z(r,0)>0$ à grande distance**.

### Q16
#### Solution

La norme est $F(R,0)=2\pi |I|R B_r(R,0)$. Près de l'axe, Q13 et le gradient axial négatif donnent une croissance initiale en $R^2$. Au loin, le gradient axial devient positif, donc la force décroît. Le flux d'un tube mince est proportionnel au produit de $R B_r$ par l'épaisseur du tube. En s'évasant, le tube conserve son flux, si bien que $R B_r$ s'affaiblit. On trace l'allure suivante.

```text
 F
 ↑             .──.
 │           .'    `─.
 │         .'         `──..
 │    _..─'                `────...
 └──────────────┬────────────────────→ R
               Ropt
```

Sur un intervalle allant d'un rayon dans la zone de croissance à un rayon dans la zone de décroissance, la force continue atteint un maximum à l'intérieur. Pour un tel rayon $R_{\mathrm{opt}}>0$,

$$\boxed{\partial_R F(R_{\mathrm{opt}},0)=0}$$

La force y est insensible **au premier ordre** à une variation de rayon.

### Q17
#### Solution

**On choisit le rayon nominal de la spire égal à $R_{\mathrm{opt}}$ et on la centre dans le plan médian.** La variation de force due à une petite dilatation est alors au plus d'ordre $(\mathrm dR)^2$. Cela revient à travailler là où $R B_r$ est stationnaire, ou encore, d'après Q13, là où $\partial_z B_z=0$.

### I.C – Mise en pratique de la nouvelle définition du kilogramme

### Q18
#### Solution

La tension dynamique à vide vérifie $|U|=Blv$ ; en phase statique, $|I|=|U'|/R'$. L'égalité des puissances en valeur absolue donne

$$mgv=\frac{|UU'|}{R'}$$

En remplaçant $R'$ par $h/(\zeta e^2)$,

$$\boxed{mh=\frac{\zeta e^2|UU'|}{gv}}$$

En pesée différentielle, $|U'|$ est remplacé par la valeur absolue de la différence des deux tensions résistives.

### Q19
#### Solution

Dans le nouveau SI, $h$ et $e$ sont exacts. Pour le montage initial, $U'$ est une lecture unique. Si les précisions indiquées sont des incertitudes-types relatives indépendantes, la loi de propagation pour le produit et le quotient de Q18 donne

$$\boxed{\frac{u(m)}{m}=\sqrt{3(10^{-9})^2+2(10^{-8})^2}\simeq1{,}4\times10^{-8}}$$

Les mesurages de $g$ et de $v$ dominent. Si les précisions désignent des bornes, leur addition au premier ordre donne une borne de $2{,}3\times10^{-8}$. **L'ordre de grandeur théorique est $10^{-8}$.** En pesée différentielle, l'incertitude de la différence des tensions se déduit de celle des deux lectures.

### Q20
#### Solution

L'unité de $h$ est $\mathrm{J\,s}$, soit $\mathrm{kg\,m^2\,s^{-1}}$. La seconde est définie par la transition du césium et le mètre à partir de la seconde et de $c$. **Fixer le nombre qui exprime $h$ en $\mathrm{kg\,m^2\,s^{-1}}$ fixe alors l'échelle de masse**, sans recourir à un prototype.

## Partie II — Redéfinition du kelvin

### II.A – Rapide historique

### Q21
#### Solution

Dans l'ancien SI, **le kelvin était la fraction $1/273{,}16$ de la température thermodynamique du point triple de l'eau** de composition isotopique de référence. Le degré Celsius a la même amplitude que le kelvin pour une différence de températures. La température Celsius $t$ est définie par

$$\frac{t}{^\circ\mathrm C}=\frac{T}{\mathrm K}-273{,}15$$

Ainsi **$0\,^\circ\mathrm C$ correspond à $273{,}15\ \mathrm K$**, et non à la température du point triple.

### Q22
#### Solution

**La réalisation du point triple**, et non son ancienne valeur assignée, est incertaine : impuretés ou composition isotopique de l'eau, gaz résiduels dans la cellule, différence de pression hydrostatique selon la profondeur, défaut d'équilibre entre les phases, gradients thermiques. S'y ajoutent les incertitudes de la sonde : immersion, échanges thermiques, autoéchauffement et lecture.

### II.B – Méthode de la thermométrie acoustique à gaz

### Q23
#### Solution

Le nombre de particules dans $n$ moles vaut $nN_A$. En identifiant les deux écritures de la loi des gaz parfaits,

$$\boxed{R=N_A k_B}$$

### Q24
#### Solution

L'approximation acoustique est celle des **petites perturbations d'un état de repos** : $|p_1|/p_0\ll1$, $|\mu_1|/\mu_0\ll1$ et $|v_1|/c_s\ll1$. On ne conserve dans les équations que les termes du premier ordre. Pour la fermeture thermodynamique, on traite les compressions et détentes rapides comme localement isentropiques.

### Q25
#### Solution

Sans viscosité ni force volumique, l'équation d'Euler en une dimension est

$$\mu\left(\partial_t v+v\,\partial_xv\right)=-\partial_xp$$

Le terme convectif est du second ordre, $p_0$ est uniforme et $\mu_1\partial_t v_1$ est négligeable au premier ordre. Ainsi,

$$\boxed{\mu_0\partial_t v_1=-\partial_xp_1}$$

### Q26
#### Solution

La conservation locale de la masse s'écrit $\partial_t\mu+\operatorname{div}(\mu\vec v)=0$. En une dimension, avec $\mu v=\mu_0v_1$ au premier ordre,

$$\boxed{\partial_t\mu_1+\mu_0\partial_xv_1=0}$$

### Q27
#### Solution

Pour une masse fixée, $\mu$ est inversement proportionnelle au volume. La compressibilité isentropique vaut donc

$$\chi_S=-\frac{1}{V}\left(\frac{\partial V}{\partial p}\right)_S=\frac{1}{\mu}\left(\frac{\partial\mu}{\partial p}\right)_S$$

En linéarisant la relation isentropique autour de l'état de repos,

$$\boxed{\mu_1=\mu_0\chi_S p_1}$$

### Q28
#### Solution

On dérive la continuité par rapport au temps et l'équation d'Euler par rapport à $x$. En éliminant $\partial_x\partial_t v_1$, on trouve $\partial_t^2\mu_1=\partial_x^2p_1$. Avec Q27,

$$\boxed{\partial_t^2p_1-c_s^2\partial_x^2p_1=0}$$

$$\boxed{c_s=\frac{1}{\sqrt{\mu_0\chi_S}}}$$

### Q29
#### Solution

La loi de Laplace pour un gaz parfait à $\gamma$ constant s'écrit $p\mu^{-\gamma}=\mathrm{cste}$ sur une isentrope. Sa différentiation donne $\chi_S=1/(\gamma p_0)$ à l'équilibre. Comme $p_0/\mu_0=RT/M$,

$$\boxed{c_s=\sqrt{\frac{\gamma RT}{M}}}$$

Pour l'air sec à $300\ \mathrm K$, on adopte le modèle usuel d'un mélange diatomique de masse molaire voisine de $29\times10^{-3}\ \mathrm{kg\,mol^{-1}}$. On prend $\gamma\simeq1{,}4$, valeur usuelle de l'air à cette température, que l'énoncé ne fournit pas. Avec $R\simeq8{,}31\ \mathrm{J\,mol^{-1}\,K^{-1}}$,

$$\boxed{c_s\simeq3{,}5\times10^2\ \mathrm{m\,s^{-1}}}$$

### Q30
#### Solution

L'hélium est monoatomique : $\gamma=5/3$. Avec $M_{\mathrm{He}}=4{,}0\times10^{-3}\ \mathrm{kg\,mol^{-1}}$ et $T=273{,}16\ \mathrm K$,

$$\boxed{c_s=\sqrt{\frac{5RT}{3M_{\mathrm{He}}}}\simeq9{,}7\times10^2\ \mathrm{m\,s^{-1}}}$$

### Q31
#### Solution

Pour un gaz de composition connue, la masse d'une particule est $m_{\mathrm{at}}=M/N_A$ dans le cas monoatomique. Avec Q23 et Q29,

$$\boxed{k_B=\frac{M c_s^2}{\gamma N_A T}=\frac{m_{\mathrm{at}}c_s^2}{\gamma T}}$$

Dans l'ancien SI, on réalisait une température connue, par exemple le point triple de l'eau, et on mesurait $c_s$. Pour un gaz réel, on cherche sa valeur extrapolée à pression nulle, limite du gaz parfait.

### Q32
#### Solution

Dans un milieu homogène à trois dimensions, la dérivée seconde spatiale est remplacée par le laplacien scalaire complet :

$$\boxed{\Delta p_1-\frac{1}{c_s^2}\partial_t^2p_1=0}$$

La forme sphérique de la cavité intervient dans les conditions aux limites.

### Q33
#### Solution

Sans dépendance angulaire, $\Delta p_1=r^{-1}\partial_r^2(rp_1)$. Pour $r>0$, $u=rp_1$ vérifie donc l'équation de d'Alembert à une dimension. Sa solution générale est

$$\boxed{rp_1(r,t)=F(t-r/c_s)+G(t+r/c_s)}$$

Le premier terme représente une **onde divergente**, vers les $r$ croissants ; le second, une **onde convergente**, vers le centre. C'est la pression de chacune qui porte un facteur géométrique $1/r$.

### Q34
#### Solution

L'équation est linéaire et indépendante du temps dans ses coefficients. On peut décomposer les fonctions de Q33 en composantes de Fourier et traiter séparément chaque pulsation. Pour $\omega>0$,

$$\boxed{\underline p_1=\frac{e^{i\omega t}}{r}\left(Ae^{-ikr}+Be^{ikr}\right)}$$

Les amplitudes $A$ et $B$ sont complexes et $k=\omega/c_s$. La pression physique est la partie réelle.

### Q35
#### Solution

L'équation d'Euler impose une vitesse radiale, de composante complexe $\underline v_r=-\partial_r\underline p_1/(i\omega\mu_0)$. En dérivant aussi le facteur $1/r$,

$$\boxed{\underline{\vec v}_1=\frac{e^{i\omega t}}{i\omega\mu_0 r^2}\left[A(1+ikr)e^{-ikr}+B(1-ikr)e^{ikr}\right]\vec u_r}$$

### Q36
#### Solution

Le débit sortant complexe est $\underline Q_v=4\pi r^2\underline v_r$. Son expression de Q35 a pour limite

$$\lim_{r\to0}\underline Q_v=\frac{4\pi e^{i\omega t}}{i\omega\mu_0}(A+B)$$

En l'absence de source ponctuelle, la conservation de la masse dans la boule de rayon $r$ donne

$$\mu_0\underline Q_v(r,t)=-\int_{|\vec x|<r}\partial_t\underline\mu_1(\vec x,t)\,\mathrm dV$$

D'après Q27 et Q34, $\partial_t\underline\mu_1(\vec x,t)$ est au plus d'ordre $1/|\vec x|$ près de l'origine. L'intégrale est donc d'ordre $r^2$ au plus, et le débit tend vers **zéro**. D'où

$$\boxed{B=-A}$$

La pression est alors proportionnelle à $e^{i\omega t}\sin(kr)/r$ et reste finie au centre.

### Q37
#### Solution

Sur la paroi rigide et immobile, $v_r(r_s,t)=0$, donc $\partial_r p_1(r_s,t)=0$. La dérivée du profil radial régulier s'annule si

$$kr_s\cos(kr_s)-\sin(kr_s)=0$$

On pose $x=kr_s$. Si $\cos x=0$, alors $\sin x=\pm 1$ et la condition de paroi est impossible. On peut donc diviser par $\cos x$. Les modes radiaux acoustiques correspondent aux racines **strictement positives** de

$$\boxed{\tan x=x}$$

Le paramètre $x$ vaut $2\pi f r_s/c_s$. La racine nulle ne correspond pas à une résonance oscillante.

### Q38
#### Solution

Sur $[n\pi,n\pi+\pi/2[$ avec $n\ge1$, la fonction $H(x)=\tan x-x$ part de $-n\pi$ et tend vers $+\infty$. Elle est strictement croissante à l'intérieur car $H'(x)=\tan^2 x>0$. Elle possède donc exactement un zéro, d'où

$$\boxed{\frac{2n c_s}{4r_s}<f_n<\frac{(2n+1)c_s}{4r_s}}$$

Sur les demi-branches suivantes la tangente est négative et ne peut égaler $x>0$. Sur $]0,\pi/2[$, $H$ croît à partir de $H(0)=0$, donc ne s'annule pas non plus.

Pour $n$ grand, si $x_n=(n+1/2)\pi-\varepsilon_n$, alors $\cot\varepsilon_n=x_n\to+\infty$ et donc $\varepsilon_n\to0$. On obtient

$$\boxed{f_n\simeq\frac{(2n+1)c_s}{4r_s}\quad(n\gg1)}$$

### Q39
#### Solution

Au volume $D$ de la cavité on associe le rayon $r_s=(3D/(4\pi))^{1/3}$, soit environ $0{,}0905\ \mathrm m$ pour $D\simeq3{,}1\ \mathrm L$. La première racine positive de Q37 est $x_1\simeq4{,}493$. Pour l'hélium au point triple de l'eau, comme en Q30, le **fondamental radial** vaut

$$\boxed{f_1=\frac{x_1c_s}{2\pi r_s}\simeq7{,}7\ \mathrm{kHz}}$$

Prendre la borne haute $3c_s/(4r_s)$ donnerait une estimation plus grossière, environ $8{,}1\ \mathrm{kHz}$.

### II.C – Mise en pratique de la nouvelle définition du kelvin

### Q40
#### Solution

Les incertitudes concernent notamment **le rayon effectif** (forme non parfaitement sphérique, dilatation, déformation sous pression), **les fréquences** (repérage des résonances, couplage aux transducteurs, effets thermiques et visqueux aux parois), **la température et son homogénéité**, **la masse molaire** (pureté, composition isotopique) et **l'extrapolation au gaz parfait** à partir de mesures à pression finie.

### Q41
#### Solution

Pour cinq contributions indépendantes d'incertitude-type relative commune $u$, le total est $\sqrt5\,u$. Supprimer entièrement l'une d'elles le ramènerait à $2u$, soit un rapport $\sqrt{4/5}\simeq0{,}89$. **Même une suppression parfaite ne ferait gagner qu'environ 11 % sur l'incertitude totale.** Une amélioration importante demande donc de réduire plusieurs contributions simultanément ; c'est une limite pratique, non une impossibilité de principe.

### Q42
#### Solution

L'unité de $k_B$ est $\mathrm{J\,K^{-1}}$. Le joule étant défini indépendamment du kelvin, **fixer la valeur numérique de $k_B$ fixe la différence de température correspondant à une énergie thermique $k_B\Delta T$ donnée**. Le point triple de l'eau n'est plus nécessaire à la définition.

### Q43
#### Solution

| Unité redéfinie | Constante désormais fixée | Grandeur auparavant exacte par convention et désormais à mesurer |
|---|---|---|
| Kilogramme | $h$ | Masse du prototype international du kilogramme, autrefois exactement $1\ \mathrm{kg}$. |
| Ampère | $e$ | Perméabilité magnétique du vide $\mu_0$, autrefois exactement $4\pi\times10^{-7}\ \mathrm{H\,m^{-1}}$ ; par suite, $\varepsilon_0=1/(\mu_0c^2)$ n'est plus exacte non plus. |
| Kelvin | $k_B$ | Température thermodynamique du point triple de l'eau de référence, autrefois exactement $273{,}16\ \mathrm K$. |
| Mole | $N_A$ | Masse molaire du carbone 12, autrefois exactement $12\ \mathrm{g\,mol^{-1}}$ ; de même pour la constante de masse molaire $M_u=M(^{12}\mathrm C)/12$. |

## Bilan

La balance élimine le facteur magnétique $Bl$ entre une mesure de force et une mesure de f.é.m. Le résonateur détermine la célérité par une longueur et une fréquence, puis relie cette célérité à l'énergie $k_BT$. La réforme fixe $h$ et $k_B$ : l'incertitude porte sur les masses et températures réalisées, non sur les valeurs SI des constantes de définition.
