# Centrale-Supélec TSI — Physique-chimie 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/07e649828c7d92193de21d2da54af22f21a47a93#diff-5abc427074e6810221e4d634a70535b2eb0dbbf3930a19dc513edf563603c5f7) |

## Présentation du sujet

L’épreuve, d’une durée de 4 h avec calculatrice autorisée, comporte 62 questions sur un robot clarinettiste. La partie I étudie ses doigts électromécaniques, l’étalonnage de sa pression de souffle et le matériau de son support. La partie II confronte des modèles de cavités résonantes au comportement d’instruments à vent.

## Partie I — Le robot

## I.A — Les doigts

**I.A.1) Choix des ressorts**

### Q1
#### Solution
Isolons le cylindre en position « trou bouché », une fois l’impulsion terminée. On néglige le poids des pièces mobiles et les frottements. À l’équilibre, suivant l’axe de déplacement, la tension du câble compense l’attraction résiduelle de l’aimant : elle vaut $1{,}4\ \mathrm N$. Le câble idéal transmet cette tension au piston. Sur le piston, la traction du câble et la réaction de la clarinette s’opposent toutes deux à la poussée du ressort. Par action réciproque, la réaction vaut $5\ \mathrm N$. L’équilibre axial du piston donne donc :

$$\boxed{F_{\mathrm{ressort}}=5\ \mathrm N+1{,}4\ \mathrm N=6{,}4\ \mathrm N}$$

### Q2
#### Solution
Soient $A$ l’extrémité fixe et $M$ l’extrémité attachée au système. On note $\ell=AM$ la longueur courante, $\ell_0$ la longueur à vide et $k$ la raideur.

Avec $\vec u_{AM}$ unitaire dirigé de $A$ vers $M$, la force du ressort sur le système en $M$ est :

$$\boxed{\vec F=-k(\ell-\ell_0)\vec u_{AM}}$$

```text
A (appui) │──∿∿∿∿∿∿──● M (système)
           ←─── ℓ ───→
           u_AM : A → M
                     ← F si ℓ > ℓ₀
```

En compression, la force est au contraire dirigée selon $+\vec u_{AM}$.

### Q3
#### Solution
À vide, les longueurs s’ajoutent : $\boxed{\ell_0=\ell_{01}+\ell_{02}}$. Sous un effort de traction $T$, l’équilibre de la jonction impose le même effort dans les deux ressorts. L’allongement total est la somme des allongements :

$$\ell-\ell_0=\frac{T}{k_1}+\frac{T}{k_2}.$$

L’identification avec $T/k$ donne :

$$\boxed{k=\frac{k_1k_2}{k_1+k_2}}$$

### Q4
#### Solution
La raideur du tronçon conservé est $k_c=k\ell_0/\ell_c$. Comptée positivement dans le sens de la poussée sur le piston, la force est $F=k_c(\ell_c-x)$. Par conséquent,

$$F=k\ell_0\left(1-\frac{x}{\ell_c}\right),$$

d’où, pour $k\ell_0-F>0$,

$$\boxed{\ell_c=\frac{k\ell_0 x}{k\ell_0-F}}$$

### Q5
#### Solution
Pour le C634, $k\ell_0=0{,}4\times38=15{,}2\ \mathrm N$. En utilisant les millimètres dans la formule précédente :

$$\boxed{\ell_c=\frac{15{,}2\times18{,}5}{15{,}2-6{,}4}\ \mathrm{mm}\simeq32\ \mathrm{mm}}$$

Cette longueur est inférieure aux $38\ \mathrm{mm}$ disponibles et supérieure à la longueur de la cavité : le ressort y est comprimé.

**I.A.2) Les solénoïdes**

### Q6
#### Solution
On modélise le bobinage infini par une nappe uniforme de courant azimutal. Le plan passant par $M$ et perpendiculaire à $Oz$ est alors un plan de symétrie des courants. Le champ magnétique, vecteur axial, est normal à ce plan en $M$. **Le champ est donc parallèle à $Oz$** ; son sens est celui du pouce droit lorsque les doigts suivent le courant des spires.

