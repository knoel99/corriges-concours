# X-ENS PC — Chimie 2012 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette composition de chimie de la filière PC dure quatre heures et se traite sans calculatrice. Elle comporte deux problèmes. Le premier étudie un système photochrome, de la structure du solide à la mesure des rendements quantiques de deux réactions inverses. Le second suit plusieurs applications de la cycloaddition de Huisgen, de la régiosélectivité jusqu’à la synthèse d’un caténane.

Le premier problème se divise en deux blocs indépendants. Une copie peut commencer par la cristallographie et l’équilibre de dissolution, ou directement par Beer-Lambert et le suivi cinétique. Les calculs de maille, les configurations électroniques et le bilan de matière sont des points d’entrée courts. En chimie organique, un cycle numéroté et une convention de faces conservée d’une étape à l’autre évitent de devoir redessiner toute la séquence. Les numéros du sujet redémarrent au deuxième problème.

## Premier problème — Étude de l’efficacité d’une réaction photochrome

## 1. Structure cristalline et processus de solubilisation

## 1.1 Structure cristalline des cristaux de O

**Rappel de cours.** La maille conventionnelle rend visible la symétrie du réseau. Pour compter les motifs, rapporter chaque position au nombre de mailles conventionnelles qui la partagent. Pour discuter la cohésion, passer de la géométrie de la maille à la nature des entités, puis à l’orientation de leurs moments dipolaires.

### Q1.1.1

> [!INDICATION]
> Dans un prisme droit à bases rectangulaires, distinguer l’angle entre les arêtes de base et ceux que forme une arête verticale avec la base.

#### Solution
Les vecteurs de maille sont deux à deux perpendiculaires.

**Les trois angles $\alpha$, $\beta$ et $\gamma$ valent $90^\circ$.**

### Q1.1.2

> [!INDICATION]
> Dessiner d’abord le pavé distinct d’un cube. Pour chaque face, placer une sphère au point de rencontre des diagonales.

#### Solution
La maille conventionnelle est un **pavé rectangle** d’arêtes $a<b<c$, avec une sphère centrée à chacun des huit sommets et au centre de chacune des six faces. Le tableau spécifie la représentation en coordonnées fractionnaires dans la base $(\vec a,\vec b,\vec c)$.

Les trois coupes horizontales ci-dessous montrent les centres des sphères en projection sur la base rectangulaire. Le plan intermédiaire porte les centres des quatre faces latérales.

```text
  z = 0         z = 1/2        z = 1
●───────●     ┌───●───┐     ●───────●
│       │     │       │     │       │
│   ●   │     ●       ●     │   ●   │
│       │     │       │     │       │
●───────●     └───●───┘     ●───────●
```

| Position des centres des sphères | Coordonnées fractionnaires |
|---|---|
| Sommets | $(u,v,w)$ avec $u,v,w$ pris indépendamment dans $\{0,1\}$ |
| Faces normales à $\vec a$ | $(0,\tfrac12,\tfrac12)$ et $(1,\tfrac12,\tfrac12)$ |
| Faces normales à $\vec b$ | $(\tfrac12,0,\tfrac12)$ et $(\tfrac12,1,\tfrac12)$ |
| Faces normales à $\vec c$ | $(\tfrac12,\tfrac12,0)$ et $(\tfrac12,\tfrac12,1)$ |

### Q1.1.3

> [!INDICATION]
> Compter les mailles qui partagent un sommet, puis celles qui partagent une face. Exprimer enfin la masse d’une molécule à partir de la masse molaire.

#### Solution
Chaque sommet est partagé par huit mailles, chaque face par deux.

$Z=\frac{8}{8}+\frac{6}{2}.$

On compte donc **quatre molécules par maille**.

La maille a pour volume $abc$. Si $M_O$ est la masse molaire de O, sa masse vaut $4M_O/N_A$.

$$\boxed{\rho=\frac{4M_O}{N_Aabc}}$$

### Q1.1.4

> [!INDICATION]
> Dans le repère orthogonal, lire les deux déplacements nécessaires pour atteindre le centre de la face depuis son sommet.

#### Solution
Le vecteur du sommet au centre de la face est $(\vec a+\vec b)/2$ si l’on part de l’origine. La distance est la moitié de la diagonale du rectangle.

$$\boxed{d=\frac{\sqrt{a^2+b^2}}{2}}$$

### Q1.1.5

> [!INDICATION]
> Identifier l’entité qui subsiste quand le solide se sépare en unités structurales.

#### Solution
C’est un **cristal moléculaire**. Les unités sont les molécules neutres de O. Le diiode solide et le dioxyde de carbone solide sont deux autres cristaux moléculaires.

### Q1.1.6

> [!INDICATION]
> Comparer la facilité de déplacer une molécule et celle de transporter une charge à travers un réseau d’entités neutres.

#### Solution
Ces solides ont en général une faible dureté et se clivent ou se cassent assez facilement. Ils sont **isolants électriques**, en l’absence de porteurs de charge mobiles. Ils conduisent généralement mal la chaleur et leur température de fusion ou de sublimation est souvent modérée, du fait des interactions intermoléculaires.

### Q1.1.7

> [!INDICATION]
> Partir de la valeur du moment dipolaire, puis examiner la dépendance en distance de l’interaction entre deux dipôles permanents.

#### Solution
La forte polarité de O favorise les **interactions de van der Waals entre dipôles permanents** (interaction de Keesom). Les contributions de dispersion et d’induction peuvent aussi intervenir. L’échelle énergétique par mole de paires varie comme $N_A\mu^2/(4\pi\varepsilon_0 r^3)$, à un facteur angulaire près. Avec $\mu=9{,}0$ D et une séparation moléculaire de l’ordre du nanomètre, on obtient environ $5\,\mathrm{kJ\,mol^{-1}}$ avant le facteur d’orientation. L’échelle attendue va ainsi de **quelques unités à quelques dizaines de $\mathrm{kJ\,mol^{-1}}$** selon la distance et l’orientation. Aucune distance numérique n’est fournie pour préciser cette estimation.

### Q1.1.8

> [!INDICATION]
> Appeler $\vec r$ le vecteur entre les deux molécules. Comparer deux dipôles sur une même ligne et deux dipôles côte à côte, en essayant les deux sens dans chaque cas.

#### Solution
Pour deux dipôles séparés par $r$, le signe de l’énergie est celui du facteur angulaire suivant.

$$U=\frac{\vec\mu_1\cdot\vec\mu_2-3(\vec\mu_1\cdot\hat r)(\vec\mu_2\cdot\hat r)}{4\pi\varepsilon_0r^3}$$

| Position relative | Orientation attractive | Agencement des molécules |
|---|---|---|
| Axiale, sur la ligne des centres | $\uparrow\,\uparrow$, flèches parallèles à cette ligne | Deux $\Lambda$ de même sens, empilés sur l’axe de leurs bissectrices, pointe vers ouverture |
| Latérale, côte à côte | $\uparrow\,\downarrow$, flèches perpendiculaires à la ligne des centres | Un $\Lambda$ et un $\vee$ côte à côte |

À même distance, le facteur angulaire vaut $-2\mu^2$ pour la paire axiale et $-\mu^2$ pour la paire latérale. La première est donc plus attractive dans le modèle ponctuel. Ces deux orientations décrivent des motifs favorables entre voisins, à distinguer d’une détermination complète de l’orientation de toutes les molécules de la maille.

> [!METHODE]
> Une orientation « antiparallèle » ne suffit pas à identifier le signe de $U$. Il faut aussi indiquer la direction du segment qui joint les dipôles. En alignement axial, les dipôles de même sens mettent face à face des extrémités de signes opposés.

## 1.2 Étude de la solubilité de O dans le chloroforme

**Rappel de cours.** En phase condensée, l’état standard et le corps pur à la pression du système coïncident à la pression standard. Le passage du corps pur au mélange idéal ajoute un terme logarithmique. Séparer ces deux opérations fixe sans ambiguïté le signe de l’enthalpie libre de fusion.

### Q1.2.1

> [!INDICATION]
> Préciser à la fois la composition, la phase de référence et la pression de l’état standard.

#### Solution
L’état standard est **le constituant pur dans la phase condensée considérée**, à la température $T$ et à la pression standard $p^\circ=1$ bar. La phase liquide pure peut être prise comme référence même si elle est métastable à cette température.

### Q1.2.2

> [!INDICATION]
> Lire le potentiel chimique dans la différentielle de $G$, puis identifier la grandeur thermodynamique conjuguée à la pression.

#### Solution
Le potentiel chimique est l’enthalpie libre molaire partielle.

$$\mu_i=\left(\frac{\partial G}{\partial n_i}\right)_{T,p,n_{j\ne i}}$$

À température et composition fixées, sa dérivée par rapport à la pression est le volume molaire partiel $\bar V_i$.

$$\left(\frac{\partial\mu_i}{\partial p}\right)_{T,\{n_j\}}=\bar V_i$$

Pour le corps pur, $\bar V_i$ est son volume molaire, positif, et $\mu_i$ croît avec $p$.

### Q1.2.3

> [!INDICATION]
> Intégrer la dérivée en pression depuis l’état standard. Comparer l’importance du terme obtenu pour un condensé et pour un gaz.

#### Solution
Pour le corps pur condensé, l’intégration à température constante donne

