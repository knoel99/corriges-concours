# Mines-Ponts MP — Chimie 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi un béton protège-t-il normalement son armature, et pourquoi le dioxyde de carbone peut-il compromettre cette protection ? Le fil conducteur est l'hydroxyde de calcium : produit lors de la prise, il rend le milieu basique, puis se transforme en carbonate de calcium.

| Partie | Questions | Travail demandé |
|---|---:|---|
| A — Prise | 1 à 2 | Passer du bilan de matière au bilan d'enthalpie d'un calorimètre. |
| B — Basicité | 3 à 7 | Exploiter un titrage ; distinguer ce que mesurent conductimétrie et pH-métrie. |
| C — Carbonatation | 8 à 16 | Relier prédominance, précipitation et thermodynamique ; comparer les volumes des deux solides. |
| D — Corrosion | 17 à 22 | Distinguer stabilité du fer, passivation et courant de corrosion. |

**Gestion des 90 minutes, sans calculatrice.** On peut réserver 10 minutes à A, 18 à B, 32 à C, 25 à D et 5 à la relecture des signes et unités. Les questions de configuration électronique, de Lewis et de degrés d'oxydation sont accessibles indépendamment des calculs. Q22 se résout avec le tableau : une difficulté de lecture du diagramme de Q18 n'empêche pas de la traiter.

Dans cet extrait, certaines figures ne conservent pas leurs tracés. On établira notamment le résultat de Q4 sous une forme dans laquelle il ne reste qu'une lecture graphique à reporter.

## A) Prise d'un béton

On sépare deux bilans : la stœchiométrie détermine ce qui se trouve dans le calorimètre ; la calorimétrie détermine quelle chaleur il a fallu libérer pour élever la température de ce contenu.

### Q1
> [!INDICATION]
> Convertir les deux masses en quantités de matière avant de les comparer.

> [!INDICATION]
> Pour chacun des deux réactifs, calculer l'avancement qui l'épuiserait. Le premier épuisé fixe toute la composition finale.

#### Solution

Le ciment est ici **une seule espèce**, $\mathrm{Ca_3SiO_5}$ ; il n'y a pas lieu de revenir aux proportions de calcaire et d'argile du clinker. La masse molaire du silicate vaut $3\times40+28+5\times16=228$ en $\mathrm{g\,mol^{-1}}$. On introduit donc $1{,}00\,\mathrm{mol}$ de silicate. Pour l'eau, $90\,\mathrm g$ correspondent à $5{,}0\,\mathrm{mol}$.

Le silicate est épuisé pour un avancement de $1/2$ mole ; l'eau le serait pour $5/6$ de mole. **Le silicate est donc limitant et $\xi_f=0{,}50\,\mathrm{mol}$.**

| Espèce | Initialement (mol) | Variation (mol, si $\xi$ est en mol) | Finalement (mol) |
|---|---:|---:|---:|
| $\mathrm{Ca_3SiO_5}$ | $1{,}00$ | $-2\xi$ | $0$ |
| $\mathrm{H_2O}$ liquide | $5{,}0$ | $-6\xi$ | $2{,}0$ |
| Silicate hydraté $\mathrm{Ca_3Si_2O_7\cdot3H_2O}$ | $0$ | $+\xi$ | $0{,}50$ |
| $\mathrm{Ca(OH)_2}$ | $0$ | $+3\xi$ | $1{,}50$ |

> [!PIEGE]
> Les trois molécules d'eau figurant dans la formule de l'hydrate font partie du solide. Ne pas les ajouter aux deux moles d'eau liquide restante.

### Q2
> [!INDICATION]
> La température varie, mais une autre grandeur globale est conservée dans le calorimètre adiabatique à pression constante.

> [!INDICATION]
> Choisir un chemin fictif où la réaction a lieu avant l'échauffement. De quel mélange faut-il alors calculer la capacité thermique ?

#### Solution

Sous pression constante et en négligeant la capacité du calorimètre, le contenu n'échange pas d'enthalpie avec l'extérieur : $\Delta H=0$. Cela ne signifie pas que l'enthalpie **de réaction** est nulle. On calcule la variation totale selon deux étapes, ce qui est permis car $H$ est une fonction d'état.

1. À la température initiale, faire réagir le système jusqu'à $\xi_f$. La contribution chimique des phases condensées est estimée par $\xi_f\Delta_\mathrm rH^\circ$.
2. Chauffer le mélange **final**, sans changer sa composition, de $\Delta T=15{,}0\,\mathrm K$. La contribution thermique est $C_{p,f}\Delta T$, avec des capacités thermiques supposées constantes sur ce faible intervalle.

L'hydrate contribue pour $0{,}50\times340=170\,\mathrm{J\,K^{-1}}$, la portlandite pour $1{,}50\times80=120\,\mathrm{J\,K^{-1}}$, l'eau libre pour $2{,}0\times75=150\,\mathrm{J\,K^{-1}}$. On obtient ainsi $C_{p,f}=440\,\mathrm{J\,K^{-1}}$.

