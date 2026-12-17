# Agro-Véto TB — Physique-chimie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Les 56 questions des parties A à E sont traitées. Le bilan de matière utilise la masse molaire déduite de la formule brute, conformément à la remarque du jury.

## A. Acides gras du colza

### A1. Indices d’insaturation

> [!INDICATION]
> Inclure la liaison double du carboxyle dans le décompte.

#### Solution

Pour ces composés, $I=(2C+2-H)/2$. On trouve 2 pour l’oléique, 3 pour le linoléique et 1 pour le stéarique. Le carbonyle contribue pour 1 dans chacun.

### A2. Signal RMN

> [!INDICATION]
> Déterminer quels hydrogènes rendent compte du triplet.

#### Solution

À 5,3 ppm, l’intégration 2 correspond aux deux protons vinyliques. Le triplet apparent et son couplage de 7 Hz s’expliquent par des voisins méthyléniques. On ne mesure pas ici le couplage entre les deux protons portés par la double liaison qui départagerait les configurations.

### A3. Spectre infrarouge

> [!INDICATION]
> Comparer les bandes de déformation aux deux intervalles tabulés.

#### Solution

La bande vers 720 cm⁻¹ et l’absence du signal fort attendu à 960–970 cm⁻¹ soutiennent, avec les données fournies, la configuration $Z$.

### A4. Acide oléique

> [!INDICATION]
> Numéroter les 18 carbones à partir du carboxyle et placer les deux chaînes carbonées du même côté.

#### Solution

Acide $(9Z)$-octadéc-9-énoïque, $\mathrm{HOOC(CH_2)_7CH{=}CH(CH_2)_7CH_3}$. La première structure de la figure représente les deux fragments carbonés du même côté de C9=C10.

![Formules topologiques des trois acides gras.](figures/a4-acides-gras.svg)

### A5. Deux autres structures

> [!INDICATION]
> Convertir les positions ω en positions comptées depuis le carboxyle.

#### Solution

Le linoléique est l’acide $(9Z,12Z)$-octadéca-9,12-diénoïque. Sa formule condensée est

$$\mathrm{HOOC(CH_2)_7CH{=}CHCH_2CH{=}CH(CH_2)_4CH_3}.$$

Le stéarique est $\mathrm{HOOC(CH_2)_{16}CH_3}$. Les structures correspondantes figurent sous A4.

### A6. Fusion

> [!INDICATION]
> Comparer la régularité des chaînes dans le cristal.

#### Solution

Les températures décroissent de 69 °C (stéarique) à 13 °C (oléique), puis −9 °C (linoléique). Les doubles liaisons cis introduisent des coudes. L’empilement compact du solide et les interactions de dispersion entre chaînes deviennent moins favorables.

### A7. Solubilité (Q7 du sujet)

> [!INDICATION]
> Examiner simultanément le carboxyle et la longueur de la partie hydrocarbonée.

#### Solution

Les trois acides, dominés par leur longue chaîne hydrophobe, sont très peu solubles dans l’eau. Le méthanol forme des liaisons hydrogène avec leur tête acide et son groupe méthyle permet des interactions de dispersion avec la chaîne. Le tableau indique une solubilité totale dans ce solvant.

## B. Thermochimie de la transestérification

### B1. Enthalpie

> [!INDICATION]
> Additionner les enthalpies de formation avec les nombres stœchiométriques signés.

#### Solution

$\Delta_rH^\circ=-688{,}52+3(-734{,}50)-[-2129{,}07+3(-239{,}10)]=-45{,}65$ kJ/mol. La réaction est exothermique.

### B2. Entropie

> [!INDICATION]
> Appliquer la même somme algébrique aux entropies molaires.

#### Solution

$\Delta_rS^\circ=204{,}47+3(830{,}04)-2405{,}81-3(127{,}24)=-92{,}94$ J/(mol·K).

### B3. Enthalpie libre et constante

> [!INDICATION]
> Mettre $T\Delta_rS^\circ$ dans la même unité que $\Delta_rH^\circ$.

#### Solution

