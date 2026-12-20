# Centrale-Supélec PC — Physique 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9244b9badac608ca2a739391964a86263167df35#diff-c47a7917824a181a33737e3e5a8b27e7f9364385ede78edce59642c06cc7e31f) |

## Présentation du sujet

L'épreuve dure 4 h, calculatrice autorisée. Elle comporte 44 questions sur la détection optique d'une molécule individuelle. La partie I étudie la formation de l'image, la sélection de la fluorescence et le comptage des photons. La partie II relie la trajectoire d'une molécule à son coefficient de diffusion. La partie III explique comment une nanoparticule métallique peut amplifier le signal Raman d'une molécule adsorbée.

Les questions Q22, Q23, Q24, Q25 et Q27 s'appuient sur la figure 3 : profil de comptage de l'image c (maximum voisin de 250 coups, largeur à mi-hauteur voisine de 0,3 µm) et dénombrement des taches de l'image b (une dizaine). Ces valeurs sont des lectures graphiques, approchées à 15 % près environ : chaque résultat est établi sous forme littérale, puis chiffré avec ces lectures.

## Partie I — Détection du signal de fluorescence de molécules individuelles à température ambiante

### I.A – Objectif de microscope et microscopie classique

### Q1
#### Solution

Pour que l'œil observe sans accommoder, l'image finale doit être à l'infini. **L'image intermédiaire $A_1B_1$ doit se former dans le plan focal objet de l'oculaire** : le point axial $A_1$ coïncide avec $F_2$.

### Q2
#### Solution

Sur la figure A, tracer depuis $B$ le rayon passant par $O_1$, non dévié, et un rayon parallèle à l'axe, qui ressort de l'objectif en passant par $F'_1$. Leur intersection donne $B_1$, sous l'axe, à la verticale de $A_1=F_2$.

Depuis $B_1$, tracer le rayon passant par $O_2$, non dévié, et un rayon parallèle à l'axe, réfracté vers $F'_2$. **Ces deux rayons émergent parallèles**. Le faisceau issu de $A$ émerge parallèlement à l'axe ; l'image finale est renversée et à l'infini.

### Q3
#### Solution

