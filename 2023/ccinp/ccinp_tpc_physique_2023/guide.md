# CCINP TPC — Physique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b3f581c2676cf937d96c0c8f0f1d491590f72313#diff-f6cb432d563e24ee3695d0b19f6c420d817fc3bd00c0d2466d58117abce36a31) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2023 (épreuve TPC2P, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants**, soit **54 questions** (Q1–Q54), sur les couleurs des oiseaux (optique, interférences, mécanique quantique élémentaire) et sur la suspension d'une voiture (oscillateur amorti, mécanique des fluides, électromagnétisme).

**Découpage et notions mobilisées** :

- **Problème 1 — Des oiseaux haut en couleur (Q1–Q32)**. Partie I « couleurs structurales » : I.1 le bleu de la perruche (Q1–Q12, microscope optique : conjugaison de Newton, grandissement, grossissement commercial, limite de résolution angulaire ; diffusion de Rayleigh P = αω⁴) ; I.2 le colvert (Q13–Q17, réseau plan par réflexion) ; I.3 le colibri (Q18–Q20, lame à faces parallèles, résolution de problème énergétique). Partie II « couleurs pigmentaires » (Q21–Q32, modèle quantique de l'électron π dans le β-carotène : puits infini, Heisenberg, niveaux E_n, spectre d'absorption).
- **Problème 2 — Suspension de voiture (Q33–Q54)**. Introduction (Q33–Q34 : référentiel galiléen, masse par amortisseur) ; Partie I suspension passive (Q35–Q44 : oscillateur harmonique, amortissement fluide, régimes, facteur de qualité, courbes de résonance) ; Partie II origine de la force d'amortissement (Q45–Q50 : force de pression, écoulement de Poiseuille, force de viscosité) ; Partie III suspension active (Q51–Q54 : Maxwell-flux, conservation du flux, amortisseur rhéomagnétique).

**Difficulté et gestion du temps** : 4 h pour 54 questions, soit ~4 minutes par question en moyenne. Les questions à ne pas manquer car elles rapportent vite : Q3–Q8 (optique de Gauss, formules directes), Q11–Q12 (Rayleigh), Q14–Q17 (réseau), Q21–Q22, Q27–Q32 (modèle quantique, calculs guidés), Q35–Q41 (oscillateur amorti), Q45–Q50 (Poiseuille, calcul guidé), Q51–Q53 (flux conservatif). Q2 (schéma de tracé) et Q20 (résolution de problème) demandent plus de soin. Les deux problèmes sont indépendants : en cas de blocage, changer de problème plutôt que s'acharner.

## Problème 1 — Partie I : Les couleurs structurales

**Rappel de cours — microscope optique.** En conditions de Gauss, la relation de conjugaison avec origine aux foyers s'écrit $\overline{F_1A}\cdot\overline{F_1'A_1} = -(f_1')^2$, et le grandissement transversal vaut $\gamma = -\overline{F'A'}/f'$. L'intervalle optique $\Delta$ sépare $F'_1$ de $F_2$. Le grossissement commercial est $G_C = \alpha'/\alpha$, avec α' diamètre angulaire de l'image finale et α diamètre angulaire de l'objet à l'œil nu à la distance d_m (punctum proximum, 25 cm pour un œil emmétrope dont le punctum remotum est à l'infini). Limite de résolution angulaire de l'œil : ε = 1' = π/10800 rad.

### Q1
> [!INDICATION]
> Pour observer sans fatigue, où l'œil emmétrope règle-t-il sa vision au repos ?

> [!INDICATION]
> Quel plan de l'oculaire donne un faisceau émergent parallèle pour chaque point objet ?

#### Solution
L'œil emmétrope observe sans fatigue un objet **à l'infini** : l'image finale A2B2 doit être rejetée **à l'infini** en sortie de L2. L'image intermédiaire A1B1 se trouve alors dans le **plan focal objet de l'oculaire**. Seul $A_1$ coïncide avec $F_2$, tandis que $B_1$ est hors de l'axe.

### Q2
> [!INDICATION]
> Depuis B, tracer le rayon parallèle à l'axe (où passe-t-il après L1 ?) et le rayon passant par O1 (dévié ?).

> [!INDICATION]
> Où se coupent ces deux rayons émergents ? Que deviennent les rayons issus de ce point après L2, et quel angle définissent-ils ?

#### Solution
Le rayon issu de B parallèle à l'axe passe par le foyer image F1' de L1 après réfraction ; le rayon passant par O1 n'est pas dévié. Ils se coupent en B1, image de B ; A1 est l'image de A. Comme A1B1 est dans le plan focal objet de L2, les rayons issus de B1 émergent de L2 **parallèles entre eux**, avec un angle α' par rapport à l'axe : c'est le **diamètre angulaire de l'image finale** vue par l'œil.

On prolonge les deux rayons jusqu'à $L_2$. Ils en ressortent parallèles à la droite $B_1O_2$ (en pointillés), car le rayon passant par $O_2$ ne serait pas dévié. Le schéma est hors échelle.

```text
           L1                            L2
            ↑ I                           ↑       ·
 B ●────→───●                             │     ·
   │  ↘     │ ╲                           │   ·
   │     ╲  │   ╲           A1=F2      O2 │ · α′     F2′
 A ┼──┼─────●─────╲───────────┼───────────●───────────┼────────→
     F1  O1 │  ╲    ╲ F1′     │         · │                   ↗    œil
            │     ╲   ╲       │       ·   │                 ╱   ↗
            │        ╲  ╲     │     ·     │               ╱   ╱
            │           ╲ ╲   │   ·       │             ╱   ╱
            │              ╲╲ │ ·         │           ╱   ╱
            │                 ●           │         ╱   ╱
            │             B1    ╲╲        │       ╱   ╱
            │                     ╲ ╲     │     ╱   ╱
            │                       ╲  ╲  │   ╱   ╱
            │                         ╲   ● ╱   ╱
            │                           ╲ │   ╱
            │                             ● ╱
            ↓                             ↓
```

### Q3
> [!INDICATION]
> Suivre le rayon issu de $B$ qui arrive parallèlement à l'axe sur l'objectif. Quels triangles ont le foyer image pour sommet commun ?

> [!INDICATION]
> Comparer les hauteurs de part et d'autre de $F'_1$ en tenant compte du sens de l'image. Utiliser la position de $A_1$ trouvée en Q1.

#### Solution
Soit $I$ le point où le rayon horizontal issu de $B$ atteint $L_1$.

Les triangles $F'_1O_1I$ et $F'_1A_1B_1$ sont semblables. On a $\overline{O_1I}=\overline{AB}$ et $B_1$ est sous l'axe, d'où

$$\gamma_1 = \frac{\overline{A_1B_1}}{\overline{AB}} = -\frac{\overline{F_1'A_1}}{f_1'}$$

D'après Q1, $A_1=F_2$, donc $\overline{F'_1A_1}=\Delta$. Ainsi

