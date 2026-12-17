# Agro-Véto TB — Physique-chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Édition partielle. 50 questions traitées sur 53 : A1 à A21, B1 à B3, B7, B8, C1 à C11 et D1 à D13. Le sujet étudie l’ATP, quelques propriétés moléculaires, les échanges thermiques et le lancer du poids.

Identifier le système qui reçoit ou cède l’énergie. En thermodynamique chimique, garder le quotient de réaction sans dimension et distinguer l’état standard chimique de l’état standard biochimique apparent.

## A. Travail et puissance associés à l’ATP

### A1. Configuration du phosphore

> [!INDICATION]
> Répartir quinze électrons dans les sous-couches.

#### Solution

$1s^2\,2s^2\,2p^6\,3s^2\,3p^3$. La couche de plus grand nombre quantique principal est $n=3$. Avec cinq électrons de valence, dont trois dans une sous-couche p, P appartient à la troisième période et au groupe 15.

### A2. Lewis et VSEPR

> [!INDICATION]
> Compter les électrons de valence et les quatre directions de liaison autour de P.

#### Solution

Une forme mésomère porte un groupe P–OH, un P=O et deux P–O⁻. Chacun des oxygènes chargés a trois doublets libres, les deux autres en ont deux. Les 32 électrons de valence et la charge totale −2 sont ainsi comptabilisés. Quatre domaines de liaison entourent P, sans doublet libre sur cet atome. Le modèle AX₄ est tétraédrique, avec des angles proches de 109,5°.

![Figure 1 — Doublets et charges d’une forme mésomère de HPO₄²⁻](figures/a2-lewis-phosphate.svg)

### A3. Longueurs des liaisons

> [!INDICATION]
> Quels oxygènes sont équivalents quand on déplace le doublet π ?

#### Solution

La liaison P–OH est simple. Sur les trois oxygènes non protonés, la liaison $\pi$ et les charges sont délocalisées entre trois formes mésomères équivalentes. Ces trois liaisons ont un ordre moyen $4/3$ et des longueurs voisines, inférieures à celle de P–OH.

### A4. Prédominance acido-basique

> [!INDICATION]
> Placer les trois valeurs de pKa dans l’ordre croissant.

#### Solution

Les formes successives sont H₃PO₄, H₂PO₄⁻, HPO₄²⁻ et PO₄³⁻. Deux voisines sont en quantités égales au pKa qui les sépare. Le pH 7,4 se situe juste au-dessus de 7,2, d’où la prédominance de HPO₄²⁻, avec une fraction encore importante de H₂PO₄⁻.

![Figure 2 — Répartition des formes prédominantes en fonction du pH](figures/a4-predominance.svg)

### A5. Enthalpie libre standard chimique

> [!INDICATION]
> La constante fournie concerne la réaction qui libère un proton.

#### Solution

$\Delta_{\mathrm r}G^\circ_1=-RT\ln K^\circ_1=-8{,}31\times298\ln(2{,}20\,10^{-2})=+9{,}45\ \mathrm{kJ\,mol^{-1}}$.

### A6. Enthalpie libre hors équilibre

> [!INDICATION]
> Construire le quotient avec les activités et l’eau solvant.

#### Solution

$\Delta_{\mathrm r}G_1=\Delta_{\mathrm r}G^\circ_1+RT\ln Q_r$, avec $Q_r=a_{\rm ADP}a_{\rm HPO_4^{2-}}a_{\rm H^+}/a_{\rm ATP}$. L’eau solvant a une activité voisine de 1. Pour chaque soluté idéal dilué, $a_i=[i]/c^\circ$, ce qui rend le quotient sans dimension.

### A7. État standard apparent

> [!INDICATION]
> Remplacer l’activité du proton par sa valeur à pH 7.

#### Solution

La concentration standard est $c^\circ=1\ \mathrm{mol\,L^{-1}}$. Quand toutes les activités de solutés valent 1 sauf $a_{\rm H^+}=10^{-7}$, $\Delta_{\mathrm r}G^{\circ\prime}_1=\Delta_{\mathrm r}G^\circ_1+RT\ln(10^{-7})\simeq-30{,}5\ \mathrm{kJ\,mol^{-1}}$.

### A8. Premier principe

> [!INDICATION]
> Compter positivement tout travail ou transfert thermique reçu.

#### Solution

En négligeant les variations d’énergie cinétique et potentielle, $\Delta U=Q+W_P+W^\prime$.

### A9. Variation d’enthalpie

> [!INDICATION]
> Le travail de pression compense le terme ajouté à l’énergie interne.