### Q7
#### Solution
Les invariances de la nappe de courant par translation axiale et rotation autour de l’axe permettent d’écrire la norme du champ intérieur sous la forme $B(r)$. Prenons un contour d’Ampère rectangulaire, avec un côté de longueur $b$ orienté dans le sens du champ à l’intérieur et l’autre à l’extérieur, où le champ est nul. Les côtés radiaux ne contribuent pas. Le courant enlacé est $(N/\ell)bI$, d’où $B(r)b=\mu_0(N/\ell)bI$. Pour $I$ positif dans le sens considéré, avec $\vec u$ axial orienté par la règle de la main droite :

$$\boxed{\vec B(M)=\mu_0\frac{N}{\ell}I\,\vec u}$$

Le champ est uniforme à l’intérieur.

### Q8
#### Solution
En convention récepteur, les tensions de la résistance et de l’inductance sont $rI$ et $L\,\mathrm dI/\mathrm dt$. Pendant le palier de tension, la loi des mailles donne :

$$\boxed{L\frac{\mathrm dI}{\mathrm dt}+rI=E}$$

### Q9
#### Solution
L’énergie magnétique est $LI^2/2$ et vaut zéro à $0^-$. Une tension en échelon, finie, ne peut fournir une énergie finie non nulle pendant un intervalle de durée nulle à un courant fini. L’énergie reste donc nulle à $0^+$ :

$$\boxed{I(0^+)=0}$$

### Q10
#### Solution
La solution constante de l’équation forcée est $E/r$. La solution homogène est proportionnelle à $e^{-t/\tau}$ avec $\tau=L/r$. La condition initiale de Q9 donne, pour $0\le t\le t_0$,

$$\boxed{I(t)=\frac Er\left(1-e^{-t/\tau}\right)}$$

### Q11
#### Solution
Pour que le courant atteigne pratiquement son plateau sur une durée courte devant l’impulsion, il faut $\tau\ll t_0$, soit :

$$\boxed{L\ll rt_0=0{,}24\ \mathrm H}$$

Il n’y a pas de seuil unique sans tolérance. À titre de critère chiffré, imposer **au moins cinq constantes de temps avant la coupure** donne $L\le rt_0/5=48\ \mathrm{mH}$ ; l’écart relatif au plateau à $t_0$ est alors au plus $e^{-5}$.

### Q12
#### Solution
Après $t_0$, la source impose une tension nulle : le circuit reste fermé et $L\,\mathrm dI/\mathrm dt+rI=0$. Le courant est continu en $t_0$. Ainsi, pour $t\ge t_0$,

$$\boxed{I(t)=\frac Er\left(1-e^{-t_0/\tau}\right)e^{-(t-t_0)/\tau}}$$

Sous l’hypothèse de Q11, le facteur $1-e^{-t_0/\tau}$ est pratiquement égal à 1.

### Q13
#### Solution
**Montée et décroissance exponentielles ont la même constante de temps $\tau=L/r$.** Le plateau est voisin de $I_\infty=E/r\simeq1{,}67\ \mathrm A$. Allure, sans échelle :

```text
I
E/r ┤            ··············B
    │       ·····               ·
    │    A··                     ··
    │  ··                          ·C
    │ ·                              ·····················
  0 O────┬─────────────────────┬────┬─────────────────────┬─→ t
    0    τ                     t₀   t₀+τ                  2t₀
```

Le point $A$ a pour coordonnées $(\tau,(1-e^{-1})I_\infty)$. Le courant est continu au point de coupure $B$, de coordonnées $(t_0,I(t_0))$. Le point $C$ a pour coordonnées $(t_0+\tau,I(t_0)/e)$.

### Q14
#### Solution
En négligeant les transitoires, le courant vaut $E/r$ pendant $t_0$ et zéro ensuite. L’intégrale de la puissance Joule donne :

$$\boxed{W_J=\int_0^\infty rI^2(t)\,\mathrm dt\simeq\frac{E^2}{r}t_0\simeq0{,}67\ \mathrm J}$$

### Q15
#### Solution
La longueur de fil vaut approximativement $N\pi D$ et sa section $\pi d^2/4$. La masse de cuivre est ainsi :

