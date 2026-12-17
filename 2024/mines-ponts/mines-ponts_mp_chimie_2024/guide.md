# Mines-Ponts MP — Chimie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6efb8a6cb33dc435309fd167efff4ec1f0c0c5de#diff-e349a24cf1491e3ab4e39ae1ea33f7f540e2cb86250f5307a4c398d88a6465b7) |

## Présentation du sujet

L’épreuve suit l’uranium à travers plusieurs formes chimiques. Ses **19 questions en 1 h 30, sans calculatrice**, se répartissent en cinq études indépendantes :

- **Q1–Q5 — Dioxyde d’uranium cristallisé.** Passer de la position des ions à la masse et au volume d’une maille.
- **Q6–Q13 — Obtention du trioxyde et dosage préalable.** Lire deux diagrammes potentiel-pH au même pH, puis équilibrer le titrage.
- **Q14–Q17 — Réduction par l’ammoniac.** Relier les données de formation, $\Delta_{\mathrm r}G^\circ$ et $K^\circ$.
- **Q18 — Réduction par le carbone.** Distinguer vitesse de perte de masse et perte de masse cumulée.
- **Q19 — Formation du tétrafluorure.** Déduire les activités gazeuses d’un rapport de pressions.

**Gestion du temps.** On peut consacrer 20 minutes à la maille, 30 au dosage et aux diagrammes, 20 à la thermodynamique de la réaction 1, puis 15 aux deux dernières études, en gardant 5 minutes de vérification. La lecture des domaines en Q6 est le passage le plus délicat ; elle ne doit pas empêcher de traiter Q13 ou Q14–Q17. Pour les calculs mentaux, conserver les puissances de dix jusqu’à la dernière ligne.

## Partie I — Étude du dioxyde d’uranium

Il faut construire une seule maille et la réutiliser de trois façons : mesurer une distance entre voisins, compter des ions, puis calculer un volume. Le cube conventionnel est partagé avec les mailles adjacentes ; les ions ne lui appartiennent pas tous en entier.

### Q1
> [!INDICATION]
> Partir d’une mole d’atomes d’uranium naturel. Quelle quantité de cette mole est constituée de chacun des isotopes ?

#### Solution

Si $x_i$ est la fraction d’atomes de l’isotope $i$, sa contribution à la masse d’une mole du mélange est $x_iM_i$. On doit donc calculer une **moyenne pondérée**, pas une moyenne des trois nombres de masse à poids égaux.

Pour alléger le calcul, on peut partir de l’isotope 238 et soustraire les déficits de masse des isotopes 235 et 234. En normalisant les pourcentages, dont la somme arrondie est $99{,}995$, cela donne :

$$M(\mathrm U)\simeq\left(238-\frac{3\times0{,}72+4\times0{,}005}{99{,}995}\right)\mathrm{g\,mol^{-1}}.$$

La correction à $238$ n’est que d’environ deux centièmes de $\mathrm{g\,mol^{-1}}$ :

$$\boxed{M(\mathrm U)\simeq238\,\mathrm{g\,mol^{-1}}}$$

### Q2
> [!INDICATION]
> Dessiner d’abord les cations. Pour repérer un site tétraédrique, considérer le tétraèdre formé par un sommet du cube et les centres des trois faces qui touchent ce sommet.

> [!INDICATION]
> Une représentation en coupes horizontales évite de masquer les ions de l’arrière-plan. Utiliser un pas de $a/4$ dans chaque direction.

#### Solution

Le réseau cubique à faces centrées place les $\mathrm{U^{4+}}$ aux huit sommets et aux six centres de faces. Le centre du tétraèdre voisin de l’origine a pour coordonnées réduites $(1/4,1/4,1/4)$.

Par symétrie, les trois coordonnées de chaque site tétraédrique peuvent prendre indépendamment les valeurs $1/4$ et $3/4$. Chacun de ces sites porte un $\mathrm{O^{2-}}$.