$$\mu^*_{i,\mathrm{cd}}(T,p)=\mu^\circ_{i,\mathrm{cd}}(T)+\int_{p^\circ}^{p}V^*_{m,i}(T,p')\,\mathrm dp'.$$

Avec un volume molaire presque constant, la correction vaut approximativement $V^*_{m,i}(p-p^\circ)$. Aux pressions modérées envisagées, elle est négligée.

$$\boxed{\mu^*_{i,\mathrm{cd}}(T,p)\simeq\mu^\circ_{i,\mathrm{cd}}(T)}$$

### Q1.2.4

> [!INDICATION]
> Identifier les constituants du cristal et reprendre la référence de corps pur dans la phase adéquate.

#### Solution
Le cristal est du O solide pur. Dans l’approximation précédente,

$$\boxed{\mu_{O,s}(T,p)\simeq\mu^\circ_{O,s}(T)}$$

### Q1.2.5

> [!INDICATION]
> Écrire le logarithme de l’activité avec la convention du corps pur, puis appliquer l’approximation en pression.

#### Solution
Dans un mélange idéal condensé, chaque activité dans la convention du corps pur vaut la fraction molaire $x_i$. On a exactement dans ce modèle

$$\mu_{i,l}(T,p,x_i)=\mu^*_{i,l}(T,p)+RT\ln x_i.$$

En négligeant la correction en pression de Q1.2.3,

$$\boxed{\mu_{i,l}(T,p,x_i)\simeq\mu^\circ_{i,l}(T)+RT\ln x_i}$$

### Q1.2.6

> [!INDICATION]
> Remplacer l’indice générique par celui du soluté, sans changer la phase du corps pur de référence.

#### Solution
Dans la solution de chloroforme supposée idéale,

$$\boxed{\mu_{O,l}(T,p,x_O)\simeq\mu^\circ_{O,l}(T)+RT\ln x_O}$$

### Q1.2.7

> [!INDICATION]
> Considérer le transfert infinitésimal d’une mole de O du solide vers la solution à température et pression fixées.

#### Solution
À saturation, O peut passer d’une phase à l’autre sans variation d’enthalpie libre au premier ordre.

$$\boxed{\mu_{O,s}(T,p)=\mu_{O,l}(T,p,x_O)}$$

### Q1.2.8

> [!INDICATION]
> Isoler la différence « liquide pur moins solide pur ». Vérifier son signe pour une fraction molaire inférieure à un.

#### Solution
L’égalité des potentiels chimiques donne $\mu^\circ_{O,s}(T)=\mu^\circ_{O,l}(T)+RT\ln x_O$. Pour la fusion standard de O, il vient

$\Delta_{\mathrm{fus}}G^\circ(T)=\mu^\circ_{O,l}(T)-\mu^\circ_{O,s}(T).$

$\boxed{\Delta_{\mathrm{fus}}G^\circ(T)=-RT\ln x_O}$

### Q1.2.9

> [!INDICATION]
> Appliquer Gibbs–Helmholtz à $\Delta_{\mathrm{fus}}G^\circ/T$. Le facteur $T$ dans l’expression précédente se simplifie.

#### Solution
Gibbs–Helmholtz appliquée aux états standards donne

$$\frac{\mathrm d}{\mathrm dT}\left(\frac{\Delta_{\mathrm{fus}}G^\circ}{T}\right)=-\frac{\Delta_{\mathrm{fus}}H^\circ}{T^2}.$$

Le remplacement de $\Delta_{\mathrm{fus}}G^\circ/T$ par $-R\ln x_O$ donne, le long de la courbe de saturation du modèle,

$$\boxed{\frac{\mathrm d\ln x_O}{\mathrm dT}=\frac{\Delta_{\mathrm{fus}}H^\circ}{RT^2}}$$

### Q1.2.10

> [!INDICATION]
> Utiliser la coexistence des deux phases pures à la température de fusion pour fixer la constante d’intégration. Intégrer $1/T^2$ avec soin.

> [!INDICATION]
> Pour remplacer l’état de référence du solide par celui du liquide pur, écrire d’abord leur égalité à la température de coexistence.

#### Solution
À la température de fusion, $\Delta_{\mathrm{fus}}G^\circ(T_{\mathrm{fus}})=0$, donc $x_O(T_{\mathrm{fus}})=1$. À enthalpie standard de fusion constante, l’intégration donne

$$\ln x_O(T)=-\frac{\Delta_{\mathrm{fus}}H^\circ}{R}\left(\frac{1}{T}-\frac{1}{T_{\mathrm{fus}}}\right).$$

$$\boxed{x_O(T)=\exp\left[-\frac{\Delta_{\mathrm{fus}}H^\circ}{R}\left(\frac{1}{T}-\frac{1}{T_{\mathrm{fus}}}\right)\right]}$$

> [!PIEGE]
> Pour une fusion endothermique, vérifier que le résultat donne $x_O<1$ au-dessous de $T_{\mathrm{fus}}$ et tend vers 1 quand on approche cette température.

### Q1.2.11

> [!INDICATION]
> Convertir mentalement la donnée en masse dissoute par litre, puis examiner la polarité et la polarisabilité du solvant.

#### Solution
Une solubilité massique de **$350\,\mathrm{g\,L^{-1}}$ est élevée**. La fraction molaire de $0{,}051$ est compatible avec cette forte masse dissoute, vu la masse molaire du soluté. Le chloroforme est un solvant moléculaire polarisable et faiblement polaire. Il peut solvater la molécule O par des interactions de dispersion et des interactions polaires, ce qui rend une bonne solubilité plausible. La valeur dépend aussi de la cohésion du cristal et de la température, comme l’illustre le modèle de fusion. Elle ne se déduit pas de la seule polarité.

## 2. Détermination des rendements quantiques

## 2.1 Génération d’une lumière monochromatique

**Rappel de cours.** Une raie d’émission correspond à une différence d’énergie positive entre le niveau initial et le niveau final. Dans la suite, une longueur d’onde d’irradiation s’interprète au moyen des spectres d’absorption des deux formes, même lorsque la source la fournit intensément.

### Q2.1.1

> [!INDICATION]
> Pour Hg, partir de Xe et compléter les sous-couches occupées en contrôlant le compte total d’électrons.

#### Solution
Dans l’état fondamental, les configurations sont

$$\boxed{\mathrm{Xe}:\ [\mathrm{Kr}]\,4d^{10}5s^25p^6}$$

$$\boxed{\mathrm{Hg}:\ [\mathrm{Xe}]\,4f^{14}5d^{10}6s^2}$$

Xe possède une couche de valence complète. Pour Hg, les sous-couches $5d$ et $6s$ sont pleines. Ces configurations fermées rendent les atomes peu réactifs dans les conditions considérées, Xe ayant la configuration d’un gaz noble.

### Q2.1.2

> [!INDICATION]
> Placer le xénon à partir de la fin de sa configuration de valence.

#### Solution
Le xénon appartient à la **famille des gaz nobles**, groupe 18.

### Q2.1.3

> [!INDICATION]
> Faire la différence entre les deux niveaux en eV, puis utiliser l’équivalence approchée $hc\simeq1240\,\mathrm{eV\,nm}$.

> [!INDICATION]
> Tester un demi-tour normal au plan du cycle et un demi-tour autour d’un axe contenu dans ce plan. Le premier préserve les signes et le second les inverse.

#### Solution
Le photon émis emporte l’énergie perdue par l’atome.

$E_\gamma=E_3-E_1.$

Numériquement, le photon a une énergie de $2{,}27\,\mathrm{eV}$.

$\lambda=\frac{hc}{E_\gamma}.$

$\boxed{\lambda\simeq547\,\mathrm{nm}}$

La radiation se situe **dans le vert du domaine visible**.

## 2.2 Étude de la réaction photochrome

### Q2.2.1

> [!INDICATION]
> Utiliser la portion visible du spectre et le tableau des couleurs complémentaires. Dans la zone où O absorbe très peu, attribuer l’absorbance des mélanges à F.

#### Solution
O absorbe surtout dans l’UV et sa solution est **pratiquement incolore**. La fermeture du cycle étend l’absorption vers le visible. La bande visible de F se situe principalement dans le violet, avec une queue vers le bleu. Par complémentarité, la solution de F présente donc une **teinte jaune-vert**. La figure 4 donne les spectres de mélanges photostationnaires et permet cette attribution qualitative.

### Q2.2.2

> [!INDICATION]
> Comparer les longueurs des flèches verticales de la figure 1B et relier le sens du déplacement spectral à $E_\gamma=hc/\lambda$.

#### Solution
L’écart entre $S_0$ et $S_1$ est plus grand pour O que pour F. L’excitation de O demande donc un photon plus énergétique. **F absorbe à des longueurs d’onde plus grandes**, en accord avec la conjugaison plus étendue dans la forme fermée.

### Q2.2.3

> [!INDICATION]
> Pour chaque transformation, partir de la forme à faire disparaître. Repérer une zone où son absorption est appréciable.

#### Solution
Pour **O → F**, on irradie dans l’**ultraviolet**, par exemple à 313 ou 365 nm. Pour privilégier **F → O**, on irradie dans le **visible de courte longueur d’onde**, du côté violet à bleu de la bande de F (par exemple vers $440\,\mathrm{nm}$), là où O absorbe peu. Si les deux espèces absorbent, les deux sens peuvent se produire.

### Q2.2.4

> [!INDICATION]
> Une radiation visible peut être trop peu énergétique pour les deux formes. Reporter la longueur d’onde calculée sur le prolongement du spectre.

> [!INDICATION]
> Conserver les faces de Q2.2.3 pendant un basculement de chaise. Compter ensuite combien de groupes de chaque type sont axiaux.

#### Solution
À environ $547\,\mathrm{nm}$, le spectre est au-delà de la bande visible exploitable, qui s’éteint vers $480\,\mathrm{nm}$. **La raie verte ne permet efficacement ni la cyclisation ni la cycloréversion** dans les conditions du sujet.

## 2.3 Détermination de l’intensité absorbée par O

**Rappel de cours.** L’absorbance est décadique. Dans l’équation locale d’atténuation, la dérivée porte sur le flux transmis et le coefficient contient $\ln 10$. Dans un mélange homogène, chaque espèce prélève à toute abscisse la même fraction du flux total absorbé.

### Q2.3.1

> [!INDICATION]
> Préciser à quelle longueur d’onde sont pris les coefficients et ce qui rend l’absorbance additive.

#### Solution
À longueur d’onde fixée, l’absorbance d’une solution homogène est proportionnelle à l’épaisseur traversée et à la concentration de l’espèce absorbante. Pour une épaisseur $x$,

$$A_i(x)=\varepsilon_i[i]x.$$

Les absorbances s’additionnent pour des absorbeurs indépendants. La loi s’applique à un rayonnement suffisamment monochromatique et à une solution diluée, homogène, sans diffusion notable, avec des coefficients d’absorption indépendants de la concentration.

### Q2.3.2

> [!INDICATION]
> Vérifier que l’absorbance est nulle à l’entrée de la cuve et positive lorsque le flux diminue.

#### Solution
$$\boxed{A(x)=\log_{10}\left(\frac{I_0}{I_t(x)}\right)}$$

### Q2.3.3

> [!INDICATION]
> Sommer les absorbances et inverser le logarithme. Utiliser $10^{-u}=\exp(-u\ln 10)$.

#### Solution
Posons $k=\varepsilon'_O[O]+\varepsilon'_F[F]$, avec $\varepsilon'_i=\varepsilon_i\ln 10$. L’absorbance sur la distance $x$ vaut $(\varepsilon_O[O]+\varepsilon_F[F])x$, d’où

$$\boxed{I_t(x)=I_0\exp(-kx)}$$

### Q2.3.4

> [!INDICATION]
> Remplacer le flux local dans la loi différentielle donnée pour la seule espèce O.

#### Solution
$$\boxed{\mathrm d I_{a,O}(x)=\varepsilon'_O[O]I_0\exp(-kx)\,\mathrm dx}$$

Ici $k=\varepsilon'_O[O]+\varepsilon'_F[F]$ contient l’atténuation due aux deux espèces.

### Q2.3.5

> [!INDICATION]
> À composition uniforme, le coefficient dans l’exponentielle est constant pendant l’intégration spatiale.

#### Solution
En intégrant de $0$ à $l$, pour $k>0$, on obtient

$$I_{a,O}(l)=\frac{I_0\varepsilon'_O[O]}{k}\left(1-\exp(-kl)\right).$$

L’identification donne

$$\boxed{\alpha'_O=\frac{I_0\varepsilon'_O[O]}{\varepsilon'_O[O]+\varepsilon'_F[F]}}$$

$$\boxed{A'=l\left(\varepsilon'_O[O]+\varepsilon'_F[F]\right)}$$

Si les deux espèces sont transparentes, l’absorption est nulle.

### Q2.3.6

> [!INDICATION]
> Annuler le facteur $\ln 10$ dans la fraction et le conserver pour transformer l’exponentielle. Contrôler le résultat en sommant les flux des deux espèces.

#### Solution
Avec $A=l(\varepsilon_O[O]+\varepsilon_F[F])$, on a $A'=A\ln 10$. Les deux flux absorbés sont ainsi

$$\boxed{I_{a,O}(l)=\alpha_O(1-10^{-A})}$$

$$\boxed{\alpha_O=I_0\frac{\varepsilon_O[O]}{\varepsilon_O[O]+\varepsilon_F[F]}}$$

$$\boxed{I_{a,F}(l)=I_0\frac{\varepsilon_F[F]}{\varepsilon_O[O]+\varepsilon_F[F]}(1-10^{-A})}$$

La somme est $I_0(1-10^{-A})$, le flux incident diminué du flux transmis.

> [!METHODE]
> Le facteur de partage contient le produit du coefficient d’absorption par la concentration. Une espèce minoritaire peut absorber la majeure partie des photons si son coefficient est assez grand.

## 2.4 Obtention d’un état photostationnaire

**Rappel de cours.** Un rendement quantique convertit un débit de photons absorbés en débit de transformation. À l’état photostationnaire, les concentrations sont constantes sous irradiation car les débits des deux réactions se compensent. Pendant toute l’évolution, le modèle conserve $[O]+[F]$.

### Q2.4.1

> [!INDICATION]
> Identifier l’absorbeur et le produit pour la cycloréversion.

#### Solution
Pour F → O, le rendement compte les molécules de O formées par F excité.

$$\boxed{\phi_F=\frac{\text{nombre de molécules de O formées par F → O}}{\text{nombre de photons absorbés par F}}}$$

### Q2.4.2

> [!INDICATION]
> Examiner séparément ce qui peut se produire après absorption d’un photon par chacune des deux formes.

#### Solution
À $365\,\mathrm{nm}$, **la cyclisation O → F et la cycloréversion F → O** peuvent toutes deux se produire dès lors que les deux formes sont présentes.

### Q2.4.3

> [!INDICATION]
> Affecter un signe à chaque variation de $[O]$. Les flux de photons donnés par l’énoncé sont molaires.

#### Solution
La cyclisation consomme O et la cycloréversion le régénère. La division par $V$ convertit les débits molaires en vitesses de variation de concentration.

$$\boxed{\frac{\mathrm d[O]}{\mathrm dt}=\frac{-\phi_O I_{a,O}(l)+\phi_F I_{a,F}(l)}{V}}$$

### Q2.4.4

> [!INDICATION]
> Annuler la dérivée. Dans le bilan de photons absorbés, repérer le facteur commun aux deux flux.

#### Solution
À l’EPS, $\mathrm d[O]/\mathrm dt=0$. En simplifiant le flux total absorbé et le dénominateur commun issus de Q2.3.6, pour une solution effectivement irradiée et absorbante, il reste

$$\phi_O\varepsilon_O[O]_{\mathrm{EPS}}=\phi_F\varepsilon_F[F]_{\mathrm{EPS}}.$$

$$\boxed{\left(\frac{[O]}{[F]}\right)_{\mathrm{EPS}}=\frac{\varepsilon_F\phi_F}{\varepsilon_O\phi_O}}$$

### Q2.4.5

> [!INDICATION]
> À partir de O seul, relier la quantité disparue de O à la quantité apparue de F.

#### Solution
La concentration totale se conserve et vaut $C_{\mathrm{tot}}=[O]+[F]$. Puisque F est absent initialement,

$$\boxed{X_F=\frac{[F]}{[O]+[F]}}$$

### Q2.4.6

> [!INDICATION]
> Diviser le numérateur et le dénominateur de la fraction précédente par $[F]$.

#### Solution
Le remplacement du rapport $[O]/[F]$ par sa valeur stationnaire donne

$$\boxed{X_{F,\mathrm{EPS}}=\frac{\varepsilon_O\phi_O}{\varepsilon_O\phi_O+\varepsilon_F\phi_F}}$$

### Q2.4.7

> [!INDICATION]
> Comparer les deux spectres au même point de lecture, dans la partie visible où l’absorbance de O est presque nulle.

#### Solution
Sur la figure 4, vers $440\,\mathrm{nm}$, la courbe de l’EPS préparé à 365 nm est au-dessus de celle de l’EPS préparé à 313 nm. À cette **même longueur d’onde de lecture**, F absorbe davantage que O. Pour une même cuve et la même concentration totale, l’EPS qui absorbe le plus contient davantage de F.

$$\boxed{X_{F,\mathrm{EPS}}(365\,\mathrm{nm})>X_{F,\mathrm{EPS}}(313\,\mathrm{nm})}$$

### Q2.4.8

> [!INDICATION]
> Lire les deux ordonnées sur la courbe de O pur. Revenir ensuite au rapport $\varepsilon_F/\varepsilon_O$ contenu dans l’expression de l’EPS.

> [!INDICATION]
> Mettre $1/X_{F,\mathrm{EPS}}-1$ sous la forme d’un produit. L’un des facteurs ne dépend alors plus de la longueur d’onde.

#### Solution
La courbe de O pur indique une absorbance à 313 nm légèrement supérieure à celle à 365 nm.

$$\varepsilon_O(313\,\mathrm{nm})>\varepsilon_O(365\,\mathrm{nm})$$

Pour des rendements quantiques constants et positifs, un $X_F$ stationnaire plus grand signifie un rapport $\varepsilon_F/\varepsilon_O$ plus petit. Le rapport et le dénominateur de ce rapport sont donc tous deux plus petits à 365 nm.

$$\boxed{\varepsilon_F(313\,\mathrm{nm})>\varepsilon_F(365\,\mathrm{nm})}$$

> [!PIEGE]
> Il faut distinguer la longueur d’onde utilisée pour produire un mélange de la longueur d’onde à laquelle on mesure son absorbance. Comparer deux hauteurs prises à deux abscisses différentes confond les concentrations et les coefficients d’absorption.

### Q2.4.9

> [!INDICATION]
> Simplifier les rendements puis remplacer l’un des deux coefficients par son multiple.

#### Solution
Pour des rendements égaux et non nuls, l’équilibre des vitesses sous irradiation donne

$X_{F,\mathrm{EPS}}=\frac{2\varepsilon_F}{2\varepsilon_F+\varepsilon_F}.$

$\boxed{X_{F,\mathrm{EPS}}=\frac23}$

Partant de O seul, le taux augmente tant que la vitesse de cyclisation dépasse celle de cycloréversion. Le bilan de Q2.4.3 donne un signe positif jusqu’à ce plateau, qui est donc le maximum atteint asymptotiquement.

### Q2.4.10

> [!INDICATION]
> Une fois tout O consommé, chercher la condition qui empêche F de régénérer O, puis vérifier que O peut initialement réagir.

#### Solution
Pour des rendements égaux non nuls, la conversion complète exige une longueur d’onde pour laquelle **$\varepsilon_O>0$ et $\varepsilon_F=0$**. Alors seule la cyclisation est active. Si les deux coefficients sont nuls, l’irradiation laisse la composition initiale inchangée.

## 2.5 Étude cinétique de la réaction photochrome O → F

**Rappel de cours.** Une équation $\dot y=-ay+b$ avec $a>0$ se résout en soustrayant sa valeur stationnaire $b/a$. Le point isobestique rend ici $a$ et $b$ constants, car le flux total absorbé reste constant même si les absorbeurs se remplacent au cours du temps.

### Q2.5.1

> [!INDICATION]
> Écrire l’absorbance du mélange en substituant $[O]=C_{\mathrm{tot}}-[F]$. À quelle condition l’ordonnée est-elle indépendante de $[F]$ ?

#### Solution
B est un **point isobestique**, situé vers $400\,\mathrm{nm}$ sur la figure 4. L’absorbance vaut $l\varepsilon_O C_{\mathrm{tot}}+l(\varepsilon_F-\varepsilon_O)[F]$. Des solutions de compositions différentes et de même concentration totale ont donc la même absorbance en B si

$$\boxed{\varepsilon_O(\lambda_B)=\varepsilon_F(\lambda_B)}$$

### Q2.5.2

> [!INDICATION]
> Simplifier le coefficient commun de Q2.3.6 puis utiliser la conservation de la concentration totale.

#### Solution
À $\lambda_B$, on note $\varepsilon_B$ le coefficient commun. L’absorbance $A=l\varepsilon_B C_{\mathrm{tot}}$ est constante pendant l’irradiation. Le flux absorbé par O se réduit à

$$\boxed{I_{a,O}(l)=\frac{[O]}{C_{\mathrm{tot}}}I_0(1-10^{-A})}$$

### Q2.5.3

> [!INDICATION]
> Écrire aussi le flux absorbé par F et regrouper les termes portant sur $[O]$.

#### Solution
En substituant les flux à $\lambda_B$ dans le bilan cinétique,

$$\frac{\mathrm d[O]}{\mathrm dt}=\frac{I_0(1-10^{-A})}{VC_{\mathrm{tot}}}\left[-\phi_O[O]+\phi_F(C_{\mathrm{tot}}-[O])\right].$$

On obtient bien la forme recherchée.

$$\boxed{\frac{\mathrm d[O]}{\mathrm dt}=-K(\phi_O+\phi_F)[O]+K_0}$$

### Q2.5.4

> [!INDICATION]
> Identifier le coefficient qu’on peut factoriser ainsi que le terme indépendant de $[O]$. Contrôler leurs unités.

#### Solution
$$\boxed{K=\frac{I_0(1-10^{-A})}{VC_{\mathrm{tot}}}}$$

$$\boxed{K_0=K\phi_F C_{\mathrm{tot}}}$$

Si le temps est en secondes, $K$ s’exprime en $\mathrm{s^{-1}}$ et $K_0$ en unité de concentration par seconde.

### Q2.5.5

> [!INDICATION]
> Déterminer d’abord le plateau de $[O]$. Retrancher ce plateau avant de résoudre et appliquer la condition initiale seulement à la fin.

#### Solution
On note $\Phi=\phi_O+\phi_F>0$ et $\kappa=K\Phi$. La solution constante est $[O]_\infty=K_0/\kappa$. L’écart à cette solution vérifie $\mathrm d([O]-[O]_\infty)/\mathrm dt=-\kappa([O]-[O]_\infty)$. Avec $[O](0)=C_{\mathrm{tot}}$,

$$\boxed{[O](t)=C_{\mathrm{tot}}\left(\frac{\phi_F}{\Phi}+\frac{\phi_O}{\Phi}\exp(-\kappa t)\right)}$$

### Q2.5.6

> [!INDICATION]
> Remplacer $[F](t)$ par le complément de $[O](t)$ à la concentration totale. Prendre la limite en temps long.

#### Solution
$$\boxed{X_F(t)=\frac{\phi_O}{\Phi}\left(1-\exp(-\kappa t)\right)}$$

$$\boxed{X_{F,\mathrm{EPS}}=\frac{\phi_O}{\Phi}}$$

### Q2.5.7

> [!INDICATION]
> Choisir une longueur d’onde de mesure qui distingue les deux formes. Extraire le temps caractéristique par ajustement ou linéarisation.

> [!INDICATION]
> Chercher une quantité qui vaut 1 au départ et tend vers 0 au plateau. Son logarithme permet d’obtenir une pente à partir des absorbances de lecture.

#### Solution
On irradie à $\lambda_B$ et on mesure au cours du temps l’absorbance à une autre longueur d’onde $\lambda_m$ où $\varepsilon_F\ne\varepsilon_O$. La lecture doit perturber le moins possible le système, par exemple en mesurant par brefs intervalles. À cette longueur d’onde,

$$A_m(t)-A_m(0)=lC_{\mathrm{tot}}(\varepsilon_F-\varepsilon_O)X_F(t).$$

On peut ajuster une exponentielle vers le plateau ou tracer

$$\ln\left(\frac{A_m(\infty)-A_m(t)}{A_m(\infty)-A_m(0)}\right)=-\kappa t.$$

On mesure ou étalonne $I_0$, puis on calcule $K$ avec les données d’irradiation et l’absorbance à $\lambda_B$.

$$\boxed{\phi_O+\phi_F=\frac{\kappa}{K}}$$

> [!PIEGE]
> L’absorbance au point isobestique sert à calculer le flux absorbé. Comme elle reste constante, il faut choisir une autre longueur d’onde pour suivre la composition.

### Q2.5.8

> [!INDICATION]
> Combiner une mesure du plateau, qui fixe une proportion, et la pente, qui fixe la somme.

#### Solution
Avec $\Phi$ obtenu en Q2.5.7 et le plateau $X_{F,\mathrm{EPS}}$, mesuré par spectrophotométrie avec des coefficients d’absorption étalonnés, on obtient séparément

$$\boxed{\phi_O=X_{F,\mathrm{EPS}}\Phi}$$

$$\boxed{\phi_F=(1-X_{F,\mathrm{EPS}})\Phi}$$

### Q2.5.9

> [!INDICATION]
> Multiplier la somme par la fraction stationnaire de F puis par sa fraction complémentaire. Vérifier la somme des deux valeurs arrondies.

#### Solution
$\phi_O=0{,}33\times0{,}95.$

$\boxed{\phi_O\simeq0{,}31}$

$\phi_F=0{,}67\times0{,}95.$

$\boxed{\phi_F\simeq0{,}64}$

Les deux rendements sont sans dimension.

## Deuxième problème — La Chimie Click : étude et applications de la réaction de Huisgen

## 1. La réaction de Huisgen

## 1.1 Étude du mécanisme

**Rappel de cours.** Les formes mésomères conservent les positions des noyaux et le nombre total d’électrons. Une cycloaddition peut être décrite par des flèches courbes formant une boucle. Pour retrouver le cycle produit, inventorier les liaisons du dipôle qui changent d’ordre et repérer les deux nouvelles liaisons à l’alcène.

### Q1.1.1

> [!INDICATION]
> Conserver l’ordre des trois azotes. Comparer une forme cumulée et une forme à liaison triple, puis calculer chaque charge formelle avec l’octet.

#### Solution
On note $N_a$ l’azote lié à Me, $N_b$ l’azote central et $N_c$ l’azote terminal. Les deux formes de Lewis principales sont

$$\mathrm{Me{-}N_a{=}N_b^{+}{=}N_c^{-}}\longleftrightarrow\mathrm{Me{-}N_a^{-}{-}N_b^{+}{\equiv}N_c}.$$

La première a respectivement un, zéro et deux doublets libres sur $N_a,N_b,N_c$. La seconde en a deux, zéro et un. Dans les deux cas, chaque azote respecte l’octet et la charge totale est nulle.

### Q1.1.2

> [!INDICATION]
> Numéroter le futur cycle en partant de l’azote qui porte Me. Permuter les deux carbones du propène par rapport aux deux extrémités de l’azide.

#### Solution
Le cycle formé suit l’ordre $N_1-N_2=N_3-C_4-C_5-N_1$, avec Me sur $N_1$. Le méthyle du propène peut se retrouver sur $C_4$ ou sur $C_5$. On obtient donc **les 1,4- et 1,5-diméthyl-4,5-dihydro-1H-1,2,3-triazoles**, deux régioisomères de constitution. Pour chacun, le carbone portant le méthyle est stéréogène et les deux énantiomères sont accessibles en milieu achiral.

### Q1.1.3

> [!INDICATION]
> Partir de la forme cumulée et faire circuler trois doublets. Conserver la liaison multiple qui ne participe pas au déplacement électronique.

#### Solution
C’est une **cycloaddition [3+2] concertée** à six électrons. À partir de $\mathrm{Me{-}N_a{=}N_b^{+}{=}N_c^{-}}$, le doublet libre de $N_c$ forme une liaison avec l’un des carbones de l’alcène.

Les électrons $\pi$ de l’alcène forment simultanément la liaison entre l’autre carbone et $N_a$. Le doublet $\pi$ de $N_a=N_b$ se reporte sur $N_b$.

Les deux orientations de l’alcène donnent les deux régioisomères. La liaison $N_b=N_c$ subsiste.

## 1.2 Étude de la réaction

**Rappel de cours.** Le modèle de Hückel s’écrit dans une base d’orbitales atomiques ou de groupes. Les termes diagonaux sont les intégrales coulombiennes et les termes hors diagonale traduisent les couplages prévus par le modèle. Pour la cycloaddition, distinguer le critère énergétique, qui compare des écarts HO–BV, et le critère de recouvrement, qui compare les phases et les amplitudes aux positions où les liaisons se forment.

### Q1.2.1

> [!INDICATION]
> Ordonner la base du carbone terminal vers le méthyle. Ne coupler que les positions voisines et appliquer les deux paramètres propres au méthyle.

#### Solution
On prend $C(1)$ terminal, $C(2)$ substitué, puis le groupe méthyle en troisième position.

Les éléments diagonaux valent $\alpha-E$ pour les deux carbones et $\alpha+2\beta-E$ pour le méthyle. Le couplage entre carbones vaut $\beta$. Celui entre le carbone substitué et le méthyle vaut $0{,}7\beta$.

$$\boxed{\det\begin{pmatrix}
\alpha-E & \beta & 0\\
\beta & \alpha-E & 0{,}7\beta\\
0 & 0{,}7\beta & \alpha+2\beta-E
\end{pmatrix}=0}$$

### Q1.2.2

> [!INDICATION]
> Diviser chaque ligne par $\beta$, puis développer le déterminant en profitant du zéro sur la première ligne.

#### Solution
Avec $x=(E-\alpha)/\beta$, le déterminant réduit donne

$$-x\left[-x(2-x)-0{,}49\right]-(2-x)=0.$$

L’énergie $E$ s’obtient donc à partir des racines de

$$\boxed{x^3-2x^2-1{,}49x+2=0}$$

### Q1.2.3

> [!INDICATION]
> Utiliser la première ligne pour relier les deux premiers coefficients et la troisième pour le coefficient du méthyle. Compter les électrons de l’alcène et du groupe ajouté.

#### Solution
Si $c_1>0$ fixe la phase globale, les équations de Hückel donnent

$$c_2=xc_1.$$

$$c_3=\frac{0{,}7c_2}{x-2}.$$

Les deux carbones et le groupe méthyle apportent au total **quatre électrons**. En suivant le diagramme du sujet et avec $\beta<0$, on obtient le remplissage suivant du bas vers le haut.

| Orbitale | Énergie lue sur le diagramme | Signes sur $(C(1),C(2),\mathrm{Me})$ | Occupation |
|---|---|---|---|
| $\psi_1$ | $\alpha+2{,}27\beta$ | $+,+,+$ | 2 |
| $\psi_2$ | $\alpha+0{,}81\beta$ | $+,+,-$ | 2 |
| $\psi_3$ | $\alpha-1{,}08\beta$ | $+,-,+$ | 0 |

Inverser les trois signes d’une orbitale revient à changer sa phase globale.

### Q1.2.4

> [!INDICATION]
> Repérer la dernière orbitale occupée et la première orbitale vide. Examiner celles qui peuvent échanger de la densité avec un autre réactif.

#### Solution
On privilégie les interactions entre la plus haute orbitale occupée (HO) d’un partenaire et la plus basse orbitale vacante (BV) de l’autre. Les meilleurs recouvrements liante et les plus petits écarts énergétiques donnent les interactions les plus stabilisantes. Pour le propène, **la HO est $\psi_2$ et la BV est $\psi_3$**.

### Q1.2.5

> [!INDICATION]
> Former les deux différences « énergie de la vacante moins énergie de l’occupée » avec des orbitales de réactifs différents.

#### Solution
En utilisant les énergies de l’azidobenzène du tableau 1,

$\Delta E_{\mathrm{HO(azide),BV(propène)}}=[4{,}9-(-11{,}1)]\,\mathrm{eV}.$

Cet écart vaut $16{,}0\,\mathrm{eV}$. Pour l’autre interaction,

$\Delta E_{\mathrm{HO(propène),BV(azide)}}=[3{,}1-(-13{,}6)]\,\mathrm{eV}.$

Cet écart vaut $16{,}7\,\mathrm{eV}$.

L’interaction **HO de l’azidobenzène – BV du propène** est retenue en premier, car son écart énergétique est le plus petit. Les deux écarts restent proches.

### Q1.2.6

> [!INDICATION]
> Comparer les modules des coefficients aux deux extrémités de chaque partenaire dans l’interaction dominante. Vérifier qu’un même choix de phase rend les deux recouvrements constructifs.

#### Solution
Sur la HO de l’azidobenzène, le coefficient de l’azote terminal $N(1)$ vaut $+0{,}42$. Celui de l’azote $N(3)$, lié à Ph, vaut $-0{,}60$.

Dans la BV du propène, les signes sur $C(1)$ et $C(2)$ sont opposés, avec $|c_2|\simeq1{,}08|c_1|$.

L’orientation qui associe les plus grands modules relie $N(3)$ au carbone substitué et $N(1)$ au carbone terminal. Les phases permettent des recouvrements constructifs aux deux extrémités. Le modèle privilégie donc **le 5-méthyl-1-phényl-4,5-dihydro-1H-1,2,3-triazole**. La préférence est faible sur ce seul critère, car les deux coefficients carbonés sont voisins.

> [!PIEGE]
> Le tableau 1 numérote depuis l’azote terminal. La numérotation du triazole produit commence à l’azote qui porte Ph. La liaison entre cet azote et le carbone substitué place le substituant en position 5.

### Q1.2.7

> [!INDICATION]
> Construire un tableau des deux écarts pour chaque alcène. Lorsque les canaux sont voisins, vérifier si les appariements de coefficients renforcent la même orientation.

> [!INDICATION]
> Pour les produits, garder les repères atomiques des tableaux jusqu’à ce que les deux nouvelles liaisons soient tracées. Renuméroter seulement alors le triazole.

#### Solution
Les écarts énergétiques sont les suivants.

| Alcène | HO de l’azide → BV de l’alcène | HO de l’alcène → BV de l’azide |
|---|---:|---:|
| Méthoxyéthène | $16{,}6\,\mathrm{eV}$ | $16{,}7\,\mathrm{eV}$ |
| Propène | $16{,}0\,\mathrm{eV}$ | $16{,}7\,\mathrm{eV}$ |
| Propénoate de méthyle | $13{,}8\,\mathrm{eV}$ | $17{,}0\,\mathrm{eV}$ |

D’après le plus petit écart de chaque ligne, l’ordre croissant prévu par ce modèle est **méthoxyéthène < propène < propénoate de méthyle**. Les effets de solvant, d’encombrement et les recouvrements réels peuvent modifier un classement fondé sur les seuls écarts.

- **Méthoxyéthène.** La BV présente les coefficients $-0{,}68$ sur le carbone terminal et $+0{,}72$ sur le carbone substitué. Le premier canal favorise la liaison de ce dernier à $N(3)$, donc le **5-méthoxy-1-phényl-4,5-dihydro-1H-1,2,3-triazole**. Le canal inverse, presque aussi proche en énergie, associe les plus grands modules de la HO de l’alcène et de la BV de l’azide, en reliant les extrémités terminales. Il est compatible avec le même régioisomère. La faible différence des modules dans la BV de l’alcène exclut de déduire une forte préférence de ce canal seul.
- **Propène.** Le résultat est celui de Q1.2.6, **le 5-méthyl-1-phényl-4,5-dihydro-1H-1,2,3-triazole**, avec une préférence qualitative. Dans le canal inverse, la HO de l’alcène est plus développée sur le carbone terminal, et la BV de l’azide davantage sur l’azote terminal. Ce canal conduit à la même orientation par appariement des plus grands modules.
- **Propénoate de méthyle.** Sa BV est plus développée sur le carbone terminal ($0{,}61$ contre $-0{,}41$). Celui-ci se lie préférentiellement à $N(3)$ dans le canal dominant. Le substituant $\mathrm{CO_2Me}$ prend donc la **position 4** du 1-phényl-4,5-dihydro-1H-1,2,3-triazole. Le canal inverse, plus éloigné en énergie, favorise l’appariement des deux extrémités terminales et peut concurrencer cette orientation.

> [!METHODE]
> Les coefficients indiquent si les orbitales sont développées au bon endroit. Prédire un rapport de produits demanderait de comparer les énergies libres d’activation des deux orientations. Ici, les écarts HO–BV et les coefficients permettent une prédiction qualitativement argumentée.

## 1.3 Extension à d’autres dipolarophiles

### Q1.3

> [!INDICATION]
> Lire l’origine de chacun des cinq atomes du triazole dans le schéma 2. Pour un alcyne terminal et Cu(I), identifier l’orientation sélectionnée.

#### Solution
Le schéma 3 associe le phénylacétylène $\mathrm{Ph{-}C{\equiv}CH}$ et l’azidoacétate de benzyle $\mathrm{N_3{-}CH_2{-}CO_2CH_2Ph}$. Sous catalyse par Cu(I), on forme le **triazole 1,4-disubstitué**. Son $N_1$ porte $\mathrm{CH_2CO_2CH_2Ph}$, son $C_4$ porte Ph et son $C_5$ porte H. Le produit 2 est le **2-(4-phényl-1H-1,2,3-triazol-1-yl)acétate de benzyle**.

## 2. Synthèse d’un composé polycyclique par Chimie Click

## 2.1 Synthèse stéréosélective du composé 4a

**Rappel de cours.** L’eau ouvre un ion bromonium sur la face opposée au pont, d’où une addition anti. La fermeture d’une bromohydrine en époxyde est une substitution nucléophile intramoléculaire avec inversion au carbone porteur du brome. Pour comparer des dessins de Cram, essayer d’abord les rotations qui laissent le squelette et les groupes identiques superposés.

### Q2.1.1

> [!INDICATION]
> Identifier la fonction compatible avec la bande IR. Sur chacune des deux doubles liaisons, attribuer un groupe à un carbone et l’autre groupe à son voisin. Chercher les placements non superposables.

#### Solution
La bande large à $3300\,\mathrm{cm^{-1}}$ correspond à l’élongation O–H. En présence d’eau, chaque double liaison reçoit un Br et un OH. Pour représenter les structures, on fixe le repère suivant, avec une numérotation horaire et les doubles liaisons initiales $C_1=C_2$ et $C_4=C_5$.

```text
        C1 —— C2
       /        \
      C6         C3
       \        /
        C5 —— C4
```

| Constitution | Positions des OH dans ce repère | Positions des Br | Nom |
|---|---|---|---|
| A | 1 et 4 | 2 et 5 | 2,5-dibromocyclohexane-1,4-diol |
| B | 1 et 5 | 2 et 4 | 4,6-dibromocyclohexane-1,3-diol, après renumérotation |

Les deux composés sont **isomères de constitution de position**. Ces lettres A et B ne servent qu’à distinguer les motifs de cette sous-partie.

### Q2.1.2

> [!INDICATION]
> Former un pont sur chaque ancienne double liaison. À une rotation du cycle près, comparer les deux positions relatives des ponts.

#### Solution
Chaque double liaison forme un bromonium par liaison d’un même $\mathrm{Br^+}$ à ses deux carbones. Les ponts relient donc $C_1$ à $C_2$ et $C_4$ à $C_5$. En Cram, on les représente soit **tous deux en coins pleins**, soit **le premier en coins pleins et le second en coins hachurés**. Dans le premier cas les ponts sont cis, dans le second ils sont trans. Les deux ions doublement pontés sont **diastéréoisomères**.

### Q2.1.3

> [!INDICATION]
> Fixer la face de chaque OH. La face du Br voisin est alors imposée. Après avoir énuméré les quatre combinaisons pour chaque constitution, chercher celles que les rotations du squelette rendent identiques.

#### Solution
Dans le repère de Q2.1.1, $+$ représente une liaison en coin plein vers le lecteur et $-$ une liaison en coin hachuré. L’hydrogène de chaque carbone substitué est sur l’autre face. Le tableau constitue une représentation de Cram de chaque stéréoisomère.

| Motif | Signes des OH | Signes des Br dans l’ordre indiqué | Chiralité |
|---|---|---|---|
| A | $(+,+)$ sur $(1,4)$ | $(-,-)$ sur $(2,5)$ | Chiral, les quatre centres sont $R$ |
| A | $(-,-)$ sur $(1,4)$ | $(+,+)$ sur $(2,5)$ | Chiral, énantiomère du précédent, les quatre centres sont $S$ |
| A | $(+,-)$ sur $(1,4)$ | $(-,+)$ sur $(2,5)$ | Méso, identique au dessin aux quatre signes inversés |
| B | $(+,+)$ sur $(1,5)$ | $(-,-)$ sur $(2,4)$ | Méso, identique au dessin aux quatre signes inversés |
| B | $(+,-)$ sur $(1,5)$ | $(-,+)$ sur $(2,4)$ | Chiral |
| B | $(-,+)$ sur $(1,5)$ | $(+,-)$ sur $(2,4)$ | Chiral, énantiomère du précédent |

Pour A, le demi-tour autour de l’axe normal au cycle échange $C_1$ et $C_4$, ainsi que $C_2$ et $C_5$, en conservant les faces. Pour B, le demi-tour d’axe $C_3C_6$ échange les deux OH et les deux Br tout en inversant les faces. Ces rotations expliquent les superpositions des dessins méso avec leur image miroir.

### Q2.1.4

> [!INDICATION]
> Appliquer les règles CIP sur les quatre centres du motif A. Remonter de la face des OH à celle des ponts bromonium.

#### Solution
Sur chaque alcène, $\mathrm{Br_2}$ se polarise. Les électrons $\pi$ forment les liaisons au Br pontant, avec rupture de Br–Br et départ de $\mathrm{Br^-}$.

Pour le produit tout-$R$ dans le repère retenu, les deux bromoniums sont formés derrière le cycle. L’eau les ouvre depuis l’avant en $C_1$ et $C_4$.

La déprotonation des oxoniums donne **OH en avant en $C_1,C_4$ et Br en arrière en $C_2,C_5$**. À chaque centre, l’hétéroatome est prioritaire, suivi de la branche qui passe par l’autre carbone de la bromohydrine, puis de l’autre branche et de H. On trouve bien quatre descripteurs $R$.

### Q2.1.5

> [!INDICATION]
> Transformer OH en nucléophile. Pour chacune des deux substitutions, tracer l’approche opposée à la liaison C–Br.

#### Solution
La soude déprotone les deux alcools. Chacun des alcoolates attaque son carbone voisin porteur de Br par l’arrière de la liaison C–Br. La fermeture en trois chaînons est une $\mathrm{S_N2}$ intramoléculaire, avec départ de $\mathrm{Br^-}$ et inversion géométrique aux carbones $C_2$ et $C_5$. Elle s’effectue à partir d’une disposition favorable du couple alcoolate–bromure, de type trans-diaxial dans une chaise. Les deux O se retrouvent sur la face avant, d’où **le diépoxyde cis 4a**.

La réaction est **stéréospécifique**, car la configuration du substrat impose les deux inversions et la géométrie du produit. Pour le stéréoisomère engagé, la formation du diépoxyde est également stéréosélective puisqu’elle mène à un seul arrangement des ponts. Une bromohydrine ayant les OH sur des faces opposées conduit au diépoxyde trans.

> [!PIEGE]
> Une inversion géométrique se lit sur le dessin. Le passage formel de $R$ à $S$ ne se déduit pas de la seule inversion, car remplacer Br par O change les priorités CIP du produit.

### Q2.1.6

> [!INDICATION]
> Chercher un réactif capable de transférer directement un atome d’oxygène à une double liaison.

#### Solution
Une **double époxydation par un peracide**, par exemple deux équivalents d’acide méta-chloroperbenzoïque pour les deux liaisons C=C, conduit aux diépoxydes 4. L’attaque sur la même face ou sur l’autre face lors de la seconde époxydation correspond aux produits cis et trans.

## 2.2 Synthèse du composé 7

**Rappel de cours.** L’ouverture nucléophile d’un époxyde attaque un carbone par la face opposée à l’oxygène. Le carbone non attaqué garde sa liaison à l’oxygène et porte l’alcool après protonation. Dans une chaise, les positions axiales alternent haut et bas et le basculement échange axial et équatorial en gardant la face haut ou bas de chaque substituant.

### Q2.2.1

> [!INDICATION]
> Reprendre les priorités CIP du produit tout-$R$ de Q2.1.4 en remplaçant l’hétéroatome directement lié au carbone concerné.

#### Solution
Dans le Cram de Q2.1.1, **$C_1$ et $C_4$ portent OH en coin plein**, et **$C_2$ et $C_5$ portent $\mathrm{N_3}$ en coin hachuré**, chaque H portant le signe opposé. Avec O ou N prioritaire, puis la branche passant par le voisin fonctionnalisé, les quatre centres sont $R$.

### Q2.2.2

> [!INDICATION]
> Repérer les deux carbones sur lesquels rompre une liaison C–O pour obtenir le dessin précédent. Examiner l’action d’une symétrie de 4a sur ces deux choix.

#### Solution
Le nucléophile $\mathrm{N_3^-}$ attaque $C_2$ et $C_5$ par la face arrière de 4a. À chaque étape, la liaison C–O du carbone attaqué se rompt avec inversion de ce carbone. La protonation de l’alcoolate en milieu aqueux tamponné par $\mathrm{NH_4^+}$ laisse les OH en avant sur $C_1$ et $C_4$. On obtient 5.

L’ouverture aux sites symétriques $C_1$ et $C_4$ produit **l’énantiomère tout-$S$**. Les deux voies sont équivalentes en milieu achiral et la voie proposée fournit le couple racémique.

Deux ouvertures croisées, en $(C_2,C_4)$ ou en $(C_1,C_5)$, conduisent à l’autre constitution possible, **le 4,6-diazidocyclohexane-1,3-diol**, avec les deux OH cis entre eux et les deux azides cis sur l’autre face. Le schéma ne quantifie pas une éventuelle compétition de cette voie avec la formation du 1,4-diol.

### Q2.2.3

> [!INDICATION]
> Suivre l’atome d’azote directement fixé au cyclohexane et distinguer la symétrie de l’alcyne de la configuration du substrat.

#### Solution
L’alcyne du schéma 5 est le but-2-ynedioate de diéthyle, $\mathrm{EtO_2C{-}C{\equiv}C{-}CO_2Et}$. Chaque azide forme un triazole portant un ester éthylique sur $C_4$ et un sur $C_5$. L’azote lié au cyclohexane devient $N_1$ du triazole.

Dans le **Cram de 6**, les OH sont en coins pleins en positions 1 et 4. Les groupes **4,5-bis(éthoxycarbonyl)-1,2,3-triazol-1-yles** sont en coins hachurés en positions 2 et 5. Aucune liaison à un carbone stéréogène du cyclohexane n’est rompue dans cette étape.

### Q2.2.4

> [!INDICATION]
> Répartir les quatre substituants dans les positions axiales et équatoriales d’une chaise de 6. Repérer dans le schéma 5 quels groupes restent libres après la réaction.

#### Solution
La chaise réactive peut être représentée par le tableau suivant, avec la numérotation du cyclohexane de Q2.1.1.

| Site | Substituant et face | Position dans la chaise réactive |
|---|---|---|
| $C_1$ | OH, haut | Équatoriale |
| $C_2$ | Triazolyle, bas | Équatoriale |
| $C_4$ | OH, haut | Axiale |
| $C_5$ | Triazolyle, bas | Axiale |

À chaque site H occupe l’autre position. Le couple **diéquatorial $C_1$–$C_2$** est celui qui peut former la lactone envisagée. Le couple diaxial reste libre dans le schéma 5. Le basculement de chaise permute les rôles des deux paires identiques. Chaque chaise possède un OH axial et un triazolyle axial, et les deux sont équivalentes par symétrie du substrat. **La chaise réactive a donc la stabilité de la chaise la plus stable**, à égalité avec sa description basculée. Une chaise portant les quatre groupes en équatorial est incompatible avec la stéréochimie de 6.

### Q2.2.5

> [!INDICATION]
> Chercher, sur le triazole de la paire bien orientée, quel ester permet à l’OH de fermer le plus petit cycle. Inventorier les groupes qui subsistent dans le produit.

> [!INDICATION]
> Suivre le plus court chemin du carbone porteur de OH jusqu’au carbone d’un ester, en passant par l’azote du triazole fixé au cyclohexane.

#### Solution
L’APTS protone le carbonyle de l’ester situé en $C_5$ du triazole voisin du OH diéquatorial. Celui-ci attaque le carbone carbonylé et forme un intermédiaire tétraédrique. Les transferts de proton permettent le départ d’éthanol lors de la reformation du carbonyle, puis la déprotonation régénère l’acide. C’est une **transestérification intramoléculaire**. La lactone à six chaînons suit le trajet cyclique ci-dessous, avec $C_{5,\mathrm{triaz}}$ adjacent à $N_{1,\mathrm{triaz}}$.

$$\mathrm{C}_{1,\mathrm{cycl}}-\mathrm O-\mathrm C(=\mathrm O)-\mathrm C_{5,\mathrm{triaz}}-\mathrm N_{1,\mathrm{triaz}}-\mathrm C_{2,\mathrm{cycl}}-\mathrm C_{1,\mathrm{cycl}}$$

L’ester en position 4 du même triazole donnerait un cycle plus grand. Les deux paires OH–triazole de 6 jouent des rôles équivalents, donc leur première lactonisation conduit au même 7 pour un énantiomère donné de 6. La fusion trans verrouille la chaise et laisse l’autre paire en disposition diaxiale, défavorable à une seconde fermeture. Le produit observé est **une monolactone**, avec un OH libre et trois esters éthyliques conservés. L’énantiomère de 6 donnerait l’image miroir de ce produit.

## 3. Utilisations de diazides

## 3.1 Synthèse de polymère par Chimie Click

**Rappel de cours.** Un organomagnésien peut agir comme une base et arracher le proton d’un alcyne terminal. En RMN, l’intégration contrôle la stœchiométrie et les couplages renseignent sur la symétrie. Pour une polymérisation par étapes, compter les fonctions portées par chaque monomère et vérifier qu’une réaction laisse une extrémité capable de poursuivre la croissance.

### Q3.1.1

> [!INDICATION]
> Former d’abord un réactif de Grignard à partir du chlorure d’alkyle. Tirer parti de l’acidité du proton de l’éthyne.

#### Solution
L’insertion de Mg dans la liaison C–Cl du 1-chlorobutane donne le **chlorure de butylmagnésium**. La formation de l’organomagnésien se fait en solvant éthéré anhydre, sous atmosphère inerte.

$$\mathrm{CH_3CH_2CH_2CH_2Cl}+\mathrm{Mg}\longrightarrow\mathrm{CH_3CH_2CH_2CH_2MgCl}$$

En présence d’un excès d’éthyne, l’organomagnésien joue le rôle de base. Le transfert de proton donne le **chlorure d’éthynylmagnésium 8** et du butane. On maintient le milieu anhydre pour conserver 8.

$$\mathrm{C_4H_9MgCl}+\mathrm{HC{\equiv}CH}\longrightarrow\mathrm{C_4H_{10}}+\mathrm{HC{\equiv}C{-}MgCl}$$

### Q3.1.2

> [!INDICATION]
> Relier l’intégration à $0{,}32\,\mathrm{ppm}$ au nombre de groupes silylés. Utiliser le couplage des deux doublets pour reconstituer le motif aromatique.

#### Solution
Le composé 10 est $\mathrm{HC{\equiv}C{-}SiMe_3}$ et le diazide 11 est le 1,4-diazidobenzène. Avec un triazole formé pour un motif phénylène, **12 est le 1-(4-azidophényl)-4-(triméthylsilyl)-1H-1,2,3-triazole**. Il conserve une fonction azide sur le phényle. Les signaux s’attribuent ainsi.

| $\delta$ (ppm) | Multiplicité et intégration | Attribution |
|---|---|---|
| 0,32 | Sing. 9 H | Trois méthyles équivalents du groupe $\mathrm{SiMe_3}$ |
| 7,34 | Dbl. 2 H | Une paire de H du noyau para-disubstitué, vraisemblablement ortho à l’azide |
| 7,95 | Dbl. 2 H | L’autre paire du même noyau, vraisemblablement ortho au triazolyle |
| 8,84 | Sing. 1 H | H sur le $C_5$ du triazole, seul proton de cet anneau |

Le couplage de $9{,}0\,\mathrm{Hz}$ est compatible avec un couplage ortho entre protons des deux familles phényliques. L’ordre d’attribution des deux doublets est une proposition fondée sur le déblindage. Sa confirmation demanderait une expérience structurale complémentaire.

### Q3.1.3

> [!INDICATION]
> Après la première cycloaddition, le partenaire acétylénique peut-il se raccorder à une nouvelle molécule ? Quelle modification le permettrait ?

#### Solution
Il faut faire réagir le diazide avec un **comonomère possédant deux fonctions alcynes terminales** pour que les couplages puissent se répéter de proche en proche. Une proportion voisine de l’égalité entre fonctions azide et alcyne, une conversion élevée et des conditions favorisant le couplage intermoléculaire permettent d’obtenir de longues chaînes. Avec 10 monofonctionnel, la fixation d’un alcyne consomme une extrémité sans créer de nouveau site de croissance.

## 3.2 Synthèse de macrocycles par Chimie Click

**Rappels de cours.** Une synthèse de Williamson met en jeu un oxyanion et un bon site de substitution nucléophile, typiquement un halogénoalcane primaire. Une substitution électrophile aromatique se discute sur les formes mésomères du complexe $\sigma$. Un ligand bidentate peut remplacer plusieurs ligands monodentates en formant un cycle de coordination. Dans une synthèse sur gabarit, cette association place les éléments dans la géométrie voulue avant la fermeture covalente.

### Q3.2.1

> [!INDICATION]
> Comparer les deux $pK_a$ donnés. Repérer dans 15 le carbone qui porte le nucléofuge, puis reconstruire le bras conservé dans 16.

#### Solution
14 est la 2,9-bis(4-hydroxyphényl)-1,10-phénanthroline. 15 est le dérivé primaire $\mathrm{ClCH_2CH_2{-}O{-}CH_2CH_2{-}O{-}CH_2CH_2OH}$. Le carbonate met les phénols en équilibre avec leurs phénolates, ce que favorise la différence des $pK_a$ donnés ($10{,}3$ contre $9{,}9$). Chaque phénolate attaque le carbone primaire portant Cl par $\mathrm{S_N2}$. La consommation du phénolate par alkylation entraîne l’équilibre acido-basique.

Dans **16**, chacun des noyaux phényles porte en para de la phénanthroline le bras

$$\mathrm{Ar{-}O{-}CH_2CH_2{-}O{-}CH_2CH_2{-}O{-}CH_2CH_2{-}OH}.$$

Les deux OH terminaux sont ensuite propargylés pour donner 17. L’étape 14 → 16 est une **double synthèse d’éthers de Williamson**.

### Q3.2.2

> [!INDICATION]
> Écrire le complexe $\sigma$ après attaque en ortho, méta et para de CHO. Pour la seconde bromation, reporter sur le même anneau les orientations imposées séparément par CHO et Br.

#### Solution
**a)** Le produit monobromé majoritaire est le **3-bromobenzaldéhyde**. $\mathrm{FeBr_3}$, acide de Lewis, polarise $\mathrm{Br_2}$. Le noyau aromatique attaque le brome électrophile en position méta de $\mathrm{CHO}$ et forme un complexe $\sigma$. $\mathrm{FeBr_4^-}$ arrache le proton du carbone attaqué. L’aromaticité est rétablie et $\mathrm{FeBr_3}$ régénéré, avec libération de HBr. C’est une substitution électrophile aromatique.

**b)** Le groupe $\mathrm{CHO}$ est attracteur par effets inductif et mésomère. Les complexes $\sigma$ des attaques ortho et para comportent une forme où la charge positive se trouve sur le carbone qui porte $\mathrm{CHO}$. Cette forme est défavorisée par l’effet attracteur du carbonyle. Le complexe de l’attaque méta évite cette localisation.

**c)** Après la première substitution, le cycle est encore désactivé et le brome ajouté exerce un effet inductif attracteur. La position 5, méta à $\mathrm{CHO}$, est aussi méta au brome. Elle ne bénéficie donc pas de la stabilisation mésomère que le brome apporte aux attaques ortho ou para par rapport à lui. Ces autres positions sont elles-mêmes ortho ou para à $\mathrm{CHO}$. La seconde bromation est donc défavorisée et les effets directeurs ne convergent pas vers C5. Dans les conditions décrites, la réaction **ne donne pas un accès préparatif au 3,5-dibromobenzaldéhyde**. L’argument explique le manque d’efficacité et de sélectivité, compatible avec les traces de polybromation mentionnées.