#### Solution

À pression constante $P=P_{\rm ext}$, $W_P=-P\Delta V$. Puisque $H=U+PV$, $\Delta H=\Delta U+P\Delta V=Q+W^\prime$.

### A10. Bilan d’entropie

> [!INDICATION]
> Écrire entropie échangée et entropie créée séparément.

#### Solution

Pour une source à la température constante $T$, $\Delta S=Q/T+S_c$ avec $S_c\ge0$. Donc $Q=T(\Delta S-S_c)$.

### A11. Enthalpie libre

> [!INDICATION]
> Prendre la variation de $G$ en maintenant la température fixe.

#### Solution

$G=H-TS$. Si $T$ reste constante, $\Delta G=\Delta H-T\Delta S$.

### A12. Énergie utilisable

> [!INDICATION]
> Substituer les résultats de A9 et A10 dans A11.

#### Solution

$\Delta G=Q+W^\prime-T\Delta S=W^\prime-TS_c$.

### A13. Travail récupérable

> [!INDICATION]
> Passer du travail reçu au travail fourni au milieu extérieur.

#### Solution

$W_{\rm récup}=-W^\prime=-\Delta G-TS_c\le-\Delta G$. Le maximum $W_{\max}=-\Delta G$ est atteint à la limite réversible $S_c=0$.

### A14. Variation avec l’avancement

> [!INDICATION]
> Quels termes différentiels subsistent à température et pression fixées ?

#### Solution

Les termes en $\mathrm dT$ et $\mathrm dP$ sont nuls. Il reste $\mathrm dG=(\partial G/\partial\xi)_{T,P}\,\mathrm d\xi=\Delta_{\mathrm r}G^{\circ\prime}_1\,\mathrm d\xi$ dans les conditions standard apparentes maintenues. Le coefficient est alors constant.

### A15. Valeur par gramme

> [!INDICATION]
> Diviser l’énergie molaire par la masse molaire.

#### Solution

Pour un gramme, $W_{\max}=30\,460/507\simeq60{,}1\ \mathrm J$, soit $14{,}3\ \mathrm{cal}$. La valeur absolue de 15 calories par gramme dans le document 1 est cohérente au degré de précision indiqué.

### A16. Phosphate disponible

> [!INDICATION]
> À ce pH, deux des quatre formes dominent le bilan de matière.

#### Solution

À pH 7,4, $[\mathrm{HPO_4^{2-}}]/[\mathrm{H_2PO_4^-}]=10^{7{,}4-7{,}2}=1{,}58$. En négligeant les formes extrêmes, $[\mathrm{HPO_4^{2-}}]=0{,}020/(1+10^{-0{,}2})=1{,}23\,10^{-2}\ \mathrm{mol\,L^{-1}}$.

### A17. Conditions physiologiques

> [!INDICATION]
> Repartir de A6 avec le pH et les concentrations fournis.

#### Solution

Avec les concentrations en mol/L rapportées à $c^\circ$, $Q_r=(9{,}4\,10^{-4})(1{,}226\,10^{-2})10^{-7{,}4}/(8{,}1\,10^{-3})\simeq5{,}67\,10^{-11}$. On obtient $\Delta_{\mathrm r}G_{\rm physio}\simeq-49{,}0\ \mathrm{kJ\,mol^{-1}}$. La borne de travail libéré par gramme atteint $49\,000/507\simeq96{,}6\ \mathrm{J\,g^{-1}}$. Les proportions cellulaires des réactifs et produits rendent ici l’hydrolyse plus favorable que dans l’état standard apparent.

### A18. Masse quotidienne équivalente

> [!INDICATION]
> Reprendre la valeur du document imposée pour la suite.

#### Solution

À $15\ \mathrm{cal\,g^{-1}}$, $2{,}5\,10^6\ \mathrm{cal}$ correspondent à $1{,}67\,10^5\ \mathrm g$, soit environ 170 kg d’ATP hydrolysé cumulé par jour dans ce modèle. Cet ordre de grandeur dépasse largement le stock présent simultanément et impose un recyclage rapide.

### A19. Renouvellement du stock

> [!INDICATION]
> Comparer le stock disponible au débit d’hydrolyse moyen.

#### Solution

Le stock de 50 g doit être renouvelé environ $1{,}67\,10^5/50=3{,}3\,10^3$ fois par jour. Pour un débit moyen constant, le temps correspondant est $86400/(3{,}3\,10^3)\simeq26\ \mathrm s$.

### A20. Puissance de la filière phosphocréatine

