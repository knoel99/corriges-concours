# X-ENS MP — Physique 2014 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment déduire le mouvement d'un boîtier de mesures faites à l'intérieur de celui-ci ? Le problème **Centrale inertielle** étudie deux types d'accéléromètres, la lecture de très petits déplacements et la mesure d'une vitesse angulaire par interférométrie. Ses **41 questions** se répartissent en quatre parties indépendantes.

- **I, Q1 à Q11.** Le déplacement d'une masse suspendue à un ressort renseigne sur l'accélération du boîtier. L'amortissement règle la durée du régime transitoire.
- **II, Q12 à Q18.** Une mesure capacitive permet de lire ce déplacement, mais les électrodes exercent elles-mêmes une force sur la masse.
- **III, Q19 à Q28.** La tension d'une lame vibrante modifie sa fréquence propre. Un bilan d'énergie relie cette fréquence à la géométrie de la lame.
- **IV, Q29 à Q41.** Le décalage Doppler à la réflexion permet de calculer le déphasage de Sagnac dans un gyromètre à miroirs, puis à fibre optique.

L'épreuve dure **4 heures, sans calculatrice**. Les résultats numériques sont donnés à un chiffre significatif, avec $g=10\,\mathrm{m\,s^{-2}}$ et $c=3\times10^8\,\mathrm{m\,s^{-1}}$.

**Organisation possible.** Consacrer environ 45 minutes à l'oscillateur, 35 minutes à l'électrostatique, une heure à la lame et 1 h 20 à l'optique. Il reste 20 minutes pour contrôler les unités et les signes. Les difficultés principales sont le choix du premier ordre non nul en III et le suivi des faisceaux en IV. En cas de blocage sur la géométrie des fronts d'onde, la formule fournie en Q32 permet de reprendre dès Q33.

**Pour chercher.** Distinguer dès le départ la grandeur imposée au boîtier, la grandeur physique qui y répond et celle que lit l'électronique. Par exemple, dans la partie II, l'accélération déplace la masse, puis le déplacement modifie un potentiel. Cette distinction évite de confondre la sensibilité mécanique avec celle de la lecture électrique.

## I — Étude d'un accéléromètre pendulaire

**Rappel de cours.** Dans un mouvement de translation du support, la position absolue d'un point est la somme de la position du support et de la position relative. Pour un oscillateur linéaire soumis à un échelon, on cherche d'abord la nouvelle position d'équilibre. L'écart à cette position vérifie l'équation homogène.

### Q1

> [!INDICATION]
> Choisir un mouvement simple de la main, estimer son amplitude et le temps d'un aller-retour.

> [!INDICATION]
> Dériver deux fois la position. Que devient l'accélération maximale quand la fréquence est multipliée par dix à amplitude constante ?

#### Solution

Modélisons le geste par $x(t)=A\cos(2\pi ft)$, avec une amplitude $A=0{,}2\,\mathrm m$, soit une course de 40 cm. La dérivée seconde a pour amplitude

$$\boxed{a_{\max}=4\pi^2Af^2}$$

| Geste choisi | Fréquence | Accélération maximale | En unités de pesanteur |
|---|---|---|---|
| Lent, un aller-retour en 5 s | $0{,}2\,\mathrm{Hz}$ | $0{,}3\,\mathrm{m\,s^{-2}}$ | $0{,}03g$ |
| Rapide, deux allers-retours par seconde | $2\,\mathrm{Hz}$ | $3\times10^1\,\mathrm{m\,s^{-2}}$ | $3g$ |

Ces deux amplitudes sont **détectables et dans la gamme** de mesure, entre le seuil de $0{,}01g$ et la pleine échelle de $5g$ en valeur absolue. Un geste plus brusque peut saturer la mesure. Les $10^4g$ indiquent la tenue aux chocs, très supérieure aux accélérations estimées.

> [!METHODE]
> Pour tester la plausibilité d'un ordre de grandeur, modifier un seul paramètre. Avec la même amplitude à 3 Hz, on atteindrait environ $7g$. Le capteur pourrait survivre au mouvement tout en écrêtant le signal.

### Q2

> [!INDICATION]
> Écrire l'abscisse de la masse dans le référentiel galiléen à l'aide de celle du centre du boîtier. Quelle vitesse intervient dans le frottement ?

#### Solution

Soit $x_b$ l'abscisse du centre du boîtier. La masse a pour abscisse $x_b+X$ et pour accélération $a+\ddot X$. Le poids et la réaction du guidage n'ont pas de composante selon $Ox$. La projection du principe fondamental de la dynamique donne

$$m(a+\ddot X)=-kX-2m\gamma\dot X.$$

Avec $\omega_r^2=k/m$, il vient

$$\boxed{\ddot X+2\gamma\dot X+\omega_r^2X=-a(t).}$$

> [!PIEGE]
> Le frottement dépend du mouvement de la masse par rapport au boîtier. Si le boîtier accélère vers la droite à partir du repos, la masse prend du retard. Le signe du second membre doit traduire ce mouvement vers la gauche.

### Q3

> [!INDICATION]
> Pour $t>0$, chercher une solution particulière constante, puis étudier les racines du polynôme caractéristique.

> [!INDICATION]
> Compléter le carré dans le polynôme. Selon le signe du terme restant, utiliser des sinus et cosinus ou deux exponentielles réelles.

#### Solution

Pour $t\geqslant0$, une solution particulière est $X_s=-a/\omega_r^2$. L'écart $X-X_s$ a pour équation caractéristique

$$(r+\gamma)^2=\gamma^2-\omega_r^2.$$

**Faible amortissement.** Pour $\gamma<\omega_r$, posons $\omega_d=\sqrt{\omega_r^2-\gamma^2}$. Les racines sont $-\gamma\pm i\omega_d$, d'où

$$\boxed{X(t)=X_s+e^{-\gamma t}\bigl(A\cos(\omega_dt)+B\sin(\omega_dt)\bigr).}$$

**Fort amortissement.** Pour $\gamma>\omega_r$, posons $\delta=\sqrt{\gamma^2-\omega_r^2}$. Les racines sont $-\gamma\pm\delta$, d'où

$$\boxed{X(t)=X_s+A'e^{-(\gamma-\delta)t}+B'e^{-(\gamma+\delta)t}.}$$

Les constantes sont fixées dans chaque cas par $X(0)=0$ et $\dot X(0)=0$.

**Pourquoi ces conditions initiales ?** L'échelon impose un saut fini de l'accélération. Son intégrale sur un intervalle de durée tendant vers zéro tend vers zéro. La vitesse reste donc continue, de même que la position. Le système était au repos juste avant l'échelon.

### Q4

> [!INDICATION]
> Examiner le signe de la partie réelle de chacune des racines, y compris celle qui est la plus proche de zéro.

#### Solution

Dans le premier cas, les facteurs trigonométriques sont bornés et $\gamma>0$. Dans le second, $\delta<\gamma$, donc les deux exponentielles décroissent vers zéro. Ainsi, dans les deux cas,

$$\boxed{\lim_{t\to+\infty}X(t)=-\frac{a}{\omega_r^2}.}$$

La force du ressort fournit alors à la masse l'accélération du boîtier.

> [!METHODE]
> Une fois la convergence établie, vérifier l'équilibre relatif avec les forces. La masse reste immobile dans le boîtier et accélère avec lui dans le laboratoire. Le ressort doit donc exercer la force $ma$ selon l'axe.

### Q5

> [!INDICATION]
> Placer la tangente initiale, la concavité et l'asymptote. Pour justifier les dépassements ou leur absence, étudier le signe de la vitesse.

> [!INDICATION]
> Dériver l'équation pour les temps strictement positifs. Les conditions initiales de la nouvelle inconnue se lisent sur le repos initial et sur l'équation juste après l'échelon.

#### Solution

Les deux courbes partent de zéro avec une tangente horizontale et $\ddot X(0^+)=-a$. Les tracés de $X(t)$ correspondent à $a>0$. La ligne discontinue repère l'asymptote $X_s=-a/\omega_r^2$, située sous l'origine. Pour $a<0$, on réfléchit les deux tracés par rapport à l'axe des temps.

