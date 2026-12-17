# X PC — Physique A 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures sans calculatrice étudie trois conversions rapides d'énergie en mouvement. Les trois parties sont indépendantes. La première porte sur le saut de gouttes qui coalescent, la deuxième sur l'éjection d'une spore, la troisième sur la conversion électromécanique dans un circuit déformable. Les applications numériques sont données à un chiffre significatif.

## Partie 1 — Catapultes capillaires

### Q1

#### Solution

La conservation du volume liquide impose $R'=2^{1/3}R$ pour le rayon final. En assimilant les gouttes à des sphères, l'énergie de surface après coalescence diminuée de celle des deux gouttes initiales vaut

$$\boxed{\delta E_s=4\pi\gamma R^2\left(2^{2/3}-2\right)}$$

Cette variation est négative.

### Q2

#### Solution

La masse finale vaut $m_d=8\pi\rho R^3/3$. En négligeant le travail du poids durant la coalescence, le modèle sans dissipation attribue toute l'énergie libérée à la translation verticale. Ainsi, $m_dV_0^2/2=-\delta E_s$ et

$$\boxed{V_0=\sqrt{\frac{3\left(2-2^{2/3}\right)\gamma}{\rho R}}}$$

Pour l'eau et $R=1\,\mathrm{mm}$, on trouve $V_0\simeq 0{,}3\,\mathrm{m\,s^{-1}}$.

### Q3

#### Solution

Après le décollage, le poids convertit l'énergie cinétique initiale en énergie potentielle de pesanteur. À l'apogée, la vitesse est nulle. La hauteur au-dessus du point de lancement vérifie

$$\boxed{h=\frac{V_0^2}{2g}}$$

Avec les données de Q2, $h\simeq 4\,\mathrm{mm}$.

### Q4

#### Solution

Le mouvement interne déplace le liquide d'une distance de l'ordre de $R$ en un temps $\tau$. Son énergie cinétique est donc de l'ordre de $\rho R^3(R/\tau)^2$. On la compare à l'énergie de surface, de l'ordre de $\gamma R^2$, ce qui donne

$$\boxed{\tau\sim\sqrt{\frac{\rho R^3}{\gamma}}}$$

Pour un rayon de l'ordre du millimètre, $\tau\sim 4\,\mathrm{ms}$.

### Q5

#### Solution

La vitesse interne est de l'ordre de $R/\tau$ et varie sur la distance $R$. Chaque gradient de vitesse est donc d'ordre $1/\tau$. On estime l'énergie dissipée en multipliant la puissance volumique $\eta/\tau^2$ par le volume $R^3$ et la durée $\tau$.

$$E_{\mathrm{visc}}\sim\frac{\eta R^3}{\tau}$$

$$\boxed{E_{\mathrm{visc}}\sim\eta\sqrt{\frac{\gamma R^3}{\rho}}}$$

### Q6

#### Solution