Sur la **maille en coupes** vue suivant l’axe $z$, `U` désigne un cation, `O` un anion et le point une position vide. Dans chaque carré, $x/a$ croît de gauche à droite et $y/a$ de bas en haut. Les deux coordonnées vont de 0 à 1.

```text
z/a = 0 ou 1       z/a = 1/4 ou 3/4       z/a = 1/2
U . . . U          . . . . .              . . U . .
. . . . .          . O . O .              . . . . .
. . U . .          . . . . .              U . . . U
. . . . .          . O . O .              . . . . .
U . . . U          . . . . .              . . U . .
```

Le centre du grand cube est vide : il ne fait pas partie des huit sites tétraédriques.

### Q3
> [!INDICATION]
> Identifier un couple de plus proches voisins de charges opposées. Calculer leur distance à partir des différences de leurs trois coordonnées.

#### Solution

Entre le cation de l’origine et l’anion le plus proche, le déplacement est de $a/4$ selon chacun des axes. Sa norme vaut donc :

$$d=\sqrt{3\left(\frac a4\right)^2}.$$

Dans le modèle de contact des sphères dures, cette distance est la somme des rayons, soit $110+120=230\,\mathrm{pm}$. On en déduit :

$$a=\frac{4}{\sqrt{3}}(r_++r_-).$$

Avec $4/\sqrt{3}\simeq2{,}3$ :

$$\boxed{a\simeq530\,\mathrm{pm}}$$

> [!PIEGE]
> La formule de contact le long d’une diagonale de face, valable pour un empilement compact de sphères identiques, ne convient pas. Ici, « cubique à faces centrées » décrit les **positions** des cations ; le contact utilisé est un contact cation-anion.

### Q4
> [!INDICATION]
> Pour l’effectif, examiner le partage de chaque site entre mailles. Pour la coordinence, changer de point de vue et se placer successivement sur un anion et sur un cation.

> [!INDICATION]
> Dans la compacité, chaque famille d’ions apporte son propre nombre de sphères et son propre rayon.

#### Solution

Un sommet est commun à huit mailles et une face à deux. La contribution des cations vaut donc $8\times(1/8)+6\times(1/2)$, soit **quatre cations**. Les sites tétraédriques étant intérieurs, on compte **huit anions**. On retrouve bien deux oxygènes par uranium.

Autour d’un anion, les quatre cations qui définissent le site forment un tétraèdre. Autour d’un cation pris comme origine, les anions voisins ont des déplacements dont les composantes sont $\pm a/4$ ; les huit combinaisons de signes forment un cube. Les coordinences sont donc **4 pour $\mathrm{O^{2-}}$ et 8 pour $\mathrm{U^{4+}}$**. Il faut inclure les voisins des mailles adjacentes dans ce raisonnement.

Le volume occupé se calcule en revanche avec les effectifs **par maille** :

$$\mathcal C=\frac{4(4\pi r_+^3/3)+8(4\pi r_-^3/3)}{a^3}.$$

Tous les rayons et $a$ peuvent rester en picomètres puisque les volumes se divisent. Avec les approximations de l’annexe :

$$\mathcal C\simeq\frac{4(4\times1{,}3+8\times1{,}7)}{150}.$$

$$\boxed{\mathcal C\simeq0{,}50}$$

Le calcul non arrondi donne environ $0{,}535$. L’écart provient notamment de l’approximation $\pi\simeq3$, et non d’un changement de structure.

> [!METHODE]
> Pour contrôler les coordinences, compter les contacts des deux côtés. Les quatre cations ont huit voisins chacun et les huit anions en ont quatre chacun : on retrouve le même nombre de contacts cation-anion.

### Q5
> [!INDICATION]
> Écrire séparément la masse d’une maille et son volume. Si la masse recherchée est en kilogrammes, dans quelle unité doit être la masse molaire ?

#### Solution

