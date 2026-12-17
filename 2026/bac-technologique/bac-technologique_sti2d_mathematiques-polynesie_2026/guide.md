# Bac technologique STI2D — Physique-chimie et mathématiques — Polynésie 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a62ebfa045309f44e5aac1182690ebd116a0fc78#diff-dc5cb81bc0af7ab099830ef713ac3c5defd04df925a0cb478b6688452ded7a8b) |

## Présentation du sujet

L’épreuve de spécialité de physique-chimie et mathématiques dure trois heures et a un coefficient de 16. La répartition annoncée est de 14 points en physique-chimie et 6 points en mathématiques. La calculatrice est autorisée avec le mode examen actif ou, pour un modèle de type collège, sans mémoire.

Le premier exercice relie la dynamique du décollage, une équation différentielle et la vitesse des pales d’un hélicoptère. Le deuxième combine deux lectures d’oscilloscope et la vérification d’un débitmètre. Le troisième propose trois questions indépendantes sur les primitives, l’étude d’une fonction exponentielle et les nombres complexes. Le dernier utilise des réactions chimiques et des mesures de qualité de l’eau pour interpréter le changement de couleur de rivières en Alaska et ses effets sur les saumons.

Les dérivées de l’exercice 3 et plusieurs questions de l’exercice 4 se traitent directement à partir des données ou du cours. Gardez du temps pour les lectures graphiques de l’exercice 2 et pour vérifier les conversions avant de comparer une valeur calculée à un seuil.

## Exercice 1 (4 points) — Hélicoptère et vitesse du son

### Étude des conditions de décollage

Le bilan des forces fait intervenir la portance et le poids. On choisit le même axe vertical pour projeter les forces et l’accélération.

### Q1

> [!INDICATION]
> Orientez l’axe vertical vers le haut. Cherchez le signe que doit avoir la résultante pour que, partant du repos, l’hélicoptère commence à s’élever.

#### Solution

Dans le référentiel terrestre supposé galiléen, le principe fondamental de la dynamique relie la somme des forces à l’accélération de l’hélicoptère.

$$
\vec F_P+\vec P=m\vec a.
$$

Sur l’axe vertical ascendant, la portance a pour projection $F_P$ et le poids a pour projection $-P$. On obtient

$$
F_P-P=ma_z.
$$

Au début du décollage, $a_z$ est positive. La flèche de portance doit donc être dirigée vers le haut et plus longue que la flèche de poids, dirigée vers le bas. **La représentation A** du document 1 remplit ces conditions.

### Q2

> [!INDICATION]
> Calculez la valeur du poids à partir de la masse et de l’intensité de la pesanteur. Reportez-la dans la condition obtenue à la question précédente.

#### Solution

Comme la masse est positive, une accélération vers le haut exige $F_P>P$. Le poids se calcule par

$$
P=mg.
$$

$$
P=(3{,}60\times10^3\,\mathrm{kg})\times(9{,}81\,\mathrm{m}\cdot\mathrm{s}^{-2}).
$$

$$
P=35\,316\,\mathrm{N}.
$$

**La portance doit dépasser le poids, dont la valeur arrondie est $35{,}3\times10^3\,\mathrm{N}$.** Si les intensités sont égales, la résultante verticale est nulle.

### Étude de la vitesse de rotation du rotor

L’équation différentielle donne la vitesse de rotation du moteur. Le rapport de transmission permet ensuite de passer à la vitesse de rotation du rotor, puis le rayon d’une pale à la vitesse de son extrémité.

### Q3

> [!INDICATION]
> Identifiez les coefficients de l’équation de la forme $y'=ay+b$, puis écrivez la forme générale des solutions.

> [!INDICATION]
> Évaluez la solution générale en $t=0$ pour déterminer sa constante.

#### Solution

Pour $a\ne0$, les solutions de $y'=ay+b$ sont données par la formule suivante, avec $C$ une constante réelle.

$$
y(t)=Ce^{at}-\frac{b}{a}.
$$