### Q3.2.3

> [!INDICATION]
> Repérer dans 18 le carbone lié à deux oxygènes. Couper ces deux liaisons pour retrouver le diol et reconstituer l’aldéhyde.

#### Solution
**A est le 2,2-diméthylpropane-1,3-diol**, $\mathrm{HOCH_2{-}C(CH_3)_2{-}CH_2OH}$. **B est le 2-(3,5-dibromophényl)-5,5-diméthyl-1,3-dioxane**, l’acétal cyclique du 3,5-dibromobenzaldéhyde par A. Les deux Br restent sur le noyau aryle dans B. Leur remplacement ultérieur par $\mathrm{N_3}$ donne 18.

### Q3.2.4

> [!INDICATION]
> Construire d’abord un hémiacétal, puis utiliser l’OH restant pour fermer le cycle. Vérifier à quel stade une molécule d’eau peut partir.

#### Solution
L’acide protone l’oxygène de l’aldéhyde. Un OH de A attaque le carbonyle et, après transfert d’un proton, forme l’hémiacétal. La protonation du groupe OH dérivé du carbonyle permet le départ d’eau et la formation d’un oxocarbenium. L’autre OH du diol l’attaque intramoléculairement, donnant un oxonium cyclique à six chaînons. La déprotonation fournit B et régénère le catalyseur. C’est une **acétalisation cyclique réversible**, avec élimination nette d’une molécule d’eau.

