# X PC — Physique A 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Ce sujet de quatre heures sans calculatrice propose trois problèmes indépendants sur le stockage d'énergie et sa conversion rapide en mouvement.

- **Q1 à Q6** étudient l'éjection d'une goutte. Un premier bilan énergétique néglige la viscosité, puis un raisonnement en loi d'échelle modélise la dissipation et permet de chercher un optimum.
- **Q7 à Q11** appliquent un bilan capillaire à l'éjection d'une spore. Le mouvement dans l'air se traite ensuite avec la deuxième loi de Newton et une approximation de traînée linéaire.
- **Q12 à Q23** relient l'induction, le travail mécanique, la décharge d'une capacité et le chauffage Joule. La difficulté est de savoir quels termes conserver lorsque le circuit se déforme.

Les premières questions de chaque partie peuvent être abordées séparément. Pour Q6 et Q11, gardez du temps pour distinguer la prédiction du modèle de la mesure. Dans la dernière partie, posez les conventions de tension et de courant à Q12 et reprenez-les pour Q18. Conservez les valeurs intermédiaires jusqu'au résultat final pour respecter la consigne d'un chiffre significatif.

Pour travailler une question, cherchez d'abord seul. Dépliez une indication si vous êtes bloqué, puis reprenez le calcul avant d'ouvrir la solution.

## Partie 1 — Catapultes capillaires

La coalescence libère de l'énergie parce qu'une sphère unique a une aire plus petite que deux sphères de même volume total. Dans le modèle de l'énoncé, l'énergie à tension de surface constante est $E_s=\gamma A$. La tension de surface s'exprime en $\mathrm{N\,m^{-1}}$, une unité équivalente à $\mathrm{J\,m^{-2}}$.

**Rappel de cours.** Une loi d'échelle indique comment une grandeur change lorsque la taille ou les paramètres varient. Pour une goutte, la masse varie comme le cube du rayon et l'énergie de surface comme son carré. On garde les facteurs géométriques dans un bilan numérique et on les omet dans une estimation d'échelle telle que Q4 ou Q5.

### Q1

> [!INDICATION]
> Écrivez la conservation de la quantité de liquide avant de comparer les aires des interfaces.

#### Solution

La conservation du volume liquide impose $R'=2^{1/3}R$ pour le rayon final. En assimilant les gouttes à des sphères, l'énergie de surface après coalescence diminuée de celle des deux gouttes initiales vaut

$$\boxed{\delta E_s=4\pi\gamma R^2\left(2^{2/3}-2\right)}$$

Cette variation est négative.

**Aire et volume.** Le volume final vérifie $4\pi R'^3/3=2(4\pi R^3/3)$. L'aire finale est donc multipliée par $2^{2/3}$ par rapport à celle d'une goutte initiale, tandis que l'aire de départ est doublée. Le signe de $\delta E_s$ se déduit déjà de $2^{2/3}<2$.

> [!PIEGE]
> Distinguez la variation d'énergie du système, qui est négative, de l'énergie libérée, qui est positive.

### Q2

> [!INDICATION]
> Identifiez la masse qui acquiert la vitesse et l'énergie disponible d'après Q1.

> [!INDICATION]
> Écrivez la conservation de l'énergie entre l'état initial au repos et le départ de la goutte. Négligez la variation d'altitude pendant la coalescence.

#### Solution

La masse finale vaut $m_d=8\pi\rho R^3/3$. En négligeant le travail du poids durant la coalescence, le modèle sans dissipation attribue toute l'énergie libérée à la translation verticale. Ainsi, $m_dV_0^2/2=-\delta E_s$ et

$$\boxed{V_0=\sqrt{\frac{3\left(2-2^{2/3}\right)\gamma}{\rho R}}}$$

Pour l'eau et $R=1\,\mathrm{mm}$, on trouve $V_0\simeq 0{,}3\,\mathrm{m\,s^{-1}}$.

La masse est celle des deux gouttes réunies. En remplaçant la tension de surface par $0{,}07\,\mathrm{N\,m^{-1}}$ et le rayon par $10^{-3}\,\mathrm m$, on a $\gamma/(\rho R)=0{,}07\,\mathrm{m^2\,s^{-2}}$. On multiplie cette grandeur par $3(2-2^{2/3})$ avant de prendre la racine. Le modèle affecte à la translation la totalité de l'énergie disponible, alors que des mouvements internes peuvent aussi en recevoir.

### Q3

> [!INDICATION]
> Utilisez la conservation de l'énergie mécanique après le départ. Quel est l'état du mouvement à l'apogée ?