Ici le terme constant $-b/a$ vaut $660$, car $0{,}028\times660=18{,}48$. La solution générale est donc

$$
y(t)=Ce^{-0{,}028t}+660.
$$

En utilisant $e^0=1$, la condition $\omega(0)=0$ impose $C+660=0$. Cela détermine une seule valeur de $C$ et donne

$$
\boxed{\omega(t)=-660e^{-0{,}028t}+660}.
$$

> [!METHODE]
> Pour vérifier une solution proposée, calculez sa dérivée et remplacez $y$ par cette fonction dans le membre de droite de l’équation. Ici, les deux calculs donnent $18{,}48e^{-0{,}028t}$. Vérifiez aussi la condition initiale.

### Q4

> [!INDICATION]
> Étudiez d’abord la limite de l’exposant. Déduisez-en celle du terme exponentiel, puis ajoutez le terme constant.

#### Solution

Comme $-0{,}028$ est négatif, l’exposant $-0{,}028t$ tend vers $-\infty$ lorsque $t$ tend vers $+\infty$. Ainsi

$$
\lim_{t\to+\infty}e^{-0{,}028t}=0.
$$

La vitesse limite du moteur est

$$
\boxed{\lim_{t\to+\infty}\omega(t)=660\,\mathrm{rad}\cdot\mathrm{s}^{-1}}.
$$

Le terme $660e^{-0{,}028t}$ est positif et décroît vers zéro. La vitesse augmente donc en restant sous cette valeur limite pour tout temps fini.

### Q5

> [!INDICATION]
> Appliquez le rapport de transmission à la vitesse limite du moteur. Repérez ensuite sur la courbe l’ordonnée vers laquelle tend la vitesse du rotor.

#### Solution

Le rotor tourne vingt fois moins vite que le moteur. Le rapport constant s’applique aussi aux valeurs limites.

$$
\omega_{\mathrm{rotor,max}}=\frac{\omega_{\mathrm{moteur,max}}}{20}.
$$

$$
\omega_{\mathrm{rotor,max}}=\frac{660}{20}\,\mathrm{rad}\cdot\mathrm{s}^{-1}.
$$

$$
\boxed{\omega_{\mathrm{rotor,max}}=33\,\mathrm{rad}\cdot\mathrm{s}^{-1}}
$$

Dans le document 2, la courbe se stabilise près de l’ordonnée $33\,\mathrm{rad}\cdot\mathrm{s}^{-1}$, entre les graduations $30$ et $35$.

### Q6

> [!INDICATION]
> Sur un cercle, reliez la distance parcourue sur l’arc à l’angle balayé et au rayon. Utilisez la vitesse angulaire du rotor.

#### Solution

Un angle $\theta$ mesuré en radians correspond à un arc de longueur $R\theta$. En dérivant par rapport au temps, on obtient la vitesse linéaire de l’extrémité de la pale.

$$
v=R\omega_{\mathrm{rotor}}.
$$

Le rayon restant constant, la valeur maximale de $v$ s’obtient avec la vitesse maximale du rotor.

$$
v_{\mathrm{max}}=(5\,\mathrm{m})\times(33\,\mathrm{rad}\cdot\mathrm{s}^{-1}).
$$

$$
\boxed{v_{\mathrm{max}}=165\,\mathrm{m}\cdot\mathrm{s}^{-1}}
$$

### Q7

> [!INDICATION]
> Comparez la borne supérieure de la vitesse en bout de pale à la vitesse du son donnée pour la température de l’énoncé.

#### Solution

On compare la vitesse maximale en bout de pale à celle du son dans l’air à $20\,^{\circ}\mathrm{C}$.

$$
165\,\mathrm{m}\cdot\mathrm{s}^{-1}<344\,\mathrm{m}\cdot\mathrm{s}^{-1}.
$$

À chaque instant, la vitesse de l’extrémité est au plus égale à $v_{\mathrm{max}}$. **L’extrémité de la pale reste donc sous la vitesse du son et la règle de sécurité est respectée dans les conditions du sujet.**

