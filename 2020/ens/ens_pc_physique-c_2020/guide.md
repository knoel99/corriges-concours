# ENS PC — Physique C 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a1567c418988ed43eba76adc22224b20a4d58ac4#diff-8cca7c14e8c600625b142871645b25812b2bcbd010f42ba8497b227f814ad182) |

## Présentation du sujet

**Nature de l'épreuve.** Composition de physique C (U) du concours d'admission 2020 des Écoles normales supérieures, filière PC : six heures, calculatrice interdite, applications numériques à un chiffre significatif. Un formulaire donne les constantes, les caractéristiques du Soleil et de la Lune, la divergence en coordonnées cylindriques, l'intégrale gaussienne, l'intégrale $\int_0^1\mathrm dx/\sqrt{1/x-1} = \pi/2$ et les graphes de l'exponentielle et du logarithme, qui servent de table de valeurs.

**Thème.** « Gravitation et secteur sombre de l'Univers » : 66 questions en trois parties largement indépendantes, conçues pour être traitées dans l'ordre.

- **Partie I — Gravitation et principe d'équivalence (Q1 à Q25).** On écrit les équations du champ gravitationnel par analogie avec l'électrostatique, puis on montre qu'un observateur en chute libre ne peut pas détecter localement un champ uniforme. Viennent ensuite le test d'Apollo 15, la comparaison de la courbure des trajectoires dans l'espace et dans l'espace-temps, et l'effondrement d'une boule homogène.
- **Partie II — Galaxies et matière noire (Q26 à Q48).** Après quelques ordres de grandeur, l'équation d'équilibre radial relie la vitesse de rotation à la masse intérieure. Les courbes de rotation plates contredisent la seule matière visible, ce qui motive un halo de matière noire (profil de Navarro-Frenk-White). La dernière sous-partie mesure la densité locale à partir de la distribution verticale des étoiles.
- **Partie III — Cosmologie et énergie noire (Q49 à Q66).** Facteur d'échelle, équations de Friedmann, paramètre d'état ; Univers de matière, Univers d'énergie noire, puis modèle mixte compatible avec un Big Bang et une accélération actuelle.

**Notions mobilisées.** Électrostatique (équations locales, théorème de Gauss, symétries), mécanique du point (lois de Newton, énergie, coordonnées cylindriques), changement de référentiel et forces d'inertie, intégrales et équations différentielles séparables, premier principe de la thermodynamique, interprétation microscopique de la pression, analyse dimensionnelle.

**Difficulté et longueur.** Les calculs sont classiques et rarement longs. La difficulté tient aux nombreuses questions qualitatives (Q3, Q6 à Q11, Q21, Q24, Q36, Q37, Q49, Q63, Q65, Q66), où il faut une réponse physique précise et argumentée en peu de lignes, et à quelques raisonnements moins standard : Q19 (espace-temps), Q21 (homogénéité conservée), Q46 (comptage d'étoiles). Six heures pour 66 questions laissent environ cinq minutes par question.

**Questions abordables à ne pas laisser passer.** Q1, Q2, Q4, Q5 (Gauss), Q12 à Q17 (chute libre), Q23 et Q25 (intégrale première, intégrale donnée), Q26, Q27, Q30, Q31, Q33 (calculs directs), Q41, Q44, Q45, puis presque toute la partie III (Q50 à Q60).

**Gestion du temps.** Compter environ deux heures pour la partie I, deux heures pour la partie II et une heure et demie pour la partie III, en gardant une marge pour relire les applications numériques. Si une question qualitative bloque, écrire l'idée principale en deux lignes et avancer : la suite n'en dépend presque jamais.

**Mode d'emploi.** Chercher chaque question seul ; ouvrir la première indication en cas de blocage, réessayer, puis la seconde ; lire la solution ensuite.

**Limite de la source.** Les figures (figure 1, courbes de rotation de la figure 2, fonction de la figure 3, graphes du formulaire) ont été lues sur le PDF du sujet. Les valeurs qui en sont tirées sont des lectures approchées.

## Partie I — Gravitation et principe d'équivalence

La partie part de l'analogie formelle entre électrostatique et gravitation, puis en montre la limite : la « charge » gravitationnelle est la masse inerte elle-même. Toute la partie tourne autour de cette égalité.

## I.1 — Équations du champ gravitationnel

**Rappels de cours.** Équations locales de l'électrostatique : $\mathrm{div}\,\vec E = \rho_q/\varepsilon_0$ et $\overrightarrow{\mathrm{rot}}\,\vec E = \vec 0$. Le théorème de Gauss s'en déduit par la formule d'Ostrogradski. Pour l'appliquer : les invariances de la distribution fixent les variables dont dépend le champ, ses plans de symétrie fixent sa direction (un vecteur polaire appartient à tout plan de symétrie de ses sources). On choisit ensuite une surface fermée sur laquelle le flux se calcule.

### Q1

> [!INDICATION]
> Deux équations locales : l'une relie le champ à ses sources, l'autre traduit le caractère statique du champ.

#### Solution

Le champ électrostatique créé par une densité de charge $\rho_q$ obéit aux équations de Maxwell-Gauss et de Maxwell-Faraday en régime statique :

$$\mathrm{div}\,\vec E = \frac{\rho_q}{\varepsilon_0}$$

$$\overrightarrow{\mathrm{rot}}\,\vec E = \vec 0$$

Le champ dérive donc d'un potentiel $V$, avec $\vec E = -\overrightarrow{\mathrm{grad}}\,V$, solution de l'équation de Poisson $\Delta V = -\rho_q/\varepsilon_0$. La forme intégrale de la première équation est le théorème de Gauss :

$$\oint_S \vec E\cdot\mathrm d\vec S = \frac{Q_{\text{int}}}{\varepsilon_0}$$

La force exercée sur une particule de charge $q$ placée dans ce champ est

$$\boxed{\vec F = q\,\vec E}$$

> [!METHODE]
> Forme locale et forme intégrale se correspondent : la divergence donne le flux à travers une surface fermée (Ostrogradski), le rotationnel donne la circulation sur un contour fermé (Stokes). Citer les deux formes montre qu'on sait passer de l'une à l'autre.

### Q2

> [!INDICATION]
> Comparez terme à terme la loi de Coulomb et la loi de la gravitation de Newton : quelle grandeur remplace la charge, quelle constante remplace $1/(4\pi\varepsilon_0)$ ?

> [!INDICATION]
> Attention au signe : deux charges de même signe se repoussent, deux masses s'attirent.

#### Solution

Les forces de Coulomb et de Newton entre deux particules distantes de $r$ ont la même structure ($\vec u_{12}$ est le vecteur unitaire dirigé de 1 vers 2) :

$$\vec F_{1\to2} = \frac{q_1q_2}{4\pi\varepsilon_0\,r^2}\,\vec u_{12}$$

$$\vec F_{1\to2} = -\frac{G\,m_1m_2}{r^2}\,\vec u_{12}$$

| Électrostatique | Gravitation |
|---|---|
| charge $q$ | masse $m$ |
| champ $\vec E$, force $q\vec E$ | champ $\vec K$, force $m\vec K$ |
| constante $1/(4\pi\varepsilon_0)$ | constante $-G$ |
| densité de charge $\rho_q$ | masse volumique $\rho$ |

La correspondance $1/\varepsilon_0 \leftrightarrow -4\pi G$ donne les équations du champ gravitationnel :

$$\boxed{\mathrm{div}\,\vec K = -4\pi G\,\rho}$$

$$\boxed{\overrightarrow{\mathrm{rot}}\,\vec K = \vec 0}$$

$\rho(\vec r)$ est la **masse volumique** : la masse d'un volume élémentaire $\mathrm d\tau$ centré en ce point vaut $\rho\,\mathrm d\tau$. Sa dimension est celle d'une masse par unité de volume, $\mathrm{M\cdot L^{-3}}$, en $\mathrm{kg\cdot m^{-3}}$.

On en déduit le théorème de Gauss gravitationnel et l'existence d'un potentiel $\Phi$, avec $\vec K = -\overrightarrow{\mathrm{grad}}\,\Phi$ :

$$\oint_S \vec K\cdot\mathrm d\vec S = -4\pi G\,M_{\text{int}}$$

$$\Delta\Phi = 4\pi G\,\rho$$

> [!PIEGE]
> Écrire $\mathrm{div}\,\vec K = +4\pi G\rho$ ferait d'une masse une source de champ divergent, donc répulsif. Un contrôle rapide : le flux du champ gravitationnel sortant d'une sphère entourant une masse doit être négatif, puisque le champ pointe vers la masse.

### Q3

> [!INDICATION]
> Au-delà des équations, comparez les « charges » : quels signes peuvent-elles prendre ? Qu'en résulte-t-il pour un grand nombre de particules ?

#### Solution

La charge électrique peut être positive ou négative, alors que la masse est toujours positive : deux charges de même signe se repoussent, deux masses s'attirent toujours. Il en découle plusieurs différences.

- La gravitation ne peut pas être écrantée : il n'existe ni matière « gravitationnellement neutre » ni cage de Faraday gravitationnelle, et les contributions de toutes les masses s'ajoutent.
- La matière étant électriquement neutre à grande échelle, l'interaction électrostatique y est écrantée. La gravitation, pourtant beaucoup plus faible (entre deux protons, la force électrostatique l'emporte d'un facteur de l'ordre de $10^{36}$), domine donc aux échelles astronomiques.
- Tout corps est soumis à la gravitation, alors que seuls les corps chargés sont sensibles au champ électrique.

> [!METHODE]
> Pour une question ouverte de comparaison, donner une différence nette (ici le signe unique de la masse), puis ses conséquences physiques. Une liste de différences sans hiérarchie convainc moins.

### Q4

> [!INDICATION]
> Travaillez en coordonnées sphériques centrées sur la boule. Distinguez les invariances (de quelles coordonnées dépend le champ ?) et les symétries (quelle est sa direction ?).

> [!INDICATION]
> Surface de Gauss : la sphère concentrique passant par le point considéré. Il y a deux cas pour la charge intérieure.

#### Solution

On repère le point $M$ par ses coordonnées sphériques $(r,\theta,\varphi)$ de centre $O$, centre de la boule.

- **Invariances** : la distribution de charge est invariante par toute rotation autour de $O$. La composante radiale du champ ne dépend donc que de $r$.
- **Symétries** : tout plan contenant la droite $(OM)$ est un plan de symétrie de la distribution. Le champ électrostatique, vecteur polaire, appartient à chacun de ces plans, donc à leur intersection $(OM)$ : $\vec E(M) = E(r)\,\vec e_r$.

Le théorème de Gauss appliqué à la sphère de centre $O$ et de rayon $r$ s'écrit

$$4\pi r^2E(r) = \frac{Q_{\text{int}}(r)}{\varepsilon_0}$$

La charge intérieure vaut $\frac43\pi r^3\rho_{q,0}$ si $r\le R$. Elle vaut $Q = \frac43\pi R^3\rho_{q,0}$ si $r\ge R$.

À l'intérieur ($r\le R$) :

$$\boxed{\vec E_{\text{int}}(\vec r) = \frac{\rho_{q,0}}{3\varepsilon_0}\,\vec r}$$

À l'extérieur ($r\ge R$) :

$$\boxed{\vec E_{\text{ext}}(\vec r) = \frac{\rho_{q,0}R^3}{3\varepsilon_0}\,\frac{\vec r}{r^3}}$$

À l'extérieur, c'est le champ d'une charge ponctuelle $Q$ placée en $O$, soit $Q\,\vec r/(4\pi\varepsilon_0r^3)$. Le champ est continu en $r = R$ (pas de charge surfacique) : il croît linéairement jusqu'à $R$, puis décroît en $1/r^2$.

> [!METHODE]
> Le plan type d'un calcul par le théorème de Gauss : invariances, puis symétries, puis surface fermée adaptée, flux, charge intérieure dans chaque domaine, et enfin un contrôle (continuité en l'absence de charge surfacique, limite de la charge ponctuelle à grande distance).

> [!PIEGE]
> Les invariances ne donnent pas la direction du champ, et les symétries ne donnent pas ses variables. Écrire « par symétrie sphérique, $\vec E = E(r)\vec e_r$ » mélange les deux arguments que l'énoncé demande de séparer.

> [!JURY]
> Une étude de symétrie se rédige en nommant les invariances et les plans de symétrie, puis en concluant explicitement sur les variables et sur la direction du champ. La seule mention « par symétrie » ne justifie rien.

### Q5

> [!INDICATION]
> Transposez Q4 avec le dictionnaire de Q2 : seule change la constante du théorème de Gauss.

#### Solution

La boule de masse a les mêmes invariances et les mêmes plans de symétrie que la boule chargée. Le champ $\vec K$, force par unité de masse, est un vecteur polaire comme $\vec E$ : $\vec K = K(r)\,\vec e_r$. Le théorème de Gauss gravitationnel (Q2), appliqué à la sphère de rayon $r$, donne

$$4\pi r^2K(r) = -4\pi G\,M_{\text{int}}(r)$$

La masse intérieure vaut $\frac43\pi r^3\rho_0$ si $r\le R$. Elle vaut $M = \frac43\pi R^3\rho_0$ si $r\ge R$.

À l'intérieur ($r\le R$) :

$$\boxed{\vec K_{\text{int}}(\vec r) = -\frac{4\pi G\rho_0}{3}\,\vec r}$$

À l'extérieur ($r\ge R$) :

$$\boxed{\vec K_{\text{ext}}(\vec r) = -GM\,\frac{\vec r}{r^3}}$$

On retrouve la relation (4) : hors de la boule, le champ est celui d'une masse ponctuelle $M$ placée au centre. Il est dirigé vers le centre (attraction) et continu en $r = R$.