> [!INDICATION]
> Une mole de phosphocréatine peut régénérer combien de moles d’ATP ?

#### Solution

La réaction (2) donne une mole d’ATP par mole de PCr. Avec $100/211=0{,}474\ \mathrm{mol}$, la masse correspondante d’ATP est $0{,}474\times507\simeq240\ \mathrm g$. Sur dix secondes, la puissance énergétique moyenne vaut $240\times15\times4{,}19/10\simeq1{,}5\ \mathrm{kW}$. La puissance mécanique effectivement délivrée dépend du rendement.

### A21. Cinétique de régénération

> [!INDICATION]
> Calculer la fraction de créatine restant à convertir après deux minutes.

#### Solution

La concentration de créatine encore disponible pour régénérer le stock vérifie $[\mathrm{Cr}](t)=[\mathrm{Cr}]_0e^{-kt}$. Après 120 s, il en reste 10 %, donc $k=\ln(10)/120=1{,}92\,10^{-2}\ \mathrm{s^{-1}}$ et $t_{1/2}=\ln 2/k\simeq36\ \mathrm s$.

## B. Structures, fonctions et stéréochimie

### B1. Trichlorure d’aluminium

> [!INDICATION]
> Compter les doublets autour de l’atome central.

#### Solution

Pour la molécule monomère, Al forme trois liaisons simples Al–Cl et ne porte aucun doublet libre. Chaque Cl possède trois doublets libres. On compte $3+3\times7=24$ électrons de valence. Al est entouré de six électrons et sa géométrie $AX_3$ est trigonale plane, aux angles voisins de $120^\circ$.

### B2. Estérification

> [!INDICATION]
> Isoler le groupe acide et identifier la fonction obtenue.

#### Solution

Le passage d’un acide carboxylique à son ester méthylique est une estérification de Fischer. Dans le mécanisme acido-catalysé, la protonation du carbonyle augmente son électrophilie. Le doublet de l’oxygène de l’alcool attaque le carbone du carbonyle et le doublet $\pi$ va sur O. Des transferts de proton transforment un groupe hydroxyle en groupe partant eau. La reformation de C=O s’accompagne de son départ, puis une déprotonation régénère le catalyseur.

### B3. Tautomérie

> [!INDICATION]
> Repérer un hydrogène sur le carbone voisin du carbonyle de la cétone.

#### Solution

En notant Ar le noyau aromatique portant les autres substituants de C, $\mathrm{Ar{-}CO{-}CH_3 \rightleftharpoons Ar{-}C(OH){=}CH_2}$. La forme énolique résulte d’une redistribution d’un proton et de la liaison double. Les deux formes ont la même formule brute.

### B7. Spectre infrarouge

> [!INDICATION]
> Suivre les deux carbonyles conjugués de F.

#### Solution

Le passage à G fait disparaître les bandes intenses des carbonyles de l’ester conjugué ($1715$–$1730\ \mathrm{cm^{-1}}$) et de la cétone conjuguée ($1665$–$1685\ \mathrm{cm^{-1}}$). La large bande O–H dans la région $3200$–$3650\ \mathrm{cm^{-1}}$ est compatible avec les fonctions alcool. F possédait déjà un OH phénolique : la seule présence de cette bande ne permettrait pas de conclure.

### B8. Stéréoisomères

> [!INDICATION]
> Identifier le carbone portant quatre substituants différents.

#### Solution

Le carbone secondaire portant OH est stéréogène. Ses quatre substituants sont OH, CH₂–NH–tert-butyle, le noyau aromatique substitué et H, classés dans cet ordre par les règles CIP. Les deux configurations R et S sont énantiomères. En milieu achiral et sans résolution, les deux faces du précurseur plan sont équivalentes et donnent un mélange racémique, 50 % de chaque énantiomère.

![Figure 3 — Les deux configurations du carbone portant le groupe OH](figures/b8-enantiomeres.svg)

## C. Bilan thermique du cycliste

### C1. Premier principe élémentaire

> [!INDICATION]
> Distinguer fonction d’état et grandeurs échangées.

#### Solution

Pour un système fermé au repos macroscopique, $\mathrm dU=\delta Q+\delta W$. $\mathrm dU$ désigne la variation élémentaire d’énergie interne et $\delta Q,\delta W$ les transferts thermique et mécanique reçus du milieu extérieur.

### C2. Apport thermique musculaire

> [!INDICATION]
> La puissance mécanique fournie est algébriquement négative pour le système.

#### Solution

