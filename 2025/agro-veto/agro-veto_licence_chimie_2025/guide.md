# Agro-Véto Licence — Chimie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

## Aborder le sujet

Les parties se traitent indépendamment. Dans A et B, indiquez ce qui reste fixé avant d’interpréter un changement de température ou de concentration. Dans C, distinguez le premier calcul de solubilité du modèle corrigé après hydrolyse du carbonate. En D, suivez les mêmes carbones d’une molécule à l’autre avant d’identifier la transformation.

## Partie A — Thermodynamique du vaporeformage

### A1 — Origine des enthalpies

> [!INDICATION]
> Quelle est la réaction de formation de l’espèce à partir de l’élément dans son état standard de référence ?

#### Solution

À 298 K, $\mathrm{H_2(g)}$ est l’état standard de référence de l’élément hydrogène. Sa réaction de formation à partir de cet état a un bilan nul. Par convention, $\Delta_f H^\circ(\mathrm{H_2(g)})=0$.

### A2 — Approximation d’Ellingham

> [!INDICATION]
> Examiner la variation des grandeurs standard entre deux changements d’état.

#### Solution

Dans un domaine de température sans changement d’état, on néglige la variation de $\Delta_r H^\circ$ et de $\Delta_r S^\circ$ avec $T$, en négligeant $\Delta_r C_p^\circ$. Il en résulte $\Delta_r G^\circ(T)\simeq\Delta_r H^\circ-T\Delta_r S^\circ$, affine en $T$.

### A3 — Bilan enthalpique

> [!INDICATION]
> Appliquer la loi de Hess en pondérant chaque valeur par son coefficient stœchiométrique.

#### Solution

À 1173 K comme à 298 K dans l’approximation adoptée, $\Delta_r H_1^\circ=(-110{,}5+3\times0)-(-74{,}4-241{,}8)=\boldsymbol{+205{,}7\ \mathrm{kJ\,mol^{-1}}}$. La réaction de vaporeformage est endothermique.

### A4 — Bilan entropique

> [!INDICATION]
> Comparer les coefficients gazeux avant de vérifier le signe du calcul.

#### Solution

$\Delta_r S_1^\circ=213+3(130{,}7)-186{,}3-188{,}8=\boldsymbol{+230\ \mathrm{J\,mol^{-1}\,K^{-1}}}$. On passe de deux à quatre moles gazeuses par mole d’avancement. Ce gain de deux est cohérent avec l’accroissement d’entropie.

### A5 — Constante d’équilibre

> [!INDICATION]
> Employer la même unité d’énergie pour $T\Delta_r S^\circ$ et $\Delta_r H^\circ$.

#### Solution

À 1173 K, $\Delta_rG_1^\circ=205{,}7-1173\times0{,}230=\boldsymbol{-64{,}1\ \mathrm{kJ\,mol^{-1}}}$. De $\Delta_rG_1^\circ=-RT\ln K_1^\circ$, on déduit $K_1^\circ=\exp(64090/(8{,}31\times1173))\simeq\boldsymbol{7{,}2\times10^2}$, sans unité.

### A6 — Action du catalyseur

> [!INDICATION]
> Distinguer une modification du chemin réactionnel et une modification de l’état final.

#### Solution

Le catalyseur fournit une voie réactionnelle dont la barrière d’activation est plus faible. Il augmente la vitesse d’approche de l’équilibre, est régénéré au cours du mécanisme et conserve la même constante d’équilibre.

### A7 — Choix de la température

> [!INDICATION]
> Distinguer la loi d’Arrhenius et la loi de Van ’t Hoff.

#### Solution

Du point de vue cinétique, une température élevée augmente la constante de vitesse pour une énergie d’activation positive. Du point de vue thermodynamique, $d\ln K_1^\circ/dT=\Delta_rH_1^\circ/(RT^2)>0$. Chauffer favorise donc aussi l’équilibre dans le sens endothermique de formation des produits.

