# X-ENS PC — Chimie 2012 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette composition de chimie de la filière PC dure quatre heures et se traite sans calculatrice. Elle comporte deux problèmes. Le premier étudie un système photochrome, de la structure du solide à la mesure des rendements quantiques de deux réactions inverses. Le second suit plusieurs applications de la cycloaddition de Huisgen, de la régiosélectivité jusqu’à la synthèse d’un caténane.

## Premier problème — Étude de l’efficacité d’une réaction photochrome

## 1. Structure cristalline et processus de solubilisation

## 1.1 Structure cristalline des cristaux de O

### Q1.1.1

#### Solution
Les vecteurs de maille sont deux à deux perpendiculaires.

**Les trois angles $\alpha$, $\beta$ et $\gamma$ valent $90^\circ$.**

### Q1.1.2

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

#### Solution
Chaque sommet est partagé par huit mailles, chaque face par deux.

$Z=\frac{8}{8}+\frac{6}{2}.$

On compte donc **quatre molécules par maille**.

La maille a pour volume $abc$. Si $M_O$ est la masse molaire de O, sa masse vaut $4M_O/N_A$.

$$\boxed{\rho=\frac{4M_O}{N_Aabc}}$$

### Q1.1.4

#### Solution
Le vecteur du sommet au centre de la face est $(\vec a+\vec b)/2$ si l’on part de l’origine. La distance est la moitié de la diagonale du rectangle.

$$\boxed{d=\frac{\sqrt{a^2+b^2}}{2}}$$

### Q1.1.5

#### Solution
C’est un **cristal moléculaire**. Les unités sont les molécules neutres de O. Le diiode solide et le dioxyde de carbone solide sont deux autres cristaux moléculaires.

### Q1.1.6

#### Solution
Ces solides ont en général une faible dureté et se clivent ou se cassent assez facilement. Ils sont **isolants électriques**, en l’absence de porteurs de charge mobiles. Ils conduisent généralement mal la chaleur et leur température de fusion ou de sublimation est souvent modérée, du fait des interactions intermoléculaires.

### Q1.1.7

#### Solution
La forte polarité de O favorise les **interactions de van der Waals entre dipôles permanents** (interaction de Keesom). Les contributions de dispersion et d’induction peuvent aussi intervenir. L’échelle énergétique par mole de paires varie comme $N_A\mu^2/(4\pi\varepsilon_0 r^3)$, à un facteur angulaire près. Avec $\mu=9{,}0$ D et une séparation moléculaire de l’ordre du nanomètre, on obtient environ $5\,\mathrm{kJ\,mol^{-1}}$ avant le facteur d’orientation. L’échelle attendue va ainsi de **quelques unités à quelques dizaines de $\mathrm{kJ\,mol^{-1}}$** selon la distance et l’orientation. Aucune distance numérique n’est fournie pour préciser cette estimation.

### Q1.1.8

#### Solution
Pour deux dipôles séparés par $r$, le signe de l’énergie est celui du facteur angulaire suivant.

$$U=\frac{\vec\mu_1\cdot\vec\mu_2-3(\vec\mu_1\cdot\hat r)(\vec\mu_2\cdot\hat r)}{4\pi\varepsilon_0r^3}$$

| Position relative | Orientation attractive | Agencement des molécules |
|---|---|---|
| Axiale, sur la ligne des centres | $\uparrow\,\uparrow$, flèches parallèles à cette ligne | Deux $\Lambda$ de même sens, empilés sur l’axe de leurs bissectrices, pointe vers ouverture |
| Latérale, côte à côte | $\uparrow\,\downarrow$, flèches perpendiculaires à la ligne des centres | Un $\Lambda$ et un $\vee$ côte à côte |

À même distance, le facteur angulaire vaut $-2\mu^2$ pour la paire axiale et $-\mu^2$ pour la paire latérale. La première est donc plus attractive dans le modèle ponctuel. Ces deux orientations décrivent des motifs favorables entre voisins, à distinguer d’une détermination complète de l’orientation de toutes les molécules de la maille.

## 1.2 Étude de la solubilité de O dans le chloroforme

### Q1.2.1

#### Solution
L’état standard est **le constituant pur dans la phase condensée considérée**, à la température $T$ et à la pression standard $p^\circ=1$ bar. La phase liquide pure peut être prise comme référence même si elle est métastable à cette température.

### Q1.2.2

#### Solution
Le potentiel chimique est l’enthalpie libre molaire partielle.

$$\mu_i=\left(\frac{\partial G}{\partial n_i}\right)_{T,p,n_{j\ne i}}$$

À température et composition fixées, sa dérivée par rapport à la pression est le volume molaire partiel $\bar V_i$.

$$\left(\frac{\partial\mu_i}{\partial p}\right)_{T,\{n_j\}}=\bar V_i$$

Pour le corps pur, $\bar V_i$ est son volume molaire, positif, et $\mu_i$ croît avec $p$.

### Q1.2.3

#### Solution
Pour le corps pur condensé, l’intégration à température constante donne