Pour $P<0$, le transfert thermique reçu du muscle pendant $\mathrm dt$ est $\delta Q_m=(3/4)|P|\,\mathrm dt=-(3/4)P\,\mathrm dt>0$.

### C3. Équation différentielle

> [!INDICATION]
> Additionner l’apport musculaire et l’échange de Newton.

#### Solution

$C\,\mathrm d\theta=[-(3/4)P+hS(\theta_0-\theta)]\,\mathrm dt$. Par conséquent $\mathrm d\theta/\mathrm dt+(hS/C)\theta=(hS/C)\theta_0-3P/(4C)$, ce qui donne les coefficients $a=hS/C$ et $b=(hS\theta_0-3P/4)/C$.

### C4. Temps caractéristique

> [!INDICATION]
> L’exponentielle transitoire est proportionnelle à $e^{-at}$.

#### Solution

$\tau=1/a=C/(hS)=300\,000/(11\times0{,}7)\simeq3{,}90\,10^4\ \mathrm s=10{,}8\ \mathrm h$. Il faut convertir la capacité thermique fournie en kJ/K en J/K.

### C5. Température finale du modèle

> [!INDICATION]
> La dérivée s’annule à l’état stationnaire.

#### Solution

$\theta_\infty=b/a=\theta_0-3P/(4hS)=20+300/7{,}7\simeq59\ ^\circ\mathrm C$.

### C6. Limites du modèle

> [!INDICATION]
> Quelle perte thermique supplémentaire devient importante pendant l’effort ?

#### Solution

Une température finale voisine de 59 °C ne représente pas un fonctionnement physiologique. Le modèle imite uniquement les échanges secs et omet le refroidissement par évaporation de la sueur.

### C7. Énergie de vaporisation

> [!INDICATION]
> Comparer les enthalpies dans les deux états à la même température.

#### Solution

La vaporisation est endothermique. Le liquide reçoit de l’énergie pour passer en phase gazeuse et son enthalpie de vaporisation est positive.

### C8. Changement inverse

> [!INDICATION]
> Nommer le passage de la phase gazeuse à la phase liquide.

#### Solution

Ce changement d’état est la liquéfaction.

### C9. Nouveau bilan

> [!INDICATION]
> Compter négativement l’énergie prélevée à la peau par l’évaporation.

#### Solution

Pour un débit massique évaporé $D_m$, le bilan devient $C\,\mathrm d\theta/\mathrm dt=-(3/4)P+hS(\theta_0-\theta)-D_m\Delta_{\rm vap}h$. Au régime stationnaire le membre de gauche est nul, et l’absence d’accumulation de sueur permet d’identifier le débit produit au débit évaporé.

### C10. Débit massique

> [!INDICATION]
> La puissance latente compense la chaleur qui subsiste après l’échange sec.

#### Solution

$D_m=[-3P/4-hS(\theta_c-\theta_0)]/\Delta_{\rm vap}h=[300-7{,}7(37-20)]/(2{,}450\,10^6)\simeq6{,}90\,10^{-5}\ \mathrm{kg\,s^{-1}}$, soit $0{,}248\ \mathrm{kg\,h^{-1}}$.

### C11. Volume de sueur

> [!INDICATION]
> Un débit ne fixe un volume qu’une fois la durée précisée.

#### Solution

Pour une durée $\Delta t$, $V=D_m\Delta t/\rho$. En une heure, avec $\rho=10^3\ \mathrm{kg\,m^{-3}}$, on trouve $V\simeq2{,}48\,10^{-4}\ \mathrm{m^3}=0{,}248\ \mathrm L$. L’évaporation d’environ un quart de litre par heure suffit à évacuer les 169 W restants dans ce modèle.

## D. Mécanique du lancer du poids

### D1. Mouvement horizontal

> [!INDICATION]
> Projeter la deuxième loi de Newton dans le référentiel terrestre supposé galiléen.

#### Solution

L’unique force après le lâcher est $-mg\vec e_y$. Sa composante horizontale est nulle. Ainsi $\ddot x=0$, $v_x=v_0\cos\alpha$ est constante et le mouvement projeté sur Ox est rectiligne uniforme.

### D2. Instant du sommet

> [!INDICATION]
> Au sommet, seule la composante verticale de la vitesse s’annule.

#### Solution

$\ddot y=-g$ donne $v_y=v_0\sin\alpha-gt$. Au sommet $v_y(T_S)=0$, d’où $T_S=v_0\sin\alpha/g$.

### D3. Abscisse du sommet

> [!INDICATION]
> Évaluer la loi horaire horizontale à cet instant.

