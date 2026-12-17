# Mines-Ponts PC — Physique 1 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Quelle mesure distingue une résistance à mémoire d’une simple résistance non linéaire ?** Il faut refaire la mesure à la même tension ou au même courant, après avoir préparé le dipôle de deux façons différentes. Le sujet construit cette idée sur trois exemples.

- **Partie I, Q1–Q18 :** partir des quatre grandeurs $q,i,\phi,u$, puis relier une caractéristique en boucle à une variable d’état. Le modèle de conduction permet ensuite de distinguer la mémoire du memristor du simple retard dû à l’inertie des porteurs.
- **Partie II, Q19–Q25 :** établir le profil de vitesse dans un tube avant de calculer sa résistance hydraulique. Le point délicat est de justifier les simplifications de Navier–Stokes ; le débit s’en déduit par une intégration courte.
- **Partie III, Q26–Q31 :** combiner deux résistances en série et une loi de mobilité pour identifier, dans un film nanométrique, ce qui se déplace à l’écriture et ce qui reste en place au repos.

**Organisation possible des 3 h sans calculatrice :** 75 min pour la première partie, 45 min pour la deuxième, 50 min pour la troisième et 10 min de relecture. Q1–Q6, Q11–Q14 et Q26–Q28 offrent des entrées directes. Une difficulté sur les graphiques de la première partie n’empêche pas d’aborder les deux suivantes. En relecture, vérifier surtout les signes de tension, les puissances du rayon du tube et les valeurs obtenues aux deux extrémités du film.

## Partie I — Généralités sur les memristors

On travaille en convention récepteur : le courant positif entre par la borne de potentiel le plus élevé lorsque le dipôle absorbe une puissance positive. La lettre $q$ désigne d’abord une charge passée dans le circuit ; à partir de Q11 et dans le modèle microscopique, elle désigne la charge **d’un porteur**.

**I.A. — Le quatrième dipôle**

### Q1
> [!INDICATION]
> Associer à chaque dipôle les deux grandeurs directement proportionnelles. Pour la bobine, chercher la grandeur proportionnelle au courant lui-même, et non à sa dérivée.

#### Solution

Le condensateur accumule sur son armature positive une charge proportionnelle à la tension. Le résistor établit une proportionnalité entre tension et courant. Enfin, le courant d’une bobine linéaire crée un flux propre lié proportionnel à ce courant.

| Repère | Grandeurs reliées | Loi | Coefficient et unité |
|---|---|---|---|
| 1 | tension et charge | $q=Cu$ | capacité en farads ($\mathrm F$) |
| 2 | tension et intensité | $u=Ri$ | résistance en ohms ($\Omega$) |
| 3 | intensité et flux propre | $\phi=Li$ | inductance en henrys ($\mathrm H$) |

> [!METHODE]
> Pour reconstruire le carré, placer $u,q$ sur la ligne du haut et $i,\phi$ sur celle du bas. Le côté encore libre relie alors deux grandeurs différentes de celles de chacun des trois dipôles connus.

### Q2
> [!INDICATION]
> D’une part, raisonner sur la charge traversant une section orientée pendant un court intervalle de temps. D’autre part, appliquer Stokes à l’équation qui relie champ électrique et variation du champ magnétique.

> [!INDICATION]
> Distinguer le signe d’une force électromotrice induite de celui de la chute de tension réceptrice qui la compense.

#### Solution

Une charge algébrique $\mathrm dq$ traverse la section pendant $\mathrm dt$. Par définition de l’intensité,

$$\boxed{i(t)=\frac{\mathrm dq}{\mathrm dt}}.$$

Pour l’induction, on oriente un contour fixe $\mathcal C$ et sa surface $\Sigma$ par la règle de la main droite. Le flux est $\phi=\int_\Sigma\vec B\cdot\mathrm d\vec S$, ou la somme des flux liés pour plusieurs spires. Maxwell-Faraday et Stokes donnent, pour un contour,

$$\begin{aligned}
\oint_{\mathcal C}\vec E\cdot\mathrm d\vec\ell
&=\int_\Sigma(\nabla\times\vec E)\cdot\mathrm d\vec S\\
&=-\frac{\mathrm d}{\mathrm dt}\int_\Sigma\vec B\cdot\mathrm d\vec S.
\end{aligned}$$

C’est la force électromotrice induite. La tension réceptrice aux bornes de l’inductance idéale lui est opposée, d’où

$$\boxed{u=\frac{\mathrm d\phi}{\mathrm dt}}.$$

> [!PIEGE]
> Maxwell-Faraday porte sur une **circulation fermée**. Pour un dipôle de circuit qui n’est pas une bobine, la variable $\phi$ du carré désigne, plus généralement, une primitive de $u$. Il n’est pas nécessaire de supposer un stockage magnétique dans le memristor.

### Q3
> [!INDICATION]
> Pour les trois lois de dipôles, comparer deux états infiniment voisins à coefficient constant. Pour les deux définitions temporelles, faire apparaître l’incrément de temps.

#### Solution

Le passage de $q=Cu$ à sa différentielle donne $\mathrm dq=C\,\mathrm du$ parce que $C$ est ici constant. Le même raisonnement s’applique à $R$ et à $L$. En revanche, pour les deux diagonales, le multiplicateur n’est pas un paramètre du dipôle mais une grandeur instantanée.