$$\mu^*_{i,\mathrm{cd}}(T,p)=\mu^\circ_{i,\mathrm{cd}}(T)+\int_{p^\circ}^{p}V^*_{m,i}(T,p')\,\mathrm dp'.$$

Avec un volume molaire presque constant, la correction vaut approximativement $V^*_{m,i}(p-p^\circ)$. Aux pressions modérées envisagées, elle est négligée.

$$\boxed{\mu^*_{i,\mathrm{cd}}(T,p)\simeq\mu^\circ_{i,\mathrm{cd}}(T)}$$

### Q1.2.4

#### Solution
Le cristal est du O solide pur. Dans l’approximation précédente,

$$\boxed{\mu_{O,s}(T,p)\simeq\mu^\circ_{O,s}(T)}$$

### Q1.2.5

#### Solution
Dans un mélange idéal condensé, chaque activité dans la convention du corps pur vaut la fraction molaire $x_i$. On a exactement dans ce modèle

$$\mu_{i,l}(T,p,x_i)=\mu^*_{i,l}(T,p)+RT\ln x_i.$$

En négligeant la correction en pression de Q1.2.3,

$$\boxed{\mu_{i,l}(T,p,x_i)\simeq\mu^\circ_{i,l}(T)+RT\ln x_i}$$

### Q1.2.6

#### Solution
Dans la solution de chloroforme supposée idéale,

$$\boxed{\mu_{O,l}(T,p,x_O)\simeq\mu^\circ_{O,l}(T)+RT\ln x_O}$$

### Q1.2.7

#### Solution
À saturation, O peut passer d’une phase à l’autre sans variation d’enthalpie libre au premier ordre.

$$\boxed{\mu_{O,s}(T,p)=\mu_{O,l}(T,p,x_O)}$$

### Q1.2.8

#### Solution
L’égalité des potentiels chimiques donne $\mu^\circ_{O,s}(T)=\mu^\circ_{O,l}(T)+RT\ln x_O$. Pour la fusion standard de O, il vient

$\Delta_{\mathrm{fus}}G^\circ(T)=\mu^\circ_{O,l}(T)-\mu^\circ_{O,s}(T).$

$\boxed{\Delta_{\mathrm{fus}}G^\circ(T)=-RT\ln x_O}$

### Q1.2.9

#### Solution
Gibbs–Helmholtz appliquée aux états standards donne

$$\frac{\mathrm d}{\mathrm dT}\left(\frac{\Delta_{\mathrm{fus}}G^\circ}{T}\right)=-\frac{\Delta_{\mathrm{fus}}H^\circ}{T^2}.$$

Le remplacement de $\Delta_{\mathrm{fus}}G^\circ/T$ par $-R\ln x_O$ donne, le long de la courbe de saturation du modèle,

$$\boxed{\frac{\mathrm d\ln x_O}{\mathrm dT}=\frac{\Delta_{\mathrm{fus}}H^\circ}{RT^2}}$$

### Q1.2.10

#### Solution
À la température de fusion, $\Delta_{\mathrm{fus}}G^\circ(T_{\mathrm{fus}})=0$, donc $x_O(T_{\mathrm{fus}})=1$. À enthalpie standard de fusion constante, l’intégration donne

$$\ln x_O(T)=-\frac{\Delta_{\mathrm{fus}}H^\circ}{R}\left(\frac{1}{T}-\frac{1}{T_{\mathrm{fus}}}\right).$$

$$\boxed{x_O(T)=\exp\left[-\frac{\Delta_{\mathrm{fus}}H^\circ}{R}\left(\frac{1}{T}-\frac{1}{T_{\mathrm{fus}}}\right)\right]}$$

### Q1.2.11

#### Solution
Une solubilité massique de **$350\,\mathrm{g\,L^{-1}}$ est élevée**. La fraction molaire de $0{,}051$ est compatible avec cette forte masse dissoute, vu la masse molaire du soluté. Le chloroforme est un solvant moléculaire polarisable et faiblement polaire. Il peut solvater la molécule O par des interactions de dispersion et des interactions polaires, ce qui rend une bonne solubilité plausible. La valeur dépend aussi de la cohésion du cristal et de la température, comme l’illustre le modèle de fusion. Elle ne se déduit pas de la seule polarité.

## 2. Détermination des rendements quantiques

## 2.1 Génération d’une lumière monochromatique

### Q2.1.1

#### Solution
Dans l’état fondamental, les configurations sont

$$\boxed{\mathrm{Xe}:\ [\mathrm{Kr}]\,4d^{10}5s^25p^6}$$

$$\boxed{\mathrm{Hg}:\ [\mathrm{Xe}]\,4f^{14}5d^{10}6s^2}$$

Xe possède une couche de valence complète. Pour Hg, les sous-couches $5d$ et $6s$ sont pleines. Ces configurations fermées rendent les atomes peu réactifs dans les conditions considérées, Xe ayant la configuration d’un gaz noble.

### Q2.1.2

#### Solution
Le xénon appartient à la **famille des gaz nobles**, groupe 18.

### Q2.1.3

#### Solution
Le photon émis emporte l’énergie perdue par l’atome.

$E_\gamma=E_3-E_1.$

Numériquement, le photon a une énergie de $2{,}27\,\mathrm{eV}$.

$\lambda=\frac{hc}{E_\gamma}.$

$\boxed{\lambda\simeq547\,\mathrm{nm}}$

La radiation se situe **dans le vert du domaine visible**.

## 2.2 Étude de la réaction photochrome

### Q2.2.1

#### Solution
O absorbe surtout dans l’UV et sa solution est **pratiquement incolore**. La fermeture du cycle étend l’absorption vers le visible. La bande visible de F se situe principalement dans le violet, avec une queue vers le bleu. Par complémentarité, la solution de F présente donc une **teinte jaune-vert**. La figure 4 donne les spectres de mélanges photostationnaires et permet cette attribution qualitative.

### Q2.2.2

#### Solution
L’écart entre $S_0$ et $S_1$ est plus grand pour O que pour F. L’excitation de O demande donc un photon plus énergétique. **F absorbe à des longueurs d’onde plus grandes**, en accord avec la conjugaison plus étendue dans la forme fermée.

### Q2.2.3

#### Solution
Pour **O → F**, on irradie dans l’**ultraviolet**, par exemple à 313 ou 365 nm. Pour privilégier **F → O**, on irradie dans le **visible de courte longueur d’onde**, du côté violet à bleu de la bande de F (par exemple vers $440\,\mathrm{nm}$), là où O absorbe peu. Si les deux espèces absorbent, les deux sens peuvent se produire.

### Q2.2.4

#### Solution
À environ $547\,\mathrm{nm}$, le spectre est au-delà de la bande visible exploitable, qui s’éteint vers $480\,\mathrm{nm}$. **La raie verte ne permet efficacement ni la cyclisation ni la cycloréversion** dans les conditions du sujet.

## 2.3 Détermination de l’intensité absorbée par O

### Q2.3.1

#### Solution
À longueur d’onde fixée, l’absorbance d’une solution homogène est proportionnelle à l’épaisseur traversée et à la concentration de l’espèce absorbante. Pour une épaisseur $x$,

$$A_i(x)=\varepsilon_i[i]x.$$

Les absorbances s’additionnent pour des absorbeurs indépendants. La loi s’applique à un rayonnement suffisamment monochromatique et à une solution diluée, homogène, sans diffusion notable, avec des coefficients d’absorption indépendants de la concentration.

### Q2.3.2

#### Solution
$$\boxed{A(x)=\log_{10}\left(\frac{I_0}{I_t(x)}\right)}$$

### Q2.3.3

#### Solution
Posons $k=\varepsilon'_O[O]+\varepsilon'_F[F]$, avec $\varepsilon'_i=\varepsilon_i\ln 10$. L’absorbance sur la distance $x$ vaut $(\varepsilon_O[O]+\varepsilon_F[F])x$, d’où

$$\boxed{I_t(x)=I_0\exp(-kx)}$$

### Q2.3.4

#### Solution
$$\boxed{\mathrm d I_{a,O}(x)=\varepsilon'_O[O]I_0\exp(-kx)\,\mathrm dx}$$

Ici $k=\varepsilon'_O[O]+\varepsilon'_F[F]$ contient l’atténuation due aux deux espèces.

### Q2.3.5

#### Solution
En intégrant de $0$ à $l$, pour $k>0$, on obtient

$$I_{a,O}(l)=\frac{I_0\varepsilon'_O[O]}{k}\left(1-\exp(-kl)\right).$$

L’identification donne

$$\boxed{\alpha'_O=\frac{I_0\varepsilon'_O[O]}{\varepsilon'_O[O]+\varepsilon'_F[F]}}$$

$$\boxed{A'=l\left(\varepsilon'_O[O]+\varepsilon'_F[F]\right)}$$

Si les deux espèces sont transparentes, l’absorption est nulle.

### Q2.3.6

#### Solution
Avec $A=l(\varepsilon_O[O]+\varepsilon_F[F])$, on a $A'=A\ln 10$. Les deux flux absorbés sont ainsi

$$\boxed{I_{a,O}(l)=\alpha_O(1-10^{-A})}$$

$$\boxed{\alpha_O=I_0\frac{\varepsilon_O[O]}{\varepsilon_O[O]+\varepsilon_F[F]}}$$

$$\boxed{I_{a,F}(l)=I_0\frac{\varepsilon_F[F]}{\varepsilon_O[O]+\varepsilon_F[F]}(1-10^{-A})}$$

La somme est $I_0(1-10^{-A})$, le flux incident diminué du flux transmis.

## 2.4 Obtention d’un état photostationnaire

### Q2.4.1

#### Solution
Pour F → O, le rendement compte les molécules de O formées par F excité.

$$\boxed{\phi_F=\frac{\text{nombre de molécules de O formées par F → O}}{\text{nombre de photons absorbés par F}}}$$

### Q2.4.2

#### Solution
À $365\,\mathrm{nm}$, **la cyclisation O → F et la cycloréversion F → O** peuvent toutes deux se produire dès lors que les deux formes sont présentes.

### Q2.4.3

#### Solution
La cyclisation consomme O et la cycloréversion le régénère. La division par $V$ convertit les débits molaires en vitesses de variation de concentration.

$$\boxed{\frac{\mathrm d[O]}{\mathrm dt}=\frac{-\phi_O I_{a,O}(l)+\phi_F I_{a,F}(l)}{V}}$$

### Q2.4.4

#### Solution
À l’EPS, $\mathrm d[O]/\mathrm dt=0$. En simplifiant le flux total absorbé et le dénominateur commun issus de Q2.3.6, pour une solution effectivement irradiée et absorbante, il reste

$$\phi_O\varepsilon_O[O]_{\mathrm{EPS}}=\phi_F\varepsilon_F[F]_{\mathrm{EPS}}.$$

$$\boxed{\left(\frac{[O]}{[F]}\right)_{\mathrm{EPS}}=\frac{\varepsilon_F\phi_F}{\varepsilon_O\phi_O}}$$

### Q2.4.5

#### Solution
La concentration totale se conserve et vaut $C_{\mathrm{tot}}=[O]+[F]$. Puisque F est absent initialement,

$$\boxed{X_F=\frac{[F]}{[O]+[F]}}$$

### Q2.4.6

#### Solution
Le remplacement du rapport $[O]/[F]$ par sa valeur stationnaire donne

$$\boxed{X_{F,\mathrm{EPS}}=\frac{\varepsilon_O\phi_O}{\varepsilon_O\phi_O+\varepsilon_F\phi_F}}$$

### Q2.4.7

#### Solution
Sur la figure 4, vers $440\,\mathrm{nm}$, la courbe de l’EPS préparé à 365 nm est au-dessus de celle de l’EPS préparé à 313 nm. À cette **même longueur d’onde de lecture**, F absorbe davantage que O. Pour une même cuve et la même concentration totale, l’EPS qui absorbe le plus contient davantage de F.

$$\boxed{X_{F,\mathrm{EPS}}(365\,\mathrm{nm})>X_{F,\mathrm{EPS}}(313\,\mathrm{nm})}$$

### Q2.4.8

#### Solution
La courbe de O pur indique une absorbance à 313 nm légèrement supérieure à celle à 365 nm.

$$\varepsilon_O(313\,\mathrm{nm})>\varepsilon_O(365\,\mathrm{nm})$$

Pour des rendements quantiques constants et positifs, un $X_F$ stationnaire plus grand signifie un rapport $\varepsilon_F/\varepsilon_O$ plus petit. Le rapport et le dénominateur de ce rapport sont donc tous deux plus petits à 365 nm.

$$\boxed{\varepsilon_F(313\,\mathrm{nm})>\varepsilon_F(365\,\mathrm{nm})}$$

### Q2.4.9

#### Solution
Pour des rendements égaux et non nuls, l’équilibre des vitesses sous irradiation donne

$X_{F,\mathrm{EPS}}=\frac{2\varepsilon_F}{2\varepsilon_F+\varepsilon_F}.$

$\boxed{X_{F,\mathrm{EPS}}=\frac23}$

Partant de O seul, le taux augmente tant que la vitesse de cyclisation dépasse celle de cycloréversion. Le bilan de Q2.4.3 donne un signe positif jusqu’à ce plateau, qui est donc le maximum atteint asymptotiquement.

### Q2.4.10

#### Solution
Pour des rendements égaux non nuls, la conversion complète exige une longueur d’onde pour laquelle **$\varepsilon_O>0$ et $\varepsilon_F=0$**. Alors seule la cyclisation est active. Si les deux coefficients sont nuls, l’irradiation laisse la composition initiale inchangée.

## 2.5 Étude cinétique de la réaction photochrome O → F

### Q2.5.1

#### Solution
B est un **point isobestique**, situé vers $400\,\mathrm{nm}$ sur la figure 4. L’absorbance vaut $l\varepsilon_O C_{\mathrm{tot}}+l(\varepsilon_F-\varepsilon_O)[F]$. Des solutions de compositions différentes et de même concentration totale ont donc la même absorbance en B si

$$\boxed{\varepsilon_O(\lambda_B)=\varepsilon_F(\lambda_B)}$$

### Q2.5.2

#### Solution
À $\lambda_B$, on note $\varepsilon_B$ le coefficient commun. L’absorbance $A=l\varepsilon_B C_{\mathrm{tot}}$ est constante pendant l’irradiation. Le flux absorbé par O se réduit à

$$\boxed{I_{a,O}(l)=\frac{[O]}{C_{\mathrm{tot}}}I_0(1-10^{-A})}$$

### Q2.5.3

#### Solution
En substituant les flux à $\lambda_B$ dans le bilan cinétique,

$$\frac{\mathrm d[O]}{\mathrm dt}=\frac{I_0(1-10^{-A})}{VC_{\mathrm{tot}}}\left[-\phi_O[O]+\phi_F(C_{\mathrm{tot}}-[O])\right].$$

On obtient bien la forme recherchée.

$$\boxed{\frac{\mathrm d[O]}{\mathrm dt}=-K(\phi_O+\phi_F)[O]+K_0}$$

### Q2.5.4

#### Solution
$$\boxed{K=\frac{I_0(1-10^{-A})}{VC_{\mathrm{tot}}}}$$

$$\boxed{K_0=K\phi_F C_{\mathrm{tot}}}$$

Si le temps est en secondes, $K$ s’exprime en $\mathrm{s^{-1}}$ et $K_0$ en unité de concentration par seconde.

### Q2.5.5

#### Solution
On note $\Phi=\phi_O+\phi_F>0$ et $\kappa=K\Phi$. La solution constante est $[O]_\infty=K_0/\kappa$. L’écart à cette solution vérifie $\mathrm d([O]-[O]_\infty)/\mathrm dt=-\kappa([O]-[O]_\infty)$. Avec $[O](0)=C_{\mathrm{tot}}$,

$$\boxed{[O](t)=C_{\mathrm{tot}}\left(\frac{\phi_F}{\Phi}+\frac{\phi_O}{\Phi}\exp(-\kappa t)\right)}$$

### Q2.5.6

#### Solution
$$\boxed{X_F(t)=\frac{\phi_O}{\Phi}\left(1-\exp(-\kappa t)\right)}$$

$$\boxed{X_{F,\mathrm{EPS}}=\frac{\phi_O}{\Phi}}$$

### Q2.5.7

#### Solution
On irradie à $\lambda_B$ et on mesure au cours du temps l’absorbance à une autre longueur d’onde $\lambda_m$ où $\varepsilon_F\ne\varepsilon_O$. La lecture doit perturber le moins possible le système, par exemple en mesurant par brefs intervalles. À cette longueur d’onde,

$$A_m(t)-A_m(0)=lC_{\mathrm{tot}}(\varepsilon_F-\varepsilon_O)X_F(t).$$

On peut ajuster une exponentielle vers le plateau ou tracer

$$\ln\left(\frac{A_m(\infty)-A_m(t)}{A_m(\infty)-A_m(0)}\right)=-\kappa t.$$

On mesure ou étalonne $I_0$, puis on calcule $K$ avec les données d’irradiation et l’absorbance à $\lambda_B$.

$$\boxed{\phi_O+\phi_F=\frac{\kappa}{K}}$$

### Q2.5.8

#### Solution
Avec $\Phi$ obtenu en Q2.5.7 et le plateau $X_{F,\mathrm{EPS}}$, mesuré par spectrophotométrie avec des coefficients d’absorption étalonnés, on obtient séparément

$$\boxed{\phi_O=X_{F,\mathrm{EPS}}\Phi}$$

$$\boxed{\phi_F=(1-X_{F,\mathrm{EPS}})\Phi}$$

### Q2.5.9

#### Solution
$\phi_O=0{,}33\times0{,}95.$

$\boxed{\phi_O\simeq0{,}31}$

$\phi_F=0{,}67\times0{,}95.$

$\boxed{\phi_F\simeq0{,}64}$

Les deux rendements sont sans dimension.

## Deuxième problème — La Chimie Click : étude et applications de la réaction de Huisgen

## 1. La réaction de Huisgen

## 1.1 Étude du mécanisme

### Q1.1.1

#### Solution
On note $N_a$ l’azote lié à Me, $N_b$ l’azote central et $N_c$ l’azote terminal. Les deux formes de Lewis principales sont

$$\mathrm{Me{-}N_a{=}N_b^{+}{=}N_c^{-}}\longleftrightarrow\mathrm{Me{-}N_a^{-}{-}N_b^{+}{\equiv}N_c}.$$

La première a respectivement un, zéro et deux doublets libres sur $N_a,N_b,N_c$. La seconde en a deux, zéro et un. Dans les deux cas, chaque azote respecte l’octet et la charge totale est nulle.

### Q1.1.2

#### Solution
Le cycle formé suit l’ordre $N_1-N_2=N_3-C_4-C_5-N_1$, avec Me sur $N_1$. Le méthyle du propène peut se retrouver sur $C_4$ ou sur $C_5$. On obtient donc **les 1,4- et 1,5-diméthyl-4,5-dihydro-1H-1,2,3-triazoles**, deux régioisomères de constitution. Pour chacun, le carbone portant le méthyle est stéréogène et les deux énantiomères sont accessibles en milieu achiral.

### Q1.1.3

#### Solution
C’est une **cycloaddition [3+2] concertée** à six électrons. À partir de $\mathrm{Me{-}N_a{=}N_b^{+}{=}N_c^{-}}$, le doublet libre de $N_c$ forme une liaison avec l’un des carbones de l’alcène.

Les électrons $\pi$ de l’alcène forment simultanément la liaison entre l’autre carbone et $N_a$. Le doublet $\pi$ de $N_a=N_b$ se reporte sur $N_b$.

Les deux orientations de l’alcène donnent les deux régioisomères. La liaison $N_b=N_c$ subsiste.

## 1.2 Étude de la réaction

### Q1.2.1

#### Solution
On prend $C(1)$ terminal, $C(2)$ substitué, puis le groupe méthyle en troisième position.

Les éléments diagonaux valent $\alpha-E$ pour les deux carbones et $\alpha+2\beta-E$ pour le méthyle. Le couplage entre carbones vaut $\beta$. Celui entre le carbone substitué et le méthyle vaut $0{,}7\beta$.

$$\boxed{\det\begin{pmatrix}
\alpha-E & \beta & 0\\
\beta & \alpha-E & 0{,}7\beta\\
0 & 0{,}7\beta & \alpha+2\beta-E
\end{pmatrix}=0}$$

### Q1.2.2

#### Solution
Avec $x=(E-\alpha)/\beta$, le déterminant réduit donne

$$-x\left[-x(2-x)-0{,}49\right]-(2-x)=0.$$

L’énergie $E$ s’obtient donc à partir des racines de

$$\boxed{x^3-2x^2-1{,}49x+2=0}$$

### Q1.2.3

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

#### Solution
On privilégie les interactions entre la plus haute orbitale occupée (HO) d’un partenaire et la plus basse orbitale vacante (BV) de l’autre. Les meilleurs recouvrements liante et les plus petits écarts énergétiques donnent les interactions les plus stabilisantes. Pour le propène, **la HO est $\psi_2$ et la BV est $\psi_3$**.

### Q1.2.5

#### Solution
En utilisant les énergies de l’azidobenzène du tableau 1,

$\Delta E_{\mathrm{HO(azide),BV(propène)}}=[4{,}9-(-11{,}1)]\,\mathrm{eV}.$

Cet écart vaut $16{,}0\,\mathrm{eV}$. Pour l’autre interaction,

$\Delta E_{\mathrm{HO(propène),BV(azide)}}=[3{,}1-(-13{,}6)]\,\mathrm{eV}.$

Cet écart vaut $16{,}7\,\mathrm{eV}$.

L’interaction **HO de l’azidobenzène – BV du propène** est retenue en premier, car son écart énergétique est le plus petit. Les deux écarts restent proches.

### Q1.2.6

#### Solution
Sur la HO de l’azidobenzène, le coefficient de l’azote terminal $N(1)$ vaut $+0{,}42$. Celui de l’azote $N(3)$, lié à Ph, vaut $-0{,}60$.

Dans la BV du propène, les signes sur $C(1)$ et $C(2)$ sont opposés, avec $|c_2|\simeq1{,}08|c_1|$.

L’orientation qui associe les plus grands modules relie $N(3)$ au carbone substitué et $N(1)$ au carbone terminal. Les phases permettent des recouvrements constructifs aux deux extrémités. Le modèle privilégie donc **le 5-méthyl-1-phényl-4,5-dihydro-1H-1,2,3-triazole**. La préférence est faible sur ce seul critère, car les deux coefficients carbonés sont voisins.

### Q1.2.7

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

## 1.3 Extension à d’autres dipolarophiles

### Q1.3

#### Solution
Le schéma 3 associe le phénylacétylène $\mathrm{Ph{-}C{\equiv}CH}$ et l’azidoacétate de benzyle $\mathrm{N_3{-}CH_2{-}CO_2CH_2Ph}$. Sous catalyse par Cu(I), on forme le **triazole 1,4-disubstitué**. Son $N_1$ porte $\mathrm{CH_2CO_2CH_2Ph}$, son $C_4$ porte Ph et son $C_5$ porte H. Le produit 2 est le **2-(4-phényl-1H-1,2,3-triazol-1-yl)acétate de benzyle**.

## 2. Synthèse d’un composé polycyclique par Chimie Click

## 2.1 Synthèse stéréosélective du composé 4a

### Q2.1.1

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

#### Solution
Chaque double liaison forme un bromonium par liaison d’un même $\mathrm{Br^+}$ à ses deux carbones. Les ponts relient donc $C_1$ à $C_2$ et $C_4$ à $C_5$. En Cram, on les représente soit **tous deux en coins pleins**, soit **le premier en coins pleins et le second en coins hachurés**. Dans le premier cas les ponts sont cis, dans le second ils sont trans. Les deux ions doublement pontés sont **diastéréoisomères**.

### Q2.1.3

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

#### Solution
Sur chaque alcène, $\mathrm{Br_2}$ se polarise. Les électrons $\pi$ forment les liaisons au Br pontant, avec rupture de Br–Br et départ de $\mathrm{Br^-}$.

Pour le produit tout-$R$ dans le repère retenu, les deux bromoniums sont formés derrière le cycle. L’eau les ouvre depuis l’avant en $C_1$ et $C_4$.

La déprotonation des oxoniums donne **OH en avant en $C_1,C_4$ et Br en arrière en $C_2,C_5$**. À chaque centre, l’hétéroatome est prioritaire, suivi de la branche qui passe par l’autre carbone de la bromohydrine, puis de l’autre branche et de H. On trouve bien quatre descripteurs $R$.

### Q2.1.5

#### Solution
La soude déprotone les deux alcools. Chacun des alcoolates attaque son carbone voisin porteur de Br par l’arrière de la liaison C–Br. La fermeture en trois chaînons est une $\mathrm{S_N2}$ intramoléculaire, avec départ de $\mathrm{Br^-}$ et inversion géométrique aux carbones $C_2$ et $C_5$. Elle s’effectue à partir d’une disposition favorable du couple alcoolate–bromure, de type trans-diaxial dans une chaise. Les deux O se retrouvent sur la face avant, d’où **le diépoxyde cis 4a**.

La réaction est **stéréospécifique**, car la configuration du substrat impose les deux inversions et la géométrie du produit. Pour le stéréoisomère engagé, la formation du diépoxyde est également stéréosélective puisqu’elle mène à un seul arrangement des ponts. Une bromohydrine ayant les OH sur des faces opposées conduit au diépoxyde trans.

### Q2.1.6

#### Solution
Une **double époxydation par un peracide**, par exemple deux équivalents d’acide méta-chloroperbenzoïque pour les deux liaisons C=C, conduit aux diépoxydes 4. L’attaque sur la même face ou sur l’autre face lors de la seconde époxydation correspond aux produits cis et trans.

## 2.2 Synthèse du composé 7

### Q2.2.1

#### Solution
Dans le Cram de Q2.1.1, **$C_1$ et $C_4$ portent OH en coin plein**, et **$C_2$ et $C_5$ portent $\mathrm{N_3}$ en coin hachuré**, chaque H portant le signe opposé. Avec O ou N prioritaire, puis la branche passant par le voisin fonctionnalisé, les quatre centres sont $R$.

### Q2.2.2

#### Solution
Le nucléophile $\mathrm{N_3^-}$ attaque $C_2$ et $C_5$ par la face arrière de 4a. À chaque étape, la liaison C–O du carbone attaqué se rompt avec inversion de ce carbone. La protonation de l’alcoolate en milieu aqueux tamponné par $\mathrm{NH_4^+}$ laisse les OH en avant sur $C_1$ et $C_4$. On obtient 5.

L’ouverture aux sites symétriques $C_1$ et $C_4$ produit **l’énantiomère tout-$S$**. Les deux voies sont équivalentes en milieu achiral et la voie proposée fournit le couple racémique.

Deux ouvertures croisées, en $(C_2,C_4)$ ou en $(C_1,C_5)$, conduisent à l’autre constitution possible, **le 4,6-diazidocyclohexane-1,3-diol**, avec les deux OH cis entre eux et les deux azides cis sur l’autre face. Le schéma ne quantifie pas une éventuelle compétition de cette voie avec la formation du 1,4-diol.

### Q2.2.3

#### Solution
L’alcyne du schéma 5 est le but-2-ynedioate de diéthyle, $\mathrm{EtO_2C{-}C{\equiv}C{-}CO_2Et}$. Chaque azide forme un triazole portant un ester éthylique sur $C_4$ et un sur $C_5$. L’azote lié au cyclohexane devient $N_1$ du triazole.

Dans le **Cram de 6**, les OH sont en coins pleins en positions 1 et 4. Les groupes **4,5-bis(éthoxycarbonyl)-1,2,3-triazol-1-yles** sont en coins hachurés en positions 2 et 5. Aucune liaison à un carbone stéréogène du cyclohexane n’est rompue dans cette étape.

### Q2.2.4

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

#### Solution
L’APTS protone le carbonyle de l’ester situé en $C_5$ du triazole voisin du OH diéquatorial. Celui-ci attaque le carbone carbonylé et forme un intermédiaire tétraédrique. Les transferts de proton permettent le départ d’éthanol lors de la reformation du carbonyle, puis la déprotonation régénère l’acide. C’est une **transestérification intramoléculaire**. La lactone à six chaînons suit le trajet cyclique ci-dessous, avec $C_{5,\mathrm{triaz}}$ adjacent à $N_{1,\mathrm{triaz}}$.

$$\mathrm{C}_{1,\mathrm{cycl}}-\mathrm O-\mathrm C(=\mathrm O)-\mathrm C_{5,\mathrm{triaz}}-\mathrm N_{1,\mathrm{triaz}}-\mathrm C_{2,\mathrm{cycl}}-\mathrm C_{1,\mathrm{cycl}}$$

L’ester en position 4 du même triazole donnerait un cycle plus grand. Les deux paires OH–triazole de 6 jouent des rôles équivalents, donc leur première lactonisation conduit au même 7 pour un énantiomère donné de 6. La fusion trans verrouille la chaise et laisse l’autre paire en disposition diaxiale, défavorable à une seconde fermeture. Le produit observé est **une monolactone**, avec un OH libre et trois esters éthyliques conservés. L’énantiomère de 6 donnerait l’image miroir de ce produit.

## 3. Utilisations de diazides

## 3.1 Synthèse de polymère par Chimie Click

### Q3.1.1

#### Solution
L’insertion de Mg dans la liaison C–Cl du 1-chlorobutane donne le **chlorure de butylmagnésium**. La formation de l’organomagnésien se fait en solvant éthéré anhydre, sous atmosphère inerte.

$$\mathrm{CH_3CH_2CH_2CH_2Cl}+\mathrm{Mg}\longrightarrow\mathrm{CH_3CH_2CH_2CH_2MgCl}$$

En présence d’un excès d’éthyne, l’organomagnésien joue le rôle de base. Le transfert de proton donne le **chlorure d’éthynylmagnésium 8** et du butane. On maintient le milieu anhydre pour conserver 8.

$$\mathrm{C_4H_9MgCl}+\mathrm{HC{\equiv}CH}\longrightarrow\mathrm{C_4H_{10}}+\mathrm{HC{\equiv}C{-}MgCl}$$

### Q3.1.2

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

#### Solution
Il faut faire réagir le diazide avec un **comonomère possédant deux fonctions alcynes terminales** pour que les couplages puissent se répéter de proche en proche. Une proportion voisine de l’égalité entre fonctions azide et alcyne, une conversion élevée et des conditions favorisant le couplage intermoléculaire permettent d’obtenir de longues chaînes. Avec 10 monofonctionnel, la fixation d’un alcyne consomme une extrémité sans créer de nouveau site de croissance.

## 3.2 Synthèse de macrocycles par Chimie Click

### Q3.2.1

#### Solution
14 est la 2,9-bis(4-hydroxyphényl)-1,10-phénanthroline. 15 est le dérivé primaire $\mathrm{ClCH_2CH_2{-}O{-}CH_2CH_2{-}O{-}CH_2CH_2OH}$. Le carbonate met les phénols en équilibre avec leurs phénolates, ce que favorise la différence des $pK_a$ donnés ($10{,}3$ contre $9{,}9$). Chaque phénolate attaque le carbone primaire portant Cl par $\mathrm{S_N2}$. La consommation du phénolate par alkylation entraîne l’équilibre acido-basique.

Dans **16**, chacun des noyaux phényles porte en para de la phénanthroline le bras

$$\mathrm{Ar{-}O{-}CH_2CH_2{-}O{-}CH_2CH_2{-}O{-}CH_2CH_2{-}OH}.$$

Les deux OH terminaux sont ensuite propargylés pour donner 17. L’étape 14 → 16 est une **double synthèse d’éthers de Williamson**.

### Q3.2.2

#### Solution
**a)** Le produit monobromé majoritaire est le **3-bromobenzaldéhyde**. $\mathrm{FeBr_3}$, acide de Lewis, polarise $\mathrm{Br_2}$. Le noyau aromatique attaque le brome électrophile en position méta de $\mathrm{CHO}$ et forme un complexe $\sigma$. $\mathrm{FeBr_4^-}$ arrache le proton du carbone attaqué. L’aromaticité est rétablie et $\mathrm{FeBr_3}$ régénéré, avec libération de HBr. C’est une substitution électrophile aromatique.

**b)** Le groupe $\mathrm{CHO}$ est attracteur par effets inductif et mésomère. Les complexes $\sigma$ des attaques ortho et para comportent une forme où la charge positive se trouve sur le carbone qui porte $\mathrm{CHO}$. Cette forme est défavorisée par l’effet attracteur du carbonyle. Le complexe de l’attaque méta évite cette localisation.

**c)** Après la première substitution, le cycle est encore désactivé et le brome ajouté exerce un effet inductif attracteur. La position 5, méta à $\mathrm{CHO}$, est aussi méta au brome. Elle ne bénéficie donc pas de la stabilisation mésomère que le brome apporte aux attaques ortho ou para par rapport à lui. Ces autres positions sont elles-mêmes ortho ou para à $\mathrm{CHO}$. La seconde bromation est donc défavorisée et les effets directeurs ne convergent pas vers C5. Dans les conditions décrites, la réaction **ne donne pas un accès préparatif au 3,5-dibromobenzaldéhyde**. L’argument explique le manque d’efficacité et de sélectivité, compatible avec les traces de polybromation mentionnées.