$$
\begin{aligned}
\Delta_\mathrm rH^\circ
&=-\frac{C_{p,f}\Delta T}{\xi_f}\\
&=-\frac{440\times15{,}0}{0{,}50}\,\mathrm{J\,mol^{-1}}.
\end{aligned}
$$

$$\boxed{\Delta_\mathrm rH^\circ\simeq-13{,}2\,\mathrm{kJ\,mol^{-1}}}$$

> [!METHODE]
> Deux contrôles rapides : l'élévation de température impose un signe négatif ; les $6{,}60\,\mathrm{kJ}$ libérés dans l'expérience correspondent à une demi-mole d'avancement, pas à une mole de réaction (1).

## B) Basicité d'un béton

Le titrant est un acide fort. Le pH renseigne sur les ions acides ou basiques restant en solution ; la conductivité, elle, reçoit une contribution de **tous** les ions mobiles, y compris les spectateurs.

### Q3
> [!INDICATION]
> Identifier les ions qui réagissent, puis rapprocher leur réaction d'un équilibre connu de l'eau pure.

#### Solution

L'acide chlorhydrique apporte $\mathrm{H_3O^+}$ et $\mathrm{Cl^-}$. Seul le premier réagit avec la base présente :

$$\mathrm{H_3O^+(aq)+OH^-(aq)\longrightarrow 2H_2O(l)}.$$

L'autoprotolyse de l'eau est écrite en sens inverse. L'activité du solvant étant prise égale à un, la constante cherchée est $\boxed{K^\circ=1/K_\mathrm e\simeq10^{14}}$ à $298\,\mathrm K$. Cette grande valeur justifie de faire le bilan de neutralisation comme celui d'une réaction quantitative.

### Q4
> [!INDICATION]
> Repérer sur une courbe conductimétrique le point où change le bilan des ions présents. Quelle quantité le volume versé mesure-t-il à cet endroit ?

> [!INDICATION]
> Calculer la concentration initiale en hydroxyde, puis utiliser le produit ionique de l'eau. Bien distinguer le volume initial de solution et le volume de titrant.

#### Solution

Le volume équivalent $v_E$ se lit à l'intersection des deux portions rectilignes. Pour neutraliser le contenu du prélèvement, il faut $cv_E$ moles d'oxonium. La stœchiométrie de Q3 étant de un pour un, cette quantité est aussi celle des hydroxydes initialement présents. La concentration cherchée **avant tout ajout** est donc

$$[\mathrm{OH^-}]_0=\frac{cv_E}{V_0}.$$

On assimile les activités aux concentrations rapportées à $c^\circ=1\,\mathrm{mol\,L^{-1}}$. Comme $\mathrm{pH}+\mathrm{pOH}=\mathrm pK_\mathrm e$, on obtient à $298\,\mathrm K$ :

$$
\begin{aligned}
\mathrm{pH}_0
&=14{,}00+\log_{10}\!\left(\frac{cv_E}{c^\circ V_0}\right)\\
&=14{,}00+\log_{10}\!\left(5{,}0\times10^{-3}\frac{v_E}{1\,\mathrm{mL}}\right).
\end{aligned}
$$

$$\boxed{\mathrm{pH}_0=11{,}70+\log_{10}\!\left(\frac{v_E}{1\,\mathrm{mL}}\right)}$$

Une cassure à l'échelle du millilitre correspond donc à un pH voisin de 12. L'extrait ne livre pas l'abscisse de la cassure : on ne peut pas en tirer un pH mesuré plus précis.

> [!PIEGE]
> Utiliser $K_s(\mathrm{Ca(OH)_2})$ comme une égalité supposerait un équilibre avec du solide. Titrer une solution prélevée et calculer la composition d'une solution saturée sont deux opérations différentes.

### Q5
> [!INDICATION]
> Suivre séparément l'oxonium et le chlorure d'une petite addition d'acide, d'abord avant puis après l'équivalence.

#### Solution

**Avant l'équivalence**, il reste de l'hydroxyde dans le bécher. L'oxonium versé est consommé aussitôt, le chlorure reste en solution. Du point de vue de la conduction, un ion chlorure se substitue à un ion hydroxyde nettement plus mobile. La quantité de calcium ne varie pas. La conductivité diminue donc à chaque ajout.

**À l'équivalence**, il ne reste d'excès ni d'acide ni de base. La solution conduit encore le courant par les ions calcium et chlorure. On observe un minimum et non un passage par zéro.

**Après l'équivalence**, faute d'hydroxyde à neutraliser, l'oxonium s'accumule en même temps que le chlorure. Les deux contributions s'ajoutent et l'oxonium conduit particulièrement bien : la branche montante est plus raide que la branche descendante.

