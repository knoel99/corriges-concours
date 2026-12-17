# X-ENS PSI — Physique PSI 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

« La vie d’une étoile : un long fleuve tranquille ? » étudie la formation, la structure et les pulsations des étoiles. Les six parties mobilisent la mécanique des fluides, la gravitation, la thermodynamique, la diffusion et l’électromagnétisme. L’épreuve dure quatre heures, sans calculatrice. On note $\mathcal R$ la constante molaire des gaz parfaits pour la distinguer du rayon $R$.

## I. Critère de Jeans pour la formation stellaire

### Q1
#### Solution

L’équation (2) traduit la **conservation locale de la masse**. La divergence du flux massique $\rho\vec v$ donne le débit massique net sortant par unité de volume. L’équation (4) est **l’équation d’état du gaz parfait** de masse molaire $\mu$, à la température imposée $T_0$. Le coefficient $v_s^2$ est la dérivée isotherme de $P$ par rapport à $\rho$.

### Q2
#### Solution

Dans une masse $m$, les quantités de matière des constituants valent $Xm/\mu_1$ et $Ym/\mu_{\rm He}$. La masse molaire du mélange est $m$ divisé par la somme. Pour le nuage, $\mu_1=2\mu_{\rm H}$, tandis que le modèle atomique de l’étoile donne $\mu_1=\mu_{\rm H}$.

$$\mu=\left(\frac{X}{2\mu_{\rm H}}+\frac{Y}{\mu_{\rm He}}\right)^{-1}$$

$$\mu_\odot=\left(\frac{X}{\mu_{\rm H}}+\frac{Y}{\mu_{\rm He}}\right)^{-1}$$

On trouve **$\mu\simeq 2{,}31\ \mathrm{g\,mol^{-1}}$** dans le nuage et **$\mu_\odot\simeq 1{,}25\ \mathrm{g\,mol^{-1}}$** dans l’étoile. La dissociation du dihydrogène augmente le nombre de particules à masse fixée et réduit la masse molaire moyenne.

### Q3
#### Solution

Le fond homogène est pris comme état de référence. Dans la prescription de Jeans, on conserve le champ gravitationnel créé par les fluctuations. Un milieu homogène infini au repos ne satisfait pas simultanément les équations d’Euler et de Poisson au niveau du fond, puisque $P_0$ uniforme imposerait un champ nul.

Le terme convectif est d’ordre deux. Le gradient de pression au premier ordre vient de $P_1$, donc son produit par la perturbation de $1/\rho$ est d’ordre deux. Dans le flux de masse, seul $\rho_0\vec v_1$ est du premier ordre. L’équation de Poisson et l’équation d’état sont linéaires.

$$\frac{\partial\vec v_1}{\partial t}=-\frac{1}{\rho_0}\nabla P_1-\nabla\Phi_1$$

$$\frac{\partial\rho_1}{\partial t}+\rho_0\nabla\cdot\vec v_1=0$$

$$\Delta\Phi_1=4\pi G\rho_1$$

$$P_1=v_s^2\rho_1$$

### Q4
#### Solution

Les gradients de $P_1$ et de $\Phi_1$ sont selon $\vec e_x$, puisque les grandeurs ne dépendent spatialement que de $x$. La composante transverse de l’équation d’Euler impose $j\omega\widehat{\vec v}_{\perp}=\vec 0$. Pour un mode de pulsation non nulle, on obtient

$$\boxed{\vec v_1(x,t)=\hat v\,\mathrm e^{j(\omega t-kx)}\vec e_x}$$

Le mode de compression est **longitudinal**. Les composantes transverses éventuelles sont stationnaires et découplées.

### Q5
#### Solution

Sur le facteur exponentiel, les opérateurs $\partial_t$ et $\partial_x$ agissent respectivement comme $j\omega$ et $-jk$. Pour les amplitudes complexes, le système devient

$$j\omega\hat v=jk\left(\frac{\hat P}{\rho_0}+\hat\Phi\right)$$

$$j\omega\hat\rho=jk\rho_0\hat v$$

$$-k^2\hat\Phi=4\pi G\hat\rho$$

$$\hat P=v_s^2\hat\rho$$

### Q6
#### Solution

On multiplie l’équation de masse par $\omega$, puis on y remplace $\omega\hat v$ par son expression dans l’équation d’Euler.

