# Agro-Véto BCPST — Chimie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Le sujet « La chimie et le sport » est identifié BCPST-0324. Cette édition traite intégralement les questions 1 à 27 et 30 à 46, soit 44 questions sur 46. La question 28 est partielle et la question 29 est hors couverture.

## I.A — Cinétique de disparition du phénol

### Question 1 — Constante apparente

> [!INDICATION]
> Regrouper les facteurs qui restent constants pendant l’expérience.

#### Solution

Posons $k_{\mathrm{app}}=k[\mathrm O_3]^a$. La concentration d’ozone dissous étant maintenue constante, $-\mathrm d[S]/\mathrm dt=k_{\mathrm{app}}[S]^b$. Cette condition suffit à la dégénérescence de l’ordre.

### Question 2 — Trois lois intégrées

> [!INDICATION]
> Séparer les variables et intégrer avec $[S](0)=[S]_0$.

#### Solution

Pour $b=0$, l’intégration donne $[S]=[S]_0-k_{\mathrm{app}}t$ jusqu’à épuisement. Pour $b=1$, $\ln([S]/[S]_0)=-k_{\mathrm{app}}t$, soit $[S]=[S]_0\exp(-k_{\mathrm{app}}t)$. Pour $b=2$, $1/[S]-1/[S]_0=k_{\mathrm{app}}t$, donc $[S]=[S]_0/(1+k_{\mathrm{app}}[S]_0t)$.

### Question 3 — Lecture de la pente

> [!INDICATION]
> Suivre le signe de $\ln([S]/[S]_0)$ lorsque le substrat disparaît.

#### Solution

La valeur absolue de la pente de la figure 1 donne **$k_{\mathrm{app}}=0{,}0728\ \mathrm{min}^{-1}$**. Pour la grandeur $\ln([S]/[S]_0)$, la pente est $-k_{\mathrm{app}}$ puisque $[S]$ décroît.

### Question 4 — Temps de demi-réaction

> [!INDICATION]
> Chercher le temps nécessaire pour atteindre la moitié de l’avancement final.

#### Solution

Pour cette disparition complète du substrat, $[S](t_{1/2})=[S]_0/2$. L’exponentielle vaut alors $1/2$, ce qui donne $t_{1/2}=\ln 2/k_{\mathrm{app}}=9{,}52\ \mathrm{min}$.

### Question 5 — Comparaison des procédés

> [!INDICATION]
> Lire les temps au même avancement et rapprocher ces valeurs de la colonne des coûts.

#### Solution

À 75 % de dégradation, il reste $0{,}25\ \mathrm{mmol\,L^{-1}}$. La figure 2 donne environ 4 min pour Fenton, 19–20 min pour l’ozone et plus de 180 min sous UV. Le coût correspondant est respectivement 2,61, 1,09 et 293,1 dollars par kilogramme de phénol. Fenton privilégie la rapidité et l’ozone le coût. Les UV sont ici plus lents et plus chers.

## I.B — Réaction de Fenton et modélisation

### Question 6 — État quasi stationnaire du radical hydroxyle

> [!INDICATION]
> Recenser tous les actes élémentaires qui produisent ou consomment le radical.

#### Solution

Après une courte induction, un intermédiaire rapidement consommé peut rester à faible concentration, sa vitesse de formation compensant presque sa vitesse de disparition. Les actes étant élémentaires, la loi de Van ’t Hoff donne les vitesses à partir de leur stœchiométrie. En posant $P=[\mathrm{H_2O_2}]$, $F=[\mathrm{Fe^{2+}}]$ et $X=[\mathrm{HO}^{\bullet}]$, on obtient $\mathrm dX/\mathrm dt=k_1PF-X(k_3[S]+k_4P+k_5F)\simeq0$, donc $X\simeq k_1PF/(k_3[S]+k_4P+k_5F)$.

### Question 7 — Vitesse de disparition du substrat

> [!INDICATION]
> Repérer les deux étapes qui consomment directement S.

#### Solution