Quatre cations et huit anions correspondent à **quatre motifs** $\mathrm{UO_2}$. Une mole de motifs a une masse d’environ $270\,\mathrm g$. Pour une seule maille :

$$\begin{aligned}
m_{\mathrm{maille}}&=\frac{4M(\mathrm{UO_2})}{N_{\mathrm A}}\\
&\simeq\frac{4\times0{,}270}{6\times10^{23}}\,\mathrm{kg}\\
&\simeq1{,}8\times10^{-24}\,\mathrm{kg}.
\end{aligned}$$

L’arête vaut $5{,}3\times10^{-10}\,\mathrm m$ ; le volume est donc voisin de $1{,}5\times10^{-28}\,\mathrm{m^3}$. Le rapport demandé est :

$$\rho=\frac{4[M(\mathrm U)+2M(\mathrm O)]}{N_{\mathrm A}a^3}.$$

$$\boxed{\rho\simeq1{,}2\times10^4\,\mathrm{kg\,m^{-3}}}$$

Cela représente environ $12\,\mathrm{g\,cm^{-3}}$. Le facteur quatre porte sur la masse du motif entier, oxygènes compris.

## Partie II — Obtention du trioxyde d’uranium

Le dosage utilise successivement un réducteur, le dioxygène, puis le titrant oxydant. Pour ne pas confondre leurs rôles, il faut d’abord identifier les formes de l’uranium accessibles au pH de travail.

### Q6
> [!INDICATION]
> Classer les espèces selon le degré d’oxydation de l’uranium avant de regarder les lettres du diagramme.

> [!INDICATION]
> Parcourir le diagramme d’abord verticalement en milieu très acide, puis horizontalement pour rechercher un éventuel solide au même degré d’oxydation.

#### Solution

Dans $\mathrm{UO_2^{2+}}$, les deux oxygènes comptent pour $-4$ au total : l’uranium est donc au degré $+\mathrm{VI}$. L’addition de deux hydroxydes pour former $\mathrm{UO_2(OH)_2}$ ne change pas ce degré. De même, $\mathrm{U^{4+}}$ et $\mathrm{U(OH)_4}$ contiennent tous deux U(IV).

À gauche du diagramme, quand le potentiel diminue, les formes dissoutes se succèdent du degré le plus oxydé au plus réduit, jusqu’au métal. Vers la droite, l’augmentation de l’activité des hydroxydes peut faire apparaître un précipité. Ces deux lectures donnent :

- Au degré $+\mathrm{VI}$, **A** correspond à $\mathrm{UO_2^{2+}}$ en milieu acide et **B** à $\mathrm{UO_2(OH)_2}$ solide.
- Au degré $+\mathrm{IV}$, **C** correspond à $\mathrm{U^{4+}}$ en milieu acide et **D** à $\mathrm{U(OH)_4}$ solide.
- Au degré $+\mathrm{III}$, **E** correspond à $\mathrm{U^{3+}}$ en milieu acide.
- Au degré $0$, **F** correspond à $\mathrm U$ métallique, aux potentiels les plus bas.

**Pourquoi sept espèces pour six domaines ?** À activité unité de $\mathrm{U^{3+}}$, la précipitation de $\mathrm{U(OH)_3}$ demanderait un pH de $14-19/3$, soit environ $7{,}7$. Or le domaine E se ferme auparavant. On peut le vérifier : au contact de $\mathrm{U(OH)_4}$, son produit de solubilité impose $a_{\mathrm{U^{4+}}}=10^{7-4\mathrm{pH}}$. La frontière IV/III a alors pour équation :

$$E/\mathrm V=-0{,}60+0{,}06(7-4\,\mathrm{pH}).$$

Elle rejoint la frontière III/métal, de potentiel $-1{,}8\,\mathrm V$, dès $\mathrm{pH}\simeq6{,}8$. À partir de ce point, la figure 2 montre une frontière directe entre D et F jusqu’à $\mathrm{pH}=14$. Aucun domaine de l’hydroxyde d’uranium(III) ne s’intercale.

