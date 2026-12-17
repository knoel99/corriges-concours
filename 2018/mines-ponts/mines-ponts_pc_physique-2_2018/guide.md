# Mines-Ponts PC — Physique 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le fil conducteur de ces 33 questions est la relation entre une grandeur microscopique et ce que l’on mesure effectivement : une largeur de raie, un espacement de franges, un déplacement de jet ou la pente d’une courbe lumineuse. Les six parties ne constituent pas une seule chaîne de calculs.

| Partie | Observable ou résultat recherché | Outils principaux |
|---|---|---|
| I, Q1–Q3 | Durée de vie énergétique d’un oscillateur | Gauss, énergie mécanique, puissance moyenne |
| II, Q4–Q9 | Largeur et cohérence d’une raie | Oscillateur amorti, profil spectral, agitation thermique |
| III, Q10–Q16 | Franges produites électron par électron | Champ cylindrique, onde de matière, différence de marche |
| IV, Q17–Q20 | Déplacement et largeur d’un jet de césium | Impulsion d’un photon, géométrie des fentes |
| V, Q21–Q27 | Durée de vie d’un état excité de l’hélium | Travail électrique, probabilité de survie, débit de particules |
| VI, Q28–Q33 | Vitesses de photoélectrons et température stellaire | Bilan d’énergie, poids de Boltzmann, dégénérescence |

**Gestion des quatre heures.** Les parties I et II demandent le plus d’attention aux conventions : amplitude ou énergie, pulsation ou fréquence, demi-largeur ou largeur totale. On peut leur réserver environ une heure et reprendre ensuite à Q10, même si un calcul spectral reste inachevé. Les questions Q17–Q18 et Q21–Q25 sont de bons points d’entrée indépendants. Sans calculatrice, il est utile d’écrire d’abord le rapport sans dimension qui décide d’une approximation, avant d’arrondir les données.

**Limite documentaire.** Les positions des courbes de la figure 2 ne sont pas restituées dans le texte. Pour Q19, on peut calculer le facteur de conversion entre micromètres et photons, mais pas lire le déplacement à la place de l’expérimentateur.

## Partie I — Modèle classique de Thomson de l’atome

La charge positive n’est pas ici un point : elle occupe une boule dans laquelle se déplace l’électron. C’est précisément cette hypothèse qui permet de passer de l’électrostatique à l’oscillateur harmonique.

### Q1
> [!INDICATION]
> Choisir une surface de Gauss sur laquelle le champ a partout la même norme. Quelle fraction de la boule chargée cette surface renferme-t-elle ?

> [!INDICATION]
> Une fois le champ obtenu, distinguer la charge qui crée le champ de celle qui subit la force.

#### Solution

La distribution positive est invariante par toute rotation autour de $O$. Le champ est donc radial et sa norme ne dépend que de $r$. Pour $r<a$, le rapport des charges est le rapport des volumes :

$$Q_{\rm int}=e\frac{(4\pi/3)r^3}{(4\pi/3)a^3}.$$

Le flux vaut $4\pi r^2E_n(r)$. En l’égalant à $Q_{\rm int}/\varepsilon_0$, on trouve

$$\boxed{\vec E_n(r)=\frac{e}{4\pi\varepsilon_0 a^3}\vec r}.$$

Le champ est orienté vers l’extérieur, mais l’électron est négatif. Sa force est donc

$$\boxed{\vec F_n=-\frac{e^2}{4\pi\varepsilon_0 a^3}\vec r}.$$

Le coefficient devant $-\vec r$ joue le rôle de la raideur d’un ressort. En l’identifiant à $m\omega_0^2$, on obtient

$$\boxed{\omega_0=\sqrt{\frac{e^2}{4\pi\varepsilon_0ma^3}}}.$$

> [!PIEGE]
> Utiliser toute la charge $e$ dans le flux conduirait au champ extérieur en $1/r^2$. À l’intérieur, la charge enfermée augmente avec le rayon de la surface choisie.

### Q2
> [!INDICATION]
> Projeter le mouvement sur un axe fixe qui traverse $O$. Pour l’énergie, choisir l’instant auquel on connaît déjà la vitesse et la position.

#### Solution

L’électron peut traverser $O$. Il convient donc d’utiliser une abscisse signée, notée $r$ dans l’équation du mouvement. La distance géométrique proprement dite est sa valeur absolue.

Le principe fondamental de la dynamique donne $\ddot r+\omega_0^2r=0$. Dans la solution $A\cos(\omega_0t)+B\sin(\omega_0t)$, la position initiale fixe $A=r_0$, puis la vitesse initiale impose $B=0$. Ainsi,

$$\boxed{r(t)=r_0\cos(\omega_0t)}.$$

Une primitive de l’opposé de la force est $E_p(r)=m\omega_0^2r^2/2$, en choisissant $E_p(0)=0$. L’énergie mécanique est constante. À l’extrémité de l’oscillation toute l’énergie est potentielle, donc

$$\boxed{E=\frac12m\omega_0^2r_0^2}.$$

> [!METHODE]
> Pour un oscillateur, exprimer l’énergie à un point de rebroussement donne directement le lien entre énergie et amplitude. Ce lien sera plus utile en Q3 que l’expression détaillée de la vitesse.

### Q3
> [!INDICATION]
> Pendant une seule oscillation, remplacer l’amplitude initiale par l’amplitude actuelle, tenue pour constante. Exprimer alors la moyenne du carré de l’accélération en fonction de l’énergie actuelle.

> [!INDICATION]
> Après intégration du bilan d’énergie, comparer le temps obtenu à la période optique, et non à une durée macroscopique.

#### Solution

À une époque donnée, l’amplitude vaut $A$ et l’accélération est approximativement sinusoïdale, d’amplitude $\omega_0^2 A$. En utilisant Q2,

$$\begin{aligned}
\langle\ddot r^2\rangle&=\tfrac12\omega_0^4A^2,\\
E&=\tfrac12m\omega_0^2A^2.
\end{aligned}$$

L’élimination de $A$ dans la formule de Larmor montre que la puissance rayonnée est proportionnelle à l’énergie restante. Le signe du bilan est négatif pour l’électron :

$$\frac{\mathrm dE}{\mathrm dt}=-\langle P\rangle=-\frac{e^2\omega_0^2}{6\pi\varepsilon_0mc^3}E.$$

En appelant $\Gamma$ le coefficient positif de $E$, il vient