## Exercice 2 (5 points) — Un débitmètre défectueux ?

### Étude de la propagation des ondes ultrasonores dans l’air

La base de temps de l’oscilloscope indique la durée représentée par une division horizontale. On l’utilise d’abord pour mesurer une période, puis pour mesurer un retard entre deux récepteurs.

### Q1

> [!INDICATION]
> Choisissez deux points consécutifs au même stade de l’oscillation, par exemple deux sommets. Comptez les divisions horizontales qui les séparent.

#### Solution

Dans le document 3, les deux sommets successifs sont séparés de cinq divisions. Si $N$ est le nombre de divisions et $S_h$ la sensibilité horizontale, la durée d’une oscillation vaut

$$
T=NS_h.
$$

$$
T\simeq 5\times5\,\mu\mathrm{s}.
$$

$$
\boxed{T\simeq25\,\mu\mathrm{s}}
$$

### Q2

> [!INDICATION]
> Convertissez la période en secondes avant de calculer son inverse.

#### Solution

La fréquence compte le nombre d’oscillations par seconde. Une microseconde vaut $10^{-6}\,\mathrm{s}$, d’où

$$
T\simeq25\times10^{-6}\,\mathrm{s}.
$$

On applique la relation entre fréquence et période.

$$
f=\frac{1}{T}.
$$

$$
f\simeq4{,}0\times10^4\,\mathrm{Hz}.
$$

$$
\boxed{f\simeq40\,\mathrm{kHz}}
$$

### Q3

> [!INDICATION]
> Repérez la graduation qui marque le début du domaine des ultrasons et exprimez les deux fréquences dans la même unité.

#### Solution

Le document 4 fixe la frontière du domaine ultrasonore à $20\,000\,\mathrm{Hz}$, soit $20\,\mathrm{kHz}$. La fréquence du signal vaut environ le double de cette limite. **L’onde émise est donc ultrasonore.**

### Q4

> [!INDICATION]
> À l’aide du document 5, repérez quel récepteur reçoit la salve en premier. Relevez sur le document 6 les abscisses de deux repères homologues des salves.

> [!INDICATION]
> Convertissez le décalage horizontal en un retard, puis utilisez la distance supplémentaire parcourue pour atteindre le second récepteur.

#### Solution

Le document 5 place $R_1$ avant $R_2$ sur le trajet de l’onde émise. Entre les deux récepteurs, elle parcourt une distance supplémentaire de $0{,}40\,\mathrm{m}$.

Sur le document 6, les centres des zones d’amplitude maximale des salves sont espacés d’environ cinq divisions. Avec une base de temps de $250\,\mu\mathrm{s}$ par division, on lit

$$
t_0\simeq5\times250\,\mu\mathrm{s}.
$$

$$
t_0\simeq1{,}25\times10^{-3}\,\mathrm{s}.
$$

L’onde parcourt la distance $d$ en ce temps supplémentaire.

$$
v_1=\frac{d}{t_0}.
$$

$$
v_1\simeq\frac{0{,}40\,\mathrm{m}}{1{,}25\times10^{-3}\,\mathrm{s}}.
$$

$$
\boxed{v_1\simeq3{,}2\times10^2\,\mathrm{m}\cdot\mathrm{s}^{-1}}
$$

> [!METHODE]
> La période se lit entre deux passages consécutifs par une même phase sur une voie. Le retard de propagation se mesure en comparant le même repère de la salve sur deux voies.

### Q5

> [!INDICATION]
> Comparez les deux vitesses de propagation données ou mesurées pour l’air et pour l’eau.

#### Solution

Dans l’air, la mesure donne environ $320\,\mathrm{m}\cdot\mathrm{s}^{-1}$. Dans l’eau à $20\,^{\circ}\mathrm{C}$, le sujet donne $1480\,\mathrm{m}\cdot\mathrm{s}^{-1}$. **La vitesse de propagation dépend du milieu. Dans les conditions de l’exercice, elle est plus élevée dans l’eau.**