### A8 — Équation globale

> [!INDICATION]
> Quel intermédiaire se simplifie lorsque les deux étapes sont ajoutées ?

#### Solution

Le CO produit lors de la première étape est consommé lors de la seconde. La somme donne $\mathrm{CH_4(g)+2H_2O(g)\rightarrow CO_2(g)+4H_2(g)}$.

### A9 — Masse de dioxyde de carbone

> [!INDICATION]
> Le rapport molaire de A8 est-il le rapport massique ?

#### Solution

Pour $1{,}00\ \mathrm{kg}$ de $\mathrm{H_2}$, on forme $1000/(2{,}0\times4)=125\ \mathrm{mol}$ de $\mathrm{CO_2}$. Sa masse vaut $125\times44=5500\ \mathrm g$, soit **5,5 kg de $\mathrm{CO_2}$**.

### A10 — Comparaison à l’émission industrielle

> [!INDICATION]
> Quelle dépense d’énergie le bilan stœchiométrique omet-il ?

#### Solution

Les 5,5 kg représentent le seul carbone contenu dans le méthane transformé selon A8. Le procédé industriel doit aussi fournir la chaleur du vaporeformage, produire la vapeur et porter les flux à haute température. Brûler un combustible pour ces besoins engendre des émissions supplémentaires. Le bilan en équivalent $\mathrm{CO_2}$ du procédé peut ainsi dépasser 10 kg par kg de dihydrogène.

## Partie B — Cinétique du reformage du méthanol

### B1 — Loi de vitesse

> [!INDICATION]
> L’ordre d’un produit peut être négatif, mais son signe se déduit de l’expérience.

#### Solution

Avec les notations du sujet, $v=k[\mathrm{CH_3OH}]^\alpha[\mathrm{H_2O}]^\beta[\mathrm{H_2}]^\delta$. L’ordre en $\mathrm{CO_2}$ est nul dans les conditions étudiées.

### B2 — Mesure différentielle de l’ordre

> [!INDICATION]
> Comment n’attribuer la variation de vitesse qu’au méthanol ?

#### Solution

À température, pression et masse de catalyseur fixées, faire varier la concentration de méthanol en maintenant celles de l’eau et du dihydrogène constantes. On déduit la vitesse instantanée de la pente locale de la concentration en fonction du temps, par exemple de la pente initiale pour une série d’essais. La loi devient $v=k_{\rm app}[\mathrm{CH_3OH}]^\alpha$. La pente de la droite $\ln v$ en fonction de $\ln[\mathrm{CH_3OH}]$ donne $\alpha$ à unités fixées. On peut répéter avec un autre couple de concentrations maintenues constantes.

### B3 — Ordres partiels

> [!INDICATION]
> Associer chaque pente à l’espèce placée en abscisse.

#### Solution

Les figures 1, 2 et 3 donnent respectivement **$\alpha=0{,}7$, $\beta=0{,}1$ et $\delta=-0{,}2$**. Un ordre expérimental peut être fractionnaire et différer du coefficient stœchiométrique.

### B4 — Inhibition

> [!INDICATION]
> À concentrations de méthanol et d’eau constantes, quel est l’effet de multiplier $[\mathrm{H_2}]$ par deux ?

#### Solution

Le facteur correspondant est $2^{-0,2}<1$. Ajouter du dihydrogène réduit la vitesse de réaction à température et autres concentrations fixées. C’est un effet inhibiteur.

### B5 — Dimension de la constante

> [!INDICATION]
> Faire la somme algébrique des trois ordres avant de diviser l’unité de vitesse.

#### Solution

L’ordre global vaut $0{,}7+0{,}1-0{,}2=0{,}6$. Avec les concentrations en $\mathrm{mol\,L^{-1}}$, l’unité de $k$ est donc **$(\mathrm{mol\,L^{-1}})^{0,4}\,\mathrm{g^{-1}\,s^{-1}}$**, où le gramme se rapporte au catalyseur.