$$\boxed{E(t)=E_0e^{-\Gamma t}},\qquad E_0=\tfrac12m\omega_0^2r_0^2.$$

Pour la raie de longueur d’onde $486{,}1\ \mathrm{nm}$, on remplace la pulsation par $2\pi c/\lambda$ :

$$\boxed{\Gamma^{-1}=\frac{3\varepsilon_0mc\lambda^2}{2\pi e^2}\simeq1{,}1\times10^{-8}\ \mathrm s}.$$

La période de la lumière est $\lambda/c\simeq1{,}6\times10^{-15}\ \mathrm s$. Pendant une période, l’énergie varie en valeur relative d’environ $1{,}5\times10^{-7}$. La séparation entre le mouvement rapide et l’évolution lente de son amplitude est donc excellente.

> [!PIEGE]
> La formule de Larmor fait intervenir $\langle\ddot r^2\rangle$, qui est positive, et non $\langle\ddot r\rangle^2$, qui serait nulle pour le mouvement périodique.

## Partie II — Émission et absorption de rayonnement

La force de frottement est un modèle de la perte par rayonnement. On commence par le mouvement d’un émetteur, puis on distingue deux causes de largeur spectrale : la durée finie d’émission d’un atome et la diversité des vitesses d’une population d’atomes.

### Q4
> [!INDICATION]
> Écrire l’équation caractéristique de l’oscillateur et déterminer son régime avant de simplifier ses coefficients.

> [!INDICATION]
> Pour appliquer la condition sur la vitesse initiale, dériver aussi l’enveloppe exponentielle.

#### Solution

Les forces de rappel et de frottement donnent

$$m\ddot r=-m\omega_0^2r-m\alpha\omega_0^2\dot r.$$

Posons $\Gamma=\alpha\omega_0^2$ et $\eta=\alpha\omega_0$. Le paramètre sans dimension est $\eta\simeq2{,}4\times10^{-8}$, et non $\alpha$ seul. Le discriminant de l’équation caractéristique est négatif. La solution est donc un sinus amorti, de pseudo-pulsation

$$\omega=\sqrt{\omega_0^2-\Gamma^2/4}.$$

Écrivons $r=e^{-\Gamma t/2}[A\cos(\omega t)+B\sin(\omega t)]$. On a $A=r_0$, puis $-\Gamma A/2+\omega B=0$. D’où

$$\boxed{r(t)=r_0e^{-\Gamma t/2}\left[\cos(\omega t)+\frac{\Gamma}{2\omega}\sin(\omega t)\right]}.$$

À l’ordre un en $\eta$, $\Gamma/(2\omega)$ peut être remplacé par $\eta/2$. À phase $\omega_0t$ fixée, on peut aussi remplacer $\omega$ par $\omega_0$, car leur différence est d’ordre deux :

$$r(t)\simeq r_0e^{-\Gamma t/2}\left[\cos(\omega_0t)+\frac{\eta}{2}\sin(\omega_0t)\right].$$

L’exponentielle a été conservée pour faire apparaître la décroissance. Pour un développement strict à temps fixé, son développement au même ordre est $1-\Gamma t/2$ ; cette dernière écriture n’est pas valable sur toute la durée de l’amortissement.

> [!PIEGE]
> Un cosinus seul multiplié par l’exponentielle donne une vitesse initiale $-\Gamma r_0/2$. Le petit terme en sinus est nécessaire si l’on garde les termes du premier ordre.

### Q5
> [!INDICATION]
> Lire le temps de décroissance sur l’enveloppe. Pour le décalage, chercher le premier terme **non nul** dans le développement de la racine carrée.

#### Solution

Le temps caractéristique de l’amplitude est celui au bout duquel son enveloppe est divisée par $e$ :

$$\boxed{\tau_A=\frac{2}{\Gamma}=\frac{2}{\alpha\omega_0^2}\simeq2{,}1\times10^{-8}\ \mathrm s}.$$

Pour la pulsation, on factorise $\omega_0^2$ sous la racine. Il vient

$$\omega=\omega_0\sqrt{1-\frac{\eta^2}{4}}.$$

Le développement $\sqrt{1-x}=1-x/2+O(x^2)$ donne, avec la convention $\omega=\omega_0-\delta\omega$,

$$\boxed{\delta\omega\simeq\frac{\omega_0\eta^2}{8}=\frac{\alpha^2\omega_0^3}{8}}.$$

Le décalage est positif dans cette notation : la pseudo-pulsation est légèrement **inférieure** à la pulsation propre. On ne pouvait pas voir cette différence dans le développement au premier ordre de Q4.

### Q6
> [!INDICATION]
> Suivre dans l’espace deux instants d’émission séparés d’un temps caractéristique. Préciser sur quelle grandeur, champ ou intensité, ce temps est défini.

#### Solution

Deux portions de rayonnement émises à un intervalle $\tau$ se trouvent, à un même instant ultérieur, séparées de $c\tau$. En choisissant la durée énergétique $1/\Gamma$ de Q3, on obtient

$$\boxed{L_{\rm nat}^{(I)}=\frac{c}{\Gamma}\simeq3{,}2\ \mathrm m}.$$

On peut aussi suivre l’amplitude du champ rayonné : comme l’accélération de l’électron, elle a une enveloppe en $e^{-\Gamma t/2}$. Sa longueur de décroissance vaut alors

$$\boxed{L_{\rm nat}^{(A)}=\frac{2c}{\Gamma}\simeq6{,}4\ \mathrm m}.$$

Il s’agit de deux mesures de la longueur du **même train exponentiel**, qui n’a pas de fin franche. Une onde rigoureusement monochromatique serait une sinusoïde illimitée ; l’enveloppe variable donne ici une raie de largeur non nulle.

### Q7
> [!INDICATION]
> Dans les deux bras du Michelson, quelles portions temporelles du rayonnement initial se retrouvent sur le détecteur ? Distinguer la différence des longueurs de bras de la différence de marche.

#### Solution

Les deux bras font interférer un champ et une copie retardée de ce champ. Dans l’air assimilé au vide, pour une différence de longueur des bras $b$, la différence de marche vaut $2b$ et le retard $2b/c$.

Si seule la largeur naturelle intervient, un train de plusieurs mètres contient des millions d’oscillations optiques. Des différences de marche centimétriques sont petites devant sa longueur caractéristique : **on peut observer des franges de bon contraste sur une grande plage de réglage**. Ce n’est pas une cohérence infinie. Pour des retards de l’ordre du temps de décroissance du champ, le recouvrement temporel des trains diminue et le contraste aussi.

