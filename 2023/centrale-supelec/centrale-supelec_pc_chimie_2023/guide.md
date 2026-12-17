# Centrale-Supélec PC — Chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c61dadd3238f19bd9f21b9af2dcc439acd09f561#diff-d901389e4d5745f3d0f5940cbc1089cf886afc2d052048ab99e6fd1db3642068) |

## Présentation du sujet

L’épreuve « Synthèses chimiques au laboratoire et dans l’industrie » dure quatre heures, calculatrice autorisée. Ses **58 questions** se répartissent en deux parties indépendantes.

- **I, Q1 à Q24** — La fabrication de l’éthanolamine mobilise la thermodynamique, la cristallographie et les bilans de réacteurs. La pressiométrie et les titrages permettent ensuite de comparer deux procédés de capture du dioxyde de carbone. L’étude s’achève sur la corrosion du fer.
- **II, Q25 à Q58** — Des expériences de régiosélectivité, de marquage isotopique et de cinétique éclairent le mécanisme de l’hydroboration. Deux hydroborations, deux cycloadditions et une aldolisation interviennent dans la synthèse du (±)-kempène-2.

La difficulté principale est de passer d’un type de preuve à l’autre. En partie I, il faut savoir quelle grandeur a été effectivement mesurée, puis remonter aux quantités de matière. En partie II, une même liaison est suivie dans plusieurs représentations. Conserver les numéros des carbones au brouillon évite de refaire la rétrosynthèse à chaque question.

**Gestion possible des quatre heures.** Prévoir 1 h 35 pour la partie I, 1 h 05 pour l’étude de l’hydroboration et 1 h 10 pour la synthèse, puis dix minutes de contrôle. Les deux parties sont indépendantes. Les bilans de Q8 et Q9, le traitement des listes de Q17, la comparaison des expériences de Q25 à Q29 et le rendement de Q58 restent accessibles même si un mécanisme résiste.

**Mode de travail.** Essayer chaque question avant d’ouvrir une indication. Sur les problèmes de structure, dessiner les liaisons et les faces avant de lire la solution. Les repères de la figure 17 sont repris sur un squelette commun défini en Q44.

## Partie I — Les solutions aqueuses d’éthanolamine pour capturer le dioxyde de carbone

## I.A — Synthèse industrielle de l’éthanolamine

## I.A.1) Synthèse de l’oxyde d’éthylène

Pour examiner la synthèse, on passe de l’équilibre chimique à la taille des particules de catalyseur, puis de l’état physique de l’alimentation au fonctionnement du réacteur.

**Rappel de cours — sens d’évolution.** À température et pression imposées, le système évolue spontanément dans le sens qui diminue son enthalpie libre. Pour la réaction telle qu’elle est écrite, cette variation est gouvernée par

$$\Delta_{\mathrm{r}}G=RT\ln\frac{Q_{\mathrm{r}}}{K^\circ(T)}$$

Le quotient dépend de l’état du mélange. La constante dépend de la température pour une réaction et des états standard fixés.

### Q1

> [!INDICATION]
> Revenir à la définition d’une réaction standard de formation. Sous quelle forme l’élément oxygène est-il pris comme référence à la température du tableau ?

#### Solution

À 298 K, le dioxygène gazeux est l’état standard de référence de l’élément oxygène. Sa réaction de formation à partir de cet état est l’identité. Par convention,

$$\boxed{\Delta_{\mathrm{f}} H^\circ(\mathrm{O_2(g)})=0}$$

### Q2

> [!INDICATION]
> Distinguer ce qui varie lorsqu’on chauffe à pression fixée et lorsqu’on comprime à température fixée. Partir dans les deux cas d’un état d’équilibre.

> [!INDICATION]
> Calculer l’enthalpie de réaction. Pour l’étude de pression, exprimer chaque activité gazeuse à l’aide de la fraction molaire et isoler la puissance de la pression totale.

#### Solution

Pour une mole d’oxyde d’éthylène formée, la loi de Hess donne

$$\Delta_{\mathrm{r}} H^\circ=\Delta_{\mathrm{f}} H^\circ(\mathrm{C_2H_4O})-\Delta_{\mathrm{f}} H^\circ(\mathrm{C_2H_4})-\tfrac12\Delta_{\mathrm{f}} H^\circ(\mathrm{O_2})$$

$$\boxed{\Delta_{\mathrm{r}} H^\circ(298\,\mathrm{K})=-100\ \mathrm{kJ\,mol^{-1}}}$$

Dans l’approximation d’Ellingham, cette valeur reste constante. La loi de van ’t Hoff s’écrit

$$\frac{\mathrm{d}\ln K^\circ}{\mathrm{d}T}=\frac{\Delta_{\mathrm{r}} H^\circ}{RT^2}$$

La dérivée est négative. Entre 220 et 280 °C, l’intégration donne

$$\ln\frac{K^\circ(T_2)}{K^\circ(T_1)}=\frac{\Delta_{\mathrm{r}} H^\circ}{R}\left(\frac1{T_1}-\frac1{T_2}\right)$$

$$\frac{K^\circ(553{,}15\,\mathrm{K})}{K^\circ(493{,}15\,\mathrm{K})}\simeq 0{,}071$$

À composition et pression fixées, le quotient des gaz supposés parfaits est indépendant de la température. Un chauffage à partir de l’équilibre donne donc $Q_{\mathrm{r}}>K^\circ$ et favorise la réaction inverse. **La température élevée résulte d’un compromis avec la vitesse de réaction.** Le catalyseur accélère l’établissement de l’équilibre sans modifier sa constante.

Avec les fractions molaires $y_i$ et la pression standard $P^\circ$, on a

$$Q_{\mathrm{r}}=\frac{y_{\mathrm{C_2H_4O}}}{y_{\mathrm{C_2H_4}}\,y_{\mathrm{O_2}}^{1/2}}\left(\frac{P^\circ}{P}\right)^{1/2}$$

Une compression isotherme de 1 à 3 MPa divise instantanément ce quotient par $\sqrt 3$. Partant de l’équilibre, $\Delta_{\mathrm{r}} G=RT\ln(Q_{\mathrm{r}}/K^\circ)$ devient négative. **La pression élevée favorise la synthèse.** Les seules enthalpies fournies ne déterminent pas la conversion d’équilibre.

> [!METHODE]
> Pour justifier le sens d’évolution sans loi de modération, rédiger trois étapes. Initialement le quotient vaut la constante. Juste après la perturbation, conserver les quantités de matière et recalculer séparément ces deux grandeurs. Enfin, leur comparaison donne le signe de l’enthalpie libre de réaction. Ici une variation de pression laisse la constante inchangée.

### Q3

> [!INDICATION]
> Compter les atomes appartenant effectivement à une maille. Chercher la ligne sur laquelle deux sphères voisines sont tangentes.

> [!INDICATION]
> Passer du volume de la maille au volume d’un gramme de métal avant de calculer la surface extérieure du cube.

#### Solution

Les huit sommets et les six centres de face contribuent respectivement pour $8\times1/8$ et $6\times1/2$ atomes. La maille cubique à faces centrées contient donc quatre atomes. Le contact sur la diagonale d’une face impose $a\sqrt 2=4r$. La masse de la maille vaut $4M_{\mathrm{Ag}}/N_{\mathrm{A}}$.

$$a\simeq4{,}53\times10^{-10}\ \mathrm{m}$$

$$\rho=\frac{4M_{\mathrm{Ag}}}{N_{\mathrm{A}} a^3}$$

$$\rho\simeq7{,}74\times10^3\ \mathrm{kg\,m^{-3}}$$

Le cube de masse $m$ a pour arête $(m/\rho)^{1/3}$, soit environ 5,05 mm pour un gramme. Ses six faces donnent

$$S=6\left(\frac m\rho\right)^{2/3}$$

$$\boxed{S\simeq1{,}53\times10^{-4}\ \mathrm{m^2}}$$

À masse égale, les $10\ \mathrm{m^2}$ annoncés représentent environ **65 000 fois cette surface**. La dispersion du métal sur le support poreux multiplie les sites accessibles aux gaz.

> [!PIEGE]
> La surface demandée est celle d’un seul cube macroscopique. Additionner les surfaces des mailles compterait des interfaces enfouies dans le matériau. Pour voir l’effet de la division, découper un cube en $n^3$ cubes identiques. Chaque face a une aire divisée par $n^2$ et la surface totale exposée est multipliée par $n$.

## I.A.2) Dissolution de l’ammoniac dans l’eau

**Rappel de cours — règle des phases.** Pour un mélange non réactif à $c$ constituants et $\varphi$ phases, la variance est $v=c+2-\varphi$. Elle compte des paramètres intensifs indépendants. Fixer la pression en consomme un. Les masses des phases ne font pas partie de ces paramètres.

### Q4

> [!INDICATION]
> Partir d’un liquide froid et le chauffer à composition globale fixée. Identifier ce qui apparaît en franchissant chaque frontière.

#### Solution

Sous la **courbe d’ébullition** (courbe inférieure), il existe une seule phase liquide homogène. Au-dessus de la **courbe de rosée** (courbe supérieure), il existe une seule phase vapeur. Entre elles coexistent une solution liquide et sa vapeur, toutes deux constituées d’eau et d’ammoniac.

À composition globale fixée, la première courbe donne la température d’apparition de la première bulle au chauffage, la seconde celle de la première goutte au refroidissement. Dans le domaine diphasé, l’horizontale à la température considérée donne les **titres massiques en eau du liquide sur la courbe d’ébullition et de la vapeur sur la courbe de rosée**.

> [!METHODE]
> Pour lire les compositions à température donnée, écrire $m\,w=m_\ell w_\ell+m_v w_v$. Le titre global est compris entre les deux titres de phase. Sur cette figure, la vapeur est plus riche en ammoniac que le liquide, donc son titre en eau est le plus petit.

### Q5

> [!INDICATION]
> Suivre la verticale du titre global en partant du haut du diagramme. Repérer les températures où la nature du système change.

> [!INDICATION]
> À flux extrait constant, examiner à quoi sert l’énergie cédée pendant la condensation. Pour la variance, distinguer composition globale et compositions de chacune des phases.

#### Solution

À 70 % d’eau en masse, la verticale de la figure 2 coupe la courbe de rosée vers **94 °C** puis celle d’ébullition vers **24 °C**. À puissance extraite constante, la condensation libère de la chaleur et ralentit le refroidissement entre les deux ruptures de pente.

```text
T (°C)
   ↑   ╲
   │    ╲   vapeur
94 ┤·····●
   │       ╲
   │         ╲   liquide + vapeur
   │           ╲
24 ┤·············●
   │              ╲
   │               ╲   liquide
   └─────────────────────→ temps
```

Pour deux constituants indépendants et deux phases, la variance vaut $2+2-2$ avant fixation de la pression. **Il reste un degré de liberté à pression imposée.** La température fixe alors les deux compositions. Le titre global détermine les proportions des phases. La condensation s’étend sur un intervalle de température, sans palier.

> [!PIEGE]
> Le titre de 70 % concerne l’ensemble du système fermé. Au début de la condensation, c’est le titre de la vapeur. À la fin, c’est celui du liquide. Confondre les deux compositions pendant la condensation conduirait à tracer à tort un palier de corps pur.

### Q6

> [!INDICATION]
> Ajouter progressivement de l’ammoniac à l’eau revient à se déplacer sur une horizontale. De quel côté part-on et quelle courbe rencontre-t-on en premier ?

> [!INDICATION]
> Écrire le titre en eau comme un rapport de masses. Sur une horizontale de température plus élevée, comparer la composition du liquide et celle de la vapeur.

#### Solution

À 20 °C, la solution saturée, à la limite d’apparition de vapeur, a un titre massique en eau $w_\ell\simeq0{,}68$ sur la courbe inférieure. Ainsi

$$m_{\mathrm{NH_3,max}}=m_{\mathrm{eau}}\frac{1-w_\ell}{w_\ell}$$

$$\boxed{m_{\mathrm{NH_3,max}}\simeq4{,}7\times10^2\ \mathrm{g}}$$