La grandeur reliée à $K^\circ$ est l’enthalpie libre standard. $\Delta_rG^\circ=\Delta_rH^\circ-T\Delta_rS^\circ=-17{,}95$ kJ/mol, et $K^\circ=\exp[-\Delta_rG^\circ/(RT)]\simeq1{,}41\times10^3$ à 298 K.

### B4. Loi d’action de masse

> [!INDICATION]
> Former le quotient avec les puissances de chaque coefficient.

#### Solution

En notant $g,e,t,m$ le glycérol, l’ester, le triglycéride et le méthanol, $K^\circ=a_ga_e^3/(a_ta_m^3)$ à l’équilibre. Dans le liquide idéal, $a_i=n_i/n_{\rm tot}$. Les facteurs $n_{\rm tot}$ se compensent et $K^\circ=n_gn_e^3/(n_tn_m^3)$.

### B5. Taux d’avancement

> [!INDICATION]
> Écrire les quatre quantités à l’équilibre pour les proportions stœchiométriques.

#### Solution

Dans l’ordre $t,m,g,e$, elles valent $n_0(1-\alpha),3n_0(1-\alpha),n_0\alpha,3n_0\alpha$. Ainsi $K^\circ=[\alpha/(1-\alpha)]^4$, soit $C=1$ et $p=4$.

### B6. Fraction transformée

> [!INDICATION]
> Extraire la racine quatrième positive.

#### Solution

$\alpha=K^{\circ\,1/4}/(1+K^{\circ\,1/4})\simeq0{,}860$. L’équilibre favorise les produits, avec environ 14 % du triglycéride initial encore présent.

### B7. Effet de la température

> [!INDICATION]
> Déterminer le signe de la dérivée de $\ln K^\circ$.

#### Solution

La loi de Van ’t Hoff donne $\mathrm d\ln K^\circ/\mathrm dT=\Delta_rH^\circ/(RT^2)<0$. Une température plus basse favorise thermodynamiquement le sens direct.

### B8. Température de travail

> [!INDICATION]
> Distinguer vitesse et position de l’équilibre.

#### Solution

Le chauffage accélère la réaction et raccourcit le temps nécessaire pour s’approcher de l’équilibre. Le choix du sujet traduit un compromis entre vitesse et conversion d’équilibre.

### B9. Excès de réactif

> [!INDICATION]
> Comparer le quotient réactionnel à $K^\circ$ après l’ajout de méthanol.

#### Solution

Avec davantage de méthanol que les trois équivalents stœchiométriques, le dénominateur de $Q_r$ augmente et la transformation se déplace vers les esters.

### B10. Substitution sur l’ester

> [!INDICATION]
> Suivre successivement addition au carbonyle, élimination et transfert de proton.

#### Solution

Le doublet de $\mathrm{CH_3O^-}$ attaque le carbone du carbonyle. La liaison π s’ouvre sur O. L’intermédiaire tétraédrique reforme C=O en libérant $\mathrm{R'O^-}$. Cet alcoolate capte un proton du méthanol, ce qui donne $\mathrm{R'OH}$ et régénère le méthanolate.

### B11. Rôle du méthanolate

> [!INDICATION]
> Examiner sa présence dans le mécanisme et le bilan.

#### Solution

Le méthanolate est un catalyseur nucléophile de transestérification. Consommé au stade d’addition et régénéré lors du transfert de proton, il disparaît du bilan.

### B12. Bilan de matière théorique

> [!INDICATION]
> Une mole d’ester correspond à une mole de méthanol et un tiers de mole de glycérol.

#### Solution

Avec la formule $\mathrm{C_{19}H_{36}O_2}$, $M=296$ g/mol et 1 000 g correspondent à 3,38 mol. Le bilan stœchiométrique donne 108 g de méthanol et 104 g de glycérol. La masse molaire imprimée en partie D est incompatible avec la formule brute, comme le signale le jury.

## C. Cinétique de la lipase

### C1. Additions

> [!INDICATION]
> Suivre les doubles liaisons C=O et les protons sur les groupes alcool.

#### Solution

