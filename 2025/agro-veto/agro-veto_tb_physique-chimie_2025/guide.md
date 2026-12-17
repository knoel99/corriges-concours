# Agro-Véto TB — Physique-chimie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Résolution de problème, trois heures avec calculatrice. Les cinq parties sont indépendantes. Les valeurs d’étalonnage utilisées en D9 et D10 sont celles du tableau 1 de l’énoncé.

Avant de remplacer les symboles par des nombres, contrôler l’unité de chaque grandeur. Le rapport du jury relève les difficultés rencontrées pour conserver toutes les formes de l’enzyme et écrire le bilan mécanique complet. Il confirme une coquille dans la valeur de $A$ imprimée à la question D9.

## A. Bilans thermiques

### A1. Enthalpie de réaction

> [!INDICATION]
> Appliquer la loi de Hess avec les coefficients stœchiométriques et les approximations de dissolution données.

#### Solution

À 298 K, $\Delta_{\mathrm{r}}H^\circ=2\Delta_{\mathrm{f}}H^\circ(\mathrm{C_2H_5OH})+2\Delta_{\mathrm{f}}H^\circ(\mathrm{CO_2})-\Delta_{\mathrm{f}}H^\circ(\mathrm{C_6H_{12}O_6})=2(-277)+2(-394)-(-1274)=-68\ \mathrm{kJ\,mol^{-1}}$. La réaction est exothermique.

### A2. Entropie de réaction

> [!INDICATION]
> Les données d’entropie sont exprimées en joules, à la différence des enthalpies tabulées.

#### Solution

$\Delta_{\mathrm{r}}S^\circ=2(161)+2(214)-212=538\ \mathrm{J\,mol^{-1}\,K^{-1}}$. La formation de deux moles de gaz par mole d’avancement contribue au signe positif.

### A3. Enthalpie libre standard

> [!INDICATION]
> Dans l’intervalle choisi, quelles grandeurs l’approximation d’Ellingham suppose-t-elle constantes ?

#### Solution

En l’absence de changement d’état, on néglige la variation de $\Delta_{\mathrm{r}}H^\circ$ et de $\Delta_{\mathrm{r}}S^\circ$ avec la température. À $T=303\ \mathrm K$, $\Delta_{\mathrm{r}}G^\circ\simeq -68-303\times0{,}538=-231\ \mathrm{kJ\,mol^{-1}}$.

### A4. Constante d’équilibre

> [!INDICATION]
> Convertir en joules avant de diviser par $RT$.

#### Solution

$\ln K^\circ=-\Delta_{\mathrm{r}}G^\circ/(RT)\simeq231\,000/(8{,}31\times303)=91{,}7$. Ainsi $K^\circ\simeq7\times10^{39}$, sans dimension. L’équilibre est fortement déplacé vers les produits. La constante ne renseigne pas sur le temps nécessaire pour l’atteindre.

### A5. Contrôle du bilan de matière

> [!INDICATION]
> Une mole de glucose fournit au plus deux moles d’éthanol ; comparer un volume à un volume.

#### Solution

Le bilan théorique sur $17\ \mathrm g$ correspond à $17/180=0{,}0944$ mol de glucose, puis à $0{,}189$ mol d’éthanol. Avec $M=46\ \mathrm{g\,mol^{-1}}$ et $\rho=0{,}784\ \mathrm{g\,mL^{-1}}$, cela représente environ $11\ \mathrm{mL}$. Les $10\ \mathrm{mL}$ du document sont donc plausibles comme valeur moyenne. Le nombre de cellules mentionné ne peut se déduire d’une stœchiométrie.

### A6. Énergie par kilogramme

> [!INDICATION]
> Préciser le sens du transfert et la quantité de matière convertie.

#### Solution

À pression constante et en l’absence de travail autre que celui des forces de pression, la chaleur échangée vaut la variation d’enthalpie. À température fixée, avec l’approximation du sujet, $Q_\mathrm{réaction}\simeq(1000/180)(-68)=-378\ \mathrm{kJ}$. L’énergie dégagée par kilogramme est ainsi d’environ $3{,}8\times10^2\ \mathrm{kJ}$, à environ 6 % des $400\ \mathrm{kJ}$ du document.