### Q3.2.3

#### Solution
**A est le 2,2-diméthylpropane-1,3-diol**, $\mathrm{HOCH_2{-}C(CH_3)_2{-}CH_2OH}$. **B est le 2-(3,5-dibromophényl)-5,5-diméthyl-1,3-dioxane**, l’acétal cyclique du 3,5-dibromobenzaldéhyde par A. Les deux Br restent sur le noyau aryle dans B. Leur remplacement ultérieur par $\mathrm{N_3}$ donne 18.

### Q3.2.4

#### Solution
L’acide protone l’oxygène de l’aldéhyde. Un OH de A attaque le carbonyle et, après transfert d’un proton, forme l’hémiacétal. La protonation du groupe OH dérivé du carbonyle permet le départ d’eau et la formation d’un oxocarbenium. L’autre OH du diol l’attaque intramoléculairement, donnant un oxonium cyclique à six chaînons. La déprotonation fournit B et régénère le catalyseur. C’est une **acétalisation cyclique réversible**, avec élimination nette d’une molécule d’eau.

### Q3.2.5

#### Solution
19 est un **macrocycle constitué d’une unité 17 et d’une unité 18 unies par deux 1,2,3-triazoles 1,4-disubstitués**. On peut le représenter par les deux chemins ci-dessous, qui joignent les mêmes unités à deux sites distincts.