Aux étapes a et c, un alcool effectue une addition nucléophile sur un carbonyle. L’azote accueille le proton, ce qui renforce le caractère nucléophile de l’oxygène de l’enzyme en a, puis de celui du méthanol en c.

### C2. Départ du premier produit

> [!INDICATION]
> Rechercher le donneur de proton qui permet le départ d’un alcool neutre.

#### Solution

L’azote protoné peut céder H au groupe alcoolate qui se détache pendant la reformation du carbonyle. La libération du premier produit régénère la forme basique de l’azote.

### C3. Flèches de l’étape d

> [!INDICATION]
> Reformer le carbonyle et rétablir les fonctions initiales du site enzymatique.

#### Solution

Un doublet de l’oxygène chargé négativement se dirige vers le carbone pour rétablir C=O. La liaison carbone–O de l’enzyme se rompt vers cet O. Son doublet capte H de l’azote protoné et les électrons de N–H reviennent sur N. On libère l’ester méthylique et l’enzyme munie de son OH.

### C4. Conservation de l’enzyme

> [!INDICATION]
> Compter les formes portant chacune une molécule de catalyseur.

#### Solution

$[E]_0=[E]+[ES]+[E\!-\!Ac]+[E\!-\!Ac\!-\!M]$.

### C5. Formation du produit

> [!INDICATION]
> Identifier l’étape élémentaire qui libère $P_2$.

#### Solution

En posant $X=[E\!-\!Ac\!-\!M]$, $v_i=(\mathrm d[P_2]/\mathrm dt)_{\rm initial}=k_4X$ en régime initial quasi stationnaire.

### C6. Complexes intermédiaires

> [!INDICATION]
> Écrire le flux entrant et le flux sortant de chaque forme.

#### Solution

Le bilan de $X$ donne $[E\!-\!Ac]=(k_{-3}+k_4)X/(k_3[M])$. Les bilans de l’acyl-enzyme et de $X$ donnent $k_2[ES]=k_4X$. Enfin $k_1[E][S]=(k_{-1}+k_2)[ES]$, d’où $[E]=(k_{-1}+k_2)k_4X/(k_1k_2[S])$.

### C7. Loi de vitesse

> [!INDICATION]
> Insérer les trois expressions dans le bilan total puis factoriser le terme constant.

#### Solution

Posons $K_M=(k_{-3}+k_4)/k_3$ et $C_M=k_2/(k_2+k_4)$. Avec $K_S,C_S,k_{\rm cat}$ définis dans l’énoncé, la conservation donne $[E]_0=X(1+k_4/k_2)[1+K_SC_S/[S]+K_MC_M/[M]]$. Remplacer les concentrations libres par leurs valeurs initiales et utiliser $v_i=k_4X$ donne la loi annoncée.

### C8. Courbe en substrat

> [!INDICATION]
> À méthanol fixé, mettre la loi sous forme d’un quotient affine.

#### Solution

En posant $a=1+K_MC_M/[M]_0$, $b=K_SC_S$ et $V=k_{\rm cat}[E]_0$, $v_i=V[S]_0/(a[S]_0+b)$. La courbe part de zéro, croît, est concave et approche l’asymptote $V/a$.

![Hyperboles de saturation prévues à cosubstrat fixé.](figures/c8-saturation.svg)

### C9. Courbe en méthanol

> [!INDICATION]
> Échanger les rôles des deux substrats dans le dénominateur.

#### Solution

À $[S]_0$ fixé, poser $a'=1+K_SC_S/[S]_0$, $b'=K_MC_M$. La seconde courbe de même allure est $v_i=V[M]_0/(a'[M]_0+b')$, de plateau $V/a'$.

### C10. Confrontation aux points

> [!INDICATION]
> Examiner en particulier la branche située après le maximum.

#### Solution

La vitesse croît d’abord, mais chute aux plus fortes concentrations, autour de 1 200 mol/m³ de substrat ou de 5 000 mol/m³ de méthanol. Ces décroissances sont incompatibles avec les hyperboles monotones. L’accord se limite à la partie initiale.

### C11. Interprétation