> [!METHODE]
> Le champ intérieur d'une boule homogène est linéaire en $\vec r$ : c'est lui qui rend harmoniques les oscillations dans un tunnel traversant une planète homogène, et c'est lui qui servira en Q20 pour l'effondrement de la boule.

## I.2 — Chute libre et principe d'équivalence

**Rappels de cours.** Soit $\mathcal R'$ un référentiel en translation par rapport au référentiel galiléen $\mathcal R$, avec l'accélération d'entraînement $\vec a_e$ (accélération de son origine). La deuxième loi de Newton y prend la forme $m\vec a' = \vec F - m\vec a_e$. La force de Coriolis n'apparaît que si $\mathcal R'$ tourne par rapport à $\mathcal R$. L'impesanteur est l'absence de poids apparent ; elle ne signifie pas l'absence de gravitation.

### Q6

> [!INDICATION]
> L'observateur n'est pas chargé : est-il accéléré ? Que fait une particule chargée lâchée sans vitesse près de lui ?

#### Solution

L'observateur, non chargé, n'est soumis à aucune force : son référentiel reste galiléen. Il lâche sans vitesse initiale une particule d'essai de charge $q$ et de masse $m$ connues. Elle prend un mouvement rectiligne uniformément accéléré, d'accélération

$$\vec a = \frac{q}{m}\,\vec E$$

La direction de l'accélération donne celle du champ (même sens si $q>0$, sens opposé si $q<0$), et sa norme donne $E = m\,a/|q|$. On peut aussi mesurer au dynamomètre la force $q\vec E$ à compenser pour maintenir la charge immobile, ou comparer le mouvement de la particule chargée à celui d'une particule neutre, qui reste immobile. Ces expériences n'utilisent qu'un petit voisinage de l'observateur : elles sont locales.

### Q7

> [!INDICATION]
> Quelle est l'accélération de l'observateur dans le référentiel galiléen ? Dépend-elle de sa masse ?

> [!INDICATION]
> Écrivez la deuxième loi de Newton dans un référentiel en translation accélérée : quelles forces d'inertie faut-il ajouter, et que vaut leur somme avec la force de gravitation ?

#### Solution

L'observateur, de masse $m_0$, n'est soumis qu'à la gravitation : $m_0\vec a_0 = m_0\vec K$, donc $\vec a_0 = \vec K$, quelle que soit sa masse. Son référentiel $\mathcal R'$ (axes de directions fixes) est en translation uniformément accélérée par rapport au référentiel galiléen $\mathcal R$, avec l'accélération d'entraînement $\vec a_e = \vec K$. Il n'est pas galiléen.

Pour une particule de masse $m$ soumise à la gravitation et à d'autres forces de résultante $\vec F$, il faut ajouter dans $\mathcal R'$ la force d'inertie d'entraînement $-m\vec a_e$. La force de Coriolis est nulle, car $\mathcal R'$ est en translation :

$$\begin{aligned}
m\,\vec a' &= \vec F + m\vec K - m\vec a_e\\
&= \vec F
\end{aligned}$$

La force d'inertie compense exactement la force de gravitation : **dans le référentiel en chute libre, la deuxième loi de Newton prend la forme qu'elle aurait dans un référentiel galiléen sans champ de gravitation**, $m\vec a' = \vec F$.

> [!METHODE]
> La compensation n'est exacte que parce que la même masse $m$ figure dans le terme d'inertie et dans la force de gravitation. Avec une force électrique, la force d'inertie $-m\vec a_e$ ne compenserait pas $q\vec E$ pour toutes les particules à la fois.

> [!PIEGE]
> La force de Coriolis est nulle parce que le référentiel est en translation, pas parce que le champ est uniforme. Un référentiel en chute libre qui tournerait ferait apparaître des forces centrifuge et de Coriolis.

### Q8

> [!INDICATION]
> Appliquez le résultat de Q7 à une masse d'essai soumise à la seule gravitation, quelles que soient sa masse et sa composition.

#### Solution

Non. D'après Q7, une particule d'essai soumise à la seule gravitation a, dans $\mathcal R'$, une accélération nulle, quelles que soient sa masse et sa nature. Lâchée au repos, elle reste immobile par rapport à l'observateur ; lancée, elle se déplace en ligne droite à vitesse constante. Aucune expérience locale ne distingue cette situation de celle d'un référentiel galiléen sans gravitation : **le champ gravitationnel uniforme n'est détectable ni en direction ni en norme par l'observateur en chute libre**. Seule une non-uniformité du champ (effet de marée) pourrait le révéler, et elle ne se manifeste pas localement.

> [!METHODE]
> Comparer Q6 et Q8 : en électrostatique, l'observateur neutre et la charge d'essai n'ont pas la même accélération, ce qui révèle le champ ; en gravitation, ils ont toujours la même. C'est l'énoncé « faible » du principe d'équivalence, point de départ de la relativité générale.

### Q9

> [!INDICATION]
> La station et l'astronaute ont-ils la même accélération ? Le champ de pesanteur est-il nul à quelques centaines de kilomètres d'altitude ?

#### Solution

La station et l'astronaute sont en chute libre dans le champ de la Terre (on néglige le frottement de la haute atmosphère) : ils ont la même accélération $\vec K$, celle de leur mouvement orbital. Vers $400\ \mathrm{km}$ d'altitude, le champ vaut encore près de 90 % de sa valeur au sol : la gravitation n'a pas disparu.

Dans le référentiel de la station, la force d'inertie d'entraînement $-m\vec K$ compense la force de gravitation (Q7). L'astronaute ne presse plus sur le plancher et flotte : c'est l'**impesanteur**, absence de poids apparent, et non une absence de gravitation. La rotation propre de la station (un tour par orbite, environ $90$ minutes) et la non-uniformité du champ ne laissent que des accélérations résiduelles très faibles (microgravité).

> [!PIEGE]
> Répondre que l'astronaute est « trop loin de la Terre pour être attiré » est faux : le facteur $(R_T/(R_T+h))^2$ vaut environ $0{,}9$. C'est justement parce que la gravitation agit que la station tourne autour de la Terre.

### Q10

> [!INDICATION]
> Écrivez la deuxième loi de Newton en séparant la masse du terme d'inertie et celle de la force.

> [!INDICATION]
> En électrostatique, quel rapport joue le rôle de $m_i/m_g$ ? Prend-il la même valeur pour toutes les particules ?

#### Solution

Dans un référentiel galiléen :

$$\boxed{m_i\,\frac{\mathrm d^2\vec r}{\mathrm dt^2} = m_g\,\vec K}$$

L'accélération vaut donc $\vec K/\alpha_{\text{eq}}$.

En électrostatique, $m\,\mathrm d^2\vec r/\mathrm dt^2 = q\vec E$ : la charge joue le rôle de la masse grave, et l'équivalent de $\alpha_{\text{eq}}$ est le rapport $m/q$, inverse de la charge massique. Ce rapport n'a rien d'universel. En valeur absolue, il est environ $1{,}8\times10^3$ fois plus grand pour le proton que pour l'électron ; il change de signe avec la charge et devient infini pour une particule neutre.

Les trajectoires dans un champ électrique dépendent donc de la particule : c'est ce qui permet de détecter le champ (Q6) ou de trier des particules (spectrométrie de masse). En gravitation au contraire, $\alpha_{\text{eq}}$ est le même pour tous les corps : la chute libre est universelle et le champ s'efface dans le référentiel en chute libre. Rien dans la mécanique newtonienne n'impose $m_i = m_g$ : c'est un fait expérimental érigé en principe.

### Q11

> [!INDICATION]
> Une force d'inertie a-t-elle une source, une réaction ? Comment varie-t-elle dans l'espace, comparée au champ créé par un astre ?

#### Solution

Une force d'inertie ne résulte d'aucune interaction : elle n'a ni source ni réaction (pas de troisième loi de Newton), et un choix de référentiel galiléen la fait disparaître partout à la fois. Une force de gravitation résulte d'une interaction avec des masses, qui subissent la réaction opposée, et son champ est imposé par la répartition de ces masses.

Le champ d'un astre est radial, décroît en $1/r^2$ et s'annule à l'infini : il n'est pas uniforme. La force d'inertie d'entraînement d'une translation est au contraire uniforme dans tout l'espace, et la force centrifuge croît avec la distance à l'axe. Un changement de référentiel ne peut donc annuler un champ gravitationnel réel qu'au voisinage d'un point : les différences de champ d'un point à l'autre (forces de marée) subsistent. **À grande échelle, la non-uniformité du champ et l'existence d'une source distinguent la gravitation d'une force d'inertie.**

> [!METHODE]
> Les forces de marée sont la signature non locale d'un champ réel. La question Q20 en donne un exemple : dans le référentiel d'un grain en chute libre, ses voisins subissent la différence des champs entre deux points.

## I.3 — Test du principe d'équivalence

**Rappels de cours.** Un objet lâché sans vitesse initiale d'une hauteur $z_0$ dans un champ uniforme $g$ tombe en $\sqrt{2z_0/g}$. Pour $|\varepsilon|\ll1$, $\sqrt{1+\varepsilon}\simeq1+\varepsilon/2$.

### Q12

> [!INDICATION]
> Sur la Lune, il n'y a pas d'air : quelle force reste-t-il ? Exprimez l'accélération d'un objet de coefficient $\alpha_{\text{eq}}$ à l'aide de Q10.

#### Solution

Sur la Lune, sans atmosphère, le marteau et la plume ne subissent que la gravitation lunaire, uniforme sur un mètre de chute ($z_0\ll R_L$) :

$$g_L = \frac{GM_L}{R_L^2}$$

D'après Q10, chaque objet a l'accélération $g_L/\alpha_{\text{eq}}$. Des objets de masses, de formes et de compositions très différentes n'arrivent ensemble au sol que si leurs coefficients $\alpha_{\text{eq}}$ sont égaux. Avec $\alpha_{\text{eq}} = 1$ pour l'un et $1+\delta\alpha_{\text{eq}}$ pour l'autre, lâchés ensemble au repos d'une hauteur $z_0$, les durées de chute sont

$$t_1 = \sqrt{\frac{2z_0}{g_L}}$$

$$t_2 = \sqrt{\frac{2z_0\,(1+\delta\alpha_{\text{eq}})}{g_L}}$$

Un écart entre les durées de chute mesurerait $\delta\alpha_{\text{eq}}$ ; leur égalité observée le borne. Sur Terre, le frottement de l'air, dont l'effet sur la chute dépend de la forme et de la masse de l'objet, masquerait cet écart : la plume tomberait beaucoup plus lentement.

### Q13

> [!INDICATION]
> Développez $t_2$ au premier ordre en $\delta\alpha_{\text{eq}}$, puis traduisez la condition $|t_2-t_1|\le\delta t$.

#### Solution

Au premier ordre en $\delta\alpha_{\text{eq}}$, $t_2 = t_1\sqrt{1+\delta\alpha_{\text{eq}}}$ donne

$$t_2 - t_1 \simeq \frac{t_1\,\delta\alpha_{\text{eq}}}{2}$$

L'expérience impose $|t_2 - t_1|\le\delta t$. La précision du test est donc $\delta\alpha_{\text{eq}} = 2\,\delta t/t_1$, soit, avec $t_1 = R_L\sqrt{2z_0/(GM_L)}$ :

$$\boxed{\delta\alpha_{\text{eq}} = \frac{\delta t}{R_L}\,\sqrt{\frac{2GM_L}{z_0}}}$$

> [!PIEGE]
> Le facteur $1/2$ du développement limité se perd facilement, ce qui donne une précision deux fois trop bonne. Contrôle physique : la durée de chute varie comme la racine de $\alpha_{\text{eq}}$, donc une variation relative $\delta\alpha_{\text{eq}}$ ne change la durée que de moitié moins. L'incertitude sur $\alpha_{\text{eq}}$ est le double de l'incertitude relative sur la durée.

### Q14

> [!INDICATION]
> Calculez d'abord $GM_L$, puis $g_L$ ; gardez deux chiffres dans les calculs intermédiaires et arrondissez à la fin.

#### Solution

On calcule $GM_L\approx6{,}67\times7{,}35\times10^{11}$, soit $4{,}9\times10^{12}\ \mathrm{m^3\,s^{-2}}$, et $R_L^2\approx3{,}0\times10^{12}\ \mathrm{m^2}$. On en déduit $g_L\approx1{,}6\ \mathrm{m\,s^{-2}}$ et $t_1\approx1{,}1\ \mathrm s$. Alors :

$$\begin{aligned}
\delta\alpha_{\text{eq}} &= \delta t\,\sqrt{\frac{2g_L}{z_0}}\\
&\approx 0{,}02\times\sqrt{3{,}2}
\end{aligned}$$

$$\boxed{\delta\alpha_{\text{eq}} \approx 4\times10^{-2}}$$

L'expérience d'Apollo 15 vérifie le principe d'équivalence à quelques pourcents près. MICROSCOPE fait mieux de douze ordres de grandeur.

> [!JURY]
> Une application numérique se donne avec son unité et avec la précision demandée, ici un chiffre significatif. Sans calculatrice, on peut garder deux chiffres dans les calculs intermédiaires, puis arrondir le résultat final.

## I.4 — Des trajectoires de chute libre similaires ?

**Rappels de cours.** Dans un champ uniforme, la trajectoire d'un projectile est une parabole, parcourue avec une composante horizontale de la vitesse constante. En un point d'une trajectoire où la vitesse vaut $v$, l'accélération normale vaut $v^2/\mathcal R$, où $\mathcal R$ est le rayon de courbure. Au sommet d'une parabole, toute l'accélération de pesanteur est normale.

### Q15

> [!INDICATION]
> Deux lois de conservation : l'une vectorielle pour la direction horizontale, l'autre scalaire. Le signe de la composante verticale se discute à part.

#### Solution

Entre A et B, le point n'est soumis qu'à son poids $-mg\,\vec e_y$.