### Étude de la fiabilité du débitmètre

La différence entre les deux durées de trajet ultrasonore permet d’estimer la vitesse d’écoulement. L’écart à cette mesure de référence sert ensuite à juger le débitmètre existant.

### Q6

> [!INDICATION]
> Isolez la vitesse d’écoulement dans la relation fournie. Convertissez la distance en mètres et la durée en secondes.

#### Solution

On multiplie la relation de l’énoncé par $v^2$, puis on divise par $2L$. La grandeur $v$ désigne la célérité des ultrasons dans l’eau au repos. La grandeur $v_{\mathrm{eau}}$ désigne la vitesse d’écoulement du liquide.

$$
v_{\mathrm{eau}}=\frac{\Delta t\,v^2}{2L}.
$$

Les conversions donnent $L=1{,}30\,\mathrm{m}$ et $\Delta t=1{,}60\times10^{-6}\,\mathrm{s}$. On obtient

$$
v_{\mathrm{eau}}=\frac{(1{,}60\times10^{-6}\,\mathrm{s})(1480\,\mathrm{m}\cdot\mathrm{s}^{-1})^2}{2\times1{,}30\,\mathrm{m}}.
$$

$$
\boxed{v_{\mathrm{eau}}\simeq1{,}35\,\mathrm{m}\cdot\mathrm{s}^{-1}}
$$

### Q7

> [!INDICATION]
> Prenez la valeur absolue de la différence des deux mesures, puis comparez-la à l’écart toléré.

#### Solution

L’écart absolu entre la vitesse de référence $v_{\mathrm{eau}}$ et la vitesse indiquée $v_{\mathrm{existant}}$ vaut

$$
\Delta v=\lvert v_{\mathrm{eau}}-v_{\mathrm{existant}}\rvert.
$$

$$
\Delta v\simeq\lvert1{,}35-1{,}15\rvert\,\mathrm{m}\cdot\mathrm{s}^{-1}.
$$

$$
\Delta v\simeq0{,}20\,\mathrm{m}\cdot\mathrm{s}^{-1}.
$$

La mesure à ultrasons étant plus grande, le débitmètre existant sous-estime la vitesse. L’écart dépasse la tolérance fixée à $0{,}01\,\mathrm{m}\cdot\mathrm{s}^{-1}$. **Le débitmètre existant est jugé défectueux selon ce critère.**

## Exercice 3 (4 points) — Mathématiques

Les trois questions sont indépendantes. La première part d’une primitive proposée, la deuxième utilise la dérivée et le logarithme, et la troisième interprète une multiplication d’affixes.

### Q1

> [!INDICATION]
> Pour a, dérivez chaque terme de $F$. Dans la dérivée de l’exponentielle, pensez à la dérivée de l’exposant.

> [!INDICATION]
> Pour b, calculez séparément les valeurs de $F$ à la borne supérieure et à la borne inférieure avant de les soustraire.

#### Solution

**a.** Une fonction dérivable est une primitive de $f$ si sa dérivée est égale à $f$ sur l’intervalle considéré. Ici, la dérivée de $t\mapsto e^{-2t}$ est $t\mapsto -2e^{-2t}$. Pour tout $t\in\mathbb{R}$,

$$
\begin{aligned}
F'(t)&=-2{,}5\times(-2)e^{-2t}+3 \\
F'(t)&=5e^{-2t}+3.
\end{aligned}
$$

On reconnaît $f(t)$. **La fonction $F$ est une primitive de $f$ sur $\mathbb{R}$.**

**b.** L’intégrale de $f$ de $-2$ à $0$ est la différence des valeurs de la primitive, dans l’ordre borne supérieure puis borne inférieure.

$$
I=F(0)-F(-2).
$$

À la borne inférieure, l’exposant $-2t$ vaut $4$ et le terme $3t$ vaut $-6$. Les deux valeurs sont