> [!INDICATION]
> Proposer un phénomène qui réduise l’activité disponible à forte concentration.

#### Solution

Un excès de substrat pourrait stabiliser des complexes non productifs. À forte teneur en méthanol, le milieu pourrait également altérer la conformation ou l’activité de la lipase. Les courbes seules ne départagent pas ces hypothèses.

## D. Cycle de Sabathé

### D1. Loi de Laplace

> [!INDICATION]
> La compression est adiabatique réversible pour un gaz parfait.

#### Solution

$P_AV_A^\gamma=P_BV_B^\gamma$.

### D2. Travail de compression

> [!INDICATION]
> Intégrer le travail reçu en remplaçant $P$ par sa loi en $V$.

#### Solution

$Q_{AB}=0$ et $W_{AB}=-\int_{V_A}^{V_B}P_AV_A^\gamma V^{-\gamma}\,\mathrm dV=P_AV_A[(V_A/V_B)^{\gamma-1}-1]/(\gamma-1)>0$.

### D3. Chauffage isochore

> [!INDICATION]
> Le volume constant annule le travail des forces de pression.

#### Solution

$W_{BC}=0$, donc $Q_{BC}=\Delta U=nC_{vm}(T_C-T_B)>0$.

### D4. Chauffage isobare

> [!INDICATION]
> Utiliser l’enthalpie pour un chauffage sous pression constante.

#### Solution

$Q_{CD}=\Delta H=nC_{pm}(T_D-T_C)>0$.

### D5. Détente et refroidissement

> [!INDICATION]
> Identifier la contrainte de chaque branche.

#### Solution

$Q_{DE}=0$ pour la détente adiabatique et $Q_{EA}=nC_{vm}(T_A-T_E)<0$ pour le refroidissement isochore.

### D6. Énergie interne

> [!INDICATION]
> Comparer les états final et initial du gaz.

#### Solution

L’énergie interne est une fonction d’état. Après un tour complet $\Delta U=0$.

### D7. Travail d’un cycle

> [!INDICATION]
> Appliquer le premier principe sur le chemin fermé.

#### Solution

$W=-(Q_{BC}+Q_{CD}+Q_{EA})$. Les branches adiabatiques n’apportent aucun terme à la somme des transferts thermiques.

### D8. Rendement

> [!INDICATION]
> Distinguer travail délivré et chaleur reçue pendant la combustion.

#### Solution

$\eta=-W/(Q_{BC}+Q_{CD})=1+Q_{EA}/(Q_{BC}+Q_{CD})$.

### D9. Température en B

> [!INDICATION]
> Employer $TV^{\gamma-1}$ sur AB.

#### Solution

$T_B=T_A(V_A/V_B)^{\gamma-1}=T_A\alpha^{\gamma-1}$.

### D10. Température en C

> [!INDICATION]
> À volume constant, $T$ varie comme $P$.

#### Solution

$T_C/T_B=P_C/P_B=\delta$, donc $T_C=\delta T_A\alpha^{\gamma-1}$.

### D11. Température en D

> [!INDICATION]
> À pression constante, $T$ varie comme $V$.

#### Solution

$T_D/T_C=V_D/V_C=\beta$, d’où $T_D=\beta\delta T_A\alpha^{\gamma-1}$.

### D12. Température en E

> [!INDICATION]
> Sur DE utiliser $V_D/V_E=\beta/\alpha$.

#### Solution

$T_E=T_D(\beta/\alpha)^{\gamma-1}=T_A\delta\beta^\gamma$.

### D13. Rendement littéral

> [!INDICATION]
> Réduire les chaleurs par $nC_{vm}T_A$.

#### Solution

La chaleur rejetée en valeur absolue devient $\delta\beta^\gamma-1$. La chaleur reçue devient $\alpha^{\gamma-1}[\delta-1+\gamma\delta(\beta-1)]$. Ainsi $\eta=1-(\delta\beta^\gamma-1)/\{\alpha^{\gamma-1}[\delta-1+\gamma\delta(\beta-1)]\}$.

### D14. Application en B

> [!INDICATION]
> Introduire le rapport volumétrique dans la loi de compression.

