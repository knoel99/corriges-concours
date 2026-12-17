# Mines-Ponts PSI — Physique 1 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve comporte 29 questions en 3 heures, sans calculatrice. La partie I définit le memristor par une relation entre flux et charge, puis étudie la conduction électrique à l'échelle des porteurs. La partie II construit une analogie hydraulique à partir de la loi de Hagen-Poiseuille. La partie III identifie la grandeur qui garde la mémoire du courant dans un film de dioxyde de titane : la position d'une frontière de dopage.

## Partie I — Généralités sur les memristors

**I.A. — Le quatrième dipôle**

### Q1
#### Solution

En convention récepteur, pour des coefficients constants et en notant $\phi$ le flux propre lié à la bobine :

| Arête | Dipôle | Relation | Unité du coefficient |
|---|---|---|---|
| 1 | Condensateur | $q=Cu$ | farad ($\mathrm F$) |
| 2 | Résistor | $u=Ri$ | ohm ($\Omega$) |
| 3 | Bobine | $\phi=Li$ | henry ($\mathrm H$) |

Pour le condensateur, $q$ est la charge de l'armature où entre le courant de référence.

### Q2
#### Solution

Le courant est le débit algébrique de charge :

$$\boxed{i=\frac{\mathrm dq}{\mathrm dt}}$$

Pour un contour fixe, l'équation de Maxwell-Faraday, intégrée par le théorème de Stokes, donne la force électromotrice induite :

$$\mathcal E_{\mathrm{ind}}=\oint \vec E\cdot\mathrm d\vec\ell=-\frac{\mathrm d\phi}{\mathrm dt}$$

La chute de tension aux bornes d'un enroulement idéal en convention récepteur est l'opposé de cette f.é.m., d'où

$$\boxed{u=\frac{\mathrm d\phi}{\mathrm dt}}$$