#### Solution

$x(t)=v_0t\cos\alpha$ car $x(0)=0$. Ainsi $x_S=v_0^2\sin\alpha\cos\alpha/g$.

### D4. Théorème de l’énergie mécanique

> [!INDICATION]
> Séparer les forces conservatives des autres.

#### Solution

Dans un référentiel galiléen, $\Delta E_m=\Delta(E_c+E_p)$ est égale à la somme des travaux des forces non conservatives. Ici le poids est conservatif et la résistance de l’air est négligée, donc $E_m$ est constante.

### D5. Énergie initiale

> [!INDICATION]
> Prendre le sol comme référence d’énergie potentielle.

#### Solution

$E_m(0)=\tfrac12mv_0^2+mgH$ pour un départ à l’altitude $H$.

### D6. Altitude du sommet

> [!INDICATION]
> Conserver l’énergie entre le départ et le sommet en gardant la vitesse horizontale.

#### Solution

$\tfrac12mv_0^2+mgH=\tfrac12m(v_0\cos\alpha)^2+mgy_S$. On trouve $y_S=H+v_0^2\sin^2\alpha/(2g)$.

### D7. Valeurs à trente degrés

> [!INDICATION]
> Utiliser le modèle numérique du sujet, qui prend $g=10$ en unités SI.

#### Solution

Avec $v_0=10\ \mathrm{m\,s^{-1}}$, $\sin30^\circ=1/2$, $\cos30^\circ=\sqrt3/2$ et $H=2{,}0\ \mathrm m$, $T_S=0{,}50\ \mathrm s$, $x_S=4{,}33\ \mathrm m$ et $y_S=3{,}25\ \mathrm m$.

### D8. Trajectoire

> [!INDICATION]
> Éliminer le temps entre les deux lois horaires.

#### Solution

La verticale vérifie $y(t)=H+v_0t\sin\alpha-gt^2/2$. Pour $\cos\alpha\ne0$, poser $t=x/(v_0\cos\alpha)$ donne $y(x)=H+x\tan\alpha-gx^2/(2v_0^2\cos^2\alpha)$. Le lancer strictement vertical a $x=0$ à tout instant.

### D9. Équation du point de chute

> [!INDICATION]
> Imposer la valeur de $A$ demandée après avoir posé $y=0$.

#### Solution

En multipliant par $-\cos^2\alpha$, on obtient $\frac{g}{2v_0^2}x_C^2-(\sin\alpha\cos\alpha)x_C-H\cos^2\alpha=0$. Ainsi $A=g/(2v_0^2)$, $B=-\sin\alpha\cos\alpha$, $C=-H\cos^2\alpha$.

### D10. Dimension du paramètre

> [!INDICATION]
> Le produit $aH$ doit être sans dimension.

#### Solution

$[2g/v_0^2]=(L/T^2)/(L^2/T^2)=L^{-1}$. L’addition dans $1+aH$ est donc homogène.

### D11. Portée maximale

> [!INDICATION]
> Diviser le numérateur et le dénominateur de (1) par le carré du cosinus.

#### Solution

En posant $u=\tan\alpha_m=1/\sqrt{1+aH}$, $x_{Cm}=2Hu/(1-u^2)$. Or $1-u^2=aH/(1+aH)$. Il vient $x_{Cm}=2\sqrt{1+aH}/a=(v_0/g)\sqrt{v_0^2+2gH}$.

### D12. Influence de la taille

> [!INDICATION]
> Identifier la grandeur géométrique réellement présente dans la formule.

#### Solution

À vitesse identique, la portée optimale croît avec la hauteur de lâcher $H$. Elle varie comme $\sqrt{v_0^2+2gH}$. Le gain marginal $\mathrm dx_{Cm}/\mathrm dH=v_0/\sqrt{v_0^2+2gH}$ décroît avec $H$. Une athlète plus grande peut, toutes choses égales par ailleurs, lâcher le poids plus haut.

### D13. Application numérique

> [!INDICATION]
> Déduire d’abord la tangente de l’angle, puis l’angle en degrés.

#### Solution

$x_{Cm}=(10/10)\sqrt{100+40}=11{,}8\ \mathrm m$. De $\tan^2\alpha_m=1/(1+0{,}4)$ et $0\le\alpha_m\le\pi/2$, on déduit $\alpha_m=\arctan(1/\sqrt{1{,}4})\simeq40{,}2^\circ$. Pour les données imposées, la portée calculée est inférieure aux 22,63 m cités dans le sujet.