### Q7
> [!INDICATION]
> Équilibrer la demi-équation en milieu acide. Dans la formule de Nernst, repérer séparément l’exposant de l’activité des protons et le nombre d’électrons.

#### Solution

L’uranyle est l’oxydant. Ses deux oxygènes deviennent deux molécules d’eau, ce qui fixe le nombre de protons. L’ajustement de la charge donne ensuite :

$$\mathrm{UO_2^{2+}}+4\,\mathrm{H^+}+2\,\mathrm{e^-}\rightleftharpoons\mathrm{U^{4+}}+2\,\mathrm{H_2O}.$$

La loi de Nernst fait intervenir les protons au numérateur, du côté de l’oxydant :

$$E=E^\circ+\frac{RT}{2F}\ln\left(\frac{a_{\mathrm{UO_2^{2+}}}\,a_{\mathrm{H^+}}^4}{a_{\mathrm{U^{4+}}}}\right).$$

Les activités des ions uranium se simplifient sur la frontière. Comme $\log_{10}a_{\mathrm{H^+}}=-\mathrm{pH}$, le coefficient du pH est négatif :

$$E\simeq E^\circ-\frac{4}{2}(0{,}06\,\mathrm V)\,\mathrm{pH}.$$

$$\boxed{\text{Pente de A/C : }-0{,}12\,\mathrm V\ \text{par unité de pH}}$$

> [!METHODE]
> Pour une réduction consommant $h$ protons et $n$ électrons, à autres activités fixées, la pente est $-(0{,}06\,\mathrm V)h/n$ à $298\,\mathrm K$. Le rapport se lit sur la demi-équation équilibrée, pas sur les charges des ions pris isolément.

### Q8
> [!INDICATION]
> A/B et C/D séparent deux formes du même degré d’oxydation. Quel équilibre, ne faisant intervenir aucun électron, fixe la frontière ?

> [!INDICATION]
> Utiliser l’activité de tracé pour l’espèce dissoute. Le produit de solubilité donne d’abord un pOH, pas un pH.

#### Solution

À la frontière A/B, le solide est à la limite de précipitation selon l’équilibre :

$$\mathrm{UO_2(OH)_2(s)}\rightleftharpoons\mathrm{UO_2^{2+}}+2\,\mathrm{OH^-}.$$

Avec une activité unité pour l’uranyle, $K_s=a_{\mathrm{OH^-}}^2$. À la frontière C/D, la dissolution de $\mathrm{U(OH)_4}$ fournit **quatre** hydroxydes ; on a cette fois $K_s=a_{\mathrm{OH^-}}^4$.

En général, avec $m$ hydroxydes ainsi libérés, $\mathrm{pOH}=pK_s/m$. On passe au pH en retranchant le pOH à $pK_e=14$ :

- Pour **A/B**, $pK_s=24$ et $m=2$. Le pOH vaut $12$ et le **pH vaut 2**.
- Pour **C/D**, $pK_s=49$ et $m=4$. Le pOH vaut $12{,}25$ et le **pH vaut 1,75**.

Les deux frontières sont donc proches sur l’axe horizontal, mais ne coïncident pas.

### Q9
> [!INDICATION]
> Se placer au pH du protocole sur les deux diagrammes. Comparer la frontière du couple du chrome à chacune des deux frontières successives que pourrait franchir l’uranium.

#### Solution

Le milieu sulfurique est fortement acide : il faut comparer les domaines à gauche des diagrammes. La frontière entre chrome(III) et chrome(II) est **au-dessous** de celle entre uranyle et uranium(IV). Le chrome(II) est donc assez réducteur pour transformer l’uranyle.