| Relation | Écriture demandée |
|---|---|
| 1, condensateur | $\mathrm dq=C\,\mathrm du$ |
| 2, résistor | $\mathrm du=R\,\mathrm di$ |
| 3, bobine | $\mathrm d\phi=L\,\mathrm di$ |
| 4, définition de l’intensité | $\mathrm dq=i\,\mathrm dt$ |
| 5, relation tension-flux | $\mathrm d\phi=u\,\mathrm dt$ |

### Q4
> [!INDICATION]
> Revenir aux unités des intégrales temporelles du courant et de la tension. Quel quotient d’unités subsiste une fois le temps éliminé ?

#### Solution

La définition $M=\mathrm d\phi/\mathrm dq$ donne une unité de flux divisée par une unité de charge. Or le flux s’exprime en $\mathrm{V\,s}$ et la charge en $\mathrm{A\,s}$. Il reste $\mathrm{V/A}$ : **la memristance se mesure en ohms**.

Cela a une conséquence plus forte qu’une analogie dimensionnelle. Par dérivation de la fonction composée $\phi(q(t))$,

$$\begin{aligned}
u(t)&=\frac{\mathrm d\phi}{\mathrm dq}\frac{\mathrm dq}{\mathrm dt}\\
&=M(q(t))i(t).
\end{aligned}$$

À charge fixée on reconnaît un coefficient de résistance ; une nouvelle charge transférée peut modifier ce coefficient.

### Q5
> [!INDICATION]
> Appliquer les lois des nœuds et des mailles à un instant donné. Quelle grandeur est commune aux deux composants ?

> [!INDICATION]
> Intégrer mentalement la grandeur commune : est-ce le même incrément de charge ou le même incrément de flux dans les deux composants ?

#### Solution

**En série**, le même courant traverse les deux dipôles avec des orientations concordantes. Si $q$ désigne la charge transférée depuis la connexion, leurs états sont $q_{10}+q$ et $q_{20}+q$. Les tensions s’ajoutent, donc le coefficient du courant dans la tension totale vaut

$$\boxed{M_{\mathrm s}(q)=M_1(q_{10}+q)+M_2(q_{20}+q)}.$$

**En parallèle**, la tension $u$ est identique aux bornes des deux branches. Pour des memristances positives, le courant total s’écrit

$$i=u\left(\frac{1}{M_1(q_1)}+\frac{1}{M_2(q_2)}\right).$$

Les conductances instantanées s’ajoutent. En abrégeant $M_k(q_k)$ en $M_k$, on obtient

$$\boxed{M_{\mathrm p}=\frac{M_1M_2}{M_1+M_2}}.$$

> [!PIEGE]
> En parallèle, remplacer $q_1$ et $q_2$ par la **charge totale** est en général faux. La tension commune impose le même incrément de flux aux deux branches, pas le même débit de charge.

### Q6
> [!INDICATION]
> Intégrer la sinusoïde entre l’instant de mise en route et l’instant d’observation. Placer les points correspondant à chaque quart de période.

#### Solution

Avec $A=i_0/\omega$ et $T=2\pi/\omega$, l’intégration à partir de zéro donne

$$\boxed{q(t)=A(1-\cos\omega t)\qquad(t\geqslant 0)}.$$

Avant la mise en route, $i$ et $q$ sont nuls. Après la mise en route, le courant est une sinusoïde centrée sur zéro ; la charge est une sinusoïde **centrée sur $A$**. En effet, la première demi-période apporte une charge positive et la seconde retire exactement cette charge.

Pour les tracer ensemble sans confondre ampères et coulombs, portons $i/i_0$ et $q/A$ sur le même axe vertical :

```text
      I : courant réduit   Q : charge réduite   X : superposition
 2,0 |                Q
 1,7 |            Q       Q
 1,0 |        X               Q
 0,7 |    I       I
 0,3 |    Q                       Q
 0,0 |X---------------I---------------X
-0,7 |                    I       I
-1,0 |                        I
      0       π/2     π       3π/2    2π   ωt
```

Les deux tracés sont lisses et périodiques à partir de $t=0$. La tangente à la courbe de $q$ est horizontale lorsque $i=0$ ; c’est notamment le cas au maximum $q(T/2)=2A$.

> [!METHODE]
> Pour contrôler une primitive tracée à la main, vérifier sa valeur initiale, puis le signe de sa pente sur chaque intervalle. Une primitive de valeur moyenne nulle n’était pas demandée ici.

### Q7
> [!INDICATION]
> Faire glisser une tangente le long du graphe de flux. Repérer dans l’ordre les tangentes horizontales, les plus inclinées dans le sens montant et les plus inclinées dans le sens descendant.

#### Solution

La valeur à reporter pour $u$ est la pente **signée** de $\phi$. Pour reconstruire le graphe du flux, partons de la courbe de $q$ et appliquons à ses ordonnées la fonction croissante $F(y)=\alpha y+\beta y^3/3$. Le flux part de zéro, atteint $F(2A)$ au milieu de la période et revient à zéro. Les deux flancs se correspondent par réflexion autour de la verticale $t=T/2$.

Sur le flanc montant, la tension est positive, nulle aux deux extrémités, maximale à l’inflexion. Cette inflexion se trouve à un instant $t_m$ entre $T/4$ et $T/2$ : dans $u=(\alpha+\beta q^2)i$, les deux facteurs croissent jusqu’à $T/4$ et le premier croît encore à cet instant. Sur le flanc descendant, le lobe de tension est négatif. Voici les repères de **superposition** sur une période :

