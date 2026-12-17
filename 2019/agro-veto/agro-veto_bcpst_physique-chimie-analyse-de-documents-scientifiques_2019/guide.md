# Agro-Véto BCPST — Physique-chimie, analyse de documents scientifiques 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1. Modèles physiques

### 1.1. Hauteur de montée

La réaction normale du support ne travaille pas. Entre le départ et le sommet où la vitesse s’annule, la conservation de l’énergie mécanique donne $mv^2/2=mgL$, donc $v=\sqrt{2gL}$. Il faut mesurer $L$ verticalement.

### 1.2 a. Vitesse moyenne

La moyenne sur la profondeur est $V=d^{-1}\int_0^d v(z)\,dz$. En intégrant le profil donné, on obtient
$$V=\frac{\rho g\sin\theta}{\eta d}\left[\frac{d\,z^2}{2}-\frac{z^3}{6}\right]_0^d=\frac{\rho gd^2\sin\theta}{3\eta}.$$

### 1.2 b. Débits

Le débit par unité de largeur vaut $q=\int_0^dv(z)\,dz=Vd=\rho gd^3\sin\theta/(3\eta)$, en $\mathrm{m^2/s}$. Le débit total est $D_V=\ell q=\ell d V$, en $\mathrm{m^3/s}$.

### 1.2 c. Cisaillement aux limites

Le gradient donne $\eta v'(z)=\rho g\sin\theta\,(d-z)$. Le fond exerce sur la lave une force tangentielle par unité de surface $-\rho gd\sin\theta\,\vec e_x$, puisque le fond freine le liquide. À la surface libre, $v'(d)=0$ et la contrainte tangentielle est nulle.

> Le signe change si l’on calcule la force du liquide sur le fond. Dans le sujet, le système qui reçoit la force est le liquide.

### 1.3 a. Conservation des débits

En régime permanent et en l’absence de source latérale, aucune masse ne s’accumule entre deux sections. Le débit massique est identique en entrée et en sortie. Comme la masse volumique est constante, $D_V=\dot m/\rho$ l’est aussi.

### 1.3 b. Pression dans l’épaisseur

L’axe $Oz$ est normal au fond. Dans cette direction l’équilibre donne $dp/dz=-\rho g\cos\theta$. La condition en surface $p(d)=p_0$ donne $p(z)=p_0+\rho g(d-z)\cos\theta$.

### 1.3 c. Pression moyenne

$P=d^{-1}\int_0^dp(z)\,dz=p_0+\rho gd\cos\theta/2$. La surpression moyenne est la moitié de la surpression au fond.

### 1.3 d. Force de pression

Sur une section de largeur $\ell$, la norme vaut $\int_0^d p(z)\ell\,dz=P\ell d$. La force pointe vers l’intérieur du volume de contrôle, donc selon $+\vec e_x$ en entrée et $-\vec e_x$ en sortie. La même formule s’applique à chacune des deux sections avec ses propres valeurs locales.

### 1.3 e. Bilan en puissance

Entre les sections, la puissance thermique reçue s’ajoute à la puissance mécanique pour fournir la variation du flux d’énergie transportée. Le profil de vitesse et la section étant identiques, les flux cinétiques se compensent. Les puissances de pression d’entrée et de sortie se compensent également. Dans la modélisation demandée, on compense la contribution motrice de la pesanteur par le frottement et on néglige l’échauffement associé. Il reste $\dot m(u_2-u_1)=P_{th}$. Pour le liquide incompressible et indilatable, $u_2-u_1=c(T_2-T_1)$, d’où $T_2-T_1=P_{th}/(\rho cD_V)$. Une perte thermique a bien $P_{th}<0$.

### 1.4 a. Domaines

La figure 2 décrit un eutectique avec miscibilité totale à l’état liquide et solides purs. I contient un liquide homogène. II contient liquide et diopside solide. III contient liquide et anorthite solide. IV contient les deux solides. Le liquidus est formé des deux branches supérieures qui se rejoignent vers 43 % d’anorthite. Le solidus des mélanges est l’horizontale eutectique à 1274 °C. Aux pôles purs, on lit les températures de fusion propres aux deux corps.