Sur la figure 2, entre 20 et 40 °C, la fraction massique d’ammoniac dans le liquide saturé passe d’environ 32 % à 21 %, alors que sa fraction molaire dans la vapeur varie peu, de 0,96 à 0,93 environ. Sa pression partielle reste donc proche de 1 bar. Dans un modèle de dissolution où l’activité de l’ammoniac dissous est proportionnelle à sa fraction molaire, la constante de dissolution est proportionnelle au rapport des fractions molaires liquide et vapeur à pression totale fixée. Ce rapport passe d’environ 0,35 à 0,24. Sa diminution confirme, dans ce modèle, le caractère **exothermique** de la dissolution.

> [!METHODE]
> Une vérification numérique consiste à reformer le titre avec la masse trouvée. Sur environ 1 470 g de solution, 1 000 g d’eau représentent bien 68 %. La lecture voisine de 32 % pour l’ammoniac se rapporte à la solution entière.

## I.A.3) Unité industrielle de synthèse de l’éthanolamine

### Q7

> [!INDICATION]
> Le point d’ébullition de l’ammoniac pur sous un bar se lit à l’une des extrémités de la figure 2. Exploiter l’enthalpie de vaporisation pour changer de température.

> [!INDICATION]
> Considérer l’équilibre de vaporisation d’un corps pur, puis utiliser une hypothèse sur la solution pour relier la pression de première bulle aux pressions de vapeur saturante.

#### Solution

On suppose la vapeur parfaite, le volume molaire du liquide négligeable devant celui de la vapeur et l’enthalpie de vaporisation constante. Pour l’ammoniac pur, on lit $T_0\simeq238\ \mathrm{K}$ sous $P_0=1\ \mathrm{bar}$ sur la figure 2. Pour la vaporisation du corps pur, $K^\circ=P^\ast/P^\circ$ dans ce modèle. La loi de van ’t Hoff intégrée donne

$$\ln\frac{P_{\mathrm{NH_3}}^\ast(T)}{P_0}=\frac{\Delta_{\mathrm{vap}}H^\circ}{R}\left(\frac1{T_0}-\frac1T\right)$$

$$P_{\mathrm{NH_3}}^\ast(398\,\mathrm{K})\simeq58\ \mathrm{bar}$$

En inversant cette relation, on estime que l’ammoniac pur bout vers 411 K sous 70 bar, au-dessus de 125 °C. Pour l’eau, $P_{\mathrm{H_2O}}^\ast(398\,\mathrm{K})<70\ \mathrm{bar}$ puisque, sous 70 bar, elle bout à 285 °C.

On suppose en outre le liquide idéal. Pour chaque constituant $i$, on prend pour référence le corps pur à l’équilibre liquide-vapeur à la température $T$. Par rapport à ce potentiel chimique commun, les écarts sont $RT\ln x_i$ dans le liquide et $RT\ln(p_i/P_i^\ast)$ dans la vapeur, en négligeant l’effet de la pression sur le liquide. L’équilibre à l’apparition de la première bulle donne

$$p_i=x_iP_i^\ast$$

La somme des deux pressions partielles est

$$P_{\mathrm{bulle}}=x_{\mathrm{NH_3}}P_{\mathrm{NH_3}}^\ast+(1-x_{\mathrm{NH_3}})P_{\mathrm{H_2O}}^\ast$$

Avec $x_{\mathrm{NH_3}}=790/(790+140)$, soit 0,849, on obtient une borne supérieure voisine de 60 bar. **À 125 °C et 70 bar, le modèle prévoit donc une alimentation liquide.** L’extrapolation à haute pression reste approchée.

> [!PIEGE]
> Le caractère liquide de chaque corps pur pris séparément constitue un indice. Pour conclure sur le mélange, il faut aussi faire une hypothèse sur les interactions entre constituants. La moyenne pondérée employée ici découle de la loi de Raoult et porte sur les fractions molaires.

**Rappel de cours — système ouvert.** En régime permanent, le contenu du réacteur reste constant au cours du temps. Pour chaque espèce, le débit sortant est la somme du débit entrant et du débit net de production par réaction. Ce dernier est le produit du coefficient stœchiométrique algébrique par le débit d’avancement.

### Q8

> [!INDICATION]
> Comparer les variations de débits molaires, espèce par espèce. Chercher le réactif limitant avant de qualifier la conversion.

#### Solution

L’ammoniac ouvre l’époxyde. Le bilan principal dans le liquide est

$$\boxed{\mathrm{C_2H_4O}+\mathrm{NH_3}\longrightarrow\mathrm{HOCH_2CH_2NH_2}}$$

Le débit d’ammoniac diminue de $100\ \mathrm{kmol\,h^{-1}}$, celui d’éthanolamine augmente d’autant et celui d’eau est inchangé. Le débit sortant d’oxyde d’éthylène est négligeable. **La conversion du réactif limitant est pratiquement totale**, l’ammoniac étant en excès.

### Q9

> [!INDICATION]
> Choisir comme système le fluide qui traverse le réacteur en une heure. Que devient le bilan d’enthalpie en régime permanent adiabatique ?

> [!INDICATION]
> Imaginer un chemin en deux étapes en séparant la transformation chimique à température fixée et la variation de température à composition fixée.

#### Solution

En régime permanent adiabatique, sans travail utile et en négligeant les variations d’énergies cinétique et potentielle, les débits d’enthalpie entrant et sortant sont égaux. On décompose la transformation en réaction à la température d’entrée puis échauffement du mélange formé.

$$\dot\xi\,\Delta_{\mathrm{r}} H^\circ+\dot m\,C_{\mathrm{moy}}(T_{\mathrm{s}}-T_{\mathrm{e}})=0$$

$$T_{\mathrm{s}}-T_{\mathrm{e}}=-\frac{\dot\xi\,\Delta_{\mathrm{r}} H^\circ}{\dot m\,C_{\mathrm{moy}}}$$

Avec $\dot\xi\simeq10^5\ \mathrm{mol\,h^{-1}}$ et $\dot m C_{\mathrm{moy}}\simeq10^5\ \mathrm{kJ\,h^{-1}\,K^{-1}}$, l’élévation vaut 55 K.

$$\boxed{\theta_{\mathrm{s}}\simeq180\ ^\circ\mathrm{C}}$$

La réaction exothermique échauffe sensiblement le liquide. L’hypothèse isotherme de la comparaison qui suit est donc une idéalisation distincte.

> [!PIEGE]
> L’enthalpie donnée est rapportée à la mole de réaction, les débits du tableau à la kilomole et la capacité thermique au kilogramme. Dans le bilan horaire, chaque terme doit donner des kilojoules par heure. Le signe de l’échauffement permet ensuite de contrôler celui du bilan.

### Q10

> [!INDICATION]
> Relever dans le texte anglais les mots décrivant le mouvement du fluide. Relier la géométrie et la durée de séjour aux deux risques évoqués en aval et dans le réacteur.

#### Solution

Le procédé est **continu**, avec alimentation et soutirage simultanés. Le tube de 3 m sur 0,30 m est modélisé par un **réacteur à écoulement piston**. Chaque tranche est homogène transversalement et avance sans rétromélange axial.

La réaction rapide permet un faible volume. Un temps de séjour bien défini évite la sortie prématurée d’époxyde corrosif et permet de limiter les réactions successives de la monoéthanolamine en di- puis triéthanolamine. Un grand excès d’ammoniac favorise également le premier produit.

### Q11

> [!INDICATION]
> Dans un des modèles, la vitesse se calcule partout avec la même concentration. Dans l’autre, suivre une petite tranche de fluide pendant toute la traversée.

> [!INDICATION]
> Écrire d’une part « entrée moins sortie moins consommation », d’autre part l’équation différentielle d’une cinétique d’ordre un. Ramener chaque résultat à la fraction consommée.

#### Solution

On suppose le débit volumique $D$ constant et on note $x=V/D$ le temps de passage. Dans le RPAC, la concentration dans tout le réacteur est celle de sortie $C_{\mathrm{s}}$. Le bilan stationnaire sur l’époxyde donne

$$D(C_{\mathrm{e}}-C_{\mathrm{s}})=VkC_{\mathrm{s}}$$

$$\boxed{f(x)=\frac{kx}{1+kx}}$$

Dans le piston, une tranche suit la loi $\mathrm{d}C/\mathrm{d}t=-kC$ depuis $C_{\mathrm{e}}$ pendant la durée $x$. Il vient $C_{\mathrm{s}}=C_{\mathrm{e}}\exp(-kx)$ et donc

$$\boxed{g(x)=1-\exp(-kx)}$$

```python
from math import exp

def f(x: float, k: float) -> float:
    return k * x / (1 + k * x)

def g(x: float, k: float) -> float:
    return 1 - exp(-k * x)
```

> [!METHODE]
> Le produit $kx$ est sans dimension. Les deux fonctions doivent s’annuler au temps nul, avoir une pente initiale $k$ et rester entre zéro et un. Ces trois tests détectent une erreur de signe dans l’exponentielle ou une inversion du rapport des concentrations.

### Q12

> [!INDICATION]
> Comparer les fractions restantes. Pour prolonger la lecture de la figure 4 à tout temps positif, utiliser la position de l’exponentielle par rapport à sa tangente à l’origine.

#### Solution

Pour $u=kx$ strictement positif, la convexité de l’exponentielle donne $\mathrm{e}^u>1+u$. Par passage aux inverses puis aux fractions converties,

$$\boxed{g(x)>f(x)}$$

Les deux taux partent de zéro avec la même pente et tendent vers 1. À 500 s, ils valent environ **63 % en piston et 50 % en RPAC**. En piston, l’époxyde est plus concentré à l’amont, ce qui accélère sa consommation. À débit et conversion fixés, le piston est donc plus compact.

**Portée du modèle.** Avec le $k$ de la comparaison, 30 s donneraient environ 5,8 % de conversion en piston. Le texte industriel décrit des réactions très rapides. Le jeu de paramètres choisi pour la figure 4 illustre la comparaison des deux modèles et ne reproduit pas quantitativement le tableau 1.

## I.B — Étude de la capture et du relargage du dioxyde de carbone par des solutions aqueuses basiques

## I.B.1) Suivi par pressiométrie de la capture du dioxyde de carbone par une solution d’éthanolamine

Le premier montage mesure la disparition de gaz à température fixée. Les titrages suivants renseignent sur les espèces qui subsistent en solution. Ces deux observations ne donnent directement ni la même grandeur ni le même type de rendement.

**Rappel de cours — activités.** Un gaz parfait intervient par le rapport de sa pression partielle à la pression standard. Pour un soluté en solution idéale diluée, on utilise le rapport de sa concentration à la concentration standard. Un quotient de réaction ainsi défini est sans dimension.

### Q13

> [!INDICATION]
> Repérer l’atome déficitaire en électrons du $\mathrm{CO_2}$ en examinant la polarité de ses liaisons. Quel site de l’éthanolamine peut lui céder un doublet ?

> [!INDICATION]
> Comparer le nombre de liaisons de l’azote juste après l’attaque à celui du produit. Donner un rôle à la seconde molécule d’amine.

#### Solution

On note $\mathrm{R}$ le groupe $\mathrm{HOCH_2CH_2{-}}$. Le doublet libre de l’azote attaque le carbone électrophile du dioxyde de carbone. Un doublet $\pi$ se déplace vers un oxygène, qui acquiert un troisième doublet libre. Les flèches courbes partent des doublets indiqués à gauche.

```text
R─NH₂:   ↷  C de :O:═C═:O:       π(C═O)  ↷  O de cette liaison
```

$$\mathrm{RNH_2}+\mathrm{CO_2}\rightleftharpoons\mathrm{RNH_2^{+}{-}C(=O){-}O^{-}}$$

Une seconde molécule d’amine capte un proton de l’azote positif, le doublet de la liaison rompue revenant sur cet azote.

```text
R─NH₂:   ↷  H de R─NH₂⁺─C(═O)─O⁻     σ(N⁺─H)  ↷  N⁺
```

$$\mathrm{RNH_2^{+}{-}C(=O){-}O^{-}}+\mathrm{RNH_2}\rightleftharpoons\mathrm{RNH{-}C(=O){-}O^-}+\mathrm{RNH_3^+}$$

On obtient **un carbamate et un ammonium pour deux amines consommées**.

