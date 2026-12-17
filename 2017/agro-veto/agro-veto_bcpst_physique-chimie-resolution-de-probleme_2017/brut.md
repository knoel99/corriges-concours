# Agro-Véto BCPST — Physique-chimie, résolution de problème 2017 · Corrigé brut

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction (tour 1) | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

*Bioénergétique de la Chouette Harfang* · A–0317. Les cinq parties sont traitées avec les unités et les hypothèses du sujet.

## 1. Conduction thermique

### 1.1 — Loi de Fourier

$\vec j=-\lambda\,\mathrm{grad}\,T$. La densité de flux thermique $\vec j$ se mesure en W·m⁻², la température $T$ en K, son gradient en K·m⁻¹, la conductivité $\lambda$ en W·m⁻¹·K⁻¹. Le signe indique un transfert dans le sens des températures décroissantes.

### 1.2 — Bilan local et diffusion

La différence des puissances entrante et sortante est $S[j(x)-j(x+\mathrm dx)]$. Elle vaut $\rho c S\,\mathrm dx\,\partial_tT$. Ainsi $\rho c\partial_tT=-\partial_xj$. Pour des propriétés homogènes et constantes, $\partial_tT=D\partial_x^2T$, où $D=\lambda/(\rho c)$.

### 1.3 — Dimension de la diffusivité

$[D]=\mathrm{m^2\,s^{-1}}$. Le rapport entre une longueur au carré et $D$ est un temps caractéristique.

### 1.4 — Sens du transfert

Le transfert d’énergie a lieu du bord $x=0$ au bord $x=\ell$, suivant $+\vec e_x$, puisque $T_1>T_2$.

### 1.5 — Profil permanent

$T''=0$, donc $T=ax+b$. Les deux conditions donnent $T(x)=T_1+(T_2-T_1)x/\ell$. Le gradient est négatif sur tout le solide.

### 1.6 — Résistance et conductance planes

$\Phi=jS=\lambda S(T_1-T_2)/\ell$. La résistance vaut $R_{th}=(T_1-T_2)/\Phi=\ell/(\lambda S)$ en K·W⁻¹. La conductance $G_{th}=1/R_{th}=\lambda S/\ell$ se mesure en W·K⁻¹.

### 1.7 — Champ radial

La coquille homogène et les températures uniformes sur chaque bord sont invariantes par toute rotation autour de O. La température dépend seulement de $r$, et $\vec j=-\lambda T'(r)\vec e_r$ est radial, dirigé vers l’extérieur du corps chaud.

### 1.8 — Puissance traversant une sphère

L’intégrale du flux sortant vaut $\Phi(r)=\iint\vec j\cdot\mathrm d\vec S=-4\pi\lambda r^2T'(r)$.

### 1.9 — Conservation de la puissance

Ni production interne ni stockage en régime permanent. La puissance entrante par la petite sphère égale la puissance sortante par la grande. Ainsi $\Phi$ est indépendant de $r$ alors que $j_r=\Phi/(4\pi r^2)$ diminue.

### 1.10 — Résistance du plumage sphérique

$T_i-T_e=\Phi[1/R-1/(R+e)]/(4\pi\lambda)$. Ainsi $R_{th}=e/[4\pi\lambda R(R+e)]$ et $G_{th}=4\pi\lambda R(R+e)/e$. Le coefficient demandé vaut $\alpha=4\pi$.

![Figure 1 — Conduction à travers le plumage sphérique](figures/coque.svg)

### 1.11 — Couche mince

Pour $e\ll R$, $R(R+e)\simeq R^2$ et $S=4\pi R^2$. D’où $G_{th}\simeq\lambda S/e$, expression de la couche plane.

## 2. Taille et résistance au froid

### 2.1 — Comparer les coûts par unité de masse

$P_{perdue}/m=G_m(T_i-T_e)$. À écart de température donné, $G_m$ mesure la puissance que chaque kilogramme doit fournir pour maintenir la température corporelle. Une petite valeur facilite la vie dans le froid.

### 2.2 — Expression de la conductance massique

Avec $m=4\pi\rho R^3/3$, on obtient $G_m=3\lambda(R+e)/(\rho eR^2)$. Dans la limite $e\ll R$, $G_m\simeq3\lambda/(\rho eR)$.

### 2.3 — Rayons des deux oiseaux

$R=[3m/(4\pi\rho)]^{1/3}$ donne $R_1=7,8$ cm et $R_2=1,3$ cm. Le rapport des rayons vaut environ 5,85.

### 2.4 — Rapport des conductances