Dans le carré des dipôles, on généralise la variable de flux en posant $\phi(t)-\phi(0)=\int_0^t u(t')\,\mathrm dt'$. Pour un dipôle quelconque, ce « flux » de circuit ne s'identifie pas nécessairement à un flux magnétique propre mesurable.

### Q3
#### Solution

En différentiant les trois lois de proportionnalité et en écrivant les deux lois d'évolution :

| Relation | Forme différentielle |
|---|---|
| 1 : charge–tension | $\mathrm dq=C\,\mathrm du$ |
| 2 : tension–courant | $\mathrm du=R\,\mathrm di$ |
| 3 : flux–courant | $\mathrm d\phi=L\,\mathrm di$ |
| 4 : charge–courant | $\mathrm dq=i\,\mathrm dt$ |
| 5 : flux–tension | $\mathrm d\phi=u\,\mathrm dt$ |

### Q4
#### Solution

La memristance $M(q)=\mathrm d\phi/\mathrm dq$ se mesure en webers par coulomb. Le weber vaut un volt-seconde, le coulomb un ampère-seconde : leur quotient est le volt par ampère, donc **l'ohm**. La dérivation de $\phi(q(t))$ donne la loi aux bornes :

$$\boxed{u(t)=M(q(t))\,i(t)}$$

### Q5
#### Solution

En série, les dipôles sont parcourus par le même courant ; leurs tensions s'ajoutent. Il vient $u=[M_1(q_1)+M_2(q_2)]i$, soit

$$\boxed{M_{\mathrm s}=M_1(q_1)+M_2(q_2)}$$

Les incréments de charge sont identiques, même si les états initiaux sont différents.

En parallèle, la tension est commune et les courants s'ajoutent. Pour des memristances non nulles, $i=u/M_1+u/M_2$, donc

$$\boxed{M_{\mathrm p}=\frac{M_1(q_1)M_2(q_2)}{M_1(q_1)+M_2(q_2)}}$$

Chaque memristance s'évalue dans son propre état ; en parallèle, c'est l'incrément de flux qui est commun, non celui de charge.

### Q6
#### Solution

Posons $A=i_0/\omega$ et $x=\omega t$. Avant $t=0$, la charge est constante et nulle. Pour $t\geq 0$, l'intégration du courant depuis l'état initial donne

$$\boxed{q(t)=A(1-\cos\omega t)}$$

Tracé sur un même axe de temps : `i` représente $i/i_0$, `q` représente $q/A$ et `*` une coïncidence des ordonnées normalisées.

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

Le tracé se répète avec la période $T=2\pi/\omega$ : la charge croît de $0$ à $2A$ pendant l'alternance positive et redescend à zéro pendant l'alternance négative.

### Q7
#### Solution

La courbe de $\phi$ monte de $0$ à $\phi(2A)$ sur la première demi-période, puis redescend symétriquement. L'ordonnée de $u$ se lit sur la **pente** de cette courbe. Soit $t_*$ l'instant de plus forte pente montante. Le tracé superposé a les repères suivants, à répéter périodiquement :

| Temps | $0$ | $t_*$ | $T/2$ | $T-t_*$ | $T$ |
|---|---|---|---|---|---|
| $\phi$ | $0$ | croît, pente maximale | $\phi(2A)$, tangente horizontale | décroît, pente minimale | $0$ |
| $u$ | $0$ | maximum positif | $0$ | minimum négatif | $0$ |

Le lobe positif de $u$ culmine **après** $T/4$ : à cet instant $i$ est maximal mais le facteur $M(q)=\alpha+\beta q^2$ est encore croissant. Le lobe négatif est son symétrique par rapport au point $(T/2,0)$.

### Q8
#### Solution

Pour un même courant non nul, les deux passages au cours d'une alternance ne correspondent pas à la même charge. La branche de faible $|u|$ a une faible résistance instantanée $u/i$ : elle est **conductrice**. La branche de fort $|u|$ a une résistance plus élevée : à tension donnée, elle laisse passer moins de courant.

Près de l'origine, les deux valeurs limites de $u/i$ sont $\alpha$ et $\alpha+4\beta A^2$, selon que $q$ vaut $0$ ou $2A$ au passage par zéro. **Le blocage est relatif** : le modèle a une memristance finie et non un état de circuit ouvert.

### Q9
#### Solution

Il s'agit d'une **hystérésis** : la caractéristique décrit une boucle pincée, non une courbe univoque indépendante du passé. Deux exemples :

- dans un ferromagnétique, l'aimantation à champ donné dépend du sens du balayage ; une aimantation rémanente peut subsister après suppression du champ ;
- dans un comparateur à hystérésis, le seuil de basculement à entrée croissante diffère du seuil à entrée décroissante ; entre les deux seuils, la sortie dépend du basculement précédent.

Une impulsion de courant modifie la charge cumulée et écrit ainsi une valeur de memristance. Deux valeurs suffisamment distinctes peuvent coder un bit ; une faible impulsion de lecture permet de les distinguer par le rapport tension/courant, sans changement appréciable de charge.

### Q10
#### Solution

Les deux branches se rejoignent en **$(i,u)=(0,0)$ avec des pentes distinctes** : deux états résistifs sont compatibles avec l'absence d'alimentation. Si l'on interrompt le courant dans l'un de ces états, $\dot q=0$ ; $q$ et donc $M(q)$ se conservent sans puissance reçue. C'est la non-volatilité dans le modèle idéal. Le pincement du cycle seul ne constitue pas une mesure expérimentale de durée de rétention.

**I.B. — Conductivité**

### Q11
#### Solution

La deuxième loi de Newton appliquée à un porteur, avec le freinage moyen donné, conduit à

$$\frac{\mathrm d\vec v}{\mathrm dt}+\frac{\vec v}{\tau}=\frac qm\vec E_0$$

Sous champ constant, la solution est

$$\boxed{\vec v(t)=\frac{q\tau}{m}\vec E_0+\vec K e^{-t/\tau}}$$

Le vecteur $\vec K$ est constant. La vitesse permanente est $\vec v_\infty=(q\tau/m)\vec E_0$. Le transitoire devient négligeable après quelques $\tau$ ; avec $\tau$ de l'ordre de $10^{-12}\ \mathrm s$, l'hypothèse est peu contraignante aux échelles de temps usuelles.

### Q12
#### Solution

La définition vectorielle donnée conduit à la mobilité **algébrique**

$$\boxed{\mu=\frac{q\tau}{m}}$$

Son unité est $\mathrm{m^2\,V^{-1}\,s^{-1}}$. La densité de courant de porteurs de vitesse moyenne $\vec v$ vaut $\vec j_0=nq\vec v$ ; son flux à travers une section orientée donne l'intensité. La relation $\vec j_0=\gamma_0\vec E_0$ est la **loi d'Ohm locale**, avec

$$\boxed{\gamma_0=\frac{nq^2\tau}{m}}$$

La conductivité est positive, y compris pour des porteurs négatifs.

### Q13
#### Solution

En orientant l'axe dans le sens du courant de référence, $U_0=\ell E_{0z}$ et $I_0=Sj_{0z}$. La loi d'Ohm locale donne donc

$$\boxed{R_0=\frac{\ell}{\gamma_0 S}}$$

### Q14
#### Solution

Dans le modèle du résistor idéal, ou en régime assez lent pour appliquer à chaque instant la loi d'Ohm précédente,

$$\boxed{u(t)=R_0 i(t)}$$

Deux courants ayant la même valeur à l'instant considéré donnent la même tension, quelle qu'ait été leur évolution antérieure. La résistance est en ce sens **sans mémoire**.

### Q15
#### Solution

En régime sinusoïdal établi, avec la convention $e^{\mathrm j\omega t}$, l'équation de Q11 appliquée au champ variable, puis multipliée par $nq\tau$, donne

$$(1+\mathrm j\omega\tau)\,\underline{\vec j}=\gamma_0\,\underline{\vec E}$$

La tension et l'intensité s'obtiennent en multipliant les composantes axiales du champ et de la densité de courant par $\ell$ et $S$, respectivement. D'où

$$\boxed{Z=R_0(1+\mathrm j\omega\tau)}$$

C'est un **résistor $R_0$ en série avec une inductance $L_{\mathrm c}=R_0\tau$**. La tension est en avance de $\arctan(\omega\tau)$ sur le courant ; en temporel, elle comporte le terme $L_{\mathrm c}\,\mathrm di/\mathrm dt$ en plus du terme ohmique. Le comportement est résistif pour $\omega\tau\ll1$ et principalement inductif pour $\omega\tau\gg1$ dans ce modèle. L'inductance traduit l'inertie des porteurs, dont la vitesse ne peut s'ajuster instantanément au champ.

### Q16
#### Solution

La puissance de la force électrique sur un porteur est

$$\boxed{\mathcal P_q=q\vec E_0\cdot\vec v=\frac{q^2\tau}{m}E_0^2}$$

En multipliant par le nombre de porteurs par unité de volume, on obtient la densité volumique de puissance, en $\mathrm{W\,m^{-3}}$ :

$$\boxed{p_{\mathrm v}=\vec j_0\cdot\vec E_0=\gamma_0 E_0^2}$$

### Q17
#### Solution

Le champ et le courant sont axiaux et uniformes. L'intégration de la puissance volumique sur le cylindre donne

$$p=(\ell E_{0z})(S j_{0z})$$

Le premier facteur est la chute de tension, le second l'intensité, d'où **$p=ui$ en convention récepteur**.

### Q18
#### Solution

Comme $u=M(q)i$, la puissance instantanée reçue est

$$\boxed{p(t)=M(q(t))\,i^2(t)}$$

Elle est positive ou nulle pour un memristor passif de memristance positive ou nulle.

## Partie II — A memristor is a pipe whose diameter varies

**II.A. — Modèle**

### Q19
#### Solution

On suppose le liquide **newtonien et incompressible**, de masse volumique $\rho$ et de viscosité dynamique $\eta$ constantes. Le tube est rectiligne, de section uniforme et fixe pendant la mesure. Sous différence de pression constante, on étudie l'écoulement permanent, laminaire et établi loin des extrémités. La vitesse est axiale et axisymétrique, $\vec v=v_z(r)\vec e_z$, avec adhérence à la paroi. Le tube étant horizontal, la pesanteur n'a pas de composante axiale.

### Q20
#### Solution

Le rapport $\ell/d$ est sans dimension et $\rho V^2$ a la dimension d'une pression : **$f$ est sans dimension**. La faible vitesse et le petit diamètre motivent l'hypothèse laminaire, à vérifier par le nombre de Reynolds $\mathrm{Re}=\rho Vd/\eta$.

Dans le diagramme de Moody, la branche laminaire est de pente $-1$ en axes logarithmiques. Avec la définition de $f$ du sujet (facteur de Darcy), sa loi est

$$\boxed{f=\frac{64}{\mathrm{Re}}}$$

Le coefficient peut être retrouvé sans lecture chiffrée du graphe. Posons $b=d/2$ et $\Delta P=P_e-P_s$. L'équilibre axial d'un cylindre de fluide de rayon $r$ donne $2\pi r\ell\eta\,v_z'(r)=-\pi r^2\Delta P$. Par intégration avec $v_z(b)=0$, le profil est $v_z(r)=\Delta P(b^2-r^2)/(4\eta\ell)$. Sa moyenne sur la section vaut $V=\Delta P\,d^2/(32\eta\ell)$, ce qui redonne le facteur annoncé.

### Q21
#### Solution

En substituant $64/\mathrm{Re}$ dans la loi de friction, on trouve $\Delta P=32\eta\ell V/d^2$. Or $D_{\mathrm{vol}}=V\pi d^2/4$. La loi de Hagen-Poiseuille s'écrit donc

$$\boxed{P_e-P_s=\frac{128\eta\ell}{\pi d^4}\,D_{\mathrm{vol}}}$$

**II.B. — Résistance hydraulique d'un tuyau**

### Q22
#### Solution

La résistance hydraulique est le quotient de la chute de pression par le débit volumique :

$$\boxed{R_{\mathrm h}=\frac{128\eta\ell}{\pi d^4}}$$

Son unité est $\mathrm{Pa\,s\,m^{-3}}$. La pression correspond au potentiel électrique, $\Delta P$ à la tension, le volume transporté à la charge et $D_{\mathrm{vol}}$ à l'intensité. La puissance mécanique dissipée $\Delta P\,D_{\mathrm{vol}}$ correspond à $ui$. L'additivité des chutes de pression en série et celle des débits en dérivation conduisent aux mêmes règles d'association que pour des résistances électriques.

Les deux résistances sont proportionnelles à $\ell$, mais **$R_{\mathrm h}$ varie en $1/S^2$, contre $1/S$ pour le conducteur ohmique**. L'adhérence à la paroi et le cisaillement visqueux imposent ici un profil parabolique. La linéarité hydraulique suppose notamment le régime laminaire.

En conduction thermique stationnaire unidimensionnelle, une barre de conductivité $\lambda$ vérifie $\Delta T=R_{\mathrm{th}}\dot Q_{\mathrm{th}}$, avec

$$\boxed{R_{\mathrm{th}}=\frac{\ell}{\lambda S}}$$

La différence de température joue le rôle de la tension et la puissance thermique transférée celui du courant. Cette dernière est déjà un débit d'énergie : le produit $\Delta T\,\dot Q_{\mathrm{th}}$ n'est pas une puissance.

### Q23
#### Solution

**Oui, si le diamètre est une variable d'état.** Un élargissement réduit fortement $R_{\mathrm h}$ et un rétrécissement l'augmente. Pour imiter un memristor contrôlé par la charge, le diamètre doit dépendre du **volume algébrique écoulé** depuis un état initial, et demeurer inchangé à débit nul. Un diamètre qui dépendrait seulement du débit instantané, même signé, ne donnerait qu'une résistance hydraulique variable sans mémoire.

## Partie III — Le memristor des HP Labs

### Q24
#### Solution

La région dopée a la longueur $z_0$ et la région non dopée la longueur $\ell-z_0$. À section constante, les résistances de ces deux régions en série sont proportionnelles à leurs longueurs respectives. Ainsi

$$\boxed{R_{\mathrm{memo}}=R_{\mathrm{on}}\frac{z_0}{\ell}+R_{\mathrm{off}}\left(1-\frac{z_0}{\ell}\right)}$$

On retrouve $R_{\mathrm{off}}$ pour $z_0=0$ et $R_{\mathrm{on}}$ pour $z_0=\ell$.

### Q25
#### Solution

La chute de tension dans la zone dopée vaut $u_{\mathrm d}=R_{\mathrm{on}}(z/\ell)i$. Le champ axial dans cette zone vaut donc $E_{\mathrm d}=R_{\mathrm{on}}i/\ell$. L'équation donnée identifie la vitesse de la frontière à la vitesse de dérive $\mu E_{\mathrm d}$ des lacunes positives. **Un courant positif étend la région dopée et diminue la résistance** ; un courant négatif la fait reculer. À courant nul, la frontière reste en place.

### Q26
#### Solution

La charge transportée depuis l'instant initial est $q(t)=\int_0^t i(t')\,\mathrm dt'$. Avant toute saturation aux extrémités, l'intégration de la loi de dérive donne