En revanche, elle est **au-dessus** de celle entre uranium(IV) et uranium(III) : la réduction ne se poursuit pas jusqu’à faire prédominer l’ion uranium(III). Les espèces formées à l’étape 1 sont donc **$\mathrm{U^{4+}}$ par réduction et $\mathrm{Cr^{3+}}$ par oxydation**. Il reste en outre un excès de réactif chrome(II), qui n’est pas un produit de cette transformation.

### Q10
> [!INDICATION]
> Le barbotage apporte un accepteur d’électrons. Identifier le devenir du réducteur encore en excès.

#### Solution

Le dioxygène dissous accepte des électrons : **le chrome(II) restant est oxydé en chrome(III)**. Lorsque l’excès de réducteur est éliminé, l’indicateur reprend sa forme oxydée rouge.

Cette étape évite que du chrome(II) consomme une partie du permanganate à la place de l’uranium(IV). Le retour au rouge n’est donc pas l’équivalence du dosage de l’uranium : le titrant n’a pas encore été ajouté.

### Q11
> [!INDICATION]
> Écrire la réduction du permanganate et l’oxydation de l’espèce d’uranium présente après les deux premières étapes.

> [!INDICATION]
> Après élimination des électrons, simplifier aussi l’eau et les protons. Le fait de travailler en milieu acide ne fixe pas le côté où figurent les protons dans le bilan.

#### Solution

Dans le milieu acide, le permanganate devient l’ion manganèse(II) :

$$\mathrm{MnO_4^-}+8\,\mathrm{H^+}+5\,\mathrm{e^-}\longrightarrow\mathrm{Mn^{2+}}+4\,\mathrm{H_2O}.$$

L’uranium(IV) est réoxydé en uranyle :

$$\mathrm{U^{4+}}+2\,\mathrm{H_2O}\longrightarrow\mathrm{UO_2^{2+}}+4\,\mathrm{H^+}+2\,\mathrm{e^-}.$$

Pour échanger dix électrons, il faut deux permanganates et cinq ions uranium(IV). La réduction du permanganate consomme alors seize protons, tandis que l’oxydation de l’uranium en libère vingt. Il reste quatre protons **du côté des produits** :

$$\boxed{2\,\mathrm{MnO_4^-}+5\,\mathrm{U^{4+}}+2\,\mathrm{H_2O}\longrightarrow2\,\mathrm{Mn^{2+}}+5\,\mathrm{UO_2^{2+}}+4\,\mathrm{H^+}}$$

À l’équivalence, la quantité initiale d’uranyle représente ainsi $5/2$ de la quantité de permanganate versée : chaque ion uranyle avait fourni un ion uranium(IV) à l’étape 1.

### Q12
> [!INDICATION]
> Relier la différence des potentiels standard à l’enthalpie libre standard de réaction. Quel nombre d’électrons correspond à l’équation **telle qu’elle est écrite** en Q11 ?

#### Solution

Le couple dont l’oxydant est réduit est $\mathrm{MnO_4^-/Mn^{2+}}$ ; on retranche de son potentiel standard celui du couple $\mathrm{UO_2^{2+}/U^{4+}}$. On trouve $\Delta E^\circ=1{,}2\,\mathrm V$. Les potentiels ne sont pas multipliés par les coefficients stœchiométriques : c’est le nombre d’électrons $n$ qui tient compte de l’écriture du bilan.

Les deux expressions de l’enthalpie libre standard conduisent à :

$$\begin{aligned}
RT\ln K^\circ&=nF\Delta E^\circ,\\
\log_{10}K^\circ&=\frac{n\Delta E^\circ}{(RT/F)\ln 10}.
\end{aligned}$$

Avec $n=10$ et le facteur $0{,}06\,\mathrm V$ de l’annexe, le logarithme décimal vaut environ $200$. Donc :

$$\boxed{K^\circ\simeq10^{200}}$$

La valeur est sans dimension. Son ordre de grandeur, plutôt que la précision de l’exposant, établit le caractère quantitatif de la réaction.