### B6 — Loi d’Arrhenius

> [!INDICATION]
> Écrire la constante cinétique en fonction de la température absolue.

#### Solution

$k(T)=A\exp[-E_a/(RT)]$, où $E_a$ est l’énergie d’activation et $A$ le facteur préexponentiel, supposés constants dans l’intervalle étudié. Équivalemment, $d\ln k/dT=E_a/(RT^2)$.

### B7 — Énergie d’activation

> [!INDICATION]
> Prendre le logarithme du rapport pour éliminer $A$.

#### Solution

En numérotant les températures par ordre croissant, $\ln(k_2/k_1)=E_a(1/T_1-1/T_2)/R$. Il vient $E_a=8{,}31\ln(82{,}9/32{,}8)/(1/245-1/275)\simeq\boldsymbol{17{,}3\ \mathrm{kJ\,mol^{-1}}}$.

## Partie C — Carbonates, oxydes de fer et stockage du carbone

### C1 — Fer neutre

> [!INDICATION]
> Le cœur argon contient dix-huit électrons.

#### Solution

Pour le fer, $Z=26$. La configuration fondamentale est $1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^6\,4s^2$, soit **$[\mathrm{Ar}]\,3d^6\,4s^2$**.

### C2 — Électrons de valence

> [!INDICATION]
> Pour un élément de transition, considérer aussi la sous-couche d incomplète.

#### Solution

Les six électrons 3d sont associés à $n=3,\ \ell=2$ et les deux électrons 4s à $n=4,\ \ell=0$. Le fer possède ainsi huit électrons de valence.

### C3 — Répartition dans 3d

> [!INDICATION]
> Combien d’orbitales de même énergie contient la sous-couche ?

#### Solution

D’après la règle de Hund, la configuration de plus basse énergie d’une sous-couche dégénérée maximise le nombre d’électrons célibataires de spins parallèles. Les cinq orbitales 3d reçoivent d’abord chacune un électron. Le sixième s’apparie de spin opposé dans l’une d’elles. Répartition possible : $[\uparrow\downarrow]\ [\uparrow]\ [\uparrow]\ [\uparrow]\ [\uparrow]$.

### C4 — Ion ferrique

> [!INDICATION]
> Le document 2 impose de retirer d’abord les électrons de plus grand nombre quantique principal.

#### Solution

Le départ des deux électrons 4s puis d’un électron 3d donne $\mathrm{Fe^{3+}}$ de configuration **$[\mathrm{Ar}]\,3d^5$**. La sous-couche d est à moitié remplie, situation de stabilité particulière indiquée dans le document 2.

### C5 — Lewis et géométrie du carbonate

> [!INDICATION]
> Distinguer le nombre d’électrons à placer et le nombre de directions de liaison autour de C.

#### Solution

L’ion contient $4+3\times6+2=24$ électrons de valence. Une forme de Lewis est $[{}^-\mathrm O{-}\mathrm C(=\mathrm O){-}\mathrm O^-]^{2-}$. Chaque O simplement lié porte trois doublets libres et une charge $-1$. L’O doublement lié possède deux doublets libres. C a trois domaines liants et aucun doublet libre. Le type VSEPR $\mathrm{AX_3}$ donne un **triangle plan** dont C est le centre et les trois O les sommets.

### C6 — Équivalence des liaisons

> [!INDICATION]
> Permuter l’oxygène porteur de la double liaison dans le schéma de Lewis.

#### Solution

Il existe trois formes mésomères équivalentes. En notant les oxygènes a, b et c, on a successivement $(\mathrm{C=O_a,C-O_b^-,C-O_c^-})$, $(\mathrm{C-O_a^-,C=O_b,C-O_c^-})$ et $(\mathrm{C-O_a^-,C-O_b^-,C=O_c})$. Les électrons sont délocalisés. Les trois liaisons ont donc la même longueur, intermédiaire entre simple et double, avec un ordre moyen $4/3$. Les trois angles valent **120°**.