| $t$ | $0$ | $t_m$ | $T/2$ | $T-t_m$ | $T$ |
|---|---|---|---|---|---|
| Flux $\phi$ | minimum nul | inflexion montante | maximum, tangente horizontale | inflexion descendante | minimum nul |
| Tension $u$ | $0$ | $+u_m$ | $0$ | $-u_m$ | $0$ |

On prolonge ces tracés avec la période $T$. Il n’est pas nécessaire de calculer $t_m$ ni $u_m$ pour répondre.

> [!PIEGE]
> Le maximum de la tension ne coïncide pas avec le maximum du flux. Au sommet du graphe de flux, sa pente est nulle.

### Q8
> [!INDICATION]
> À courant non nul fixé, comparer les tensions des deux branches. Pour parler de résistance au point courant, quelle droite faut-il tracer à partir de l’origine ?

#### Solution

La droite passant par l’origine et le point $(i,u)$ a pour pente $u/i=M(q)$. À intensité donnée, une branche proche de l’axe des courants demande donc une tension plus faible : l’état est **plus conducteur**. Sur l’autre branche, au contraire, une faible tension ne donne que peu de courant.

Le contraste se calcule près de l’origine sans lire de graduation. Au début de la période, $q=0$ et le rapport $u/i$ tend vers $\alpha$. À la demi-période, le courant s’annule à nouveau, mais $q=2A$ ; le rapport tend alors vers $\alpha+4\beta A^2$. Les deux passages se font avec deux tangentes de pentes différentes. Parler d’état « passant » ou « bloqué » est une simplification : même le deuxième état a une résistance finie.

> [!PIEGE]
> En un point quelconque de la boucle, la pente de la **tangente** n’est pas nécessairement $M$. Le rapport $u/i$ est la pente de la **sécante issue de l’origine**.

### Q9
> [!INDICATION]
> Comparer deux instants où le courant vaut la même chose, l’un avant son maximum, l’autre après. La quantité totale transportée depuis la mise en route est-elle la même ?

#### Solution

Pour des phases $x$ et $\pi-x$ de la première demi-période, les courants sont égaux, mais les charges sont $A(1-\cos x)$ et $A(1+\cos x)$. Elles sont en général différentes ; il en va de même des résistances puisque

$$M(q)=\alpha+\beta q^2.$$

La tension n’est donc pas une fonction univoque de l’intensité seule : c’est **l’hystérésis** de la caractéristique. L’histoire utile n’est pas toute la forme du signal ; elle est résumée par l’intégrale algébrique du courant, pour un état initial donné.

Pour coder un bit, on prépare deux résistances discernables en transférant des charges appropriées. Pour le lire, on sonde la réponse électrique avec une charge assez petite pour ne pas changer sensiblement l’état.

### Q10
> [!INDICATION]
> Repérer le point du cycle où il n’y a ni tension ni courant. Que devient l’équation d’évolution de l’état si l’on arrête l’excitation à ce point ?

#### Solution

Le graphe est pincé en $(0,0)$. On peut atteindre ce point depuis l’état de faible résistance ou depuis celui de forte résistance : l’information ne réside donc pas dans une valeur non nulle de la tension au repos.

Si on impose ensuite $i=0$ pendant une durée quelconque, la loi $\dot q=i$ conserve $q$, donc $M(q)$. Une excitation de lecture ultérieure retrouve le coefficient préparé, tandis que la puissance de maintien a été nulle. C’est la **non-volatilité dans le modèle idéal**. Une seule boucle expérimentale, sans essai de rétention dans le temps, ne suffirait pas à prouver une conservation indéfinie.

**I.B. — Conductivité**

On passe de la vitesse moyenne d’un porteur à un courant macroscopique. Le temps $\tau$ est le temps caractéristique de relaxation de cette vitesse, et non une durée pendant laquelle le courant serait rigoureusement nul après la mise sous tension.

### Q11
> [!INDICATION]
> Écrire la somme des forces sur un porteur. Chercher d’abord une vitesse constante solution particulière, puis résoudre l’équation pour l’écart à cette vitesse.

#### Solution

Dans le référentiel du conducteur, le poids est négligé. La force électrique est $q\vec E_0$ et la force de relaxation est $-m\vec v/\tau$. La deuxième loi de Newton donne

$$\frac{\mathrm d\vec v}{\mathrm dt}+\frac{\vec v}{\tau}=\frac{q}{m}\vec E_0.$$

En annulant la dérivée, on trouve la vitesse permanente. L’écart à cette vitesse décroît exponentiellement :

$$\boxed{\vec v(t)=\frac{q\tau}{m}\vec E_0+\vec K e^{-t/\tau}}.$$

Pour $t\gg\tau$, seule subsiste $\vec v_{\mathrm{perm}}=(q\tau/m)\vec E_0$. Comme $\tau$ est de l’ordre de la picoseconde, le régime permanent est une très bonne approximation après la mise en route dans une expérience usuelle. Elle ne le serait plus pour étudier le transitoire à l’échelle de $\tau$.

### Q12
> [!INDICATION]
> Comparer la vitesse permanente à la définition de la mobilité. Pour passer à la densité de courant, compter la charge contenue dans le volume balayé en une seconde par les porteurs traversant une surface unité.