$$
\begin{aligned}
F(0)&=-2{,}5 \\
F(-2)&=-2{,}5e^4-6.
\end{aligned}
$$

On soustrait toute l’expression de $F(-2)$.

$$
I=-2{,}5-(-2{,}5e^4-6).
$$

$$
\boxed{I=3{,}5+2{,}5e^4}
$$

### Q2

> [!INDICATION]
> Pour a et b, dérivez $g$ et utilisez le signe de l’exponentielle. Reliez le signe de $g'$ aux variations de $g$.

> [!INDICATION]
> Pour c, isolez d’abord l’exponentielle. Appliquez ensuite la fonction réciproque de l’exponentielle.

#### Solution

**a.** La dérivée de $e^{3x}$ est $3e^{3x}$ et le terme constant $-16$ a une dérivée nulle. Pour tout réel $x$,

$$
g'(x)=6e^{3x}.
$$

Le facteur $6$ et l’exponentielle $e^{3x}$ sont strictement positifs. **On a $g'(x)>0$ pour tout réel $x$.**

**b.** Une dérivée strictement positive sur un intervalle entraîne la croissance stricte de la fonction sur cet intervalle. **La fonction $g$ est strictement croissante sur $\mathbb{R}$.**

**c.** On réécrit $g(x)=0$ puis on isole l’exponentielle.

$$
\begin{aligned}
2e^{3x}&=16 \\
e^{3x}&=8.
\end{aligned}
$$

Les deux membres sont positifs. Le logarithme népérien est la fonction réciproque de l’exponentielle, donc l’équation est équivalente à $3x=\ln 8$. On obtient

$$
x=\frac{\ln 8}{3}.
$$

Comme $8=2^3$, on a $\ln 8=3\ln 2$. **L’équation admet une unique solution**, donnée par

$$
\boxed{x=\ln 2}.
$$

### Q3

> [!INDICATION]
> Pour a, remplacez $-2$ par son écriture exponentielle. Rappelez-vous l’effet d’un produit sur les modules et sur les arguments.

> [!INDICATION]
> Pour b, associez à chaque transformation proposée l’opération qu’elle effectue sur l’affixe.

#### Solution

**a.** On multiplie les modules et on ajoute les arguments.

$$
\begin{aligned}
(-2)z_B&=(2e^{i\pi})(2e^{i\frac{2\pi}{3}}) \\
(-2)z_B&=4e^{i(\pi+\frac{2\pi}{3})} \\
(-2)z_B&=4e^{i\frac{5\pi}{3}}.
\end{aligned}
$$

La dernière expression est celle de $z_A$.

$$
\boxed{z_A=-2z_B}
$$

**b. Proposition 2.** Une homothétie de centre $O$ multiplie l’affixe par son rapport. Le rapport $-2$ double la distance au centre. Il place $A$ et $B$ sur deux demi-droites opposées issues de $O$.

## Exercice 4 (7 points) — Seulement un changement de couleur ?

### Étude du changement de couleur des cours d’eau

L’étude suit les espèces contenant du fer depuis la dégradation du minéral jusqu’à la formation du précipité. Dans une équation chimique, vérifiez la conservation des éléments et de la charge totale.

### Q1

> [!INDICATION]
> Dans le document 8, repérez le minéral nommé juste avant la description de la dégradation de la roche.

#### Solution

Le document 8 indique que la dégradation de la roche contenant de la pyrite libère des ions fer(II) dans les eaux souterraines. Le minéral recherché est **la pyrite, de formule $\mathrm{FeS_2}$**.

### Q2

> [!INDICATION]
> Précisez le rôle du réducteur dans un transfert d’électrons.

#### Solution

**Un réducteur est une espèce chimique susceptible de céder un ou plusieurs électrons.** Quand il les cède, il subit une oxydation. Dans une demi-équation d’oxydation, ces électrons figurent du côté des produits.

### Q3