Avec l’expression exacte, $x=(R_1+e)R_2^2/[(R_2+e)R_1^2]\simeq0,11$. L’hypothèse de couche mince serait médiocre pour l’oiseau de 10 g.

### 2.5 — Exposant allométrique

À formes semblables et masse volumique constante, $S\propto R^2$, $m\propto R^3$, soit $S\propto m^{2/3}$. Le coefficient empirique dépend de la géométrie et des unités choisies.

### 2.6 — Taille et résistance au froid

À plumage identique, la conductance massique décroît avec le rayon. Le grand oiseau doit donc produire moins de chaleur par kilogramme pour une même température ambiante. Cette tendance favorise les grands oiseaux par grand froid.

### 2.7 — Masse et densité du plumage

Entre 10 et 500 g, le nombre de plumes passe de 1 418 à 2 868 mais leur densité surfacique chute de 31 à 4,6 cm⁻². La fraction massique du plumage varie modestement, de 62 à 53 mg/g. Sa masse par unité de surface augmente de 13 à 42 mg/cm². À masse volumique apparente comparable, $m_p/S\simeq\rho_p e$, donc l’épaisseur moyenne augmente approximativement d’un facteur 3,2. Les données suggèrent des plumes plus grandes et un plumage plus isolant, qui renforce l’avantage dû à la taille. L’épaisseur n’a pas été mesurée directement.

## 3. Consommation de dioxygène

### 3.1 — Ajustement affine

On choisit $a,b$ pour minimiser $\sum_i[V_i-(a+bT_i)]^2$. Pour discuter le modèle, on examine les écarts résiduels et leur structure par rapport à la dispersion des mesures.

### 3.2 — Débit massique de dioxygène

À 2,5 °C, la droite donne $0,431-0,012\times2,5=0,401$ cm³·g⁻¹·h⁻¹, soit $0,401/3600=1,11\times10^{-4}$ L·kg⁻¹·s⁻¹.

### 3.3 — Oxydation du glucose

$\mathrm{C_6H_{12}O_6(s)+6O_2(g)\to6CO_2(g)+6H_2O(l)}$. Les trois coefficients valent 6.

### 3.4 — Enthalpie standard

$\Delta_r H^\circ=6(-393,52)+6(-285,10)-(-1273,3)=-2798,4$ kJ par mole de glucose. L’enthalpie de formation du dioxygène gazeux est nulle dans son état standard.

### 3.5 — Chaleur produite par mole de dioxygène

La chaleur libérée à pression constante a pour valeur positive $2798,4/6=466,4$ kJ par mole de dioxygène.

### 3.6 — Volume molaire

$V_m=RT/p=8,314\times275,65/10^5=2,292\times10^{-2}$ m³·mol⁻¹, soit 22,92 L·mol⁻¹.

### 3.7 — Énergie par litre de dioxygène

$466,4/22,92=20,35$ kJ par litre de dioxygène.

### 3.8 — Comparer l’équivalent énergétique

L’écart à 20,1 kJ/L est d’environ 1,2 %. Un animal oxyde un mélange de glucides, lipides et protéines, qui ne libèrent pas exactement la même énergie par litre de dioxygène. Les conditions de référence du volume gazeux comptent également.

### 3.9 — Puissance métabolique massique

$P/m=20,1\times10^3\times0,401/3600=2,24$ W·kg⁻¹.

### 3.10 — Conductance du harfang

$G_m=(P/m)/(41,0-2,5)=0,0582$ W·kg⁻¹·K⁻¹, en supposant les pertes entièrement attribuables au plumage.

### 3.11 — Référence interspécifique

$G_m=10^{1,283-0,536\log_{10}(2026)}\simeq0,324$ J·h⁻¹·g⁻¹·K⁻¹. En multipliant par $1000/3600$, on obtient $0,0900$ W·kg⁻¹·K⁻¹.

### 3.12 — Comparer des oiseaux de milieu froid

Rapporté à la valeur interspécifique, l’écart est $(0,0900-0,0582)/0,0900\simeq35\,\%$. Le harfang perd moins de chaleur par kilogramme qu’un oiseau moyen de sa masse. La conductance du manchot Adélie, 0,0476 W·kg⁻¹·K⁻¹, est encore d’environ 18 % inférieure à celle du harfang. Les deux résultats concordent avec une bonne isolation en climat froid.

## 4. Dépense énergétique due au vol

### 4.1 — Référentiel du corps

Le corps est en translation rectiligne uniforme sans rotation relativement au sol supposé galiléen. Le référentiel lié au corps est donc lui aussi galiléen dans ce modèle.