$$m=\rho_{\mathrm{Cu}}N\pi D\,\frac{\pi d^2}{4}\simeq3{,}54\times10^{-2}\ \mathrm{kg}.$$

En attribuant toute l’énergie Joule au cuivre, sans échange thermique pendant l’impulsion :

$$\boxed{\Delta T\simeq\frac{W_J}{mc_{\mathrm{Cu}}}\simeq5{,}0\times10^{-2}\ \mathrm K}$$

L’échauffement moyen est très faible pour **une** impulsion ; ce calcul ne préjuge pas de la température en fonctionnement répété.

### Q16
#### Solution
Chaque atome de sommet est partagé entre huit mailles, chaque atome de centre de face entre deux. La population d’une maille cubique à faces centrées (CFC) est :

$$\boxed{Z=8\times\frac18+6\times\frac12=4}$$

### Q17
#### Solution
Sur une diagonale de face s’alignent les centres d’un atome de sommet, d’un atome de face et de l’atome du sommet opposé. Les voisins y sont tangents : la diagonale mesure deux diamètres atomiques. Par le théorème de Pythagore, elle mesure aussi $a\sqrt 2$. Ainsi :

$$\boxed{4r_{\mathrm{Cu}}=\sqrt2\,a}$$

### Q18
#### Solution
La masse de la maille est $4M_{\mathrm{Cu}}/N_A$ et son volume $a^3$, avec $a=2\sqrt2\,r_{\mathrm{Cu}}\simeq3{,}62\times10^{-10}\ \mathrm m$. Par conséquent,

$$\boxed{\rho=\frac{4M_{\mathrm{Cu}}}{N_A(2\sqrt2\,r_{\mathrm{Cu}})^3}\simeq8{,}90\times10^3\ \mathrm{kg\,m^{-3}}}$$

L’écart avec la donnée $8{,}96\times10^3\ \mathrm{kg\,m^{-3}}$ est inférieur à 1 %, ce qui est cohérent avec le modèle et l’arrondi du rayon.

## I.B — La « bouche » : contrôle de la pression

### Q19
#### Solution
Si les bornes 0 et 1024 sont toutes deux admises, il y a 1025 valeurs. Comme $2^{10}=1024<1025\le2^{11}$, il faut **au minimum 11 bits**. Si « 1024 » désigne le **nombre de niveaux**, alors les codes vont de 0 à 1023 et **10 bits** suffisent.

**I.B.1) Lien entre la différence de hauteur d’eau et la pression**

### Q20
#### Solution
Les contributions des faces verticales opposées s’annulent, la pression ne dépendant que de $z$. Les pressions du bas et du haut poussent respectivement vers le haut et vers le bas, sur l’aire $\mathrm dS=\mathrm dx\,\mathrm dy$. Donc :

$$\boxed{\mathrm d\vec F_p=[P(z)-P(z+\mathrm dz)]\,\mathrm dS\,\vec e_z}$$

### Q21
#### Solution
Le poids est $-\rho_{\mathrm{eau}}g\,\mathrm dS\,\mathrm dz\,\vec e_z$. À l’équilibre, sa somme avec la force de Q20 est nulle. En divisant la projection verticale par le volume puis en passant à la limite :

$$\boxed{\frac{\mathrm dP}{\mathrm dz}=-\rho_{\mathrm{eau}}g}$$

### Q22
#### Solution
Dans l’eau au repos de masse volumique constante, $P+\rho_{\mathrm{eau}}gz$ est constant. Notons $\Delta h=z_{\mathrm{atm}}-z_{\mathrm{bouche}}$ la différence d’altitude des interfaces eau-air, positive en surpression. En négligeant les variations de pression dans les colonnes d’air :

$$\boxed{\Delta P=P_{\mathrm{bouche}}-P_{\mathrm{atm}}=\rho_{\mathrm{eau}}g\Delta h}$$

**I.B.2) Étalonnage : lien entre la commande envoyée au système de régulation de la pression dans la « bouche » du robot et la pression réelle obtenue**