Les étapes 2 et 3 consomment chacune une molécule de S. En reprenant les notations de Q6 et en remplaçant $X$ par sa valeur quasi stationnaire, on obtient
$$-\frac{\mathrm d[S]}{\mathrm dt}=k_2[S]P+\frac{k_1k_3[S]PF}{k_3[S]+k_4P+k_5F}.$$

### Question 8 — Validation graphique à l’état initial

> [!INDICATION]
> Regarder l’échelle des ordonnées et les résidus, en plus du coefficient de corrélation.

#### Solution

Les points de la figure 3 sont proches d’une droite ($r=0{,}99913$). Les résidus se répartissent de part et d’autre de zéro sans tendance nette, avec $|e|\leq 1{,}49\times10^3\ \mathrm{s\,mol\,m^{-3}}$ pour une ordonnée qui atteint environ $1{,}2\times10^5$ dans la même unité. L’hypothèse affine est compatible avec ces essais initiaux.

### Question 9 — Calcul de deux constantes élémentaires

> [!INDICATION]
> Identifier pente et ordonnée à l’origine en conservant les unités de la régression.

#### Solution

Écrivons $A_0=a[S]_0+b$. La légende de la figure 3 donne $a=1{,}10\times10^4\ \mathrm s$ et $b=102\ \mathrm{s\,mol\,m^{-3}}$. L’identification donne $k_1k_3=k_5/b$ et $a=(k_3+k_4/R)/(k_1k_3F_0)$. D’où
$$k_3=\frac{aF_0k_5}{b}-\frac{k_4}{R},\qquad k_1=\frac{k_5}{b\left(aF_0k_5/b-k_4/R\right)}.$$
Avec $F_0=0{,}079\ \mathrm{mol\,m^{-3}}$, $R=0{,}0302$, $k_4=4{,}5\times10^4$ et $k_5=3\times10^5$, on trouve **$k_3\simeq1{,}07\times10^6$ et $k_1\simeq2{,}76\times10^{-3}\ \mathrm{m^3\,mol^{-1}\,s^{-1}}$** (même unité pour les deux).

### Question 10 — Effet des ions fer(II)

> [!INDICATION]
> Distinguer la réactivité d’un oxydant de la concentration à laquelle il est présent.

#### Solution

Les constantes $k_2$ et $k_3$ ont la même unité. Leur rapport $k_3/k_2\simeq7{,}9\times10^{11}$ traduit la très grande réactivité du radical vis-à-vis du phénol. Le fer(II) donne accès à cette voie en formant le radical et peut être régénéré dans les étapes 6 et 7. Les vitesses effectives dépendent aussi de $X$ et de $P$.

### Question 11 — Retour sur l’approximation

> [!INDICATION]
> Comparer les constantes de formation et de consommation, puis tenir compte des concentrations dans la durée de vie.

#### Solution

En $\mathrm{m^3\,mol^{-1}\,s^{-1}}$, $k_1\simeq2{,}8\times10^{-3}$, tandis que $k_3\simeq1{,}1\times10^6$, $k_4=4{,}5\times10^4$ et $k_5=3\times10^5$. Une fois formé, le radical est consommé en un temps caractéristique $\tau_X=1/(k_3[S]+k_4P+k_5F)$. Pour $[S]_0=1{,}05\ \mathrm{mol\,m^{-3}}$, $P_0=[S]_0/R$, on trouve $\tau_X\simeq4\times10^{-7}\ \mathrm s$. Ce temps très court devant le suivi du substrat justifie l’AEQS après l’induction.

### Question 12 — Pas de temps et durée de simulation

> [!INDICATION]
> Calculer $h=t_f/n$ en secondes pour chaque tracé.

#### Solution

Les 100 pas sur 60 min donnent $h=36\ \mathrm s$ et couvrent les mesures jusqu’à 55 min. Avec 13 pas, $h\simeq277\ \mathrm s$ et Euler explicite peut donner des concentrations négatives lorsque la décroissance est rapide. Avec 100 pas sur 20 min, $h=12\ \mathrm s$ affine la résolution au début, mais les points à 21, 30 et 55 min sortent du tracé. Pour vérifier la convergence sur tout l’essai, garder 60 min et raffiner le pas.