### A7. Signe de la puissance échangée

> [!INDICATION]
> La température du milieu extérieur vaut 22 °C.

#### Solution

À 30 °C, $T-T_\mathrm{atm}>0$. La puissance $P_e=-hS(T-T_\mathrm{atm})$ reçue de l’extérieur est négative. Le système cède de la chaleur à l’atmosphère.

### A8. Équation d’évolution

> [!INDICATION]
> Appliquer le bilan à l’énergie thermique sensible du contenu, avec une source et un échange de surface.

#### Solution

Pour le contenu de capacité thermique $C=\rho Vc$, la variation d’énergie sensible est $C\,\mathrm dT$. La cuve est rigide, l’énergie de réaction est libérée à la puissance $P_f$ et le terme de surface vaut $P_e$. Le bilan sur $\mathrm dt$ donne

$$\rho Vc\,\frac{\mathrm dT}{\mathrm dt}=P_f-hS(T-T_\mathrm{atm}).$$

### A9. Limite de la température

> [!INDICATION]
> Écrire l’équation pour l’écart à la solution stationnaire.

#### Solution

Le point fixe vérifie $0=P_f-hS(T_\infty-T_\mathrm{atm})$, donc $T_\infty=T_\mathrm{atm}+P_f/(hS)$. Avec $\tau=\rho Vc/(hS)>0$, on a $\frac{\mathrm d}{\mathrm dt}(T-T_\infty)=-(T-T_\infty)/\tau$. Ainsi $T(t)=T_\infty+(T(0)-T_\infty)e^{-t/\tau}$, qui converge vers le même $T_\infty$ quelle que soit $T(0)$.

### A10. Valeur maximale

> [!INDICATION]
> Convertir la puissance maximale en watts et interpréter l’écart de température en kelvins.

#### Solution

Le modèle fournit $P_f/(hS)=4700/(11{,}6\times27)\simeq15\ \mathrm K$ au maximum, donc $T_\infty\simeq37\,^{\circ}\mathrm C$. Cette limite dépasse la zone critique de 30 à 35 °C donnée dans l’énoncé. Les seules pertes vers l’atmosphère ne garantissent pas le maintien du milieu dans la gamme considérée.

## B. Structures et transformations

### B1. Fonctions du glucose

> [!INDICATION]
> Observer combien d’atomes d’oxygène sont liés au carbone anomérique.

#### Solution

Le groupe 1 est un alcool secondaire. Dans le groupe 2, le carbone 1 porte à la fois un hydroxyle et un oxygène éther relié au reste du cycle. Cet ensemble caractérise un hémiacétal cyclique.

### B2. Configuration du carbone 1

> [!INDICATION]
> Pour départager les deux oxygènes selon Cahn–Ingold–Prelog, regarder les atomes qui leur sont liés.

#### Solution

Au premier rang, O précède C, qui précède H. L’oxygène du cycle est ensuite lié à un carbone, tandis que l’oxygène de OH est lié à H. L’ordre est donc O du cycle, O de OH, C2, H. Dans la disposition de la figure 2, le parcours des trois premiers est horaire. Il faut placer H en arrière et OH en coin plein vers l’avant. Les autres centres conservent leur configuration.

![Figure 1 — Stéréochimie du glucose cyclique de configuration R en C1](figures/b2-glucose.svg)

### B3. Nom de l’aldolase

> [!INDICATION]
> Repérer les deux fragments à trois carbones et raisonner dans le sens inverse du clivage.

#### Solution

L’aldolase coupe la liaison C3–C4 du substrat. On obtient deux composés carbonylés à trois carbones, le glycéraldéhyde-3-phosphate et la dihydroxyacétone phosphate. En sens inverse, la formation de cette liaison entre deux fragments carbonylés correspond à une addition aldolique. Le clivage est une rétro-aldolisation.