Pour préciser l'allure, posons $v=\dot X$. À partir de l'instant où l'accélération est constante, sa dérivée est nulle, donc $v$ vérifie l'équation homogène. Il suffit de choisir dans chaque famille de Q3 la combinaison qui s'annule au départ et dont la dérivée initiale vaut $-a$.

**Faible amortissement.** La dérivée de l'équation de Q2 pour $t>0$ donne, avec les données initiales,

$$\dot X(t)=-\frac{a}{\omega_d}e^{-\gamma t}\sin(\omega_dt).$$

Le premier extremum est atteint à $t=\pi/\omega_d$. La masse dépasse sa position stationnaire puis **oscille autour d'elle avec une amplitude décroissante**.

```text
   X
   ^
 0 +**-------------------------------------------------------> t
   | **
   |  **
   |   *
   |    *
   |    *                 **
   |     *              *******
   |     *             **     **
   |      *           **       **            **********
Xs |- - - * - - - - -** - - - - *** - - - -***- - - - *****
   |       *        **            **     ***              **
   |       **      **              ******
   |        *      *
   |        **   **
   |         *****
   |
   |
```

**Fort amortissement.** Le même calcul donne

$$\dot X(t)=-\frac{a}{\delta}e^{-\gamma t}\sinh(\delta t).$$

La vitesse garde le signe de $-a$. L'approche est **monotone, sans dépassement**.

```text
   X
   ^
 0 +****-----------------------------------------------------> t
   |   ****
   |      ***
   |        ****
   |           ***
   |             ****
   |                *****
   |                    ******
   |                         *********
   |                                 *****************
Xs |- - - - - - - - - - - - - - - - - - - - - - - - -*******
   |
```

> [!PIEGE]
> Dans les deux régimes, la tangente au départ est horizontale. Même très amorti, le système a une masse et ne peut acquérir instantanément une vitesse non nulle.

### Q6

> [!INDICATION]
> Repérer le facteur exponentiel qui subsiste le plus longtemps dans l'écart à la position stationnaire.

#### Solution

On retient le temps caractéristique de décroissance de l'enveloppe ou du mode le plus lent. En régime faiblement amorti, l'enveloppe est proportionnelle à $e^{-\gamma t}$, donc

$$\boxed{\tau_{\mathrm{faible}}=\frac1\gamma.}$$

En régime fortement amorti, le mode en $e^{-(\gamma-\delta)t}$ est le plus lent. Son coefficient est non nul pour un échelon non nul, car un seul mode ne permettrait pas une vitesse initiale nulle. On obtient

$$\tau_{\mathrm{fort}}=\frac1{\gamma-\sqrt{\gamma^2-\omega_r^2}}.$$

En multipliant par l'expression conjuguée,

$$\boxed{\tau_{\mathrm{fort}}=\frac{\gamma+\sqrt{\gamma^2-\omega_r^2}}{\omega_r^2}.}$$

> [!METHODE]
> Une constante de temps est la durée qui divise une exponentielle décroissante par $e$. Un temps d'établissement à 5 % imposerait une bande de tolérance et la recherche de la dernière sortie de cette bande. Le sujet demande ici une échelle de temps.

### Q7

> [!INDICATION]
> Faire varier $\gamma$ à pulsation propre fixée. Examiner les deux limites extrêmes et le raccordement au régime critique.

#### Solution

En posant $r=\gamma/\omega_r$, on porte en ordonnée $w=\omega_r\tau$. Pour $r<1$, la branche $w=1/r$ décroît de l'infini à 1. Pour $r>1$, la branche $w=r+\sqrt{r^2-1}$ croît à partir de 1 avec une tangente verticale à droite. Son asymptote à l'infini est $w=2r$.

```text
  w
  ^  *                                             **
  |  *                                          ****
  |  *                                       ****
  |   *                                  ****
  |   *                               ****
  |   *                           *****
  |   **                       ****
  |    *                    ****
  |    **                ****
  |     **            ****
  |      ***       ****
  |        ****  ***
1 |- - - - - - - o
  |              |
0 +---------------------------------------------------> r
                 1
```

Au point de raccordement, la racine est double. Le transitoire est de la forme $(A+Bt)e^{-\omega_r t}$, avec la même échelle exponentielle que la limite des deux branches.

On peut comprendre la remontée de la courbe sans résoudre à nouveau le problème. À très fort frottement, après un transitoire bref, l'inertie devient négligeable devant le frottement. L'équation de l'écart $Z=X-X_s$ se réduit alors à

$$2\gamma\dot Z+\omega_r^2 Z\simeq0.$$

Sa constante de temps est proportionnelle à $\gamma$. Un amortissement excessif ralentit donc le retour vers l'équilibre.

### Q8

> [!INDICATION]
> Lire les deux coordonnées du minimum sur le graphe réduit et revenir aux grandeurs dimensionnées.

#### Solution

Le minimum est au **régime critique**, pour $\gamma=\omega_r$. Il vaut, au sens du temps caractéristique de Q6,

$$\boxed{\tau_{\min}=\frac1{\omega_r}.}$$

> [!PIEGE]
> La période propre est $2\pi/\omega_r$. Elle caractérise un tour de phase de l'oscillateur non amorti. Au régime critique, il n'y a plus d'oscillations.

### Q9

> [!INDICATION]
> Reprendre la définition du facteur de qualité donnée par le constructeur dans l'énoncé. Identifier le régime avant de remplacer les grandeurs par leurs valeurs.

#### Solution

D'après la définition du sujet, $\gamma=\omega_r/Q$ avec $Q=5$. Le régime est faiblement amorti. Pour $\omega_r=2\pi\times 5\,500\,\mathrm{rad\,s^{-1}}$,

$$\tau=\frac{Q}{\omega_r}.$$

$$\boxed{\tau\simeq 1\times10^{-4}\,\mathrm s.}$$

Pour une accélération $a=+g$, le déplacement vaut

$$X_s=-\frac{g}{\omega_r^2}.$$

$$\boxed{X_s\simeq-8\,\mathrm{nm}.}$$

> [!PIEGE]
> Avec un terme de frottement $2\gamma\dot X$, on rencontre souvent en cours le facteur de qualité $\omega_r/(2\gamma)$. L'énoncé emploie explicitement $\omega_r/\gamma$. Il faut aussi conserver le facteur $2\pi$ lors du passage de la fréquence à la pulsation.

### Q10

> [!INDICATION]
> Comparer la variation du déplacement stationnaire par unité d'accélération au temps minimal de Q8. Éliminer la pulsation propre.

#### Solution

La sensibilité statique en valeur absolue vaut

$$S_X=\left|\frac{\mathrm d X_s}{\mathrm d a}\right|.$$

La loi de Q4 donne $S_X=1/\omega_r^2$. Même en optimisant l'amortissement,

$$\boxed{\tau\geqslant\sqrt{S_X}.}$$

À masse fixée, assouplir le ressort augmente le déplacement pour une accélération donnée, mais diminue la pulsation propre. **Une sensibilité mécanique élevée impose donc un temps de réponse minimal plus long.**

Par exemple, diviser la raideur par quatre multiplie le déplacement par quatre et double le temps de réponse minimal. Les unités confirment cette comparaison. Une sensibilité exprimée en mètres par unité d'accélération a la dimension d'un temps au carré.

### Q11

> [!INDICATION]
> Inclure la projection du poids sur l'axe sensible, puis appliquer à la position stationnaire l'étalonnage obtenu sur l'axe horizontal.

#### Solution

L'axe incliné est supposé de direction fixe. En projetant le bilan dynamique sur $\vec u$, on trouve

$$\ddot X+2\gamma\dot X+\omega_r^2X=(\vec g-\vec a)\cdot\vec u.$$

L'indication obtenue avec l'étalonnage horizontal est $a_{\mathrm{lu}}=-\omega_r^2X_s$, donc