### C7 — Première estimation de la solubilité

> [!INDICATION]
> Écrire le tableau de dissolution d’un sel 1:1, sans hydrolyse du carbonate.

#### Solution

Pour $\mathrm{FeCO_3(s)\rightleftharpoons Fe^{2+}+CO_3^{2-}}$, on aurait $[\mathrm{Fe^{2+}}]=[\mathrm{CO_3^{2-}}]=s_0$. Il viendrait $K_s=(s_0/c^\circ)^2$, d’où **$s_0=10^{-5,35}=4{,}47\times10^{-6}\ \mathrm{mol\,L^{-1}}$**, avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$.

### C8 — Hydrolyse d’une solution de carbonate

> [!INDICATION]
> Tester l’approximation de réaction quasi totale avant de la retenir.

#### Solution

Considérons le carbonate initialement dissous à la concentration $s_0$. Il réagit selon $\mathrm{CO_3^{2-}+H_2O\rightleftharpoons HCO_3^-+OH^-}$, avec $K_b=K_e/K_{a2}=10^{-3,7}$. Pour un avancement volumique $x$ et des concentrations exprimées en $\mathrm{mol\,L^{-1}}$, $x^2/(s_0-x)=K_b c^\circ$. La racine positive est $x=4{,}37\times10^{-6}\ \mathrm{mol\,L^{-1}}$, soit 98 % de $s_0$. On a $[\mathrm{OH^-}]\simeq x\gg 10^{-7}\ \mathrm{mol\,L^{-1}}$, soit **pH 8,64**. À ce pH, $[\mathrm{CO_2}]/[\mathrm{HCO_3^-}]\simeq10^{6,4-8,64}<0{,}01$. La première hydrolyse convertit presque tout le carbonate, et il faut donc reprendre la dissolution en sa présence.

### C9 — Dissolution et hydrolyse couplées

> [!INDICATION]
> Additionner les deux équations et multiplier leurs constantes.

#### Solution

Le bilan est $\mathrm{FeCO_3(s)+H_2O(l)\rightleftharpoons Fe^{2+}(aq)+HCO_3^-(aq)+OH^-(aq)}$. Sa constante est $K=K_s K_e/K_{a2}=10^{-10,7-14,0+10,3}=\boldsymbol{10^{-14,4}}$.

### C10 — Solubilité couplée

> [!INDICATION]
> Compter les trois espèces formées pour une mole de solide dissoute.

#### Solution

Dans le modèle de C9, $[\mathrm{Fe^{2+}}]\simeq[\mathrm{HCO_3^-}]\simeq[\mathrm{OH^-}]\simeq s$, donc $K\simeq(s/c^\circ)^3$. On obtient $s\simeq10^{-4,8}=\boldsymbol{1{,}6\times10^{-5}\ \mathrm{mol\,L^{-1}}}$. Avec $M(\mathrm{FeCO_3})=115{,}8\ \mathrm{g\,mol^{-1}}$, cela représente environ **$1{,}8\ \mathrm{mg\,L^{-1}}$**.

### C11 — Contrôle du modèle

> [!INDICATION]
> Situer le pH par rapport aux deux pKa du carbone dissous.

#### Solution

Avec $[\mathrm{OH^-}]\simeq10^{-4,8}\ \mathrm{mol\,L^{-1}}$, la solution saturée est à **pH 9,2**. On a $[\mathrm{CO_3^{2-}}]/[\mathrm{HCO_3^-}]\simeq10^{9,2-10,3}\simeq0{,}08$ et $[\mathrm{CO_2}]/[\mathrm{HCO_3^-}]\simeq10^{6,4-9,2}\simeq0{,}0016$. L’hydrogénocarbonate domine, ce qui justifie le bilan approché.

### C12 — Cations de la magnétite