> [!INDICATION]
> Repérez l’espèce obtenue après oxydation de l’ion fer(II). Placez les électrons de façon à conserver la charge totale.

#### Solution

Le couple donné associe les ions fer(III) et fer(II). La transformation d’un ion $\mathrm{Fe}^{2+}$ en ion $\mathrm{Fe}^{3+}$ correspond à la perte d’un électron. La charge totale vaut $+2$ de chaque côté, puisque l’électron porte une charge négative.

$$
\boxed{\mathrm{Fe}^{2+}(\mathrm{aq})\longrightarrow\mathrm{Fe}^{3+}(\mathrm{aq})+\mathrm{e}^{-}}
$$

### Q4

> [!INDICATION]
> Faites coïncider le nombre d’électrons cédés par les ions fer(II) et le nombre d’électrons reçus par le dioxygène. Additionnez ensuite les deux demi-équations.

#### Solution

Un ion fer(II) fournit un électron. La réduction d’une molécule de dioxygène en consomme quatre. On multiplie donc la demi-équation d’oxydation par quatre et on écrit les deux demi-équations.

$$
\begin{aligned}
4\,\mathrm{Fe}^{2+}(\mathrm{aq})&\longrightarrow4\,\mathrm{Fe}^{3+}(\mathrm{aq})+4\,\mathrm{e}^{-} \\
\mathrm{O_2}(\mathrm{g})+4\,\mathrm{H}^{+}(\mathrm{aq})+4\,\mathrm{e}^{-}&\longrightarrow2\,\mathrm{H_2O}(\mathrm{l}).
\end{aligned}
$$

À l’addition, les électrons se simplifient. On retrouve l’équation proposée.

$$
\boxed{4\,\mathrm{Fe}^{2+}(\mathrm{aq})+\mathrm{O_2}(\mathrm{g})+4\,\mathrm{H}^{+}(\mathrm{aq})\longrightarrow4\,\mathrm{Fe}^{3+}(\mathrm{aq})+2\,\mathrm{H_2O}(\mathrm{l})}
$$

La charge totale est de $+12$ de part et d’autre. Les nombres d’atomes de fer, d’oxygène et d’hydrogène sont aussi conservés.

### Q5

> [!INDICATION]
> Équilibrez d’abord les atomes d’oxygène à l’aide des molécules d’eau. Utilisez ensuite les ions hydrogène pour équilibrer les atomes d’hydrogène.

#### Solution

Le précipité $\mathrm{Fe(OH)_3}$ contient trois atomes d’oxygène par atome de fer. Il faut donc trois molécules d’eau pour fournir ces atomes. Ces molécules apportent six atomes d’hydrogène, dont trois se retrouvent dans le précipité. Les trois autres apparaissent sous forme d’ions $\mathrm{H}^{+}$.

$$
\boxed{\mathrm{Fe}^{3+}(\mathrm{aq})+3\,\mathrm{H_2O}(\mathrm{l})\longrightarrow\mathrm{Fe(OH)_3}(\mathrm{s})+3\,\mathrm{H}^{+}(\mathrm{aq})}
$$

Cette écriture conserve aussi la charge totale de $+3$.

### Q6

> [!INDICATION]
> Retrouvez dans le document 9 la colonne correspondant exactement à la formule du solide formé.

#### Solution

Le solide formé est l’hydroxyde de fer(III), de formule $\mathrm{Fe(OH)_3}$. Le document 9 associe à ce précipité la couleur orange. **Les cours d’eau altérés prennent une couleur orange.**

### Effet d’une eau altérée sur les saumons

Le tableau du document 11 décrit trois milieux. Identifiez d’abord l’échantillon demandé, puis prélevez sa valeur de pH ou sa concentration selon la question.

### Q7

> [!INDICATION]
> Relevez dans le document 10 le mot qui qualifie le danger de l’acide sulfurique concentré. Cherchez le dessin qui représente ce danger.

#### Solution

Le document 10 qualifie l’acide sulfurique concentré de corrosif. **Le pictogramme B** montre deux tubes versant du liquide sur une main et sur un métal. Ce symbole représente la corrosion.