Le titrant étant concentré, les volumes ajoutés sont faibles devant celui du prélèvement. À dilution négligeable, un même supplément de volume provoque, sur une branche donnée, une même variation de conductivité : on obtient deux portions de droites.

### Q6
> [!INDICATION]
> Dans la loi de Kohlrausch, chercher la variation de conductivité par mole de titrant, plutôt que la valeur de la conductivité au départ.

> [!INDICATION]
> Avant la cassure, une contribution ionique disparaît quand une autre apparaît. Après la cassure, les deux contributions apportées par le titrant subsistent.

#### Solution

La loi de Kohlrausch est $\sigma=\sum_i\Lambda_i^0[i]$, en unités cohérentes. On peut négliger la dilution ou travailler exactement, dans ce modèle, sur la conductivité corrigée $\sigma^*=\sigma(V_0+v)/V_0$. Dans $\sigma^*$, la contribution de chaque ion est proportionnelle à sa **quantité** et le calcium fournit une constante.

Pour un accroissement $\mathrm dv$ de volume avant l'équivalence, on gagne $c\,\mathrm dv$ moles de chlorure et on perd autant d'hydroxyde. Après l'équivalence, on gagne à la fois du chlorure et de l'oxonium. Les pentes s'écrivent donc

$$
\begin{aligned}
p_1&=\frac{c}{V_0}\left(\Lambda^0_{\mathrm{Cl^-}}-\Lambda^0_{\mathrm{OH^-}}\right),\\
p_2&=\frac{c}{V_0}\left(\Lambda^0_{\mathrm{Cl^-}}+\Lambda^0_{\mathrm{H_3O^+}}\right).
\end{aligned}
$$

Le facteur commun disparaît du rapport. Le numérateur de $p_2/p_1$ vaut $42{,}6$ et le dénominateur $-12{,}2$ dans les unités de la table :

$$\boxed{p_2/p_1\simeq-3{,}49}.$$

Si l'on compare la première pente à la deuxième, le rapport vaut $-0{,}286$. **Contrôle graphique à faire :** choisir deux points éloignés sur chaque branche, calculer les deux taux de variation avec les mêmes unités, puis les diviser. À largeur horizontale égale, la seconde variation verticale doit être environ trois fois et demie plus grande et de sens contraire. Les points du tracé ne sont pas lisibles pour effectuer ici cette mesure indépendante.

### Q7
> [!INDICATION]
> Distinguer trois situations : la base en excès, l'égalité stœchiométrique et l'acide en excès. Quel équilibre fixe le pH dans la deuxième situation ?

#### Solution

Le volume total est $V_0+v$. En dehors du voisinage immédiat de l'équivalence, les ions responsables du pH sont ceux du réactif en excès :

| Zone | Concentration dominante pour le calcul du pH |
|---|---|
| Avant $v_E$ | $[\mathrm{OH^-}]\simeq c(v_E-v)/(V_0+v)$ |
| Après $v_E$ | $[\mathrm{H_3O^+}]\simeq c(v-v_E)/(V_0+v)$ |

Le pH décroît : d'abord par disparition de l'hydroxyde, ensuite par accumulation de l'oxonium. Tout près de $v_E$, les expressions d'excès seules ne suffisent plus, car il faut tenir compte de l'eau. À $v_E$ même, le chlorure de calcium est considéré comme indifférent sur le plan acido-basique. Il vient $[\mathrm{H_3O^+}]=[\mathrm{OH^-}]$ et donc

$$\boxed{\mathrm{pH}_E=\tfrac12\mathrm pK_\mathrm e=7{,}0}.$$

```text
pH
 ↑
 │ ●──────╮       départ : pH de Q4
 │        │
7│········●       milieu du saut
 │        │
 │        ╰──────── milieu acide
 └────────┬─────────→ volume d'acide
          vE
```

> [!METHODE]
> Le même $v_E$ correspond à un **minimum** en conductimétrie, mais à un **saut descendant** en pH-métrie. Le pH n'est pas minimal à l'équivalence.

## C) Carbonatation d'un béton

Le carbone dissous n'a pas la même forme en milieu acide et en milieu basique. Une fois la forme prédominante identifiée, on peut écrire un échange entre deux solides, en étudier le sens, puis comparer leurs volumes sur une même base : un atome de calcium.

### Q8
> [!INDICATION]
> Distinguer l'ordre de remplissage des sous-couches, l'occupation maximale d'une orbitale et la répartition entre orbitales dégénérées.

#### Solution

La règle de **Klechkowski** classe les sous-couches par $n+\ell$ croissant, puis par $n$ croissant en cas d'égalité. Le principe de **Pauli** interdit à deux électrons d'avoir les quatre mêmes nombres quantiques : une orbitale ne peut accueillir que deux électrons, de spins opposés. La règle de **Hund** conduit, dans des orbitales de même énergie, à placer d'abord des électrons célibataires de spins parallèles avant de les apparier.