> [!INDICATION]
> Combiner le nombre total de cations avec l’électroneutralité.

#### Solution

Si $x$ et $y$ désignent les nombres de Fe(II) et Fe(III) par formule, $x+y=3$ et $2x+3y=8$ pour compenser les quatre ions oxyde. D’où $x=1$ et $y=2$. La répartition en nombre est **33,3 % de Fe(II) et 66,7 % de Fe(III)**.

### C13 — Identification de l’oxydant et du réducteur

> [!INDICATION]
> Quels nombres d’oxydation changent dans la réaction (5) ?

#### Solution

Dans $\mathrm{FeCO_3}$, Fe est au degré +II. Dans la magnétite, deux des trois Fe sont au degré +III. Le fer est donc l’élément oxydé, avec perte de deux électrons au total. H passe de +I dans l’eau à 0 dans $\mathrm{H_2}$ et reçoit ces deux électrons. L’hydrogène est réduit. Le carbone reste au degré +IV.

### C14 — Production couplée à l’oxydation de FeO

> [!INDICATION]
> Équilibrer d’abord O et H en milieu acide, puis les charges.

#### Solution

L’oxydation s’écrit $\mathrm{2FeO(s)+H_2O(l)\rightarrow Fe_2O_3(s)+2H^++2e^-}$. La réduction est $\mathrm{2H^++2e^-\rightarrow H_2(g)}$. Par addition, $\boldsymbol{\mathrm{2FeO(s)+H_2O(l)\rightarrow Fe_2O_3(s)+H_2(g)}}$.

### C15 — Potentiel thermodynamique

> [!INDICATION]
> Dans le terme logarithmique entrent les activités du système dans son état actuel.

#### Solution

À la température considérée, $\Delta_rG=\Delta_r G^\circ+RT\ln Q$, où $Q$ est le produit des activités affectées de leurs coefficients stœchiométriques algébriques.

### C16 — État d’équilibre

> [!INDICATION]
> Substituer les valeurs à l’équilibre dans la relation précédente.

#### Solution

Pour un équilibre chimique où l’avancement peut varier dans les deux sens, $\Delta_rG=0$ et $Q=K^\circ$. Ainsi $\Delta_rG^\circ=-RT\ln K^\circ$. En reportant cette expression dans C15, on obtient $\boldsymbol{\Delta_rG=RT\ln(Q/K^\circ)}$.

### C17 — Sens spontané

> [!INDICATION]
> Relier la variation de $G$ au signe de la variation de l’avancement.

#### Solution

À $T,P$ constantes, $dG=\Delta_rG\,d\xi<0$ lors d’une évolution spontanée. Si $Q/K^\circ<1$, $\Delta_rG<0$ et $d\xi>0$ (sens direct). Si $Q/K^\circ>1$, $d\xi<0$ (sens inverse). Pour $Q/K^\circ=1$, le système est à l’équilibre.

### C18 — Effet de la température sur le stockage

> [!INDICATION]
> Intégrer la loi de Van ’t Hoff en supposant l’enthalpie de réaction constante.

#### Solution

$d\ln K^\circ/dT=\Delta_rH^\circ/(RT^2)$. De 298 à 458 K et pour $\Delta_rH^\circ=-80400\ \mathrm{J\,mol^{-1}}$ constant, $\ln(K_{458}^\circ/K_{298}^\circ)=(\Delta_rH^\circ/R)(1/298-1/458)$. Partant de $K_{298}^\circ=10^{10,0}$, on trouve **$K_{458}^\circ\simeq1{,}2\times10^5$**. La diminution est cohérente avec l’exothermicité.

### C19 — Seuil de concentration

> [!INDICATION]
> Les deux solides purs ont une activité égale à 1.

#### Solution