$$\boxed{z(t)=z_0+\frac{\mu R_{\mathrm{on}}}{\ell}q(t)}$$

L'état le plus conducteur correspond à $z=\ell$. Il faut donc apporter une charge positive $\ell(\ell-z_0)/(\mu R_{\mathrm{on}})$. Le cas le plus défavorable est le film initialement non dopé, $z_0=0$ :

$$\boxed{Q_{\min}=\frac{\ell^2}{\mu R_{\mathrm{on}}}}$$

### Q27
#### Solution

En remplaçant $z_0$ par $z(t)$ dans la loi de résistance de Q24, puis en utilisant Q26, on obtient

$$\boxed{M(q)=R_{\mathrm{memo}}-(R_{\mathrm{off}}-R_{\mathrm{on}})\frac{q}{Q_{\min}}}$$

Cette loi s'applique pour une frontière dans le film. Le déplacement relatif $(z-z_0)/\ell$ vaut $\mu R_{\mathrm{on}}q/\ell^2$. À mobilité et $R_{\mathrm{on}}$ données, une longueur nanométrique permet donc de modifier une fraction appréciable du film, et ainsi sa résistance, avec une très faible charge transportée.

### Q28
#### Solution

Posons $A=i_0/\omega$ et $Q=Q_{\min}$. Avec $z_0=0$, la résistance initiale est $R_{\mathrm{off}}$. L'intégration du courant donne

