# Mines-Ponts PSI — Physique 1 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment un dipôle peut-il dissiper de l'énergie comme un résistor et garder une information quand on coupe le courant ? Le sujet répond à cette question en distinguant la loi électrique aux bornes du dipôle et la loi d'évolution d'une grandeur interne.

- **Partie I, Q1–Q18.** Le carré de l'électrocinétique introduit la relation flux–charge. On apprend à lire une hystérésis, puis on repart de la dynamique d'un porteur pour préciser quand un conducteur se comporte réellement comme un résistor.
- **Partie II, Q19–Q23.** Le diagramme de Moody permet de passer d'une chute de pression à une résistance hydraulique. La difficulté est de préciser ce qu'il faut ajouter à un tuyau de diamètre variable pour qu'il ait une mémoire.
- **Partie III, Q24–Q29.** Deux zones en série occupent un même film. Leur proportion change avec le courant : l'intégration d'une équation de dérive suffit à prévoir la memristance.

**Organisation possible des 3 heures, sans calculatrice :** environ 90 minutes pour la partie I, 35 pour la partie II, 45 pour la partie III et 10 pour la relecture. Les questions de lois de circuit (Q1–Q6), de puissance (Q16–Q18) et de résistances en série (Q24) restent accessibles indépendamment de la lecture des graphes. Les points qui demandent le plus de soin sont le signe de Faraday, le passage de la conductivité complexe à l'impédance, et le domaine de validité du modèle du film.

## Partie I — Généralités sur les memristors

**I.A. — Le quatrième dipôle**

On utilise quatre grandeurs, mais seulement deux mesures aux bornes du dipôle : le courant et la tension. La charge et le flux gardent respectivement la trace de leurs intégrales temporelles. Il importe donc de fixer leurs valeurs initiales.

### Q1
> [!INDICATION]
> Pour chaque composant, chercher d'abord deux grandeurs proportionnelles, sans dérivée temporelle. Dans le cas de la bobine, prendre le flux lié à l'ensemble des spires.

#### Solution

Le condensateur porte des charges opposées sur ses deux armatures. Si $u$ est le potentiel de l'armature d'entrée du courant moins celui de l'autre armature, la charge de la première vaut $q=Cu$. Le résistor obéit à la loi d'Ohm. Enfin, le flux propre d'une bobine linéaire est proportionnel au courant qui le produit.

| Repère | Loi de proportionnalité | Coefficient |
|---|---|---|
| 1 | $q=Cu$ | capacité en farads, $\mathrm{C\,V^{-1}}$ |
| 2 | $u=Ri$ | résistance en ohms, $\mathrm{V\,A^{-1}}$ |
| 3 | $\phi=Li$ | inductance en henrys, $\mathrm{Wb\,A^{-1}}$ |

> [!METHODE]
> Pour reconstruire le carré, placer $u$ et $i$ aux deux extrémités de l'arête du résistor. La charge doit ensuite être voisine de la tension par l'arête du condensateur, et le flux voisin du courant par celle de la bobine.

### Q2
> [!INDICATION]
> Pour le courant, raisonner en charge traversant une section orientée pendant une courte durée. Pour la tension, appliquer le théorème de Stokes à Maxwell-Faraday sur un contour fixe.

> [!INDICATION]
> Identifier le sens de la force électromotrice induite avant de passer à une tension en convention récepteur.

#### Solution

Le courant compte positivement les charges positives qui traversent la section dans le sens choisi. Par définition,

$$\boxed{i=\frac{\mathrm dq}{\mathrm dt}}$$

Dans le cas magnétique, orientons la surface par la règle de la main droite associée au contour. L'équation locale est $\operatorname{rot}\vec E=-\partial\vec B/\partial t$. Pour un circuit fixe, on peut dériver le flux sous le signe d'intégration :

$$\begin{aligned}
\mathcal E_{\mathrm{ind}}&=\oint \vec E\cdot\mathrm d\vec\ell\\
&=\int_\Sigma \operatorname{rot}\vec E\cdot\mathrm d\vec S\\
&=-\frac{\mathrm d\phi}{\mathrm dt}.
\end{aligned}$$

Pour un enroulement idéal, la tension réceptrice compense la f.é.m. d'auto-induction. On obtient **$u=\mathrm d\phi/\mathrm dt$**, ce qui redonne bien la tension $L\,\mathrm di/\mathrm dt$ d'une bobine d'inductance constante.

> [!PIEGE]
> Maxwell-Faraday concerne une circulation sur un contour fermé. Il ne dit pas que la tension d'un résistor en courant continu est la dérivée de son flux magnétique propre. Dans la théorie des memristors, le « flux » aux bornes d'un dipôle est, plus généralement, la variable de circuit construite par intégration de sa tension.

### Q3
> [!INDICATION]
> Séparer les arêtes qui décrivent un composant et les diagonales qui expriment une évolution au cours du temps.

#### Solution

Pour une loi $x=ky$ à coefficient constant, on a $\mathrm dx=k\,\mathrm dy$. Cela donne les trois premières lignes. Pour les deux dernières, on isole la variation pendant un intervalle $\mathrm dt$.

| Numéro | Relation | Origine |
|---|---|---|
| 1 | $\mathrm dq=C\,\mathrm du$ | condensateur |
| 2 | $\mathrm du=R\,\mathrm di$ | résistor |
| 3 | $\mathrm d\phi=L\,\mathrm di$ | bobine |
| 4 | $\mathrm dq=i\,\mathrm dt$ | définition du courant |
| 5 | $\mathrm d\phi=u\,\mathrm dt$ | variable de flux |