L'axe est orienté dans le sens de propagation. La relation de Newton donne $\gamma=\overline{F'_1A_1}/\overline{F'_1O_1}$. Le numérateur vaut $\Delta$ et le dénominateur $-f'_1$. Ainsi,

$$\boxed{f'_1=-\frac{\Delta}{\gamma}=4{,}00\ \mathrm{mm}}$$

### Q4
#### Solution

La relation de conjugaison de Newton donne $\overline{F_1A}=-(f'_1)^2/\Delta$. La distance de l'objet au centre optique est donc $O_1A=f'_1+(f'_1)^2/\Delta$, soit $4{,}10\ \mathrm{mm}$. Le plan de front est entre $A$ et $O_1$, d'où

$$\boxed{w=O_1A-O_1P\simeq 0{,}6\ \mathrm{mm}}$$

La garde est inférieure au millimètre. **Le ressort permet la rétraction de la monture frontale en cas de contact** avec la lame, ce qui limite les risques de détérioration.

### Q5
#### Solution

À l'accommodation maximale, l'image finale $A''$ est virtuelle, à la distance $d_m$ en avant de l'œil situé en $F'_2$. Ainsi $\overline{F'_2A''}=-d_m$. Par conjugaison de Newton pour l'oculaire, l'image intermédiaire se décale de $F_2$ vers $O_2$ de

$$s=\frac{(f'_2)^2}{d_m}=1{,}60\ \mathrm{mm}.$$

Pour l'objectif, la distance algébrique de $F'_1$ à l'image intermédiaire passe de $\Delta$ à $\Delta+s$. La latitude de mise au point vaut donc

$$\boxed{\ell=(f'_1)^2\left(\frac{1}{\Delta}-\frac{1}{\Delta+s}\right)\simeq 0{,}99\ \mu\mathrm{m}}$$

Il faut **une vis micrométrique de mise au point fine**.

### I.B – Microscope de fluorescence utilisé en configuration confocale pour la réjection du bruit de fond

### Q6
#### Solution

Sur la figure B, construire $B'$ par le rayon $BO_1$ et le rayon issu de $B$ parallèle à l'axe, réfracté vers $F'_1$. Comme $B$ est dans le plan de $A$, **$B'$ est dans le plan du détecteur, mais décalé du côté opposé de l'axe**. Tracer les rayons de $B$ aux deux bords de l'objectif puis de ces bords à $B'$. Le faisceau manque le trou si $B'$ est suffisamment décalé.

### Q7
#### Solution

Sur la figure C, $C$ est plus éloigné de l'objectif que $A$ : **son image réelle $C'$ est sur l'axe, entre $F'_1$ et le plan du détecteur**. Pour la construire, tracer un rayon de $C$ au bord $M$ de l'objectif ; la parallèle à $CM$ passant par $O_1$ coupe le plan focal image en $H$. Le rayon émergent $MH$ coupe l'axe en $C'$. Compléter le faisceau par symétrie.

Après $C'$, le faisceau diverge : il couvre un disque dans le plan du détecteur. Seule sa partie centrale peut traverser le trou.

### Q8
#### Solution

**Le trou est un filtre spatial.** Il transmet préférentiellement la lumière du point du plan de l'échantillon conjugué de son centre et rejette une grande partie de celle des points décalés latéralement ou défocalisés. Il réduit ainsi le fond détecté.

### Q9
#### Solution

Le détecteur quasi ponctuel mesure une intensité dans un seul petit volume de l'échantillon. **Il faut balayer l'échantillon suivant deux directions de son plan** et affecter à chaque position un pixel dont le niveau de gris représente le nombre de coups.

### I.C – Séparation de la lumière de fluorescence de la lumière diffuse

### Q10
#### Solution

Une partie de l'énergie absorbée est perdue par désexcitation non radiative. Le photon de fluorescence a donc une énergie $hc/\lambda_f$ inférieure à celle du photon excitateur :

$$\boxed{\lambda_f>\lambda_{\mathrm L}=532\ \mathrm{nm}}$$

### Q11
#### Solution

La lame **réfléchit le laser vers l'objectif et transmet la fluorescence de retour vers le photodétecteur**. La lumière laser diffusée élastiquement par l'échantillon reste à $532\ \mathrm{nm}$ et est principalement réfléchie, non transmise au détecteur.

La courbe idéale $T(\lambda)$ présente un palier bas, proche de zéro à $532\ \mathrm{nm}$, une transition raide, puis un palier haut, proche de un sur la bande de fluorescence. Ce n'est pas un séparateur de transmission uniforme $50\,\%$.

### I.D – Émission de la lumière de fluorescence par un fluorophore

### Q12
#### Solution

Posons $\Gamma=k_r+k_{nr}+k_{isc}$. Le niveau 2 est alimenté par excitation depuis 1 et se vide par trois voies :

$$\boxed{\frac{\mathrm dP_2}{\mathrm dt}=k_eP_1-\Gamma P_2}$$

La somme des trois seconds membres est identiquement nulle : **les trois équations de bilan ne sont pas linéairement indépendantes**.

### Q13
#### Solution

Les trois états sont incompatibles et forment tous les états accessibles du système fermé. Ainsi,

$$\boxed{P_1+P_2+P_3=1}$$

### Q14
#### Solution

L'image b est acquise séquentiellement. Si une molécule photoblanchit pendant l'acquisition de sa tache, **la tache est tronquée** : les pixels acquis avant l'extinction portent le signal, les suivants reviennent brusquement au fond. Une molécule éteinte entre deux balayages peut aussi manquer sur le second. À la résolution de la figure, on ne peut pas désigner avec certitude une tache tronquée.

### Q15
#### Solution

Les bilans stationnaires des niveaux 2 et 3 donnent $P_{1s}=\Gamma P_{2s}/k_e$ et $P_{3s}=k_{isc}P_{2s}/k_T$. En les reportant dans la normalisation et en utilisant $K=1+k_{isc}/k_T$, on obtient

$$\boxed{P_{2s}=\frac{k_e}{\Gamma+Kk_e}}$$

### Q16
#### Solution

Le taux de fluorescence est $R_f=k_rk_e/(\Gamma+Kk_e)$. À excitation très forte,

$$\boxed{R_{f\infty}=\frac{k_r}{K}}$$

L'excitation peut rendre négligeable le temps d'attente dans l'état 1, mais non le temps de séjour dans les états 2 et 3. La fraction de temps passée dans l'état émetteur tend vers $1/K$.

### Q17
#### Solution

**Au voisinage du plateau, augmenter la puissance procure peu de fluorescence supplémentaire.** Cela accroît cependant l'illumination du substrat, donc son signal diffusé, et expose l'échantillon au photoblanchiment ou à d'autres dégradations.

### Q18
#### Solution

Avec $\tau_r=5\ \mathrm{ns}$ et $K=10$,

$$\boxed{R_{f\infty}=\frac{1}{K\tau_r}=2\times10^7\ \mathrm{photons\,s^{-1}}}$$

### Q19
#### Solution

La condition de demi-saturation donne $Kk_{es}=\Gamma$. La probabilité qu'une sortie de l'état 2 se fasse par émission de fluorescence est

$$\boxed{\phi_f=\frac{k_r}{k_r+k_{nr}+k_{isc}}}$$

On en déduit

$$\boxed{k_{es}=\frac{k_r}{K\phi_f}}$$

$$\boxed{R_{f\infty}=\phi_fk_{es}}$$

La loi de saturation prend la forme $R_f=R_{f\infty}k_e/(k_e+k_{es})$.

### Q20
#### Solution

Le flux de photons $I_s/(h\nu)$ s'exprime en $\mathrm{m^{-2}\,s^{-1}}$. Pour obtenir un taux en $\mathrm{s^{-1}}$, il faut que $\sigma$ soit **une surface : c'est la section efficace d'absorption d'une molécule**.

Comme $1\ \mathrm{L\,cm^{-1}}=0{,}1\ \mathrm{m^2}$, on a $\varepsilon_{\max}\simeq10^4\ \mathrm{m^2\,mol^{-1}}$. Selon la définition du sujet,

$$\boxed{\sigma=\frac{\varepsilon_{\max}}{N_A}\simeq 1{,}7\times10^{-20}\ \mathrm{m^2}}$$

C'est l'aire d'un carré de côté voisin de $0{,}13\ \mathrm{nm}$, soit $0{,}017\ \mathrm{nm^2}$ : environ un centième de la section géométrique d'une molécule organique ($\sim1\ \mathrm{nm^2}$). Il s'agit d'une aire efficace, pas de l'aire géométrique du fluorophore ; pour les ions permanganate ($\varepsilon_{\max}\simeq2\times10^3\ \mathrm{mol^{-1}\,L\,cm^{-1}}$), elle serait cinquante fois plus petite.

### Q21
#### Solution

À $\phi_f\simeq1$, le taux $k_{es}$ vaut environ $2\times10^7\ \mathrm{s^{-1}}$. À $532\ \mathrm{nm}$, l'énergie d'un photon vaut $hc/\lambda\simeq3{,}73\times10^{-19}\ \mathrm J$. Il vient

$$\boxed{I_s=\frac{k_{es}hc}{\lambda\sigma}\simeq45\ \mathrm{kW\,cm^{-2}}}$$

Cela représente $4{,}5\times10^8\ \mathrm{W\,m^{-2}}$. Une puissance de $1\ \mathrm{mW}$ donne cette intensité sur une aire effective $P/I_s\simeq2{,}2\ \mu\mathrm{m}^2$ : **une puissance de laser de travaux pratiques suffit en ordre de grandeur, à condition de la focaliser**.

### I.E – Excitation laser

### Q22
#### Solution

Pour l'estimation, on assimile le profil d'une tache ponctuelle, fond soustrait et à faible excitation, au profil transversal d'intensité. Si $L$ est sa largeur totale à mi-hauteur, alors $L=\omega_r\sqrt{2\ln 2}$. En notant $q=\mathrm{ON}$, il vient

$$\boxed{q=\frac{\lambda\sqrt{2\ln 2}}{2L}}$$

Sur l'image c, le pas est $2\ \mu\mathrm m/256\simeq7{,}81\ \mathrm{nm}$. Pour une largeur à mi-hauteur de $m$ pixels, $q\simeq40{,}1/m$.

Lecture du profil de la figure 3 : le fond est d'une dizaine de coups et le maximum voisin de $250$ coups. La mi-hauteur ($\simeq130$ coups) est atteinte vers $0{,}7\ \mu\mathrm m$ et $1{,}0\ \mu\mathrm m$, d'où $L\simeq0{,}3\ \mu\mathrm m$ ($m\simeq38$ pixels) et $\omega_r\simeq0{,}25\ \mu\mathrm m$. Ainsi

$$\boxed{\mathrm{ON}=q\simeq\frac{40{,}1}{38}\simeq1}$$

à 15 % près : la lecture ne distingue pas $0{,}9$ de $1{,}1$. Cette ouverture est bien supérieure à celle de l'objectif ×40 à sec de I.A ($0{,}65$, qui donnerait $L\simeq0{,}5\ \mu\mathrm m$). Une valeur voisine de $1$ est le maximum permis par $\mathrm{ON}=\sin\theta$ dans l'air ; en pratique, elle est atteinte par des objectifs à immersion, pour lesquels $\mathrm{ON}=n\sin\alpha$.

Une grande ouverture réduit les dimensions du foyer, accroît l'intensité à puissance donnée et augmente l'angle solide de collecte des photons.

### Q23
#### Solution

Pour atteindre la saturation au centre, prendre $I_0=I_s$. En négligeant les pertes de l'objectif, la puissance s'obtient dans le plan focal :

$$P_s=2\pi I_s\int_0^\infty r\exp(-2r^2/\omega_r^2)\,\mathrm dr.$$

On trouve

$$\boxed{P_s=\frac{\pi}{2}I_s\omega_r^2\simeq\frac{5{,}0\times10^{-5}}{q^2}\ \mathrm W}$$

Avec $q\simeq1$ (Q22), $P_s\simeq5\times10^{-5}\ \mathrm W$ : **l'ordre de grandeur est $10^{-4}\ \mathrm W$**, quelques dizaines de microwatts, soit moins que le milliwatt d'un laser He-Ne de travaux pratiques.

### Q24
#### Solution

La surface d'intensité $I_0e^{-2}$ est un ellipsoïde de demi-axes $\omega_r,\omega_r,\omega_z$. Une convention explicite pour le volume excité est donc

$$\boxed{V_{\mathrm{exc}}=\frac{4\pi}{3}\omega_r^2\omega_z}$$

Avec les expressions du sujet dans l'air, cela donne

$$V_{\mathrm{exc}}\simeq\frac{0{,}126}{q^2(1-\sqrt{1-q^2})}\ \mu\mathrm m^3.$$

Avec $q\simeq1$ (Q22), donc $\theta\simeq90^\circ$, on a $\omega_r\simeq0{,}27\ \mu\mathrm m$ et $\omega_z\simeq0{,}43\ \mu\mathrm m$, d'où $V_{\mathrm{exc}}\simeq0{,}13\ \mu\mathrm m^3$ : **un volume de l'ordre de $10^{-19}\ \mathrm m^3$, soit environ $0{,}1$ femtolitre.** Pour mémoire, l'ouverture $0{,}65$ de I.A donnerait $1{,}2\ \mu\mathrm m^3$.

### Q25
#### Solution

Pour $N_b$ taches de molécules distinctes dans le champ b de surface $S_b$, la concentration molaire du dépôt homogène d'épaisseur $e$ est $C=N_b/(N_A S_b e)$, avec le volume exprimé en litres pour obtenir des $\mathrm{mol\,L^{-1}}$. Ici $S_b e=10^{-14}\ \mathrm L$, d'où

$$\boxed{C\simeq 1{,}66\times10^{-10}N_b\ \mathrm{mol\,L^{-1}}}$$

Sur l'image b, on dénombre une dizaine de taches : $N_b\simeq10$, d'où $C\simeq1{,}7\times10^{-9}\ \mathrm{mol\,L^{-1}}$. **La concentration est de l'ordre du nanomolaire.**

Pour isoler les molécules, le nombre moyen dans l'aire d'une tache multipliée par $e=100\ \mathrm{nm}$ doit être petit devant un. Avec une aire de l'ordre de $\pi\omega_r^2$, cela exige **$C\ll 7{,}5\times10^{-8}q^2\ \mathrm{mol\,L^{-1}}$**. Une concentration nanomolaire convient pour une grande ouverture. À titre d'échelle, une molécule pour $2\ \mu\mathrm m\times2\ \mu\mathrm m$ correspondrait à $4{,}2\times10^{-9}\ \mathrm{mol\,L^{-1}}$.

Le zoom c est centré sur une tache : il ne sert pas au comptage, qui se fait sur b (ou sur a). L'identification à la concentration de la solution suppose que le dépôt conserve cette concentration.

### I.F – Rapport signal sur bruit

### Q26
#### Solution

En moyenne, $R_f\tau_a$ photons sont émis pendant une acquisition et une fraction $\eta_D$ est détectée :

$$\boxed{S_f=\eta_D R_f\tau_a}$$

### Q27
#### Solution

À $k_e=0{,}1k_{es}$, la loi de Q19 donne $R_f=R_{f\infty}/11$. Avec $\eta_D=0{,}02$, le taux détecté au centre de la tache est $3{,}64\times10^4\ \mathrm{s^{-1}}$. Soit $S_{\mathrm{pic}}$ le nombre de coups au sommet de la tache **au-dessus du fond**, pour un pixel. Le temps de pose est $S_{\mathrm{pic}}/(\eta_D R_f)$. Les $256^2$ pixels demandent donc

$$\boxed{\tau_i=\frac{256^2 S_{\mathrm{pic}}}{\eta_D R_f}\simeq (1{,}80\ \mathrm s)\,S_{\mathrm{pic}}}$$

Le profil de la figure 3 (image c) donne $S_{\mathrm{pic}}\simeq250$ coups au-dessus d'un fond d'une dizaine de coups, si le temps de pose par pixel de c est celui de b (zooms successifs d'une même zone). Alors $\tau_a\simeq7\ \mathrm{ms}$ par pixel et

$$\boxed{\tau_i\simeq1{,}8\times250\ \mathrm s\simeq4{,}5\times10^{2}\ \mathrm s\simeq7{,}5\ \mathrm{min}}$$

### Q28
#### Solution

Le bruit de comptage est l'écart type $B=\sqrt{S_f+S_d}$. En substituant les expressions des deux nombres de coups, on obtient

$$\boxed{\frac{S_f}{B}=\frac{R_f\sqrt{\eta_D\tau_a}}{\sqrt{R_f+\sigma_d nV I_0/(h\nu)}}}$$

### Q29
#### Solution

Le diaphragme centré conserve une part importante de la fluorescence du point conjugué et élimine une grande partie de la diffusion issue du reste du substrat. **Le volume contribuant au fond diminue, donc $S_d$ diminue à $S_f$ sensiblement conservé** : le rapport signal sur bruit augmente. Un trou excessivement petit réduirait aussi le signal utile.

## Partie II — Analyse de la lumière de fluorescence

### Q30
#### Solution

Pour distinguer site et date, notons $p_j^n=p(x_j,t_n)$. L'arrivée en $j$ résulte d'un saut depuis l'un des deux voisins, chaque saut vers $j$ ayant la probabilité $1/2$. Ainsi,

$$\boxed{p_j^n=\frac{p_{j-1}^{n-1}+p_{j+1}^{n-1}}{2}}$$

La relation demandée est le cas $j=n$.

### Q31
#### Solution

À position fixée, $t_n=t_{n-1}+\tau$. Pour une fonction $p$ régulière à cette échelle, le développement temporel donne

$$\boxed{p(x_n,t_n)=p(x_n,t_{n-1})+\tau\,\partial_t p(x_n,t_{n-1})+O(\tau^2)}$$

### Q32
#### Solution

À la même date $t_{n-1}$, les voisins ont pour abscisses $x_n\pm a$. Le développement spatial donne, avec toutes les quantités du second membre évaluées en $(x_n,t_{n-1})$,

$$\boxed{p(x_n\pm a,t_{n-1})=p\pm a\,\partial_xp+\frac{a^2}{2}\,\partial_x^2p+O(a^3)}$$

### Q33
#### Solution

Dans la demi-somme des probabilités des voisins, les termes en $a$ s'annulent. En égalant cette demi-somme au développement temporel et en simplifiant le terme $p$, il reste au premier ordre utile $\tau\,\partial_t p\simeq(a^2/2)\partial_x^2p$. Dans la limite diffusive, à $a^2/\tau$ fixé, on obtient **l'équation de diffusion**

$$\boxed{\partial_t p=D\,\partial_x^2 p}$$

### Q34
#### Solution

L'identification du coefficient de la dérivée seconde donne

$$\boxed{D=\frac{a^2}{2\tau}}$$

Son unité SI est le $\mathrm{m^2\,s^{-1}}$.

### Q35
#### Solution

Notons $\xi_k$ le déplacement algébrique au saut $k$. Par équiprobabilité de $+a$ et $-a$, $\langle\xi_k\rangle=0$. Par addition des déplacements,

$$\boxed{\left\langle\overrightarrow{OA_N}\right\rangle=\sum_{k=1}^N\langle\xi_k\rangle\,\vec e_x=\vec 0}$$

Il n'y a pas de dérive, ce qui n'implique pas que chaque molécule revienne à l'origine.

### Q36
#### Solution

Les sauts indépendants et centrés vérifient $\langle\xi_k\xi_l\rangle=0$ pour $k\ne l$, tandis que $\langle\xi_k^2\rangle=a^2$. Le développement du carré de la somme donne donc $\Delta^2=Na^2$. Comme $\Delta t=N\tau$,

$$\boxed{\Delta^2=2D\,\Delta t}$$

### Q37
#### Solution

En deux dimensions, $\Delta^2=4D\,\Delta t$. Le coefficient directeur fourni donne

$$\boxed{D=\frac{\beta}{4}=1\times10^{-13}\ \mathrm{m^2\,s^{-1}}}$$

## Partie III — Exaltation du signal par un substrat métallique présentant une rugosité

### III.A – Dipôle induit dans une nanoparticule métallique sphérique de taille 10 nm

### Q38
#### Solution

$\alpha$ est la **polarisabilité électrique**, dans la convention $\vec p=\alpha\varepsilon_0\vec E$. Le moment dipolaire s'exprime en $\mathrm{C\,m}$ et $\varepsilon_0 E$ en $\mathrm{C\,m^{-2}}$ d'après la loi de Gauss. Ainsi, **$\alpha$ a la dimension d'un volume**. Pour un objet de taille caractéristique $d$, hors résonance et à un facteur de matériau et de forme près,

$$\boxed{|\alpha|\sim d^3}$$

### Q39
#### Solution

L'estimation géométrique donne, avec $d_{\rm mol}$ la taille de la molécule,

$$\boxed{\left|\frac{\alpha_2}{\alpha_1}\right|\sim \left(\frac{d_{\rm mol}}{10\ \mathrm{nm}}\right)^3=10^{-3}\left(\frac{d_{\rm mol}}{1\ \mathrm{nm}}\right)^3}$$

Pour une molécule organique de taille nanométrique, l'ordre de grandeur est donc $10^{-3}$ ; la taille moléculaire précise n'est pas donnée. À champ égal, **le dipôle induit de la nanoparticule est beaucoup plus grand et rayonne plus fortement : elle joue le rôle d'une antenne**. Le rapport des polarisabilités ne suffit pas à chiffrer le gain Raman.

### III.B – Modèle de Drude pour les électrons métalliques de la nanoparticule

### Q40
#### Solution

La densité de charge mobile vaut $-ne$. Le courant associé à la vitesse moyenne $\vec v$ est

$$\boxed{\vec j_e=-ne\,\vec v}$$

### Q41
#### Solution

Le principe fondamental de la dynamique donne $m\,\mathrm d\vec v/\mathrm dt=-e\vec E-m\vec v/\tau$. En convention $e^{i\omega t}$, il vient $m(\tau^{-1}+i\omega)\underline{\vec v}=-e\underline{\vec E}$. Avec Q40 et la loi $\underline{\vec j}_e=\underline{\sigma}\,\underline{\vec E}$,

$$\underline{\sigma}=\frac{ne^2}{m(\tau^{-1}+i\omega)}.$$

En utilisant la pulsation plasma, on obtient

$$\boxed{\underline{\sigma}=\frac{\varepsilon_0\omega_p^2\tau}{1+i\omega\tau}}$$

### Q42
#### Solution

Si $\omega\tau\gg1$, on peut négliger le frottement devant le terme d'inertie. À cette approximation,

$$\boxed{\underline{\sigma}\simeq-i\frac{\varepsilon_0\omega_p^2}{\omega}}$$

La puissance moyenne cédée par unité de volume est $\tfrac12\operatorname{Re}(\underline{\sigma})|\underline{\vec E}_0|^2$ pour une amplitude crête. **Elle est nulle dans la limite sans pertes** : courant et champ sont en quadrature.

### Q43
#### Solution

En substituant la conductivité sans pertes de Q42 dans la définition $\varepsilon=1-i\underline{\sigma}/(\omega\varepsilon_0)$, on trouve

$$\boxed{\varepsilon=1-\frac{\omega_p^2}{\omega^2}}$$

### Q44
#### Solution

La polarisabilité de la sphère devient très grande lorsque $\varepsilon+2$ tend vers zéro, le numérateur $\varepsilon-1$ tendant alors vers $-3$. La condition $\varepsilon=-2$ donne

$$\boxed{\omega_{\mathrm{res}}=\frac{\omega_p}{\sqrt{3}}}$$

C'est la résonance du plasmon localisé de la sphère. Les pertes limitent l'amplification réelle.

## Bilan

La détection individuelle repose sur trois sélections distinctes : focaliser l'excitation, éliminer spatialement la lumière hors foyer, puis séparer spectralement la fluorescence du laser diffusé. La saturation borne le flux utile à $2\times10^7$ photons par seconde dans l'exemple. Une fois la molécule localisée, la pente du déplacement quadratique moyen donne son coefficient de diffusion. Pour le Raman, le mécanisme étudié est différent : c'est la polarisabilité du métal, amplifiée au voisinage d'une résonance, qui renforce le dipôle rayonnant.