### Question 13 — Accord entre le mécanisme et l’expérience

> [!INDICATION]
> Comparer le début de la décroissance et la concentration résiduelle en fin de suivi.

#### Solution

Les 100 pas sur 60 min donnent environ $3{,}75\ \mathrm{mol\,m^{-3}}$ à 1 min (mesure $3{,}77$), puis $0{,}15$ à 12 min (mesure $0{,}44$). À 55 min, le modèle prévoit une valeur presque nulle, contre $0{,}15$ mesuré. Le mécanisme rend compte d’une chute initiale rapide. L’hypothèse de concentrations constantes en peroxyde et en fer(II), la simplification du mécanisme et la discrétisation contribuent aux limites de l’accord.

## II.A — Pile alcaline et diagrammes potentiel-pH

### Question 14 — Domaines du zinc sur l’annexe

> [!INDICATION]
> Séparer les domaines par degré d’oxydation, puis par basicité croissante.

#### Solution

Le nombre d’oxydation est 0 dans Zn métallique et +II dans $\mathrm{Zn^{2+}}$, $\mathrm{Zn(OH)_2}$ et $[\mathrm{Zn(OH)_4}]^{2-}$ (chaque ligand hydroxyde compte pour $-1$). À bas potentiel le domaine **D** est celui de Zn(s). Au-dessus, quand le pH croît, **A** est celui de $\mathrm{Zn^{2+}}$, **B** celui de l’hydroxyde solide et **C** celui du complexe tétrahydroxozincate(II).

### Question 15 — Frontière entre solide et complexe

> [!INDICATION]
> Combiner la dissolution de l’hydroxyde solide et la formation globale du complexe.

#### Solution

Avec les activités et l’activité du solide pur égale à 1, $a(\mathrm{Zn^{2+}})a(\mathrm{OH^-})^2=K_s$, et $a(\mathrm{complexe})=\beta a(\mathrm{Zn^{2+}})a(\mathrm{OH^-})^4$. À la limite de précipitation en milieu alcalin, $c_T/c^\circ\simeq\beta K_sa(\mathrm{OH^-})^2$. D’où $\mathrm{pH}=14+\tfrac12[\log_{10}(c_T/c^\circ)-\log_{10}(\beta K_s)]$, avec $\log_{10}(\beta K_s)=15{,}5-17=-1{,}5$. Cette frontière ne dépend pas du potentiel.

### Question 16 — Effet de la concentration totale

> [!INDICATION]
> À pH fixé, repérer de quel côté de la frontière se situe le système.

#### Solution

Pour $c_T=10^{-3}\ \mathrm{mol\,L^{-1}}$, la frontière est à $14+(-3+1{,}5)/2=13{,}25$. À pH 14, c’est le domaine du complexe soluble. Pour $c_T=10^{-1}\ \mathrm{mol\,L^{-1}}$, la frontière est à $14{,}25$. À pH 14 l’hydroxyde solide est présent.

### Question 17 — Évolution de l’anode au cours du fonctionnement

> [!INDICATION]
> Relier la quantité de zinc oxydé à la saturation de la solution.

#### Solution

Le métal oxydé alimente d’abord la solution en complexe tétrahydroxozincate(II). À pH 14, Q15 donne une concentration de saturation d’environ $10^{-1{,}5}=0{,}032\ \mathrm{mol\,L^{-1}}$. Si la décharge se poursuit, le zinc oxydé supplémentaire s’accumule sous forme d’hydroxyde solide, qui peut devenir majoritaire.

### Question 18 — Bilan de décharge de la pile

> [!INDICATION]
> Équilibrer les deux transferts d’électrons dans l’électrolyte basique.

#### Solution

À l’anode, $\mathrm{Zn+2\,OH^-\to Zn(OH)_2+2e^-}$ (oxydation). À la cathode, $\mathrm{MnO_2+H_2O+e^-\to MnO(OH)+OH^-}$ (réduction). En doublant la seconde demi-équation, il vient $\mathrm{Zn+2\,MnO_2+2\,H_2O\to Zn(OH)_2+2\,MnO(OH)}$.