Il reste précisément la paire $(q,\phi)$ qui n'est reliée par aucune de ces cinq relations.

### Q4
> [!INDICATION]
> Ramener l'unité du flux et celle de la charge à des produits faisant intervenir la seconde. Vérifier ensuite l'identification en dérivant une fonction composée.

#### Solution

Une variation de flux est une tension intégrée dans le temps, en $\mathrm{V\,s}$. Une variation de charge est un courant intégré dans le temps, en $\mathrm{A\,s}$. Le rapport des deux a donc l'unité $\mathrm{V/A}$, c'est-à-dire **l'ohm**.

La relation constitutive porte pourtant sur le flux et la charge, non directement sur la tension et le courant. En dérivant par rapport au temps :

$$\begin{aligned}
u&=\frac{\mathrm d\phi}{\mathrm dq}\frac{\mathrm dq}{\mathrm dt}\\
&=M(q)i.
\end{aligned}$$

Cette forme reste valable à courant nul ; il n'est pas nécessaire de diviser par $i$. Contrairement à une résistance constante, $M$ peut prendre des valeurs différentes lors de deux passages au même courant.

### Q5
> [!INDICATION]
> Écrire les lois des nœuds et des mailles sans supposer les deux composants dans le même état. Quelle grandeur intégrée reçoit le même incrément dans les deux composants ?

#### Solution

**En série**, un même courant traverse successivement les deux dipôles. Chacun reçoit donc la même charge supplémentaire depuis la connexion, mais chacun part de sa charge initiale. Les tensions s'ajoutent :

$$u=M_1(q_1)i+M_2(q_2)i$$

Le coefficient de $i$ est la memristance équivalente :

$$\boxed{M_{\mathrm s}=M_1(q_1)+M_2(q_2)}$$

**En parallèle**, on impose aux dipôles la même tension et donc la même variation de flux. Pour des memristances positives, chaque branche porte le courant $u/M_k(q_k)$. Par addition des courants,

$$\frac{1}{M_{\mathrm p}}=\frac{1}{M_1(q_1)}+\frac{1}{M_2(q_2)}$$

On trouve ainsi **$M_{\mathrm p}=M_1M_2/(M_1+M_2)$**, à l'état considéré.

> [!PIEGE]
> Remplacer en parallèle les deux arguments $q_1$ et $q_2$ par la charge totale $q$ serait incorrect : la charge totale se répartit. Pour suivre un tel montage au cours du temps, la variable commune la plus simple est le flux intégré depuis la mise en parallèle.

### Q6
> [!INDICATION]
> Intégrer depuis un instant où la charge est connue. Pour tracer, commencer par les zéros du courant et par ses changements de signe.

#### Solution

Le courant était nul avant l'origine ; comme $q(0)=0$, la charge y était nulle aussi. Pour $t\geq0$, l'intégrale définie tient compte de la constante initiale :

