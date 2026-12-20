# Centrale-Supélec TSI — Physique-chimie 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/899b4d9b942f0f531c0411479c97c21c72c3a6b5#diff-2c2e9a28db5316f0d16d048bb32c4854995c6609c489c7037e83dcf1589d6fe1) |

## Présentation du sujet

Comment passer d'une mesure électrique de très faible amplitude à une commande fiable du pH ? Puis, une fois le biogaz produit, quelle part de son énergie peut-on valoriser ? Ces deux questions relient les trois parties indépendantes de l'épreuve de 4 h, calculatrice autorisée.

- **Q1–Q19 : de la sonde à la commande.** On étudie successivement le chargement d'un générateur réel, la réponse fréquentielle d'un filtre RC et deux comparateurs. La difficulté est de reconnaître quand l'égalité des potentiels d'entrée d'un ALI est utilisable.
- **Q20–Q24 : de la loi de vitesse à la mesure.** Une seule équation différentielle relie la concentration, la pente d'une droite expérimentale et le temps de demi-réaction.
- **Q25–Q46 : du combustible aux deux puissances utiles.** La thermochimie fixe la chaleur de combustion ; les principes de la thermodynamique et le diagramme enthalpique servent ensuite à suivre l'eau dans la centrale. La question décisive pour les signes est : « Quel système reçoit le transfert ? »

**Organisation possible :** 70 min pour la partie I, 20 min pour la partie II, 35 min pour la combustion, 100 min pour la centrale et 15 min de vérification. Les diviseurs de tension, la loi d'ordre un et le bilan de Hess sont de bons points d'entrée. Ne pas bloquer la suite sur une lecture graphique imprécise : les relations littérales restent exploitables. Trois lectures sont à faire : la figure 4 (moyenne, amplitude et période du signal), la figure 8 (pente de la droite) et les enthalpies repérées par des pointillés sur la figure A.

## Partie I — Étude de l’indicateur de suivi pH-métrique et de la régulation du pH

### I.A — Modélisation du pH-mètre

Avant d'interpréter la tension, il faut savoir si l'instrument la modifie. Le modèle de la sonde distingue sa tension à vide $E$ de sa tension en charge $e$.

### Q1
> [!INDICATION]
> Redessiner la boucle après avoir branché le voltmètre. Quelle résistance porte la tension effectivement lue ?

#### Solution

Le voltmètre n'est pas un circuit ouvert : sa résistance $R_V$ est parcourue par le même courant que la résistance interne $r$ de la sonde. La loi des mailles et la loi d'Ohm donnent

$$\begin{aligned}
i&=\frac{E}{r+R_V},\\
e&=R_Vi.
\end{aligned}$$

Par conséquent,

$$\boxed{e=E\frac{R_V}{r+R_V}}.$$

Avec $R_V=1{,}0\ \mathrm{M\Omega}$ et $r=10\ \mathrm{M\Omega}$, le voltmètre n'affiche qu'un onzième de $0{,}20\ \mathrm{mV}$ : **$e\simeq0{,}018\ \mathrm{mV}$**, soit $18\ \mathrm{\mu V}$.

> [!METHODE]
> Pour savoir si un voltmètre perturbe une mesure, ne pas juger sa résistance « grande » dans l'absolu. La comparer à la résistance interne de la source.

### Q2
> [!INDICATION]
> Former l'écart relatif en utilisant au dénominateur la valeur que l'on voulait mesurer.

#### Solution

La référence est la tension à vide $E$. D'après le diviseur précédent,