$$\omega^2\hat\rho=k^2\hat P+\rho_0 k^2\hat\Phi$$

En utilisant Poisson et l’équation d’état, un mode de compression non nul vérifie

$$\boxed{\omega^2=v_s^2 k^2-4\pi G\rho_0}$$

### Q7
#### Solution

Si $v_s^2k^2<4\pi G\rho_0$, on pose $s=\sqrt{4\pi G\rho_0-v_s^2k^2}$. La racine $\omega=-js$ donne une amplitude temporelle proportionnelle à $\mathrm e^{st}$. En utilisant $\lambda=2\pi/|k|$, le critère de croissance exponentielle devient

$$\boxed{\lambda>\lambda_J}$$

$$\boxed{\lambda_J=\sqrt{\frac{\pi v_s^2}{G\rho_0}}}$$

### Q8
#### Solution

On suppose que le nuage initial a une masse de l’ordre de $M_\odot$ et qu’au seuil sa taille $L$ est comparable à $\lambda_J$. En écrivant son volume à l’ordre de grandeur $L^3$, on élimine $\rho_0$ par $\rho_0\sim M_\odot/L^3$.

$$v_s^2=\frac{\mathcal R T_0}{\mu}$$

$$\boxed{L\sim\frac{GM_\odot}{\pi v_s^2}}$$

Le carré de la vitesse du son vaut environ $3{,}6\times10^4\ \mathrm{m^2\,s^{-2}}$ et l’on trouve **$L\sim 1{,}2\times10^{15}\ \mathrm m$**. Cette taille correspond à environ $8\times10^3\ \mathrm{UA}$, soit $0{,}12$ année-lumière et environ 80 fois la taille actuelle du système solaire. Si l’on prend un nuage sphérique de diamètre $L$ et impose $L=\lambda_J$, le coefficient $1/\pi$ devient $6/\pi^2$. Le résultat reste de l’ordre de $10^{15}\ \mathrm m$.

## II. Équilibre hydrostatique

### Q9
#### Solution

Le gradient caractéristique $P_C/R$ équilibre une force volumique de l’ordre de $\rho GM/R^2$. Comme $\rho$ est d’ordre $M/R^3$, avec une pression externe négligeable, on obtient

$$\boxed{P_C\sim\frac{GM^2}{R^4}}$$

Pour le Soleil, cette échelle de pression vaut **$1{,}1\times10^{15}\ \mathrm{Pa}$**.

### Q10
#### Solution

Dans la sphère homogène, $P_C=\rho\mathcal R T_C/\mu$. En reprenant la balance de Q9 sous la forme $P_C/\rho\sim GM/R$, la masse volumique s’élimine.

$$\boxed{T_C\sim\frac{\mu GM}{\mathcal R R}}$$

Pour le Soleil, la masse molaire de Q2 donne une estimation de **$3\times10^7\ \mathrm K$**.

### Q11
#### Solution

Les forces de Coulomb et de Newton sont centrales et en $1/r^2$. Les champs obéissent à la superposition et dérivent de potentiels. La correspondance formelle est $q\mapsto m$ et $1/(4\pi\varepsilon_0)\mapsto -G$, le signe moins traduisant l’attraction des masses positives. À partir du flux électrostatique $Q_{\rm int}/\varepsilon_0$, le flux gravitationnel à travers une surface fermée $S$ orientée vers l’extérieur devient

$$\boxed{\oiint_S\vec G\cdot\mathrm d\vec S=-4\pi G M_{\rm int}}$$

### Q12
#### Solution

La symétrie sphérique impose un champ radial de composante constante sur la sphère de rayon $r$. Son flux vaut $4\pi r^2 G(r)$ et sa masse intérieure vaut $m(r)$.

$$\boxed{\vec G(r)=-\frac{Gm(r)}{r^2}\vec e_r}$$

### Q13
#### Solution

Sur un petit volume $\mathrm dV$, la différence des forces de pression sur les faces opposées donne, en sommant les trois directions, une résultante $-\nabla P\,\mathrm dV$. Le poids est $\rho\vec G\,\mathrm dV$. À l’équilibre leur somme est nulle, d’où

$$\boxed{\nabla P=\rho\vec G}$$

### Q14
#### Solution

La pression dépend seulement de $r$. La projection radiale de l’équilibre donne