#### Solution

L’identification dans $\vec v=\mu\vec E_0$ donne

$$\boxed{\mu=\frac{q\tau}{m}}.$$

Cette mobilité, en $\mathrm{m^2\,V^{-1}\,s^{-1}}$, est négative pour un porteur négatif **avec la définition du sujet**. Pendant $\mathrm dt$, la charge algébrique traversant l’élément orienté $\mathrm d\vec S$ est $nq\,\vec v\cdot\mathrm d\vec S\,\mathrm dt$. Le vecteur densité de courant est donc $\vec j_0=nq\vec v$.

En remplaçant la vitesse par sa valeur permanente, on obtient la **loi d’Ohm locale** $\vec j_0=\gamma_0\vec E_0$, où

$$\boxed{\gamma_0=\frac{nq^2\tau}{m}}.$$

Son unité est le siemens par mètre. Même pour des électrons, le courant conventionnel est dans le sens du champ : le signe de la charge intervient une fois dans la vitesse et une seconde fois dans le courant.

### Q13
> [!INDICATION]
> Pour passer des grandeurs locales aux grandeurs mesurées, intégrer le champ le long du conducteur et la densité de courant sur une section droite.

#### Solution

Notons $E_0$ et $j_0$ les composantes longitudinales dans le sens choisi pour le courant. L’uniformité donne $U_0=E_0\ell$ et $I_0=j_0 S$. En substituant $j_0=\gamma_0 E_0$ dans l’expression de l’intensité,

$$I_0=\frac{\gamma_0 S}{\ell}U_0.$$

La résistance est donc

$$\boxed{R_0=\frac{\ell}{\gamma_0 S}}.$$

Elle augmente avec la longueur et diminue lorsque la section offerte aux porteurs augmente.

### Q14
> [!INDICATION]
> Prendre deux courants qui ont eu des évolutions différentes, mais qui coïncident à l’instant de mesure. Comparer les tensions prédites par la loi du résistor.

#### Solution

Dans le modèle du résistor, la loi est algébrique : $u(t)=R_0i(t)$ avec un coefficient constant. Les deux courants proposés dans l’indication donnent donc nécessairement la même tension à l’instant de mesure. Pour obtenir la tension, on n’a besoin ni de la valeur antérieure du courant ni d’une condition initiale. C’est le sens de **« sans mémoire »**.

Cela concerne le résistor idéal, ou le conducteur de Q11 observé sur des échelles où le transitoire est négligeable. Si l’on conserve l’accélération des porteurs, la relation n’est plus purement algébrique.

### Q15
> [!INDICATION]
> Reprendre l’équation dynamique, cette fois sans annuler la dérivée. En régime harmonique établi, quel facteur complexe représente une dérivation ?

> [!INDICATION]
> Former le quotient tension sur courant, et non son inverse. Comparer ensuite ses parties réelle et imaginaire à des impédances usuelles.

#### Solution

En multipliant l’équation dynamique par le facteur qui transforme $\vec v$ en $\vec j=nq\vec v$, on obtient

$$\tau\frac{\mathrm d\vec j}{\mathrm dt}+\vec j=\gamma_0\vec E_1.$$

Avec des amplitudes complexes de convention $e^{\mathrm j\omega t}$, l’opérateur $\mathrm d/\mathrm dt$ devient $\mathrm j\omega$. Le champ et le courant étant pris uniformes dans ce modèle, le passage à la tension et à l’intensité donne

$$\underline U=R_0(1+\mathrm j\omega\tau)\underline I.$$

Ainsi,

$$\boxed{Z=R_0+\mathrm j\omega L_{\mathrm{cin}}},$$

avec $L_{\mathrm{cin}}=R_0\tau$. C’est bien une association **série**, car les impédances s’ajoutent. Dans le temps, la tension comporte un terme $L_{\mathrm{cin}}\,\mathrm di/\mathrm dt$ en plus de la chute ohmique ; en régime sinusoïdal elle est en avance de $\arctan(\omega\tau)$ sur le courant.

Pour $\omega\tau\ll1$, l’accélération est négligeable au cours d’une relaxation et $Z\simeq R_0$. Pour $\omega\tau\gg1$, la partie inductive domine dans ce modèle.

> [!METHODE]
> L’origine de l’inductance se vérifie en remplaçant $R_0$ par son expression : $L_{\mathrm{cin}}=m\ell/(nq^2S)$. C’est ici la **masse des porteurs**, et non un flux propre calculé à partir de la géométrie d’une bobine, qui est responsable du terme inductif.

### Q16
> [!INDICATION]
> Partir de la définition mécanique de la puissance d’une force. Distinguer ensuite un porteur d’un volume unité de conducteur.

#### Solution

Pour la vitesse de dérive du modèle, la puissance fournie par la force électrique est

$$\mathcal P_q=q\vec E_0\cdot\vec v.$$

Le remplacement par la vitesse permanente de Q11 donne

$$\boxed{\mathcal P_q=\frac{q^2\tau}{m}E_0^2}.$$

Il y a $n$ porteurs par unité de volume. Leur puissance totale par unité de volume, en $\mathrm{W\,m^{-3}}$, est donc

$$\boxed{p_{\mathrm{vol}}=\vec j_0\cdot\vec E_0=\gamma_0E_0^2}.$$