### Question 19 — Orientation du circuit extérieur

> [!INDICATION]
> Les électrons quittent l’électrode où se produit l’oxydation.

#### Solution

Sur l’annexe, le zinc est l’anode négative, à gauche, et le dioxyde de manganèse la cathode positive, à droite. Dans la résistance, les électrons vont de gauche à droite et le courant conventionnel de droite à gauche.

![Figure 1 — Anode et cathode reliées par la résistance, sens du courant et des électrons](figures/q19-pile.svg)

### Question 20 — Force électromotrice

> [!INDICATION]
> Écrire les demi-équations à l’aide de protons pour employer les potentiels standard donnés à pH nul.

#### Solution

Pour les réductions $\mathrm{MnO_2+H^++e^-\rightleftharpoons MnO(OH)}$ et $\mathrm{Zn(OH)_2+2H^++2e^-\rightleftharpoons Zn+2H_2O}$, les solides purs et l’eau ont une activité égale à un. Les deux relations de Nernst donnent $E_{\mathrm{Mn}}=1{,}01-0{,}06\,\mathrm{pH}$ et $E_{\mathrm{Zn}}=-0{,}43-0{,}06\,\mathrm{pH}$ en volts. À pH identique, la différence vaut **1,44 V**, soit 0,06 V (4 %) de moins que la valeur nominale.

### Question 21 — Droites du domaine de stabilité de l’eau

> [!INDICATION]
> Faire apparaître les activités gazeuses $p_i/p^\circ$ dans chaque quotient.

#### Solution

Pour $\mathrm{O_2+4H^++4e^-\rightleftharpoons 2H_2O}$, Nernst donne $E_1=1{,}23+0{,}015\log_{10}(p_{\mathrm{O_2}}/p^\circ)-0{,}06\,\mathrm{pH}$. Pour $\mathrm{2H^++2e^-\rightleftharpoons H_2}$, $E_2=-0{,}030\log_{10}(p_{\mathrm{H_2}}/p^\circ)-0{,}06\,\mathrm{pH}$. En choisissant $p_i=p^\circ=1\ \mathrm{bar}$, joindre respectivement $(0;1{,}23)$ à $(14;0{,}39)$ et $(0;0)$ à $(14;-0{,}84)$, les potentiels étant en volts. Le domaine de l’eau est compris entre ces droites.

![Figure 2 — Droites de l’eau ajoutées au diagramme du zinc pour les pressions standard](figures/q21-potentiel-ph.svg)

### Question 22 — Origine du gonflement

> [!INDICATION]
> Chercher quelle espèce gazeuse peut être produite par une réaction avec le zinc.

#### Solution

À pH 14, le domaine du zinc métal est en dessous de la limite inférieure du domaine de l’eau. La corrosion du métal peut donc réduire l’eau en dihydrogène. En présence du solide hydroxydé, le bilan s’écrit $\mathrm{Zn(s)+2H_2O(l)\to Zn(OH)_2(s)+H_2(g)}$. L’accumulation de gaz augmente la pression interne de la pile.

## II.B — Thermodynamique de l’éclairage à acétylène

### Question 23 — Enthalpie standard de combustion

> [!INDICATION]
> Appliquer la loi de Hess en prenant l’eau à l’état gazeux.

#### Solution

Par mole d’acétylène, $\Delta_r H^\circ=\Delta_f H^\circ(\mathrm{H_2O(g)})+2\Delta_f H^\circ(\mathrm{CO_2(g)})-\Delta_f H^\circ(\mathrm{C_2H_2(g)})-\tfrac52\Delta_f H^\circ(\mathrm{O_2(g)})$. À 298 K, cela donne $-241{,}8+2(-393{,}5)-226{,}8-0=\mathbf{-1255{,}6\ \mathrm{kJ\,mol^{-1}}}$. La réaction est exothermique.

### Question 24 — Enthalpie libre et équilibre

> [!INDICATION]
> Exprimer l’entropie de réaction, puis convertir le logarithme népérien en logarithme décimal.

#### Solution