> [!METHODE]
> Après la première étape, compter quatre liaisons sur l’azote et une seule sur l’oxygène qui a reçu le doublet. Les deux charges opposées donnent bien une espèce neutre. La déprotonation laisse ensuite une paire d’ions de charges opposées.

### Q14

> [!INDICATION]
> Établir un bilan sur le gaz injecté. Les volumes pertinents pour compter les molécules avant et après l’injection sont-ils les mêmes ?

> [!INDICATION]
> Écrire la loi de Dalton en isolant les gaz qui occupaient déjà l’erlenmeyer. Le capteur mesure une pression totale.

#### Solution

Le volume gazeux libre est $V_g\simeq260\ \mathrm{mL}$. À température et volume constants, les pressions partielles des gaz initialement présents sont supposées inchangées. La pression partielle du dioxyde de carbone résiduel est donc $P-P_i$, soit 27 hPa.

Pour des gaz parfaits à 294,15 K et un volume injecté $V_i$ de 60 mL,

$$n_i=\frac{P_iV_i}{RT}$$

$$n_i\simeq2{,}466\ \mathrm{mmol}$$

$$n_g=\frac{(P-P_i)V_g}{RT}$$

$$n_g\simeq0{,}287\ \mathrm{mmol}$$

La solution capte environ 2,18 mmol de gaz.

$$\eta=1-\frac{(P-P_i)V_g}{P_iV_i}$$

$$\boxed{\eta\simeq88{,}4\,\%}$$

> [!PIEGE]
> Si aucun gaz ne se dissolvait, l’augmentation de pression serait $P_iV_i/V_g$, soit environ 232 hPa. Les 27 hPa observés représentent environ 12 % de cette hausse. Ce calcul de contrôle retrouve directement la fraction de gaz restée libre.

### Q15

> [!INDICATION]
> Construire un tableau d’avancement à partir de la quantité captée. Vérifier le coefficient stœchiométrique de l’amine libre.

> [!INDICATION]
> Écrire le quotient en activités, en distinguant le réactif gazeux des trois solutés. Quels facteurs de volume se simplifient ?

#### Solution

Dans le modèle (I.2), la quantité captée est l’avancement $\xi$. Sur les $n_0=50{,}0\ \mathrm{mmol}$ d’amine initiales, il en reste $n_0-2\xi$. Chacun des ions formés est présent en quantité $\xi$. En assimilant les activités des solutés à leurs concentrations réduites,

$$Q_{\mathrm{r},\mathrm{eq}}=\frac{[\mathrm{RNH_3^+}][\mathrm{RNHCOO^-}]}{[\mathrm{RNH_2}]^2}\frac{P^\circ}{p_{\mathrm{CO_2}}}$$

$$Q_{\mathrm{r},\mathrm{eq}}=\left(\frac{\xi}{n_0-2\xi}\right)^2\frac{P^\circ}{P-P_i}$$

Avec une pression standard de 1 bar et une pression partielle de 0,027 bar,

$$\boxed{Q_{\mathrm{r},\mathrm{eq}}\simeq8{,}4\times10^{-2}}$$

C’est la valeur de $K^\circ$ à 294,15 K.

**Vérification par les concentrations.** Dans 100,0 mL, chaque ion se trouve à environ $0{,}0218\ \mathrm{mol\,L^{-1}}$ et l’amine restante à $0{,}456\ \mathrm{mol\,L^{-1}}$. Le carré de leur rapport est voisin de 0,00228. La division par la pression réduite du gaz donne le quotient sans dimension.

### Q16

> [!INDICATION]
> Chercher deux grandeurs à placer en abscisse et en ordonnée pour obtenir une pente directement proportionnelle à l’enthalpie de réaction.

#### Solution

À l’équilibre, $Q_{\mathrm{r},\mathrm{eq}}=K^\circ(T)$. En tenant l’enthalpie standard de réaction pour constante, on cherche la pente de la droite de van ’t Hoff.

$$\ln Q_{\mathrm{r},\mathrm{eq}}=-\frac{\Delta_{\mathrm{r}} H^\circ}{R}\frac1T+C$$

Pour les six mesures du tableau 2, la régression linéaire, températures en kelvins, donne

$$\ln Q_{\mathrm{r},\mathrm{eq}}\simeq\frac{7{,}886\times10^3\ \mathrm{K}}{T}-29{,}59$$

$$\boxed{\Delta_{\mathrm{r}} H^\circ\simeq-65{,}6\ \mathrm{kJ\,mol^{-1}}}$$

La capture est **exothermique**. Le chauffage diminue sa constante d’équilibre et favorise le relargage du gaz.

> [!METHODE]
> Les valeurs de température du tableau sont en degrés Celsius. Ajouter 273,15 avant de prendre l’inverse, utiliser le logarithme népérien et vérifier le signe de la pente. Ici le quotient et l’inverse de la température diminuent ensemble. La pente est positive et l’enthalpie négative.

**Choix de la série.** La question fait suite au tableau 2. Si l’on ajoute aux six mesures le point à 21 °C calculé en Q15, la pente devient voisine de $8{,}53\times10^3\ \mathrm{K}$, soit une enthalpie d’environ $-71\ \mathrm{kJ\,mol^{-1}}$. Ce premier point dépend notamment du volume intérieur approximatif de l’erlenmeyer. Le signe et l’interprétation thermique sont inchangés.

## I.B.2) Suivi par titrage de la capture et du relargage de dioxyde de carbone par différentes solutions basiques

**Rappel de cours — titrage par un acide fort.** À chaque étape quantitative, la quantité d’acide ajoutée s’obtient en multipliant sa concentration par le volume versé. Une courbe peut présenter plusieurs inflexions. Associer chacune à un bilan chimique avant d’utiliser le volume correspondant.

### Q17

> [!INDICATION]
> À deux mesures consécutives, associer une pente et une abscisse représentative de l’intervalle.

> [!INDICATION]
> Regarder le signe de la pente dans le saut de pH. L’indice de la pente extrême doit être utilisé dans la liste d’abscisses qui lui correspond.

#### Solution

On attribue à chaque milieu d’intervalle la pente de la sécante correspondante. Les volumes sont strictement croissants. Comme l’ajout d’acide fait décroître le pH, la chute la plus marquée correspond au **minimum de la dérivée**.

```python
def derive(V: list, pH: list) -> (list, list):
    milieux = []
    pentes = []
    for i in range(len(V) - 1):
        ecart = V[i + 1] - V[i]
        milieux.append((V[i + 1] + V[i]) / 2)
        pentes.append((pH[i + 1] - pH[i]) / ecart)
    return milieux, pentes

def volequiv(V: list, dpH: list) -> float:
    return V[dpH.index(min(dpH))]
```

> [!PIEGE]
> Avec $n$ mesures, la méthode des sécantes consécutives produit $n-1$ valeurs. L’appel `volequiv(*derive(V2, PH2))` utilise les deux listes raccourcies. Passer la liste brute `V2` à la place de celle des milieux déplacerait le volume d’un demi-pas.

### Q18

> [!INDICATION]
> Comparer la quantité initiale de soude au nombre maximal de protons que pourrait céder la quantité de dioxyde de carbone injectée après hydratation.

> [!INDICATION]
> Dresser la liste des bases restant après capture, puis suivre la protonation du carbone minéral à pH décroissant.

#### Solution

Les 20 mL de soude contiennent environ 10 mmol d’ions hydroxyde. La capture de la totalité des 2,47 mmol de gaz en consommerait moins de 5 mmol selon

$$\mathrm{CO_2}+2\,\mathrm{HO^-}\longrightarrow\mathrm{CO_3^{2-}}+\mathrm{H_2O}$$

S2 contient donc **des ions hydroxyde en excès et des ions carbonate**. Au cours du titrage, on neutralise les ions hydroxyde et on protone successivement le carbonate puis l’hydrogénocarbonate.

$$\mathrm{HO^-}+\mathrm{H_3O^+}\longrightarrow2\,\mathrm{H_2O}$$

$$\mathrm{CO_3^{2-}}+\mathrm{H_3O^+}\longrightarrow\mathrm{HCO_3^-}+\mathrm{H_2O}$$

$$\mathrm{HCO_3^-}+\mathrm{H_3O^+}\longrightarrow\mathrm{H_2CO_3}+\mathrm{H_2O}$$

L’acide carbonique est en équilibre avec $\mathrm{CO_2(aq)}$ et l’eau. Le dioxyde de carbone peut se dégager.

**Lecture des domaines.** Le couple hydrogénocarbonate/carbonate a pour pKa 10,3 et le couple acide carbonique/hydrogénocarbonate a pour pKa 6,2. Ils rendent compte des zones où le pH varie lentement. Au stade de l’ion amphotère, le pH est voisin de la demi-somme des deux pKa, soit 8,25.

### Q19

> [!INDICATION]
> Le volume de 9,8 mL repère le saut le plus intense. Chercher sur la dérivée un autre accident permettant d’isoler le dosage d’une seule espèce carbonée.

> [!INDICATION]
> Écrire les quantités d’acide cumulées au stade hydrogénocarbonate et au stade acide carbonique. Éliminer la quantité inconnue de soude résiduelle par soustraction.

#### Solution

Au petit minimum de la dérivée de S2 vers $V_b\simeq7{,}5\ \mathrm{mL}$, la soude résiduelle est neutralisée et les carbonates sont convertis en hydrogénocarbonates. Le minimum principal à $V_f=9{,}8\ \mathrm{mL}$ marque la fin de leur protonation.

La différence mesure une mole d’acide par mole de carbone capté dans la prise. Avec $C_A=0{,}100\ \mathrm{mol\,L^{-1}}$,

$$n_{\text{capté}}=\frac{V_{\mathrm{solution}}}{V_{\mathrm{prise}}}\,C_A(V_f-V_b)$$

$$n_{\text{capté}}\simeq2{,}30\ \mathrm{mmol}$$

Le volume de solution est 20 mL et celui de la prise 2,0 mL. La quantité de gaz injectée est celle de Q14.

$$\eta_{\mathrm{soude}}=\frac{n_{\text{capté}}}{n_i}$$

$$\boxed{\eta_{\mathrm{soude}}\simeq93\,\%}$$

Les captures sont du même ordre, celle de la soude étant ici un peu supérieure aux 88 % de Q14. La lecture de $V_b$ est approchée et les volumes de solution diffèrent.

**Détail du bilan.** Si $h$ et $c$ désignent les quantités d’hydroxyde et de carbonate dans les 2,0 mL prélevés, les deux volumes vérifient

$$C_A V_b=h+c$$

$$C_A V_f=h+2c$$

On retrouve $c\simeq0{,}230\ \mathrm{mmol}$ et $h\simeq0{,}520\ \mathrm{mmol}$. Les 5,2 mL représentent le volume stœchiométrique formel associé à l’hydroxyde résiduel. Ils situent la zone du faible épaulement où coexistent les réactions de protonation. Les deux équivalences exploitables pour doser le carbone restent celles de 7,5 et 9,8 mL.

> [!PIEGE]
> Les 20 mL d’eau ajoutés au bécher diluent l’échantillon sans modifier les quantités titrées. Le facteur dix provient du rapport entre le volume de solution soumis au gaz et la prise d’essai.

### Q20

> [!INDICATION]
> Pour chaque base, prendre les courbes 1 et 2 comme témoins. Comparer la courbe 3 aux deux témoins au même volume d’acide, avant l’excès de titrant.

#### Solution

Après reflux, **S3 reste voisine de S2** et éloignée de S1, notamment dans la zone tampon des carbonates. La soude ne relargue guère le dioxyde de carbone dans ces conditions.

**E3 se rapproche nettement de E1**, avec des pH supérieurs à ceux de E2 avant l’équivalence. Le chauffage libère une fraction importante du dioxyde de carbone et régénère l’éthanolamine. L’écart résiduel entre E3 et E1 empêche de conclure à une régénération totale.

> [!METHODE]
> La superposition des courbes après l’équivalence est peu informative. Une fois le titrant en excès, il impose l’essentiel du pH. La comparaison est plus discriminante dans la zone où la solution initiale tamponne encore l’ajout d’acide.

### Q21

> [!INDICATION]
> Suivre la forme majoritaire du carbone quand le pH devient très inférieur au premier pKa. Dans le cas du carbamate, envisager l’acide carbamique.