> [!METHODE]
> Distinguer deux objectifs expérimentaux : voir des franges est facile lorsque la différence de marche est petite ; mesurer la largeur d’une raie très fine par la perte de contraste exige au contraire une grande course optique.

### Q8
> [!INDICATION]
> Repérer d’abord l’abscisse qui minimise le dénominateur. Pour trouver les deux points à mi-hauteur, chercher où le dénominateur a doublé.

> [!INDICATION]
> Pour passer de la pulsation à la longueur d’onde, utiliser une variation locale autour du centre de la raie.

#### Solution

Posons $\omega_c=\omega_0-\delta\omega$. La distribution fournie se ramène à

$$\frac{S(\omega)}{S(\omega_c)}=\frac{1}{1+4(\omega-\omega_c)^2/\Gamma^2}.$$

Pour tracer cette lorentzienne, placer le maximum en $\omega_c$, les points de demi-hauteur en $\omega_c\pm\Gamma/2$, puis deux ailes symétriques de hauteur tendant vers zéro. À une distance $\Gamma$ du centre, il ne reste qu’un cinquième de la hauteur maximale. La distance **entre** les deux points de demi-hauteur vaut

$$\boxed{\Delta\omega=\Gamma=\alpha\omega_0^2\simeq9{,}4\times10^7\ \mathrm{rad\,s^{-1}}}.$$

Cette largeur est très inférieure à $\omega_0$. On peut donc employer la valeur absolue de la dérivée de $\lambda=2\pi c/\omega$, évaluée en $\omega_0$ :

$$\boxed{\Delta\lambda\simeq\frac{2\pi c}{\omega_0^2}\Gamma=2\pi c\alpha\simeq1{,}2\times10^{-14}\ \mathrm m}.$$

Pour comparer largeur et décalage **dans la même variable**, divisons la valeur exacte de Q5 par $\Gamma$ :

$$\frac{\delta\omega}{\Delta\omega}=\frac{1-\sqrt{1-\eta^2/4}}{\eta}.$$

Au premier ordre non nul, le rapport vaut $\eta/8\simeq3{,}0\times10^{-9}$. **L’effet principal de l’amortissement est donc d’élargir la raie, et non d’en déplacer le centre.**

> [!PIEGE]
> $\Gamma/2$ est la demi-largeur en pulsation. La largeur totale en fréquence ordinaire est $\Gamma/(2\pi)$ ; ce n’est ni $\Gamma/2$ ni $\Gamma$ en hertz.

### Q9
> [!INDICATION]
> Pour l’explication qualitative, se placer du côté de l’observateur qui reçoit deux fronts d’onde successifs. Pour l’estimation thermique, partir de l’énergie cinétique moyenne d’un atome.

> [!INDICATION]
> Former le rapport des largeurs à température ambiante. Sa variation avec la température permet ensuite de trouver le seuil sans recalculer toutes les constantes.

#### Solution

Quand un atome s’approche, il émet le second front d’onde un peu plus près de l’observateur que le premier. L’intervalle de réception est plus court que l’intervalle d’émission ; c’est l’inverse si l’atome s’éloigne. Dans le gaz, les composantes de vitesse sur la ligne d’observation sont distribuées de part et d’autre de zéro : il en résulte un **élargissement**, même sans mouvement d’ensemble.

Pour l’ordre de grandeur demandé, utilisons la vitesse quadratique moyenne. L’équipartition donne $\frac12(M/N_A)\langle v^2\rangle=\frac32k_BT$. Avec $M=23\times10^{-3}\ \mathrm{kg\,mol^{-1}}$,

$$u\sim\sqrt{\frac{3N_Ak_BT}{M}}\simeq5{,}7\times10^2\ \mathrm{m\,s^{-1}}.$$

Cette estimation de la vitesse d’agitation n’est pas la norme de la vitesse **vectorielle moyenne**, qui est nulle dans un gaz au repos. On en déduit

$$\begin{aligned}
(\Delta\omega)_D&\simeq\frac{2\omega_0u}{c}\simeq1{,}5\times10^{10}\ \mathrm{rad\,s^{-1}},\\
\frac{\Delta\omega}{(\Delta\omega)_D}&\simeq\frac{\alpha\omega_0 c}{2u}\simeq6{,}3\times10^{-3}.
\end{aligned}$$

Pour une raie de largeur $(\Delta\nu)_D$, on emploie couramment la longueur de cohérence spectrale $L_D=c/(\Delta\nu)_D$. Cela donne

$$\boxed{L_D=\frac{2\pi c}{(\Delta\omega)_D}\simeq0{,}13\ \mathrm m}.$$

Il faut préciser la convention si l’on compare des longueurs : l’échelle $c/(\Delta\omega)_D$ vaut $2{,}0\ \mathrm{cm}$, et $2c/(\Delta\omega)_D$ vaut $4{,}0\ \mathrm{cm}$. Le profil Doppler n’est pas imposé comme une lorentzienne ; ces longueurs ne sont pas trois mesures distinctes d’une durée de vie. Le résultat physique est que **l’ensemble thermique perd la cohérence bien plus vite que ne le ferait prévoir la seule émission naturelle**.

Enfin, $(\Delta\omega)_D\propto\sqrt T$, tandis que la largeur naturelle de ce modèle est indépendante de $T$. En imposant l’égalité des largeurs,

$$\boxed{T_0=300\ \mathrm K\,\left(6{,}3\times10^{-3}\right)^2\simeq1{,}2\times10^{-2}\ \mathrm K}.$$

C’est un seuil de l’ordre de dix millikelvins. L’observation d’une raie limitée essentiellement par sa largeur naturelle demande un Doppler encore plus petit, donc des atomes très froids ou une méthode qui élimine cet élargissement.

## Partie III — Expérience de Faget et Fert

Le fil chargé joue, pour l’onde électronique, le rôle d’un biprisme : il dévie deux portions d’un même front d’onde. L’électrostatique fixe la séparation apparente des sources ; la longueur d’onde de matière fixe ensuite la période des franges.

### Q10
> [!INDICATION]
> Remplacer les deux portions du faisceau dévié par les sources virtuelles décrites dans le texte. Chercher où un même point de l’écran reçoit les deux contributions.

#### Solution