### Q23
#### Solution
La ligne 10 donne $u(\Delta h)=\sqrt2/\sqrt3\ \mathrm{mm}$. Pour deux lectures indépendantes de même incertitude-type $u_h$, on a $u(\Delta h)=\sqrt2\,u_h$. Ainsi $u_h=1/\sqrt3\ \mathrm{mm}$. Avec la convention $u_h=p/\sqrt3$ du formulaire, **la précision est de $\pm1\ \mathrm{mm}$ pour chaque lecture**.

### Q24
#### Solution
**Non.** Le tableau `x` de la ligne 5 est conservé dans toutes les simulations. Le tirage de la ligne 23 ne modifie que la différence de hauteur ; la ligne 27 réutilise les mêmes abscisses.

### Q25
#### Solution
Le tableau expérimental a neuf commandes espacées de 50. Il faut simuler `N` expériences, chacune avec `nx` points. Le fragment correspondant est :

```python
x = np.array([350 + 50*i for i in range(9)])  # ligne 5
# nx, Dh, uDh, N et aMC sont définis comme dans le sujet
for i in range(N):                            # ligne 18
    Dh_MC = []
    for j in range(nx):                       # ligne 21
        Dh_MC.append(np.random.normal(Dh[j], uDh))
    aMC.append(np.dot(x, Dh_MC) / np.dot(x, x))
```

### Q26
#### Solution
Dans $\Delta h=ax$, $\Delta h$ est mesurée en millimètres et $x$ est un nombre de commande sans dimension. **L’unité de $a$ est le millimètre, ou, explicitement, le millimètre par unité de commande.**

### Q27
#### Solution
L’incertitude-type s’arrondit à $0{,}0005$. La moyenne doit être arrondie au même rang décimal :

$$\boxed{a=(0{,}6475\pm0{,}0005)\ \mathrm{mm}\ \text{par unité de commande}}$$

### Q28
#### Solution
La cible $0{,}030\ \mathrm{bar}$ correspond à $3{,}0\times10^3\ \mathrm{Pa}$, donc à $\Delta h=\Delta P/(\rho_{\mathrm{eau}}g)\simeq305{,}8\ \mathrm{mm}$. La commande réelle calculée vaut $\Delta h/a\simeq472{,}3$. La loi étant linéaire, l’entier le plus proche minimise l’écart de pression :

$$\boxed{x=472}$$

## I.C — Synthèse du matériau servant de support à la clarinette

**I.C.1) Synthèse du méthacrylate de méthyle (MMA)**

### Q29
#### Solution
Les deux points représentent un doublet non liant :

```text
H—C≡N:          ..
                O:
               ╱ ╲
              H   H
```

**HCN** porte un doublet libre sur N ; **l’eau** en porte deux sur O. H respecte le duet, C, N et O l’octet.

### Q30
#### Solution
Les numéros atomiques corrects sont $Z_{\mathrm C}=6$ et $Z_{\mathrm N}=7$, non 12 et 13. N, à droite de C dans la même période, est plus électronégatif. Pour la liaison CN, C est le pôle partiel positif et N le pôle négatif. En convention physique, le moment dipolaire va du pôle négatif vers le positif :

$$\boxed{\mathrm{H}{-}\mathrm{C}^{\delta+}\overset{\xleftarrow{\ \vec p_{\mathrm{CN}}\ }}{\equiv}\mathrm{N}^{\delta-}\mathord{:}}$$

La flèche chimique de polarisation à queue barrée, si elle est employée, pointe au contraire vers N.

### Q31
#### Solution
Dans l’ordre linéaire H–C–N, le moment physique de la liaison HC pointe de C vers H et celui de CN de N vers C. Ils sont colinéaires et **de même sens**. Leur somme est non nulle : **HCN est polaire**, avec un moment dirigé du côté N vers le côté H.

### Q32
#### Solution
Les deux liaisons OH de l’eau, polarisées et non opposées du fait de la géométrie coudée, donnent une molécule polaire. **Première interaction :** HCN et l’eau présentent donc des interactions dipôle–dipôle. **Seconde interaction :** le doublet libre de N peut accepter une liaison hydrogène de l’eau, de type $\mathrm{O-H\cdots N}$. Ces interactions entre espèces différentes favorisent la miscibilité observée.