### Q3.2.5

> [!INDICATION]
> Suivre les deux alcynes de 17 et les deux azides de 18. Après un premier couplage, examiner ce que relie le second s’il a lieu dans la même molécule.

#### Solution
19 est un **macrocycle constitué d’une unité 17 et d’une unité 18 unies par deux 1,2,3-triazoles 1,4-disubstitués**. On peut le représenter par les deux chemins ci-dessous, qui joignent les mêmes unités à deux sites distincts.

```text
        bras 1 ── triazole 1 ── site aryle 3
17 ──┤                                      ├── 18
        bras 2 ── triazole 2 ── site aryle 5
```

Chaque $C_4$ triazolique est lié au $\mathrm{CH_2}$ du bras issu de l’alcyne terminal de 17. Chaque $N_1$ triazolique est lié à l’un des carbones 3 ou 5 de l’aryle de 18. Les deux $C_5$ des triazoles portent H. Le noyau phénanthroline de 17 et l’acétal cyclique de 18 sont conservés. La première cycloaddition est intermoléculaire, la seconde ferme le macrocycle.

### Q3.2.6

> [!INDICATION]
> Pour chaque molécule, compter les doublets disponibles sur les azotes de la phénanthroline et sur les oxygènes des bras.

#### Solution
**13 possède deux sites donneurs** usuels, les deux azotes pyridiniques. **17 possède dix sites donneurs par doublet**, les deux mêmes N et les huit O éther des deux bras. Les deux alcynes terminaux peuvent aussi donner des interactions $\pi$ à des métaux appropriés. Si l’on compte également ces fonctions comme sites $π$, 17 en possède deux de plus. Les sites engagés pour former 20 sont les deux N pyridiniques de chaque ligand.