$$\boxed{a_{\mathrm{lu}}=(\vec a-\vec g)\cdot\vec u.}$$

Une inclinaison au repos peut ainsi produire la même lecture qu'une accélération horizontale. En chute libre, l'indication est nulle.

> [!METHODE]
> Tester les deux situations limites. Un capteur vertical, orienté vers le haut et posé sur une table, indique $+g$. Le même capteur lâché sans frottement indique zéro une fois son transitoire éteint. La grandeur mesurée est la composante de l'accélération spécifique.

## II — Détection électrostatique

**Rappel de cours.** Dans un conducteur en équilibre électrostatique, le champ intérieur est nul et le potentiel uniforme. L'écart de potentiel entre deux points se calcule en intégrant $-\vec E\cdot\mathrm d\vec\ell$. Pour calculer la force sur une armature, il faudra ensuite isoler le champ créé par les autres charges.

### Q12

> [!INDICATION]
> Chercher les translations et les plans de symétrie des armatures idéalisées. Quelles composantes et quelles dépendances spatiales du champ sont encore possibles ?

> [!INDICATION]
> Prendre un cylindre de Gauss dont les deux bases parallèles aux plaques sont dans l'entrefer, puis utiliser la différence de potentiel imposée.

#### Solution

On oriente $\vec n$ de la première électrode fixe vers la mobile, dans le sens des $X$ croissants. On pose $U=V_{\mathrm{fixe}}-V_{\mathrm{mobile}}$ et $d=e+X$. L'invariance par translation parallèlement aux plans impose que le champ dépende seulement de l'abscisse normale $x$. Tout plan contenant la normale au point considéré est un plan de symétrie, donc $\vec E=E(x)\vec n$.

Dans l'entrefer vide de charges, un cylindre d'axe $\vec n$, de bases d'aire $S_0$ aux abscisses $x_1$ et $x_2$, a un flux latéral nul. Le théorème de Gauss donne

$$S_0\bigl(E(x_2)-E(x_1)\bigr)=0.$$

Le champ est uniforme. Puisque $U=\int_0^d E(x)\,\mathrm dx$, on obtient

$$\boxed{\vec E=\frac{U}{e+X}\,\vec n.}$$

> [!METHODE]
> Les symétries fixent la direction du champ. L'absence de charge entre les plaques fixe sa constance le long de la normale. La tension imposée en fixe enfin la valeur et le sens.

### Q13

> [!INDICATION]
> Déterminer la densité surfacique de charge avec une petite surface de Gauss qui traverse une face conductrice. Revenir ensuite à la surface utile des armatures.

#### Solution

Soit $S$ l'aire en regard, supposée grande devant $d^2$ pour négliger les effets de bord. Une boîte de Gauss à cheval sur la face interne de l'électrode fixe donne $\sigma=\varepsilon_0 E$, le champ étant nul dans le métal. La charge de cette face est donc

$$q=\frac{\varepsilon_0 S U}{e+X}.$$

Le rapport $q/U$ donne la capacité. En notant $C$ sa valeur au centre,

$$\boxed{C=\frac{\varepsilon_0 S}{e}.}$$

$$\boxed{C_1=\frac{C}{1+X/e}.}$$

L'approximation des plans infinis sert au calcul local du champ. Un couple de plans strictement infinis aurait une capacité infinie. On pourrait également raisonner avec la capacité par unité d'aire et multiplier le résultat par $S$ à la fin.

### Q14

> [!INDICATION]
> Les forces que les charges d'une même armature exercent entre elles ont une résultante nulle. Calculer la part du champ d'entrefer que produit l'armature fixe seule.

> [!INDICATION]
> Pour un plan uniformément chargé isolé, utiliser une boîte de Gauss qui déborde symétriquement de chaque côté du plan.

#### Solution

Les faces portent des charges opposées, de densités $\sigma$ et $-\sigma$. Par symétrie et théorème de Gauss, une nappe plane seule crée de chaque côté un champ de module $|\sigma|/(2\varepsilon_0)$. Le champ dû à la seule électrode fixe au niveau de la mobile vaut donc $\vec E/2$. La charge mobile étant $-q$,

$$\vec F=-\frac{\varepsilon_0 S}{2}\left(\frac{U}{e+X}\right)^2\vec n.$$

En utilisant $\varepsilon_0 S=Ce$,

$$\boxed{\vec F=-\frac{CeU^2}{2(e+X)^2}\,\vec n.}$$

La force est **attractive** pour toute tension non nulle, quel que soit son signe.

> [!PIEGE]
> Multiplier la charge mobile par le champ total entre les plaques doublerait la force. On peut contrôler le signe sans calcul. À tension constante, l'attraction rapproche les électrodes et augmente la capacité.

**Autre vérification à tension imposée.** Lors d'une variation $\mathrm dC_1$, le générateur fournit $U^2\,\mathrm dC_1$, dont la moitié accroît l'énergie électrique stockée. Le reste est le travail de la force électrique, ce qui donne bien $F_X=(U^2/2)\,\mathrm dC_1/\mathrm dX$.

### Q15

> [!INDICATION]
> Comparer la force de lecture au terme inertiel pour une accélération de pesanteur. Convertir d'abord la masse en kilogrammes.

#### Solution

À $X=0$, le module de la force vaut

$$F_0=\frac{CU^2}{2e}.$$

Avec $C=10^{-13}\,\mathrm F$, $e=10^{-6}\,\mathrm m$ et $U=1\,\mathrm V$, on trouve

$$\boxed{F_0=5\times10^{-8}\,\mathrm N.}$$

La masse de $1\,\mathrm{\mu g}$ vaut $10^{-9}\,\mathrm{kg}$. La force inertielle à mesurer a pour module

$$mg=10^{-8}\,\mathrm N.$$

La lecture exerce donc au centre une force équivalente à **cinq fois le signal recherché**. Une détection à une seule électrode sous cette tension perturbe fortement la mesure. Il faudrait réduire la tension ou compenser cette force, qui dépend en outre de la position.

Le rapport des forces suffit ici. Dans un même ressort, deux petites forces constantes produisent des déplacements dans le même rapport. Une simple remise à zéro corrige le décalage au centre, mais laisse subsister la variation de la force électrique lorsque la masse se déplace.

### Q16

> [!INDICATION]
> Écrire les charges portées par les deux faces de la mobile en orientant les deux tensions à partir de son potentiel $V$.

> [!INDICATION]
> La charge totale de la mobile est conservée. Isoler $V$ avant de remplacer les capacités par leurs expressions.

#### Solution

Pour $|X|<e$, on a $C_1=Ce/(e+X)$ à gauche et $C_2=Ce/(e-X)$ à droite. Le voltmètre idéal ne prélève aucune charge. La neutralité de la mobile impose

$$C_1(V-V_s)+C_2(V+V_s)=0.$$

Il en résulte

$$V=V_s\frac{C_1-C_2}{C_1+C_2}.$$

La mise au même dénominateur donne la loi exacte

$$\boxed{V=-V_s\frac{X}{e}.}$$

> [!PIEGE]
> La neutralité globale autorise deux charges de face non nulles et opposées. Pour contrôler le signe de $V$, imaginer que la mobile s'approche de l'électrode de droite. La capacité de droite devient prépondérante et $V$ tend vers $-V_s$.

### Q17

> [!INDICATION]
> Recalculer la tension de chaque entrefer à l'aide de Q16. Comparer les deux pressions électriques en tenant compte de leurs directions.

#### Solution

Les champs comptés dans le sens de $\vec n$ sont $(V_s-V)/(e+X)$ à gauche et $(V+V_s)/(e-X)$ à droite. D'après Q16, chacun vaut $V_s/e$. La pression électrique sur chaque face vaut ainsi $\varepsilon_0(V_s/e)^2/2$. Les aires sont égales et les actions opposées, d'où

$$\boxed{\vec F_{\mathrm{tot}}=\vec 0.}$$

La compensation est exacte **pour toute position entre les plaques** dans ce modèle.