L'atome neutre de calcium possède vingt électrons. Après remplissage de $3p$, on en a placé dix-huit ; les deux derniers occupent $4s$. D'où

$$\boxed{\mathrm{Ca}:\ 1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2}.$$

Les deux électrons $4s$ sont les électrons de valence. Leur perte donne **$\mathrm{Ca^{2+}}$, isoélectronique de l'argon**. Dans cet ion, retirer encore un électron entamerait une couche interne remplie : cela explique la préférence pour le degré $+\mathrm{II}$.

### Q9
> [!INDICATION]
> Écrire, pour chaque déprotonation, le rapport « base sur acide » en fonction du pH.

> [!INDICATION]
> Pour relier le diagramme au prélèvement, on peut chercher le volume équivalent minimal qui placerait le pH au-delà de la seconde frontière, sans avoir besoin de lire précisément le graphe.

#### Solution

La première forme, notée $\mathrm{H_2CO_3}$ dans la question, représente le couple $\mathrm{CO_2,H_2O}$ des données. Les constantes d'acidité fournissent, en solution diluée,

$$
\begin{aligned}
\frac{[\mathrm{HCO_3^-}]}{[\mathrm{H_2CO_3}]}&=10^{\mathrm{pH}-6{,}4},\\
\frac{[\mathrm{CO_3^{2-}}]}{[\mathrm{HCO_3^-}]}&=10^{\mathrm{pH}-10{,}4}.
\end{aligned}
$$

Quand le pH augmente, chaque base conjuguée l'emporte sur son acide dès que le rapport correspondant dépasse un. Le diagramme de prédominance est donc :

```text
    H₂CO₃       │       HCO₃⁻       │       CO₃²⁻
 ───────────────┼───────────────────┼────────────────→ pH
               6,4                 10,4
```

Dans le béton sain, **c'est le domaine du carbonate qui importe**. D'après Q4, pour franchir la frontière de $10{,}4$, il suffit d'un volume équivalent supérieur à

$$v_*=\frac{V_0c^\circ}{c}\,10^{10{,}4-14{,}0}\simeq0{,}050\,\mathrm{mL}.$$

On peut aussi contrôler la cohérence de cette conclusion pour une eau au contact de portlandite en excès. Dans ce cas particulier, l'électroneutralité donne $[\mathrm{OH^-}]\simeq2[\mathrm{Ca^{2+}}]$. En reportant dans le produit de solubilité, on trouve $[\mathrm{OH^-}]/c^\circ=(2K_s)^{1/3}$, soit environ $2{,}2\times10^{-2}$ et un pH voisin de $12{,}3$. Ce contrôle explique le caractère très alcalin du milieu ; **ce n'est pas une lecture du pH expérimental de Q4**.

### Q10
> [!INDICATION]
> Écrire les deux équilibres de solubilité. Dans quel sens faut-il prendre chacun d'eux pour que le calcium dissous disparaisse du bilan ?

#### Solution

On souhaite consommer la portlandite et former la calcite. Il faut donc dissoudre la première et faire précipiter la seconde. En additionnant les deux réactions, on élimine $\mathrm{Ca^{2+}}$ :

$$\mathrm{Ca(OH)_2(s)+CO_3^{2-}(aq)\rightleftharpoons CaCO_3(s)+2OH^-(aq)}.$$

Les constantes se multiplient lorsqu'on additionne les réactions, mais la précipitation a pour constante **l'inverse** du produit de solubilité. Ainsi,

$$
\begin{aligned}
K^\circ_{\mathrm{ech}}&=K_s(\mathrm{Ca(OH)_2})\frac{1}{K_s(\mathrm{CaCO_3})}\\
&\simeq1{,}7\times10^3.
\end{aligned}
$$

Cette valeur supérieure à un favorise l'échange vers le carbonate dans les conditions standard. Pour la solution considérée, la condition exacte d'évolution en sens direct est $a_{\mathrm{OH^-}}^2/a_{\mathrm{CO_3^{2-}}}<K^\circ_{\mathrm{ech}}$.

**Lien avec le dioxyde de carbone.** Former le carbonate à partir de $\mathrm{CO_2(aq)}$ consomme deux hydroxydes. Les deux neutralisations successives ont pour constantes $K_{a1}/K_\mathrm e$ et $K_{a2}/K_\mathrm e$. Si on les ajoute à l'échange précédent, le bilan devient

$$\mathrm{Ca(OH)_2(s)+CO_2(aq)\rightleftharpoons CaCO_3(s)+H_2O(l)}.$$