Avec les mêmes coefficients stœchiométriques, $\Delta_r S^\circ=188{,}8+2(213{,}7)-200{,}9-2{,}5(205{,}1)=-97{,}45\ \mathrm{J\,mol^{-1}\,K^{-1}}$. D’où $\Delta_r G^\circ=\Delta_r H^\circ-T\Delta_r S^\circ\simeq -1226{,}6\ \mathrm{kJ\,mol^{-1}}$. Comme $\Delta_r G^\circ=-RT\ln K^\circ$, $\log_{10}K^\circ=-\Delta_r G^\circ/(RT\ln 10)\simeq215$. L’équilibre à 298 K favorise très fortement les produits.

### Question 25 — Bilan enthalpique adiabatique

> [!INDICATION]
> Compter toutes les espèces finales, y compris le réactif en excès.

#### Solution

La transformation totale d’une mole d’acétylène laisse 1 mol de vapeur d’eau, 2 mol de dioxyde de carbone et 2,5 mol de dioxygène. À pression constante sans échange de chaleur, la variation d’enthalpie est nulle. Un chemin de calcul consiste à faire réagir à 298 K, puis à échauffer les gaz finaux. Avec les capacités supposées constantes, $0=\Delta_r H^\circ(298)\,(1\ \mathrm{mol})+(36{,}2+2\times37{,}1+2{,}5\times29{,}4)(T_f-298)$. L’enthalpie doit être exprimée en joules, d’où $T_f\simeq7{,}13\times10^3\ \mathrm K$.

### Question 26 — Portée du modèle de flamme

> [!INDICATION]
> Convertir la température publiée dans la même unité que le résultat du bilan.

#### Solution

Les $3000\,^\circ\mathrm C$ cités valent environ 3273 K, bien en dessous des 7126 K de Q25. Aux températures élevées, les capacités calorifiques varient et la dissociation de produits absorbe de l’énergie. Dans une flamme réelle, les pertes thermiques et la composition des gaz peuvent aussi différer des hypothèses retenues.

### Question 27 — Influence du diazote de l’air

> [!INDICATION]
> Ajouter au bilan les moles de diazote accompagnant les cinq moles de dioxygène.

#### Solution

L’air à 80 % de diazote et 20 % de dioxygène apporte $5\times 80/20=20$ moles supplémentaires de diazote. Le dénominateur de Q25 augmente de $20\times28{,}7=574\ \mathrm{J\,K^{-1}}$. Ainsi $T_f=298+1{,}2556\times10^6/(183{,}9+574)\simeq1955\ \mathrm K$, soit environ $1680\,^\circ\mathrm C$. À chaleur libérée identique, la capacité calorifique supplémentaire abaisse la température. Le modèle reproduit le sens de l’écart annoncé.

### Question 28 — Autonomie et cohérence des valeurs documentaires

> [!INDICATION]
> Pour la comparaison historique, ramener la durée citée à une même masse de produit.

#### Solution

Le document 1 annonce 25 h par kilogramme à son débit de référence. À cette échelle, la masse donnée dans la question correspond à $0{,}48\times25=12\ \mathrm h$. Ce résultat est la valeur documentaire de comparaison. L’estimation indépendante à partir du fonctionnement du générateur reste hors de la présente correction.

### Question 29 — Bilan d’eau du générateur

Le dimensionnement et le nombre de remplissages de ce générateur d’acétylène ne sont pas traités dans cette édition.

### Question 30 — Variation du volume de solide

> [!INDICATION]
> Comparer deux volumes molaires de solides à l’aide de $M/\rho$.

#### Solution

Pour une mole, le carbure occupe $64{,}1/2{,}22=28{,}9\ \mathrm{cm^3}$ et l’hydroxyde $74{,}1/2{,}21=33{,}5\ \mathrm{cm^3}$. La conversion d’une mole de solide en une mole de solide s’accompagne donc d’une augmentation d’environ 16 % du volume solide. Ce gonflement, auquel s’ajoute un dégagement gazeux, explique la nécessité d’un espace libre.

## III.A — Du triester au ricinoléate de méthyle

### Question 31 — Stéréoisomères du ricinoléate de méthyle