### 1.4 b. Début de cristallisation

La composition totale est conservée. La verticale à 70 % massiques d’anorthite rencontre le liquidus sur sa branche droite vers 1440 à 1450 °C. La précision est celle du graphique.

### 1.4 c. Fin de cristallisation

Le dernier liquide, à la composition eutectique, se solidifie à 1274 °C.

### 1.4 d. Premiers cristaux de chaque espèce

En quittant le domaine I pour le domaine III, le premier solide est l’anorthite, vers 1440 à 1450 °C. Le diopside apparaît à 1274 °C, lorsque le liquide résiduel cristallise en donnant les deux solides.

### 1.4 e. Fractions des phases

À 1300 °C, l’horizontale coupe le liquidus vers $x_L=0{,}47$ en anorthite. Le solide est l’anorthite pure, $x_S=1$. Si $f_L$ est la fraction massique de liquide, $0{,}70=x_Lf_L+1(1-f_L)$. On obtient $f_L\simeq0{,}57$ et $f_S\simeq0{,}43$.

> Ne pas prendre 70 % pour la proportion de cristaux. C’est la teneur globale en anorthite, répartie entre le solide et le liquide.

## 2. Coulée de Kaupulehu

### 2.1 a. Température à la bouche

Dans le document 4, tous les pyroclastes proches de la bouche portent de l’olivine, quelques-uns contiennent du plagioclase et aucun ne présente de pyroxène. D’après le document 3, l’olivine apparaît vers 1220 °C, le plagioclase vers 1180 °C et le pyroxène vers 1150 °C. La rareté du plagioclase situe la lave près de son seuil d’apparition. Cela justifie l’estimation de 1180 °C.

### 2.1 b. Viscosité

À $T=1453$ K, le document 5 donne $\eta=3{,}8\times10^{-8}\exp(30500/T)\simeq50$ Pa·s pour le liquide seul. La figure 3 donne environ 4 à 5 % de cristaux. En prenant $\phi=0{,}045$, la correction $\eta_e=\eta(1-1{,}35\phi)^{-2{,}5}$ conduit à environ **58 Pa·s**. La fraction lue reste dans le domaine d’utilisation de cette loi.

### 2.2 a. Homogénéité du frottement

La composante massique vaut $-C_f v^2/d$. Le coefficient $C_f$ est sans dimension. Le quotient d’une vitesse au carré par une longueur a l’unité $\mathrm{m\,s^{-2}}$, celle d’une force divisée par une masse.

### 2.2 b. Vitesse en régime uniforme

La pesanteur a pour composante tangentielle $g\sin\theta$ vers l’aval. L’équilibre $g\sin\theta-C_fv^2/d=0$ donne $v=\sqrt{gd\sin\theta/C_f}$. Sous la racine on obtient des $\mathrm{m^2/s^2}$.

### 2.2 c. Vitesses à partir des hauteurs

Au point haut sur la rive, la vitesse s’annule dans le modèle sans frottement utilisé pour la montée. Avec $v_i=\sqrt{2gL_i}$ et les hauteurs $3{,}1$, $2{,}8$, $1{,}67$ et $0{,}82$ m, on obtient respectivement **7,79, 7,41, 5,72 et 4,01 m/s** (document 6).

### 2.2 d. Frottement à M1

M1 se trouve à 0,2 km de la bouche, donc en zone 1, de pente $12{,}5°$. Pour $d_1=3{,}0$ m, $C_{f1}=gd_1\sin(12{,}5°)/v_1^2\simeq0{,}10$ à deux chiffres significatifs (valeur intermédiaire 0,1047).

### 2.2 e. Régime à M1

Avec la longueur caractéristique imposée $4d_1$, $Re_1=\rho v_1(4d_1)/\eta_e\simeq4{,}2\times10^3$. Par l’analogie indiquée avec la conduite, la valeur est compatible avec un régime turbulent, près du seuil habituellement retenu pour une turbulence établie. La précision des données interdit une conclusion plus fine.