```text
        bras 1 ── triazole 1 ── site aryle 3
17 ──┤                                      ├── 18
        bras 2 ── triazole 2 ── site aryle 5
```

Chaque $C_4$ triazolique est lié au $\mathrm{CH_2}$ du bras issu de l’alcyne terminal de 17. Chaque $N_1$ triazolique est lié à l’un des carbones 3 ou 5 de l’aryle de 18. Les deux $C_5$ des triazoles portent H. Le noyau phénanthroline de 17 et l’acétal cyclique de 18 sont conservés. La première cycloaddition est intermoléculaire, la seconde ferme le macrocycle.

### Q3.2.6

#### Solution
**13 possède deux sites donneurs** usuels, les deux azotes pyridiniques. **17 possède dix sites donneurs par doublet**, les deux mêmes N et les huit O éther des deux bras. Les deux alcynes terminaux peuvent aussi donner des interactions $\pi$ à des métaux appropriés. Si l’on compte également ces fonctions comme sites $π$, 17 en possède deux de plus. Les sites engagés pour former 20 sont les deux N pyridiniques de chaque ligand.

### Q3.2.7

#### Solution
Chaque 17 est un **ligand bidentate chélatant** par les N de la phénanthroline. Après la fixation du premier N, le second est déjà proche du cuivre et peut fermer le chélate. Deux molécules de 17 remplacent quatre molécules monodentates d’acétonitrile.