Sa constante vaut $K^\circ_{\mathrm{ech}}K_{a1}K_{a2}/K_\mathrm e^2$, soit environ $2{,}6\times10^{14}$. **La carbonatation par le dioxyde de carbone dissous est donc très favorisée.** Cette écriture montre aussi pourquoi la transformation épuise la réserve alcaline, même si l'équation d'échange seule libère des hydroxydes.

### Q11
> [!INDICATION]
> Identifier la réaction dont $K_s$ est la constante, puis calculer son enthalpie standard dans ce sens.

> [!INDICATION]
> Pour intégrer la relation de van 't Hoff, préciser sur quel intervalle on peut négliger la variation de l'enthalpie de réaction.

#### Solution

Le produit de solubilité est la constante de **dissolution** :

$$\mathrm{CaCO_3(s)\rightleftharpoons Ca^{2+}(aq)+CO_3^{2-}(aq)}.$$

La loi de Hess conduit à

$$
\begin{aligned}
\Delta_\mathrm{diss}H^\circ
&=\Delta_\mathrm fH^\circ(\mathrm{Ca^{2+}})+\Delta_\mathrm fH^\circ(\mathrm{CO_3^{2-}})-\Delta_\mathrm fH^\circ(\mathrm{CaCO_3})\\
&=-13\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

La relation de van 't Hoff donne $\mathrm d\ln K_s/\mathrm dT=\Delta_\mathrm{diss}H^\circ/(RT^2)$. Sur un intervalle modéré autour de $T_0=298\,\mathrm K$, sans changement d'état, on suppose que la correction d'enthalpie due aux capacités thermiques reste faible. En prenant $\Delta_\mathrm{diss}H^\circ$ constante, on obtient

$$\boxed{K_s(T)=K_s(T_0)\exp\!\left[\frac{\Delta_\mathrm{diss}H^\circ}{R}\left(\frac{1}{T_0}-\frac{1}{T}\right)\right]}.$$

Si $T>T_0$, la parenthèse est positive mais l'enthalpie est négative. **Le produit de solubilité décroît à chaud : le froid favorise la dissolution de la calcite.** La comparaison porte sur des conditions chimiques semblables ; modifier le pH ou l'apport de $\mathrm{CO_2}$ modifie aussi la solubilité observée.

> [!PIEGE]
> Une valeur négative trouvée pour l'enthalpie de dissolution n'est pas une anomalie. C'est le signe à conserver dans la relation de van 't Hoff.

### Q12
> [!INDICATION]
> Une enthalpie seule ne donne pas une constante d'équilibre à une température donnée. Quelle autre grandeur de la table permet de calculer $\Delta_\mathrm rG^\circ$ ?

#### Solution

Pour la dissolution de Q11, on calcule la somme des entropies des ions moins celle du solide. Les signes des entropies ioniques sont ceux de la table :

$$
\begin{aligned}
\Delta_\mathrm{diss}S^\circ
&=(-53-57-93)\,\mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-203\,\mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}
$$

Le terme $T\Delta_\mathrm{diss}S^\circ$ est voisin de $-60{,}5\,\mathrm{kJ\,mol^{-1}}$. Avec l'enthalpie de Q11, on obtient

$$
\begin{aligned}
\Delta_\mathrm{diss}G^\circ
&=\Delta_\mathrm{diss}H^\circ-T\Delta_\mathrm{diss}S^\circ\\
&\simeq+47{,}5\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

Puisque $\Delta_\mathrm{diss}G^\circ=-RT\ln K_s$, le logarithme népérien de $K_s$ est voisin de $-19{,}2$. Pour lire une puissance de dix, on divise par $\ln 10$, ce qui donne $\log_{10}K_s\simeq-8{,}34$. Ainsi **$K_s\simeq4{,}6\times10^{-9}$ : on retrouve bien quelques $10^{-9}$**, comme dans la table, sans attendre un accord exact de données thermodynamiques arrondies.

### Q13
> [!INDICATION]
> Penser à un test de reconnaissance d'un gaz dans lequel une solution initialement limpide se trouble.

#### Solution

On utilise **l'eau de chaux pour mettre en évidence le dioxyde de carbone**. L'hydroxyde de calcium fournit assez de calcium dissous pour que l'arrivée de carbonate déclenche la précipitation de $\mathrm{CaCO_3}$, visible sous forme d'un trouble blanc :

$$\mathrm{CO_2(aq)+2OH^-(aq)+Ca^{2+}(aq)\longrightarrow CaCO_3(s)+H_2O(l)}.$$

Le trouble apparaît lors des premiers apports. Un grand excès de $\mathrm{CO_2}$ peut ensuite acidifier la solution et redissoudre le carbonate sous forme d'hydrogénocarbonate en solution.

### Q14
> [!INDICATION]
> Compter tous les électrons de valence, y compris ceux qu'apporte la charge. Distinguer ensuite une formule de Lewis de la géométrie de l'ion réel.

#### Solution