- Aucune force n'agit selon $x$ : la composante horizontale de la quantité de mouvement se conserve, donc $v_{B,x} = \dot x_0$.
- L'énergie mécanique $\frac12mv^2 + mgy$ se conserve et $y_B = y_A = 0$ : $v_B^2 = v_A^2$. Avec la conservation de $v_x$, on obtient $v_{B,y}^2 = \dot y_0^2$.

En A, le point monte ($\dot y_0>0$, puisqu'il atteint $h>0$). La composante $v_y = \dot y_0 - gt$ décroît et ne change de signe qu'une fois, au sommet : en B, le point descend. Donc

$$\boxed{v_{B,x} = \dot x_0}$$

$$\boxed{v_{B,y} = -\dot y_0}$$

> [!PIEGE]
> La conservation de l'énergie ne fixe que le carré de $v_{B,y}$. Le signe moins vient d'un argument physique (le point redescend), qu'il faut écrire.

### Q16

> [!INDICATION]
> Intégrez $\ddot x = 0$ et $\ddot y = -g$. Au sommet, la composante verticale de la vitesse s'annule : que vaut alors $v_h$ ?

> [!INDICATION]
> Par symétrie de la parabole, la durée totale est le double de la durée de montée. Éliminez ensuite les composantes de la vitesse initiale au profit de $L$ et $v_h$.

#### Solution

Les équations du mouvement $\ddot x = 0$ et $\ddot y = -g$ s'intègrent avec les conditions initiales :

$$x(t) = \dot x_0\,t$$

$$y(t) = \dot y_0\,t - \frac{gt^2}{2}$$

Au sommet, atteint à l'instant $t_h = \dot y_0/g$, la vitesse est horizontale : $v_h = \dot x_0$. La hauteur vaut $h = \dot y_0^2/(2g)$.

Le point revient en $y = 0$ à $t_L = 2\dot y_0/g$, à l'abscisse $L = \dot x_0\,t_L$. On en tire $t_L = L/v_h$, puis $\dot y_0 = gL/(2v_h)$ :

$$\boxed{t_L = \frac{L}{v_h}}$$

$$\boxed{h = \frac{gL^2}{8v_h^2}}$$

> [!METHODE]
> On peut aussi écrire $h = g\,t_L^2/8$ : la hauteur atteinte ne dépend que de la durée du vol. Cette forme sert directement en Q19.

### Q17

> [!INDICATION]
> Application directe de Q16 ; attention aux puissances de dix pour la balle de fusil.

#### Solution

Avec $L = 10\ \mathrm m$ et $g = 10\ \mathrm{m\,s^{-2}}$ :

| Trajectoire | $v_h$ | $t_L = L/v_h$ | $h = gL^2/(8v_h^2)$ |
|---|---|---|---|
| Balle de volley | $5\ \mathrm{m\,s^{-1}}$ | $2\ \mathrm s$ | $5\ \mathrm m$ |
| Balle de fusil | $500\ \mathrm{m\,s^{-1}}$ | $2\times10^{-2}\ \mathrm s$ | $5\times10^{-4}\ \mathrm m$ |

### Q18

> [!INDICATION]
> Exprimez $\mathcal R = L^2/(8h)$ à l'aide de Q16 : il ne reste que $v_h$ et $g$.

#### Solution

D'après Q16 :

$$\mathcal R = \frac{L^2}{8h}$$

$$\boxed{\mathcal R = \frac{v_h^2}{g}}$$

| Trajectoire | $\mathcal R$ |
|---|---|
| Balle de volley | $2{,}5\ \mathrm m$ |
| Balle de fusil | $2{,}5\times10^4\ \mathrm m$ |

Les rayons de courbure diffèrent d'un facteur $10^4$ : dans l'espace, deux trajectoires de chute libre dans le même champ de pesanteur sont géométriquement très différentes. **Leur courbure dépend de la vitesse au sommet, pas seulement du champ** : elles ne sont pas semblables. Pour une parabole, $v_h^2/g$ est exactement le rayon de courbure au sommet, où l'accélération normale vaut $g$ : la formule admise y est exacte.

> [!METHODE]
> Le résultat $\mathcal R = v_h^2/g$ se retrouve sans calcul par l'accélération normale au sommet : $v_h^2/\mathcal R = g$. Croiser deux méthodes est le meilleur contrôle d'un résultat simple.

### Q19

> [!INDICATION]
> $x$ et $ct$ sont tous deux proportionnels au temps : dans quel plan se trouve la trajectoire ? Quel angle fait-il avec le plan $(ct, y)$ ?

> [!INDICATION]
> Dans ce plan, la « base » de l'arc est la longueur parcourue selon l'abscisse $s = \sqrt{x^2 + c^2t^2}$ pendant la durée du vol, alors que la hauteur ne change pas. Appliquez la même formule qu'en Q18.

#### Solution

On prend $\dot x_0 = v_h$. Dans l'espace $(x, y, ct)$, la trajectoire est l'ensemble des points $(v_ht,\ y(t),\ ct)$ pour $0\le t\le t_L$.

Comme $x$ et $ct$ sont tous deux proportionnels au temps, elle est contenue dans le plan vertical qui contient la droite horizontale $x = (v_h/c)\,ct$.

Ce plan fait avec le plan $(ct, y)$ l'angle $\arctan(v_h/c)$. Cet angle vaut $1{,}7\times10^{-8}$ rad pour la balle de volley et $1{,}7\times10^{-6}$ rad pour la balle de fusil.

Dans ce plan, on repère le point par sa hauteur $y$ et par l'abscisse $s = \sqrt{x^2 + c^2t^2}$, qui croît uniformément : $s = t\sqrt{c^2 + v_h^2}$. La trajectoire y est une parabole de même hauteur $h$ et de base $L' = t_L\sqrt{c^2+v_h^2}\simeq c\,t_L$.

Tracé : dans le diagramme, $y$ est porté verticalement, $x$ et $ct$ horizontalement. Les deux trajectoires partent de l'origine et restent dans des plans verticaux presque confondus avec le plan $(ct, y)$. Ce sont deux arcs de parabole extrêmement aplatis.

- Balle de volley : l'arc s'étend jusqu'à $ct = 6\times10^8$ m et culmine à $5$ m, à mi-parcours.
- Balle de fusil : l'arc s'arrête à $ct = 6\times10^6$ m et culmine à $0{,}5$ mm.

Dans son plan, chaque arc a pour équation $y = h - g\,(s-s_h)^2/\left(2(c^2+v_h^2)\right)$, où $s_h$ repère le sommet. À $v_h^2/c^2$ près, les deux arcs sont donc deux morceaux de la même parabole, à une translation près : l'arc de la balle de fusil se superpose à la partie centrale de celui de la balle de volley.

Rayon de courbure dans le plan de la trajectoire, avec $h = g\,t_L^2/8$ (Q16) :

$$\begin{aligned}
\mathcal R' &= \frac{L'^2}{8h}\\
&= \frac{(c^2+v_h^2)\,t_L^2}{8h}\\
&= \frac{c^2+v_h^2}{g}
\end{aligned}$$