$$\frac{\mathrm dP}{\mathrm dr}=\rho(r)G(r)$$

$$\boxed{\frac{\mathrm dP}{\mathrm dr}=-\frac{G\rho(r)m(r)}{r^2}}$$

La pression décroît vers la périphérie.

### Q15
#### Solution

La pression est continue avec celle du milieu extérieur à la surface d’une étoile entourée d’un milieu très dilué. La pression extérieure est négligeable devant la pression intérieure, d’où **$P(R)\simeq 0$**.

### Q16
#### Solution

Pour la sphère homogène, la masse intérieure est $m(r)=4\pi\rho r^3/3$. En intégrant Q14 depuis la surface, on obtient

$$P(r)=\frac{2\pi}{3}G\rho^2(R^2-r^2)$$

En remplaçant $\rho$ par $3M/(4\pi R^3)$ et en appliquant l’équation d’état au centre,

$$\boxed{P_C=\frac{3GM^2}{8\pi R^4}}$$

$$\boxed{T_C=\frac{GM\mu}{2\mathcal R R}}$$

Pour le Soleil, on trouve **$P_C\simeq 1{,}3\times10^{14}\ \mathrm{Pa}$** et **$T_C\simeq 1{,}4\times10^7\ \mathrm K$**.

### Q17
#### Solution

Le centre correspond à l’extrémité de forte pression du tracé du PDF. On y lit environ $(2\text{ à }3)\times10^{16}\ \mathrm{Pa}$ et $1{,}5\times10^7\ \mathrm K$. Les températures de Q10 et Q16 sont **du bon ordre de grandeur**. La pression numérique dépasse d’environ un facteur 20 l’estimation de Q9 et d’environ un facteur 200 le résultat de Q16. La concentration de la matière dans les régions centrales augmente la pression requise pour équilibrer la gravité. De plus, à densité et composition constantes, le modèle de gaz parfait donnerait $T\propto P$, ce que la courbe numérique de température en fonction de la pression totale ne suit pas sur tout le profil.

## III. Une capacité thermique négative : est-ce possible ?

### Q18
#### Solution

La gravitation fournit l’accélération centripète. Avec l’origine de l’énergie potentielle à l’infini, on obtient successivement

$$\frac{mv^2}{r}=\frac{GMm}{r^2}$$

$$\boxed{v=\sqrt{\frac{GM}{r}}}$$

$$E_{\rm p}=-\frac{GMm}{r}$$

$$\boxed{E_{\rm m}=-\frac{GMm}{2r}}$$

### Q19
#### Solution

L’énergie cinétique vaut $GMm/(2r)$ d’après Q18. On en déduit

$$\boxed{2E_{\rm c}+E_{\rm p}=0}$$

L’énergie potentielle est négative et son module est deux fois l’énergie cinétique.

### Q20
#### Solution

La dissipation lente fait évoluer le satellite le long d’une suite d’orbites presque circulaires. D’après Q18, $E_{\rm m}$ diminue quand $r$ diminue. **Le rayon orbital diminue et la vitesse orbitale augmente**, puisque celle-ci varie comme $r^{-1/2}$.

### Q21
#### Solution

Sur la suite d’orbites circulaires, $E_{\rm m}=-E_{\rm c}$. Le satellite gagne en énergie cinétique en perdant de l’énergie totale. Dans un gaz de composition fixée, l’énergie cinétique microscopique croît avec la température. Cette évolution orbitale illustre ainsi **l’échauffement d’un système lié par la gravitation qui perd de l’énergie**.

### Q22
#### Solution

On construit l’étoile par ajout de coquilles depuis l’infini. À la distance $r$, la masse intérieure déjà assemblée crée le potentiel $-Gm(r)/r$. En multipliant ce potentiel par $\mathrm dm$, on compte une seule fois l’interaction de chaque paire de coquilles. L’autoénergie de la coquille élémentaire est du second ordre en $\mathrm dm$.

$$\boxed{E_g=-\int_0^M\frac{Gm}{r(m)}\,\mathrm dm}$$

### Q23
#### Solution

Un gaz parfait monoatomique possède trois degrés de liberté de translation. Son énergie interne molaire vaut $3\mathcal R T/2$. En utilisant l’équation d’état,

$$\boxed{u=\frac{3\mathcal R T}{2\mu}}$$