> [!INDICATION]
> Reprendre l’observation faite au reflux en Q20. Après le dégagement, dresser l’inventaire des espèces présentes afin de savoir si la solution peut être directement réutilisée.

#### Solution

**Oui, une acidification suffisante permet de récupérer le dioxyde de carbone dans les deux cas.** Après neutralisation de la base libre, à un pH nettement inférieur à 6,2, le carbonate est protoné jusqu’à la forme acide. Le bilan en solution s’écrit

$$\mathrm{CO_3^{2-}}+2\,\mathrm{H_3O^+}\longrightarrow\mathrm{CO_2(aq)}+3\,\mathrm{H_2O}$$

Pour l’éthanolamine, la protonation du carbamate conduit à l’acide carbamique, qui se décarboxyle. En excès d’acide, le bilan est

$$\mathrm{RNHCOO^-}+2\,\mathrm{H_3O^+}\longrightarrow\mathrm{RNH_3^+}+\mathrm{CO_2(aq)}+2\,\mathrm{H_2O}$$

Le dioxyde de carbone dissous peut ensuite passer dans la phase gazeuse.

$$\mathrm{CO_2(aq)}\rightleftharpoons\mathrm{CO_2(g)}$$

Le chauffage à reflux facilite ce dégazage tout en condensant la vapeur d’eau. Le gaz peut alors être recueilli. Cette récupération consomme de l’acide et laisse la base neutralisée. Sa réutilisation exige une régénération supplémentaire.

## I.B.3) Étude d’une unité de capture de dioxyde de carbone sur un site industriel

La régénération conditionne l’intérêt du procédé industriel. Il faut également examiner la tenue des matériaux en contact avec la solution.

**Rappel de cours — corrosion.** Une oxydation métallique est couplée à une réduction qui consomme les électrons libérés. Le diagramme potentiel-pH compare des domaines de stabilité. Les courbes intensité-potentiel renseignent sur les vitesses de transfert.

### Q22

> [!INDICATION]
> Construire le trajet de la solution et celui du gaz à partir des observations après reflux. Distinguer l’efficacité de capture de la facilité de recyclage.

#### Solution

Sur le second site, on **chauffe la solution chargée dans une colonne de désorption**. La constante de capture décroît et l’évacuation continue du gaz entretient la dissociation du carbamate. On condense les vapeurs d’eau pour recueillir le dioxyde de carbone, puis on refroidit et recycle la solution d’éthanolamine.

Les deux solutions captent bien le gaz. Seule l’éthanolamine montre ici une régénération thermique appréciable, ce qui évite de consommer de la soude et de l’acide à chaque cycle.

### Q23

> [!INDICATION]
> Séparer la réaction qui produit des électrons de celle qui les consomme. Placer leurs branches avec une même échelle de potentiel.

> [!INDICATION]
> Sur un métal isolé électriquement, quelle condition lie les intensités partielles à un même potentiel ?

#### Solution

En milieu acide désaéré, on envisage les deux demi-réactions

$$\mathrm{M}\longrightarrow\mathrm{M}^{z+}+z\,\mathrm{e}^-$$

$$2\,\mathrm{H_3O^+}+2\,\mathrm{e}^-\longrightarrow\mathrm{H_2}+2\,\mathrm{H_2O}$$

Voici les branches partielles pour un métal attaqué, avec les courants d’oxydation positifs. Les points à la verticale de $E_{\mathrm{corr}}$ ont des ordonnées opposées.

```text
 i
 ↑                             /  oxydation du métal
 │                           /
 │  +i_corr · · · · · · · · ●
 │                       __/┊
 │                 _____/   ┊
 ├───────────────●──────────┼────────────●────────→ E
 │              E_M       E_corr  ______/ E_H
 │                          ┊ ___/
 │  −i_corr · · · · · · · · ●/
 │                        /
 │                      /  réduction des ions oxonium
```

$E_M$ et $E_H$ sont les potentiels d’équilibre des deux couples. Au potentiel mixte, en circuit ouvert,

$$i_{\mathrm{a}}(E_{\mathrm{corr}})+i_{\mathrm{c}}(E_{\mathrm{corr}})=0$$

$$i_{\mathrm{corr}}=i_{\mathrm{a}}(E_{\mathrm{corr}})$$

$$\boxed{i_{\mathrm{corr}}>0}$$

Le courant extérieur est nul alors que le métal se dissout. Le potentiel mixte est alors compris entre $E_M$ et $E_H$. L’attaque est observable si les surtensions permettent des courants partiels appréciables à un même potentiel.

> [!METHODE]
> Sur des courbes signées, les deux points du potentiel de corrosion sont symétriques par rapport à l’axe horizontal. Si l’on retourne la branche cathodique pour tracer sa valeur absolue, l’intersection avec la branche anodique donne le même potentiel et la valeur du courant de corrosion.

### Q24

> [!INDICATION]
> Lire la pente de la frontière inférieure de stabilité de l’eau puis repérer le changement de forme du fer(II) quand le pH augmente.

> [!INDICATION]
> Dans la formule de Nernst, distinguer la concentration totale de fer dissous et l’activité de l’espèce réellement engagée dans le couple.

#### Solution

**(a) La basicité seule n’explique pas l’accélération.** À 298 K sous 1 bar de dihydrogène, le potentiel du couple de l’eau décroît d’environ 59 mV par unité de pH. La réduction des protons devient moins favorable face au couple $\mathrm{Fe^{2+}/Fe}$. Au-delà de pH 7,5 environ, le diagramme fourni prévoit en outre $\mathrm{Fe(OH)_2(s)}$ pour le fer(II), avec possibilité d’un dépôt protecteur. Une oxydation en hydroxyde reste thermodynamiquement possible. Vers pH 11, par exemple, la droite de dégagement de dihydrogène passe près de −0,65 V, légèrement au-dessus de la frontière du fer métallique, voisine de −0,71 V.

$$\mathrm{Fe}+2\,\mathrm{H_2O}\longrightarrow\mathrm{Fe(OH)_2(s)}+\mathrm{H_2}$$

Le faible écart entre ces deux droites presque parallèles ne croît pas sensiblement quand le pH augmente.

**(b) La complexation peut l’expliquer.** À teneur totale en fer(II) donnée, l’éthanolamine diminue l’activité des ions libres. Or

$$E_{\mathrm{Fe^{2+}/Fe}}=E^\circ_{\mathrm{Fe^{2+}/Fe}}+\frac{RT}{2F}\ln a_{\mathrm{Fe^{2+}}}$$

Ce potentiel s’abaisse. À cinétique de transfert comparable, la branche anodique se déplace vers les potentiels plus faibles et le courant de corrosion peut augmenter. À potentiel d’oxydant fixé, la dissolution du fer est favorisée et la précipitation de l’hydroxyde peut être retardée. L’oxydant peut être l’eau ou le dioxygène dissous. La vitesse effective dépend aussi de la cinétique interfaciale.

**Effet quantitatif de la complexation.** À 298 K, abaisser d’un facteur dix l’activité du fer(II) libre déplace le potentiel du couple d’environ $-0{,}059/2$ volt, soit −30 mV. Le facteur deux vient du nombre d’électrons échangés. Le diagramme sans ligand ne décrit donc plus directement la solution complexante.

## Partie II — Synthèse du (+/-)-Kempène-2

## II.A — Étude de la réaction d’hydroboration des alcènes

## II.A.1) Régiosélectivité de la réaction d’hydroboration des alcènes

Les expériences du tableau 3 font varier successivement l’alcène, les effets électroniques d’un substituant éloigné et le réactif boré. La comparaison est particulièrement probante quand un seul facteur change.

**Rappel de cours — sélectivité.** Deux régioisomères diffèrent par la position d’une liaison. Sous contrôle cinétique, les proportions traduisent la compétition entre les vitesses de formation des produits. Le produit majoritaire peut être identifié par la barrière d’activation la plus faible.

### Q25

> [!INDICATION]
> Compter les électrons de valence du bore et des trois hydrogènes, puis chercher le nombre de domaines électroniques autour de l’atome central.

#### Solution

Le bore possède trois électrons de valence. Les six électrons de valence de la molécule forment trois doublets liants.

```text
         H
         |
         B
       /   \
      H     H
```

Le bore n’a aucun doublet libre et présente une lacune électronique. Le type VSEPR $\mathrm{AX_3}$ donne une **géométrie trigonale plane**, avec des angles de 120°. L’orbitale $2p$ vacante est perpendiculaire au plan.

> [!PIEGE]
> Le bore de la molécule étudiée n’est entouré que de six électrons. Créer un doublet libre pour compléter son octet introduirait des électrons que le décompte de valence ne fournit pas.

### Q26

> [!INDICATION]
> Comparer d’abord le nombre d’hydrogènes portés par chacun des deux carbones vinyliques. Dans l’expérience 3, qu’est-ce qui différencie encore les deux sites ?

#### Solution

Dans l’hex-1-ène, le bore se fixe à 94 % sur le carbone terminal $a$. Quand le carbone $b$ porte deux groupes alkyle (expérience 2), la proportion atteint 99 %. Dans l’expérience 3, chaque carbone vinylique porte un hydrogène. Le côté méthyle reste préféré au côté tert-butyle, mais seulement à 58 %.

**Le bore se fixe préférentiellement sur le carbone le moins substitué et le plus accessible.** La différence de substitution est ici plus discriminante que la seule taille des deux groupes d’un alcène disubstitué.

### Q27

> [!INDICATION]
> Le groupe en para est éloigné du site de réaction. Examiner son influence sur la délocalisation d’une charge partielle dans le groupe styryle.

> [!INDICATION]
> Pour une liaison en cours de formation entre le bore et le carbone terminal, sur quel autre carbone la densité électronique diminue-t-elle ?

#### Solution

Dans les trois styrènes, $a$ est terminal et $b$ benzylique. La proportion de bore en $a$ passe de 81 % pour le styrène à 93 % pour le dérivé para-méthoxylé. Elle tombe à 66 % pour le dérivé para-trifluorométhylé.

Lors de la formation de la liaison entre $a$ et le bore électrophile, une charge positive partielle se développe en $b$. L’effet mésomère donneur de $\mathrm{OMe}$ stabilise cette polarisation par conjugaison avec le noyau aromatique. L’effet inductif attracteur de $\mathrm{CF_3}$ la défavorise. **La régiosélectivité a donc aussi une origine électronique.**

> [!METHODE]
> Dessiner les formes mésomères limites d’un cation benzylique pour comprendre la polarisation de l’état de transition. L’une porte la charge au carbone para, où un méthoxy peut donner un doublet. Ce raisonnement sur les charges partielles ne suppose aucune étape de formation d’un carbocation libre.

### Q28

> [!INDICATION]
> Le substrat reste identique. Comparer l’environnement immédiat du bore dans les deux réactifs avant d’interpréter les proportions.

#### Solution

Sur le même chlorure d’allyle, la proportion de bore sur le carbone terminal passe de 60 % avec $\mathrm{BH_3}$ à 99 % avec le 9-BBN. **L’encombrement du réactif boré renforce la sélection du site le plus dégagé**, à structure de l’alcène inchangée.

### Q29

> [!INDICATION]
> Identifier le donneur et l’accepteur du doublet dans l’interaction avec l’orbitale vide du bore.

#### Solution

L’alcène donne des électrons à l’orbitale vacante du bore. Il faut donc considérer **la plus haute orbitale occupée (HO) de l’alcène**, de caractère $\pi$ sur la double liaison.

### Q30

> [!INDICATION]
> Pour chaque colonne du tableau 4, prédire le site d’interaction le plus favorable puis vérifier la prédiction dans le tableau 3.

> [!INDICATION]
> Traiter séparément les données où les deux coefficients sont proches. Distinguer la prévision du site préféré de celle du rapport exact des quantités.

#### Solution

Dans l’hypothèse d’un recouvrement local prépondérant entre la HO et la BV du borane, le bore doit se lier au carbone de plus grand coefficient en valeur absolue dans la HO.

