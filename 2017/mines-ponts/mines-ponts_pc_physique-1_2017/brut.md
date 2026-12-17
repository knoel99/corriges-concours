# Mines-Ponts PC — Physique 1 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve porte sur les **memristors**, dipôles dont la résistance dépend de la charge qui les a traversés. Elle comporte 31 questions, à traiter en 3 h sans calculatrice. La partie I établit les lois électriques et les compare à celles d’un conducteur ordinaire. La partie II construit une analogie hydraulique à partir de l’écoulement de Poiseuille. La partie III identifie la grandeur qui sert de mémoire dans un film de dioxyde de titane.

## Partie I — Généralités sur les memristors

**I.A. — Le quatrième dipôle**

### Q1
#### Solution

En convention récepteur, $q$ est la charge de l’armature où entre le courant du condensateur et $\phi$ le flux propre lié à la bobine, orienté par le courant.

| Repère du carré | Dipôle | Relation de proportionnalité | Unité du coefficient |
|---|---|---|---|
| 1 : $u,q$ | Condensateur | $q=Cu$ | farad ($\mathrm F$) |
| 2 : $u,i$ | Résistor | $u=Ri$ | ohm ($\Omega$) |
| 3 : $i,\phi$ | Bobine | $\phi=Li$ | henry ($\mathrm H$) |

### Q2
#### Solution

L’intensité est le débit algébrique de charge :

$$\boxed{i=\frac{\mathrm dq}{\mathrm dt}}$$

L’équation de Maxwell-Faraday est $\nabla\times\vec E=-\partial\vec B/\partial t$. Par le théorème de Stokes, pour un contour fixe et sa surface orientée, la force électromotrice induite vaut

$$e_{\mathrm{ind}}=\oint \vec E\cdot\mathrm d\vec\ell=-\frac{\mathrm d\phi}{\mathrm dt}.$$

Pour une bobine parfaite, la tension **réceptrice** est l’opposé de cette force électromotrice :

$$\boxed{u=\frac{\mathrm d\phi}{\mathrm dt}}$$

Pour un dipôle quelconque du carré, on utilise cette dernière relation pour définir la variable de flux par intégration de la tension ; elle n’implique pas que le dipôle soit une bobine.

### Q3
#### Solution

Les coefficients $C,R,L$ étant constants, on différentie les lois de Q1. Les deux autres relations viennent de Q2.

| Repère | Relation différentielle |
|---|---|
| 1 | $\mathrm dq=C\,\mathrm du$ |
| 2 | $\mathrm du=R\,\mathrm di$ |
| 3 | $\mathrm d\phi=L\,\mathrm di$ |
| 4 : $i,q$ | $\mathrm dq=i\,\mathrm dt$ |
| 5 : $u,\phi$ | $\mathrm d\phi=u\,\mathrm dt$ |

### Q4
#### Solution

La memristance est $M(q)=\mathrm d\phi/\mathrm dq$. Le weber vaut un volt-seconde et le coulomb un ampère-seconde : leur quotient est le volt par ampère, donc **l’ohm**. En dérivant $\phi(q(t))$ par rapport au temps, on retrouve cette dimension dans la loi

$$\boxed{u(t)=M(q(t))\,i(t)}.$$

### Q5
#### Solution

**En série**, le courant est commun et les tensions s’ajoutent. Comme $u_k=M_k i$, il vient

$$\boxed{M_{\mathrm s}=M_1+M_2}.$$

Les deux charges d’état ont subi la même variation, sans être nécessairement égales à l’instant initial.

**En parallèle**, la tension est commune et les courants $i_k=u/M_k$ s’ajoutent. Pour des memristances non nulles,

$$\boxed{M_{\mathrm p}=\frac{M_1M_2}{M_1+M_2}}.$$

Dans cette formule, chaque $M_k$ est évaluée à la charge de **sa branche** ; c’est la variation de flux qui est commune.

### Q6
#### Solution