#### Solution

Après le décollage, le poids convertit l'énergie cinétique initiale en énergie potentielle de pesanteur. À l'apogée, la vitesse est nulle. La hauteur au-dessus du point de lancement vérifie

$$\boxed{h=\frac{V_0^2}{2g}}$$

Avec les données de Q2, $h\simeq 4\,\mathrm{mm}$.

Pour le calcul de $h$, on reprend l'expression de $V_0^2$ de Q2 avant d'arrondir et on la divise par $2g$. La méthode énergétique donne directement l'altitude maximale. L'équation horaire $z(t)=V_0t-gt^2/2$ aboutit au même résultat en cherchant l'instant où la dérivée de $z$ s'annule.

### Q4

> [!INDICATION]
> Cherchez une vitesse interne à partir de la taille de la goutte et du temps de déformation.

> [!INDICATION]
> Estimez séparément la masse mise en mouvement et l'aire d'interface. Ces deux grandeurs ont des dépendances différentes en $R$.

#### Solution

Le mouvement interne déplace le liquide d'une distance de l'ordre de $R$ en un temps $\tau$. Son énergie cinétique est donc de l'ordre de $\rho R^3(R/\tau)^2$. On la compare à l'énergie de surface, de l'ordre de $\gamma R^2$, ce qui donne

$$\boxed{\tau\sim\sqrt{\frac{\rho R^3}{\gamma}}}$$

Pour un rayon de l'ordre du millimètre, $\tau\sim 4\,\mathrm{ms}$.

**Construction de l'échelle.** La durée de déformation concerne l'écoulement à l'intérieur de la goutte. À cette échelle, le choix du rayon initial ou final ne change le résultat que par un facteur numérique. On obtient la durée en isolant $\tau$ dans l'équation d'ordre de grandeur

$$\rho R^3\frac{R^2}{\tau^2}\sim\gamma R^2$$

Une goutte plus grande a davantage de liquide à déplacer et se déforme plus lentement à $\gamma$ et $\rho$ fixées.

### Q5

> [!INDICATION]
> Interprétez un gradient de vitesse comme une variation de vitesse divisée par une longueur.

> [!INDICATION]
> Identifiez ensuite le volume et la durée sur lesquels il faut intégrer la puissance volumique.

#### Solution

La vitesse interne est de l'ordre de $R/\tau$ et varie sur la distance $R$. Chaque gradient de vitesse est donc d'ordre $1/\tau$. On estime l'énergie dissipée en multipliant la puissance volumique $\eta/\tau^2$ par le volume $R^3$ et la durée $\tau$.

$$E_{\mathrm{visc}}\sim\frac{\eta R^3}{\tau}$$

$$\boxed{E_{\mathrm{visc}}\sim\eta\sqrt{\frac{\gamma R^3}{\rho}}}$$

Le nombre de termes de la somme sur les directions et composantes ne dépend pas de $R$. L'estimation garde donc une seule contribution représentative. On peut vérifier les unités sur $\eta R^3/\tau$. Le produit d'un pascal-seconde par un volume, divisé par une seconde, est bien une énergie.

### Q6

> [!INDICATION]
> Réexprimez le gain d'énergie de surface et la masse avec le même rayon que dans le terme dissipatif.

> [!INDICATION]
> Déterminez d'abord quand le bilan permet une éjection. Étudiez ensuite les variations du carré de la vitesse sur ce domaine.

> [!INDICATION]
> Repérez la grandeur portée en abscisse sur la figure avant de comparer la position des maxima.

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

Pour vérifier le coefficient de $1/R'$, on peut annuler $\eta$ puis remettre $R'=2^{1/3}R$. On retrouve le carré de la vitesse de Q2. La dérivation du carré de la vitesse donne