Dans la zone de recouvrement, la probabilité de détection dépend de la différence de phase des deux ondes électroniques. L’écran présente donc **une succession de bandes de forte et de faible densité d’impacts**. Dans la géométrie symétrique, les trajets ont même phase sur l’axe et la bande centrale est brillante.

Le déplacement perpendiculaire au fil fait varier la différence de marche ; un déplacement parallèle au fil ne la fait pratiquement pas varier. Les franges sont donc parallèles au fil. Elles sont approximativement rectilignes et équidistantes au voisinage de l’axe. Hors de la zone commune, une seule contribution ne peut pas donner cette alternance.

### Q11
> [!INDICATION]
> Loin des extrémités du fil, exploiter l’invariance par translation le long du fil et l’invariance par rotation autour de lui. Choisir ensuite une référence de potentiel à distance finie.

#### Solution

Le modèle est celui d’un cylindre très long et uniformément chargé. Par symétrie, le champ extérieur est radial. Pour une surface de Gauss cylindrique de hauteur $b$, le flux traverse uniquement la surface latérale. Si $\Lambda$ est la charge par unité de longueur,

$$2\pi rbE(r)=\frac{\Lambda b}{\varepsilon_0}.$$

Le produit $rE(r)$ est donc constant. Sa valeur est connue à la surface du fil :

$$\boxed{\vec E(r)=\frac{E_0r_0}{r}\hat e_r\quad(r\geq r_0)}.$$

L’intégrale du champ de $r_0$ à $r$ est l’opposé de la variation de potentiel, d’où

$$\boxed{V(r)-V(r_0)=-E_0r_0\ln\!\left(\frac r{r_0}\right)}.$$

Le fil positif est au potentiel le plus élevé. Dans le modèle cylindrique infini, on ne choisit pas $V(\infty)=0$ : c’est la différence entre deux rayons finis qui est pertinente.

### Q12
> [!INDICATION]
> Calculer d’abord la tension à partir du champ de surface annoncé. Vérifier ensuite quel angle donne ce champ, puisque les valeurs du texte ne sont que des ordres de grandeur.

#### Solution

On cherche $V(r_0)-V(f)$, donc

$$U=E_0r_0\ln(f/r_0).$$

Le premier facteur vaut $1\ \mathrm V$ pour les valeurs nominales. Le rapport des longueurs vaut $10^4$, dont le logarithme est $4\ln 10\simeq9{,}2$. On trouve donc **$U\simeq+9{,}2\ \mathrm V$**.

Vérifions la condition angulaire. Comme $mv^2/e\simeq10^5\ \mathrm V$, la déviation calculée avec ce champ est $\pi\times10^{-5}\ \mathrm{rad}$. Si l’on règle la déviation à précisément $10^{-4}\ \mathrm{rad}$ avec la même énergie, le calcul à faire est plutôt

$$\boxed{U=\frac{\beta}{\pi}\frac{mv^2}{e}\ln(f/r_0)\simeq+29\ \mathrm V}.$$

Le champ correspondant vaut $3{,}2\times10^6\ \mathrm{V\,m^{-1}}$. Les deux calculs fixent une échelle de tension de la dizaine de volts ; ils ne constituent pas deux valeurs exactes pour un même réglage.

> [!PIEGE]
> La donnée est $mv^2$ en électron-volts, et non $mv^2/2$. De plus, une énergie de $10^5\ \mathrm{eV}$ divisée par la charge élémentaire donne $10^5\ \mathrm V$ : il ne faut pas convertir une seconde fois.

### Q13
> [!INDICATION]
> Distinguer ce qu’enregistre l’écran lors d’une seule détection et ce que représente un histogramme après de nombreuses détections.

#### Solution

Un électron ne dessine pas une frange : **il donne un impact en un point**. On ne peut pas prédire ce point pour un électron individuel. En répétant la préparation, on échantillonne une même distribution de probabilités. Les zones où l’impact est probable s’emplissent plus vite et le motif de franges apparaît progressivement.

Le fait que les électrons arrivent séparément exclut une explication fondée sur l’interaction entre deux électrons présents simultanément. Ce sont les deux amplitudes associées aux chemins possibles d’un même électron qu’il faut combiner.

### Q14
> [!INDICATION]
> Pour calculer une probabilité en présence de deux chemins indiscernables, décider si l’on doit d’abord additionner des probabilités ou des amplitudes.

> [!INDICATION]
> Reprendre la géométrie des trous d’Young, mais en utilisant la longueur d’onde de la particule et la distance comptée depuis le plan des sources virtuelles.

#### Solution

L’onde associée à l’électron est une amplitude de probabilité. Lorsque les chemins ne sont pas distingués, la densité de détection est proportionnelle à

$$|\psi_1+\psi_2|^2=|\psi_1|^2+|\psi_2|^2+2\operatorname{Re}(\psi_1^\ast\psi_2).$$

C’est le dernier terme qui alterne selon la position sur l’écran. La longueur d’onde de de Broglie est $\lambda_e=h/p$. Dans le modèle de l’énoncé, $p=mv=\sqrt{m(mv^2)}$ ; après conversion de $mv^2$ en joules,

$$\lambda_e\simeq5{,}5\times10^{-12}\ \mathrm m.$$

Notons $D$ la distance entre le plan de $S_1,S_2$ et l’écran. Dans la direction d’observation d’angle $x/D$ avec l’axe, la différence de marche est, au signe près, $sx/D$. Pour passer d’un maximum au suivant, elle doit varier de $\lambda_e$. Ainsi,

$$\boxed{\delta x=\frac{\lambda_eD}{2f\beta}}.$$

Avec $D=Z=10f$ et la déviation cible $10^{-4}\ \mathrm{rad}$, cela donne $0{,}27\ \mu\mathrm m$. Si le réglage est défini par $E_0=10^6\ \mathrm{V\,m^{-1}}$, le plus petit angle de Q12 donne $0{,}87\ \mu\mathrm m$. L’origine de la cote $Z$ n’est pas lisible sur le schéma extrait : si elle est au fil, la distance à utiliser est $Z+f$, ce qui multiplie ces valeurs par $1{,}1$.

Enfin, à énergie du canon inchangée, $U$ est proportionnel à $E_0$ et donc à $\beta$. Augmenter $U$ sépare les sources virtuelles et **réduit l’interfrange proportionnellement à $1/U$**.

### Q15
> [!INDICATION]
> Ne pas chercher une seconde fois l’interfrange. Suivre plutôt le bord de chaque demi-faisceau jusqu’à l’écran.

#### Solution