$$\boxed{u=\frac{3P}{2\rho}}$$

Aux températures stellaires, les molécules sont dissociées. Les atomes, ou les ions et électrons libres en cas d’ionisation, sont traités comme particules ponctuelles, à composition fixée dans ce modèle.

### Q24
#### Solution

Avec $\mathrm dm=4\pi r^2\rho\,\mathrm dr$, la loi hydrostatique permet de remplacer le terme de gravitation par un gradient de pression.

$$E_g=4\pi\int_0^R r^3\frac{\mathrm dP}{\mathrm dr}\,\mathrm dr$$

Une intégration par parties, avec une pression finie au centre, donne

$$E_g=4\pi R^3P(R)-3\int P\,\mathrm dV$$

Or $U=(3/2)\int P\,\mathrm dV$ d’après Q23. La pression de surface étant négligeable,

$$\boxed{E_g+2U=0}$$

On trouve **$\zeta=2$**.

### Q25
#### Solution

Pour une luminosité sortante $L>0$, le bilan radiatif s’écrit

$$\frac{\mathrm dE_{\rm tot}}{\mathrm dt}=-L$$

Le viriel impose $E_{\rm tot}=-U$. Pour une masse et une masse molaire constantes, si $\langle T\rangle_m$ désigne la température moyenne pondérée par la masse,

$$\boxed{\frac{\mathrm dE_{\rm tot}}{\mathrm d\langle T\rangle_m}=-\frac{3M\mathcal R}{2\mu}}$$

**L’étoile se réchauffe en rayonnant.** Son énergie de gravitation devient plus négative. Si le profil de densité conserve approximativement sa forme au cours de l’évolution, $E_g=-\alpha GM^2/R$ avec $\alpha>0$ approximativement constant. **L’étoile se contracte** dans ce modèle.

### Q26
#### Solution

Le bilan net est donné par $P_{\rm nucl}-L$. Si les pertes dominent, l’étoile se contracte et s’échauffe. Le taux des réactions de fusion augmente fortement avec la température centrale, ce qui élève $P_{\rm nucl}$. Si la production excède les pertes, l’énergie totale augmente, l’étoile se détend et se refroidit, ce qui réduit la production. Ces effets constituent une **rétroaction stabilisatrice** autour de l’équilibre thermique lorsque la réponse de la production domine celle des pertes.

### Q27
#### Solution

L’échelle de la température centrale varie comme $M/R$. Sur la séquence principale, le rayon augmente en général moins vite que la masse sur le domaine considéré. Les étoiles plus massives ont donc un cœur plus chaud et une production d’énergie par unité de masse plus élevée, du fait de la sensibilité des réactions à la température. À fraction de masse consommable et énergie libérée par kilogramme de combustible comparables, l’énergie disponible est proportionnelle à $M$ et le temps de consommation à $M/L$. **Quand $L/M$ augmente, la durée de combustion diminue.**

## IV. Production et transport de l’énergie

### Q28
#### Solution

Avec la densité moyenne $\bar\rho=3M_\odot/(4\pi R_\odot^3)$, on obtient $\bar\rho\simeq 1{,}4\times10^3\ \mathrm{kg\,m^{-3}}$. L’opacité donnée vaut $0{,}10\ \mathrm{m^2\,kg^{-1}}$ en unités SI.

$$\ell=\frac{4\pi R_\odot^3}{3\kappa M_\odot}$$

$$\boxed{\ell\simeq 7{,}2\times10^{-3}\ \mathrm m}$$

### Q29
#### Solution

Sur le graphe logarithmique du PDF, on lit environ $10^4$ pas pour $R/\ell=10^2$ et $10^6$ pas pour $R/\ell=10^3$. Le nombre moyen de pas suit donc une loi de pente deux. Dans une marche de pas isotropes indépendants, les produits croisés des déplacements ont une moyenne nulle. Après $N$ pas, le déplacement quadratique moyen vaut $N\ell^2$, d’où une distance de l’ordre de $R$ après un nombre de pas de l’ordre de $(R/\ell)^2$.

Le rapport solaire $R_\odot/\ell\simeq 9{,}7\times10^{10}$ est très au-delà des points du diagramme. En extrapolant la loi,

$$\boxed{\langle N\rangle\simeq 9{,}5\times10^{21}\ \text{pas}}$$