Pour $\mathrm{MgO(s)+CO_2(aq)\rightleftharpoons MgCO_3(s)}$, $Q=1/a_{\rm CO_2}\simeq c^\circ/[\mathrm{CO_2}]$. La carbonatation est spontanée si $Q<K^\circ$, donc **$[\mathrm{CO_2}]>c^\circ/K^\circ\simeq8{,}4\times10^{-6}\ \mathrm{mol\,L^{-1}}$** dans l’approximation de la solution idéale.

### C20 — Faisabilité

> [!INDICATION]
> Convertir la solubilité maximale sous les conditions géologiques avant de la comparer au seuil.

#### Solution

Un litre d’eau a une masse voisine de 900 g dans les conditions du sujet. Il peut dissoudre environ $0{,}04\times900=36\ \mathrm g$ de $\mathrm{CO_2}$, soit une concentration de l’ordre de **$0{,}82\ \mathrm{mol\,L^{-1}}$**, en négligeant la variation de volume. Cet ordre de grandeur dépasse très largement le seuil de C19. La séquestration par carbonatation est donc thermodynamiquement possible. Sa vitesse relève d’une étude cinétique.

## Partie D — Stéréochimie et synthèse de quinones

### D1 — Hydrogénation de l’alcène

> [!INDICATION]
> Identifier la liaison qui fixe une molécule de dihydrogène.

#### Solution

Le palladium sur charbon (Pd/C) peut catalyser l’hydrogénation de la liaison $\mathrm{C=C}$ de l’acide itaconique par $\mathrm{H_2}$. Les deux groupes acide carboxylique sont conservés dans le MSA.

### D2 — Nomenclature

> [!INDICATION]
> Choisir la chaîne contenant les deux carbones carboxyliques et le plus petit indice du méthyle.

#### Solution

Le nom est **acide 2-méthylbutanedioïque**. Sa formule condensée est $\mathrm{HOOC{-}CH(CH_3){-}CH_2{-}COOH}$.

### D3 — Configurations du MSA

> [!INDICATION]
> Pour comparer deux carbones, déployer la première couche d’atomes qui permet de les départager.

#### Solution

C2 porte quatre groupes différents. Les priorités CIP sont $\mathrm{COOH>CH_2COOH>CH_3>H}$, les trois listes de rang suivant étant $(\mathrm{O,O,O})$, $(\mathrm{C,H,H})$ et $(\mathrm{H,H,H})$. Il existe **deux stéréoisomères**, représentés en Fischer ci-dessous. Les liaisons horizontales pointent vers le lecteur. Dans le dessin de gauche, le parcours 1 → 2 → 3 est horaire, mais H est en avant, d’où $S$. Le miroir est $R$.

![Figure 1 — Projections de Fischer des deux énantiomères du MSA.](figures/enantiomeres-msa.svg)

### D4 — Composition du produit

> [!INDICATION]
> Les deux faces de l’alcène ont-elles la même réactivité dans le milieu donné ?

#### Solution

Les deux produits sont des **énantiomères**. Les deux faces énantiotopiques de l’alcène plan ont la même probabilité d’hydrogénation avec des réactifs et un catalyseur achiraux. Les deux formes sont donc produites en proportions égales, soit un **mélange racémique**.

### D5 — Principe du reflux

> [!INDICATION]
> Quel trajet suit la matière vaporisée au cours du chauffage ?

#### Solution

Le chauffe-ballon accélère la transformation en maintenant le mélange à la température d’ébullition. Les vapeurs montent dans la partie centrale du réfrigérant à boules, s’y condensent et retombent dans le ballon. Le circuit d’eau de la double enveloppe est distinct du trajet des vapeurs. Le sommet reste ouvert à la pression atmosphérique.

![Figure 2 — Chauffage à reflux avec circulation d’eau et fixation du montage.](figures/reflux.svg)

### D6 — Indice d’insaturation

> [!INDICATION]
> L’oxygène ne change pas la formule de calcul pour un composé CHO.

#### Solution

Pour $\mathrm{C_7H_{10}O_5}$, l’indice vaut $(2\times7+2-10)/2=3$. En l’absence de cycles et de triples liaisons, chaque composé comporte **trois doubles liaisons**.