### Q8

> [!INDICATION]
> Prenez la concentration en ions hydronium de l’eau souterraine altérée dans le document 11. Appliquez la relation entre pH et concentration.

#### Solution

La valeur numérique de $[\mathrm{H_3O^+}]$ s’utilise en $\mathrm{mol}\cdot\mathrm{L}^{-1}$. On prend l’opposé de son logarithme décimal.

$$
\mathrm{pH}=-\log_{10}[\mathrm{H_3O^+}].
$$

Le document 11 donne la concentration $2{,}5\times10^{-3}\,\mathrm{mol}\cdot\mathrm{L}^{-1}$ pour l’eau souterraine altérée.

$$
\mathrm{pH}=-\log_{10}(2{,}5\times10^{-3}).
$$

$$
\boxed{\mathrm{pH}\simeq2{,}60}
$$

Cette valeur caractérise une eau acide.

### Q9

> [!INDICATION]
> Lisez le pH de la rivière altérée dans le tableau, puis placez cette valeur sur l’axe du document 12.

#### Solution

La rivière altérée a un pH de $7{,}4$ d’après le document 11. La zone « Bonne santé » du document 12 s’étend d’environ $6{,}5$ à $8{,}5$. La valeur $7{,}4$ se trouve dans cette zone. **Le pH de la rivière altérée est compatible avec la bonne santé des saumons.**

### Q10

> [!INDICATION]
> Dans le document 11, relevez la concentration en quantité de matière des ions sulfate de la rivière altérée.

> [!INDICATION]
> Isolez la concentration en masse dans la relation donnée. Convertissez le résultat dans l’unité utilisée pour exprimer le seuil.

#### Solution

La concentration des ions sulfate dans la rivière altérée est de $2{,}9\times10^{-3}\,\mathrm{mol}\cdot\mathrm{L}^{-1}$. On la multiplie par la masse molaire des ions sulfate.

$$
C_m=CM.
$$

$$
C_m=(2{,}9\times10^{-3}\,\mathrm{mol}\cdot\mathrm{L}^{-1})(96{,}1\,\mathrm{g}\cdot\mathrm{mol}^{-1}).
$$

$$
C_m=0{,}27869\,\mathrm{g}\cdot\mathrm{L}^{-1}.
$$

Un gramme vaut $1000\,\mathrm{mg}$. On multiplie donc la valeur numérique par $1000$ pour exprimer $C_m$ en $\mathrm{mg}\cdot\mathrm{L}^{-1}$.

$$
\boxed{C_m\simeq2{,}8\times10^2\,\mathrm{mg}\cdot\mathrm{L}^{-1}}
$$

La concentration mesurée dépasse le seuil de $128\,\mathrm{mg}\cdot\mathrm{L}^{-1}$. **La teneur en ions sulfate de la rivière altérée est défavorable au développement des saumons.**

> [!METHODE]
> Les deux critères s’évaluent séparément. Ici, le pH se situe dans la plage favorable et la teneur en ions sulfate dépasse le seuil.

## Bilan

- Pour une lecture à l’oscilloscope, repérez les points comparés, comptez leurs divisions horizontales et appliquez la base de temps. Pour le débitmètre, comparez les mesures sous la forme d’un écart absolu.
- Pour une équation différentielle, utilisez la condition initiale pour fixer la constante et étudiez la limite du terme exponentiel. Révisez la dérivée de $e^{ax}$, la différence des valeurs d’une primitive aux bornes et l’inversion de l’exponentielle par le logarithme.
- Pour un produit d’affixes, multipliez les modules et ajoutez les arguments. Un rapport d’homothétie négatif change le sens du vecteur issu du centre.
- Pour une réaction d’oxydoréduction, égalisez le nombre d’électrons échangés avant d’additionner les demi-équations. Pour vérifier un seuil de concentration, identifiez l’échantillon et comparez dans une unité commune.