### Q30
#### Solution

Chaque trajet libre dure $\ell/c$. Dans l’hypothèse d’une réémission instantanée, le temps moyen de transport s’écrit

$$t_{\rm vol}\simeq\frac{R_\odot^2}{c\ell}$$

$$\boxed{t_{\rm vol}\simeq 72\ \text{siècles}}$$

La traversée directe durerait environ $2{,}3\ \mathrm s$. La durée calculée concerne le transport de l’énergie à travers une succession d’absorptions et d’émissions.

### Q31
#### Solution

Le temps de vol par pas vaut environ $2{,}4\times10^{-11}\ \mathrm s$. Le délai $\tau=10^{-9}\ \mathrm s$ est environ 42 fois plus long. Pour $N$ pas, le modèle compte $N-1$ absorptions entre le départ et la sortie. Le délai d’absorption-réémission **domine donc le temps total**.

$$t_{\rm total}\simeq\langle N\rangle\left(\tau+\frac{\ell}{c}\right)$$

$$\boxed{t_{\rm total}\simeq 3{,}1\times10^5\ \text{ans}}$$

## V. Étoiles variables : relation période–masse volumique

### Q32
#### Solution

Pour un gaz parfait monoatomique, $C_{V,m}=3\mathcal R/2$. La relation de Mayer donne $C_{P,m}=5\mathcal R/2$.

$$\boxed{\gamma=\frac53}$$

### Q33
#### Solution

L’équation provient de la projection radiale d’Euler appliquée à une coquille que l’on suit au cours du mouvement. Son accélération est la dérivée seconde de $r(r_0,t)$ à $r_0$ fixé. Les forces massiques sont celles du gradient de pression et de la gravitation due à la masse intérieure $m$.

$$\frac{\partial^2r}{\partial t^2}+\frac1\rho\frac{\partial P}{\partial r}=-\frac{Gm}{r^2}$$

La dérivée de pression est prise par rapport au rayon instantané. En fonction du rayon d’équilibre $r_0$,

$$\boxed{\frac{\partial P}{\partial r}=\frac{\partial P/\partial r_0}{\partial r/\partial r_0}}$$

Le dénominateur manque dans l’équation (5) imprimée. Il vaut un à l’équilibre, mais sa variation intervient dans la linéarisation qui conduit à (7).

### Q34
#### Solution

En dérivant (6) par rapport à $r_0$ à temps fixé, on exprime la conservation de la masse de chaque coquille élémentaire.

$$r^2\rho\frac{\partial r}{\partial r_0}=r_0^2\rho_0$$

Les perturbations relatives des trois facteurs sont $2\varepsilon_r$, $\varepsilon_\rho$ et $\varepsilon_r+r_0\partial_{r_0}\varepsilon_r$. Au premier ordre, leur somme est nulle.

$$\boxed{r_0\frac{\partial\varepsilon_r}{\partial r_0}+3\varepsilon_r+\varepsilon_\rho=0}$$

### Q35
#### Solution

La loi de Laplace pour une transformation adiabatique quasistatique d’une coquille impose que $P\rho^{-\gamma}$ reste constant. Sa variation relative au premier ordre vaut $\varepsilon_P-\gamma\varepsilon_\rho$, d’où

$$\boxed{\varepsilon_P=\gamma\varepsilon_\rho}$$

### Q36
#### Solution

**Toutes les coquilles se contractent et se dilatent en phase.** Le déplacement absolu est proportionnel au rayon d’équilibre. Le centre reste fixe, et chaque profil de rayons se déduit du profil d’équilibre par une même homothétie à un instant donné. Le mode n’a pas de nœud intérieur.

### Q37
#### Solution

Pour $\varepsilon_r$ constant, les deux dérivées de (7) s’annulent. Pour un déplacement non nul et $0<\xi<1$, le terme restant impose **$A=0$**.

### Q38
#### Solution

On annule l’expression de $A$. Pour un mode oscillant, il faut $\gamma>4/3$.

$$\boxed{\omega_0^2=\frac{4\pi G\rho_0}{3}(3\gamma-4)}$$

Avec $\gamma=5/3$ et $\rho_0=3M_\odot/(4\pi R_\odot^3)$, la période solaire du modèle homogène s’écrit