### 4.2 — Viscosité cinématique

La viscosité cinématique $\nu=\eta/\rho_a$ se mesure en m²·s⁻¹.

### 4.3 — Nombre de Reynolds

$d=2\sqrt{S/\pi}=0,129$ m, puis $Re=vd/\nu\simeq1,9\times10^5$. L’inertie domine à l’échelle du corps. Un sillage instationnaire est plausible, sans que ce seul nombre détermine le régime en tout point.

### 4.4 — Traînée et énergie mécanique

La force est opposée à la vitesse. Sur tout trajet effectué dans l’air immobile, élément de chemin $\mathrm ds>0$, elle fournit un travail $-\tfrac12 C_x\rho_a S v^2\,\mathrm ds$. Un aller-retour donne un travail négatif, ce qui exclut une force conservative.

### 4.5 — Travail sur une heure

La force a pour norme $0,5\times0,10\times1,5\times0,013\times15^2=0,219$ N. Le travail sur 54 km vaut $-11,8$ kJ, donc $|W|=11,8$ kJ.

### 4.6 — Travail mécanique du vol

$E=18\times3600=64,8$ kJ. Le terme précédent ne représentait que le corps. Produire la portance en communiquant de la quantité de mouvement à l’air et déplacer les ailes entraîne aussi une dépense.

### 4.7 — Budget énergétique de la chasse

La puissance chimique en vol est $18/0,23\simeq78$ W, dont environ 60 W deviennent chaleur. À −40 °C et sans vent, $V_0=0,911$ L·kg⁻¹·h⁻¹, soit environ 10 W pour un harfang de 2 kg. Le vol consomme ainsi près de huit fois la puissance de repos. La chaleur produite dépasse les pertes ordinaires, d’où un besoin de dissipation. Les longues périodes d’affût et les déplacements brefs économisent de la nourriture en hiver, tandis que l’extension des ailes peut faciliter les pertes de chaleur pendant les périodes chaudes.

## 5. Effet du vent

### 5.1 — Tester une loi de puissance

À température fixée, tracer $\ln(V_v-V_0)$ en fonction de $\ln v$ pour plusieurs vitesses positives. Une droite de pente $\beta$ et d’ordonnée à l’origine $\ln A$ est attendue. Des températures différentes doivent donner des pentes compatibles, avec éventuellement des ordonnées à l’origine différentes. Examiner les résidus.

### 5.2 — Exposant issu des mesures

À 0 °C, les surplus sont 0,260 et 0,337. Ainsi $\beta=\ln(0,337/0,260)/\ln(7,47/4,47)=0,505$. Les mesures soutiennent un exposant voisin de 1/2. Deux vitesses suffisent à l’estimer, pas à éprouver seules la forme de la loi.

### 5.3 — Temps de diffusion thermique

Un transfert diffusif sur $\delta_T$ prend un temps de l’ordre de $\tau_d\sim\delta_T^2/D$.

### 5.4 — Temps de parcours

Le temps d’advection vaut $\tau_a\sim x/v$.

### 5.5 — Épaisseur de couche limite

En égalant les temps caractéristiques, $\delta_T\sim\sqrt{Dx/v}$. La couche croît avec $x$ et s’amincit lorsque le vent augmente.

### 5.6 — Flux élémentaire sortant

Le profil supposé linéaire donne $j_z=\lambda_a(T_S-T_a)/\delta_T$. Avec l’estimation de 5.5, $\mathrm d\Phi\simeq\lambda_a(T_S-T_a)\sqrt{v/(Dx)}\,\mathrm dS$, orienté de la paroi vers l’air.

### 5.7 — Intégration sur la plaque

$\Phi\simeq\lambda_a a(T_S-T_a)\sqrt{v/D}\int_0^L x^{-1/2}\,\mathrm dx=2\lambda_a a(T_S-T_a)\sqrt{L/D}\,v^{1/2}$. La singularité locale est intégrable. On retrouve $b=1/2$, proche du résultat expérimental de 5.2.

### 5.8 — Comparer les deux estimations d’épaisseur

La formule précise se réécrit $\delta_T=4,92(\nu/D)^{1/6}\sqrt{Dx/v}$. Elle a la même dépendance $v^{-1/2}$. Avec les données à 20 °C, le rapport à $\sqrt{Dx/v}$ est $4,92(13/20)^{1/6}\simeq4,58$. L’estimation dimensionnelle détermine la dépendance sans fixer le coefficient associé à la définition de l’épaisseur à 99 %.