### Q3.2.7

> [!INDICATION]
> Compter les molécules d’acétonitrile libérées et examiner ce qui se passe une fois le premier azote d’un ligand fixé.

#### Solution
Chaque 17 est un **ligand bidentate chélatant** par les N de la phénanthroline. Après la fixation du premier N, le second est déjà proche du cuivre et peut fermer le chélate. Deux molécules de 17 remplacent quatre molécules monodentates d’acétonitrile.

$$[\mathrm{Cu(CH_3CN)_4}]^+ + 2L \rightleftharpoons [\mathrm{Cu}L_2]^+ + 4\,\mathrm{CH_3CN}$$

Dans cette équation, $L$ désigne 17. La libération des quatre molécules d’acétonitrile apporte une contribution entropique favorable. L’effet chélate stabilise ainsi le complexe bis(phénanthroline) de Cu(I).

### Q3.2.8

> [!INDICATION]
> Placer les quatre N autour du Cu(I), en gardant les deux N de chaque ligand dans le même plan chélatant. Chercher une réflexion du modèle qui échange des bras équivalents.

> [!INDICATION]
> Représenter les deux chélates sous forme de deux pinces identiques. Examiner ce qu’une réflexion dans l’un des plans fait aux deux côtés de l’autre pince.

#### Solution
20 est **$[\mathrm{Cu}(17)_2]^+$**, avec $\mathrm{PF_6^-}$ comme contre-ion. Le Cu(I), de configuration $d^{10}$, est entouré des quatre N dans une géométrie **tétraédrique déformée** par les angles de pince. Les plans des deux chélates $N$–Cu–$N$ sont approximativement perpendiculaires. On peut placer un ligand de part et d’autre du Cu dans le plan du dessin et l’autre dans un plan orthogonal, avec un N en avant et l’autre en arrière.