| Expériences | Prévision du tableau 4 | Résultat |
|---|---|---|
| 1, 2, 4, 5, 6, 7 | Coefficient plus grand sur $a$ | $a$ majoritaire |
| 3 | 0,407 sur $b$ contre 0,391 sur $a$ | $a$ faiblement majoritaire, 58 % |

Pour les styrènes, le rapport des modules en $a$ et $b$ est le plus grand dans l’expérience 5 et le plus petit dans la 6, comme la sélectivité. **L’interaction frontalière rend compte d’une tendance, sans suffire à elle seule.** L’écart entre les deux coefficients est faible en 3 et la gêne du tert-butyle défavorise l’accès à $b$. Les expériences 7 et 8 confirment l’importance du réactif boré.

**Contrôle sur une série comparable.** Pour les expériences 4, 5 et 6, les rapports des modules des coefficients sur $a$ et $b$ sont respectivement proches de 2,0, 2,9 et 1,6. Leur classement est instructif. Les modules seuls ne donnent ni les géométries d’approche ni les énergies d’activation nécessaires pour calculer les proportions exactes.

## II.A.2) Stéréosélectivité de la réaction d’hydroboration des alcènes

**Rappel de cours — stéréochimie et RMN.** Deux énantiomères ont le même spectre dans un solvant achiral. Deux diastéréoisomères peuvent avoir des couplages différents. La relation de Karplus fait intervenir l’angle dièdre entre les liaisons aux deux protons vicinaux. Le marquage isotopique permet ici d’identifier ces deux protons.

### Q31

> [!INDICATION]
> Suivre les isotopes de chaque réactif jusqu’au produit en privilégiant le même site pour la liaison au bore. Combien de voisins différents possède chaque carbone de l’ancienne double liaison ?

> [!INDICATION]
> Garder le squelette carboné dans le plan et inverser les liaisons avant et arrière sur un centre à la fois. Chercher si la molécule possède un élément de symétrie interne.

#### Solution

Dans les deux séries, le produit majoritaire a pour squelette $\mathrm{Cy_2B{-}C_1HD{-}C_2HD{-}Bu}$, où Bu désigne le groupe butyle linéaire. Les centres 1 et 2 sont tous deux stéréogènes et les extrémités diffèrent.

Dans ces vues de Cram, le squelette en zigzag est dans le plan. Le symbole ▲ indique une liaison vers l’observateur et ⋮ une liaison en arrière.

```text
     A                                 A′
 Cy₂B       ▲H  ⋮D                 Cy₂B       ▲D  ⋮H
     \        \ /                      \        \ /
      C1 ──── C2                        C1 ──── C2
     / \        \                      / \        \
   ▲H  ⋮D        Bu                  ▲D  ⋮H        Bu

     B                                 B′
 Cy₂B       ▲D  ⋮H                 Cy₂B       ▲H  ⋮D
     \        \ /                      \        \ /
      C1 ──── C2                        C1 ──── C2
     / \        \                      / \        \
   ▲H  ⋮D        Bu                  ▲D  ⋮H        Bu
```

Au centre 1, les priorités décroissent de $\mathrm{C}_2$ au bore, puis à D et H. Au centre 2, le carbone de Bu, lié à C, H, H, devance $\mathrm{C}_1$, lié à B, D, H. Viennent ensuite D et H.

| Dessin | Configuration en 1 | Configuration en 2 |
|---|---|---|
| A | $R$ | $S$ |
| A′ | $S$ | $R$ |
| B | $R$ | $R$ |
| B′ | $S$ | $S$ |

**A et A′ sont énantiomères, de même que B et B′.** Deux structures prises dans des paires différentes sont diastéréoisomères.

> [!PIEGE]
> La masse du deutérium intervient pour départager deux isotopes d’un même élément. Un carbone reste prioritaire devant D. Au centre 2, la comparaison suivante oppose le numéro atomique du carbone à celui du bore. Il faut donc bien placer la chaîne butyle avant le carbone 1.

### Q32

> [!INDICATION]
> Regarder le long de la liaison entre les deux centres marqués. Minimiser simultanément les interactions d’éclipse et celles entre les deux groupes encombrants.

#### Solution

On regarde A de $\mathrm{C}_1$ vers $\mathrm{C}_2$. Les groupes les plus volumineux, $\mathrm{BCy_2}$ et Bu, sont **anti dans une conformation décalée**.

```text
                   BCy₂
                     |
          D₂  \      |      /  H₂
               \     |     /
                (    ●    )
                   /   \
                 /   |   \
               D₁    |    H₁
                     Bu
```

Les trois liaisons avant pointent vers 12 h, 4 h et 8 h pour le groupe boré, H₁ et D₁. À l’arrière, H₂, Bu et D₂ occupent respectivement 2 h, 6 h et 10 h.

> [!METHODE]
> Une rotation autour de la liaison simple modifie simultanément les trois directions du carbone arrière. Échanger seulement deux groupes arrière change la configuration de ce carbone et conduit à un diastéréoisomère.

### Q33

> [!INDICATION]
> Placer dans la même conformation les deux produits qui ne diffèrent que par un centre. Mesurer l’angle entre les deux liaisons aux protons observables.

> [!INDICATION]
> Comparer le classement des couplages attendus à celui des mesures. Vérifier si une lecture quantitative est possible.

#### Solution

Dans A et A′, les deux protons font un angle de 60° en valeur absolue. L’échange de H₂ et D₂ conduit à B ou B′, où les deux protons sont à 180°. La courbe de Karplus donne un couplage plus grand pour les protons anti que pour les protons gauches.

| Mélange racémique | Couplage mesuré | Position des H | Composition équimolaire |
|---|---|---|---|
| **3** | 3,6 Hz | gauche | **A et A′**, $(1R,2S)$ et $(1S,2R)$ |
| **4** | 12,4 Hz | anti | **B et B′**, $(1R,2R)$ et $(1S,2S)$ |

La figure 10 donne environ 2 Hz à 60° et 10 Hz à 180°. Les deux valeurs mesurées s’écartent de ces lectures, et 12,4 Hz dépasse même le maximum de la courbe. L’attribution repose donc sur le classement des couplages, plus faible pour la paire gauche et plus élevé pour la paire anti.

### Q34

> [!INDICATION]
> Dessiner les deux alcènes E en respectant les priorités CIP sur chaque carbone. Suivre la provenance du noyau ajouté au carbone 2.

> [!INDICATION]
> Essayer successivement une arrivée des deux groupes par la même face et une arrivée par des faces opposées. Confronter les paires de produits obtenues à Q33.

#### Solution

Plaçons $\mathrm{C}_1$ à gauche et son deutérium en haut. Dans E-1, le butyle, prioritaire sur D en 2, est en bas. En ajoutant le bore en 1 et H en 2 tous deux vers l’avant, on obtient $(1R,2S)$, donc un constituant de 3. L’autre face donne son énantiomère. Avec Z-1, l’inversion des groupes en 2 conduit à la paire 4.

Passer de E-1 à E-2 et de $\mathrm{HB(Cy)_2}$ à $\mathrm{DB(Cy)_2}$ échange l’origine de H et D en 2. On prévoit alors 4 pour E-2 et 3 pour Z-2, en accord avec les quatre expériences. Une addition anti inverserait ces attributions. **L’hydroboration est une addition syn, stéréospécifique.**

**Contrôle du marquage.** Dans E-1, les groupes prioritaires sont D en 1 et Bu en 2. Ils sont opposés, donc les deux D sont du même côté de la double liaison avant l’addition. Dans E-2, le D du carbone 2 du produit arrive avec le borane. L’échange H/D au seul centre 2 explique le croisement des résultats.

> [!PIEGE]
> Le mot « racémique » porte sur les proportions des deux énantiomères. La stéréospécificité se juge en comparant les produits des deux géométries initiales E et Z. Ces propriétés sont compatibles.

## II.A.3) Étude cinétique d’une réaction d’hydroboration

## a) Préparation de la solution de disiamylborane

Il faut distinguer la préparation du réactif et le suivi de sa dernière addition. Faire un bilan des liaisons B–H disponibles à la fin de chaque phase de l’expérience.

### Q35

> [!INDICATION]
> L’oxygène du solvant possède des doublets. Examiner aussi ce que deviendrait une liaison bore–hydrogène en présence d’une espèce protique.

#### Solution

Le THF est un **éther aprotique, donneur de doublet**. Son oxygène peut se coordonner au bore déficient en électrons et stabiliser le borane en solution. Il dissout les réactifs organiques. L’absence d’eau évite la consommation des liaisons bore–hydrogène par hydrolyse.

### Q36

> [!INDICATION]
> Convertir les volumes et concentrations en quantités introduites. Déduire le nombre d’alcènes ajoutés par bore.

> [!INDICATION]
> Écrire le 2-méthylbut-2-ène en faisant apparaître les hydrogènes vinyliques. Identifier l’atome de carbone du groupe sia directement relié au bore.

#### Solution

Dans le 2-méthylbut-2-ène, le bore se fixe sur le carbone vinylique portant un hydrogène. On introduit 120 mmol d’alcène pour environ 60,0 mmol de borane. Deux additions donnent deux groupes 3-méthylbutan-2-yle sur le bore, qui conserve une liaison à H.

```text
      ╲   ╲             ╱   ╱
       ●───●─────B─────●───●
      ╱          │          ╲
                 H
```

Les points et les extrémités des segments obliques représentent les carbones de la formule topologique. Le disiamylborane a pour formule condensée **$\mathrm{HB[CH(CH_3)CH(CH_3)_2]_2}$**. Les deux groupes volumineux gênent une troisième addition du même alcène.

> [!METHODE]
> Dans le groupe sia, partir de la liaison au bore et compter les carbones. On doit retrouver deux groupes de cinq carbones, sans perte d’atomes. Les deux atomes d’hydrogène déjà transférés se trouvent sur les deux carbones initialement les plus substitués.

## b) Étude cinétique de la réaction du disiamylborane sur le cyclopentène à 0 °C

### Q37

> [!INDICATION]
> Une analyse différée doit refléter la composition à l’instant du prélèvement. Quelle transformation le 1-décène peut-il subir en présence du réactif encore disponible ?

#### Solution

Le 1-décène offre une double liaison terminale accessible au disiamylborane. Il réalise une **trempe chimique** en consommant le disiamylborane résiduel. L’hydroboration du cyclopentène s’arrête ainsi dans l’échantillon. Le stockage à −78 °C préserve sa composition jusqu’à l’analyse.

> [!PIEGE]
> La présence d’un composé ajouté en quantité fixe avant une chromatographie peut faire penser à un étalon interne. Le 1-décène est lui-même un substrat de l’hydroboration. Pour le traiter comme un étalon inerte, il faudrait démontrer que sa quantité reste constante.

### Q38

> [!INDICATION]
> Comparer les quantités, en tenant compte du rendement de préparation du borane et de la stœchiométrie de son addition.

> [!INDICATION]
> Partir d’une vitesse comportant deux concentrations avec des exposants différents. Utiliser la relation qui subsiste entre les deux concentrations à tout instant.

#### Solution

Le borane introduit représente $2{,}47\times24{,}30$ mmol, soit 60,0 mmol. Deux molécules de 2-méthylbut-2-ène consommées donnent une molécule de disiamylborane. Dans l’hypothèse d’une double addition sélective,

$$n_{\mathrm{HB(sia)_2}}\simeq\frac{0{,}99\times6{,}00\times20{,}00}{2}\ \mathrm{mmol}$$

$$n_{\mathrm{HB(sia)_2}}\simeq59{,}4\ \mathrm{mmol}$$

On ajoute $3{,}00\times20{,}00$ mmol de cyclopentène, soit 60,0 mmol. Dans un volume total supposé additif de 149,8 mL, les concentrations initiales sont respectivement 0,397 et $0{,}401\ \mathrm{mol\,L^{-1}}$.

Le bilan est 1 pour 1. La différence des concentrations reste voisine de $0{,}004\ \mathrm{mol\,L^{-1}}$. Elle représente environ 6 % de la concentration en cyclopentène au dernier point, et moins aux points précédents. **Sur cet intervalle de mesure**, on peut donc assimiler les deux concentrations. En notant $C$ la concentration en cyclopentène, la loi de vitesse à température fixée devient

$$-\frac{\mathrm{d}C}{\mathrm{d}t}\simeq kC^{\alpha+\beta}$$