$$\boxed{\gamma_1=-\frac{\Delta}{f'_1}}$$

### Q4
> [!INDICATION]
> En petits angles, quel angle fait avec l'axe un faisceau de rayons parallèles issus d'un point du plan focal objet de L2, situé à la hauteur A1B1 de l'axe ?

#### Solution
Le rayon $B_1O_2$ n'est pas dévié. Comme $A_1=F_2$, le triangle $A_1B_1O_2$ donne $\tan\alpha'=A_1B_1/f'_2$. En petits angles, $\alpha'\simeq\tan\alpha'$. On utilise alors $A_1B_1=|\gamma_1|h$.

$$\boxed{\alpha' = \frac{\Delta\, h}{f_1'\, f_2'}}$$

### Q5
> [!INDICATION]
> Quels noms portent, en optique physiologique, les points limites de la vision nette d'un œil ?

> [!INDICATION]
> Pour un œil emmétrope (vision normale), quelles sont les valeurs usuelles de d_m et d_M ?

#### Solution
d_m correspond au **punctum proximum (PP)** et d_M au **punctum remotum (PR)**. Œil emmétrope :

$$\boxed{d_m \approx 25\ \text{cm}}$$

$$\boxed{d_M = +\infty}$$

### Q6
> [!INDICATION]
> En petits angles, que vaut tan α ? Exprimer le diamètre angulaire de l'objet AB vu depuis la distance d_m.

#### Solution
$$\boxed{\alpha \simeq \frac{h}{d_m}}$$

### Q7
> [!INDICATION]
> Dans le rapport $G_C=\alpha'/\alpha$, substituer les expressions de Q4 et Q6.

> [!PIEGE]
> Employer la même unité pour les quatre longueurs. Elles peuvent toutes rester en centimètres puisque le rapport est sans dimension.

#### Solution
$$G_C = \frac{\alpha'}{\alpha} = \frac{\Delta h/(f_1'f_2')}{h/d_m}$$

$$\boxed{G_C = \frac{d_m\,\Delta}{f_1'\, f_2'} = \frac{0{,}25 \times 0{,}16}{1{,}2\times10^{-2} \times 2{,}0\times10^{-2}} \approx 1{,}7\times10^{2}}$$

(≈ 167, sans unité).

### Q8
> [!INDICATION]
> La limite de résolution ε s'applique à l'image finale vue par l'œil ; quel angle objet α_m lui correspond, sachant que α' = G_C α ?

#### Solution
À la limite, l'angle apparent à la sortie du microscope vaut $\varepsilon=1'\simeq 2{,}91\times10^{-4}\ \mathrm{rad}$. L'angle objet équivalent à la distance $d_m$ vérifie $G_C\alpha_m=\varepsilon$.

$$\boxed{\alpha_m = \frac{\varepsilon}{G_C} = \frac{2{,}91\times10^{-4}}{167} \approx 1{,}7\times10^{-6}\ \text{rad} \approx 0{,}36''}$$

### Q9
> [!INDICATION]
> Repérer plusieurs crochets sur une même barbule et comparer l'espacement de leurs pieds à la flèche graduée de la photo 3.

#### Solution
Au centre gauche de la photo 3, on repère trois crochets successifs sur une même barbule. Du pied du premier au pied du troisième, on mesure environ $0{,}4$ fois la flèche de $100\ \mu\mathrm{m}$. Pour un seul intervalle, on obtient donc

$$\boxed{d_c \simeq \frac{0{,}4\times100\ \mu\mathrm{m}}{2} \simeq 20\ \mu\mathrm{m}}$$

### Q10
> [!INDICATION]
> À la distance $d_m$, quelle séparation correspond à la limite angulaire de l'œil ? Refaire le calcul avec l'angle objet de Q8.

#### Solution
À l'œil nu, le seuil est $\varepsilon d_m\simeq 73\ \mu\mathrm{m}$. Avec le microscope, il est ramené à $\varepsilon d_m/G_C\simeq 0{,}44\ \mu\mathrm{m}$.

La distance mesurée en Q9 est comprise entre ces deux seuils ($0{,}44 < 20 < 73$ en micromètres). Les crochets sont donc **indiscernables à l'œil nu et distincts au microscope** dans le modèle géométrique du sujet.

### Q11
> [!INDICATION]
> P = αω⁴ : quelles radiations sont le plus diffusées quand ω est grand ?

> [!INDICATION]
> Que deviennent les radiations non diffusées (regarder la figure 4 : que contient le fond de la barbe) ?

#### Solution
La puissance diffusée croît en ω⁴ : le **bleu/violet est beaucoup plus diffusé** que le rouge, d'où le plumage bleu en lumière diffusée. Les radiations non diffusées sont **transmises** puis **absorbées par la mélanine noire** au fond de la barbe (figure 4), ce qui préserve le contraste du bleu.

### Q12
> [!INDICATION]
> En transmission, quelles fréquences optiques restent dans le faisceau transmis ?

> [!INDICATION]
> Par analogie avec un domaine où un « filtre passe-bas » laisse passer les basses fréquences et coupe les hautes (électronique, acoustique).

#### Solution
Le faisceau transmis est appauvri en hautes fréquences (bleu diffusé latéralement) et garde les basses (rouge) : la première épaisseur de la barbe se comporte comme un **filtre passe-bas en transmission** (analogie : filtre RC électronique, ou mur pour les basses fréquences sonores).

### Q13
> [!INDICATION]
> Les microlamelles réfléchissent la lumière et la mélanine entre les lamelles absorbe : la figure 6a ou la figure 6b décrit la structure ?

#### Solution
Un **réseau plan par réflexion** (figure 6b) : la mélanine absorbe la lumière transmise, seules les réflexions sur les lamelles interfèrent.

### Q14
> [!INDICATION]
> En passant de $O_n$ à $O_{n+1}$ sur la figure 6a, quel trajet s'allonge et lequel raccourcit ? Projeter le déplacement sur les directions des rayons.

#### Solution
Sur la figure 6a, $O_{n+1}$ est au-dessus de $O_n$. La source et le point d'observation étant à l'infini, on projette $\overrightarrow{O_nO_{n+1}}$ sur les directions de propagation. Le déplacement du point d'arrivée allonge le trajet incident, tandis que celui du point de départ raccourcit le trajet émergent pour les angles dessinés.

$$\begin{aligned}
(SO_{n+1})-(SO_n)&=a\sin\theta_0,\\
(O_{n+1}M)-(O_nM)&=-a\sin\theta.
\end{aligned}$$

Dans l'ordre de soustraction imposé par l'énoncé,

$$\boxed{\delta(M)=a(\sin\theta_0-\sin\theta)}$$

### Q15
> [!INDICATION]
> Quelle doit être la différence de phase entre les deux ondes pour que leurs amplitudes s'ajoutent au maximum ?

#### Solution
Le déphasage $2\pi\delta(M)/\lambda_0$ doit être un multiple entier de $2\pi$. Ainsi

$$\boxed{\delta(M) = k\,\lambda_0}$$

avec $k \in \mathbb{Z}$.

### Q16
> [!INDICATION]
> Comparer les figures 6a et 6b. Dans quel sens pointe la normale de référence du rayon émergent sur chacune des figures ?

#### Solution
Sur la figure 6b, la normale servant à mesurer $\theta$ pointe vers la gauche. Avec le sens positif indiqué, la composante verticale du vecteur unitaire du rayon réfléchi vaut $-\sin\theta$. La contribution du trajet émergent devient donc $+a\sin\theta$, celle du trajet incident reste $a\sin\theta_0$. D'après Q15, un maximum vérifie $a(\sin\theta_0+\sin\theta_k)=k\lambda_0$, soit

$$\boxed{\sin\theta_k + \sin\theta_0 = k\,\frac{\lambda_0}{a}}$$

avec $k \in \mathbb{Z}$.

### Q17
> [!INDICATION]
> En incidence normale, où va l'ordre zéro ? Quelle borne sur la longueur d'onde impose $|\sin\theta|\leq 1$ pour les ordres supérieurs ?

> [!INDICATION]
> Repérer la direction du Soleil sur la figure 7 et mesurer depuis celle-ci les deux angles d'observation. Utiliser le tableau de couleurs du sujet.

#### Solution
En incidence normale, la relation de Q16 devient $\sin\theta_k=k\lambda_0/a$.

L'ordre zéro renvoie toutes les couleurs vers le Soleil. Ni A ni B ne se trouvent dans cette direction. Pour $|k|\geq 2$, on aurait $\lambda_0\leq a/2=280\ \mathrm{nm}$, hors du visible. Il reste donc **les ordres $k=\pm1$**, avec $\lambda_0=a|\sin\theta|$.

Les angles se mesurent depuis la direction du Soleil sur la figure 7. La direction de A lui est perpendiculaire et celle de B est la bissectrice.

$$\begin{aligned}
\lambda_A &= 560\ \mathrm{nm}\times\sin 90^\circ = 560\ \mathrm{nm},\\
\lambda_B &= 560\ \mathrm{nm}\times\sin 45^\circ \simeq 396\ \mathrm{nm}.
\end{aligned}$$

D'après le tableau du sujet, **A voit du vert et B du violet**. Cette variation de teinte avec la direction d'observation explique l'iridescence visible sur la photo 4.

> [!METHODE]
> En incidence normale, un ordre non nul impose $\lambda_0\leq a/|k|$. Comparer cette borne au seuil du visible et vérifier séparément si l'observateur se trouve dans la direction spéculaire.

### Q18
> [!INDICATION]
> Appeler $A$ le point d'entrée, $B$ le point de réflexion sur la face inférieure et $C$ le point de sortie. Où projeter $C$ sur le rayon réfléchi en $A$ pour comparer les chemins jusqu'à l'infini ?

> [!INDICATION]
> En appelant $D$ ce projeté, exprimer $AB+BC-AD$ en fonction de $i$ et de $e$.

#### Solution
Sur la figure 8, on note $A$ le point d'incidence sur la face supérieure, $B$ le point de réflexion sur la face inférieure et $C$ le point de sortie sur la face supérieure.

Soit $D$ le projeté orthogonal de $C$ sur le rayon réfléchi en $A$. Les chemins de $C$ et $D$ vers $M$ à l'infini sont égaux, car ces points sont dans un même plan perpendiculaire aux rayons émergents.

Dans le modèle de lame d'air du sujet, l'angle intérieur est $i$. On a $AB+BC=2e/\cos i$ et $AC=2e\tan i$. Il faut retrancher au trajet dans la lame la longueur $AD=AC\sin i$.

$$\delta(M) = \frac{2e}{\cos i} - 2e\tan i\,\sin i = \frac{2e(1-\sin^2 i)}{\cos i}$$

$$\boxed{\delta(M) = 2e\cos i}$$

### Q19
> [!INDICATION]
> Mesurer l'épaisseur d'une lamelle sur la photo 7 et diviser par le grandissement ×6000 (moyenne sur plusieurs lamelles).

#### Solution
Sur la photo 7 à la taille du sujet A4, les microlamelles fléchées mesurent environ $4$ à $5\ \mathrm{mm}$ d'épaisseur, perpendiculairement à leur grand axe, bords sombres compris. En retenant $4{,}5\ \mathrm{mm}$ et le grandissement indiqué, on obtient

$$\boxed{e \simeq \frac{4{,}5\ \mathrm{mm}}{6000} \simeq 0{,}75\ \mu\mathrm{m}}$$

Pour effectuer la mesure sur un écran, on peut prendre comme référence les $210\ \mathrm{mm}$ de largeur de la page entière. L'épaisseur lue représente environ $2\,\%$ de cette largeur.

### Q20
> [!INDICATION]
> Convertir les kilocalories en joules. Comparer l'énergie indiquée pour la rotation au travail du couple sur un angle de l'ordre du radian.

> [!INDICATION]
> À l'ordre $p=1$, utiliser Q18 et Q19 pour relier deux longueurs d'onde représentatives du rouge et du bleu aux angles d'incidence correspondants.

> [!INDICATION]
> Pour estimer la vitesse angulaire à partir du couple, quelle puissance mécanique faut-il supposer ? Expliciter le choix de la durée sur laquelle on répartit l'énergie.

#### Solution
**Énergie.** Les $10\ \mathrm{kcal}$ apportées quotidiennement correspondent à $10^4\times4{,}18\ \mathrm{J}$. La part affectée à la rotation vaut donc $E=10^{-5}E_j\simeq0{,}42\ \mathrm{J}$.

**Angle de rotation.** À l'ordre $p=1$, Q18 donne $\lambda=2e\cos i$. On suppose que la variation de l'incidence correspond à la rotation de la tête dans le plan de la figure. Avec $e\simeq 750\ \mathrm{nm}$ (Q19), on choisit deux longueurs d'onde représentatives.

$$\begin{aligned}
i_R &= \arccos\!\left(\frac{700}{2\times750}\right) \simeq 1{,}09\ \mathrm{rad},\\
i_B &= \arccos\!\left(\frac{475}{2\times750}\right) \simeq 1{,}25\ \mathrm{rad},\\
\Delta i &= i_B-i_R \simeq 0{,}16\ \mathrm{rad}.
\end{aligned}$$

**Durée.** Pour un couple moteur constant $\Gamma=10^{-5}\ \mathrm{N\,m}$, le travail pendant ce balayage vaut $\Gamma\Delta i\simeq1{,}6\times10^{-6}\ \mathrm{J}$. Attribuer les $0{,}42\ \mathrm{J}$ à ce seul geste imposerait un angle $E/\Gamma\simeq4{,}2\times10^4\ \mathrm{rad}$, incompatible avec ce balayage.

On interprète donc le cent millième comme la part de l'énergie quotidienne consacrée à l'ensemble des rotations. On estime la puissance mécanique pendant le geste par sa moyenne sur une journée et on applique $P=\Gamma\Omega$ pour un couple parallèle à l'axe de rotation.

$$\begin{aligned}
P &\simeq \frac{0{,}418\ \mathrm{J}}{86\,400\ \mathrm{s}} \simeq 4{,}8\times10^{-6}\ \mathrm{W},\\
\Omega &\simeq \frac{P}{\Gamma} \simeq 0{,}48\ \mathrm{rad\,s^{-1}}.
\end{aligned}$$

$$\boxed{\Delta t\simeq\frac{\Delta i}{\Omega}\simeq 0{,}34\ \mathrm{s}}$$

On trouve **quelques dixièmes de seconde**, en accord avec la description du sujet. Cette estimation dépend de l'hypothèse sur la puissance. Les seules données d'énergie et de couple ne fixent pas la vitesse de rotation.

> [!PIEGE]
> Le produit $\Gamma\Omega$ est une puissance. En le multipliant par la durée du mouvement à vitesse constante, on obtient le travail $\Gamma\Delta i$. La durée s'élimine, d'où la nécessité d'une hypothèse supplémentaire.

#### Compléments de cours — Problème 1, Partie I (optique instrumentale, diffusion, interférences)

**Microscope optique (Q1–Q8).** L'objectif L1 (focale f1') forme de l'objet AB, placé au voisinage de son foyer objet F1, une image intermédiaire réelle A1B1 agrandie, située dans le plan focal objet de l'oculaire L2 (focale f2') lorsque l'image finale est à l'infini — condition de vision sans fatigue pour un œil emmétrope. Les triangles semblables construits autour du foyer image donnent $\gamma = -\overline{F'A'}/f'$, d'où $\gamma_1 = -\Delta/f_1'$ avec $\Delta = \overline{F_1'F_2}$.

Les rayons issus d'un point du plan focal objet d'une lentille émergent parallèles : le diamètre angulaire de l'image finale vaut $\alpha' \simeq A_1B_1/f_2'$. Le grossissement commercial $G_C = \alpha'/\alpha$ se rapporte à l'objet vu à l'œil nu au punctum proximum d_m (25 cm) : $G_C = d_m\Delta/(f_1'f_2')$.

La limite de résolution angulaire de l'œil, ε = 1' ≈ 2,91×10⁻⁴ rad, se traduit sur l'objet par $\alpha_m = \varepsilon/G_C$ (Q8), et sur une distance vue à d_m par $d_{min} = \varepsilon d_m$ (œil nu) ou $\varepsilon d_m/G_C$ (microscope, Q10).

**Diffusion de Rayleigh (Q11–Q12).** Une petite particule diffusante (microgranule de taille ≪ λ) rayonne une puissance moyenne P = αω⁴ : la diffusion croît très vite avec la fréquence. En lumière blanche, le bleu/violet est donc beaucoup plus diffusé que le rouge ; le milieu apparaît coloré en lumière diffusée (bleu) et se comporte, en transmission, comme un filtre passe-bas (les hautes fréquences optiques sont « filtrées » hors du faisceau transmis). Une couche absorbante (mélanine noire) placée sous la couche diffusante évite que la lumière transmise ne masque la couleur structurale.

**Réseaux plans (Q13–Q17).** Un réseau de pas a, éclairé par une onde plane incidente selon θ0 et observé selon θ, donne des maxima dans les directions telles que la différence de marche entre traits voisins soit un multiple entier de λ0. Avec les angles orientés de la figure 6, la différence de marche vaut $\delta=a(\sin\theta_0-\sin\theta)$ en transmission et $\delta=a(\sin\theta_0+\sin\theta)$ en réflexion, d'où sinθ_k + sinθ0 = kλ0/a (Q16). En incidence normale (θ0 = 0), sinθ_k = kλ0/a : l'ordre 0 est la direction spéculaire (vers la source) et les ordres |k| ≥ 2 donnent λ0 ≤ a/2 ; avec a = 0,56 μm, a/2 = 280 nm tombe dans l'UV — seuls les ordres ±1 contribuent dans les deux directions étudiées, et la longueur d'onde sélectionnée varie avec l'angle d'observation (iridescence, Q17).

**Lame à faces parallèles (Q18).** Deux rayons réfléchis par les deux faces d'une lame d'épaisseur e et d'indice n, éclairée sous l'incidence i, ont une différence de marche δ = 2ne cos r (r angle réfracté, loi de Snell sin i = n sin r). Pour la lame d'air modélisée (n = 1, r = i) : δ = 2e cos i.

## Problème 1 — Partie II : Les couleurs pigmentaires

**Rappel de cours — particule dans un puits infini.** La relation de Louis de Broglie $\lambda=h/p$ permet de relier les ondes stationnaires aux niveaux d'énergie. L'inégalité de Heisenberg fournit un ordre de grandeur de l'énergie minimale de confinement. Le calcul des modes propres en Q27–Q28 en donne la valeur exacte.

### Q21
> [!INDICATION]
> Compter les doubles liaisons C=C du β-carotène (figure 10) ; chaque double liaison apporte 2 électrons π.

#### Solution
La figure 10 montre neuf doubles liaisons C=C sur la chaîne et une dans chacun des deux cycles. Chacune apporte deux électrons $\pi$.

$$\boxed{N = 2 \times 11 = 22\ \text{électrons } \pi}$$

### Q22
> [!INDICATION]
> Suivre l'alternance des liaisons doubles et simples sur la figure 10. Les deux cycles sont-ils dessinés de façon symétrique ? Combien d'intervalles séparent 22 carbones successifs ?

#### Solution
Sur la figure 10, deux liaisons simples successives séparent la double liaison du cycle droit de la dernière double liaison de la chaîne. Pour modéliser les 22 électrons dans un seul puits comme le demande la suite, on rétablit l'alternance du β-carotène en décalant cette double liaison d'un cran vers la chaîne, comme dans le cycle gauche.

21 intervalles entre 22 carbones conjugués :

$$\boxed{L = 21 \times 0{,}14\ \text{nm} \approx 2{,}94\ \text{nm}}$$

### Q23
> [!INDICATION]
> Au fond du puits infini, l'énergie potentielle est nulle : seule reste l'énergie cinétique.

#### Solution
$$\boxed{E = \frac{p_x^2}{2m_e}}$$

### Q24
> [!INDICATION]
> Exprimer $\langle p_x^2\rangle$ à l'aide de la variance de $p_x$ et de sa moyenne. Quel terme peut s'annuler ?

#### Solution
D'après Q23 et la définition de la variance donnée dans l'énoncé,

$$\begin{aligned}
\langle E\rangle &= \frac{\langle p_x^2\rangle}{2m_e}\\
&=\frac{(\Delta p_x)^2+\langle p_x\rangle^2}{2m_e}.
\end{aligned}$$

À dispersion fixée, le minimum est atteint pour $\langle p_x\rangle=0$. Ainsi

$$\boxed{\langle E\rangle\geq\frac{(\Delta p_x)^2}{2m_e}}$$

### Q25
> [!INDICATION]
> Quelle borne sur la dispersion de la quantité de mouvement découle de l'inégalité de Heisenberg ? La reporter dans Q24.

#### Solution
L'inégalité de Heisenberg sous la forme donnée dans le sujet impose $\Delta p_x\gtrsim\hbar/\Delta x$. En élevant au carré et en appliquant Q24, on obtient

$$\boxed{\langle E\rangle \gtrsim \frac{\hbar^2}{2m_e\,(\Delta x)^2}}$$

> [!METHODE]
> L'inégalité de Heisenberg porte sur la dispersion $\Delta p_x$. La quantité de mouvement moyenne peut être nulle, comme en Q24, alors que l'énergie cinétique moyenne reste positive.

### Q26
> [!INDICATION]
> Classiquement, que fait une particule au repos au fond du puits ?

#### Solution
Classiquement, une particule au repos au fond du puits a une énergie nulle. En mécanique quantique, le confinement impose $\Delta x\leq L$, donc une dispersion $\Delta p_x$ non nulle et une **énergie moyenne strictement positive** d'après Q25.

### Q27
> [!INDICATION]
> Quelles sont les conditions aux limites d'une corde fixée à ses deux extrémités ? En déduire la relation entre λ et L.

#### Solution
Les extrémités fixes de la corde sont des nœuds de l'onde stationnaire. Deux nœuds consécutifs étant séparés de $\lambda/2$, la corde contient un nombre entier de demi-longueurs d'onde. La fonction d'onde de l'électron s'annule elle aussi aux deux parois du puits infini. Dans les deux cas,

$$L=n\,\frac{\lambda}{2}$$

$$\boxed{\lambda=\frac{2L}{n}}$$

avec $n \in \mathbb{N}^*$.

La longueur d'onde de l'électron π est **quantifiée**.

### Q28
> [!INDICATION]
> Quelle quantité de mouvement associer à la longueur d'onde trouvée en Q27 ? Utiliser ensuite Q23.

#### Solution
La relation de Louis de Broglie donne $p=h/\lambda=nh/(2L)$. Avec $h=2\pi\hbar$, on obtient

$$E_n=\frac{p^2}{2m_e}=\frac{n^2 h^2}{8m_e L^2}$$

$$\boxed{E_n = \frac{n^2\pi^2\hbar^2}{2m_e L^2}}$$

avec $n \in \mathbb{N}^*$.

### Q29
> [!INDICATION]
> 22 électrons, 2 par niveau (spin) : combien de niveaux sont occupés dans l'état fondamental ? Dessiner le diagramme E_n ∝ n².

> [!INDICATION]
> Parmi les niveaux dont l'occupation est permise après l'absorption, lequel demande le plus petit apport d'énergie ?

#### Solution
On remplit les niveaux par énergie croissante, avec deux électrons de spins opposés par niveau. Voici le diagramme de l'état fondamental, énergie croissante vers le haut et espacements hors échelle.

$$\begin{array}{rc}
E_{12} & \underline{\phantom{\uparrow\;\downarrow}}\ \text{vide}\\
E_{11} & \underline{\uparrow\;\downarrow}\\
E_{10} & \underline{\uparrow\;\downarrow}\\
E_{9} & \underline{\uparrow\;\downarrow}\\
E_{8} & \underline{\uparrow\;\downarrow}\\
E_{7} & \underline{\uparrow\;\downarrow}\\
E_{6} & \underline{\uparrow\;\downarrow}\\
E_{5} & \underline{\uparrow\;\downarrow}\\
E_{4} & \underline{\uparrow\;\downarrow}\\
E_{3} & \underline{\uparrow\;\downarrow}\\
E_{2} & \underline{\uparrow\;\downarrow}\\
E_{1} & \underline{\uparrow\;\downarrow}
\end{array}$$

Les 22 électrons occupent les 11 premiers niveaux. L'excitation la moins coûteuse fait passer un électron du dernier niveau occupé au premier niveau vide, soit **$n=11\longrightarrow n=12$**.

$$\begin{aligned}
\Delta E &= E_{12}-E_{11}\\
&= \frac{(12^2-11^2)\pi^2\hbar^2}{2m_e L^2}\\
&= \frac{23\,\pi^2\hbar^2}{2m_e L^2}.
\end{aligned}$$

### Q30
> [!INDICATION]
> Photon absorbé : hc/λ = ΔE. Exprimer λ avec h (et non ℏ) en simplifiant.

#### Solution
$$\boxed{\lambda = \frac{hc}{\Delta E} = \frac{8\,m_e c\, L^2}{23\,h}}$$

### Q31
> [!INDICATION]
> Application numérique avec L = 2,94 nm, h = 6,6×10⁻³⁴ J·s, m_e = 9,1×10⁻³¹ kg, c = 3,0×10⁸ m/s. Quel domaine du spectre ? Comparer aux bandes 400–500 nm de la figure 9.

#### Solution

$$\lambda = \frac{8 \times 9{,}1\times10^{-31} \times 3{,}0\times10^{8} \times (2{,}94\times10^{-9})^2}{23 \times 6{,}6\times10^{-34}} \approx 1{,}2\times10^{-6}\ \text{m}$$

$$\boxed{\lambda \approx 1{,}2\ \mu\text{m} :\ \text{infrarouge, NON cohérent avec la figure 9 (400–500 nm)}}$$

Le modèle du puits de largeur L = 2,94 nm est trop grossier — d'où la correction de Q32.

### Q32
> [!INDICATION]
> Refaire le calcul avec L_cor = 1,8 nm (λ ∝ L²). Quelle couleur est absorbée ? Quelle couleur perçue (complémentaire) ?

#### Solution

$$\lambda_{cor} = \frac{8 \times 9{,}1\times10^{-31} \times 3{,}0\times10^{8} \times (1{,}8\times10^{-9})^2}{23 \times 6{,}6\times10^{-34}} \approx 4{,}7\times10^{-7}\ \text{m}$$

$$\boxed{\lambda_{cor} \approx 470\ \text{nm} :\ \text{bleu, cohérent avec la figure 9}}$$

Le caroténoïde absorbe surtout dans le bleu et le violet. La lumière diffusée par les plumes est donc enrichie en teintes chaudes. La part de lumière blanche également diffusée éclaircit la teinte rougeâtre, ce qui peut donner le **rose** observé.

> [!PIEGE]
> La longueur d'onde calculée est celle du photon absorbé. La nuance exacte du plumage dépend de l'ensemble du spectre diffusé.

#### Compléments de cours — Problème 1, Partie II (modèle quantique de l'électron π)

**Confinement et inégalité de Heisenberg (Q23–Q26).** Une particule confinée dans une région de taille Δx a une impulsion indéterminée au moins de l'ordre de ℏ/Δx (Δx·Δp_x ≳ ℏ), donc une énergie cinétique minimale E ≳ ℏ²/(2m_e(Δx)²) > 0 : contrairement au cas classique (E_min = 0 au repos), le confinement quantique a un coût énergétique (Q26).

**Puits infini et quantification (Q27–Q29).** L'analogie avec la corde vibrante fixée à ses extrémités (L = nλ/2, λ = 2L/n) quantifie la longueur d'onde de De Broglie de l'électron : p = h/λ = nh/(2L), d'où E_n = p²/(2m_e) = n²π²ℏ²/(2m_eL²) (Q28). Avec deux électrons par niveau (spin), les N = 22 électrons π du β-carotène occupent les 11 premiers niveaux ; la transition de plus basse énergie est HOMO (n = 11) → LUMO (n = 12), d'énergie ΔE = (12²−11²)π²ℏ²/(2m_eL²) = 23π²ℏ²/(2m_eL²) (Q29).

**Longueur d'onde d'absorption et couleur (Q30–Q32).** Le photon absorbé vérifie hc/λ = ΔE, soit λ = 8m_ecL²/(23h). Le modèle brut (L = 21×0,14 nm ≈ 2,94 nm) donne λ ≈ 1,2 μm (infrarouge) : il ne rend pas compte des bandes d'absorption observées à 400–500 nm. La longueur effective L_cor = 1,8 nm (correction due aux groupes méthyle et aux interactions électrons/noyaux et électrons/électrons) donne λ_cor ≈ 470 nm, dans le bleu : cohérent avec la figure 9. L'absorption du bleu-violet favorise les teintes chaudes, que la diffusion de lumière blanche peut éclaircir jusqu'au rose.

## Problème 2 — Suspension de voiture

**Rappel de cours — oscillateur harmonique amorti.** Équation z̈ + (ω0/Q)ż + ω0²z = 0, avec ω0 = √(k/m) et Q = √(km)/h pour un amortissement −hż. Régimes : Q > 1/2 pseudopériodique, Q = 1/2 critique (retour le plus rapide sans oscillation), Q < 1/2 apériodique. Sous une force sinusoïdale, l'acuité de la résonance en déplacement, lorsqu'elle existe, augmente avec le facteur de qualité.

### Q33
> [!INDICATION]
> Donner un référentiel usuel où les lois de Newton s'appliquent ; quel lien entre deux référentiels galiléens ?

#### Solution
Le **référentiel terrestre** (du laboratoire) peut être considéré comme galiléen pendant la durée de l'expérience (rotation de la Terre négligeable). Deux référentiels galiléens sont en **translation rectiligne uniforme** l'un par rapport à l'autre (vitesse relative constante) : les lois de la mécanique y ont la même forme.

### Q34
> [!INDICATION]
> Quatre amortisseurs identiques, masse totale M.

#### Solution
$$\boxed{m = \frac{M}{4}}$$

## Problème 2 — Partie I : Suspension passive

### Q35
> [!INDICATION]
> Sur la figure 13, la masse est-elle posée sur le ressort ou suspendue à celui-ci ? En déduire le sens de la force de rappel à l'équilibre.

#### Solution
La masse repose sur le ressort (figure 13), qui est donc **comprimé**. En projection vers le haut, l'équilibre s'écrit

$$k\,(\ell_0-\ell_{\text{éq}})-mg=0$$

$$\boxed{\ell_{\text{éq}}=\ell_0-\frac{mg}{k}}$$

### Q36
> [!INDICATION]
> Écrire le PFD pour un déplacement $z$ depuis l'équilibre. Identifier l'équation d'un oscillateur harmonique et vérifier la dimension de la pulsation obtenue.

#### Solution
m z̈ = −kz, donc :

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

[k/m] = (kg·s⁻²)/kg = s⁻², donc [ω0] = rad/s, conforme à une pulsation.

### Q37
> [!INDICATION]
> En parallèle, les deux ressorts ont le même allongement ; leurs forces s'ajoutent.

#### Solution
Pour un même allongement $x>0$, les deux forces de rappel ont le même sens et leurs intensités s'ajoutent. L'intensité résultante est $F=k_1x+k_2x=(k_1+k_2)x$, d'où

$$\boxed{k_p = k_1 + k_2}$$

### Q38
> [!INDICATION]
> Les quatre ressorts du véhicule sont en parallèle (chacun supporte M/4).

#### Solution
$$\boxed{k_v = 4k}$$

### Q39
> [!INDICATION]
> Ω0 = √(k_v/M) ; comparer à ω0 = √(k/m) en utilisant m = M/4.

#### Solution
$$\Omega_0 = \sqrt{\frac{4k}{M}} = \sqrt{\frac{k}{M/4}}$$

$$\boxed{\Omega_0 = \omega_0}$$

### Q40
> [!INDICATION]
> Projeter le PFD sur l'axe ascendant et remplacer la longueur du ressort par son expression en fonction de $z$. Identifier ω0 et Q dans z̈ + (ω0/Q)ż + ω0²z = 0.

#### Solution
Sur l'axe vertical ascendant, le poids a pour composante $-mg$. Avec $z=\ell-\ell_{\text{éq}}=\ell-\ell_0+mg/k$ d'après Q35, la deuxième loi de Newton donne

$$\begin{aligned}
m\ddot z &=-mg-k(\ell-\ell_0)-h\dot z\\
&=-kz-h\dot z.
\end{aligned}$$

En divisant par la masse et en identifiant les coefficients, on obtient

$$\boxed{\ddot{z} + \frac{\omega_0}{Q}\,\dot{z} + \omega_0^2\, z = 0}$$

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

$$\boxed{Q = \frac{\sqrt{km}}{h}}$$

> [!METHODE]
> Repérer la position depuis l'équilibre fait disparaître le poids (et g) de l'équation : ne jamais traîner mg dans l'équation du mouvement.

### Q41
> [!INDICATION]
> Régime critique = discriminant nul, soit Q = 1/2. Exprimer k_c en fonction de h et m.

#### Solution
L'équation caractéristique $ms^2+hs+k=0$ admet une racine double lorsque son discriminant $h^2-4mk$ s'annule. On en déduit

$$\boxed{k_c = \frac{h^2}{4m}}$$

### Q42
> [!INDICATION]
> Si l'on charge le véhicule, que devient m ? Q = √(km)/h varie dans quel sens ? Seuil Q = 1/2.

#### Solution
m augmente, donc Q augmente ; le régime devient pseudopériodique dès que Q > 1/2, soit :

$$\boxed{m > \frac{h^2}{4k} \ \Rightarrow\ \text{oui, risque de régime pseudopériodique}}$$

### Q43
> [!INDICATION]
> Sur des courbes de résonance d'un oscillateur excité sinusoïdalement, que met-on en abscisse et en ordonnée ?

#### Solution
On peut porter en abscisse la **pulsation réduite** $x=\omega/\omega_0$, où $\omega_0=\sqrt{k/m}$ dépend de la masse, et en ordonnée l'**amplitude du déplacement** $Z$ en mètres, éventuellement divisée par sa valeur statique $Z(0)$. Les quatre courbes de la figure 16 partent de la même ordonnée.

### Q44
> [!INDICATION]
> À pulsation réduite fixée, quel est l'effet du facteur de qualité sur l'amplitude ? Relier ce facteur à la masse à l'aide de Q40.

#### Solution
Supposons une force sinusoïdale d'amplitude $F_0$ fixée. En régime forcé, l'équation de Q40 donne pour l'amplitude complexe $\underline Z$

$$\left(k-m\omega^2+\mathrm{i}h\omega\right)\underline Z=F_0.$$

En prenant le module et en divisant par $Z(0)=F_0/k$, on obtient

$$\frac{Z(x)}{Z(0)}=\frac{1}{\sqrt{(1-x^2)^2+x^2/Q^2}}.$$

À $x>0$ fixé, cette amplitude croît avec $Q=\sqrt{km}/h$, donc avec $m$ pour $k$ et $h$ fixés. La **courbe 4**, en trait mixte, est au-dessus des autres et présente le pic le plus haut. Elle correspond à **la masse la plus élevée**.

> [!PIEGE]
> Les quatre masses ont des pulsations propres différentes. Sur la figure 16, le maximum de la courbe 4 se trouve à droite de celui de la courbe 3. Comparer les hauteurs des pics évite de confondre pulsation réduite et pulsation en radians par seconde.

## Problème 2 — Partie II : Origine de la force de l'amortisseur

**Rappel de cours — écoulement de Poiseuille.** Écoulement incompressible, stationnaire, d'un fluide visqueux (viscosité dynamique η) dans un cylindre : profil parabolique v_f(r), obtenu par bilan de quantité de mouvement sur un cylindre de fluide de rayon r, avec la force de viscosité η(dv_f/dr)2πrL sur la surface latérale.

### Q45
> [!INDICATION]
> Piston vers la droite : quelle cavité voit son volume diminuer, donc sa pression augmenter ? En déduire le signe de ΔP = P1 − P2 quand v > 0, puis celui de α.

#### Solution
Cavité droite comprimée : P2 > P1, ΔP < 0 quand v > 0 :

$$\boxed{\alpha < 0}$$

### Q46
> [!INDICATION]
> Éliminer $\Delta P$ entre la force de pression et la loi (1). Quel signe doit avoir le coefficient de frottement ?

#### Solution
$$\vec{F}_p = \frac{S}{\alpha} v\, \vec{e_z}$$

$$\boxed{\vec{F}_p = -h_1 v\, \vec{e_z}}$$

avec $h_1 = -S/\alpha > 0$.

### Q47
> [!INDICATION]
> Quelles invariances de l'écoulement (stationnaire, incompressible, cylindre long, symétrie cylindrique) réduisent v_f à une fonction de r seul ?

#### Solution
Loin des extrémités, la symétrie de révolution de la conduite et des conditions d'écoulement exclut une dépendance en $\theta$. L'écoulement étant axial, un tube de courant élémentaire à rayon fixé a une section constante $\mathrm dS$. Son débit volumique $v_f\,\mathrm dS$ se conserve par incompressibilité. Ainsi $v_f$ ne dépend pas de $z$.

$$\boxed{\vec{v}_f = v_f(r)\, \vec{e_z}}$$

### Q48
> [!INDICATION]
> Inventorier les forces exercées sur le cylindre de fluide. Pour choisir le signe de la force visqueuse, imaginer que les couches extérieures se déplacent moins vite que le cœur de l'écoulement.

#### Solution
Les pressions sur les bases du cylindre de fluide donnent la résultante $\Delta P\,\pi r^2\vec e_z$. Les pressions latérales se compensent. Pour choisir le signe du terme visqueux, considérons un profil qui décroît avec $r$. Le fluide extérieur, plus lent, freine alors le cylindre intérieur. La composante de la force sur celui-ci a donc le même signe que $\mathrm dv_f/\mathrm dr$.

Sur la surface latérale $2\pi rL$, cette force vaut $\eta\,2\pi rL\,(\mathrm dv_f/\mathrm dr)\,\vec e_z$. La deuxième loi de Newton appliquée au système fermé pendant $\mathrm dt$ donne

$$\boxed{\vec{p}(t+dt)-\vec{p}(t) = \left[\Delta P\,\pi r^2 + \eta\,2\pi r L\,\frac{dv_f}{dr}\right] dt\, \vec{e_z}}$$

### Q49
> [!INDICATION]
> Dans le bilan, quelle contribution s'annule grâce à la stationnarité ? Comparer ensuite les vitesses et les masses des tranches 1 et 2 à rayon fixé.

#### Solution
En régime stationnaire, la quantité de mouvement du volume commun est la même aux deux dates. Il reste à comparer les tranches 1 et 2 de la figure 18.

À chaque rayon, elles ont la même vitesse $v_f(r)\vec e_z$ d'après Q47. Pour un élément de section $\mathrm dS$, la masse qui passe à chaque extrémité dans le sens de la figure vaut $\rho\,v_f(r)\,\mathrm dt\,\mathrm dS$, où $\rho$ est la masse volumique. Les deux tranches ont donc la même quantité de mouvement. Ainsi

$$\vec p(t+\mathrm dt)-\vec p(t)=\vec 0.$$

En reportant ce bilan dans la relation de Q48, on trouve

$$\Delta P\,\pi r^2 + \eta\,2\pi r L\,\frac{dv_f}{dr} = 0$$

$$\boxed{\frac{dv_f}{dr} = -\frac{\Delta P}{2\eta L}\, r}$$

> [!METHODE]
> La stationnarité suffit pour le volume commun. L'égalité des flux de quantité de mouvement utilise aussi l'identité des profils d'entrée et de sortie. La dérivée $\mathrm dv_f/\mathrm dr$ est linéaire en $r$, donc le profil de vitesse est parabolique.

### Q50
> [!INDICATION]
> Calculer les deux dérivées à partir de (2), conserver le signe de chaque terme dans (3), puis éliminer $\Delta P$ avec (1).

#### Solution
À chaque rayon $r_j$, le produit $\eta\,2\pi r_j L\,(\mathrm dv_f/\mathrm dr)_{r_j}$ vaut $-\Delta P\,\pi r_j^2$. En soustrayant le second terme du premier comme dans (3), on obtient

$$\vec{F}_v = \Delta P\,\pi\,(r_2^2 - r_1^2)\, \vec{e_z} = \frac{\pi(r_2^2-r_1^2)}{\alpha}\, v\, \vec{e_z}$$

$$\boxed{\vec{F}_v = -h_2\, v\, \vec{e_z}}$$

avec $h_2 = \pi(r_2^2-r_1^2)/\lvert\alpha\rvert > 0$.

## Problème 2 — Partie III : Suspension active

**Rappel de cours — équations de Maxwell.** La divergence d'un champ intervient dans le calcul de son flux à travers une surface fermée. Ici, le sujet donne directement le champ intérieur de la bobine sous la forme $\vec B_{\mathrm{int}}=-Kni\,\vec e_z$.

### Q51
> [!INDICATION]
> Quelle équation de Maxwell porte sur la divergence du champ magnétique ? Passer à sa forme intégrale sur un volume fermé.

#### Solution
L'équation locale de Maxwell-flux (Maxwell-Thomson) est

$$\boxed{\operatorname{div}\vec B=0}$$

Par le théorème de la divergence, pour toute surface fermée $\Sigma$ délimitant un volume $V$,

$$\oiint_{\Sigma}\vec B\cdot\mathrm d\vec S
=\iiint_V\operatorname{div}\vec B\,\mathrm dV=0.$$

Le flux magnétique est **conservatif**. En particulier, il est identique à travers deux sections d'un même tube de champ orientées dans le sens du champ.

### Q52
> [!INDICATION]
> Les lignes de champ sortant de la bobine sont contenues dans le canal : où le champ varie-t-il le plus fortement (où les lignes se resserrent-elles) ?

#### Solution
Sur la figure 19, les lignes de champ vont vers la gauche dans la bobine et reviennent vers la droite dans le canal annulaire. Elles font demi-tour sur une courte distance **aux extrémités gauche et droite de la bobine**. La direction de $\vec B$ y change rapidement et les lignes se resserrent à l'entrée du canal étroit, où le champ est plus intense.

```text
               canal
         ╭───────→───────╮
         ↑               ↓
         ╰───────←───────╯
               bobine
```

### Q53
> [!INDICATION]
> Suivre un tube de champ de la bobine au canal. Quelles sont les deux aires traversées et comment orienter les normales sortantes ?

#### Solution
On note $B_{\mathrm{int}}$ et $B_c$ les normes des champs, supposés uniformes sur chaque section. On ferme un tube de champ par une section de la bobine et une section du canal. Le flux latéral est nul car le champ est tangent aux parois du tube. Les deux sections ont des flux sortants de signes opposés. La forme intégrale de Maxwell-flux donne donc

$$-B_{\mathrm{int}}\pi r_1^2+B_c\pi(r_2^2-r_1^2)=0.$$

$$\boxed{B_c=\frac{r_1^2}{r_2^2-r_1^2}\,B_{\mathrm{int}}}$$

Le canal assure le retour du flux (figure 19). Les deux champs sont de **sens opposés**. Comme $\vec B_{\mathrm{int}}=-Kni\,\vec e_z$, on a

$$\vec B_c=+\frac{r_1^2}{r_2^2-r_1^2}\,Kni\,\vec e_z.$$

### Q54
> [!INDICATION]
> Distinguer les endroits où le champ est intense et ceux où il varie rapidement. Comment le courant peut-il modifier le mouvement des particules, puis l'écoulement du fluide ?

#### Solution
Quand l'intensité du courant augmente, le champ dans le canal se renforce (Q53). Les dipôles s'orientent dans le sens du champ. La force $\vec F_m=(\vec m\cdot\vec\nabla)\vec B$ est particulièrement sensible aux variations du champ près des extrémités de la bobine. Pour les dipôles alignés, elle tend à les attirer vers les régions de champ plus intense.

Les particules peuvent s'organiser en chaînes qui gênent l'écoulement dans le canal. La viscosité apparente et le coefficient $h$ augmentent. À vitesse donnée du piston, la force de freinage est alors plus grande. **Le courant permet ainsi de régler l'amortissement.**

> [!METHODE]
> À vitesse du piston fixée, suivre l'effet d'une hausse du courant sur le champ, puis sur la viscosité apparente et enfin sur la norme $h|v|$ de la force d'amortissement.

#### Compléments de cours — Problème 2 (oscillateur amorti, fluides, électromagnétisme)

**Oscillateur harmonique amorti (Q35–Q44).** En repérant la position z depuis la position d'équilibre (où le poids est compensé par la force du ressort comprimé, $\ell_{\text{éq}}=\ell_0-mg/k$), le PFD s'écrit m z̈ = −kz − hż, soit z̈ + (ω0/Q)ż + ω0²z = 0 avec ω0 = √(k/m) et Q = √(km)/h (Q40). Le régime critique (Q = 1/2) est le retour le plus rapide sans oscillation ; il correspond à k_c = h²/(4m) (Q41). Comme Q croît avec m, charger le véhicule fait passer le régime d'apériodique à pseudopériodique au-delà de m = h²/(4k) (Q42). En excitation sinusoïdale à force imposée, un pic de déplacement à pulsation non nulle apparaît si $Q>1/\sqrt{2}$. La courbe 4 de la figure 16 a le pic le plus élevé et correspond à la plus grande masse (Q43–Q44). Associations de ressorts : en parallèle k_p = k1 + k2 (même allongement, forces qui s'ajoutent, Q37) ; quatre amortisseurs identiques en parallèle donnent k_v = 4k, d'où Ω0 = √(k_v/M) = ω0 puisque m = M/4 (Q38–Q39).

**Forces sur le piston d'un amortisseur (Q45–Q50).** Le déplacement du piston à la vitesse v crée une différence de pression ΔP = P1 − P2 telle que v = αΔP ; piston vers la droite → cavité droite comprimée → ΔP < 0 quand v > 0, donc α < 0 (Q45). La force de pression Fp = ΔP·S ez vaut alors −h1 v ez avec h1 = −S/α (Q46). Le bilan de quantité de mouvement dans la conduite cylindrique donne $\mathrm dv_f/\mathrm dr=-\Delta P\,r/(2\eta L)$ (Q47–Q49), d'où le profil parabolique. En utilisant la force admise pour le canal annulaire en Q50, on obtient $\vec F_v=-h_2\vec v$ avec $h_2=\pi(r_2^2-r_1^2)/|\alpha|$. La force totale Ff = −(h1+h2)v ez = −h v ez est bien proportionnelle à la vitesse.

**Électromagnétisme de la suspension active (Q51–Q54).** D'après Maxwell-Thomson, $\operatorname{div}\vec B=0$. Le flux magnétique à travers toute surface fermée est nul (Q51). Les lignes de champ changent rapidement de direction aux extrémités de la bobine (Q52). Le champ dans le canal est de sens opposé au champ intérieur et sa norme vaut $B_c=r_1^2B_{\mathrm{int}}/(r_2^2-r_1^2)$ (Q53). Les dipôles alignés sont attirés vers les champs plus intenses. En s'organisant en chaînes, les particules freinent l'écoulement, ce qui augmente la viscosité apparente et donc $h$. Le courant règle ainsi l'amortissement (Q54).

## Bilan

**Méthodes à retenir** :

- Optique géométrique (Q1–Q8) : image finale à l'infini pour un œil au repos → image intermédiaire dans le plan focal objet de l'oculaire ; grandissement transversal $\gamma=-\overline{F'A'}/f'$ ; G_C = d_mΔ/(f1'f2') ; limite de résolution α_m = ε/G_C.
- Ondes (Q11–Q18) : diffusion de Rayleigh en ω⁴ (bleu diffusé, transmis = passe-bas) ; réseau par réflexion sinθ_k + sinθ0 = kλ0/a (seuls les ordres ±1 contribuent pour A et B en Q17) ; lame à faces parallèles δ = 2e cos i.
- Mécanique quantique élémentaire (Q21–Q32) : puits infini E_n = n²π²ℏ²/(2m_eL²), 2 électrons par niveau, transition HOMO→LUMO, λ = hc/ΔE ; comparer la bande absorbée au spectre observé pour interpréter la couleur de la lumière diffusée.
- Oscillateur amorti (Q33–Q44) : z̈ + (ω0/Q)ż + ω0²z = 0, ω0 = √(k/m), Q = √(km)/h ; critique Q = 1/2 (k_c = h²/(4m)) ; à excitation identique, la courbe de plus grande masse présente le pic le plus élevé sur la figure 16.
- Fluides et électromagnétisme (Q45–Q54) : force de pression h1 = −S/α (α < 0) ; Poiseuille dv_f/dr = −ΔP r/(2ηL) → h2 = π(r2²−r1²)/|α| ; Maxwell-flux → flux de B conservatif → B_c = r1²B_int/(r2²−r1²) ; particules ferromagnétiques alignées attirées vers les champs plus intenses, $\vec F_m=(\vec m\cdot\vec\nabla)\vec B$.

**Pré-requis à revoir** : conjugaison de Newton et grossissement instrumental, interférences à deux ondes (réseaux, lames minces), inégalité de Heisenberg et puits infini, oscillateur harmonique amorti (régimes, Q, résonance), écoulement de Poiseuille par bilan de quantité de mouvement, équations de Maxwell et conservation du flux.

**Questions classiques transposables** : Q3–Q8 (microscope, calcul instrument), Q16–Q17 (réseau en réflexion, discussion des ordres), Q25–Q32 (puits infini appliqué à une molécule, couleur complémentaire), Q40–Q42 (régimes d'un oscillateur amorti, effet de la charge), Q48–Q50 (Poiseuille par bilan de quantité de mouvement), Q53 (conservation du flux magnétique).

**Limite de l'estimation en Q20.** La durée dépend de l'épaisseur lue sur la photo 7 et de la puissance mécanique supposée pendant la rotation.