### B4. Prédominance du TPP

> [!INDICATION]
> Identifier précisément le proton qui disparaît et la charge laissée sur le carbone.

#### Solution

Sur l’axe des pH croissants, la frontière se situe à 4,7. À gauche, le motif du cycle est $\mathrm{R{-}N^+=C(H){-}S}$ ; à droite, le même cycle porte $\mathrm{R{-}N^+=C^{-}{-}S}$ avec un doublet sur le carbone entre N et S. Les autres substituants de la figure 4 sont conservés. Les deux formes ont même concentration à pH 4,7. À pH 3, le rapport base/acide vaut $10^{3-4{,}7}\simeq0{,}020$, donc la forme C–H prédomine (environ 98 %).

### B5. Mouvements des doublets — annexe

> [!INDICATION]
> Noter C* le carbone du thiazolium entre N et S, et B: la base du site actif. Toute flèche part d’une liaison ou d’un doublet libre.

#### Solution

1. Le doublet de B: va vers H de C*–H ; les électrons de la liaison C*–H restent sur C*. On forme l’ylure et BH⁺.
2. Le doublet de C*⁻ va au carbone de la fonction cétone de l’acide pyruvique. Les électrons π de C=O vont sur O. Ce dernier capte ensuite H de BH⁺, et le doublet de la liaison B–H revient sur B. L’intermédiaire porte OH sur l’ancien carbone carbonylé.
3. B: capte H du carboxyle. Les électrons de O–H forment la seconde liaison π de CO₂. Les électrons de la liaison entre le carbone carboxylique et le carbone portant OH restent sur ce dernier. On obtient le carbanion dessiné et BH⁺.
4. Le doublet de ce carbanion capte un proton de BH⁺. Les électrons de B–H reviennent sur B ; le carbone portant OH porte désormais aussi H.
5. B: capte H de l’alcool. Les électrons de la liaison O–H reforment C=O, tandis que ceux de la liaison entre ce carbone et C* reviennent sur C*. L’éthanal est libéré et l’ylure régénéré.

![Figure 2 — Origine et destination des flèches courbes pour les cinq actes de l’annexe](figures/b5-fleches-annexe.svg)

### B6. Nature des cinq actes

> [!INDICATION]
> Choisir la désignation qui explique la modification du squelette ou le transfert de proton.

#### Solution

Acte 1, réaction acido-basique (déprotonation). Acte 2, addition nucléophile sur le carbonyle accompagnée d’une protonation. Acte 3, élimination de CO₂ (décarboxylation). Acte 4, réaction acido-basique (protonation). Acte 5, élimination du fragment TPP avec reformation du carbonyle. Les transferts de proton des actes 3 et 5 accompagnent ces ruptures de liaison.

### B7. Sites réactifs

> [!INDICATION]
> À l’acte 2, quelle liaison nouvelle se forme entre les deux molécules ?

#### Solution

Le site nucléophile est le carbone C* porteur du doublet dans l’ylure du TPP. Le site électrophile est le carbone du carbonyle cétonique de l’acide pyruvique, entre le groupe méthyle et le groupe carboxyle.

### B8. Stabilité de l’intermédiaire

> [!INDICATION]
> Le doublet du carbanion est adjacent à la liaison C*=N⁺ du thiazolium.

#### Solution

En gardant les autres liaisons et substituants du cycle, deux formes limites sont

$$\mathrm{CH_3{-}C^{-}(OH){-}C^*=N^+}\quad\longleftrightarrow\quad\mathrm{CH_3{-}C(OH)=C^*{-}N:}\,.$$

Le doublet du carbanion forme la double liaison externe et le doublet π de C*=N⁺ revient sur N. Cette délocalisation permet une forme sans séparation locale de charges, qui stabilise l’intermédiaire. Les charges des phosphates du TPP restent identiques dans les deux dessins.

### B9. Éthanal en éthanol

> [!INDICATION]
> Quelle famille de réactifs convertit un aldéhyde en alcool primaire ?