Un rayon passant d’un côté du fil est dévié vers l’autre côté de l’axe. Si la distance fil-écran vaut $b$, le déplacement dû à la déviation est approximativement $b\beta$ ; le demi-faisceau opposé subit le déplacement symétrique.

Ainsi, dans la géométrie du biprisme, **le domaine commun aux deux demi-faisceaux augmente lorsque $U$ augmente**. Cette conclusion vaut tant que la taille du faisceau ou des ouvertures ne sature pas le champ observable. Elle est compatible avec Q14 : la largeur du domaine augmente alors que la distance entre deux franges diminue.

### Q16
> [!INDICATION]
> Tester numériquement l’hypothèse sur la vitesse qui permettait d’écrire $p=mv$. La petitesse de l’angle de déviation ne teste pas cette hypothèse.

#### Solution

À partir de $mv^2\simeq1{,}6\times10^{-14}\ \mathrm J$, on déduit $v\simeq1{,}3\times10^8\ \mathrm{m\,s^{-1}}$. Le rapport à la vitesse de la lumière est

$$\boxed{\frac vc\simeq0{,}44}.$$

Ce rapport n’est pas très petit. Autre lecture : l’énergie cinétique classique serait de $50\ \mathrm{keV}$, environ un dixième de l’énergie de masse de l’électron. Le modèle est acceptable pour estimer une échelle, **pas pour une prédiction précise**. La relation de de Broglie fait intervenir la quantité de mouvement ; c’est notamment sa substitution par $mv$ qu’il faudrait revoir, et non le principe de l’interférence des ondes de matière.

## Partie IV — Déviation du césium par un faisceau lumineux

Le détecteur mesure un courant selon sa position. Le centre d’un profil renseigne sur la déviation moyenne ; sa largeur renseigne sur la distribution des trajectoires. Ces deux informations ne s’exploitent pas de la même façon.

### Q17
> [!INDICATION]
> Relier l’énergie du photon à sa quantité de mouvement dans le vide. Ne pas oublier la direction de propagation.

#### Solution

L’énergie du photon est $h\nu$ et sa quantité de mouvement a pour norme son énergie divisée par $c$. Comme $\nu=c/\lambda$,

$$\boxed{\vec p_\gamma=\frac{h}{\lambda}\hat u}.$$

Le vecteur unitaire $\hat u$ est dirigé de la lampe vers le jet. Dans cette expérience, c’est une direction **transverse** à la vitesse initiale des atomes ; l’absorption peut donc dévier le jet.

### Q18
> [!INDICATION]
> Choisir un axe le long du jet et un axe le long du faisceau lumineux. Écrire séparément les deux composantes de la quantité de mouvement après absorption.

#### Solution

Avant absorption, l’atome transporte la quantité de mouvement $mv$ le long de $z$, et le photon $h/\lambda$ le long de $x$. Après absorption, l’atome porte les deux composantes. La direction de sa vitesse vérifie donc

$$\tan\theta=\frac{p_x}{p_z}=\frac{h}{m\lambda v}.$$

La masse à employer n’est pas celle d’un électron, mais celle d’un atome de césium :

$$m=\frac{133\times10^{-3}\ \mathrm{kg\,mol^{-1}}}{N_A}\simeq2{,}2\times10^{-25}\ \mathrm{kg}.$$

On trouve $\theta=\arctan[h/(m\lambda v)]\simeq1{,}1\times10^{-5}\ \mathrm{rad}$. L’approximation des petits angles est donc permise. Pour une absorption à la distance $d$ du détecteur,

$$\boxed{\delta x=d\tan\theta\simeq7{,}9\ \mu\mathrm m}.$$

> [!METHODE]
> On peut contrôler le résultat sans utiliser d’angle : la vitesse transverse gagnée est $h/(m\lambda)$ et elle agit pendant le temps de vol $d/v$. Leur produit doit redonner le déplacement calculé.

### Q19
> [!INDICATION]
> Identifier sur les deux profils la grandeur qui traduit un déplacement d’ensemble. Une aire, une hauteur et une abscisse de centre n’ont pas le même rôle.

> [!INDICATION]
> Utiliser le déplacement pour **un** photon comme étalon. Lors d’absorptions répétées, distinguer l’impulsion dirigée d’absorption et le recul de réémission.

#### Solution

Le courant du fil détecteur est proportionnel au nombre d’atomes reçus. Le centre d’un profil $J(x)$, après soustraction d’un éventuel fond, est donc

$$\bar x=\frac{\int xJ(x)\,\mathrm dx}{\int J(x)\,\mathrm dx}.$$

On cherche $\bar x_2-\bar x_1$, et non la différence des hauteurs. Si les pics sont à peu près symétriques, leurs maxima donnent une estimation graphique de leurs centres.

Les photons absorbés arrivent tous dans le même sens. Les photons spontanément réémis ont, sur l’ensemble du jet, une impulsion transverse moyenne nulle si les directions opposées sont équiprobables. Dans l’approximation d’une vitesse $v$ et d’une distance $d$ communes, le déplacement moyen s’ajoute donc photon par photon :

$$\boxed{N_\gamma\simeq\frac{\bar x_2-\bar x_1}{\delta x}}.$$

**Étalonnage de la figure :** chaque $7{,}9\ \mu\mathrm m$ correspond à un photon moyen ; une séparation d’une graduation de $100\ \mu\mathrm m$ correspondrait à environ 13 photons. L’extraction conserve cette graduation, pas les deux courbes. On ne peut donc pas affirmer que l’écart mesuré est précisément d’une graduation.

### Q20
> [!INDICATION]
> Tracer les deux trajectoires extrêmes admises par les bords des fentes, puis tenir compte de la largeur du détecteur qui balaie le jet.

> [!INDICATION]
> Pour le jet irradié, chercher ce qui fluctue d’un atome à l’autre, même si la direction de tous les photons incidents est identique.

#### Solution

Notons $D_2$ la distance entre $F_2$ et le détecteur. Un atome qui a traversé les fentes aux abscisses $x_1$ et $x_2$ arrive, par prolongement de la droite joignant ces passages, en

$$x=\left(1+\frac{D_2}{\ell}\right)x_2-\frac{D_2}{\ell}x_1.$$

Les deux abscisses peuvent varier de $-\epsilon/2$ à $+\epsilon/2$. Les extrêmes sont atteints pour des passages sur des bords opposés. La **largeur totale géométrique** possible sur le détecteur ponctuel vaut