> [!INDICATION]
> Compter séparément la géométrie de la liaison double et les configurations du carbone portant OH.

#### Solution

En numérotant depuis le carbonyle de l’ester, la liaison C9=C10 porte deux substituants différents à chaque extrémité et C12 porte quatre substituants différents. Il existe donc $2\times2=4$ stéréoisomères. La molécule de la figure 8 est chirale. Son énantiomère conserve la géométrie $9Z$ de l’alcène et inverse C12. En projection de Fischer du seul centre C12 (liaisons verticales vers l’arrière), cet énantiomère s’écrit comme suit.

![Figure 3 — Projection de Fischer du carbone 12 de l’énantiomère du composé 2](figures/q31-enantiomere.svg)

### Question 32 — Descripteurs CIP

> [!INDICATION]
> Pour départager les chaînes carbonées voisines de C12, avancer jusqu’à la double liaison.

#### Solution

Sur chaque carbone de C9=C10, le carbone de la chaîne a priorité sur H. Les deux chaînes sont du même côté, d’où **$9Z$**. À C12, OH est premier et H dernier. Les carbones C11 et C13 portent chacun $[\mathrm C,\mathrm H,\mathrm H]$. Au rang suivant, C10 vinylique donne $[\mathrm C,\mathrm C,\mathrm H]$ et C14 saturé $[\mathrm C,\mathrm H,\mathrm H]$. La chaîne vers la double liaison est donc deuxième. Avec H vers l’arrière sur la figure 8, $1\to2\to3$ tourne dans le sens horaire, d’où **$12R$**.

### Question 33 — Passage du triester à l’ester méthylique

> [!INDICATION]
> Isoler d’abord la chaîne grasse sous forme d’acide, puis considérer une estérification de Fischer.

#### Solution

Une hydrolyse du triester donne le glycérol et trois acides ricinoléiques $\mathrm{RCO_2H}$ (en saponification basique, acidifier les carboxylates en fin de première étape). Les acides sont ensuite estérifiés avec le méthanol en catalyse acide.

Le doublet de l’oxygène carbonylé capte un proton. Le doublet du méthanol attaque le carbone du carbonyle activé, tandis que les électrons $\pi$ vont sur O. Des transferts de proton conduisent à $\mathrm{RC(OH)(OH_2^+)(OCH_3)}$. Un doublet de OH reforme C=O avec départ d’eau. La déprotonation donne $\mathrm{RCO_2CH_3}$ et régénère le catalyseur.

### Question 34 — Équation de transestérification

> [!INDICATION]
> Chaque molécule de ricinoléine porte trois fonctions ester.

#### Solution

En notant R la chaîne de l’acide ricinoléique, $\mathrm{C_3H_5(OCOR)_3+3\,CH_3OH\rightleftharpoons HOCH_2CH(OH)CH_2OH+3\,RCO_2CH_3}$. Les trois groupes acyle passent sur trois molécules de méthanol. La base catalytique n’entre pas dans le bilan.

## III.B — Valorisation de l’heptanal

### Question 35 — Attribution des six signaux RMN

> [!INDICATION]
> Écrire le motif $\mathrm{Ph{-}CH=C(C_5H_{11}){-}CHO}$ avant de compter les protons voisins.

#### Solution

À **9,53 ppm** (s, 1 H), le proton aldéhydique est déblindé et son carbone voisin ne porte pas H. Entre **7,53 et 7,38 ppm** (m, 5 H) se trouvent les cinq protons aromatiques, dont les couplages se superposent. À **7,21 ppm** (s, 1 H), le proton vinylique du motif conjugué est porté par le carbone lié au phényle et n’a pas de voisin vinylique protoné.

À **2,52 ppm** (t, 2 H), le premier méthylène de la chaîne pentyle est allylique, couplé aux deux H du méthylène suivant. Les **1,55–1,32 ppm** (m, 6 H) regroupent les trois méthylènes saturés internes, avec des couplages et déplacements voisins. À **0,91 ppm** (t, 3 H), le méthyle terminal, en environnement aliphatique, est couplé aux deux H du dernier méthylène.