Dans le modèle spatial symétrique, le plan d’un ligand qui contient Cu échange les deux moitiés équivalentes de l’autre et laisse le premier invariant. Cette symétrie rend **le complexe idéalisé achiral**. Les conformations instantanées des bras flexibles ne se déduisent pas de la seule géométrie du cœur CuN₄.

### Q3.2.9

> [!INDICATION]
> Identifier ce qui tient les fragments en place avant fermeture, puis ce qui les empêche de se séparer après fermeture. Chercher un ligand concurrent pour le métal.

#### Solution
L’ammoniaque **retire le cuivre de son site de coordination** par formation d’espèces cuivre–ammoniac. Les deux anneaux fermés restent entrelacés. On peut aussi déplacer l’équilibre avec un capteur de Cu(I) tel que la bathocuproïne disulfonate. Une autre possibilité consiste à oxyder le cuivre dans des conditions compatibles avec le caténane, puis à piéger le Cu(II) par l’EDTA.

### Q3.2.10

> [!INDICATION]
> Dessiner deux boucles fermées qui se croisent deux fois en projection. Chercher l’ordre des passages qui empêche de séparer les deux boucles par une translation.

#### Solution
22 est un **[2]caténane de deux macrocycles 19 entrelacés une fois**. Une représentation consiste à dessiner un premier anneau horizontal et un second dans un plan vertical, décentré de sorte qu’un seul de ses brins traverse le disque délimité par le premier. En projection sur deux ovales sécants, cela donne le codage suivant.