$$W_{\rm jet}=\epsilon\left(1+\frac{2D_2}{\ell}\right).$$

Un fil de largeur $w$ détecte encore des atomes lorsque son centre dépasse le bord du jet de moins de $w/2$. La largeur totale du support du signal vaut donc $W_{\rm jet}+w$ ; ce n’est pas en général sa largeur **à mi-hauteur**.

On peut préciser cette dernière dans un modèle simple. Supposons les deux positions de passage indépendantes et uniformes dans les fentes, et le détecteur de sensibilité uniforme sur $w=\epsilon$. Le terme en $x_2$ est uniforme sur une largeur $A=(1+D_2/\ell)\epsilon$. Le terme en $x_1$ et le balayage par le fil le convoluent avec un profil symétrique de support de largeur $D_2\epsilon/\ell+w=A$. Au centre, tout ce profil contribue ; à $x=A/2$, il n’en contribue que la moitié. Dans ce modèle,

$$\boxed{\Delta x_{1,\;1/2}=\left(1+\frac{D_2}{\ell}\right)\epsilon}.$$

Dans la limite d’un jet parallèle, c’est simplement le recouvrement d’un jet uniforme de $10\ \mu\mathrm m$ avec un fil de même largeur : le profil est triangulaire, de largeur à mi-hauteur $10\ \mu\mathrm m$ et de support $20\ \mu\mathrm m$. Une divergence de collimation explique une largeur supérieure. On ne peut faire de comparaison numérique fine en l’absence de valeur de $\ell$ et de tracé lisible. À titre de contrôle, la longueur d’onde de **matière** du césium vaut environ $10^{-11}\ \mathrm m$ : l’échelle angulaire de diffraction par une fente, de l’ordre de $10^{-6}\ \mathrm{rad}$, est petite.

**Pour le pic irradié**, plusieurs effets s’ajoutent à cette réponse géométrique :

- le nombre de cycles absorption-réémission fluctue, donc le recul dirigé total fluctue ;
- la réémission spontanée produit des reculs de directions variables : leur moyenne transverse s’annule, pas leur dispersion ;
- les atomes lents restent plus longtemps dans la lumière et ont aussi un temps de vol plus long jusqu’au détecteur ;
- une absorption en amont ou en aval de la zone de $20\ \mathrm{cm}$ n’a pas le même bras de levier pour produire un déplacement.

Ces mécanismes expliquent un élargissement distinct du déplacement moyen calculé en Q19.

## Partie V — Mesures expérimentales de la durée de vie de certains états excités de l’hélium

Ici, la position sert d’horloge. Il faut d’abord préparer des atomes rapides de vitesse connue, puis relier la puissance émise dans une tranche du jet à la probabilité de désexcitation dans cette tranche.

### Q21
> [!INDICATION]
> Se demander dans quelles conditions la position d’un atome indique sans ambiguïté le temps écoulé depuis sa préparation.

#### Solution

Il faut un jet balistique : entre préparation et désexcitation, l’atome doit conserver sa vitesse et sa direction. Une collision avec le gaz résiduel détruirait cette correspondance entre durée et distance. Elle pourrait aussi enlever l’énergie d’excitation autrement que par émission spontanée.

On impose donc un vide tel que **le libre parcours moyen soit très grand devant le trajet étudié**. Une simple diminution de l’intensité du signal ne serait pas le seul risque : des pertes collisionnelles dépendant de la distance modifieraient la durée de vie déduite de la pente.

### Q22
> [!INDICATION]
> Comparer le travail du champ du condensateur sur un atome neutre et sur une particule de charge $+e$.

#### Solution

Le champ entre les plaques est assimilé à un champ uniforme. Sur un atome neutre, il ne produit pas la force de translation nécessaire à l’accélération. Sur un cation $\mathrm{He}^+$, il exerce la force $e\vec E$, dont le travail est fixé par la tension.

**L’ionisation sert donc à régler la vitesse du jet.** La capture ultérieure d’un électron sert à préparer un état excité de l’atome neutre : ce sont deux opérations aux rôles différents.

### Q23
> [!INDICATION]
> Utiliser l’écart entre les deux niveaux internes. La tension entre les plaques intervient-elle dans cet écart ?

#### Solution

Un photon émis lors de la transition $2\to1$ emporte l’énergie $E_2-E_1$. La tension d’accélération détermine une énergie de translation et n’entre pas dans cette différence de niveaux. À la précision demandée, on utilise la longueur d’onde de transition

$$\boxed{\lambda=\frac{hc}{E_2-E_1}\simeq4{,}6\times10^{-7}\ \mathrm m}.$$

Le dénominateur a été converti en joules en multipliant $2{,}7$ par $1{,}6\times10^{-19}$. Le résultat, environ $460\ \mathrm{nm}$, se trouve dans le bleu.

### Q24
> [!INDICATION]
> Appliquer le théorème de l’énergie cinétique au cation. Convertir la masse molaire en masse d’une particule avant le calcul de vitesse.

#### Solution

La masse d’un cation est, à la précision utile, celle de l’atome :

$$m_{\rm He}\simeq\frac{4{,}0\times10^{-3}}{6{,}0\times10^{23}}\ \mathrm{kg}\simeq6{,}7\times10^{-27}\ \mathrm{kg}.$$

Pour une traversée accélératrice sous la tension $U$, le travail de la force électrique vaut $eU$. En négligeant l’énergie cinétique à la sortie du four, le bilan devient $m_{\rm He}v^2/2=eU$, soit

$$\boxed{v=\sqrt{\frac{2eU}{m_{\rm He}}}\simeq1{,}8\times10^6\ \mathrm{m\,s^{-1}}}.$$

Contrairement aux électrons de Q16, ces ions ont une vitesse très inférieure à $c$. Après neutralisation, on conserve cette vitesse pour décrire le vol des atomes.

### Q25
> [!INDICATION]
> Partir d’une **diminution de survie**, et non de la probabilité d’être encore excité. Passer ensuite d’un intervalle de temps à un intervalle de positions.

#### Solution

$P(t)$ est la probabilité qu’un atome préparé à $t=0$ n’ait pas encore émis à $t$. Ceux qui émettent dans l’intervalle sont ceux qui survivent à $t$ mais plus à $t+\mathrm dt$. À l’ordre un en $\mathrm dt$,

$$\mathrm dP_{\rm dés}=P(t)-P(t+\mathrm dt)=-P'(t)\,\mathrm dt.$$