L’exposant accessible est l’ordre global.

**Rappel de cours.** Pour une réaction équimolaire et de stœchiométrie 1 pour 1, chaque réactif perd la même concentration. Si leurs concentrations initiales coïncident, on peut donc les remplacer par une variable unique. Avec un grand excès d’un des partenaires, on aurait au contraire mesuré principalement l’ordre partiel de l’autre.

**Rappel de cours — lois intégrées.** Avec une seule concentration variable, on sépare les variables dans la loi différentielle. À l’ordre zéro, la concentration décroît linéairement. À l’ordre un, c’est son logarithme qui décroît linéairement. Pour un ordre deux, intégrer la dérivée de l’inverse de la concentration. L’analyse des unités permet de distinguer les constantes de ces trois lois.

### Q39

> [!INDICATION]
> Pour plusieurs ordres simples, chercher quelle fonction de la concentration serait affine en fonction du temps.

> [!INDICATION]
> Comparer les alignements sur les huit points et contrôler l’ordonnée à l’origine à l’aide de la préparation de la solution.

#### Solution

On teste les formes intégrées sur les huit points du tableau 6. Le coefficient de détermination de la régression en fonction du temps vaut

| Ordre testé | Ordonnée | $R^2$ |
|---|---|---|
| 0 | $C$ | 0,849 |
| 1 | $\ln(C/C^\circ)$ | 0,964 |
| 2 | $1/C$ | 0,9985 |

Pour l’ordre 2, l’intégration donne

$$\frac1{C(t)}=\frac1{C_0}+kt$$

Les huit points du tracé de $1/C$ en fonction de $t$ sont presque alignés.

```text
 1/C (L·mol⁻¹)
 16 │                                   ●
 15 │
 14 │
 13 │                            ●
 12 │
 11 │                       ●
 10 │
  9 │                 ●
  8 │
  7 │          ●
  6 │        ●
  5 │     ●
  4 │  ●
  3 │
  2 └───────┬───────┬───────┬───────┬──────→ t (s)
    0     2 000   4 000   6 000   8 000
```

La droite ajustée, avec $t$ en secondes et $C$ en $\mathrm{mol\,L^{-1}}$, est

$$\frac1{C(t)}\simeq2{,}681+1{,}476\times10^{-3}t$$

L’ordonnée à l’origine est voisine des $2{,}50\ \mathrm{L\,mol^{-1}}$ attendus. On retient un **ordre global 2** et

$$\boxed{k(0\ ^\circ\mathrm{C})\simeq1{,}5\times10^{-3}\ \mathrm{L\,mol^{-1}\,s^{-1}}}$$

**Vérification indépendante.** En imposant l’ordonnée initiale $1/C_0$ calculée avec le volume de mélange, on trouve une pente proche de $1{,}51\times10^{-3}\ \mathrm{L\,mol^{-1}\,s^{-1}}$. La différence avec l’ajustement libre est modeste. L’approximation d’équimolarité et la dispersion des mesures justifient de limiter la précision.

> [!PIEGE]
> Un ordre global de deux est compatible avec une étape élémentaire bimoléculaire. L’expérience menée à proportions fixées ne permet pas de déterminer séparément les ordres partiels.

### Q40

> [!INDICATION]
> Compter les liaisons B–H encore disponibles dans le réactif. L’énoncé décrit-il une hydrolyse oxydante dans cette expérience ?

#### Solution

La dernière liaison bore–hydrogène s’additionne sur le cyclopentène symétrique. Le produit est le **cyclopentyldisiamylborane**, de formule $\mathrm{(sia)_2B{-}C_5H_9}$.

```text
             B(sia)₂
                │
                ●
              ╱   ╲
            ●       ●
             ╲     ╱
              ●───●
```

## c) Influence de la taille du cycle

### Q41

> [!INDICATION]
> Ramener les trois constantes à la même puissance de dix. Dans chaque conformation du tableau 8, regarder ce qui se trouve au-dessus puis au-dessous du plan de la double liaison.

#### Solution

Les constantes des cycles à cinq, six et sept carbones sont respectivement proches de $1{,}5\times10^{-3}$, $1{,}3\times10^{-5}$ et $7{,}2\times10^{-3}\ \mathrm{L\,mol^{-1}\,s^{-1}}$. On observe donc

$$\frac{k_7}{k_5}\simeq4{,}9$$

$$\frac{k_5}{k_6}\simeq1{,}1\times10^2$$

**Le cycloheptène réagit le plus vite et le cyclohexène de loin le plus lentement.**

Dans la demi-chaise du cyclohexène, deux parties du cycle font saillie de part et d’autre du plan local de la double liaison. Elles gênent l’approche du disiamylborane sur **les deux faces**. Les dessins des cycles à cinq et sept carbones montrent une face plus dégagée. La flexibilité du grand cycle peut faciliter encore l’approche. Cet effet stérique explique qualitativement la faible réactivité du cyclohexène.

> [!METHODE]
> Une interprétation stérique doit expliquer le minimum marqué pour le cycle à six. Représenter une trajectoire d’approche sur chacune des faces fournit un critère plus précis que le seul comptage des carbones du cycle.

## II.A.4) Conclusion sur l’étude de la réaction d’hydroboration des alcènes

### Q42

> [!INDICATION]
> Rassembler quatre contraintes portant sur le nombre de partenaires, la répartition des charges, l’encombrement et la position relative des groupes ajoutés.

> [!INDICATION]
> Tester si un passage par un intermédiaire ayant une liaison carbone–carbone libre de tourner préserverait la mémoire de la géométrie initiale.

#### Solution

On prend le $(E)$-1,2-dideutérohex-1-ène de Q34 pour suivre à la fois le site d’addition et la position relative des groupes apportés par $\mathrm{BH_3}$. Le doublet $\pi$ attaque le bore par le carbone terminal C₁. Simultanément, le doublet de la liaison B–H forme la liaison entre H et le carbone interne C₂. Les deux flèches appartiennent au même acte élémentaire, avec un **état de transition à quatre centres**.

```text
           (H₂)B───────┬───────H
               ↑       ╰──────╮
               ╰──────╮       ↓
                C₁ ═══╧══════ C₂

             D               D
              ╲             ╱
               C₁ ═══════ C₂
              ╱             ╲
             H               Bu
```

La deuxième vue situe les substituants dans le plan de l’alcène. C₁ porte H et D, tandis que C₂ porte D et Bu. La liaison B–H est polarisée vers H, qui possède un caractère hydrure. L’accès plus facile à C₁ et la stabilisation d’une charge positive partielle sur C₂ favorisent cette orientation.

Le premier produit est $\mathrm{H_2B{-}C_1HD{-}C_2HD{-}Bu}$. B en C₁ et H en C₂ arrivent ensemble vers l’avant ou ensemble vers l’arrière. Comme en Q34, on obtient par addition **syn** les configurations $(1R,2S)$ et $(1S,2R)$. Cette description est compatible avec l’effet de taille des cycles, les résultats isotopiques et l’ordre global 2 mesuré avec le dialkylborane.

```text
Énergie
  ↑                   ‡
  │                 /   \
  │  réactifs _____/     \
  │                       \_____ produit
  └─────────────────────────────────→ coordonnée de réaction
```

Le profil concerté présente **une seule barrière, sans minimum carbocationique**. Les niveaux relatifs des réactifs et du produit sont indicatifs. Le chemin minoritaire passe par un état de transition plus haut. Le monoalkylborane peut encore subir deux additions si l’alcène est en excès.

**Rappel de cours.** Dans une addition concertée, les deux liaisons nouvelles se forment au cours du même acte élémentaire. Leurs degrés de formation au sommet de la barrière peuvent différer. Une liaison carbone–bore déjà bien engagée et un transfert d’hydrogène moins avancé rendent compte de la polarisation mise en évidence sur les styrènes.

## II.B — Synthèse du (+/-)-Kempène-2 à partir de la 2,6-diméthylbenzoquinone 1

Une première cycloaddition crée le squelette bicyclique. On doit différencier les deux fonctions cétones du cycle issu de la quinone. On exploite ensuite deux hydroborations sélectives, puis une Diels–Alder orientée. Les deux dernières fermetures étudiées utilisent les groupes carbonyles et les alcools de **11**.

**Rappel de cours — cycloaddition.** Dans une Diels–Alder, les extrémités d’un diène conjugué en disposition s-cis établissent deux liaisons simples avec le diénophile. La nouvelle double liaison est située entre les carbones internes du diène. L’addition se fait sur une même face de chacun des deux partenaires.

### Q43

> [!INDICATION]
> Repérer le cycle qui apparaît entre les composés 1 et 2. Couper rétrosynthétiquement les deux liaisons simples créées et replacer les doubles liaisons du partenaire manquant.

#### Solution

Le nouveau cycle à six carbones de **2** possède une double liaison entre les deux carbones centraux du diène d’origine, dont un porte un méthyle. La rétrocycloaddition conduit à la quinone **1** et au **2-méthylbuta-1,3-diène (isoprène)**.

Sa formule semi-développée est $\mathrm{CH_2{=}C(CH_3){-}CH{=}CH_2}$.

On réalise une cycloaddition de Diels–Alder entre ce diène en conformation s-cis et une double liaison de la quinone.

> [!METHODE]
> Dans une rétro-Diels–Alder, les deux carbones de la double liaison conservée sont les deux carbones internes du diène. Ajouter à chacun son voisin saturé dans le nouveau cycle pour retrouver les quatre atomes du diène. Le méthyle présent sur l’un des carbones internes fixe la position de la ramification.

### Q44

> [!INDICATION]
> Repérer les substituants de la double liaison de la quinone qui réagit. Suivre leur position relative à travers une cycloaddition, puis comparer les deux faces de la quinone.

#### Solution

On garde l’orientation de la figure 13. Dans les schémas de cette partie, les lettres aux sommets désignent des **carbones repérés**. Le cycle gauche suit A–B–J–L–D–K–A et le cycle droit J–P–U–V–W–L–J. Les hydrogènes complètent les valences. ▲ signifie vers l’avant et ⋮ vers l’arrière.

```text
                        O
                        ║
            B           P
          /   \       /   \
        /       \   /       \
Me ───A           J           U─── Me
      ║           │           ║
      K           L           V
        \       /   \       /
          \   /       \   /
            D           W
                        ║
                        O
```

La cycloaddition suprafaciale conserve la position relative du méthyle et de l’hydrogène de la double liaison cyclique engagée. La jonction est **cis**. Les deux approches sur les faces énantiotopes de la double liaison engagée de **1** donnent, pour la constitution de **2** dessinée, les deux énantiomères suivants.

| Adduit | Substituant de J | Substituant de L |
|---|---|---|
| **2a** | ▲Me | ▲H |
| **2b** | ⋮Me | ⋮H |

En milieu achiral, on obtient un **racémique**. Le traitement ultérieur qui mène à **3** fournit la jonction trans représentée figure 12.

> [!PIEGE]
> La figure 12 représente le composé **3**, obtenu seulement après le traitement au zinc dans l’acide éthanoïque. Reprendre sa jonction trans pour **2** ferait perdre l’information stéréochimique de la cycloaddition initiale.

### Q45

> [!INDICATION]
> Comparer séparément les deux carbonyles de 3 à leurs descendants dans 4. Le carbone porteur de l’oxygène est-il toujours dans le cycle ?

> [!INDICATION]
> Choisir d’abord le réducteur d’après l’accessibilité des deux sites. Après protection de l’alcool, envisager une inversion de polarité sur le second site.

> [!INDICATION]
> Chercher quel réactif à un carbone pourrait être attaqué par un organomagnésien. Revenir au tableau 9 pour ajuster le niveau d’oxydation.

#### Solution

Dans **3**, la cétone supérieure P est flanquée de J et U, tous deux méthylés. La cétone inférieure W est moins encombrée. Pour parvenir à **4**, il faut aussi **ajouter un carbone** au niveau de P, puisque le carbone du groupe formyle est extérieur au cycle. Une voie possible, sans spécifier les configurations, est la suivante.