$$\boxed{\mathcal R' \simeq \frac{c^2}{g}}$$

| Trajectoire | base $L'$ | hauteur $h$ | $\mathcal R' = L'^2/(8h)$ |
|---|---|---|---|
| Balle de volley | $6\times10^8\ \mathrm m$ | $5\ \mathrm m$ | $9\times10^{15}\ \mathrm m$ |
| Balle de fusil | $6\times10^6\ \mathrm m$ | $5\times10^{-4}\ \mathrm m$ | $9\times10^{15}\ \mathrm m$ |

Les deux rayons sont égaux à $v_h^2/c^2\approx3\times10^{-12}$ près, et valent environ une année-lumière. **Dans l'espace-temps, toutes les trajectoires de chute libre dans un même champ ont la même courbure, fixée par le seul champ $g$** : elles sont semblables, contrairement à leurs projections spatiales.

> [!METHODE]
> Le même raisonnement qu'en Q18 s'applique avec la « vitesse » $\sqrt{c^2+v_h^2}$ le long de $s$. L'accélération normale reste $g$, donc le rayon de courbure vaut $(c^2+v_h^2)/g$. La vitesse de l'objet ne compte presque plus devant $c$.

> [!PIEGE]
> Garder la base $L$ au lieu de $c\,t_L$ redonne le résultat spatial de Q18. L'axe $ct$ étire la trajectoire d'un facteur $c/v_h$, énorme, alors que la hauteur reste la même.

## I.5 — Effondrement d'une boule homogène

**Rappels de cours.** Pour une équation $\ddot x = F(x)$, multiplier par $\dot x$ donne une intégrale première (conservation de l'énergie) ; on sépare ensuite les variables pour obtenir la durée d'un mouvement. Dans un référentiel en translation, la force d'inertie d'entraînement est uniforme : elle se retranche de la force de gravitation de chaque grain.

### Q20

> [!INDICATION]
> Le référentiel du grain situé en $\vec r$ est en translation par rapport au référentiel galiléen : avec quelle accélération ? Quelle force d'inertie subit alors un grain voisin ?

> [!INDICATION]
> Utilisez le champ intérieur de Q5, linéaire en $\vec r$.

#### Solution

Le grain A situé en $\vec r$ n'est soumis qu'à la gravitation : son accélération dans le référentiel galiléen vaut $\vec K(\vec r)$. Son référentiel, en translation par rapport au référentiel galiléen, n'est pas galiléen. Considérons un grain de masse $m$ situé en $\vec r + \delta\vec r$. Il y subit sa force de gravitation $m\vec K(\vec r+\delta\vec r)$ et la force d'inertie d'entraînement $-m\vec K(\vec r)$, la force de Coriolis étant nulle.

À l'instant initial, la boule est homogène et les deux grains sont intérieurs. D'après Q5, $\vec K(\vec r) = -\frac{4\pi G\rho_0}{3}\,\vec r$, d'où

$$\begin{aligned}
\vec F &= m\,\vec K(\vec r+\delta\vec r) - m\,\vec K(\vec r)\\
&= \boxed{-\frac{4\pi G\rho_0}{3}\,m\,\delta\vec r}
\end{aligned}$$

C'est une force de rappel linéaire, dirigée vers le grain A (force de marée), qui ne dépend pas de la position $\vec r$ de A dans la boule.

### Q21

> [!INDICATION]
> La force obtenue en Q20 dépend-elle de la position du grain de référence ? Que voit alors chaque grain autour de lui ?

> [!INDICATION]
> Si toutes les accélérations relatives sont proportionnelles aux positions relatives, avec des vitesses initiales nulles, quelle transformation géométrique subit l'ensemble des grains ?

#### Solution

Non. Dans le référentiel de n'importe quel grain intérieur, la force subie par ses voisins ne dépend que de leur position relative $\delta\vec r$, et non de $\vec r$ (Q20). Chaque grain voit autour de lui une attraction centrale dirigée vers lui-même, exactement comme s'il était au centre de la boule. Aucune expérience locale ne révèle la direction du centre ; seul le bord de la boule, qui n'est pas local, la trahirait.

Conservation de l'homogénéité : à l'instant initial, tous les grains sont au repos et toutes les vitesses relatives sont nulles. Tant que la densité $\rho(t)$ reste uniforme, la boule reste sphérique, son champ intérieur reste $-\frac{4\pi G\rho(t)}{3}\,\vec r$ (Q5), et l'accélération relative de deux grains vaut $-\frac{4\pi G\rho(t)}{3}\,\delta\vec r$ pour toute paire.

Tous les vecteurs $\delta\vec r$ évoluent donc par une même homothétie, $\delta\vec r(t) = x(t)\,\delta\vec r_0$, de rapport $x(t)$ commun à toutes les paires. Une homothétie multiplie tous les volumes par $x^3$ sans changer les masses : la densité $\rho_0/x^3$ reste uniforme, ce qui est cohérent avec l'hypothèse de départ. **Une boule homogène initialement au repos reste homogène pendant son effondrement.**

> [!METHODE]
> L'argument est auto-cohérent : on suppose l'homogénéité à un instant, on en déduit un mouvement homothétique, qui la conserve à l'instant suivant. Le même raisonnement fonde la cosmologie de la partie III : un Univers homogène et isotrope évolue par un facteur d'échelle unique $a(t)$.

### Q22

> [!INDICATION]
> D'après Q21, la relation de Q20 reste vraie à chaque instant, avec la densité du moment à la place de $\rho_0$.

> [!INDICATION]
> Pour éliminer $\rho(t)$, écrivez que la masse contenue dans la sphère de rayon $\delta r$ centrée sur le grain de référence se conserve.

#### Solution

D'après Q21, l'accélération relative d'un grain vaut $-\frac{4\pi G\rho(t)}{3}\,\delta\vec r$. Le mouvement étant une homothétie, la sphère de rayon $\delta r$ centrée sur le grain de référence contient toujours les mêmes grains, et sa masse se conserve :

$$\rho(t)\,\delta r^3 = \rho_0\,\delta r_0^3$$

D'où l'équation d'évolution, qui ne fait intervenir que $G$, $\rho_0$ et $\delta\vec r_0$ :

$$\boxed{\frac{\mathrm d^2\delta\vec r}{\mathrm dt^2} = -\frac{4\pi G\rho_0}{3}\,\frac{\delta r_0^3}{\delta r^3}\,\delta\vec r}$$

C'est le mouvement d'un point attiré par la masse $\frac43\pi\rho_0\,\delta r_0^3$ placée à l'origine. La vitesse relative initiale étant nulle et la force centrale, $\delta\vec r$ reste colinéaire à $\delta\vec r_0$. On écrit donc $\delta\vec r = x(t)\,\delta\vec r_0$, avec $x = \delta r/\delta r_0$. En reportant :

$$\boxed{\ddot x = -\frac{4\pi G\rho_0}{3}\,\frac{1}{x^2}}$$

avec les conditions initiales $x(0) = 1$ et $\dot x(0) = 0$.

> [!PIEGE]
> Garder $\rho_0$ constant dans la force donnerait un oscillateur harmonique ($\ddot x = -\frac{4\pi G\rho_0}{3}x$), valable seulement à l'instant initial. La densité augmente pendant l'effondrement, et la force croît en $1/x^2$.

### Q23

> [!INDICATION]
> Multipliez l'équation par $\dot x$ et reconnaissez deux dérivées par rapport au temps.

#### Solution

On multiplie l'équation de Q22 par $\dot x$ :

$$\begin{aligned}
\frac{\mathrm d}{\mathrm dt}\left(\frac12\dot x^2\right) &= -\frac{4\pi G\rho_0}{3}\,\frac{\dot x}{x^2}\\
&= \frac{\mathrm d}{\mathrm dt}\left(\frac{4\pi G\rho_0}{3}\,\frac1x\right)
\end{aligned}$$

La quantité $\frac12\dot x^2 - \frac{4\pi G\rho_0}{3x}$ est donc constante. À l'instant initial, $x = 1$ et $\dot x = 0$ : elle vaut $-4\pi G\rho_0/3$. D'où

$$\boxed{\frac12\dot x^2 = \frac{4\pi G\rho_0}{3}\left(\frac1x - 1\right)}$$

C'est la conservation de l'énergie mécanique d'un grain dans le champ de la masse qu'il entoure.

> [!METHODE]
> Pour toute équation du type $\ddot x = F(x)$, la multiplication par $\dot x$ donne l'intégrale première $\frac12\dot x^2 - \int F(x)\,\mathrm dx = \text{cte}$, c'est-à-dire la conservation de l'énergie. Les conditions initiales fixent la constante.

### Q24

> [!INDICATION]
> Que vaut la densité lorsque $x$ tend vers zéro ? Quelles hypothèses du modèle deviennent alors intenables ?

#### Solution

$\delta\vec r = \vec 0$ pour tous les grains correspond à $x = 0$ : toutes les distances entre grains s'annulent au même instant, toute la masse se retrouve en un point et la densité $\rho_0/x^3$ diverge. C'est l'effondrement complet de la boule en un point, à densité infinie.

On ne s'attend pas à l'observer. Le modèle suppose une boule parfaitement homogène et sphérique, sans rotation, sans pression ni collision. Dans un nuage réel, le moment cinétique, l'agitation des particules, les collisions (qui chauffent la matière) et la croissance des moindres inhomogénéités arrêtent ou fragmentent l'effondrement avant ce point : formation d'étoiles en équilibre, ou relaxation d'un amas. Aux densités extrêmes, la gravitation newtonienne cesse d'ailleurs d'être valable.

### Q25

> [!INDICATION]
> Choisissez le signe de $\dot x$ pendant l'effondrement, puis séparez les variables.

> [!INDICATION]
> L'intégrale obtenue est celle du formulaire (3).

#### Solution

Le système part du repos avec $\ddot x<0$ : pendant l'effondrement, $\dot x<0$, et l'équation (5) donne

$$\frac{\mathrm dx}{\mathrm dt} = -\sqrt{\frac{8\pi G\rho_0}{3}}\,\sqrt{\frac1x - 1}$$

On sépare les variables et on intègre de $x = 1$ à $x = 0$ avec l'intégrale (3) :

$$\begin{aligned}
\Delta t &= \sqrt{\frac{3}{8\pi G\rho_0}}\int_0^1\frac{\mathrm dx}{\sqrt{\frac1x - 1}}\\
&= \frac{\pi}{2}\,\sqrt{\frac{3}{8\pi G\rho_0}}
\end{aligned}$$

$$\boxed{\Delta t = \sqrt{\frac{3\pi}{32\,G\rho_0}}}$$

- $\Delta t$ ne dépend que de la densité initiale, en $(G\rho_0)^{-1/2}$ : plus la boule est dense, plus l'effondrement est rapide.
- Il ne dépend du rayon $R$ et de la masse totale qu'à travers la densité, et il ne dépend pas de la position initiale du grain : tous les grains arrivent au centre au même instant, ce qui est cohérent avec la conservation de l'homogénéité (Q21).
- Il ne dépend pas de la masse $m$ des grains, qui s'élimine parce que masse inerte et masse grave sont égales : c'est une autre manifestation du principe d'équivalence.

Ordre de grandeur : pour la masse volumique moyenne du Soleil, $3M_\odot/(4\pi R_\odot^3)\approx1{,}4\times10^3\ \mathrm{kg\,m^{-3}}$, on trouve $\Delta t\approx2\times10^3\ \mathrm s$, environ une demi-heure.

> [!METHODE]
> Contrôle par la troisième loi de Kepler : un grain de la surface décrit une ellipse dégénérée (un segment) de demi-grand axe $R/2$ autour de la masse $M$. La durée de chute vaut une demi-période, $\pi\sqrt{(R/2)^3/(GM)}$, ce qui redonne $\sqrt{3\pi/(32G\rho_0)}$.

> [!PIEGE]
> Prendre la racine positive pour $\dot x$ conduit à un temps négatif. Le signe se fixe par la physique (la boule se contracte), pas par le calcul.

## Partie II — Galaxies et matière noire

Cette partie applique la mécanique newtonienne à la rotation d'une galaxie. On compare la vitesse de rotation prévue par la seule matière visible à celle qu'on observe, puis on teste un modèle de halo de matière noire et une mesure locale de la densité.

**Rappels utiles.** Une masse solaire vaut $M_\odot = 2\times10^{30}\ \mathrm{kg}$ ; un parsec vaut environ $3\times10^{16}\ \mathrm m$ (Q26), donc $1\ M_\odot\,\mathrm{pc^{-3}}\approx7\times10^{-20}\ \mathrm{kg\,m^{-3}}$. Les graphes du formulaire servent de table : $e^{-5}\approx7\times10^{-3}$, $\ln 11\approx2{,}4$.

## II.1 — Généralités

### Q26

> [!INDICATION]
> Pour un petit angle, la distance vaut la longueur vue divisée par l'angle exprimé en radians.

#### Solution

Un segment de longueur $D_{T-S}$ vu sous un angle $\theta\ll1$ est à la distance $D_{T-S}/\tan\theta \simeq D_{T-S}/\theta$. Une seconde d'arc vaut

$$\theta = \frac{1}{3600}\times\frac{\pi}{180}\ \mathrm{rad}$$

soit $\theta\approx4{,}8\times10^{-6}\ \mathrm{rad}$. Ainsi :

$$\begin{aligned}
1\ \mathrm{pc} &= \frac{180\times3600}{\pi}\,D_{T-S}\\
&\approx 2{,}1\times10^5\times1{,}5\times10^{11}\ \mathrm m
\end{aligned}$$

$$\boxed{1\ \mathrm{pc}\approx3\times10^{16}\ \mathrm m}$$

> [!PIEGE]
> Diviser par l'angle en degrés ou en secondes donne un résultat faux de plusieurs ordres de grandeur. Seul le radian permet d'écrire $\tan\theta\simeq\theta$.

### Q27

> [!INDICATION]
> Puissance d'une étoile : loi de Stefan multipliée par la surface du Soleil. Multipliez ensuite par le nombre d'étoiles.

#### Solution

Chaque étoile est assimilée au Soleil, corps noir de rayon $R_\odot$ et de température de surface $T_{\text{surf}}$. Sa puissance rayonnée vaut

$$L_\odot = 4\pi R_\odot^2\,\sigma T_{\text{surf}}^4$$

Avec $T_{\text{surf}}^4\approx1{,}1\times10^{15}\ \mathrm{K^4}$ et $4\pi R_\odot^2\approx6{,}2\times10^{18}\ \mathrm{m^2}$, on obtient $L_\odot\approx4\times10^{26}\ \mathrm W$. Pour $N = 2$ à $4\times10^{11}$ étoiles :

$$P \simeq N\,L_\odot$$

$$\boxed{P\sim10^{38}\ \mathrm W}$$

> [!METHODE]
> Sans calculatrice, élever au carré deux fois : $5{,}75^2\approx33$, puis $33^2\approx1{,}1\times10^3$. Le nombre d'étoiles n'est connu qu'à un facteur deux près : seul l'ordre de grandeur a un sens.

## II.2 — Équation d'équilibre radial

**Rappels de cours.** En coordonnées cylindriques, l'accélération s'écrit

$$\vec a = (\ddot r - r\dot\theta^2)\,\vec e_r + (2\dot r\dot\theta + r\ddot\theta)\,\vec e_\theta + \ddot z\,\vec e_z$$

Pour un mouvement circulaire uniforme, il ne reste que le terme centripète $-r\dot\theta^2\,\vec e_r$.

### Q28

> [!INDICATION]
> Sur un cercle d'axe $(Oz)$, quelles coordonnées restent constantes ? Qu'imposent la stationnarité et l'axisymétrie à la vitesse angulaire ?

#### Solution

Une étoile qui suit le mouvement d'ensemble décrit un cercle d'axe $(Oz)$ dans un plan horizontal. Son rayon $r$ et sa cote $z$ restent constants. Seul l'angle $\theta$ varie, et la vitesse vaut $r\dot\theta\,\vec e_\theta$.

Le mouvement d'ensemble est stationnaire (rien ne dépend de $t$), axisymétrique (rien ne dépend de $\theta$) et, par hypothèse, indépendant de $z$. La vitesse angulaire est donc constante le long de chaque cercle (mouvement circulaire uniforme) et ne dépend que du rayon. **La seule fonction $\dot\theta(r)$ donne la vitesse $r\dot\theta(r)\,\vec e_\theta$ en tout point, donc tout le mouvement d'ensemble.**

### Q29

> [!INDICATION]
> Écrivez l'accélération en coordonnées cylindriques avec $r$ et $z$ constants, puis projetez la deuxième loi de Newton sur la base locale.

#### Solution

En coordonnées cylindriques, avec $\dot r = 0$, $\dot z = 0$ et $\ddot\theta = 0$, l'accélération du mouvement circulaire uniforme est

$$\vec a = -r\dot\theta^2\,\vec e_r$$

soit $\vec a = -(v_\theta^2/r)\,\vec e_r$ avec $v_\theta = r\dot\theta$. Dans le référentiel galactique, supposé galiléen, la deuxième loi de Newton pour une étoile soumise à la seule gravitation s'écrit $m\vec a = m\vec K$. Ses projections :

- sur $\vec e_\theta$ : $K_\theta = 0$, ce qu'assure l'axisymétrie ;
- sur $\vec e_z$ : $K_z = 0$, ce qu'assure la symétrie par rapport au plan galactique dans ce plan ; le mouvement vertical est étudié à part (partie 5) ;
- sur $\vec e_r$ : la seule équation qui contraint le mouvement,

$$\boxed{-\frac{v_\theta^2(r)}{r} = K_r(r)}$$

La dynamique dans le plan $(r,\theta)$ est donc entièrement donnée par l'équation d'équilibre radial (6).

> [!PIEGE]
> Le signe moins est essentiel : $K_r<0$ (champ dirigé vers le centre) et $v_\theta^2>0$. Le membre de gauche de (6) est l'accélération centripète : sans ce signe, Q30 donnerait un carré de vitesse négatif.

## II.3 — Distribution de matière visible dans la Voie lactée

**Rappels de cours.** En symétrie sphérique, le théorème de Gauss donne $K_r = -GM_{\text{int}}(r)/r^2$. Deux intégrales servent dans cette sous-partie : $\int_{-\infty}^{+\infty}e^{-|z|/z_d}\,\mathrm dz = 2z_d$ et $\int_0^{\infty}r\,e^{-r/R_d}\,\mathrm dr = R_d^2$.

### Q30

> [!INDICATION]
> Appliquez le théorème de Gauss gravitationnel sur une sphère de rayon $r$, puis reportez dans (6).

#### Solution

En symétrie sphérique, le champ est radial et ne dépend que de $r$. Le théorème de Gauss sur la sphère de rayon $r$ donne $4\pi r^2K_r = -4\pi G\,M_{\text{int}}(r)$. L'équation (6) devient :

$$\frac{v_\theta^2}{r} = \frac{G\,M_{\text{int}}(r)}{r^2}$$

$$\boxed{v_\theta(r) = \sqrt{\frac{G\,M_{\text{int}}(r)}{r}}}$$

### Q31

> [!INDICATION]
> Deux expressions de la masse intérieure, selon que $r$ est inférieur ou supérieur à $R$. Pour le tracé, repérez le maximum et le comportement à grande distance.

#### Solution

La masse intérieure vaut $\frac43\pi\rho_0r^3$ si $r\le R$. Elle vaut $\frac43\pi\rho_0R^3$ si $r\ge R$.

À l'intérieur ($r\le R$) :

$$\boxed{v_\theta(r) = r\,\sqrt{\frac{4\pi G\rho_0}{3}}}$$

À l'extérieur ($r\ge R$) :

$$\boxed{v_\theta(r) = \sqrt{\frac{4\pi G\rho_0R^3}{3\,r}}}$$

La courbe croît linéairement depuis l'origine : c'est une rotation d'ensemble rigide, de vitesse angulaire uniforme $\sqrt{4\pi G\rho_0/3}$. Elle atteint son maximum $v_{\max} = R\sqrt{4\pi G\rho_0/3}$ en $r = R$, avec une rupture de pente, puis décroît comme $v_{\max}\sqrt{R/r}$ (décroissance képlérienne).

| $r/R$ | $0$ | $0{,}5$ | $1$ | $2$ | $4$ |
|---|---|---|---|---|---|
| $v_\theta/v_{\max}$ | $0$ | $0{,}5$ | $1$ | $0{,}71$ | $0{,}5$ |

> [!METHODE]
> Deux comportements à reconnaître sur une courbe de rotation : la croissance linéaire d'une rotation rigide, quand la masse intérieure croît comme $r^3$, et la décroissance en $r^{-1/2}$, quand toute la masse est intérieure. Une vitesse constante, elle, signale une masse intérieure proportionnelle à $r$.

### Q32

> [!INDICATION]
> Lisez dans (7) les longueurs caractéristiques : rayon de cœur et rayon de coupure du bulbe, épaisseur et longueur radiale du disque.

#### Solution

Le bulbe est une boule centrale. Sa densité varie peu à l'intérieur du rayon de cœur $R_b = 75\ \mathrm{pc}$, décroît ensuite en $\tilde r^{-2}$, puis s'annule rapidement au-delà du rayon de coupure $R_{\text{cut}} = 2\ \mathrm{kpc}$.

Le disque est une galette très mince : sa densité décroît exponentiellement avec la hauteur $|z|$ (échelle $z_d = 300\ \mathrm{pc}$) et avec le rayon (échelle $R_d = 3\ \mathrm{kpc}$). Il s'étend jusqu'à environ $5R_d$, soit $15$ à $20\ \mathrm{kpc}$.

Vue par la tranche (échelles indicatives) :

```text
                                z
                                ^
                            .-"""""-.      bulbe : coeur Rb = 75 pc,
                          /           \    coupure Rcut = 2 kpc
   ======================(      O      )=====================> r
                          \           /
                            '-.....-'
                                |<--- rayon 15 à 20 kpc --->|
   disque : épaisseur 2 zd = 600 pc, longueur d'échelle Rd = 3 kpc
```

> [!METHODE]
> Un schéma utile fait apparaître les rapports d'échelle : épaisseur du disque environ trente fois plus petite que son rayon, bulbe d'environ 2 kpc au centre. Indiquer les longueurs caractéristiques sur le dessin vaut mieux qu'un dessin soigné sans cotes.

### Q33

> [!INDICATION]
> L'élément de volume en coordonnées cylindriques, après intégration sur $\theta$, vaut $2\pi r\,\mathrm dr\,\mathrm dz$. Les deux intégrales se séparent.

> [!INDICATION]
> Attention à la valeur absolue : l'intégrale sur $z$ porte sur toute la droite réelle.

#### Solution

On intègre la densité du disque en coordonnées cylindriques, avec $\int_{-\infty}^{+\infty}e^{-|z|/z_d}\,\mathrm dz = 2z_d$ :

$$\begin{aligned}
M_d &= \int_0^{\infty}2\pi r\,\mathrm dr\int_{-\infty}^{+\infty}\frac{\Sigma_{d,0}}{2z_d}\,e^{-|z|/z_d}\,e^{-r/R_d}\,\mathrm dz\\
&= 2\pi\,\Sigma_{d,0}\int_0^{\infty}r\,e^{-r/R_d}\,\mathrm dr
\end{aligned}$$

L'intégrale vaut $R_d^2$ (intégration par parties) :

$$\boxed{M_d = 2\pi\,\Sigma_{d,0}\,R_d^2}$$

$$\begin{aligned}
M_d &= 2\pi\times750\times(3\times10^3)^2\ M_\odot\\
&\approx 4\times10^{10}\ M_\odot
\end{aligned}$$

> [!METHODE]
> $\Sigma_{d,0}\,e^{-r/R_d}$ est la densité surfacique du disque : la normalisation $\Sigma_{d,0}/(2z_d)$ de (7) est choisie pour que l'intégrale sur $z$ la redonne. Repérer ce genre de normalisation évite un calcul.

> [!PIEGE]
> En gardant $R_d$ en parsecs et $\Sigma_{d,0}$ en $M_\odot\,\mathrm{pc^{-2}}$, la masse sort directement en masses solaires. Convertir en mètres d'un côté seulement est la source d'erreur la plus fréquente.

### Q34

> [!INDICATION]
> Calculez la fraction de la masse du disque contenue dans un rayon $r$ en arrêtant l'intégrale de Q33 à $r$, puis lisez $e^{-5}$ sur le graphe du formulaire.

> [!INDICATION]
> Au-delà de $R_{\text{vis}}$, la masse intérieure ne varie presque plus : appliquez Q30.

#### Solution

Le bulbe est coupé au-delà de $R_{\text{cut}} = 2\ \mathrm{kpc}$. Pour le disque, la masse contenue à l'intérieur du rayon $r$ vaut, d'après le calcul de Q33 :

$$\frac{M_d(r)}{M_d} = 1 - \left(1+\frac{r}{R_d}\right)e^{-r/R_d}$$

Pour $r = 5R_d = 15\ \mathrm{kpc}$, avec $e^{-5}\approx7\times10^{-3}$ (graphe du formulaire), on obtient $1 - 6e^{-5} \approx 0{,}96$. On retient

$$\boxed{R_{\text{vis}}\approx15\ \mathrm{kpc}}$$

(environ $5R_d$, un peu moins que le rayon de $20\ \mathrm{kpc}$ de la Galaxie).

Au-delà, la masse intérieure ne croît presque plus : $M_{\text{int}}\simeq M_{\text{vis}}$, et le champ lointain est celui d'une masse ponctuelle. D'après Q30 :

$$\boxed{v_\theta(r)\simeq\sqrt{\frac{G\,M_{\text{vis}}}{r}}}$$

La vitesse décroît en $r^{-1/2}$ (décroissance képlérienne). Le préfacteur $\sqrt{GM_{\text{vis}}}$ fait intervenir la **masse visible totale** de la Galaxie, bulbe et disque : la relation $v_\theta^2\,r = GM_{\text{vis}}$ est la troisième loi de Kepler, et la mesure du préfacteur donne cette masse. Avec $M_{\text{vis}}\gtrsim M_d\approx4\times10^{10}\ M_\odot$, on attend environ $100\ \mathrm{km\,s^{-1}}$ à $20\ \mathrm{kpc}$, en décroissance.

### Q35

> [!INDICATION]
> Relevez sur la figure 2 la vitesse vers 15 kpc et au rayon maximal mesuré, et comparez au facteur que prévoit une décroissance en $r^{-1/2}$.

#### Solution

Lecture de la figure 2 :

- NGC 3198 : la vitesse croît jusqu'à environ 150 km/s vers 7 kpc, passe par un léger maximum (environ 160 km/s vers 13 kpc), puis reste voisine de 150 km/s jusqu'à 38 kpc ;
- NGC 2403 : la vitesse atteint environ 120 km/s vers 5 kpc, puis reste entre 125 et 135 km/s jusqu'à 18 kpc.

La montée centrale est compatible avec le modèle, tant que la masse intérieure croît vite (Q31). Le plateau ne l'est pas. Pour des galaxies semblables à la nôtre, presque toute la matière visible est contenue dans une quinzaine de kiloparsecs, et la vitesse devrait ensuite décroître en $r^{-1/2}$ (Q34). Entre 15 et 38 kpc, celle de NGC 3198 devrait être divisée par $\sqrt{38/15}\approx1{,}6$ ; elle reste voisine de 150 km/s.

**Les courbes observées ne sont pas compatibles avec une masse réduite à la matière visible.** Une vitesse constante impose, d'après Q30, $M_{\text{int}}(r) = v_\theta^2\,r/G$ : la masse intérieure croît proportionnellement à $r$ bien au-delà du disque lumineux.

> [!METHODE]
> Pour juger une compatibilité, chiffrer l'écart : une vitesse divisée par $1{,}6$ attendue entre 15 et 38 kpc, aucune baisse observée. Une comparaison quantitative, même grossière, vaut mieux qu'un « les courbes ne se ressemblent pas ».

## II.4 — Halo de matière noire

**Rappels de cours.** En symétrie sphérique, $\mathrm dM_{\text{int}}/\mathrm dr = 4\pi r^2\rho(r)$. Une masse finie exige que $r^3\rho(r)$ tende vers zéro à l'infini ; une densité qui diverge en $0$ reste admissible tant que $r^2\rho(r)$ est intégrable.

### Q36

> [!INDICATION]
> Pour obtenir une vitesse constante, comment doit varier la masse intérieure avec $r$ ? Déduisez-en la variation de la densité.

#### Solution

Un halo de matière invisible ajoute une masse qui continue de croître avec $r$ au-delà du disque visible. Pour un plateau $v_\theta = v_\infty$, Q30 donne $M_{\text{int}}(r) = v_\infty^2\,r/G$. En symétrie sphérique, $\mathrm dM_{\text{int}}/\mathrm dr = 4\pi r^2\rho$, d'où

$$\rho(r) = \frac{v_\infty^2}{4\pi G\,r^2}$$

Cette matière est dite **noire** parce qu'elle n'émet, n'absorbe ni ne diffuse de rayonnement électromagnétique de façon détectable, à aucune longueur d'onde : on ne la détecte que par ses effets gravitationnels, ici la vitesse de rotation des étoiles et du gaz.

Répartition : un halo à peu près sphérique, qui englobe le disque et s'étend bien au-delà de lui (plusieurs dizaines de kiloparsecs), de densité décroissant à peu près en $1/r^2$. Il domine la masse aux grands rayons ; la matière visible domine dans les régions centrales, où la courbe monte.

> [!METHODE]
> Ordre de grandeur pour NGC 3198 : $v_\theta^2\,r/G$ avec 150 km/s et 38 kpc donne environ $2\times10^{11}\ M_\odot$ à l'intérieur de ce rayon. C'est plusieurs fois la masse du disque d'une galaxie comparable à la nôtre (Q33).

### Q37

> [!INDICATION]
> Donnez un équivalent de $\rho_h$ dans chacune des deux limites.

> [!INDICATION]
> Le critère physique porte sur la masse contenue, plus que sur la densité elle-même : la masse est-elle finie près du centre ? à grande distance ?

#### Solution

Quand $\tilde r\to0$, $\rho_h\simeq\rho_{h,0}R_h/\tilde r$ diverge. Une densité infinie n'est pas physique au sens strict, mais la divergence est intégrable. La masse contenue dans la boule de rayon $\tilde r$ se comporte comme $2\pi\rho_{h,0}R_h\,\tilde r^2$, qui tend vers zéro, et le champ $GM_{\text{int}}/\tilde r^2$ reste borné. Le modèle est acceptable comme description effective, hors d'une petite région centrale où d'autres effets interviennent (bulbe, physique de la matière noire elle-même).

Quand $\tilde r\to\infty$, $\rho_h\simeq\rho_{h,0}R_h^3/\tilde r^3$. Une coquille de rayon $\tilde r$ et d'épaisseur $\mathrm d\tilde r$ contient la masse

$$\mathrm dM = 4\pi\tilde r^2\rho_h\,\mathrm d\tilde r$$

soit $\mathrm dM\simeq4\pi\rho_{h,0}R_h^3\,\mathrm d\tilde r/\tilde r$ : **la masse totale diverge logarithmiquement**. Ce comportement n'est pas physique ; il faut tronquer le halo à grande distance (Q39).

> [!PIEGE]
> Conclure que le modèle est « non physique en 0 parce que la densité diverge » sans regarder la masse : la divergence en $1/\tilde r$ est bénigne, c'est la décroissance trop lente en $1/\tilde r^3$ qui pose problème. L'énoncé le confirme en Q39.

### Q38

> [!INDICATION]
> Calculez la masse intérieure avec la variable $u = s/R_h$, en décomposant $u/(1+u)^2$ en éléments simples.

> [!INDICATION]
> Divisez par $r$ pour obtenir $v_\theta^2$ et reconnaissez la fonction $f$ de la figure 3.

> [!INDICATION]
> Pour estimer $R_h$, associez une abscisse remarquable de $f$ (son maximum) à l'abscisse correspondante de la courbe observée.

#### Solution

Le halo étant sphérique, Q30 s'applique. On calcule la masse intérieure avec $u = s/R_h$ et $x = \tilde r/R_h$, en décomposant $u/(1+u)^2 = 1/(1+u) - 1/(1+u)^2$ :

$$\begin{aligned}
M_{\text{int}}(\tilde r) &= \int_0^{\tilde r}\frac{4\pi s^2\,\rho_{h,0}\,\mathrm ds}{\frac{s}{R_h}\left(1+\frac{s}{R_h}\right)^2}\\
&= 4\pi\rho_{h,0}R_h^3\int_0^x\left(\frac{1}{1+u} - \frac{1}{(1+u)^2}\right)\mathrm du\\
&= 4\pi\rho_{h,0}R_h^3\left(\ln(1+x) - \frac{x}{1+x}\right)
\end{aligned}$$

Dans le plan galactique, $\tilde r = r$ et $v_\theta^2 = GM_{\text{int}}/r$. En divisant par $r = xR_h$ :

$$\boxed{v_\theta(r) = \sqrt{4\pi G\rho_{h,0}}\;R_h\,f\!\left(\frac{r}{R_h}\right)}$$

La figure 3 montre que $f$ croît rapidement depuis zéro et atteint un maximum d'environ 0,47 pour $x\approx2{,}2$. Elle décroît ensuite très lentement : $f(5)\approx0{,}44$, à 6 % du maximum. La vitesse de rotation monte vite puis reste presque constante sur un large domaine de rayons, de l'ordre de $R_h$ à plusieurs $R_h$. **C'est l'allure des courbes de la figure 2.**

Pour NGC 3198, la vitesse est maximale vers 13 kpc. En identifiant ce maximum à celui de $f$ :

$$R_h\approx\frac{13\ \mathrm{kpc}}{2{,}2}$$

$$\boxed{R_h\approx6\ \mathrm{kpc}}$$

Le plateau observé s'étend jusqu'à 38 kpc, soit environ $6R_h$. Il est cohérent avec la lente décroissance de $f$, qui perd moins de 10 % entre son maximum et $x = 6$. La lecture est approchée : seul l'ordre de grandeur, quelques kiloparsecs, est significatif.

> [!METHODE]
> Le profil NFW décroît en $\tilde r^{-1}$ au centre et en $\tilde r^{-3}$ loin du centre. Entre les deux, autour de $R_h$, il passe par une pente voisine de $-2$ : c'est ce régime intermédiaire, proche du halo en $1/r^2$ de Q36, qui produit le plateau.

> [!PIEGE]
> Identifier $R_h$ au rayon où la courbe « commence à être plate » donne une valeur qui dépend du seuil retenu, de 5 à 10 kpc ici. Une abscisse bien définie de $f$, comme son maximum, rend l'identification reproductible.

### Q39

> [!INDICATION]
> Reprenez la masse intérieure de Q38 avec $x = \beta$. Gardez $R_h$ en parsecs : la masse sort en masses solaires.

#### Solution

La masse du halo tronqué s'obtient en prenant $x = \beta$ dans l'expression de Q38 :

$$M_h = 4\pi\rho_{h,0}R_h^3\left(\ln(1+\beta) - \frac{\beta}{1+\beta}\right)$$

Avec $\ln 11\approx2{,}4$ (graphe du formulaire), le facteur entre parenthèses vaut environ $1{,}5$. Avec $R_h = 1{,}8\times10^4\ \mathrm{pc}$, on a $R_h^3\approx5{,}8\times10^{12}\ \mathrm{pc^3}$, et :

$$\begin{aligned}
M_h &\approx 4\pi\times0{,}012\times5{,}8\times10^{12}\times1{,}5\ M_\odot\\
&\approx 1{,}3\times10^{12}\ M_\odot
\end{aligned}$$

$$\boxed{M_h\approx1\times10^{12}\ M_\odot}$$

$$\frac{M_h}{M_d}\approx\frac{1{,}3\times10^{12}}{4\times10^{10}}$$

Le rapport vaut environ $30$. **Le halo de matière noire contient l'essentiel de la masse de la Galaxie** : la matière visible n'en représente que quelques pourcents, et le halo s'étend jusqu'à $\beta R_h\approx180\ \mathrm{kpc}$, bien au-delà du disque. Le bulbe, non compté, ne change pas cette conclusion.

### Q40

> [!INDICATION]
> Le Soleil est dans le plan du disque, à 8 kpc du centre : évaluez les deux densités en ce point. Le bulbe y contribue-t-il ?

#### Solution

Le Soleil est dans le plan du disque ($z = 0$), à $r\approx8\ \mathrm{kpc}$. À ce rayon, le bulbe, coupé à $2\ \mathrm{kpc}$, ne contribue pas.

Matière visible, avec $e^{-8/3}\approx0{,}07$ :

$$\begin{aligned}
\rho_d &= \frac{\Sigma_{d,0}}{2z_d}\,e^{-r/R_d}\\
&\approx\frac{750}{600}\times0{,}07\ M_\odot\,\mathrm{pc^{-3}}\\
&\approx 0{,}09\ M_\odot\,\mathrm{pc^{-3}}
\end{aligned}$$

Matière noire (NFW), avec $x = 8/18\approx0{,}44$ :

$$\begin{aligned}
\rho_h &= \frac{\rho_{h,0}}{x(1+x)^2}\\
&\approx\frac{0{,}012}{0{,}44\times2{,}1}\ M_\odot\,\mathrm{pc^{-3}}\\
&\approx 0{,}013\ M_\odot\,\mathrm{pc^{-3}}
\end{aligned}$$

La matière visible est environ sept fois plus dense que la matière noire au voisinage du Soleil. **Dans le modèle NFW, la matière noire ne prédomine pas localement** : elle ne représente qu'environ 13 % de la masse volumique, alors qu'elle domine la masse totale de la Galaxie (Q39), parce que le disque est très concentré et le halo très étendu.

> [!PIEGE]
> « Dans le système solaire » désigne ici le voisinage galactique du Soleil, à l'échelle du parsec : on compare des densités moyennes du disque et du halo, pas la masse du Soleil rapportée au volume de son système planétaire.

## II.5 — Distribution de densité perpendiculaire au disque

**Rappels de cours.** La divergence en coordonnées cylindriques est donnée par (1). Pour un mouvement à une dimension sous une force qui ne dépend que de la position, le théorème de l'énergie cinétique donne une relation entre vitesse et position. En thermodynamique statistique, une population de « température » uniforme dans un potentiel se répartit selon un facteur de Boltzmann : c'est l'image à garder pour Q47.

### Q41

> [!INDICATION]
> Écrivez l'équation de Gauss locale en coordonnées cylindriques avec $\partial/\partial\theta = 0$.

> [!INDICATION]
> Le terme radial contient le produit $rK_r$ : remplacez-le grâce à l'équation d'équilibre radial (6).

#### Solution

La Galaxie est axisymétrique ($\partial/\partial\theta = 0$). L'équation de Gauss locale (Q2) s'écrit, avec la divergence en coordonnées cylindriques (1) :

$$\frac1r\,\frac{\partial(rK_r)}{\partial r} + \frac{\partial K_z}{\partial z} = -4\pi G\rho$$

Le mouvement d'ensemble est indépendant de $z$ et vérifie l'équilibre radial (6), soit $rK_r = -v_\theta^2$. En reportant :

$$-\frac1r\,\frac{\partial v_\theta^2}{\partial r} + \frac{\partial K_z}{\partial z} = -4\pi G\rho$$

$$\boxed{\rho(\vec r) = -\frac{1}{4\pi G}\left(\frac{\partial K_z}{\partial z} - \frac1r\,\frac{\partial v_\theta^2}{\partial r}\right)}$$

$\rho$ est la masse volumique totale qui crée le champ : matière visible et matière noire.

> [!PIEGE]
> Le terme radial de la divergence est $\frac1r\frac{\partial(rK_r)}{\partial r}$, pas $\frac{\partial K_r}{\partial r}$. C'est précisément le produit $rK_r$ qui se simplifie avec (6).

### Q42

> [!INDICATION]
> Quelle est l'allure de la courbe de rotation vers 8 kpc pour une galaxie de ce type ? Comparez ensuite les ordres de grandeur des deux termes.

#### Solution

Vers 8 kpc, on est sur la partie plate de la courbe de rotation : pour les galaxies semblables de la figure 2, $v_\theta$ varie de quelques pourcents au plus au-delà de 5 à 10 kpc. Donc $\partial v_\theta^2/\partial r\simeq0$.

Ordres de grandeur, avec $1\ M_\odot\,\mathrm{pc^{-3}}\approx7\times10^{-20}\ \mathrm{kg\,m^{-3}}$ :

- même si la vitesse variait notablement, le second terme ne dépasserait pas l'ordre de $v_\theta^2/r^2$. Pour une vitesse de 150 km/s à $r\approx2{,}4\times10^{20}\ \mathrm m$, cela fait environ $4\times10^{-31}\ \mathrm{s^{-2}}$ ;
- le premier terme vaut $4\pi G\rho$. Pour $\rho\approx0{,}1\ M_\odot\,\mathrm{pc^{-3}}$ (Q40), cela fait environ $6\times10^{-30}\ \mathrm{s^{-2}}$.

Le second terme est donc au plus de l'ordre de 7 % du premier, et quasi nul pour une courbe plate. Physiquement, le disque étant mince, le champ varie beaucoup plus vite selon $z$ que selon $r$. On peut négliger le second terme :

$$\boxed{\rho\simeq-\frac{1}{4\pi G}\,\frac{\partial K_z}{\partial z}}$$

> [!METHODE]
> Justifier qu'un terme est négligeable, c'est le comparer chiffres à l'appui à celui qu'on garde. L'argument qualitatif (courbe plate, disque mince) et l'estimation numérique se renforcent.

### Q43

> [!INDICATION]
> Utilisez la symétrie de la distribution de masse par rapport au plan galactique : quelle est la parité de $K_z$ ?

#### Solution

La matière est répartie symétriquement de part et d'autre du plan galactique : le champ vertical est impair en $z$, nul dans le plan, et dirigé vers le plan.

- Pour $z>0$ : $K_z<0$.
- Pour $z<0$ : $K_z>0$.

Une étoile liée à la Galaxie est donc constamment rappelée vers le plan. Elle oscille de part et d'autre du disque, entre deux altitudes extrêmes opposées $\pm z_{\max}$ où sa vitesse verticale s'annule, en traversant le plan avec une vitesse verticale maximale. Près du plan, où la densité est à peu près uniforme, $K_z\simeq-4\pi G\rho\,z$ : l'oscillation est quasi harmonique, de pulsation $\sqrt{4\pi G\rho}$. Pour $\rho\approx0{,}1\ M_\odot\,\mathrm{pc^{-3}}$, la période est de l'ordre de $10^8$ ans, très courte devant l'âge de la Galaxie.

> [!METHODE]
> Le nombre d'oscillations déjà effectuées (une centaine sur l'âge de la Galaxie) justifie l'hypothèse de régime stationnaire utilisée en Q46.

### Q44

> [!INDICATION]
> Appliquez le théorème de l'énergie cinétique au mouvement vertical, entre le plan et l'altitude $z$.

#### Solution

Le mouvement vertical est un mouvement à une dimension sous la force $mK_z(z)$, qui ne dépend que de $z$. Le théorème de l'énergie cinétique entre les altitudes $0$ et $z$ donne

$$\frac12v_z^2(z) - \frac12v_z^2(0) = \int_0^zK_z(z')\,\mathrm dz'$$

$$\boxed{v_z^2(z) = v_z^2(0) + 2\int_0^zK_z(z')\,\mathrm dz'}$$

L'intégrale est négative, puisque $K_z$ est de signe opposé à $z$. On note $\Phi(z) = -\int_0^zK_z\,\mathrm dz'\ge0$ l'énergie potentielle verticale par unité de masse : $v_z^2(z) = v_z^2(0) - 2\Phi(z)$.

### Q45

> [!INDICATION]
> D'après la définition, $\bar\rho_i\,\mathrm dv_z\,\mathrm d^3V$ est un nombre. Pour la seconde partie, intégrez (10) sur toutes les vitesses à l'aide de l'intégrale gaussienne (2).

#### Solution

$\bar\rho_i[z,v_z]\,\mathrm dv_z\,\mathrm d^3V$ est un nombre, sans dimension. Donc $\bar\rho_i$ est un nombre par unité de volume et par unité de vitesse :

$$\boxed{[\bar\rho_i] = \mathrm{L^{-4}\cdot T}}$$

en $\mathrm{m^{-4}\cdot s}$. Le nombre d'étoiles de type $i$ par unité de volume dans le plan galactique s'obtient en sommant sur toutes les vitesses, avec l'intégrale gaussienne (2) pour $\alpha = 1/(2\sigma_i^2)$ :

$$\begin{aligned}
\int_{-\infty}^{+\infty}\bar\rho_i[0,v_z]\,\mathrm dv_z &= \frac{\tilde\rho_i(0)}{\sqrt{2\pi}\,\sigma_i}\,\sqrt{2\pi\sigma_i^2}\\
&= \tilde\rho_i(0)
\end{aligned}$$

**$\tilde\rho_i(0)$ est bien la densité volumique d'étoiles de type $i$ dans le plan galactique**, et $\sigma_i$ l'écart type de leur vitesse verticale.

### Q46

> [!INDICATION]
> Faites un comptage : combien d'étoiles traversent le plan galactique par unité de temps et de surface avec une vitesse comprise entre $v_0$ et $v_0+\mathrm dv_0$ ? Que deviennent ces mêmes étoiles à l'altitude $z$ ?

> [!INDICATION]
> Différenciez la relation de Q44 à $z$ fixé pour relier les largeurs des intervalles de vitesse aux deux altitudes.

#### Solution

Justification. Les étoiles ne subissent pas de collision : chacune conserve son énergie verticale par unité de masse $\frac12v_z^2 + \Phi(z)$ (Q44).

On considère, par unité de surface du plan, les étoiles de type $i$ qui traversent le plan $z = 0$ en montant. Leur vitesse est comprise entre $v_0$ et $v_0 + \mathrm dv_0$, assez grande pour atteindre l'altitude $z$. Pendant $\mathrm dt$, il en passe

$$\mathrm dN_0 = \bar\rho_i[0,v_0]\,\mathrm dv_0\,v_0\,\mathrm dt$$

Ces mêmes étoiles franchissent plus tard l'altitude $z$ avec la vitesse $v = \sqrt{v_0^2 - 2\Phi(z)}$. En différentiant la conservation de l'énergie à $z$ fixé, leurs vitesses y occupent un intervalle $\mathrm dv$ tel que $v\,\mathrm dv = v_0\,\mathrm dv_0$. En régime stationnaire, il en passe autant par unité de temps à l'altitude $z$ :

$$\bar\rho_i[z,v]\,v\,\mathrm dv = \bar\rho_i[0,v_0]\,v_0\,\mathrm dv_0$$

On en déduit $\bar\rho_i[z,v_z(z)] = \bar\rho_i[0,v_z(0)]$. Le raisonnement est le même pour les étoiles qui descendent, et toute étoile présente à l'altitude $z$ traverse le plan, puisqu'elle oscille autour de lui (Q43). La densité dans l'espace $(z, v_z)$ se conserve le long du mouvement de chaque étoile.

Valeur : avec $v_z(0)^2 = v_z^2 + 2\Phi(z)$ et l'équation (10),

$$\boxed{\bar\rho_i[z,v_z] = \frac{\tilde\rho_i(0)}{\sqrt{2\pi}\,\sigma_i}\exp\left(-\frac{v_z^2}{2\sigma_i^2}\right)\exp\left(\frac{1}{\sigma_i^2}\int_0^zK_z\,\mathrm dz'\right)}$$

> [!METHODE]
> Le comptage par flux remplace un résultat hors programme (conservation de la densité dans l'espace des phases, ou théorème de Jeans). Il n'utilise que la conservation du nombre d'étoiles, la stationnarité et la conservation de l'énergie, trois arguments à citer explicitement.

> [!PIEGE]
> Égaler les densités sans le facteur vitesse, c'est-à-dire écrire $\bar\rho_i\,\mathrm dv$ au lieu du flux $\bar\rho_i\,v\,\mathrm dv$, ne conserve pas le nombre d'étoiles. Le résultat final est juste précisément parce que les deux facteurs $v\,\mathrm dv$ se compensent.

### Q47

> [!INDICATION]
> Intégrez sur toutes les vitesses comme en Q45 : seul le facteur dépendant de $z$ reste.

> [!INDICATION]
> Prenez le logarithme du résultat et dérivez deux fois par rapport à $z$, puis utilisez Q42.

#### Solution

On somme sur les vitesses comme en Q45 :

$$\begin{aligned}
\tilde\rho_i(z) &= \int_{-\infty}^{+\infty}\bar\rho_i[z,v_z]\,\mathrm dv_z\\
&= \tilde\rho_i(0)\,\exp\left(\frac{1}{\sigma_i^2}\int_0^zK_z\,\mathrm dz'\right)
\end{aligned}$$

$$\boxed{\tilde\rho_i(z) = \tilde\rho_i(0)\,\exp\left(-\frac{\Phi(z)}{\sigma_i^2}\right)}$$

C'est l'analogue d'une loi de Boltzmann (ou du nivellement barométrique isotherme), où $\sigma_i^2$ joue le rôle de $k_BT/m$. En dérivant le logarithme :

$$K_z(z) = \sigma_i^2\,\frac{\mathrm d\ln\tilde\rho_i}{\mathrm dz}$$

Avec Q42, $\partial K_z/\partial z = -4\pi G\rho$ :

$$\boxed{\rho(z) = -\frac{\sigma_i^2}{4\pi G}\,\frac{\mathrm d^2\ln\tilde\rho_i}{\mathrm dz^2}}$$

**Il suffit de mesurer la dispersion de vitesse verticale (par effet Doppler) et le profil vertical de densité (par comptage) d'une population d'étoiles pour obtenir la masse volumique totale qui crée le champ, visible ou non.** Les étoiles de type $i$ servent de traceurs, sans qu'il soit besoin de connaître leur masse. Plusieurs populations donnent des estimations indépendantes, qui doivent concorder.

> [!METHODE]
> Une population « chaude », de grande dispersion $\sigma_i$, s'étend plus haut au-dessus du disque qu'une population « froide ». Sa densité décroît sur une hauteur d'autant plus grande que $\sigma_i^2$ est grand, comme l'atmosphère isotherme sur une hauteur $k_BT/(mg)$.

### Q48

> [!INDICATION]
> Faites la différence des deux densités, propagez les incertitudes, puis comparez à la densité de matière noire et au rapport visible sur noire obtenus en Q40.

#### Solution

La masse volumique gravitante totale vaut $\rho_{\text{tot}} = 0{,}076\pm0{,}015\ M_\odot\,\mathrm{pc^{-3}}$, et la matière visible n'en explique que $\rho_{\text{vis}} = 0{,}043\pm0{,}011\ M_\odot\,\mathrm{pc^{-3}}$. La différence est attribuée à la matière noire :

$$\rho_{\text{noire}} = \rho_{\text{tot}} - \rho_{\text{vis}}$$

$$\rho_{\text{noire}}\approx0{,}03\pm0{,}02\ M_\odot\,\mathrm{pc^{-3}}$$

Les incertitudes, indépendantes, s'ajoutent quadratiquement : $\sqrt{0{,}015^2 + 0{,}011^2}\approx0{,}02$.

Comparaison avec Q40 :

- le modèle NFW prévoyait $0{,}013\ M_\odot\,\mathrm{pc^{-3}}$ ; la mesure est environ deux fois et demie plus élevée, mais compatible avec la prévision à un écart type près ;
- la matière noire représenterait plus de 40 % de la masse locale, contre environ 13 % en Q40 ; la densité visible mesurée est d'ailleurs moitié moindre que celle du modèle de disque ($0{,}09\ M_\odot\,\mathrm{pc^{-3}}$).

La matière noire n'est donc pas négligeable au voisinage du Soleil. Elle pourrait y être plus concentrée que dans un halo sphérique, par exemple corrélée au disque comme le suggère l'introduction de cette sous-partie. L'écart à zéro ne dépasse toutefois pas deux écarts types : la conclusion reste fragile.

> [!JURY]
> Une valeur expérimentale se commente avec son incertitude : différence, propagation, nombre d'écarts types. Une conclusion tranchée tirée d'un écart de l'ordre de l'incertitude est une faute de raisonnement.

## Partie III — Cosmologie et énergie noire

La partie construit un modèle d'Univers homogène et isotrope décrit par un seul facteur d'échelle. Les équations de Friedmann sont données ou démontrées à partir du premier principe ; tout le reste se ramène à des équations différentielles séparables.

**Rappels de cours.** Premier principe pour une évolution adiabatique réversible où seules travaillent les forces de pression : $\mathrm dU = -P\,\mathrm dV$. Une équation $\dot x = g(x)$ se résout par séparation des variables : $\mathrm dx/g(x) = \mathrm dt$. Une expansion est accélérée si $\ddot a>0$.

## III.1 — Univers de Friedmann-Lemaître

### Q49

> [!INDICATION]
> Un nom, une date, puis un critère quantitatif de validité de la gravitation newtonienne : comparez le potentiel gravitationnel à $c^2$.

#### Solution

La relativité générale a été élaborée par **Albert Einstein** entre 1907, date de sa formulation du principe d'équivalence, et **1915**, année où il présente les équations du champ. Elle prolonge la relativité restreinte de 1905.

La physique newtonienne de la gravitation est valable pour des vitesses petites devant $c$ et des champs faibles, c'est-à-dire tant que $|\Phi|/c^2\sim GM/(rc^2)\ll1$. Elle suppose aussi une interaction instantanée. Elle cesse d'être valable près des objets compacts (étoiles à neutrons, trous noirs, où $GM/(rc^2)$ approche $1$), pour la propagation de la lumière dans un champ (déviation, décalage spectral), pour les ondes gravitationnelles et pour l'Univers dans son ensemble. Même dans le système solaire, où $GM_\odot/(R_\odot c^2)\approx2\times10^{-6}$, de petits écarts sont mesurés : avance du périhélie de Mercure ($43''$ par siècle), décalage des horloges des satellites de positionnement.

### Q50

> [!INDICATION]
> D'après (11), chaque distance entre observateurs comobiles est multipliée par le même facteur, dans toutes les directions.

#### Solution

D'après (11), toutes les distances entre observateurs comobiles sont multipliées par $a_2/a_1$, dans toutes les directions (isotropie). Un volume est donc multiplié par le cube de ce rapport :

$$\boxed{V_2 = \left(\frac{a_2}{a_1}\right)^3V_1}$$

### Q51

> [!INDICATION]
> Que deviennent les distances et la densité quand le facteur d'échelle tend vers zéro ?

#### Solution

Si $a(t)\to0$ en un temps fini dans le passé, toutes les distances entre objets comobiles s'annulent et la densité d'énergie diverge : c'est le **Big Bang**, origine dense et chaude de l'Univers en expansion.

### Q52

> [!INDICATION]
> Calculez $H(t)$ pour $a = \alpha t$, puis écrivez-le à l'instant présent. Une année vaut environ $3\times10^7$ s.

#### Solution

Pour $a = \alpha t$, $\dot a = \alpha$ et $H(t) = 1/t$. L'âge actuel vérifie $H_0 = 1/t_0$ : il est égal au temps de Hubble.

$$\boxed{t_0 = \frac{1}{H_0}}$$

Avec $1\ \text{an}\approx3{,}15\times10^7\ \mathrm s$ :

$$\begin{aligned}
t_0 &\approx\frac{4{,}55\times10^{17}}{3{,}15\times10^7}\ \text{ans}\\
&\approx1{,}4\times10^{10}\ \text{ans}
\end{aligned}$$

soit $1\times10^{10}$ ans à un chiffre significatif (environ 14 milliards d'années).

> [!METHODE]
> Retenir $1\ \text{an}\approx\pi\times10^7\ \mathrm s$ : c'est exact à 0,5 % près et suffit pour toutes les conversions sans calculatrice.

## III.2 — Équations de Friedmann et dynamique de l'Univers

### Q53

> [!INDICATION]
> Que représente $u/c^2$ ? Rapprochez de la durée d'effondrement de Q25, qui faisait intervenir $(G\rho_0)^{-1/2}$.

#### Solution

Le membre de gauche a la dimension de $H^2$, soit $\mathrm{T^{-2}}$. À droite, $u/c^2$ est une énergie par unité de volume divisée par une vitesse au carré : c'est une masse volumique, de dimension $\mathrm{M\cdot L^{-3}}$. La constante $G$ a la dimension $\mathrm{L^3\cdot M^{-1}\cdot T^{-2}}$. Donc :

$$\left[\frac{G\,u}{c^2}\right] = \mathrm{L^3\,M^{-1}\,T^{-2}}\times\mathrm{M\,L^{-3}}$$

Le produit vaut $\mathrm{T^{-2}}$ : l'équation (13) est homogène. En unités SI : $\mathrm{m^3\,kg^{-1}\,s^{-2}}\times\mathrm{J\,m^{-3}}/(\mathrm{m^2\,s^{-2}})$ donne bien $\mathrm{s^{-2}}$, puisque $1\ \mathrm J = 1\ \mathrm{kg\,m^2\,s^{-2}}$.

### Q54

> [!INDICATION]
> Système : le fluide contenu dans un volume comobile, qui varie comme $a^3$.

> [!INDICATION]
> Écrivez le premier principe avec $U = uV$, puis divisez par $V\,\mathrm dt$.

#### Solution

On considère le fluide contenu dans un volume $V(t)$ délimité par des observateurs comobiles. D'après Q50, $V\propto a^3$, donc $\dot V/V = 3\dot a/a = 3H$. Son énergie interne vaut $U = uV$. Le premier principe, pour une évolution adiabatique réversible où seules travaillent les forces de pression, s'écrit $\mathrm dU = -P\,\mathrm dV$ :

$$\begin{aligned}
V\,\mathrm du + u\,\mathrm dV &= -P\,\mathrm dV\\
\frac{\mathrm du}{\mathrm dt} &= -(u+P)\,\frac{\dot V}{V}
\end{aligned}$$

$$\boxed{\dot u = -3H\,(u+P)}$$

> [!METHODE]
> La dilution $-3Hu$ traduit l'augmentation du volume à énergie fixée ; le terme $-3HP$ est le travail des forces de pression. Pour $P = 0$, l'énergie contenue dans un volume comobile se conserve.

### Q55

> [!INDICATION]
> Dérivez (13) par rapport au temps après avoir multiplié par $a^2$, puis éliminez $\dot u$ à l'aide de Q54.

#### Solution

On écrit (13) sous la forme $\dot a^2 = \frac{8\pi G}{3c^2}\,u\,a^2$ et on dérive par rapport au temps :

$$2\dot a\ddot a = \frac{8\pi G}{3c^2}\left(\dot u\,a^2 + 2u\,a\dot a\right)$$

Avec Q54, $\dot u\,a^2 = -3a\dot a\,(u+P)$ :

$$\begin{aligned}
2\dot a\ddot a &= \frac{8\pi G}{3c^2}\,a\dot a\left(-3u - 3P + 2u\right)\\
&= -\frac{8\pi G}{3c^2}\,a\dot a\,(u+3P)
\end{aligned}$$

En divisant par $2a\dot a$, non nul en expansion :

$$\boxed{\frac{\ddot a}{a} = -\frac{4\pi G}{3c^2}\,(u+3P)}$$

Comme $a>0$, l'expansion est **accélérée** si et seulement si $u + 3P<0$, c'est-à-dire $P<-u/3$. La densité d'énergie étant positive, il faut une pression négative. L'expansion est **ralentie** si $P>-u/3$, ce qui est le cas de toute matière ordinaire, de pression positive ou nulle.

> [!PIEGE]
> La division par $\dot a$ suppose $\dot a\ne0$ : c'est le cas pendant toute l'expansion. Le signaler en une demi-ligne suffit.

### Q56

> [!INDICATION]
> Remplacez la pression par $wu$ et $H$ par $\dot a/a$ : les variables se séparent.

#### Solution

Avec $P = wu$ et $H = \dot a/a$, l'équation de Q54 devient

$$\frac{\dot u}{u} = -3(1+w)\,\frac{\dot a}{a}$$

Comme $w$ est constant, on intègre : $\ln u = -3(1+w)\ln a + \text{cte}$, donc $u\propto a^{\gamma}$ avec

$$\boxed{\gamma = -3(1+w)}$$

> [!METHODE]
> Trois cas à connaître :
>
> - poussière : $w = 0$ et $u\propto a^{-3}$ ;
> - rayonnement : $w = 1/3$ et $u\propto a^{-4}$, le décalage vers le rouge des photons s'ajoutant à la dilution de leur nombre ;
> - énergie du vide : $w = -1$ et $u$ constante.

### Q57

> [!INDICATION]
> Dans un volume comobile, le nombre de particules de poussière est conservé. Comment varie alors la densité d'énergie de masse ?

#### Solution

Dans un gaz de poussière sans collision, le nombre $N$ de particules contenues dans un volume comobile se conserve (pas de création ni d'annihilation), et chacune porte l'énergie $mc^2$. Avec $V\propto a^3$ (Q50) :

$$u = \frac{N\,mc^2}{V}$$

On a donc $u\propto a^{-3}$, d'où $\gamma = -3$ et, d'après Q56 :

$$\boxed{w = 0}$$

La pression est nulle. C'est compatible avec l'absence de collisions : la pression d'un gaz traduit le flux de quantité de mouvement transporté par l'agitation des particules. Des particules dont la seule énergie est l'énergie de masse n'ont pas de vitesse d'agitation et ne transportent aucune quantité de mouvement à travers une surface comobile : elles n'exercent aucune pression. Pour une agitation faible, la pression cinétique $\frac13 n m\langle v^2\rangle$ resterait négligeable devant $u = nmc^2$.

### Q58

> [!INDICATION]
> Écrivez (13) à l'instant $t$ puis à l'instant $t_0$, et faites le rapport en utilisant Q56.

#### Solution

D'après Q56, $u(t) = u_0\,(a_0/a)^{3(1+w)}$, où $u_0 = u(t_0)$. L'équation (13), écrite à l'instant $t$ puis à l'instant $t_0$, donne

$$H^2(t) = \frac{8\pi G}{3c^2}\,u(t)$$

$$H_0^2 = \frac{8\pi G}{3c^2}\,u_0$$

En faisant le rapport :

$$\boxed{H^2(t) = H_0^2\left(\frac{a_0}{a(t)}\right)^{3(1+w)}}$$

### Q59

> [!INDICATION]
> Exprimez $H = \dot a/a$ en fonction de $x$ et de $\mathrm dx/\mathrm d\tau$.

#### Solution

Avec $x = a/a_0$ et $\tau = H_0t$, on a $H = \frac{\dot a}{a} = H_0\,\frac{1}{x}\,\frac{\mathrm dx}{\mathrm d\tau}$. L'équation (15) devient

$$\frac{1}{x^2}\left(\frac{\mathrm dx}{\mathrm d\tau}\right)^2 = x^{-3(1+w)}$$

$$\boxed{\left(\frac{\mathrm dx}{\mathrm d\tau}\right)^2 = x^{-(1+3w)}}$$

Pour un Univers en expansion, $\mathrm dx/\mathrm d\tau = x^{-(1+3w)/2}$, avec $x = 1$ à l'instant présent.

> [!METHODE]
> L'adimensionnement fait disparaître $H_0$ et $a_0$ : une seule équation sans paramètre, hormis $w$, décrit tous les Univers à un fluide. Les temps se lisent ensuite en unités de $t_H$.

## III.3 — Expansion accélérée de l'Univers et énergie noire

### Q60

> [!INDICATION]
> Pour $w = 0$, séparez les variables dans l'équation de Q59 et intégrez avec $x = 0$ à $\tau = 0$.

#### Solution

Pour la poussière, $w = 0$ (Q57) : $\mathrm dx/\mathrm d\tau = x^{-1/2}$. On sépare les variables :

$$x^{1/2}\,\mathrm dx = \mathrm d\tau$$

On intègre avec $x = 0$ en $\tau = 0$ : $\frac23x^{3/2} = \tau$.

$$\boxed{x_{\text{mat}}(\tau) = \left(\frac{3\tau}{2}\right)^{2/3}}$$

$$\boxed{a_{\text{mat}}(t) = a_0\left(\frac{3H_0t}{2}\right)^{2/3}}$$

Tracé : $a_{\text{mat}}$ part de zéro avec une tangente verticale, puisque $\dot a\propto t^{-1/3}$ diverge en $t = 0$. Il croît ensuite sans borne en restant concave ($\ddot a<0$), et vaut $a_0$ pour $t = 2t_H/3$.

| $t/t_H$ | $0$ | $1/3$ | $2/3$ | $4/3$ | $2$ |
|---|---|---|---|---|---|
| $a_{\text{mat}}/a_0$ | $0$ | $0{,}63$ | $1$ | $1{,}59$ | $2{,}08$ |

> [!METHODE]
> Pour tracer une loi de puissance $t^n$ avec $0<n<1$ : tangente verticale à l'origine, croissance sans borne, concavité. Placer un ou deux points remarquables, ici $(2t_H/3,\ a_0)$.

### Q61

> [!INDICATION]
> Le facteur d'échelle est-il borné quand $\tau$ croît ? L'âge actuel correspond à $x = 1$.

#### Solution

Le facteur d'échelle croît indéfiniment et sa dérivée ne s'annule jamais : l'expansion se poursuit sans fin, et **la durée de vie de l'Univers est infinie** dans le futur. Son passé est en revanche fini : il commence au Big Bang, en $t = 0$. L'âge actuel correspond à $x = 1$, soit $\tau_0 = 2/3$ :

$$\boxed{t_0 = \frac{2}{3H_0}}$$

$$\begin{aligned}
t_0 &= \frac23\times4{,}55\times10^{17}\ \mathrm s\\
&\approx3\times10^{17}\ \mathrm s
\end{aligned}$$

soit environ $1\times10^{10}$ ans (9,6 milliards d'années), moins que l'âge estimé des plus vieilles étoiles.

> [!PIEGE]
> « Durée de vie » et « âge » ne désignent pas la même chose : l'âge est la durée écoulée depuis le Big Bang, finie ; la durée de vie concerne l'avenir, infinie ici puisque rien n'arrête l'expansion.

### Q62

> [!INDICATION]
> Quel est le signe de $\ddot a$ d'après (14) quand $P = 0$ ?

#### Solution

Pour $w = 0$, $P = 0$ et l'équation (14) donne

$$\frac{\ddot a}{a} = -\frac{4\pi G}{3c^2}\,u$$

Ce terme est strictement négatif. On le vérifie sur la solution de Q60 : $\ddot a_{\text{mat}}\propto-t^{-4/3}<0$. **Un Univers dominé par la matière a une expansion ralentie : ce n'est pas compatible avec l'accélération observée.**

### Q63

> [!INDICATION]
> Que vaut l'exposant $\gamma$ de Q56 pour $w = -1$ ? Qu'est-ce qui, dans la nature, aurait une densité d'énergie indépendante du volume ?

#### Solution

Pour $w = -1$, l'exposant $\gamma = -3(1+w)$ de Q56 est nul. La densité d'énergie reste **constante** pendant l'expansion : elle ne se dilue pas. L'énergie contenue dans un volume comobile croît proportionnellement à ce volume ; le travail des forces de pression négatives $P = -u$ apporte exactement $u\,\mathrm dV$. Une densité d'énergie uniforme, constante et indépendante de toute matière apparaît comme une propriété de l'espace lui-même : c'est pourquoi on parle d'**énergie du vide**, équivalente à une constante cosmologique.

### Q64

> [!INDICATION]
> Pour $w = -1$, le paramètre de Hubble est constant : l'équation $\dot a = H_0\,a$ est linéaire du premier ordre. La condition initiale est donnée en $t_0$, pas en $0$.

#### Solution

Pour $w = -1$, l'équation (15) donne $H^2 = H_0^2$, soit $\dot a/a = H_0$ en expansion. Avec $a_\Lambda(t_0) = a_0$ :

$$\boxed{a_\Lambda(t) = a_0\,\exp\left(H_0\,(t-t_0)\right)}$$

Tracé : exponentielle croissante passant par $(t_0, a_0)$, strictement positive, tendant vers $0$ quand $t\to-\infty$ et convexe.

| $(t-t_0)/t_H$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---|---|---|---|---|
| $a_\Lambda/a_0$ | $0{,}14$ | $0{,}37$ | $1$ | $2{,}7$ | $7{,}4$ |

On a $\ddot a_\Lambda = H_0^2\,a_\Lambda>0$ : **l'expansion est accélérée**, conformément à Q55, puisque $u + 3P = -2u<0$.

### Q65

> [!INDICATION]
> Le facteur d'échelle de Q64 s'annule-t-il à un instant fini ? Comment évolue la densité d'énergie quand on remonte le temps ?

#### Solution

Non. Dans ce modèle, $a_\Lambda$ ne s'annule à aucun instant fini : il ne tend vers zéro que pour $t\to-\infty$. Il n'y a pas d'instant initial où les distances s'annulent, donc pas de Big Bang. De plus, la densité d'énergie restant constante, l'Univers n'a jamais connu de phase dense et chaude, contrairement à ce qu'indiquent les observations (fond diffus cosmologique, abondance des éléments légers). **Un Univers dominé uniquement par l'énergie noire n'est pas compatible avec un Big Bang.**

### Q66

> [!INDICATION]
> Mettez ensemble les deux fluides étudiés : dans (13), c'est la densité totale qui intervient, et chaque composante suit sa propre loi en $a^{\gamma}$.

> [!INDICATION]
> Laquelle des deux composantes domine quand $a$ est petit ? quand $a$ est grand ? Pour la transition, cherchez quand $u + 3P$ change de signe.

#### Solution

On considère un Univers plat contenant **de la matière** ($w = 0$) **et de l'énergie noire** ($w = -1$), sans échange d'énergie entre elles. D'après Q56, la densité de matière $u_m$ varie comme $a^{-3}$, et celle de l'énergie noire, $u_\Lambda$, est constante.

La première équation de Friedmann porte sur la densité totale. On pose $u_c = 3c^2H_0^2/(8\pi G)$, densité totale actuelle d'après (13). Les fractions actuelles $\Omega_m = u_m(t_0)/u_c$ et $\Omega_\Lambda = u_\Lambda/u_c$ ont pour somme $1$. Avec $x = a/a_0$ et $\tau = H_0t$ :

$$\left(\frac{\mathrm dx}{\mathrm d\tau}\right)^2 = \frac{\Omega_m}{x} + \Omega_\Lambda\,x^2$$

- **Dans le passé** ($x\ll1$), la matière domine : $x\simeq(3\sqrt{\Omega_m}\,\tau/2)^{2/3}$. Le facteur d'échelle s'annule à un instant fini, ce qui donne un **Big Bang**, suivi d'une expansion ralentie.
- **Plus tard** ($x\gg1$), la matière s'est diluée et l'énergie noire domine : $x\propto\exp(\sqrt{\Omega_\Lambda}\,\tau)$, et l'**expansion s'accélère**.
- **Transition** : d'après (14), avec $P = -u_\Lambda$, l'expansion est accélérée dès que $u_m - 2u_\Lambda<0$, c'est-à-dire pour $x>(\Omega_m/(2\Omega_\Lambda))^{1/3}$.

Les observations donnent $\Omega_m\approx0{,}3$ et $\Omega_\Lambda\approx0{,}7$. L'accélération commence alors vers $x\approx0{,}6$ et se poursuit aujourd'hui. Ce modèle, dit Λ-CDM, admet une solution exacte :

$$a(t) = a_0\left(\frac{\Omega_m}{\Omega_\Lambda}\right)^{1/3}\sinh^{2/3}\left(\frac32\sqrt{\Omega_\Lambda}\,H_0t\right)$$

Elle se comporte en $t^{2/3}$ au voisinage de $t = 0$ et de façon exponentielle aux grands temps. L'âge correspondant vaut environ $0{,}96\,t_H$, soit $1{,}4\times10^{10}$ ans. Dans les tout premiers instants, le rayonnement ($w = 1/3$, $u\propto a^{-4}$) domine et renforce le caractère singulier du passé, sans changer la conclusion.

> [!METHODE]
> Dans un mélange de fluides sans interaction, celui dont la densité décroît le plus vite avec $a$ domine dans le passé, celui qui décroît le moins vite domine dans le futur. La matière et l'énergie noire se partagent ainsi les deux époques.

> [!PIEGE]
> Additionner les solutions $a_{\text{mat}}$ et $a_\Lambda$ n'a pas de sens : l'équation de Friedmann n'est pas linéaire en $a$. Ce sont les densités qui s'ajoutent, pas les facteurs d'échelle.

## Bilan

**Méthodes à retenir**

- Le théorème de Gauss en trois temps : invariances (variables), symétries (direction), surface fermée adaptée. Il vaut pour la gravitation avec $1/\varepsilon_0$ remplacé par $-4\pi G$.
- Le changement de référentiel en translation : $m\vec a' = \vec F - m\vec a_e$. En chute libre, la force d'inertie compense exactement la gravitation parce que masse inerte et masse grave sont égales.
- Les lois de conservation (quantité de mouvement selon une direction sans force, énergie mécanique) donnent vite des résultats que l'intégration complète confirme.
- L'intégrale première d'une équation $\ddot x = F(x)$, puis la séparation des variables pour obtenir une durée, avec le bon signe de la vitesse.
- Les courbes de rotation : $v_\theta^2 = GM_{\text{int}}/r$. Rotation rigide au centre, décroissance en $r^{-1/2}$ quand la masse est intérieure, plateau quand la masse croît comme $r$.
- Le comptage par flux d'étoiles (Q46) et la loi de type Boltzmann $\tilde\rho_i\propto e^{-\Phi/\sigma_i^2}$, qui relient la densité totale à une population traceuse.
- Le premier principe appliqué à un volume comobile, $\dot u = -3H(u+P)$, et les lois $u\propto a^{-3(1+w)}$.

**Prérequis à revoir**

- Équations de Maxwell en statique, théorème de Gauss, analyse des symétries.
- Forces d'inertie, mouvements dans un champ uniforme, rayon de courbure et accélération normale.
- Accélération en coordonnées cylindriques et divergence en cylindriques.
- Intégrales gaussiennes, intégration par parties, décomposition en éléments simples.
- Premier principe, interprétation microscopique de la pression.

**Questions transposables**

- Champ d'une boule homogène, tunnel à travers une planète, temps de chute libre d'un nuage (ordre de grandeur $(G\rho)^{-1/2}$).
- Principe d'équivalence et impesanteur, tests par la chute des corps.
- Équilibre vertical d'une population, analogue au nivellement barométrique isotherme.
- Modèles cosmologiques à un fluide : loi de puissance $a\propto t^{2/(3(1+w))}$ pour $w>-1$, exponentielle pour $w = -1$.