En régime permanent, l’énergie cinétique moyenne de dérive ne croît pas : la puissance fournie par le champ compense celle perdue du fait des interactions.

### Q17
> [!INDICATION]
> Intégrer la puissance volumique. Regrouper les facteurs géométriques pour reconnaître séparément la tension et l’intensité.

#### Solution

Les grandeurs sont uniformes et le volume est $S\ell$. Avec des composantes orientées le long du cylindre,

$$\begin{aligned}
p&=\int_{\mathrm{cylindre}}\vec j_0\cdot\vec E_0\,\mathrm dV\\
&=(E_0\ell)(j_0 S).
\end{aligned}$$

Le champ multiplié par la longueur est la chute de tension et la densité de courant multipliée par la section est l’intensité. On obtient **$p=ui$ en convention récepteur**. Cette relation donne la puissance instantanée $u(t)i(t)$ en régime lentement variable ; il ne s’agit pas d’une moyenne sur une période.

### Q18
> [!INDICATION]
> Employer la relation entre tension et courant déduite de la caractéristique flux-charge, à l’état effectivement atteint à l’instant considéré.

#### Solution

La tension du memristor est $M(q(t))i(t)$. Par conséquent,

$$\boxed{p(t)=M(q(t))\,i^2(t)}.$$

Le courant peut avoir n’importe quel signe : pour $M>0$, le dipôle absorbe de la puissance dans les deux sens de passage. À courant nul, il n’en absorbe plus, ce qui est compatible avec la conservation de son état.

## Partie II — A memristor is a pipe whose diameter varies

La résistance hydraulique se calcule d’abord pour **un rayon fixe**. On pourra ensuite comparer plusieurs rayons et discuter la condition supplémentaire pour que le tuyau se comporte en mémoire.

**II.A. — Modélisation d’un écoulement**

### Q19
> [!INDICATION]
> Distinguer les hypothèses sur le liquide, sur le régime temporel, sur la zone du tube étudiée et sur la condition au contact de la paroi.

#### Solution

On modélise le liquide par un fluide incompressible newtonien, de masse volumique et de viscosité constantes. Les pressions d’entrée et de sortie sont maintenues : on étudie le **régime établi**, après disparition du transitoire. L’écoulement lent est supposé laminaire.

Choisissons l’axe $z$ horizontal dans le sens entrée-sortie. Le tube est droit, à section circulaire constante ; on se place assez loin des extrémités pour négliger la mise en place du profil. Sans cause de mouvement azimutal, l’écoulement développé est parallèle à l’axe et axisymétrique. On cherche donc $\vec v=w(r)\vec e_z$. Le fluide adhère à la paroi immobile ; la vitesse ne doit pas diverger sur l’axe.

> [!PIEGE]
> « Développé » signifie que le **profil** ne change plus en avançant dans le tube, non que ce profil est uniforme sur la section. Une vitesse uniforme non nulle serait incompatible avec l’adhérence à la paroi.

### Q20
> [!INDICATION]
> Utiliser successivement le bilan local de masse et le bilan local de quantité de mouvement. Évaluer l’accélération convective pour une vitesse axiale qui varie avec le rayon.

> [!INDICATION]
> Si le poids est conservé, l’absorber dans une pression modifiée avant de séparer les projections transverses et la projection axiale.

#### Solution

Pour un fluide incompressible, **la continuité** s’écrit $\nabla\cdot\vec v=0$. Avec une seule composante axiale, elle donne $\partial v_z/\partial z=0$, conformément au profil développé. Bien que deux filets de rayons différents n’aient pas la même vitesse, une particule reste sur son filet. Ainsi $(\vec v\cdot\nabla)\vec v=w\,\partial_z\vec v=\vec 0$. La dérivée temporelle est nulle par stationnarité.

Le deuxième bilan est **l’équation de Navier–Stokes**. Si $h$ est l’altitude, $\rho\vec g=-\nabla(\rho gh)$ ; en posant $\Pi=p+\rho gh$, on obtient

$$\nabla\Pi=\eta\Delta\vec v.$$

Le laplacien de la vitesse n’a qu’une composante axiale, donc $\Pi$ ne varie pas transversalement. La projection sur $z$ s’écrit

$$\boxed{\frac{\mathrm d\Pi}{\mathrm dz}=\eta\,\frac1r\frac{\mathrm d}{\mathrm dr}\left(r\frac{\mathrm dw}{\mathrm dr}\right)}.$$

À gauche figure une fonction de $z$, à droite une fonction de $r$. Leur valeur commune est constante. En comparant l’entrée et la sortie à même altitude dans le tube horizontal, on trouve

$$\frac{\mathrm d\Pi}{\mathrm dz}=-\frac{P_e-P_s}{\ell}.$$

### Q21
> [!INDICATION]
> Multiplier l’équation radiale du profil par $r$ avant d’intégrer. Pour chacune des deux constantes, identifier la condition physique qui permet de la fixer.

#### Solution

Écrivons $\Delta P=P_e-P_s>0$. L’équation obtenue est