$$\begin{aligned}
q(t)&=\int_0^t i_0\sin(\omega t')\,\mathrm dt'\\
&=\frac{i_0}{\omega}(1-\cos\omega t).
\end{aligned}$$

Posons $A=i_0/\omega$, qui a l'unité d'une charge. Pour tracer sur une abscisse commune $x=\omega t$, on utilise les deux ordonnées normalisées suivantes :

| $x$ | $0$ | $\pi/2$ | $\pi$ | $3\pi/2$ | $2\pi$ |
|---|---|---|---|---|---|
| $i/i_0$ | $0$ | $1$ | $0$ | $-1$ | $0$ |
| $q/A$ | $0$ | $1$ | $2$ | $1$ | $0$ |

```text
 2,00 |                q
 1,75 |            q       q
 1,50 |           q         q
 1,25 |         q             q
 1,00 |        *               q
 0,75 |    i  q    i            q
 0,50 |   i q       i             q
 0,25 | i  q          i            q
 0,00 |*---------------i---------------*   x
-0,25 |                 i             i
-0,50 |                   i         i
-0,75 |                    i       i
-1,00 |                        i
       0       π/2     π       3π/2    2π
```

Les `*` désignent les points communs des deux tracés **normalisés**. Le courant décrit une sinusoïde centrée en zéro. La charge, elle, oscille autour de $A$ : un courant de moyenne nulle garantit le retour à la charge initiale après une période, pas une charge de moyenne nulle.

### Q7
> [!INDICATION]
> Imaginer une tangente qui se déplace sur la courbe de flux. Que vaut la tension quand cette tangente est horizontale ? Où est-elle la plus grande en valeur absolue ?

#### Solution

Notons $F(q)=\alpha q+\beta q^3/3$. Cette fonction croît avec $q$. Sur l'axe des temps, $\phi(t)=F(q(t))$ part de zéro, atteint $F(2A)$ au temps $T/2$, puis revient à zéro au temps $T=2\pi/\omega$. La courbe de flux est symétrique de part et d'autre de $T/2$.

Pour ajouter $u$ sur le même axe, on reporte **la pente et non la hauteur** de $\phi$. Voici le tracé qualitatif, où $t_*$ désigne le point de montée la plus raide :

| Abscisse | Flux $\phi$ | Tension $u$ |
|---|---|---|
| $0$ | minimum, tangente horizontale | part de zéro |
| $t_*$ | pente positive maximale | sommet du lobe positif |
| $T/2$ | maximum, tangente horizontale | traverse zéro en décroissant |
| $T-t_*$ | pente négative de plus grande valeur absolue | creux du lobe négatif |
| $T$ | minimum, tangente horizontale | revient à zéro en croissant |

La tension n'est pas une simple sinusoïde. En effet, elle reproduit le signe de $i$, mais son amplitude est modulée par $M(q)=\alpha+\beta q^2$. À $T/4$, le courant est au sommet alors que $M$ augmente encore : $t_*$ se trouve entre $T/4$ et $T/2$. Le lobe négatif se trace par symétrie centrale autour de $(T/2,0)$. Aucune valeur de $\alpha$ ou de $\beta$ n'est nécessaire pour fixer ces repères.

### Q8
> [!INDICATION]
> Dans le plan où $i$ est en abscisse, considérer deux points de même abscisse non nulle. Comparer les droites qui les joignent à l'origine.

#### Solution

La pente de la **sécante issue de l'origine** vaut $u/i$, donc la memristance de l'état présent. Pour une même intensité, la courbe peut avoir deux ordonnées, car le courant est passé par des valeurs différentes avant d'atteindre cette intensité.

- Sur la branche de petit $|u/i|$, il faut peu de tension pour obtenir le courant : le dipôle est bon conducteur.
- Sur celle de grand $|u/i|$, la même intensité exige davantage de tension. Vue à tension imposée, cette branche correspond à un courant plus faible.

Le contraste se voit déjà au voisinage des passages par zéro : $q=0$ donne $M=\alpha$, tandis que $q=2A$ donne $M=\alpha+4\beta A^2$. Si ces valeurs sont très différentes, on peut parler d'un état « passant » et d'un état « bloqué ». **Il n'y a ni seuil de coupure ni résistance infinie dans la loi proposée.**

> [!PIEGE]
> La pente de la tangente en un point quelconque d'une boucle dynamique n'est pas nécessairement $M$. Entre deux points voisins du tracé, le courant **et** l'état peuvent avoir changé.

### Q9
> [!INDICATION]
> Chercher un phénomène dont la réponse ne se déduit pas de la seule valeur de la commande. Imaginer ensuite deux histoires de commande qui laissent deux états distinguables.

#### Solution

Le nom du phénomène est **hystérésis**. Lors d'un cycle, le trajet de retour ne se superpose pas au trajet aller. Ici, la charge $q$ permet de savoir sur quelle branche se trouve le dipôle.

Dans un échantillon ferromagnétique, l'aimantation ne revient pas par les mêmes valeurs lorsque l'on réduit le champ après l'avoir augmenté. À champ nul, l'échantillon peut ainsi garder une aimantation rémanente. Autre exemple : dans un comparateur à hystérésis, il faut franchir un seuil haut pour basculer dans un sens et un seuil bas pour basculer en sens inverse. À une entrée intermédiaire, les deux valeurs de sortie sont possibles selon le dernier seuil franchi.

Pour **écrire** un bit, on fait circuler une charge algébrique choisie pour amener $M$ à une valeur basse ou haute. Le modèle admet un continuum de valeurs, mais il suffit d'en distinguer deux. Pour **lire**, on applique par exemple un petit courant et on compare les tensions mesurées. La lecture doit être assez brève ou assez faible pour que la charge qu'elle ajoute soit négligeable.

### Q10
> [!INDICATION]
> Examiner les deux branches à l'origine, puis imaginer que l'on arrête le balayage à cet endroit. Quelle équation permet de savoir si l'état va évoluer pendant l'attente ?

#### Solution

Le cycle est pincé à l'origine : tension et courant peuvent s'annuler ensemble. Les pentes limites des deux branches y sont pourtant distinctes. Si l'on arrête l'excitation à l'un de ces passages, aucun signal permanent n'est requis pour maintenir l'état : à $i=0$, la loi $\dot q=i$ impose que $q$ reste constant. La valeur de $M(q)$ sera donc retrouvée lors de la prochaine lecture.

**Le graphe suggère deux états à alimentation nulle ; c'est la loi d'évolution qui établit leur conservation dans le modèle.** Pour démontrer une non-volatilité expérimentale, il faudrait programmer un état, laisser le dipôle au repos, puis le relire après un délai connu. Un seul cycle ne mesure pas ce délai.

**I.B. — Conductivité**

On change ici le sens du symbole $q$ : jusqu'à Q17, lorsqu'il désigne la charge d'un porteur, ce n'est pas la charge totale passée dans le circuit. La vitesse utilisée est une vitesse moyenne de dérive.

### Q11
> [!INDICATION]
> Dresser le bilan des forces. Sous une force motrice constante, chercher une solution constante, puis résoudre l'équation portant sur l'écart à cette solution.

#### Solution

La force électrique est $q\vec E_0$ ; l'action moyenne des collisions est opposée à $\vec v$. Dans le référentiel du conducteur supposé galiléen,

$$m\frac{\mathrm d\vec v}{\mathrm dt}=q\vec E_0-\frac m\tau\vec v$$

La vitesse permanente rend le membre de gauche nul. En retranchant l'équation permanente à l'équation d'évolution, on obtient une décroissance exponentielle de l'écart, d'où

$$\boxed{\vec v(t)=\vec v_\infty+\vec K e^{-t/\tau}}$$

avec $\vec v_\infty=(q\tau/m)\vec E_0$ et $\vec K$ un vecteur constant. Si les porteurs sont négatifs, leur dérive est opposée au champ.

La condition pour négliger le transitoire est $t\gg\tau$ depuis l'établissement du champ. Une durée de relaxation de l'ordre de la picoseconde est extrêmement brève à l'échelle des expériences électriques ordinaires. Il faudrait en revanche reprendre l'équation dynamique pour des sollicitations variant sur cette échelle.

### Q12
> [!INDICATION]
> Comparer la vitesse limite à la définition précise de la mobilité dans le sujet. Pour le courant, compter la charge qui traverse une petite surface pendant $\mathrm dt$.

#### Solution

En identifiant les coefficients de $\vec E_0$ dans l'expression de la vitesse, on lit

$$\boxed{\mu=\frac{q\tau}{m}}$$

La dimension est celle d'une vitesse divisée par un champ électrique, d'où l'unité $\mathrm{m^2\,V^{-1}\,s^{-1}}$.

Pendant $\mathrm dt$, les porteurs qui franchissent une surface $\mathrm d\vec S$ lui font traverser la charge algébrique $nq\,\vec v\cdot\mathrm d\vec S\,\mathrm dt$. Le vecteur dont le flux est l'intensité est donc $\vec j_0=nq\vec v$. En remplaçant $\vec v$ par sa valeur de dérive :

$$\begin{aligned}
\vec j_0&=nq\mu\,\vec E_0\\
&=\gamma_0\vec E_0.
\end{aligned}$$

On reconnaît la **loi d'Ohm locale** et la conductivité

$$\boxed{\gamma_0=\frac{nq^2\tau}{m}}$$

> [!PIEGE]
> Certaines conventions définissent une mobilité positive même pour les électrons, avec un signe séparé dans la loi de vitesse. Ici, la définition $\vec v=\mu\vec E_0$ rend $\mu$ algébrique. C'est la conductivité, proportionnelle à $q^2$, qui est nécessairement positive.

### Q13
> [!INDICATION]
> La tension est liée à une intégration sur une longueur ; le courant, à une intégration sur une surface. Utiliser l'uniformité des champs avant de prendre le quotient.

#### Solution

Orientons l'axe $z$ de l'entrée vers la sortie du courant de référence. Le champ étant uniforme, la chute de potentiel est $U_0=E_{0z}\ell$. De même, l'intensité est $I_0=j_{0z}S$. Le quotient donne, avec Q12,

$$\boxed{R_0=\frac{\ell}{\gamma_0 S}}$$

Une augmentation de longueur accroît la résistance ; une augmentation de la section offre au contraire plus de passage au courant. Comme $\gamma_0$ est en $\mathrm{S\,m^{-1}}$, l'expression a bien l'unité d'un ohm.

### Q14
> [!INDICATION]
> Comparer deux histoires de courant qui donnent la même intensité à la date d'observation. De quelle information a-t-on besoin pour prévoir la tension ?

#### Solution

Le résistor idéal vérifie à tout instant **$u(t)=R_0 i(t)$**. Si l'intensité double, la tension double à la même date. Ni intégrale du courant, ni dérivée, ni condition initiale n'intervient. Deux histoires qui aboutissent à la même intensité donnent ainsi la même tension.

Ce résultat s'applique au conducteur matériel dans l'approximation où le temps d'ajustement de la vitesse est négligeable devant le temps de variation du signal. La question suivante teste précisément cette approximation.

### Q15
> [!INDICATION]
> Dans l'équation de Q11, remplacer le champ constant par le champ imposé. En régime sinusoïdal forcé, traduire la dérivation temporelle par une multiplication complexe.

> [!INDICATION]
> Le calcul donne d'abord une densité de courant en réponse à un champ. Pour identifier des dipôles **en série**, former ensuite le quotient tension sur courant.

#### Solution

Une fois le transitoire éteint, toutes les grandeurs varient à la pulsation $\omega$. Avec la convention $e^{\mathrm j\omega t}$, l'amplitude complexe de vitesse vérifie

$$\left(\mathrm j\omega+\frac1\tau\right)\underline{\vec v}=\frac qm\underline{\vec E}$$

En utilisant $\underline{\vec j}=nq\underline{\vec v}$ et la conductivité statique de Q12, on obtient

$$\underline{\vec j}=\frac{\gamma_0}{1+\mathrm j\omega\tau}\,\underline{\vec E}$$

Le facteur complexe à droite est une **conductivité**. Pour en déduire une impédance, il faut l'inverser et tenir compte de la géométrie :

$$\begin{aligned}
Z&=\frac{\ell\,\underline E_z}{S\,\underline j_z}\\
&=\frac{\ell}{S\gamma_0}(1+\mathrm j\omega\tau).
\end{aligned}$$

Ainsi

$$\boxed{Z=R_0+\mathrm j\omega L_{\mathrm c}}$$

où $L_{\mathrm c}=R_0\tau$. On identifie un **montage $R_0,L_{\mathrm c}$ en série**. La tension avance sur l'intensité de $\arctan(\omega\tau)$ ; à un même courant instantané correspondent des tensions différentes selon la valeur de $\mathrm di/\mathrm dt$. Le comportement redevient ohmique lorsque $\omega\tau\ll1$. À l'opposé, lorsque $\omega\tau\gg1$, le terme inductif domine, dans les hypothèses de champ uniforme du sujet.

> [!METHODE]
> Une vérification énergétique permet d'interpréter cette inductance. Les porteurs en dérive ont l'énergie cinétique $nmS\ell\,v^2/2$. En utilisant $i=nqSv_z$, elle s'écrit $L_{\mathrm c}i^2/2$, avec $L_{\mathrm c}=m\ell/(nq^2S)$. Cette inductance est due à l'inertie des porteurs, et non à un calcul de flux magnétique. Elle ne constitue pas une mémoire permanente.

### Q16
> [!INDICATION]
> Partir de la puissance d'une force sur une particule. Distinguer ensuite le nombre de porteurs dans tout le cylindre et le nombre de porteurs par unité de volume.

#### Solution

Pour un porteur, la puissance mécanique du champ est le produit scalaire de la force par la vitesse :

$$\mathcal P_q=q\vec E_0\cdot\vec v$$

À la vitesse permanente, elle vaut **$(q^2\tau/m)E_0^2$**, en watts. Elle est positive aussi bien pour un porteur positif que négatif, puisque la vitesse de dérive est dans le sens de la force.

Pour obtenir une puissance **volumique**, il faut multiplier par $n$, et non par le nombre total de porteurs :

$$\begin{aligned}
p_{\mathrm v}&=(nq\vec v)\cdot\vec E_0\\
&=\vec j_0\cdot\vec E_0\\
&=\gamma_0 E_0^2.
\end{aligned}$$

Son unité est $\mathrm{W\,m^{-3}}$. La vitesse moyenne étant constante, ce travail ne fait plus croître l'énergie cinétique de dérive : il est dissipé par les collisions.

### Q17
> [!INDICATION]
> Intégrer la puissance volumique de Q16. Regrouper les facteurs pour reconnaître séparément les deux grandeurs mesurées aux bornes.

#### Solution

Dans le cylindre, la puissance reçue s'obtient en intégrant $\vec j_0\cdot\vec E_0$ sur le volume. Avec les composantes axiales uniformes,

$$\begin{aligned}
p&=j_{0z}E_{0z}S\ell\\
&=(S j_{0z})(\ell E_{0z}).
\end{aligned}$$

On reconnaît l'intensité dans la première parenthèse et la chute de tension dans la seconde. Ainsi **$p=ui$**. Le signe est celui d'une puissance reçue, car le courant positif entre par la borne de référence positive de la tension. Pour le cylindre en régime permanent, le résultat vaut aussi $R_0 i^2$.

### Q18
> [!INDICATION]
> La convention de puissance ne change pas quand on change de composant. C'est la relation entre tension et courant qu'il faut adapter.

#### Solution

Dans le memristor, le coefficient qui multiplie l'intensité est évalué à la charge présente. La puissance reçue est donc

$$\boxed{p(t)=M(q(t))\,i^2(t)}$$

Pour $M(q)>0$, elle ne devient pas négative lorsque le courant change de sens : la tension change également de signe. **Garder la mémoire d'un état n'oblige pas le dipôle à restituer de l'énergie électrique.**

## Partie II — A memristor is a pipe whose diameter varies

**II.A. — Modèle**

On calcule d'abord la résistance d'un tuyau de diamètre **fixé**. On pourra ensuite comparer plusieurs diamètres et se demander selon quelle loi le diamètre doit évoluer pour mémoriser un écoulement.

### Q19
> [!INDICATION]
> Séparer les hypothèses sur le liquide, sur le régime d'écoulement et sur la région du tube étudiée. Loin de l'entrée, de quelle coordonnée la vitesse axiale peut-elle encore dépendre ?

#### Solution

On adopte un liquide incompressible, newtonien, de masse volumique $\rho$ et viscosité dynamique $\eta$ uniformes et constantes. Le tube est droit, horizontal et de section circulaire uniforme. On considère une durée assez longue pour que les pressions maintenues aux extrémités produisent un écoulement permanent.

La faible vitesse et le petit diamètre invitent à chercher un écoulement **laminaire**. On néglige les effets d'entrée et de sortie : dans la région pleinement développée, le profil de vitesse ne change plus avec l'abscisse. La symétrie de révolution et l'absence de mouvement transversal donnent $\vec v=v_z(r)\vec e_z$. La vitesse reste finie sur l'axe et s'annule à la paroi par adhérence. La pesanteur n'intervient pas dans le bilan axial.

> [!PIEGE]
> « Établi » ne veut pas dire uniforme sur la section. C'est le **profil entier** qui se conserve le long du tube, pas la vitesse qui serait la même sur l'axe et sur la paroi.

### Q20
> [!INDICATION]
> Comparer les dimensions des deux côtés de la formule de chute de pression. Sur un graphique logarithmique, chercher la pente de la branche du régime retenu.

> [!INDICATION]
> Pour retrouver la constante si l'ordonnée du diagramme est illisible, isoler un cylindre de fluide coaxial. La force de pression sur ses bases est équilibrée par le cisaillement sur sa surface latérale.

#### Solution

La pression a la même dimension que $\rho V^2$, et $\ell/d$ est un rapport de longueurs. Le coefficient **$f$ est donc sans dimension**. Le paramètre à contrôler est $\mathrm{Re}=\rho Vd/\eta$, construit avec la vitesse moyenne et le diamètre. On se place sur la branche laminaire, aux Reynolds suffisamment faibles ; le sujet ne donne pas les valeurs nécessaires pour calculer un Reynolds numérique.

En axes logarithmiques, la branche laminaire du diagramme de Moody est une droite de pente $-1$ : le produit $f\,\mathrm{Re}$ est constant. On peut vérifier sa normalisation exacte sans estimer de point sur la figure extraite. Posons $b=d/2$. Dans le fluide de rayon $r$, la force motrice est $\pi r^2\Delta P$, avec $\Delta P=P_e-P_s$. La force visqueuse exercée sur sa surface latérale est $2\pi r\ell\eta\,\mathrm dv_z/\mathrm dr$. L'équilibre donne

$$\frac{\mathrm dv_z}{\mathrm dr}=-\frac{\Delta P}{2\eta\ell}r$$

En intégrant à partir de la paroi où la vitesse est nulle,

$$v_z(r)=\frac{\Delta P}{4\eta\ell}(b^2-r^2)$$

La vitesse débitante est la moyenne de ce profil sur la section, chaque anneau ayant l'aire $2\pi r\,\mathrm dr$ :

$$\begin{aligned}
V&=\frac{2}{b^2}\int_0^b v_z(r)r\,\mathrm dr\\
&=\frac{\Delta P\,d^2}{32\eta\ell}.
\end{aligned}$$

La comparaison à la formule de l'énoncé donne $f=64\eta/(\rho Vd)$, c'est-à-dire

$$\boxed{f=\frac{64}{\mathrm{Re}}}$$

> [!METHODE]
> Le coefficient numérique dépend de la convention de friction. Ici le sujet multiplie la pression dynamique $\rho V^2/2$ par $f\ell/d$ : c'est la convention de Darcy. Fixer aussi le diamètre comme longueur du Reynolds avant d'utiliser une formule tabulée.

### Q21
> [!INDICATION]
> Remplacer le facteur de friction par sa loi laminaire, puis exprimer la vitesse débitante au moyen de la section circulaire.

#### Solution

La loi de chute de pression peut sembler quadratique en vitesse. En réalité, le facteur $f$ comporte lui-même une puissance de $V$ au dénominateur :

$$\begin{aligned}
\Delta P&=\frac{64\eta}{\rho Vd}\frac{\ell}{d}\frac{\rho V^2}{2}\\
&=\frac{32\eta\ell}{d^2}V.
\end{aligned}$$

La masse volumique a disparu. Le débit volumique est le produit de la vitesse **moyenne** par la section $\pi d^2/4$. En éliminant $V$, on obtient

$$\boxed{\Delta P=\frac{128\eta\ell}{\pi d^4}D_{\mathrm{vol}}}$$

La chute de pression est linéaire en débit. Deux puissances du diamètre proviennent de la relation entre gradient de pression et vitesse moyenne ; deux autres proviennent du passage de la vitesse au débit.

**II.B. — Résistance hydraulique d'un tuyau**

### Q22
> [!INDICATION]
> Dans chaque domaine, chercher la différence de grandeur qui provoque le transport, puis la quantité transportée par unité de temps. Comparer aussi les dépendances géométriques.

#### Solution

Par définition $\Delta P=R_{\mathrm h}D_{\mathrm{vol}}$. Le coefficient de Q21 est donc

$$\boxed{R_{\mathrm h}=\frac{128\eta\ell}{\pi d^4}}$$

Il est en pascals divisés par des mètres cubes par seconde, soit en $\mathrm{Pa\,s\,m^{-3}}$. La comparaison avec le transport de charge et la conduction de chaleur peut se résumer ainsi :

| Domaine | Différence motrice | Débit associé | Résistance dans le cas étudié |
|---|---|---|---|
| Électricité | différence de potentiel $u$ | charge par seconde $i$ | $\ell/(\gamma_0 S)$ |
| Hydraulique | différence de pression $\Delta P$ | volume par seconde $D_{\mathrm{vol}}$ | $128\eta\ell/(\pi d^4)$ |
| Thermique | différence de température $\Delta T$ | chaleur transférée par seconde $\dot Q_{\mathrm{th}}$ | $\ell/(\lambda S)$ |

La dernière ligne suppose une conduction stationnaire unidimensionnelle dans un matériau de conductivité thermique $\lambda$ constante ; $R_{\mathrm{th}}$ est en $\mathrm{K\,W^{-1}}$.

En hydraulique incompressible stationnaire, les tuyaux en série portent le même débit et leurs pertes de pression s'ajoutent. En parallèle, ils subissent la même différence de pression et leurs débits s'ajoutent. Ce sont les mêmes raisons que pour les associations électriques. De plus, $\Delta P\,D_{\mathrm{vol}}$ est la puissance fournie par les forces de pression et dissipée par viscosité, analogue à $ui$.

**Limite physique de l'analogie :** dans le cylindre ohmique, la densité de courant est uniforme. Dans le tuyau, la paroi immobile impose un cisaillement radial. Il en résulte $R_{\mathrm h}=8\pi\eta\ell/S^2$ pour une section circulaire, et non une loi en $1/S$. Enfin, si la forme « différence motrice = résistance × débit » s'étend à la thermique, le débit thermique est déjà une puissance : il ne faut pas le multiplier par $\Delta T$ pour obtenir une puissance transférée.

### Q23
> [!INDICATION]
> Comparer deux tuyaux qui présentent le même débit à un instant, mais qui n'ont pas été parcourus auparavant par les mêmes volumes. Que doit-il rester quand on arrête l'écoulement ?

#### Solution

Un changement de diamètre est un moyen efficace de changer la résistance : par exemple, à paramètres inchangés, doubler le diamètre divise la résistance par seize. Mais cela n'explique pas encore la mémoire.

L'analogue hydraulique de la charge cumulée est le **volume algébrique transporté**,

$$\mathcal V(t)=\int_0^t D_{\mathrm{vol}}(t')\,\mathrm dt'$$

Si $d$ dépend de $\mathcal V$ et de l'état initial, une circulation dans un sens peut élargir le tube et la circulation inverse le rétrécir. Quand le débit s'annule, $\mathcal V$ ne change plus : la nouvelle géométrie est conservée. En supposant le profil d'écoulement adapté à chaque diamètre, on a alors une bonne image du memristor.

En revanche, avec une loi purement instantanée $d=d(D_{\mathrm{vol}})$, on retrouverait toujours le même diamètre en revenant au même débit. **La variation de diamètre illustre la variation de résistance ; c'est la loi d'évolution du diamètre qui illustre la mémoire.**

## Partie III — Le memristor des HP Labs

La construction repose sur deux lois distinctes. À frontière fixée, le film est une association de résistances. Sous courant, les lacunes positives dérivent et déplacent la frontière. Il faut établir la première loi avant d'y injecter la seconde.

### Q24
> [!INDICATION]
> Les valeurs « on » et « off » sont définies pour le film entier. Quel facteur géométrique transforme chacune en résistance d'un segment ? Comment sont parcourus les deux segments ?

#### Solution

Appelons $S$ la section commune. Par exemple, si la résistivité de la matière dopée est $\rho_{\mathrm{on}}$, on a $R_{\mathrm{on}}=\rho_{\mathrm{on}}\ell/S$ pour le film entièrement dopé. Une longueur $z_0$ de ce matériau ne contribue donc que pour $R_{\mathrm{on}}z_0/\ell$. De même, la région saine contribue pour $R_{\mathrm{off}}(\ell-z_0)/\ell$.

Le même courant traverse les deux zones l'une après l'autre : les résistances s'ajoutent. On trouve

$$\boxed{R_{\mathrm{memo}}=R_{\mathrm{on}}\frac{z_0}{\ell}+R_{\mathrm{off}}\left(1-\frac{z_0}{\ell}\right)}$$

Le résultat est compris entre les deux valeurs extrêmes. Il décroît quand la fraction dopée augmente, puisque le matériau dopé est le meilleur conducteur. La section et l'épaisseur du film n'ont pas à être déterminées : leur effet est déjà inclus dans les résistances fournies.

### Q25
> [!INDICATION]
> Retrouver une loi de mobilité en calculant le champ **dans la partie dopée**. Pour cela, utiliser la chute de tension sur cette partie et sa propre longueur.

#### Solution

À une position courante $z>0$, la zone dopée, de résistance $R_{\mathrm{on}}z/\ell$, porte tout le courant $i$. Le champ axial dans cette zone est uniforme dans le modèle :

$$\begin{aligned}
E_{\mathrm d}&=\frac{u_{\mathrm d}}{z}\\
&=\frac{R_{\mathrm{on}}}{\ell}i.
\end{aligned}$$

La loi proposée est donc **$\dot z=\mu E_{\mathrm d}$**. Elle suppose que la frontière avance à la vitesse de dérive des lacunes. Comme celles-ci sont modélisées par des charges positives, leur mobilité au sens de Q12 est positive. Ainsi, un courant positif pousse la frontière vers les $z$ croissants : la longueur dopée augmente. Pour un courant négatif, elle diminue. La loi prévoit un arrêt du déplacement à courant nul.

> [!PIEGE]
> Diviser la tension **totale** du film par $\ell$ donnerait un champ moyen sur deux matériaux de résistivités différentes. Ce n'est pas le champ local qui intervient dans la dérive des lacunes de la zone dopée.

### Q26
> [!INDICATION]
> Repérer la quantité dont la dérivée temporelle est le courant. Pour la seconde demande, choisir la position finale la plus conductrice, puis la position initiale la plus éloignée.

#### Solution

La charge $q(t)$ demandée ici est la charge **transportée par le courant** depuis $0$, et non la charge $+2e$ d'une lacune. Elle est nulle à l'instant initial. L'intégration de la vitesse de frontière donne

$$\begin{aligned}
z(t)-z_0&=\frac{\mu R_{\mathrm{on}}}{\ell}\int_0^t i(t')\,\mathrm dt'\\
&=\frac{\mu R_{\mathrm{on}}}{\ell}q(t).
\end{aligned}$$

Une charge positive fait avancer la frontière. La charge nécessaire pour atteindre l'autre extrémité $z=\ell$ depuis $z_0$ vaut

$$q_{\mathrm{nécessaire}}=\frac{\ell(\ell-z_0)}{\mu R_{\mathrm{on}}}$$

Cette charge est maximale quand on part de $z_0=0$, c'est-à-dire de l'état « off » complet. La charge minimale à fournir **pour couvrir même ce cas** est donc

$$\boxed{Q_{\min}=\frac{\ell^2}{\mu R_{\mathrm{on}}}}$$

La mobilité multipliée par une résistance a l'unité $\mathrm{m^2/C}$ : l'expression a bien l'unité d'une charge. Aucune valeur numérique de la mobilité n'est imposée. L'intégration suppose que la frontière n'a pas déjà été retenue à une extrémité pendant le trajet.

### Q27
> [!INDICATION]
> Exprimer la variation de résistance depuis l'état initial en fonction de la **fraction de longueur** convertie. Identifier la charge qui fait varier cette fraction de l'ordre de l'unité.

#### Solution

À une position $z$, la résistance du film est $R_{\mathrm{off}}+(R_{\mathrm{on}}-R_{\mathrm{off}})z/\ell$. En soustrayant la valeur à $z_0$, on évite de recalculer la constante d'intégration :

$$M(q)-R_{\mathrm{memo}}=(R_{\mathrm{on}}-R_{\mathrm{off}})\frac{z-z_0}{\ell}$$

Or Q26 donne $(z-z_0)/\ell=q/Q_{\min}$. Par conséquent

$$\boxed{M(q)=R_{\mathrm{memo}}-(R_{\mathrm{off}}-R_{\mathrm{on}})\frac{\mu R_{\mathrm{on}}}{\ell^2}q}$$

Le signe moins est physique : injecter de la charge dans le sens positif transforme une partie faiblement conductrice en partie conductrice. La memristance diminue d'une fraction $q/Q_{\min}$ du contraste total.

**Intérêt de l'échelle nanométrique.** Ce n'est pas le déplacement absolu mais le déplacement **rapporté à $\ell$** qui est électriquement détectable. À $\mu$ et $R_{\mathrm{on}}$ fixées, la sensibilité de cette fraction à la charge varie en $1/\ell^2$. Avec un trajet de seulement $10\ \mathrm{nm}$, les lacunes n'ont pas à parcourir une distance macroscopique pour modifier fortement la résistance du film.

> [!PIEGE]
> La formule est affine en $q$ mais n'est pas une loi illimitée. La frontière ne peut sortir du film : la résistance matérielle doit rester entre $R_{\mathrm{on}}$ et $R_{\mathrm{off}}$.

### Q28
> [!INDICATION]
> Commencer par intégrer le courant avec sa condition initiale. On peut ensuite obtenir le flux sans intégrer un produit trigonométrique en temps : choisir la variable d'intégration prévue dans la loi constitutive.

> [!INDICATION]
> Ne faire l'approximation de grand contraste qu'après avoir identifié la charge de commutation. Vérifier l'excursion maximale de la frontière pendant une période.

#### Solution

Écrivons $A=i_0/\omega$ et $Q=Q_{\min}$. Comme à Q6, l'intégration à partir de $q(0)=0$ donne

$$\boxed{q(t)=A(1-\cos\omega t)}$$

Ici, le modèle de memristance n'est plus le polynôme de la partie I. Comme $z_0=0$, le film est initialement dans l'état « off ». Sa loi exacte sur la plage de dérive est

$$M(q)=R_{\mathrm{off}}-(R_{\mathrm{off}}-R_{\mathrm{on}})\frac qQ$$

**Flux.** Utilisons $\mathrm d\phi=M(q)\,\mathrm dq$ et $\phi(0)=0$ :

$$\begin{aligned}
\phi(t)&=\int_0^{q(t)}\left[R_{\mathrm{off}}-(R_{\mathrm{off}}-R_{\mathrm{on}})\frac{q'}{Q}\right]\mathrm dq'\\
&=R_{\mathrm{off}}q(t)-(R_{\mathrm{off}}-R_{\mathrm{on}})\frac{q^2(t)}{2Q}.
\end{aligned}$$

En remplaçant la différence des résistances par $R_{\mathrm{off}}$ au premier ordre dominant,

$$\boxed{\phi(t)\simeq R_{\mathrm{off}}A(1-\cos\omega t)\left[1-\frac{A}{2Q}(1-\cos\omega t)\right]}$$

**Tension.** Il suffit de multiplier la memristance instantanée par le courant instantané, ce qui donne à la même approximation

$$\boxed{u(t)\simeq R_{\mathrm{off}}i_0\sin\omega t\left[1-\frac{A}{Q}(1-\cos\omega t)\right]}$$

Le facteur $1/2$ dans la correction au flux n'apparaît pas dans la correction à la tension : il provenait de l'intégration d'une fonction affine. En particulier, écrire $\phi=M(q)q$ aurait été incorrect.

**Validité.** La charge oscille entre $0$ et $2A$. Comme $z/\ell=q/Q$, la solution de dérive reste admissible sur toute la période si $2A\leq Q$. Si cette condition échoue, il faut une loi au bord du film pour poursuivre le calcul. Même sans dépassement, près de $q=Q$ la petite résistance $R_{\mathrm{on}}$ doit être gardée pour calculer $u$ avec une bonne précision relative. À l'opposé, si $A/Q$ est très petit, le film bouge peu et la réponse reste proche de celle du résistor initial.

### Q29
> [!INDICATION]
> Vérifier l'ordre des axes : quel quotient mesure ici une conductance ? Comparer les trajets aller et retour et séparer ce qu'un cycle suggère de ce qu'une expérience de rétention montrerait.

#### Solution

La figure 7 est une caractéristique **courant en fonction de la tension**, alors que la figure 4 donnait la tension en fonction du courant. Sur une telle courbe, une droite joignant l'origine à un point a pour pente $i/u$. Une branche de grand $|i/u|$ correspond donc à une **faible** memristance.

Le commentaire physique recherché est celui d'une **hystérésis pincée**. Lors d'un balayage, une même tension peut faire circuler des courants différents à l'aller et au retour : entre les deux passages, la fraction dopée a changé. Un courant qui étend la zone dopée prépare un état plus conducteur ; l'inversion du sens du courant peut rétablir une résistance élevée. Pour une memristance finie et positive, le modèle donne deux lobes dans les quadrants où tension et courant ont le même signe, avec rencontre à l'origine.

Ce comportement est un critère qualitatif à confronter au tracé, pas la preuve d'un accord quantitatif avec Q28. La trace de mesure n'est pas lisible dans le texte fourni : on ne peut ni en extraire deux résistances mesurées, ni juger d'une dissymétrie réelle ou d'un léger décalage à l'origine. La rétention d'un état au repos nécessiterait en outre un test distinct.

## Bilan

Trois méthodes se transposent à d'autres problèmes :

1. **Séparer relation instantanée et loi d'état.** La mesure de $u/i$ donne l'état résistif présent, pas son évolution. Pour trouver celle-ci, il faut intégrer le courant avec la bonne condition initiale. C'est aussi ce qui distingue un tuyau à diamètre réglable d'un véritable analogue à mémoire.
2. **Passer du local au global en identifiant les intégrales.** La loi locale de conduction fournit une résistance après intégration du champ sur une longueur et du courant sur une section. En hydraulique, intégrer le profil de vitesse, plutôt qu'utiliser sa valeur sur l'axe, donne le bon débit et la dépendance en $d^4$.
3. **Tester les limites d'un modèle avant d'interpréter une courbe.** Le rapport $\omega\tau$ compare la durée d'ajustement des porteurs à l'échelle de variation du champ. Dans le film, $q/Q_{\min}$ compare le déplacement de la frontière à la longueur disponible. Le premier contrôle une réponse inertielle transitoire ; le second contrôle une modification d'état qui peut persister sans alimentation.