### Q13
> [!INDICATION]
> Fixer les coefficients du trioxyde et de l’ammoniac par conservation de U et de N. Faire ensuite l’inventaire des atomes encore disponibles.

#### Solution

Une unité de diuranate contient deux uranium et deux azotes : elle doit donner deux $\mathrm{UO_3}$ et deux $\mathrm{NH_3}$. Ces produits utilisent six des sept oxygènes et six des huit hydrogènes. Il reste exactement de quoi former une molécule d’eau, gazeuse lors de la calcination :

$$\boxed{\mathrm{(NH_4)_2U_2O_7(s)}\longrightarrow2\,\mathrm{UO_3(s)}+2\,\mathrm{NH_3(g)}+\mathrm{H_2O(g)}}$$

## Partie III — Réduction du trioxyde d’uranium par l’ammoniac

Les quatre questions utilisent la même équation, avec trois moles de trioxyde pour un avancement d’une mole. Conserver cette convention : diviser l’équation par trois modifierait aussi les grandeurs standard de réaction et la constante d’équilibre.

### Q14
> [!INDICATION]
> Appliquer la loi de Hess aux enthalpies standard de formation en respectant les états physiques indiqués, notamment pour l’eau.

> [!INDICATION]
> Pour comparer haute et basse température, rechercher le signe d’une dérivée de $\ln K_1^\circ$, et non le signe de $\ln K_1^\circ$ lui-même.

#### Solution

Pour la réaction des trois $\mathrm{UO_3}$ avec deux $\mathrm{NH_3}$, les produits sont trois $\mathrm{UO_2}$, un $\mathrm{N_2}$ et trois $\mathrm{H_2O}$ gazeuses. La loi de Hess est une somme « produits moins réactifs » :

Les sommes pondérées des enthalpies de formation, en $\mathrm{kJ\,mol^{-1}}$, sont les suivantes.

- Pour les **produits**, $3(-1100)+0+3(-240)=-4020$.
- Pour les **réactifs**, $3(-1200)+2(-47)=-3694$.

Par différence :

$$\boxed{\Delta_{\mathrm r}H_1^\circ(298\,\mathrm K)=-326\,\mathrm{kJ\,mol^{-1}}}$$

La réaction libère de la chaleur. Pour l’effet de la température, utilisons la relation de Van ’t Hoff :

$$\frac{\mathrm d\ln K_1^\circ}{\mathrm dT}=\frac{\Delta_{\mathrm r}H_1^\circ}{RT^2}.$$

Le dénominateur est positif et le numérateur négatif : chauffer diminue la constante. **À l’équilibre, la formation de $\mathrm{UO_2}$ est donc favorisée par une température plus basse.**

> [!PIEGE]
> Cette conclusion compare des équilibres. Elle ne signifie pas qu’une réduction serait plus rapide à froid.

### Q15
> [!INDICATION]
> Reprendre les mêmes coefficients, cette fois avec les entropies molaires standard. Vérifier dans l’annexe la contribution du diazote.

#### Solution

Pour les produits, la somme pondérée vaut :

$$3\times80+190+3\times190=1000.$$

Pour les réactifs, elle vaut :

$$3\times100+2\times190=680.$$

La différence, avec l’unité de l’annexe, donne :

$$\boxed{\Delta_{\mathrm r}S_1^\circ(298\,\mathrm K)=+320\,\mathrm{J\,K^{-1}\,mol^{-1}}}$$

Le signe positif est cohérent avec le passage de deux moles de gaz à quatre pour l’équation écrite. C’est un contrôle du résultat, non un substitut au calcul.

> [!PIEGE]
> L’enthalpie standard **de formation** du diazote est nulle, car il s’agit de l’état de référence de l’azote. Son **entropie molaire standard** à $298\,\mathrm K$ n’est pas nulle.

### Q16
> [!INDICATION]
> Vérifier que les deux termes qui vont être soustraits ont la même unité énergétique.