### D7 — Attribution des bandes IR

> [!INDICATION]
> Quelles fonctions donnent une bande isolée ou un doublet de bandes de carbonyle ?

#### Solution

La bande proche de $1700\ \mathrm{cm^{-1}}$ correspond au $\mathrm{C=O}$ d’un **acide carboxylique**. Les deux bandes, vers $1770$ et $1820\ \mathrm{cm^{-1}}$, correspondent aux deux modes d’élongation des carbonyles d’un **anhydride d’acide**. Ces attributions rendent compte des trois insaturations.

### D8 — Deux anhydrides mixtes

> [!INDICATION]
> Les deux groupes COOH du MSA sont inéquivalents. Lequel est acétylé dans chaque cas ?

#### Solution

Les deux connectivités sont $\mathrm{CH_3CO{-}O{-}CO{-}CH(CH_3){-}CH_2{-}COOH}$ et $\mathrm{HOOC{-}CH(CH_3){-}CH_2{-}CO{-}O{-}COCH_3}$. Dans les formules topologiques ci-dessous, le groupe méthyle permet de repérer l’extrémité du MSA qui a réagi.

![Figure 3 — Les deux anhydrides mixtes, 0 et 0bis.](figures/anhydrides-mixtes.svg)

### D9 — Substitution sur le chlorure d’éthanoyle

> [!INDICATION]
> Intercaler l’intermédiaire tétraédrique entre l’attaque et le départ du chlorure.

#### Solution

Prenons $\mathrm{RCOOH}$ comme l’extrémité réagissante du MSA. Un doublet de son oxygène hydroxyle attaque le carbone du carbonyle de $\mathrm{CH_3COCl}$. Le doublet $\pi(\mathrm{C=O})$ va sur O. On obtient $\mathrm{CH_3C(O^-)(Cl){-}O^+(H){-}C(O)R}$, où $\mathrm{C(O)R}$ désigne l’acyle $\mathrm{C(=O)R}$. Le doublet de l’oxyanion reforme le carbonyle et la liaison C–Cl donne son doublet à Cl. Une déprotonation de l’oxonium produit l’anhydride mixte $\mathrm{CH_3CO{-}O{-}COR}$. Le bilan libère HCl.

### D10 — Fermeture de l’anhydride cyclique

> [!INDICATION]
> Quel groupe sortant l’acétylation a-t-elle introduit ? Quelle attaque donne un cycle à cinq ?

#### Solution

La formation de l’anhydride mixte active l’un des carbonyles du MSA et fournit l’acétate comme groupe partant. Le doublet de l’oxygène hydroxyle du COOH encore libre attaque **le carbone de l’acyle issu du MSA** dans l’anhydride mixte. Les électrons $\pi$ vont sur O. Cette addition intramoléculaire donne un cycle à cinq et un intermédiaire tétraédrique. L’oxyanion reforme le carbonyle, la liaison entre ce carbone et l’oxygène de $\mathrm{{-}OCOCH_3}$ se rompt vers O. Le transfert du proton de l’oxonium à l’acétate laisse l’anhydride méthylsuccinique cyclique 1 et l’acide acétique.

### D11 — Réduction sélective de 2

> [!INDICATION]
> Comparer ce qui arrive à la cétone et au groupe carboxyle.

#### Solution

Le carbonyle de la cétone est réduit jusqu’au méthylène alors que le groupe acide carboxylique subsiste. Le noyau aromatique est aussi conservé. La réduction est **chimiosélective**.

### D12 — Rendement total

> [!INDICATION]
> Quelle fraction de la matière initiale reste après plusieurs rendements successifs ?

#### Solution

Les rendements se multiplient. Pour les cinq opérations indiquées, $\eta=0{,}95\times0{,}60\times0{,}85\times0{,}92\times0{,}30=0{,}134$, soit environ **13 %**.