$$\frac{\mathrm d(V^2)}{\mathrm dR'}=R'^{-5/2}\left(\frac{3B}{2}-A\sqrt{R'}\right)$$

Au maximum, le terme visqueux soustrait vaut les deux tiers du terme capillaire. Aux grands rayons, la dissipation devient relativement moins importante, mais le terme capillaire par unité de masse décroît lui-même.

> [!METHODE]
> Testez les deux extrémités avant d'interpréter l'optimum. Au voisinage du seuil, le bilan laisse très peu d'énergie cinétique. Pour les grandes gouttes, la vitesse tend vers zéro comme $R'^{-1/2}$. La figure 2 permet ensuite de confronter séparément la position du maximum, sa valeur et le seuil.

## Partie 2 — Application à l'éjection des spores de champignons

Il faut cette fois comparer deux phases. La goutte fournit de l'énergie lors du départ de la spore, puis l'air dissipe l'énergie cinétique après l'éjection.

**Rappel de cours.** Le nombre de Reynolds compare les ordres de grandeur des effets inertiels et visqueux dans un fluide. On doit annoncer la longueur et la vitesse caractéristiques. Dans la limite de Stokes, la force sur une sphère dépend linéairement de sa vitesse relative au fluide. Dans une équation de mouvement avec une force $-k\vec v$, le temps d'amortissement en l'absence d'autre force est $m/k$.

### Q7

> [!INDICATION]
> Comparez les interfaces en contact avec l'air. La spore reste entièrement mouillée après l'étalement.

> [!INDICATION]
> Pour estimer l'effet de l'épaississement, répartissez le volume de la goutte sur toute la surface de la spore.

#### Solution

Le rayon de la goutte vaut $R_g=R_s/2$. Au premier ordre du modèle de film mince, l'interface du film garde l'aire de la spore et la goutte perd son interface sphérique.

$$\boxed{\delta A\simeq-4\pi R_g^2}$$

$$\boxed{\delta E_s\simeq-4\pi\gamma R_g^2}$$

On obtient $\delta A\simeq-5\times10^{-11}\,\mathrm{m^2}$ et $\delta E_s\simeq-4\times10^{-12}\,\mathrm J$. La goutte ajoute au film une épaisseur d'ordre $R_g^3/(3R_s^2)$, soit $0{,}2\,\mathrm{\mu m}$. L'augmentation d'aire correspondante réduit d'environ un tiers l'aire perdue dans cette estimation.

Si l'on affine le modèle, on appelle $r$ le rayon extérieur du film final et on néglige l'épaisseur initiale devant $R_s$. La conservation du volume impose

$$r^3=R_s^3+R_g^3$$

L'aire supplémentaire du film est $4\pi(r^2-R_s^2)$, positive. Elle est d'ordre $8\pi R_s(r-R_s)$. Comparée à l'aire disparue de la goutte, sa valeur relative est au premier ordre $2R_g/(3R_s)$. C'est une correction appréciable sur le coefficient lorsque $R_g=R_s/2$.

### Q8

> [!INDICATION]
> Réutilisez le bilan capillaire de Q7 après avoir converti la masse de la spore en kilogrammes.

> [!INDICATION]
> Sur la surimpression, repérez la barre d'échelle et mesurez le premier déplacement entre deux marques consécutives.

#### Solution

Avec $m=4\times10^{-13}\,\mathrm{kg}$ et en négligeant la masse d'eau entraînée, l'égalité entre énergie libérée et énergie cinétique donne

$$\boxed{V_0\simeq \sqrt{\frac{8\pi\gamma R_g^2}{m}}}$$

On trouve $V_0\simeq4\,\mathrm{m\,s^{-1}}$. Sur la surimpression de la figure 3, le premier déplacement vaut environ $8\times10^{-5}\,\mathrm m$ pour $100\,\mathrm{\mu s}$, soit une vitesse moyenne de $0{,}8\,\mathrm{m\,s^{-1}}$. L'estimation idéale est environ cinq fois plus grande que cette première vitesse moyenne.

La comparaison graphique porte sur deux grandeurs proches mais distinctes. Le bilan donne une vitesse instantanée au départ, tandis que le quotient déplacement sur durée donne une moyenne sur le premier intervalle. La vitesse décroissant dès le départ, cette moyenne sous-estime la vitesse instantanée. L'épaississement du film et la masse d'eau entraînée abaissent aussi l'estimation idéale. L'image seule ne permet pas d'attribuer l'écart à un mécanisme particulier.

### Q9

> [!INDICATION]
> Utilisez la masse volumique et la viscosité du fluide extérieur. Indiquez votre choix de longueur caractéristique.

#### Solution

Avec le diamètre comme longueur caractéristique, le nombre de Reynolds initial vaut

$$\boxed{\mathrm{Re}_0=\frac{2\rho_{\mathrm{air}}R_s V_0}{\eta_{\mathrm{air}}}}$$

Il est de l'ordre de $2$ avec la vitesse idéale et de $0{,}5$ avec la première vitesse mesurée. La viscosité est importante dès le début et le nombre de Reynolds décroît lors du freinage.

Le Reynolds qui utilise le rayon est deux fois plus petit que celui qui utilise le diamètre. Dans les deux conventions, la vitesse idéale conduit à un Reynolds d'ordre un. L'écoulement devient franchement dominé par la viscosité lorsque la vitesse a suffisamment diminué. C'est ce changement au cours du mouvement qui autorise un modèle de Stokes pour décrire le freinage avec une précision limitée au départ.

### Q10

> [!INDICATION]
> Cherchez la loi de traînée visqueuse sur une sphère. Précisez dans quel référentiel vous mesurez la vitesse.

#### Solution

Pour une sphère en régime de Stokes, la force de traînée est opposée à la vitesse relative à l'air. Dans l'air au repos,

$$\boxed{\vec F_{\mathrm{tr}}=-6\pi\eta_{\mathrm{air}}R_s\vec v}$$

Avec le nombre de Reynolds de Q9, c'est une approximation au début du mouvement, qui s'améliore à mesure que la spore ralentit.

La loi utilise la viscosité dynamique du gaz, qui fixe l'intensité des contraintes visqueuses. À taille et viscosité fixées, inverser la vitesse inverse la traînée. En présence d'un courant d'air, il faut remplacer $\vec v$ par la vitesse de la spore relativement à l'air.

> [!PIEGE]
> L'estimation de Q9 place le début du mouvement près de la limite de validité de la loi linéaire. Une valeur de Reynolds d'ordre un ne garantit pas la précision du coefficient de Stokes.

### Q11

> [!INDICATION]
> Projetez la deuxième loi de Newton selon l'horizontale et la verticale. Cherchez d'abord l'équation où la pesanteur disparaît.

> [!INDICATION]
> Pour juger de l'effet du poids, comparez le temps de ralentissement horizontal au temps nécessaire pour que la chute modifie sensiblement la vitesse.

#### Solution

On pose $\tau_f=m/(6\pi\eta_{\mathrm{air}}R_s)$. On néglige la poussée d'Archimède vu la faible masse d'air déplacée. Avec l'axe $z$ orienté vers le haut, l'origine au point d'éjection et une vitesse initiale horizontale, la deuxième loi de Newton s'écrit

$$\dot{\vec v}+\frac{\vec v}{\tau_f}=-g\vec e_z$$

L'intégration des composantes donne

$$x(t)=V_0\tau_f\left(1-e^{-t/\tau_f}\right)$$

$$z(t)=-g\tau_f\left[t-\tau_f\left(1-e^{-t/\tau_f}\right)\right]$$

Le temps de freinage caractéristique est $\tau_f\simeq3\times10^{-4}\,\mathrm s$ et la longueur de freinage est $V_0\tau_f\simeq 1\,\mathrm{mm}$ avec la vitesse idéale. La vitesse horizontale tend exponentiellement vers zéro. Le rapport du poids à la traînée initiale est $g\tau_f/V_0$, de l'ordre de $10^{-3}$ avec cette vitesse. Le mouvement est donc presque rectiligne pendant le freinage. La spore finit ensuite par chuter à la vitesse limite $g\tau_f\simeq3\times10^{-3}\,\mathrm{m\,s^{-1}}$.

La figure 3 montre un trajet presque rectiligne d'environ $0{,}2\,\mathrm{mm}$ en $0{,}8\,\mathrm{ms}$, avec des espacements décroissants entre positions successives. La durée visible est de l'ordre de quelques $\tau_f$. Avec la vitesse lue en Q8, le modèle donne $V_0\tau_f\simeq0{,}2\,\mathrm{mm}$.

Le coefficient de traînée $6\pi\eta_{\mathrm{air}}R_s$ a l'unité d'une masse divisée par un temps. Après une durée $\tau_f$, la composante horizontale de la vitesse vaut $V_0/e$ et la spore a parcouru une fraction $1-1/e$ de la longueur asymptotique. Le poids donne une petite courbure pendant ce freinage et fixe la vitesse verticale aux temps longs.

Sur la surimpression, si l'on note $d_n$ le déplacement au cours du $n$-ième intervalle de durée $\Delta t$, le modèle exponentiel prévoit

$$\frac{d_{n+1}}{d_n}=e^{-\Delta t/\tau_f}$$

Le rapport des deux premiers déplacements est proche de $0{,}7$ à la lecture, ce qui correspond à un temps de l'ordre de $0{,}3\,\mathrm{ms}$. Pour cette comparaison, le rapprochement des points importe davantage que leur orientation sur la page, qui dépend de la prise de vue.

> [!METHODE]
> Sur des images à intervalles réguliers, les écarts entre centres donnent des vitesses moyennes. Les rapports d'écarts donnent accès à une constante de temps sans connaître l'échelle spatiale.

## Partie 3 — Catapultes électromagnétiques

Le déplacement du conducteur change le flux à courant fixé. Il faut donc distinguer la puissance reçue par le circuit, l'énergie magnétique stockée et la puissance transmise au mouvement. Les bilans et les approximations sont développés sous forme analytique.

**Rappel de cours.** L'approximation quasi stationnaire permet de négliger les temps de propagation à l'échelle du circuit. Une variation temporelle du flux reste possible. Dans un modèle linéaire de flux propre $\Phi=Li$, le produit dépend à la fois de la géométrie et de l'intensité. La loi de Faraday s'applique à sa dérivée totale.

### Q12

> [!INDICATION]
> Écrivez le flux propre, puis dérivez-le comme un produit de deux grandeurs variables.

> [!INDICATION]
> Comparez la puissance électrique liée à cette dérivée avec la variation d'énergie magnétique. Pour les directions, utilisez successivement la règle de la main droite et la force de Laplace.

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

Dans la différence des deux bilans, le terme $Li\dot i$ disparaît. La dérivée du flux fournit une contribution $i^2\dot L$, tandis que la dérivée de l'énergie stockée n'en contient que la moitié. La relation obtenue pour $v\ne 0$ s'étend à un mobile momentanément immobile par continuité. La force peut alors être non nulle, tandis que sa puissance est momentanément nulle.

### Q13

> [!INDICATION]
> Dans quelle partie de la boucle peut-on translater une section transversale sans changer sensiblement le champ ?

#### Solution

Pour $x\gg l$, la région centrale comporte des sections transversales presque identiques. Le champ qu'y créent les rails à courant fixé dépend peu de la coordonnée longitudinale. Le flux par unité de longueur y est donc à peu près constant, tandis que les extrémités donnent une correction de bord. Il en résulte, en notant $L_{\mathrm b}$ cette contribution,

$$\boxed{L(x)\simeq L_{\mathrm b}+L_x x}$$

On peut aussi raisonner sur l'énergie du champ magnétique. À courant fixé, ajouter un tronçon loin des extrémités ajoute à peu près la même énergie par unité de longueur. Comme l'énergie est proportionnelle à $L$ pour ce courant fixé, l'inductance est affine dans le domaine de validité. À courte distance des extrémités, leur champ rend ce raisonnement moins précis. Utiliser un $L_x$ constant dès la position initiale constitue donc une extrapolation du modèle de la suite.

### Q14

> [!INDICATION]
> Appliquez le théorème de l'énergie cinétique à l'ensemble mobile. Projetez le déplacement et le poids avec la même convention de signe.

#### Solution

On prend l'axe $x$ orienté vers la montée et la partie mobile initialement au repos. La réaction des rails ne travaille pas. À courant constant et pour $L_x$ constant, le travail de la force magnétique est $L_xi_0^2x/2$. Le travail du poids est $-(m+M)gx\sin\alpha$. Le théorème de l'énergie cinétique donne

$$\boxed{v(x)^2=\left(\frac{L_xi_0^2}{m+M}-2g\sin\alpha\right)x}$$

Le mouvement vers les $x$ croissants depuis le repos suppose une accélération positive.

La pente $L_x$ a pour unité le henry par mètre, donc $L_x i_0^2$ s'exprime en newtons. Avec l'axe choisi, le poids retire de l'énergie cinétique sur une montée. Le modèle à courant constant implique aussi une accélération constante parce que chacun des deux termes de force dans la direction du mouvement est constant. Il est valable jusqu'à la sortie du projectile, tant qu'il accompagne le conducteur.

### Q15

> [!INDICATION]
> Identifiez la grandeur calculée à Q14 qui correspond à une pente de la figure 5. Précisez ce que vous supposez égal d'une courbe à l'autre.

#### Solution

La donnée graphique à extraire est la pente $\Delta L/\Delta x$ sur la portion quasi affine de chaque courbe, avec les ordonnées converties en henrys. Le critère dépend de la grandeur tenue fixe. À masse totale fixée comme dans la comparaison par la seule figure 5, une pente plus grande réduit le courant requis. Si la masse du conducteur varie sensiblement entre les géométries, le critère mécanique complet compare le rapport $L_x/(m+M)$.

Sur un faisceau de droites, une ordonnée plus grande à l'abscisse choisie peut provenir d'une ordonnée à l'origine différente. Pour lire une pente, prenez deux points espacés sur la même portion quasi linéaire et formez le quotient de leurs écarts. Dans le bilan mécanique, supposons la vitesse visée, la course et l'inclinaison fixées. Le critère portant sur la pente seule suppose en plus que l'inertie est la même dans toutes les comparaisons, par exemple si le projectile domine la masse mobile.

### Q16

> [!INDICATION]
> Calculez d'abord l'énergie cinétique du ballon. Quelle autre masse accélère dans le modèle ?

#### Solution

Le ballon seul doit acquérir une énergie cinétique $Mv^2/2$, soit environ $6\times10^2\,\mathrm J$. Dans le travail nécessaire, le conducteur mobile acquiert sa propre énergie cinétique et la pesanteur ajoute le terme $(m+M)g x_{\max}\sin\alpha$. La dépendance en courant est celle établie en Q14. L'application au courant de fonctionnement reste symbolique.

L'énergie cinétique finale augmente comme le carré de la vitesse. Une estimation du courant qui attribuerait toute l'énergie cinétique au ballon négligerait le travail d'accélération du conducteur mobile. Dans le bilan de Q14, la contribution du poids par unité de masse est au plus d'ordre $gx_{\max}$, à comparer à $v^2/2$. Le courant cible et les paramètres matériels ne sont pas évalués numériquement.

### Q17

> [!INDICATION]
> La charge écoulée est l'intégrale du courant. Dans le modèle précédent, utilisez la vitesse moyenne pour évaluer le temps de parcours.

#### Solution

Sous l'hypothèse d'un courant constant, la charge transférée est

$$\boxed{Q_{\mathrm{trans}}=i_0T}$$

L'accélération est constante dans le modèle de Q14. Depuis le repos, la vitesse moyenne sur le trajet vaut $v(x_{\max})/2$ et donc $T=2x_{\max}/v(x_{\max})$. La charge suit la même estimation symbolique que le courant.

La charge demandée pendant un mouvement est celle qui quitte la capacité sur cet intervalle. Elle est égale à la diminution de la charge du condensateur. La charge stockée au départ peut être plus grande si le condensateur est encore chargé à la fin. La formule de Q17 est une estimation à courant imposé. Quand le courant varie, c'est l'aire sous sa courbe temporelle qui donne la charge transférée.

### Q18

> [!INDICATION]
> Choisissez le signe de la variation de charge en fonction du sens du courant et établissez la maille.

> [!INDICATION]
> Sur l'échelle de montée, approximerez-vous mieux la charge ou le courant par une constante ? Que se passe-t-il à une échelle de temps plus longue ?

#### Solution

On note $q(t)$ la charge restante sur l'armature initialement positive, avec $q(0)=Q_0$. Le courant est orienté dans le sens de la décharge.

$$\dot q=-i$$

$$\frac qC=Ri+\frac{\mathrm d(Li)}{\mathrm dt}$$

En éliminant $q$, on obtient l'équation suivante, dont les coefficients dépendent de la position du conducteur.

$$\boxed{\frac{\mathrm d^2(Li)}{\mathrm dt^2}+\frac{\mathrm d(Ri)}{\mathrm dt}+\frac{i}{C}=0}$$

Si l'inductance initiale est non nulle, $i(0^+)=0$ et $\dot i(0^+)=Q_0/[CL(x(0))]$. L'inégalité $L/R\ll RC$ compare le temps électrique de montée du courant, à position fixée, et le temps résistif de décharge de la capacité. La montée initiale se fait sur une durée d'ordre $L/R$ avec une charge presque inchangée. Si le déplacement est aussi négligeable sur ce temps, on peut y figer $L$ et $R$. Le condensateur se décharge ensuite sur une durée beaucoup plus longue.

En tenant $q$, $L$ et $R$ constants sur la montée initiale, la loi de maille devient l'équation du premier ordre d'un circuit résistif-inductif soumis à la tension quasi constante $Q_0/C$. Sa solution approchée pendant cette phase est

$$i(t)\simeq\frac{Q_0}{RC}\left(1-e^{-Rt/L}\right)$$

Le courant reste continu à la fermeture si $L$ est finie et non nulle. Sur un temps d'ordre $L/R$, la fraction de charge écoulée est d'ordre $L/(R^2C)$, petite dans la limite donnée par le sujet. Ensuite la diminution de charge devient sensible. Les deux expressions approchées correspondent à des intervalles de temps différents.

### Q19

> [!INDICATION]
> Dans la phase lente, développez la dérivée du flux propre avant de simplifier la maille.

> [!INDICATION]
> Une dérivée de l'intensité petite suffit-elle à rendre petit chaque terme de la tension inductive ?

#### Solution

En phase lente, si $L\dot i$ est négligeable dans la maille, il reste une contribution de mouvement $i\dot L$.

$$\frac qC\simeq (R+\dot L)i$$

Pour obtenir le modèle de décharge $RC$ à résistance constante, on suppose de plus $|\dot L|\ll R$. Avec $\dot q=-i$ et une charge voisine de $Q_0$ à la fin de la montée, on déduit

$$\dot i+\frac{i}{RC}\simeq 0$$

$$\boxed{i(t)\simeq\frac{Q_0}{RC}e^{-t/(RC)}}$$

Cette expression concerne la phase lente. Sa valeur extrapolée à l'origine du temps représente le courant atteint au terme de la montée.

Dans un circuit $RC$ de résistance constante, $RC$ est homogène à un temps. La décroissance donne un courant divisé par $e$ au bout d'une constante de temps, mesurée après la montée. Ce modèle est également la limite obtenue en remplaçant la tension de la capacité par $Ri$ avant d'écrire $\dot q=-i$.

> [!PIEGE]
> Le terme $i\dot L$ peut subsister même lorsque le courant varie peu. L'inégalité entre les deux échelles électriques justifie une séparation de phases. L'approximation exponentielle suppose aussi que $i\dot L$ soit petit devant la chute de tension résistive.

### Q20

> [!INDICATION]
> Identifiez ce qui est commun aux composants d'une même série et ce qui est commun aux branches en parallèle. Réutilisez ces propriétés pour les limites de charge et de tension.

#### Solution

Pour un groupement générique de $N_p$ branches identiques en parallèle, chacune faite de $N_s$ condensateurs identiques en série, les résistances s'ajoutent et les inverses des capacités s'ajoutent dans chaque branche. La mise en parallèle additionne les capacités des branches et divise leur résistance par $N_p$.

$$C_{\mathrm{eq}}=\frac{N_p}{N_s}C_0$$

$$R_{\mathrm{eq}}=\frac{N_s}{N_p}R_0$$

Pour des tensions équilibrées entre condensateurs, la charge maximale correspond à la tension admissible de chaque élément. Les tensions en série s'ajoutent et les charges des branches en parallèle s'ajoutent.

$$U_{\max}=N_s\Delta V_0$$

$$Q_{\max}=C_{\mathrm{eq}}U_{\max}$$

Pour justifier l'équivalence, on peut additionner les tensions des composants traversés par la même charge dans une branche, puis additionner les courants des branches soumises à la même tension. Pour une branche identique aux autres, les relations $q=C_0u$ et $u=R_0i$ suffisent. Simplifier une capacité équivalente ne signifie pas que la tension admissible de chaque élément change.

### Q21

> [!INDICATION]
> Distinguez l'amplitude extrapolée du courant de la constante de temps de décharge.

> [!INDICATION]
> Pour tester la validité des simplifications, comparez les contributions de la maille et situez la durée utile par rapport aux deux temps électriques.

#### Solution

Pour une source capacitive chargée à une tension $U_i$ et dont la résistance équivalente domine celle du circuit extérieur, la décharge lente de Q19 prend la forme

$$i(t)\simeq\frac{U_i}{R_{\mathrm{eq}}}\exp\!\left(-\frac{t}{R_{\mathrm{eq}}C_{\mathrm{eq}}}\right)$$

La vérification du modèle porte sur des conditions distinctes. La résistance du circuit extérieur et $|\dot L|$ doivent être petites devant $R_{\mathrm{eq}}$. Pour que le courant varie peu pendant la durée utile $T$, il faut de plus

$$\frac{L}{R_{\mathrm{eq}}}\ll T$$

$$T\ll R_{\mathrm{eq}}C_{\mathrm{eq}}$$

L'amplitude après la montée est à comparer au courant requis par le bilan mécanique. Cette vérification est donnée sous forme symbolique.

On peut contrôler séparément le régime électrique rapide et le régime lent. Le premier fixe la durée pendant laquelle la continuité du courant est déterminante. Le second fixe la diminution relative du courant pendant la durée utile, qui est d'ordre $T/(R_{\mathrm{eq}}C_{\mathrm{eq}})$ si cette fraction est petite. La variation de la résistance extérieure et la contribution de mouvement se testent chacune en tension dans la loi de maille.

### Q22

> [!INDICATION]
> Commencez par la puissance Joule locale. Quel est le temps pendant lequel chaque portion est parcourue par le courant ?

#### Solution

Dans l'approximation adiabatique sur la durée utile $T$, l'énergie dissipée dans un conducteur échauffe sa masse $m_{\mathrm c}$ de capacité thermique massique $c_{\mathrm{Al}}$. Pour une température supposée uniforme sur cette masse et une résistance $R_{\mathrm c}$ éventuellement variable,

$$\boxed{\Delta T\simeq\frac{1}{m_{\mathrm c}c_{\mathrm{Al}}}\int_0^T R_{\mathrm c}(t)i(t)^2\,\mathrm dt}$$

Sous l'hypothèse locale d'une densité de courant uniforme $j$, la puissance Joule volumique est $j^2/\gamma_{\mathrm{Al}}$. Elle se divise par la capacité thermique volumique $\rho_{\mathrm{Al}}c_{\mathrm{Al}}$ pour donner la vitesse d'échauffement.

$$\Delta T\simeq\frac{1}{\gamma_{\mathrm{Al}}\rho_{\mathrm{Al}}c_{\mathrm{Al}}}\int_0^T j(t)^2\,\mathrm dt$$

Le résultat dépend de la durée de passage du courant en chaque point.

L'échauffement du matériau est gouverné par l'énergie dissipée là où circule le courant. La densité de courant dans la formule locale renvoie à la section effectivement traversée. Sur un trajet de conducteur mobile, les portions des rails proches du départ peuvent conduire plus longtemps que les portions atteintes tardivement. Une moyenne sur tout le métal et une estimation locale n'utilisent donc pas nécessairement la même masse ni le même temps d'échauffement.

### Q23

> [!INDICATION]
> Faites le bilan à l'instant de la séparation. Repérez l'énergie électrique restante et les énergies portées par les différentes masses.

> [!INDICATION]
> La force déduite en Q12 permet de comparer directement les puissances mécanique et dissipée.

#### Solution

L'énergie utile est $E_u=Mv^2/2$. L'énergie extraite de la capacité est $\Delta E_C=[Q_0^2-q(T)^2]/(2C)$. Au moment de la séparation, cette énergie se répartit entre l'énergie cinétique du projectile, celle du conducteur mobile, l'augmentation de l'énergie de pesanteur, l'énergie magnétique encore stockée et les pertes Joule. En notant $E_{\mathrm{cin,m}}$ l'énergie cinétique du conducteur et $E_J$ la dissipation totale, le bilan s'écrit

$$\Delta E_C=E_u+E_{\mathrm{cin,m}}+\Delta E_{\mathrm p}+E_B(T)+E_J$$

Le rendement rapporté à la réserve initiale vaut

$$\boxed{\eta_{\mathrm{init}}=\frac{E_u}{Q_0^2/(2C)}}$$

Le rendement rapporté à l'énergie effectivement extraite vaut $E_u/\Delta E_C$. Dans le régime $|\dot L|\ll R$ du modèle de décharge, le rapport de la puissance électromécanique à la puissance Joule vaut $\dot L/(2R)$ et reste faible. L'intérêt de la conversion électromécanique impulsionnelle réside dans la rapidité du transfert et dans la possibilité de commander l'effort par le courant.

L'énergie magnétique et l'énergie restant dans le condensateur sont des stocks à l'instant de la séparation. La chaleur Joule est un transfert irréversible cumulé depuis le départ. Il faut spécifier le dénominateur avant d'interpréter un rendement. Par exemple, un condensateur encore largement chargé laisse une grande différence entre l'énergie disponible au début et celle fournie pendant la projection.

> [!METHODE]
> Pour tenir un bilan sans double compte, choisissez un instant initial et un instant final. Faites figurer au bilan les variations de chaque stockage et intégrez chaque puissance dissipée sur le même intervalle.

## Bilan

- **Coalescence.** L'aire d'une sphère varie comme la puissance deux tiers du volume. Pour optimiser la vitesse, faites apparaître séparément le gain capillaire et la dissipation, puis vérifiez d'abord le domaine où le résultat représente une vitesse réelle.
- **Spore.** Cernez la validité de la traînée avec le nombre de Reynolds. Une traînée proportionnelle à la vitesse fixe un temps de freinage caractéristique et une longueur asymptotique. Comparez les échelles et les espacements successifs sur la séquence avant d'interpréter l'écart à l'expérience.
- **Conversion électromécanique.** Dérivez le flux total puis comparez l'expression électrique de la puissance, la variation d'énergie magnétique et le travail mécanique. En passant à une décharge lente, testez séparément la durée de montée, la durée de décharge et la tension due au déplacement.

Les exercices transposables sont le bilan de coalescence de Q1 à Q3, le raisonnement en loi d'échelle de Q4 et Q5, le freinage linéaire de Q10 et Q11 et le bilan de puissance de Q12 et Q18. Retravaillez les conversions de préfixes, la distinction entre rayon et diamètre et l'identification des grandeurs comparées dans une approximation.