#### Solution

$T_B=300\times18^{0{,}35}\simeq825$ K.

### D15. Application en C

> [!INDICATION]
> Multiplier par le rapport de pressions sur l’isochore.

#### Solution

$T_C=2{,}5T_B\simeq2\,063$ K.

### D16. Masse par cycle

> [!INDICATION]
> Comparer le débit horaire et le nombre de cycles réalisés en une heure.

#### Solution

Le véhicule consomme 8 L/h, soit $0{,}008\times874=6{,}992$ kg/h. Le moteur effectue $2000\times60/2=60000$ cycles/h. On trouve $m_c=1{,}17\times10^{-4}$ kg par cycle.

### D17. Énergie du combustible

> [!INDICATION]
> Multiplier la masse du cycle par le pouvoir calorifique massique.

#### Solution

La chaleur fournie au gaz est $Q_{\rm comb}=38\times10^6m_c\simeq4{,}43$ kJ par cycle.

### D18. Équation de combustion

> [!INDICATION]
> Équilibrer successivement C, H et O.

#### Solution

$\mathrm{C_{19}H_{36}O_2+27O_2\longrightarrow19CO_2+18H_2O}$.

### D19. Besoin d’air

> [!INDICATION]
> Une mole de dioxygène correspond à environ cinq moles d’air.

#### Solution

Une mole d’ester consomme $27\times5=135$ mol d’air. Avec $M_{\rm ester}=296$ g/mol, le rapport de masses vaut $135\times29/296\simeq13{,}2$, soit environ 13.

### D20. Température de fin de combustion

> [!INDICATION]
> Répartir l’énergie entre les chauffages BC et CD.

#### Solution

Avec $n=13m_c/0{,}029\simeq0{,}0522$ mol, $Q_{\rm comb}=nC_{vm}(T_C-T_B)+nC_{pm}(T_D-T_C)$. D’où $T_D=T_C+[Q_{\rm comb}/n-C_{vm}(T_C-T_B)]/C_{pm}\simeq3{,}78\times10^3$ K dans le modèle.

### D21. Rendement numérique

> [!INDICATION]
> La température finale fixe le rapport d’expansion sur l’isobare.

#### Solution

$\beta=T_D/T_C\simeq1{,}83$. En reportant $\gamma=1{,}35$, $\delta=2{,}5$ et $\alpha=18$ en D13, on trouve $\eta\simeq0{,}61$.

## E. Vidange

### E1. Bernoulli

> [!INDICATION]
> Préciser le modèle de fluide, de régime et de trajet.

#### Solution

On suppose un liquide incompressible et parfait, un régime stationnaire ou quasi stationnaire, et deux points d’une même ligne de courant soumis à la pesanteur, sans machine ni perte entre eux.

### E2. Continuité

> [!INDICATION]
> Faire un bilan sur le volume compris entre deux sections.

#### Solution

Sans fuite ni accumulation locale dans le tube de courant, le débit massique $\rho vS$ se conserve. Pour le liquide incompressible, le débit volumique $vS$ se conserve aussi.

### E3. Vitesses

> [!INDICATION]
> Appliquer la continuité aux modules des vitesses moyennes.

#### Solution

$S_Av_A=S_Bv_B$, donc $v_A=(S_B/S_A)v_B$.

### E4. Loi de Torricelli

> [!INDICATION]
> Les deux surfaces sont à la pression atmosphérique et la vitesse de la grande surface est faible.

#### Solution

Comme $v_A\ll v_B$ et $z_A-z_B=h$, Bernoulli donne $v_B^2/2=gh$ et $v_B=\sqrt{2gh}$.

### E5. Durée de vidange

> [!INDICATION]
> Suivre le volume dans la citerne et intégrer avec les bonnes bornes.

#### Solution

$S_A\,\mathrm dh/\mathrm dt=-S_B\sqrt{2gh}$. En intégrant de $H$ à zéro, $\tau=(S_A/S_B)\int_0^H\mathrm dh/\sqrt{2gh}=(S_A/S_B)\sqrt{2H/g}$.