$$\frac{\mathrm d}{\mathrm dr}(r w')=-\frac{\Delta P}{\eta\ell}r.$$

Après intégration,

$$w'=-\frac{\Delta P}{2\eta\ell}r+\frac{C_1}{r}.$$

Si $C_1$ n’était pas nul, $w$ comporterait un terme logarithmique divergent sur l’axe. La régularité impose donc $C_1=0$. Il reste une parabole $w(r)=C_2-\Delta P\,r^2/(4\eta\ell)$ ; l’adhérence $w(a)=0$ fixe $C_2$. D’où

$$\boxed{\vec v(r)=\frac{P_e-P_s}{4\eta\ell}(a^2-r^2)\vec e_z}.$$

Deux contrôles : la vitesse est positive vers la sortie et sa dérivée est nulle sur l’axe, où la vitesse est maximale.

### Q22
> [!INDICATION]
> Décomposer le disque en couronnes sur chacune desquelles la vitesse est constante. Quelle est l’aire élémentaire d’une couronne ?

#### Solution

Le débit est le flux de la vitesse, et non le produit de la vitesse centrale par la section. Une couronne comprise entre $r$ et $r+\mathrm dr$ contribue de $w(r)\,2\pi r\,\mathrm dr$. Ainsi,

$$\begin{aligned}
D_{\mathrm{vol}}&=\int_0^a 2\pi r\,w(r)\,\mathrm dr\\
&=\frac{\pi\Delta P}{2\eta\ell}\left[\frac{a^2r^2}{2}-\frac{r^4}{4}\right]_0^a.
\end{aligned}$$

On obtient la loi de Poiseuille :

$$\boxed{D_{\mathrm{vol}}=\frac{\pi a^4}{8\eta\ell}\Delta P}.$$

> [!METHODE]
> Diviser le résultat par $\pi a^2$ : on trouve une vitesse moyenne égale à la moitié de la vitesse centrale. Ce contrôle décèle l’oubli du facteur $r$ dans l’élément d’aire.

**II.B. — Résistance hydraulique**

### Q23
> [!INDICATION]
> Dans chaque domaine, chercher d’abord ce qui s’écoule par unité de temps. Chercher ensuite quelle différence entre l’entrée et la sortie entretient ce débit.

#### Solution

La tension est la différence de potentiel qui entretient un débit de charge. Dans le tube horizontal, la chute de pression entretient un débit de volume. Un troisième exemple est la conduction de chaleur en régime stationnaire : l’écart de température entretient un débit d’énergie thermique.

| Élément de l’analogie | Électricité | Hydraulique | Thermique |
|---|---|---|---|
| Quantité transférée | charge | volume de liquide | énergie thermique |
| Débit | intensité $i$ | $D_{\mathrm{vol}}$ | puissance thermique $\dot Q_{\mathrm{th}}$ |
| Différence motrice | $u$ | $P_e-P_s$ | $T_{\mathrm{chaud}}-T_{\mathrm{froid}}$ |
| Loi de résistance | $u=Ri$ | $\Delta P=R_{\mathrm{hyd}}D_{\mathrm{vol}}$ | $\Delta T=R_{\mathrm{th}}\dot Q_{\mathrm{th}}$ |

Ainsi, pour un mur plan d’épaisseur $e$, de conductivité thermique $\lambda$ constante et de section $S$, la loi de Fourier stationnaire donne $R_{\mathrm{th}}=e/(\lambda S)$. Cette résistance se mesure en kelvins par watt. L’analogie porte sur **la structure des lois**, non sur l’identité des unités.

### Q24
> [!INDICATION]
> Prendre le rapport demandé dans l’ordre de la définition. Vérifier l’effet que devrait avoir une augmentation de la viscosité.

#### Solution

La loi de Q22 exprime le débit en fonction de la chute de pression. Pour lire la résistance, il faut l’inverser :

$$\Delta P=\frac{8\eta\ell}{\pi a^4}D_{\mathrm{vol}}.$$

On identifie donc

$$\boxed{R_{\mathrm{hyd}}=\frac{8\eta\ell}{\pi a^4}}.$$

Son unité est $\mathrm{Pa\,s\,m^{-3}}$. Une plus forte viscosité ou un tube plus long augmente la résistance ; une augmentation de rayon la fait chuter fortement.

### Q25
> [!INDICATION]
> Comparer un tuyau qui change de rayon en réponse au débit **actuel** et un tuyau qui reste déformé après le passage du fluide. Lequel pourrait distinguer deux histoires d’écoulement ?

#### Solution

Le rayon est un bon moyen de régler la résistance : celle-ci varie comme $a^{-4}$. Par exemple, doubler le diamètre revient à doubler le rayon et divise $R_{\mathrm{hyd}}$ par $2^4=16$.

Mais cela ne suffit pas pour une mémoire. Notons le volume algébrique écoulé depuis une origine

$$V(t)=\int_0^t D_{\mathrm{vol}}(s)\,\mathrm ds.$$

Si, dans une succession de régimes quasi stationnaires, le rayon est déterminé par $V$ pour un état initial donné, on obtient la loi $\Delta P=R_{\mathrm{hyd}}(a(V))D_{\mathrm{vol}}$. Le sens du passage importe et, à débit nul, l’état est conservé. **C’est dans ce sens que l’image est appropriée.** Une loi univoque $a=a(D_{\mathrm{vol}})$, sans dépendance au passé, ne donnerait qu’une résistance éventuellement non linéaire.

## Partie III — Le memristor des HP Labs

Le film a deux portions de même section, séparées par une frontière mobile. À chaque instant on calcule une résistance de série ordinaire ; c’est l’évolution de la longueur dopée entre deux instants qui demande un modèle supplémentaire.

### Q26
> [!INDICATION]
> Les résistances annoncées concernent chacune le film **entier**. Calculer les résistances pour les longueurs effectivement occupées, puis regarder comment le courant traverse les deux portions.

#### Solution

Si le film était dopé partout, sa résistance par unité de longueur vaudrait $R_{\mathrm{on}}/\ell$. La zone dopée de longueur $z_0$ contribue donc pour $R_{\mathrm{on}}z_0/\ell$. De même, la partie non dopée contribue pour $R_{\mathrm{off}}(\ell-z_0)/\ell$. Le courant passe successivement dans les deux ; leurs chutes de tension s’ajoutent.

$$\boxed{R_{\mathrm{memo}}=R_{\mathrm{off}}+(R_{\mathrm{on}}-R_{\mathrm{off}})\frac{z_0}{\ell}}.$$

> [!METHODE]
> Tester les deux extrêmes : $z_0=0$ doit donner $R_{\mathrm{off}}$, et $z_0=\ell$ doit donner $R_{\mathrm{on}}$. Ce test fixe aussi le signe de l’effet d’une avancée de la frontière.

### Q27
> [!INDICATION]
> Chercher le champ subi par les lacunes dans la zone où elles sont présentes. Quelle fraction de la tension totale faut-il diviser par la longueur dopée ?

#### Solution

À l’instant considéré, la zone dopée a pour résistance $R_{\mathrm{on}}z/\ell$. Sa chute de tension est donc $u_{\mathrm d}=R_{\mathrm{on}}zi/\ell$. Sur cette longueur $z$, le champ longitudinal est uniforme et vaut

$$E_{\mathrm d}=\frac{R_{\mathrm{on}}}{\ell}i.$$

On reconnaît dans la loi de l’énoncé $\dot z=\mu E_{\mathrm d}$ : la frontière suit la dérive de défauts modélisés comme des porteurs de charge $+2e$. Leur mobilité est positive. Avec le signe du courant choisi dans l’énoncé, un courant positif augmente $z$, un courant négatif le diminue, tant que la frontière est mobile dans le film.

> [!PIEGE]
> Le champ de dérive n’est pas en général $u/\ell$ avec $u$ la tension **totale**. Le courant est le même dans les deux zones mais les champs y sont différents, car les conductivités diffèrent.

### Q28
> [!INDICATION]
> Intégrer la vitesse de la frontière avec sa condition initiale. Pour le « cas le plus défavorable », chercher la position de départ la plus éloignée de l’état demandé.

#### Solution

Ici $q(t)$ désigne de nouveau une **charge transférée dans le circuit**, comptée depuis zéro, et non la charge d’une lacune. L’intégration de la loi de Q27 donne

$$\begin{aligned}
z(t)-z_0&=\frac{\mu R_{\mathrm{on}}}{\ell}\int_0^t i(s)\,\mathrm ds\\
&=\frac{\mu R_{\mathrm{on}}}{\ell}q(t).
\end{aligned}$$

La résistance est minimale quand la totalité du film est dopée. En imposant $z(t)=\ell$, on trouve une charge positive nécessaire

$$Q_{\mathrm{on}}(z_0)=\frac{\ell(\ell-z_0)}{\mu R_{\mathrm{on}}}.$$

Cette charge est maximale pour un départ à $z_0=0$. La charge minimale qui suffit **même en partant de cet état** est donc

$$\boxed{Q_{\min}=\frac{\ell^2}{\mu R_{\mathrm{on}}}}.$$

La valeur de $\mu$ n’étant pas fournie, le résultat reste littéral. Il permet d’écrire la loi sous la forme simple $z/\ell=z_0/\ell+q/Q_{\min}$ avant saturation.

### Q29
> [!INDICATION]
> Dans la résistance de Q26, remplacer la fraction dopée initiale par sa valeur à l’instant courant. Isoler la contribution déjà présente avant le passage du courant.

> [!INDICATION]
> Pour discuter l’échelle du dispositif, examiner la charge nécessaire à une variation donnée de la **fraction** dopée, pas seulement au déplacement d’une distance donnée.

#### Solution

À l’instant courant, la résistance vaut $R_{\mathrm{off}}+(R_{\mathrm{on}}-R_{\mathrm{off}})z/\ell$. La substitution de Q28 fait apparaître le terme initial $R_{\mathrm{memo}}$, d’où

$$\boxed{M(q)=R_{\mathrm{memo}}-(R_{\mathrm{off}}-R_{\mathrm{on}})\frac{q}{Q_{\min}}}.$$

Un transfert positif abaisse bien la résistance. Une petite excursion de charge devant $Q_{\min}$ ne change que peu la fraction dopée. Au contraire, une charge de l’ordre de $Q_{\min}$ peut faire basculer le dispositif entre deux résistances dont le rapport est de l’ordre de 100.

À $\mu$ et $R_{\mathrm{on}}$ donnés, $Q_{\min}$ varie comme $\ell^2$. Une faible longueur augmente le champ de dérive pour une même valeur de $R_{\mathrm{on}}i$ et diminue en même temps la distance à parcourir. L’effet du déplacement des lacunes devient ainsi sensible à l’échelle nanométrique.

> [!PIEGE]
> Cette loi affine n’autorise pas des valeurs arbitraires de $q$. Elle provient d’une position dans le film : dès qu’elle prédirait $z<0$ ou $z>\ell$, ce n’est plus la loi de déplacement à utiliser.

### Q30
> [!INDICATION]
> Calculer d’abord la variable commune aux trois lois : la charge passée depuis la mise en route. Pour obtenir le flux, est-il plus simple d’intégrer en temps ou en charge ?

> [!INDICATION]
> Garder la différence exacte des deux résistances jusqu’à la dernière ligne. Tester la formule obtenue pour un film initialement non dopé, puis pour un film entièrement dopé.

#### Solution

Posons $A=i_0/\omega$ et $f(t)=1-\cos\omega t$. La primitive du courant, nulle à $t=0$, est

$$\boxed{q(t)=Af(t)}.$$

Ici $z_0=0$ : l’état initial est l’état de forte résistance. Écrivons $\Delta R=R_{\mathrm{off}}-R_{\mathrm{on}}$. Avec la loi affine de Q29, le flux se calcule sans intégrer un produit de fonctions trigonométriques :

$$\begin{aligned}
\phi(t)&=\int_0^{q(t)}\left(R_{\mathrm{off}}-\frac{\Delta R}{Q_{\min}}q'\right)\,\mathrm dq'\\
&=R_{\mathrm{off}}q(t)-\frac{\Delta R}{2Q_{\min}}q^2(t).
\end{aligned}$$

Pour la tension, une multiplication suffit :

$$u(t)=\left(R_{\mathrm{off}}-\frac{\Delta R}{Q_{\min}}q(t)\right)i_0\sin(\omega t).$$

Sous l’hypothèse $R_{\mathrm{off}}\gg R_{\mathrm{on}}$, on peut prendre $\Delta R\simeq R_{\mathrm{off}}$. Les expressions temporelles demandées sont donc, avec la charge donnée plus haut,

$$\boxed{\phi(t)\simeq R_{\mathrm{off}}A(1-\cos\omega t)\left[1-\frac{A}{2Q_{\min}}(1-\cos\omega t)\right]}$$

$$\boxed{u(t)\simeq R_{\mathrm{off}}i_0\sin(\omega t)\left[1-\frac{A}{Q_{\min}}(1-\cos\omega t)\right]}.$$

**Domaine de validité.** Le maximum de charge sur une période est $2A$. Pour décrire tout le cycle sans dépasser la borne $z=\ell$, il faut $2A\leqslant Q_{\min}$. Sinon, la formule de $q(t)$, fixée par le courant imposé, reste valable, mais les formules de flux et de tension demandent une loi de saturation après l’arrivée de la frontière au bord. Même à $q=Q_{\min}$, la résistance exacte est $R_{\mathrm{on}}$, et non zéro.

> [!METHODE]
> Un contrôle du facteur $1/2$ consiste à dériver le résultat en charge : on doit retrouver $M(q)$. En dérivant ensuite en temps, on doit retrouver $u(t)$.

### Q31
> [!INDICATION]
> Identifier d’abord la grandeur portée en ordonnée : les axes ne sont pas ceux de Q8. À tension donnée, que signifieraient deux ordonnées distinctes ? Que chercher au voisinage de l’excitation nulle ?

#### Solution

Une résistance fixe donnerait une seule droite passant par l’origine. La signature recherchée pour le film est une **caractéristique à deux branches**, avec un passage commun au voisinage de $(0,0)$ : pour une même tension, le courant dépend de l’état préparé par le parcours antérieur. C’est une hystérésis pincée, compatible avec le mécanisme de déplacement de la frontière.

L’ordonnée est ici $i$. Le rapport $i/u$ mesure donc une **conductance**. Sur la branche à fort courant en valeur absolue pour une tension donnée, la zone dopée est plus étendue ; sur la branche à faible courant, la zone non dopée contribue davantage à la résistance. Avec $M>0$, le modèle situe les branches dans les quadrants où $u$ et $i$ ont le même signe. Le point à excitation nulle n’identifie pas à lui seul l’état : on doit sonder la réponse à une petite tension.

Ce commentaire indique comment confronter l’expérience au modèle. Le tracé fin de la figure 6 n’est pas conservé dans le texte fourni : une valeur de seuil, une pente mesurée, le degré de symétrie ou la précision du passage à zéro ne peuvent pas être établis ici.

## Bilan

Trois méthodes sont transposables à d’autres sujets :

1. **Identifier la grandeur d’état.** Pour le memristor, intégrer le courant est plus utile que chercher une loi univoque $u(i)$. Pour le conducteur inertiel, c’est au contraire l’équation différentielle de la vitesse qui rend compte du déphasage.
2. **Passer du local au global par la bonne intégrale.** L’intégration de $\vec j\cdot\vec E$ donne une puissance ; celle de la vitesse sur la section donne un débit. Remplacer un champ par sa valeur centrale n’est justifié que s’il est uniforme.
3. **Tester les limites géométriques avant d’interpréter une formule.** Dans le tube, la résistance doit croître lorsque le rayon diminue. Dans le film, elle doit rester entre $R_{\mathrm{on}}$ et $R_{\mathrm{off}}$. Une formule qui sort de cet intervalle signale une extrapolation du modèle, non une résistance négative mesurée.

Le contrôle expérimental décisif pour la **rétention** serait de préparer deux états, de couper l’excitation, puis de relire la résistance après un délai. La boucle indique comment distinguer les états ; c’est leur conservation à courant nul qui en fait une mémoire non volatile.