### Q33
#### Solution
$\mathrm{NaOH}$ solide est l’**hydroxyde de sodium**, ou **soude caustique**. C’est une **base forte** dans l’eau : sa dissolution fournit quantitativement des ions $\mathrm{Na^+}$ et $\mathrm{HO^-}$.

### Q34
#### Solution
À dissolution totale, en assimilant le volume final à $V$, la concentration en hydroxyde est $[\mathrm{HO^-}]=m/(M_{\mathrm{NaOH}}V)\simeq1{,}67\times10^{-2}\ \mathrm{mol\,L^{-1}}$. À $25\,^\circ\mathrm C$, en solution assimilée à une solution idéale, avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$ :

$$\boxed{\mathrm{pH}=14+\log_{10}\left(\frac{[\mathrm{HO^-}]}{c^\circ}\right)\simeq12{,}22}$$

### Q35
#### Solution
La première acidité de l’acide sulfurique est forte dans l’eau : la transformation de $\mathrm{H_2SO_4}$ en $\mathrm{HSO_4^-}$ et $\mathrm{H_3O^+}$ y est pratiquement totale en solution diluée. **Il n’y a pas de domaine de prédominance de $\mathrm{H_2SO_4}$ dans la plage de pH représentée.**

### Q36
#### Solution
La réaction associée à $K_a$ est :

$$\mathrm{HSO_4^-}+\mathrm{H_2O}\rightleftharpoons\mathrm{SO_4^{2-}}+\mathrm{H_3O^+}.$$

Avec une activité de l’eau prise égale à 1, $K_a=a_{\mathrm{H_3O^+}}a_{\mathrm{SO_4^{2-}}}/a_{\mathrm{HSO_4^-}}$. À la frontière de prédominance, les deux formes du couple sont en proportions égales. Dans le modèle dilué, leurs activités sont donc égales et $K_a=a_{\mathrm{H_3O^+}}$.

Sur la figure 14, les deux courbes se croisent à $50\,\%$, juste à gauche de la graduation $\mathrm{pH}=2$. On lit :

$$\boxed{pK_a=\mathrm{pH}_{\text{frontière}}\simeq1{,}9}$$

### Q37
#### Solution
La réaction 2 convertit la cyanhydrine A en méthacrylamide B, de même formule brute. D’après la loi de Hess appliquée au bilan $A\to B$ :

$$\boxed{\Delta_rH^\circ=\Delta_fH^\circ(B)-\Delta_fH^\circ(A)=-350\ \mathrm{kJ\,mol^{-1}}}$$

La réaction est **exothermique**. Une fois la température de $130\,^\circ\mathrm C$ atteinte, il faut **refroidir** pour évacuer la chaleur de réaction et maintenir cette température.

### Q38
#### Solution
Notons $B$ le méthacrylamide $\mathrm{CH_2{=}C(CH_3)CONH_2}$. Le méthanol apporte le groupe méthoxy de l’ester. Deux molécules d’amide fournissent les deux atomes d’azote d’une unité de sulfate d’ammonium. Avec l’acide sulfurique comme source de sulfate, le bilan moléculaire est :

$$\boxed{2B+2\,\mathrm{CH_3OH}+\mathrm{H_2SO_4}\longrightarrow 2\,\mathrm{MMA}+(\mathrm{NH_4})_2\mathrm{SO_4}}$$

Ici $\mathrm{MMA}$ désigne $\mathrm{CH_2{=}C(CH_3)COOCH_3}$.

**I.C.2) Étude d’un sous-produit : le sulfate d’ammonium**

### Q39
#### Solution
L’eau polaire stabilise les ions $\mathrm{NH_4^+}$ et $\mathrm{SO_4^{2-}}$ par hydratation, notamment par interactions ion–dipôle. La forte valeur du produit de solubilité fourni confirme que des concentrations ioniques élevées peuvent être atteintes avant saturation : **le sulfate d’ammonium est très soluble dans l’eau**.

### Q40
#### Solution
La dissolution d’une mole de sel donne deux moles d’ammonium et une mole de sulfate. Dans le modèle où les activités sont assimilées aux concentrations divisées par $c^\circ$, la solubilité $s$ en eau pure vérifie :