#### Solution

Le tétrahydruroborate de sodium (borohydrure de sodium), $\mathrm{NaBH_4}$, est un donneur d’hydrure. La réduction du carbonyle puis la protonation de l’alcoolate conduisent à l’éthanol.

## C. Modèle cinétique

### C1. Conservation de l’enzyme

> [!INDICATION]
> Recenser chaque espèce comportant une molécule d’enzyme dans le modèle.

#### Solution

En notant $[E]_0$ la concentration analytique totale en enzyme, $[E]_0=[E]+[E\! -\! Ph]+[E\! -\! G\! -\! Ph]$.

### C2. Deux équilibres rapides

> [!INDICATION]
> Dans le deuxième équilibre, deux espèces s’associent en une seule.

#### Solution

En solution idéale, $K_1=[E\! -\! Ph][ADP]/([E][ATP])$. Pour le second équilibre, une constante thermodynamique sans dimension donne $K_2=c^\circ[E\! -\! G\! -\! Ph]/([G\! -\! Ph][E])$, où $c^\circ=1\ \mathrm{mol\,L^{-1}}$. On notera $K'_2=K_2/c^\circ$, constante d’association en unités de concentration inverse. Avec la convention usuelle du sujet, on note directement ce dernier coefficient $K_2$ lorsque les concentrations sont introduites en mol/L.

### C3. Concentration en enzyme-phosphate

> [!INDICATION]
> Éliminer l’enzyme libre et le complexe inhibé de la relation C1.

#### Solution

On a $[E]=[E\! -\! Ph][ADP]/(K_1[ATP])$ et $[E\! -\! G\! -\! Ph]=K'_2[G\! -\! Ph][E]$. Après substitution et factorisation,