$$T_0=2\pi\sqrt{\frac{R_\odot^3}{GM_\odot}}$$

$$\boxed{T_0\simeq 1{,}0\times10^4\ \mathrm s}$$

Cela représente environ **$2{,}8\ \mathrm h$**.

### Q39
#### Solution

Pour des étoiles décrites par le même $\gamma$, la période fondamentale ne dépend que de la masse volumique moyenne dans ce modèle.

$$\boxed{T_0\propto\bar\rho^{-1/2}}$$

Les étoiles de plus faible masse volumique moyenne ont des périodes plus longues.

### Q40
#### Solution

Le mode donné a $A=14$. En soustrayant la relation de Q38 de celle de ce mode, on trouve

$$\omega_1^2-\omega_0^2=\frac{28\pi G\rho_0\gamma}{3}$$

$$\frac{\omega_1}{\omega_0}=\sqrt{1+\frac{7\gamma}{3\gamma-4}}$$

Pour $\gamma=5/3$, le rapport vaut $\sqrt{38/3}$. **Ce mode oscille environ 3,6 fois plus vite que le fondamental.**

### Q41
#### Solution

Dans la phase de faibles oscillations de la simulation, le rayon photosphérique vaut environ $1{,}4\times10^3 R_\odot$. Avec $M_*=21M_\odot$, le rapport des masses volumiques moyennes vaut environ $7{,}7\times10^{-9}$, d’après

$$\frac{\bar\rho_*}{\bar\rho_\odot}=\frac{M_*}{M_\odot}\left(\frac{R_\odot}{R_*}\right)^3$$

La relation de Q39 donne

$$T_*=T_{0,\odot}\sqrt{\frac{\bar\rho_\odot}{\bar\rho_*}}$$

On prévoit **$T_*\simeq 3{,}6\ \text{ans}$**. Le pic spectral autour de $0{,}26\ \mathrm{an^{-1}}$ correspond à une période d’environ $3{,}8\ \text{ans}$, compatible avec la prédiction du modèle.

### Q42
#### Solution

La figure montre une forte croissance de l’amplitude. En fin de simulation, le rayon passe d’environ $2\,500R_\odot$ à $500R_\odot$ en quelques années. Les variations deviennent comparables au rayon moyen. Cette ampleur motive le qualificatif **cataclysmique** dans le contexte du sujet et signale la sortie du régime des petites perturbations.

### Q43
#### Solution

En prenant les logarithmes décimaux de la loi de Q39, pour des unités fixées,

$$\log_{10}\bar\rho=-2\log_{10}T_0+\mathrm{constante}$$

La droite tracée sur le diagramme de Payne passe approximativement par $(0;-2{,}2)$ et $(2;-6{,}2)$. Sa pente est donc voisine de $-2$. **La tendance est conforme à la loi d’échelle**, avec une dispersion des points autour de la droite.

### Q44
#### Solution

Une unité de période plausible est le **jour**, ce qui couvre sur la figure des périodes d’une fraction de jour à plusieurs centaines de jours. Pour $T_0=1\ \text{jour}$, la relation de Q38 avec $\gamma=5/3$ donne

$$\bar\rho=\frac{3\pi}{GT_0^2}$$

soit environ $19\ \mathrm{kg\,m^{-3}}$ ou $1{,}9\times10^{-2}\ \mathrm{g\,cm^{-3}}$. L’ordonnée de la droite à l’abscisse zéro est proche de $-2{,}2$, ce qui rend **le gramme par centimètre cube** plausible à l’ordre de grandeur. La pente est indépendante du choix des unités.

## VI. Origine de l’oscillation, mécanisme κ

### Q45
#### Solution

Dans le plasma, $\rho_{\rm el}$ et $\vec J$ désignent la densité de charge et la densité de courant. Les équations de Maxwell en unités SI sont

$$\nabla\cdot\vec E=\frac{\rho_{\rm el}}{\varepsilon_0}$$

$$\nabla\cdot\vec B=0$$

$$\nabla\times\vec E=-\frac{\partial\vec B}{\partial t}$$

$$\nabla\times\vec B=\mu_0\vec J+\frac1{c^2}\frac{\partial\vec E}{\partial t}$$