### 2.2 f. Profondeurs et coefficients

Le débit $\ell d_i v_i$ et la largeur étant constants, $d_i=d_1v_1/v_i$. On réutilise $C_{fi}=gd_i\sin\theta_i/v_i^2$ en repérant chaque point sur les **distances cumulées** du document 4.

| Point | Distance à la bouche | Pente | Profondeur | Coefficient |
|---|---:|---:|---:|---:|
| M2 | 3,0 km | 12,5° | 3,16 m | 0,12 |
| M3 | 5,5 km | 9,5° | 4,09 m | 0,20 |
| M4 | 8,0 km | 3,8° | 5,83 m | 0,24 |

### 2.2 g. Variation du nombre de Reynolds

Puisque $Re=4\rho vd/\eta_e$, une viscosité constante imposerait un Reynolds constant, alors que le coefficient de frottement augmente. Cette conséquence est incompatible avec la tendance hydraulique proposée. À M4, un refroidissement de 15 K donne 1165 °C, soit 1438 K. Avec environ 16 % de cristaux sur la figure 3, on trouve $\eta\simeq62$ Pa·s, $\eta_e\simeq113$ Pa·s et $Re_4\simeq2{,}2\times10^3$. Le Reynolds diminue dans le sens requis. À M4, le régime entièrement turbulent devient lui-même discutable.

> Utiliser la viscosité corrigée deux fois, en M1 et en M4. Le produit $vd$ est constant, si bien que la comparaison des Reynolds porte directement sur les viscosités.

### 2.3 a. Équation du refroidissement sous la croûte

La tranche de longueur $dx$ présente une surface libre $\ell\,dx$. La perte radiative vaut $-\sigma T_e^4\ell\,dx$. D’après 1.3 e, $\rho cD_V[T(x+dx)-T(x)]=-\sigma T_e^4\ell\,dx$. D’où $dT/dx=-\sigma T_e^4\ell/(\rho cD_V)$. L’unité du membre de droite est le kelvin par mètre.

### 2.3 b. Température à la mer

$T(x)=T_0-\sigma T_e^4\ell x/(\rho cD_V)$. Il faut employer $T_e=423$ K dans la quatrième puissance. Avec $\ell=5$ m et $D_V=100$ m³/s, le gradient vaut environ $-3{,}50\times10^{-5}$ K/m. En 15 km, la baisse n’est que de 0,52 K. La lave arrive donc vers **1179,5 °C**. Un toit solide froid présente un rayonnement beaucoup plus faible que la lave incandescente à nu et permet un transport sur de longues distances.

## 3. Confrontation aux observations

### 3.1. Température et couverture partielle

Sans croûte, 969 °C serait inférieur au solidus d’environ 1000 °C. Cela contredit l’observation d’une lave qui coule encore à la mer et au-delà. Une perte de 20 °C est comprise entre les deux prédictions extrêmes. On peut attribuer une fraction de la surface au liquide découvert et le reste aux plaques de croûte, puis additionner les puissances radiatives de ces deux surfaces à leurs températures respectives. Leur proportion peut varier le long de la coulée.

### 3.2. Limites

L’ouverture et la fermeture de fissures changent la surface chaude exposée. La croûte peut s’épaissir, se fragmenter ou être entraînée et refondue, comme l’indique le lexique. La cristallisation libère de la chaleur latente et modifie la viscosité. Des transferts de chaleur ont aussi lieu vers le substrat et par convection avec l’air. Enfin, largeur, profondeur et vitesse peuvent varier, tout comme l’émissivité et la température de surface. Une mesure de ces grandeurs le long des chenaux aiderait à tester séparément les hypothèses géométriques et thermiques.

## Références

[Sujet du concours](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/physiqueads_principal_bcpst_2019.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/physique-chimie-analyse_de_documents_scientifiques_pub_2.pdf)