On retrouve cette propriété en observant que les deux capacités sont en série. La somme de leurs inverses vaut $2/C$, indépendamment de $X$. La charge des électrodes fixes à tension donnée et l'énergie emmagasinée restent donc constantes lors d'un déplacement.

### Q18

> [!INDICATION]
> Comparer les deux montages selon deux critères distincts, la loi de lecture et l'action mécanique de la lecture sur la masse.

#### Solution

Avec une seule électrode fixe, $C_1$ varie comme l'inverse de l'entrefer et la force de lecture attire la masse. Le montage symétrique donne une **tension exactement proportionnelle au déplacement signé**, de pente $-V_s/e$, et **annule la résultante électrostatique** sur la masse neutre. Il permet de lire directement les petits déplacements sans introduire le biais mécanique de Q15.

> [!METHODE]
> Dans un montage différentiel, vérifier séparément ce qui s'ajoute dans le signal utile et ce qui se retranche dans les perturbations. Ici, la symétrie géométrique seule ne suffit pas à assurer la compensation hors du centre. Le potentiel flottant de la mobile joue un rôle essentiel.

## III — Accéléromètre vibrant

On détermine d'abord les efforts axiaux transmis aux lames. On étudie ensuite leur vibration **transverse** pour relier fréquence et effort. La masse d'épreuve est notée $m$ et la masse d'une lame $M$.

**Rappel de cours.** Dans un mode de vibration harmonique, les points partagent la même dépendance temporelle, avec des amplitudes qui dépendent de leur position. À déformation maximale, toutes les vitesses sont nulles. Un quart de période plus tard, la lame passe par sa configuration rectiligne et l'énergie cinétique est maximale.

### Q19

> [!INDICATION]
> Isoler la masse d'épreuve. Orienter les forces que deux lames en traction exerceraient sur cette masse et laisser les tensions algébriques changer de signe.

#### Solution

La lame 1 est à gauche et la lame 2 à droite. Une tension positive correspond à une traction. Les forces des lames sur la masse, projetées sur $Ox$, sont donc $-T_1$ et $+T_2$. Dans le boîtier, l'équilibre relatif s'écrit

$$F_e-T_1+T_2=0.$$

En soustrayant les deux lois de pulsation, on élimine $\omega_0$ et l'on trouve

$$\boxed{\omega_1-\omega_2=\alpha F_e.}$$

Pour deux lames identiques sans précontrainte, les variations de longueur sont opposées. Dans le régime élastique linéaire, $T_1=F_e/2$ et $T_2=-F_e/2$.

> [!METHODE]
> Un effort inertiel vers la droite tend la lame gauche et comprime la lame droite. Chacune contribue pour moitié au décalage différentiel. La relation sur la différence se déduit directement du bilan des forces, même avant de calculer la répartition.

### Q20

> [!INDICATION]
> Se demander quelle grandeur doit varier pour qu'on détecte une accélération. Identifier ensuite ce qui limitait la course de la masse pendulaire.

#### Solution

Pour une translation horizontale, $F_e=-ma_x$. La sensibilité en différence de pulsations par unité d'accélération a donc pour module $\alpha m$. **Une grande raideur axiale est compatible avec une lecture sensible en fréquence.** La masse peut suivre rapidement le boîtier sans qu'un grand déplacement soit nécessaire, ce qui atténue le compromis de Q10.

Le risque d'atteindre une butée mécanique diminue, ce qui élargit la plage de mesure possible. Celle-ci peut s'étendre jusqu'aux limites de résistance, de stabilité en compression ou de linéarité des lames. Le temps de suivi des fréquences par l'électronique limite aussi la rapidité effective.

On peut comparer les limites dues à la course. Pour une masse pendulaire de déplacement maximal $X_{\max}$, l'accélération statique maximale en module est $\omega_r^2 X_{\max}$. Rendre le ressort plus souple pour accroître la sensibilité réduit cette pleine échelle. Un capteur vibrant peut exploiter une très petite déformation axiale dont on mesure l'effet sur la vibration de flexion.

### Q21

> [!INDICATION]
> Découper la lame en éléments de même masse par unité de longueur. Dériver le déplacement par rapport au temps à abscisse fixée.

#### Solution

La lame étant homogène et de section uniforme, l'élément de longueur $\mathrm dx$ a pour masse $\mathrm dm=(M/L)\,\mathrm dx$. Sa vitesse transverse est

$$\partial_t y(x,t)=-\omega Y(x)\sin(\omega t).$$

L'intégration de $\tfrac12(\partial_t y)^2\,\mathrm dm$ donne

$$\boxed{E_c(t)=\frac{M\omega^2}{2L}\sin^2(\omega t)\int_0^L Y(x)^2\,\mathrm dx.}$$

> [!PIEGE]
> La vitesse maximale dépend de l'abscisse. Appliquer la vitesse du milieu à toute la masse de la lame surestimerait l'énergie cinétique. C'est le carré de l'amplitude locale qui intervient sous l'intégrale.

### Q22

> [!INDICATION]
> Comparer la longueur de l'élément incliné à sa projection sur $Ox$ à l'aide du théorème de Pythagore.

> [!INDICATION]
> Dans la racine carrée, le petit terme est déjà quadratique en la pente. Conserver le premier terme qui survit à la soustraction de la longueur au repos.

#### Solution

À temps fixé, l'élément déformé a pour longueur $\mathrm ds=\sqrt{1+(\partial_x y)^2}\,\mathrm dx$. Pour $|\partial_x y|\ll1$, le développement de la racine donne l'allongement $\delta(x)=\mathrm ds-\mathrm dx$ au premier ordre non nul,

$$\boxed{\delta(x)\simeq\frac12(\partial_x y)^2\,\mathrm dx.}$$

En intégrant sur la lame et en remplaçant $y$ par sa forme harmonique,