En dérivant l’exponentielle,

$$\boxed{\mathrm dP_{\rm dés}=\frac{\mathrm dt}{\tau}e^{-t/\tau}}.$$

L’origine des abscisses est la zone de préparation. Comme $t=z/v$ et $\mathrm dt=\mathrm dz/v$, la loi spatiale est

$$\boxed{\mathrm dP_{\rm dés}=\frac{\mathrm dz}{v\tau}e^{-z/(v\tau)}}.$$

> [!PIEGE]
> $\mathrm dt/\tau$ seul est la probabilité **conditionnelle** d’émettre dans l’intervalle, sachant que l’atome est encore excité. Pour un atome pris au départ du jet, il faut conserver le facteur de survie.

### Q26
> [!INDICATION]
> Une probabilité par atome ne donne pas encore une puissance. Combien d’atomes préparés entrent dans le jet par seconde ? Quelle énergie le détecteur recueille-t-il par désexcitation, en moyenne ?

#### Solution

La densité $n^\ast$ est celle des atomes préparés à l’entrée du trajet. En une seconde, un volume $Sv$ franchit une section fixe. Le débit d’atomes vaut donc $\Phi=n^\ast Sv$.

La proportion de ces atomes qui émet entre $z$ et $z+\mathrm dz$ est donnée par Q25. Le débit de photons émis dans cette tranche est $\Phi\,\mathrm dP_{\rm dés}$. Chaque photon transporte $E_2-E_1$, mais seule une fraction $K$ du rayonnement est collectée. D’où

$$\boxed{\mathrm dI(z)=K(E_2-E_1)\frac{n^\ast S}{\tau}e^{-z/(v\tau)}\,\mathrm dz}.$$

On retrouve le résultat en comptant les atomes encore excités dans la tranche : ils sont $n^\ast e^{-z/(v\tau)}S\,\mathrm dz$, et chacun a un taux conditionnel de désexcitation $1/\tau$. Les deux raisonnements utilisent le facteur de survie **une seule fois**.

> [!METHODE]
> L’intégrale de $i(z)$ sur tout le trajet doit redonner $K\Phi(E_2-E_1)$ : dans ce modèle, chaque atome préparé finit par émettre un photon. C’est un contrôle du facteur $v$ et des unités de puissance.

### Q27
> [!INDICATION]
> Écrire l’équation de la tangente avec $i(0)$ et $i'(0)$. Son intersection avec l’axe suffit : il n’est pas nécessaire de connaître l’étalonnage absolu du détecteur.

#### Solution

La puissance par unité de longueur est de la forme $i(z)=i(0)e^{-z/(v\tau)}$. À l’origine,

$$i'(0)=-\frac{i(0)}{v\tau}.$$

La tangente s’annule donc à l’abscisse $\ell=-i(0)/i'(0)=v\tau$. Le coefficient de collection, la section du jet et sa densité disparaissent du rapport. Finalement,

$$\boxed{\tau=\frac{4{,}2\times10^{-2}\ \mathrm m}{v}\simeq2{,}4\times10^{-8}\ \mathrm s}.$$

Il s’agit d’environ $24\ \mathrm{ns}$. La courbe elle-même n’est pas nulle en $\ell$ : c’est **sa tangente** qui y coupe l’axe, tandis que $i(\ell)=i(0)/e$.

## Partie VI — Irradiation d’une vapeur d’hydrogène atomique

Une première modélisation ne retient que deux énergies et leur attribue les poids indiqués dans le texte. On teste ensuite ce qui se passe si l’on compte tous les états de l’atome isolé. Il importe de ne pas modifier le premier modèle avant la question qui le demande.

### Q28
> [!INDICATION]
> Raisonner d’abord pour un atome au repos, puis pour le même atome en mouvement par rapport au détecteur.

#### Solution

Le photon incident possède une énergie fixée. Le coût énergétique de l’arrachement dépend du niveau sur lequel se trouvait l’électron. Dans le référentiel de l’atome, le photon peut donc laisser deux valeurs distinctes de l’énergie cinétique d’éjection. Les deux populations initiales donnent les **deux pics**.

Toutefois, les atomes ne sont pas tous au repos dans le laboratoire. À la vitesse d’éjection relative à l’atome s’ajoute sa vitesse thermique. Pour une vitesse thermique petite devant la vitesse d’éjection, c’est au premier ordre la projection de la vitesse de l’atome sur la direction d’éjection qui modifie la norme mesurée. La dispersion de cette projection est de l’ordre de $\sqrt{k_BT/M}$ : augmenter $T$ rend donc chaque pic plus large. Cette explication ne consiste pas à transférer toute l’énergie de translation de l’atome à son seul électron.

### Q29
> [!INDICATION]
> Choisir une même origine d’énergie pour le niveau lié et le continuum. Quel signe doit avoir l’énergie de l’électron avant l’absorption ?

#### Solution

Le continuum commence à l’énergie zéro et l’énergie d’ionisation depuis le fondamental est $E_i>0$. Les niveaux liés de l’hydrogène sont

$$\boxed{E_n=-\frac{E_i}{n^2}}.$$

Le bilan, dans le référentiel de l’atome, compte l’énergie du photon **et** celle du système initial. L’ion est beaucoup plus massif que l’électron ; en négligeant son énergie de recul et en traitant le photoélectron comme non relativiste, on obtient

$$\frac12mv_n^2=h\nu-\frac{E_i}{n^2}.$$

Les vitesses centrales sont donc

$$\boxed{v_1=\sqrt{\frac{2(h\nu-E_i)}m}}$$

$$\boxed{v_2=\sqrt{\frac{2(h\nu-E_i/4)}m}}.$$

Leur classement fournit un contrôle de signe : $v_2>v_1$, car l’atome initialement excité demande moins d’énergie pour être ionisé. Une grande énergie photonique devant $E_i$ n’oblige pas à supposer le photoélectron relativiste ; le calcul classique suppose son énergie cinétique petite devant $mc^2$.

### Q30
> [!INDICATION]
> Former un rapport pour éliminer la constante de normalisation. Pour discuter la valeur obtenue, comparer à la fois une échelle astronomique de température et les énergies du modèle.

#### Solution

Selon la loi fournie, la différence d’énergie qui intervient est l’écart entre les niveaux, non le seuil d’ionisation depuis le fondamental :

$$\frac{N(E_2)}{N(E_1)}=\exp\!\left(-\frac{3E_i}{4k_BT}\right).$$