#### Solution

Sous l’hypothèse de données indépendantes de la température, les valeurs trouvées à $298\,\mathrm K$ s’emploient directement dans :

$$\Delta_{\mathrm r}G_1^\circ(T)=\Delta_{\mathrm r}H_1^\circ-T\Delta_{\mathrm r}S_1^\circ.$$

Puisque l’enthalpie est en kilojoules par mole, on convertit l’entropie en $0{,}320\,\mathrm{kJ\,K^{-1}\,mol^{-1}}$. Avec la température absolue :

$$\boxed{\Delta_{\mathrm r}G_1^\circ(T)=\left(-326-0{,}320\,\frac{T}{\mathrm K}\right)\mathrm{kJ\,mol^{-1}}}$$

Les termes enthalpique et entropique contribuent donc ici tous deux à rendre l’enthalpie libre standard de réaction négative.

### Q17
> [!INDICATION]
> Calculer l’enthalpie libre standard à la température demandée, puis évaluer le logarithme de la constante. Un logarithme décimal fournit directement une puissance de dix.

#### Solution

À $900\,\mathrm K$, le terme $T\Delta_{\mathrm r}S_1^\circ$ vaut $288\,\mathrm{kJ\,mol^{-1}}$. On obtient $\Delta_{\mathrm r}G_1^\circ=-614\,\mathrm{kJ\,mol^{-1}}$. La relation avec la constante est :

$$\ln K_1^\circ=-\frac{\Delta_{\mathrm r}G_1^\circ}{RT}.$$

Avec le $R$ de l’annexe, $RT$ vaut $7{,}2\,\mathrm{kJ\,mol^{-1}}$. Le quotient $614/7{,}2$ donne un **logarithme népérien** voisin de $85$.

On divise par $\ln 10$, soit environ $2{,}3$, pour obtenir le logarithme décimal. On en déduit la constante.

$$\boxed{K_1^\circ(900\,\mathrm K)\simeq10^{37}}$$

La réduction demeure **très favorisée** à cette température. Il n’y a pas de contradiction avec Q14 : une constante peut être décroissante et rester très supérieure à un. Sa valeur ne donne pas la durée de la transformation.

## Partie IV — Réduction du trioxyde d’uranium par le carbone solide

La thermogravimétrie suit la masse de ce qui **reste** dans l’échantillon. Il faut donc identifier le gaz qui s’échappe et la transformation solide associée à chaque marche.

### Q18
> [!INDICATION]
> Repérer laquelle des deux transformations forme effectivement le dioxyde. Pour celle-ci, distinguer l’information donnée par la marche en pointillés de celle donnée par le pic en trait plein.

> [!INDICATION]
> Se demander où peut débuter une réaction entre des grains de deux solides différents, et ce que le broyage change à cet endroit.

#### Solution

Lors de la première étape, à $440\,^\circ\mathrm C$, le carbone participe à la transformation du trioxyde en $\mathrm{U_3O_8}$. Le départ de $\mathrm{CO_2}$ se traduit par une perte de $2{,}3\,\%$ dans le mélange broyé.

La seconde étape, à $590\,^\circ\mathrm C$, forme $\mathrm{UO_2}$ à partir de $\mathrm{U_3O_8}$. La perte associée est de $4{,}7\,\%$. Pour trois atomes d’uranium, cette étape libère deux fois plus de $\mathrm{CO_2}$ que la première, ce qui concorde avec le rapport des pertes de masse.

Sur la figure 3, on compare les pics à $590\,^\circ\mathrm C$ sur les courbes en trait plein, à l’aide des axes de droite. Leur amplitude est d’environ $0{,}30\,\%\,\mathrm{min^{-1}}$ avec broyage et $0{,}09\,\%\,\mathrm{min^{-1}}$ sans broyage. Le pic à $550\,^\circ\mathrm C$ du mélange non broyé est un signal distinct, sans attribution dans l’énoncé.