$$K_s=\left(\frac{2s}{c^\circ}\right)^2\frac{s}{c^\circ}.$$

Ainsi,

$$\boxed{s=c^\circ(K_s/4)^{1/3}\simeq5{,}78\ \mathrm{mol\,L^{-1}}}$$

Avec la masse molaire usuelle $M((\mathrm{NH_4})_2\mathrm{SO_4})\simeq132\ \mathrm{g\,mol^{-1}}$ :

$$\boxed{s_m=Ms\simeq7{,}6\times10^2\ \mathrm{g\,L^{-1}}}$$

### Q41
#### Solution
Pour une concentration initiale $C_0>0$ en sulfate et sans ammonium initial, la saturation vérifie $4s^2(C_0+s)=K_s(c^\circ)^3$. À $s$ fixé, le membre de gauche est supérieur à celui obtenu en eau pure, et il croît avec $s$. **La solubilité diminue : c’est l’effet d’ion commun.**

### Q42
#### Solution
L’enthalpie standard de dissolution est positive. La relation de Van’t Hoff donne $\mathrm d\ln K_s/\mathrm dT=\Delta_rH^\circ/(RT^2)>0$. Le produit de solubilité augmente avec $T$ et, d’après Q40, la solubilité aussi. **Pour récupérer davantage de solide, on refroidit puis on sépare les cristaux de la solution froide.**

### Q43
#### Solution
La base conjuguée de l’ammonium est **l’ammoniac $\mathrm{NH_3}$**. L’action sur l’eau est :

$$\mathrm{NH_4^+}+\mathrm{H_2O}\rightleftharpoons\mathrm{NH_3}+\mathrm{H_3O^+}.$$

Sa constante est la constante d’acidité :

$$\boxed{K_a=10^{-pK_a}=10^{-9{,}2}\simeq6{,}3\times10^{-10}}$$

### Q44
#### Solution
La réaction est $\mathrm{NH_4^+}+\mathrm{HO^-}\rightleftharpoons\mathrm{NH_3}+\mathrm{H_2O}$. Elle est la somme de la réaction de Q43 et de la neutralisation de $\mathrm{H_3O^+}$ par $\mathrm{HO^-}$, de constante $1/K_e$. Ainsi :

$$\boxed{K=\frac{K_a}{K_e}=10^{4{,}8}\simeq6{,}3\times10^4}$$

La transformation est **très favorisée dans le sens direct**, usuellement qualifiée de quasi totale.

**I.C.3) Cinétique de la polymérisation du PMMA**

### Q45
#### Solution
L’ordre 1 par rapport au monomère donne :

$$\boxed{v_p=k[\mathrm{MMA}]}$$

La vitesse étant une concentration divisée par un temps, **$k$ s’exprime en $\mathrm{s^{-1}}$** si le temps est en secondes.

### Q46
#### Solution
À volume constant, avec un coefficient stœchiométrique de disparition de valeur absolue 1, $\mathrm d[\mathrm{MMA}]/\mathrm dt=-k[\mathrm{MMA}]$. À $k$ constant, l’intégration avec la concentration initiale $[\mathrm{MMA}]_0$ donne

$$\boxed{[\mathrm{MMA}](t)=[\mathrm{MMA}]_0e^{-kt}}$$

### Q47
#### Solution
À demi-réaction, $[\mathrm{MMA}](t_{1/2})=[\mathrm{MMA}]_0/2$, d’où $e^{-kt_{1/2}}=1/2$. Ainsi :

$$\boxed{t_{1/2}=\frac{\ln 2}{k}}$$

### Q48
#### Solution
La loi d’Arrhénius est $k(T)=A\exp[-E_a/(RT)]$. À même concentration en monomère, le rapport des vitesses est celui des constantes de vitesse. Avec $T_1=323{,}15\ \mathrm K$, $T_2=328{,}15\ \mathrm K$ et $E_a=162\,000\ \mathrm{J\,mol^{-1}}$ :

$$\boxed{\frac{v_{p,2}-v_{p,1}}{v_{p,1}}=\exp\left[\frac{E_a}{R}\left(\frac1{T_1}-\frac1{T_2}\right)\right]-1\simeq1{,}51}$$