$$\boxed{q(t)=A(1-\cos\omega t)}$$

En intégrant $\mathrm d\phi=M(q)\,\mathrm dq$ à partir du flux nul, on trouve, avant approximation,

$$\phi(t)=R_{\mathrm{off}}q(t)-\frac{R_{\mathrm{off}}-R_{\mathrm{on}}}{2Q}\,q^2(t)$$

Pour $R_{\mathrm{off}}\gg R_{\mathrm{on}}$, il vient

$$\boxed{\phi(t)\simeq R_{\mathrm{off}}A(1-\cos\omega t)\left[1-\frac{A}{2Q}(1-\cos\omega t)\right]}$$

La tension exacte dans le modèle linéaire est $u=M(q(t))i(t)$. À la même approximation,

$$\boxed{u(t)\simeq R_{\mathrm{off}}i_0\sin\omega t\left[1-\frac{A}{Q}(1-\cos\omega t)\right]}$$

Pour que la frontière reste dans le film sur tout le cycle, il faut $2A\leq Q$. À l'approche de $q=Q$, il faut garder $R_{\mathrm{on}}$ pour évaluer correctement la faible résistance restante. Au-delà de la limite du film, la loi de dérive sans saturation ne s'applique plus.

### Q29
#### Solution

La caractéristique est cette fois présentée en **$i(u)$**. La signature attendue est une hystérésis pincée au voisinage de l'origine : à même tension non nulle, les trajets aller et retour correspondent à des courants différents. La branche de grand $|i/u|$ est la plus conductrice. La séparation des branches traduit le déplacement de la frontière ; le passage par l'origine est cohérent avec $u=M(q)i$ pour une memristance finie positive. La trace expérimentale n'étant pas restituée dans l'extrait, on ne peut pas en vérifier les pentes, la symétrie ni la précision du pincement.

## Bilan

Le résistor idéal impose une proportionnalité fixe entre $u$ et $i$. Le memristor impose une proportionnalité instantanée dont le coefficient dépend de la **charge déjà passée**. Dans le film, cette charge commande la fraction de longueur dopée ; dans l'analogie hydraulique, c'est le volume déjà écoulé qui devrait commander le diamètre. La mémoire de position subsiste au repos, à la différence du transitoire inertiel de conduction qui décroît sur la durée $\tau$.