1. Réduire préférentiellement la cétone W avec un équivalent de L-Sélectride encombré, puis hydrolyser. Isoler l’hydroxycétone.
2. Transformer cet alcool en éther benzylique avec $\mathrm{NaH}$ puis $\mathrm{PhCH_2Br}$. Le site W porte désormais OBn.
3. Réduire la cétone restante en P par $\mathrm{NaBH_4}$ puis hydrolyser. Remplacer le OH secondaire par Br à l’aide de $\mathrm{PBr_3}$.
4. Insérer Mg dans la liaison carbone–brome en éther anhydre. Faire réagir l’organomagnésien avec $\mathrm{CO_2}$ puis effectuer une hydrolyse acide. P porte alors un groupe carboxyle.
5. Estérifier cet acide par le méthanol en catalyse acide. Réduire l’ester méthylique avec un équivalent de DiBAlH à basse température, puis hydrolyser pour s’arrêter à l’aldéhyde.

On retrouve **P portant CHO et W portant OBn**, avec la double liaison du cycle gauche intacte. L’encombrement du centre secondaire P peut rendre la formation du bromure délicate.

**Bilan des carbones.** Le carbone P du carbonyle de départ reste un sommet du cycle et devient un CH. Dans la voie proposée, le carbone du dioxyde de carbone passe successivement dans le carboxyle, dans l’ester puis dans le groupe formyle. Le méthyle de l’ester est éliminé lors de la réduction.

> [!METHODE]
> Pour une synthèse à plusieurs groupes réactifs, annoter chaque flèche avec la fonction transformée et celles qui doivent subsister. Ici le réducteur encombré sert à choisir la cétone, la protection sert à préserver le résultat de ce choix et le dernier réducteur règle le niveau d’oxydation du nouveau carbone.

### Q46

> [!INDICATION]
> Remplacer mentalement OBn par OH au milieu de la voie proposée. Examiner la compatibilité de la liaison O–H avec chacun des réactifs utilisés.

#### Solution

**OBn est un groupe de protection de l’alcool issu de W.** La différence d’encombrement permet la réduction sélective initiale. La benzylation fixe cette différenciation. L’éther tolère les transformations retenues en P, en particulier la formation de l’organomagnésien qu’un OH libre détruirait par protonation.

### Q47

> [!INDICATION]
> Comparer les deux doubles liaisons aliphatiques de 5 au regard des expériences 7 et 8 du tableau 3. Distinguer choix de la double liaison et choix du carbone.

> [!INDICATION]
> Après l’oxydation, identifier l’unique proton facilement arraché par NaH. Repérer le carbone électrophile du bromure de benzyle.

#### Solution

Dans **5**, P porte un vinyle en arrière. Le disiamylborane volumineux réagit préférentiellement sur ce vinyle terminal plutôt que sur la double liaison trisubstituée A–K. Le bore va sur le carbone terminal. L’oxydation alcaline remplace la liaison carbone–bore par une liaison carbone–oxygène avec rétention.

Le squelette commun de **6** et **7** est représenté pour l’énantiomère de la figure 15. La chaîne issue de P est dirigée vers l’arrière.

```text
                  Me    CH₂──CH₂──OR
                  ⋮     ⋮
            B     ⋮     P
          /   \   ⋮   /   \
        /       \ ⋮ /       \
Me ───A           J           U──▲Me
      ║           │           │
      K           L           V
        \       / ▲ \       /
          \   /   H   \   /
            D           W
                        ⋮
                        OBn
```

- **6** porte $\mathrm{{-}CH_2CH_2OH}$ en P, donc R est H.
- **7** porte $\mathrm{{-}CH_2CH_2OBn}$ en P, donc R est Bn.

Dans les deux structures, le méthyle de J est en arrière, H en L et Me en U sont en avant, OBn en W est en arrière. Aucun centre stéréogène n’est créé sur la chaîne. Pour former **7**, l’hydrure déprotone le nouvel alcool avec dégagement de $\mathrm{H_2}$. L’alcoolate attaque ensuite le carbone benzylique de BnBr par substitution nucléophile bimoléculaire. L’image dans un miroir complète chaque racémique.

**Rappel de cours.** Lors de l’oxydation alcaline, l’anion hydroperoxyde attaque le bore. La migration du groupe alkyle du bore vers l’oxygène conserve la configuration du carbone migrant. L’hydrolyse libère ensuite l’alcool. Cette rétention est essentielle lorsqu’un centre asymétrique se forme sur le carbone qui reçoit le bore.

### Q48

> [!INDICATION]
> Distinguer les fonctions du cation organique et de son contre-ion. Envisager un échange d’halogénures au carbone benzylique.

#### Solution

L’iodure de tétrabutylammonium peut jouer le rôle de **catalyseur par transfert de phase**. Le cation lipophile $\mathrm{Bu_4N^+}$ forme avec l’alcoolate une paire d’ions compatible avec la phase organique, où se trouve BnBr. L’ion iodure peut aussi déplacer le bromure par attaque du carbone benzylique.

$$\mathrm{BnBr}+\mathrm{I^-}\rightleftharpoons\mathrm{BnI}+\mathrm{Br^-}$$

$$\mathrm{RO^-}+\mathrm{BnI}\longrightarrow\mathrm{ROBn}+\mathrm{I^-}$$

L’ion iodure est un très bon groupe partant. Sa régénération permet une **catalyse nucléophile de la benzylation**.

> [!METHODE]
> Additionner les deux équations de substitution. L’iodure et l’iodure de benzyle se simplifient. On retrouve la substitution globale de Br par l’alcoolate, avec régénération de l’espèce qui accélère le processus.

### Q49

> [!INDICATION]
> Sur la double liaison encore présente, situer les groupes qui masquent une face de la décaline. Distinguer la prévision de la face et la stéréochimie relative imposée.

> [!INDICATION]
> Marquer d’abord l’hydrogène livré avec le bore. Que devient la liaison carbone–bore au cours de l’oxydation ?

#### Solution

Dans **7**, la seule double liaison aliphatique restante unit A, porteur de Me, à K, porteur de H. Le bore se fixe en K et l’hydrogène en A. L’oxydation remplace le bore par OH avec rétention en K. **Le OH en K et le H ajouté en A sont syn.**

On propose l’approche par l’avant, à l’opposé du méthyle angulaire en arrière de J. On obtient la représentation spatiale suivante de **8**.

```text
                  Me    CH₂──CH₂──OBn
                  ⋮     ⋮
            B     ⋮     P
          /   \   ⋮   /   \
        /       \ ⋮ /       \
Me⋮── A──▲H       J           U──▲Me
      │           │           │
HO▲── K           L           V
        \       / ▲ \       /
          \   /   H   \   /
            D           W
                        ⋮
                        OBn
```

Le méthyle en A est donc en arrière, opposé au OH en K. La chaîne en P et OBn en W restent en arrière, Me en U en avant. L’énantiomère se déduit par inversion de tous les signes. **Le choix de face est une prévision stérique.** Pour le même énantiomère de **7**, l’attaque par l’autre face donnerait le diastéréoisomère avec H en A et OH en K en arrière, Me en A en avant. Les deux centres A et K deviennent trigonaux plans dans **9**, qui ne permet donc pas de confirmer cette face à lui seul.

> [!PIEGE]
> L’information syn relie les deux groupes livrés dans la même étape. Au sommet A, le méthyle était déjà présent. Il se retrouve sur la face opposée à l’hydrogène nouvellement fixé. Un dessin qui place ce méthyle et le OH du même côté ne respecte donc pas l’addition syn.

### Q50

> [!INDICATION]
> Imaginer ce qui se passerait en inversant l’ordre des deux réactifs. Rechercher au cours de quelle étape la sélectivité entre deux sites est indispensable.

#### Solution

Le premier réactif, **$\mathrm{HB(sia)_2}$ encombré et monohydruré**, privilégie la double liaison terminale et conserve l’alcène cyclique. Après protection de l’alcool primaire, le **borane plus petit** peut atteindre cette seconde double liaison plus substituée. L’ordre des réactifs permet ainsi de transformer séparément les deux alcènes.

**Rappel de cours — orbitales frontalières.** On sélectionne d’abord le couple donneur–accepteur en comparant les écarts d’énergie entre orbitales occupées et vacantes. Puis on compare les coefficients aux sites qui se lient pour choisir l’orientation. Cette seconde comparaison ne donne pas directement la face d’approche.

### Q51

> [!INDICATION]
> Comparer les deux écarts d’énergie entre une orbitale occupée d’un partenaire et une orbitale vacante de l’autre.

> [!INDICATION]
> Une fois le couple d’orbitales choisi, ne considérer que les extrémités qui établissent les liaisons. Reporter la numérotation du modèle sur la molécule 9.

#### Solution

Dans le modèle de **9**, C1 est A, carbone en $\alpha$ de la cétone K, et C2 est B, en $\beta$. Les écarts entre orbitales occupée et vacante des deux partenaires valent

$$\Delta E_{\text{HO(diène), BV(9)}}=3{,}3\ \mathrm{eV}$$

$$\Delta E_{\text{HO(9), BV(diène)}}=15{,}3\ \mathrm{eV}$$

Les énergies ont été soustraites dans le sens BV moins HO. La première interaction domine. Dans la HO du diène, l’extrémité C1′ a un coefficient de module 0,390 contre 0,248 pour C4′. Dans la BV du diénophile, le coefficient est de 0,339 en C2 contre 0,011 en C1. L’orientation associant les deux plus grands modules favorise les **liaisons C2–C1′ et C1–C4′**. La double liaison résiduelle unit C2′ et C3′.

**Comparaison des orientations.** À géométries de recouvrement comparables, les sommes de produits des modules sur les deux contacts donnent un moyen de comparer les deux orientations autorisées.

$$S_{\text{retenu}}=0{,}339\times0{,}390+0{,}011\times0{,}248$$

$$S_{\text{retenu}}\simeq0{,}135$$

$$S_{\text{inverse}}=0{,}339\times0{,}248+0{,}011\times0{,}390$$

$$S_{\text{inverse}}\simeq0{,}088$$

Ces valeurs sont des indicateurs de recouvrement relatif. Elles ne représentent pas des pourcentages d’adduits.

### Q52

> [!INDICATION]
> Dans le modèle orbitalaire fourni, quelle modification a subi l’oxygène de l’énone ? Examiner le nombre d’électrons autour de l’aluminium dans le réactif.

#### Solution

**$\mathrm{EtAlCl_2}$ est un acide de Lewis.** La coordination d’un doublet de l’oxygène de la cétone K à l’aluminium accentue le caractère électrophile de l’énone. Elle abaisse l’énergie de sa BV et réduit l’écart avec la HO de l’isoprène. La cycloaddition est accélérée. La protonation de l’oxygène dans le modèle fourni simule cette activation.

### Q53

> [!INDICATION]
> Avec les connexions établies en Q51, dessiner le nouveau cycle sur une face. Classer les groupes sur chacun des deux anciens carbones vinyliques.

> [!INDICATION]
> Au centre qui porte H, deux voisins sont liés chacun à trois carbones. Poursuivre la comparaison jusqu’à rencontrer le premier hétéroatome.

#### Solution

Pour **10**, on conserve le squelette et les configurations de **9** à droite. La liaison A–B devient simple. Le nouveau cycle est sur la face avant, avec les deux liaisons issues de A et B dirigées vers le lecteur.

```text
           Me
           |
   C3′ ══ C2′
  /         \           CH₂──CH₂──OBn
 C4′        C1′   Me    ⋮
   \        ▲     ⋮     ⋮
    \       B     ⋮     P
     ▲    /   \   ⋮   /   \
     │  /       \ ⋮ /       \
Me⋮── A           J           U──▲Me
      │           │           │
 O ══ K           L           V
        \       / ▲ \       /
          \   /   H   \   /
            D           W
                        ⋮
                        OBn
```

Le méthyle en J est en arrière et H en L en avant. Le parcours du nouveau cycle est A–C4′–C3′–C2′–C1′–B–A. Les ordres CIP décroissants aux nouveaux centres sont les suivants.

| Centre | Premier | Deuxième | Troisième | Quatrième |
|---|---|---|---|---|
| A | K | B | C4′ | Me |
| B | A | J | C1′ | H |