Le carbone apporte quatre électrons de valence, les trois oxygènes en apportent dix-huit, la charge en ajoute deux : il faut placer $24$ électrons. Pour respecter l'octet du carbone et ceux des oxygènes, on peut écrire

$$\left[\,\mathrm{O}^{-}{-}\mathrm C({=}\mathrm O){-}\mathrm{O}^{-}\,\right]^{2-}.$$

Il y a deux doublets non liants sur l'oxygène doublement lié et trois sur chacun des deux autres. Ces derniers portent chacun une charge formelle $-1$. Rien ne distingue un oxygène particulier : il existe trois formes mésomères obtenues en permutant la double liaison.

Le carbone a trois directions de liaison et aucun doublet libre. La géométrie est **trigonale plane**, les trois liaisons réelles sont équivalentes. Leurs moments de liaison, de même norme à $120^\circ$, ont une somme vectorielle nulle. **Pas de dipôle permanent au centre de l'ion**, malgré la charge totale et la polarité des liaisons individuelles.

### Q15
> [!INDICATION]
> La masse volumique transforme une masse en volume. Quelle est la masse d'une seule unité de formule, par opposition à celle d'une mole ?

#### Solution

La masse molaire de la calcite vaut $40+12+3\times16=100$ en $\mathrm{g\,mol^{-1}}$. Une unité de formule a pour masse $M/N_A$. En utilisant la masse molaire en kilogrammes par mole pour être cohérent avec la masse volumique, il vient

$$
\begin{aligned}
V_{\mathrm{cal}}&=\frac{M}{N_A\rho}\\
&=\frac{0{,}100}{6{,}0\times10^{23}\times2{,}7\times10^3}\,\mathrm{m^3}\\
&\simeq6{,}2\times10^{-29}\,\mathrm{m^3}.
\end{aligned}
$$

**Par formule, cela représente environ $0{,}062\,\mathrm{nm^3}$.** Cette unité facilitera la comparaison avec des distances cristallographiques exprimées en nanomètres.

### Q16
> [!INDICATION]
> Dans un feuillet, choisir deux directions de plus proches voisins qui engendrent tout le réseau. Quelle aire revient à un calcium ?

> [!INDICATION]
> Passer d'une aire par calcium à un volume par calcium. Vérifier pourquoi « par calcium » est la bonne base de comparaison des deux minéraux.

#### Solution

Le réseau hexagonal plan peut être pavé par des losanges de côté $a$ et d'angle $60^\circ$. Chacun comporte quatre sommets partagés entre quatre losanges, donc **un calcium en propre**. L'aire par calcium est $a^2\sin60^\circ$. Chaque nouveau feuillet, à la distance $h$, apporte la même densité surfacique de calcium ; un éventuel décalage latéral du feuillet ne change pas le volume par atome.

Il y a un calcium par $\mathrm{Ca(OH)_2}$. Avec les distances en nanomètres, on calcule directement un volume en nanomètres cubes :

$$
\begin{aligned}
V_{\mathrm{port}}&=\frac{\sqrt{3}}{2}a^2 h\\
&=\frac{\sqrt{3}}{2}\,(0{,}36)^2\times0{,}49\,\mathrm{nm^3}\\
&\simeq0{,}055\,\mathrm{nm^3}.
\end{aligned}
$$

La calcite contient également un calcium par formule : une formule initiale donne une formule finale. La variation rapportée au volume **initial** est donc

$$\boxed{\frac{V_{\mathrm{cal}}-V_{\mathrm{port}}}{V_{\mathrm{port}}}\simeq+12\,\%}.$$

Il s'agit d'une expansion du solide transformé, non d'une augmentation de 12 % du volume de l'ouvrage : celui-ci contient aussi des pores, des granulats et d'autres phases.

## D) Corrosion d'un béton armé

Le diagramme potentiel-pH renseigne sur la forme thermodynamiquement stable du fer. Il ne dit pas à quelle vitesse le métal se dissout. Les dernières questions introduisent justement la grandeur cinétique pertinente : le courant partiel dû à l'oxydation du fer.

### Q17
> [!INDICATION]
> Imposer l'électroneutralité de chaque formule. Pour l'oxyde à trois atomes de fer, distinguer valeur moyenne et degrés individuels.

#### Solution

Le métal pur $\mathrm{Fe(s)}$ est au degré d'oxydation **zéro**. Dans $\mathrm{FeOOH}$, on reconnaît formellement un ion oxyde et un ion hydroxyde. Leurs charges totalisant $-3$, le fer est **au degré $+\mathrm{III}$**.

Dans $\mathrm{Fe_3O_4}$, les quatre oxygènes au degré $-\mathrm{II}$ exigent un total de $+8$ pour les trois fers. La magnétite est un oxyde mixte : **un fer $+\mathrm{II}$ et deux fers $+\mathrm{III}$**, ce qui donne bien $2+2\times3=8$. Le nombre $8/3$ n'est que la moyenne.