$$[\mathrm{Cu(CH_3CN)_4}]^+ + 2L \rightleftharpoons [\mathrm{Cu}L_2]^+ + 4\,\mathrm{CH_3CN}$$

Dans cette équation, $L$ désigne 17. La libération des quatre molécules d’acétonitrile apporte une contribution entropique favorable. L’effet chélate stabilise ainsi le complexe bis(phénanthroline) de Cu(I).

### Q3.2.8

#### Solution
20 est **$[\mathrm{Cu}(17)_2]^+$**, avec $\mathrm{PF_6^-}$ comme contre-ion. Le Cu(I), de configuration $d^{10}$, est entouré des quatre N dans une géométrie **tétraédrique déformée** par les angles de pince. Les plans des deux chélates $N$–Cu–$N$ sont approximativement perpendiculaires. On peut placer un ligand de part et d’autre du Cu dans le plan du dessin et l’autre dans un plan orthogonal, avec un N en avant et l’autre en arrière.

Dans le modèle spatial symétrique, le plan d’un ligand qui contient Cu échange les deux moitiés équivalentes de l’autre et laisse le premier invariant. Cette symétrie rend **le complexe idéalisé achiral**. Les conformations instantanées des bras flexibles ne se déduisent pas de la seule géométrie du cœur CuN₄.

### Q3.2.9

#### Solution
L’ammoniaque **retire le cuivre de son site de coordination** par formation d’espèces cuivre–ammoniac. Les deux anneaux fermés restent entrelacés. On peut aussi déplacer l’équilibre avec un capteur de Cu(I) tel que la bathocuproïne disulfonate. Une autre possibilité consiste à oxyder le cuivre dans des conditions compatibles avec le caténane, puis à piéger le Cu(II) par l’EDTA.

### Q3.2.10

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