On considère un plasma homogène, sans champ magnétique statique et sans collisions. Dans l’approximation du plasma froid, on néglige le gradient de pression électronique dans le mouvement des électrons. Le milieu est électriquement neutre au repos. Les ions, beaucoup plus lourds, sont pris fixes. Les électrons ont des vitesses perturbées non relativistes et la force magnétique liée à l’onde est du second ordre. Pour une perturbation transverse sans fluctuation de charge, $\nabla\cdot\vec E=0$.

### Q46
#### Solution

L’équation du mouvement des électrons et la définition du courant donnent

$$m_e\frac{\partial\vec v_e}{\partial t}=-e\vec E$$

$$\vec J=-ne\vec v_e$$

$$\frac{\partial\vec J}{\partial t}=\frac{ne^2}{m_e}\vec E$$

En prenant le rotationnel de Maxwell–Faraday, puis en substituant Maxwell–Ampère, on obtient, puisque le champ est transverse,

$$\Delta\vec E-\frac1{c^2}\frac{\partial^2\vec E}{\partial t^2}=\mu_0\frac{\partial\vec J}{\partial t}$$

$$\boxed{\frac{\partial^2\vec E}{\partial t^2}-c^2\Delta\vec E+\omega_p^2\vec E=0}$$

On a utilisé $\omega_p^2=ne^2/(m_e\varepsilon_0)$.

### Q47
#### Solution

Pour une onde plane harmonique à pulsation réelle positive, l’équation de Q46 donne

$$k^2=\frac{\omega^2-\omega_p^2}{c^2}$$

**La propagation a lieu pour $\omega>\omega_p$**, avec un nombre d’onde réel non nul. Au seuil, $k=0$. En dessous, $k$ est imaginaire et le champ est évanescent avec une longueur de décroissance

$$\delta=\frac{c}{\sqrt{\omega_p^2-\omega^2}}$$

### Q48
#### Solution

Dans la zone à hélium, l’ionisation fournit des électrons libres. À densité de noyaux fixée, passer de l’hélium simplement ionisé à l’hélium doublement ionisé multiplie $n$ par deux et $\omega_p$ par $\sqrt{2}$. En ionisation partielle, $n$ croît avec la fraction d’ions doublement ionisés. **La gamme de fréquences sous le seuil de propagation s’étend.** Les électrons libres peuvent aussi diffuser le rayonnement. Le seuil du plasma froid illustre un effet de l’ionisation sur la transmission. Une opacité radiative effective de la matière stellaire demande aussi les processus microscopiques d’absorption et de diffusion.

### Q49
#### Solution

Sous le seuil, le champ décroît dans la zone opaque. Une interface idéale avec un plasma semi-infini sans collisions réfléchit le rayonnement incident, avec un champ évanescent et sans flux moyen transmis en profondeur. Dans la matière réelle, la dissipation peut absorber une partie de l’énergie. Si la couche reçoit de l’énergie de l’intérieur et que son flux sortant est réduit, elle accumule de l’énergie interne, ce qui peut élever sa température et sa pression. **Une fraction de l’énergie retenue peut servir à l’ionisation.**

### Q50
#### Solution

Lors de la compression et du réchauffement d’une zone d’ionisation partielle, la densité d’électrons libres et l’opacité peuvent augmenter. L’évacuation du rayonnement est alors freinée. Si l’énergie retenue maintient une surpression pendant la détente, la coquille fournit plus de travail en se dilatant qu’elle n’en reçoit pendant la compression. Pendant la détente, la diminution d’opacité facilite l’évacuation de l’énergie, ce qui rétablit la possibilité d’un nouveau cycle.

$$\oint P\,\mathrm dV>0$$

Le mécanisme peut ainsi **entretenir un mode propre si l’apport compense ses pertes**, ou faire croître son amplitude si l’apport est supérieur. La proximité d’une pulsation propre favorise la réponse de l’étoile. Le déphasage et le bilan de travail déterminent la croissance.

## Bilan

Le seuil de Jeans oppose pression et autogravitation. Dans une étoile formée, la loi hydrostatique et le viriel relient gravitation, pression et énergie interne. Une étoile peut se réchauffer en perdant de l’énergie selon le modèle de contraction quasi statique. La marche aléatoire explique les longs temps de transport radiatif. La masse volumique moyenne fixe l’échelle de la période des oscillations radiales, et la modulation du flux par une zone d’ionisation partielle peut leur fournir de l’énergie.