Le logarithme du rapport inverse vaut $5\ln 10$. La température s’écrit donc

$$\boxed{T=\frac{3E_i}{4k_B\,5\ln 10}\simeq1{,}0\times10^4\ \mathrm K}.$$

Une telle température est plausible à la surface d’une étoile chaude : elle vaut environ $1{,}7$ fois la température de la photosphère solaire. De plus $k_BT\simeq0{,}89\ \mathrm{eV}$, tandis que l’écart des niveaux vaut $3E_i/4$, soit environ $10\ \mathrm{eV}$. Le faible rapport de populations n’est donc pas paradoxal.

On peut apprécier la limite de la troncature : si l’on ajoutait le niveau 3 avec la même règle sans dégénérescence, son rapport de population au fondamental serait $\exp[-(8E_i/9)/(k_BT)]\simeq1{,}2\times10^{-6}$. C’est peu devant la population du fondamental, mais pas strictement nul devant celle du niveau 2. La température obtenue est une **estimation de modèle** ; elle ne fixe pas à elle seule la fraction ionisée de l’étoile.

### Q31
> [!INDICATION]
> Contrairement au rapport de Q30, la somme des populations contient encore la constante cherchée. Quelle valeur doit prendre cette somme ?

#### Solution

Le nombre total d’atomes de l’échantillon à deux niveaux vérifie

$$N=C\left[e^{-E_1/(k_BT)}+e^{-E_2/(k_BT)}\right].$$

En remplaçant les deux énergies négatives,

$$\boxed{C=\frac{N}{e^{E_i/(k_BT)}+e^{E_i/(4k_BT)}}}.$$

Les exponentielles du dénominateur ont un exposant **positif** parce que l’on a pris le continuum pour origine. Cela ne renverse pas l’ordre des populations : l’exponentielle du niveau fondamental est la plus grande. Un changement de zéro d’énergie changerait $C$ mais non les populations normalisées.

### Q32
> [!INDICATION]
> Pour un $n$ fixé, compter les valeurs du nombre quantique magnétique pour chaque nombre quantique orbital, puis prendre en compte le spin.

> [!INDICATION]
> Dans la somme de normalisation, examiner le terme général lorsque l’énergie se rapproche du seuil d’ionisation. Tend-il même vers zéro ?

#### Solution

Pour $l$ allant de $0$ à $n-1$, le nombre quantique magnétique prend $2l+1$ valeurs. La somme des $n$ premiers entiers impairs vaut $n^2$. Il y a deux états de spin pour chaque orbitale, ce qui donne

$$\boxed{g_n=2n^2}.$$

Pour l’atome d’hydrogène, il n’y a bien sûr qu’un électron : $g_n$ compte ses états possibles de même énergie. Considéré comme capacité d’une couche, ce nombre est le nombre maximal d’électrons, à raison d’un par état spin-orbital.

Le poids $Ce^{-E_n/(k_BT)}$ s’applique maintenant à **chacun** de ces états. Après regroupement par énergie, la normalisation conduirait à

$$C=\frac{N}{\displaystyle\sum_{n=1}^\infty g_n e^{-E_n/(k_BT)}}.$$

Or le terme général du dénominateur vérifie

$$2n^2\exp\!\left(\frac{E_i}{n^2k_BT}\right)\underset{n\to\infty}{\sim}2n^2.$$

Il ne tend pas vers zéro. Le dénominateur diverge et la distribution n’est pas normalisable. Écrire simplement « $C=0$ » ne résout rien : avec $C=0$, tous les niveaux auraient une population nulle et ne pourraient totaliser $N>0$.

### Q33
> [!INDICATION]
> Au lieu de chercher une nouvelle manipulation de la série, interroger l’hypothèse physique utilisée pour ses derniers termes. Quelle taille aurait un atome dans un état de très grand $n$ ?

#### Solution

Le rayon donné croît comme $r_n=r_1n^2$. Des états de plus en plus proches du seuil d’ionisation correspondent donc à des orbitales de plus en plus étendues. Or, dans une vapeur de densité $N/V$, l’espacement moyen a pour ordre de grandeur

$$b\sim\left(\frac VN\right)^{1/3}.$$

Lorsque $r_n$ approche cette longueur, l’environnement perturbe fortement l’électron. On ne peut plus reprendre sans modification les niveaux discrets d’un atome **isolé**. La dimension finie du milieu fournit elle aussi une limite aux tailles accessibles.

Un modèle simple arrête la somme vers $n_{\max}$ déterminé en ordre de grandeur par $r_1n_{\max}^2\sim b$. Il donne

$$\boxed{n_{\max}\sim\sqrt{\frac{b}{r_1}}}.$$

La somme sur les niveaux ainsi conservés est finie ; il n’existe pas de coupure numérique universelle indépendante de la densité. Pour cet argument, seul le rapport $r_n/r_1$ est nécessaire. Si la charge est exprimée en coulombs, le coefficient correct en SI est $r_1=4\pi\varepsilon_0\hbar^2/(me^2)$ ; le facteur électrostatique n’apparaît pas dans la formule extraite.

> [!METHODE]
> Une divergence peut signaler qu’on a extrapolé un modèle au-delà de son domaine physique. Ici, l’indice $n$ compte des états dont la taille change : c’est cette taille, et non un artifice de sommation, qui conduit à réexaminer les grands indices.

## Bilan

- **Choisir la grandeur qui décroît.** L’énergie d’un oscillateur est quadratique en son amplitude. Une même émission conduit à deux temps à $1/e$ selon que l’on suit le champ ou l’intensité. Pour comparer deux longueurs de cohérence, annoncer aussi si la largeur est en hertz ou en radians par seconde.
- **Identifier ce que mesure l’écran.** Dans l’expérience électronique, il accumule des événements tirés selon une densité de probabilité. Dans l’expérience du césium, le centre de la distribution mesure un recul moyen ; son étalement dépend aussi des fentes et du détecteur.
- **Transformer une probabilité en puissance.** Pour l’hélium, la chaîne complète est : probabilité dans une tranche, débit d’atomes, énergie par photon, fraction collectée. La pente relative du profil permet ensuite de s’affranchir de l’étalonnage en puissance.
- **Tester l’hypothèse qui rend un calcul possible.** Comparer durée de vie et période en Q3, vitesse et $c$ en Q16, taille d’orbitale et espacement des atomes en Q33 : chacun de ces contrôles décide si l’interprétation du résultat est légitime.