$$[E\! -\! Ph]=\frac{[E]_0}{1+\dfrac{[ADP]}{K_1[ATP]}(1+K'_2[G\! -\! Ph])}.$$

### C4. Vitesse initiale

> [!INDICATION]
> La vitesse de l’étape élémentaire est proportionnelle aux deux concentrations des réactifs de cette étape.

#### Solution

$v_0=k[E\! -\! Ph]_0[G]_0$. Après substitution de C3 aux concentrations initiales, on retrouve $v_0=v_{\max}/(1+K_M/[ATP]_0)$ avec

$$v_{\max}=k[E]_0[G]_0,\qquad K_M=\frac{[ADP]_0}{K_1}\big(1+K'_2[G\! -\! Ph]_0\big).$$

Une concentration initiale accrue en glucose-phosphate augmente donc la concentration d’ATP nécessaire pour atteindre la demi-vitesse maximale.

### C5. Confrontation aux tracés

> [!INDICATION]
> Exprimer $1/v_0$ comme une fonction affine de $1/[ATP]_0$.

#### Solution

$1/v_0=1/v_{\max}+(K_M/v_{\max})/[ATP]_0$. Les quatre droites de la figure 5 partagent une ordonnée à l’origine voisine de 0,6 dans l’échelle affichée. Leur pente augmente avec $[G\! -\! Ph]_0$. Ces deux observations concordent avec un $v_{\max}$ inchangé et un $K_M$ apparent croissant, caractéristiques de l’inhibition compétitive vis-à-vis de l’ATP dans ce modèle.

## D. Densimétrie

### D1. Flotteur immobile

> [!INDICATION]
> La pression du liquide augmente avec la profondeur. Quelle est la résultante des forces de pression ?

#### Solution

Les forces de pression exercées sur la partie immergée ont une résultante verticale ascendante égale au poids du liquide déplacé. Cette poussée s’applique au centre du volume déplacé. Le poids du flotteur est vertical descendant, appliqué à son centre de gravité. À l’équilibre, les deux forces sont colinéaires et de même intensité.

![Figure 3 — Poids et poussée d’Archimède, de même intensité à l’équilibre](figures/d1-flotteur.svg)

### D2. Masse mobile

> [!INDICATION]
> Ajouter la masse du fluide et celle de l’enceinte.

#### Solution

$m=m_e+\rho V$.

### D3. Équation de la dynamique

> [!INDICATION]
> Isoler le système enceinte et fluide. La réaction du support compense le poids, quelle force reste-t-il en projection horizontale ?

#### Solution

Dans le référentiel terrestre supposé galiléen, le système subit son poids, la réaction normale du support et la force du ressort. Les deux premières forces se compensent verticalement. Le ressort est allongé de $x-\ell_0$ et exerce $-k(x-\ell_0)\vec u_x$. Ainsi $m\ddot x=-k(x-\ell_0)$.

### D4. Pulsation propre

> [!INDICATION]
> Utiliser la position d’équilibre comme origine de l’élongation.

#### Solution

Avec $u=x-\ell_0$, $\ddot u+(k/m)u=0$. En identifiant avec $\ddot u+\omega_0^2u=0$, on trouve $\omega_0=\sqrt{k/m}$.

### D5. Masse volumique et période

> [!INDICATION]
> Exprimer $T_0^2$ en fonction de la masse totale, puis isoler la masse volumique.

#### Solution

Puisque $T_0=2\pi/\omega_0$, $T_0^2=4\pi^2(m_e+\rho V)/k$. On obtient $\rho=AT_0^2-B$ avec $A=k/(4\pi^2V)$ et $B=m_e/V$.

### D6. Oscillations forcées

> [!INDICATION]
> Substituer la solution particulière et identifier les coefficients de $\cos(\omega t)$.

#### Solution

$X$ est l’amplitude algébrique du déplacement forcé, dont la valeur absolue est l’amplitude observable. Hors résonance, $-\omega^2X+\omega_0^2X=F_\mathrm{ex}/m$, donc $X=F_\mathrm{ex}/[m(\omega_0^2-\omega^2)]$. Le signe négatif au-dessus de la résonance traduit une opposition de phase.

### D7. Homogénéité

> [!INDICATION]
> Une pulsation a la dimension de l’inverse d’un temps.

#### Solution

$[F_\mathrm{ex}]/([m][\omega]^2)=(\mathrm{kg\,m\,s^{-2}})/(\mathrm{kg\,s^{-2}})=\mathrm m$. Le résultat a la dimension d’un déplacement.

### D8. Résonance

> [!INDICATION]
> Que devient le dénominateur de $X$ si la pulsation excitatrice se rapproche de la pulsation propre ?

#### Solution

L’amplitude prédite devient très grande. À la résonance exacte, aucune réponse sinusoïdale permanente bornée de la forme proposée ne convient : la force apporte de l’énergie à chaque oscillation. Le modèle sans amortissement donne une amplitude qui croît avec le temps. Les dissipations réelles limitent le pic observé et lui donnent une largeur finie.

### D9. Étalonnage et coquille

> [!INDICATION]
> Convertir les microsecondes en secondes avant le carré. Vérifier les constantes sur les deux lignes du tableau.

#### Solution

En soustrayant les deux relations $\rho_i=AT_i^2-B$ puis en remplaçant dans l’une d’elles,

$$A=\frac{\rho_1-\rho_2}{T_1^2-T_2^2},\qquad B=AT_2^2-\rho_2.$$

Avec $T_1=972{,}0\times10^{-6}\ \mathrm s$, $T_2=707{,}8\times10^{-6}\ \mathrm s$ et les masses volumiques **du tableau 1**, on trouve $A=2{,}216\times10^9\ \mathrm{kg\,m^{-3}\,s^{-2}}$ et $B=1109\ \mathrm{kg\,m^{-3}}$. Le facteur $10^9$ manque dans la valeur imprimée en D9 ; le rapport de jury signale l’erreur. Le tableau 1 attribue par ailleurs $984{,}7\ \mathrm{kg\,m^{-3}}$ à son étalon « eau pure », alors que la table de la page 12 indique $998{,}2$ à 0 % vol. Pour reproduire cet étalonnage, il faut garder les données effectivement associées aux périodes du tableau 1.

### D10. Lecture du titre volumique

> [!INDICATION]
> Lire la fréquence au sommet du pic ; sa période est l’inverse de la fréquence en hertz.

#### Solution

Sur la figure 11, la résonance se situe vers $1029{,}5\ \mathrm{Hz}$. Pour un pic aussi étroit, on assimile cette fréquence à $f_0$, d’où $T_0\simeq971{,}35\ \mathrm{\mu s}$. Avec les constantes de D9 gardées en précision intermédiaire, on obtient $\rho=A/f_0^2-B\simeq981{,}9\ \mathrm{kg\,m^{-3}}$. La table donne 982,3 à 12,0 % vol et 981,8 à 12,5 % vol. Le titre lu est donc **environ 12,5 % vol**, à la précision du graphique et sous la convention d’étalonnage de l’énoncé.

## E. Vidange d’un réservoir

### E1. Conservation du débit

> [!INDICATION]
> Les vitesses demandées sont ici les normes des vitesses aux points A et B.

#### Solution

Pour le liquide incompressible, $Q=S v_A=s v_B$. Ainsi $v_B=(S/s)v_A$. Comme $s\ll S$, $v_B\gg v_A$.

### E2. Vitesse de sortie

> [!INDICATION]
> Appliquer Bernoulli sur la ligne de courant entre la surface libre et le jet, tous deux à la pression atmosphérique.

#### Solution

Avec $z_A-z_B=h$, $p_A=p_B=p_\mathrm{atm}$, Bernoulli donne $v_B^2-v_A^2=2gh$. Les conditions de fluide parfait incompressible et d’écoulement quasi stationnaire sont celles de l’énoncé. En négligeant $v_A^2$ devant $v_B^2$, on retrouve $v_B\simeq\sqrt{2gh}$.

### E3. Vitesse de la surface libre

> [!INDICATION]
> La hauteur décroît mais la norme de la vitesse reste positive.

#### Solution

$v_A=-\mathrm dh/\mathrm dt$.

### E4. Équation de vidange

> [!INDICATION]
> Substituer l’expression de sortie dans la conservation du débit.

#### Solution

$-S\,\mathrm dh/\mathrm dt=s\sqrt{2gh}$. Ainsi $\mathrm dh/\mathrm dt=-K\sqrt h$ avec $K=(s/S)\sqrt{2g}$.

### E5. Dimensions et sections

> [!INDICATION]
> Repérer dans le code la différence entre le rayon du cylindre et le diamètre de l’orifice.

#### Solution

Le réservoir a pour rayon $R=1{,}3\ \mathrm m$, pour hauteur initiale de liquide $h_0=3{,}8\ \mathrm m$ et pour diamètre d’orifice $d=70\times10^{-3}\ \mathrm m$. On calcule $S=\pi R^2\simeq5{,}3\ \mathrm{m^2}$ et $s=\pi(d/2)^2\simeq3{,}8\times10^{-3}\ \mathrm{m^2}$.

### E6. Boucle d’Euler

> [!INDICATION]
> Le tableau comporte N valeurs et le dernier indice écrit est N−1.

#### Solution

Les lignes 28–29 sont

```python
for i in range(N - 1):
    y[i + 1] = y[i] + (t[i + 1] - t[i]) * F(y[i], t[i])
```

La pente est évaluée au début du pas. Le tableau `t` donne l’intervalle exact même si sa longueur vaut `N` et non `N + 1`.

### E7. Durée de la vidange

> [!INDICATION]
> Lire l’instant où la hauteur rejoint l’axe horizontal puis convertir les secondes en minutes.

#### Solution

La hauteur devient pratiquement nulle vers $1{,}2\times10^3\ \mathrm s$, soit **environ 20 minutes**. En intégrant $\mathrm dh/\sqrt h=-K\,\mathrm dt$ jusqu’à $h=0$, on retrouve $t_\mathrm v=2\sqrt{h_0}/K\simeq1{,}21\times10^3\ \mathrm s$, cohérent avec la lecture.