$$\boxed{\Delta(t)\simeq\frac12\cos^2(\omega t)\int_0^L Y'(x)^2\,\mathrm dx.}$$

Un test de symétrie permet de prévoir cet ordre. Retourner la lame déformée en changeant $y$ en $-y$ conserve toutes les longueurs. Un allongement proportionnel à la première puissance de la pente changerait de signe dans cette opération.

### Q23

> [!INDICATION]
> Comparer le travail nécessaire pour allonger un élément déjà sous tension constante à celui qu'il faudrait pour étirer un ressort initialement détendu.

#### Solution

La tension $T$ est déjà présente lorsque la lame est droite. La variation d'énergie pour un allongement élémentaire $\mathrm d\Delta$ est $T\,\mathrm d\Delta$. On prend l'état rectiligne pour référence. L'énergie de tension vaut alors $T\Delta$, soit à l'ordre retenu

$$\boxed{E_{\mathrm{tension}}(t)=\frac{T}{2}\cos^2(\omega t)\int_0^L Y'(x)^2\,\mathrm dx.}$$

Elle est négative en compression, ce qui diminue l'effet de rappel.

> [!PIEGE]
> Le facteur $1/2$ provient ici de la géométrie de Q22. Intégrer une force constante n'en apporte aucun autre. Une tension supplémentaire proportionnelle à l'allongement produirait une énergie en $\Delta^2$, donc d'ordre quatre en amplitude.

### Q24

> [!INDICATION]
> Pour une petite rotation relative des deux sections, comparer les arcs décrits par le plan central et par une tranche située à la cote $u$.

> [!INDICATION]
> Utiliser l'énergie d'un ressort de raideur $\kappa$ pour chaque tranche, puis sommer sur les deux moitiés de l'épaisseur.

#### Solution

On repère une tranche par sa distance algébrique $u$ au plan central. Les arcs des deux fibres ont le même angle $\mathrm d\theta$ et leurs rayons diffèrent de $|u|$. La variation de longueur due à la seule courbure a donc pour module $|u\,\mathrm d\theta|$. Avec la raideur $Eb\,\mathrm du/\mathrm dx$, la somme des énergies élastiques vaut

$$\mathrm dE_{\mathrm{courbure}}=\frac{Eb(\mathrm d\theta)^2}{2\,\mathrm dx}\int_{-h/2}^{h/2}u^2\,\mathrm du.$$

L'intégrale vaut $h^3/12$, d'où

$$\boxed{\mathrm dE_{\mathrm{courbure}}=\frac{Ebh^3}{24}\frac{(\mathrm d\theta)^2}{\mathrm dx}.}$$

> [!METHODE]
> Au-dessus et au-dessous du plan central, les allongements sont de signes contraires. Leurs énergies s'ajoutent car elles dépendent du carré de l'allongement. Les tranches les plus éloignées du centre contribuent ainsi le plus à la rigidité en flexion.

### Q25

> [!INDICATION]
> La section reste perpendiculaire à la fibre centrale. Relier sa rotation à la variation de l'angle de la tangente à la courbe de cette fibre.

#### Solution

L'angle de la tangente avec l'horizontale vérifie $\tan\theta=\partial_x y$. Aux petites pentes, la rotation relative des sections voisines est donc, au signe d'orientation près,

$$\mathrm d\theta\simeq\partial_x^2y\,\mathrm dx.$$

En reportant dans Q24 et en sommant sur $x$, on obtient

$$\boxed{E_{\mathrm{courbure}}(t)=\frac B2\int_0^L\bigl(\partial_x^2y(x,t)\bigr)^2\,\mathrm dx.}$$

La rigidité de flexion vaut

$$\boxed{B=\frac{Ebh^3}{12}.}$$

**Contrôle des dimensions.** La dérivée seconde d'un déplacement par rapport à une longueur est homogène à l'inverse d'une longueur. L'intégrale est donc en $\mathrm{m^{-1}}$, tandis que $B$ est en $\mathrm{N\,m^2}$. Le produit est bien une énergie. À largeur constante, doubler l'épaisseur multiplie $B$ par huit.

### Q26

> [!INDICATION]
> Écrire l'énergie totale comme la somme d'un terme en sinus carré et d'un terme en cosinus carré. Comparer deux instants séparés d'un quart de période.

> [!INDICATION]
> Une fois la pulsation au carré obtenue, extraire la racine positive en mettant le terme de flexion en facteur. Quelle combinaison sans dimension doit rester petite ?

#### Solution

Posons, pour alléger l'écriture,

$$J_0=\int_0^L Y^2\,\mathrm dx,$$

$$J_1=\int_0^L (Y')^2\,\mathrm dx,$$

$$J_2=\int_0^L (Y'')^2\,\mathrm dx.$$

À $t=0$, la lame est immobile et son énergie potentielle est $(BJ_2+TJ_1)/2$. Un quart de période plus tard, elle est droite et son énergie cinétique est $M\omega^2J_0/(2L)$. La conservation de l'énergie du mode libre impose

$$\frac ML\omega^2J_0=BJ_2+TJ_1.$$

Pour un profil modal tenu fixe, à un facteur d'amplitude près, il vient

$$\boxed{\omega^2=\omega_0^2+\beta T.}$$

$$\boxed{\omega_0=\sqrt{\frac{BLJ_2}{MJ_0}}.}$$

$$\boxed{\beta=\frac{LJ_1}{MJ_0}.}$$

Si la charge modifie sensiblement la forme du mode, les rapports d'intégrales dépendent eux-mêmes de $T$. On néglige cette variation dans le modèle retenu. Il faut rester sur la branche stable, avec $BJ_2+TJ_1>0$. Pour $|\beta T|\ll\omega_0^2$, le développement de la racine donne la relation (1) au premier ordre,

$$\boxed{\omega\simeq\omega_0+\alpha T.}$$

$$\boxed{\alpha=\frac{\beta}{2\omega_0}.}$$

**Deux approximations distinctes.** Les petites pentes ont permis de ne garder que les énergies quadratiques en amplitude. La faible charge permet maintenant de développer $\sqrt{1+\beta T/\omega_0^2}$. Une lame peut vibrer avec une très petite amplitude tout en étant soumise à une charge axiale importante.

> [!METHODE]
> Avant de remplacer le profil par une fonction précise, examiner les signes. Les trois intégrales sont positives pour ce mode de flexion. La traction accroît donc la pulsation, la compression la réduit, et une pulsation qui tend vers zéro signale une perte de stabilité.

### Q27

> [!INDICATION]
> Poser $q=2\pi/L$. Vérifier les conditions aux deux encastrements, puis dériver deux fois le profil proposé.

> [!INDICATION]
> Utiliser les valeurs moyennes du cosinus et de son carré sur une période complète. Dans $J_0$, conserver aussi le carré du terme constant.

#### Solution

Avec $q=2\pi/L$, le profil $Y=Y_0(1-\cos qx)$ et sa pente s'annulent aux deux extrémités. Les dérivées sont $Y'=qY_0\sin qx$ et $Y''=q^2Y_0\cos qx$. Sur $[0,L]$, le cosinus est de moyenne nulle et les carrés du sinus et du cosinus ont pour moyenne $1/2$. On trouve

$$J_0=\frac32LY_0^2,$$

$$J_1=\frac12Lq^2Y_0^2,$$

$$J_2=\frac12Lq^4Y_0^2.$$

Dans l'approximation du profil proposé, Q26 donne après simplification de l'amplitude

$$\boxed{\omega_0=4\pi^2\sqrt{\frac{B}{3ML^3}}.}$$

Le coefficient de $T$ dans $\omega^2$ est $\beta=4\pi^2/(3ML)$. On en déduit

$$\boxed{\alpha=\frac12\sqrt{\frac{L}{3MB}}.}$$

Pour effectuer la simplification en gardant $q$, les deux rapports utiles sont $J_2/J_0=q^4/3$ et $J_1/J_0=q^2/3$. Le premier intervient sous une racine dans $\omega_0$. Les facteurs $q^2$ disparaissent donc dans le quotient qui définit $\alpha$.

> [!PIEGE]
> L'amplitude au milieu de la lame vaut $2Y_0$. Le paramètre $Y_0$ doit disparaître du résultat final, comme toute normalisation arbitraire d'un mode de vibration linéaire.

### Q28

> [!INDICATION]
> Séparer les conversions de la masse de la lame et de celle de la masse d'épreuve. Identifier celle qui fixe la fréquence à vide et celle qui détermine la tension appliquée.

> [!INDICATION]
> Passer des pulsations aux fréquences aussi bien pour le mode au repos que pour sa variation. Préciser si tout l'effort est appliqué à la lame considérée.

#### Solution

On a $M=10^{-8}\,\mathrm{kg}$ et $L=2\times10^{-3}\,\mathrm m$. Avec $b=30\,\mathrm{\mu m}$ et $h=60\,\mathrm{\mu m}$, Q25 redonne la rigidité fournie $B=5{,}4\times10^{-8}\,\mathrm{N\,m^2}$. La fréquence fondamentale à vide est

$$f_0=2\pi\sqrt{\frac{B}{3ML^3}}.$$

$$\boxed{f_0\simeq9\times10^4\,\mathrm{Hz}.}$$

La formule de Q27 pour la sensibilité en pulsation donne

$$\boxed{\alpha\simeq6\times10^5\,\mathrm{rad\,s^{-1}\,N^{-1}}.}$$

**Calcul sans calculatrice.** Le quotient $B/(3ML^3)$ vaut $2{,}25\times10^8\,\mathrm{s^{-2}}$. Sa racine vaut $1{,}5\times10^4\,\mathrm{s^{-1}}$. Pour le second calcul, le rapport $\alpha/\omega_0$ se simplifie en $L^2/(8\pi^2B)$, ce qui permet de vérifier l'ordre de grandeur de la sensibilité.

La masse d'épreuve est $m=10^{-5}\,\mathrm{kg}$. Pour la lame du VIA soumise à tout l'effort de traction, $T=mg$ vaut $10^{-4}\,\mathrm N$. La variation de fréquence est

$$\Delta f\simeq\frac{\alpha mg}{2\pi}.$$

$$\boxed{\Delta f\simeq+9\,\mathrm{Hz}.}$$

Le signe s'inverse en compression. Le rapport $|\beta T|/\omega_0^2$ est de l'ordre de $2\times10^{-4}$, ce qui justifie la linéarisation. Dans le montage à **deux** lames identiques de Q19, chacune subirait la moitié de l'effort en valeur absolue. Les décalages individuels seraient alors environ $+4\,\mathrm{Hz}$ et $-4\,\mathrm{Hz}$, pour un écart de $9\,\mathrm{Hz}$ calculé avant arrondi.

> [!METHODE]
> Conserver les valeurs intermédiaires jusqu'à la dernière opération. On peut aussi former directement le rapport $\Delta f/f_0$ en divisant la variation de pulsation par la pulsation au repos. Le facteur $2\pi$ se simplifie et l'on retrouve un décalage relatif voisin de $10^{-4}$.

## IV — Gyromètre laser

On suit d'abord deux fronts d'onde lors d'une réflexion sur un miroir mobile. On applique ensuite le résultat aux deux sens de parcours du carré, dans le référentiel du laboratoire. L'optique de la séparatrice intervient deux fois, au départ puis au retour.

**Rappel de cours.** Dans le vide, un front d'onde plane est perpendiculaire à la direction de propagation. La distance entre deux fronts se mesure selon cette direction. La longueur d'onde et la pulsation sont liées par $\lambda\omega=2\pi c$. Deux ondes cohérentes qui se superposent s'additionnent en amplitude avant le calcul de l'intensité.

### Q29

> [!INDICATION]
> Placer l'origine au premier point d'impact et projeter sur la normale au miroir. Quelle distance sépare alors le point $A_2$ du plan du miroir ?

#### Solution

Comme sur la figure 6, on oriente la normale $\vec n$ du miroir vers le faisceau incident et on note $v_\perp=\vec v\cdot\vec n$, positif quand le miroir s'approche. À $t_1=0$, le point $A_2$ est à la distance normale $d\cos\theta$ du miroir. Sa vitesse normale est $-c\cos\theta$. La rencontre a lieu lorsque

$$d\cos\theta-ct_2\cos\theta=v_\perp t_2.$$

Ainsi,

$$\boxed{t_2=\frac{d\cos\theta}{c\cos\theta+v_\perp}.}$$

> [!PIEGE]
> Le point $A_2$ repéré sur le rayon arrive à un instant qui dépend de la projection de sa vitesse. Il faut projeter aussi la séparation initiale. À miroir fixe, on retrouve la durée $d/c$ quel que soit l'angle.

### Q30

> [!INDICATION]
> À un instant commun, par exemple $t_2$, repérer le point déjà réfléchi et celui qui vient juste de rencontrer le miroir.

> [!INDICATION]
> Projeter le vecteur qui relie ces deux points sur la direction réfléchie. Le déplacement entre les deux impacts est porté par la droite du rayon incident.

#### Solution

Notons $H_1$ et $H_2$ les points d'impact. Dans la base de la figure 6, normale vers la droite et tangente vers le haut, la direction du rayon incident remonté vers la source est $\vec p=(\cos\theta,\sin\theta)$. La direction réfléchie est $\vec u_r=(\cos\theta,-\sin\theta)$ dans l'approximation de l'énoncé.

À $t_2$, le premier point a parcouru $ct_2$ à partir de $H_1$ selon $\vec u_r$. Le second est en $H_2$, avec

$$\overrightarrow{H_1H_2}=(d-ct_2)\vec p.$$

La distance entre les fronts est la projection de $\overrightarrow{A_2A_1}$ sur $\vec u_r$. Comme $\vec p\cdot\vec u_r=\cos(2\theta)$,

$$d'=ct_2-(d-ct_2)\cos(2\theta).$$

En utilisant $(d-ct_2)\cos\theta=v_\perp t_2$ et l'identité $1+\cos(2\theta)=2\cos^2\theta$, il vient

$$d'=d-2v_\perp t_2\cos\theta.$$

Après substitution de Q29,

$$\boxed{d'=d\left(1-\frac{2v_\perp\cos^2\theta}{c\cos\theta+v_\perp}\right).}$$

**Lecture géométrique.** À l'instant de la seconde réflexion, les deux points marqués sur les fronts réfléchis ne sont en général plus sur le même rayon. Mesurer la longueur du segment qui les relie donnerait une distance oblique. Sa projection seule représente la séparation des plans d'onde.

> [!METHODE]
> Contrôler le résultat en incidence normale. Pendant le temps qui sépare les deux impacts, le miroir s'est avancé de $v_\perp t_2$. La réduction d'espacement est alors le double de cette avance, effet caractéristique d'une réflexion.

### Q31

> [!INDICATION]
> Prendre deux fronts successifs de même phase. Quelle grandeur représente leur séparation après la réflexion ?

#### Solution

Deux fronts de même phase séparés d'une longueur d'onde subissent la même phase de réflexion dans les conditions du problème. En prenant $d=\lambda$ dans Q30, on obtient

$$\boxed{\lambda'=\lambda\left(1-\frac{2v_\perp\cos^2\theta}{c\cos\theta+v_\perp}\right).}$$

Un miroir qui s'approche raccourcit la longueur d'onde.

À incidence normale, la fraction $\lambda'/\lambda$ se réduit à $(c-v_\perp)/(c+v_\perp)$. À incidence oblique, la formule obtenue utilise la loi de réflexion approchée du sujet. On n'en retiendra que le premier ordre en vitesse.

### Q32

> [!INDICATION]
> Développer d'abord le rapport des longueurs d'onde à angle fixé. Utiliser ensuite l'invariance de la célérité dans le vide pour passer au rapport des pulsations.

#### Solution

À angle fixé, hors incidence rasante, le numérateur de la correction est déjà du premier ordre en $v_\perp/c$. On peut donc y remplacer le dénominateur par $c\cos\theta$ à cet ordre. Il vient

$$\frac{\lambda'}{\lambda}\simeq1-\frac{2v_\perp\cos\theta}{c}.$$

Puisque $\omega'/\omega_\ell=\lambda/\lambda'$, le développement de l'inverse donne

$$\boxed{\omega'\simeq\omega_\ell\left(1+\frac{2v_\perp\cos\theta}{c}\right).}$$

> [!PIEGE]
> L'approche du miroir réduit la longueur d'onde et augmente la pulsation. Pour une même surface, le signe de la vitesse normale pertinente s'inverse quand l'onde arrive sur l'autre face.

### Q33

> [!INDICATION]
> Penser au changement de hauteur d'un son au passage d'une source, puis à une mesure de vitesse par réflexion.

#### Solution

Il s'agit de l'**effet Doppler**, ici en réflexion. On l'entend lorsqu'une sirène paraît plus aiguë à l'approche du véhicule et plus grave après son passage. En **échographie Doppler**, le décalage de fréquence des ultrasons rétrodiffusés par les globules rouges renseigne sur la composante de leur vitesse suivant le faisceau.

Le signe du décalage renseigne sur le sens du mouvement projeté. Un mouvement purement tangent au plan d'un miroir idéal ne déplace pas ce plan. Cette observation permet de simplifier l'étude du carré.

### Q34

> [!INDICATION]
> Suivre chaque trajet de la figure 7 jusqu'au détecteur en distinguant transmissions et réflexions sur la séparatrice.

> [!INDICATION]
> Examiner aussi le port de retour vers le laser. Sur quelle face de la lame chacun des deux faisceaux qui repartent vers le laser s'est-il réfléchi ? Utiliser la conservation de la puissance.

#### Solution

On note $S$ la séparatrice, au sommet inférieur droit du carré. On la suppose idéale, réciproque et sans pertes. Les deux faisceaux ont la même polarisation. Les deux parcours jusqu'au détecteur sont

| Sens | Départ de $S$ | Ordre des miroirs | Retour sur $S$ vers le détecteur |
|---|---|---|---|
| Trigonométrique | Réflexion | $M_3,M_2,M_1$ | Réflexion sur l'autre face |
| Antitrigonométrique | Transmission | $M_1,M_2,M_3$ | Transmission |

Chacune des contributions isolées à un port de sortie a l'intensité $I_0/4$. **Vers le laser**, chaque trajet comporte une transmission et une réflexion sur la même face de $S$. Les deux trajets ont la même longueur et comportent les mêmes trois réflexions sur les miroirs. Les amplitudes de retour s'ajoutent donc en phase, donnant une intensité $4(I_0/4)$, soit $I_0$.

Par conservation de l'énergie, **le port du photodétecteur est sombre au repos**,

$$\boxed{I_{\mathrm{det}}(0)=0.}$$

**Vérification par les amplitudes.** On peut choisir comme coefficients de transmission $1/\sqrt 2$ dans les deux sens et comme coefficients de réflexion $1/\sqrt 2$ et $-1/\sqrt 2$ sur les deux faces. Ce choix conserve la puissance pour toute superposition des deux entrées. Vers le détecteur, le produit des deux coefficients de réflexion vaut alors $-1/2$, celui des deux transmissions $+1/2$. À phase de propagation égale, la somme s'annule.

> [!PIEGE]
> Les deux contributions proviennent du même laser. Additionner leurs intensités effacerait les interférences. Attribuer la même phase aux deux réflexions et aux deux transmissions combinées donnerait deux sorties brillantes à la fois, en contradiction avec le bilan de puissance.

### Q35

> [!INDICATION]
> À chaque sommet, construire la vitesse du point du solide en rotation autour de $O$. Comparer cette vitesse à la direction de la surface optique locale.

#### Solution

Pour tout sommet $P$, la vitesse est $\vec v_P=\Omega\vec e_z\times\overrightarrow{OP}$. Les trois miroirs ont une normale radiale et se déplacent donc dans leur plan au point d'incidence. Sur la figure 7, la séparatrice est orientée selon la droite $(OS)$. Sa vitesse est normale à sa surface,

$$\vec v_S=\frac{\Omega a}{2}(\vec e_x+\vec e_y).$$

**Seules les réflexions sur la séparatrice** produisent un décalage Doppler au premier ordre. Une transmission dans la même direction à travers la lame idéale ne change pas la pulsation.

La différence d'orientation se vérifie en comparant les deux sommets du bas. La vitesse de $M_1$ est dirigée vers la droite et le bas pour $\Omega>0$, le long de son miroir. La vitesse de $S$ est dirigée vers la droite et le haut, perpendiculairement à la lame.

### Q36

> [!INDICATION]
> Identifier l'onde que la séparatrice réfléchit à la première rencontre. Pour cette onde, calculer la vitesse normale signée et l'angle d'incidence.

#### Solution

Le faisceau incident arrive de la droite selon $-\vec e_x$. L'onde transmise part vers $M_1$ dans le sens antitrigonométrique. L'onde réfléchie part vers $M_3$ dans le sens trigonométrique. Pour celle-ci, la normale dirigée vers l'incident est $(\vec e_x+\vec e_y)/\sqrt2$. Ainsi $v_\perp=\Omega a/\sqrt2$ et $\theta=\pi/4$.

Le facteur $2v_\perp\cos\theta/c$ vaut $\Omega a/c$. Les miroirs ne changeant plus la pulsation, on a sur tout le tour, au premier ordre,

$$\boxed{\omega_t\simeq\omega_L\left(1+\frac{\Omega a}{c}\right).}$$

$$\boxed{\omega_a=\omega_L.}$$

> [!METHODE]
> Pour fixer le signe, dessiner le déplacement de la séparatrice dans le laboratoire. À rotation positive, sa vitesse a une composante opposée au sens de propagation du faisceau incident. L'onde réfléchie est donc décalée vers les hautes fréquences. La pulsation de référence $\omega_L$ est déjà celle du faisceau incident dans le laboratoire.

### Q37

> [!INDICATION]
> Utiliser le nombre d'onde de chaque faisceau sur le périmètre du carré. Écarter les phases de réflexion communes et annoncer le signe choisi pour le retard de phase.

#### Solution

On compte positivement le retard de propagation, avec une onde écrite $\cos(\omega t-\varphi)$. La propagation sur une longueur $\ell$ apporte $\omega\ell/c$. Pour le trajet carré de longueur $4a$, à la phase commune des trois miroirs près, Q36 donne

$$\boxed{\varphi_t\simeq\frac{4a\omega_L}{c}\left(1+\frac{\Omega a}{c}\right).}$$

$$\boxed{\varphi_a=\frac{4a\omega_L}{c}.}$$

La différence $\Delta\varphi=\varphi_t-\varphi_a$ vaut donc

$$\Delta\varphi\simeq\frac{4a^2\Omega\omega_L}{c^2}.$$

Comme cette différence est déjà du premier ordre en vitesse, on peut y utiliser $\omega_L\simeq2\pi c/\lambda$ à l'ordre zéro. Ainsi,

$$\boxed{\Delta\varphi\simeq\frac{8\pi a^2\Omega}{\lambda c}.}$$

**Origine de la dépendance en aire.** Un facteur $a$ provient de la vitesse de la séparatrice et l'autre de la longueur du tour. Le résultat fait intervenir l'aire du carré. Inverser la rotation change le signe du déphasage. Choisir la phase de l'onde à temps fixé plutôt que son retard changerait également le signe des phases indiquées.

> [!PIEGE]
> Dans la méthode demandée, on garde le trajet carré et on utilise les deux pulsations de Q36. Ajouter à ce calcul un déphasage de Sagnac obtenu séparément par une différence de temps de parcours compterait deux fois le même effet.

### Q38

> [!INDICATION]
> Reprendre le tableau de Q34 au second passage. Pour le rayon réfléchi, comparer la normale de la face d'arrivée à celle utilisée au premier passage.

> [!INDICATION]
> Combiner les deux amplitudes avec le déphasage de propagation. La valeur obtenue en l'absence de rotation permet de contrôler le signe du terme d'interférence.

#### Solution

L'onde antitrigonométrique arrive de $M_3$ et traverse $S$ sans décalage. L'onde trigonométrique arrive de $M_1$ selon $+\vec e_x$ et se réfléchit sur l'autre face. La vitesse normale signée est alors $-\Omega a/\sqrt2$. En posant $\epsilon=\Omega a/c$, la pulsation de cette onde vers le détecteur est

$$\omega_{t,\mathrm{sortie}}\simeq\omega_L(1+\epsilon)(1-\epsilon).$$

Au premier ordre, **les deux ondes sortent à la pulsation $\omega_L$**. Leur différence de phase est donc constante. La séparatrice apporte l'opposition de phase au repos établie en Q34. Pour des intensités individuelles $I_0/4$, la formule des interférences donne

$$I_{\mathrm{det}}=\frac{I_0}{2}\bigl(1-\cos\Delta\varphi\bigr).$$

Avec le déphasage de Q37,

$$\boxed{I_{\mathrm{det}}\simeq I_0\sin^2\left(\frac{4\pi a^2\Omega}{\lambda c}\right).}$$

Le port de retour vers le laser donne la loi complémentaire en cosinus carré. La somme vaut $I_0$. Au détecteur, le signal s'annule bien pour $\Omega=0$ et atteint $I_0$ pour un déphasage de propagation de $\pi$.

> [!PIEGE]
> Les pulsations diffèrent pendant le parcours, puis elles coïncident à la sortie. Il n'y a donc pas de battements au photodétecteur. La loi obtenue est paire en $\Omega$. À lui seul, ce montage ne distingue pas les deux sens de rotation.

### Q39

> [!INDICATION]
> En translation uniforme, tous les éléments ont le même vecteur vitesse. Écrire le décalage en réflexion avec la différence des vecteurs unitaires de propagation sortant et entrant.

> [!INDICATION]
> Additionner les décalages jusqu'à un côté donné. Comparer ensuite l'ensemble des quatre directions rencontrées par chaque onde.

#### Solution

Soit $\vec V$ la vitesse de translation commune, supposée constante pendant un tour. Pour une réflexion de direction incidente $\vec u_i$ et de direction finale $\vec u_f$, la loi de Descartes donne $\vec u_f-\vec u_i=2\cos\theta\,\vec n$, avec la normale dirigée vers l'incident. D'après Q32, au premier ordre,

$$\frac{\delta\omega}{\omega_L}\simeq\frac{\vec V\cdot(\vec u_f-\vec u_i)}{c}.$$

Cette écriture donne aussi zéro en transmission directe. Les différences de directions successives se télescopent. Depuis la direction initiale $\vec u_0=-\vec e_x$, la pulsation sur un côté de direction $\vec u$ vaut donc

$$\omega(\vec u)\simeq\omega_L\left[1+\frac{\vec V\cdot(\vec u-\vec u_0)}{c}\right].$$

Chaque onde parcourt une fois chacune des quatre directions $\pm\vec e_x$ et $\pm\vec e_y$ sur la même longueur $a$. La somme des quatre phases est identique dans les deux sens. La direction finale vers le détecteur est commune, donc la pulsation finale l'est aussi. On retrouve **la sortie sombre de Q34**, avec $I_{\mathrm{det}}=0$.

**Exemple selon $Ox$.** Prenons $\vec V=V\vec e_x$. Le tableau donne pour chaque sens le décalage relatif sur les quatre côtés, exprimé en unités de $V/c$, à partir du premier passage sur la séparatrice.

| Sens | Premier côté | Deuxième côté | Troisième côté | Quatrième côté | Somme |
|---|---|---|---|---|---|
| Trigonométrique | 1 | 2 | 1 | 0 | 4 |
| Antitrigonométrique | 0 | 1 | 2 | 1 | 4 |

La direction de sortie est $-\vec e_y$ pour les deux ondes, donc leur décalage relatif final commun est $V/c$. Les décalages locaux sont bien présents, mais ils n'introduisent aucun retard différentiel.

> [!METHODE]
> Au premier ordre, les petites variations relatives de fréquence s'ajoutent. Le raisonnement par différences de directions fonctionne en translation parce que la vitesse est commune à toutes les surfaces. En rotation, elle change d'un sommet à l'autre.

### Q40

> [!INDICATION]
> Dans le déphasage du carré, reconnaître la grandeur géométrique qui est multipliée par la vitesse angulaire. Que devient-elle pour plusieurs tours enroulés dans le même sens ?

#### Solution

La formule de Q37 fait intervenir l'aire orientée $a^2$ de la boucle. Pour une spire circulaire de rayon $R$ normale à l'axe, on remplace cette aire par $\pi R^2$. Les déphasages de $N$ spires de même orientation s'ajoutent. La loi de Sagnac adaptée à la bobine est

$$\Delta\varphi\simeq\frac{8\pi\Omega N\pi R^2}{\lambda c}.$$

Pour une longueur enroulée $\ell=2\pi RN$, cela donne

$$\boxed{\Delta\varphi\simeq\frac{4\pi\Omega R\ell}{\lambda c}.}$$

La fibre multiplie par $N$ **la sensibilité du déphasage à la rotation** par rapport à une seule spire de même rayon, tout en gardant un faible encombrement. C'est l'aire cumulée qui compte. Des spires parcourues avec des orientations opposées se compenseraient.

**Pourquoi peut-on passer du carré au cercle ?** Dans le modèle de rayons de l'énoncé, approchons une boucle plane par un polygone de sommets $P_i$ en rotation. Le long d'un segment de direction $\vec u_i$ et de longueur $\ell_i$, la projection de la vitesse d'entraînement sur $\vec u_i$ reste constante, car la différence des vitesses aux extrémités est orthogonale au segment.

D'après la formule de réflexion de Q39 appliquée avec la vitesse locale, le changement de pulsation à un sommet est proportionnel à la différence de ces projections sur les deux côtés voisins. En additionnant les changements depuis l'entrée, les projections intermédiaires s'éliminent. À la phase commune aux deux parcours près, le côté issu de $P_i$ apporte donc

$$\delta\varphi_i\simeq\frac{\omega_L}{c^2}\ell_i\vec v_{P_i}\cdot\vec u_i.$$

Le produit qui intervient dans cette expression se réécrit à l'aide de la vitesse de rotation,

$$\ell_i\vec v_{P_i}\cdot\vec u_i=\Omega\vec e_z\cdot\bigl(\overrightarrow{OP_i}\times\overrightarrow{OP_{i+1}}\bigr).$$

Le produit vectoriel projeté représente deux fois l'aire orientée du triangle $OP_iP_{i+1}$. La somme fait intervenir deux fois l'aire de la boucle et change de signe dans l'autre sens. La différence des deux phases vaut ainsi $4\omega_L\Omega\mathcal A/c^2$ pour une aire $\mathcal A$. Le passage à un grand nombre de côtés justifie le remplacement de l'aire du carré par celle du disque dans l'adaptation demandée.

### Q41

> [!INDICATION]
> Convertir en mètres le rayon, la longueur de fibre et la longueur d'onde. Employer directement la formule avec la longueur enroulée pour éviter d'arrondir le nombre de tours.

#### Solution

On prend $\ell=10^3\,\mathrm m$, $R=10^{-1}\,\mathrm m$ et $\lambda=8\times10^{-7}\,\mathrm m$. Pour $\Omega=1\,\mathrm{rad\,s^{-1}}$, Q40 donne

$$\Delta\varphi\simeq\frac{4\pi\times10^{-1}\times10^3}{(8\times10^{-7})(3\times10^8)}\,\mathrm{rad}.$$

Il vient, dans la convention de retard positif de Q37,

$$\boxed{\varphi_t-\varphi_a\simeq5\,\mathrm{rad}.}$$

> [!METHODE]
> L'aire cumulée est $\ell R/2$, soit $50\,\mathrm{m^2}$. On peut donc contrôler le calcul avec la formule en aire. La phase accumulée est ici de plusieurs radians malgré la petitesse du rapport entre la vitesse de la fibre et celle de la lumière.

## Bilan

**Ce que mesure chaque capteur**

| Dispositif | Grandeur lue | Contrôle physique |
|---|---|---|
| Masse et ressort | Position stationnaire | En chute libre, la position revient au centre. |
| Deux électrodes fixes | Potentiel de la mobile | Au centre, le potentiel et la résultante électrique sont nuls. Hors du centre, seule la résultante reste nulle. |
| Lames vibrantes | Différence de fréquences | Une traction élève la fréquence, une compression l'abaisse. |
| Gyromètre | Intensité liée au déphasage | Une translation commune conserve la sortie sombre. Une rotation change le déphasage en proportion de l'aire cumulée. |

**Méthodes à réutiliser**

- **Q2 à Q10.** Séparer équilibre et transitoire. Identifier le mode le plus lent avant d'optimiser la réponse. S'entraîner à refaire les deux tracés de mémoire à partir des seules racines caractéristiques.
- **Q12 à Q18.** Distinguer le champ total qui fixe une tension du champ extérieur qui exerce une force sur une armature. Vérifier si le circuit impose une tension ou une charge.
- **Q21 à Q28.** Conserver le premier ordre non nul de chaque énergie. Pour retrouver la fréquence propre, comparer les deux instants où l'énergie est entièrement cinétique ou entièrement potentielle. Vérifier que l'amplitude arbitraire s'élimine.
- **Q29 à Q41.** Projeter les déplacements sur les directions de propagation et suivre les deux trajets séparément jusqu'à la recombinaison. En cas de doute sur la phase à la séparatrice, calculer aussi la puissance renvoyée vers le laser.

Pour réviser, les calculs de Q6, Q14, Q26 et Q38 font intervenir quatre choix décisifs, respectivement le mode qui fixe la durée, le champ qui agit sur une charge, les termes d'énergie à conserver et les amplitudes qui interfèrent.