La vitesse est multipliée par environ $2{,}51$, soit **une augmentation d’environ 151 %**.

## Partie II — Cavités résonantes

## II.A — Cavité résonante électromagnétique

### Q49
#### Solution
Les équations locales de Maxwell s’écrivent en unités SI, avec $\rho$ et $\vec j$ les densités de charge et de courant :

| Loi | Forme générale | Vide sans charges ni courants |
|---|---|---|
| Maxwell–Gauss | $\nabla\cdot\vec E=\rho/\varepsilon_0$ | $\nabla\cdot\vec E=0$ |
| Maxwell–Thomson (flux magnétique) | $\nabla\cdot\vec B=0$ | $\nabla\cdot\vec B=0$ |
| Maxwell–Faraday | $\nabla\times\vec E=-\partial_t\vec B$ | $\nabla\times\vec E=-\partial_t\vec B$ |
| Maxwell–Ampère | $\nabla\times\vec B=\mu_0\vec j+\mu_0\varepsilon_0\partial_t\vec E$ | $\nabla\times\vec B=\mu_0\varepsilon_0\partial_t\vec E$ |

### Q50
#### Solution
D’après Maxwell–Faraday puis Maxwell–Ampère dans le vide, $\nabla\times(\nabla\times\vec E)=-\mu_0\varepsilon_0\partial_t^2\vec E$. Par l’identité du formulaire et Maxwell–Gauss sans charge, ce même double rotationnel vaut $-\Delta\vec E$. D’où **l’équation de d’Alembert** :

$$\boxed{\Delta\vec E-\mu_0\varepsilon_0\,\partial_t^2\vec E=\vec 0}$$

### Q51
#### Solution
L’onde est :

- **plane** : à $t$ fixé, la phase est uniforme dans chaque plan $x=\mathrm{constante}$ ;
- **progressive** vers $+x$ : un point de phase donnée se déplace à la vitesse $\omega/k$ ;
- **harmonique** : la dépendance temporelle est sinusoïdale à la pulsation unique $\omega$ ;
- **polarisée rectilignement** : le champ reste parallèle à $\vec e_y$, direction transverse à la propagation.

### Q52
#### Solution
La dérivée seconde spatiale multiplie le champ par $-k^2$ et la dérivée seconde temporelle par $-\omega^2$. Pour une onde non nulle, l’équation de d’Alembert impose $k^2=\varepsilon_0\mu_0\omega^2$.

Avec $c=(\mu_0\varepsilon_0)^{-1/2}$ et $k,\omega>0$, on obtient

$$\boxed{k=\frac{\omega}{c}}$$

### Q53
#### Solution
Le saut du champ électrique à une interface est normal à celle-ci. Sa composante tangentielle $E_y$ est donc continue, et nulle au contact de chaque conducteur parfait puisque le champ y est nul. En particulier, en $x=0$, il faudrait $E_0\cos(\omega t)=0$ pour tout $t$. Dès $t=0$, cela impose $\boxed{E_0=0}$. Une onde progressive de la forme proposée ne peut donc, seule, satisfaire les deux conditions aux limites.

### Q54
#### Solution
L’expression est le produit d’une fonction du temps par une fonction de l’espace ; les nœuds de $\sin(kx)$ sont fixes. **Il s’agit d’une onde stationnaire.**

### Q55
#### Solution
Comme $\sin(k\cdot0)=0$, on a $\boxed{\vec E(0,t)=\vec0}$ pour tout $t$. La composante tangentielle est donc égale à celle du champ dans le conducteur ; le champ proposé n’a pas non plus de composante normale.
Le saut de la composante normale est nul, ce qui donne $\sigma=0$ dans la relation de passage.

### Q56
#### Solution
En $L$, la nullité du champ tangentiel à tout instant impose $\sin(kL)=0$. Le choix $k=0$ donnerait un champ identiquement nul. Les modes non triviaux vérifient donc, pour $n\ge1$ :

$$
\boxed{\begin{aligned}
k_n&=\frac{n\pi}{L}\\
\omega_n&=\frac{n\pi c}{L}
\end{aligned}}
$$