### Q18
> [!INDICATION]
> Parcourir d'abord le diagramme verticalement, à pH fixé. Le potentiel augmente-t-il en allant vers l'oxydant ou vers le réducteur d'un couple ?

> [!INDICATION]
> Pour départager deux formes de fer(III), chercher laquelle est favorisée par une acidification, sans transfert d'électrons.

#### Solution

En montant en potentiel, on passe du métal, le plus réduit, à des formes de plus en plus oxydées. En allant vers les pH élevés, la formation d'oxydes et d'oxyhydroxydes est favorisée par rapport aux ions dissous. Par exemple, l'équilibre

$$\mathrm{Fe^{3+}(aq)+2H_2O(l)\rightleftharpoons FeOOH(s)+3H^+(aq)}$$

est déplacé vers le solide quand l'activité en protons diminue. Il n'y a pas d'électrons dans cet équilibre : la frontière correspondante est verticale à concentration de tracé fixée.

On peut ainsi étiqueter les domaines sans disposer de leurs éventuels repères imprimés :

- **En bas** : $\mathrm{Fe(s)}$, pour les potentiels les plus faibles.
- **Du côté très acide, en remontant à partir du métal** : d'abord $\mathrm{Fe^{2+}}$ puis, en haut à gauche, $\mathrm{Fe^{3+}}$.
- **À droite de $\mathrm{Fe^{3+}}$, dans la zone oxydante** : $\mathrm{FeOOH(s)}$, autre forme de fer(III).
- **Du côté basique, entre le métal et l'oxyhydroxyde** : $\mathrm{Fe_3O_4(s)}$, dont l'état d'oxydation est intermédiaire.

> [!METHODE]
> Deux frontières servent de contrôles : celle de $\mathrm{Fe^{3+}/Fe^{2+}}$ ne fait pas intervenir le pH ; celle de $\mathrm{Fe^{3+}/FeOOH}$ ne fait pas intervenir le potentiel. Les pointillés de l'eau ne sont pas des frontières entre espèces du fer.

### Q19
> [!INDICATION]
> En l'absence de dioxygène, considérer la limite réductrice du domaine de l'eau. Identifier le solide de fer pertinent du côté basique avant d'équilibrer les électrons.

#### Solution

Le couple à prendre en compte est celui de l'eau et du dihydrogène. Du côté fortement basique, le solide d'oxydation du fer correspondant à ces conditions désaérées est $\mathrm{Fe_3O_4}$, et non l'oxyhydroxyde des conditions plus oxydantes.

Former une formule de magnétite à partir de trois fers métalliques libère huit électrons, puisque le total des degrés d'oxydation passe de $0$ à $+8$. En équilibrant en milieu basique, on obtient

$$\mathrm{3Fe(s)+8OH^-(aq)\longrightarrow Fe_3O_4(s)+4H_2O(l)+8e^-}.$$

La réduction de l'eau s'écrit

$$\mathrm{2H_2O(l)+2e^-\longrightarrow H_2(g)+2OH^-(aq)}.$$

On multiplie la seconde demi-équation par quatre. Les électrons et les hydroxydes s'éliminent, ainsi qu'une partie de l'eau :

$$\boxed{\mathrm{3Fe(s)+4H_2O(l)\longrightarrow Fe_3O_4(s)+4H_2(g)}}.$$

### Q20
> [!INDICATION]
> « Une réaction d'oxydation est possible » et « la perte de métal se poursuit rapidement » ne sont pas des propositions équivalentes. Que peut devenir le premier produit d'oxydation ?

#### Solution

En milieu alcalin, un solide oxydé stable peut se former directement à la surface du fer. Si le film d'oxyde ou d'oxyhydroxyde est compact et adhérent, il isole en grande partie le métal de la solution et freine les transferts nécessaires à la corrosion. Une première oxydation aboutit ainsi à une **faible vitesse de corrosion ultérieure**.

Le phénomène est la **passivation**. On ne parle pas d'immunité : en immunité, le métal lui-même serait l'espèce stable. Ici, c'est le film formé par son oxydation qui le protège. La baisse du pH due à la carbonatation est susceptible de faire perdre cette protection.

### Q21
> [!INDICATION]
> Adopter une convention de signe pour le courant d'oxydation et le courant de réduction. Écrire ensuite la condition électrique à circuit ouvert.

> [!INDICATION]
> Sur un graphe de courants signés, chercher deux ordonnées de même module pour une seule et même abscisse.

#### Solution

On prend positif le courant anodique. L'oxydation du métal correspond alors à la branche positive qui augmente avec le potentiel :

$$\mathrm{Fe(s)\longrightarrow Fe^{2+}(aq)+2e^-}.$$