Posons $A=i_0/\omega$ et $T=2\pi/\omega$. La condition $q(0)=0$ donne, pour $t\geqslant 0$,

$$\boxed{q(t)=\int_0^t i_0\sin(\omega s)\,\mathrm ds=A(1-\cos\omega t)}.$$

Pour $t<0$, $q=i=0$. Voici le tracé sur des axes communs en ordonnées réduites : les points de chaque série sont à relier par une sinusoïde lisse, puis à répéter avec la période $T$.

```text
      I : i/i₀     Q : q/A     X : point commun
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

### Q7
#### Solution

La tension est la **pente** de la courbe de $\phi(t)$. Avec $F(q)=\alpha q+\beta q^3/3$, on a $\phi(t)=F(q(t))$. Comme $F$ est croissante, le flux monte de $0$ à $F(2A)$, puis redescend à $0$. Ses tangentes aux extrema sont horizontales.

| Abscisse sur le tracé commun | $0$ | $t_m$ | $T/2$ | $T-t_m$ | $T$ |
|---|---|---|---|---|---|
| $\phi(t)$ | $0$ | croît, pente maximale | $F(2A)$ | décroît, pente minimale | $0$ |
| $u(t)$ | $0$ | maximum positif | $0$ | minimum négatif | $0$ |

Le premier lobe de $u$ est positif, le second en est l’image par symétrie centrale autour de $(T/2,0)$. Le maximum se situe après $T/4$ : dans $u=(\alpha+\beta q^2)i$, le facteur de $i$ continue de croître lorsque $i$ atteint son maximum. Le tracé se répète à chaque période.

### Q8
#### Solution

Dans le plan $(i,u)$, la pente de la droite joignant l’origine au point courant vaut $u/i=M(q)$. Près des deux passages à l’origine, elle tend respectivement vers $\alpha$ pour $q=0$ et vers $\alpha+4\beta A^2$ pour $q=2A$. **La branche de faible pente est la plus conductrice ; celle de forte pente exige une tension plus grande pour un même courant.** Il ne s’agit pas d’un blocage strict : les deux résistances sont finies.

### Q9
#### Solution

La caractéristique présente une **hystérésis** : à une même intensité peuvent correspondre deux tensions selon le parcours antérieur. La résistance $M(q)=\alpha+\beta q^2$ dépend de la charge algébrique cumulée, non de la seule intensité instantanée. On peut écrire une information en préparant deux valeurs distinctes de $M$, puis la lire en mesurant la résistance avec une impulsion qui déplace très peu de charge.

### Q10
#### Solution

La boucle est **pincée à l’origine** : les deux branches atteignent $u=i=0$, avec des pentes différentes. Si on coupe le courant à l’un de ces passages, $\dot q=0$ ; la valeur de $M(q)$ reste donc acquise, sans puissance de maintien. Le pincement illustre cette propriété ; la conservation de l’état à courant nul résulte de la loi du modèle.

**I.B. — Conductivité**

### Q11
#### Solution

Le principe fondamental de la dynamique appliqué à un porteur donne

$$m\frac{\mathrm d\vec v}{\mathrm dt}=q\vec E_0-\frac m\tau\vec v.$$

La solution est la somme d’une solution constante et du transitoire homogène :

$$\vec v(t)=\frac{q\tau}{m}\vec E_0+\vec K e^{-t/\tau}.$$

Ainsi,

$$\boxed{\vec v_{\mathrm{perm}}=\frac{q\tau}{m}\vec E_0}.$$

Avec $\tau$ de l’ordre de $10^{-12}\,\mathrm s$, attendre un temps très supérieur à $\tau$ est peu contraignant aux échelles de temps usuelles.

### Q12
#### Solution

La mobilité définie par l’énoncé est **algébrique** :

$$\boxed{\mu=\frac{q\tau}{m}}.$$

La densité de courant est le flux de charge par unité de surface orientée : pour une population de densité $n$ animée de la vitesse de dérive $\vec v$, elle vaut $\vec j_0=nq\vec v$. La relation $\vec j_0=\gamma_0\vec E_0$ est la **loi d’Ohm locale**, avec

$$\boxed{\gamma_0=\frac{nq^2\tau}{m}}.$$

La conductivité est positive quel que soit le signe de $q$.

### Q13
#### Solution

En orientant l’axe dans le sens de la chute de potentiel, $U_0=E_0\ell$ et $I_0=j_0 S$. La loi d’Ohm locale donne alors

$$\boxed{R_0=\frac{\ell}{\gamma_0 S}}.$$

### Q14
#### Solution

Pour le résistor idéal, $u(t)=R_0 i(t)$ : deux histoires différentes du courant aboutissant à la même valeur instantanée de $i$ donnent la même tension. **Aucune variable d’état n’est nécessaire.** Pour le conducteur réel décrit en Q11, cette loi suppose négligeable le temps de relaxation des porteurs.

### Q15
#### Solution

En régime sinusoïdal établi, avec la convention $e^{\mathrm j\omega t}$, l’équation de Q11 multipliée par $nq/m$ donne

$$(1+\mathrm j\omega\tau)\,\underline{\vec j}=\gamma_0\underline{\vec E}.$$

En passant aux grandeurs aux bornes du cylindre, il vient

$$\boxed{Z=R_0(1+\mathrm j\omega\tau)}.$$

C’est l’association **en série** de $R_0$ et d’une inductance $L_{\mathrm{cin}}=R_0\tau$. La tension est en avance sur le courant de $\arctan(\omega\tau)$. On retrouve le résistor seul pour $\omega\tau\ll 1$. Aux pulsations élevées, le comportement devient inductif dans ce modèle : l’inertie des porteurs retarde l’établissement du courant.

### Q16
#### Solution

La puissance fournie à un porteur par le champ est le produit scalaire de la force électrique et de la vitesse de dérive. En régime permanent,

$$\boxed{\mathcal P_q=q\vec E_0\cdot\vec v=\frac{q^2\tau}{m}E_0^2}.$$

La puissance par unité de volume est $n\mathcal P_q$, soit

$$\boxed{p_{\mathrm{vol}}=\vec j_0\cdot\vec E_0=\gamma_0 E_0^2}.$$

### Q17
#### Solution

La puissance volumique est uniforme. Son intégrale sur le cylindre vaut

$$p=(E_0\ell)(j_0S).$$

Le premier facteur est la tension réceptrice, le second l’intensité. Ainsi **$p=ui$** et, en régime lentement variable, $p(t)=u(t)i(t)$.

### Q18
#### Solution

Par Q4 et Q17,

$$\boxed{p(t)=M(q(t))\,i^2(t)}.$$

Cette puissance est positive ou nulle pour un memristor passif de memristance positive.

## Partie II — A memristor is a pipe whose diameter varies

**II.A. — Modélisation d’un écoulement**

### Q19
#### Solution

On considère un liquide newtonien incompressible, de viscosité uniforme, en régime permanent laminaire. Le tube est droit, rigide, de rayon constant. Loin des extrémités, l’écoulement est pleinement développé, axial, sans rotation d’ensemble, et axisymétrique :

$$\vec v=w(r)\vec e_z,$$

où $z$ croît de l’entrée vers la sortie. Le liquide adhère à la paroi, donc $w(a)=0$, et sa vitesse reste régulière sur l’axe.

### Q20
#### Solution

Les deux équations locales sont **la continuité** et **le bilan de quantité de mouvement**. La première s’écrit $\nabla\cdot\vec v=0$ et impose, pour une vitesse purement axiale, $\partial_z w=0$. L’accélération est donc nulle, y compris son terme convectif.

En notant $h$ l’altitude et $\Pi=p+\rho gh$ la pression corrigée de la pesanteur, Navier–Stokes devient $\nabla\Pi=\eta\Delta\vec v$. Les composantes transverses donnent $\nabla_\perp\Pi=\vec 0$ et la composante axiale donne

$$\boxed{\frac{\mathrm d\Pi}{\mathrm dz}=\eta\,\frac1r\frac{\mathrm d}{\mathrm dr}\left(r\frac{\mathrm dw}{\mathrm dr}\right)}.$$

Les membres dépendent de variables différentes et sont constants. Le tube étant horizontal, pour des pressions comparées à même altitude, cette constante est $(P_s-P_e)/\ell$.

### Q21
#### Solution

Posons $\Delta P=P_e-P_s>0$. Une première intégration donne

$$r w'(r)=-\frac{\Delta P}{2\eta\ell}r^2+C_1.$$

La régularité sur l’axe impose $C_1=0$. Une seconde intégration avec $w(a)=0$ donne le profil parabolique de Poiseuille :

$$\boxed{\vec v(r)=\frac{\Delta P}{4\eta\ell}(a^2-r^2)\vec e_z}.$$

### Q22
#### Solution

Une couronne de rayon $r$ et de largeur $\mathrm dr$ a pour aire $2\pi r\,\mathrm dr$. D’où

$$D_{\mathrm{vol}}=2\pi\frac{\Delta P}{4\eta\ell}\int_0^a(a^2-r^2)r\,\mathrm dr.$$

L’intégrale vaut $a^4/4$, donc

$$\boxed{D_{\mathrm{vol}}=\frac{\pi a^4}{8\eta\ell}(P_e-P_s)}.$$

**II.B. — Résistance hydraulique**

### Q23
#### Solution

Dans les trois cas, la résistance relie une différence de potentiel au sens large à un débit orienté de l’amont vers l’aval :

| Domaine | Différence motrice | Débit associé | Résistance |
|---|---|---|---|
| Électrique | Tension $u$ | Débit de charge $i$ | $R=u/i$, en $\Omega$ |
| Hydraulique | Écart de pression $\Delta P$ | Débit de volume $D_{\mathrm{vol}}$ | $R_{\mathrm{hyd}}=\Delta P/D_{\mathrm{vol}}$, en $\mathrm{Pa\,s\,m^{-3}}$ |
| Thermique | Écart de température $\Delta T$ | Débit de chaleur $\dot Q_{\mathrm{th}}$ (puissance) | $R_{\mathrm{th}}=\Delta T/\dot Q_{\mathrm{th}}$, en $\mathrm{K\,W^{-1}}$ |

L’analogie thermique s’applique notamment à la conduction stationnaire dans un matériau de conductivité thermique constante.

### Q24
#### Solution

En divisant la chute de pression par le débit obtenu en Q22 :

$$\boxed{R_{\mathrm{hyd}}=\frac{8\eta\ell}{\pi a^4}}.$$

### Q25
#### Solution

Oui, **à condition de préciser comment varie le diamètre**. Un doublement du diamètre divise la résistance par 16. Pour imiter un memristor, le rayon doit dépendre du volume algébrique qui a traversé le tube, analogue de la charge, et garder sa valeur à débit nul. Un rayon fixé donne un résistor hydraulique ; un rayon qui dépend seulement du débit instantané ne réalise pas une mémoire.

## Partie III — Le memristor des HP Labs

### Q26
#### Solution

La zone dopée a pour longueur $z_0$ et la zone non dopée pour longueur $\ell-z_0$. À section constante, chaque résistance est proportionnelle à la longueur du tronçon. Les deux tronçons sont en série :

$$\boxed{R_{\mathrm{memo}}=R_{\mathrm{on}}\frac{z_0}{\ell}+R_{\mathrm{off}}\left(1-\frac{z_0}{\ell}\right)}.$$

### Q27
#### Solution

La chute de tension dans la zone dopée est $u_{\mathrm d}=R_{\mathrm{on}}(z/\ell)i$. Le champ dans cette zone est donc $E_{\mathrm d}=u_{\mathrm d}/z=R_{\mathrm{on}}i/\ell$. La loi proposée, $\dot z=\mu E_{\mathrm d}$, signifie que **la frontière se déplace à la vitesse de dérive des lacunes positives**. Un courant positif étend la zone dopée et diminue la résistance ; un courant négatif a l’effet inverse.

### Q28
#### Solution

La charge écoulée depuis $t=0$ est $q(t)=\int_0^t i(s)\,\mathrm ds$. Jusqu’à une éventuelle saturation de la position,

$$\boxed{z(t)=z_0+\frac{\mu R_{\mathrm{on}}}{\ell}q(t)}.$$

L’état le plus conducteur correspond à $z=\ell$. Il faut donc transférer la charge positive $\ell(\ell-z_0)/(\mu R_{\mathrm{on}})$. Le cas le plus défavorable est $z_0=0$, d’où

$$\boxed{Q_{\min}=\frac{\ell^2}{\mu R_{\mathrm{on}}}}.$$

### Q29
#### Solution

La fraction dopée est $z/\ell=z_0/\ell+q/Q_{\min}$. En l’introduisant dans la résistance des deux tronçons, on obtient

$$\boxed{M(q)=R_{\mathrm{memo}}-(R_{\mathrm{off}}-R_{\mathrm{on}})\frac{q}{Q_{\min}}}.$$

Cette loi s’applique pour $0\leqslant z\leqslant\ell$. À mobilité et $R_{\mathrm{on}}$ donnés, la charge nécessaire pour balayer le film est proportionnelle à $\ell^2$. **Une longueur nanométrique permet donc de déplacer appréciablement la frontière, et de modifier fortement la résistance, avec une faible charge.**

### Q30
#### Solution

Posons $A=i_0/\omega$, $f(t)=1-\cos\omega t$ et $\Delta R=R_{\mathrm{off}}-R_{\mathrm{on}}$. L’intégration du courant donne

$$\boxed{q(t)=Af(t)}.$$

Comme $z_0=0$, la résistance initiale vaut $R_{\mathrm{off}}$. L’intégration de $\mathrm d\phi=M(q)\,\mathrm dq$ à partir de $\phi(0)=0$ donne

$$\phi(t)=R_{\mathrm{off}}q(t)-\frac{\Delta R}{2Q_{\min}}q^2(t).$$

La tension vaut $u(t)=[R_{\mathrm{off}}-\Delta R\,q(t)/Q_{\min}]i(t)$. Dans l’approximation $\Delta R\simeq R_{\mathrm{off}}$, il vient donc

$$\boxed{\phi(t)\simeq R_{\mathrm{off}}Af(t)\left(1-\frac{A}{2Q_{\min}}f(t)\right)}$$

$$\boxed{u(t)\simeq R_{\mathrm{off}}i_0\sin(\omega t)\left(1-\frac{A}{Q_{\min}}f(t)\right)}.$$

Pour que le déplacement n’excède pas la longueur du film sur toute la période, il faut $2A\leqslant Q_{\min}$. Près de l’état totalement dopé, la formule exacte de $M$ conserve la résistance résiduelle $R_{\mathrm{on}}$.

### Q31
#### Solution

La signature à identifier sur $i(u)$ est une **boucle d’hystérésis pincée à l’origine** : selon l’histoire du film, une même tension non nulle peut produire des courants différents. Ici, contrairement à la représentation $u(i)$ de Q8, la branche à grand rapport $i/u$ est la branche **conductrice**. Les deux états peuvent passer par le même point $u=i=0$ ; la position de la frontière les distingue. Ce comportement est compatible avec une memristance positive variable, et non avec une résistance fixe. Le trait expérimental n’étant pas restitué dans l’extraction, on ne peut pas en mesurer les pentes ni vérifier la forme fine du pincement.

## Bilan

Le memristor idéal obéit à $u=M(q)i$ et reçoit la puissance $M(q)i^2$ : la grandeur conservée hors alimentation est **un état de résistance**, pas une énergie électrique. Dans l’analogie hydraulique, c’est le rayon qui doit mémoriser le volume écoulé. Dans le film de titane oxydé, la position de la frontière dopée mémorise la charge dans les limites géométriques du dispositif.