En fonction du rayon final, l'énergie interfaciale libérée vaut $4\pi\gamma (2^{1/3}-1)R'^2$ et la masse finale vaut $4\pi\rho R'^3/3$. En retranchant l'énergie dissipée $36\pi\eta\sqrt{\gamma R'^3/\rho}$ de l'énergie libérée, on obtient

$$\boxed{V^2(R')=\frac{A}{R'}-\frac{B}{R'^{3/2}}}$$

$$A=\frac{6(2^{1/3}-1)\gamma}{\rho}$$

$$B=\frac{54\eta\sqrt{\gamma}}{\rho^{3/2}}$$

L'éjection est possible, dans ce modèle, pour $R'>(B/A)^2$. La dérivée de $V^2$ a le signe de $3B/2-A\sqrt{R'}$. Elle passe du positif au négatif à l'unique maximum.

$$\boxed{R'_{\mathrm{opt}}=\left(\frac{3B}{2A}\right)^2}$$

$$\boxed{V_{\max}=\sqrt{\frac{A}{3R'_{\mathrm{opt}}}}}$$

Avec les arrondis demandés, le rayon optimal vaut environ $4\times10^{-5}\,\mathrm m$, soit un diamètre optimal de $8\times10^{-5}\,\mathrm m$. La vitesse maximale vaut environ $0{,}9\,\mathrm{m\,s^{-1}}$. Le seuil théorique correspond à un diamètre d'environ $4\times10^{-5}\,\mathrm m$.

La figure 2 présente un maximum de quelques dixièmes de mètre par seconde vers $D=9\times10^{-5}\,\mathrm m$, suivi d'une décroissance. Le diamètre optimal calculé est proche de cette valeur et le modèle retrouve la non-monotonie. Il surestime la vitesse maximale d'un facteur d'environ quatre. Des gouttes sont déjà éjectées pour des diamètres inférieurs au seuil calculé.

## Partie 2 — Application à l'éjection des spores de champignons

### Q7

#### Solution

Le rayon de la goutte vaut $R_g=R_s/2$. Au premier ordre du modèle de film mince, l'interface du film garde l'aire de la spore et la goutte perd son interface sphérique.

$$\boxed{\delta A\simeq-4\pi R_g^2}$$

$$\boxed{\delta E_s\simeq-4\pi\gamma R_g^2}$$

On obtient $\delta A\simeq-5\times10^{-11}\,\mathrm{m^2}$ et $\delta E_s\simeq-4\times10^{-12}\,\mathrm J$. La goutte ajoute au film une épaisseur d'ordre $R_g^3/(3R_s^2)$, soit $0{,}2\,\mathrm{\mu m}$. L'augmentation d'aire correspondante réduit d'environ un tiers l'aire perdue dans cette estimation.

### Q8

#### Solution

Avec $m=4\times10^{-13}\,\mathrm{kg}$ et en négligeant la masse d'eau entraînée, l'égalité entre énergie libérée et énergie cinétique donne

$$\boxed{V_0\simeq \sqrt{\frac{8\pi\gamma R_g^2}{m}}}$$

On trouve $V_0\simeq4\,\mathrm{m\,s^{-1}}$. Sur la surimpression de la figure 3, le premier déplacement vaut environ $8\times10^{-5}\,\mathrm m$ pour $100\,\mathrm{\mu s}$, soit une vitesse moyenne de $0{,}8\,\mathrm{m\,s^{-1}}$. L'estimation idéale est environ cinq fois plus grande que cette première vitesse moyenne.

### Q9

#### Solution

Avec le diamètre comme longueur caractéristique, le nombre de Reynolds initial vaut

$$\boxed{\mathrm{Re}_0=\frac{2\rho_{\mathrm{air}}R_s V_0}{\eta_{\mathrm{air}}}}$$

Il est de l'ordre de $2$ avec la vitesse idéale et de $0{,}5$ avec la première vitesse mesurée. La viscosité est importante dès le début et le nombre de Reynolds décroît lors du freinage.

### Q10

#### Solution

Pour une sphère en régime de Stokes, la force de traînée est opposée à la vitesse relative à l'air. Dans l'air au repos,

$$\boxed{\vec F_{\mathrm{tr}}=-6\pi\eta_{\mathrm{air}}R_s\vec v}$$

Avec le nombre de Reynolds de Q9, c'est une approximation au début du mouvement, qui s'améliore à mesure que la spore ralentit.

### Q11

#### Solution

On pose $\tau_f=m/(6\pi\eta_{\mathrm{air}}R_s)$. On néglige la poussée d'Archimède vu la faible masse d'air déplacée. Avec l'axe $z$ orienté vers le haut, l'origine au point d'éjection et une vitesse initiale horizontale, la deuxième loi de Newton s'écrit

$$\dot{\vec v}+\frac{\vec v}{\tau_f}=-g\vec e_z$$

L'intégration des composantes donne

$$x(t)=V_0\tau_f\left(1-e^{-t/\tau_f}\right)$$

$$z(t)=-g\tau_f\left[t-\tau_f\left(1-e^{-t/\tau_f}\right)\right]$$

Le temps de freinage caractéristique est $\tau_f\simeq3\times10^{-4}\,\mathrm s$ et la longueur de freinage est $V_0\tau_f\simeq 1\,\mathrm{mm}$ avec la vitesse idéale. La vitesse horizontale tend exponentiellement vers zéro. Le rapport du poids à la traînée initiale est $g\tau_f/V_0$, de l'ordre de $10^{-3}$ avec cette vitesse. Le mouvement est donc presque rectiligne pendant le freinage. La spore finit ensuite par chuter à la vitesse limite $g\tau_f\simeq3\times10^{-3}\,\mathrm{m\,s^{-1}}$.

La figure 3 montre un trajet presque rectiligne d'environ $0{,}2\,\mathrm{mm}$ en $0{,}8\,\mathrm{ms}$, avec des espacements décroissants entre positions successives. La durée visible est de l'ordre de quelques $\tau_f$. Avec la vitesse lue en Q8, le modèle donne $V_0\tau_f\simeq0{,}2\,\mathrm{mm}$.

## Partie 3 — Catapultes électromagnétiques

### Q12

#### Solution

En approximation quasi stationnaire, pour un circuit linéaire de flux propre $\Phi=Li$, la loi de Faraday et l'énergie magnétique donnent

$$\mathcal E=-\frac{\mathrm d(Li)}{\mathrm dt}$$

$$E_B=\frac12 Li^2$$

On note $U$ la tension fournie par la source, $F_x$ la force électromagnétique projetée sur l'axe du déplacement et $v=\dot x$. La loi de maille, puis le bilan de puissance, donnent deux écritures de la puissance fournie.

$$Ui=Ri^2+i\frac{\mathrm d(Li)}{\mathrm dt}$$

$$Ui=Ri^2+\frac{\mathrm dE_B}{\mathrm dt}+F_xv$$

En soustrayant les écritures, $F_xv=i^2\dot L/2$. Comme $\dot L=(\mathrm dL/\mathrm dx)v$, la force vaut

$$\boxed{F_x=\frac12\frac{\mathrm dL}{\mathrm dx}i^2}$$

Dans le schéma de principe, $\vec e_x$ est orienté vers l'avant et $\vec e_y$ vers le haut de la page. Les symboles $\odot$ indiquent un champ sortant de la page, dans le plan médian entre les deux rails.

```text
            rail supérieur              i ←
        ────────────────────────────────┐
                  ⊙ B                   ↑ i     → F
        ────────────────────────────────┘
            rail inférieur              i →       → x
```

La règle de la main droite donne la même composante normale du champ pour les deux rails au milieu. La force de Laplace sur le conducteur transversal est orientée comme $\vec e_y\times\vec e_z$, soit selon les $x$ croissants. L'inversion du courant inverse les deux facteurs du produit vectoriel et conserve le sens de la force.

### Q13

#### Solution

Pour $x\gg l$, la région centrale comporte des sections transversales presque identiques. Le champ qu'y créent les rails à courant fixé dépend peu de la coordonnée longitudinale. Le flux par unité de longueur y est donc à peu près constant, tandis que les extrémités donnent une correction de bord. Il en résulte, en notant $L_{\mathrm b}$ cette contribution,

$$\boxed{L(x)\simeq L_{\mathrm b}+L_x x}$$

### Q14

#### Solution

On prend l'axe $x$ orienté vers la montée et la partie mobile initialement au repos. La réaction des rails ne travaille pas. À courant constant et pour $L_x$ constant, le travail de la force magnétique est $L_xi_0^2x/2$. Le travail du poids est $-(m+M)gx\sin\alpha$. Le théorème de l'énergie cinétique donne

$$\boxed{v(x)^2=\left(\frac{L_xi_0^2}{m+M}-2g\sin\alpha\right)x}$$

Le mouvement vers les $x$ croissants depuis le repos suppose une accélération positive.

### Q15

#### Solution

La donnée graphique à extraire est la pente $\Delta L/\Delta x$ sur la portion quasi affine de chaque courbe, avec les ordonnées converties en henrys. Le critère dépend de la grandeur tenue fixe. À masse totale fixée comme dans la comparaison par la seule figure 5, une pente plus grande réduit le courant requis. Si la masse du conducteur varie sensiblement entre les géométries, le critère mécanique complet compare le rapport $L_x/(m+M)$.

### Q16

#### Solution

Le ballon seul doit acquérir une énergie cinétique $Mv^2/2$, soit environ $6\times10^2\,\mathrm J$. Dans le travail nécessaire, le conducteur mobile acquiert sa propre énergie cinétique et la pesanteur ajoute le terme $(m+M)g x_{\max}\sin\alpha$. La dépendance en courant est celle établie en Q14. L'application au courant de fonctionnement reste symbolique.

### Q17

#### Solution

Sous l'hypothèse d'un courant constant, la charge transférée est

$$\boxed{Q_{\mathrm{trans}}=i_0T}$$

L'accélération est constante dans le modèle de Q14. Depuis le repos, la vitesse moyenne sur le trajet vaut $v(x_{\max})/2$ et donc $T=2x_{\max}/v(x_{\max})$. La charge suit la même estimation symbolique que le courant.

### Q18

#### Solution

On note $q(t)$ la charge restante sur l'armature initialement positive, avec $q(0)=Q_0$. Le courant est orienté dans le sens de la décharge.

$$\dot q=-i$$

$$\frac qC=Ri+\frac{\mathrm d(Li)}{\mathrm dt}$$

En éliminant $q$, on obtient l'équation suivante, dont les coefficients dépendent de la position du conducteur.

$$\boxed{\frac{\mathrm d^2(Li)}{\mathrm dt^2}+\frac{\mathrm d(Ri)}{\mathrm dt}+\frac{i}{C}=0}$$

Si l'inductance initiale est non nulle, $i(0^+)=0$ et $\dot i(0^+)=Q_0/[CL(x(0))]$. L'inégalité $L/R\ll RC$ compare le temps électrique de montée du courant, à position fixée, et le temps résistif de décharge de la capacité. La montée initiale se fait sur une durée d'ordre $L/R$ avec une charge presque inchangée. Si le déplacement est aussi négligeable sur ce temps, on peut y figer $L$ et $R$. Le condensateur se décharge ensuite sur une durée beaucoup plus longue.

### Q19

#### Solution

En phase lente, si $L\dot i$ est négligeable dans la maille, il reste une contribution de mouvement $i\dot L$.

$$\frac qC\simeq (R+\dot L)i$$

Pour obtenir le modèle de décharge $RC$ à résistance constante, on suppose de plus $|\dot L|\ll R$. Avec $\dot q=-i$ et une charge voisine de $Q_0$ à la fin de la montée, on déduit

$$\dot i+\frac{i}{RC}\simeq 0$$

$$\boxed{i(t)\simeq\frac{Q_0}{RC}e^{-t/(RC)}}$$

Cette expression concerne la phase lente. Sa valeur extrapolée à l'origine du temps représente le courant atteint au terme de la montée.

### Q20

#### Solution

Pour un groupement générique de $N_p$ branches identiques en parallèle, chacune faite de $N_s$ condensateurs identiques en série, les résistances s'ajoutent et les inverses des capacités s'ajoutent dans chaque branche. La mise en parallèle additionne les capacités des branches et divise leur résistance par $N_p$.

$$C_{\mathrm{eq}}=\frac{N_p}{N_s}C_0$$

$$R_{\mathrm{eq}}=\frac{N_s}{N_p}R_0$$

Pour des tensions équilibrées entre condensateurs, la charge maximale correspond à la tension admissible de chaque élément. Les tensions en série s'ajoutent et les charges des branches en parallèle s'ajoutent.

$$U_{\max}=N_s\Delta V_0$$

$$Q_{\max}=C_{\mathrm{eq}}U_{\max}$$

### Q21

#### Solution

Pour une source capacitive chargée à une tension $U_i$ et dont la résistance équivalente domine celle du circuit extérieur, la décharge lente de Q19 prend la forme

$$i(t)\simeq\frac{U_i}{R_{\mathrm{eq}}}\exp\!\left(-\frac{t}{R_{\mathrm{eq}}C_{\mathrm{eq}}}\right)$$

La vérification du modèle porte sur des conditions distinctes. La résistance du circuit extérieur et $|\dot L|$ doivent être petites devant $R_{\mathrm{eq}}$. Pour que le courant varie peu pendant la durée utile $T$, il faut de plus

$$\frac{L}{R_{\mathrm{eq}}}\ll T$$

$$T\ll R_{\mathrm{eq}}C_{\mathrm{eq}}$$

L'amplitude après la montée est à comparer au courant requis par le bilan mécanique. Cette vérification est donnée sous forme symbolique.

### Q22

#### Solution

Dans l'approximation adiabatique sur la durée utile $T$, l'énergie dissipée dans un conducteur échauffe sa masse $m_{\mathrm c}$ de capacité thermique massique $c_{\mathrm{Al}}$. Pour une température supposée uniforme sur cette masse et une résistance $R_{\mathrm c}$ éventuellement variable,

$$\boxed{\Delta T\simeq\frac{1}{m_{\mathrm c}c_{\mathrm{Al}}}\int_0^T R_{\mathrm c}(t)i(t)^2\,\mathrm dt}$$

Sous l'hypothèse locale d'une densité de courant uniforme $j$, la puissance Joule volumique est $j^2/\gamma_{\mathrm{Al}}$. Elle se divise par la capacité thermique volumique $\rho_{\mathrm{Al}}c_{\mathrm{Al}}$ pour donner la vitesse d'échauffement.

$$\Delta T\simeq\frac{1}{\gamma_{\mathrm{Al}}\rho_{\mathrm{Al}}c_{\mathrm{Al}}}\int_0^T j(t)^2\,\mathrm dt$$

Le résultat dépend de la durée de passage du courant en chaque point.

### Q23

#### Solution

L'énergie utile est $E_u=Mv^2/2$. L'énergie extraite de la capacité est $\Delta E_C=[Q_0^2-q(T)^2]/(2C)$. Au moment de la séparation, cette énergie se répartit entre l'énergie cinétique du projectile, celle du conducteur mobile, l'augmentation de l'énergie de pesanteur, l'énergie magnétique encore stockée et les pertes Joule. En notant $E_{\mathrm{cin,m}}$ l'énergie cinétique du conducteur et $E_J$ la dissipation totale, le bilan s'écrit

$$\Delta E_C=E_u+E_{\mathrm{cin,m}}+\Delta E_{\mathrm p}+E_B(T)+E_J$$

Le rendement rapporté à la réserve initiale vaut

$$\boxed{\eta_{\mathrm{init}}=\frac{E_u}{Q_0^2/(2C)}}$$

Le rendement rapporté à l'énergie effectivement extraite vaut $E_u/\Delta E_C$. Dans le régime $|\dot L|\ll R$ du modèle de décharge, le rapport de la puissance électromécanique à la puissance Joule vaut $\dot L/(2R)$ et reste faible. L'intérêt de la conversion électromécanique impulsionnelle réside dans la rapidité du transfert et dans la possibilité de commander l'effort par le courant.

## Bilan

La compétition entre gain d'énergie de surface et pertes visqueuses fixe la taille optimale dans le modèle de coalescence. Pour la spore, la comparaison entre poids et traînée explique la phase de freinage presque rectiligne. Dans le circuit déformable, le bilan sépare stockage magnétique, travail mécanique et dissipation. La décharge exponentielle repose sur la séparation des temps électriques et sur la petitesse de la f.é.m. de mouvement.