$$\begin{aligned}
\frac{|E-e|}{|E|}&=1-\frac{R'_V}{r+R'_V}\\
&=\frac{r}{r+R'_V}.
\end{aligned}$$

Pour rendre ce rapport inférieur à $1/10$, il faut $r+R'_V>10r$. **La borne inférieure est $9r=90\ \mathrm{M\Omega}$** ; il faut choisir une valeur supérieure à cette borne. La résistance de Q1 était donc loin de convenir.

### Q3
> [!INDICATION]
> Distinguer deux propriétés : le courant à l'entrée de l'ALI idéal et la différence de potentiel entre ses entrées en régime linéaire.

#### Solution

L'entrée non inverseuse prélève un courant nul. Contrairement au voltmètre de Q1, elle ne provoque donc aucune chute de tension dans $r$ : le potentiel $V^+$ vaut $E$. La sortie est directement reliée à l'entrée inverseuse, donc $V^-=u_1$. La contre-réaction négative et l'hypothèse de régime linéaire donnent $V^+=V^-$. Finalement,

$$\boxed{u_1=E}.$$

C'est le **montage suiveur**. Son intérêt n'est pas d'amplifier la tension : il reproduit la tension à vide de la sonde tout en permettant d'alimenter l'étage suivant.

### Q4
> [!INDICATION]
> Séparer le niveau moyen du signal et son oscillation autour de ce niveau. Pour placer la raie de l'oscillation, quelle durée faudrait-il mesurer ?

#### Solution

Pour un signal $E_0+a\cos(2\pi f_pt+\phi)$, le spectre unilatéral d'amplitude se construit ainsi :

- en $f=0$, dessiner un trait de hauteur $E_0$, valeur moyenne ;
- en $f=f_p$, dessiner un trait de hauteur $a$, amplitude crête ;
- ne pas tracer d'autres raies pour ce modèle sinusoïdal.

Sur un tracé temporel, le milieu des valeurs extrêmes donne $E_0$ et leur demi-écart donne $a$. Entre deux maxima successifs, on mesure $T$, puis on place la seconde raie à $1/T$.

Sur la figure 4, le signal oscille entre $0{,}15$ et $0{,}25\ \mathrm{mV}$ : **$E_0=0{,}20\ \mathrm{mV}$** et **$a=(0{,}25-0{,}15)/2=0{,}050\ \mathrm{mV}$**. Les maxima sont espacés de $0{,}20\ \mathrm s$ (huit périodes en $1{,}6\ \mathrm s$), donc $T\simeq0{,}20\ \mathrm s$ et **$f_p=1/T\simeq5\ \mathrm{Hz}$**. Le spectre comporte donc deux traits : $0{,}20\ \mathrm{mV}$ en $f=0$ et $0{,}050\ \mathrm{mV}$ en $f_p\simeq5\ \mathrm{Hz}$. Ce sont les valeurs du modèle de Q11 ($E$ et $E/4$ pour $E=0{,}20\ \mathrm{mV}$).

> [!PIEGE]
> Ne pas confondre amplitude crête et amplitude crête-à-crête. En spectre bilatéral, l'amplitude crête de la sinusoïde se répartirait entre les raies de fréquences opposées ; la raie continue, elle, ne se dédouble pas.

### I.B — Filtrage linéaire

Le signal contient une information proche du continu et une oscillation indésirable. Le régime sinusoïdal permet de savoir ce que le circuit fait à chacune, sans résoudre de nouveau l'équation du circuit pour chaque entrée.

### Q5
> [!INDICATION]
> Remplacer le condensateur par son comportement limite aux deux extrémités du domaine fréquentiel. Regarder où est prélevée la sortie.

#### Solution

À très basse fréquence, l'impédance du condensateur devient très grande. Le courant est presque nul ; la chute de tension dans $R$ l'est aussi. On retrouve donc l'entrée aux bornes du condensateur. À très haute fréquence, l'impédance du condensateur devient très petite : la tension à ses bornes tend vers zéro.

**Le filtre est un passe-bas.** On veut laisser passer les variations lentes du pH et placer la perturbation d'agitation dans la bande atténuée. Ce n'est donc pas la rapidité absolue de l'agitation qui compte, mais sa fréquence par rapport à la coupure.

### Q6
> [!INDICATION]
> Écrire un diviseur de tension en remplaçant les résistances par les impédances complexes appropriées.

#### Solution

Les dipôles $R$ et $C$ sont en série et la sortie est prise sur $C$. En l'absence de charge en sortie, le rapport des amplitudes complexes s'écrit

$$\begin{aligned}
H(\mathrm j\omega)&=\frac{Z_C}{R+Z_C}\\
&=\frac{1/(\mathrm j\omega C)}{R+1/(\mathrm j\omega C)}\\
&=\frac{1}{1+\mathrm j\omega RC}.
\end{aligned}$$

L'identification du terme constant au numérateur et du coefficient de $\mathrm j\omega$ au dénominateur donne **$H_0=1$** et **$\omega_0=1/(RC)$**. Le produit $RC$ est un temps ; son inverse a bien la dimension d'une pulsation.

### Q7
> [!INDICATION]
> Utiliser le module et l'argument du dénominateur, puis tenir compte du passage à l'inverse.

#### Solution

Le complexe $1+\mathrm jx$ a pour module $\sqrt{1+x^2}$ et pour argument $\arctan x$ pour $x\geq0$. Le numérateur étant réel positif,

$$\begin{aligned}
G(x)&=\frac{1}{\sqrt{1+x^2}},\\
\varphi(x)&=-\arctan x.
\end{aligned}$$

Le signe négatif traduit un **retard de phase** de la tension du condensateur sur la tension d'entrée. À fréquence nulle, on retrouve à la fois un gain unité et une phase nulle.

### Q8
> [!INDICATION]
> La définition usuelle de la coupure porte sur le gain comparé à celui de la bande passante, et non sur sa valeur absolue en volts.

#### Solution

À la coupure conventionnelle à $-3\ \mathrm{dB}$, le carré du gain est divisé par deux par rapport au maximum. Comme le maximum vaut 1, on résout

$$\frac{1}{1+x_c^2}=\frac12.$$

La pulsation réduite étant positive, **$x_c=1$**. La coupure correspond donc à $\omega_c=\omega_0$ ou, en fréquence, à $f_c=\omega_0/(2\pi)$. La valeur exacte du gain à ce point est $-10\log_{10}2\simeq-3{,}01\ \mathrm{dB}$.

### Q9
> [!INDICATION]
> Passer du rapport d'amplitudes aux décibels. Pour la limite basse, distinguer la droite asymptotique d'un équivalent du gain en décibels.

#### Solution

Le gain porte sur des amplitudes de tension : il faut prendre $20\log_{10}G$. La racine carrée du dénominateur fournit un facteur $1/2$, d'où

$$\boxed{G_{\mathrm{dB}}(x)=-10\log_{10}(1+x^2)}.$$

Pour $x\ll1$, écrire le logarithme décimal comme un logarithme népérien divisé par $\ln 10$. L'équivalent $\ln(1+x^2)\sim x^2$ donne

$$G_{\mathrm{dB}}(x)\sim-\frac{10}{\ln 10}x^2.$$

La courbe tend vers l'horizontale $0\ \mathrm{dB}$. Pour $x\gg1$, on a $\log_{10}(1+x^2)=2\log_{10}x+\log_{10}(1+x^{-2})$. Le dernier terme tend vers zéro : **la droite de haute fréquence est $-20\log_{10}x$**.

### Q10
> [!INDICATION]
> Choisir trois abscisses espacées d'une décade, dont la coupure. Placer d'abord les asymptotes, puis les points de la réponse réelle.

#### Solution

Prendre $X=\log_{10}x$ en abscisse. Pour le gain, tracer l'horizontale d'ordonnée zéro jusqu'à $X=0$, puis la droite de pente $-20\ \mathrm{dB}$ par unité de $X$. Pour tracer la **courbe réelle**, placer les valeurs calculées avec Q7 et Q9 :

| $X$ | $-1$ | $0$ | $1$ |
|---|---:|---:|---:|
| $G_{\mathrm{dB}}$ (dB) | $-0{,}043$ | $-3{,}01$ | $-20{,}04$ |
| $\varphi$ (degrés) | $-5{,}7$ | $-45$ | $-84{,}3$ |

Relier les points de gain par une courbe lisse qui s'approche des deux asymptotes. Pour la phase, tracer une courbe décroissante, presque horizontale vers $0^\circ$ à gauche, passant par $-45^\circ$ à la coupure, puis presque horizontale vers $-90^\circ$ à droite.

> [!PIEGE]
> L'origine $X=0$ du diagramme correspond à $x=1$, et non au continu. Le continu est la limite située tout à gauche du diagramme.

### Q11
> [!INDICATION]
> Traiter séparément les deux termes de l'entrée. À quelle pulsation faut-il évaluer la fonction de transfert pour chacun ?

> [!INDICATION]
> Pour une sinusoïde en régime forcé permanent, identifier ce qui est multiplié par le module et ce à quoi s'ajoute l'argument.

#### Solution

Le terme constant de l'entrée voit le gain $H(0)=1$ : il ressort inchangé. Pour la sinusoïde, la pulsation réduite est $x=10$. Le filtre ne change pas la pulsation et multiplie l'amplitude complexe par $H(10\mathrm j\omega_0)$. Le signal de sortie s'écrit donc

$$u_2(t)=E+\frac{E}{4\sqrt{101}}\cos\!\big(10\omega_0t-\arctan 10\big).$$

Par identification :

| Constante | Expression | Valeur pour $E=0{,}20\ \mathrm{mV}$ |
|---|---|---|
| $A_1$ | $E$ | $0{,}20\ \mathrm{mV}$ |
| $A_2$ | $E/(4\sqrt{101})$ | $0{,}00498\ \mathrm{mV}$, soit environ $5{,}0\ \mathrm{\mu V}$ |
| $\omega_2$ | $10\omega_0$ | inchangée |
| $\psi_2$ | $-\arctan 10$ | $-1{,}47\ \mathrm{rad}$, soit $-84{,}3^\circ$ |

En entrée, l'ondulation crête vaut 25 % de la moyenne ; en sortie, elle n'en vaut plus qu'environ **2,5 %**. Il reste néanmoins une oscillation, ce qui aura de l'importance au voisinage du seuil d'un comparateur.

### I.C — Régulation du pH

### I.C.1) Les solutions régulatrices

### Q12
> [!INDICATION]
> Choisir une solution acide simple et préciser le contre-ion qui assure l'électroneutralité.

#### Solution

On peut employer une solution aqueuse d'acide chlorhydrique. Ses ions caractéristiques sont **$\mathrm{H_3O^+}$ et $\mathrm{Cl^-}$**. C'est l'apport d'ions oxonium, et non celui de chlorure, qui permet de faire baisser le pH. « pH− » désigne le **sens de correction**, pas la charge électrique d'un ion.

### Q13
> [!INDICATION]
> Chercher cette fois une base soluble dans l'eau et donner les deux ions de la solution.

#### Solution

La soude, solution aqueuse d'hydroxyde de sodium, contient **$\mathrm{Na^+}$ et $\mathrm{OH^-}$**. Les ions hydroxyde neutralisent des ions oxonium ; le pH augmente. Le cation sodium est le contre-ion dans cet exemple.

### I.C.2) Comparateur simple

### Q14
> [!INDICATION]
> Rechercher une liaison entre la sortie et l'entrée inverseuse avant d'utiliser les propriétés du régime linéaire.

#### Solution

Il n'y a pas de boucle de contre-réaction négative. L'ALI en boucle ouverte amplifie la différence $\varepsilon=V^+-V^-$ jusqu'à atteindre l'une des tensions de saturation dès que cette différence est non nulle. Il fonctionne **en régime non linéaire, comme comparateur**.

> [!PIEGE]
> Les courants d'entrée sont nuls pour l'ALI idéal, y compris en comparateur. En revanche, l'égalité $V^+=V^-$ utilisée pour le suiveur n'est pas une propriété générale de l'ALI saturé.

### Q15
> [!INDICATION]
> Former la tension différentielle dans l'ordre « entrée non inverseuse moins entrée inverseuse ».

#### Solution

Sur la figure 6, la référence est sur l'entrée $+$ et la mesure sur l'entrée $-$. On a donc $\varepsilon=U_r-u_2$. Le tracé, parcouru de gauche à droite sur l'axe $u_2$, est le suivant :

1. un palier **$s=+U_s$** tant que $u_2<U_r$ ;
2. un saut descendant à l'abscisse $U_r$ ;
3. un palier **$s=-U_s$** pour $u_2>U_r$.

Le saut n'a pas de largeur : le seuil est le même à la montée et à la descente. À $\varepsilon=0$, le seul critère de signe ne fixe pas l'état de sortie.

### Q16
> [!INDICATION]
> Imaginer la tension filtrée lorsque sa valeur moyenne est presque égale à la référence. Que se passe-t-il au cours d'une période de l'ondulation résiduelle ?

#### Solution

Si la moyenne coïncide avec $U_r$, une oscillation, même très petite, peut faire passer la mesure de part et d'autre du seuil à chaque période. Le régulateur commanderait alors alternativement les deux solutions alors même que le pH est voisin de la valeur recherchée.

Le comparateur simple peut bien indiquer **de quel côté d'une consigne** se trouve la mesure. Mais il n'a pas de mémoire et ne distingue pas un seuil bas d'un seuil haut. Il ne réalise donc pas la commande robuste demandée pour la plage $[6{,}8\,;7{,}2]$.

### I.C.3) Comparateur à hystérésis ou trigger de Schmitt

### Q17
> [!INDICATION]
> Au nœud $V^+$, repérer la résistance qui aboutit à la référence et celle qui aboutit à la sortie.

#### Solution

Le nœud est relié à $U_r$ par $R_1$ et à $s$ par $R_2$. Aucun courant n'entre dans l'ALI. En comptant positivement les courants arrivant au nœud, il vient

$$\frac{U_r-V^+}{R_1}+\frac{s-V^+}{R_2}=0.$$

On isole le potentiel :

$$\boxed{V^+=\frac{R_2U_r+R_1s}{R_1+R_2}}.$$

Contrairement au comparateur précédent, la tension de comparaison **dépend de la sortie**. Pour vérifier les coefficients, imaginer $R_1$ très petite devant $R_2$ : le nœud doit alors être presque au potentiel $U_r$.

### Q18
> [!INDICATION]
> Figer la sortie dans son état initial et calculer la référence qu'elle impose alors à l'entrée non inverseuse.

> [!INDICATION]
> Chercher dans quel sens la mesure doit franchir cette référence. Refaire ensuite le raisonnement avec l'autre saturation.

#### Solution

L'entrée inverseuse porte $u_2$. Avec $s=-U_s$, l'état bas reste cohérent tant que $V^+-u_2<0$. Si $u_2$ décroît, cette différence devient positive au franchissement du seuil

$$\boxed{U_{b+}=\frac{R_2U_r-R_1U_s}{R_1+R_2}}.$$

La sortie passe à $+U_s$, ce qui augmente immédiatement $V^+$. Pour repartir vers la saturation négative, il faut maintenant que $u_2$ croisse et dépasse

$$\boxed{U_{b-}=\frac{R_2U_r+R_1U_s}{R_1+R_2}}.$$

> [!PIEGE]
> L'indice du sujet indique la **destination de la sortie**. $U_{b+}$ fait basculer vers $+U_s$ ; c'est pourtant le plus bas des deux seuils de la tension d'entrée.

### Q19
> [!INDICATION]
> Dessiner deux paliers de saturation. Les parcourir d'abord en augmentant $u_2$ depuis une faible valeur, puis en la diminuant depuis une forte valeur.

#### Solution

À faible $u_2$, la sortie est haute. Sur le graphique $(u_2,s)$, on parcourt le palier supérieur vers la droite jusqu'à $U_{b-}$, où l'on descend sur le palier inférieur. Au retour, on parcourt le palier inférieur vers la gauche jusqu'à $U_{b+}$, où l'on remonte. La boucle est donc parcourue **dans le sens horaire**.

Dans l'intervalle compris entre les deux seuils, connaître $u_2$ ne suffit pas : il faut aussi connaître le dernier seuil franchi. La largeur de l'intervalle et son centre sont

$$\begin{aligned}
U_{b-}-U_{b+}&=\frac{2R_1U_s}{R_1+R_2},\\
\frac{U_{b-}+U_{b+}}{2}&=\frac{R_2U_r}{R_1+R_2}.
\end{aligned}$$

Pour $k>0$, régler les seuils à $6{,}8k$ et $7{,}2k$ permet de commander pH+ lorsque le seuil bas est franchi à la baisse, et pH− lorsque le seuil haut est franchi à la hausse. **Le retour de la commande exige alors la traversée de toute la bande** : une petite ondulation près d'une borne ne déclenche plus d'alternances rapides. Entre les bornes, la commande est mémorisée, et non nécessairement arrêtée.

## Partie II — Étude cinétique de décomposition du substrat dans un digesteur anaérobie

L'hydrolyse est l'étape limitante du modèle. On cherche ici une information de vitesse, distincte d'une information d'équilibre : la première se lit sur l'évolution temporelle du substrat.

### Q20
> [!INDICATION]
> Distinguer le chemin suivi pour aller des réactifs aux produits et la différence entre les états final et initial.

#### Solution

Un catalyseur participe à des étapes du mécanisme, accélère la réaction et est **régénéré** au cours du processus. Il ne subit donc pas de consommation nette dans l'équation de la réaction catalysée.

Il rend accessible un chemin de plus faible **barrière d'activation**. On parle d'abaissement de l'énergie d'activation dans la description cinétique, ou de la barrière d'enthalpie libre d'activation. Cela ne signifie pas que le catalyseur abaisse $\Delta_rG^\circ$ ou change $\Delta_rH^\circ$ entre réactifs et produits. **L'équilibre à température fixée reste inchangé.**

### Q21
> [!INDICATION]
> Traduire l'ordre un par une équation sur la vitesse de disparition du substrat, puis séparer les variables.

#### Solution

Pour un milieu de volume constant, la vitesse de disparition est $-\mathrm d[S]/\mathrm dt$. L'ordre un conduit à

$$-\frac{\mathrm d[S]}{\mathrm dt}=k[S].$$

La séparation des variables permet d'intégrer en utilisant la condition initiale :

$$\int_{[S]_0}^{[S](t)}\frac{\mathrm dC}{C}=-\int_0^t k\,\mathrm dt'.$$

Il vient $\ln([S](t)/[S]_0)=-kt$, puis

$$\boxed{[S](t)=[S]_0\mathrm e^{-kt}}.$$

Le signe est vérifiable sans calcul : pour $k>0$, la concentration doit décroître à partir de $[S]_0$.

### Q22
> [!INDICATION]
> Comparer la loi intégrée à l'équation d'une droite dans les coordonnées exactes de la figure 8.

#### Solution

L'ordonnée n'est pas $[S]$, mais $y=\ln([S]/[S]_0)$. La loi trouvée donne $y=-kt$ ; le modèle prévoit donc une droite passant par l'origine. Choisir deux points assez éloignés **sur la droite d'ajustement** et calculer

$$\boxed{k=-\frac{y_b-y_a}{t_b-t_a}}.$$

L'ordonnée est sans dimension et l'axe horizontal est en heures : le résultat est positif et s'exprime en $\mathrm{h^{-1}}$. On peut aussi employer l'origine, qui est sur la droite, et un point bien lisible.

Sur la figure 8, la droite part de l'origine et atteint $y\simeq-1{,}2$ pour $t=100\ \mathrm h$. Il vient **$k\simeq1{,}2/100\ \mathrm h=1{,}2\times10^{-2}\ \mathrm{h^{-1}}$**.

### Q23
> [!INDICATION]
> Relier la moitié de l'avancement final à la concentration restante dans le cas de cette disparition totale.

#### Solution

Par définition, à $t_{1/2}$, l'avancement a parcouru la moitié du trajet entre sa valeur initiale et sa valeur finale. Le modèle prévoit ici la disparition totale de $S$ à long terme, donc il en reste exactement la moitié à $t_{1/2}$. En divisant la loi de Q21 par $[S]_0$, on obtient

$$\mathrm e^{-kt_{1/2}}=\frac12.$$

Le logarithme donne le résultat

$$\boxed{t_{1/2}=\frac{\ln 2}{k}}.$$

Pour l'application numérique, avec $k\simeq1{,}2\times10^{-2}\ \mathrm{h^{-1}}$ (Q22) :

$$t_{1/2}\simeq\frac{0{,}693}{1{,}2\times10^{-2}\ \mathrm{h^{-1}}}\simeq58\ \mathrm h.$$

Un caractère propre à l'ordre un apparaît : **ce temps ne dépend pas de $[S]_0$**.

### Q24
> [!INDICATION]
> Traduire d'abord « il reste la moitié du substrat » en une ordonnée du graphique, avant de chercher l'abscisse.

#### Solution

Le rapport des concentrations vaut $1/2$, donc l'ordonnée cherchée est

$$y_{1/2}=\ln(1/2)\simeq-0{,}693.$$

Partir de cette ordonnée, entre $-0{,}5$ et $-1$, tracer l'horizontale jusqu'à la droite, puis la verticale jusqu'à l'axe des temps : on lit **$t_{1/2}\simeq58\ \mathrm h$**. Ce temps coïncide avec le $\ln 2/k\simeq58\ \mathrm h$ de Q23 à la précision du tracé. L'accord est attendu : substituer cette abscisse dans $y=-kt$ redonne précisément $-\ln 2$, et $k$ vient de la même droite.

## Partie III — Valorisation énergétique des biogaz

### III.A — Combustion du biogaz

Trois bilans doivent rester distincts : le quotient de réaction renseigne sur le déplacement d'équilibre, l'enthalpie de réaction sur la chaleur à température fixée, et l'enthalpie totale sur la température de flamme adiabatique.

### Q25
> [!INDICATION]
> Revenir à la définition d'une enthalpie standard de formation et à l'état de référence de chaque élément.

#### Solution

Une enthalpie standard de formation correspond à la formation d'une mole d'espèce à partir des éléments dans leurs états standard de référence. À 298 K, ces références sont justement $\mathrm{O_2(g)}$ pour l'oxygène et $\mathrm{N_2(g)}$ pour l'azote. Dans chacun des deux cas, aucun changement n'est à effectuer. **Les deux valeurs manquantes sont $0\ \mathrm{kJ\,mol^{-1}}$**, par convention.

### Q26
> [!INDICATION]
> Compter les moles de gaz de part et d'autre, en gardant l'état physique de l'eau écrit dans le sujet.

#### Solution

Pour le système idéal à composition donnée, chaque pression partielle est proportionnelle à la pression totale. Dans le quotient de réaction, le facteur dépendant de la pression totale a pour exposant la variation du nombre stœchiométrique de moles gazeuses :

$$\Delta\nu_g=(1+2)-(1+2)=0.$$

Après une compression isotherme, le quotient conserve donc sa valeur. La constante d'équilibre n'a pas changé non plus puisque $T$ est inchangée. Si le système était à l'équilibre, **il y reste sans déplacement de la réaction**.

> [!PIEGE]
> Le seul argument « la constante d'équilibre ne dépend que de la température » ne suffit pas : une compression peut changer le quotient de réaction. C'est l'annulation de $\Delta\nu_g$ qui règle ce cas.

### Q27
> [!INDICATION]
> Calculer le signe de l'enthalpie de combustion à partir des formations standard. Appliquer ensuite la loi de déplacement de l'équilibre.

#### Solution

Pour une mole de méthane, on forme une mole de dioxyde de carbone et deux moles d'eau vapeur. La somme « produits moins réactifs », avec les coefficients stœchiométriques, donne

$$\begin{aligned}
\Delta_rH^\circ(298\ \mathrm K)
&=\big[-393{,}5+2(-241{,}8)-(-74{,}9)\big]\ \mathrm{kJ\,mol^{-1}}\\
&=-802{,}2\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

Le sens direct libère de la chaleur. Lorsqu'on augmente la température, l'équilibre se déplace dans le sens qui en absorbe, donc **vers le méthane et le dioxygène**. Il s'agit d'une conclusion sur la composition d'équilibre, et non sur la vitesse de combustion.

### Q28
> [!INDICATION]
> Convertir d'abord le volume initial en quantité de méthane. Pour quel choix de température des produits peut-on employer directement l'enthalpie de Q27 ?

#### Solution

La loi des gaz parfaits s'applique au méthane avant combustion. En pascals, la pression vaut $1{,}00\times10^5\ \mathrm{Pa}$. On en déduit

$$\begin{aligned}
n_0&=\frac{P_0V}{RT}\\
&\simeq40{,}4\ \mathrm{mol}.
\end{aligned}$$

Une mole de méthane consommée correspond à une mole d'avancement. Pour des produits pris à 298 K comme les réactifs, $\Delta H=n_0\Delta_rH^\circ$. Le diazote de l'air n'a pas changé d'état et n'a pas à être inclus dans cette différence. À pression constante et en l'absence de travail autre que celui des forces de pression,

$$\boxed{Q_P=\Delta H\simeq-3{,}24\times10^7\ \mathrm J}.$$

La combustion **libère $32{,}4\ \mathrm{MJ}$** : la chaleur algébriquement reçue par le gaz est négative. Si les produits restaient chauds, il faudrait inclure leur échauffement dans $\Delta H$.

### Q29
> [!INDICATION]
> Pour chercher une température maximale, décider si les gaz doivent perdre de la chaleur au profit de l'extérieur.

> [!INDICATION]
> Imaginer un chemin en deux étapes : réaction à la température initiale, puis chauffage de toutes les espèces présentes après réaction, y compris l'inerte éventuel.

#### Solution

On modélise une combustion totale à pression constante, **sans perte thermique**. Avec le seul travail de pression, l'enthalpie totale est alors conservée. Cela ne signifie pas que la température reste constante : la baisse d'enthalpie chimique est compensée par l'échauffement des produits.

Prenons une mole de $\mathrm{CH_4}$, deux moles de $\mathrm{O_2}$ et $a$ moles éventuelles de $\mathrm{N_2}$. Il reste après combustion une mole de $\mathrm{CO_2}$, deux moles de vapeur d'eau et les $a$ moles de diazote. En prenant constants les $C_{P,m}$ du tableau, la capacité thermique des produits pour cette base de calcul vaut

$$C_{P,\mathrm{prod}}=(38{,}5+2\times36{,}2+28{,}7a)\ \mathrm{J\,K^{-1}}.$$

La réaction à 298 K libère $802\,200\ \mathrm J$ pour la mole de méthane. Il faut donc résoudre

$$C_{P,\mathrm{prod}}(T_{\max}-298\ \mathrm K)=802\,200\ \mathrm J.$$

**Interprétation dans l'air de Q28.** En modélisant l'air sec par un mélange molaire 20/80 de dioxygène et de diazote, $a=8$. On obtient $C_{P,\mathrm{prod}}=340{,}5\ \mathrm{J\,K^{-1}}$, puis **$T_{\max}\simeq2654\ \mathrm K$**. La composition numérique de l'air est ici une approximation annoncée, pas une donnée du tableau.

**Interprétation en dioxygène pur.** La quantité est également « juste suffisante » si l'on prend deux moles de dioxygène pur. Cette fois $a=0$ ; on trouve **$T_{\max}\simeq7532\ \mathrm K$**. L'absence de gaz inerte à réchauffer explique la différence. À de telles températures, supposer des capacités thermiques égales à leurs valeurs à 298 K et exclure la dissociation est très grossier : il s'agit d'une température du modèle.

> [!METHODE]
> Le diazote n'intervient pas dans l'enthalpie de la réaction à température fixée, mais il intervient dans l'échauffement des fumées. C'est la différence essentielle entre Q28 et Q29.

### III.B — Cogénération par centrale à vapeur

### III.B.1) Description du cycle thermodynamique

Choisir l'eau du cycle comme système et conserver d'abord la convention des transferts **reçus par cette eau**. On changera de point de vue lorsqu'on demandera les puissances reçues par la turbine ou par l'eau domestique.

### Q30
> [!INDICATION]
> Suivre un cycle et nommer, pour chaque échange, celui qui donne l'énergie et celui qui la reçoit.

#### Solution

Dans la chaudière, la source chaude donne de la chaleur à l'eau : **$Q_c>0$**. Dans le condenseur, c'est l'eau du cycle qui chauffe la source froide : **$Q_f<0$**. Lors de la détente, l'eau entraîne l'arbre de la turbine ; le travail reçu par l'eau est donc **$W_t<0$**. Si on le conservait, le travail de pompe serait au contraire positif pour l'eau.

### Q31
> [!INDICATION]
> Comparer la nature du fluide qui traverse la turbine à celle du mélange qui brûle.

#### Solution

Le méthane brûle avec le dioxygène du côté chaud de la chaudière. De l'autre côté de la paroi circule de l'eau, qui se vaporise et entraîne la turbine : les produits de combustion ne parcourent pas le cycle de l'eau. C'est le sens de **combustion externe**.

Un avantage est la souplesse sur la source chaude : la turbine à vapeur peut fonctionner avec différents combustibles employés dans une chaudière appropriée. À l'inverse, dans un **moteur à allumage commandé** modélisé par le cycle de Beau de Rochas, la combustion se produit dans le cylindre et les gaz qui en résultent poussent directement le piston.

### Q32
> [!INDICATION]
> Mettre au numérateur l'énergie utile, prise positivement, et au dénominateur l'énergie prélevée à la source chaude.

#### Solution

Le moteur est utilisé ici pour produire du travail. Le fluide fournit $-W_t$ à la turbine, quantité positive. Si le travail de pompe est négligeable, c'est aussi la production mécanique nette. La chaudière apporte $Q_c$, d'où

$$\boxed{r=-\frac{W_t}{Q_c}}.$$

Avec une pompe non négligeable, le numérateur serait $-(W_t+W_p)$ : la compression consomme une partie de la production mécanique.

### Q33
> [!INDICATION]
> Le premier principe sur un cycle élimine le travail. Quel second bilan fait intervenir les températures des sources ?

> [!INDICATION]
> Garder $Q_f$ algébrique jusqu'à son élimination et distinguer entropie échangée et entropie créée.

#### Solution

Au retour à l'état initial, la variation d'énergie du fluide est nulle. En négligeant la pompe, le premier principe donne

$$Q_c+Q_f+W_t=0.$$

Ainsi le rendement peut s'écrire $r=1+Q_f/Q_c$. Le fluide revient aussi à son entropie initiale ; cela n'impose pas que l'entropie créée soit nulle. Avec les sources idéales aux températures $T_c$ et $T_f$, le bilan est

$$0=\frac{Q_c}{T_c}+\frac{Q_f}{T_f}+S_c.$$

Il en résulte $Q_f=-T_f(Q_c/T_c+S_c)$, puis

$$\boxed{r=1-\frac{T_f}{T_c}-\frac{T_f S_c}{Q_c}}.$$

Le dernier terme est soustrait et $S_c\geq0$ : **les irréversibilités diminuent le rendement** à températures des sources et chaleur reçue données.

### Q34
> [!INDICATION]
> Dans l'expression précédente, identifier la condition permettant le rendement le plus élevé.

#### Solution

Le meilleur cas est le cycle réversible, sans entropie créée. Le rendement maximal entre les deux sources est donc celui de Carnot :

$$\begin{aligned}
r_c&=1-\frac{T_f}{T_c}\\
&=1-\frac{300}{603}\\
&\simeq0{,}502.
\end{aligned}$$

**On ne peut convertir en travail plus d'environ 50,2 % de la chaleur reçue** dans un moteur cyclique entre ces deux thermostats. Les températures du quotient sont des températures absolues.

### III.B.2) Diagramme des frigoristes

Dans un diagramme $(h,\log P)$, les isobares sont horizontales et leurs longueurs horizontales se lisent en différences d'enthalpie. Pour chaque appareil en régime stationnaire, avec énergies cinétique et potentielle négligées, on utilisera $h_{\mathrm{sortie}}-h_{\mathrm{entrée}}=q+w$, où $w$ est le travail massique d'arbre reçu par le fluide.

### Q35
> [!INDICATION]
> Placer d'abord les états dont la phase est connue : liquide juste saturé et vapeur à la disparition de la dernière goutte.

> [!INDICATION]
> Une fois la haute et la basse pression fixées, utiliser la propriété de la détente pour trouver le point de sortie de turbine.

#### Solution

1. **État 1 :** à la basse pression $P_f=P_{\mathrm{sat}}(T_f)$, sur le bord liquide de la cloche.
2. **État 2 :** liquide comprimé à $128\ \mathrm{bar}$, sur l'isotherme $300\ \mathrm K$. La montée en pression ne s'accompagne que d'un petit accroissement d'enthalpie.
3. **État 3 :** sur l'horizontale de haute pression, après chauffage du liquide puis traversée du domaine diphasé. La description détaillée de III.B.2 arrête l'évaporation à la dernière goutte : le point est **sur le bord vapeur**, et non loin dans le domaine surchauffé.
4. **État 4 :** suivre depuis 3 la courbe d'entropie constante jusqu'à l'isobare de 1. Le point 4 est dans le domaine liquide-vapeur. La condensation ramène de 4 à 1 sur l'horizontale basse.

Schéma de parcours, sans échelle ni représentation de la cloche :

```text
log P
  ↑
  |    2 ─────────────────→ 3
  |    ↑                  ↙
  |    |               ↙
  |    1 ←────────── 4
  +──────────────────────────→ h
```

Sur la figure A, quatre points bleus marquent déjà les états et les pointillés verticaux donnent $h_1\simeq h_2\simeq111$, $h_4\simeq1592$ et $h_3\simeq2648$, en $\mathrm{kJ\,kg^{-1}}$ : il reste à nommer les points 1 à 4 et à tracer les quatre étapes. Le point 2 est à la verticale de 1.

### Q36
> [!INDICATION]
> Isoler la chaudière en régime permanent. Y a-t-il un arbre mécanique qui traverse cette surface de contrôle côté eau ?

#### Solution

Pour l'eau entrant en 2 et sortant en 3, l'énergie reçue provient uniquement du chauffage. Le travail de circulation est déjà pris en compte dans l'enthalpie. Le premier principe donne **$q_c=h_3-h_2$**.

Pour l'application numérique, la pompe est adiabatique et $h_2-h_1=w_p$. À l'ordre où l'on néglige ce petit travail, on peut utiliser $h_2\simeq h_1$ :

$$\begin{aligned}
q_c&\simeq (2648-111)\ \mathrm{kJ\,kg^{-1}}\\
&\simeq2{,}54\ \mathrm{MJ\,kg^{-1}}.
\end{aligned}$$

Ce remplacement concerne l'enthalpie, pas la pression : $P_1$ et $P_2$ sont au contraire très différentes.

### Q37
> [!INDICATION]
> Reprendre le même bilan pour la turbine. Identifier le terme d'échange qui s'annule cette fois.

#### Solution

Le débit est permanent et la turbine est adiabatique, donc $q_{3\to4}=0$. La variation d'enthalpie est égale au travail d'arbre reçu par l'eau :

$$\begin{aligned}
w_t&=h_4-h_3\\
&\simeq (1592-2648)\ \mathrm{kJ\,kg^{-1}}\\
&\simeq-1056\ \mathrm{kJ\,kg^{-1}}.
\end{aligned}$$

La détente fait diminuer l'enthalpie : l'eau **fournit** environ $1{,}06\ \mathrm{MJ}$ mécaniques par kilogramme. Le signe changerait si l'on écrivait le travail reçu par la turbine.

### Q38
> [!INDICATION]
> Comparer les déplacements horizontaux $1\to2$ et $3\to4$. Pour estimer le premier autrement, penser au petit volume massique d'un liquide.

#### Solution

Sur le diagramme, le travail massique reçu en pompe vaut $h_2-h_1$, bien inférieur à la chute d'enthalpie de la turbine. On peut vérifier que cela ne provient pas simplement d'une mauvaise résolution graphique. Pour un liquide en compression adiabatique réversible,

$$\mathrm dh=T\,\mathrm ds+v_\ell\,\mathrm dP.$$

L'entropie est constante et le volume massique varie peu. Avec l'ordre de grandeur usuel $v_\ell\simeq10^{-3}\ \mathrm{m^3\,kg^{-1}}$ pour l'eau, cela donne

$$\begin{aligned}
w_p&\simeq v_\ell(P_2-P_1)\\
&\simeq 10^{-3}\times 12{,}8\times10^6\ \mathrm{J\,kg^{-1}}\\
&\simeq13\ \mathrm{kJ\,kg^{-1}}.
\end{aligned}$$

Il faut comparer $13$ à $1056$ dans la même unité : **la pompe consomme de l'ordre de 1,2 % du travail de turbine**. Elle n'a pas un travail nul ; sa consommation est négligeable pour le bilan demandé.

### Q39
> [!INDICATION]
> Suivre l'isobare basse depuis l'intérieur de la cloche jusqu'à son bord liquide. Pourquoi la machine ne renvoie-t-elle pas directement le mélange de l'état 4 dans la pompe ?

#### Solution

À pression fixée, un corps pur diphasé liquide-vapeur est à la température de saturation correspondante. Le trajet $4\to1$ est donc **isobare et isotherme** à $T_f$. Il reste de moins en moins de vapeur jusqu'à obtenir uniquement du liquide saturé en 1.

Le condenseur remplit deux fonctions : il cède de la chaleur à une source froide et rend possible la compression d'un **liquide** de faible volume massique. C'est cette dernière propriété qui explique le faible coût mécanique trouvé en Q38.

### Q40
> [!INDICATION]
> Écrire l'enthalpie d'un kilogramme de mélange en répartissant sa masse entre liquide et vapeur. Les deux enthalpies de référence doivent être prises à la même pression.

#### Solution

Notons $h_{\ell,f}$ et $h_{g,f}$ les enthalpies du liquide saturé et de la vapeur saturée à $T_f$. On a $h_{\ell,f}=h_1$. L'enthalpie étant extensive, un kilogramme de mélange au point 4 possède l'enthalpie massique

$$h_4=(1-x_{v4})h_{\ell,f}+x_{v4}h_{g,f}.$$

La différence $h_{g,f}-h_{\ell,f}$ est la chaleur latente massique $L_f=\Delta h_v(T_f)$. En isolant le titre en vapeur,

$$\boxed{x_{v4}=\frac{h_4-h_1}{L_f}}.$$

Graphiquement, c'est le rapport entre la longueur horizontale de 1 à 4 et la **largeur totale** de la cloche sur l'isobare froide. La première longueur vaut $1592-111=1481\ \mathrm{kJ\,kg^{-1}}$. La seconde se lit sur la figure A : l'isobare $P_f\simeq0{,}035\ \mathrm{bar}$ rejoint le bord vapeur de la cloche vers $h\simeq2550\ \mathrm{kJ\,kg^{-1}}$, soit $L_f\simeq2550-111\simeq2440\ \mathrm{kJ\,kg^{-1}}$, ce que confirment les tables de saturation de l'eau à $300\ \mathrm K$. On trouve **$x_{v4}\simeq1481/2440\simeq0{,}61$**, soit environ 61 % de vapeur en masse, en accord avec la courbe $x=0{,}6$ voisine du point 4.

> [!PIEGE]
> $h_3$ est bien une enthalpie de vapeur saturée dans la description du cycle, mais à la **haute** pression. Il serait incorrect d'employer $h_3-h_1$ pour la chaleur latente à basse pression.

### Q41
> [!INDICATION]
> Commencer par les deux machines adiabatiques réversibles. Pour la chaudière, séparer l'échauffement monophasé et le changement de phase.

> [!INDICATION]
> Comparer la masse qui se vaporise dans la chaudière à celle qui se liquéfie effectivement dans le condenseur.

#### Solution

Une transformation adiabatique réversible n'échange pas d'entropie et n'en crée pas. On obtient directement

$$\begin{aligned}
\Delta S_{1\to2}&=0,\\
\Delta S_{3\to4}&=0.
\end{aligned}$$

Dans la chaudière, la température d'entrée est pratiquement $T_f$. Pour la masse $m$ de liquide portée à $T_c$, l'expression fournie donne $m c_{\mathrm{eau}}\ln(T_c/T_f)$. Vient ensuite la vaporisation de **toute** la masse à $T_c$. À saturation, la différence d'entropie massique entre vapeur et liquide vaut $\Delta h_v(T_c)/T_c$. En additionnant,

$$\boxed{\Delta S_{2\to3}=m c_{\mathrm{eau}}\ln\!\left(\frac{T_c}{T_f}\right)+m\frac{\Delta h_v(T_c)}{T_c}}.$$

Dans le condenseur, il y a déjà du liquide en 4 ; seule la masse $mx_{v4}$ doit se liquéfier. La variation d'entropie est négative :

$$\boxed{\Delta S_{4\to1}=-mx_{v4}\frac{\Delta h_v(T_f)}{T_f}}.$$

> [!METHODE]
> Pour calculer la variation d'entropie du fluide, raisonner sur ses états. Diviser toute la chaleur de chaudière par $T_c$ ne donnerait pas en général cette variation : pendant le chauffage du liquide, sa température n'est pas constante.

### Q42
> [!INDICATION]
> Additionner les variations d'une même fonction d'état sur les quatre trajets. La masse totale doit disparaître du résultat.

#### Solution

Le fluide retrouve son état de départ, donc les variations d'entropie positives dans la chaudière compensent la variation négative dans le condenseur. Après simplification par $m$, la relation devient

$$c_{\mathrm{eau}}\ln\!\left(\frac{T_c}{T_f}\right)+\frac{\Delta h_v(T_c)}{T_c}
=x_{v4}\frac{\Delta h_v(T_f)}{T_f}.$$

On en déduit

$$\boxed{x_{v4}=\frac{T_f}{\Delta h_v(T_f)}
\left[c_{\mathrm{eau}}\ln\!\left(\frac{T_c}{T_f}\right)+\frac{\Delta h_v(T_c)}{T_c}\right]}.$$

Le crochet a la dimension d'une entropie massique, tout comme $\Delta h_v(T_f)/T_f$ : le quotient est bien sans dimension. La somme nulle des variations d'entropie du **fluide** n'affirme pas que la centrale et ses sources évoluent réversiblement.

### Q43
> [!INDICATION]
> Multiplier le travail massique approprié par le débit. Vérifier à qui la question attribue la puissance reçue.

#### Solution

Chaque kilogramme d'eau cède à la turbine $h_3-h_4$ sous forme de travail. À débit constant,

$$\boxed{P_t=-D_{m1}w_t=D_{m1}(h_3-h_4)}.$$

Le produit de $1{,}0\ \mathrm{kg\,s^{-1}}$ par $1056\ \mathrm{kJ\,kg^{-1}}$ vaut $1056\ \mathrm{kJ\,s^{-1}}$. La turbine reçoit donc une puissance **positive, de l'ordre de $1{,}1\ \mathrm{MW}$**. C'est une puissance mécanique sur l'arbre, pas encore une puissance électrique nette.

Avec $q_c\simeq2537\ \mathrm{kJ\,kg^{-1}}$, la fraction mécanique est d'environ $1056/2537$, soit **42 %**. Elle reste inférieure aux 50,2 % de Q34, ce qui constitue un contrôle du bilan.

### III.B.3) Récupération de l’énergie thermique

Le changement de système est ici utile : isoler les **deux courants ensemble** élimine l'échange de chaleur interne et relie directement les variations d'enthalpie de l'eau du cycle et de l'eau domestique.

### Q44
> [!INDICATION]
> Sur une frontière englobant tout l'échangeur, identifier les deux entrées et les deux sorties d'enthalpie.

#### Solution

Le fluide moteur entre en 4 et sort en 1. Son débit d'enthalpie diminue de $D_{m1}(h_4-h_1)$. Puisque l'échangeur est stationnaire, calorifugé vis-à-vis de l'extérieur et sans arbre mécanique, cette diminution doit se retrouver dans l'augmentation du débit d'enthalpie de l'eau domestique. La puissance thermique du bilan est donc

$$\begin{aligned}
P_d&=D_{m1}(h_4-h_1)\\
&\simeq 1{,}0\times(1592-111)\ \mathrm{kW}\\
&\simeq1481\ \mathrm{kW}.
\end{aligned}$$

Cela représente **environ $1{,}5\ \mathrm{MW}$**. C'est une chaleur de condensation disponible à $T_f$ : sa température n'est pas arbitraire.

> [!PIEGE]
> « Calorifugé » ne veut pas dire que les deux fluides n'échangent pas de chaleur entre eux. C'est le transfert thermique à travers la frontière extérieure de l'ensemble qui est nul.

### Q45
> [!INDICATION]
> Écrire la puissance qu'il faut fournir à un courant d'eau liquide pour lui faire subir l'élévation de température indiquée.

> [!INDICATION]
> Après le calcul du débit, comparer la température de sortie visée à celle du fluide qui fournit la chaleur.

#### Solution

Pour l'eau domestique, la variation d'enthalpie massique est assimilée à $c_{\mathrm{eau}}\Delta T_d$. La différence entre $60\,^\circ\mathrm C$ et $5{,}0\,^\circ\mathrm C$ vaut $55\ \mathrm K$. En égalant puissance gagnée et puissance disponible, on obtient

$$\begin{aligned}
D_d&=\frac{P_d}{c_{\mathrm{eau}}\Delta T_d}\\
&\simeq\frac{1481}{4{,}18\times55}\ \mathrm{kg\,s^{-1}}\\
&\simeq6{,}4\ \mathrm{kg\,s^{-1}}.
\end{aligned}$$

Les unités sont cohérentes : un débit de chaleur en $\mathrm{kJ\,s^{-1}}$ est divisé par une énergie en $\mathrm{kJ\,kg^{-1}}$.

**Ce débit est une réponse de premier principe, pas un point de fonctionnement réalisable ici.** La condensation du fluide moteur se fait à $300\ \mathrm K$, soit environ $27\,^\circ\mathrm C$. Dès que l'eau domestique atteint cette température, il n'y a plus d'écart favorable au chauffage ; elle ne peut pas ressortir à $60\,^\circ\mathrm C$ par ce seul échange passif. Même un montage à contre-courant ne supprime pas cette limite. Il faudrait une condensation à température plus élevée, ou un chauffage complémentaire.

### Q46
> [!INDICATION]
> L'installation rend maintenant deux services. Les compter au numérateur et reprendre au dénominateur la puissance thermique apportée en chaudière.

#### Solution

Avec une pompe négligée, la puissance mécanique utile est $P_t$. Si toute la chaleur de condensation est également utile, on définit l'efficacité énergétique par

$$e_{\mathrm{cogen}}=\frac{P_t+P_d}{D_{m1}q_c}.$$

Les enthalpies permettent de vérifier la simplification avant de faire l'application numérique. Par unité de masse, la somme des énergies valorisées est

$$(h_3-h_4)+(h_4-h_1)=h_3-h_1.$$

L'énergie reçue est $h_3-h_2$, assimilée à $h_3-h_1$ lorsque le travail de pompe est négligé. Avec les valeurs intermédiaires en kilowatts,

$$\boxed{e_{\mathrm{cogen}}\simeq\frac{1056+1481}{2537}=1}.$$

Si l'on conserve le petit travail de pompe, il faut retrancher sa puissance de celle de la turbine ; le numérateur net est alors exactement égal à la puissance en chaudière dans ce bilan sans pertes.

**Pourquoi 100 % ne contredit-il pas Carnot ?** Le rendement de Carnot ne compte que le travail. Ici, sur $2{,}54\ \mathrm{MW}$ apportés, environ $1{,}06\ \mathrm{MW}$ sont mécaniques et $1{,}48\ \mathrm{MW}$ restent thermiques. Compter ces deux usages ne revient pas à transformer toute la chaleur en électricité. De plus, la chaleur n'est réellement utile que si un usage est possible à sa température : les $60\,^\circ\mathrm C$ annoncés ne sont pas accessibles avec le condenseur à $300\ \mathrm K$ du modèle.

## Bilan

- **En électronique**, commencer par l'interaction entre la source et ce qu'on lui branche. Puis distinguer trois opérations : reproduire une tension sans charger la source, sélectionner les fréquences, et prendre une décision à seuils.
- **En cinétique**, écrire la loi intégrée avant de lire le graphique. L'échelle verticale détermine à la fois le sens de la pente et l'ordonnée à utiliser pour le temps de demi-réaction.
- **En thermochimie**, annoncer les états finaux : produits ramenés à la température initiale pour une chaleur de combustion, produits chauds sans perte thermique pour une température de flamme.
- **Sur une centrale**, indiquer le système et le sens du débit avant chaque différence d'enthalpie. Enfin, soumettre tout bilan de récupération à deux contrôles distincts : l'énergie se conserve-t-elle et la chaleur peut-elle circuler dans le sens supposé ?