**Le broyage accélère donc la formation du dioxyde pendant la chauffe.** La fragmentation et le mélange des grains augmentent l’aire d’interface oxyde-carbone et peuvent raccourcir les distances de diffusion. Cela explique un effet sur la vitesse, à constante thermodynamique fixée pour une température donnée.

## Partie V — Obtention du tétrafluorure d’uranium

La composition du gaz sortant est donnée **à l’équilibre**. Elle suffit pour obtenir la constante, sans utiliser d’enthalpie de formation.

### Q19
> [!INDICATION]
> Écrire le quotient de réaction en activités. Repérer quelles espèces ont une activité égale à l’unité.

> [!INDICATION]
> Le rapport des pressions partielles ne fixe pas, à lui seul, chacune des pressions. Quelle seconde relation fournit la pression totale du gaz sortant ?

#### Solution

Les deux solides purs, $\mathrm{UO_2}$ et $\mathrm{UF_4}$, ont une activité unité. Le gaz produit est l’eau, avec le coefficient deux, et le gaz consommé est $\mathrm{HF}$, avec le coefficient quatre. Pour le mélange gazeux supposé parfait, le quotient à l’équilibre vaut donc :

$$K_2^\circ=\frac{(p_{\mathrm{H_2O}}/p^\circ)^2}{(p_{\mathrm{HF}}/p^\circ)^4}.$$

Le gaz entrant est du fluorure d’hydrogène et aucun gaz inerte n’est indiqué. La pression totale $P$ est donc la somme des pressions de $\mathrm{H_2O}$ et de $\mathrm{HF}$. Comme $p_{\mathrm{HF}}=x\,p_{\mathrm{H_2O}}$, on trouve :

$$\begin{aligned}
p_{\mathrm{H_2O}}&=\frac{P}{1+x},\\
p_{\mathrm{HF}}&=\frac{xP}{1+x}.
\end{aligned}$$

En reportant ces pressions dans le quotient :

$$K_2^\circ=\left(\frac{p^\circ}{P}\right)^2\frac{(1+x)^2}{x^4}.$$

Ici $P=p^\circ$, le facteur de pression vaut donc un. Pour $x=10^{-2}$, le numérateur vaut $(1{,}01)^2$ et le dénominateur $10^{-8}$. On obtient la constante, sans dimension :

$$\boxed{K_2^\circ(200\,^\circ\mathrm C)\simeq1{,}0\times10^8}$$

> [!PIEGE]
> $x$ est le rapport $p_{\mathrm{HF}}/p_{\mathrm{H_2O}}$, pas la fraction molaire de $\mathrm{HF}$. De plus, les coefficients gazeux ne sont pas égaux des deux côtés : la pression totale ne disparaît du résultat numérique que parce qu’elle vaut ici la pression standard.

## Bilan

- **Cristallographie :** déterminer la distance de contact avant d’utiliser les rayons. Pour passer au solide macroscopique, distinguer la coordinence, l’effectif par maille et le nombre de motifs chimiques.
- **Diagrammes potentiel-pH :** classer les degrés d’oxydation, puis séparer les équilibres redox des précipitations. Pour comparer deux éléments, se placer au même pH.
- **Titrage :** suivre l’espèce effectivement présente juste avant l’ajout du titrant. Le nombre d’électrons éliminés dans le bilan est aussi celui qui intervient dans le calcul de $K^\circ$.
- **Thermodynamique et cinétique :** le signe de $\Delta_{\mathrm r}H^\circ$ renseigne sur la variation de $K^\circ$ avec $T$, pas sur la vitesse. Inversement, une augmentation de la surface de contact peut accélérer une réaction sans déplacer son équilibre.
- **Équilibre gaz-solides :** partir des activités et n’introduire les pressions numériques qu’à la fin. On garde ainsi les bons exposants et une constante sans dimension.