Avec $\lambda_n=2\pi/k_n$ :

$$\boxed{L=n\frac{\lambda_n}{2}}$$

## II.B — Résonance d’un tube acoustique ouvert à ses deux extrémités

### Q57
#### Solution
La quantification donne $\lambda_n=2L/n$. Puisque la célérité satisfait $c_{\mathrm{son}}=\lambda_n f_n$ :

$$\boxed{f_n=\frac{n c_{\mathrm{son}}}{2L},\qquad n\ge1}$$

### Q58
#### Solution
Pour le fondamental, $n=1$. À $25\,^\circ\mathrm C$, avec $L=0{,}70\ \mathrm m$ :

$$\boxed{f_1=\frac{346}{2\times0{,}70}\ \mathrm{Hz}\simeq247\ \mathrm{Hz}}$$

### Q59
#### Solution
Dans la gamme tempérée usuelle, référencée au la3 français à $440\ \mathrm{Hz}$, le si2 est dix demi-tons plus bas. Sa fréquence est $440\times2^{-10/12}\ \mathrm{Hz}\simeq246{,}94\ \mathrm{Hz}$. La note est donc **si2**.

**II.B.1) Trous « anti-résonance parasite »**

### Q60
#### Solution
Ré♯3, mi3 et fa3 sont respectivement six, cinq et quatre demi-tons sous le la3. Leurs fréquences sont donc voisines de 311, 330 et $349\ \mathrm{Hz}$. Sous l’hypothèse d’un fondamental ouvert–ouvert, $L=c_{\mathrm{son}}/(2f)$ donne respectivement $0{,}556$, $0{,}525$ et $0{,}496\ \mathrm m$. On estime ainsi :

$$\boxed{L_{\mathrm{tube}}\simeq0{,}52\ \mathrm m\quad\text{(ordre de grandeur : 0,50 à 0,56 m)}}$$

Ces trois notes délimitent une bande perturbée ; elles ne sont pas trois fondamentaux distincts du même tube.

## II.C — Son produit par une clarinette

### Q61
#### Solution
La première raie de la figure 19 se situe vers $0{,}15\ \mathrm{kHz}$, ce qui donne le fondamental $f_{\mathrm{sp}}\simeq150\ \mathrm{Hz}$. La relation II.4, appliquée avec $n=1$, attribue à la clarinette la longueur

$$\boxed{L_{\mathrm{ouvert}}=\frac{c_{\mathrm{son}}}{2f_{\mathrm{sp}}}\simeq\frac{346}{2\times150}\ \mathrm m\simeq1{,}15\ \mathrm m}$$

### Q62
#### Solution
La longueur obtenue en Q61 vaut environ deux fois la longueur réelle $L=0{,}588\ \mathrm m$. À cette longueur réelle, le tube ouvert–ouvert exigerait un fondamental $c_{\mathrm{son}}/(2L)\simeq294\ \mathrm{Hz}$, alors que le spectre donne environ $150\ \mathrm{Hz}$.

**Le spectre exclut le modèle ouvert–ouvert pour la clarinette tous trous bouchés.** L’extrémité portant l’anche se comporte approximativement comme une extrémité fermée. Une colonne fermée–ouverte, dont le fondamental occupe un quart de longueur d’onde, donne $c_{\mathrm{son}}/(4L)\simeq147\ \mathrm{Hz}$, en accord avec la lecture de la figure 19.

## Bilan

Un ressort C634 coupé à environ $32\ \mathrm{mm}$ fournit l’effort demandé. Un transitoire électrique court devant $20\ \mathrm{ms}$ assure l’établissement de la commande des doigts, et une impulsion isolée chauffe peu la bobine. L’étalonnage du manomètre conduit à la commande 472 pour $0{,}030\ \mathrm{bar}$. En chimie, le refroidissement favorise la récupération du sulfate, tandis qu’une élévation de température accélère fortement la polymérisation. Enfin, c’est la nature des **deux** extrémités de la colonne d’air qui détermine si la longueur résonante fondamentale correspond à une demi-onde ou à un quart d’onde.