### Question 36 — Bandes infrarouges

> [!INDICATION]
> Associer chaque nombre d’onde à une vibration de liaison.

#### Solution

Les élongations sont celles de la liaison C–H aldéhydique vers $2710\ \mathrm{cm^{-1}}$, de C=O vers $1680\ \mathrm{cm^{-1}}$ et de C=C vers $1620\ \mathrm{cm^{-1}}$. La conjugaison $\mathrm{O=C{-}C=C}$ diminue le caractère double du carbonyle et sa constante de force, déplaçant son élongation vers les nombres d’onde plus faibles.

### Question 37 — Aldolisation croisée puis crotonisation

> [!INDICATION]
> Identifier l’aldéhyde qui fournit un énolate, puis décomposer la déshydratation en deux étapes.

#### Solution

Posons $R=n$-pentyle. L’heptanal $\mathrm{RCH_2CHO}$ possède des H en $\alpha$. L’hydroxyde en arrache un et donne l’énolate, dont la forme carbanionique est $\mathrm{RCH^-CHO}$. Son carbone nucléophile attaque le carbone de $\mathrm{PhCHO}$ et la liaison $\pi$(C=O) s’ouvre sur O. L’alcoolate $\mathrm{PhCH(O^-)CH(R)CHO}$ prélève un proton à l’eau et donne le $\beta$-hydroxyaldéhyde.

La crotonisation suit une élimination E1cb. La base arrache d’abord le H en $\alpha$ restant pour former la base conjuguée stabilisée par le carbonyle. Puis les électrons forment la double liaison C=C avec départ de $\mathrm{OH^-}$, donnant $\mathrm{PhCH=C(R)CHO}$.

### Question 38 — Produit d’autocondensation

> [!INDICATION]
> L’énolate de l’heptanal peut rencontrer une deuxième molécule d’heptanal.

#### Solution

L’aldolisation entre deux heptanals, suivie de la déshydratation, donne $\mathrm{OHC{-}C(C_5H_{11})=CH{-}(CH_2)_5CH_3}$, le **2-pentylnon-2-énal**. Le bilan $2\,\mathrm{C_7H_{14}O}\to\mathrm{C_{14}H_{26}O}+\mathrm{H_2O}$ rend compte de la formule. Le proton vinylique est voisin d’un méthylène et donne le triplet à 6,44 ppm.

### Question 39 — Rôle du chauffage

> [!INDICATION]
> Distinguer le produit d’addition de celui de déshydratation.

#### Solution

Les trois méthodes visent l’aldéhyde conjugué. Le chauffage favorise la crotonisation de l’aldol. Avant cette élimination, le produit attendu est $\mathrm{Ph{-}CH(OH){-}CH(C_5H_{11}){-}CHO}$.

### Question 40 — Ajout de l’heptanal et proportions

> [!INDICATION]
> Comparer les rencontres possibles de l’énolate avec les deux électrophiles.

#### Solution

L’heptanal est ajouté sur quatre heures, ce qui le maintient à faible concentration instantanée. Le benzaldéhyde, en excès (1,4 équivalent), est l’électrophile le plus disponible et ne fournit pas d’énolate. Ces choix favorisent la condensation croisée et limitent l’autocondensation de l’heptanal.

### Question 41 — Réaction de Cannizzaro

> [!INDICATION]
> Revenir au milieu exigé par la dismutation du benzaldéhyde.

#### Solution

La réaction de Cannizzaro menant au benzoate et à l’alcool benzylique requiert ici un milieu aqueux fortement basique. Les conditions 2 et 3 sont sans solvant ajouté et emploient d’autres catalyseurs que la solution de KOH. Elles écartent ce milieu favorable à la dismutation. Le tableau signale encore 6 % de produit d’autocondensation dans les deux cas.

### Question 42 — Comparaison des trois méthodes

> [!INDICATION]
> Lire distinctement la conversion, les proportions des produits et les conditions du procédé.

#### Solution