En A, K est compté lié à O, O, C. En B, le chemin par A atteint ce carbonyle avant le chemin par J. Avec Me en A et H en B en arrière, les deux parcours des trois premiers groupes sont antihoraires dans l’orientation de la figure 17. C’est bien l’adduit **$(1S,2S)$** demandé. Le partenaire du racémique possède toutes les configurations inversées.

> [!METHODE]
> Suivre le carbone méthylé C2′ de l’isoprène. Sur le nouveau cycle, il est séparé de B par le seul carbone C1′. Une coupure de la double liaison résiduelle placerait donc le motif méthylcétone sur le bras porté par B, ce qui est cohérent avec la constitution ultérieure de **11**.

**Rappel de cours — aldolisation.** L’énolate d’un carbonyle agit comme nucléophile en position alpha. En attaquant le carbone d’un second carbonyle, il forme une liaison carbone–carbone et un alcoolate. Le traitement aqueux donne un motif $\beta$-hydroxycarbonylé. Garder la trace des deux oxygènes pour distinguer une aldolisation d’une déshydratation ultérieure.

### Q54

> [!INDICATION]
> Calculer l’insaturation de 12 puis comparer les structures de 11 et 13. Repérer les deux chaînes qui peuvent former un cycle à cinq.

> [!INDICATION]
> Suivre le carbone de l’aldéhyde et celui de la cétone latérale. Lequel peut encore être identifié comme voisin du méthyle dans 13 ?

#### Solution

Dans **11**, on repère les deux chaînes voisines par leurs carbones successifs.

- A porte $\mathrm{{-}CH_2{-}CHO}$, de carbones X puis Y.
- B porte $\mathrm{{-}CH_2{-}CO{-}CH_3}$, de carbones Z puis T puis le méthyle.

**12** s’obtient en créant la liaison **Y–Z** et en transformant l’aldéhyde Y en alcool secondaire. Le nouveau cycle de cinq atomes est A–X–Y–Z–B–A.

```text
       OH      O
       |       ║
       Y───Z───T──Me
      /    │
     X     │
     │     B           P──CH₂──CH₂──OH
     │   /   \       /   \
     │ /       \   /       \
Me── A           J──Me       U──Me
     │           │           │
O ══ K           L           V
       \       /   \       /
         \   /       \   /
           D           W──OH
```

Les deux cycles initiaux, la cétone K, la cétone T et les deux alcools de **11** sont conservés. Avec le nouveau OH, on a trois cycles, deux carbonyles et cinq oxygènes, compatibles avec $\mathrm{C_{20}H_{32}O_5}$.

**Contrôle par les insaturations.** Pour un composé contenant seulement C, H et O, l’indice d’insaturation s’obtient par $I=(2n_{\mathrm{C}}+2-n_{\mathrm{H}})/2$. On trouve cinq pour **12**. Trois unités sont consommées par les cycles, il en reste deux pour les liaisons doubles. La fermeture n’a donc pas encore été suivie d’une déshydratation.

### Q55

> [!INDICATION]
> Placer un repère sur les sites énolisables de 11 puis distinguer dans chaque fermeture le donneur nucléophile et l’accepteur électrophile.

> [!INDICATION]
> Remonter à partir du motif hydroxycarbonylé de 12. Comparer la taille et la géométrie des cycles accessibles à partir des différents carbones en position alpha.

#### Solution

Il s’agit d’une **aldolisation intramoléculaire**.

1. Après prise en compte de la déprotonation des alcools libres, le LDA arrache un proton en Z, en $\alpha$ de T. Le doublet de la liaison Z–H forme une liaison $\pi$ entre Z et T, celui du carbonyle passant à l’oxygène. L’énolate possède une forme mésomère nucléophile en Z.
2. Le carbone Z attaque le carbone aldéhydique Y. Le doublet $\pi$ de l’aldéhyde va sur son oxygène. La liaison Z–Y ferme le cycle à cinq et le carbonyle T est conservé.
3. Le traitement aqueux protone les alcoolates et donne **12**, une $\beta$-hydroxycétone.

L’aldéhyde est moins encombré et plus électrophile qu’une cétone. La fermeture inverse, par attaque de T depuis un énolate en X, utiliserait la cétone comme électrophile et laisserait l’aldéhyde intact. Les chaînes portées par A et B sont cis et proches. L’attaque depuis Z ferme un cycle à cinq favorable, tandis qu’une attaque depuis le méthyle de la même cétone fermerait un cycle à sept. L’attaque de Y depuis D, en position alpha de la cétone cyclique K, imposerait un squelette ponté. Ces arguments privilégient la **fermeture observée**, sans exiger que l’énolate en Z soit le seul formé.

> [!PIEGE]
> LDA désigne le diisopropylamidure de lithium. La présence de cette base forte n’impose pas à elle seule le site de fermeture. Les alcools libres la consomment aussi. Le produit final et la disposition des chaînes servent à reconnaître l’énolate intervenant dans l’étape productive.

### Q56

> [!INDICATION]
> Suivre les cinq oxygènes de 12. Quel alcool de 12 peut donner l’oxygène du grand cycle de 13 ?

> [!INDICATION]
> Chercher comment former un carbonyle conjugué à partir du produit de l’aldolisation. Écrire ensuite l’hémiacétal cyclique suggéré.

> [!INDICATION]
> Après départ de l’eau de l’hémiacétal protoné, délocaliser la charge avant de choisir le proton à éliminer. Vérifier la position des deux doubles liaisons finales.

#### Solution

On propose les étapes acido-catalysées suivantes, avec conservation des repères de Q54.

1. **Déshydratation de l’aldol.** Le OH en Y est protoné. La perte d’eau et le départ du proton en Z donnent l’énone conjuguée de fragment $\mathrm{X{-}Y{=}Z{-}C(=O)Me}$, dont le carbone carbonylé est T.
2. **Hémiacétalisation intramoléculaire.** On protone l’oxygène du carbonyle T. Le doublet de l’oxygène de l’alcool primaire de la chaîne issue de P attaque T. Le doublet $\pi$ se rabat sur l’oxygène protoné. Après déprotonation, T porte OH, Me, Z et l’oxygène du nouveau cycle à huit atomes **T–O–CH₂–CH₂–P–J–B–Z**.
3. **Seconde déshydratation.** La protonation du OH en T puis la perte d’eau donnent un cation allylique. Un doublet libre de l’oxygène du cycle se délocalise vers T, ce qui donne la forme mésomère oxonium.

```text
X─Y⁺─Z═T(Me)─O─…   ↔   X─Y═Z─T⁺(Me)─O─…   ↔   X─Y═Z─T(Me)═O⁺─…
```

Une base du milieu enlève un proton en X. Le doublet de la liaison X–H forme la double liaison X–Y. Cette déprotonation régénère le catalyseur acide. On obtient le **diène conjugué de 13**, avec doubles liaisons X–Y et Z–T. Au total, deux molécules d’eau sont éliminées et le OH en W demeure libre.

**Contrôle des atomes.** L’oxygène du grand cycle provient du OH primaire de **12**. Les oxygènes en K et W sont conservés. Les deux autres, ceux du OH en Y et du carbonyle T, sont éliminés au cours des deux déshydratations. On passe ainsi de cinq à trois oxygènes.

> [!METHODE]
> Pour compter le grand cycle, partir de l’oxygène et revenir par le chemin le plus court qui emprunte la liaison nouvellement formée. Inclure les deux méthylènes de la chaîne issue de P. Un hémiacétal cyclique conserve un OH sur l’ancien carbone carbonylé jusqu’à la déshydratation.

### Q57

> [!INDICATION]
> Repérer l’oxygène qui porte encore un hydrogène dans 13. Identifier la liaison rompue lors de l’acylation et en déduire le devenir de la configuration du carbone voisin.

#### Solution

La pyridine capte l’acide chlorhydrique libéré par l’acylation. Dans **14**, seule la liaison O–H de l’alcool en W est remplacée par une liaison de l’oxygène au carbone acyle. La liaison W–O demeure en arrière. Le squelette de **13** est conservé.

```text
             Me
              \
               T──O──CH₂
              ╱╱       \
       Y──── Z          CH₂
      ╱╱     ▲          ⋮
     X       │    Me    ⋮
     ▲      B     ⋮     P
     │    /   \   ⋮   /   \
     │  /       \ ⋮ /       \
Me⋮── A           J           U──▲Me
      │           │           │
 O ══ K           L           V
        \       / ▲ \       /
          \   /   H   \   /
            D           W
                        ⋮
                        O──C(═O)──Me
```

Les liaisons A–X et B–Z pointent en avant. La chaîne issue de P et les méthyles en A et J pointent en arrière. **14 est l’acétate de 13**, accompagné de son énantiomère.

**Détail de l’acylation.** Le doublet de l’oxygène alcoolique attaque le carbone du chlorure d’éthanoyle. L’intermédiaire tétraédrique se referme en expulsant le chlorure. La pyridine capte le proton de l’oxonium. Le carbone asymétrique W ne subit aucune substitution.

### Q58

> [!INDICATION]
> Sur une ligne allant de 1 au kempène, inscrire chaque rendement au-dessus de toute la séquence à laquelle il s’applique. Vérifier que les intervalles se succèdent sans chevauchement.

#### Solution

Les rendements annoncés pour les passages de **1** à **3**, de **11** à **13** et de **14** au produit final sont déjà des rendements de séquences. Chaque facteur intervient une fois.

$$\eta_{\mathrm{global}}=0{,}13\times0{,}39\times0{,}82\times0{,}98\times0{,}77\times0{,}53\times0{,}66\times0{,}68\times0{,}61\times0{,}66\times0{,}13$$

$$\boxed{\eta_{\mathrm{global}}\simeq0{,}039\,\%}$$

On obtient environ **0,39 mmol de racémique par mole de quinone**. Les pertes se multiplient au fil de la synthèse, en particulier dans les deux séquences à 13 %. Les deux énantiomères sont recherchés, le rendement n’est donc pas divisé par deux.

> [!PIEGE]
> Le produit des fractions vaut environ $3{,}91\times10^{-4}$. La conversion en pourcentage multiplie cette valeur par cent. Comme contrôle, les deux seules séquences à 13 % plafonnent déjà le rendement à 1,69 %, même si les autres opérations étaient quantitatives.

## Bilan

L’excès d’ammoniac et l’écoulement piston permettent une forte conversion de l’époxyde tout en privilégiant la monoéthanolamine. L’intérêt de cette base pour la capture du dioxyde de carbone tient à sa **régénération par chauffage**, cohérente avec l’enthalpie de capture négative.

La stéréochimie et les données de vitesse sont compatibles avec une **hydroboration syn concertée**. La taille du borane permet de différencier deux alcènes du même intermédiaire. Les cycloadditions et l’aldolisation construisent le squelette polycyclique, au prix d’un rendement cumulé d’environ **0,039 %**.

**Pour réutiliser les méthodes du sujet**

- **Changer une condition expérimentale.** En Q2 et Q16, identifier si la perturbation modifie le quotient, la constante d’équilibre ou les deux. Contrôler ensuite le signe obtenu avec le caractère exothermique ou endothermique de la réaction.
- **Remonter d’un signal à une quantité de matière.** En Q14, isoler la contribution du gaz recherché à la pression. En Q19, isoler une seule étape du titrage par différence de volumes. Dans les deux cas, revenir au volume de solution qui a effectivement reçu le gaz.
- **Tester un mécanisme.** Les proportions d’isomères renseignent sur l’approche du réactif, les isotopes révèlent les faces attaquées et la cinétique contraint le nombre de partenaires. Aucun de ces indices pris isolément ne démontre à lui seul le mécanisme de Q42.
- **Relire une synthèse.** Pour chaque nouvelle liaison, repérer les deux atomes dans le précurseur et vérifier le nombre d’atomes du cycle. Pour chaque inversion apparente, distinguer un changement de point de vue, un changement des priorités CIP et une modification réelle de la géométrie.

**À refaire sans aide.** Retrouver le bilan de Q11 à partir des débits, attribuer les deux racémiques de Q33 sur une seule projection de Newman, puis fermer les cycles des Q54 et Q56 en ne gardant sous les yeux que la figure 17. Ces trois exercices font travailler respectivement la modélisation, le passage d’une représentation à l’autre et la conservation des atomes.