| Croisement en projection | Anneau au premier plan | Anneau à l’arrière |
|---|---|---|
| Haut | Premier | Second |
| Bas | Second | Premier |

Les points H et B du schéma de projection repèrent les croisements haut et bas. Le tableau fixe l’ordre de passage.

```text
      .--------.
    .'          '.    .--------.
   /              \.-'          '.
  |                H              \
  |              .' \              |
  |              |   |             |
   \             '. /             /
    '.             B            .'
      '----------'   '---------'
```

Chaque anneau est fermé par ses propres liaisons covalentes. Les deux anneaux sont solidaires par entrelacement mécanique.

## Bilan

Le premier problème relie la solubilité à l’égalité des potentiels chimiques, puis détermine les deux rendements quantiques à partir d’une vitesse d’approche et d’une composition limite. Le second relie la connectivité des produits aux orbitales et aux mécanismes élémentaires, puis exploite un gabarit de cuivre pour former deux anneaux entrelacés.

**Méthodes à retenir.** En Q1.2.7–Q1.2.10 du premier problème, écrire la différence de potentiels de référence avant d’appliquer Gibbs–Helmholtz. En Q2.4 et Q2.5, séparer trois calculs, la fraction de photons absorbée par chaque forme, sa vitesse propre de transformation et la variation nette de concentration. Au point isobestique, la séparation entre longueur d’onde d’action et longueur d’onde de mesure rend l’identification des rendements possible.

**Exercices transposables.** Refaire le comptage de sites d’une maille centrée. Retrouver les équations de Hückel pour un autre substituant dans Q1.2 du deuxième problème. Pour Q2.1 et Q2.2, refaire les dessins du cycle en permutant les faces et contrôler les équivalences par rotation. Dans Q3.2, suivre séparément les liaisons formées par les cycloadditions et les liaisons de coordination supprimées à la fin.