La conversion de l’heptanal passe de 90 % à 99 % ou davantage et les méthodes 2 et 3 économisent le solvant eau/diéthylèneglycol. La méthode 2 prend 1 h sans addition sur quatre heures. Le catalyseur solide de la méthode 3 peut être séparé puis réutilisé. En contrepartie, la part de jasminaldéhyde parmi 8 et 10 descend de 98,5 % à 94 % dans les deux cas. La méthode 3 chauffe six heures à 140 °C et emploie quinze équivalents de benzaldéhyde.

## III.C — Fonctionnalisation et purification

### Question 43 — Régiosélectivité de l’addition ionique

> [!INDICATION]
> Comparer les deux carbocations auxquels pourrait conduire la protonation de l’alcène terminal.

#### Solution

Sans initiateur radicalaire, les électrons de C=C fixent H de HBr et le doublet de H–Br revient au bromure. La protonation du carbone terminal de $\mathrm{HOOC(CH_2)_8CH=CH_2}$ donne un carbocation secondaire $\mathrm{HOOC(CH_2)_8CH^+CH_3}$, plus stable que l’autre carbocation, primaire. Le bromure attaque le centre plan par l’une ou l’autre face. L’addition de Markovnikov fournit majoritairement l’**acide 10-bromoundécanoïque**, $\mathrm{HOOC(CH_2)_8CH(Br)CH_3}$, en mélange racémique.

### Question 44 — Purification par recristallisation

> [!INDICATION]
> Séparer le rôle de l’eau chaude de celui du refroidissement, puis représenter le montage de dissolution.

#### Solution

Le solide brut est dissous dans un minimum d’eau chaude. Les impuretés insolubles sont, au besoin, filtrées à chaud. En refroidissant lentement, le produit, moins soluble à froid, cristallise tandis que les impuretés solubles restent dans les eaux mères. Les cristaux sont filtrés, rincés avec un peu d’eau froide et séchés.

![Figure 4 — Montage de dissolution à chaud pour la recristallisation dans l’eau](figures/q44-recristallisation.svg)

## III.D — Polyamides et absorption d’eau

### Question 45 — Formation d’une liaison amide

> [!INDICATION]
> Faire suivre l’addition sur le carbonyle de l’élimination du chlorure.

#### Solution

Écrivons $\mathrm{Ar}=p\text{-}\mathrm{C_6H_4}$. Le doublet de l’une des amines de $\mathrm{H_2N{-}Ar{-}NH_2}$ attaque un carbonyle de $\mathrm{ClCO{-}Ar{-}COCl}$. La liaison $\pi$ s’ouvre sur O. L’intermédiaire tétraédrique porte $\mathrm{O^-}$ et $\mathrm{NH_2^+{-}Ar{-}NH_2}$. Le doublet de $\mathrm{O^-}$ reforme C=O, le chlorure part et une déprotonation livre $\mathrm{ClCO{-}Ar{-}CO{-}NH{-}Ar{-}NH_2}$. Le sous-produit formel est le chlorure d’hydrogène $\mathrm{H{-}Cl}$, capté en présence d’amine libre sous forme de chlorure d’ammonium substitué. Les fonctions terminales permettent de poursuivre la polycondensation.

### Question 46 — Absorption d’eau des polyamides

> [!INDICATION]
> Compter les sites de liaison hydrogène par masse de motif.

#### Solution

L’eau forme des liaisons hydrogène avec les oxygènes des carbonyles (accepteurs) et les N–H des amides (donneurs). Le Rilsan comporte une fonction amide pour dix méthylènes, soit environ $1/183=5{,}5$ mmol d’amides par gramme. Le nylon et le Kevlar en ont deux par motif, soit environ $2/226=8{,}8$ et $2/238=8{,}4$ mmol par gramme respectivement. La faible densité de sites polaires et la longue chaîne hydrocarbonée du Rilsan expliquent sa faible affinité pour l’eau. La structure du matériau intervient aussi dans l’accessibilité de ces sites. À 50 % d’humidité, le tableau donne 0,9 % d’absorption pour le Rilsan, 2,5 % pour le nylon et 4,5 % pour le Kevlar. Léger (densité 1,03), le Rilsan limite donc la prise d’eau d’un équipement sportif exposé à l’humidité.