### D13 — Nature du réactif R

> [!INDICATION]
> Quelle transformation ajoute un seul oxygène entre les deux carbones de l’alcène ?

#### Solution

Il s’agit d’une **époxydation**. Un peracide $\mathrm{R'C(=O)OOH}$ convient, par exemple l’acide méta-chloroperbenzoïque de formule $\mathrm{3{-}ClC_6H_4C(=O)OOH}$.

### D14 — Ouverture de l’époxyde

> [!INDICATION]
> Conserver les deux carbonyles et le méthyle du squelette de la ménadione.

#### Solution

Les deux carbones de l’ancienne double liaison sont désormais liés par une liaison simple et portent chacun OH. L’un est $\mathrm{CH(OH)}$, l’autre $\mathrm{C(OH)(CH_3)}$. La figure montre la molécule entière, sans indication stéréochimique.

![Figure 4 — Structure du diol intermédiaire.](figures/diol.svg)

### D15 — Déshydratation du diol

> [!INDICATION]
> Quel départ d’eau engendre le carbocation le plus substitué ? Quelle déprotonation rétablit la conjugaison ?

#### Solution

Sur le fragment $\mathrm{{-}CO{-}CH(OH){-}C(OH)(CH_3){-}CO{-}}$, la protonation du OH porté par le carbone méthylé permet le départ de $\mathrm{H_2O}$ avec le doublet C–O. Le cation $\mathrm{{-}CO{-}CH(OH){-}C^+(CH_3){-}CO{-}}$ est tertiaire. Le départ de l’autre OH donnerait le cation secondaire $\mathrm{{-}CO{-}CH^+{-}C(OH)(CH_3){-}CO{-}}$, moins stabilisé par les groupes alkyles. L’eau arrache ensuite H sur le carbone voisin porteur du OH conservé. Le doublet C–H forme $\mathrm{C=C}$ et régénère l’acide. Le système $\mathrm{O=C{-}C(OH)=C(CH_3){-}C=O}$ de 6 est **conjugué**, ce qui stabilise le produit d’élimination.

### D16 — Identification du fragment acyle

> [!INDICATION]
> Couper la liaison entre l’oxygène de 6 et le carbonyle introduit ; vérifier la position du groupe amino.

#### Solution

L’espèce 7 peut être le **chlorure de 4-aminobenzoyle**, $\mathrm{4{-}H_2N{-}C_6H_4{-}COCl}$. Son groupe acyle est transféré à l’oxygène du OH de 6 pour former l’ester 8. Le groupe amino est en position para par rapport au carbonyle.

### D17 — Lewis du dithionite

> [!INDICATION]
> Compter les électrons et vérifier les charges formelles après placement des doublets.

#### Solution

L’ion contient $2\times6+4\times6+2=38$ électrons de valence. Une forme de Lewis est $[{}^-\mathrm{O{-}S}(=\mathrm O){-}\mathrm S(=\mathrm O){-}\mathrm O^-]^{2-}$. Chaque S porte un doublet libre. Chaque O simplement lié porte trois doublets libres et une charge $-1$, chaque O doublement lié en porte deux. Sur chaque moitié de l’ion, on peut permuter les O par mésomérie.

### D18 — Transformation finale

> [!INDICATION]
> Suivre les deux carbonyles quinoniques dans l’aminaphtone.

#### Solution

La quinone 8 **subit une réduction** par le dithionite. Les deux $\mathrm{C=O}$ du noyau quinonique deviennent deux OH phénoliques, avec rétablissement du noyau aromatique hydroquinonique. Le bilan de la demi-réaction consomme deux électrons et deux protons.

## Sources

[Sujet officiel B–C25](https://concours-agro-veto.fr/sites/default/files/media/2025-10/sujet_b_2025_finale.pdf) · [Rapport du jury de chimie Licence 2025](https://concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_concours_licence_2025_ecrit_de_chimie.pdf)