La branche négative est cathodique ; son module augmente quand le potentiel devient plus réducteur. Les électrons sont consommés par l'eau :

$$\mathrm{2H_2O(l)+2e^-\longrightarrow H_2(g)+2OH^-(aq)}.$$

À circuit ouvert, aucun électron ne passe dans un circuit extérieur. Les électrons libérés par l'oxydation doivent être consommés au même rythme par la réduction. Le potentiel mixte $E_\mathrm{cor}$ satisfait donc

$$j_\mathrm{a}(E_\mathrm{cor})+j_\mathrm{c}(E_\mathrm{cor})=0.$$

```text
 j
 ↑                                ╱  oxydation de Fe
 │                             ╱
+jcor ······················●
 │               ________╱  ⋮
 0──────────────────────────┼─────────────→ E
 │                          ⋮      ______  réduction de H₂O
−jcor ······················●───╱
 │                       ╱
 │                     ╱
                            Ecor
```

La verticale en $E_\mathrm{cor}$ coupe les deux branches aux niveaux $+j_\mathrm{cor}$ et $-j_\mathrm{cor}$. Si l'on réfléchit la branche cathodique par rapport à l'axe $j=0$, on travaille sur les **modules** : les deux courbes ont alors une intersection de coordonnées $(E_\mathrm{cor},j_\mathrm{cor})$.

> [!PIEGE]
> Ce qui est nul est le courant **total**. Assimiler $j_\mathrm{cor}$ à ce courant nul reviendrait à conclure à tort que le fer ne se dissout pas.

### Q22
> [!INDICATION]
> Choisir des axes dans lesquels une loi de Tafel devient affine. Utiliser la valeur absolue d'un courant cathodique avant de prendre son logarithme.

> [!INDICATION]
> Repérer deux groupes de trois points de pentes constantes, prolonger chaque droite et appliquer la condition trouvée en Q21.

#### Solution

On pose $u=E/(1\,\mathrm V)$ et $y=\log_{10}(|j|/(1\,\mathrm{A\,m^{-2}}))$. Les courants exponentiels de Tafel donnent des droites dans le plan $(u,y)$.

- **Trois premiers points :** lorsque $u$ augmente de $0{,}1$, $y$ augmente de $0{,}2$. La pente vaut donc $+2$. Le point $(-0{,}7;-5{,}7)$ fixe l'ordonnée à l'origine à $-4{,}3$. Cette pente positive est celle d'une branche anodique.
- **Trois derniers points :** pour le même accroissement de potentiel, $y$ diminue de $0{,}4$. La pente vaut $-4$, et le point à potentiel nul donne directement l'ordonnée à l'origine $-6{,}5$. C'est la dépendance cathodique en module.

On prolonge les deux droites vers l'intervalle entre les séries. Puisque les logarithmes sont pris dans la même unité, leur égalité équivaut à celle des densités de courant en module. L'abscisse est solution de

$$2u-4{,}3=-4u-6{,}5.$$

On trouve $u=-2{,}2/6$, puis $y\simeq-5{,}03$ en reportant dans l'une ou l'autre droite. L'ordonnée obtenue est **un logarithme**, qu'il faut encore inverser :

$$\boxed{E_\mathrm{cor}\simeq-0{,}37\,\mathrm V}$$

$$\boxed{j_\mathrm{cor}\simeq10^{-5{,}03}\,\mathrm{A\,m^{-2}}\simeq9{,}3\times10^{-6}\,\mathrm{A\,m^{-2}}}.$$

L'abscisse est bien comprise entre $-0{,}5$ et $-0{,}2\,\mathrm V$. Sans calculatrice, l'ordre de grandeur $10^{-5}\,\mathrm{A\,m^{-2}}$ se lit immédiatement sur l'ordonnée de l'intersection.

## Bilan

- **Spécifier la base de calcul.** L'énergie de prise se rapporte à une mole d'avancement de l'équation écrite ; le volume d'un solide se rapporte ici à une unité de formule. Une erreur de facteur deux en A ou de facteur $N_A$ en C vient d'un changement de base oublié.
- **Suivre les espèces et non la seule grandeur mesurée.** Avant l'équivalence, le chlorure remplace l'hydroxyde ; après, chlorure et oxonium s'ajoutent. Cela explique les deux pentes sans connaître la conductivité du calcium.
- **Écrire le sens des équilibres avant de combiner leurs constantes.** Une précipitation utilise $1/K_s$, tandis que la loi de van 't Hoff de Q11 utilise l'enthalpie de dissolution. Ces deux choix de sens commandent les résultats.
- **Séparer possibilité et vitesse de corrosion.** Le diagramme $E$–pH indique quel solide peut se former. Le caractère protecteur de sa couche explique la passivation. Pour une armature active, ce sont les branches de polarisation qui donnent le courant de dissolution, non le courant extérieur.
